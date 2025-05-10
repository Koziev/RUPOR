

Train set: 10000 samples in domains multilingual-gec (en)|multiged-2023 (en)

Test set: 1917 samples in domain CoLa
Embedder model: FacebookAI/xlm-roberta-large



--------------------------------------------------------------------------------
## BEST ALGORITHM PER DOMAIN

| Domain               | Best Algorithm | F<sub>0.5</sub>     |
|----------------------|----------------|---------------------|
| RUPOR poetry         | KPCA           | 0.7285949212993614  |
| RUPOR prose          | KPCA           | 0.6753016477100722  |
| RuCoLa               | KPCA           | 0.7982573726541555  |
| SAGE MultidomainGold | KPCA           | 0.5505393996247655  |
| SAGE RUSpellRU       | KPCA           | 0.5625913297613249  |
| multiged-2023 (en)   | KPCA           | 0.38343616336727354 |
| JFLEG (en)           | KPCA           | 0.795389461626575   |
| CoLa                 | KPCA           | 0.7494456762749445  |



--------------------------------------------------------------------------------
## METRICS FOR ALL ALGORITHMS

| Domain               | Algorithm                                  | F<sub>0.5</sub> | ROC   | Precision@rank n |
|----------------------|--------------------------------------------|-----------------|-------|------------------|
| RUPOR poetry         | KPCA                                       | 0.729           | 0.44  | 0.654            |
| RUPOR poetry         | Angle-based Outlier Detector (ABOD)        | 0.066           | 0.465 | 0.667            |
| RUPOR poetry         | Deep Isolation Forest (DIF)                | 0.041           | 0.46  | 0.664            |
| RUPOR poetry         | Probabilistic Mixture Modeling (GMM)       | 0.04            | 0.416 | 0.646            |
| RUPOR poetry         | ECDF-baseD Outlier Detection (ECOD)        | 0.012           | 0.456 | 0.662            |
| RUPOR poetry         | Cluster-based Local Outlier Factor (CBLOF) | 0.012           | 0.468 | 0.667            |
| RUPOR poetry         | Minimum Covariance Determinant (MCD)       | 0.009           | 0.423 | 0.65             |
| RUPOR poetry         | LUNAR                                      | 0.009           | 0.456 | 0.66             |
| RUPOR poetry         | Isolation Forest                           | 0.004           | 0.452 | 0.663            |
| RUPOR poetry         | K Nearest Neighbors (KNN)                  | 0.004           | 0.461 | 0.664            |
| RUPOR poetry         | Average KNN                                | 0.004           | 0.461 | 0.662            |
| RUPOR poetry         | Median KNN                                 | 0.004           | 0.461 | 0.664            |
| RUPOR poetry         | One-class SVM (OCSVM)                      | 0.003           | 0.462 | 0.668            |
| RUPOR poetry         | SUOD                                       | 0.003           | 0.447 | 0.66             |
| RUPOR poetry         | Copula-base Outlier Detection (COPOD)      | 0.003           | 0.454 | 0.659            |
| RUPOR poetry         | Principal Component Analysis (PCA)         | 0.002           | 0.449 | 0.661            |
| RUPOR poetry         | Histogram-based Outlier Detection (HBOS)   | 0.002           | 0.446 | 0.66             |
| RUPOR poetry         | Sampling                                   | 0.001           | 0.468 | 0.669            |
| RUPOR poetry         | Kernel Density Functions (KDE)             | 0.001           | 0.442 | 0.656            |
| RUPOR poetry         | QMCD                                       | 0.0             | 0.547 | 0.699            |
| ----                 | -----                                      | -----           | ----  | ----             |
| RUPOR prose          | KPCA                                       | 0.675           | 0.477 | 0.616            |
| RUPOR prose          | Probabilistic Mixture Modeling (GMM)       | 0.371           | 0.422 | 0.585            |
| RUPOR prose          | Angle-based Outlier Detector (ABOD)        | 0.34            | 0.463 | 0.605            |
| RUPOR prose          | LUNAR                                      | 0.291           | 0.471 | 0.608            |
| RUPOR prose          | Minimum Covariance Determinant (MCD)       | 0.214           | 0.464 | 0.603            |
| RUPOR prose          | Cluster-based Local Outlier Factor (CBLOF) | 0.202           | 0.489 | 0.62             |
| RUPOR prose          | Average KNN                                | 0.158           | 0.481 | 0.613            |
| RUPOR prose          | Median KNN                                 | 0.155           | 0.481 | 0.614            |
| RUPOR prose          | One-class SVM (OCSVM)                      | 0.147           | 0.526 | 0.636            |
| RUPOR prose          | K Nearest Neighbors (KNN)                  | 0.145           | 0.483 | 0.616            |
| RUPOR prose          | Sampling                                   | 0.135           | 0.512 | 0.626            |
| RUPOR prose          | Kernel Density Functions (KDE)             | 0.118           | 0.514 | 0.627            |
| RUPOR prose          | Principal Component Analysis (PCA)         | 0.118           | 0.507 | 0.626            |
| RUPOR prose          | Histogram-based Outlier Detection (HBOS)   | 0.116           | 0.507 | 0.626            |
| RUPOR prose          | Isolation Forest                           | 0.114           | 0.503 | 0.625            |
| RUPOR prose          | SUOD                                       | 0.109           | 0.499 | 0.621            |
| RUPOR prose          | ECDF-baseD Outlier Detection (ECOD)        | 0.08            | 0.514 | 0.63             |
| RUPOR prose          | Copula-base Outlier Detection (COPOD)      | 0.06            | 0.508 | 0.626            |
| RUPOR prose          | Deep Isolation Forest (DIF)                | 0.058           | 0.51  | 0.628            |
| RUPOR prose          | QMCD                                       | 0.0             | 0.522 | 0.63             |
| ----                 | -----                                      | -----           | ----  | ----             |
| RuCoLa               | KPCA                                       | 0.798           | 0.536 | 0.768            |
| RuCoLa               | Angle-based Outlier Detector (ABOD)        | 0.105           | 0.493 | 0.756            |
| RuCoLa               | Probabilistic Mixture Modeling (GMM)       | 0.084           | 0.487 | 0.762            |
| RuCoLa               | Deep Isolation Forest (DIF)                | 0.055           | 0.507 | 0.758            |
| RuCoLa               | LUNAR                                      | 0.044           | 0.531 | 0.762            |
| RuCoLa               | Cluster-based Local Outlier Factor (CBLOF) | 0.044           | 0.561 | 0.772            |
| RuCoLa               | Minimum Covariance Determinant (MCD)       | 0.036           | 0.52  | 0.76             |
| RuCoLa               | Isolation Forest                           | 0.025           | 0.565 | 0.777            |
| RuCoLa               | Histogram-based Outlier Detection (HBOS)   | 0.02            | 0.576 | 0.782            |
| RuCoLa               | ECDF-baseD Outlier Detection (ECOD)        | 0.02            | 0.553 | 0.768            |
| RuCoLa               | One-class SVM (OCSVM)                      | 0.02            | 0.57  | 0.777            |
| RuCoLa               | K Nearest Neighbors (KNN)                  | 0.016           | 0.55  | 0.769            |
| RuCoLa               | Average KNN                                | 0.016           | 0.54  | 0.765            |
| RuCoLa               | Median KNN                                 | 0.016           | 0.548 | 0.772            |
| RuCoLa               | SUOD                                       | 0.016           | 0.567 | 0.774            |
| RuCoLa               | Principal Component Analysis (PCA)         | 0.016           | 0.566 | 0.776            |
| RuCoLa               | Copula-base Outlier Detection (COPOD)      | 0.016           | 0.589 | 0.791            |
| RuCoLa               | Sampling                                   | 0.012           | 0.602 | 0.792            |
| RuCoLa               | Kernel Density Functions (KDE)             | 0.008           | 0.6   | 0.794            |
| RuCoLa               | QMCD                                       | 0.0             | 0.468 | 0.748            |
| ----                 | -----                                      | -----           | ----  | ----             |
| SAGE MultidomainGold | KPCA                                       | 0.551           | 0.42  | 0.442            |
| SAGE MultidomainGold | Probabilistic Mixture Modeling (GMM)       | 0.177           | 0.366 | 0.404            |
| SAGE MultidomainGold | Angle-based Outlier Detector (ABOD)        | 0.163           | 0.439 | 0.451            |
| SAGE MultidomainGold | Cluster-based Local Outlier Factor (CBLOF) | 0.085           | 0.442 | 0.456            |
| SAGE MultidomainGold | LUNAR                                      | 0.085           | 0.433 | 0.451            |
| SAGE MultidomainGold | Sampling                                   | 0.068           | 0.463 | 0.464            |
| SAGE MultidomainGold | Deep Isolation Forest (DIF)                | 0.067           | 0.453 | 0.47             |
| SAGE MultidomainGold | K Nearest Neighbors (KNN)                  | 0.067           | 0.435 | 0.451            |
| SAGE MultidomainGold | Average KNN                                | 0.066           | 0.431 | 0.449            |
| SAGE MultidomainGold | One-class SVM (OCSVM)                      | 0.063           | 0.474 | 0.473            |
| SAGE MultidomainGold | Median KNN                                 | 0.062           | 0.433 | 0.453            |
| SAGE MultidomainGold | Principal Component Analysis (PCA)         | 0.059           | 0.469 | 0.48             |
| SAGE MultidomainGold | Histogram-based Outlier Detection (HBOS)   | 0.058           | 0.468 | 0.474            |
| SAGE MultidomainGold | SUOD                                       | 0.058           | 0.459 | 0.466            |
| SAGE MultidomainGold | ECDF-baseD Outlier Detection (ECOD)        | 0.058           | 0.47  | 0.481            |
| SAGE MultidomainGold | Kernel Density Functions (KDE)             | 0.054           | 0.469 | 0.473            |
| SAGE MultidomainGold | Isolation Forest                           | 0.053           | 0.464 | 0.47             |
| SAGE MultidomainGold | Minimum Covariance Determinant (MCD)       | 0.051           | 0.39  | 0.424            |
| SAGE MultidomainGold | Copula-base Outlier Detection (COPOD)      | 0.049           | 0.466 | 0.472            |
| SAGE MultidomainGold | QMCD                                       | 0.0             | 0.564 | 0.553            |
| ----                 | -----                                      | -----           | ----  | ----             |
| SAGE RUSpellRU       | KPCA                                       | 0.563           | 0.195 | 0.288            |
| SAGE RUSpellRU       | Angle-based Outlier Detector (ABOD)        | 0.085           | 0.242 | 0.322            |
| SAGE RUSpellRU       | Probabilistic Mixture Modeling (GMM)       | 0.056           | 0.165 | 0.263            |
| SAGE RUSpellRU       | LUNAR                                      | 0.052           | 0.205 | 0.298            |
| SAGE RUSpellRU       | Cluster-based Local Outlier Factor (CBLOF) | 0.041           | 0.215 | 0.305            |
| SAGE RUSpellRU       | Deep Isolation Forest (DIF)                | 0.032           | 0.295 | 0.356            |
| SAGE RUSpellRU       | Copula-base Outlier Detection (COPOD)      | 0.027           | 0.246 | 0.32             |
| SAGE RUSpellRU       | Sampling                                   | 0.027           | 0.253 | 0.326            |
| SAGE RUSpellRU       | Histogram-based Outlier Detection (HBOS)   | 0.027           | 0.239 | 0.32             |
| SAGE RUSpellRU       | Isolation Forest                           | 0.026           | 0.243 | 0.32             |
| SAGE RUSpellRU       | Principal Component Analysis (PCA)         | 0.026           | 0.239 | 0.325            |
| SAGE RUSpellRU       | ECDF-baseD Outlier Detection (ECOD)        | 0.026           | 0.245 | 0.33             |
| SAGE RUSpellRU       | SUOD                                       | 0.026           | 0.228 | 0.31             |
| SAGE RUSpellRU       | K Nearest Neighbors (KNN)                  | 0.025           | 0.211 | 0.299            |
| SAGE RUSpellRU       | Average KNN                                | 0.025           | 0.206 | 0.3              |
| SAGE RUSpellRU       | Median KNN                                 | 0.025           | 0.209 | 0.3              |
| SAGE RUSpellRU       | One-class SVM (OCSVM)                      | 0.021           | 0.27  | 0.345            |
| SAGE RUSpellRU       | Minimum Covariance Determinant (MCD)       | 0.018           | 0.182 | 0.275            |
| SAGE RUSpellRU       | Kernel Density Functions (KDE)             | 0.014           | 0.258 | 0.335            |
| SAGE RUSpellRU       | QMCD                                       | 0.0             | 0.791 | 0.724            |
| ----                 | -----                                      | -----           | ----  | ----             |
| multiged-2023 (en)   | KPCA                                       | 0.383           | 0.42  | 0.285            |
| multiged-2023 (en)   | Deep Isolation Forest (DIF)                | 0.286           | 0.534 | 0.376            |
| multiged-2023 (en)   | Copula-base Outlier Detection (COPOD)      | 0.256           | 0.528 | 0.382            |
| multiged-2023 (en)   | ECDF-baseD Outlier Detection (ECOD)        | 0.246           | 0.5   | 0.346            |
| multiged-2023 (en)   | LUNAR                                      | 0.226           | 0.433 | 0.294            |
| multiged-2023 (en)   | Kernel Density Functions (KDE)             | 0.215           | 0.485 | 0.337            |
| multiged-2023 (en)   | Minimum Covariance Determinant (MCD)       | 0.214           | 0.425 | 0.288            |
| multiged-2023 (en)   | One-class SVM (OCSVM)                      | 0.21            | 0.485 | 0.334            |
| multiged-2023 (en)   | Cluster-based Local Outlier Factor (CBLOF) | 0.208           | 0.482 | 0.324            |
| multiged-2023 (en)   | Principal Component Analysis (PCA)         | 0.207           | 0.468 | 0.318            |
| multiged-2023 (en)   | Histogram-based Outlier Detection (HBOS)   | 0.204           | 0.471 | 0.325            |
| multiged-2023 (en)   | Probabilistic Mixture Modeling (GMM)       | 0.2             | 0.396 | 0.256            |
| multiged-2023 (en)   | SUOD                                       | 0.198           | 0.477 | 0.329            |
| multiged-2023 (en)   | Sampling                                   | 0.192           | 0.52  | 0.363            |
| multiged-2023 (en)   | Isolation Forest                           | 0.19            | 0.469 | 0.314            |
| multiged-2023 (en)   | K Nearest Neighbors (KNN)                  | 0.161           | 0.463 | 0.318            |
| multiged-2023 (en)   | Median KNN                                 | 0.153           | 0.452 | 0.309            |
| multiged-2023 (en)   | Average KNN                                | 0.151           | 0.445 | 0.305            |
| multiged-2023 (en)   | Angle-based Outlier Detector (ABOD)        | 0.14            | 0.41  | 0.271            |
| multiged-2023 (en)   | QMCD                                       | 0.045           | 0.581 | 0.436            |
| ----                 | -----                                      | -----           | ----  | ----             |
| JFLEG (en)           | KPCA                                       | 0.795           | 0.321 | 0.723            |
| JFLEG (en)           | Angle-based Outlier Detector (ABOD)        | 0.075           | 0.393 | 0.735            |
| JFLEG (en)           | Deep Isolation Forest (DIF)                | 0.043           | 0.369 | 0.728            |
| JFLEG (en)           | Probabilistic Mixture Modeling (GMM)       | 0.041           | 0.304 | 0.721            |
| JFLEG (en)           | LUNAR                                      | 0.028           | 0.324 | 0.721            |
| JFLEG (en)           | Cluster-based Local Outlier Factor (CBLOF) | 0.007           | 0.339 | 0.723            |
| JFLEG (en)           | Copula-base Outlier Detection (COPOD)      | 0.007           | 0.332 | 0.721            |
| JFLEG (en)           | K Nearest Neighbors (KNN)                  | 0.007           | 0.325 | 0.72             |
| JFLEG (en)           | Average KNN                                | 0.007           | 0.324 | 0.721            |
| JFLEG (en)           | ECDF-baseD Outlier Detection (ECOD)        | 0.007           | 0.366 | 0.728            |
| JFLEG (en)           | Median KNN                                 | 0.006           | 0.324 | 0.722            |
| JFLEG (en)           | Minimum Covariance Determinant (MCD)       | 0.004           | 0.308 | 0.72             |
| JFLEG (en)           | Sampling                                   | 0.004           | 0.363 | 0.732            |
| JFLEG (en)           | One-class SVM (OCSVM)                      | 0.004           | 0.452 | 0.741            |
| JFLEG (en)           | SUOD                                       | 0.003           | 0.358 | 0.728            |
| JFLEG (en)           | Kernel Density Functions (KDE)             | 0.002           | 0.379 | 0.732            |
| JFLEG (en)           | Isolation Forest                           | 0.002           | 0.391 | 0.733            |
| JFLEG (en)           | Principal Component Analysis (PCA)         | 0.002           | 0.375 | 0.732            |
| JFLEG (en)           | Histogram-based Outlier Detection (HBOS)   | 0.001           | 0.369 | 0.732            |
| JFLEG (en)           | QMCD                                       | 0.0             | 0.676 | 0.82             |
| ----                 | -----                                      | -----           | ----  | ----             |
| CoLa                 | KPCA                                       | 0.749           | 0.44  | 0.68             |
| CoLa                 | LUNAR                                      | 0.332           | 0.447 | 0.688            |
| CoLa                 | Probabilistic Mixture Modeling (GMM)       | 0.29            | 0.401 | 0.671            |
| CoLa                 | Angle-based Outlier Detector (ABOD)        | 0.272           | 0.457 | 0.69             |
| CoLa                 | Average KNN                                | 0.171           | 0.453 | 0.686            |
| CoLa                 | Median KNN                                 | 0.16            | 0.455 | 0.689            |
| CoLa                 | K Nearest Neighbors (KNN)                  | 0.148           | 0.454 | 0.689            |
| CoLa                 | One-class SVM (OCSVM)                      | 0.122           | 0.476 | 0.692            |
| CoLa                 | Sampling                                   | 0.099           | 0.475 | 0.692            |
| CoLa                 | Isolation Forest                           | 0.09            | 0.469 | 0.692            |
| CoLa                 | Cluster-based Local Outlier Factor (CBLOF) | 0.087           | 0.467 | 0.692            |
| CoLa                 | Kernel Density Functions (KDE)             | 0.082           | 0.463 | 0.689            |
| CoLa                 | Copula-base Outlier Detection (COPOD)      | 0.075           | 0.461 | 0.688            |
| CoLa                 | SUOD                                       | 0.072           | 0.468 | 0.693            |
| CoLa                 | ECDF-baseD Outlier Detection (ECOD)        | 0.072           | 0.481 | 0.7              |
| CoLa                 | Principal Component Analysis (PCA)         | 0.069           | 0.475 | 0.695            |
| CoLa                 | Histogram-based Outlier Detection (HBOS)   | 0.069           | 0.473 | 0.695            |
| CoLa                 | Minimum Covariance Determinant (MCD)       | 0.067           | 0.416 | 0.673            |
| CoLa                 | Deep Isolation Forest (DIF)                | 0.058           | 0.491 | 0.706            |
| CoLa                 | QMCD                                       | 0.0             | 0.556 | 0.727            |

