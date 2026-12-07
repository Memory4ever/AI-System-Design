# Automatic Pruning Discovery for Large Language Models

## Abstract
> Large language models (LLMs) have achieved remarkable performance on a wide range of tasks, hindering real-world deployment due to their massive size. Existing pruning methods (e.g., Wanda) tailored for LLMs rely heavily on manual design pruning algorithms, thereby leading to *huge labor costs* and *requires expert knowledge*. Furthermore, we are the first to identify the serious *outlier value issue* behind dramatic performance degradation under high pruning ratios that are caused by uniform sparsity, raising an additional concern about how to design adaptive pruning sparsity ideal for LLMs. Can LLMs prune by themselves? In this work, we introduce an affirmative answer by proposing a novel pruning method called *AutoPrune*, which first overcomes expert knowledge limits by leveraging LLMs to design optimal pruning algorithm for themselves automatically without any expert knowledge. Specifically, to mitigate the black-box nature of LLMs, we propose a Graph-driven Chain-of-Thought (GCoT) to optimize prompts, significantly enhancing the reasoning process in learning the pruning algorithm and enabling us to generate pruning algorithms with superior performance and interpretability in the next generation. Finally, grounded in insights of outlier value issue, we introduce Skew-aware Dynamic Sparsity Allocation (SDSA) to overcome the outlier value issue, mitigating performance degradation under high pruning ratios. We conduct extensive experiments on mainstream LLMs benchmarks, demonstrating the superiority of AutoPrune, which consistently excels state-of-the-art competitors. 

> [!TIP]
> Includes PyTorch 2.7 re-implementations of **SparseGPT**, **Wanda**, **Magnitude**, and **Wanda_owl Pruning**.

---

## ✅ Supported
+ Models: Any HF causal LM with standard linear layers (LLaMA, Mistral, Qwen, OPT, etc.).

+ Sparsity types: unstructured, N:M.

+ Dynamic sparsity allocation

---

## 📦 Installation

### Create anaconda environment
```bash
conda create -n autoprune python=3.10
conda activate autoprune
```

### Install lm-eval
```bash
git clone https://github.com/EleutherAI/lm-evaluation-harness.git
cd lm-evaluation-harness
git checkout 69331951808c5e97899cb04f4b879431d7b6f739
pip install -e .
```

### Install requirements
```bash
pip install -r requirements.txt
```

---

## 🚀 Quick Start

### Run AutoPrune without Skew
```bash
chmod +x ./scripts/prune_auto.sh
./scripts/prune_auto.sh
```

### Run AutoPrune with Skew
```bash
chmod +x ./scripts/prune_skew_auto.sh
./scripts/prune_skew_auto.sh
```

### Run Wanda
```bash
chmod +x ./scripts/prune_wanda.sh
./scripts/prune_wanda.sh
```

### Run Magnitude
```bash
chmod +x ./scripts/prune_magnitude.sh
./scripts/prune_magnitude.sh
```

### Run SparseGPT
```bash
chmod +x ./scripts/prune_sparse.sh
./scripts/prune_sparse.sh
```

### Run Wanda with Skew
```bash
chmod +x ./scripts/prune_skew_wanda.sh
./scripts/prune_skew_wanda.sh
```

### Run SparseGPT with Skew
```bash
chmod +x ./scripts/prune_skew_wanda.sh
./scripts/prune_skew_wanda.sh
```

### Run Wanda OWL
```bash
chmod +x ./scripts/prune_wanda_owl.sh
./scripts/prune_wanda_owl.sh
```

### Run MMLU
```bash
chmod +x ./scripts/run_mmlu.sh
./scripts/run_mmlu.sh
```

### Run 7 zero-shot tasks
```bash
chmod +x ./scripts/eval_zero_shot.sh
./scripts/eval_zero_shot.sh
```

## ⚙️ More Options

### Save pruned model
```bash
#!/bin/bash
python -u prune/prune.py \
    --sparsity_ratio 0.5 \
    --model [model_path] \
    --cache [cache_dir] \
    --dataset wikitext2 \
    --save \
    --save_dir [save_dir] \
    --path [dataset_path] > logs/prune.log 2>&1
```

### Structured Pruning
```bash
#!/bin/bash
python -u prune/prune.py \
    --sparsity_ratio 0.5 \
    --model [model_path] \
    --cache [cache_dir] \
    --dataset wikitext2 \
    --prune_n 2 \
    --prune_m 4 \
    --path [dataset_path] > logs/prune.log 2>&1
```

### Load LoRA Adapter
```bash
#!/bin/bash
python -u prune/prune.py \
    --sparsity_ratio 0.5 \
    --model [model_path] \
    --cache [cache_dir] \
    --dataset wikitext2 \
    --lora \
    --lora_weights [adapter_path] \
    --path [dataset_path] > logs/prune.log 2>&1
```

### CPU store
For SparseGPT, you can optionally store H_diag in RAM instead of VRAM. This saves VRAM, but significantly slows down the pruning process.
```bash
#!/bin/bash
python -u prune/prune_sparse.py \
    --sparsity_ratio 0.7 \
    --model [model_path] \
    --cache [cache_dir] \
    --dataset wikitext2 \
    --cpu_store \
    --path [dataset_path]> logs/prune_sparse.log 2>&1
```

> [!NOTE] 
> For SparseGPT, sometimes you need to increase damping or it will lead to a failure in cholesky decomposition.

## Citation
If you find our paper useful, you can consider citing our work:
```
@article{kang2026automatic
  title={Automatic Pruning Discovery for Large Language Models},
  author={Haidong Kang and Lihong Lin and Enneng Yang and Hong-Ning Dai and Hao Wang},
  journal={Forty-third International Conference on Machine Learning},
  year={2026}
}
```
