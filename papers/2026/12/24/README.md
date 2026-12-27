# Daily Research — 2026-12-24

**规范：** V3
**窗口：** 2026-12-23 ～ 2026-12-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-24T09:08:44+08:00

## 1. 结论

本窗只处理北京时间 12 月 23 日：57 个候选家族，其中 48 个新入选家族、9 个已有家族的重要制品、扩展或修订；28 项深入、29 项标准审阅。arXiv 日榜计数只说明实际发现范围，不是候选数。周四无到期周报。

两条推理机制落实到书稿：Ch48 分开可以验证提交的短前缀和只指导专家权重搬运的长预测；Ch54 在借用 GPU 间链路以前，先按主机 NUMA 方向核 KV 的真实数据路径与取回优先级。另按官方撤回定点解除一处 Ch66 证据依赖；保留独立支持的相邻论证。GLM-5.4 本窗发布的是权重制品和可核部署配方，不是循环架构的首次公开。来源缺口见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/news/research/?display=list)与[新闻 RSS](https://openai.com/news/rss.xml)由 12-23 Animating worlds 回到 12-21 Voyager；[Codex 发布](https://github.com/openai/codex/releases)核 0.180.0 稳定版、.180 alpha.28～29 与 .181 alpha.1～9 两侧。 | 已检查 | Animating worlds 只演示可编辑产物，未提供机制或匹配对照；稳定与预览的具体增量已核；Help Center 退役条目的日期限制见 §5。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)与[News](https://www.anthropic.com/news)12-23 Golden Library 至 12-21 模型与对齐；[Claude Code](https://github.com/anthropics/claude-code/releases)与 [npm](https://registry.npmjs.org/@anthropic-ai%2Fclaude-code)核 .355～.357。 | 受阻 | .356、.357 窗内，但均只公开通用修复，无可核系统差额。Golden Library 的可核时间线见 §5。 |
| SRC-GOOGLE-AI | [DeepMind Publications](https://deepmind.google/research/publications/)、[News](https://deepmind.google/blog/)、[Gemini API](https://aistudio.google.com/docs/changelog)近端；[Research RSS](https://research.google/blog/rss/)从 12-23T15:21:10Z 的 NMR，到 12-22T15:57:40Z 的 Shopping。 | 受阻 | 窗内 RSS 条目属于科学应用；通用 [Pubs](https://research.google/pubs/)目录没有可复查的日级时间序，不据此称全机构无发表。 |
| SRC-META-AI | [Research](https://research.meta.ai/)、[FAIR 论文入口](https://ai.meta.com/results/?content_types%5B0%5D=publication) HTTP 200 可读，头部可见 12-18、11-12、11-04；[Muse 发行](https://github.com/meta-models/muse-inference/releases)无从 rc7 到本窗的新标签。 | 已检查 | 可定日近期卡片和具名补查，未取得可逐日分页核验的完整 FAIR 目录，见 §5。 |
| SRC-QWEN | [英文 JSON](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)与[中文 JSON](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=zh-CN)各 42 项，按 `extra.date` 检查，近端 Qwen-SVG 12-10→Qwen4-Max 11-16；[Qwen Code](https://github.com/QwenLM/qwen-code/releases)夹窗 .31.0→.31.0-nightly.20261222。 | 已检查 | Qwen3.5 Base/Flash 与 HappyOyster 1.5 的邻窗线索不能按资讯索引日期入选；[#21645](https://github.com/QwenLM/qwen-code/pull/21645)旧 nightly 和 .31.0 稳定版已公开，本窗目标文件相同；[#21800](https://github.com/QwenLM/qwen-code/pull/21800)核心代码与说明 12-22 已公开，未把 nightly 包装另算新设计。 |
| SRC-DEEPSEEK | [官方新闻](https://www.deepseek.com/en/news/)与[API 更新](https://api-docs.deepseek.com/zh-cn/updates/)上沿 12-14；[Harness](https://github.com/deepseek-ai/deepseek-harness/releases)从 12-17 的 rc.4 至窗内 rc.5、0.4.0-alpha.1。 | 已检查 | rc.5 的 PowerShell 可选参数与展示修复无新设计；alpha 只采用正式说明能核到的兼容边界。 |
| SRC-MOONSHOT | [研究](https://www.kimi.com/en/blog/)从 K3.2 Flash 12-22→K3.1 Pro 10-24；[平台博客](https://platform.kimi.com/blog)可见上沿 2025-11-07；[Kimi Code](https://github.com/MoonshotAI/kimi-code/releases)核前一 canary、本窗 canary 和稳定 CLI／Desktop。 | 已检查 | 模型网页非本窗新证据，既往 steering 预览不算首发。 |
| SRC-TENCENT-HUNYUAN | [暂停记录](../_sources/daily-20261204/DISCOVERY.md)，未打开主站或替代路径。 | 受阻 | 只在用户明确解除暂停后定点查官方「全部」。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)从 11-22 的 GLM-5.4 到 08-26；[模型更新](https://docs.z.ai/release-notes/new-released)与 [ZCode](https://zcode.z.ai/en/changelog)查头部到 12-08；[官方权重制品](https://huggingface.co/zai-org/GLM-5.4)查确版。 | 已检查 | 12-23 发布制品不重复记为 11 月架构首发。 |
| SRC-BYTEDANCE-SEED | [Models](https://seed.bytedance.com/en/blog_list/models?view_from=research)近端 12-14、11-30；[Research Blog](https://seed.bytedance.com/en/blog_list/research?view_from=research)、[论文新序](https://seed.bytedance.com/en/public_papers)上沿 11-14、11-08；[VeOmni](https://github.com/ByteDance-Seed/VeOmni/releases)至 v0.1.15（12-09）。 | 已检查 | 可见目录无当日技术首发，关联论文以官方原件与 arXiv 确版归并。 |
| SRC-BAIDU-ERNIE | [研究](https://ernie.baidu.com/zh/research/)置顶 11-11，列表到 11-09、11-05；[模型仓库](https://github.com/PaddlePaddle/ERNIE/releases)上沿 2025-06-30。 | 已检查 | 不按构建/导航变动认定研究事件。 |
| SRC-XIAOMI-MIMO | [模型、Paper、Blog](https://mimo.xiaomi.com/)检查可见论文/博客近端；[MiMo Code](https://github.com/XiaomiMiMo/MiMo-Code/releases)上沿 11-27。 | 已检查 | 限官方可见的研究目录及发布。 |
| SRC-MINIMAX | [英文研究](https://www.minimax.io/blog)和[中文研究](https://www.minimax.cn/blog)从 12-22 产业合作到 12-16 技术文；[Agent Tech](https://code.minimax.io/docs/techblog)近端 11-17→11-05；[OpenAgentCore](https://github.com/MiniMax-AI/OpenAgentCore/releases)上沿 12-21 v0.28。 | 已检查 | 产业合作未提供系统对照，网页 dateModified 不作研究首发。 |
| SRC-ARXIV | [12 个分类的官方 New／Cross／Replacement 日榜及停止点](../_sources/daily-20261224/ARXIV.md)；按注册表主题核题摘、精确版本、撤回与前序家族。 | 已检查 | 限当日约定主题与具名补查；不把全域宽列表当逐篇审阅。 |
| SRC-OPENREVIEW | 对有具名早稿可能的多模态成果定点查官方作者 note、读者权限与 [ICLR 当季公开日说明](https://iclr.cc/Conferences/2027/AuthorGuidelines)；[排除记录](../_sources/daily-20261224/ARXIV.md#代表排除与修订依据)。 | 已检查 | 仅具名去重，未扫整届会议；不能证明 PDF 逐字相同或不存在其他更早稿。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Codex 0.180.0／0.181 alpha.1–9](https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.9) | 2026-12-23 | 同族重要修订，不重复评分；把输入受理身份与重复文案分离，SDK 保持 JavaScript 接口但换成有明确终态的运行协议 | 深入完成 | 仅报告：Ch81／Ch84，既有对象与终态分责不变 |
| [DeepSeek Harness dsh-v0.4.0-alpha.1](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.4.0-alpha.1) | 2026-12-23 | 同族重要修订，不重复评分；将辅助任务模型配置、工具注册和持久化接口显式拆开 | 深入完成 | 仅报告：Ch78／Ch84；只采发行与迁移合同 |
| [Kimi Code 2.11.0 与 Desktop 1.8.0](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.11.0) | 2026-12-23 | 同族重要修订，不重复评分；MCP 连接成功不等 catalog 页集已读全，分页失败需显式出现 | 深入完成 | 仅报告：Ch83，固化的工程案例不改协议义务 |
| [GLM-5.4 公开权重](https://huggingface.co/zai-org/GLM-5.4/tree/cd20088dd857fdd2f08cf7a040e7d82a1133e32c) | 2026-12-23 | 同族重要修订，不重复评分（新公开可部署制品）；已有共享层模型进入可自部署制品阶段，权重格式、执行形状与模型行为要分开验 | 深入完成 | 仅报告：Ch17 架构已覆盖，Ch50 具名部署不能替本地复验 |
| [What the Weights Say and What the Model Knows v1](https://arxiv.org/html/2612.35664v1) | 2026-12-23 | 权重方向相似不能代替固定问题上的功能相似度；2+1+2=5 | 标准完成 | 仅报告：Ch30，受限适配诊断 |
| [MiniSkydive: Exploring Open-Source Full-Duplex Agents for Real-Time Computer Use and Interaction v1](https://arxiv.org/html/2612.35593v1) | 2026-12-23 | 把可先执行的动作与动作后验证放在不同节拍；2+2+2=6 | 标准完成 | 仅报告：Ch81，不能推广到不可逆动作 |
| [Are We Done with Multi-Hop RAG? An Evidence-Ladder Audit of Five QA Benchmarks v1](https://arxiv.org/html/2612.35738v1) | 2026-12-23 | 用匹配检索及证据组成对照区分多跳评价缺口；3+2+2=7 | 深入完成 | 仅报告：Ch66，作为现有诊断方法的有限应用 |
| [Does Reinforcement-Learned Reasoning Make LLM Rerankers Generalise? A Reproducibility Study of Rank-R1 v1](https://arxiv.org/html/2612.36112v1) | 2026-12-23 | 同提示同候选预算先测可由配置解释的 rerank 收益；3+2+2=7 | 深入完成 | 仅报告：Ch76，现有固定检索与提示基线，留复现边界 |
| [Human-Grounded User Dynamics for Evaluating and Training Tool-Calling Agents v1](https://arxiv.org/html/2612.36176v1) | 2026-12-23 | 同目标的成功轨迹仍可违反中间约束；3+2+2=7 | 深入完成 | 仅报告：Ch66，已有结果与过程审计分开 |
| [Agreement Is Not Alignment: Measuring Shared Divergence in LLM Judge Panels v1](https://arxiv.org/html/2612.36354v1) | 2026-12-23 | 多数裁判的共享因子不一定是人类参考的共同信号；3+2+2=7 | 深入完成 | 仅报告：Ch66，已有同源偏差和独立人审，具体因子读数有模型假设 |
| [Title Anchors Help, Tested Co-occurrence Edges Do Not: A Component Analysis of LLM-Free Entity Graphs on Wikipedia Multi-Hop Benchmarks v1](https://arxiv.org/html/2612.36692v1) | 2026-12-23 | 标题能当实体锚时，递归传播与一般词共现不等价；2+2+2=6 | 标准完成 | 仅报告：Ch76，具备可命名语料与负对照 |
| [MAG: Unifying Retrieval, Reranking, and Search Planning through Shared Parameters v1](https://arxiv.org/html/2612.37124v1) | 2026-12-23 | 相同权重可按检索阶段分配不同读出深度，后跳检验桥接提供了什么；2+2+2=6 | 标准完成 | 仅报告：Ch76，有限单卡记忆与质量对照 |
| [GhostMatch: Validation-Free Online Batch Selection for LLM Training via Submodular Gradient Matching v1](https://arxiv.org/html/2612.35943v1) | 2026-12-23 | 按当前批的梯度几何选代表，不先完整物化每样本梯度；2+2+2=6 | 标准完成 | 仅报告：Ch27，近似锚点与更新成本需实付 |
| [Nested-MoE: Learning a Model Family Across Memory Budgets from One Pretrained MoE v1](https://arxiv.org/html/2612.37744v1) | 2026-12-23 | 缩小完整专家集以共享内存档，保留验证信号不自动跨档外溢；2+2+2=6 | 标准完成 | 仅报告：Ch21，未证服务容量或普遍权重共享有效 |
| [Nonmonotone Scaling of Best-of-N under Reward Misalignment v1](https://arxiv.org/html/2612.37479v1) | 2026-12-23 | 固定候选分布里，代理排行尾部可多次改变质量趋势；3+2+2=7 | 深入完成 | 仅报告：Ch20，现有搜索预算与评分失配须配对验 |
| [H-OPT: Drafting Beyond Verification for Expert Caching in MoE Inference v1](https://arxiv.org/html/2612.35846v1) | 2026-12-23 | 把可提交的验证前缀与只指挥预取的预测后缀分开；2+2+3=7 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#moe-verification-还要结算-target-expert-expansion) |
| [Sluice: Scheduling Host Memory for KV-Cache Reloads on Multi-GPU Nodes v1](https://arxiv.org/html/2612.36934v1) | 2026-12-23 | 按 NUMA 方向的瓶颈拆放主机 KV，取回请求的延迟比后台 offload 优先；2+3+2=7 | 深入完成 | 整合：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md#扩展层级容量读取窗口与恢复) |
| [Multi-Level Fault Diagnosis for LLM-based Multi-Agent Systems v1](https://arxiv.org/pdf/2612.36100v1) | 2026-12-23 | 在多次配对稽核中区分成员、协议与适配接口的持久故障；3+2+2=7 | 深入完成 | 仅报告：Ch82，已有个体／协议／接口分责，保匹配反例 |
| [ORBIT: Exact Symmetry Reduction for Distributed Training Simulation v1](https://arxiv.org/html/2612.36121v1) | 2026-12-23 | 不保留消息延迟及依赖对称就不能安全缩减模拟 rank；2+2+2=6 | 标准完成 | 仅报告：Ch36，模拟对称性须先核流量假设 |
| [Beyond Token Balance: Chasing the Drifting Optimum of Expert Placement in MoE Serving v1](https://arxiv.org/html/2612.37069v1) | 2026-12-23 | 固定 per-rank token 数仍可能因专家布局改变真实通信与计算；3+2+2=7 | 深入完成 | 仅报告：Ch56，已有设备实耗与 token 代理分账，保 padding、链路和 ready-time 反例 |
| [Characterizing GPU Inter-SM Synchronization in Fused LLM Inference v1](https://arxiv.org/html/2612.37482v1) | 2026-12-23 | 优化跨 SM 同步必须保留发布与复用的可见顺序；3+2+2=7 | 深入完成 | 仅报告：Ch54，周期与正确性需分别验收 |
| [When Does Waiting Save Energy in Interactive LLM Serving? v1](https://arxiv.org/html/2612.36686v1) | 2026-12-23 | 准入能否节能取决于等候策略是否改变空闲卡启动；3+2+2=7 | 深入完成 | 仅报告：Ch56，既有余量判据补一组反转证据 |
| [Dedicated Results Without Dedicated GPUs: Whole-GPU Sharing with Dresha v1](https://arxiv.org/html/2612.37091v1) | 2026-12-23 | 给短测量任务保真正独占的资源窗口而非仅重标时间共享结果；3+2+2=7 | 深入完成 | 仅报告：Ch63，已有 SLO 整卡共享分支，留测量隔离构造 |
| [Fast Kernels Are Not Fast Pipelines: The Kernel Adoption Problem in Small-Batch Inference, and a Verified Structural Composition Layer for On-Device and Physical AI v1](https://arxiv.org/html/2612.35581v1) | 2026-12-23 | 同族重要修订，不重复评分（新论文的实质扩展）；验证优化实际进入运行形态，而非只看 parity 通过 | 深入完成 | 仅报告：Ch49，已有有界 region/捕获与回退，保缺省账本反证 |
| [When Power Is the Limit: Power-Aware Planning for LLM Training and Serving on AMD Instinct GPUs v1](https://arxiv.org/html/2612.35957v1) | 2026-12-23 | P/D 的 cap 与数量布局需按各池实测响应配对选择；3+2+2=7 | 深入完成 | 仅报告：Ch55，已有分阶段 SLO 与交接，保功耗配对限制 |
| [Duet: Harmonizing Compute and Memory Demands for LLM Decoding v1](https://arxiv.org/html/2612.35933v1) | 2026-12-23 | 按权重/状态带宽切阵来重叠不同 microbatch 阶段；2+2+2=6 | 标准完成 | 仅报告：Ch44，模拟的共享算阵与排队分开 |
| [CoverPipe: A New Communication Protocol for Low-Bandwidth Pipeline Parallelism v1](https://arxiv.org/html/2612.36109v1) | 2026-12-23 | 跨 stage 低秩边界给未传方向保独立残差传播路径；3+2+2=7 | 深入完成 | 仅报告：Ch38，保有限流水带宽条件 |
| [Extending Kernel Fusion of Dynamic Shapes in PyTorch v1](https://arxiv.org/html/2612.35687v1) | 2026-12-23 | 用 guard 区分静态成立的 shape 一致与特定签名一致；2+1+2=5 | 标准完成 | 仅报告：Ch49，编译备选与 workload guard 原理适用 |
| [DiffuMamba-H-8B: Efficient Diffusion Language Modeling with a Hybrid State-Space Backbone v1](https://arxiv.org/pdf/2612.36106v1) | 2026-12-23 | 块内并行与块间可缓存状态由同一训练布局保证；3+2+2=7 | 深入完成 | 仅报告：Ch24，块内双向与块间提交已有，新增组合实证 |
| [Post-Training Loops Do Work in Hybrid LLMs v1](https://arxiv.org/html/2612.36244v1) | 2026-12-23 | 共享参数在长度优势、执行 FLOPs 与缓存分责之间交换；3+2+2=7 | 深入完成 | 仅报告：Ch17，与公开循环层架构并列看，不改已有轮次状态所有权 |
| [What Transformer FFNs Never See: Theory, Diagnosis, and Lightweight Remediation v1](https://arxiv.org/html/2612.37213v1) | 2026-12-23 | 某注意头的聚合不保留路由可辨识性，后续仅见输出时无法恢复；2+2+3=7 | 深入完成 | 仅报告：Ch14，有限不可辨识不推广到整个网络 |
| [Counterfactual Ground Truth for Credit Assignment in Agent Trajectories v1](https://arxiv.org/html/2612.35807v1) | 2026-12-23 | 配对重跑为部分决策得到比单次轨迹打标更可识别的 on-policy credit；2+2+2=6 | 标准完成 | 仅报告：Ch33，定点 credit 诊断而非普遍归因 |
| [Averaging, Not Adding: A Second Relevant Passage Can Lower an LLM Reader's Odds v1](https://arxiv.org/html/2612.36181v1) | 2026-12-23 | 证据增量的影响取决于相邻上下文和原弱段，非越多越好；2+2+2=6 | 标准完成 | 仅报告：Ch76，保持证据替换和读出分开 |
| [Rank-Preserving Pruning and the Limits of Aggregate SLOs in Deadline-Constrained Multi-Evidence Retrieval v1](https://arxiv.org/html/2612.36494v1) | 2026-12-23 | 服务延迟指标须同时账实接受和面向客户的完全交付；2+2+2=6 | 标准完成 | 仅报告：Ch56，留按群组端到端送达的验收反例 |
| [Precise but Uncoupled: Do Multi-Agent Systems Correct Errors More Reliably with a Dedicated Reviewer Agent? v2](https://arxiv.org/html/2607.15388v2) | 2026-12-23 | 同族重要修订，不重复评分；撤回所有原按题支出比较并拆开 agent 改写与软件替换 | 深入完成 | 仅报告：Ch80 保已验分责，原报告局部口径另行澄清 |
| [Harness Transferability in LLM Agents: What Transfers, Across What, and How Should We Measure It? v2](https://arxiv.org/html/2612.33451v2) | 2026-12-23 | 同族重要修订，不重复评分；纠正披露评分并分离场景内与跨域复用估计 | 深入完成 | 仅报告：Ch84，受限综整不决定普遍迁移规则 |
| [How Much of a Retrieval Gain Is Noise? v3](https://arxiv.org/html/2612.10224v3) | 2026-12-23 | 同族重要修订，不重复评分；更正模拟开发集人数口径并分两种置信区间 | 深入完成 | 仅报告：保留 12-09 报告已采用的 item 聚类结论 |
| [Progressive Agent Skill Generation via Reinforcement Learning v4](https://arxiv.org/html/2608.01678v4) | 2026-12-23 | 同族重要修订，不重复评分；撤下不匹配的奖励图，新增固定候选的反馈策略对照 | 深入完成 | 仅报告：Ch31，纠正数据与新增对照不一起解读 |
| [ModelOS: Elevating Large Models to First-Class OS Abstractions v1](https://arxiv.org/html/2612.35986v1) | 2026-12-23 | 统一模型对象的活跃／停放状态，但重启与服务承诺分开；2+2+2=6 | 标准完成 | 仅报告：Ch54，专用同信任域原型 |
| [Deploying Qwen3-1.7B on iPhone with Apple Core AI: A Static W8 Implementation and Same-Device Profile Evaluation v1](https://arxiv.org/html/2612.35585v1) | 2026-12-23 | 静态 KV、使用设备和量化编码共变，不由 nominal bit 判速度；2+1+2=5 | 标准完成 | 仅报告：Ch49，端侧比较须先配平部署 |
| [LLM-PTP: A Transparent and Adaptive GPU+PIM Co-Design for LLM Inference v1](https://arxiv.org/html/2612.36251v1) | 2026-12-23 | 把显式数据重排的部分工作换为映射与辨认完成的状态；2+1+2=5 | 标准完成 | 仅报告：Ch54，模拟器不证明已部署 |
| [SFFS: Sparse FlashAttention with FP8 Softmax v1](https://arxiv.org/html/2612.36450v1) | 2026-12-23 | 软最大值相对阈值可有条件省 EXP，整 PV tile 空才省相应乘法；2+2+2=6 | 标准完成 | 仅报告：Ch14，算法计数不等已实现加速 |
| [WattVisor: Stop Paying for Your Neighbor's Watts on Shared GPUs v1](https://arxiv.org/html/2612.35900v1) | 2026-12-23 | 空间分区仍可能共享功率和时钟，配额控制与准入要在排队前验；3+2+2=7 | 深入完成 | 仅报告：Ch71，现有功耗/隔离边界，保实现可行性限制 |
| [LEAH: Jointly Training LLM Agents to Act and Revise Their Harness v1](https://arxiv.org/html/2612.36154v1) | 2026-12-23 | 在同任务条件下区分编辑临时 harness 与执行动作的信用；2+2+2=6 | 标准完成 | 仅报告：Ch84，任务内 overlay 不等平台持久化 |
| [BeliefGraph: Query-Independent Conflict Detection and Resolution for Long-Term Agent Memory v1](https://arxiv.org/html/2612.36217v1) | 2026-12-23 | 把可能跨主题冲突与决定退休旧事实分开；2+2+2=6 | 标准完成 | 仅报告：Ch77，既有 owner/history 分开，留最小探测边界 |
| [Where Low-Bit VLA Policies Fail: Layer Isolation and Conditional Recovery on LIBERO-Spatial v1](https://arxiv.org/html/2612.35884v1) | 2026-12-23 | 用单层污染与在全低位上单层保护拆开因果；3+2+2=7 | 深入完成 | 仅报告：Ch49，组合精度边界不能外推到真实内核 |
| [Alignment-Keyed Replay: Retrieving by Execution Phase to Specialize Vision-Language-Action Models v1](https://arxiv.org/html/2612.36454v1) | 2026-12-23 | 同画面不同动作阶段时，只换可对齐历史的候选键；2+2+2=6 | 标准完成 | 仅报告：Ch26，阶段别名诊断不是通用记忆改造 |
| [PlanSpan: Learning Adaptive Execution Horizons for Vision-Language-Action Models v1](https://arxiv.org/html/2612.36206v1) | 2026-12-23 | 每轮从冻结策略提议的动作块中选择执行多长再反馈；2+2+2=6 | 标准完成 | 仅报告：Ch26，目标成功/调用频次各算 |
| [When World Models Stall: Execution-Conditioned Planning in Latent Space v1](https://arxiv.org/html/2612.37206v1) | 2026-12-23 | 重规划时保存刚失败过的状态，以免重提同一路径；2+2+2=6 | 标准完成 | 仅报告：Ch25，反馈纠正原理已覆盖 |
| [VoxWM: A Self-Evolving Voxel World Model v1](https://arxiv.org/html/2612.37697v1) | 2026-12-23 | 持久可寻址体素记忆能跨不可见区域读写，不等真实世界因果；2+2+2=6 | 标准完成 | 仅报告：Ch25，模拟状态和现实状态分开 |
| [Decouple to Plan, Recouple to Control: Long Horizon Goal Reaching using a World Model v1](https://arxiv.org/html/2612.37544v1) | 2026-12-23 | 先提观察路径，再由动作模型估局部可达方向；2+2+2=6 | 标准完成 | 仅报告：Ch25，不把观察预测当动作协议 |
| [PIVOT: Reference-Calibrated Progress from Vision-Language-Action Representations v1](https://arxiv.org/html/2612.36440v1) | 2026-12-23 | 归一化的相位对齐仍可能在整体失配时显得确定；2+2+2=6 | 标准完成 | 仅报告：Ch26，目标进度须与参考适配分开 |
| [World Representation Policy: Predictive World Modeling for Scalable Robot Learning Beyond Visual Reconstruction v1](https://arxiv.org/html/2612.36783v1) | 2026-12-23 | 视觉输入仍是 RGB，但预测目标可用多种有补充性的非 RGB 特征；2+2+2=6 | 标准完成 | 仅报告：Ch25，目标组合须按行为交付复验 |
| [Mira-Action: Canonical Visual Action Maps for Robotic World Models v1](https://arxiv.org/html/2612.36781v1) | 2026-12-23 | 从可见位置映射到统一 robot surface 坐标，再分设备执行；2+2+2=6 | 标准完成 | 仅报告：Ch26，视频对齐不能代物理状态和安全 |
| [EgoUniVerse: Unified Egocentric World Modeling via Video-Like Embodied Representations v1](https://arxiv.org/html/2612.37754v1) | 2026-12-23 | 在视频、相机与含遮挡身体状态的共同生成中按姿态流形施噪；2+2+2=6 | 标准完成 | 仅报告：Ch25，受控噪声消融的有限反证 |
| [Out of View, Still in Motion: Dynamic Entity Re-entry in Video World Models v1](https://arxiv.org/html/2612.37707v1) | 2026-12-23 | 有历史不代表重入帧正确，按实体出现、身份及后续运动分别验；2+2+2=6 | 标准完成 | 仅报告：Ch25，历史选择和状态因果分开 |
| [Learning to Generalize across Visual Domains for Vision-Language-Action Models v1](https://arxiv.org/html/2612.37227v1) | 2026-12-23 | 首次观察决定本 episode 的适配权重，避免部署时逐步更新；2+2+2=6 | 标准完成 | 仅报告：Ch30，Ch26 消费，不是跨场景永久自学习 |

## 4. 证据与知识整合

### [Codex 0.180.0／0.181 alpha.1–9](https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.9)

稳定 [0.180.0](https://github.com/openai/codex/releases/tag/rust-v0.180.0) 在 12-23 01:47Z；[与 .180 alpha.18 差异](https://github.com/openai/codex/compare/rust-v0.180.0-alpha.18...rust-v0.180.0)不等所有 release notes 机制首次出现。.181 alpha.1 在 12-22 20:43Z，.9 在 12-23 13:02Z，.10 在 16:11Z 已越窗。[#70194](https://github.com/openai/codex/pull/70194)由 core 为非空受理输入分配新 occurrence ID，不以相同文本／客户端 ID 合并，用同一逻辑 ID 关联 UI 与消息；不是跨重试幂等保证。[#70271](https://github.com/openai/codex/pull/70271)保留 SDK run API、每轮启停 app-server 会话，由已存 Thread ID 恢复，区分可重试 error 与 terminal failed；自定义 CLI 要支持新 stdio 合同。[npm @openai/codex-sdk](https://registry.npmjs.org/@openai%2Fcodex-sdk)也有确版 alpha.9，未运行部署。较早的稳定 API 能力不作本次新机制。 [上一条同族记录](../22/README.md)。

同窗较早的 [0.180 alpha.27→.29](https://github.com/openai/codex/compare/rust-v0.180.0-alpha.27...rust-v0.180.0-alpha.29.patch)也核了实质差额：[#70124](https://github.com/openai/codex/commit/d66344e076a485a3e2097364a365dd93a22a14e0)在启用 Instant Interrupt、仍可受理输入且首次排空为空的续轮，在工具准备后、发起模型请求前再次检查晚到 steer；首个 prompt 仍先发送；[#70149](https://github.com/openai/codex/commit/77ddaaf11869615f5ac5adcdd829a6bca12fecd8)重建模型上下文时区分仅展示的 MCP 数据和模型可见结果，保完整历史。两处都是局部路径与回归，不等所有客户端同样合并输入或减少账单 token，归同一 Codex 家族。

### [DeepSeek Harness dsh-v0.4.0-alpha.1](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.4.0-alpha.1)

官方标签 12-23T13:50:08Z；同日 [rc.5](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.3.0-rc.5)主要是参数兼容与 UI。alpha 可按标题、翻译、时间线和独立评审选辅助模型，预设插件分别声明原生／PTC tool registry、持久化新增 capabilities 和删除预留；可见的审批等待状态与执行许可不是一回事。声明提供迁移分界，不证明闭源内部所有调度、原子删除或不同模型间授权可互换。 前次采用范围见 [12-12 v0.3.0-alpha.1](../12/README.md)。

### [Kimi Code 2.11.0 与 Desktop 1.8.0](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.11.0)

本窗 CLI 稳定包 `10:10:57Z`，[Desktop](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.8.0) `10:18:33Z`。[#6762](https://github.com/MoonshotAI/kimi-code/pull/6762)在 [前/今 canary compare](https://github.com/MoonshotAI/kimi-code/compare/000d295...93c9c80)可定位：公开 PR 与合并都在北京 12-22；本窗新事实是 02:20:43Z 的 CLI canary 和同日晚些的稳定分发，不当作代码首发。实现中，同一启动超时覆盖各页，后页失败不静默发布部分目录，循环游标避免卡死，重复名称只保首次；作者测试含 HTTP、SSE 和工具列表变化，不等任意服务都无重复或能取得一致快照。作者同时记录 SDK 对结果 schema 的兼容局限，因此不能把完整枚举当作页间 schema 已一致验证。[#6483](https://github.com/MoonshotAI/kimi-code/pull/6483)旧 preview 已见，稳定版仅为可用性变化；CLI、桌面包装和 canary 不另建家族。 [上一份同族记录](../22/README.md)。

### [GLM-5.4 公开权重](https://huggingface.co/zai-org/GLM-5.4/tree/cd20088dd857fdd2f08cf7a040e7d82a1133e32c)

[初始权重记录](https://huggingface.co/api/models/zai-org/GLM-5.4/commits/main)为 12-23T11:21:22Z，[BF16 制品](https://huggingface.co/zai-org/GLM-5.4-BF16/tree/cc29741e07738f2658a64edb0279031cff54cac4)同日；后续 LICENSE 编辑不是初始工件。厂商[发布回执](https://x.com/Zai_org/status/2135764857261838341)上界为 15:49:57Z，同为北京 12-23。确版 config 给出 26 prelude、28 共享层两遍、24 coda 与 vision config；[vLLM 的部署原件](https://vllm.ai/blog/2026-12-23-glm54-day0)及[具名 recipe](https://recipes.vllm.ai/zai-org/GLM-5.4)分 Blackwell 与 AMD 的 cache 精度、kernel 路径及实际并行方案；权重精度不等 KV 精度，硬件配方不等正式版框架已普遍支持。仅查 manifest、匿名 HEAD 或只读配置，未下载权重或运行 benchmark；[11 月原日报](../../11/24/README.md)仍拥有架构首发与 Ch17 整合。

### [What the Weights Say and What the Model Knows v1](https://arxiv.org/html/2612.35664v1)

§§2–5、Fig.1–3：冻 Gemma-2-2B-IT 的 down_proj，比共享核心与 D2L 独立适配。在虚构实体、定问法和属性分布读出下，权重余弦可能同答案分布相反。不是权重没有事实、替代检索或域外可组合的证明。

### [MiniSkydive: Exploring Open-Source Full-Duplex Agents for Real-Time Computer Use and Interaction v1](https://arxiv.org/html/2612.35593v1)

§3、§5/T6/F4：同模型分开 fast acting 与 post-verification，去掉二者分别改变首动作时延和 OSWorld 结果。静态 OSWorld 不检真实中断，但另有动态任务；不能由快首动作推不可逆操作可跳过许可。

### [Are We Done with Multi-Hop RAG? An Evidence-Ladder Audit of Five QA Benchmarks v1](https://arxiv.org/html/2612.35738v1)

§§3/5.2/7、T3：冻结 reader，每次至多五段上下文，在五组题比较 dense 与词法／状态线索后的检索改善；MuSiQue、2Wiki 同其他三组不同，名称隐藏及证据数量均非充分难度条件。两种受测低位 reader 也用于 judge，不能推出全系统召回或多跳能力已解决。

### [Does Reinforcement-Learned Reasoning Make LLM Rerankers Generalise? A Reproducibility Study of Rank-R1 v1](https://arxiv.org/html/2612.36112v1)

§§5–8、Fig.1、T4–5：BRIGHT 的一组 14B 条件可复现 RL 相对 SFT 的增益，但提示本身有收益，SFT 特定配置也可能退化。7B DL20 小集重排列排序结果不稳，其他时间或对话任务不见一致增益。旧排序器/候选集不能并入同一因果判断。

### [Human-Grounded User Dynamics for Evaluating and Training Tool-Calling Agents v1](https://arxiv.org/html/2612.36176v1)

§§5–7、T4、附录：1,367 个任务—动态行为配对、三个领域，对目标匹配的变化用户与静态条件比较；终态成功内仍见局部规则违反。改训练同仅 SFT 的差距小于同未改基线；150 轨迹盲审下 judge 与人不是完全一致，不推真实用户总体。

### [Agreement Is Not Alignment: Measuring Shared Divergence in LLM Judge Panels v1](https://arxiv.org/html/2612.36354v1)

§3.2、§5/F3、§6.4：比较 judge-judge、judge-human 和 human-human 跨项相关，至少两个人评才可拟共享成分。不同数据中 raw gap 相近可有不同 SDP，后者是模型内的共同方差比例，不是误判率。人类也可能共享偏差；提同意率未必减共享偏差。

### [Title Anchors Help, Tested Co-occurrence Edges Do Not: A Component Analysis of LLM-Free Entity Graphs on Wikipedia Multi-Hop Benchmarks v1](https://arxiv.org/html/2612.36692v1)

§§4/6–8/10、T3–7：三个实体题库上 title edges 有用、词共现非同益；无标题新闻反而落后 dense。使用有限问段闭包且分割不同，不说明通用知识库上需替换稠密检索。

### [MAG: Unifying Retrieval, Reranking, and Search Planning through Shared Parameters v1](https://arxiv.org/html/2612.37124v1)

§3.4、§4/F4/T2–5、App T6：同一后跳 candidate set 下把 cue context 与 query-only 分开，桥接消融并非通用能力。RTX4090 单请求实测，不改全精度、多租户延迟或异构检索器可能更强的边界。

### [GhostMatch: Validation-Free Online Batch Selection for LLM Training via Submodular Gradient Matching v1](https://arxiv.org/html/2612.35943v1)

§§4/5.2/7–8：facility-location 是给定目标的覆盖界，不是 AdamW 迭代或泛化保证。比同类选择器可能省，但作者每步仍可能慢于朴素训练；冷启动 chat 也有反退。

### [Nested-MoE: Learning a Model Family Across Memory Budgets from One Pretrained MoE v1](https://arxiv.org/html/2612.37744v1)

§3.2–3、§4/T4、App T2：前层删减后刷新后层输入才重评，重叠大模型专家梯度仅在小档结果可验证条件下屏蔽。关键对照改进小、GPU 小时增加；BF16 专家权重占用不是端到端吞吐或全部显存。

### [Nonmonotone Scaling of Best-of-N under Reward Misalignment v1](https://arxiv.org/html/2612.37479v1)

§§2–6：IID、固定联合分数下由尾部正负变化约束转折，已知代理—目标关系时的条件池化不是可直接用的无监督算法。几组作者 judge 对照见多转折但不代表全任务或内在真值；预算网格不宜按单峰假设选。

### [H-OPT: Drafting Beyond Verification for Expert Caching in MoE Inference v1](https://arxiv.org/html/2612.35846v1)

§§3.2–3.5/Fig.3、§5：短验证前沿未变，超出前沿的草稿只向分层专家缓存给预取和替换建议，不产生已提交状态；target 仍按实际路由取权重。A40／4090、单 PCIe4 GPU、BF16、小 batch、有限 cache 比例；另付 forecaster 与多草稿，不以缺失权重预测批准提交。 Ch48 写入两种视野的职责、实际路由与失效回退，不采用单一收益倍率。

### [Sluice: Scheduling Host Memory for KV-Cache Reloads on Multi-GPU Nodes v1](https://arxiv.org/html/2612.36934v1)

§§3.3–3.5、Fig.5、§§4.2–4.4/5–6：将 pinned KV 分在各 socket 路径，先本地 ingress 再走 GPU 间链路；使用不同 H2D/D2H 粒度，reload 就绪时可在 chunk 边界让 offload 等待。带宽实验和 8 engine 到达重放分开；需稳定拓扑、缓冲与调度，不能推出多租户吞吐或公平保证。 Ch54 写入分配与队列两层，不把 GPU 中转当新机制。

### [Multi-Level Fault Diagnosis for LLM-based Multi-Agent Systems v1](https://arxiv.org/pdf/2612.36100v1)

§§3–4、T1/4/6、Fig.3：同任务的参考和审核重复执行，分别持成员输出、交付和协议记录；阈值不清时弃权，不强行归因。受控单故障中可定位；配对匹配的 120 个无故障配置无报警，另做覆盖偏移实验才出现无故障误报；先验可改变协议与接口归因，未验证多故障或开放世界。

### [ORBIT: Exact Symmetry Reduction for Distributed Training Simulation v1](https://arxiv.org/html/2612.36121v1)

§III–IV、T I：跨 rank 程序、延迟、接收闭包和本地 tie-break 对称，才可合成被省事件。Lean 模型不是 ASTRA-sim 代码验证；不考虑拥堵的配对吻合，含排队环形配置反证简单缩减。

### [Beyond Token Balance: Chasing the Drifting Optimum of Expert Placement in MoE Serving v1](https://arxiv.org/html/2612.37069v1)

§§4–6、Fig.6/8/13–18：token 数平衡仍可能因 per-expert padding、链路争用和 ready-time 不同而错排。部分延迟重叠不等不均衡总有益；八段 EP8 在 A100/3090 实机，wafer-scale 另为模拟，不外推全天硬件净收益。

### [Characterizing GPU Inter-SM Synchronization in Fused LLM Inference v1](https://arxiv.org/html/2612.37482v1)

§V/VI–IX、T III：权重读取缩短后跨 SM 的发布和交接仍付代价；仅保护一侧的局部次序不足以保证消费及复用。H100 与 B200 的 decode step 和单内核口径不同；有限硬件和受控压力下三种修正路径未见错误，不授完整证明。只保可靠性原则。

### [When Does Waiting Save Energy in Interactive LLM Serving? v1](https://arxiv.org/html/2612.36686v1)

§§2–4、T5：代理只见排队、dispatcher 与输出时点，用等待条件×按占用准入成对拆能耗；等待触发条件不同会反转净节能，且某些高负载持平或变差。四 A800 BF16 的 GPU-only 能耗与 TTFT 尾部独立核，未覆盖供电／制冷和生产硬线。

### [Dedicated Results Without Dedicated GPUs: Whole-GPU Sharing with Dresha v1](https://arxiv.org/html/2612.37091v1)

§§4–6/8：提交 drain 边界与 GPU 内存租赁各有条件，保 resident 状态不等可停已在运行的 kernel。H100/H200 两例与空卡 reference 计时接近，在不约束 KV 容量的变体中尾延迟变差，加限额又降低吞吐；不保证任意系统共享后测值干净。

### [Fast Kernels Are Not Fast Pipelines: The Kernel Adoption Problem in Small-Batch Inference, and a Verified Structural Composition Layer for On-Device and Physical AI v1](https://arxiv.org/html/2612.35581v1)

§§2–3/6/8；[旧稿 2610.24349](https://arxiv.org/html/2610.24349v2#S5)、[原报告](../../10/21/README.md)已有 region/capsule、parity、whole-call gate。新文用 spec、host binding、provider 分层，回退可数值正确却没有走优化，须按实际 capture/replay 条件验真实采用。RTX5090 单 FFN 与一组整管线不同，不证任意任务精度或净延迟。

### [When Power Is the Limit: Power-Aware Planning for LLM Training and Serving on AMD Instinct GPUs v1](https://arxiv.org/html/2612.35957v1)

§§3–4、§7.7–8/T6：同时选池容量、并行配置与功耗 cap，用真实池响应校准；不是按 GPU 数线推。8×MI325X 的 6 个负载×预算配置并非全部达 TTFT p99，和更强的一档 cap 基线差显著缩小；64 GPU 扩展为投影。

### [Duet: Harmonizing Compute and Memory Demands for LLM Decoding v1](https://arxiv.org/html/2612.35933v1)

§§III–IV/VI：切阵让别的 microbatch 的稠密 GEMM 与私有 KV GEMV 重叠，付重复权重读及共享 DRAM。固定 batch 与动态排队时间不是同一分母；综合和仿真不是已测硬件，不含 Prefill。

### [CoverPipe: A New Communication Protocol for Low-Bandwidth Pipeline Parallelism v1](https://arxiv.org/html/2612.36109v1)

§§2.3/3–4、Fig.1–5/App C.2：给低秩瓶颈未传方向另设跨 stage 的直达 residual，对应 forward/backward，只有链路空闲窗能隐藏。索引、额外传输仍计费；极端压缩未恢复未压缩质量，几类模型的受限链路训练不等产线无损。

### [Extending Kernel Fusion of Dynamic Shapes in PyTorch v1](https://arxiv.org/html/2612.35687v1)

§§5–7、T2：ShapeEnv 已证相等与实际到访 shape 的条件相等分开，后者带重编译和 unfused 主路。近期两 GPU 微测在不同尺寸倍率不同，单次 mismatch 的重编译可盖过小收益；没有声称上游已合入或整模加速。

### [DiffuMamba-H-8B: Efficient Diffusion Language Modeling with a Hybrid State-Space Backbone v1](https://arxiv.org/pdf/2612.36106v1)

§§3/5、Fig.1/T3：从头训练 block-causal 混合，过去已完成块的状态可重用，稀疏注意层的 KV 仍随历史增加。单 H100、BF16、batch 1 的 GSM8K 及长度测试没有配平训练 recipe，固定 commit 配方可掉分。

### [Post-Training Loops Do Work in Hybrid LLMs v1](https://arxiv.org/html/2612.36244v1)

§§2–5、Fig.6：固定 thought tokens 时双轮可能得益，等 token 不等 FLOPs；短窗版在 65K 退化。9B/27B 的共享注意缓存加独立递归状态保住大部分收益，不能解读成全无第二轮状态或开销。

### [What Transformer FFNs Never See: Theory, Diagnosis, and Lightweight Remediation v1](https://arxiv.org/html/2612.37213v1)

§§3–4/6、App A/C.4：固定 head 的 V 行秩不足，多种 simplex 权重可以给同一个加权表示，后续 FFN 在只读同一输入时不能区分。多头、residual 与使用其他信息属于不同合同；少量 4-bit 模型的补偿探针不证明任意实现优势。

### [Counterfactual Ground Truth for Credit Assignment in Agent Trajectories v1](https://arxiv.org/html/2612.35807v1)

§§3–7、T1/F3：从相邻保存边界用同策略重跑，条件成功率差反映当前策略和环境；昂贵重跑仅部分步骤差异明确。给错结果可带来相反归因，盲判也不可靠；不从相关或判对符号推贡献大小。

### [Averaging, Not Adding: A Second Relevant Passage Can Lower an LLM Reader's Odds v1](https://arxiv.org/html/2612.36181v1)

§§3–6、App E：以独立能支持答案但较弱的文段替换等长 filler；两段情形与十段含无关文段的影响方向不同。十个受测模型的 greedy 准确率多接近顶端，不能据 logits 变化声称总要丢弃第二份证据。

### [Rank-Preserving Pruning and the Limits of Aggregate SLOs in Deadline-Constrained Multi-Evidence Retrieval v1](https://arxiv.org/html/2612.36494v1)

§§II–V/VII–VIII：有效送达的完整结果与仅在成功响应里算 p99 分开；500ms 重放延迟小群体可丢光而汇总仍快。与较强 adaptive+EDF 的配对区间跨零，排名/tie 上界条件与原分布仍决定可用性。

### [Precise but Uncoupled: Do Multi-Agent Systems Correct Errors More Reliably with a Dedicated Reviewer Agent? v2](https://arxiv.org/html/2607.15388v2)

§§4.1–4.4/T3–4、App B.5：原按题调用和 token 来自累计计数，不可作样本级成本证据。共享答案变化含 selector，agent 在 selector 前实际写出的结果是另一分母；不同运行环境及拆分不等相同内部成本。 [原 07-21 报告](../../07/21/README.md)保留日期并定点澄清旧指标。

### [Harness Transferability in LLM Agents: What Transfers, Across What, and How Should We Measure It? v2](https://arxiv.org/html/2612.33451v2)

§4、App C.1/T16：同 35 研究的披露等级有更正；已覆盖的跨域单元很少。复用 harness 与复用完整历史不是同一策略，且提案/轮次相同不保证应用调用成本配平；分开同组初始与迁入域原生基线。 对比[原 v1](https://arxiv.org/html/2612.33451v1)，未找到旧报告的已采用决策。

### [How Much of a Retrieval Gain Is Noise? v3](https://arxiv.org/html/2612.10224v3)

§§1–3/T1：711 dev queries 对应 71 个场景（仅 64 个每项有 11 个改写），与 3,108／298 的 validation 不同；v3 分 checkpoint 与训练 recipe 层重采样，作者未报数值变化，不拿新表述当独立复算。 [原 12-09 报告](../09/README.md)未用 64 作为独立样本数，不另写书或重跑。

### [Progressive Agent Skill Generation via Reinforcement Learning v4](https://arxiv.org/html/2608.01678v4)

Fig.2(a) 作者说明换成对应实验的奖励数据；§5.3/T5、App D 又增加在同一回退控制中的固定候选 DPO 对照、其他匹配与配对区间。全方法与固定候选对照的 policy/bank 不同，不能把差值归给单独学习器；未独立重建原训练日志。 对比[原 v3](https://arxiv.org/html/2608.01678v3)，未找到已验收旧日报中的采用，未补造历史审阅。

### [ModelOS: Elevating Large Models to First-Class OS Abstractions v1](https://arxiv.org/html/2612.35986v1)

§§3/5：typed Model Objects 以运行时搬迁接口衔接 VRAM、RAM、NVMe，保源数据与当前索引；同一 5090 突发测试与持续超载不同，后者大模型达标很少。毫秒停放不等毫秒唤醒；隔离和安全不从这条原型推导。

### [Deploying Qwen3-1.7B on iPhone with Apple Core AI: A Static W8 Implementation and Same-Device Profile Evaluation v1](https://arxiv.org/html/2612.35585v1)

§§3–5/8：同 iPhone15Pro、Qwen3-1.7B、FP16 compute；静态 W8 路径和 INT4 动态 GPU 路径的短长条件顺序不同。少量重复没有尾延迟结论，ANE trace 证设备参与，不证明总差额均来自其使用。

### [LLM-PTP: A Transparent and Adaptive GPU+PIM Co-Design for LLM Inference v1](https://arxiv.org/html/2612.36251v1)

§§III–IV：双表切换前仍必须使新位置的数据迁移完成，控制面以层级延迟调整 offload。gem5/PIMSimulator 的两模型与长序列对照有限；不同静态／模块组不能混算，不等硅片或真实流量 SLO。

### [SFFS: Sparse FlashAttention with FP8 Softmax v1](https://arxiv.org/html/2612.36450v1)

§§3/6–7：模拟 FP8 E4M3、仍要 QK，受测参考内核需写出中间块反而慢；长 context 和通识子任务的精度差异非零，计数、省能与端到端延迟须分别重验。

### [WattVisor: Stop Paying for Your Neighbor's Watts on Shared GPUs v1](https://arxiv.org/html/2612.35900v1)

§§2–5：H100/B200 同一功耗 cap 的既有 MIG 可观测干扰是实测，按 GPC 计量/DVFS 隔离效果为校准仿真，不是现售能力。保低延迟会损批吞吐，uncore 功率下限可使方案根本不可行。

### [LEAH: Jointly Training LLM Agents to Act and Revise Their Harness v1](https://arxiv.org/html/2612.36154v1)

§§3–5、T1/T3、App C.1：基座 harness 冻结，只改 episode-local overlay，前后各有 value 读出。相同 Qwen3.5-9B rollout 预算的部分设置有收益，编辑、执行和校验仍收费，清空 episode 即不继承。

### [BeliefGraph: Query-Independent Conflict Detection and Resolution for Long-Term Agent Memory v1](https://arxiv.org/html/2612.36217v1)

§§3–5/T2–3：标签图给候选，只有确定性约束与授权主体裁决写回；开发日志和最终比较不能相加。脚本双人场景及手工本体不证明实用一致；LoCoMo 单个打点对照的记忆均落后无记忆。

### [Where Low-Bit VLA Policies Fail: Layer Isolation and Conditional Recovery on LIBERO-Spatial v1](https://arxiv.org/html/2612.35884v1)

§3–5、T1–2/§10：固定初始化及成对 episodes，单层改坏与只保一层是不同干预；同一 Cosmos W4 有恢复而更低精度或换控制模型不必恢复。fake weight-only 在原 dtype 反量化，只测受限闭环，不证明端侧可运行、内存或延迟。

### [Alignment-Keyed Replay: Retrieving by Execution Phase to Specialize Vision-Language-Action Models v1](https://arxiv.org/html/2612.36454v1)

§§III–IV：换检索键不换 VLA 推理；阶段碰撞与合格演示选取分别评。LIBERO 熟悉任务的扰动组提升但对更强时间序基线区间跨零；仿真 phase predicate 不等真机可观测。

### [PlanSpan: Learning Adaptive Execution Horizons for Vision-Language-Action Models v1](https://arxiv.org/html/2612.36206v1)

§§III–IV/T II：用 proprioception 选前缀，MetaWorld 任务同起点比较；并非所有对照都省调用，调用数也非墙钟。理论只在指定玩具设定，未验物理闭环安全。

### [When World Models Stall: Execution-Conditioned Planning in Latent Space v1](https://arxiv.org/html/2612.37206v1)

§4.1/T2、App§13/T XXII：主表把噪声数据与 planner 同时改，冻结 encoder 的配对更接近 isolate。扣回新增重规划成本与显存后，平均/尾延迟方向可不同；latent 距离不是物理进展或终止证书。

### [VoxWM: A Self-Evolving Voxel World Model v1](https://arxiv.org/html/2612.37697v1)

§4.1/T1：短环路和编辑／演化两组对照验证可复取的表示；编辑范围内的匹配不保证泛化，汇总 F1 在试验设定中未显著，不推出无限层级或真实物理。

### [Decouple to Plan, Recouple to Control: Long Horizon Goal Reaching using a World Model v1](https://arxiv.org/html/2612.37544v1)

§§4–5、T5–6：用局部 Jacobian 指引参考轨迹、速度和路径成本；相同模型的直接搜索不一定可用，DROID 一组为仿真而非真机。要求近确定且能局部线性化，输入扰动与训练预算尚有限。

### [PIVOT: Reference-Calibrated Progress from Vision-Language-Action Representations v1](https://arxiv.org/html/2612.36440v1)

§4、T3/6：以未归一的参考匹配贡献衡量回退失配，留一个示范外的校准与邻近排除；同族 LIBERO 的事件诊断和预览成绩分开，不是普遍奖励或物理进度。

### [World Representation Policy: Predictive World Modeling for Scalable Robot Learning Beyond Visual Reconstruction v1](https://arxiv.org/html/2612.36783v1)

§§4.2/4.4、T1：同 backbone 下非 RGB 组合强于部分单目标，加入 RGB 目标不稳定改善；不等 RGB 观测无用。人视角数据仍依赖重投影、补全和动作处理，小时数不等同计算或可替代示范。

### [Mira-Action: Canonical Visual Action Maps for Robotic World Models v1](https://arxiv.org/html/2612.36781v1)

§§3.2/4.7：用 canonical coordinate 加 valid mask 联结视角，可见性改变会影响重建，仍需本体专属 action decoder／solver。两项 G1-D 小样本成立不代表任意机器人可迁移同一指令或精度。

### [EgoUniVerse: Unified Egocentric World Modeling via Video-Like Embodied Representations v1](https://arxiv.org/html/2612.37754v1)

§§4.2–4.5、T4：独立像素噪声可被稠密参数化平均，导致仍以旧 pose 重建；同 backbone 匹配训练步数的消融区分动作预测与联合生成，其他控制基线的 FVD 仍可更好。无接触保真、真机或闭环控制证明。

### [Out of View, Still in Motion: Dynamic Entity Re-entry in Video World Models v1](https://arxiv.org/html/2612.37707v1)

§5、App C.6/D.2：按保留轨迹做成对评测，限定实体定位用于逐块 conditioning；在既有采样步内加局部随机校正可改善后续一致性但使重现率下降。无额外 denoiser 步仍有 attention 代价，转模型需再校准，不推真实屏外物理状态。

### [Learning to Generalize across Visual Domains for Vision-Language-Action Models v1](https://arxiv.org/html/2612.37227v1)

§§3/5.2：初始帧与相机外参产生冻结 VLA 的 LoRA 因子，episode 中不做梯度适配。相同步数的 LIBERO 偏移及 RoboTwin 组合设置局部增益；未知布局、视角标定和领域训练分布为外推限制。

## 5. 缺口与下一步

- **机构日期保留。** [Anthropic Golden Library](https://www.anthropic.com/research/tools-for-a-golden-library)的 `publishedOn` 为 12-23，序列化的 `00:00Z` 不必是正式公开时刻。[作者仓库](https://api.github.com/repos/formal-math-library/quantum-topology)创建 18:33Z、[官方广播](https://x.com/anthropicai/status/2135847190467641383)约 21:17Z，均落北京 12-24；其展现的较早 commit 作者时间不等仓库可见。正文只有日期级记录，不能用次日广播反推其首次公开时刻。[OpenAI Help Center 模型退役条目](https://help.openai.com/en/articles/9624314-model-release-notes)也只有 12-23 的条目标题和跨窗的整页更新字段，不能用作本窗的退役公告时间。取得带时区的首方首发、可靠的同期公开快照或可定日的同版制品后才针对单项重开，不追全文的确切分钟。
- **目录和授权限制。** Google Pubs 只有年、方向和团队过滤；FAIR 可复查近期卡片但没有完整逐日编年。取得同期日级论文目录或具名首方原件才定点补查。混元保持用户暂停，未尝试替代入口；只在解除暂停后查本窗官方「全部」。
- 上述均为本窗终态保留项：不用于正面证据、不进入 Books、不支撑无遗漏判断。已知次日在窗外，不顺带写入次日。
- **撤回处理。** [arXiv:2610.24957v2](https://arxiv.org/abs/2610.24957v2)明示作者撤回。已从 [2026-10-21 Daily](../../10/21/README.md#5-缺口与下一步)解除候选、原分数与 Ch66 正文引用，旧证据仅留历史。仍有效的 [2607.22554v1 §3](https://arxiv.org/html/2607.22554v1#S3)只支持该实验的已测问法，不能接替撤回稿的定长组合比和反序结论。[ReliableEval 对照](https://arxiv.org/html/2505.22169v1#S3)与 Ch66 其它独立来源均保留。Axilicon 的原件撤回只记原始排除，不存在已采用链。另对 [2026-07-21 Daily](../../07/21/README.md)仅澄清同族修订影响的指标，不改候选日期。

## 6. 复核

复核者：`dec24_independent_resume`（独立智能体）
结论：通过

独立复核覆盖全部 57 个候选家族及其处置，核 53 个 arXiv 事件的 12 月 23 日官方公告、12 个分类三段计数与实际末项，并打开代表性原件核对论证；排除样本另核 7 个 arXiv 项和 5 组机构项。两个具名 OpenReview note 中，分线取得早稿记录，独立复核未能重开 note，本轮只复核公开规则及边界，不把它计入独立全文抽检或全量召回。两处新增 Books 段落和撤回清理均已核实际正文及相邻内容，另外核过两份旧日报的定点订正。

V3 结构与一致性检查（当期及两份定点修改日报）、42 项窗口测试、57 条候选和证据段一一对应、相关链接/标题锚点与 `git diff --check` 通过。上述不等独立重做实验、不以受阻来源作正面证据。
