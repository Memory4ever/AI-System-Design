# Daily Research — 2026-09-17

**规范：** V3
**窗口：** 2026-09-16T09:00:00+08:00 ～ 2026-09-17T09:00:00+08:00
**窗口说明：** 按 2026-11-21 用户授权，只补查前一完整北京时间自然日的遗漏和实质新事件；保留原滚动窗、原 25 项的日期、评分、链接和有效证据。
**补充窗口：** 2026-09-16 ～ 2026-09-16
**冻结候选日期：** [补查前原报告](../_sources/daily-20260917/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T22:50:17+08:00

## 1. 结论

增量补查处理 7 个材料家族：3 篇首发论文、3 项重要修订和 1 个正式发行版本。LoopSpec 与 ECHO 的价值不在接受 token 数本身，而在同一目标下如何调度提议和验证；SAVLA 对照区分了动作头的等变约束与视觉归一化的误差。三项修订分别纠正了安全评估对照、同体积残差编码的排序，以及评分器格式缺陷对近阈值判决的影响。Qwen Code v0.24.0 核对的是相对同日预发行版实际增加的用量记账和媒体接入合同，不重复计算预发行已有变更。

原滚动窗的 25 项历史证据与处置保留：22 项深入、3 项标准，13 项整合、12 项已有覆盖；旧漏斗及逐项依据见[原报告](../_sources/daily-20260917/baseline-before-supplement-20261121.md)和[筛选记录](../_sources/daily-20260917/screening-ledger.md)。新增 7 项作者审阅均完成（3 项标准、4 项深入）；LoopSpec 波前调度的长期论点已有承载，其余只报告范围明确的方案、修订或版本事实，本次未改 Books。

官方 RSS 已恢复 OpenAI 原日期保留项的公开时间：北京时间 09-17 01:00，虽在旧滚动窗，却不在本次补充窗，不增列。混元动态 Research 仍保持既有停止；另有 1 项论文的早期手稿公开性未能判定，单独隔离。新增处置已通过独立终审。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 逐项换算北京时间，补充窗 4 条为广告、采用或用量/组织调查；补定位两条 09-17 凌晨的发布 | 已检查 | 原日期缺口已解决；晚于补充窗的框架见 §5 |
| SRC-ANTHROPIC | Research / News 相邻日期与 [Claude API 发行记录](https://platform.claude.com/docs/en/release-notes/overview#september-1-2026)；Fable/Mythos 5.1 的 API 正式发行已在 09-01，15 日介绍不是再发行，17 日 Science 范围外 | 已检查 | 限可见入口 |
| SRC-GOOGLE-AI | DeepMind / Google Research RSS 各 100 条，核 Gemini canonical、API 发行和早版能力，Retrieve-for-Train 解读回到原论文及前日记录 | 已检查 | 两条均不产生新机制候选；详见补查原始记录 |
| SRC-META-AI | 官方 Research/Blog 与 09-15～17 主题定点查找，未定位当日相关新事件 | 已检查 | 限公开可见/可索引入口 |
| SRC-QWEN | [模型博客](https://qwen.ai/blog)、npm 两件制品及两个发行标签，精确版本比较后只保留 v0.24.0 的有效差额 | 已检查 | 未安装或独立复现发布产物 |
| SRC-DEEPSEEK | 官网与 API 更新相邻事件，[V4.1-Flash](https://api-docs.deepseek.com/news/news260910/) 为 09-10；相邻的旧型号服务说明不构成当窗新机制 | 已检查 | 限可见入口 |
| SRC-MOONSHOT | Kimi Platform Blog、npm 窗内无制品、官方 kimi-cli 发行列表覆盖本窗，未见新发布增量 | 已检查 | 限可见入口 |
| SRC-TENCENT-HUNYUAN | 原滚动窗检查结论保留；本次遵守既有平台停止，不打开动态 Research、相关路径或镜像 | 受阻 | 不支持本次无遗漏判断；仅待平台限制经正式渠道解除后定点复核 |
| SRC-ZAI | Research 目录、发布说明、官方项目发布与窄日期查询，GLM-5.3-Flash 正式原文 08-26 | 已检查 | 未定位当窗新机制 |
| SRC-BYTEDANCE-SEED | Research/Public Papers（9 月相邻刊出 09-01、09-19）及相关仓库发布；核火山模型表的 `260915` 制品，并非 09-16 首发证明 | 已检查 | 版本名和产品用例不作日期/性能证据 |
| SRC-BAIDU-ERNIE | ERNIE 技术博客、官方仓库 release 和窄日期查询 | 已检查 | 未定位当窗新机制 |
| SRC-XIAOMI-MIMO | 官方模型页和技术主题定点查询；仅见日期相近的控制台故障线索，非研究或版本事件 | 已检查 | 限可见入口 |
| SRC-MINIMAX | 中英文博客、Agent Tech Blog 和官方项目相邻 release；未见当窗项目相关新材料 | 已检查 | 限可见入口 |
| SRC-ARXIV | 官方 09-16 Catchup 的 12 类按主题有界查漏、核 New/Cross/Replacement 并与相邻已审家族去重；本次 3 项首发、3 项重要修订 | 已检查 | [一项](https://arxiv.org/abs/2609.15995v1) 的较早手稿公开性受阻，见 §5；不把列表当候选全集 |

## 3. 候选与判断

前 25 行的公开时间照录原滚动窗，不重新归属；原记录去重的 17 个家族也不重评分。自 LoopSpec 起的 7 行为北京时间 09-16 的本次增量；重要修订只列受影响的版本，不重复计算家族评分。详见[查漏与定点证据](../_sources/daily-20260917/SUPPLEMENT_20261121.md)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Latent Undertow](https://arxiv.org/abs/2609.15994v1) | 2026-09-17T08:00:00+08:00 | hidden-state probe 对普通拼写扰动并不稳健，且 KV suffix fork 可利用扰动衰减恢复检测；3+3+2=8 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [The Immutable Past](https://arxiv.org/abs/2609.16073v1) | 2026-09-17T08:00:00+08:00 | mutable RAG 的旧事实不是更多 top-k 可解决的问题，而需要 temporal dominance 与 contradiction GC；3+3+2=8 | 深入完成 | 已有覆盖：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md) |
| [Z-Loss Backward Geometry](https://arxiv.org/abs/2609.16179v1) | 2026-09-17T08:00:00+08:00 | 相同 forward penalty 可经 head/router、tied embedding、reduction 与 optimizer 传输成不同更新；3+2+2=7 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [Anatomy of Associative Recall](https://arxiv.org/abs/2609.16183v1) | 2026-09-17T08:00:00+08:00 | matched-state 分解把 recurrence 类别差异收窄为 convolution、transition 与 curriculum/interference；3+2+3=8 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md) |
| [The World Model Hardware Accelerator](https://arxiv.org/abs/2609.16244v1) | 2026-09-17T08:00:00+08:00 | diffusion 的静态 shape/step schedule 改变 accelerator 的控制流与语义验收契约；3+2+2=7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Early-Bird Decoding](https://arxiv.org/abs/2609.16450v1) | 2026-09-17T08:00:00+08:00 | dLLM 用 learnable variable block 与 position-aware parallel unmasking提前提交低熵簇；2+3+2=7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [On the Importance of Gating](https://arxiv.org/abs/2609.16540v1) | 2026-09-17T08:00:00+08:00 | SSM 的短上下文 memorization 与长上下文 ICL 可分离，gating 决定是否走捷径；3+2+3=8 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md) |
| [Divergence Timing and Cumulative Disagreement under KV-Cache Eviction](https://arxiv.org/abs/2609.16617v1) | 2026-09-17T08:00:00+08:00 | KV eviction 的累计误差应从首次 divergence 分解，而非只看最终答案或局部 token；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [DeepShare](https://arxiv.org/abs/2609.16682v1) | 2026-09-17T08:00:00+08:00 | 多租户 GPU sharing 把 deficit、reclaimability、预测式抢占与 interference placement 置于同一 assurance contract；3+3+2=8 | 深入完成 | 整合：`PLATFORM-GPU-SCHEDULER` [Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md) |
| [World Models for Embodied Intelligence](https://arxiv.org/abs/2609.16697v1) | 2026-09-17T08:00:00+08:00 | Plausible→Controllable→Actionable 把 world model 评价从视频逼真度推进到干预与行为收益；3+3+3=9 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [The Latent That Never Was](https://arxiv.org/abs/2609.16745v1) | 2026-09-17T08:00:00+08:00 | ACT 的 CVAE ablation 复跑没有支持原有 drop，暴露 latent 使用与训练预算混淆；3+2+2=7 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Embedding Backward Compatibility](https://arxiv.org/abs/2609.16875v1) | 2026-09-17T08:00:00+08:00 | 新 embedding 不能只追求新空间效果，还要显式保留旧库可比性与迁移 contract；3+3+2=8 | 深入完成 | 整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) |
| [OptiPrime](https://arxiv.org/abs/2609.16898v1) | 2026-09-17T08:00:00+08:00 | private inference 的 protocol choice、encoding、memory movement 与 accelerator 不能分层独立优化；3+3+2=8 | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Reward-Compatible Temporal Credit](https://arxiv.org/abs/2609.16937v1) | 2026-09-17T08:00:00+08:00 | token-local on-policy distillation 与 sequence reward 的时间归因不一致，需要 reward-compatible temporal mixing；3+2+3=8 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md) |
| [FlexEE](https://arxiv.org/abs/2609.17008v1) | 2026-09-17T08:00:00+08:00 | offloading 下 early exit 必须同时满足 KV compatibility 与 lossless verification 才能减少层执行和权重搬运；3+3+2=8 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [EviScope](https://arxiv.org/abs/2609.17081v1) | 2026-09-17T08:00:00+08:00 | paired counterfactual evidence 将正确答案拆成 support、conflict、abstention 与 source-use 行为；2+3+2=7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [After the Party](https://arxiv.org/abs/2609.17274v1) | 2026-09-17T08:00:00+08:00 | skill registry 的 privilege 证据普遍存在，且三个 scanner 在 61,990 项上的敏感度和判定严重分歧；3+3+2=8 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Mo' Models, Mo' Problems](https://arxiv.org/abs/2609.17306v1) | 2026-09-17T08:00:00+08:00 | 扩大异构模型池可能使 MAS 低于最强单模型，同族选择比盲目 diversity 更稳；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md) |
| [Where Should a Document Live](https://arxiv.org/abs/2609.17346v1) | 2026-09-17T08:00:00+08:00 | context、KV representation 与 parameter adaptation 形成准确率、压缩、检索和遗忘的条件分支，不存在单一赢家；3+3+2=8 | 深入完成 | 整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) |
| [XPACE](https://arxiv.org/abs/2609.17372v1) | 2026-09-17T08:00:00+08:00 | shared video backbone 联合 action prediction 与 simulation，并用自生成 recovery 轨迹反哺 policy；3+3+2=8 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Belief State Geometry In-Context](https://arxiv.org/abs/2609.17376v1) | 2026-09-17T08:00:00+08:00 | HMM 控制环境中的线性可解码与 steering 干预支持 ICL 近似 belief-state update，但外推受限；2+2+2=6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md) |
| [SlotDiT](https://arxiv.org/abs/2609.17414v1) | 2026-09-17T08:00:00+08:00 | object-centric slot 把 diffusion latent 从像素/VAE 压缩推进到显式实体状态并改善机器人任务完成率；3+2+2=7 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Never Stop Thinking](https://arxiv.org/abs/2609.17416v1) | 2026-09-17T08:00:00+08:00 | continuous-time Agent 需要 interrupt/resume orchestration，且 judge reward 会反向伤害真实完成，verifiable shaped reward 才有效；3+3+3=9 | 深入完成 | 整合：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [World Model Science](https://arxiv.org/abs/2609.17419v1) | 2026-09-17T08:00:00+08:00 | 长时 Agent 需用 trajectory dynamics 诊断 local-valid/global-wrong、stress avalanche 与 metastable belief，而非只看 terminal reward；3+3+2=8 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [PhysStream](https://arxiv.org/abs/2609.17521v1) | 2026-09-17T08:00:00+08:00 | streaming video generation 用 online structured scene memory 与 velocity increment 实现 mid-generation physical control；3+2+2=7 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [LoopSpec: Pipelined Self-Speculative Decoding for Looped Transformers](https://arxiv.org/html/2609.17184v1) | 2026-09-16 | 不同 token 的递归深度可同批流水；较深的有条件第二提议在测得的部分配置抵消浅提议误差，接受指标未必代表墙钟收益；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) 的 Looped LM 波前和目标提交 |
| [ECHO: Early-layer Collaborative Hierarchical Orchestration with Bonus Logits in Speculative Decoding](https://arxiv.org/html/2609.17241v1) | 2026-09-16 | 让浅层和末层 logits 分频反馈到后续候选树；消融显示移除反馈可使部分接受指标上升却降低速度；2+1+2=5 | 标准完成 | 仅报告：受限的候选刷新及性能对照 |
| [SAVLA: Symmetry-Aware Vision-Language-Action Models for Robotic Manipulation](https://arxiv.org/html/2609.16641v1) | 2026-09-16 | 在相同冻结视觉骨干下分别核对图像归一化与等变动作头；旋转轴、视角形变和遮挡限制收益；2+1+2=5 | 标准完成 | 仅报告：有限旋转协议与已知接口分工的局部对照 |
| [Qwen Code v0.24.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.0) | 2026-09-16 | 相对当日预发行，Goal 开始持久计入直接前台子任务和 verifiers 的观测用量，主线媒体接入保留单独开关和有作用的准备取消边界；2+2+1=5 | 深入完成 | 仅报告：版本计费与接入边界 |
| [HoloAegis v2](https://arxiv.org/pdf/2608.08485v2) | 2026-09-16 | 重要修订：撤回无法追溯的分域数据和旧形式上界，用同冻结测试及预锁阈值重跑，收窄检测器与不必要拒绝判定的能力比较；不重复评分（未见旧评分） | 深入完成 | 仅报告：修订特定评估，不作通用安全保证 |
| [Activation-Weighted Seeded Residual Coding for Low-Bit LLM Weight Repair v2](https://arxiv.org/html/2608.23144v2) | 2026-09-16 | 重要修订：同父骨干和字节预算下多校准种子重跑，修正 v1 的 PPL 排序并分开任务准确率与波动；不重复评分（未见旧评分） | 深入完成 | 仅报告：同开销质量对照，不证明内核或端到端性能 |
| [Off-Target Effects of Response-Style Alignment in a Korean 27B Language Model v2](https://arxiv.org/html/2609.11291v2) | 2026-09-16 | 重要修订：识别评分器格式误判、旧响应不可完整重算，并限制跨检查点身份主张；不重复评分（未见旧评分） | 深入完成 | 仅报告：保留评估限制，不批准近阈值通过 |

## 4. 证据与知识整合

逐项证据位置、机制、实验合同、未证明内容与 owner 比较见[证据笔记](../_sources/daily-20260917/evidence-notes.md)；Books 的串行写入顺序见[Books 队列](../_sources/daily-20260917/books-queue.md)。这里仅保留三条跨材料演进关系。

### [Latent Undertow](https://arxiv.org/abs/2609.15994v1)

采用 arXiv v1 并按 `深入完成` 路径核对方法、评价与限制；作者阶段支持的最小结论是：hidden-state probe 对普通拼写扰动并不稳健，且 KV suffix fork 可利用扰动衰减恢复检测。逐项证据位置见[证据笔记](../_sources/daily-20260917/evidence-notes.md)，最终 Books 处置按[队列](../_sources/daily-20260917/books-queue.md)串行完成。

### [The Immutable Past](https://arxiv.org/abs/2609.16073v1)

采用 arXiv v1 并按 `深入完成` 路径核对方法、评价与限制；作者阶段支持的最小结论是：mutable RAG 的旧事实不是更多 top-k 可解决的问题，而需要 temporal dominance 与 contradiction GC。逐项证据位置见[证据笔记](../_sources/daily-20260917/evidence-notes.md)，最终 Books 处置按[队列](../_sources/daily-20260917/books-queue.md)串行完成。

### [Z-Loss Backward Geometry](https://arxiv.org/abs/2609.16179v1)

采用 arXiv v1 并按 `深入完成` 路径核对方法、评价与限制；作者阶段支持的最小结论是：相同 forward penalty 可经 head/router、tied embedding、reduction 与 optimizer 传输成不同更新。逐项证据位置见[证据笔记](../_sources/daily-20260917/evidence-notes.md)，最终 Books 处置按[队列](../_sources/daily-20260917/books-queue.md)串行完成。

### [Anatomy of Associative Recall](https://arxiv.org/abs/2609.16183v1)

采用 arXiv v1 并按 `深入完成` 路径核对方法、评价与限制；作者阶段支持的最小结论是：matched-state 分解把 recurrence 类别差异收窄为 convolution、transition 与 curriculum/interference。逐项证据位置见[证据笔记](../_sources/daily-20260917/evidence-notes.md)，最终 Books 处置按[队列](../_sources/daily-20260917/books-queue.md)串行完成。

### [The World Model Hardware Accelerator](https://arxiv.org/abs/2609.16244v1)

采用 arXiv v1 并按 `深入完成` 路径核对方法、评价与限制；作者阶段支持的最小结论是：diffusion 的静态 shape/step schedule 改变 accelerator 的控制流与语义验收契约。逐项证据位置见[证据笔记](../_sources/daily-20260917/evidence-notes.md)，最终 Books 处置按[队列](../_sources/daily-20260917/books-queue.md)串行完成。

### [Early-Bird Decoding](https://arxiv.org/abs/2609.16450v1)

采用 arXiv v1 并按 `深入完成` 路径核对方法、评价与限制；作者阶段支持的最小结论是：dLLM 用 learnable variable block 与 position-aware parallel unmasking提前提交低熵簇。逐项证据位置见[证据笔记](../_sources/daily-20260917/evidence-notes.md)，最终 Books 处置按[队列](../_sources/daily-20260917/books-queue.md)串行完成。

### [On the Importance of Gating](https://arxiv.org/abs/2609.16540v1)

采用 arXiv v1 并按 `深入完成` 路径核对方法、评价与限制；作者阶段支持的最小结论是：SSM 的短上下文 memorization 与长上下文 ICL 可分离，gating 决定是否走捷径。逐项证据位置见[证据笔记](../_sources/daily-20260917/evidence-notes.md)，最终 Books 处置按[队列](../_sources/daily-20260917/books-queue.md)串行完成。

### [Divergence Timing and Cumulative Disagreement under KV-Cache Eviction](https://arxiv.org/abs/2609.16617v1)

采用 arXiv v1 并按 `标准完成` 路径核对方法、评价与限制；作者阶段支持的最小结论是：KV eviction 的累计误差应从首次 divergence 分解，而非只看最终答案或局部 token。逐项证据位置见[证据笔记](../_sources/daily-20260917/evidence-notes.md)，最终 Books 处置按[队列](../_sources/daily-20260917/books-queue.md)串行完成。

### [DeepShare](https://arxiv.org/abs/2609.16682v1)

采用 arXiv v1 并按 `深入完成` 路径核对方法、评价与限制；作者阶段支持的最小结论是：多租户 GPU sharing 把 deficit、reclaimability、预测式抢占与 interference placement 置于同一 assurance contract。逐项证据位置见[证据笔记](../_sources/daily-20260917/evidence-notes.md)，最终 Books 处置按[队列](../_sources/daily-20260917/books-queue.md)串行完成。

### [World Models for Embodied Intelligence](https://arxiv.org/abs/2609.16697v1)

采用 arXiv v1 并按 `深入完成` 路径核对方法、评价与限制；作者阶段支持的最小结论是：Plausible→Controllable→Actionable 把 world model 评价从视频逼真度推进到干预与行为收益。逐项证据位置见[证据笔记](../_sources/daily-20260917/evidence-notes.md)，最终 Books 处置按[队列](../_sources/daily-20260917/books-queue.md)串行完成。

### [The Latent That Never Was](https://arxiv.org/abs/2609.16745v1)

采用 arXiv v1 并按 `深入完成` 路径核对方法、评价与限制；作者阶段支持的最小结论是：ACT 的 CVAE ablation 复跑没有支持原有 drop，暴露 latent 使用与训练预算混淆。逐项证据位置见[证据笔记](../_sources/daily-20260917/evidence-notes.md)，最终 Books 处置按[队列](../_sources/daily-20260917/books-queue.md)串行完成。

### [Embedding Backward Compatibility](https://arxiv.org/abs/2609.16875v1)

采用 arXiv v1 并按 `深入完成` 路径核对方法、评价与限制；作者阶段支持的最小结论是：新 embedding 不能只追求新空间效果，还要显式保留旧库可比性与迁移 contract。逐项证据位置见[证据笔记](../_sources/daily-20260917/evidence-notes.md)，最终 Books 处置按[队列](../_sources/daily-20260917/books-queue.md)串行完成。

Books owner 校正为 `AGENT-RAG`：具体落在 Ch76「Embedding Upgrade 是兼容性迁移，不只是新空间更准确」，与 freshness/index lifecycle 相接；Ch12 只保留 token/sentence embedding 边界和 handoff。

### [OptiPrime](https://arxiv.org/abs/2609.16898v1)

采用 arXiv v1 并按 `深入完成` 路径核对方法、评价与限制；作者阶段支持的最小结论是：private inference 的 protocol choice、encoding、memory movement 与 accelerator 不能分层独立优化。逐项证据位置见[证据笔记](../_sources/daily-20260917/evidence-notes.md)，最终 Books 处置按[队列](../_sources/daily-20260917/books-queue.md)串行完成。

### [Reward-Compatible Temporal Credit](https://arxiv.org/abs/2609.16937v1)

采用 arXiv v1 并按 `深入完成` 路径核对方法、评价与限制；作者阶段支持的最小结论是：token-local on-policy distillation 与 sequence reward 的时间归因不一致，需要 reward-compatible temporal mixing。逐项证据位置见[证据笔记](../_sources/daily-20260917/evidence-notes.md)，最终 Books 处置按[队列](../_sources/daily-20260917/books-queue.md)串行完成。

### [FlexEE](https://arxiv.org/abs/2609.17008v1)

采用 arXiv v1 并按 `深入完成` 路径核对方法、评价与限制；作者阶段支持的最小结论是：offloading 下 early exit 必须同时满足 KV compatibility 与 lossless verification 才能减少层执行和权重搬运。逐项证据位置见[证据笔记](../_sources/daily-20260917/evidence-notes.md)，最终 Books 处置按[队列](../_sources/daily-20260917/books-queue.md)串行完成。

### [EviScope](https://arxiv.org/abs/2609.17081v1)

采用 arXiv v1 并按 `深入完成` 路径核对方法、评价与限制；作者阶段支持的最小结论是：paired counterfactual evidence 将正确答案拆成 support、conflict、abstention 与 source-use 行为。逐项证据位置见[证据笔记](../_sources/daily-20260917/evidence-notes.md)，最终 Books 处置按[队列](../_sources/daily-20260917/books-queue.md)串行完成。

### [After the Party](https://arxiv.org/abs/2609.17274v1)

采用 arXiv v1 并按 `深入完成` 路径核对方法、评价与限制；作者阶段支持的最小结论是：skill registry 的 privilege 证据普遍存在，且三个 scanner 在 61,990 项上的敏感度和判定严重分歧。逐项证据位置见[证据笔记](../_sources/daily-20260917/evidence-notes.md)，最终 Books 处置按[队列](../_sources/daily-20260917/books-queue.md)串行完成。

### [Mo' Models, Mo' Problems](https://arxiv.org/abs/2609.17306v1)

采用 arXiv v1 并按 `标准完成` 路径核对方法、评价与限制；作者阶段支持的最小结论是：扩大异构模型池可能使 MAS 低于最强单模型，同族选择比盲目 diversity 更稳。逐项证据位置见[证据笔记](../_sources/daily-20260917/evidence-notes.md)，最终 Books 处置按[队列](../_sources/daily-20260917/books-queue.md)串行完成。

### [Where Should a Document Live](https://arxiv.org/abs/2609.17346v1)

采用 arXiv v1 并按 `深入完成` 路径核对方法、评价与限制；作者阶段支持的最小结论是：context、KV representation 与 parameter adaptation 形成准确率、压缩、检索和遗忘的条件分支，不存在单一赢家。逐项证据位置见[证据笔记](../_sources/daily-20260917/evidence-notes.md)，最终 Books 处置按[队列](../_sources/daily-20260917/books-queue.md)串行完成。

### [XPACE](https://arxiv.org/abs/2609.17372v1)

采用 arXiv v1 并按 `深入完成` 路径核对方法、评价与限制；作者阶段支持的最小结论是：shared video backbone 联合 action prediction 与 simulation，并用自生成 recovery 轨迹反哺 policy。逐项证据位置见[证据笔记](../_sources/daily-20260917/evidence-notes.md)，最终 Books 处置按[队列](../_sources/daily-20260917/books-queue.md)串行完成。

### [Belief State Geometry In-Context](https://arxiv.org/abs/2609.17376v1)

采用 arXiv v1 并按 `标准完成` 路径核对方法、评价与限制；作者阶段支持的最小结论是：HMM 控制环境中的线性可解码与 steering 干预支持 ICL 近似 belief-state update，但外推受限。逐项证据位置见[证据笔记](../_sources/daily-20260917/evidence-notes.md)，最终 Books 处置按[队列](../_sources/daily-20260917/books-queue.md)串行完成。

### [SlotDiT](https://arxiv.org/abs/2609.17414v1)

采用 arXiv v1 并按 `深入完成` 路径核对方法、评价与限制；作者阶段支持的最小结论是：object-centric slot 把 diffusion latent 从像素/VAE 压缩推进到显式实体状态并改善机器人任务完成率。逐项证据位置见[证据笔记](../_sources/daily-20260917/evidence-notes.md)，最终 Books 处置按[队列](../_sources/daily-20260917/books-queue.md)串行完成。

### [Never Stop Thinking](https://arxiv.org/abs/2609.17416v1)

采用 arXiv v1 并按 `深入完成` 路径核对方法、评价与限制；作者阶段支持的最小结论是：continuous-time Agent 需要 interrupt/resume orchestration，且 judge reward 会反向伤害真实完成，verifiable shaped reward 才有效。逐项证据位置见[证据笔记](../_sources/daily-20260917/evidence-notes.md)，最终 Books 处置按[队列](../_sources/daily-20260917/books-queue.md)串行完成。

### [World Model Science](https://arxiv.org/abs/2609.17419v1)

采用 arXiv v1 并按 `深入完成` 路径核对方法、评价与限制；作者阶段支持的最小结论是：长时 Agent 需用 trajectory dynamics 诊断 local-valid/global-wrong、stress avalanche 与 metastable belief，而非只看 terminal reward。逐项证据位置见[证据笔记](../_sources/daily-20260917/evidence-notes.md)，最终 Books 处置按[队列](../_sources/daily-20260917/books-queue.md)串行完成。

### [PhysStream](https://arxiv.org/abs/2609.17521v1)

采用 arXiv v1 并按 `深入完成` 路径核对方法、评价与限制；作者阶段支持的最小结论是：streaming video generation 用 online structured scene memory 与 velocity increment 实现 mid-generation physical control。逐项证据位置见[证据笔记](../_sources/daily-20260917/evidence-notes.md)，最终 Books 处置按[队列](../_sources/daily-20260917/books-queue.md)串行完成。

### 静态执行计划 → 运行时资源合同 → 端到端验收

World Model accelerator 说明规则 shape/step schedule 可以换取专用执行效率，但 synthesis 与局部 P&R 不能证明真实 denoising trajectory 正确；DeepShare 又把共享 GPU 的 entitlement、可回收性、抢占风险和 interference 放进同一 assurance contract；OptiPrime 与 FlexEE 则分别显示 privacy protocol、memory movement、early exit 与 KV compatibility 不能由局部层独立决定。共同结论不是某个实现更快，而是 execution plan 必须绑定硬件/runtime identity、跨层状态约束和端到端验收；作者配置不能外推成普遍性能排序。

### “更多状态” → “有身份的状态” → “可提交、可回滚的状态”

mutable RAG、embedding migration、KV eviction、working-memory materialization 与 interruptible workflow 都在处理可变状态，但问题不只是容量。旧事实需要 supersession，embedding 升级需要旧索引兼容，KV 近似需要记录首次 divergence，按需 materialization 必须可回到原始 evidence，长时任务则要保存可恢复的 orchestration/effect state。因此优化对象应从“保存更多 token/cache”转成“维护带来源、版本、owner 和 commit 边界的可变状态”。作者实验仍局限于各自 workload，不能据此选择统一存储层或通用回收策略。

### 单体结果评价 → 系统轨迹评价 → 可恢复执行

EviScope 用成对反事实 evidence 区分 support、conflict、abstention 与 source-use；World Model Science 将 local-valid/global-wrong 等失败放回 trajectory；Never Stop Thinking 再把评价与 interrupt/resume、verifiable reward 和真实完成状态相连。技术演进不是“再加一个 benchmark”，而是把 evidence owner 从最终答案扩展为 trajectory、environment transition、tool effect 与 workflow commit。现有证据证明了若干测量缺口，但没有证明 learned judge、轨迹诊断或 orchestration harness 已形成通用可靠性保证。

### [LoopSpec: Pipelined Self-Speculative Decoding for Looped Transformers](https://arxiv.org/html/2609.17184v1)

v1 §4.2–4.3、§5–6、附录 B/D/G：同一共享 block 将不同 token 的浅层提议与完整深度验证同批推进；浅提议不确定时才开更深候选，经级联验收后由完整深度提交。作者给出 greedy、sampling 的算法与理想算术论证，不等于任意 BF16 执行顺序的逐 token 重放。§6 的 SGLang、单张 RTX PRO 6000 Blackwell、BF16、batch=1 结果只计 prefill 后至生成结束；Raven 中更浅提议可提高按循环步计的接受效率，同时因为分支初始化和前后层计算使实测增速降低。§6.3 的二次提议／门控消融支持这项局部取舍，不证明通用工作负载下的最优深度、高并发 SLO 或立即可部署。Ch48 已有 Looped LM 波前、在途状态回滚及数值边界，第二提议是该条件的一个实验分支。

### [ECHO: Early-layer Collaborative Hierarchical Orchestration with Bonus Logits in Speculative Decoding](https://arxiv.org/html/2609.17241v1)

v1 §4.1–4.4、§5.1–5.4、附录 A.4/B.8：浅层高频提议／暂验，较深阶段复用暂存状态完成权威验证；浅层与末层 logits 分别反馈候选树，不能当作替代目标验收。单卡（Llama 7B/8B 等用 RTX 3090、13B 用 A40）、Spec-Bench/HumanEval/GSM8K 对比 PLD、LayerSkip、TokenRecycling 等；表 2 在 Llama-2-7B 上移除 logits 反馈后，个别任务的每轮接受数反增但速度下降，故不能用接受数代替墙钟净收益。主实验使用早退适配权重；未早退适配的补实验不能代表全部模型，主表的 batch、数值精度、逐数据集输入输出长度和 SLO 未完整披露。仅报告候选刷新策略、受控对照和失败边界，不给有限精度等价、端到端性能或线上结论。

### [SAVLA: Symmetry-Aware Vision-Language-Action Models for Robotic Manipulation](https://arxiv.org/html/2609.16641v1)

v1 §IV–V、表 II/IV/VI：冻结同一视觉语言骨干和匹配训练条件，将图像近似变回标准视角，同时将随坐标变换的状态条件交给类型化的等变 flow 动作头。LIBERO-Goal 绕重力轴受控旋转（−30° 至 +30°）下，原 GR00T N1.5、重渲染旋转增强及完整法各为 41.5%、74.5%、90.4%；移除归一化/仅使用归一化的结果都较弱，给真实标准视图比给精确角度更能弥补误差。更大旋转和 SO-101 小规模真机试验改善较弱，说明视差/视野与近似前端仍限制可用范围；这不是任意 SO(3) 变换的系统保证。Ch26 已有坐标归一化、语义不变与动作协变的分责；本例的视觉 oracle、受限旋转协议和局部增益仅报告。

### [Qwen Code v0.24.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.0)

[同日 preview 到稳定版的差异](https://github.com/QwenLM/qwen-code/compare/v0.23.5-preview.0...v0.24.0)显示，内容绑定审批、恢复来源与 ACP 准入/空闲回收已在 preview，Bash Hook 变化也早见前一日报，不重新采用为本版新机制。稳定版的 [#11998](https://github.com/QwenLM/qwen-code/pull/11998) 把直接前台子任务与验证的已观察用量归入父 Goal，恢复不重复收已记账用量；实测是作者在隔离通道中以确定性模拟服务验证的记账变化，不是实际账单，不覆盖嵌套/后台或不能回报用量的失败。升级后同一上限可以更早触发收尾。另 [#12019](https://github.com/QwenLM/qwen-code/pull/12019) 将可选媒体管线接入主线，保留默认关闭、bare 不启用与发出推理前取消准备的边界；作者只用本地隔离上传/推理协议替身验证，不证明真实提供商、跨平台与线上表现。本次未安装或复现；仅报告版本行为及迁移边界。

### [HoloAegis v2](https://arxiv.org/pdf/2608.08485v2)

精确 v2 PDF 首页修订说明、§4.2/4.7–4.8 与表 8–9：相对 [v1](https://arxiv.org/abs/2608.08485v1)，删除无可追溯原始记录的细域数字，替换跨论文基线，按共同冻结测试、验证集锁定阈值和 bootstrap 区间重跑。新版支持的是分类口径和数据域决定比较结果：毒性与不必要拒绝的模型排序不同，同一检测分数不代表不同安全义务。锚点使用有标签基准子集，不是普遍零样本；撤回的旧上界不再引用，修订后的经验比率也不是普遍理论保证。只记录评估口径与适用边界，不报告可用于规避的操作细节；不据作者切片替代真实系统审计。

### [Activation-Weighted Seeded Residual Coding for Low-Bit LLM Weight Repair v2](https://arxiv.org/html/2608.23144v2)

相对 [v1 §4.2](https://arxiv.org/html/2608.23144v1#S4.SS2)，v2 §4.1–4.3 表 2 的关键增量是固定 Qwen2.5-3B / RTN-INT4-SDQ 父骨干、108 张矩阵、49,245,876 B sidecar 后，以 10 个校准种子复核编码器比较。VQ 在平均 PPL/KL 略好，seeded 编码在六任务准确率更好且 PPL/KL 种子间波动更小；不再沿用 v1 的最佳 PPL 结论。这里是序列化和重构后的模型质量对照，比较器是作者同目标匹配的实现，不等于原系统复现；全模型有效 bpw 高于修复作用域的 bpw，加载验证也不是 packed-kernel 性能证据。仅修正这组数值排序，不引入普适量化规则。

### [Off-Target Effects of Response-Style Alignment in a Korean 27B Language Model v2](https://arxiv.org/html/2609.11291v2)

精确 v2 版本说明、正文关于 KoBBQ 固定权重、选项轮换与局限（对照 [v1](https://arxiv.org/abs/2609.11291v1)）：评分器错误会把一类无效回复归作合法选项，旧记录未保留全部原始响应，修正发布代码后仍无法还原受影响比例或重新计算历史统计；修订表格数值没有更新，LoRA 初始化种子也未固定。保留窄结论：固定 Qwen3.8-27B 衍生检查点上，选项格式足以使靠近阈值的评估判决不稳定，原分数不能用作稳健通过证据。不能声称误判已量化、模型安全改善，或在 KoBBQ 之外仍满足所谓身份不变。这是特定评分器和评估协议的纠错，未出现需要改写的 Books 论点。

## 5. 缺口与下一步

本次没有普通待办。原 13 项写入和 12 项覆盖已由旧滚动窗独立复核；本次没有 Books 写入。

本窗终态保留项不用于正面证据、Books 或无遗漏断言。以下列明定点重开条件：

- [Bias Audits Detect Bias but Disagree on Ranking](https://arxiv.org/abs/2609.15995v1)：确认 arXiv 公告在 09-16，另见 07-09 旧源码手稿；该提交当时是否公开没有独立见证，不能将 arXiv 公告冒充内容首次公开。只在取得带日期的公开快照、当时仓库可见性或作者可核验首发说明后重开。
- 混元动态 Research：既有停止约束持续，不访任何相关入口或镜像。仅在该限制经正式渠道解除且获准后定点恢复，不以旧报告或无响应代替覆盖证明。

窗外线索，不阻塞增量判断：

- [Our framework for reporting model misalignment](https://openai.com/index/model-misalignment-reporting-framework/)：原精度缺口由[官方网站 RSS](https://openai.com/news/rss.xml)关闭；原值 `Wed, 16 Sep 2026 17:00:00 GMT` 为北京时间 09-17 01:00。属于旧滚动窗但不属于本次唯一补充窗；只保留供对应自然日补查的独立线索，不扩旧窗、不采用六个关联案例。
- [WholeBodyWAM 初始项目页](https://github.com/wholebodywam/wholebodywam.github.io/blob/cf87dfd40a3d0a0d53f448e4f6abf29dedf5f949/index.html)已在 09-15 北京时间公开同核心的方法和实证对照；09-16 的 arXiv v1 不作为首次内容重新评分。原归属线索交 09-16 Daily，不修改该日。

## 6. 复核

原滚动窗复核：独立非作者通过，旧范围和证据原样见[原报告 §6](../_sources/daily-20260917/baseline-before-supplement-20261121.md#6-复核)。

复核者：独立复核（非作者）
结论：通过

复核来源停点、当日三项官方 New、三项具名 Replacement 与同日 Qwen 发布差额；保留较早公开原件和当时可见性未证的区别。RSS 的 UTC 17:00 实为北京时间次日，原滚动窗不移入本补窗。LoopSpec 对照 Ch48 的波前、提议/验证区分，本次不改 Books；量化排序与评分器纠偏仅适用于作者设置，不证明内核净收益、普适通过或已能重算。原 25 行、原有效证据、原窗口保持；格式、链接、限定差分通过。列明的目录及日期限制不作为覆盖完整证明。
