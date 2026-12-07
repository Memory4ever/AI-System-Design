# Daily Research — 2026-12-05

**规范：** V3
**窗口：** 2026-12-04 ～ 2026-12-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-05T13:48:25+08:00

## 1. 结论

本窗审阅 75 个唯一材料家族：arXiv 66 项（61 个新稿、5 个重要修订）、机构 9 项；49 项标准审阅、26 项深入审阅。8 项整合、2 项已有覆盖，其余仅报告。宽 CS 公告的 1,569 条用于定位，不是候选分母。外部缺口独立保留，不作为正面证据，也不支撑无遗漏。星期六无到期 Weekly；Learning State 没有未暂停的历史报告游标。

- **分块生成不是一个时钟。** 固定生成块而改变提交与回灌次数，能影响长段表现；新条件只能替换尚未播放的部分。播放水位与实际 K/V 归还，在 Ch24、Ch25 分账。
- **结束等待不等资源归还。** 未收到后台资源 ID 时，仍需独立核实资源是否真的清理（Ch81）。跨任务笔记改写只可能影响写入后的任务，不能领取此前任务的奖励（Ch77）。
- **回放要保影响决策的依赖。** 相同调用数未必重现相同负载；增量更新和全量重建一致也可能共同认错实体。分别验实际选中配置和实体真值（Ch56、Ch76）。
- **KV 和 rollout 优化取决于信息何时可得。** M4 重定义在哪一层确定正式读集合，而非提前猜原选择器（Ch45）；Forge 用封闭训练环境可观测的任务状态调配资源，不借调度跨过组完整性和策略版本的准入门（Ch33）。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research index](https://openai.com/research/index/)、[RSS](https://openai.com/news/rss.xml) 前 25 项至 11-22 BJT，[Deployment Safety](https://deploymentsafety.openai.com/) 首部至 12-02 Dots、11-23 GPT-6.2。 | 已检查 | RSS 本窗一项是 [Sierra Codex 案例](https://openai.com/business/customer-stories/sierra-internal-ai-codex)，使用过程未给可分离的新执行机制和可比测量；California 扩展在 12-05 BJT；无本窗系统卡。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 最新从 12-04 Pacing 至 12-03 Midterms、12-02 Wellbeing；[News](https://www.anthropic.com/news) 最近条目至 12-02；[Claude Code 发行 API](https://api.github.com/repos/anthropics/claude-code/releases?per_page=10) 核 v2.1.337/336/335。 | 已检查 | Pacing 和 v2.1.336 入选；前者官网 datePublished 为 `2026-12-04T00:00:00Z`；后者 published_at `2026-12-03T20:16:11Z`。v2.1.337 是 12-05 BJT，v2.1.335 是 12-03 BJT。 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/)、[News](https://deepmind.google/blog/) 与 [Publications](https://deepmind.google/research/publications/) 近端；[Google Research 2026 Blog](https://research.google/blog/2026/) 从 Commitment tuning 至 MedGemma 2、GenFocal；[Publications](https://research.google/pubs/) 可见年份筛选；具名 [API changelog](https://aistudio.google.com/docs/changelog) 从 12-04 至 12-02。 | 受阻 | 两个不同 API 发布事件入选。年度论文目录不提供可复查的当日完整边界，不能作 Google 全论文覆盖证明。Commitment tuning 链接 [2604.25907](https://arxiv.org/abs/2604.25907)，最新 v3 10-30；现有 [2026-04-29 原报告](../../04/29/README.md) 已审首次论文，当日博文复述相同 Tsallis 机制，未见当日新技术修订。 |
| SRC-META-AI | [AI Research](https://ai.meta.com/research/)、[新研究站](https://research.meta.ai/) 从 11-09 Muse Ember、11-06 Specialized Models 至 10 月；[旧论文入口](https://ai.meta.com/research/publications/) 另查。 | 受阻 | 可见研究发布无当日命中。未恢复 FAIR 完整有日界的当日论文目录。 |
| SRC-QWEN | [原博客](https://qwenlm.github.io/) 及 [Research](https://qwen.ai/research) 动态页，[QwenCloud 模型更新](https://docs.qwencloud.com/changelog/models) Dec 4 至 October 3，[Qwen4 作者模型卡](https://huggingface.co/Qwen/Qwen4-35B-A3B)，[Qwen Code API 发行](https://api.github.com/repos/QwenLM/qwen-code/releases?per_page=30) 核至 12-03 稳定 v0.29.3。 | 受阻 | Qwen4-35B-A3B 与 Qwen Code v0.29.4 两个家族。12-04 地区新增的既有 qwen3.8-max/qwen3.7-flash 不等新模型技术发布；动态研究页空壳不作完整覆盖。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[Research & News](https://deepseek.com/en/news/) 新闻上沿 09-10、[API 更新](https://api-docs.deepseek.com/updates/)上沿 11-13 至 10-17。 | 受阻 | 近端可见目录无已核实当日候选；具名 [AI Systemic Risk Management Policy Summary](https://fe-static.deepseek.com/chat/transparency/b1175a43248a48eecf814aea5f31a97ee12a229b3f11fc782d68e3d89424752e.pdf#page=1) 官方 PDF 封面只标 December 2026，搜索抓取日不是首公开日。需带确定日期的厂商公告或可供日期约束的同版发布记录；不支持本窗零命中或正面结论。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)、[研究 Blog](https://www.kimi.com/en/blog/) 10-24 至 07-16；[发行 API](https://api.github.com/repos/MoonshotAI/kimi-code/releases?per_page=30) 至 12-02/12-03 下沿、[桌面实际 compare](https://api.github.com/repos/MoonshotAI/kimi-code/compare/kimi-code-desktop%401.6.0...3f47582)。 | 已检查 | 本窗两个 canary 属同一代码家族，不能用前一日稳定版替代，不将 GitHub 提交日期当 artifact 公开日。 |
| SRC-TENCENT-HUNYUAN | 遵照上一日 [明示暂停记载](../_sources/daily-20261204/DISCOVERY.md)，既不进入动态研究目录，也不以 GitHub/第三方代查本源。 | 受阻 | 不作零命中声明；解除暂停后仅恢复该自然日“全部”列表及触发的必要原件。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 从 11-22 GLM-5.4 至 08-26 GLM-5.3-Flash，[模型更新](https://docs.z.ai/release-notes/new-released) 上沿 08-26，[组织近期活跃仓库](https://api.github.com/orgs/zai-org/repos?sort=pushed&per_page=7) 至 10-01、[ZCode releases](https://api.github.com/repos/zai-org/ZCode/releases?per_page=8) 上沿 11-23 v4.0.0。 | 已检查 | 官方可见条目无当日；不将普通仓库 push、社区 issue 计为厂商发布。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文](https://seed.bytedance.com/en/public_papers)，[官方 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2026&page_token=0&count=20&order_desc=true)以 `x-tt-locale: US` 取 2026 论文 page=0/count=20/降序，上沿 11-14 至 10-29；同参数取 article_type=2 技术博客 US/CN 两种 locale（15/13 条，上沿 11-30，页尾 02-14/04-01）；[VeOmni](https://api.github.com/repos/ByteDance-Seed/VeOmni/releases?per_page=8) 上沿 11-26。 | 已检查 | 首批条目已越过窗口下沿，无本窗论文或博客；空 locale 只返回总数/光标，不用于覆盖。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 11-11 Flash Preview、11-09 Evolve 至 11-05 Flash Base；[官方发行 API](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=8) 只见 2025-06-30 ERNIE 4.5。 | 已检查 | 可见日期段无本窗命中。 |
| SRC-XIAOMI-MIMO | [MiMo 主站](https://mimo.xiaomi.com/)可见模型/论文/博客卡；[Tool-call Repetition 原文](https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition)及[MiMo-Code release](https://github.com/XiaomiMiMo/MiMo-Code/releases) 上沿 11-27。 | 已检查 | 未见本窗具名新研究/发行，不以无日期主页卡证明全部论文覆盖。 |
| SRC-MINIMAX | [英文 M4](https://www.minimax.io/blog/m4) 与 [中文列表](https://www.minimax.cn/blog) 检到 M4、Forge V2（12-04）及 11-28/11-24 邻条；[Agent Tech Blog](https://agent.minimax.io/docs/techblog) 11-05/10-29 边界，[发行 API](https://api.github.com/repos/MiniMax-AI/minimax-code/releases?per_page=7) v0.7.2（10-31）至 10-01。 | 已检查 | M4 面向用户发布与 Forge V2 的独立训练栈技术披露分别入选；共享同一模型背景，不把同一性能结果重复相加。 |
| SRC-ARXIV | [官方 CS 公告](https://arxiv.org/list/cs/new) New 989、Cross 92、Replacement 488，实际主题及停点见[模型证据](../_sources/daily-20261205/ARXIV_MODELS.md)与[系统证据](../_sources/daily-20261205/ARXIV_SYSTEMS.md)；[官网公告日程](https://info.arxiv.org/help/availability.html#announcement-schedule)核北京自然日，提交日不替代公开日。 | 已检查 | 限约定主题。WorldPrism 同版首公开时间有具体会议线索但官方原件访问受限，单列 §5；不用于覆盖或入选断言。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Measuring model capabilities for pacing the frontier](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier) | 2026-12-04 | 机构自有 loss proxy 与模型能力不能合成单轴；2+2+2=6 | 标准完成 | 仅报告：版本化或受限证据，不改变相应长期结论 |
| [Claude Code v2.1.336](https://github.com/anthropics/claude-code/releases/tag/v2.1.336) | 2026-12-04 | 组织管理 hooks、许可传输与持久终态分账；2+2+2=6 | 深入完成 | 仅报告：版本化或受限证据，不改变相应长期结论 |
| [Gemini Interactions 支持会话中追加系统指令](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/) | 2026-12-04 | 追加分类型高权消息而不改写旧前缀；2+2+2=6 | 深入完成 | 仅报告：版本化或受限证据，不改变相应长期结论 |
| [Gemini 4 durable implicit caching](https://aistudio.google.com/docs/changelog#12-04-2026) | 2026-12-04 | RAM 逐出不代表 SSD 副本消失；ZDR 路径另验；2+2+2=6 | 深入完成 | 仅报告：版本化或受限证据，不改变相应长期结论 |
| [Qwen Code v0.29.4](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.4) | 2026-12-04 | 前置检查失败可显式 block；租约活性另验；2+2+2=6 | 深入完成 | 仅报告：版本化或受限证据，不改变相应长期结论 |
| [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) | 2026-12-04 | 区分 MoE 激活量与常驻参数以及混合 attention 路径；2+2+2=6 | 标准完成 | 仅报告：版本化或受限证据，不改变相应长期结论 |
| [Kimi Code canary 2.9.1 / Desktop 1.6.1](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.9.1-canary.20261204020453-af18509) | 2026-12-04 | 断管后的 cleanup、lease 与重连顺序；2+2+2=6 | 深入完成 | 仅报告：版本化或受限证据，不改变相应长期结论 |
| [MiniMax M4](https://www.minimax.io/blog/m4) | 2026-12-04 | 稀疏读集合、分层状态放置与 I/O 可遮盖性分账；3+2+2=7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 存储层与选择语义](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Forge V2.0](https://www.minimax.cn/blog/forge-v2) | 2026-12-04 | 封闭 RL harness 的未来负载估计与尾轨迹容量；3+2+2=7 | 深入完成 | 整合：`TRAIN-GRPO` [Ch33 Rollout 服务](../../../../books/part-04-training-system/33-grpo.md#rollout-变成服务environment资源与-policy-freshness) |
| [Lead into Gold](https://arxiv.org/html/2612.04365v1) | 2026-12-04 | 可程序核验的推导轨迹替换同样本数的一部分指令数据；英语与形式表示的跨模型鲁棒性不同；2+1+2=5 | 标准完成 | 仅报告：可验证合成数据的受限对照，不能把等样本数当等 token/FLOP |
| [What Standard Evaluation Misses in Small-Model RLVR](https://arxiv.org/html/2612.04560v1) | 2026-12-04 | 训练时熵/长度和评测截断互相遮蔽；分开格式与正确性，固定规则看多采样覆盖；2+2+2=6 | 标准完成 | 仅报告：单 1.5B 模型、单算术训练域；不外推算法排名 |
| [HiDi](https://arxiv.org/html/2612.04834v1) | 2026-12-04 | 固定表示、权重与生成块长，改变提交 stride 仍会改变长段质量；3+2+2=7 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [书稿落点](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#imagined-rollout) |
| [The Economics of LLM-Driven Program Search](https://arxiv.org/html/2612.04951v1) | 2026-12-04 | 每次尝试与等估算成本可给不同搜索排序；饱和任务不能区分搜索器；2+2+2=6 | 标准完成 | 仅报告：估算单价、运行环境和题目选择绑定；非通用策略排名 |
| [MinSu-WAM](https://arxiv.org/html/2612.05187v1) | 2026-12-04 | 用任务/代价与动作敏感的潜在相似性决定保留内容，而非要求重构一切像素；2+2+2=6 | 标准完成 | 仅报告：环境分解和代价假设受限，实景是感知诊断、非真实闭环控制 |
| [CARAT](https://arxiv.org/html/2612.05757v1) | 2026-12-04 | GRPO 分波预算同时计组内对照和成功/失败 token 长度；依赖已完成波的基线不把本波结果拿来决定其资格；2+2+2=6 | 标准完成 | 仅报告：二元 reward、长度预测和受限基线，不能把定理等同于实际 clipped 训练或统一性能结论 |
| [RLVR Makes Agents Win More, but Not Necessarily Reason More Reliably](https://arxiv.org/html/2612.06002v1) | 2026-12-04 | 拆开多轮终局成功和逐回合 trace 的行为可靠性；人工复核不把模型 judge 变成因果测量；2+2+2=6 | 标准完成 | 仅报告：同一家族、固定 scaffold，无跨 seed 估计 |
| [FLUNG](https://arxiv.org/html/2612.06003v1) | 2026-12-04 | 从头训练的连续语言 flow 给出块因果、可解码噪声与并行采样的独立代价；3+2+2=7 | 深入完成 | 仅报告：受限配方、无等总算力通用优越性；机制部分与 Ch24 的块内迭代分支相容 |
| [S²Mem](https://arxiv.org/html/2612.06133v1) | 2026-12-04 | 同当前视觉和本体历史仅替换早期视觉线索，区分历史读出与实际行动依赖；2+2+2=6 | 标准完成 | 仅报告：特定任务和双臂平台，不证明跨工作负载的必要性或安全 |
| [Take It with a Grain of Salt](https://arxiv.org/html/2612.06243v1) | 2026-12-04 | 水印采样配置可以改变 API 暴露的概率与重复生成相关性，置信评估须绑定测量路径；2+2+2=6 | 标准完成 | 仅报告：模型、算法、任务和温度特定，不提供水印移除或规避建议 |
| [PLAIDEval](https://arxiv.org/html/2612.06258v1) | 2026-12-04 | 固定评价词汇横比 benchmark 的约束覆盖，并用独立标注区分真实困难与坏验收器；2+2+2=6 | 标准完成 | 仅报告：合成筛选人口，不能把单个 strict 分数当生产指令遵循能力 |
| [Learning to Learn Experiential Knowledge](https://arxiv.org/html/2612.06319v1) | 2026-12-04 | 冻结 solver，给任务后才落笔的 notebook rewrite 分配后续同位置对照信号，不混入写入前的任务；3+2+2=7 | 深入完成 | 整合：`AGENT-MEMORY` [书稿落点](../../../../books/part-07-agent/77-memory.md#memory-write-是高风险决策) |
| [Linear? Representation? Hypothesis?](https://arxiv.org/html/2612.06321v1) | 2026-12-04 | 同一数字案例区分读出正确、跨题迁移和设置读出能否控制后续运算；3+2+2=7 | 深入完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch05 表示的因果边界](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)，现有正文明确分开读出与被下游实际消费 |
| [ScaleTok](https://arxiv.org/html/2612.06314v1) | 2026-12-04 | 对照图像面积的 latent 预算曲线和额外文本位置，拆开重建和后续 DiT 序列成本；2+2+2=6 | 标准完成 | 仅报告：作者的分辨率、容量和训练配置有限，不把平方根关系当普遍缩放律 |
| [LOCAL](https://arxiv.org/html/2612.04462v1) | 2026-12-04 | Softmax 等价的 common logit shift 不等于共享参数下拟合目标等价；2+2+2=6 | 标准完成 | 仅报告：局部 Fisher 等价不是全程等价 |
| [Does Multi-Agent Debate Beat Sampling?](https://arxiv.org/html/2612.04570v1) | 2026-12-04 | 用同调用、同模型的独立采样和 private revision 对照，发现评估实现可逆转对 debate 的比较；3+2+2=7 | 深入完成 | 仅报告：针对论文/复测协议的纠错，不泛化给全部多智能体 |
| [Look or Wait](https://arxiv.org/html/2612.04672v1) | 2026-12-04 | 把传感器恢复的边际效用与只看当前误差拆开，比较是否补观测、等观测或沿旧路径输出；2+2+2=6 | 标准完成 | 仅报告：传感恢复干预是离线、开环，不能保证真实安全 |
| [GRIPWorld](https://arxiv.org/html/2612.04926v1) | 2026-12-04 | 把几何条件放在中间特征的一次前向，而非先完整生成未来深度再生成 RGB；2+2+2=6 | 标准完成 | 仅报告：几何代理、交互监督和模型质量有联合影响，真实范围受任务限制 |
| [MURL](https://arxiv.org/html/2612.04928v1) | 2026-12-04 | 对冻结混合架构，在视觉 token 输入上管理历史，避免依赖每层同一种显式 K/V；2+2+2=6 | 标准完成 | 仅报告：固定输入 token 预算不是物理状态或显存上界 |
| [Predict the Product, Not the Observation](https://arxiv.org/html/2612.04946v1) | 2026-12-04 | 文件编辑返回成功不是产品状态改变，按可执行终态做训练预测标注；2+2+2=6 | 标准完成 | 仅报告：预测 tests/render 终态不能替真实结果验收 |
| [DECoR](https://arxiv.org/html/2612.05203v1) | 2026-12-04 | 固定可执行代码，评估不同自然语言注释监督；比较数据改写与训练后生成行为；2+1+2=5 | 标准完成 | 仅报告：仅 Python 和作者配置，结构过滤不认证注释语义 |
| [Aligning Imagination to Action](https://arxiv.org/pdf/2612.06153v1) | 2026-12-04 | 比较“模仿真实观测”与“模仿已被固定控制器成功消费的自产隐未来”，分开状态真实性与对控制头的有效性；2+2+2=6 | 标准完成 | 仅报告：特定逆动力 action expert 与二元轨迹选样，不推广到安全或最优性 |
| [Dovetail](https://arxiv.org/html/2612.04377v1) | 2026-12-04 | FP4 换入 FP8 Tensor Core operand 是代码值的精确扩宽，不是量化回原 BF16 数值；2+2+2=6 | 标准完成 | 仅报告：Ch45/49 |
| [CANN Bench 2](https://arxiv.org/html/2612.04382v1) | 2026-12-04 | 编译和数值正确性仍是门，绩效评分改由依具体硬件的理论锚点与派生 baseline 控制；不能把平台目录／数学界当实机通过；2+2+2=6 | 深入完成 | 仅报告：Ch66 |
| [SkillTide](https://arxiv.org/html/2612.04441v1) | 2026-12-04 | 把原生产 trace 切成操作可验的 cases，根因分流到归属 skill 后局部修订；不让模型自评替代真实 tool/参数/调用序和适用的发布门；2+2+2=6 | 标准完成 | 仅报告：Ch84 |
| [TagOut](https://arxiv.org/html/2612.04470v1) | 2026-12-04 | 实际 dispatcher 禁止和模型可见能力列表、解释或引导需要同一 restriction 决议；只隐藏 schema 不证明后端不可执行，只提示禁用也可能承诺不可执行操作；2+2+2=6 | 深入完成 | 仅报告：Ch78/72 |
| [The Illusion of Test-Time Reasoning in Multimodal Retrieval](https://arxiv.org/html/2612.04601v1) | 2026-12-04 | 推理 embedder 优于自家 no-reasoning 整体有限且集中于 Video/Moment；去 trace 和 mean-center 划分读取与实际依赖，不能把推理轨迹“参与计算”称为大部分收益的中介；3+1+2=6 | 标准完成 | 仅报告：Ch76/23 |
| [When Does a Cheaper LLM Serving Benchmark Pick the Wrong Deployment?](https://arxiv.org/html/2612.04608v1) | 2026-12-04 | 分清配置数值误差与所选部署导致的下游决策损失；在相同三调用量下，展平串行依赖拆走前一步输出及等待，独立投票作负对照；3+2+2=7 | 深入完成 | 整合：`INFER-SCHEDULING` [书稿落点](../../../../books/part-05-inference-system/56-inference-scheduling.md#从逐配置压测到校准后的配置搜索) |
| [ScaleWeave](https://arxiv.org/html/2612.04762v1) | 2026-12-04 | 二维 scale-up mesh 将布局、驻留的张量与分组嵌套分开，按权重/激活流量在 2D ETP 与 TP 等可行解中搜索；2+2+2=6 | 标准完成 | 仅报告：Ch36/37 |
| [Cancellation Is Not Reclamation](https://arxiv.org/html/2612.04803v1) | 2026-12-04 | 客户端已取消只能证明等待终止；后台已接受但未交付资源 ID 时，清理义务仍在，独立回读或资源 owner 的清除回执才证明可归还容量；3+2+2=7 | 深入完成 | 整合：`AGENT-WORKFLOW` [书稿落点](../../../../books/part-07-agent/81-workflow.md) |
| [DStreamer](https://arxiv.org/html/2612.04814v1) | 2026-12-04 | 先用 diffusion 初始化 one-pass drafter，再以路径接受目标替代独立单点正确率，复用 target KV；在线 RLVR 让 drafter 跟随更新后 verifier，proposal 生命周期不能推进 policy 权重版本或代替真实采样器；2+2+2=6 | 标准完成 | 仅报告：Ch48/33 |
| [LongMemOS](https://arxiv.org/html/2612.04831v1) | 2026-12-04 | 原文入账不靠 LLM 或 learned embedding，确定性写与不可变字节使 provenance 可核；reader 仍会漏召回、用错证据、漏关键点；2+2+2=6 | 标准完成 | 仅报告：Ch77 |
| [The Budget Decides the Drafter](https://arxiv.org/html/2612.04869v1) | 2026-12-04 | 短一位采样由重合质量决定，大树的可覆盖长度才受 draft 对目标序列交叉熵率支配；相同代价预算的链/树可偏好不同 draft 温度；2+2+2=6 | 标准完成 | 仅报告：Ch48 |
| [ShadowTool](https://arxiv.org/html/2612.04925v1) | 2026-12-04 | 将预测的依赖图和实际工具参数分开，只有实例化且可授权结果才可减少下一次模型调用；预热、提前计算、主动交付分别计费，预测不授外部写权限；2+2+2=6 | 标准完成 | 仅报告：Ch81 |
| [Native Draft Architectures for Speculative Decoding in the Coding Era](https://arxiv.org/html/2612.05048v1) | 2026-12-04 | 把共享的普通文本 drafter 与需共享 target hidden state 的方案拆开；跨目标 tokenizer/部署可移植性和低重用 open QA 的接受率相互权衡；2+2+2=6 | 标准完成 | 仅报告：Ch48 |
| [xInfer](https://arxiv.org/html/2612.05145v1) | 2026-12-04 | 离线尾部剩余请求变少后，可合并 TP group 提高 projection 强度，但 attention 的 per-head 资源与通信另受约束；bit-reversal 只让 scale-up 的权重本地切片，scale-down 仍要聚合，KV 迁移、全布局 graph、失衡 overflow queue 不能省；2+2+2=6 | 标准完成 | 仅报告：Ch56 |
| [Reflex](https://arxiv.org/html/2612.05223v1) | 2026-12-04 | 区分已经播放、生成未播、当前生成；新动作若不匹配草稿，只在下一个可中断 stage 边界取消未来工作；2+2+3=7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [书稿落点](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#生成窗口与外部提交粒度可以分离) |
| [CurveK](https://arxiv.org/html/2612.05252v1) | 2026-12-04 | 独立记录 request-level accepted depths 才能估不同 K 与 batch 的 throughput curve，仅平均接受率可把不同最佳深度的工作负载混成一个；2+2+2=6 | 标准完成 | 仅报告：Ch48/56 |
| [Layer-first Prefix KV Cache Loading](https://arxiv.org/html/2612.05370v1) | 2026-12-04 | 不等全部 prefix 到 HBM，在目标页逐层搬完后才允许该层读，并让下一层传输与现层计算重叠；2+2+2=6 | 标准完成 | 仅报告：Ch54 |
| [Toward an Adaptive Optimizer for Generative Inference](https://arxiv.org/html/2612.05420v1) | 2026-12-04 | 逻辑约束（可接受精度、状态、效果）限定物理计划可选范围，不让运行时的后端或状态换置偷换解码语义；成本模型与 replan 分离；2+1+2=5 | 标准完成 | 仅报告：Ch49/56 |
| [Evaluating Enterprise Agents From the Traces They Leave](https://arxiv.org/html/2612.05459v1) | 2026-12-04 | 评测 run 的 score 绑定本次实际读取 span、ground truth 和固定 judge 版本；资源受限时按指标读取局部，未采到需要事件不能由 trace 推出失败或成功；2+2+2=6 | 标准完成 | 仅报告：Ch66/69 |
| [Bit-Aware Scaling Laws for Memory-Bounded Dense Retrieval](https://arxiv.org/html/2612.05551v1) | 2026-12-04 | 总字节固定时维宽、精度和索引策略应同时比较；将有效容量与低位失真底分开，INT8 加宽有时可取，强低比特不能一概由维宽弥补；2+2+2=6 | 标准完成 | 仅报告：Ch76 |
| [LOON](https://arxiv.org/html/2612.05572v1) | 2026-12-04 | looped decoder 参数复用不等算得更快；候选精度、跨 round 的推进和静态 NPU shape 共同决定是否回本；2+1+2=5 | 标准完成 | 仅报告：Ch48 |
| [TensorLean](https://arxiv.org/html/2612.05654v1) | 2026-12-04 | 对 GPU kernel 的正确性验收增加按 lane/tile 的程序语义与原 spec 的等价验证，而不是用几个数值样本替代；要分别明确已形式化的算子/输入、精度或内存作用域和实际部署导出的代码；3+2+2=7 | 深入完成 | 仅报告：防御性编译验收，限已形式化语义、规格和配置，不泛化部署正确性 |
| [Bi-SSD](https://arxiv.org/html/2612.05672v1) | 2026-12-04 | 部署时用按 block／MLP channel 实际物化的 target 子网作 drafter，实测执行而非只按 FLOPs 选 route；完整 target 接管最终提交；2+2+2=6 | 标准完成 | 仅报告：Ch48 |
| [SLIDE](https://arxiv.org/html/2612.05677v1) | 2026-12-04 | 镜像 dedup 用相似群和局部顺序区别“共享块最少字节”与“冷启动取数的局部性”，分离构建级元数据和运行按需加载；2+1+2=5 | 标准完成 | 仅报告：Ch59/84 |
| [Optimizing LLM Inference on Heterogeneous Edge SoCs](https://arxiv.org/html/2612.05714v1) | 2026-12-04 | 每个矩阵乘按实际形状在 CPU/NPU 作选择，并显式约束 NPU 地址空间；kernel fast path 还受 layout 与数据往返，不能只按 FLOPs 平均放置；2+2+2=6 | 标准完成 | 仅报告：Ch49/54 |
| [SiblingAttention](https://arxiv.org/html/2612.05716v1) | 2026-12-04 | 同一 CTA 内让 prefill 占 tensor、decode 以 vector 变体主行，另设软最大让步与寄存器/SMEM 配额；prefill tile 早完可调到 decode 以延展带宽并发；2+2+2=6 | 标准完成 | 仅报告：Ch49 |
| [RSInfer](https://arxiv.org/html/2612.05815v1) | 2026-12-04 | 版本化逻辑单元可热更新，但 GPU resident state 的变更须作为多 rank epoch 对齐和 cold checkpoint 的独立验收；AST 约束不保证共享 CUDA context 隔离，需把恢复和排空放进更新成本；2+2+2=6 | 深入完成 | 仅报告：Ch50/52 |
| [HyperInfraRSI](https://arxiv.org/html/2612.05885v1) | 2026-12-04 | Trace 只定位可收回的空洞，若固定样本/监督数、权重身份和更新合同，用无 profiler 的完整 optimizer update 对照才能采纳；loader 破坏 tied weights 的反例说明先验 model identity 本身是门；2+2+2=6 | 标准完成 | 仅报告：Ch36 |
| [XPool](https://arxiv.org/html/2612.05921v1) | 2026-12-04 | HBM 和 host DRAM 是独占不同 KV slots 的总池，而非每个热块主存一份影子；短化双向交换链，利用 MoE 计算窗口遮盖已有的 copy，再用 pause gate 降低 PD 摄入竞抢 PCIe；2+2+2=6 | 标准完成 | 仅报告：Ch54/55 |
| [HeadStart](https://arxiv.org/html/2612.06227v1) | 2026-12-04 | 从 target 中层估可能 verifier outcome、用第二条执行流提前备后续候选；只在实际 verdict 匹配时取对应分支，miss 回普通 draft；每个重用候选仍走正式 target 验证，近似 context 只给 proposal；2+2+2=6 | 标准完成 | 仅报告：Ch48 |
| [Deploying and Optimizing SmolVLA Base on AMD XDNA 2](https://arxiv.org/html/2612.04387v1) | 2026-12-04 | NPU 只测固定输入重复通过可能漏掉 request 间重用、时序和缓存错误；将 Vision/Connector/Backbone/Expert 批内和批间资源持久化时，用固定 PyTorch 容差、逆序重放、完整动作与 layer probe 分别验；2+2+2=6 | 标准完成 | 仅报告：Ch49/26 |
| [Bridging Tiled DSLs to CPU Matrix Accelerator](https://arxiv.org/html/2612.04467v1) | 2026-12-04 | 复用 tiled frontend 表達，但将后端降低到 MLIR AMX nano-kernels 处理 CPU 自身 pack/tile，不能把 GPU launch 原样平移；2+2+2=6 | 标准完成 | 仅报告：Ch49 |
| [Risk-Aware Decision-Making in LLM Agents](https://arxiv.org/html/2612.05236v1) | 2026-12-04 | 可读工具“曾经验证过”不等 effect 时依然新鲜、适用于当前对象，分开 direct/cautious/self-review/always-verify 等对照能看提醒或二次调用不是证据充分性的替代；2+2+2=6 | 深入完成 | 仅报告：Ch78/81 |
| [Signals, Not Verdicts](https://arxiv.org/html/2612.06137v1) | 2026-12-04 | 可信 intent 和带来源的环境 observation 分开，追加动作建议不能成为对动作本身的授权；分类分数作为可改规则的输入，不作独立授权；2+2+2=6 | 深入完成 | 仅报告：Ch72/78 |
| [NetHack+](https://arxiv.org/html/2612.06161v1) | 2026-12-04 | 长程 Agent 的能力变化可能由 observer/action 和 harness 的 IO 合同造成；原排行榜的固定观察历史不能和更长历史、批动作或 checkpoint exploration 的分数当作只换模型；2+2+2=6 | 标准完成 | 仅报告：Ch66/81 |
| [An Online Fragmentation-Aware GPU Scheduler for Multi-Tenant MIG-based Clouds v2](https://arxiv.org/html/2511.18906v2#S4) | 2026-12-04 | 旧版现存书稿证据只有合成 workload；v2 新增从 Alibaba GPU-sharing trace 映射 MIG profile 的回放；重要修订，不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-GPU-SCHEDULER` [Ch63 MIG 合法布局](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md)，分片形状、dry-run 和生产边界已经写清。原文对 v1 的“只覆盖合成”仍准确，不把 v2 变成真实生产验证。；[v1 原报道](../../../2025/11/26/README.md) |
| [CacheRouter v2](https://arxiv.org/html/2608.22708v2#S5) | 2026-12-04 | v1 的回填已记录固定 core schema 与长尾 Router；重要修订，不重复评分 | 深入完成 | 仅报告 Ch78/75；新增有限成本/反侧校验，不给原系统判断新的生产保证。；[v1 原报道](../../08/25/README.md) |
| [Lngram v2，arXiv v3](https://arxiv.org/html/2609.03426v3#S4) | 2026-12-04 | 由旧摘要的 memory/backbone 宽度解耦，增为固定 logit 的 median-bit 偏置、surrogate 成对取回、受限语义探针、KeyeOmni mid-training/真实 runtime 实例；重要修订，不重复评分 | 深入完成 | 仅报告：此前日报未定位同家族有效审阅，仅按本次 v3 的实质增量处理，不能视作已审重复。 |
| [Lightfoot v3](https://arxiv.org/html/2611.11010v3#S5.SS0.SSS0.Px8) | 2026-12-04 | v2→v3 的派生图删除与 fresh build 等价并没变；修订用近同名/编号资料分离“删除正确”“实体身份正确”；重要修订，不重复评分 | 深入完成 | 整合：`AGENT-RAG` [Ch76 实体身份](../../../../books/part-07-agent/76-rag.md#关系导航要分开实体身份边语义与查询约束)，同家族 v1 [原报道](../../11/11/README.md) |

| [Hyper-Connections 的分岔分析](https://arxiv.org/html/2612.04435v1) | 2026-12-04 | 静态多流改变 token 一致状态附近的稳定性分析；2+1+2=5 | 标准完成 | 仅报告：连续深度模型的局部条件，不能外推实际深网 |
| [ClaimGraph](https://arxiv.org/html/2612.04824v1) | 2026-12-04 | 在短期工具失败与持续缺陷上同任务配对，将信任更新与失败归因分开；2+2+2=6 | 标准完成 | 仅报告：oracle cause 与模型推测不能合并 |
| [AWARE](https://arxiv.org/html/2612.05733v1) | 2026-12-04 | 等推理长度交换动作阶段对应的推理，分清压缩与失去状态相关内容；2+2+2=6 | 标准完成 | 仅报告：受限机器人与阶段，非一般控制安全或推理解释 |
| [Lens-MoRE](https://arxiv.org/html/2612.05807v1) | 2026-12-04 | 将任务冲突交给训练期稀疏教师，在 student 访问状态蒸馏成单个 dense 部署模型；2+2+2=6 | 标准完成 | 仅报告：有限图像生成/编辑对照，完整训练成本与分布移位另验 |
| [Phantom Paradoxes v3](https://arxiv.org/abs/2604.12128v3) | 2026-12-04 | 修订保留 v2 的受限对照，撤回的 v1 谱签名及架构不变量不恢复；重要修订，不重复评分 | 深入完成 | 仅报告：纠错；[v1 原报道](../../04/15/README.md)保留原日期，未进入 Books。 |

## 4. 证据与知识整合

机构覆盖与公开时间的依据见[机构证据](../_sources/daily-20261205/ORG.md)。本文不外推 benchmark 数字到生产环境；未复现实验。

### [Measuring model capabilities for pacing the frontier](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)

12-04，2+2+2=6 标准。查看 Fig. 1–3、Advantages、Drawbacks、Recommendations。两家公司各自在自有代码数据上报告预训练 loss，单位和语料不同，曲线形状可比较方向但纵轴不能合并评级；Anthropic 的 3.5/3.6/3.7 Sonnet 点有近似 loss、不同内部能力指标，不能从这一时间序列单独识别 RL 贡献。文中多个模型标注是内部发布时间，部分为 near-final checkpoint，指标也不是部署负载。由此可支持“训练 proxy 独立记录，发布阶段另测行为”，不批准统一 loss 上限、risk 归因或跨厂商精确对比。Ch7、Ch66 已有 loss/行为/发布门分工，主要新意是有限厂商案例，建议仅报告。

### [Claude Code v2.1.336](https://github.com/anthropics/claude-code/releases/tag/v2.1.336)

12-04，2+2+2=6，受管设置与停止/恢复纠错触发定向深入。Release notes 的正面效力只到本正式 tag：Enterprise Admin Console 管理的组织能下发 hooks，Remote Control 可处理 in-process teammate 的许可提示；恢复修复则明确被停止、撤回或按意图终止的后台 turn 不应在重启重新执行。三者分别涉及管理策略、许可传输与持久终态，不可视为远端连接已授权、任一 hook 都成为不可绕过平台政策，或真实副作用获得 exactly-once；原厂无完整权限矩阵、竞态结果或对比测量。建议 Ch78/81 只作既有设计的版本体证，不另写应用行为保证。

### [Gemini Interactions 支持会话中追加系统指令](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/)

12-04（公告原始 `datePublished=2026-12-03T18:00:00+00:00`；[changelog](https://aistudio.google.com/docs/changelog#12-03-2026) 采用其 12-03 日期标签，不另算一次）。2+2+2=6，协议变化定向深入。根据 [preview 原始规范](https://aistudio.google.com/docs/mid-conversation-instructions)与文章 How it works / tool updates：保留最顶层 system/tool 前缀，下一轮以 `previous_interaction_id` 连接，并在用户输入前追加有独立类型的系统步；冲突的系统更新以较新者为参考，互不冲突可并存。增删限 function tools，不包括 MCP server tools，且为 v1beta 指定 Gemini 4 模型。报告仅采用“模型看到新规则”与“无须重算未改变的旧输入”可分开，不把 cache hit 或 model policy 当后台强制权限/撤销。对照 [Ch75 上下文](../../../../books/part-07-agent/75-context.md)、[Ch78 运行时授权](../../../../books/part-07-agent/78-tool-calling.md)；若写入，应仅在 Ch75 说明两个接口层并互链，不复述 SDK。

### [Gemini 4 durable implicit caching](https://aistudio.google.com/docs/changelog#12-04-2026)

12-04 官方 changelog，2+2+2=6，数据保留合同变化定向深入。[Caching](https://aistudio.google.com/docs/caching#implicit-caching)、[ZDR Cache Storage](https://aistudio.google.com/docs/zdr#customer-data-retention-and-achieving-zero-data-retention) 交叉确认：符合条件的 Gemini 4 implicit prefix 逐出 RAM 后仍可在加密 SSD 持久层保存至多 12 小时、按项目限定；已有批准 ZDR exception 的项目继续只用 RAM，不能把普通 project 设置、在 RAM 逐出、低缓存账单或删除调用日志读成“删除了全部派生状态”。会话日志、显式缓存、File API 是别的状态和边界。没有公开 NVMe 调度、跨区缓存共享保证、逐请求清除语义或性能证据。可有限支撑 Ch45 驻留账与 Ch72 保留政策的区分；如整合以存储政策机制为主，只选一处 owner。

### [Qwen Code v0.29.4](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.4)

12-04（发行 API `2026-12-04T01:10:38Z`）。2+2+2=6，安全/控制合同差额定向深入。正式 Highlights 与 Managed Agent 段：可选 mTLS、命名 SSL bundle 与原位轮换；可为指定前置 Command/HTTP hook 声明 `onFailure: block`，把检查器失败与用户许可合成在明确的 fail-closed 门，而不是把连接错误当放行；不声称全部 hooks、默认配置或任意部署均强制。共享 SQL 的数据库时钟 lease 与 stateless ACP 把控制状态从副本移出，且改为 pull-only；PR [#18975](https://github.com/QwenLM/qwen-code/pull/18975) 为显式策略/测试记录。SDK 0.1.45 package 绑定相同 CLI，release notes 又含 v0.1.44 的重复段，不能按文案再计家族。当天 nightly [#19139](https://github.com/QwenLM/qwen-code/pull/19139) 纠正 Hosted Harness work-poll 卡住却续租的活性差额，仍仅是 nightly，不能说稳定 v0.29.4 包含；具体生产爆炸半径、正确性、兼容性须实际验。优先仅报告，或在 Ch81/84 有所缺时只保“续租=活性承诺，应与实际拉取进度和超时绑定”。

### [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)

12-04 [作者项目公告](https://github.com/QwenLM/Qwen4) 与 [QwenCloud](https://docs.qwencloud.com/changelog/models) 的模型事件。2+2+2=6 标准。作者卡 Architecture 与 [config](https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/config.json) 区分主体 MoE 的 35B 总/约 3B 激活和另外配置的 20B n-gram embedding、2B MTP；40 层由 10 组构成，各组 3 个 Gated DeltaNet + MoE 层后接 1 个 Qwen Sparse Attention + MoE 层。它是已有 Qwen3.8-Flash-Next 体系的开放制品实例，不把 3B 活跃错当模型常驻或新注意力原理。[同日 vLLM 发布联调](https://github.com/vllm-project/vllm-project.github.io/blob/main/_posts/2026-12-04-qwen4-35b-a3b.md)展示指定 GB200、vLLM 与 mLite 下对同 DAPO 生成位置比较 rollout/train logprob 并维持所列推理优化；这是有限版本联调，不能证明所有负载、硬件和优化器训练轨迹一致，也不以峰值 throughput 外推生产。Ch21/22/33 已有结构、容量与训推数值边界，当前先保发行实证，不扩章。

### [Kimi Code canary 2.9.1 / Desktop 1.6.1](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.9.1-canary.20261204020453-af18509)

12-04，2+2+2=6，资源生命周期纠错定向深入，仅 canary。正式 2.9.0 已归前一日；本日 CLI `2026-12-04T02:24:53Z`，Desktop 版本 `03:47:29Z`。发行说明连到 [MCP 重连生命周期修订 #5812](https://github.com/MoonshotAI/kimi-code/pull/5812)；断管和协议结束不能证明本地任务进程树退出，新的连接前应先确认上一代结束再释放环境 lease，短期连接成功也不能直接重置退避。这里只采用 PR 披露的受限行为，不声称各 OS 与任意 MCP transport 都验证，不把旧稳定说明或 canary compare 的普通开发提交全部升级为本次候选。[Ch81 Workflow](../../../../books/part-07-agent/81-workflow.md) 的请求截止／停止仍需核在途工作原则可解释，建议仅报告版本纠错。

### [MiniMax M4](https://www.minimax.io/blog/m4)

12-04 官方面向用户发布；Git committer 时间不是论文首公开日期。[固定提交的技术报告 §2.2、§3.3.2 Eq. 6 / Fig. 11](https://github.com/MiniMax-AI/MiniMax-M4/blob/8ec83a291b93a335f62850d78fb46895af75c4b7/docs/MiniMax_M4_Technical_Report.pdf)显示，MSA2 第 n 层用前两层的残差确定正式 top-k（最前两层用本层），并非为目标层原选择器预测候选、再在目标层补读；目标层的主注意力仍消费自己的输入。MFlashKV 检查 HBM、合并同请求重复块读并等所需页完成后再送计算。进入 Ch45 与 Janus 区分，不承诺无读开销、对原模型等价或通用吞吐。

### [Forge V2.0](https://www.minimax.cn/blog/forge-v2)

12-04（原文与 JSON-LD `2026-12-04T10:00:00Z`），3+2+2=7 深入。Predictive Rollout Scheduling 图2把封闭 RL 的 harness 状态和工具剩余/结果长度预测投喂给全局调度器，按预估未来负载和热切换开销改 P/D 比；轮起旧权重 KV 失效，需 reprefill，不能假定活跃 session 有缓存。图3的 Semi-Async 在训练阶段保留少量推理继续尾轨迹，专门处理让组或 FIFO 阻塞的尾部；退路是同步完成或受约束 Partial Rollout，不将提速等同零 staleness。Checkpoint Service 图4–5 额外支付热切换/同步及师模型驻留，不能仅用空闲 GPU 压低成本。训推对齐部分检图8：普通均匀 anchor 联训未见预期效果，作者的 Rollout Anchor Replay 用真实验证轮的起点分布监督 drafter，避免训练富集易点和实际难点错配；只是特定 Coding RL 的作者对照，其接受长度并非实际 goodput、质量或分布验证。专用引擎、热配比、长尾路由和实际行为策略相互作用，不能把各组件倍数相乘，不将 RL 封闭队列压力移植到公网流量。已写入 Ch33 的服务化推导：只吸收封闭 harness 可见未来负载与尾任务资源的约束；入批及跨窗行为版本另验，不把其它组件当作已证实的因果收益。

### [Lead into Gold](https://arxiv.org/html/2612.04365v1)

可程序核验的推导轨迹替换同样本数的一部分指令数据；英语与形式表示的跨模型鲁棒性不同。精确版、关键证据和反侧见[模型证据](../_sources/daily-20261205/ARXIV_MODELS.md)中该论文。

### [What Standard Evaluation Misses in Small-Model RLVR](https://arxiv.org/html/2612.04560v1)

训练时熵/长度和评测截断互相遮蔽；分开格式与正确性，固定规则看多采样覆盖。精确版、关键证据和反侧见[模型证据](../_sources/daily-20261205/ARXIV_MODELS.md)中该论文。

### [HiDi](https://arxiv.org/html/2612.04834v1)

权重与每块生成长度不变、仅变 stride 可分辨反馈次数与表示维度的作用。精确版、关键证据和反侧见[模型证据](../_sources/daily-20261205/ARXIV_MODELS.md)中该论文。

### [The Economics of LLM-Driven Program Search](https://arxiv.org/html/2612.04951v1)

每次尝试与等估算成本可给不同搜索排序；饱和任务不能区分搜索器。精确版、关键证据和反侧见[模型证据](../_sources/daily-20261205/ARXIV_MODELS.md)中该论文。

### [MinSu-WAM](https://arxiv.org/html/2612.05187v1)

用任务/代价与动作敏感的潜在相似性决定保留内容，而非要求重构一切像素。精确版、关键证据和反侧见[模型证据](../_sources/daily-20261205/ARXIV_MODELS.md)中该论文。

### [CARAT](https://arxiv.org/html/2612.05757v1)

GRPO 分波预算同时计组内对照和成功/失败 token 长度；依赖已完成波的基线不把本波结果拿来决定其资格。精确版、关键证据和反侧见[模型证据](../_sources/daily-20261205/ARXIV_MODELS.md)中该论文。

### [RLVR Makes Agents Win More, but Not Necessarily Reason More Reliably](https://arxiv.org/html/2612.06002v1)

拆开多轮终局成功和逐回合 trace 的行为可靠性；人工复核不把模型 judge 变成因果测量。精确版、关键证据和反侧见[模型证据](../_sources/daily-20261205/ARXIV_MODELS.md)中该论文。

### [FLUNG](https://arxiv.org/html/2612.06003v1)

从头训练的连续语言 flow 给出块因果、可解码噪声与并行采样的独立代价。精确版、关键证据和反侧见[模型证据](../_sources/daily-20261205/ARXIV_MODELS.md)中该论文。

### [S²Mem](https://arxiv.org/html/2612.06133v1)

同当前视觉和本体历史仅替换早期视觉线索，区分历史读出与实际行动依赖。精确版、关键证据和反侧见[模型证据](../_sources/daily-20261205/ARXIV_MODELS.md)中该论文。

### [Take It with a Grain of Salt](https://arxiv.org/html/2612.06243v1)

水印采样配置可以改变 API 暴露的概率与重复生成相关性，置信评估须绑定测量路径。精确版、关键证据和反侧见[模型证据](../_sources/daily-20261205/ARXIV_MODELS.md)中该论文。

### [PLAIDEval](https://arxiv.org/html/2612.06258v1)

固定评价词汇横比 benchmark 的约束覆盖，并用独立标注区分真实困难与坏验收器。精确版、关键证据和反侧见[模型证据](../_sources/daily-20261205/ARXIV_MODELS.md)中该论文。

### [Learning to Learn Experiential Knowledge](https://arxiv.org/html/2612.06319v1)

冻结 solver，给任务后才落笔的 notebook rewrite 分配后续同位置对照信号，不混入写入前的任务。精确版、关键证据和反侧见[模型证据](../_sources/daily-20261205/ARXIV_MODELS.md)中该论文。

### [Linear? Representation? Hypothesis?](https://arxiv.org/html/2612.06321v1)

同一数字案例区分读出正确、跨题迁移和设置读出能否控制后续运算。精确版、关键证据和反侧见[模型证据](../_sources/daily-20261205/ARXIV_MODELS.md)中该论文。

### [ScaleTok](https://arxiv.org/html/2612.06314v1)

对照图像面积的 latent 预算曲线和额外文本位置，拆开重建和后续 DiT 序列成本。精确版、关键证据和反侧见[模型证据](../_sources/daily-20261205/ARXIV_MODELS.md)中该论文。

### [LOCAL](https://arxiv.org/html/2612.04462v1)

Softmax 等价的 common logit shift 不等于共享参数下拟合目标等价。精确版、关键证据和反侧见[模型证据](../_sources/daily-20261205/ARXIV_MODELS.md)中该论文。

### [Does Multi-Agent Debate Beat Sampling?](https://arxiv.org/html/2612.04570v1)

用同调用、同模型的独立采样和 private revision 对照，发现评估实现可逆转对 debate 的比较。精确版、关键证据和反侧见[模型证据](../_sources/daily-20261205/ARXIV_MODELS.md)中该论文。

### [Look or Wait](https://arxiv.org/html/2612.04672v1)

把传感器恢复的边际效用与只看当前误差拆开，比较是否补观测、等观测或沿旧路径输出。精确版、关键证据和反侧见[模型证据](../_sources/daily-20261205/ARXIV_MODELS.md)中该论文。

### [GRIPWorld](https://arxiv.org/html/2612.04926v1)

把几何条件放在中间特征的一次前向，而非先完整生成未来深度再生成 RGB。精确版、关键证据和反侧见[模型证据](../_sources/daily-20261205/ARXIV_MODELS.md)中该论文。

### [MURL](https://arxiv.org/html/2612.04928v1)

对冻结混合架构，在视觉 token 输入上管理历史，避免依赖每层同一种显式 K/V。精确版、关键证据和反侧见[模型证据](../_sources/daily-20261205/ARXIV_MODELS.md)中该论文。

### [Predict the Product, Not the Observation](https://arxiv.org/html/2612.04946v1)

文件编辑返回成功不是产品状态改变，按可执行终态做训练预测标注。精确版、关键证据和反侧见[模型证据](../_sources/daily-20261205/ARXIV_MODELS.md)中该论文。

### [DECoR](https://arxiv.org/html/2612.05203v1)

固定可执行代码，评估不同自然语言注释监督；比较数据改写与训练后生成行为。精确版、关键证据和反侧见[模型证据](../_sources/daily-20261205/ARXIV_MODELS.md)中该论文。

### [Aligning Imagination to Action](https://arxiv.org/pdf/2612.06153v1)

比较“模仿真实观测”与“模仿已被固定控制器成功消费的自产隐未来”，分开状态真实性与对控制头的有效性。精确版、关键证据和反侧见[模型证据](../_sources/daily-20261205/ARXIV_MODELS.md)中该论文。

### [Dovetail](https://arxiv.org/html/2612.04377v1)

仅报告 Ch45/49。FP4 换入 FP8 Tensor Core operand 是代码值的精确扩宽，不是量化回原 BF16 数值。将尺度放在两个乘积可吸收处，不先重建高精 KV tile；校准按输出目标调静态 K 中心与 Q/K 互逆缩放，持久页可兼容 decode 和 append。H100 的 Qwen3-8B/32B 与 Llama-3.3-70B 需按单核、固定输入输出、并发与服务吞吐分别比；RULER/ AIME 存在质量反侧，不泛化 FP4 普遍无损。

精确稿及审阅位置：§§3.1–4.3、5.1–5.5。

### [CANN Bench 2](https://arxiv.org/html/2612.04382v1)

仅报告 Ch66。编译和数值正确性仍是门，绩效评分改由依具体硬件的理论锚点与派生 baseline 控制；不能把平台目录／数学界当实机通过。Ascend 910C／950PR／950DT 的第二季分析锚点最终病例尚需重新上机，§4 的既有榜和采用数据是第一季，不能当新评分验证。保 benchmark 规则事实，不引入操纵或规避评分方法。

精确稿及审阅位置：深入核约束变更 §§2、3.1–3.6、5–6。

### [SkillTide](https://arxiv.org/html/2612.04441v1)

仅报告 Ch84。把原生产 trace 切成操作可验的 cases，根因分流到归属 skill 后局部修订；不让模型自评替代真实 tool/参数/调用序和适用的发布门。冻结基座、同初始库和同监督病例比较 Direct LLM/SkillOpt；384 个去重会话的病例与优化/反馈分开，但同平台 expert 标的和部分对照共用作者 case 构建；生产月度变化没有实时随机归因，不作通用 skill 自进化结果。

精确稿及审阅位置：§§III-A–C、IV-A–E、VII。

### [TagOut](https://arxiv.org/html/2612.04470v1)

仅报告 Ch78/72。实际 dispatcher 禁止和模型可见能力列表、解释或引导需要同一 restriction 决议；只隐藏 schema 不证明后端不可执行，只提示禁用也可能承诺不可执行操作。两种 Gemma 4、少量三类人工请求，单轮为现场证据，多轮 prefix 费用是模型；一模型 harmful 非劣未达，不能称通用防护。不引攻击脚本或评测载荷。

精确稿及审阅位置：深入核工具权限边界 §§3–7、Limitations。

### [The Illusion of Test-Time Reasoning in Multimodal Retrieval](https://arxiv.org/html/2612.04601v1)

仅报告 Ch76/23。推理 embedder 优于自家 no-reasoning 整体有限且集中于 Video/Moment；去 trace 和 mean-center 划分读取与实际依赖，不能把推理轨迹“参与计算”称为大部分收益的中介。发布 checkpoint 的推理侧研究和少量 LoRA 不能确认训练中的监督或数据哪个造成差额。

精确稿及审阅位置：§5、Limitations。

### [When Does a Cheaper LLM Serving Benchmark Pick the Wrong Deployment?](https://arxiv.org/html/2612.04608v1)

分清配置数值误差与所选部署导致的下游决策损失；在相同三调用量下，展平串行依赖拆走前一步输出及等待，独立投票作负对照。固定 Qwen＋vLLM 与同硬件同任务的 SGLang 迁移有局部选择退化，Mistral＋vLLM 未重现正损失；预注册“分歧组平均损失超过 5pp”的 H1 未过，峰值不可替代。依赖保真 replay 相对 live calibration 未观察到额外损失，非两者任何一次能选出全局最优；2 次独立执行，按题 bootstrap 不覆盖排队运行时随机性。

精确稿及审阅位置：§§III–VII、VIII-A/C/F、X。

### [ScaleWeave](https://arxiv.org/html/2612.04762v1)

仅报告 Ch36/37。二维 scale-up mesh 将布局、驻留的张量与分组嵌套分开，按权重/激活流量在 2D ETP 与 TP 等可行解中搜索。64 Ascend 910、Megatron 适配，Qwen3/Llama/GPT 式 7–32B；weak scaling 固定每卡参数、strong scaling 固定总体工作不是相同实验；不同通信方向能否和算重叠决定临界路径，不将单域结果外推跨超节点或完整收敛。

精确稿及审阅位置：§§III、IV-A–D、V-A–D、VI。

### [Cancellation Is Not Reclamation](https://arxiv.org/html/2612.04803v1)

客户端已取消只能证明等待终止；后台已接受但未交付资源 ID 时，清理义务仍在，独立回读或资源 owner 的清除回执才证明可归还容量。18 个条件试验中，由正常销毁/已有 ID 构成 12 对照；未交 ID 的六次取消均观察到后端保留。有限寿命后端 expiry；无预设寿命由管理员清理，两者不能算 SDK 成功。Darwin Docker Desktop 上单实现受控注入、保留右删失；Admission 前登记 intent 或清理账是工程建议，不是作者实现已证明。

精确稿及审阅位置：Execution Contracts、Cancellation Probe、Results、Incomplete Outcomes、Limitations。

### [DStreamer](https://arxiv.org/html/2612.04814v1)

仅报告 Ch48/33。先用 diffusion 初始化 one-pass drafter，再以路径接受目标替代独立单点正确率，复用 target KV；在线 RLVR 让 drafter 跟随更新后 verifier，proposal 生命周期不能推进 policy 权重版本或代替真实采样器。组件/服务/同步 RLVR 是三份对照，不能用吞吐改善认证所有部署、采样策略与 off-policy 校正。

精确稿及审阅位置：§§3.1–3.4、4.1–4.4。

### [LongMemOS](https://arxiv.org/html/2612.04831v1)

仅报告 Ch77。原文入账不靠 LLM 或 learned embedding，确定性写与不可变字节使 provenance 可核；reader 仍会漏召回、用错证据、漏关键点。作者 failure archive 中 LoCoMo 档案几乎都含 gold turns 并不代表模型正确消费，多跳 failure 的阶段因果仍待反事实。保留写权、读业务推断与最终真值分工，不以“零 LLM 写”认证隐私或通用记忆质量。

精确稿及审阅位置：机制、失败审计、限制。

### [The Budget Decides the Drafter](https://arxiv.org/html/2612.04869v1)

仅报告 Ch48。短一位采样由重合质量决定，大树的可覆盖长度才受 draft 对目标序列交叉熵率支配；相同代价预算的链/树可偏好不同 draft 温度。渐近依赖文本论证和有限语言模型对照分开；高载仍可能由短 draft／sampled 取胜，交叉熵不是端到端墙钟选择器。

精确稿及审阅位置：§§2–5.7、7。

### [ShadowTool](https://arxiv.org/html/2612.04925v1)

仅报告 Ch81。将预测的依赖图和实际工具参数分开，只有实例化且可授权结果才可减少下一次模型调用；预热、提前计算、主动交付分别计费，预测不授外部写权限。Qwen3.6-35B-A3B-FP8、4×RTX5090、128 个受控数据并行/视频任务、限制并发，比较预热与结果匹配再提取；压力负载排队贡献比孤立样本更大，轻/中载 P95 有反侧。成功率不能批准对未知副作用的提前执行。

精确稿及审阅位置：§§3.1–3.4、4.1–4.7。

### [Native Draft Architectures for Speculative Decoding in the Coding Era](https://arxiv.org/html/2612.05048v1)

仅报告 Ch48。把共享的普通文本 drafter 与需共享 target hidden state 的方案拆开；跨目标 tokenizer/部署可移植性和低重用 open QA 的接受率相互权衡。固定小模型、训练窗口和 batch1 greedy，多目标模型对照支持 coding 复用优势而不支持长上下文、batch serving 或概率采样。

精确稿及审阅位置：架构、模型与基线对照、Limitations。

### [xInfer](https://arxiv.org/html/2612.05145v1)

仅报告 Ch56。离线尾部剩余请求变少后，可合并 TP group 提高 projection 强度，但 attention 的 per-head 资源与通信另受约束；bit-reversal 只让 scale-up 的权重本地切片，scale-down 仍要聚合，KV 迁移、全布局 graph、失衡 overflow queue 不能省。Qwen3-8/14/32B、H100 SXM5 8/32 卡，固定 prompts 到最后完成；R-Zero 非零温度以 vLLM token 工作量归一，非实测墙钟严格同输出。固定基线采用最小可装 TP，不能认证所有已调固定布局皆劣或在线 SLO。

精确稿及审阅位置：动机、Flexible Parallelism Switching／队列、Evaluation。

### [Reflex](https://arxiv.org/html/2612.05223v1)

区分已经播放、生成未播、当前生成；新动作若不匹配草稿，只在下一个可中断 stage 边界取消未来工作。滚动窗原应淘汰 KV 中仍有未播分支消费者的份额复用保留，不每次快照整个 KV，也不能按逻辑 evict 立即释放物理存储。LingBot-World 2.0 14B、32 H800、368p/480p、5 步去噪、合成多会话回放，TTFC、stall 与 time-to-action 分开；画质使用代理，未来预测/实机控制安全不从吞吐推出。

精确稿及审阅位置：§§3、4.2–4.5、5.1–5.3。

### [CurveK](https://arxiv.org/html/2612.05252v1)

仅报告 Ch48/56。独立记录 request-level accepted depths 才能估不同 K 与 batch 的 throughput curve，仅平均接受率可把不同最佳深度的工作负载混成一个。更新深度估计不用额外模型调用，但校准 cost、冷启动和分布变化仍付费；角色固定，选长并不修改 target 的验收政策。核实际对照与理论假设，不把曲线估计当服务尾延迟保证。

精确稿及审阅位置：§§3–6、Conclusion。

### [Layer-first Prefix KV Cache Loading](https://arxiv.org/html/2612.05370v1)

仅报告 Ch54。不等全部 prefix 到 HBM，在目标页逐层搬完后才允许该层读，并让下一层传输与现层计算重叠。CloudMatrix384 TP8、Qwen3-32B、native INT8 KV、6,912 token 的冷前缀填充与暖复用分开；同平台 bulk/逐层 SDMA 用于隔离传输/流水，映射、对齐失配仍走旧路径；启动 TTFT 结果不替长期多租户、真正跨机器供给及不同复制路径。

精确稿及审阅位置：系统路径、实施、实验、末结。

### [Toward an Adaptive Optimizer for Generative Inference](https://arxiv.org/html/2612.05420v1)

仅报告 Ch49/56。逻辑约束（可接受精度、状态、效果）限定物理计划可选范围，不让运行时的后端或状态换置偷换解码语义；成本模型与 replan 分离。是案例和研究议程，缺跨框架受控基准；不足以把解释性类比写成已证接口或新 owner。

精确稿及审阅位置：§§2–4、6。

### [Evaluating Enterprise Agents From the Traces They Leave](https://arxiv.org/html/2612.05459v1)

仅报告 Ch66/69。评测 run 的 score 绑定本次实际读取 span、ground truth 和固定 judge 版本；资源受限时按指标读取局部，未采到需要事件不能由 trace 推出失败或成功。开放 benchmark 的人判相关和有限长 trace 能力不是企业真实好坏或完全可观察；对 unscored lists 的处理改变对照口径。

精确稿及审阅位置：§§4.1–4.3、5.1–5.4、6。

### [Bit-Aware Scaling Laws for Memory-Bounded Dense Retrieval](https://arxiv.org/html/2612.05551v1)

仅报告 Ch76。总字节固定时维宽、精度和索引策略应同时比较；将有效容量与低位失真底分开，INT8 加宽有时可取，强低比特不能一概由维宽弥补。跨 corpus/embedding 模型拟合和留出验证是经验适用域，内存仅是该研究所用预算口径，不担保端到端查询质量、索引元数据和响应时延。

精确稿及审阅位置：模型、对照、Conclusion。

### [LOON](https://arxiv.org/html/2612.05572v1)

仅报告 Ch48。looped decoder 参数复用不等算得更快；候选精度、跨 round 的推进和静态 NPU shape 共同决定是否回本。需把早层提出与深层提交的界面、错草稿后的撤销及空 lane 资源计入；受限端侧和所测权重，不能推广 GPU 动态服务或不同生成策略。

精确稿及审阅位置：基线、方案、端侧实测。

### [TensorLean](https://arxiv.org/html/2612.05654v1)

建议仅报告或 Ch49 已有覆盖核对。对 GPU kernel 的正确性验收增加按 lane/tile 的程序语义与原 spec 的等价验证，而不是用几个数值样本替代；要分别明确已形式化的算子/输入、精度或内存作用域和实际部署导出的代码。原选中 kernel 和有限后端不涵盖任意 dtype、调度、未定义行为或系统级可靠性；只采用防御性正确性边界，不提供故障触发或利用步骤。

精确稿及审阅位置：Overview、Kernel Specification、kernel 评估与覆盖限制。

### [Bi-SSD](https://arxiv.org/html/2612.05672v1)

仅报告 Ch48。部署时用按 block／MLP channel 实际物化的 target 子网作 drafter，实测执行而非只按 FLOPs 选 route；完整 target 接管最终提交。单 A6000 的 profile 不等 TP 通信主导情况下搜索仍最优，亦未试视觉语言或普遍深度。

精确稿及审阅位置：子网选择、方案、实验、限制。

### [SLIDE](https://arxiv.org/html/2612.05677v1)

仅报告 Ch59/84。镜像 dedup 用相似群和局部顺序区别“共享块最少字节”与“冷启动取数的局部性”，分离构建级元数据和运行按需加载。容器化 agent/SWE-bench/ML 各库在 XFS reflink、单 A100 宿主和 1Gbps 仓储对照；远端 RTT、热点与变更转移成本，不能推任意镜像 registry 热启。

精确稿及审阅位置：§§4.1、5.1–5.6、7.1–7.6。

### [Optimizing LLM Inference on Heterogeneous Edge SoCs](https://arxiv.org/html/2612.05714v1)

仅报告 Ch49/54。每个矩阵乘按实际形状在 CPU/NPU 作选择，并显式约束 NPU 地址空间；kernel fast path 还受 layout 与数据往返，不能只按 FLOPs 平均放置。RK3588 系列 llama.cpp 后端及作者复现的启发 benchmark 不是其他 NPU 的实证。

精确稿及审阅位置：方案、RK 实现、测试、限制。

### [SiblingAttention](https://arxiv.org/html/2612.05716v1)

仅报告 Ch49。同一 CTA 内让 prefill 占 tensor、decode 以 vector 变体主行，另设软最大让步与寄存器/SMEM 配额；prefill tile 早完可调到 decode 以延展带宽并发。H20 96GB／H100 PCIe 的算存比不同，核与 end-to-end 分开；共享 vector/存储的冲突没消失，不能认为 co-located 不再受干扰。

精确稿及审阅位置：§§4–6、7、8.1–8.6。

### [RSInfer](https://arxiv.org/html/2612.05815v1)

仅报告 Ch50/52。版本化逻辑单元可热更新，但 GPU resident state 的变更须作为多 rank epoch 对齐和 cold checkpoint 的独立验收；AST 约束不保证共享 CUDA context 隔离，需把恢复和排空放进更新成本。1/4 GPU 三组合作式实验；部分更新会停在途、重启或不能抵御任意代码，不提供自动生产更新或攻击能力。

精确稿及审阅位置：深入核更新/失败边界 §§3、4.1–4.3、6.1–6.5、7。

### [HyperInfraRSI](https://arxiv.org/html/2612.05885v1)

仅报告 Ch36。Trace 只定位可收回的空洞，若固定样本/监督数、权重身份和更新合同，用无 profiler 的完整 optimizer update 对照才能采纳；loader 破坏 tied weights 的反例说明先验 model identity 本身是门。Ascend 单平台七种同工作比较、256 die 更换配置与 8 die 局部链分开；跨带团队经验的 bring-up 缺对照，不证 Agent 自动改进通用效果。

精确稿及审阅位置：§§2.1–2.3、3、5.1–5.9、6。

### [XPool](https://arxiv.org/html/2612.05921v1)

仅报告 Ch54/55。HBM 和 host DRAM 是独占不同 KV slots 的总池，而非每个热块主存一份影子；短化双向交换链，利用 MoE 计算窗口遮盖已有的 copy，再用 pause gate 降低 PD 摄入竞抢 PCIe。HY4 / DS-V3.2、DP8+EP8、MLA FP8 KV、80–120K code 与 50K+ 文档，比较 host-backed / GPU-only / disable gate。在途交换槽和 reserve 另留，near-zero exposed 非零物理搬运、任意负载无等待或 GPU 新件可用性。

精确稿及审阅位置：§§3.2–3.4、5–6、7.1–7.6、8.2。

### [HeadStart](https://arxiv.org/html/2612.06227v1)

仅报告 Ch48。从 target 中层估可能 verifier outcome、用第二条执行流提前备后续候选；只在实际 verdict 匹配时取对应分支，miss 回普通 draft；每个重用候选仍走正式 target 验证，近似 context 只给 proposal。Qwen3-4/8/14B＋DFlash/DSpark 不同 block 探测，分别测自身顺序版本和 JetSpec++ serving engine；greedy 逐输出验证不能证明 stochastic 合同，tap 太早、分支成本过大或资源互抢可吃掉收益。

精确稿及审阅位置：§§3.1–3.5、4.1–4.5、附 E/F。

### [Deploying and Optimizing SmolVLA Base on AMD XDNA 2](https://arxiv.org/html/2612.04387v1)

仅报告 Ch49/26。NPU 只测固定输入重复通过可能漏掉 request 间重用、时序和缓存错误；将 Vision/Connector/Backbone/Expert 批内和批间资源持久化时，用固定 PyTorch 容差、逆序重放、完整动作与 layer probe 分别验。133 个离线样本中动作达标与 12 层内部视觉误差可同时存在，前者不授实机控制安全、预测任务等价或任意输入。

精确稿及审阅位置：优化步骤、完整动作对照和内部误差。

### [Bridging Tiled DSLs to CPU Matrix Accelerator](https://arxiv.org/html/2612.04467v1)

仅报告 Ch49。复用 tiled frontend 表達，但将后端降低到 MLIR AMX nano-kernels 处理 CPU 自身 pack/tile，不能把 GPU launch 原样平移。Xeon 8592+ 单 socket 64 核固定频、BF16、同一测量路径的 KernelBench L2，忽略 elementwise 的 TFLOPS 不是端到端；未支持 Arm 等价 passes，无跨架构移植实证或全模型收益。

精确稿及审阅位置：lowering、评测实现与结论。

### [Risk-Aware Decision-Making in LLM Agents](https://arxiv.org/html/2612.05236v1)

仅报告 Ch78/81。可读工具“曾经验证过”不等 effect 时依然新鲜、适用于当前对象，分开 direct/cautious/self-review/always-verify 等对照能看提醒或二次调用不是证据充分性的替代。固定 checklist 对较小模型也可能增加不安全操作，不能把结构化检查本身当可靠状态机；两组受控数据和五种开放模型不认证实际外部效果安全。

精确稿及审阅位置：深入核权限与新鲜证据的比较。

### [Signals, Not Verdicts](https://arxiv.org/html/2612.06137v1)

仅报告 Ch72/78。可信 intent 和带来源的环境 observation 分开，追加动作建议不能成为对动作本身的授权；分类分数作为可改规则的输入，不作独立授权。当前评测只支持受控 guard 信号与阻止判定分离，需独立 execution/authority 闸，不能外推完整安全覆盖。不提供可用于越权或诱导的细节。

精确稿及审阅位置：深入核设计及运行时权限范围。

### [NetHack+](https://arxiv.org/html/2612.06161v1)

仅报告 Ch66/81。长程 Agent 的能力变化可能由 observer/action 和 harness 的 IO 合同造成；原排行榜的固定观察历史不能和更长历史、批动作或 checkpoint exploration 的分数当作只换模型。此游戏的环境可开对照，不证明通用工具、探索或恢复可靠；新 BAL_min 也不是原分数单位。

精确稿及审阅位置：环境、checkpoint、harness／度量与对照。

### [An Online Fragmentation-Aware GPU Scheduler for Multi-Tenant MIG-based Clouds v2](https://arxiv.org/html/2511.18906v2#S4)

§IV、Fig. 5/Table II。旧版现存书稿证据只有合成 workload；v2 新增从 Alibaba GPU-sharing trace 映射 MIG profile 的回放。原 creation/termination 时刻保留、GPU-milli 向上取能容的 A100 profile，同 compute 的多种内存规格因原 trace 无此字段而随机选。7,064 arrivals 的接纳和占用证据比无现实到达回放多一层，但仍是映射/模拟，不是部署了 MIG 原生数据、实际抢占节奏或严格 SLO。

### [CacheRouter v2](https://arxiv.org/html/2608.22708v2#S5)

§§5.1–5.4、Tables 1–5。v1 的回填已记录固定 core schema 与长尾 Router。v2 新增/改写 30 问 disclosure 比较、token hit/miss 输入成本口径为 1:50，并分开 40 个 functional 的 hit，不沿用 v1 口径即时拼数。DeepSeek-V4-Flash 双调用，包含 Router input 不含 output 价及 tool 基建。baseline 产生时尚未共享后来 tool fixes，作者明说严格等代码尚待重跑。许可仍由 Tool owner 检查，形式上 prefix 稳定不证明服务端缓存必然高命中。

### [Lngram v2，arXiv v3](https://arxiv.org/html/2609.03426v3#S4)

§§2.2–2.5、3.1–3.3、4.1–4.4。由旧摘要的 memory/backbone 宽度解耦，增为固定 logit 的 median-bit 偏置、surrogate 成对取回、受限语义探针、KeyeOmni mid-training/真实 runtime 实例。bit 平衡或 code 熵不认证 task-level memory 分工；控制 Keye30B continued training 与跨模型的功能移植分开，代码词义干预仍可能依赖分布和上游 context。

### [Lightfoot v3](https://arxiv.org/html/2611.11010v3#S5.SS0.SSS0.Px8)

§§3.2–3.3、5–7。v2→v3 的派生图删除与 fresh build 等价并没变；修订用近同名/编号资料分离“删除正确”“实体身份正确”。共同幸存集合的图可逐项一致，却同样把不同编号合成同一实体。Form pair 的 number guard 只拦两端都有提取后可见但不同的数字序列的直接边，不能排除经无编号别名间接成链。HippoRAG 2 在公共数据上的 deletion audit 同样 exact，cap 缺边只在构造 160 段 corpus；检索差不证明答案优势。

### [Hyper-Connections 的分岔分析](https://arxiv.org/html/2612.04435v1)

静态多流改变 token 一致状态附近的稳定性分析；2+1+2=5。具体对照、证据位置与适用范围见[模型证据](../_sources/daily-20261205/ARXIV_MODELS.md#排除与恢复位置)。

### [ClaimGraph](https://arxiv.org/html/2612.04824v1)

在短期工具失败与持续缺陷上同任务配对，将信任更新与失败归因分开；2+2+2=6。具体对照、证据位置与适用范围见[模型证据](../_sources/daily-20261205/ARXIV_MODELS.md#排除与恢复位置)。

### [AWARE](https://arxiv.org/html/2612.05733v1)

等推理长度交换动作阶段对应的推理，分清压缩与失去状态相关内容；2+2+2=6。具体对照、证据位置与适用范围见[模型证据](../_sources/daily-20261205/ARXIV_MODELS.md#排除与恢复位置)。

### [Lens-MoRE](https://arxiv.org/html/2612.05807v1)

将任务冲突交给训练期稀疏教师，在 student 访问状态蒸馏成单个 dense 部署模型；2+2+2=6。具体对照、证据位置与适用范围见[模型证据](../_sources/daily-20261205/ARXIV_MODELS.md#排除与恢复位置)。

### [Phantom Paradoxes v3](https://arxiv.org/abs/2604.12128v3)

修订保留 v2 的受限对照，撤回的 v1 谱签名及架构不变量不恢复；重要修订，不重复评分。具体对照、证据位置与适用范围见[模型证据](../_sources/daily-20261205/ARXIV_MODELS.md#排除与恢复位置)。

## 5. 缺口与下一步

以下本窗终态保留项不用于正面证据、Books 或无遗漏断言；取得所列材料后只定点重开受影响项。

- **WorldPrism（[arXiv v1](https://arxiv.org/html/2612.04777v1)；[具名会议家族](https://openreview.net/forum?id=M04rf81e1H)）：** 当日公告足证 arXiv 发行，不足证完整稿首次公开。会议线索早于本窗，官方论坛/附件未能取得同版具日正文。只保留版本核查依据，不列当窗候选、不用于 Books；拿到会议正文附公开日或原作者具日公开记录时核旧稿与本次是否实质不同。
- **隔离的外部缺口：** 混元保持上期暂停，解除后仅恢复本窗官方列表；Meta/FAIR、Google Research 年度目录、Qwen 动态研究目录仍缺可定日的官方完整列表。DeepSeek 具名政策 PDF 封面只有月份，需同版具日公告或能限定公开日期的官方发布记录。范围分开，已有候选仍独立处理；限制不用于正面证据或“无遗漏”。

## 6. 复核

复核者：独立智能体 dec05_check；dec05_org、dec05_systems 对非本人撰写的部分证据与实际书稿交叉复核。
结论：通过

实际复核覆盖 75 个入选家族的公开身份、准入增量、相应审阅边界和 Books 处置。核对官方 New/Cross/Replacements、机构触达边界、早期校准及后续小批次：提交于 10 月的 2612.04365 可由本窗 New 确认；04435 以 stat.ML New 确认而不重复计 CS Cross；xInfer 修正为 2612.05145，区分同节点 KV 重分片和跨节点受让者重做 Prefill。WorldPrism 从当窗候选移到外部保留项；核实 5 个重要修订不重复评分或搬动旧首发日期。明确排除的条目采用分层定点核，包含一般多播算法 04364、fMRI 领域应用 04367、科研观点 04593、受限模拟装配 04796、天文应用 04431、几何校准 05381、事件记忆组合 05939、受限报警 06308、非范围撤回 2609.20194；其他宽目录项目不宣称逐项复核。未逐篇重读全部附录、未复现实验。

8 处实际书稿改动已对照源和相邻论证独立读回。复核补齐了视频已作废分支归还页的条件、M4 正式选择与前置预取的区别、Forge 跨窗继续必须先符合版本与入批合同，以及 Lightfoot 的精确引文。报告通过 V3 格式及一致性校验，相关 Markdown、链接与 `git diff --check` 通过；机验不替代语义验收。
