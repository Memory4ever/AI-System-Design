# IPTQ-ViT / IPTQ++

Integer-only post-training quantization of the **non-linear** functions in vision
transformers, and of the vision encoder inside a vision-language model.

Official code for:

- [WACV2026] **IPTQ-ViT**: *Post-Training Quantization of Non-linear Functions for Integer-only
  Vision Transformers*, IEEE/CVF WACV 2026.
- [TBD] **IPTQ++**: *Integer-only Vision Encoders for On-Device Vision-Language Models*.

---

## Install

```bash
git clone --recurse-submodules https://github.com/gihwan-kim/IPTQ-ViT.git
cd IPTQ-ViT
conda create -n qmllm python=3.10 -y && conda activate qmllm
bash scripts/setup_mbq_env.sh
python scripts/setup_paths.py --data-root /path/to/datasets --verify
```

`lmms_eval` and `qmllm` are editable installs from the MBQ submodule and their order
matters, so they do not come out of `requirements.txt`. The ImageNet path and the
kernels need only `requirements.txt`.

Reference environment: Python 3.10.20, torch 2.1.2+cu121, transformers 4.45.0.

> **Every VLM entry point runs from `third_party/MBQ`.**
>
> ```bash
> cd third_party/MBQ
> python ../../scripts/eval/mbq_decoder.py ...
> ```
>
> MBQ resolves its task and model registries relative to its own root; from anywhere
> else you get an empty task list or an opaque `FileNotFoundError`. The ImageNet path
> runs from the repository root instead.

Nothing in the tree hardcodes a dataset or output directory. `scripts/setup_paths.py`
writes `configs/paths.yaml`; an environment variable or a CLI flag overrides it, and
without any of them everything falls back to `./data` and `./runs`. `--show` prints
what resolves to what.

---

## Quickstart

```bash
python scripts/tests/test_paths.py           # path resolution
python scripts/tests/test_mixed.py           # allocation resolver
python scripts/tests/test_imports.py         # every import, deferred ones included
python scripts/tests/test_quant_smoke.py     # every integer non-linear, forwarded
python scripts/tests/test_siglip_convert.py  # the SigLIP conversion end to end
```

```bash
python scripts/data/build_calib_images.py --sample --source /path/to/llava_instruct.json
python scripts/data/build_calib_images.py            # fetch the images it names
python scripts/data/build_calib_images.py --verify   # confirm the bytes

cd third_party/MBQ
python ../../scripts/eval/mbq_decoder.py \
    --enc-yaml ../../configs/alloc/example_all_log.yaml \
    --dec-method rtn --w-bit 8 --a-bit 8 \
    --calib-samples 32 --limit 20 --tasks textvqa_val
```

Add `--use-kernels` to run the same evaluation on the CUDA kernels instead of the
simulation. `gate_a.py` is the same conversion without the decoder quantization, for
looking at the encoder alone.

ImageNet, from the repository root rather than `third_party/MBQ`:

```bash
bash scripts/imagenet/evaluate.sh {model} {type}
```

`evaluate.sh` picks the layout yaml for the model and calls `evaluate.py`. Models:
`deit_{tiny,small,base}`, `vit_{base,large}`, `swin_{tiny,small,base}`.

It expects an ImageNet root containing `train/` and `val/`, defaulting to
`<data_root>/imagenet`; `DATA_DIR` or a positional argument to `evaluate.py`
overrides that.

---

## CUDA kernels

The integer non-linears exist twice: as PyTorch modules inside a fake-quant
simulation (`iptq_vit/models/ptq/nonlinear/`), and as CUDA kernels that run the same
arithmetic for real (`iptq_vit/kernels/csrc/`).

### Building

There is no `setup.py` and no CMake. `iptq_vit/kernels/common.py` compiles the
extension on first import with `torch.utils.cpp_extension.load()`, into the configured
cache root. The first call takes a few minutes and prints nothing; later calls are
instant. It sets `CUDA_HOME`, `CC`, `CXX` and `TORCH_CUDA_ARCH_LIST` itself, following
the GPU it finds. Your `nvcc` major.minor must match the CUDA your torch was built
against.

If a build is interrupted, PyTorch's file baton is left behind and the next build
waits on it forever. Delete `<cache_root>/kernels/lock` and rebuild. Delete the whole
cache before a run meant to catch a compilation problem: a warm cache will load a
stale extension and pass.

The build passes `-fmad=false` and keeps `powf` exponents as runtime arguments, both
to reproduce the simulation's fp32 operation order. Removing either makes the kernels
silently disagree with the accuracy numbers. `IPTQ_DEPLOY_KERNELS=1` drops both; use
it for timing, not for validation.

### What is covered

Twelve cells: four approximation families across three non-linear sites.

| | Softmax | GELU | LayerNorm |
|---|---|---|---|
| `poly` (I-BERT) | `int_softmax_poly.cu` | `int_gelu.cu` | `int_layernorm.cu` |
| `bit` (I-ViT) | `int_softmax.cu` | `int_gelu.cu` | `int_bit_layernorm.cu` |
| `log` (FQ-ViT) | `int_softmax.cu` | none: no integer GELU | **none** |
| `hpoly` (ours) | `int_softmax_poly.cu` | `int_gelu.cu` | `int_layernorm.cu` |

The two empty cells are empty for different reasons. `log` defines no integer GELU at
all, so an allocation that picks it there is rejected by the resolver. `log` does
define a LayerNorm, FQ-ViT's powers-of-two-factor norm, but no kernel implements it:
`swap_to_kernels` refuses that site rather than silently mixing the simulation in, so
`example_all_log.yaml` needs `strict=False` to reach the kernel path. `hpoly` reuses
`int_layernorm.cu`, whose module it matches bit-for-bit.

---

## Citation

```bibtex
@inproceedings{kim2026iptqvit,
  title     = {{IPTQ-ViT}: Post-Training Quantization of Non-linear Functions
               for Integer-only Vision Transformers},
  author    = {Kim, Gihwan and Lee, Jemin and Kim, Hyungshin},
  booktitle = {Proceedings of the IEEE/CVF Winter Conference on Applications of
               Computer Vision (WACV)},
  pages     = {7366--7375},
  year      = {2026}
}
```

## License and attribution

Apache License 2.0 — see [LICENSE](LICENSE).

This work builds directly on [FQ-ViT](https://github.com/megvii-research/FQ-ViT)
(logarithmic Softmax, PTF LayerNorm, and the quantization substrate),
[I-BERT](https://github.com/kssteven418/I-BERT) (polynomial GELU and Softmax),
[I-ViT](https://github.com/zkkli/I-ViT) (shift-based approximations), and
[MBQ](https://github.com/thu-nics/MBQ) (the language decoder's quantization).
[NOTICE](NOTICE) records which files derive from which, and under which license.
