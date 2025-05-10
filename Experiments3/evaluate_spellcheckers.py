import json
import collections
import random
import os
import torch
import tqdm
import re
import numpy as np

from sklearn.utils import resample
import sklearn.metrics
import transformers
import terminaltables
from pyaspeller import YandexSpeller


class QwenInstructGED(object):
    def __init__(self, model_name_or_path, device, token):
        self.tokenizer = transformers.AutoTokenizer.from_pretrained(model_name_or_path, token=token)
        #self.tokenizer.add_special_tokens({'bos_token': '<s>', 'eos_token': '</s>', 'pad_token': '<pad>'})
        self.model = transformers.AutoModelForCausalLM.from_pretrained(model_name_or_path, device_map=device, torch_dtype=torch.half, token=token)
        self.model.eval()

    def is_corrupted(self, text: str) -> bool:
        prompt = 'Проанализируй грамматику и правописание в приведенном ниже тексте. Если в тексте есть ошибки грамматики и правописания, то перечисли их. Если ошибок грамматики и правописания нет, то выдай только строку "ошибок нет".\n\n' + text
        #prompt = 'Analyze the grammar and spelling in the text below. If the text contains grammar or spelling errors, list them. If there are no grammar or spelling errors, print only the text "no errors" and no additional text.\n\n' + text

        messages = [
            {"role": "user", "content": prompt},
        ]

        input_ids = self.tokenizer.apply_chat_template(
            messages,
            add_generation_prompt=True,
            return_tensors="pt"
        ).to(self.model.device)

        outputs = self.model.generate(
            input_ids,
            max_new_tokens=256,
            eos_token_id=self.tokenizer.eos_token_id,
            pad_token_id=self.tokenizer.pad_token_id
        )

        output_text = self.tokenizer.decode(outputs[0][input_ids.shape[1]:], skip_special_tokens=True)
        if re.search(r'(ошибок нет|no errors)', output_text, flags=re.I):
            return False
        #if re.search(r'no errors', output_text, flags=re.I):
        #    return False
        return True


class GigaChat20BInstruct(object):
    def __init__(self, model_name_or_path, device="cuda:0", token=None):
        self.tokenizer = transformers.AutoTokenizer.from_pretrained(model_name_or_path, trust_remote_code=True)
        self.model = transformers.AutoModelForCausalLM.from_pretrained(model_name_or_path,
                                                                       trust_remote_code=True,
                                                                       torch_dtype=torch.bfloat16,
                                                                       device_map=device)
        self.model.generation_config = transformers.GenerationConfig.from_pretrained(model_name_or_path)

    def is_corrupted(self, text: str) -> bool:
        prompt = 'Проанализируй грамматику и правописание в приведенном ниже тексте. Если в тексте есть грамматическая или орфографическая ошибка, то выведи "есть ошибки". Если ошибок грамматики и правописания нет, то выведи только "ошибок нет".\n\n' + text

        messages = [
            {"role": "user", "content": prompt}
        ]
        input_tensor = self.tokenizer.apply_chat_template(messages, add_generation_prompt=True, return_tensors="pt")
        outputs = self.model.generate(input_tensor.to(self.model.device), max_new_tokens=500)
        output1 = outputs[0][input_tensor.shape[1]:]
        output_text = self.tokenizer.decode(output1, skip_special_tokens=False)

        if '<|message_sep|>' in output_text:
            output_text = output_text[:output_text.index('<|message_sep|>')]

       
        if re.search(r'ошибок.+\bнет\b', output_text, flags=re.I):
            print('\nOUTPUT False: {}\n'.format(output_text))
            return False
        #if re.search(r'no errors', output_text, flags=re.I):
        #    return False
        #print('\nOUTPUT True: {}\n'.format(output_text))
        return True


if __name__ == '__main__':
    proj_dir = os.path.expanduser('~/polygon/text_generator')

    NUM_TEST_SAMPLES = 1000
    MAX_TEXT_LENGTH = 1000

    report_dir = 'results/Spellcheckers'
    os.makedirs(report_dir, exist_ok=True)

    with open('datasets/sft_dataset.test.json') as f:
        test_dataset = json.load(f)

    domains = ["RUPOR poetry", "RUPOR prose", "SAGE MultidomainGold", "SAGE RUSpellRU",] # "RuCoLa", "JFLEG (en)", "CoLa"]
    domain_samples = dict()
    for domain in domains:
        print(f'Start processing domain "{domain}"...')

        filtered_dataset = [s for s in test_dataset if len(s['text']) <= 500]
        filtered_dataset = [s for s in filtered_dataset if s['domain'] == domain]

        filtered_dataset_0 = [s for s in filtered_dataset if s['label'] == 0]
        filtered_dataset_1 = [s for s in filtered_dataset if s['label'] == 1]
        nlimit = min(NUM_TEST_SAMPLES // 2, len(filtered_dataset_0), len(filtered_dataset_1))

        if len(filtered_dataset_0) > nlimit:
            filtered_dataset_0 = random.sample(filtered_dataset_0, k=nlimit)

        if len(filtered_dataset_1) > nlimit:
            filtered_dataset_1 = random.sample(filtered_dataset_1, k=nlimit)
        filtered_dataset = filtered_dataset_0 + filtered_dataset_1

        sources = []
        is_corruptedx = []
        for sample in filtered_dataset:
            sources.append(sample['text'])
            is_corruptedx.append(sample['label'])

        domain_samples[domain] = list(zip(sources, is_corruptedx))
        print('Domain: {} population: {}'.format(domain, len(filtered_dataset)))


    # =========================== YandexSpeller ==========================
    output_fp = os.path.join(report_dir, 'YandexSpeller.md')
    if not os.path.exists(output_fp):
        speller = YandexSpeller()

        with open(output_fp, 'w') as wrt:
            wrt.write(f'NUM_TEST_SAMPLES={NUM_TEST_SAMPLES}\n\n')

            for domain, Xy in domain_samples.items():
                y_truex = [z[1] for z in Xy]

                y_preds = []
                for input_text, is_corrupted_true in tqdm.tqdm(Xy, total=len(Xy), desc='YandexSpeller:'+domain):
                    try:
                        ya_output = speller.spelled(input_text)
                        is_corrupted_pred = ya_output.strip() != input_text.strip()
                        y_preds.append(is_corrupted_pred)
                    except Exception as ex:
                        print(ex)

                f05 = sklearn.metrics.fbeta_score(y_true=y_truex, y_pred=y_preds, beta=0.5)

                wrt.write('Domain: {}   F<sub>0.5</sub>: {}\n'.format(domain, f05))
                wrt.flush()

    # =========================== PoeticSpellchecker ==========================
    if True:
        from generative_poetry.udpipe_parser import UdpipeParser
        from generative_poetry.spellcheck import PoeticSpellchecker

        output_fp = os.path.join(report_dir, 'PoeticSpellchecker.md')
        if not os.path.exists(output_fp):
            parser = UdpipeParser()
            parser.load(os.path.join(proj_dir, 'models'))

            schecker = PoeticSpellchecker(parser)
            schecker.load(os.path.join(proj_dir, 'data/speller'))

            results = []
            for domain, Xy in domain_samples.items():
                y_truex = [z[1] for z in Xy]

                y_preds = []
                for input_text, is_corrupted_true in tqdm.tqdm(Xy, total=len(Xy), desc='PoeticSpellchecker:'+domain):
                    pred_text, fixups = schecker.fix(input_text)
                    is_corrupted_pred = len(fixups)>0
                    y_preds.append(is_corrupted_pred)

                f1 = sklearn.metrics.f1_score(y_true=y_truex, y_pred=y_preds)
                f05 = sklearn.metrics.fbeta_score(y_true=y_truex, y_pred=y_preds, beta=0.5)
                precision = sklearn.metrics.precision_score(y_true=y_truex, y_pred=y_preds)
                recall = sklearn.metrics.recall_score(y_true=y_truex, y_pred=y_preds)
                results.append((domain, round(f05, 2), round(f1, 2), round(precision, 2), round(recall, 2)))

            with open(output_fp, 'w') as wrt:
                wrt.write(f'NUM_SAMPLES_PER_DOMAIN={NUM_TEST_SAMPLES}\n\n')
                result_table = [['Domain', 'F<sub>0.5</sub>', 'F<sub>1</sub>', 'Precision', 'Recall']]
                result_table.extend(results)
                wrt.write(terminaltables.GithubFlavoredMarkdownTable(result_table).table + '\n\n')


    # ============================== Instruct LLMs ============================
    models = [
              #("Qwen/Qwen2.5-1.5B-Instruct", QwenInstructGED),
              ("Qwen/Qwen2.5-3B-Instruct", QwenInstructGED),
              ("t-tech/T-lite-it-1.0", QwenInstructGED),
              ("mistralai/Mistral-7B-Instruct-v0.3", QwenInstructGED),
              #("ai-sage/GigaChat-20B-A3B-instruct-v1.5-bf16", GigaChat20BInstruct),
              ]

    token = None
    for model_name_of_path, class_ctor in models:
        output_fp = os.path.join(report_dir, '{}.md'.format(model_name_of_path.split('/')[-1]))
        if not os.path.exists(output_fp):
            print(f'Model: {model_name_of_path}')

            if token is None:
                token = input('Enter HF model access token:> ')

            qwen_ged = class_ctor(model_name_or_path=model_name_of_path, device="cuda:0", token=token)
            # НАЧАЛО ОТЛАДКИ
            #r = qwen_ged.is_corrupted("Кошка ловит мышку.")
            # КОНЕЦ ОТЛАДКИ

            results = []
            results_bootstrap = []

            for domain, Xy in domain_samples.items():
                y_truex = [z[1] for z in Xy]

                y_preds = []
                for input_text, is_corrupted_true in tqdm.tqdm(Xy, total=len(Xy), desc=model_name_of_path + ':' + domain):
                    is_corrupted_pred = qwen_ged.is_corrupted(input_text)
                    y_preds.append(is_corrupted_pred)

                f1 = sklearn.metrics.f1_score(y_true=y_truex, y_pred=y_preds)
                f05 = sklearn.metrics.fbeta_score(y_true=y_truex, y_pred=y_preds, beta=0.5)
                precision = sklearn.metrics.precision_score(y_true=y_truex, y_pred=y_preds)
                recall = sklearn.metrics.recall_score(y_true=y_truex, y_pred=y_preds)
                n0 = sum((y == 0) for y in y_truex)
                n1 = sum((y == 1) for y in y_truex)
                results.append((domain, round(f05, 2), round(f1, 2), round(precision, 2), round(recall, 2), n0, n1))

                # Define the number of bootstrap iterations
                B = 1000

                # Initialize an array to store accuracy scores
                f05_scores = np.zeros(B)

                # Bootstrap resampling
                for b in range(B):
                    # Resample with replacement
                    #sample_prompts, sample_labels, sample_predictions = resample(prompts, labels, predictions, replace=True)
                    sample_labels, sample_predictions = resample(y_truex, y_preds, replace=True)

                    # Compute F0.5 for this sample
                    #accuracy = np.mean(np.array(sample_labels) == np.array(sample_predictions))
                    f05 = sklearn.metrics.fbeta_score(y_true=sample_labels, y_pred=sample_predictions, beta=0.5)
                    f05_scores[b] = f05

                # Compute mean accuracy and confidence interval
                mean_f05 = np.mean(f05_scores)
                std_f05 = np.std(f05_scores)
                confidence_interval = np.percentile(f05_scores, [2.5, 97.5])
                results_bootstrap.append((domain, round(mean_f05, 3), round(std_f05, 3), '{} {}'.format(round(confidence_interval[0], 3), round(confidence_interval[1], 3))))

                with open(output_fp, 'w') as wrt:
                    wrt.write('Model: {}\n'.format(model_name_of_path))
                    wrt.write(f'NUM_SAMPLES_PER_DOMAIN={NUM_TEST_SAMPLES}\n\n')
                    result_table = [['Domain', 'F<sub>0.5</sub>', 'F<sub>1</sub>', 'Precision', 'Recall', 'support<sub>0</sub>', 'support<sub>1</sub>']]
                    result_table.extend(results)
                    wrt.write(terminaltables.GithubFlavoredMarkdownTable(result_table).table + '\n\n')

                    wrt.write('\n\n#### Bootstrap results:\n')
                    result_table = [['Domain', 'mean F<sub>0.5</sub>', 'std F<sub>1</sub>', '95% Confidence Interval']]
                    result_table.extend(results_bootstrap)
                    wrt.write(terminaltables.GithubFlavoredMarkdownTable(result_table).table + '\n\n')
