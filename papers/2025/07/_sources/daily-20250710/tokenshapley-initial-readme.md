# TokenShapley

Implementation of "TokenShapley: Token Level Context Attribution with Shapley Value" (TikTok/Princeton, arXiv:2507.05261).

## Overview

TokenShapley provides token-level attribution for LLM generations, identifying which context tokens influenced each generated token. It uses Shapley values from cooperative game theory to provide principled, fair attributions.

Key features:
- **Token-level granularity**: Attribute to individual context tokens, not just sentences
- **Principled attribution**: Uses Shapley values for fair credit assignment
- **Efficient computation**: O(N²) algorithm via KNN-Shapley

## Installation

### Local (M4 Pro / Apple Silicon)
```bash
pip install -e ".[local]"
```

### Cloud (A100 / CUDA)
```bash
pip install -e ".[cloud]"
```

### Development
```bash
pip install -e ".[all]"
```

## Quick Start

```python
from tokenshapley.core import TokenShapley
from tokenshapley.models.local import create_local_model

# Load model
model = create_local_model()

# Create attributor
attributor = TokenShapley(model=model, k=1)

# Compute attribution
result = attributor.attribute(
    context="The Eiffel Tower is in Paris. It was built in 1889.",
    response="Paris"
)

# Get top attributed tokens
top_positions, top_scores = result.get_top_k_context(generated_idx=0, k=5)
```

## Reproducing Paper Results

### 1. Download datasets
```bash
python -m tokenshapley.scripts.download_datasets
```

### 2. Download models
```bash
# For local (M4 Pro)
python -m tokenshapley.scripts.download_models --local

# For cloud (A100)
python -m tokenshapley.scripts.download_models --cloud
```

### 3. Run experiments

#### Single experiment
```bash
python -m tokenshapley.experiments.run_single \
    --dataset kv_retrieval \
    --model local \
    --max-samples 100
```

#### Full reproduction
```bash
# Local (M4 Pro)
python -m tokenshapley.experiments.run_all --local

# Cloud (A100)
python -m tokenshapley.experiments.run_all --config experiments/configs/cloud.yaml
```

## Project Structure

```
tokenshapley/
├── core/
│   ├── datastore.py      # (prefix_embedding, token) storage
│   ├── shapley.py        # KNN-Shapley computation
│   └── attribution.py    # Main TokenShapley class
├── models/
│   ├── local.py          # MLX backend for Apple Silicon
│   └── cloud.py          # HuggingFace backend for CUDA
├── datasets/
│   ├── kv_retrieval.py   # KV Retrieval (synthetic)
│   ├── quotesum.py       # QuoteSum (news quotes)
│   ├── verifiability.py  # Verifiability-Granular
│   ├── natural_questions.py  # Natural Questions
│   └── cnn_dailymail.py  # CNN/DailyMail
├── evaluation/
│   ├── metrics.py        # Accuracy, P/R/F1, log prob drop
│   └── baselines.py      # HidSim, EmbSim, ContextCite
└── experiments/
    ├── run_single.py     # Single dataset experiment
    └── run_all.py        # Full reproduction
```

## Expected Results

From the paper (Llama-3.1-8B-Instruct):

| Dataset | TokenShapley | HidSim | EmbSim |
|---------|-------------|--------|--------|
| QuoteSum | 92.51% | 83.91% | 53.38% |
| Verifiability | 82.23% | 70.77% | 70.05% |
| KV Retrieval | 100% | 90.98% | 57.81% |
| Natural Questions (F1@5) | 0.417 | 0.178 | 0.094 |
| CNN/DailyMail (Log Prob Drop) | 1.01 | 0.72 | 0.46 |

## Algorithm

The core insight is modeling next-token prediction as a KNN game:

1. **Datastore**: For each context token z_t, store (h(prefix), z_t) where h is the hidden state
2. **Query**: Given hidden state h before generating ẑ, find similar prefixes
3. **Utility**: v(S) = 1 if KNN majority on subset S predicts ẑ correctly
4. **Shapley**: Use efficient O(N²) algorithm to compute fair contribution of each token

## Citation

```bibtex
@article{tokenshapley2024,
  title={TokenShapley: Token Level Context Attribution with Shapley Value},
  author={...},
  journal={arXiv preprint arXiv:2507.05261},
  year={2024}
}
```

## License

MIT
