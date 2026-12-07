# Weekly Research — 2025-W49

**规范：** V3
**窗口：** 2025-11-30 ～ 2025-12-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T13:54:20+08:00

## 1. 结论

七份 Daily 的独立补充日窗完整覆盖北京时间 11-30～12-06，沿用 499 个原报告候选键和原 Books 处置。本周报告另列 28 个材料家族，25 项深入、3 项标准，DeepSeek-V3.2 已由原 Daily 审阅正式发布与接口，同作者 12-01 pinned PDF 与 12-03 arXiv 正文不足以再列候选。旧稿的 12-02 是 arXiv 提交日，12-05 仅见 DOI 登记边界，现有正式版本记录不支持「12-05 论文修订」。Google 12-04 Titans/MIRAS 介绍已由原 Daily 按同核心关闭。

vLLM 0.12.0 把跨层 KV backing tensor 的选择交给统一 attention 组、backend 物理 stride 和 connector，具体约束已整合 [Ch50](../../../../books/part-05-inference-system/50-vllm.md)。SGLang 0.5.6 的事件身份、Transformers RC 的生成缓存接口及 Dynamo 的 cross-language publisher 参数分别受各自测试和版本限定。Mistral 3 记录当日不同规格及权重交付，Mind Lab 两篇分别核对适配器训练与派生上下文的证据。26 项定位到既有书稿，1 项留在历史发布语境。

## 2. 来源覆盖

[Daily 复用及覆盖日期矩阵](./_sources/DAILY_REUSE.md)列出真实材料、窗口与回执。缺口仅重开相关来源或材料。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-ANTHROPIC | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-GOOGLE-AI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 11-30, 12-01 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-META-AI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 12-02, 12-03, 12-04, 12-05, 12-06 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-QWEN | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 12-02, 12-03, 12-04, 12-05, 12-06 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-DEEPSEEK | [12-02 Daily](../../12/02/README.md) 的 12-01 原模型/接口，及 [12-03 v1 技术报告](./_sources/PAPER_DELTA.md) 同家族的训练机制。 | 已检查 | 精确 v2 不存在于已核发布史；旧稿 Dec05 纠错说法隔离。 |
| SRC-MOONSHOT | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-TENCENT-HUNYUAN | 沿 [全源 Stop](../../../2026/weekly/2026-W01/README.md#5-缺口与下一步)，已识别同身份材料亦止。 | 受阻 | 须用户明确恢复。 |
| SRC-ZAI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 11-30, 12-01, 12-02, 12-03, 12-04, 12-05, 12-06 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-BYTEDANCE-SEED | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 12-01 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-BAIDU-ERNIE | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-XIAOMI-MIMO | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 11-30, 12-01, 12-02, 12-03, 12-04, 12-05, 12-06 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-MINIMAX | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-ARXIV | [七个实际 Daily](./_sources/DAILY_REUSE.md)及 [cs/new 原公告](./_sources/PAPER_DELTA.md)，限旧稿和具名日期差额。 | 已检查 | 11-30 捕获仍 11-27，12-06 重现 12-05；历史会议/用户资格 Stop 保留。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 11-19 公司更新 → 12-02 Mistral 3 → 12-09 Devstral 2 → 12-17 OCR 3。原 Mistral 3 文、模型卡及 8B 配置已核。 | 已检查 | 12-09/17 后窗，Ministral 训练细节的 2601.08584 属 2026。 |
| SRC-AI2 | [Research o=52](https://allenai.org/research?o=52) 实际 Olmo3 11-20 → Molmo2 12-11，[o=56](https://allenai.org/research?o=56) 核此前相邻条目。 | 受阻 | 历史 Papers 仍缺当期可核目录，研究目录并非论文全集；12-11 交 W50。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 四研究卡见 11-25 FLUX.2 作为窗前相邻条目，下一项 2026-03-03。 | 已检查 | FLUX.2 归 W48，当前架构版本说明不倒填本窗。 |
| SRC-PHYSICAL-INTELLIGENCE | 沿 [原直接 429](../2025-W41/_sources/WEEKLY_ORG.md)，只按具名日期处理，未重发已确认限流端点。 | 受阻 | 需本窗带日的官方发布可读原件或目标历史切片。 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 11-12 Marble 技术发布与下个可见 2026-03-03 研究条目。 | 已检查 | 窗内资料不从后期当前实验解释，Marble 已 W46。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 2025-07-03 → 2026-07-26，可见旧窗不复用其它来源。 | 已检查 | 只签公开可见目录。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 与 [News](https://reflection.ai/news) 当前卡片止 2026，舊稿公司日期冲突与历史缺目录仍沿实际停止。 | 受阻 | 需当期官方技术历史或可定日具名发布。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 当前覆盖和原 2026-03-10 启动线索。 | 已检查 | 仅签可见目录。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 10-27 On-Policy Distillation 后到 2026；[News](https://thinkingmachines.ai/news/) 11-07 社区申请 → 12-12 Tinker GA。 | 已检查 | 12-12 交 W50，未从预告推真实产品。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 11-26 INTELLECT-3 → 2026-01-01 RLM 文章。 | 已检查 | 11-26 W48，限原栏目已见切片。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 11-17 融资、11-19 工程访谈 → 12-23 ShinkaEvolve 后续条目。 | 已检查 | 本窗为可见官方夹窗。 |
| SRC-RECURSIVE | [原首页](https://www.recursive.com/) 返回当前网站，仅展示 2026 公开栏目、发布及版权层。 | 已检查 | 只签官网当前可见范围。 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 实际 [12-01 启动](https://www.mindlab.im/updates/building-ai-that-learns-from-real-experience)、[12-02 LoRA RL](https://www.mindlab.im/updates/building-trillion-parameter-reasoning-rl-with-10-gpus)、[12-03 agentic memory](https://www.mindlab.im/updates/exploring-agentic-memory-beyond-reasoning-and-tool-use) 三确日原文。 | 已检查 | 启动只提供愿景，另两篇独立机制如 §4。12-21 world-model 研究属 W52。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 09-30 LoCoMo、11-18、11-24、11-26 可见，其后过渡到后期内容。 | 受阻 | 需当期带日期发布原件或历史完整切片。 |
| SRC-METR | [Research](https://metr.org/research/) 11-19 Codex-Max → 后期；[Blog](https://metr.org/blog/) 10-28 评述 → 12-09 Common Elements。 | 已检查 | 分别签到可见邻界；12-09 W50。 |
| SRC-SAND-AI | [第 1 页](https://github.com/SandAI-org/MagiAttention/releases?page=1) 10 条，[v1.0.5](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.0.5) 11-19 → [v1.1.0](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.1.0) 02-28。 | 已检查 | MagiAttention 发布列表夹窗；[MAGI-1](https://github.com/SandAI-org/MAGI-1/releases) 可见无版本条目。 |
| SRC-PYTORCH | [第 1 页](https://github.com/pytorch/pytorch/releases?page=1) 10 条，[v2.9.1](https://github.com/pytorch/pytorch/releases/tag/v2.9.1) 11-13 → [v2.10.0](https://github.com/pytorch/pytorch/releases/tag/v2.10.0) 01-22。 [PyPI torch](https://pypi.org/pypi/torch/json) 2.9.1 11-12 → 2.10.0 01-22。 | 已检查 | 本窗没有独立版本候选；vLLM 升级依赖的 2.9.0 早已发布。 |
| SRC-MEGATRON-LM | [第 3 页](https://github.com/NVIDIA/Megatron-LM/releases?page=3) 10 条，[core_v0.14.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0) 10-08 → [core_v0.15.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.15.0) 12-18。 [PyPI megatron-core](https://pypi.org/pypi/megatron-core/json) 0.16.0rc0.dev104503 11-29 → 0.16.0rc0.dev117299 12-01 → 0.16.0rc0.dev111262 12-05 → 0.15.0 12-18；窗内 49 次初始制品。 | 已检查 | 实际 49 个 PyPI rc0 dev 构建，未采用新的同族机制。 |
| SRC-DEEPSPEED | [第 2 页](https://github.com/deepspeedai/DeepSpeed/releases?page=2) 10 条、[第 3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) 10 条，[v0.18.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.2) 11-06 → [v0.18.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.3) 12-09。 [PyPI deepspeed](https://pypi.org/pypi/deepspeed/json) 0.18.2 11-06 → 0.18.3 12-09。 | 已检查 | 本窗在已核标签及 wheel 夹窗内；无具名发布增量。 |
| SRC-VERL | [第 1 页](https://github.com/verl-project/verl/releases?page=1) 10 条，[v0.6.1](https://github.com/verl-project/verl/releases/tag/v0.6.1) 11-14 → [v0.7.0](https://github.com/verl-project/verl/releases/tag/v0.7.0) 01-05。 [PyPI verl](https://pypi.org/pypi/verl/json) 0.6.1 11-14 → 0.7.0 01-05。 | 已检查 | 同已核 v0.6.1 分开；Mind Lab 指定集成属于该研究使用，不能据用法推本窗 release。 |
| SRC-VLLM | [第 4 页](https://github.com/vllm-project/vllm/releases?page=4) 10 条，[v0.11.2](https://github.com/vllm-project/vllm/releases/tag/v0.11.2) 11-20 → [v0.12.0](https://github.com/vllm-project/vllm/releases/tag/v0.12.0) 12-03 → [v0.13.0](https://github.com/vllm-project/vllm/releases/tag/v0.13.0) 12-19。 [PyPI vllm](https://pypi.org/pypi/vllm/json) 0.11.2 11-20 → 0.12.0 12-03 → 0.13.0 12-19。 | 已检查 | 0.12.0 release/首 wheel 同为 12-03，v0.11.2→v0.12.0 474 patches；以 #27743/#27793/#29559 局部为证。 |
| SRC-SGLANG | [第 3 页](https://github.com/sgl-project/sglang/releases?page=3) 10 条，[gateway-v0.2.3](https://github.com/sgl-project/sglang/releases/tag/gateway-v0.2.3) 11-17 → [v0.5.6](https://github.com/sgl-project/sglang/releases/tag/v0.5.6) 12-03 → [gateway-v0.2.4](https://github.com/sgl-project/sglang/releases/tag/gateway-v0.2.4) 12-10。 [PyPI sglang](https://pypi.org/pypi/sglang/json) 0.5.5.post3 11-17 → 0.5.6 12-03 → 0.5.6.post1 12-09。 | 已检查 | 0.5.6 GitHub/PyPI 同 12-03，0.5.5.post3→0.5.6 487 patches，精确 #13488/#13547/#13142。 |
| SRC-TRITON-LANGUAGE | [第 1 页](https://github.com/triton-lang/triton/releases?page=1) 8 条，[v3.5.1](https://github.com/triton-lang/triton/releases/tag/v3.5.1) 11-13 → [v3.6.0](https://github.com/triton-lang/triton/releases/tag/v3.6.0) 01-22。 [PyPI triton](https://pypi.org/pypi/triton/json) 3.5.1 11-12 → 3.6.0 01-21。 | 已检查 | 官方日期对应版本夹窗内未有新发布，不移邻窗版本。 |
| SRC-FLASHINFER | [第 28 页](https://github.com/flashinfer-ai/flashinfer/releases?page=28) 10 条、[第 29 页](https://github.com/flashinfer-ai/flashinfer/releases?page=29) 10 条，[nightly-v0.5.2-20251129](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251129) 11-29 → [nightly-v0.5.2-20251130](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251130) 11-30 → [nightly-v0.5.2-20251201](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251201) 12-01 → [nightly-v0.5.2-20251202](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251202) 12-02 → [nightly-v0.5.2-20251203](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251203) 12-03 → [nightly-v0.5.2-20251204](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251204) 12-04 → [nightly-v0.5.2-20251205](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251205) 12-05 → [nightly-v0.5.2-20251206](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251206) 12-06 → [nightly-v0.5.2-20251207](https://github.com/flashinfer-ai/flashinfer/releases/tag/nightly-v0.5.2-20251207) 12-07。 [PyPI flashinfer-python](https://pypi.org/pypi/flashinfer-python/json) 0.5.3 11-21 → 0.6.0rc1 12-18。 | 已检查 | 本窗七个 v0.5.2 nightly 可见，以 nightly 对应版本家族登记，正式起点前窗，未触发具名机制差分。 |
| SRC-NCCL | [第 2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 条，[v2.28.9-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.9-1) 11-11 → [v2.29.2-1](https://github.com/NVIDIA/nccl/releases/tag/v2.29.2-1) 12-24。 [PyPI nvidia-nccl-cu12](https://pypi.org/pypi/nvidia-nccl-cu12/json) 2.28.9 11-18 → 2.29.2 01-07。 | 已检查 | 按 tag 和 CUDA12 wheel 各自结账；同系列已有正式版本。 |
| SRC-HF-TRANSFORMERS | [第 6 页](https://github.com/huggingface/transformers/releases?page=6) 10 条，[v4.57.3](https://github.com/huggingface/transformers/releases/tag/v4.57.3) 11-25 → [v5.0.0rc0](https://github.com/huggingface/transformers/releases/tag/v5.0.0rc0) 12-02 → [v5.0.0rc2](https://github.com/huggingface/transformers/releases/tag/v5.0.0rc2) 01-08。 [PyPI transformers](https://pypi.org/pypi/transformers/json) 4.57.2 11-25 → 5.0.0rc0 12-02 → 5.0.0rc1 12-12。 | 已检查 | v5.0.0rc0 GitHub/PyPI 同 12-02，full compare 返回 HTML 外壳，仅以 exact #41505 和 RC 说明支持候选。 |
| SRC-KSERVE | [第 2 页](https://github.com/kserve/kserve/releases?page=2) 10 条，[v0.16.0](https://github.com/kserve/kserve/releases/tag/v0.16.0) 11-03 → [v0.17.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.17.0-rc0) 03-07。 | 已检查 | Dynamo KServe 适配属 Dynamo 实际版本。此处只签 KServe 自身相邻版本。 |
| SRC-RAY | [第 2 页](https://github.com/ray-project/ray/releases?page=2) 10 条，[ray-2.51.2](https://github.com/ray-project/ray/releases/tag/ray-2.51.2) 11-29 → [ray-2.53.0](https://github.com/ray-project/ray/releases/tag/ray-2.53.0) 12-20。 [PyPI ray](https://pypi.org/pypi/ray/json) 2.51.2 11-29 → 2.53.0 12-21。 | 已检查 | 按正式 tag 与 wheel 的相邻区间，未见本窗另一采纳事件。 |
| SRC-MCP | [第 1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 条，[2025-11-25](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25) 11-26 → [2026-07-28-RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28-RC) 05-29。 | 已检查 | 11-25 既有规范 W48，当前目录未触发新的本窗协议。 |
| 表外：[TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM/releases) | [第 5 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=5) 10 条、[第 6 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=6) 10 条，[v1.2.0rc3](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc3) 11-21 → [v1.2.0rc5](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc5) 12-01 → [v1.1.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.1.0) 12-19。 [PyPI tensorrt-llm](https://pypi.org/pypi/tensorrt-llm/json) 1.2.0rc4 11-25 → 1.2.0rc5 12-10。 | 已检查 | 精确 tag 与局部 patch 见 §4，不用相邻标签授作用域。 |
| 表外：[Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [第 6 页](https://github.com/ai-dynamo/dynamo/releases?page=6) 10 条、[第 7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) 10 条，[v0.7.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.7.0) 11-27 → [v0.7.0.post1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.7.0.post1) 12-06 → [v0.7.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.7.1) 12-16。 | 已检查 | 精确 tag 与局部 patch 见 §4，不用相邻标签授作用域。 |
| SRC-OPENREVIEW | 按 [原七份 Daily](./_sources/DAILY_REUSE.md) 和 [具名差额](./_sources/PAPER_DELTA.md) 的原讨论身份。 | 受阻 | 已识别 ChallengeRequired / 403、Google FDruZlKWUb、相关材料继续 Stop。 |
| 表外：[NVIDIA Mistral 3 说明](https://developer.nvidia.com/blog/nvidia-accelerated-mistral-3-open-models-deliver-efficiency-accuracy-at-any-scale/) | 12-02 原发布的当时版本与指定设备/能耗测试，配合 Mistral 原文章。 | 已检查 | 强对照的多变量变化只作共同配置事实。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [TensorRT-LLM 1.2.0rc5](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc5) | 2025-12-01 | DSA 前缀命中过后恢复 indexer 所用可见跨度；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，执行计划同时挂靠模型及 cache layout 的正确性。 |
| [Mistral 3 模型族正式发布](https://mistral.ai/news/mistral-3/) | 2025-12-02 | 把边缘 dense 多模态组合和大型稀疏 MoE 交付分别验证；2 + 2 + 1 = 5 | 深入完成 | 仅报告：发布的规模、交付与精度条件属于具名交付及实证范围，未改变长期机制。 |
| [Mind Lab colocated LoRA RL](https://www.mindlab.im/updates/building-trillion-parameter-reasoning-rl-with-10-gpus) | 2025-12-02 | 在多维并行选定专家适配器的 ownership，仍需完整 base rollout 与状态转移；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md)，低秩状态和基座算力的分责。 |
| [Transformers 5.0.0rc0](https://github.com/huggingface/transformers/releases/tag/v5.0.0rc0) | 2025-12-02 | 生成缺省缓存由模型 forward 决定并保显式 cache 覆写；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-KV-CACHE` [Ch19](../../../../books/part-02-model/19-kv-cache.md)，生成循环状态及模型专属缓存契约。 |
| [Beyond Confidence: Adaptive and Coherent Decoding for Diffusion Language Models](https://arxiv.org/html/2512.02044v1) | 2025-12-03 | 由历史上下文边缘化得到分布，再用预算控制候选置信；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，扩散解码的采样选择、置信代理与约束。 |
| [Microbenchmarking NVIDIA's Blackwell Architecture: An in-depth Architectural Analysis](https://arxiv.org/html/2512.02189v1) | 2025-12-03 | 将 B200 的 Tensor Memory、精度和实际层级带宽归因拆开；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md)，片上/显存层级驻留和访存瓶颈。 |
| [See, Hear, and Understand: Benchmarking Audiovisual Human Speech Understanding in Multimodal Large Language Models](https://arxiv.org/html/2512.02231v1) | 2025-12-03 | 用只给音频或只给图像的反例检验语音问答是否真需要融合；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，构念与模态通道反事实对照。 |
| [Synthetic Error Injection Fails to Elicit Self-Correction In Language Models](https://arxiv.org/html/2512.02389v1) | 2025-12-03 | 合成错误与学生真实错误即使分布表面相近也可能训练出不同修正行为；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，因果对照、误差人口和反馈来源。 |
| [Process-Centric Analysis of Agentic Software Systems](https://arxiv.org/html/2512.02393v1) | 2025-12-03 | 按抽出的过程图检测失败模式，并与终态任务是否完成对照；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-TRACE` [Ch69](../../../../books/part-06-ai-infrastructure/69-trace.md)，Trace 事件时间线与结果分责。 |
| [WorldMM: Dynamic Multimodal Memory Agent for Long Video Reasoning](https://arxiv.org/html/2512.02425v1) | 2025-12-03 | 长视频查询分别选视觉、语义与 episodic 时间记忆，再决定取证范围；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，视频模态、时间区段和可追溯证据。 |
| [Does Hearing Help Seeing? Investigating Audio-Video Joint Denoising for Video Generation](https://arxiv.org/html/2512.02457v1) | 2025-12-03 | 比较配对音画训练是否改善独立视频任务，而非把同步分当画面质量；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，多模态 denoising 和 modality-specific 反侧。 |
| [WorldPack: Compressed Memory Improves Spatial Consistency in Video World Modeling](https://arxiv.org/html/2512.02473v1) | 2025-12-03 | 把上次生成轨迹的压缩写入、重访检索与时序对照分成两步；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，Persistent state 和观测纠正。 |
| [AVGGT: Rethinking Global Attention for Accelerating VGGT](https://arxiv.org/html/2512.02541v1) | 2025-12-03 | 通过编辑 global/frame 算子的位置看何时需要跨视角对齐；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，跨视角条件读取与几何一致性。 |
| [CUDA-L2: Surpassing cuBLAS Performance for Matrix Multiplication through Reinforcement Learning](https://arxiv.org/html/2512.02551v1) | 2025-12-03 | 生成 kernel 需要逐 shape、共模板计时且对略过无效候选保分母；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，Kernel benchmark 与 correctness identity。 |
| [VLM-Pruner: Buffering for Spatial Sparsity in an Efficient VLM Centrifugal Token Pruning Paradigm](https://arxiv.org/html/2512.02700v1) | 2025-12-03 | 保留覆盖半径并独立补回丢弃的视觉 token，而非只按注意分排序；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，视觉 token 的表示约束与坐标覆盖。 |
| [OptPO: Optimal Rollout Allocation for Test-time Policy Optimization](https://arxiv.org/html/2512.02882v1) | 2025-12-03 | 用递增轨迹证据决定继续花采样预算，保留的轨迹与训练概率绑定；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md)，Rollout Allocation 的比较单位和 Cross-Policy 概率。 |
| [Distribution-Calibrated Inference time compute for Thinking LLM-as-a-Judge](https://arxiv.org/html/2512.03019v1) | 2025-12-03 | 每次判对称偏好时保留 tie 并以目标人口校准聚合；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，多裁判分歧、人口和标尺。 |
| [TokenPowerBench: Benchmarking the Power Consumption of LLM Inference](https://arxiv.org/html/2512.03024v1) | 2025-12-03 | 将同请求的 prefill/生成、GPU/整系统电量分开采样；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-COST` [Ch70](../../../../books/part-06-ai-infrastructure/70-cost.md)，Generation energy 的物理量与成功分母。 |
| [Mind Lab Memory Diffusion](https://www.mindlab.im/updates/exploring-agentic-memory-beyond-reasoning-and-tool-use) | 2025-12-03 | 按片段重要性分配 budget 并在轨迹内部受限改写上下文；2 + 2 + 1 = 5 | 标准完成 | 已有覆盖：`AGENT-CONTEXT` [Ch75](../../../../books/part-07-agent/75-context.md)，Context Serving 的派生视图与原事件边界。 |
| [vLLM 0.12.0](https://github.com/vllm-project/vllm/releases/tag/v0.12.0) | 2025-12-03 | 给兼容的 KV connector 同时提供共用物理张量与逐层读取视图；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-VLLM` [Ch50](../../../../books/part-05-inference-system/50-vllm.md)，分层数据面的传输布局和 fallback。 |
| [SGLang 0.5.6](https://github.com/sgl-project/sglang/releases/tag/v0.5.6) | 2025-12-03 | 事件的 page hash 与实际 radix 分裂次序对齐，精度布局另验；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md)，Cache Tree 状态 identity 与消费者有效性。 |
| [OD-MoE: On-Demand Expert Loading for Cacheless Edge-Distributed MoE Inference](https://arxiv.org/html/2512.03927v1) | 2025-12-04 | 边缘 MoE 不缓存全部 expert 时，以小 shadow model 提前触发搬运并追对真实路由；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md)，状态预测、实际读取与重算边界。 |
| [Diagonalizing the Softmax: Hadamard Initialization for Tractable Cross-Entropy Dynamics](https://arxiv.org/html/2512.04006v1) | 2025-12-04 | 交叉熵的两层线性梯度流含耦合与非单调阶段，平方损失类比有条件；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`WORLDVIEW-WHY-MODELS-LEARN` [Ch4](../../../../books/part-01-worldview/04-why-models-learn.md)，训练动态解释须声明模型、假设和评价。 |
| [AugServe: Adaptive Request Scheduling for Augmented Large Language Model Inference Serving](https://arxiv.org/html/2512.04013v1) | 2025-12-04 | 工具等待前的预测队列与回调后实际余量分开排序；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md)，外部 Tool 停顿的 KV/排队和 deadline 策略。 |
| [PSA: Pyramid Sparse Attention for Efficient Video Understanding and Generation](https://arxiv.org/html/2512.04025v1) | 2025-12-04 | 给不同视频 attention 块分配不同代理分辨率，验证对应 kernel；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，视频生成稀疏度、可见支集与执行成本。 |
| [RELIC: Interactive Video World Model with Long-Horizon Memory](https://arxiv.org/html/2512.04040v1) | 2025-12-04 | 把空间重访从短缓存延伸到可重选的帧记忆，与训练长时漂移分账；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，Persistent world state、重访和证据类型。 |
| [Decoding Large Language Diffusion Models with Foreseeing Movement](https://arxiv.org/html/2512.04135v1) | 2025-12-05 | 在局部候选范围内以前瞻变化预测下一解码位并与低成本约束比较；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，扩散 token 顺序和未来可完成性。 |
| [Dynamo 0.7.0.post1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.7.0.post1) | 2025-12-06 | 保 KV publisher typed ABI，实际 worker identity 仍来自 component；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-DYNAMO` [Ch52](../../../../books/part-05-inference-system/52-dynamo.md)，Control Path 及 State/Events Path 责任。 |

## 4. 证据与知识整合

### [TensorRT-LLM 1.2.0rc5](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.2.0rc5)

rc4→rc5 与 #9383 直接比较：cached-KV context 分支即使只剩一个 chunk 也准备 indexer chunk 元数据，复制逐 query 的开始和结束 offset，并按需要 gather 完整可见 KV 提供 indexer logits；不能只用未命中新尾段。#9484 Hopper 具体 TP 补丁和块复用分开。集成测试条件不是所有精度的运行结论；路径可能增加 gather 成本，目标 workload 要独立核。

### [Mistral 3 模型族正式发布](https://mistral.ai/news/mistral-3/)

12-02 原文和作者 8B 配置固定 3/8/14B Ministral 视觉 base/instruct/reasoning 与 Large 3 675B 总/41B 激活参数，Large 3 当日开放 base/instruct，reasoning 仍是计划。8B 卡和配置有 262144 位置规格、独立 vision tower 和贴合该制品的量化配置；不能从一个配置推其它档位。同期 NVIDIA Wide-EP/NVFP4/Dynamo 结果随 GB200 NVL72、prefill/decode 拆分与能耗模式变化；不能把组合差值归因于稀疏或小参数。2026-01 Ministral 技术稿另事件，不倒填训练方法。

### [Mind Lab colocated LoRA RL](https://www.mindlab.im/updates/building-trillion-parameter-reasoning-rl-with-10-gpus)

原文 §§3–5 说明冻结 Kimi K2、选 dense 与 expert LoRA、混合 TP/PP/EP/SP 和分片更新，补了分布式保存/装载/合并而非只有低秩矩阵。10% 在文中同时指训练 GPU 量级、参数与通信估算；§5 跨模型控制不是同一 Kimi full-RL 完整对照，基座 forward/rollout 与模型人口不同，保实际设计条件、无同品质或 GPU 万能比例。

### [Transformers 5.0.0rc0](https://github.com/huggingface/transformers/releases/tag/v5.0.0rc0)

RC #41505 把 default dynamic cache 实例化从通用 generate 移到模型 forward，是否 use_cache、传入 cache 类型及 encoder/decoder 双缓存分别处理；非默认 cache 仍有显式路径。Tagged RC 说明和 patch 针对兼容性，不能说所有模型、旧 tuple 和外部推理框架都无缝；迁移先核实际 cache 状态读取及停止。

### [Beyond Confidence: Adaptive and Coherent Decoding for Diffusion Language Models](https://arxiv.org/html/2512.02044v1)

§3.1–3.3 的 CCD 从缓冲历史上下文采样并汇总边缘分布，再据预算选下一批 token，区别只看当前置信与另一个向前预测路径。§4.3–4.5 对比预算/配置；历史分布一致性不能直接证明全局生成正确性，附加采样和状态开销计入总时间，原基座和任务外需复核。

### [Microbenchmarking NVIDIA's Blackwell Architecture: An in-depth Architectural Analysis](https://arxiv.org/html/2512.02189v1)

§III/IV/VI 与 VII-B 的 H200/B200 区分 TMEM 指令流水、FP4/FP6 路径及 LLM 样例，计算提升与不同 SM 数、内存和 low precision 条件叠加。不同 working set 触发不同 cache 层，原 precision/matrix/batch 决定比较；不以峰值 FLOPS 批准实际线上落差。

### [See, Hear, and Understand: Benchmarking Audiovisual Human Speech Understanding in Multimodal Large Language Models](https://arxiv.org/html/2512.02231v1)

§3.1–3.4 将说话人、时间与话语内容绑定，区分实际需要双模态的题。§4.2–4.3 比较原样及削弱信息通道，仍依赖问题构造、音视频采样和选择题；可暴露单模态 shortcut，不能从单项下降得出全部模型使用哪一层或有因果融合。

### [Synthetic Error Injection Fails to Elicit Self-Correction In Language Models](https://arxiv.org/html/2512.02389v1)

§3.1–3.5/Figs.2–4 按乘法和 4×4 Sudoku 构造合成反事实并对照实际错误形态；§4–5 训练/评价分开监督恢复和完整求解，synthetic failed 在原组合不普遍生产可用的修正能力。对照无法穷尽真实轨迹依赖；乘法/Sudoku 不能推广到任意任务，也未证明只有 RL 才可能改进。

### [Process-Centric Analysis of Agentic Software Systems](https://arxiv.org/html/2512.02393v1)

§2.1–2.3 标准化轨迹为图及文本序列，§3.1–3.4 对软件代理复用轨迹、成功与失败分层。序列模式出现和路径效率都是观测代理，环境与模型变体相关；不能从形态归因到真实代码故障，用途限可验证工作流诊断。

### [WorldMM: Dynamic Multimodal Memory Agent for Long Video Reasoning](https://arxiv.org/html/2512.02425v1)

§3.1–3.3/Fig.2 记忆分视觉/语义/episodic 模态，查询可扩大或缩小时间范围并取得原局部视觉。§4.3–4.7 分组件和耗时，初建索引、重复查询和帧采样都占预算；不由长视频 benchmark 推实时流或通用视觉记忆可靠。

### [Does Hearing Help Seeing? Investigating Audio-Video Joint Denoising for Video Generation](https://arxiv.org/html/2512.02457v1)

§3.1–3.3 用双模态 full attention 和共享时间轴编码，§4.1–4.4 以两套数据作匹配 T2V / T2AV 分支；同步、有声过程和视频输出质量分别验。共同更改输入条件、模型交互和成本，结果限该训练数据、采样对齐与测试集；域外动作不靠音画联合认证。

### [WorldPack: Compressed Memory Improves Spatial Consistency in Video World Modeling](https://arxiv.org/html/2512.02473v1)

§4.1–4.3 分动作条件视频、事件检索及轨迹 packing，§5–6 用 LoopNav 的 Minecraft 重访和实拍案例测场景一致性。过去生成片段只是有条件记忆，视觉覆盖/重访不含物理世界正确性证明；检索错误、遮挡及时间一致性仍需测。

### [AVGGT: Rethinking Global Attention for Accelerating VGGT](https://arxiv.org/html/2512.02541v1)

§3.1–3.2 的 VGGT attention 可视化先用于建议层分工，§4.2–4.3 以早层/较后层替换或子采样分支，§5.2–5.4 对稀疏/密集配置做消融。热图不能直接证因果机制；局部几何性能和 latency 只限相应模型视角总体、替代算子及预算。

### [CUDA-L2: Surpassing cuBLAS Performance for Matrix Multiplication through Reinforcement Learning](https://arxiv.org/html/2512.02551v1)

§2.3–2.4 先验可运行、数值正确并使用外部计时；§4.1–4.3 对 1000 个 HGEMM 形状与 cuBLAS、cuBLASLt、torch.matmul 分别比较。逐形状选择 winner 与单一算法投产不同，离线生成和 serving 搜索时长也分开。评测限矩阵类型和实际基线，不保未经轮到的 shape、精度或硬件。

### [VLM-Pruner: Buffering for Spatial Sparsity in an Efficient VLM Centrifugal Token Pruning Paradigm](https://arxiv.org/html/2512.02700v1)

§3.2–3.3 以 pivots 及空间覆盖区选视觉 token，再按 SWA 补回一部分，§4.3–4.5 分图像和视频、保留率、选择成本。视觉均匀探索和语义保真不同；稀疏剪枝质量和 kernel 利用率要分别测，不能由覆盖几何推所有语义。

### [OptPO: Optimal Rollout Allocation for Test-time Policy Optimization](https://arxiv.org/html/2512.02882v1)

§3.2 用 Bayesian 序贯判定比较投票一致度，§3.3 将保留样本用于 test-time 更新；§4.2–4.4 将采样时间、最终精度和监督训练对照分列。共有偏差和相关采样可过早一致，belief 依赖先验和原概率模型，作者基座与评测不构成普适最优/无标签真值。

### [Distribution-Calibrated Inference time compute for Thinking LLM-as-a-Judge](https://arxiv.org/html/2512.03019v1)

§3/Table 1–2 测允许 ties 对位置偏差的影响，§4–5/Tables 3–5、Fig.3 由三点分布向人群基准映射。跨域转移有方向差，平均误差/准确率分别解释；原人类 rater 有抽样与偏好噪声，不把模型投票次数当独立真值。

### [TokenPowerBench: Benchmarking the Power Consumption of LLM Inference](https://arxiv.org/html/2512.03024v1)

原架构、Figs.1–5 给 workload 定义、prefill与 decode、GPU 和总量比较，改变 batch 和输入输出比后结论移动。整系统边界依赖仪表/空闲扣除，GPU power 不等机房能耗；报告能耗分母及 token 数和延迟，总服务质量/SLO 还须核。

### [Mind Lab Memory Diffusion](https://www.mindlab.im/updates/exploring-agentic-memory-beyond-reasoning-and-tool-use)

原始文章 Mask, Allocate, Refill 逐片段选抹写区、定预算、用 AR FIM 重填；未来 DLM 另分支。LoCoMo 93% 明确排除对抗样本，输入切片/实施/全费及可复核的匹配对照不足。改变的是送模派生轨迹及 tag，原观测历史、权限、用户所见事实不随 FIM 写回；局部处理窗口不足以宣称整个 agent O(1)。

### [vLLM 0.12.0](https://github.com/vllm-project/vllm/releases/tag/v0.12.0)

0.11.2→0.12.0 与 #27743 对同一逻辑块给共同 backing tensor，须 connector opt-in、单一 AttentionSpec 组及支持包含 layer 轴的 backend stride；内部 permute 后仍按层访问，通用路径按层登记。跨层连续要看 stride，不能从形状断言。#27793 的驻留抽样测量、#29559 新 runner 的 EAGLE graph 不作同一收益。wheel+release 都是 12-03，未执行 CUDA。

### [SGLang 0.5.6](https://github.com/sgl-project/sglang/releases/tag/v0.5.6)

基于 0.5.5.post3→0.5.6 的 exact patch #13488，以可见父前缀的末端 hash 和本页 token 链接，split 同步切 parent/child hash 序列，便于 Dynamo 对照事件；该变更是确定身份的信号，不证明每条事件必到或实际可读。#13547 拆 MHA/MLA 的 FP4 存储与 scale，运行与下游质量需单验。#13142 中预占调度已更新 running_batch，新代码停止二次扣计；代码先行与 GA 日期分别记。

### [OD-MoE: On-Demand Expert Loading for Cacheless Edge-Distributed MoE Inference](https://arxiv.org/html/2512.03927v1)

§3.1–3.3 分 CPU DRAM 与 GPU、shadow token/KV 对齐和 round-robin 调度，在真正选路前用预测掩盖 I/O。§4.2–4.4 测部署、单步偏差与整体时间，漏预测仍需取实际只读 expert、误预测会多读，不能把实验通信或机器条件扩给 SSD/异构节点。

### [Diagonalizing the Softmax: Hadamard Initialization for Tractable Cross-Entropy Dynamics](https://arxiv.org/html/2512.04006v1)

§3–4 在 Hadamard 初始、两层线性 unconstrained feature model 中得到化简后收敛分析，§4.3–4.4 的 plateau 与非单调侧不能套平方损失。§5/§6 理论方向与数值实验分开，不能推广到任意高维网络或神经坍缩的实训证明。

### [AugServe: Adaptive Request Scheduling for Augmented Large Language Model Inference Serving](https://arxiv.org/html/2512.04013v1)

§4.2–4.4 对未知返回预分配，回来后用实测状态修正并动态控制 token 批。§5.1–5.4 的 Merge/ToolBench、历史 workload 复现、既定 SLA 和 OPT 等基座决定 goodput；需要保外部等待、KV 迁移/重算和尾部公平，不比较未配对 vLLM 版本或工具网络环境。

### [PSA: Pyramid Sparse Attention for Efficient Video Understanding and Generation](https://arxiv.org/html/2512.04025v1)

§3.2–3.5/Figs.2–3 构造层级 KV block 和多级 mask，保较高重要块细粒度、较粗层表示替代部分读；§4.2–4.5 的 training-free/蒸馏/理解分开。粗粒度未还原原 attention，视觉局部错误、mask 成本和 kernel 实际 shape/occupancy 单独验。

### [RELIC: Interactive Video World Model with Long-Horizon Memory](https://arxiv.org/html/2512.04040v1)

§3–4 将动作条件 teacher、流式 student 及检索过去参考帧区分，长时训练的 replayed back-propagation 与线上读参考是两种状态。§5 的合成/实验轨迹和实时条件限定原声明，镜头控制和场景重构不提供物理动作、真实世界重放或普适稳定保证。

### [Decoding Large Language Diffusion Models with Foreseeing Movement](https://arxiv.org/html/2512.04135v1)

§4.1–4.2 用局部置信生成 shortlist 后以预测未来状态重排，另给加速替代；§5.1–5.2/Tables 2–3 限 LLaDA 等测试设置，不把理论的假设 proxy 当精确目标支持，也不和仅汇聚过去上下文的 CCD 合计成本或收益。

### [Dynamo 0.7.0.post1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.7.0.post1)

六项 exact delta #4754 恢复 Python stub 期待的 worker_id 位置，Rust binding 明确仅接受参数且实际 identity 由 component connection_id 取得。#4645 改用 TensorRT-LLM 1.2.0rc3 并更新默认 NIXL（下层 UCX），直接 UCX 是可选配置；和实际 rc5 发布、事件送达、传输速度及 readiness 分开。额外 KServe gRPC metrics 配置不能保证其端口可用或客户端兼容。

## 5. 缺口与下一步

下列为本窗终态保留项，不支持正面证据、Books 或无遗漏断言。指定材料到达后才定点重开。

- 现有七个 Daily 实际日窗齐全。[同期原始列表及逐项旧稿差额](./_sources/PAPER_DELTA.md)覆盖已有日期信号、关闭理由和后窗。旧的带会议信号、未公开原字段和孤立版本处置未变成可执行待办；需要有题目、版本和可核日的同期正文，才只重开相应家族。12-08 New 及 Mistral 等具名后续归 W50。
- [来源矩阵](./_sources/DAILY_REUSE.md)列实际对到的 OpenAI、Google、Meta、Qwen、Z.ai、MiMo、MiniMax、Seed 等范围。仅有可见目录、没有机构历史全集时，需目标期可核原发布或完整历史切片。[周级机构](./_sources/WEEKLY_ORG.md)明确 Ai2 Papers、Physical Intelligence 429、Reflection 和 EverMind 原缺口。依这些覆盖限制不能得出无遗漏。
- [工程记录](./_sources/WEEKLY_PROJECTS.md)保存发布和制品夹窗。Transformers v4.57.3→v5 RC 整体 compare 返回 HTML，必要 #41505 精确 patch 可读，只据局部命题；无法以目前的覆盖断言所有行为或 backend 兼容。DeepSeek 旧「12-05 v2」没有精确论文/制品支持；若以后有同期署名说明和历史版本全文，核对应纠错，不用示例启动时间补造。
- 腾讯混元全源与已识别的相同材料继续沿 [Stop](../../../2026/weekly/2026-W01/README.md#5-缺口与下一步)。已知 ChallengeRequired、Google OpenReview `FDruZlKWUb` 和本周具名的历史验证限制亦停止；只保原身份和真实请求角色。用户明确恢复且来源可用时才重开对应材料。安全评估留在有限防御或排除，不提供可执行的滥用流程。

## 6. 复核

复核者：`/root`，独立于报告和 Ch50 作者 `/root/week_acceptance`。
结论：通过

`/root` 对首批工程、旧三家族及代表性论文做独立准入/反侧校准。Ch50 的跨层布局写前复读了 #27743 的条件、分配和 fallback；实际写后读回 Ch50 L234 和两侧内容，仅该段新增。已有索引对象 `00322d13f24c90647161d49832ee640a698e638a` 保持。没有跑模型或 GPU 运行基准。


核七份实际自然日与 499 个复用键、137 个具名日期线索和全部 28 个家族的证据与 Books 处置。直接核 Ch50 动机、实际 #27743 优先条件和 fallback，保书稿两侧及原索引。工程样本包括 SGLang 树分裂的事件键、Transformers 缓存消费、Dynamo rank／worker identity、TRT DSA 前缀与上下界。精确审阅论文的实际限定、原对照与作者推断，核 WorldMM、WorldPack、RELIC 不因同称记忆而同证，CCD 与前视排序独立。按同族重复、真实公告日、方法反侧、历史缺段和安全类别抽检排除项。DeepSeek 12-01 固定 PDF、12-03 arXiv v1 内容差额以及 12-05 登记角色均核对，Titans/MIRAS 沿既有独立日报。V3、42 项周窗测试、234 个相对链接、工作区和暂存区差异检查通过。
