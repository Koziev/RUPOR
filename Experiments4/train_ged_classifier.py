"""
Модель детектирования дефектов (Grammar Error Detection) на базе бинарного классификатора.
Датасет для файнтюна должен быть скомпилирован кодом prepare_ged_dataset.py.
В качестве базовой модели можно использовать энкодерные (bert, roberta), декодерные (gpt, llama, charllama) и энкодер-декодерные (T5).
Реализация файнтюна - на базе transformers.Trainer.
"""

import os
import time
import json
import shutil
import random
from typing import Any, Dict, List, Optional, Tuple, Union
from dataclasses import dataclass, field
import logging
import sys
import collections

import math
import tqdm
from omegaconf import OmegaConf
import terminaltables
import scipy.stats
import numpy as np
import pandas as pd
import torch
import transformers
from transformers import TrainingArguments, Trainer, TrainerCallback
from transformers import DataCollatorWithPadding
import datasets
from datasets import DatasetDict
import sklearn.model_selection
from transformers import HfArgumentParser
from peft import get_peft_model, LoraConfig #, prepare_model_for_int8_training

import charactertokenizer


def encode_model_name(model_name):
    return model_name.replace('/', '__')


def rm_dir(dir0):
    for root, dirs, files in os.walk(dir0):
        for f in files:
            os.unlink(os.path.join(root, f))
        for d in dirs:
            shutil.rmtree(os.path.join(root, d))


def calculate_parameters(ann):
    return sum(p.numel() for p in ann.parameters() if p.requires_grad)


def build_dataset_from_samples(samples):
    df = pd.DataFrame(columns='text label'.split(), index=None)
    df['text'] = [text for text, _ in samples]
    #df['text'] = [('[{}]\n'.format(genre)+text) for genre, text, _ in samples]  # эксперимент с меткой жанра
    df['label'] = [label for _, label in samples]
    return datasets.Dataset.from_dict(df)


def validate(model, device, val_samples, batch_size, domain_name):
    """Вычисление метрики точности после завершения очередной эпохи обучения модели"""
    model.to(device)
    model.eval()
    y_true2 = []
    y_pred2 = []
    val_samples0 = list(val_samples)

    with torch.no_grad(), tqdm.tqdm(total=len(val_samples0), desc=domain_name) as pbar:
        while val_samples:
            batch = val_samples[:batch_size]
            val_samples = val_samples[batch_size:]

            xx = tokenizer([s[0] for s in batch], truncation=True, max_length=512, padding="longest", return_tensors='pt').to(device)

            y_true2.extend([bool(z[1]) for z in batch])

            y_pred0 = model(input_ids=xx.input_ids, attention_mask=xx.attention_mask).logits.cpu().type(torch.long).numpy()
            y_pred = np.argmax(y_pred0, axis=1)
            y_pred2.extend(y_pred.tolist())
            pbar.update(len(batch))

    f1 = sklearn.metrics.f1_score(y_true=y_true2, y_pred=y_pred2)
    f05 = sklearn.metrics.fbeta_score(y_true=y_true2, y_pred=y_pred2, beta=0.5)
    precision = sklearn.metrics.precision_score(y_true=y_true2, y_pred=y_pred2)
    recall = sklearn.metrics.recall_score(y_true=y_true2, y_pred=y_pred2)
    #mcc = sklearn.metrics.matthews_corrcoef(y_true=y_true2, y_pred=y_pred2)
    cm = sklearn.metrics.confusion_matrix(y_true=y_true2, y_pred=y_pred2, labels=[False, True])

    TN = cm[0, 0]
    FP = cm[0, 1]
    FN = cm[1, 0]
    TP = cm[1, 1]

    N1 = sum((y is True) for y in y_true2)
    N0 = sum((y is False) for y in y_true2)

    FPR = FP / float(N1)
    FNR = FN / float(N0)

    # вернем FP и FN сэмплы
    #y_pred3 = [(y>0.5) for y in y_pred2]
    #FP_samples = [val_sample for val_sample, y_true, y_pred in zip(val_samples0, y_true2, y_pred3) if y_true == 0 and y_pred == 1]
    #FN_samples = [val_sample for val_sample, y_true, y_pred in zip(val_samples0, y_true2, y_pred3) if y_true == 1 and y_pred == 0]

    # НАЧАЛО ОТЛАДКИ
    #logging.info('DEBUG@85 len(FP_samples)=%d len(FN_samples)=%d', len(FP_samples), len(FN_samples))
    # КОНЕЦ ОТЛАДКИ

    return {"f1": f1,
            "f0.5": f05,
            'precision': precision,
            'recall': recall,
            'FPR': FPR,
            'FNR': FNR}


def predict1(model, device, text):
    with torch.no_grad():
        xx = tokenizer([text], truncation=True, max_length=512, padding="longest")
        x = torch.tensor(xx['input_ids']).to(device)
        label = np.argmax(model(x).logits.cpu().numpy(), axis=1)[0]

    return label


def compute_metrics(eval_pred):
    predictions, labels = eval_pred

    #labels = labels.astype(bool)

    if isinstance(predictions, tuple) and len(predictions) == 2:
        # для T5ForSequenceClassification выдача модели в особом виде, вытащим оттуда вероятности классов.
        #y_pred = [(y>0.5) for y in predictions[0]]
        y_pred = np.argmax(predictions[0], axis=1)
    else:
        #y_pred = [(y>0.5) for y in predictions.squeeze()]
        y_pred = np.argmax(predictions, axis=1)

    f1 = sklearn.metrics.f1_score(labels, y_pred)
    precision = sklearn.metrics.precision_score(labels, y_pred)
    recall = sklearn.metrics.recall_score(labels, y_pred)

    if isinstance(predictions, tuple) and len(predictions) == 2:
        # для T5ForSequenceClassification выдача модели в особом виде, вытащим оттуда вероятности классов.
        #y_score = predictions[0][:, 1]
        #y_score = predictions[0]
        y_score = predictions[0][:, 1]
    else:
        #y_score = predictions.squeeze()
        y_score = predictions[:, 1]

    aucroc = sklearn.metrics.roc_auc_score(y_true=labels, y_score=y_score)

    return {"f1": f1, 'precision': precision, 'recall': recall, 'aucroc': aucroc}


@dataclass
class ModelArguments:
    """
    Arguments pertaining to which model/config/tokenizer we are going to fine-tune, or train from scratch.
    """
    model_name_or_path: str = field(
        metadata={"help": "The model checkpoint for weights initialization."},
    )


@dataclass
class DataSetArguments:
    dataset_path: str = field(
        metadata={"help": "Train dataset path"}
    )

    test_dataset_path: str = field(
        metadata={"help": "Test dataset path"}
    )

    max_samples: Optional[int] = field(
        default=-1,
        metadata={"help": "Max number of samples to use from train dataset"}
    )

    max_text_length: Optional[int] = field(
        default=1000,
        metadata={"help": "Max length of text to be used (longer samples are abandoned)"}
    )


@dataclass
class ExperimenControlArguments:
    num_runs: Optional[int] = field(
        default=1,
        metadata={"help": "Number of train-evaluation runs; values >1 are for calculation of confidence intervals"}
    )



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


if __name__ == '__main__':
    parser = HfArgumentParser((ModelArguments, DataSetArguments, TrainingArguments, LoraArguments, ExperimenControlArguments))
    if sys.argv[-1].endswith('.yaml'):
        config_file = os.path.abspath(sys.argv[-1])
        logging.info('Loading parameters from config file %s', config_file)
        training_config = OmegaConf.load(config_file)
        model_args, data_args, training_args, lora_args, exp_args = parser.parse_dict(training_config)
    elif sys.argv[-1].endswith(".json"):
        config_file = os.path.abspath(sys.argv[-1])
        logging.info('Loading parameters from config file %s', config_file)
        model_args, data_args, training_args, lora_args, exp_args = parser.parse_json_file(json_file=config_file)
    else:
        model_args, data_args, training_args, lora_args, exp_args = parser.parse_args_into_dataclasses()

    log_level = training_args.get_process_log_level()

    logging.basicConfig(
        level=log_level,
        format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
        datefmt="%m/%d/%Y %H:%M:%S",
        handlers=[logging.StreamHandler(sys.stdout)],
    )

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
    logger.info("Model parameters: %s", model_args)
    logger.info("Dataset parameters: %s", data_args)
    logger.info("Training parameters: %s", training_args)

    model_config = transformers.AutoConfig.from_pretrained(model_args.model_name_or_path)
    model_arch = model_config.architectures[0] if model_config.architectures else ''

    if model_arch == "XGLMForCausalLM":
        tokenizer = transformers.XGLMTokenizer.from_pretrained(model_args.model_name_or_path)
        model = transformers.XGLMForCausalLM.from_pretrained(model_args.model_name_or_path, num_labels=2)
        tokenizer.add_special_tokens({'bos_token': '<s>', 'eos_token': '</s>', 'pad_token': '<pad>'})
    elif 'charllama' in model_args.model_name_or_path:
        tokenizer = charactertokenizer.CharacterTokenizer.from_pretrained(model_args.model_name_or_path)
        model = transformers.AutoModelForSequenceClassification.from_pretrained(model_args.model_name_or_path, num_labels=2)
    elif model_arch == "T5ForConditionalGeneration":
        model = transformers.T5ForSequenceClassification.from_pretrained(model_args.model_name_or_path, num_labels=2)
        tokenizer = transformers.AutoTokenizer.from_pretrained(model_args.model_name_or_path)
    else:
        tokenizer = transformers.AutoTokenizer.from_pretrained(model_args.model_name_or_path)
        model = transformers.AutoModelForSequenceClassification.from_pretrained(model_args.model_name_or_path, num_labels=2)  #, num_labels=2

        if model_arch == "LlamaForCausalLM":
            tokenizer.pad_token_id = tokenizer.eos_token_id
            model.config.pad_token = '</s>'
            model.config.pad_token_id = tokenizer.eos_token_id
        else:
            model.config.pad_token = '<pad>'
            model.config.pad_token_id = 0
            #tokenizer.add_special_tokens({'bos_token': '<s>', 'eos_token': '</s>', 'pad_token': '<pad>'})
            tokenizer.add_special_tokens({'bos_token': '<s>', 'eos_token': '</s>'})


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

    if training_args.local_rank in (0, -1):
        logger.info('Trainable parameters: %d', calculate_parameters(model))

    #tokenizer = transformers.AutoTokenizer.from_pretrained(model_args.model_name_or_path)
    #tokenizer.add_special_tokens({'bos_token': '<s>', 'eos_token': '</s>', 'pad_token': '<pad>'})

    logger.info('Loading dataset "%s"...', data_args.dataset_path)
    all_samples = set()
    with open(data_args.dataset_path, 'r') as f:
        for sample in json.load(f):
            if len(sample['text']) <= data_args.max_text_length:
                all_samples.add((sample['text'], int(sample['label'])))

    all_samples = list(all_samples)
    if data_args.max_samples > 0:
        all_samples = sorted(all_samples, key=lambda _: random.random())[:data_args.max_samples]

    train_samples, val_samples = sklearn.model_selection.train_test_split(all_samples, test_size=0.02)
    logger.info('Training dataset: count=%d  n0=%d  n1=%d', len(train_samples), sum(int(s[1]==0) for s in train_samples), sum(int(s[1]==1) for s in train_samples))

    logger.info('Loading dataset "%s"...', data_args.test_dataset_path)
    test_samples = list()
    with open(data_args.test_dataset_path, 'r') as f:
        for sample in json.load(f):
            if len(sample['text']) <= data_args.max_text_length:
                test_samples.append(sample)
    test_samples = list(test_samples)

    train_dataset = build_dataset_from_samples(train_samples)
    val_dataset = build_dataset_from_samples(val_samples)
    #test_dataset = build_dataset_from_samples(test_samples)

    my_dataset_dict = DatasetDict({"train": train_dataset, 'eval': val_dataset})
    tokenized_samples = my_dataset_dict.map(lambda sx: tokenizer(sx["text"], truncation=True, max_length=data_args.max_text_length), batched=True)

    runs_results = []
    train_elapsed_times = []
    test_elapsed_times = []
    start_time = time.time()

    for irun in range(exp_args.num_runs):
        logger.info('Start run#%d', irun+1)

        data_collator = DataCollatorWithPadding(tokenizer=tokenizer)
        trainer = Trainer(
            model=model,
            args=training_args,
            train_dataset=tokenized_samples["train"],
            eval_dataset=tokenized_samples["eval"],
            tokenizer=tokenizer,
            data_collator=data_collator,
            compute_metrics=compute_metrics,
            # callbacks=[EarlyStoppingCallback(early_stopping_patience=5)]
        )

        logger.info('Start training...')
        train_start_time = time.time()
        train_result = trainer.train()
        train_end_time = time.time()
        train_elapsed_times.append(train_end_time - train_start_time)

        if training_args.local_rank in (0, -1):
            logger.info(f'Saving the model and tokenizer to %s', training_args.output_dir)

            if lora_args.enable_lora and lora_args.merge_weights:
                logger.info('Merging LoRa...')
                model = model.merge_and_unload()
                model.save_pretrained(save_directory=training_args.output_dir,
                                      is_main_process=training_args.local_rank in (0, -1))
            else:
                trainer.save_model(output_dir=training_args.output_dir)

            #tokenizer.save_pretrained(training_args.output_dir)
            #model.save_pretrained(training_args.output_dir)

            logger.info('Final assessment on test dataset...')

            device = training_args.device

            domain_population = collections.Counter(s['domain'] for s in test_samples)
            domain_metrics = []
            test_start_time = time.time()
            for domain, population in domain_population.most_common():
                logger.info('Assessment for %s...', domain)
                domain_samples = [s for s in test_samples if s['domain']==domain]
                domain_samples = [(s['text'], s['label']) for s in test_samples if s['domain'] == domain]
                if data_args.max_text_length > 0:
                    domain_samples = [(text, label) for text, label in domain_samples if len(text) <= data_args.max_text_length]

                # Some domains contains only 1's or 0's. We abandoned these domains.
                n0 = sum(s[1] == 0 for s in domain_samples)
                n1 = sum(s[1] == 1 for s in domain_samples)
                if n0 == 0 or n1 == 0:
                    continue

                domain_samples_0 = [s for s in domain_samples if s[1] == 0]
                domain_samples_1 = [s for s in domain_samples if s[1] == 1]
                nlimit = min(n0, n1)
                if nlimit < n0:
                    domain_samples_0 = random.sample(domain_samples_0, k=nlimit)
                if nlimit < n1:
                    domain_samples_1 = random.sample(domain_samples_1, k=nlimit)
                domain_samples = domain_samples_0 + domain_samples_1

                test_metrics = validate(model, device, domain_samples, batch_size=training_args.per_device_eval_batch_size, domain_name=domain)
                domain_metrics.append({'domain': domain,
                                       'test_metrics': test_metrics,
                                       'population': domain_population[domain]})

            #all_samples = [(s['text'], s['label']) for s in test_samples]
            #if data_args.max_text_length > 0:
            #    all_samples = [(text, label) for text, label in all_samples if len(text) <= data_args.max_text_length]
            #test_metrics = validate(model, device, all_samples, batch_size=training_args.per_device_eval_batch_size)
            #domain_metrics.append(('TOTAL', test_metrics, len(test_samples)))
            test_end_time = time.time()
            test_elapsed_times.append(test_end_time - test_start_time)

            runs_results.append(domain_metrics)

            if lora_args.enable_lora:
                lora_suffix = '.LoRa'
            else:
                lora_suffix = ''
            results_fp = os.path.join(training_args.output_dir, f'test_results.{encode_model_name(model_args.model_name_or_path)}{lora_suffix}')

            # --- Rewrite result files after each run ---

            with open(results_fp+'.json', 'w') as f:
                json.dump(runs_results, f, indent=4)

            with open(results_fp+'.md', 'w') as wrt:
                wrt.write('Base model: `{}`  \n'.format(model_args.model_name_or_path))
                wrt.write('Trainable parameters: {}\n'.format(calculate_parameters(model)))

                wrt.write('\n\nTrainingArguments:\n')
                for key, val in training_args.__dict__.items():
                    wrt.write(f'{key} = {val}\n')

                if lora_args.enable_lora:
                    wrt.write('\n\nLoraArguments:\n')
                    for key, val in lora_args.__dict__.items():
                        wrt.write(f'{key} = {val}\n')

                wrt.write('\n\n## Results of the runs\n\n')
                for iresult, run_results in enumerate(runs_results, start=1):
                    table = [['Domain', 'Population', 'F<sub>1</sub>', 'F<sub>0.5</sub>', 'Precision', 'Recall', 'FPR', 'FNR']]
                    for record in run_results:
                        domain = record['domain']
                        metrics = record['test_metrics']
                        population = record['population']
                        table.append((domain, population, round(metrics['f1'], 3), round(metrics['f0.5'], 3),
                                      round(metrics['precision'], 3), round(metrics['recall'], 3), round(metrics['FPR'], 3),
                                      round(metrics['FNR'], 3)))
                    wrt.write(f'Run {iresult}:\n\n')
                    wrt.write(terminaltables.GithubFlavoredMarkdownTable(table).table + '\n\n')

                if irun == exp_args.num_runs-1 and exp_args.num_runs > 1:
                    # This was a last run.
                    end_time = time.time()

                    # We calculate the confidence intervals now for each domain's F0.5
                    confidence_level = 0.95
                    table = [['Domain', 'F<sub>0.5</sub>', 'Confidence Interval {}%'.format(100*confidence_level)]]

                    domains = [z['domain'] for z in runs_results[0]]
                    for domain in domains:
                        f05s = []
                        for run_results in runs_results:
                            for record in run_results:
                                if record['domain'] == domain:
                                    f05s.append(record['test_metrics']['f0.5'])

                        num_measures = len(f05s)

                        df = num_measures - 1  # number of degrees of freedom
                        alpha = 1 - confidence_level
                        t_value = scipy.stats.t.ppf(1 - alpha / 2, df)

                        # standard deviation
                        s = np.std(f05s)

                        # Standard Error of the Mean (SEM)
                        sem = np.std(f05s) / math.sqrt(len(f05s))

                        # The margin of error represents the magnitude of experimental error
                        moe = t_value * sem

                        avg = np.mean(f05s)
                        lower_bound = avg - moe
                        upper_bound = avg + moe
                        table.append((domain,
                                      '{} ± {}'.format(round(avg, 2), round(moe, 2)),
                                      '{}, {}'.format(lower_bound, upper_bound)))


                    wrt.write('\n\n## Final results\n\n')
                    wrt.write(f'Confidence Intervals for confidence_level={confidence_level}:\n\n')
                    wrt.write(terminaltables.GithubFlavoredMarkdownTable(table).table + '\n\n')

                    wrt.write('\n\nTotal train time: {} sec\n'.format(sum(train_elapsed_times)))
                    wrt.write('Total test time: {} sec\n'.format(sum(test_elapsed_times)))
