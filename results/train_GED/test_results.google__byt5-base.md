Base model: `google/byt5-base`
Trainable parameters: 581653248


TrainingArguments:
output_dir = /home/jovyan/polygon/text_generator/tmp/ged3-byt5-base
overwrite_output_dir = True
do_train = True
do_eval = True
do_predict = False
eval_strategy = IntervalStrategy.NO
prediction_loss_only = False
per_device_train_batch_size = 10
per_device_eval_batch_size = 10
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
logging_dir = /home/jovyan/polygon/text_generator/tmp/ged3-byt5-base/runs/Feb16_00-56-15_a100-7gpu-train-0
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
| RUPOR prose          | 21995      | 0.684         | 0.619           | 0.582     | 0.831  | 0.598 | 0.169 |
| RUPOR poetry         | 13084      | 0.676         | 0.576           | 0.525     | 0.949  | 0.859 | 0.051 |
| SAGE MultidomainGold | 2108       | 0.723         | 0.693           | 0.675     | 0.778  | 0.375 | 0.222 |
| SAGE RUSpellRU       | 1302       | 0.801         | 0.756           | 0.729     | 0.889  | 0.331 | 0.111 |

Run 2:

| Domain               | Population | F<sub>1</sub> | F<sub>0.5</sub> | Precision | Recall | FPR   | FNR   |
|----------------------|------------|---------------|-----------------|-----------|--------|-------|-------|
| RUPOR prose          | 21995      | 0.702         | 0.648           | 0.616     | 0.816  | 0.508 | 0.184 |
| RUPOR poetry         | 13084      | 0.678         | 0.577           | 0.525     | 0.958  | 0.868 | 0.042 |
| SAGE MultidomainGold | 2108       | 0.756         | 0.742           | 0.733     | 0.78   | 0.284 | 0.22  |
| SAGE RUSpellRU       | 1302       | 0.848         | 0.821           | 0.803     | 0.899  | 0.22  | 0.101 |

Run 3:

| Domain               | Population | F<sub>1</sub> | F<sub>0.5</sub> | Precision | Recall | FPR   | FNR   |
|----------------------|------------|---------------|-----------------|-----------|--------|-------|-------|
| RUPOR prose          | 21995      | 0.691         | 0.633           | 0.599     | 0.816  | 0.546 | 0.184 |
| RUPOR poetry         | 13084      | 0.687         | 0.601           | 0.555     | 0.9    | 0.721 | 0.1   |
| SAGE MultidomainGold | 2108       | 0.746         | 0.729           | 0.717     | 0.778  | 0.307 | 0.222 |
| SAGE RUSpellRU       | 1302       | 0.841         | 0.804           | 0.782     | 0.91   | 0.254 | 0.09  |



## Final results

Confidence Intervals for confidence_level=0.95:

| Domain               | F<sub>0.5</sub> | Confidence Interval 95.0%              |
|----------------------|-----------------|----------------------------------------|
| RUPOR prose          | 0.63 ± 0.03     | 0.6036037050934073, 0.6626475553145075 |
| RUPOR poetry         | 0.58 ± 0.03     | 0.5562544775878487, 0.6134535199767414 |
| SAGE MultidomainGold | 0.72 ± 0.05     | 0.6699317217425182, 0.7726071517536248 |
| SAGE RUSpellRU       | 0.79 ± 0.07     | 0.7256676491130772, 0.8617012359051511 |



Total train time: 52343.4840464592 sec
Total test time: 2776.6131246089935 sec
