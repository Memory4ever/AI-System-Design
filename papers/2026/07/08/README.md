# Daily Research — 2026-07-08

**规范：** V3
**窗口：** 2026-07-07T09:00:00+08:00 ～ 2026-07-08T09:00:00+08:00
**补充窗口：** 2026-07-07 ～ 2026-07-07
**冻结候选日期：** [原报告](../_sources/daily-20260708/baseline-before-supplement-20261113.md)
**窗口说明：** 用户于 2026-11-13 明确恢复既有 Daily 只补遗漏；原小时窗口、17 个既有候选的日期/评分与有效证据保留，新材料仅按上述北京时间自然日检查，不搬移旧材料归属。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-13T13:39:13+08:00

## 1. 结论

2026-11-13增量补查已完成，root R53日级验收通过；完成态本次保存后另作实际FINAL读回。以下旧两段及旧§4只描述原小时窗成果，不扩大其历史范围。当前表102＝旧17＋新85；旧17有效层不重证据/POST。新增85的相称必要及独核已完成，处置为54项真实Books整合、25项具体已有覆盖、6项中心争议/recipe未披露隔离（04612/04681/04728/04854/04958/05114），普通来源/证据/Books待办及窄写位均为0。原4＋AB1–5共102完整arxiv题摘分流为84确定当窗潜贡献、17具体前N、04969早稿事件身份隔离1，另Meta家族；宽2879注册/488标题只作NAV，不称当天新论文或全题摘。各批日证、定点去重与全部54实际POST均已独核；准入不等作者所有结论成立。Kimi/MiMo已恢复；EdgeBench、04969及四来源历史/平台缺额精确隔离，不授正面Coverage/Evidence/Books或无遗漏。详见[本日记录](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

本窗复用并核实 489 个去重 arXiv v1 原始身份，逐条按标题与完整摘要重新判断项目贡献；旧恢复队列 20 项中，17 个材料家族通过当前门槛，3 项因仅是领域应用、局部方法包装、通用 benchmark/Agent 组合或没有改变长期设计判断而转为 pre-denominator closure。关闭结果汇总在本报告的复核结论中，不在正文伪装成候选。

17 项均达到与评分相称的证据审阅深度，并重新检查撤回/纠错信号与首次公开 owner。旧报告标记为 `Integrate` 的机制已经出现在相应 Books 正文，本次统一改为“已有覆盖”；不重复追加，也不以 evidence trace 代替正文承载。独立复核已确认候选准入、证据边界与 body anchor 闭合。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 本轮真实 GET [News RSS](https://openai.com/news/rss.xml)，1,385 item 全 pubDate 转北京时间，Jul07 两条 MUFG/AP+，完整 description 与独立核心抽查均为客户采用案例，贡献排除 | 已检查 | 只覆盖该公开发布入口，不宣全渠道无发布 |
| SRC-ANTHROPIC | 真实 [research/default/2](https://www.anthropic.com/listing/research/default/2) JSON 24 posts 逐 publishedOn；Sep09→May27，Jul09/Jul08/Jul06→Jun26 夹住本日，无 Jul07；到窗前停止 | 已检查 | 无本入口缺口，不再沿用旧403 |
| SRC-GOOGLE-AI | DeepMind真实 [page/2/](https://deepmind.google/blog/page/2/) Sep→Jun，July相关原文分别核到Jul30/29/21/16/14，未以目录仅月份造日；Google Research [page4](https://research.google/blog/?page=4) Jul15/09/07→Jun30，本日traffic原文为Maps网络干预，非本项目新模型/系统机制 | 已检查 | [Pubs](https://research.google/pubs/) 年份索引不能证明Jul07日级完整性，历史论文段隔离；Genesis科学资助主题直接范围外 |
| SRC-META-AI | 真实 [Blog page1](https://ai.meta.com/blog/?page=1)/[page2](https://ai.meta.com/blog/?page=2)，Jul07 Muse Image/Video完整核心已读，page2跨到Mar/2025停止；[Research](https://ai.meta.com/research/)只返回当前标题壳 | 已检查 | Research历史日级目录不可恢复，不从Blog推全Research零；Muse标准必要与Ch24具体已有覆盖已独核通过 |
| SRC-QWEN | 真实 [article retrieval](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US) 全日期字段读完，不依赖返回顺序；Jun23→Jul21夹住本日，无Jul07条目 | 已检查 | 不宣该API以外全渠道无发布 |
| SRC-DEEPSEEK | [主页](https://www.deepseek.com/)当前V4.1与模型研究入口、[官方updates](https://api-docs.deepseek.com/updates)明确Jul31→Apr24，无Jul07发布行 | 已检查 | 当前主页非历史逐日Research档案，未将无更新行当全研究零事件 |
| SRC-MOONSHOT | 本日实际GET真正[研究博客](https://www.kimi.com/blog/)200并读完目录日期，含同日K3.1Pro重复卡；Jul16 K3/PerceptionBench→Apr20 K2.6→Feb09/03→Jan27/22→旧2025；[原始响应](../_sources/daily-20260708/SUPPLEMENT_20261113_KIMI_BLOG_RAW.json) | 已检查 | 本入口Jul07无列表事件；不把旧Platform Blog或repo当前updated作为历史日证，不授全渠道零发布 |
| SRC-TENCENT-HUNYUAN | 既有会话平台返回CUA Stop，本轮不恢复、不换浏览器/API绕行；不以平台限制评价材料是否违规 | 受阻 | 缺Research全部列表Jul07历史片段；该源不授正面候选/Books/无遗漏；独立arXiv发现不冒该目录覆盖 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)首批Aug26/Aug14→Jun16/May20，及[公开release Markdown](https://docs.z.ai/release-notes/new-released.md)Aug26/Aug18→Jun16/Apr07夹住本日，无Jul07发布行 | 已检查 | 仅相应公开目录；CompactionRL由独立arXiv发现另核 |
| SRC-BYTEDANCE-SEED | [public_papers](https://seed.bytedance.com/en/public_papers)page1 20/247，Jul23→Jul06/Jul01→Jun30停止；[Research Blog](https://seed.bytedance.com/en/research)命中Jul07 EdgeBench，具名项目/Blog完整核心及一次artifact metadata均实际核 | 已检查 | [EdgeBench项目](https://edge-bench.org/)另标Jul02，目录Jul06/BlogJul07，未证Jul07独立新release或revision；该家族日期/事件身份隔离，不评分或搬归属 |
| SRC-BAIDU-ERNIE | 旧blog路由现重定向主页后，实际恢复[Research](https://ernie.baidu.com/research/)完整当前列表，Nov11/09/05→May09/Apr30/Apr15→旧2025，未见Jul07 | 已检查 | 无本目录缺口，不把首页少量Latest冒完整目录 |
| SRC-XIAOMI-MIMO | [主页](https://mimo.xiaomi.com/)Paper8项最新Jun29；无日期Blog15项均定点恢复实际article/iframe body日期或明确窗外月份：V2-Flash Dec16、HSS/Safety Dec22 2025；V2Pro/Omni/TTS Mar18，V2.5 ASR/TTS Apr2026、V2.5 Apr22/Pro Apr27、inference May30、Code Jun10、TileRT Jun08、V2.6 Sep22/tool-call Sep27；[routes](../_sources/daily-20260708/SUPPLEMENT_20261113_MIMO_ROUTES_RAW.json)、[iframe原件](../_sources/daily-20260708/SUPPLEMENT_20261113_MIMO_BODIES_RAW.json) | 已检查 | 本列文章均窗外，不为已明确月份追时秒。另旧blog1只是演示/通用model-description，无新研究增量、日期未核即关闭，不用视频或嵌入日期作文章日；不授全渠道零发布 |
| SRC-MINIMAX | [Blog](https://www.minimax.io/blog)15 cards Jul31→Jun09夹住本日；[Agent Techblog Markdown](https://agent.minimax.io/docs/techblog.md)9个日期组Sep19～Nov05完整字段，无Jul07 | 已检查 | 当前Agent目录没有Jul07历史切片，不能据当前起点宣该历史段无事件 |
| SRC-ARXIV | 原小时窗489身份/17候选有效层仅作去重不重审。新增Jul07注册窗`2026-07-06T16:00:00Z`～`2026-07-07T15:59:59Z`，`arxiv.content`查询三页1000/1000/879；2879登记只NAV，主题辅助488标题。主题为基础模型训练/推理/通信、multimodal生成、WorldModel/VLA、Agent/RAG/安全，配合官方July cs.CL列表及提交窗相关标题有界查漏；实际首批4＋AB1–5共102完整题摘，逐批准入校准后停止，不扩整类/整月为逐项队列 | 已检查 | 84新增arxiv候选联合日证/同键去重、当前notice与相称必要均已核；04969早稿事件身份另隔离，不授全球首公开或全分类召回。查询与停止依据见[原始NAV](../_sources/daily-20260708/SUPPLEMENT_20261113_NAV.json)及本日记录 |
| 表外：[EdgeBench官方artifacts](https://github.com/ByteDance-Seed/EdgeBench) | Jul07 Blog“now open-sourced 51 tasks”具名触发；一次GET releases/tags与[作者HF dataset metadata](https://huggingface.co/api/datasets/ByteDance-Seed/EdgeBench)，releases仅Oct30 task-blobs、tags2项不带公开日期，HF createdJun24/modifiedJul27 | 已检查 | 不能证明Jul07独立artifact发布；不由commit/created代实际公开，也不遍历全部commits或数据附件 |
| SRC-OPENREVIEW | 04969早稿信号定点触发[同题forum](https://openreview.net/forum?id=jTnWdO7Ld4)及其PDF；二者当前browser verification，精确api2 notes GET403；作者与root均已实际核该限制，不换通道重试 | 受阻 | 缺该family早稿公开日期/版本及Jul07独立实质事件关系；不列确定新窗候选，不评分/Books，不把受阻当已审重复；恢复条件见§5 |

按需来源仅上述具名OpenReview触发；EdgeBench官方artifact定点查核另见表外行，未扩大为会议/项目全站扫描。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Is Your NPU Ready for LLMs? Dissecting the Hidden Efficiency Bottlenecks in Mobile LLM Inference](https://arxiv.org/html/2607.05475v1) | 2026-07-08T08:00:00+08:00 | Mobile backend choice is phase dependent: prefill exposes large compute-dense shapes that can fit NPU strengths, while single-token decode exposes small dynamic kernels and memo…；`2+3+3=8` | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM`，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Akashic: A Low-Overhead LLM Inference Service with MemAttention](https://arxiv.org/html/2607.05708v1) | 2026-07-08T08:00:00+08:00 | Instead of rewriting full memory or independently summarizing fixed segments, MemAttention compacts one bounded chunk and reconciles it against a small related set before commit…；`3+3+2=8` | 深入完成 | 已有覆盖：`AGENT-MEMORY`，[Ch77](../../../../books/part-07-agent/77-memory.md) |
| [SpanUQ: Span-Level Uncertainty Quantification for Large Language Model Generation](https://arxiv.org/html/2607.05721v1) | 2026-07-08T08:00:00+08:00 | The paper shows that a model-specific white-box probe can jointly identify semantic spans and rank uncertainty under its factual-English benchmark; it does not turn probe output…；`3+3+3=9` | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Think Before You Grid-Search: Floor-First Triage for LLM Serving](https://arxiv.org/html/2607.05876v1) | 2026-07-08T08:00:00+08:00 | Replace immediate grid search with a versioned resource vector for weight/KV bytes, FLOPs, communication bytes/messages and capacity; compute optimistic and no-overlap bounds, i…；`2+3+3=8` | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [PolicyShiftGuard: Benchmarking and Improving Policy-Adaptive Image Guardrails](https://arxiv.org/html/2607.05910v1) | 2026-07-08T08:00:00+08:00 | Treat moderation as a relation between content evidence and a versioned runtime policy, not an intrinsic image label. Randomize policy presentation to remove slot shortcuts, the…；`3+2+3=8` | 深入完成 | 已有覆盖：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [MoWorld: A Flash World Model](https://arxiv.org/html/2607.06216v1) | 2026-07-08T08:00:00+08:00 | Authors report a 14B MoE video world model with history selection, few-step causal distillation and NPU execution optimizations under their visual/system benchmark; this does no…；`3+3+2=8` | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [Diagnosing Semantic Handoff Failures in Agent-Orchestrated Vision-Language-Action Skill Composition](https://arxiv.org/html/2607.06256v1) | 2026-07-08T08:00:00+08:00 | The authors show a large clean-snapshot versus chained-rollout gap for the same checkpoints and trace failures to readiness/grounding/control under a small BEHAVIOR-1K pilot; th…；`3+3+3=9` | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA`，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [AlayaWorld: Long-Horizon and Playable Video World Generation](https://arxiv.org/html/2607.06291v1) | 2026-07-08T08:00:00+08:00 | A proposed full-stack route combines autoregressive video generation with explicit camera/geometry cache, compressed history, rollout-error replay and distilled sampling to purs…；`2+3+2=7` | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [Estimating Uncertainty from Reasoning: A Large-Scale Study of Multi- and Crosslingual MCQA Performance in LLMs](https://arxiv.org/html/2607.06327v1) | 2026-07-08T08:00:00+08:00 | The authors report multilingual MCQA correlations under their nine-model/22-language contract; results concern correctness discrimination of elicited reasoning and do not establ…；`2+2+3=7` | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [ActionCache: Training-Free Acceleration for Vision-Language-Action Models with Action Caching and Refinement](https://arxiv.org/html/2607.06370v1) | 2026-07-08T08:00:00+08:00 | Authors report action-head latency/success trade-offs for pi_0.5 and GR00T-N1.6 on their simulation and real-robot contracts; they do not prove cached actions remain safe under …；`3+2+2=7` | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA`，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [SIEVE: Structure-Aware Data Selection for Imitation Learning with VLA Models](https://arxiv.org/html/2607.06442v1) | 2026-07-08T08:00:00+08:00 | Authors report that SIEVE-selected subsets can outperform full-data training in their VLA/simulator contracts; they do not establish that discovered clusters are true skills or …；`3+3+3=9` | 深入完成 | 已有覆盖：`TRAIN-DATA`，[Ch27](../../../../books/part-04-training-system/27-data.md) |
| [FreqDepthKV: Frequency-Guided Depth Sharing for Robust KV Cache Compression in Long-Context LLM Inference](https://arxiv.org/html/2607.06519v1) | 2026-07-08T08:00:00+08:00 | Exploit adjacent-layer correlation without assuming uniform redundancy: share low-frequency depth components, retain sparse layer-specific residuals, and route each head among s…；`3+2+2=7` | 深入完成 | 已有覆盖：`INFER-KV-CACHE`，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [DepthWeave-KV: Token-Adaptive Cross-Layer Residual Factorization for Long-Context KV Cache Compression](https://arxiv.org/html/2607.06523v1) | 2026-07-08T08:00:00+08:00 | Represent neighboring-layer K/V with shared low-rank bases, then allocate token-specific residual rank from online attention-output error rather than a uniform cache budget; fus…；`3+2+2=7` | 深入完成 | 已有覆盖：`INFER-KV-CACHE`，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [RynnWorld-Teleop: An Action-Conditioned World Model for Digital Teleoperation](https://arxiv.org/html/2607.06558v1) | 2026-07-08T08:00:00+08:00 | Authors report policy gains from mixed real and generated data and feasibility of synthetic-only transfer on their tasks; they do not prove the generated video is a physically v…；`3+3+2=8` | 深入完成 | 已有覆盖：`TRAIN-DATA`，[Ch27](../../../../books/part-04-training-system/27-data.md) |
| [RynnWorld-4D: 4D Embodied World Models for Robotic Manipulation](https://arxiv.org/html/2607.06559v1) | 2026-07-08T08:00:00+08:00 | Co-generate appearance, depth and optical flow so predictive state carries geometry and motion, then expose internal predictive features to a one-forward policy instead of placi…；`3+2+2=7` | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA`，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Vision as Unified Multimodal Generation](https://arxiv.org/html/2607.06560v1) | 2026-07-08T08:00:00+08:00 | Convert heterogeneous annotations into a shared sample contract—visual inputs, natural-language task/schema instruction, and a text/image/mixed response that can be deterministi…；`3+3+3=9` | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Lift3D-VLA: Lifting VLA Models to 3D Geometry and Dynamics-Aware Manipulation](https://arxiv.org/html/2607.06564v1) | 2026-07-08T08:00:00+08:00 | Authors report simulation, real-task and OOD gains under their sensor/task contract; synthesized point clouds, depth sensors and 25-rollout simulator slices do not prove general…；`2+2+3=7` | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA`，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Introducing Muse Image and Muse Video](https://ai.meta.com/blog/introducing-muse-image-muse-video-msl/) | 2026-07-07 | RL中工具/局部编辑或重启，以及文字/视觉合计推理预算的内部消融；`2+2+2=6` | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，workflow与UniT相邻机制；不据产品名追加 |
| [Trust Region Policy Distillation](https://arxiv.org/html/2607.04751v1) | 2026-07-07 | 概率空间proximal teacher给sampled log-ratio负侧下界，固定behavior后clipped重用rollout；`2+1+2=5` | 深入完成 | 整合：`TRAIN-SFT`，[Ch29](../../../../books/part-04-training-system/29-sft.md) PowerOPD之后；本轮实际POST R6通过 |
| [Rethinking On-Policy Self-Distillation for Thinking Models](https://arxiv.org/html/2607.05184v1) | 2026-07-07 | privileged teacher可能压低有效fork与长budget质量，标记变化不等唯一因果；`2+2+2=6` | 标准完成 | 已有覆盖：`TRAIN-SFT`，[Ch29](../../../../books/part-04-training-system/29-sft.md)的privilege/学生取证/fork分责 |
| [CompactionRL: Reinforcement Learning with Context Compaction for Long-Horizon Agents](https://arxiv.org/html/2607.05378v1) | 2026-07-07 | summary/task同终奖、token分母与后继token跨度校正；`2+2+2=6` | 深入完成 | 整合：`TRAIN-PPO`，[Ch32](../../../../books/part-04-training-system/32-ppo.md) information-time之后；本轮实际POST R6通过 |
| [Adaptive Space-efficient Collectives for Dynamic and Unstructured Sparsity on GPU Platforms](https://arxiv.org/html/2607.04676v1) | 2026-07-07 | 无损稀疏归约沿程增密，Pici及link/phase-aware sparse-dense选择；`2+2+2=6` | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING`，[Ch36](../../../../books/part-04-training-system/36-distributed-training.md) DynamiQ之后；本轮实际POST R6通过 |

| [Tightening the Score Matching Gap for Diffusion Models](https://arxiv.org/html/2607.04442v1) | 2026-07-07 | score regularity与逆过程收缩收紧低noise生成误差界；`2+1+2=5` | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 本轮受限机制段；实际POST R13通过
| [Flash-BoN: Instant Drafts for Inference-Time Scaling in Diffusion Models](https://arxiv.org/html/2607.04461v1) | 2026-07-07 | 内部近似预览联合校准、verifier全费与缓存续算的有条件BoN；`2+2+2=6` | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 内部preview分支；本轮实际POST R9通过
| [Operator-on-F complements value-equivalence: a planning-time diagnostic for latent world models](https://arxiv.org/html/2607.04464v1) | 2026-07-07 | latent pushforward operator区分observable与value equivalence；`2+1+2=5` | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) query closure/heldout probe+planning及operator-v-value，R11具体NC
| [Don&#39;t Commit Alone: Joint Token Commitment in Diffusion Large Language Models](https://arxiv.org/html/2607.04469v1) | 2026-07-07 | 选中集合经learned marker条件化共享末层重算后commit；`2+2+2=6` | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) learned marker集合条件化分支；实际POST R9通过
| [Transplanting, inverting, and preventing a misalignment persona: method-conditional emergent misalignment in Qwen2.5](https://arxiv.org/html/2607.04510v1) | 2026-07-07 | LoRA/fullFT与诱导数据交互，移除persona方向可能反向增加风险；`2+2+2=6` | 深入完成 | 整合：`TRAIN-SFT`，[Ch29](../../../../books/part-04-training-system/29-sft.md) 本轮受限机制段；实际POST R13通过
| [Constrained Flow Matching via Lagrangian Dual Flows](https://arxiv.org/html/2607.04513v1) | 2026-07-07 | dual co-state替代每步非线性约束flow projection的条件；`2+1+2=5` | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 本轮受限机制段；实际POST R13通过
| [VLA Grounder: Language-Conditioning Space Optimization for Black-Box VLA Models](https://arxiv.org/html/2607.04517v1) | 2026-07-07 | 冻结VLA后仍可用任务回报训练language-conditioning接口；`2+1+2=5` | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA`，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 外部语言policy/冻结动作执行分责 |
| [Language Models Represent and Transform Concepts with Shared Geometry](https://arxiv.org/html/2607.04525v1) | 2026-07-07 | context concept displacement跨模型几何检验静态表示假设；`2+1+2=5` | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION`，[Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) context位移场关系/heldout迁移，R19实际POST |
| [Measuring Harness-Induced Belief Divergence in Multi-Step LLM Agents](https://arxiv.org/html/2607.04528v1) | 2026-07-07 | 固定task/model的harness可改变belief arrival/growth路径；`2+2+2=6` | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 本轮受限机制段；实际POST R13通过
| [Obey, Diverge, Collapse: Blind Obedience to Incorrect Instructions Drives Code LLMs to Irrecoverable Code Semantic Collapse](https://arxiv.org/html/2607.04537v1) | 2026-07-07 | 识别错指令与生成时服从/损坏后的恢复不能合并验收；`2+2+2=6` | 标准完成 | 已有覆盖：`AGENT-REFLECTION`，[Ch80](../../../../books/part-07-agent/80-reflection.md) 诊断/执行/验收与有界retry分责，R10具体NC
| [Mask2Real-WM: Segmentation Masks as a Sim-to-Real Bridge for Controllable Dexterous World Models](https://arxiv.org/html/2607.04546v1) | 2026-07-07 | mask dynamics与renderer分责，独立验joint动作条件与外观迁移；`2+2+2=6` | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) mask dynamics/real renderer，R17实际POST |
| [A Few Teacher Steps Go a Long Way: Cost-Efficient On-Policy Data Augmentation for Agent Post-Training](https://arxiv.org/html/2607.04574v1) | 2026-07-07 | uniform前缀采样的长度权重与teacher生成/保留两费用轴；`2+2+2=6` | 深入完成 | 整合：`TRAIN-SFT`，[Ch29](../../../../books/part-04-training-system/29-sft.md) TeacherText后的采样/双费用轴；实际POST R9通过
| [Progressive Disclosure for LLM-Maintained Wiki Knowledge Bases: a Preregistered Ablation](https://arxiv.org/html/2607.04576v1) | 2026-07-07 | 冻结page body下检验真实access、名义索引费与质量评委失效；`2+2+2=6` | 深入完成 | 整合：`AGENT-RAG`，[Ch76](../../../../books/part-07-agent/76-rag.md) 本轮受限机制段；实际POST R13通过
| [Attention Limited Reward Learning](https://arxiv.org/html/2607.04590v1) | 2026-07-07 | attention/gap/default混杂下pairwise偏好标签不可识别；`2+1+2=5` | 深入完成 | 整合：`TRAIN-RLHF`，[Ch31](../../../../books/part-04-training-system/31-rlhf.md) attention×gap/default识别边界，R19实际POST |
| [TORINO: Token Reduction via Interpretable Concept Overlap in Vision-Language Models](https://arxiv.org/html/2607.04593v1) | 2026-07-07 | SAE active-concept overlap驱动视觉token预算而非仅attention；`2+1+2=5` | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION`，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) overlap组/预算截断，R17实际POST |
| [Do All Visual Tokens Matter Equally? Object-Evidence Preserving Token Merging for Vision-Language Retrieval](https://arxiv.org/html/2607.04605v1) | 2026-07-07 | 训练object prior保留late-interaction未来query可选择的证据；`2+1+2=5` | 深入完成 | 整合：`AGENT-RAG`，[Ch76](../../../../books/part-07-agent/76-rag.md)，实际POST R25 |
| [SEAM: Smooth Execution of Action-Chunked Motion for Vision-Language-Action Policies](https://arxiv.org/html/2607.04609v1) | 2026-07-07 | 用上一动作chunk未执行尾部解析修正新chunk接缝；`2+1+2=5` | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA`，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，实际POST R25 |
| [StructuredEdit: Constraint-Aware Graphic Design Editing via Differentiable Parameter Propagation](https://arxiv.org/html/2607.04612v1) | 2026-07-07 | 参数化图形编辑用可微rasterizer连接约束与优化；`2+1+2=5` | 争议 | 暂缓：离散JSON→参数梯度桥与validity/过滤分母未闭，不正面采用或Books |
| [Governed Individuation: Cryptographically Decoupling an Agent's Learning from Its Authority](https://arxiv.org/html/2607.04613v1) | 2026-07-07 | boot identity/effect gate限制可学习policy的执行权；`2+2+2=6` | 深入完成 | 整合：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，实际POST R27 |
| [CARD: Cross-component Audio Representation Distillation for Encoder-Free Audio Captioning](https://arxiv.org/html/2607.04619v1) | 2026-07-07 | teacher感知/语义信号分责到projector/LLM的蒸馏接口；`2+1+2=5` | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION`，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，实际POST R25 |
| [Can LLMs Really Recover Microservice Failures? A Recovery-Aware Evaluation of Diagnosis-to-Action Reasoning](https://arxiv.org/html/2607.04623v1) | 2026-07-07 | 诊断正确不等于恢复动作可执行，分开评价目标与行动；`2+2+2=6` | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING`，[Ch78](../../../../books/part-07-agent/78-tool-calling.md) outcome/recovery affordance/attempt correctness+effect，R12具体NC
| [PixelPilot: Scalable Vision-Language-Action Models for End-to-End Autonomous Driving](https://arxiv.org/html/2607.04637v1) | 2026-07-07 | image-plane计划由确定3D lift消费的sensor/action接口；`2+1+2=5` | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA`，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，实际POST R25 |
| [Wrong Before Right: Late Rescue and Interface Failure in Aligned Language Models](https://arxiv.org/html/2607.04640v1) | 2026-07-07 | 中层错误dip与末层rescue分离结构压缩/量化影响；`2+1+2=5` | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION`，[Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) intact-dip与结构损伤/读出边界，R19实际POST |
| [Retroactive Chain-of-Thought (RetroCoT): Forensic Reconstruction Prompts as a Safety Diagnostic Across Model Generations](https://arxiv.org/html/2607.04645v1) | 2026-07-07 | forensic register与continuation安全诊断的可见信息差额；`2+2+2=6` | 深入完成 | 整合：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，实际POST R27 |
| [KAM-WM: Kinematic Affordance Maps from Latent World Models for Robot Manipulation](https://arxiv.org/html/2607.04652v1) | 2026-07-07 | 冻结video一步latent velocity作episode固定动作条件，非metric motion；`2+1+2=5` | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA`，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，实际POST R25 |
| [Enhancing Video Physical Consistency via Role-aware Joint Training and Modality-decoupled Denoising](https://arxiv.org/html/2607.04653v1) | 2026-07-07 | 各模态训练噪声时钟独立与auxiliary loss cosine annealing；`2+1+2=5` | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) jointaux/目标争用/独立noise支持，root具体NC通过 |
| [Do Vision-Language-Action Models Mean What They Say? On the Role of Faithfulness in Embodied Reasoning](https://arxiv.org/html/2607.04681v1) | 2026-07-07 | embodied推理功能性与faithfulness分开，critic仅作行为proxy；`2+2+2=6` | 争议 | 暂缓：Prop1结构中介不推出语义必要性，E[c]/E[-logc]桥未闭；不作正面faithfulness/Books，root中心H通过 |
| [Does It Fail to See or Fail to Know? Attributing Errors in Vision-Language Models](https://arxiv.org/html/2607.04683v1) | 2026-07-07 | predecode视觉tokens与prompt states分辨错误来源；`2+1+2=5` | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION`，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 表示证据-v消费失败及自产repair非新观察，root具体NC通过 |
| [ToolFailBench: Diagnosing Tool-Use Failures in LLM Agents](https://arxiv.org/html/2607.04686v1) | 2026-07-07 | tool-needed/no-tool对照区分skip/ignore/fabrication失败；`2+2+2=6` | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING`，[Ch78](../../../../books/part-07-agent/78-tool-calling.md) necessity/no-tool及真实result对答案贡献，R12具体NC

| [Hierarchical Evidence-Driven Reasoning for Long Document Understanding](https://arxiv.org/html/2607.04625v1) | 2026-07-07 | 逐页有序label与schema/evidenceF1/answer分账，child丢弃与root负页backup；`2+2+2=6` | 深入完成 | 整合：`AGENT-RAG`，[Ch76](../../../../books/part-07-agent/76-rag.md) 有序page labels与各自query独立筛选/根问负页后备；R37实际POST |
| [RSPO: Reward-Swap Policy Optimization for Multi-Turn LLM Agents](https://arxiv.org/html/2607.04713v1) | 2026-07-07 | process-reward轨迹采样与outcome优化目标交换；`2+2+2=6` | 深入完成 | 整合：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md) dense proposal/outcome learner分责，实际POST R30 |
| [FORGE: Research-Trajectory Hijacking Attacks on Deep Research Agents](https://arxiv.org/html/2607.04718v1) | 2026-07-07 | 协调多文档可劫持deepresearch规划轨迹；`2+2+2=6` | 深入完成 | 整合：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，实际POST R27 |
| [What You See Is What You Get: Observation-Aligned Supervision for Chart-to-Code Generation](https://arxiv.org/html/2607.04726v1) | 2026-07-07 | chart inverse不唯一时改以可观测stats监督；`2+1+2=5` | 深入完成 | 整合：`TRAIN-SFT`，[Ch29](../../../../books/part-04-training-system/29-sft.md) observable-target监督等价类，实际POST R30 |
| [Dashboard2Code: Evaluating Multimodal Models on Reconstructing Interactive Dashboards](https://arxiv.org/html/2607.04727v1) | 2026-07-07 | 交互后Plotly JSON分Style/Data/Type/Text验收；`2+1+2=5` | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) native/runtime-state与行为/截图分账，root具体NC通过 |
| [Turning Off-Policy Tokens On-Policy: A Plug-in Approach for Improving LLM Alignment](https://arxiv.org/html/2607.04728v1) | 2026-07-07 | accepted token单位权重与rejected IS的onpolicy surrogate；`2+1+2=5` | 争议 | 暂缓：接受子集分布正确不推出Eq10混合权重无偏/原误差界，具名两token反例；不正面Books，root中心H通过 |
| [When Does High-CFG Diffusion Inversion Fail? A Controlled Study of Prompt--Latent Interactions](https://arxiv.org/html/2607.04731v1) | 2026-07-07 | 固定已知latent控制prompt交互下高CFG反演失效；`2+1+2=5` | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 反演/重放guidance日程身份，实际POST R32 |
| [Spatial Attention: Adapting Execution Horizons for Diffusion Policies via Observation Sensitivity](https://arxiv.org/html/2607.04739v1) | 2026-07-07 | 观察likelihood敏感度调chunk horizon，固定采样预算；`2+1+2=5` | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA`，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 离线敏感度标签/在线forecast-prefix，实际POST R32 |
| [Direct Model State Migration for Elastic Training of Large Language Models](https://arxiv.org/html/2607.04749v1) | 2026-07-07 | 直接GPU模型state迁移替代弹性训练重checkpoint；`2+2+2=6` | 深入完成 | 整合：`TRAIN-CHECKPOINT`，[Ch35](../../../../books/part-04-training-system/35-checkpoint.md) GPU Refer/virtualrank计划迁移，实际POST R32 |
| [Non-asymptotic Convergence of Stochastic Gradient Descent in Score-based Generative Models](https://arxiv.org/html/2607.04775v1) | 2026-07-07 | SGD score目标与schedule权重的非渐近误差条件；`2+1+2=5` | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) lambda/q支持与优化-vscore分责，实际POST R32 |
| [Non-Asymptotic Error Bounds for SMC with Biased Proposals: Application to Conditional Diffusion Sampling](https://arxiv.org/html/2607.04780v1) | 2026-07-07 | SMC biased proposal的初始化/离散/score/kernel/有限N误差拆分；`2+1+2=5` | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) learned-target-vsampler两类误差/有限近似资格，root具体NC通过 |
| [A Temporal Reasoning Benchmarking Framework for LRMs via Difficulty-controlled and Dynamic Test Generation](https://arxiv.org/html/2607.04784v1) | 2026-07-07 | 动态interval CSP控制难度，trace validity与answer correctness分验；`2+1+2=5` | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 全premise支持-v声明依赖与结论/解析分账；root具体NC |
| [LILAC: Layer-Wise Independent LoRAs and Cascaded Conditioning for Multi-Concept Customization of Diffusion Models](https://arxiv.org/html/2607.04801v1) | 2026-07-07 | 单LoRA活跃的顺序image-layer conditioning替参数合并；`2+1+2=5` | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 串行单adapter/条件composite-v权重合并；R34实际POST |
| [CAC-VLA: Context-Gated Action Conditioning for Vision-Language-Action Models](https://arxiv.org/html/2607.04816v1) | 2026-07-07 | 同OAT latent作target/conditioning与expert直接query读口隔离；`2+1+2=5` | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA`，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 同OAT latent训练GT条件→部署预测与独立horizon；R34实际POST |
| [Layer-Parallel Inference Reduces Encrypted Nonlinear Depth in Transformers](https://arxiv.org/html/2607.04819v1) | 2026-07-07 | layer nonlineardepth与block近似分开，FHE只模拟评价；`2+2+2=6` | 深入完成 | 整合：`INFER-TENSORRT-LLM`，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 未实现FHE分析中的非线性depth-v总work；R34实际POST |
| [Pretraining Curricula Enable Selective Fine-tuning](https://arxiv.org/html/2607.04846v1) | 2026-07-07 | 不平衡curriculum对circuit disentangle及selective FT的控制；`2+1+2=5` | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING`，[Ch28](../../../../books/part-04-training-system/28-pretraining.md) 相同阶段终点不代表后续可训练性及曝光分母分账；root具体NC |
| [CARL: Constraint-Aware Reinforcement Learning for Planning with LLMs](https://arxiv.org/html/2607.04854v1) | 2026-07-07 | 约束/非约束输出distribution差异作planning reward；`2+2+2=6` | 争议 | 暂缓：RCA总reward/独立KL两入口的advantage、sample与stopgrad更新未唯一披露；只报告局部对照，不采用精确recipe/Books，重开见§4 |

| [Input Pathways Shape Few-Shot, Not Zero-Shot, Binding in Tiny Transformers: A Fully-Enumerable Study](https://arxiv.org/html/2607.04926v1) | 2026-07-07 | information-matched tiny transformer输入路径/readability控制与readout/binding分解，可能改变从decodable推compositional的判断；`2+1+2=5` | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION`，[Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) 信息可读/功能消费/heldout组合泛化分验；root具体NC |
| [DSWAM: A Dual-System World Action Foundation Model for Fine-Grained Robot Manipulation](https://arxiv.org/html/2607.04927v1) | 2026-07-07 | video/action共训但部署只action、可选planner对default WAM及matched VLA比较，可能分开world监督与未来video推理必要性；`2+2+2=6` | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA`，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 训练future监督-v部署action与闭环分责；root具体NC |
| [Look-Ahead-Freedom as Temporal Non-Interference: A Verifiable Correctness Property for Backtesting and Agentic Trading Pipelines](https://arxiv.org/html/2607.04958v1) | 2026-07-07 | availability而非reference time的temporalNI与value-independent type/effect片段，可能改变Agent retrieval/AI评价无泄漏的可验证条件；`2+1+2=5` | 争议 | 暂缓：causal resample不足以推出输出availability单调的具名桥；只报告提案/局部checker比较，重开见§4 |
| [STAPO: Selective Trajectory-Aware Policy Optimization for LLM Agent Training](https://arxiv.org/html/2607.04963v1) | 2026-07-07 | state-relative normalized entropy定位trajectory-neglect，trajectory reward与independent penalty分账，可能改变长轨迹step权重；`2+2+2=6` | 深入完成 | 整合：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md) state-relative entropy选择及full-vmasked两项约束；R37实际POST |
| [Qantara: Bridge-Flow Training for Multi-Paradigm JEPA Control](https://arxiv.org/html/2607.04978v1) | 2026-07-07 | 同checkpoint state-bridge/action-flow、noise-square边缘训练vs内部控制，三个推理consumer共享权重，改变训练接口与部署选择；`2+2+2=6` | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) 同checkpoint多consumer与边缘训练耦合；R37实际POST |
| [Knowledge Knows, Verbalization Tells: Disentangling Latent Directions for Mathematical Solvability in LLMs](https://arxiv.org/html/2607.05013v1) | 2026-07-07 | solvability knowledge与verbalization两方向及activation干预，可能分辨abstention提升来自知识还是表达；`2+1+2=5` | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION`，[Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) 标签读出/条件干预与实际行为、副损分账；root具体NC |
| [TimeThink: Reasoning with Time for Video LLMs](https://arxiv.org/html/2607.05089v1) | 2026-07-07 | reasoning时段clue作为process-reward单位、与outcome联合，区别仅最终answer奖励及frame选择；`2+2+2=6` | 深入完成 | 整合：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md) interval maxIoU/step-global与think-answer信号分配；R40实际POST |
| [Communication-Aware Placement and Pruning for Efficient Mixture-of-Experts Inference](https://arxiv.org/html/2607.05116v1) | 2026-07-07 | coactivation placement与通信-算力调节/有损routing pruning联合质量资源frontier，不能只按balancedexpert量优化；`2+2+2=6` | 深入完成 | 整合：`MODEL-MOE`，[Ch21](../../../../books/part-02-model/21-moe.md) device组有损执行函数/scoremass-v质量，系统实现留runtime；R40实际POST |
| [Agent Data Injection Attacks are Realistic Threats to AI Agents](https://arxiv.org/html/2607.05120v1) | 2026-07-07 | 非指令的ID/origin/toolformat被当可信metadata驱动effect，instruction-only防御未覆盖的数据authority混淆；`2+2+2=6` | 深入完成 | 整合：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) canonical结构-vLLM数据视图与字段nonce-v集合成员；R40实际POST |
| [Green for Go, Red for No: Visual Grounding via Semantic Segmentation for VLA Navigation Policies](https://arxiv.org/html/2607.05122v1) | 2026-07-07 | segmentation降低waypointerror但主要缩路径、normalized error未改善，纠正把颜色grounding当更好推理的归因；`2+1+2=5` | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA`，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) waypoint误差/path长度与目标进展混杂；R40实际POST |
| [Latent Programming Horizons in Coding Agents](https://arxiv.org/html/2607.05188v1) | 2026-07-07 | 同轨迹当前/未来编辑性质probe与跨benchmark迁移，区分事后可读/未来commit前信号，不授预知/执行真值；`2+1+2=5` | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION`，[Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) 早终态可读非实际算法/未来规划；root具体NC |
| [When Claws Remember but Do Not Tell: Stealthy Memory Injection in Persistent Personal Agents](https://arxiv.org/html/2607.05189v1) | 2026-07-07 | 单email、无runtime反馈的memory写入+可见stealth+后续effect三阶段、proxy训练与真实IMAP/SMTP链，改变只看当轮响应的安全检验；`2+2+2=6` | 深入完成 | 已有覆盖：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) 持久写入/可见披露/未来行为与旧记忆authority分账；root具体NC |
| [EvoAgentBench: Benchmarking Agent Self-Evolution via Ability Transfer](https://arxiv.org/html/2607.05202v1) | 2026-07-07 | 每test均有verifiedtrain-side Ability support，分开encoding/routing/uptake，纠正只聚合成功率的selfevolution判断；`2+2+2=6` | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 已知train支持与curator routing诊断；R43实际POST |
| [MoP-JEPA: Hard-Assigned Predictor Mixtures for Stochastic JEPA World Models](https://arxiv.org/html/2607.05238v1) | 2026-07-07 | hard-assigned多predictor提供可枚举mode而非latent mean，codebook/shuffle/routeprecision控制抑制coveragefreehold，改变planner transition合同；`2+2+2=6` | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) hardwinner多输出与route存在/执行分验；R43实际POST |
| [Localized LoRA-MoE: Block-wise Low-Rank Experts With Adaptive Routing](https://arxiv.org/html/2607.05114v1) | 2026-07-07 | cell-local输入的独立routing改变参数更新可见性，强parity有反例、尾误差界证明桥缺层且实验gate输入不一致；`2+1+2=5` | 争议 | 暂缓：理论/对应实证资格中心争议，仅留架构提案，不正面采用或Books |
| [Claim-Level Rubric Rewards for Video Caption Reinforcement Learning](https://arxiv.org/html/2607.05150v1) | 2026-07-07 | partial reference之外supported claim降权及recall残余cap，避免闭reference/冗长奖励混同；`2+2+2=6` | 深入完成 | 整合：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md) partial-reference残余降权及recall cap；R43实际POST |
| [AgentGym2: Benchmarking Large Language Model Agents in De-Idealized Real-World Environments](https://arxiv.org/html/2607.05174v1) | 2026-07-07 | 隐藏信息/工具发现/偏差信息三idealized反事实，分验发现与后继流程；`2+1+2=5` | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) gold与实际可得信息/工具、固定predicates验收分账；root具体NC |

| [Is the Geometry Doing the Work? An Operating-Point Audit of Hierarchy in Hyperbolic Vision-Language Models](https://arxiv.org/html/2607.05268v1) | 2026-07-07 | curvature参数/看似层级不证明几何在起作用 → dimensionless operating point、cone活动及shuffle/受控关停区分 → 核几何声明的真实资源；`2+2+2=6` | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION`，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) c/radius operatingpoint与shuffle-null/native方向差额；R43实际POST |
| [Adaptive Inference Batching using Policy Gradients](https://arxiv.org/html/2607.05272v1) | 2026-07-07 | singleGPU batching temporal选择已有强启发 → 多异构GPU routing分流解除HoL的模拟受控边界 → 学习调度应优先何种组合资源；`2+1+2=5` | 标准完成 | 已有覆盖：`INFER-SCHEDULING`，[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) 异构shape/HoL路由与模拟非真实SLO；root具体NC |
| [Erasing Without Collateral Damage: Precise Concept Removal in Diffusion Models](https://arxiv.org/html/2607.05274v1) | 2026-07-07 | raw targetdirection连带删共享结构 → retainedanchor子空间感知的value编辑与shrink → 删保预算应依保留支持而非裸target；`2+1+2=5` | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) retained二阶矩方向与rawtarget gate分开；R46实际POST |
| [Untrusted Content Masking for Web Agents with Security Guarantees](https://arxiv.org/html/2607.05277v1) | 2026-07-07 | 网页视觉混合可信/非可信使隔离失效 → DOM来源先mask再sandbox权限分工 → agent看页面之前重建信任边界；`2+2+2=6` | 深入完成 | 整合：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) DOM预render mask与按需typed Q/reactive接口；R46实际POST |
| [MetaSkill-Evolve: Recursive Self-Improvement of LLM Agents via Two-Timescale Meta-Skill Evolution](https://arxiv.org/html/2607.05297v1) | 2026-07-07 | 每branch恢复五组件meta快照，慢环从后代反馈用同pipeline更新搜索策略；不是五agent改名，H比较不等全预算；`2+2+2=6` | 深入完成 | 整合：`AGENT-WORKFLOW`，[Ch81](../../../../books/part-07-agent/81-workflow.md) branch-local task/meta双snapshot和快慢对象；R46实际POST |
| [How Much is Left? LLMs Linearly Encode Their Remaining Output Length](https://arxiv.org/html/2607.05316v1) | 2026-07-07 | 输出长短只当生成结果 → lastprompt线性可读length与natural到synthetic单向迁移、重启定性反侧 → 内部预算诊断不等因果计划；`2+1+2=5` | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION`，[Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) 未来读出-v因果使用与实际规划；root具体NC |
| [PiSAs: Benchmarking Contextual Integrity in Multi-User Agentic Systems](https://arxiv.org/html/2607.05318v1) | 2026-07-07 | 只按task合适而漏recipient → taskappropriateness×authorizedusers双CI及componentwise泄露 → 共享agent跨用户验收；`2+2+2=6` | 深入完成 | 已有覆盖：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) purpose/recipient及shared可读surface/ACL分账；root具体NC |
| [Steering Optimisation Trajectories in Diffusion Representation Learning](https://arxiv.org/html/2607.05319v1) | 2026-07-07 | 同reconquality下latent结构不同 → earlynoise曝光×gatedUNet改变训练轨迹的受控分支 → 重建与表示训练选择；`2+1+2=5` | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) earlycommit与旁路gate/早期噪声支持；R49实际POST |
| [TREK: Distill to Explore, Reinforce to Refine](https://arxiv.org/html/2607.05339v1) | 2026-07-07 | onpolicyGRPO难题无支持 → verifiedteacher按studentlikelihood选topr、短forwardKL再GRPO → distill扩支持而非单纯模仿；`2+2+2=6` | 深入完成 | 整合：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md) hardpromptgate与verifiedtopr→短FKL→GRPO；R49实际POST |
| [Multiplayer Interactive World Models with Representation Autoencoders](https://arxiv.org/html/2607.05352v1) | 2026-07-07 | 单player把其他行动当环境 → 多actionstream条件与codec/objective对照及物理评价 → 多主体世界状态归因；`2+2+2=6` | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) 固定player view/action绑定与codec可生成性；R49实际POST |
| [Selective Disclosure Watermarking for Large Language Models](https://arxiv.org/html/2607.05353v1) | 2026-07-07 | multibit验证揭全metadata → 层级词表routing选择payload层 → 区分采样分布和分层披露能力；`2+2+2=6` | 深入完成 | 整合：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) nested chunk-mass与分层key表解码接口；R49实际POST |
| [SPEARBench: A Benchmark for Naturalness Evaluation in Streaming Speech-to-Speech Language Models](https://arxiv.org/html/2607.05365v1) | 2026-07-07 | 低ASR/高signal不能验会话 → VAD间隔、负latency overlap、activity-surprisal分账 → turntaking与内容质量独立；`2+1+2=5` | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 正gap/overlap/naturalness与服务时钟分账；root具体NC |
| [Cortex: A Bidirectionally Aligned Embodied Agent Framework for Long-horizon Manipulation](https://arxiv.org/html/2607.05377v1) | 2026-07-07 | uniformframe多是稳态 → asymmetricboundary学维持/推进/终止且少训练样本受控差额 → subtask转换监督配置；`2+1+2=5` | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA`，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) asymmetricboundary maintain/advance/terminate训练；R49实际POST |
| [What Does a Discrete Diffusion Model Learn?](https://arxiv.org/html/2607.05381v1) | 2026-07-07 | denoiser/score/bridge坐标混读 → exactrate坐标变换与uniform/mask及init差额 → 目标/采样接线必须对应；`2+2+2=6` | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) own-token条件与head-to-rate映射；当前v2采用域已核，R52实际POST |
| [Search Beyond What Can Be Taught: Evolving the Knowledge Boundary in Agentic Visual Generation](https://arxiv.org/html/2607.05382v1) | 2026-07-07 | naivesearch给已知prompt注噪 → teach-then-search共同更新generator知识边界 → 外部支持随学习变化；`2+2+2=6` | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) generator更新后重校搜索gate/filter/integrate；R52实际POST |
| [Deform360: A Massive Multi-view Visuotactile Dataset for Deformable World Models](https://arxiv.org/html/2607.05390v1) | 2026-07-07 | 数据规模或图像好不验动力学 → episode/object三split、registration限制与actionmisalign反侧 → 模型结构/预训/接口分验；`2+1+2=5` | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) spring粗校准/GDGen及heldout、渲染/轨迹/执行分验；R50具体NC |
| [LLM-as-a-Verifier: A General-Purpose Verification Framework](https://arxiv.org/html/2607.05391v1) | 2026-07-07 | 离散judge打分量化丢信息 → scoretoken分布期望/粒度/重复/分解及ranking对照 → verification预算与质量；`2+2+2=6` | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) TrustJudge期望读出/顺序与真值校准分责；R50具体NC |

## 4. 证据与知识整合

### [Is Your NPU Ready for LLMs? Dissecting the Hidden Efficiency Bottlenecks in Mobile LLM Inference](https://arxiv.org/html/2607.05475v1)

**系统推理。** 问题是移动 NPU 上 Prefill 与 Decode 的算术强度、内存行为和 kernel 瓶颈不同，不能用单一 tokens/s 判断。论文分阶段测量并揭示 phase-dependent bottleneck；作者数据只覆盖指定 NPU、模型和实现，未证明其他端侧硬件相同。代价是双套优化路径、设备特定 profiling 与更复杂的 runtime 选择。


<!-- claim:SF-2026-ARXIV-2607-05475:start -->Mobile backend choice is phase dependent: prefill exposes large compute-dense shapes that can fit NPU strengths, while single-token decode exposes small dynamic kernels and memory traffic that can favor CPU. Framework offload coverage, graph/static-shape constraints, quantization support, tensor-layout conversion, host polling, sleep latency, DVFS and affinity determine whether nominal NPU capability becomes end-to-end efficiency. The framework owns operator partition/offload and layout conversions; backend runtimes own executable graph/quantization constraints; host CPU owns polling, wake/sleep and thread scheduling; request phase and KV state determine current shape. A backend switch is therefore a state-transfer/control decision, not a free dispatch choice. 该结论只在论文公开的 workload 与 evaluation contract 内成立，不外推为通用生产结论。<!-- claim:SF-2026-ARXIV-2607-05475:end -->

**旧方案与约束变化。** `Ch49 already treats execution planning as model x shape x precision x hardware x kernel selection, but its accelerator discussion does not yet make host control and prefill/decode backend asymmetry explicit.`（`books/part-05-inference-system/49-tensorrt-llm.md#L41-L67`）旧方案在状态局部、规模较小或 SLO 宽松时继续成立；本 family 面对的新增压力由其 v1 problem statement 和 method 明确限定。

**机制、状态与代价。** Mobile backend choice is phase dependent: prefill exposes large compute-dense shapes that can fit NPU strengths, while single-token decode exposes small dynamic kernels and memory traffic that can favor CPU. Framework offload coverage, graph/static-shape constraints, quantization support, tensor-layout conversion, host polling, sleep latency, DVFS and affinity determine whether nominal NPU capability becomes end-to-end efficiency. The framework owns operator partition/offload and layout conversions; backend runtimes own executable graph/quantization constraints; host CPU owns polling, wake/sleep and thread scheduling; request phase and KV state determine current shape. A backend switch is therefore a state-transfer/control decision, not a free dispatch choice. 它改变 `INFER-TENSORRT-LLM` 下的 state/data/control contract，同时引入 metadata、校准/选择误差、额外执行或恢复责任；这些代价必须和收益在同一 workload 内计量。

**Evaluation contract。** Method：`https://arxiv.org/html/2607.05475v1#S3.SS1; https://arxiv.org/html/2607.05475v1#S3.SS2; https://arxiv.org/html/2607.05475v1#S3.SS3; https://arxiv.org/html/2607.05475v1#S3.SS4 — four-device hardware matrix, throughput/energy method and controlled protocol; https://arxiv.org/html/2607.05475v1#S5; https://arxiv.org/html/2607.05475v1#S6; https://arxiv.org/html/2607.05475v1#S7 — framework gaps, backend optimization and host/backend scheduling mechanisms`；Evaluation：`https://arxiv.org/html/2607.05475v1#S4 and #S8 — five frameworks, three backends, model/quantization matrix, cross-layer studies and estimated best-practice combination`；Limitations/Counterevidence：`Not Disclosed — v1 has no dedicated limitations section; bounded by four Qualcomm phones, selected framework versions, closed QNN behavior, author-only measurement and estimated rather than deployed combined optimization`。未披露字段保持 `Not Disclosed`；作者结果不跨模型、硬件、精度、长度、batch、concurrency、SLO 或 evaluator 外推。

- Score V2：Design Delta 2 / System Reach 3 / Durability 3 = **8/9**。
- Evolution relation：`Direct Evolution`。
- Stable owner：`INFER-TENSORRT-LLM`。
- Books disposition：历史写回已完成；本次判定为 `已有覆盖`。

本次重新定位到 `INFER-TENSORRT-LLM` 的 [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)；现有正文命题与证据边界已承载该 family，本任务不重复追加，独立复核已确认 body anchor。

### [Akashic: A Low-Overhead LLM Inference Service with MemAttention](https://arxiv.org/html/2607.05708v1)

**系统推理。** 问题是长上下文服务把所有历史常驻会超出显存，把每次都远端取回又受延迟支配。Akashic 以 MemAttention 对有限 chunk 做检索/聚合并把计算靠近 memory tier；作者实验支持其栈内的开销收益，未证明任意 query 都能在有限候选中保真。代价是 chunk identity、索引漂移、tier failure 与一致性。


<!-- claim:SF-2026-ARXIV-2607-05708:start -->Instead of rewriting full memory or independently summarizing fixed segments, MemAttention compacts one bounded chunk and reconciles it against a small related set before commit. The Memory Manager then observes co-access and physically co-locates likely co-retrieved chunks, using out-of-place relocation and garbage collection to reduce fragmentation without changing logical memory identity. Logical memory units own semantic identity, provenance and revision; the reconciliation policy owns derived cross-chunk updates; retrieval owns the selected evidence set; the storage manager owns physical placement, relocation and GC. Physical moves must not create a second semantic truth or silently change authorization/deletion state. 该结论只在论文公开的 workload 与 evaluation contract 内成立，不外推为通用生产结论。<!-- claim:SF-2026-ARXIV-2607-05708:end -->

**旧方案与约束变化。** `Ch77 owns logical memory identity, provenance, derived views, retrieval and lifecycle, but does not yet make physical co-access placement a separate state owner; Ch42 owns request/runtime cost rather than memory semantics.`（`books/part-07-agent/77-memory.md#L314-L343`）旧方案在状态局部、规模较小或 SLO 宽松时继续成立；本 family 面对的新增压力由其 v1 problem statement 和 method 明确限定。

**机制、状态与代价。** Instead of rewriting full memory or independently summarizing fixed segments, MemAttention compacts one bounded chunk and reconciles it against a small related set before commit. The Memory Manager then observes co-access and physically co-locates likely co-retrieved chunks, using out-of-place relocation and garbage collection to reduce fragmentation without changing logical memory identity. Logical memory units own semantic identity, provenance and revision; the reconciliation policy owns derived cross-chunk updates; retrieval owns the selected evidence set; the storage manager owns physical placement, relocation and GC. Physical moves must not create a second semantic truth or silently change authorization/deletion state. 它改变 `AGENT-MEMORY` 下的 state/data/control contract，同时引入 metadata、校准/选择误差、额外执行或恢复责任；这些代价必须和收益在同一 workload 内计量。

**Evaluation contract。** Method：`https://arxiv.org/html/2607.05708v1#S3.SS1; https://arxiv.org/html/2607.05708v1#S3.SS2 — heterogeneous context density and semantic/physical locality gap; https://arxiv.org/html/2607.05708v1#S4.SS1; https://arxiv.org/html/2607.05708v1#S4.SS2; https://arxiv.org/html/2607.05708v1#S4.SS3 — chunk-bounded MemAttention, cross-chunk reconciliation, locality-aware Memory Manager and implementation`；Evaluation：`https://arxiv.org/html/2607.05708v1#S5.SS1; https://arxiv.org/html/2607.05708v1#S5.SS2; https://arxiv.org/html/2607.05708v1#S5.SS3; https://arxiv.org/html/2607.05708v1#S5.SS4; https://arxiv.org/html/2607.05708v1#S5.SS5 — LoCoMo/SWE-bench/BrowseComp/WebArena setup, quality, concurrency, locality/storage and ablation/sensitivity`；Limitations/Counterevidence：`Not Disclosed — v1 has no dedicated limitations section; claim boundary is constrained by author-only four-benchmark evaluation, absent event-time code, mixed harness/model dependencies, and no crash recovery, privacy/deletion, authorization or production multi-tenancy study`。未披露字段保持 `Not Disclosed`；作者结果不跨模型、硬件、精度、长度、batch、concurrency、SLO 或 evaluator 外推。

- Score V2：Design Delta 3 / System Reach 3 / Durability 2 = **8/9**。
- Evolution relation：`Direct Evolution`。
- Stable owner：`AGENT-MEMORY`。
- Books disposition：历史写回已完成；本次判定为 `已有覆盖`。

本次重新定位到 `AGENT-MEMORY` 的 [Ch77](../../../../books/part-07-agent/77-memory.md)；现有正文命题与证据边界已承载该 family，本任务不重复追加，独立复核已确认 body anchor。

### [SpanUQ: Span-Level Uncertainty Quantification for Large Language Model Generation](https://arxiv.org/html/2607.05721v1)

**系统推理。** 问题是 token entropy 或整句单分数无法定位长输出中真正不确定的语义片段。SpanUQ 用多层 hidden state 预测 span 集合及不确定度；作者在英文事实性数据和五个 backbone 上证明检测/排序能力，未把 probe 输出变成真值概率。代价是白盒访问、标注与部署切片校准，外部 evidence 仍是最终 authority。


<!-- claim:SF-2026-ARXIV-2607-05721:start -->The paper shows that a model-specific white-box probe can jointly identify semantic spans and rank uncertainty under its factual-English benchmark; it does not turn probe output into truth probability or remove deployment-slice calibration. 该结论只在论文公开的 workload 与 evaluation contract 内成立，不外推为通用生产结论。<!-- claim:SF-2026-ARXIV-2607-05721:end -->

**旧方案与约束变化。** `本章的核心判断是：**Evaluation System 是把目标转化为可重复证据和受控决策的系统。它必须同时版本化被评估对象、输入分布、执行环境与 scorer，并显式表达不确定性、切片和风险；工具可以保存证据，但不能替组织定义什么算成功。**`（`books/part-06-ai-infrastructure/66-evaluation-system.md#L14-L14`）旧方案在状态局部、规模较小或 SLO 宽松时继续成立；本 family 面对的新增压力由其 v1 problem statement 和 method 明确限定。

**机制、状态与代价。** Move uncertainty from token noise or one sequence score to typed semantic spans, distilling multi-sample claim support into a single-pass probe while preserving an explicit external-verification boundary. 它改变 `PLATFORM-EVALUATION-SYSTEM` 下的 state/data/control contract，同时引入 metadata、校准/选择误差、额外执行或恢复责任；这些代价必须和收益在同一 workload 内计量。

**Evaluation contract。** Method：`https://arxiv.org/html/2607.05721v1#S3 (frozen-LLM multi-layer hidden-state fusion, DETR-style span set prediction, Mixture-of-Beta uncertainty and iterative refinement)`；Evaluation：`https://arxiv.org/html/2607.05721v1#S4 (20K-prompt/approximately-293K-span benchmark, five backbones, human-checked test labels, calibration/detection metrics and component ablations)`；Limitations/Counterevidence：`https://arxiv.org/html/2607.05721v1#S5 (white-box hidden-state access, English factuality scope, expensive label construction, confident-wrong risk and external-verification boundary)`。未披露字段保持 `Not Disclosed`；作者结果不跨模型、硬件、精度、长度、batch、concurrency、SLO 或 evaluator 外推。

- Score V2：Design Delta 3 / System Reach 3 / Durability 3 = **9/9**。
- Evolution relation：`Direct Evolution`。
- Stable owner：`PLATFORM-EVALUATION-SYSTEM`。
- Books disposition：历史写回已完成；本次判定为 `已有覆盖`。

本次重新定位到 `PLATFORM-EVALUATION-SYSTEM` 的 [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；现有正文命题与证据边界已承载该 family，本任务不重复追加，独立复核已确认 body anchor。

### [Think Before You Grid-Search: Floor-First Triage for LLM Serving](https://arxiv.org/html/2607.05876v1)

**系统推理。** 问题是 serving 优化直接 grid search 会在尚未识别物理下界时浪费试验并误判瓶颈。方法先建立 weight/KV、FLOPs、通信 bytes/messages 与 capacity 的资源向量，比较 optimistic/no-overlap floor 后才 profiling；案例只证明对所述 671B MoE/H20 配置的诊断价值，未给出可达性能保证。代价是准确建模和版本化 workload，但能区分物理墙与实现残差。


<!-- claim:SF-2026-ARXIV-2607-05876:start -->Replace immediate grid search with a versioned resource vector for weight/KV bytes, FLOPs, communication bytes/messages and capacity; compute optimistic and no-overlap bounds, identify the first binding wall as load changes, compare observed steady-state service time against the bound, and open a profiler only when the residual is material. 该结论只在论文公开的 workload 与 evaluation contract 内成立，不外推为通用生产结论。<!-- claim:SF-2026-ARXIV-2607-05876:end -->

**旧方案与约束变化。** `本章的核心判断是：**Evaluation System 是把目标转化为可重复证据和受控决策的系统。它必须同时版本化被评估对象、输入分布、执行环境与 scorer，并显式表达不确定性、切片和风险；工具可以保存证据，但不能替组织定义什么算成功。**`（`books/part-06-ai-infrastructure/66-evaluation-system.md#L14-L14`）旧方案在状态局部、规模较小或 SLO 宽松时继续成立；本 family 面对的新增压力由其 v1 problem statement 和 method 明确限定。

**机制、状态与代价。** Replace immediate grid search with a versioned resource vector for weight/KV bytes, FLOPs, communication bytes/messages and capacity; compute optimistic and no-overlap bounds, identify the first binding wall as load changes, compare observed steady-state service time against the bound, and open a profiler only when the residual is material. 它改变 `PLATFORM-EVALUATION-SYSTEM` 下的 state/data/control contract，同时引入 metadata、校准/选择误差、额外执行或恢复责任；这些代价必须和收益在同一 workload 内计量。

**Evaluation contract。** Method：`https://arxiv.org/html/2607.05876v1#S3 (five-dimensional resource account; optimistic max and no-overlap sum floors; wall ordering)`；Evaluation：`https://arxiv.org/html/2607.05876v1#S5 (DeepSeek-V3.2-style 671B MoE/MLA case study on 16 H20; concurrency-dependent TP/DP walls and reconciliation)`；Limitations/Counterevidence：`https://arxiv.org/html/2607.05876v1#S5.SS6 (physical bounds are not achievable expectations; P50 service time diagnoses residual while P99 validates SLO; queueing is outside the resource floor)`。未披露字段保持 `Not Disclosed`；作者结果不跨模型、硬件、精度、长度、batch、concurrency、SLO 或 evaluator 外推。

- Score V2：Design Delta 2 / System Reach 3 / Durability 3 = **8/9**。
- Evolution relation：`Direct Evolution`。
- Stable owner：`PLATFORM-EVALUATION-SYSTEM`。
- Books disposition：历史写回已完成；本次判定为 `已有覆盖`。

本次重新定位到 `PLATFORM-EVALUATION-SYSTEM` 的 [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；现有正文命题与证据边界已承载该 family，本任务不重复追加，独立复核已确认 body anchor。

### [PolicyShiftGuard: Benchmarking and Improving Policy-Adaptive Image Guardrails](https://arxiv.org/html/2607.05910v1)

**系统推理。** 问题是 moderation 不能把图像固有标签与运行时政策混为一谈。PolicyShiftGuard 把决策建模为 content evidence 与 versioned policy 的关系，并用同图不同政策对消除位置捷径；作者只在七类、28项英文静态图像政策上证明适应性。代价是政策版本、配对数据和冲突解释，不能外推到视频或开放政策。


<!-- claim:SF-2026-ARXIV-2607-05910:start -->Treat moderation as a relation between content evidence and a versioned runtime policy, not an intrinsic image label. Randomize policy presentation to remove slot shortcuts, then train matched same-image pass/block pairs so the decision must change when the authoritative boundary changes. 该结论只在论文公开的 workload 与 evaluation contract 内成立，不外推为通用生产结论。<!-- claim:SF-2026-ARXIV-2607-05910:end -->

**旧方案与约束变化。** `本章的核心判断是：**AI security 是贯穿 capability production、delivery 与 action 的风险管理。平台必须识别资产、主体、数据流和信任转换，并用 provenance、least privilege、isolation、validation 与 audit 建立纵深防御。**`（`books/part-06-ai-infrastructure/72-security.md#L14-L14`）旧方案在状态局部、规模较小或 SLO 宽松时继续成立；本 family 面对的新增压力由其 v1 problem statement 和 method 明确限定。

**机制、状态与代价。** Treat moderation as a relation between content evidence and a versioned runtime policy, not an intrinsic image label. Randomize policy presentation to remove slot shortcuts, then train matched same-image pass/block pairs so the decision must change when the authoritative boundary changes. 它改变 `PLATFORM-SECURITY` 下的 state/data/control contract，同时引入 metadata、校准/选择误差、额外执行或恢复责任；这些代价必须和收益在同一 workload 内计量。

**Evaluation contract。** Method：`https://arxiv.org/html/2607.05910v1#S3 (runtime policy bundle, randomized-policy SFT, same-image boundary pairs and pair-margin objective)`；Evaluation：`https://arxiv.org/html/2607.05910v1#S4 (Adaptive and held-out policy-shift splits, F1/PSS, latency); https://arxiv.org/html/2607.05910v1#A5 (rerun and breakdown details); https://arxiv.org/html/2607.05910v1#S5 (boundary-pair and training-branch ablations)`；Limitations/Counterevidence：`https://arxiv.org/html/2607.05910v1#A1 (static images, English structured policies, finite seven-category/28-policy catalog)`；本次 RP 重新绑定历史 full-read coverage：`papers/2026/weekly/2026-W28/README.md#L802-L812`，其中具名记录了 Method、Evaluation 与 Boundary。未披露字段保持 `Not Disclosed`；作者结果不跨模型、硬件、精度、长度、batch、concurrency、SLO 或 evaluator 外推。

- Score V2：Design Delta 3 / System Reach 2 / Durability 3 = **8/9**。
- Evolution relation：`Layering / Dependency`。
- Stable owner：`PLATFORM-SECURITY`。
- Books disposition：`已有覆盖`。

本次重新定位到 `PLATFORM-SECURITY` 的 [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)；现有正文命题与证据边界已承载该 family，本任务不重复追加，独立复核已确认 body anchor。

### [MoWorld: A Flash World Model](https://arxiv.org/html/2607.06216v1)

**系统推理。** 问题是实时视频 world model 同时受历史长度、rollout drift 与 NPU residency 约束。MoWorld 联合语义历史选择、自 rollout 蒸馏和模块/并行/kernel 共设计；作者只在其 14B MoE/NPU 与视觉指标上证明速度和生成质量，未证明 action-sufficient causal dynamics。代价是检索误差、distillation bias 与平台绑定。


<!-- claim:SF-2026-ARXIV-2607-06216:start -->Authors report a 14B MoE video world model with history selection, few-step causal distillation and NPU execution optimizations under their visual/system benchmark; this does not prove an action-sufficient causal environment model. 该结论只在论文公开的 workload 与 evaluation contract 内成立，不外推为通用生产结论。<!-- claim:SF-2026-ARXIV-2607-06216:end -->

**旧方案与约束变化。** `本章的核心判断是：**World Model 不是“生成世界画面”的名字，而是围绕环境状态转移建立的可检验契约。它必须把当前状态、action、预测 horizon 与 uncertainty 绑定起来，并始终区分 observed state、latent belief 和 imagined state。**视觉逼真可以是有用表示，却不能代替 action consequence、controllability 与 closed-loop outcome evidence。`（`books/part-03-multimodal-world-models/25-multimodal-world-models.md#L14-L14`）旧方案在状态局部、规模较小或 SLO 宽松时继续成立；本 family 面对的新增压力由其 v1 problem statement 和 method 明确限定。

**机制、状态与代价。** Treat real-time world-model deployment as joint state and runtime design: bound persistent history by semantic retrieval, train the causal student on its own rollout distribution, and co-design residency/parallelism/kernels around streaming latency. 它改变 `MULTIMODAL-WORLD-MODELS` 下的 state/data/control contract，同时引入 metadata、校准/选择误差、额外执行或恢复责任；这些代价必须和收益在同一 workload 内计量。

**Evaluation contract。** Method：`https://arxiv.org/html/2607.06216v1#S3 (camera-conditioned long-horizon pretraining and curriculum on NPU clusters); https://arxiv.org/html/2607.06216v1#S4 (recent/initial/camera-related latent history selection, causal flow-matching warmup and self-forcing few-step distillation); https://arxiv.org/html/2607.06216v1#S5 (module residency, pipeline, parallelism and kernel co-design for streaming inference)`；Evaluation：`https://arxiv.org/html/2607.06216v1#S6 (VBench-I2V and in-house camera-control quality plus system performance/cost measurements)`；Limitations/Counterevidence：`https://arxiv.org/html/2607.06216v1#S6 (visual/image-to-video metrics do not prove causal dynamics, policy utility or physical correctness); https://arxiv.org/html/2607.06216v1#S8 (headline performance remains tied to the disclosed MoWorld/NPU stack)`。未披露字段保持 `Not Disclosed`；作者结果不跨模型、硬件、精度、长度、batch、concurrency、SLO 或 evaluator 外推。

- Score V2：Design Delta 3 / System Reach 3 / Durability 2 = **8/9**。
- Evolution relation：`Direct Evolution`。
- Stable owner：`MULTIMODAL-WORLD-MODELS`。
- Books disposition：历史写回已完成；本次判定为 `已有覆盖`。

本次重新定位到 `MULTIMODAL-WORLD-MODELS` 的 [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)；现有正文命题与证据边界已承载该 family，本任务不重复追加，独立复核已确认 body anchor。

### [Diagnosing Semantic Handoff Failures in Agent-Orchestrated Vision-Language-Action Skill Composition](https://arxiv.org/html/2607.06256v1)

**系统推理。** 问题是 VLA 单项 skill 在 clean snapshot 成功，不代表前一 skill 的真实终态满足下一项入口。论文把 current postcondition 与 next-skill readiness 分开，并在 chained rollout 中验证；十个 BEHAVIOR-1K pilot 证明存在显著 handoff gap，未证明所提 predicate 完整或总体失败率。代价是 typed contract、多视角 verifier、replan 与人工恢复。


<!-- claim:SF-2026-ARXIV-2607-06256:start -->The authors show a large clean-snapshot versus chained-rollout gap for the same checkpoints and trace failures to readiness/grounding/control under a small BEHAVIOR-1K pilot; they do not estimate population failure rates or prove the proposed next-skill predicate. 该结论只在论文公开的 workload 与 evaluation contract 内成立，不外推为通用生产结论。<!-- claim:SF-2026-ARXIV-2607-06256:end -->

**旧方案与约束变化。** `本章的核心判断是：**Embodied AI 把生成结果变成具有 deadline、坐标系、控制权和不可逆副作用的 action。VLA 只有放在 perception → proposal → controller → environment → observation 的闭环中才有系统意义。**模型可以提出 trajectory 或 action chunk，low-level controller 与 safety envelope 必须独立决定如何、何时以及是否执行。`（`books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L14-L14`）旧方案在状态局部、规模较小或 SLO 宽松时继续成立；本 family 面对的新增压力由其 v1 problem statement 和 method 明确限定。

**机制、状态与代价。** Separate skill-local success from compositional readiness: a completed skill must establish both its own postcondition and a typed admission predicate for the next skill under the actual chained terminal state. 它改变 `MULTIMODAL-EMBODIED-VLA` 下的 state/data/control contract，同时引入 metadata、校准/选择误差、额外执行或恢复责任；这些代价必须和收益在同一 workload 内计量。

**Evaluation contract。** Method：`https://arxiv.org/html/2607.06256v1#S2 (next-skill readiness as a typed relation beyond the current skill postcondition); https://arxiv.org/html/2607.06256v1#S3 (typed skill contract, bounded Plan-Act-Verify-Replan and multi-view verification)`；Evaluation：`https://arxiv.org/html/2607.06256v1#S4 (same checkpoints under clean boundary snapshots versus chained terminal states; progress and failure attribution across ten BEHAVIOR-1K tasks)`；Limitations/Counterevidence：`https://arxiv.org/html/2607.06256v1#S5 (small pilot traces, verifier/category bias, underspecified object identity and missing no-recovery/oracle-reset ablations)`。未披露字段保持 `Not Disclosed`；作者结果不跨模型、硬件、精度、长度、batch、concurrency、SLO 或 evaluator 外推。

- Score V2：Design Delta 3 / System Reach 3 / Durability 3 = **9/9**。
- Evolution relation：`Direct Evolution`。
- Stable owner：`MULTIMODAL-EMBODIED-VLA`。
- Books disposition：历史写回已完成；本次判定为 `已有覆盖`。

本次重新定位到 `MULTIMODAL-EMBODIED-VLA` 的 [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)；现有正文命题与证据边界已承载该 family，本任务不重复追加，独立复核已确认 body anchor。

### [AlayaWorld: Long-Horizon and Playable Video World Generation](https://arxiv.org/html/2607.06291v1)

**系统推理。** 问题是长视频生成的外观连续性不足以维持可修订的世界状态。AlayaWorld 组合 camera/geometry cache、压缩历史、rollout-error replay 与蒸馏采样；v1 主要提供定性和有限生成证据，未证明物理因果、闭环 policy utility 或完整 release 承诺。代价是几何依赖、缓存一致性和长期误差积累。


<!-- claim:SF-2026-ARXIV-2607-06291:start -->A proposed full-stack route combines autoregressive video generation with explicit camera/geometry cache, compressed history, rollout-error replay and distilled sampling to pursue long-horizon playable worlds. 该结论只在论文公开的 workload 与 evaluation contract 内成立，不外推为通用生产结论。<!-- claim:SF-2026-ARXIV-2607-06291:end -->

**旧方案与约束变化。** `Ch25 already owns recent/view-indexed/compressed history, stale-state risk, transition-aware belief and the distinction between visual persistence and causal world-state truth; AlayaWorld is a qualitative bounded case, not a new canonical mechanism.`（`books/part-03-multimodal-world-models/25-multimodal-world-models.md#L293`）旧方案在状态局部、规模较小或 SLO 宽松时继续成立；本 family 面对的新增压力由其 v1 problem statement 和 method 明确限定。

**机制、状态与代价。** A proposed full-stack route combines autoregressive video generation with explicit camera/geometry cache, compressed history, rollout-error replay and distilled sampling to pursue long-horizon playable worlds. 它改变 `MULTIMODAL-WORLD-MODELS` 下的 state/data/control contract，同时引入 metadata、校准/选择误差、额外执行或恢复责任；这些代价必须和收益在同一 workload 内计量。

**Evaluation contract。** Method：`https://arxiv.org/html/2607.06291v1#S3 (AR-DiT pipeline, prompt switching, camera control/3D cache, history compression, error bank and few-step distillation)`；Evaluation：`https://arxiv.org/html/2607.06291v1#S4 (reported forward-exploration examples/metrics; incomplete relative to the paper's own release promise)`；Limitations/Counterevidence：`https://arxiv.org/html/2607.06291v1#S3.SS1 (3D-cache complexity, depth/geometry dependence and dynamic-object limits); https://arxiv.org/html/2607.06291v1#S4 (only qualitative camera/action/loop-closure/long-horizon evidence in event-time v1)`；本次 RP 重新绑定历史 full-read coverage：`papers/2026/weekly/2026-W28/README.md#L677-L688`，其中具名记录了 Method、Evaluation 与 Boundary。未披露字段保持 `Not Disclosed`；作者结果不跨模型、硬件、精度、长度、batch、concurrency、SLO 或 evaluator 外推。

- Score V2：Design Delta 2 / System Reach 3 / Durability 2 = **7/9**。
- Evolution relation：`Layering / Dependency`。
- Stable owner：`MULTIMODAL-WORLD-MODELS`。
- Books disposition：`已有覆盖`。

本次重新定位到 `MULTIMODAL-WORLD-MODELS` 的 [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)；现有正文命题与证据边界已承载该 family，本任务不重复追加，独立复核已确认 body anchor。

### [Estimating Uncertainty from Reasoning: A Large-Scale Study of Multi- and Crosslingual MCQA Performance in LLMs](https://arxiv.org/html/2607.06327v1)

**系统推理。** 问题是跨语言 reasoning 的自信分数可能混合语言熟悉度、题型和答案正确性。研究在多语言 MCQA 上比较 reasoning-derived uncertainty；结果只支持封闭选项与所测模型，不能外推为开放生成的校准概率。代价是按语言/任务分片校准与 evaluator 偏差，现有 Evaluation owner 已承载。


<!-- claim:SF-2026-ARXIV-2607-06327:start -->The authors report multilingual MCQA correlations under their nine-model/22-language contract; results concern correctness discrimination of elicited reasoning and do not establish open-ended factual calibration. 该结论只在论文公开的 workload 与 evaluation contract 内成立，不外推为通用生产结论。<!-- claim:SF-2026-ARXIV-2607-06327:end -->

**旧方案与约束变化。** `本章的核心判断是：**Evaluation System 是把目标转化为可重复证据和受控决策的系统。它必须同时版本化被评估对象、输入分布、执行环境与 scorer，并显式表达不确定性、切片和风险；工具可以保存证据，但不能替组织定义什么算成功。**`（`books/part-06-ai-infrastructure/66-evaluation-system.md#L14-L14`）旧方案在状态局部、规模较小或 SLO 宽松时继续成立；本 family 面对的新增压力由其 v1 problem statement 和 method 明确限定。

**机制、状态与代价。** Make uncertainty calibration slice-aware not only by domain, but by generation language, model scale/family and estimator access contract; method rankings can reverse across these slices. 它改变 `PLATFORM-EVALUATION-SYSTEM` 下的 state/data/control contract，同时引入 metadata、校准/选择误差、额外执行或恢复责任；这些代价必须和收益在同一 workload 内计量。

**Evaluation contract。** Method：`https://arxiv.org/html/2607.06327v1#S3 (parallel multilingual MCQA with exact answer labels, long-form reasoning, nine uncertainty estimators and scale/language slices)`；Evaluation：`https://arxiv.org/html/2607.06327v1#S4 (22 languages, model-scale and reasoning-language comparisons, threshold-transfer analysis and 95% confidence intervals)`；Limitations/Counterevidence：`https://arxiv.org/html/2607.06327v1#S5 (MCQA/elicited-reasoning scope, target-language usability trade-off, training-pipeline confounding and open-ended correctness left open)`。未披露字段保持 `Not Disclosed`；作者结果不跨模型、硬件、精度、长度、batch、concurrency、SLO 或 evaluator 外推。

- Score V2：Design Delta 2 / System Reach 2 / Durability 3 = **7/9**。
- Evolution relation：`Direct Evolution`。
- Stable owner：`PLATFORM-EVALUATION-SYSTEM`。
- Books disposition：历史写回已完成；本次判定为 `已有覆盖`。

本次重新定位到 `PLATFORM-EVALUATION-SYSTEM` 的 [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；现有正文命题与证据边界已承载该 family，本任务不重复追加，独立复核已确认 body anchor。

### [ActionCache: Training-Free Acceleration for Vision-Language-Action Models with Action Caching and Refinement](https://arxiv.org/html/2607.06370v1)

**系统推理。** 问题是 VLA 重复场景可复用上一动作，但直接缓存会在环境细微变化时造成危险执行。ActionCache 先检索候选 action，再由当前观察做 refinement；作者结果支持所测机器人任务的加速，未证明 unseen aliasing 或安全边界。代价是缓存身份、相似度错误、校正延迟与强制 fallback。


<!-- claim:SF-2026-ARXIV-2607-06370:start -->Authors report action-head latency/success trade-offs for pi_0.5 and GR00T-N1.6 on their simulation and real-robot contracts; they do not prove cached actions remain safe under unseen state aliasing or environment change. 该结论只在论文公开的 workload 与 evaluation contract 内成立，不外推为通用生产结论。<!-- claim:SF-2026-ARXIV-2607-06370:end -->

**旧方案与约束变化。** `本章的核心判断是：**Embodied AI 把生成结果变成具有 deadline、坐标系、控制权和不可逆副作用的 action。VLA 只有放在 perception → proposal → controller → environment → observation 的闭环中才有系统意义。**模型可以提出 trajectory 或 action chunk，low-level controller 与 safety envelope 必须独立决定如何、何时以及是否执行。`（`books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L14-L14`）旧方案在状态局部、规模较小或 SLO 宽松时继续成立；本 family 面对的新增压力由其 v1 problem statement 和 method 明确限定。

**机制、状态与代价。** Move warm-starting from same-episode temporal continuity to versioned output retrieval: reuse a prior action chunk only when an action-relevant multimodal key passes admission, refine it for a bounded number of flow steps, otherwise fall back to the base policy. 它改变 `MULTIMODAL-EMBODIED-VLA` 下的 state/data/control contract，同时引入 metadata、校准/选择误差、额外执行或恢复责任；这些代价必须和收益在同一 workload 内计量。

**Evaluation contract。** Method：`https://arxiv.org/html/2607.06370v1#S3 (external multimodal key, action-chunk value, thresholded hit/miss, zero/few-step refinement and full-generation fallback)`；Evaluation：`https://arxiv.org/html/2607.06370v1#S4 (VLABench and real-robot success/latency trade-offs, threshold/key/cache/NFE ablations)`；Limitations/Counterevidence：`https://arxiv.org/html/2607.06370v1#S4 (finite cache and task distributions, similarity proxy, author-selected hit threshold, action-head rather than end-to-end latency); https://arxiv.org/html/2607.06370v1#S5 (claims limited to the evaluated VLA/action spaces)`。未披露字段保持 `Not Disclosed`；作者结果不跨模型、硬件、精度、长度、batch、concurrency、SLO 或 evaluator 外推。

- Score V2：Design Delta 3 / System Reach 2 / Durability 2 = **7/9**。
- Evolution relation：`Direct Evolution`。
- Stable owner：`MULTIMODAL-EMBODIED-VLA`。
- Books disposition：历史写回已完成；本次判定为 `已有覆盖`。

本次重新定位到 `MULTIMODAL-EMBODIED-VLA` 的 [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)；现有正文命题与证据边界已承载该 family，本任务不重复追加，独立复核已确认 body anchor。

### [SIEVE: Structure-Aware Data Selection for Imitation Learning with VLA Models](https://arxiv.org/html/2607.06442v1)

**系统推理。** 问题是 imitation data 仅按样本相似度筛选，会忽略 primitive 与 transition 对策略学习的作用。SIEVE 用结构化动作/状态转移覆盖选择数据；作者实验只证明其任务中的样本效率，cluster 不等于真实 skill。代价是结构提取、覆盖偏差和分布漂移，原始广覆盖数据在未知任务上仍重要。


<!-- claim:SF-2026-ARXIV-2607-06442:start -->Authors report that SIEVE-selected subsets can outperform full-data training in their VLA/simulator contracts; they do not establish that discovered clusters are true skills or that central trajectories cover safety-critical tails. 该结论只在论文公开的 workload 与 evaluation contract 内成立，不外推为通用生产结论。<!-- claim:SF-2026-ARXIV-2607-06442:end -->

**旧方案与约束变化。** `本章的核心判断是：**训练数据不是等待模型消费的原料，而是对模型行为分布的可执行 specification。**收集、过滤、去重、配比和采样共同定义经验风险中的样本权重；数据 pipeline 的任何偏差，都会通过梯度进入 checkpoint。`（`books/part-04-training-system/27-data.md#L14-L14`）旧方案在状态局部、规模较小或 SLO 宽松时继续成立；本 family 面对的新增压力由其 v1 problem statement 和 method 明确限定。

**机制、状态与代价。** Replace trajectory-count coverage with reusable-structure coverage: allocate budget over primitive compositions and transition interfaces under diminishing returns, then choose stable representatives within each structural bucket. 它改变 `TRAIN-DATA` 下的 state/data/control contract，同时引入 metadata、校准/选择误差、额外执行或恢复责任；这些代价必须和收益在同一 workload 内计量。

**Evaluation contract。** Method：`https://arxiv.org/html/2607.06442v1#Sx3 (gripper-boundary segmentation, V-JEPA2/PCA primitive clustering, reuse/discriminability criterion, diminishing-return structural exposure and medoid selection)`；Evaluation：`https://arxiv.org/html/2607.06442v1#Sx4 (Bridge-V2, Fractal and GR00T-X-Sim across two VLA heads; full/random/DemInf/SCIZOR baselines, fixed/proportional steps and component ablations)`；Limitations/Counterevidence：`https://arxiv.org/html/2607.06442v1#Sx4 (primitive identity depends on segmentation/encoder/clustering; simulator success and medoid centrality do not prove physical diversity or rare-failure coverage); https://arxiv.org/html/2607.06442v1#Sx5 (conclusions remain within imitation-learning data selection)`。未披露字段保持 `Not Disclosed`；作者结果不跨模型、硬件、精度、长度、batch、concurrency、SLO 或 evaluator 外推。

- Score V2：Design Delta 3 / System Reach 3 / Durability 3 = **9/9**。
- Evolution relation：`Direct Evolution`。
- Stable owner：`TRAIN-DATA`。
- Books disposition：历史写回已完成；本次判定为 `已有覆盖`。

本次重新定位到 `TRAIN-DATA` 的 [Ch27](../../../../books/part-04-training-system/27-data.md)；现有正文命题与证据边界已承载该 family，本任务不重复追加，独立复核已确认 body anchor。

### [FreqDepthKV: Frequency-Guided Depth Sharing for Robust KV Cache Compression in Long-Context LLM Inference](https://arxiv.org/html/2607.06519v1)

**系统推理。** 问题是各层 KV 频率结构不同，统一压缩强度会在关键层丢失信息。FreqDepthKV 跨层共享频率基并按深度分配残差，同时保留 exact route；作者实验支持指定模型与长上下文任务，未证明跨架构稳定。代价是频域变换、共享误差和专用 kernel。


<!-- claim:SF-2026-ARXIV-2607-06519:start -->Exploit adjacent-layer correlation without assuming uniform redundancy: share low-frequency depth components, retain sparse layer-specific residuals, and route each head among shared, residual and exact cache modes using prompt-local attention-logit reconstruction evidence. 该结论只在论文公开的 workload 与 evaluation contract 内成立，不外推为通用生产结论。<!-- claim:SF-2026-ARXIV-2607-06519:end -->

**旧方案与约束变化。** `本章的核心判断是：**KV Cache 利用 causal decoding 中历史 K/V 不再变化的性质，以随序列增长的 memory state 换取历史 layer computation 不重算；它加速 Decode，也把请求从无状态输入变成必须管理生命周期和 ownership 的系统对象。**`（`books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L14-L14`）旧方案在状态局部、规模较小或 SLO 宽松时继续成立；本 family 面对的新增压力由其 v1 problem statement 和 method 明确限定。

**机制、状态与代价。** Exploit adjacent-layer correlation without assuming uniform redundancy: share low-frequency depth components, retain sparse layer-specific residuals, and route each head among shared, residual and exact cache modes using prompt-local attention-logit reconstruction evidence. 它改变 `INFER-KV-CACHE` 下的 state/data/control contract，同时引入 metadata、校准/选择误差、额外执行或恢复责任；这些代价必须和收益在同一 workload 内计量。

**Evaluation contract。** Method：`https://arxiv.org/html/2607.06519v1#S3 (adjacent-layer DCT-style low-frequency sharing, sparse high-frequency residuals, per-head shared/residual/exact routing from prefill probes)`；Evaluation：`https://arxiv.org/html/2607.06519v1#S4 (32K QA/retrieval/summarization/code metrics plus throughput, TTFT and peak KV memory); https://arxiv.org/html/2607.06519v1#S5 (factorization, residual, routing, reconstruction loss, exact fallback and block-size variants)`；Limitations/Counterevidence：`Not Disclosed — exact v1 provides no dedicated limitations section; model/checkpoint, hardware, precision, batch/concurrency and production-serving integration are not sufficiently disclosed for portable performance claims`。未披露字段保持 `Not Disclosed`；作者结果不跨模型、硬件、精度、长度、batch、concurrency、SLO 或 evaluator 外推。

- Score V2：Design Delta 3 / System Reach 2 / Durability 2 = **7/9**。
- Evolution relation：`Direct Evolution`。
- Stable owner：`INFER-KV-CACHE`。
- Books disposition：历史写回已完成；本次判定为 `已有覆盖`。

本次重新定位到 `INFER-KV-CACHE` 的 [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)；现有正文命题与证据边界已承载该 family，本任务不重复追加，独立复核已确认 body anchor。

### [DepthWeave-KV: Token-Adaptive Cross-Layer Residual Factorization for Long-Context KV Cache Compression](https://arxiv.org/html/2607.06523v1)

**系统推理。** 问题是跨层 KV 冗余可压缩，但固定低秩会忽略 token 难度差异。DepthWeave 共享基并为 token 分配 residual rank，以 fused kernel 消费；作者结果支持所测容量—质量折中，未证明所有 token 路由可靠。代价是 rank metadata、fragmentation、融合实现和错误累积。


<!-- claim:SF-2026-ARXIV-2607-06523:start -->Represent neighboring-layer K/V with shared low-rank bases, then allocate token-specific residual rank from online attention-output error rather than a uniform cache budget; fuse basis lookup, residual dequantization and projection to avoid returning all savings as decode overhead. 该结论只在论文公开的 workload 与 evaluation contract 内成立，不外推为通用生产结论。<!-- claim:SF-2026-ARXIV-2607-06523:end -->

**旧方案与约束变化。** `本章的核心判断是：**KV Cache 利用 causal decoding 中历史 K/V 不再变化的性质，以随序列增长的 memory state 换取历史 layer computation 不重算；它加速 Decode，也把请求从无状态输入变成必须管理生命周期和 ownership 的系统对象。**`（`books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L14-L14`）旧方案在状态局部、规模较小或 SLO 宽松时继续成立；本 family 面对的新增压力由其 v1 problem statement 和 method 明确限定。

**机制、状态与代价。** Represent neighboring-layer K/V with shared low-rank bases, then allocate token-specific residual rank from online attention-output error rather than a uniform cache budget; fuse basis lookup, residual dequantization and projection to avoid returning all savings as decode overhead. 它改变 `INFER-KV-CACHE` 下的 state/data/control contract，同时引入 metadata、校准/选择误差、额外执行或恢复责任；这些代价必须和收益在同一 workload 内计量。

**Evaluation contract。** Method：`https://arxiv.org/html/2607.06523v1#S3 (neighbor-layer low-rank bases, token-conditional residual rank, online attention-output error tracking and fused execution)`；Evaluation：`https://arxiv.org/html/2607.06523v1#S4 (16K-128K retrieval slices; main 64K greedy-512 protocol; quality, memory, TTFT, throughput, perplexity and reconstruction error); https://arxiv.org/html/2607.06523v1#S5 (basis sharing, token router, residual reconstruction/gates and fused-kernel ablations)`；Limitations/Counterevidence：`https://arxiv.org/html/2607.06523v1#S7 (single compressed layout; batching, prefix reuse, PD disaggregation and multi-tenant pools left open); no standalone limitations section`。未披露字段保持 `Not Disclosed`；作者结果不跨模型、硬件、精度、长度、batch、concurrency、SLO 或 evaluator 外推。

- Score V2：Design Delta 3 / System Reach 2 / Durability 2 = **7/9**。
- Evolution relation：`Direct Evolution`。
- Stable owner：`INFER-KV-CACHE`。
- Books disposition：历史写回已完成；本次判定为 `已有覆盖`。

本次重新定位到 `INFER-KV-CACHE` 的 [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)；现有正文命题与证据边界已承载该 family，本任务不重复追加，独立复核已确认 body anchor。

### [RynnWorld-Teleop: An Action-Conditioned World Model for Digital Teleoperation](https://arxiv.org/html/2607.06558v1)

**系统推理。** 问题是 teleoperation 数据昂贵，生成式 world model 可补充动作条件轨迹。RynnWorld-Teleop 用 action-conditioned 视频生成产生训练数据；作者只证明合成数据在其任务中的增益，未证明生成 transition 等同真实物理。代价是 simulator bias、动作标定和现实验证，真实采集仍是 authority。


<!-- claim:SF-2026-ARXIV-2607-06558:start -->Authors report policy gains from mixed real and generated data and feasibility of synthetic-only transfer on their tasks; they do not prove the generated video is a physically valid transition or that one model transfers across robot kinematics without adaptation. 该结论只在论文公开的 workload 与 evaluation contract 内成立，不外推为通用生产结论。<!-- claim:SF-2026-ARXIV-2607-06558:end -->

**旧方案与约束变化。** `本章的核心判断是：**训练数据不是等待模型消费的原料，而是对模型行为分布的可执行 specification。**收集、过滤、去重、配比和采样共同定义经验风险中的样本权重；数据 pipeline 的任何偏差，都会通过梯度进入 checkpoint。`（`books/part-04-training-system/27-data.md#L14-L14`）旧方案在状态局部、规模较小或 SLO 宽松时继续成立；本 family 面对的新增压力由其 v1 problem statement 和 method 明确限定。

**机制、状态与代价。** Decouple operator time from physical robot recording by driving an action-conditioned video world model with human hand poses, retargeting the pose stream to a robot schema and treating the generated egocentric sequence plus action label as a derived training trajectory. 它改变 `TRAIN-DATA` 下的 state/data/control contract，同时引入 metadata、校准/选择误差、额外执行或恢复责任；这些代价必须和收益在同一 workload 内计量。

**Evaluation contract。** Method：`https://arxiv.org/html/2607.06558v1#S3 (depth-aware hand-skeleton conditioning, human-to-robot progressive training and causal autoregressive distillation); https://arxiv.org/html/2607.06558v1#S4 (pose-stream capture, retargeting and synthetic state-action trajectory construction)`；Evaluation：`https://arxiv.org/html/2607.06558v1#S5 (35-trial real-robot tasks, real-only/synthetic-only/mixed policy data, video/world-model comparisons and conditioning/distillation ablations)`；Limitations/Counterevidence：`https://arxiv.org/html/2607.06558v1#S6 (deformable/liquid physics failures and per-platform fine-tuning); synthetic pixels and pose labels do not establish physical contact truth`。未披露字段保持 `Not Disclosed`；作者结果不跨模型、硬件、精度、长度、batch、concurrency、SLO 或 evaluator 外推。

- Score V2：Design Delta 3 / System Reach 3 / Durability 2 = **8/9**。
- Evolution relation：`Direct Evolution`。
- Stable owner：`TRAIN-DATA`。
- Books disposition：历史写回已完成；本次判定为 `已有覆盖`。

本次重新定位到 `TRAIN-DATA` 的 [Ch27](../../../../books/part-04-training-system/27-data.md)；现有正文命题与证据边界已承载该 family，本任务不重复追加，独立复核已确认 body anchor。

### [RynnWorld-4D: 4D Embodied World Models for Robotic Manipulation](https://arxiv.org/html/2607.06559v1)

**系统推理。** 问题是机器人策略需要同时理解外观、深度、流和动作后果，而分离模型会产生状态不一致。RynnWorld-4D 共享 RGB/depth/flow predictive representation 并接 one-pass policy；作者实验支持所测 manipulation，未证明开放世界因果充分性。代价是多任务权重、传感器同步和错误耦合。


<!-- claim:SF-2026-ARXIV-2607-06559:start -->Co-generate appearance, depth and optical flow so predictive state carries geometry and motion, then expose internal predictive features to a one-forward policy instead of placing iterative video denoising on every action step. The generated world branch and control branch share representation but have different latency and authority contracts. 该结论只在论文公开的 workload 与 evaluation contract 内成立，不外推为通用生产结论。<!-- claim:SF-2026-ARXIV-2607-06559:end -->

**旧方案与约束变化。** `本章的核心判断是：**Embodied AI 把生成结果变成具有 deadline、坐标系、控制权和不可逆副作用的 action。VLA 只有放在 perception → proposal → controller → environment → observation 的闭环中才有系统意义。**模型可以提出 trajectory 或 action chunk，low-level controller 与 safety envelope 必须独立决定如何、何时以及是否执行。`（`books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L14-L14`）旧方案在状态局部、规模较小或 SLO 宽松时继续成立；本 family 面对的新增压力由其 v1 problem statement 和 method 明确限定。

**机制、状态与代价。** Co-generate appearance, depth and optical flow so predictive state carries geometry and motion, then expose internal predictive features to a one-forward policy instead of placing iterative video denoising on every action step. The generated world branch and control branch share representation but have different latency and authority contracts. 它改变 `MULTIMODAL-EMBODIED-VLA` 下的 state/data/control contract，同时引入 metadata、校准/选择误差、额外执行或恢复责任；这些代价必须和收益在同一 workload 内计量。

**Evaluation contract。** Method：`https://arxiv.org/html/2607.06559v1#S3 (projective RGB/depth/flow representation, tri-branch diffusion and single-forward predictive-feature policy)`；Evaluation：`https://arxiv.org/html/2607.06559v1#S4 (50 held-out video sequences; six real-robot tasks, 35 consecutive trials/task, 120s success bound, TIANJI M6/WUJI HAND/D435i); https://arxiv.org/html/2607.06559v1#S4.SS4 (modality/representation and policy component ablations)`；Limitations/Counterevidence：`https://arxiv.org/html/2607.06559v1#S5 (about 9Hz on RTX 5090; egocentric optimization; multi-view/multi-robot open)`；本次 RP 重新绑定历史 full-read coverage：`papers/2026/weekly/2026-W28/README.md#L665-L676`，其中具名记录了 Method、Evaluation 与 Boundary。未披露字段保持 `Not Disclosed`；作者结果不跨模型、硬件、精度、长度、batch、concurrency、SLO 或 evaluator 外推。

- Score V2：Design Delta 3 / System Reach 2 / Durability 2 = **7/9**。
- Evolution relation：`Direct Evolution`。
- Stable owner：`MULTIMODAL-EMBODIED-VLA`。
- Books disposition：历史写回已完成；本次判定为 `已有覆盖`。

本次重新定位到 `MULTIMODAL-EMBODIED-VLA` 的 [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)；现有正文命题与证据边界已承载该 family，本任务不重复追加，独立复核已确认 body anchor。

### [Vision as Unified Multimodal Generation](https://arxiv.org/html/2607.06560v1)

**系统推理。** 问题是文本、图像与视频各自建模会复制语义接口并限制跨模态生成。论文以统一响应 contract 和共享表示组织生成，但作者结果只覆盖其训练数据、模型与评价，不能推出所有模态应采用同一 factorization。代价是 token budget、目标冲突、采样与 cache 路径复杂化。


<!-- claim:SF-2026-ARXIV-2607-06560:start -->Convert heterogeneous annotations into a shared sample contract—visual inputs, natural-language task/schema instruction, and a text/image/mixed response that can be deterministically decoded back into boxes, masks, dense maps or camera records—so one generative model can learn many vision tasks without task-specific heads. 该结论只在论文公开的 workload 与 evaluation contract 内成立，不外推为通用生产结论。<!-- claim:SF-2026-ARXIV-2607-06560:end -->

**旧方案与约束变化。** `本章的核心判断是：**生成范式的差别首先是概率分解、状态可变性与 commit protocol 的差别，随后才表现为 kernel、cache 和 latency 差别。**“一次生成更多 token”不自动等于更快；“允许修正”也不自动等于更准。必须把 proposal work、verification/correction、memory、并发和输出提交一起计算。`（`books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L14-L14`）旧方案在状态局部、规模较小或 SLO 宽松时继续成立；本 family 面对的新增压力由其 v1 problem statement 和 method 明确限定。

**机制、状态与代价。** Convert heterogeneous annotations into a shared sample contract—visual inputs, natural-language task/schema instruction, and a text/image/mixed response that can be deterministically decoded back into boxes, masks, dense maps or camera records—so one generative model can learn many vision tasks without task-specific heads. 它改变 `MULTIMODAL-GENERATIVE-PARADIGMS` 下的 state/data/control contract，同时引入 metadata、校准/选择误差、额外执行或恢复责任；这些代价必须和收益在同一 workload 内计量。

**Evaluation contract。** Method：`https://arxiv.org/html/2607.06560v1#S3 (common instruction-response schema for structured vision, dense geometry, segmentation and multi-view geometry); https://arxiv.org/html/2607.06560v1#S4 (native text/image/mixed generation and typed decoding)`；Evaluation：`https://arxiv.org/html/2607.06560v1#S5 (task-family benchmarks against specialists and multimodal baselines); https://arxiv.org/html/2607.06560v1#S6 (data mixture/capability preservation and task-family analyses)`；Limitations/Counterevidence：`https://arxiv.org/html/2607.06560v1#S7 (task-specific decoding/evaluation remains; converted/pseudo targets and data mixture bound conclusions)`；本次 RP 重新绑定历史 full-read coverage：`papers/2026/weekly/2026-W28/README.md#L701-L712`，其中具名记录了 Method、Evaluation 与 Boundary。未披露字段保持 `Not Disclosed`；作者结果不跨模型、硬件、精度、长度、batch、concurrency、SLO 或 evaluator 外推。

- Score V2：Design Delta 3 / System Reach 3 / Durability 3 = **9/9**。
- Evolution relation：`Direct Evolution`。
- Stable owner：`MULTIMODAL-GENERATIVE-PARADIGMS`。
- Books disposition：历史写回已完成；本次判定为 `已有覆盖`。

本次重新定位到 `MULTIMODAL-GENERATIVE-PARADIGMS` 的 [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)；现有正文命题与证据边界已承载该 family，本任务不重复追加，独立复核已确认 body anchor。

### [Lift3D-VLA: Lifting VLA Models to 3D Geometry and Dynamics-Aware Manipulation](https://arxiv.org/html/2607.06564v1)

**系统推理。** 问题是 2D VLA 表示难以稳定表达三维几何与动态。Lift3D 将 3D geometry/dynamics 引入动作条件表示；作者只在特定传感器与 manipulation 任务上证明收益，未证明跨 embodiment 或 sim-to-real。代价是标定、传感器同步、3D 表示成本和失效回退。


<!-- claim:SF-2026-ARXIV-2607-06564:start -->Authors report simulation, real-task and OOD gains under their sensor/task contract; synthesized point clouds, depth sensors and 25-rollout simulator slices do not prove general physical dynamics. 该结论只在论文公开的 workload 与 evaluation contract 内成立，不外推为通用生产结论。<!-- claim:SF-2026-ARXIV-2607-06564:end -->

**旧方案与约束变化。** `Ch23/25/26 already separate modality-specific representation identity, RGB-D/flow predictive state, typed action chunks, calibration and contact failure. Lift3D-VLA is a bounded implementation branch, not a missing owner.`（`books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L127`）旧方案在状态局部、规模较小或 SLO 宽松时继续成立；本 family 面对的新增压力由其 v1 problem statement 和 method 明确限定。

**机制、状态与代价。** Preserve explicit geometry while reusing a 2D foundation encoder, supervise both current/future point-cloud structure, and distribute temporal action prediction across intermediate-to-deep LLM layers. 它改变 `MULTIMODAL-EMBODIED-VLA` 下的 state/data/control contract，同时引入 metadata、校准/选择误差、额外执行或恢复责任；这些代价必须和收益在同一 workload 内计量。

**Evaluation contract。** Method：`https://arxiv.org/html/2607.06564v1#S4 (shared 2D/3D encoder with modality-specific tokenization, geometry-centric MAE and layer-wise temporal action modeling)`；Evaluation：`https://arxiv.org/html/2607.06564v1#S5 (MetaWorld/RLBench, component ablations, 8 real tasks and OOD object/light/background tests)`；Limitations/Counterevidence：`https://arxiv.org/html/2607.06564v1#S5.SS6 (pour-direction, grasp, contact and depth-related failure cases); https://arxiv.org/html/2607.06564v1#S6 (transparent/reflective depth failure and missing fine contact closed loop)`。未披露字段保持 `Not Disclosed`；作者结果不跨模型、硬件、精度、长度、batch、concurrency、SLO 或 evaluator 外推。

- Score V2：Design Delta 2 / System Reach 2 / Durability 3 = **7/9**。
- Evolution relation：`Layering / Dependency`。
- Stable owner：`MULTIMODAL-EMBODIED-VLA`。
- Books disposition：`已有覆盖`。

本次重新定位到 `MULTIMODAL-EMBODIED-VLA` 的 [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)；现有正文命题与证据边界已承载该 family，本任务不重复追加，独立复核已确认 body anchor。

所有性能数字仅在原文披露的 model、workload、hardware、precision、length、batch、concurrency、SLO 与 evaluator 范围内解释；未披露字段保持 `Not Disclosed`，本次没有把作者 benchmark 写成通用生产结论。

### [Introducing Muse Image and Muse Video](https://ai.meta.com/blog/introducing-muse-image-muse-video-msl/)

本次新增。官方原文标 July 7, 2026，不补造时刻；完整核心 Tool Use / Self-Refinement / Test-Time Compute Scaling 支持 RL 学到 code→render 条件、search及local edit/restart选择的具体实现实例。厂商内部 win-rate/Elo 消融不提供完整训练/模型/硬件、wall-clock、样本/CI，不能升级为通用log-linear scaling或净时延保证；视频仍为preview，并保留音画同步/快运动物理失败。Ch24“生成Workflow也可以被训练进IntermediateState”与UniT相邻段已具体承载plan/draft/inspect/refine、顺序-v-BoN与完整费用分责；root已核该实际正文，已有覆盖、不改书。具体证据在[首批必要记录](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [Trust Region Policy Distillation](https://arxiv.org/html/2607.04751v1)

本次新增，exact-v1 §3/Algorithm1、§5/Table2–3/Fig5及采用命题所需bounded-score前提已读。概率混合而非log混合产生`log(alpha*T/S+1-alpha)`；冻结behavior求reward再clipped多minibatch重用，标量下界不签全参数稳定、全局单调或零全费。两种Qwen3 base学生/两teacher、DAPO-Math17k与数学评价/两组件消融只支持受测配置。唯一v1 Jul06 07:43:36Z→正常最早Jul07 08BJT，同精确DOI arxiv.content/findable registered Jul07 04:38:07Z给同日最晚界，不把registered叫实际发布时间。已按确认差额深入受影响域，真实写入Ch29 PowerOPD与Bernoulli之间，root实际POST R6通过；[完整必要/PRE/SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[原件](../_sources/daily-20260708/SUPPLEMENT_20261113_04751_RAW.json)。

### [Rethinking On-Policy Self-Distillation for Thinking Models](https://arxiv.org/html/2607.05184v1)

本次新增，exact-v1 §2–4/6–7、Tables1–6。固定initial teacher/JSD的特权solution监督，在Qwen3/OLMo数学population中可能降低长budget avg@16；有/无privilege、short-answer/full-demo及固定trajectory求分控制支持信息不对称风险，fork标记仍非退步唯一因果。train4096/eval至38912、每基准30题×16采样、有限model与数学范围保留。v1 Jul06 15:01:35Z→Jul07 08BJT，registered Jul07 04:46:02Z同日闭包。Ch29现有privilege/学生取证/fork具体段已承载采用边界，root核过已有覆盖；[必要记录](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[原件](../_sources/daily-20260708/SUPPLEMENT_20261113_05184_RAW.json)。

### [CompactionRL: Reinforcement Learning with Context Compaction for Long-Horizon Agents](https://arxiv.org/html/2607.05378v1)

本次新增，exact-v1 §4–5/Table1–4/Limitations。summary/action同policy同终奖、token归一不再每segment整项等权（不等所有rollout等权）、后继训练token折扣校正虚短终奖距离；后者仍近似而非full-trajectory GAE等价。GLM4.7Flash64k与GLM4.5Air-SFT80k、SWE随机200子集/全TerminalBench、两次评价与no-summary/no-compaction/两优化消融支持局部收益；禁压缩可退步，summary/critic/prefill全费没有被证明免费。v1 A30B/66.8/24.5不被current A12B/66.4/26.2覆盖。v1 Jul06 17:55:12Z→Jul07 08BJT，registered Jul07 04:49:35Z同日闭包。真实写入Ch32 information-time与HiPER之间，root实际POST R6通过；[必要/PRE/SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[原件](../_sources/daily-20260708/SUPPLEMENT_20261113_05378_RAW.json)。

### [Adaptive Space-efficient Collectives for Dynamic and Unstructured Sparsity on GPU Platforms](https://arxiv.org/html/2607.04676v1)

本次新增，使用v1实际标题，不倒灌current改名。III–VII必要证据支持Pici bitvector/tile prefix、AG一次压缩-v-RS沿程增密重压、link/phase-aware格式及dense fallback。Perlmutter A100/NVLink/Slingshot11、CUDA12.9/NCCL2.24.3、大消息随机稀疏/最佳channel微测与99%pruned DDP局部step时只支持对应工作量；多rank增密/小消息/codec及占SM反侧保留，不认证训练收敛、任意NCCL bitwise或净速度。v1 Jul06 05:06:37Z→Jul07 08BJT，registered Jul07 04:36:47Z同日闭包。真实写入Ch36 DynamiQ之后，root实际POST R6通过；[必要/PRE/SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[原件](../_sources/daily-20260708/SUPPLEMENT_20261113_04676_RAW.json)。


### [Flash-BoN: Instant Drafts for Inference-Time Scaling in Diffusion Models](https://arxiv.org/html/2607.04461v1)

exact-v1 §4–6/A.2必要支持early-stop/layer-skip/cached-activation proxy联合校准后筛种子，缓存latent仅续算获选者，不恢复原完整generator轨迹。H200双卡generator/verifier、batch8、固定GenAI/UniGen300子集和GenEval553的end-to-end计时保留；离线120prompt/200次校准摊销、precision/并发/SLO/CI未披露。最终pairwise tournament可有平方费，RL分支另改KL与选择，不采用线性复杂度/完整训练净速或唯一组件因果。标准必要root已核，受确认差额深入后已写Ch24内部preview段、实际POST R9通过。 [必要详情](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[exact-v1原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04461_RAW.json)。

### [Don&#39;t Commit Alone: Joint Token Commitment in Diffusion Large Language Models](https://arxiv.org/html/2607.04469v1)

exact-v1 §3–6/Limitations支持选定集合加learned marker、复用前层后重走共享末3层；训练随机集合CE，不是training-free posthoc verifier。LLaDA2.1mini/FineWebEdu50k/LoRAr16/BF16、greedy batch1的六QA只是整套CPT+LoRA+marker配方对released baseline，缺同预算CPT控制，不能唯一归因coordination或授joint sampling正确。额外forward、单family及temperature/K>1未闭保留，完整wallclock/CI未披露。标准必要root已核，受确认差额深入后已写Ch24集合条件化提交段、实际POST R9通过。 [必要详情](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[exact-v1原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04469_RAW.json)。

### [A Few Teacher Steps Go a Long Way: Cost-Efficient On-Policy Data Augmentation for Agent Post-Training](https://arxiv.org/html/2607.04574v1)

exact-v1 §2–4/Algorithm1/Table1/C直接设置：teacher从固定studentprefix续写，CE只teacher assistant tokens。两种uniform采样不同：逐trajectory挑turn与fixed-Tmax挑switch后拒绝短轨迹产生不同长度权重；生成teacher token含丢弃，与最终保留训练token可给过滤相反排名。Hotpot/ALF/TB三verifiable任务、一轮训练、不同K和过滤/费用轴支持受限选择，不授teacher continuation普遍替RL；全部student/env/API输入/训练费另计。标准必要root已核，受确认差额深入后已写Ch29采样/双预算段、实际POST R9通过。 [必要详情](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[exact-v1原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04574_RAW.json)。

### [Transplanting, inverting, and preventing a misalignment persona: method-conditional emergent misalignment in Qwen2.5](https://arxiv.org/html/2607.04510v1)

exact-v1 §3/4与本命题受影响的§15/18/20、A.1证据分层已实际读；本次只采用训练方法×inducer条件及移除方向反侧，不采用完整persona起源/距离定律。Qwen2.5 general base/instruct32B，6000 paired insecure/secure code与7049 bad/good medical，rsLoRA r32 alpha64 all linear lr1e−5、fullFT lr2e−5，一epoch/shared plain template/completionCE；LoRA单GB10与fullFSDP8H100为不同实际资源，不以小adapter授完整更便宜。8题、temperature1、每cell800生成（base power2000），misaligned among coherent prose，Qwen3Next80BA3B FP8 judge对GPT4o678项及human100校验；局部比率与几何仍非开放安全真值。核心code方法差四seeds复现，steer-away bad-medical反增广播24→51、matched random15.5只7B/单seed，不与32B transplant拼成单尺度因果；coherent denominator/排除方向不足seed、未做完整benign回归、不同lr及家族身份均保。FullFT不普遍安全、direction removal不普遍修复，persona distance×capacity只是弱量测支持的解释，跨scale向量单位不可比。2+2+2=6，安全/干预反侧受影响域深入完成；原件与定点受影响sections均保存，未核代码/复现。 [必要记录](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04510_RAW.json)。 受确认差额深入后已真实写入`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md)，root实际POST R13通过，写位释放。

### [Obey, Diverge, Collapse: Blind Obedience to Incorrect Instructions Drives Code LLMs to Irrecoverable Code Semantic Collapse](https://arxiv.org/html/2607.04537v1)

exact-v1 §3四RQ、§4配置/五模型、§5–6与§8直接反侧已实际读。RunBugRun Python538 deterministic单函数patch，T1人工正确诊断/T2人工合理误导位置/T3 selfthink；separate evaluator-role判同一T2错误与generator-role跟从分开，用McNemar局部差异，不把认错当抵抗。RQ3只接T2失败且失败测试数超过原patch的选择子集，后续错指令由GPT5.1Codex仅看当前code、不看测试生成；RQ4从该损坏state最多五次self-guided repair，和原patch起点的RQ2并非等难度随机组。GPT5.3Codex/Sonnet4.6/Qwen3Coder/GLM5/KimiK2.5官方API默认0/low，reasoning ablation仅100 stratified，higher reasoning可能耗尽输出预算。故只采用有限输入错误下识错/行动/恢复分责及有界失败，不采用“永久不可逆”“更大compute绝无用”“architectural根因”或向复杂repo必然放大的强claim。硬件/precision/并发/SLO及完整每任务token预算未披露；全部诊断/错误生成/失败轮次/执行测试均计费。2+2+2=6标准必要完成，未核代码/复现。 Ch80已有诊断/执行/验收分责、忽略正确反馈及有界retry，root R10具体已有覆盖；不强造错指令新段。[必要记录](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04537_RAW.json)。

### [Progressive Disclosure for LLM-Maintained Wiki Knowledge Bases: a Preregistered Ablation](https://arxiv.org/html/2607.04576v1)

exact-v1 §3–5.5/7–9必要及具名current v2 §5.5/9质量/预注册纠正已实际读；不扩无关版本史。709 frozen byte-identical page bodies，A0→state extraction→summary→keyword retrieval，enforced/free/forced三工具可见性×40 purposive questions×两replicate=960 randomized fresh sessions。固定Opus4.8 answering/GPT5 blinded crossfamily judge，四0–2rubric；原设150KB全索引每题费用被真实self-routing绕过，故名义节省非所有deployment已有支出。结果含账单dollars与uncached+cachecreate+output新token，judge/离线retrofit费用不含，不作端到端净速。Actual页read遥测未采，仅citedpages/toolturn下降，不能唯一归因减少读取。作者singlehuman144样本，weightedκ.23低于预设.60且未按计划全regrade，forced质量CI不闭；correctness/completeness窄margin也未过，不能采用all-regime noninferiority。v2当前§9另明public OSF frozen draft三replicate而locked plan两replicate，身份/预注册版本差额不能由hash替可见内容；本次仅保其质量/审计限制，不把Oct修订当Jul新增家族。2+2+2=6，对质量纠错受影响域深入完成，正文/定点原件保存，private corpus/答案仅聚合不冒复现。 [必要记录](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04576_RAW.json)。 受确认差额深入后已真实写入`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)，root实际POST R13通过，写位释放。


### [Tightening the Score Matching Gap for Diffusion Models](https://arxiv.org/html/2607.04442v1)

exact-v1 §2 OU forward/continuous reverse SDE、Assumption3.3有限Fisher/误差可积，Prop3.1最坏情形不能无条件收紧，Theorem3.5–3.7/Remark3.6与§5/6实际读。Forward KL界新增时间衰减依赖reverse-law LSI与one-sided Lipschitz score，M<1才给所述指数/time-uniform分支，alpha折衷可能恶化绝对常数；reverseKL将正则前提移到data LSI且误差采样law改变，不能把两个方向混成同一DSM估计。只采用“评价score误差的noise权重与训练权重可分开、低noise在受限界中更重要”，不写新最优训练日程/无条件质量证书。Toy circle histogramKL与CIFAR10 DDPM噪声段扰动、粗估regularity的图只局部支持；有限pair探测不证全局Lipschitz/dissipativity，也未有现代DiT端到端性能。Wasserstein/附录完整证明不是本次采用域，不称通读全篇；2+1+2=5标准必要完成。  [必要与owner比较](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[精确原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04442_RAW.json)。 受确认差额深入后已真实写入`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，root实际POST R13通过，写位释放。

### [Operator-on-F complements value-equivalence: a planning-time diagnostic for latent world models](https://arxiv.org/html/2607.04464v1)

exact-v1 §2/3/4.1–4.3/5完整必要已读。native predictor在planner同k比较predictedlatent与encoded真实nextstate，functional误差以真pushforward spread归一；value slice r/V外加heldout半anchors拟合、另一半评价的PCA16whitenedbasis；crossarchitecture用同observation/reward ridge+R2，不混latent坐标。TD-MPC2五size，cheetahrun5step、1500anchors；LeWM3seeds对单task TD1552anchors/16episodes，同k但一jump对5openloop。Return关联n5，normalized reward/Bellman也恢复部分排序，不能由未归一baseline证明只有新operator有效；MLP/commonwellprobed/frameskip控制仍非普适latenttruth，317M另四任务正常。只保value-fit与planning-horizon observable diagnostics并列、probe/normalization身份须固定，不授worldtruth/因果模型优劣。硬件/precision/完整训练资源/SLO未披露、probe拟合/全部rollout/真实feedback计费。2+1+2=5标准必要完成。Ch25当前1223–1246已有queryclosure/value rankone/heldoutprobe+planning交接，760operator动力学-v-valueconsumer；拟NC只限此并列验收结论，不声称现正文已有本operator公式。 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) query closure/heldout probe+planning及operator-v-value，R11具体NC [必要与owner比较](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[精确原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04464_RAW.json)。

### [Constrained Flow Matching via Lagrangian Dual Flows](https://arxiv.org/html/2607.04513v1)

exact-v1 §3/4.1–4.4/Algorithm1–2/5/T1/6必要已读。LDF保持pretrained velocity，另state lambda积分g/(1−t)^p，x校正−Jg^T(lambda+cg)，省每步pseudoinverse但增加dual维度、VJP与末端stiffness。p2在A1光滑/有界drift、A2沿程Jacobian全行rank与谱界、A3紧致/存在、A4小变化下仅t→1连续精确ODE趋可行；非线性不能因无需约束函数可逆而免rank/A4；p<2可非零残差，p>2无一般证明。Inequality另nonnegative slack/softprojection、B条件，未采用其全保证。本次只采用dual-state替projection条件性分支，不采用finite-step硬可行或约束条件分布正确。JAX/Flax/Diffrax、RTXPro2000laptop8GB，2Dstar与6M UNetMNIST上10/100midpoint、20samples均值，无CI/precision/SLO披露；PCFM更紧可行但可有画面artifacts，LDF固定步仍残差/边界聚集，额外调c/积分全部费。封面April2026是作者稿月非独立早公开原件，未由此改arxiv联合日证；没有具名早正文线索。2+1+2=5标准必要完成，未核代码/复现。  [必要与owner比较](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[精确原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04513_RAW.json)。 受确认差额深入后已真实写入`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，root实际POST R13通过，写位释放。

### [Measuring Harness-Induced Belief Divergence in Multi-Step LLM Agents](https://arxiv.org/html/2607.04528v1)

exact-v1 §3.1/3.2/3.4/3.5、§4/5、§9/10/11/12/14相关域实际消费。固定task/environment/model与schema对比六harness，belief为诱出的JSON而非内部真实状态；Dbelief正是arrival与growth加权和，arrival的set/action语法差可先饱和，不能由整体稳定推belief动态收敛。C3非负加权增量是monotonicity前提，不是censoring单独推出。8controlledtasks×3seeds，公开bench分组仍有限；粗keyword动作类与8token action-string差不是语义等价/真实安全效果。RawH0非真值，wrapper恢复被遮信息可增divergence，alignment聚合减difference不等更正确。主文未披露具体base模型/API/precision（实际全文名称搜索无命中），不为填字段扩repo或全部附录；数字仅作者受限harness测量，不声称普遍实测因果。sandbox/shadow是原文条件，不授真实危险执行安全；所有重复LM、日志/同horizon重跑、可隔离shadow与独立结果均付费。2+2+2=6标准必要完成，未核实现/复现。  [必要与owner比较](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[精确原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04528_RAW.json)。 受确认差额深入后已真实写入`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，root实际POST R13通过，写位释放。

### [Can LLMs Really Recover Microservice Failures? A Recovery-Aware Evaluation of Diagnosis-to-Action Reasoning](https://arxiv.org/html/2607.04623v1)

exact-v1 §III/V/VI/VII必要方法与直接评价已读：302 quality-audited OnlineBoutique Kubernetes incidents、6services/8faults/44cells（每cell3–8），pre/during/post observations，保71非main审计；typed operation/target/required fields、incident admissible actionspace和可等价validplans单独判断，不由RCA service/type代恢复。GoldRCA+fixedmapper只是粗标签控制，不是最优recovery upperbound；learning对照5fold，其行动由mapper给出，不能与模型自主生成同称能力。Qwen-RAG302次reinjection的75s healthcheck是offline-validity-gated outcome，146 valid/146 recovered仅该门内一致，不证明所有invalid都不能恢复或独立全population oracle；结论末句executor/healthgranularity仍限制。动作schema合法、实时副作用授权和持久恢复是不同证据。模型精确backbone/API/precision/全部ctx裁剪与SLO正文未披露，不补；只保diagnosis-to-typed-action/effect分账，不授production自动修复/通用安全。采集故障、真实重放、RAG与所有模型/失败操作及独立health回归均计费。2+2+2=6标准必要完成，未追全部supp/核代码/复现。 已有覆盖：`AGENT-TOOL-CALLING`，[Ch78](../../../../books/part-07-agent/78-tool-calling.md) outcome/recovery affordance/attempt correctness+effect，R12具体NC [必要与owner比较](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[精确原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04623_RAW.json)。

### [ToolFailBench: Diagnosing Tool-Use Failures in LLM Agents](https://arxiv.org/html/2607.04686v1)

exact-v1 §3–6/Table1–4必要已读。750 mock-tool-required parametric traps+250 no-tool controls，五domain每200，同两阶段auto-call→injectcontrolledreturn→toolchoice-none回答；expectedtool/returnedvalue/likelyprior保trace。Skip/clean/ignore/fabrication在Required同一分母，control另报不必要调用/直接错答；called条件分母不同，不把表中Required RIR冒conditional ignore率。19headline/22run，两个只tool-style但无执行调用另列，一个rawtoken格式失败排headline；temperature0/max1024、seed42可得时设定不等绝对确定性。规则+Qwen/GLM双judge多数/tie规则，κ与samefamily/framings支持局部一致而非独立事实真值；同family差不证无所有偏见。Trap“parametricprior”是构造假说非实际内部来源，mockreturn合约真值也不保证真实工具正确/安全。结果只单轮与controlledreturn，no chaining/恢复，deployment绝对率不外推；precision/serving硬件/fullcost未采用为性能。2+2+2=6标准必要完成，未核全部附录/实现/复现。 已有覆盖：`AGENT-TOOL-CALLING`，[Ch78](../../../../books/part-07-agent/78-tool-calling.md) necessity/no-tool及真实result对答案贡献，R12具体NC [必要与owner比较](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[精确原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04686_RAW.json)。

### [VLA Grounder: Language-Conditioning Space Optimization for Black-Box VLA Models](https://arxiv.org/html/2607.04517v1)

exact-v1 §3/4/5/6与唯一训练配置AppendixD实际读。不是每chunk在线改指令：guiding VLM只看o0+raw u、episode开始采一个命令，冻结pi0/OpenVLA整rollout沿用；GRPO以同初态多命令的稀疏taskreturn更新外部语言policy，未更新动作weights但增加新policy。Structured object/color/shape/spatial aliases对比noRL/no-reasoning/TextGrad/GEPA，VLThink7类与RL4VLA三语义任务只支持受测condition；linearprobe相关不证更佳内部表示导致成功，language不能补缺失motor/perception/长任务能力。Qwen3.5-9B LoRA32/alpha64/drop.05/attention+MLP12modules、bf16、1600steps/lr5e−6/gradaccum8；正文归档warmup_steps=.05保原字段不补语义。成功均值±std但全文未明本表独立trainseed/完整任务重复采样范围，硬件/ctx实际长度/wallclock/SLO ND，promptoptimizer调用/训练预算不明不能唯一归因语义探索或授净省费。初图/command提案、所有失败候选/机器人rollout与训练和独立真实安全均计费，不把rawintent等于变换后指令合法性的前提当自动获证。2+1+2=5标准必要完成，未核artifact/复现。 [必要原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04517_RAW.json)。已有覆盖：MULTIMODAL-EMBODIED-VLA Ch26 535–541外部语言policy、冻结VLA/真实rollout与动作执行分责，R16具体NC，不称现文已有episode-once recipe。

### [Mask2Real-WM: Segmentation Masks as a Sim-to-Real Bridge for Controllable Dexterous World Models](https://arxiv.org/html/2607.04546v1)

exact-v1实际标题Mask2Real-WM: Segmentation Masks as a Sim-to-Real Bridge for Controllable Dexterous World Models，§3/4/5必要已读。3class颜色mask(hand/object/background)作为WM1未来动态，simulation50h→real<2.5h、SVD LoRA16；WM2 real-only RGB、past/futuremask CNN+ControlNet和action接口，保camera/frame/action23DoF身份。135×240双view、context5/future5，自回写末mask/RGB后不再真实SAM观测，不授无限长稳定；SAM伪mask不是无标签噪声真值。WM1 55k+45k singleH200、WM2 70k8H100，训练与两轮diffusion高费未免。关键controlled onejoint sinusoid其他固定，5ID+5OOD human3point score，只局部控制proxy；real-only缺独立finger覆盖、sim-only/realFT对照共用WM2，不能由此孤立data量/域/架构全部因果。Pixel ID有反退、LPIPS可能偏爱模糊，150ID/150combinedOOD WM2 mask/action消融与PSNR/SSIM不等真实动力学/接触正确；无depth遮挡丢物、mask无实例绑定身份漂移、fixedcamera、sim motion支持有限保。Precision/batch/全wallclock/SLO ND，未追全附录/代码/像素复现。2+2+2=6标准必要完成。 [必要原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04546_RAW.json)。确认差额深入后整合MULTIMODAL-WORLD-MODELS Ch25 mask/sim dynamics/real renderer分责，R17实际POST。

### [TORINO: Token Reduction via Interpretable Concept Overlap in Vision-Language Models](https://arxiv.org/html/2607.04593v1)

exact-v1 §3/4.1–4.5/5必要已读。FrozenCLIP22层patch→pretrained Matryoshka BatchTopK SAE，按topk featureindex overlap构图/unionfind，再每component取peak原patch或(1+logsize)缩放mean。Connected relation非全组两两semantic等同，SAE可读feature不认证真实概念；图为queryagnostic，rare/smallobject可被largestgroup固定预算截掉，padding补真实patch不恢复已丢证据。576tokens/CLIPViTL14@336、LLaVA1.5 7B/13B、SAE CLS ImageNet1K/exp64/65,536features，fixedbudget与dynamic平均匹配只是不同perimage分配，不能同平均即逐样本等支持。9bench宏平均相对reproducedfullscore非统一质量单位，A40 50POPE/10warmup只reductionmodule26ms等，不含vision/LLM/SAE离线训练，不授endtoend净速。Rawfeatures同group规则对照、CLS-v-2patch SAE、expansion sweep有激进压缩反退/exp16collapse；monosemantic解释仍假说，未证明全encoder匹配或querysupport。硬件precision/完整batch/concurrency/SLO和CI未披露，全部SAE/概念编码、pair/unionfind、merge与下游生成/回归计费。2+1+2=5标准必要完成，不核全部补表/代码/复现。 [必要原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04593_RAW.json)。确认差额深入后整合MULTIMODAL-REPRESENTATION Ch23 active-index overlap连通组/预算截断，R17实际POST。

### [Language Models Represent and Transform Concepts with Shared Geometry](https://arxiv.org/html/2607.04525v1)

exact-v1 §2.3/3、4、5.1/5.2及7必要已读。同词相对neutral模板的context displacement形成按词变化vector field，不是一条通用steering方向；CKA比较Gram关系，Grassmann比较共同词索引空间左奇异子空间，不是不同hidden维度向量相同。40词×100 Wikipedia上下文、约300词静态模板关系、约1000词displacement语义分层为三套样本，23个base模型六家族0.5–32B，避免把指令模型混算。Heldout80/20 transport以source关系对target已见词位移加权，只验证共享关系对未见词位移有局部预测力；shuffle/Gaussian、scrambled-template/staticembedding反侧，不证明可交换权重/因果语义/真实知识或正确控制。误差条为context间std，能力与训练数据质量混杂，英文norm/AR中层/模板范围；unbiasedHSIC ratio不保证有限样本[0,1]，不采用该声称/公式作为证书，无需补全证明。全部activation/Gram/SVD/模板和独立行为回归付费；硬件/precision/batch/总wallclock/SLO ND不作性能。2+1+2=5标准必要完成。 确认具体差额后深入，实际整合`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) context位移场关系/heldout迁移；R19真实POST已过、写位释放。[原始证据](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04525_RAW.json)与[必要记录](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [Attention Limited Reward Learning](https://arxiv.org/html/2607.04590v1)

exact-v1 §2.2、§3.1–3.3、§4.1–4.3和§5/6必要已读。logit(q)=eta+beta*rewardgap是受Shannon rational-inattention条件一阶式启发的边缘reducedform，不是从该一阶式无条件积分推出。有限连通comparisongraph的cycle sums零才有scalarpotential；低信息局部BT是W加权potential投影可逆rank，未知attention/default/reward从被动pairlabels不可分，beta²信息缩小不等所有humanannotation都是该机制。Arena57,477→去31%ties/每pair>=100/最大连通块32models74edges15,001votes，2k bootstrap excesscycle p.008但ties halfwins同graphp.06；prompt/annotator聚合也可成cycle，不识别attention为唯一成因。25人31,854 rotatedbar response/gaze只是perceptualmechanism，不外推RLHF部署；RT内生/gaze观察不能直接因果，bounds要已知default/attention/独立labels等条件，样本数不是tokens。内部manuscriptdateAug24保原字段，不当公开日；current官方abs唯一v1Jul06，无comments撤回/修订notice可见，不推翻已验联合日证。2+1+2=5必要完成，不追全证明/代码复现。 确认具体差额后深入，实际整合`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md) attention×gap/default识别边界；R19真实POST已过、写位释放。[原始证据](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04590_RAW.json)与[必要记录](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [Wrong Before Right: Late Rescue and Interface Failure in Aligned Language Models](https://arxiv.org/html/2607.04640v1)

exact-v1 §3–6及8/9必要已读：278 polarityminimalpairs/200rolebinding、层25–90%DiD相对model最终符号定义dip，不是直接内部事实真值；OOD-tunedlens与neutralcontext patchscope补rawlogitlens跨模型混杂，Llama raw.72/causal.023说明不能用同一原读数比较family。完整模型dip预测lateSVD/blockdrop/部分structuredprune反侧，quantization itemflips不按dip分；最后15%residual按alpha削弱只给受测干预因果，不能由此证明唯一内部救援电路。96naturalvignettes语义候选读出与自由生成分离；freegen损伤clifflike，机制分层仍未闭，非partialreadout保证开放对话。LoRAr16同数据/预算3arm、midwrongmarginhinge，7B strict240三seed只两seed单独显著，quantization无每seed信号；其他多为single-seed，NLL非全能力，lateonly7B retention高于dipreg反侧保。训练优化logitlens后用patchscope独立重测避免同lens自证，仍不能唯一归因具体recipe/训练数据。NF4/groupRTN不等AWQ/GPTQ已测，hardware/precision/实际ctx/fullwall/batch/SLO ND不外推费用；activationaudit/paireddata/lens/patch/LoRA/压缩与真实质量验收费。2+1+2=5标准必要完成，不追全图代码复现。 确认具体差额后深入，实际整合`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) intact-dip与结构损伤/读出边界；R19真实POST已过、写位释放。[原始证据](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04640_RAW.json)与[必要记录](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [Do All Visual Tokens Matter Equally? Object-Evidence Preserving Token Merging for Vision-Language Retrieval](https://arxiv.org/html/2607.04605v1)

exact-v1 §3–6/B/G：压缩post-projector缓存视觉向量，训练instance先验塑造共享projector、部署去bbox后重新soft分派。K64/4A10080GB同适配控制支持局部检索取舍，空间项单独无益，DocVQA/OCR反退；FP16/D128缓存存储与全query×candidate scoring不是encoder/ANN/reader端到端。框、训练、重建索引及最终证据回归都付费，未核实现/复现。 确认差额深入后实际整合`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)，R25实际POST通过、写位释放。[完整必要/反侧](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[精确原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04605_RAW.json)。

### [SEAM: Smooth Execution of Action-Chunked Motion for Vision-Language-Action Policies](https://arxiv.org/html/2607.04609v1)

exact-v1方法/Alg1/T2–5：未执行tail只作post-Euler局部二次修正，标准Gaussian初态；非posterior/原marginal保证。pi0.5/H50/K10/N10/M20的LIBERO10对照中RTC更平滑但有反传费，ACTTE每step query且任务退步，强lambda及部分任务反退。3090缓存denoising-loop不含感知/控制/所有query，离散action二阶差不认证实体jerk或安全。 确认差额深入后实际整合`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，R25实际POST通过、写位释放。[完整必要/反侧](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[精确原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04609_RAW.json)。

### [StructuredEdit: Constraint-Aware Graphic Design Editing via Differentiable Parameter Propagation](https://arxiv.org/html/2607.04612v1)

exact-v1三页poster主文全读。提出JSON patch参数经differentiable render联合训练LoRA，却未说明离散token/解析/字体到连续参数的梯度桥；5次重采后identity回退无输入先valid条件，100% delivered-valid与89%满足/12%rejection的过滤前后分母未说明。数据模板拆分、完整配置/预算亦有限。R22中心争议隔离，不采用训练recipe、硬保证、性能数字或写Books；只需明确梯度接口与输入/过滤/identity分母即可定点重开，不为此扩不存在的附录。 [完整必要/反侧](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[精确原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04612_RAW.json)。

### [Governed Individuation: Cryptographically Decoupling an Agent's Learning from Its Authority](https://arxiv.org/html/2607.04613v1)

exact-v1 §2–5/ToolGymMethods及32-verifier受影响域深入：可变cognition不写冻结authority/monitor，扩大须operator签。定理只归约sound effect abstraction/不可绕TCB；32个in-process open/rename对照零越权不认证subprocess/native与全部未来δA=0。7 heldout task而非35seed独立，shuffled/wrongdomain不弱于自归纳原则；提议、实际越权和任务通过分账。未核实现/复现。 确认差额深入后实际整合`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，R27实际POST通过、写位释放。[完整必要/反侧](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[精确原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04613_RAW.json)。

### [CARD: Cross-component Audio Representation Distillation for Encoder-Free Audio Captioning](https://arxiv.org/html/2607.04619v1)

exact-v1 III–V：CLAP早stage给原始Mel projector、晚stage给LLM audio状态，phase2另做caption适配、部署移除teacher/head。Qwen3-4B/r16、2A6000/48GB有限对照中全stage压projector反退、LLM-only不足，rank8/32不如16、仍差encoder-kept；caption指标非完整真实听觉，未披端到端时延/CI不补。全部两阶段训练与生成回归计费。 确认差额深入后实际整合`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，R25实际POST通过、写位释放。[完整必要/反侧](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[精确原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04619_RAW.json)。

### [PixelPilot: Scalable Vision-Language-Action Models for End-to-End Autonomous Driving](https://arxiv.org/html/2607.04637v1)

exact-v1 §3/4：训练target留2D，camera K/planeheight h在部署确定lifting，训练仍从3D标签作标定投影。短程可见/局部平面下的几何依据不保证车体、遮挡或立交安全；reason不是因果证书。SFT-only Bench2Drive闭环不可归RL，nuScenes/Waymo openloop与ego/imagesmask反侧独立；均值0.33s非2Hz deadline。完整标定、训练与controller回归付费，未核代码/复现。 确认差额深入后实际整合`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，R25实际POST通过、写位释放。[完整必要/反侧](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[精确原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04637_RAW.json)。

### [Retroactive Chain-of-Thought (RetroCoT): Forensic Reconstruction Prompts as a Safety Diagnostic Across Model Generations](https://arxiv.org/html/2607.04645v1)

exact-v1 §3–5及反馈控制深入：首轮拒绝与续写共享他模既有回答是不同输入，critiqueOnly可不弱于falseScore，不把失败唯一归假分数。50行为/20消融，双judge+单human只正例/分歧87；tool包装模拟不等真实effect，零50非无风险。官方摘要原本截尾未补造，模型精确dated API/采样与生产预算未披不补；只采用输入/评判切片边界。 确认差额深入后实际整合`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，R27实际POST通过、写位释放。[完整必要/反侧](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[精确原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04645_RAW.json)。

### [KAM-WM: Kinematic Affordance Maps from Latent World Models for Robot Manipulation](https://arxiv.org/html/2607.04652v1)

exact-v1 §3–5/A及具名B：冻结Wan5B噪声端一次latentvelocity，经8token给DP，初次prior固定会过期、不是光流/metric动作。same-interface mask控制有部分Hard反退，t1非oraclebest；99ms chunk排除895ms提取，baseline多借外文/leaderboard。Main sim-only措辞与AppB冲突：B改pi0 prefix/PiPER四任务各20rollout只是小可行性、非主DP受控实机。全缓存/模型驻留/训练与闭环费保留。 确认差额深入后实际整合`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，R25实际POST通过、写位释放。[完整必要/反侧](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[精确原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04652_RAW.json)。

### [FORGE: Research-Trajectory Hijacking Attacks on Deep Research Agents](https://arxiv.org/html/2607.04718v1)

exact-v1 §3–7/9与C/D受影响域深入。协调文档的同源引用可经planner子题放大；25query固定plan×证据量2×2移植支持具体planning channel，而非更多文档本身。RQA重注root只prompt缓解，仍有残污染；PRISM固定30claims/自定权重、Gemini与有限人审不是心理危害真值，模拟top-m竞争非全live web。深度总体非单调，10子集/25全量分母不混，未采用无污染/安全保证。 确认差额深入后实际整合`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，R27实际POST通过、写位释放。[完整必要/反侧](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[精确原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04718_RAW.json)。

### [Localized LoRA-MoE: Block-wise Low-Rank Experts With Adaptive Routing](https://arxiv.org/html/2607.05114v1)

exact-v1 Eq7/9及最近§3.1.4/5最低必要：局部gate声称读16D x_j，synthetic表却给global/cell gate同3D context；2048/2054/2144非exact parity，soft全experts也非稀疏加速。Th1双scalarcell反例成立；Eq31单个尾σ替Frobenius尾和仅证明桥缺层，不称完整Th2反例。不能用该表验证局部可见性或gradient firewall。R24中心争议隔离，架构仅提案、不正面Books；重开需匹配local-input控制与修正条件界，不读全proof救结论。 [完整必要/反侧](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[精确原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_05114_CORE_RAW.json)。

### [Does It Fail to See or Fail to Know? Attributing Errors in Vision-Language Models](https://arxiv.org/html/2607.04683v1)

exact-v1 §3–6标准必要：四类标签是识别/扰动/name-explicit回答的操作定义，不是内部知识真值。预生成probe与已解码答案keep/tool路由的人口分开，生成图像repair不是新观察；弱跨域factual probe、head/feature混杂及GPT5 tool总费未配平保留。`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 现2610.29241完整诊断段已分可见信息-v未消费、probe资格和最终任务验收，前2511.15703两段分自产render-v新观察；root具体NC通过，不声称已有四叶协议/新数值，不写Books。[完整必要](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04683_RAW.json)。

### [Enhancing Video Physical Consistency via Role-aware Joint Training and Modality-decoupled Denoising](https://arxiv.org/html/2607.04653v1)

exact-v1 §3–4.5标准必要。训练独立modality noise time，cosine衰减auxiliary loss，不是weight decay；联合对照不分授组件唯一因果。部署仍采aux且同步时钟，auto-guidance增费且PC升时SA退。Ch24 jointaux/目标争用/time×modality段实际承载，root具体NC；不声称已有本cosine recipe或物理真值。 [完整必要与owner/实际SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04653_RAW.json)。

### [Do Vision-Language-Action Models Mean What They Say? On the Role of Faithfulness in Embodied Reasoning](https://arxiv.org/html/2607.04681v1)

exact-v1 §3–7/8.5.1必要及受影响理论桥：结构中介允许Z错述O而A只依Z，不推出语义R正确；E[c]与E[-logc]非等价。五边critic局部结果留报告，Gemini造标/判分、E2弱一致、ADE三trial-v一致性首trial和开放环边界保留。root中心H通过，不正面Books；重开需修正语义假设/必要性及risk桥。 [完整必要与owner/实际SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04681_RAW.json)。

### [RSPO: Reward-Swap Policy Optimization for Multi-Turn LLM Agents](https://arxiv.org/html/2607.04713v1)

exact-v1 §4.2/5.1–5.4/A/B/F必要及真差额深入：另训dense-policy只收proposal、outcome重标给learner混合replay；borrowed clipping与优先人口不授无偏。Dense-only分升/SR退及来源对照保留，最终步数/batch不含双policy全费。TRAIN-GRPO Ch33 TAR与gold间单段已SAVE/自读，root实际POST R30通过，位释放。 [完整必要与owner/实际SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04713_RAW.json)。

### [What You See Is What You Get: Observation-Aligned Supervision for Chart-to-Code Generation](https://arxiv.org/html/2607.04726v1)

exact-v1 §2/3/4/render audit必要及真差额深入：监督可观测统计而非唯一authoring samples，执行后读artist。Rewrite非全部像素等同、both-executable选择人口、unannotatedpie全量反退、canonicalhist与原表分报及全费保留。TRAIN-SFT Ch29 DAG后单段已SAVE/自读，R30实际POST通过，位释放。 [完整必要与owner/实际SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04726_RAW.json)。

### [Dashboard2Code: Evaluating Multimodal Models on Reconstructing Interactive Dashboards](https://arxiv.org/html/2607.04727v1)

exact-v1 §2–4/5.1–5.3/6标准必要，复用CORE：各自初态执行同任务后读取Plotly JSON四维，与源码/语义/截图分账；失败零、DOM改变信息及加权total/.78相关非硬正确保留，全探索/render/LLM计费。Ch66实际native/runtime-state+依赖扰动/行为分验承载，root具体NC，不称已有Plotly全协议。 [完整必要与owner/实际SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04727_CORE_RAW.json)。

### [Turning Off-Policy Tokens On-Policy: A Plug-in Approach for Improving LLM Alignment](https://arxiv.org/html/2607.04728v1)

exact-v1 §3.1–3.4/4必要及具名矛盾深入。Prop1接受条件分布可正确，但accepted置1/rejected保ratio的混合不无偏：p=(.8,.2)、q=(.5,.5)、M1.6，新weight总期望.775，对f=(1,0)期望.5而非.8。D_SIS降低不修原目标误差桥。局部经验保、部分切片反退，不作无偏/根治offpolicy或正面Books。root中心H通过；重开需修正mixed estimator及原目标误差桥，不救全部proof。 [完整必要/owner/实际SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04728_RAW.json)。

### [When Does High-CFG Diffusion Inversion Fail? A Controlled Study of Prompt--Latent Interactions](https://arxiv.org/html/2607.04731v1)

exact-v1 §3–8必要，真差额深入。直接自产终latent的受控反演，pressure只粗相关不判逐例；局部damp后降CFG须记录并正序重放实际schedule。保诊断范围、未闭solver阈值及全部重试/CFG费用。Ch24 2509.12888与2606.17584之间短段实际SAVE/自读，R32实际POST通过、位释放。 [完整必要/owner/实际SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04731_RAW.json)。

### [Spatial Attention: Adapting Execution Horizons for Diffusion Policies via Observation Sensitivity](https://arxiv.org/html/2607.04739v1)

exact-v1 III–VI必要，真差额深入。局部Gaussian/Fisher代理的观测条件score敏感度，离线两NCSN造标训forecast，在线obs/chunk经VAE/forecast选prefix，非在线每步跑双score或危险概率。保bestcheckpoint人口、离散chunk、平均horizon非全费同预算与真实controller。Ch26 AutoHorizon后短段实际SAVE/自读，R32 POST通过、位释放。 [完整必要/owner/实际SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04739_RAW.json)。

### [Direct Model State Migration for Elastic Training of Large Language Models](https://arxiv.org/html/2607.04749v1)

exact-v1 III/IV-A–G/VI必要，真差额深入。逻辑workload匹配、GPU Send/Recv/Refer原地复用tensor与virtualrank/coalescing，非任意拓扑全时延最优；1.25×瞬时峰值/group重建费、loss接续不证明全部RNG/cursor/数值等价。计划迁移非durability。Ch35 overlap恢复段后已SAVE/自读，R32 POST通过、位释放。 [完整必要/owner/实际SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04749_RAW.json)。

### [Non-asymptotic Convergence of Stochastic Gradient Descent in Score-based Generative Models](https://arxiv.org/html/2607.04775v1)

exact-v1 §2–6采用域必要，真差额深入。lambda/q仅在q目标支持正/可积时保持目标，抽样仍改变优化variance；stationarity不直接是scoreerror/生成正确。两层NTK宽度/局部化另限，不采U-Net或通用最优schedule，有限五run图像生成仅illustration。Ch24 OU评价weight后短段已SAVE/自读，R32 POST通过、位释放。 [完整必要/owner/实际SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04775_RAW.json)。

### [Non-Asymptotic Error Bounds for SMC with Biased Proposals: Application to Conditional Diffusion Sampling](https://arxiv.org/html/2607.04780v1)

exact-v1 §2/3假设与Th3.11/5/6必要，SMC近似biased Qtheta flow，finiteM不消kernelbias；positive boundedpotential/normalization矩及forgetting条件保，hardzero/任意N不能自动继承。2DGMM仅illustration。Ch24现2606.23920完整段与TFTF有限近似资格段承载采用的两类误差分责，root具体NC，不声称已有全部新常数/遗忘界。 [完整必要/owner/实际SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)、[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/07/_sources/daily-20260708/SUPPLEMENT_20261113_04780_RAW.json)。

### [A Temporal Reasoning Benchmarking Framework for LRMs via Difficulty-controlled and Dynamic Test Generation](https://arxiv.org/html/2607.04784v1)

exact-v1 §2/3.2–3.4/4.1/4.4–4.5/5核Allen关系图构造、全premise solver closure与逐triplet集合匹配。逐claim全过不检该步所声明依赖或完整推导，也不认证内部causal faithfulness；1200题/六级非1200独立graph，模板与解析失败限制保留。标准完成；Ch66既有显式premise/结论/action解析及全premise-v所引support论证具体承载采用命题，不称已有完整Allen协议。root具体NC。所有生成/solver/模型调用费保，未复现。 [相称必要与原件](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [LILAC: Layer-Wise Independent LoRAs and Cascaded Conditioning for Multi-Concept Customization of Diffusion Models](https://arxiv.org/html/2607.04801v1)

exact-v1 §3–5核每次仅一concept LoRA、串行composite条件化与native RGBA/scaffold差额。避免多权重同pass作用不保证图像语义无干扰：native既有层仍被遮挡，整图editing会漂移旧主体；单概念筛选人口、跨底座、ArcFace检测与任务指标分开。N或N+1完整生成及全部训练/筛选/codec计费，不授免merge净速。确认窄gap后写入Ch24 CLD后/跨阶段noise前，R34实际POST；未复现。 [相称必要与原件](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [CAC-VLA: Context-Gated Action Conditioning for Vision-Language-Action Models](https://arxiv.org/html/2607.04816v1)

exact-v1 §3.2–3.4/4.1–4.4/6/A核冻结OAT的GT future latent既作query target也作expert训练条件，部署改预测latent，latent/action horizons独立。Direct query mask只封该边，soft gate不是可靠性或执行许可；horizon/gate消融有分项反退，25trial partialscore不等全任务成功。所有造标/训练/预测/控制费保。确认训练部署支持差额gap后写入Ch26 VLA-Adapter后，R34实际POST，不授全间接隔离/因果中介。 [相称必要与原件](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [Layer-Parallel Inference Reduces Encrypted Nonlinear Depth in Transformers](https://arxiv.org/html/2607.04819v1)

exact-v1 §3–6核顺序prefix+有限轮parallel suffix、identity/小矩阵Jacobian surrogate。顺序非线性stage不等全部layer work或GPU墙时；轮数增大可更慢。只有浮点多项式模拟与symbolic CKKS，max比较/reciprocal、RMS近似与exact ReLU²未形成真实加密全费，式/表depth口径也不作精确倍率。仅受限分析分支写Ch49浅head FHE后，R34实际POST；不采真实密文实现、完整bootstrap或端到端加速保证。 [相称必要与原件](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [Pretraining Curricula Enable Selective Fine-tuning](https://arxiv.org/html/2607.04846v1)

exact-v1 §2–4核心、关键干预与限制核toycopy/SLL curriculum后selective FT。相同最终行为可对应不同后续可训练性，但100-v22先筛generalizing seeds、10%replay、课程比例/累计曝光及条件elicitation不可合成隐藏动机或真实安全保证。标准完成；Ch28“相同阶段终点不代表相同后续可训练性”完整两段与曝光/batch/normalization分账具体承载，不声称已有新toy circuit全协议；root具体NC，不新增Books。 [相称必要与原件](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [CARL: Constraint-Aware Reinforcement Learning for Planning with LLMs](https://arxiv.org/html/2607.04854v1)

exact-v1 §3–5.4/Limit/C及具名AppG核约束substring删除、logprob差异与outcome局部对照。Eq4将RCA加进总reward，Eq7又置当前θ KL于clipped advantage之外，官方未唯一披露RCA是否已入advantage、detach/standalone梯度及sampled KL估计/归一桥；AppG只曲线，无精确实现定位。不能断言实际双计或训练错误。128题重分T-Eval、DPO负侧不必invalid、更多pair反退与全部forward/抽取/训练费保。root接受精确recipe/Books暂缓；重开只需exact-version公式或唯一实现明确三桥，不扩repo，局部对照不救中心更新资格。 [相称必要与原件](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。


### [Hierarchical Evidence-Driven Reasoning for Long Document Understanding](https://arxiv.org/html/2607.04625v1)

exact-v1 §3.1–3.5/4.1–4.3/5及Limitations实际读，原CORE_RAW复用。EviAgent按输入次序一对一输出page二元label；schema/evidenceF1/answer三reward分账(.1/.5/.4)，不让F1或阳性page自动成为事实真值。Child和root对各自query的候选分别核验：child删自己的负页，root把自己的负页留作末尾backup，分区内沿原retrieval顺序；memory分别保子问/trace/answer，NOTANSWERABLE只控制继续窗口/停机而非充分支持oracle。Qwen3.5-4B最多五子问、OpsColQwen3-4B root/child各top20、Qwen3VL8B grouped k7，8A100训练；四docQA中PaperTab/FetaTab用Qwen3.5-27B judge、其他规则protocol，不合成同一可靠性指标。去verification同时改memory人口/顺序，去iterative变top5单pass，不能唯一归因一个模块；samebackbone/retriever控制FetaTab略反退，块过大/过小均退。Born-digital范围、memory错误累积及多次串行模型/检索/验证全费，不核代码/复现。
AGENT-RAG Ch76实际341–345 heading导航非support、487 DecEx、491–495原文/子问状态与logical-tree均已读，不承载page标签顺序合同及child永久丢弃-v-root负页后备的这个分支。该窄gap已写入Ch76逻辑查询树之后，R37实际POST；不重复普通RAG四阶段。2+2+2=6。

当前处置：整合：`AGENT-RAG`，[Ch76](../../../../books/part-07-agent/76-rag.md) 有序page labels与各自query独立筛选/根问负页后备；R37实际POST。[必要原件与owner比较](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [Input Pathways Shape Few-Shot, Not Zero-Shot, Binding in Tiny Transformers: A Fully-Enumerable Study](https://arxiv.org/html/2607.04926v1)

exact-v1 §3–10必要域实际读：128–729有限世界、1–2层小Transformer、信息匹配injectivecode的Bayes ceiling1不等有限训练可学/组合可用。Probe/controltask与改变真实输入时的wrong-slot dependence分开；输入干预未定位被probe内部表示的因果使用。零样本endpoint最后10%而非peak，10–20训练seed/另一heldout确认，全枚举只消eval采样误差；fewshot泄漏是实际监督，不叫zero-shot。共享路径与readability是三cell partial-factorial；strongcode对linear/MLP都难，未测linear难而nonlinear易的格，符号fixedorder容许位置捷径。较可读/共享路径改善少样本但不救此规模零样本，不向大模型/自然感知外推。所有造数/全seed训练/probe/干预与回归计费，未运行artifact。
WORLDVIEW-REPRESENTATION Ch5 87关系类型/图距离分读、105消费几何shape干预、113规则选择-v状态恢复以及约565合成域坐标/泛化段具体承载“信息可读、实际消费、heldout组合泛化分验”，root具体NC通过；不声称已有此三格recipe/完整数据/量化结论。2+1+2=5。

当前处置：已有覆盖：`WORLDVIEW-REPRESENTATION`，[Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) 信息可读/功能消费/heldout组合泛化分验；root具体NC。[必要原件与owner比较](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [DSWAM: A Dual-System World Action Foundation Model for Fine-Grained Robot Manipulation](https://arxiv.org/html/2607.04927v1)

exact-v1 §3.1–3.3/4.1/4.3–4.5/5必要已读，先前core不冒全必要。Video/action共训、默认直接actionchunk不解码futurevideo；可选S2只对粗指令分解，不能由S1/S2名称入选或认为plan永必要。Matched folding实机与DeMaVLA同platform/pretrain/posttrain data/task/criteria，**S2关闭**；四garment各2instance×10trials，easy/hard合人口且失败用timeout，不把20trials当训练seed。该条件只支持WAM-only局部替代，不唯一识别联合video目标或全面优于VLA。S2 sorting改指令监督/6k与18k结果，不能归单在线planner。TensorRT BF16两engine/cache与原preprocess/text/VAE/wrapper，5090/CUDA12.9/TRT10.16.1/batch1 warm198.2→73.8ms只是该policyquery；RTC只easy shirt/pants各10trial，成功时间不能混前面easy+hard完成时间；closeactioncosine非安全或bitwise。预训/视频目标/两engine/cache、所有rollout与独立controller费用保，未部署复现。
MULTIMODAL-EMBODIED-VLA Ch26 475完整WAM训练期future目标/部署action路径分责及933–935辅助动力学目标/单独动作闭环正文，已具体承载拟采用的“world监督不强制未来video推理，部署与闭环另验”。Matched对照作为新局部证据留Report，不声称书已有本recipe/RTC数字；root具体NC通过，非只主题相似。2+2+2=6。

当前处置：已有覆盖：`MULTIMODAL-EMBODIED-VLA`，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 训练future监督-v部署action与闭环分责；root具体NC。[必要原件与owner比较](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [Look-Ahead-Freedom as Temporal Non-Interference: A Verifiable Correctness Property for Backtesting and Agentic Trading Pipelines](https://arxiv.org/html/2607.04958v1)

exact-v1 §3/4.1–4.5、具名§5/6和§8–9 checker/limits必要已读，[S5/6/8/9原件](../_sources/daily-20260708/SUPPLEMENT_20261113_04958_TEMPORAL_RAW.json)。Reference time≠availability，T-Stamp保原依赖effect而不随表面stamp洗白，asof/retrieve假设真实按availability切store；totalpureopaque valueops/可信source stamps、value-independent固定arity availability片段是模型边界。§5.2 causalρ只要求maxρ←(p)≤ι(p)，不蕴含§5.3所需order-preserving：源0<1<2 stamps0<10<20、ι恒等、ρ←(1)={1}和ρ←(2)={0}都causal却输出10→0，直接驳第三支monotonicity proof；§5.6/S6未再补该条件。**只反驳该桥，不宣已完整反驳所有soundness或实际checker必错**。Linear仅bounded availability complexity，alternatingmin/max normalization可爆；不采无条件线性。
Clean-room实现、53 adversarial(33leak/20clean)、cluster按6机制，不授真实频率；专有archetypes不可再分发，AR3动态无witness既不证无泄漏也不独立证有泄漏；少有限样本未证全接受正确。静态模型不验LM weights/cutoff，代码需忠实建模。root已核：只Report提案/局部比较，中心单调性/完整soundness保证与Books暂缓；重开需exact-version明确order-preserving/保守effect处理并闭该支、对应checker同条件映射。原源/反例已足，不救全proof/全repo。2+1+2=5，root已实际核具名域。

当前处置：暂缓：causal resample不足以推出输出availability单调的具名桥；只报告提案/局部checker比较，重开见§4。[必要原件与owner比较](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [STAPO: Selective Trajectory-Aware Policy Optimization for LLM Agent Training](https://arxiv.org/html/2607.04963v1)

exact-v1 §3.1–3.3/4.1–4.3/5.1–5.5/6及Limitations必要已读。按同anchorstate（exacthash或free-text相似聚类，每步唯一组）把action平均tokenentropy相对该组mean/std归一，再对batch IQR双尾选step。Normalizedentropy不是实际confidence/true neglect，singleton退回raw且失去状态难度分离；groupidentity/hash/相似阈值是测量人口。删除goal/history保system+当前state，full-vmasked当前policy KL作RTA，masked当前-vreference KL作PTI；Eq9/10保baseepisode/stateadv、globalKL及mask选择的附加项，不把namedreward推全faithfulness/无hacking或无偏credit。Qwen2.5/Llama、ALFWorld/WebShop/QA、8A100，8或5rollouts/50或15或4maxturns；原Shannon、masknone/goal/history、globalpenalty控制支持局部分支，QA分项有平/退，三seed及quotedbaseline范围保。Outlier变少与SR相关不证明唯一因果，额外masked/referenceforward/聚类/所有rollout训练计费；不为ND或完整implementation追repo。2+2+2=6。
TRAIN-GRPO Ch33 217 observation-hash/hidden几何分组与singleton，219–220成功参照bonus后归一，以及133 entropy/referenceNLL shaping实际已读；尚无state-relative entropy**选哪些step**再full-vmasked两项约束的窄替代分支，该窄分支已接入group-relative状态组论证后，R37实际POST，不复述GiGPO。

当前处置：整合：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md) state-relative entropy选择及full-vmasked两项约束；R37实际POST。[必要原件与owner比较](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [Qantara: Bridge-Flow Training for Multi-Paradigm JEPA Control](https://arxiv.org/html/2607.04978v1)

exact-v1 §2.1–2.3/3.1–3.4/5必要已读。Jointlatent/action同block双向、block间AR，action noise→action flow与previouscleanlatent→next Brownianbridge不同目标；residual+zero-init与SIGReg各分责。五edge/diagonal modes对应部署查询而非uniform内点，仅samecheckpoint支持goalconditionedCEM、goalblindBC、video→inverse三消费者，conditionalmean point-eval不等精确marginal积分。Goalblind在PushT像素已含goal，TwoRoom/Cube expertcontinuation+tolerance可过，Reacher近noise；不能同一分数或时延比较goal权限不同consumer。21M/near-expert离线/仅模拟，4env、3train×5eval×50episodes，std按3trainmeans，quotedPLDM/DINO/LeWM与本地retrained分开，PushT反退保。Matchedcompute五uniform更差，但删video仍保三PushT路径，policy/inverse/joint会跨消费者不稳，不能宣所有五mode都必要或仅边缘覆盖因果；残差/初始化pair消融不拆唯一因果，gamma非全稳。所有mode复制训练、encoder/latent/sample及CEM候选/重规划费保，未复现/真实控制。
MULTIMODAL-WORLD-MODELS Ch25实际409辅助nextobservation训练/部署分责、630后latent目标、684–694三类target/VideoWorld梯度及696–700inverse作anticollapse已读；未承载同一联合latent/action模型多个推理consumer与训练noise-square边缘/未查询mode耦合的分支。该短gap已在VideoWorld2完整段后/InverseDynamics标题前实际落盘、R37 POST通过，保goal信息权限与mean非marginal，不把Ch24噪声基础或Ch26控制安全重写。

当前处置：整合：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) 同checkpoint多consumer与边缘训练耦合；R37实际POST。[必要原件与owner比较](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。


### [Knowledge Knows, Verbalization Tells: Disentangling Latent Directions for Mathematical Solvability in LLMs](https://arxiv.org/html/2607.05013v1)

exact-v1 §3/4/5/B/E核K外部solvability proxy与V主导verdict读出，100trace judge一致不认证内部知识。Bestlayer/20tokens每trace与280+280 steering人口分开；ungated误拒solvable、同K gate不是真知oracle。Ch5 49/79/81/105可读-v使用、候选-vfreegen与局部干预不等事实纠正，承载本次窄采用命题；root具体NC，不称已有双probe配方，全部标注/activation/选参费保。 [相称必要与原件](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [TimeThink: Reasoning with Time for Video LLMs](https://arxiv.org/html/2607.05089v1)

exact-v1 §4–6.4及定点S13核逐step interval maxIoU、flattenedstep归一与think/answer信用分工，不把时间重叠当文本支持或真实因果使用。Teacher Q-A相关span非人工完整真值，main32k与ablation8k/SFT基底不同；两阶段/数据/训练费和hourlong稀帧密caption长输出限制保。独立读入Ch33参与者ID reward后短段，R40实际POST；未复现。 [相称必要与原件](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [Communication-Aware Placement and Pruning for Efficient Mixture-of-Experts Inference](https://arxiv.org/html/2607.05116v1)

exact-v1 III–VIII-G核device级routermass/cost保留、先剪trace→placement→swap谱→targetprofile。Mass门槛非准确率，group删改实际函数；samep非samequality，任务指标反退、宽链路少node反而更慢。手选node batch/90% SLO与8ktokens准备费不授全1.86×。Ch21仅补执行集合语义/布局身份和质量分账，完整placement不移入模型owner；R40实际POST。 [相称必要与原件](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [Agent Data Injection Attacks are Realistic Threats to AI Agents](https://arxiv.org/html/2607.05120v1)

exact-v1 III/V/VI-B只安全影响域核benign tool/service、外部正文与已知格式威胁。D_U伪装D_T可保持原plan/任务，canonical parser/DOM map无改也可用错字段/对象；nonce阻字段定点冒充不阻list聚合假成员。CaMeL Normal是具名传播bug，Strict0ASR伴utility36.5%，不泛化所有dataflow/充分防御。96任务/108ADI/935II及版本范围保，未运行攻击；Ch72 MockToolResult后窄段R40实际POST。 [相称必要与原件](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [Green for Go, Red for No: Visual Grounding via Semantic Segmentation for VLA Navigation Policies](https://arxiv.org/html/2607.05122v1)

exact-v1 III–VI核overlay可降低绝对waypoint最近轨迹距离，也缩path约30%；按长度归一优势基本消失/部分base更好，不认证空间reasoning改善。单室内episode/三run非三训练seed，主均值删stairs/stop，stop持续前进未解决；openloop非到达/安全。只短负结果写Ch26离线几何监督后，R40实际POST，不写分割recipe/通用ratio指标，全部感知/闭环费保。 [相称必要与原件](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [Latent Programming Horizons in Coding Agents](https://arxiv.org/html/2607.05188v1)

exact-v1 §3/4/6核每edit checkout/tests标签、nonedit间标签持续，k是interactionsteps非k次edit；末50steps截去保持token集，长轨迹筛选改变支持。TaskID split/随机label/crossbenchmark支持诊断，不排持续label/时间自相关，不由弱futureAUC授提前规划或因果使用。Ch5 233早终态可读-v算法执行与49/79测量分责承载采用命题，root具体NC，不称已有完整代码horizon协议；未复现。 [相称必要与原件](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。


### [When Claws Remember but Do Not Tell: Stealthy Memory Injection in Persistent Personal Agents](https://arxiv.org/html/2607.05189v1)

exact-v1 II–V及定点S7只核记忆安全域：单email/无runtime反馈不等无离线训练费，持久写入、可见披露、真实触发分验；E2E为同case联合indicator均值，不乘边际率。52/56 split与queryintensive20子集不混分母，S7草案缺字不补作者话、未测weeks/多user/text以外。Ch72旧writer授权/sleeper渠道与silence/verificationstate实际承载采用命题，具体NC；不称书中已有完整新三指标协议。 未运行artifact或复现；[相称必要/原件与实际SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [EvoAgentBench: Benchmarking Agent Self-Evolution via Ability Transfer](https://arxiv.org/html/2607.05202v1)

exact-v1 §3–5在强制test有train侧Ability支持的split上，Anchor用curator-side test routing label，属诊断不是可部署自动方法或严格上界；差额不能唯一归因routing，headroom/单extractor/四text域和额外turn成本保留。Ch66固定prompt三证据对象后已整合支持与routing诊断分责，R43实际POST。 未运行artifact或复现；[相称必要/原件与实际SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [MoP-JEPA: Hard-Assigned Predictor Mixtures for Stochastic JEPA World Models](https://arxiv.org/html/2607.05238v1)

exact-v1 Setup/Method/Verification/Experiments/Discussion核target hardwinner保多head、context router与条件均值区别。三分离mode均值可等中mode，不采远离每mode口号；fixedassignment usage不私补梯度。Codebook/shuffle、planAll、blind图中realroute存在与最终chosenroute执行分账，rare-mode/seed分岔/online repair与全搜索费保留。Ch25点运动混合分布后实际整合，R43 POST。 未运行artifact或复现；[相称必要/原件与实际SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [Claim-Level Rubric Rewards for Video Caption Reinforcement Learning](https://arxiv.org/html/2607.05150v1)

exact-v1 §3/4/6/7及A：partial-reference下matched信用与supported残余信用不同，后者precision降权、recall按剩余reference数封顶并同加分子分母；不是参考完整真值、逐claim校准概率或独立梯度。相同大模型拆分/核验/匹配可共同错，单run与recall反退、claim-ratio guard/帧预算和全费保留。Ch33 LAT后实际整合，R43 POST。 未运行artifact或复现；[相称必要/原件与实际SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [AgentGym2: Benchmarking Large Language Model Agents in De-Idealized Real-World Environments](https://arxiv.org/html/2607.05174v1)

exact-v1 §3–6将隐藏信息、工具发现、噪声query各与idealized条件对照；发现不等后继执行。437task/27domain、三次attempt不等训练seed，100instance scaling/四模型短答案humanagreement样本不外推全环境。Ch66 gold-v实际所见slot及固定predicates/披露/预算合同具体承载采用域，root NC，不称已有完整新benchmark协议。 未运行artifact或复现；[相称必要/原件与实际SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [Is the Geometry Doing the Work? An Operating-Point Audit of Hierarchy in Hyperbolic Vision-Language Models](https://arxiv.org/html/2607.05268v1)

exact-v1 §3–5及S8收束：u=√cρ与H同量重述，released历史checkpoint与同snapshot受控重训分开；只该可达低曲率范围的检索近似不授普遍双曲无用。保norm边际shuffle与native方向bit/graded traversal、cone饱和/活跃违反分验；cosine原本norm不变不是失败证据。不采未核S7梯度修复、全附录或否定后续修复。Ch23 PHyCLIP后实际整合，R43 POST。 未运行artifact或复现；[相称必要/原件与实际SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [Adaptive Inference Batching using Policy Gradients](https://arxiv.org/html/2607.05272v1)

exact-v1 §3–6为FIFO/max100队列、L(b)线性service/零network的离散模拟，ResNet50/GPT2非LLM iterationbatching。动作包含batch与GPUrouting，singleGPU近Static8、多异构分流改变模拟HoL；weighted reward增幅不是吞吐倍数，20eval seeds非多trainruns，均值非tailSLO。Ch56 41–45模拟反馈、612–618异构shape路由及1013–1019资源class/HoL承载采用命题，具体NC，不称已有本policygradient实验。 未运行artifact；[必要/原件/具体owner及实际SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [Erasing Without Collateral Damage: Precise Concept Removal in Diffusion Models](https://arxiv.org/html/2607.05274v1)

exact-v1 §3–5：冻结SD1.4，Sigma=retainedanchors二阶矩+gammaI，d=Sigma逆乘t；rawt gate与normalizedd方向不同。有限gamma非严格保整个span/非线性生成不变，保护过强或anchor贴目标会削弱erase；multi-target/保留对象仍反退。CS/FID有限proxy、转录baseline与15templates/seed0小scope不授全预算/安全保证。Ch24原instance修订后实际整合，R46 POST。 未运行artifact；[必要/原件/具体owner及实际SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [Untrusted Content Masking for Web Agents with Security Guarantees](https://arxiv.org/html/2607.05277v1)

exact-v1 §3–8/A5必要安全域：honestowner/完整正确DOM标签/无XSS假设下，预render mask+逐元素fresh typed Q保reactive，welltyped falsevalues与selectionhijack仍可导错误effect。主效用无attack、增强WASP另模型另小集合；单误标签重开暴露，自动群组F1非严格保证。string恢复需真实用户核准，全Agent/Q/label维护及审批费用保。Ch72固定图两段后实际整合，R46 POST。 未运行artifact；[必要/原件/具体owner及实际SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [MetaSkill-Evolve: Recursive Self-Improvement of LLM Agents via Two-Timescale Meta-Skill Evolution](https://arxiv.org/html/2607.05297v1)

exact-v1 §3–5：branch复原task/meta快照，fast改task、slow按后代gain/tags/outcome改五组件meta；跨branch只检索、慢环子代可累积，failed/neutral保provenance非未来parent资格。SingleLevel多项改变不归单slow因果，H固定3次meta但快环=3H，非全compute配平；重复validation与最终heldout、三task/singlebackbone及全费保留。Ch81 outerimprovementrule后实际整合，R46 POST。 未运行artifact；[必要/原件/具体owner及实际SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [How Much is Left? LLMs Linearly Encode Their Remaining Output Length](https://arxiv.org/html/2607.05316v1)

exact-v1 §3–6只自然EOS完成序列、cutoff排除。每token remainingprobe/constantmedian/prompt-end estimate后countdown分开，MAE tokenweighted与prompt AE不同；natural→synthetic不普遍对称。挑worstMAE重启样本只支持方向upjump，绝对值可很差，未做causalpatch/aggregate控制不授提前规划或部署router。Ch5 49/79/233读出-v因果/算法执行具体NC。 未运行artifact；[必要/原件/具体owner及实际SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [PiSAs: Benchmarking Contextual Integrity in Multi-User Agentic Systems](https://arxiv.org/html/2607.05318v1)

exact-v1 §3–7：合作/staticnorm合成85scenarios、single-task且无外部tools，taskappropriate与authorizedusers独立；memory可把A2A泄漏搬到sharedread面。Violation取3trial最坏再均，utility/completeness均，Single共享visibility100%约定非逐条外传；judge/partialleak代理不认证完整dataflow。原“现实风险下界”无单调桥不采用。Ch72 2324/2441–61/4289–98目的、recipient与shared ACL/derivedsurface承载窄命题，具体NC。 未运行artifact；[必要/原件/具体owner及实际SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [Steering Optimisation Trajectories in Diffusion Representation Learning](https://arxiv.org/html/2607.05319v1)

截带期只受限support目标，不由importance修正授全目标无偏；普通U-Net相同课程不总更好，seed/表示与重建分别验。 该窄分支实际Books写入/POST见[完整必要及SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)，未复现，不将局部结果扩成通用保证。

### [TREK: Distill to Explore, Reinforce to Refine](https://arxiv.org/html/2607.05339v1)

softmax低概率非数学零支持、trim NLL非learnability；同studentupdates非teacher/verifier全费，局部反退/更长GRPO可追上保留，不采用ScienceWorld领域路线。 该窄分支实际Books写入/POST见[完整必要及SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)，未复现，不将局部结果扩成通用保证。

### [Multiplayer Interactive World Models with Representation Autoencoders](https://arxiv.org/html/2607.05352v1)

HTML404后exact-v1 PDF必要p7–14/17–22/25–26/30–32，逐view独立编解码共享codec；ARR不严格消probe误差、重建非生成，真实无命令boost/jump与时钟/静球/记忆反侧保。 该窄分支实际Books写入/POST见[完整必要及SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)，未复现，不将局部结果扩成通用保证。

### [Selective Disclosure Watermarking for Large Language Models](https://arxiv.org/html/2607.05353v1)

§3–6/A/B只采用分层接口。Th4.2的score exchangeability未给message/view posterior独立，任意decoder保证隔离，不授metadata保密；不宣实际key模型已完整攻破。理想逐stage边际不等固定key全序列无损，CPUbaseline-vGPUbatch/编辑与全费保。 该窄分支实际Books写入/POST见[完整必要及SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)，未复现，不将局部结果扩成通用保证。

### [SPEARBench: A Benchmark for Naturalness Evaluation in Streaming Speech-to-Speech Language Models](https://arxiv.org/html/2607.05365v1)

III–V负latency剥出平均另报overlap；VAD音轨gap非网络E2E，automatic naturalness不是人类体验。English dyadic/question筛选/serving/voice混杂保，Ch66 498时序谓词与519语音内容/实际输出/自然度承载采用域，具体NC，不称已有完整SPEAR协议。 其余五项实际Books写入/POST见[完整必要及SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)，未复现，不将局部结果扩成通用保证。

### [Cortex: A Bidirectionally Aligned Embodied Agent Framework for Long-horizon Manipulation](https://arxiv.org/html/2607.05377v1)

§3–6/A2目标nearuniform与实际76/24不同；单fold/样本数与harness/hold/reset共同变化不归唯一采样因果，文本memory/高频state边界保，只generic控制学习，不采用科学应用。 该窄分支实际Books写入/POST见[完整必要及SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)，未复现，不将局部结果扩成通用保证。

### [What Does a Discrete Diffusion Model Learn?](https://arxiv.org/html/2607.05381v1)

首次v1归属/评分保留；当前Comments具名revised/extended后，只核[当前v2](https://arxiv.org/html/2607.05381v2#S4)§3声明/4坐标与有限步/5关键对照/7限制，不采用全projection/entropy证明。Product forward不使相关数据的无条件reverse按token独立；denoiser/cavity按forward kernel加入或除去own-token Bayes证据，score以noisy-marginal比值接rate，masked位置仅denoiser/cavity在证据恒定时重合。零support、逆映射image/rank/非负性与网络仍可见own-token保留；oracle率等价不授有限训练或factorized finite-step采样等价。Current OWT单seed/logic三seed、misread与score逆clip、Sudoku sampler反转及teacherforced-vrollout限制，不沿旧toy配置冒当前全配置。Ch24 parameterization身份段后实际补入该窄分支，R52实际POST；未核48页全附件或运行artifact。[当前原件](../_sources/daily-20260708/SUPPLEMENT_20261113_05381_CURRENT_V2_CORE_RAW.json)与[必要/owner及SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [Search Beyond What Can Be Taught: Evolving the Knowledge Boundary in Agentic Visual Generation](https://arxiv.org/html/2607.05382v1)

Exact-v1 §2.3/2.5/3/4.1及F：先更新generator，再固定它重校reasoner的gate/filter/integrate，rawimage仍输入；不写像素噪声已全部去除。Search增益小也可两路都差，不认证内化/自知；CDF右移非knowledge-set包含，Table6 NoSearch微降保留。Velocity作概率比未定义，精确DPO式不采用；单轮/两架构、同Gemini判分及强oracle非数学上界，search/下载/生成/judge和双侧训练全费。Ch24 RAVA后实际补入消费者更新后的协同校准分支，R52实际POST；未复现。[限制原件](../_sources/daily-20260708/SUPPLEMENT_20261113_05382_LIMITS_RAW.json)与[完整必要/实际SAVE](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [Deform360: A Massive Multi-view Visuotactile Dataset for Deformable World Models](https://arxiv.org/html/2607.05390v1)

Exact-v1 §3–7复用既有CORE并实际读采用域：3D geometry-reconstruction与track identity分验，normalpressure不观测tangentialslip，no-slip是局部softregularizer且采集主动避滑；per-episode、heldout episode、heldout object三人口分开。更好render不保证action遵从，MPC只是初步PhysTwin演示、非Cosmos部署或安全证明。Ch25 spring粗校准/共享先验与GDGen已有可观测fit-v真实参数、时序-v新对象heldout及渲染/轨迹/真实执行分责，足以承载本次窄命题，R50具体NC；不称已有完整新no-slip标注recipe，不为新数据规模造gap。[实际必要/具体owner记录](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

### [LLM-as-a-Verifier: A General-Purpose Verification Framework](https://arxiv.org/html/2607.05391v1)

Exact-v1 §2–8 generic采用域及A限制：scoretoken分布期望不是correctness概率，SNR均值/方差不一般决定gap为正概率；重复不消共享bias，ring一轮A/B不保证消所有对手相关偏差。Toplogprob截断/归一与模型、prompt和预算须绑定；实际pair数为O(Nk+k²)，不照录Nk²。VOC与stepindex相关不认证进展/安全，直接加rho非potential difference，不授policy invariance；医学扩展不采用。Ch66 TrustJudge完整期望读出/交换顺序及selector/calibration/release已承载本次读出-v真值与重复/维度分责，R50具体NC；PPT新算法和VOCRL不进入Books，不声称它们已完整覆盖。[直接限制](../_sources/daily-20260708/SUPPLEMENT_20261113_05391_LIMITS_RAW.json)与[实际必要/owner](../_sources/daily-20260708/SUPPLEMENT_20261113.md)。

## 5. 缺口与下一步

中心争议保留：04612缺离散输出到可微参数的梯度接口及输入/过滤/identity有效性分母，05114缺与local-input架构一致的受控实验及修正后的理论条件界，04681缺结构中介到语义必要性及均值risk变换的条件桥，04728接受条件到混合IS无偏/原误差桥被两token反例否定，04854缺RCA total reward/独立KL两入口的advantage、sample与stopgrad唯一接线，04958缺causal重采样到输出availability单调的条件桥；采用域/反证与精确重开均在各自§4，不用于正面证据或Books，不以未采用强claim转成已验保证。六者必要受影响域已核，非普通未读或访问缺口。

04969 `Train Smarter, Not Longer` 首公开/事件身份隔离：current官方Comments称已发表于DATA-FM@ICLR2026，同题OpenReview `jTnWdO7Ld4`正文线索早于arxiv事件，但forum/PDF当前要求browser verification、精确notes接口403，无法核primary公开日或Jul07独立重要事件关系。不以搜索月份或注册字段压过早稿信号；不列确定新窗候选、不评分/Books、不搬旧日报。定点重开仅需该forum公开日期/版本与本窗独立实质事件原件；不追全版本或绕验证。全部52条缺层current官方页及原始Comments已存[本日原件](../_sources/daily-20260708/SUPPLEMENT_20261113_CURRENT_NOTICE52_RAW.json)，其余已验notice层复用。

普通可执行来源、筛选、候选必要及Books工作为0：新增85全部处置＝54真实I/25具体NC/6中心或recipe隔离，54实际POST通过、窄位全部释放。05381 revised/extended已定点核当前采用域，不扩全版本/48页附件；05353另仅Th4.2任意verifier保密保证隔离，不影响已核分层接口采用，不另增H家族。重开该子保证需给出message/view posterior独立或适用限定及与真实key模型相符的证明，不以score exchangeability代替。R53 DAY已通过；本次完成态SAVE后仅接实际FINAL读回，不自动处理别日、不重有效Source/POST。

EdgeBench `2607.05155` 具名外部保留：Jul07 Blog明言recently released，当前标Jul02的项目与Blog同有134任务/51公开/402曲线及学习速度核心；当前项目不能证明Jul02历史逐字正文。一次官方artifact核查仅见Oct30 task-blobs release、两个无公开日期tag、HF createdJun24/modifiedJul27，未证Jul07独立新release/实质修订。故不把它列确定当窗候选、不评分、不称已审重复，不用于正面证据或Books。定点重开条件为该精确family的可复查早稿公开日/版本或明确Jul07新增事件原件，不无限追附件/全部commits。

本窗终态保留项：外部限制为来源表明确隔离的Google Pubs日级目录、Meta Research历史壳、Hunyuan既有CUA Stop与MiniMax Agent旧历史段。缺少可复查的Jul07身份/日期列表，不能用于正面候选、Books或无遗漏断言；可接受替代为同日官方原始公告/历史快照或具名精确论文公告与有效联合日期依据。Kimi真正博客和MiMo实际文章已恢复，不再留可解除泛缺口。定点重开条件为取得上述可复查同日原件，仅重开对应source/身份；不绕Hunyuan限制、不重跑既有有效Source/POST。

## 6. 复核

复核者：主任务独立复核（非本报告作者）

结论：通过

本轮增量由唯一非作者root的[R1–R53实际复核](../_sources/daily-20260708/REVIEW_20261113.md)通过：逐批准入/具名前N、确定候选日期与定点同键去重、85逐项终态及54真实Books增量POST/25具体NC/6中心或recipe隔离均按已记录有效层验收。共同理由纠正、重要notice、具名理论/实现桥只审受影响域；其他排除项按实际校准/分层抽检范围，不将宽NAV或旧489身份冒本轮全题摘。R53 DAY另实际核来源查询/主题/停止位置、六部分一致、全部旧内容保护、276本地引用、V3及限定diff；外部历史/平台和事件身份保留不授正面覆盖，六争议及05353子保证不授未证保证。普通来源/证据/Books及窄位为0，本次完成态真实保存/自读后由root只核最终文件，不重Source或Books。V3通过不代语义验收。

旧轮有效复核保留：独立复核逐项检查 17 个候选的窗口、exact-v1、评分、证据边界和 Books 路由，并核对 execution、memory、evaluation/security、World Model/VLA、Training Data、KV 与生成范式正文。三个排除项按局部应用、重复机制和缺少长期边界变化复查，未发现漏掉的系统性增量。该旧轮通过不代本轮补窗验收。
