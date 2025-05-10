# Detecting Spelling and Grammatical Anomalies in Russian Poetry Texts

The quality of natural language texts in fine-tuning datasets plays a critical role in the performance
of generative models, particularly in computational creativity tasks such as poem or song lyric generation.
Fluency defects in generated poems significantly reduce their value. However, training texts are often
sourced from internet-based platforms without stringent quality control, posing a challenge for data engineers
to manage defect levels effectively.

To address this issue, we propose the use of automated linguistic anomaly detection to identify and filter out
low-quality texts from training datasets for creative models. In repo we publish the `RUPOR` dataset,
a collection of Russian-language human-labeled poems designed for cross-sentence grammatical error detection,
and provide the full evaluation code. We also publish code to analyze the datasets, evaluate different unsupervised approaches
and fine-tune the Grammatical Errors Detector models.


## The RUPOR dataset

`RUPOR` is a novel, human-labeled dataset for grammatical error detection, correction, and spellchecking in Russian poetry and prose.
To the best of our knowledge, this is the first dataset specifically designed for the Russian poetry domain.
Its size (more than 12000 poems) and diversity make it well-suited for evaluating grammatical error detection models and spell checkers under domain shift conditions.

Dataset file: [test.json](./datasets/RUPOR/test.json)

Fields:

`corrupted_text` - a text with misspellings or grammatical defects. Can be `null` when sample contains only correct text.

`fixed_text` - either a fixed version of `corrupted_text` or correct text. Can be `null` if correction is not feasable.

`domain` - a text domain; possible options are `poetry`, `prose`, `nonsense`, `chatbot`.


Report: [RUPOR.report.md](./datasets/RUPOR/RUPOR.report.md)


## The synthetic_GED dataset

`Synthetic_GED` is an additional dataset with rule-based distortions, designed to simulate various types of linguistic defects in natural Russian-language texts.

Dataset file: [https://huggingface.co/datasets/inkoziev/Synthetic_GED](https://huggingface.co/datasets/inkoziev/Synthetic_GED).

Report:
[train split](./datasets/sft_dataset.train.info.md)

[test split](./datasets/sft_dataset.test.info.md)


## Grammatical and Spelling Anomaly Detector Model

The model based on `FRED-T5-1.7B`, fine-tuned on the `Synthetic_GED` dataset and showing the best evaluation results on the `RUPOR` dataset,
is available at [https://huggingface.co/inkoziev/Proofreader](https://huggingface.co/inkoziev/Proofreader).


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

*Citation details will be added soon.*
