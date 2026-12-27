# Daily Research — 2023-07-15

**规范：** V3
**窗口：** 2023-07-14 ～ 2023-07-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-22T11:37:54+08:00

## 1. 结论

本窗 13 个候选家族已通过独立复核。原 arXiv 12 项保留既有日期；补入依据 07-14 窗内共同作者公开帖的 CM3leon，不用后到 arXiv 版替代 Meta 的论文。Books 4 项已有覆盖、7 项仅报告；另外两项写入 Ch28 的按预算训练对照和 Ch66 的固定前缀事实判别，实际写后均通过。394 个 arXiv 榜面条目只作主题筛选，未恢复的机构历史目录见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [窗内 Research 存档](https://web.archive.org/web/20230714043541id_/https://openai.com/research)及 [RSS](https://openai.com/news/rss.xml)：解析至最早记录；2023 年七月六条，中间窗前 07-07、窗后 07-18 | 已检查 | 同期首页只为精选；结论限这两实际入口。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)精确窗无 CDX 命中；实取[当时官网首页](https://web.archive.org/web/20230714084520id_/https://www.anthropic.com/)，以较晚 News 列表定位 [07-11 Claude 2](https://www.anthropic.com/news/claude-2)及两份各自标 07-18 的研究原页（[Measuring](https://www.anthropic.com/research/measuring-faithfulness-in-chain-of-thought-reasoning)、[Decomposition](https://www.anthropic.com/research/question-decomposition-improves-the-faithfulness-of-model-generated-reasoning)） | 已检查 | 回放的是当时首页；结论限实取入口，不把较晚 News 解释为同期研究全集。 |
| SRC-GOOGLE-AI | [Google Research Blog 七月筛选](https://research.google/blog/2023/07/)两次同九篇；[Symbol tuning](https://research.google/blog/symbol-tuning-improves-in-context-learning-in-language-models/)（07-13 日签）有五月[作者稿](https://arxiv.org/abs/2305.08298)，[ACL 导读](https://research.google/blog/google-at-acl-2023/)标 07-10；[DeepMind News](https://deepmind.google/news/)的 5 张 2023 年 07 月卡见 Discovery | 受阻 | Google Research 与 DeepMind 的 Publications 精确窗 CDX 均无可用正文；实际新闻范围无本窗相关新增，不能替代同期论文目录。 |
| SRC-META-AI | FAIR 与 Meta Research 历史截面中可识别的 6+6 张卡已对照作者/出版时间；[CM3leon 共同作者发布帖](https://x.com/ArmenAgha/status/1679864115425345536)在 07-14 22:43 北京时间公开论文入口，同日档案所指资产见 [Discovery](../_sources/daily-20230715/DISCOVERY.md#作者续审与来源收口) | 已检查 | 论文发布事件已落窗；官号转载和回放时间不裁定博客首发时刻，滚动卡片不是完整历史目录。 |
| SRC-QWEN | [Qwen 官网](https://qwenlm.github.io/)精确窗 CDX 无命中；[Qwen](https://github.com/QwenLM/Qwen)与[Qwen-VL](https://github.com/QwenLM/Qwen-VL)的 `main` 本窗官方历史无提交组；前者作者 README 把开源 7B 两种权重与 technical memo 记在 08-03 | 受阻 | 两分支和后期发布不能替代同期官网，也不否认早期产品存在。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)精确窗 CDX 无命中；[Coder](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder)与 [LLM](https://api.github.com/repos/deepseek-ai/DeepSeek-LLM)原仓创建于 10-20 和 11-29；现行官方发布索引为回顾性 | 受阻 | 原仓本身不覆盖七月，未取得同期官方技术目录；不把建仓日当模型发布日，也不据此否定机构同期事件。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)实取 26 项、可见最早 2024-05-29；精确窗 CDX 无命中；MoonshotAI 两个项目分支实查无本窗提交组 | 受阻 | 仅有后期平台可见资料，不能拿它证明七月同期研究不存在。恢复需同期官方或有确定日期的作者原件。 |
| SRC-TENCENT-HUNYUAN | 按用户暂停该源，本次未访问 | 受阻 | 按授权隔离，不据此声明历史覆盖。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)本窗 CDX 无命中；实查 ChatGLM-6B 和 ChatGLM2-6B `main` 分别 2、5 条提交的 [exact diffs](../_sources/daily-20230715/DISCOVERY.md)，限文档、模型许可文字及演示素材，不是架构、训练或推理实现发布 | 受阻 | 未取得同期 Research 目录；该两分支不能代论文源，提交时间不证明公网首发。 |
| SRC-BYTEDANCE-SEED | [Public Papers](https://seed.bytedance.com/en/public_papers)精确窗 CDX 为空；实取官网客户端的 [2023 论文目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=10&order_desc=true) 10+1 到停止，Blog 对应返回 0；目录记录无本窗日期 | 已检查 | 仅现行有年筛选的站点记录，中文请求 0 不作为同期完备性；目录日期不取代作者首发。 |
| SRC-BAIDU-ERNIE | [ERNIE 主仓](https://github.com/PaddlePaddle/ERNIE) `main` 本窗无提交组；[百度二季度公告](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-second-quarter-2023-results)把 3.5 发布归在五月、七月另列第三方测评；[旧模型目录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u)的 Lite 记录有 07-04 与 07-25 | 受阻 | 现行中文技术博客路径只取得后期页面，需同期存档或有日期的技术作者稿。 |
| SRC-XIAOMI-MIMO | [MiMo 初代作者仓](https://github.com/XiaomiMiMo/MiMo)及[小米发布纪要](https://ir.mi.com/system/files-encrypted/nasdaq_kms/assets/2025/08/19/5-36-23/25Q2%20AC_ENG.pdf#page=3)指向 2025 年的模型系列 | 不适用 | 不将后期 MiMo 当作 2023 年来源。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)可见首片和[中文重定向 Blog](https://www.minimaxi.com/blog)均为后期；[Agent Tech Blog](https://agent.minimax.io/docs/techblog)为 2026 年切片；[MiniMax-01](https://github.com/MiniMax-AI/MiniMax-01)分支本窗无提交组 | 受阻 | 上述入口均未恢复同期目录或原发布正文，不以较晚来源推断零命中。 |
| SRC-ARXIV | [窗内原榜](https://web.archive.org/web/20230714153253id_/http://arxiv.org/list/cs/new)三段止于 225/264/394；主题查询、DataCite 单页补集与 IR/MA/OS/PF 的 13 锚有界补检见 [Discovery](../_sources/daily-20230715/DISCOVERY.md)及 §6；6 个具名替换核异同，仅 #315 作为重要修订 | 已检查 | 无具名未决项；仅所记主题与版本切片，不声明 394 条经逐篇审阅。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [No Train No Gain](https://arxiv.org/abs/2307.06440v1) | 2023-07-14 | 以校准的参考步时和完整衰减日程复检效率改造；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 Adaptive Depth](../../../../books/part-04-training-system/28-pretraining.md#adaptive-depth计算量也可以成为训练出的状态) 的按期限比较，实际写后复核通过。 |
| [In-context Autoencoder](https://arxiv.org/abs/2307.06945v1) | 2023-07-14 | 编码器将一段上下文写入连续记忆槽，冻结消费者据此重建或续写；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md) 的 C3 两模型交接与重建/任务分验；冻结同底座读端是本例边界。 |
| [Generating Benchmarks for Factuality Evaluation of Language Models](https://arxiv.org/abs/2307.06908v1) | 2023-07-14 | 固定上下文并构造事实错误的后续文本，按相对概率评测事实性而非一般语言流畅度；2 + 2 + 2 = 6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 固定前缀对照](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先区分保义变体与普通调用噪声)，实际写后复核通过。 |
| [InternVid](https://arxiv.org/abs/2307.06942v1) | 2023-07-14 | 把视频片段、派生描述及质量筛选接入视频文本对比训练；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md) 的 VideoCC 与时序角色验收；规模及选集比较仅作例证。 |
| [mBLIP](https://arxiv.org/abs/2307.06930v1) | 2023-07-14 | 复用已有视觉输入桥接到多语言语言消费者，并用翻译配对做适配；2 + 1 + 2 = 5 | 标准完成 | 仅报告：在 Ch23 的已知桥接/再适配原则上更换多语消费者，未给出独立于新语言模型、训练混合与翻译的普适选择界。 |
| [The Effectiveness of World Models for Continual Reinforcement Learning](https://arxiv.org/abs/2211.15944v2) | 2023-07-14 | v1→v2 增加 replay 保留人口与 batch 选样的独立对照；重要修订，不重复评分 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 有限 replay](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#continual-world-model-要逐组件审计-forgetting)。 |
| [Exploring the Integration of Large Language Models into Automatic Speech Recognition Systems](https://arxiv.org/abs/2307.06530v1) | 2023-07-14 | 仅凭 1-best 文本的生成式纠错在所测配置下反而增错，即使事后选样；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 的 DLM-ASR 实段区分多候选、独立声学分数与语言修正。 |
| [Unsupervised Calibration through Prior Adaptation](https://arxiv.org/abs/2307.06713v1) | 2023-07-14 | 用目标分布的未标注输入估计固定提示的类别偏置，分开显式类别先验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：封闭分类下两种数据权限的例证，不立通用标签先验/置信选择规则。 |
| [Animate-A-Story](https://arxiv.org/abs/2307.06940v1) | 2023-07-14 | 按片段检索视频，用逐帧估计深度作结构条件，与新外观提示分责；2 + 2 + 2 = 6 | 标准完成 | 仅报告：提供 Ch24 可对照的深度条件接口，局部结果不支持独立的长故事生成设计取舍。 |
| [Self-regulating Prompts: Foundational Model Adaptation without Forgetting](https://arxiv.org/abs/2307.06948v1) | 2023-07-14 | 以冻结模型输出为适配参照，再结合 prompt 轨迹聚合和文本模板多样性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：冻结参照与轨迹/模板的混合实验未建立新的通用适配选择界。 |
| [Embodied Lifelong Learning for Task and Motion Planning](https://arxiv.org/abs/2307.06870v1) | 2023-07-14 | 用可测局部几何给通用与专用提案选器提供可靠性代理，仍由独立规划器验候选；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟提案例证，不将局部代理升为通用路由或真实执行资格。 |
| [Personalization for BERT-based Discriminative Speech Recognition Rescoring](https://arxiv.org/abs/2307.06832v1) | 2023-07-14 | 在判别式二遍重打分中接入个人词表或提示，验证个性化与通用人群的代价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：内部英语人群结果保留为双人群回归的局部例证，不确立融合方式选择界。 |
| [CM3leon: Scaling Autoregressive Multi-Modal Models](https://ai.meta.com/research/publications/scaling-autoregressive-multi-modal-models-pretraining-and-instruction-tuning/) | 2023-07-14 | 在共享图文 AR 读写协议上分开检索预训、推理检索和多任务 SFT，明示模态内补全边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：独立读回接受受测配置的检索质量/成本和任务例证，不建立新的通用生成或数据规则。 |

## 4. 证据与知识整合

### [No Train No Gain](https://arxiv.org/abs/2307.06440v1)

v1 §2.1–3 用每个目标期限独立调整学习率日程，避免从更长日程的途中截断 baseline，再以各配置参考步时（1000 步均值）乘步数换算 RST。§3、§4.3、Fig.1、表 1–2、App.A.1 对照 16 层、120M 的 BERT-base-like（1536×128，RTX 3090 参考）和 T5v1.1-Base（输入 512、输出 114、batch 144，A100 参考、TF32），主试验为 C4。T5 SNI ROUGE-L 三 seed 在 6h 的 stacking/baseline 为 38.9±0.2/34.2±0.2，到 24h 为 38.9±0.2/39.5±0.1；24h stacking 的预训 loss 仍较低。App.A.1 有若干堆叠时刻对照，不代表预算、调参、运行硬件全部等价。原作者 repository 在 PDF 有链接，未验运行或复现。

**整合：** [`TRAIN-PRETRAINING`「Adaptive Depth」](../../../../books/part-04-training-system/28-pretraining.md#adaptive-depth计算量也可以成为训练出的状态) 在成长起点/扩容时刻段之后新增一段，区分按目标期限重调完整学习率日程、以各配置参考步时折算预算、在目标预算重新验下游质量与实际成本。保留 T5/C4 两期反转，不把短预算领先、低预训 loss 或 RST 当作更长预算的同质量墙钟加速。[非写作者已读回新增段及其直接两侧](../_sources/daily-20230715/FINAL_READBACK.md#实际写后通过)。

### [In-context Autoencoder](https://arxiv.org/abs/2307.06945v1)

v1 §2.1–3、图 3–5：LoRA 写端在原输入后附加记忆 token，连续槽交冻结的同底座 decoder；重建与续写预训，随后用 PLC 做指令适配。§3 表 1 的恢复是选例，文中的 EM 是正确前缀长度占比，不是整段 exact-match 比率。表 2 不同底座/训练的比较不是压缩增益；更贴近的表 3 以 PLC 适配的 LLaMA-7B 读原文作对照，同类 128 槽的判分 66.1% 平局，原文胜 26.0%、槽胜 7.9%。约 512/128 是输入槽位比，不等 HBM、TTFT、物理字节或无损。

**已有覆盖：** Ch22「将原文改为压缩表示」的 C3 实段已明确「causal encoder 读完整原文→尾部 learnable queries 的末层 hidden→连续 latent 给另一个 decoder」并独立验重建、任务、代价、保留原文回退。ICAE 的冻结同底座读端与重建/续写组合是具体训练配置，不改变该长期接口与验收，不重复写。

### [Generating Benchmarks for Factuality Evaluation of Language Models](https://arxiv.org/abs/2307.06908v1)

v1 §3/Eq.1–2：固定前缀，把真实延续与最小事实变体按每 token 对数似然比较；§3.3.1、表 2 的人工抽检是 Wiki 138、News 100 个样本，用来核构造文本是否错误、通顺且自洽，不是被评模型通过率。§4.1–2、§5.3、Fig.2/App.C：Wiki 困惑度来自 300 篇（约 367k tokens）切片，比较模型上下文上限 1024；GPT-J-6B/OPT-66B 的困惑度 7.4/7.6、FACTOR 53.5%/57.7%。§6、表 4 只在该预选模型对和 Wiki 样本上、从改动之前同位置开始生成并按对目标事实的真/假/中立人工标注；总体是按判别组占比加权的切片，不是自由生成的全域事实率或概率校准。

**整合：** [`PLATFORM-EVALUATION-SYSTEM`「先区分保义变体与普通调用噪声」](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先区分保义变体与普通调用噪声) 在同输入重复及保义变体段后、同题抽样段前新增固定前缀对照。先验负例的错误、语法与风格资格，再比较每 token 平均对数似然；另做不提供候选的自由生成回归。不用困惑度代替事实判别，也不把该判别率当作开放事实率。[非写作者已读回新增段及其直接两侧](../_sources/daily-20230715/FINAL_READBACK.md#实际写后通过)。

### [InternVid](https://arxiv.org/abs/2307.06942v1)

v1 §3.2、图 2 将 BLIP2 中心帧描述与 Tag2Text 抽帧后由 LLM 合并描述并列；表 1 区分 7.1M 视频、234M clips 与 760.3K 小时，自动描述不是真实事件标签。§4 的 ViCLIP 是消费者；§5.1.2 表 4–5 八帧抽样、分开微调/零样本检索，同一 ViCLIP 下 WebVid10M 在 MSVD 微调 v2t R@1 仍可领先原 InternVid-10M（81.2 vs 80.0），不从筛选变体的结果推出同一种人口选择一定有利，也不把编码器更换的收益归给某一过滤阶段。**已有覆盖：** Ch27「Quality filtering 在过滤什么」的 VideoCC 实段已在固定视频和抽样时替换 alt-text，明确分验素材量和标签、结算标注成本；长视频角色段另要求把动态事件和静态描述分开。本例的两路生产器、规模及选集是事实例证，不改上述决策。

### [mBLIP](https://arxiv.org/abs/2307.06930v1)

v1 §3、图 1：复用英语 BLIP-2 初始化的 32-query Q-Former，图像编码器及语言模型原权重冻结；不把多语指令送进旧 Q-Former，另训练语言端 LoRA 及视觉到语言的桥接。翻译到 95 种语言属于制备人口；表 1 的 XM3600 caption 分数超过零样本 PaLI-X 却落后于用该任务数据微调的 PaLI 系列，表 2 则是另一类问答和理解，表 3 的 instruction mix/纯 caption 是复合训练人口比较。自动翻译、切词与输出格式影响可比性，结果不能单归语言条件的路由。**仅报告：** Ch23「新传感器的初始化与采样接口」的 SEMI 实段从上游改 encoder 和 projector 初始化，使语言消费者适配下来；mBLIP 反过来复用上游视觉桥初始化、改下游多语消费者并引入 LoRA。选择依赖读端和训练人口，原论文没有隔离多语 prompt 旁路本身的收益或给出另一个长期验收原则。

### [The Effectiveness of World Models for Continual Reinforcement Learning](https://arxiv.org/abs/2211.15944v2)

[#315 v1](https://arxiv.org/pdf/2211.15944v1) 已有 DreamerV2、计划探索和有限环境连续训练；v2 §4/Fig.3–5、§5.2.1–5.3 增加真实 episode 的 buffer 准入与 batch 选样对照。四任务 Minihack 在固定 1M 容量下 FIFO 会丢前序任务数据；reservoir 保留更匀，但不按任务配额。50:50 是均匀抽样与偏向近期抽样各半，在四任务 Plan2Explore 支路可变差，不是新旧任务各半；八任务另用 2M 容量（Fig.5，部分变体五 seed），不混报收益。**已有覆盖：** [`MULTIMODAL-WORLD-MODELS` Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#continual-world-model-要逐组件审计-forgetting) 的「有限 replay」已分近期 FIFO/历史 reservoir 的人口、独立抽样与旧能力/新任务两侧验收。

### [Exploring the Integration of Large Language Models into Automatic Speech Recognition Systems](https://arxiv.org/abs/2307.06530v1)

#63 exact v1 §4.2 表 2–6 对英语 LibriSpeech clean/other 与中文 AISHELL-1。重试使用 GPT-3.5-turbo-16k-0613、指令 4 和 3-shot；表 6 以正确参考事后在每句五次采样中选最小 WER，Clean 仍为 15.90% 对原 ASR 3.35%。它是有限采样的 oracle 诊断，不是线上算法、模型能力上限或 N-best/听声修订的反证。**已有覆盖：** Ch23 DLM-ASR 已分第二次搜索读取的首遍候选、原声学分数与先验；本证据为只保留 1-best 文本的局部反例。

### [Unsupervised Calibration through Prior Adaptation](https://arxiv.org/abs/2307.06713v1)

#133 exact v1 §3–4、Fig.1/3：固定提示下用域内无标签查询估偏置；UCPA 假设均匀先验，SUCPA 的实验先验来自训练标签频数，不是实验全程无标签。§5–6 的 GPT-2 XL、四个封闭分类集，600 样本切片下较原后验和 content-free baseline 有益；§6.2/Fig.2 小样本时均匀先验可更稳，监督仿射校准的交叉熵更优。**仅报告：** Ch66 已要求人口变动时重新验校准；此处确有域内输入与标签先验两个权限的差别，但固定提示/已知类集的比较不建立开放答案置信或跨域先验选择规则。

### [Animate-A-Story](https://arxiv.org/abs/2307.06940v1)

#219 exact v1 §3.1–3、Fig.2/3：逐段检索参考，传逐帧估计深度而非参考 RGB，通过截断深度条件的采样时段放松结构约束；文本及角色条件承担新外观。Fig.5 有形状与身份冲突，Fig.6 为定性消融；表 1 是 UCF-101 片段 FVD/KVD，不隔离检索贡献或测完整故事连贯度，表 2 角色指标仅两个概念。**仅报告：** Ch24 的检索记忆实段传低/高频 latent，另有 RGB/深度分责；此处提供只向结构支路送估计深度的替代接口，不证明严格解耦、物理深度或任意长故事身份保真。

### [Self-regulating Prompts: Foundational Model Adaptation without Forgetting](https://arxiv.org/abs/2307.06948v1)

#224 exact v1 §3.2.1–3、Fig.3、表 2：固定 CLIP 视觉/语言编码器，在 prompt 学习上加冻结输出参照、训练轨迹权重组合和模板多样性。逐项累加并非全因子；novel 从 71.79 到 75.38 是 +3.59 个百分点，§4.2 的 3.95 不采用。**仅报告：** 与 Ch29 的二次 softmax 并非同一机制，冻结参照是实际增量；但 11 个数据集的 base/novel 协议不隔离三个组件的独立效应，不支持长期无遗忘或普适选择界。

### [Embodied Lifelong Learning for Task and Motion Planning](https://arxiv.org/abs/2307.06870v1)

#194 [exact v1](https://arxiv.org/pdf/2307.06870v1) §3 Eq.1 与 App. A.3 先从通用和专用连续参数采样器各取样，再以可观测局部几何的预测误差作为选择代理，规划器独立验候选。§5.2 Fig.4 在五个 2D 域、每域 50 个未见任务及 10 次试验测求解与采样；BEHAVIOR 部分动作只在抽象层验证。**仅报告：** Ch26 IGen 已分几何来源、规划和真实验收，但不等价于用辅助误差在共享和专用提案之间选择；该窄点只保留为模拟案例，不作通用路由准则、校准成功率或物理执行许可。

### [Personalization for BERT-based Discriminative Speech Recognition Rescoring](https://arxiv.org/abs/2307.06832v1)

#258 [exact v1](https://arxiv.org/pdf/2307.06832v1) §2–4/Fig.1 用个人词表标签、提示或外部编码支路重打分；表 3 分母是首遍，表 4/Fig.2 分母是各 RescoreBERT baseline。全个性数据 tiny early fusion 的相对 WER 变化为个性集 −13%、通用集 +3.8%；混合训练的变化因融合方式而异。**仅报告：** 匿名 en-US 内部集的双人群代价有用，但不证明通用个性化选择界；Ch23 的候选读口不是质量保证，也不能拿它反驳 #63 的 1-best 自由生成或跨协议比较 WER。

### [CM3leon: Scaling Autoregressive Multi-Modal Models](https://ai.meta.com/research/publications/scaling-autoregressive-multi-modal-models-pretraining-and-instruction-tuning/)

用同日 Meta 论文卡所链 [19 页 PDF 的验读记录](../_sources/daily-20230715/DISCOVERY.md#作者续审与来源收口)，不以之后的 arXiv 版回填。§2.1–2.4、App. B.1：图像经独立 codec（256×256 为 1024 tokens），文字有自己的 tokenizer；共享 decoder 接收 `<break>` 分隔的图文序列。继承 CM3 将遮盖 span 移到末尾再按 next-token 补全；相对 RA-CM3，取消 query pair 的更高损失权重，禁止 mask 跨 `<break>`，不等于禁止跨模态注意力。检索前缀、该目标改动与数据/规模共同变化，不能分别领全部收益。§4/Fig.5 用相同目标对交错任务做后续 SFT；图像编辑主要是定性展示，表 2 的受测图到文结果有胜有负。

§3.2/Table 1：同一 7B 检索预训系列，推理检索 0/1/2 份文档对应 MS-COCO zero-shot FID-30K 10.82/5.78/4.88；每个提示生成 8 份再用 CLIP 选一。无推理检索仍是检索预训后的模型。Fig.2 是跨系统的等效 A100 训练时数比较，并非同数据、同质量或等推理预算的端到端测量；索引/检索、额外上下文、全部候选/重排、图像解码都计费。推理硬件/精度/延迟及并发/SLO：Not Disclosed（表 1 是离线质量评价）；未验实现、模型运行或复现。

**仅报告：** [独立读回](../_sources/daily-20230715/FINAL_READBACK.md#cm3leon-与范围)重新取得作者发布、Meta 同一 PDF，接受当窗归属、原评分和处置。[`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24 的 Any-to-any AR](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#any-to-any-ar-把-modality-type-移入同一生成序列) 已分 codec、模态边界和共享生成读口；本例的 mask 限制和同模型 0/1/2 检索对照是具体配方与工作点，不裁定其普适优劣。`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md) 仅为来源/筛选对照；原件未隔离数据选择的作用，不更新书稿。

## 5. 缺口与下一步

- **已完成：** 原 12 项和 CM3leon 已分别复核；Ch28 与 Ch66 的实际正文均通过[非作者写后复核](../_sources/daily-20230715/FINAL_READBACK.md#实际写后通过)。
- **本窗终态保留项，不支持正面证据、候选、Books 或无遗漏断言：** [来源收口](../_sources/daily-20230715/DISCOVERY.md#作者续审与来源收口)列 Google/DeepMind Publications、Qwen、DeepSeek、Moonshot、Z.ai、ERNIE、MiniMax 所缺同期材料与定点重开条件。它们不支持候选、Books 或零命中/全覆盖；只重开取得新原件的 §2 对应行。暂停源按授权隔离，不用本报告触发访问。

## 6. 复核

复核者：本轮主协调（非作者和 Books 写入者），复用 Avicenna 的独立核查
结论：通过

[前轮独立复核](../_sources/daily-20230715/PRIOR_INDEPENDENT_REVIEW.md)覆盖原 12 项、具名修订、相关排除样本和源边界；[最终独立读回](../_sources/daily-20230715/FINAL_READBACK.md)补核 CM3leon 归属、作者 PDF、适用条件及其仅报告判断，实际复核 Ch28、Ch66 的两处写入与邻接正文。13 个候选均有证据和 Books 处置；不把抓不到的机构档案签成零发布或全覆盖。
