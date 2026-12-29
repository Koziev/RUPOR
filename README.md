# Detecting Spelling and Grammatical Anomalies in Russian Poetry and Prose Texts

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
Its size (more than 13000 poems, 20,000 prose passages) and diversity make it well-suited for evaluating grammatical error detection models and spell checkers under domain shift conditions.

Dataset file: [rupor.json](./rupor.json)

Fields:

`corrupted_text` - a text with misspellings or grammatical defects. Can be `null` when sample contains only correct text.

`fixed_text` - either a fixed version of `corrupted_text` or correct text. Can be `null` if correction is not feasable or not provided.

`domain` - a text domain; possible options are `poetry`, `prose`, `nonsense`, `chatbot`, `LLM`, `artificial samples`, `dialogues`.


Dataset statistics: [RUPOR.report.md](./RUPOR.report.md)


## Citation

```
@misc{koziev2025detectingspellinggrammaticalanomalies,
      title={Detecting Spelling and Grammatical Anomalies in Russian Poetry Texts},
      author={Ilya Koziev},
      year={2025},
      eprint={2505.04507},
      archivePrefix={arXiv},
      primaryClass={cs.CL},
      url={https://arxiv.org/abs/2505.04507},
}
```

