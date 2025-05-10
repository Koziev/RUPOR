

Train set: 10000 samples in domains multilingual-gec (en)|multiged-2023 (en)

Test set: 1915 samples in domain CoLa
Embedder model: ai-forever/FRIDA



--------------------------------------------------------------------------------
## BEST ALGORITHM PER DOMAIN

| Domain               | Best Algorithm | F<sub>0.5</sub>     |
|----------------------|----------------|---------------------|
| RUPOR poetry         | KPCA           | 0.7278650005340169  |
| RUPOR prose          | KPCA           | 0.677171140794536   |
| RuCoLa               | KPCA           | 0.7897552494315903  |
| SAGE MultidomainGold | KPCA           | 0.5571445596472411  |
| SAGE RUSpellRU       | KPCA           | 0.5336721728081322  |
| multiged-2023 (en)   | KPCA           | 0.38399032465323707 |
| JFLEG (en)           | KPCA           | 0.795389461626575   |
| CoLa                 | KPCA           | 0.7571729256674421  |



--------------------------------------------------------------------------------
## METRICS FOR ALL ALGORITHMS

| Domain               | Algorithm                                  | F<sub>0.5</sub> | ROC   | Precision@rank n |
|----------------------|--------------------------------------------|-----------------|-------|------------------|
| RUPOR poetry         | KPCA                                       | 0.728           | 0.509 | 0.684            |
| RUPOR poetry         | Angle-based Outlier Detector (ABOD)        | 0.246           | 0.503 | 0.684            |
| RUPOR poetry         | Probabilistic Mixture Modeling (GMM)       | 0.237           | 0.49  | 0.676            |
| RUPOR poetry         | Deep Isolation Forest (DIF)                | 0.229           | 0.525 | 0.69             |
| RUPOR poetry         | LUNAR                                      | 0.169           | 0.518 | 0.689            |
| RUPOR poetry         | Average KNN                                | 0.053           | 0.52  | 0.688            |
| RUPOR poetry         | Isolation Forest                           | 0.051           | 0.496 | 0.675            |
| RUPOR poetry         | Median KNN                                 | 0.047           | 0.52  | 0.689            |
| RUPOR poetry         | ECDF-baseD Outlier Detection (ECOD)        | 0.04            | 0.528 | 0.691            |
| RUPOR poetry         | Copula-base Outlier Detection (COPOD)      | 0.039           | 0.53  | 0.693            |
| RUPOR poetry         | K Nearest Neighbors (KNN)                  | 0.038           | 0.52  | 0.689            |
| RUPOR poetry         | One-class SVM (OCSVM)                      | 0.034           | 0.511 | 0.685            |
| RUPOR poetry         | Cluster-based Local Outlier Factor (CBLOF) | 0.024           | 0.51  | 0.683            |
| RUPOR poetry         | Histogram-based Outlier Detection (HBOS)   | 0.022           | 0.513 | 0.686            |
| RUPOR poetry         | Kernel Density Functions (KDE)             | 0.018           | 0.514 | 0.686            |
| RUPOR poetry         | Principal Component Analysis (PCA)         | 0.018           | 0.512 | 0.686            |
| RUPOR poetry         | SUOD                                       | 0.013           | 0.515 | 0.685            |
| RUPOR poetry         | Minimum Covariance Determinant (MCD)       | 0.009           | 0.495 | 0.677            |
| RUPOR poetry         | Sampling                                   | 0.004           | 0.52  | 0.69             |
| RUPOR poetry         | QMCD                                       | 0.0             | 0.483 | 0.674            |
| ----                 | -----                                      | -----           | ----  | ----             |
| RUPOR prose          | KPCA                                       | 0.677           | 0.473 | 0.609            |
| RUPOR prose          | Probabilistic Mixture Modeling (GMM)       | 0.55            | 0.464 | 0.606            |
| RUPOR prose          | LUNAR                                      | 0.498           | 0.48  | 0.615            |
| RUPOR prose          | Average KNN                                | 0.379           | 0.48  | 0.615            |
| RUPOR prose          | Median KNN                                 | 0.376           | 0.482 | 0.613            |
| RUPOR prose          | K Nearest Neighbors (KNN)                  | 0.37            | 0.481 | 0.613            |
| RUPOR prose          | Minimum Covariance Determinant (MCD)       | 0.342           | 0.467 | 0.61             |
| RUPOR prose          | Cluster-based Local Outlier Factor (CBLOF) | 0.326           | 0.477 | 0.614            |
| RUPOR prose          | One-class SVM (OCSVM)                      | 0.303           | 0.478 | 0.611            |
| RUPOR prose          | Histogram-based Outlier Detection (HBOS)   | 0.299           | 0.482 | 0.612            |
| RUPOR prose          | Kernel Density Functions (KDE)             | 0.297           | 0.481 | 0.614            |
| RUPOR prose          | Principal Component Analysis (PCA)         | 0.293           | 0.481 | 0.612            |
| RUPOR prose          | Isolation Forest                           | 0.276           | 0.481 | 0.615            |
| RUPOR prose          | Angle-based Outlier Detector (ABOD)        | 0.271           | 0.49  | 0.62             |
| RUPOR prose          | Copula-base Outlier Detection (COPOD)      | 0.266           | 0.488 | 0.62             |
| RUPOR prose          | ECDF-baseD Outlier Detection (ECOD)        | 0.257           | 0.485 | 0.617            |
| RUPOR prose          | SUOD                                       | 0.249           | 0.482 | 0.616            |
| RUPOR prose          | Sampling                                   | 0.246           | 0.483 | 0.617            |
| RUPOR prose          | Deep Isolation Forest (DIF)                | 0.216           | 0.491 | 0.621            |
| RUPOR prose          | QMCD                                       | 0.0             | 0.52  | 0.636            |
| ----                 | -----                                      | -----           | ----  | ----             |
| RuCoLa               | KPCA                                       | 0.79            | 0.496 | 0.751            |
| RuCoLa               | Probabilistic Mixture Modeling (GMM)       | 0.435           | 0.509 | 0.754            |
| RuCoLa               | LUNAR                                      | 0.388           | 0.506 | 0.758            |
| RuCoLa               | Deep Isolation Forest (DIF)                | 0.221           | 0.488 | 0.749            |
| RuCoLa               | Cluster-based Local Outlier Factor (CBLOF) | 0.207           | 0.489 | 0.745            |
| RuCoLa               | Average KNN                                | 0.188           | 0.498 | 0.754            |
| RuCoLa               | K Nearest Neighbors (KNN)                  | 0.188           | 0.5   | 0.756            |
| RuCoLa               | One-class SVM (OCSVM)                      | 0.173           | 0.486 | 0.75             |
| RuCoLa               | Isolation Forest                           | 0.173           | 0.504 | 0.755            |
| RuCoLa               | Median KNN                                 | 0.172           | 0.497 | 0.754            |
| RuCoLa               | Sampling                                   | 0.167           | 0.507 | 0.753            |
| RuCoLa               | Kernel Density Functions (KDE)             | 0.164           | 0.487 | 0.749            |
| RuCoLa               | Histogram-based Outlier Detection (HBOS)   | 0.163           | 0.486 | 0.75             |
| RuCoLa               | Principal Component Analysis (PCA)         | 0.159           | 0.489 | 0.754            |
| RuCoLa               | ECDF-baseD Outlier Detection (ECOD)        | 0.156           | 0.485 | 0.749            |
| RuCoLa               | Minimum Covariance Determinant (MCD)       | 0.152           | 0.505 | 0.755            |
| RuCoLa               | Angle-based Outlier Detector (ABOD)        | 0.148           | 0.512 | 0.746            |
| RuCoLa               | Copula-base Outlier Detection (COPOD)      | 0.147           | 0.489 | 0.752            |
| RuCoLa               | SUOD                                       | 0.124           | 0.49  | 0.751            |
| RuCoLa               | QMCD                                       | 0.0             | 0.501 | 0.744            |
| ----                 | -----                                      | -----           | ----  | ----             |
| SAGE MultidomainGold | KPCA                                       | 0.557           | 0.5   | 0.506            |
| SAGE MultidomainGold | Probabilistic Mixture Modeling (GMM)       | 0.508           | 0.473 | 0.489            |
| SAGE MultidomainGold | LUNAR                                      | 0.502           | 0.499 | 0.508            |
| SAGE MultidomainGold | Average KNN                                | 0.44            | 0.502 | 0.508            |
| SAGE MultidomainGold | Median KNN                                 | 0.43            | 0.501 | 0.494            |
| SAGE MultidomainGold | K Nearest Neighbors (KNN)                  | 0.424           | 0.5   | 0.503            |
| SAGE MultidomainGold | Minimum Covariance Determinant (MCD)       | 0.405           | 0.475 | 0.478            |
| SAGE MultidomainGold | Cluster-based Local Outlier Factor (CBLOF) | 0.402           | 0.508 | 0.514            |
| SAGE MultidomainGold | Histogram-based Outlier Detection (HBOS)   | 0.381           | 0.508 | 0.513            |
| SAGE MultidomainGold | Principal Component Analysis (PCA)         | 0.379           | 0.509 | 0.511            |
| SAGE MultidomainGold | Kernel Density Functions (KDE)             | 0.374           | 0.511 | 0.517            |
| SAGE MultidomainGold | One-class SVM (OCSVM)                      | 0.374           | 0.511 | 0.513            |
| SAGE MultidomainGold | Isolation Forest                           | 0.363           | 0.519 | 0.521            |
| SAGE MultidomainGold | ECDF-baseD Outlier Detection (ECOD)        | 0.357           | 0.507 | 0.512            |
| SAGE MultidomainGold | Copula-base Outlier Detection (COPOD)      | 0.352           | 0.51  | 0.503            |
| SAGE MultidomainGold | SUOD                                       | 0.345           | 0.511 | 0.516            |
| SAGE MultidomainGold | Sampling                                   | 0.336           | 0.506 | 0.509            |
| SAGE MultidomainGold | Angle-based Outlier Detector (ABOD)        | 0.335           | 0.512 | 0.508            |
| SAGE MultidomainGold | Deep Isolation Forest (DIF)                | 0.241           | 0.519 | 0.519            |
| SAGE MultidomainGold | QMCD                                       | 0.0             | 0.498 | 0.495            |
| ----                 | -----                                      | -----           | ----  | ----             |
| SAGE RUSpellRU       | KPCA                                       | 0.534           | 0.509 | 0.496            |
| SAGE RUSpellRU       | LUNAR                                      | 0.457           | 0.523 | 0.497            |
| SAGE RUSpellRU       | Probabilistic Mixture Modeling (GMM)       | 0.402           | 0.41  | 0.415            |
| SAGE RUSpellRU       | Average KNN                                | 0.352           | 0.527 | 0.503            |
| SAGE RUSpellRU       | Median KNN                                 | 0.334           | 0.526 | 0.507            |
| SAGE RUSpellRU       | K Nearest Neighbors (KNN)                  | 0.318           | 0.526 | 0.497            |
| SAGE RUSpellRU       | Cluster-based Local Outlier Factor (CBLOF) | 0.297           | 0.551 | 0.513            |
| SAGE RUSpellRU       | Minimum Covariance Determinant (MCD)       | 0.277           | 0.425 | 0.421            |
| SAGE RUSpellRU       | One-class SVM (OCSVM)                      | 0.265           | 0.554 | 0.528            |
| SAGE RUSpellRU       | Principal Component Analysis (PCA)         | 0.258           | 0.551 | 0.515            |
| SAGE RUSpellRU       | Kernel Density Functions (KDE)             | 0.254           | 0.555 | 0.524            |
| SAGE RUSpellRU       | Histogram-based Outlier Detection (HBOS)   | 0.254           | 0.551 | 0.516            |
| SAGE RUSpellRU       | Angle-based Outlier Detector (ABOD)        | 0.253           | 0.509 | 0.481            |
| SAGE RUSpellRU       | Isolation Forest                           | 0.249           | 0.566 | 0.531            |
| SAGE RUSpellRU       | ECDF-baseD Outlier Detection (ECOD)        | 0.246           | 0.559 | 0.527            |
| SAGE RUSpellRU       | Copula-base Outlier Detection (COPOD)      | 0.23            | 0.564 | 0.528            |
| SAGE RUSpellRU       | SUOD                                       | 0.211           | 0.552 | 0.528            |
| SAGE RUSpellRU       | Deep Isolation Forest (DIF)                | 0.194           | 0.529 | 0.51             |
| SAGE RUSpellRU       | Sampling                                   | 0.184           | 0.529 | 0.509            |
| SAGE RUSpellRU       | QMCD                                       | 0.0             | 0.484 | 0.475            |
| ----                 | -----                                      | -----           | ----  | ----             |
| multiged-2023 (en)   | KPCA                                       | 0.384           | 0.4   | 0.257            |
| multiged-2023 (en)   | Probabilistic Mixture Modeling (GMM)       | 0.26            | 0.402 | 0.26             |
| multiged-2023 (en)   | LUNAR                                      | 0.256           | 0.413 | 0.27             |
| multiged-2023 (en)   | Average KNN                                | 0.202           | 0.406 | 0.265            |
| multiged-2023 (en)   | Median KNN                                 | 0.201           | 0.41  | 0.263            |
| multiged-2023 (en)   | K Nearest Neighbors (KNN)                  | 0.197           | 0.413 | 0.269            |
| multiged-2023 (en)   | Cluster-based Local Outlier Factor (CBLOF) | 0.188           | 0.436 | 0.277            |
| multiged-2023 (en)   | Histogram-based Outlier Detection (HBOS)   | 0.184           | 0.421 | 0.269            |
| multiged-2023 (en)   | Isolation Forest                           | 0.183           | 0.415 | 0.269            |
| multiged-2023 (en)   | Angle-based Outlier Detector (ABOD)        | 0.183           | 0.408 | 0.269            |
| multiged-2023 (en)   | One-class SVM (OCSVM)                      | 0.181           | 0.42  | 0.273            |
| multiged-2023 (en)   | Kernel Density Functions (KDE)             | 0.18            | 0.421 | 0.271            |
| multiged-2023 (en)   | Principal Component Analysis (PCA)         | 0.178           | 0.423 | 0.271            |
| multiged-2023 (en)   | SUOD                                       | 0.155           | 0.421 | 0.268            |
| multiged-2023 (en)   | Sampling                                   | 0.152           | 0.414 | 0.253            |
| multiged-2023 (en)   | Deep Isolation Forest (DIF)                | 0.151           | 0.482 | 0.324            |
| multiged-2023 (en)   | Copula-base Outlier Detection (COPOD)      | 0.133           | 0.45  | 0.295            |
| multiged-2023 (en)   | ECDF-baseD Outlier Detection (ECOD)        | 0.106           | 0.445 | 0.295            |
| multiged-2023 (en)   | Minimum Covariance Determinant (MCD)       | 0.104           | 0.407 | 0.269            |
| multiged-2023 (en)   | QMCD                                       | 0.024           | 0.598 | 0.423            |
| ----                 | -----                                      | -----           | ----  | ----             |
| JFLEG (en)           | KPCA                                       | 0.795           | 0.493 | 0.753            |
| JFLEG (en)           | Probabilistic Mixture Modeling (GMM)       | 0.573           | 0.473 | 0.748            |
| JFLEG (en)           | LUNAR                                      | 0.522           | 0.494 | 0.753            |
| JFLEG (en)           | Angle-based Outlier Detector (ABOD)        | 0.312           | 0.493 | 0.754            |
| JFLEG (en)           | Median KNN                                 | 0.292           | 0.495 | 0.751            |
| JFLEG (en)           | Average KNN                                | 0.291           | 0.494 | 0.753            |
| JFLEG (en)           | K Nearest Neighbors (KNN)                  | 0.266           | 0.496 | 0.752            |
| JFLEG (en)           | Isolation Forest                           | 0.262           | 0.522 | 0.759            |
| JFLEG (en)           | Cluster-based Local Outlier Factor (CBLOF) | 0.253           | 0.519 | 0.76             |
| JFLEG (en)           | One-class SVM (OCSVM)                      | 0.213           | 0.532 | 0.765            |
| JFLEG (en)           | Principal Component Analysis (PCA)         | 0.203           | 0.525 | 0.762            |
| JFLEG (en)           | Histogram-based Outlier Detection (HBOS)   | 0.202           | 0.525 | 0.763            |
| JFLEG (en)           | Deep Isolation Forest (DIF)                | 0.191           | 0.491 | 0.752            |
| JFLEG (en)           | Kernel Density Functions (KDE)             | 0.182           | 0.527 | 0.763            |
| JFLEG (en)           | SUOD                                       | 0.144           | 0.523 | 0.762            |
| JFLEG (en)           | Sampling                                   | 0.119           | 0.497 | 0.753            |
| JFLEG (en)           | ECDF-baseD Outlier Detection (ECOD)        | 0.094           | 0.51  | 0.759            |
| JFLEG (en)           | Minimum Covariance Determinant (MCD)       | 0.084           | 0.469 | 0.747            |
| JFLEG (en)           | Copula-base Outlier Detection (COPOD)      | 0.074           | 0.503 | 0.757            |
| JFLEG (en)           | QMCD                                       | 0.0             | 0.51  | 0.758            |
| ----                 | -----                                      | -----           | ----  | ----             |
| CoLa                 | KPCA                                       | 0.757           | 0.536 | 0.718            |
| CoLa                 | Probabilistic Mixture Modeling (GMM)       | 0.528           | 0.539 | 0.729            |
| CoLa                 | LUNAR                                      | 0.454           | 0.527 | 0.722            |
| CoLa                 | Cluster-based Local Outlier Factor (CBLOF) | 0.308           | 0.539 | 0.726            |
| CoLa                 | One-class SVM (OCSVM)                      | 0.253           | 0.541 | 0.722            |
| CoLa                 | Sampling                                   | 0.236           | 0.521 | 0.722            |
| CoLa                 | Kernel Density Functions (KDE)             | 0.229           | 0.543 | 0.724            |
| CoLa                 | Histogram-based Outlier Detection (HBOS)   | 0.227           | 0.543 | 0.726            |
| CoLa                 | Principal Component Analysis (PCA)         | 0.225           | 0.543 | 0.728            |
| CoLa                 | Average KNN                                | 0.219           | 0.525 | 0.721            |
| CoLa                 | Median KNN                                 | 0.215           | 0.525 | 0.721            |
| CoLa                 | K Nearest Neighbors (KNN)                  | 0.207           | 0.531 | 0.723            |
| CoLa                 | ECDF-baseD Outlier Detection (ECOD)        | 0.206           | 0.547 | 0.729            |
| CoLa                 | Isolation Forest                           | 0.201           | 0.502 | 0.72             |
| CoLa                 | Deep Isolation Forest (DIF)                | 0.191           | 0.512 | 0.717            |
| CoLa                 | Angle-based Outlier Detector (ABOD)        | 0.183           | 0.514 | 0.72             |
| CoLa                 | SUOD                                       | 0.18            | 0.544 | 0.726            |
| CoLa                 | Copula-base Outlier Detection (COPOD)      | 0.175           | 0.547 | 0.728            |
| CoLa                 | Minimum Covariance Determinant (MCD)       | 0.15            | 0.543 | 0.727            |
| CoLa                 | QMCD                                       | 0.0             | 0.482 | 0.703            |

