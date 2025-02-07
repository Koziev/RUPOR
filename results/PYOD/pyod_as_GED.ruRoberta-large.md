

Train set: 10000 samples in domains multilingual-gec (en)|multiged-2023 (en)

Test set: 1917 samples in domain CoLa
Embedder model: ai-forever/ruRoberta-large



--------------------------------------------------------------------------------
## BEST ALGORITHM PER DOMAIN

| Domain               | Best Algorithm | F<sub>0.5</sub>    |
|----------------------|----------------|--------------------|
| RUPOR poetry         | KPCA           | 0.7244858694257984 |
| RUPOR prose          | KPCA           | 0.6723070930886744 |
| RuCoLa               | KPCA           | 0.7972864051585169 |
| SAGE MultidomainGold | KPCA           | 0.551194939081537  |
| SAGE RUSpellRU       | KPCA           | 0.5648163133193074 |
| multiged-2023 (en)   | KPCA           | 0.3800448004859714 |
| JFLEG (en)           | KPCA           | 0.795389461626575  |
| CoLa                 | KPCA           | 0.7494456762749445 |



--------------------------------------------------------------------------------
## METRICS FOR ALL ALGORITHMS

| Domain               | Algorithm                                  | F<sub>0.5</sub> | ROC   | Precision@rank n |
|----------------------|--------------------------------------------|-----------------|-------|------------------|
| RUPOR poetry         | KPCA                                       | 0.724           | 0.413 | 0.643            |
| RUPOR poetry         | Kernel Density Functions (KDE)             | 0.724           | 0.425 | 0.645            |
| RUPOR poetry         | Angle-based Outlier Detector (ABOD)        | 0.095           | 0.456 | 0.662            |
| RUPOR poetry         | Probabilistic Mixture Modeling (GMM)       | 0.025           | 0.379 | 0.629            |
| RUPOR poetry         | Deep Isolation Forest (DIF)                | 0.022           | 0.474 | 0.667            |
| RUPOR poetry         | LUNAR                                      | 0.005           | 0.425 | 0.645            |
| RUPOR poetry         | Cluster-based Local Outlier Factor (CBLOF) | 0.004           | 0.437 | 0.651            |
| RUPOR poetry         | ECDF-baseD Outlier Detection (ECOD)        | 0.003           | 0.462 | 0.664            |
| RUPOR poetry         | Average KNN                                | 0.002           | 0.423 | 0.645            |
| RUPOR poetry         | K Nearest Neighbors (KNN)                  | 0.001           | 0.424 | 0.646            |
| RUPOR poetry         | Median KNN                                 | 0.001           | 0.424 | 0.644            |
| RUPOR poetry         | Isolation Forest                           | 0.001           | 0.463 | 0.663            |
| RUPOR poetry         | SUOD                                       | 0.001           | 0.44  | 0.652            |
| RUPOR poetry         | Copula-base Outlier Detection (COPOD)      | 0.001           | 0.448 | 0.656            |
| RUPOR poetry         | Minimum Covariance Determinant (MCD)       | 0.0             | 0.383 | 0.63             |
| RUPOR poetry         | Principal Component Analysis (PCA)         | 0.0             | 0.466 | 0.667            |
| RUPOR poetry         | Histogram-based Outlier Detection (HBOS)   | 0.0             | 0.461 | 0.665            |
| RUPOR poetry         | QMCD                                       | 0.0             | 0.578 | 0.714            |
| RUPOR poetry         | Sampling                                   | 0.0             | 0.416 | 0.644            |
| RUPOR poetry         | One-class SVM (OCSVM)                      | 0.0             | 0.464 | 0.663            |
| ----                 | -----                                      | -----           | ----  | ----             |
| RUPOR prose          | KPCA                                       | 0.672           | 0.418 | 0.592            |
| RUPOR prose          | Kernel Density Functions (KDE)             | 0.672           | 0.46  | 0.608            |
| RUPOR prose          | Angle-based Outlier Detector (ABOD)        | 0.342           | 0.42  | 0.588            |
| RUPOR prose          | Probabilistic Mixture Modeling (GMM)       | 0.32            | 0.37  | 0.566            |
| RUPOR prose          | LUNAR                                      | 0.22            | 0.419 | 0.589            |
| RUPOR prose          | Average KNN                                | 0.149           | 0.425 | 0.593            |
| RUPOR prose          | Median KNN                                 | 0.139           | 0.426 | 0.592            |
| RUPOR prose          | K Nearest Neighbors (KNN)                  | 0.128           | 0.429 | 0.595            |
| RUPOR prose          | Cluster-based Local Outlier Factor (CBLOF) | 0.127           | 0.428 | 0.598            |
| RUPOR prose          | Isolation Forest                           | 0.068           | 0.46  | 0.607            |
| RUPOR prose          | SUOD                                       | 0.054           | 0.432 | 0.599            |
| RUPOR prose          | One-class SVM (OCSVM)                      | 0.046           | 0.452 | 0.608            |
| RUPOR prose          | Sampling                                   | 0.043           | 0.453 | 0.607            |
| RUPOR prose          | Histogram-based Outlier Detection (HBOS)   | 0.035           | 0.448 | 0.607            |
| RUPOR prose          | Principal Component Analysis (PCA)         | 0.034           | 0.448 | 0.607            |
| RUPOR prose          | ECDF-baseD Outlier Detection (ECOD)        | 0.028           | 0.458 | 0.61             |
| RUPOR prose          | Copula-base Outlier Detection (COPOD)      | 0.025           | 0.451 | 0.606            |
| RUPOR prose          | Minimum Covariance Determinant (MCD)       | 0.023           | 0.393 | 0.577            |
| RUPOR prose          | Deep Isolation Forest (DIF)                | 0.009           | 0.474 | 0.613            |
| RUPOR prose          | QMCD                                       | 0.0             | 0.577 | 0.659            |
| ----                 | -----                                      | -----           | ----  | ----             |
| RuCoLa               | KPCA                                       | 0.797           | 0.488 | 0.769            |
| RuCoLa               | Kernel Density Functions (KDE)             | 0.796           | 0.476 | 0.76             |
| RuCoLa               | Angle-based Outlier Detector (ABOD)        | 0.155           | 0.48  | 0.765            |
| RuCoLa               | Probabilistic Mixture Modeling (GMM)       | 0.12            | 0.475 | 0.766            |
| RuCoLa               | LUNAR                                      | 0.02            | 0.487 | 0.763            |
| RuCoLa               | Isolation Forest                           | 0.008           | 0.493 | 0.769            |
| RuCoLa               | Deep Isolation Forest (DIF)                | 0.004           | 0.458 | 0.755            |
| RuCoLa               | SUOD                                       | 0.004           | 0.502 | 0.77             |
| RuCoLa               | Cluster-based Local Outlier Factor (CBLOF) | 0.004           | 0.501 | 0.774            |
| RuCoLa               | Average KNN                                | 0.004           | 0.492 | 0.762            |
| RuCoLa               | K Nearest Neighbors (KNN)                  | 0.0             | 0.504 | 0.769            |
| RuCoLa               | Median KNN                                 | 0.0             | 0.502 | 0.769            |
| RuCoLa               | Minimum Covariance Determinant (MCD)       | 0.0             | 0.484 | 0.76             |
| RuCoLa               | Principal Component Analysis (PCA)         | 0.0             | 0.51  | 0.777            |
| RuCoLa               | Histogram-based Outlier Detection (HBOS)   | 0.0             | 0.509 | 0.782            |
| RuCoLa               | Copula-base Outlier Detection (COPOD)      | 0.0             | 0.512 | 0.776            |
| RuCoLa               | ECDF-baseD Outlier Detection (ECOD)        | 0.0             | 0.5   | 0.77             |
| RuCoLa               | QMCD                                       | 0.0             | 0.521 | 0.773            |
| RuCoLa               | Sampling                                   | 0.0             | 0.508 | 0.768            |
| RuCoLa               | One-class SVM (OCSVM)                      | 0.0             | 0.519 | 0.778            |
| ----                 | -----                                      | -----           | ----  | ----             |
| SAGE MultidomainGold | KPCA                                       | 0.551           | 0.418 | 0.439            |
| SAGE MultidomainGold | Kernel Density Functions (KDE)             | 0.551           | 0.469 | 0.482            |
| SAGE MultidomainGold | Probabilistic Mixture Modeling (GMM)       | 0.163           | 0.374 | 0.4              |
| SAGE MultidomainGold | Angle-based Outlier Detector (ABOD)        | 0.153           | 0.449 | 0.462            |
| SAGE MultidomainGold | Cluster-based Local Outlier Factor (CBLOF) | 0.024           | 0.444 | 0.461            |
| SAGE MultidomainGold | LUNAR                                      | 0.018           | 0.414 | 0.439            |
| SAGE MultidomainGold | K Nearest Neighbors (KNN)                  | 0.015           | 0.421 | 0.437            |
| SAGE MultidomainGold | Average KNN                                | 0.015           | 0.415 | 0.434            |
| SAGE MultidomainGold | Minimum Covariance Determinant (MCD)       | 0.01            | 0.379 | 0.402            |
| SAGE MultidomainGold | Median KNN                                 | 0.01            | 0.415 | 0.435            |
| SAGE MultidomainGold | Deep Isolation Forest (DIF)                | 0.005           | 0.462 | 0.468            |
| SAGE MultidomainGold | Copula-base Outlier Detection (COPOD)      | 0.005           | 0.452 | 0.459            |
| SAGE MultidomainGold | Principal Component Analysis (PCA)         | 0.005           | 0.456 | 0.467            |
| SAGE MultidomainGold | Histogram-based Outlier Detection (HBOS)   | 0.005           | 0.456 | 0.465            |
| SAGE MultidomainGold | ECDF-baseD Outlier Detection (ECOD)        | 0.005           | 0.457 | 0.467            |
| SAGE MultidomainGold | One-class SVM (OCSVM)                      | 0.005           | 0.473 | 0.484            |
| SAGE MultidomainGold | Sampling                                   | 0.005           | 0.444 | 0.464            |
| SAGE MultidomainGold | Isolation Forest                           | 0.005           | 0.479 | 0.484            |
| SAGE MultidomainGold | SUOD                                       | 0.005           | 0.437 | 0.451            |
| SAGE MultidomainGold | QMCD                                       | 0.0             | 0.582 | 0.56             |
| ----                 | -----                                      | -----           | ----  | ----             |
| SAGE RUSpellRU       | KPCA                                       | 0.565           | 0.238 | 0.312            |
| SAGE RUSpellRU       | Kernel Density Functions (KDE)             | 0.564           | 0.385 | 0.462            |
| SAGE RUSpellRU       | Angle-based Outlier Detector (ABOD)        | 0.103           | 0.306 | 0.361            |
| SAGE RUSpellRU       | Probabilistic Mixture Modeling (GMM)       | 0.077           | 0.218 | 0.293            |
| SAGE RUSpellRU       | Cluster-based Local Outlier Factor (CBLOF) | 0.013           | 0.255 | 0.322            |
| SAGE RUSpellRU       | K Nearest Neighbors (KNN)                  | 0.007           | 0.244 | 0.313            |
| SAGE RUSpellRU       | Median KNN                                 | 0.007           | 0.241 | 0.315            |
| SAGE RUSpellRU       | Average KNN                                | 0.007           | 0.239 | 0.308            |
| SAGE RUSpellRU       | LUNAR                                      | 0.006           | 0.236 | 0.318            |
| SAGE RUSpellRU       | Isolation Forest                           | 0.0             | 0.313 | 0.375            |
| SAGE RUSpellRU       | Deep Isolation Forest (DIF)                | 0.0             | 0.414 | 0.455            |
| SAGE RUSpellRU       | SUOD                                       | 0.0             | 0.24  | 0.313            |
| SAGE RUSpellRU       | Minimum Covariance Determinant (MCD)       | 0.0             | 0.226 | 0.303            |
| SAGE RUSpellRU       | Principal Component Analysis (PCA)         | 0.0             | 0.269 | 0.336            |
| SAGE RUSpellRU       | Histogram-based Outlier Detection (HBOS)   | 0.0             | 0.269 | 0.336            |
| SAGE RUSpellRU       | Copula-base Outlier Detection (COPOD)      | 0.0             | 0.291 | 0.352            |
| SAGE RUSpellRU       | ECDF-baseD Outlier Detection (ECOD)        | 0.0             | 0.283 | 0.34             |
| SAGE RUSpellRU       | QMCD                                       | 0.0             | 0.761 | 0.708            |
| SAGE RUSpellRU       | Sampling                                   | 0.0             | 0.313 | 0.368            |
| SAGE RUSpellRU       | One-class SVM (OCSVM)                      | 0.0             | 0.275 | 0.346            |
| ----                 | -----                                      | -----           | ----  | ----             |
| multiged-2023 (en)   | KPCA                                       | 0.38            | 0.581 | 0.419            |
| multiged-2023 (en)   | Kernel Density Functions (KDE)             | 0.378           | 0.581 | 0.421            |
| multiged-2023 (en)   | Deep Isolation Forest (DIF)                | 0.286           | 0.628 | 0.454            |
| multiged-2023 (en)   | ECDF-baseD Outlier Detection (ECOD)        | 0.268           | 0.643 | 0.473            |
| multiged-2023 (en)   | Copula-base Outlier Detection (COPOD)      | 0.259           | 0.643 | 0.47             |
| multiged-2023 (en)   | LUNAR                                      | 0.233           | 0.587 | 0.415            |
| multiged-2023 (en)   | Cluster-based Local Outlier Factor (CBLOF) | 0.233           | 0.636 | 0.46             |
| multiged-2023 (en)   | Principal Component Analysis (PCA)         | 0.231           | 0.632 | 0.463            |
| multiged-2023 (en)   | Histogram-based Outlier Detection (HBOS)   | 0.23            | 0.633 | 0.46             |
| multiged-2023 (en)   | One-class SVM (OCSVM)                      | 0.228           | 0.603 | 0.433            |
| multiged-2023 (en)   | Isolation Forest                           | 0.226           | 0.635 | 0.456            |
| multiged-2023 (en)   | Sampling                                   | 0.224           | 0.641 | 0.471            |
| multiged-2023 (en)   | Probabilistic Mixture Modeling (GMM)       | 0.217           | 0.559 | 0.382            |
| multiged-2023 (en)   | SUOD                                       | 0.215           | 0.641 | 0.467            |
| multiged-2023 (en)   | Minimum Covariance Determinant (MCD)       | 0.215           | 0.551 | 0.367            |
| multiged-2023 (en)   | K Nearest Neighbors (KNN)                  | 0.173           | 0.614 | 0.44             |
| multiged-2023 (en)   | Median KNN                                 | 0.158           | 0.6   | 0.431            |
| multiged-2023 (en)   | Average KNN                                | 0.151           | 0.591 | 0.423            |
| multiged-2023 (en)   | Angle-based Outlier Detector (ABOD)        | 0.138           | 0.509 | 0.355            |
| multiged-2023 (en)   | QMCD                                       | 0.076           | 0.426 | 0.273            |
| ----                 | -----                                      | -----           | ----  | ----             |
| JFLEG (en)           | KPCA                                       | 0.795           | 0.428 | 0.742            |
| JFLEG (en)           | Kernel Density Functions (KDE)             | 0.795           | 0.43  | 0.743            |
| JFLEG (en)           | Angle-based Outlier Detector (ABOD)        | 0.113           | 0.456 | 0.745            |
| JFLEG (en)           | LUNAR                                      | 0.066           | 0.436 | 0.745            |
| JFLEG (en)           | Probabilistic Mixture Modeling (GMM)       | 0.043           | 0.406 | 0.739            |
| JFLEG (en)           | Deep Isolation Forest (DIF)                | 0.015           | 0.459 | 0.749            |
| JFLEG (en)           | Average KNN                                | 0.011           | 0.432 | 0.743            |
| JFLEG (en)           | Median KNN                                 | 0.01            | 0.431 | 0.742            |
| JFLEG (en)           | K Nearest Neighbors (KNN)                  | 0.009           | 0.432 | 0.743            |
| JFLEG (en)           | ECDF-baseD Outlier Detection (ECOD)        | 0.004           | 0.466 | 0.75             |
| JFLEG (en)           | Minimum Covariance Determinant (MCD)       | 0.004           | 0.408 | 0.737            |
| JFLEG (en)           | SUOD                                       | 0.003           | 0.455 | 0.747            |
| JFLEG (en)           | Copula-base Outlier Detection (COPOD)      | 0.003           | 0.439 | 0.741            |
| JFLEG (en)           | Isolation Forest                           | 0.002           | 0.463 | 0.747            |
| JFLEG (en)           | Histogram-based Outlier Detection (HBOS)   | 0.002           | 0.468 | 0.751            |
| JFLEG (en)           | Cluster-based Local Outlier Factor (CBLOF) | 0.002           | 0.442 | 0.743            |
| JFLEG (en)           | Principal Component Analysis (PCA)         | 0.001           | 0.475 | 0.752            |
| JFLEG (en)           | One-class SVM (OCSVM)                      | 0.001           | 0.501 | 0.757            |
| JFLEG (en)           | QMCD                                       | 0.0             | 0.565 | 0.776            |
| JFLEG (en)           | Sampling                                   | 0.0             | 0.453 | 0.745            |
| ----                 | -----                                      | -----           | ----  | ----             |
| CoLa                 | KPCA                                       | 0.749           | 0.495 | 0.708            |
| CoLa                 | Kernel Density Functions (KDE)             | 0.749           | 0.494 | 0.706            |
| CoLa                 | LUNAR                                      | 0.419           | 0.494 | 0.704            |
| CoLa                 | Angle-based Outlier Detector (ABOD)        | 0.318           | 0.473 | 0.696            |
| CoLa                 | Probabilistic Mixture Modeling (GMM)       | 0.256           | 0.493 | 0.706            |
| CoLa                 | Average KNN                                | 0.171           | 0.49  | 0.706            |
| CoLa                 | Median KNN                                 | 0.164           | 0.491 | 0.704            |
| CoLa                 | K Nearest Neighbors (KNN)                  | 0.144           | 0.488 | 0.706            |
| CoLa                 | Isolation Forest                           | 0.042           | 0.5   | 0.71             |
| CoLa                 | Minimum Covariance Determinant (MCD)       | 0.018           | 0.501 | 0.713            |
| CoLa                 | SUOD                                       | 0.014           | 0.499 | 0.713            |
| CoLa                 | Deep Isolation Forest (DIF)                | 0.011           | 0.514 | 0.724            |
| CoLa                 | Cluster-based Local Outlier Factor (CBLOF) | 0.011           | 0.495 | 0.707            |
| CoLa                 | Principal Component Analysis (PCA)         | 0.011           | 0.5   | 0.713            |
| CoLa                 | Histogram-based Outlier Detection (HBOS)   | 0.011           | 0.498 | 0.711            |
| CoLa                 | Copula-base Outlier Detection (COPOD)      | 0.011           | 0.498 | 0.706            |
| CoLa                 | ECDF-baseD Outlier Detection (ECOD)        | 0.011           | 0.505 | 0.714            |
| CoLa                 | Sampling                                   | 0.011           | 0.492 | 0.708            |
| CoLa                 | One-class SVM (OCSVM)                      | 0.007           | 0.5   | 0.713            |
| CoLa                 | QMCD                                       | 0.0             | 0.505 | 0.714            |

