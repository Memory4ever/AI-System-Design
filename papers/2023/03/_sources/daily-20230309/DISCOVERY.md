# 2023-03-09 Daily：发现与首批准入

唯一来源窗：北京时间 2023-03-08，UTC 2023-03-07 16:00:00 至 2023-03-08 16:00:00（不含右端）。本页是作者记录，不是独立复核。

## 原榜与范围

- [UTC 03-08 全 CS CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230308&to=20230308&filter=statuscode%3A200&output=json&fl=timestamp%2Coriginal) 返回多个档。实取 [02:04:08 原件](https://web.archive.org/web/20230308020408id_/https://arxiv.org/list/cs/new)与[02:12:38 对照](https://web.archive.org/web/20230308021238id_/https://arxiv.org/list/cs/new)，两者页头、三段均标 `Wed, 8 Mar 23`。共 560 条，New #1–297、Cross #298–339、Replace #340–560。只用第一份原件编号，不将抓取日当公告依据。缓存 `/tmp/asd-20230309-arxiv-0204.html`。
- [DataCite 公式定窗](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-03-07T16%3A00%3A00Z+TO+2023-03-08T15%3A59%3A59.999Z%5D&page%5Bsize%5D=650&page%5Bnumber%5D=1&sort=registered) 及实际下一页，650/108，共 758 个不同 DOI。只辅助身份、日期差错；它不是本窗新论文数。
- 限在语言模型学习/样例、训练资料溯源、多模态表示和生成、具身普通任务、训练与部署效率。用 language model、prompt、spelling consistency、diffusion、decision transformer、state space、offline RL、parameter-efficient、data documentation 等及同义表达定位；只对相关或有歧义者读完整题摘。宽榜不做逐条队列，剔除受限操作材料且不转交。Hunyuan 暂停未访问。

## 首批拟准入

以下保留已核原榜及 v1 题摘的作者发现判断，不代证据或 Books。[非作者独立准入](ADMISSION_COORDINATOR.md)已核 17 个 New 与 4 个影响性 Replace，正式取证和处置见[日报 §3/4](../../09/README.md#3-候选与判断)。候选无配额。

| 原榜 | 增量及关键约束 |
| --- | --- |
| #4 [DeFog](https://arxiv.org/abs/2303.03391v1) | MULTIMODAL-WORLD-MODELS：离线策略面对缺帧时，区分「填一个旧观测」和「明确其已过去多久」；普通模拟控制核遮盖、耗时信号和换缺失过程，不外推安全性。 |
| #22 [Spelling convention sensitivity](https://arxiv.org/abs/2303.03457v1) | MODEL-TOKENIZER：模型一致性可能来自已见词共现而非可迁移规则；用英美拼写相异词与新造词做切分，核语料偏差、词表和跨生成长度，非普遍句法结论。 |
| #29 [LGX](https://arxiv.org/abs/2303.03480v1) | MULTIMODAL-EMBODIED-VLA：普通室内找物由固定类表改为语言子目标与开放词表检测配合；核探测和规划两部分、仿真与真实效率分开，不外推其他自主任务。 |
| #56 [LLMs as Zero-Shot Human Models for HRI](https://arxiv.org/abs/2303.03548v1) | MULTIMODAL-EMBODIED-VLA：人工行为模型昂贵时，以语言模型预测普通桌面协作反馈，用含人类反馈的对照测试决策收益；核真人样本、提示和失败的数值/空间推理，不当行为保证。 |
| #77 [Adaptive Knowledge Distillation between Text and Speech](https://arxiv.org/abs/2303.03600v1) | MULTIMODAL-REPRESENTATION：针对声学/离散文本粒度差，用多粒度单位及先验重配蒸馏；核文本/语音对齐的实际收益和少量数据适用范围，不涉媒体复现。 |
| #123 [Flow-Guided Density Ratio Learning](https://arxiv.org/abs/2303.03714v1) | MULTIMODAL-GENERATIVE-PARADIGMS：冻结密度比适合邻近 refinement，却不覆盖噪声到数据的距离，训练比值估计器接触逐步改进的样本；核旧策略能生成多远、收益如何随预算变化。 |
| #144 [DLT](https://arxiv.org/abs/2303.03755v1) | MULTIMODAL-GENERATIVE-PARADIGMS：离散类与连续几何不必先粗离散化走单一生成链；在混合表征下核任意已给属性子集能否稳定条件化。 |
| #157 [Lformer](https://arxiv.org/abs/2303.03800v1) | MULTIMODAL-GENERATIVE-PARADIGMS：从逐图像 token AR 改为依照二维相邻上下文逐块推进、块内并行；核模型规模、采样长度/分辨率和质量，区分并行步数与实测速。 |
| #162 [ENTROPY](https://arxiv.org/abs/2303.03811v1) | MULTIMODAL-WORLD-MODELS：多步 imagined rollout 误差不能由单步质量替代，用环境 Transformer 做轨迹预测并配 offline policy；核预测 horizon 和 policy 对照，并限定普通模拟任务。 |
| #174 [Larger language models do in-context learning differently](https://arxiv.org/abs/2303.03846v1) | AGENT-PROMPT：标签互换和无语义标签将预训练先验与样例映射分开；核模型规模与 instruction-tuning 两个轴、不同标签设置的保持，不能把趋势写成规模阈值定律。 |
| #205 [Data Portraits](https://arxiv.org/abs/2303.03919v1) | TRAIN-DATA：数据说明不能核查训练集是否含某文档片段，给已授权公开数据集附可查询摘要作为治理证据；核检索粒度、假阳性/阴性和存储。仅采用防御性的公开数据溯源，不涉及受保护数据或模型内容提取。 |
| #209 [VALL-E X](https://arxiv.org/abs/2303.03926v1) | MULTIMODAL-REPRESENTATION：跨语言条件化下，将内容/语言控制与音频表征适配分开；只核授权实验的普通语音指标、语言与音质边界，不取音频、不还原任何声音或作品。 |
| #237 [Structured State Space Models for In-Context RL](https://arxiv.org/abs/2303.03982v1) | MODEL-LONG-CONTEXT：确版证据校准为扩展 S5 的结合算子可在 episode 边界重置，原 S4 不直接继承；核长序列计算、实测耗时与未见任务范围。 |
| #265 [Is ChatGPT a Good NLG Evaluator?](https://arxiv.org/abs/2303.04048v1) | PLATFORM-EVALUATION-SYSTEM：评价生成文本时不只比词面相似度，核 LLM 打分对不同人评维度和数据集的关联；不把相关性当稳定校准、独立人格或普遍替代。 |
| #283 [InCA](https://arxiv.org/abs/2303.04105v1) | TRAIN-LORA：使用冻结中间特征的外部 cross-attention probe，与可训练骨干低秩更新区分激活保留和反传路径；核可共享 forward 与部署成本，不只看可训练参数占比。 |
| #293 [Diffusion Policy](https://arxiv.org/abs/2303.04137v1) | MULTIMODAL-EMBODIED-VLA：为普通物体操作建模多峰动作序列，并分开预测、实际执行和反馈再规划窗口；核条件、单/多动作对照及执行延迟，以初版原文而非后出项目页的任务数。 |
| #296 [Predicting Parameters of Diverse ImageNet Models](https://arxiv.org/abs/2303.04143v1) | TRAIN-PRETRAINING：把可迁移初始化从取固定 checkpoint 改为按目标架构生成；核生成器先付的训练成本、架构外及数据外泛化与最终准确率。 |

## 分层排除和待核

- 范围外/应用：#2 是医学预测，#41 专用天气模板空间加速；题名已表明任务主线，不读无关正文。涉及加密保护规避、漏洞复现或武器/攻击的材料不进入流程。
- 题摘达到范围但未证明贡献：#88 [CoTEVer](https://arxiv.org/abs/2303.03628v1) 题摘提供人工标注和改写工具，但未证明其改变解释忠实性的标注质量；#138 [GDT](https://arxiv.org/abs/2303.03747v1) 是结构关系编码和普通离线控制，重新进入仅当能说明显式结构与同预算改善的实际机制，不将指定图边等于 causal identifiability；#289 [Foundation Models for Decision Making](https://arxiv.org/abs/2303.04129v1) 是背景综述，分类术语不替代新设计证据。
- 具影响 Replace 定点范围：#396 Self-Consistency、#402 异构训练、#403 激活压缩、#446 VIP、#467 few-shot diffusion、#511 数据顺序、#555 FoundationTTS、#556 DwinFormer、#558 MOISST。独立边界回执和确版差额如下；前后版本没有本窗新增可用机制或反证者关闭，不扩到原榜其余 Replace。

## 机构来源

- OpenAI 同期 CDX 有 [02:35:51](https://web.archive.org/web/20230308023551id_/https://openai.com/research)、[04:39:14](https://web.archive.org/web/20230308043914id_/https://openai.com/research) 捕获。经开启标准压缩协商重取，两者实际恢复为同一份 Research index（解压正文 SHA-256 `6afa821eb22fe7a0e984e8309a71fbfae03fd3bcb6fc5ac41ffe26442afe92ad`），具名项目如 Whisper 与 FIM 属既有，页内未见本窗新增；只证明该可恢复索引切片。Anthropic Research、Google Pubs、DeepMind 旧 Blog 及 FAIR Publications 精确窗口未命中同期档案。
- Google [官方 Atom 定窗](https://blog.research.google/feeds/posts/default?published-min=2023-03-07T16%3A00%3A00Z&published-max=2023-03-08T16%3A00%3A00Z&max-results=50) 唯一条目 [HierText 挑战公告](https://research.google/blog/announcing-the-icdar-2023-competition-on-hierarchical-text-detection-and-recognition/)，原字段 `2023-03-07T10:10:00.001-08:00` 确属北京时间 03-08。公告表明评测使用 [CVPR 2022 已公开的 HierText](https://openaccess.thecvf.com/content/CVPR2022/html/Long_Towards_End-to-End_Unified_Scene_Text_Detection_and_Layout_Analysis_CVPR_2022_paper.html)，旧词/行/段层级不算新增；本窗只确认比赛组织和参赛入口，未发现有明确新评测口径可采用，不入选。
- [Meta Newsroom UTC 范围查询](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-07T16%3A00%3A00&before=2023-03-08T15%3A59%3A59&per_page=100&_fields=link,date,date_gmt,title)有效空数组，不代 FAIR。DeepSeek、Z.ai 具名技术入口同期 CDX 空；Seed、ERNIE、MiniMax 的可读归档恢复见末节。均需带日题录或具名第一方材料；不是无发布结论。
- Qwen、Moonshot 和 MiMo 具名起点晚于本窗，Hunyuan 暂停未访问。没有周频扫描。

## Replace 定点确版补充

| 本窗版本 | 对读结果与状态 |
| --- | --- |
| #396 [Self-Consistency v4](https://arxiv.org/html/2203.11171v4) | [v3](https://arxiv.org/html/2203.11171v3)已有 PaLM/UL2、同样本数的 sample-and-rank 反侧及主要对照。v4 补复现声明、附录 A.2 的资源和 inference 说明，未见比较结果变动；保留少路径/计算成本的解释，不重新计新机制。 |
| #402 [Decentralized Training v3 §4](https://arxiv.org/html/2206.01288v3#S4) | [v2 Fig. 4](https://arxiv.org/html/2206.01288v2#S4.F4) 已有 tasklet、异构放置和混合遗传搜索，也已有五种场景的网络图、Megatron 和同一系统随机放置。v3 Fig. 3 加 DeepSpeed 比较，§10.3 补 Case 4／5 地区时延及带宽实测表。跨地区测量是试验条件输入，不当真实 64 卡全部跨洋训练已完成或同质量成本已证明。 |
| #403 [AQ-SGD v3 §4/Table 3](https://arxiv.org/html/2206.01299v3#S4.T3) | [v2](https://arxiv.org/html/2206.01299v2)已有同训练样本跨 epoch 的 activation delta、主要吞吐表和收敛结论；v3 补 GPT2-1.5B 限速下把微批的前/反向计算和通信分账。100 Mbps、fw4/bw8 配置中前向 45/63 ms、反向 135/125 ms（计算/通信），不把相加值当有重叠的端到端步时。理论对象为有假设的 SGD，不因实践测了 Adam 就给 Adam 保证。 |
| #446 [VIP v2 App. G](https://arxiv.org/html/2210.00030v2) | [v1](https://arxiv.org/html/2210.00030v1)已介绍 value-implicit pre-training 和普通视觉任务；v2 G.1–G.4 补了同 Ego4D 的 MAE/MoCo、LSTD 及轨迹奖励相关性。新增对照能区分表示学习和下游搜索预算；相关性对成功轨迹有选择条件，不能当合规/安全或真实成功的普遍保证。 |
| #467 [Few-shot Diffusion v3 §§4–5](https://arxiv.org/html/2211.03264v3#S4) | [v2](https://arxiv.org/html/2211.03264v2)已保持样本成对相对距离、用 Intra-LPIPS 查多样性；v3 §4.2 增加保持/学习高频细节的训练项，§5 Table 3 增 10-shot 两目标域 FID。单独核波段项的消融和目标样本预算，两类指标不等于保真或训练样本不重放，也不采用论文媒体例子。 |
| #511 [Scale up with Order v2](https://arxiv.org/html/2302.00845v2) | 与 [v1](https://arxiv.org/html/2302.00845v1) 的方法框架和主表各数值未变；已查变化不改原数据顺序和收敛条件，不重列。 |
| #555 [FoundationTTS v2](https://arxiv.org/html/2303.02939v2) | 原榜捕获在 02:04Z，v3 的官方提交是 03-08 03:06:47Z，不是原件所指。本次和 [v1](https://arxiv.org/html/2303.02939v1) 比，普通语音的 codec/声学前缀和主表未变， v2 整理前缀/分层 codec 图注；不读、不输出任何音频，不重列。 |
| #556 [DwinFormer v2](https://arxiv.org/html/2303.02968v2)；#558 [MOISST v2](https://arxiv.org/html/2303.03056v2) | 与各自 [DwinFormer v1](https://arxiv.org/html/2303.02968v1)、[MOISST v1](https://arxiv.org/html/2303.03056v1) 对读主要结构、近邻消融和表行；不见改变通用机制的新证据。原家族首版不在本窗重新排队。 |

## 恢复边界更新

- OpenAI 两具名回放原件已恢复如上，当前 RSS 1,492 个日期项裁窗为 0，不代历史全集。Seed、ERNIE、MiniMax 初次半开窗 CDX 遇 TLS 失败；随后以压缩协商对 `seed.bytedance.com/en/research`、`ernie.baidu.com/blog/zh/`、`www.minimax.io/blog` 请求涵盖完整 UTC 03-07/08 的日期范围，均为 HTTP 200、可解析空数组（`/tmp/asd-20230309-retry-*.json`，原始链接见日报 §2）。没有获得可裁本窗的同期档，仍只在可读同期原目录或具名带日第一方技术正文到达时重开对应来源。
