# 2023-03-04 Daily：发现与首批准入

唯一来源窗：北京时间 2023-03-03，UTC 2023-03-02 16:00:00 至 2023-03-03 16:00:00（不含右端）。本页是作者记录，非独立复核。

## 原榜与日期

- [全 CS Wayback CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=202303&to=202303&output=json&filter=statuscode:200&fl=timestamp,length,original&limit=100) 返回同月记录；实际重取其 [20230305162918 快照](https://web.archive.org/web/20230305162918id_/https://arxiv.org/list/cs/new)，原件头是 `announced Fri, 3 Mar 23`，不是抓取日 03-05。页面完整显示 1–598，New #1–309、Cross #310–363、Replace #364–598。原件临时缓存 `/tmp/asd-20230303-nearest.html`，早前只检查公告头；本页才用作 03-03 来源窗的发现。
- [DataCite 辅助查询](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-03-02T16%3A00%3A00Z+TO+2023-03-03T15%3A59%3A59Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1) 回 300/300/153，三页 753 个不同 DOI；作身份和 v1 差错核验，不证明全覆盖、新颖性或修订。首批候选都是原榜 New。
- 以语言模型训练/检索/低资源、生成模型目标与推断、多模态表征/具身感知/控制、面向训练推理的内存/GPU/执行主题收窄。实际查看 language、GPT、prompt、diffusion、world model、quantization、parallel、retrieval、token、training、embedding、policy、robotics 等及同义表达；据实际题摘判断，宽榜余项不设逐项闭环。具名 Replace 和机构恢复见下；Hunyuan 按用户指令暂停，不访问。

## 首批拟入选

已读本窗原榜的完整题摘，[首批非作者校准](./ADMISSION_COORDINATOR.md)通过后，以下 17 项及三个具名修订和 Google 一件部署事件的作者证据和 Books 判断已落 [日报 §3–4](../../04/README.md#3-候选与判断)。具身条目仅普通桌面物品、普通视觉或仿真任务，无安全保证或攻击用途。

| 原榜词项 | 暂定增量与关键对照 |
| --- | --- |
| #8 [Functional Diffusion Processes](https://arxiv.org/abs/2303.00800v1) | MULTIMODAL-GENERATIVE-PARADIGMS：将有限维信号网格的 forward/reverse 扩到函数空间，并给从有限观测训练的条件；核连续域假设、采样极限和跨离散分辨率的实际证据。 |
| #10 [UDAPDR](https://arxiv.org/abs/2303.00807v1) | AGENT-RAG：昂贵生成器造少量种子，较廉模型扩域查询并蒸馏多路重排到单模型，改变离线适配与在线开销分配；核域内外、未适配及无蒸馏对照。 |
| #20 [Weighted Diffusion ELBO](https://arxiv.org/abs/2303.00848v1) | MULTIMODAL-GENERATIVE-PARADIGMS：非等权噪声目标与似然不再二分，单调权可表作简单噪声增强的 ELBO；核证明假设与实验条件，不把理论等价写成任意权重都有同采样质量。 |
| #23 [Grounded Decoding](https://arxiv.org/abs/2303.00855v1) | MULTIMODAL-EMBODIED-VLA：不同于生成后才丢弃无效方案，让当前环境的 grounded 模型在解码时与语言先验共同约束，核普通任务的动作粒度、有效性与模型误差。 |
| #47 [MOO](https://arxiv.org/abs/2303.00905v1) | MULTIMODAL-EMBODIED-VLA：从策略必须亲历每类对象改为让冻结视觉语言模型提供对象身份，策略条件化消费这项线索；核未见类/场景与动作泛化的区分。 |
| #51 [Neuro-Modulated Hebbian Learning](https://arxiv.org/abs/2303.00914v1) | MULTIMODAL-REPRESENTATION：连续无标签输入时用局部前馈参数更新加学习到的反馈调制，而非每个层完全监督反传；核流式顺序、无更新、前馈与反馈对照及计算开销。 |
| #63 [UniDexGrasp](https://arxiv.org/abs/2303.00938v1) | MULTIMODAL-EMBODIED-VLA：分别生成多样 grasp goal 和学习可部署的闭环执行，后者不能用训练专家的 oracle 状态；核组合增益与传感权限差异。 |
| #95 [X&Fuse](https://arxiv.org/abs/2303.01000v1) | MULTIMODAL-GENERATIVE-PARADIGMS：在普通图像生成中同接口消化检索整图、局部对象和场景条件，核各输入权限与额外优化代价，不拿 oracle 场景分数当公开文本任务成绩。 |
| #139 [Visual Atoms](https://arxiv.org/abs/2303.01112v1) | TRAIN-DATA：轮廓合成可控后用系统化参数变化检验形状多样性比纹理/数据量何时更关键；核 pretrain compute 和匹配对照，不能用 ImageNet 迁移一表宣布真实数据可替。 |
| #171 [RPRS](https://arxiv.org/abs/2303.01200v1) | AGENT-RAG：极长 query/doc 的在线联合注意力改为离线文档句表征和相关片段的比例聚合；核文档候选数和缓存/索引成本，不能把局部 O(N) 当所有召回端到端复杂度。 |
| #189 [FlowFormer++](https://arxiv.org/abs/2303.01237v1) | MULTIMODAL-REPRESENTATION：对高度相关的相邻 cost maps 共用 mask，阻断 MAE 从近邻直接拷贝；核 masking 组及预训练/微调目标一致性，不把光流指标当通用视觉结果。 |
| #197 [Language-Universal Adapter Learning](https://arxiv.org/abs/2303.01249v1) | MULTIMODAL-REPRESENTATION：多语言普通语音在训练中保留各语种 adapter 教师，在部署删去它们只运行共享 adapter；区分 train/inference 参数和有无语言 ID 的质量。 |
| #202 [ParrotTTS](https://arxiv.org/abs/2303.01261v1) | MULTIMODAL-REPRESENTATION：先用普通无标注语音形成可解码表征，再学文本接口，改配对数据和说话人适配需求；仅核方法及纯文本统计，不获取声音或媒体。 |
| #236 [Canonical Mapping](https://arxiv.org/abs/2303.01331v1) | MULTIMODAL-EMBODIED-VLA：不能由稀疏输出的 6D 位姿覆盖可变形几何时，学习规范坐标对接多种下游对象描述；核共享表征和任务/姿态边界。 |
| #274 [SeMem](https://arxiv.org/abs/2303.01421v1) | AGENT-MEMORY：外部非参数状态不需随流入样本全量增长，只写模型当前困难样本；核等 memory/计算预算与遗忘指标，不能外推无限流。 |
| #302 [MEDAL++](https://arxiv.org/abs/2303.01488v1) | MULTIMODAL-EMBODIED-VLA：普通物品的长期交互中，学习执行和撤销以减少反复人工复位，并由少量演示学习奖励；核实际复位与训练监督的边界。 |
| #305 [FISH](https://arxiv.org/abs/2303.01497v1) | MULTIMODAL-EMBODIED-VLA：从全量示范模仿换为短演示基策略，后续用匹配反馈学习 residual；核匹配指标、普通任务交互时间及失败恢复，不与 #302 的自动复位混为同机制。 |

## 排除、历史复现及下一步

- 一般分布式算法：#12 [SSSP](https://arxiv.org/abs/2303.00811v1) 改有向图低直径分解和负权 SSSP；没有训练/推理状态、通信或资源瓶颈的明确适用条件。一般 GPU 系统：#147 [RTIndeX](https://arxiv.org/abs/2303.01139v1) 是精确数值键/范围的光追数据库索引，不能拿结果当 embedding 相似性搜索或向量 RAG 证据。
- 局部任务：#13 [soft prompts for aspect extraction](https://arxiv.org/abs/2303.00815v1) 结合可迁移提示和任务专属外部语言特征，但题摘没有基础 LM 可迁移机制或与数据/任务监督分离的证据。#159 [Binary Point Transformer v1 §§III、IV-C](https://arxiv.org/html/2303.01166v1#S4.SS3) 定点确认沿用 sign/缩放的二值化基础，在专用点云匹配结构选择混合精度；匹配全精度主干报告 56.1% 模型大小、34.1% FLOP 降幅和局部检索指标，但没有设备实际计时支撑实时论断，也未分离可迁移量化新机制。按局部应用不入选；不是因无测速一项而排除。#66 单列下节。
- 有先在全文：#74 [Preference Transformer](https://openreview.net/forum?id=Peot1SFDX0)、#87 [LiGO](https://openreview.net/forum?id=cDYRS5iZ16f)、#134 [ArCL](https://openreview.net/forum?id=n0Pb9T5kmb) 的 OpenReview 已存在同核心正文；`readers=everyone`，原 `pdate` 依次为 `1675279297213`、`1675279199018`、`1675279182146`（UTC 02-01，均在本窗前）。若同 arXiv v1 相比有明确的新机制/实验边界，再核本次发布是否属实质事件；目前不按 arXiv 首版计家族。
- 具名 Replace 的实际处理见下；不关闭原榜剩余全部版本，不请求复核者读取安全范围外材料。窄歧义 #66 与具名漏项 #111 的独立校准和日级复核均见末段。

## 机构原件与四条补充校准

- 本地重新过滤 OpenAI [News RSS](https://openai.com/news/rss.xml) 1,492 个日期项，本窗 0；Research 旧入口精确 CDX 空，不否认别的原公开。Anthropic Research 旧入口同样空，现存 [Claude 发布](https://www.anthropic.com/news/introducing-claude)是 03-14，缺同期题录。Meta [Newsroom 精确 UTC 裁窗](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-02T16%3A00%3A00&before=2023-03-03T15%3A59%3A59&per_page=100&_fields=link,date,date_gmt,title) 返回 1 条，但其 `date_gmt=2023-03-03T19:00:41` 实际落北京 03-04，且是社区健康非研究，无需转交其它日期。FAIR 旧 Publications 精确 CDX 空，不能用 Newsroom 作历史全套研究。
- Google [官方定窗 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-03-02T16%3A00%3A00Z&published-max=2023-03-03T16%3A00%3A00Z&max-results=50) 有 1 条：[Smart Text Selection 分布式差分隐私部署说明](https://research.google/blog/distributed-differential-privacy-for-federated-learning/)，原字段 `2023-03-02T13:14:00.003-08:00` 转北京 03-03 05:14。**拟准入** `PLATFORM-SECURITY`，限防御性部署：相对“只聚合模型更新、另报细指标”，把更新与指标统一纳入可核验聚合边界，并报告端上噪声及合理服务器假设下的隐私限制；部署公开中经验记忆指标与正式隐私预算不是同一概念。[分布式噪声和安全聚合的 PMLR 原论文](https://proceedings.mlr.press/v139/kairouz21a.html)早于本窗，不能将此旧算法重复收作新论文。不读取或写入规避、弱化保护的路径，不外推对不受信任端点的保障。Google Pubs、DeepMind 旧口同窗 CDX 空，需要同期日期题录；Atom 有原文不代剩余目录。
- Qwen、Moonshot、MiMo 按各自第一方具名路线定界：[04-11 Qwen](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)、[Moonshot 2023-04 成立](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)、[MiMo 2025-04 开源](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3) 均晚于本窗，不外推更早所属团队。DeepSeek、Z.ai、Seed、ERNIE、MiniMax 同窗精确日入口 CDX 皆空；当前目录、具名后发项目及年份档仅见切片，要有同期技术题录或具名第一方版本及日期才重开。Hunyuan 不访问。
- #464 [PrOntoQA v4 §4 指标](https://arxiv.org/html/2210.01240v4#S4) 对读 [v3](https://arxiv.org/html/2210.01240v3#S4)：旧版以 gold proof 是预测证明子集来说明严格正确，现版明确为前提到结论存在一条符合相应严格/跳步/宽松口径的路径，旁支可有无效步骤；旧版结果段已承认误步后恢复，表图数值不变，不当新实验；但“报告有效证明”与“全轨迹均正确”区分直接影响证据的采用，建议以指标释义实差进入独立校准。未检查评估代码，不断定实现或顺序约束变化。
- #501 [InternImage v3 §4.4/Fig. 4/Table 6](https://arxiv.org/html/2211.05778v3#S4.SS4) 在 [v2](https://arxiv.org/html/2211.05778v2)已有 DCNv3 共享设计之外，补 tiny 的共享/不共享质量和参数对照及更大尺度的权重/内存估算。tiny 对 83.5/83.6 top-1 与 47.2/47.4 AP 时无共享参数多 66.1%；另列 H 规模 Fig. 4 的参数与训练内存，不能把 tiny 匹配质量挪给 H。新对照足以影响可变形卷积扩展时的硬件布局判断，拟纳入重要修订；不把原主榜 65.4 AP 重新计入。
- #525 [DiT v2 App. A/C](https://arxiv.org/html/2212.09748v2#A1) 对读 [v1](https://arxiv.org/html/2212.09748v1)：v1 已有增加采样算力不能在受测设置弥补较小底模的主对照（Fig. 10）及 VAE 选择表。v2 才明确原实验 CFG 只施于四个 latent 通道中的前三个，另报调尺度后四通道在 FID 下的近似可比性，并加训练 loss 和其它指标的缩放图。建议作为可能改变复现解释的配置澄清校准，不从 FID 相近推出逐像素/任意任务等价，不认作新 DiT 架构。

其余具名 Replace：#372 [Pruning Ternary Quantization v4](https://arxiv.org/abs/2107.10998v4) 目标版官方已撤回，不读撤回稿正文或评分，原件只是撤回标记；#420 [Factuality Enhanced v3](https://arxiv.org/html/2206.04624v3) 与 v2 的关键表行、图注一致，未见 corpus/解码/归因边界的新对照；#448 [CLIP-ViP v4](https://arxiv.org/html/2209.06430v4) 与 v3 图表保持一致，新增 Responsible AI 说明是资料局限，不能当作人口差异实证，排除决定供复核；#477 [ToMe v3](https://arxiv.org/html/2210.09461v3) 与 v2 主实验、同 V100 可比性和稀疏与合并的对照未变，附录/表述缩减不重列。只核这几个具名变更，不作全榜逐项结案。

## 两条定点补检已校准

两条均据[非作者补检准入](./ADMISSION_SUPPLEMENT.md)进入 [日报 §3–4](../../04/README.md#3-候选与判断)，只采用原 v1 在当前窗口的证据与局限，并已纳入[日级独立终审](./FINAL_INDEPENDENT.md)。同窗 Weighted ELBO 的书稿证据另见[写前](./ELBO_PRE_INDEPENDENT.md)及[写后](./ELBO_POST_INDEPENDENT.md)。

- #66 [ParaFormer v1](https://arxiv.org/html/2303.00941v1#Sx4.SSx4)：同位置编码的串行/并行消融见 Table 3；更可迁移的选择在 Table 5，利用双向预 softmax logits 的相关性，用一次矩阵乘及转置替另一向的 logits，未宣称两向本来精确相同，也未将归一化注意力直接转置。Table 7 的 2048 descriptors，SuperGlue/ParaFormer/ParaFormer-U 分别为 26.99/24.99/20.23 ms，但全模型对照混进了位置编码、共享参数和 U 型下采样，不能将全部耗时皆归给复用。提议窄准入：注意力对称近似是影响跨两组 token 计算的具体条件；仍只用该领域的控制结果。
- #111 [Google USM v1](https://arxiv.org/html/2303.01037v1#S2.SS4)：于本日原榜 New #111，`announced Fri, 3 Mar 23`；由后发博客的同家族核重提醒发现，不扩散到别日。v1 §2.5 已有 BEST-RQ 后 MOST 的语音/文本多目标训练，§2.4 区分用于长音频的分块与阶段训练，§§4.3、5.4 有实际对照。提议按语言/语音表征及长序列计算边界准入，分别核比较配置和成立范围；[后发 Google 博客](https://research.google/blog/universal-speech-model-usm-state-of-the-art-speech-ai-for-100-languages/)的 Atom 原字段 `2023-03-06T10:06:00.004-08:00` 转北京时间为 03-07，留给 03-08 日报判断该访问事件，不是本窗，也不是 v1 机制首次公开。
