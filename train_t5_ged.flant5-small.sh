WANDB_PROJECT='Experiment3' \
python -m torch.distributed.run --nproc_per_node=7 train_fredt5_ged.py \
--dataset_path ./datasets/sft_dataset.train.json \
--test_dataset_path ./datasets/sft_dataset.test.json \
--max_input_tokens 600 \
--model_name_or_path google/flan-t5-small \
--output_dir ~/polygon/text_generator/tmp/ged-flan-t5-small \
--overwrite_output_dir 1 \
--per_device_train_batch_size 16 \
--per_device_eval_batch_size 1 \
--learning_rate 5e-6 \
--num_train_epochs 1 \
--bf16 1 \
--gradient_accumulation_step 1 \
--do_train 1 \
--do_eval 1 \
--num_runs 3 \
--report_to wandb \
--run_name 'flan-t5-small' \
--evaluation_strategy no \
--eval_steps 1000 \
--logging_strategy steps \
--logging_steps 100 \
--log_level debug \
--save_strategy no \
--save_safetensors false \
--disable_tqdm true

# --deepspeed zero1.json \
