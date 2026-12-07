# Daily Research — 2026-10-02

**规范：** V3
**窗口：** 2026-10-01T09:00:00+08:00 ～ 2026-10-02T09:00:00+08:00
**窗口说明：** 按用户 2026-11-21 授权只补遗漏；原窗口、候选日期、评分、链接和有效证据不搬移。
**补充窗口：** 2026-10-01 ～ 2026-10-01
**冻结候选日期：** [补查前原档](../_sources/daily-20261002/baseline-before-supplement-20261122.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T01:04:33+08:00

## 1. 结论

原窗口保留两个 MiniMax 材料家族：一个修正模型安全拒绝被自动重试的边界，一个放宽 CI Agent 的执行环境。前者已在第84章的状态机论证中补齐拒绝、暂态错误与输出提交点的区别；后者只记录版本化配置事实，不推断实际泄露或防护效果。原审对这两项均定点深入。OpenAI 两项原窗口新闻及 Anthropic 领域科研稿仍按原证据关闭。

补查恢复了 [10 月 1 日官方 arXiv 公告的主题切片](../_sources/daily-20261002/SUPPLEMENT_20261122.md)，并找到 Qwen Code 同日的版本增量。累计 **37 个唯一候选家族**：原窗 2 项，新增 28 个首公开或版本发布和 7 个不重复评分的实质修订；25 项标准审阅、12 项深入审阅。只有 DLFP 的反证这次写入第56章：混合 Prefill 控制器使用 host 调度间隔作反馈，不能把它当成设备已完成的迭代；单卡小模型的尾 ITL 收益同时有 TTFT 退让，换规模或设备拓扑不能继承。Herschel 的因果诊断主线已有 Ch69 覆盖。原 Ch84 整合不重做，同批已经在 [10 月 1 日日报](../01/README.md) 有效处理的条目不重列；机构与未披露可验证时间的覆盖限制仍在 §5。没有扫描每周组或启动其他历史游标。

## 2. 来源覆盖

原检查于 `2026-10-02T09:34:38+08:00` 留停点；[全球来源](../_sources/daily-20261002/GLOBAL.md)、[中国来源](../_sources/daily-20261002/CHINA.md)、[原 arXiv 停点](../_sources/daily-20261002/ARXIV.md)保留原范围与限制。自然日恢复另见[补查来源、停止与筛选](../_sources/daily-20261002/SUPPLEMENT_20261122.md)。以下范围不是全站逐篇验收。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index](https://openai.com/research/index/)首屏9项；原 [News RSS](https://openai.com/news/rss.xml)头12项，核至首个早于窗起点项；补窗按北京时间定位 RSS 项并读 The Den 核心 | 已检查 | 不声称 Research Index 或 RSS 覆盖机构所有研究；客户案例不当系统实验 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)首屏10项，最新Oct1→Sep30；Oct1科研稿core | 已检查 | 该稿时区/时刻未披露，不影响范围排除 |
| SRC-GOOGLE-AI | [DeepMind publications](https://deepmind.google/research/publications/)近期部分；补 [DeepMind RSS](https://deepmind.google/blog/rss.xml)及[Google Research RSS](https://research.google/blog/rss/)各100项；Argon 与 10-01 日报定点去重；[Research pubs](https://research.google/pubs/)1–15/11569 | 受阻 | 两个 Blog RSS 的自然日切片已检查；pubs 正式发表年份不能定位本窗首公开 |
| SRC-META-AI | [Blog](https://ai.meta.com/blog/)第1页、真实[Publications结果](https://ai.meta.com/results/?content_types%5B0%5D=publication)第1页前12近年项；之后混旧年份，未点Next | 受阻 | Research主入口无可读正文，结果排序不能证明日期覆盖 |
| SRC-QWEN | [旧首页](https://qwenlm.github.io/)官方迁移→[Research](https://qwen.ai/research)动态壳；原一次公开 asset 恢复、两次浏览器超时后停止；补以 [npm 登记](https://registry.npmjs.org/@qwen-code%2Fqwen-code)定位 [exact nightly](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.7-nightly.20260930.57e720bc97)，与前一 nightly 及受影响 PR 定点比对 | 受阻 | 工程 release 增量已处理；不能用它代替不可读的模型研究目录 |
| SRC-DEEPSEEK | [研究与动态](https://www.deepseek.com/news/)动态5项/研究10项；最新V4.1 Flash原日期Sep10，部署Sep14，均窗外 | 已检查 | 限于该公开目录，不重审旧机制/性能 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)可见22项；[组织](https://github.com/MoonshotAI)首屏10/42仓库按Updated，首位Sep30后更旧；自然日补看 [Kimi Code npm 登记](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code)无同日包事件 | 已检查 | Updated仅定位线索，不等首公开；不逐PR扫描全组织或以包记录断言无研究 |
| SRC-TENCENT-HUNYUAN | 原检查有[已保存的覆盖记录](../_sources/daily-20261002/CHINA.md#hunyuan-全部目录真实恢复) | 受阻 | 补充窗口按用户指示不复访、不替换入口；原记录仅支持其原窗口 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)全部/时间排序首屏15项至2025/12/09；[release](https://docs.z.ai/release-notes/new-released)和组织首屏；最新Aug26 | 已检查 | 在旧日期停，不扩历史查看更多 |
| SRC-BYTEDANCE-SEED | [Publications](https://seed.bytedance.com/en/public_papers)Newest→oldest，Page1的1–20/242至May14；[Research](https://seed.bytedance.com/en/research)5博客与SeedRealtime原页（Aug5） | 已检查 | 未遍历13页旧论文，范围外领域科研不扩池 |
| SRC-BAIDU-ERNIE | [Blog](https://ernie.baidu.com/blog/zh/)第1页10篇，最新May9；[ERNIE README](https://github.com/PaddlePaddle/ERNIE)更新/release栏 | 已检查 | 不扩Paddle其他仓库；旧榜单数字不重归本日 |
| SRC-XIAOMI-MIMO | [首页](https://mimo.xiaomi.com/)Paper8/Blog15；最新无日期卡片恢复原页Sep27，V2.6 iframe Sep22，Code landing及组织首屏 | 已检查 | Code landing无日期，隔离；没有据此确认站内零研究 |
| SRC-MINIMAX | [en Blog](https://www.minimax.io/blog)12项、中文Blog13项；[Agent Tech Blog](https://agent.minimax.io/docs/techblog)公开llms.txt→Agent Team；组织首屏10库触发4个release精确core/安全定点 | 已检查 | Agent Team正文日期不明，隔离；普通版本不扩为整库审计 |
| SRC-ARXIV | 原四主题 API 受限；补 [2026-10-01 官方 Catchup](https://arxiv.org/catchup?subject=cs.CL&date=2026-10-01)十二类完整显示批次，以系统、学习、多模态、Agent 主题相关标题及更正信号定向取题摘/原文，跨类按 arXiv ID 去重 | 已检查 | 目录公告日期不是提交日期；恢复的是约定主题切片，不是分类逐篇或全站无遗漏 |

## 3. 候选与判断

按唯一家族计数。Code0.6.1的诊断补齐不另加家族；OpenAgentCore0.0.3/0.0.4共同记录配置发布演进，不计两项贡献。补窗 arXiv 首发按公告日，修订按 exact version，不把旧报道或相关引用重复入选。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MiniMax Code v0.6.0](https://github.com/MiniMax-AI/minimax-code/releases/tag/v0.6.0) | 2026-10-01T21:56:17+08:00 | BYOK宽重试需排除安全拒绝，拒绝说明不得污染状态码分类；1 + 1 + 2 = 4 | 深入完成 | 整合：`AGENT-PLATFORM`，[Ch84状态机](../../../../books/part-07-agent/84-agent-platform.md#agent-runtime-state-machine) |
| [OpenAgentCore v0.0.3（含v0.0.4同窗演进）](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.0.3) | 2026-10-01T16:30:10+08:00 | 版本化CI Agent放宽工具/环境秘密边界，不能用main合入代替运行隔离；1 + 1 + 1 = 3 | 深入完成 | 仅报告：具体配置事实，无新增防护机制或已测安全结果 |
| [Decode-Latency Feedback Prefill v1](https://arxiv.org/html/2609.38386v1) | 2026-10-01 | 混合 Prefill 控制不能用 host cadence 自动代替真实执行完成；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-SCHEDULING`，[Ch56 跨轮进度段](../../../../books/part-05-inference-system/56-inference-scheduling.md#从单轮填满到跨轮进度) |
| [DEdit: Iterative Draft Editing for Speculative Decoding v1](https://arxiv.org/html/2609.38510v1) | 2026-10-01 | 用后位草稿修复前位错误，是否继续编辑由增加的可验收进度和暴露开销决定；2 + 2 + 2 = 6 | 标准完成 | 仅报告：编辑分支的受限工作点，未证连续批处理的净收益 |
| [Recovering Off-Policy Supervision for Speculative Decoding v1](https://arxiv.org/pdf/2609.38795v1) | 2026-10-01 | 用短 target rollout 恢复固定语料上的有效位置监督，而不是仅丢掉首错后的标签；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定语料和所测 DFlash 模型组的训练取舍，不是普遍标签恢复 |
| [Qwen Code v0.24.7-nightly.20260930.57e720bc97](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.7-nightly.20260930.57e720bc97) | 2026-10-01 | Broker 未知终态、Hosted durable approval 与恢复前实体核验改变已有运行契约；2 + 2 + 2 = 6 | 深入完成 | 仅报告：精确 nightly 的测试与身份边界，不授任意 exactly-once、通用恢复或生产可用性 |
| [Detectable Only Where It Is Confounded v2](https://arxiv.org/html/2609.10830v2) | 2026-10-01 | 重要修订：更正既有 membership 证据叙述，不重复评分 | 深入完成 | 仅报告：Ch72 不依赖修正的方向或点值 |
| [Three Ways Classical Test Theory Can Mislead About LLM Judges v2](https://arxiv.org/html/2609.29709v2) | 2026-10-01 | 重要修订：校正 null、差值解读与 Φ(λ) 估计口径，不重复评分 | 深入完成 | 仅报告：Ch66 不依赖修正的单值 |
| [On the Off-Policy Teacher in On-Policy Distillation v1](https://arxiv.org/html/2609.38360v1) | 2026-10-01 | student on-policy 不等于 teacher 能接续；以学生前缀为条件定期训练教师；2 + 2 + 2 = 6 | 标准完成 | 仅报告：可训练教师和可验证奖励下的工作点 |
| [Understanding Off- vs On-Policy Distillation v1](https://arxiv.org/html/2609.38666v1) | 2026-10-01 | 多教师概率聚合因 KL 方向而异，长后缀可以逆转 reverse-KL 的前缀偏好；2 + 2 + 2 = 6 | 标准完成 | 仅报告：条件理论与构造反例，未证大参数训练普适性 |
| [ReTaCo: Residual-Target Control for On-Policy Distillation v1](https://arxiv.org/html/2609.39275v1) | 2026-10-01 | top-k 条件形状与保留总质量分开监督；归一化可移走固定前缀最优点；2 + 2 + 2 = 6 | 标准完成 | 仅报告：目标函数与有限消融，不从固定前缀结论推训练收敛 |
| [No Task Vector Is an Island v1](https://arxiv.org/html/2609.39405v1) | 2026-10-01 | 退化的独立 OPD checkpoint 仍可能提供更有价值的合并方向；2 + 2 + 1 = 5 | 标准完成 | 仅报告：所测模型、任务和合并规则的对照 |
| [World-as-Graph v1](https://arxiv.org/html/2609.38927v1) | 2026-10-01 | 显式动态对象图为 latent rollout 增加关系与跨帧状态归纳偏置；2 + 1 + 2 = 5 | 标准完成 | 仅报告：成熟分支的受限图结构消融 |
| [PatchKV: Weight-Space Compensation of KV Cache v1](https://arxiv.org/html/2609.39329v1) | 2026-10-01 | 从完整 KV 参照拟出 context 专属 weight patch，以加载/隔离成本换重用时较低 KV 预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：静态单 context 复用，未证多 context 线上运行 |
| [UBTree: Parallel Tree Drafting via Unigram and Bigram Models v1](https://arxiv.org/html/2609.39972v1) | 2026-10-01 | 并行 proposer 后以 bigram 条件化筛树，并让训练区别多条可行续写；2 + 2 + 2 = 6 | 标准完成 | 仅报告：一定树预算和发布实现的接受/开销条件 |
| [Action Conditioned Bisimulation For GUI Agent Memory v1](https://arxiv.org/html/2609.38778v1) | 2026-10-01 | 外观一致不足以合并 GUI memory；以共同动作后的结果与后继块定义候选等价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限动作覆盖的单 benchmark 对照 |
| [ActionGuard: Tool Call Authorization under Poisoned Skills v1](https://arxiv.org/html/2609.39450v1) | 2026-10-01 | 执行前授权与行动生成分离，reviewer 按用户意图而非原始技能文本决策；2 + 2 + 2 = 6 | 深入完成 | 仅报告：防御评估，无通用授权证明 |
| [Herschel: Continuous Optimization of Production LLM Inference through On-Demand Profiling v1](https://arxiv.org/html/2609.40247v1) | 2026-10-01 | 选择性短窗采样和跨层校验把 profiler 成本纳入诊断；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-TRACE`，[Ch69 跨层 Trace 与因果](../../../../books/part-06-ai-infrastructure/69-trace.md#跨层-trace-只能提出因果候选不能自动证明根因)，仅报道工作点差异 |
| [DecoMoE: Decoupling Visual Propagation and Expert Computation v1](https://arxiv.org/html/2609.38823v1) | 2026-10-01 | 图像 token 退出层与文本路由的专家预算可分别控制；2 + 2 + 1 = 5 | 标准完成 | 仅报告：受限画质、计算及 profiler 计时 |
| [NAMOH: Scaling Parameter and Context in Attention v1](https://arxiv.org/html/2609.38832v1) | 2026-10-01 | 让 token 路由决定每个 head 的驻留历史，而非在读完 KV 后再选；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控训练规模与路由平衡下的存储工作点 |
| [Shifting Mechanisms: How Positional Encoding Choice Shapes In-Context Retrieval v1](https://arxiv.org/html/2609.38530v1) | 2026-10-01 | 位置设计令长上下文从位置取证偏向语义取证，竞争 key 有反退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：机制探针与实测取舍，不改 Ch13 的位置设计主线 |
| [Unlearnable, or Unmeasured? v1](https://arxiv.org/html/2609.40115v1) | 2026-10-01 | 固定采样预算下的全错标签不等于 RLVR 任务不可学；2 + 2 + 2 = 6 | 标准完成 | 仅报告：筛选诊断，不能推任何零命中都靠增采解决 |
| [What Pretraining and Midtraining Make Learnable from Rewards? v1](https://arxiv.org/html/2609.38446v1) | 2026-10-01 | 同奖励的训练实例不能识别所需外推计算，先前 source prediction 约束执行或检索机制；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限世界的构造及迁移对照 |
| [When Instructions Retrieve Trajectories v1](https://arxiv.org/html/2609.39971v1) | 2026-10-01 | 将指令解释为检索与将其绑定到正确动作分开测，等反事实条件检验 ECT；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测任务和匹配训练对照，非通用 VLA 保证 |
| [SEGUE: State-Grounded Transitions for Mid-Stream Prompt Switches v1](https://arxiv.org/html/2609.38691v1) | 2026-10-01 | 交互切换单独维护介于旧/新 prompt 的物理中间状态与监督时间窗口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：开放视频的受限过渡指标，不证真实物理轨迹 |
| [PARK: Accurate Block Retrieval for Sparse Attention in Video Diffusion Transformers v1](https://arxiv.org/html/2609.38978v1) | 2026-10-01 | 代表向量与可变块聚合应按已覆盖注意力质量来选，减少稀疏检索误差；2 + 2 + 1 = 5 | 标准完成 | 仅报告：固定视频 DiT、掩码复用和硬件工作点 |
| [DeCoPrune: Efficient KV-Cache Pruning for Autoregressive Video Diffusion v1](https://arxiv.org/html/2609.39096v1) | 2026-10-01 | 用 denoising-consistency 探针判断历史状态可删除性，不能由 token 年龄单独决定；2 + 2 + 1 = 5 | 标准完成 | 仅报告：续写吞吐与重访质量工作点 |
| [ID Balancing: Stable Training of Extremely Sparse MoE via PID-Based Load Control v1](https://arxiv.org/html/2609.39137v1) | 2026-10-01 | 比仅取负载误差符号多用误差幅度与恶化信号调节专家选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定 Top-K 和训练分布内对照 |
| [RoPE at the End of Its Rope? v1](https://arxiv.org/html/2609.39929v1) | 2026-10-01 | 区分语义排序反转和位置不可辨两种失效，再用激活诊断选频带干预；2 + 2 + 2 = 6 | 标准完成 | 仅报告：条件频谱界与探索性配置筛选 |
| [LOCI: Spatial Linear Memory for Streaming World Models v1](https://arxiv.org/html/2609.40222v1) | 2026-10-01 | 空间投影递归摘要与有界原观察缓冲分工，等预算测重访；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单骨干、渲染轨迹和零样本测试 |
| [Scaling Laws for Looped Mixture of Experts v1](https://arxiv.org/html/2609.40316v1) | 2026-10-01 | 循环次数和稀疏度共同决定有效容量曲线的收益与饱和点；2 + 2 + 2 = 6 | 标准完成 | 仅报告：拟合域内的架构/算力取舍 |
| [Explicit Trajectory Diversity for RL-Based Post-Training of LLM Agents v1](https://arxiv.org/html/2609.38805v1) | 2026-10-01 | 用可解释轨迹 descriptor 定义组级行为多样性，而非默认 entropy 保证策略多样；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限环境与 descriptor 选择的实验 |
| [Unlearning Reward Specification v2](https://arxiv.org/html/2608.17804v2) | 2026-10-01 | 重要修订：新增 broad-topic helpfulness 与独立 held-out audit，替代终端 rollout 侧分析，不重复评分 | 深入完成 | 仅报告：行为端点的独立分账，不能证明参数删忆 |
| [PROJECTMEM v2](https://arxiv.org/html/2606.12329v2) | 2026-10-01 | 重要修订：扩大作者自用观察窗、跨机去重并校正原重叠期分母，不重复评分 | 深入完成 | 仅报告：观察覆盖变化，不把作者自用升级成普遍效用 |
| [Tracing Low-Precision Attention Collapse v2](https://arxiv.org/html/2608.02091v2) | 2026-10-01 | 重要修订：修正 streaming core 的故障定位解释及控制分析，不重复评分 | 深入完成 | 仅报告：受控失效路径，不由小模型注入实验推广 GPU 训练通病 |
| [Don't Repeat Yourself: Self-Supervised Fine-Tuning for Coverage v2](https://arxiv.org/html/2609.31688v2) | 2026-10-01 | 重要修订：校正过滤消融，不重复评分 | 深入完成 | 仅报告：指定训练集与采样预算下保留有限对照 |
| [ATM: Why Latent World Models Can Fail to Plan v2](https://arxiv.org/html/2606.09028v2) | 2026-10-01 | 重要修订：以 Bayes inverse risk 明确定义动作可识别性，分层解释真/预测域对角与迁移，不重复评分 | 深入完成 | 仅报告：受限诊断，不作 simulator-free 验收 |


## 4. 证据与知识整合

### [MiniMax Code v0.6.0](https://github.com/MiniMax-AI/minimax-code/releases/tag/v0.6.0)

Release API原字段 `published_at="2026-10-01T13:56:17Z"`，绑定[精确commit 9150441](https://github.com/MiniMax-AI/minimax-code/commit/9150441bfbd81d7f59ac88d222878c3a532f34a4)；代码提交时刻只作artifact身份，不替代公开事件。初校曾拟按普通局部修复关闭，独立复核指出这是实际拒绝/恢复边界纠错，已改判保留。

关键证据是 `llm-error-classifier.ts` 的拒绝优先返回、`llm-retry.ts` 中BYOK retry-all拒绝例外，以及对应单测：拒绝说明含500仍只一次尝试并归content_filter；TLS record错误在输出前可恢复、可见输出后不透明重放。只深入这些受影响路径，不遍历35文件无关变化。证据是公开实现及测试断言，**本任务未运行测试或验证真实服务**，不证明所有provider分类正确、零重复计费或安全拒绝质量。没有性能数字；模型、硬件、精度、长度、batch、并发与SLO不是这项静态路径判断的评价对象，真实负载验证Not Disclosed。

现有Ch84解释run状态与可恢复transition，但该位置尚未明确拒绝覆盖重试兜底和输出提交点。已在“Agent Runtime State Machine”的transition说明后、Observation节前融入两段：调用失败≠继续许可；拒绝≠整个任务终态；错误语义及部分输出影响恢复选择。保留暂态重试的成立条件、adapter维护成本、未知信号停止/人工fallback；唯一owner是`AGENT-PLATFORM`，未在Security章重复写机制。非作者实际写后复核已通过，不是仅登记“已吸收”。

### [OpenAgentCore v0.0.3（含v0.0.4同窗演进）](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.0.3)

Release原字段 `published_at="2026-10-01T08:30:10Z"`、[后续v0.0.4](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.0.4)为`09:10:13Z`。两tag内的[workflow](https://github.com/MiniMax-AI/OpenAgentCore/blob/v0.0.3/.github/workflows/ci-review.yml)实际含c4402变化，因此使用本窗release里的版本化源状态；不把commit时间当首次push，也不声称Linux分发包会运行该CI。

定点读取精确workflow：main push/core-check完成触发、固定head_sha、checkout不保存credentials、GitHub token仍read scope；但子进程环境scrub关闭并扩大工具集合，原提示/网络限制被撤除。这是具体边界变化，不能因普通分发标签跳过。源码可证明配置，不能证明执行中秘密确实泄露、模型被注入或已获得GitHub写权限。没有对照安全评价和真实执行trace，不推定此策略安全或不安全的发生率。仅报告这个发布事实，不用单项配置变化为书稿制造新安全定律。

### [Decode-Latency Feedback Prefill v1](https://arxiv.org/html/2609.38386v1)

§3–4 只在已有 Decode 且本轮有混合 Prefill 时按上一轮采样比例限制下一 chunk，孤立 Prefill 不限。§5.1/Table 1 固定单 A100 80 GB、vLLM 0.17.1、BF16 Qwen3-0.6B、合成 Agent 16,384/256 token、开放 Poisson 到达 1 请求/s、上限 64 sequences / 8,192 batch tokens、Prefix Caching 关闭。三组各 100 请求配对的 P99 ITL 平均下降 27.7%（试验级 95% CI 21.0%–34.3%），P99 TTFT 同时上升 34.8%；SLO（TTFT ≤5s、均值 ITL ≤35ms、E2E ≤14s）合规不变、greedy token 对账一致。§6 的 8B、32B 与双卡没有泛化，host scheduler-call cadence 在异步提交下不等于设备已完成时间；§9 的完成事件方案未验证。本轮只在 Ch56 L334 和同章证据注写入反馈时钟反例、双延迟对账和保守回退；实际写后由非作者复核，不宣称端侧或通用改进。

### [DEdit: Iterative Draft Editing for Speculative Decoding v1](https://arxiv.org/html/2609.38510v1)

§3 修订的是未提交的草稿：后位候选可成为前位重写的双向条件；ProposalMix 将首轮预测和正确 token 按置信度混合以学习何时保留，最终 prefix 仍由 AR target 验证。§4/Tables 1–3 分别核端到端、同窗消融与固定权重的可见性干预。Table 1 的 Qwen3-4B/8B 用单 H100、batch=1、输出上限 2,048、七套任务、无思考模式；greedy 下作者报 5.72×/5.97× 相对 AR，主行 DEdit W32 是从 W16 续训 3K steps、其他主对照 W16，不能全归因编辑。App. C/D 区分 draft CUDA Graph 与 eager target、host enqueue 隐藏的成本，另约三分之二编辑不增加接受前缀；作者未证 continuous batching 的收益。精度以原实验具体配置为限，服务 SLO 未披露。此分支仅作工作点记录。

### [Recovering Off-Policy Supervision for Speculative Decoding v1](https://arxiv.org/pdf/2609.38795v1)

§3–4 只替换基于固定外部语料的监督：ALR 从 anchor 短跑 target 以替换 diverged slot 标签；IRA 把 anchor 放进同一 rollout 并复用已有 target 特征，不是免除初始 rollout 成本，也不改变验收算法。§5 Tables 1–4 用同语料 DFlash、erase / survival-weighted erase、ALR 单项、ALR+IRA 和部分 target-regeneration 对照；App. F 的视觉训练为 4×H100 80 GB / FSDP，§5 wall timing 用 H100 并有 A100 复测，两者分账。最高 +36.5% 是部分 8B 配置相对同语料 DFlash 的 greedy **接受长度**，不是一致的加速幅度；DocVQA 中 ALR 单项可输给 erase，收益随 epoch、anchor、rollout depth 与数据变化。被选定的文本/视觉任务和 T=0/1 不证明任意 target/温度、线上批处理与 SLO；不从后来 v2 回填本窗 v1。

### [Qwen Code v0.24.7-nightly.20260930.57e720bc97](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.7-nightly.20260930.57e720bc97)

见[精确版本和变化链](../_sources/daily-20261002/SUPPLEMENT_20261122.md#官方工程及机构来源差额)。Broker 两条回归只证明版本约束：未真正 dispatch 的 provider start 不得被读取为已准备并无限等待；原 worker 无法回答时，已有 UNKNOWN 不因内部路由错误改写，原能回答时仍可对账，测试对同一操作不新增 dispatch。Hosted 两条变更把工具请求的等待状态与 creator 许可决定分开，API/WebShell 提交持久动作，完成以已提交决策为准；并非每种工具都使用 Workspace 审批。冷恢复只在配置允许的可信单机 Linux，对原定位和已保留数据核验；不证明迁移、多宿主、高可用恢复或安全绕过不可能。证据为发布、变更与作者测试，未本地运行。Ch84 已有日志、授权、未知结果不自动重放与恢复分责，本日保留发行实现证据，不把这些路径当作更广保证。

### [Detectable Only Where It Is Confounded v2](https://arxiv.org/html/2609.10830v2)

§3.3、§6–7 与 App. B 更正比较对象、13B 单点 edit gap 和组合控制的方向；修订声明不改变 v1 实测结果。[09-11 原证据](../../09/11/README.md)与 [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)仅依赖 duplication、对照身份必须可辨与非普遍可识别性，不依赖这三处被更正的表述；不把作者的更正外推为成员识别能力。

### [Three Ways Classical Test Theory Can Mislead About LLM Judges v2](https://arxiv.org/html/2609.29709v2)

§2–5 及附录把 gold-computed null 加到三项统计，修正 Livingston–Lewis 差值解读并改用 Brennan 的 Φ(λ) 估计。只能在这些数据、评分者和 facet 下读差值；不能再把原方向/点值当准确性判断。[09-25 原证据](../../09/25/README.md)与 [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)采用的是必须声明 facet/estimand、可靠性不等于准确性，不依赖被修正点值，不动旧采用链。

### [On the Off-Policy Teacher in On-Policy Distillation v1](https://arxiv.org/html/2609.38360v1)

§3.2 给可训练 teacher 定期续写学生已到达的前缀，只用独立可验结果更新 teacher 自己生成的尾部，再同步回给 student 提供 token 监督。§4/Tables 1–4 比冻结 OPD、截断/裁剪、介入与 GRPO；Qwen3-4B 和 8B teacher→1.7B 的数学平均在三训练种子分别比 OPD 高 2.2、2.6pp，附有另一模型家族和函数级代码；A100 40GB 集群，评价 4–32 次按题集分开。App. A/B 控制延长冻结 OPD 但仍有新增 teacher rollout、训练及同步开销；只支持白盒、可验领域，不外推长程互动、API teacher 或净成本。

### [Understanding Off- vs On-Policy Distillation v1](https://arxiv.org/html/2609.38666v1)

§3–6 的有限多教师 sequence policy 模型中，针对同一 context 的 forward KL 给算术混合，reverse KL 给归一化几何聚合；后者的 token 条件还取决于各前缀后续质量。Proposition 6.5 在每个 response 概率为正、二元词表且 horizon 足够长时构造逆转，不能读成 OPD 必然偏好错误或 forward KL 始终好。Regret 的 tabular 以及函数近似假设均是模型条件，不是实机或训练预算基准；不填无关 GPU/SLO。

### [ReTaCo: Residual-Target Control for On-Policy Distillation v1](https://arxiv.org/html/2609.39275v1)

§3 将 top-k 条件形状与 top-k 总质量拆开，把剩余质量放进一个 residual bucket；固定 prefix 的人口目标在 β=0 保留 teacher 总质量，不能恢复 tail 内每个 token，也不保证随 rollout 更新的训练收敛。§4 Tables 1–2 用三组 teacher–student、数学 avg@8 和代码 pass@1，默认 k=16；Qwen3.5 配置 16×H200，EOPD 另用了不同 reverse 更新与 gate，因此主表不是只去掉归一化的等因子对照。组件消融中部分数学任务移除 mass 项反升，不能将所有准确率增益归因于质量守恒。记录有限目标差和通信取舍，不改书。

### [No Task Vector Is an Island v1](https://arxiv.org/html/2609.39405v1)

§2–4/Table 1–4 把 OPD/RL 更新都相对于共享初始 checkpoint 比较，分同任务合并与跨任务合并；五域、两个 backbone 下跨域 OPD 组合在 7/8 个 backbone×规则比较平均更高，单任务 SmolLM3-3B code 的等全局范数对照支持方向互补，而非只有权重幅度。三次报告重复与既定 merge 规则不等同于更多模型家族、训练费用或 optimizer state 的同预算保证。

### [World-as-Graph v1](https://arxiv.org/html/2609.38927v1)

§2 动态 slot 邻接和关系遮蔽用于学对象转移，部署不保留遮蔽训练头，关系只约束 latent graph，不认证真实因果。§3 Tables 1–4 在 CLEVRER / PushT 对 C-JEPA 等比较，区分 VideoSAUR/SAVi encoder 与 planning token budget；移除动态图、memory 或替换遮蔽的对照只支持这些配置的互补，不能证明任意物体感知、预算或真实机器人环境的收益。采样窗口和额外图历史进入成本。

### [PatchKV: Weight-Space Compensation of KV Cache v1](https://arxiv.org/html/2609.39329v1)

§2 以 full-cache 的参照 query 激活为目标拟 ridge patch；§3 Figures 2/4、Tables 1–4 按同 cache 预算比较 KVzip 和 Attention Matching 各自有无 patch，覆盖 SCBench、SQuAD、NIAH、GSM8K 及 Qwen2.5-7B-1M 等，参照 query 不同对取证/问答的帮助不同。静态合入后图不变不等免费：要先做完整 KV、拟合与保留上下文专属权重，参考 query 可能偏离未来请求，多 context 并发需要额外状态管理，App. D 明确未验证。无通用 SLO 结论。

### [UBTree: Parallel Tree Drafting via Unigram and Bigram Models v1](https://arxiv.org/html/2609.39972v1)

§3 并行 proposer 给选项，再由相邻 token 条件打分并裁剪树；训练用更有分散度的 target 候选和 top-k 条件目标，target 仍决定提交。§4 Table 1 将某些论文报告对照与重训对照分列，不能将所有比较当同预算；Table 2 单 H200/BF16/SGLang、C=1/8/16/32、T=1，方法与并发分别调树预算，比较的是同并发总输出吞吐。接受长度含 target bonus；树构建、验证宽度、重训与显存计费，不转成通用延迟或服务 SLO。

### [Action Conditioned Bisimulation For GUI Agent Memory v1](https://arxiv.org/html/2609.38778v1)

§2 以共同可执行动作的结果和后继块决定合并；观测等价不能推出未试动作等价。§3 Table 1 固定 Qwen3-8B greedy、MiniWoB++ 十任务、单训练/环境运行结构、每设置 400 配对测试单元；保持相同探索 detour 而清空记忆、以及无 action-conditioning / 原 successor merge 的对照均未获得同等改进。实验中置于所有组前的手工捷径与早期探索成本须保留，不能把单基准行为提升外推真实 GUI、持久身份或任意安全权限。

### [ActionGuard: Tool Call Authorization under Poisoned Skills v1](https://arxiv.org/html/2609.39450v1)

§4–7 的执行边界仍以真实用户意图、被审工具行为和受限 profile 作为授权证据，而不是把原始技能文本作为可授信输入。五种 reviewer、139/180 两组固定评估样本、条件重复三次，分报安全和任务成功，并有整次阻断连带丢掉良性任务的反例。论文证明的是该拦截器在作者特定环境中的检测与过拒取舍，未证对任意工具的覆盖、绝对不会误放或可替代隔离技术。仅保留防御证据，不复述攻击内容或复现步骤。

### [Herschel: Continuous Optimization of Production LLM Inference through On-Demand Profiling v1](https://arxiv.org/html/2609.40247v1)

§5–7 在短窗运行时附着采集 Python 与设备活动，把跨层记录用于提出可独立验证的修改。§8.1 用 8×H20 主机、BF16、Qwen3-32B TP2 和 235B-A22B TP8，4K/8K 输入、512 输出、并发32/64，分别比未 profile、py-spy 与 PyTorch profiler。启用 full 的活跃采集窗下小于 0.5% TTFT / 7% TPOT 开销不是长期免费，30s 采集可产生约 265 MiB；关闭 CUPTI 减扰也失去设备证据。§9.3 的无消费者 draft 工作仅是已验证生产案例，不由高/低设备利用率猜根因。Ch69 已承载 request identity、跨层时间链与干预验证的区分，不重复写通用机制。

### [DecoMoE: Decoupling Visual Propagation and Expert Computation v1](https://arxiv.org/html/2609.38823v1)

§3 用输入估计视觉 token 退出层，退出后才按文本路由校准保连续专家前缀；§4 Tables 1–3 在 Qwen3-VL-MoE 与 InternVL3.5-30B-A3B 上比较满计算、单件和固定前缀。六测项保留率是聚合，不能覆盖稀有视觉任务，TFLOPs 是理论值、latency 是 profiler CUDA time，不是服务 E2E。路由前缀需校准，模型、输入分布和保真目标变化应重验。

### [NAMOH: Scaling Parameter and Context in Attention v1](https://arxiv.org/html/2609.38832v1)

§3 让每个 token 只有选中 head 保存其 KV，而且 head 只对自己的历史子序列做 causal attention；减少每头读历史需要均衡路由，不能由期望占用推出最热 head 上限。§4 Tables 2–4 对同总/活跃参数的稠密模型、路由以及位置配置分开对照，训练/效率为作者 A100 配置，不等可以热换现有 checkpoint 或当前 runtime 能摊平不等长 head 的组织费用。已读实证只支持原训练规模和所测序列。

### [Shifting Mechanisms: How Positional Encoding Choice Shapes In-Context Retrieval v1](https://arxiv.org/html/2609.38530v1)

§3–5 Tables 1–3 分开八家族 22 个 checkpoint 的观察、同训练中的 RoPE/SWA-RoPE/SWA-NoPE 控制、线性探针和实际任务。仅局部位置编码使取证更偏语义，在多目标/QA 上帮助并不消除竞争 key 的回退；探针能读出索引不是模型必须使用它。未证明位置编码移除在其他架构、预算或真实 long-context 流量普遍更好，现有书稿不改。

### [Unlearnable, or Unmeasured? v1](https://arxiv.org/html/2609.40115v1)

§2–4 和控制表将固定预算下通过率估计、不同 prompt/answer checker、后续训练收益分开；retrospective/cross-model 一些结果复用同一生成批，并不提供独立前瞻验证，附录把 Qwen2.5-1.5B 排为 excluded diagnostic。等到更多样本前不得称全错题不可学，但增加采样也不能挽救错误 verifier、难度阈值或没有可用策略支持的题。只用作有限预算的诊断边界，不变成默认训练调度。

### [What Pretraining and Midtraining Make Learnable from Rewards? v1](https://arxiv.org/html/2609.38446v1)

§3–5 分开两个环境（顺序状态与检索记忆）的不可识别构造，和在给定随机初始化/样本梯度路径下可实现的源预测再适配；§6/Tables 1–2 以 8-world 的真 source / 随机或替代 source 对照并分账迁移的 entry、gain、final 结果。合成环境与公开 GSM8K/HotpotQA 的作用不同，不证任何学习算法自动学到指定执行、不把迁移前准确率计作 RL 新能力。

### [When Instructions Retrieve Trajectories v1](https://arxiv.org/html/2609.39971v1)

§3–5/Tables 1–3 把语义不变的改写、目标绑定改变与环境扰动分为不同对照，ECT 数据和损失分别消融；冻结 LM 分支匹配训练步、batch 和可训参数，官方全量微调/GR00T checkpoint 不是同预算重训。结果支持这组机器人任务中“检索熟悉轨迹”和“响应正确 referent”不可混为一谈，不给开放部署、现场安全或普遍动作因果保证。

### [SEGUE: State-Grounded Transitions for Mid-Stream Prompt Switches v1](https://arxiv.org/html/2609.38691v1)

§3 使过渡 planner 指定中间状态和持续时间；SpanDMD 在完整 rollout 看上下文，但训练残差只留在该 prompt 的段内。§4 Tables 1–3 区分原 renderer、叠加 planner 和重新训练，在 1,800 次 OpenTrans-360 切换上将过渡评分从 0.866 提到 0.887（case-bootstrap 差异区间 [0.017,0.031]）；人评与图像/过渡指标分开。未测端到端服务 SLO，不由额外 planner 证明真实物理、长程身份或继续交互成本可忽略。

### [PARK: Accurate Block Retrieval for Sparse Attention in Video Diffusion Transformers v1](https://arxiv.org/html/2609.38978v1)

§4–5 改变块表示与 top-p 质量检索；§6 Table 1 的注意力质量召回和 Table 2 的视频输出质量/时延并非一个指标。单 A800、720p、50 去噪步、开始 20% dense、每 10 步刷新 mask/聚类、固定 p=0.9 比较多种 training-free sparse baseline。质量和速度结论受 tile、刷新率、warmup 及 GPU 实现影响，不能把低层召回当视频质量或跨 runtime 保证。只读论文，不访问任何机构研究入口。

### [DeCoPrune: Efficient KV-Cache Pruning for Autoregressive Video Diffusion v1](https://arxiv.org/html/2609.39096v1)

§3 的去噪一致性探针选择保留旧块，近期和 sink 窗口不等删；§4/Table 1 用四 H200、LingBot World v2、832×480/16fps、固定四步去噪，控制相同 sink/recent 和 RoPE 重编号并比较等裁剪比例 random。CMBench/VBench 三种子只测 continuation FPS，排除 prefix processing；跨 backbone 长程能力、探针额外工作和显存仍需按实际完整成本衡量。

### [ID Balancing: Stable Training of Extremely Sparse MoE via PID-Based Load Control v1](https://arxiv.org/html/2609.39137v1)

§3–4 将辅助损失之外的 expert selection bias 做误差幅度积分、只在恶化时加差分并居中；组合权重与选择分离。Tables 1–3 在 18.9B 总/约 1B 活跃、768 experts、120B tokens 的 Top-3/5/10 和不同学习率下，与符号步长等对照同时核负载尾、语言模型 loss 和 downstream。长期反馈反应仍需按更新频率/学习率校准；作者未证明该控制在其他路由器、刷新频率或生产通信下稳定。

### [RoPE at the End of Its Rope? v1](https://arxiv.org/html/2609.39929v1)

§2–3 以校准假设和有限窗口区分位置敏感性与语义稳定性；§4 与 Appendix 含缓存激活的 profiler 和探索性频带干预。Qwen/Llama 的 49 设置诊断与不同 header/生成上限的干预不能相加为独立样本；位置与语义两个方向需分别复验。只采用诊断边界，不保存为生产建议的出厂参数，也不声称获得普适的上下文长度上限。

### [LOCI: Spatial Linear Memory for Streaming World Models v1](https://arxiv.org/html/2609.40222v1)

§3–5 把空间投影递归更新的粗状态与有限 bank 的显式原观察分开；Table 2 对同 Wan2.2-TI2V-5B 初始化、训练数据与 5,000 steps 的 full softmax 保同 KV 约束，递归额外约 90.7M 参数。外部官方 checkpoint 只作比较；MIND/WBench 与 Unreal 重访按不同协议报告，轨迹不是实拍，所有模型 benchmark 平均 PSNR 低于 15 dB。内存工作点不能推出无限世界一致性或录制内容已真实恢复。

### [Scaling Laws for Looped Mixture of Experts v1](https://arxiv.org/html/2609.40316v1)

§3–4 扫 0.3/0.6/1.0B 活跃参数、100–500B tokens、1–16 专家扩张倍数、1–8 复用轮次，固定 middle-cycle 而非任意共享图；Table 2 的等训练 FLOPs 与不同测试循环费用分开。有限饱和函数是对所测配置拟合，不是数学定律或按减少权重就必然省 wall time；保留更多前向、激活与路由费用，不把相同元参数推广到其他模型和训练数据。

### [Explicit Trajectory Diversity for RL-Based Post-Training of LLM Agents v1](https://arxiv.org/html/2609.38805v1)

§3–4 把 location/action-type 等分量映射到成组轨迹，控制 pairwise / DPP diversity，同时报告成功率；ALFWorld 与 Sokoban 对 GiGPO 及不同权重的消融表明 descriptor 改变所学多样方向，有配置提高 diversity 但牺牲部分任务成功。环境和人工 descriptor 限定泛化，不能把更高的设计指标认成更泛的有效策略或安全探索。

### [Unlearning Reward Specification v2](https://arxiv.org/html/2608.17804v2)

[08-20](../../08/20/README.md) 的 v1 已有行为/遗忘分数分责。v2 §4–6/Table 2 改用独立模型审阅留出题的 broad-topic helpfulness、semantic leak 和 refusal/avoidance；标签可同时为真，拒绝/避免不是帮助性的补事件。对每个模型规模/奖励按 10 个实体分报，限 RWKU/Qwen2.5/LoRA、warm-start 等设定；审计独立于训练奖励不是人工真实证据，也不是参数级删除。原采信不变。

### [PROJECTMEM v2](https://arxiv.org/html/2606.12329v2)

[06-11](../../06/11/README.md) 原完整版本 v1 为作者两个月、10 项目 / 207 events。v2 的 Evaluation / Self-study 扩至作者两机器六个月、27 项目 / 3,228 unique events；连原重叠期也因更广收集成为 11 / 275，而不是同样本累计口径。强长尾、作者自选工具及未记录事件仍在；这提高可行性观察覆盖，不证记忆增加任务成功或应扩大用途，Ch77 不改。

### [Tracing Low-Precision Attention Collapse v2](https://arxiv.org/html/2608.02091v2)

§2/Table 1 将同一 tiled 数据流下 streaming accumulator 改 FP32 的比较从「实现名」收窄到故障位置；§3–5 的注入与阻断用于区分出错源与共同 QK 放大路径，post-reduction 出错不被同一 streaming-only 修改消除。保留作者 GPT-2 类模型、数值设定和受控扰动；不把扰动实验变成一般训练修复或推荐 FP32 全替换，不采用旧版不精确叙述。

### [Don't Repeat Yourself: Self-Supervised Fine-Tuning for Coverage v2](https://arxiv.org/html/2609.31688v2)

App. E 在 Qwen3-4B-Instruct-2507 的相同 K=5 候选、seed-0 任务分割、五 epoch 与 held-out 问题上对比 Stage 2 过滤，Stage 1 没有删除先前失败尝试。过滤使三个基准 pass@1 提高，但 pass@100 只在 DS-1000 的区间排除零；同时改变有效训练/验证目标及 optimizer 更新计数，只有一个训练种子。仅替代受影响消融，不能外推「正确性过滤无用」。

### [ATM: Why Latent World Models Can Fail to Plan v2](https://arxiv.org/html/2606.09028v2)

[v1](https://arxiv.org/html/2606.09028v1) 已有 2×2 矩阵和条件 ranking，不把它们称为新增。v2 §3–5 将真转移可识别性列主诊断、真到预测迁移列附加诊断；对照中预测域预测动作越准确，未必能回到真实域。OGBench-Cube App. C 的 98.81% 只计 simulator success 差超过 5% 的筛后 pair，不能解释为绝对成功预测或不同模型家族无需校准。修订增量限诊断层次和 Bayes inverse risk 的定义，不替换原 [Planning Limits](../01/README.md) 的设计证据或再写 owner。

## 5. 缺口与下一步

无可执行待办。以下是**外部终态保留项**，不算 Coverage/Evidence 通过，不支持正面证据、Books 采用或无遗漏断言。各项定点重开条件如下：

- **arXiv 原滚动窗与本次范围**：原运行的主题 API/新批次延迟是历史限制；本轮已恢复 2026-10-01 自然日的官方批次及约定主题切片，不再把自然日记为受阻，也不补 10-02 北京时间这部分原滚动窗。
- **混元 Research**：沿用原有证据，仅对补充窗口保留限制；按用户要求不复访、不重试、不走替代入口。仅在用户改变限制并有必要材料时定点重开，不由其他来源推导该机构不存在本日增量。
- **Qwen动态Research**：[官方入口](https://qwen.ai/research)仅取得壳，有限浏览器恢复超时。需要可读公开列表、相关日期与核心原文；官方feed/API或保存该列表HTML可替代。只重开本窗切片。
- **Google Research pubs首公开定位**：[默认目录](https://research.google/pubs/)只有出版年份，不能确定本窗；需要本窗主题的首次公开排序/日期过滤结果，或具体原论文及作者公告。已有Blog/DeepMind切片不受影响，不重跑全部年份。
- **Meta研究目录时间定位**：[Publications结果](https://ai.meta.com/results/?content_types%5B0%5D=publication)混旧年份且未核完整排序。需要带可验证首公开字段的本窗结果或具体材料；可读官方列表/导出可替代。只恢复受影响条目。
- **无日期官方材料**：[MiMo Code landing](https://mimo.xiaomi.com/coder/index.html?lang=en)、[MiniMax Agent Team](https://agent.minimax.io/docs/techblog)：必要公开/重要修改日期未披露。当前不当作确定本窗家族；官方带时间公告或精确事件可恢复身份后再判断，不以发现日期补造时刻。

以上不要求用户提供整个机构历史数据。当前无已识别候选必要正文缺失；以后材料恢复只重开对应保留项。

## 6. 复核

复核者：root（增量非作者）。

结论：通过

核对新增 28 个首公开或版本事件和 7 项不重复计分的实质修订：逐项比对题摘/命题、原源定位、06:19 版本发行、评分与 Books 处置；独立对 arXiv 候选逐个匹配当日 New/Replacement，ActionGuard 另核 primary 类别当日 New。未将重发、作者字段修订、零领域贡献或宽列表数量当入选，以临床题摘、有限配方反例、撤回与此前同批去重为负侧校验。重点重开 DLFP 实验、ReTaCo 目标与对照、权重补偿与缓存身份、未知状态恢复门和两篇公开更正；其余按已落盘必要证据核支持与反侧，不扩读全版本。实际回读第56章新增正文、邻接和末注；第69章已有覆盖无需写入。冻结原两条候选完整行、原窗口和有效证据不变。复用作者源级完整性检查，不替未访问动态入口作零命中保证。V3、目标链接与限定差异检查通过；机器检查不代替以上判断。

原窗口复核者：oct02_review（独立非作者智能体）；root对全球贡献前排除做非作者定点初校。

原窗口结论：通过

已实际完成两安全项准入校准：纠正把Code拒绝修复按普通版本排除、把OpenAgentCore配置放宽按无新机制跳过的理由；因此两个家族均定点深入。全部2/2候选的精确日期、必要原core与受限结论已核，Code的Ch84两段及邻接、Ch83交接非作者写后通过。

独立复核完整读取正式六部分及三份本日来源记录、14来源停止与五组隔离限制。普通负侧原源分层抽检4项：OpenAI观点、零售采用两core，Anthropic暂缓科学应用，Code0.6.1诊断补齐；另定点核安全/修改信号Argon 1项的current core与原datePublished/dateModified，不能由元数据变化推出重要修订。arXiv独立只核旧批次头；其他明确窗外目录只核记录与停止边界，没有声称全部题摘或全站原文复核。

完成态V3、四份新增Markdown的本地引用/围栏/空白及限定diff检查通过，脚本不代替上述语义判断。本轮Books实际增量仅Ch84两段，未改旧章节结论。既有March/Books/进度的staged与其他工作树修改均保留；本轮没有stage、commit或push。周五不生成Weekly，最新历史checkpoint已完成，不恢复旧cursor。
