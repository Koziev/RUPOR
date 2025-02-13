Dataset build timestamp: 2025-02-11 14:10:46.569216

## TEST SPLIT

Number of samples:

| Domain             | corrupted+fixed | corrupted only | fixed only | TOTAL |
|--------------------|-----------------|----------------|------------|-------|
| nonsense           | 0               | 27309          | 0          | 27309 |
| prose              | 9133            | 474            | 5714       | 15321 |
| poetry             | 5133            | 3069           | 3971       | 12173 |
| chatbot            | 0               | 2107           | 0          | 2107  |
| artificial samples | 70              | 3              | 0          | 73    |
| TOTAL              |                 |                |            | 56983 |



### Statistics by domains

#### Domain: prose


Most frequent raw edits:
| Edit                      | Count | Share |
|---------------------------|-------|-------|
| ins(,)                    | 942   | 0.08  |
| del(,)                    | 488   | 0.04  |
| ins(-)                    | 281   | 0.03  |
| del(-)                    | 232   | 0.02  |
| repl(что❙бы, чтобы)       | 70    | 0.01  |
| repl(по❙больше, побольше) | 64    | 0.01  |
| repl(по❙шире, пошире)     | 56    | 0.0   |
| repl(по❙крепче, покрепче) | 54    | 0.0   |
| repl(по❙дальше, подальше) | 40    | 0.0   |
| repl(по❙ближе, поближе)   | 40    | 0.0   |
| del(в)                    | 39    | 0.0   |
| ins(в)                    | 38    | 0.0   |
| repl(по❙проще, попроще)   | 35    | 0.0   |
| repl(по❙скорей, поскорей) | 34    | 0.0   |
| repl(по❙глубже, поглубже) | 34    | 0.0   |
| repl(по-больше, побольше) | 33    | 0.0   |
| repl(ни❙будь, -❙нибудь)   | 32    | 0.0   |
| repl(по❙строже, построже) | 30    | 0.0   |
| repl(по❙лучше, получше)   | 28    | 0.0   |
| repl(что❙бы, ,❙чтобы)     | 27    | 0.0   |


Edit category statistics:
| Category     | Count | Share |
|--------------|-------|-------|
| other        | 7709  | 0.69  |
| tokenization | 1852  | 0.17  |
| punctuation  | 1430  | 0.13  |
| spelling     | 229   | 0.02  |



Statistics on the number of edits required to obtain a corrected version of the text:
| Number of edits | Number of samples | Share of samples |
|-----------------|-------------------|------------------|
| 1               | 7731              | 0.846            |
| 2               | 969               | 0.106            |
| 3               | 247               | 0.027            |
| 4               | 106               | 0.012            |
| 5               | 26                | 0.003            |
| 0               | 18                | 0.002            |
| >5              | 36                | 0.004            |



Number of sentences in corrupted_text:

| \# of sentences | \# of samples | Share |
|-----------------|---------------|-------|
| 1               | 8816          | 0.918 |
| 2               | 584           | 0.061 |
| 3               | 146           | 0.015 |
| 4               | 37            | 0.004 |
| 5               | 14            | 0.001 |
| 6               | 5             | 0.001 |
| 7               | 5             | 0.001 |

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

#### Domain: poetry


Most frequent raw edits:
| Edit                     | Count | Share |
|--------------------------|-------|-------|
| ins(,)                   | 3834  | 0.23  |
| del(,)                   | 2465  | 0.15  |
| ins(.)                   | 818   | 0.05  |
| ins(-)                   | 315   | 0.02  |
| del(-)                   | 237   | 0.01  |
| repl(., ,)               | 121   | 0.01  |
| ins(")                   | 95    | 0.01  |
| repl(лиш, лишь)          | 66    | 0.0   |
| del(.)                   | 61    | 0.0   |
| del(в)                   | 49    | 0.0   |
| ins(:)                   | 39    | 0.0   |
| repl(,, -)               | 38    | 0.0   |
| repl(хочеться, хочется)  | 33    | 0.0   |
| repl(Что❙бы, Чтобы)      | 31    | 0.0   |
| ins(?)                   | 31    | 0.0   |
| repl(на, не)             | 29    | 0.0   |
| repl(не, ни)             | 28    | 0.0   |
| repl(Сдесь, Здесь)       | 25    | 0.0   |
| del(с)                   | 25    | 0.0   |
| repl(обьятьях, объятьях) | 23    | 0.0   |


Edit category statistics:
| Category     | Count | Share |
|--------------|-------|-------|
| other        | 8301  | 0.51  |
| punctuation  | 6299  | 0.39  |
| tokenization | 1354  | 0.08  |
| spelling     | 368   | 0.02  |



Statistics on the number of edits required to obtain a corrected version of the text:
| Number of edits | Number of samples | Share of samples |
|-----------------|-------------------|------------------|
| 1               | 2506              | 0.488            |
| 2               | 939               | 0.183            |
| 3               | 541               | 0.105            |
| 4               | 325               | 0.063            |
| 5               | 171               | 0.033            |
| 0               | 4                 | 0.001            |
| >5              | 647               | 0.126            |



Number of lines in the input poems:

| \# of lines | \# of samples | Share |
|-------------|---------------|-------|
| 4           | 6766          | 0.825 |
| 8           | 383           | 0.047 |
| 3           | 213           | 0.026 |
| 6           | 128           | 0.016 |
| 16          | 107           | 0.013 |
| 5           | 88            | 0.011 |
| 20          | 84            | 0.01  |
| 12          | 80            | 0.01  |
| 24          | 65            | 0.008 |
| 14          | 45            | 0.005 |
| 28          | 39            | 0.005 |
| 2           | 33            | 0.004 |
| 32          | 30            | 0.004 |
| 7           | 28            | 0.003 |
| 10          | 23            | 0.003 |
| 18          | 19            | 0.002 |
| 36          | 19            | 0.002 |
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

#### Domain: artificial samples


Most frequent raw edits:
| Edit                                                       | Count | Share |
|------------------------------------------------------------|-------|-------|
| del(,)                                                     | 5     | 0.06  |
| repl(Чей, Чья)                                             | 2     | 0.02  |
| repl(жосткий, жёсткий)                                     | 2     | 0.02  |
| ins(,)                                                     | 2     | 0.02  |
| repl(печатится, печатиться)                                | 1     | 0.01  |
| repl(жолуди, жёлуди)                                       | 1     | 0.01  |
| repl(кристовые❙паходы, крестовые❙походы)                   | 1     | 0.01  |
| repl(плач, плачь)                                          | 1     | 0.01  |
| repl(вечорке, вечёрке)                                     | 1     | 0.01  |
| repl(жолчь, жёлчь)                                         | 1     | 0.01  |
| repl(спецыалист❙па❙техналогиям, специалист❙по❙технологиям) | 1     | 0.01  |
| repl(Жосткие, Жёсткие)                                     | 1     | 0.01  |
| repl(лож, ложь)                                            | 1     | 0.01  |
| repl(по❙этому, поэтому)                                    | 1     | 0.01  |
| repl(чтобы, что❙бы)                                        | 1     | 0.01  |
| repl(манахи❙пагрязли, монахи❙погрязли)                     | 1     | 0.01  |
| repl(розврате, разврате)                                   | 1     | 0.01  |
| repl(Сколька❙тибе, Сколько❙тебе)                           | 1     | 0.01  |
| repl(в❙разрез, вразрез)                                    | 1     | 0.01  |
| repl(ашипку, ошибку)                                       | 1     | 0.01  |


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

