"""
Finetuning decoder models on GED task samples in seq2seq setting with output of text "0" or "1" as result.
"""

import sys
import json
import os
import logging

#import datasets
#from datasets import load_metric
#import orjsonl
import numpy as np
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple, Union
from functools import partial

from omegaconf import OmegaConf
import evaluate
import torch
from torch.optim.lr_scheduler import LambdaLR
from torch.utils.data import Dataset, DataLoader, SequentialSampler
from transformers import AutoModelForCausalLM
import transformers
from transformers import AutoTokenizer
from transformers import TrainingArguments, Trainer, TrainerCallback
from transformers import HfArgumentParser
#from peft import get_peft_model, LoraConfig #, prepare_model_for_int8_training


@dataclass
class ModelArguments:
    model_name_or_path: str = field(
        metadata={"help": "The model checkpoint for weights initialization."},
    )


@dataclass
class DataSetArguments:
    dataset_path: str = field(metadata={"help": "Path to train dataset"})
    test_dataset_path: Optional[str] = field(default=None, metadata={"help": "Path to evaluation dataset"}),
    max_train_samples: Optional[int] = field(default=1000000000, metadata={"help": "Maximum number of training samples to use"}),
    max_test_samples: Optional[int] = field(default=1000000000, metadata={"help": "Maximum number of samples from test dataset to use during evaluations"}),
    max_tokens_len: Optional[int] = field(default=1000000000, metadata={"help": "Maximum number of tokens per sample. Bigger samples are excluded."}),


@dataclass
class LoraArguments:
    task_type: str = field(default=None)

    lora_r: int = field(default=8, metadata={"help": "Lora attention dimension"})
    target_modules: Optional[str] = field(
        default=None,
        metadata={
            "help": "List of module names or regex expression of the module names to replace with Lora."
            "For example, ['q', 'v'] or '.*decoder.*(SelfAttention|EncDecAttention).*(q|v)$' "
        },
    )
    lora_alpha: int = field(default=None, metadata={"help": "Lora alpha"})
    lora_dropout: float = field(default=None, metadata={"help": "Lora dropout"})
    merge_weights: bool = field(
        default=False, metadata={"help": "Merge weights of the original model and the Lora model"}
    )
    fan_in_fan_out: bool = field(
        default=False,
        metadata={"help": "Set this to True if the layer to replace stores weight like (fan_in, fan_out)"},
    )
    enable_lora: bool = field(default=False, metadata={"help": "Used with `lora.MergedLinear`."})
    bias: str = field(default="none", metadata={"help": "Bias type for Lora. Can be 'none', 'all' or 'lora_only'"})
    modules_to_save: Optional[List[str]] = field(
        default=None,
        metadata={
            "help": "List of modules apart from LoRA layers to be set as trainable and saved in the final checkpoint. "
            "For example, in Sequence Classification or Token Classification tasks, "
            "the final layer `classifier/score` are randomly initialized and as such need to be trainable and saved."
        },
    )


# Working with data is implemented extremely suboptimally.
# For scaling, a preliminary data tokenization stage should be introduced
# so as not to waste training time on it.
class FinetuneJsonlDataset(Dataset):
    def __init__(self, dataset_path, tokenizer, max_num_samples, max_tokens_len):
        self.tokenizer = tokenizer
        self.pad_token_id = tokenizer.pad_token_id
        self.samples = []
        with open(dataset_path) as f:
            data = json.load(f)

        self.total_num = 0
        for sample in data:
            input_ids = []
            labels = []

            prompt = None
            if sample['language'] == "Russian":
                prompt = "Задание: поищи в приведенном ниже русскоязычном тексте ошибки грамматики, правописания и пунктуации. Выведи 1, если нашлась хотя бы одна такая ошибка, в противном случае выведи 0.\n\n" + \
                    sample["text"] + "\n\nРезультат: "
            elif sample['language'] == "English":
                prompt = "Task: Check the Russian text below for grammar, spelling, and punctuation errors. Output 1 if at least one error is found; otherwise, output 0." + \
                    sample["text"] + "\n\nResult: "

            if prompt:
                # Входной текст для разбора, на нем не учимся
                prompt_tx = [tokenizer.bos_token_id] + tokenizer.encode(prompt, add_special_tokens=False)
                input_ids.extend(prompt_tx)
                labels.extend([-100] * len(prompt_tx))

                # Добавляем генерируемую метку "0" или "1"
                if sample["label"]:
                    response = "1"
                else:
                    response = "0"

                # На тексте ответа учимся
                response_tx = tokenizer.encode(response, add_special_tokens=False) + [tokenizer.eos_token_id]
                input_ids.extend(response_tx)
                labels.extend(response_tx)

                if len(input_ids) <= max_tokens_len or max_tokens_len<=0:
                    record = {'input_ids': input_ids, 'labels': labels}
                    self.samples.append(record)
                    self.total_num += 1

                    #if max_num_samples>0 and self.total_num >= max_num_samples:
                    #    break

        self.max_seq_len = max(len(s['input_ids']) for s in self.samples)

    def __len__(self):
        return self.total_num

    def __getitem__(self, index: int):
        sample = self.samples[index]

        npad = self.max_seq_len - len(sample['input_ids'])

        o = {'input_ids': sample['input_ids'] + [self.pad_token_id]*npad, 'labels': sample['labels'] + [-100]*npad}
        return o


class SequentialTrainer(transformers.Trainer):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def _get_train_sampler(self) -> Optional[torch.utils.data.Sampler]:
        train_dataset = self.train_dataset
        sampler = SequentialSampler(train_dataset)
        return sampler


# Load a metric for accuracy (optional, you can compute it manually)
accuracy_metric = evaluate.load("accuracy")

def compute_token_accuracy(eval_pred):
    """
    Compute token accuracy for GPT model predictions.
    """
    logits, labels = eval_pred
    predictions = np.argmax(logits, axis=-1)  # Get predicted token IDs

    # Flatten predictions and labels for comparison
    predictions = predictions.flatten()
    labels = labels.flatten()

    # Mask out padding tokens (assuming padding token ID is -100)
    mask = labels != -100
    predictions = predictions[mask]
    labels = labels[mask]

    # Compute accuracy
    accuracy = accuracy_metric.compute(predictions=predictions, references=labels)["accuracy"]
    return {"response_accuracy": accuracy}


if __name__ == '__main__':
    config_file = sys.argv[-1]
    training_config = OmegaConf.load(config_file)
    parser = HfArgumentParser((ModelArguments, DataSetArguments, TrainingArguments, LoraArguments))
    #model_args, data_args, training_args, lora_args = parser.parse_args_into_dataclasses()
    model_args, data_args, training_args, lora_args = parser.parse_dict(training_config)

    verbose = training_args.local_rank in (-1, 0)

    # Setup logging
    logging.basicConfig(
        format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
        datefmt="%m/%d/%Y %H:%M:%S",
        handlers=[logging.StreamHandler(sys.stdout)],
    )

    log_level = training_args.get_process_log_level()
    logger = logging.getLogger(__name__)
    logger.setLevel(log_level)
    #datasets.utils.logging.set_verbosity(log_level)
    transformers.utils.logging.set_verbosity(log_level)
    transformers.utils.logging.enable_default_handler()
    transformers.utils.logging.enable_explicit_format()

    logger.info(
        f"Process rank: {training_args.local_rank}, device: {training_args.device}, n_gpu: {training_args.n_gpu}"
        + f"distributed training: {bool(training_args.local_rank != -1)}, 16-bits training: {training_args.fp16}"
    )
    logger.info(f"Training/evaluation parameters {training_args}")

    device = training_args.device
    logging.info('Device: %s', str(device))

    tokenizer = transformers.AutoTokenizer.from_pretrained(model_args.model_name_or_path, trust_remote_code=True)
    tokenizer.pad_token = tokenizer.eos_token

    tokenizer.model_input_names = ["input_ids", "labels", "attention_mask"]

    train_dataset = FinetuneJsonlDataset(data_args.dataset_path,
                                         tokenizer,
                                         max_num_samples=data_args.max_train_samples,
                                         max_tokens_len=data_args.max_tokens_len)
    eval_dataset = FinetuneJsonlDataset(data_args.test_dataset_path,
                                        tokenizer,
                                        max_num_samples=data_args.max_test_samples,
                                        max_tokens_len=data_args.max_tokens_len)

    logger.info('Loading pretrained model "%s"', model_args.model_name_or_path)
    model = transformers.AutoModelForCausalLM.from_pretrained(model_args.model_name_or_path,
                                                              trust_remote_code=True,
                                                              torch_dtype=torch.bfloat16 if training_args.bf16 else torch.float16,
                                                              use_cache=False
                                                              )
    model.resize_token_embeddings(len(tokenizer))

    if lora_args.enable_lora:
        lora_config = LoraConfig(**{
            "r": lora_args.lora_r,
            "lora_alpha": lora_args.lora_alpha,
            "lora_dropout": lora_args.lora_dropout,
            "bias": lora_args.bias,
            # "target_modules": ["q_proj", "v_proj"],
            "task_type": lora_args.task_type
        })

        model = get_peft_model(model, lora_config)
        model.print_trainable_parameters()

    #collator = transformers.DataCollatorWithPadding(tokenizer=tokenizer, padding='longest')
    # training_args.per_device_train_batch_size
    #train_dataloader = DataLoader(train_dataset, shuffle=False, batch_size=8, collate_fn=collator)
    #eval_dataloader = DataLoader(eval_dataset, batch_size=training_args.per_device_eval_batch_size, collate_fn=collator)
    #for b in train_dataloader:
    #    print(b)

    trainer = SequentialTrainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=eval_dataset,
        tokenizer=tokenizer,
        compute_metrics=compute_token_accuracy,
        #disable_tqdm=True,
        #data_collator=collator,
        #callbacks=[printer]
    )

    logger.info('Start training...')
    train_result = trainer.train()

    if lora_args.enable_lora and lora_args.merge_weights:
        logger.info('Merging LoRa...')
        model = model.merge_and_unload()
        model.save_pretrained(save_directory=training_args.output_dir, is_main_process=training_args.local_rank in (0, -1))
    else:
        logger.info(f'Saving the model and tokenizer to "%s"', training_args.output_dir)
        trainer.save_model(output_dir=training_args.output_dir)
    logging.info('Model saved.')

    tokenizer.save_pretrained(training_args.output_dir)

    metrics = train_result.metrics
    trainer.log_metrics("train", metrics)
    trainer.save_metrics("train", metrics)

    logger.info('All done :)')
