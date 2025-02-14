Base model: `sberbank-ai/ruRoberta-large`
Trainable parameters: 355361794


TrainingArguments:
output_dir = /home/jovyan/polygon/text_generator/tmp/ged3-ruroberta-large
overwrite_output_dir = True
do_train = True
do_eval = True
do_predict = False
eval_strategy = steps
prediction_loss_only = False
per_device_train_batch_size = 16
per_device_eval_batch_size = 32
per_gpu_train_batch_size = None
per_gpu_eval_batch_size = None
gradient_accumulation_steps = 8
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
logging_dir = /home/jovyan/polygon/text_generator/tmp/ged3-ruroberta-large/runs/Feb11_21-34-21_inkoziev-poetry-h100-0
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
bf16 = False
fp16 = True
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
eval_steps = 100
dataloader_num_workers = 0
dataloader_prefetch_factor = None
past_index = -1
run_name = ruRoberta-large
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
hub_private_repo = False
hub_always_push = False
gradient_checkpointing = False
gradient_checkpointing_kwargs = None
include_inputs_for_metrics = False
include_for_metrics = []
eval_do_concat_batches = True
fp16_backend = auto
evaluation_strategy = None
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
Num processes: 8
Process index: 0
Local process index: 0
Device: cuda:0

_n_gpu = 1
__cached__setup_devices = cuda:0
deepspeed_plugin = None


## Results of the runs

Run 1:

| Domain                  | Population | F<sub>1</sub> | F<sub>0.5</sub> | Precision | Recall | FPR   | FNR   |
|-------------------------|------------|---------------|-----------------|-----------|--------|-------|-------|
| RUPOR prose             | 21991      | 0.741         | 0.823           | 0.888     | 0.635  | 0.08  | 0.365 |
| RUPOR poetry            | 12968      | 0.624         | 0.795           | 0.973     | 0.459  | 0.013 | 0.541 |
| multiged-2023 (en)      | 6121       | 0.379         | 0.539           | 0.752     | 0.253  | 0.083 | 0.747 |
| JFLEG (en)              | 5873       | 0.51          | 0.668           | 0.841     | 0.366  | 0.069 | 0.634 |
| rlc-toloka (ru)         | 5096       | 0.706         | 0.816           | 0.91      | 0.577  | 0.057 | 0.423 |
| SAGE MultidomainGold    | 1999       | 0.747         | 0.871           | 0.98      | 0.603  | 0.012 | 0.397 |
| CoLa                    | 1918       | 0.158         | 0.286           | 0.619     | 0.091  | 0.056 | 0.909 |
| RuCoLa                  | 1574       | 0.109         | 0.225           | 0.767     | 0.059  | 0.018 | 0.941 |
| SAGE RUSpellRU          | 1302       | 0.853         | 0.928           | 0.986     | 0.752  | 0.011 | 0.248 |
| SAGE GitHubTypoCorpusRu | 338        | 0.581         | 0.756           | 0.944     | 0.42   | 0.025 | 0.58  |
| SAGE MedSpellchecker    | 335        | 0.902         | 0.95            | 0.986     | 0.831  | 0.012 | 0.169 |

Run 2:

| Domain                  | Population | F<sub>1</sub> | F<sub>0.5</sub> | Precision | Recall | FPR   | FNR   |
|-------------------------|------------|---------------|-----------------|-----------|--------|-------|-------|
| RUPOR prose             | 21991      | 0.749         | 0.826           | 0.886     | 0.649  | 0.083 | 0.351 |
| RUPOR poetry            | 12968      | 0.639         | 0.802           | 0.966     | 0.477  | 0.017 | 0.523 |
| multiged-2023 (en)      | 6121       | 0.432         | 0.582           | 0.756     | 0.303  | 0.098 | 0.697 |
| JFLEG (en)              | 5873       | 0.564         | 0.696           | 0.825     | 0.429  | 0.091 | 0.571 |
| rlc-toloka (ru)         | 5096       | 0.708         | 0.823           | 0.922     | 0.575  | 0.049 | 0.425 |
| SAGE MultidomainGold    | 1999       | 0.769         | 0.883           | 0.981     | 0.632  | 0.012 | 0.368 |
| CoLa                    | 1918       | 0.151         | 0.278           | 0.636     | 0.085  | 0.049 | 0.915 |
| RuCoLa                  | 1574       | 0.145         | 0.29            | 0.861     | 0.079  | 0.013 | 0.921 |
| SAGE RUSpellRU          | 1302       | 0.876         | 0.939           | 0.986     | 0.788  | 0.011 | 0.212 |
| SAGE GitHubTypoCorpusRu | 338        | 0.642         | 0.802           | 0.963     | 0.481  | 0.019 | 0.519 |
| SAGE MedSpellchecker    | 335        | 0.936         | 0.97            | 0.993     | 0.886  | 0.006 | 0.114 |

Run 3:

| Domain                  | Population | F<sub>1</sub> | F<sub>0.5</sub> | Precision | Recall | FPR   | FNR   |
|-------------------------|------------|---------------|-----------------|-----------|--------|-------|-------|
| RUPOR prose             | 21991      | 0.762         | 0.827           | 0.876     | 0.675  | 0.096 | 0.325 |
| RUPOR poetry            | 12968      | 0.655         | 0.81            | 0.961     | 0.497  | 0.02  | 0.503 |
| multiged-2023 (en)      | 6121       | 0.486         | 0.612           | 0.741     | 0.361  | 0.126 | 0.639 |
| JFLEG (en)              | 5873       | 0.582         | 0.692           | 0.793     | 0.46   | 0.12  | 0.54  |
| rlc-toloka (ru)         | 5096       | 0.717         | 0.827           | 0.921     | 0.587  | 0.05  | 0.413 |
| SAGE MultidomainGold    | 1999       | 0.785         | 0.891           | 0.98      | 0.654  | 0.013 | 0.346 |
| CoLa                    | 1918       | 0.224         | 0.375           | 0.681     | 0.134  | 0.063 | 0.866 |
| RuCoLa                  | 1574       | 0.188         | 0.357           | 0.891     | 0.105  | 0.013 | 0.895 |
| SAGE RUSpellRU          | 1302       | 0.886         | 0.942           | 0.983     | 0.807  | 0.014 | 0.193 |
| SAGE GitHubTypoCorpusRu | 338        | 0.693         | 0.83            | 0.957     | 0.543  | 0.025 | 0.457 |
| SAGE MedSpellchecker    | 335        | 0.95          | 0.972           | 0.987     | 0.916  | 0.012 | 0.084 |



## Final results

Confidence Intervals for confidence_level=0.95:

| Domain                  | F<sub>0.5</sub> | Confidence Interval 95.0%                |
|-------------------------|-----------------|------------------------------------------|
| RUPOR prose             | 0.83 ± 0.0      | 0.8210211061249899, 0.8291966673087099   |
| RUPOR poetry            | 0.8 ± 0.02      | 0.7869429448109563, 0.8176797299514725   |
| multiged-2023 (en)      | 0.58 ± 0.07     | 0.5036073771900778, 0.652185964162102    |
| JFLEG (en)              | 0.69 ± 0.03     | 0.6538242476362744, 0.7170711380089329   |
| rlc-toloka (ru)         | 0.82 ± 0.01     | 0.810362288832963, 0.8330149207985352    |
| SAGE MultidomainGold    | 0.88 ± 0.02     | 0.8617882144065475, 0.9023667288610165   |
| CoLa                    | 0.31 ± 0.11     | 0.20312758306850062, 0.42269623573777426 |
| RuCoLa                  | 0.29 ± 0.13     | 0.15709176097528654, 0.42376843167652656 |
| SAGE RUSpellRU          | 0.94 ± 0.01     | 0.9214991604100164, 0.9509787247437549   |
| SAGE GitHubTypoCorpusRu | 0.8 ± 0.08      | 0.7195525119919066, 0.8725897350769651   |
| SAGE MedSpellchecker    | 0.96 ± 0.02     | 0.9400447990877678, 0.9879133495106072   |



Total train time: 1983.9485321044922 sec
Total test time: 61.53039216995239 sec
