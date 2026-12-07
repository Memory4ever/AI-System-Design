# Weekly Research — 2025-W19

**规范：** V3
**窗口：** 2025-05-04 ～ 2025-05-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T10:39:42+08:00

## 1. 结论

七份已验收 Daily 都覆盖默认自然日，复用其来源、证据和 Books 结果。187 条原表记录按精确论文 ID 或原始 URL 对账没有重复键。对照窗口不同的 [Git 旧稿](./_sources/LEGACY_2040758.txt)，另处理 14 个补充材料家族，其中 3 个是跨周重要修订。10 个深入、4 个标准，Books 为 3 项整合、8 项已有覆盖、3 项仅报告。

跨周回看时，同一个入口名称可能已经指向不同执行身份。Gemini 预览的带日期 ID 仍被供应方改指。Kimi 预览的多轮解析与 Anthropic 服务端搜索分别把上下文回放、工具预算和来源权限写进接口。Ray 又将请求已取消和下游执行真正撤销分开。Ch42 补入晚到分配的取消传播。

同样的分工见于训练和具身控制。Megatron 的有效 token 归约还会改变 MoE 路由辅助目标的有效权重，Ch40 补入该并行实现。OpenHelix 在复用低层预训练策略时单验语义投影的初始化阶段，Ch26 对应补入接入条件。历史目录与日期限制见 §5。

## 2. 来源覆盖

[七份 Daily 的窗口与来源矩阵](./_sources/DAILY_REUSE.md)、[机构来源](./_sources/WEEKLY_ORG.md)、[工程来源](./_sources/WEEKLY_PROJECTS.md)和[具名日期与修订](./_sources/PAPER_DELTA.md)保存具体查询与停点。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | RSS 转北京时间、Research 日页及 API changelog，RFT 05-09 复用。见[日期矩阵](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)。 | 已检查 | 仅限已有日级主题、入口与实际停止。 |
| SRC-ANTHROPIC | Research/News 七日切片；本周另对账 05-07 API Web Search 的官方源日。见[日期矩阵](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)。 | 受阻 | 原 Daily 历史缺段在 05-07、05-08、05-09，仅按其报告 §2／§5 精确重开。 |
| SRC-GOOGLE-AI | Google Research 五月档与 DeepMind 日期切片，复用 05-06 Gemini 端点变更。见[日期矩阵](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)。 | 受阻 | 原 Daily 历史缺段在 05-04、05-05、05-09，仅按其报告 §2／§5 精确重开。 |
| SRC-META-AI | 机构历史切片；04-29 架构沿 W18，补核 05-07 论文的独立评测证据。见[日期矩阵](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)。 | 受阻 | 原 Daily 历史缺段在 05-06、05-09，仅按其报告 §2／§5 精确重开。 |
| SRC-QWEN | Blog 历史分页 04-29 至 06-05 夹窗；Qwen 相关 arXiv 事件由日报归并。见[日期矩阵](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)。 | 已检查 | 仅限已有日级主题、入口与实际停止。 |
| SRC-DEEPSEEK | 已核 API 历史横跨 05-04～10；研究官网起始日期不全。见[日期矩阵](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)。 | 受阻 | 原 Daily 历史缺段在 05-04、05-05，仅按其报告 §2／§5 精确重开。 |
| SRC-MOONSHOT | 官网 05-06 Kimi 预览与两个具名仓，另沿 Kimi-VL #46 争议停点。见[日期矩阵](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)。 | 已检查 | 仅限已有日级主题、入口与实际停止。 |
| SRC-TENCENT-HUNYUAN | 沿已记录的全源访问停止。见[日期矩阵](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)。 | 受阻 | 授权恢复前保持全源停止。 |
| SRC-ZAI | Research 动态旧页、GLM-4 News 与公开发布说明的实际可读片段。见[日期矩阵](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)。 | 受阻 | 原 Daily 历史缺段在 05-04、05-05、05-06、05-07、05-09，仅按其报告 §2／§5 精确重开。 |
| SRC-BYTEDANCE-SEED | 已保存目录切片和具名论文。05-05 MxMoE 目录与 05-12 正文分开。见[日期矩阵](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)。 | 受阻 | 原 Daily 历史缺段在 05-06、05-07、05-09，仅按其报告 §2／§5 精确重开。 |
| SRC-BAIDU-ERNIE | 早期博客历史与官仓发行；06-30 相关公开记录晚于窗口。见[日期矩阵](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)。 | 受阻 | 原 Daily 历史缺段在 05-04、05-05、05-06、05-07、05-09，仅按其报告 §2／§5 精确重开。 |
| SRC-XIAOMI-MIMO | 官网与原仓切片；05-08 PDF 修订的父／子文件已全部取得并回读。见[日期矩阵](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)。 | 受阻 | 05-05 的旧 Paper／Blog 切片仍不足，需同期官方目录或具名原件。 |
| SRC-MINIMAX | 中英文 Blog、Agent Tech Blog 和具名仓；05-15／16 语音发布在窗外。见[日期矩阵](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)。 | 受阻 | 原 Daily 历史缺段在 05-04、05-05、05-06、05-07、05-09，仅按其报告 §2／§5 精确重开。 |
| SRC-ARXIV | 复用七日报真实主题和日期范围；本周补 36 条精确 DOI 及 17 个可读历史公告页。见[日期矩阵](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)。 | 受阻 | 05-08／09 的历史归属缺口部分恢复。具名身份和重开见 [精确停点](./_sources/PAPER_DELTA.md#日期恢复的停止位置)。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 05-21 Devstral → 两条 05-07 → 04-09 RAG 评判，两条均开原文。 | 已检查 | 仅以原公告确认产品与接口范围。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 沿上一周九页精选原件；重读 [Research 第 73～81 条](https://allenai.org/research?o=72) 05 月两侧最近为 06-03 CBS 与 04-28 Atlantes。另核 [五月通讯](https://allenai.org/newsletters/2025-05-newsletter) 中 OLMo 2 1B 指向 [05-01 发布记录](https://docs.allenai.org/release_notes/olmo-release-notes/index.html#olmo-2-1b-may-2025)。 | 受阻 | 研究新闻切片已查。Papers 是精选、无日级字段，需可定位本窗的官方论文目录或具名具日原稿。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 四条最早 05-29 Kontext，[Blog](https://bfl.ai/blog) 31 组日期，从 05-29 到 01-16 相邻卡跨窗，沿已核原件。 | 已检查 | 只涵盖可见日期卡。 |
| SRC-PHYSICAL-INTELLIGENCE | [主页](https://www.pi.website/) 正常公开链接 [Blog](https://www.pi.website/blog)，05-28 VLAs that Train Fast → 04-22 π0.5。沿已核公开日期段。 | 已检查 | 仅授实际返回日期卡。 |
| SRC-WORLD-LABS | [研究](https://worldlabs.ai/blog) 09-16 Bigger and Better Worlds → 2024-12-02 Generating Worlds，访谈 10-28 → 2024-09-20。 | 已检查 | 只涵盖研究与访谈分栏日期口径。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 全三条。相邻 2025-07-03 与 2024-09-04 跨窗，无分页。 | 已检查 | 未出现技术原文线索。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 已核 Load More 数据共 12，最早 08-09；[News](https://reflection.ai/news) 当前 9 栏为 2026 年。 | 受阻 | 两段未到目标周，只以同期历史技术目录或带日具名原文重开。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 唯一正式机构启动 2026-03-10。 | 不适用 | 不追机构公开前成员独立工作。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 8 个日期止 09-10，[News](https://thinkingmachines.ai/news/) 16 个日期止 10-01。 | 受阻 | 现有目录末项晚于本窗，需同期技术日表或原文。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 重读实际序列，05-11 INTELLECT-2 release → 04-28 Planetary-Scale Inference → 04-15 训练介绍。05-11 [官方模型上传](https://huggingface.co/api/models/PrimeIntellect/INTELLECT-2/commits/main)与文章源日在同一北京日。 | 已检查 | 权重时间只授 artifact，均在 W20。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 重读 05-12 CTM（中英文同族）到 04-04 访谈；GitHub 只核相关公开组织项目，不用置顶更新时间推首发。 | 已检查 | 限可见主题日期段与具名事件。 |
| SRC-RECURSIVE | [官网](https://recursive.com/)与 [Updates](https://recursive.com/updates)最早机构公开 2026-05-13～14，首批研究 2026-06-11。 | 不适用 | 不追机构公开前成员独立工作。 |
| SRC-MIND-LAB | [官方 Publications](https://www.mindlab.im/publications) 全 7 条最早 2026-05-12；[Updates](https://www.mindlab.im/updates) 最早为 2025-12-01 机构介绍。 | 不适用 | 目标周早于公开研究入口与机构介绍。 |
| SRC-SAND-AI | [官方 Research](https://sand.ai/research/) 与 [MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases) 沿原目录，重读 [MagiAttention Release 第 2 页](https://github.com/SandAI-org/MagiAttention/releases?page=2) 五条，05-13 v1.0.1 → 04-21 v1.0.0 跨窗。 | 已检查 | 空 release 页独立于源码。04-21 MAGI-1 项目日期和晚到同名论文事件分开。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 121 个日期截止 09-30。[EverOS Releases](https://github.com/EverMind-AI/EverOS/releases) 10／10／7 条到 2026-06-06。 | 受阻 | 两个目录均止于窗后，需同期作者原件或官方历史目录。 |
| SRC-METR | [Research](https://metr.org/research/) 重查 06-05 Reward Hacking 与 04-16 o3/o4-mini 评价；[Updates](https://metr.org/blog/) 已核 06-27 Risk Transparency 到 03-15 OSTP，[Notes](https://metr.org/notes/) 首尾止 08-22。 | 已检查 | 仅授实际可见主题与栏目。 |
| SRC-PYTORCH | [Releases 第 2 页](https://github.com/pytorch/pytorch/releases?page=2) 10 条，05 月相邻 v2.7.1（06-05）与 v2.7.0（04-24），继承已核整页。 | 已检查 | 公开 release 事件。 |
| SRC-MEGATRON-LM | [第 4 页](https://github.com/NVIDIA/Megatron-LM/releases?page=4) 和[第 5 页](https://github.com/NVIDIA/Megatron-LM/releases?page=5)各 10 条，05-23 core_v0.12.1 → 05-07 core_v0.12.0 → 04-16 rc3，核 GA 与旧 RC。 | 已检查 | 编译选项或恢复矩阵未经实测。 |
| SRC-DEEPSPEED | [第 4 页](https://github.com/deepspeedai/DeepSpeed/releases?page=4) 10 条，v0.16.8 05-20 与 v0.16.7 04-18 跨窗。 | 已检查 | 公开 release 事件。 |
| SRC-VERL | [Releases 第 2 页](https://github.com/verl-project/verl/releases?page=2) 连前页共 16 条到末项，最近 v0.4.0 06-07 与 v0.3.0.post1 04-03。 | 已检查 | 公开 release 事件，不以普通提交替代。 |
| SRC-VLLM | [第 5 页](https://github.com/vllm-project/vllm/releases?page=5) 最早 05-15 v0.9.0，[第 6 页](https://github.com/vllm-project/vllm/releases?page=6) 最晚 05-03 v0.8.5.post1，[PyPI 项目 JSON](https://pypi.org/pypi/vllm/json)同样跨窗。Ray 集成沿 Ray 事件。 | 已检查 | 仅该引擎发布和官方工件。 |
| SRC-SGLANG | [第 5 页](https://github.com/sgl-project/sglang/releases?page=5) 10 条，04-28 v0.4.6 到 06-12 v0.4.7。核 [PyPI 项目 JSON](https://pypi.org/pypi/sglang/json) 的 post2 05-01、post3 05-10、post4 05-13，比较 post2→post3 重要兼容和分配改动。 | 已检查 | 版本只授权所核路径与显式配置。 |
| SRC-TRITON-LANGUAGE | [官方 Releases](https://github.com/triton-lang/triton/releases) 首页八条最早 v3.4.0 07-31，第 2 页无结果；[PyPI 发布史](https://pypi.org/project/triton/#history) 3.3.0（04-09）与 3.3.1（05-29）跨窗。 | 已检查 | 编译器项目及其官方 wheel。 |
| SRC-FLASHINFER | [第 37 页](https://github.com/flashinfer-ai/flashinfer/releases?page=37)与相邻各 10 条；[PyPI JSON](https://pypi.org/pypi/flashinfer-python/json) 123 个版本有文件，两入口均以 06-07 v0.2.6 → 04-04 v0.2.5 跨窗。 | 已检查 | SGLang/TensorRT 依赖集成各归其宿主。 |
| SRC-NCCL | GitHub 末页 v2.28.3-1，早期分发重用 [2.26.5 release notes](https://docs.nvidia.com/deeplearning/nccl/release-notes/rel_2-26-5.html)及 [NVIDIA PyPI JSON](https://pypi.org/pypi/nvidia-nccl-cu12/json)，2.26.5 05-03 到 2.27.3 06-04 无新 wheel。 | 已检查 | 分发时刻不能归因于普通 tag。 |
| SRC-HF-TRANSFORMERS | [第 9 页](https://github.com/huggingface/transformers/releases?page=9) 10 条，五个 preview 的 released datetime 均为 05-08；同日工件各开原说明和相关先发材料，05-20 v4.52.1 窗外。 | 已检查 | 五项兼容，具体排除依据见[独立复核](./_sources/PROJECT_INDEPENDENT_REVIEW.md#transformers-同日五条-preview)。 |
| SRC-KSERVE | [第 3 页](https://github.com/kserve/kserve/releases?page=3) 10 条，与第 2 页交接，v0.15.1 05-15 与 v0.15.0 03-31 跨窗。 | 已检查 | 限实际 release 列表。 |
| SRC-RAY | [第 4 页](https://github.com/ray-project/ray/releases?page=4) 10 条，06-13 2.47.0、05-08 2.46.0、04-30 2.45.0。核 exact tag 与关联 3 个 PR。 | 已检查 | 仅所审跨部署生命周期与版本适配。 |
| SRC-MCP | [规范 Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 首 9 条，2025-06-18 规范（BJT 06-19 发布）及 03-26 跨窗，下一页为空。 | 已检查 | Mistral 将来支持 MCP 属公告路线；不当新规范。 |
| SRC-DEEPEP | Megatron GA 具名集成触发。上游 [Releases](https://github.com/deepseek-ai/DeepEP/releases)最早 09-16，已核 Megatron GA 的依赖接口。 | 受阻 | 上游历史独立发布不由下游 tag 补证，需要当时的正式版本或作者具名原件。 |
| SRC-TENSORRT-LLM | [第 8 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=8)与第 9 页实际各 10 条，v0.19.0 05-09 GA，核 04-19 RC 对照。 | 已检查 | 只采用精确版本的支持和兼容边界。 |
| SRC-MLSYS | 沿 [05-11 Daily 的触发检查](../../05/11/README.md#2-来源覆盖)，2025 会议 05-12 开幕。 | 未触发 | 未见本窗正式相关发布批次，不用开幕倒推单篇首公开。 |
| SRC-OPENREVIEW | 为 MxMoE 查 [ICML 具名会议信息](https://icml.cc/virtual/2025/poster/43995)和 OpenReview 官方精确标题元数据。 | 受阻 | 只有公开 note 的日期字段，论坛访问验证停止。缺同期完整作者稿或可证 PDF 公开的原始快照。 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases?page=8) | 第 8 页 4 条，05-01 v0.2.0 → 05-23 v0.2.1 跨窗。 | 已检查 | 核旧稿涉及的发布线。 |
| 表外：[Microsoft Research](https://www.microsoft.com/en-us/research/publication/agentic-reasoning-and-tool-integration-for-llms-via-reinforcement-learning/) | 定点核 ARTIST 作者月字段、相关 PDF 及五月综述。 | 受阻 | 05-06 arXiv 已证，仍缺作者同题早稿精确公开日或可采用版本差额。 |
| 表外：[VideoHallu 作者论文镜像](https://www.qeios.com/read/BXC6X1) | 定点对照 05-10 作者论文发布、arXiv v1 包络和 05-06 作者数据提交。 | 已检查 | 05-10 是 Qeios 版本事实，arXiv v1 仍欠 05-05／06 中的具名公告。 |
| 表外：[Forethought](https://www.forethought.org/research/is-there-a-half-life-for-the-success-rates-of-ai-agents) | 05-10 Daily（覆盖 05-09）具名交接，读取 05-06 作者原页、图 4 与边界分析。 | 已检查 | 按原机构范围采用，未扩扫描其全部文章。 |

## 3. 候选与判断

下表为本周需要新增审阅的材料。已经完成的日级材料见复用记录。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Anthropic Web Search API](https://www.anthropic.com/news/web-search-api) | 2025-05-07 | 搜索由服务端执行，API 将调用预算、引用与域范围纳入同一契约；2+2+2=6 | 深入完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78 · Tool Contract](../../../../books/part-07-agent/78-tool-calling.md#tool-contract) |
| [Mistral Le Chat Enterprise](https://mistral.ai/news/le-chat-enterprise/) | 2025-05-07 | 企业知识连接器把组织启用、第三方 ACL 取得和后续使用分成不同职责；2+1+2=5 | 深入完成 | 已有覆盖：`AGENT-RAG` [Ch76 · 索引和权限元数据](../../../../books/part-07-agent/76-rag.md#offline-ingestion-不是预处理细节) |
| [Voila](https://arxiv.org/html/2505.02707v1) | 2025-05-06 | 主干语义与声学细码分别生成，将用户输入和助手自身音频作为两路持续输入；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 · 声学任务、时间粒度和可听提交](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#声学任务把解码分布时间粒度与可听提交连在一起) |
| [Always Tell Me The Odds](https://arxiv.org/html/2505.01595v1) | 2025-05-06 | 把数值概率估计、成对排序与用概率做决策分别训练和检查；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 排序、校准和阈值](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) |
| [Agent 成功率的半衰期](https://www.forethought.org/research/is-there-a-half-life-for-the-success-rates-of-ai-agents) | 2025-05-06 | 对同一任务成功率拟合指数基线，暴露跨成功阈值推算所依赖的失效率假设；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 覆盖与拟合敏感性](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#不确定性必须绑定覆盖假设而不是装饰性置信区间) |
| [LlamaFirewall 的论文评测](https://arxiv.org/html/2505.03574v1) | 2025-05-07 | 重要修订：补 [W18 架构](../2025-W18/README.md) 的低误报阈值、语种和计算证据，不重复评分。 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 · 执行前防护](../../../../books/part-06-ai-infrastructure/72-security.md#pre-execution-guardrail检测-off-task-不能等到副作用发生后) |
| [Megatron Core 0.12.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.12.0) | 2025-05-07 | GA 交付逐 token 归约和 DP／CP／PP 的配套约束，给出可检验的 MoE 分发兼容边界；2+2+2=6 | 深入完成 | 整合：`TRAIN-MEGATRON` [Ch40 · Rank Grid 与归约域](../../../../books/part-04-training-system/40-megatron.md#一个-64-gpu-rank-grid-小例子) |
| [OpenHelix](https://arxiv.org/html/2505.03912v1) | 2025-05-08 | 预训练低层策略接新的语义投影时，先适配桥再开放上游，降低直接接通失效；2+2+3=7 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26 · 快慢闭环](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#fast-slow-vla把慢语义状态与快控制拆成有界陈旧的异步闭环) |
| [SwarmBench](https://arxiv.org/html/2505.04364v1) | 2025-05-08 | 局部可见与匿名通信下，把任务分数、行为动态及消息相关性分开诊断；2+1+2=5 | 标准完成 | 仅报告：采用网格模拟下的协调评测和归因范围，缺可单独归因的消息开关对照 |
| [Beyond Recognition](https://arxiv.org/html/2505.03821v1) | 2025-05-08 | 控制物体位置、角色朝向及拍摄角度，分别检查场景识别和变换参考系；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 · 视觉状态及信息权限](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视觉状态与阶段干预要分开记录信息权限) |
| [Ray 2.46.0](https://github.com/ray-project/ray/releases/tag/ray-2.46.0) | 2025-05-08 | 请求在副本分配前后的取消需要贯穿路由，反压与引擎兼容分别处理；2+2+2=6 | 深入完成 | 整合：`INFER-REQUEST-LIFECYCLE` [Ch42 · 请求状态机](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#请求状态机) |
| [MiMo-7B Figure 5 修订](https://github.com/XiaomiMiMo/MiMo/commit/9f9a5e252891000095f70f0c92e0d335becaaff3) | 2025-05-08 | 重要修订：同家族奖励实验更新训练轨迹，重叠点和主张边界改变，不重复评分。 | 深入完成 | 仅报告：更换实验曲线未改变奖励定义，已有 Ch36 rollout 段落无需依赖该图 |
| [TensorRT-LLM 0.19.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.19.0) | 2025-05-09 | GA 改成请求侧动态 logits 回调并明确原静态入口弃用，区分逐请求选择与 batch 执行；2+2+1=5 | 深入完成 | 仅报告：按 GA 接口迁移和依赖交付记录，明确已有 RC 实现 |
| [SGLang 0.4.6.post3](https://pypi.org/project/sglang/0.4.6.post3/) | 2025-05-10 | 重要修订：[W18 发布族](../2025-W18/README.md) 的兼容传输源选择、顺序和按页准入变化，不重复评分。 | 深入完成 | 已有覆盖：`INFER-PD-DISAGGREGATION` [Ch55 · Handoff 布局](../../../../books/part-05-inference-system/55-pd-disaggregation.md#降低-handoff-成本布局表示与传输时序) |

## 4. 证据与知识整合

### [Anthropic Web Search API](https://www.anthropic.com/news/web-search-api)

05-07 为原厂源日，公告和官方 API 日志同日，只用于完整周归属。与只提供模型内知识或客户端自建查询相比，API 宿主可以执行多轮渐进搜索，调用方设置 max_uses 并接收引用。组织级管理及域允许／阻止名单决定查询范围。引用是可回查的来源线索，输出事实、租户边界、搜索费用和执行授权仍须验证。产品公告未提供受控准确率或通用检索安全。Ch78 已将调用资格、结果证据和行动权限分开。

### [Mistral Le Chat Enterprise](https://mistral.ai/news/le-chat-enterprise/)

05-07 正式公告将 Enterprise 方案上线与两周滚动提供的功能分开，MCP 当时尚为后续计划。[官方 Trust Center](https://trust.mistral.ai/updates) 同源日通知说明 Merge 在组织启用连接器的条件下用于获取外部 ACL，并披露相关数据传输。采用的只是已披露的处理职责，未据此假设目标日所有连接器可用、授权与检索同步或全链路租户隔离通过。Ch76 已将来源、索引权限元数据和可信候选准入分开。

### [Voila](https://arxiv.org/html/2505.02707v1)

v1 §3.1–3.3、Fig. 3–5 中，交错文本与语音在主干层表达语义，通过单独 audio transformer 还原每帧的 RVQ 层。Autonomous 版本在输入端将各自编码的用户／助手音频融入主干，声学生成仍走专用分支。§4 的合成语音输入、转录加 GPT-4o 判断与 ASR/TTS 的 WER 分开，单项数值不足以证明对话双工延迟、自然打断、语音质量或隐私。Ch24 已交代读、生成与实际播放各自的时间尺度。

### [Always Tell Me The Odds](https://arxiv.org/html/2505.01595v1)

v1 §3、§4、§5/Table 1。合成监督用多模型多次估计、同意度过滤与评委选证，分箱读出训练与成对排序目标分开。固定 +Syn 后加入排名学习，δ-SNLI 改善但 GNLI 下退，结构化决策的 TODAY-B 也未同步改善。人类或模型的意见是监督代理，训练分布还限制了外推。原文的排序理论假设单峰，作者估计可能多峰，不能由排名收益推出任意概率校准或上线阈值。

### [Agent 成功率的半衰期](https://www.forethought.org/research/is-there-a-half-life-for-the-success-rates-of-ai-agents)

05-06 作者原页重用 Kwa 等人的任务结果。Fig. 4 用常失效率的一参数指数曲线和原 log-logistic 拟合比较，不同模型的相对拟合有反侧，原文未给正式统计比较。横轴是人类做相同题的用时，不能作 Agent 跑了多久或物理故障计时。若接受常失效率，80% 时间视野约为 50% 的 0.322 倍。一般化说法需要另外核对。若失效率为 h(t)=t，全程把它除以 k 后，固定成功率的时间视野只乘 √k，所以不能把正文的等比外推应用到任意失效率曲线。Ch66 已区分阈值、曲线敏感性与任务横轴误差。

### [LlamaFirewall 的论文评测](https://arxiv.org/html/2505.03574v1)

v1 §4.1 同时报告 AUC 与固定 1% FPR 的召回，旧分类器在该实验的 AUC 可高于新版 86M，而其低误报召回显著更低。新版 22M 的英语 AUC、低误报召回、多语表现与 A100 固定 512 token 分类时延也并非相同排序。§4.2 轨迹一致性测试只支持作者任务和数据中的防御传感器解释。部署时语言、输入长短、误放和正常任务过拒都需分开实测。只采用防御性证据，04-29 架构不重复计分。

### [Megatron Core 0.12.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.12.0)

GitHub GA 的 05-06T21:10:53Z 归北京时间 05-07。对过 core_v0.11.0、rc2 与 GA 的 GPT loss、流水线和最终梯度归并。逐 token loss 主项使用 CP 合成的分子，并在最终梯度按有效 token count 缩放，旧微批归一化分支单独保留 CP 系数。CP 正确性差额已在四月 rc2 出现，当前是 GA 口径。MoE load balancing 在 per-token 选择下用本地路由行数补偿最终缩放，行数与 loss-mask 有效 token count 仍应区分。DeepEP flex 有 opt-in、FP32 路由权重传输和拒绝 padding-to-capacity 的路径，Custom FSDP checkpoint 恢复至 3D 并行的资格有限。Ch40 补了归约与辅助目标的权重对账，未执行训练。

### [OpenHelix](https://arxiv.org/html/2505.03912v1)

v1 §2.3.3 Table 6 中三组相配的上游 frozen、fine-tuning、prompt-tuning 比较，各组都固定低层训练条件。加入预对齐时先固定上游并训练投影与低层；其余调整按各分支进行。跳过预对齐的三组在所测 CALVIN 子集首项全失败。§3/Table 8 里 Only Policy 与组合模型均有各自反侧；CALVIN-D 的动态物体试验、CALVIN-E 的语言泛化及 10／60 步复用不能证明任意真实场景的控制频率。现章新增预训练低层条件接口的适配阶段，保留从头训练与实际闭环验收。

### [SwarmBench](https://arxiv.org/html/2505.04364v1)

v1 §3–4 与 §7、Appendix G–I。13 个模型在五个网格任务、每组合五次，保留局部观测与下一轮才出现的有限消息。行为量和消息量对成绩的关联样本与回归人口各异；消息频次未显著，仍有受任务及人口限制的局部关联。此处不能从相关推断额外通信预算有益，也不能从模拟分数推出真实协作。

### [Beyond Recognition](https://arxiv.org/html/2505.03821v1)

v1 §2–3、附录，144 个实拍布置场景由九组物体／角色配四位置、两朝向、两视角。受测 VLM 即使能数对物体，在判断角色朝向及改用角色坐标答题时仍可错。作者报告的正确度允许集合式回答，Q6 可能优于 Q5，不能写成逐题必然递减。加方向标签、放大图像等少数反侧未能统一排除方向偏差，证据限作者图片与标注。Ch66 已将场景输入、坐标身份和问题对应的可见条件分别验收。

### [Ray 2.46.0](https://github.com/ray-project/ray/releases/tag/ray-2.46.0)

GA 的 05-07T21:12:53Z 归 05-08。#52668 把 constrained decoding backend 划给 vLLM engine 启动配置，V1 过长输入映射到明确错误。#52591 的 late assignment 回调在外层等待已取消、路由任务成功返回后继续撤销副本结果。#52397 为 FastAPI ingress 定义 BackPressureError／DeploymentUnavailableError 的 503 转换。取消与反压是两个信号，受控测试未证明设备已结束 kernel 或缓存可立刻回收，Ch42 写入晚到分配的传播边界。

### [MiMo-7B Figure 5 修订](https://github.com/XiaomiMiMo/MiMo/commit/9f9a5e252891000095f70f0c92e0d335becaaff3)

§3.3.1 的右图从约 480 步延至 1,200 步，重叠区的点位也发生变化。旧图后段 soft 持续领先，子图 soft／strict 相互交叉，绘出的末点接近，均高于该图中的 vanilla。父、子版本完整 PDF、字节和哈希见[差额](./_sources/PAPER_DELTA.md#交接和具名版本证据)。左图及奖励文字未变；两图缺共同 seed／配置与修订说明，不把它们拼成一次运行或宣称稳定胜出。Ch36 的现有使用来自另一节的 rollout 停止。

### [TensorRT-LLM 0.19.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.19.0)

GA 发布时间为 05-09T12:55:03Z。同一 SamplingParams 与 Python 内部 DecoderState 文件在 04-19 的 v0.19.0rc0 已逐字节相同。逐请求参数和构造 executor 时注入的批回调是两份接口，Python decoder state 保持请求、logits、GPU／CPU 张量和异步事件的关联，未验证持久化或公开同名 native binding。GA 才是当前稳定版接口和 release notes 的弃用证据，C++ 源码已有 RC 公开先例。GA 编译依赖变化与全组合可运行性分开。

### [SGLang 0.4.6.post3](https://pypi.org/project/sglang/0.4.6.post3/)

轮子首次上传 05-09T22:39:08.525611Z。post2→post3 精确对照的 #5681 在 decode attention DP 下选择等价 latent KV 源，要求 Prefill TP 不小于 Decode 每 DP 组的 TP，说明以 DeepSeek MLA 场景为限。#5975 修正分 stream 的缓存更新顺序。#5081 按页算新增 token 开销，#6046 在不足一页的剩余预算不接纳待切 chunk，并保留分页预算。它们分别限制传输兼容和 admission，不能推出任意生态布局或端到端延迟保证。Ch55 已讨论布局、页预算和可消费时点。

## 5. 缺口与下一步

本窗可执行事项已结清。以下为隔离的外部终态保留项，按各自条件定点重开，当前不用于结论、Books 写入或覆盖保证。

- [Daily 复用表](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)的机构历史缺段只接受各日对应的官方目录或具名有日期原发布。已补入 Anthropic API 的组织源日，05-07／08 北京时差仍需同期带时公告才重开 Daily。混元沿[已记录的全源 Stop](../../../2026/weekly/2026-W01/README.md#5-缺口与下一步)，只有用户明确恢复授权再重开原入口。
- [周级机构](./_sources/WEEKLY_ORG.md)的 Ai2 Papers、Reflection AI、Thinking Machines 和 EverMind，以及 [DeepEP 上游](./_sources/WEEKLY_PROJECTS.md#触发的专项入口)只有实际可读片段。分别取得有项目边界的当期官方索引或具名原件才扩大结论，未取得的部分不作零命中。
- [既有 arXiv 具名缺口](./_sources/PAPER_DELTA.md#日期恢复的停止位置)覆盖各日记录的精确日期下界、历史分页、早稿和实质修订。现有补查确认了 05-06 ARTIST 主分类 v1 与 05-08 的 Beyond Recognition。ARTIST 仍欠同题 Microsoft PDF 首公开证据或可采用差额，SweRank 05-09～14 仍跨周。Zoomer、MT2IE、UQ via Grounding 目前只有 cross-list 与精确 v1。只接受原始日公告、具名同版带日期作者稿或等价原件，定点重开。日级原件已读的安全排除不以操作细节补检。
- [VideoHallu](https://arxiv.org/html/2505.01481v1) 的 arXiv v1 仍欠 05-05／06 中的具名公告。05-06 冻结数据差额限路径与答案格式，05-10 Qeios 只记同题版本事实。[MxMoE](https://arxiv.org/abs/2505.05799v1) 的 05-05 目录仍缺当日可得 PDF，05-12 arXiv 与目录分开。
- [Kimi-VL #46](../../05/05/README.md#5-缺口与下一步) 的第三方复现未配平权重、预处理、提示和答案抽取。只以原作者勘误或同配置逐题对照闭合。确认不了的日期、中心证据和复现争议均未用于结论或 Books。

窗外线索另按真实日期处理。INTELLECT-2 为 05-11，Toxicity 与 Seed1.5-VL v1 均为 05-13，均交给下一历史窗。旧稿及同版依据见 [对账](./_sources/PAPER_DELTA.md#旧稿对账)。

## 6. 复核

复核者：`/root/week_acceptance`

结论：通过

独立复核核对 51 行来源停点、七份 Daily 的实际复用、14 项补充材料及其 Books 处置，并分层抽查 15 项明确排除。已纠正日级交接、兼容范围和实验配置表述。MiMo 图表、LlamaFirewall 本周防御评测与 SGLang post3 均按同家族差额处理。Ch26、Ch40、Ch42 三项真实书稿写入均通过写后检查。具体范围及外部保留项见[独立复核回执](./_sources/WEEKLY_ACCEPTANCE.md)。

V3 结构校验、42 项窗口回归测试、Markdown 相对链接及章节锚点、Git 工作树及索引空白检查均通过。
