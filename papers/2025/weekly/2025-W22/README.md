# Weekly Research — 2025-W22

**规范：** V3
**窗口：** 2025-05-25 ～ 2025-05-31
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T11:32:53+08:00

## 1. 结论

本周复用七份已验收 Daily 的 205 个具名家族。207 行中的 FireQ 初版／纠错与 DeepSeek-R1-0528 服务／模型卡分属不同事件，各归同一家族。Git 旧稿仍有可核的漏项。以 arXiv、代码结构和公开发布原件复算后，旧稿把提交日期当公开日期、多版论文当不同训练对象，以及把 KServe 系列介绍当首版发布的问题已隔离。

三条机制最能串起本周。没有外部 verifier 的训练仍可能消费参考答案或按正确率挑样，跟真正不需要标签不同。使用路径路由、稀疏门和视觉内容裁剪时，减少选择的候选也会改变能提交什么。引擎、框架和工具 API 的新版本要先绑定恢复状态、执行权限和后端输入布局，再评价性能。

本周另审 69 个家族，57 个完成标准审阅、12 个完成深入审阅。首次公开与重要修订保留各自原件。现有章节覆盖所用分责，作者未作新书稿修改。独立全周验收已通过。

## 2. 来源覆盖

复用事实与差额分别见 [七份 Daily](./_sources/DAILY_REUSE.md)、[机构来源](./_sources/WEEKLY_ORG.md)、[工程来源](./_sources/WEEKLY_PROJECTS.md)及[源身份与精确版本](./_sources/PAPER_DELTA.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 以每日报告 RSS 北京时间与实际 Research 归档，含 05-25～05-31 各主题。 [日期矩阵](./_sources/DAILY_REUSE.md#每日来源状态) | 已检查 | 仅限所列各日实际入口与停点。 |
| SRC-ANTHROPIC | 沿 Research／News 日期字段和 05-29、05-30 回存，具名 Claude 4 已在前一窗。 [日期矩阵](./_sources/DAILY_REUSE.md#每日来源状态) | 受阻 | 原 Daily 缺段 05-28、05-30、05-31；按其 §2/§5 重开。 |
| SRC-GOOGLE-AI | 沿旧官网五月月页、DeepMind 和 Publications 日期切片；指定 OpenReview 单件继续隔离。 [日期矩阵](./_sources/DAILY_REUSE.md#每日来源状态) | 受阻 | 原 Daily 缺段 05-27、05-28、05-30、05-31；按其 §2/§5 重开。 |
| SRC-META-AI | 沿 Research／Blog 和 FAIR 各日目录，公开日期以精确项目为准。 [日期矩阵](./_sources/DAILY_REUSE.md#每日来源状态) | 受阻 | 原 Daily 缺段 05-28、05-30、05-31；按其 §2/§5 重开。 |
| SRC-QWEN | 博客 04-29 Qwen3→06-05 Qwen3 Embedding 跨周，结合已验收日级具名仓库。 [日期矩阵](./_sources/DAILY_REUSE.md#每日来源状态) | 受阻 | 原 Daily 缺段 05-28；按其 §2/§5 重开。 |
| SRC-DEEPSEEK | 服务 05-28，固定权重模型卡 05-29，合并为 R1-0528 家族。 [日期矩阵](./_sources/DAILY_REUSE.md#每日来源状态) | 已检查 | 仅限所列各日实际入口与停点。 |
| SRC-MOONSHOT | Kimi 官方 Blog 跨 05-06→07-11；Audio 具名公告沿日报，旧 changelog 仍有限。 [日期矩阵](./_sources/DAILY_REUSE.md#每日来源状态) | 已检查 | 仅限所列各日实际入口与停点。 |
| SRC-TENCENT-HUNYUAN | 既有全源 Stop；所有日期无打开、搜索或替代。 [日期矩阵](./_sources/DAILY_REUSE.md#每日来源状态) | 受阻 | 仅用户明确解除停查可恢复。 |
| SRC-ZAI | 复用各日 Research 页面、API 目录与实际原件。 [日期矩阵](./_sources/DAILY_REUSE.md#每日来源状态) | 受阻 | 原 Daily 缺段 05-26、05-28、05-29、05-30、05-31；按其 §2/§5 重开。 |
| SRC-BYTEDANCE-SEED | 原日报按目录及官方工件，BAGEL 编码压缩差额沿固定 artifact。 [日期矩阵](./_sources/DAILY_REUSE.md#每日来源状态) | 受阻 | 原 Daily 缺段 05-27、05-30；按其 §2/§5 重开。 |
| SRC-BAIDU-ERNIE | 日级 Research／Blog 主题切片及原件，06-30 公开号段另归之后。 [日期矩阵](./_sources/DAILY_REUSE.md#每日来源状态) | 受阻 | 原 Daily 缺段 05-28、05-30、05-31；按其 §2/§5 重开。 |
| SRC-XIAOMI-MIMO | 沿 05-30 MiMo-VL 精确 PDF 与 7B-RL 具名 checkpoint 两家族。 [日期矩阵](./_sources/DAILY_REUSE.md#每日来源状态) | 受阻 | 原 Daily 缺段 05-28、05-31；按其 §2/§5 重开。 |
| SRC-MINIMAX | 复用双语技术页与 05-31 V-Triune 真实工件和作者版修订。 [日期矩阵](./_sources/DAILY_REUSE.md#每日来源状态) | 受阻 | 原 Daily 缺段 05-26、05-28、05-29、05-30；按其 §2/§5 重开。 |
| SRC-ARXIV | 复用七日报、补旧稿精确原件和 05-28／29／30 原始公告与 Replacement。 [日期矩阵](./_sources/DAILY_REUSE.md#每日来源状态) | 受阻 | 原 Daily 缺段 05-27、05-31；按其 §2/§5 重开。 论文窄缺口及后窗归属见本报告 §5。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 06-04 Mistral Code → 05-28 Codestral Embed → 05-27 Agents API → 05-21 Devstral；逐一核目标原公告和 [API 发布说明](https://docs.mistral.ai/resources/release-notes/2025-05-27-new-agents-api-release)。 | 已检查 | 产品声明支持接口及提供方责任。 |
| SRC-AI2 | [Latest `?o=72`](https://allenai.org/research?o=72) 跨 06-03 CBS→04-28 Atlantes，独立本轮返回 HTTP 200。[Papers](https://allenai.org/papers) 精选、按年份而非日期；[五月通讯](https://allenai.org/newsletters/2025-05-newsletter) 具名六项由 [前周原证](../2025-W19/_sources/ORG_INDEPENDENT_REVIEW.md) 对齐为 05-01 或更早，非目标周首发。CBS 另核精确版本及 06 月归属冲突。 | 受阻 | Papers 不具同期日切片，需要当期可枚举论文目录或具名归属原件。CBS 的 arXiv 时间见 [差额记录](./_sources/PAPER_DELTA.md)。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 四条到 05-29 Kontext，[Blog](https://bfl.ai/blog) 05-29→01-16 跨窗。读 [发布](https://bfl.ai/blog/flux-1-kontext) 和当页链接的精确 PDF。 | 已检查 | 独立论文 v1 与 dev 后续公开时间在窗外。 |
| SRC-PHYSICAL-INTELLIGENCE | [Blog](https://www.pi.website/blog) 一条 05-28 KI，邻接 06-09 Real-Time Action Chunking→04-22 π0.5。已通过正常公开页面读 [作者技术页](https://www.pi.website/research/knowledge_insulation) 与附 [PDF](https://www.pi.website/download/pi05_KI.pdf)；随后批量命令目录及 PDF 返回 429，停止该访问方式，沿前次正常可读页面。 | 已检查 | 不把局部实机示例当生产安全或一般性证据。 |
| SRC-WORLD-LABS | [Research & Insights](https://worldlabs.ai/blog) 跨窗研究卡 2025-09-16→2024-12-02，访谈分栏 2025-10-28→2024-09-20。沿 [前周已核实际目录](../2025-W19/_sources/ORG_INDEPENDENT_REVIEW.md) 同一覆盖段。 | 已检查 | 只限可见目录和主题。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 三条日期的相邻 2025-07-03→2024-09-04 跨窗，沿 [前周已核实际目录](../2025-W19/_sources/ORG_INDEPENDENT_REVIEW.md)。 | 已检查 | 未按新闻推定未公开研发。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 与 [News](https://reflection.ai/news) 当前最早可见 08-09 或 2026 年，历史段均不到。定向可恢复 2025 年机构来源，未找到同期具名所需原件。 | 受阻 | 需 2025-05-25～31 原官方日期目录或具名同期技术页。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 正式公开启动为 2026-03-10，按公开机构来源判断。 | 不适用 | 仅此机构范围。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 当前 8 项至 09-10；[News](https://thinkingmachines.ai/news/) 当前 16 项至 10-01。限官方域和具名 target-month 技术线搜索。 | 受阻 | 需同期原发布或官方历史分页到窗。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 原卡 06-23 SYNTHETIC-2 → 05-20 PCCL 相邻跨窗；检查实际返回段。 | 已检查 | W21 PCCL 与前周别源同名缩写不并族。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 06-09 EDINET-Bench→05-30 DGM 两语言卡→05-26 Sudoku 榜→05-19 两语言商业合作。DGM 原页和精确 arXiv 同族；Sudoku 05-26 原文与此前技术报告对读；[GitHub org](https://github.com/SakanaAI) 只核具名公开发布。 | 已检查 | 无 changelog 泛扫，不以更新时间重置日期。 |
| SRC-RECURSIVE | [Recent Stories](https://recursive.com/)／[Updates](https://recursive.com/updates) 最早机构原发布 2026-05，首批研究 2026-06。 | 不适用 | 仅此机构公开入口。 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 2025-12-01 机构公开说明晚于本窗，[Publications](https://www.mindlab.im/publications) 最早仍为 2026。 | 不适用 | 仅此机构公开入口。 |
| SRC-SAND-AI | [MagiAttention Releases 第 2 页](https://github.com/SandAI-org/MagiAttention/releases?page=2) 5 条，05-13 v1.0.1 → 05-28 v1.0.2 → 07-30 v1.0.3；[MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases) 空，定点核 [README](https://github.com/SandAI-org/MAGI-1) 05-26 distilled 4.5B 公告/05-30 ComfyUI 与公开模型库文件。 | 已检查 | 权重上传早于公告，应用接入是另一事件。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 已核到最早 09-30；[EverOS Releases](https://github.com/EverMind-AI/EverOS/releases) 三页至末项 2026-06-06。 | 受阻 | 当前返回范围均不到窗；只以同期日期目录或具名原件重开。 |
| SRC-METR | [Research](https://metr.org/research/) 重读 06-05→04-16、[Updates](https://metr.org/blog/) 跨 06-27→03-15、[Notes](https://metr.org/notes/) 末项为 08-22。 | 已检查 | Notes 只证明实际现有入口，不能向前推。 |
| SRC-PYTORCH | [第 2 页](https://github.com/pytorch/pytorch/releases?page=2) 10 项，04-24 v2.7.0→06-05 v2.7.1；[PyPI](https://pypi.org/pypi/torch/json) 文件边界也跨周。 | 已检查 | 当前可列公开 release。 |
| SRC-MEGATRON-LM | [第 4 页](https://github.com/NVIDIA/Megatron-LM/releases?page=4) 10 项，05-23 core_v0.12.1→06-28 core_v0.13.0rc0；[PyPI](https://pypi.org/pypi/megatron-core/json) 同界。 | 已检查 | Sand 的旧版 fork 接入另作宿主工件。 |
| SRC-DEEPSPEED | [第 3 页](https://github.com/deepspeedai/DeepSpeed/releases?page=3)／[第 4 页](https://github.com/deepspeedai/DeepSpeed/releases?page=4)各 10 项，05-23 v0.16.9→06-03 v0.17.0；[PyPI](https://pypi.org/pypi/deepspeed/json) 同界。 | 已检查 | 当前可列过去版本。 |
| SRC-VERL | [首页](https://github.com/verl-project/verl/releases) 10 项、[第 2 页](https://github.com/verl-project/verl/releases?page=2) 6 项至末，04-03 v0.3.0.post1→06-07 v0.4.0；[PyPI](https://pypi.org/pypi/verl/json) 0.4.0 06-09 上传。 | 已检查 | 不以发行包日代 GitHub release 日。 |
| SRC-VLLM | [第 5 页](https://github.com/vllm-project/vllm/releases?page=5) 10 项，05-15 v0.9.0→05-31 v0.9.0.1→06-10 v0.9.1rc1；[PyPI](https://pypi.org/pypi/vllm/json) 0.9.0 wheel 05-28、0.9.0.1 05-31。 | 已检查 | 一族两个本窗事件。0.9.0 的精确 tag/资产与分发为 05-28，0.9.0.1 修订为 05-31。 |
| SRC-SGLANG | [第 5 页](https://github.com/sgl-project/sglang/releases?page=5) 10 项，04-28 0.4.6→06-12 0.4.7；[PyPI](https://pypi.org/pypi/sglang/json) 05-24 0.4.6.post5→06-10 0.4.7 跨窗。 | 已检查 | 不将 05-24 的 post5 回拨。 |
| SRC-TRITON-LANGUAGE | [GitHub 首页](https://github.com/triton-lang/triton/releases) 8 项至 07-31 v3.4.0，次页 0；[PyPI](https://pypi.org/pypi/triton/json) 05-30 3.3.1 wheel 与 [tag 对照](https://github.com/triton-lang/triton/compare/v3.3.0...v3.3.1) 同版。 | 已检查 | 原 SM120 PR 窗前，此周为可安装工件。 |
| SRC-FLASHINFER | [第 36 页](https://github.com/flashinfer-ai/flashinfer/releases?page=36)／[第 37 页](https://github.com/flashinfer-ai/flashinfer/releases?page=37)各 10 项，04-04 0.2.5→06-07 0.2.6.post1；[PyPI](https://pypi.org/pypi/flashinfer-python/json) 06-07 0.2.6。 | 已检查 | 仅所核公开包/版本。 |
| SRC-NCCL | [GitHub 第 2 页](https://github.com/NVIDIA/nccl/releases?page=2) 9 项最早 10-07 v2.28.3-1；沿 [官方 2.26.5 发布说明](https://docs.nvidia.com/deeplearning/nccl/release-notes/rel_2-26-5.html) 与 [NVIDIA 包](https://pypi.org/pypi/nvidia-nccl-cu12/json) 05-03 2.26.5→06-04 2.27.3。 | 已检查 | 只授正式分发和原发布说明所涵盖区间。 |
| SRC-HF-TRANSFORMERS | [第 8 页](https://github.com/huggingface/transformers/releases?page=8)／[第 9 页](https://github.com/huggingface/transformers/releases?page=9)各 10 项，05-22 v4.52.3→05-30 v4.52.4→06-02 ColQwen2 preview；[PyPI](https://pypi.org/pypi/transformers/json) 同日稳定包。 | 已检查 | 仅下述实际兼容/正确性差额。 |
| SRC-KSERVE | [第 3 页](https://github.com/kserve/kserve/releases?page=3) 10 项，05-15 v0.15.1→05-27 v0.15.2；接[第 2 页](https://github.com/kserve/kserve/releases?page=2) 10 项中的 09-15 v0.16.0rc0。 | 已检查 | 05-27 项为 patch，不能用同日博客改 v0.15.0 归属。 |
| SRC-RAY | [第 4 页](https://github.com/ray-project/ray/releases?page=4) 10 项，05-08 2.46.0→06-13 2.47.0；[PyPI](https://pypi.org/pypi/ray/json) 2.47.0 首文件为 06-12。 | 已检查 | 两日期均窗外，工件与 release 分开。 |
| SRC-MCP | [首页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 9 项、第二页空，03-26→06-19 两个正式规范 release；Mistral Agent API 对 SDK 的提及触发定点核验。 | 已检查 | 本窗 SDK 集成不是规范发布、也不授实际工具权限。 |
| SRC-TENSORRT-LLM | [第 8 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=8) 10 项，05-20 v0.20.0rc3→06-04 v0.21.0rc0；[PyPI](https://pypi.org/pypi/tensorrt-llm/json) 同界。05-25 具名公开合并沿 Daily。 | 已检查 | 没把普通 PR 当版本或重扫。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) | [第 8 页](https://github.com/ai-dynamo/dynamo/releases?page=8) 4 项至 05-23 v0.2.1，[第 7 页](https://github.com/ai-dynamo/dynamo/releases?page=7) 10 项到 06-06 v0.3.0。 | 已检查 | 只核原旧稿的具名官方发布线索。 |
| SRC-JAX | 复用 05-25 的 [#28999 实际合并](https://github.com/jax-ml/jax/pull/28999) 与已验收 Daily scope。 | 已检查 | 未扩扫整个仓库。 |
| SRC-LLAMA-CPP | 复用 05-25、05-26 Daily 具名 pull request 与代码。 | 已检查 | 普通合并不冒充发布。 |
| SRC-MLSYS | 复用 05-26 Daily 对 [2025 会期](https://mlsys.org/Conferences/2025/Dates)和[卷期](https://proceedings.mlsys.org/)的检查。 | 未触发 | 未发现产生本周新增审阅的正式批次。 |
| SRC-OPENREVIEW | 只延续已生效的指定 Google 单件及同身份替代停查。 | 受阻 | 目标身份恢复先要求用户解除。 |
| 表外：[CVF](https://openaccess.thecvf.com/) | 检查 MotionPro 官方 CVPR 原件与作者仓的 arXiv 发布顺序，并定点检查 RenderFormer 的作者及正式发表。 | 已检查 | 仅具名身份与发表角色，未作会议全站扫描。 |

## 3. 候选与判断

以下为 69 个本周补审家族。七份 Daily 已处理的相同事件不再列行。重要修订在原家族记录其日期、版本与采用限制。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Enigmata](https://arxiv.org/html/2505.19914v1) | 2025-05-27 | 36 项任务均有规则 verifier，30 项有可调难度 generator，其余 6 项取固定池；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 · Contamination 为什么破坏评估因果](../../../../books/part-04-training-system/27-data.md#contamination-为什么破坏评估因果) |
| [Intuitor](https://arxiv.org/html/2505.19590v1) | 2025-05-27 | 自评分是 token 分布与均匀参照的 KL 方向所定义的 self-certainty，作为组相对 reward 训练；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 · Verifiable Reward 的优势与边界](../../../../books/part-04-training-system/33-grpo.md#verifiable-reward-的优势与边界) |
| [WINA](https://arxiv.org/html/2505.19427v1) | 2025-05-27 | 激活量乘消费方权重列范数给出一条 training-free 门控，理论针对作者的列正交等条件下的局部误差，常规网络中的学习权重未必满足这些条件；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 · 稀疏与条件计算：省掉工作前，先保留执行身份](../../../../books/part-05-inference-system/49-tensorrt-llm.md#稀疏与条件计算省掉工作前先保留执行身份) |
| [StructEval](https://arxiv.org/html/2505.20139v1) | 2025-05-27 | 把文本格式 parser、指定键约束和生成渲染后视觉判断分别计，再按任务组合；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 第一个不变量：评估声明必须绑定完整对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [Surrogate Signals](https://arxiv.org/html/2505.19439v1) | 2025-05-27 | 格式奖励早阶段与正确性 GRPO 接近，后段叠加长度代理；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 · Verifiable Reward 的优势与边界](../../../../books/part-04-training-system/33-grpo.md#verifiable-reward-的优势与边界) |
| [Influence-based Reasoning Attribution](https://arxiv.org/html/2505.19949v1) | 2025-05-27 | 对样本、序列及 token 计算影响分数，再据数学／代码任务难度重配 SFT 数据；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 · Contamination 为什么破坏评估因果](../../../../books/part-04-training-system/27-data.md#contamination-为什么破坏评估因果) |
| [REARANK](https://arxiv.org/html/2505.20046v1) | 2025-05-27 | 在既有检索 shortlist 上以重排结果训练 listwise policy，初始状态扩展负责训练人口；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 · 检索表示决定可表达的匹配，而不只是索引速度](../../../../books/part-07-agent/76-rag.md#检索表示决定可表达的匹配而不只是索引速度) |
| [Multi-Domain Preference Explainability](https://arxiv.org/html/2505.20088v1) | 2025-05-27 | 自动提取概念后以分层回归估计共享／域特定效应，训练和干预例分开；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [Ch31 · 奖励模型的识别边界与读出设计](../../../../books/part-04-training-system/31-rlhf.md#奖励模型的识别边界与读出设计) |
| [ARM](https://arxiv.org/html/2505.20258v1) | 2025-05-27 | 把 4 种推理格式变成条件策略，Ada-GRPO 管理格式塌缩，模型自选、指令指定、共识失败转长推理的代价不同；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56 · Reasoning Budget 必须进入调度与评估身份](../../../../books/part-05-inference-system/56-inference-scheduling.md#reasoning-budget-必须进入调度与评估身份) |
| [One-shot Entropy Minimization](https://arxiv.org/html/2505.20282v1) | 2025-05-27 | 一个无标签样本做有限步 token 级熵最小化，作者扫描多个模型、学习率和生成温度；本周另审替换版，仍为同一首发家族；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 · Verifiable Reward 的优势与边界](../../../../books/part-04-training-system/33-grpo.md#verifiable-reward-的优势与边界) |
| [Omni-R1](https://arxiv.org/html/2505.20256v1) | 2025-05-27 | 时间证据的覆盖、对齐和全局 mask IoU 作为不同奖励，推理与感知两系统在有限接口协作；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 · Verifiable Reward 的优势与边界](../../../../books/part-04-training-system/33-grpo.md#verifiable-reward-的优势与边界) |
| [Lifelong Safety Alignment](https://arxiv.org/html/2505.20259v1) | 2025-05-27 | 只读防御证据；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 · Policy-as-Data：可更新规则与模型判断必须分开版本化](../../../../books/part-06-ai-infrastructure/72-security.md#policy-as-data可更新规则与模型判断必须分开版本化) |
| [ImgEdit](https://arxiv.org/html/2505.20275v1) | 2025-05-27 | 图像编辑的指令遵循、编辑质量与细节保真可分验；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 第一个不变量：评估声明必须绑定完整对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [MotionPro](https://arxiv.org/html/2505.20287v1) | 2025-05-27 | 训练从估计运动场构造局部轨迹，改变特征时再分别读轨迹和空间 mask，避免用户稀疏控制扩散到意外区域；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 · 参考的来源、提取时刻与注入消费者要一起保留](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#参考的来源提取时刻与注入消费者要一起保留) |
| [VisTA](https://arxiv.org/html/2505.20289v1) | 2025-05-27 | 相同视觉题比较有无工具、随机工具及固定全部调用，局部收益涉及学会选工具和不在每题使用全套；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78 · Tool Necessity 与 Execution Admission 是两个 Gate](../../../../books/part-07-agent/78-tool-calling.md#tool-necessity-与-execution-admission-是两个-gate) |
| [OpenS2V-Nexus](https://arxiv.org/html/2505.20292v1) | 2025-05-27 | 主体到视频拆成 referent 身份、镜头／动作、生成质量与时序一致性，数据构造与 judge 共享上游模型可能引入偏差，自动相似度也不能认证多主体绑定；本周另审替换版，仍为同一首发家族；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 · 参考的来源、提取时刻与注入消费者要一起保留](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#参考的来源提取时刻与注入消费者要一起保留) |
| [Mistral Agents API](https://mistral.ai/news/agents-api/) | 2025-05-27 | 托管 conversation state、分支和 handoff 改变客户端与远端运行时责任；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84 · Agent Runtime State Machine](../../../../books/part-07-agent/84-agent-platform.md#agent-runtime-state-machine) |
| [KServe v0.15.2](https://github.com/kserve/kserve/releases/tag/v0.15.2) | 2025-05-27 | ModelCar 默认值和 Knative autoscaler 配置消费顺序改变实际版本行为；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-KSERVE` [Ch61 · Control Plane 与 Data Plane](../../../../books/part-06-ai-infrastructure/61-kserve.md#control-plane-与-data-plane) |
| [HoPE](https://arxiv.org/html/2505.20444v1) | 2025-05-28 | 多轴位置的频带分配和动态视频时间缩放分别解决对齐和外推；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-POSITION-ENCODING` [Ch13 · RoPE的频段与坐标也可以成为设计变量](../../../../books/part-02-model/13-position-encoding.md#rope的频段与坐标也可以成为设计变量) |
| [vLLM v0.9.0 / v0.9.0.1](https://github.com/vllm-project/vllm/releases/tag/v0.9.0) | 2025-05-28 | 可安装版改变 PyTorch/CUDA 与 V1 随机状态边界，05-31 独立修订恢复 DeepSeek 家族 FA2 MLA 布局合同；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-VLLM` [Ch50 · V1 案例中的稳定架构边界](../../../../books/part-05-inference-system/50-vllm.md#v1-案例中的稳定架构边界) |
| [MUSEG](https://arxiv.org/html/2505.20715v1) | 2025-05-28 | 先定位再消费视频段，分开奖励局部匹配及轨迹与最终时段的一致性；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 · 时间、空间与 provenance 必须进入状态](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#时间空间与-provenance-必须进入状态) |
| [One-Step Text Generation](https://arxiv.org/html/2505.21189v1) | 2025-05-28 | 为已知目标优化 proto-token，以固定模型一次前向重建目标序列；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 · 参考的来源、提取时刻与注入消费者要一起保留](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#参考的来源提取时刻与注入消费者要一起保留) |
| [rStar-Coder](https://arxiv.org/html/2505.21297v1) | 2025-05-28 | 题面收集、可执行测试生成与训练样本回验分别决定数据管线正确性，题目及模型输出可很长仍需验证覆盖；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 · Contamination 为什么破坏评估因果](../../../../books/part-04-training-system/27-data.md#contamination-为什么破坏评估因果) |
| [MME-Reasoning](https://arxiv.org/html/2505.21327v1) | 2025-05-28 | 任务分类和文字 caption 替换用于诊断感知、推理及输出抽取边界；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 第一个不变量：评估声明必须绑定完整对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [MME-VideoOCR](https://arxiv.org/html/2505.21333v1) | 2025-05-28 | 视频场景中的文字定位、识别和时间条件问答有不同错误面；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 第一个不变量：评估声明必须绑定完整对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [HoliTom](https://arxiv.org/html/2505.21334v1) | 2025-05-28 | 跨帧和帧内分级合并，LLM 内低重要性 token 并入最近保留 token；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 · 时间、空间与 provenance 必须进入状态](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#时间空间与-provenance-必须进入状态) |
| [Video-Holmes](https://arxiv.org/html/2505.21374v1) | 2025-05-28 | 原题围绕多条分布式时间线索构成，证据定位和最终答案分别看；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 第一个不变量：评估声明必须绑定完整对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [Active-O3](https://arxiv.org/html/2505.21457v1) | 2025-05-28 | 先选择 zoom/crop 动作，再消费新观察；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 · 时间、空间与 provenance 必须进入状态](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#时间空间与-provenance-必须进入状态) |
| [VeriFree](https://arxiv.org/html/2505.21493v1) | 2025-05-28 | 用目标答案的条件生成概率估计中间推理质量，在唯一 exact-match 参考下推导 Rao–Blackwell 降方差；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 · Verifiable Reward 的优势与边界](../../../../books/part-04-training-system/33-grpo.md#verifiable-reward-的优势与边界) |
| [UI-Genie](https://arxiv.org/html/2505.21496v1) | 2025-05-28 | 以轨迹 reward 选择 GUI 训练样本并迭代更换策略／评价器，AndroidLab 分子目标、合理性、冗余和成功；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 第一个不变量：评估声明必须绑定完整对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [Language Neurons](https://arxiv.org/html/2505.21505v1) | 2025-05-28 | 跨语言同题激活对齐后定位 language-specific 和共享单元，干预观察部分模型任务差额；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5 · 分布式表示与 Superposition](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#分布式表示与-superposition) |
| [Codestral Embed](https://mistral.ai/news/codestral-embed/) | 2025-05-28 | 嵌入前缀维度和输出精度成为检索索引的版本身份；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 · 检索表示决定可表达的匹配，而不只是索引速度](../../../../books/part-07-agent/76-rag.md#检索表示决定可表达的匹配而不只是索引速度) |
| [Physical Intelligence · Knowledge Insulating VLA](https://www.pi.website/research/knowledge_insulation) | 2025-05-28 | 动作专家可读主干状态并阻断对应反传，分开检查前向 mask 与离散动作监督；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26 · 从只学 Action 到同时保存语义并对齐语言与动作](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#从只学-action-到同时保存语义并对齐语言与动作) |
| [MagiAttention v1.0.2](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.0.2) | 2025-05-28 | packed 注意范围、序列分发与损失分母随宿主训练运行时接入；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-MEGATRON` [Ch40 · Sequence 与 Context Parallel 的组合边界](../../../../books/part-04-training-system/40-megatron.md#sequence-与-context-parallel-的组合边界) |
| [R2R](https://arxiv.org/html/2505.21600v1) | 2025-05-29 | 用大模型路径产生 divergence 标签，再让路由器决定用小模型生成或让大模型接手局部 token；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48 · 接受规则为什么不能只是“两个模型输出相同”](../../../../books/part-05-inference-system/48-speculative-decoding.md#接受规则为什么不能只是两个模型输出相同) |
| [AIDSAFE](https://arxiv.org/html/2505.21784v1) | 2025-05-29 | 限防御数据评估；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 · Policy-as-Data：可更新规则与模型判断必须分开版本化](../../../../books/part-06-ai-infrastructure/72-security.md#policy-as-data可更新规则与模型判断必须分开版本化) |
| [RenderFormer](https://arxiv.org/html/2505.21925v1) | 2025-05-29 | 一次编码三角形材质及全局 transport，再按相机 ray bundle 查询像素；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 · 参考的来源、提取时刻与注入消费者要一起保留](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#参考的来源提取时刻与注入消费者要一起保留) |
| [VRAG-RL](https://arxiv.org/html/2505.22019v1) | 2025-05-29 | 原页面图、搜索结果、上轮 ROI 和定位新 crop 的用途不同，policy 的视觉动作需要外部 grounding 和检索器消费；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 · 检索表示决定可表达的匹配，而不只是索引速度](../../../../books/part-07-agent/76-rag.md#检索表示决定可表达的匹配而不只是索引速度) |
| [Sentence-by-Sentence Prediction](https://arxiv.org/html/2505.22202v1) | 2025-05-29 | 步长从语言 token 变为句向量，离散化分支先解码再重编码，连续分支直接消费 embedding，误差在两路径传播不同；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 · 参考的来源、提取时刻与注入消费者要一起保留](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#参考的来源提取时刻与注入消费者要一起保留) |
| [JQL multilingual filtering](https://arxiv.org/html/2505.22232v1) | 2025-05-29 | 将人评质量量尺对齐再蒸馏轻量标注，三路阈值一致才入训练；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 · Contamination 为什么破坏评估因果](../../../../books/part-04-training-system/27-data.md#contamination-为什么破坏评估因果) |
| [KronSAE](https://arxiv.org/html/2505.22255v1) | 2025-05-29 | 用 Kronecker 因子组织字典参数，配 mAND 把潜特征组合成稀疏激活，节省每个潜特征独立向量的费用，也约束可表达结构；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5 · 分布式表示与 Superposition](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#分布式表示与-superposition) |
| [Skywork OR1](https://arxiv.org/html/2505.22312v1) | 2025-05-29 | 作者拆 rollout 多样性、policy 熵、SGD 重用与算力分配对照；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 · Verifiable Reward 的优势与边界](../../../../books/part-04-training-system/33-grpo.md#verifiable-reward-的优势与边界) |
| [Multimodal RL Cold Start](https://arxiv.org/html/2505.22334v1) | 2025-05-29 | 视觉数学冷启对照将是否含合适的监督示例、示例内容和后续 outcome RL 分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 · Verifiable Reward 的优势与边界](../../../../books/part-04-training-system/33-grpo.md#verifiable-reward-的优势与边界) |
| [Text2Grad](https://arxiv.org/html/2505.22338v1) | 2025-05-29 | 将文本反馈与 token/span 对齐，再训练分项 reward model 和策略，而非把批评文本直接当梯度；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [Ch31 · 奖励模型的识别边界与读出设计](../../../../books/part-04-training-system/31-rlhf.md#奖励模型的识别边界与读出设计) |
| [GeoDrive](https://arxiv.org/html/2505.22421v1) | 2025-05-29 | 首帧 3D 场景重投影供相机条件，动态对象另编辑再由生成模型补写；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 · Evaluation：从画面质量到干预结果](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#evaluation从画面质量到干预结果) |
| [MM-UPT](https://arxiv.org/html/2505.22453v1) | 2025-05-29 | 以同题多输出的多数答案造伪标签并对其组相对优化，区分已有人类出题和模型自造问题两种数据路径；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 · Verifiable Reward 的优势与边界](../../../../books/part-04-training-system/33-grpo.md#verifiable-reward-的优势与边界) |
| [Next-Event Prediction](https://arxiv.org/html/2505.22457v1) | 2025-05-29 | 将单个未来事件和多跳未来证据变成视频 SFT/RL 的独立任务，再固定前缀验证时间推断；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 · Evaluation：从画面质量到干预结果](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#evaluation从画面质量到干预结果) |
| [WebDancer](https://arxiv.org/html/2505.22648v1) | 2025-05-29 | 采用冷启动与 RL 是否持续受益的具体对照，短/长推理轨迹、保留过滤与模型初始化要一起看，长推理分支在本文并非必然从 RL 提升；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 · 检索表示决定可表达的匹配，而不只是索引速度](../../../../books/part-07-agent/76-rag.md#检索表示决定可表达的匹配而不只是索引速度) |
| [Sherlock](https://arxiv.org/html/2505.22651v1) | 2025-05-29 | 先区分中途改口和整轮修正，再比较冷启、轨迹偏好与新增在线样本；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 第一个不变量：评估声明必须绑定完整对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [The Climb](https://arxiv.org/html/2505.22653v1) | 2025-05-29 | 论文研究的是噪声下的 reward，按问题随机翻转 verifier 的受控切片，40% 噪声时 MATH-500 的同作者峰值低于干净对照；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 · Verifiable Reward 的优势与边界](../../../../books/part-04-training-system/33-grpo.md#verifiable-reward-的优势与边界) |
| [FLUX.1 Kontext](https://bfl.ai/blog/flux-1-kontext) | 2025-05-29 | 将可选参考 latent 在独立角色坐标接入联合生成和编辑；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 · 参考的来源、提取时刻与注入消费者要一起保留](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#参考的来源提取时刻与注入消费者要一起保留) |
| [FAMA](https://arxiv.org/html/2505.22759v1) | 2025-05-30 | 英语／意大利语的开放谱系与伪标注使跨语言少数数据及灾难性遗忘的比较可复查；2 + 1 + 2 = 5 | 标准完成 | 仅报告：公开复现实例，保作者原有证据条件。 |
| [StressTest](https://arxiv.org/html/2505.22765v1) | 2025-05-30 | 句子词面相同但重音可改变含义；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 · 时间、空间与 provenance 必须进入状态](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#时间空间与-provenance-必须进入状态) |
| [VidText](https://arxiv.org/html/2505.22810v1) | 2025-05-30 | 构造视频内文字检索、跨帧对齐与问题切片，用采样和视觉分辨率消融区分证据到达与读懂；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 第一个不变量：评估声明必须绑定完整对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [cadrille](https://arxiv.org/html/2505.22914v1) | 2025-05-30 | 点云、图像和文字映到可执行 CAD 序列；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 · 参考的来源、提取时刻与注入消费者要一起保留](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#参考的来源提取时刻与注入消费者要一起保留) |
| [Afterburner](https://arxiv.org/html/2505.23387v1) | 2025-05-30 | 同一条件下先检查程序功能，再测反复执行的成本，用仿真和层次化对比讨论优化过程；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 第一个不变量：评估声明必须绑定完整对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [SWE-bench Live](https://arxiv.org/html/2505.23419v1) | 2025-05-30 | 为普通修复冻结 issue/PR 时间、代码树、容器和回归结果；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 第一个不变量：评估声明必须绑定完整对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [Table-R1](https://arxiv.org/html/2505.23621v1) | 2025-05-30 | 表格输出的答案格式与规则正确性可以分别作为 RLVR 入口，结果按短答案、事实验证和自由生成切片；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 · Verifiable Reward 的优势与边界](../../../../books/part-04-training-system/33-grpo.md#verifiable-reward-的优势与边界) |
| [Reasoning Models and Hallucination](https://arxiv.org/html/2505.23646v1) | 2025-05-30 | 按 SFT＋RL、RL-only、SFT-only 组对比各自前身的固定事实题，部分论文组出现正确率反退；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 第一个不变量：评估声明必须绑定完整对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [VideoREPA](https://arxiv.org/html/2505.23656v1) | 2025-05-30 | 蒸馏理解模型的视频 token 间关系，而非逐 token 直接拟合表征，分别处理空间和时间关系，避免不合条件的特征硬对齐；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 · 参考的来源、提取时刻与注入消费者要一起保留](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#参考的来源提取时刻与注入消费者要一起保留) |
| [D-AR](https://arxiv.org/html/2505.23660v1) | 2025-05-30 | 图像 tokenizer 产生 coarse-to-fine 离散 token，各前缀可解码为对应去噪阶段；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 · 参考的来源、提取时刻与注入消费者要一起保留](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#参考的来源提取时刻与注入消费者要一起保留) |
| [VF-Eval](https://arxiv.org/html/2505.23693v1) | 2025-05-30 | 具名失效任务区分生成视频的事实符合与 judge 构造，重写 prompt 的人和模型反馈另验；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 第一个不变量：评估声明必须绑定完整对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [TrustVLM](https://arxiv.org/html/2505.23745v1) | 2025-05-30 | 将视觉原型与文本原型共同用于 zero-shot 分类和错误检测，按风险—覆盖率和 AUROC 等单评价；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 第一个不变量：评估声明必须绑定完整对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [Spatial-MLLM](https://arxiv.org/html/2505.23747v1) | 2025-05-30 | 为同一视频接空间特征分支及基于空间覆盖选择帧，再与一般的视频表示并列；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 · 时间、空间与 provenance 必须进入状态](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#时间空间与-provenance-必须进入状态) |
| [LoRAShop](https://arxiv.org/html/2505.23758v1) | 2025-05-30 | 在预训 LoRA 载荷外提取主体 prior，并在生成中按空间位置混合 residual；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30 · 组合需要共同读出与完整增量坐标](../../../../books/part-04-training-system/30-lora.md#组合需要共同读出与完整增量坐标) |
| [ZeroGUI](https://arxiv.org/html/2505.23762v1) | 2025-05-30 | 生成任务和自动 reward 估计后做两阶段在线训练，OSWorld 结果与 k2/k3-KL 消融必须绑定同环境、图像观测和任务来源；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 第一个不变量：评估声明必须绑定完整对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [Darwin Gödel Machine](https://arxiv.org/html/2505.22954v1) | 2025-05-30 | 有限编程对照将试验候选谱系与外部证据放行分开；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84 · Agent Runtime State Machine](../../../../books/part-07-agent/84-agent-platform.md#agent-runtime-state-machine) |
| [Triton 3.3.1](https://pypi.org/project/triton/3.3.1/) | 2025-05-30 | wheel 实现 SM120 的 MMA 版本选择和编译合法范围修复；2 + 2 + 1 = 5 | 深入完成 | 仅报告：固定版本和兼容条件，保回归角色。 |
| [Transformers v4.52.4](https://github.com/huggingface/transformers/releases/tag/v4.52.4) | 2025-05-30 | 回归分别恢复 VLM 原权重映射、批内视频次序及 OPT attention scaling；2 + 2 + 2 = 6 | 深入完成 | 仅报告：固定版本和兼容条件，保回归角色。 |

## 4. 证据与知识整合

本周复用原 Daily 的已写书稿，例如 Ch25 受限空间状态与 Ch31 逐题偏好聚合边界、Ch48 的 MoE 工作集和低比特草稿约束、Ch28 的 FOG 数值可行性、Ch66 的随机评估以及 Ch24 的扩散块约束。写入位置与日级验收见 [Daily 复用](./_sources/DAILY_REUSE.md)。

### [Enigmata](https://arxiv.org/html/2505.19914v1)

§§3.2, 4.2–4.3, 5.2–5.4。36 项任务均有规则 verifier，30 项有可调难度 generator，其余 6 项取固定池。多任务采样把题型和难度配额显式化，VC-PPO 不把生成有效直接当解答正确。Qwen2.5-32B 与 Seed1.5-Thinking 的域外分数限原训练混合，种子、同源题与规格覆盖仍需隔离。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-27-优化与结构评估)。

### [Intuitor](https://arxiv.org/html/2505.19590v1)

§§3.2–3.3, 4, 5.3–5.5。自评分是 token 分布与均匀参照的 KL 方向所定义的 self-certainty，作为组相对 reward 训练；它不是熵同义语。固定旧模型的评分在缩小 batch 对照中早期失效，在线版本也只在具名底座和训练任务内被比较。Test-time 外部指标与是否正确证明仍独立。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-27-优化与结构评估)。

### [WINA](https://arxiv.org/html/2505.19427v1)

§§3.2–3.4, 4.1–4.2。激活量乘消费方权重列范数给出一条 training-free 门控，理论针对作者的列正交等条件下的局部误差，常规网络中的学习权重未必满足这些条件。Qwen2.5-7B 控制同实达稀疏率与 TEAL/TEAL-transform 对照；逐层阈值用 Alpaca 校准，样本分布漂移时需重验实际稀疏度、质量及执行速度。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-27-优化与结构评估)。

### [StructEval](https://arxiv.org/html/2505.20139v1)

§§2–4。把文本格式 parser、指定键约束和生成渲染后视觉判断分别计，再按任务组合。生成和转换是不同信息条件。原 v1 摘要列 18 格式，正文一处称 21，本文不采用格式数量作覆盖证明。可解析输出、渲染和视觉符合没有共同可信阈值。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-27-优化与结构评估)。

### [Surrogate Signals](https://arxiv.org/html/2505.19439v1)

§§3–5, §7。格式奖励早阶段与正确性 GRPO 接近，后段叠加长度代理。控制使用 Qwen2.5-Math-7B、MATH 采样 0.6、评测 vLLM greedy batch 128、总生成 3k；效果可能依赖既有基模能力和有界预算。格式/长度与数学正确分开，不能用训练 reward 签发答案。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-27-优化与结构评估)。

### [Influence-based Reasoning Attribution](https://arxiv.org/html/2505.19949v1)

§§3–4 与 Limitations。对样本、序列及 token 计算影响分数，再据数学／代码任务难度重配 SFT 数据。Hessian 计算只取 MLP 并冻结 attention 的近似，配在 Qwen2.5-7B 与 AIME24/LiveCodeBench 的有限验证，是数据选择的对照，不能从 token 正负归因普遍推理能力。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-27-优化与结构评估)。

### [REARANK](https://arxiv.org/html/2505.20046v1)

§§3.1–3.4, 4.1–4.4。在既有检索 shortlist 上以重排结果训练 listwise policy，初始状态扩展负责训练人口。收益受前置召回、候选顺序和打分器约束；179 个注释样例之外有扩增和模型参与，实验没有证明模型文字解释就是排名因由。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-27-优化与结构评估)。

### [Multi-Domain Preference Explainability](https://arxiv.org/html/2505.20088v1)

§§3–5, §7。自动提取概念后以分层回归估计共享／域特定效应，训练和干预例分开。跨域共享取决于概念抽取者、不可比域的零填表示和选定 8 个域／12 类比较者，能预测 judge 偏好不能导出人类真偏好和概念因果。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-27-优化与结构评估)。

### [ARM](https://arxiv.org/html/2505.20258v1)

§§3.1–3.2, 4.3–4.4, 5.2–5.4。把 4 种推理格式变成条件策略，Ada-GRPO 管理格式塌缩，模型自选、指令指定、共识失败转长推理的代价不同。AQuA-Rat 的 SFT、提示、程序执行模拟和 RL 并同改；离线 token 预算不提供在线延迟、并发公平。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-27-优化与结构评估)。

### [One-shot Entropy Minimization](https://arxiv.org/html/2505.20282v1)

§§2–3.10, §4。一个无标签样本做有限步 token 级熵最小化，作者扫描多个模型、学习率和生成温度。输出更集中、质量真正变化及分布外任务分开。样本选择、基模既有能力和后处理共同影响结论，不能把大规模试验次数写成每个模型都获益。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-27-优化与结构评估)。 本周替换证据见[具名版本差额与外部限制](./_sources/PAPER_DELTA.md#具名版本差额与外部限制)。

### [Omni-R1](https://arxiv.org/html/2505.20256v1)

§§3.1–3.3, 4.1–4.3。时间证据的覆盖、对齐和全局 mask IoU 作为不同奖励，推理与感知两系统在有限接口协作。在同一训练轮次和帧数固定的 ReVOS/MeVIS 对照外，Ref-AVSBench 报告 seen/unseen 区别；该性能不能证明任意组合泛化或在线延迟。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-27-多模态生成与防御性评估)。

### [Lifelong Safety Alignment](https://arxiv.org/html/2505.20259v1)

§§2, 3.2–3.4。只读防御证据。反复训练后的失效评估需冻结测试目标、模型和判分器并保留有用性。作者把同目标的多个尝试合成目标级失败，这和单请求失败率不可相互替代；报告的有限测试不赋通用部署防护。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-27-多模态生成与防御性评估)。

### [ImgEdit](https://arxiv.org/html/2505.20275v1)

§§3–5。图像编辑的指令遵循、编辑质量与细节保真可分验。作者把后两项封顶在遵循分数上，故总分的变化不能独立归因保真；应保留各分项和审查器身份。§5.3 文本重描述生成可得到近似图像，但该诊断不能代替原对象编辑。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-27-多模态生成与防御性评估)。

### [MotionPro](https://arxiv.org/html/2505.20287v1)

§§3.2–3.4, 4.1–4.4, 6.2–6.7。训练从估计运动场构造局部轨迹，改变特征时再分别读轨迹和空间 mask，避免用户稀疏控制扩散到意外区域。MC-Bench 的局部／对象控制、mask 消融和运行对照是同任务证据；依赖初始轨迹质量与未见动作，运动响应不能当三维物理一致。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-27-多模态生成与防御性评估)。

### [VisTA](https://arxiv.org/html/2505.20289v1)

§§3.2–3.4, 4.2–4.6。相同视觉题比较有无工具、随机工具及固定全部调用，局部收益涉及学会选工具和不在每题使用全套。ChartQA/Geometry3K 上的学习不凭文字轨迹等于工具实际因果贡献，在图表域外还须看错工具、观察质量和调用费用。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-27-多模态生成与防御性评估)。

### [OpenS2V-Nexus](https://arxiv.org/html/2505.20292v1)

§§3.1–3.3, 4.1, 5.1–5.2。主体到视频拆成 referent 身份、镜头／动作、生成质量与时序一致性，数据构造与 judge 共享上游模型可能引入偏差，自动相似度也不能认证多主体绑定。只采用开放受控参考和分项评价的结构。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-27-多模态生成与防御性评估)。 本周替换证据见[具名版本差额与外部限制](./_sources/PAPER_DELTA.md#具名版本差额与外部限制)。

### [Mistral Agents API](https://mistral.ai/news/agents-api/)

`Memory and context with stateful conversations` 明确 conversation entries 与可继续/分支，`Agent orchestration` 约定 agent 配置和显式 handoff，发布说明另列托管工具。旧 Chat Completion 由客户端重放历史仍适用于需要自持状态的用法，托管服务把 conversation、工具返回和下一段处理纳入服务商管理，成本换成远端状态生命周期、恢复与可观测性。内置工具和 SDK 的 MCP 客户端不是同一执行权，MCP 的存在也不表示新的协议发布。案例没有独立验证授权、端到端恢复、SLO 或 retention。本次已有覆盖 `AGENT-PLATFORM` [Ch84 · Agent Runtime State Machine](../../../../books/part-07-agent/84-agent-platform.md#agent-runtime-state-machine)，以及 Ch78 的工具执行准入。

### [KServe v0.15.2](https://github.com/kserve/kserve/releases/tag/v0.15.2)

原发布 `2025-05-27T07:11:20Z`。从 [#4316](https://github.com/kserve/kserve/pull/4316/files) 的 values/configmap 核 `enableModelcar: false→true`，另给 `uidModelcar` 取值，默认将路径绑定到 sidecar/权限兼容。该开关的缺省变更会触发新的镜像和权限调度依赖，不保证每个已有模型都由 ModelCar 启动。[#4471](https://github.com/kserve/kserve/pull/4471/files) 在 InferenceGraph reconcile 先读取 Knative ConfigMap 的 `allow-zero-initial-scale`，再生成期望服务；具名用例检查缺失、非法和为零的 annotation。该顺序纠正配置消费，不授生产冷启动改进。[#4468](https://github.com/kserve/kserve/pull/4468) 仅记供应链修复版本，不复述漏洞机制。原厂 [0.15 系列晚到介绍](https://kserve.github.io/archive/0.15/blog/articles/2025-05-27-KServe-0.15-release/) 不是 `v0.15.0` 的 03-31 发布事件；v0.15.2 也不引入后续 `LLMInferenceService` 默认语义。`PLATFORM-KSERVE` [Ch61](../../../../books/part-06-ai-infrastructure/61-kserve.md) 既有声明控制、拉取/初始化与数据平面分责，作为版本验证案例。

### [HoPE](https://arxiv.org/html/2505.20444v1)

§§3–5.4。多轴位置的频带分配和动态视频时间缩放分别解决对齐和外推。与 vanilla/M-RoPE/VideoRoPE 对照覆盖长视频理解和 V-NIAH 定位；不同时间采样密度与视频长度时还需重新标定，不将定位成功归为实际事件理解。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-28-位置证据选择与训练)。

### [vLLM v0.9.0 / v0.9.0.1](https://github.com/vllm-project/vllm/releases/tag/v0.9.0)

05-28 可安装版沿 [W20 的精确日期交接](../2025-W20/_sources/WEEKLY_PROJECTS.md#vllm-090-的时间冲突)：v0.9.0 页面标 05-15，但当前 tag 提交、GitHub 资产和 PyPI 首 wheel 均落北京 05-28。发布 [#16859](https://github.com/vllm-project/vllm/pull/16859) 将 PyTorch 升至 2.7，默认 CUDA 12.8、另供 12.6，并移除 12.4。[#17929](https://github.com/vllm-project/vllm/pull/17929)／[#18741](https://github.com/vllm-project/vllm/pull/18741) 说明 V1 默认 seed 与 worker 是否独立进程影响调用方随机状态；该设置不保证不同执行环境的逐位复现。防御边界只取 [#17045](https://github.com/vllm-project/vllm/pull/17045) 的 cache salt 与 [#17378](https://github.com/vllm-project/vllm/pull/17378) 的图像哈希修正，未验证全部共享域、组件或部署。NIXL 主分支合入已由 W20 审阅，本周只记可安装快照。

05-31 的独立修订使用 [v0.9.0.1 release](https://github.com/vllm-project/vllm/releases/tag/v0.9.0.1)。GitHub `05-30T16:11:16Z`，首 PyPI `05-30T20:16:47.698060Z`，二者北京均 05-31。[#18807 files](https://github.com/vllm-project/vllm/pull/18807/files) 在 V0/V1 MLA common 把 slicing 移到 prefix/suffix merge 之后；`merge_attn_states.cu` 检查输入与输出 head 的步幅，固定 FA2 消费合同。发布说明面向 DeepSeek 家族的 Ampere 及更早路径，PR 的局部对照只有 A100、DeepSeek-V2-Lite-Chat 和 GSM8K，精度/并发/SLO 不授通用结论。`INFER-VLLM` [Ch50 · 稳定架构边界](../../../../books/part-05-inference-system/50-vllm.md#v1-案例中的稳定架构边界) 已区分 backend dispatch 和边界状态，保为具名版本修复。

### [MUSEG](https://arxiv.org/html/2505.20715v1)

§§4.1–4.3, 5.3–5.4, 6.1–6.2。先输出时间定位再利用相应帧，奖励区分局部区间匹配与推理轨迹、最终时段的一致性。论文式 (6) 的集合匹配方向与文字说明不一致，无法从原文锁定该方向；Table 4 的 timestamp 分支在部分条件下降。Charades-STA 的单段 mIoU 与 THUMOS/Perception Test 的多段 IoU-F1 按各自协议解释。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-28-位置证据选择与训练)。

### [One-Step Text Generation](https://arxiv.org/html/2505.21189v1)

§§3–6。先以已知目标与输出长度 N 优化 proto-token，常用输入由该向量与重复 mask 构成。固定语言模型一次前向重建目标，各位置并行读取 logits。Pythia 160M–1.4B 与 Llama3 1B–8B 比的是已知目标的离线重建；§6 尚无一般编码器、未知 N 的开放生成与端到端吞吐证据。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-28-位置证据选择与训练)。

### [rStar-Coder](https://arxiv.org/html/2505.21297v1)

§§3.1–3.3, 4.1–4.3。题面收集、可执行测试生成与训练样本回验分别决定数据管线正确性，题目及模型输出可很长仍需验证覆盖。和已发布的长 CoT 代码 SFT 模型及前沿端点对照，数据大小、底座和推理预算一起变化，不能把功能分数解释为全程序可靠。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-28-位置证据选择与训练)。

### [MME-Reasoning](https://arxiv.org/html/2505.21327v1)

§§3.1–3.3, 4.1–4.4。任务分类和文字 caption 替换用于诊断感知、推理及输出抽取边界。o1 因限流用 302 题 mini-set，其余完整；模型写 caption 和 GPT-4o-mini 抽取本身提供新的信息与误差来源。可用作提示缺口，不能把组间排名归于单一视觉能力。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-28-位置证据选择与训练)。

### [MME-VideoOCR](https://arxiv.org/html/2505.21333v1)

§§3.1–3.5, 4.1–4.2, §5。视频场景中的文字定位、识别和时间条件问答有不同错误面。作者做去偏并测 18 模型；帧采样、动态画面、文字渲染条件和答案判分共变，榜差即使大也不授通用 OCR 或视频推理。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-28-位置证据选择与训练)。

### [HoliTom](https://arxiv.org/html/2505.21334v1)

§§3.2–3.4, 4.1–4.4。先按时序段跨帧合并重复，再做帧内合并；LLM 内部把低重要性 token 并入最近的保留 token。§4.4 Table 4 在单用空间阶段时记录质量下降，合并顺序与减少 token 数需分开验。短时变化文字、稀疏事件及实际速度仍受具体上下文、模型和内核约束。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-28-位置证据选择与训练)。

### [Video-Holmes](https://arxiv.org/html/2505.21374v1)

§§3–4.3, §5。原题围绕多条分布式时间线索构成，证据定位和最终答案分别看。作者观察已感知部分线索仍可能漏合成，人工抽读有限，验证视频制度和题型不支持开放世界能力。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-28-位置证据选择与训练)。

### [Active-O3](https://arxiv.org/html/2505.21457v1)

§§3–4.3, 5.2–5.4。先选择 zoom/crop 动作，再消费新观察。感知位置策略用两类 reward，Qwen2.5-VL-7B 同一底座；ThinObjects 的最多三次查看含 oracle 模拟点反馈，只隔离有限 sensing，实际视觉工具、遮挡、时延仍需真实验收。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-28-位置证据选择与训练)。

### [VeriFree](https://arxiv.org/html/2505.21493v1)

§§2.2–2.4, 3.1–3.3。用目标答案的条件生成概率估计中间推理质量，在唯一 exact-match 参考答案的假设下可推导等价梯度和 Rao–Blackwell 降方差；实验版 Dr. GRPO 使用语义等价 verifier，判定对象不同。省去了独立 verifier，仍消费 ground truth/reference，并受拼接 tokenization 与 base 条件概率影响，不能当成真正无标签或对任何题型可靠。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-28-位置证据选择与训练)。

### [UI-Genie](https://arxiv.org/html/2505.21496v1)

§§3.1–3.3, 4.1–4.3, §5。以轨迹 reward 选择 GUI 训练样本并迭代更换策略／评价器，AndroidLab 分子目标、合理性、冗余和成功。奖励模型的自用 benchmark 源自三套已选数据，不能用同评价器分数批准真实动作完成、权限或环境外泛化。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-28-位置证据选择与训练)。

### [Language Neurons](https://arxiv.org/html/2505.21505v1)

§§3.2–3.3, 4.2–4.6。跨语言同题激活对齐后定位 language-specific 和共享单元，干预观察部分模型任务差额。MGSM 与 MSVAMP 均是数学语言迁移，触发的表示分布与干预大小影响结果，不能把神经元标签写成一般知识 owner 或跨域因果。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-28-位置证据选择与训练)。

### [Codestral Embed](https://mistral.ai/news/codestral-embed/)

发布原文 `Results`、`Availability`、`Benchmark details` 中的 `codestral-embed-2505` 提供可配置嵌入前缀维度与精度；256 维 int8 的作者对照只针对所列 code retrieval 集合，不能外推训练使用某种特定方法或所有相同档位。SWE-Bench Lite 源题作为文件检索判题，与修好代码仍是不同任务；同 provider 输出的不同维度/格式应分别保存索引身份。`AGENT-RAG` [Ch76 · 检索表示](../../../../books/part-07-agent/76-rag.md#检索表示决定可表达的匹配而不只是索引速度) 已处理短前缀与特征保留及索引版本化。

### [Physical Intelligence · Knowledge Insulating VLA](https://www.pi.website/research/knowledge_insulation)

作者页面与 [精确 PDF](https://www.pi.website/download/pi05_KI.pdf) Fig.1／§5 的式 5–6：VLM 主干以视觉语言和离散 FAST 动作 token 学习，连续 flow head 仍前向读取主干 K/V，反传经该读取支路被切断。借用 π0.5 的分工，增加单阶段配方及独立 no-stop-gradient、无 VLM 数据和改变 mask 的反侧。§6 表明 joint-training 在抽屉指令遵循受影响，在 table bussing 表现也可较好；跨基线结构、数据有变化，连续部署依旧验动作闭环、语言后果及硬件本体。`MULTIMODAL-EMBODIED-VLA` [Ch26 · 保存语义并对齐动作](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#从只学-action-到同时保存语义并对齐语言与动作) 已逐项处理前向可见图、动作 CE 和梯度权限。05-30 arXiv 线索是同源，沿 [Daily 身份说明](../../05/31/README.md#5-缺口与下一步) 以更早作者正文为日期，不重复评分。

### [MagiAttention v1.0.2](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.0.2)

原发布 09:30:38Z。以作者链接的 Megatron 0.11.0 fork 的[集成与训练说明](https://github.com/SandAI-org/Megatron-LM-MagiAttention/tree/magi_attention/magiattention_example)为角色，主发布的 `Major Features` 出链可定位实物。`get_batch` 把序列维分发交给 `dispatch_along_cp_rank`，按 packed `cu_seqlens` 重建有效注意范围，再把 context-parallel loss scaling 传回 trainer；二者共同解释单内核相同也不保证模型语义。Llama3-1B 从头训练的作者对照消耗特定 tokens/并行 recipe，收敛曲线不认证逐位等价或任意 GPU 跨机增益。索引边界和范围 op 的重复重编译两处只作为同版修复事实。`TRAIN-MEGATRON` [Ch40](../../../../books/part-04-training-system/40-megatron.md) 已区分序列分发、有效 token/梯度分母和后端 layout 身份。

### [R2R](https://arxiv.org/html/2505.21600v1)

§§3–5.5。用大模型路径产生 divergence 标签，再让路由器决定用小模型生成或让大模型接手局部 token；并非逐 token 验收的无损 speculative decoding。Table 3 中 latency 绑定作者 SGLang、TP 设置和 DeepSeek-R1-Distill-Qwen 1.5B/32B、AIME 工作量；路由误判、双模型驻留与 KV 交接仍付费。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-29-推理路由反馈与多模态生成)。

### [AIDSAFE](https://arxiv.org/html/2505.21784v1)

§§2.1–2.4, 3.2, 4.1–4.3, §8。限防御数据评估。发布流程要求原规则、生成解释、审查和选用标签有独立管线，分别评估守则一致性、对适当请求过拒及有限匿名失效切片。作者正文写明 `Mistral-7B-Instruct-v0.1` 与 `Qwen2.5-7B-Instruct` 两个 7B 底座，实验不能独立区分质量及额外数据量，也不授权未测策略、未知风险与真实权限的防护。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-29-推理路由反馈与多模态生成)。

### [RenderFormer](https://arxiv.org/html/2505.21925v1)

§§3.1–3.3, 4.1–4.2。一次编码三角形材质及全局 transport，再按相机 ray bundle 查询像素。可复用的是视角无关状态，几何／光照一变要重验；小网格和特定材质的离线质量/延迟不等于实时通用渲染或物理正确。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-29-推理路由反馈与多模态生成)。

### [VRAG-RL](https://arxiv.org/html/2505.22019v1)

§§2.2–2.4, 3.1–3.3。原页面图、搜索结果、上轮 ROI 和定位新 crop 的用途不同，policy 的视觉动作需要外部 grounding 和检索器消费。SFT/RL 和 reward 消融在具名 visually rich QA，不能把格式正确的 action、可读数字与答案事实性合一，更不证在线检索费用。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-29-推理路由反馈与多模态生成)。

### [Sentence-by-Sentence Prediction](https://arxiv.org/html/2505.22202v1)

§§2.1–2.2, 3.2–3.5, §4.3。步长从语言 token 变为句向量，离散化分支先解码再重编码，连续分支直接消费 embedding，误差在两路径传播不同。GPT-2 在四类 benchmark 的比较已见连续表示脆弱，不能从减少步骤推端到端更快或追溯句子含义。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-29-推理路由反馈与多模态生成)。

### [JQL multilingual filtering](https://arxiv.org/html/2505.22232v1)

§§2.3–3.2, 4.2–5.3, §§6、9。将人评质量量尺对齐再蒸馏轻量标注，三路阈值一致才入训练。词头共同语料和跨语言选择条件影响质量判定，目标语新的人评和 token 配额必须分验。0.6/0.7 分位和固定模型组合不是普遍阈值。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-29-推理路由反馈与多模态生成)。

### [KronSAE](https://arxiv.org/html/2505.22255v1)

§§3.1–3.2, 4.1–4.3, §5。用 Kronecker 因子组织字典参数，配 mAND 把潜特征组合成稀疏激活，节省每个潜特征独立向量的费用，也约束可表达结构。重构、feature absorption 和评解释者三种指标分开，语言模型解释对子集的支持不等真实因果 feature。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-29-推理路由反馈与多模态生成)。

### [Skywork OR1](https://arxiv.org/html/2505.22312v1)

§§3.1–3.2, 4.1–4.5, 5.1–5.2。作者拆 rollout 多样性、policy 熵、SGD 重用与算力分配对照。固定 rollout 数据和加大重用的反退说明高吞吐 rollout 也可能被不当作多份独立新样本。稳定窗口受 verifier、数据筛选、模型和预算约束；不据经验绝对移除 KL。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-29-推理路由反馈与多模态生成)。

### [Multimodal RL Cold Start](https://arxiv.org/html/2505.22334v1)

§§3–4.2, 5.1–5.2, 6.1–6.4。视觉数学冷启对照将是否含合适的监督示例、示例内容和后续 outcome RL 分开。“等等”“再想想”在基模已可见，出现该措辞不认证增加了模型推理能力。MathVision/MathVista/MathVerse/We-Math 的数据与 3B/7B 模型为实证范围。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-29-推理路由反馈与多模态生成)。

### [Text2Grad](https://arxiv.org/html/2505.22338v1)

§§3.3–3.6, 4.2–4.6。将文本反馈与 token/span 对齐，再训练分项 reward model 和策略，而非把批评文本直接当梯度。摘要、代码和 QA 的作者对照需要评估器独立性、文本标注是否正确及奖励量尺一致；理论表达力差不自动授训练收敛。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-29-推理路由反馈与多模态生成)。

### [GeoDrive](https://arxiv.org/html/2505.22421v1)

§§3.1–3.3, 4.2–4.5, §5。首帧 3D 场景重投影供相机条件，动态对象另编辑再由生成模型补写；作者明确静态首帧点云本身不刻画真实运动。相机路径跟随、画面一致性和真实驾驶安全分证，指标和投影误差不能授物理 rollout。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-29-推理路由反馈与多模态生成)。

### [MM-UPT](https://arxiv.org/html/2505.22453v1)

§§3.1–3.2, 4.2–4.4, 5.2–5.3。以同题多输出的多数答案造伪标签并对其组相对优化，区分已有人类出题和模型自造问题两种数据路径。多数由同模型产生，输出同错时可强化偏差，需要独立 holdout 和失败切片；作者几何题和自造样本不能授一般无监督正确性。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-29-推理路由反馈与多模态生成)。

### [Next-Event Prediction](https://arxiv.org/html/2505.22457v1)

§§2.2–2.4, §3, 4.1–4.3。将单个未来事件和多跳未来证据变成视频 SFT/RL 的独立任务，再固定前缀验证时间推断。生成题目、选取正确未来和相似语义是新评价假设，离线对同 dataset 的效果不能当可控状态转移或实体正确动力学。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-29-推理路由反馈与多模态生成)。

### [WebDancer](https://arxiv.org/html/2505.22648v1)

§§2.2, 3.1–3.2, §§4–5 与附录 A/E。采用冷启动与 RL 是否持续受益的具体对照，短/长推理轨迹、保留过滤与模型初始化要一起看，长推理分支在本文并非必然从 RL 提升。GAIA/WebWalkerQA 的 Pass@1 由模型 judge、实时检索和站点可访问性共同决定，搜索预算不可忽略。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-29-推理路由反馈与多模态生成)。

### [Sherlock](https://arxiv.org/html/2505.22651v1)

§§3.1–3.2, 4.1–4.3, 5.2–5.5。先区分中途改口和整轮修正，再比较冷启、轨迹偏好与新增在线样本。原案观察部分改口无收益，外部批评也能反退；轨迹可描述变化，不能据此直接验证内部因果、眼前证据或上线安全。旧稿“定位线索”的摘要不适用此原件。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-29-推理路由反馈与多模态生成)。

### [The Climb](https://arxiv.org/html/2505.22653v1)

§§2.1–2.2, 3.1–3.3，Fig.1/3/11/17。论文研究的是噪声下的 reward，按问题随机翻转 verifier 的受控切片，40% 噪声时 MATH-500 的同作者峰值低于干净对照。另测不同训练 judge 及添加 reasoning pattern 的开放任务，这与标签随机翻转不是同一噪声。形式词可能改善特定信号，也不能作为真实步骤、抗系统性差错或上线许可。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-29-推理路由反馈与多模态生成)。

### [FLUX.1 Kontext](https://bfl.ai/blog/flux-1-kontext)

05-29 公告公开 `[pro]`、实验 `[max]` API，`[dev]` 为 private beta。发布所链接 [PDF SHA 对应原件](https://cdn.sanity.io/files/gsvmb6gz/production/880b072208997108f87e5d2729d8a8be481310b5.pdf) HTTP 200，40,268,743 字节，`sha256 1a2bbf0aa593ff3d7af6364060c9901ac6e612732ca760e79a7996120365159e`，PDF 制作字段 `2025-05-29T17:14:37Z`；该字段不给首次公开时刻。§3／Eq.2 直接拼接 reference VAE latent 到目标 token 序列，并以单独虚拟时间坐标区分参考、保各自空间索引，较 channel concat 可以区分输入输出分辨率。§4.1 KontextBench 为 108 基图、1,026 对、五个 benchmark 类别，另节加评价维度，不能混作六类数据。§4.2 的 1024×1024 中位延迟绑定各未知配额的现有服务；全局编辑、style-reference 也并非都第一。§4.3 多轮实验支持延缓变化，不能认证身份不漂移。当前 [arXiv v1](https://arxiv.org/abs/2506.15742v1) 另为 6 月事件，单独核版本，勿把 `[dev]` 权重倒填。

### [FAMA](https://arxiv.org/html/2505.22759v1)

§§2.1–2.4, 3.1–3.3。英语／意大利语的开放谱系与伪标注使跨语言少数数据及灾难性遗忘的比较可复查。不同模型配置和硬件上的 RTF 不自动归因于开放数据或复现性，ASR 和多语理解分证。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-30-审查对象生成表示及环境证据)。

### [StressTest](https://arxiv.org/html/2505.22765v1)

§§3.2–3.3, 4, 5.1–5.4。句子词面相同但重音可改变含义。比较真转录＋真重音 oracle、上游检测及原音频模型，拆检测和语义解释，重音微调后另看原语音任务是否保持。合成说话人和单语任务限外推。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-30-审查对象生成表示及环境证据)。

### [VidText](https://arxiv.org/html/2505.22810v1)

§§3–5.2。构造视频内文字检索、跨帧对齐与问题切片，用采样和视觉分辨率消融区分证据到达与读懂。18 个模型的采样/原生视频接口与多图 API 不等同，同一排名不能归因于单一 OCR。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-30-审查对象生成表示及环境证据)。

### [cadrille](https://arxiv.org/html/2505.22914v1)

§§3–4.4, 5.1–5.2, §6。点云、图像和文字映到可执行 CAD 序列；SFT 形状对和程序可重建几何的在线奖励承担不同责任。DeepCAD、额外数据和真实样本的形状距离不验证工程可制造、尺寸权限或所有输入分布。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-30-审查对象生成表示及环境证据)。

### [Afterburner](https://arxiv.org/html/2505.23387v1)

§§3.1–3.2, §§4–5, 6.2–6.4。同一条件下先检查程序功能，再测反复执行的成本，用仿真和层次化对比讨论优化过程。Venus/APPS 的任务、超时、CPU 環境和测试范围有限；更快的已通过程序不自动保输入范围、峰值资源或生产安全。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-30-审查对象生成表示及环境证据)。

### [SWE-bench Live](https://arxiv.org/html/2505.23419v1)

§§3.1–3.5, 4.1–4.4。为普通修复冻结 issue/PR 时间、代码树、容器和回归结果。RepoLaunch 生成环境后仍做任务验证，环境健康与代理解题分别承担，任务新鲜度降低某些泄露机会但不能证明无训练曝光。不同 time slice 的难度和项目人口也变动。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-30-审查对象生成表示及环境证据)。

### [Table-R1](https://arxiv.org/html/2505.23621v1)

§§3.1–3.3, 4.3–4.7。表格输出的答案格式与规则正确性可以分别作为 RLVR 入口，结果按短答案、事实验证和自由生成切片。自动评分适用有参考或结构明确的目标，不能把自由回答或比较模型的 token 配额归成同一约束。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-30-审查对象生成表示及环境证据)。

### [Reasoning Models and Hallucination](https://arxiv.org/html/2505.23646v1)

§§3.1–3.2, 4.1–4.2, 5.1–5.2。按 SFT＋RL、RL-only、SFT-only 组对比各自前身的固定事实题，部分论文组出现正确率反退；再区分生成过程中重复错误和最终答案改变。SimpleQA/TriviaQA grader、模型版本和生成预算共同影响观测，过程分布相关不证明超过特定长度即致幻觉。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-30-审查对象生成表示及环境证据)。

### [VideoREPA](https://arxiv.org/html/2505.23656v1)

§§3.2–3.4, 4.1–4.5, §5。蒸馏理解模型的视频 token 间关系，而非逐 token 直接拟合表征，分别处理空间和时间关系，避免不合条件的特征硬对齐。VideoPhy 等测感知上的物理合理性，作者只做 VDM fine-tuning；遮挡、真实接触/因果与预训练迁移未验。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-30-审查对象生成表示及环境证据)。

### [D-AR](https://arxiv.org/html/2505.23660v1)

§§3.1–3.3, §§4–5。图像 tokenizer 产生 coarse-to-fine 离散 token，各前缀可解码为对应去噪阶段；标准 next-token 模型按序生成。不是使用扩散草稿再由 AR 修正。775M 及 ImageNet 256²/256 token 对照保训练成本、类条件与 FID；不能推广成通用图像/语音端到端速度。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-30-审查对象生成表示及环境证据)。

### [VF-Eval](https://arxiv.org/html/2505.23693v1)

§§3.1–3.4, 4.1–4.2, 5.1–5.3。具名失效任务区分生成视频的事实符合与 judge 构造，重写 prompt 的人和模型反馈另验。离线误差分类与人一致性之间有上游视频分布、问题采样及标注依赖，不能把提示改写自动作全局事实改善。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-30-审查对象生成表示及环境证据)。

### [TrustVLM](https://arxiv.org/html/2505.23745v1)

§§3.2–3.3, 4.1–4.3。将视觉原型与文本原型共同用于 zero-shot 分类和错误检测，按风险—覆盖率和 AUROC 等单评价；17 个分类 dataset、模型和原型构造不代表 open-domain 视觉问答或安全放行，阈值须在目标人口验证。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-30-审查对象生成表示及环境证据)。

### [Spatial-MLLM](https://arxiv.org/html/2505.23747v1)

§§3.1–3.3, 4.2–4.4。为同一视频接空间特征分支及基于空间覆盖选择帧，再与一般的视频表示并列。VSI-Bench 的同配方 Qwen2.5-VL 对照自有数据，ScanQA/SQA3D 等额外几何标注条件不同，不能归为实测物理三维与控制。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-30-审查对象生成表示及环境证据)。

### [LoRAShop](https://arxiv.org/html/2505.23758v1)

§§3.2–3.4, 4.1–4.3, §5。在预训 LoRA 载荷外提取主体 prior，并在生成中按空间位置混合 residual；组合后要分验主体相似、互相污染和原编辑区保真。FLUX.1-dev 的有限样本不授任意适配器、全部尺度或无额外延迟。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-30-审查对象生成表示及环境证据)。

### [ZeroGUI](https://arxiv.org/html/2505.23762v1)

§§3.1–3.3, 4.1–4.3。生成任务和自动 reward 估计后做两阶段在线训练，OSWorld 结果与 k2/k3-KL 消融必须绑定同环境、图像观测和任务来源。合成任务覆盖、模拟状态与真实操作权限分别验证，自动 judge 未替代系统结果。 [条件与完整证据](./_sources/PAPER_DELTA.md#05-30-审查对象生成表示及环境证据)。

### [Darwin Gödel Machine](https://arxiv.org/html/2505.22954v1)

[Sakana 日期原文](https://sakana.ai/dgm/) 和 arXiv 媒介同族，首版公告日期由精确 DOI 包络同样定到 05-30。只采用 §3–6 与 Fig.2–4 的基准证据和版本验证分工：记录候选谱系，外置测试分阶段决定是否把候选纳入更充分的对读；回落后代可能改进的观察说明保留历史变体有研究价值。SWE-bench 的递阶样本有重叠，Polyglot 搜索子集与全量成绩不可混，pass@1 和带真测试反馈的 pass@2 不可混。作者对隔离和人工观察的陈述不认证防护，不依此授权外部执行或自更新。`AGENT-PLATFORM` [Ch84 · Agent Runtime State Machine](../../../../books/part-07-agent/84-agent-platform.md#agent-runtime-state-machine) 的执行身份与治理、Ch66 的固定基线与干净测试已覆盖核心分责；实验数字只留报告。

### [Triton 3.3.1](https://pypi.org/project/triton/3.3.1/)

首 wheel `05-29T23:39:36.085878Z`。GitHub Releases 页无该条；[3.3.0→3.3.1 比较](https://github.com/triton-lang/triton/compare/v3.3.0...v3.3.1)、[原 release 分支 cherry-pick #6771](https://github.com/triton-lang/triton/pull/6771/files) 和 [exact tag `AccelerateMatmul.cpp`](https://raw.githubusercontent.com/triton-lang/triton/v3.3.1/lib/Dialect/TritonGPU/Transforms/AccelerateMatmul.cpp) 的 `getMMAVersionSafe` 等价核证。对原来落到 unsupported assert 的 SM120 档改用兼容 MMA 路径选择，原 PR 先于 window。是否可过编译和使用最优 tensorcore 指令分别验收；不泛化到全部形状和 GPU。仅报告该版本支持身份。

### [Transformers v4.52.4](https://github.com/huggingface/transformers/releases/tag/v4.52.4)

GitHub `09:18:50Z`／PyPI `09:17:14.477006Z`。[#38385](https://github.com/huggingface/transformers/pull/38385) 修正视觉语言模型 state_dict 回原格式；[#38374](https://github.com/huggingface/transformers/pull/38374) 以实际 video 帧数分组后恢复原输入次序；[#38290](https://github.com/huggingface/transformers/pull/38290) 更正 OPT attention scaling。三项分别涉及权重映射、批内样本顺序和数值缩放，应各有独立回归。Torch<2.3 guard 与 Qwen VL vocab config 是额外兼容差项。无设备/并发/SLO 收益，`INFER-REQUEST-LIFECYCLE` [Ch42](../../../../books/part-05-inference-system/42-what-happens-during-inference.md) 的运行身份已有覆盖，版本回归例仅留报告。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言。各项满足列明条件时定点重开。
- **本周隔离。** [Daily 缺段与优先原件](./_sources/DAILY_REUSE.md)、[Ai2 Papers／Reflection／Thinking Machines／EverMind 历史目录](./_sources/WEEKLY_ORG.md) 缺同期公开可枚举段；需精确标题或带窗的官方入口后仅重开相应源与日期。
- **停查与精确身份。** 混元整源和指定 Google OpenReview 原件（包括同身份替代）沿用户 Stop。ATLAS 身份线索未获得解除，隔离至获得允许的明确信息。停止不作零命中、证据或 Books 依据。
- **论文首公开与版本。** FlashFormer 作者早稿已由 [05-31 Daily](../../05/31/README.md#5-缺口与下一步) 隔离；只在同期可核首发正文出现时重开。APD、Visual Embodied Brain、Gradient Grouping 在后周，CBS 具名归属冲突及已尝试两个入口见 [版本差额](./_sources/PAPER_DELTA.md#具名版本差额与外部限制)，不把作者 06-03 博客倒填本窗。

## 6. 复核

复核者：`/root`、`/root/weekly_projects`、`/root/week_acceptance`（均独立于本周作者）

结论：通过

核七份 Daily 的实际日期、207 原行归并为 205 个家族，以及机构、工程和 arXiv 的窗口与原始停止范围。复核覆盖全部 69 个新增家族、Books 处置及重要修订。05-27／28 由 weekly_projects 核 28 个候选和三个明确排除，复算截稿时间到精确 DOI 登记的日界。05-29 的 16 个论文由 week_acceptance 逐项核 exact-v1、原始官方 New 名单与对照条件。原公告、工程 release 和 05-30 论文由 /root 检查，核对 vLLM 05-28 可安装版和 05-31 布局修订的不同角色，以及榜单、代理判分与深审条件。

纠正 One-Step 的离线重建语义、MUSEG 的奖励轴、HoliTom 的合并动作、AIDSAFE 的确切底座，保留 WINA 理论条件与 VeriFree 的唯一答案假设。核 One-shot Entropy v2 的评价人口变化、OpenS2V v2/v3 方法及训练人口的版本差异。核撤回、事件身份、日期和代表性范围排除，未重读日级其余明确排除。长期命题均通过对应 Books 章节落实已有覆盖或说明仅报告，未写入新书稿。来源缺口按 §5 隔离。V3 校验、Markdown 链接和锚点及 Git 工作树、索引差异检查通过。
