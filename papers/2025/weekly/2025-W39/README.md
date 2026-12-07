# Weekly Research — 2025-W39

**规范：** V3
**窗口：** 2025-09-21 ～ 2025-09-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T12:58:40+08:00

## 1. 结论

矩阵优化的可行方向和更新后权重的可用状态要分别验收。Modular Manifolds 的切向约束、谱预算与数值回缩已整合 Ch28。1.0.0 的 GA API 与之前的 1.1 预览并存。FlashInfer 的核预览、plan 输入与 cubin 并发下载属于不同条件。本周的评估材料分别检查流式延迟、逐项 rubric 和可控数值反例。

七份 Daily 的补充窗口恰好覆盖 09-21～27。原表 250 行，250 个精确家族投影键，继续复用实际日证，保留旧窗口的原归属。周级审阅 27 个家族（深入 6、标准 21）。其中 4 项重要修订不再计分。Books 整合 1 项、已有覆盖 26 项。

## 2. 来源覆盖

[每日补充窗和已验日证](./_sources/DAILY_REUSE.md) · [旧稿差额及前周交接](./_sources/PAPER_DELTA.md) · [每周机构](./_sources/WEEKLY_ORG.md) · [工程与触发](./_sources/WEEKLY_PROJECTS.md)

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [逐日结果及保护范围](./_sources/DAILY_REUSE.md#来源逐日结果)。 | 已检查 | 按日报的历史区间及具体材料证据。 |
| SRC-ANTHROPIC | [逐日结果及保护范围](./_sources/DAILY_REUSE.md#来源逐日结果)。 | 已检查 | 按日报的历史区间及具体材料证据。 |
| SRC-GOOGLE-AI | [逐日结果及保护范围](./_sources/DAILY_REUSE.md#来源逐日结果)。 | 受阻 | 日报 09-22、24、25、26、27、28 的历史子源或具名条件沿日报 §5。 |
| SRC-META-AI | [逐日结果及保护范围](./_sources/DAILY_REUSE.md#来源逐日结果)。 | 受阻 | 日报 09-24、26、27、28 的历史子源或具名条件沿日报 §5。 |
| SRC-QWEN | [逐日结果及保护范围](./_sources/DAILY_REUSE.md#来源逐日结果)。 | 已检查 | 按日报的历史区间及具体材料证据。 |
| SRC-DEEPSEEK | [逐日结果及保护范围](./_sources/DAILY_REUSE.md#来源逐日结果)。 | 受阻 | 日报 09-24 的历史子源或具名条件沿日报 §5。 |
| SRC-MOONSHOT | [逐日结果及保护范围](./_sources/DAILY_REUSE.md#来源逐日结果)。 | 已检查 | 按日报的历史区间及具体材料证据。 |
| SRC-TENCENT-HUNYUAN | [逐日结果及保护范围](./_sources/DAILY_REUSE.md#来源逐日结果)。 | 受阻 | 混元整源及已识别同身份沿用户停止，无本次访问。 |
| SRC-ZAI | [逐日结果及保护范围](./_sources/DAILY_REUSE.md#来源逐日结果)。 | 受阻 | 日报 09-22、23、24、25、26、27、28 的历史子源或具名条件沿日报 §5。 |
| SRC-BYTEDANCE-SEED | [逐日结果及保护范围](./_sources/DAILY_REUSE.md#来源逐日结果)。 | 受阻 | 日报 09-22、24、26、28 的历史子源或具名条件沿日报 §5。 |
| SRC-BAIDU-ERNIE | [逐日结果及保护范围](./_sources/DAILY_REUSE.md#来源逐日结果)。 | 已检查 | 按日报的历史区间及具体材料证据。 |
| SRC-XIAOMI-MIMO | [逐日结果及保护范围](./_sources/DAILY_REUSE.md#来源逐日结果)。 | 受阻 | 日报 09-22、23、24、25、26 的历史子源或具名条件沿日报 §5。 |
| SRC-MINIMAX | [逐日结果及保护范围](./_sources/DAILY_REUSE.md#来源逐日结果)。 | 受阻 | 日报 09-26、27、28 的历史子源或具名条件沿日报 §5。 |
| SRC-ARXIV | [逐日结果及保护范围](./_sources/DAILY_REUSE.md#来源逐日结果)。 | 受阻 | 七个获授权的补充窗与公布日归属。旧稿 48 ID 和 W38 三十六条交接定点，不能由 New 回传不足给全历史签发。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 09-09 融资 → 10-24 Studio，两侧覆盖所见官方日期段。 | 已检查 | 只指新闻中可见区间，融资不支撑模型或系统变更。 |
| SRC-AI2 | [Research 第55–63条](https://allenai.org/research?o=54) 09-16 Fluid Benchmarking → 10-01 Asta DataVoyager。主 [Papers](https://allenai.org/papers) 历史段需另证。 | 受阻 | 所见新闻夹窗未命中，不能替代论文列表。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 05-29 Kontext → 11-25 FLUX.2。对 [Blog](https://bfl.ai/blog) 当前可见段与单篇［Kontext］检查，不拿 2026 历史页冒充 2025。 | 受阻 | 技术 Research 两侧成立，Blog 的本窗一级历史切片尚不可定。 |
| SRC-PHYSICAL-INTELLIGENCE | [Blog](https://www.pi.website/blog) 当期旧段 429。05-28 Knowledge Insulation 具名早侧可证。 | 受阻 | 需本窗自己日期段或具名发布。限制不支持零命中。 |
| SRC-WORLD-LABS | [Research／Insights](https://www.worldlabs.ai/blog) 09-16 Bigger and Better Worlds → 10-16 RTFM。09-16 原文角色沿 W38。 | 已检查 | 有限官方两侧与日期段。无具名独立机制。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 三项可见，2025-07-03 → 2026-07-26。 | 已检查 | 就在所见官方入口内。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 与 [News](https://reflection.ai/news) 所见同年切片不连续，08-09 的具名原件只作早侧证，当前 Newsroom 非 2025 历史索引。 | 受阻 | 需当期原始入口或具名原文查询。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 2026-03-10 开始有正式机构公告。 | 不适用 | 本期早于可证存在。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 09-10 Nondeterminism → 09-26 [Modular Manifolds](https://thinkingmachines.ai/blog/modular-manifolds/) → 09-29 LoRA Without Regret。 | 已检查 | 09-26 初文独立证，可与较早 modular norm / duality 分开。09-29 交后窗。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 08-27 Environments Hub → 10-27 Open-Source Environments Program。 | 已检查 | 已查正式技术档案的所见连续区间。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 09-17 JST CUDA 更新 → 09-25 JST [ShinkaEvolve](https://sakana.ai/shinka-evolve/) → 10-03。Shinka 原 HTML 是 09-25 00:00+09:00，即 09-24 23:00 BJT。 | 已检查 | 框架首次披露、后来 arXiv 详稿和原 Daily 判定分开。 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 机构 2026-05 公开，后续研究 06 起。 | 不适用 | 在机构公开史之前。 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 2025-12-01，[Publications](https://www.mindlab.im/publications) 2026-05-12 为已见历史早端。 | 不适用 | 早于可证机构入口。 |
| SRC-SAND-AI | [Research](https://sand.ai/research/) 04-21 MAGI-1。[MagiAttention](https://github.com/SandAI-org/MagiAttention/releases?page=2) 09-18 v1.1.0 的正式 release 与 11-05 v1.2.0 邻段。 | 已检查 | 09-18 release 沿 W38。有界 release 查询不替代未公开提交。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 可见最近的历史下限 09-30。EverOS 首个记录显著晚于本窗。 | 受阻 | 需当周历史记录或独立可定日原文。 |
| SRC-METR | [Research](https://metr.org/research/) 08-20 AI R&D Pilot → 10-14 MALT。[Updates](https://metr.org/updates/) 08-12 科学传播 → 10-23。Notes 另核可见列表。 | 已检查 | 保官方已读边界，未复用之后文章的方法作为此前机制。 |
| SRC-PYTORCH | [1 页](https://github.com/pytorch/pytorch/releases?page=1) 10 项、[2 页](https://github.com/pytorch/pytorch/releases?page=2) 10 项。[v2.8.0](https://github.com/pytorch/pytorch/releases/tag/v2.8.0) 08-07 → [v2.9.0](https://github.com/pytorch/pytorch/releases/tag/v2.9.0) 10-16。 [PyPI torch](https://pypi.org/pypi/torch/json) 2.8.0 08-06 → 2.9.0 10-15。 | 已检查 | 只扫描正式版本和可得包边界。 |
| SRC-MEGATRON-LM | [3 页](https://github.com/NVIDIA/Megatron-LM/releases?page=3) 10 项。[core_v0.13.1](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.1) 08-13 → [25.09-alpha.rc1](https://github.com/NVIDIA/Megatron-LM/releases/tag/25.09-alpha.rc1) 10-03。 [PyPI megatron-core](https://pypi.org/pypi/megatron-core/json) 0.15.0rc4 09-15 → 0.15.0rc5 09-22 → 0.15.0rc6 09-29。 [exact tag](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.15.0rc5) 与 [原 wheel](https://pypi.org/pypi/megatron-core/0.15.0rc5/json) 定点互证。 | 已检查 | 0.15.0rc5 的 PyPI 和 tag 独立角色，对读 !3805/!3855 的必要文件。 |
| SRC-DEEPSPEED | [3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) 10 项。[v0.17.6](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.6) 09-20 → [v0.18.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.0) 10-08。 [PyPI deepspeed](https://pypi.org/pypi/deepspeed/json) 0.17.6 09-20 → 0.18.0 10-08。 | 已检查 | 按公开版本上下界。 |
| SRC-VERL | [1 页](https://github.com/verl-project/verl/releases?page=1) 10 项。[v0.5.0](https://github.com/verl-project/verl/releases/tag/v0.5.0) 07-24 → [v0.6.0](https://github.com/verl-project/verl/releases/tag/v0.6.0) 10-15。 [PyPI verl](https://pypi.org/pypi/verl/json) 0.5.0 07-24 → 0.6.0 10-16。 | 已检查 | 按正式 release 和首包。 |
| SRC-VLLM | [4 页](https://github.com/vllm-project/vllm/releases?page=4) 10 项。[v0.10.2](https://github.com/vllm-project/vllm/releases/tag/v0.10.2) 09-13 → [v0.11.0](https://github.com/vllm-project/vllm/releases/tag/v0.11.0) 10-03。 [PyPI vllm](https://pypi.org/pypi/vllm/json) 0.10.2 09-14 → 0.11.0 10-04。 | 已检查 | v0.10.2 沿 W37，v0.11.0 归下一周。 |
| SRC-SGLANG | [4 页](https://github.com/sgl-project/sglang/releases?page=4) 10 项。[v0.5.2](https://github.com/sgl-project/sglang/releases/tag/v0.5.2) 09-12 → [v0.5.3](https://github.com/sgl-project/sglang/releases/tag/v0.5.3) 10-07。 [PyPI sglang](https://pypi.org/pypi/sglang/json) 0.5.3rc0 09-15 → 0.5.3rc2 10-06。 | 已检查 | 0.5.2 的早期工件不由此窗引用而记新分。 |
| SRC-TRITON-LANGUAGE | [1 页](https://github.com/triton-lang/triton/releases?page=1) 8 项。[v3.4.0](https://github.com/triton-lang/triton/releases/tag/v3.4.0) 07-31 → [v3.5.0](https://github.com/triton-lang/triton/releases/tag/v3.5.0) 10-21。 [PyPI triton](https://pypi.org/pypi/triton/json) 3.4.0 07-31 → 3.5.0 10-14。 | 已检查 | Triton 编译器，不由同名 Server release 认定。 |
| SRC-FLASHINFER | [34 页](https://github.com/flashinfer-ai/flashinfer/releases?page=34) 10 项、[35 页](https://github.com/flashinfer-ai/flashinfer/releases?page=35) 10 项。[v0.3.1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.3.1) 09-05 → [nightly-v0.4.0-20251008](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.4.0-20251008) 10-08。 [PyPI flashinfer-python](https://pypi.org/pypi/flashinfer-python/json) 0.4.0rc1 09-19 → 0.4.0rc2 09-23 → 0.4.0rc3 09-25 → 0.3.1.post1 09-26 → 0.3.0.post1 09-26 → 0.4.0rc4 10-03。 | 已检查 | rc2/rc3 和 0.3.0/1.post1 实际工件，各自相邻精确补丁。 |
| SRC-NCCL | [2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 项。[v2.28.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.3-1) 10-07。 [PyPI nvidia-nccl-cu12](https://pypi.org/pypi/nvidia-nccl-cu12/json) 2.28.3 09-06 → 2.28.7 10-22。 [NVIDIA 发布说明串](https://docs.nvidia.com/deeplearning/nccl/release-notes/index.html) 内含 2.27.7 与上下版本，无本窗独立新文首日。 | 已检查 | GitHub 早段不可见，使用 NVIDIA release notes 及 PyPI 相邻版作为实现工件边界。 |
| SRC-HF-TRANSFORMERS | [6 页](https://github.com/huggingface/transformers/releases?page=6) 10 项。[v4.56.2](https://github.com/huggingface/transformers/releases/tag/v4.56.2) 09-17 → [v4.57.0](https://github.com/huggingface/transformers/releases/tag/v4.57.0) 10-04。 [PyPI transformers](https://pypi.org/pypi/transformers/json) 4.56.2 09-19 → 4.57.0 10-04。 | 已检查 | 可见官网和包发行的相邻时间段。 |
| SRC-KSERVE | [2 页](https://github.com/kserve/kserve/releases?page=2) 10 项。[v0.16.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc0) 09-15 → [v0.16.0-rc1](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc1) 10-20。 | 已检查 | 读取相邻项目发行。 |
| SRC-RAY | [3 页](https://github.com/ray-project/ray/releases?page=3) 10 项。[ray-2.49.2](https://github.com/ray-project/ray/releases/tag/ray-2.49.2) 09-20 → [ray-2.50.0](https://github.com/ray-project/ray/releases/tag/ray-2.50.0) 10-11。 [PyPI ray](https://pypi.org/pypi/ray/json) 2.49.2 09-20 → 2.50.0 10-11。 | 已检查 | 仅官方 release 与正式工件。 |
| SRC-MCP | [1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 项。[2025-06-18](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-06-18) 06-19 → [2025-11-25-RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25-RC) 11-15。 | 已检查 | 以正式协议发布日期作范围。旧稿 MCPMark 正式公告不在此窗。 |
| SRC-TENSORRT-LLM | [6 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=6) 10 项。[v1.1.0rc5](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0rc5) 09-18 → [v1.0.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0) 09-24 → [v1.2.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc0) 09-30。 [PyPI tensorrt-llm](https://pypi.org/pypi/tensorrt-llm/json) 1.1.0rc5 09-17 → 1.0.0 09-24 → 1.2.0rc0 09-30。 | 已检查 | 1.0.0 GA 和较早 1.1.0rc 是平行角色，按 1.0rc6→GA exact 175 项。保正式 known issue 边界。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) 10 项。[v0.5.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.5.0) 09-19 → [v0.5.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.5.1) 10-14。 | 已检查 | 正式 release 的相邻日期。 |
| SRC-DEEPEP | [DeepEP release 官方列表](https://github.com/deepseek-ai/DeepEP/releases) 仅一页 v1.2.1（09-16）。按 TensorRT-LLM 1.0 分支接入说明及现有算法组件追踪。 | 已检查 | 包装 release 没有独立上游算法或生产兼容性证据。 |
| 表外：[ShinkaEvolve](https://sakana.ai/shinka-evolve/) | 作者 HTML、精确 v1 §§3–5 的普通目标、及 09-26 Daily 具名时区排除对读。 | 已检查 | 不纳采 Agent 攻击、漏洞或外部真实执行路径。 |
| 表外：[Seedream 技术报告](https://arxiv.org/pdf/2509.20427v1?download=1) | v1 HTML 404，普通 PDF 请求头和实下载长度不足后，完整读取 32,648,874 bytes 的精确 PDF。 | 已检查 | 只增加公开 PE draft 的实际设计，不把作者无 PE 的计时移给启用 PE 路径。 |
| 补检：[官方公告历史回放](https://archive.org/wayback/available) | 09-22～30 只看具名 cs/new，实际 09-26 507 New /47 Cross /387 Replacement。 | 检索受限 | 其他日的无正文指针不能用作覆盖。实际有效 DataCite 联合日期和 Daily 定点结果保留在差额表。 |
| SRC-MLCOMMONS | 已作候选与发布触发判断。 | 未触发 | 无当窗额外入口。 |
| SRC-STANFORD-CRFM | 已作候选与发布触发判断。 | 未触发 | 无当窗额外入口。 |
| SRC-LM-EVAL-HARNESS | 已作候选与发布触发判断。 | 未触发 | 无当窗额外入口。 |
| SRC-MLSYS | 已作候选与发布触发判断。 | 未触发 | 无当窗额外入口。 |
| SRC-USENIX | 已作候选与发布触发判断。 | 未触发 | 无当窗额外入口。 |
| SRC-JAX | 已作候选与发布触发判断。 | 未触发 | 无当窗额外入口。 |
| SRC-LLAMA-CPP | 已作候选与发布触发判断。 | 未触发 | 无当窗额外入口。 |
| SRC-TORCHTITAN | 已作候选与发布触发判断。 | 未触发 | 无当窗额外入口。 |
| SRC-KUBEFLOW | 已作候选与发布触发判断。 | 未触发 | 无当窗额外入口。 |
| SRC-LLM-D | 已作候选与发布触发判断。 | 未触发 | 无当窗额外入口。 |
| SRC-GATEWAY-INFERENCE | 已作候选与发布触发判断。 | 未触发 | 无当窗额外入口。 |
| SRC-KUEUE | 已作候选与发布触发判断。 | 未触发 | 无当窗额外入口。 |
| SRC-DEEPGEMM | 已作候选与发布触发判断。 | 未触发 | 无当窗额外入口。 |
| SRC-A2A | 已作候选与发布触发判断。 | 未触发 | 无当窗额外入口。 |
| SRC-OPENREVIEW | [原日报触发](./_sources/DAILY_REUSE.md#来源逐日结果)。 | 受阻 | 用户指定 Google 项及其它既有原件访问限制按原记录。 |
| 表外：[MinerU](https://opendatalab.github.io/MinerU/zh/reference/changelog/) | 定点核 09-19 权重、2.5.4 09-26 作者正文及 09-29 arXiv。 | 已检查 | 三种工件角色分开，仅处理具名材料。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Megatron Core 0.15.0rc5](https://pypi.org/project/megatron-core/0.15.0rc5/) | 2025-09-22 | 重要修订，不重复评分。混合滑窗和全局 attention 需逐层选 mask，动态 engine 把暂缓和不可接纳放进事件日志。 | 深入完成 | 已有覆盖：`TRAIN-MEGATRON` [Ch40 · 并行与捕获](../../../../books/part-04-training-system/40-megatron.md) |
| [Audio-Conditioned Diffusion LLMs for ASR](https://arxiv.org/html/2509.16622v1) | 2025-09-23 | 语音条件下对已有 ASR 文本掩码重修，与 diffusion 直接 decode 按错误和实时因子分账。2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 · 表示界面](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#连续表示离散表示与混合表示) |
| [Better Late Than Never（实时语音翻译的时延量尺）](https://arxiv.org/html/2509.17349v1) | 2025-09-23 | 区分真实语音流传达时延与裁成短段后的任务终止信号。2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 评价对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [CogAtom](https://arxiv.org/html/2509.17318v1) | 2025-09-23 | 用先修原子有向图约束合成题的组合，再把输出难度与模板可用性分开。2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 · 数据来源和消费](../../../../books/part-04-training-system/27-data.md#数据分布就是优化权重) |
| [Decoding Uncertainty](https://arxiv.org/html/2509.16696v1) | 2025-09-23 | 信心估计随实际 sampler 与后训练变化，必须冻结解码和任务人口才可比较。2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 评价对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [EpiCache](https://arxiv.org/html/2509.17396v1) | 2025-09-23 | 建立多个面向固定 episode medoid 的有损 KV 版本，再由 query 选择消费者。2+2+2=6 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 · 缓存生命周期](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#kv-cache-的生命周期) |
| [FESTA](https://arxiv.org/html/2509.16648v1) | 2025-09-23 | 同一语义变换检一致性，变化后应改答案的互补变换检敏感性。2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 评价对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [FlashInfer 0.4.0rc2–rc3 与 0.3.x.post1](https://github.com/flashinfer-ai/flashinfer/compare/v0.4.0rc1...v0.4.0rc3.patch) | 2025-09-23 | 重要修订，不重复评分。明确 RC 的独立归约和 decode planner 接口，以及两个稳定线补丁的并发 cubin 锁生命周期。 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 · 计划和消费](../../../../books/part-05-inference-system/49-tensorrt-llm.md#execution-plan-先拥有-state再选择-kernel) |
| [HAPO](https://arxiv.org/html/2509.16591v1) | 2025-09-23 | 把生成端温度、历史组样本和学习端按 token 熵的信用／clipping 分开调节。2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 · 信用与采样](../../../../books/part-04-training-system/33-grpo.md#从允许异步到用算法不变量约束异步) |
| [LIMI](https://arxiv.org/html/2509.17567v1) | 2025-09-23 | 固定基座下比较小型精选演示与大规模轨迹数量，分开无工具输入和执行环境收益。2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 · 数据来源和消费](../../../../books/part-04-training-system/27-data.md#数据分布就是优化权重) |
| [MCTS-EP（限定良性模拟）](https://arxiv.org/html/2509.17116v1) | 2025-09-23 | 用搜索成功轨迹训练策略，再用成对偏好改变后续搜索和动作选择。2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26 · 执行交接](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环中的候选修正与执行交接) |
| [Program Synthesis via Test-Time Transduction](https://arxiv.org/html/2509.17393v1) | 2025-09-23 | 从候选程序的输出分歧识别代表结果，再按实际待测输入补语义判别。2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81 · 验收与工作流](../../../../books/part-07-agent/81-workflow.md) |
| [SMART（有效更正的防御评价）](https://arxiv.org/html/2509.16742v1) | 2025-09-23 | 单独测试模型抵住弱证据和愿意接受真实更正的两类错误。2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80 · 反馈证据](../../../../books/part-07-agent/80-reflection.md#反思对象要分开) |
| [SWE-Bench Pro（普通软件维护评价）](https://arxiv.org/html/2509.16941v1) | 2025-09-23 | 把有界多文件任务、scaffold 和可见验收规格同时设为评价对象。2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 评价对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [seqBench](https://arxiv.org/html/2509.16866v1) | 2025-09-23 | 能读取很长的输入仍可能做不完长链，分别控制逻辑深度、回溯及噪声。2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 评价对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [Sakana ShinkaEvolve](https://sakana.ai/shinka-evolve/) | 2025-09-24 | 把 parent 多样性、候选执行前筛选与收益反馈分开，在可计算良性目标下控制昂贵评估。2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81 · 验收与工作流](../../../../books/part-07-agent/81-workflow.md) |
| [TensorRT-LLM 1.0.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0) | 2025-09-24 | 重要修订，不重复评分。1.0 稳定线确立 PyTorch 默认与 LLM API 稳定承诺，KV shape 条件仍须运行时验收。 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 · 计划和消费](../../../../books/part-05-inference-system/49-tensorrt-llm.md#execution-plan-先拥有-state再选择-kernel) |
| [What Characterizes Effective Reasoning?](https://arxiv.org/html/2509.19284v1) | 2025-09-24 | 分离 CoT 长度相关、失败分支定位与受控删改对同题结果的影响。2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80 · 反馈证据](../../../../books/part-07-agent/80-reflection.md#反思对象要分开) |
| [PromptCoT 2.0](https://arxiv.org/html/2509.19894v1) | 2025-09-25 | 把可检查题面、生成理由和验证样本分开，比较自玩与教师 SFT 两种下游消费。2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 · 数据来源和消费](../../../../books/part-04-training-system/27-data.md#数据分布就是优化权重) |
| [Thinking Augmented Pre-training](https://arxiv.org/html/2509.20186v1) | 2025-09-25 | 把从原文派生的过程数据显式放入中训、再与下游 SFT 的质量对账。2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28 · 训练与更新](../../../../books/part-04-training-system/28-pretraining.md) |
| [UserRL](https://arxiv.org/html/2509.19736v1) | 2025-09-25 | 将可审用户模拟器放在每轮奖励链上，同时保持回合成功与总任务评分两级。2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81 · 验收与工作流](../../../../books/part-07-agent/81-workflow.md) |
| [VCRL](https://arxiv.org/html/2509.19803v1) | 2025-09-25 | 按当前回报方差更新题目采样并补 replay，记录旧策略和当前分布不同。2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 · 信用与采样](../../../../books/part-04-training-system/33-grpo.md#从允许异步到用算法不变量约束异步) |
| [When Judgment Becomes Noise](https://arxiv.org/html/2509.20293v1) | 2025-09-25 | 分验 rubric 分项、原 score 方差和 BT 排名对结构差异的压缩。2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 评价对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [MMR1](https://arxiv.org/html/2509.21268v1) | 2025-09-26 | 把多模态题目的 cold-start 与组内回报方差采样分开核验。2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 · 信用与采样](../../../../books/part-04-training-system/33-grpo.md#从允许异步到用算法不变量约束异步) |
| [Seedream 4.0 技术报告](https://arxiv.org/pdf/2509.20427v1?download=1) | 2025-09-26 | 重要修订，不重复评分。09-09 公开模型的同族说明补入 PE draft 的条件、KV 与 logits 蒸馏。 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48 · Draft 与验证](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [Thinking Machines Modular Manifolds](https://thinkingmachines.ai/blog/modular-manifolds/) | 2025-09-26 | 先在权重流形的切空间内解可行谱步，再回缩，区分单层可行方向与组合层的步长预算。3+2+2=7 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 · 切向步与回缩](../../../../books/part-04-training-system/28-pretraining.md#optimizer-recipe-也包含数据变换) |
| [MinerU2.5 技术报告](https://wangbindl.github.io/publications/MinerU2_5.pdf) | 2025-09-26 | 以缩图定文档结构，再回原图裁取分区做内容解析，分别限制全局和局部视觉工作量；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#按消费者分配信息与容量) 的区域坐标、原始细节和消费者分责。 |

## 4. 证据与知识整合

### [Megatron Core 0.15.0rc5](https://pypi.org/project/megatron-core/0.15.0rc5/)

[rc4→rc5](https://github.com/NVIDIA/Megatron-LM/compare/core_v0.15.0rc4...core_v0.15.0rc5.patch) 的 24 项中，!3805 将请求身份带入 overflow、记录失败及可选 pause/unpause 事件。!3855 的窗口跳过规则按实际 layer number 应用，TE 和 core attention 按自身接口验证，不从某层窗口推全模型 cache。!4019 是 Flux 的另一个 CUDA graph 修补。首个 PyPI wheel 可支持被逐字核的 Python 路径，未执行吞吐或训练。Ch40 已含 layer/并行及 capture 合同。

### [Audio-Conditioned Diffusion LLMs for ASR](https://arxiv.org/html/2509.16622v1)

精确 v1 §§3–4 Tables1–3、Fig.3。LibriSpeech 同一 ASR 初稿的低置信掩码和随机掩码、子块大小及逐步重修分别比较。直接扩散结果和题面重修不共享同一前置工作，部分速度较快却 WER 更差，RTF 不涵盖传输、并发和听感。Ch23 有原输入、已有转录和修订表示的接缝。

### [Better Late Than Never（实时语音翻译的时延量尺）](https://arxiv.org/html/2509.17349v1)

精确 v1 §§3–5 Eq.9、Tables1–4。用源词结束与目标词发布对齐的 `True Latency` 作 silver label、按 pair 排序。短段结束信号后的尾词比例随延迟档提高到 41–72%。重新分段后比较 LongYAAL/LongATD 等，594 长流比较的弱显著子集仍有退化，目标词对齐及分段会出错。不是用户端 TTFT、主观交互时延或传输端到端复现。Ch66 的 EvalSpec、计时分母和对照独立性已有覆盖。

### [CogAtom](https://arxiv.org/html/2509.17318v1)

精确 v1 §§3、4.4–4.8 T2–4、Figs2–3。数学种子、依赖抽取与组合生成后另做筛选。100K 合成题的数个同基座对照保题目数量及消费方，原始来源、teacher 和验证费用仍不同。有限高难题收益不证明抽取的依赖图是真实认知机制，跨域分支仅与源实验分开。Ch27 已有派生数据和可用证明。

### [Decoding Uncertainty](https://arxiv.org/html/2509.16696v1)

精确 v1 §§3–4、Tables1–4、Figs1–2。对 Llama / Zephyr QA、摘要、翻译比较带 memory 的采样方法、重复度和 PRR。RLHF 相对 SFT 在 TriviaQA 的 PRR 下降，WMT19 德英上倾向上升，不能将抽样多样性、真实协方差或所有模型 overconfidence 当同一判断。Ch66 已有被测配置与置信度/任务效用分账。

### [EpiCache](https://arxiv.org/html/2509.17396v1)

09-23 v1 与 09-26 Replacement #859 的 exact v2 §§2.2、3、4.1–4.4 对读。核心算法及主要参数不变。分块预填充每批压缩，按聚类 medoid 提示的重要性选择历史 token、按层调整预算并在解码时按 query 选择一个 episode。Figure2 用未来问题作 oracle 只作上界。Figures5–7、App.B 的作者受限四模型、四 episode、长对话，单 cache 预算不能代所有版本驻存、嵌入、离线多次构造、换入和失败回退成本。Ch45 已有按消费者选版本与有损容量预算。

### [FESTA](https://arxiv.org/html/2509.16648v1)

精确 v1 §§3.1–3.3、§§5.5–5.6、§6 Tables1–2/Fig.3–4。保语义变换期望输出相同，变任务方向的变换需预定对应答案，构造条件不总成立。把原准确率、AUROC、样本数与多请求成本分开，部分 audio/vision 模型的单臂更好。AUROC 较高不能证明总体概率校准或任意听觉视觉鲁棒。Ch66 已把受控输入和评价目的分离。

### [FlashInfer 0.4.0rc2–rc3 与 0.3.x.post1](https://github.com/flashinfer-ai/flashinfer/compare/v0.4.0rc1...v0.4.0rc3.patch)

[rc1→rc2](https://github.com/flashinfer-ai/flashinfer/compare/v0.4.0rc1...v0.4.0rc2.patch) 24 项。第 1 项引入 separate reduce，第 17 项 #1725 绑定 TVM GroupedGemm，分发 cubin 与 kernel 专项功能分开。[rc2→rc3](https://github.com/flashinfer-ai/flashinfer/compare/v0.4.0rc2...v0.4.0rc3.patch) 17 项，#1745 port SGL fast_decode_plan，host/device indptr 与实际 backend/capture 需要对应，第 11 项另补同一 CPU override 参数。两个 stable-line 09-26 post1 的每个三补丁包含 JIT 下载函数移除 `finally` 的文件 unlink，下一等待者可复用同一 lock 路径，不能视为吞吐或通用 cache 安全证明。Ch49 已覆盖计划与真实 kernel 产物身份。

### [HAPO](https://arxiv.org/html/2509.16591v1)

W38 具名 v1。§§5.1–5.3 Eq.15–18、Tables1–2。生成时 online 熵估计分配温度，优化时按 batch 熵及 ratio 修改 advantage/clipping。作者数学基线含 DAPO、Archer 等，Table2 单臂和组合均在，指标相加会忽略交互，某些单项非单调。已有熵统计不保证完整 rollout、额外归约或真实墙钟开销为零。Ch33 已说明 ratio、采样和 credit 的独立职责。

### [LIMI](https://arxiv.org/html/2509.17567v1)

[作者仓 News](https://github.com/GAIR-NLP/LIMI) 明记 09-23 论文、演示与工件，09-23 New 日期由 arXiv 和 DOI 组合。v1 §4.1–4.5 Tables2–4 与 09-26 Replacement #860 的 v2 对读，标题日期和 Table3 说明变更。只取 Table4 的普通无 CLI 解析结果及相同底座，不取自动指令执行。LIMI vs GLM-4.5 有 TAU2 airline 改善而 retail 52.6→49.1 回退。78 vs 大数据对照训练来源、人选及成本不等，不推普遍样本量律。Ch27 已按数据对象/曲线与评测消费分责。

### [MCTS-EP（限定良性模拟）](https://arxiv.org/html/2509.17116v1)

精确 v1 §§3.3–3.4、§4、§5 T1–5。ALFWorld 视觉同设置 T4 去 DPO 与全方法均为 0.87，步数 11.8 比 9.9，个别任务下降。WebShop 另属评估人口。理论对强凸和估计条件依赖，不能替非凸模型或物理执行安全。只留善性仿真的策略/环境反馈统计与阶段费。Ch26 已覆盖从候选修正到执行的责任边界。

### [Program Synthesis via Test-Time Transduction](https://arxiv.org/html/2509.17393v1)

精确 v1 §§3–4、§5.2–5.4 Tables1–4、§6/Limitations。普通程序合成／符号任务在原候选支持与已知测试输入下重排组合，封闭输出覆盖不是任意样本的程序正确性。Playgol、MBPP+、1D-ARC 各候选筛法不同，某些直接传测试输入臂低于基线。成本须计候选程序采集、执行与模型判别。Ch81 已分候选评估与执行提交。不外推攻击或任意代码运行能力。

### [SMART（有效更正的防御评价）](https://arxiv.org/html/2509.16742v1)

仅取精确 v1 §§4–5 Tables1–3/5 的良性更正与 QA 评价。在脱离同人工配置时，修正过少与过度附和分别是失败。受测训练与反侧含真假更正对照，外域和基础能力平均不代逐类有效反馈识别。仅采用防御判断和成本，不借用诱导/攻击执行。Ch80 既有反馈来源与改答验收。

### [SWE-Bench Pro（普通软件维护评价）](https://arxiv.org/html/2509.16941v1)

精确 v1 §§3.3–4、§5 Tables1–2、§6–7。公开 731 和商业 276 人口分开，私有集只留待后续。固定 SWE-Agent 与清晰 requirements/interface 的测试测有效 patch，不是需求发现、设计、发布或真实事故。失败类型由另一模型标注，不能当人工根因或各语言的同难度比较。只留良性公开评价边界。Ch66 已区分环境、评价和任务规格。

### [seqBench](https://arxiv.org/html/2509.16866v1)

精确 v1 §§2.2–2.6、Figs2–4、Appendix 第一次错误及 Limitations。在受控合成路径固定其他因素时提高回溯或噪声会降低 pass/progress，事实顺序在部分切片影响较小。pause 与第一失败位置不证明内部训练因果。独立验证器支持普通任务路径，不能泛化开放环境或生产长任务成功。Ch66 已用可操控对照区分能力因素。

### [Sakana ShinkaEvolve](https://sakana.ai/shinka-evolve/)

[原作者页](https://sakana.ai/shinka-evolve/)显示 09-25 JST，HTML 值实际北京时间 09-24 23:00。沿 [09-26 Daily 的独立边界](../../09/26/README.md#5-缺口与下一步)，后见 [arXiv v1](https://arxiv.org/html/2509.19349v1) 只支持同族细节。§§3–5、Figures2–3/9、Appendix A/B.1 的圆装填各臂与良性输入，权衡 parent weighted search、model mixture、重复检测及脚本目标。论文中的 relaxed 验证与 exact 几何边界、按代次数和按全部模型调用／代码编译评估费必须分别看。异步 pilot 存在 archive freshness，不能授样本节省就是低全费或任意项目可信执行。Ch81 的可核反馈、候选登记与提交规则可承载思路。

### [TensorRT-LLM 1.0.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0)

09-24 Official 1.0.0，沿 [1.0rc6→1.0.0](https://github.com/NVIDIA/TensorRT-LLM/compare/v1.0.0rc6...v1.0.0.patch) 的 175 项。是正式 1.0 线，与 1.1.0rc 预览并存。PyTorch/LLM API 此前已有，GA 采新承诺、CLI/缓存配置破坏性变化。#7606 只在 `kv_cache_manager.max_seq_len` 比 executor 上限小时重建 dummy graph 请求。#7354 是 PP 分离预填/解码的测试中禁用 reuse，正式文档 Known Issues 仍记录同时启用可能 hang。旧配置与端到端以精确版本和拓扑验证，不把它传播到全部 PyTorch/C++ 后端。Ch49 已明关执行、图和状态的限域。

### [What Characterizes Effective Reasoning?](https://arxiv.org/html/2509.19284v1)

精确 v1 §§3.1–3.2、4.2、5.1–5.2 Table1、§6。通过 step-level progress / review 标签区分路径分支，再对同题删掉标作失败的分支或配随机位置 replacement。结构化编辑结果支持指定模型/任务下存在干扰段，不能将标坏分支、无偏标注、编辑介入的数值改变或早停泛化为内部推理因果。标注及重算均付费。Ch80 「反思对象要分开」和最早偏离定位已有覆盖。

### [PromptCoT 2.0](https://arxiv.org/html/2509.19894v1)

精确 v1 §§3–4、5.3–5.6 Tables1–4、5.9–5.10。Code-start 种子和 rationale refinement 分臂在 7B SFT 的质量下降可用于判断依赖，但题目生成、teacher 监督和训练时数是完整费用，自玩/教师分支不共享数据与过滤条件，不能把规模扩展当无外部种子。无一般跨域或原创题真实性结论。Ch27 已区分生成与独立验真。

### [Thinking Augmented Pre-training](https://arxiv.org/html/2509.20186v1)

精确 v1 §§2–3、5 Tables3–4、补充 Table6。原文无监督补充与基座继续训练都改变语料消费。Qwen/LLaMA 的 1.5B～7B、受限预训练与中训证据分开，40B 中训后比较替换生成方或 focus，某些子项退步并没有隔离全部 teacher/数据差异。不能将最终 SFT 后的平均收益贴为普通预训练 scaling。Ch28 已按建模目标与中训/后训的状态边界解释。

### [UserRL](https://arxiv.org/html/2509.19736v1)

精确 v1 §§4.1–4.4、5.1–5.3 Tables3–5、§6。受测 held-in/held-out Gym 的跨轮反馈、终点评分和从同一模型组相对估计并存。Table5 的 GPT-4o 与真人只在 TurtleGym/TelepathyGym 有小型对照，效果与数据和模拟用户接口耦合。只采用良性普通需求澄清、角色和会话评价，不借模拟用户给授权或长期部署结论。Ch81 已覆盖受控 environment feedback。

### [VCRL](https://arxiv.org/html/2509.19803v1)

精确 v1 §§3.1–3.2、§4 Tables1–2。Qwen3-4B/8B Base 的默认 GRPO、加方差动态采样、再加 Replay 的消融是递增，未将 replay 单臂与预算独立配平。估计梯度方差、buffer 状态及奖励人口变化，不能将所测数学结果推广到任意执行环境或同时解释时延。Ch33 已区分 group sample、staleness 和优化目标。

### [When Judgment Becomes Noise](https://arxiv.org/html/2509.20293v1)

精确 v1 §§2–4、Figs2–5、Appendix A 与 Factor-wise pilot。Arena-Hard-Auto 部分相关系 >0.93、高 unexplained share 与排名平滑并存。单项独立评分改变绝对分但在所测配置保一部分排序。不同 judge/模型/评分设置改变构念，R² residual 也不等量化的 ‘全部随机误差’，无法外推所有基准。Ch66 已有逐项 rubric、独立真值与聚合人口分责。

### [MMR1](https://arxiv.org/html/2509.21268v1)

精确 v1 §5 Variance-aware Sampling、§6.1–6.6 Tables3–4。Qwen2.5-VL-3B 的 factorial 对照表明两臂对不同任务作用不同，不把 VAS 提升与 SFT prior 混合。训练/筛选仍受出图、回答、验证全部费用和具体任务分布影响。受测奖励和组内方差不同于真实不确定性。Ch33 已有组样本与奖励可见度。

### [Seedream 4.0 技术报告](https://arxiv.org/pdf/2509.20427v1?download=1)

exact v1 [完整 PDF](https://arxiv.org/pdf/2509.20427v1?download=1) 32,648,874 bytes。09-26 New #46。相对 [09-10 Daily](../../09/10/README.md#4-证据与知识整合) 的生成／编辑与少步 DiT 描述，§2.2–2.3 提供 PE 草稿预测接收前序特征和前移一个 token 的条件、KV loss 和辅助 CE，模态生成的 DiT 加速另证。§3 的厂商生成质量和无 PE 的 2K 延迟不能测 PE 单因果、acceptance、生产 SLA 或多卡效率。Ch48 已区分 draft producer、target verifier 与状态身份。本周沿已发布模型家族，不重评分。

### [MinerU2.5 技术报告](https://wangbindl.github.io/publications/MinerU2_5.pdf)

[09-26 官方仓库更新](https://github.com/opendatalab/MinerU/commit/2f01754410d3dfc939a471ec5f7f2651d800e58a.patch?plain=1)在 2.5.4 发布记录新增当日可用的作者技术稿。现行作者 PDF §§3.2、3.4 与 Table 3 复核为先以 1036×1036 缩图预测布局，再依据区域回原图裁取内容，每块设置 2048×28×28 像素上限。布局漏检、区域误裁会传播到后段，细节保留依赖能回读原图。作者以 A100 80GB、1355 页 OmniDocBench 批处理，排除 startup，同一模型的部署调优从 0.95 到 2.12 页/秒，包含异步提交、分阶段调度和 vLLM 调参，不能分配给单一开关或架构。较早的 MinerU2-VLM 用 SGLang 得到 2.84 页/秒，比较口径见原表。Ch23 已说明页结构、区域身份与细节读取；本报告记录特定图像尺度和部署对照。09-29 arXiv 精确 v1 的相同核心见 [W40](../2025-W40/README.md#2-来源覆盖)。

### [Thinking Machines Modular Manifolds](https://thinkingmachines.ai/blog/modular-manifolds/)

官方 09-26 文章 `The shape of a manifold optimizer`、`Manifold Muon`、`Modular manifolds` 与 [Modular Norm](https://arxiv.org/abs/2405.14813) 分开。单位球非零切向梯度时可按步长正规化，再精确重归一。Stiefel 下原始方向须满足 `AᵀW+WᵀA=0` 与谱范数预算，数值 dual solve 和最终 polar/retraction 分责。两层组合示例用 product manifold、weighted max norm，以正权重分工预算。文章的中间二次/dual 系数记法不直接当实现配方。三 seed CIFAR10 小 MLP 三 epoch 必要侧说明：与 AdamW 的受测 accuracy 变化伴每步变慢，未验大语言模型或全局收敛。该切向与回缩的差额已整合 Ch28，保留普通谱归一作为宽适用基线。

## 5. 缺口与下一步

下列为本窗终态保留项，不支持正面证据、Books 或无遗漏断言。指定原件到达后定点重开。

- [每日原缺口](./_sources/DAILY_REUSE.md#来源逐日结果)沿具名历史索引、原权限和恢复条件。混元整源与已识别同物，以及用户指定 OpenReview 事项均保留实际停止。
- [机构来源](./_sources/WEEKLY_ORG.md) 中 Ai2 Papers、BFL Blog、Physical Intelligence、Reflection、EverMind 只在取得当时日期切片或具名首方文件时重开。
- [Synthetic Bootstrapped Pretraining `2509.15248`](./_sources/PAPER_DELTA.md#w38-具名交接) 论文首公目前未能限定在 09-19～22 的单个自然日，缺当时 New 或同一最早全文的官方带日材料。只隔离该项，不把放宽候选搜索等同日期核验。
- [arXiv 历史索引](./_sources/PAPER_DELTA.md) 已证日榜与 DataCite 同日组合分别采用。确日仍不满足的待证材料应先定身份与所缺日期。每项只在需要证据出现后定点重开。

窗外：09-29/30 New 实际路由 W40，具体 ID 和日期在差额表。`2510.01265` 的联合界跨 09-29～10-03，仍完全在 W40。Thinking Machines 09-29 LoRA Without Regret 为新文，交后窗。W40 比较独立作者早工件时不把提交日期、候选入榜或前后版性能合并。

## 6. 复核

复核者：`/root`，独立于正文与 Ch28 作者 `/root/weekly_projects`。
结论：通过

核七份已验收 Daily 的实际授权补充自然日、250 个原键和旧窗口冻结范围。复核全部 26 家族的日期、证据与 Books 处置。检查 Megatron tag 与首 wheel 的三处内容、FlashInfer 四个原包及精确相邻差分、TensorRT-LLM 稳定 1.0 与预览 1.1 的并行发布、Seedream 09-09 公开与 09-26 可读精确 PDF 的证据角色。Sakana 使用官方 JST 元数据换算，仅采用安全、可解的小型例。按范围、技术增量、先后版本、同族复用及安全分层抽检排除项和 W38→W39 具名转交。

非作者读取 Modular Manifolds 的谱约束、切向方程和回缩，在 Ch28 的实际单段、前后邻接和已有论点均通过 PRE／POST。保护原索引对象 `14e46c374ca4a500e46f440b3a54eb265c662c33`。V3、427 个相对链接和锚点及工作区/索引差异检查通过。

后到 MinerU 由 `/root` 定点补证，独立复核者 `/root/weekly_org` 核实官方 09-26 公开记录、作者 PDF 与精确 arXiv v1 的 §§3.2/3.4 和 Table 3 同核、Ch23 已有段落。增量独立复核通过，未增加 Books 改动。
