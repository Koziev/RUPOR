Base model: `sberbank-ai/rugpt3medium_based_on_gpt2`
Trainable parameters: 355873792


TrainingArguments:
output_dir = /home/jovyan/polygon/text_generator/tmp/ged3-rugpt3medium
overwrite_output_dir = True
do_train = True
do_eval = True
do_predict = False
eval_strategy = steps
prediction_loss_only = False
per_device_train_batch_size = 32
per_device_eval_batch_size = 64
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
logging_dir = /home/jovyan/polygon/text_generator/tmp/ged3-rugpt3medium/runs/Feb11_20-46-44_inkoziev-poetry-h100-0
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
run_name = rugpt3medium_based_on_gpt2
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
| RUPOR prose             | 21999      | 0.639         | 0.754           | 0.856     | 0.51   | 0.086 | 0.49  |
| RUPOR poetry            | 13413      | 0.357         | 0.571           | 0.949     | 0.22   | 0.012 | 0.78  |
| multiged-2023 (en)      | 6122       | 0.352         | 0.523           | 0.773     | 0.228  | 0.067 | 0.772 |
| JFLEG (en)              | 5873       | 0.455         | 0.626           | 0.836     | 0.313  | 0.062 | 0.687 |
| rlc-toloka (ru)         | 5096       | 0.588         | 0.749           | 0.917     | 0.432  | 0.039 | 0.568 |
| SAGE MultidomainGold    | 2347       | 0.658         | 0.815           | 0.97      | 0.498  | 0.016 | 0.502 |
| CoLa                    | 1918       | 0.092         | 0.182           | 0.518     | 0.051  | 0.047 | 0.949 |
| RuCoLa                  | 1574       | 0.054         | 0.124           | 0.846     | 0.028  | 0.005 | 0.972 |
| SAGE RUSpellRU          | 1302       | 0.779         | 0.89            | 0.983     | 0.644  | 0.011 | 0.356 |
| SAGE MedSpellchecker    | 345        | 0.787         | 0.894           | 0.983     | 0.657  | 0.012 | 0.343 |
| SAGE GitHubTypoCorpusRu | 339        | 0.541         | 0.721           | 0.925     | 0.383  | 0.031 | 0.617 |

Run 2:

| Domain                  | Population | F<sub>1</sub> | F<sub>0.5</sub> | Precision | Recall | FPR   | FNR   |
|-------------------------|------------|---------------|-----------------|-----------|--------|-------|-------|
| RUPOR prose             | 21999      | 0.679         | 0.774           | 0.854     | 0.563  | 0.096 | 0.437 |
| RUPOR poetry            | 13413      | 0.414         | 0.629           | 0.962     | 0.264  | 0.01  | 0.736 |
| multiged-2023 (en)      | 6122       | 0.469         | 0.627           | 0.809     | 0.331  | 0.078 | 0.669 |
| JFLEG (en)              | 5873       | 0.544         | 0.686           | 0.83      | 0.404  | 0.083 | 0.596 |
| rlc-toloka (ru)         | 5096       | 0.624         | 0.774           | 0.922     | 0.471  | 0.04  | 0.529 |
| SAGE MultidomainGold    | 2347       | 0.707         | 0.843           | 0.966     | 0.558  | 0.02  | 0.442 |
| CoLa                    | 1918       | 0.098         | 0.191           | 0.525     | 0.054  | 0.049 | 0.946 |
| RuCoLa                  | 1574       | 0.069         | 0.153           | 0.824     | 0.036  | 0.008 | 0.964 |
| SAGE RUSpellRU          | 1302       | 0.826         | 0.914           | 0.983     | 0.713  | 0.012 | 0.287 |
| SAGE MedSpellchecker    | 345        | 0.909         | 0.954           | 0.986     | 0.843  | 0.012 | 0.157 |
| SAGE GitHubTypoCorpusRu | 339        | 0.62          | 0.778           | 0.938     | 0.463  | 0.031 | 0.537 |

Run 3:

| Domain                  | Population | F<sub>1</sub> | F<sub>0.5</sub> | Precision | Recall | FPR   | FNR   |
|-------------------------|------------|---------------|-----------------|-----------|--------|-------|-------|
| RUPOR prose             | 21999      | 0.689         | 0.772           | 0.84      | 0.583  | 0.111 | 0.417 |
| RUPOR poetry            | 13413      | 0.434         | 0.645           | 0.956     | 0.28   | 0.013 | 0.72  |
| multiged-2023 (en)      | 6122       | 0.516         | 0.656           | 0.801     | 0.381  | 0.095 | 0.619 |
| JFLEG (en)              | 5873       | 0.585         | 0.704           | 0.815     | 0.456  | 0.104 | 0.544 |
| rlc-toloka (ru)         | 5096       | 0.635         | 0.781           | 0.922     | 0.484  | 0.041 | 0.516 |
| SAGE MultidomainGold    | 2347       | 0.729         | 0.854           | 0.963     | 0.587  | 0.022 | 0.413 |
| CoLa                    | 1918       | 0.104         | 0.2             | 0.524     | 0.057  | 0.052 | 0.943 |
| RuCoLa                  | 1574       | 0.087         | 0.188           | 0.818     | 0.046  | 0.01  | 0.954 |
| SAGE RUSpellRU          | 1302       | 0.84          | 0.921           | 0.985     | 0.732  | 0.011 | 0.268 |
| SAGE MedSpellchecker    | 345        | 0.919         | 0.959           | 0.987     | 0.86   | 0.012 | 0.14  |
| SAGE GitHubTypoCorpusRu | 339        | 0.634         | 0.792           | 0.951     | 0.475  | 0.025 | 0.525 |



## Final results

Confidence Intervals for confidence_level=0.95:

| Domain                  | F<sub>0.5</sub> | Confidence Interval 95.0%                |
|-------------------------|-----------------|------------------------------------------|
| RUPOR prose             | 0.77 ± 0.02     | 0.7437374811475947, 0.7897270983538314   |
| RUPOR poetry            | 0.61 ± 0.08     | 0.5353036221837129, 0.6944091236197723   |
| multiged-2023 (en)      | 0.6 ± 0.14      | 0.4596398013511013, 0.7445892836536544   |
| JFLEG (en)              | 0.67 ± 0.08     | 0.5893773676798904, 0.7549250348586167   |
| rlc-toloka (ru)         | 0.77 ± 0.03     | 0.7345586906277886, 0.8011660835749519   |
| SAGE MultidomainGold    | 0.84 ± 0.04     | 0.7970159903696694, 0.8773155525765299   |
| CoLa                    | 0.19 ± 0.02     | 0.17261636046910264, 0.20926374259248523 |
| RuCoLa                  | 0.15 ± 0.06     | 0.09007954013768832, 0.21962071719262455 |
| SAGE RUSpellRU          | 0.91 ± 0.03     | 0.8747285376520074, 0.9417726615741285   |
| SAGE MedSpellchecker    | 0.94 ± 0.07     | 0.8624357532942152, 1.0085535353665396   |
| SAGE GitHubTypoCorpusRu | 0.76 ± 0.08     | 0.6872054214858901, 0.8402076460288924   |



Total train time: 2290.168696165085 sec
Total test time: 83.02870082855225 sec
