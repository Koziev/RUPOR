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
from sklearn.ensemble import GradientBoostingClassifier

import sklearn
import sklearn.mixture
import tqdm
import numpy as np
import scipy.stats
import matplotlib.pyplot as plt


class Embedder_Encoder(object):
    def __init__(self, model_name, device):
        self.device = device
        self.tokenizer = transformers.AutoTokenizer.from_pretrained(model_name)
        self.model = transformers.AutoModel.from_pretrained(model_name, torch_dtype=torch.bfloat16, device_map=device)
        self.model.eval()

    def preprocess_text(self, text):
        return text.replace('\n', ' ').replace('  ', ' ')

    def embed_text(self, text):
        encoded_input = self.tokenizer([self.tokenizer.cls_token + self.preprocess_text(text) + self.tokenizer.sep_token],
                                       add_special_tokens=False,
                                       padding=True,
                                       truncation=True,
                                       max_length=512,
                                       return_tensors='pt').to(self.device)

        with torch.no_grad():
            model_output = self.model(**encoded_input)

        token_embeddings = model_output[0]

        # We omit the first and last tokens (<CLS> and <SEP>)
        return token_embeddings[0, 1:-1, :].detach().cpu().to(torch.float).numpy().mean(axis=0).tolist()

    def embed_texts(self, texts):
        X = []
        for text in texts:
            X.append(self.embed_text(text))
        return X

#Mean Pooling - Take attention mask into account for correct averaging
def mean_pooling(model_output, attention_mask):
    token_embeddings = model_output[0] #First element of model_output contains all token embeddings
    input_mask_expanded = attention_mask.unsqueeze(-1).expand(token_embeddings.size()).float()
    sum_embeddings = torch.sum(token_embeddings * input_mask_expanded, 1)
    sum_mask = torch.clamp(input_mask_expanded.sum(1), min=1e-9)
    return sum_embeddings / sum_mask


class Embedder_Bert(object):
    def __init__(self, model_name, device):
        self.device = device
        self.tokenizer = transformers.AutoTokenizer.from_pretrained(model_name)
        self.model = transformers.AutoModel.from_pretrained(model_name, device_map=device) # , torch_dtype=torch.bfloat16
        self.model.eval()

    def preprocess_text(self, text):
        return text.replace('\n', ' ').replace('  ', ' ')

    def embed_text(self, text):
        encoded_input = self.tokenizer([self.tokenizer.cls_token + self.preprocess_text(text) + self.tokenizer.sep_token],
                                       add_special_tokens=False,
                                       padding=True,
                                       truncation=True,
                                       max_length=512,
                                       return_tensors='pt').to(self.device)

        with torch.no_grad():
            model_output = self.model(**encoded_input)

        token_embeddings = model_output[0]

        # We omit the first and last tokens (<CLS> and <SEP>)
        return token_embeddings[0, 1:-1, :].detach().cpu().to(torch.float).numpy().mean(axis=0).tolist()

    def embed_texts(self, texts):
        encoded_input = self.tokenizer([self.preprocess_text(text) for text in texts], padding=True, truncation=True, max_length=512, return_tensors='pt')

        # Compute token embeddings
        with torch.no_grad():
            model_output = self.model(**encoded_input.to(self.model.device))

        # Perform pooling. In this case, mean pooling
        sentence_embeddings = mean_pooling(model_output, encoded_input['attention_mask'])
        return sentence_embeddings.cpu().numpy()


if __name__ == '__main__':
    datasets = collections.defaultdict(list)

    with open('datasets/pairs.json') as f:
        for sample in json.load(f):
            if '(en)' not in sample['domain']:
                datasets[sample['domain']].append(sample)

    # --------------------------------------------------------------------------------------------

    embedder_model = 'ai-forever/ruRoberta-large'
    #embedder_model = 'FacebookAI/xlm-roberta-large'
    embedder = Embedder_Encoder(embedder_model, device="cuda:0")

    #embedder = Embedder_Bert("ai-forever/sbert_large_nlu_ru", device="cuda:0")

    dataset_deltas = dict()
    MAX_SAMPLES_PER_DOMAIN = 5000

    X = []
    y = []

    dataset_names = list(datasets.keys())
    dataset2index = dict((name, i) for i, name in enumerate(dataset_names))

    for dataset, samples in datasets.items():
        deltas = []
        if len(samples) > MAX_SAMPLES_PER_DOMAIN:
            samples = random.sample(samples, k=MAX_SAMPLES_PER_DOMAIN)
        for sample in tqdm.tqdm(samples, desc=dataset):
            vx = embedder.embed_texts([sample['fixed_text'], sample['corrupted_text']])
            delta = np.array(vx[0]) - np.array(vx[1])
            X.append(delta)
            y.append(dataset2index[dataset])

    X_train, X_test, y_train, y_test = sklearn.model_selection.train_test_split(X, y, test_size=0.2)

    if False:
        cl = GradientBoostingClassifier(  # loss='log_loss',
            learning_rate=0.10,
            n_estimators=150,
            # subsample=1.0,
            # criterion='friedman_mse',
            # min_samples_split=model_params['min_samples_split'],
            # min_samples_leaf=model_params['min_samples_leaf'],
            # min_weight_fraction_leaf=0.0,
            max_depth=4,
            # min_impurity_split=1e-07,
            # init=None,
            random_state=1234567,
            # max_features=None,
            verbose=0,
            # max_leaf_nodes=None,
        )
    else:
        cl = sklearn.linear_model.LogisticRegression()

    print('Start fitting...')
    cl.fit(X_train, y_train)

    print('Start predicting...')
    y_pred = cl.predict(X_test)

    cnf_matrix = sklearn.metrics.confusion_matrix(y_true=[dataset_names[y] for y in y_test],
                                                  y_pred=[dataset_names[y] for y in y_pred])

    cm = sklearn.metrics.confusion_matrix(y_true=[dataset_names[y] for y in y_test],
                                          y_pred=[dataset_names[y] for y in y_pred],
                                          normalize="all")

    plt.clf()
    fig, ax = plt.subplots(figsize=(12, 12))
    disp = sklearn.metrics.ConfusionMatrixDisplay(cm, display_labels=dataset_names)
    disp.plot(ax=ax, xticks_rotation="vertical")
    plt.savefig(f'results/dataset_edit_similarities_v2.png')

    print('All done :)')
