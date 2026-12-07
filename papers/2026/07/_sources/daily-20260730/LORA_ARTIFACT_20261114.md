# 25583 具名 artifact necessary snapshot

Pin: ff925d5af863f5f8f178c1d771a63d1c27899b0f; observed 2026-11-15. Source https://github.com/mahendrarathore1742/efficient_peft_small_models 。Static excerpts only; no execution.

## Configuration

```text
from transformers import (
    AutoTokenizer, AutoModelForSeq2SeqLM,
    Seq2SeqTrainer, Seq2SeqTrainingArguments,
    DataCollatorForSeq2Seq, BitsAndBytesConfig,
)
from peft import LoraConfig, get_peft_model, TaskType, prepare_model_for_kbit_training

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
HAS_CUDA = DEVICE == "cuda"
BASE_MODEL = "t5-small"
    Seq2SeqTrainer, Seq2SeqTrainingArguments,
    DataCollatorForSeq2Seq, BitsAndBytesConfig,
)
from peft import LoraConfig, get_peft_model, TaskType, prepare_model_for_kbit_training

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
HAS_CUDA = DEVICE == "cuda"
BASE_MODEL = "t5-small"

print("Device:", DEVICE)
GEN_EVAL_N = 500    # examples for accuracy scoring
EPOCHS     = 3
GEN_BATCH  = 32
SEED       = 42

torch.manual_seed(SEED)
np.random.seed(SEED)
RESULTS = []
print("Config loaded. TRAIN_N=%d, EPOCHS=%d" % (TRAIN_N, EPOCHS))

GEN_BATCH  = 32
SEED       = 42

torch.manual_seed(SEED)
np.random.seed(SEED)
RESULTS = []
print("Config loaded. TRAIN_N=%d, EPOCHS=%d" % (TRAIN_N, EPOCHS))

# %% [code] {"id":"OtRmHOy4-8-K"}

SEED       = 42

torch.manual_seed(SEED)
np.random.seed(SEED)
RESULTS = []
print("Config loaded. TRAIN_N=%d, EPOCHS=%d" % (TRAIN_N, EPOCHS))

# %% [code] {"id":"OtRmHOy4-8-K"}


        quant = None

    if quant == "8bit":
        bnb = BitsAndBytesConfig(load_in_8bit=True)
    elif quant == "4bit":
        bnb = BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_quant_type="nf4",
            bnb_4bit_compute_dtype=torch.float16,
            bnb_4bit_use_double_quant=True,
    if quant == "8bit":
        bnb = BitsAndBytesConfig(load_in_8bit=True)
    elif quant == "4bit":
        bnb = BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_quant_type="nf4",
            bnb_4bit_compute_dtype=torch.float16,
            bnb_4bit_use_double_quant=True,
        )

    if bnb is not None:
        model = prepare_model_for_kbit_training(model)

    lora_cfg = LoraConfig(
        r=cfg.get("r", 8),
        lora_alpha=cfg.get("alpha", 16),
        target_modules=cfg.get("target_modules", ["q", "v"]),
        lora_dropout=cfg.get("dropout", 0.1),
        bias="none",
        task_type=TaskType.SEQ_2_SEQ_LM,

    lora_cfg = LoraConfig(
        r=cfg.get("r", 8),
        lora_alpha=cfg.get("alpha", 16),
        target_modules=cfg.get("target_modules", ["q", "v"]),
        lora_dropout=cfg.get("dropout", 0.1),
        bias="none",
        task_type=TaskType.SEQ_2_SEQ_LM,
    )
    model = get_peft_model(model, lora_cfg)
    lora_cfg = LoraConfig(
        r=cfg.get("r", 8),
        lora_alpha=cfg.get("alpha", 16),
        target_modules=cfg.get("target_modules", ["q", "v"]),
        lora_dropout=cfg.get("dropout", 0.1),
        bias="none",
        task_type=TaskType.SEQ_2_SEQ_LM,
    )
    model = get_peft_model(model, lora_cfg)
    if bnb is None and not getattr(model, "is_quantized", False):
            save_strategy="no",
            fp16=use_fp16,
            report_to="none",
            seed=SEED,
            predict_with_generate=False,
        )
        collator = DataCollatorForSeq2Seq(tokenizer, model=model, padding=True)
        trainer  = Seq2SeqTrainer(
            model=model, args=args,
            train_dataset=tr, eval_dataset=ev,
        "quant":           cfg.get("quant"),
        "r":               cfg.get("r"),
        "alpha":           cfg.get("alpha"),
        "target_modules":  ",".join(cfg.get("target_modules", []))
                           if cfg["mode"] == "lora" else "",
        "trainable_params": trainable,
        "total_params":     total,
        "trainable_pct":    round(100 * trainable / total, 4),
        "train_time_s":     round(train_time, 1),
        "peak_mem_gb":      round(peak_mem_gb, 3) if not math.isnan(peak_mem_gb) else None,
baseline_cfgs = [
    {"name": "zeroshot", "mode": "zeroshot"},
    {"name": "full_ft",  "mode": "full"},
    {"name": "lora_r8",  "mode": "lora", "r": 8, "alpha": 16,
     "target_modules": ["q", "v"]},
]
for cfg in baseline_cfgs:
    run_experiment(cfg)

print("\n--- Baseline results so far ---")
    {"name": "zeroshot", "mode": "zeroshot"},
    {"name": "full_ft",  "mode": "full"},
    {"name": "lora_r8",  "mode": "lora", "r": 8, "alpha": 16,
     "target_modules": ["q", "v"]},
]
for cfg in baseline_cfgs:
    run_experiment(cfg)

print("\n--- Baseline results so far ---")
print(pd.DataFrame(RESULTS)[["name","exact_match","exec_acc",
# %% [code] {"id":"SStW7LRT-WDI","outputId":"6e663b33-34be-47b2-d396-fcd2e0ec8d81","execution":{"iopub.status.busy":"2026-07-24T06:22:10.144319Z","iopub.execute_input":"2026-07-24T06:22:10.144663Z","iopub.status.idle":"2026-07-24T06:43:09.962426Z","shell.execute_reply.started":"2026-07-24T06:22:10.144626Z","shell.execute_reply":"2026-07-24T06:43:09.961272Z"}}
# Rank sweep (r=8 already done in baselines)
rank_cfgs = [
    {"name": f"lora_r{r}", "mode": "lora",
     "r": r, "alpha": 2*r, "target_modules": ["q", "v"]}
    for r in [2, 4, 16, 32]
]

# Target module sweep (fixed r=8)
module_cfgs = [
# Rank sweep (r=8 already done in baselines)
rank_cfgs = [
    {"name": f"lora_r{r}", "mode": "lora",
     "r": r, "alpha": 2*r, "target_modules": ["q", "v"]}
    for r in [2, 4, 16, 32]
]

# Target module sweep (fixed r=8)
module_cfgs = [
    {"name": "lora_qkvo",  "mode": "lora", "r": 8, "alpha": 16,
# Target module sweep (fixed r=8)
module_cfgs = [
    {"name": "lora_qkvo",  "mode": "lora", "r": 8, "alpha": 16,
     "target_modules": ["q", "k", "v", "o"]},
    {"name": "lora_qv_ffn", "mode": "lora", "r": 8, "alpha": 16,
     "target_modules": ["q", "v", "wi", "wo"]},
]

quant_cfgs = [
    {"name": "qlora_int8", "mode": "lora", "r": 8, "alpha": 16,
    {"name": "lora_qkvo",  "mode": "lora", "r": 8, "alpha": 16,
     "target_modules": ["q", "k", "v", "o"]},
    {"name": "lora_qv_ffn", "mode": "lora", "r": 8, "alpha": 16,
     "target_modules": ["q", "v", "wi", "wo"]},
]

quant_cfgs = [
    {"name": "qlora_int8", "mode": "lora", "r": 8, "alpha": 16,
     "target_modules": ["q", "v"], "quant": "8bit"},
    {"name": "qlora_nf4",  "mode": "lora", "r": 8, "alpha": 16,

quant_cfgs = [
    {"name": "qlora_int8", "mode": "lora", "r": 8, "alpha": 16,
     "target_modules": ["q", "v"], "quant": "8bit"},
    {"name": "qlora_nf4",  "mode": "lora", "r": 8, "alpha": 16,
     "target_modules": ["q", "v"], "quant": "4bit"},
]
for cfg in quant_cfgs:
    run_experiment(cfg)

    {"name": "qlora_int8", "mode": "lora", "r": 8, "alpha": 16,
     "target_modules": ["q", "v"], "quant": "8bit"},
    {"name": "qlora_nf4",  "mode": "lora", "r": 8, "alpha": 16,
     "target_modules": ["q", "v"], "quant": "4bit"},
]
for cfg in quant_cfgs:
    run_experiment(cfg)

df = pd.DataFrame(RESULTS)
df.to_csv("results.csv", index=False)

```
## seed 1.csv

Source https://raw.githubusercontent.com/mahendrarathore1742/efficient_peft_small_models/ff925d5af863f5f8f178c1d771a63d1c27899b0f/seed%201.csv

```csv
name,mode,quant,r,alpha,target_modules,trainable_params,total_params,trainable_pct,train_time_s,peak_mem_gb,exact_match,exec_acc,gen_time_s,exec_scored,n_eval,latency_ms_p50,latency_ms_mean,throughput_tok_s
zeroshot,zeroshot,,,,,60506624,60506624,100.0,0.0,,0.0,0.0,42.2,,,,,
full_ft,full,,,,,60506624,60506624,100.0,229.6,2.31,0.712,0.84,19.0,,,,,
lora_r8,lora,,8.0,16.0,"q,v",344064,60850688,0.445,195.0,1.59,0.534,0.72,17.5,,,,,
lora_r2,lora,,2.0,4.0,"q,v",73728,60580352,0.122,202.5,1.59,0.386,0.56,17.2,,,,,
lora_r4,lora,,4.0,8.0,"q,v",147456,60654080,0.243,184.3,1.59,0.458,0.64,17.8,,,,,
lora_r16,lora,,16.0,32.0,"q,v",589824,61096448,0.965,187.1,1.6,0.596,0.8,17.9,,,,,
lora_r32,lora,,32.0,64.0,"q,v",1179648,61686272,1.912,189.8,1.61,0.604,0.8,18.0,,,,,
lora_qkvo,lora,,8.0,16.0,"q,k,v,o",589824,61096448,0.965,239.9,1.69,0.592,0.76,19.7,,,,,
lora_qv_ffn,lora,,8.0,16.0,"q,v,wi,wo",786432,61293056,1.283,228.1,1.74,0.586,0.8,18.8,,,,,
qlora_int8,lora,8bit,8.0,16.0,"q,v",294912,60801536,0.485,595.3,0.604,0.528,0.72,77.87498211860657,25.0,500.0,921.391487121582,1009.927806854248,22.932332234854915
qlora_nf4,lora,4bit,8.0,16.0,"q,v",294912,45072896,0.6543,441.8,0.599,0.532,0.76,53.08908176422119,25.0,500.0,613.7104034423828,681.0327482223511,34.41831550859145
```

## seed 2.csv

Source https://raw.githubusercontent.com/mahendrarathore1742/efficient_peft_small_models/ff925d5af863f5f8f178c1d771a63d1c27899b0f/seed%202.csv

```csv
name,mode,quant,r,alpha,target_modules,trainable_params,total_params,trainable_pct,train_time_s,peak_mem_gb,exact_match,exec_acc,exec_scored,n_eval,gen_time_s,latency_ms_p50,latency_ms_mean,throughput_tok_s
zeroshot,zeroshot,,,,,60506624,60506624,100.0,0.0,,0.0,0.0,25,500,34.91727805137634,459.11872386932373,533.1261587142944,108.5671731801445
full_ft,full,,,,,60506624,60506624,100.0,268.7,2.799,0.7,0.88,25,500,15.85352087020874,196.5399980545044,216.51071548461914,108.53966256311888
lora_r8,lora,,8.0,16.0,"q,v",294912,60801536,0.485,230.6,2.048,0.45,0.72,25,500,16.687062740325928,250.0706911087036,268.8243579864502,85.92971326342507
qlora_int8,lora,8bit,8.0,16.0,"q,v",294912,60801536,0.485,592.3,0.604,0.538,0.76,25,500,79.45985341072083,911.8543863296509,989.1637897491455,23.17108676795839
qlora_nf4,lora,4bit,8.0,16.0,"q,v",294912,45072896,0.6543,442.6,0.599,0.508,0.76,25,500,56.05623769760132,634.1748237609863,697.1133756637573,34.25554699371911
lora_r2,lora,,2.0,4.0,"q,v",73728,60580352,0.1217,229.5,2.044,0.278,0.48,25,500,16.66667866706848,246.7581033706665,263.93025398254395,84.41624127514224
lora_r4,lora,,4.0,8.0,"q,v",147456,60654080,0.2431,229.7,2.045,0.386,0.56,25,500,17.176432371139526,249.55594539642334,257.2461414337158,83.49979471134154
lora_r16,lora,,16.0,32.0,"q,v",589824,61096448,0.9654,230.5,2.053,0.552,0.76,25,500,17.087396144866943,251.52981281280518,282.8206396102905,83.30367978965126
lora_r32,lora,,32.0,64.0,"q,v",1179648,61686272,1.9123,231.0,2.064,0.58,0.76,25,500,17.123741149902344,245.99134922027588,275.5162286758423,85.43961316956
lora_qkvo,lora,,8.0,16.0,"q,k,v,o",589824,61096448,0.9654,271.1,2.199,0.506,0.76,25,500,18.560130834579468,301.9373416900635,325.3504419326782,70.6930037143124
lora_qv_ffn,lora,,8.0,16.0,"q,v,wi,wo",786432,61293056,1.2831,266.9,2.291,0.56,0.76,25,500,18.165459156036377,291.2851572036743,312.32994556427,74.34445633462924
qlora_int8,lora,8bit,8.0,16.0,"q,v",294912,60801536,0.485,592.0,0.604,0.538,0.76,25,500,79.08383822441101,885.3278160095215,968.2357025146484,23.671921971554486
qlora_nf4,lora,4bit,8.0,16.0,"q,v",294912,45072896,0.6543,441.3,0.599,0.508,0.76,25,500,56.07431626319885,619.9249029159546,693.7550020217896,34.42137343933698
```

## seed 3.csv

Source https://raw.githubusercontent.com/mahendrarathore1742/efficient_peft_small_models/ff925d5af863f5f8f178c1d771a63d1c27899b0f/seed%203.csv

```csv
name,mode,quant,r,alpha,target_modules,trainable_params,total_params,trainable_pct,train_time_s,peak_mem_gb,exact_match,exec_acc,exec_scored,n_eval,gen_time_s,latency_ms_p50,latency_ms_mean,throughput_tok_s
zeroshot,zeroshot,,,,,60506624,60506624,100.0,0.0,,0.0,0.0,25,500,36.221333265304565,472.78547286987305,549.5343160629272,105.32554256970579
full_ft,full,,,,,60506624,60506624,100.0,272.9,2.798,0.698,0.84,25,500,15.976040840148926,208.30678939819336,227.7475357055664,104.41386303623038
lora_r8,lora,,8.0,16.0,"q,v",294912,60801536,0.485,227.7,2.048,0.49,0.72,25,500,17.292412757873535,264.04011249542236,279.5885181427002,81.11921101289386
lora_r2,lora,,2.0,4.0,"q,v",73728,60580352,0.1217,227.9,2.044,0.276,0.44,25,500,18.92127752304077,260.1221799850464,262.5153160095215,80.22389062905629
lora_r4,lora,,4.0,8.0,"q,v",147456,60654080,0.2431,228.1,2.045,0.388,0.56,25,500,17.444238662719727,267.56536960601807,278.9855146408081,79.64571217472741
lora_r16,lora,,16.0,32.0,"q,v",589824,61096448,0.9654,228.9,2.053,0.524,0.8,25,500,17.83710789680481,256.1073303222656,286.6113471984863,81.57388124556248
lora_r32,lora,,32.0,64.0,"q,v",1179648,61686272,1.9123,229.5,2.064,0.582,0.72,25,500,17.766439199447632,262.1685266494751,289.08050537109375,81.084679058209
lora_qkvo,lora,,8.0,16.0,"q,k,v,o",589824,61096448,0.9654,268.1,2.199,0.518,0.76,25,500,19.29596781730652,312.8904104232788,330.5995273590088,68.3606542953642
lora_qv_ffn,lora,,8.0,16.0,"q,v,wi,wo",786432,61293056,1.2831,263.7,2.291,0.536,0.76,25,500,18.829107999801636,295.46594619750977,324.89112854003906,71.03918196755458
qlora_int8,lora,8bit,8.0,16.0,"q,v",294912,60801536,0.485,593.7,0.604,0.538,0.72,25,500,78.49056839942932,911.5169048309326,1021.9737958908081,23.17084850434861
qlora_nf4,lora,4bit,8.0,16.0,"q,v",294912,45072896,0.6543,440.4,0.599,0.536,0.68,25,500,53.722293853759766,635.732889175415,691.4069509506226,33.52584171757252
```
