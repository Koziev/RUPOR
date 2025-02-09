Model: ai-forever/FRED-T5-1.7B
Train dataset: ./datasets/sft_dataset.train.json

Test dataset: ./datasets/sft_dataset.test.json

| Domain                  | Population | F<sub>0.5</sub> | Precision | Recall | FPR   | FNR   |
|-------------------------|------------|-----------------|-----------|--------|-------|-------|
| RUPOR prose (ru)        | 21793      | 0.824           | 0.85      | 0.735  | 0.129 | 0.265 |
| RUPOR poetry (ru)       | 12954      | 0.863           | 0.942     | 0.648  | 0.04  | 0.352 |
| multiged-2023 (en)      | 6122       | 0.612           | 0.566     | 0.909  | 0.698 | 0.091 |
| JFLEG (en)              | 5873       | 0.562           | 0.511     | 0.938  | 0.899 | 0.062 |
| rlc-toloka (ru)         | 5097       | 0.809           | 0.841     | 0.701  | 0.132 | 0.299 |
| SAGE MultidomainGold    | 2371       | 0.878           | 0.947     | 0.679  | 0.038 | 0.321 |
| CoLa                    | 1918       | 0.559           | 0.532     | 0.697  | 0.612 | 0.303 |
| RuCoLa                  | 1574       | 0.361           | 0.875     | 0.108  | 0.015 | 0.892 |
| SAGE RUSpellRU          | 1368       | 0.944           | 0.969     | 0.856  | 0.027 | 0.144 |
| SAGE GitHubTypoCorpusRu | 347        | 0.818           | 0.936     | 0.543  | 0.037 | 0.457 |
| SAGE MedSpellchecker    | 338        | 0.859           | 0.923     | 0.671  | 0.056 | 0.329 |

