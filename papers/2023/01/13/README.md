# Daily Research — 2023-01-13

**规范：** V3
**窗口：** 2023-01-12 ～ 2023-01-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:00:31+08:00

## 1. 结论

能恢复原答案的位置不一定适合写入新答案；外存带来的理论计算能力同样依赖接口而非模型名称。CS 公告 315 个不同 ID，12 类并集 233 项，按主题及机构来源筛选后 15 个候选家族，深入 2、标准 13，均完成审阅。Ch16 补入选层限制，Ch37、Ch78 各已有覆盖一项，其余 12 项仅报告。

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
| SRC-ARXIV | [当日 CS 三段公告及筛选](../_sources/daily-20230113/DISCOVERY.md)；按清单 12 类查模型、训练、推理、平台与 Agent，查完当日列表 | 已检查 | 仅限主题切片 |
| 表外：[ACL Anthology](https://aclanthology.org/2022.findings-emnlp.48/) | 仅核 FADE 的 EMNLP 2022 同名早稿 | 已检查 | 无 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ORBIT: A Unified Simulation Framework for Interactive Robot Learning Environments · 2301.04195v1](https://arxiv.org/html/2301.04195v1) | 2023-01-12 | 低频策略动作不等于执行器指令；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两个部署示例不构成实时保证。 |
| [Does Localization Inform Editing? Surprising Differences in Causality-Based Localization vs. Knowledge Editing in Language Models · 2301.04213v1](https://arxiv.org/html/2301.04213v1) | 2023-01-12 | 局部恢复强不等于该层权重容易改写；3 + 2 + 2 = 7 | 深入完成 | 整合：MODEL-FFN [Ch16](../../../../books/part-02-model/16-feed-forward-mlp.md)，激活干预、权重编辑与长期维护。 |
| [A Multi-Modal Geographic Pre-Training Method · 2301.04283v1](https://arxiv.org/html/2301.04283v1) | 2023-01-12 | 缺失辅助模态可能与观察结果为空混淆；2 + 1 + 2 = 5 | 标准完成 | 仅报告：训练和测试缺失率同变。 |
| [TAPS: Topology-Aware Intra-Operator Parallelism Strategy Searching Algorithm for Deep Neural Networks · 2301.04285v1](https://arxiv.org/html/2301.04285v1) | 2023-01-12 | 按链路分层定价可改变分片与重分布选择；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：TRAIN-TENSOR-PARALLEL [Ch37](../../../../books/part-04-training-system/37-tensor-parallel.md)，层时延与二维分组。 |
| [Dual Learning for Large Vocabulary On-Device ASR · 2301.04327v1](https://arxiv.org/html/2301.04327v1) | 2023-01-12 | 双向伪标的流式识别收益与内部语言分数耦合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：额外语料与训练预算不能忽略。 |
| [Counteracts: Testing Stereotypical Representation in Pre-trained Language Models · 2301.04347v1](https://arxiv.org/html/2301.04347v1) | 2023-01-12 | 反例提示评测混入语序与句法线索；2 + 1 + 2 = 5 | 标准完成 | 仅报告：完形偏好不代表行为公平。 |
| [Multimodal Inverse Cloze Task for Knowledge-based Visual Question Answering · 2301.04366v1](https://arxiv.org/html/2301.04366v1) | 2023-01-12 | 邻接图文可为跨模态检索提供弱监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖下游微调与具体邻接分布。 |
| [CoSPLADE: Contextualizing SPLADE for Conversational Information Retrieval · 2301.04413v1](https://arxiv.org/html/2301.04413v1) | 2023-01-12 | 用消歧改写监督稀疏表示，首轮检索不必生成改写文本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖规范答案和对话历史质量。 |
| [Multilingual Entity and Relation Extraction from Unified to Language-specific Training · 2301.04434v1](https://arxiv.org/html/2301.04434v1) | 2023-01-12 | 共享表示后按语种选择部分子模块，替代逐语独占；2 + 1 + 2 = 5 | 标准完成 | 仅报告：未拆开路由和容量影响。 |
| [Speech Driven Video Editing via an Audio-Conditioned Diffusion Model · 2301.04474v1](https://arxiv.org/html/2301.04474v1) | 2023-01-12 | 去掉显式地标后，前帧条件留下身份漂移风险；2 + 1 + 2 = 5 | 标准完成 | 仅报告：作者未单独隔离前帧反馈因果。 |
| [Learning to Exploit Temporal Structure for Biomedical Vision-Language Processing · 2301.04558v1](https://arxiv.org/html/2301.04558v1) | 2023-01-12 | 单帧语义与跨时变化对时间编码的需求不同；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限跨时图文表示，不作医疗推断。 |
| [Continual Few-Shot Learning Using HyperTransformers · 2301.04584v1](https://arxiv.org/html/2301.04584v1) | 2023-01-12 | 将上一次生成的 CNN 权重作为下一轮任务状态；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限任务序列不证明无限抗遗忘。 |
| [Memory Augmented Large Language Models are Computationally Universal · 2301.04589v1](https://arxiv.org/html/2301.04589v1) | 2023-01-12 | 固定窗口控制器可借助无界可写状态扩展计算能力；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：AGENT-TOOL-CALLING [Ch78](../../../../books/part-07-agent/78-tool-calling.md)，有限控制器与无界 tape。 |
| [Does progress on ImageNet transfer to real-world datasets? · 2301.04644v1](https://arxiv.org/html/2301.04644v1) | 2023-01-12 | 源域排名或增强收益不总能外推；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体数据集与模型配方决定迁移差异。 |
| [Modelling low-resource accents without accent-specific TTS frontend · 2301.04606v1](https://arxiv.org/html/2301.04606v1) | 2023-01-12 | 目标口音的部分特征不一定要求专属发音前端；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部声学特征不能证明整个发音系统可替代。 |

## 4. 证据与知识整合

以下为作者实验或推导，未作复现。质量对照不据以比较部署速度；未列硬件、精度、批量等不作跨配置推断，非在线负载不适用服务并发、生成长度与 SLO。

### [ORBIT: A Unified Simulation Framework for Interactive Robot Learning Environments · 2301.04195v1](https://arxiv.org/html/2301.04195v1)

图 3/6 中，控制器和执行器模型决定动作如何变为位置、速度或力矩；同一开柜任务用 PPO 比较不同控制器，五个种子报告奖励均值与波动。图 8/9 再区分 Franka 60 Hz 指令插值到 1000 Hz 与 ANYmal-D 50 Hz 策略配 200 Hz 执行器网络。前者需插值，后者需额外执行器建模；不是同平台延迟对照，也未据此验证安全。

### [Does Localization Inform Editing? Surprising Differences in Causality-Based Localization vs. Knowledge Editing in Language Models · 2301.04213v1](https://arxiv.org/html/2301.04213v1)

§4 表 1：从 CounterFact 取子集再筛 GPT-J 原先答对的 652 条。扰动主体后看各层跨 token 的最大恢复效应，另做 ROME 改写；用层号解释改写分数的 R² 为 0.947，单用恢复量 0.016，两者交互 0.948。多层原本已接近满分，不能由小增量证明无因果作用。图 6 与 §5 的 Fact Forcing 让目标更接近去噪，仍有弱增量。原章区分修改范围，现补上选层依据的限制：需付多层编辑和非目标回归成本，不由短英语事实判一般编辑。

### [A Multi-Modal Geographic Pre-Training Method · 2301.04283v1](https://arxiv.org/html/2301.04283v1)

§6.5 图 4、表 10 在 GeoTES 以地理编码器和文本交互。训练、开发和测试同步随机去掉一部分查询的地理上下文；少数查询保有上下文时反而受损，覆盖较高时能超过不用查询地理信息的训练。缺失与定位后没有对象很难区分，且另有随机上下文噪声；需额外采集和编码，不能从这里定缺失阈值。

### [TAPS: Topology-Aware Intra-Operator Parallelism Strategy Searching Algorithm for Deep Neural Networks · 2301.04285v1](https://arxiv.org/html/2301.04285v1)

图 2–4 为算子策略构图，边上计入重分布；§7 在同一搜索中切换通信量与拓扑成本。以双节点各 8 张 V100 的 nccl-tests 峰值为依据，假定同构且机内 60、机间 6 GB/s 全利用。图 5 单节点两者相同，跨节点部分配置预计代价较低，85% 是 AlexNet 一例，不是 Megatron 实测加速。已有正文已将消息量、有效带宽、组共享链路和实际未隐藏时延分开；还有求解成本，故不由代价模型改写选型。

### [Dual Learning for Large Vocabulary On-Device ASR · 2301.04327v1](https://arxiv.org/html/2301.04327v1)

§3–4、表 1、图 2：960 小时 LibriSpeech 监督之外追加 LibriLight 语音与文本，用 ASR 和 TTS 互给伪标。beam 8 下单做重建没有同样改善；双向加重建的无外部 LM 词错率更低，而进一步扣除内部 LM 分数后收益收窄。支持解码接口影响收益，不隔离未标音频的净贡献；摘要和正文的融合比例有出入，不取该数字。

### [Counteracts: Testing Stereotypical Representation in Pre-trained Language Models · 2301.04347v1](https://arxiv.org/html/2301.04347v1)

式 1、图 2–4 对照基础、无关和反例知识提示，在 WinoBias 派生的 2680 条提示上比较不同 top-k。无关知识下相对稳定，ALBERT 与 RoBERTa 的变化依赖位置和句法，BERT 没有同样明确的规律。需要按模板重复评分，不能断言反例已改写参数知识。

### [Multimodal Inverse Cloze Task for Knowledge-based Visual Question Answering · 2301.04366v1](https://arxiv.org/html/2301.04366v1)

图 2 用 Wikipedia/WIT 的句子和相邻图像构造伪问题与段落匹配。表 1、图 3 的 ViQuAE 检索中，交叉注意力模型有预训时比无预训好，但只做中间阶段会落后于 DPR，且线性融合也能接近早期交叉注意力。额外预训练与任务微调均有成本；相关段落标注不全，排名改善不能证明召回完备。

### [CoSPLADE: Contextualizing SPLADE for Conversational Information Retrieval · 2301.04413v1](https://arxiv.org/html/2301.04413v1)

式 5 后以 CANARD 人工改写的 SPLADE 向量为目标，训练带历史的查询表示。表 1 的 TREC CAsT 2021 上 flatContext 与人工消歧查询直接编码相比，Recall@500 为 77 对 68.8；裁短历史回答会损失信号。表 2 的 T5Mono 重排还有独立上下文与关键词成本，不能把端到端分数全部归给首轮。

### [Multilingual Entity and Relation Extraction from Unified to Language-specific Training · 2301.04434v1](https://arxiv.org/html/2301.04434v1)

§4.6 图 6–8 在 SMiLER 14 种语言上先拼接跨语句，再学习子模块选择。比无分支基线，逐语独立模块也能改善抽取；学习选择允许多种语言共用部分模块，避免直接配置 14 套，但仍有参数与路由成本。分布相似不能证明语系是共享的原因。

### [Speech Driven Video Editing via an Audio-Conditioned Diffusion Model · 2301.04474v1](https://arxiv.org/html/2301.04474v1)

图 1–3、表 2：按音频频谱和已有画面迭代去噪。GRID 单人模型仅留 4 段视频测试，支持有限重同步；多说话人训练后在未见身份上出现不一致。逐帧生成反复支付去噪成本，上帧误差积累是作者解释，不是已证实的唯一原因。

### [Learning to Exploit Temporal Structure for Biomedical Vision-Language Processing · 2301.04558v1](https://arxiv.org/html/2301.04558v1)

§4.5 表 4 比较四个随机种子。引入历史图像并分离静态与变化表征；去掉分解主要损害单图短语定位，去掉时间编码时冻结表示的时序分类下降。多帧读取、配准和训练均有额外成本；特定语料上的消融不能证明跨时变化来自目标对象而非采集条件。

### [Continual Few-Shot Learning Using HyperTransformers · 2301.04584v1](https://arxiv.org/html/2301.04584v1)

图 2–4 在 Omniglot、tieredImageNet 训练 2 至 5 个任务的超网络，递归读取权重和新支持集。相对固定嵌入 ConstPN，训练长度内较好，Omniglot 的早期任务有回升；类别增量时参与预测的类别越多准确率仍降。省回放不省元训练、权重生成与驻留。

### [Memory Augmented Large Language Models are Computationally Universal · 2301.04589v1](https://arxiv.org/html/2301.04589v1)

§2、4–6 和表 1：有限字母表、固定窗口、确定解码限制当前可区分状态。另置能无限增长的关联存储、可移动地址与精确读写，让有限指令串按当前状态和符号选择写回、移动和下一状态。只要每个局部转移正确，就能逐步保持模拟；作者列出 Flan-U-PaLM 540B 贪婪解码的 29 种输入，其中一个状态与读符号无关。条件写法更换后已有失败；未复跑模型。现有正文已区分有限系统乘积与外部可扩展状态；无界空间和任意多次读写不是生产预算，不能推导任意模型会写程序。

### [Does progress on ImageNet transfer to real-world datasets? · 2301.04644v1](https://arxiv.org/html/2301.04644v1)

图 1、§5.1–2：六个下游集上，ResNet-50 的两种增强都能改善 ImageNet，但 RandAugment 与 AugMix 的迁移收益不同。换用 CLIP 有局部反例，ViT-L/14 可在四个集合领先；预训数据、分辨率及线性探测后微调的预算也会变化。要付逐集调参和复测成本，不能反向断言源域提升无用。

### [Modelling low-resource accents without accent-specific TTS frontend · 2301.04606v1](https://arxiv.org/html/2301.04606v1)

§4.3–4.4 图 2、表 3：先做音色转换，再混合真实和合成语音训练。合成爱尔兰口音时分别用英式、美式前端，134 个相关语境中都观察到第三共振峰降低，斜率差异未达显著，不等于等效。多说话人训练另有自然度优势，仍需转换数据及主观评听。

## 5. 缺口与下一步

终态保留项：§2 中 Anthropic、Google、Meta、Moonshot、智谱、Seed、文心、MiniMax 的入口只支持所列可见范围。当前目录、同期存档或官方变更接口未能还原完整当日发布，无法据此排除遗漏；若取得任一对应日期的官方目录、公告或带日期的原稿，只定点重开该源和关联判断。腾讯混元仅待用户解除暂停后再查当日研究列表。上述限制不用于正面证据、Books 或无遗漏断言。

窗外：[FADE](https://aclanthology.org/2022.findings-emnlp.48/) 应按 2022 年实际公开窗口处理。[2301.04246](https://arxiv.org/abs/2301.04246) 本日 CS 公告 #23 只作跨入口去重，OpenAI 前一日已有报告，筛选见[01-12](../12/README.md) §5。

## 6. 复核

复核者：主协调者（非作者）

结论：通过

复核三栏和机构覆盖范围、15 项机制及处置，查定位与编辑原件、Ch16 写后边界及 Ch37 拓扑和 Ch78 外存条件。抽核 #5、10、35、81、127、138，追回有时钟、缺失条件及迁移对照的条目；未重读领域排除全集或复现。 V3 单份校验通过。
