# Weekly Research — 2025-W30

**规范：** V3
**窗口：** 2025-07-20 ～ 2025-07-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T12:04:22+08:00

## 1. 结论

TIMRUN 最值得留下的是 KV 状态的两份责任。剪去已完成的内部子任务可以释放物理页，保留后缀仍需在紧缩后的历史与位置上重新编码，之后才能按新序列继续解码。这项取舍已整合 Ch45。同名运行时对照有退化，不能给一般任务保证。GSPO 把 clipping 挪到长度归一的序列 score，SpecForge 则把草稿质量和部署时实际接受率放回特定 target 与工件组合，两点分别由 Ch33 和 Ch48 承载。

复用七份已验收 Daily 的 111 条候选记录，合计 110 个家族投影键。另处理 37 个具名差额家族，其中 3 个既有家族的重要修订不重复评分，标准审阅 23 项、深入审阅 14 项。Books 整合 1 项、已有覆盖 23 项、仅报告 13 项。旧稿 40 个未直接命中 Daily 候选表的 ID 定点新核，Zebra-CoT 精确 v1 全文恢复。另处理 W29 交接的 5 个官方 New 身份，4 项保留、1 项关闭；Kimi 07-22 早版 PDF 沿原日复用。37 项已通过独立复核，逐项原证见下。

## 2. 来源覆盖

[每日复用](./_sources/DAILY_REUSE.md) · [具名论文差额](./_sources/ARCHIVE_DELTA.md) · [每周机构](./_sources/WEEKLY_ORG.md) · [发布与工件](./_sources/WEEKLY_PROJECTS.md)

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [七份原来源与逐日结果](./_sources/DAILY_REUSE.md#来源逐日实际结果)。 | 受阻 | 归档日 22, 24, 25, 26, 27 原有历史切片/具名公开证据缺口保留，不作七日无遗漏声明。 |
| SRC-ANTHROPIC | [七份原来源与逐日结果](./_sources/DAILY_REUSE.md#来源逐日实际结果)。 | 受阻 | 归档日 22, 23, 24, 26, 27 原有历史切片/具名公开证据缺口保留，不作七日无遗漏声明。 |
| SRC-GOOGLE-AI | [七份原来源与逐日结果](./_sources/DAILY_REUSE.md#来源逐日实际结果)。 | 受阻 | 归档日 21, 22, 23, 24, 25, 26, 27 原有历史切片/具名公开证据缺口保留，不作七日无遗漏声明。 |
| SRC-META-AI | [七份原来源与逐日结果](./_sources/DAILY_REUSE.md#来源逐日实际结果)。 | 受阻 | 归档日 21, 22, 23, 24, 25, 26, 27 原有历史切片/具名公开证据缺口保留，不作七日无遗漏声明。 |
| SRC-QWEN | [七份原来源与逐日结果](./_sources/DAILY_REUSE.md#来源逐日实际结果)。 | 已检查 | 07-22 Coder 与后续 parser 同族沿原资料；07-25 GSPO 改走具名 v1 桥接，07-27 作者解读不入窗。 |
| SRC-DEEPSEEK | [七份原来源与逐日结果](./_sources/DAILY_REUSE.md#来源逐日实际结果)。 | 受阻 | 归档日 25 原有历史切片/具名公开证据缺口保留，不作七日无遗漏声明。 |
| SRC-MOONSHOT | [七份原来源与逐日结果](./_sources/DAILY_REUSE.md#来源逐日实际结果)。 | 受阻 | 归档日 24, 25 原有历史切片/具名公开证据缺口保留，不作七日无遗漏声明。 |
| SRC-TENCENT-HUNYUAN | [七份原来源与逐日结果](./_sources/DAILY_REUSE.md#来源逐日实际结果)。 | 受阻 | 整源及已识别同身份原件按用户停止，沿七日日志。 |
| SRC-ZAI | [七份原来源与逐日结果](./_sources/DAILY_REUSE.md#来源逐日实际结果)。 | 受阻 | 归档日 21, 22, 23, 24, 25, 26, 27 原有历史切片/具名公开证据缺口保留，不作七日无遗漏声明。 |
| SRC-BYTEDANCE-SEED | [七份原来源与逐日结果](./_sources/DAILY_REUSE.md#来源逐日实际结果)。 | 已检查 | 沿日报可见来源范围和各个精确保留， 不重扫。 |
| SRC-BAIDU-ERNIE | [七份原来源与逐日结果](./_sources/DAILY_REUSE.md#来源逐日实际结果)。 | 受阻 | 归档日 22, 24, 25, 27 原有历史切片/具名公开证据缺口保留，不作七日无遗漏声明。 |
| SRC-XIAOMI-MIMO | [七份原来源与逐日结果](./_sources/DAILY_REUSE.md#来源逐日实际结果)。 | 受阻 | 归档日 21, 24, 25, 27 原有历史切片/具名公开证据缺口保留，不作七日无遗漏声明。 |
| SRC-MINIMAX | [七份原来源与逐日结果](./_sources/DAILY_REUSE.md#来源逐日实际结果)。 | 受阻 | 归档日 22, 23, 24, 25, 26, 27 原有历史切片/具名公开证据缺口保留，不作七日无遗漏声明。 |
| SRC-ARXIV | [七份原来源与逐日结果](./_sources/DAILY_REUSE.md#来源逐日实际结果)。 | 已检查 | 常规发展由 Daily 负责；旧稿具名差额见 [日期和处置](./_sources/ARCHIVE_DELTA.md)，其余原日级限制按各 §5 保留。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 可见 07-17 Le Chat → 07-22 生命周期披露 → 07-30 公司消息，精确 07-22 文章正文已获取。 | 已检查 | 限作者披露。08-21 是 ADEME 目录上线，现有链接回到 07-22 说明。独立方法报告未恢复。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 无可复用当期日期序。[Research 新闻第 64～72 条](https://allenai.org/research?o=63)核到 [07-22 Contextualized Evaluations](https://allenai.org/blog/contextualized-evaluations)；早期 [arXiv v2](https://arxiv.org/abs/2411.07237v2) 已包含给评价者补语境和排行逆转的主要结果。 | 受阻 | 07-22 属同族解释，无新技术结论。Papers 仍缺 07-20～26 可定日切片或具名首方原件。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 的 Kontext 工件与当前 [Blog](https://bfl.ai/blog) 可见首屏，按 W26 模型、W27 07-02 精确量化专文为已有前序定点核查。 | 受阻 | 官方新闻首屏未覆盖 07-20～26 日历，缺同期首方可定日条目或能包围本窗的发布切片。 |
| SRC-PHYSICAL-INTELLIGENCE | [官网](https://www.pi.website/) 与 [Blog](https://www.pi.website/blog) 历史入口 HTTP 429，沿作者早期资料与本窗 VLA 定点线索核对。 | 受阻 | 缺窗内 PI 的可定日列表或具名首方技术正文。 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 日期相邻项为 2024-12-02 Generating Worlds → 2025-09-16 Bigger and Better Worlds，另见独立访谈栏。 | 已检查 | 当前可见正式研究栏的时间范围，未用访问时点替发布日期。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 3 项，2024-09-04 → 2025-07-03 → 2026-07-26。 | 已检查 | 07-03 属 W27 且是组织更新，本窗没有相邻目录研究项。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 可见末段至 08-09，[News](https://reflection.ai/news) 可见时间段仍晚。 | 受阻 | 缺覆盖本窗的官网原始发布切片或具名技术报告。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 的机构首公开发布于 2026-03-10。 | 不适用 | 公开运营晚于窗口。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 可读末端 09-10，[News](https://thinkingmachines.ai/news/) 可见末端 10-01。 | 受阻 | 缺覆盖本窗的历史技术列表/具名首方原件。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 实际项目边界 07-10 发布 SYNTHETIC-2 轨迹 → 08-27 Environments Hub。 | 已检查 | 两项在相邻外窗；不倒填 07-10 的完整轨迹到早公告。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 实际 07-01 英日 AB-MCTS → 07-29 Applied Team 出版卡，已核相邻位置。 | 已检查 | 07-01 既有实验工件沿 W27；07-29 是后窗团队访谈。 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 可见机构公开在 2026-05，研究发布始于 2026-06。 | 不适用 | 机构公开晚于本窗。 |
| SRC-MIND-LAB | [Publications](https://www.mindlab.im/publications) 可见最早 2026-05-12，[Updates](https://www.mindlab.im/updates) 最早见 2025-12-01，结合机构公告。 | 不适用 | 本窗早于机构对外入口所公告起点。 |
| SRC-SAND-AI | [Research](https://sand.ai/research/) MAGI-1 04-21，[MAGI-1 releases](https://github.com/SandAI-org/MAGI-1/releases) 发布页为空，[MagiAttention 第 2 页](https://github.com/SandAI-org/MagiAttention/releases?page=2) 05-28 v1.0.2 → 07-30 v1.0.3。 | 已检查 | 具名工件和 tag 的有界检查，未来公开工件不提前。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 末端 09-30，[EverOS releases](https://github.com/EverMind-AI/EverOS/releases) 末项 2026-06-06。 | 受阻 | 需本窗原目录日期切片或可定日作者正文。 |
| SRC-METR | [Research](https://metr.org/research/) 07-14 多域 horizon → 08-07 评测，另核 [Updates](https://metr.org/blog/) 06-27 → 08-12 的相邻条目与 Notes 可见末端。 | 已检查 | 07-14 指标报告属 W29；此处只认官方同刊可见日期段。 |
| SRC-PYTORCH | [2 页](https://github.com/pytorch/pytorch/releases?page=2) 10 项；[v2.7.1](https://github.com/pytorch/pytorch/releases/tag/v2.7.1) 06-05 → [v2.8.0](https://github.com/pytorch/pytorch/releases/tag/v2.8.0) 08-07。 [PyPI torch](https://pypi.org/pypi/torch/json) 2.7.1 06-05 → 2.8.0 08-06。 | 已检查 | 发行工件边界。 |
| SRC-MEGATRON-LM | [3 页](https://github.com/NVIDIA/Megatron-LM/releases?page=3) 10 项、[4 页](https://github.com/NVIDIA/Megatron-LM/releases?page=4) 10 项；[core_v0.13.0rc3](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.0rc3) 07-17 → [core_v0.13.0rc4](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.0rc4) 07-22 → [core_v0.14.0rc2](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc2) 07-21 → [core_v0.13.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.0) 07-26 → [core_v0.14.0rc3](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc3) 07-28。 [PyPI megatron-core](https://pypi.org/pypi/megatron-core/json) 0.13.0rc3 07-17 → 0.14.0rc2 07-21 → 0.13.0rc4 07-22 → 0.13.0 07-26 → 0.14.0rc3 07-28。 | 已检查 | 0.14.0rc2 是另一条预览流，07-28 rc3 不在窗。见实际 rc1→rc2 / rc3→GA 补丁。 |
| SRC-DEEPSPEED | [3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) 10 项；[v0.17.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.2) 07-08 → [v0.17.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.3) 07-29。 [PyPI deepspeed](https://pypi.org/pypi/deepspeed/json) 0.17.2 07-08 → 0.17.3 07-29。 | 已检查 | 07-29 正式版本归 W31。 |
| SRC-VERL | [1 页](https://github.com/verl-project/verl/releases?page=1) 10 项；[v0.4.1](https://github.com/verl-project/verl/releases/tag/v0.4.1) 06-27 → [v0.5.0](https://github.com/verl-project/verl/releases/tag/v0.5.0) 07-24 → [v0.6.0](https://github.com/verl-project/verl/releases/tag/v0.6.0) 10-15。 [PyPI verl](https://pypi.org/pypi/verl/json) 0.4.1 06-27 → 0.5.0 07-24 → 0.6.0 10-16。 | 已检查 | 0.5.0 GitHub、包与 beta/prototype 分开。 |
| SRC-VLLM | [4 页](https://github.com/vllm-project/vllm/releases?page=4) 10 项、[5 页](https://github.com/vllm-project/vllm/releases?page=5) 10 项；[v0.9.2](https://github.com/vllm-project/vllm/releases/tag/v0.9.2) 07-08 → [v0.10.0rc1](https://github.com/vllm-project/vllm/releases/tag/v0.10.0rc1) 07-20 → [v0.10.0rc2](https://github.com/vllm-project/vllm/releases/tag/v0.10.0rc2) 07-24 → [v0.10.0](https://github.com/vllm-project/vllm/releases/tag/v0.10.0) 07-25 → [v0.10.1](https://github.com/vllm-project/vllm/releases/tag/v0.10.1) 08-18。 [PyPI vllm](https://pypi.org/pypi/vllm/json) 0.9.2 07-08 → 0.10.0 07-25 → 0.10.1 08-19。 | 已检查 | RC 标签与正式发行分开，精确 patch 支持采用内容。 |
| SRC-SGLANG | [4 页](https://github.com/sgl-project/sglang/releases?page=4) 10 项；[v0.4.8](https://github.com/sgl-project/sglang/releases/tag/v0.4.8) 06-25 → [v0.4.10](https://github.com/sgl-project/sglang/releases/tag/v0.4.10) 08-01。 [PyPI sglang](https://pypi.org/pypi/sglang/json) 0.4.9.post2 07-12 → 0.4.9.post3 07-23 → 0.4.9.post4 07-26 → 0.4.9.post5 07-28。 | 已检查 | 两个 post 只有 PyPI 发布日，比较同名 tag；再下一版 07-28。 |
| SRC-TRITON-LANGUAGE | [1 页](https://github.com/triton-lang/triton/releases?page=1) 8 项；[v3.4.0](https://github.com/triton-lang/triton/releases/tag/v3.4.0) 07-31。 [PyPI triton](https://pypi.org/pypi/triton/json) 3.3.1 05-30 → 3.4.0 07-31。 | 已检查 | 不以 TensorRT / Triton server 等同 Triton 编译器。 |
| SRC-FLASHINFER | [36 页](https://github.com/flashinfer-ai/flashinfer/releases?page=36) 10 项；[v0.2.8](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.8) 07-15 → [v0.2.9rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.9rc1) 07-23 → [v0.2.9rc2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.9rc2) 07-27。 [PyPI flashinfer-python](https://pypi.org/pypi/flashinfer-python/json) 0.2.8rc1 07-09 → 0.2.8 07-22 → 0.2.9rc1 07-24 → 0.2.9rc2 07-27。 | 已检查 | 0.2.8 07-22 包渠道与 07-15 tag 分开；0.2.9rc2 07-27 属 W31。 |
| SRC-NCCL | [2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 项；[v2.28.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.3-1) 10-07。 [PyPI nvidia-nccl-cu12](https://pypi.org/pypi/nvidia-nccl-cu12/json) 2.27.6 07-16 → 2.27.7 08-05。 | 已检查 | GitHub 缺本段，原包给实际相邻日边界。 |
| SRC-HF-TRANSFORMERS | [7 页](https://github.com/huggingface/transformers/releases?page=7) 10 项、[8 页](https://github.com/huggingface/transformers/releases?page=8) 10 项；[v4.53.2-modernbert-decoder-preview](https://github.com/huggingface/transformers/releases/tag/v4.53.2-modernbert-decoder-preview) 07-16 → [v4.53.2-Ernie-4.5-preview](https://github.com/huggingface/transformers/releases/tag/v4.53.2-Ernie-4.5-preview) 07-23 → [v4.53.3](https://github.com/huggingface/transformers/releases/tag/v4.53.3) 07-22 → [v4.54.0](https://github.com/huggingface/transformers/releases/tag/v4.54.0) 07-26 → [4.54.1](https://github.com/huggingface/transformers/releases/tag/4.54.1) 07-29。 [PyPI transformers](https://pypi.org/pypi/transformers/json) 4.53.2 07-11 → 4.53.3 07-22 → 4.54.0 07-26 → 4.54.1 07-29。 | 已检查 | 07-22 维护包、07-23 ERNIE tag preview、07-26 稳定版分角色。 |
| SRC-KSERVE | [2 页](https://github.com/kserve/kserve/releases?page=2) 10 项、[3 页](https://github.com/kserve/kserve/releases?page=3) 10 项；[v0.15.2](https://github.com/kserve/kserve/releases/tag/v0.15.2) 05-27 → [v0.16.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc0) 09-15。 | 已检查 | 取有界 release 相邻段，不代表未公开提交。 |
| SRC-RAY | [3 页](https://github.com/ray-project/ray/releases?page=3) 10 项；[ray-2.48.0](https://github.com/ray-project/ray/releases/tag/ray-2.48.0) 07-19 → [ray-2.49.0](https://github.com/ray-project/ray/releases/tag/ray-2.49.0) 08-27。 [PyPI ray](https://pypi.org/pypi/ray/json) 2.48.0 07-19 → 2.49.0 08-27。 | 已检查 | 旧稿 Ray Q3 只给工期和目标，不当上线。 |
| SRC-MCP | [1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 项；[2025-06-18](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-06-18) 06-19 → [2025-11-25-RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25-RC) 11-15。 | 已检查 | 不拿提案或未来正式规范倒填。 |
| SRC-TENSORRT-LLM | [7 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=7) 10 项；[v1.0.0rc3](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc3) 07-16 → [v1.0.0rc4](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc4) 07-22 → [v1.0.0rc5](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc5) 08-04。 [PyPI tensorrt-llm](https://pypi.org/pypi/tensorrt-llm/json) 1.0.0rc3 07-16 → 1.0.0rc4 07-22 → 0.21.0 08-04。 | 已检查 | 两模型受限；仅对应代码与 RC 工件。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) 10 项；[v0.3.2](https://github.com/ai-dynamo/dynamo/releases/tag/v0.3.2) 07-18 → [v0.4.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.4.0) 08-12。 | 已检查 | 07-18 与 08-12 发布夹住窗口。 |
| 表外：[LMSYS / SGLang 团队](https://www.lmsys.org/blog/2025-07-25-spec-forge/) | 07-25 SpecForge 公告、具名草稿与目标的训练/部署接口。 | 已检查 | 作者工作点，未做 GPU 复现。 |
| SRC-DEEPEP | TensorRT-LLM rc4 的 [#6037](https://github.com/NVIDIA/TensorRT-LLM/pull/6037) 定点触发，从调用方码核 `c381dadf`→[eb3f0726](https://github.com/deepseek-ai/DeepEP/commit/eb3f072664251c05074c3ecc3c3f5dad179c29a9) 及 `global_expert_id_offset` 参数。 | 已检查 | 调用兼容与上游独立发布分开，见工程处置。 |
| SRC-MLCOMMONS | Weekly 的发布/候选未形成额外定点触发。 | 未触发 | 已有日级触发留原日。 |
| SRC-STANFORD-CRFM | Weekly 的发布/候选未形成额外定点触发。 | 未触发 | 已有日级触发留原日。 |
| SRC-LM-EVAL-HARNESS | Weekly 的发布/候选未形成额外定点触发。 | 未触发 | 已有日级触发留原日。 |
| SRC-MLSYS | Weekly 的发布/候选未形成额外定点触发。 | 未触发 | 已有日级触发留原日。 |
| SRC-USENIX | Weekly 的发布/候选未形成额外定点触发。 | 未触发 | 已有日级触发留原日。 |
| SRC-JAX | Weekly 的发布/候选未形成额外定点触发。 | 未触发 | 已有日级触发留原日。 |
| SRC-LLAMA-CPP | Weekly 的发布/候选未形成额外定点触发。 | 未触发 | 已有日级触发留原日。 |
| SRC-TORCHTITAN | Weekly 的发布/候选未形成额外定点触发。 | 未触发 | 已有日级触发留原日。 |
| SRC-KUBEFLOW | Weekly 的发布/候选未形成额外定点触发。 | 未触发 | 已有日级触发留原日。 |
| SRC-LLM-D | Weekly 的发布/候选未形成额外定点触发。 | 未触发 | 已有日级触发留原日。 |
| SRC-GATEWAY-INFERENCE | Weekly 的发布/候选未形成额外定点触发。 | 未触发 | 已有日级触发留原日。 |
| SRC-KUEUE | Weekly 的发布/候选未形成额外定点触发。 | 未触发 | 已有日级触发留原日。 |
| SRC-A2A | Weekly 的发布/候选未形成额外定点触发。 | 未触发 | 已有日级触发留原日。 |
| SRC-DEEPGEMM | FlashInfer rc1 [#1266](https://github.com/flashinfer-ai/flashinfer/pull/1266) 明确加入 masked 路径/benchmark，核下游 `batch_deepgemm_fp8_nt_groupwise`、Blackwell benchmark 与发布相同的依赖范围。 | 已检查 | 不由调用者工件推出 DeepGEMM 自己在本窗发了新版本。 |
| SRC-OPENREVIEW | 沿 07-21～25 Daily 的具名限制，07-27 Daily 未触发。 | 受阻 | 只需缺日期和正文的具名原证；已确认停止的指定材料继续停查。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [CSD-VAR](https://arxiv.org/html/2507.13984v1) | 2025-07-21 | 按 VAR 多尺度的损失交易学习内容/风格 embedding，并对风格投影消除一个有限内容子空间。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 · 轨迹与生成状态](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#并行与少步生成必须声明依赖轨迹和状态边界) |
| [Franca](https://arxiv.org/html/2507.14137v1) | 2025-07-21 | 共享 ViT 同一表示的嵌套前缀给独立聚类头，以具名受限任务核压缩与视觉稠密读出。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 · 表示与多模态证据](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#声学词面与语义是不同对齐目标) |
| [Megatron Core 0.14.0rc2 与 0.13.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc2) | 2025-07-21 | 重要修订。预览版区分只预填请求与生成请求，稳定 tag 则校验 TE/Apex/原生归一化入口。不重复评分。 | 深入完成 | 已有覆盖：`TRAIN-MEGATRON` [Ch40 · 并行边界](../../../../books/part-04-training-system/40-megatron.md#sequence-与-context-parallel-的组合边界) |
| [OpenBEATs](https://arxiv.org/html/2507.14129v1) | 2025-07-21 | 公开 masked-token 声学 encoder 训练链，以冻结 probe、轻量解码与完整 fine-tune 区分表示用途。2 + 2 + 2 = 6 | 标准完成 | 仅报告：可重用训练拆分，数据规模和音频任务需原人口 |
| [PhyWorldBench](https://arxiv.org/html/2507.13428v1) | 2025-07-21 | 用独立标准分开生成视频的语义遵循和物理视觉合理性，校准论证的验收对象。2 + 1 + 2 = 5 | 标准完成 | 仅报告：仅限语义与物理观感的同题评价对照 |
| [Archer 双 token 约束](https://arxiv.org/html/2507.15778v1) | 2025-07-22 | 按响应内的熵分位把 token 分成两组，给不同 clipping，并对低熵侧加参考约束。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 · 采样与优化单位](../../../../books/part-04-training-system/33-grpo.md#从允许异步到用算法不变量约束异步) |
| [HBPO](https://arxiv.org/html/2507.15844v1) | 2025-07-22 | 先用不同预算提示分层采样同题轨迹，再分开做层内表现与跨层预算差异比较。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 · 采样与优化单位](../../../../books/part-04-training-system/33-grpo.md#从允许异步到用算法不变量约束异步) |
| [LAPO](https://arxiv.org/html/2507.15758v1) | 2025-07-22 | 发现期先采自己正确的轨迹，内化期再把题目典型成功长度作为软目标。2 + 2 + 2 = 6 | 标准完成 | 仅报告：题内成功长度估计依赖测试分布 |
| [Mistral Large 2 生命周期披露](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai/) | 2025-07-22 | 分别披露训练/历时归账与单次 400-token 托管响应的边际排放、水和上游制造估算。2 + 1 + 2 = 5 | 标准完成 | 仅报告：边际响应与生命周期口径、拟合库存不能用于比较 |
| [STITCH](https://arxiv.org/html/2507.15375v1) | 2025-07-22 | 使用上一段音频的播放时间为单模型下一轮未说出的 reasoning、文本与声音 token 留预算。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 · 表示与多模态证据](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#声学词面与语义是不同对齐目标) |
| [TensorRT-LLM 1.0.0rc4](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc4) | 2025-07-22 | 重要修订。限定 two-model speculative runtime 的 KV reuse，划出 logical prepopulated 长度与 transfer session。不重复评分。 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 · 执行计划和状态](../../../../books/part-05-inference-system/49-tensorrt-llm.md#execution-plan-先拥有-state再选择-kernel) |
| [TokensGen](https://arxiv.org/html/2507.15728v1) | 2025-07-22 | 分开定长片段的条件 token、跨段 token 扩散与边界一致性补偿。2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者模型和片段条件限制增量 |
| [TrueMICL / DARA](https://arxiv.org/html/2507.15807v1) | 2025-07-22 | 用仅留示范文字的对照隔离示范视觉证据，在指定层按图像缩放 attention logits。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 · 表示与多模态证据](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#声学词面与语义是不同对齐目标) |
| [Dens3R](https://arxiv.org/html/2507.16290v1) | 2025-07-23 | 两阶段训练统一 pointmap 表征，再以粗估和局部细化复用到法线、深度及匹配。2 + 2 + 2 = 6 | 标准完成 | 仅报告：同模型的 pointmap 局部比较 |
| [ExpTeach](https://arxiv.org/html/2507.16713v1) | 2025-07-23 | 保留逐动作反馈供短期重计划，只把成功终态的摘要写入可跨情景检索的长期记忆。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26 · 闭环交接](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环中的候选修正与执行交接) |
| [FlashInfer 0.2.9rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.9rc1) | 2025-07-23 | 给 SM100 增加受限低精度 GEMM、FP8 attention 与尺度传递路径。2 + 2 + 2 = 6 | 深入完成 | 仅报告：RC 的 SM100 路径、scale 与数值支持有限 |
| [PUSA V1.0](https://arxiv.org/html/2507.16116v1) | 2025-07-23 | 让不同帧拥有不同噪声时间，迁移 T2V 后允许已知前帧、遮罩与后帧不同进度。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 · 轨迹与生成状态](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#并行与少步生成必须声明依赖轨迹和状态边界) |
| [Re:Form / Dafny](https://arxiv.org/html/2507.16331v1) | 2025-07-23 | 把可形式验证与声明是否足以约束目标行为分开，RL 通过独立可测判分比较二者。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 评估对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [SGLang 0.4.9.post3 / post4](https://pypi.org/project/sglang/0.4.9.post3/) | 2025-07-23 | 重要修订。动态 LoRA 的更新与驱逐增加独立 adapter 标识，为后续缓存身份分隔提供接口。不重复评分。 | 深入完成 | 已有覆盖：`INFER-SGLANG` [Ch51 · Adapter identity](../../../../books/part-05-inference-system/51-sglang.md#异步加载把-adapter-readiness-变成调度前置条件) |
| [Spelke segments](https://arxiv.org/html/2507.16038v1) | 2025-07-23 | 以多条局部虚拟运动下共同运动的像素生成对象分割代理。2 + 1 + 2 = 5 | 标准完成 | 仅报告：虚拟像素共动不支持实体级世界状态 |
| [Step-Audio 2](https://arxiv.org/html/2507.16632v1) | 2025-07-23 | 分开输入声学编码和语义/声学输出 token，在音频训练及外部工具 trace 上保持接口。2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 codec、任务和作者评估样本 |
| [TIMRUN / Thread-2](https://arxiv.org/html/2507.16784v1) | 2025-07-23 | 按完成子任务边界剪掉内层 token，保前缀并在紧缩后的位置/依赖下重算余下后缀。3 + 2 + 3 = 8 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 · 已完成子任务的 KV 重编码](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从统一保留到-workload-aware-eviction) |
| [Zebra-CoT](https://arxiv.org/html/2507.16746v1) | 2025-07-23 | 把文字 reasoning 与程序渲染或引用图像的 trace provenance 绑定，并在同基座上做视觉任务对照。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27 · 训练 provenance](../../../../books/part-04-training-system/27-data.md#从-sample-provenance-到训练生命周期-lineage) |
| [Finding Dori（防御分析）](https://arxiv.org/html/2507.16880v1) | 2025-07-24 | 检验减弱生成模型训练样本重复的措施是否只在局部评价的人口有效。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 评估对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [Multi-Domain Reasoning via RL](https://arxiv.org/html/2507.17512v1) | 2025-07-24 | 双域和三域分别对固定 checkpoint、数据配额与 prompt/课程做反例比较，隔离训练混合造成的退化。2 + 2 + 2 = 6 | 标准完成 | 仅报告：数据配额、模板与受限奖励的反例 |
| [Turing Eye Test](https://arxiv.org/html/2507.16863v1) | 2025-07-24 | 在简单符号图中分开空间定位、计数、模式理解，再比较同题采样与分布反例。2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 评估对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [Ultra3D](https://arxiv.org/html/2507.17745v1) | 2025-07-24 | 用低分辨率结构引导稀疏高分辨率几何并限制高层大部分注意访问到部件区域。2 + 1 + 2 = 5 | 标准完成 | 仅报告：部件分组仅核具体网格与 compute 工作点 |
| [Yume](https://arxiv.org/html/2507.17744v1) | 2025-07-24 | 把键盘增量标成相对相机姿态，条件化下一段视频并用有限适配器修复相邻段。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 · Rollout 评估](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#单次合理-rollout-之后评估条件分布是否对齐) |
| [verl v0.5.0](https://github.com/verl-project/verl/releases/tag/v0.5.0) | 2025-07-24 | AgentLoop beta 从 rollout server 管理自定义回合状态，分发先重复样本再切分 dispatch，异步训练另作原型。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 · 采样与优化单位](../../../../books/part-04-training-system/33-grpo.md#从允许异步到用算法不变量约束异步) |
| [Captain Cinema](https://arxiv.org/html/2507.18634v1) | 2025-07-25 | 用 interleaved keyframe planner 管语义长程记忆，再以多关键帧约束视频片段。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 · 轨迹与生成状态](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#并行与少步生成必须声明依赖轨迹和状态边界) |
| [GLiNER2](https://arxiv.org/html/2507.18546v1) | 2025-07-25 | 将实体、文本分类及父子属性 schema 共编码，用单次 encoder forward 而不是自回归生成。2 + 2 + 2 = 6 | 标准完成 | 仅报告：专用 encoder 提取路径与封闭 schema |
| [GSPO](https://arxiv.org/html/2507.18071v1) | 2025-07-25 | 对完成序列的 log-ratio 取平均再指数化，在 sequence score 上而非逐 token 判 clipping。3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 · 采样与优化单位](../../../../books/part-04-training-system/33-grpo.md#从允许异步到用算法不变量约束异步) |
| [SpecForge](https://www.lmsys.org/blog/2025-07-25-spec-forge/) | 2025-07-25 | 让 EAGLE-3 草稿训练在共驻 target 与离线物化 hidden state 间切换，并绑定部署验证工件。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48 · 草稿产物生命周期](../../../../books/part-05-inference-system/48-speculative-decoding.md#drafter-的演进从辅助模型到受治理的-serving-artifact) |
| [TeEFusion](https://arxiv.org/html/2507.18192v1) | 2025-07-25 | 把 teacher conditional/unconditional guidance 压成一条条件 embedding 给蒸馏后的单模型。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 · 轨迹与生成状态](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#并行与少步生成必须声明依赖轨迹和状态边界) |
| [TeleChat2 / 2.5 / T1 报告（中国电信）](https://arxiv.org/html/2507.18013v1) | 2025-07-25 | 从小模型配比试验推进较大训练，再分开评价基模、指令与推理模型。2 + 1 + 2 = 5 | 标准完成 | 仅报告：缺规模和数据配比可独立归因对照 |
| [vLLM v0.10.0](https://github.com/vllm-project/vllm/releases/tag/v0.10.0) | 2025-07-25 | 给 V1 实验异步调度与 GPU 执行的 overlap，局部 attention 对应独立 KV 消费要求。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`INFER-VLLM` [Ch50 · V1](../../../../books/part-05-inference-system/50-vllm.md#v1-案例中的稳定架构边界) |
| [Transformers 4.54.0](https://github.com/huggingface/transformers/releases/tag/v4.54.0) | 2025-07-26 | 将缓存读写抽象拆到各层，使不同注意力层按不同 cache layout 实例化。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 · Cache 状态](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#每次读取前必须满足的状态不变量) |

## 4. 证据与知识整合

### [CSD-VAR](https://arxiv.org/html/2507.13984v1)

北京 07-21 官方 New #299。§4.1–4.3 Eqs.8–12、§6 Tables 1–4。SVD 来自有限主题变体文本，仅去掉该子空间分量；每模型若干 block 加第一尺度使用的可训 K/V 记忆，付额外优化和推理状态。CSD-100、两个基座、尺度与秩消融仅支撑此任务的经验分离，不认证无内容泄漏和通用风格控制。Ch24 的层次条件生成和独立状态约束可承载。

### [Franca](https://arxiv.org/html/2507.14137v1)

北京 07-21 官方 New #363。§3.1–3.3/Fig.2–5、§4、§5.1–5.3 Table 2–4。按嵌套宽度分配独立预测头与 prototype，不保证不同层切片的物理计算同比减少；CyclicMask 换可见人口，RASA 的位置去相关另作后处理，不能把 ablation 的差额都归给聚类。IN-v2 与稠密任务对照受冻结 reader、图像规模、数据版本约束。Ch23 对多个消费头与表示信息绑定已覆盖。

### [Megatron Core 0.14.0rc2 与 0.13.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc2)

两条同项目发行流。07-21 [0.14rc1→rc2](https://github.com/NVIDIA/Megatron-LM/compare/core_v0.14.0rc1...core_v0.14.0rc2.patch) 的 34 份补丁第 7 份 !3499，把不要求生成新 token 的路径止于 Prefill，代码涉及 controller、不同 wrapper 与测试。07-26 [0.13.0 GA](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.0) 用 [rc3→GA](https://github.com/NVIDIA/Megatron-LM/compare/core_v0.13.0rc3...core_v0.13.0.patch) 八份补丁定点对照。第 3 份检查实际可 import 的 TE/Apex，再选择 TENorm/FusedLayerNorm/WrappedTorchNorm，避免 wrapper 能加载被误作底层依赖可用；仍需目标依赖及已编译运行验证。Mamba CP 和此前 PP1 Capture 已由 W26/W27 保存，不用重排 Changelog 计入。Ch40 已有并行约束与适配归口。

### [OpenBEATs](https://arxiv.org/html/2507.14129v1)

北京 07-21 官方 New #362。§2–4、§5 Tables 4、5、7。原 BEATs teacher/quantizer alternation 与多域语料、训练配置和 90M/300M scale 同时变化，不能把 probe 提升归因于一个训练信号。只采环境声、音乐、通用音频等设定，语音模型和大体量基线比较不可视为等 budget，不采用生物域。保留训练重现可得性的具名对照。

### [PhyWorldBench](https://arxiv.org/html/2507.13428v1)

北京 07-21 官方 New #56。§3.1–3.3/Table 2、§4.1–4.6/Table 3。数据来自受控文本与作者分类，有限人评与 VLM 的 CAP 比较显示语义相似会误导物理一致，自动指标非物理真值。即使相同 prompt，生成设定、可见类别与模型接口差异不等控制器可信；只报告生成评估，不纳入具体科学发现。

### [Archer 双 token 约束](https://arxiv.org/html/2507.15778v1)

§3.1–3.2/Alg.1、§4.1–4.3 Tables 1–5。以响应内部熵排序分组而非拿统一熵阈值做因果标签；低熵梯度仍存在，另外施加 KL 和较保守 clip。原模型、数据预算、数学与代码两类的对照支持特定配方，测试时间与 update overhead 分开。不同 KL/clip 组合结果不单调；高熵不是推理真值或可普遍屏蔽的错误标记。Ch33 token 级 credit 及熵代理已有具体控制链。

### [HBPO](https://arxiv.org/html/2507.15844v1)

§3.1–3.3 Alg.1、§4 Tables 1–2、§5.1 Tables 3–4。统一长度罚会压掉长轨迹。HBPO 在不同提示条件形成不同采样人口，分别比较预算内结果并施加跨组激励；提示限额不等硬解码约束。切换层数和自然/效率提示后差异显著，不把四层最佳说成数据集无关，生成、归一和截断仍计费。Ch33 分组条件、预算与优势估计 的基础合同已覆盖。

### [LAPO](https://arxiv.org/html/2507.15758v1)

§3.1–3.4、§4、§5.1–5.4 Tables 1–3。先探索不同有效长度，后用题内统计生成约束，测试不必逐题给预算提示。Qwen 数学任务的 Pass@1 与输出 token 共同报告，目标长度统计与换数据会变结果。无成功样本、尾部截断及难度分布移位削弱该估计，额外采样和训练消耗应计费。保留为已知分布下长度引导的具名比较。

### [Mistral Large 2 生命周期披露](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai/)

07-22 作者原稿的指标、指标解释与局限。一个 Large 2 阶段累计是至 2025-01 的模型相关统计口径，Le Chat 的 400-token 边际结果排除使用者终端，两者分母不同；电力地域、GPU embodied inventory 估算、CPU/冷却与制造分配须单列。现有 Ch70 已有 workload/externality 记账，但该厂商数据不能用于模型间直接排名或准确实时资源消耗。[ADEME 目录](https://librairie.ademe.fr/industrie-et-production-durable/8506-etude-d-impact-environnemental-de-mistral-ai.html)将 08-21 标为上线日，阅读入口返回 07-22 的 Mistral 法文说明。独立方法报告及明细仍待原件。目录事件由 W34 核对。

### [STITCH](https://arxiv.org/html/2507.15375v1)

§3.1–3.3/Fig.1–2、§4.1–4.3、§5 Table 1–2、§6。传统先完整思考再出声会推迟首声。Stitch-R 先出一段思考，Stitch-S 先出文本/语音；播放与生成重叠，模型内部仍自回归。训练依赖 GLM-4-Voice-9B 与冻结 codec，Table 1 首声是生成 token 数的代理，主结果按对齐文本而非波形评分。约 80 token/s 与 26 个声音 token 对应约 2 s 是该 A100 工作点，服务 stall、codec、并发及错误先说不可免费。现有 Ch23 的声学离散码与时序解释可承载，具体首声与任务权衡保留报告。

### [TensorRT-LLM 1.0.0rc4](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc4)

[#6133](https://github.com/NVIDIA/TensorRT-LLM/pull/6133) 的测试在二模型 speculative 配方内比较一次未复用、同一实例缓存已预热后再次请求相同 prompt 的输出，并在暂停重启清空 prepopulated prompt length，测试启用 reuse，greedy、batch=1、TRTLLM attention、带或不带 CUDA graph；不翻成不同 target 可直接互读缓存。[#5611](https://github.com/NVIDIA/TensorRT-LLM/pull/5611) 把 transceiver/formatter 的相关动作绑 session，[#5752](https://github.com/NVIDIA/TensorRT-LLM/pull/5752) 统一 PyTorch 配置归口。PyPI 与 GH 在北京同日，RC 不代表生产复现。原 1.0rc0 默认后端迁移不在本周重复评分，Ch49 execution plan / request identity 已覆盖。

### [TokensGen](https://arxiv.org/html/2507.15728v1)

§4.1–4.5、§5 Tables 1–2、App.C。To2V 在片段内消费冷凝 token；T2To 在较短 token 序列上做跨片段条件建模，再以邻段条件修补边界，缓解整段直接生成的时空开销。作者短/长视频比较与条件消融只支持其模型、片段和指标，不能把凝缩 token 推作任意时长一致、可交互世界记忆或推理省时。仅作压缩表征与分段生成的本地对照。

### [TrueMICL / DARA](https://arxiv.org/html/2507.15807v1)

§3.1 Alg.1、§3.2 Table 1、§4.1–4.5 Tables 2–3、App.A。缩放发生在 softmax 前，是学到的每示范图/头位置作用，不能把注意图归因为真实视觉推理。七任务、三开源基座，四示例与 text-only/LoRA 同表，仍有跨任务迁移下降，少参数不等于吞吐和所有视觉任务更好。Ch23 视觉证据缺失及多模态消费边界已承载该反例。

### [Dens3R](https://arxiv.org/html/2507.16290v1)

§3.1–3.3、§4.1–4.3 Tables 1–4、App.I。内参不变量训练与 coarse-to-fine 分别做消融，多个输出是联合表达可用性，不给真实相机标定完整性或普遍 metric depth。薄结构在 App.I 失败，点云、训练人口及多尺度计算都有限。仅报告相机条件与联合输出的工程取舍。

### [ExpTeach](https://arxiv.org/html/2507.16713v1)

§4.1–4.4 Alg.1、§5 Tables 2–4。规划与 success detector 共用 GPT-4o，而检测结果不是独立物理真值；成功后摘要还受错误判定污染。ANYmal 与有限多次试验只说明具名夹持任务，Table 4 是动作规划正确而非端到端真机成功，局部检索收益需承担重复尝试与错误记忆。Ch26 执行确认、失败恢复和观察定义已覆盖。

### [FlashInfer 0.2.9rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.9rc1)

GH 07-23 RC 说明，PyPI 07-24。[#1254](https://github.com/flashinfer-ai/flashinfer/pull/1254) 修 `forward_return_lse` 向下传 K/V scale，[#1242](https://github.com/flashinfer-ai/flashinfer/pull/1242) 列 FP8 Q/K/V 和 FP8 输出运行路径，#1258 只限具名 TRT MLA MTP。0.2.8 GH 07-15 已有正文，07-22 PyPI 新渠道发布单独记，不把旧内核再计分。RC 的架构、编译 cubin、shape/scale、数值误差与运行支持皆需分别验证，缺实际 GPU 验收，仅保留实施边界。

### [PUSA V1.0](https://arxiv.org/html/2507.16116v1)

§2.2–2.3、§3.1–3.4 Tables 1–2。向量时间参数不是简单剪裁同一视频步，单帧路径可异步推进且共享视频模型继续建模跨帧相关。原 Wan 配置的 rank、迭代与去噪步数互相制约；VBench I2V 与作者训练费用不能推到重训成本、端到端性能或任意运动。Ch24 diffusion/flow 的非统一噪声时程已有可对照的条件接口。

### [Re:Form / Dafny](https://arxiv.org/html/2507.16331v1)

§2.1–2.4、§3.1–3.3、§4。仅采正常软件验证：单靠检查器接受会容许过弱规约，另用可测试的语义覆盖代理并单列程序组合、规约生成两阶段。在作者构造 Dafny 类型与验证器下，参考规约来自会失准的模型，Table 3 中可验证率与强度不互为充分条件。Ch66 合法终态、规则口径与能力分开验收已覆盖。

### [SGLang 0.4.9.post3 / post4](https://pypi.org/project/sglang/0.4.9.post3/)

[post2→post3](https://github.com/sgl-project/sglang/compare/v0.4.9.post2...v0.4.9.post3.patch) 的动态 adapter 更新及驱逐路径保护，和 07-26 [post3→post4](https://github.com/sgl-project/sglang/compare/v0.4.9.post3...v0.4.9.post4.patch) [#8261](https://github.com/sgl-project/sglang/pull/8261) 分角色。后者把可复用的名字/路径解析为唯一的生成期 ID，后端以该 ID 查表，加载成功后才进入 registry；`acquire` 尚无计数，不能宣称已完整交付 overlapped update 或 prefix cache 隔离协议。另 #8264 HiCache I/O 与 #8288 针对路径变更保留到精确 patch，不推线上收益。Ch51 已覆盖 cache identity 含 adapter 与 generation readiness。

### [Spelke segments](https://arxiv.org/html/2507.16038v1)

§3 的相机/物体运动分离、反事实多未来与 §4 的分割比较、§5。干预来自视频生成器，重复一致只给有限视觉 grouping 证据；结果依赖相机估计、候选先验及模型是否真的能分辨隐藏边界，不给真实环境动力学。物理结论不采，算法对照只保留报告。

### [Step-Audio 2](https://arxiv.org/html/2507.16632v1)

§3.1–3.4、§4 Tables 1–6。统一音频条件到主干，不等各输出共享一个 codec 或真实语用真值。合成语音/工具对话、人工和模型评价各有来源；Table 5 对手有文本输入，语音与文本工具成功率不直接同条件。没有同预算组件解耦实验和部署时延，不把规模或工具数升为长期机制。

### [TIMRUN / Thread-2](https://arxiv.org/html/2507.16784v1)

§2.1–2.2、§3.1 Fig.3 Eq.1、§3.2、§4.1–4.3 Tables 1–3/Fig.5。已完成同层结论与可选短剪枝栈负责语义视图，单 token page 支持不同请求的物理回收；仅回收页不会重建后缀位置或可见历史，需保首段、extend 重算未删后缀，直接工具调用是另一接口。小模型合成训练、JSON 层级及选择性剪枝同为前提；作者原生/调优 runtime 对照及裁剪/重编译的尾部费不支持无损或所有 Agent 通用。既有旧摘要把它误作窗口满后写 checkpoint，已由正文纠正。

### [Zebra-CoT](https://arxiv.org/html/2507.16746v1)

§3 Fig.3、§4.2–4.4、§5 Table 2、App.A/C。处理通用视觉数据：模板生成/筛选、原图/插入占位符以及 VLM 补写明确区分，出图的示例不能证明每一步利用真值。Anole 的对照同名基座且评估 prompt 同约束，表头列七项（caption 自称八项），VisuLogic 8.50→21.80；Bagel-7B 样例不当独立量化。8 H200 的具名训练、检验者及对照未隔离 VLM 补写和图像混合因素，不采用学科应用或物理真值。Ch27 对合成数据 provenance、轨迹收录和拆分的判据已覆盖。

### [Finding Dori（防御分析）](https://arxiv.org/html/2507.16880v1)

07-24 官方 New，见附录日期。仅防御证据 §4.1–4.2 Figs.2–3 与 §5.2。有限扩散模型中，同一重复样本可对应多种激活，局部权重一致率非删除证书；缓解与普通生成效用需分别评估。无跨模型或永久删除保证，测的是生成相似度代理，不扩写样本提取或重现方法。Ch66 评价域和指标代理边界已覆盖。

### [Multi-Domain Reasoning via RL](https://arxiv.org/html/2507.17512v1)

§2–6、§8 和表格。三域混合改变各域样本数与奖励分布，整体平均上升可伴随单域峰值下降，部分奖励还会在 KK 上退化。只支持其模型、合成任务与配方，不能从共享最优点推出可泛化推理增长。具体数据与模板结论局部保留。

### [Turing Eye Test](https://arxiv.org/html/2507.16863v1)

07-24 官方 New，见附录日期。§2 Table 1、§3 Fig.4–7、§4/App.A.5。合成小任务更容易控视觉证据；pass@32 只给同题多次尝试，不能代替可靠视觉定位，Grad-CAM 观察不是原因分解。Ch66 数据分布、单次/多试预算与可观测评价分别定边界，不采用一般视觉能力否定。

### [Ultra3D](https://arxiv.org/html/2507.17745v1)

§4 Fig.4、§5/§6。Part attention 仍保留小比例全连接同步部件外观，在高分辨率设定里缩小计算人口；网格和 sparse voxel 分辨率互不等价。只在具名 object generation 试验与遮挡/细节局限内保留，不能升格为物理世界建模。

### [Yume](https://arxiv.org/html/2507.17744v1)

§4、§5、§6 的受控运动/长程比较与算法。离散 pose 刻度比自由文字直接，但其量化误差、遮罩条件、滚动历史和作者重叠拼接费用不能省略。实验测视频轨迹、控制和观感，未证实闭环物理、全局空间一致或保持全部遮挡后状态。Ch25 的可控 rollout 与世界状态边界已覆盖。

### [verl v0.5.0](https://github.com/verl-project/verl/releases/tag/v0.5.0)

发布制品与 GitHub 公告均北京 07-24。[#2124](https://github.com/verl-project/verl/pull/2124) 的 rollout server/agent loop 入口分开任务扩展、并发生成、返回训练张量与 ChatScheduler 迁移；并非原生训练循环同时独立推进。[#2324](https://github.com/verl-project/verl/pull/2324) `repeat→chunk→dispatch` 改原 grouping，重排必须保留题组 ID、优势分组和随机性，不会自动改 objective，也有调用方兼容变化。one-step-off 异步是带限定陈旧度的 recipe prototype，不授任意并行拓扑、模型或步差等价。Ch33 已把 rollout 身份、中间状态及 admission gate 与 loss 对齐。

### [Captain Cinema](https://arxiv.org/html/2507.18634v1)

§3.1–3.3、§4 和 §5。GoldenMem 对较早帧逐级降采样，剪辑规划模型与合成器承担不同状态；局部注意、后段全局上下文与稳定角色提示共同变化。图像/剪辑质量受数据源、历史压缩与 over-segmented shots 限制，成本、叙事一致和任意长生成未验证。Ch24 的层次条件/帧级生成已覆盖。

### [GLiNER2](https://arxiv.org/html/2507.18546v1)

§2 schema 构造及 App.A scoring、§3 Tables 1–3、§4。接口可合并一次请求中的多提取任务，typed score 不能代替通用生成/后续业务验证；小 encoder 可便宜但不同任务和模型预算不等，classification 结果仍落后更大的闭源参照。仅报告专用状态/业务边界。

### [GSPO](https://arxiv.org/html/2507.18071v1)

§2–4 Eqs.1–7、§5.1–5.3 Fig.1–2。每条 response 一个组相对 advantage，ratio 是 token 比的几何均值，不是未归一的联合概率比或标准无偏 IS。实现节讨论 MoE 路由不一致，作者 Qwen MoE 配方及放大 training run 只作受限稳定性证据；归因须隔离采样、routing 与并行，训练/推理 cost 不由收敛曲线获得。Ch33 GSPO 定义及 probability ratio 分层已有承载。07-27 作者博文是同家族后续解读。

### [SpecForge](https://www.lmsys.org/blog/2025-07-25-spec-forge/)

发布稿的 Training modes / Experiments / Availability。在线 target 输出期间消费其 feature，离线只物化一次但耦合 target、模板与 feature 版本。实际草稿树参数为 `topk=8`、`num-draft-tokens=10` 与 steps，报告采用 Llama 4 Scout/Maverick、ShareGPT 与 UltraChat 320K 训练数据及 MT-Bench；宣称的 2.0/2.18x 是此工作点 SGLang 作者结果，不是独立 draft loss 或跨负载 SLO。Ch48 已将双路径、TB 级缓存与 target identity 放在 artifact lifecycle 的同一论证中。

### [TeEFusion](https://arxiv.org/html/2507.18192v1)

§3–5、§6 的两个 teacher 家族和权重对照、§7/Fig.7。推理省第二次 denoiser 评估需要蒸馏得到的 student，不能在任意已有权重直接线性混合输入等同 CFG。分开统计 text encoder、过 guidance 的输出质量和实际步数，某些条件会偏色/失真。Ch24 guidance/蒸馏的双次代价和条件失效已有覆盖。

### [TeleChat2 / 2.5 / T1 报告（中国电信）](https://arxiv.org/html/2507.18013v1)

原文 architecture / pre-training / post-training / engineering 章节。机构为 China Telecom（报告署名），旧报告名称与其他机构同名工件分开辨认。数据组成试探在 3B/10B，不能归因为 115B 独立对照；训练规模、采样影响、调分和基准差异均缺同条件反事实。仅保留明确公开的工程过程。

### [vLLM v0.10.0](https://github.com/vllm-project/vllm/releases/tag/v0.10.0)

07-20 rc1 → 07-24 rc2 → 07-25 正式；正式版技术证据不视作两个 rc 都有。[#19970](https://github.com/vllm-project/vllm/pull/19970) 的开关在提交及调度结果支持范围内解耦；该 patch 的 config 排除 uni executor 与 PP>1；约束生成及其它运行路线也须单独验收。[#19351](https://github.com/vllm-project/vllm/pull/19351) 把 chunked-local 并入 hybrid group 的 allocation/复用计算。[#20511](https://github.com/vllm-project/vllm/pull/20511) 定版参数需同时约定 canonical CBOR、SHA-256 取 64bit 及 seed，跨语言编码一致不证明 cache 实际兼容。Ch50 V1 token work、GPU 执行与独立身份条件已承载。

### [Transformers 4.54.0](https://github.com/huggingface/transformers/releases/tag/v4.54.0)

[#39106](https://github.com/huggingface/transformers/pull/39106) 及定版 KV caching 节。各层 CacheLayerMixin 管 update 和存储期限，Cache/processor 管组装与部分量化/offload 路径；依调用方的过去状态、配置、各层 attention 和位置判定，移植旧一维模型级 cache tuple 需回归。4.53.3 为窄维护；07-23 Ernie 预览先曝光 adapter，不把模型或 preview 当新缓存家族。4.54 同期 Serve Responses/ASR/VLM 只是具名入口，不证实多模型的生产 SLO。Ch45 已有 hybrid KV 的不同层所需状态与对象身份。

## 5. 缺口与下一步

以下是本窗终态保留项，已与采用范围隔离，不支持正面证据、Books 或无遗漏断言。仅在取得对应原件或授权时定点重开。

- 整源 Hunyuan 与明确停止的指定 Google OpenReview 家族继续沿原授权状态；需用户明确授权并给原始身份后才恢复。
- [七份日报的来源与各自 §5](./_sources/DAILY_REUSE.md)保留精确历史目录缺段、不可审正文与首公开争议。Hunyuan 之外，OpenAI、Anthropic、Google、Meta、DeepSeek、Moonshot、Z.ai、ERNIE、小米、MiniMax 的具体原日期切片按适用 Daily 定点恢复。可采用同身份首方具日期正文/工件或能定位同周的官网历史条目，不能用当前目录替换。
- [Ai2、BFL、PI、Reflection、Thinking Machines、EverMind 的每周缺段](./_sources/WEEKLY_ORG.md)分别需要同时期官网列表或可定日具名原始发布。PI 主页历史请求 429，不能用较早 VLA 正文当作本窗阴性覆盖。
- GR-3 的 07-21 Seed 卡只给 linked-paper 目录标签，如有带日期且同核心的独立早稿，只重开 [07-21 日期边界](./_sources/ARCHIVE_DELTA.md#日期修复与窗口边界)。07-22 版本的作者与官方 New 仍已验收。

窗外交接。07-27 GSPO 作者解读归 W31 的同族判断，07-29 `2507.19635` 与 08-06 `2508.02694` 已各有 [对应 Daily](./_sources/ARCHIVE_DELTA.md#日期修复与窗口边界)，08-21 ADEME 目录事件归 W34。

## 6. 复核

复核者：`/root`，独立于周报作者 `/root/weekly_projects`。
结论：通过

核验七份实际日窗、111 条原记录、110 个家族键，检查周级入口的分页、窗口、停止位置和 Daily 定点材料复用。逐项核 37 个本窗增量的精确版本、准入、必要证据、反例及 Books 处置。重点复核 07-23/24 原 New 的互证、五个 W29 交接身份、Zebra-CoT 恢复的精确 v1（表题与列数冲突）、vLLM 三个相邻发布工件及异步调度约束、TensorRT-LLM 复用实验与请求身份、GSPO 序列比值、SpecForge 的目标工件边界。补正 Ai2 07-22 是早稿同族介绍，修正 ADEME 08-21 是目录日期且可读文档回指 07-22。前置日期条件和受阻的机构列表仍隔离。

对旧名单的范围、重复/纠错、已停止项和防御证据分层复核，普通排除抽核语音数据 Balalaika、07-22 报告 GR-3、Kimi 仓库与后续 arXiv 日期、Efficient Agents 两周边界及原稿里的协议、工具评价条目。普通尾部未逐篇重复审阅。TIMRUN 写前与写后独立核验 exact v1 Fig.3、Eq.1、Table 1 和 Ch45 实际一段，保持旧稿及索引对象 bc8b61d6cc2aa49b42e8bc162303fe19cd09c763。修复两处 Books 章节锚点。V3、Markdown 内链及锚点、工作树和暂存差异的空白检查通过。
