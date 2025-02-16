Base model: `Qwen/Qwen2.5-0.5B`
Trainable parameters: 494034560


TrainingArguments:
output_dir = /home/jovyan/polygon/text_generator/tmp/ged3-qwen2.5-0.5B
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
logging_dir = /home/jovyan/polygon/text_generator/tmp/ged3-qwen2.5-0.5B/runs/Feb14_13-30-37_inkoziev-poetry-h100-sr006-0
logging_strategy = steps
logging_first_step = False
logging_steps = 100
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
eval_steps = 1000
dataloader_num_workers = 0
dataloader_prefetch_factor = None
past_index = -1
run_name = Qwen2.5-0.5B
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
report_to = ['tensorboard']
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
| RUPOR prose             | 21999      | 0.722         | 0.729           | 0.734     | 0.71   | 0.257 | 0.29  |
| RUPOR poetry            | 13413      | 0.687         | 0.794           | 0.886     | 0.561  | 0.072 | 0.439 |
| multiged-2023 (en)      | 6122       | 0.767         | 0.731           | 0.709     | 0.834  | 0.342 | 0.166 |
| JFLEG (en)              | 5873       | 0.737         | 0.69            | 0.663     | 0.83   | 0.423 | 0.17  |
| rlc-toloka (ru)         | 5096       | 0.659         | 0.737           | 0.8       | 0.56   | 0.14  | 0.44  |
| SAGE MultidomainGold    | 2347       | 0.773         | 0.821           | 0.857     | 0.704  | 0.117 | 0.296 |
| CoLa                    | 1918       | 0.663         | 0.743           | 0.809     | 0.561  | 0.132 | 0.439 |
| RuCoLa                  | 1574       | 0.24          | 0.403           | 0.737     | 0.143  | 0.051 | 0.857 |
| SAGE RUSpellRU          | 1302       | 0.876         | 0.9             | 0.917     | 0.839  | 0.076 | 0.161 |
| SAGE MedSpellchecker    | 345        | 0.936         | 0.933           | 0.931     | 0.942  | 0.07  | 0.058 |
| SAGE GitHubTypoCorpusRu | 339        | 0.693         | 0.779           | 0.848     | 0.586  | 0.105 | 0.414 |

Run 2:

| Domain                  | Population | F<sub>1</sub> | F<sub>0.5</sub> | Precision | Recall | FPR   | FNR   |
|-------------------------|------------|---------------|-----------------|-----------|--------|-------|-------|
| RUPOR prose             | 21999      | 0.724         | 0.737           | 0.746     | 0.704  | 0.24  | 0.296 |
| RUPOR poetry            | 13413      | 0.687         | 0.796           | 0.89      | 0.56   | 0.069 | 0.44  |
| multiged-2023 (en)      | 6122       | 0.764         | 0.728           | 0.706     | 0.833  | 0.346 | 0.167 |
| JFLEG (en)              | 5873       | 0.733         | 0.692           | 0.667     | 0.815  | 0.407 | 0.185 |
| rlc-toloka (ru)         | 5096       | 0.636         | 0.714           | 0.778     | 0.538  | 0.154 | 0.462 |
| SAGE MultidomainGold    | 2347       | 0.76          | 0.808           | 0.843     | 0.693  | 0.129 | 0.307 |
| CoLa                    | 1918       | 0.671         | 0.754           | 0.823     | 0.566  | 0.122 | 0.434 |
| RuCoLa                  | 1574       | 0.274         | 0.447           | 0.774     | 0.166  | 0.049 | 0.834 |
| SAGE RUSpellRU          | 1302       | 0.872         | 0.895           | 0.91      | 0.838  | 0.083 | 0.162 |
| SAGE MedSpellchecker    | 345        | 0.926         | 0.935           | 0.94      | 0.913  | 0.058 | 0.087 |
| SAGE GitHubTypoCorpusRu | 339        | 0.674         | 0.752           | 0.816     | 0.574  | 0.13  | 0.426 |

Run 3:

| Domain                  | Population | F<sub>1</sub> | F<sub>0.5</sub> | Precision | Recall | FPR   | FNR   |
|-------------------------|------------|---------------|-----------------|-----------|--------|-------|-------|
| RUPOR prose             | 21999      | 0.728         | 0.739           | 0.747     | 0.71   | 0.24  | 0.29  |
| RUPOR poetry            | 13413      | 0.701         | 0.796           | 0.874     | 0.586  | 0.084 | 0.414 |
| multiged-2023 (en)      | 6122       | 0.763         | 0.714           | 0.686     | 0.859  | 0.394 | 0.141 |
| JFLEG (en)              | 5873       | 0.719         | 0.664           | 0.632     | 0.833  | 0.485 | 0.167 |
| rlc-toloka (ru)         | 5096       | 0.628         | 0.692           | 0.743     | 0.543  | 0.188 | 0.457 |
| SAGE MultidomainGold    | 2347       | 0.756         | 0.79            | 0.815     | 0.706  | 0.16  | 0.294 |
| CoLa                    | 1918       | 0.694         | 0.758           | 0.806     | 0.61   | 0.146 | 0.39  |
| RuCoLa                  | 1574       | 0.248         | 0.404           | 0.694     | 0.151  | 0.066 | 0.849 |
| SAGE RUSpellRU          | 1302       | 0.872         | 0.887           | 0.898     | 0.847  | 0.097 | 0.153 |
| SAGE MedSpellchecker    | 345        | 0.935         | 0.942           | 0.946     | 0.924  | 0.052 | 0.076 |
| SAGE GitHubTypoCorpusRu | 339        | 0.693         | 0.759           | 0.81      | 0.605  | 0.142 | 0.395 |



## Final results

Confidence Intervals for confidence_level=0.95:

| Domain                  | F<sub>0.5</sub> | Confidence Interval 95.0%              |
|-------------------------|-----------------|----------------------------------------|
| RUPOR prose             | 0.74 ± 0.01     | 0.7246209866142184, 0.7460196214094144 |
| RUPOR poetry            | 0.8 ± 0.0       | 0.7933079592474549, 0.7973366727967143 |
| multiged-2023 (en)      | 0.72 ± 0.02     | 0.7064681882963978, 0.7429991748146844 |
| JFLEG (en)              | 0.68 ± 0.03     | 0.6502827391470503, 0.7138458551826545 |
| rlc-toloka (ru)         | 0.71 ± 0.05     | 0.6691124696687987, 0.7594430730363606 |
| SAGE MultidomainGold    | 0.81 ± 0.03     | 0.7748877132246688, 0.8380750306923452 |
| CoLa                    | 0.75 ± 0.02     | 0.7365636634656911, 0.76696419609115   |
| RuCoLa                  | 0.42 ± 0.05     | 0.3665000531846135, 0.4691513537340036 |
| SAGE RUSpellRU          | 0.89 ± 0.01     | 0.8806131780349009, 0.9071423914156693 |
| SAGE MedSpellchecker    | 0.94 ± 0.01     | 0.9269760850197905, 0.9461216889723424 |
| SAGE GitHubTypoCorpusRu | 0.76 ± 0.03     | 0.735328938148424, 0.7910908224813946  |



Total train time: 2633.738787174225 sec
Total test time: 98.63176608085632 sec
