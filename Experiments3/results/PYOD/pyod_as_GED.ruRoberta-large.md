Embedder model: ai-forever/ruRoberta-large

NUM_TRAIN_SAMPLES=10000
NUM_TEST_SAMPLES=10000


--------------------------------------------------------------------------------
## BEST ALGORITHM PER DOMAIN

| Domain               | Best Algorithm                       | F<sub>0.5</sub> |
|----------------------|--------------------------------------|-----------------|
| RUPOR poetry         | KPCA                                 | 0.56            |
| RUPOR prose          | KPCA                                 | 0.56            |
| RuCoLa               | Median KNN                           | 0.56            |
| SAGE MultidomainGold | Kernel Density Functions (KDE)       | 0.56            |
| SAGE RUSpellRU       | Kernel Density Functions (KDE)       | 0.55            |
| multiged-2023 (en)   | Deep Isolation Forest (DIF)          | 0.58            |
| JFLEG (en)           | KPCA                                 | 0.56            |
| CoLa                 | Minimum Covariance Determinant (MCD) | 0.56            |



--------------------------------------------------------------------------------
## METRICS FOR ALL ALGORITHMS

| Domain               | Algorithm                                  | F<sub>0.5</sub> | F<sub>1</sub> | Precision | Recall | ROC  | Precision@rank n | support<sub>0</sub> | support<sub>1</sub> |
|----------------------|--------------------------------------------|-----------------|---------------|-----------|--------|------|------------------|---------------------|---------------------|
| RUPOR poetry         | KPCA                                       | 0.56            | 0.67          | 0.5       | 1.0    | 0.42 | 0.43             | 4013                | 4013                |
| RUPOR poetry         | Kernel Density Functions (KDE)             | 0.56            | 0.67          | 0.5       | 1.0    | 0.43 | 0.44             | 4013                | 4013                |
| RUPOR poetry         | Deep Isolation Forest (DIF)                | 0.5             | 0.52          | 0.49      | 0.57   | 0.47 | 0.48             | 4013                | 4013                |
| RUPOR poetry         | Angle-based Outlier Detector (ABOD)        | 0.47            | 0.47          | 0.47      | 0.47   | 0.46 | 0.47             | 4013                | 4013                |
| RUPOR poetry         | One-class SVM (OCSVM)                      | 0.44            | 0.41          | 0.46      | 0.36   | 0.46 | 0.47             | 4013                | 4013                |
| RUPOR poetry         | Minimum Covariance Determinant (MCD)       | 0.4             | 0.4           | 0.41      | 0.39   | 0.39 | 0.41             | 4013                | 4013                |
| RUPOR poetry         | Principal Component Analysis (PCA)         | 0.39            | 0.32          | 0.46      | 0.25   | 0.46 | 0.47             | 4013                | 4013                |
| RUPOR poetry         | ECDF-baseD Outlier Detection (ECOD)        | 0.38            | 0.3           | 0.46      | 0.22   | 0.46 | 0.47             | 4013                | 4013                |
| RUPOR poetry         | Probabilistic Mixture Modeling (GMM)       | 0.37            | 0.35          | 0.39      | 0.32   | 0.38 | 0.41             | 4013                | 4013                |
| RUPOR poetry         | Isolation Forest                           | 0.37            | 0.29          | 0.46      | 0.21   | 0.47 | 0.47             | 4013                | 4013                |
| RUPOR poetry         | Histogram-based Outlier Detection (HBOS)   | 0.37            | 0.29          | 0.45      | 0.22   | 0.46 | 0.47             | 4013                | 4013                |
| RUPOR poetry         | SUOD                                       | 0.34            | 0.26          | 0.42      | 0.19   | 0.44 | 0.45             | 4013                | 4013                |
| RUPOR poetry         | Copula-base Outlier Detection (COPOD)      | 0.32            | 0.22          | 0.44      | 0.15   | 0.45 | 0.46             | 4013                | 4013                |
| RUPOR poetry         | Cluster-based Local Outlier Factor (CBLOF) | 0.31            | 0.22          | 0.42      | 0.15   | 0.44 | 0.45             | 4013                | 4013                |
| RUPOR poetry         | Sampling                                   | 0.3             | 0.21          | 0.43      | 0.14   | 0.46 | 0.47             | 4013                | 4013                |
| RUPOR poetry         | Average KNN                                | 0.29            | 0.21          | 0.41      | 0.14   | 0.43 | 0.45             | 4013                | 4013                |
| RUPOR poetry         | Median KNN                                 | 0.29            | 0.2           | 0.41      | 0.13   | 0.43 | 0.44             | 4013                | 4013                |
| RUPOR poetry         | K Nearest Neighbors (KNN)                  | 0.27            | 0.18          | 0.41      | 0.12   | 0.43 | 0.44             | 4013                | 4013                |
| RUPOR poetry         | LUNAR                                      | 0.0             | 0.0           | 0.6       | 0.0    | 0.43 | 0.44             | 4013                | 4013                |
| RUPOR poetry         | QMCD                                       | 0.0             | 0.0           | 0.0       | 0.0    | 0.57 | 0.56             | 4013                | 4013                |
| ----                 | -----                                      | -----           | ----          | ----      | ----   | ---- | ----             | ----                | ----                |
| RUPOR prose          | KPCA                                       | 0.56            | 0.67          | 0.5       | 1.0    | 0.41 | 0.45             | 5000                | 5000                |
| RUPOR prose          | Kernel Density Functions (KDE)             | 0.56            | 0.67          | 0.5       | 1.0    | 0.46 | 0.49             | 5000                | 5000                |
| RUPOR prose          | Minimum Covariance Determinant (MCD)       | 0.54            | 0.65          | 0.49      | 0.95   | 0.39 | 0.43             | 5000                | 5000                |
| RUPOR prose          | Probabilistic Mixture Modeling (GMM)       | 0.53            | 0.62          | 0.48      | 0.87   | 0.36 | 0.41             | 5000                | 5000                |
| RUPOR prose          | Median KNN                                 | 0.52            | 0.6           | 0.48      | 0.8    | 0.43 | 0.46             | 5000                | 5000                |
| RUPOR prose          | Average KNN                                | 0.52            | 0.6           | 0.48      | 0.8    | 0.43 | 0.46             | 5000                | 5000                |
| RUPOR prose          | Angle-based Outlier Detector (ABOD)        | 0.52            | 0.6           | 0.48      | 0.78   | 0.43 | 0.44             | 5000                | 5000                |
| RUPOR prose          | K Nearest Neighbors (KNN)                  | 0.52            | 0.6           | 0.48      | 0.78   | 0.43 | 0.46             | 5000                | 5000                |
| RUPOR prose          | Cluster-based Local Outlier Factor (CBLOF) | 0.51            | 0.57          | 0.48      | 0.72   | 0.42 | 0.45             | 5000                | 5000                |
| RUPOR prose          | Histogram-based Outlier Detection (HBOS)   | 0.51            | 0.56          | 0.48      | 0.67   | 0.45 | 0.47             | 5000                | 5000                |
| RUPOR prose          | Sampling                                   | 0.51            | 0.57          | 0.48      | 0.71   | 0.44 | 0.46             | 5000                | 5000                |
| RUPOR prose          | Principal Component Analysis (PCA)         | 0.51            | 0.55          | 0.48      | 0.65   | 0.45 | 0.47             | 5000                | 5000                |
| RUPOR prose          | Isolation Forest                           | 0.5             | 0.55          | 0.48      | 0.64   | 0.44 | 0.47             | 5000                | 5000                |
| RUPOR prose          | SUOD                                       | 0.5             | 0.55          | 0.47      | 0.66   | 0.43 | 0.46             | 5000                | 5000                |
| RUPOR prose          | One-class SVM (OCSVM)                      | 0.5             | 0.53          | 0.48      | 0.59   | 0.45 | 0.47             | 5000                | 5000                |
| RUPOR prose          | Copula-base Outlier Detection (COPOD)      | 0.5             | 0.53          | 0.48      | 0.59   | 0.45 | 0.47             | 5000                | 5000                |
| RUPOR prose          | Deep Isolation Forest (DIF)                | 0.49            | 0.51          | 0.48      | 0.55   | 0.47 | 0.48             | 5000                | 5000                |
| RUPOR prose          | ECDF-baseD Outlier Detection (ECOD)        | 0.49            | 0.5           | 0.48      | 0.53   | 0.46 | 0.47             | 5000                | 5000                |
| RUPOR prose          | LUNAR                                      | 0.18            | 0.11          | 0.31      | 0.07   | 0.42 | 0.46             | 5000                | 5000                |
| RUPOR prose          | QMCD                                       | 0.0             | 0.0           | 0.0       | 0.0    | 0.58 | 0.54             | 5000                | 5000                |
| ----                 | -----                                      | -----           | ----          | ----      | ----   | ---- | ----             | ----                | ----                |
| RuCoLa               | Median KNN                                 | 0.56            | 0.63          | 0.52      | 0.8    | 0.51 | 0.52             | 374                 | 374                 |
| RuCoLa               | Minimum Covariance Determinant (MCD)       | 0.56            | 0.66          | 0.51      | 0.96   | 0.49 | 0.49             | 374                 | 374                 |
| RuCoLa               | K Nearest Neighbors (KNN)                  | 0.56            | 0.63          | 0.52      | 0.78   | 0.51 | 0.51             | 374                 | 374                 |
| RuCoLa               | Kernel Density Functions (KDE)             | 0.55            | 0.67          | 0.5       | 1.0    | 0.48 | 0.47             | 374                 | 374                 |
| RuCoLa               | KPCA                                       | 0.55            | 0.66          | 0.5       | 0.99   | 0.49 | 0.49             | 374                 | 374                 |
| RuCoLa               | Probabilistic Mixture Modeling (GMM)       | 0.55            | 0.64          | 0.51      | 0.85   | 0.47 | 0.48             | 374                 | 374                 |
| RuCoLa               | Average KNN                                | 0.55            | 0.62          | 0.51      | 0.78   | 0.49 | 0.51             | 374                 | 374                 |
| RuCoLa               | Sampling                                   | 0.55            | 0.59          | 0.52      | 0.69   | 0.51 | 0.53             | 374                 | 374                 |
| RuCoLa               | Copula-base Outlier Detection (COPOD)      | 0.54            | 0.58          | 0.52      | 0.64   | 0.52 | 0.51             | 374                 | 374                 |
| RuCoLa               | Cluster-based Local Outlier Factor (CBLOF) | 0.54            | 0.59          | 0.51      | 0.7    | 0.5  | 0.5              | 374                 | 374                 |
| RuCoLa               | Isolation Forest                           | 0.54            | 0.56          | 0.52      | 0.62   | 0.52 | 0.52             | 374                 | 374                 |
| RuCoLa               | Histogram-based Outlier Detection (HBOS)   | 0.53            | 0.54          | 0.51      | 0.58   | 0.51 | 0.5              | 374                 | 374                 |
| RuCoLa               | Angle-based Outlier Detector (ABOD)        | 0.53            | 0.57          | 0.5       | 0.66   | 0.49 | 0.5              | 374                 | 374                 |
| RuCoLa               | SUOD                                       | 0.52            | 0.53          | 0.5       | 0.57   | 0.5  | 0.49             | 374                 | 374                 |
| RuCoLa               | Principal Component Analysis (PCA)         | 0.51            | 0.52          | 0.5       | 0.53   | 0.51 | 0.5              | 374                 | 374                 |
| RuCoLa               | One-class SVM (OCSVM)                      | 0.5             | 0.49          | 0.51      | 0.47   | 0.52 | 0.52             | 374                 | 374                 |
| RuCoLa               | Deep Isolation Forest (DIF)                | 0.5             | 0.53          | 0.48      | 0.59   | 0.47 | 0.49             | 374                 | 374                 |
| RuCoLa               | ECDF-baseD Outlier Detection (ECOD)        | 0.48            | 0.48          | 0.49      | 0.47   | 0.5  | 0.49             | 374                 | 374                 |
| RuCoLa               | LUNAR                                      | 0.02            | 0.01          | 0.14      | 0.01   | 0.49 | 0.52             | 374                 | 374                 |
| RuCoLa               | QMCD                                       | 0.0             | 0.0           | 0.0       | 0.0    | 0.52 | 0.5              | 374                 | 374                 |
| ----                 | -----                                      | -----           | ----          | ----      | ----   | ---- | ----             | ----                | ----                |
| SAGE MultidomainGold | Kernel Density Functions (KDE)             | 0.56            | 0.67          | 0.5       | 1.0    | 0.46 | 0.48             | 948                 | 948                 |
| SAGE MultidomainGold | KPCA                                       | 0.55            | 0.67          | 0.5       | 1.0    | 0.42 | 0.45             | 948                 | 948                 |
| SAGE MultidomainGold | Minimum Covariance Determinant (MCD)       | 0.54            | 0.64          | 0.49      | 0.93   | 0.38 | 0.41             | 948                 | 948                 |
| SAGE MultidomainGold | Probabilistic Mixture Modeling (GMM)       | 0.53            | 0.61          | 0.48      | 0.83   | 0.38 | 0.4              | 948                 | 948                 |
| SAGE MultidomainGold | Angle-based Outlier Detector (ABOD)        | 0.5             | 0.54          | 0.48      | 0.61   | 0.44 | 0.46             | 948                 | 948                 |
| SAGE MultidomainGold | Cluster-based Local Outlier Factor (CBLOF) | 0.5             | 0.54          | 0.48      | 0.62   | 0.44 | 0.46             | 948                 | 948                 |
| SAGE MultidomainGold | Average KNN                                | 0.5             | 0.54          | 0.47      | 0.65   | 0.42 | 0.45             | 948                 | 948                 |
| SAGE MultidomainGold | Deep Isolation Forest (DIF)                | 0.49            | 0.51          | 0.48      | 0.55   | 0.46 | 0.47             | 948                 | 948                 |
| SAGE MultidomainGold | Isolation Forest                           | 0.49            | 0.5           | 0.49      | 0.51   | 0.48 | 0.48             | 948                 | 948                 |
| SAGE MultidomainGold | K Nearest Neighbors (KNN)                  | 0.49            | 0.54          | 0.47      | 0.63   | 0.43 | 0.44             | 948                 | 948                 |
| SAGE MultidomainGold | Median KNN                                 | 0.49            | 0.54          | 0.46      | 0.64   | 0.42 | 0.45             | 948                 | 948                 |
| SAGE MultidomainGold | One-class SVM (OCSVM)                      | 0.48            | 0.47          | 0.49      | 0.46   | 0.48 | 0.49             | 948                 | 948                 |
| SAGE MultidomainGold | Sampling                                   | 0.48            | 0.5           | 0.46      | 0.54   | 0.45 | 0.46             | 948                 | 948                 |
| SAGE MultidomainGold | Histogram-based Outlier Detection (HBOS)   | 0.47            | 0.48          | 0.47      | 0.49   | 0.46 | 0.47             | 948                 | 948                 |
| SAGE MultidomainGold | Principal Component Analysis (PCA)         | 0.47            | 0.47          | 0.47      | 0.48   | 0.46 | 0.47             | 948                 | 948                 |
| SAGE MultidomainGold | Copula-base Outlier Detection (COPOD)      | 0.47            | 0.47          | 0.47      | 0.48   | 0.45 | 0.46             | 948                 | 948                 |
| SAGE MultidomainGold | ECDF-baseD Outlier Detection (ECOD)        | 0.46            | 0.45          | 0.47      | 0.44   | 0.46 | 0.47             | 948                 | 948                 |
| SAGE MultidomainGold | SUOD                                       | 0.46            | 0.47          | 0.45      | 0.5    | 0.43 | 0.44             | 948                 | 948                 |
| SAGE MultidomainGold | LUNAR                                      | 0.02            | 0.01          | 0.13      | 0.01   | 0.42 | 0.45             | 948                 | 948                 |
| SAGE MultidomainGold | QMCD                                       | 0.0             | 0.0           | 0.0       | 0.0    | 0.57 | 0.55             | 948                 | 948                 |
| ----                 | -----                                      | -----           | ----          | ----      | ----   | ---- | ----             | ----                | ----                |
| SAGE RUSpellRU       | Kernel Density Functions (KDE)             | 0.55            | 0.66          | 0.5       | 0.99   | 0.38 | 0.45             | 672                 | 672                 |
| SAGE RUSpellRU       | KPCA                                       | 0.55            | 0.66          | 0.5       | 0.99   | 0.23 | 0.29             | 672                 | 672                 |
| SAGE RUSpellRU       | Minimum Covariance Determinant (MCD)       | 0.51            | 0.6           | 0.46      | 0.85   | 0.22 | 0.29             | 672                 | 672                 |
| SAGE RUSpellRU       | Angle-based Outlier Detector (ABOD)        | 0.46            | 0.51          | 0.43      | 0.64   | 0.29 | 0.35             | 672                 | 672                 |
| SAGE RUSpellRU       | Probabilistic Mixture Modeling (GMM)       | 0.45            | 0.52          | 0.42      | 0.68   | 0.22 | 0.28             | 672                 | 672                 |
| SAGE RUSpellRU       | Deep Isolation Forest (DIF)                | 0.45            | 0.46          | 0.44      | 0.5    | 0.4  | 0.43             | 672                 | 672                 |
| SAGE RUSpellRU       | Median KNN                                 | 0.42            | 0.46          | 0.39      | 0.56   | 0.24 | 0.31             | 672                 | 672                 |
| SAGE RUSpellRU       | Average KNN                                | 0.42            | 0.46          | 0.39      | 0.56   | 0.24 | 0.29             | 672                 | 672                 |
| SAGE RUSpellRU       | K Nearest Neighbors (KNN)                  | 0.41            | 0.45          | 0.39      | 0.54   | 0.24 | 0.3              | 672                 | 672                 |
| SAGE RUSpellRU       | Sampling                                   | 0.38            | 0.39          | 0.37      | 0.41   | 0.29 | 0.36             | 672                 | 672                 |
| SAGE RUSpellRU       | Isolation Forest                           | 0.38            | 0.38          | 0.37      | 0.4    | 0.32 | 0.36             | 672                 | 672                 |
| SAGE RUSpellRU       | Cluster-based Local Outlier Factor (CBLOF) | 0.36            | 0.38          | 0.35      | 0.42   | 0.25 | 0.31             | 672                 | 672                 |
| SAGE RUSpellRU       | Copula-base Outlier Detection (COPOD)      | 0.35            | 0.36          | 0.35      | 0.37   | 0.29 | 0.34             | 672                 | 672                 |
| SAGE RUSpellRU       | Histogram-based Outlier Detection (HBOS)   | 0.35            | 0.36          | 0.35      | 0.38   | 0.27 | 0.32             | 672                 | 672                 |
| SAGE RUSpellRU       | Principal Component Analysis (PCA)         | 0.34            | 0.35          | 0.34      | 0.36   | 0.27 | 0.32             | 672                 | 672                 |
| SAGE RUSpellRU       | One-class SVM (OCSVM)                      | 0.34            | 0.34          | 0.34      | 0.34   | 0.28 | 0.34             | 672                 | 672                 |
| SAGE RUSpellRU       | SUOD                                       | 0.34            | 0.35          | 0.33      | 0.37   | 0.24 | 0.3              | 672                 | 672                 |
| SAGE RUSpellRU       | ECDF-baseD Outlier Detection (ECOD)        | 0.32            | 0.32          | 0.32      | 0.31   | 0.28 | 0.33             | 672                 | 672                 |
| SAGE RUSpellRU       | LUNAR                                      | 0.01            | 0.01          | 0.09      | 0.0    | 0.24 | 0.3              | 672                 | 672                 |
| SAGE RUSpellRU       | QMCD                                       | 0.0             | 0.0           | 0.0       | 0.0    | 0.76 | 0.7              | 672                 | 672                 |
| ----                 | -----                                      | -----           | ----          | ----      | ----   | ---- | ----             | ----                | ----                |
| multiged-2023 (en)   | Deep Isolation Forest (DIF)                | 0.58            | 0.53          | 0.62      | 0.46   | 0.62 | 0.58             | 2051                | 2051                |
| multiged-2023 (en)   | ECDF-baseD Outlier Detection (ECOD)        | 0.57            | 0.47          | 0.67      | 0.36   | 0.64 | 0.6              | 2051                | 2051                |
| multiged-2023 (en)   | SUOD                                       | 0.57            | 0.47          | 0.66      | 0.36   | 0.64 | 0.59             | 2051                | 2051                |
| multiged-2023 (en)   | Copula-base Outlier Detection (COPOD)      | 0.57            | 0.46          | 0.67      | 0.35   | 0.64 | 0.6              | 2051                | 2051                |
| multiged-2023 (en)   | Cluster-based Local Outlier Factor (CBLOF) | 0.56            | 0.46          | 0.66      | 0.35   | 0.65 | 0.6              | 2051                | 2051                |
| multiged-2023 (en)   | KPCA                                       | 0.55            | 0.66          | 0.5       | 0.98   | 0.58 | 0.56             | 2051                | 2051                |
| multiged-2023 (en)   | Minimum Covariance Determinant (MCD)       | 0.55            | 0.59          | 0.52      | 0.69   | 0.55 | 0.53             | 2051                | 2051                |
| multiged-2023 (en)   | Kernel Density Functions (KDE)             | 0.55            | 0.66          | 0.49      | 0.98   | 0.58 | 0.55             | 2051                | 2051                |
| multiged-2023 (en)   | Histogram-based Outlier Detection (HBOS)   | 0.55            | 0.43          | 0.66      | 0.32   | 0.63 | 0.59             | 2051                | 2051                |
| multiged-2023 (en)   | Sampling                                   | 0.55            | 0.42          | 0.69      | 0.3    | 0.63 | 0.58             | 2051                | 2051                |
| multiged-2023 (en)   | Principal Component Analysis (PCA)         | 0.55            | 0.43          | 0.66      | 0.32   | 0.63 | 0.59             | 2051                | 2051                |
| multiged-2023 (en)   | One-class SVM (OCSVM)                      | 0.55            | 0.46          | 0.62      | 0.37   | 0.6  | 0.57             | 2051                | 2051                |
| multiged-2023 (en)   | Isolation Forest                           | 0.54            | 0.43          | 0.66      | 0.32   | 0.62 | 0.58             | 2051                | 2051                |
| multiged-2023 (en)   | Probabilistic Mixture Modeling (GMM)       | 0.54            | 0.56          | 0.54      | 0.58   | 0.56 | 0.54             | 2051                | 2051                |
| multiged-2023 (en)   | K Nearest Neighbors (KNN)                  | 0.53            | 0.44          | 0.62      | 0.34   | 0.61 | 0.58             | 2051                | 2051                |
| multiged-2023 (en)   | Median KNN                                 | 0.52            | 0.44          | 0.6       | 0.34   | 0.6  | 0.57             | 2051                | 2051                |
| multiged-2023 (en)   | Average KNN                                | 0.52            | 0.44          | 0.6       | 0.35   | 0.59 | 0.56             | 2051                | 2051                |
| multiged-2023 (en)   | Angle-based Outlier Detector (ABOD)        | 0.5             | 0.5           | 0.51      | 0.49   | 0.5  | 0.51             | 2051                | 2051                |
| multiged-2023 (en)   | LUNAR                                      | 0.26            | 0.13          | 0.75      | 0.07   | 0.58 | 0.56             | 2051                | 2051                |
| multiged-2023 (en)   | QMCD                                       | 0.08            | 0.03          | 0.95      | 0.02   | 0.43 | 0.45             | 2051                | 2051                |
| ----                 | -----                                      | -----           | ----          | ----      | ----   | ---- | ----             | ----                | ----                |
| JFLEG (en)           | KPCA                                       | 0.56            | 0.67          | 0.5       | 1.0    | 0.42 | 0.45             | 1429                | 1429                |
| JFLEG (en)           | Kernel Density Functions (KDE)             | 0.56            | 0.67          | 0.5       | 1.0    | 0.43 | 0.45             | 1429                | 1429                |
| JFLEG (en)           | Angle-based Outlier Detector (ABOD)        | 0.49            | 0.52          | 0.47      | 0.57   | 0.45 | 0.46             | 1429                | 1429                |
| JFLEG (en)           | Minimum Covariance Determinant (MCD)       | 0.49            | 0.54          | 0.46      | 0.64   | 0.41 | 0.42             | 1429                | 1429                |
| JFLEG (en)           | Deep Isolation Forest (DIF)                | 0.46            | 0.45          | 0.46      | 0.43   | 0.45 | 0.47             | 1429                | 1429                |
| JFLEG (en)           | Probabilistic Mixture Modeling (GMM)       | 0.45            | 0.46          | 0.44      | 0.48   | 0.41 | 0.44             | 1429                | 1429                |
| JFLEG (en)           | One-class SVM (OCSVM)                      | 0.36            | 0.27          | 0.48      | 0.18   | 0.5  | 0.5              | 1429                | 1429                |
| JFLEG (en)           | Average KNN                                | 0.36            | 0.29          | 0.43      | 0.23   | 0.43 | 0.44             | 1429                | 1429                |
| JFLEG (en)           | Median KNN                                 | 0.36            | 0.29          | 0.43      | 0.21   | 0.43 | 0.44             | 1429                | 1429                |
| JFLEG (en)           | K Nearest Neighbors (KNN)                  | 0.34            | 0.26          | 0.42      | 0.19   | 0.43 | 0.44             | 1429                | 1429                |
| JFLEG (en)           | Cluster-based Local Outlier Factor (CBLOF) | 0.31            | 0.23          | 0.41      | 0.16   | 0.43 | 0.45             | 1429                | 1429                |
| JFLEG (en)           | SUOD                                       | 0.31            | 0.22          | 0.43      | 0.15   | 0.45 | 0.46             | 1429                | 1429                |
| JFLEG (en)           | ECDF-baseD Outlier Detection (ECOD)        | 0.3             | 0.21          | 0.44      | 0.14   | 0.47 | 0.49             | 1429                | 1429                |
| JFLEG (en)           | Copula-base Outlier Detection (COPOD)      | 0.3             | 0.21          | 0.43      | 0.14   | 0.44 | 0.46             | 1429                | 1429                |
| JFLEG (en)           | Sampling                                   | 0.28            | 0.19          | 0.42      | 0.12   | 0.45 | 0.46             | 1429                | 1429                |
| JFLEG (en)           | Histogram-based Outlier Detection (HBOS)   | 0.28            | 0.18          | 0.43      | 0.11   | 0.46 | 0.48             | 1429                | 1429                |
| JFLEG (en)           | Isolation Forest                           | 0.27            | 0.18          | 0.43      | 0.11   | 0.46 | 0.47             | 1429                | 1429                |
| JFLEG (en)           | Principal Component Analysis (PCA)         | 0.27            | 0.18          | 0.43      | 0.11   | 0.47 | 0.48             | 1429                | 1429                |
| JFLEG (en)           | LUNAR                                      | 0.06            | 0.03          | 0.3       | 0.01   | 0.43 | 0.44             | 1429                | 1429                |
| JFLEG (en)           | QMCD                                       | 0.0             | 0.0           | 0.0       | 0.0    | 0.57 | 0.55             | 1429                | 1429                |
| ----                 | -----                                      | -----           | ----          | ----      | ----   | ---- | ----             | ----                | ----                |
| CoLa                 | Minimum Covariance Determinant (MCD)       | 0.56            | 0.66          | 0.51      | 0.95   | 0.51 | 0.52             | 565                 | 565                 |
| CoLa                 | Probabilistic Mixture Modeling (GMM)       | 0.56            | 0.65          | 0.51      | 0.89   | 0.5  | 0.52             | 565                 | 565                 |
| CoLa                 | KPCA                                       | 0.56            | 0.67          | 0.5       | 1.0    | 0.5  | 0.52             | 565                 | 565                 |
| CoLa                 | Kernel Density Functions (KDE)             | 0.56            | 0.67          | 0.5       | 1.0    | 0.5  | 0.51             | 565                 | 565                 |
| CoLa                 | Median KNN                                 | 0.55            | 0.65          | 0.51      | 0.89   | 0.5  | 0.51             | 565                 | 565                 |
| CoLa                 | Average KNN                                | 0.55            | 0.64          | 0.51      | 0.89   | 0.5  | 0.52             | 565                 | 565                 |
| CoLa                 | K Nearest Neighbors (KNN)                  | 0.55            | 0.63          | 0.5       | 0.86   | 0.5  | 0.52             | 565                 | 565                 |
| CoLa                 | Sampling                                   | 0.55            | 0.61          | 0.51      | 0.78   | 0.5  | 0.49             | 565                 | 565                 |
| CoLa                 | Cluster-based Local Outlier Factor (CBLOF) | 0.54            | 0.59          | 0.51      | 0.71   | 0.5  | 0.51             | 565                 | 565                 |
| CoLa                 | SUOD                                       | 0.53            | 0.57          | 0.51      | 0.63   | 0.51 | 0.52             | 565                 | 565                 |
| CoLa                 | Copula-base Outlier Detection (COPOD)      | 0.53            | 0.57          | 0.51      | 0.64   | 0.51 | 0.53             | 565                 | 565                 |
| CoLa                 | Histogram-based Outlier Detection (HBOS)   | 0.53            | 0.56          | 0.52      | 0.61   | 0.51 | 0.52             | 565                 | 565                 |
| CoLa                 | Angle-based Outlier Detector (ABOD)        | 0.53            | 0.6           | 0.49      | 0.79   | 0.47 | 0.49             | 565                 | 565                 |
| CoLa                 | Principal Component Analysis (PCA)         | 0.53            | 0.55          | 0.51      | 0.6    | 0.5  | 0.51             | 565                 | 565                 |
| CoLa                 | ECDF-baseD Outlier Detection (ECOD)        | 0.52            | 0.54          | 0.51      | 0.56   | 0.51 | 0.52             | 565                 | 565                 |
| CoLa                 | Isolation Forest                           | 0.52            | 0.55          | 0.5       | 0.62   | 0.5  | 0.51             | 565                 | 565                 |
| CoLa                 | Deep Isolation Forest (DIF)                | 0.51            | 0.51          | 0.51      | 0.52   | 0.51 | 0.52             | 565                 | 565                 |
| CoLa                 | One-class SVM (OCSVM)                      | 0.51            | 0.51          | 0.51      | 0.51   | 0.5  | 0.5              | 565                 | 565                 |
| CoLa                 | LUNAR                                      | 0.36            | 0.28          | 0.46      | 0.2    | 0.5  | 0.52             | 565                 | 565                 |
| CoLa                 | QMCD                                       | 0.0             | 0.0           | 0.0       | 0.0    | 0.5  | 0.48             | 565                 | 565                 |

