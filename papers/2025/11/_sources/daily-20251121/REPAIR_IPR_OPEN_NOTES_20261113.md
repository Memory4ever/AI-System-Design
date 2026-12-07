# Open Source Notes

This repository intentionally ships source code, configuration templates, and
small project-page assets only. The following artifacts are required for full
training or evaluation but must not be committed:

- VLM base model, for example `models/Qwen3-VL-8B-Instruct/`.
- Latent action checkpoints under `artifacts/latent_action/`.
- V-JEPA encoder, predictor, reward-head, and frame-decoder checkpoints under
  `artifacts/latent_world_model/`.
- DQN teacher checkpoints under `artifacts/dqn_models/`, if used.
- Game ROMs, emulator integration files, prompt corpora, collected gameplay
  videos, replay buffers, TensorBoard logs, and generated evaluation results.

Recommended local layout:

```text
data/gameplay/
models/Qwen3-VL-8B-Instruct/
prompts_nl/
selected_games.txt
artifacts/
```

The V-JEPA2 code under `src/ipr/latent_world_model/vjepa2_core/` is a minimized vendor
copy kept because the original training and evaluation scripts depend on its
module layout. Avoid adding unrelated upstream examples, CI files, notebooks,
large sample datasets, or model-cache directories back into this tree.

