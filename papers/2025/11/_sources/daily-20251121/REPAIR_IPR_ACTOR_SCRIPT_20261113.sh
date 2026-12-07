#!/usr/bin/env bash
set -euo pipefail

export PYTHONPATH="src:src/ipr/actor_rl:src/ipr/latent_world_model/vjepa2_core:${PYTHONPATH:-}"

torchrun --nproc_per_node "${NPROC_PER_NODE:-1}" src/ipr/actor_rl/train.py \
  --model_path "${MODEL_PATH:-models/Qwen3-VL-8B-Instruct}" \
  --prompts_dir "${PROMPTS_DIR:-prompts_nl}" \
  --back_file "${BACK_FILE:-selected_games.txt}" \
  --deepspeed_config_path "${DEEPSPEED_CONFIG:-src/ipr/actor_rl/deepspeed_config.json}" \
  --checkpoint_dir "${CHECKPOINT_DIR:-artifacts/actor_rl/checkpoints}" \
  --log_dir "${LOG_DIR:-artifacts/actor_rl/logs}"

