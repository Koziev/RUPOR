WANDB_PROJECT='Experiment3' \
python -m torch.distributed.run --nproc_per_node=7 train_fredt5_ged.py \
--dataset_path ./datasets/sft_dataset.train.json \
--test_dataset_path ./datasets/sft_dataset.test.json \
--max_input_tokens 600 \
--model_name_or_path ai-forever/FRED-T5-1.7B \
--output_dir ~/polygon/text_generator/tmp/ged-FRED-T5-1.7B \
--overwrite_output_dir 1 \
--per_device_train_batch_size 6 \
--per_device_eval_batch_size 1 \
--learning_rate 5e-6 \
--num_train_epochs 1 \
--bf16 1 \
--gradient_accumulation_step 4 \
--do_train 1 \
--do_eval 1 \
--num_runs 3 \
--report_to wandb \
--run_name 'FRED-T5-1.7B' \
--evaluation_strategy no \
--eval_steps 1000 \
--logging_strategy steps \
--logging_steps 100 \
--log_level debug \
--save_strategy no \
--save_safetensors false \
--disable_tqdm true

# --deepspeed zero1.json \
