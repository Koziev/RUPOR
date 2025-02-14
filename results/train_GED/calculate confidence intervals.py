import json
import math
import numpy as np
from scipy.stats import t
import terminaltables

def show_results(filepath: str, confidence_level: float):

    with open(filepath) as f:
        results = json.load(f)

        domains = [r['domain'] for r in results[0]]
        table = [['Domain', 'mean(F0.5)', "95% CI bounds", 'margins of error', 'std(F0.5)']]
        for domain in domains:
            f05s = []
            for run_results in results:
                for record in run_results:
                    if record['domain'] == domain:
                        f05s.append(record['test_metrics']['f0.5'])
                        break

            num_measures = len(f05s)
            df = num_measures - 1
            alpha = 1 - confidence_level
            t_value = t.ppf(1 - alpha / 2, df)

            # standard deviation
            s = np.std(f05s)

            # Standard Error of the Mean (SEM)
            sem = np.std(f05s) / math.sqrt(len(f05s))

            # The margin of error represents the magnitude of experimental error
            moe = t_value * sem

            #print('domain: {}  mean(F0.5): {}  std(F0.5): {}   intervals: {} ± {}'.format(domain, round(np.mean(f05s), 3), round(np.std(f05s), 3), round(np.mean(f05s), 3), round(moe, 3)))
            avg = np.mean(f05s)
            table.append((domain, round(avg, 3), '{} {}'.format(round(avg-moe, 3), round(avg+moe, 3)), round(moe, 3), round(np.std(f05s), 3)))

    print(terminaltables.AsciiTable(table).table)


confidence_level = 0.95

print('FRED-T5-1.7B:')
show_results('test_results.ai-forever__FRED-T5-1.7B.json', confidence_level)

print('\nruRoberta-large:')
show_results('test_results.sberbank-ai__ruRoberta-large.json', confidence_level)

print('\nrugpt3medium:')
show_results('test_results.sberbank-ai__rugpt3medium_based_on_gpt2.json', confidence_level)

print('\nQwen2.5-3B:')
show_results('test_results.Qwen__Qwen2.5-3B.json', confidence_level)

print('\nQwen2.5-3B.LoRa:')
show_results('test_results.Qwen__Qwen2.5-3B.LoRa.json', confidence_level)
