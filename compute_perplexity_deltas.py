import os
import re
import traceback
import typing
import collections
import random
import json
import math
import pandas as pd
import datasets

import terminaltables
import torch
import transformers
from torch.nn import CrossEntropyLoss

import tqdm
import numpy as np
import scipy.stats
import matplotlib.pyplot as plt


def is_cyr(s: str) -> bool:
    return re.match(r'^[абвгдеёжзийклмнопрстуфхцчшщъыьэюя]+$', s, re.I) is not None


class PerplexityScorer(object):
    def __init__(self, device, model_name='sberbank-ai/rugpt3medium_based_on_gpt2'):
        self.device = device
        self.model_name = model_name
        self.tokenizer = transformers.AutoTokenizer.from_pretrained(model_name)
        self.tokenizer.add_special_tokens({'bos_token': '<s>', 'eos_token': '</s>', 'pad_token': '<pad>'})

        self.model = transformers.AutoModelForCausalLM.from_pretrained(model_name, torch_dtype=torch.bfloat16, device_map=device, attn_implementation="flash_attention_2")
        self.max_len = self.model.config.max_position_embeddings
        self.pad_token_id = self.tokenizer.eos_token_id
        #self.max_len = self.model.config.n_positions

        if self.pad_token_id is None:
            self.pad_token_id = self.tokenizer.eos_token_id

        #self.model.to(device)

    def pad_tokens(self, tokens, max_len):
        l = len(tokens)
        return tokens + [self.pad_token_id] * (max_len - l)

    def calc_ppl(self, text) -> float:
        encoded_text = self.tokenizer.encode(text, truncation=True, max_length=self.max_len)
        t = torch.tensor(encoded_text, dtype=torch.long, device=self.device).unsqueeze(0)
        with torch.no_grad():
            loss = self.model(t, labels=t)
        perplexity = math.exp(loss[0].item())
        return perplexity

    def calc_ppl2(self, texts) -> float:
        encoded_texts = [self.tokenizer.encode('<s>' + text + '</s>') for text in texts]
        max_len = max(map(len, encoded_texts))
        padded_texts = [self.pad_tokens(tokens, max_len) for tokens in encoded_texts]
        input_ids = torch.tensor(padded_texts, dtype=torch.long, device=self.device)

        target_ids = input_ids.clone()
        for row, tokens in enumerate(encoded_texts):
            target_ids[row, len(tokens):] = -100

        losses = []
        with torch.no_grad():
            o = self.model(input_ids)
            for irow in range(len(texts)):
                # Shift so that tokens < n predict n
                shift_logits = o.logits[irow, :-1, :].contiguous()
                shift_labels = target_ids[irow, 1:].contiguous()
                # Flatten the tokens
                loss_fct = CrossEntropyLoss()
                loss = loss_fct(shift_logits.view(-1, shift_logits.size(-1)), shift_labels.view(-1))
                losses.append(loss)

        pplx = [math.exp(l) for l in losses]
        return pplx, list(map(len, encoded_texts))


if __name__ == '__main__':
    proj_dir = os.path.expanduser('~/polygon/text_generator')
    tmp_dir = os.path.join(proj_dir, 'tmp')
    models_dir = os.path.join(proj_dir, 'models')
    data_dir = os.path.join(proj_dir, 'data')

    with open('datasets/pairs.json') as f:
        pairs = json.load(f)

    # --------------------------------------------------------------------------------------------

    domain_pairs = collections.defaultdict(list)
    for pair in pairs:
        domain_pairs[pair['domain']].append(pair)

    # --------------------------------------------------------------------------------------------

    ppl_scorer = PerplexityScorer(device="cuda:0", model_name='Qwen/Qwen2.5-3B')

    # Accumulation of ppl(corrupted)-ppl(fixed) for different domains and datasets
    delta_ppl = collections.defaultdict(list)
    delta_ppl_elongation = collections.defaultdict(list)
    delta_ppl_samelength = collections.defaultdict(list)
    delta_ppl_shortening = collections.defaultdict(list)

    # Accumulation of perplexity for corrupted and fixed texts
    ppls_corrupted = collections.defaultdict(list)
    ppls_fixed = collections.defaultdict(list)

    points = []

    for domain, pairs in domain_pairs.items():
        pairs = pairs[:10000]
        for pair in tqdm.tqdm(pairs, desc=domain):
            ppls, num_tokens = ppl_scorer.calc_ppl2([pair['corrupted_text'], pair['fixed_text']])

            ppl_corrupted, ppl_fixed = ppls

            points.append({'text': pair['fixed_text'],
                           'is_valid': True,
                           'num_tokens': num_tokens[1],
                           'domain': pair['domain'],
                           'ppl': ppl_fixed})

            d_ppl = ppl_corrupted - ppl_fixed

            delta_length = num_tokens[0] - num_tokens[1]

            delta_ppl[pair['domain']].append(d_ppl)

            if delta_length > 0:
                # Fixed text is longer than corrupted
                delta_ppl_elongation[pair['domain']].append(d_ppl)
            elif delta_length < 0:
                # Fixed text is shorter than corrupted
                delta_ppl_shortening[pair['domain']].append(d_ppl)
            else:
                # Number of tokens the same for corrupted and fixed texts
                delta_ppl_samelength[pair['domain']].append(d_ppl)

            ppls_corrupted[pair['domain']].append(ppl_corrupted)
            ppls_fixed[pair['domain']].append(ppl_fixed)

    with open('results/delta_perplexity.txt', 'w') as wrt:
        wrt.write('% Average perplexity and change\n\n')
        for domain, deltas in delta_ppl.items():
            # Посчитаем, насколько различимы распределения значений ppl corrupted и fixed, используя тест Колмогорова-Смирнова.
            kstest_results = scipy.stats.kstest(ppls_corrupted[domain], ppls_fixed[domain])

            # Еще один способ посмотреть на различие распределений - расстояние Вассерштейна
            #wasser_dist = scipy.stats.wasserstein_distance(ppls_corrupted[domain], ppls_fixed[domain])

            n_gt = sum((delta > 0) for delta in deltas)
            n_lt = sum((delta < 0) for delta in deltas)
            n = len(deltas)
            wrt.write('{} & {} & {} & {} & {} & {} & {} & {} \\\\\n'.format(domain,
round(np.mean(ppls_corrupted[domain]), 1),
round(np.std(ppls_corrupted[domain]), 1),

round(np.mean(ppls_fixed[domain]), 1),
round(np.std(ppls_fixed[domain]), 1),

round(sum((delta > 0) for delta in deltas) / n, 2),
round(sum((delta < 0) for delta in deltas) / n, 2),

'{:6.1e}'.format(kstest_results.pvalue)
                                                                             ))

        wrt.write('\n\n% Change of perplexity with respect to token length change\n\n')
        for domain, deltas in delta_ppl.items():
            n = len(deltas)
            wrt.write('{} & {} & {} & {} & {} & {} & {} \\\\\n'.format(domain,
round(sum((delta > 0) for delta in delta_ppl_samelength[domain]) / n, 2),
round(sum((delta < 0) for delta in delta_ppl_samelength[domain]) / n, 2),
round(sum((delta > 0) for delta in delta_ppl_elongation[domain]) / n, 2),
round(sum((delta < 0) for delta in delta_ppl_elongation[domain]) / n, 2),
round(sum((delta > 0) for delta in delta_ppl_shortening[domain]) / n, 2),
round(sum((delta < 0) for delta in delta_ppl_shortening[domain]) / n, 2)
))

    # ----------------------------------------------------------------------------

    plt.figure(figsize=(8, 8))

    pearson_results = []
    for domain, marker, clr in [('RUPOR prose (ru)', '*', 'b'), ('RUPOR poetry (ru)', 'o', 'r'), ('JFLEG (en)', '+', 'g')]:
        x = [s['num_tokens'] for s in points if s['domain'] == domain]
        y = [s['ppl'] for s in points if s['domain'] == domain]
        _ = plt.scatter(x, y, marker=marker, s=25, alpha=0.5, label=domain)

        r = scipy.stats.pearsonr(x, y)
        pearson_results.append((domain, r.statistic, r.pvalue))

    #plt.title('Correlation of perplexity with token sequence length')
    plt.xscale('log')
    plt.yscale('log')
    plt.xlabel('Sequence length, tokens')
    plt.ylabel('Perplexity')

    plt.legend(loc='upper right', scatterpoints=3)
    plt.minorticks_on()
    plt.grid(visible=True, which='major', color='#444', linestyle='dashed')
    plt.grid(visible=True, which='minor', color='#ccc', linestyle='dotted')

    plt.savefig('results/correlation_perplexity_numtokens.png')

    with open('results/correlation_perplexity_numtokens.txt', 'w') as f:
        for domain, pearson_r, pearson_pvalue in pearson_results:
            f.write(f'{domain} & {round(pearson_r, 3)} & {pearson_pvalue} \\\\\n')

    print('All done :)')
