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


class PerplexityScorer(object):
    def __init__(self, device, model_name):
        self.device = device
        self.model_name = model_name
        self.tokenizer = transformers.AutoTokenizer.from_pretrained(model_name)
        self.tokenizer.add_special_tokens({'bos_token': '<s>', 'eos_token': '</s>', 'pad_token': '<pad>'})

        self.model = transformers.AutoModelForCausalLM.from_pretrained(model_name, torch_dtype=torch.bfloat16, attn_implementation="flash_attention_2")
        self.max_len = self.model.config.max_position_embeddings
        self.pad_token_id = self.tokenizer.eos_token_id
        #self.max_len = self.model.config.n_positions

        if self.pad_token_id is None:
            self.pad_token_id = self.tokenizer.eos_token_id

        self.model.to(device)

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
        return pplx


if __name__ == '__main__':
    ppl_scorer = PerplexityScorer(device="cuda:0", model_name='Qwen/Qwen2.5-3B')

    poems = ["""Twinkle, twinkle, little star,
How I wonder what you are!
Up above the world so high,
Like a diamond in the sky.""",

             """Twinkle, twinkle, little star,
How It wonder what you are!
Up above the world so high,
Like a diamond in the sky.""",

             """Twinkle, twinkle, little bat!
How I wonder what you’re at!
Up above the world you fly,
Like a teatray in the sky.""",

             """Twinkle, twinkle, little star,
I wanna hit you with a car,
Throw you off a bridge so high,
Hope you break your neck and die.""",

             #"""Ringo, Ringo, Ringo Starr!
#How I wonder what you are!
#Underneath that mop of hair,
#Ringo, are you really there?"""
             ]

    ppls = ppl_scorer.calc_ppl2(poems)

    for poem, ppl in zip(poems, ppls):
        print(f'POEM:\n{poem}\n\nPPL: {ppl}')
        print('-'*80)



