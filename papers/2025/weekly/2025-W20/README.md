# Weekly Research — 2025-W20

**规范：** V3
**窗口：** 2025-05-11 ～ 2025-05-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T11:15:54+08:00

## 1. 结论

七份已验收 Daily 按各自的实际日期复用，覆盖 05-11～17。周级新增和重要修订另以事件日期判断。INTELLECT-2 的两步异步训练将样本生产、验证和权重发布拆开。KServe v0.15.1 修正了不再有服务消费时共享存储的回收逻辑，并让节点组参与缓存匹配。这项改变已写入 Ch61。连续视觉生成和推理架构的研究还显示，数学上定义良好的目标、内部步数和设备开销是不同的验收条件。

[旧稿原件](./_sources/LEGACY_2040758.txt)保留原窗口 05-12～18 及证据。本周只补具名日期、版本和范围差额。历史目录与未确认的具体事件见 §5。

本次新增处理 24 个家族，其中 2 个是已知家族的重要修订。深入审阅 14 项、标准审阅 10 项。Books 整合 1 项、已有覆盖 16 项、仅报告 7 项。复用的日级事件不加到这组统计。

## 2. 来源覆盖

[七份 Daily 的实际来源、窗口和验收回执](./_sources/DAILY_REUSE.md)、[周级机构现场与历史停点](./_sources/WEEKLY_ORG.md)、[工程项目的原始发布与独立时间口径](./_sources/WEEKLY_PROJECTS.md)和[具名论文的校准材料](./_sources/PAPER_DELTA.md)支持下列结论。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-ANTHROPIC | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 05-12, 05-17 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-GOOGLE-AI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 05-14, 05-16 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-META-AI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 05-12, 05-16 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-QWEN | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-DEEPSEEK | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-MOONSHOT | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-TENCENT-HUNYUAN | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 05-11, 05-12, 05-13, 05-14, 05-15, 05-16, 05-17 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-ZAI | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 05-11, 05-12, 05-13, 05-14, 05-15, 05-16, 05-17 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-BYTEDANCE-SEED | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 05-16, 05-17 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-BAIDU-ERNIE | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 05-12, 05-13, 05-14, 05-15, 05-16 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-XIAOMI-MIMO | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 已检查 | 覆盖限各 Daily 的实际主题、入口和停止位置。 |
| SRC-MINIMAX | [七份 Daily 的核查和停止位置](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)；本周按具名差额补查。 | 受阻 | 05-12, 05-13, 05-14, 05-15, 05-16 在原 Daily 的具名限制，见来源矩阵和各日 §2／§5；本周有原件的定点恢复另列。 |
| SRC-ARXIV | 七份 Daily 原始停点、定点 [旧周稿精确身份与日期差额](./_sources/PAPER_DELTA.md)；只补看技术主线、日刊已知缺口和新证据。 | 受阻 | 05-12～16 的原始完整历史分类切片仍有缺段。已闭具名材料与外部保留项分见 §4 和 §5。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 05-21 Devstral → 两条 05-07，目录相邻跨本窗。 | 已检查 | 仅以原公告确认产品与接口范围。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 沿上一周九页精选原件；重读 [Research 第 73～81 条](https://allenai.org/research?o=72) 05 月两侧最近为 06-03 CBS 与 04-28 Atlantes。另核 [五月通讯](https://allenai.org/newsletters/2025-05-newsletter) 中 OLMo 2 1B 指向 [05-01 发布记录](https://docs.allenai.org/release_notes/olmo-release-notes/index.html#olmo-2-1b-may-2025)。 | 受阻 | 研究新闻切片已查。Papers 是精选、无日级字段，需可定位本窗的官方论文目录或具名具日原稿。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 四条最早 05-29 Kontext，[Blog](https://bfl.ai/blog) 31 组日期，从 05-29 到 01-16 相邻卡跨窗，沿已核原件。 | 已检查 | 只涵盖可见日期卡。 |
| SRC-PHYSICAL-INTELLIGENCE | [主页](https://www.pi.website/) 正常公开链接 [Blog](https://www.pi.website/blog)，05-28 VLAs that Train Fast → 04-22 π0.5。沿已核公开日期段。 | 已检查 | 仅授实际返回日期卡。 |
| SRC-WORLD-LABS | [研究](https://worldlabs.ai/blog) 09-16 Bigger and Better Worlds → 2024-12-02 Generating Worlds，访谈 10-28 → 2024-09-20。 | 已检查 | 只涵盖研究与访谈分栏日期口径。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 全三条。相邻 2025-07-03 与 2024-09-04 跨窗，无分页。 | 已检查 | 未出现技术原文线索。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 已核 Load More 数据共 12，最早 08-09；[News](https://reflection.ai/news) 当前 9 栏为 2026 年。 | 受阻 | 两段未到目标周，只以同期历史技术目录或带日具名原文重开。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 唯一正式机构启动 2026-03-10。 | 不适用 | 不追机构公开前成员独立工作。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 8 个日期止 09-10，[News](https://thinkingmachines.ai/news/) 16 个日期止 10-01。 | 受阻 | 现有目录末项晚于本窗，需同期技术日表或原文。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 重读实际序列，05-11 INTELLECT-2 release → 04-28 Planetary-Scale Inference → 04-15 训练介绍。05-11 [官方模型上传](https://huggingface.co/api/models/PrimeIntellect/INTELLECT-2/commits/main)与文章源日在同一北京日。 | 已检查 | 权重时间只授 artifact，均在本窗。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 重读 05-12 CTM（中英文同族），查前后相邻日期和论文原件；GitHub 只核相关公开组织项目，不用置顶更新时间推首发。 | 已检查 | 限可见主题日期段与具名事件。 |
| SRC-RECURSIVE | [官网](https://recursive.com/)与 [Updates](https://recursive.com/updates)最早机构公开 2026-05-13～14，首批研究 2026-06-11。 | 不适用 | 不追机构公开前成员独立工作。 |
| SRC-MIND-LAB | [官方 Publications](https://www.mindlab.im/publications) 全 7 条最早 2026-05-12；[Updates](https://www.mindlab.im/updates) 最早为 2025-12-01 机构介绍。 | 不适用 | 目标周早于公开研究入口与机构介绍。 |
| SRC-SAND-AI | [官方 Research](https://sand.ai/research/) 与 [MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases) 沿原目录，重读 [MagiAttention Release 第 2 页](https://github.com/SandAI-org/MagiAttention/releases?page=2) 五条，05-13 v1.0.1 → 04-21 v1.0.0 跨窗。 | 已检查 | 空 release 页独立于源码。04-21 MAGI-1 项目日期和晚到同名论文事件分开。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 121 个日期截止 09-30。[EverOS Releases](https://github.com/EverMind-AI/EverOS/releases) 10／10／7 条到 2026-06-06。 | 受阻 | 两个目录均止于窗后，需同期作者原件或官方历史目录。 |
| SRC-METR | [Research](https://metr.org/research/) 重查 06-05 Reward Hacking 与 04-16 o3/o4-mini 评价；[Updates](https://metr.org/blog/) 已核 06-27 Risk Transparency 到 03-15 OSTP，[Notes](https://metr.org/notes/) 首尾止 08-22。 | 已检查 | 仅授实际可见主题与栏目。 |
| SRC-PYTORCH | [Releases 第 2 页](https://github.com/pytorch/pytorch/releases?page=2) 10 条，05 月相邻 v2.7.1（06-05）与 v2.7.0（04-24），继承已核整页。 | 已检查 | 公开 release 事件。 |
| SRC-MEGATRON-LM | [第 4 页](https://github.com/NVIDIA/Megatron-LM/releases?page=4) 和[第 5 页](https://github.com/NVIDIA/Megatron-LM/releases?page=5)各 10 条，05-23 core_v0.12.1 → 05-07 core_v0.12.0 → 04-16 rc3，本窗无新 release。 | 已检查 | 编译选项或恢复矩阵未经实测。 |
| SRC-DEEPSPEED | [第 4 页](https://github.com/deepspeedai/DeepSpeed/releases?page=4) 10 条，v0.16.8 05-20 与 v0.16.7 04-18 跨窗。 | 已检查 | 公开 release 事件。 |
| SRC-VERL | [Releases 第 2 页](https://github.com/verl-project/verl/releases?page=2) 连前页共 16 条到末项，最近 v0.4.0 06-07 与 v0.3.0.post1 04-03。 | 已检查 | 公开 release 事件，不以普通提交替代。 |
| SRC-VLLM | [第 5 页](https://github.com/vllm-project/vllm/releases?page=5)与[第 6 页](https://github.com/vllm-project/vllm/releases?page=6)相邻各 10 条；v0.9.0 页面标 05-15，但当前标签提交、assets 及 PyPI 共同为 BJT 05-28，归 W22。精确主分支 [NIXL #17751](https://github.com/vllm-project/vllm/pull/17751)合并 05-12。 | 已检查 | 区分精确可得工件和该页面标签时间。 |
| SRC-SGLANG | [第 5 页](https://github.com/sgl-project/sglang/releases?page=5) 10 条，04-28 v0.4.6 到 06-12 v0.4.7。核 [PyPI 项目 JSON](https://pypi.org/pypi/sglang/json) 的 post2 05-01、post3 05-10 → post4 05-13 → post5 05-24；[post3→post4 52 个提交](https://github.com/sgl-project/sglang/compare/v0.4.6.post3...v0.4.6.post4)。 | 已检查 | 版本只授权所核路径与显式配置。 |
| SRC-TRITON-LANGUAGE | [官方 Releases](https://github.com/triton-lang/triton/releases) 首页八条最早 v3.4.0 07-31，第 2 页无结果；[PyPI 发布史](https://pypi.org/project/triton/#history) 3.3.0（04-09）与 3.3.1（05-30）跨窗。 | 已检查 | 编译器项目及其官方 wheel。 |
| SRC-FLASHINFER | [第 37 页](https://github.com/flashinfer-ai/flashinfer/releases?page=37)与相邻各 10 条；[PyPI JSON](https://pypi.org/pypi/flashinfer-python/json) 123 个版本有文件，两入口均以 06-07 v0.2.6 → 04-04 v0.2.5 跨窗。 | 已检查 | SGLang/TensorRT 依赖集成各归其宿主。 |
| SRC-NCCL | GitHub 末页 v2.28.3-1，早期分发重用 [2.26.5 release notes](https://docs.nvidia.com/deeplearning/nccl/release-notes/rel_2-26-5.html)及 [NVIDIA PyPI JSON](https://pypi.org/pypi/nvidia-nccl-cu12/json)，2.26.5 05-03 到 2.27.3 06-04 无新 wheel。 | 已检查 | 分发时刻不能归因于普通 tag。 |
| SRC-HF-TRANSFORMERS | [第 9 页](https://github.com/huggingface/transformers/releases?page=9) 10 条，五月较早 preview 全在 05-08；PyPI 4.51.3 04-14 → 4.52.0 BJT 05-21。 | 已检查 | 05-08 已在 W19 复核，当前只涵盖实际 release 与官方分发事件。 |
| SRC-KSERVE | [第 3 页](https://github.com/kserve/kserve/releases?page=3) 10 条，与第 2 页交接，v0.15.1 05-15 与 v0.15.0 03-31 跨窗。 | 已检查 | 限实际 release 列表。 |
| SRC-RAY | [第 4 页](https://github.com/ray-project/ray/releases?page=4) 10 条，06-13 2.47.0、05-08 2.46.0、04-30 2.45.0。本窗无新 release。 | 已检查 | 公开 release 事件。 |
| SRC-MCP | [规范 Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 首 9 条，2025-06-18 规范（BJT 06-19 发布）及 03-26 跨窗，下一页为空。 | 已检查 | Mistral 将来支持 MCP 属公告路线；不当新规范。 |
| SRC-MLSYS | [2025 accepted papers](https://mlsys.org/Conferences/2025/AcceptedPapers)、[正式 proceedings](https://proceedings.mlsys.org/paper_files/paper/2025) 和 [时间表](https://mlsys.org/Conferences/2025/Dates)，明确会议是 05-12～15，按作者早稿、会刊新证据和逐项版本判断。见[专项记录](./_sources/WEEKLY_PROJECTS.md#触发的专项入口)。 | 受阻 | 会刊显示年份与材料，未提供批次／单篇首次上架日。 |
| SRC-OPENREVIEW | 复用 05-14、05-17 Daily 具名访问记录；W19 MxMoE 具名审稿元数据对照 05-13 该材料已审正文。 | 受阻 | 原论坛遇验证，沿用已记录停点。所缺为具日完整稿／修订及实际公开日期。 |
| SRC-TENSORRT-LLM | [Releases 第 8 页](https://github.com/NVIDIA/TensorRT-LLM/releases?page=8) 10 条，v0.20.0rc2 05-13；读 [rc1→rc2](https://github.com/NVIDIA/TensorRT-LLM/compare/v0.20.0rc1...v0.20.0rc2) 与具名变更。 | 已检查 | 仅当前 RC 交付与相关 API 边界。 |
| SRC-LLAMA-CPP | 复用 05-12、05-18 Daily 两个精确合并与分支，含 llama.cpp #13386/#13577，保留不同执行路径和证据范围。 | 已检查 | Daily 已审，未外推发布线的其他提交。 |
| 表外：[NVIDIA](https://nvidianews.nvidia.com/news/nvidia-nvlink-fusion-semi-custom-ai-infrastructure-partner-ecosystem) | 旧稿中 NVLink Fusion 核原厂公告。另有官方技术稿带时间字段，归 05-19，见 [W21](../2025-W21/README.md#2-来源覆盖)。 | 已检查 | 05-19 窗外，不将产品承诺用作设备实测。 |

## 3. 候选与判断

已验收 Daily 的同一事件沿其正本，以下是需要本次处理的周级发布、补检及重要修订；不把同家族论文、博客、仓库和 wheel 分开计数。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [INTELLECT-2](https://www.primeintellect.ai/blog/intellect-2-release) | 2025-05-11 | 用有界陈旧将异构 rollout、验证与权重分发从 learner step 分开；2+2+3=7 | 深入完成 | 已有覆盖：TRAIN-GRPO [Ch33 · 策略陈旧](../../../../books/part-04-training-system/33-grpo.md#asynchronous-rl-必须把-policy-staleness-写进-advantage) |
| [Continuous Thought Machines](https://sakana.ai/ctm/) | 2025-05-12 | 以独立推理 tick 上的逐神经元历史和同步统计形成循环读出；2+2+2=6 | 深入完成 | 仅报告：采用有限任务与 ablation，不扩大为通用序列架构 |
| [vLLM NIXL connector](https://github.com/vllm-project/vllm/pull/17751) | 2025-05-12 | 在主分支交付运行时握手与异步远端 KV 传输，接收端有独立就绪条件；2+2+2=6 | 深入完成 | 已有覆盖：INFER-PD-DISAGGREGATION [Ch55 · Handoff 状态机](../../../../books/part-05-inference-system/55-pd-disaggregation.md#handoff-状态机) |
| [MagiAttention v1.0.1](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.0.1) | 2025-05-13 | Full Mask 的重叠 query 区间需要多 writer 归并及初始化正确性；2+2+2=6 | 深入完成 | 已有覆盖：TRAIN-DISTRIBUTED-TRAINING [Ch36 · Context Parallelism](../../../../books/part-04-training-system/36-distributed-training.md#序列切分容量工作量与就绪窗口不是同一约束) |
| [SGLang 0.4.6.post4](https://pypi.org/project/sglang/0.4.6.post4/) | 2025-05-13 | 重要修订：更新同一发布家族的请求取消与终态输出，衔接 [W19 post3](../2025-W19/README.md)，不重复评分。 | 深入完成 | 已有覆盖：INFER-REQUEST-LIFECYCLE [Ch42 · 请求状态机](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#请求状态机) |
| [TensorRT-LLM 0.20.0rc2](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.20.0rc2) | 2025-05-13 | PyTorch backend 补逐请求 logits 入口，延后 CUDA stream 的创建；2+2+1=5 | 深入完成 | 仅报告：RC 兼容和初始化更改不作生产承诺 |
| [Unified Continuous Generative Models](https://arxiv.org/html/2505.07447v1) | 2025-05-13 | 统一连续传输目标的少步和多步端点，训练配方改变有效推理预算；2+2+2=6 | 标准完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24 · Any-step Flow](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#any-step-flow-map-把步数变成运行时状态) |
| [MulDimIF](https://arxiv.org/html/2505.07591v1) | 2025-05-13 | 把约束形式、难度与逐条验证分开，观察到理解约束仍可能执行失败；2+2+2=6 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66 · 难度按约束拆分](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#难度切片沿生成约束展开而不是只沿输入长度) |
| [IKEA adaptive search](https://arxiv.org/html/2505.07596v1) | 2025-05-13 | 把必要检索与重复检索拆开进入在线奖励，对照检索次数与答案质量；2+2+2=6 | 标准完成 | 已有覆盖：AGENT-RAG [Ch76 · Relevance 与 Sufficient Context](../../../../books/part-07-agent/76-rag.md#relevance-不等于-sufficient-context) |
| [MLE-Dojo](https://arxiv.org/html/2505.07782v1) | 2025-05-13 | 迭代环境逐步记录执行、验证、请求信息和成本，弥补静态得分无法解释行为的问题；2+2+2=6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66 · 测试意图与实际执行](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#测试意图实际执行与缺陷判决分层取证) |
| [Learning from Peers](https://arxiv.org/html/2505.07787v1) | 2025-05-13 | 在推理路径进行中导入同伴摘要，针对初始前缀和计算预算做对照；2+2+2=6 | 深入完成 | 已有覆盖：AGENT-MULTI-AGENT [Ch82 · Peer 交换](../../../../books/part-07-agent/82-multi-agent.md#peer候选反馈与成员选择) |
| [Continuous Visual Autoregression](https://arxiv.org/html/2505.07812v1) | 2025-05-13 | 以严格 proper score 训练连续视觉条件分布，区分数学适当性与梯度稳定性；2+2+3=7 | 深入完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24 · 连续与离散表示](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#连续-latent-与离散-token-需要分别拥有版本) |
| [DanceGRPO](https://arxiv.org/html/2505.07818v1) | 2025-05-13 | 把确定性视觉采样变成可计概率的训练轨迹，以组内相对反馈比较噪声与时间步子采样；2+2+2=6 | 深入完成 | 已有覆盖：TRAIN-GRPO [Ch33 · 去噪轨迹信用](../../../../books/part-04-training-system/33-grpo.md#diffusion-policy-的-credit-需要覆盖整条去噪轨迹) |
| [H3DP](https://arxiv.org/html/2505.07819v1) | 2025-05-13 | 同时检验深度层观测、跨层条件及粗细动作生成；2+1+2=5 | 标准完成 | 仅报告：缺少可将真机收益归于单一设计的对照 |
| [Memorization–Compression Cycles](https://arxiv.org/html/2505.08727v1) | 2025-05-14 | 分开测交叉熵和潜表示压缩代理梯度，提供压缩目标与泛化结合的对照；2+1+2=5 | 标准完成 | 仅报告：代理与有限规模实验尚不能定义一般预训练验收指标 |
| [UniSkill](https://arxiv.org/html/2505.08787v1) | 2025-05-14 | 分开预测视图间 skill 与执行端动作，检验无同场景配对示范时的迁移；2+2+2=6 | 标准完成 | 已有覆盖：MULTIMODAL-EMBODIED-VLA [Ch26 · 感知与本体接口](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#感知与本体接口先取得证据再交给动作消费者) |
| [KServe v0.15.1](https://github.com/kserve/kserve/releases/tag/v0.15.1) | 2025-05-15 | 分开 ModelCache 的 PVC/PV 生命周期与 InferenceService 回收，同时修正缓存匹配；2+2+3=7 | 深入完成 | 整合：PLATFORM-KSERVE [Ch61 · Control Plane](../../../../books/part-06-ai-infrastructure/61-kserve.md#control-plane-与-data-plane) |
| [Tests as Prompt](https://arxiv.org/html/2505.09027v1) | 2025-05-15 | 重要修订：同 WebApp1K 增加复合用例与测试后改比较，暴露输入规范与判据差异，不重复评分。 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66 · 测试意图与实际执行](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#测试意图实际执行与缺陷判决分层取证) |
| [PointArena](https://arxiv.org/html/2505.09990v1) | 2025-05-16 | 分别测点落区、指令型空间推理和人工偏好；2+1+2=5 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66 · 信息权限](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视觉状态与阶段干预要分开记录信息权限) |
| [The CoT Encyclopedia](https://arxiv.org/html/2505.10185v1) | 2025-05-16 | 从训练轨迹发现策略标签，按任务验证策略预测与提示干预；2+2+2=6 | 深入完成 | 仅报告：可见轨迹和带 oracle 的分析未证明内部机制或上线选择 |
| [MuToR](https://arxiv.org/html/2505.10518v1) | 2025-05-16 | 以共享权重的 register 位置和专用 mask 加入多 token 训练目标；2+1+2=5 | 标准完成 | 仅报告：训练的 offset 对照无法推出线上 speculative 加速 |
| [WorldPM](https://arxiv.org/html/2505.10527v1) | 2025-05-16 | 分别核偏好预训练的数据规模、来源迁移与风格重写，给出偏好泛化边界；2+2+2=6 | 深入完成 | 已有覆盖：TRAIN-RLHF [Ch31 · 偏好训练](../../../../books/part-04-training-system/31-rlhf.md) |
| [Beyond Aha](https://arxiv.org/html/2505.10554v1) | 2025-05-16 | 分别训练逻辑能力，再用相同续训日程比较参数合并所得起点；2+1+2=5 | 标准完成 | 仅报告：仍有合成数据、合并与总训练预算混杂 |
| [End-to-End Vision Tokenizer Tuning](https://arxiv.org/html/2505.10562v1) | 2025-05-16 | 联合更新视觉 tokenizer 与下游，用重建约束保住生成路径；2+2+2=6 | 标准完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24 · Latent 与 Token 版本](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#连续-latent-与离散-token-需要分别拥有版本) |

## 4. 证据与知识整合

### [INTELLECT-2](https://www.primeintellect.ai/blog/intellect-2-release)

05-11 [权重提交历史](https://huggingface.co/api/models/PrimeIntellect/INTELLECT-2/commits/main)与作者发布同日，[05-13 技术稿](https://arxiv.org/html/2505.07291v1) §§2.1–2.4、3.2、4 与 04-15 [开训预告](https://www.primeintellect.ai/blog/intellect-2)分属同一家族的不同事件。原页 Infrastructure／Recipe／Experiments 说明异步 rollout 先经验证才被 learner 接受，权重由独立树状分发通路更新。在作者的 FSDP2、vLLM、可验证数学／代码任务下比较 TARGET-SHORT／LONG 及 QwQ-32B，过滤与 clipping 同时变化。结果无法单归因于权重分发或两步陈旧，计算验证也不证明任务正确性。Ch33 已把行为策略版本与数据选择、校正方差分开。

### [Continuous Thought Machines](https://sakana.ai/ctm/)

Sakana 05-12 发布[技术展示](https://pub.sakana.ai/ctm/)与同日署名[作者技术稿](https://pub.sakana.ai/ctm/paper/ctm.pdf)，arXiv v1 独立日期判断见 §5。[v1](https://arxiv.org/html/2505.05522v1) §2.1–2.5／Fig1 以共同内部 tick 更新 preactivation，再让各神经元的小模型读取自身有限历史。跨时间配对同步统计生成读入 attention 的 query 和输出 logits。所用循环与异步硬件执行无关。§3 Figs2–3 有可早答样本和长尾，§4.3 外推到较大迷宫／更长路径变弱，§5 Fig10 显示受测 CIFAR-10 前向比 LSTM 慢约 2.4×。原件支持具体替代架构及实验边界。

### [vLLM NIXL connector](https://github.com/vllm-project/vllm/pull/17751)

05-12 主分支合并。PR Summary、v1 connector 与 xPyD 用例支持运行时握手、异步远端收发，数据面和接收端就绪分别承担职责。核文档、实现变化及准确性测试范围，仍需特定 backend、拓扑、资源和实际失败路径的验证。后续正式工件日期另账。Ch55 Handoff 状态机已表达数据验证完成后由接收端提交的原则。

### [MagiAttention v1.0.1](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.0.1)

原 release 及 [v1.0.0→1.0.1](https://github.com/SandAI-org/MagiAttention/compare/v1.0.0...v1.0.1)的 [#22](https://github.com/SandAI-org/MagiAttention/pull/22)让 Full Mask 的多个区域覆盖同一 query 行。partial 统计／输出需归并，同步、原子归约及初始化决定运行是否正确。release 另列 empty/idle rank、padding 和更高前向纠正精度。原测试覆盖已列的路径，未测任意 mask、dtype、硬件和网络。Ch36 已说清 LSE 数值口径、多 writer 的初始化／累加和 workspace 时序。

### [SGLang 0.4.6.post4](https://pypi.org/project/sglang/0.4.6.post4/)

05-13 wheel 对应 [post3→post4 的 52 个提交](https://github.com/sgl-project/sglang/compare/v0.4.6.post3...v0.4.6.post4)。[#6184](https://github.com/sgl-project/sglang/pull/6184)新增按请求 ID 的 abort 路径，等待队列中的请求可移除并回复，运行中的请求由 scheduler 标记并在输出逻辑发布终态，错误原因和 finished_output 分开。HTTP 接受取消无法证明显存已释放或多副本 exactly-once。Ch42 已描述各阶段响应与最后消费者，Ray 晚到副本和这里的 batch 终态是两种实现实例。

### [TensorRT-LLM 0.20.0rc2](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.20.0rc2)

05-13 release 与首份 PyPI sdist 同日。[#3145](https://github.com/NVIDIA/TensorRT-LLM/pull/3145)和 [#3764](https://github.com/NVIDIA/TensorRT-LLM/pull/3764)分别支持 PyTorch backend 的 logits 处理与去掉 import 时求值的默认 CUDA stream。W19 C++ runtime 的回调语义无法代替这两个后端变化。仅记录 RC 配置与初始化，未将版本说明作为通用兼容或生产性能证据。

### [Unified Continuous Generative Models](https://arxiv.org/html/2505.07447v1)

§3／Table1 分别约束 transport 与跨时刻一致性。§4 Tables2–4、Fig3 的 class-conditional ImageNet 对照里，改变 consistency 训练权重时，作者示例的最优采样点可由 2 步移到 16 步。autoencoder、分辨率和预算在许多跨方法比较中一起变化，NFE 不等设备延迟。Ch24 已把训练区间与运行时步数／误差分别验收。

### [MulDimIF](https://arxiv.org/html/2505.07591v1)

§3 把约束形式、类别、难度及冲突编为可执行校验。§4 Table2 在 greedy 比较下，轨迹能指出约束而回答仍会违反。§5 Fig3 检查以满足约束计数训练的 GRPO，并另测通用任务。模板漏项与 validator 偏差仍需回核，论文的注意力变化不证明唯一因果。Ch66 已讲按实际约束和判定权限设计执行验证。

### [IKEA adaptive search](https://arxiv.org/html/2505.07596v1)

§3 把内部可答与需查外证的信息状态写入奖励。§4 Table1 以 Qwen2.5 3B/7B base/instruct 同看答案 EM 和有效检索数，§5 Fig3／Table2 以 3B-Instruct 比较奖励项。保留检索成本和答案质量的具体取舍，知识边界标签和奖励都是代理。Ch76 已区分相关性、证据充足与出答决策。

### [MLE-Dojo](https://arxiv.org/html/2505.07782v1)

§§3–5 把验证、信息请求及代码执行放进迭代环境。Table2、Figs8–11 在 50 个评价任务、8 个模型上拆分 HumanRank、相对排名、动作和成本，末值不能描述同一种改进路径。公开任务暴露、预算、隐藏验证限制比较，不推断生产能力。Ch66 已保留终点、过程和运行裁判的分责。

### [Learning from Peers](https://arxiv.org/html/2505.07787v1)

§2 Figs1–3 人为注入短的错误开头观察恢复，再通过摘要和路由令推理路径中途交换上下文。§3 Table1 AIME/AIMO/GPQA 与 §4 Fig6 的有限近似同 token 对照支撑增量，§5 Fig9 表明较晚交换较少改变轨迹。人评仅抽样复核标签，通信 token、同步和共错仍付费。Ch82 的中间证据共享和去重复与此相符。

### [Continuous Visual Autoregression](https://arxiv.org/html/2505.07812v1)

§§3–5 Fig1、Table2 用 energy score 训练连续条件分布，由小型随机生成头输出 sample。数学上的 strictly proper 仍无法救下 α<1 的训练不稳，α=2 仅匹配均值同样严重退化。Fig2 单 A100 固定 64 个 AR 步，MAR 改扩散步，EAR 改尺寸；Fig3 连续与离散替代同时更换 tokenizer 和目标。Ch24 已让连续分布和离散码本分别承担版本及质量约定。

### [DanceGRPO](https://arxiv.org/html/2505.07818v1)

§2.2–2.3 用随机反向过程算转移 log-prob，再以同提示组的相对奖励更新。§3 Tables2–4 及 Fig4 分别比较提示匹配、噪声和时间步子采样，Fig1 加入匹配目标时 aesthetics 代理有退步。作者提示、模型和预算有限，best-of-N 另付采样开销。Ch33 已区分整条轨迹信用、逐步概率及 reward 代理。

### [H3DP](https://arxiv.org/html/2505.07819v1)

§3 Fig2 对 RGB-D 分深度层、建跨层条件并从粗到细生成动作。§4 Table1 测 44 个模拟任务，Fig4 在 Galaxea R1 四项任务每项/方法抽 20 个位置，Tables3–4 切分局部层数和特征改变。真实收益仍受设备、任务和组合设计限制，仅保留有限案例。

### [Memorization–Compression Cycles](https://arxiv.org/html/2505.08727v1)

§§2–4 以 MBE 表示内在熵代理，CE 和 MBE 梯度夹角在 Fig3 呈交替趋势。Table1 在所用 FineWeb validation 报 CE，Table2 另在冲突经验任务对比排列。相关及代理变化无法建立梯度驱动的唯一因果，不扩成通用预训练物理定律。

### [UniSkill](https://arxiv.org/html/2505.08787v1)

§3 Fig2 从前后帧抽象 skill，再预测其作用。动作策略另用机器人自己的示范训练。§4 Figs3–5 比较人/机器提示、桌面/厨房/LIBERO 上的表现，并单列组合及扰动。仍依赖目标本体数据，效果不是安全证明。Ch26 已分开视觉证据、动作消费者与控制层的职责。

### [KServe v0.15.1](https://github.com/kserve/kserve/releases/tag/v0.15.1)

[#4390](https://github.com/kserve/kserve/pull/4390)移除没有关联 InferenceService 时删除共享 PVC/PV 的控制器分支。原逻辑曾对 job namespace 例外。另读 [#4398](https://github.com/kserve/kserve/pull/4398)，URI 匹配后显式组须存在于 ModelCache，缺省才用首组。未匹配测试检查未注入缓存标签和注解，未执行 Kubernetes 挂载。Hugging Face runtime 的 V1 支持和后台初始化返工分别是 [#4368](https://github.com/kserve/kserve/pull/4368)和 [#4470](https://github.com/kserve/kserve/pull/4470)。Ch61 Control Plane 段落已写出独立缓存的留存／回收、节点核对和已经验证的加载回退，写后独立复核通过。

### [Tests as Prompt](https://arxiv.org/html/2505.09027v1)

同作者 [2409.05177 v1](https://arxiv.org/html/2409.05177v1) §§2–4 已有 WebApp1K 基准、构建失败和单／双错误分析。五月稿的 §3.6／Table8 新加了事后改动测试的 TLD 对照（例如在出样后调整 mock），因此抬高的 p@1 不能当作在同一固定 oracle 下的行为净改善。§4／Tables9–10 又组合两项既有功能、将输入测试由两项增到四项，原有条件与组合难度一并变化。保留可见合同与固定判题的区分及多特性失败例，不重复统计原 benchmark。Ch66 将可观察状态、oracle 和覆盖分开。

### [PointArena](https://arxiv.org/html/2505.09990v1)

§§3–4 分设 Point-Bench、Point-Battle 及与外部评价的比较。Fig2／Table1 的 Gemini-2.5-Flash CoT 变体在所测五类均低于默认，Fig6 的盲偏好又与静态成绩不构成同一量尺。这个定点反例收窄了只看题摘要时的“榜单/域评测”排除。点命中区域不保证可达、安全或后续执行。Ch66 已把阶段视觉状态、信息权限和一致判据分开。

### [The CoT Encyclopedia](https://arxiv.org/html/2505.10185v1)

§§3–5 Figs2–4 从轨迹生成候选标准、聚类和解释，再比较随机、任务级及题级提示。题级最优分析拥有额外的结果信息，人工回验有限，不把效果归因为访问模型内在推理。受测的两组安全代理也不构成部署保证，保留为标签与干预评估案例。

### [MuToR](https://arxiv.org/html/2505.10518v1)

§3 Figs1–3 用额外可学习 register、共享主干和针对性的可见性约束来预测多个 offset，避免目标词落在相应可见上下文。§4 Tables2–3 的 Gemma 2B 摘要和下游测试及 offset 消融带来训练对照，额外位置仍付训练成本。没有证据将该目标直接换为在线 speculative 性能。

### [WorldPM](https://arxiv.org/html/2505.10527v1)

§3 Figs1–4 比较数据来源、规模及风格改写，偏好迁移和标注来源的风格敏感性都不同。§4 Tables2–4 比较 7B/72B 初始化及作者 QwQ-32B 的 RL 设置。其偏好 scaling 严格依赖该训练和评价协议，adversarial/objective 观察不能充当 subjective 指标的 scaling 证据。规模、人群和偏好代理限制结论。Ch31 已拆开数据分布、偏好代理及真实目标；05-18 v2 的提交时间不提前计入 v1。

### [Beyond Aha](https://arxiv.org/html/2505.10554v1)

§§3–4 Fig2 和 Tables1–2 先单训演绎、归纳和溯因专家再合并，在 7B/32B 上对照续训设置。证据支持受到合并起点影响，不能隔离合成训练、合并与总预算，也不把定义的 meta-ability 名称当可迁移能力机制。留在报告案例。

### [End-to-End Vision Tokenizer Tuning](https://arxiv.org/html/2505.10562v1)

§3 为 tokenizer、解码器和下游自回归部分安排更新阶段与重建约束。§4 Tables2–4 分看理解、生成和冻结/更新，范围绑定所用表征、模型和数据；无法断言任意已训消费者均可无损移植。Ch24 已将编码身份和重建、生成质量分别验收。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言。仅在符合各条条件时定点重开。

- 混元按[已记录全源 Stop](../../../2026/weekly/2026-W01/README.md#5-缺口与下一步)。本窗没有执行页面、作者仓或其他渠道恢复。仅用户明确恢复授权后按原窗口进入。
- [Daily 实际状态](./_sources/DAILY_REUSE.md#按原-daily-的来源结果)中的受阻日保留原报告 §2／§5 的入口与恢复条件。机构历史目录缺口为 Anthropic 05-12/17、Google 05-14/16、Meta 05-12/16、Z.ai 全窗、Seed 05-16/17、Baidu 与 MiniMax 05-12～16。arXiv 的 05-12～16 历史分类结果只到各 Daily 的主题切片及本周具名恢复。需要这些机构的原日期分组目录、或覆盖缺段的官方公告，并从对应 Daily 来源回执重开，不能借目录上后来的或年份相似事件补齐。
- [SweRank](https://arxiv.org/abs/2505.07849v1) v1 05-09～14 BJT 跨 W19/W20。两 host 的 cs.SE recent/new 历史切片未命中可裁决公告，已知 05-14 ABS 捕获只是晚界。[MMLongBench](https://arxiv.org/abs/2505.10610v1)在 05-16～19 跨 W20/W21，cs.CV 有 13 个具名快照线索，取得 9 页局部结果未见原件，4 页 429 停止。[MetaSPO](https://arxiv.org/abs/2505.09666v1)的 05-15/16 区间无精确公告，作者仓及事后会议页不能确定首次全文。需要对应分类期次原公告含精确 ID/版本，或同期具日且完整的作者发布。回到 [PAPER_DELTA 的定点对账](./_sources/PAPER_DELTA.md#定点对账)仅重开受影响材料。
- [MiniMax-Speech](https://arxiv.org/abs/2505.07916v1) 的历史 Space 有 05-13 文件上传，05-14 独立 fork 才证得可见上界，DOI 也仍跨 05-13/14。05-15/16 官网以同一技术稿为引用；需要 05-13/14 的公众项目快照或精确公告。Sakana 05-12 作者原件独立支持本次 CTM 事件，arXiv [2505.05522v1](https://arxiv.org/abs/2505.05522v1)自己的 05-09～12 界暂不作首发证据，重开只需该 ID 所在最早 cs.LG 公告或同期完整作者链。
- [Ai2、Reflection、Thinking Machines、EverMind](./_sources/WEEKLY_ORG.md)的当前目录只支持实际有日期范围。Ai2 Research 相邻日期跨周但 Papers 缺日期索引，其他目录止于本窗后。按各行要求用同期官方历史技术目录或具日具名原文重开，不据现目录断言全无早期研究。
- [MLSys 2025 正式卷](https://proceedings.mlsys.org/paper_files/paper/2025)与 [2025 时间表](https://mlsys.org/Conferences/2025/Dates)不提供逐篇正式稿公示时间。已针对较相关论文核早稿及正式卷，5 月 12～15 会期、2 月 10 日通知、4 月 7 日 camera-ready 都不决定线上可得日。缺带日期的同届卷开放通知、指定正式稿的同期公开记录或实质版本差额；仅从[项目回执](./_sources/WEEKLY_PROJECTS.md#触发的专项入口)重开有关条目。
- [OpenReview](https://openreview.net/)沿 05-14、05-17 原日报具名入口及停止。CAT Merging 同题早稿时机和相关评审材料缺可复查全文；Comet 的 IEEE 程序也不确定实际正文时间。MxMoE 已由 05-13 日前审阅，但 W19 的精确 note 只能确定公开元数据时间，不能证明早期完整作者稿。只在直接具日公开原稿或可验证历史正文到达时重开具体归属，不绕验证页。

窗外交接分别按真实时间处理。W21 05-19 有 GuardReasoner-VL、Group Think、Follow the Path、Visual Planning、SuperCoder 和 NVIDIA NVLink Fusion，05-20 有 SageAttention3 的 arXiv 事件和 Orthogonal Residual Updates。SageAttention3 的早期实现若先于论文，按其实际公开工件独立判断。vLLM 0.9.0 精确可得工件为 W22 05-28。其余跨周上界见 [PAPER_DELTA](./_sources/PAPER_DELTA.md)。

## 6. 复核

复核者：`/root`（独立于本周报告作者）
结论：通过

核对完整自然日窗口、七份 Daily（147 条原始候选行）、48 行来源的主题或分页边界、24 个候选家族的具体日期、审阅与 Books 决定。逐项核对工程候选、重要修订及正文证据。对旧稿身份中的明确排除，按数据或垂直应用、现有框架组合、早稿重叠、题目协议和证据不足分层抽检了 12 个身份。其余明确排除未在本轮重读全文。另查原件中有安全或纠错信号的毒性筛选、TokenAdapt 管理员撤回、Tests as Prompt 早稿文本重叠和 PointArena 同模型 CoT 条件。MiMo 05-13 精确 v1 与 W19 05-08 PDF 的全文抽取和 Figure 5 同页渲染核验，确认已有修订覆盖。vLLM 的 0.9.0 页面时间与当前工件差异按标签、资产及分发日期纠正。本窗保留项的恢复范围见 §5。

对 Ch61 的 KServe 整合，写前复核 #4390、#4398 的实际差分，写后核对 Control Plane 的唯一新增段及原有索引。保留范围为共享缓存回收触发条件、节点组的接入匹配与实际挂载另验。格式和一致性校验、19 个日期边界测试、143 个报告校验测试、81 个本地链接与锚点检查、工作树和暂存区空白检查全部通过。
