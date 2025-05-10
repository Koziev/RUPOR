import os
import re
import traceback
import typing
import collections
import random
import json

import terminaltables

import sklearn
import sklearn.mixture
import tqdm
import numpy as np
import scipy.stats
import matplotlib.pyplot as plt

from generative_poetry.tokenization_utils import tokenize_slowly


if __name__ == '__main__':
    datasets = collections.defaultdict(list)
    with open('datasets/pairs.json') as f:
        for sample in json.load(f):
            if '(en)' not in sample['domain']:
                datasets[sample['domain']].append(sample)

    dataset_stat = dict()
    for dataset, samples in datasets.items():
        stat_1grams = collections.Counter()
        stat_2grams = collections.Counter()
        stat_3grams = collections.Counter()
        for sample in samples:
            tokens = [t for t in tokenize_slowly(sample['corrupted_text']) if re.match(r'^\w+$', t)]

            stat_1grams.update(tokens)
            stat_2grams.update(zip(tokens, tokens[1:]))
            stat_3grams.update(zip(tokens, tokens[1:], tokens[2:]))

        dataset_stat[dataset] = (stat_1grams, stat_2grams, stat_3grams)

    domains2 = ['RUPOR poetry', 'RUPOR prose', 'synthetic_GED']
    domains1 = [name for name in datasets.keys() if name not in domains2]
    with open('results/lexicographic_comparison_of_pairs.md', 'w') as wrt:

        wrt.write('Vocabularies and N-gram statistics (w/o punctuation and numbers):\n\n')
        table = []
        for domain in domains2:
            stat_1grams, stat_2grams, stat_3grams = dataset_stat[domain]
            table.append((domain, sum(stat_1grams.values()), len(stat_1grams), len(stat_2grams), len(stat_3grams)))
        table = sorted(table, key=lambda z: -z[1])
        table = [['Dataset', 'Num. of words', 'Unique words', 'Unique 2-grams', 'Unique 3-grams']] + table
        wrt.write(terminaltables.GithubFlavoredMarkdownTable(table).table + '\n\n')

        wrt.write('\n\nNumber of new unique words in compared domain that are not in reference:\n\n')
        table = [['Reference domain ↓ / Compared domain →'] + domains2]
        for domain1 in domains1:
            row = [domain1]

            ref_words = dataset_stat[domain1][0]

            for domain2 in domains2:
                comp_words = dataset_stat[domain2][0]
                num_new = sum((word2 not in ref_words) for word2 in comp_words)
                row.append(num_new)

            table.append(row)
        wrt.write(terminaltables.GithubFlavoredMarkdownTable(table).table + '\n\n')

        wrt.write('\n\nVocabulary overlap:\n\n')
        table = [['Reference domain ↓ / Compared domain →'] + domains2]
        for domain1 in domains1:
            row = [domain1]

            ref_words = dataset_stat[domain1][0]

            for domain2 in domains2:
                comp_words = dataset_stat[domain2][0]
                overlap = sum((w1 in comp_words) for w1 in ref_words) / len(set(ref_words) | set(comp_words))
                row.append(round(overlap, 3))

            table.append(row)
        wrt.write(terminaltables.GithubFlavoredMarkdownTable(table).table + '\n\n')


        wrt.write('\n\n2-grams overlap:\n\n')
        table = [['Reference domain ↓ / Compared domain →'] + domains2]
        for domain1 in domains1:
            row = [domain1]

            ref_ngrams = dataset_stat[domain1][1]

            for domain2 in domains2:
                comp_ngrams = dataset_stat[domain2][1]
                overlap = sum((ngram in comp_ngrams) for ngram in ref_ngrams) / len(set(ref_ngrams) | set(comp_ngrams))
                row.append(round(overlap, 3))

            table.append(row)
        wrt.write(terminaltables.GithubFlavoredMarkdownTable(table).table + '\n\n')

        wrt.write('\n\n3-grams overlap:\n\n')
        table = [['Reference domain ↓ / Compared domain →'] + domains2]
        for domain1 in domains1:
            row = [domain1]

            ref_ngrams = dataset_stat[domain1][2]

            for domain2 in domains2:
                comp_ngrams = dataset_stat[domain2][2]
                overlap = sum((ngram in comp_ngrams) for ngram in ref_ngrams) / len(set(ref_ngrams) | set(comp_ngrams))
                row.append(round(overlap, 3))

            table.append(row)
        wrt.write(terminaltables.GithubFlavoredMarkdownTable(table).table + '\n\n')
