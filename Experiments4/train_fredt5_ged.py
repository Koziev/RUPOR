"""
GED model training for T5-compatible architectures, with label output as text for seq2seq task

This is a part of my research https://github.com/Koziev/RUPOR
"""

import json
import time
import random
import dataclasses
import math
import traceback
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple, Union
import shutil
import logging
import collections
from functools import partial
import os
import sys

import terminaltables
from omegaconf import OmegaConf
import numpy as np
import tqdm
import sklearn.model_selection
import torch
import scipy
import torch.optim
from torch.utils.tensorboard import SummaryWriter
from torch.utils.data import Dataset, DataLoader
import transformers
from torch.optim.lr_scheduler import LambdaLR
#from transformers.utils import logging
from transformers import AutoTokenizer
from transformers import TrainingArguments, Trainer, TrainerCallback
from transformers import T5ForConditionalGeneration, T5Tokenizer, T5Config
from transformers import HfArgumentParser


def encode_model_name(model_name):
    return model_name.replace('/', '__')


def calculate_parameters(ann):
    return sum(p.numel() for p in ann.parameters() if p.requires_grad)


def load_samples(dataset_path, data_args, training_args, tokenizer):
    samples = []
    num_skipped = 0
    label_stat = collections.Counter()
    with open(dataset_path, 'r') as f:
        for sample in json.load(f):
            try:
                #prompt = sample['text']
                #input_text = '<LM>' + prompt
                input_text = data_args.prepend_prompt + sample['text']
                input_tokens = tokenizer.encode(input_text, add_special_tokens=False)  #, truncation=True, max_length=1024)
                if data_args.max_input_tokens > 0 and len(input_tokens) > data_args.max_input_tokens:
                    num_skipped += 1
                    continue

                output_text = str(bool(sample['label']))
                label_stat[output_text] += 1
                output_tokens = tokenizer.encode(output_text, add_special_tokens=False)

                samples.append({'input_tokens': input_tokens,
                                'output_tokens': output_tokens,
                                'input_text': input_text,
                                'output_text': output_text,
                                'label': sample['label'],
                                'domain': sample['domain']})

            except Exception as ex:
                logging.error(traceback.format_exc())
                exit(1)

    if num_skipped:
        logging.info('%d samples skipped due to maximum number of tokens constraint in data_args', num_skipped)

    logging.info('label stat: %s', '; '.join(f'{k}={v}' for k, v in label_stat.most_common()))

    if data_args.max_samples > 0 and len(samples) > data_args.max_samples:
        # оставим подмножество сэмплов заданного размера, выбрав жанры рандомно.
        samples = sorted(samples, key=lambda z: random.random())[:data_args.max_samples]

    samples = sorted(samples, key=lambda _: random.random())
    return samples


class FinetuneDataset(Dataset):
    def __init__(self, samples, tokenizer):
        self.tokenizer = tokenizer
        self.max_input_len = 0
        self.max_output_len = 0
        self.samples = []

        self.bos_token_id = tokenizer.encode('<s>', add_special_tokens=False)[0]
        self.eos_token_id = tokenizer.encode('</s>', add_special_tokens=False)[0]
        self.pad_token_id = tokenizer.encode('<pad>', add_special_tokens=False)[0]

        for sample in samples:
            input_ids = sample['input_tokens']
            output_ids = sample['output_tokens'] + [self.eos_token_id]
            self.samples.append((input_ids, output_ids))
            self.max_input_len = max(self.max_input_len, len(input_ids))
            self.max_output_len = max(self.max_output_len, len(output_ids))

    def __len__(self):
        return len(self.samples)

    def __getitem__(self, index: int):
        input_ids, output_ids = self.samples[index]

        input_npad = self.max_input_len - len(input_ids)
        attention_mask = [1]*len(input_ids) + [0]*input_npad
        input_ids = input_ids + input_npad * [self.pad_token_id]

        output_npad = self.max_output_len - len(output_ids)
        labels = output_ids + output_npad * [-100]

        return {'input_ids': torch.LongTensor(input_ids),
                'attention_mask': attention_mask,
                'labels': torch.LongTensor(labels),
                }

def decode_labels(token_ids):
    labels = []
    for tx in token_ids:
        if tokenizer.eos_token_id in tx:
            tx = tx.tolist()
            tx = tx[:tx.index(tokenizer.eos_token_id)]

        try:
            text = tokenizer.decode(tx)
        except Exception as ex:
            print('Error for tokens: {}\n{}'.format(tx, ex))
            exit(1)

        labels.append(text == 'True')
    return labels


def compute_metrics(eval_pred):
    predictions, labels = eval_pred

    y_true = decode_labels(labels)
    y_pred = decode_labels(np.argmax(predictions[0], axis=2))

    f1 = sklearn.metrics.f1_score(y_true, y_pred)
    precision = sklearn.metrics.precision_score(y_true, y_pred)
    recall = sklearn.metrics.recall_score(y_true, y_pred)

    cm = sklearn.metrics.confusion_matrix(y_true=y_true, y_pred=y_pred, labels=[False, True])
    TN = cm[0, 0]
    FP = cm[0, 1]
    FN = cm[1, 0]
    TP = cm[1, 1]

    N1 = sum((y is True) for y in y_true)
    N0 = sum((y is False) for y in y_true)

    FPR = FP / float(N1)
    FNR = FN / float(N0)

    return {"f1": f1, 'precision': precision, 'recall': recall, 'FPR': FPR, 'FNR': FNR}


@dataclass
class ModelArguments:
    """
    Arguments pertaining to which model/config/tokenizer we are going to fine-tune, or train from scratch.
    """
    model_name_or_path: Optional[str] = field(
        default='ai-forever/FRED-T5-1.7B',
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
        metadata={"help": "Max number of train samples to load"}
    )

    max_input_tokens: Optional[int] = field(
        default=-1,
        metadata={"help": "Max number of tokens in a promp; longer samples are abandoned."}
    ),

    prepend_prompt: Optional[str] = field(
        default='',
        metadata={"help": "Prepend input text with this string"}
    )


@dataclass
class ExperimenControlArguments:
    num_runs: Optional[int] = field(
        default=1,
        metadata={"help": "Number of train-evaluation runs; values >1 are for calculation of confidence intervals"}
    )


def _get_infinite_schedule_with_warmup_and_cooldown_lr_lambda(current_step: int, *, num_warmup_steps: int, num_training_steps: int):
    if current_step < num_warmup_steps:
        # warm-up period: lr raises from 0
        return float(current_step+1.0) / float(max(1, num_warmup_steps))

    if current_step > (num_training_steps-2*num_warmup_steps):
        # cool-down period
        f = (num_training_steps - current_step) / float(max(1, 2*num_warmup_steps))
        return max(1e-8, f)

    return 1.0


class TrainerForCoolDownLRSchedule(transformers.Trainer):
    def __init__(self,
        model,
        args,
        tokenizer,
        data_collator,
        train_dataset,
        eval_dataset=None,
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
        while val_samples:
            batch = val_samples[:batch_size]
            val_samples = val_samples[batch_size:]

            xx = tokenizer([s['input_text'] for s in batch], truncation=False, padding="longest", return_tensors='pt').to(device)
            #x = torch.tensor(xx['input_ids']).to(device)

            y_true2.extend([bool(z['label']) for z in batch])

            #y_pred = model(input_ids=xx.input_ids, attention_mask=xx.attention_mask).logits.cpu().numpy()
            #y_pred2.extend(y_pred.squeeze(axis=1).tolist())
            out_ids = model.generate(input_ids=xx.input_ids.to(model.device),
                                     eos_token_id=tokenizer.eos_token_id,
                                     max_new_tokens=10)
            for o in out_ids.cpu().tolist():
                o = o[1:]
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
    parser = HfArgumentParser((ModelArguments, DataSetArguments, TrainingArguments, ExperimenControlArguments))

    if sys.argv[-1].endswith('.yaml'):
        config_file = os.path.abspath(sys.argv[-1])
        logging.info('Loading parameters from config file %s', config_file)
        training_config = OmegaConf.load(config_file)
        model_args, data_args, training_args, exp_args = parser.parse_dict(training_config)
    elif sys.argv[-1].endswith(".json"):
        config_file = os.path.abspath(sys.argv[-1])
        logging.info('Loading parameters from config file %s', config_file)
        model_args, data_args, training_args, exp_args = parser.parse_json_file(json_file=config_file)
    else:
        model_args, data_args, training_args, exp_args = parser.parse_args_into_dataclasses()

    if not training_args.optim:
        training_args.optim = "adafactor"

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

    if training_args.local_rank in (0, -1):
        if os.path.exists(training_args.output_dir):
            # Удаляем старые логи tensorboard
            tensorboard_dir = os.path.join(training_args.output_dir, 'runs')
            if os.path.exists(tensorboard_dir):
                logger.info('Removing "%s"', tensorboard_dir)
                shutil.rmtree(tensorboard_dir)
        else:
            os.mkdir(training_args.output_dir)

        # Сохраним параметры тренировки
        with open(os.path.join(training_args.output_dir, 'finetune_args.json'), 'w') as f:
            args = {**dataclasses.asdict(model_args), **dataclasses.asdict(data_args), **dataclasses.asdict(training_args)}
            json.dump(args, f, indent=4)

    device = training_args.device
    logger.info('device={}'.format(device))

    pretrained_model_name = model_args.model_name_or_path

    logger.info('Loading pretrained model "%s"', pretrained_model_name)
    tokenizer = transformers.AutoTokenizer.from_pretrained(pretrained_model_name)

    tokenizer.add_special_tokens({'bos_token': '<s>', 'eos_token': '</s>', 'pad_token': '<pad>'})

    logger.info('Loading dataset "%s"...', data_args.test_dataset_path)
    test_samples = load_samples(data_args.test_dataset_path, data_args, training_args, tokenizer)
    # Ограничим кол-во сэмплов на валидации, чтобы не сталкиваться с OOM
    domain_samples = collections.defaultdict(list)
    for sample in test_samples:
        domain_samples[sample['domain']].append(sample)

    test_samples = []
    for domain, samples in domain_samples.items():
        #samples = random.sample(samples, k=len(samples))[:2000]
        test_samples.extend(samples)
    logger.info('Test samples: %d', len(test_samples))

    logger.info('Loading dataset "%s"...', data_args.dataset_path)
    train_samples = load_samples(data_args.dataset_path, data_args, training_args, tokenizer)
    logger.info('Train samples: %d', len(train_samples))

    min_output_tokens = min(len(sample['output_tokens']) for sample in train_samples)
    max_output_tokens = max(len(sample['output_tokens']) for sample in train_samples)
    logger.info('min_output_tokens=%d max_output_tokens=%d', min_output_tokens, max_output_tokens)

    tokenizer.save_pretrained(training_args.output_dir)

    model = transformers.T5ForConditionalGeneration.from_pretrained(pretrained_model_name)
    #model.resize_token_embeddings(len(tokenizer))
    #model.to(device)

    train_dataset = FinetuneDataset(train_samples, tokenizer)
    test_dataset = FinetuneDataset(test_samples, tokenizer)

    if training_args.lr_scheduler_type == 'constant' and training_args.warmup_steps > 0:
        # Делаем расписание lr с warmup и cooldown
        logging.info('Using TrainerForCoolDownLRSchedule class')
        trainer_class = TrainerForCoolDownLRSchedule
    else:
        trainer_class = Trainer
        logging.info('Using transformers.Trainer class')

    runs_results = []
    train_elapsed_times = []
    test_elapsed_times = []
    start_time = time.time()

    for irun in range(exp_args.num_runs):
        logger.info('Start run#%d', irun+1)

        trainer = trainer_class(
            model=model,
            args=training_args,
            train_dataset=train_dataset,
            eval_dataset=test_dataset,
            tokenizer=tokenizer,
            data_collator=None,
            compute_metrics=compute_metrics,
            #callbacks=[printer]  #[EarlyStoppingCallback(early_stopping_patience=5)]
        )

        logger.info('Start training...')
        train_start_time = time.time()
        train_result = trainer.train()
        train_end_time = time.time()
        train_elapsed_times.append(train_end_time - train_start_time)

        logger.info(f'Saving the model and tokenizer to %s', training_args.output_dir)
        trainer.save_model(output_dir=training_args.output_dir)

        metrics = train_result.metrics
        trainer.log_metrics("train", metrics)
        trainer.save_metrics("train", metrics)

        if training_args.local_rank in (0, -1):
            logger.info('Final assessment on test dataset...')

            logger.info('Loading dataset "%s"...', data_args.test_dataset_path)
            test_samples = load_samples(data_args.test_dataset_path, data_args, training_args, tokenizer)

            device = training_args.device
            #filter_domains = ['RUPOR poetry', 'RUPOR prose', 'SAGE RUSpellRU', 'SAGE MultidomainGold']
            domain_population = collections.Counter(s['domain'] for s in test_samples)
            domain_metrics = []
            test_start_time = time.time()
            for domain, population in domain_population.most_common():
                if True:  #domain in filter_domains:
                    #logging.info('Assessment for %s...', domain)
                    domain_samples = [s for s in test_samples if s['domain']==domain]

                    n0 = sum((s['label']==0) for s in domain_samples)
                    n1 = sum((s['label'] == 1) for s in domain_samples)
                    if n0 == 0 or n1 == 0:
                        continue

                    domain_samples_0 = [s for s in domain_samples if s['label'] == 0]
                    domain_samples_1 = [s for s in domain_samples if s['label'] == 1]
                    nlimit = min(n0, n1)
                    if nlimit < n0:
                        domain_samples_0 = random.sample(domain_samples_0, k=nlimit)
                    if nlimit < n1:
                        domain_samples_1 = random.sample(domain_samples_1, k=nlimit)
                    domain_samples = domain_samples_0 + domain_samples_1

                    logging.info('Start evaluation on %d samples of domain %s', len(domain_samples), domain)
                    test_metrics = validate(model, device, domain_samples, batch_size=training_args.per_device_eval_batch_size, domain_name=domain)
                    domain_metrics.append({'domain': domain, 'test_metrics': test_metrics, 'population': domain_population[domain]})

            #samples = test_samples
            #test_metrics = validate(model, device, samples, batch_size=training_args.per_device_eval_batch_size)
            #domain_metrics.append(('TOTAL', test_metrics, len(samples)))

            test_end_time = time.time()
            test_elapsed_times.append(test_end_time - test_start_time)
            runs_results.append(domain_metrics)

            # --- Rewrite result files after each run ---

            results_fp = os.path.join(training_args.output_dir, f'test_results.{encode_model_name(model_args.model_name_or_path)}')

            with open(results_fp+'.json', 'w') as f:
                json.dump(runs_results, f, indent=4)

            with open(results_fp+'.md', 'w') as wrt:
                wrt.write('Base model: `{}`  \n'.format(model_args.model_name_or_path))
                wrt.write('Trainable parameters: {}\n'.format(calculate_parameters(model)))

                wrt.write('\n\nTrainingArguments:\n')
                for key, val in training_args.__dict__.items():
                    wrt.write(f'{key} = {val}\n')

                wrt.write('\n\n## Results of the runs\n\n')
                for iresult, run_results in enumerate(runs_results, start=1):
                    table = [['Domain', 'Population', 'F<sub>1</sub>', 'F<sub>0.5</sub>', 'Precision', 'Recall', 'FPR', 'FNR']]
                    for record in run_results:
                        domain = record['domain']
                        metrics = record['test_metrics']
                        population = record['population']
                        table.append((domain, population, round(metrics['f1'], 3), round(metrics['f05'], 3),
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
                                    f05s.append(record['test_metrics']['f05'])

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

    logger.info('All done :)')
