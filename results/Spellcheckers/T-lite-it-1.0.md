Model: t-tech/T-lite-it-1.0
NUM_SAMPLES_PER_DOMAIN=1000

| Domain               | F<sub>0.5</sub> | F<sub>1</sub> | Precision | Recall | support<sub>0</sub> | support<sub>1</sub> |
|----------------------|-----------------|---------------|-----------|--------|---------------------|---------------------|
| RUPOR poetry         | 0.58            | 0.66          | 0.53      | 0.88   | 500                 | 500                 |
| RUPOR prose          | 0.6             | 0.67          | 0.57      | 0.83   | 500                 | 500                 |
| SAGE MultidomainGold | 0.57            | 0.65          | 0.54      | 0.82   | 500                 | 500                 |
| SAGE RUSpellRU       | 0.59            | 0.66          | 0.55      | 0.83   | 500                 | 500                 |



#### Bootstrap results:
| Domain               | mean F<sub>0.5</sub> | std F<sub>1</sub> | 95% Confidence Interval |
|----------------------|----------------------|-------------------|-------------------------|
| RUPOR poetry         | 0.577                | 0.016             | 0.545 0.606             |
| RUPOR prose          | 0.604                | 0.018             | 0.568 0.639             |
| SAGE MultidomainGold | 0.576                | 0.017             | 0.543 0.608             |
| SAGE RUSpellRU       | 0.591                | 0.018             | 0.556 0.625             |

