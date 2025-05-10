Model: Qwen/Qwen2.5-3B-Instruct
NUM_SAMPLES_PER_DOMAIN=1000

| Domain               | F<sub>0.5</sub> | F<sub>1</sub> | Precision | Recall | support<sub>0</sub> | support<sub>1</sub> |
|----------------------|-----------------|---------------|-----------|--------|---------------------|---------------------|
| RUPOR poetry         | 0.39            | 0.24          | 0.68      | 0.15   | 500                 | 500                 |
| RUPOR prose          | 0.63            | 0.54          | 0.72      | 0.43   | 500                 | 500                 |
| SAGE MultidomainGold | 0.65            | 0.55          | 0.73      | 0.44   | 500                 | 500                 |
| SAGE RUSpellRU       | 0.69            | 0.61          | 0.75      | 0.51   | 500                 | 500                 |



#### Bootstrap results:
| Domain               | mean F<sub>0.5</sub> | std F<sub>1</sub> | 95% Confidence Interval |
|----------------------|----------------------|-------------------|-------------------------|
| RUPOR poetry         | 0.39                 | 0.031             | 0.331 0.452             |
| RUPOR prose          | 0.632                | 0.022             | 0.589 0.674             |
| SAGE MultidomainGold | 0.647                | 0.021             | 0.604 0.687             |
| SAGE RUSpellRU       | 0.689                | 0.019             | 0.649 0.726             |

