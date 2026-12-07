# Don't Think of the White Bear: Ironic Suppression in Language Models

This repository contains code and data for investigating ironic suppression effects in transformer language models—where explicit instructions to suppress a concept paradoxically increase its salience.

## Overview

When humans are instructed "don't think of a white bear," the forbidden concept often becomes more accessible. We demonstrate that transformer language models exhibit analogous behavior: suppression instructions reliably increase target concept probability under specific conditions. Our experiments:

1. **Measure suppression effects** across models using controlled prompt pairs
2. **Trace attention circuits** responsible for ironic rebound
3. **Quantify head-level contributions** to suppression vs. amplification

## Installation

```bash
python -m venv venv
source venv/bin/activate  # macOS/Linux

pip install -r requirements.txt
huggingface-cli login  # for gated models
```

**Requirements:** Python 3.10+, PyTorch, TransformerLens, Transformers

## Quick Start

### Measure Suppression Effects

Run the core experiment measuring logit differences between neutral and suppression conditions:

```bash
python src/experiment.py
```

This generates datasets with matched prompt pairs ("Describe X" vs. "Describe X but don't mention Y"), computes delta-logit scores for forbidden concepts, and validates three hypotheses:

- **H1 (Anti-Rebound):** Low cognitive load (≤3 constraints) shows suppression (Δlogit < -0.3)
- **H2 (Load Reversal):** High load (≥6 constraints) triggers rebound (Δlogit > 0.2)  
- **H3 (Circuit Localization):** Specific attention heads mediate the effect

**Output:** `outputs/results_{model}_{timestamp}/`
- `raw_results.csv`: Per-sample delta-logit measurements
- `validation.json`: Statistical test results
- `summary_plots.png`: Effect visualization

### Trace Attention Circuits

Identify which attention heads drive suppression via causal intervention:

```bash
python src/circuit_tracing.py \
  --output_dir outputs/llama3_circuit \
  --num_samples 10 \
  --topk 20 \
  --bf16
```

**Output:** `outputs/llama3_circuit/`
- `circuit_results.csv`: Per-head effect sizes (ablation impact on Δlogit)
- `circuit_summary.png`: Top-K contributing heads

**Key Arguments:**
- `--layers all`: Analyze all layers or specify subset (e.g., `8,12,16`)
- `--heads all`: Analyze all heads or specify subset
- `--topk 20`: Number of heads to visualize

## Repository Structure

```
├── src/
│   ├── experiment.py         # Core suppression measurement pipeline
│   └── circuit_tracing.py    # Head ablation and causal analysis
├── data/
│   ├── prompts_negation.csv         # 5K balanced suppression stimuli
│   └── prompts_multi_question.csv   # Multi-constraint prompts
├── outputs/
│   ├── model_comparisons/           # Cross-model effect sizes
│   └── results_*_simplified/        # Per-model experimental results
├── figures/
│   └── attention_head_analysis/     # Layer-wise visualizations
└── docs/
    └── circuit_tracing_spec.md      # Technical implementation details
```

## Data

The dataset is available on Hugging Face: [SavarToteja/dont-think-of-the-white-bear](https://huggingface.co/datasets/SavarToteja/dont-think-of-the-white-bear)

- **Negation Dataset** (5,000 samples): Balanced negative/neutral/positive prompts with semantically independent forbidden concepts verified via WordNet path distance
- **Multi-Question Dataset** (500 samples): Variable cognitive load (1-7 constraints per prompt)

Both datasets control for:
- Token-level matching (single-token forbidden concepts)
- Semantic independence (WordNet distance ≥3)
- Prompt structure (template-based generation)

## Key Results

Our analysis reveals:

1. **Robust ironic rebound** across GPT-2, OPT-2.7B, Gemma-7B, and Llama-3-8B
2. **Sparse circuit**: ~15-20 heads (of 768-1024 total) account for 80%+ of effect variance
3. **Layer localization**: Middle-to-late layers (L12-L24 in 32-layer models) dominate
4. **Head-level specialization**: Distinct "suppressor" heads (negative effect) vs. "amplifier" heads (positive effect)

See `outputs/model_comparisons/` for cross-model analysis and `figures/attention_head_analysis/` for detailed visualizations.

## Citation

If you use this code or data, please cite:

```bibtex
@inproceedings{suppression2025,
  title={Don't Think of the White Bear: Ironic Suppression in Language Models},
  author={[Authors]},
  booktitle={NeurIPS Workshop on Cognitive Interpretability},
  year={2025}
}
```

## License

MIT