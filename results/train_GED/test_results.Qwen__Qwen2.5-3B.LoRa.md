Base model: `Qwen/Qwen2.5-3B`
Trainable parameters: 14745600


TrainingArguments:
output_dir = /home/jovyan/polygon/text_generator/tmp/ged3-qwen2.5-3B-LoRa
overwrite_output_dir = True
do_train = True
do_eval = True
do_predict = False
eval_strategy = steps
prediction_loss_only = False
per_device_train_batch_size = 32
per_device_eval_batch_size = 32
per_gpu_train_batch_size = None
per_gpu_eval_batch_size = None
gradient_accumulation_steps = 1
eval_accumulation_steps = None
eval_delay = 0
torch_empty_cache_steps = None
learning_rate = 1e-05
weight_decay = 0.0
adam_beta1 = 0.9
adam_beta2 = 0.999
adam_epsilon = 1e-08
max_grad_norm = 1.0
num_train_epochs = 1.0
max_steps = -1
lr_scheduler_type = linear
lr_scheduler_kwargs = {}
warmup_ratio = 0.0
warmup_steps = 0
log_level = debug
log_level_replica = warning
log_on_each_node = True
logging_dir = /home/jovyan/polygon/text_generator/tmp/ged3-qwen2.5-3B-LoRa/runs/Feb12_01-58-36_a100-7gpu-train-0
logging_strategy = steps
logging_first_step = False
logging_steps = 10
logging_nan_inf_filter = True
save_strategy = no
save_steps = 500
save_total_limit = None
save_safetensors = True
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
eval_steps = 500
dataloader_num_workers = 0
dataloader_prefetch_factor = None
past_index = -1
run_name = Qwen2.5-3B-LoRa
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
optim = adamw_torch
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
hub_strategy = every_save
hub_token = None
hub_private_repo = None
hub_always_push = False
gradient_checkpointing = False
gradient_checkpointing_kwargs = None
include_inputs_for_metrics = False
include_for_metrics = []
eval_do_concat_batches = True
fp16_backend = auto
evaluation_strategy = steps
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
distributed_state = Distributed environment: MULTI_GPU  Backend: nccl
Num processes: 7
Process index: 0
Local process index: 0
Device: cuda:0

_n_gpu = 1
__cached__setup_devices = cuda:0
deepspeed_plugin = None


LoraArguments:
task_type = None
lora_r = 64
target_modules = None
lora_alpha = 128
lora_dropout = 0.1
merge_weights = False
fan_in_fan_out = False
enable_lora = True
bias = none
modules_to_save = None


## Results of the runs

Run 1:

| Domain                  | Population | F<sub>1</sub> | F<sub>0.5</sub> | Precision | Recall | FPR   | FNR   |
|-------------------------|------------|---------------|-----------------|-----------|--------|-------|-------|
| RUPOR prose             | 21999      | 0.677         | 0.771           | 0.851     | 0.562  | 0.099 | 0.438 |
| RUPOR poetry            | 13413      | 0.572         | 0.729           | 0.892     | 0.421  | 0.051 | 0.579 |
| multiged-2023 (en)      | 6122       | 0.755         | 0.747           | 0.743     | 0.767  | 0.266 | 0.233 |
| JFLEG (en)              | 5873       | 0.742         | 0.714           | 0.697     | 0.793  | 0.345 | 0.207 |
| rlc-toloka (ru)         | 5096       | 0.633         | 0.765           | 0.889     | 0.492  | 0.062 | 0.508 |
| SAGE MultidomainGold    | 2347       | 0.717         | 0.826           | 0.919     | 0.588  | 0.052 | 0.412 |
| CoLa                    | 1918       | 0.667         | 0.761           | 0.839     | 0.554  | 0.106 | 0.446 |
| RuCoLa                  | 1574       | 0.114         | 0.233           | 0.774     | 0.061  | 0.018 | 0.939 |
| SAGE RUSpellRU          | 1302       | 0.821         | 0.904           | 0.968     | 0.713  | 0.023 | 0.287 |
| SAGE MedSpellchecker    | 345        | 0.8           | 0.889           | 0.959     | 0.686  | 0.029 | 0.314 |
| SAGE GitHubTypoCorpusRu | 339        | 0.614         | 0.774           | 0.937     | 0.457  | 0.031 | 0.543 |

Run 2:

| Domain                  | Population | F<sub>1</sub> | F<sub>0.5</sub> | Precision | Recall | FPR   | FNR   |
|-------------------------|------------|---------------|-----------------|-----------|--------|-------|-------|
| RUPOR prose             | 21999      | 0.698         | 0.78            | 0.846     | 0.595  | 0.109 | 0.405 |
| RUPOR poetry            | 13413      | 0.603         | 0.752           | 0.901     | 0.453  | 0.05  | 0.547 |
| multiged-2023 (en)      | 6122       | 0.76          | 0.76            | 0.759     | 0.76   | 0.241 | 0.24  |
| JFLEG (en)              | 5873       | 0.742         | 0.709           | 0.688     | 0.806  | 0.366 | 0.194 |
| rlc-toloka (ru)         | 5096       | 0.66          | 0.778           | 0.882     | 0.528  | 0.071 | 0.472 |
| SAGE MultidomainGold    | 2347       | 0.732         | 0.838           | 0.927     | 0.605  | 0.047 | 0.395 |
| CoLa                    | 1918       | 0.629         | 0.74            | 0.838     | 0.503  | 0.098 | 0.497 |
| RuCoLa                  | 1574       | 0.144         | 0.283           | 0.795     | 0.079  | 0.02  | 0.921 |
| SAGE RUSpellRU          | 1302       | 0.844         | 0.91            | 0.96      | 0.754  | 0.031 | 0.246 |
| SAGE MedSpellchecker    | 345        | 0.873         | 0.922           | 0.958     | 0.802  | 0.035 | 0.198 |
| SAGE GitHubTypoCorpusRu | 339        | 0.651         | 0.794           | 0.931     | 0.5    | 0.037 | 0.5   |

Run 3:

| Domain                  | Population | F<sub>1</sub> | F<sub>0.5</sub> | Precision | Recall | FPR   | FNR   |
|-------------------------|------------|---------------|-----------------|-----------|--------|-------|-------|
| RUPOR prose             | 21999      | 0.712         | 0.783           | 0.839     | 0.618  | 0.118 | 0.382 |
| RUPOR poetry            | 13413      | 0.624         | 0.767           | 0.906     | 0.476  | 0.05  | 0.524 |
| multiged-2023 (en)      | 6122       | 0.757         | 0.759           | 0.761     | 0.752  | 0.236 | 0.248 |
| JFLEG (en)              | 5873       | 0.739         | 0.711           | 0.694     | 0.791  | 0.348 | 0.209 |
| rlc-toloka (ru)         | 5096       | 0.681         | 0.786           | 0.876     | 0.557  | 0.079 | 0.443 |
| SAGE MultidomainGold    | 2347       | 0.738         | 0.84            | 0.925     | 0.614  | 0.05  | 0.386 |
| CoLa                    | 1918       | 0.623         | 0.739           | 0.845     | 0.493  | 0.091 | 0.507 |
| RuCoLa                  | 1574       | 0.14          | 0.274           | 0.769     | 0.077  | 0.023 | 0.923 |
| SAGE RUSpellRU          | 1302       | 0.862         | 0.917           | 0.958     | 0.783  | 0.034 | 0.217 |
| SAGE MedSpellchecker    | 345        | 0.884         | 0.928           | 0.959     | 0.82   | 0.035 | 0.18  |
| SAGE GitHubTypoCorpusRu | 339        | 0.661         | 0.801           | 0.933     | 0.512  | 0.037 | 0.488 |



## Final results

Confidence Intervals for confidence_level=0.95:

| Domain                  | F<sub>0.5</sub> | Confidence Interval 95.0%               |
|-------------------------|-----------------|-----------------------------------------|
| RUPOR prose             | 0.78 ± 0.01     | 0.7657808212011266, 0.7907017357451618  |
| RUPOR poetry            | 0.75 ± 0.04     | 0.7103554648448939, 0.7886310277230345  |
| multiged-2023 (en)      | 0.76 ± 0.01     | 0.7413251944413497, 0.7695815255998002  |
| JFLEG (en)              | 0.71 ± 0.01     | 0.705779727806867, 0.7170050505910862   |
| rlc-toloka (ru)         | 0.78 ± 0.02     | 0.7550763000191032, 0.7971072475008707  |
| SAGE MultidomainGold    | 0.83 ± 0.02     | 0.8191695698849074, 0.8498911262187875  |
| CoLa                    | 0.75 ± 0.03     | 0.7214993784377447, 0.7715430859139795  |
| RuCoLa                  | 0.26 ± 0.05     | 0.20912240380469932, 0.3179419602167653 |
| SAGE RUSpellRU          | 0.91 ± 0.01     | 0.8965557614602611, 0.9240254999879571  |
| SAGE MedSpellchecker    | 0.91 ± 0.04     | 0.8698284345329838, 0.9559353580423274  |
| SAGE GitHubTypoCorpusRu | 0.79 ± 0.03     | 0.7612576475288573, 0.8182987028864643  |



Total train time: 19555.891156435013 sec
Total test time: 740.6353213787079 sec
