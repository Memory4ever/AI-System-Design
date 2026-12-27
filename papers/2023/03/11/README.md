# Daily Research — 2023-03-11

**规范：** V3
**窗口：** 2023-03-10 ～ 2023-03-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T11:07:31+08:00

## 1. 结论

已恢复北京时间 3 月 10 日的 arXiv CS 公告。实际审定 23 项首发、3 项重要修订和 1 项对既有数据集的论文评价协议增量；Ch28 增补按阶段选择新写入激活副本精度，独立写后通过。原榜 529 项与实际取得的 683 个 DataCite DOI 都是发现范围，不是已审数量。整日独立复核通过；机构历史缺档与少数具名同核心边界保留在 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)实际 1492 条裁窗零；两份 Research 首页 [03-09 17:32Z](https://web.archive.org/web/20230309173203id_/https://openai.com/research)及 [03-10 06:39Z](https://web.archive.org/web/20230310063919id_/https://openai.com/research)均在窗内，无可核的当窗条目日期 | 受阻 | 缺能定日的 Research 题录；不从 RSS 或 [GPT-4](https://openai.com/index/gpt-4/) 的内部测试日期倒推出公开 |
| SRC-ANTHROPIC | [窗内 Research 03-09T17:15:57Z](https://web.archive.org/web/20230309171557id_/https://www.anthropic.com/research)已实际解压回放，所见已知研究与 [观点文](https://www.anthropic.com/news/core-views-on-ai-safety)另行校时 | 受阻 | 旧 Research 无可界定本窗新增的完整带日期目录 |
| SRC-GOOGLE-AI | [旧 Blog Atom 裁窗](https://blog.research.google/feeds/posts/default?published-min=2023-03-09T16%3A00%3A00Z&published-max=2023-03-10T16%3A00%3A00Z&max-results=50)一条 BirdCLEF 2023，题名为暂缓方向、不展开；Pubs 与 DeepMind 精确历史查询空、近邻在 03-12 | 受阻 | Blog 切片已读；其余缺同期目录或具名作者原件 |
| SRC-META-AI | Newsroom UTC 窗查询空，具名 [CCv2 发布元数据](https://about.fb.com/wp-json/wp/v2/posts?slug=more-inclusive-dataset-to-measure-fairness-in-ai&_fields=link,date_gmt,modified_gmt,title)为北京 03-09 22:30；[FAIR 窗内回放](https://web.archive.org/web/20230309165513id_/https://research.facebook.com/publications/)首屏可读、翻页回放跳到 02-06 | 受阻 | 连续旧研究题录未恢复；CCv2 当窗 arXiv 论文事件与早发布分开 |
| SRC-QWEN | [第一代通义千问具名发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)在 04-11 | 不适用 | 只限通义技术路线 |
| SRC-DEEPSEEK | [现名官方组织](https://api.github.com/orgs/deepseek-ai)是后期入口，现目录不代同期 | 受阻 | 缺旧 Research 日期目录或具名同窗发布 |
| SRC-MOONSHOT | [发行人原件](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)注明成立时间晚于本窗 | 不适用 | 只限所列 Kimi 路线 |
| SRC-TENCENT-HUNYUAN | 按用户暂停，未访问 | 受阻 | 用户明确恢复后按窗核对 |
| SRC-ZAI | GLM-130B 官方仓裁窗查询明确限额；可定位入口见[原始记录](../_sources/daily-20230311/DISCOVERY.md#窗口与来源) | 受阻 | 需有日期的同期技术题录、公开日志或具名原件 |
| SRC-BYTEDANCE-SEED | [现可读结构列表](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)年份四类查询的所见均到终页零条 | 已检查 | 只覆盖此请求下允许公开回填，不代历史全部入口 |
| SRC-BAIDU-ERNIE | 旧 ERNIE 官方仓裁窗实际限额，现博客不代同期；[原始记录](../_sources/daily-20230311/DISCOVERY.md#窗口与来源) | 受阻 | 需同期技术目录、公开日志或具名原件 |
| SRC-XIAOMI-MIMO | [官方项目](https://github.com/XiaomiMiMo/MiMo)所列 MiMo 路线明显晚于本窗 | 不适用 | 不涉及同期的小米其他研究 |
| SRC-MINIMAX | [英](https://www.minimax.io/blog)／[中](https://www.minimaxi.com/blog)现行入口不能确认同期内容 | 受阻 | 缺同期有日期题录或具名发布 |
| SRC-ARXIV | [原榜](https://web.archive.org/web/20230310165826id_/https://arxiv.org/list/cs/new)正文标 Fri 10 Mar，New 1–285、Cross 286–328、Replace 329–529；按[主题、版本和早稿](../_sources/daily-20230311/DISCOVERY.md)定点筛选 | 已检查 | 宽榜总数不等于逐项审阅；实际依据限所列来源 |
| 补检：[DataCite](https://api.datacite.org/dois) | 精确登记窗实取 683 个唯一 DOI，不用响应自报的 696 替实际条数，无 next | 已检查 | 不以登记覆盖 Replace 或代直接公告 |

## 3. 候选与判断

候选已消费[独立准入首批](../_sources/daily-20230311/ADMISSION_INDEPENDENT.md)、[第二批](../_sources/daily-20230311/ADMISSION_SECOND_INDEPENDENT.md)及 §6 的定点回执。范围和余项见[发现记录](../_sources/daily-20230311/DISCOVERY.md)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Casual Conversations v2：论文 v1 所增评价协议](https://arxiv.org/html/2303.04838v1#S3) | 2023-03-10 | 自报、外部标注、记录场景及受试者拆分是不同评价约束；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 人口与行为维度](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#人口与行为维度改变时公平和偏好要重新定义)，不重报前日数据集发布 |
| [X-Pruner v1](https://arxiv.org/html/2303.04935v1#S4.T3) | 2023-03-10 | 类相关归因掩码与跨层可执行裁剪工作点分开；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 稀疏和执行身份](../../../../books/part-05-inference-system/49-tensorrt-llm.md#稀疏与条件计算省掉工作前先保留执行身份) |
| [InfoBatch v1](https://arxiv.org/html/2303.04947v1#S3.SS3) | 2023-03-10 | 删除低 loss 样本改成有保留概率的抽样及重标权；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 抽样期望](../../../../books/part-04-training-system/27-data.md) |
| [VPTM v1](https://arxiv.org/html/2303.04998v1#S4.T1) | 2023-03-10 | 冻结视觉骨干后沿掩码预测的读位做分类，分开训练目标、读口和标签原型；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 目标与真实消费者](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#全局匹配预测目标与真实消费者) |
| [Dynamic Stashing Quantization v1](https://arxiv.org/html/2303.05295v1#S3.F2) | 2023-03-10 | 按训练阶段选择保存/恢复中间张量的位宽，必须与计算及质量预算一同验；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 保存和重算](../../../../books/part-04-training-system/28-pretraining.md#activation-checkpointing-移动了什么瓶颈)，[独立写后通过](../_sources/daily-20230311/DSQ_POST_INDEPENDENT.md) |
| [Cloudless-Training v1](https://arxiv.org/pdf/2303.05330v1) | 2023-03-10 | 跨云用不同节奏同步累积梯度或参数，和资源弹性不属同一决策；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已知的异步/聚合代价在小模型上的受限实验 |
| [Adaptive Calibrator Ensemble v1](https://arxiv.org/html/2303.05331v1#S3.SS4) | 2023-03-10 | 预备难度不同的标定支线，用新人口的置信代理混合，而非直接延用旧温度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：置信代理与标签真难度不等，分类协议不发放通用阈值 |
| [Grounding DINO v1](https://arxiv.org/html/2303.05499v1#S3) | 2023-03-10 | 文本参与表征、查询与解码，使 open-set 分类与指定目标读出可分别核；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 局部消费者](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#全局读出与局部消费者可能错配) |
| [Dynamic Token Halting v1](https://arxiv.org/html/2303.05078v1#S6.T3) | 2023-03-10 | 停掉后续更新与保留最终读出身份是两件事；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 动态稀疏和可执行形状](../../../../books/part-05-inference-system/49-tensorrt-llm.md#稀疏与条件计算省掉工作前先保留执行身份) |
| [SLCA v1](https://arxiv.org/html/2303.05118v1#S4.T3) | 2023-03-10 | 减慢表征更新与后置分类头对齐分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：类统计后对齐属于所验分类协议 |
| [R-Tuning 开放类别识别 v1](https://arxiv.org/html/2303.05122v1#S4.T1) | 2023-03-10 | 训练开放词与分组筛选解决不同的假阳性来源；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不等同 LLM 拒答训练或通用阈值 |
| [Cones v1](https://arxiv.org/html/2303.05125v1#S4.T1) | 2023-03-10 | 稀疏定位与多个条件组合不等存取知识记录；2 + 1 + 2 = 5 | 标准完成 | 仅报告：指定普通图像指标，不改模型所有权解释 |
| [Replacement as Self-supervision v1](https://arxiv.org/html/2303.05313v1#S4.T5) | 2023-03-10 | 图文弱监督从整对匹配转成 token 级替换判断；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 全局对齐与局部消费者](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#全局匹配预测目标与真实消费者) |
| [MMCosine v1](https://arxiv.org/html/2303.05338v1#S3.T2) | 2023-03-10 | 归一化修改分类头竞争，不保证共同表征已平衡；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 模态级归因与独立读出](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#全局匹配预测目标与真实消费者) |
| [3DGen v1](https://arxiv.org/html/2303.05371v1#S3.T1) | 2023-03-10 | 条件扩散输出要对齐可解码的外观与几何表示；2 + 1 + 2 = 5 | 标准完成 | 仅报告：三维资产生成不是环境状态／交互契约 |
| [Quantizing Code Models v1](https://arxiv.org/html/2303.05378v1#S4.T2) | 2023-03-10 | 磁盘、在线时延和代码质量需要独立核验；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 量化验收](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化验收不能只看平均分逐例一致性与分布漂移) |
| [MathPrompter v1](https://arxiv.org/html/2303.05398v1#S3.T1) | 2023-03-10 | 不同表达形态的一致性不是独立正确性保证；2 + 1 + 2 = 5 | 标准完成 | 仅报告：普通算术基准上的受限校验路线 |
| [Restoration based Generative Models v1](https://arxiv.org/html/2303.05456v1#S4.T1) | 2023-03-10 | 将前向退化和逆向恢复程序区分，求值少不等成本少；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 分别改变退化、表示和计算主干](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从基线路径出发分别改变退化表示和计算主干) |
| [Cal-QL v1](https://arxiv.org/html/2303.05479v1#S7.T1) | 2023-03-10 | 离线值要足够保守且有利于接上在线互动；2 + 1 + 2 = 5 | 标准完成 | 仅报告：离线模拟回报下界不能直接搬到偏好学习 |
| [BT² v2](https://arxiv.org/html/2211.03989v2#A5) | 2023-03-10 | 重要修订，不重复评分；量化旧/新表征组合对新侧初始化的敏感度 | 深入完成 | 仅报告：受限的重复实验，不新写已有版本兼容机制 |
| [Edge Quantization v1](https://arxiv.org/html/2303.05016v1#S5.SS2) | 2023-03-10 | 位宽不等执行路径，尾延迟与离线吞吐约束不等；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 量化验收](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化验收不能只看平均分逐例一致性与分布漂移) |
| [Style Transfer v2](https://arxiv.org/html/2211.13203v2#S4.SS3) | 2023-03-10 | 重要修订，不重复评分；增加样式转移拆项消融和人评 | 深入完成 | 仅报告：样式偏好与内容保真不是同一评价 |
| [TW-BERT v3](https://arxiv.org/html/2301.01953v3#S3.SS3) | 2023-03-10 | 重要修订，不重复评分；新增联合文字条件与层次采帧规则及多处对照 | 深入完成 | 仅报告：视频查询实验和所验的帧数/接入层，未证明一般长内容理解 |
| [nl2spec v1](https://arxiv.org/html/2303.04864v1#S4.T1) | 2023-03-10 | 让需求作者逐段核对和修订形式规格中的对应关系；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小样本交互的人工消歧成本未被控制 |
| [Baldur v1](https://arxiv.org/html/2303.04910v1#S3.SS4) | 2023-03-10 | 完整候选、确定检查和有诊断的修复是三个可分别计费的角色；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 确定检查分责](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#deterministic-first-不是拒绝-judge而是限制它的权限) |
| [LDGM v1](https://arxiv.org/html/2303.05049v1#S5.T2) | 2023-03-10 | 按字段类型区分前向腐化但在统一布局上下文反向恢复；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 离散字段的噪声支持](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#连续高斯去噪迁往离散文本时采样路径也要重验) |
| [ICL-D3IE v1](https://arxiv.org/html/2303.05063v1#S4.T1) | 2023-03-10 | 将示例的困难标签、空间关系和格式分开构造；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受标订单页等局部抽取，不说明在线免标签适配 |

## 4. 证据与知识整合

### [Casual Conversations v2：论文 v1 所增评价协议](https://arxiv.org/html/2303.04838v1#S3)

本日只审论文协议：[独立准入](../_sources/daily-20230311/CASUAL_CONVERSATIONS_ADMISSION_INDEPENDENT.md)已定 Meta 新闻是北京时间前一日，原数据集规模不作今天增量。v1 §3 分开可选自报与受训外部标注；人工给的置信档不是校准概率，Fig. 4 的两种尺度不能当作相同真值。同一参与者可提供多条记录，非脚本约 354 小时、脚本约 320 小时是采集量而不是独立样本数。各国参与人数不同，场地偏室内、年龄偏年轻。实际评估应分别核字段缺失与低把握标注，按参与者保留划分和组内相关，不拿片段总数确定分组置信；这是基于数据协议的工程判断，不是论文证明公平性改善。未获取个体或媒体资料。Ch66 已明确人口、观察者角色、组内相关和 Unknown，不需新书段。

### [X-Pruner v1](https://arxiv.org/html/2303.04935v1#S4.T3)

§3 用各分类任务的训练信号学可裁剪单元的归因掩码，跨类汇总后按预算选择整单元并微调。这是结构选择，不是推理时跟 token 决定是否算，也不验证掩码是因果解释。§4 Table 3 Swin-T、ILSVRC-12，完整法 Top-1 低于未剪基线 .50 点、FLOPs 少 30.3%；去归因掩码低 1.92 点、FLOPs 少 28.8%，预算相近但不同，不把差额算成等 FLOPs 的净增益。选掩码、重训练、实际张量形状及 kernel 要另付/另测；目标设备、并发和服务时延未披露。Ch49 已分可删除单元、实际可执行形状和质量预算。见[独立准入](../_sources/daily-20230311/ADMISSION_XPRUNER_VPTM_INDEPENDENT.md)。

### [InfoBatch v1](https://arxiv.org/html/2303.04947v1#S3.SS3)

§3.3 以历史 loss 区分均值以下的样本，只在这些样本做随机剔除，再对留存按选择概率放大贡献；这是条件期望，不是一次训练的梯度或最终参数逐点相同。§3.4 在最后一段训练关闭剔除以补访旧样本的机会。表2同 8×A100、ResNet-50、ImageNet-1K、90 epoch 的作者配置，30% 剪样约 98.4 对用全数据 140 GPU 小时，Top-1 分别 76.6±0.2 和 76.4±0.2，不能套到少数数据、默认超参或任意相同 token 预算，比随机或其他评分方式时还要算评分前处理。Ch27 已要求用概率和有效样本检验期望/方差，不重写采样机制。

### [VPTM v1](https://arxiv.org/html/2303.04998v1#S4.T1)

§3/Fig. 3/Eq. 6 冻结 BEITv2，读新 `[MASK]` 位置对应特征，用训练过的视觉 prompt 和类别原型做分类；不用 `[CLS]` 另训练传统分类头，但也没有把真实遮住的像素重建出来。Table 1 的同骨干 100 epoch，VPT→VPTM 在 CIFAR-100 83.12→80.15，CIFAR-10 则 96.71→98.20；模型原有读出与迭代数相同不意味着适配参数、头和搜索完全一致。Table 4 的 prompt/mask 摆放限制也不能替跨视觉域验证。只取正常分类切片；额外适配训练和执行费用不归零。Ch23 已区分预训练目标、读出、任务消费，不重复一个具体 prompt 变体。见[独立准入](../_sources/daily-20230311/ADMISSION_XPRUNER_VPTM_INDEPENDENT.md)。

### [Dynamic Stashing Quantization v1](https://arxiv.org/html/2303.05295v1#S3.F2)

前向、反向与中间张量保留的量化落点不同。作者在已有验证 loss 停滞或抬头后的阶段切换到保存较高精度的 BFP，把近似和读写费用一起进入选择；不是只改推理权重。§4 表1 的六层 IWSLT 配置 BLEU 为 34.81、静态 BFP 34.78、FP32 35.22；附录 B 的固定极窄配方显著退化，且其 IWSLT 年份标签与主表不一致，不拼成同一实验比较。算术及 DRAM 工作量来自模型估算，部分中间量若已被融合在片上，理论省读写不会按原比例兑现。编解码、验证和实际一步费用另验。[Ch28 实际改动](../../../../books/part-04-training-system/28-pretraining.md#activation-checkpointing-移动了什么瓶颈)只吸收跨训练阶段改变新副本精度及原格式读回的边界；已有[独立写前](../_sources/daily-20230311/DSQ_PRE_INDEPENDENT.md)和[实际写后](../_sources/daily-20230311/DSQ_POST_INDEPENDENT.md)。

### [Cloudless-Training v1](https://arxiv.org/pdf/2303.05330v1)

OpenFaaS 工作流负责位置与资源，区域本地服务器分别选择发累积梯度的异步 SGD 或发模型参数做同步/异步平均。前两种离开每步跨域发送基线，尝试 4/8 步节奏，但变更的是新旧状态可见顺序、优化语义和网络账，不只缩小通信量。§III 表3、图7 的三个小模型背景是腾讯云上海/重庆的小 LeNet、窄版 ResNet18 和 DeepFM；图10–11 的同步条件比较限 ResNet，同步平均的最后一组为自建跨区域，不能把两个环境混作等条件排序。成本还要算旧版本、调度重试、最后质量及实际网络拥塞。仅报告，不替现有的大模型跨域依赖说明。

### [Adaptive Calibrator Ensemble v1](https://arxiv.org/html/2303.05331v1#S3.SS4)

原作者用已有标签划分较易与较难的支持集，分别拟合后处理器；真实测试没有标签时，混合依据是批量平均 confidence 的相对量，不能冒充真实错误比例。表1在 ResNet-152、25-bin top-1 ECE 和六个 ImageNet 变型上，三种原校准法的 18 格有 15 格报告降低；同论文 ID 切片另验，无准确率提升或每个子人群风险保证。维持两支校准器、参考待测分布及滑窗估计要额外标签/推理，人口不稳时需直接补核验样本，不靠混合自动压阈值。仅报告。

### [Grounding DINO v1](https://arxiv.org/html/2303.05499v1#S3)

双编码器先融合候选特征，再从语言挑查询，联合解码让 box 与词同读。表6 同 O365/Swin-T，完全模型为 COCO zero-shot/fine-tune、LVIS zero-shot 46.7/56.9/16.1，去 encoder fusion 为 45.8/56.1/13.1；静态查询及无文本 cross-attention 的相对反侧随任务而异。这些差值绑定各候选人口、输入类名表和数据资格，不证明任意类别、不改变定位坐标接口；对齐器、标签或 prompt 以及完整检测费用分开。Ch23 已有区域消费者与语义/定位分账，不加重复。

### [Dynamic Token Halting v1](https://arxiv.org/html/2303.05078v1#S6.T3)

§6.2 使用 A100 的骨干延迟研究不同宽度和 head 数，非整链路或相同吞吐。Table 3 的同基本骨干 SSTcenter→SSThalt，近距 L1 92.2 不变，远距 L2 40.8→41.2；扩大容量的 SST++halt 远距 43.4 不能当同容量停算收益。停用 token 仍可用于检测头；动态打包、散射和最慢批次均需实际测量。限普通视觉计算对照，不推车辆安全或 LLM 时延。

### [SLCA v1](https://arxiv.org/html/2303.05118v1#S4.T3)

§3 分小学习率保留表示、记录旧类均值与协方差后生成特征校准分类头；不回放原图不等没有历史统计。Table 3，IN21K-Sup 的 Split CIFAR-100 末阶段准确率 SL→SL+CA 为 88.86→90.70；同组 Cars 加 logit normalization 67.90→67.73。历史统计内存、特征分布变动及维护旧类评测均计入，不以末阶段准确率代表所有阶段无遗忘。

### [R-Tuning 开放类别识别 v1](https://arxiv.org/html/2303.05122v1#S4.T1)

§3 从 WordNet 引入可训练的开放词提示，将大候选集分组后组织置信读出；开放词是否贴合待测样本和分组开销仍是前提。Table 1 的 16-shot CoCoOp→本法，CIFAR10 unknown AUROC 84.84→94.66，而 TinyImageNet closed-set accuracy 90.00→86.60。不同数据/指标不可合成单一胜负；开放识别和闭集分类分别验收，不能从 AUROC 导出现场阈值。

### [Cones v1](https://arxiv.org/html/2303.05125v1#S4.T1)

§3 由梯度相关统计定位要处理的少量参数，再比较多个主体组合；选位置和组合后的进一步优化不是一项工作。Table 1 单主体相对 textual inversion 的文字对齐 .312→.361，图像对齐 .744→.725；两主体报告 .337/.698，不能与单主体分数当同任务。保存索引的成本与加载整模型、实际显存和多条件冲突分开测，不能把稀疏结果视为独占知识地址。

### [Replacement as Self-supervision v1](https://arxiv.org/html/2303.05313v1#S4.T5)

§3 在粗粒度图文对上替换词形成弱标签，以替换识别和预测训练，而非从无标签像素直接取得框监督。Table 5 的 RefCOCO+ dev/testA/testB：ALBEF 58.5/65.9/46.3，RVLM 59.0/67.1/47.3，全套训练及构造的困难负例一同变化。应验证替换是否真的改变图文语义、是否有语言捷径和局部读出的直接证据，不能据此宣称同可靠度的标注替换。

### [MMCosine v1](https://arxiv.org/html/2303.05338v1#S3.T2)

§2 分别对模态特征和相应分类权重规范化，让范数不支配融合输出；不能从完成同一损失推出每支表征都会改善。Table 2 CREMA-D 的冻结单模态 probe 从 56.32/32.26 变为 48.66/42.40；Table 3 是另一数据 SSW60 的 mid-concat 73.32→75.95。需要同时跟踪整体效益、弱模态改善、原强模态退化和融合方式，不将不同数据集当同一次消融；不获取声像材料。

### [3DGen v1](https://arxiv.org/html/2303.05371v1#S3.T1)

§2 先学可供解码的三平面表征，再让条件模型在潜空间生成，由几何和纹理读出产出网格。Table 1 图像条件、头部 13 类 Chamfer-L1 3DILG .219、3DGen .181、另有预训练版 .172；预训练不是同一数据条件。Shading FID 是独立的渲染分布指标；潜空间计算、解码、网格和渲染都要计，不用单一数值证明端到端同质实时或可交互。

### [Quantizing Code Models v1](https://arxiv.org/html/2303.05378v1#S4.T2)

§IV Table II，作者 cloud 的 CodeGen-6B FP32→dynamic INT8 报 27.1→7.9 GB 磁盘和 7.81→4.02 秒/样本；后者是指定部署，不是权重常驻显存数字。Table III GPU CUTLASS 层级加速不能代整链路；同论文普通代码质量基准和延迟须按所用设备、输入或生成长度重新对照，价格及碳耗估计也不是纯运行观测。只审普通生成与部署。

### [MathPrompter v1](https://arxiv.org/html/2303.05398v1#S3.T1)

§2 将普通算术问题转成不同表达形式再核对数值是否一致，因此计算或验证可外置，但产生的两个表达仍可共享同一错误。Table 1 MultiArith 报 92.5；PaLM-540B self-consistency 89.0 是跨模型报告值，175B 另一 8-shot CoT 基线 93.0，不是同推理预算的排序。应计候选生成和检查开销、共错率与未通过的覆盖；不是数学证明或复杂任务泛化证据。

### [Restoration based Generative Models v1](https://arxiv.org/html/2303.05456v1#S4.T1)

§3 以恢复目标组织逆过程，允许所验的不同前向退化方式；不能任意替换退化而假定已训练模型仍有效。Table 1 无条件 CIFAR10，RGM-KLD-D 3.04 FID/4 次求值、RGM-KLD-SR 2.47/7 次；两配方和 NFE 不同，外部基线的 NFE 也不等一次计算单价。需要另外控制每次求值的工作量、训练费用及不同任务的画质。

### [Cal-QL v1](https://arxiv.org/html/2303.05479v1#S7.T1)

§4 用参考策略的离线回报构造校准下界，并保留保守值学习约束；不是每个状态动作或全局值都准确。Table 1 antmaze large-diverse，Cal-QL .32→.94、CQL .27→.84，同报告训练协议下 medium-play 最终 .98 vs .99；Table 2 跨任务平均累计 regret .22 对 .44。起步性能、在线交互预算和离线回报质量分别核查；限普通模拟，不承诺实体控制或安全。

### [BT² v2](https://arxiv.org/html/2211.03989v2#A5)

相对 v1，新增 50k 个 ImageNet 子样本（50/类）的受限不确定性对照；同为 ResNet50-128，旧侧仅见 500 类，新侧可见 1000 类。表8 新模型训练 5 个 seed，但独立参照只训一次。受测新→新 Top1 的 BCT 18.3±0.4、BT² 21.4±0.3，不等新→旧效果或所有稳定性来源；先报告旧/新搭配，再决定服务切换与存量重编码。仅报告新对照，不重报变换。

### [Edge Quantization v1](https://arxiv.org/html/2303.05016v1#S5.SS2)

Table I 把单流一张图的 p90、多流每次八张图的 p99、offline 的吞吐放在不同协议；Table IV 区分 Frontera Xeon 与 Raspberry Pi 4B ARM。§V-B 在 MobileNetV2 的相应工作点看到 TFLite 在 Frontera 不占优、在 Pi 可领先本组；同两硬件的 DQ 未显示优于 FP32，正文指出运行时 scale 计算成本。§V-A 的静态裁剪范围在某些 DenseNet-121 分支可使精度退化；不同后端、校准、人群与线程须作为工作点另验，不把磁盘或 offline 吞吐变成在线 p99、GPU 或 LLM 部署保证。[独立准入](../_sources/daily-20230311/ADMISSION_EDGE_VQ_INDEPENDENT.md)核本窗 arXiv 原榜与正式会议后发，不能以题注称「已接收」推出早公布。Ch49 的运行路径、质量和硬件预算分账已有覆盖。

### [Style Transfer v2](https://arxiv.org/html/2211.13203v2#S4.SS3)

反演在 v1 已有。v2 §4.3 分开显式留内容的反演、影响样式强度的超参和文本注意模块；§4.4 的 87 人、2262 票主要问参考样式相似，另一个 60 人问卷回答另一类偏好。这些是相异样本和问题，不能平均为一个通用内容保真或版权判断。转换、搜索强度、前后对照的人评均付费；不读取或采用外部样式素材。仅报告修订证据。

### [TW-BERT v3](https://arxiv.org/html/2301.01953v3#S3.SS3)

v2 已有细粒度向量对齐；v3 加入按当前文字逐层挑选视频帧的 HFS，并在跨模态注意之前减少后续帧读入。§4.4 的表2比较 T2W attention 和 mean pooling，表3分开接入层、初始帧数和剩余预算；不是只变长度的完备因果实验。模型前面仍看起始帧，打分、历史读取和漏选风险也要计，减少深层输入不能保证保真或整条模型加速。不重写已有跨模态对齐。

### [nl2spec v1](https://arxiv.org/html/2303.04864v1#S4.T1)

§3.2 把各子式与需求文字的对应关系暴露给人，在重新生成前可添加、改写或删除局部对齐。反向映射本身可能错，完整公式语法正确也不证明原意正确。§4.2/Table 1 的 36 个例子按专家预定含义判定：Codex 初译 16/36，补同分布示例后初译 21/36，交互 31/36；后者额外需要人编辑，不是等成本模型改进或独立用户效率评价。只报告额外观察口和受测消歧结果，不据此发布正式规格正确性承诺。

### [Baldur v1](https://arxiv.org/html/2303.04910v1#S3.SS4)

§3.4/Fig. 5 在普通 Isabelle 聚合设置下比较失败候选用诊断修复与重新生成；首次采样加一次修复多找 4.2 个百分点，但比首次样本多用一次尝试。作者另按尝试成本归一化，去掉错误信息的修复未胜过纯生成；失败候选去重使两边样本点非完全相同。Table 4 的 8B、无修复组加入理论文件上下文后 64 次尝试 40.7%→47.5%，不能拿与 Thor 的并集作为单独结果。生成、检查费用和问题表述有效性分开，不采用具体证明或受限领域实例。Ch66 已有生成器、检查器和确认对象分责。

### [LDGM v1](https://arxiv.org/html/2303.05049v1#S5.T2)

§4.1–4.2 按属性分别选择前向腐化，让缺失或粗化分布与字段性质对应；反向仍以统一布局做联合恢复，不是训练独立生成器再拼接。Table 2 相同作者任务中，parallel 对 sequential：FID 26.69→21.59、MaxIoU 0.56→0.59，但相对 partial 的 overlap 54.24→54.77 略坏。Table 4 的 11.25→99.66 是显式条件标记的受测属性保留率，不是所有版面合法。编码、采样与约束验收另计；Ch24 已承担离散字段的可达集合、转移核与几何验证三者分离。

### [ICL-D3IE v1](https://arxiv.org/html/2303.05063v1#S4.T1)

§3.3–3.6 先用 OCR 加词框生成输入并找训练近邻，由它们的标注比较候选抽取的实体 F1，再更新困难示范；位置关系与输出格式示范承担不同职责。Table 1 只消费普通 ID 切片：FUNSD 同为 GPT-3，普通 ICL 71.52，D3IE 90.32；这是整套示范构造比较，不是单独困难选择的受控增益。额外标注近邻、OCR、示范构建调用、提示和输出解析仍计费，测试标注未用作自学习。只保留此任务证据，不使用扰动设置或承诺换文档仍有同增益。

## 5. 缺口与下一步

- 本窗终态保留项不用于正面证据、Books 或无遗漏断言。OpenAI 两份窗内首页均未给出可定日的研究题录；Anthropic、Google Pubs/DeepMind、FAIR、DeepSeek、MiniMax 各需 §2 对应的同窗目录或具名带日发布。GLM、ERNIE 旧仓有限额；Hunyuan 只在用户明确解除暂停后定点重开。
- [Frozen LM Retrieval #144](https://arxiv.org/abs/2303.05153v1) 和 [PG-TD #283](https://arxiv.org/abs/2303.05510v1)有同核心会议线索，现无足以确证当日实质新内容的对照。只在取得带日期同核心正文或确版新增证据后重开相应家族。
- 窗外去重：CCv2 的 Meta 数据集发布已经定为前一窗口，不在本日重报；New #6 仅收当前论文评价协议。

## 6. 复核

复核者：Pauli（非日报作者及 Ch28 段作者；复用 Zeno 的第二批证据及写后复核）

结论：通过

[日级终审](../_sources/daily-20230311/FINAL_INDEPENDENT.md)覆盖 27 项确版处置、发生实质变动或纠错的排除、分层样本、唯一 Books 实际写后及来源限制。已按回执修正图表人口、引用锚点、版本差额措辞与同窗原始首页记录。机械 V3 校验通过，仅验证结构和一致性。
