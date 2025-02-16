# RUPOR - Russian Poetry Orphographic Reference

This repo contains a supplementary materials for our paper "Detecting Spelling and Grammatical Anomalies in Russian Poetry Texts".


## The RUPOR dataset

This repository contains a dataset composed of poetic fragments (stanzas) and short texts, each annotated with binary labels indicating the presence or absence of grammatical, spelling, and punctuation errors. The dataset is designed to facilitate the development and evaluation of models for error detection in text. Each sample is classified into one of two categories:

* "Errors Present": The text contains one or more grammatical, spelling, or punctuation errors.
* "No Errors": The text is free of grammatical, spelling, and punctuation errors.

This dataset is for training and testing Natural Language Processing (NLP) models aimed at identifying and correcting textual errors in poetic and general short-form Russian-language text.

Dataset file: [test.json](./datasets/RUPOR/test.json)
Report: [RUPOR.report.md](./datasets/RUPOR/RUPOR.report.md)

## The synthetic_GED dataset

Lorem ipsum...


## Zero-shot evaluation of instructive LLMs and spellcheckers

Code: [evaluate_spellcheckers.py](evaluate_spellcheckers.py).  

Evaluation results: [results/Spellcheckers](./results/Spellcheckers)



## LLM-based classifier fine-tuning

Please substitute the actual number of GPUs in each shell script in this context:

```
python -m torch.distributed.run --nproc_per_node=7 
```

Also change `wandb` logging setting in all shell scripts.


### Evaluation results

The full evaluation results including F<sub>0.5</sub> and confidential intervals can be found in [results/train_GED](./results/train_GED).

Lorem ipsum...


## Citation
