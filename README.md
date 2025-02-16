# RUPOR - Russian Poetry Orphographic Reference

This repo contains a supplementary materials for our paper "Detecting Spelling and Grammatical Anomalies in Russian Poetry Texts".


## The RUPOR dataset

Lorem ipsum...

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
