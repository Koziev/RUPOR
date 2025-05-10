WANDB_PROJECT='GED_Experiment4' \
python -m torch.distributed.run --nproc_per_node=8 ../train_ged.py ../train_configs/qwen-3B.LoRa.yaml

