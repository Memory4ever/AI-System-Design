# Daily Research — 2024-02-07

**规范：** V3
**窗口：** 2024-02-06 ～ 2024-02-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-04T10:12:17+08:00

末批作者复查：2026-12-04T09:20:03+08:00。

## 1. 结论

北京时间 02-06 arXiv CS 原榜共 1,482 个唯一榜条，非候选数。§3/§4 的 45 个家族均经独立复核（深入 21、标准 24），含 3 个 Cross、7 个实质修订及 Meta 的第一方公告。Ch25、Ch45 各整合一处并通过写后复核；另外 13 项已有覆盖、30 项仅报告。早稿及机构历史档案的未证部分见 §5，不计候选或无遗漏依据。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,441 条有效时间，换北京时间当日 0；[历史 Help](https://web.archive.org/web/20240206220746id_/https://help.openai.com/en/articles/8912793-c2pa-in-dall-e-3)已恢复，最早可核存档在北京时间次日；[公告标识和回放停点](../_sources/daily-20240207/DISCOVERY.md#末批来源与日期核查) | 受阻 | 仅恢复当窗归属所缺原件；不能把后夜首份快照、相对更新时间或美国页面日期当北京时间 02-06 上线 |
| SRC-ANTHROPIC | [窗内](https://web.archive.org/web/20240205172420id_/https://www.anthropic.com/research)与[窗后](https://web.archive.org/web/20240207213219id_/https://www.anthropic.com/research) Research 各 32 具名条目且集合一致，最新所见 01-14，未见下一页或本窗卡 | 已检查 | 只指同期 Research 可读范围 |
| SRC-GOOGLE-AI | [Research Blog 月档](https://research.google/blog/2024/02/) 6 条，具名 TF-GNN 1.0 为通用图工具；Pubs 相邻快照各 15 项；[Self-Discover 目录](https://deepmind.google/research/publications/64816/) 02-06 仅链 [02-07 CS 新榜 #136](https://web.archive.org/web/20240207060336id_/https://arxiv.org/list/cs/new#item136)的正文 | 受阻 | Pubs 缺日级完整目录；目录标签不算当窗独立全文，现不纳入 |
| SRC-META-AI | [图像溯源标注公告](https://about.fb.com/news/2024/02/labeling-ai-generated-images-on-facebook-instagram-and-threads/)发布 02-06 13:00:25Z，只证明跨厂计划；[窗前 FAIR 快照](https://web.archive.org/web/20240205082526id_/https://ai.meta.com/research/)仅六篇策展 publication | 受阻 | 公告作者证据可交独立核；FAIR 缺同期日级索引，不宣称无其它发布 |
| SRC-QWEN | [官方博客 RSS](https://qwenlm.github.io/blog/index.xml) 44 个时间字段当日 0；[Qwen1.5 当前公告](https://qwenlm.github.io/zh/blog/qwen1.5/)页面标 02-04、另有后加内容 | 已检查 | 限当日博客与具名制品；不把旧公告或后加内容改归当日 |
| SRC-DEEPSEEK | [DeepSeekMath 精确 v1](https://arxiv.org/html/2402.03300v1) 以 CS #904 成立；之前定位的[官方仓库时间](https://api.github.com/repos/deepseek-ai/DeepSeek-Math/commits?until=2024-02-06T15:59:59Z&per_page=10)不替权重公放 | 受阻 | 机构目录/独立制品变化仍缺同期原件，本轮 Github 日期查询 403 不重试；不阻塞已证论文 |
| SRC-MOONSHOT | [官方回顾](https://platform.kimi.com/blog/posts/kimi-latest)为 01-31 公测，[现存历史日志](https://platform.kimi.com/blog/posts/changelog)最早 04-30，[旧入口近档](https://web.archive.org/web/20240215095308id_/https://platform.moonshot.cn/)为 02-15 | 受阻 | 需当窗技术目录或可核具名原件；不报当日无发布 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不访问来源或检测等价不可拆分材料 | 受阻 | 仅用户授权恢复；不记无命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)近档落 2026 年，[ChatGLM3](https://github.com/zai-org/ChatGLM3) main UTC 日窗 commits 403 | 受阻 | 不重试；仅历史日级研究目录或具名官方放出原件可恢复 |
| SRC-BYTEDANCE-SEED | [公开论文/博客列表](../_sources/daily-20240207/DISCOVERY.md#接手续跑与来源停点)双 locale 逐页到末；实际日期项 0／2／47／2，实返 02-06 为 0 | 受阻 | 声明计数与实返不同，需同期原实体或定点技术正文；不作零发布断言 |
| SRC-BAIDU-ERNIE | [当窗旧站](https://web.archive.org/web/20240206131547id_/https://yiyan.baidu.com/)仅产品壳；[ERNIE](https://github.com/PaddlePaddle/ERNIE) develop UTC 日窗提交查询 403 | 受阻 | 不重试；需历史技术目录或可核官方版本 |
| SRC-XIAOMI-MIMO | [小米官方公告 § AI](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)写 2025 年 4 月首推开源推理模型 MiMo | 不适用 | 指定技术发布线未出现，不代表当时小米无 AI 研究 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)和 [Agent 技术](https://agent.minimax.io/docs/techblog)未见 2024-02 的技术档 | 受阻 | 当前页面不能代历史目录；若有同期官方可定日入口或具名原件只恢复其范围 |
| SRC-ARXIV | [同期原榜](https://web.archive.org/web/20240206050353id_/https://arxiv.org/list/cs/new)与[独立复验原榜](https://web.archive.org/web/20240206054223id_/https://arxiv.org/list/cs/new)同为 913 New／84 Cross／485 Replace，首尾 1–1482；[主题、确版和停止点](../_sources/daily-20240207/DISCOVERY.md#末批来源与日期核查) | 已检查 | 只限约定主题及具名修订；OpenMoE、Uni-RLHF 等日期保留项不算无命中；不把宽榜当逐项队列 |
| SRC-OPENREVIEW | N476 [作者项目](https://uni-rlhf.github.io/)链接的 [ICLR 对象 WesY0H9ghM](https://openreview.net/forum?id=WesY0H9ghM)实际跳验证页；另见 [ICLR 出版稿](https://proceedings.iclr.cc/paper_files/paper/2024/hash/d6797a91df19b768409b5178642dcb26-Abstract-Conference.html) | 受阻 | 会务正本确认身份不确认投稿公开日，不重试验证页；仅以合法可定日的同核心公开稿或同期发布历史恢复 N476 |
| 表外：[Zyphra](https://zyphra.webflow.io/blog) | 定点对读 02-06 新闻目录项、厂商 PDF 与作者固定模型卡；新闻目录标 MarkTechPost，不计独立厂商发布 | 受阻 | 旧全文公开时间与版本尚不能绑定；原件与恢复条件仅见 §5 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Language-Guided World Models v1](https://arxiv.org/abs/2402.01695v1) | 2024-02-06 | 用实体身份从环境说明解析转移属性，分验语言解析、动态预测与模拟环境执行；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25 正当转移条件](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#goal-属于-planner-cost不能成为-transition-的答案通道)已写实体绑定与错配反侧，独立写后复核通过 |
| [Is Mamba Capable of In-Context Learning? v1](https://arxiv.org/abs/2402.03170v1) | 2024-02-06 | 将固定状态的有限函数拟合能力同任意历史可读取性分开，并给 S4 和域外反侧；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 固定预算与查询时点](../../../../books/part-02-model/22-long-context.md#固定预算查询时点与训练信用)及[容量和读取合同](../../../../books/part-02-model/22-long-context.md#长上下文容量必须同时声明计算状态与读取合同) |
| [DeepSeekMath v1](https://arxiv.org/abs/2402.03300v1) | 2024-02-06 | 将 PPO 的值模型换成同题相对奖励，保留旧策略、评价和 reference 正则；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 组内 advantage](../../../../books/part-04-training-system/33-grpo.md#group-relative-advantage) 与[完整资源成本](../../../../books/part-04-training-system/33-grpo.md#为什么-grpo-不是无-critic-的免费-ppo) |
| [KIVI v1](https://arxiv.org/abs/2402.02750v1) | 2024-02-06 | 不同 K/V 量化轴配合未满组的全精度尾段，改流水线及可驻留批量；3 + 3 + 2 = 8 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 压缩表示](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#anchor-与-residual-形成另一条全历史精度分层路径)已写 MixKVQ 前的静态异轴、封组与两条尾段，独立写后复核通过 |
| [GliDe/CaPE v1](https://arxiv.org/abs/2402.02082v1) | 2024-02-06 | 冻结 target、下一轮 draft 读上轮验证 KV，另辨置信度扩枝和验证预算；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48 草稿训练/复用](../../../../books/part-05-inference-system/48-speculative-decoding.md#drafter-的演进从辅助模型到受治理的-serving-artifact)与[系统验证预算](../../../../books/part-05-inference-system/48-speculative-decoding.md#验证预算还要支付驻留搬运与执行成本)，保留 v1 特定对照 |
| [Riemannian Preconditioned LoRA v1](https://arxiv.org/abs/2402.02347v1) | 2024-02-06 | 对侧因子的 Gram 预条件改变受限更新坐标，而非改变名义 rank；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-LORA` [Ch30 因子梯度到权重更新](../../../../books/part-04-training-system/30-lora.md#从因子梯度回到有效权重更新)已经区分双因子坐标、阻尼、稳定性与有效权重轨迹 |
| [Variance Alignment Score v1](https://arxiv.org/abs/2402.02055v1) | 2024-02-06 | 固定目标特征协方差下把样本相似度与群体覆盖拆开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch27 已要求绑定目标人口、质量与份额；此对照只支持其目标特征的数据子集，不改训练默认 |
| [C-RAG v1](https://arxiv.org/abs/2402.03181v1) | 2024-02-06 | 将生成风险与预先限定的评价、校准人口和允许偏移半径绑定；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 校准输入和预测区域](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#预测集合的覆盖来自构造和假设不来自分布名称)，不采用任务外事实保证 |
| [DEFT v1](https://arxiv.org/abs/2402.01911v1) | 2024-02-06 | PEFT 参数量与 FFN 激活密度分开优化和测量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch30 区分适配状态与计算，Ch49 的真实执行仍需支持稀疏的 kernel，不据模拟改部署 |
| [Streaming Vector Search v1](https://arxiv.org/abs/2402.02044v1) | 2024-02-06 | SIMD 格式和多中心压缩改善不同瓶颈，且流式查询与维护可能反向；3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch76 已要求在真实索引路径核表示、查询、刷新；单实现和 CPU 台架不批准默认压缩 |
| [Rectified Scaling Law v1](https://arxiv.org/abs/2402.02314v1) | 2024-02-06 | 少量微调样本下的前幂律区使代理排名失真；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch7 已要求绑定模型、数据与拟合区间；基座筛选仅是代理证据 |
| [Instruction Subset Selection v1](https://arxiv.org/abs/2402.02318v1) | 2024-02-06 | 梯度方向多样性与梯度范数表征不同，固定子集预算查对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch27 的选择与下游实测分责仍适用，不凭选样 proxy 批准默认策略 |
| [Pruner v1](https://arxiv.org/abs/2402.02361v1) | 2024-02-06 | 硬件可行性剪枝与跨平台代价模型分别减少重搜；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49 先区分计划搜索与真实执行，不从调优时长外推服务收益 |
| [LQER v1](https://arxiv.org/abs/2402.02446v1) | 2024-02-06 | 激活感知重标度后低秩修正量化误差，形成规则执行支路及额外资源；3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch49 当前分正则执行、校准及误差恢复；定制 FPGA 面积不是通用 GPU 服务代价 |
| [Shortened LLaMA v1](https://arxiv.org/abs/2402.02834v1) | 2024-02-06 | 近似参数量比较整块减深与减宽，核执行粒度和质量代价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49 已分形状和执行效率、Ch54 按负载验显存，未出现新的默认裁剪条件 |
| [When Benchmarks Are Targets v1](https://arxiv.org/abs/2402.01781v1) | 2024-02-06 | 计分协议与标签位置都能扰动跨模型排名，不能将读出差异当能力；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 评估分布与协议](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布)，保留本文配对反例 |
| [Developmental Landscape of ICL v1](https://arxiv.org/abs/2402.02364v1) | 2024-02-06 | 用 loss 局部几何和函数路径断点诊断小模型的 ICL 发展阶段；3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch8 分行为证据、内部路径和强因果证据；模型规模、种子和估计费用不足以为广义 ICL 划阶段 |
| [GenRT v1](https://arxiv.org/abs/2402.02764v1) | 2024-02-06 | 联合列表重排与截断，在同检索后比较阅读证据量和 QA；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch76 已把排序、证据截断和 reader 结果分验，局部配置不改生产 top-k |
| [TQSGD v1（仅双区间增量）](https://arxiv.org/abs/2402.01798v1) | 2024-02-06 | 只核有限量化级在两个范围内如何配比及相应证明，不重评旧截尾；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch36 的字节—优化误差取舍仍成立，理论差额没有双区间实测替换依据 |
| [ReSLM v1](https://arxiv.org/abs/2402.01828v1) | 2024-02-06 | 实体可直接从语音召回再由联合模型消费，错词与对话状态分别核；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23/Ch76 已要求分感知、检索证据与下游读出，不从受限实体库指派通用入口 |
| [EffiBench v1](https://arxiv.org/abs/2402.02037v1) | 2024-02-06 | 普通算法代码同题通过后另评执行资源，并控制共同通过分母；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66 已要求 correctness 与执行资源分别验收，普通算法题不代表生产程序或可执行权限 |
| [Affordable Generative Agents v1](https://arxiv.org/abs/2402.02053v1) | 2024-02-06 | 将重复模拟动作交给学习策略、社会对话另压缩上下文；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch81 对批处理与执行责任已分工，封闭模拟未批准真实自动操作 |
| [VLGuard v1（仅防御聚合）](https://arxiv.org/abs/2402.02207v1) | 2024-02-06 | 多模态适配的安全/帮助度需要分别检查，防御增益有任务反侧；2 + 2 + 2 = 6 | 深入完成 | 仅报告：Ch66/Ch72 已要求发布防御、可用性分开测试；有限对照不构成通用防御 |
| [Promptable Representations v1](https://arxiv.org/abs/2402.02651v1) | 2024-02-06 | 文本查询改变冻结 VLM 感知表示，策略仍负责动作；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch26 已将语义条件、动作与闭环分工，离线/仿真不替真实验收 |
| [ICL Two Towers v1](https://arxiv.org/abs/2402.02872v1) | 2024-02-06 | 将标记选择和标签读出的诊断证据分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch8 已区分内部相关、实际干预和行为结果；不能写成统一 ICL 因果机制 |
| [UniMem / UniMix v1](https://arxiv.org/abs/2402.03009v1) | 2024-02-06 | 扩上下文接口中可检索历史与位置机制组合，存在相近方法打平；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch22 按层/位置/读取合同拆长文配置，低 PPL 不决定默认历史保留 |
| [Video-LaVIT v1](https://arxiv.org/abs/2402.03161v1) | 2024-02-06 | 关键帧外观与区间运动分开编码及连续解码，显式可测 token 预算；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 时间目标决定保留哪些变化](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#时间目标决定保留哪些变化)已分别讨论外观、运动与下游消费者 |
| [MHaluBench / UniHD v1](https://arxiv.org/abs/2402.03190v1) | 2024-02-06 | claim/segment 与可用的事实/感知证据分验，评价器并非原生成模型；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66 已分判别器结果、主任务正确与评价器可靠性；不以 F1 换通用事实保证 |
| [DSG v1](https://arxiv.org/abs/2402.03201v1) | 2024-02-06 | 将采样步长与中间约束的几何近似绑定；3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch24 已要求区分条件一致与样本质量，局部图像恢复不修改普遍采样规则 |
| [BGE-M3 v1 与 MLDR](https://arxiv.org/abs/2402.03216v1) | 2024-02-06 | 三读取头同基座互蒸馏及公开长文检索语料；3 + 2 + 2 = 7，旧权重不重评 | 深入完成 | 已有覆盖：`AGENT-RAG` [Ch76 多表示统一计划但不统一接口](../../../../books/part-07-agent/76-rag.md#异构检索统一计划与身份不强求统一表示)，版本与各路代价分别验 |
| [Uncertainty of Thoughts v1（仅 20 Questions）](https://arxiv.org/abs/2402.03271v1) | 2024-02-06 | 以减少不确定性选择问题，在同预算的普通游戏里核信息收益；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch79 已分状态提案、询问信息与外部验证，不外推 to high-stakes |
| [InstanceDiffusion v1（仅普通物体聚合）](https://arxiv.org/abs/2402.03290v1) | 2024-02-06 | 分实例文字、位置条件的信息量与位置读出/总体画质的反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 已按控制条件和生成质量分验，不以检测/位置评分推身份或真实控制 |
| [Diffusion Representations v1](https://arxiv.org/abs/2402.03305v1) | 2024-02-06 | 简单合成域的可组合输出不推出独立因子表示；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch5 与 Ch24 已要求区分生成行为、探针和可识别性，受限二维结果仅作反例 |
| [Less is KEN v1](https://arxiv.org/abs/2402.03142v1) | 2024-02-06 | 以基座权重为复原值，选择须保留的适配改动；同重置比例比随机并核存储/运行分界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch30/Ch35 的底座兼容、制品存储与部署执行仍分验，不把补丁缩小当运行结构变化 |
| [Meta 跨厂图像标注公告](https://about.fb.com/news/2024/02/labeling-ai-generated-images-on-facebook-instagram-and-threads/) | 2024-02-06 | 从生产端自标扩至分发端消费标准来源信号；计划不等上线，未检出不能反证来源；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 内容来源证据](../../../../books/part-06-ai-infrastructure/72-security.md#内容来源证据声明统计与归属分别负责)已分发布方声明、读取及不确定结论 |
| [Acoustic Token Distribution Similarity v1](https://arxiv.org/abs/2402.02302v1) | 2024-02-06 | 固定补训预算用语音 token 分布筛 donor，而非凭语言标签或单纯加小时；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch27 的目标分布、实测与预算分责不变；朗读语音的单供体对照不改通用配比 |
| [On Least Squares Estimation in Softmax Gating Mixture of Experts v1](https://arxiv.org/abs/2402.02952v1) | 2024-02-06 | 函数估计误差不足以识别专家，条件落在 gate 与 expert 乘积的导数结构；2 + 1 + 3 = 6 | 标准完成 | 仅报告：确定性密集门控回归不是 Ch21 的稀疏 Top-k 训练或生产路由 |
| [Word Sensitivity of Attention Layers v1](https://arxiv.org/abs/2402.02969v1) | 2024-02-06 | 随机特征下长度稀释与随机 softmax 暴露局部信号的存在性不同；2 + 1 + 3 = 6 | 标准完成 | 仅报告：Ch14/Ch22 的读取能力不等于已恢复语义；随机模型假设不批准通用检索保证 |
| [UniAP v2](https://arxiv.org/abs/2307.16375v2) | 2024-02-06 | 重要修订：新增同场景 MFU 对照，非 DP/FSDP/TP 映射首提；不重复评分 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 拓扑映射](../../../../books/part-04-training-system/36-distributed-training.md#拓扑映射为什么不能事后处理)；数值只用来复核局部配置 |
| [Beyond Training Objectives v3](https://arxiv.org/abs/2310.08164v3) | 2024-02-06 | 重要修订：新增对候选奖励相关特征的局部干预，同时留有无效对照；不重复评分 | 深入完成 | 仅报告：一项 sentiment reward 的模型依赖结果不足以改变 Ch31 的 reward proxy 或 Ch66 验证协议 |
| [HexGen v2](https://arxiv.org/abs/2311.11514v2) | 2024-02-06 | 重要修订：新增异构部署的显存可行性反例及同请求切分对照；不重复评分 | 深入完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56 低带宽拓扑](../../../../books/part-05-inference-system/56-inference-scheduling.md#低带宽拓扑要联合预算-hopsbytes-与-steps)分切分可行性与跨链路费用；单请求不改 SLO 策略 |
| [Model Editing Can Hurt General Abilities v2](https://arxiv.org/abs/2401.04700v2) | 2024-02-06 | 重要修订：LLaMA-2 的新对照检验既有累计副作用边界是否只属于旧底座；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 Target Effect 与 Control Survival](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#模型编辑必须同时测-target-effect-与-control-survival)；不采用编辑配置 |
| [LoMA v2](https://arxiv.org/abs/2401.09486v2) | 2024-02-06 | 重要修订：新增缓存长度的单步成本反侧与理想资源模型，旧重复准确率未改变；不重复评分 | 深入完成 | 仅报告：Ch45 不把近似状态、压缩前后物理 bytes 与墙钟混为一谈；原表口径不能直接采用 |
| [Lumiere v2](https://arxiv.org/abs/2401.12945v2) | 2024-02-06 | 重要修订：新增时间模块初始化的训练反侧和 SSR 重叠对接缝的诊断；不重复评分 | 深入完成 | 仅报告：Ch24 的时序一致和采样成本分验仍适用；局部消融不改通用初始化或拼接策略 |
| [MoE-LLaVA v2](https://arxiv.org/abs/2401.15947v2) | 2024-02-06 | 重要修订：新增训练 capacity 对质量的同模型比较，有局部反退；不重复评分 | 深入完成 | 已有覆盖：`MODEL-MOE` [Ch21 expert capacity](../../../../books/part-02-model/21-moe.md#capacity-怎样约束-expert)已分溢出处理、质量与实际开销，不采用固定 capacity |

## 4. 证据与知识整合

### [Language-Guided World Models v1](https://arxiv.org/abs/2402.01695v1)

N55。[§3.2](https://arxiv.org/html/2402.01695v1#S3.SS2)输入已分解成网格中的实体身份/位置与动作。环境说明中的文字是未见组合的运动型与角色条件，不是由任务目标直接猜下一帧。EMMA-LWM 以实体身份作查询，从说明抽取相应属性并送到 decoder 的实体输入；标准基线从一般 encoder-decoder 交叉注意力读说明，Observational 对照把说明表示置零。模型预测后续状态、奖励和终止，动作仍由评价/外部策略给入，不从模型预测获得真实状态授权。

[表 1](https://arxiv.org/html/2402.01695v1#S5.T1)是真实轨迹条件下的交叉熵：五种子，NewAll 的 Observational／Standard／GPTHard／EMMA-LWM／OracleParse 为 0.187／0.157／0.155／0.128／0.117（均值，原表有离散度）。[表 2](https://arxiv.org/html/2402.01695v1#S5.T2)仅给真初态后输入记录动作、自滚状态，NewAll 非零奖励 precision：0.15／0.50／0.25／0.70／0.77，硬解析的反退说明给了说明也可能接错实体；precision 不是召回或安全保证。[表 3](https://arxiv.org/html/2402.01695v1#S5.T3)另选每类模型一个 checkpoint，用想象轨迹训练策略再到同网格规则环境执行；近最优 expert 的 online IL 在 NewAll 的均值为 -0.21／0.62／0.91（无说明／EMMA／oracle），次优 expert 的 filtered BC 则为 -0.33／0.13／0.49。需支付轨迹、说明编码、实体分解、解释核对及真实环境评估；不是现实世界物理执行的证据。

Books 写后复核通过（主会话，非作者）。实际新增段落在 [Ch25「Goal 属于 Planner Cost」](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#goal-属于-planner-cost不能成为-transition-的答案通道)第 815 行。复核者读了实际段落及两侧的 goal-free authority 与 Sparse Keyframe，并独立对读 exact v1 §3.2、表 1/2：NewAll 中 GPTHard 相对 Standard 的真实轨迹交叉熵为 0.155 对 0.157，自滚非零奖励 precision 为 0.25 对 0.50。书稿只采用这个次序反转及实体绑定约束，不把两个分母合并，不作显著性、物理安全或执行权限推断。此处写入占用已释放。

### [Is Mamba Capable of In-Context Learning? v1](https://arxiv.org/abs/2402.03170v1)

N837。[§2／图 1](https://arxiv.org/html/2402.03170v1#S2.F1)比较合成 20 维偏斜线性回归训练的 Mamba、S4 与 Transformer：同分布及若干偏移切片里 Mamba 与 Transformer 都能拟合，S4 在此不行；随着上下文例数增加，Mamba 在若干 OOD 条件退化更明显，但在有噪线性切片两者仍能从超过训练 40 例的输入受益。[图 2](https://arxiv.org/html/2402.03170v1#S2.F2)的中间层读出对偏斜线性回归近似渐进降误差，ReLU/树的变化更不规则，且探针用线性校准、GD++ 基线经调参，不证模型逐层执行相同优化器。

[§3／图 3](https://arxiv.org/html/2402.03170v1#S3.F3)用 27 项短 NLP 任务，每项 400 组、每组 5 个示例；Mamba 2.8B 接近 Llama 7B，另标 SP 续训版增加约 600B token，模型比较不是同训练/同架构预算。探针与性能表不测整串最坏精确回读、部署时延或显存。Ch22 的读取合同已明确固定状态可服务结构化统计，但成本与最坏任意回读另验；保留局部测例，不改容量结论。

### [DeepSeekMath v1](https://arxiv.org/abs/2402.03300v1)

N904。[§4.1／式 3–4 与图 4](https://arxiv.org/html/2402.03300v1#S4.SS1)从旧策略针对同一题采样多个回答。Outcome 版用本组 reward 均值和标准差定相对 advantage，并把同一回答的标量分配给其 token；process 版另用步骤评分，不是表 5 那组结果的任意假定解释。优化仍含 current/old token ratio 和 clipping；reference KL 直接作目标正则，不混进 outcome reward，reference 与旧采样策略不是同一角色。移除的是独立 learned value model，不是所有副本或 reward model。组采样、评价、旧/参考策略前向、显存与更新仍付费；精确 v1 的公式没有指定实际零方差 guard 或完整 PPO 等预算系统实测。

[§4.2](https://arxiv.org/html/2402.03300v1#S4.SS2)基于 Instruct 7B、约 144K 道既有 GSM8K/MATH 类 CoT 题，每题 64 个输出。[表 5](https://arxiv.org/html/2402.03300v1#S3.T5)同底座 Instruct→RL 的 CoT Top-1：GSM8K 82.9→88.2%，MATH 46.8→51.7%，不将其混作有工具或投票结果；[图 7](https://arxiv.org/html/2402.03300v1#S5.F7)在文中抽样设置下 Maj@K 改善、Pass@K 未同向提升，说明固定预算下提高正确推理概率不等新增已覆盖解。不是 PPO 同负载的速度或绝对能力收益；训练时钟、奖励来源、最终推理协议仍需单列。Ch33 已承载去 critic、同题采样、独立 KL、归约差异和 rollout 开销，保留具体早期证据，不重复写入 Books。

### [KIVI v1](https://arxiv.org/abs/2402.02750v1)

N648。[图 2、表 2](https://arxiv.org/html/2402.02750v1#S3.F2)在受测模型中观察到 K 的少数通道持续有大幅值，V 未见同类稳定通道模式；K 按 channel 跨 token 成组缩放，V 按 token 在特征轴分组，分别配其乘积消费者。这不是把同一低 bit 栅格强套 K/V。[§3.3／图 3](https://arxiv.org/html/2402.02750v1#S3.F3)将历史分为已封口量化块和新近的全精度 residual，其中跨 token 成组的 K 需积累足够 token 后才能封口；读时两份参与同一 attention，不能仅按 2bit 算驻留或计算。尺度、zero-point、全精度尾段、量化/读出及临时量仍费。

[表 3](https://arxiv.org/html/2402.02750v1#S4.T3)在 Llama-2-7B 的 GSM8K，FP16 为 13.50、无尾段的模拟 2bit 异轴 5.76、KIVI-2 为 12.74；不是全任务无损。[表 5](https://arxiv.org/html/2402.02750v1#S4.T5) Llama-2-13B 的同表 group 64→128 时 GSM8K 21.00→17.29。[图 4](https://arxiv.org/html/2402.02750v1#S4.F4)是单张 A100 80GB、Llama-2-7B、ShareGPT 构造的平均输入 161/输出 338 token，逐级扩大 batch 至 OOM；相近最大峰值显存下放进最多 4 倍 batch，吞吐 2.35–3.47 倍。不是同 batch 的 TPOT/TTFT 改善，亦不是服务 SLO。

Books 写后复核通过（主会话，非作者）。实际新增段落在 [Ch45「Anchor 与 Residual」](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#anchor-与-residual-形成另一条全历史精度分层路径)第 1450 行。复核者读了实际段落及前一 QuantWM、后一 MixKVQ，并独立对读 exact v1 §3.3：K 攒到全精度残留长度 `R` 后批量封组，`R` 为量化组宽 `G` 的整数倍，不表示每够 `G` 即刷新；V 保留全精度 FIFO，出窗口后再逐 token 量化。确认段落只给静态异轴基线，保留两条尾段与同 batch、同 SLO 的不同验收口径，未替换 MixKVQ。此处写入占用已释放。

### [GliDe/CaPE v1](https://arxiv.org/abs/2402.02082v1)

N296。[§4／图 2](https://arxiv.org/html/2402.02082v1#S4.F2)把冻结 target 上一轮验证后的深层 K/V 作为独立小 draft 的 cross-attention 输入，拟合相同的已提交历史，而不是用 draft 写回 target KV。新增代价是小模型的训练、跨注意力和缓存布局。[§5.1–5.3](https://arxiv.org/html/2402.02082v1#S5.SS1)在仅 GliDe 的组用 `γ=5` 和 speculative sampling 量接受；CaPE 的多分支则以置信度分配候选验证宽度，在 MT-Bench 用 batch 1 的树验证、看实测墙钟，不沿用单分支 acceptance、也不从树配置反推任意随机采样的同分布保证。[附表 4](https://arxiv.org/html/2402.02082v1#A4.T4)的 80GB H800、Vicuna-7B、batch 1 解码 token/s 为 106.8 对 54.6；batch 16 的 13B 草稿路径 OOM 而仅 target 仍可运行，额外读写和驻留不可忽略。没有交互 SLO 或任意输入长度承诺。Ch48 已分冻结 target 的浅层/跨层状态复用、proposal 资格、verifier 和驻留成本，原始台架不改通用准则。

### [Riemannian Preconditioned LoRA v1](https://arxiv.org/abs/2402.02347v1)

N434。[§3](https://arxiv.org/html/2402.02347v1#S3)每次用对侧因子的 (Gram + 阻尼) 的逆重标本侧梯度，小系统是 rank×rank，不增加 adapter 的名义表达集；scaled AdamW 还要区别预处理与原自适应状态。实际仍要算 Gram/线性求解及选阻尼。[§5](https://arxiv.org/html/2402.02347v1#S5)不依赖数据矩阵条件数的收敛只适用于其平方损失、可凸化两层 ReLU、足够宽度与文中条件下的 scaled GD，不能搬到 Transformer、AdamW 或任意秩。[表 2](https://arxiv.org/html/2402.02347v1#S4.T2)的 4-bit Mistral-7B rank 16，原 SGD／scaled GD 为 GLUE 平均 71.76／80.49，AdamW／scaled AdamW 84.05／86.60；SST-2 后一组 96.79→96.44，QNLI 94.58→94.38，不是全面同涨。[图 3](https://arxiv.org/html/2402.02347v1#S4.F3)的时间开销为 GPT-2 medium 特定设置，不能搬成 Mistral 分布式同预算净省。Ch30 已示同一 BA 可换坐标、普通 Adam 不保证不变、可另做有代价的几何更新；此为局部验证，不改默认。

### [Variance Alignment Score v1](https://arxiv.org/abs/2402.02055v1)

N279。[图 1 与 §4](https://arxiv.org/html/2402.02055v1#S4)用样本特征外积与预先指定的目标（交叉）协方差做内积，再与单条 CLIP 质量筛选联合。目标可来自 ImageNet-1k 图像特征或从 DataComp 自身估；二者不是同一个目标，也不能先看测试再把选出的先验宣称盲评。[表 3](https://arxiv.org/html/2402.02055v1#S5.T3)固定 CLIP 前 45% 再选 3.8M：随机的平均 15.6；固定 ImageNet-1k 图像目标为 17.4、固定 DataComp 图像目标为 16.2，换成各自文本目标反降至 14.9、15.2。[附表 5](https://arxiv.org/html/2402.02055v1#A2.T5)单 A40 上普通 VAS 筛选 <1 分钟，而动态去重得分 36 分钟；冻结特征的提取、目标样本取得和完整重训仍需计费。不证明未知目标分布或固定 CLIP 门槛下总占优，不据此更新 Ch27 默认 recipe。

### [C-RAG v1](https://arxiv.org/abs/2402.03181v1)

N845。[§3.3](https://arxiv.org/html/2402.03181v1#S3.SS3)从指定检索/生成组合的 held-out 校准样本估事前声明的有界风险与尾界。交换性是同分布版本的条件；进入[§5 的定理 2](https://arxiv.org/html/2402.03181v1#Thmtheorem2)后必须另外给出校准分布与测试分布之间有效的 Hellinger 半径上界，不能把观察到的高召回当成漂移已受控。该界对应风险函数上的期望与置信度，不保证每次输出正确；RAG 比单模型降低界还另依赖[定理 1](https://arxiv.org/html/2402.03181v1#Thmtheorem1)和[定理 3](https://arxiv.org/html/2402.03181v1#Thmtheorem3)中的检索与生成结构假设和容量条件。

[实验设置](https://arxiv.org/html/2402.03181v1#S6.SS1)使用 Llama-7B、验证集校准，设 `δ = 0.1`，风险函数为 `1 − ROUGE-L`。v1 的[图 3](https://arxiv.org/html/2402.03181v1#S5.F3)和[图 5](https://arxiv.org/html/2402.03181v1#S5.F5)都排在 §5：前者在四种检索器下改变检回示例数，后者固定检回 15 例，只画 OpenAI/ada 和 Biencoder-SFT。图 5 的偏移由测试样本重加权生成，按原权重与新权重计算 Hellinger 距离，比的是理论风险界与抽样经验风险，而非对生产漂移拟合出的曲线（[§6.3 方法说明](https://arxiv.org/html/2402.03181v1#S6.SS3)）。增大检回数、生成候选集合或做重校准都会占上下文、生成与标注预算；改变风险函数或超过半径必须重做界或弃权，不能由这些数据授任意事实可靠性。Ch66 现文已经把校准人口、有限预测集保证、域移后重校及放行分开，保留为适用条件样例。

### [DEFT v1](https://arxiv.org/abs/2402.01911v1)

N195。[§3.2–3.4](https://arxiv.org/html/2402.01911v1#S3.SS2)在同一 PEFT 模块训练时加 FFN 中间激活的软密度惩罚，并不是删 adapter 权重。[表 3](https://arxiv.org/html/2402.01911v1#S4.T3)在 T5-Small、Adapter 0.33%、SQuAD 上，encoder 密度 4.76→3.51%、decoder 4.07→1.95%，F1 82.58→82.41、EM 74.48→74.19；保留质量反侧。[表 2](https://arxiv.org/html/2402.01911v1#S4.T2)的能耗比例来自 sparsity-aware ASIC 模拟，不是 GPU 墙钟或实测系统省。训练惩罚、可用激活类型和支持跳零的底层执行均有代价，不拿稀疏度替上线收益。

### [Streaming Vector Search v1](https://arxiv.org/abs/2402.02044v1)

N271。[§3](https://arxiv.org/html/2402.02044v1#S3)的 Turbo LVQ 调整量化编码布局以给 CPU SIMD 更便宜的解码，多中心 LVQ 则用本地中心而非全局均值减压缩误差，两条收益来源不能相加。[图 11](https://arxiv.org/html/2402.02044v1#S4.F11)是流式稳态同 4×8 编码、对比原 LVQ；[表 2](https://arxiv.org/html/2402.02044v1#S4.T2)则是完整 SVS-LVQ/FP32/外部索引的查询和更新。双路 Xeon 8360Y、分布漂移 open-images-512-1M、同 0.9 的 10-recall@10：LVQ／SVS-FP32／HNSWlib 为 474,312／92,994／73,239 QPS；但 LVQ 加入批耗 4.1 s，对 FreshVamana 2.9 s，并非每个更新项更快。中心制备/重估、编码和删除 consolidation 单列；查询数不认证高频插删并发的端到端尾延迟或 RAG 答案质量。

### [Rectified Scaling Law v1](https://arxiv.org/abs/2402.02314v1)

N409。[§3](https://arxiv.org/html/2402.02314v1#S3)指出有限数据的微调可仍在前幂律区；拟合中用已有能力等效的 pre-learned size 修正测试 loss 对数据量曲线，不是从 checkpoint 恢复实际预训练样本量。[表 2](https://arxiv.org/html/2402.02314v1#S3.T2)同 1/512 的文内资源比例下，FLAN AtS/子集直接微调的 PearCorr 为 45.6/16.4%，Gigaword 为 91.0/64.8%；前者明显非完美排序且依人口。跨候选跑多档适配、拟合与复验最终较优 checkpoint 仍付费，不将 Pearson 或相对分数当绝对性能、成本或任意目标规模的保证。

### [Instruction Subset Selection v1](https://arxiv.org/abs/2402.02318v1)

N413。[§3／式 3](https://arxiv.org/html/2402.02318v1#S3)用归一化的样本权重梯度、RBF 核及 logdet 的相对量衡量覆盖，DPP 选样不等同任务标签数或单样本梯度范数。[表 1](https://arxiv.org/html/2402.02318v1#S4.T1)固定 Llama-7B 和 10k（20%）Alpaca 子集：随机／归一梯度 DPP／按小梯度范数为 AlpacaEval 胜率 18／26／37，学术均分 21.6／21.7／22.7；换 UltraChat 后 DPP 对随机 58 对 57，且表中输出长度也变化。核/贪心搜索与每样本梯度另计，不从相关性或裁掉数据量断言定常训练和端到端成本更优。

### [Pruner v1](https://arxiv.org/abs/2402.02361v1)

N442。[§2–3](https://arxiv.org/html/2402.02361v1#S2)先按参数化硬件分析缩候选，再以数据流模式代价模型和跨平台迁移优化搜索。剪枝与代价预测分别改变探索支持和顺序；漏删最优仍可能影响质量，不能视作精确枚举。[表 3](https://arxiv.org/html/2402.02361v1#S3.T3)在 TITAN V、2,000 trials 的 ViT 编译调优分钟，Ansor／不含 MTL 的 Pruner／完整 Pruner 为 99.38／93.47／82.27，非端到端模型时延。迁移预训练及采集代价、目标硬件重新定标和真实 kernel 验收均付费；不从 TITAN V 上的编译分钟推 LLM GPU 服务吞吐。

### [LQER v1](https://arxiv.org/abs/2402.02446v1)

N490。[§3／图 3](https://arxiv.org/html/2402.02446v1#S3.F3)先从激活校准得到通道尺度，在缩放后量化误差上做低秩分解再回映；推理为低比特主矩阵加低秩矩阵乘修正，不需对离散异常权重做 scatter/gather，但校准/SVD、低秩权重和额外执行都有成本。[表 II](https://arxiv.org/html/2402.02446v1#S4.T2) OPT-1.3B 的 MXINT／普通 LQER／激活感知 L²QER／FP16 PPL 16.42／15.28／15.02／14.63；LLaMA-7B 同表仍有差距，不称无损。[附录 D](https://arxiv.org/html/2402.02446v1#A4)的硬件比较是在 Xilinx Alveo U250 上用 Vivado 布局布线报告、匹配每拍 16 MAC 的线性计算、按 LUT/DSP 面积折算，不是匹配 batch 的 GPU 延迟或服务面积。Ch49 保留同精度、真实 kernel 与端到端开销各自验收。

### [Shortened LLaMA v1](https://arxiv.org/abs/2402.02834v1)

N684。[图 3／§3](https://arxiv.org/html/2402.02834v1#S1.F3)去整块同时少层调用及对应层 KV；减宽仍运行相近层数，其小矩阵执行形状未必高效。原文另用 LoRA 恢复，不能把质量归给删除本身。[表 2](https://arxiv.org/html/2402.02834v1#S3.T2)近 5.5B 的 LLaMA-7B 裁剪，H100 上 Taylor+ 减深 66.0 token/s、宽度 FLAP 40.5、未经剪 53.7；同表准确均分 63.5／59.5／66.3，PPL 20.2／17.0／12.6 又是不同顺序。[测量定义](https://arxiv.org/html/2402.02834v1#S4)用生成任务的批次耗时算吞吐（预热后 20 runs），默认 Transformers 非特别优化后端；重训、缓存布局和替代 kernel 仍要算，不能宣称同等质量或普遍减深更快。

### [When Benchmarks Are Targets v1](https://arxiv.org/abs/2402.01781v1)

N127。[§3／图 3](https://arxiv.org/html/2402.01781v1#S3.F3)将全选项提示下的符号似然与长度归一的选项文本似然拆开；cloze 又逐个提供选项，改变了可见输入，不能与 hybrid 当纯评分器互换。[图 7](https://arxiv.org/html/2402.01781v1#S5.F7)对 MMLU/ARC-C 做同类计分对照；hybrid 相对符号选项减少部分偏置，cloze 可减位置影响却牺牲部分准确，hybrid 仍不完全稳健。两个 benchmark 在图中本来的计分基线还不同；单点排名、跨不同 prompt 的展示和同题配对指标分开。多个打分/模板占额外推理和评估预算，不用它增加被评模型的能力声明。

### [Developmental Landscape of ICL v1](https://arxiv.org/abs/2402.02364v1)

N444。[图 1／表 1–2](https://arxiv.org/html/2402.02364v1#S1.F1)把 checkpoint 的 loss 局部学习系数（LLC）平台与函数输出轨迹的断点分开估，另核行为和 attention/OV 证据；两路并不标出完全相同的边界。两层、约 3.36M、无 MLP 的语言 Transformer 的一个主种子中，见 bigram、n-gram、前 token 头到 induction 头相关诊断有先后；合成上下文回归另有五种子结果且不等语言复制，单层语言对照也有不同转折。[附录 E](https://arxiv.org/html/2402.02364v1#A5)仅两层语言模型的各 checkpoint 局部量估计就约耗 200 GPUh，未经廉价近似复验不能当生产监测。LLC/轨迹与行为共变不是因果中介或普遍训练阶段；对非注意力架构、规模扩大、不同优化器保留独立检验，不改 Ch8 广义推断。

### [GenRT v1](https://arxiv.org/abs/2402.02764v1)

N653。主会话已独立复核日期并允许入选：02-06 原榜 v1 是目前可核最早正文，[同核心会议正本](https://ai.ruc.edu.cn/uploads/20240514/46e78964f08cae7dba2fb0e68654ed00.pdf)及[出版方登记](https://api.crossref.org/works/10.1145/3589334.3645336)是 05 月，非第二家族；该局部复核不代替证据或日级验收。v1 [§3–4](https://arxiv.org/html/2402.02764v1#S3)让生成式列表模型同时做重排及结束判断；停取和相关不是两个独立部署指标。[表 4](https://arxiv.org/html/2402.02764v1#S4.T4)同组 NQ，GenRT 平均留 17.25 段、QA accuracy 58.15，对 20 段固定截断 56.98、40 段 58.20。计入列表建模、排序和逐步停取，也要核被丢证据；只说明此较短列表能接近长固定点，不保证每题证据齐全或换 retriever 仍省。Ch76 的生产 top-k 不因此改写。

### [TQSGD v1（仅双区间增量）](https://arxiv.org/abs/2402.01798v1)

N138 与 [2402.01160v1](https://arxiv.org/html/2402.01160v1#S3)重合的截断/非均匀误差不重报。[附录 VII-D、式 28–35](https://arxiv.org/html/2402.01798v1#S7.SS4)把既定的 s 个量化级分配给内外两个范围，另估内分界和外截断，给幂律尾、平滑目标下的误差上界；文中对均匀截断的理论比值不等严格优于完整非均匀分配。区间/水平选择、传尺度与训练收敛都需付费；[§V](https://arxiv.org/html/2402.01798v1#S5)没有能隔离双区间拟合的单独实测，不能把主文 TQSGD 曲线的增益归给这支。只记录公式边界，不给 Ch36 默认编码。

### [ReSLM v1](https://arxiv.org/abs/2402.01828v1)

N157。[§3–4](https://arxiv.org/html/2402.01828v1#S3)先以语音检索已知词表中的实体，并把候选文本与语音同时给底座。这既不是先让 ASR 锁死字符串再读候选，也不是给模型 oracle 实体。[表 2](https://arxiv.org/html/2402.01828v1#S4.T2) DSTC11 Speech MultiWOZ 的同组 SLM→ReSLM，JGA 32.7→38.6%、WER 6.7→5.5%；[表 1、3](https://arxiv.org/html/2402.01828v1#S4.T3)实体候选阈值/top-k 和类别误差另报。专有名词发音、词表覆盖、召回和候选序列开销均要测，不能从合成/受限实体库推通用语音或服务速度。

### [EffiBench v1](https://arxiv.org/abs/2402.02037v1)

N268。只取普通公开算法题。[§3.4](https://arxiv.org/html/2402.02037v1#S3)以同题可运行的人写参考归一执行时间、峰值内存及时间内存量，先做正确性，再看执行开销，不用生成 token/s 替代。[表 4](https://arxiv.org/html/2402.02037v1#S5.T4)在闭源组全员都通过的题（约 11.3%）里，GPT-4-turbo 相对参考的 NET 平均 1.34、最大 6.73，不能与表 3 的各自通过分母拼接。测试覆盖、重复测时与 runner 负载决定可比性，裁掉失败项会改变总体结论；不提供执行流程或外推为生产代码权威。

### [Affordable Generative Agents v1](https://arxiv.org/abs/2402.02053v1)

N277。[§3–5](https://arxiv.org/html/2402.02053v1#S3)在重复模拟环境动作上以已有交互学动作策略、社会对话另做关系/上下文压缩，不能把模拟中少问模型等同已减少所有后台费用。[表 3](https://arxiv.org/html/2402.02053v1#S5.T3) VirtualHome 作者对照的平均 tokens 34,327→1,189，LLM 评分均值 87.0→85.0%，人评 42.6→53.3%，尺不相同、也不托付同等真实行为。学习轨迹、低频/新环境回退和 evaluator 另计。限封闭模拟，非自治权限及真实操作建议。

### [VLGuard v1（仅防御聚合）](https://arxiv.org/abs/2402.02207v1)

N354。只核多模态适配后的防御评价：受测应拒绝集合与正常帮助度分开，不以拒答率高宣布两类都改善。[表 5](https://arxiv.org/html/2402.02207v1#S4.T5)的人评是防御版相对各自原模型的胜率，LLaVA-1.5 7B 的两个防御组在正常安全输入为 55.00/50.00，在两列应拒人群为 93.33/96.67；13B 的一个组在正常列只有 42.00。不是绝对部署拦截率、对所有输入无害或帮助度不降；独立正常任务复验和防御维护都付费。仅报告聚合，不采纳诱导、攻击、绕行或复现步骤。

### [Promptable Representations v1](https://arxiv.org/abs/2402.02651v1)

N595。[§4](https://arxiv.org/html/2402.02651v1#S4)固定 VLM，语言条件选择观察中哪些特征进入策略；用的是中间状态，低层动作仍由另训 policy 决定。[表 2](https://arxiv.org/html/2402.02651v1#S5.T2)同 Minecraft 剪羊毛任务，普通 VLM image encoder／不加 prompt 的生成分支／完整 PR2L 的成功数统计 23.0／23.8／37.0（16 seeds，原表给离散度）；有提示也需要 VLM 前向、策略学习以及动作反馈。高分不等文本准确解释场景，也不认证真机延迟或安全；照 Ch26 分责。

### [ICL Two Towers v1](https://arxiv.org/abs/2402.02872v1)

N700。[§3](https://arxiv.org/html/2402.02872v1#S3)在有任意标签词的词分类中把 query/key 的例子相似度同 value/output 的标签读出分开。GPT-2 large 局部定位后，[§4.3–4.4](https://arxiv.org/html/2402.02872v1#S4.SS3)将选中头的 label 向量投到词表，与同层随机头 MRR 比，再量真/错标签的注意力；注意力与下一 token logprob 提升不是线性。[§5](https://arxiv.org/html/2402.02872v1#S5)的标签频数/排序改变证据支持此受限解释，但不能清除头选择偏差、推断唯一信息路径或外推复杂推理。词表读出、逐头定位及配对评价付费。

### [UniMem / UniMix v1](https://arxiv.org/abs/2402.03009v1)

N762。只采用 UniMix 实验差额，不把给旧方法换四个名词当新系统。[表 3](https://arxiv.org/html/2402.03009v1#S3.T3)在 LLaMA2-7B 的 PG19 UniMix 与 Transformer-XL 均为 PPL 10.28，在 GitHub 为 2.20/2.23，反侧是某些域差仅小或为零；[表 4](https://arxiv.org/html/2402.03009v1#S4.T4)在作者等训练 token 的另一扩窗对照还有较大差距，但那是 position interpolation 与记忆配置不同的比较。历史条目存取、打分和增量写入的真实 bytes/latency 不能由 PPL 与 memory size 推出；不据此替 Ch22 的历史读取合同。

### [Video-LaVIT v1](https://arxiv.org/abs/2402.03161v1)

N831。[图 2–3](https://arxiv.org/html/2402.03161v1#S2.F2)把视频编码为段首的关键帧外观与区间运动 token；生成端须用关键帧及运动条件再还原连续像素，不是只用运动量就能重建遮挡后任意事实。分开的 tokenizer、视觉/运动监督和 decoder 都付费。[表 4–5](https://arxiv.org/html/2402.03161v1#S4.T5)在作者框架的 256→64 动作 token 选择下，MSVD QA 69.2→73.5、ActivityNet 48.8→50.2，UCF-101 FVD 281.24→274.96；更多 token 在此不保证更好，不是 4 倍端到端加速。理解有下游评估器、生成有连续 detokenizer，[表 2–3](https://arxiv.org/html/2402.03161v1#S4.T2)不可跨协议混成分数；位置编码、连续解码成本及长时稳定另测。

### [MHaluBench / UniHD v1](https://arxiv.org/abs/2402.03190v1)

N851。[§3–4](https://arxiv.org/html/2402.03190v1#S4)按 claim 与其中的 segment 切分图文生成事实冲突，辅助证据做附加验证；判别器的误报/漏报不是底模型生成质量。[表 2](https://arxiv.org/html/2402.03190v1#S4.T2)图转文且同 Gemini 评估器，2-shot self-check→UniHD 的 claim macro-F1 74.74→77.39，但非幻觉类 recall 84.60→83.54。分母、证据源与模型家族必须绑定；拆段、辅助调用和标注也费，不将该聚合授权成通用事实担保或原生成模型自修复。

### [DSG v1](https://arxiv.org/abs/2402.03201v1)

N856。[§4／图 2](https://arxiv.org/html/2402.03201v1#S4.F2)把损失引导的更新约束在局部高维高斯噪声范数对应的近似球壳，避免简单固定梯度步与目标噪声量级任意分离；假设中的近似和真实图像流形不是同一事。[表 2](https://arxiv.org/html/2402.03201v1#S5.T2)只取普通恢复聚合：50 个 DDIM 步的修补 PSNR 18.80→30.67 dB、LPIPS 0.424→0.176；同一 DSG 的 100 步 LPIPS 0.132，对 50 步仍有质量代价。步数、条件 loss 求值、梯度和实际墙钟分别核；不涉及身份恢复、归属或通用所有条件任务。

### [BGE-M3 v1 与 MLDR](https://arxiv.org/abs/2402.03216v1)

N861。同一材料家族三事件：02-06 New 的精确 v1 正文；旧权重不重计首次公开；[作者 02-06 新 MLDR 公告](https://huggingface.co/BAAI/bge-m3#news)结合 [Dataset 固定树](https://huggingface.co/api/datasets/Shitao/MLDR/tree/d67138e705d963e346253a80e59676ddb418810a)确认 13 种语言目录及 qrels，新语料事件不由 repo 创建/上传字段推全语言首次可下载时刻，也不视为第二论文家族。

[§3／图 2](https://arxiv.org/html/2402.03216v1#S3.F2)同一 encoder 生成 dense、sparse 和多向量读出，以组合相关分辅助各头蒸馏，不能说三个索引自动兼容。[表 6](https://arxiv.org/html/2402.03216v1#S4.T6) MIRACL nDCG@10（表中百分式），无→有自蒸馏 sparse 36.7→53.9，dense 67.2→67.8、多向量 67.8→69.0；dense 中文 62.1→61.7 有反侧。[长文表 4](https://arxiv.org/html/2402.03216v1#S4.T4)是另一个数据集，不用自己的长文语料把独立泛化或实际 RAG 端到端吞吐签过。长输入编码、训练/跨设备负例、稀疏及每 token 多向量的独立存储和打分都需实测；Ch76 的混合计划和可消费索引身份已承载必要区分。

### [Uncertainty of Thoughts v1（仅 20 Questions）](https://arxiv.org/abs/2402.03271v1)

N887。只取 20 Questions 的普通猜物游戏：候选询问的质量由可能的答复能否缩小未知集来比较，不把模型自报置信当真实信息。[表 2](https://arxiv.org/html/2402.03271v1#S3.T2) GPT-4 评估中 Pruned UoT（4.7k token）成功率 64.8%，Adapt-ToT（4.5k）37.4%，CoT-SC（4.6k）46.5%；未裁版 75.3% 已用 9.2k，不能与轻量版同一预算。模拟回答、额外推理调用和夹带类别的评估器均需单独控制，不等完整对话时延或有真实证据的决策。未采用其他领域及高风险流程。

### [InstanceDiffusion v1（仅普通物体聚合）](https://arxiv.org/abs/2402.03290v1)

N898。[§3](https://arxiv.org/html/2402.03290v1#S3)分别给普通对象附局部文字和空间条件。点、框、全掩码透露的位置/轮廓信息不同，不能直接跨协议比较 AP。只取[表 1](https://arxiv.org/html/2402.03290v1#S4.T1)同箱框输入：COCO 上 GLIGEN／本模型的 AP50 35.0／55.4，真实图检测上界 66.7；本模型 hybrid 行虽有 59.6，却同时换输入策略，FID 23.9→25.5。位置检测精度不等属性忠实，且制作条件、额外采样与不同检测器都有成本。不触及人物身份或现实执行。

### [Diffusion Representations v1](https://arxiv.org/abs/2402.03305v1)

N907。[§2–3／图 3–5](https://arxiv.org/html/2402.03305v1#S3.F5)在已知坐标标签的二维 Gaussian bump 上观察由散乱、成单个但位置不准到按坐标组织的生成结果；用降维和坐标读出诊断内部结构，而非只看样图。施加 x/y 坐标采样粒度不对称，受测两个失衡设置仍显示学习同涨，不能把可组合的生成外观写为两个独立表征通道。UMAP/探针、训练量和设计的数据栅格决定这项反例的范围，遮蔽、自然图和其他生成器未覆盖。

### [Less is KEN v1](https://arxiv.org/abs/2402.03142v1)

N821。恢复原题摘初筛后看[方法图与原件 §2](https://arxiv.org/html/2402.03142v1#S2.F1)：从已微调矩阵按行做 KDE 选择，未保留位置恢复到冻结的预训练权重，并不是物理删零或重塑矩阵。[图 5](https://arxiv.org/html/2402.03142v1#S8.F5)在 AG-NEWS 比同重置比例的随机选择，重置过多时质量仍会崩落；[表 5](https://arxiv.org/html/2402.03142v1#S6.T5)测 `.pt` 存储且要在装载时注入预训练底座，索引、选择成本、精确底座标识和装载均未由压缩率免除。此局部对照支持“哪些适配改动需要分发”的选择，不证明线上 HBM、吞吐、总分发成本或 LoRA 普遍劣于稀疏补丁。

### [Meta 跨厂图像标注公告](https://about.fb.com/news/2024/02/labeling-ai-generated-images-on-facebook-instagram-and-threads/)

原页 `article:published_time` 与 `datePublished` 一致为 02-06 13:00:25Z；后改页日期不是首发。原文 Takeaways 和 A New Approach 区分已有自家生成图标签，以及拟在三种产品中读取 C2PA/IPTC 标准信号、对受支持的外部图像显示标签；音视频仍不是同等的信号覆盖。这个边界才是公告增量，不是识别所有生成内容，也无覆盖率、误报、运行成本或实际 rollout 的对照（Not Disclosed）。不把标签当真实性、授权/权属，也不把未识别当反证；Ch72 已承载此判断。只采用防御性归属与发布限制。

### [Acoustic Token Distribution Similarity v1](https://arxiv.org/abs/2402.02302v1)

C946。[§3–4](https://arxiv.org/html/2402.02302v1#S3)在 wav2vec 2.0 XLSR-128 继续预训练时，先把无转录语音离散成声学单位，用序列分布距离比较目标与供体，再在同一 1h 有转录 Punjabi 上微调。[表 1](https://arxiv.org/html/2402.02302v1#S3.T1) 70h Punjabi 的 WER 为 22.2%，10h Punjabi + 60h Hindi 中位数 23.5%（不是导言单一 23.2%），同总时长换 Bengali 为 25.2%，仅 10h Punjabi 为 25.0%。样本限高质量、域匹配朗读语音和单语种 donor；声学 tokenizer、分布估计、各组继续预训练都计费，不从同语系、语料小时或四个受测目标推通用配比。02-06 公告联合界见同日记录；[SIGTYP 正本](https://aclanthology.org/2024.sigtyp-1.13/)为 03 月，不视为此前已公开。

### [On Least Squares Estimation in Softmax Gating Mixture of Experts v1](https://arxiv.org/abs/2402.02952v1)

C977。[确版 PDF](https://arxiv.org/pdf/2402.02952v1)首面确认 v1 题名与日期；[同版 §2–4／表 1](https://arxiv.org/html/2402.02952v1#S1.T1)区分回归函数在 `L2` 的总体预测误差与专家参数/函数能否辨认。i.i.d.、固定参数维、紧参数空间、有界输入与专家假设下，强可识别使相关导数项线性独立；略去 log 因子，一真专家匹配单个拟合分量时速率为 `n^-1/2`，匹配多个时为 `n^-1/4`。多项式部分对线性专家给慢速的 minimax 下界反侧，不能把它写成全部多项式实现统一速率、求解器运行时间或已训练 LLM 经验。密集确定性回归的门控、损失及模型假设不对应稀疏 Top-k、热点或通信容量，不改 Ch21。

### [Word Sensitivity of Attention Layers v1](https://arxiv.org/abs/2402.02969v1)

C979。[§4–5 定理 1–3](https://arxiv.org/html/2402.02969v1#S4)在特征维数、深度和输入尺度假设下，对单位置有界变化，随机特征的归一化灵敏度随上下文长度下降；随机 Attention 在 `d / log^4(d) = Ω(n)` 等条件下存在常量级变化。这是存在性，不是每个真实词变更都会被读到。[图 4](https://arxiv.org/html/2402.02969v1#S6.F4)用 BERT-Base 的 768 维表示、40/120 个位置与随机特征读出做受控仿真，并非微调 BERT 整模或上下文检索基准；实际使用仍需位置、precision/成本和任务级读取实测。不从单层随机图批准长文本的普遍语义保真。

### [UniAP v2](https://arxiv.org/abs/2307.16375v2)

R1170。[v1 附录 D](https://arxiv.org/html/2307.16375v1#A4)已经有两级 PP、每阶段前 12 层组间 DP、末 4 层 FSDP、各小组内 TP。仅 [v2 附录 E](https://arxiv.org/html/2307.16375v2#A5)新报 BERT-Huge-32，mini-batch 16、双节点各 4 张 TITAN Xp 12GB、10Gbps 的作者 MFU：UniAP/Galvatron/Alpa 23.6/13.7/19.6%。该对照支持此拓扑上的方案差异，不隔离各并行分量、搜索支出、收敛时间或其他软件/网络配置。Ch36 已给跨慢链路的通信频率和局部显存约束，无新增通用默认。

### [Beyond Training Objectives v3](https://arxiv.org/abs/2310.08164v3)

R1256。[v2](https://arxiv.org/html/2310.08164v2)有稀疏字典及奖励重建；[v3 §4.4、表 5](https://arxiv.org/html/2310.08164v3#S5.T5)新增在起源层消融被判断为与奖励相关的特征。作者使用 30 token 前缀的 1,000 个补全在 sentiment reward 上比较：Pythia-70m 2.07→1.96，160m 1.95→1.69，GPT-Neo-125m 维持 1.43。因变量是指定 reward 而非一般对齐或帮助度；特征候选受字典、样本、解释模型影响，单组消融没有排除通用能力受损或其他中介。训练字典、解释与另采样成本不省；不采用整套归因保证。

### [HexGen v2](https://arxiv.org/abs/2311.11514v2)

R1311。[v1 §4–5](https://arxiv.org/html/2311.11514v1#S4)已有非对称切分和原 SLO 对照；[v2 §3.1／图 1](https://arxiv.org/html/2311.11514v2#S3.F1)新增 Llama-2-70B、128 输入/64 输出，4×A6000-48G、2×A5000-24G、2×A4000-16G 的三实例算例。等分纯 TP/PP 在较小卡 OOM，不作为有时延的对照；可行的 8 段 PP 有单请求串行代价，另一可行的 2 段方案有跨机 TP 代价；每机一段的非对称 48/20/12 层、TP 4/2/2 与两种可行对照的作者倍率是 2×、19×（原文没有证明普遍比例）。权重和 KV 容量、网络、热身/测时及并发各自验收，不把单请求倍率加到 v1 SLO。Ch56 已要求先过显存和链路可行性，再验实际吞吐。

### [Model Editing Can Hurt General Abilities v2](https://arxiv.org/abs/2401.04700v2)

R1374。v1 已检验编辑累计、次序与 batch 对旧底座的差别；[v2 图 3–6](https://arxiv.org/html/2401.04700v2#S5.F3)加 LLaMA-2-7B 支持跨底座核 collateral：作者报 KN 在 LLaMA-2 两次编辑后，所选一般能力任务接近零；其他编辑方法、批大小与任务的变化并不一致。这一反侧不能代目标编辑命中，也不证明普遍不可编辑；应以同编辑量、相同底座的未编辑基线和 control tasks 独立验收，保留可回滚版本。只记录评价边界，不采用编辑操作细节；Ch66 已给目标效果和未目标能力各自分母。

### [LoMA v2](https://arxiv.org/abs/2401.09486v2)

R1391。[v2 图 2](https://arxiv.org/html/2401.09486v2#S2.F2)新展示单步时延随 KV 长度的关系，有 16 token 输入、缓存 0→240 几乎不变的短区间反侧；这是单步而非长请求流水线。[v2 表 1](https://arxiv.org/html/2401.09486v2#S4.T1)是计算/缓存的模型量，缓存列原表为 -200/-400/-800%，不照抄为物理显存减少百分比。对照 [v1 表 1](https://arxiv.org/html/2401.09486v1#S4.T1) 与 [v2 表 2](https://arxiv.org/html/2401.09486v2#S5.T2)，GSM8K 整区复述 35.30–71.56%、逐 token 99.38–99.84% 不变；不是逐序列无损。训练生成/复述目标、压缩和短区间读写都需计价，不能用模型量加上旧保真结果证明同质量净收益。

### [Lumiere v2](https://arxiv.org/abs/2401.12945v2)

R1405。[v2 附录 B／图 12–13](https://arxiv.org/html/2401.12945v2#A2)才给近恒等的时间降/升采样初始化对标准随机初始化的 UCF101 loss 对照，残差分支的零初始化并不能抵消所有时间压缩；等于早期固定间隔部分帧，不是整视频同一个 T2I 输出。[附录 C／图 14](https://arxiv.org/html/2401.12945v2#A3.F14)增补相邻 SSR 时间窗 2 帧重叠与不重叠的视觉切片及边界邻帧平方差；在该示例中接缝变少，不是对所有动态的用户偏好统计。重复窗 denoise、融合和训练初始化都付费，§3 的既有 STUnet/SSR 设计不重算增量。

### [MoE-LLaVA v2](https://arxiv.org/abs/2401.15947v2)

R1428。[v2 附录 B.2／表 11](https://arxiv.org/html/2401.15947v2#A2.T11)在相同 2.7B×4 Top2、384 分辨率，训练 capacity 1.0→1.5，作者列的指标均值 65.8→66.7，GQA 62.7→62.6；336 分辨率 MMB 65.5→65.2。仅比较同配置行；有些题集与训练数据重叠。作者说明拥塞超容量可丢 token，表不定量证明实际 drop 比率、dispatch 通信、端到端吞吐或上线 token 策略。v1 的三阶段 MoE-Tuning 已有；Ch21 已要求按热点和 overflow 的代价权衡，而非无条件增容量。

## 5. 缺口与下一步

以下为**本窗终态保留项**，不支持正面证据、Books 或无遗漏断言。各来源的查询范围、已恢复原件和停点见 [来源记录](../_sources/daily-20240207/DISCOVERY.md#接手续跑与来源停点)；旧交接状态以本日报为准。
- **N122 BlackMamba，旧全文版本时间缺口：** [02-06 CS 原榜 #122](https://web.archive.org/web/20240206050353id_/https://arxiv.org/list/cs/new#item122)只确定 [arXiv v1](https://arxiv.org/abs/2402.01771v1) 的公告日。[作者 HF 固定 README](https://huggingface.co/Zyphra/BlackMamba-1.5B/blob/36c5eb1dc0fd52dbf8bc43ce8203420c511d54e3/README.md)的 [提交记录](https://huggingface.co/api/models/Zyphra/BlackMamba-1.5B/commits/main)标 `2024-02-03T01:01:38Z`，已明确写 Mamba + Switch，并链接[历史论文页](https://www.zyphra.com/blackmamba)。当前可取的[厂商 PDF](https://static1.squarespace.com/static/658ded386c43c219ee47caba/t/65bd73200920d050ccbac40c/1706914594353/blackMamba.pdf#page=6)与 [arXiv v1 PDF](https://arxiv.org/pdf/2402.01771v1#page=6)的第 6 页表 II 同含 BlackMamba/Mamba 活跃参数 342M/343M、均值 0.439/0.417、OpenBookQA 0.196/0.198，训练 FLOPs 列同为 6.4e20/8.0e20。这只能确认当前两件原文的结果重合；旧官网 URL 无可定位的窗前回放，资产 URL 数字不证放出日，固定 README 也不证明那时可访问的全文逐字相同。因此仅保留时间缺口，不计当窗技术增量、评分或 Books。只在取得可定日且可比较的同期旧版公开回执，或核实真正本窗新增的实验后重开本项；不回填其他日报。
- **其余具名日期边界：** OpenMoE 有作者 01 月早发自述/报告，缺可定日同核心原文；其 commits API 403，不重试。N476 的 ICLR 对象跳验证页，不绕行，等待可合法获得的同期作者全文或带日期版本历史。Self-Discover 的 [02-07 原榜 #136](https://web.archive.org/web/20240207060336id_/https://arxiv.org/list/cs/new#item136)已实见，不以 02-06 引用目录当全文；仅补到当窗独立正文才重开。
- **具名外部与机构缺口：** OpenAI C2PA 已恢复旧 Help 正文；首存档和官方帖标识时间都在北京时间次日，不能反证更早 Web/API rollout。只有带原始日期的当窗官方发布/更新原件能重开，不凭 `Updated today` 或社区引述切日。DeepSeek/Z.ai/ERNIE 的 403 不重试，其他目录缺失按 §2 相应官方入口定点恢复。外部保留不计候选、正面证据、Books 或无遗漏声明。
- **范围限制：** 混元保持用户暂停；仅在明确恢复授权时重开。

## 6. 复核

复核者：主会话（非本日报作者）
结论：通过

独立复算当窗原榜三段和 1,482 个唯一编号，检查 §2 的实际机构入口、停止条件和差额；Meta 原公告只证计划，OpenAI C2PA 界外证据及缺失机构目录未当成无发布。按首批、补充两批及末批对齐 §3/§4 的 45 个家族，复用未变的局部回执；核三项 Cross 的原主类时间上界、GenRT 的会议正本对照、七项重要修订的旧版/新版差额和 Books 判定。本轮修正 C-RAG 的图表锚点和实验解释，将 BlackMamba 的早稿时间冲突留在 §5，对已整合的 Ch25、Ch45 独立检查新增文字和真实相邻段。

抽检了两类综述 N114/N376、范围与跨类 N374/N510、C943/C945/C985、日期保留 N98/N476，以及版本排除 R1117/R1294/R1333/R1464；这些复查限于原题摘或有纠错意义的指定对照，不代表逐篇排查整个原榜。V3 校验及新增证据位置检查通过；没有运行或复现论文实验。
