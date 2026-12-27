# Daily Research — 2023-03-10

**规范：** V3
**窗口：** 2023-03-09 ～ 2023-03-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T11:09:35+08:00

## 1. 结论

本窗 15 个家族通过确版证据与日级独立复核：14 个 arXiv v1 和 1 个 Meta 评估资源发布。重要对照方向各不相同：TRACT 在同教师、同结构、同为一步时降低 FID，不证明净时延收益；BLOOM-zh 的繁体中文困惑度改善同时有旧英语任务轻微回退；CCv2 扩大可诊断人口，但视频段数不等独立参与者数。Books 6 项已有具体论点覆盖，9 项只保留原实验或发布上下文，无书稿改动。

DataCite 660 条是两页全域登记原始命中，未当成候选队列。03-09 直接原榜未恢复，联合日期条件只覆盖本文逐篇核实的 v1，尤其不证明 Replace 或无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [同期旧 Research 实页](https://web.archive.org/web/20230308222506id_/https://openai.com/research)恢复研究索引，只可见既有条目 | 已检查 | 仅恢复同期索引切片，不推完整来源 |
| SRC-ANTHROPIC | 旧 Research 具名入口同期 CDX 空 | 受阻 | 同期题录或带同窗公开日的原发布 |
| SRC-GOOGLE-AI | [官方 Atom 裁窗](https://blog.research.google/feeds/posts/default?published-min=2023-03-08T16%3A00%3A00Z&published-max=2023-03-09T16%3A00%3A00Z&max-results=50)有效 0；Pubs、DeepMind 具名同期 CDX 空 | 受阻 | 同期日期题录或具名原文；Atom 无命中不代两个研究目录 |
| SRC-META-AI | [Newsroom WP 查询](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-08T16%3A00%3A00&before=2023-03-09T15%3A59%3A59&per_page=100&_fields=link,date,date_gmt,title)按 `date_gmt` 有两项，保留 [CCv2 原发布](https://about.fb.com/news/2023/03/more-inclusive-dataset-to-measure-fairness-in-ai/)，不重计同时段民权综述；FAIR 旧题录 CDX 空 | 受阻 | 已得到发布原件，缺同期 FAIR 日期题录 |
| SRC-QWEN | [首代具名公开](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)在 04-11 | 不适用 | 限该模型线，不及集团全部研究 |
| SRC-DEEPSEEK | 具名研究入口同期精确 CDX 空，公开模型线晚于本窗 | 受阻 | 同期日期题录或具名第一方原发布 |
| SRC-MOONSHOT | [第一方成立记录](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)在 2023-04 | 不适用 | 限 Moonshot/Kimi |
| SRC-TENCENT-HUNYUAN | 用户暂停，未经访问 | 受阻 | 用户解除暂停后才恢复相应窗口 |
| SRC-ZAI | 具名旧 Research 同期 CDX 空 | 受阻 | 当日 GLM 技术目录或带日期的第一方研究原文 |
| SRC-BYTEDANCE-SEED | 官方研究入口同期 CDX 空 | 受阻 | 同期 Seed 技术目录或带日期的第一方论文/技术博客 |
| SRC-BAIDU-ERNIE | 具名技术博客路径同期 CDX 空 | 受阻 | 同期日期题录或有原公开日期的文心正文 |
| SRC-XIAOMI-MIMO | [第一代 MiMo 官方记录](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)晚至 2025-04 | 不适用 | 限 MiMo 模型线 |
| SRC-MINIMAX | 英文 Blog 具名路径同期 CDX 空 | 受阻 | 同期技术目录或具名原发布和日期 |
| SRC-ARXIV | [实际原件与日期记录](../_sources/daily-20230310/DISCOVERY.md#原榜与主题范围)：CDX 未恢复同窗原榜；DataCite 650+10 个不同注册 DOI，按主题定点看确版 v1 | 受阻 | 缺带 03-09 公告头的原榜/分类分栏，尤其无法仅凭 DOI 补 Replace |

## 3. 候选与判断

[原件、日期与停止点](../_sources/daily-20230310/DISCOVERY.md)和[非作者独立准入](../_sources/daily-20230310/ADMISSION_COORDINATOR.md)逐篇锁定确版 v1 提交及 DOI 原字段。14 篇 arXiv v1 的可公开下界同为 03-09 01:00 UTC，已核登记上界介于 01:48:39 与 02:02:53 UTC；全部界内为北京时间 03-09，并不把登记时刻写成公告时刻。Meta 日期来自发布正文与官方 UTC 元数据，不使用后一天论文。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Topic Structure in Transformers](https://arxiv.org/abs/2303.04245v1) | 2023-03-09 | 将合成主题模型的可学性与实测 embedding／attention 两类读数分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [TRACT](https://arxiv.org/abs/2303.04248v1) | 2023-03-09 | 跨更长时间间隔蒸馏，以经中间时刻的组合约束直接更新；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#组合一致提供路径约束分布目标仍有独立职责) |
| [HyT-NAS](https://arxiv.org/abs/2303.04440v1) | 2023-03-09 | 用代理筛多目标混合架构，把 Pareto 搜索与实机候选指标分账；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Magnushammer](https://arxiv.org/abs/2303.04488v1) | 2023-03-09 | 学习式前提选择与形式检查独立，用普通证明库测试这一分工；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Prompt Log Analysis](https://arxiv.org/abs/2303.04587v1) | 2023-03-09 | 从平台聚合统计验证“一次输入”会丢掉迭代修改与重试分母；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#交互任务须保存隐藏需求披露时点与状态变化) |
| [Centaur](https://arxiv.org/abs/2303.04636v1) | 2023-03-09 | 连续掉点与整传感器掉线分层，清理与融合分开考察；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [CCViT](https://arxiv.org/abs/2303.04664v1) | 2023-03-09 | 聚类质心作为离散监督，按对照分清换 token 与像素重建的作用；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Visual ChatGPT](https://arxiv.org/abs/2303.04671v1) | 2023-03-09 | 文本控制器保留工具生成的图像身份，像素仍由外部工具消费者读取；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md#多模态补证测量与可复用-payload) |
| [EcoOptiGen](https://arxiv.org/abs/2303.04673v1) | 2023-03-09 | 显式分开调参总预算与上线每题预算，联合选择生成和筛选参数；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-COST` [Ch70](../../../../books/part-06-ai-infrastructure/70-cost.md#adaptation-不是单一路径而是受预算约束的组合决策) |
| [DiM](https://arxiv.org/abs/2303.04707v1) | 2023-03-09 | 从存固定凝缩样本改为保存可重复采样的生成器，用同每轮样本数看收益；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [BLOOM-zh](https://arxiv.org/abs/2303.04715v1) | 2023-03-09 | 繁体中文继续预训按任务分别读新增语言与旧语言回归；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#optimizer-state-也必须服从数据与硬件契约) |
| [CPE-CLIP](https://arxiv.org/abs/2303.04751v1) | 2023-03-09 | 类增量任务在冻结 CLIP 上训练双路提示，按新旧类别数量比缩放提示梯度；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Multilevel Diffusion](https://arxiv.org/abs/2303.04772v1) | 2023-03-09 | 将函数空间中合法噪声条件与离散分辨率迁移的实际效果分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ODISE](https://arxiv.org/abs/2303.04803v1) | 2023-03-09 | 冻结扩散特征给 mask 头，判别式图文匹配补开放类别读出；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Meta Casual Conversations v2 发布](https://about.fb.com/news/2023/03/more-inclusive-dataset-to-measure-fairness-in-ai/) | 2023-03-09 | 扩大防御性评估的语言和人口切片，区分视频、参与者及标注来源；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#人口与行为维度改变时公平和偏好要重新定义) |

## 4. 证据与知识整合

### [Topic Structure in Transformers](https://arxiv.org/abs/2303.04245v1)

v1 §§2、4–6 的理论是经简化主题语料、单层 Transformer、掩码目标和分阶段训练的构造：冻结一种读口时，可以在另一读口测到主题关联；其中一个设定先在均匀注意力下学习 value，再研究自适应注意力。Wikipedia [Table 1](https://arxiv.org/html/2303.04245v1#S6.T1)用 LDA 分配话题，分别量化 embedding 余弦、点积、按句长校正后的 attention；[Table 2](https://arxiv.org/html/2303.04245v1#S8.T2)中，同主题词对的平均余弦高于高共现词对，但平均 attention 权重反而更低。改变标签重叠会出现例外（Appendix E.3）。这不是开放语义真值或一般优化器的阶段律；只保留该诊断的假设和对照。

### [TRACT](https://arxiv.org/abs/2303.04248v1)

v1 §§3–4 从常规二分后反复重训改为学习组内不同起点到固定终点的映射，用经中间点的 teacher／自蒸馏组合监督更长跳转。§4 同架构、同教师、同一 NFE 的 BTD→TRACT：50,000 个生成样本、3 seeds，CIFAR-10 FID 9.1→4.5、条件 ImageNet 64×64 17.5→7.4；CIFAR-10 的 3.8 另换 EDM 教师、噪声日程及求解器，不属于前一对照。目标构造和阶段训练仍要计费，相同 NFE 不等同墙钟；没有跨设备加速合约。Ch24「组合一致提供路径约束」已分开直接一步与经中间点两步、局部教师锚和分段训练代价，旧配方的新增数值只留日报。

### [HyT-NAS](https://arxiv.org/abs/2303.04440v1)

v1 §§III–IV 在混合算子空间内同时预测准确率和时延以筛选 Pareto 前沿。Fig. 4 的同代理比较中，少于 500 次代理评估已到更高超体积；300 个部分训练模型和 1,700 个在 Raspberry Pi Model 3 B 上运行的测量先进入代理资产，不能把评估数当成端到端训练费用。[Table II](https://arxiv.org/html/2303.04440v1#S4.T2) Visual Wake Words 的折中点为 90.02%／0.63 s／0.187M，MobileNetV1 为 83.7%／2.61 s／0.67M；最佳准确率点的时延和参数随目标变化。不能据参数量预测别的硬件吞吐或任务 SLO，只保留该设备、候选空间与预测器的对照。

### [Magnushammer](https://arxiv.org/abs/2303.04488v1)

v1 §§3、5 对普通 PISA 证明库用学习式选择提供可能相关的前提，最终仍由形式系统验证，选择器不是证明。§5.2 单步聚合结果为 59.5% 对 Sledgehammer 的 38.3%，作者用该实验的搜索预算；与 Thor 组合的 57.0%→71.0% 属于多步协议，不与单步横比。训练、检索与后端检查的预算均不能忽略；普通形式库上学习排序是此处唯一采用的比较，不迁往其他困难问题，不变成通用验证器或新的 Books 机制。

### [Prompt Log Analysis](https://arxiv.org/abs/2303.04587v1)

v1 [Table II](https://arxiv.org/html/2303.04587v1#S3.T2)区分原文件记录与处理后输入，DiffusionDB 为 2,208,019 条处理后输入，另两组规模、用户字段不同；[Table VIII](https://arxiv.org/html/2303.04587v1#S4.T8)仅两平台，30 分钟断开会话，Midjourney／DiffusionDB 的会话中位提示数为 4／5，相邻串词级编辑距离中位数为 3／5。重试、用户活跃程度与筛选都可能改分布，数据不单独识别界面引起修改的因果效果；不接触真实提示或生成物。Ch66 交互评测已有单轮静态参照与多轮状态、轮次及实际预算分账，不追加平台注册统计。

### [Centaur](https://arxiv.org/abs/2303.04636v1)

v1 §§3–5、7 把逐通道连续掉点、整传感器同步掉点和叠加噪声分开，先做学习式清理，后用融合网络；重建误差和下游分类不是同一目标。OPPORTUNITY [Table 3](https://arxiv.org/html/2303.04636v1#S7.T3)的 Mode 2 最重一档，卷积 DAE 分类 F1 88.57、RMSE 0.0172；均值填充 86.56、0.0480，未注入扰动的原数据 F1 89.12。这个表只是清理对照，不能代全融合系统的 [PAMAP2 Fig. 5](https://arxiv.org/html/2303.04636v1#S7.F5) 或宣称现实掉线重建准确；后者亦是注入扰动，需付额外训练和清理推理。仅报告故障切片的局部证据。

### [CCViT](https://arxiv.org/abs/2303.04664v1)

v1 §§3–5 用图像 patch 聚类的质心索引给离散监督，再考察随机替换和像素重建；省掉额外训练的参数化 tokenizer 不等于没有聚类拟合、索引与辅助损失。[Table 3](https://arxiv.org/html/2303.04664v1#S5.T3)保持 token 目标，从仅 token、加替换，到再加像素目标，ADE20K mIoU 47.42→47.89→48.35。[Table 1](https://arxiv.org/html/2303.04664v1#S4.T1)标准 300 epoch ImageNet-1K 预训为 84.3 top-1／48.4 mIoU；更高 ADE20K 数来自另加 ImageNet 中间微调的 Table 2，BEiTv2 使用额外 CLIP 监督且有更高同表数值。保留为视觉目标的局部消融，不以此批准通用 tokenizer 设计。

### [Visual ChatGPT](https://arxiv.org/abs/2303.04671v1)

v1 §§3.3–3.4、4.2–4.3、5 的 Prompt Manager 在对话文本中保留输入与中间图像的文件身份，外部视觉模块读取和生成像素，并把阶段结果送回控制器。受测图像示例说明工具产物可沿会话传递；没有受控证据把图像能力归给 ChatGPT 本身，错误可沿链传播，反复提示、模型加载与调用增加费用。Ch78「多模态补证、测量与可复用 Payload」已经分开文本观察和后继工具可寻址的 payload，保留引用作用域、版本和消费者责任；文件名演示不扩大可靠性或权限结论。

### [EcoOptiGen](https://arxiv.org/abs/2303.04673v1)

v1 §§3、4.2–4.5 将 `B.o` 整次调参预算与 `B.i` 每个例子的平均推理预算分开，用任务评价比较回答数、温度和长度选项；以输入、输出的 token 数作为当时价格口径的近似，不是墙钟。固定 1M 调参 tokens 的 [Table 3](https://arxiv.org/html/2303.04673v1#S4.T3) 中，从每例 1,500 到 2,000，MATH 0.828→0.863，APPS 0.10→0.07，更多预算不让所有任务单调受益；Table 2 有匹配推理预算对照，也仍要付搜索和任务评分。Ch70 的受预算约束组合决策与紧邻的固定投入摊销已把搜索和后续单次调用成本、质量门槛和真实支出拆开；旧接口参数和价格代理不补线上价格或尾延迟。

### [DiM](https://arxiv.org/abs/2303.04707v1)

v1 §§3–4 在一组预训练网络的 logits 监督下学合成分布，训练学生时从生成器取新样本，不必每轮复用同一小套凝缩图像。[Table 3](https://arxiv.org/html/2303.04707v1#S4.T3)按同每轮合成量 `INPC*` 对齐：CIFAR-10 的 10 一档为 DiM 70.8%、HaBa 69.9%、IDC 67.5%，全数据训练列是 84.8%，不属同预算对照。[Table 9](https://arxiv.org/html/2303.04707v1#S4.T9)在 batch 128 下生成额外 2 ms，所测 ConvNet-3 训练 8 ms，仍另付教师池、生成器拟合与学生训练；不把不同学生的峰值都归因于可重采样。仅保留这一凝缩分布与固定数据制品的范围内对照。

### [BLOOM-zh](https://arxiv.org/abs/2303.04715v1)

[v1 §§3–5（Tables 2–5）](https://arxiv.org/pdf/2303.04715v1#page=8)用既有多语 BLOOM 继续训练繁体为主的混合语料。1.1B 对原 BLOOM 1.1B：繁体 Wikipedia PPL 56.1→34.5；英文 Wikitext103 31.6→28.6，英文 LAMBADA 准确率却 43.9→42.6，且 Wikitext103 不能排除同类 Wiki 训练接触。繁体 DRCD 对经指令训练的 BLOOMZ 仍是 55.0 对 65.3，不能把数据混合独立归因为全任务增强。继续训练、数据清洗与旧新回归都须分账；当前 HF 仓不证明同日权重发放。Ch28 继续预训练与回放附近已明确要求分报旧任务保持和新语言学习，该轮比例与基准只留报告。

### [CPE-CLIP](https://arxiv.org/abs/2303.04751v1)

v1 §§3–5 冻结 CLIP 主干，学习语言提示和由其映射的视觉提示；§4 Eqs. 11–13 以本阶段类别数除已见总类别数，缩放当前提示及投影梯度，不是对上轮 logits／提示副本计算新损失。不回看原始旧训练样本不表示持续训练没有状态。§5.5 的 CUB200 去正则对照有随 session 降低的表现；去视觉支路主要损害各阶段水平，不能都算成防遗忘。[Table 5](https://arxiv.org/html/2303.04751v1#S5.T5) 的同 RTX 2080Ti 模拟中，CIFAR100 自家 0.69 h 高于 CEC 0.32 h／CLOM 0.24 h，且表中可训练参数不计冻结主干总驻留。基座来源、先验和旧状态预算未完全对齐，只保留此类增量设定的条件性结果。

### [Multilevel Diffusion](https://arxiv.org/abs/2303.04772v1)

v1 §§2–3 区分函数空间定义中协方差需满足的迹类条件与有限网格上的实际实现，§4.4 的 FNO 在 16×16 MNIST 训练、冻结后到 32×32 评价。[Table 1](https://arxiv.org/html/2303.04772v1#S4.T1)三次平均下，16→32 两个尺度的标准先验 FID 5.53／55.40，迹类 FNO 先验 3.61／33.80；高分辨率仍明显劣化，作者也未分离迹类性质与随机卷积初始化的贡献。§4.5 粗到细另增加 40 个低分辨率 epochs，不能直接称等预算胜出。不展开其他应用；普通图像范围只验证有限分辨率，不扩写为通用部署机制或无限分辨率保证。

### [ODISE](https://arxiv.org/abs/2303.04803v1)

v1 §§3.3–3.6 将冻结预训练扩散 U-Net 特征交给类无关 mask 预测网络，并用图文判别模型补开放类别评分，测试仍依赖给定类别名称与图像生成的隐式条件。[Table 1](https://arxiv.org/html/2303.04803v1#S4.T1) COCO 训练→ADE20K，caption+mask 配置 23.4 PQ／28.7 mIoU，label+mask 配置 22.6 PQ／29.9 mIoU，原 COCO 上两者 PQ 45.6／55.4；胜负依赖监督和指标。[Table 5](https://arxiv.org/html/2303.04803v1#S4.T5)三时刻拼接不在每个指标上胜过单时刻。冻结不免特征、条件和多模型运行费用；只保留开放类别读口在这些配置的局部验证，未采用 v2。

### [Meta Casual Conversations v2 发布](https://about.fb.com/news/2023/03/more-inclusive-dataset-to-measure-fairness-in-ai/)

同日[官方技术博客](https://ai.meta.com/blog/casual-conversations-v2-dataset-measure-fairness/)证实在数据许可下提供评估资源，相比 2021 版扩大地理与语言条件：七国、5,567 位有偿参与者、26,467 段独白，11 类自填或标注字段；同一参与者可上传多段。能做特定条件下的受众分层诊断，不以视频段视作独立人口，更不能以有更多标签保证代表性、公平或授权范围扩大。若用作评估，应计参与者层级与标签来源并保留切分、同意及许可成本，这是使用约束，不是官稿已验证的具体切分。Ch66「人口与行为维度改变时，公平和偏好要重新定义」已有同人多记录、组内相关、标签支持和 intended use 的分责，不另写资料发布史。不读取媒体；次日精确论文不支持本节正面命题。

## 5. 缺口与下一步

本窗终态保留项（不用于正面证据、Books 或无遗漏断言）：

- `SRC-ARXIV`：只有取得头标 03-09 的全 CS／相关分类同期分栏，或具名官方同窗公开事件与精确替换版本时重开其影响项。现有 DOI 登记不能补 Replace；邻日原榜不替代本窗。
- Anthropic Research、Google Pubs/DeepMind、Meta FAIR、DeepSeek、Z.ai、Seed、ERNIE、MiniMax：仅取得 §2 相应的同期日期目录／具名第一方带日正文才定点重开。OpenAI 的旧 Research 索引也只支持本次实际可见切片，不代目标日完整发布记录。Hunyuan 仅用户解除暂停后重开，不访问。

窗外事件：CCv2 技术论文是[北京时间 03-10 原榜 New #6](https://web.archive.org/web/20230310165826id_/https://arxiv.org/list/cs/new#item6)，与本窗 03-09 Meta 评估数据发布分开；不重报数据集首发，也不以次日论文补本窗具体技术证据。

ODISE [v2](https://arxiv.org/abs/2303.04803v2) 定点归属为[同一邻榜 Replace #528](https://web.archive.org/web/20230310165826id_/https://arxiv.org/list/cs/new#item528)，不是本窗 v1 的修订。该次替换以北京时间 03-10 为公开日期；03-09 01:37:25 UTC 仅为提交，版本的重要性需在对应日报自身判断。

## 6. 复核

复核者：主线程（非作者）

结论：通过

[日级终审](../_sources/daily-20230310/FINAL_INDEPENDENT.md)实核 15 项、现有章节覆盖与仅报告处置、代表性与影响性排除、Meta 独立发布和 arXiv 逐篇联合日期；确认现有记录不替代本窗原榜或 Replace，§5 已精确隔离外部恢复条件。V3 机械校验通过，不代语义验收。
