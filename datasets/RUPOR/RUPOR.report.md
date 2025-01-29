Dataset build timestamp: 2025-01-29 18:08:46.420355

## TEST SPLIT

Number of samples:

| Domain             | corrupted+fixed | corrupted only | fixed only | TOTAL |
|--------------------|-----------------|----------------|------------|-------|
| prose              | 9042            | 466            | 5655       | 15163 |
| poetry             | 4825            | 2742           | 3870       | 11437 |
| artificial samples | 70              | 3              | 0          | 73    |
| TOTAL              |                 |                |            | 26673 |



### Statistics by domains

#### Domain: prose


Most frequent raw edits:
| Edit                      | Count | Share |
|---------------------------|-------|-------|
| ins(,)                    | 896   | 0.08  |
| del(,)                    | 482   | 0.04  |
| ins(-)                    | 277   | 0.03  |
| del(-)                    | 232   | 0.02  |
| repl(что❙бы, чтобы)       | 69    | 0.01  |
| repl(по❙больше, побольше) | 64    | 0.01  |
| repl(по❙шире, пошире)     | 56    | 0.01  |
| repl(по❙крепче, покрепче) | 54    | 0.0   |
| repl(по❙ближе, поближе)   | 40    | 0.0   |
| repl(по❙дальше, подальше) | 40    | 0.0   |
| del(в)                    | 38    | 0.0   |
| ins(в)                    | 36    | 0.0   |
| repl(по❙проще, попроще)   | 35    | 0.0   |
| repl(по❙глубже, поглубже) | 34    | 0.0   |
| repl(по❙скорей, поскорей) | 34    | 0.0   |
| repl(по-больше, побольше) | 33    | 0.0   |
| repl(ни❙будь, -❙нибудь)   | 32    | 0.0   |
| repl(по❙строже, построже) | 30    | 0.0   |
| repl(по❙лучше, получше)   | 28    | 0.0   |
| repl(по-дальше, подальше) | 27    | 0.0   |


Edit category statistics:
| Category     | Count | Share |
|--------------|-------|-------|
| other        | 7608  | 0.69  |
| tokenization | 1845  | 0.17  |
| punctuation  | 1378  | 0.12  |
| spelling     | 225   | 0.02  |



Statistics on the number of edits required to obtain a corrected version of the text:
| Number of edits | Number of samples | Share of samples |
|-----------------|-------------------|------------------|
| 1               | 7671              | 0.848            |
| 2               | 957               | 0.106            |
| 3               | 238               | 0.026            |
| 4               | 101               | 0.011            |
| 5               | 25                | 0.003            |
| 0               | 18                | 0.002            |
| >5              | 32                | 0.004            |



Number of sentences in corrupted_text:

| \# of sentences | \# of samples |
|-----------------|---------------|
| 1               | 8770          |
| 2               | 562           |
| 3               | 132           |
| 4               | 32            |
| 5               | 7             |
| 7               | 4             |
| 6               | 1             |

#### Domain: poetry


Most frequent raw edits:
| Edit                     | Count | Share |
|--------------------------|-------|-------|
| ins(,)                   | 3738  | 0.24  |
| del(,)                   | 2423  | 0.15  |
| ins(.)                   | 797   | 0.05  |
| ins(-)                   | 313   | 0.02  |
| del(-)                   | 235   | 0.01  |
| repl(., ,)               | 116   | 0.01  |
| ins(")                   | 93    | 0.01  |
| repl(лиш, лишь)          | 66    | 0.0   |
| del(.)                   | 60    | 0.0   |
| del(в)                   | 46    | 0.0   |
| ins(:)                   | 39    | 0.0   |
| repl(,, -)               | 36    | 0.0   |
| repl(хочеться, хочется)  | 33    | 0.0   |
| ins(?)                   | 31    | 0.0   |
| repl(Что❙бы, Чтобы)      | 30    | 0.0   |
| repl(на, не)             | 28    | 0.0   |
| repl(не, ни)             | 25    | 0.0   |
| repl(Сдесь, Здесь)       | 25    | 0.0   |
| del(с)                   | 23    | 0.0   |
| repl(обьятьях, объятьях) | 23    | 0.0   |


Edit category statistics:
| Category     | Count | Share |
|--------------|-------|-------|
| other        | 7985  | 0.51  |
| punctuation  | 6161  | 0.39  |
| tokenization | 1315  | 0.08  |
| spelling     | 344   | 0.02  |



Statistics on the number of edits required to obtain a corrected version of the text:
| Number of edits | Number of samples | Share of samples |
|-----------------|-------------------|------------------|
| 1               | 2322              | 0.481            |
| 2               | 867               | 0.18             |
| 3               | 510               | 0.106            |
| 4               | 310               | 0.064            |
| 5               | 168               | 0.035            |
| 0               | 4                 | 0.001            |
| >5              | 644               | 0.133            |



Number of lines in the input poems:

| \# of lines | \# of samples |
|-------------|---------------|
| 4           | 6146          |
| 8           | 382           |
| 3           | 204           |
| 6           | 125           |
| 16          | 107           |
| 5           | 88            |
| 20          | 84            |
| 12          | 79            |
| 24          | 65            |
| 14          | 45            |
| 28          | 39            |
| 2           | 32            |
| 32          | 30            |
| 7           | 28            |
| 10          | 23            |
| 36          | 19            |
| 18          | 19            |
| 22          | 11            |
| 9           | 8             |
| 30          | 8             |
| 34          | 8             |
| 1           | 6             |
| 26          | 5             |
| 44          | 2             |
| 11          | 2             |
| 38          | 1             |
| 52          | 1             |

#### Domain: artificial samples


Most frequent raw edits:
| Edit                                                       | Count | Share |
|------------------------------------------------------------|-------|-------|
| del(,)                                                     | 5     | 0.06  |
| repl(Чей, Чья)                                             | 2     | 0.02  |
| ins(,)                                                     | 2     | 0.02  |
| repl(жосткий, жёсткий)                                     | 2     | 0.02  |
| repl(тренеровка, тренировка)                               | 1     | 0.01  |
| repl(телипатия, телепатия)                                 | 1     | 0.01  |
| repl(жосткие, жёсткие)                                     | 1     | 0.01  |
| repl(откупились, окупились)                                | 1     | 0.01  |
| repl(Тяжолый❙жорнов, Тяжёлый❙жёрнов)                       | 1     | 0.01  |
| repl(праживает, проживает)                                 | 1     | 0.01  |
| repl(акиана, океана)                                       | 1     | 0.01  |
| repl(быль, был)                                            | 1     | 0.01  |
| repl(Жосткое, Жёсткое)                                     | 1     | 0.01  |
| repl(малако❙будите❙здаровы❙!, ,❙молоко❙,❙будете❙здоровы❙.) | 1     | 0.01  |
| repl(спецыалист❙па❙техналогиям, специалист❙по❙технологиям) | 1     | 0.01  |
| repl(бечовки, бечёвки)                                     | 1     | 0.01  |
| repl(жи❙ловак, же❙ловок❙,)                                 | 1     | 0.01  |
| repl(ваде, воде)                                           | 1     | 0.01  |
| repl(пойти, пойдешь)                                       | 1     | 0.01  |
| repl(ашипки, ошибки)                                       | 1     | 0.01  |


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

