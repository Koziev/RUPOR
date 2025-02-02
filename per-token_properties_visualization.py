import json
import random
import itertools
import logging
import pandas as pd
import numpy as np
import os
import collections
import sklearn.model_selection
import math
import tqdm
from typing import Any, Dict, List, Optional, Tuple, Union
import torch
import transformers
import terminaltables



class TokenExplorer_Decoder(object):
    def __init__(self, model_name_or_path, device):
        self.device = device
        self.tokenizer = transformers.AutoTokenizer.from_pretrained(model_name_or_path)
        self.tokenizer.add_special_tokens({'bos_token': '<s>', 'eos_token': '</s>', 'pad_token': '<pad>'})
        self.model = transformers.AutoModelForCausalLM.from_pretrained(model_name_or_path, device_map="cuda:0", torch_dtype=torch.half)
        self.model.eval()
        #self.model.to(device)

    def explore(self, text):
        tx = self.tokenizer.encode('<s>' + text + '</s>', add_special_tokens=False)

        t = torch.tensor(tx, dtype=torch.long, device=self.model.device).unsqueeze(0)
        with torch.no_grad():
            outputs = self.model(t, labels=t)

        token_scores = []
        entropy_deltas = []
        total_entropy = 0.0

        for i in range(len(tx)):
            token = tx[i]

            if i == 0:
                #token_scores.append((token, 0.0, 0.0, 0.0, 1.0))
                pass
            else:
                # средняя ожидаемая и фактическая энтропия
                scores = outputs.logits[0, i - 1]  # предыдущий шаг дает распределение вер-тей токенов в этом шаге
                log_p = torch.nn.functional.log_softmax(scores, dim=-1)
                p = torch.exp(log_p)
                mean_expected_entropy = -(log_p * p).nansum(-1, keepdim=True)[0].item()
                token_entropy = -log_p[token].item()
                token_p = p[token].item()
                entropy_delta = token_entropy - mean_expected_entropy

                n_possible_states = int(math.exp(mean_expected_entropy))

                cumulative_p = sum(sorted(p.tolist(), reverse=True)[:n_possible_states])

                # Определим место фактического токена среди всех возможных токенов, отсортированных по убыванию вероятности
                rx = sorted(list(enumerate(p.tolist())), key=lambda z: -z[1])
                token_rank = next(rank for rank, (i, p) in enumerate(rx, start=1) if i == token)

                # Oddballness https://arxiv.org/pdf/2409.03046
                oddballness = sum((pj-token_p) for pj in p.tolist() if pj > token_p)

                token_scores.append({'token': self.tokenizer.decode(token),
                                     'oddballness': oddballness,
                                     'mean_expected_entropy': mean_expected_entropy,
                                     'n_possible_states': n_possible_states,
                                     'entropy_delta': entropy_delta,
                                     'token_p': token_p,
                                     'cumulative_p': cumulative_p,
                                     'token_rank': token_rank})
                entropy_deltas.append(entropy_delta)
                total_entropy += token_entropy

        return token_scores, total_entropy


class TokenExplorer_Encoder(object):
    def __init__(self, model_name_or_path, device):
        self.device = device
        self.tokenizer = transformers.AutoTokenizer.from_pretrained(model_name_or_path)
        self.tokenizer.add_special_tokens({'bos_token': '<s>', 'eos_token': '</s>', 'pad_token': '<pad>'})
        self.model = transformers.AutoModelForMaskedLM.from_pretrained(model_name_or_path, device_map="cuda:0", torch_dtype=torch.half)
        self.model.eval()

    def explore(self, text):
        tx = self.tokenizer.encode('<s>' + text + '</s>', add_special_tokens=False)

        t = torch.tensor(tx, dtype=torch.long, device=self.model.device).unsqueeze(0)
        with torch.no_grad():
            outputs = self.model(t, labels=t)

        token_scores = []
        entropy_deltas = []
        total_entropy = 0.0

        for i in range(len(tx)):
            token = tx[i]

            if i == 0:
                #token_scores.append((token, 0.0, 0.0, 0.0, 1.0))
                pass
            else:
                # средняя ожидаемая и фактическая энтропия
                scores = outputs.logits[0, i - 1]  # предыдущий шаг дает распределение вер-тей токенов в этом шаге
                log_p = torch.nn.functional.log_softmax(scores, dim=-1)
                p = torch.exp(log_p)
                mean_expected_entropy = -(log_p * p).nansum(-1, keepdim=True)[0].item()
                token_entropy = -log_p[token].item()
                token_p = p[token].item()
                entropy_delta = token_entropy - mean_expected_entropy

                n_possible_states = int(math.exp(mean_expected_entropy))

                cumulative_p = sum(sorted(p.tolist(), reverse=True)[:n_possible_states])

                # Определим место фактического токена среди всех возможных токенов, отсортированных по убыванию вероятности
                rx = sorted(list(enumerate(p.tolist())), key=lambda z: -z[1])
                token_rank = next(rank for rank, (i, p) in enumerate(rx, start=1) if i == token)

                # Oddballness https://arxiv.org/pdf/2409.03046
                oddballness = sum((pj-token_p) for pj in p.tolist() if pj > token_p)

                token_scores.append({'token': self.tokenizer.decode(token),
                                     'oddballness': oddballness,
                                     'mean_expected_entropy': mean_expected_entropy,
                                     'n_possible_states': n_possible_states,
                                     'entropy_delta': entropy_delta,
                                     'token_p': token_p,
                                     'cumulative_p': cumulative_p,
                                     'token_rank': token_rank})
                entropy_deltas.append(entropy_delta)
                total_entropy += token_entropy

        return token_scores, total_entropy



if __name__ == '__main__':
    proj_dir = os.path.expanduser('~/polygon/text_generator')

    scoring_model = 'Qwen/Qwen2.5-3B'
    #scoring_model = '/media/inkoziev/corpora/GigaR/gigar-1B'
    explorer = TokenExplorer_Decoder(scoring_model, device="cuda:0")

    #scoring_model = 'sberbank-ai/ruRoberta-large'
    #scoring_model_name = 'xlm-roberta-base'
    #scoring_model_name = 'microsoft/deberta-v2-xlarge'
    #scoring_model_name = 'xlm-roberta-large'
    #explorer = TokenExplorer_Encoder(scoring_model, device="cuda:0")

    poem = """Twinkle, twinkle, little star,
How It wonder what you are!
Up above the world so high,
Like a diamond in the sky."""

    token_props, total_entropy = explorer.explore(poem)

    table = [['i', 'token', 'p(token)', 'rank(token)', 'mean expected entropy', 'num possible states', 'cumulative p',
              'entropy delta']]
    for i, props in enumerate(token_props[:-1], start=1):
        token_str = props['token']
        if token_str == '\n':
            token_str = '\\n'
        table.append((str(i), token_str, '{:8.2e}'.format(props['token_p']), str(props['token_rank']),
                      '{:6.3f}'.format(props['mean_expected_entropy']), props['n_possible_states'], '{:8.2e}'.format(props['cumulative_p']),
                      '{:6.3f}'.format(props['entropy_delta'])))

    t = terminaltables.AsciiTable(table)
    # t.inner_row_border = True
    print(t.table)
