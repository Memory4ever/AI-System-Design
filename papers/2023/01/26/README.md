# Daily Research — 2023-01-26

**规范：** V3
**窗口：** 2023-01-25 ～ 2023-01-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:04:55+08:00

## 1. 结论

反向梯度压缩要先找出流水线排空时真正露出的通信，再查跨微批残差能否被正确消费。Ch36 补入这一边界。CS 公告宽表 395 项，按主题筛选并核机构两篇文章后确认 12 个家族，1 项深入并整合、11 项标准审阅仅报告。数字为原稿离线结果，非服务并发或 SLO；机构覆盖和早稿归属限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 全响应 1492 条按 pubDate 转北京时间取本窗；无匹配条目 | 已检查 | 仅公开流 |
| SRC-ANTHROPIC | Research、News 首屏与 sitemap 对齐发布字段，按本窗找模型及对齐；同期目录存档未命中 | 受阻 | 无逐日完整目录 |
| SRC-GOOGLE-AI | [Research Atom](https://blog.research.google/feeds/posts/default?published-min=2022-12-30T16:00:00Z&published-max=2023-01-30T16:00:00Z&max-results=100) 4/4 按 published 转北京时间，Responsible AI 年度回顾与临床缩写应用，非新的模型机制；[DeepMind 存档](https://web.archive.org/web/20230124223413id_/https://www.deepmind.com/blog) 首项为上年 12 月；[Pubs](https://web.archive.org/web/20230130172022id_/https://research.google/pubs/) 为动态目录 | 受阻 | 博客以外未恢复逐日论文索引 |
| SRC-META-AI | Research、Blog 与 [同期出版目录](https://web.archive.org/web/20230114115637id_/https://research.facebook.com/publications/)、[月底快照](https://web.archive.org/web/20230131082620id_/https://research.facebook.com/publications/) 首屏按日核对；未定位当日主线发布 | 受阻 | 出版日非首次公开，目录不全 |
| SRC-QWEN | 官方站与 [Qwen 仓库](https://github.com/QwenLM/Qwen)；该模型公开仓始于 2023-08 | 不适用 | 不覆盖阿里其他研究 |
| SRC-DEEPSEEK | 官网及 [DeepSeek-LLM](https://github.com/deepseek-ai/DeepSeek-LLM) 公开仓始于 2023-11 | 不适用 | 限该系列 |
| SRC-MOONSHOT | 平台 Blog 与 MoonshotAI 公开项目页按长上下文与推理核日，博客可见日期始于 2024 年，未取到同期快照 | 受阻 | 无本窗原目录 |
| SRC-TENCENT-HUNYUAN | 依用户暂停设置未访问，不以镜像绕过 | 受阻 | 暂停 |
| SRC-ZAI | 智谱 Research 首查，交叉 zai-org、发行说明与 [GLM-130B 时间线](https://github.com/zai-org/GLM-130B)；未定位同日模型事件 | 受阻 | 研究页未回溯至完整日表 |
| SRC-BYTEDANCE-SEED | Research、论文目录与项目页查模型与训练；[团队介绍](https://seed.bytedance.com/en/)仅给成立年份，未取得同期目录 | 受阻 | 无法仅据年份判断当日 |
| SRC-BAIDU-ERNIE | 博客及 [ERNIE](https://github.com/PaddlePaddle/ERNIE) 公开时间线核文心模型训练；历史提交区间 API 返回 403 | 受阻 | 无逐日变更索引 |
| SRC-XIAOMI-MIMO | 官网及 [MiMo 公开仓](https://github.com/XiaomiMiMo/MiMo) 始于 2025-04 | 不适用 | 限 MiMo 系列 |
| SRC-MINIMAX | 中英文博客、MiniMax-AI 与 Agent Tech Blog 当前可见条目按日期查语言、多模态、Agent；未能追至同期，存档无日表 | 受阻 | 历史索引缺失 |
| SRC-ARXIV | [官方 CS 公告](https://web.archive.org/web/20230125090243id_/https://arxiv.org/list/cs/new) 新稿 220、交叉 43、替换 132，十二类按主题及相关标题补筛至 395/395。交叉 #221 与替换 #290 同为 2201.11620，合计 394 个不同 ID，见[筛选](../_sources/daily-20230126/SCREEN.md) | 已检查 | 限清单主题 |
| SRC-OPENREVIEW | 按需核五份早稿。已从公开索引回到 VAR++ 和 ActiveLR 的 OpenReview 原文，比对方法和实验，见 §5 | 受阻 | 论坛验证页及接口 403，未取得带公开日期的版本史 |
| 表外：[ICLR](https://iclr.cc/Conferences/2023/CallForPapers) | 核 2023 目录、发布规则及[公开讨论期](https://iclr.cc/Conferences/2023/AuthorGuide) | 已检查 | 可判同核心在审稿早于本窗，不能推出精确首日 |
| 表外：[TMLR 公告](https://groups.google.com/g/tmlr-announce-weekly/c/mqYo9Q-o1-A) | 09770 同题同摘要已在 1 月 1 日摘要中出现 | 已检查 | 早于窗口，非首次日证明 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Injecting the BM25 Score as Text Improves BERT-Based Re-rankers](https://arxiv.org/html/2301.09728v1) | 2023-01-25 | 词面分数与重排分数插值不稳，把首阶段分数写进输入供联合读取；2 + 1 + 2 = 5 | 标准完成 | 仅报告：仅在固定检索候选与归一化协议下验证 |
| [Can Very Large Pretrained Language Models Learn Storytelling With A Few Examples?](https://arxiv.org/html/2301.09790v1) | 2023-01-25 | 小样本故事听起来连贯不代表原创，分开验人评与可追溯内容；2 + 1 + 2 = 5 | 标准完成 | 仅报告：网络匹配不说明训练集归属 |
| [A Stability Analysis of Fine-Tuning a Pre-Trained Model](https://arxiv.org/html/2301.09820v1) | 2023-01-25 | 固定表示后参数方向会随样本改变，多头平均对准波动而非只追均分；2 + 1 + 2 = 5 | 标准完成 | 仅报告：线性可分及固定特征条件不能扩展到全模型 |
| [Optimus-CC: Efficient Large NLP Model Training with 3D Parallelism Aware Communication Compression](https://arxiv.org/html/2301.09830v1) | 2023-01-25 | 稳态可重叠时只压流水排空的反向消息，跨微批偿还残差要重验更新；2 + 3 + 2 = 7 | 深入完成 | 整合：TRAIN-DISTRIBUTED-TRAINING [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) 「通信压缩」排空反传与残差边界 |
| [Opportunities and Challenges in Neural Dialog Tutoring](https://arxiv.org/html/2301.09919v1) | 2023-01-25 | 受限对话的自动分数不能代表多轮辅导的理解准确性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局限于两套对话语料和小规模专家复测 |
| [Membership Inference of Diffusion Models](https://arxiv.org/html/2301.09956v1) | 2023-01-25 | 生成模型的隐私评估需同时报告训练保护预算与输出可用性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定小数据配置不能提供通用安全保证 |
| [Open-World Multi-Task Control Through Goal-Aware Representation Learning and Adaptive Horizon Prediction](https://arxiv.org/html/2301.10034v1) | 2023-01-25 | 同一观察可对应多个目标，把预计完成步数也作为策略条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：目标集合和仿真环境限制外推 |
| [Model soups to increase inference without increasing compute time](https://arxiv.org/html/2301.10092v1) | 2023-01-25 | 权重平均会失败，需把保留最佳单模型作为显式对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不同初始化和训练路径未被隔离 |
| [Story Shaping: Teaching Agents Human-like Behavior with Stories](https://arxiv.org/html/2301.10107v1) | 2023-01-25 | 任务完成不约束实现过程，用示范与观察的关系图相似性塑造行为；2 + 1 + 2 = 5 | 标准完成 | 仅报告：故事和抽取器只覆盖特定文字环境 |
| [Minimal Value-Equivalent Partial Models for Scalable and Robust Planning in Lifelong Reinforcement Learning](https://arxiv.org/html/2301.10119v1) | 2023-01-25 | 规划模型可按能否保留最优决策筛状态，而非拟合完整环境；2 + 1 + 2 = 5 | 标准完成 | 仅报告：先要知道哪些特征足够，不能承诺自动识别 |
| [A Watermark for Large Language Models](https://arxiv.org/html/2301.10226v1) | 2023-01-25 | 生成侧加统计标记后，检测阈值要与长度和文本质量一起校准；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限生成分布与有限对照不足以认证作者身份 |
| [Optimizing the Noise in Self-Supervised Learning: from Importance Sampling to Noise-Contrastive Estimation](https://arxiv.org/html/2301.09696v1) | 2023-01-25 | 对比估计的最优负样本分布要看归一化常数是否是唯一未知量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：估计准则与可采样性限制推广 |

## 4. 证据与知识整合

### [Injecting the BM25 Score as Text Improves BERT-Based Re-rankers](https://arxiv.org/html/2301.09728v1)

v1 图 2、表 1–3：将全局 Min-Max 归一后的 BM25 分数转成整数文本，随查询和段落送入交叉编码器。MS MARCO 开发集 BERT-Base 的 MRR@10 由 0.342 到 0.364，调权插值为 0.290。需统一首阶段分值尺度、占用额外输入并重新微调，不说明下游回答更好。

### [Can Very Large Pretrained Language Models Learn Storytelling With A Few Examples?](https://arxiv.org/html/2301.09790v1)

v1 表 4–5、§6：GPT-3 在多项人评中胜出，但 CNN 样本短于部分对照。去掉提示后 iThenticate 相似度 14%，另随机抽 10 篇检索实体和情节，7 篇能找到对应真实新闻。人工核对成本高，样本很小；真实事件重合与记忆训练文本无法据此区分。

### [A Stability Analysis of Fine-Tuning a Pre-Trained Model](https://arxiv.org/html/2301.09820v1)

v1 定理 2.4、推论 3.1、§4.2.2：线性可分、冻结编码器等假设下分析方向差，多头均值界的一项随头数平方根倒数下降。若干 GLUE 任务把头数从 1 扩到 200 时标准差总体下降。训练要额外维护分类头；测试可合并线性权重，经验波动不是理论扰动界的直接测量。

### [Optimus-CC: Efficient Large NLP Model Training with 3D Parallelism Aware Communication Compression](https://arxiv.org/html/2301.09830v1)

v1 §5、§8：在 Megatron-LM 阶段间用低秩因子传激活梯度，图 5–6 只对排空暴露段付有损代价，前提是其他传输能被计算覆盖。误差缓存在发送侧，下一微批再加回；不同于已有的 DP 参数梯度选秩。简化线性分析忽略偏置和激活函数；图 11 均值及余弦近零不证明独立，末微批残差去向的文字也不够确定，不能推出无偏、跨步精确续接或逐样本等价。

表 1–4、图 12：128 张 A100、跨机 200Gbps、TP8/DP4/PP4、微批 8/总批 512，23 万步 GPT-8.3B 的验证困惑度，基线与仅压反传都为 8.10，叠加嵌入同步与选择性 DP 压缩则为 8.20。GPT-2.5B 使用延迟残差后 WinoGrande 准确率从不补偿的 59.75% 回到 60.62%，仍低于 62.19% 基线。去掉排空限制和改压前向均有发散报告，且须另存因子与残差；不把组合收益归给单一策略。Ch36「通信压缩」据此补入两微批线性层的梯度差与回退条件。

### [Opportunities and Challenges in Neural Dialog Tutoring](https://arxiv.org/html/2301.09919v1)

v1 表 1、图 4、表 8：概念有限的 CIMA 指标较高，开放程度更高的 TSCC 更难，且长度惩罚影响自动对照。专家修改的 20 段交互中 45% 出现解答判错等理解问题，参考回答教学机会评分也偏低。逐轮人工核验有成本，不从异构语料推断因果或实际教学效果。

### [Membership Inference of Diffusion Models](https://arxiv.org/html/2301.09956v1)

v1 图 8 及训练集规模对照：在 1000 张 FFHQ 的 DDPM 上，作者以 DP-SGD 限制单样本影响，报告 ε=19.62、δ=0.0005，成员可区分性下降，但 FID 为 393.94，非私有同规模为 57.88。训练配置不完全相同，不能把差距全归于保护机制；实测风险变小不等于零，也不能代替部署时的隐私核算。

### [Open-World Multi-Task Control Through Goal-Aware Representation Learning and Adaptive Horizon Prediction](https://arxiv.org/html/2301.10034v1)

v1 图 3、表 2、图 5：用目标调制视觉表示，从联合特征预测剩余步数，并与特征一起驱动动作。Plains 多目标中去掉目标敏感骨干后各组成功率下降；Flat 每目标 200 次的对照又显示时域偏置设置会影响结果。额外监督和预测头有代价，不能把全部改善归给时域估计。

### [Model soups to increase inference without increasing compute time](https://arxiv.org/html/2301.10092v1)

v1 §3、表 1–2：CIFAR-100 上 ViT 选择性平均可从最佳单体 50.3% 达 52.1%，均匀平均仅 32.22%。ResNet 和 EfficientNet 均匀平均约为随机猜测，贪心法保留了单个模型。要承担多次训练和子集筛选的成本；不能把差异解释为某类骨干天然不可合并。

### [Story Shaping: Teaching Agents Human-like Behavior with Stories](https://arxiv.org/html/2301.10107v1)

v1 图 2、表 2–3：从示范故事和当前状态抽关系图，按相似度给内在奖励。20 次独立运行的购物任务里，两组均全胜，引导后常识分从 0.90 到 3.70，但平均步数由 6.30 增至 12.35。图抽取和更长轨迹都付费，代理分变高不等于偏好普遍满足。

### [Minimal Value-Equivalent Partial Models for Scalable and Robust Planning in Lifelong Reinforcement Learning](https://arxiv.org/html/2301.10119v1)

v1 §4、图 3：限定任务相关特征、能保留最优策略价值时，减小特征空间可降低表格值迭代代价。Stoch-SW 对每个特征动作对固定采样数，最小价值等价模型规划损失较小；图 3a 价值损失仅单次，3b 平均 50 次。缩小空间也改变总样本量，遗漏关键变量时不再适用。

### [A Watermark for Large Language Models](https://arxiv.org/html/2301.10226v1)

v1 图 2–3、表 2：在 OPT-1.3B 与 C4 新闻类提示上以软偏置改变下一词分布，用约 500 段、每段 200±5 token 的样本测统计强度及困惑度。多项采样的一组 506 例中，检测阈值从 4 提到 5 时真阳性率由 0.767 降为 0.504。更强信号还可能损伤文本；有限样本未见误报并非总体误报率为零。

### [Optimizing the Noise in Self-Supervised Learning: from Importance Sampling to Noise-Contrastive Estimation](https://arxiv.org/html/2301.09696v1)

v1 §3.3 表 3、§4.1、图 2：与[前作](https://arxiv.org/html/2203.01110v1#S1)直接假设已归一化不同，本稿连到重要性采样；仅估归一化常数时，噪声匹配数据可最优。联合估计能量参数时，在噪声数据比趋于无穷的极限下需按参数敏感度重加权。反向极限作者标为猜想；实际分布难知、采样有成本，不能改写一般对比预训练配方。

## 5. 缺口与下一步

终态保留项：§2 中 Anthropic、Google、Meta、Moonshot、智谱、Seed、文心、MiniMax 的入口只支持所列可见范围。当前目录、同期存档或官方变更接口未能还原完整当日发布，无法据此排除遗漏；若取得任一对应日期的官方目录、公告或带日期的原稿，只定点重开该源和关联判断。腾讯混元仅待用户解除暂停后再查当日研究列表。上述限制不用于正面证据、Books 或无遗漏断言。

日期保留（ActiveLR）：[OpenReview 稿](https://openreview.net/pdf?id=nlmkHOUP2Z)与 [2301.10133v1](https://arxiv.org/pdf/2301.10133v1) 的三位作者一致，题尾从一稿的 Values 变为另一稿的 Initialization。两稿都以相邻 epoch 的累计梯度是否变号来调整各参数步长。版权年份不能证明公开日。两稿的语言建模对照也不能合并：前者图 8 用 WikiText-103，后者图 6 用 GPT-2 和 WikiText-2，两处文字均称按**最高**验证困惑度选轮次。不能自行改为最低，也不能据此断言换优化器后更稳。待取得[论坛](https://openreview.net/forum?id=nlmkHOUP2Z)公开版本史或带发布日期的作者稿，再核首发与新增对照的归属。若要采用困惑度结论，还须有选轮记录或作者勘误。当前不计候选，不作正面证据或 Books 依据。

窗外路由（VAR++）：[ICLR 2023 在审稿](https://openreview.net/pdf?id=HumfPzF2yeI)与 [2301.09749v1 表 4](https://arxiv.org/html/2301.09749v1#S4.T4) 的视听奖励方法及新场景对照一致。iTHOR 226–230 在新增标签数为 0 和 2400 时，四种方法的八个读数逐项相同。结合 2022-11-18 截止的公开讨论，可排除该机制在本窗首发。未见本次公告另有改变判断的修订，不凭投稿日推算首公开日。

窗外路由：[序列编辑](https://openreview.net/forum?id=4oYUGeGBPm)、[控制预训练](https://openreview.net/forum?id=9piH3Hg8QEf)、[非均匀量化](https://openreview.net/forum?id=s1KljJpAukm) 的 ICLR 日程指向更早公开，[示范改写](https://openreview.net/forum?id=Q8hH7CrSFP) 已有更早 TMLR 公告。以上日期线索均不计本日候选和 Books。取得带日期的公开版本史或作者原稿后，只恢复对应家族的首次公开日与该版贡献。

## 6. 复核

复核者：主协调者（非作者）

结论：通过

核对公告各栏、机构来源与早稿路由，逐项检查 12 个家族的准入、证据边界和 Books 决定。抽核 09809、10095，复查 09956、10226 的隐私与误报边界、撤回信号与修订说明；对读 09830v1 和 Ch36 实际段落，确认区分两种梯度并保留微批反例。未逐项复读宽表或复现实验。 V3 单份校验通过。

补核（2026-12-27T22:37:54+08:00）：late_audit 核对公告中重复出现的 ID、VAR++ 两稿表 4 和 ICLR 公开讨论期，确认 VAR++ 在窗前已公开。ActiveLR 的两版选轮疑点及日期限制保留。原 12 项候选与 Books 处置不变。独立复核和 V3 校验通过。
