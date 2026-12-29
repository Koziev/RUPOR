Dataset build timestamp: 2026-12-29 06:53:55.604438

## TEST SPLIT

Number of samples:

| Domain             | corrupted+fixed | corrupted only | fixed only | TOTAL |
|--------------------|-----------------|----------------|------------|-------|
| nonsense           | 0               | 27309          | 0          | 27309 |
| prose              | 11518           | 745            | 7869       | 20132 |
| poetry             | 5501            | 3187           | 4389       | 13077 |
| chatbot            | 0               | 2107           | 0          | 2107  |
| LLM                | 0               | 929            | 0          | 929   |
| artificial samples | 130             | 54             | 0          | 184   |
| dialogues          | 43              | 0              | 78         | 121   |
| TOTAL              |                 |                |            | 63859 |



### Statistics by domains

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

#### Domain: prose


Most frequent raw edits:

| Edit                      | Count | Share |
|---------------------------|-------|-------|
| ins(,)                    | 1400  | 0.1   |
| del(,)                    | 560   | 0.04  |
| ins(-)                    | 329   | 0.02  |
| del(-)                    | 236   | 0.02  |
| ins(в)                    | 87    | 0.01  |
| repl(что❙бы, чтобы)       | 75    | 0.01  |
| repl(по❙больше, побольше) | 65    | 0.0   |
| repl(по❙шире, пошире)     | 56    | 0.0   |
| repl(по❙крепче, покрепче) | 54    | 0.0   |
| del(в)                    | 53    | 0.0   |
| repl(по❙дальше, подальше) | 40    | 0.0   |
| repl(по❙ближе, поближе)   | 40    | 0.0   |
| repl(по❙проще, попроще)   | 35    | 0.0   |
| repl(по❙глубже, поглубже) | 34    | 0.0   |
| repl(ни❙будь, -❙нибудь)   | 34    | 0.0   |
| repl(по❙скорей, поскорей) | 34    | 0.0   |
| repl(по-больше, побольше) | 33    | 0.0   |
| repl(не, ни)              | 31    | 0.0   |
| repl(по❙строже, построже) | 30    | 0.0   |
| repl(что❙бы, ,❙чтобы)     | 30    | 0.0   |


Edit category statistics:

| Category     | Count | Share |
|--------------|-------|-------|
| other        | 10460 | 0.71  |
| punctuation  | 1960  | 0.13  |
| tokenization | 1923  | 0.13  |
| spelling     | 297   | 0.02  |



Statistics on the number of edits required to obtain a corrected version of the text:

| Number of edits | Number of samples | Share of samples |
|-----------------|-------------------|------------------|
| 1               | 9516              | 0.826            |
| 2               | 1339              | 0.116            |
| 3               | 374               | 0.032            |
| 4               | 157               | 0.014            |
| 5               | 49                | 0.004            |
| 0               | 18                | 0.002            |
| >5              | 65                | 0.006            |



Number of sentences in corrupted_text:

| \# of sentences | \# of samples | Share |
|-----------------|---------------|-------|
| 1               | 10380         | 0.846 |
| 2               | 1072          | 0.087 |
| 3               | 435           | 0.035 |
| 4               | 173           | 0.014 |
| 5               | 90            | 0.007 |
| 6               | 48            | 0.004 |
| 7               | 24            | 0.002 |
| 8               | 16            | 0.001 |
| 9               | 11            | 0.001 |
| 11              | 6             | 0.0   |
| 13              | 3             | 0.0   |
| 10              | 2             | 0.0   |
| 12              | 2             | 0.0   |
| 15              | 1             | 0.0   |

#### Domain: poetry


Most frequent raw edits:

| Edit                     | Count | Share |
|--------------------------|-------|-------|
| ins(,)                   | 4253  | 0.24  |
| del(,)                   | 2572  | 0.14  |
| ins(.)                   | 923   | 0.05  |
| ins(-)                   | 349   | 0.02  |
| del(-)                   | 255   | 0.01  |
| repl(., ,)               | 133   | 0.01  |
| ins(")                   | 98    | 0.01  |
| repl(лиш, лишь)          | 75    | 0.0   |
| del(.)                   | 75    | 0.0   |
| del(в)                   | 49    | 0.0   |
| repl(хочеться, хочется)  | 46    | 0.0   |
| ins(:)                   | 42    | 0.0   |
| repl(,, -)               | 38    | 0.0   |
| repl(Что❙бы, Чтобы)      | 34    | 0.0   |
| ins(?)                   | 34    | 0.0   |
| repl(не, ни)             | 30    | 0.0   |
| repl(на, не)             | 29    | 0.0   |
| repl(обьятьях, объятьях) | 27    | 0.0   |
| repl(сдесь, здесь)       | 25    | 0.0   |
| del(с)                   | 25    | 0.0   |


Edit category statistics:

| Category     | Count | Share |
|--------------|-------|-------|
| other        | 9178  | 0.52  |
| punctuation  | 6825  | 0.38  |
| tokenization | 1397  | 0.08  |
| spelling     | 420   | 0.02  |



Statistics on the number of edits required to obtain a corrected version of the text:

| Number of edits | Number of samples | Share of samples |
|-----------------|-------------------|------------------|
| 1               | 2655              | 0.483            |
| 2               | 989               | 0.18             |
| 3               | 585               | 0.106            |
| 4               | 347               | 0.063            |
| 5               | 199               | 0.036            |
| 0               | 4                 | 0.001            |
| >5              | 722               | 0.131            |



Number of lines in the input poems:

| \# of lines | \# of samples | Share |
|-------------|---------------|-------|
| 4           | 7051          | 0.812 |
| 8           | 427           | 0.049 |
| 3           | 215           | 0.025 |
| 6           | 140           | 0.016 |
| 16          | 128           | 0.015 |
| 12          | 116           | 0.013 |
| 20          | 107           | 0.012 |
| 5           | 91            | 0.01  |
| 24          | 70            | 0.008 |
| 14          | 56            | 0.006 |
| 28          | 49            | 0.006 |
| 2           | 37            | 0.004 |
| 32          | 33            | 0.004 |
| 10          | 33            | 0.004 |
| 7           | 31            | 0.004 |
| 18          | 24            | 0.003 |
| 36          | 19            | 0.002 |
| 22          | 12            | 0.001 |
| 9           | 10            | 0.001 |
| 30          | 8             | 0.001 |
| 34          | 8             | 0.001 |
| 1           | 7             | 0.001 |
| 26          | 6             | 0.001 |
| 11          | 2             | 0.0   |
| 44          | 2             | 0.0   |
| 13          | 2             | 0.0   |
| 52          | 1             | 0.0   |
| 15          | 1             | 0.0   |
| 39          | 1             | 0.0   |
| 38          | 1             | 0.0   |

#### Domain: LLM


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

| Edit                                 | Count | Share |
|--------------------------------------|-------|-------|
| del(,)                               | 6     | 0.03  |
| repl(Ето, Это)                       | 4     | 0.02  |
| ins(,)                               | 3     | 0.02  |
| repl(споть, спать)                   | 3     | 0.02  |
| repl(Чей, Чья)                       | 3     | 0.02  |
| repl(тибя, тебя)                     | 2     | 0.01  |
| repl(фост, хвост)                    | 2     | 0.01  |
| repl(жосткий, жёсткий)               | 2     | 0.01  |
| repl(рублёв, рублёй)                 | 1     | 0.01  |
| repl(работа, работать)               | 1     | 0.01  |
| repl(пойти, пойдешь)                 | 1     | 0.01  |
| repl(Помпушька, Помпушка)            | 1     | 0.01  |
| repl(тренеровка, тренировка)         | 1     | 0.01  |
| repl(телипатия, телепатия)           | 1     | 0.01  |
| repl(шопот, шёпот)                   | 1     | 0.01  |
| repl(ашипки, ошибки)                 | 1     | 0.01  |
| repl(этам, этом)                     | 1     | 0.01  |
| repl(новую, новою)                   | 1     | 0.01  |
| repl(миня❙панимаешь, меня❙понимаешь) | 1     | 0.01  |
| repl(вечорке, вечёрке)               | 1     | 0.01  |


Edit category statistics:

| Category     | Count | Share |
|--------------|-------|-------|
| other        | 167   | 0.93  |
| punctuation  | 9     | 0.05  |
| tokenization | 2     | 0.01  |
| spelling     | 1     | 0.01  |



Statistics on the number of edits required to obtain a corrected version of the text:

| Number of edits | Number of samples | Share of samples |
|-----------------|-------------------|------------------|
| 1               | 95                | 0.731            |
| 2               | 25                | 0.192            |
| 3               | 7                 | 0.054            |
| 4               | 2                 | 0.015            |
| 5               | 1                 | 0.008            |
| >5              | 0                 | 0.0              |

#### Domain: dialogues


Most frequent raw edits:

| Edit                                   | Count | Share |
|----------------------------------------|-------|-------|
| del(,)                                 | 5     | 0.1   |
| ins(,)                                 | 2     | 0.04  |
| repl(., ,)                             | 2     | 0.04  |
| ins(-)                                 | 2     | 0.04  |
| repl(остановке❙едите, остановки❙едете) | 1     | 0.02  |
| repl(Пуская, Пускай)                   | 1     | 0.02  |
| repl(От❙свистался, Отсвистался)        | 1     | 0.02  |
| repl(до❙-❙бычи, добычи)                | 1     | 0.02  |
| repl(лондон, Лондон)                   | 1     | 0.02  |
| repl(подводу, под❙воду)                | 1     | 0.02  |
| repl(нравится, хочется)                | 1     | 0.02  |
| repl(проблемы, проблема)               | 1     | 0.02  |
| repl(Думаю, Думают❙,)                  | 1     | 0.02  |
| repl(ево, его)                         | 1     | 0.02  |
| repl(чо, что❙,)                        | 1     | 0.02  |
| repl(.❙уй, хуй)                        | 1     | 0.02  |
| repl(класный, классный)                | 1     | 0.02  |
| repl(умдрилась, умудрилась)            | 1     | 0.02  |
| repl(ними, ими)                        | 1     | 0.02  |
| repl(,❙представится, представиться)    | 1     | 0.02  |


Edit category statistics:

| Category     | Count | Share |
|--------------|-------|-------|
| other        | 41    | 0.8   |
| punctuation  | 7     | 0.14  |
| tokenization | 2     | 0.04  |
| spelling     | 1     | 0.02  |



Statistics on the number of edits required to obtain a corrected version of the text:

| Number of edits | Number of samples | Share of samples |
|-----------------|-------------------|------------------|
| 1               | 35                | 0.814            |
| 2               | 8                 | 0.186            |
| >5              | 0                 | 0.0              |

