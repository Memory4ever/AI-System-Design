# Daily Research — 2026-09-23

**规范：** V3
**窗口：** 2026-09-22T09:00:00+08:00 ～ 2026-09-23T09:00:00+08:00
**窗口说明：** 用户授权仅补原报告的遗漏，保留历史滚动窗、原候选的公开日期、评分、链接与有效证据，不移动旧归属。
**补充窗口：** 2026-09-22 ～ 2026-09-22
**冻结候选日期：** [补查前原档案](../_sources/daily-20260923/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T23:35:12+08:00

## 1. 结论

**自然日增量。** 有界题摘与官方发布查漏新增15家族（13篇论文、2项机构技术披露；13项标准、2项受影响内容深入），现表与原40项共55家族。三条实际判断是：冻结 KV 里可由新 reader 取出的内容，不等于原模型会用；MoE 的接受长度增加，不等于验证净成本下降；同一命令轨迹在两种可换算的编码下，也不保证 world model 给出相同后果。最后一项已补入 Ch25，独立写后与日级复核通过。另复核一项既有家族修订，未重复计数。

**原滚动窗记录。** 当时恢复真实 Wed23→09/23约08:00北京时间公告，而不是沿用旧 Tue22 目录。旧38家族的有效证据与实际 Books 已由 `sep22_resume_v3` 迁入[09/22 Daily](../22/README.md)，附件保留，不因归属纠错删除机制；此次只引用相邻日报作具体事件去重，不重开日期或采用链。

十二类来源取得666唯一 New/Cross 身份，其中554至少一类New、112仅Cross；这是有限主题查漏库存，不是候选或全文队列。最终冻结40个本窗唯一家族（原29＋新增5＋具名查漏6New）：35整合、2已有覆盖、2仅报告、1中央争议隔离。40项必要证据与Books处置均已逐项非作者核；35处实际窄增量及相邻正文全部写后通过（sep21核原29处，root核新增6处）。TopoCross首公开日期与ReDraft撤回后v3事件精确隔离，不评分、不采用；SARA最优保证争议、机构日期/访问限制与日级复核分列。最终全日非作者复核通过，普通待办为0；来源、日期与中央争议仍隔离，不代表覆盖无缺口或所有论文结论成立。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml) 原窗 Sol/Luna 为 09-23 02:00、prompt caching 为 05:00 北京时间；补窗另两条为第三方评估 08:00 与 [Parallel 客户案例](https://openai.com/index/parallel-cuts-time-and-cost-with-astra) 20:00 | 已检查 | 评估原则已有相邻旧窗同事件；案例没有独立对照。原版本/缓存判断保留；Astra card 的修订域已定点检查，公开时区仍待确认 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 最新可见 09-17；[Newsroom](https://www.anthropic.com/news) 可见 09-22 Opus 5.5 公告及 system card | 已检查 | Opus 5.5 官方只给日级日期，跨本窗边界；机制暂作 Date Hold，不评分、不写 Books |
| SRC-GOOGLE-AI | [DeepMind news](https://deepmind.google/blog/) 与 [Google Research blog](https://www.research.google/blog/) 可辨新到旧条目至 09-18 或更早；[Google Research publications](https://research.google/pubs/) 官方目录 2026 年过滤有 304 篇但混列 2026/2027、仅标年/venue；日期检索无可用本窗结果 | 受阻 | 机构论文目录无法按首发日建立本窗停止点；不作全量零新增断言。本窗 arXiv 身份另行核，获官方日期索引/RSS 后只补查该入口 |
| SRC-META-AI | [AI at Meta blog](https://ai.meta.com/blog/) 最新可见 07-27；Research 动态正文抽取有限，改查官方 [results](https://ai.meta.com/results/) 的按日期递减 Publication 列表，首项 09-07 | 已检查 | 官方替代列表首屏无本窗条目；这是有界入口结论，不声称全组织所有独立仓库无事件 |
| SRC-QWEN | [Research](https://qwen.ai/research) 动态页原证据仅 SPA，详情索引较旧；原 [v0.24.5-preview.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.5-preview.0) PR 按邻日去重。补窗以 npm 四项定位 nightly 与 [v0.24.4](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.4)，定点读与受影响协议相关的 PR | 受阻 | 动态目录缺可验证的日期停止点。PR #12323 仍归 09-21，原 release 不重计；本次只新增一条 Managed Runtime family，不把所有制品或维护 PR 计作候选 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)新闻回查至 09-10 V4.1 Flash | 已检查 | 未见本窗新机制，不将旧事件重新计分 |
| SRC-MOONSHOT | [Kimi 平台博客](https://platform.kimi.com/blog) 及 MoonshotAI 近期活跃仓库 release 前十项；`kimi-cli 1.52.0` 落窗 | 已检查 | CLI 更新仅安装入口，候选前关闭；GitHub 是有界补扫，不是全组织零发布证明 |
| SRC-TENCENT-HUNYUAN | 原滚动窗官方目录实际9条；第9条100116对应 [When Do Larger Batches Help Scale LLM Reinforcement Learning?](https://arxiv.org/abs/2608.29296)，原身份及版本核验保留；本轮按授权停止动态 Research，未复访或另找入口 | 受阻 | 原目录不是补窗完成证明；该动态入口隔离，不据此宣称当日零新增，不评价其未见材料 |
| SRC-ZAI | [智谱 Research](https://www.zhipuai.cn/zh/research) 动态页旧核仅见 08-26 首屏；[官方模型列表](https://docs.z.ai/release-notes/new-released) 最新旧核为 08-26/08-18；补窗单核 [ZCode changelog](https://zcode.z.ai/en/changelog) 3.14.0–3.14.3 | 受阻 | 动态研究目录缺有界终点；ZCode 隐私纠错的 3.14.0 是更早事件，3.14.1 日级标签只记具名界面/启动修复，不将它当当日新的源代码外传纠错；事件边界和限制见§5 |
| SRC-BYTEDANCE-SEED | [Seed Research](https://seed.bytedance.com/en/research) 与 [public papers](https://seed.bytedance.com/en/public_papers) 最新可见 08-18；近期活跃仓库 release 有界检查 | 已检查 | 未见本窗可辨识的贡献项；有界仓库回查不作全组织零发布保证 |
| SRC-BAIDU-ERNIE | [ERNIE blog](https://ernie.baidu.com/blog/zh/) 按日期递减共 2 页、首页最新 05-09；[PaddlePaddle/ERNIE releases](https://github.com/PaddlePaddle/ERNIE/releases) 最新 06-30 ERNIE 4.5；PaddlePaddle 活跃仓库前 30 个及各自前 10 个 release 有界补查 | 已检查 | 指定入口可据新到旧 stop point 关闭本窗；org 补查不是全组织零发行证明 |
| SRC-XIAOMI-MIMO | [MiMo 首页](https://mimo.xiaomi.com/) Paper 1–8 原始停止点；[V2.6 技术披露](https://mimo.mi.com/docs/en-US/news/latest/v2-6) 补核 [官方 PDF 的首个提交](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL/commit/7b08b5a503deef319e6b371fd5b701526cd05a03)；[MiMo-Code 0.1.15](https://github.com/XiaomiMiMo/MiMo-Code/releases/tag/v0.1.15) 仍按原 PR 去重 | 已检查 | 09-22 北京自然日技术披露已定位，机制同家族已有精确 arXiv 采用，不重计；不以早空仓库或 CLI 时间替模型权重/API 首可用时间 |
| SRC-MINIMAX | [Research blog](https://www.minimax.cn/blog) 可见列表最新 08-13；[minimax-code 0.5.2](https://github.com/MiniMax-AI/minimax-code/releases/tag/v0.5.2) 只包含构建/安装；[Agent Tech Blog](https://agent.minimax.io/docs/techblog#2026-09-22) 当日有一篇 Testbed，读核心设计与当时实现说明 | 已检查 | Testbed 的 Runner、任务协议和 fork 实验是提案，不称工具已落地或厂商实测提升 |
| SRC-ARXIV | [十二类 recent Wed23 官方身份与停止点](../_sources/daily-20260923/date-recovery-review.md#2-来源停点与原身份检查)：skip0/show2000，各 New/Cross 组完整至下一日标题；Flux 另核 primary cs.NI | 受阻 | 约定主题与具名7有限补检结束，不称666全题摘/全文或全学科无遗漏；TopoCross具体primary首公与16639v3 Replacement/恢复边界未取得，已隔离。40候选的独立书稿处置另见§3/5，不把普通工作混为访问缺口 |

补充窗口的实际检查见[本日来源原件与停点](../_sources/daily-20260923/SUPPLEMENT_20261121.md#官方入口与停止点)。十二类官方 Tue22 New/Cross/Replacement 到各组末，只按训练、缓存/推理、Agent、多模态与系统主题读必要题摘；原日报、相邻已采用事件只做具名去重。OpenAI RSS 两项、Google 两个 RSS 各100项无本日日期命中；Qwen Code 一测试制品、二夜版与正式版按 PR/制品分责。其他指定来源以原有实际停止点补目标日具名机构事件，不从动态页面缺口推断零新增；无周频扫描。

## 3. 候选与判断

以下40项历史滚动窗候选（当时原29＋新增5＋有限查漏6New）保持原日期、URL、评分与采用证据；原日级复核通过不替代本次补查终审。TopoCross日期与ReDraftv3事件不在确定候选内。相邻日报已经审过的同家族同事件不重列；冻结分母不表示666条宽库存已全文审阅。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Flash-dLLM: IO-Aware KV Caching and Parallel Decoding for Fast, Memory-Efficient Diffusion LLMs](https://arxiv.org/abs/2609.26796v1) | 2026-09-23T08:00:00+08:00 | 刷新 query、cache 写回与双 mask 验证共同决定 IO 计划；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)（实际两段及非作者写后通过） |
| [HySparse2: Hybrid Sparse Attention with Two-Level KV Sharing](https://arxiv.org/abs/2609.26368v1) | 2026-09-23T08:00:00+08:00 | FA-source 重投影与 inner reuse 是不同缓存域，早退出依赖训练结构；2 + 2 + 2 = 6 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md)（实际两段及非作者写后通过） |
| [Qwen3.8-Omni: Towards Native Omni-Modal Agents](https://arxiv.org/abs/2609.25611v1) | 2026-09-23T08:00:00+08:00 | 实时语音、foreground call 与 delegated task 的取消生命周期分离；2 + 2 + 2 = 6 | 深入完成 | 整合：`AGENT-PLATFORM` [Ch84](../../../../books/part-07-agent/84-agent-platform.md)（已实际窄写及非作者写后通过） |
| [Rethinking Length-Based Training: Batch Composition and Loss Normalization in Speech Token Language Models](https://arxiv.org/abs/2609.25890v1) | 2026-09-23T08:00:00+08:00 | 匹配 exposure 后 batch composition/loss normalization 决定首 epoch 收益；2 + 1 + 2 = 5 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)（已实际窄写及非作者写后通过） |
| [LatentPort: Beyond KV Cache - Cross-Model Transfer of Recurrent Memory in Hybrid Language Models: A 4B-to-9B Hybrid-State Handoff Without Target Prefix Replay](https://arxiv.org/abs/2609.25053v1) | 2026-09-23T08:00:00+08:00 | hybrid 跨模型 handoff 必须处理 recurrent matrix、conv history 和初始化语义；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)（已实际窄写及非作者写后通过） |
| [Prompt Breadth and Rollout Refresh Interact in On-Policy Distillation](https://arxiv.org/abs/2609.25048v1) | 2026-09-23T08:00:00+08:00 | prompt breadth 的收益与 rollout refresh、token 预算交互；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限上下文/策略实验，不形成必要书稿差额（sep21有限终判通过） |
| [Measuring the Serving Stack Instead of the Model: Hidden Confounds in Local Tool-Use Evaluation](https://arxiv.org/abs/2609.26693v1) | 2026-09-23T08:00:00+08:00 | before-dispatch 拒绝、transport 身份与 turn/task 分母必须分账；2 + 2 + 2 = 6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)（已实际窄写及非作者写后通过） |
| [Greedy Decoding Is Not Precision-Invariant: Cross-Precision Output Divergence in LLM Inference](https://arxiv.org/abs/2609.26621v1) | 2026-09-23T08:00:00+08:00 | greedy top-two margin 决定受限 FP32 head scope，扩大 scope 不单调改善；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)（已实际窄写及非作者写后通过） |
| [Disaggregated Quantization: Specializing LLM Prefill and Decode](https://arxiv.org/abs/2609.26333v1) | 2026-09-23T08:00:00+08:00 | P/D 权重精度可分工，但交接 KV 的数值/语义兼容不可省略；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-PD-DISAGGREGATION` [Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md)（已实际窄写及非作者写后通过） |
| [Component Type, Not Reconstruction Error, Predicts Attention Quantization Sensitivity](https://arxiv.org/abs/2609.26173v1) | 2026-09-23T08:00:00+08:00 | 单 projection reconstruction 排序不认证任务敏感度或全 mixed-bit 收益；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)（sep21已核必要源与实际覆盖通过） |
| [Terminal Shrinkage Averaging Reveals a Schedule-Estimator Interaction in LLM Pretraining](https://arxiv.org/abs/2609.25482v1) | 2026-09-23T08:00:00+08:00 | 终态 averaging/shrinkage estimator 与学习率 schedule 共同定义输出；2 + 1 + 2 = 5 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)（已实际窄写及非作者写后通过） |
| [Fast Recovery for LLM Serving via Decoupled Device Memory Lifetime in Dynamo](https://arxiv.org/abs/2609.25451v1) | 2026-09-23T08:00:00+08:00 | GPU 模型分配寿命可脱离 engine，但 pretraffic shadow 不保请求进度；2 + 3 + 2 = 7 | 深入完成 | 整合：`INFER-DYNAMO` [Ch52](../../../../books/part-05-inference-system/52-dynamo.md)（已实际窄写及非作者写后通过） |
| [Flux: Optimal Scheduling of Optical Circuit Switches for LLM Training](https://arxiv.org/abs/2609.25949v1) | 2026-09-23T08:00:00+08:00 | iteration DAG readiness 与电路延续联合调度，少重配不等最短执行；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md)（已实际窄写及非作者写后通过） |
| [Decoupling Logical Masks from GPU Execution for Dynamic Block-Sparse Attention](https://arxiv.org/abs/2609.25869v1) | 2026-09-23T08:00:00+08:00 | logical mask 不变的 retile 与 offline eligibility portfolio 分开，kernel 最快不等 request 最快；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)（已实际窄写及非作者写后通过） |
| [SARA: SLO-Aware Resource Allocation for Disaggregated Agentic LLM Services](https://arxiv.org/abs/2609.26763v1) | 2026-09-23T08:00:00+08:00 | tail-resource 模型依赖队列/分位假设，单调成本不能推出唯一全局最优；2 + 1 + 2 = 5 | 争议 | 暂缓：printed 唯一全局最优中央结论争议，见§5 |
| [WeightBridge: An Efficient Weight Transfer Library for Reinforcement Learning](https://arxiv.org/abs/2609.25442v1) | 2026-09-23T08:00:00+08:00 | trainer→rollout layout plan 去冗余与 balancing 不等 publication 原子性；2 + 3 + 2 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md)（已实际窄写及非作者写后通过） |
| [RouteRLT: Learning When and Which RL Specialist Should Control a Vision-Language-Action Policy](https://arxiv.org/abs/2609.26467v1) | 2026-09-23T08:00:00+08:00 | phase ownership 切换须作废未执行 chunk suffix，并重新取得当前 observation；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)（已实际窄写及非作者写后通过） |
| [RoboTwin-Phys: Do WAMs and VLAs Understand the Physical World?](https://arxiv.org/abs/2609.26292v1) | 2026-09-23T08:00:00+08:00 | 视觉稳健与物理参数稳健不同，planner 可行筛选改变评价分母；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)（sep21已核必要源与实际覆盖通过） |
| [PatchKV: Efficient KV Cache Recovery for Dynamically Edited LLM Contexts](https://arxiv.org/abs/2609.26219v1) | 2026-09-23T08:00:00+08:00 | 先冻结 repair/reuse 集合，再分配 precision，importance 不拥有有效性裁决；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)（已实际窄写及非作者写后通过） |
| [CoVeR: Coverage-Based Routing of Verifier Calls in Agentic Retrieval](https://arxiv.org/abs/2609.26086v1) | 2026-09-23T08:00:00+08:00 | cheap uncovered margin 只能 defer costly decider、继续搜索，不直接停止；2 + 1 + 2 = 5 | 深入完成 | 整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)（已实际窄写及非作者写后通过） |
| [MemoryAthena: Adaptive Routing over Latent and Generated Memories](https://arxiv.org/abs/2609.25853v1) | 2026-09-23T08:00:00+08:00 | direct Engram residual 与两路生成表示分权，likelihood router 不认证真值；2 + 2 + 2 = 6 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md)（已实际窄写及非作者写后通过） |
| [CliffCompaction: Cost-Efficient Compaction for Long-Horizon Coding Agents](https://arxiv.org/abs/2609.26779v1) | 2026-09-23T08:00:00+08:00 | 只 compact 当前 live window 可减少递归影响，但明确丢弃旧 recall；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限上下文/策略实验，不形成必要书稿差额（sep21有限终判通过） |
| [Impact Is Not Invalidation: Ask About the Claim, Not the Diff](https://arxiv.org/abs/2609.25130v1) | 2026-09-23T08:00:00+08:00 | diff reachability/行为改变不等特定 memory claim 失效，问法也改变判决；2 + 2 + 2 = 6 | 深入完成 | 整合：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md)（已实际窄写及非作者写后通过） |
| [Self-Cleaning and Captured Anyway: One Measured Primitive for Error in a Store an Agent Writes to Itself, and What a Falling Score Actually Measures](https://arxiv.org/abs/2609.25052v1) | 2026-09-23T08:00:00+08:00 | 单 majority agreement 写入 gate 在高污染时可锁住错误、拒绝真实纠正；2 + 1 + 2 = 5 | 深入完成 | 整合：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md)（已实际窄写及非作者写后通过） |
| [Reading Right, Answering Wrong: How Visual Configuration Changes Affect Evidence Use in VLMs](https://arxiv.org/abs/2609.25770v1) | 2026-09-23T08:00:00+08:00 | visual configuration 离散变化与相同配置内 pixel 变化需分别控制；2 + 1 + 2 = 5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)（已实际窄写及非作者写后通过） |
| [QuantWM: Temporally Consistent 2-Bit KV Cache Quantization for World Models and Video Generation](https://arxiv.org/abs/2609.26425v2) | 2026-09-23T08:00:00+08:00 | query-sensitive quantization 与 K-error 主子空间 logit 补偿分权；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)（已实际窄写及非作者写后通过） |
| [You Only Need 2/3 of the Chosen Experts: An Empirical Study of Dynamic Expert Pruning in Fine-Grained MoE LLMs](https://arxiv.org/abs/2609.25809v1) | 2026-09-23T08:00:00+08:00 | 静态 reduced-k 与逐token动态专家分配 的差额受 generation/预算协议限定；2 + 1 + 2 = 5 | 深入完成 | 整合：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md)（已实际窄写及非作者写后通过） |
| [Virtual Encoders in Multimodal Transformers](https://arxiv.org/abs/2609.26513v2) | 2026-09-23T08:00:00+08:00 | backbone 内感知表示的 formation、readout 与 routing 需分别实证；2 + 1 + 2 = 5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)（已实际窄写及非作者写后通过） |
| [StableVQ: Practical Guidelines for Stable Vector-Quantized Tokenizer Training](https://arxiv.org/abs/2609.26774v1) | 2026-09-23T08:00:00+08:00 | encoder STE、codebook tracking 与分组 LR 是不同优化职责；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)（已实际窄写及非作者写后通过） |
| [FIRE: Failure-Informed Runtime Engineering for Reliable Language-Model Agents](https://arxiv.org/abs/2609.26048v1) | 2026-09-23T08:00:00+08:00 | timing-matched sham 将规则内容与仅中断效果分离；2 + 2 + 2 = 6 | 深入完成 | 整合：`AGENT-PLATFORM` [Ch84](../../../../books/part-07-agent/84-agent-platform.md)（已实际窄写及非作者写后通过） |
| [Certified Against Which Oracle? Execution Labels Set the Reported Risk of Conformal Abstention for Text-to-SQL](https://arxiv.org/abs/2609.25938v1) | 2026-09-23T08:00:00+08:00 | oracle-relative certificate 与独立语义标签风险不同；2 + 2 + 2 = 6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)（已实际窄写及非作者写后通过） |
| [Auditing Proxy-Based Validation Across Text Spans](https://arxiv.org/abs/2609.25808v1) | 2026-09-23T08:00:00+08:00 | same-span proxy agreement 可能由共享表面信号而非 construct validation 驱动；2 + 2 + 2 = 6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)（已实际窄写及非作者写后通过） |
| [Slow Decay and Silenced Expression: Iterated Subliminal Trait Transfer in Language-Model Lineages](https://arxiv.org/abs/2609.25721v1) | 2026-09-23T08:00:00+08:00 | 表达消失与跨代 trait 清除不同，probe/steering 也不认证内部真值；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md)（已实际窄写及非作者写后通过） |
| [MICRO: Multi-Fidelity Active Search for Severe Error Discovery](https://arxiv.org/abs/2609.26025v1) | 2026-09-23T08:00:00+08:00 | 便宜 rating 只能指导预算搜索，确认 severe error 仍需高保真 annotation；2 + 1 + 2 = 5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)（已实际窄写及非作者写后通过） |
| [The Sirens' Song: When Proximal Background Context Overshadows Distant Evidence](https://arxiv.org/abs/2609.26718v1) | 2026-09-23T08:00:00+08:00 | 固定位置的背景竞争与距离效应分开，score整形仅在条件满足时改善；2 + 1 + 2 = 5 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md)（实际两段及root非作者写后通过） |
| [Train Where the Quantized Model Goes: On-Policy Distillation for Low-Bit Reasoning](https://arxiv.org/abs/2609.26708v1) | 2026-09-23T08:00:00+08:00 | 目标量化forward产生的student prefix须进入恢复训练分布；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)（实际两段及root非作者写后通过） |
| [When Recursive Models Finish Computing](https://arxiv.org/abs/2609.26487v1) | 2026-09-23T08:00:00+08:00 | 实际轨迹方向稳定与全空间Jacobian扰动稳定不能互相替代；2 + 1 + 2 = 5 | 深入完成 | 整合：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md)（实际两段及root非作者写后通过） |
| [CompKV: Compensation-Aware KV Selection for Long-Context LLM Inference](https://arxiv.org/abs/2609.26300v1) | 2026-09-23T08:00:00+08:00 | exact-block selector须按下游tail补偿残余而不只attentionmass排序；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)（实际两段及root非作者写后通过） |
| [PACE-dLLM: Elastic Block Decoding via Confidence Cliff Estimation for Diffusion Language Models](https://arxiv.org/abs/2609.26249v1) | 2026-09-23T08:00:00+08:00 | lookahead horizon与实际commit threshold分权，饱和yield oracle不等runtime最优；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)（实际两段及root非作者写后通过） |
| [Modality-Gated Deep Adapters: Adding a Modality to a Frozen Embedding Model with Exact Preservation](https://arxiv.org/abs/2609.26182v1) | 2026-09-23T08:00:00+08:00 | 旧模态保留须实际绕过新adapter算术，gate入口与重算scope构成条件；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)（实际两段及root非作者写后通过） |
| [Distill What You Trust: Reliability-Aware Multi-Teacher On-Policy Distillation](https://arxiv.org/abs/2609.23697v1) | 2026-09-22 | 在学生实际前缀按共享参考的 RL 位移做跨教师校准，从固定响应级路由变成 token 级权重；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md) 已分开共同基座代理、逐 token 监督与真值 |
| [Written as a Record, Read as an Address: What a Forward Pass Leaves in an Operation's KV Cache](https://arxiv.org/abs/2609.24635v1) | 2026-09-22 | 冻结写入、隔离读取与等值 transplant 区分缓存中可取得的载荷与原模型使用的路由；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限操作任务的探针证据，不改 KV 张量与运行接口 |
| [The Limits of Speculation: Bounding Speculative Decoding in Mixture-of-Experts](https://arxiv.org/abs/2609.22156v1) | 2026-09-22 | 以反事实专家加载成本和参考序列上的边际有效进度建立离线 draft 长度界；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) 已把 MoE verification 成本与实际提交分账 |
| [PAGE: Partition-Aware Gated KV-Cache Eviction](https://arxiv.org/abs/2609.22157v1) | 2026-09-22 | 用 prefill 头一致性变化先决定每请求是否允许驱逐，再交既有 evictor 排序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：四模型局部 gate，等实际驻留与静态批处理边界未给通用选择器 |
| [Analytical Power-Aware Provisioning for Prefill-Decode Disaggregated AI Inference](https://arxiv.org/abs/2609.24639v1) | 2026-09-22 | 未完成 prefill 的 decode KV 预留会缩减实际 batch，P/D 配比需与平均功率联立；2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定实现、轨迹和校准域的容量估计，不作峰值电力或尾延迟保证 |
| [Who Pays for the KV Cache? Attributing Shared AI Inference Spend Across Kubernetes and LLM Provider Bills](https://arxiv.org/abs/2609.24991v1) | 2026-09-22 | 同一流量上计费口径改变归属，回退后低 unallocated 不证明多账本对账正确；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-COST` [Ch70](../../../../books/part-06-ai-infrastructure/70-cost.md) 已分开资源证据、估计器和分摊政策 |
| [StepKV: Step-Aware KV Cache Compression for LLM Agents](https://arxiv.org/abs/2609.22158v1) | 2026-09-22 | 用新 step 行为和后续依赖修正其历史 token 的保留排序，区分短期低分与延迟证据；2 + 1 + 2 = 5 | 标准完成 | 仅报告：聚合 utility 只是压缩代理，未提供因果记忆或部署界 |
| [Efficient Mixture-of-Experts with Speculative Decoding via Expert Coactivation](https://arxiv.org/abs/2609.22471v1) | 2026-09-22 | 训练时塑造验证窗共享的专家集合，而不是运行时单纯缩短 draft；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测设计组合和带宽约束的对照，不泛化为硬件无关路由策略 |
| [Robot World Models Are Not Invariant to How the Actions Are Written](https://arxiv.org/abs/2609.23252v1) | 2026-09-22 | 固定命令轨迹和状态后，近似可互换的动作表达仍导致 transition 和动作排序偏移；2 + 1 + 2 = 5 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25 Action 接口](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#action-接口从命令条件到可验证后果)（已写且独立写后通过） |
| [Validating, Not Sampling: Region-Level Robustness of Vision-Language and Vision-Language-Action Models](https://arxiv.org/abs/2609.22293v1) | 2026-09-22 | 有界连续扰动域的近似下界与抽样不出错是不同评价证据；2 + 1 + 2 = 5 | 标准完成 | 仅报告：界的成立取决于光度/旋转规范和 Hölder 上界条件，非整车或机器人安全认证 |
| [Teacher Should Think Ahead: Adaptive Continuations for Reliable On-Policy Distillation](https://arxiv.org/abs/2609.22254v1) | 2026-09-22 | 教师续写减小局部不确定性却偏离学生轨迹，故按锚点限监督 horizon；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部条件与两个尺度设定，不把未来教师分支当学生实际状态或无偏目标 |
| [1% of Tokens Can Be Enough: On Gradient Estimation in On-Policy Distillation](https://arxiv.org/abs/2609.24432v1) | 2026-09-22 | 可教性与单采样梯度估计相对误差分开，稀疏监督按两者共同筛选；2 + 1 + 2 = 5 | 标准完成 | 仅报告：阈值、候选集、量纲及任务特定，稀疏 loss 不等同比减少完整算力 |
| [KerColle: Unlocking Fine-Grained GPU Concurrency in Vision-Language-Action Models](https://arxiv.org/abs/2609.22335v1) | 2026-09-22 | VLM 与 action head 来自独立请求，已 ready 的 kernel 仍会被 CTA dispatcher 阻塞；按每 SM 资源互补分派短 block；2 + 2 + 2 = 6 | 标准完成 | 仅报告：基于实机 trace 的假设硬件模拟，不是现有硬件的实测加速或实时控制验收 |
| [Qwen Code v0.24.4：Managed Runtime Broker](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.4) | 2026-09-22 | private execution state 进入持久化 broker，外部执行含不明结果，READY 要再验进程身份；2 + 2 + 2 = 6 | 深入完成 | 仅报告：实际新增协议/兼容边界，不提升成 Hosted Runtime 商用品保证 |
| [Building a Testbed for Coding Agents](https://agent.minimax.io/docs/techblog/coding-agent-eval) | 2026-09-22 | 固定 compaction 前可回放状态与部署全程试验分账，独立 verifier 防止 agent 修改验收；2 + 1 + 2 = 5 | 标准完成 | 仅报告：设计提案与已有 CLI seam，不是新 Runner 已验证或实测提升 |

## 4. 证据与知识整合

每项均引用精确版本必要证据与实际owner比较，详见[本日恢复与审阅笔记](../_sources/daily-20260923/date-recovery-review.md)。原34的29处实际增量已获sep21非作者源文、actual owner与写后通过；新增六项由root亲读必要源文、实际owner和六处正文/邻接，source→owner及actual-write-after均通过。Flux仅落实Fabric局部机制，没有开展或宣称全章顺读Refine。

### [Flash-dLLM: IO-Aware KV Caching and Parallel Decoding for Fast, Memory-Efficient Diffusion LLMs](https://arxiv.org/abs/2609.26796v1)

刷新 query、cache 写回与双 mask 验证共同决定 IO 计划。采用版本 v1；[证据笔记 §4.1](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 的实际差额。已落实两段，`sep21_resume_v3` 已实读正文与邻接通过，日级复核仍待。

### [HySparse2: Hybrid Sparse Attention with Two-Level KV Sharing](https://arxiv.org/abs/2609.26368v1)

FA-source 重投影与 inner reuse 是不同缓存域，早退出依赖训练结构。采用版本 v1；[证据笔记 §4.2](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md) 的实际差额。已落实两段，`sep21_resume_v3` 已实读正文与邻接通过，日级复核仍待。

### [Qwen3.8-Omni: Towards Native Omni-Modal Agents](https://arxiv.org/abs/2609.25611v1)

实时语音、foreground call 与 delegated task 的取消生命周期分离。采用版本 v1；[证据笔记 §4.20](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `AGENT-PLATFORM` [Ch84](../../../../books/part-07-agent/84-agent-platform.md) 的实际差额。已获非作者source→actual-owner与实际窄写/邻接检查通过；整合差额和限制保留于该owner正文，不外推实验保证。

### [Rethinking Length-Based Training: Batch Composition and Loss Normalization in Speech Token Language Models](https://arxiv.org/abs/2609.25890v1)

匹配 exposure 后 batch composition/loss normalization 决定首 epoch 收益。采用版本 v1；[证据笔记 §4.9](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md) 的实际差额。该窄差额已按root授权实际写入，sep21已逐项核正文及邻接通过；采用条件、成本、反例与原路径保留。日级Gate另待整体完成。

### [LatentPort: Beyond KV Cache - Cross-Model Transfer of Recurrent Memory in Hybrid Language Models: A 4B-to-9B Hybrid-State Handoff Without Target Prefix Replay](https://arxiv.org/abs/2609.25053v1)

hybrid 跨模型 handoff 必须处理 recurrent matrix、conv history 和初始化语义。采用版本 v1；[证据笔记 §4.5](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) 的实际差额。该窄差额已按root授权实际写入，sep21已逐项核正文及邻接通过；采用条件、成本、反例与原路径保留。日级Gate另待整体完成。

### [Prompt Breadth and Rollout Refresh Interact in On-Policy Distillation](https://arxiv.org/abs/2609.25048v1)

prompt breadth 的收益与 rollout refresh、token 预算交互。采用版本 v1；[证据笔记 §4.8](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md) 的实际差额。作者提案仅报告，保留受限结果与失败条件；不重述已有长期原则，待非作者终判。

### [Measuring the Serving Stack Instead of the Model: Hidden Confounds in Local Tool-Use Evaluation](https://arxiv.org/abs/2609.26693v1)

before-dispatch 拒绝、transport 身份与 turn/task 分母必须分账。采用版本 v1；[证据笔记 §4.10](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的实际差额。该窄差额已按root授权实际写入，sep21已逐项核正文及邻接通过；采用条件、成本、反例与原路径保留。日级Gate另待整体完成。

### [Greedy Decoding Is Not Precision-Invariant: Cross-Precision Output Divergence in LLM Inference](https://arxiv.org/abs/2609.26621v1)

greedy top-two margin 决定受限 FP32 head scope，扩大 scope 不单调改善。采用版本 v1；[证据笔记 §4.16](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 的实际差额。该窄差额已按root授权实际写入，sep21已逐项核正文及邻接通过；采用条件、成本、反例与原路径保留。日级Gate另待整体完成。

### [Disaggregated Quantization: Specializing LLM Prefill and Decode](https://arxiv.org/abs/2609.26333v1)

P/D 权重精度可分工，但交接 KV 的数值/语义兼容不可省略。采用版本 v1；[证据笔记 §4.6](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `INFER-PD-DISAGGREGATION` [Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md) 的实际差额。该窄差额已按root授权实际写入，sep21已逐项核正文及邻接通过；采用条件、成本、反例与原路径保留。日级Gate另待整体完成。

### [Component Type, Not Reconstruction Error, Predicts Attention Quantization Sensitivity](https://arxiv.org/abs/2609.26173v1)

单 projection reconstruction 排序不认证任务敏感度或全 mixed-bit 收益。采用版本 v1；[证据笔记 §4.14](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 的实际差额。作者核定现有正文已承载该判断；不为制造 diff 新增，待非作者确认具体覆盖。

### [Terminal Shrinkage Averaging Reveals a Schedule-Estimator Interaction in LLM Pretraining](https://arxiv.org/abs/2609.25482v1)

终态 averaging/shrinkage estimator 与学习率 schedule 共同定义输出。采用版本 v1；[证据笔记 §4.16](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md) 的实际差额。该窄差额已按root授权实际写入，sep21已逐项核正文及邻接通过；采用条件、成本、反例与原路径保留。日级Gate另待整体完成。

### [Fast Recovery for LLM Serving via Decoupled Device Memory Lifetime in Dynamo](https://arxiv.org/abs/2609.25451v1)

GPU 模型分配寿命可脱离 engine，但 pretraffic shadow 不保请求进度。采用版本 v1；[证据笔记 §4.3](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `INFER-DYNAMO` [Ch52](../../../../books/part-05-inference-system/52-dynamo.md) 的实际差额。该窄差额已按root授权实际写入，sep21已逐项核正文及邻接通过；采用条件、成本、反例与原路径保留。日级Gate另待整体完成。

### [Flux: Optimal Scheduling of Optical Circuit Switches for LLM Training](https://arxiv.org/abs/2609.25949v1)

iteration DAG readiness 与电路延续联合调度，少重配不等最短执行。采用版本 v1；[证据笔记 §4.20](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) 的实际差额。已获非作者source→actual-owner与实际窄写/邻接检查通过；整合差额和限制保留于该owner正文，不外推实验保证。

### [Decoupling Logical Masks from GPU Execution for Dynamic Block-Sparse Attention](https://arxiv.org/abs/2609.25869v1)

logical mask 不变的 retile 与 offline eligibility portfolio 分开，kernel 最快不等 request 最快。采用版本 v1；[证据笔记 §4.4](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 的实际差额。该窄差额已按root授权实际写入，sep21已逐项核正文及邻接通过；采用条件、成本、反例与原路径保留。日级Gate另待整体完成。

### [SARA: SLO-Aware Resource Allocation for Disaggregated Agentic LLM Services](https://arxiv.org/abs/2609.26763v1)

tail-resource 模型依赖队列/分位假设，单调成本不能推出唯一全局最优。采用版本 v1；[证据笔记 §4.16](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) 的实际差额。仅保留有界方法/条件结果；不采用 printed 中央最优保证，不写 Books，定点重开条件见§5。

### [WeightBridge: An Efficient Weight Transfer Library for Reinforcement Learning](https://arxiv.org/abs/2609.25442v1)

trainer→rollout layout plan 去冗余与 balancing 不等 publication 原子性。采用版本 v1；[证据笔记 §4.7](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) 的实际差额。该窄差额已按root授权实际写入，sep21已逐项核正文及邻接通过；采用条件、成本、反例与原路径保留。日级Gate另待整体完成。

### [RouteRLT: Learning When and Which RL Specialist Should Control a Vision-Language-Action Policy](https://arxiv.org/abs/2609.26467v1)

phase ownership 切换须作废未执行 chunk suffix，并重新取得当前 observation。采用版本 v1；[证据笔记 §4.18](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 的实际差额。已获非作者source→actual-owner与实际窄写/邻接检查通过；整合差额和限制保留于该owner正文，不外推实验保证。

### [RoboTwin-Phys: Do WAMs and VLAs Understand the Physical World?](https://arxiv.org/abs/2609.26292v1)

视觉稳健与物理参数稳健不同，planner 可行筛选改变评价分母。采用版本 v1；[证据笔记 §4.18](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 的实际差额。作者核定现有正文已承载该判断；不为制造 diff 新增，待非作者确认具体覆盖。

### [PatchKV: Efficient KV Cache Recovery for Dynamically Edited LLM Contexts](https://arxiv.org/abs/2609.26219v1)

先冻结 repair/reuse 集合，再分配 precision，importance 不拥有有效性裁决。采用版本 v1；[证据笔记 §4.11](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) 的实际差额。该窄差额已按root授权实际写入，sep21已逐项核正文及邻接通过；采用条件、成本、反例与原路径保留。日级Gate另待整体完成。

### [CoVeR: Coverage-Based Routing of Verifier Calls in Agentic Retrieval](https://arxiv.org/abs/2609.26086v1)

cheap uncovered margin 只能 defer costly decider、继续搜索，不直接停止。采用版本 v1；[证据笔记 §4.14](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) 的实际差额。已获非作者source→actual-owner与实际窄写/邻接检查通过；整合差额和限制保留于该owner正文，不外推实验保证。

### [MemoryAthena: Adaptive Routing over Latent and Generated Memories](https://arxiv.org/abs/2609.25853v1)

direct Engram residual 与两路生成表示分权，likelihood router 不认证真值。采用版本 v1；[证据笔记 §4.12](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md) 的实际差额。该窄差额已按root授权实际写入，sep21已逐项核正文及邻接通过；采用条件、成本、反例与原路径保留。日级Gate另待整体完成。

### [CliffCompaction: Cost-Efficient Compaction for Long-Horizon Coding Agents](https://arxiv.org/abs/2609.26779v1)

只 compact 当前 live window 可减少递归影响，但明确丢弃旧 recall。采用版本 v1；[证据笔记 §4.14](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `AGENT-CONTEXT` [Ch75](../../../../books/part-07-agent/75-context.md) 的实际差额。作者提案仅报告，保留受限结果与失败条件；不重述已有长期原则，待非作者终判。

### [Impact Is Not Invalidation: Ask About the Claim, Not the Diff](https://arxiv.org/abs/2609.25130v1)

diff reachability/行为改变不等特定 memory claim 失效，问法也改变判决。采用版本 v1；[证据笔记 §4.17](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md) 的实际差额。已获非作者source→actual-owner与实际窄写/邻接检查通过；整合差额和限制保留于该owner正文，不外推实验保证。

### [Self-Cleaning and Captured Anyway: One Measured Primitive for Error in a Store an Agent Writes to Itself, and What a Falling Score Actually Measures](https://arxiv.org/abs/2609.25052v1)

单 majority agreement 写入 gate 在高污染时可锁住错误、拒绝真实纠正。采用版本 v1；[证据笔记 §4.17](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md) 的实际差额。已获非作者source→actual-owner与实际窄写/邻接检查通过；整合差额和限制保留于该owner正文，不外推实验保证。

### [Reading Right, Answering Wrong: How Visual Configuration Changes Affect Evidence Use in VLMs](https://arxiv.org/abs/2609.25770v1)

visual configuration 离散变化与相同配置内 pixel 变化需分别控制。采用版本 v1；[证据笔记 §4.19](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 的实际差额。已获非作者source→actual-owner与实际窄写/邻接检查通过；整合差额和限制保留于该owner正文，不外推实验保证。

### [QuantWM: Temporally Consistent 2-Bit KV Cache Quantization for World Models and Video Generation](https://arxiv.org/abs/2609.26425v2)

query-sensitive quantization 与 K-error 主子空间 logit 补偿分权。采用版本 v2；[证据笔记 §4.20](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) 的实际差额。已获非作者source→actual-owner与实际窄写/邻接检查通过；整合差额和限制保留于该owner正文，不外推实验保证。

### [You Only Need 2/3 of the Chosen Experts: An Empirical Study of Dynamic Expert Pruning in Fine-Grained MoE LLMs](https://arxiv.org/abs/2609.25809v1)

静态 reduced-k 与逐token动态专家分配 的差额受 generation/预算协议限定。采用版本 v1；[证据笔记 §4.17](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md) 的实际差额。已获非作者source→actual-owner与实际窄写/邻接检查通过；整合差额和限制保留于该owner正文，不外推实验保证。

### [Virtual Encoders in Multimodal Transformers](https://arxiv.org/abs/2609.26513v2)

backbone 内感知表示的 formation、readout 与 routing 需分别实证。采用版本 v2；[证据笔记 §4.19](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 的实际差额。已获非作者source→actual-owner与实际窄写/邻接检查通过；整合差额和限制保留于该owner正文，不外推实验保证。

### [StableVQ: Practical Guidelines for Stable Vector-Quantized Tokenizer Training](https://arxiv.org/abs/2609.26774v1)

encoder STE、codebook tracking 与分组 LR 是不同优化职责。采用版本 v1；[证据笔记 §4.19](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 的实际差额。已获非作者source→actual-owner与实际窄写/邻接检查通过；整合差额和限制保留于该owner正文，不外推实验保证。

### [FIRE: Failure-Informed Runtime Engineering for Reliable Language-Model Agents](https://arxiv.org/abs/2609.26048v1)

timing-matched sham 将规则内容与仅中断效果分离。采用版本 v1；[证据笔记 §4.21](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `AGENT-PLATFORM` [Ch84](../../../../books/part-07-agent/84-agent-platform.md) 的实际差额。已完成必要原文深入审阅、实际owner差额与root窄锁写入；sep21非作者source→owner及实际正文/邻接写后通过。

### [Certified Against Which Oracle? Execution Labels Set the Reported Risk of Conformal Abstention for Text-to-SQL](https://arxiv.org/abs/2609.25938v1)

oracle-relative certificate 与独立语义标签风险不同。采用版本 v1；[证据笔记 §4.21](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的实际差额。已完成必要原文深入审阅、实际owner差额与root窄锁写入；sep21非作者source→owner及实际正文/邻接写后通过。

### [Auditing Proxy-Based Validation Across Text Spans](https://arxiv.org/abs/2609.25808v1)

same-span proxy agreement 可能由共享表面信号而非 construct validation 驱动。采用版本 v1；[证据笔记 §4.21](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的实际差额。已完成必要原文深入审阅、实际owner差额与root窄锁写入；sep21非作者source→owner及实际正文/邻接写后通过。

### [Slow Decay and Silenced Expression: Iterated Subliminal Trait Transfer in Language-Model Lineages](https://arxiv.org/abs/2609.25721v1)

表达消失与跨代 trait 清除不同，probe/steering 也不认证内部真值。采用版本 v1；[证据笔记 §4.21](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md) 的实际差额。已完成必要原文深入审阅、实际owner差额与root窄锁写入；sep21非作者source→owner及实际正文/邻接写后通过。

### [MICRO: Multi-Fidelity Active Search for Severe Error Discovery](https://arxiv.org/abs/2609.26025v1)

便宜 rating 只能指导预算搜索，确认 severe error 仍需高保真 annotation。采用版本 v1；[证据笔记 §4.21](../_sources/daily-20260923/date-recovery-review.md) 记录必要方法、关键对照、反证与 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的实际差额。已完成必要原文深入审阅、实际owner差额与root窄锁写入；sep21非作者source→owner及实际正文/邻接写后通过。

### [The Sirens' Song: When Proximal Background Context Overshadows Distant Evidence](https://arxiv.org/abs/2609.26718v1)

固定位置的背景竞争与距离效应分开，score整形仅在条件满足时改善。§2–3的简化竞争式与归一化QK/t映射不证明普遍距离衰减或原dot-product语义不变；§4仅末block微调且比较训练未全匹配，部分任务及较大κ反退，分析FLOPs不等实机延迟。采用精确v1；[必要证据 §4.23](../_sources/daily-20260923/date-recovery-review.md)保存核心方法、评价、关键反证与实际`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md)差额。公开归属复用官方Wed23 New与公告时刻联合依据，不用Submitted替代first-public。长期缺口使受影响内容深入完成；已按root source→actual-owner通过及窄锁实际写入两段，root已实读正文/邻接写后通过；保上述必要边界，日级Gate另待。

### [Train Where the Quantized Model Goes: On-Policy Distillation for Low-Bit Reasoning](https://arxiv.org/abs/2609.26708v1)

目标量化forward产生的student prefix须进入恢复训练分布。§3–6由量化student rollout、同prefix冻结teacher及verifier共同训练，不把BF16 master更新误当BF16 rollout；匹配steps/samples不等FLOPs/最终质量，追加OPD成本不等全pipeline免费，个别代码/QA仍反退。采用精确v1；[必要证据 §4.23](../_sources/daily-20260923/date-recovery-review.md)保存核心方法、评价、关键反证与实际`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)差额。公开归属复用官方Wed23 New与公告时刻联合依据，不用Submitted替代first-public。长期缺口使受影响内容深入完成；已按root source→actual-owner通过及窄锁实际写入两段，root已实读正文/邻接写后通过；保上述必要边界，日级Gate另待。

### [When Recursive Models Finish Computing](https://arxiv.org/abs/2609.26487v1)

实际轨迹方向稳定与全空间Jacobian扰动稳定不能互相替代。§2–3的实际update方向收缩可以与谱范数大于1共存；首次exact-solve是离线对齐，累计曾正确不等终态正确或未知答案停止许可。有限512步/少量Sudoku checkpoint不证明无限收敛，MLP扰动尚未完全吸收。采用精确v1；[必要证据 §4.23](../_sources/daily-20260923/date-recovery-review.md)保存核心方法、评价、关键反证与实际`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md)差额。公开归属复用官方Wed23 New与公告时刻联合依据，不用Submitted替代first-public。长期缺口使受影响内容深入完成；已按root source→actual-owner通过及窄锁实际写入两段，root已实读正文/邻接写后通过；保上述必要边界，日级Gate另待。

### [CompKV: Compensation-Aware KV Selection for Long-Context LLM Inference](https://arxiv.org/abs/2609.26300v1)

exact-block selector须按下游tail补偿残余而不只attentionmass排序。§3–4的二阶KL残余排序要求固定块上界及块内logit方差趋零，分组估计还忽略跨坐标协方差；full KV仍在CPU，tail合并要等event。AppE2是QKV已就绪后的单层attention计时，含选择/搬运/合并但排除prefill/projection/MLP，不等请求SLO，任务质量仍可退步。采用精确v1；[必要证据 §4.23](../_sources/daily-20260923/date-recovery-review.md)保存核心方法、评价、关键反证与实际`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)差额。公开归属复用官方Wed23 New与公告时刻联合依据，不用Submitted替代first-public。长期缺口使受影响内容深入完成；已按root source→actual-owner通过及窄锁实际写入两段，root已实读正文/邻接写后通过；保上述必要边界，日级Gate另待。

### [PACE-dLLM: Elastic Block Decoding via Confidence Cliff Estimation for Diffusion Language Models](https://arxiv.org/abs/2609.26249v1)

lookahead horizon与实际commit threshold分权，饱和yield oracle不等runtime最优。§4的当前confidence cliff拟合仅提出lookahead，连续prefix cursor与散点commit不同；定理约束eligibility概率/截断yield而不是raw confidence真值或实机最优。退化拟合要回退，单H100/batch1/L512且部分KV优化关闭的对照不能外推所有长度或完整stack。采用精确v1；[必要证据 §4.23](../_sources/daily-20260923/date-recovery-review.md)保存核心方法、评价、关键反证与实际`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)差额。公开归属复用官方Wed23 New与公告时刻联合依据，不用Submitted替代first-public。长期缺口使受影响内容深入完成；已按root source→actual-owner通过及窄锁实际写入两段，root已实读正文/邻接写后通过；保上述必要边界，日级Gate另待。

### [Modality-Gated Deep Adapters: Adding a Modality to a Frozen Embedding Model with Exact Preservation](https://arxiv.org/abs/2609.26182v1)

旧模态保留须实际绕过新adapter算术，gate入口与重算scope构成条件。§3/4要求关闭gate在adapter算术前返回、保持原weights/precision/kernel/order/batch；thermal相同RGB字节由encode入口声明scope，不是自动内容识别，checkpoint重算也须同gate。Table6每模态一个输入不认证并发隔离，多gate同forward未测；gate-open质量仍可反退。采用精确v1；[必要证据 §4.23](../_sources/daily-20260923/date-recovery-review.md)保存核心方法、评价、关键反证与实际`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)差额。公开归属复用官方Wed23 New与公告时刻联合依据，不用Submitted替代first-public。长期缺口使受影响内容深入完成；已按root source→actual-owner通过及窄锁实际写入两段，root已实读正文/邻接写后通过；保上述必要边界，日级Gate另待。

### [Distill What You Trust: Reliability-Aware Multi-Teacher On-Policy Distillation](https://arxiv.org/abs/2609.23697v1)

[v1 §3、§4.1–4.4 / Table 1](https://arxiv.org/html/2609.23697v1#S3)：在相同 student prefix 上度量各 specialist 相对同一预 RL reference 的位移，经教师尺度校准再汇聚微分信号。均匀、随机逐 token 与单教师臂同训练协议，纯随机换教师不能重现收益；混合能力 prompt 的 label-based baseline 不成立，SingleCap/MultiCap 的 recovery 也不是通用正确率。权重过尖在 MultiCap 反退；不同 base/token support/外部任务没有普遍保证，多 teacher 和参考前向仍付费。后续 v2–v4 不属于本窗。Ch29 已给出共用 base、逐 token 选择和不认证真值的相邻机制；本文是同一判断下不同 proxy 的有限实例。

### [Written as a Record, Read as an Address: What a Forward Pass Leaves in an Operation's KV Cache](https://arxiv.org/abs/2609.24635v1)

[v1 §2–5、§7 / Figure 1](https://arxiv.org/html/2609.24635v1#S2)：冻结 writer，掩掉状态描述，另外训练 reader，隔离实验体现潜在可读性；Llama-3.1-8B 与 Mistral-7B 在同值世界间 transplant 仍重定向可见状态，表明原路径利用路由。被训 reader 可在有限中层从 operand token 取出值，不等原模型本来使用值；对未见操作及自然任务受训练覆盖限制，open-book 质量可回落。受限读出不证明可一般化为缓存压缩、模型事实记忆真值或新的生产查找地址。

### [The Limits of Speculation: Bounding Speculative Decoding in Mixture-of-Experts](https://arxiv.org/abs/2609.22156v1)

[v1 §3.3–3.5、§4、§5.2、§7](https://arxiv.org/html/2609.22156v1#S3)：固定参考序列，用反事实错误尾部估计 verification 的专家集扩张与推进，再以 Bellman oracle 选离线预算；边际费用/推进界依赖 cost model、prefix 与参考，这不是线上 selector 身份。单 A100 80GB，Qwen3-Coder-30B-A3B-Instruct/EAGLE-3，SpecBench Math、batch 1、单 seed；以 response 为聚类的有限回放，不能把嵌套决策数视为独立样本。Tracing 成本未独立量化，异硬件/batch 需重标。[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#moe-verifier-的-expert-budget-应对齐真实提交概率)已有验证工作量与可提交进度必须联合验收。

### [PAGE: Partition-Aware Gated KV-Cache Eviction](https://arxiv.org/abs/2609.22157v1)

[v1 §3–6、Table 22](https://arxiv.org/html/2609.22157v1#S3)：用早晚层 heads 的 top-k 集合一致性落差，以小型无标签样本重标 gate；不过阈值就保完整 cache，通过才调用底层 evictor。四 evictor、四模型、两 benchmark 的比较支持特定容量受限请求的保护，不支持给所有请求压缩，也不等于降低实际峰值字节。固定配置中单个保全请求可撑大全 batch，较大 batch 收益趋弱；等 memory 下训练型 evictor 可能更好。最优 budget 若包含完整保留档，“不比完整差”的一项分箱是构造恒等式，不当作经验非伤害证据。

### [Analytical Power-Aware Provisioning for Prefill-Decode Disaggregated AI Inference](https://arxiv.org/abs/2609.24639v1)

[v1 §2–5、式 (10)](https://arxiv.org/html/2609.24639v1#S3)：decode cache 的占用由等待与运行中的 prefill reservation、active decode context、额外生成 buffer 共同形成；输入输出长度的联合分布与 queueing 改变有效 batch，并决定同等吞吐的 P/D 配比。功率按分阶段负载曲线校准，属于平均 device power，不是设施峰值、联合 tail 或突发到达保证。§5 用 Qwen3-32B、每实例一张 H200、SGLang 0.5.9/Mooncake 的实际运行做有界验证；迁移、设备/模型和请求分布改变须重标，不借别的 benchmark 给配比或钱数。

### [Who Pays for the KV Cache? Attributing Shared AI Inference Spend Across Kubernetes and LLM Provider Bills](https://arxiv.org/abs/2609.24991v1)

[v1 PDF §2–3、§6–7、§9、§11](https://arxiv.org/pdf/2609.24991v1)：同一账目若同时来自 gateway 与 provider，不能以全收录代替 source 去重与 cursor 对账；leader-only 标签及回退归属是合成账单情景，而不同 meter 的差额也用真实单卡 serving 验过。H100 80GB、vLLM 0.29.0、Qwen2.5-7B-Instruct BF16、8,192 context、prefix cache、强制输出长度、贪心，注入 2–16 RPS 为会话首请求不是总完成速率；短段和同一会话 replay 无跨次误差，举例费率不是真实组织账单。Zenodo DOI 指软件制品，登记早于论文，不是同一已证更早正文，也不把软件登记改名成论文首发。[Ch70](../../../../books/part-06-ai-infrastructure/70-cost.md#共享-batch边际贡献与分摊政策要分开)已有 meter 与公平政策分工。

### [StepKV: Step-Aware KV Cache Compression for LLM Agents](https://arxiv.org/abs/2609.22158v1)

[v1 §4–6、Appendix F](https://arxiv.org/html/2609.22158v1#S5)：将历史 KV 绑定产生它的推理 step，再用后续 step 的证据重合与新 step 分数共同更新 utility，最终仍按 token 分数淘汰，不是逐 step 原子保留。Qwen2.5-7B-Instruct、Llama3.1-8B-Instruct，对比臂匹配 prompt、工具、预算、压缩日程与随机种子；三个 seed，BrowseComp-Plus 等作者任务。证据信号对迟来的依赖有用，不认证未知证据；步边界、信号提取/持久状态和选择均付费，不从该设置推出 serving tail 或任意 Agent 工作流。

### [Efficient Mixture-of-Experts with Speculative Decoding via Expert Coactivation](https://arxiv.org/abs/2609.22471v1)

[v1 §3–5](https://arxiv.org/html/2609.22471v1#S4)：优化同一验证窗口的专家 union，不是优化单 token 的 top-k。训练把负载均衡、共享专家、相邻一致性 loss 与自回归选专家结合；约 1B 总/353M active 与标准 MoE、352M dense 的有限对照解释方案改变了什么，组件组合与跨模型容量不同，不能把总体吞吐全部归于一个 loss。适用的是权重可容纳但读带宽主导的设定；另付训练、改变路由的质量回归与部署验收，未推断任意 EP 通信、GPU 或服务 SLO。

### [Robot World Models Are Not Invariant to How the Actions Are Written](https://arxiv.org/abs/2609.23252v1)

[v1 §3–5.1 / Tables 1–3、Appendix A](https://arxiv.org/html/2609.23252v1#S3)：动作联合当前 state 近似重建，只是这条轴的经验支持，不是动作编码无条件等价；作者测试还否掉其他提出的变换轴。ALOHA/PushT、三 seed、单 RTX 5090 的同轨迹对照中，跨编码降低后继检索和候选动作排序；训练平均目标能修主指标，最差一致性需另验，某一数据集仅平均不够。多步保持真动作和真状态条件，且对真 latent 的准确度随 horizon 退化；不推出闭环安全。已在 Ch25 “Action 接口”开头实际新增一段和一条 Review note，保留 canonical 原接口与真实反馈。非作者 root 已通过实际正文、相邻衔接与末注核验。

### [Validating, Not Sampling: Region-Level Robustness of Vision-Language and Vision-Language-Action Models](https://arxiv.org/abs/2609.22293v1)

[v1 方法、Results、Appendix C](https://arxiv.org/html/2609.22293v1)：Hilbert 映射加 Hölder 下界给连续扰动域分配 query，margin-aware 方法提早排除远离失效的区间；随机样本无失败不能替代下界，上界常数若估错则不能把作者验证称作无条件形式证明。六 VLM、五 VLA，亮度/旋转/组合，VLA 的 LIBERO 阈值由示教相邻控制步位移与旋转设定；同相机扰动下动作容差和视觉问答也不是同尺。无实体稳定、碰撞保证或闭环轨迹合格结论。

### [Teacher Should Think Ahead: Adaptive Continuations for Reliable On-Policy Distillation](https://arxiv.org/abs/2609.22254v1)

[v1 的 TUC、方法、评价与消融](https://arxiv.org/html/2609.22254v1)：先从学生访问状态取锚点，再按 teacher 不确定性收缩和路径偏离选择额外续写范围；正是追加的 teacher tokens 使后半段不再是原 student prefix。方差/偏差分解依赖局部条件，不证全训练无偏。Qwen3-4B→1.7B、32B→4B 的数学 pass@16 与代码 pass@1 分别报告，固定/自适应与 token-matched 局部对照支持有限 horizon；追加多分支生成和筛选仍有真实时间/计算支出。

### [1% of Tokens Can Be Enough: On Gradient Estimation in On-Policy Distillation](https://arxiv.org/abs/2609.24432v1)

[v1 §3–5、Appendix C](https://arxiv.org/html/2609.24432v1#S3)：固定 prefix，在假设的最优标量 baseline 下把 token 梯度的信号、噪声与相对估计误差分离，近似候选集可结合既有 usefulness score。与 full OPD、Prefix 和组合选择比较，含 JustRL-Nemotron／Qwen 配对的有限任务；少量位置接近完整监督不等每次都提高，极小预算的组合也并非总优。选择仍要算候选与原轨迹，训练效率与 token 监督占比分开，更不从领域评测推断临床效用。

### [KerColle: Unlocking Fine-Grained GPU Concurrency in Vision-Language-Action Models](https://arxiv.org/abs/2609.22335v1)

[v1 §3–5 / Table 5、Figures 10–13](https://arxiv.org/html/2609.22335v1#S3)：将 kernel 资源描述随 launch 带入 dispatcher，用每 SM 的占用选择互补 CTA，未见 descriptor 回默认调度。CogACT、Octo、π0.5、GRASP-VLA 的 NVIDIA RTX 4090/5090 真机 trace 经 Accel-Sim 回放，比较同样交叠输入的默认调度和静态 Warped-Slicer；小 grid 已限制 overlap，某些公平性变体反降。是模拟的新硬件行为，不把真机采 trace 当真机执行提案，不能证明 robot 控制频率、端到端延迟或厂商 GPU 已支持。官方 cs.AR Tue22 New，关联 [PACT 场次](https://pact2026.github.io/program/) 在 10 月，不把后续正式会议当更早首次公开。

### [Qwen Code v0.24.4：Managed Runtime Broker](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.4)

主要增量不是较早 [#12391](https://github.com/QwenLM/qwen-code/pull/12391) 的 in-memory 状态模型，而是本日在 03:31Z、04:11Z、04:49:36Z 首公的 [broker service](https://github.com/QwenLM/qwen-code/pull/12438/files)、[JDBC repository](https://github.com/QwenLM/qwen-code/pull/12445/files)、[attestation contract](https://github.com/QwenLM/qwen-code/pull/12447/files)。核 `RuntimeBrokerService`、`JdbcToolExecutionRepository` 与共享 schema/fixture：数据库约束及 generation fence 保持单个逻辑记录的 ownership，实际 dispatcher 结果不明确时记 UNKNOWN，不能因 lease 失效就把外部 action 当未执行；READY 也需要当前进程的可用性凭据。Raw gate 与 HTTP handler 共用 manifest，避免 handler 已挂却被前置 gate 拒绝；版本/身份不符应拒绝。作者 Java repository contract（H2、可选 MySQL）及 TypeScript TCP 案例支持局部边界，测试未重跑；不是跨重启完整 reconcile、真实远程 runtime 或端到端 exactly-once。0.24.4 release 23:15:06 北京时，不借它重写早 PR 时间。

### [Building a Testbed for Coding Agents](https://agent.minimax.io/docs/techblog/coding-agent-eval)

[官方 09-22 索引](https://agent.minimax.io/docs/techblog#2026-09-22)和正文 §01–08。局部比较要同时冻结 compaction 前的 workspace、会话、引用的 archive 与所需外部状态，才能从同一状态接续两种策略；端到端必须保留未触发 compaction 的试验，不能事后只纳触发子集。Runner 先冻结产物，再由独立环境同时验行为、回归和验收完整性；CLI 成功终态不等任务合格。作者固定源码 `14053355f39c` 只有执行入口、事件和 reporter 接缝，冷暖状态、外部 Runner、验收协议和 fork 仍是设计，不存在新 compaction 性能实测。

## 5. 缺口与下一步

自然日增量的15项、实际书稿写后、具名纠错和代表性负侧已过独立终审；普通待办为零。以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言，按具体条件定点重开。

- **Astra card／Opus 5.5 事件日期**：OpenAI [官方 card](https://deploymentsafety.openai.com/gpt-6-astra/protocolqa-open-ended)明确重算 HealthBench（旧配置有误）、新增独立的 Sol/Luna 附录、另说明部分改版评估；修订不能与旧协议分数混用，公开页只写 September 22、无适用时区。不能用 RSS 中另一公告替本页定时。Anthropic [公告](https://www.anthropic.com/claude-opus-5-5)和[card](https://www.anthropic.com/claude-opus-5-5-system-card)也只有日级，旁证约 16:24–16:31Z 已在补窗结束之后，并非该 card 最早可读的官方下界。只接受可证明北京日期的原事件时间或可信历史原件重开；不将两者计入补窗。
- **有界日期纠偏**：MiMo V2.6 的精确 PDF 工件在补窗内提交，且同日官方披露及当时可见报道支持该技术披露，不代表早期仓库或 API 最早可用时刻；既有[同题机制审阅](../../10/10/README.md#4-证据与知识整合)保持，不重列、不改邻外日报或 Books。ZCode 3.14.0 的实际上传边界纠正为更早版本事件；后续发布或记者追述不变成新修复。当前源码与官方日志不能证明过去数据是否真的删除或旧制品与当前完全等价，详见[局部核验](../_sources/daily-20260923/SUPPLEMENT_20261121.md#具名机构时点与限制)。
- **来源限制**：混元动态 Research 依授权停止，原有效证据保留，补窗不访问任何替代。Google 年级论文目录、Qwen/Z.ai 动态研究日级停止点仍缺；只用可复查官方日期列表/API/归档补对应身份或时段。

以下其余保留项历史上属于原滚动窗。

- 旧滚动窗的候选必要审阅、Books处置/实写/逐项写后和全日非作者复核原已完成；原34/29处与新增6/6处有效独立结果复用。此项不计入补查的完成判断。
- [TopoCompress26061v1](https://arxiv.org/abs/2609.26061v1)在本报原调查中的 Cross 与 monthly 记录只证明身份，未取得首公开日，因此当时未计候选、评分或 Books。后续取得 [09-23 官方 cs.NI New](https://arxiv.org/catchup?subject=cs.NI&date=2026-09-23#2609.26061)及同日 DOI 登记；依前一自然日补查规则，在[09-24 日报](../24/README.md)定点审阅。不是移动任何原候选；不采用窗后 v2。
- [ReDraft16639v3](https://arxiv.org/abs/2609.16639v3)具体事件隔离：exact-v2官方仍withdrawn/comment作者不同意，current abs为v3正文；exact-v3 abs有限缓存miss、current abs成功与recent无此ID，尚无本窗Replacement公告/正式修订授权说明。不以submitted伪造公开、不从当前正文复活v1；v2不候选/评分/Books，v3日期/恢复边界齐后只重开该事件。其他有效证据保留。
- SARA [26763v1](https://arxiv.org/html/2609.26763v1)printed中央争议：§VI-D Eq58的单调非增成本不能推出唯一全局最优，整数资源/等成本分配反例与阶段分位≠joint分位须保留。重开仅需修正定理/条件与具体反例；不据此采用普遍最优、生产tail或改Books，其他有界实验不被全盘否定。
- 原日期保留项：Opus5.5/card、Astra card、MiMoV2.6、ZCode 的原滚动窗日期证据保存；此次只更新上述可验证的身份和补窗处置，不据 sitemap 更新时间、另一制品或报道发布日期回填精确首公开时刻。
- 来源保留项：Google publications、Qwen动态Research、Z.ai动态Research的官方目录/有界替代仍没有可核的日级终点；原访问证据保留，不支持全站零命中或无遗漏。获官方日期列表/API/RSS/归档后定点恢复。Hunyuan第9条身份已由root核为旧2608.29296v1、无September revision，网页display/publicAt不新计family。
- 窗外材料：旧38与旧具名DateHold/理论/首发/修订线索已由09/22 reconciliation owner处理；[09/22正文](../22/README.md)及年级旧附件保留，本日不再次筛选/评分。HBF25782与更早IEEE LCA家族去重，只保留真实日期恢复线索。

## 6. 复核

复核者：独立复核（非作者）

结论：通过

独立核对13篇 arXiv 初版的官方公告分组、Qwen 版本与受影响协议、MiniMax Testbed 作为设计而非实测，以及日期、版本、适用边界和 Books 处置。重点二次读到原证的 TrustMOPD、冻结 KV 读出和动作重编码均未外推；Ch25 的实写、接续及审阅注记独立通过。`16937v2` 只补附加受限消融，不重计家族；Astra/Opus 日期与动态目录隔离。原40项、原窗口及有效证据不变。

补窗作者检查：V3 格式与一致性通过；本日报、补查依据及 Ch25 新段的 142 个本地链接目标/新增锚点检查无错误。原档案与补查前版本逐字一致，原40行与§4证据原块仍完全相同，限定 `git diff --check` 无空白错误。未 stage、commit 或 push；机器检查不替代独立终审。

原滚动窗复核者：`sep21_resume_v3`（本日非作者，原34项必要证据、处置与29处写后、七题摘校准及两项arXiv隔离）；`root`（非作者，旧窗新增六必要原文、owner与六处正文及邻接写后，并完成原日级复核）。原复核通过，复用范围如下：

root实际核对14个每日来源的入口、主题边界与停止范围，十二类New/Cross分组、首公开迁回与修订/撤回隔离，正式40行和40项证据、35/2/2/1处置及35处实际写后记录。复用的逐项证据身份、版本和采用命题未变化，不复审无关附件。具名负侧定点核了26662、25697、25040完整摘要和26502原始题摘：临床结果、领域适配和暂缓AI for Science没有被误作新的大模型系统机制；并核HBF较早家族、机构版本包装与日期保留项的关闭依据。其他宽库存没有被宣称全部全文独立审阅。SARA中央争议、Topo/ReDraft事件、四项机构日期和三个目录限制均有精确重开条件，不用于Books、正面保证或无遗漏声明。普通工作为0，完成表示本窗安全终态，不表示这些保留项已经获得证明。实际范围见[单一恢复笔记§4.24](../_sources/daily-20260923/date-recovery-review.md)。

V3格式/一致性、本地链接及本日改动的限定差异检查通过；机器检查不替代以上语义判断，未复现实验或验证生产SLO，未stage、commit或push。
