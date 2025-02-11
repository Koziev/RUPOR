#CUDA_VISIBLE_DEVICES=1,2,3,4,5,6,7 \
# 

WANDB_PROJECT='Experiment3' \
python -m torch.distributed.run --nproc_per_node=7 train_ged.py \
--dataset_path ./datasets/sft_dataset.train.json \
--test_dataset_path ./datasets/sft_dataset.test.json \
--max_text_length 800 \
--model_name_or_path sberbank-ai/rugpt3medium_based_on_gpt2 \
--output_dir ~/polygon/text_generator/tmp/ged3-rugpt3medium \
--overwrite_output_dir 1 \
--per_device_train_batch_size 32 \
--per_device_eval_batch_size 64 \
--learning_rate 1e-5 \
--num_train_epochs 1 \
--bf16 1 \
--gradient_accumulation_step 1 \
--do_train 1 \
--do_eval 1 \
--num_runs 3 \
--report_to wandb \
--run_name 'rugpt3medium_based_on_gpt2' \
--evaluation_strategy steps \
--eval_steps 1000 \
--logging_strategy steps \
--logging_steps 100 \
--log_level debug \
--save_strategy no \
--disable_tqdm true
