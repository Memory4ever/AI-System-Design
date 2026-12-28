# Daily Research — 2023-01-25

**规范：** V3
**窗口：** 2023-01-24 ～ 2023-01-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:59:05+08:00

## 1. 结论

共享骨干不意味着每个位置都该互相读取。Ch23 补充多层融合如何绕过单层隔离。公告宽表 589 项，按主题筛选后审完 14 个家族，3 项深入、11 项标准；1 项整合，2 项已有覆盖，11 项仅报告。另核实 Dr.Spider 的核心评测在本窗前已公开。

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
| SRC-ARXIV | [cs/new 公告存档](https://web.archive.org/web/20230124091738id_/https://arxiv.org/list/cs/new) 新稿/交叉/替换 308/67/214，单页到末项；按三栏日期，非提交或抓取日 | 已检查 | 只覆盖所列主题 |
| SRC-OPENREVIEW | 复核 Dr.Spider 的两份论坛快照及 [ICLR 匿名在审稿](https://openreview.net/references/pdf?id=lKAij3uWtx)的首页与摘要 | 已检查 | 限 #63 的早稿归属 |
| 表外：[ICLR 2023 目录](https://iclr.cc/static/virtual/data/iclr-2023-orals-posters.json) | 同一论坛 ID 对读[评审规则](https://iclr.cc/Conferences/2023/CallForPapers)、[公开讨论期](https://iclr.cc/Conferences/2023/AuthorGuide)与[通知日](https://iclr.cc/Conferences/2023/Dates)，仅核 #63 | 已检查 | 非逐稿发布时间 |
| 表外：[PMLR](https://proceedings.mlr.press/v216/gao23a.html) | 核 #89 的后续正式版本，仍据本窗 v1 | 已检查 | 无 |

按 cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 主类或交叉标签，在题名、所附摘要和备注中查 language model、Transformer、prompting、预训练、视觉语言与扩散、GPU 并行及修正信号，结合标题补查优化、状态、检索与控制。按 ID 合并；宽表仅供查漏。编号对应当日存档。

筛选记录：#3 材料发现、#5 科教评分、#170 视觉双任务与 #198 小样本比赛无通用模型取舍。#75、102 已见 2022 出版；#107 的句法模块可拟合向量，未干预原模型来辨别内部计算路径；#109 和 #111 只校情绪分类关联和机翻代理，#127 用榜单组合成绩不拆定位模块；#147 综述、#155 气象与 #216 地学不扩扫。修订 #220 背包引理、#384 极小网络集合、#435 医学联邦均无本项目已采用命题变更；#451 ROUGE 修正明示结论未变，#574 作者拼写。#497、560、582 等不从版本号推断实质修正。另见[替换栏排除依据](../_sources/daily-20230125/screening.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Is ChatGPT A Good Translator? A Preliminary Study](https://arxiv.org/html/2301.08745v1) | 2023-01-24 | 固定提示再拆语对和测试域；2 + 1 + 2 = 5 | 标准完成 | 仅报告：早期服务版本与小样本 |
| [Phoneme-Level BERT for Enhanced Prosody of Text-to-Speech with Grapheme Predictions](https://arxiv.org/html/2301.08810v1) | 2023-01-24 | 只输入音素也能用字形作训练信号；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定合成器与朗读人口 |
| [Unifying Structure Reasoning and Language Model Pre-training for Complex Reasoning](https://arxiv.org/html/2301.08913v1) | 2023-01-24 | 从上下文提取结构查询共同预训练；2 + 1 + 2 = 5 | 标准完成 | 仅报告：取决于结构抽取与问答数据 |
| [Time-Conditioned Generative Modeling of Object-Centric Representations for Video Decomposition and Prediction](https://arxiv.org/html/2301.08951v1) | 2023-01-24 | 分离视角变化与对象属性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成相机轨迹，非动作模型 |
| [SuperScaler: Supporting Flexible DNN Parallelization via a Unified Abstraction](https://arxiv.org/html/2301.08984v1) | 2023-01-24 | 模型变换与时空调度分开后按依赖补通信；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：TRAIN-DISTRIBUTED-TRAINING [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) 布局转换与符号工作量 |
| [Learning Open-vocabulary Semantic Segmentation Models From Natural Language Supervision](https://arxiv.org/html/2301.09121v1) | 2023-01-24 | 图文对齐怎样提供区域监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告：共享实体筛选限定训练分布 |
| [Unifying Synergies between Self-supervised Learning and Dynamic Computation](https://arxiv.org/html/2301.09164v1) | 2023-01-24 | 稠密和带门子网共用自监督训练；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小型视觉骨干，未证明服务延迟 |
| [Summarize the Past to Predict the Future: Natural Language Descriptions of Context Boost Multimodal Object Interaction](https://arxiv.org/html/2301.09209v1) | 2023-01-24 | 用动作文字替换一段视频特征；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受字幕质量与动作长尾限制 |
| [An Empirical Study of Metrics to Measure Representational Harms in Pre-Trained Language Models](https://arxiv.org/html/2301.09211v1) | 2023-01-24 | 比较不同偏差度量能否互换；2 + 1 + 2 = 5 | 标准完成 | 仅报告：依赖语料、人口与指标 |
| [MEMO : Accelerating Transformers with Memoization on Big Memory Systems](https://arxiv.org/html/2301.09262v1) | 2023-01-24 | 跨样本近似复用注意力概率而非精确 KV；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：INFER-KV-CACHE [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) AttMemo 概率矩阵分支 |
| [StyleGAN-T: Unlocking the Power of GANs for Fast Large-Scale Text-to-Image Synthesis](https://arxiv.org/html/2301.09515v1) | 2023-01-24 | 一次前向生成与文本控制之间的取舍；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定特定生成器与代理分数 |
| [Learning to View: Decision Transformers for Active Object Detection](https://arxiv.org/html/2301.09544v1) | 2023-01-24 | 让检测结果反过来决定下一观察点；2 + 1 + 2 = 5 | 标准完成 | 仅报告：室内仿真与固定检测器 |
| [Zorro: the masked multimodal transformer](https://arxiv.org/html/2301.09595v1) | 2023-01-24 | 共享参数和隔离单模态样本信息是两件事；2 + 2 + 3 = 7 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)「共享表示的收益」 |
| [Efficient Language Model Training through Cross-Lingual and Progressive Transfer Learning](https://arxiv.org/html/2301.09626v1) | 2023-01-24 | 用小目标语模型为大模型的换词表迁移搭桥；2 + 1 + 2 = 5 | 标准完成 | 仅报告：依赖跨语言共享词项和现成小模型 |

## 4. 证据与知识整合

以下限定于作者原文的对照或推导，不声称复现、代码验证或线上 SLO。

### [Is ChatGPT A Good Translator? A Preliminary Study](https://arxiv.org/html/2301.08745v1)

2301.08745v1。表 2–6。先在 Flores-101 中英方向比较三种提示，再看十二个翻译方向。高资源欧洲语对与商用系统接近，低资源或语距大时落后；Reddit 和医学摘要也不如商用对照。分层测试有额外采样成本，不能将语种、领域及未知训练覆盖混成一项模型能力。

### [Phoneme-Level BERT for Enhanced Prosody of Text-to-Speech with Grapheme Predictions](https://arxiv.org/html/2301.08810v1)

2301.08810v1。表 1–3。按词遮音素，联训字形预测，供 StyleTTS 读取上下文。LJSpeech 同分布自然度未见显著增益，分布外英语听评更好，去字形损失仍强于无 BERT。需音素与字形对齐，不能把收益全归给辅助目标。

### [Unifying Structure Reasoning and Language Model Pre-training for Complex Reasoning](https://arxiv.org/html/2301.08913v1)

2301.08913v1。§方法、表 3–4。用上下文向量初始化实体区域，把关系路径和交集变成盒表示上的查询。2WikiMultiHopQA 上往 RoBERTa 中分别加入三元组、两跳路径和交汇结构可改善联合指标；只用一成任务样本时，相比自身全量训练有退化，但仍优于同等一成样本的 RoBERTa。须构造结构标注，非开放推理保证。

### [Time-Conditioned Generative Modeling of Object-Centric Representations for Video Decomposition and Prediction](https://arxiv.org/html/2301.08951v1)

2301.08951v1。表 1、图 3–5。时间条件高斯过程补视角，槽注意力维护对象，用重组与遮挡检验两者分工。对比 MulMON 等，SHOP 物体分离较好，CLEVR-SIMPLE 上不占同样优势。多视角推断与轨迹先验有成本，重建遮挡物不证明在行动下可预测。

### [SuperScaler: Supporting Flexible DNN Parallelization via a Unified Abstraction](https://arxiv.org/html/2301.08984v1)

2301.08984v1。图 11–12。先决定算子变换和执行位置，再比较生产者与消费者的副本、同形数值分量和沿维度切开的分片。例中归约数值分量后再 all-to-all 改轴；若误把部分和当副本，形状合法仍会漏值。Ch36 已分别给出合法布局、跨边界重分布和 replica/partition/partialsum 推导。

作者的弱扩展对照随设备数增大模型。Swin 单机高速域与 Megatron-LM、DeepSpeed 相近，跨机时不同显存需求也改变必须使用的并行度；不能只归给通信搜索。策略生成和通信物化也有成本，单迭代图不覆盖跨步调度，拿不到掩码值就不能自动推 token 依赖。

### [Learning Open-vocabulary Semantic Segmentation Models From Natural Language Supervision](https://arxiv.org/html/2301.09121v1)

2301.09121v1。表 3。用槽把像素编成组，依据组预测配文中遮掉的实体，跨图再约束同一实体的掩码。相对仅整图对比，补实体预测改善 VOC 与 Context。需筛语料、匹配区域；不能把不同预训练集规模直接换算成训练效率。

### [Unifying Synergies between Self-supervised Learning and Dynamic Computation](https://arxiv.org/html/2301.09164v1)

2301.09164v1。表 4、6。让同一编码器以开启和关闭门控的两条路径参与训练，另付门控和稀疏约束代价。在 CIFAR-100、STL-10 的近邻评价下，单一共享编码器的 VICReg-Dual 能胜过两套 ResNet-18 分开的设置；操作数预算并不包含门控调度与实际延迟。

### [Summarize the Past to Predict the Future: Natural Language Descriptions of Context Boost Multimodal Object Interaction](https://arxiv.org/html/2301.09209v1)

2301.09209v1。§4.3、图 4–5。先生成历史描述、摘要，再与当前帧融合。Ego4D 上在不同上下文长度下，名词与动作联合 mAP 优于视频特征分支；尾部接触时间区间波动。描述器仍需读帧，省下的下游输入不代表端到端更省，也可能漏掉轨迹细节。

### [An Empirical Study of Metrics to Measure Representational Harms in Pre-Trained Language Models](https://arxiv.org/html/2301.09211v1)

2301.09211v1。§4.4。比较隐性有害句与中性句的语言建模似然，以秩检验量化偏向。自编码器组中与部分性别刻板印象度量负相关，自回归组与 Regard 等呈正相关。要维护配对语料并复核分类器偏差，跨模型相关不能证明加深网络能消除偏见。

### [MEMO : Accelerating Transformers with Memoization on Big Memory Systems](https://arxiv.org/html/2301.09262v1)

2301.09262v1。§2、5.4，图 10、12。对输入构造检索表示，匹配相似样本在该层的注意力概率矩阵，仍乘本次 V。选择器要把命中时可能省去的算力与必付的查找、映射和搬运对账。错配不只是缓存未命中，而是可能直接改变结果。

作者改变库大小、批量、序列长度和复用激进程度，与不复用相比更激进时可能损失更多精度，保守设置下 DeBERTa 也有小幅反向波动。不能由命中率担保质量或净提速；低重用时回退原始计算。Ch45 已讲近邻不等价、矩阵二次存储和检索开销，后版模型与读数不倒填初稿。

### [StyleGAN-T: Unlocking the Power of GANs for Fast Large-Scale Text-to-Image Synthesis](https://arxiv.org/html/2301.09515v1)

2301.09515v1。§4.2 和截断样例。对抗生成器额外做强 CLIP 引导的训练阶段，推理时缩小随机变化能提高文本匹配分数，却压低同一提示下的多样性。与蒸馏扩散的 FID–CLIP 曲线相比有竞争力，仍落后于 eDiff-I；不能从前向次数推算同等质量服务成本。

### [Learning to View: Decision Transformers for Active Object Detection](https://arxiv.org/html/2301.09544v1)

2301.09544v1。表 I。用离线示范训练 Decision Transformer 再上线探索，以检测得分作奖励。对照离线策略和随机起始数据，以轨迹精度、召回另查代理得分；所测在线策略受益。额外交互并非免费，换检测器或场景后奖励未必反映真实覆盖。

### [Zorro: the masked multimodal transformer](https://arxiv.org/html/2301.09595v1)

2301.09595v1。§3 图 2。不仅要拦音视频直接互读，还须拦先合并再回流的路径；单模态读出也不读融合状态。否则对比特征能带上另一端信息，训练时匹配不再要求学到独立检索能力。Ch23 用固定画面、替换声音给出诊断，保留混合位置的额外开销。

§4.5 表 3。AudioSet 的 ViT 对照中，输入级融合及允许回流的瓶颈变体在对比训练下坍缩，监督训练却可用。独立双流在自监督双模态读数上还略占优；瓶颈变体不等同完整复现原方案，不把方向性掩码解释为普遍更优。

### [Efficient Language Model Training through Cross-Lingual and Progressive Transfer Learning](https://arxiv.org/html/2301.09626v1)

2301.09626v1。图 1–3。利用重叠词项与小模型邻域初始化新词嵌入，非嵌入权重沿用大源模型。德语 GPT2-XL 按消耗 token 比验证困惑度，优于随机初始化和 WECHSEL；BLOOM 对照没有同等完整的基线。小模型训练和词表转换不是免费的，邻域重合度也会随语种改变。

## 5. 缺口与下一步

终态保留项：§2 中 Anthropic、Google、Meta、Moonshot、智谱、Seed、文心、MiniMax 的入口只支持所列可见范围。当前目录、同期存档或官方变更接口未能还原完整当日发布，无法据此排除遗漏；若取得任一对应日期的官方目录、公告或带日期的原稿，只定点重开该源和关联判断。腾讯混元仅待用户解除暂停后再查当日研究列表。上述限制不用于正面证据、Books 或无遗漏断言。

窗外早稿（#63）：[Dr.Spider 论坛存档](https://web.archive.org/web/20230327200150id_/https://openreview.net/forum?id=Wc5bmZZU9cy)中，`forumNote.id=Wc5bmZZU9cy`，`readers=["everyone"]`，[公开字段 odate](https://docs.openreview.net/getting-started/frequently-asked-questions/how-do-i-locate-the-date-a-submission-is-made-public.md) 为 `1664468100000`，对应北京时间 2022-09-30。投稿此后有修改，但 [2022-11-05 存档](https://web.archive.org/web/20221105062902id_/https://openreview.net/forum?id=Wc5bmZZU9cy) 已载明对数据库、自然语言问题和 SQL 的 17 类扰动。总体和最难扰动的降幅分别为 14.0% 和 50.7%，与在审稿及 [2301.08881v1](https://arxiv.org/abs/2301.08881v1) 的摘要一致。数字仅用于识别同一评测。未见本窗实质修订，不重复计入候选或 Books。若处理原窗口，再核是否存在更早正文。

## 6. 复核

复核者：jan_c（非作者）

结论：通过

核机构窗口、三栏至 #589、14 项 v1 关键证据及处置、Ch23 写后与 Ch36、45 既有论证；抽查 #3、5、107、170、198 与 #220、384、435、451、573、574 等修订信号，保留 #63 日期限制。澄清 #74 的退化参照，未复读全部附件。 V3 单份校验通过。

补核（2026-12-27T22:40:14+08:00）：late_audit 核对 #63 两次论坛快照及在审稿，确认投稿开放日及 11 月已公开的评测内容。原保留项仅余是否存在更早正文的问题，不影响本窗去重。独立复核和 V3 校验通过。
