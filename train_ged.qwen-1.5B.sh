#CUDA_VISIBLE_DEVICES=1,2,3,4,5,6,7 \

WANDB_PROJECT='Experiment3' \
python -m torch.distributed.run --nproc_per_node=7 train_ged.py \
--dataset_path ./datasets/sft_dataset.train.json \
--test_dataset_path ./datasets/sft_dataset.test.json \
--max_text_length 800 \
--model_name_or_path Qwen/Qwen2.5-1.5B \
--output_dir ~/polygon/text_generator/tmp/ged3-qwen2.5-1.5B \
--overwrite_output_dir 1 \
--per_device_train_batch_size 16 \
--per_device_eval_batch_size 32 \
--learning_rate 1e-6 \
--num_train_epochs 1 \
--bf16 1 \
--gradient_accumulation_step 8 \
--do_train 1 \
--do_eval 1 \
--report_to tensorboard \
--run_name 'Qwen2.5-1.5B' \
--evaluation_strategy steps \
--eval_steps 100 \
--logging_strategy steps \
--logging_steps 10 \
--log_level debug \
--save_strategy no \
--disable_tqdm true
