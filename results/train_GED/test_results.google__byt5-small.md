Base model: `google/byt5-small`
Trainable parameters: 299637760


TrainingArguments:
output_dir = /home/jovyan/polygon/text_generator/tmp/ged3-byt5-small
overwrite_output_dir = True
do_train = True
do_eval = True
do_predict = False
eval_strategy = IntervalStrategy.NO
prediction_loss_only = False
per_device_train_batch_size = 16
per_device_eval_batch_size = 16
per_gpu_train_batch_size = None
per_gpu_eval_batch_size = None
gradient_accumulation_steps = 1
eval_accumulation_steps = None
eval_delay = 0
torch_empty_cache_steps = None
learning_rate = 0.0001
weight_decay = 0.0
adam_beta1 = 0.9
adam_beta2 = 0.999
adam_epsilon = 1e-08
max_grad_norm = 1.0
num_train_epochs = 1.0
max_steps = -1
lr_scheduler_type = SchedulerType.LINEAR
lr_scheduler_kwargs = {}
warmup_ratio = 0.0
warmup_steps = 0
log_level = debug
log_level_replica = warning
log_on_each_node = True
logging_dir = /home/jovyan/polygon/text_generator/tmp/ged3-byt5-small/runs/Feb15_15-22-40_a100-7gpu-train-0
logging_strategy = IntervalStrategy.STEPS
logging_first_step = False
logging_steps = 100
logging_nan_inf_filter = True
save_strategy = SaveStrategy.NO
save_steps = 500
save_total_limit = None
save_safetensors = False
save_on_each_node = False
save_only_model = False
restore_callback_states_from_checkpoint = False
no_cuda = False
use_cpu = False
use_mps_device = False
seed = 42
data_seed = None
jit_mode_eval = False
use_ipex = False
bf16 = True
fp16 = False
fp16_opt_level = O1
half_precision_backend = auto
bf16_full_eval = False
fp16_full_eval = False
tf32 = None
local_rank = 0
ddp_backend = None
tpu_num_cores = None
tpu_metrics_debug = False
debug = []
dataloader_drop_last = False
eval_steps = 1000.0
dataloader_num_workers = 0
dataloader_prefetch_factor = None
past_index = -1
run_name = byt5-small
disable_tqdm = True
remove_unused_columns = True
label_names = None
load_best_model_at_end = False
metric_for_best_model = None
greater_is_better = None
ignore_data_skip = False
fsdp = []
fsdp_min_num_params = 0
fsdp_config = {'min_num_params': 0, 'xla': False, 'xla_fsdp_v2': False, 'xla_fsdp_grad_ckpt': False}
fsdp_transformer_layer_cls_to_wrap = None
accelerator_config = AcceleratorConfig(split_batches=False, dispatch_batches=None, even_batches=True, use_seedable_sampler=True, non_blocking=False, gradient_accumulation_kwargs=None, use_configured_state=False)
deepspeed = None
label_smoothing_factor = 0.0
optim = OptimizerNames.ADAMW_TORCH
optim_args = None
adafactor = False
group_by_length = False
length_column_name = length
report_to = ['wandb']
ddp_find_unused_parameters = None
ddp_bucket_cap_mb = None
ddp_broadcast_buffers = None
dataloader_pin_memory = True
dataloader_persistent_workers = False
skip_memory_metrics = True
use_legacy_prediction_loop = False
push_to_hub = False
resume_from_checkpoint = None
hub_model_id = None
hub_strategy = HubStrategy.EVERY_SAVE
hub_token = None
hub_private_repo = None
hub_always_push = False
gradient_checkpointing = False
gradient_checkpointing_kwargs = None
include_inputs_for_metrics = False
include_for_metrics = []
eval_do_concat_batches = True
fp16_backend = auto
evaluation_strategy = no
push_to_hub_model_id = None
push_to_hub_organization = None
push_to_hub_token = None
mp_parameters = 
auto_find_batch_size = False
full_determinism = False
torchdynamo = None
ray_scope = last
ddp_timeout = 1800
torch_compile = False
torch_compile_backend = None
torch_compile_mode = None
dispatch_batches = None
split_batches = None
include_tokens_per_second = False
include_num_input_tokens_seen = False
neftune_noise_alpha = None
optim_target_modules = None
batch_eval_metrics = False
eval_on_start = False
use_liger_kernel = False
eval_use_gather_object = False
average_tokens_across_devices = False
distributed_state = Distributed environment: DistributedType.MULTI_GPU  Backend: nccl
Num processes: 7
Process index: 0
Local process index: 0
Device: cuda:0

_n_gpu = 1
__cached__setup_devices = cuda:0
deepspeed_plugin = None


## Results of the runs

Run 1:

| Domain               | Population | F<sub>1</sub> | F<sub>0.5</sub> | Precision | Recall | FPR   | FNR   |
|----------------------|------------|---------------|-----------------|-----------|--------|-------|-------|
| RUPOR prose          | 21995      | 0.701         | 0.731           | 0.753     | 0.655  | 0.214 | 0.345 |
| RUPOR poetry         | 13084      | 0.667         | 0.792           | 0.904     | 0.529  | 0.056 | 0.471 |
| SAGE MultidomainGold | 2108       | 0.742         | 0.825           | 0.892     | 0.636  | 0.077 | 0.364 |
| SAGE RUSpellRU       | 1302       | 0.885         | 0.926           | 0.955     | 0.825  | 0.039 | 0.175 |

Run 2:

| Domain               | Population | F<sub>1</sub> | F<sub>0.5</sub> | Precision | Recall | FPR   | FNR   |
|----------------------|------------|---------------|-----------------|-----------|--------|-------|-------|
| RUPOR prose          | 21995      | 0.716         | 0.739           | 0.754     | 0.682  | 0.222 | 0.318 |
| RUPOR poetry         | 13084      | 0.686         | 0.797           | 0.895     | 0.556  | 0.066 | 0.444 |
| SAGE MultidomainGold | 2108       | 0.741         | 0.816           | 0.875     | 0.642  | 0.091 | 0.358 |
| SAGE RUSpellRU       | 1302       | 0.887         | 0.916           | 0.936     | 0.842  | 0.058 | 0.158 |

Run 3:

| Domain               | Population | F<sub>1</sub> | F<sub>0.5</sub> | Precision | Recall | FPR   | FNR   |
|----------------------|------------|---------------|-----------------|-----------|--------|-------|-------|
| RUPOR prose          | 21995      | 0.718         | 0.738           | 0.751     | 0.688  | 0.228 | 0.312 |
| RUPOR poetry         | 13084      | 0.687         | 0.796           | 0.89      | 0.559  | 0.069 | 0.441 |
| SAGE MultidomainGold | 2108       | 0.739         | 0.804           | 0.854     | 0.651  | 0.112 | 0.349 |
| SAGE RUSpellRU       | 1302       | 0.871         | 0.895           | 0.911     | 0.835  | 0.081 | 0.165 |



## Final results

Confidence Intervals for confidence_level=0.95:

| Domain               | F<sub>0.5</sub> | Confidence Interval 95.0%              |
|----------------------|-----------------|----------------------------------------|
| RUPOR prose          | 0.74 ± 0.01     | 0.7279140837991452, 0.7438291350474543 |
| RUPOR poetry         | 0.79 ± 0.01     | 0.7887805208305483, 0.8010774132026492 |
| SAGE MultidomainGold | 0.82 ± 0.02     | 0.7929381068933209, 0.8372669462508006 |
| SAGE RUSpellRU       | 0.91 ± 0.03     | 0.8802330964265376, 0.9439729243568385 |



Total train time: 24575.247438430786 sec
Total test time: 1581.1431648731232 sec
