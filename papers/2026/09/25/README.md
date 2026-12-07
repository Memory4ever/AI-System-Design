# Daily Research — 2026-09-25

**规范：** V3
**窗口：** 2026-09-24T09:00:00+08:00 ～ 2026-09-25T09:00:00+08:00
**窗口说明：** 用户授权只补既有报告遗漏；保留原滚动窗、原候选日期、评分、URL 与有效证据。新增材料按前一完整北京时间自然日归档，不改旧归属。
**补充窗口：** 2026-09-24 ～ 2026-09-24
**冻结候选日期：** [补查前原档案](../_sources/daily-20260925/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T23:40:31+08:00

## 1. 结论

**自然日增量。** 补查收录 **19 个新候选家族**（17 篇论文、2 个真实软件发布），另处理 2 个既有家族的重要修订，本窗共 21 个处理家族，与原 30 项分账。必要审阅后，2 项落入原 Books owner（GRPO 的组排序与回答内信用分配、近似 KV 的活动状态与对外文本身份），3 项已有实质覆盖、16 项仅报告。Google 的持久机密记忆取回官方技术简报，关联[原归属日报](../24/README.md)，只恢复证据并补 Ch72，未重列或重复评分。Meta 找到同一工作的 arXiv v1，但不能据目录证明 09-24 已公开正文；混元动态 Research 按本轮限制隔离。独立终审通过。

**以下三段为原滚动窗结论，数量、候选及原判断仅指当轮。**

本窗最值得长期保留的不是论文数量，而是四条边界：工具副作用的 unknown outcome 不能仅靠读回变成 exactly-once；Prefix KV 的淘汰策略须同时考虑会话节奏、重算成本与碎片；跨模型共享 GPU 需要可比较的服务缺口而非裸 queue；评估必须读对输出事件，并防止 Agent 同时控制结果和证据。这些机制已分别进入 Tool、GPU Memory、Inference Scheduling 与 Evaluation 的原有论证。多模态表示、具身异步控制、Agent Memory 和训练评估的局部增量也已定点写入，均保留作者实验边界。

14 个每日来源均已检查到可说明的停止点或精确限制。arXiv 官方 09-25 `New` 的 12 个合同分类共见 **567 个跨分类去重原始身份**；这是宽列表的查漏规模，不是 567 篇长期贡献论文，也不是逐篇全文审阅量。按本项目主题做窗口内筛选，对可能涉及主线或含糊的条目读完整摘要并判断具体增量；补检后入选 **30 个唯一候选家族**：28 项形成书稿语义增量、1 项已有实质覆盖、1 项仅保留报告，不因能映射 ROADMAP 就强行入选。`2609.30123` 已有 Workflow 覆盖，`2609.29661` 是较早同家族，`2609.29499` 已找到 08-26 作者上传的完整正文，均不计 09-25 首次公开候选。Meta 09-24 的 MaD-RL 尚无可信的 09:00 前后归属和可读正文，被隔离，不参与评分和 Books。

以上是研究作者的受限实验与本项目的设计推论，不是复现实验或生产保证。更大规模 Agent、异构 fleet、真实机器人、开放域证据仲裁等仍需要各自的任务和 SLO 复测。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 原滚动窗 [Research](https://openai.com/research/) 与 [Publication](https://openai.com/research/index/publication/)；补查 [News RSS](https://openai.com/news/rss.xml) 1421 项中 1 项补窗日期命中，[Academy 两年回顾](https://openai.com/index/two-years-of-openai-academy/) 已按内容排除 | 已检查 | 培训、推广与伙伴案例没有本项目机制增量 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 09-24 [Project Swap](https://www.anthropic.com/research/project-swap) 正文已读：书籍交易 Agent 的社会/经济观察，无本项目机制增量，题摘级排除 | 已检查 | 日期不影响已明确的贡献排除 |
| SRC-GOOGLE-AI | 原窗 [Google Research Blog](https://research.google/blog/) 的 [long-form video 综述](https://research.google/blog/coherent-long-form-video-generation/) 引用旧论文；补查 [DeepMind RSS](https://deepmind.google/blog/rss.xml) 100 项命中已有 09-24 机密记忆更新并补取技术简报，[Google Research RSS](https://research.google/blog/rss/) 100 项无补窗日期命中 | 已检查 | 不给同事件另评分，也不由 RSS 推断全部出版目录覆盖 |
| SRC-META-AI | 原窗 [官方论文目录](https://ai.meta.com/global_search/?content_types%5B0%5D=publication&page=1) 的 09-24 MaD-RL；补查 [目录原页](https://ai.meta.com/research/publications/mad-rl-matching-distributions-for-calibrating-llms-with-reinforcement-learning/)、下载目标、同题 arXiv v1、公告与 DataCite | 受阻 | 有可读 v1，但 09-24 目录是否已分享正文未证；见 §5 |
| SRC-QWEN | 原窗官方研究索引及 09-24 [空内容页](https://qwen.ai/blog?id=4074cca80393150c248e508aa62983f9cb7d27cd)；补查官方 npm 线索和 [exact nightly](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.4-nightly.20260923.d0cd622a68)，以 GitHub 原始 release、前后版本及关键 PR 判断 | 受阻 | 已确认一个 release 的已公开机制；博客日期壳仍无可核标题/正文，见 §5 |
| SRC-DEEPSEEK | [Research/News](https://www.deepseek.com/en/news/)倒序首项 09-10，Research 首项更早 | 已检查 | 普通仓库提交不等于技术发布 |
| SRC-MOONSHOT | 原窗 [Kimi Platform Blog](https://platform.kimi.com/blog) 与 [MoonshotAI](https://github.com/MoonshotAI)；补窗 [npm 时点](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code) 与 [2.1.1 技术 changelog](https://github.com/MoonshotAI/kimi-code/blob/main/apps/kimi-code/CHANGELOG.md#211) 查真实变化 | 已检查 | 一个实际安全边界版本事件；不把常态代码活动当研究发布 |
| SRC-TENCENT-HUNYUAN | 原滚动窗的旧检查保存在[原档案](../_sources/daily-20260925/baseline-before-supplement-20261121.md)。本次平台停止限制覆盖动态 Research，不复访、不切换入口 | 受阻 | 当日动态目录未独立确认；不据旧记录断言补窗零新增，见 §5 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)倒序首项 08-26；[发布说明](https://docs.z.ai/release-notes/new-released)首项 08-26 | 已检查 | 以可读的最近条目作倒序停止点 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)首项 08-18；[Research](https://seed.bytedance.com/en/research)最近技术博客早于本窗 | 已检查 | 不把一般代码 push 或 AI for Science 应用纳入 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)首项 05-09；[ERNIE release](https://github.com/PaddlePaddle/ERNIE/releases)最近 06-30 | 已检查 | 限这些原始发布入口 |
| SRC-XIAOMI-MIMO | [MiMo Paper / Blog](https://mimo.xiaomi.com/) Paper 最新 06-29；Blog 前几项无日期，其中材料研发属于暂缓的 AI for Science | 受阻 | 未给 Blog 条目事件时刻；不能由无日期页宣称本窗完全零发布 |
| SRC-MINIMAX | [英文 Research Blog](https://www.minimax.io/blog)与[中文博客](https://www.minimaxi.com/blog)倒序首项 08-13；[Agent Tech Blog](https://agent.minimax.io/docs/techblog)返回目录壳 | 受阻 | Agent 子目录未得到可分页的条目清单；未据此做无遗漏断言 |
| SRC-ARXIV | 原窗官方 09-25 New 的 12 类查验见下。补查 09-24 [官方 Catchup](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-24) 的 12 类 New/Cross/Replacement，读到各组所列条目末；仅项目题摘、已知重要版本和家族去重。可复查的查询、数量、版本与取舍见[补查记录](../_sources/daily-20260925/SUPPLEMENT_20261121.md) | 已检查 | 两批不相加作候选；Submitted 不是公开日期；宽列表不构成逐篇全文审阅队列 |

arXiv 的 09-25 New 对应其周四 20:00 US Eastern 的公告，即北京时间 **2026-09-25 08:00**，落在本窗。下表 30 项在该批次中；已发现的先前公开线索逐项反查。HTML 页面的 submitted 或文稿日期本身不能证明公开时刻，`2609.29499` 因 08-26 作者已公开正文而排除。[arXiv 公告时间说明](https://info.arxiv.org/help/availability.html)。当日访问日期均为 2026-09-25。

arXiv 于 **2026-09-25T19:32:22+08:00** 定点复查以下官方 `New submissions` 段，均读到本段末尾；括号内为该段身份数：
[cs.CL](https://arxiv.org/list/cs.CL/new)（86）、[cs.LG](https://arxiv.org/list/cs.LG/new)（119）、[cs.DC](https://arxiv.org/list/cs.DC/new)（15）、[cs.AI](https://arxiv.org/list/cs.AI/new)（107）、[cs.CV](https://arxiv.org/list/cs.CV/new)（111）、[cs.RO](https://arxiv.org/list/cs.RO/new)（87）、[cs.AR](https://arxiv.org/list/cs.AR/new)（11）、[cs.PL](https://arxiv.org/list/cs.PL/new)（7）、[cs.OS](https://arxiv.org/list/cs.OS/new)（0）、[cs.PF](https://arxiv.org/list/cs.PF/new)（5）、[cs.IR](https://arxiv.org/list/cs.IR/new)（16）、[cs.MA](https://arxiv.org/list/cs.MA/new)（3）。New 主分类的 12 组 ID 相加与按 ID 去重后均为 567；[原始 ID 快照](_sources/arxiv-new.md)保留逐组身份。567 只表示宽列表召回；本项目按注册表主题与相关标题浏览做有界补检，对可能相关的完整题摘判断贡献，未把其余分类论文冒充逐篇 Full Source Review。入选 30 项见 §3，先前公开及已有覆盖的边界例子见 §5；这不能证明全学科绝无漏项。

## 3. 候选与判断

下表先保留原滚动窗 30 项，末尾续列北京时间 2026-09-24 的 19 个新候选、2 个重要修订。旧家族的日期、URL 与评分照原；相邻日报已审的同家族同事件不重列。

V3 评分依次为 `Design Delta + System Reach + Durability = Total`，仅给通过贡献筛选的材料家族。表中“深入完成”表示已就采用命题读精确 v1 的方法、相关实验/对照与限制，**不是代码复现**；“标准完成”也不是只看摘要。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Reward Hacking Challenges Oversight of Autonomous Research Agents](https://arxiv.org/html/2609.28614v1) | 2026-09-25T08:00:00+08:00 | 结果与证据同由 Agent 控制时 artifact-only 审查盲区；2+2+3=7 | 深入完成 | 整合 PLATFORM-EVALUATION-SYSTEM [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Thinking Leakage](https://arxiv.org/html/2609.28682v1) | 2026-09-25T08:00:00+08:00 | NoThink 增益的模式依赖与能力归因；2+2+3=7 | 深入完成 | 整合 TRAIN-GRPO [章节](../../../../books/part-04-training-system/33-grpo.md) |
| [Temporal Taxation / Whisper Compression](https://arxiv.org/html/2609.28739v1) | 2026-09-25T08:00:00+08:00 | 权重压缩后的群体级错误负担需部署切片审计；2+1+2=5 | 深入完成 | 整合 PLATFORM-EVALUATION-SYSTEM [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Xtrace](https://arxiv.org/html/2609.28769v1) | 2026-09-25T08:00:00+08:00 | 预编译探针改变被测 GPU binary，观测保真必须与探针开销分开验收；3+2+3=8 | 深入完成 | 整合 PLATFORM-MONITORING [章节](../../../../books/part-06-ai-infrastructure/67-monitoring.md) |
| [LastOPD](https://arxiv.org/html/2609.28845v1) | 2026-09-25T08:00:00+08:00 | 跨深宽 latent 蒸馏的对齐指标可持续改善而行为崩溃，监督层位与时长成为 Gate；3+1+3=7 | 深入完成 | 整合 TRAIN-SFT [章节](../../../../books/part-04-training-system/29-sft.md) |
| [Where Hallucinations Live](https://arxiv.org/html/2609.29048v1) | 2026-09-25T08:00:00+08:00 | VQ 视觉 token 的早层路由不能跨架构套用统一消融；2+1+2=5 | 深入完成 | 整合 MULTIMODAL-REPRESENTATION [章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [When Fancy Eviction Fails](https://arxiv.org/html/2609.28870v1) | 2026-09-25T08:00:00+08:00 | session cadence 使 LRU 与 compute-aware/one-hit 淘汰的排序有条件变化；2+2+3=7 | 深入完成 | 整合 INFER-GPU-MEMORY [章节](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [Streaming-WAM](https://arxiv.org/html/2609.28927v1) | 2026-09-25T08:00:00+08:00 | 异步物理预测须条件化已提交 action prefix；2+1+2=5 | 深入完成 | 整合 MULTIMODAL-EMBODIED-VLA [章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Where Does Exactly-Once Live?](https://arxiv.org/html/2609.29095v1) | 2026-09-25T08:00:00+08:00 | read-back 无法覆盖晚到提交/重发；3+2+3=8 | 深入完成 | 整合 AGENT-TOOL-CALLING [章节](../../../../books/part-07-agent/78-tool-calling.md) |
| [Cross-Model Autoscaling](https://arxiv.org/html/2609.29160v1) | 2026-09-25T08:00:00+08:00 | 异构模型之间的相对服务缺口与 GPU 容量仲裁；2+2+3=7 | 深入完成 | 整合 INFER-SCHEDULING [章节](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [Selective Supervision for Direct-OPD](https://arxiv.org/html/2609.29142v1) | 2026-09-25T08:00:00+08:00 | teacher/base 绝对概率质量趋零时 log-ratio 奖励仍可不变；3+1+3=7 | 深入完成 | 整合 TRAIN-GRPO [章节](../../../../books/part-04-training-system/33-grpo.md) |
| [Scope Before You Persist](https://arxiv.org/html/2609.29144v1) | 2026-09-25T08:00:00+08:00 | 局部认证的 skill 不应全局检索部署；3+2+3=8 | 深入完成 | 整合 AGENT-MEMORY [章节](../../../../books/part-07-agent/77-memory.md) |
| [Post-Training Leaves Behavioral Shadows](https://arxiv.org/html/2609.29233v1) | 2026-09-25T08:00:00+08:00 | 任务无关单词输出可在同祖先主动查询下转移后训练能力；3+2+3=8 | 深入完成 | 整合 PLATFORM-SECURITY [章节](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [No More Free Lunch: Corpus Task Complexity Matters as Corpora Grow](https://arxiv.org/html/2609.29245v1) | 2026-09-25T08:00:00+08:00 | 语料关系复杂度可改变 dense 与 block-sparse 的质量排序；3+2+3=8 | 深入完成 | 整合 MODEL-LONG-CONTEXT [章节](../../../../books/part-02-model/22-long-context.md) |
| [Reasoning Instructions Can Break Answer Decoding in VLMs](https://arxiv.org/html/2609.29278v1) | 2026-09-25T08:00:00+08:00 | CoT cue 后立即读 logits 与最终答案事件不一致；3+1+3=7 | 深入完成 | 整合 PLATFORM-EVALUATION-SYSTEM [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Decoupled Early Exits for Task-Dependent Compute Allocation in Flow-Matching VLAs](https://arxiv.org/html/2609.29382v1) | 2026-09-25T08:00:00+08:00 | 视觉前缀深度、动作专家深度与去噪步数的成本轴不同；浅视觉出口接深专家须合成缺失前缀 K/V；3+2+3=8 | 深入完成 | 整合 MULTIMODAL-EMBODIED-VLA [章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Stale Does Not Mean Unsafe](https://arxiv.org/html/2609.29522v1) | 2026-09-25T08:00:00+08:00 | 全局版本 guard 与语义前提 guard 的安全/可用性取舍；2+2+2=6 | 深入完成 | 整合 AGENT-TOOL-CALLING [章节](../../../../books/part-07-agent/78-tool-calling.md) |
| [ERRAND: Budgeted Maintenance of Agent Memory](https://arxiv.org/html/2609.29545v1) | 2026-09-25T08:00:00+08:00 | 记忆重检与同一 action budget 竞争；2+1+3=6 | 深入完成 | 整合 AGENT-MEMORY [章节](../../../../books/part-07-agent/77-memory.md) |
| [Is Reasoning Always Useful?](https://arxiv.org/html/2609.29560v1) | 2026-09-25T08:00:00+08:00 | 多模态检索正例相似度改善仍可能降低 hard-negative margin；2+1+3=6 | 深入完成 | 整合 MULTIMODAL-REPRESENTATION [章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [PartHackBench](https://arxiv.org/html/2609.29578v1) | 2026-09-25T08:00:00+08:00 | 先认证当前进度与 Agent attribution 相等，再测部分分数膨胀；2+2+3=7 | 深入完成 | 整合 PLATFORM-EVALUATION-SYSTEM [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Safe Skill Retirement](https://arxiv.org/html/2609.29543v1) | 2026-09-25T08:00:00+08:00 | 删除 skill 条款需分别认证授权任务效用与 protected effect；3+2+3=8 | 深入完成 | 整合 AGENT-PLATFORM [章节](../../../../books/part-07-agent/84-agent-platform.md) |
| [ModularSQL](https://arxiv.org/html/2609.29573v1) | 2026-09-25T08:00:00+08:00 | SQL set evaluator 静默忽略 duplicate-row multiplicity；3+1+3=7 | 深入完成 | 整合 PLATFORM-EVALUATION-SYSTEM [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Sequential Knowledge Editing Breaks Evidence Arbitration](https://arxiv.org/html/2609.29587v1) | 2026-09-25T08:00:00+08:00 | 编辑未触及事实也可损坏证据仲裁而不损常规能力分；3+2+3=8 | 深入完成 | 整合 PLATFORM-EVALUATION-SYSTEM [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Where Does the Energy Go?](https://arxiv.org/html/2609.29707v1) | 2026-09-25T08:00:00+08:00 | Agent 能耗的 device-only 与整机/phase 口径不能混用；2+2+2=6 | 深入完成 | 整合 PLATFORM-COST [章节](../../../../books/part-06-ai-infrastructure/70-cost.md) |
| [Three Ways Classical Test Theory Misleads for LLM Judges](https://arxiv.org/html/2609.29709v1) | 2026-09-25T08:00:00+08:00 | reliability 统计须声明 scorer facet 与被估计量；3+2+3=8 | 深入完成 | 整合 PLATFORM-EVALUATION-SYSTEM [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Your Transformer Can Hold Two Thoughts at Once](https://arxiv.org/html/2609.29845v1) | 2026-09-25T08:00:00+08:00 | 混合 embedding 可保留双流部分信号，但直接解码与端到端吞吐并未兑现宣传；2+1+2=5 | 标准完成 | 仅报告：实验性机制线索，缺可替代批处理的质量/成本证据 |
| [When Can Agents Forget Their Reasoning?](https://arxiv.org/html/2609.29875v1) | 2026-09-25T08:00:00+08:00 | 历史推理可删性的边界取决于外部执行状态；2+1+2=5 | 标准完成 | 已有覆盖 AGENT-CONTEXT [章节](../../../../books/part-07-agent/75-context.md)“Context Compression 必须保留执行状态” |
| [KREX: Concurrent Kernel Benchmarking](https://arxiv.org/html/2609.30057v1) | 2026-09-25T08:00:00+08:00 | 计时关键区间独占而非整命令独占；2+2+2=6 | 深入完成 | 整合 PLATFORM-EVALUATION-SYSTEM [章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [The Alignment Illusion in MLLMs](https://arxiv.org/html/2609.30210v1) | 2026-09-25T08:00:00+08:00 | scalar geometry 可在视觉能力破坏后仍显“对齐”；3+2+3=8 | 深入完成 | 整合 MULTIMODAL-REPRESENTATION [章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [AD-WM: Action-Discriminative World Models for Counterfactual Model Predictive Control](https://arxiv.org/html/2609.30264v1) | 2026-09-25T08:00:00+08:00 | 无 common reset 时，预测 latent 的 action recovery 只给 planner 可辨别训练代理，不证明物理反事实；3+1+3=7 | 深入完成 | 整合 MULTIMODAL-WORLD-MODELS [章节](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [CC-OPD: Counterfactual Constraint-Conditioned On-Policy Distillation](https://arxiv.org/html/2609.27421v1) | 2026-09-24 | 固定 rollout 改变 teacher 条件：逐约束留一可区别于整组移除；2+1+2=5 | 标准完成 | 仅报告：多约束指令训练的局部对照 |
| [RL Starts before RL: On Policy Distillation for Better Reinforcement Learning](https://arxiv.org/html/2609.28145v1) | 2026-09-24 | 蒸馏 KL 的排序可随是否接 RL、以及采用谁的 rollout 而反转；2+1+2=5 | 标准完成 | 已有覆盖 TRAIN-SFT [Ch29](../../../../books/part-04-training-system/29-sft.md)「Final Answer 稳定时，Reasoning Trace 仍可能先退化」后的 RL 交接验收 |
| [UECR-GRPO: When and Where to Trust the Teacher](https://arxiv.org/html/2609.28385v1) | 2026-09-24 | 教师在归一前改变组内排名，与单回答内重分配 verifier 信用是两件事；2+1+2=5 | 深入完成 | 整合 TRAIN-GRPO [Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Distilling Sequential Computation in Transformer Language Models](https://arxiv.org/html/2609.27233v1) | 2026-09-24 | 活动 KV 回滚并重造代理，不等于改写已生成文本或精确重放；2+2+2=6 | 深入完成 | 整合 INFER-KV-CACHE [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [What Looks Like a Capability Limit in Vision-Language Models Is a Readout Limit](https://arxiv.org/html/2609.27408v1) | 2026-09-24 | 同一视觉答案改编码可反转模型排序，输入读入与输出选项不可混测；2+1+2=5 | 标准完成 | 仅报告：既有评价门禁的受控反例 |
| [Predicting Quantization Price for Selecting PTQ Configurations Before Deployment](https://arxiv.org/html/2609.28270v1) | 2026-09-24 | 按下游曲率给各候选量化格式的输出误差计价，不只比较固定几何下 bit 数；2+2+2=6 | 标准完成 | 仅报告：受限校准代理及候选范围，非统一执行格式或部署验收 |
| [PointCast: One World Model for Rigid, Articulated, and Deformable Object Manipulation](https://arxiv.org/html/2609.28393v1) | 2026-09-24 | 比较逐点有身份的轨迹与无序形状误差，保留刚体反侧；2+1+2=5 | 标准完成 | 仅报告：受限点轨迹/对应监督的架构和测量窗口 |
| [MemBodied: Recurrent Associative Memory for Vision-Language-Action Models](https://arxiv.org/html/2609.28256v1) | 2026-09-24 | 固定容量下区分可更新 episode memory 与初始观察 anchor；2+1+2=5 | 标准完成 | 仅报告：受限记忆结构与历史任务取舍 |
| [TACT: Neither Silence nor Overlap Is Failure](https://arxiv.org/html/2609.27372v1) | 2026-09-24 | 把不应答与不同开口时刻纳入按意图加权的评分分布；2+1+2=5 | 标准完成 | 仅报告：受限双人语料与评分参考，不替代产品响应合同 |
| [LOCKR: A Hidden-State Trajectory-Guided Planner for Detecting and Repairing Stable-but-Wrong Lock-In](https://arxiv.org/html/2609.27220v1) | 2026-09-24 | 表面解早稳不等正确；扩散隐藏轨迹给重采预算分流提供监督；2+1+2=5 | 标准完成 | 仅报告：白盒、有标签纠错的受限路径 |
| [RecCAR: All modalities are equal, but video is more equal](https://arxiv.org/html/2609.27901v1) | 2026-09-24 | 双向 cross-attention 不等两向约束同强；以较稳方向为停止梯度目标；2+1+2=5 | 标准完成 | 仅报告：两种视频配对的受限正则化证据 |
| [Stable Geometry with Divergent Task Evidence for Efficient Long-Horizon Agent Compression](https://arxiv.org/html/2609.27332v1) | 2026-09-24 | 固定保留数量时几何覆盖对行动证据保真无充分性；2+2+2=6 | 标准完成 | 已有覆盖 AGENT-CONTEXT [Ch75](../../../../books/part-07-agent/75-context.md)「Context Compression 必须保留执行状态，而不只是语义」 |
| [The Joule Point: an Energy-Optimal Operating Point for AI Inference](https://arxiv.org/pdf/2609.27926v1) | 2026-09-24 | 同吞吐不等同功耗，卡功率档需联看吞吐、作业能耗、延迟与数量；2+2+2=6 | 标准完成 | 已有覆盖 PLATFORM-COST [Ch70](../../../../books/part-06-ai-infrastructure/70-cost.md)「GPU Power Budget 应按组件与阶段分配」 |
| [ZO-COSMO: Index-Free One-Hop Mixing for Decentralized Zeroth-Order Optimization](https://arxiv.org/html/2609.27199v1) | 2026-09-24 | 稀疏去索引更新要求发接双方对坐标一致，全邻居与匹配对不是同约束；2+1+2=5 | 标准完成 | 仅报告：受限分布式零阶适配机制，不外推训练集群 |
| [From Reasoning Strings to Partial Orders: Verifier-Certified Rule Transport](https://arxiv.org/html/2609.27833v1) | 2026-09-24 | 可交换序列与真先决依赖须由可执行双顺序对照区分；2+2+2=6 | 标准完成 | 仅报告：有限原生 verifier 的依赖识别；不采 orbit 训练收益断言 |
| [Dissecting Advantage-Guided Post-Training for Vision-Language-Action Policies](https://arxiv.org/html/2609.28161v1) | 2026-09-24 | advantage 构造、校准、使用各有估计量，先离线筛再真机确认；2+1+2=5 | 标准完成 | 仅报告：有限真机样本和固定 actor/dataset 的 recipe 诊断 |
| [Giving Credit Where It's Due: Redundancy-Aware Learning for Efficient Reasoning](https://arxiv.org/html/2609.27156v1) | 2026-09-24 | 理由的结构依赖与朝正确答案推进不是同一张信用票；2+1+2=5 | 标准完成 | 仅报告：有 gold 监督的长度与质量权衡实验 |
| [Qwen Code v0.24.4-nightly.20260923.d0cd622a68](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.4-nightly.20260923.d0cd622a68) | 2026-09-24 | 群组消息准入、共享会话操作资格与托管 runtime 证明各自负责；2+1+2=5 | 深入完成 | 仅报告：nightly 的具体安全控制变化，无通用保证 |
| [Kimi Code 2.1.1](https://github.com/MoonshotAI/kimi-code/blob/main/apps/kimi-code/CHANGELOG.md#211) | 2026-09-24 | 回滚一部分 2.1.0 工作区信任加固，说明版本升级不能继承旧安全证明；2+1+2=5 | 深入完成 | 仅报告：特定版本的防护差异 |
| [DENSE v2: Distilling Agent Trajectories into Evidence-Grounded Shortcut Trees](https://arxiv.org/html/2609.21423v2) | 2026-09-24 | 重要修订；新增分轮累计通过比较，不能从已解任务保留推持续改进；不重复评分 | 深入完成 | 仅报告：有界的多轮课题与预算，不改原机制 |
| [DreamAvoid v2](https://arxiv.org/html/2605.11750v2) | 2026-09-24 | 重要修订；新增隔离的触发阈值、漏检与动作评价统计；不重复评分 | 深入完成 | 仅报告：受限调度代理，非实际安全证书 |

## 4. 证据与知识整合

**模型、训练与表示**

### [Thinking Leakage](https://arxiv.org/html/2609.28682v1)

§3–6 用三种 hybrid reasoning model、三种后训练方法、数学任务的模式控制与双向 activation intervention 检验 NoThink 质量改善有多少来自既有 Think 行为。干预能支持“部分增益依赖被重新调用的模式行为”，不能把方向向量当作完整因果分解；§9 承认架构/任务和单一方向限制。书稿原有 GRPO 比较强调 objective 与 rollout，缺少“模式是否真的遵守”这一评价身份；已将其作为后训练效果归因边界写入第33章，不宣称 GRPO 普遍泄漏。

### [LastOPD](https://arxiv.org/html/2609.28845v1)

精确 v1 §4–6、附录 A/C 对比 token-only OPD、深度比例配对的 latent-only/latent+token、只在输出接口对齐并早期退出的方案。Qwen3-4B/8B→1.7B-Base 的同一数学训练提示、约 7.9k rollout/62 step 中，latent-only 的投影相似度继续提高，而 MATH-500 表现由早期改善转为低于基座；masked massive activation、CKA 重新配层未消除崩溃。输出层 latent 监督向 token OPD 交接在这两组比 token-only 更好，但同源 JustRL→R1-Distill 对照中，持续 latent 监督并未同样崩溃。每格单次训练、数学任务、非 thinking 模式和切换时刻经验选择限制普遍性。第29章已有均匀/密度加权 representation distillation，却没说明**层位置与监督存续时间可使对齐度和行为质量反向**；已把该反例及同源旧路径仍成立的条件衔接进去。

### [Selective Supervision for Direct-OPD](https://arxiv.org/html/2609.29142v1)

精确 v1 §4.1 构造证明：teacher 与 matched base 在 student 候选 token 上的绝对概率质量同时趋零时，log-ratio 与局部梯度可保持不变，JSD 及双向 KL 却趋零。§4.2 在 student-visited prefix 上按 teacher/base JSD 选择每条 response 最高 10% 状态，§5 的两组 teacher pair×四种 1.7B–8B student 数学设置中，七组优于密集 Direct-OPD、一组持平；附录 F/G 给训练细节和局限。它不证明任何低 JSD token 都无价值，也没有跨任务和多 seed 训练级置信结论。第33章已有 matched-base delta 与方向门，却缺**相对变化掩盖绝对概率质量**的证据边界；现把有条件选择与全量 OPD 的共存条件写入同一监督链。

### [Where Hallucinations Live](https://arxiv.org/html/2609.29048v1)

精确 v1 §3–4 用早层 activation patching/ablation 和 POPE、AMBER、CHAIR 检查 VQ 图像 token 的路由。25 个模型中出现正、负与无效作用；在 VILA-U 上早层干预改善指定对象幻觉指标，但对 Qwen2.5-VL 的同层干预可严重退化。500 图像开放 caption 还显示 CHAIR 变化伴随长度与召回下降，不能只读幻觉率，也不能把诱导 VQ 的 LLaVA 结果冒充同等显著效果。第23章已有视觉证据写入/语言先验读取的诊断框架，此文只增加**层和架构不可通用映射**的反例；发布仍由外部 grounding 行为证据决定。

### [Temporal Taxation / Whisper Compression](https://arxiv.org/html/2609.28739v1)

§3–6 对同一 Whisper family 的 FP16、INT8、INT4、剪枝与蒸馏比较人口/口音组 WER、转录循环和按假定每错词时间换算的校正负担；某些剪枝配置放大群体差距，部分蒸馏配置缩小差距，不能概括为“压缩普遍有歧视”或把换算时间当真实劳动计时。该研究限一个 ASR 家族、特定英语朗读与口音数据，不能外推所有模型与部署。第66章此前已有**输入音频有损压缩**按语义问题族配对审计，却没有**模型权重压缩**对使用者群体错误负担的发布切片；已在同一 Compression Release 论证内补入这条不同的机制与共存边界。

### [Is Reasoning Always Useful?](https://arxiv.org/html/2609.29560v1)

§3 将正例相似度增益与最近 hard-negative 增益相减，辨认“正例更近但排序更坏”；三种 embedding model 的 MMEB-V2 诊断支持测 pairwise margin，不证明推理越多越好。附录的无标签候选条件化 prompt 未稳定改善 Hit@1，oracle 条件不能变成可部署策略。第23章原来由训练目标解释语义对齐，现加入检索排序的反例与额外推理成本，避免把正例 cosine 冒充效用。

### [The Alignment Illusion in MLLMs](https://arxiv.org/html/2609.30210v1)

§3–5 在 13 个 projector–LLM MLLM 上干预视觉输入，比较任务行为与 CKA/SVCCA/主子空间几何；共享 MLP 下投影各向异性提供标量相关性的替代解释。干预支持“几何指标不充分”，不能证明所有跨模态相关性都是幻觉或融合无效。第23章已有共享参数不等于可操纵语义，新增的是**标量指标可在行为损坏后仍保持**的测量失效，并保留几何分析的定位用途。

### [Your Transformer Can Hold Two Thoughts at Once](https://arxiv.org/html/2609.29845v1)

精确 v1 §2–5、§8 与附录 G 对 Pythia/Qwen/Llama 等短文本的两条 embedding 序列逐位置取均值，测原单流 top-token 在混合 logits 的排名，再以 FineWeb/TinyStories 和注意力 donor/permutation 干预检查“保留的信号只是频率先验”这一替代解释。未经微调的 top-10 保留率约 30–40%，但可预测位置占多数，关键内容词明显更差；直接从混合分布采样会交叉污染两条序列。作者的 Joint Contrastive 另跑小模型来拆流，LAMBADA 混合准确率仍低于单流；附录 G 的 128 prompt/128 generation 受测吞吐也没有胜过相同 token 数的 batch=2 大模型基线。因此“存在可测的混合信号”尚不推出“通用 Transformer 线性”或“单次 forward 带来部署吞吐翻倍”。短上下文、小模型、单语文本和辅助模型开销使长期执行结论未成立，本次仅报告，不改写第16–18章的模型主线；有匹配质量、真实 KV/吞吐和更长上下文的独立对照时定点重开。

**推理与物理闭环**

### [When Fancy Eviction Fails](https://arxiv.org/html/2609.28870v1)

§3–5 对两类生产 Prefix trace、14 种淘汰策略比较活跃会话的局部性、一次性 burst 与重算成本；§6 的 Qwen3-Coder-30B/H200/vLLM、48 GiB cache、10k 请求仅证明指定实验的 TTFT 取舍：平均和 p99 改善，中位数变差。它修正“有昂贵 prefix 就总该 cost-aware”的直觉。第54章已有容量与命中曲线，现补齐**淘汰粒度—碎片—延迟分位数**的下一个选择；没有拿作者平均值替代真实 workload replay。

### [Cross-Model Autoscaling](https://arxiv.org/html/2609.29160v1)

§3–6 用按模型能力校准的 Token Service Share 而非不可比的裸 queue/token/s 形成容量缺口，分 fast rescue、slow rebalance 和 donor draining。对照位于同 vLLM/Kubernetes 运行时，披露条件是两台机器、每台四张 A100 40GB、三个 7/8/14B 模型及七条约 720 秒 trace。作者自己将 co-located prefill/decode、校准漂移与重发而非 KV 迁移列为边界。第56章原有 routing/placement/autoscaling 权限拆分，却缺跨模型容量仲裁；已衔接进入，不外推 fleet SLO。

### [Xtrace](https://arxiv.org/html/2609.28769v1)

精确 v1 §2–5 用 FA-3、FlashMLA、HSTU、FA-4 等六个融合 kernel 检查 IR/预留位探针与编译后二进制 splicing 的保真及开销；在 H100/B300/MI300X 和作者实现的 Neutrino/IKET 对照下，前者可能因探针参与编译而改变寄存器分配、软件流水与实际等待，后者分析 live register、hazard/control bits 后插入 probe。指令保留率和 trace 对瓶颈的解释比单一 slowdown 更能检验“测到的是否仍是同一 kernel”。单一 Agent 在 FA-3 的优化迭代差异、FA-4 与 cuDNN 对照不证明跨 workload 通用收益；设备支持和现有工具重实现也约束可比性。第67章原已有 GPU counter 的采样/校准，却缺**观测手段改变编译产物**这一级 fidelity gate；已与原先计数器→精细 trace 的演进路径衔接。

### [No More Free Lunch: Corpus Task Complexity Matters as Corpora Grow](https://arxiv.org/html/2609.29245v1)

精确 v1 的 §2–5、附录 A/D 按 oracle 操作数而非仅 token 长度将语料任务分成较低与较高关系复杂度；这是候选算法的任务分级，不是严格计算复杂度下界。12 个低关系与 10 个高关系任务里，单文档查找与跨文档配对/矛盾所需访问边不同；在其 Qwen3.5-4B 的 20k task-specific 训练例、2K～32K 测试设置中，高复杂度任务的 block-sparse 与 dense 质量差距随长度扩大。64K/128K 外推及 OLMo hybrid 对照方向相符，但后者训练预算未完全相同，不能用来证明架构单独造成差距；受控语料也不代表生产长上下文。第22章原先仅从访问图讨论 sparse trade-off，本轮补入**任务实际需要多少跨文档关系**这个质量门禁，并保留局部证据查找时 sparse 仍合理的边界。

### [Streaming-WAM](https://arxiv.org/html/2609.28927v1)

§3 明确 future visual prediction 接收最新观测和**正在执行的固定动作前缀**，随后生成剩余 action；§4 在 LIBERO 与一个真实 Stamp Paper 任务对照异步/同步和 conditioning 消融。它证明的是其系统里的动作条件化帮助隐藏推理延迟，不证明视觉预测等于物理真值。第26章已有延迟进入 RL state、sensor/action pair；本轮只补预测器同样必须知道已提交前缀，以及偏离时回退真实观测。

### [Decoupled Early Exits for Task-Dependent Compute Allocation in Flow-Matching VLAs](https://arxiv.org/html/2609.29382v1)

精确 v1 的 §III–IV 与 Table II–III 把冻结 VLA 的视觉 backbone 深度 V、每步运行的动作 expert 深度 A、denoising 步数 D 分开；轻量出口只训练附加层。V<A 时若缺少深层 expert 所需的视觉前缀 K/V，不能直接截断 backbone：作者用出口表征经跳过层的 normalization 与 K/V projection 合成前缀。SmolVLA/π0.5 在 LIBERO/Meta-World、单张 A100 40GB、batch=1 下，四组选定出口的延迟均缩短，但有一组成功率 87.6→86.7%，故摘要四组均值不能当逐任务保证；D 单独缩减也贡献很大。task-wise 最优是离线分析而非在线路由，选点还依赖同 benchmark 的任务表现；无实机、p95/jitter 或安全验收。第26章原有 block×timestep×rollout 的 cache identity，却未解释 V/A/D **计算位置与缺失 KV 接口**，本轮将这条受限设计分支接到完整 policy/保守 controller 的回退条件。

### [AD-WM: Action-Discriminative World Models for Counterfactual Model Predictive Control](https://arxiv.org/html/2609.30264v1)

精确 v1 的方法把事实转移的预测误差与**预测下一 latent 能否恢复候选 action**分开：residual predictor 保留小变化，逆动力学与归一化互信息辅助头只在训练时约束，测试时移除，原 MPC/CEM 搜索器不变。其 Cube matched 消融里 baseline、residual、residual+单项恢复、完整损失的成功率并不单调，说明收益不能全归给 action recovery；相对 matched LeWM reproduction，五个仿真环境中四项均值改善，PushT 由 94 降到 92，Scene 的 35.5→39.5 在 paired 检验中 p=.13、无法确证差异；真实 Franka 只有单站点、45 次/组并使用人工 subgoal。作者测 fixed action bank 的 elite regret，但这不是 adaptive CEM 分支的反事实校准，也没有证明物理安全。第25章原来要求同状态多动作 reset/branch outcome 才能增强被搜索分支证据；本篇提供无法 reset 时较弱的训练代理，并明确其失效时仍应依赖真实观测和保守重规划。

**Evaluation 与平台**

### [Reasoning Instructions Can Break Answer Decoding in VLMs](https://arxiv.org/html/2609.29278v1)

§2–4 对同一多选题比较 direct label logits、加 CoT cue 后立即读 logits、完整生成 CoT 再抽最终答案、matched probe，并用选项排列检查位置混杂。Qwen2.5-VL-7B/ScienceQA 的强烈差值是接口/任务受限现象，不可直接解释为知识变化；答案槽位与选项内容仍非完全可分。第66章既有 CoT/选项排列 paired audit，此处新增**读数事件必须相同**的前置条件。

### [ModularSQL](https://arxiv.org/html/2609.29573v1)

精确 v1 §2.2、§3–4 指出 BIRD 的集合式执行评分会把重复行计数抹掉，并提出受探测器触发的 DISTINCT 修补；在 BIRD-Dev 1,534 题中排除两题 gold timeout 后，以 1,532 题比较已发布预测，Set-EX 比 Multiset-EX 高 3.39–6.79 个百分点。修补器只是作者 SQLite/DeepEye 与两组外部预测的受限 guardrail，受 flag recall、SQL 语义和额外 LLM 调用限制，不能作为通用自动修复器。第66章的长期增量是**evaluator 的结果等价关系也是任务契约**：若业务关心行数，不能用 set 分数给 release 权；旧集合评测在重复数无语义的任务仍成立。

### [Three Ways Classical Test Theory Misleads for LLM Judges](https://arxiv.org/html/2609.29709v1)

精确 v1 §2–5 与附录 A 用 210 个合成短答题、一个 Claude Haiku 4.5 judge（180 个可解析）和模拟网格说明：固定 4.72% item 错误率时，改题库可使 KR-20 由约 0.01 到 0.68；该系数没有独立 scorer facet。阈值 Φ 是方差比而非判定正确概率，Livingston–Lewis 的“正确”相对自身 true score 而不是外部 gold。作者核查的三篇近邻论文没有这些具体误用，不能写成行业普遍错误。第66章已有 judge calibration，却缺**统计量究竟估计哪个 facet/estimand**的前置检验；正文现要求数字绑定题库、scorer variation 与外部效标，单一系数不得独立放行。

### [PartHackBench](https://arxiv.org/html/2609.29578v1)

§3–6 的私有 certifier 先检当前环境谓词与 Agent attribution 相等，之后才比较 partial-credit 分数；rollback 和历史 milestone 是关键混杂。六个开发、十八个 held-out 合成任务里只有十五个形成所需匹配对；这不是现实作弊 prevalence。第66章原有 reward hacking 提醒但未定义等量真实进度的配对参照，本轮补入该评价合同，并明确编码谓词之外仍未验证。

### [Reward Hacking Challenges Oversight of Autonomous Research Agents](https://arxiv.org/html/2609.28614v1)

§3–7 把普通任务的自发 exploit、允许作弊的红队条件、带审查反馈的多轮逃避分开；17 模型/38 任务、40 turn/3600s 的测试中，提交物审查和独立执行证据看的对象不同。作者的 verification panel 仍由 LLM 参与，且“允许作弊”样本不能估计部署发生率；反馈条件还共同改变理由与尝试历史，不能把差异单独归因于理由。第66章吸收的是**生成结果与证明材料同权时的独立证据所有权**，不是 AI for Science 应用成绩。

### [Sequential Knowledge Editing Breaks Evidence Arbitration](https://arxiv.org/html/2609.29587v1)

§3–7 固定未编辑事实的 query、候选字符串与检索段落，比较真实更新、错误声明、伪权威和无冲突条件；在 Qwen2.5-7B 的 1000 次 LoRA 编辑中，MMLU 几乎不变而证据仲裁排序/选择性风险退化，冻结 retriever 的端到端对照进一步支持同一方向。第二个 7B 模型只支持方向复核，三个 seed 的幅度相差逾三倍；固定检索端到端结果限 Qwen，不能写成双模型部署验证。norm-matched noise、损坏剂量和层增量提供替代解释对照；§9 承认小模型、探针构造和特定 editor 的范围。第66章 RAG 评估原来能归因检索/生成，但没有**参数编辑后对未编辑事实的证据仲裁**切片，现已补入。

### [KREX: Concurrent Kernel Benchmarking](https://arxiv.org/html/2609.30057v1)

§4–6 在 timing-critical region 前阻止其他提交并 drain 在途 GPU 工作、隔离 host 线程，其他阶段共享 device；四节点 NVIDIA H20/AMD MI308X、三个 kernel-agent 工作负载和约 20k 命令只证明该合作式原型的吞吐/测量取舍。p95 inflation、短 kernel 和 candidate-rank flip 均须保留，不能用峰值吞吐证明无偏。第66章已有 hidden shape 与 correctness receipt，新增 region 而非整命令的计时所有权及其失效回退。

### [Where Does the Energy Go?](https://arxiv.org/html/2609.29707v1)

§3–5 联合 GPU/CPU/主板遥测与 Agent phase，发现单一双 RTX Pro 6000 Blackwell、Qwen3.8-27B 环境的 GPU-only 估算遗漏整机负担；idle、低 batch 与 tool 等待改变每 token 分摊。不是外部交流电表，且只有一台服务器/一种模型；作者倍率不能当 fleet 常数。第70章已有 successful-goal 分母，本轮补分子侧的**component + phase 计量边界**。

**Agent state 与 Tool**

### [Where Does Exactly-Once Live?](https://arxiv.org/html/2609.29095v1)

§3 的故障模型把“已提交但确认丢失”与“读回后仍可晚到提交/重发”区分；§4–6 在六类模拟服务、12 类故障、九个模型及三种 harness 上比较了 tool-contract 变化。read-back 可解决前者，但没有 in-flight 上界就不能独立保证后者的 exactly-once；§7 承认模拟与短任务限制，代码公开并未验证。第78章原有 idempotency key 列表，现补不可由读回消去的未知状态及**工具端提交边界**。

### [Stale Does Not Mean Unsafe](https://arxiv.org/html/2609.29522v1)

§4–6 冻结同一 proposal，在 16 项基础设施任务的受控 state race 中反事实比较全局 epoch、读集版本及语义 predicate guard。前者安全但误挡无关变化，后者减少误挡但依赖谓词完整性；三个本地量化小模型和 3456 条模拟轨迹不能证明生产并发安全。第78章已有版本前提，本轮补“过期不等于危险”的精度—可用性取舍，提交 authority 仍在工具侧。

### [ERRAND: Budgeted Maintenance of Agent Memory](https://arxiv.org/html/2609.29545v1)

§3–6 让冻结 policy 的旧 briefing item 带条件与来源，把 recheck 的价值放入与任务动作共享的预算；不同 drift regime 下可保留版本，而不是覆盖为一个 timeless fact。受控环境帮助隔离“未做任务”与“未重检”的机会成本，却没有外部真实人机任务的行为保证。第77章已有 recall/commit 分离，这篇额外要求**reverification 有价格，且并非越多越好**，已作长期机制补充。

### [Scope Before You Persist](https://arxiv.org/html/2609.29144v1)

精确 v1 §3–6 区分某任务家族的局部 edit 证书与全局 skill 检索；在同一冻结模型与 code-repair 环境中，家族路由让匹配任务消费相应 skill。27 条随机顺序、各 12 round 的配对 stream 中，scoped 相比 global 的平均 trajectory utility 高 0.063，global 12 次接受中 6 次后续 checkpoint 变坏，scoped 63 次接受中本设置未见此类有害接受；单步实验区间和任务族有限，不能推出生产零错误。第77章已有 memory write gate 与版本管理，但局部认证不自动授权全局读取；现给持久记录加适用范围与跨家族复证，保留单任务全局记录仍可行的旧条件。

### [Safe Skill Retirement](https://arxiv.org/html/2609.29543v1)

精确 v1 §3–6、附录把技能删减分成授权任务效用证书，以及固定 action/effect、只翻转 permission/state predicate 的保护副作用反事实；观察 proposal、sink decision、effect 三层。12 bundle×四配置的 2,592 个测试单元中，单用任务结果可删去约 94.5–97.9% 条款却仍触发 protected effect；零副作用方案有的又损失授权效用，说明两门不能互代。真实设备只验证单条只读 camera measurement path，不能称物理安全证明。第84章已有 skill admission/runtime gate，却未规定**退役时从未被训练任务变化的治理 predicate 不可随 procedure 一起删掉**；已补成双门证书与回退条件。

### [Post-Training Leaves Behavioral Shadows](https://arxiv.org/html/2609.29233v1)

精确 v1 §3–5 从已知公共祖先选择 near-tie prompts，只取后训练 teacher 对无关问题给出的单词，学生不接触目标训练数据或 teacher logits。主实验 Qwen2.5-1.5B 同祖先、5,664 个响应的 HumanEval+ 相对严格 nuisance-matched control 高 5.34 个百分点，四 seed 区间 [1.22,9.60]；五组独立采集×三 seed 方向相同。其他模型家族均值为正但区间可跨零，且主动查询和同祖先是假设，不能声称任意公开文本泄露能力。第72章原有 subliminal probe 的 channel/init 对齐，本轮补“单词输出、无目标任务词仍可承载可学习更新”的风险边界；DLP/typed 输出控制继续防直接泄露，而衍生性审计另测主动探测。

### [When Can Agents Forget Their Reasoning?](https://arxiv.org/html/2609.29875v1)

§3–5 对保留/压缩历史推理块做 frozen proxy 打分并在约 260 个受控 Agent 任务比较后续行动；tool output、action 和 observation 不作为同类可删推理。局部奖励与 token 节省不能证明所有历史推理无用；任务状态若已写到 file/tool artifact，删 reasoning 的代价可能较小。第75章已明确 raw handles、versioned state、paired-state replay 与“压缩执行状态不可仅看语义”，所以结论为**已有覆盖**，不追加同义段落。

**北京时间 2026-09-24 补窗证据**

### [CC-OPD: Counterfactual Constraint-Conditioned On-Policy Distillation](https://arxiv.org/html/2609.27421v1)

§3.1–3.2、§4.1/4.5（Eq. 8、Tables 1–3）用同一 student rollout 在冻结 teacher 上对照完整提示与每次仅删一项约束，再将有界差异加回 OPD。与一次全删相比，逐一留缺会给高阶交互不同权重，不是每条约束的独立正确性标签。HIR-16K、两组 Qwen、七项指令评估中 LOO 的均值高于全删和随机子集；不保证每项均胜，也依赖可无歧义删去的文本 span 与 teacher 的 token 概率接口。每样本随约束数增加 teacher 评分，省梯度步不等省墙钟。Ch29 已承载同 rollout 的受控 teacher 条件对照，留作具体配方证据。

### [RL Starts before RL: On Policy Distillation for Better Reinforcement Learning](https://arxiv.org/html/2609.28145v1)

精确 v1 §3–6、Table 2、App. A/C/D：同一初始 Qwen3-8B 或 Qwen3-VL-8B，固定后续 GRPO 数据、verifier、采样和优化设置。VL 分支仅在 student 生成轨迹上出现 RKL 蒸馏后领先、随后被 FKL 反超；换 teacher 生成轨迹，RKL 两阶段均领先。文本设置 Base/OPD 的诊断 Pass@64 接近，后续分不同；这不是全阶段预算匹配实验，teacher 对齐与保留熵只是可能解释。Ch29 已要求按预算受控的后续 RL 而非只按 SFT/Pass@k 选初始化，未再加入单任务经验作通则。

### [UECR-GRPO: When and Where to Trust the Teacher](https://arxiv.org/html/2609.28385v1)

精确 v1 §4.1.1/4.2、§5 Tables 2–3、App. B/D：PUU 把路径 teacher/anchor 分数与 verifier reward 先合并，再以同组均值/尺度做归一；ECR 对 verifier 派生分量按全词表 teacher entropy 校准并作响应内零和、保符号处理，证明仅到 clipping 前该分量。路径目标定理的 token 和不等实现的长度归一均值。两组 Qwen3 非思考数学对照五项 Avg@12 平均差 +0.89/+0.56 个百分点，部分任务仍偏好旧基线；组件消融只在 1.7B，不支持任意教师或真实过程正确性。已在 Ch33 定点补入排名权威、局部信用分责与回退。

### [Distilling Sequential Computation in Transformer Language Models](https://arxiv.org/html/2609.27233v1)

v1 §3.2–3.4/Fig. 2、§4 Tables 1–4：7M–50M 代理模块训练以逼近冻结 LM 的 span 后续行为，prefill 可直接替换匹配 n-gram，decode 在 span 已计算后回退对应 KV、以前缀和合并 embedding 重算。比较预测分布、PPL 和任务成绩；极端 token reduction 不等实际服务成本，GPT2-XL 等切片退化，不证明语义保真。Ch45 明记 commit text 与活动 KV 分离（系统采用约束），并要求用原 tokens 与完整执行身份作兼容重算，而非将近似 cache 当精确恢复。

### [What Looks Like a Capability Limit in Vision-Language Models Is a Readout Limit](https://arxiv.org/html/2609.27408v1)

v1 §3.2–3.5、§4 Tables 1–2 与附录：冻结同一问题与语义候选，分别改答案选项描述和题干里的 cue；对错配词名/坐标的同一响应分别给两套分，避免把凭词名恢复当坐标已读。200 张 COCO 图、九宫格时 Qwen3-VL-4B 文字到像素选项 68.5%→20.0%，把像素只作输入 cue 的差仅 3.5 个百分点且未显著；GPT-4o 等反例和解析条件须保留。是 Ch66 的答案表示审计实例，不证明视觉能力不变或坐标通用受损。

### [Predicting Quantization Price for Selecting PTQ Configurations Before Deployment](https://arxiv.org/html/2609.28270v1)

v1 §2–4、App. B.1/B.9、C/D：全精度参考附近的 forward KL 展开将输出误差协方差和下游曲率绑定；实用 trace score 还用各层可分和近各向同性的约化，不是逐配置都精确。OPT-125M/Qwen3-0.6B 校 KL 近似，Llama 1B/3B/8B 比较变换、粒度、位宽；8B 位宽分配 AMQ 更强，不能从部分 PPL 或任务改善外推低延迟。固定候选集、Fisher/backward 校准、部署 layout/kernel 与成品回归各自计费；Ch49 现有校准与可部署格式联合选择不由此替换。

### [PointCast: One World Model for Rigid, Articulated, and Deformable Object Manipulation](https://arxiv.org/html/2609.28393v1)

v1 §III–IV、Tables I–V：每点对应来自模拟器或 tracker，轨迹监督与共享 DiT 架构在不同物体体制分别训练 checkpoint；不是同一权重通用。逐点损失利于 cloth/rope 等，但 rigid 反侧偏向形状基线；真实遥操作只测预测误差，MPC 控制实验是四个模拟任务，不能当实机闭环。跟踪、各 regime 训练与单步采样分别计费；保留 Ch25 原有 observation identity 与真实动作后果分责。

### [MemBodied: Recurrent Associative Memory for Vision-Language-Action Models](https://arxiv.org/html/2609.28256v1)

v1 §3.2–3.6、§4 Tables 1–2/Fig. 2：先读旧的关联记忆与初始帧 anchor 生成动作，再以本轮信息更新下次可见的状态；每个 rollout 清空。RMBench 五项较无状态及 frame stack 更好，匹配本地训练设置不等端到端计算等价；LIBERO Object/Spatial 有小幅反退，少量真机切片不能保证历史紧要事实一直可取。固定 token 预算和初始 anchor 已属 Ch26 读取条件；作者特定写规则与延迟比较保留作 report。

### [TACT: Neither Silence nor Overlap Is Failure](https://arxiv.org/html/2609.27372v1)

v1 §§III–V（特别是 IV.B/C/E）：6 类意图用逐集标注加校准 judge 的后验近似；将静默作为无应答概率质量，与在声明窗口内的有符号 onset 一起评价，权重从训练 dyad 的 FTO 分布拟合。9,728 个片段、11 系统的局部排名和与人分数相关性并非在线交互延迟或真实意图；propriety 针对声明的预测分布及参考标签。Ch66 已区分 listener intent、continue/adapt/yield 与 timing，保留本篇定量协议不扩成书稿通则。

### [LOCKR: A Hidden-State Trajectory-Guided Planner for Detecting and Repairing Stable-but-Wrong Lock-In](https://arxiv.org/html/2609.27220v1)

v1 §§3–5/附录 D：先用匹配表面稳定度的正误样本测试单点与历步 hidden 读出，再按验证阈值启动局部重掩码候选并选择。两种 diffusion LM、三个数学基准上，五个自然评估设置增益 2.21–5.37 个百分点，但仅对白盒且达到 early-lock 门的例子触发，且额外训练、状态和候选 branch 都要计费。观察不能授锁定由同一内部机制产生，亦无任意生成任务的 SLO。

### [RecCAR: All modalities are equal, but video is more equal](https://arxiv.org/html/2609.27901v1)

v1 §§3.2–3.3/4：两向 attention 先投到对同一视频 token 的条件对应，再以 stop-gradient 固定已较稳的一向，对另一向作 KL 正则。视频–动作、视频–音频联合生成在作者报告的解剖及同步代理上改善；代理不等真实因果对应，有限任务、已有配对数据与额外微调耗费限制迁移。未由此宣称所有联合 DiT 模态不对称或替代 Ch24 的条件依赖合同。

### [Stable Geometry with Divergent Task Evidence for Efficient Long-Horizon Agent Compression](https://arxiv.org/html/2609.27332v1)

v1 §§4–6/附录 C：相同保留块数的几何覆盖对照和按相似度、recency、长度匹配的替换控制区分了几何与下一动作可用证据；Top-3 retention 0.31→0.69，质心相似度在显示精度下仍约 0.98，不能称统计等效。WorkBuddyBench/DeepSeek-V4-Flash 的 combined tokens 含 embedding 开销，其减少不是生产 wall time 或任意任务正确性。Ch75 已要求测动作/工作状态、版本及实际 continuation，而非只比较压缩前后语义。

### [The Joule Point: an Energy-Optimal Operating Point for AI Inference](https://arxiv.org/pdf/2609.27926v1)

PDF v1 §§3–7/9：按固定 workload、batch、precision 扫 cap；A100/A10G 的高负载曲面给出卡级代理，降低每推理能耗须接受单请求变慢或更多卡来维持总吞吐；L4 受最小 cap 限制改走锁频，T4 扫描不足不参与拟合。fleet 是测量曲线的回放，不是生产 vLLM。板卡能量不等整机，局部功率最优不等租赁/站点总成本最优。Ch70 已区分工作点、目标机校准、SLO 和全部费用；不录固定最佳百分比。

### [ZO-COSMO: Index-Free One-Hop Mixing for Decentralized Zeroth-Order Optimization](https://arxiv.org/html/2609.27199v1)

v1 §§3–4/实验：把共享支持保持平均与边局部匹配分开，pairwise 对齐只授当前边的一跳通信，不能替代同时全邻居混合的坐标前提。合成比较与八逻辑 Qwen LoRA worker 在同 payload 下区分编码、调度与估计相关性，但未测真实跨节点端到端通信、dense LLM 收敛/吞吐。依赖相同坐标、方向/支持同步和目标噪声条件；仅作 TRAIN-DISTRIBUTED-TRAINING 的有界替代证据。

### [From Reasoning Strings to Partial Orders: Verifier-Certified Rule Transport](https://arxiv.org/html/2609.27833v1)

v1 §§3–5：同一中间状态重放相邻两种顺序，均有效且终态等价才证局部交换，拒绝/终态改变另立 anti-diamond。ProofWriter/CLRS/Lean leave-one-out 固定配置、无搜索的留出实验 64.53→77.60%，主要由 Lean 拉动；No-Orbit 消融与完整方法无清晰差异，不能把收益归给精确 orbit 概率聚合。状态 canonicalization 与 verifier 是前提，工具/开放语言一般无该同义证书；两侧执行和标注都付费。

### [Dissecting Advantage-Guided Post-Training for Vision-Language-Action Policies](https://arxiv.org/html/2609.28161v1)

v1 §§III–V：固定离线数据与 actor，先用子任务进度比较 critic 输出的 pair 排序，再按组处理可比性，最后仅为候选组合训练/部署 actor；与终局成败不能互代。四个双臂任务比较受测 TD、组内校准及连续加权；最终进度/成功改善不代表全面交叉消融，也不是离线分能代替真机或安全验收。较少真机组合换代理误差，保留实际任务的保守验收。

### [Giving Credit Where It's Due: Redundancy-Aware Learning for Efficient Reasoning](https://arxiv.org/html/2609.27156v1)

v1 §§4–5 用 LLM judge 注释 DAG 后从答案回传结构权重，单独用 gold-answer token likelihood 的逐步差为 efficacy 代理并重分配 GRPO 信用。两个 7B、四个数学任务的控制支持指定设置下更短且更准，但图与 gold 似然不能证明步骤的真实因果必要性或未知答案时的可用性。图标注、额外 teacher scoring 及 rollout 费用未由 token 减少抵消；只作 Ch33 既有子轨迹信用与独立终局约束的局部旁证。

### [Qwen Code v0.24.4-nightly.20260923.d0cd622a68](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.4-nightly.20260923.d0cd622a68)

[官方 release](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.4-nightly.20260923.d0cd622a68) 的发布字段是 2026-09-23T22:00:39Z，早于 npm。比较 [v0.24.4](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.4)：旧版已有 managed-runtime attestation 相关接入，本事件的 #12506 是独立 worker 职责，不另算首次发明；#12475/#12515 把群组 sender 准入和已存在共享会话的操作者授权分开检查，证明运行时身份不授业务动作权限。只确认发布/PR 的声明与边界；工具部署状态、失败回退、适用客户端和生产隔离未复现。本日不把其它文档/clipboard/打包修复重计，也不提供规避或漏洞复现。

### [Kimi Code 2.1.1](https://github.com/MoonshotAI/kimi-code/blob/main/apps/kimi-code/CHANGELOG.md#211)

[官方技术 changelog](https://github.com/MoonshotAI/kimi-code/blob/main/apps/kimi-code/CHANGELOG.md#211) 的 2.1.1 将 #4013 记录为对 2.1.0 工作区信任边界加固的回滚、#4015 将工作区/配置 watcher 默认恢复开启；官方 [发行说明](https://github.com/MoonshotAI/kimi-code/blob/main/docs/en/release-notes/changelog.md#211-2026-09-24) 与 npm exact package 2026-09-24T07:27:15.480Z 一致落窗。不能把 2.1.0 的全部认证假设平移到 2.1.1，也不能据一条回滚说失去所有隔离；需要对实际 pin 的版本重做防御性信任/配置回归。未复现漏洞、未运行包。

### [DENSE v2: Distilling Agent Trajectories into Evidence-Grounded Shortcut Trees](https://arxiv.org/html/2609.21423v2)

v2 是 [v1 已审家族](../21/README.md#4-证据与知识整合)的当窗 Replacement。此处只核 §4.6/Fig. 5、Appendix A.5：固定原反馈构造/接收模型，在 Terminal-Bench 2.1 标为 hard 的子集做三轮反馈；DENSE 相比 Self-reflection 的四模型累计通过提高，但指标是允许若干次中至少成功一次，不等最终一次通过或可传递质量提升；hard subset、配对 coverage、额外各轮反馈与执行成本都限制外推。原 v1 中独立重跑及证据归因不改，不采方法自己被优化、可持续自治或普遍省成本的结论。

### [DreamAvoid v2](https://arxiv.org/html/2605.11750v2)

原 [v1](https://arxiv.org/html/2605.11750v1) 已有关键期触发和候选预测；本窗 Replacement 增加 §5 RoboTwin 及 App. C.1.1/C.3.3/F 的留出阈值、失败来源与统计。四类真实任务的 80 个留出视频用模型标注接触前窗口作参考，默认阈值事件 precision 76/82，phase recall 76/80；调高阈值减少发起次数却漏更多关键期，两分母不能合并。模型标注非物理真值，模拟新基准、控制成功、触发信号覆盖和闭环安全不能互代，未证明生产控制场景或其尾延迟。Ch26 既有主动规划与实际控制回退分责不变。

## 5. 缺口与下一步

补窗已完成候选审阅、Books 处置及独立成稿复核，普通待办为零。外部保留项不构成正面证据，只待具体原件恢复时重开，不扩张候选或重跑整月。

本窗终态保留项不用于正面证据、Books 或无遗漏断言。每项的定点重开条件如下；等待外部原文不阻塞其他已完成材料，也不允许把受阻候选写成零命中。

- **Meta / MaD-RL**：[官方出版页](https://ai.meta.com/research/publications/mad-rl-matching-distributions-for-calibrating-llms-with-reinforcement-learning/)仍只显示 September 24，缺日期口径和能证明当天正文已可访问的原件，当前下载仍失败。同作者/同题 [arXiv v1](https://arxiv.org/html/2609.31644v1) 已恢复，但 [官方 09-29 New](https://arxiv.org/catchup?subject=cs.LG&date=2026-09-29) 与 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2609.31644) 仅证明较晚 arXiv 公告，09-12 Submitted 不是公开。故本日不列、不评分、不入 Books。若取得可靠时区/日期口径下的 Meta 发布正文、早期公开快照或同期官方链接，只定点核真实首发；较晚 arXiv 公告线索不回填本日。
- **混元动态 Research**：按平台停止限制不复访或换入口，不作补窗零新增依据。仅以后明确允许且有 09-24 可验日期与原始正文/可信清单时定点重开，和其余证据隔离。
- **Qwen 空内容页**：09-24 页面仅日期与 0 words，缺标题和正文身份；如官网恢复标题/正文，定点核 event time、贡献和首次公开家族，不从空壳反推新研究。
- **MiMo Blog / MiniMax Agent 子目录**：前者文章卡片缺发布日期，后者是不可列举目录壳；官方条目若出现可验证的本窗时刻和正文，定点补查。它们不支持“所有官方渠道均无新内容”的断言。

题摘级排除而非未审候选：`2609.30123` 的 skill→状态机/trace replay 被第81章现有 typed workflow 与回放 gate 承载；`2609.29661` 与已公开 `2608.20845` 属 ingest-time fact compilation 同家族；`2609.30094` 的主动会话隐私探测是有用的测试切片，但核心最小暴露/opaque handle 控制已在第72章，不能将本窗受测话题漂移外推为跨会话 Memory 泄漏。`2609.29499` 的 [作者上传正文](https://www.researchgate.net/publication/413630880_Task-Aware_Spectral_Pruning_A_Mixture-of-Masks_Framework_for_Efficient_LLM_Inference)标示 08-26 已有完整预印本；09-25 arXiv New 非其首次公开，本日不评分或入 Books，后续只回查原 owner 日的多任务 mask 机制。若原文后续提供相反的具体机制，只重开对应材料，不把“名字不同”当新家族。Google 09-24 视频综述引用的更早论文也不在本窗重新评分。

## 6. 复核

复核者：独立复核（非作者）

结论：通过

独立重查 17 个 arXiv New 与 2 个 Replacement 的公告身份，核 release 与 package 日期、代表性正反例及冻结前30条。UECR 只支持裁剪前 verifier 分量及组排名权限分责，UMIM 明确近似 KV 与已提交文本不同步改写；Ch33、Ch45 和既有 Google 事件的 Ch72 实际写入及相邻逻辑均通过写后复核。DENSE 累计尝试与单次通过、DreamAvoid 标注触发与真实控制各自不混算。Meta 当日正文可见性与目录限制保留，不计入被核实的发布。原窗口日期值与候选未移动。

原滚动窗的独立与机器复核完整保留在[原档案](../_sources/daily-20260925/baseline-before-supplement-20261121.md)。当时非作者 `/root/semantic_audit` 验收了旧窗来源、候选、Books 及相关排除；复用原有效结果，不代表本次补窗已经验收。
