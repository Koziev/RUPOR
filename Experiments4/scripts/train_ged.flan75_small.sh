WANDB_PROJECT='GED_Experiment4' \
HF_HOME=/home/jovyan/shares/SR006.nfs2/hf_cache \
python -m torch.distributed.run --nproc_per_node=8 ../train_fredt5_ged.py ../train_configs/flant5_small.yaml
