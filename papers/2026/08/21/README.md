# Daily Research — 2026-08-21

**规范：** V3
**窗口：** 2026-08-20T09:00:00+08:00 ～ 2026-08-21T09:00:00+08:00
**窗口说明：** 按 2026-11-21 恢复的既有 Daily 增量补查授权，原 09:00 滚动窗口及有效候选、评分、日期和证据不改；新增材料按前一完整北京时间自然日归档。
**补充窗口：** 2026-08-20 ～ 2026-08-20
**冻结候选日期：** [补查前原档](../_sources/daily-20260821/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T20:20:13+08:00

## 1. 结论

原 09:00 滚动窗保留 20 个材料家族及 11 项 Books 整合、8 项已有覆盖、1 项仅报告；原公告范围、勘误与独立复核见[补查前原档](../_sources/daily-20260821/baseline-before-supplement-20261121.md)。本次另核北京时间 08-20 自然日：发现并审阅 21 个新增家族（18 篇 arXiv v1、2 项官方评估/发布说明、1 项推理后端发行），不将 08-20 日报已收条目移入。新增的 8 项深入审阅、13 项标准审阅均有处置：1 项已整合至 Ch25，其余只保留日报证据；独立终审通过，外部保留项见 §5。

最直接的设计修正是：能从 world-model latent 读出任务状态，不等于 MPC 所用代价能排对候选；用同一起点和候选分别比较随机、中期、elite 排序，不能用全局表现替代临近提交时的区分。训练方面，OPSD 的正确参考须同无参考／错配参考比较，技能选择信用也不应被长轨迹终局信号稀释。部署方面，llama.cpp 的修复只证明特定 OpenCL MoE prefill 路径的重复稳定性；OpenAI 的隐私保护仍是试点契约；Meta 的交付物偏好评估不等于可交付性认证。腾讯混元动态 Research 和两项 arXiv 日期保留项不用于“无遗漏”断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 索引](https://openai.com/research/index/)与[官方 RSS](https://openai.com/news/rss.xml)；按北京时间切出 3 个条目；Private Safety Processing 试点入选，其余两项非机制 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)页面中可访问的日期目录与当日定向补检；最近命中为 08-12、08-26 等，不是本窗 | 已检查 | 无 |
| SRC-GOOGLE-AI | [DeepMind 研究/新闻](https://deepmind.google/research/)、[Google Research Publications](https://research.google/pubs/)和[日期列表](https://research.google/blog/?hl=en_GB&m=1&version=v1)；相关可见条目跨过 08-20，08-21 游戏研究与 place 文章在窗外 | 已检查 | 无 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)定向找到 08-20 Muse Spark 1.2 新评估，核原公告、方法报告及公开 WildArtifactBench 子集；只纳评价事件，不重计 08-05 模型 | 已检查 | 无 |
| SRC-QWEN | [旧目录](https://qwenlm.github.io/)迁移后，交叉核[官方 Cloud 日期清单](https://docs.qwencloud.com/changelog/models) 08-19 至 08-24、3.8 官方稿与 27B card；不把 08-19 上架或旧制品更新当 08-20 机制 | 已检查 | 无 |
| SRC-DEEPSEEK | [Research & News](https://www.deepseek.com/en/news/)及[API 更新](https://api-docs.deepseek.com/updates/)；08-13 Pro、08-21 Vision-Exp 定点夹住本窗 | 已检查 | 无 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)、[组织研究入口](https://github.com/MoonshotAI)及[Kimi Code 更新](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html)当日定向检索；既有 K3 与 08-19 第三方上架未重计 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 该动态 Research 入口已由平台明确停止，按本次约束不复访、不绕行 | 受阻 | 目标自然日的 Research 目录未恢复，不能判零 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)及[模型更新](https://docs.z.ai/release-notes/new-released)区分 08-26 GLM-5.3-Flash 正式发布与 [Ox Alpha 匿名预览](https://openrouter.ai/stealth/ox-alpha)，后者没有本窗技术正文 | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | [Research Blog](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)首 20 条到 08-06、[官方组织](https://github.com/ByteDance-Seed)；08-18 与 08-26 目录日期非本窗 | 已检查 | 无 |
| SRC-BAIDU-ERNIE | [技术研究日期列表](https://ernie.baidu.com/zh/research/)及[官方制品发布](https://github.com/PaddlePaddle/ERNIE/releases)；可见窗口附近无新增主线技术事件 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [Research/模型目录](https://mimo.xiaomi.com/)和[官方组织](https://github.com/XiaomiMiMo)，对 08-20 多模态、推理及训练主题定向补检，未形成当窗候选 | 已检查 | 无 |
| SRC-MINIMAX | [技术博文](https://www.minimax.io/blog)、[中文技术列表](https://www.minimax.cn/blog)、[官方发布索引](https://ir.minimax.io/news-events/new-releases)及[Agent Tech Blog](https://agent.minimax.io/docs/techblog)；08-13 Music 3.0 为窗外，08-26 财报非机制 | 已检查 | 无 |
| SRC-ARXIV | 按六主题与同义词搜题摘、以 12 类的有限月页标题补漏，用 exact-v1 和 DOI 联合核时；18 项入选、原 08-20 exact 重叠不重列。[查询与原字段](../_sources/daily-20260821/DISCOVERY_20261121.md) | 受阻 | HB-SJD 和 TokenPowerSandbox 已找到正文，但现有日期区间跨出本窗，未作候选 |
| SRC-LLAMA-CPP | 触发 b10524 的 OpenCL MoE 可复现性修复，查拟采用的实现／直接对照；同时核 b10505，仅为可选目录展示变化 | 已检查 | 无 |
| 补检：[DataCite](https://api.datacite.org/) | 六主题与三组同义词日期定向查询，均第 1 页完；直接回 arXiv 核 exact-v1，登记只作日期上界 | 已检查 | 无 |

无其他按需来源触发；未扫描每周来源。原来源覆盖与原验收的含义不扩张到补充窗口。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Evaluation Context Protocol](https://arxiv.org/html/2608.19263v1) | 2026-08-21T08:00:00+08:00 ～ 2026-08-21T09:00:00+08:00 | 以 portable context contract 绑定 Agent evaluation 的环境、trace 与版本；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [HyperCut](https://arxiv.org/html/2608.19296v1) | 2026-08-21T08:00:00+08:00 ～ 2026-08-21T09:00:00+08:00 | inter-layer DSE 先用可证明 bound 剪掉不可行 schedule；2 + 3 + 2 = 7 | 深入完成 | 整合：INFER-TENSORRT-LLM，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Outcome Monitors](https://arxiv.org/html/2608.19303v1) | 2026-08-21T08:00:00+08:00 ～ 2026-08-21T09:00:00+08:00 | 对格式合法但语义失败的 tool result 发可恢复 receipt；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：AGENT-TOOL-CALLING，[Ch78](../../../../books/part-07-agent/78-tool-calling.md) |
| [HYDRA Chiplet DSE](https://arxiv.org/html/2608.19395v1) | 2026-08-21T08:00:00+08:00 ～ 2026-08-21T09:00:00+08:00 | 联合 chiplet composition、placement、bandwidth、batching 与 runtime policy；2 + 2 + 2 = 6 | 标准完成 | 仅报告：DSE 模型尚非可部署硬件证据 |
| [Beyond Imitation](https://arxiv.org/html/2608.19408v1) | 2026-08-21T08:00:00+08:00 ～ 2026-08-21T09:00:00+08:00 | 以 reasoning-progress filter 约束 teacher reward；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：TRAIN-GRPO，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [The Lazy Pod That Lies](https://arxiv.org/html/2608.19412v1) | 2026-08-21T08:00:00+08:00 ～ 2026-08-21T09:00:00+08:00 | lazy image pull 将启动成本后移并引入运行中 cache exhaustion；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：PLATFORM-KSERVE，[Ch61](../../../../books/part-06-ai-infrastructure/61-kserve.md) |
| [Remember, Verify, or Ask?](https://arxiv.org/html/2608.19564v1) | 2026-08-21T08:00:00+08:00 ～ 2026-08-21T09:00:00+08:00 | 将 memory update 分成 persist/use-once/reverify/clarify 四种 action；3 + 2 + 3 = 8 | 深入完成 | 整合：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md) |
| [FleetSieve](https://arxiv.org/html/2608.19659v1) | 2026-08-21T08:00:00+08:00 ～ 2026-08-21T09:00:00+08:00 | profiling 只测会改变 resource-coupled SLO allocation 的配置；3 + 3 + 3 = 9 | 深入完成 | 整合：INFER-SCHEDULING，[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [ReCache](https://arxiv.org/html/2608.19662v1) | 2026-08-21T08:00:00+08:00 ～ 2026-08-21T09:00:00+08:00 | tool/skill schema 变为 composition-invariant resource KV blocks；3 + 3 + 2 = 8 | 深入完成 | 整合：INFER-KV-CACHE，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [CacheRoute](https://arxiv.org/html/2608.19677v1) | 2026-08-21T08:00:00+08:00 ～ 2026-08-21T09:00:00+08:00 | 周期计划平衡 prefix affinity 与 server load skew；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：INFER-DYNAMO，[Ch52](../../../../books/part-05-inference-system/52-dynamo.md) |
| [SafeBranch](https://arxiv.org/html/2608.19729v1) | 2026-08-21T08:00:00+08:00 ～ 2026-08-21T09:00:00+08:00 | same-state branch pair 分离 embodied safety 与 task success；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：MULTIMODAL-EMBODIED-VLA，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Thinkingbox](https://arxiv.org/html/2608.19741v1) | 2026-08-21T08:00:00+08:00 ～ 2026-08-21T09:00:00+08:00 | 评价 terminal backend state、依赖工具与 collateral effects，而非单次成功；3 + 3 + 2 = 8 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [FlashPrefill V2](https://arxiv.org/html/2608.19758v1) | 2026-08-21T08:00:00+08:00 ～ 2026-08-21T09:00:00+08:00 | sparse prefill 补齐 FP8、paged KV 与 continuous batching；3 + 3 + 2 = 8 | 深入完成 | 整合：INFER-PREFILL，[Ch43](../../../../books/part-05-inference-system/43-prefill.md) |
| [Credit Without Ground Truth](https://arxiv.org/html/2608.19760v1) | 2026-08-21T08:00:00+08:00 ～ 2026-08-21T09:00:00+08:00 | executed replay 显示常用 step credit 未优于匹配边际的 shuffled control；3 + 2 + 3 = 8 | 深入完成 | 整合：TRAIN-GRPO，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [PolicyGuide](https://arxiv.org/html/2608.19861v1) | 2026-08-21T08:00:00+08:00 ～ 2026-08-21T09:00:00+08:00 | policy 编译为持久图，在 user-turn boundary 主动校验进度与遗漏步骤；3 + 3 + 3 = 9 | 深入完成 | 整合：AGENT-WORKFLOW，[Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [EnvHarness](https://arxiv.org/html/2608.19880v1) | 2026-08-21T08:00:00+08:00 ～ 2026-08-21T09:00:00+08:00 | 以 programmable wrapper 改变静态环境难度而不修改底层逻辑；2 + 3 + 2 = 7 | 深入完成 | 整合：TRAIN-GRPO，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Manifold Drift in Flow Preference Optimization](https://arxiv.org/html/2608.20011v1) | 2026-08-21T08:00:00+08:00 ～ 2026-08-21T09:00:00+08:00 | preference update 的法向位移会把 flow 终点推离 pretrained manifold；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：TRAIN-DPO，[Ch34](../../../../books/part-04-training-system/34-dpo.md) |
| [MidTool](https://arxiv.org/html/2608.20314v1) | 2026-08-21T08:00:00+08:00 ～ 2026-08-21T09:00:00+08:00 | mid-training 数据显式覆盖 affordance、arguments、workflow 与 recovery；2 + 3 + 2 = 7 | 深入完成 | 整合：TRAIN-PRETRAINING，[Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [Pandora's AI Model Routing Box](https://arxiv.org/html/2608.20316v1) | 2026-08-21T08:00:00+08:00 ～ 2026-08-21T09:00:00+08:00 | 将 specialist value estimate 的成本纳入 routing search；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：INFER-SCHEDULING，[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [Inducing Task Models from Computer-Use Traces](https://arxiv.org/html/2608.20319v1) | 2026-08-21T08:00:00+08:00 ～ 2026-08-21T09:00:00+08:00 | 从交错低层 events 恢复可审计、可复用的 symbolic task model；2 + 2 + 3 = 7 | 深入完成 | 整合：AGENT-WORKFLOW，[Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [Rethinking Privileged Information in On-Policy Self-Distillation](https://arxiv.org/html/2608.18271v1) | 2026-08-20 | 无参考与错配参考的对照打破 OPSD 收益等于特权信息转移的归因；3 + 2 + 2 = 7 | 深入完成 | 仅报告：强反证限于同族师生和指定训练协议 |
| [Governance Records as Supervision](https://arxiv.org/html/2608.18324v1) | 2026-08-20 | 固定候选与 SFT 配方比较不同 target admission，后续独立种子限制归因；2 + 2 + 2 = 6 | 深入完成 | 仅报告：选择收益未跨训练种子复现 |
| [Programmable Distributions of Semantics-Preserving Variants for Evaluating Code Agents](https://arxiv.org/html/2608.18389v1) | 2026-08-20 | 在行为等价变体中以配对重复运行分离外围代码扰动和随机性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定 54 个问题，不建立通用评估排名 |
| [What Does Attention Transfer Transfer?](https://arxiv.org/html/2608.18399v1) | 2026-08-20 | 完整训练日程与直接结构干预推翻只从早停鲁棒性差判断注意力迁移失败；3 + 1 + 2 = 6 | 深入完成 | 仅报告：单小规模路径、稀疏种子与干预方向限制 |
| [Role-Conditioned Sub-Token Routing for Efficient Vision-Language-Action Policies](https://arxiv.org/html/2608.18410v1) | 2026-08-20 | 同视觉 KV 预算下比较保留 token 数和缩减其 value 组的不同效用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只验证同 VLA/LIBERO 的逻辑压缩与成功率 |
| [More Context, Same Budget](https://arxiv.org/html/2608.18448v1) | 2026-08-20 | 双预算配对及图随机对照隔离关系分配对完整证据召回的影响；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限冻结检索集合，非 QA 或端到端成本 |
| [MissDiag](https://arxiv.org/html/2608.18489v1) | 2026-08-20 | 同问答与同删除预算下分开证据类型和评分协议对 KG-RAG 降级的影响；2 + 2 + 2 = 6 | 标准完成 | 仅报告：图已提供且依赖特定度量，不外推任意检索 |
| [DART-SD](https://arxiv.org/html/2608.18524v1) | 2026-08-20 | 用成功可达区的边界选恢复参考，仅在修正后缀上施加蒸馏损失；2 + 2 + 2 = 6 | 标准完成 | 仅报告：状态投影和参考覆盖未证明真可达 |
| [Compress and Forget](https://arxiv.org/html/2608.18578v1) | 2026-08-20 | 定点覆写测试发现 INT4 在语义分支劣化、数字控制不呈同方向；2 + 2 + 2 = 6 | 标准完成 | 仅报告：bitsandbytes 与受测任务切片，不改通用量化结论 |
| [VA-Judger](https://arxiv.org/html/2608.18607v1) | 2026-08-20 | 人选联合音视频与分维指标的排序可能不同，用独立生成器划分和人工对照检查；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单生成器后训练与有限人评，不认证 reward |
| [Reinforced Planning with Latent World Models](https://arxiv.org/html/2608.18669v1) | 2026-08-20 | 把手写更新器换成离线学习、部署仍迭代想象的 plan optimizer；2 + 2 + 2 = 6 | 标准完成 | 仅报告：规划估计与模型幻象仍依赖测得环境 |
| [Decision-Metric Alignment in Latent World Models](https://arxiv.org/html/2608.18746v1) | 2026-08-20 | 以同一组候选的计划阶段排序以及误差/差额条件区分能读出状态与能正确规划；3 + 2 + 2 = 7 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [SkillGate](https://arxiv.org/html/2608.18852v1) | 2026-08-20 | outcome 与 skill 选择用不同 token 支持与信用，实测同预算长轨迹对照；3 + 2 + 2 = 7 | 深入完成 | 仅报告：已知唯一 oracle skill 的任务、单训练种子 |
| [GS-VLA](https://arxiv.org/html/2608.19066v1) | 2026-08-20 | 受限视角变化可前置小型观测适配器，而不改冻结 VLA 权重；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仅本体固定的仿真视角扰动 |
| [What is Missing from AI Post-Training AI](https://arxiv.org/html/2608.19072v1) | 2026-08-20 | 区分执行改良与策略重开，匹配资源下对经验、前置指导和推理增量分测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定训练任务与 scaffold，未证策略冻结普遍规律 |
| [Open-MOPD](https://arxiv.org/html/2608.19098v1) | 2026-08-20 | 固定 oracle 路由后把多教师失衡分到账于 token 份额、学习进度与 stale reward；2 + 2 + 2 = 6 | 标准完成 | 仅报告：三域、单底座及 oracle 分工 |
| [Learned, Then Lost](https://arxiv.org/html/2608.19168v1) | 2026-08-20 | 逐 seed 同批反事实分开一次暴露的短期学习、最终检测限和参数位移；3 + 2 + 2 = 7 | 深入完成 | 仅报告：一处预训练干预、单模型尺度，不是遗忘保证 |
| [Beyond Teacher Likelihood](https://arxiv.org/html/2608.19181v1) | 2026-08-20 | 用组内验证器与教师偏好差修正信用，并用直接加 reward 与均匀分配作对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 verifier/任务族，非通用 credit |
| [Offering Zero Data Retention for frontier models](https://openai.com/index/offering-zero-data-retention-for-frontier-models/) | 2026-08-20 | 试点把跨交互风险信号与供应商人工读取正文解耦；2 + 2 + 2 = 6 | 深入完成 | 仅报告：试点承诺，无当日部署技术白皮书或独立保证 |
| [The Multimodal Intelligence of Muse Spark 1.2](https://research.meta.ai/blog/multimodal-intelligence-of-muse-spark-1-2) | 2026-08-20 | 可执行任务交付物做配对人工与 Agent judge，扩展到无唯一标准答案的评价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：公开 10 任务预览与有限协议，不证明实际合格 |
| [llama.cpp b10524](https://github.com/ggml-org/llama.cpp/releases/tag/b10524) | 2026-08-20 | OpenCL MoE ragged prefill 修正同输入路由的 scatter 排序不稳定；2 + 2 + 2 = 6 | 深入完成 | 仅报告：同一后端发行的正确性修复，非跨后端等价 |

## 4. 证据与知识整合

### [Evaluation Context Protocol](https://arxiv.org/html/2608.19263v1)

ECP 建议把 environment、tools、model、policy、trace 与 scorer 作为可移植上下文；论文偏协议提案，未证明互操作实现。Ch66 已要求冻结 evaluation artifact 与运行环境，已有覆盖。

### [HyperCut](https://arxiv.org/html/2608.19296v1)

directed hypergraph 表示跨层资源与依赖，以 coarse bound 在昂贵 intra-layer scheduling 前剪枝。**已整合：** Ch49 将 DSE 分为 feasibility bound 与 exact schedule 两阶段；早筛只能证明不值得继续，不能替代最终编译/测量。

### [Outcome Monitors](https://arxiv.org/html/2608.19303v1)

monitor 对结构合法但违反 outcome contract 的结果保留原值并发 nonbinding recovery receipt；它不执行恢复。Ch78 已写明 post-tool semantic validation、receipt 与 recovery ownership。

### [HYDRA Chiplet DSE](https://arxiv.org/html/2608.19395v1)

framework 联合 chiplet composition、placement、bandwidth、batch 与 routing policy；结果主要来自设计空间模型，不能当作量产硬件证明，故仅报告。

### [Beyond Imitation](https://arxiv.org/html/2608.19408v1)

独立 progress rank 过滤与 teacher output 相似却不推进推理的 token reward；其判断器仍可能偏置。Ch33 已将 teacher signal、environment outcome 与 process evidence 分权。

### [The Lazy Pod That Lies](https://arxiv.org/html/2608.19412v1)

KServe 上 lazy mount 缩短 first prediction，但完整读取更慢且可能在运行中耗尽 cache。Ch61 已将 mount-ready、model-readable、resident 与 steady-state 分开，已有覆盖。

### [Remember, Verify, or Ask?](https://arxiv.org/html/2608.19564v1)

140 primary cases 将 interaction-derived fact 的动作分为 persist、current-only、reverify、clarify。**已整合：** Ch77 的 commit gate 不只判断真假，还判断 durability 和用户授权；不确定时保留 session state 或追问。

### [FleetSieve](https://arxiv.org/html/2608.19659v1)

profiling 比较 conservative/optimistic fleet allocation，只继续测量会缩小决策 gap 的 TP/replica 配置。**已整合：** Ch56 把 profiling 作为 sequential decision；停止条件绑定 SLO/resource allocation 稳定，而非遍历完整网格。

### [ReCache](https://arxiv.org/html/2608.19662v1)

resource-local positions 与 resource-wise attention 产生可跨顺序组合的 tool/skill KV blocks，再按 layer/head route 和字段裁剪。**已整合：** Ch45 增加 composition-invariant cache branch；换取 cross-resource interaction 限制，identity 必须含 schema/version/position policy。

### [CacheRoute](https://arxiv.org/html/2608.19677v1)

周期计划把热 prefix 放入稳定 warm set，并在 affinity 与 expected load 间选择目标；60 H100 结果受 workload 限制。Ch52 已完整承载 warm-set、shadow replay 与 fallback。

### [SafeBranch](https://arxiv.org/html/2608.19729v1)

从同一 safety-critical state 配对原 action 与安全替代，避免任意轨迹差异污染信号。Ch26 已保留 simulator rollback、单 seed 与物理不可逆边界。

### [Thinkingbox](https://arxiv.org/html/2608.19741v1)

sandbox 保存完整 MCP trace，并以 terminal backend state、policy steps 与 collateral effects 验收。**已整合：** Ch66 将一次 success 扩展为 repeat reliability + final state + side-effect contract。

### [FlashPrefill V2](https://arxiv.org/html/2608.19758v1)

V2 在稀疏 pattern 上增加 mean correction，并补 FP8、paged KV 与 continuous batching。**已整合：** Ch43 区分算法 sparsity 与 production path；index/discovery、layout、precision、batch compatibility 和 fallback 缺一不可。

### [Credit Without Ground Truth](https://arxiv.org/html/2608.19760v1)

ALFWorld executed replay 估计 step contribution；judge/logprob/confidence 在可靠性修正后未显示稳定增量。**已整合：** Ch33 要求 credit signal 与 marginal-matched shuffled control 比较，step correctness 不等同 counterfactual contribution。

### [PolicyGuide](https://arxiv.org/html/2608.19861v1)

policy 编译为 workflow graph，verifier 在每个 user turn 依据 persisted state 指出禁止动作和遗漏前置。**已整合：** Ch81 将 policy compliance 变为 graph state，不由 action-local guard 独自承担。

### [EnvHarness](https://arxiv.org/html/2608.19880v1)

wrapper 通过标准接口改变 static environment 的任务、扰动与反馈，同时保留底层逻辑。**已整合：** Ch33 分离 base environment identity 与 harness transformation；训练/评价必须记录两者及 verifier。

### [Manifold Drift in Flow Preference Optimization](https://arxiv.org/html/2608.20011v1)

理论指出 preference displacement 的 normal component 会离开 pretrained support，并以 temperature anchor 缓解；仅覆盖 flow matching。Ch34 已写明 preference optimization 的 support drift 与 anchoring，已有覆盖。

### [MidTool](https://arxiv.org/html/2608.20314v1)

数据管线把 web/PDF/code 与真实 API、MCP skill、document workflow 合成 affordance、argument 和 recovery supervision。**已整合：** Ch28 将 tool use 作为 mid-training capability，而非只在 SFT 学格式；数据 contamination 与 executable verification 必须单列。

### [Pandora's AI Model Routing Box](https://arxiv.org/html/2608.20316v1)

formalization 把 specialist value 与获得该 estimate 的 inspection cost 一并优化；Gaussian assumption 限制实际部署。Ch56 已覆盖 staged estimator、routing cost 与 stop decision。

### [Inducing Task Models from Computer-Use Traces](https://arxiv.org/html/2608.20319v1)

TMI 从 interleaved screenshots/actions 恢复 task boundary、state 和 reusable symbolic process。**已整合：** Ch81 区分 observed trace 与 induced workflow；后者必须带 provenance、confidence 和人工/执行验证，不能直接获得执行权。

### [Rethinking Privileged Information in On-Policy Self-Distillation](https://arxiv.org/html/2608.18271v1)

精确 v1 §§3–5、表 1 与图 2–4：固定学生为 Qwen3 非思考模式，分别改变教师思考模式和参考；思考教师对有／无参考，非思考教师对正确／错题参考。另固定学生已生成的前缀，用另一题的教师分布作负对照，并以三种题对重配及 bootstrap 检查。同族教师的非问题特异方向可重现大部分表观对齐；正确参考有时不益，错配在部分数学测项还更好。教师模式组的长度与裁剪不同，不把跨组差额单归因于开关；这些反证不能证明参考从未传递信息，也不能证明剩余收益必然是能力“复原”。

### [Governance Records as Supervision](https://arxiv.org/html/2608.18324v1)

精确 v1 §§3.6、4.2–4.3、6：固定 52 个候选、24 个目标、同初始模型、配方与一个训练种子时，80 个 PlanBench 保留题中 Qwen3-14B 的同 checkpoint 低成本学生由 1 升至 57 个 VAL 通过；配对 interface-cure 门未过。在另一固定 160 题对照中，schema-only、盲选与 VAL 选择分别 55、69、102 个通过，不能用单种子替代方法可靠性。[后续 v2 反证](https://arxiv.org/html/2608.18324v2)复用固定目标在八个训练种子上复现主要 Self-24 增益，但 VAL 对模型盲选是两正、一反、五不可检出，对 schema-only 也未过预注册种子门。只保留验证器对入选目标的可审计资格与有限的能力固化，不采用下游选择收益普遍改善；v2 不是本窗新候选。

### [Programmable Distributions of Semantics-Preserving Variants for Evaluating Code Agents](https://arxiv.org/html/2608.18389v1)

精确 v1 的 Experiments/RQ1：在 SWE-bench Verified 28 题、Pro 26 题上，固定问题与功能、配对采样 benign 变体和重复的原版运行。四模型交叉 mini-SWE agent 和 OpenCode，16 个配置中仅 6 个出现统计可见下降，最重平均下降 6.7 个百分点；模型强弱次序会随 scaffold 与 suite 改变。区间固定在抽到的问题集合，尾部少量题贡献大，不能推导生产总体诊断或任何攻击有效性；后来 v2 的额外语言设计不是本窗证据。

### [What Does Attention Transfer Transfer?](https://arxiv.org/html/2608.18399v1)

精确 v1 的 Study Design、完整日程重跑、表 6／图 8 及分套件结果：单一 MAE 教师、ImageNet-100 ViT-S、三训练种子及预注册停止规则；完成日程后两种子的差低于预设门限，不等于同效。沿单方向改变约一半条件间的 cross-row redundancy，在两种匹配准确率方法下未检测到对应鲁棒性变化。ImageNet-A 仍由微调领先所有种子，其他套件有反向切片。支持先排日程与选择混杂；不证明全部 attention 成分无效或剩余差来自特征的唯一因果。

### [Role-Conditioned Sub-Token Routing for Efficient Vision-Language-Action Policies](https://arxiv.org/html/2608.18410v1)

精确 v1 §§3–4，表 1–2：在保留 token 内投影 value，再按 token、语言与 latent role 选择组；同 LoRA 和视觉 KV 上限的已训练 token-only 对照之上，OpenVLA-OFT-7B / LIBERO 四套、每任务 50 个仿真试验有 33/36 个配置较好，三个反侧不能省略。去掉角色和正交基的比较同时变两者，不能独占归因。图文共压可把逻辑前缀 KV 降至原来的 9.2–11.3%，长回合对语言压缩更敏感；不把逻辑体积当实测 HBM、延迟或真机控制保证。

### [More Context, Same Budget](https://arxiv.org/html/2608.18448v1)

精确 v1 §§3–4：同一 frozen ranking 下，两组匹配对象数和 token 上限，关系组用部分预算扩种子邻接。在 HotpotQA FullWiki 的 7,405 个开发集问题中完整证据召回配对增加约 23.8 个百分点、192 题反退；bridge 切片贡献最大，comparison 未过实用门限。真实邻接胜过随机及保度重排只针对预设诊断人口。不等同每题实际花费、QA 正确率、构图/运行成本或所有问题都变好。

### [MissDiag](https://arxiv.org/html/2608.18489v1)

精确 v1 的 Typed Missingness Operators、Severity-Controlled Missingness 与实验段：对已给局部关系图、固定问题和黄金答案，以同删除预算分别处理随机、源邻接、关系族和答案邻接。对照结构下，丢答案邻接证据受损最大，而源上下文切片有中性或反向；换语义匹配评分改变绝对分数但不抹掉主分型。答案邻接操作依赖可标注答案实体，缺失预算不是随机自然缺失，结论不等价于线上把任何无关节点删掉。

### [DART-SD](https://arxiv.org/html/2608.18524v1)

精确 v1 的方法、表 1/6：把工具执行日志投影为累计交互状态；越出经验成功区后用教师正反参考和原学生前缀生成恢复续写，修正损失只落在续写，前缀仍是条件，不照抄其他轨迹的状态。Qwen3-4B/8B 在 FTRL 训练，比较同任务来源的整轨迹蒸馏/RL 及组件删减，外测使用各 benchmark 自身指标。图只含现有教／学轨迹，未被投影不是真不可达，也未测通用执行安全或可重用的成本上界。

### [Compress and Forget](https://arxiv.org/html/2608.18578v1)

精确 v1 §§3–4，图 2/4/6、表 2/3/5、lm_head 消融：固定覆写任务，在 Qwen2.5-7B、Mistral-7B、Phi-3.5-mini 上配对 FP16、INT8、bitsandbytes NF4。高干扰 Qwen 语义切片 81.0%→68.3%，总体均值稀释 cliff；数字切片的量化×干扰项反向，INT8 的配对小损失也不在三个模型上一致。同键旧值侵入与仅换回输出投影的实验将现象约束到量化 backbone，不定位具体内部机制，不外推 KV 量化或任意量化库。v2 作者说明只改署名格式。

### [VA-Judger](https://arxiv.org/html/2608.18607v1)

精确 v1 表 1–2、图 4：Qwen3-Omni 系评估器分别对比单指标、同模型不同监督阶段；1,150 对分为 easy、同生成器和未见生成器，未解析计错。另在 JavisBench 200 个抽取 prompts 上，20 位受试者比较 LTX-2 原版、独立专家指标优化版与联合奖励版的三份产物。人偏好与部分分指标不同，不能解释为每一步 CoT 或分维 GRPO 的独立因果，更不能认证开放式视频的 reward 安全或任意生成器。只采 v1；后续代码与版本未倒填。

### [Reinforced Planning with Latent World Models](https://arxiv.org/html/2608.18669v1)

精确 v1 §§4–7/附录 B–C：用离线数据学目标 critic，再通过想象 rollout 训练迭代动作序列更新器，部署仍消耗世界模型。TwoRoom、Reacher、OGBench Cube 仿真比较两条 backbone 与 CEM 等；Cube 的错误接触幻象并未因搜索更强而消失，Dyna 分支采环境执行反馈、微调模型再重训 planner，因此不是零环境数据。§5 的 open-loop 表述与附录 C 的 receding-horizon 对照表述不直接等同；不据其宣称控制协议普遍等价。速度仅对应 Cube、fp32、单 H200、指定并发与输入 latent 到 plan 的测量，不含整个控制链与训练。

### [Decision-Metric Alignment in Latent World Models](https://arxiv.org/html/2608.18746v1)

精确 v1 §§2–5、附录 D–F：同一起点、目标、候选分别由模型和环境计代价；把全局随机 Plan–Real 与 CEM 的随机／中期／elite 分开。给定同一正尺度对齐，真实两候选代价差严格大于两边误差界之和只是充分条件，界无法认证不是发现反序。PushT 探针接近时控制表现仍不同；近端 elite 普遍低相关，局部界偏松；辅助动作头在部分受测对照改善全局排序，不能断言近端几何或辅助头逐项因果，四仿真也不能证明真实安全。**已整合并做实际写后复核：** Ch25 “Planning：怎样消费 imagined rollout”中承接 MPC/CEM 定义的单段及章尾来源；Ch79 保持搜索算法 owner，Ch26 保持真实行动审批边界。

### [SkillGate](https://arxiv.org/html/2608.18852v1)

精确 v1 §§3–4.6、表 1–3 与图 5：在固定 16 个技能的候选表中显式区分终局结果与 skill identity token 信用。Qwen3.5-9B 从同 SFT、491 个训练任务、8 rollout/题、相同优化器超参数与 100 步起跑；outcome-only 的 12,800 条轨迹离线分层复核信用稀释和错号。280-trial 评价中的逐任务 bootstrap 支持 trial 平均，对 pass@4 未过，训练本身仅每臂一次；明确已知唯一正确 skill 是监督假设，不把匹配题组的正确读差解释为真实因果或任意多技能目录收益。

### [GS-VLA](https://arxiv.org/html/2608.19066v1)

精确 v1 的 Locality、表 1 及 per-cell 对照：在固定相机参考和局部扰动假设下，前置约 4M 的 Gaussian canonicalizer 重建原政策可消费的视角；同一冻结 checkpoint 覆盖多个 VLA、LIBERO suite 与扰动规模，并与无遮蔽防护或已测 depth-warp 对照。不同 policy 的 action chunk 不相同，不直接比绝对成功率；且训练对特定参考视角，超出扰动范围、遮挡几何或真机感知噪声不由此授权。

### [What is Missing from AI Post-Training AI](https://arxiv.org/html/2608.19072v1)

精确 v1 §§2–4、附录 A–B：以实际启动参数更新区分执行与训练范式、数据源、阶段的策略转换，观察 PostTrainBench 以及固定 Opus 4.6 scaffold 的 Qwen3-1.7B 实验（同协议每配置 3 次、每次 10 小时/4 A800）。补已有经验提升部分任务执行、前置人审改变初始策略，但训练后的局部搜索仍强；更长推理在最难任务几乎未见增益。策略分类有作者后审但不直接测不可见策略，AIME 仅 30 题；后续 v2 明确增加中途人工干预等实验，不能给 v1 归因或把有限负证据外推到所有 Agent。

### [Open-MOPD](https://arxiv.org/html/2608.19098v1)

精确 v1 §§2–4、表 2 及消融：在 8×A100-80GB、单 SmolLM3-3B 初始化的数学／代码／指令三域，固定真值域路由，区分响应长度、学习进度和既有 rollout 内 student reward 变旧。联合干预重配 token 预算且只刷新变化的学生项；按 RouteRL—共同 SFT 定义的可恢复差额由 35.6% 到 83.4%，不是普通准确率。oracle ensemble 不是单独可部署对照；低教师不一致度只限制作者定义的指标下所见替代解释，不证不存在梯度干扰。

### [Learned, Then Lost](https://arxiv.org/html/2608.19168v1)

精确 v1 的反事实设计、表 1/7、注入后测量及限制：GPT-2 124M、OpenWebText、8 seed 同批次孪生对，步 200 只换一行，四臂含正常段落、匹配梯度扰动的人造主题、随机字符与未注入对照。两种 fluent 注入 50 步后的 passage CE 差分别约 0.039/0.044 nats，最终未检出差异（最小可检变化 0.025/0.079 nats）。同 seed 参数距离并不等价于损失插值壁垒或永久记忆；只有一处早期暴露与短文本，不证明普遍遗忘、不泄露或 exact deletion。v2 明示只修摘要元数据。

### [Beyond Teacher Likelihood](https://arxiv.org/html/2608.19181v1)

精确 v1 §§3–5、表 2–4：在同组先分别标准化终局 verifier 和教师轨迹评价，再把有符号的差分按相对 OPD 信号分到 token；保原 dense teacher 项。两学生 Qwen3-4B/8B 及同一 Qwen3-30B teacher 的五任务均分相对 vanilla OPD 39.31→40.47、43.56→44.65；同系数的直接加 verifier、重复加 OPD 项及均匀 token 分发不是同一结果。选择超参只用 HRR holdout，冲突诊断仅两长文本族；不能外推逐 token 真贡献、独立训练重复或无附加总费用。

### [Offering Zero Data Retention for frontier models](https://openai.com/index/offering-zero-data-retention-for-frontier-models/)

官网文章题头是当地 08-19；[同 slug 官方 RSS](https://openai.com/news/rss.xml)的原始 `pubDate` 换算为 08-20 北京时间。初版 `How Private Safety Processing works` 和脚注给出试点边界：ZDR 部署的正文仍在客户控制的基础设施；服务商获得的是自动处理的有限风险信号，不给人员正文访问；客户可主动分享信息澄清，既有明示保留例外未解除。客户持钥、由供应商存储是另一个开发中选项。未公开试点实现、命中误差或独立安全保障；当前页 09-22 的分阶段 rollout 不倒灌进 08-20。

### [The Multimodal Intelligence of Muse Spark 1.2](https://research.meta.ai/blog/multimodal-intelligence-of-muse-spark-1-2)

08-20 新评估稿及[方法报告第 3–4 页](https://research.meta.ai/static/muse-spark-1-2-multimodal-evaluation-methodology)：WildArtifactBench 按实际交付物配对偏好拟合 Elo，人工和 Agent 裁判各约 2,000 个比较并分开展示，模型同类 Linux GUI 环境、每轨迹 200 轮上限，各自用最高可用推理档。公开仅 [10 个预览任务](https://research.meta.ai/wild-artifact-bench)，配对偏好不是客观可交付性，最大档也不是相同 compute 或同样的工具/提示适配。账单是按公开冷启动 token 单价估计，不等于整链成本。08-05 Muse Spark 1.2 本体与演示不重计。

### [llama.cpp b10524](https://github.com/ggml-org/llama.cpp/releases/tag/b10524)

精确 tag `b10524`／`9ee9fc0`，[PR #26464 及直接实现](https://github.com/ggml-org/llama.cpp/pull/26464/files)：OpenCL ragged MoE prefill 原 scatter 的同 expert 槽位由竞态顺序决定；默认改为保持路由列表次序的同 expert 前缀秩。作者 Adreno X2-90 用同一 granite-3.0-3b-a800m-Q4_K_M、greedy、64 token 的三提示每个五次复测，由每提示多个输出到 5/5 相同；另有模型与 MUL_MAT_ID 对照，但 Adreno 840 实算子用例未支持该形状。保留 legacy 分支；ragged/non-ragged 舍入仍会不同，decode 不使用这条 scatter。只报告此 release、固定输入与配置的重复性，不证明整框架跨平台逐位等价；未运行本地复现。

## 5. 缺口与下一步

本窗无尚可执行的待办；Ch25 新改动已完成单项写后复核。

本窗终态保留项不用于正面证据、Books 或无遗漏断言。腾讯混元的动态 Research 已由平台停止，不复访、不绕行；平台主动恢复并明确允许访问该日原目录后才定点重开。`2608.18183` [HB-SJD](https://arxiv.org/abs/2608.18183v1) 与 `2608.18149` [TokenPowerSandbox](https://arxiv.org/abs/2608.18149v1) 已可读取原文，但唯一 v1 提交→DOI 登记的可能区间跨日；搜索标签、作者页面上的月份、登记日期和相邻旧日报的宽 ID 区间均不证明单篇自然日。若获得官方逐日公告明细、带时区且绑定 exact 版本的作者首次发布或等效直接证据，才定点重开；不要把它们记为零命中。完整字段见[来源记录](../_sources/daily-20260821/DISCOVERY_20261121.md)。

窗外：`2608.20290` 在原滚动窗被移除，仍不支持任何结论。后续 `2608.18324v2` 仅凭公开反证限制本日 v1 的正面解释，`2608.19072v2` 的新增干预与 09-22 PSP rollout 均未作为本窗材料，不触发对真实归属日的跨日补写。

## 6. 复核

复核者：`/root`（独立于补查作者 `/root/aug21_author`）
结论：通过

查看了 21 个新增家族和对应处置；独立复算了 18/18 篇 arXiv 精确版本的公告日上下界，并核对评估、试点、发行三件制品分别属于同日、不是旧版重发。定点复核两条跨日保留、`18324` 修订反证、`19072` 后续新增干预及 `b10505` 展示变更，不把有限查询当作全网召回。Ch25 实际正文和章尾已写后检查，作者将辅助头效果限为部分对照，未外推 PushT 近端、真机或安全保证。原 20 行、原 §4 证据与原窗口对照无变化；V3 结构校验和 `git diff --check` 通过。原滚动窗的 `/root/aug09_16` 复核仍见[原档](../_sources/daily-20260821/baseline-before-supplement-20261121.md)，未代替本次复核。
