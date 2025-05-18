"""
SFT TAD/GED for LLM with configurated chat template.
"""

import logging
import pickle
import collections
import json
import sys
import os
from typing import Any, Dict, List, Optional, Tuple, Union
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple, Union
import shutil
from pathlib import Path
from functools import partial

import tqdm
from omegaconf import OmegaConf
import terminaltables
import sklearn
import torch
from torch.optim.lr_scheduler import LambdaLR
from torch.utils.data import Dataset, DataLoader, SequentialSampler
from transformers import AutoModelForCausalLM
import transformers
from transformers import AutoTokenizer
from transformers import TrainingArguments, Trainer, TrainerCallback
from transformers import HfArgumentParser
from peft import get_peft_model, LoraConfig #, prepare_model_for_int8_training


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
    lora_dropout: float = field(default=0.0, metadata={"help": "Lora dropout"})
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


def label2str(label: int) -> str:
    if label == 1:
        return "True"
    else:
        return "False"


class FinetuneJsonDataset(Dataset):
    def __init__(self, dataset_path, data_args, tokenizer):
        self.data_args = data_args
        self.eos_token_id = tokenizer.eos_token_id
        self.pad_token_id = tokenizer.pad_token_id
        self.tokenizer = tokenizer

        self.samples = []
        self.max_tokens = 0
        with open(dataset_path, 'r') as f:
            for sample in json.load(f):
                if data_args.max_text_len > 0 and len(sample['text']) > data_args.max_text_len:
                    continue

                messages = []
                if data_args.system_prompt:
                    messages.append({"role": "system", "content": data_args.system_prompt})
                messages.append({"role": "user", "content": data_args.prepend_prompt + sample['text']})

                input_tokens = self.tokenizer.apply_chat_template(conversation=messages,
                                                                  add_generation_prompt=True,
                                                                  tokenize=True,
                                                                  padding='do_not_pad',
                                                                  max_length=None)

                output_tokens = self.tokenizer.encode(label2str(sample['label']) + self.tokenizer.eos_token,
                                                      add_special_tokens=False, truncation=False)
                self.samples.append((input_tokens, output_tokens))
                self.max_tokens = max(self.max_tokens, len(input_tokens) + len(output_tokens))

        self.total_num_records = len(self.samples)

    def __len__(self):
        return self.total_num_records

    def __getitem__(self, index: int):
        input_tokens, output_tokens = self.samples[index]

        input_ids = input_tokens + output_tokens

        npad = self.max_tokens - len(input_ids)
        input_ids = input_ids + npad * [self.pad_token_id]

        # Токены затравки дают label=-100
        labels = [-100] * len(input_tokens) + output_tokens + [-100] * npad
        attention_mask = [1] * (len(input_tokens)+len(output_tokens)) + [0]*npad

        record = {'input_ids': input_ids, 'labels': labels, 'attention_mask': attention_mask}
        return record


@dataclass
class ModelArguments:
    model_name_or_path: str = field(
        metadata={"help": "The model checkpoint for weights initialization."},
    )


@dataclass
class DataSetArguments:
    dataset_path: str = field(metadata={"help": "Train dataset path"}),
    system_prompt: str = field(metadata={"help": "System prompt to substitute in chat template"}),
    prepend_prompt: str = field(metadata={"help": "Prefix string to prepend input text in chat template"}),
    test_dataset_path: Optional[str] = field(default=None, metadata={"help": "Test dataset path"}),
    max_text_len: Optional[int] = field(default=1024, metadata={"help": "Max input lenght of acceptable texts, characters"})


def _get_infinite_schedule_with_warmup_and_cooldown_lr_lambda(current_step: int, *, num_warmup_steps: int, num_training_steps: int):
    if current_step < num_warmup_steps:
        # warm-up period: lr raises from 0
        return float(current_step+1.0) / float(max(1, num_warmup_steps))

    if current_step > (num_training_steps-2*num_warmup_steps):
        # cool-down period
        f = (num_training_steps - current_step) / float(max(1, 2*num_warmup_steps))
        return max(1e-8, f)

    return 1.0


class SequentialTrainer(transformers.Trainer):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def _get_train_sampler(self) -> Optional[torch.utils.data.Sampler]:
        train_dataset = self.train_dataset
        sampler = SequentialSampler(train_dataset)
        return sampler

    def XXX_get_train_dataloader(self) -> DataLoader:
        train_dataset = self.train_dataset
        data_collator = self.data_collator
        #if is_datasets_available() and isinstance(train_dataset, datasets.Dataset):
        #    train_dataset = self._remove_unused_columns(train_dataset, description="training")
        #else:
        data_collator = self._get_collator_with_removed_columns(data_collator, description="training")

        dataloader_params = {
            "batch_size": self._train_batch_size,
            "collate_fn": data_collator,
            "num_workers": self.args.dataloader_num_workers,
            "pin_memory": self.args.dataloader_pin_memory,
            "persistent_workers": self.args.dataloader_persistent_workers,
        }

        # if not isinstance(train_dataset, torch.utils.data.IterableDataset):
        #     dataloader_params["sampler"] = self._get_train_sampler()
        #     dataloader_params["drop_last"] = self.args.dataloader_drop_last
        #     dataloader_params["worker_init_fn"] = seed_worker
        #     dataloader_params["prefetch_factor"] = self.args.dataloader_prefetch_factor

        train_dataloader = DataLoader(dataset=train_dataset,
                                      shuffle=False,
                                      batch_size=self._train_batch_size,
                                      collate_fn=data_collator,
                                      sampler=SequentialSampler(train_dataset),
                                      num_workers=self.args.dataloader_num_workers,
                                      pin_memory=self.args.dataloader_pin_memory,
                                      persistent_workers=self.args.dataloader_persistent_workers,
                                      )

        return self.accelerator.prepare(train_dataloader)


class TrainerForCoolDownLRSchedule(transformers.Trainer):
    def __init__(self,
        model,
        args,
        data_collator,
        train_dataset,
        eval_dataset=None,
        tokenizer=None,
        compute_metrics=None,
        preprocess_logits_for_metrics=None,
        model_init=None, callbacks=None, optimizers=(None, None)):
        super().__init__(model=model, args=args, data_collator=data_collator, train_dataset=train_dataset,
                         eval_dataset=eval_dataset, tokenizer=tokenizer, model_init=model_init,
                         compute_metrics=compute_metrics, callbacks=callbacks, optimizers=optimizers,
                         preprocess_logits_for_metrics=preprocess_logits_for_metrics)

    def create_scheduler(self, num_training_steps: int, optimizer: torch.optim.Optimizer = None):
        if True:
            if self.lr_scheduler is None:
                lr_lambda = partial(_get_infinite_schedule_with_warmup_and_cooldown_lr_lambda,
                    num_warmup_steps=self.args.get_warmup_steps(num_training_steps),
                    num_training_steps=num_training_steps,
                )
                self.lr_scheduler = LambdaLR(optimizer=self.optimizer if optimizer is None else optimizer, lr_lambda=lr_lambda, last_epoch=-1)
                self._created_lr_scheduler = True
            return self.lr_scheduler
        else:
            return super().create_scheduler(num_training_steps, optimizer)


def validate(model, device, val_samples, batch_size, domain_name):
    """Вычисление метрики точности после завершения очередной эпохи обучения модели"""
    model.to(device)
    model.eval()
    y_true2 = []
    y_pred2 = []

    with torch.no_grad(), tqdm.tqdm(total=len(val_samples), desc=domain_name) as pbar:
        #step = 0
        while val_samples:
            batch = val_samples[:batch_size]
            val_samples = val_samples[batch_size:]

            #xx = tokenizer([s['input_text'] for s in batch], truncation=False, padding="longest", return_tensors='pt').to(device)
            #x = torch.tensor(xx['input_ids']).to(device)
            input_ids = [s['input_tokens'] for s in batch]
            max_len = max(map(len, input_ids))
            input_ids = [([tokenizer.pad_token_id] * (max_len - len(tx)) + tx) for tx in input_ids]
            input_ids = torch.LongTensor(input_ids).to(model.device)

            y_true2.extend([bool(z['label']) for z in batch])

            #y_pred = model(input_ids=xx.input_ids, attention_mask=xx.attention_mask).logits.cpu().numpy()
            #y_pred2.extend(y_pred.squeeze(axis=1).tolist())
            out_ids = model.generate(input_ids=input_ids,
                                     eos_token_id=tokenizer.eos_token_id,
                                     max_new_tokens=15)
            for o in out_ids.cpu().tolist():
                o = o[max_len:]
                if tokenizer.eos_token_id in o:
                    o = o[:o.index(tokenizer.eos_token_id)]
                otext = tokenizer.decode(o)
                y_pred2.append(otext == 'True')

            pbar.update(len(batch))

    f1 = sklearn.metrics.f1_score(y_true=y_true2, y_pred=y_pred2)
    f05 = sklearn.metrics.fbeta_score(y_true=y_true2, y_pred=y_pred2, beta=0.5)
    precision = sklearn.metrics.precision_score(y_true=y_true2, y_pred=y_pred2)
    recall = sklearn.metrics.recall_score(y_true=y_true2, y_pred=y_pred2)
    mcc = sklearn.metrics.matthews_corrcoef(y_true=y_true2, y_pred=y_pred2)
    cm = sklearn.metrics.confusion_matrix(y_true=y_true2, y_pred=y_pred2, labels=[False, True])

    TN = cm[0, 0]
    FP = cm[0, 1]
    FN = cm[1, 0]
    TP = cm[1, 1]

    N1 = sum((y is True) for y in y_true2)
    N0 = sum((y is False) for y in y_true2)

    FPR = FP / float(N1)
    FNR = FN / float(N0)

    return {"f1": f1,
            "f05": f05,
            'precision': precision,
            'recall': recall,
            'FPR': FPR,
            'FNR': FNR}


if __name__ == '__main__':
    parser = HfArgumentParser((ModelArguments, DataSetArguments, TrainingArguments, LoraArguments))
    if sys.argv[-1].endswith('.yaml'):
        config_file = os.path.abspath(sys.argv[-1])
        logging.info('Loading parameters from config file %s', config_file)
        training_config = OmegaConf.load(config_file)
        model_args, data_args, training_args, lora_args = parser.parse_dict(training_config)
    elif sys.argv[-1].endswith(".json"):
        config_file = os.path.abspath(sys.argv[-1])
        logging.info('Loading parameters from config file %s', config_file)
        model_args, data_args, training_args, lora_args = parser.parse_json_file(json_file=config_file)
    else:
        model_args, data_args, training_args, lora_args = parser.parse_args_into_dataclasses()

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

    logger.info(f"Training/evaluation parameters {training_args}")

    device = training_args.device
    logging.info('Device: %s', str(device))

    #model_config = transformers.AutoConfig.from_pretrained(model_args.model_name_or_path)
    #model_arch = model_config.architectures[0] if model_config.architectures else ''

    tokenizer = transformers.AutoTokenizer.from_pretrained(model_args.model_name_or_path)
    tokenizer.pad_token = tokenizer.eos_token

    assert(tokenizer.chat_template is not None)

    if data_args.dataset_path.endswith('json'):
        train_dataset = FinetuneJsonDataset(data_args.dataset_path, data_args, tokenizer)
        if data_args.test_dataset_path:
            test_dataset = FinetuneJsonDataset(data_args.test_dataset_path, data_args, tokenizer)
        else:
            test_dataset = None
    else:
        raise NotImplementedError()

    logger.info('Loading pretrained model "%s"', model_args.model_name_or_path)
    model = transformers.AutoModelForCausalLM.from_pretrained(model_args.model_name_or_path,
                                                              trust_remote_code=True,
                                                              torch_dtype=torch.bfloat16 if training_args.bf16 else torch.float16,
                                                              use_cache=False
                                                              )
    #model.resize_token_embeddings(len(tokenizer))

    if True:
        trainer_class = transformers.Trainer
        logging.info('Using transformers.Trainer class')
    elif False: #training_args.lr_scheduler_type == 'constant' and training_args.warmup_steps > 0:
        # Делаем расписание lr с warmup и cooldown
        trainer_class = TrainerForCoolDownLRSchedule
        logging.info('Using TrainerForCoolDownLRSchedule class')
    else:
        trainer_class = SequentialTrainer
        logging.info('Using SequentialTrainer class')

    trainer = trainer_class(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=test_dataset,
        tokenizer=tokenizer,
        data_collator=None,
        #callbacks=[printer]
    )

    logger.info('Start training...')
    train_result = trainer.train()

    logger.info(f'Saving the model and tokenizer to "%s"', training_args.output_dir)
    if lora_args.enable_lora and lora_args.merge_weights:
        logger.info('Merging LoRa...')
        model = model.merge_and_unload()
        model.save_pretrained(save_directory=training_args.output_dir,
                              is_main_process=training_args.local_rank in (0, -1))
    else:
        trainer.save_model(output_dir=training_args.output_dir)
    logging.info('Model saved.')

    tokenizer.save_pretrained(training_args.output_dir)

    metrics = train_result.metrics
    trainer.log_metrics("train", metrics)
    trainer.save_metrics("train", metrics)

    if training_args.local_rank in (0, -1):
        logger.info('Final assessment on test dataset...')

        logger.info('Loading dataset "%s"...', data_args.test_dataset_path)
        #test_samples = load_samples(data_args.test_dataset_path, None, data_args, training_args, tokenizer)

        test_samples = []
        with open(data_args.test_dataset_path, 'r') as f:
            for sample in json.load(f):
                if data_args.max_text_len > 0 and len(sample['text']) > data_args.max_text_len:
                    continue

                messages = [{"role": "system", "content": data_args.system_prompt},
                            {"role": "user", "content": data_args.prepend_prompt + sample['text']}, ]
                input_tokens = tokenizer.apply_chat_template(conversation=messages,
                                                             add_generation_prompt=True,
                                                             tokenize=True,
                                                             padding='do_not_pad',
                                                             max_length=None)

                test_samples.append({'input_tokens': input_tokens,
                                     'label': sample['label'],
                                     'domain': sample['domain']})

        device = training_args.device
        domain_population = collections.Counter(s['domain'] for s in test_samples)
        domain_metrics = []

        for domain, population in domain_population.most_common():
            logging.info('Assessment for %s...', domain)
            domain_samples = [s for s in test_samples if s['domain']==domain]

            n0 = sum((s['label'] == 0) for s in domain_samples)
            n1 = sum((s['label'] == 1) for s in domain_samples)
            if n0 == 0 or n1 == 0:
                continue

            test_metrics = validate(model, device, domain_samples, batch_size=training_args.per_device_eval_batch_size, domain_name=domain)
            domain_metrics.append((domain, test_metrics, domain_population[domain]))

        samples = test_samples
        #test_metrics = validate(model, device, samples, batch_size=training_args.per_device_eval_batch_size)
        #domain_metrics.append(('TOTAL', test_metrics, len(samples)))

        table = [['Domain', 'Population', 'F<sub>0.5</sub>', 'Precision', 'Recall', 'FPR', 'FNR']]
        for domain, metrics, population in domain_metrics:
            table.append((domain, population, round(metrics['f05'],3), round(metrics['precision'],3), round(metrics['recall'],3), round(metrics['FPR'],3), round(metrics['FNR'],3)))

        with open(os.path.join(training_args.output_dir, f'test_results.{model_args.model_name_or_path.split("/")[-1]}.md'), 'w') as wrt:
            wrt.write('Model: {}\n'.format(model_args.model_name_or_path))
            wrt.write('Train dataset: {}\n\n'.format(data_args.dataset_path))
            wrt.write('Test dataset: {}\n\n'.format(data_args.test_dataset_path))

            wrt.write(terminaltables.GithubFlavoredMarkdownTable(table).table + '\n\n')

    logger.info('All done :)')
