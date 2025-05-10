Model: mistralai/Mistral-7B-Instruct-v0.3
NUM_SAMPLES_PER_DOMAIN=1000

| Domain               | F<sub>0.5</sub> | F<sub>1</sub> | Precision | Recall | support<sub>0</sub> | support<sub>1</sub> |
|----------------------|-----------------|---------------|-----------|--------|---------------------|---------------------|
| RUPOR poetry         | 0.55            | 0.65          | 0.5       | 0.91   | 500                 | 500                 |
| RUPOR prose          | 0.55            | 0.65          | 0.51      | 0.89   | 500                 | 500                 |
| SAGE MultidomainGold | 0.56            | 0.65          | 0.52      | 0.89   | 500                 | 500                 |
| SAGE RUSpellRU       | 0.55            | 0.65          | 0.5       | 0.91   | 500                 | 500                 |



#### Bootstrap results:
| Domain               | mean F<sub>0.5</sub> | std F<sub>1</sub> | 95% Confidence Interval |
|----------------------|----------------------|-------------------|-------------------------|
| RUPOR poetry         | 0.551                | 0.017             | 0.518 0.584             |
| RUPOR prose          | 0.554                | 0.016             | 0.522 0.586             |
| SAGE MultidomainGold | 0.564                | 0.017             | 0.528 0.596             |
| SAGE RUSpellRU       | 0.553                | 0.016             | 0.522 0.583             |

