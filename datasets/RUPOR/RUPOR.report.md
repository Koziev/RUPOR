Dataset build timestamp: 2025-02-04 07:16:42.464143

## TEST SPLIT

Number of samples:

| Domain             | corrupted+fixed | corrupted only | fixed only | TOTAL |
|--------------------|-----------------|----------------|------------|-------|
| nonsense           | 0               | 27309          | 0          | 27309 |
| prose              | 9077            | 471            | 5687       | 15235 |
| poetry             | 4927            | 2878           | 3931       | 11736 |
| chatbot            | 0               | 2107           | 0          | 2107  |
| artificial samples | 70              | 3              | 0          | 73    |
| TOTAL              |                 |                |            | 56460 |



### Statistics by domains

#### Domain: prose


Most frequent raw edits:
| Edit                      | Count | Share |
|---------------------------|-------|-------|
| ins(,)                    | 909   | 0.08  |
| del(,)                    | 483   | 0.04  |
| ins(-)                    | 278   | 0.03  |
| del(-)                    | 232   | 0.02  |
| repl(что❙бы, чтобы)       | 69    | 0.01  |
| repl(по❙больше, побольше) | 64    | 0.01  |
| repl(по❙шире, пошире)     | 56    | 0.01  |
| repl(по❙крепче, покрепче) | 54    | 0.0   |
| repl(по❙дальше, подальше) | 40    | 0.0   |
| repl(по❙ближе, поближе)   | 40    | 0.0   |
| ins(в)                    | 38    | 0.0   |
| del(в)                    | 38    | 0.0   |
| repl(по❙проще, попроще)   | 35    | 0.0   |
| repl(по❙глубже, поглубже) | 34    | 0.0   |
| repl(по❙скорей, поскорей) | 34    | 0.0   |
| repl(по-больше, побольше) | 33    | 0.0   |
| repl(ни❙будь, -❙нибудь)   | 32    | 0.0   |
| repl(по❙строже, построже) | 30    | 0.0   |
| repl(по❙лучше, получше)   | 28    | 0.0   |
| repl(по-крепче, покрепче) | 27    | 0.0   |


Edit category statistics:
| Category     | Count | Share |
|--------------|-------|-------|
| other        | 7646  | 0.69  |
| tokenization | 1848  | 0.17  |
| punctuation  | 1392  | 0.13  |
| spelling     | 227   | 0.02  |



Statistics on the number of edits required to obtain a corrected version of the text:
| Number of edits | Number of samples | Share of samples |
|-----------------|-------------------|------------------|
| 1               | 7695              | 0.848            |
| 2               | 963               | 0.106            |
| 3               | 240               | 0.026            |
| 4               | 102               | 0.011            |
| 5               | 26                | 0.003            |
| 0               | 18                | 0.002            |
| >5              | 33                | 0.004            |



Number of sentences in corrupted_text:

| \# of sentences | \# of samples | Share |
|-----------------|---------------|-------|
| 1               | 8792          | 0.921 |
| 2               | 569           | 0.06  |
| 3               | 135           | 0.014 |
| 4               | 35            | 0.004 |
| 5               | 10            | 0.001 |
| 7               | 4             | 0.0   |
| 6               | 3             | 0.0   |

#### Domain: poetry


Most frequent raw edits:
| Edit                     | Count | Share |
|--------------------------|-------|-------|
| ins(,)                   | 3761  | 0.24  |
| del(,)                   | 2429  | 0.15  |
| ins(.)                   | 805   | 0.05  |
| ins(-)                   | 313   | 0.02  |
| del(-)                   | 235   | 0.01  |
| repl(., ,)               | 119   | 0.01  |
| ins(")                   | 93    | 0.01  |
| repl(лиш, лишь)          | 66    | 0.0   |
| del(.)                   | 60    | 0.0   |
| del(в)                   | 47    | 0.0   |
| ins(:)                   | 39    | 0.0   |
| repl(,, -)               | 36    | 0.0   |
| repl(хочеться, хочется)  | 33    | 0.0   |
| ins(?)                   | 31    | 0.0   |
| repl(Что❙бы, Чтобы)      | 30    | 0.0   |
| repl(на, не)             | 29    | 0.0   |
| repl(не, ни)             | 26    | 0.0   |
| del(с)                   | 25    | 0.0   |
| repl(Сдесь, Здесь)       | 25    | 0.0   |
| repl(обьятьях, объятьях) | 23    | 0.0   |


Edit category statistics:
| Category     | Count | Share |
|--------------|-------|-------|
| other        | 8091  | 0.51  |
| punctuation  | 6190  | 0.39  |
| tokenization | 1330  | 0.08  |
| spelling     | 353   | 0.02  |



Statistics on the number of edits required to obtain a corrected version of the text:
| Number of edits | Number of samples | Share of samples |
|-----------------|-------------------|------------------|
| 1               | 2390              | 0.485            |
| 2               | 886               | 0.18             |
| 3               | 518               | 0.105            |
| 4               | 316               | 0.064            |
| 5               | 169               | 0.034            |
| 0               | 4                 | 0.001            |
| >5              | 644               | 0.131            |



Number of lines in the input poems:

| \# of lines | \# of samples | Share |
|-------------|---------------|-------|
| 4           | 6379          | 0.817 |
| 8           | 382           | 0.049 |
| 3           | 209           | 0.027 |
| 6           | 125           | 0.016 |
| 16          | 107           | 0.014 |
| 5           | 88            | 0.011 |
| 20          | 84            | 0.011 |
| 12          | 79            | 0.01  |
| 24          | 65            | 0.008 |
| 14          | 45            | 0.006 |
| 28          | 39            | 0.005 |
| 2           | 32            | 0.004 |
| 32          | 30            | 0.004 |
| 7           | 28            | 0.004 |
| 10          | 23            | 0.003 |
| 36          | 19            | 0.002 |
| 18          | 19            | 0.002 |
| 22          | 11            | 0.001 |
| 34          | 8             | 0.001 |
| 30          | 8             | 0.001 |
| 9           | 8             | 0.001 |
| 1           | 6             | 0.001 |
| 26          | 5             | 0.001 |
| 11          | 2             | 0.0   |
| 44          | 2             | 0.0   |
| 38          | 1             | 0.0   |
| 52          | 1             | 0.0   |

#### Domain: nonsense


Most frequent raw edits:
| Edit | Count | Share |
|------|-------|-------|


Edit category statistics:
| Category | Count | Share |
|----------|-------|-------|



Statistics on the number of edits required to obtain a corrected version of the text:
| Number of edits | Number of samples | Share of samples |
|-----------------|-------------------|------------------|
| >5              | 0                 | 0.0              |

#### Domain: chatbot


Most frequent raw edits:
| Edit | Count | Share |
|------|-------|-------|


Edit category statistics:
| Category | Count | Share |
|----------|-------|-------|



Statistics on the number of edits required to obtain a corrected version of the text:
| Number of edits | Number of samples | Share of samples |
|-----------------|-------------------|------------------|
| >5              | 0                 | 0.0              |

#### Domain: artificial samples


Most frequent raw edits:
| Edit                                   | Count | Share |
|----------------------------------------|-------|-------|
| del(,)                                 | 5     | 0.06  |
| ins(,)                                 | 2     | 0.02  |
| repl(Чей, Чья)                         | 2     | 0.02  |
| repl(жосткий, жёсткий)                 | 2     | 0.02  |
| repl(ни❙ашибается, не❙ошибается)       | 1     | 0.01  |
| repl(ничево, ничего)                   | 1     | 0.01  |
| repl(Ни❙гавари, Не❙говори)             | 1     | 0.01  |
| repl(любьви, любви)                    | 1     | 0.01  |
| repl(жолоб, жёлоб)                     | 1     | 0.01  |
| repl(Жосткий, Жёсткий)                 | 1     | 0.01  |
| repl(откупились, окупились)            | 1     | 0.01  |
| repl(Чёрный, Чёрная)                   | 1     | 0.01  |
| repl(перейти❙дорога, перешла❙дорогу)   | 1     | 0.01  |
| repl(тренеровка, тренировка)           | 1     | 0.01  |
| repl(телипатия, телепатия)             | 1     | 0.01  |
| repl(Тяжолый❙жорнов, Тяжёлый❙жёрнов)   | 1     | 0.01  |
| repl(ашипки, ошибки)                   | 1     | 0.01  |
| repl(этам, этом)                       | 1     | 0.01  |
| repl(манахи❙пагрязли, монахи❙погрязли) | 1     | 0.01  |
| repl(розврате, разврате)               | 1     | 0.01  |


Edit category statistics:
| Category     | Count | Share |
|--------------|-------|-------|
| other        | 80    | 0.89  |
| punctuation  | 7     | 0.08  |
| tokenization | 2     | 0.02  |
| spelling     | 1     | 0.01  |



Statistics on the number of edits required to obtain a corrected version of the text:
| Number of edits | Number of samples | Share of samples |
|-----------------|-------------------|------------------|
| 1               | 52                | 0.743            |
| 2               | 16                | 0.229            |
| 3               | 2                 | 0.029            |
| >5              | 0                 | 0.0              |

