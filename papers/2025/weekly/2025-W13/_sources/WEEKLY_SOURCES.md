# W13 周源与实际触发记录

窗口：2025-03-23 ～ 2025-03-29（北京时间）。发布页、版本标签和分发首文件是不同事件；本表只在跟对应证据配套时采用其日期。清单内其余每日源见 [七日复用和具名缺口](DAILY_REUSE.md)，不重跑。下列检索受限项只描述读到的层面，不能据此断言整站或所有历史制品没有发布。

## 机构

| ID | 检查边界与观察 | 结果与限制 |
| --- | --- | --- |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 查附近研发条目：Small 3.1 03-17 至 04-09 RAG judge。 | 已检查；技术条目本窗无命中，以该目录为界。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 与 [Blog](https://allenai.org/blog) 以具体标题和发布时间交叉；OLMo 2 32B 03-13，03-26 [Paper Finder](https://allenai.org/blog/paper-finder) 有查证段落。 | Papers 历史列表按年，旧偏移页未恢复；首发原文可采用，不据此声称 2025 Papers 目录整周完整。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 和 [Blog](https://bfl.ai/blog)；Research 查到较晚的 05-29 Kontext，没有可分页到 03-23 的证据。 | 检索受限；缺同期可日期定位的官方目录，非零命中断言。 |
| SRC-PHYSICAL-INTELLIGENCE | [研究首页](https://www.pi.website/) 从 02-26 Listen and Think Harder 到 04-22 π0.5，相邻两条。 | 已检查；目录未列窗内项目。 |
| SRC-WORLD-LABS | [Research & Insights](https://worldlabs.ai/blog) Research 的 2024-12-02 Generating Worlds 与 2025-09-16 Generating Bigger and Better Worlds 相邻，同时核 News 段。 | 已检查；只覆盖当前官方目录可见记录。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 读取包括 2024-09-04 和 2025-07-03 的三件公告。 | 已检查；没有本窗技术材料。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog)／[News](https://reflection.ai/news)；当前条目和定向查询未取得 2025-03 周档。 | 检索受限；不是尚未成立，也不证明早期无技术变化。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates)、[官方主页](https://amilabs.xyz/) 的公开发布起点在 2026-03。 | 不适用；所列 2026 发布源非本窗已存在的入口。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 回看早期技术条目，可见 2025-09；组织先已公开。 | 检索受限；没有恢复 3 月原始档，不把组织视作不适用。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 查 02-20 SYNTHETIC-1、02-28 融资公告至 04-15 INTELLECT-2；这段官方目录无中间记录。 | 已检查。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 自 03-21 Sudoku 至 04-01 Karumaru，03-24 同一公告的双语条目仅登记题名类型、未追技术内容；[03-12 原帖](https://sakana.ai/ai-scientist-first-publication/) 明示后续技术稿/开源更新 04-07。 | 已检查此目录和其项目线索；窗内公告排除，不代表 GitHub 全组织完整历史。 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 的公开启动和研究条目最早见 2026-05/06。 | 不适用，所列研究入口本窗未出现。 |
| SRC-MIND-LAB | [Publications / Updates](https://macaron.im/mindlab) 与[当前 Updates](https://www.mindlab.im/updates) 公开可见活动起点 2025-12-01。 | 历史受限，只能排除这些较晚记录，不据此证明组织不存在。 |
| SRC-SAND-AI | [Research](https://sand.ai/research/) 查 MAGI-1、权重、MagiAttention App 原入口，最早可见 04-21。 | 检索受限；明确这些活动窗外，无同期组织目录全量断言。 |
| SRC-EVERMIND | [官方入口](https://evermind.ai/) Blog 与 EverMemOS 原始版本 [2601.02163v1](https://arxiv.org/abs/2601.02163v1)；没有可日期定位的同期档。 | 检索受限；只排除恢复的后来论文，不承诺 3 月空白。 |
| SRC-METR | [Research](https://metr.org/research/) 03-19 Measuring AI Ability to Complete Long Software Tasks 与 04-04 Claude 3.7 Evaluation Results 相邻。 | 已检查；不复用范围外的任务/方法细节。 |

## 工程版本

| ID | 精确入口与北京时间 | 处置及证据边界 |
| --- | --- | --- |
| SRC-PYTORCH | [Releases](https://github.com/pytorch/pytorch/releases)、[PyPI 项目时间](https://pypi.org/pypi/torch/json)：2.6.0 到 2.7.0 的稳定包边界跨过本窗。 | 已检查公开正式版本，不扫描每天 nightly 或普通 PR。 |
| SRC-MEGATRON-LM | [Releases](https://github.com/NVIDIA/Megatron-LM/releases) 与 [MTP #1404](https://github.com/NVIDIA/Megatron-LM/issues/1404)；02-18 已有 preview 提及，03-30 明确公告 [`dc385c7`](https://github.com/NVIDIA/Megatron-LM/commit/dc385c7) 上主线。固定提交 `authoredDate`/`committedDate` 为 03-22 17:28:55 -07:00（BJT 03-23），不是 public publish 证据。 | 只路由已确认的窗外公告。包索引读取曾超时，若要将同一 implementation 首公开判至 W13，需要当时可见的官方 main/PR/merge event 或包分发及内容绑定。 |
| SRC-DEEPSPEED | [v0.16.5](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.5) 03-27 21:47 UTC；[PyPI](https://pypi.org/pypi/deepspeed/0.16.5/json) 首文件 21:48 UTC，均 03-28。 | [#7045](https://github.com/deepspeedai/DeepSpeed/pull/7045) 只扩 AutoTP 模块识别。另核 #6999/#7081/#7062/#7105 差分，只保可明确隔离的 tracing/ZeRO hook 变化，不据此宣称训练计划或复现变化。 |
| SRC-VERL | [v0.3.0.post0](https://github.com/verl-project/verl/releases/tag/v0.3.0.post0) 与 [PyPI](https://pypi.org/pypi/verl/json)：前序 0.2.0.post2 02-21，0.3.0.post0 首分发和 Release 均 03-30。 | 已检查；本窗不收。 |
| SRC-VLLM | [v0.8.2](https://github.com/vllm-project/vllm/releases/tag/v0.8.2) 03-23 21:05 UTC，BJT 03-24；[PyPI](https://pypi.org/pypi/vllm/0.8.2/json) 首文件 03-25 18:06 UTC，BJT 03-26。 | 以 03-24 源码发布归属。V1 接口拆分 [#15250](https://github.com/vllm-project/vllm/pull/15250)，FP8 KV 后端资格 [#14570](https://github.com/vllm-project/vllm/pull/14570)／[#15191](https://github.com/vllm-project/vllm/pull/15191)；不从重构推行为或性能。 |
| SRC-SGLANG | [post2 tag](https://github.com/sgl-project/sglang/releases/tag/v0.4.4.post2)、[post3 tag](https://github.com/sgl-project/sglang/releases/tag/v0.4.4.post3) 是 Git tag，不记作独立 Release；[post2 PyPI](https://pypi.org/pypi/sglang/0.4.4.post2/json) 首 wheel 03-27 02:58:24.983317Z，[post3](https://pypi.org/pypi/sglang/0.4.4.post3/json) 03-29 06:21:46.460435Z。 | 三个实际 wheel 静态差分，post1 为基线。post2 引入 PD 路径，默认未开启；post3 传每 adapter 的 rank/scale，但不同后端前提不同。证据不覆盖 GPU 验证。 |
| SRC-TRITON-LANGUAGE | [Releases](https://github.com/triton-lang/triton/releases) 3.2.0 01-22 至 3.3.0 04-09；[PyPI](https://pypi.org/pypi/triton/json) 对照。 | 已检查窗口附近正式发行，无窗内事件。 |
| SRC-FLASHINFER | [v0.2.4](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.4) 官方 Release 03-29 05:09 UTC，BJT 当日；[PyPI](https://pypi.org/pypi/flashinfer-python/0.2.4/json) 首文件 03-30 07:30 UTC。 | 源码发行 [#858](https://github.com/flashinfer-ai/flashinfer/pull/858)，与 [#956 移出 AOT wheel](https://github.com/flashinfer-ai/flashinfer/pull/956) 同读；不称窗内已有分发轮子。 |
| SRC-NCCL | [Releases](https://github.com/NVIDIA/nccl/releases) 与 [PyPI](https://pypi.org/pypi/nvidia-nccl-cu12/json)：2.26.2（03-13）与 2.26.5（04-08）分发边界；官方页 `tagged this` 时钟分别为 [v2.26.2-1](https://github.com/NVIDIA/nccl/releases/tag/v2.26.2-1) 03-12 20:46:21Z、[v2.26.5-1](https://github.com/NVIDIA/nccl/releases/tag/v2.26.5-1) 04-22 20:55:13Z。 | 检索到的正式包和相应标签均不在窗内；标签页面时钟不重定义较早的包分发事件。 |
| SRC-HF-TRANSFORMERS | Releases [4.50.1](https://github.com/huggingface/transformers/releases/tag/v4.50.1)、[4.50.2](https://github.com/huggingface/transformers/releases/tag/v4.50.2)、[4.50.3](https://github.com/huggingface/transformers/releases/tag/v4.50.3) 和 [PyPI](https://pypi.org/pypi/transformers/json) 同为 03-25／03-27／03-29。 | 一家族。核 Gemma 3 批内 crop 归属 [#36864](https://github.com/huggingface/transformers/pull/36864)、beam 输出裁剪 [#37080](https://github.com/huggingface/transformers/pull/37080)；不把适配/修复写成新模型或搜索算法。 |
| SRC-KSERVE | [Releases](https://github.com/kserve/kserve/releases) 的 [v0.15.0-rc1](https://github.com/kserve/kserve/releases/tag/v0.15.0-rc1) 03-07 UTC、BJT 03-08，稳定 [v0.15.0](https://github.com/kserve/kserve/releases/tag/v0.15.0) 03-31。 | 已检查近窗发行，无本窗机制。 |
| SRC-RAY | [2.44.1](https://github.com/ray-project/ray/releases/tag/ray-2.44.1) 03-27 17:13 UTC；[PyPI](https://pypi.org/pypi/ray/2.44.1/json) 第一文件 16:47 UTC，均为 03-28。 | 官方声明与 2.44.0 无行为变化，修订用于 SDist；不重报 2.44.0。 |
| SRC-MCP | [2025-03-26 规范 Release](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-03-26) 03-26 14:28 UTC；[Python SDK 1.6.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.6.0) 03-27 16:45 UTC、[PyPI](https://pypi.org/pypi/mcp/1.6.0/json) 16:46 UTC，SDK 为 03-28。 | 分别核 [新旧 transports](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports) 与 SDK [#325](https://github.com/modelcontextprotocol/python-sdk/pull/325)。官方后续 [SDK 1.8.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.8.0) 才列实现 Streamable HTTP；不以 1.6.0 的 session 变更倒证。 |

## 按需触发

- **SRC-TENSORRT-LLM**：[Releases](https://github.com/NVIDIA/TensorRT-LLM/releases) 与 [PyPI](https://pypi.org/pypi/tensorrt-llm/json) 具体近窗包。实际 0.19.0.dev2025032500 首文件在 03-26，稳定 v0.19.0 在 05-09；没有拿到与该 dev 分发匹配的机制变更记录，不用后版说明作 03-26 证据，也不采用平台承诺。
- **SRC-MLCOMMONS**：定点查相邻轮次。官方 [v5.0 round 文档](https://docs.mlcommons.org/inference/index_gh/) 提交截止 02-28，[结果公告目录](https://mlcommons.org/category/mlperf-inference/page/2/) 公布于 04-02；没有本窗新结果作为性能依据。
- **SRC-OPENREVIEW**：按 [ICLR Proceedings](https://iclr.cc/FAQ/Proceedings) 核发布入口是否有本窗新批；具体论文另见正文或保留项，不去绕过单篇既有访问限制。
- 未见另行扫描的线索（截至本回执）：SRC-STANFORD-CRFM、SRC-LM-EVAL-HARNESS、SRC-MLSYS、SRC-USENIX、SRC-JAX、SRC-LLAMA-CPP、SRC-TORCHTITAN、SRC-KUBEFLOW、SRC-LLM-D、SRC-GATEWAY-INFERENCE、SRC-KUEUE、SRC-DEEPEP、SRC-DEEPGEMM、SRC-A2A；若审阅发现有与候选成立直接相关的触发，移到实际查证，不以此把条目永久关闭。
