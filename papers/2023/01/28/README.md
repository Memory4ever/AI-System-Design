# Daily Research — 2023-01-28

**规范：** V3
**窗口：** 2023-01-27 ～ 2023-01-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:03:49+08:00

## 1. 结论

提高分辨率时，即使逐像素信噪比没变，低频结构也可能更容易恢复。Ch24 用像素平均和输入缩放说明原因。CS 宽表 386 条，经主题和机构日切后审完 17 个家族（16 项首发、1 项重要修订；深入 4、标准 13），两项合写一处，Ch32 已有覆盖一项，其余 14 项仅报告。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 全响应 1492 条按 pubDate 转北京时间取本窗；无匹配条目 | 已检查 | 仅公开流 |
| SRC-ANTHROPIC | Research、News 首屏与 sitemap 对齐发布字段，按本窗找模型及对齐；同期目录存档未命中 | 受阻 | 无逐日完整目录 |
| SRC-GOOGLE-AI | [Research Atom](https://blog.research.google/feeds/posts/default?published-min=2022-12-30T16:00:00Z&published-max=2023-01-30T16:00:00Z&max-results=100) 4/4 按 published 转北京时间，无同日博文；[DeepMind 存档](https://web.archive.org/web/20230124223413id_/https://www.deepmind.com/blog) 首项为上年 12 月；[Pubs](https://web.archive.org/web/20230130172022id_/https://research.google/pubs/) 为动态目录 | 受阻 | 博客以外未恢复逐日论文索引 |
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
| SRC-ARXIV | [cs/new 公告存档](https://web.archive.org/web/20230127101721id_/https://arxiv.org/list/cs/new) 新稿/交叉/替换 224/34/128，单页到末项；按三栏日期，非提交或抓取日 | 已检查 | 只覆盖所列主题 |

按 cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 主类或交叉标签，在题名、所附摘要和备注中查 language model、Transformer、prompting、预训练、视觉语言与扩散、GPU 并行及修正信号，结合标题补查优化、状态、检索与控制。按 ID 合并；宽表仅供查漏。编号对应当日存档。

筛选记录：#14、21、77、188 医学或分子专项，#53 传统规划，#55 已见 NeurIPS 2022 ENLSP 工坊，#128 汇总反向扩散推导，未指出现有解释需修正；#210 相对 ICCV 旧稿增加特征空间约束，但只验证深度估计与分割间的跨域映射，不改变现有基座迁移选择。#238 在线 Lasso 的稀疏性不直接决定模型权重剪枝。替换 #260 通用解析器、#282 拼写、#308 既有学位论文未改变主线判断；#341 为清单外 cs.FL/DM 的排印小误。#295 的持续观测隐私界常数与 #329 时序增强证明变动不涉及本窗大模型机制，#320、338、348、367 未见重要修订说明。#366 注明新增定量证据，复核后补入。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Towards a Unified Model for Generating Answers and Explanations in Visual Question Answering](https://arxiv.org/html/2301.10799v1) | 2023-01-27 | 解释生成与答题共训后如何比较；2 + 1 + 2 = 5 | 标准完成 | 仅报告：参考文本重叠不等解释忠实 |
| [Flexagon: A Multi-Dataflow Sparse-Sparse Matrix Multiplication Accelerator for Efficient DNN Processing](https://arxiv.org/html/2301.10852v1) | 2023-01-27 | 稀疏乘法的数据流选择由非零分布约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：周期仿真不证明硬件实绩 |
| [SuperFed: Weight Shared Federated Learning](https://arxiv.org/html/2301.10879v1) | 2023-01-27 | 子网权重重叠时聚合对象变成参数而非整网；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受客户端采样和子网族限制 |
| [Causal Reasoning of Entities and Events in Procedural Texts](https://arxiv.org/html/2301.10896v1) | 2023-01-27 | 把实体状态写入程序式提示来检验事件推理；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定 CREPE 与提示构造 |
| [Joint action loss for proximal policy optimization](https://arxiv.org/html/2301.10919v1) | 2023-01-27 | 联合动作与逐分量裁剪并不等价；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：TRAIN-PPO [Ch32](../../../../books/part-04-training-system/32-ppo.md) 正反优势与联合动作 |
| [Partial advantage estimator for proximal policy optimization](https://arxiv.org/html/2301.10920v1) | 2023-01-27 | 采样截断点与用于更新的样本终点分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：价值偏差与有效样本量未必同向 |
| [SparDA: Accelerating Dynamic Sparse Deep Neural Networks via Sparse-Dense Transformation](https://arxiv.org/html/2301.10936v1) | 2023-01-27 | 动态稀疏能否摊销重排与建索引；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定具体稀疏模式与设备 |
| [On the Importance of Noise Scheduling for Diffusion Models](https://arxiv.org/html/2301.10972v1) | 2023-01-27 | 区分输入幅度变化与功率信噪比变化；2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 输入缩放 |
| [PerfSAGE: Generalized Inference Performance Predictor for Arbitrary Deep Learning Models on Edge Devices](https://arxiv.org/html/2301.10999v1) | 2023-01-27 | 图级成本学习需要声明硬件和设计空间；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不从抽样图推出任意设备精度 |
| [simple diffusion: End-to-end diffusion for high resolution images](https://arxiv.org/html/2301.11093v1) | 2023-01-27 | 平均后有效信噪比决定高分辨率日程起点；2 + 2 + 3 = 7 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 分辨率推导 |
| [Vision-Language Models Performing Zero-Shot Tasks Exhibit Gender-based Disparities](https://arxiv.org/html/2301.11100v1) | 2023-01-27 | 概念内差异会被跨类别均值抵消；2 + 1 + 2 = 5 | 标准完成 | 仅报告：标注与共现实例限定 |
| [Explaining Visual Biases as Words by Generating Captions](https://arxiv.org/html/2301.11104v1) | 2023-01-27 | 为错例提出可检验的文字分组；2 + 1 + 2 = 5 | 标准完成 | 仅报告：描述器也会带入先验 |
| [Understanding Finetuning for Factual Knowledge Extraction from Language Models](https://arxiv.org/html/2301.11293v1) | 2023-01-27 | 微调改进可能掩盖实体频率偏移；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定关系、实体与训练分布 |
| [DetectGPT: Zero-Shot Machine-Generated Text Detection using Probability Curvature](https://arxiv.org/html/2301.11305v1) | 2023-01-27 | 检测依赖打分模型和扰动分布；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线区分度不认证作者 |
| [LoRaLay: A Multilingual and Multimodal Dataset for Long Range and Layout-Aware Summarization](https://arxiv.org/html/2301.11312v1) | 2023-01-27 | 文档布局能否利用取决于可读上下文；2 + 1 + 2 = 5 | 标准完成 | 仅报告：公开文档与特定摘要骨干 |
| [Joint Training of Deep Ensembles Fails Due to Learner Collusion](https://arxiv.org/html/2301.11323v1) | 2023-01-27 | 集成损失下降不证明成员可独立工作；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定损失与网络，不等于专家路由 |
| [Parsel: A (De-)compositional Framework for Algorithmic Reasoning with Language Models · 2212.10561v2](https://arxiv.org/html/2212.10561v2) | 2023-01-27 | 重要修订：改从题面出发检验分解与实现重组；不重复评分 | 深入完成 | 仅报告：生成预算相同不能推出等验证成本优势 |

## 4. 证据与知识整合

以下限定于作者原文的对照或推导，不声称复现、代码验证或线上 SLO。

### [Towards a Unified Model for Generating Answers and Explanations in Visual Question Answering](https://arxiv.org/html/2301.10799v1)

2301.10799v1。表 1–3。在 OFA 上用不同提示共享编码解码器，对照分别训练回答与给定答案生成解释。A-OKVQA 固定可比的答对样本后，联合模型解释与参考更接近。需额外理由标注；错误答案的流畅理由也能赢得高 n-gram 分。

### [Flexagon: A Multi-Dataflow Sparse-Sparse Matrix Multiplication Accelerator for Efficient DNN Processing](https://arxiv.org/html/2301.10852v1)

2301.10852v1。图 2、12。沿共享维配对时可做内积归约，也可先生成多路带索引的部分和再合并，MRN 让同一棵树切换角色。八种网络的仿真中，三种固定数据流对照没有一种始终最快。配置、索引和分层缓存占资源，不能由仿真直接给出真实部署收益。

### [SuperFed: Weight Shared Federated Learning](https://arxiv.org/html/2301.10879v1)

2301.10879v1。算法 1–2、图 2。向不同客户端分发共享子网，按实际更新到某参数的客户端聚合；要全量替换还需有人训练最大子网。对独训多套 FedAvg，MaxNet 在所测任务中可接近其结果，任务变难时优势收窄。覆盖大子网仍要传输，不能说任意架构都能常数代价训练。

### [Causal Reasoning of Entities and Events in Procedural Texts](https://arxiv.org/html/2301.10896v1)

2301.10896v1。表 2–5。将步骤、事件与中间变量写成层次结构，用 Codex 对照平铺变量与嵌套表示，后者较优；给定真实状态变化另测的是条件推理。构造步骤和提供状态均有成本，不能把换模型、提示、额外事实混为代码格式自身收益。

### [Joint action loss for proximal policy optimization](https://arxiv.org/html/2301.10919v1)

2301.10919v1。式 3–4、11–15、图 5。联合比率对各分量的乘积裁剪；改为分别裁剪再混合，某分量不再直接关掉所有项，也改变了替代目标。作者在 MuJoCo 的单独分量目标并不稳定胜出，混合另需调权，不能直接套到语言轨迹。

须限定原文的越界说法：PPO 取两个目标较小者。优势为正而比率低于下界时，未截项更小，仍可推动比率上升；负优势且高于上界同理。Ch32 已给出两侧反例及联合动作共享优势条件，不能把越界计数当作零梯度比例。

### [Partial advantage estimator for proximal policy optimization](https://arxiv.org/html/2301.10920v1)

2301.10920v1。图 1、3–5。保留末段奖励和价值供前面各步计算 GAE，却只用靠前的样本更新策略，使尾端自举误差传播到它们时已衰减。Ant-v3 中固定时长扫描采样长度和保留量，部分组合优于全留；丢样本与多采轨迹都要付费，真实终止也不同于人为截断。

### [SparDA: Accelerating Dynamic Sparse Deep Neural Networks via Sparse-Dense Transformation](https://arxiv.org/html/2301.10936v1)

2301.10936v1。表 1、图 4–6。正文 SparDA（摘要称 Spider）在允许同步置换的维度上重排非零项，形成可用稠密核处理的块，输出仍须保持对应关系。Longformer 在 V100 上与专用核和 Triton 路径对照，后者建索引可在所有编码层间摊销，在长度 2048 的比较中仍有额外开销；长度 4096 时 PyTorch-S 在该配置下显存不足，不能当成有延迟读数的基线。逐层换模式或索引复用更少时，需重新计入转换与工作区。

### [On the Importance of Noise Scheduling for Diffusion Models](https://arxiv.org/html/2301.10972v1)

2301.10972v1。图 4–5、表 3–4。固定输入比较日程，再固定日程改变输入。在 ImageNet 条件生成的 RIN 实验中，较小输入系数在高分辨率上可获益，却在较低分辨率上反退，不能一路减小。不同分辨率预算不完全匹配，不作跨配置效率归因。

摘要的 log b 不能不注明约定地搬到功率比。若只将干净输入乘 b>0，噪声不变，幅度比乘 b，功率比乘 b²。正文图 4 的混合式还改变总方差。Ch24 补明这一区别，避免把平移比例当成训练等价。

### [PerfSAGE: Generalized Inference Performance Predictor for Arbitrary Deep Learning Models on Edge Devices](https://arxiv.org/html/2301.10999v1)

2301.10999v1。表 2–3、6。将 TFLite 图与节点属性交给图模型，分别监督延迟、能耗或内存。EdgeDLPerf 比较逐空间训练与合并多个空间训练，统一模型可跨所测设计空间预测；小空间样本不足仍是限制。每个平台都需真机标注，混合训练后的分项测试不是从未见过的新硬件测试。

### [simple diffusion: End-to-end diffusion for high resolution images](https://arxiv.org/html/2301.11093v1)

2301.11093v1。§3 图 3、6 与式 4–5。对 s×s 像素平均，独立同方差噪声的方差变为原来的 1/s²，若局部颜色近似不变，相同低频结构更易辨认。故可按参考边长与目标边长之比的平方降低逐像素功率信噪比。噪声相关、纹理相消都会破坏这一推理。与 #88 一起写入 Ch24，区分输入尺度与调整日程。

表 2、3、6。ImageNet 128 和 256 的平移余弦日程优于原对照，参考 32 与 64 仍有差别。高分辨率特征图也有显存代价；128 实验仅在低分辨率路径做 dropout 优于从输入尺度就做，额外多尺度损失在低分辨率还能反退。因此整套配方不能归因于日程一项。

### [Vision-Language Models Performing Zero-Shot Tasks Exhibit Gender-based Disparities](https://arxiv.org/html/2301.11100v1)

2301.11100v1。图 1–2。在 Visual Genome 上按图中人物的感知性别和共现概念分组，对照 CLIP、Detic、LSeg。平均 AP 差距可小于若干概念内部的差异，置信度校准也会分化。需额外分组标注，不能把感知标签当身份或将相关解释成文本侧单独致因。

### [Explaining Visual Biases as Words by Generating Captions](https://arxiv.org/html/2301.11104v1)

2301.11104v1。表 2。先从错图字幕提取关键词，再以图文相似度比较类别内外错误分布。以 Waterbirds 等已知背景关联作检查，对照 ERM 和 GDRO 得到不同的错例线索。字幕生成和二次编码都要付费；词与错误同现不能代替干预验证。

### [Understanding Finetuning for Factual Knowledge Extraction from Language Models](https://arxiv.org/html/2301.11293v1)

2301.11293v1。图 2–4、表 4。按训练和测试实体重合度划分，比较 T5 微调和零样本预测。重合时任务适配有益，失配时模型偏向训练常见答案，甚至压过适配收益。混合原模型输出可缓和偏移，但要再算一条分支，不能据此判定知识被删除。

### [DetectGPT: Zero-Shot Machine-Generated Text Detection using Probability Curvature](https://arxiv.org/html/2301.11305v1)

2301.11305v1。表 1、图 4–6。比较原段落与多份局部填补变体在目标模型下的对数概率，以相对差异作为局部曲率线索。相对单次似然法在测试集中有收益，域内监督检测仍可能更强；替代打分器与生成器不匹配也会变差。需多次扰动和评分，AUROC 不能给出部署阈值的误报率或个人归属。

### [LoRaLay: A Multilingual and Multimodal Dataset for Long Range and Layout-Aware Summarization](https://arxiv.org/html/2301.11312v1)

2301.11312v1。表 3–4、图 1。将版面位置接入长文摘要，arXiv-Lay、PubMed-Lay 上 BigBird-Pegasus 的 ROUGE-L 有改善，普通 Pegasus 未获同样收益，LED 增量也小。版面抽取与从头学习新表示有成本，测试不是直接读页面像素或事实忠实度。

### [Joint Training of Deep Ensembles Fails Due to Learner Collusion](https://arxiv.org/html/2301.11323v1)

2301.11323v1。图 2–6。单独训练再组合与直接最小化平均预测损失相比，后者允许成员误差在训练样本上抵消。测试移除部分成员看 MSE，联合组更依赖共同出场；CIFAR-10/100 的 ResNet 对照中纯联合的测试损失较差。折中权重需重调，不能把输出差异一律当有效多样性。

### [Parsel: A (De-)compositional Framework for Algorithmic Reasoning with Language Models · 2212.10561v2](https://arxiv.org/html/2212.10561v2)

[原稿](https://arxiv.org/html/2212.10561v1)从已有 APPS 解答逆译，不能判断只给题面能否解题。2212.10561v2 图 1、8 及附录 J 直接从竞赛级题面生成高层方案，Codex 将方案译为函数说明、依赖与约束，再分别采样实现、重组并运行测试。同一批高层方案直接译成 Python 的小样本消融表现较差，支持在这类任务上继续比较中间表示。但 pass@n×k 里的 n 份规格、每份 k 组实现不等于只测 n×k 次：两个函数各有两个实现就可能配出四组，验证工作量取决于依赖和剪枝。直接翻译消融只抽取 100 题，未对齐完整搜索及执行成本；不由此断言等预算下分解普遍优于直接生成，也不据此更改 Ch66 对采样覆盖与验证的区分。

## 5. 缺口与下一步

终态保留项：§2 中 Anthropic、Google、Meta、Moonshot、智谱、Seed、文心、MiniMax 的入口只支持所列可见范围。当前目录、同期存档或官方变更接口未能还原完整当日发布，无法据此排除遗漏；若取得任一对应日期的官方目录、公告或带日期的原稿，只定点重开该源和关联判断。腾讯混元仅待用户解除暂停后再查当日研究列表。上述限制不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：jan_b（非作者）

结论：通过

核对机构与公告停止位置、全部 17 项准入、证据及处置，核 Ch24 写后衔接和 Ch32 既有覆盖。复读 #14、21、53、55、77、128、188、210、238、260、282、295、308、320、329、338、341、348、366、367 共 20 项；据 #366 的新增定量信号补审 Parsel，区分生成与验证开销，并校正 #341、295、329 与 SparDA 显存反例。未逐项复读其余宽表，未复现实验。 V3 单份校验通过。
