"""Example of using ECOD for outlier detection
"""
# Author: Yue Zhao <zhaoy@cmu.edu>
# License: BSD 2 clause

from __future__ import division
from __future__ import print_function

import collections
import os
import sys
import json
import random
import numpy as np
import torch
import transformers
import sklearn
import tqdm
import terminaltables

import pyod

# Import all models
from pyod.models.abod import ABOD
from pyod.models.cblof import CBLOF
#from pyod.models.feature_bagging import FeatureBagging
from pyod.models.hbos import HBOS
from pyod.models.iforest import IForest
from pyod.models.knn import KNN
from pyod.models.lof import LOF
from pyod.models.mcd import MCD
from pyod.models.ocsvm import OCSVM
from pyod.models.pca import PCA
from pyod.models.lscp import LSCP
from pyod.models.inne import INNE
from pyod.models.gmm import GMM
from pyod.models.kde import KDE
from pyod.models.lmdd import LMDD

from pyod.models.dif import DIF
from pyod.models.copod import COPOD
from pyod.models.ecod import ECOD
from pyod.models.suod import SUOD
from pyod.models.qmcd import QMCD
from pyod.models.sampling import Sampling
from pyod.models.kpca import KPCA
from pyod.models.lunar import LUNAR

from pyod.utils.data import evaluate_print
from pyod.utils.example import visualize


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
        return token_embeddings[0, :, :].detach().cpu().to(torch.float).numpy().mean(axis=0).tolist()

    def embed_texts(self, texts):
        X = []
        for text in tqdm.tqdm(texts):
            X.append(self.embed_text(text))
        return X



class Embedder_GigaEmbeddings(object):
    def __init__(self, model_name, device):
        self.device = device
        self.model = transformers.AutoModel.from_pretrained(model_name, trust_remote_code=True, torch_dtype=torch.bfloat16, device_map=device)
        self.model.eval()

    def embed_texts(self, texts):
        X = []
        bs = 16
        while texts:
            batch = texts[:bs]
            x = self.model.encode(texts, instruction="")
            X.extend(x)
            texts = texts[len(batch):]

        return X


if __name__ == "__main__":
    with open('datasets/sft_dataset.train.json') as f:
        train_dataset = json.load(f)

    with open('datasets/sft_dataset.test.json') as f:
        test_dataset = json.load(f)

    # --------------------------------------------------------------

    embedder_model = 'ai-forever/ruRoberta-large'
    #embedder_model = 'FacebookAI/xlm-roberta-large'
    embedder = Embedder_Encoder(embedder_model, device="cuda:0")

    #embedder_model = 'ai-sage/Giga-Embeddings-instruct'
    #embedder = Embedder_GigaEmbeddings(embedder_model, device="cuda:0")

    NUM_TRAIN_SAMPLES = 10000
    NUM_TEST_SAMPLES = 5000

    jobs = [("synthetic_GED (ru)|synthetic_misspelling (ru)|wiktionary (ru)|rlc-annotated (ru)|rlc-toloka (ru)|SAGE MultidomainGold (ru)|RuCoLa|SAGE RUSpellRU (ru)", "RUPOR poetry (ru)"),
            #"RUPOR prose (ru)",
            #"RuCoLa",
            #"CoLA:prose:en",
           ]

    domain_metrics = collections.defaultdict(list)  # domain ==> metrics

    for train_domains, test_domain in jobs:
        print('Build X_train...')
        filtered_dataset = [s for s in train_dataset if len(s['text']) <= 500]
        filtered_dataset = [s for s in filtered_dataset if s['domain'] in train_domains and s['label'] == 0]  # only correct texts are used to fit the pyod models
        filtered_dataset = random.sample(filtered_dataset, k=NUM_TRAIN_SAMPLES)
        X_train = np.array(embedder.embed_texts([s['text'] for s in filtered_dataset]))

        print('Build X_test...')
        filtered_dataset = [s for s in test_dataset if len(s['text']) <= 500]
        filtered_dataset = [s for s in filtered_dataset if s['domain'] == test_domain]
        filtered_dataset = random.sample(filtered_dataset, k=NUM_TEST_SAMPLES)
        X_test = np.array(embedder.embed_texts([s['text'] for s in filtered_dataset]))
        y_test = [int(s['label']==0) for s in filtered_dataset]  # y_test: 0 for correct, 1 for incorrect text

        outliers_fraction = 0.05
        random_state = 42

        classifiers = {
            'Angle-based Outlier Detector (ABOD)': ABOD(contamination=outliers_fraction),
            'K Nearest Neighbors (KNN)': KNN(contamination=outliers_fraction),
            'Average KNN': KNN(method='mean', contamination=outliers_fraction),
            'Median KNN': KNN(method='median', contamination=outliers_fraction),
            #'Local Outlier Factor (LOF)': LOF(n_neighbors=35, contamination=outliers_fraction),
            'Isolation Forest': IForest(contamination=outliers_fraction, random_state=random_state),
            'Deep Isolation Forest (DIF)': DIF(contamination=outliers_fraction, random_state=random_state),
            #'INNE': INNE(max_samples=2, contamination=outliers_fraction, random_state=random_state,),
            #'Locally Selective Combination (LSCP)': LSCP(detector_list, contamination=outliers_fraction, random_state=random_state),
            #'Feature Bagging': FeatureBagging(LOF(n_neighbors=35), contamination=outliers_fraction, random_state=random_state),
            'SUOD': SUOD(contamination=outliers_fraction),
            'Minimum Covariance Determinant (MCD)': MCD(contamination=outliers_fraction, random_state=random_state),
            'Principal Component Analysis (PCA)': PCA(contamination=outliers_fraction, random_state=random_state),
            'KPCA': KPCA(contamination=outliers_fraction),
            'Probabilistic Mixture Modeling (GMM)': GMM(contamination=outliers_fraction, random_state=random_state),
            #'LMDD': LMDD(contamination=outliers_fraction, random_state=random_state),
            'Histogram-based Outlier Detection (HBOS)': HBOS(contamination=outliers_fraction),
            'Copula-base Outlier Detection (COPOD)': COPOD(contamination=outliers_fraction),
            'ECDF-baseD Outlier Detection (ECOD)': ECOD(contamination=outliers_fraction),
            'Kernel Density Functions (KDE)': KDE(contamination=outliers_fraction),
            'QMCD': QMCD(contamination=outliers_fraction),
            'Sampling': Sampling(contamination=outliers_fraction),
            'LUNAR': LUNAR(),
            'Cluster-based Local Outlier Factor (CBLOF)': CBLOF(contamination=outliers_fraction, check_estimator=False, random_state=random_state),
            'One-class SVM (OCSVM)': OCSVM(contamination=outliers_fraction),
        }

        for algo_desc, clf in classifiers.items():
            # you could try parallel version as well.
            # clf = ECOD(n_jobs=2)
            clf.fit(X_train)

            # get the prediction on the test data
            y_test_pred = clf.predict(X_test)  # outlier labels (0 stands for inliers and 1 for outliers)
            y_test_scores = clf.decision_function(X_test)  # outlier scores

            print('\nDomain: {}'.format(test_domain))
            evaluate_print(algo_desc, y_test, y_test_scores)
            f1 = sklearn.metrics.f1_score(y_true=y_test, y_pred=y_test_pred)
            f05 = sklearn.metrics.fbeta_score(y_true=y_test, y_pred=y_test_pred, beta=0.5)
            print('F1:   {}'.format(f1))
            print('F0.5: {}'.format(f05))

            domain_metrics[test_domain].append({'Algorithm': algo_desc,
                                               'Domain': test_domain,
                                               'F0.5': f05,
                                               'F1': f1,
                                               'ROC': sklearn.metrics.roc_auc_score(y_test, y_test_scores),
                                               'Precision@rank n': pyod.utils.precision_n_scores(y_test, y_test_scores)})

            # Print the assembled metrics
            result_table = [['Domain', 'Algorithm', 'F<sub>0.5</sub>', 'ROC', 'Precision@rank n']]
            for domain, metrics in domain_metrics.items():
                for metric in sorted(metrics, key=lambda z: -z['F0.5']):
                    result_table.append((domain,
                                         metric['Algorithm'],
                                         round(metric['F0.5'], 3),
                                         #round(metric['F1'], 3),
                                         round(metric['ROC'], 3),
                                         round(metric['Precision@rank n'], 3)))
                result_table.append(('----', '-----', '-----', '----', '----'))
            result_table = result_table[:-1]

            model_name = embedder_model.split('/')[-1]
            with open(f'results/pyod_as_GED.{model_name}.md', 'w') as wrt:
                wrt.write(f'Train set: {X_train.shape[0]} samples in domains {train_domains}\n\n')
                wrt.write(f'Test set: {X_test.shape[0]} samples in domain {test_domain}\n')
                n0 = sum(y==0 for y in y_test)  # inliers
                n1 = sum(y==1 for y in y_test)  # outliers
                wrt.write('Test set balance: inliers n(y=0)={}   outliers n(y=1)={}\n\n'.format(n0, n1))

                wrt.write('Embedder model: {}\n\n'.format(embedder_model))

                wrt.write(terminaltables.GithubFlavoredMarkdownTable(result_table).table + '\n\n')
