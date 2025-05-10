import json
import math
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
import torch
import transformers
import terminaltables
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.inspection import permutation_importance
import matplotlib.pyplot as plt


language2lang = {"Russian": "ru", "English": "en", "Spanish": "es", "French": "fr", "German": "de", "Turkish": "tr",
                 "Chinese": "zn"}
lang2language = dict((short, long) for long, short in language2lang.items())


def count_0s(samples) -> int:
    return sum(sample['label']==0 for sample in samples)


def count_1s(samples) -> int:
    return sum(sample['label']==1 for sample in samples)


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

        perplexity = math.exp(outputs.loss.item())

        token_scores = []
        entropy_deltas = []
        total_entropy = 0.0

        for i in range(len(tx)-1):  # exclude the final </s>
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

        return token_scores, perplexity



def vectorize(samples, feature_names):
    processed_samples = []
    for sample in tqdm.tqdm(samples):
        token_props, perplexity = explorer.explore(sample['text'])

        features = dict()

        vx = [t["oddballness"] for t in token_props]
        features["min(oddballness)"] = min(vx)
        features["max(oddballness)"] = max(vx)
        features["median(oddballness)"] = np.median(vx)

        vx = [t["entropy_delta"] for t in token_props]
        features["min(entropy_delta)"] = min(vx)
        features["max(entropy_delta)"] = max(vx)
        features["median(entropy_delta)"] = np.median(vx)

        vx = [t["token_rank"] for t in token_props]
        features["min(token_rank)"] = min(vx)
        features["max(token_rank)"] = max(vx)
        features["median(token_rank)"] = np.median(vx)

        vx = [t["token_p"] for t in token_props]
        features["min(token_p)"] = min(vx)
        features["max(token_p)"] = max(vx)
        features["median(token_p)"] = np.median(vx)

        vx = [t["n_possible_states"] for t in token_props]
        features["min(n_possible_states)"] = min(vx)
        features["max(n_possible_states)"] = max(vx)
        features["median(n_possible_states)"] = np.median(vx)

        vx = [t["mean_expected_entropy"] for t in token_props]
        features["min(mean_expected_entropy)"] = min(vx)
        features["max(mean_expected_entropy)"] = max(vx)
        features["median(mean_expected_entropy)"] = np.median(vx)

        # Text-level features
        features["perplexity"] = perplexity
        features["numtokens"] = len(token_props)

        processed_samples.append((features, sample['label']))

    if feature_names is None:
        feature_names = list(processed_samples[0][0].keys())

    X = []
    y = []
    for features, label in processed_samples:
        X.append([features[name] for name in feature_names])
        y.append(label)

    return X, y, feature_names


if __name__ == '__main__':
    proj_dir = os.path.expanduser('~/polygon/text_generator')

    scoring_model = 'ai-forever/rugpt3medium_based_on_gpt2'
    #scoring_model = 'Qwen/Qwen2.5-3B'
    #scoring_model = '/media/inkoziev/corpora/GigaR/gigar-1B'
    explorer = TokenExplorer_Decoder(scoring_model, device="cuda:0")

    model_name = scoring_model.split('/')[-1]

    with open('datasets/sft_dataset.train.json') as f:
        train_dataset = json.load(f)
    dataset = random.sample(train_dataset, k=len(train_dataset))

    with open('datasets/sft_dataset.test.json') as f:
        test_dataset = json.load(f)

    # ================================================================

    NUM_TRAIN_SAMPLES = 5000
    NUM_TEST_SAMPLES = 5000

    jobs = [
            #("multilingual-gec (en)|multiged-2023 (en)", "JFLEG (en)"),
            ("synthetic_GED, rlc-toloka (ru), SAGE RUSpellRU, SAGE MultidomainGold,", "RUPOR poetry"),
            #("synthetic_GED, rlc-toloka (ru), SAGE RUSpellRU, SAGE MultidomainGold,", "RUPOR prose"),
    ]

    with open(f'results/grammaticality_classifier.{model_name}.md', 'w') as wrt:
        wrt.write(f'\n\nModel: {scoring_model}\n\n')

        for train_domains, test_domains in jobs:
            wrt.write('\n\n' + '-'*40 + '\n\n')

            # ==== train data
            filtered_dataset = [s for s in train_dataset if len(s['text']) <= 500]
            filtered_dataset = [s for s in filtered_dataset if s['domain'] in train_domains]
            filtered_dataset = random.sample(filtered_dataset, k=NUM_TRAIN_SAMPLES)

            wrt.write(f'Train set: {NUM_TRAIN_SAMPLES} samples from {train_domains}, n0={count_0s(filtered_dataset)} n1={count_1s(filtered_dataset)}\n')
            X_train, y_train, feature_names = vectorize(filtered_dataset, feature_names=None)

            # ===== evaluation data
            filtered_dataset = [s for s in test_dataset if len(s['text']) <= 500]
            filtered_dataset = [s for s in filtered_dataset if s['domain'] in test_domains]
            if len(filtered_dataset) > NUM_TEST_SAMPLES:
                filtered_dataset = random.sample(filtered_dataset, NUM_TEST_SAMPLES)
            wrt.write(f'Test set: {NUM_TEST_SAMPLES} samples from {test_domains}, n0={count_0s(filtered_dataset)} n1={count_1s(filtered_dataset)}\n')
            X_test, y_test, _ = vectorize(filtered_dataset, feature_names)

            # --------------------------------------------------------------------------
            # Probing thresholds for token-level features
            wrt.write('\n\nProbing thresholds for token_p:\n\n')
            feature_i = feature_names.index('min(token_p)')
            min_feature = min(x[feature_i] for x in X_test)
            max_feature = max(x[feature_i] for x in X_test)
            print(f'min(topen_p) range: {min_feature} ... {max_feature}')
            viz_x = []
            viz_y = []
            for threshold in np.logspace(math.log10(min_feature+1e-9), math.log10(max_feature), num=30, base=10):
                y_pred = []
                for x_test in X_test:
                    yi = 1 if x_test[feature_i] < threshold else 0
                    y_pred.append(yi)
                f05 = sklearn.metrics.fbeta_score(y_true=y_test, y_pred=y_pred, beta=0.5)
                wrt.write(f'min(token_p)={threshold}  f05={f05}\n')
                viz_x.append(threshold)
                viz_y.append(f05)
            wrt.write('-'*80 + '\n\n')

            plt.clf()
            plt.figure(figsize=(8, 8))
            _ = plt.plot(viz_x, viz_y)
            plt.xscale('log')
            #plt.yscale('log')
            plt.xlabel('$min(p_t)$ threshold')
            plt.ylabel('$F_{0.5}$')
            #plt.legend(loc='upper right', scatterpoints=3)
            plt.minorticks_on()
            plt.grid(visible=True, which='major', color='#444', linestyle='dashed')
            plt.grid(visible=True, which='minor', color='#ccc', linestyle='dotted')
            plt.savefig(f'results/grammatically_classifier.threshold.min(token_p).{test_domains}.png')

            # ------------------------------------------------------------

            wrt.write('\n\nProbing thresholds for entropy:\n\n')
            feature_i = feature_names.index('max(mean_expected_entropy)')
            min_feature = min(x[feature_i] for x in X_test)
            max_feature = max(x[feature_i] for x in X_test)
            print(f'min(mean_expected_entropy) range: {min_feature} ... {max_feature}')
            viz_x = []
            viz_y = []
            for threshold in np.linspace(min_feature, max_feature, num=30):
                y_pred = []
                for x_test in X_test:
                    y = 1 if x_test[feature_i] > threshold else 0
                    y_pred.append(y)
                f05 = sklearn.metrics.fbeta_score(y_true=y_test, y_pred=y_pred, beta=0.5)
                wrt.write(f'max(mean_expected_entropy)={threshold}  f05={f05}\n')
                viz_x.append(threshold)
                viz_y.append(f05)

            wrt.write('-'*80 + '\n\n')

            plt.clf()
            plt.figure(figsize=(8, 8))
            _ = plt.plot(viz_x, viz_y)
            #plt.xscale('log')
            #plt.yscale('log')
            plt.xlabel('$max(H)$ threshold')
            plt.ylabel('$F_{0.5}$')
            #plt.legend(loc='upper right', scatterpoints=3)
            plt.minorticks_on()
            plt.grid(visible=True, which='major', color='#444', linestyle='dashed')
            plt.grid(visible=True, which='minor', color='#ccc', linestyle='dotted')
            plt.savefig(f'results/grammatically_classifier.threshold.max(H).{test_domains}.png')

            # ------------------------------------------------------------

            wrt.write('\n\nProbing thresholds for oddballness:\n\n')
            feature_i = feature_names.index('max(oddballness)')
            min_feature = 0.90  #min(x[feature_i] for x in X_test)
            max_feature = 1.00  #max(x[feature_i] for x in X_test)
            print(f'min(oddballness) range: {min_feature} ... {max_feature}')
            viz_x = []
            viz_y = []
            for threshold in np.linspace(min_feature, max_feature, num=50):
                y_pred = []
                for x_test in X_test:
                    y = 1 if x_test[feature_i] > threshold else 0
                    y_pred.append(y)
                f05 = sklearn.metrics.fbeta_score(y_true=y_test, y_pred=y_pred, beta=0.5)
                wrt.write(f'max(oddballness)={threshold}  f05={f05}\n')
                viz_x.append(threshold)
                viz_y.append(f05)
            wrt.write('-'*80 + '\n\n')

            plt.clf()
            plt.figure(figsize=(8, 8))
            _ = plt.plot(viz_x, viz_y)
            #plt.xscale('log')
            #plt.yscale('log')
            plt.xlabel('$max(oddballness)$ threshold')
            plt.ylabel('$F_{0.5}$')
            #plt.legend(loc='upper right', scatterpoints=3)
            plt.minorticks_on()
            plt.grid(visible=True, which='major', color='#444', linestyle='dashed')
            plt.grid(visible=True, which='minor', color='#ccc', linestyle='dotted')
            plt.savefig(f'results/grammatically_classifier.threshold.max(oddballness).{test_domains}.png')


            # --------------------------------------------------------------------------

            cl = GradientBoostingClassifier(  # loss='log_loss',
                learning_rate=0.05,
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

            cl.fit(X_train, y_train)

            wrt.write('GradientBoostingClassifier feature importances:\n\n')
            feature_importance = [(feature_names[i], feature_w) for i, feature_w in enumerate(cl.feature_importances_)]
            feature_importance = sorted(feature_importance, key=lambda z: -z[1])
            table = [['Feature', 'Importance']]
            table.extend(feature_importance)
            wrt.write(terminaltables.GithubFlavoredMarkdownTable(table).table + '\n\n')
            wrt.flush()

            result = permutation_importance(estimator=cl,
                                            scoring=sklearn.metrics.make_scorer(sklearn.metrics.fbeta_score, beta=0.5),
                                            X=X_test, y=y_test,
                                            n_repeats=10, random_state=42, n_jobs=2)

            importances_ranked = sorted(list(zip(result.importances_mean, result.importances_std, feature_names)), key=lambda z: -z[0])
            importances_mean_ranked = [z[0] for z in importances_ranked]
            importances_std_ranked = [z[1] for z in importances_ranked]
            feature_names_ranked = [z[2] for z in importances_ranked]

            cl_importances = pd.Series(importances_mean_ranked, index=feature_names_ranked)

            #plt.figure(figsize=(8, 8))
            fig, ax = plt.subplots(figsize=(8, 8))
            cl_importances.plot.bar(yerr=importances_std_ranked, ax=ax, capsize=4)
            ax.set_title("Feature importances using permutation")
            ax.set_ylabel("Mean $F_{0.5}$ decrease")
            fig.tight_layout()
            plt.savefig('results/grammatically_classifier.permutation_importance.png')

            y_pred = cl.predict(X_test)
            f1 = sklearn.metrics.f1_score(y_true=y_test, y_pred=y_pred)
            f05 = sklearn.metrics.fbeta_score(y_true=y_test, y_pred=y_pred, beta=0.5)
            wrt.write('Evaluation results: F<sub>1</sub>: {}  F<sub>0.5</sub>: {}\n\n'.format(f1, f05))
            wrt.flush()

    print('All done :)')
