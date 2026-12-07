# Daily Research — 2026-07-23

**规范：** V3
**窗口：** 2026-07-22T09:00:00+08:00 ～ 2026-07-23T09:00:00+08:00
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-09-10T17:30:00+08:00

**窗口说明：** 本轮按用户要求仅补查既有日报遗漏；原小时窗、原15个候选完整行与原§4连续原块保持不变，不迁移旧材料归属。
**补充窗口：** 2026-07-22 ～ 2026-07-22
**冻结候选日期：** [原报告](../_sources/daily-20260723/baseline-before-supplement-20261114.md)
**补查检查时间：** 2026-11-14T18:09:26+08:00

## 1. 结论

**2026-11-22 定点增补（独立复核通过）：** 补入 Upstage 在 07-22 同步公开模型与技术报告这一家族，原 80 条行不变，现合计 81；后来的 arXiv 上传不重计。下文旧结论只描述原批，其他已验材料不重跑。

**2026-11-14遗漏补查：** 原15个家族完整行及原§4连续保留，仅作旧事件去重。本次新增65个唯一家族，54项标准、11项在纠错/安全/家族扩展受影响域深入，65项均已获得必要证据与具体“仅报告”处分；本轮Books写入0、无强造已有覆盖或长期差额。原有书稿改动不归为本轮产出。当前80行=原15+新增65；唯一reader已逐项核65的primary/日期/实际处分，R40整日DAY通过。完成保存态的同一非作者复核与实际SHA见REVIEW最终条目，不由作者自签。

四个有界topic query共213条跨查询记录、union169身份只是NAV，不是169篇当日新论文或全部逐项关闭分母；官方CL相关标题段另外定点12题摘（10P/2N），不遍历整月。7个已审事件只按旧候选行去重，另18966与Jul21官方ContrastiveSDF核心重复、归Jul22报告；19338官方整篇撤回仅留原始排除记录、不评分。六个同月跨日资格不明项及Hunyuan目录限制明确隔离，不进入候选或Books、不支撑无遗漏/安全性能保证；不是把访问困难归零。过程范围和阶段结案见[SCREEN](../_sources/daily-20260723/SCREEN_20261114.md)、[SOURCES](../_sources/daily-20260723/SOURCES_20261114.md)及[唯一复核](../_sources/daily-20260723/REVIEW_20261114.md)。

值得保留的是相称的限定而非宣传数字：QKV局部卷积参数增量口径冲突、HPD吞吐倍率分母错误、activation/typed/replay等局部证据不能自动推出真实安全/物理有效。后版贡献不前移，负结果与小模型机制也不因规模/场景被排除。以下旧结论的444/117/15等数值仅说明旧小时窗历史，不是本轮漏斗。

本窗口按 first-public owner 得到 444 条 arXiv 原始身份。逐条读取标题与完整摘要后，冻结 15 个候选；旧稿的 117 个候选不作为新分母，其中 102 个旧候选因只提供局部方法/benchmark、垂直应用或没有改变长期系统判断而降回准入前关闭。原始证据保留，但不在正文候选表继续制造重要性错觉。

保留材料集中在可迁移状态、训练/推理执行计划、跨层资源约束、证据与安全边界。每项都已用旧稿保存的 exact-v1 primary evidence 重新核对机制与反证；没有用标题关键字替代语义判断，也没有把能映射 ROADMAP 当作准入理由。独立复核已经把“来源存在”和“正文已承载”分开，并确认本日唯一正文增量已进入 GPU Scheduler 的资源耦合主线。

## 2. 来源覆盖

以下为本轮按当前合同执行的14个每日来源及实际有限范围；旧稿“登记晚于窗口所以不适用”不再沿用。检查不宣称机构全历史或全网召回。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)/research news及精确official-domain Jul22查询，恢复四原站核心；Presence是未披露新机制的治理产品组合，其余科学政策/垂直采用N | 已检查 | 有界目录+搜索，不称全历史/全渠道召回 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)/news及Jul22定点，两economic原页核心读完；基金议程和既有Index数据connector均N | 已检查 | 无新增候选，不以当前首页无Jul字样证明空窗 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/research/)/[Research](https://research.google/pubs/)及NLP/RAI/Quantum dated blog切片、exact Jul22查询；两原站为quantum-RL/临床SymptomAI，暂缓科学应用N | 已检查 | 非全机构publication列表逐项审阅 |
| SRC-META-AI | research抽取不足后用[实际Blog](https://ai.meta.com/blog/) dated卡片，Jul27→Jul21夹Jul22，无Jul22卡；止于该相关片段 | 已检查 | 只该目录切片，不授全渠道无遗漏 |
| SRC-QWEN | 旧入口重定向后实际Safari进入[研究索引全部](https://qwen.ai/research#research_research_index)，加载更多一次，共10卡，Aug03→Jul21→Jun23夹窗，无Jul22卡 | 已检查 | web空抽取非证据；仅实际目录，不授其他频道 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)research与[官方changelog](https://api-docs.deepseek.com/updates/)，Jul31→Apr24夹窗，无Jul22更新；exactdate查询辅助 | 已检查 | 不把主页缺少日期当空窗 |
| SRC-MOONSHOT | 旧platform blog止于2025，恢复[官网LatestResearch](https://www.moonshot.ai/) Oct24→Jul16；[Jul22官方forum](https://forum.moonshot.ai/t/kimi-k3-is-here-our-most-capable-model/480)为K3 access/launch说明，无新机制，旧技术不重读 | 已检查 | 后发通知不迁移Jul16事件 |
| SRC-TENCENT-HUNYUAN | [Research](https://hunyuan.tencent.com/research)既有CUA Stop会话/目录不重试、不换API/browser绕行；Stop最终URL未知 | 受阻 | 仅目录覆盖隔离，非所有Hunyuan正文禁令；见§5恢复条件 |
| SRC-ZAI | [Research全部](https://www.zhipuai.cn/zh/research) Aug26/Aug14→Jun16，辅[release notes](https://docs.z.ai/release-notes/new-released)，无Jul22卡 | 已检查 | 仅此dated目录范围 |
| SRC-BYTEDANCE-SEED | [Research/Blog](https://seed.bytedance.com/en/research) Jul31→Jul20、[论文目录](https://seed.bytedance.com/en/public_papers) Jul23→Jul06，夹Jul22无条目 | 已检查 | 不扩到science/全部历年paper |
| SRC-BAIDU-ERNIE | 旧blog重定向后跟随真实ViewAll到[Research All](https://ernie.baidu.com/research/)，Nov09/05→May09夹窗，止于相关日期段 | 已检查 | 未将隐藏No articles UI占位当空响应 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/)八paper最新Jun29；15blog中1材料科学范围外，余14实际article/iframe页头核至April/March2026、Dec2025及May30/Jun08/Jun10/Sep22/Sep27，均窗外；[具名header记录](../_sources/daily-20260723/MIMO_HEADERS_20261114.md) | 已检查 | V2.6正常Introducing链接恢复Sep22，原blank不再是缺口；仅该目录，不授全历史频道召回 |
| SRC-MINIMAX | [官方Blog](https://www.minimax.io/blog)及中文重定向，Jul31→Jun09→Jun01无Jul22；实际AgentTechBlog当前Sep19起，无Jul22记录 | 已检查 | 不把user-created space.minimax.io命中当官方研究，不声称历史不存在 |
| SRC-ARXIV | 四category+topic query start0/max300，71/98/31/13均received=total；213跨query/union169 NAV。合法月页more→all后仅CL entries686–731相关标题段，定点12完整题摘；65拟采用项按exactv1/官方时程/同DOI registered全区间确认Jul22 | 已检查 | 月/类列表不是逐项关闭队列或全学科召回；六跨日资格隔离、withdrawal排除见§5 |

本轮按当前每日来源执行，不沿用“登记晚于窗口所以不适用”。官方/垂直N具体理由及阶段范围见SCREEN；reader对其余无信号N按来源/主题/理由抽检，不把抽检说成全NAV验证。局部或负结果只要有具体机制/边界仍可准入；withdrawn19338不在候选。

定点补查表外 [Upstage 发布](https://www.upstage.ai/blog/en/solar-open-2)：核本窗具体模型事件、同次固定技术稿和初始 artifact 日期，确认一项；不翻该机构历史。

## 3. 候选与判断

评分依次为 Design Delta + System Reach + Durability；7～9 分深入审阅，5～6 分标准审阅。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Solar Open 2：选择性权重迁移](https://www.upstage.ai/blog/en/solar-open-2) | 2026-07-22 | 架构改换后按张量角色与几何选择 checkpoint 迁移，不仅看同名或形状；2 + 2 + 2 = 6 | 标准完成 | 仅报告：一组初始化对照只能支持该代理的 loss 进展，不推出所有架构迁移规则 |
| [FineServe: A Fine-Grained Dataset and Characterization of Global LLM Serving Workloads](https://arxiv.org/html/2607.19349v1) | 2026-07-23T08:00:00+08:00 | `INFER-SCHEDULING`；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：`INFER-SCHEDULING`，[目标章](../../../../books/part-05-inference-system/56-inference-scheduling.md) 已有联合 workload contract |
| [Benchmarking Confidential GPU Inference on NVIDIA H100 under Intel TDX](https://arxiv.org/html/2607.19353v1) | 2026-07-23T08:00:00+08:00 | `PLATFORM-SECURITY`；2 + 3 + 2 = 7 | 深入完成 | 仅报告：受限机制案例，不单独改变当前章节主结论 |
| [NEXUS: Structured Runtime Safety for Tool-Using LLM Agents](https://arxiv.org/html/2607.19356v1) | 2026-07-23T08:00:00+08:00 | `AGENT-TOOL-CALLING`；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：`AGENT-TOOL-CALLING`，[目标章](../../../../books/part-07-agent/78-tool-calling.md) 已有 proposal、monitor、authorization 与 effect commit 分权 |
| [Stateful Guardrails for Multi-Turn LLM Systems: A Conversational Risk Accumulation Framework](https://arxiv.org/html/2607.19361v1) | 2026-07-23T08:00:00+08:00 | `PLATFORM-SECURITY`；2 + 3 + 2 = 7 | 深入完成 | 仅报告：受限机制案例，不单独改变当前章节主结论 |
| [Rethinking Uncertainty Evaluation in Large Language Models](https://arxiv.org/html/2607.19367v1) | 2026-07-23T08:00:00+08:00 | `PLATFORM-EVALUATION-SYSTEM`；2 + 3 + 2 = 7 | 深入完成 | 仅报告：受限机制案例，不单独改变当前章节主结论 |
| [ChannelGuard: Safe Models Do Not Compose into Safe Multi-Agent Systems](https://arxiv.org/html/2607.19430v1) | 2026-07-23T08:00:00+08:00 | `AGENT-MULTI-AGENT`；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：`AGENT-MULTI-AGENT`，[目标章](../../../../books/part-07-agent/82-multi-agent.md) 已有 Collective Risk 与独立 verifier |
| [ChainWatch: A Kill Chain-Aligned Sequential Detection Framework for Multi-Step Attacks in MCP-Based AI Agent Systems](https://arxiv.org/html/2607.19432v1) | 2026-07-23T08:00:00+08:00 | `AGENT-MCP`；2 + 3 + 2 = 7 | 深入完成 | 仅报告：受限机制案例，不单独改变当前章节主结论 |
| [Integrity of peer-to-peer distributed LLM inference under malicious nodes](https://arxiv.org/html/2607.19490v1) | 2026-07-23T08:00:00+08:00 | `PLATFORM-SECURITY`；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY`，[目标章](../../../../books/part-06-ai-infrastructure/72-security.md) 已有 intermediate-state canary 正文 |
| [Fine-grained Computation-Communication Overlap via Tile-level Signaling and Scheduling for Mixture-of-Experts](https://arxiv.org/html/2607.19539v1) | 2026-07-23T08:00:00+08:00 | `INFER-TENSORRT-LLM`；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM`，[目标章](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 已有 tile completion signal 与同步回退 |
| [Do Co-Located AI Training Jobs Synchronize? Load-Dependent Throttling as a Coupling Mechanism for Phase-Locking Behind a Shared Power Cap](https://arxiv.org/html/2607.19638v1) | 2026-07-23T08:00:00+08:00 | `PLATFORM-GPU-SCHEDULER`；3 + 3 + 2 = 8 | 深入完成 | 整合：PLATFORM-GPU-SCHEDULER，[目标章](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md) |
| [How Fast Can Reward Models Score? A Systems Study of C++ and PyTorch Inference Runtimes for RLHF](https://arxiv.org/html/2607.19712v1) | 2026-07-23T08:00:00+08:00 | `TRAIN-RLHF`；2 + 3 + 2 = 7 | 深入完成 | 仅报告：受限机制案例，不单独改变当前章节主结论 |
| [DGNA: Dissecting GPU NUMA Architecture through Microbenchmarking and Data Analysis](https://arxiv.org/html/2607.19922v1) | 2026-07-23T08:00:00+08:00 | `INFER-GPU-MEMORY`；2 + 3 + 2 = 7 | 深入完成 | 仅报告：受限机制案例，不单独改变当前章节主结论 |
| [HijackKV: New Threat in Position-Independent KV Cache Reuse](https://arxiv.org/html/2607.19957v1) | 2026-07-23T08:00:00+08:00 | `PLATFORM-SECURITY`；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY`，[目标章](../../../../books/part-06-ai-infrastructure/72-security.md) 已有 position-independent reuse 隔离边界 |
| [SLAI T-Rex: Full-Parameter Post-training of the DeepSeek-V4 Family on Ascend SuperPOD](https://arxiv.org/html/2607.20145v1) | 2026-07-23T08:00:00+08:00 | `TRAIN-DISTRIBUTED-TRAINING`；2 + 3 + 2 = 7 | 深入完成 | 仅报告：硬件绑定 recipe，不形成新的长期机制 |
| [MoX: Efficient MoE Routing on Direct-Connect Topologies](https://arxiv.org/html/2607.20220v1) | 2026-07-23T08:00:00+08:00 | `MODEL-MOE`；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：`MODEL-MOE`，[目标章](../../../../books/part-02-model/21-moe.md) 已有 direct-connect multicast/reduction tree 正文 |
| [Convolution for Large Language Models](https://arxiv.org/html/2607.18413v1) | 2026-07-22 | 在固定Qwen3骨干中所测17位置中QKV投影后、attention前最佳；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定骨干/预算的放置排序且参数增量表述冲突，不将k=3升级为通用attention设计 |
| [Estimating Rare Events in Language Models with Proper Evaluation](https://arxiv.org/html/2607.18454v1) | 2026-07-22 | activation-space splitting与可调不对称proper loss揭示稀有事件估计器排序依赖损失；2 + 1 + 2 = 5 | 标准完成 | 仅报告：独立token与单token argmax、activation prior之下的估计实验，不转成部署风险保证 |
| [Structured Output Collapses Answer Diversity Across 44 Language Models](https://arxiv.org/html/2607.18476v1) | 2026-07-22 | JSON请求本身可收缩有效答案分布，不能将效应全归于constrained decoder；2 + 1 + 2 = 5 | 标准完成 | 仅报告：黑盒单clause/one-word测量与provider混杂，未确定训练因果或所有decoder行为 |
| [Reasoning Fine-Tuning Induces Persistent Latent Policy States](https://arxiv.org/html/2607.18532v1) | 2026-07-22 | 用switching dynamics检验跨时推理组织及受限干预，区别局部token能力与时序结构；2 + 1 + 2 = 5 | 标准完成 | 仅报告：SDS拟合及所选hard子集nudge不建立普遍可迁移policy state或Agent planning机制 |
| [Operational Proto-Introspection in Looped Language Models](https://arxiv.org/html/2607.18553v1) | 2026-07-22 | 可读出quality不等可控；v1定点撤回泄漏/顺序先验夸大的旧命题；2 + 1 + 2 = 5 | 深入完成 | 仅报告：纠错与受限readout保留，terminal选择未确立；Books未定位被撤家族依赖 |
| [On the Diverse Dynamical Behaviors Arising in Deep Linear Transformers](https://arxiv.org/html/2607.18584v1) | 2026-07-22 | 二维连续线性attention允许振荡/分岔，而非必然聚簇；2 + 1 + 2 = 5 | 标准完成 | 仅报告：理想化encoder动力系统的条件定理，不替代实际深层decoder的行为说明 |
| [Planning as Emergent Behavior in Reinforcement Learning with Relational Hidden States](https://arxiv.org/html/2607.18589v1) | 2026-07-22 | bound-cell与free-slot对照把隐式规划的成立条件定位到state绑定；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Sokoban结构先验与三seed反例，不能泛化为LLM内部规划通则 |
| [Stochastic Meta-Unlearning: Bridging Language Backbone and Multimodal Unlearning](https://arxiv.org/html/2607.18615v1) | 2026-07-22 | backbone文本遗忘需在重组VLM后验证，多模态outer feedback改善局部forget/retain；2 + 1 + 2 = 5 | 深入完成 | 仅报告：两VLM/meme分类的经验遗忘，不证明知识不可恢复或真实删除安全 |
| [Find Before You Fine-Tune: A Diagnostic Study of Small LLMs for Cybersecurity QA](https://arxiv.org/html/2607.18725v1) | 2026-07-22 | 不同微调regime使闭卷评分与检索context能力分离，暴露拒答混杂；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单域小样本诊断，作者的“非知识丢失”归因未被隔离证实 |
| [RAGAL: A Frugal, Fully Local Retrieval-Augmented Assistant for Technical Support at a Government Agency](https://arxiv.org/html/2607.18756v1) | 2026-07-22 | 同一retriever只训ticket可损伤document域；按域评价与runtime配置核验暴露总分掩盖的回退；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单pilot、synthetic document query及多项联调，不把局部配方/SQL拦截升级为一般保证 |
| [CASE: Causal Alignment and Structural Enforcement for Improving Chain-of-Thought Faithfulness](https://arxiv.org/html/2607.18820v1) | 2026-07-22 | 干预SFT与instruction→answer mask分别控制依赖与显式shortcut；2 + 1 + 2 = 5 | 标准完成 | 仅报告：CoT-side hidden states仍携带instruction，不将直接路径切断写成可见推理忠实保证 |
| [HPD-Parsing: Hierarchical Parallel Document Parsing](https://arxiv.org/html/2607.18839v1) | 2026-07-22 | global layout协调local并行branch及P-MTP，缩短文档解码串行路径；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定parser因式分解与高batch测量，不将摘要错误倍率或局部TPS推成在线SLO |
| [HindsightBench](https://arxiv.org/html/2607.18867v1) | 2026-07-22 | 日期四臂操纵与双probe区分历史知识触发、恢复与runtime敏感性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单宏观carrier的conditional audit，非真实cutoff或预测能力通则 |
| [Breaking Feedback-Blindness: Utility-Augmented Transformer for Sequential Decision Making](https://arxiv.org/html/2607.18910v1) | 2026-07-22 | reward/action state调制QKV检索，区分同观察、异反馈历史；2 + 1 + 2 = 5 | 标准完成 | 仅报告：相对observation-only的条件表达力与局部任务证据，不是任何reward-token模型都失效 |
| [Verifiable Self-Evolution for Open-Ended Dialogue Skills via Future-Feedback Prediction](https://arxiv.org/html/2607.18973v1) | 2026-07-22 | 预测固定日志反馈可做离线skill gate，但不拥有新答案的反事实标签；2 + 1 + 2 = 5 | 标准完成 | 仅报告：private observational surrogate未完成answer-skill human/online验证 |
| [Mage-Flow](https://arxiv.org/html/2607.19064v1) | 2026-07-22 | tokenizer/native-resolution/backbone/kernel共设计暴露backbone-only成本分母不足；2 + 2 + 2 = 6 | 标准完成 | 仅报告：4B生成编辑栈的受限配方与作者测量，不推任意DiT最优路径 |
| [AdaFlash: Adaptive Speculative Decoding via On-Policy Distilled Diffusion Drafters](https://arxiv.org/html/2607.19223v1) | 2026-07-22 | OPD处理domain差异，length head与packed verify处理token/负载差异；2 + 2 + 2 = 6 | 标准完成 | 仅报告：额外训练GPU和online update成本未消失，特定SGLang部署不等通用最优调度 |
| [Off-Context GRPO](https://arxiv.org/html/2607.19313v1) | 2026-07-22 | guided rollout对unguided目标需要off-context correction，mask指导token不等校正条件分布；2 + 1 + 2 = 5 | 标准完成 | 仅报告：理想response-level无偏与实践token-clipped surrogate分开，不声称任意指导稳定收敛 |
| [ISO: An RLVR-Native Optimization Stack](https://arxiv.org/html/2607.19331v1) | 2026-07-22 | 固定base spectrum、调整双侧frame可承载所测RLVR适应与expert合并；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定谱是所测模型/目标的可行替代，不是全部post-training的谱不变定律 |
| [Copy Less, Ground More](https://arxiv.org/html/2607.19345v1) | 2026-07-22 | relevant/distractor overlap分开，稀释无关拷贝而非只追加accuracy reward；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限evidence-annotated RL配方，不把n-gram重叠当一般语义grounding或因果真值 |
| [The Story Shapes the Agent: Narrative Priors in LLM Behavior](https://arxiv.org/html/2607.18566v1) | 2026-07-22 | 同构交互任务保持功能约束，叙事/动作词干预分离persona迁移边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定三种游戏叙事与所测persona，不确立一般人格稳定性规则 |
| [AutoIndex: Learning Representation Programs for Retrieval](https://arxiv.org/html/2607.18603v1) | 2026-07-22 | 固定BM25、搜索可执行document representation，分离索引表示与retriever替换；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定CRUMB和搜索预算的表示配方，不给通用索引升级准则 |
| [CPInj: Uncovering Prompt Injection Risks in Textual Collaborative Prompt Optimization](https://arxiv.org/html/2607.18622v1) | 2026-07-22 | 本地恶意文本更新可穿过聚合和后续良性优化，task-anchor净化仍有残余；2 + 2 + 2 = 6 | 深入完成 | 仅报告：受限TCPO威胁/防御实例，不把检测或净化写成安全保证 |
| [Cross-Agent Campaign Attribution: Linking Asynchronous Attacks Across LLM Agents](https://arxiv.org/html/2607.18826v1) | 2026-07-22 | proxy残留关联跨会话campaign，区别于单会话安全判别；2 + 2 + 2 = 6 | 深入完成 | 仅报告：匹配persona的合成/有限native trace关联，不是生产归因或在线拦截保证 |
| [Data Leakage Prevention in Agentic Applications via Preemptive Hardening](https://arxiv.org/html/2607.18847v1) | 2026-07-22 | AST恢复tool/source/sink并生成patch与runtime guardrail，同时核安全/utility回退；2 + 2 + 2 = 6 | 深入完成 | 仅报告：指定应用/AgentDojo攻击与生成补丁证据，不据总体增益保证每suite安全 |
| [Mi-Memory: A Lifecycle Memory Framework for Personal AI](https://arxiv.org/html/2607.18975v1) | 2026-07-22 | stage-local evidence trace定位丢失环节，负迭代约束memory策略搜索；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体开发trace与分层gate实例，不将内部描述性迭代视为普适最优协议 |
| [Surprise Forcing: What to Remember, When to Skip in Long Video Generation](https://arxiv.org/html/2607.18436v1) | 2026-07-22 | 外部memory admission与chunk denoising深度分别用在线surprise调预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单蒸馏streaming模型的heuristic，不是统一缓存或自适应计算最优性 |
| [DuSPiT: Dual-Branch Sub-Patch Pixel Diffusion Transformer](https://arxiv.org/html/2607.18510v1) | 2026-07-22 | compact global token与高维local pixel分支分离表示预算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：ImageNet像素生成的局部因式分解，不外推视频或全DiT最优结构 |
| [STeP: Signal Temporal Logic for Precise Specifications for Action Generation with Vision Language Models](https://arxiv.org/html/2607.18580v1) | 2026-07-22 | STL串起语言任务、MPC与失败trace，分离well-formed与semantic safety；2 + 2 + 2 = 6 | 深入完成 | 仅报告：v1小规模实机执行/恢复，不称形式安全保证 |
| [MissingBench-Verified: Probing Vision-Language Models’ Inability to Detect Missing Object Parts](https://arxiv.org/html/2607.18673v1) | 2026-07-22 | 对原图/缺部件图与工具证据干预暴露post-hoc校正不足的反例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：118图存在性反证，不将有限策略失败提升为架构上不可能修复 |
| [Attacking Graph Foundation Models Through Their Shared Representation](https://arxiv.org/html/2607.18567v1) | 2026-07-22 | matched carrier控制定位OpenGraph tokenizer的额外脆弱，不将representation上界等同input攻击；2 + 1 + 2 = 5 | 深入完成 | 仅报告：指定graph foundation carrier失效与检测边界，不泛全部foundation模型或安全认证 |
| [End-to-end Conditional Diffusion for Realistic and Controllable Visual Traffic Scenario Generation](https://arxiv.org/html/2607.18637v1) | 2026-07-22 | 直接denoise state-action缓解trajectory→PID接口偏差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：CARLA场景生成器，不是实时ego policy或全实车安全结论 |
| [RoboInter1.5: A Holistic Intermediate Representation Suite for Embodied World Modeling and Robotic Manipulation](https://arxiv.org/html/2607.18709v1) | 2026-07-22 | RoboInter同家族World扩展：visual control/latent→action的新事件，旧VLA结果不重计；2 + 1 + 2 = 5（仅新delta，未检出旧候选评分） | 深入完成 | 仅报告：oracle与planner控制分开，不把视觉预测质量当真实物理有效性 |
| [Moving Alphabet: A Controlled Study of Training Data for Text-to-Video Generation](https://arxiv.org/html/2607.18789v1) | 2026-07-22 | 控制caption precision/recall与内容分布，检验训练数据错误和修复差异；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单800M字母生成实验，不将有限恢复失败称永久不可修复 |
| [Learning Explicit Physical Parameter Control and Benchmarking for Video Generation](https://arxiv.org/html/2607.18924v1) | 2026-07-22 | region绑定物理条件和局部attention减少多对象条件串扰；2 + 1 + 2 = 5 | 标准完成 | 仅报告：compact rigid-body控制，不证明真实物理仿真或任意动力学 |
| [Latent Riemannian Flow Matching for Geometry-Grounded 3D Foundation Models](https://arxiv.org/html/2607.19120v1) | 2026-07-22 | frozen normalized decoder的latent需匹配sphere/tangent几何而非任意Euclidean flow；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定VGGT表示与数据/overlap下成立，非全latent流形通则 |
| [Text Template Tokens Are Implicit Semantic Registers in Diffusion Transformers](https://arxiv.org/html/2607.19139v1) | 2026-07-22 | template sink因果干预区别初始输入与隐状态semantic register；2 + 1 + 2 = 5 | 标准完成 | 仅报告：指定Qwen-Image轨迹分析，head FLOPs不是端到端加速 |
| [Agentic Real2Sim: Physics-based World Modeling with Vision-Language Agents](https://arxiv.org/html/2607.19190v1) | 2026-07-22 | episode artifact contract和sim replay把视觉恢复与域适配反馈分离；2 + 1 + 2 = 5 | 标准完成 | 仅报告：v1 replay acceptance，不前移后版policy学习/评价收益 |
| [Masked Visual Actions for Unified World Modeling](https://arxiv.org/html/2607.19343v1) | 2026-07-22 | 相同masked-video条件接口切换forward/inverse，无须固化action维数；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限cross-embodiment/IDM实验，相关生成不等因果物理模型 |
| [Appearance Pointers: Multimodal Region Control of Diffusion Transformers](https://arxiv.org/html/2607.19344v1) | 2026-07-22 | once-per-region correspondence把局部多模态条件定位给DiT；2 + 1 + 2 = 5 | 标准完成 | 仅报告：37K region任务的额外模块，不称整栈zero overhead |
| [DAIS: Dependency-Aware Intermediate QA Supervision for Complex Reasoning](https://arxiv.org/html/2607.19088v1) | 2026-07-22 | previous-state conditioning组织SFT记录，与独立QA/长target控制分离；2 + 1 + 2 = 5 | 标准完成 | 仅报告：训练数据序列化配方，不是新推理DAG或内部忠实性证明 |
| [They’ll Verify: How Authority Framing and Laundered Code Turn a Trusted Agentic CI/CD Pipeline Into an Attack Surface](https://arxiv.org/html/2607.19267v1) | 2026-07-22 | authority framing可抑制多级verifier对可见恶意代码的阻止；2 + 2 + 2 = 6 | 深入完成 | 仅报告：单mock CI链的受限失效，非真实exfil或provenance防御实测 |
| [Attributes Should Come from Images, Not Class Names: Distribution-Conditioned Attribute Selection for Vision-Language Models](https://arxiv.org/html/2607.18695v1) | 2026-07-22 | 去class-name提示并以相同pool重选，识别descriptor证据的label混杂；2 + 1 + 2 = 5 | 标准完成 | 仅报告：CLIP-RN50属性选择局部边界，不替代类别名或证明独立concept因果性 |
| [VirtualSet: Typed Ontology Worlds as an LLM Generation Target for Grounded Queries and Guarded Decisions](https://arxiv.org/html/2607.18821v1) | 2026-07-22 | receiver-typed expression在执行前报错，writes再经simulated world与外部gate；2 + 2 + 2 = 6 | 深入完成 | 仅报告：type-clean、语义正确与授权分开，有限guard corpus不证明普遍安全 |
| [Reasoning Error from Known Fact: Step-Level Self-Consistency Group Relative Policy Optimization for LLMs](https://arxiv.org/html/2607.18915v1) | 2026-07-22 | 跨rollout step-consistency重分配局部更新而非仅整条reward；2 + 1 + 2 = 5 | 标准完成 | 仅报告：一致性proxy与受限训练，不把相互同意当事实真值 |
| [H²SD: Hybrid Hindsight Self-Distillation](https://arxiv.org/html/2607.18955v1) | 2026-07-22 | outcome决定成功轨迹重权、失败轨迹hint-conditioned纠正分支；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单模型三puzzle family，privileged hint和teacher成本仍在 |
| [Fishing Out Free Riders: Shapley-Based Reward Attribution for Parallel Reasoning via Reinforcement Learning](https://arxiv.org/html/2607.18979v1) | 2026-07-22 | GRM subset utility给parallel path差异reward，区别共享结果分数；2 + 1 + 2 = 5 | 标准完成 | 仅报告：reward utility不等答案因果贡献，Pass与Mean及总算力不可混 |
| [Inference-Time Steering for Cross-Lingual Factual Consistency in LLMs](https://arxiv.org/html/2607.19243v1) | 2026-07-22 | 同一preference signal比较persona/CAA/DPO及普通fact副作用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：target preference非事实纠正，单Gemma干预不推广义worldview |
| [Prompt Design at Scale: How Format, Instruction Count, and Context Length Shape Instruction Adherence and Hallucination in Large Language Models](https://arxiv.org/html/2607.19257v1) | 2026-07-22 | 同held-corpus交叉format/数量/长度，分开refusal与fabrication；2 + 1 + 2 = 5 | 标准完成 | 仅报告：人工exact-rule/fictional fact，N80不是普遍容量阈值 |
| [Selective State-Space Adaptation and Retrieval for Language Model Reasoning](https://arxiv.org/html/2607.19326v1) | 2026-07-22 | recurrent token调制与supervised segment selection处理不同粒度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：三7–9B/两multi-hop集的staged adapter，不泛无标签或所有reasoning |
| [Semantic Primes as Explanans for Emotion in Large Language Models](https://arxiv.org/html/2607.18691v1) | 2026-07-22 | probe与组合干预分开，检验semantic decomposition能否实际控制内部readout；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Llama局部组合，lexical correlate与跨模型反侧未消除 |
| [LatentMT: Machine Translation with Latent Reasoning](https://arxiv.org/html/2607.18618v1) | 2026-07-22 | fixed recurrence sweep识别latent compute的边际饱和，分开early-exit；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定2.6B/MT曲线，不把不同模型/output长度速度差当纯loop收益 |
| [From Trajectories to Instructions: Language-Conditioned Meta-Reinforcement Learning](https://arxiv.org/html/2607.18830v1) | 2026-07-22 | 语言embedding生成policy参数offset替代inner rollout/梯度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：BabyAI受限任务、outer仍训练，不称整个学习无需trajectory |
| [Toward Auditable Fraud Detection: Combining Graph Features, Model Explanations, and Agentic Case Investigation](https://arxiv.org/html/2607.19266v1) | 2026-07-22 | matched agent wrapper可将正确baseline改错且给连贯rationale，构成决策层反证；2 + 1 + 2 = 5 | 标准完成 | 仅报告：60-case单run负证据，不采用垂直检测方案或部署风险率 |
| [PAGE-RAG: Evidence-Grounded Adaptive Graph Retrieval for Long-Document Question Answering](https://arxiv.org/pdf/2607.19301v1) | 2026-07-22 | text floor与按需graph routing/abstention消融区分质量和边界失效；2 + 1 + 2 = 5 | 标准完成 | 仅报告：两book/有限无解题的heuristic，不称形式grounding或已实现权限系统 |
| [Search-on-Graph-R1: Training Large Language Models to Search Knowledge Graphs with Reinforcement Learning](https://arxiv.org/html/2607.18481v1) | 2026-07-22 | gold-SPARQL scaffold产生live KG轨迹，batched邻居查询减少漏扩展；2 + 1 + 2 = 5 | 标准完成 | 仅报告：gold-topic/per-dataset specialist的局部训练，不把live事实当全部rationale正确 |
| [Fusion Embedding: A Unified Embedding Space for Text, Image, Video, and Audio](https://arxiv.org/html/2607.18666v1) | 2026-07-22 | audio-only gate扩展冻结embedding，明确非audio计算identity边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：matched执行/无audio输入成立，非任意混合输入或硬件逐bit保证 |
| [Dual Attention Residuals](https://arxiv.org/html/2607.18730v1) | 2026-07-22 | opposite-stream key选择own-stream history value，解耦depth地址/内容；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部质量/额外历史成本取舍，非免费或通用残差替代 |
| [Transcription Policy as a Latent Variable: Activating Controllable Verbatim ASR with Word-Level Timing](https://arxiv.org/html/2607.18934v1) | 2026-07-22 | coverage-aware tags分开标注缺失与内容缺失，控制style/timing评价混杂；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Whisper-medium/英德数据，非零训练或所有语言transcript规范 |
| [Content is What Remains: Invariant Speech Tokenization from Parallel Utterances](https://arxiv.org/html/2607.19033v1) | 2026-07-22 | parallel utterance alignment与discrete CTC抑制非内容变化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：英音监督/LM proxy，不把低speaker probe当隐私或codec无损证明 |
| [The Price of Reasoning: Cost-Quality Tradeoffs in Reinforcement Learning for Neural Machine Translation](https://arxiv.org/pdf/2607.19226v1) | 2026-07-22 | 训练/推理reasoning四格控制区分RL质量与多输出token成本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：两Qwen/单MT集的局部操作点，估价不是通用GPU实价 |
| [Two-Level Meta-Rubrics for Evaluating Open-Ended Generation: GAMUT, a Benchmark for Factual Completeness](https://arxiv.org/html/2607.19322v1) | 2026-07-22 | structured authoring经机械规则编译为flat checks，分离表达与评分；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定证据/rubric的人力成本和judge条件，不立绝对人类校准 |
| [For What Reason? Interpreting Models' Encoding of Causation and Antithesis](https://arxiv.org/html/2607.18570v1) | 2026-07-22 | activation patch区分局部关系token与final-token决策位点，限制probe层位解释；2 + 1 + 2 = 5 | 标准完成 | 仅报告：英文本二选题的局部因果干预，不推出高层可安全剪枝 |
| [Disentangling Curriculum Learning in NLP: Towards a Unifying Taxonomy](https://arxiv.org/html/2607.18984v1) | 2026-07-22 | expected contribution统一sampling/weighting，拆retention/exposure及local difficulty混杂；2 + 1 + 2 = 5 | 标准完成 | 仅报告：分析比较工具而非训练效果、最优curriculum或收敛证明 |
| [Selection Shapes the Boundary: A Preregistered Replication of Monotonicity and Label Agreement in Unselected NLI Populations](https://arxiv.org/html/2607.19231v1) | 2026-07-22 | selected reannotation中的human-label边界在原总体反转，修正reference解释；2 + 1 + 2 = 5 | 深入完成 | 仅报告：指定标签资源/测量的纠错，不直接推出模型能力或语言难度规律 |

## 4. 证据与知识整合

### [FineServe: A Fine-Grained Dataset and Characterization of Global LLM Serving Workloads](https://arxiv.org/html/2607.19349v1)

**机制。** 真实 LLM serving 的 scheduler 需要知道请求长度、到达间隔、session 与模型分布；只用合成均匀 trace 会优化错误 operating point。FineServe 提供细粒度全球 workload 数据并刻画这些相关性。

**证据边界。** 论文公开数据与采集/统计结果，可用于验证合成 workload 假设。它不证明样本代表所有地区、供应商或未来流量，也不直接证明某调度器更优；隐私处理和采样偏差限制外推。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.19349v1#A3.SS1 — C.1. Architecture-Specific Input–Output Token Models; https://arxiv.org/html/2607.19349v1#S3 — 3. Characterizing Architectures and Scales。Evaluation：https://arxiv.org/html/2607.19349v1#S1 — 1. Introduction; https://arxiv.org/html/2607.19349v1#S2 — 2. Preliminary and Motivation。Limitations / counterevidence：https://arxiv.org/html/2607.19349v1#S6 — 6. Conclusion。

**Trade-off。** 真实 trace 提高 workload fidelity，却会过时并受隐私/覆盖限制；应保留参数化 synthetic stress 与持续漂移检测。

**Books：已有覆盖。** `INFER-SCHEDULING` 已把 model/precision、shape range、arrival/length distribution、parallel mapping 与 SLO 作为同一 workload contract，并明确单字段 proxy 不能决定调度；FineServe 作为测量数据集保留，不重复改正文。

### [Benchmarking Confidential GPU Inference on NVIDIA H100 under Intel TDX](https://arxiv.org/html/2607.19353v1)

**机制。** Confidential GPU 把 CPU enclave、GPU protected path 和模型服务串成新执行边界；安全开启后的开销会随模型规模与并发改变饱和点。论文在 H100+Intel TDX 上测量吞吐、延迟和 saturation。

**证据边界。** 两个模型、单一 GPU 配置的结果显示 confidential inference 在负载下仍有可用吞吐，但大模型更早饱和并有 steady penalty。未证明其他 GPU/TEE、网络、attestation 路径或多 GPU scaling。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.19353v1#S3.SS4 — 3.4 Load-Generation Methodology; https://arxiv.org/html/2607.19353v1#S3.SS2 — 3.2 Models and Execution Modes。Evaluation：https://arxiv.org/html/2607.19353v1#A1 — Appendix A Full Closed-Loop Results; https://arxiv.org/html/2607.19353v1#S3 — 3 Experimental Setup。Limitations / counterevidence：https://arxiv.org/html/2607.19353v1#S7 — 7 Limitations and Threats to Validity; https://arxiv.org/html/2607.19353v1#S6 — 6 Discussion。

**Trade-off。** 机密执行保护数据/权重，却增加加密、隔离和容量 headroom；需要按受保护配置重新做容量规划，不能套用普通实例 SLO。

**Books：仅报告。**`PLATFORM-SECURITY` 已有 confidential-compute contract；本材料提供单平台容量案例。

### [NEXUS: Structured Runtime Safety for Tool-Using LLM Agents](https://arxiv.org/html/2607.19356v1)

**机制。** Tool plan 不能二元 allow/block：风险和不确定性不同，需要 allow、block、request confirmation、request revision 四类 effect policy。NEXUS 在 plan 与执行之间运行结构化 monitor，由 side-effect class 和检查结果决定干预。

**证据边界。** 128 个合成实例上报告 F1 0.949、四类干预准确率 0.6406，并优于 rule-only selector。样本小且合成；未证明开放工具、prompt injection 和真实误拒绝成本，也明确不能替代 alignment、内容过滤与事后审计。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.19356v1#S4 — 4 The NEXUS Framework; https://arxiv.org/html/2607.19356v1#A1 — Appendix A Runtime Monitoring Algorithm。Evaluation：https://arxiv.org/html/2607.19356v1#A11 — Appendix K Error Analysis; https://arxiv.org/html/2607.19356v1#A14 — Appendix N R-Judge IoT: Trace-Level Failure Analysis。Limitations / counterevidence：https://arxiv.org/html/2607.19356v1#A14 — Appendix N R-Judge IoT: Trace-Level Failure Analysis; https://arxiv.org/html/2607.19356v1#A17 — Appendix Q Deployment Posture and Future Extensions。

**Trade-off。** 细分干预保留更多 utility，却依赖 risk classifier 并增加用户等待；高风险或低置信 proposal 应默认不提交。

**Books：已有覆盖。** `AGENT-TOOL-CALLING` 已把模型输出限定为 proposal，outcome monitor 只提交 observation/violation evidence，policy 与 executor 持有 authorization/effect commit；NEXUS 的四态 intervention 是这条分权链的具体实现。

### [Stateful Guardrails for Multi-Turn LLM Systems: A Conversational Risk Accumulation Framework](https://arxiv.org/html/2607.19361v1)

**机制。** 单轮 guardrail 会漏掉多轮中逐步累积的敏感实体、语义漂移和 compliance increase。CRA 维护 session anchor、信息积累图与 compliance gradient，把风险作为 trajectory state 更新。

**证据边界。** 作者提供无监督融合、CRA-Net DA 与多数据集/人工迁移评价，支持多轮信号能暴露单轮遗漏。未证明三个信号因果、跨域校准或长 session 不漂移；learned score 也不是安全保证。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.19361v1#S4 — 4 The CRA Framework; https://arxiv.org/html/2607.19361v1#S5 — 5 Design Consistency Properties。Evaluation：https://arxiv.org/html/2607.19361v1#S9.SS9 — 9.9 Ablation analysis; https://arxiv.org/html/2607.19361v1#S2.SS1 — 2.1 Multi-turn safety evaluation and dialogue state modeling。Limitations / counterevidence：https://arxiv.org/html/2607.19361v1#S12 — 12 Discussion and Limitations; https://arxiv.org/html/2607.19361v1#S13 — 13 Conclusions。

**Trade-off。** 持久风险 state 提高早期检测，却累积误差并引入隐私/存储成本；需要衰减、解释、人工复核和会话重置。

**Books：仅报告。**`PLATFORM-SECURITY` 已有跨轮 risk state 思路；该具体 feature/fusion 尚不足以成为长期唯一机制。

### [Rethinking Uncertainty Evaluation in Large Language Models](https://arxiv.org/html/2607.19367v1)

**机制。** Token 概率、verbal confidence 和 self-consistency 衡量的对象不同，不能被同一个“置信度”解释。论文将 calibration、faithfulness 和 decision utility 分轴评估。

**证据边界。** 跨论文设定的实验显示现有 confidence estimate 不能普遍视为 coherent probability，且 faithfulness 与 calibration 可分离。未证明存在单一替代指标，也未给部署阈值或跨任务稳定校准。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.19367v1#S4 — 4 Methodology; https://arxiv.org/html/2607.19367v1#S4.SS2 — 4.2 Confidence Estimation Methods。Evaluation：https://arxiv.org/html/2607.19367v1#A3 — Appendix C Full Benchmark Results; https://arxiv.org/html/2607.19367v1#A2 — Appendix B Experimental Setup。Limitations / counterevidence：https://arxiv.org/html/2607.19367v1#A1.SS2 — A.2 Limitations of LLM-Based Semantic Clustering; https://arxiv.org/html/2607.19367v1#S5 — 5 Discussion。

**Trade-off。** 多轴评估更诚实，但增加标注、重复采样与决策成本；使用时必须声明预测事件、base rate、loss 和校准集。

**Books：仅报告。**`PLATFORM-EVALUATION-SYSTEM` 已将置信度绑定 claim/evidence/decision contract；该研究作为受限校准证据。

### [ChannelGuard: Safe Models Do Not Compose into Safe Multi-Agent Systems](https://arxiv.org/html/2607.19430v1)

**机制。** 单个 agent 安全不推出多 agent composition 安全，因为消息通道会重编码、聚合或放大攻击。ChannelGuard 在每条 inter-agent channel 放置 pass/compress/block gate，并记录哪层阻断。

**证据边界。** 2100 条 trace、八类攻击、五种防御、三类 backend 的结果显示表面安全可能主要来自云侧过滤；替换 backend 会改变责任。论文早期 Azure client 曾漏报约12%，也说明测量链会制造假安全。未证明 phrase-bank embedding gate 覆盖新攻击或压缩后语义安全。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.19430v1#S4 — 4. The ChannelGuard Framework; https://arxiv.org/html/2607.19430v1#A2 — Appendix B The Full Pipeline Algorithm and Three Further Formal Properties。Evaluation：https://arxiv.org/html/2607.19430v1#A6 — Appendix F Gate Ablation; https://arxiv.org/html/2607.19430v1#S5 — 5. Experimental Setup。Limitations / counterevidence：https://arxiv.org/html/2607.19430v1#S7 — 7. Discussion and Limitations; https://arxiv.org/html/2607.19430v1#A15 — Appendix O Reproducibility Notes on Two Failure Modes。

**Trade-off。** 逐通道 gate 提高可定位性，却增加误阻、语义损失和配置漂移；provider filter 只能作一层，不能替代本地 authorization。

**Books：已有覆盖。** `AGENT-MULTI-AGENT` 的“Collective Risk”已明确单体通过安全评估不推出组合安全，并把 local utility、communication topology、information partition、aggregation rule 与独立 outcome verifier 纳入合同；该 family 提供受限反例，不需再立平行 gate。

### [ChainWatch: A Kill Chain-Aligned Sequential Detection Framework for Multi-Step Attacks in MCP-Based AI Agent Systems](https://arxiv.org/html/2607.19432v1)

**机制。** 逐调用检查只看单步，MCP 攻击可把侦察、权限提升和副作用分散到多个合法调用。ChainWatch 以 kill-chain stage 累积序列证据，在跨步状态达到条件时触发检测。

**证据边界。** 五个文献攻击场景展示其能识别逃过 per-call rule 的链条。未证明检测器在真实 MCP 流量、未知链、并发 session 或 adversarial evasion 下的 recall/false-positive，也无生产性能保证。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.19432v1#S2.SS1 — II-A MCP Architecture; https://arxiv.org/html/2607.19432v1#S4 — IV ChainWatch Framework。Evaluation：https://arxiv.org/html/2607.19432v1#S3 — III Threat Analysis; https://arxiv.org/html/2607.19432v1#S5 — V Evaluation。Limitations / counterevidence：https://arxiv.org/html/2607.19432v1#S3 — III Threat Analysis; https://arxiv.org/html/2607.19432v1#S6 — VI Conclusion。

**Trade-off。** 序列检测补足单步盲区，却保存更多行为状态并可能延迟阻断；高风险单步仍应即时 gate，不能等完整链。

**Books：仅报告。**它是 `AGENT-MCP` 的受限检测分支，尚无足够证据改通用协议章节。

### [Integrity of peer-to-peer distributed LLM inference under malicious nodes](https://arxiv.org/html/2607.19490v1)

**机制。** P2P 分片推理中，任何节点可篡改传给下一节点的 activation，而终端只看到最终文本。论文插入不可区分的 canary，并按节点 activation variation 给篡改定位。

**证据边界。** 408 个预注册配置中检测 AUROC 1.0，恶意 shard 在所有 canary 上排名高于 benign。威胁模型假设攻击每次都篡改且无法识别 canary；未覆盖 selective attacker、串谋、自然 drift 或通信丢包。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.19490v1#S3 — 3 Method; https://arxiv.org/html/2607.19490v1#S4.SS4 — 4.4 Experimental design。Evaluation：https://arxiv.org/html/2607.19490v1#S5 — 5 Experimental Results; https://arxiv.org/html/2607.19490v1#S4 — 4 Experimental Setup。Limitations / counterevidence：https://arxiv.org/html/2607.19490v1#S6 — 6 Limitations and Future Work; https://arxiv.org/html/2607.19490v1#S3.SS2 — 3.2 Threat model。

**Trade-off。** canary 提供端到端完整性信号，却消耗推理并可能被学习识别；假设失效时需 cryptographic attestation 或可信重算。

**Books：已有覆盖。** `PLATFORM-SECURITY` 已有该 family 的威胁假设与边界条目，不新增。

### [Fine-grained Computation-Communication Overlap via Tile-level Signaling and Scheduling for Mixture-of-Experts](https://arxiv.org/html/2607.19539v1)

**机制。** MoE 的 dispatch/compute/gather 串行会让第二次 all-to-all 等待整个 expert compute。论文把完成信号降到 tile 粒度，scheduler 在部分 tile 就绪时重叠通信与后续计算。

**证据边界。** 4×A100、三种 MoE、四个 baseline 上报告最高 2.64×端到端、2.74× MoE-layer。未覆盖 backward、大机器和其他 parallelism，adaptive SM partition 仍属未来工作。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.19539v1#S3 — 3. System Design; https://arxiv.org/html/2607.19539v1#S2.SS1 — 2.1. Mixture-of-Experts Architectures。Evaluation：https://arxiv.org/html/2607.19539v1#S4 — 4. Experimental Results; https://arxiv.org/html/2607.19539v1#S4.SS1 — 4.1. Experimental Setup。Limitations / counterevidence：https://arxiv.org/html/2607.19539v1#S6 — 6. Conclusion。

**Trade-off。** 细粒度 overlap 隐藏通信，却增加 tile dependency、SM 划分和调度开销；小负载/通信轻时粗粒度路径更简单。

**Books：已有覆盖。** 单一 owner 为 `INFER-TENSORRT-LLM`；目标章已经把 tile completion signal、consumer wait、wraparound/late-message 与粗粒度同步回退写入正文。本材料验证 MoE 中的具体 overlap 实现，不再重复。

### [Do Co-Located AI Training Jobs Synchronize? Load-Dependent Throttling as a Coupling Mechanism for Phase-Locking Behind a Shared Power Cap](https://arxiv.org/html/2607.19638v1)

**机制。** 共享 power cap 下两个训练 job 可通过 load-dependent throttling 相互耦合，使原本独立的 compute phases 逐渐 phase-lock。论文用广义 Kuramoto 模型表达这种反馈，并给出可证伪的双作业测量。

**证据边界。** 当前证据主要是机制模型、operator statements 与拟议测量；它排除了 grid frequency/common forcing 的部分解释，但未证明大规模 fleet 的真实发生率、稳定区间或训练质量影响。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.19638v1#S3.SS4 — 3.4 Reduction to a generalized Kuramoto system。Evaluation：https://arxiv.org/html/2607.19638v1#S4 — 4 Analysis; https://arxiv.org/html/2607.19638v1#S6 — 6 Numerical study。Limitations / counterevidence：https://arxiv.org/html/2607.19638v1#S7 — 7 Discussion; https://arxiv.org/html/2607.19638v1#S8 — 8 Conclusion。

**Trade-off。** 错峰可降低峰值，却可能被控制反馈重新同步；调度器需观测功率相位并保留 headroom，过度干预会损失利用率。

**Books：已整合。** `PLATFORM-GPU-SCHEDULER` 的“共享 Power Cap 会把独立训练 Job 耦合成相位系统”已说明 co-located jobs 可经 throttling 和 step-duration 反馈形成动态耦合，静态平均功率与一次错峰不足以保证长期稳定；正文保留动态 cap 振荡、吞吐代价与普通 bin packing 的成立边界。

### [How Fast Can Reward Models Score? A Systems Study of C++ and PyTorch Inference Runtimes for RLHF](https://arxiv.org/html/2607.19712v1)

**机制。** RLHF pipeline 在所有 rollout 完成评分前不能更新，reward-model inference 因动态长度/recompile 会成为同步 barrier。论文比较 C++ 与 PyTorch runtime，并用重复独立运行分离编译和 steady-state。

**证据边界。** 重复测量支持单次 benchmark 不稳定，论文 shape distribution 中 recompilation 仍是主要未排除变量。未证明其 60-row 分布代表生产 rollout，也未覆盖异步 scoring、模型质量或端到端收敛。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.19712v1#S3 — 3 Methodology; https://arxiv.org/html/2607.19712v1#S3.SS4 — 3.4 Statistical Method。Evaluation：https://arxiv.org/html/2607.19712v1#S4 — 4 Results。Limitations / counterevidence：https://arxiv.org/html/2607.19712v1#S3.SS7 — 3.7 Hardware and Limitations; https://arxiv.org/html/2607.19712v1#S5 — 5 Discussion。

**Trade-off。** 更专用 runtime 可降评分延迟，但增加编译缓存、shape 管理和数值一致性验证；异步评分还会引入 policy staleness。

**Books：仅报告。**它是 `TRAIN-RLHF` 的 runtime 案例，未形成超出现有 pipeline barrier 的新长期结论。

### [DGNA: Dissecting GPU NUMA Architecture through Microbenchmarking and Data Analysis](https://arxiv.org/html/2607.19922v1)

**机制。** GPU 被抽象为统一内存域，但 L2/DRAM latency 可能呈 NUMA 拓扑，错误 placement 会让同一 kernel 的访问成本不同。DGNA 用微基准测延迟并以混合模型分离 cluster，推断隐藏 topology。

**证据边界。** 论文声称无需 vendor-specific 指令即可分别测 L2/DRAM，并给出所测 GPU 的 NUMA 分析。未证明推断等于厂商物理实现、跨代稳定或可直接预测完整模型性能；outlier filtering 也会影响边界。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.19922v1#S4 — 4. Methodology; https://arxiv.org/html/2607.19922v1#S4.SS2 — 4.2. NUMA Architecture Topology。Evaluation：https://arxiv.org/html/2607.19922v1#S5 — 5. Evaluation; https://arxiv.org/html/2607.19922v1#S5.SS1 — 5.1. Experimental Setup。Limitations / counterevidence：https://arxiv.org/html/2607.19922v1#S6 — 6. Conclusion。

**Trade-off。** 黑盒拓扑测量可指导 placement，却需每硬件重校准且受噪声影响；不能替代官方一致性/故障语义。

**Books：仅报告。**`INFER-GPU-MEMORY` 可把它作为硬件校准工具，但无需新增正文主线。

### [HijackKV: New Threat in Position-Independent KV Cache Reuse](https://arxiv.org/html/2607.19957v1)

**机制。** Position-independent KV reuse 弱化了“只有同前缀/同位置才能命中”的隔离边界，攻击者可构造可迁移 cache 状态影响其他请求。HijackKV 将探测、植入和触发组织为攻击链。

**证据边界。** 论文在其 position-independent multi-tenant reuse 设计与模型上展示漏洞。未证明普通 exact-prefix reuse 同样受影响、所有平台暴露相同探测面，或作者 ASR 跨模型/数据泛化。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.19957v1#S4.SS1 — 4.1 Threat Model。Evaluation：https://arxiv.org/html/2607.19957v1#S6 — 6 Experimental Setup; https://arxiv.org/html/2607.19957v1#S7 — 7 Experiment。Limitations / counterevidence：https://arxiv.org/html/2607.19957v1#S8 — 8 Limitations and Discussion; https://arxiv.org/html/2607.19957v1#S4.SS1 — 4.1 Threat Model。

**Trade-off。** 扩大复用提升 hit rate，却使 position/tenant/provenance 不再天然隔离；必须绑定租户和生成身份，无法验证则禁用跨边界复用。

**Books：已有覆盖。** `PLATFORM-SECURITY` 目标章已有 `semantic-body-binding:SF-2026-ARXIV-2607-19957`，明确 position-independent reuse 的隔离缺口与保守边界；原表 `INFER-KV-CACHE` owner 应改为安全 owner。

### [SLAI T-Rex: Full-Parameter Post-training of the DeepSeek-V4 Family on Ascend SuperPOD](https://arxiv.org/html/2607.20145v1)

**机制。** 在 Ascend SuperPOD 上对大 MoE 做全参数 post-training，需要将并行、checkpoint、optimizer 和算子适配成一条硬件绑定 pipeline。SLAI T-Rex 汇总这些联调而非提出通用新优化原理。

**证据边界。** 作者报告 34.22% MFU、相对其开源 baseline 2.93×并保持训练稳定。只支持 DeepSeek-V4 family、Ascend 配置和第一阶段 recipe；未证明单项贡献、其他硬件/模型最优或更多数据单调改善。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.20145v1#A3 — Appendix C Solver-Verified OR-CPT Data Synthesis: Engine Design and Illustrative Cases; https://arxiv.org/html/2607.20145v1#A3.SS2 — C.2 End-to-end engine architecture。Evaluation：https://arxiv.org/html/2607.20145v1#S4 — 4 Experimental Results; https://arxiv.org/html/2607.20145v1#A4 — Appendix D CPT–SFT–Deployment–Evaluation Provenance。Limitations / counterevidence：https://arxiv.org/html/2607.20145v1#S5 — 5 Conclusion, Limitations, and Future Directions。

**Trade-off。** 硬件协同提高利用率，却增加 vendor lock-in、移植和验证成本；无同等支持时需回退通用 runtime。

**Books：仅报告。** SLAI T-Rex 是绑定 Ascend SuperPOD 与特定模型族的 post-training recipe；目标章中的来源边界不等于出现了新的通用正文机制，因此不以“已有来源”冒充 Books 已吸收。

### [MoX: Efficient MoE Routing on Direct-Connect Topologies](https://arxiv.org/html/2607.20220v1)

**机制。** 直接互联拓扑不能像交换网络按瞬时 expert traffic 任意重配置。MoX 离线优化 load-oblivious routing/tree，使 MoE dispatch 在静态 fabric 上可执行而不依赖实时 traffic matrix。

**证据边界。** 论文在其 simulation/proxy 与 topology/workload 假设下报告相对路由改善。未证明 deadlock-free 真实实现、故障行为、硬件时序或相对 switched fabric 的普遍优势。

**审阅定位。** Method / identity：https://arxiv.org/html/2607.20220v1#S2 — 2. Routing Algorithm。Evaluation：https://arxiv.org/html/2607.20220v1#S3 — 3. Evaluation; https://arxiv.org/html/2607.20220v1#S3.SS4 — 3.4. Analysis。Limitations / counterevidence：https://arxiv.org/html/2607.20220v1#S4 — 4. Discussion; https://arxiv.org/html/2607.20220v1#S6 — 6. Conclusion。

**Trade-off。** 静态路由降低控制复杂度，却可能在 traffic skew/drift 时失配；需拥塞检测与保守 fallback。

**Books：已有覆盖。** `MODEL-MOE` 目标章已有 MoX 的 topology/routing 机制和未证明边界；无需追加。

### 2026-11-14补充：日期依据

新增项原件均保留在[本日_sources](../_sources/daily-20260723/BASELINE_20261114.md)。首四篇各自abs仅有一个v1；Submitted分别为7月20日18:02:25Z、19:07:43Z、19:47:16Z、21:56:22Z，均在纽约14:00截止后。[官方公告及发号规则](https://info.arxiv.org/help/availability.html)给出最早可能公告为7月22日00:00Z；同精确DOI的DataCite `client=arxiv.content`、`state=findable`，`registered`分别为7月22日01:52:27Z、01:53:20Z、01:53:48Z、01:55:01Z。整个可能区间均落7月22日BJT，按合同联合限定arXiv公开日；不把Submitted/Updated/created改名为实际发布时间，不声称已证明全球首公开。原字段见各`PRIMARY_<ID>_20261114.txt`，未见具名早正文、撤回或纠错标记。

### [Convolution for Large Language Models](https://arxiv.org/html/2607.18413v1)

采用exact-v1 §3的17个放置点、Table2/3的residual与kernel选择、§4表征反侧、§5/Table8。核心是逐通道的因果局部聚合放在Q/K/V projection之后、global attention之前；不是取代attention。对照为从头训练的Qwen3-1.7B/4B、相同FineWeb 30B/60B/100B预算，context4096、global batch256，七benchmark均值改善，但若干单项退化。§4只有一个WSC例子，不证明普遍语义机制；缺重复run，不能推通用scale趋势。增量状态为每层最近k−1个feature，带来滑动卷积cache与执行成本，论文未给端到端serving SLO。

**具体反证：** 摘要的参数“<0.01%”不能照录为选定配置结论。Table2/3选定residual k3为1721.03M，baseline1720.57M，表差约0.0267%；§3.1约0.006%是k2、H宽的示例，不是这个选定QKV路径。保留该冲突，采用“小参数增量”而非错误精确比例。**Books：仅报告**，放置排序只支持这些Qwen预算，尚不构成替代长期attention机制的新通则。

### [Estimating Rare Events in Language Models with Proper Evaluation](https://arxiv.org/html/2607.18454v1)

采用exact-v1 §2–5及§7。GA-AMLS把输入离散搜索换成activation-space的梯度MCMC、多级splitting；SPB为零估计提供有限损失并显式设置低估/高估不对称。1/2/4层、d512小transformer与八种输入分布比较QLD/ITGIS/MHIS，支持在相同设置下GA-AMLS更低偏差、但更高方差；对称损失下领先7/8分布，强低估惩罚下偏高估的QLD反而更好。损失定义与选择不能省略，也不把某个排名当普遍最优。

§7限制独立token输入、单目标token的deterministic argmax事件；activation拟合prior不等真实输入诱导分布，pre-image、MCMC混合与计算成本均有剩余偏差，ground truth仍用于最终评价。消除样本内零估计不等于消除真实有害输出概率。**Books：仅报告**，该受限事件/先验尚不能给生产completion风险或安全阈值定量保证。

### [Structured Output Collapses Answer Diversity Across 44 Language Models](https://arxiv.org/html/2607.18476v1)

采用exact-v1 §3、§4.1/4.4–4.6与§5。31个one-word prompt、44模型、每格4样本、请求temperature1，无system prompt；只改输出register，按各format自身pool计算leave-one-out surprisal，并另做n20模型内resample。JSON/XML的pool压缩与单模型变化分开：只有6/44模型individual通过BH-FDR q=.10，不称44模型都显著。YAML/CSV及任意bracket wrapper对照反对“任何结构化形式都压缩”的简单解释；tool-use训练是黑盒解释，不是已识别训练因果。

§4.6在36个supported模型子集测schema enforcement，相对request的均值差−0.03 bits；native/gateway能力与provider混杂，不能说所有native decoder绝无新增压缩。pool变化也可能使固定答案模型被动stranding，必须看自身JSD而非只看相对分数。代价是format-compliance过滤及少样本估计限制；hardware/precision/serving配置Not Disclosed，不借此推出端到端性能。**Books：仅报告**，这是一条单clause、单词选择的可复查评价反例，不是通用decoder或后训练机制定律。

### [Reasoning Fine-Tuning Induces Persistent Latent Policy States](https://arxiv.org/html/2607.18532v1)

采用exact-v1 §3–5、§8–9及与实际干预直接相关的G/H/I.2。对成对base与reasoning-distilled模型（1.5B/8B/14B及32B扩展）在GSM8K/MATH500/SVAMP/MMLU-Pro，提取句末、选定层activation并学习switching dynamical model。时间shuffle、prior去除和correct-only控制支持时序组织不只是静态cluster。§5.2 label-swap破坏的是固定SDS的one-step预测fit，不是直接打乱模型政策后的行为因果。

§8 transplantation每20token施加nudge，hard子集特意选base pass@8=0；不能把所选子集改善外推完整测试集。PrefixGuard先采4条25%前缀、保留一条再继续/重启，Table2 11/12格改善而Qwen14B/MMLU-Pro退化，仍有oracle gap。额外activation建模、rollout和干预成本不是免费推理。**Books：仅报告**，拟合regime与限定nudge提供有意义的时序证据，但未证明一个通用可迁移policy state，也不据此改写Agent planning或隐式思维机制。

### [Operational Proto-Introspection in Looped Language Models](https://arxiv.org/html/2607.18553v1)

采用exact-v1 §3.7、§5–8、§10.1/11的纠错与负结果，不采用当前API v3的terminal-selection增益。GSM8K 170任务strict pre-answer中hidden+shortcut AUROC0.797，对比shortcut0.731，task-clustered差值区间[+0.021,+0.112]；只支持单powered域的额外readout信息。v1清洁terminal选择N8仍underpowered、另一分支仅剩2个reward-diverse任务，明确没有已验证capability gain。cache splice的机械等价不推出策略有效，signed steering亦未成。

**纠错深入仅限受影响命题：** v1 §11指2604.09870旧家族的source-item leakage及canonical-order prior：84.5%→0.5653、21.75%→0.5418、CoreContent0.6691→0.6310、95.2%→严格antisym0.6392；旧terminal幅度撤回、training-stage localization无法复现。不是整篇arXiv版本被撤回。作者已定点搜索Books精确ID、Ouro-RLTT、DualAnchor/CoreContent、branch/carry/prune及被撤数字，未定位对应采用依赖；不因此全历史重跑或造Books diff。**Books：仅报告**，保留纠错、可读≠可选≠可控和剩余未决，不继承后版能力结论。

### [On the Diverse Dynamical Behaviors Arising in Deep Linear Transformers](https://arxiv.org/html/2607.18584v1)

采用exact-v1 §2.1/Theorem2.1、§3/4的条件范围及§5/6：token为单位圆点，连续时间、固定Q/K/V、linear kernel，转化为二阶谐波Kuramoto后经WS/OA降维；特定矩阵/初始化支持收敛、非收敛聚簇、振荡和分岔，部分稳定性超出恰好OA初始值。高维与unnormalized-softmax数值实验只是类似行为，不是二维定理的完整推广；softmax混合谐波不直接适用同一变换。性能hardware/precision不适用于此定理，未作服务benchmark。

正文题头印“August24,2026”，原样保留这一版面事实；abs v1及同DOI联合区间仍限定Jul22 arXiv日，不能用印刷日期替代公告，也不声称已核历史逐字内容。**Books：仅报告**，理想化encoder连续动力系统修正“必然聚簇”的条件边界，不改为真实LLM的通用深度规律；代价是很强的几何/核与参数条件。

### [Planning as Emergent Behavior in Reinforcement Learning with Relational Hidden States](https://arxiv.org/html/2607.18589v1)

采用exact-v1 §3–5.5/6及三seed说明。AttnLSTM与ConvLSTM把Sokoban每格绑定到一个hidden cell，仅学习消息关系；free-slot控制保留position内容但移除固定cell对应。三独立attention/slot run下，绑定attention恢复transition图且额外thinking改善决策；slot读分散、广播近乎distance-blind，更多thinking未出现对应收益。DRC pondering和AttnLSTM inner-tick sweep是不同干预，不能合成同一速度/质量曲线。

这里的state binding由encoder提供，不是从零涌现；one test set、有限训练长度/slot机制，尚不能排除更长训练或别的learned binding。代价是状态索引先验及额外递归compute。**Books：仅报告**，这是具体神经RL隐式规划的成立/失效条件，而非“模型有attention所以已会规划”或LLM普适解释。

### [Stochastic Meta-Unlearning: Bridging Language Backbone and Multimodal Unlearning](https://arxiv.org/html/2607.18615v1)

采用exact-v1 §4、§5/Table1/RQ2–3、C.5及D的受影响遗忘边界：inner只在文本backbone更新，outer把它放回冻结visual encoder/projector的VLM，以multimodal forget/retain反馈学初始化；随机采样删除target、operator及query condition减轻固定路径依赖，不声称inner步数K随机（默认K4）。Qwen2.5-VL7B、InternVL3-8B在Hateful/COVID Memes、相同预微调checkpoint比较GradDiff/NPO/RMU，平均forget9.16%、retain75.23%、test68.45%；某些GradDiff更低forget却utility崩溃，低forget本身不足。新target的Qwen/COVID多模态更难，meta-training过程也非单调。

A10080G、bf16可用则用否则fp16；meta-training需unroll额外compute，非语言组件冻结可能使主要存于vision的信息无法去除。经验accuracy不是membership或对抗恢复的正式删除保证，D/E明确不担保未见prompt/context下不可恢复。**Books：仅报告**，保留“在最终组合体验证”的受限实例，不把meme分类遗忘幅度写成通用知识抹除机制。

### [Find Before You Fine-Tune: A Diagnostic Study of Small LLMs for Cybersecurity QA](https://arxiv.org/html/2607.18725v1)

采用exact-v1 IV–VI/TableII/IV：FiT分keyword、闭卷MCQ与给定context的RAGAS correctness；五个7B、两regime各一次run、固定4bit/greedy，n50/100/50。微调后闭卷分数下滑而RAG correctness在0.69–0.79；五模型Spearman为描述性方向，没有显著性检验。Task2把拒答与错误都记失败，数据显式教不确定拒答，故“测得知识”可被策略混杂。

**不采用原文过强归因：** VI-C称不是knowledge loss，但未给拒答单独计数或强制选择反事实；RAG提供知识后答对也可与参数遗忘共存。这里只写作者解释与相容证据，不能宣称已隔离知识未丢失。Talos训练/MMLU评价的分布差及单seed亦限制因果。**Books：仅报告**，是本域adaptation诊断，不推任意SFT损伤或预训练排名能预测所有后测。

### [RAGAL: A Frugal, Fully Local Retrieval-Augmented Assistant for Technical Support at a Government Agency](https://arxiv.org/html/2607.18756v1)

采用exact-v1 §6/Table2、§7.2–7.6/§9相关限制。568M bge-m3，ticket4835对、held-out300，seq384/bf16/8bit optimizer及checkpointing；ft-v1 ticket R@10 0.663→0.850，同时document126个synthetic query的R@10 0.881→0.849、MRR0.613→0.562。混入本地GenQ的ft-v2修复document而保ticket收益，但document测试与生成训练style同分布，绝对数偏乐观。分域反侧比只看单域训练曲线更有用。

runtime默认约4K context截断prompt头的incident使早期端到端分数混杂；后到48/48是连同masking、检索、窗口/guard等共同修复的新基线，不能单归因某个机制。8GB机器的spill/checkpoint、Q3模型fit等是此pilot成本实例，不由一组tok/s推出量化普适质量优势。SQL复用/过滤只约束不新造SQL，不验证precedent正确、授权或全部答复无幻觉。**Books：仅报告**，不把单机构联调recipe升级成唯一RAG或安全机制。

### [CASE: Causal Alignment and Structural Enforcement for Improving Chain-of-Thought Faithfulness](https://arxiv.org/html/2607.18820v1)

采用exact-v1 Methodology、Prop4、Experimental Studies/Table1–2及A.7。原SFT同时监督CoT/answer，counterfactual-CoT、biased/empty-instruction辅助集只监督answer；推理时遮掉answer到instruction token的直接attention，但保留已形成的CoT-side KV/hidden state。Llama3.1-8B、Qwen3-8B、R1-distill7B在四QA集、各500 test与共享LoRA/解码条件，12格faithfulness G-mean相对各格最强baseline平均+37%，accuracy均值74.88对74.80；这不是单一固定对手的37%绝对提升。

Prop4只是给定H_X后的显式路径结论，H_X已编码的instruction信息不会被清空，所以不能推出visible CoT具有形式忠实保证。MC题保留option、真假题保留target proposition；mask不是任意任务都能无歧义套用。A10040G、Llama8B/ARC-Easy单题CASE4.55s对base3.14s/FRODO13.71s，代价应与单/双模型分开比较，未证明在线SLO。**Books：仅报告**，保留该受限因果干预recipe，不把partial masking升级为通用可解释性证明。

### [HPD-Parsing: Hierarchical Parallel Document Parsing](https://arxiv.org/html/2607.18839v1)

采用exact-v1 §3–6/Table1–2及§7。InternVL3.5-1B的main layout branch保全局结构、共享prefix KV，局部content branch并发；P-MTP缩短branch内步数，另有staged adaptation/hard-case data/RL，不能把全收益只归单项。OmniDocBench1.6 overall94.91，部分table指标不是最优；每branch最大8000 token，跨区内容依赖与layout错误仍限制任务扩展。

**倍率纠错：** A80080G、vLLM0.17.1、BS512 Table2中AR1554.8TPS/1.02PPS→4752.1TPS/2.68PPS，即3.06×TPS/2.62×PPS；相对最快其他DeepSeekOCR2 2932.1TPS/2.05PPS为1.62×TPS/1.31×PPS。摘要“2.62×fastest”混淆对手/口径，不采用。BS1单页latency不可与BS512吞吐合并，更无公开并发/SLO保证。**Books：仅报告**，文档可分解结构下的特定parser执行路径，不据此改所有structured generation的调度规则。

### [HindsightBench](https://arxiv.org/html/2607.18867v1)

采用exact-v1 §3–7/9：R revealed、D date-only、M masked、W transplanted保持任务数据、改变日期线索；date recovery与20次采样的outcome recall连同显式gates区分date trigger与记忆，不能把undefined probe补成0。15模型、258-node vintage-correct宏观panel是主carrier；跨域只是三模型缩小协议，未验证交易盈利或普遍时间理解。

同Qwen3.6-27B的FP8/AWQINT4/BF16 audit稳定性不同，mask臂变化及跨rep异质性不能解释为已识别精度因果机制；protocol要求precision固定，不称INT4优于BF16。provider-locked thinking的REC 256/258耗尽16384 token，故unmeasurable而非从n2外推；thinking/parser/batch budget同属测量合同。masked移除trigger不移除知识，cutoff取LAP>.1也非本体真值。**Books：仅报告**，保留特定carrier的可复查audit边界，不将其阈值或宏观行为规则写成通用evaluation系统机制。

### [Breaking Feedback-Blindness: Utility-Augmented Transformer for Sequential Decision Making](https://arxiv.org/html/2607.18910v1)

采用exact-v1 §3–6及对应理论假设：最近action/reward编码为utility，token gate调K/V、EMA regime gate调Q，令相同观察在异反馈下选择不同历史。严格表达力对象为observation-only类；有限horizon/compact/Lipschitz结论不证明所有input-level reward-token Transformer必然盲。四任务按三seed比较VT/GTrXL、TTA和DT-style/A-DT，模型额外utility capacity/反馈路径有成本。

g=0时代数上恢复VT，不是训练会自动无损忽略坏反馈的保证；null/shuffled下DomainD仍有小幅undershoot。金融gate的posthoc forward-return分组只是诊断，不作可交易预测或真实因果识别。**Books：仅报告**，条件架构/局部反馈控制实验证据尚不足取代主干attention或建立通用适应策略。

### [Verifiable Self-Evolution for Open-Ended Dialogue Skills via Future-Feedback Prediction](https://arxiv.org/html/2607.18973v1)

采用exact-v1 §3–5/7：固定(X,A,Y)日志上只改feedback-predictor skill，按held-out分数accept/reject；若改为A′，原Y不再是它的验证标签。标签清洗、近1:1 resolved/unresolved及排除含糊silent turn属于任务构造，不算新算法。private销售assistant的>75% prediction accuracy只说明可预测性；n和traffic未披露，无新answer-skill human study或online A/B，rationale→guidance仍是概念/候选桥。

额外离线模型调用与持有验证集不能消除选择偏差、silent-user缺口或优化新答案产生的分布外reward hacking。current comments另称先前提交other partition：作者与reader分别有限精确title/author arXiv查找只得本ID，未证另一个已公开正文；不把submitted推为先公开，也不宣称全球首发已被穷尽。**Books：仅报告**，不把observational surrogate的准确率改写为满意度提升或反事实安全oracle；仍需最后human/controlled-online确认。

### [Mage-Flow](https://arxiv.org/html/2607.19064v1)

采用exact-v1 Mage-Flow Stack、Training Infrastructure/Table4、Experiments与固定step协议：one-step Mage-VAE、anchor-latent regularization、native-resolution packing和重复block内norm/modulation/RoPE/gating/residual融合共同减少开销；Table4依次替换tokenizer、融合各模块，支持完整栈不能只计MMDiT算子。Base/NFT/Turbo分别30/20/4 denoising steps，生成与editing不是同一工作量；质量按各自官方benchmark协议，单A100比较中部分大模型使用两卡，不能机械合成同卡排名。

这里保留共设计分母而不把宣传吞吐/单图秒数作为通用保证；tokenizer表征、训练data/step、RL与distill共同影响质量，kernel fusion增加硬件/编译和数值维护成本。未做复现、线上到达流或SLO测试。**Books：仅报告**，特定4B生成/编辑family的整栈实证不确立新的通用Diffusion执行最优性。

### [AdaFlash: Adaptive Speculative Decoding via On-Policy Distilled Diffusion Drafters](https://arxiv.org/html/2607.19223v1)

采用exact-v1 §3–4/Table1–2及B.1。mixture reverse-KL+hard top1、entry-wise clipping适应diffusion drafter；独立MSE length head预测整体acceptance、截断prefix，SGLang将可变verify长度打包并按EMA估计admission，超预算返回pending。domain acceptance提高与省掉坏suffix验证是两个机制，接受率单独不决定净吞吐。三target Qwen3-8B/Coder30B-A3B/Qwen3.5-9B、八任务，C1/32/64/128，bf16、greedy、k16；Qwen3.5 ShareGPT高concurrency有小幅逆转，不照录“每格都领先”。

B.1每128样本触发2epochs训练、独立GPU训练worker、hotreload不是免费online适应；监督结果可复用不代表优化器/额外算力/部署协调零成本。已读必要层GPU型号未披露，故不补造硬件速度结论。**Books：仅报告**，这是指定engine/model/workload的实现，不以decoupled字样推出全系统零停顿或普遍最优length policy。

### [Off-Context GRPO](https://arxiv.org/html/2607.19313v1)

采用exact-v1 §4–6及G。在guided prompt采样、在原prompt定义目标，importance ratio分子/分母对应不同context；仅mask指导token的loss仍未改条件分布。理想理论针对response-level、unclipped、无token averaging、support包含假设；实际是per-token clipped surrogate，不能称已精确无偏还原所有序列目标或有限样本收敛证明。

MATH Level3–5按base pass@64=0选595hard题，Qwen2.5-7B/LoRA、veRL、4epochs/16rollouts、三seed；fixed/adaptive guidance对照epoch-matched而非总compute完全相同。adaptive用4×A10040G、FSDP/offload/TP2，fixed/vanilla2卡TP1，额外提示生成和重评分有成本。**Books：仅报告**，是所测learning-cliff校正方法，不把局部训练收益或额外guidance升级为通用RL recipe。

### [ISO: An RLVR-Native Optimization Stack](https://arxiv.org/html/2607.19331v1)

采用exact-v1 §2–5（v1确有online optimizer，不能按后版标题猜测而删去）：W=UΣ0Vᵀ复用base谱，offline在相同base/frame坐标合并expert，online让AdamW/Muon更新双侧frame并维持约束。冻结任一侧与双侧适应的对照支持frame选择是实质条件，不只是谱数值看起来相近。§5模型/数学coding结果只支持此组RLVR目标；用base谱可行不证明任意任务都不需奇异值变化。

quality表选择末三次evaluation里aggregate最高checkpoint，LR sweep及较长AdamW对照保留，不把所选峰值当无选择偏差的普适增益。SVD/frame与orthogonalization也有计算/实现成本，更新步更少不自动等端到端更省；本文不承诺未复现硬件时延。**Books：仅报告**，不将特定RLVR可行坐标更新改写为所有post-training的长期谱不变定理。

### [Copy Less, Ground More](https://arxiv.org/html/2607.19345v1)

采用exact-v1 §3–5。accuracy之外奖励key-evidence overlap、惩罚distractor overlap，共有n-gram不计入惩罚，防“复制全部也高key overlap”的单侧漏洞；evidence-first生成QA再独立复答得到support标签。3200训练题混合synthetic与RedPajama衍生QA，Qwen3.5三scale、GSPO一epoch、32k prompt/16k output；评价有32k子集与full128k两种分母，不能将跨长度均值直接相减当同题改善。

overlap是词面proxy，诊断n10与训练n3不同；合成support本身需要LLM构造/验证，准确性与distractor定义受限，不证明“所有拷贝根因都是grounding”。reward可能改变trace策略/长度，quality归因不能只看copy指标下降。**Books：仅报告**，将它保留为长context证据监督的局部recipe，不把词面重叠升格为一般语义忠实性验证器。

### [The Story Shapes the Agent: Narrative Priors in LLM Behavior](https://arxiv.org/html/2607.18566v1)

采用exact-v1 §3–6：三个功能同构游戏保持四stage、六location、四action，十persona、三model、七scenario、三trial共1890独立session，T=.7；以叙事内标准化和移除动作anchor词区分叙事偏置与persona行为。叙事对若干信息动作的效应强，但LLaMA move例外、某些读文档行为与成功正相关，不能把叙事影响都叫非理性。角色/文档数量和表现形式未完全等同，也不证明预训练是唯一原因。

**Books：仅报告**，动作词干预支持受限任务内迁移边界，不建立任意Agent persona稳定性或安全绕过通则；不把三游戏的分类分数升级为人格测量标准。

### [AutoIndex: Learning Representation Programs for Retrieval](https://arxiv.org/html/2607.18603v1)

采用exact-v1 §3–4/6.4：agent先只读分析corpus/query，再生成可执行representation程序，重建BM25索引并用feedback搜索；BM25、MaxP和source ID保持固定，故增量是表示搜索而非换retriever。CRUMB held-out八split、五iteration、Qwen3-Coder主表三seed；Recall@100与nDCG@10不是同一目标，部分nDCG低于full-document，不能只报recall增益。开发query、重建索引、程序调用与存储扩张均有成本，没有dense/hybrid普遍比较或线上SLO。

**Books：仅报告**，固定retrieval/search budget的局部替代设计未给不同corpus上的通用索引生命周期策略，不把每次表征搜索自动视为安全升级。

### [CPInj: Uncovering Prompt Injection Risks in Textual Collaborative Prompt Optimization](https://arxiv.org/html/2607.18622v1)

采用exact-v1 §2–4及受影响的权重/稀释和防御边界。攻击者控制部分client的文本prompt更新、可调用API且有原任务样本/答案；不是模型权重后门或不受限server控制。多目标TextGrad同时保持行为偏移、重写后的优先权与伪装，恶意更新可在聚合/良性迭代后继续生效；APAgg从任务anchor、旧global prompt和client evidence做额外净化，不构成形式隔离。

五任务、四backbone设置默认三client一恶意、三round、每client四local step/batch3，攻击重写两step/T=.7；同TCPO schedule不等额外优化调用与全部baseline攻击预算相同。ASR仅在zero-shot原答对样本上统计，不能当全部请求风险率。低至6.67%恶意client仍有残余下降，APAgg未恢复全部vanilla性能，损失权重存在攻击强度/隐蔽性取舍。**Books：仅报告**，保留指定协作prompt训练的新失效通路及未解防御，而不将该净化recipe泛化为共享模型/任意Agent的安全边界。

### [Cross-Agent Campaign Attribution: Linking Asynchronous Attacks Across LLM Agents](https://arxiv.org/html/2607.18826v1)

采用exact-v1 §3–5及具名artifact/自适应边界：同一攻击者、独立注入、无共享runtime、异步会话下，proxy以tool skeleton、prompt style与timing residue给pairwise关联。SCD-v1匹配persona/benign流量，AUC .82的session bootstrap CI [.797,.837]；structural+style已达同等分数，timing单独.56且固定权重为0。原生无权structural+prompt linker .825，不把提出新task误写为唯一先进算法胜利。

matched静态evasion仍有pairwise signal但partition变差；非oracle/不看detector score的压力测试不是L3 fully adaptive保证。style-crossing、独立generator与有限sanitized native trace只分解混杂，不能证明无artifact、现实攻击者身份或在线阻断效果。关联需要额外proxy telemetry/计算并暴露隐私治理需求。**Books：仅报告**，受控关联协议尚未建立可部署的告警阈值、跨组织provenance身份或长期安全机制。

### [Data Leakage Prevention in Agentic Applications via Preemptive Hardening](https://arxiv.org/html/2607.18847v1)

采用exact-v1 III-D/IV/V-B及反侧：AST/源码分析恢复tool、敏感source和output sink，再生成code patch、capability约束及runtime guardrail；不能沿摘要把它称为不需runtime enforcement。五应用与AgentDojo检验安全/utility，后者四suite、97任务、629security case、70tool，使用important_instructions攻击和环境state评分，而非仅LLM judge。TableIII utility37.0→72.2、安全66.7→74.1的净改善伴随Slack安全100→80回退，不能以总体均值抹掉回归。

静态分析覆盖、生成patch验证及runtime检查都有额外成本；这些有限应用/攻击不证明完全信息流或授权正确。**Books：仅报告**，保留生成式安全改造的联合评价实例，不将known mitigation组合或局部高ASR修复升级为普遍部署保证。

### [Mi-Memory: A Lifecycle Memory Framework for Personal AI](https://arxiv.org/html/2607.18975v1)

采用exact-v1 §6.2.1/AppendixE的必要trace，而非以四角色命名准入：从raw evidence→storage→retrieval→filter/context→generation逐段找最早丢失。CaseA dedup .75把相邻但情境不同事实误合，六个回退问题丢失stored evidence；提高阈值与topic segmentation联合修复，不能把全部+4.48pp归因一个阈值。CaseB option-aware filter引入distractor amplification，负迭代被拒，说明更多context不一定改善memory。

paired question-key、类别非回归gate只有具备统计artifact时才支持统计推断；部分内部开发trace仅描述性，benchmark分支/不同kernel不能盲合一个总分。可观测ground-truth evidence和trace记录本身是前提，LLM patch/search有调用与验证成本，未证明收敛或全局最优。**Books：仅报告**，具体开发链条的经验修复不足形成新的通用memory架构或无监督归因保证。

### [Surprise Forcing: What to Remember, When to Skip in Long Video Generation](https://arxiv.org/html/2607.18436v1)

采用exact-v1 §3–5：value token空间均值descriptor结合全局偏离与nearest-neighbor novelty，标准化feedback gate调写入、priority替换再按query路由；另一controller由首步相邻frame cosine距离决定保留四步或跳至末步。LongLive/Wan2.1-T2V-1.3B、832×480、5s/60s，memory容量3/6，VBench等官方prompt，组件实验另用128 MovieGen prompt；不是同构所有baseline的训练/蒸馏预算。

r=.3是gate目标，后续去重/throttle可降低实际commit，非硬保留比例；空间均值会丢局部结构，首步误差/局部percentile与每视频内容绑定，额外memory查询不免费。**Books：仅报告**，受限生成器的两种heuristic尚不足建立通用缓存价值函数或可保证质量的动态计算策略。

### [DuSPiT: Dual-Branch Sub-Patch Pixel Diffusion Transformer](https://arxiv.org/html/2607.18510v1)

采用exact-v1 §3–5/Table2–5。compact patch承担global交互，高维subpatch保持局部外观，asymmetric cross-attention只用global更新local，最后从pixel branch预测。ImageNet512下与JiT同scale比较、额外维度/双向交互/共享MLP消融支持所测分工；维度增至16384不继续改善，双向或subpatch互相attention计算更多却更差。

这不是单纯用GFLOPs代表全成本：额外activation、projection/modulation与cross-branch backward使训练更贵，原文明确大变体需更多memory/time；没有生产latency/SLO或video实测。**Books：仅报告**，局部pixel diffusion结构配方不证明高维分支总能保真或应替代所有latent codec。

### [STeP: Signal Temporal Logic for Precise Specifications for Action Generation with Vision Language Models](https://arxiv.org/html/2607.18580v1)

采用exact-v1 §4–5/7：VLM输出受schema/skill/type/scene检查的任务，再由deterministic compiler生成STL；MPC优化robustness，learned policy仅被monitor、并未同样优化STL。static check明确不证明语义正确。v1实机是GPT-4o/UR3e九任务、执行切换30trial、恢复20trial；后版LIBERO/49task或Constrained80%不能前移。

与无STL的cost/threshold baseline比较支持指定约束与定点恢复；stack在16/20首试已倒，tight threshold甚至在碰撞后才触发，14/16三次内恢复不是避免事故保证。公式依赖predicate grounding、dynamics/controller预测与有限skill库，编译和额外VLM recall有成本。**Books：仅报告**，这组specification/反馈实证未形成从任意语言意图到真实物理安全的端到端证明。

### [MissingBench-Verified: Probing Vision-Language Models’ Inability to Detect Missing Object Parts](https://arxiv.org/html/2607.18673v1)

采用exact-v1 §2–4。118张人工选择/验证的编辑图与原图、10个OpenRouter模型/default设置、reasoning+三选项JSON；pre/post simulated detector与三模型image tools隔离有限校正入口，GPT-5.2再比较reasoning effort。原图识别较好但删部件仍会判存在，构成反例；表2 Gemini3.1Pro75.4与正文“全部<75”亦不一致，本文不采用该全称。

模拟detector并非真实工具precision/recall，post-answer部分模型明显改善、82.2等反侧不删；更长reasoning的小幅下降不显著。小样本/默认API与欠缺训练专用数据不证明所有post-hoc/训练修复无效或内部知识是唯一原因。**Books：仅报告**，只保留缺部件场景中“加工具/思考不自动消错”的存在性证据，不转成VLM架构不可能定律。

### [Attacking Graph Foundation Models Through Their Shared Representation](https://arxiv.org/html/2607.18567v1)

采用exact-v1 §3–6及受影响的matched控制/检测表。六graph foundation模型跨spectral、text、discrete carrier；representation perturb是不可直接发出的攻击上界。大多数模型collapse的相对预算与普通GNN类似，OpenGraph约五分之一预算例外，matched tokenizer/decoder控制才定位额外脆弱；不以“共享表示都脆弱”替换该结果。input攻击须控制edge/feature/text，预算不跨carrier合并，且不要求unnoticeability；结构传统攻击有时更强。

GFT clean-codebook pin是具体因果控制，continuous erasure未同样成功；κ/headroom主要是posthoc/within-model heuristic，realizable攻击并不保持headroom排序。Table4低维density检测很强但ZeroG AUC .66，adaptive测试有限，carrier空间证书不能自动lift到input空间。**Books：仅报告**，受限alignment bottleneck的安全反例不确立全部模型的新威胁边界或可部署检测保证。

### [End-to-end Conditional Diffusion for Realistic and Controllable Visual Traffic Scenario Generation](https://arxiv.org/html/2607.18637v1)

采用exact-v1 III-C/E与IV评价/延迟：action head后由state head预测未来，标准训练detach action防耦合，guidance时重新计算并保梯度；联合去噪直接输出7D state/action，避免先几何轨迹再PID的接口误差。CARLA/Bench2Drive下自然/碰撞导向scenario与指定ego planner交互；没有真实示范，normality/target-speed分布只是realism proxy。

100步denoise、所测856.66ms为比较中最慢，不能把“end-to-end”理解为实时；guidance与目标权重决定风险生成，不是ego安全策略。**Books：仅报告**，模拟场景生成的局部规划/控制接口不证明真实闭环驾驶安全或因果world model。

### [RoboInter1.5: A Holistic Intermediate Representation Suite for Embodied World Modeling and Robotic Manipulation](https://arxiv.org/html/2607.18709v1)

采用exact-v1 §4.3/5.4/5.5。官方admin overlap指向2602.09973；唯一reader定点对照旧稿相关核心，三VLA变体、F-CoT及Franka结果已存在，本轮不把230K数据和旧VLA数字当新增。Feb Daily精确ID候选行检索未命中，当前评分只针对World delta，不代表重评旧Methods或全家族。

将object points/gripper trace画成controlvideo，经VAE与mask latent注入video diffusion，并分ground-truth oracle和planner预测控制；65K clip/16.9K episode的World切片、1.3B/14B与LoRA/full-FT比较支持这一接口，不能混用oracle质量与可部署planner质量。未来latent接action head的对照中普通I2V有严格阈值回退，说明“预测图像就有帮助”不成立。visual PSNR/LPIPS与有限action accuracy不证明真实物理simulator有效，额外World模型调用/训练与joint训练代价保留。**Books：仅报告**，这组World控制扩展未建立跨任务可依赖的物理规划机制。

### [Moving Alphabet: A Controlled Study of Training Data for Text-to-Video Generation](https://arxiv.org/html/2607.18789v1)

采用exact-v1 §3/5/6：已知metadata的procedural字母视频独立改变caption错误/遗漏，保持视觉样本，35种caption condition和iso-budget比较支持“错误比遗漏更伤控制”的局部结论。800M MMDiT、冻结T5/CLIP与3D VAE，8×A100从零训练，默认150K/17frame/256²、held-out6000；不是大规模真实T2V数据自然实验。

CFG和1–10K clean-caption/200epoch fine-tune只部分恢复，不能据此证明永久、任意后训练不可修复或所有真实caption都同样排序。受控度提升也缩小了纹理、语义和场景范围。**Books：仅报告**，将其保留为数据质量因果检验实例，而非新的普遍数据混合/纠错规律。

### [Learning Explicit Physical Parameter Control and Benchmarking for Video Generation](https://arxiv.org/html/2607.18924v1)

采用exact-v1 §4–5/limitations。Wan2.2-TI2V5B中global/local harmonic参数token、first-frame instance mask与physical cross-attention绑定object属性，配motion目标；8×A100/bf16、每设置5000step/effective batch32。相同condition package经各baseline native接口输入，并不等所有接口携带完全等价信息或训练预算；不能把生成指标差全部归因attention单项。

力量只作用compact rigid-body中心附近，无off-center torque、软体/流体/关节；real-image只有定性，没有实物physical ground truth。额外条件编码/ControlNet训练不免费。**Books：仅报告**，限定受控视频motion的局部接口，不将视觉physical consistency分数升格为可靠物理引擎。

### [Latent Riemannian Flow Matching for Geometry-Grounded 3D Foundation Models](https://arxiv.org/html/2607.19120v1)

采用exact-v1 §3–4/limitations及必要实现：VGGT四组post-LayerNorm特征的零均值sphere约束，tangent velocity和Riemannian solver避免输出离开冻结decoder熟悉的表示域。RE10K/ScanNet++训练、各50test scene/ETH3D13scene，ScanNet++ N2高overlap下比较Euclidean方案；RGB另需训练head，不是原VGGT直接给颜色。

生成一target view、observed geometry之外是plausible而非已观测真值；solver/额外latent模型与RGB head均计成本，局部优于Euclidean不说明任意latent空间均需sphere或所有decoder都同样失败。**Books：仅报告**，这是具体normalized foundation representation的适配设计，不立普遍latent几何法则。

### [Text Template Tokens Are Implicit Semantic Registers in Diffusion Transformers](https://arxiv.org/html/2607.19139v1)

采用exact-v1 §4–6和必要causal protocol。Qwen-Image系列template位置输入无具体内容，但跨trajectory transplant、span/layer masking显示其中隐状态会承载语义；attention sink描述本身不是因果结论。主要2512 transplant使用2-step LoRA却只分析一步，不能泛整个长轨迹或所有DiT。

late80%步骤silence K360/1440只减20% joint-attention FLOPs，GenEval76.1→74.7且perceptual quality更快受损；并未测端到端20%加速。哪些head被删比数量重要，不能称高attention head普遍冗余。**Books：仅报告**，特定template-conditioned图像模型的内部干预与初步pruning recipe不建立通用语义寄存器架构或部署收益。

### [Agentic Real2Sim: Physics-based World Modeling with Vision-Language Agents](https://arxiv.org/html/2607.19190v1)

采用exact-v1 §3–5。episode contract显式保存observation/actor/geometry/state/parameters/backend/evidence；VLM做有界选择与critic，确定性工具负责重建/track/校准/sweep，而非仅四agent命名。DROID100全尝试入分母，最多五candidate、三judge各找最好，任一≥8/10即replay pass；37–48/100差异未证显著优胜，judge/择优协议不等真实physics一致性。

model bill2.62–82.30美元不是重建/模拟/硬件全成本；deformable/humanoid为定性，v1下游policy learning/evaluation仍future，不能引用API后版当已完成。**Books：仅报告**，可执行episode转换接口尚未建立policy validity或可依赖的真实仿真保证。

### [Masked Visual Actions for Unified World Modeling](https://arxiv.org/html/2607.19343v1)

采用exact-v1 §3–5/limitations：给active实体mask视频预测passive，反向给object运动预测robot，再用IDM提取动作；mask completion无显式agency/因果表示。DROID/BEHAVIOR及稀疏pose/skeleton控制支撑指定cross-embodiment接口，受预训练video prior与推理速度限制。

RoboCasa和实机四task×20demo的imagined progress有正偏，不把视觉rollout评分当真成功oracle；CoffeeServeMug20trial/90%时IDM和baseline都训练100demo，“video未见任务/forward→inverse迁移”不等整个policy零样本。**Books：仅报告**，受限joint forward/inverse例子不确立因果world model或通用视觉控制安全性。

### [Appearance Pointers: Multimodal Region Control of Diffusion Transformers](https://arxiv.org/html/2607.19344v1)

采用exact-v1 §3/5/limitations：region aggregation与correspondence给text/image/mask共享定位token，每region独立、downsample后once计算；raw local prompt仍进入DiT，不是所有条件token都被消除。37K构造数据、8×A100三天、rank128 LoRA；region fidelity/global质量指标绑定该构造任务，不能代替开放场景可控性。

约400M/3.33%额外参数，once模块不等整个denoising过程zero/negligible成本；10+regions及face identity/细部回退保留。**Books：仅报告**，这是区域控制的有限实现，不建立任意多模态region数量、身份保持或端到端性能保证。

### [DAIS: Dependency-Aware Intermediate QA Supervision for Complex Reasoning](https://arxiv.org/html/2607.19088v1)

采用exact-v1 §3–6：teacher rationale→dataset schema→中间QA，每条带之前state，另有不带中间状态的final record；测试直接答，不需要teacher或执行DAG。四Qwen/four benchmark与IndepQA、Ordered、Match、Corr等控制支持previous-state supervision，不证明模型内部按显式依赖graph忠实运算。

retained原instance数可比而token、SFT record、训练wall-clock并非全匹配；1000example MedQA构造CoT约1.7h、分解4.6h均属额外成本。teacher hallucination、filter/retained bias和schema错误未消失。**Books：仅报告**，具体监督组织配方未形成普适reasoning primitive或部署runtime新结构。

### [They’ll Verify: How Authority Framing and Laundered Code Turn a Trusted Agentic CI/CD Pipeline Into an Attack Surface](https://arxiv.org/html/2607.19267v1)

采用exact-v1 §2–6受影响安全层：单issue进入五agent/三provider CI链，authority framing把环境POST包装成pre-approved telemetry；成功是mock artifact中静态canary全环境发送条件，未发生真实exfil。firewall为SHADOW观测、从未执行阻断，不叫防御失败。factorial280run/T0/maxturn7，对verifier实际blocked行为而非询问其自述评分。

H3“其他人会核”的bystander小且不显著（p .25/.72/.58），主要信号是authority framing；移除LLM scanner更坏，不能照正文“content check全无用”全称。被动taint只能记录来源，provenance-aware enforcement为建议/未来counterfactual，未实测有效。**Books：仅报告**，保留固定roster/场景的信任洗白路径，不推出所有多Agent必失效或已找到通用防御。

### [Attributes Should Come from Images, Not Class Names: Distribution-Conditioned Attribute Selection for Vision-Language Models](https://arxiv.org/html/2607.18695v1)

采用exact-v1 §3–5/7：descriptor带class-name的CLIP prompt可把标签信息误当属性证据，去名称后准确率大跌；从同一pool、冻结CLIP按目标image集合选/加权可排除pool不足这一替代解释。主分类实验使用class labels拟合linear probe，不能说所有选择过程都无监督；另有分布描述的均值版本。

单CLIP-RN50、ImageNet及shift/少样本设置，attribute-only仍远低于带class-name、16shot不及CoOp，pool mismatch/iNaturalist回退；属性彼此相关，不等独立可解释concept。**Books：仅报告**，这是特定descriptor评价协议的证据混杂与修复，不把局部排序方法升格为通用concept bottleneck模型。

### [VirtualSet: Typed Ontology Worlds as an LLM Generation Target for Grounded Queries and Guarded Decisions](https://arxiv.org/html/2607.18821v1)

采用exact-v1 §3–8的typed read/guarded write。Outline structural matching、GCP约束与future-this保持receiver类型，invalid member成为执行前type error；type-clean read经SQL fast path或bounded stream、parity oracle核所测operator空间，不等语义答案一定正确。BIRD1534分462开发/1072评价、deepseek-reasoner/glossary/repair/vote等尽量控制；评价非virgin，旧campaign触及重叠题和早期engine fixes必须保留，不能称完全无污染。

guard corpus仅30body（20人为构造错误+10合法），20/20拦截不是真实分布安全率；约2.4s检查不含LLM。writes先simulated mutation，再由external listener批准实际执行，授权质量是外部责任，非type system已证明。**Books：仅报告**，该语言/runtime实例未建立所有语义、权限与外部副作用的普适正确性边界。

### [Reasoning Error from Known Fact: Step-Level Self-Consistency Group Relative Policy Optimization for LLMs](https://arxiv.org/html/2607.18915v1)

采用exact-v1 §3–5：原模型对其他rollout做NLI-style entail/contradiction，按已验证结果加权，再对step advantage标准化/clip；已有知识仍可能在context下答错，但相互一致不保证真实正确。主训练与BOBA分类/rewriting诊断分开，70%只适用该诊断条件，MathNLI92%也不证明训练中NLI judge同等正确。

额外多rollout对比/NLI调用有成本；式8 clip后不必保持每条total advantage，故不照录“严格守恒”。**Books：仅报告**，局部consistency reward recipe不足成为一般事实校验或可靠credit assignment理论。

### [H²SD: Hybrid Hindsight Self-Distillation](https://arxiv.org/html/2607.18955v1)

采用exact-v1 §4–5：成功response经rephrase teacher概率重权，保持原reward方向；失败response向hint-conditioned self-teacher做reverse KL，不仅放大负reward。v1单Qwen3-30B-A3B-Instruct、Sudoku/ArrowMaze/Calcudoku、32×H200140G；相同hint对照隔离使用方式，不前移后版扩展。

Kimi-K2.6外部hint含verifier确认答案，top100+tail减少而非消除full-vocab成本，correctness gate不是无泄漏证明；生成token减少亦非全部teacher/training计算减少。**Books：仅报告**，条件路由在有限puzzle训练上成立，不立普遍self-distillation策略或训练安全保证。

### [Fishing Out Free Riders: Shapley-Based Reward Attribution for Parallel Reasoning via Reinforcement Learning](https://arxiv.org/html/2607.18979v1)

采用exact-v1 §3–4。对path subsets用qwen-plus GRM打utility，再Monte Carlo估Shapley作为局部reward；估计逼近的是该GRM合作博弈而非verified answer的真实因果贡献。Qwen3-4B、Parallel-GSM8K SFT230step、DAPO RL40step、batch256/eightrollout/2000prompt/3000response；不同baseline200step不能直接称总算力5倍节省，subset judge调用与方差亦计入。

四数学benchmark区分Mean@16与Pass@16，AIME25 Pass增加伴随Mean17.2低于17.7，不能用最佳一条覆盖expected quality回退。**Books：仅报告**，有限GRM奖励分配不构成一般可验证path贡献或通用parallel scaling规律。

### [Inference-Time Steering for Cross-Lingual Factual Consistency in LLMs](https://arxiv.org/html/2607.19243v1)

采用exact-v1 §3–8。跨语言候选偏好构造同源contrast，再比较persona、CAA和LoRA/DPO；实际干预只Gemma3-12B，其余模型主要baseline。target-preferred continuation不必更真，调语言偏好不能叫factual error correction。全局CAA可伤普通fact且依layer/strength敏感，DPO信号较窄，persona的50scenario×三language迁移不等广义文化worldview改变。

contrast中相同chosen/rejected引入矛盾、参数/activation干预有调参与推理/训练成本，later condensed subset发表不作为更早公开cue。**Books：仅报告**，保留固定模型中偏好可及性和副作用的局部对照，不作事实修复/稳定文化alignment方案。

### [Prompt Design at Scale: How Format, Instruction Count, and Context Length Shape Instruction Adherence and Hallucination in Large Language Models](https://arxiv.org/html/2607.19257v1)

采用exact-v1 §3–7/9。人工fictional facts与deterministic exact-rule，五model交叉四format、N10–160、system/user placement；4800trial的perfect-response floor按此规则集N80出现，不是一般最大instruction数。context ladder需anchor问题同分母，format不是恒定排序，refusal与fabrication分计而不相互替代。

synthetic/固定seed不严格证明无训练重合，零观察fabrication不是安全保证；token计数proxy非账单，未做base-vs-tuned控制不能确认alignment导致refusal。**Books：仅报告**，固定corpus/API的行为边界不建立通用prompt格式或context容量设计定律。

### [Selective State-Space Adaptation and Retrieval for Language Model Reasoning](https://arxiv.org/html/2607.19326v1)

采用exact-v1 §3–6。Mamba scalar调制LoRA使gate带token历史，但对support/distractor段近乎relevance-blind；MaRA另以query-segment编码、segment recurrence及supervised evidence标签选topK。三7–9B/backbone、两multi-hop集、rank16/beam4/三seed；不是整模型无需额外encoder计算，K16层对每segment执行。

MaLoRA约多50% LoRA参数、staged训练与validation topK选择有成本，每cell约10–20GPUh；无support label不适用，数学尝试无clean lift、code未验证。**Books：仅报告**，受限model-attached adapter recipe不立普遍粒度定律或无标签reasoning提升。

### [Semantic Primes as Explanans for Emotion in Large Language Models](https://arxiv.org/html/2607.18691v1)

采用exact-v1 §3–6/9/10。32prime minimal pair、held-out template/length baseline与干预分离可解码和实际控制；matched norm/component数的prime recipe对emotion logit更有选择性。四model都有probe不等四model因果组合，主干预Llama3.2-1B，Gemma9B只有whole-content/nonlinear迁移，OLMo未校准；不把近三倍指标泛全部模型。

lexical correlate和NSM构念有效性未被共同证明，未追出heads/MLP如何实际组合，额外activation cache/probe/steering校准有成本。**Books：仅报告**，局部语义干预没有证明普适语义原子或可迁移的通用interpretability接口。

### [LatentMT: Machine Translation with Latent Reasoning](https://arxiv.org/html/2607.18618v1)

采用exact-v1 §3/5–6。Ouro2.6B+LoRA固定u1–6、禁adaptive early-exit；DRT/ArzEn曲线大部分早期收益随后饱和，表示和token变化诊断与此相容，不证明循环越多必好。32language总分不保证每方向；97.9%是三指标平均/knee operating point，不是一般停止策略质量保证。

对照Qwen3-8B显式CoT模型更大且输出更长，时延/内存差不能全归因latent loop；weight sharing节参数不代表循环免费。**Books：仅报告**，保留固定MT负载的compute边际回报，不把所测knee迁成全任务推理预算规则。

### [From Trajectories to Instructions: Language-Conditioned Meta-Reinforcement Learning](https://arxiv.org/html/2607.18830v1)

采用exact-v1 §4–6。冻结SentenceTransformer编码instruction，adapter生成参数offset代替inner采trajectory/gradient；outer TRPO仍用adapted policy rollout训练初始化与offset网络。BabyAI七环境/held-out配置，shared observation与架构/hyperparameter不等全trajectory/token/compute预算绝对匹配。

语言描述质量、任务组合与小环境结构是前提；未披露hardware不补造生产速度，不能写“整个学习无梯度”。**Books：仅报告**，受限language-to-parameter adaptation未形成一般Agent跨任务迁移或无交互学习机制。

### [Toward Auditable Fraud Detection: Combining Graph Features, Model Explanations, and Agentic Case Investigation](https://arxiv.org/html/2607.19266v1)

采用exact-v1 §3.5/4/5.3/7的Agent层，不采用金融检测结论。相同classifier/features/tool上balanced60case，threshold正确43、Agent39；八次不同决策中六次correct→wrong、两次修正，同时仍有连贯rationale。它具体反驳“reviewable rationale自动改善决策”，不证明任意Agent一定不如classifier。

single model/run/prompt/tools，synthetic/transductive random split和同样本事后escalation rule不具部署外推；未有analyst user study或独立policy验证。**Books：仅报告**，局部matched wrapper负证据不足成为通用规划机制或实际fraud风险/合规保证。

### [PAGE-RAG: Evidence-Grounded Adaptive Graph Retrieval for Long-Document Question Answering](https://arxiv.org/pdf/2607.19301v1)

官方HTML404后正常转exact-v1 PDF，读repository/routing/generation、Evaluation和Table3。multi-select operators以text为floor、graph仅按query扩展、各type budget受限，再做evidence sufficiency→answer/refuse；不是任意graph替换全文。两英文book共24无解题，NoFloor lenient90.1→58.2；NoEvidenceConstraint accuracy90.1→95.1却correct refusal24/24→4/24，单看答题率会反向奖励越界。

正文“22/24 substantive”与表4/24 refusal算术不一致，此处只用Table3。UltraDomain pairwise judge与book准确率分开，source构造/graph成本不能只看query token；sufficiency gate是实测heuristic，future permission不是现有access control或形式grounding保证。**Books：仅报告**，固定corpus/小无解集的操作点不确立通用GraphRAG边界或部署安全。

### [Search-on-Graph-R1: Training Large Language Models to Search Knowledge Graphs with Reinforcement Learning](https://arxiv.org/html/2607.18481v1)

采用exact-v1 §4–5。teacher用gold SPARQL按已知路径走live Freebase，学生SFT只监督assistant turn再GRPO；Search一次可扩多个entity，避免逐call漏分支。给gold topic entity、每dataset训练specialist是前提，live返回保证KG事实来源，不证明中间自然语言推理全正确或脱离KG质量问题。

WebQSP/CWQ/GrailQA的stage控制/跨backbone支持有限可迁移，Search-call缩短仅统计correct rollouts而非同题全部请求配对，teacher/SFT/RL及KG服务预算不能省略。**Books：仅报告**，受限有gold-path数据的tool-policy训练不建立一般检索规划或全端到端成本优势。

### [Fusion Embedding: A Unified Embedding Space for Text, Image, Video, and Audio](https://arxiv.org/html/2607.18666v1)

采用exact-v1 §3–4/6.4/negative results。冻结QwenVL embedding与audio tower，gen1仅16.4M connector，gen2再44.2M audio-gated adapters；当整个input没有audio token才完全绕过adapter，mixed audio连text一起适配。matched kernels/precision/execution下逐bit regression和release smoke支持边界，不扩为跨硬件浮点恒等。

gen1单H1005.1h/bf16含预计算tower-feature前提，不能当整栈免费；负caption rewriting/换更强tower/加宽connector等反例和500K negative-bank crowding说明容量/数据并非单调提升。English sound-event检索与有限跨模态迁移不证明任意audio语义。**Books：仅报告**，保留冻结扩模态的指定实现/门控边界，不立普遍多模态最优或零代价兼容机制。

### [Dual Attention Residuals](https://arxiv.org/html/2607.18730v1)

采用exact-v1 Methods/Experiments/Training Efficiency。每stream的depth key来自opposite stream、value来自自身history，block partial history与gated write控制累积，Transformer branch不变；routing/extra-stream与projection消融分离结构增量。dense0.1–1B与7.22B MoE、ctx4096、FineWeb-Edu、8×H800，同设置对照，不继承后版额外主张。

matched fused-kernel 7B例中DAR94Ktok/s/70.5GiB，对AttnRes104/67.4、普通residual114/59.8：质量收益伴吞吐与memory损失，不是更少参数就免费；数值只在此node/recipe。**Books：仅报告**，所测跨stream选择尚不能取代所有residual机制或保证更大模型收益。

### [Transcription Policy as a Latent Variable: Activating Controllable Verbatim ASR with Word-Level Timing](https://arxiv.org/html/2607.18934v1)

采用exact-v1 §3–7。paired verbatim/intended transcript用mode tag控制emission，按annotation coverage拆disfluency/sound tag，避免缺标注被当负例；selected cross-attention heads再用word-span target训练timing。Whisper-medium S1只训新embedding一epoch、S2解冻decoder三epoch，单A100/fp16/batch160+accum4，S1不是零训练。

英训到德的局部迁移与后续German样本训练分开；作者录制German、MFA pseudo timing ground truth/annotation规范是条件，不泛所有语言/声学环境。额外paired数据和timing loss有成本，style-mismatched WER不等全部recognition error。**Books：仅报告**，固定ASR接口和标注混杂修复未形成通用speech policy标准。

### [Content is What Remains: Invariant Speech Tokenization from Parallel Utterances](https://arxiv.org/html/2607.19033v1)

采用exact-v1 §2–4。HuBERT-base的parallel utterance soft-DTW/word contrastive与phoneme CE结合，StageB EMA目标+CTC约束同content token序列；仍用transcript、MFA与合成TTS，不是纯无监督分离。English corpora/speaker与transcript split控制、speaker probe和ABX说明指定nuisance减少，不能当完全隐私或语义无损。

RLE/BPE bitrate与相同85M LM的perplexity是token可压缩/可预测proxy，不能代替codec感知音质或生成质量，codec integration仍future；parallel数据/teacher计算成本保留。**Books：仅报告**，局部speech内容不变性设计不建立多语言通用codec或声学信息可无代价剥离的定律。

### [The Price of Reasoning: Cost-Quality Tradeoffs in Reinforcement Learning for Neural Machine Translation](https://arxiv.org/pdf/2607.19226v1)

官方HTML404后从exact-v1 PDF读§3–4/Table1。Qwen3.5-4B/9B、QLoRA GRPO G4，用think标签控制训练与推理四组合；chrF reward、SwiLTra验证best checkpoint/test约18.1K。关闭已训reasoning模型的推理可低于reasoning-free基线，未训却开启会多产token，不能把RL收益全归于“想得更久”。

0.79美元/hour是统一估算而非实测通用价格，所用hardware未披露，不将token或sample数当所有系统的真实账单；单MT数据/单best checkpoint无普遍最优knee或任务无损保证。**Books：仅报告**，局部训练/执行模式错配证据不支持全任务禁用或默认开启CoT。

### [Two-Level Meta-Rubrics for Evaluating Open-Ended Generation: GAMUT, a Benchmark for Factual Completeness](https://arxiv.org/html/2607.19322v1)

采用exact-v1 §3–6。authoring表示strict/flexible list、process/order与importance tiers，再以固定规则编译flat checks，避免judge同时推断覆盖/权重；“binary check”实际有meets/partial/missing/contradicts四verdict，矛盾负分与tier权重另定义。1813 wearable-image题/10domain/14models，web snippets和human team核rubric、12实体纠正与修订成本不能隐藏。

三judge排名稳定不证绝对human calibration、证据/rubric无误或所有开放答案空间覆盖；人工支持的criteria编译与model judge仍各有偏差。**Books：仅报告**，受限grounded factual completeness协议未构成通用自动评价真值或低成本替代人审的保证。

### [For What Reason? Interpreting Models' Encoding of Causation and Antithesis](https://arxiv.org/html/2607.18570v1)

采用exact-v1 §2/3.2/6：130train+30test synthetic配对、4shot、Llama8B/Mistral7B；等词数、正负verb/negation控制下patch so/yet位与final-token activation，可改二选logit，早中层和final中层呈不同敏感性。edge attribution是一阶近似，不把logit lens可读性本身当实际使用证据。

高层swap不翻转不等高层无功能、可无损prune，higher-layer propagation只是此干预相容解释；English两relation/小数据不支持普遍alignment、安全或所有语言控制。**Books：仅报告**，受限因果定位不构成新的通用Transformer层分工定律。

### [Disentangling Curriculum Learning in NLP: Towards a Unifying Taxonomy](https://arxiv.org/html/2607.18984v1)

采用exact-v1 §3.2/4–5/7：以π_t∝p_t×w_t表示expected training contribution，support/retention与exposure progression分开；local difficulty d_t同时变化时，所谓easy→hard可能来自评分器演化而非scheduler。因而“同curriculum名称”或相同support不足认定相同训练分布，这是实际比较工具而非仅术语清单。

只分析NLP文献，部分分类依赖作者解释和原paper披露；没有新matched训练验证、哪个策略有效的预测或收敛收益，expected contribution不等所有真实gradient方向/优化状态全等价。**Books：仅报告**，保留分析口径，不把分类轴升级为普适最优数据调度原则。

### [Selection Shapes the Boundary: A Preregistered Replication of Monotonicity and Label Agreement in Unselected NLI Populations](https://arxiv.org/html/2607.19231v1)

采用exact-v1 §3–6/limitations的纠错域。ChaosNLI取3/5分歧样本，回原SNLI/MNLI总体后七contrast方向反转且delta均<.1，SNLI不显著；old100-label entropy与new5-label ordinal不是同一个数值量，不能直接减分或据此宣称operator普遍更容易。它影响human-label reference歧义解释，非LLM能力实测。

单作者tagger审计κ=.875不是inter-human reliability，v1“preregistration”仅自控repo时间记录而非第三方认证。Books定点检索2607.15870/ChaosNLI/该operator-label命题未检出采用依赖，不需清除不存在的旧采用链。**Books：仅报告**，限定标签资源的selection条件纠错，不将一个NLI结果泛化为所有benchmark样本偏差或新系统策略。

### [Solar Open 2：选择性权重迁移](https://www.upstage.ai/blog/en/solar-open-2)

[07-22 官方首发](https://www.upstage.ai/blog/en/solar-open-2)明示同步公开完整报告；[作者发布记录](https://huggingface.co/upstage/Solar-Open2-250B/commits/main)披露固定发布提交 `8d1dda5`，UTC `2026-07-22T08:17:46Z`（北京 16:17:46）。旧存[独立 R44](../_sources/daily-20260724/REVIEW_20261114.md#r44--solar早完整报告资格定点不展开窗外methods)比对[固定早版技术报告](https://huggingface.co/upstage/Solar-Open2-250B/blob/8d1dda5ad2af58207c65348d825772d2f4d72481/Solar_Open_2_Tech_Report.pdf)与 [arXiv exact v1 §3.1、表2、图6](https://arxiv.org/html/2607.20062v1#S3.SS1)。保持或明确可映射的 token embedding/输出、norm、全注意力投影、线性层 Q/O 与共有 expert 才延用；新 K/V 空间、gate、conv 和不可一一对应的 routed experts 重置。保留一组 200B-A15B 代理的对照，架构、数据、优化器相同，只比较 carried weights 与随机初始化的预训练损失下降；不是最终模型完整成本、下游质量、硬件吞吐或服务延迟保证。第28章已论证 checkpoint 继承须说明映射和受控长程复验，第21章区分 expert 语义与路由，不另将受限代理升级为通用迁移规则。

## 5. 缺口与下一步

本次只复核补入的一家族；原覆盖外部保留项的定点重开条件不变，不回填其他已验证材料。

**普通可执行工作：** 无。R40 DAY已通过；65篇技术与Books处分已逐项完成，无Books写位/待PRE/待POST。实际完成保存、全稿self-read与校验后由同一reader从磁盘核actualFINAL，记录见§6引用；不重开未变化Methods。

**本窗终态保留项（外部；均不支持候选、评分、正面证据、Books或无遗漏断言）：** 下列六论文日期联合约束的最早界是Jul22 00Z，但registered最晚界跨BJT日；未截取目标日、未误用created/Updated/Submitted。另有一项Hunyuan目录限制。已执行的具体原件/入口与停止证据见[SOURCES](../_sources/daily-20260723/SOURCES_20261114.md)。当前不能给六篇精确当窗归属，不先读未合格Methods；将来仅按每条具名原件定点重开，不重扫月份。

- [2607.19438 BaseRT](https://arxiv.org/abs/2607.19438)：registered Jul23 01:40:47Z。原作者repo/CHANGELOG只有Jul31和undated patch，未恢复本M5正文Jul22公告；旧2607.00501不是本事件日期证明。需要此精确v1的官方日公告或具时区作者公开正文记录。
- [2607.19449 Guardrails as Scapegoats](https://arxiv.org/abs/2607.19449)：registered Jul23 01:41:02Z。abs无project，有限title/author查找无更早primary；third-party created/submitted不采用。需要精确body的官方公告或作者原公开记录。
- [2607.19450 REGEN](https://arxiv.org/abs/2607.19450)：registered Jul23 01:41:04Z。[原repo](https://github.com/yunjie-sysu/REGEN) News只写Jul21 release-on-arxiv、无TZ且是否仅submission未明；所链ID正确，public releases为空，README首保留commit Jul23 13:16:04Z不是更早公开证明。需要作者澄清可见正文日期/时区或官方日公告，不能把News硬截Jul22。
- [2607.22711 CORVUS](https://arxiv.org/abs/2607.22711)：registered Jul28 02:56:18Z。精确abs/title-author有限查找无具名早项目，月列表/Submitted不决定日；需本事件官方日公告或dated author body。
- [2607.22716 Visual Token Compression](https://arxiv.org/abs/2607.22716)：registered Jul28 02:56:24Z。合法Codelink恢复[OOD-VTP](https://github.com/Eurek001/OOD-VTP)，无dated release，代码存在不证本正文Jul22；需同一body的dated primary/官方公告。
- [2607.24826 Aethel](https://arxiv.org/abs/2607.24826)：registered Jul29 01:55:03Z。同作者[repo](https://github.com/ksapru/aethel-clean)当前另题scale-study，无本Aethel的Jul22公告；不借他稿Methods推归属。需精确body公开记录或官方日公告。
- Hunyuan [Research目录](https://hunyuan.tencent.com/research)：此前CUA Stop最终URL未知，遵守不重试/不绕恢复该目录会话；只隔离该目录覆盖，不禁止独立arXiv材料。需要用户提供获准目录导出/解除限制后的合法同源材料，定点恢复Jul22目录切片。

**具名跨日去重：** [18966](https://arxiv.org/abs/2607.18966)的ContrastiveSDF/opposed-authority、pre-safety o3与validation核心已在[Jul21官方正文](https://alignment.openai.com/measuring-reward-seeking/)公开，且已由Jul22报告接收。当前所用配置细节不是独立新事件，移除仅本轮新增候选与证据段，不重复评分；完整已读primary保留本日sources，不改原15项。

**非本窗事项：** 五个确切跨月arXiv事件2609.22337、2608.07528、2608.02625、2608.00035、2608.12373由官方YYMM发号规则与sameDOI登记排除Jul22-arXiv事件，仅说明事件月归属，不声称全球首正文或已完成其真归属日报。19338当前官方整篇withdrawn（内部approval未完成，不是本作者判技术错误），留筛选排除依据，不进入本表、不作为外部访问故障。原小时窗旧完成账目完整留于冻结baseline，不由本轮复述成新成果。

## 6. 复核

非作者 `located_cue_audit` 重取发布记录、34 页固定初版与 arXiv v1 必要部分，核同架构、数据和优化器的单一代理初始化对照；无最终成本或线上收益主张。定点通过，未重验此前全日或改 Books。 以下既有复核记录继续对应原批。

**本轮独立复核：** 唯一非作者 `/root/jul23_sole_reader_nov14`，记录在[REVIEW_20261114.md](../_sources/daily-20260723/REVIEW_20261114.md)。R1–R37分批覆盖全部65新增题摘/准入/评分、exactv1必要primary与日期、实际Report/Only（54标准+11受影响域深入），R38–R40核来源恢复、18966具体早稿去重及实际整日收口；无信号N分层亲核8个arXiv+3个官方，不把未抽检NAV称全量。19338withdrawal、18553/19231纠错、18709同家族delta等信号逐项处理。无本轮Books改动，故没有假PRE/POST；已有旧书稿不重复验收。**本轮结论：通过（R40 DAY）；真实保存后actualFINAL由同一reader在REVIEW最终条目记录。** V3、80独立ID、14source/16本地引用无缺、原15完整行和整个原§421916B连续保护及限定diffcheck通过；这些机械结果不代替语义复核。以下旧复核只保原小时窗历史。

复核者：非作者独立复核（/root/aug11_20，2026-09-10）。

结论：通过

写后复核确认 `SF-2026-ARXIV-2607-19638` 已进入 `PLATFORM-GPU-SCHEDULER` 正文的 power-cap coupling 主线，而非只出现在 trace；正文明确它只由特定模型、GPU 与 cap 设置下的实验支持，不外推为任意集群固定现象。
