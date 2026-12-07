# Weekly Research — 2025-W28

**规范：** V3
**窗口：** 2025-07-06 ～ 2025-07-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T11:44:52+08:00

## 1. 结论

七份 Daily 覆盖北京时间 07-06～12；07-11 Daily 以已授权并独立验收的 07-10 补充自然日覆盖目标日。原候选表有 533 个唯一键（530 个 arXiv ID、3 个其他 URL，含其表内关闭或争议项），本周复用各自证据和 Books 判断。Helix、Kimi K2、FlexOlmo 及节后四篇不重复评分。

本周新增 28 个候选家族，24 项深入、4 项标准；Books 1 项整合、24 项已有覆盖、3 项仅报告。DeepSpeed 把算子精度、通信转换与更新验收分开，已落到 Ch41。vLLM 与 FlashInfer 版本差额表明混合状态布局、尾块和空输入需要各自验证。METR 的实际工单随机试验观察到特定工具组耗时增加；SmolLM3 保留长文续训、推理外插和后训练回归的不同边界。来源历史片、精确早稿资格和后续论文归属见 §5。旧稿原件保存在 [原档](./_sources/LEGACY_2040758.txt)，只用于定位具名差额。

## 2. 来源覆盖

[Daily 复用及覆盖日期矩阵](./_sources/DAILY_REUSE.md)列出真实材料、窗口与回执。缺口仅重开相关来源或材料。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 07-06, 07-08, 07-12 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-ANTHROPIC | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 07-07, 07-08, 07-09, 07-11 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-GOOGLE-AI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 07-06, 07-07, 07-08, 07-09, 07-10, 07-12 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-META-AI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 07-07, 07-09, 07-10, 07-12 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-QWEN | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-DEEPSEEK | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 07-12 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-MOONSHOT | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-TENCENT-HUNYUAN | 沿 [全源 Stop](../../../2026/weekly/2026-W01/README.md#5-缺口与下一步)。历史目录或明确识别的同身份材料保留停止。 | 受阻 | 仅在用户明确恢复授权后定点继续。 |
| SRC-ZAI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 07-06, 07-07, 07-08, 07-09, 07-10, 07-11, 07-12 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-BYTEDANCE-SEED | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 07-06, 07-07, 07-08 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-BAIDU-ERNIE | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 07-12 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-XIAOMI-MIMO | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 07-06, 07-07, 07-08, 07-09, 07-10 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-MINIMAX | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 07-06, 07-07, 07-08, 07-10, 07-11, 07-12 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-ARXIV | 复用 Daily 主题和 [原停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)。定点核旧稿 35 个表外 ID、节后延期四篇及受新证影响的已记录日级日期；[原榜差额](./_sources/PAPER_DELTA.md#原始公告停止位置)证实 07-09/10/11/14/15 的实际 New 区，后两日作窗外边界。 | 受阻 | 原日级未索引修订和具名更早正文资格仍保留，见 §5。榜单只定位具名交集。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 07-03 AI for Citizens → 07-10 [Devstral](https://mistral.ai/news/devstral-2507/) → 07-15 Voxtral。读发布核心及具名 Small/Medium 接口。 | 已检查 | Small 1.1 同架构开权重，支持两种接口。官方榜单和 API 档位未给独立适配比较或新训练机制。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 没有定日本窗分页；[Research 偏移 68](https://allenai.org/research?o=68) 的实际结果 07-01 SciArena → 07-09 [FlexOlmo](https://allenai.org/blog/flexolmo) → 07-18 AutoDS。已回查同题正式卡与 Daily。 | 受阻 | FlexOlmo 与 07-10 arXiv DOI v1 同核心，已由 07-11 Daily 实际审阅及落书；文章显示 07-09，分开保留各原口径。仍缺同期 Papers 目录或其他具日原件。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 可见 4 个日期卡，近窗边界 05-29 Kontext → 11-25；具名事件沿 W27 NVIDIA 筛查。 | 已检查 | 只覆盖现存四张 Research 卡和承接事件。 |
| SRC-PHYSICAL-INTELLIGENCE | [Blog](https://www.pi.website/blog) 本窗定点请求 429；[官方首页](https://www.pi.website/) 200，未给覆盖本周的具日目录；保留已见 05-28 Knowledge Insulation 边界。 | 受阻 | 需可读的 07-06～12 官方研究目录或带日期的同主题原文。 |
| SRC-WORLD-LABS | [Research/Insights](https://www.worldlabs.ai/blog) 所见研究卡 2024-12-02 Generating Worlds → 2025-09-16 Bigger and Better Worlds；另查访谈日期两端。 | 已检查 | 可见不同栏目按各自实际时间段。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 三项；2024-09-04 → 2025-07-03 → 2026-07-26。 | 已检查 | 07-03 为领导职务、人事离任和组织信息，未新增研究机制。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 显示至 08-09，[News](https://reflection.ai/news) 当前已见日期为后窗，检查页面停止位置。 | 受阻 | 需要能覆盖本窗的首方归档段或具日具名原件。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 首个公开发布 2026-03-10。 | 不适用 | 此机构公开运营晚于本窗。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 可读末端 09-10，[News](https://thinkingmachines.ai/news/) 末端 10-01。 | 受阻 | 需要本窗带原公开日的技术页或历史列表。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 06-23 [SYNTHETIC-2 预告](https://www.primeintellect.ai/blog/synthetic-2) → 07-10 [数据发布](https://www.primeintellect.ai/blog/synthetic-2-release) → 08-27 Environments Hub；核 07-10 实际数据卡和作者结果。 | 已检查 | 06-23 已有 proof 与任务方案，本次只审实际数据和运行统计差额。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 06-23 RLT → 07-01 [AB-MCTS](https://sakana.ai/ab-mcts/) 英日双版本 → 07-29 Applied Team；复核旧版与新增 ARC-AGI-2。 | 已检查 | 同语言镜像去重，当前代码树只支持可复查路径。 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 机构公开见 2026-05；可见公开研究始于 2026-06。 | 不适用 | 晚于窗口。 |
| SRC-MIND-LAB | [Publications](https://www.mindlab.im/publications) 已见最早 2026-05-12，[Updates](https://www.mindlab.im/updates) 已见最早 2025-12-01；结合仓库已存原始源起点。 | 不适用 | 本窗早于机构入口所公告节点。 |
| SRC-SAND-AI | [Research](https://sand.ai/research/) 04-21 MAGI-1；[MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases) 无发布表；[MagiAttention 第 2 页](https://github.com/SandAI-org/MagiAttention/releases?page=2) 5 项，05-28 v1.0.2 → 07-30 v1.0.3。 | 已检查 | 只覆盖公开工件和实际标签区段。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 所见至 09-30，[EverOS Releases](https://github.com/EverMind-AI/EverOS/releases) 所见末项 2026-06-06。 | 受阻 | 缺本窗历史带日切片；未来作品不可倒填。 |
| SRC-METR | [Research](https://metr.org/research/) 06-27 DeepSeek/Qwen Evaluation → 07-10 [开发者生产率随机试验](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) → 07-14 跨域 Time Horizon；另核 [Updates](https://metr.org/blog/) 和具名精确稿。 | 已检查 | 当前页 2026 follow-up 明示时点限制，保留当期有限试验；07-14 另周。 |
| SRC-PYTORCH | [第 2 页](https://github.com/pytorch/pytorch/releases?page=2) 10 条，[v2.7.1](https://github.com/pytorch/pytorch/releases/tag/v2.7.1) 06-05 → [v2.8.0](https://github.com/pytorch/pytorch/releases/tag/v2.8.0) 08-07。 [PyPI torch](https://pypi.org/pypi/torch/json) 2.7.1 06-05 → 2.8.0 08-06。 | 已检查 | 只覆盖版本列表和明确发布事件。 |
| SRC-MEGATRON-LM | [第 4 页](https://github.com/NVIDIA/Megatron-LM/releases?page=4) 10 条，[core_v0.13.0rc2](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.13.0rc2) 07-03 → [core_v0.14.0rc0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc0) 07-07 → [core_v0.12.2](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.12.2) 07-09 → [core_v0.14.0rc1](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc1) 07-14。 [PyPI megatron-core](https://pypi.org/pypi/megatron-core/json) 0.13.0rc2 07-03 → 0.14.0rc0 07-07 → 0.12.2 07-09 → 0.14.0rc1 07-14。 | 已检查 | 0.14.0rc0 与 0.12.2 维护支分开，核 exact patch 的 49／8 个提交。 |
| SRC-DEEPSPEED | [第 3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3) 10 条，[v0.17.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.1) 06-10 → [v0.17.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.2) 07-08 → [v0.17.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.3) 07-29。 [PyPI deepspeed](https://pypi.org/pypi/deepspeed/json) 0.17.1 06-10 → 0.17.2 07-08 → 0.17.3 07-29。 | 已检查 | 同版正式发布与 PyPI sdist 同日，定点核 #6993、#7376、#7366。 |
| SRC-VERL | [第 1 页](https://github.com/verl-project/verl/releases?page=1) 10 条，[v0.4.1](https://github.com/verl-project/verl/releases/tag/v0.4.1) 06-27 → [v0.5.0](https://github.com/verl-project/verl/releases/tag/v0.5.0) 07-24。 [PyPI verl](https://pypi.org/pypi/verl/json) 0.4.1 06-27 → 0.5.0 07-24。 | 已检查 | 只覆盖版本列表和明确发布事件。 |
| SRC-VLLM | [第 5 页](https://github.com/vllm-project/vllm/releases?page=5) 10 条，[v0.9.2rc1](https://github.com/vllm-project/vllm/releases/tag/v0.9.2rc1) 07-04 → [v0.9.2](https://github.com/vllm-project/vllm/releases/tag/v0.9.2) 07-08 → [v0.9.2rc2](https://github.com/vllm-project/vllm/releases/tag/v0.9.2rc2) 07-07 → [v0.10.0rc1](https://github.com/vllm-project/vllm/releases/tag/v0.10.0rc1) 07-20。 [PyPI vllm](https://pypi.org/pypi/vllm/json) 0.9.1 06-11 → 0.9.2 07-08 → 0.10.0 07-25。 | 已检查 | 07-04 rc1 作前序，读取 rc1→GA 的 40 个 patch 标题和 #20016 必要实现／测试。 |
| SRC-SGLANG | [第 4 页](https://github.com/sgl-project/sglang/releases?page=4) 10 条，[v0.4.8](https://github.com/sgl-project/sglang/releases/tag/v0.4.8) 06-25 → [v0.4.10](https://github.com/sgl-project/sglang/releases/tag/v0.4.10) 08-01。 [PyPI sglang](https://pypi.org/pypi/sglang/json) 0.4.8.post1 06-26 → 0.4.9 07-06 → 0.4.9.post1 07-09 → 0.4.9.post2 07-12 → 0.4.9.post3 07-23。 | 已检查 | 此组三版为 PyPI 首个 wheel 与精确 tag compare，GitHub Releases 目录未列同版公告。 |
| SRC-TRITON-LANGUAGE | [第 1 页](https://github.com/triton-lang/triton/releases?page=1) 8 条，[v3.4.0](https://github.com/triton-lang/triton/releases/tag/v3.4.0) 07-31。 [PyPI triton](https://pypi.org/pypi/triton/json) 3.3.1 05-30 → 3.4.0 07-31。 | 已检查 | 只覆盖版本列表和明确发布事件。 |
| SRC-FLASHINFER | [第 36 页](https://github.com/flashinfer-ai/flashinfer/releases?page=36) 10 条，[v0.2.7.post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.7.post1) 07-02 → [v0.2.8rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.8rc1) 07-09 → [v0.2.8](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.8) 07-15。 [PyPI flashinfer-python](https://pypi.org/pypi/flashinfer-python/json) 0.2.7 07-01 → 0.2.8rc1 07-09 → 0.2.8 07-22。 | 已检查 | 07-01 的 .2.7 与 post1 沿 W27；这里只审 .2.8rc1 的新增 mask/空 KV 与具名变化。 |
| SRC-NCCL | [第 2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 条，[v2.28.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.28.3-1) 10-07。 [PyPI nvidia-nccl-cu12](https://pypi.org/pypi/nvidia-nccl-cu12/json) 2.27.5 06-26 → 2.27.6 07-16。 | 已检查 | 现存 Releases 无近窗历史下界，PyPI 对应 CUDA 12 工件提供相邻版本。 |
| SRC-HF-TRANSFORMERS | [第 8 页](https://github.com/huggingface/transformers/releases?page=8) 10 条，[v4.53.1](https://github.com/huggingface/transformers/releases/tag/v4.53.1) 07-04 → [v4.53.2](https://github.com/huggingface/transformers/releases/tag/v4.53.2) 07-11 → [v4.53.2-modernbert-decoder-preview](https://github.com/huggingface/transformers/releases/tag/v4.53.2-modernbert-decoder-preview) 07-16。 [PyPI transformers](https://pypi.org/pypi/transformers/json) 4.53.1 07-04 → 4.53.2 07-11 → 4.53.3 07-22。 | 已检查 | 只核 4.53.2 边界修复；SmolLM3 tokenizer map 连回该模型同族发布。 |
| SRC-KSERVE | [第 2 页](https://github.com/kserve/kserve/releases?page=2) 10 条、[第 3 页](https://github.com/kserve/kserve/releases?page=3) 10 条，[v0.15.2](https://github.com/kserve/kserve/releases/tag/v0.15.2) 05-27 → [v0.16.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.16.0-rc0) 09-15。 | 已检查 | 只覆盖版本列表和明确发布事件。 |
| SRC-RAY | [第 3 页](https://github.com/ray-project/ray/releases?page=3) 10 条，[ray-2.47.1](https://github.com/ray-project/ray/releases/tag/ray-2.47.1) 06-19 → [ray-2.48.0](https://github.com/ray-project/ray/releases/tag/ray-2.48.0) 07-19。 [PyPI ray](https://pypi.org/pypi/ray/json) 2.47.1 06-18 → 2.48.0 07-19。 | 已检查 | 只覆盖版本列表和明确发布事件。 |
| SRC-MCP | [第 1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 条，[2025-06-18](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-06-18) 06-19 → [2025-11-25-RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2025-11-25-RC) 11-15。 | 已检查 | 只覆盖版本列表和明确发布事件。 |
| SRC-TENSORRT-LLM | [第 7 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=7) 10 条、[第 8 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=8) 10 条，[v1.0.0rc1](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc1) 07-03 → [v1.0.0rc2](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc2) 07-08 → [v1.0.0rc3](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc3) 07-16。 [PyPI tensorrt-llm](https://pypi.org/pypi/tensorrt-llm/json) 1.0.0rc1 07-01 → 1.0.0rc2 07-08 → 1.0.0rc3 07-16。 | 已检查 | 按影响定点读 rc2 #5675、#5712、#5710，保留 RC 限制。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [第 7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) 10 条，[v0.3.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.3.1) 07-02 → [v0.3.2](https://github.com/ai-dynamo/dynamo/releases/tag/v0.3.2) 07-18。 | 已检查 | 只覆盖版本列表和明确发布事件。 |
| SRC-OPENREVIEW | 定点 [Teach Old SAEs](https://openreview.net/forum?id=d4XXFVAlV7)，论坛挑战、API2 与 PDF 返回 403，变更页只返回客户端壳；复用既有 Daily 的另组论坛停点。 | 受阻 | 需首个公开修订、公开时间与同期正文，07-18 arXiv 不能确定早稿。 |
| 表外：[Hugging Face Research Blog](https://huggingface.co/blog/smollm3) | 定点旧稿 SmolLM3 07-08 正文、权重卡和 4.53.0/4.53.2 接口。 | 已检查 | 日志、中间检查点等后发文件只作后续事件。 |
| 表外：[xAI](https://x.ai/news/grok-4) | 只读 Grok 4 原页 July 9 与 datePublished，基础版、Heavy、工具和成绩口径。 | 已检查 | 厂商给产品能力和混合工具预算的结果，缺独立比较或公开机制差额。 |
| 表外：[NVIDIA Technical Blog](https://developer.nvidia.com/blog/asking-an-encyclopedia-sized-question-how-to-make-the-world-smarter-with-multi-million-token-real-time-inference/) | 仅同一 Helix 07-08 BJT 事件，关联 arXiv、原近窗快照和 Daily Ch56 写后回执。 | 已检查 | arXiv 另存稿不重复计数，GB200／模型 FP4 只沿原仿真条件。 |
| 表外：[GitHub 原始补丁](https://github.com/RussianNLP/DRAGON) | 定点核 DRAGOn 两次后续变更及所列精确 release/PR。官方 REST 403 后核公开 Release、compare patch 和条目正文。 | 已检查 | 后续 DRAGOn 修订用来限制 v1 数值。 |
| 表外：[都灵大学存档](https://iris.unito.it/handle/2318/2106371) | 只核 NeVe 的会议书目、同期 arXiv 和 [作者稿可用字段](https://iris.unito.it/retrieve/c6d6fc62-5500-41dc-9bd1-2b26df64b40e/2507.05309v1.pdf#page=1)；另核 Cross-Distillation 的 ACM DOI online 日期。 | 已检查 | IJCNN 会期 06-30～07-05，作者稿机构可用 11-19，KDD 会议论文条目 online 08-03。书目事件各自保留。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SGLang 0.4.9 与 post1、post2](https://pypi.org/project/sglang/0.4.9/) | 2025-07-06 | CPU/GPU KV 搬运按页大小选 IO，PD 的批发送回滚与路由资格限制改变版本验收；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md#cache-tree-统一的是-identity不是所有状态的物理语义) |
| [Megatron Core 0.14.0rc0 与 0.12.2 维护支](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc0) | 2025-07-07 | 双缓冲资格与 NCCL user-buffer 注册分开，维护支独立收紧非可信输入解析；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-MEGATRON` [Ch40](../../../../books/part-04-training-system/40-megatron.md#kernel-optimization-与并行策略相互约束) |
| [DeepSpeed 0.17.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.2) | 2025-07-08 | PyTorch autocast 管算子，ZeRO 对代表模块参数单独决定通信 dtype，运行资格与更新验收分账；3 + 2 + 3 = 8 | 深入完成 | 整合：`TRAIN-DEEPSPEED` [Ch41](../../../../books/part-04-training-system/41-deepspeed.md#mixed-precision-是状态策略) |
| [vLLM 0.9.2 GA](https://github.com/vllm-project/vllm/releases/tag/v0.9.2) | 2025-07-08 | V1 支持受限 attention–SSM 混合状态，分状态写入并校验可共享页格式；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-VLLM` [Ch50](../../../../books/part-05-inference-system/50-vllm.md#可复用-kv-首先是一份语义契约) |
| [TensorRT-LLM 1.0.0rc2](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc2) | 2025-07-08 | MTP 采样状态使用共同 slot，DeepEP dispatch／combine 的适配层须在适配层保容量、形状与回收；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#execution-plan-先拥有-state再选择-kernel) |
| [SmolLM3: smol, multilingual, long-context reasoner](https://huggingface.co/blog/smollm3) | 2025-07-08 | 分段长度续训、推理外插和后训练保留回归各自验收，checkpoint 合并局部修复 RULER；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#mid-training能力生产链中的独立阶段) |
| [Put Teacher in Student’s Shoes: Cross-Distillation for Ultra-compact Model Compression Framework](https://arxiv.org/html/2507.04636v1) | 2025-07-08 | 小词表与 teacher-head 参数复用各有容量阈值，量化后复杂读理解可退；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#distillation先定义目标与-prefix再比较-teacher) |
| [LOOM-Scope: a comprehensive and efficient LOng-cOntext Model evaluation framework](https://arxiv.org/html/2507.04723v1) | 2025-07-08 | 将 Benchmark、执行与判分独立配置，识别长文加速对照中 batch 改变；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [FlashInfer 0.2.8rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.8rc1) | 2025-07-09 | 末 tile mask 和 Blackwell 空 KV 的语义/推进分责，加入相应 shape 测试；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#两种稀疏性必须共享地址合同却不必共享-kernel) |
| [ECom-Bench: Can LLM Agent Resolve Real-World E-commerce Customer Support Issues?](https://arxiv.org/html/2507.05639v1) | 2025-07-09 | 终态、必要查询、回复三域同时成立，再以全部 k 次成功暴露稳定性差额；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md#offline-world-是可验证的数据工厂不是-live-workflow-的替身) |
| [DRAGOn: Dynamic RAG Benchmark On News](https://arxiv.org/html/2507.05713v1) | 2025-07-09 | 同一 RAG 流水线绑定滚动 corpus 和私有 scorer 版本，后续修复划去 v1 榜单；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#rag-端到端评估必须保留阶段级归因) |
| [CoreCodeBench: A Configurable Multi-Scenario Repository-Level Benchmark](https://arxiv.org/html/2507.05281v1) | 2025-07-09 | 用未改代码复测量出测试基线，以剩余可改善项补充首答全通过率；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先确认量尺的含义再读取分数) |
| [Structured Captions Improve Prompt Adherence in Text-to-Image Models (Re-LAION-Caption 19M)](https://arxiv.org/html/2507.05300v1) | 2025-07-09 | 同图同内容对照固定 caption 分项的顺序，短微调和不同 scorer 下收益收窄；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#collection-protocol-为什么先于-filtering-定义数据) |
| [METR: Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) | 2025-07-10 | 实际工单随机分配工具可用性，整体实际用时与事后速度感知相向背离；3 + 2 + 3 = 8 | 深入完成 | 仅报告：历史模型与特定熟悉仓库群体的部署证据 |
| [SYNTHETIC-2 Release: Four Million Collaboratively Generated Reasoning Traces](https://www.primeintellect.ai/blog/synthetic-2-release) | 2025-07-10 | 分开实际推理执行 proof、程序难度标注与可用 SFT/RL split，给生成运营代价证据；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#可验证数据也要保持-policy-relative-sweet-spot) |
| [Transformers 4.53.2](https://github.com/huggingface/transformers/releases/tag/v4.53.2) | 2025-07-11 | 把长度上限与 EOS 的输出提交明确拆开，滑窗分支的回退另行核对；3 + 1 + 2 = 6 | 深入完成 | 仅报告：修复特定版本的生成兼容边界 |
| [TokenShapley: Token Level Context Attribution with Shapley Value](https://arxiv.org/html/2507.05261v1) | 2025-07-09 | 用 KNN 预测器效用归因到响应 token，能提供局部来源线索，归因对象和生成过程要分别验证；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#先拆开证据交付实际消费与评价人口) |
| [Robust Multitask Robot Manipulation through Pretraining on Large Behavior Models](https://arxiv.org/html/2507.05331v1) | 2025-07-09 | 盲测随机次序与同起始条件切开多任务预训练、专用适配和跨分布效果；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#数据演进从专用演示到多来源对齐) |
| [SpaceVerse: A Satellite-Ground Synergistic Large Vision-Language Model System for Earth Observation](https://arxiv.org/html/2507.05731v1) | 2025-07-09 | 端侧先决定继续计算或提前 offload，再按内容预算传输，证据受链路和轻量校准限制；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#heterogeneous-offload-必须同时预算-preemption-与-state-transfer) |
| [CoRe: Benchmarking LLMs Code Reasoning Capabilities through Static Analysis Tasks](https://arxiv.org/html/2507.05269v1) | 2025-07-09 | 静态依赖分类和可核 trace 分开，逆源序、路径深度和外围上下文暴露不同失败；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先确认量尺的含义再读取分数) |
| [FuzzFeed: An Automatic Approach to Weakest Precondition Generation using LLMs and Fuzzing](https://arxiv.org/html/2507.05272v1) | 2025-07-09 | 对候选前置条件分别找违反后置条件和过强拒绝的测试证据，保留形式验证分工；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md#编译器反馈可以增量前移但只能验证已封闭前缀) |
| [ASSURE: Metamorphic Testing for AI-powered Browser Extensions](https://arxiv.org/html/2507.05307v1) | 2025-07-09 | 对扩展输入与实际消费 DOM 分开校验，并用等义变换和重复运行查一致性；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#输入接纳与清洗缩小影响面不授予新权限) |
| [Neural Velocity for hyperparameter tuning](https://arxiv.org/html/2507.05309v1) | 2025-07-09 | 按固定探针的跨 epoch 表示变化给 decay/stop 提案，保真实任务效用为独立验收；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限图像任务上的替代停止量尺 |
| [OASBuilder: Generating OpenAPI Specifications from Online API Documentation with Large Language Models](https://arxiv.org/html/2507.05316v1) | 2025-07-09 | 先查格式再查请求参数和响应属性，结构有效不能替真实接口准入；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md#工具资产的制备复用与文档更新) |
| [Going Beyond Heuristics by Imposing Policy Improvement as a Constraint](https://arxiv.org/html/2507.05328v1) | 2025-07-09 | 把 heuristic-only policy 作参考并用任务回报约束更新，约束对象和采样来源影响结果；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md#多目标-reward-的-bottleneck-聚合不能冒充-hard-constraint) |
| [Enhancing LLM Watermark Resilience Against Both Scrubbing and Spoofing Attacks](https://arxiv.org/html/2507.06274v1) | 2025-07-10 | 同一水印设计应分验删除后漏检、冒充误报及原输出质量，冗余支持在有限语料改善边界；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#检测单位与生成分布必须对应) |
| [The bitter lesson of misuse detection](https://arxiv.org/html/2507.06282v1) | 2025-07-10 | 外置分类、基础模型实际拒答、误拒分开，安全监测的标签与线上权限不同；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#隐私检测是-policy-bound-sensor不是安全判决) |
| [Towards Solving More Challenging IMO Problems via Decoupled Reasoning and Proving](https://arxiv.org/html/2507.06804v1) | 2025-07-10 | 把非正式策略、可检查子引理和最后组合分开，已核局部事实进入正确作用域仍需验收；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md#编译器反馈可以增量前移但只能验证已封闭前缀) |

## 4. 证据与知识整合

### [SGLang 0.4.9 与 post1、post2](https://pypi.org/project/sglang/0.4.9/)

0.4.9 wheel 是 07-06，post1／post2 首 wheel 是 07-09／12。定点读 [0.4.8→0.4.9](https://github.com/sgl-project/sglang/compare/v0.4.8...v0.4.9.patch) 的 #7236、[post1](https://github.com/sgl-project/sglang/compare/v0.4.9...v0.4.9.post1.patch) #7313 和 [post2](https://github.com/sgl-project/sglang/compare/v0.4.9.post1...v0.4.9.post2.patch) #7904/#7968。#7313 的 HiCache 小页 kernel 与大页 DMA 是可选路，不能由单路径时延推跨布局。#7904 测试 PD 拒绝 CacheAware，#7968 把同窗 #7236 的 Mooncake 批传输还原为逐次传输。当前 Ch51 分开 KV 身份、物理驻留和控制权；现有章的语义无需某版本跑分，未运行跨机 SLO。

### [Megatron Core 0.14.0rc0 与 0.12.2 维护支](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.14.0rc0)

[rc2→rc0 精确 compare](https://github.com/NVIDIA/Megatron-LM/compare/core_v0.13.0rc2...core_v0.14.0rc0.patch) 49 个 patch，!3533 增独立 FSDP double-buffer 开关，!3545 将 contiguous temporary gradient shard 的分配判断绑定该开关，!3557 单测把 NCCL user-buffer 的 PyTorch 版本资格单列。另 [0.12.2](https://github.com/NVIDIA/Megatron-LM/compare/core_v0.12.1...core_v0.12.2.patch) 07-09 为不同维护支，!3407 在独立 CLI 收紧配置和用户输入的求值边界；未执行输入、未测吞吐或分布式运行。Ch40 已把 buffer lifetime、collective overlap 与版本资格分别验收。

### [DeepSpeed 0.17.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.17.2)

[PR #6993](https://github.com/deepspeedai/DeepSpeed/pull/6993.diff) 与 tag 的 torch_autocast、engine、partition_parameters、stage_1_and_2／stage3 关键路径：PyTorch 作算子表决，按 module class 标记直接参数，相关梯度归约及 Stage 3 参数 all-gather 消费同一标记。原参数、默认通信 FP32，DeepSpeed 原 FP16、BF16 和 ZeRO 量化权重不与该入口并用。测试是限定阶段/配置的数值对照；另 #7376 释放 IPG buffer、#7366 Stage1/2 编译路径差额另计。Ch41 已在 loss scaling 和 W24 BF16 更新共识后落一段，实际 POST 已通过，未作性能保证。

### [vLLM 0.9.2 GA](https://github.com/vllm-project/vllm/releases/tag/v0.9.2)

[rc1→GA](https://github.com/vllm-project/vllm/compare/v0.9.2rc1...v0.9.2.patch) 实际 40 个提交；#20016 的 gpu_model_runner 将 attention 和 Mamba state 解包、校验 backend 页布局，必要时补齐 Mamba 页，单测明确关闭 prefix reuse 并保留受支持模型边界。07-07 rc2 到 07-08 GA 分记，EPLB 等此前已在 W27 rc1 审过，不因 GA 重评；未跑模型、SLO 或广泛 APC。Ch50 已有状态身份与物理兼容分责。

### [TensorRT-LLM 1.0.0rc2](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.0.0rc2)

[PR #5675](https://github.com/NVIDIA/TensorRT-LLM/pull/5675.diff) 将相关 MTP／sampler 状态改为同一 seq_slot；[PR #5712](https://github.com/NVIDIA/TensorRT-LLM/pull/5712.diff) 只在 DeepEPLowLatency 适配器按本轮跨 rank 最大 token 数裁前半路径，回到 combine 时按容量补回形状，仍有临时缓冲；[PR #5710](https://github.com/NVIDIA/TensorRT-LLM/pull/5710.diff) 验 chunking 空调用。以 W27 rc1 为基线，July 8 是 rc2/package 事件，未称整条 P/D 吞吐、所有 EP routing 或正式稳定。

### [SmolLM3: smol, multilingual, long-context reasoner](https://huggingface.co/blog/smollm3)

原文 Pretraining、Mid-training、Post-training 与 Model Merging，同期 [权重卡](https://huggingface.co/HuggingFaceTB/SmolLM3-3B) 原创建日期 07-08。3B/384 H100 主训练，额外 50B+50B 在 4k→32k→64k 完成长文续训，128k 用 YaRN 外推；100B FineWeb-Edu 的 GQA/NoPE 消融与全量模型不混。reasoning mid-training 后 RULER 回落，0.9 APO soup+0.1 长文中训 checkpoint 恢复披露的 RULER 读数。未给其他长文能力恢复或 APO 对 RL 普遍因果；Ch28 已明确阶段出口、保留和回退。

### [Put Teacher in Student’s Shoes: Cross-Distillation for Ultra-compact Model Compression Framework](https://arxiv.org/html/2507.04636v1)

exact v1 §§2.2–2.4、3.5–3.8、T4–5、Fig3–4、Appendix D。词表、浅深层接口和 quantization 逐阶段分账；保 3072 降至 2048 对 CLUE 的明显损伤，以及 EI-BERT 相比不做末段 PTQ 的 CrossKD-TP 在部分 MRC 减分。BERT/ALBERT、CLUE 与作者移动设备测试，不认证生成模型、多硬件延迟或同等质量。[ACM DOI](https://doi.org/10.1145/3711896.3737257) 的 Crossref online 08-03，不能替 07-08 arXiv。负面容量反例触发深化，Ch29 已覆盖 teacher/student 接口和任务评价。

### [LOOM-Scope: a comprehensive and efficient LOng-cOntext Model evaluation framework](https://arxiv.org/html/2507.04723v1)

exact v1 §§2.1–3.3、Fig5–7、T1、App C。该 harness 绑定数据、部署策略/串接增强和 scorer；BM25 分支在所选任务落后直接长文，选择性 Self-Route 可补。128k RULER/Llama-3.1-8B-instruct/A100 40GB 与 H20，native FA batch1/其他方法 batch8，15 条每子任务。同配置身份允许排查，数字不能全归 kernel 或外推多模态，机器布局未执行。

### [FlashInfer 0.2.8rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.8rc1)

[PR #1206](https://github.com/flashinfer-ai/flashinfer/pull/1206.diff) 把 BatchAttention 的短 KV 排程 bucket 对齐 persistent mainloop 的 CTA_TILE_KV=128 修正 mask 失配，[PR #1198](https://github.com/flashinfer-ai/flashinfer/pull/1198.diff) 给 Blackwell CUTLASS FMHA 的空 KV 特化跳过相应阶段并含 SM100A、FP16/BF16、variable-length 的受限测试。RC/PyPI 源码包同 BJT 07-09。W27 cubin 下载/cache、persistent kernel 和 module export 不是本候选增量；Ch49 已要求布局、边界输入与执行回归各自核；不宣称实际 GPU 复现。

### [ECom-Bench: Can LLM Agent Resolve Real-World E-commerce Customer Support Issues?](https://arxiv.org/html/2507.05639v1)

exact v1 §§3–5、T2–3/Fig3–6 与 Limitations。对 53 项仿真 Agent 任务独立比对数据库终态、必要查询与输出关键词；pass^k 采用 C(c,k)/C(n,k)，不同于至少一次。GPT-4o 在八次协议下 pass^1 43.87%、pass^8 7.55%，Qwen-Max 用户模拟、LangGraph 20轮/600s；情绪/耐心结果受模拟器和垂直人口限定。不同 planner 配置不是只换一个模块的因果消融，未获得首日可运行 artifact，不认证真实客户或线上 SLA。

### [DRAGOn: Dynamic RAG Benchmark On News](https://arxiv.org/html/2507.05713v1)

exact v1 §§3.1、4、5–6 和 H–J；发布 public corpus/questions、封存 private mapping/answers，参与者交 found IDs 和生成答，静态 sandbox 与滚动评测用不同 revision。v1 的 500 字符/100 overlap/top5、俄语新闻与 judge 校准只支持局部协议。对照 v2 核心/T2–3 与 v1 相同，另核作者 [01-04 baseline 修复](https://github.com/RussianNLP/DRAGON/commit/71e5f62) 与 [01-12 evaluator 修复](https://github.com/RussianNLP/DRAGON/commit/e9cb2e7) 和 v3 T2/3 重算，旧榜单不采用。跨期决策仍需冻结 scorer、固定锚集并列 rolling cohort；当前 Ch66 已分 retrieval/生成和人口版本。

### [CoreCodeBench: A Configurable Multi-Scenario Repository-Level Benchmark](https://arxiv.org/html/2507.05281v1)

exact v1 §§3.1–3.3、4.2–4.3、5.2–5.4、App G/H。对成熟测试库生成开发、修复和 test-driven 单/多函数题；分母扣除原未修改已通过的 retest 测试，若无剩余则量尺分母为零，已通过项的回归仍影响净变化。后出的 v2 改名 AC Rate，公式相同。作者信息增益过滤依赖同一模型性能，另在人审样本排查；多函数成绩低于单函数、模型排名随题型变化，不能外推真实仓库的长流程或测试不齐的存量项目。

### [Structured Captions Improve Prompt Adherence in Text-to-Image Models (Re-LAION-Caption 19M)](https://arxiv.org/html/2507.05300v1)

exact v1 §§2、4–6、Fig3、T1–2。四段内容在 shuffled 对照中仍相同，比不同语料比较更能指向顺序；CLIP context 扩展、LoRA 设置和精确 VQA evaluator 分账。T1 两个 author VQA 代理小幅同向，T2 SD2 rank16 的 LLaVA 读数相同，长训伴饱和，未提供通用视觉保真或模版越长越好证据。Ch27 已有采集、格式变换和选择器会改变训练分布的边界。

### [METR: Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)

07-10 作者首发，后发 [exact arXiv v1](https://arxiv.org/html/2507.09089v1) §§2.1–2.3、3.1–3.3、Table2/Fig1、4.1 和 D.1。同批 16 位经验维护者、246 项平均约两小时实际事项，工具许可分配非强制使用，主要 Cursor Pro／Claude 3.5/3.7 Sonnet。主量为开发者记录的 pull request review 前后实施时长，部分录像核合规及活动，不把事后主观提速20%或原始均值差当主要回归口径。估计为耗时增加19%，不推晚期工具或其他工程人口；作者 2026 follow-up 明示时点，数字不移植到 Books。

### [SYNTHETIC-2 Release: Four Million Collaboratively Generated Reasoning Traces](https://www.primeintellect.ai/blog/synthetic-2-release)

06-23 项目预告已讲 stage replay 和可复核采样，07-10 才发布实际 [数据](https://huggingface.co/datasets/PrimeIntellect/SYNTHETIC-2)。作者正文 TOPLOC 与 Splits 节的四百万生成轨迹、37 次其标为误报的罚没、作者报 median proof 比重做更低是本次运行记录，缺跨硬件等比与独立攻击漏检测量；SFT verified/unverified 及可程序评的 RL split 不混，验证阈值和目标策略难度均是版本上下文，不能由 proof 证明答案或训练收益。

### [Transformers 4.53.2](https://github.com/huggingface/transformers/releases/tag/v4.53.2)

[PR #39258](https://github.com/huggingface/transformers/pull/39258.diff) 将连续 batch 输出按 request state 提交，max length 分支不再额外追加非 EOS token，EOS 分支保留，避免把越界一步算作交付。[PR #39301](https://github.com/huggingface/transformers/pull/39301.diff) 是滑窗接口回退和弃用；#39271 的词表映射在 SmolLM3 同家族处理。属于版本纠错，保持 Ch46 已有迭代提交原则；未验证所有组合式生成和空预算配置。

### [TokenShapley: Token Level Context Attribution with Shapley Value](https://arxiv.org/html/2507.05261v1)

07-09 原 New 榜单解决 v1 日期；exact v1 §§4.1–4.4、5.4–5.8/T1–4、§6/8，比 v2 相关公式、实验，核心归因不变。Shapley 的效用来自 RBF 加权 KNN 能否解释一个已生成 token，不是原生成器的 counterfactual。比较 QuoteSum／Verifiability-Granular 的局部标注，KV Retrieval 中已有对手也能完美，NQ/CNN 使用不同评价。A100 80GB 上另需每 context token 建库、query 匹配及候选裁剪；不从稀疏 proxy 得出模型因果或可验证引用，Ch76 已把材料支持／实际消费／量尺人口分开。

### [Robust Multitask Robot Manipulation through Pretraining on Large Behavior Models](https://arxiv.org/html/2507.05331v1)

exact v1 §§3.1–3.3、4.1–4.2、Fig2/4–8、§5.1。盲化与同起点 bundle 固定执行条件，分别测 seen/unseen、nominal/shift、仿真/真机；SetBreakfastTable 的 15% 适配是单个真机任务，不能从 rollout 后验推跨训练 seed。TurnCupUpsideDown 的细分反退及仿真超时口径不同均保留，不宣称任务数增加必优或真实安全。官方 07-09 原 New 条目已恢复，作者现项目未给独立更早正文时间。Ch26 保有采集/预训与闭环执行证据分层。

### [SpaceVerse: A Satellite-Ground Synergistic Large Vision-Language Model System for Earth Observation](https://arxiv.org/html/2507.05731v1)

exact v1 §§3.2–3.4、4.1–4.4、Fig9–12；早期低置信可以在端侧 transformer 全算完之前下放，输入分区保局部高注意区域再传。Jetson Xavier 2B、地面 8×3090 7B，5% train set 校准、Starlink 轨迹配 Open vSwitch 仿真，固定 110.67 Mbps 条件。只用早分支更快却降分，完整前置判断增加端侧时延；影像数据与部分指标需另审，不能作真实在轨生产或跨场景 SLO。Ch56 控制面已有算力、状态传输和可执行时限。

### [CoRe: Benchmarking LLMs Code Reasoning Capabilities through Static Analysis Tasks](https://arxiv.org/html/2507.05269v1)

exact v1 §§3–5.3/T1–3/Fig3–4/§8，12,553 条人工核验实例、180 程序，分 data/control/information-flow。多模型相对擅长依赖 yes/no，trace 生成较弱；方向、路径深度、只提供函数上下文的对照说明长输入或解释要求会改变量尺。主体短代码、pairwise 和 target-centric 人口不同，不替真实仓库行为验收或正确性证明。

### [FuzzFeed: An Automatic Approach to Weakest Precondition Generation using LLMs and Fuzzing](https://arxiv.org/html/2507.05272v1)

exact v1 §§II–V／Fig5–9。对候选分别测界内执行是否违反目标、界外是否存在可执行反例，据反馈让模型修订。结果限可确定执行的 Java 数组与人工推导参照；有限运行未反驳不认证最弱性或任意初始态正确，仍需独立 checker 或证明。后出的 v2 改名，保留双类别测试与 Java 数组范围。仅采用良性软件验证分工。

### [ASSURE: Metamorphic Testing for AI-powered Browser Extensions](https://arxiv.org/html/2507.05307v1)

exact v1 §§3–6/T2–4/Fig4 仅防御。六款扩展和作者变换/判分协议分别识别一致性、可见内容范围和其他类型的故障。对照时间中的 execution、生成与判分分别计费，变换保持的语义、扩展版本和误判需在其他环境重验。Ch72 已有输入采纳和授权分责；不提供攻击方法或将局部侦测率外推真实风险。

### [Neural Velocity for hyperparameter tuning](https://arxiv.org/html/2507.05309v1)

exact v1 §§III-A/B、IV-A–E/Table II/Fig5–8。对固定输入探测神经元转移随 epoch 改变，以阈值/耐心决定调度，ResNet 和 Swin 仅限三类图像分类与辅集。探针 cutoff 会调整实跑 epoch，forward hooks、样本及权重调参均有成本；不同任务曲线安静不能推出目标最优。保已有 valid loss/任务验收，未给大模型可迁移阈值。IJCNN 06-30～07-05 为会期，[都灵大学作者存档](https://iris.unito.it/handle/2318/2106371) 的同版可用字段是 11-19，邻接书目信息不改 07-09 arXiv 公告归属。

### [OASBuilder: Generating OpenAPI Specifications from Online API Documentation with Large Language Models](https://arxiv.org/html/2507.05316v1)

exact v1 §§3–4/T1–2/App A。HTML 分段中取 operation 基础表述、处理参数与响应后交给校验器；50 页/189 operation 的 syntax 和人工标注 108 operation 的 semantic 指标分报。扩大集的有效 JSON100% 和有效 OAS89% 不互代，nested response recall 更低；raw HTML baseline 同时更换链路，无独立模型和前处理中因果归因。Ch78 已覆盖规范生成、审阅、版本与真实产品授权。

### [Going Beyond Heuristics by Imposing Policy Improvement as a Constraint](https://arxiv.org/html/2507.05328v1)

exact v1 §§2–3/4.2–4.3/T1/Fig2–3、§6。目标、参考和有限经验约束三者分开；作者比较启发式与任务回报参考，以及联合采样和切换轨迹。12 个人工启发式条件的 IQM/改善概率与不确定性是有限模拟；仍无一般单步单调、收敛到最优或 LLM RL 奖励安全的证明，Ch31 已有 hard gate 与聚合的分工。

### [Enhancing LLM Watermark Resilience Against Both Scrubbing and Spoofing Attacks](https://arxiv.org/html/2507.06274v1)

exact v1 §§3–5/T1–3/Fig5–6。只采防御性高层机制和固定 FPR 下的检测条件；增加冗余支持让一次改写不必同时失去全部标记证据，未获得真实跨模型服务 provenance 保证。C4/WikiText/LFQA、Llama2/Mistral/OPT 与限定扰动；部分大窗口变体分项反退。12 月 v2 Appendix G 还单列密钥保管和有限攻击设定；AUROC 与文本质量代理不能替发布权或实际来源证明。Ch72 现有分布校准和多阶段判断。

### [The bitter lesson of misuse detection](https://arxiv.org/html/2507.06282v1)

exact v1 §§3–5/T1–2/Fig2–4，防御范围。按三档损害、普通/扰动及误拒分别看分类。某些基础模型能识别不当文本仍会回答，独立拦截与模型自评不能同门；部分专业监测器可能抓表面信号，前沿模型也随受测输入分布退化。只含单轮文本、人工核了部分标签、有限产品快照，不能外推多轮、工具副作用或任意阈值保证。

### [Towards Solving More Challenging IMO Problems via Decoupled Reasoning and Proving](https://arxiv.org/html/2507.06804v1)

exact v1 §§3–4.3/T1 及失败分析。分离 reasoner 和 prover 后，先证子引理，再检查其确实绑定至最终证明；近范围内局部声明与单纯外置库的消费不同。Kimina 训练分支的非正式基准退化，不能归因所有端到端训练；作者公开竞赛题及尝试预算不等完全证明搜索或一般数学外推。保留局部 checker 与全题验收的共存。

## 5. 缺口与下一步

以下是本窗终态保留项，已与采用范围隔离，不支持正面证据、Books 或无遗漏断言。仅在取得对应原件或授权时定点重开。

- **Gemini 2.5 技术稿。** arXiv exact v1 已于 07-10 New 公告。当前的 [06-17 模型发布](https://blog.google/products-and-platforms/products/gemini/gemini-2-5-model-family-expands/) 外链指向后来替换的 GCS 对象；当时技术稿或公开版本不可见。[目标历史切片](./_sources/PAPER_DELTA.md#日级日期及判断复用)的六月官方公告存档为空或返回 2026-01 快照。需要带 06-17 至 07-10 实际公开时间的官方 PDF、原快照或等价不可变厂商版本，确定是否为首报或有具体差额后，重开此家族。
- **Teach Old SAEs。** [OpenReview d4XXFVAlV7](https://openreview.net/forum?id=d4XXFVAlV7) 是旧稿具名早事件。页面挑战、API2/PDF 403、变更页仅壳，使首个公开修订和 07-08 正文都未证。可接受当期官方公开 note、日期字段和匹配该 revision 的 PDF/导出，或作者公开带时间的同稿。[07-18 arXiv v1](https://arxiv.org/html/2507.12990v1)另按归属，不能代签早稿。
- **Daily 具名早正文与期次。** 沿 [07-09 Daily §5](../../07/09/README.md#5-缺口与下一步) 的 03114 ISPASS、04456 IEEE、04976 ICLR，及 [07-12 Daily §5](../../07/12/README.md#5-缺口与下一步) 的 07117 poster、07137 CVPR、07151 OpenReview。arXiv 原榜补复不能替早稿公开条件；各自已记旧稿身份、所缺日期/正文和接受原件，取得材料才重开对应证据。Google 指定 OpenReview 实体维持用户原停止。
- **历史目录。** 已验 Daily 受阻入口与实际日期见 [矩阵](./_sources/DAILY_REUSE.md#按原-daily-的来源结果) 和各日 §2／§5。OpenAI、Anthropic、Google、Meta、DeepSeek、Z.ai、Seed、百度、MiMo、MiniMax 仅在各自指定的未恢复片与具名原件重开；混元继续沿 [已登记全源 Stop](../../../2026/weekly/2026-W01/README.md#5-缺口与下一步)，需要用户明确恢复。周级 Ai2 论文目录、Physical Intelligence、Reflection、Thinking Machines、EverMind 需要实际覆盖 07-06～12 的官方历史列表或具日技术正文；已取得的可读片仍有效。arXiv 原日的延期/修订切片不由日期补证视作完成。
- **设计或安全主张的原边界。** 保留 Daily 的 DP-Fusion 争议、Agent KB 选择/投票冲突和 [07-11 的三项中心争议](../../07/11/README.md#5-缺口与下一步)，以及 DRAGOn 的旧榜单被后续修订限制；只在新证明、完整评价配置或独立对照到达时各自重开。已有的受限机制按其证据处置。

窗外接续不阻塞本窗。W29 用 [具名原榜与日期表](./_sources/PAPER_DELTA.md) 先去重：Krul、Compactor、TruthTorchLM 等 07-14，Ref-Long、CompassJudger-2 等 07-15，RedOne 全公告界 07-15～16，SAE arXiv 07-18；逐项按归属复核，不按提交或旧稿日期迁入 W28。Kimi K2 的 07-29 New 已由相应 [07-30 Daily](../../07/30/README.md#2-来源覆盖)核到；早发作者稿属 07-22。GoalfyMax 有明确官方撤回，排除，无普通恢复任务。

## 6. 复核

复核者：`/root`，独立于周报作者 `/root/week_acceptance`。
结论：通过

核对七份 Daily 的实际时窗、07-10 已授权补日与原日独立验收，逐项复核 28 个新增家族的精确工件、日期、入选证据和 Books。核查实际 New 及有限历史查询范围，并分层抽查原始日期、机构发布、代表排除、相邻周交接、已撤回的 GoalfyMax、DRAGOn 纠错及各项防御材料的证据限制。普通尾部未作无差别全文重读。

确认 FlashInfer mask/空输入、SGLang post2 的 Mooncake 回退、vLLM RC→GA 的混合页布局和禁用 APC 的测试条件、TensorRT slot 与传输分责。独立核 METR 同批随机工单和 SmolLM3 长文适配与 RULER 恢复边界；DRAGOn 旧榜单单独排除。07-09/10 New 的日期补证不代替个别早稿资格。Ch41 写后查实际段及 v0.17.2 的精确 autocast 路径，增加 FP32 参数/默认通信条件及旧 dtype 模式互斥后通过，保留 W24 BF16 段与原索引对象 cfee7282b920564427369fdc0cb07e83dae829b2。

V3 报告、Markdown 内链及锚点、工作树和原暂存差异的空白检查通过。
