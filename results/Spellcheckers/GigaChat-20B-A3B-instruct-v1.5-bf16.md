Model: ai-sage/GigaChat-20B-A3B-instruct-v1.5-bf16
NUM_SAMPLES_PER_DOMAIN=1000

| Domain               | F<sub>0.5</sub> | F<sub>1</sub> | Precision | Recall | support<sub>0</sub> | support<sub>1</sub> |
|----------------------|-----------------|---------------|-----------|--------|---------------------|---------------------|
| RUPOR poetry         | 0.57            | 0.48          | 0.65      | 0.38   | 500                 | 500                 |
| RUPOR prose          | 0.7             | 0.67          | 0.72      | 0.63   | 500                 | 500                 |
| SAGE MultidomainGold | 0.66            | 0.56          | 0.75      | 0.45   | 500                 | 500                 |
| SAGE RUSpellRU       | 0.76            | 0.7           | 0.8       | 0.62   | 500                 | 500                 |



#### Bootstrap results:
| Domain               | mean F<sub>0.5</sub> | std F<sub>1</sub> | 95% Confidence Interval |
|----------------------|----------------------|-------------------|-------------------------|
| RUPOR poetry         | 0.569                | 0.023             | 0.524 0.61              |
| RUPOR prose          | 0.703                | 0.02              | 0.664 0.741             |
| SAGE MultidomainGold | 0.659                | 0.02              | 0.619 0.699             |
| SAGE RUSpellRU       | 0.758                | 0.018             | 0.723 0.793             |

