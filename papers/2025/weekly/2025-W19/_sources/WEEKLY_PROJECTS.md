# 2025-W19 周级工程来源

范围为北京时间 2025-05-04～05-10。GitHub 列表采用 released this 的 datetime，PyPI 采用各版本最早文件上传时刻。Tag、PR、preview、轮子与正式 release 分账。以下复用的[已核工程页](../../2025-W18/_sources/WEEKLY_PROJECTS.md)都实际跨越本窗，发现相关项时核本周精确原件。

| 来源 | 实际入口和停止位置 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-PYTORCH | [Releases 第 2 页](https://github.com/pytorch/pytorch/releases?page=2) 10 条，05 月相邻 v2.7.1（06-05）与 v2.7.0（04-24），继承已核整页。 | 已检查 | 公开 release 事件。 |
| SRC-MEGATRON-LM | [第 4 页](https://github.com/NVIDIA/Megatron-LM/releases?page=4) 和[第 5 页](https://github.com/NVIDIA/Megatron-LM/releases?page=5)各 10 条，05-23 core_v0.12.1 → 05-07 core_v0.12.0 → 04-16 rc3，核 GA 与旧 RC。 | 已检查 | 编译选项或恢复矩阵未经实测。 |
| SRC-DEEPSPEED | [第 4 页](https://github.com/deepspeedai/DeepSpeed/releases?page=4) 10 条，v0.16.8 05-20 与 v0.16.7 04-18 跨窗。 | 已检查 | 公开 release 事件。 |
| SRC-VERL | [Releases 第 2 页](https://github.com/verl-project/verl/releases?page=2) 连前页共 16 条到末项，最近 v0.4.0 06-07 与 v0.3.0.post1 04-03。 | 已检查 | 公开 release 事件，不以普通提交替代。 |
| SRC-VLLM | [第 5 页](https://github.com/vllm-project/vllm/releases?page=5) 最早 05-15 v0.9.0，[第 6 页](https://github.com/vllm-project/vllm/releases?page=6) 最晚 05-03 v0.8.5.post1，[PyPI 项目 JSON](https://pypi.org/pypi/vllm/json)同样跨窗。Ray 集成沿 Ray 事件。 | 已检查 | 仅该引擎发布和官方工件。 |
| SRC-SGLANG | [第 5 页](https://github.com/sgl-project/sglang/releases?page=5) 10 条，04-28 v0.4.6 到 06-12 v0.4.7。核 [PyPI 项目 JSON](https://pypi.org/pypi/sglang/json) 的 post2 05-01、post3 05-10、post4 05-13，比较 post2→post3 重要兼容和分配改动。 | 已检查 | 版本只授权所核路径与显式配置。 |
| SRC-TRITON-LANGUAGE | [官方 Releases](https://github.com/triton-lang/triton/releases) 首页八条最早 v3.4.0 07-31，第 2 页无结果；[PyPI 发布史](https://pypi.org/project/triton/#history) 3.3.0（04-09）与 3.3.1（05-29）跨窗。 | 已检查 | 编译器项目及其官方 wheel。 |
| SRC-FLASHINFER | [第 37 页](https://github.com/flashinfer-ai/flashinfer/releases?page=37)与相邻各 10 条；[PyPI JSON](https://pypi.org/pypi/flashinfer-python/json) 123 个版本有文件，两入口均以 06-07 v0.2.6 → 04-04 v0.2.5 跨窗。 | 已检查 | SGLang/TensorRT 依赖集成各归其宿主。 |
| SRC-NCCL | GitHub 末页 v2.28.3-1，早期分发重用 [2.26.5 release notes](https://docs.nvidia.com/deeplearning/nccl/release-notes/rel_2-26-5.html)及 [NVIDIA PyPI JSON](https://pypi.org/pypi/nvidia-nccl-cu12/json)，2.26.5 05-03 到 2.27.3 06-04 无新 wheel。 | 已检查 | 分发时刻不能归因于普通 tag。 |
| SRC-HF-TRANSFORMERS | [第 9 页](https://github.com/huggingface/transformers/releases?page=9) 10 条，五个 preview 的 released datetime 均为 05-08；同日工件各开原说明和相关先发材料，05-20 v4.52.1 窗外。 | 已检查 | 五项兼容，具体排除依据见[独立复核](./PROJECT_INDEPENDENT_REVIEW.md#transformers-同日五条-preview)。 |
| SRC-KSERVE | [第 3 页](https://github.com/kserve/kserve/releases?page=3) 10 条，与第 2 页交接，v0.15.1 05-15 与 v0.15.0 03-31 跨窗。 | 已检查 | 限实际 release 列表。 |
| SRC-RAY | [第 4 页](https://github.com/ray-project/ray/releases?page=4) 10 条，06-13 2.47.0、05-08 2.46.0、04-30 2.45.0。核 exact tag 与关联 3 个 PR。 | 已检查 | 仅所审跨部署生命周期与版本适配。 |
| SRC-MCP | [规范 Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 首 9 条，2025-06-18 规范（BJT 06-19 发布）及 03-26 跨窗，下一页为空。 | 已检查 | Mistral 将来支持 MCP 属公告路线；不当新规范。 |

## 触发的专项入口

- SRC-DEEPEP 由 Megatron 发布触发。上游[公开 Releases](https://github.com/deepseek-ai/DeepEP/releases)最早 09-16 v1.2.1，不从末页猜五月全貌。W19 可审的是 Megatron GA 里的接口和拒绝路径，未证上游独立五月 release。旧 rc3 已有 flex dispatcher。
- SRC-TENSORRT-LLM 由旧稿工程主线及版本兼容差额触发。重读 [第 8 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=8)与[第 9 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=9)，各 10 条。邻界 v0.20.0rc1 04-29、v0.19.0 05-09、v0.20.0rc2 05-13。另核 0.19.0rc0 精确文件，媒体日期与 release 不混用。
- [NVIDIA Dynamo 第 8 页](https://github.com/ai-dynamo/dynamo/releases?page=8) 四条到 03-18，v0.2.0 05-01 与 v0.2.1 05-23 跨窗，Dynamo 适配与 TensorRT-LLM 本身分开。
- Beyond Recognition 及 OpenHelix 所需的作者 exact arXiv 和发表版本均已定位，无须把会议名单扩大为全量扫描。MLSys 2025 本周未核到同届正式新批，沿 [05-11 Daily 的触发检查](../../../05/11/README.md#2-来源覆盖)仅注明会议 05-12 开始尚未触发。

## 采用边界

- Megatron 追到旧 core_v0.11.0、rc2 与 GA 的梯度语义。CP 修复的公开最晚已经是 rc2。Dispatcher 的组合资格、FP32 传输与 FSDP checkpoint 提醒为按 GA 采用的限制，实际方案对应 Ch40 的 CP／PP／DP 归约与损失权重。
- Ray 逐项核 #52668、#52591 和 #52397，分别支持 vLLM engine 的 guided decoding 与错误映射、晚到副本取消、ASGI 入口的 503。控制面阶段不可单独证明输出可重试、显存已释放或任意引擎组合可用。
- TensorRT-LLM 核 GA release notes、单请求与 batch callback API 和 Python 内部 DecoderState。前两条同名代码对象在 rc0 已公开，按 GA 支持与弃用事件入选。release 原文称开放 C++ runtime，对新版编译器选择或数值性能无测量。
- SGLang 0.4.6.post3 维持 W18 家族，深入核同一 post2→post3 的 150 个变动路径与相关 PR。传输选择受等价源约束，入队根据实际可用的页容量而非任意 token 数。相关实现验证与原始范围详见[工程独立回执](./PROJECT_INDEPENDENT_REVIEW.md)。
