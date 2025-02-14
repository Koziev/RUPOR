Base model: `Qwen/Qwen2.5-3B`
Trainable parameters: 3085942784


TrainingArguments:
output_dir = /home/jovyan/polygon/text_generator/tmp/ged3-qwen2.5-3B
overwrite_output_dir = True
do_train = True
do_eval = True
do_predict = False
eval_strategy = steps
prediction_loss_only = False
per_device_train_batch_size = 4
per_device_eval_batch_size = 8
per_gpu_train_batch_size = None
per_gpu_eval_batch_size = None
gradient_accumulation_steps = 4
eval_accumulation_steps = None
eval_delay = 0
torch_empty_cache_steps = None
learning_rate = 1e-06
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
logging_dir = /home/jovyan/polygon/text_generator/tmp/ged3-qwen2.5-3B/runs/Feb12_07-41-27_a100-7gpu-train-0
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
run_name = Qwen2.5-3B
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


## Results of the runs

Run 1:

| Domain                  | Population | F<sub>1</sub> | F<sub>0.5</sub> | Precision | Recall | FPR   | FNR   |
|-------------------------|------------|---------------|-----------------|-----------|--------|-------|-------|
| RUPOR prose             | 21999      | 0.761         | 0.774           | 0.783     | 0.74   | 0.205 | 0.26  |
| RUPOR poetry            | 13413      | 0.694         | 0.807           | 0.905     | 0.562  | 0.059 | 0.438 |
| multiged-2023 (en)      | 6122       | 0.786         | 0.74            | 0.712     | 0.877  | 0.355 | 0.123 |
| JFLEG (en)              | 5873       | 0.745         | 0.692           | 0.661     | 0.855  | 0.439 | 0.145 |
| rlc-toloka (ru)         | 5096       | 0.74          | 0.799           | 0.845     | 0.658  | 0.121 | 0.342 |
| SAGE MultidomainGold    | 2347       | 0.802         | 0.854           | 0.893     | 0.727  | 0.087 | 0.273 |
| CoLa                    | 1918       | 0.778         | 0.805           | 0.825     | 0.737  | 0.157 | 0.263 |
| RuCoLa                  | 1574       | 0.231         | 0.4             | 0.779     | 0.136  | 0.038 | 0.864 |
| SAGE RUSpellRU          | 1302       | 0.902         | 0.925           | 0.942     | 0.864  | 0.053 | 0.136 |
| SAGE MedSpellchecker    | 345        | 0.932         | 0.94            | 0.946     | 0.919  | 0.052 | 0.081 |
| SAGE GitHubTypoCorpusRu | 339        | 0.719         | 0.825           | 0.914     | 0.593  | 0.056 | 0.407 |

Run 2:

| Domain                  | Population | F<sub>1</sub> | F<sub>0.5</sub> | Precision | Recall | FPR   | FNR   |
|-------------------------|------------|---------------|-----------------|-----------|--------|-------|-------|
| RUPOR prose             | 21999      | 0.76          | 0.766           | 0.77      | 0.751  | 0.224 | 0.249 |
| RUPOR poetry            | 13413      | 0.716         | 0.812           | 0.893     | 0.598  | 0.072 | 0.402 |
| multiged-2023 (en)      | 6122       | 0.78          | 0.737           | 0.71      | 0.865  | 0.353 | 0.135 |
| JFLEG (en)              | 5873       | 0.744         | 0.692           | 0.661     | 0.852  | 0.438 | 0.148 |
| rlc-toloka (ru)         | 5096       | 0.735         | 0.786           | 0.825     | 0.662  | 0.14  | 0.338 |
| SAGE MultidomainGold    | 2347       | 0.8           | 0.845           | 0.878     | 0.735  | 0.102 | 0.265 |
| CoLa                    | 1918       | 0.781         | 0.818           | 0.844     | 0.726  | 0.134 | 0.274 |
| RuCoLa                  | 1574       | 0.289         | 0.467           | 0.793     | 0.176  | 0.046 | 0.824 |
| SAGE RUSpellRU          | 1302       | 0.895         | 0.914           | 0.928     | 0.864  | 0.067 | 0.136 |
| SAGE MedSpellchecker    | 345        | 0.947         | 0.951           | 0.953     | 0.942  | 0.047 | 0.058 |
| SAGE GitHubTypoCorpusRu | 339        | 0.694         | 0.786           | 0.862     | 0.58   | 0.093 | 0.42  |

Run 3:

| Domain                  | Population | F<sub>1</sub> | F<sub>0.5</sub> | Precision | Recall | FPR   | FNR   |
|-------------------------|------------|---------------|-----------------|-----------|--------|-------|-------|
| RUPOR prose             | 21999      | 0.755         | 0.761           | 0.765     | 0.745  | 0.229 | 0.255 |
| RUPOR poetry            | 13413      | 0.716         | 0.811           | 0.89      | 0.599  | 0.074 | 0.401 |
| multiged-2023 (en)      | 6122       | 0.77          | 0.725           | 0.698     | 0.858  | 0.371 | 0.142 |
| JFLEG (en)              | 5873       | 0.736         | 0.687           | 0.658     | 0.836  | 0.434 | 0.164 |
| rlc-toloka (ru)         | 5096       | 0.717         | 0.762           | 0.795     | 0.652  | 0.168 | 0.348 |
| SAGE MultidomainGold    | 2347       | 0.791         | 0.829           | 0.856     | 0.735  | 0.123 | 0.265 |
| CoLa                    | 1918       | 0.77          | 0.804           | 0.828     | 0.72   | 0.15  | 0.28  |
| RuCoLa                  | 1574       | 0.343         | 0.524           | 0.81      | 0.217  | 0.051 | 0.783 |
| SAGE RUSpellRU          | 1302       | 0.885         | 0.902           | 0.914     | 0.858  | 0.081 | 0.142 |
| SAGE MedSpellchecker    | 345        | 0.945         | 0.946           | 0.947     | 0.942  | 0.052 | 0.058 |
| SAGE GitHubTypoCorpusRu | 339        | 0.699         | 0.789           | 0.864     | 0.586  | 0.093 | 0.414 |



## Final results

Confidence Intervals for confidence_level=0.95:

| Domain                  | F<sub>0.5</sub> | Confidence Interval 95.0%               |
|-------------------------|-----------------|-----------------------------------------|
| RUPOR prose             | 0.77 ± 0.01     | 0.7536494977037613, 0.7803314956740426  |
| RUPOR poetry            | 0.81 ± 0.01     | 0.8042821125446823, 0.8162354861423858  |
| multiged-2023 (en)      | 0.73 ± 0.02     | 0.7184739928318835, 0.7491773894116902  |
| JFLEG (en)              | 0.69 ± 0.01     | 0.6851315108935817, 0.6955899083115414  |
| rlc-toloka (ru)         | 0.78 ± 0.04     | 0.7440860032858738, 0.8211039839088814  |
| SAGE MultidomainGold    | 0.84 ± 0.03     | 0.816916516581072, 0.8687263018033046   |
| CoLa                    | 0.81 ± 0.02     | 0.7932830671541994, 0.8244212449605516  |
| RuCoLa                  | 0.46 ± 0.13     | 0.33729047795396083, 0.5897694028328967 |
| SAGE RUSpellRU          | 0.91 ± 0.02     | 0.8900653005431018, 0.9378821056818523  |
| SAGE MedSpellchecker    | 0.95 ± 0.01     | 0.9354115611630986, 0.9562165042177639  |
| SAGE GitHubTypoCorpusRu | 0.8 ± 0.04      | 0.7561807494410338, 0.8436405773251399  |



Total train time: 49415.29595422745 sec
Total test time: 907.0931053161621 sec
