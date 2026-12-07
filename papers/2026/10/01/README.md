# Daily Research — 2026-10-01

**规范：** V3
**窗口：** 2026-09-30T09:00:00+08:00 ～ 2026-10-01T09:00:00+08:00
**窗口说明：** 用户 2026-11-21 恢复既有日报的增量补查；仅新增自然日材料，原候选日期、评分、URL、原窗口及有效证据不改。
**补充窗口：** 2026-09-30 ～ 2026-09-30
**冻结候选日期：** [补查前原档](../_sources/daily-20261001/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T00:14:01+08:00

## 1. 结论

累计 **51 个唯一候选家族**：原滚动窗 21 家族不移动，增量自然日新增 26 个发布/首公开家族（2 项官方版本、24 篇 arXiv v1）、补核 4 个不重复打分的实质修订家族。本次书稿在 Ch22 增加固定步幅压缩的窗口相位审计，在 Ch26 增加 VLA 仿真评估错误与设计偏差诊断，两处实际写后及日报终审均通过独立复核。其他新增实验或版本事实仅留日报，不视为普遍机制或生产保证。候选与宽目录命中分开。

原滚动窗 2 项机构事件与 19 项 arXiv 首公开仍按其独立验收记录保留：20 项深入、1 项标准，19 项长期差额实际整合到 13 个 owner，2 项具体已有覆盖。该旧终审只证明原窗。

原窗的重要增量仍沿既有论证归入：跨身份 reasoning 消费与 monitor 反馈权限；Agent 真实推测执行、memory 变异与 session 恢复；共享 KV 身份/lifetime、逻辑/物理搜索工作量及数值 prefix 合同；异构 MoE 计划、host-only 通信与训练 proxy/视觉蒸馏；world-model 规划视野、VLA 观测新鲜度及 solver 质量取舍。不把厂商公告、模拟硬件、有限压力测试或减 NFE 变成生产保证；不新增知识节点、不生成 Weekly。

## 2. 来源覆盖

原窗依据见[机构原记录](../_sources/daily-20261001/INSTITUTIONS.md)及[arXiv 原记录](../_sources/daily-20261001/ARXIV.md)；补充窗见[初始发现](../_sources/daily-20261001/DISCOVERY_20261121.md)和[定点证据](../_sources/daily-20261001/SUPPLEMENT_20261121.md)。未声称互联网或全机构零遗漏。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/news/research/)及[RSS](https://openai.com/news/rss.xml)原首8项至09/28；补窗 RSS 核三个精确命中，仅新增 GPT-6.1 Sol；旧安全披露不双计，小企业培训支持关闭 | 已检查 | RSS 原XML可读；不以 Research 子栏代表全部事件，不把选定任务作为生产风险率 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)最新09/30→29→25；读唯一09/30机器人职业估计核心 | 已检查 | 增量是职业暴露/成本估算，不新增VLA/系统机制，贡献前关闭 |
| SRC-GOOGLE-AI | [DeepMind publications](https://deepmind.google/research/publications/)原首页30项至09/16；双 Blog RSS 限定补窗，Diffusion Controller 链旧同核心正文，范围外条目只按目录关闭；Argon 保留原窗 | 已检查 | [pubs](https://research.google/pubs/)年份目录无可靠日排序，仅辅助，不把全年目录称当日论文 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)空页后查[Publications](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=1)最新前缀09/24→07→06→08/04；[Blog](https://ai.meta.com/blog/)首页最新可见07/27、旧置顶混排 | 已检查 | 有限公开前缀，不由空页/混排证明全机构无遗漏 |
| SRC-QWEN | [Research](https://qwen.ai/research)、[Blog](https://qwen.ai/blog)的原公开应用壳仍不支持定窗；npm 定点回官方 GitHub exact nightly，支持一条预发行家族 | 受阻 | 制品来源已审，不能补齐带日期研究目录；后者仍隔离，不记零命中 |
| SRC-DEEPSEEK | [News/Research](https://www.deepseek.com/news/)可见News5项最新09/10、Research10项最新06/24 | 已检查 | Show All后续不可提取；结论限可见最新前缀 |
| SRC-MOONSHOT | [Blog](https://platform.kimi.com/blog)26项最新2025/11；[kimi-cli release](https://github.com/MoonshotAI/kimi-cli/releases)最新09/22，09/23 archive | 已检查 | 沿明确研究/Agent入口停止，不枚举全org普通commit |
| SRC-TENCENT-HUNYUAN | 原滚动窗记录只保留历史；补查按先前停止指令未访问任何混元入口，也未换源或绕行 | 受阻 | 补充窗范围未复访，不支持正面证据或零命中；当前不请求恢复 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)fresh原页最新08/26→14→06/16；[release notes](https://docs.z.ai/release-notes/new-released)最新08/26→18 | 已检查 | web旧缓存另由当前原HTML核，不重审旧论文 |
| SRC-BYTEDANCE-SEED | [papers](https://seed.bytedance.com/en/public_papers)newest首页20/242、1/13页最新08/18→12→06→07月，越窗停止；[Research](https://seed.bytedance.com/en/research)最新07/06 | 已检查 | [Blog](https://seed.bytedance.com/en/blog)无可提取目录单独保留；不用papers替它证明零 |
| SRC-BAIDU-ERNIE | [Blog](https://ernie.baidu.com/blog/zh/)首页最新05/09→04/30→15→02月 | 已检查 | 仅当前最新边界，不扫旧模型 |
| SRC-XIAOMI-MIMO | [主页](https://mimo.xiaomi.com/)Paper8项最新06/29，Blog15卡片无时刻；公开JS恢复首卡[原文](https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition)日期09/27 | 已检查 | 首卡窗外、其余Blog无钟终态隔离；不由首卡推断15项全部零 |
| SRC-MINIMAX | [EN](https://www.minimax.io/blog)/[CN Blog](https://www.minimax.cn/blog)最新08/13→07/31→06/09；[Agent Tech Blog](https://agent.minimax.io/docs/techblog)空响应，[llms index](https://agent.minimax.io/docs/llms.txt)定位techblog.md后打开失败 | 已检查 | Agent子目录文章/日期隔离，不由主目录推断零 |
| SRC-ARXIV | 原 Thurs Oct 1 的 19 家族与具名旧 Replacement 判定复用；补窗 [Wed Sep 30 Catchup](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-30)的 12 类主题题名、完整相关题摘、精确公告和重要修订，`stat.ML` 仅核一篇跨类首公开 | 已检查 | 原始类别相交，未逐读余下无关摘要；New/注册上界只按实际字段认公告日期，不以 Submitted 冒充公开日期 |

没有发现需要恢复的额外按需发布或会议批次。所录窄版 Qwen Code 与机构原件属日频补检；论文使用的框架、基准或作者代码仅是证据条件，不触发扫周源或逐仓库翻发布。

## 3. 候选与判断

前 21 行保留原滚动窗的日期/分数/链接和有效证据；其后新增按补充窗日期。分数不因整合上调；设计反证和发布中的安全/兼容约束只加深直接受影响内容。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Disrupting a coordinated model distillation campaign](https://openai.com/index/disrupting-a-coordinated-model-distillation-campaign/) | 2026-09-30T18:30:00+08:00 | 密文隐藏不等消费授权，跨身份/model-family重放需与release gate分层。3+2+3=8 | 深入完成 | 整合：`PLATFORM-SECURITY` / [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，实际POST通过 |
| [Gemini 4 Argon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/) | 2026-10-01T04:00:00+08:00 | 风险监测与训练反馈权限分账，不能优化低monitor score代替安全。3+2+2=7 | 深入完成 | 整合：`PLATFORM-SECURITY` / [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，仅反馈分工增量，实际POST通过 |
| [TomasuLLM](https://arxiv.org/html/2609.38201v1) | 2026-10-01T08:00:00+08:00 | 真实工具推测执行需要区分operand就绪、当前提交与预测观测的后继有效性。3+2+2=7 | 深入完成 | 整合：`AGENT-WORKFLOW` / [Ch81](../../../../books/part-07-agent/81-workflow.md)，COW搜索与Live Fork之间，实际POST通过 |
| [The System Prompt Illusion](https://arxiv.org/html/2609.38205v1) | 2026-10-01T08:00:00+08:00 | probe可读、表征几何相似、局部patch因果证据不能互换；设计反证加深。2+1+2=5 | 深入完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` / [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)，仅readout/局部因果分账 |
| [Conformal Factuality Control for Multi-Hop Retrieval-Augmented Generation](https://arxiv.org/html/2609.38222v1) | 2026-10-01T08:00:00+08:00 | 全回答支持率含空输出，不等于非空回答的条件支持率；verifier标签不是语义真值。2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` / [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，仅分母及oracle权限边界 |
| [SpecScale](https://arxiv.org/html/2609.39334v1) | 2026-10-01T08:00:00+08:00 | 逻辑候选数不等实际forward数，独立draw与PRM排队分别控制；长期机制缺口加深。2+2+2=6 | 深入完成 | 整合：`INFER-CONTINUOUS-BATCHING` / [Ch46](../../../../books/part-05-inference-system/46-continuous-batching.md)，iteration工作单元后，实际POST通过 |
| [Preserving Provenance in Shared KV Caches](https://arxiv.org/html/2609.38706v1) | 2026-10-01T08:00:00+08:00 | local key正确不保证connector保留计算等价和sharing权限，跨worker/lookup-store身份须一致。3+2+2=7 | 深入完成 | 整合：`INFER-KV-CACHE` / [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，Prefix reuse，实际POST通过 |
| [Vosti](https://arxiv.org/html/2609.38981v1) | 2026-10-01T08:00:00+08:00 | 单kernel确定性不足wholeengine；canonical KV与relational kernel合同须组合。3+2+2=7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` / [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，数值验收，实际POST通过 |
| [KVTether](https://arxiv.org/html/2609.39819v1) | 2026-10-01T08:00:00+08:00 | message变异须传播prefix版本失效，跨context引用和waiting age分账；长期缺口加深。2+2+2=6 | 深入完成 | 整合：`INFER-KV-CACHE` / [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)，Agent语义区域后，实际POST通过 |
| [Characterizing High Bandwidth Flash for LLM Serving](https://arxiv.org/html/2609.39131v1) | 2026-10-01T08:00:00+08:00 | flash层容量不免费，write endurance、缓存锁定与admission压力联合规划；长期缺口加深。2+2+2=6 | 深入完成 | 整合：`INFER-GPU-MEMORY` / [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md)，扩展层级，实际POST通过 |
| [The Planning Limits of Latent World Models](https://arxiv.org/html/2609.39235v1) | 2026-10-01T08:00:00+08:00 | 精确transition仍会因目标评分短视失败，prediction质量与planning range不同。3+2+2=7 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` / [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，Imagined rollout，实际POST通过 |
| [U-Fuzz](https://arxiv.org/html/2609.38275v1) | 2026-10-01T08:00:00+08:00 | 正确memory不保证正确消费，query/state变异、探索与判错需分权；长期缺口加深。2+2+2=6 | 深入完成 | 整合：`AGENT-MEMORY` / [Ch77](../../../../books/part-07-agent/77-memory.md)，Recall/Use之后，实际POST通过 |
| [StateFork](https://arxiv.org/html/2609.38648v1) | 2026-10-01T08:00:00+08:00 | 文件恢复不等session后续观察等价，逻辑分支与checkpoint物理化分权；恢复合同深入。2+2+2=6 | 深入完成 | 整合：`AGENT-WORKFLOW` / [Ch81](../../../../books/part-07-agent/81-workflow.md)，联合恢复之后，实际POST通过 |
| [Blackout and Freeze](https://arxiv.org/html/2609.39145v1) | 2026-10-01T08:00:00+08:00 | 缺帧与陈旧帧不同，恢复任务成功不认证物理风险；安全设计反证。3+2+2=7 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` / [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，Safety envelope，实际POST通过 |
| [Two-step Flow VLA](https://arxiv.org/html/2609.39822v1) | 2026-10-01T08:00:00+08:00 | 近action区间可另学平均velocity，NFE减少与控制质量必须分账；长期缺口加深。2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` / [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，solver分支，实际POST通过 |
| [Prefix-invariant Fast Matrix Multiplication](https://arxiv.org/html/2609.39816v1) | 2026-10-01T08:00:00+08:00 | batch形状确定性不保证早先token不受未来影响，低精度累加需条件化prefix不变性。3+2+2=7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` / [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，数值合同，实际POST通过 |
| [HAPMoE](https://arxiv.org/html/2609.39350v1) | 2026-10-01T08:00:00+08:00 | 异构stage不能事后固定同构EP/TPE，需要device-aware联合容量/通信/分区计划；长期缺口加深。2+2+2=6 | 深入完成 | 整合：`TRAIN-PIPELINE-PARALLEL` / [Ch38](../../../../books/part-04-training-system/38-pipeline-parallel.md)，Stage Balance，实际POST通过 |
| [ThunderEP](https://arxiv.org/html/2609.40093v1) | 2026-10-01T08:00:00+08:00 | host-only通信的relay traffic与依赖链收益不同，prefill DMA不能直接移植captured decode；长期缺口加深。2+2+2=6 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` / [Ch36](../../../../books/part-04-training-system/36-distributed-training.md)，多路径分支，实际POST通过 |
| [Gradient-Conflict Audit](https://arxiv.org/html/2609.38465v1) | 2026-10-01T08:00:00+08:00 | 降冲突proxy不等改善任务，诊断有效性须区分预测/同期、干预/结果与population；设计反证加深。3+1+2=6 | 深入完成 | 整合：`TRAIN-PRETRAINING` / [Ch28](../../../../books/part-04-training-system/28-pretraining.md)，多模态方差冲突后，实际POST通过 |
| [CW-OPD](https://arxiv.org/html/2609.38777v1) | 2026-10-01T08:00:00+08:00 | 单world端点匹配不约束跨视觉响应，共同logit变化消项仅限transition；长期缺口加深。2+1+2=5 | 深入完成 | 整合：`TRAIN-GRPO` / [Ch33](../../../../books/part-04-training-system/33-grpo.md)，teacher对照分支，实际POST通过 |
| [S-OPD](https://arxiv.org/html/2609.39120v1) | 2026-10-01T08:00:00+08:00 | teacher只选学生视觉contrast位置，mask敏感与noise稳定是不同辅助目标；长期缺口加深。2+1+2=5 | 深入完成 | 整合：`TRAIN-GRPO` / [Ch33](../../../../books/part-04-training-system/33-grpo.md)，视觉选择分支，实际POST通过 |

| [Introducing GPT-6.1 Sol](https://openai.com/index/introducing-gpt-6-1-sol/) | 2026-09-30 | 输入复用有独立供给费率和渠道，模型迁移不能只看榜单或放松安全门。2+2+1=5 | 深入完成 | 仅报告：发布渠道、费率与卡边界 |
| [Qwen Code v0.24.7-nightly.20260929.b906f937ec](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.7-nightly.20260929.b906f937ec) | 2026-09-30 | 公开 Workspace 初始 turn 引入持久绑定和提交前确定拒绝的失败边界；只是一项预发行。2+2+1=5 | 深入完成 | 仅报告：该预发行的 G0 准入、恢复及兼容条件 |
| [HeadGuard](https://arxiv.org/html/2609.35800v1) | 2026-09-30 | 保留低位宽方案时可只保护少数物理 KV heads 的视觉 key，而非提高全缓存位宽。2+1+2=5 | 标准完成 | 仅报告：KV 混精度的视觉校准配置 |
| [DSpine](https://arxiv.org/html/2609.36173v1) | 2026-09-30 | 并行起草的邻位预测可在网络深度内传递，不必等到骨干末端才条件化。2+1+2=5 | 标准完成 | 仅报告：受限 draft 架构对照 |
| [One-Step Next-Latent Prediction Is Not a World Model](https://arxiv.org/html/2609.36227v1) | 2026-09-30 | 拟合条件均值不是得到 rollout kernel；线性高斯时也要保留 innovation covariance。2+1+2=5 | 标准完成 | 仅报告：原世界模型课程的受限数学反例 |
| [Paired Multimodal Scaling Laws](https://arxiv.org/html/2609.36263v1) | 2026-09-30 | 固定每模态预算仍要独立控制配对量，单模态数据不代替任务的协同观测。2+1+2=5 | 标准完成 | 仅报告：特定受控分类环境的 scaling 假设 |
| [MoRE](https://arxiv.org/html/2609.36301v1) | 2026-09-30 | 当 expert 数增加使 dense router 主导成本时，可将 router 低秩并单独验收路由/执行。2+1+2=5 | 标准完成 | 仅报告：低秩路由的限定理论与内核对照 |
| [Periodic Weak Spots: Phase Sensitivity from Chunked KV-Cache Compression](https://arxiv.org/pdf/2609.36322v1) | 2026-09-30 | 固定 stride 产生查询前压缩相位，平均召回遮住周期性退化；设计反例加深。3+1+2=6 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` / [Ch22](../../../../books/part-02-model/22-long-context.md)，summary handoff 后，实际 POST 通过 |
| [RoboActualizer](https://arxiv.org/html/2609.36413v1) | 2026-09-30 | 冻结视频表示与微型动作实现器可作为保留预训 prior 的控制替代。2+1+2=5 | 标准完成 | 仅报告：冻结主干＋动作读出这一测试配置 |
| [Bits Under ZK-LLM](https://arxiv.org/html/2609.36437v1) | 2026-09-30 | 位宽下降不保证证明成本成比例变小，非线性表的局部精度会主导质量。2+2+2=6 | 标准完成 | 仅报告：该证明协议与精度配置的边界 |
| [RIDE](https://arxiv.org/html/2609.36484v1) | 2026-09-30 | 存在共同 pre-RL checkpoint 时，teacher 可以提供逐层位移方向而不只给终点。2+1+2=5 | 标准完成 | 仅报告：受限同源 checkpoint 蒸馏分支 |
| [ActFirst-OPD](https://arxiv.org/html/2609.36608v1) | 2026-09-30 | 环境采集与训练用完整推理生成可分时，但采集参考是特权条件且需要偏离检查。2+2+2=6 | 标准完成 | 仅报告：参考可得互动任务的局部训练时序 |
| [PACE](https://arxiv.org/pdf/2609.36830v1) | 2026-09-30 | rollout 期间的 generation lag 与已完成后的 waiting lag 分账，队列压力决定可剔除预算。2+2+2=6 | 标准完成 | 仅报告：既有陈旧度准入的一个有统计代价的实现 |
| [ARC-KV](https://arxiv.org/html/2609.36835v1) | 2026-09-30 | 学习搜索策略和保留逐 context 重建可以分责，避免为每个可复用前缀都做迭代 anchor 搜索。2+1+2=5 | 标准完成 | 仅报告：重复消费长 context 的有限摊销方案 |
| [RolloutFaith](https://arxiv.org/html/2609.36843v1) | 2026-09-30 | 视觉世界模型中，单步编辑效果应与撤掉编辑后的自主 rollout 持续性分开量。2+1+2=5 | 标准完成 | 仅报告：世界模型多步验收的一项编辑审计 |
| [GeoScaffold](https://arxiv.org/html/2609.36967v1) | 2026-09-30 | 语义显著性删 token 之外可约束空间覆盖半径，避免几何采样盲区。2+1+2=5 | 标准完成 | 仅报告：同一 VLA/模拟套件的几何裁剪证据 |
| [LongSpark](https://arxiv.org/html/2609.37029v1) | 2026-09-30 | 固定成本可以针对 drafter 接口，不要求 target 或全部历史缓存也变成常数。2+2+2=6 | 标准完成 | 仅报告：现有有界 drafter state 分支的测量补证 |
| [LucidWM](https://arxiv.org/html/2609.37156v1) | 2026-09-30 | 预测结果概率与其证据支撑分开读，并可用逐步信任控制想象回报。2+1+2=5 | 标准完成 | 仅报告：已有 uncertainty/重锚框架内的具体代理 |
| [Domain-Invariant Latent Lookahead](https://arxiv.org/html/2609.37165v1) | 2026-09-30 | 可用保持任务而改变视觉域的成对变换制作 future latent 教师，并单独测错配视角。2+1+2=5 | 标准完成 | 仅报告：视觉域控制条件下的反捷径证据 |
| [Rethinking Soft Tokens for Parallel Decoding](https://arxiv.org/html/2609.37391v1) | 2026-09-30 | soft token 反馈不是简单地维持边际不确定性，可能抑制跨候选分歧导致的非连贯组合。2+1+2=5 | 标准完成 | 仅报告：冻结模型的表示与评价反侧 |
| [MAESTRO](https://arxiv.org/html/2609.37510v1) | 2026-09-30 | 扩大 teacher 介入能改善 rollout，但同时增加 off-policy 负担，峰值和 retention 条件不同。2+1+2=5 | 标准完成 | 仅报告：受限数学 OPD 的介入选择证据 |
| [Faster and Better? Benchmark Bugs and Design Limitations Distort the Evaluation of VLA Acceleration](https://arxiv.org/html/2609.37771v1) | 2026-09-30 | 模拟 benchmark 的 checker 与物性可反向改变加速排序；实质纠错加深。3+1+2=6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` / [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，压缩闭环评价后，实际 POST 通过 |
| [Mixture of Self-Improving Branches for Agent Harness Optimization](https://arxiv.org/html/2609.37834v1) | 2026-09-30 | 开发集划归与分支 proposer 状态可共同演进，但测试集不得给分支和路由挑头。2+1+2=5 | 标准完成 | 仅报告：开发集分流与评估泄漏的限定试验 |
| [You Cannot Pick a Provider From the Price List](https://arxiv.org/html/2609.37902v1) | 2026-09-30 | 同一权重标识的 provider 不是同一服务，任务分层的可行性要独立认证再按价格路由。2+2+2=6 | 标准完成 | 仅报告：波次、任务切片和 evaluator 条件下的证据 |
| [Time-Anchored Diffusion Language Models](https://arxiv.org/html/2609.37924v1) | 2026-09-30 | denoising 各步间可缓存经训练的慢变 latent，不能把 AR prefix cache 等价搬用。2+2+2=6 | 标准完成 | 仅报告：DLM 双路径与刷新训练条件 |
| [Alpha Diffusion Language Models](https://arxiv.org/html/2609.38066v1) | 2026-09-30 | 仍用因子化 denoiser 时可换成 joint-sensitive 目标，输出不连贯并非只能靠改架构。2+1+2=5 | 标准完成 | 仅报告：目标函数与并行解码的限定对照 |
| [Sorted-F 2508.06133v5](https://arxiv.org/html/2508.06133v5) | 2026-09-30 | 重要修订：更换近似界证明与有限输入条件，明确启发式不继承保证；不重复评分 | 深入完成 | 仅报告：指定数学模型的新版界 |
| [Collator 2605.14483v2](https://arxiv.org/html/2605.14483v2) | 2026-09-30 | 重要修订：增补局部反事实执行的训练与推理 token 代价，同一原家族；不重复评分 | 深入完成 | 仅报告：指定计费口径的新增对照 |
| [GLANCE 2609.00355v2](https://arxiv.org/html/2609.00355v2) | 2026-09-30 | 重要修订：同引擎比较与逐任务区间重新报告，prefill 计入后与开放文本的代价仍须分开；不重复评分 | 深入完成 | 仅报告：实际测时、反退与精确验证范围 |
| [AdaptiveSpec 2609.02897v2](https://arxiv.org/html/2609.02897v2) | 2026-09-30 | 重要修订：原贪心 batch=1 尚无的 batch 反转、非零温度实验；不重复评分 | 深入完成 | 仅报告：新增受限精度、吞吐负侧 |

## 4. 证据与知识整合

### [Disrupting a coordinated model distillation campaign](https://openai.com/index/disrupting-a-coordinated-model-distillation-campaign/)

采用09/30官方说明“About the attack / Responding”及尝试数量脚注，访问2026-10-01。RSS原值 `Wed, 30 Sep 2026 10:30:00 GMT`，不是列表发现日。厂商报告的是reasoning artifact重放与边界强化，不是密码破解或独立复现；数量不能当成功率。关联旧arXiv只作背景，不在本窗重新入选。

Ch72 `Hidden Reasoning Trace 不是 Secrecy Boundary`已有隐藏界面与opaque handle读取授权，但未具体承载可重放reasoning对象的跨身份/model-family消费权限。新增段落位于SecureClaw读取边界之后、context-membership之前：区分artifact admission与output release，保留迁移便利、延迟/缓冲/误拒及answer-only回退；这些工程取舍不冒充厂商实现。实际family标记 `SF-2026-OPENAI-DISTILLATION-CAMPAIGN`，非作者来源/owner PRE及实际邻接POST通过。

### [Gemini 4 Argon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/)

采用当次发布原文受限访问与monitor/sandbox说明，访问2026-10-01。JSON-LD `datePublished=2026-09-30T20:00:00+00:00`；modified字段不是首次公开。它是厂商公开事实，不提供反馈分离的可比消融、安全充分证明或完整性能contract，不采用裸benchmark。

Ch72已具体承载sensor不是authority、runtime暂停身份及sandbox；不重复整套release recipe。窄增量只把monitor证据、incident处置与训练目标lineage分账，插在runtime身份之后、attempt opportunity之前，保留审查/修复延迟与未知谱系暂停自动回灌。`SF-2026-GOOGLE-GEMINI4-ARGON`实际正文已写；“谨慎避免反馈”不扩大成已证明零回灌。非作者PRE及实际邻接POST通过。

### [TomasuLLM](https://arxiv.org/html/2609.38201v1)

采用精确v1 §3.1–3.8、§4、§5.1–5.4及直接相关A.3–A.5，访问2026-10-01。本窗arXiv首公开按Thursday 1 October官方列表和公告规则确定：09/30 20:00 EDT即10/01 08:00北京时间；Submitted不是公开时刻。以下arXiv v1均沿此依据，未见当前官方撤回说明。

隔离状态分支可以提前真实执行工具，但文件已写与进程已加载的operand readiness不同；提交时分别验证canonical action、当前依赖/loaded version、wrapper观测与effect可晋升性。预测观测不同可只使后继失效，不抹掉已经验证的当前真实结果。局部process-tree trace不覆盖所有daemon、remote、network和随机输入，未捕获或不可逆effect须barrier。4,010抽样审计之外另有390 barrier；20故障注入和所测wrapper无false acceptance不是普遍安全认证。实验三次fresh paired，额外drafter/GPU、分支准备与CPU成本存在；超时任务按matched progress，不冒称全部完成，未复现或核代码。

Ch81原有learned transition、COW与live-log晋升，但缺真实工具operand和四类frontier validation的交接；正文在COW分支之后补这个差额，保留短工具/吞吐优先时串行基线，`SF-2026-ARXIV-2609-38201`实际写后独立通过。实验配置及反证见[必要证据§4.1](../_sources/daily-20261001/ARXIV.md#41-tomasullm-38201必要源实际owner-ready拟窄i)，不将作者局部加速泛化为生产SLO。

### [The System Prompt Illusion](https://arxiv.org/html/2609.38205v1)

采用v1 §3、§4、§5.5–5.8、§6。差向量probe预测prompt类别、CKA描述几何、十个coding query的code-fraction patch分别对应可读、相关和局部介入；安全/permissive profile相近不证明相同安全circuit，也没有controlled jailbreak支撑普遍安全因果结论。原文null均值/标准差与“300标准差”量级不一致，不采用该认证；英语、模型规模、模板与prompt长度混杂、单forward及局部patch反例保留。17模型、20prompt×100query、greedy/seed42/max200、BF16 inference/FP32 CKA等仅是白盒测量协议，不是部署性能结论。

Ch5的correlation→prediction→causation及readout→局部intervention→跨context检验，实际承载拟采用的分账命题（约208–232行）；独立源和具体正文复核通过，故不重复改书。CKA阈值配方、未核完整数学证明及安全机制强解读没有被“已有覆盖”标签吸收。[具体证据§4.3](../_sources/daily-20261001/ARXIV.md#43-system-prompt-illusion-38205必要源具体窄e-ready)。

### [Conformal Factuality Control for Multi-Hop Retrieval-Augmented Generation](https://arxiv.org/html/2609.38222v1)

采用v1 §3.2、§4.1–4.6、§5.1–5.3、§6 Table2、§7–8。评价事件是所有保留claims被verifier标为支持，空输出可使marginal Full Support成功；95%目标不自动保证已回答条件下的95%支持。每dataset60题、30/30校准测试、100 seeded resplits复用同generated artifacts，非100独立生成；同backbone及reference verifier仍有共享错误、标签与真值边界。Table2的GPT-4o-mini在95%目标下，HotpotQA/NQ的nonempty为10.80%/9.70%，条件FS仅78.48%/71.72%，不能只报高marginal FS。最多3hop、k10、阈值0.3；硬件、precision、concurrency、SLO和端到端成本Not Disclosed，不由此推多hop普遍更优。

Ch66已有abstention-inclusive marginal risk≠answered selective risk以及oracle≠semantic truth，另有exchangeability/recalibration（约608、624–626行）；独立实际正文确认这几个窄命题，故已有覆盖。多hoprecipe、全部数值或自动verifier正确性不宣称已进入Books。[具体证据§4.2](../_sources/daily-20261001/ARXIV.md#42-multi-hop-conformal-38222标准必要源具体窄e-ready)。

### [SpecScale](https://arxiv.org/html/2609.39334v1)

采用v1 §3.2、§4.1–4.3、§5.1–5.6。一个distinct prefix forward后按logical multiplicity独立抽样，不是共享随机draw；PRM跨请求flush由profile token规模、sibling完成与defer计数触发。step-top-k剪枝不是搜索最优证明，满分早停会改tie选择；较大batch可降吞吐、部分质量切片退步，FastTTS仅重实现部分机制。A10080GB/Xeon6326、Qwen2.5-3/7B或Llama3-3/8B及PRM7/8B、temperature0.8、max40steps、width4、主实验最多32并发；precision/跨run误差Not Disclosed，normalized latency不是P99 ITL/SLO。Ch46 iteration工作单元之后补logical/physical work分离和PRM三类排队责任，独立必要证据与实际邻接POST通过；未把sampling law等价当作浮点路径逐位一致或lossless search。详见[必要证据§7.1](../_sources/daily-20261001/ARXIV.md)。

### [Preserving Provenance in Shared KV Caches](https://arxiv.org/html/2609.38706v1)

采用v1 §3、§4.1–4.3、§5.1–5.4、§6.3–6.5、§7，访问2026-10-01。计算provenance与sharing permission是不同不变量；request adapter/salt和worker resolveddtype/weights/KV representation需用稳定、规范descriptor贯穿lookup/store，进程handle或路径不足。有限registry与hash/key转换假设不认证未声明维度，差分checker看KV变化也不能独自发现授权错误。所测connector/release反例有具体版本边界，SGLang0.5.20已绑定salt，不称所有当前实现都同样失效；跨精度输出变化不自动等于accuracy退步。单host配置不是多host fleet；identity fingerprint和固定预算下的存储/eviction代价未消失，无可分辨延迟差不等于零成本。未核公开代码或复现实验。

Ch45原Prefix reuse已列模型/adapter等身份，但缺local→shared等价类如何保留和双端绑定；新增该具体桥接及反证/fallback，独立PRE与实际邻接POST通过。与Ch52路由只作分工，不在两章重复机制。`SF-2026-ARXIV-2609-38706`。

### [Vosti](https://arxiv.org/html/2609.38981v1)

采用v1 §2.2–2.3、§3、§4.1–4.3、§5.1/5.3、§6.1–6.2、§7，访问2026-10-01。固定模型、dtype、部署和sampler初态的per-request trace前缀可比较，靠canonical cold-prefix KV、逻辑/物理映射、写隔离、lookup-before-publish与kernel relational合同组合；masked额外tile需精确identity transition，不借浮点重结合证明。engine证明依赖kernel合同，translator/solver/编译GPU可信，finite-input假设未运行时检查，功能正确性与liveness不在该性质内。7模型H200 BF16有限cases不能推生产全输入、多GPU或跨编译器；固定特化可能利Decode而损Prefill。未审代码或复现，不采用脱离warmup/batch/上下文配置的性能保证。

Ch49原特定epilogue确定性之后新增wholeengine组合合同，再交接近似恢复分支；独立PRE与实际邻接POST通过。它不是把原容差验收改成“通用零误差”，`SF-2026-ARXIV-2609-38981`。

### [KVTether](https://arxiv.org/html/2609.39819v1)

采用v1 §4–7及§8.1/8.3–8.5。Harness按程序顺序维护message版本，replace/remove使下游prefix-dependent KV失效；fork后context lifetime独立，物理page取所有live引用最高priority，在途消费结束且无有效引用才回收。Suspended内MRU借等待顺序作启发式，不是全局最优或永久pin；无lifetime消融可退步。三工作负载每个400任务、5RPS，但在线trace与两离线重建不同；实际GLM4.7/SGLang0.5.8、三节点12 GB200使用匹配长度的随机prompt和记录的tool等待，非真实任务语义闭环。Precision/SLO Not Disclosed；256K mapping约350ms未包含在primitive或通知小数字中，费用按另模型价格估算不等实际账单，未核实现。

Ch45已有typed region和policy hint，但缺ordered mutation→prefix invalidation及跨context回收fence；在其后补这个实际差额和有限MRU，非作者PRE与实际邻接POST通过。[源包§7.2](../_sources/daily-20261001/ARXIV.md)，`SF-2026-ARXIV-2609-39819`。

### [Characterizing High Bandwidth Flash for LLM Serving](https://arxiv.org/html/2609.39131v1)

采用v1 §3.2–3.3、§4.2–4.3 Eq7、§5.1–5.5 Eq8/Table1/3/4。模拟器分别跟踪HBM/HBF/host tiers，hit减少计算/迁移而仍锁完整prefix容量；buffer限制admission压力，不是固定物理partition，也不禁止后续decode增长。写寿命基于均匀wear、单位write amplification与100k P/E等假设外推，非商品设备实测保证。B200计算模型、16-bit weight/cache存储、FP8 index timingproxy，H100/B200 kernel calibration不等HBF controller实测；LMCache multi-turn session复制不是独立轨迹，初请求同时到达，后续按原gap，无外部到达率或latency SLO，mean TPOT可能与吞吐相反。能耗模型不计static package power，轻负载能耗可反升，未核代码/复现。

Ch54原层级容量/搬运缺flash write-endurance与headroom耦合；在扩展层级初句后补锁定容量、写入压力和模拟边界，再交接不同远端访问接口。独立必要证据、actual owner与真实两段邻接POST通过，`SF-2026-ARXIV-2609-39131`；不把作者模拟速度或寿命写成普遍硬件规格。

### [The Planning Limits of Latent World Models](https://arxiv.org/html/2609.39235v1)

采用v1 §3 Eq1、§4–6.3、直接相关AppB/C、D.1/Table4、E/Table5。K为想象长度、L为goal lookahead；perfect simulator和true-state距离也出现短视目标评分失败，不能只归因transition误差。P*为有限tested L诊断，不保证单调、0不等于零成功；扩大predictor或训练展开也不自动补score视野。增加K、近subgoal和MPC分别改变不同选择；等展开预算是candidates×steps×iterations（连elite数也变），不是同wallclock/FLOPs，部分任务仍退步。专家同episode subgoal有privileged信息，Bridge仅offline、控制步时不同，硬件/precision/concurrency/SLO Not Disclosed，未核代码。

Ch25原Imagined rollout解释累积误差/uncertainty课程，但缺精确预测仍短视的goal-ranking边界；在课程之后、Computer-use前新增K/L/训练深度分账及各补救成本。独立PRE与actual邻接POST通过，`SF-2026-ARXIV-2609-39235`。

### [U-Fuzz](https://arxiv.org/html/2609.38275v1)

精确v1 §3–6与Appendix A必要范围：同checkpoint两个隔离副本每次只改query或memory state；变异器的descriptor与判错reference分权，检索未找到不能证明无支持。探索以有限义务及behavior novelty扩展，failure label不参与本分支的保留/排序；coverage非稳健性证明。四backend三run、同有效执行预算只提供受限互补证据，不等相同总生成/验证费用；output-only子集不能诊断内部原因。硬件、precision、完整费用及SLO未披露，未核实现。详见[源包§7.3](../_sources/daily-20261001/ARXIV.md)。Ch77原Recall/Use分账之后补checkpoint变异与oracle/探索分权，两段实际PRE/POST由非作者通过，`SF-2026-ARXIV-2609-38275`。

### [StateFork](https://arxiv.org/html/2609.38648v1)

v1 §2–6/AppA.1：固定context下future-action observation equivalence是恢复合同，不是全host bitwise证明；persistent shell/PTY、process image、filesystem lineage和mount须组合恢复。逻辑分支可即时checkpoint或从最近物理节点重放suffix，但时间/remote API不自动可回放。受控本地session含单run宏实验，大resident memory可能失去优势、组合restore比bare CRIU贵；不认证恶意tenant、分布式snapshot或生产tail，precision/API细配置Not Disclosed。[源包§7.4](../_sources/daily-20261001/ARXIV.md)。Ch81联合恢复后补session组成和logical/physical materialization，非作者实际邻接POST通过，`SF-2026-ARXIV-2609-38648`。

### [Blackout and Freeze](https://arxiv.org/html/2609.39145v1)

采用v1必要方法、phase/length消融及物理反侧：zero-black缺帧与重复陈旧帧不同，恢复success也可能伴更高contact/drop。模拟及真实controller/频率、step与episode分母分开；WidowX有限实机含operator/deadman与early stop，不授普遍安全。单seed及有限重复不能变成稳定性保证，训练BF16不补造推理GPU/precision/concurrency/SLO。Ch26 Safety envelope开头补感知新鲜度与安全/成功分账，保留override与旧基线；实际PRE/POST通过，`SF-2026-ARXIV-2609-39145`。未核代码/复现。

### [Two-step Flow VLA](https://arxiv.org/html/2609.39822v1)

采用v1方法、evaluation及solver反侧：同expert先走粗区间，再学近action区间平均velocity；candidate/two-halfstep teacher target stopgradient，但共享参数仍更新，不是两套冻结expert。选定τ的profile不是全field最优证明。π0.5/Piper/JAX/4090D有限任务中减少NFE伴success及continuity反退，排首次JIT的solver计时不等端到端5倍；离线第一action误差不认证整chunk闭环，camera/state/publication时钟必须分开。Precision/concurrency/SLO Not Disclosed，未核代码。Ch26原solver分支之后补区间目标及控制质量验收，actual PRE/POST通过，`SF-2026-ARXIV-2609-39822`。

### [Prefix-invariant Fast Matrix Multiplication](https://arxiv.org/html/2609.39816v1)

采用v1 §2.2–2.3、3.1–3.3、4.1–4.4、5及Appendix A.1.3 Proposition1直接证明。固定batch形状的repeat determinism不保证早先输出不受未来token影响；row-local量化/scale group与累加路径须保持prefix不变性。混合整数消项的exactness要求block code bound、全部partial sum及转换满足精确表示范围，不自动延伸完整误差界或BF16等价。小code range损质量、扩大range需correction额外乘积，H20实际kernel反更慢，算术量节省非wallclock收益。Ch49 wholeengine合同后补该条件化numerical分支，非作者实际PRE/POST通过，`SF-2026-ARXIV-2609-39816`；未核实现或复现。

### [HAPMoE](https://arxiv.org/html/2609.39350v1)

v1 §3–5、Limitations/AppA–B：profile后联合PP/TP/DP/EP/TPE/CP、非均匀layers/device及recompute，区分已重叠与暴露dispatch/combine。Pruning与受限cost模型不授全空间最优；warmup-before-training离线计划，不支持动态重配置。BF16/top2/seq4096等各comparison保globalbatch，跨cluster不合并；作者adapted baselines及整栈结果不能隔离单维因果。正文收益区间与Table3不一致、dense硬件名单冲突，均不采用相应数字；短search time不含完整profile成本，未核代码/长程收敛/生产tail。Ch38原L/p估算后补EP/TPE不能固定带入异构stage与联合materialization，实际非作者PRE/POST通过，`SF-2026-ARXIV-2609-39350`。具体条件与反证见[§7.5](../_sources/daily-20261001/ARXIV.md)。

### [ThunderEP](https://arxiv.org/html/2609.40093v1)

v1 §2.1–2.2、4–5：host-only shared medium减少dispatch重复relay，GPU combine主要减少依赖链而非bytes；payload/flag分离且最后receiver credit才reuse。Prefill双向DMA/SM分工，decode为captured graph保留SM搬运；routing-aware小DMA与CPU reduction负收益保留。两单NUMA六consumerGPU/noP2P、vLLM/NCCL、BF16与native MXFP4各自比较，120B转BF16 OOM不构同precision胜出；五run平均TTFT/TPOT不是tail/SLO/数值等价。N=2无traffic优势，大combine接近原bandwidth，未核代码/训练反向。Ch36多路径之后补host-only替代分支及phase限制，非作者实际PRE/POST通过，`SF-2026-ARXIV-2609-40093`。[配置与关键消融§7.6](../_sources/daily-20261001/ARXIV.md)。

### [Gradient-Conflict Audit](https://arxiv.org/html/2609.38465v1)

采用v1 §3–5及直接相关Appendix C–E：早期proxy预测最终任务与同期checkpoint相关分开，cluster bootstrap保留同run依赖。63base runs的252checkpoint加其他人口共93runs/372checkpoint，不视为372独立重复。α投影降低干预后方向冲突，改变norm且raw梯度会适应；有限seed噪声及CI不证明所有功能interference或gradient surgery无用。Generation失败切片改变normratio含义，自洽也可能坍缩；method简化不能用来否定原optimizer。M4Max/MPS/float32合成小decoder不授生产UMM结论。Ch28旧projection proposal/heldout gate之后补proxy构造有效性，非作者实际PRE/POST通过，`SF-2026-ARXIV-2609-38465`。[必要协议与反证§7.7](../_sources/daily-20261001/ARXIV.md)。

### [CW-OPD](https://arxiv.org/html/2609.38777v1)

v1 §3–5与A/B/C/E直接相关段：固定A rollout prefix在原图/编辑图各匹配endpoint，另蒸馏归一log-prob变化。共同加性logit不影响transition target，不使endpoint或整体loss免疫错误；B非独立on-policy trajectory，opposite错误的直接反例保留。VLM验编辑不是严格单变量证书，低fliprate可能两边同错；同预算λ=0支持局部分工，不认证真实视觉因果。主EMA teacher γ=.05与frozen扰动人口分开；主文4GPU/AppE2GPU不合成总cost，precision及一致完整CW计时Not Disclosed。Ch33原privileged-context区间之后新增endpoint/transition两target及fallback，独立PRE与实际邻接POST通过，`SF-2026-ARXIV-2609-38777`。[源包§7.8](../_sources/daily-20261001/ARXIV.md)。

### [S-OPD](https://arxiv.org/html/2609.39120v1)

v1 §3–5/A1/A3/B1/B3/B6：teacher原图对遮挡图概率下降只提供位置gate/权重，学生mask contrast与noise agreement形成辅助目标；masked/noisy支路每update stopgradient，sampled-token surrogate非真值。Count-matched random及全token反侧限定“更广更好”；text oracle改变输入，4B oracle准确率自身降低，gap变小不独证感知改善。四A10080G的time/step含额外16%/28.6%，排初始化/保存/validation；无新增部署module不等训练免费，precision/跨train seed及SLO未披露。Ch33承接CW后补teacher选择与学生双目标的不同分工，独立PRE与实际邻接POST通过，`SF-2026-ARXIV-2609-39120`。[源包§7.9](../_sources/daily-20261001/ARXIV.md)。

以下新增 arXiv v1 的日期来自[官方 New 公告与登记对照](../_sources/daily-20261001/SUPPLEMENT_20261121.md#精确-v1-日期)。重点只核拟采用机制与评价；未核 Python/CUDA 实现或复现实验。性能条件（设备、精度、组件、并发及 SLO）以原文对应测项为限，未披露不推定。

### [Introducing GPT-6.1 Sol](https://openai.com/index/introducing-gpt-6-1-sol/)

官方 RSS 北京 09-30 01:00；[发布说明](https://openai.com/index/introducing-gpt-6-1-sol/#pricing-and-availability)的 API、合资格 Work/Codex 为当时可用；普通 Chat 与随后渠道不倒填。[系统卡补充](https://deploymentsafety.openai.com/gpt-6-1-sol) §1–2、§3.1.1 及发布安全附注明确沿用既有护栏、选择高难案例，厂商报告不能当生产风险率或新训练机制。每百万 token 的发布价：普通输入 2 美元、缓存输入 0.10 美元、输出 10 美元；真实 workload 的命中、输出、推理 effort、工具与完整质量另计。版本/安全供给只加深这些受影响范围，详见[原件记录](../_sources/daily-20261001/SUPPLEMENT_20261121.md#机构与版本)。

### [Qwen Code v0.24.7-nightly.20260929.b906f937ec](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.7-nightly.20260929.b906f937ec)

精确 GitHub prerelease 北京 09-30 06:29:12，npm 后登记；不是稳定 v0.24.7，也不把 PR 发表、合并当发布时间。[#12955](https://github.com/QwenLM/qwen-code/pull/12955)默认关闭、REST/WebShell 共门禁，消费绑定 Workspace 时重验，仅准入初始文件 turn。提交前已确知拒绝不重试；可能已提交必须保留恢复状态，不能因失败自动重放 effect。作者打包进程、双 Workspace、完成重放与拒绝/未知状态故障测试，不签所有部署或后续 turn。[#12868](https://github.com/QwenLM/qwen-code/pull/12868)为私有控制分支、[#12923](https://github.com/QwenLM/qwen-code/pull/12923)为附件 transport 局部对照，不扩大 G0 的作用域；详见[原件记录](../_sources/daily-20261001/SUPPLEMENT_20261121.md#机构与版本)。

### [HeadGuard](https://arxiv.org/html/2609.35800v1)

§3–6，离线图像敏感度与输出敏感度选物理 KV head，主比约 1/8，冻结掩码保留视觉 K 或 K+V 的 BF16；不是丢 token，也不是重训。八个模型、三 base quantizer、六判别和二生成任务；匹配 BF16/uniform 对照及预算、key-only、校准消融。弱 min–max 可恢复，KIVI-style 的平均收益和 Gemma 个别收益很小，同预算不保证普遍改善。模拟量化和估算空间不证明混合 layout、真实 HBM/带宽、端到端延迟或 SLO；该校准仅版本与 workload 证据。

### [DSpine](https://arxiv.org/html/2609.36173v1)

§2.2、§3–5；冻结 DFlash probe 的浅层可读性本身不证明因果，用 predecessor 替换和进入层深对照；DSpine 在每层用 block-causal mask 与相邻前位 gate 写入，借 target embedding 空间共享训练/读出。最后仍按实际选中的前 token 读 transition cache，预计算并行不等提交链完全并行。SGLang、Qwen3-4B/8B，两个温度和七任务 acceptance 与服务 throughput 分账；额外层内变换、cache、候选覆盖与训练成本记入，原 target verifier 仍有唯一提交权，不从接受变长推出所有并发净速或生产 SLO。

### [One-Step Next-Latent Prediction Is Not a World Model](https://arxiv.org/html/2609.36227v1)

§3.1–3.5、§4–6。固定线性高斯 Markov latent 时，均值转移加创新协方差决定多步预测分布，确定均值 rollout 的多步误差仍累计 propagated innovation；非线性时一般 E[m(Z)] 不等 m(E[Z])。隐藏旋转例表明非单射观测的单时刻不能当充分状态；isotropy 对独立转移参数的偏导为零不等 encoder 共同训练也无影响。标量 AR(1)、隐藏旋转和三 seed 窄实验只提供反例，不外推深网络或实际控制；原有 short-horizon、真实重锚与不确定性验证不变。

### [Paired Multimodal Scaling Laws](https://arxiv.org/html/2609.36263v1)

§3.1–3.2、§4及附 C.1；三环境分别扫总样本、配对数和计算，测试时双模态齐备，训练缺模态用 null vector 和 presence bit。单模态/冗余损失可先下降，而需两模态交互的信息在作者设定内要等配对协同阈值；这不是无配对数据对任何 multimodal 任务都无益。结构、输入人口和 CE 度量同实验比较；拟合误差改善不等跨架构或生成预训 scaling 定律，不外推真实配对质量、独立性或成本最优。

### [MoRE](https://arxiv.org/html/2609.36301v1)

§3–6；将 M×h 路由因子化为两小矩阵，O((M+h)r) 是 router 算量而非完整 MoE 层；log-rank 可表达性受固定激活 expert 数和数值精度条件约束，Gaussian 记忆模型的负载论证不签真实 traffic。固定 active FLOPs 的 phonebook/知识问答和 fused Triton wall-clock 应分读；额外 expert 存储、router/top-k 与调度都还存在，不据同活跃 FLOPs 断言同训练费或任何设备更快。

### [Periodic Weak Spots: Phase Sensitivity from Chunked KV-Cache Compression](https://arxiv.org/pdf/2609.36322v1)

采用精确 PDF §2.2 Figure 2、§3 dense/control、§4 干预、§5 条件解释及 C.1 Table 7。128K 单 token NIAH 固定绑定、长度、查询位置，配平源绝对位置统计并扫 residue；V4-Flash-Base 最大差 40.23 pp，0731 post-trained 19.14 pp，V4.1-Flash-0910 6.09 pp，配套 stride/人口不同；并非生产总体失败率。Qwen3-0.6B 骨干受控预训练含无压缩与不同压缩器；同窗内也有 phase 差，切断键值不是唯一原因。head/gate 干预与理想化梯度机制仅依作者配置，不授普遍定律、服务收益或安全保证。Ch22 已有完整 chunk 交接，无相位验收；加窄段与注记，非作者 actual POST 完成。

### [RoboActualizer](https://arxiv.org/html/2609.36413v1)

§3–4，冻结 V-JEPA 2.1 编码器响应当前观测，用小型两个 flow expert 联合预测 future latent 与行动，部署不许把真实未来当输入。ViT-L/16 约 300M 与约 60M 随机初始化实际化器，各 benchmark 的训练、LIBERO/RoboTwin 与五项有限实机结果分开比较。省可训练参数不省全部模型推理和离线监督，也不证明已穷举 frozen/finetuned、同预训资源或任何实时安全；不借后续 v2–v4 扩展实验。

### [Bits Under ZK-LLM](https://arxiv.org/html/2609.36437v1)

§3、§4、§5.1–5.2.2；将有限域算术、weight/activation 精度和非线性 LUT 分开。九模型 utility sweep 中，激活更敏感，RMSNorm 倒平方根查表是若干 7B+ 的薄弱点，局部提升精度可恢复。Qwen2.5-14B 只测投影尺寸的组件证明；完整证明是在小模型，不能拼成 14B 已端到端可证。LUT/算术、内存与证明器实现共同付费，所测位宽变化的非平滑曲线非所有 proof backend 或实际生产成本定律。

### [RIDE](https://arxiv.org/html/2609.36484v1)

§3–5；同一 student rollout 条件下冻结 post-RL teacher 和其 pre-RL base，逐层用两者 residual 偏移 teacher target。平方约束下可等价解释为线性方向奖励，但只在固定 rollout/层/位置；不能把位移解释成目标能力的独立因果表示。四对同架构初始 lineage、数学对照有跨 teacher 改善，输出空间外推在较弱 teacher 差额上退；两老师和多层状态费用未消失，也不支持任意异构师生或实际部署全任务保证。

### [ActFirst-OPD](https://arxiv.org/html/2609.36608v1)

§3、§4.1–4.3、§5和 B.5；采样训练时以参考后续 observation 条件化快速动作，观测不一致转自主动作；蒸馏用各条实际 observation context 异步另生无参考 think-then-act，后生文本并不是已经执行动作的原始日志。Qwen3 0.6B/1.7B/4B、三互动基准、250 updates，评测无参考；vanilla 对照和无 ID/无 NAP/仅参考 replay 的消融只支持有限分工。收益同时来自重叠和少走步骤，依赖参考制作、验证和完整生成费用；不能由训练墙钟推生产代理更快或行为完全 on-policy。

### [PACE](https://arxiv.org/pdf/2609.36830v1)

精确 PDF §3–5、Fig.1/2、C.1；在完整轨迹池用超额 occupancy 调节 reject budget，等候 delay 全计，生成 lag 经 prefix log-prob 漂移加权。与版本数硬上限正交，不是重要性权重校正，也不保证长轨迹公平。Qwen3-8B DAPO 数学及多轮等有限比较：消融 raw lag 可杀伤困难长轨迹，均值来自计入的训练 step 时间，排 validation/checkpoint；18.7% 相对改善不读作 pp，47.1% 是该资源口径，不能推同预算所有任务、零筛样和生产保障。

### [ARC-KV](https://arxiv.org/html/2609.36835v1)

§2–4、A.2–A.3；完整 KV/attention 自监督训练每个冻结模型的索引器，推理一次排序选真 key anchors，再由逐 context 的 attention-response 相似性合并、拟合 mass bias 和 values，非直接保留子序列。Llama 3.1 8B 主对照的 QuALITY 10% 保留点加 RULER/LongBench；仍需构造完整 cache、参考 queries 和训练，压缩墙钟不等请求端到端加速；Gemma hybrid 仅改 full-attention 层。有限查询的重建不授未来任意 query 或逐 token 精确。

### [RolloutFaith](https://arxiv.org/html/2609.36843v1)

§3–6；同 event/action/noise 与信息预算评估干预时点及后续自主输出。真 observation activation patch 是特权参考，而非部署编辑器；三 world models×三个受控任务以及十个拟合 editor。持久误差因替回组件而改变：在所测 DIAMOND 主要经新帧，DreamerV3 经 recurrent state，STORM 两者；参考效果也会随 horizon 衰减。四步 frozen transition 训练提高部分持续切片，不证明可控机制、无限泛化或实际安全。

### [GeoScaffold](https://arxiv.org/html/2609.36967v1)

§3–5；固定预算时区域语义分配之后以 farthest-point sampling 保稀疏空间脚手架，用最大覆盖半径量保留集合的盲区；从 flattened 序列固定 stride 的局部胜/退反例发现问题。π0.5 和 LIBERO，20% 视觉 token 的成功率和 1.78× prefill 分报；这不等闭环一样稳、几何覆盖对成功有独立充分因果，或能预测真实安全。还需计选择过程、相机/布局、全部 action expert 与控制 latency。

### [LongSpark](https://arxiv.org/html/2609.37029v1)

§2–3；Target KV 仍全量，接口由有界 recent window、不同尺度摘要以及保留新行的增量维护组成；草稿每轮对固定尺寸输入注意，不等所有仓储与通信固定，最终仍按 target 分布校验。Qwen3 4B/8B/14B，TD 分离加一张专用草稿 GPU、T=1、no-think、draft 7、主并发 32/输出上限 2048；长上下文和八任务证据不签公平总 GPU 成本或线上 SLO，全部训练/同步/拒绝成本仍有。

### [LucidWM](https://arxiv.org/html/2609.37156v1)

§3–4.6；categorical head 的 evidence/doubt 与 outcome 分布不是同一读数，按逐步 trust 乘积给 imagined returns 衰减。四个 world model、17 readouts、地图变化与 action-corruption 对照；同权重同种子导航两个运行只是受控案例，不授任务成功概率、跨状态独立性或真实安全。阈值与乘积会随长度、支撑偏移变动，作者无额外专门前向的说法不销去估计、阈值校准及控制验收。

### [Domain-Invariant Latent Lookahead](https://arxiv.org/html/2609.37165v1)

§3、§4.1–4.4、限制 §5/A.1–A.2；Task-Domain encoder 从同任务跨视觉域与同域不同样本配对学两支，策略用特权 future latent 为辅助，当前观察与指令保持部署依据。训练设置绑定 view↔task 后打破关联的诊断、LIBERO-Plus 零样本与两类少量实机结果分开；相关变换不消除未覆盖初态/布局捷径，latent 指标不授语义因果或安全部署；额外配对和编码、动作评测都付费。

### [Rethinking Soft Tokens for Parallel Decoding](https://arxiv.org/html/2609.37391v1)

§4–6；从冻结 pretrained embedding 几何调整 soft token，与 vanilla 和 Euclidean 插值对照，后验更接近 agreement-seeking 而非可直接计算的 additive mixture。四个冻结 DLM、四数学/代码集合；这里构造、后验 proxy 与解码行为的出现不证明模型实际执行乘法聚合、所有组合一致或等算力生产更快，仍需固定采样协议、迭代及额外插值成本。

### [MAESTRO](https://arxiv.org/html/2609.37510v1)

§2–4；段落内结合 teacher-weighted coverage/distribution similarity 选何时及多久接替，另比较固定需求深度。Qwen3 0.6B/1.7B 英文 DAPO-Math/八数学基准与两个分量消融，峰值准确与保持偏好不同的干预深度；结束在最后一次接替之后也改变训练 response 长度与人口，不能把节约和全部改善都归 PDS，更不证明 off-policy 无偏或适用无可靠 teacher 的任务。

### [Faster and Better? Benchmark Bugs and Design Limitations Distort the Evaluation of VLA Acceleration](https://arxiv.org/html/2609.37771v1)

§3.2、§4–7.3、App. A。七基准诊断区分实际实现偏差（task/instruction、初始化、复现）与有效性设计（宽松 checker、物性与运动代理）；同初始化用轨迹核标签，修订后同 checkpoint 复跑。π0.5 等、A800/4090，作者在少数任务证实顺位反转；固定配置、率与平滑指标不授实机或普适加速，不能把采用条件推广为对所有基准不可信。Ch26 已有成功/运动/时延分账，新增 checker diagnosis 与回退，独立 actual POST 完成。

### [Mixture of Self-Improving Branches for Agent Harness Optimization](https://arxiv.org/html/2609.37834v1)

§3、§4.1/4.3–4.6、B.1–B.2；依据分支前沿在开发数据的互补覆盖调整子集，跨分支都会的例子退出局部目标，proposal 指引分权，部署 pre-route 到开发选的 branch head。数学、终端与软件任务三类比较；router 有不胜最强 head 的切片，test 顶点是分析 oracle，不是可部署选择。两个同时变化的机制、全搜索及反馈预算需区分，不用局部增长批准泛化、净成本或自主生产执行。

### [You Cannot Pick a Provider From the Price List](https://arxiv.org/html/2609.37902v1)

§2–7，三波次在线，GSM8K/MMLU/HumanEval endpoint-task 切片；低价渠道可能在某任务达标而在另一任务崩溃。FACET 将候选 provider×task 的外侧探测、serve 成本与回归监测分开，未认证走 anchor；5pp 与 90% 是测量示例阈值不是常数。在线有限确认与仿真/replay 分报，相关 evaluator 偏差能使认证失效；模型名不保证后端字节相同，真实价格、服务质量、探测预算和新任务稳态不外推。

### [Time-Anchored Diffusion Language Models](https://arxiv.org/html/2609.37924v1)

§3.4、§4–6；周期性 anchor 的 latent 与实时 denoiser 输入经 gate 融合，近时间共享而非每步精确特征；post-training rollout 近似实际 cache-stale 的联合分布，pretraining 从正向过程构造 noisy 对。DiffusionGemma-26B no-think 适配与 OWT DiT 从头训是两人口，不合并吞吐/质量；全训练、刷新、存储和漂移回退计费，不以少层数证明系统尾延迟或任意步长近似合格。

### [Alpha Diffusion Language Models](https://arxiv.org/html/2609.38066v1)

§3.1–3.3、§4；masked 目标的联合概率进 alpha loss，接近 CE 的极限与接近联合 mode 的端点有不同分布取舍；理论条件不能读成任意 alpha 都排除非法组合，批量实际训练还按 masked 长度归一。TinyGSM 同初始权重/训练续步与 SDAR-1.7B 迁移分开，其 GSM8K NFE 是质量–算量曲线，不是通用墙钟或保全部 mode；不与 E-MoE 的相关 reverse 采样混成同机制。

### [Sorted-F 2508.06133v5](https://arxiv.org/html/2508.06133v5)

精确 v5 §2–5/Theorem 4.1 与 [v4 同号定理](https://arxiv.org/html/2508.06133v4#Thmtheorem4.1)定点核。v4 已有离线 <48 界与启发式不继承保证；v5 改成 ≤40，明确有限 backlog、已知正整数 prompt/output、全请求在 t=0、单位时隙不间断 decode、Phase 1 每次精确选择。静态 peak-memory 是 Phase 1 的候选约束扩展，不等实际 Phase 2 内存停止动态记账；补的是受限证明，不授启发式搜索、未知输出、实际 kernel 时间或 Poisson 到达同界。当前无对该数值界的活动 Books 采用，不借修订重评首公开。

### [Collator 2605.14483v2](https://arxiv.org/html/2605.14483v2)

原 [05-15 LEMON v1](../../05/15/README.md) 属同族，名称不是新增机制。v2 §3、App. B/D/H/J 受影响内容：反事实重跑使用节点缓存，编辑跨度局部 credit 不改变执行结果必须重验；Fig.6 在作者定义的 capacity-weighted training token 口径记录约 8.90M vs 7.33M（+21.6%），执行侧 worker token 约 −11.1%；不同阶段的计数不是可相减的统一墙钟/美元成本，未计量冲突及完整生产控制循环。受限新成本证据不改原执行合同。

### [GLANCE 2609.00355v2](https://arxiv.org/html/2609.00355v2)

原 [09-02 GLANCE v1](../../09/02/README.md) 已完成 fused 状态供草稿/独立提交判断。v2 Table 1/App. C/E 比较重新报告同 SGLang 引擎、同轮预算，101 共有样本每任务的 paired bootstrap；几何平均 margin +1.3%，95% 区间约 +0.3～+2.2%；Captioning/TextVQA 仍反退，三低熵任务算 prefill 后才另报约 7.6～11.1% 优势，不能用该切片代表总体。约 3.05× 是相对 AR 的上限，不是平均相对 EAGLE3-VL 的提速；被审核的 greedy 输出相符不授任意随机采样或实际 SLO。v3 不在此回填。

### [AdaptiveSpec 2609.02897v2](https://arxiv.org/html/2609.02897v2)

原 [09-05 AdaptiveSpec v1](../../09/05/README.md) 只支持 A100/SGLang 的 greedy、batch=1；v2 §4.3、App. D–F 在 Qwen3-8B 的 batch sweep 到 16，GSM8K/MATH-500 相对 EAGLE-3 的吞吐优势逆转。温度 1 是 Llama-3.1-8B、三 seed 的独立实验，不可和 Qwen batch 合并；accuracy recovery 是相对 lossless baseline 的任务分数比，不证明目标分布保持。全预算与 tail 未披露或未测，不改理论验证/提交边界。

## 5. 缺口与下一步

普通待办为零；独立日级终审已通过。原滚动窗的验收与有效证据不重跑。

本窗终态保留项不用于正面证据、Books 或无遗漏断言。定点重开条件如下，不扩大旧研究：

- [Qwen Research/Blog](https://qwen.ai/research)：fresh原HTML/公开脚本仍为应用壳，浏览器替代超时；缺可确定本窗公开时间的研究目录。可接受官方带日期列表或具体文章/论文链接，重开SRC-QWEN未覆盖入口。
- [Seed Blog](https://seed.bytedance.com/en/blog)：无可提取文章目录；papers/research最新前缀已检查但不能替Blog。可接受官方带日期Blog列表/单文，重开SRC-BYTEDANCE-SEED的Blog子入口。
- [MiMo Blog](https://mimo.xiaomi.com/)：15卡片无时刻，首文已核09/27窗外，余项缺可靠日期；公开JS不能由首卡推全列表零。可接受其余卡片原文的公开日期/官方说明，重开SRC-XIAOMI-MIMO Blog未核日期项。
- [MiniMax Agent Tech Blog](https://agent.minimax.io/docs/techblog)：原页为空，官方llms索引定位techblog.md仍打开失败；缺本窗带日期目录与具体正文。可接受官方MD/HTML文章或带日期目录，重开SRC-MINIMAX Agent子入口。
- 混元补充窗按先前明确指令停止，没有访问任一相关入口，也不从旧查询推断补窗零命中。当前没有自动重开或换源计划。

Meta Blog 混排、Google Publications 年份目录与 DeepSeek Show All 限制相应辅助/后续入口；经过日级的官方带日期目录或具体文章才可重开对应范围。公开前缀不代表机构零遗漏。性能、理论或安全结论的未披露条件已在 §4 收窄；不把旧版本比较变成无边界队列。

## 6. 复核

复核者：独立复核（非作者）
结论：通过

独立核对 24 个初版和 4 个重要修订在官方公告中的实际分组、Sol 官方 RSS 与 Qwen 精确夜版，并核代表性正反例。Ch22 保留窗口相位及最差相位、不把均值或对照当普遍无损；Ch26 保留 checker 错误、物理模型和真实执行边界，实际段落、邻接与注记已读回。修订仅核受影响主张，旧21项、旧窗口及证据保留；撤回和受阻项不纳入正面采用。下文原验收不替代本次签署。

历史复核者：`sep22_resume_v3`（原日级最终 Gate，2026-10-01T15:06:01+08:00）；`apr29_close`参与原分批来源/写后复核。原结论通过。

最终实际复读六部分、两份源包的停止范围/冻结记录；核14来源到安全终态、日期/版本/准入、21唯一家族及19采用标记。全部候选的必要证据与具体owner PRE、实际两段及邻接POST按未变身份/命题有效复用：sep22亲核机构2与arXiv13（含2窄已有覆盖），apr29独立核其余6。既有覆盖只对应Ch5读出/因果分账和Ch66弃答分母/oracle权限，不称整配方已有。

排除抽检为机构2个核心说明（小企业支持、机器人职业估计），arXiv2个完整题摘（38203临床ASR、38219语料workflow）；代表来源/主题/理由，不是全部negative全文验证。风险检查核9具名当前Replacement说明及已完成的5个定点摘要比较，TensorHub收窄与现有owner一致；未将摘要相同当正文未变，未继续版本全量比较。没有验证所有分类/Revision、未读标题或互联网零遗漏；四外部子入口保留隔离，不作为Coverage或Evidence正面通过。

正式V3格式/一致性、21行与21证据节、本地链接/六标题/围栏、Stable ID及19采用标记唯一性检查通过；两源包和13个实际Books的限定`git diff --check`通过。全仓未暂存`git diff --check`通过；暂存区仍有本轮前的空白告警，未修改。保护既有staged/unstaged，未stage、commit或push。脚本通过不替代上述语义验收，未声称核代码或复现实验。
