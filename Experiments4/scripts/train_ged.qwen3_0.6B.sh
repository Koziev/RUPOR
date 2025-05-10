WANDB_PROJECT='GED_Experiment4' \
python -m torch.distributed.run --nproc_per_node=8 ../train_ged.instruct_llm.py ../train_configs/Qwen3-0.6B.yaml


