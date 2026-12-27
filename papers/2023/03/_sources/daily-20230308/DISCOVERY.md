# 2023-03-08 Daily：发现与首批准入

唯一来源窗：北京时间 2023-03-07，UTC 2023-03-06 16:00:00 至 2023-03-07 16:00:00（不含右端）。本页是作者记录，不是独立复核。

## 原榜、数据回收与范围

- [UTC 03-07 全 CS CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230307&to=20230307&filter=statuscode%3A200&output=json&fl=timestamp%2Coriginal) 返回多份档案。实取 [01:47:10 捕获](https://web.archive.org/web/20230307014710id_/https://arxiv.org/list/cs/new)，页头仍为 Mon 6 Mar，不用；实取 [02:02:49 捕获](https://web.archive.org/web/20230307020249id_/https://arxiv.org/list/cs/new)，页头及三段均为 `Tue, 7 Mar 23`，New #1–509、Cross #510–586、Replace #587–948。原始缓存 `/tmp/asd-20230308-arxiv-0219.html`，以 URL 而非临时文件尾号认捕获时间。未用 Catchup。
- [正式日期登记补助](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-03-06T16%3A00%3A00Z+TO+2023-03-07T15%3A59%3A59.999Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)总计 1,232；首取页 3 只有 211 个，跟随 API 自身 `links.next` 取足 300。再按 `sort=registered` 和页长 650 取 650/582，合计 1,232 个不同 DOI。数据只辅助身份和日期差错，不代表当日新增论文数或原榜完整。
- 以语言模型训练/样例/组合泛化、模型注册治理、量化和实际执行、多模态表征/生成/普通机器人、长期语料检索为主题，使用 language model、prompt、diffusion、transformer、retrieval、gradient quantization、model registry、pretrain、memory、embodied 等及同义词发现。窄样本读完整原榜与 v1 题摘；宽榜不逐条关闭。已见受限安全材料不读正文、不转交。Hunyuan 按指令暂停未访问。

## 首批拟准入

下面均为原榜 New 中已取精确 v1 摘要；#76／#88／#128／#151／#159／#174 已有[六项独立准入](ADMISSION_FIRST_SIX_INDEPENDENT.md)，[其余九项](ADMISSION_REST_NEW_INDEPENDENT.md)另有据原件校准，[补充与重要修订](REPLACE_ADMISSION_INDEPENDENT.md)另核。均已进[日报作者取证](../../08/README.md#4-证据与知识整合)，不把准入任一附件充当整日复核。

| 原榜 | 增量和需核结果 |
| --- | --- |
| #76 [Fast Training-Free Compression for ViTs](https://arxiv.org/abs/2303.02331v1) | INFER-TENSORRT-LLM：不走重新训练的 token 压缩，以早层保持稠密和局部/全局合并分配信息预算；必须核清训练自由称谓与 sharpness 调整实际操作，分开 FLOPs 和实速。 |
| #88 [MetaGrad](https://arxiv.org/abs/2303.02347v1) | TRAIN-DISTRIBUTED-TRAINING：不把推理 QAT 套给训练反传，借下一迭代损失学习适配梯度量化；核误差反馈与实际有无低比特执行、额外状态的代价。 |
| #128 [Calibrating Transformers via Sparse Gaussian Processes](https://arxiv.org/abs/2303.02444v1) | PLATFORM-EVALUATION-SYSTEM：输出置信校准不只后处理，稀疏 GP 将不确定性直接引入 attention 输出；核预测准确率、同识别任务的校准/OOD 指标和稀疏近似预算。 |
| #151 [Diffusion Models Generate Images Like Painters](https://arxiv.org/abs/2303.02490v1) | MULTIMODAL-GENERATIVE-PARADIGMS：用轨迹维度、训练集变化度与不同阶段扰动的反事实检验粗到细假设；核何种扰动/模型有实验支持，不当成所有去噪器定律。 |
| #159 [Prismer](https://arxiv.org/abs/2303.02506v1) | MULTIMODAL-REPRESENTATION：从重新学习所有视觉先验改为消费多个冻结领域专家，不混训各专家；分开本阶段用量与专家预训练成本，核可替代专家或专家缺失结果。 |
| #174 [Empirical Study of Pre-Trained Model Reuse in HF Registry](https://arxiv.org/abs/2303.02552v1) | PLATFORM-MODEL-REGISTRY：从只找 checkpoint 转为用出处、可重现和可移植三个独立指标决定能否复用；限定于访谈与实测元数据/性能偏差证据，不进入攻击材料。 |
| #297 [Angel-PTM](https://arxiv.org/abs/2303.02868v1) | TRAIN-DISTRIBUTED-TRAINING：训练状态过显存和主存后以 Page 显式管理并统一调度计算、I/O、通信；核同设备/模型的规模、吞吐和 SSD 压力，不把容量比当同规模加速。这是 arXiv 上独立的 Angel 训练运行时条目，不恢复 Hunyuan 来源。 |
| #316 [Dynamic Prompting](https://arxiv.org/abs/2303.02909v1) | TRAIN-SFT：从任务固定 soft prefix 改为实例条件的位置、长度、表示；核单因素与匹配参数，是否改善 full/few-shot 而非训练预算偏差。 |
| #396 [Zero-Shot Functional Compositionality of Language Models](https://arxiv.org/abs/2303.03103v1) | PLATFORM-EVALUATION-SYSTEM：分开子技能各自测得与无中间监督时的组合测得；核语言任务中组件/组合、非统一模板是否可能解释落差，不把 GPT-2/T5反侧外推到所有 LLM。 |
| #398 [Rotation Invariant Quantization](https://arxiv.org/abs/2303.03106v1) | INFER-TENSORRT-LLM：用单一全局压缩选择产生层级不同比特率，而非简单逐层指定；核最优性仅在率失真目标的假设下及压缩后的实际模型，不声称低延迟 kernel。 |
| #450 [LongEval-Retrieval](https://arxiv.org/abs/2303.03229v1) | AGENT-RAG：评价留存按时间重切语料、查询分布与相关性，暴露固定快照不能测的索引/模型老化；限 web 检索、点击模型软标与译本，不当端到端 RAG 结果。 |
| #497 [Multimodal Prompting with Missing Modalities](https://arxiv.org/abs/2303.03369v1) | MULTIMODAL-REPRESENTATION：模态缺失不是常规 dropout，通过可学习条件提示让冻结融合模型区分缺失模式；核训练和测试的缺失比例、模态不对称、参数内存成本。 |
| #501 [To Stay or Not to Stay in the Pre-train Basin](https://arxiv.org/abs/2303.03374v1) | TRAIN-SFT：从增加不同微调解带来多样性，到检验越出预训练 basin 会否使迁移收益逆转；核控制学习率/训练路径和插值测量条件。 |
| #503 [PaLM-E](https://arxiv.org/abs/2303.03378v1) | MULTIMODAL-EMBODIED-VLA：把视觉和连续状态同文本序列送入语言模型，而不止外部候选动作排序；核冻结/联合训练、普通桌面物品任务与正迁移的条件，不提供真实攻击或安全保证。[Google 后发博文](https://research.google/blog/palm-e-an-embodied-multimodal-language-model/)的 Atom `2023-03-10T09:25:00.006-08:00` 折北京时间为 03-11，不替代 03-07 原榜公告。仅作同家族去重。 |
| #507 [Restoration-Degradation Beyond Linear Diffusions](https://arxiv.org/abs/2303.03384v1) | MULTIMODAL-GENERATIVE-PARADIGMS：非线性 forward 的 deterministic sampler 不能沿用随机采样误差界，restore/degrade 解释和误差界给可行条件；核假设量级和可用维度，不把理论当实测速。 |

## 排除分层和待恢复

- 明确超出主线：#121 牙冠生成、#182 一般偏微分方程离散。普通编程类只在有评估机制时考虑，不触及 #846 等漏洞复现或 offensive ML 工具；受限材料不读、不派发。
- 题摘与声称不足：#17 [KGQA + Prolog](https://arxiv.org/abs/2303.02206v1) 是特定 MetaQA 语义解析，摘要中的全对不足以分开逻辑求解和数据模式；#122 [跨语种无监督分词](https://arxiv.org/abs/2303.02427v1) 仅在导出的词边界分数比较启发指标，无训练/推理 tokenizer 的代价和可迁移证据；#317 [OpenICL](https://arxiv.org/abs/2303.02913v1) 题摘要统一组件但尚无具体改变评价口径或新对照，不因工具可用就入选；#322 [LIDA](https://arxiv.org/abs/2303.02927v1) 在普通图表任务串接现成步骤，题摘不足以说明可靠执行机制转变。
- 早稿：#293 [MPT](https://openreview.net/attachment?id=Nk2pDtuhTq&name=pdf) 的跨任务共享 prompt／任务低秩适配，与 #352 [HiCLIP](https://openreview.net/pdf?id=0eTTKOOOQkV) 的两路层次注意力均有 ICLR 主会同核心原件。结合[官方主会公开流程](https://iclr.cc/Conferences/2023/CallForPapers)和[通知日程](https://iclr.cc/Conferences/2023/Dates)，不计 arXiv v1 新首公开；本次进一步请求 OpenReview 的具名 REST 原记录返回 403，未录一个 API 未给出的精确早稿公开时刻。若出现此版才增加的支持命题，单查该差异。
- #356 [xCodeEval v1](https://arxiv.org/abs/2303.03004v1) 的原始摘要止于研究动机；窄读正式原稿中执行结果等价、语言和任务隔离的评价协议（仅普通代码基准，不找任何漏洞/操作用例），再决定是否比词面指标更新；不使用后续扩写的当前摘要回填旧版。
- 具名需要版本复查的 Replace：#656 记忆评估（只读合规的评价协议和统计，不讨论提取技巧）、#668 混精、#765 diffusion backbone、#826 连续时离散 diffusion、#841 冻结 LLM 的 VQA、#877 CoH、#885 exemplar 组合、#903 Hyena、#921 及 #943 与相邻实际公告做原事件去重，只比较本窗精确版。其他 Replace 不视作逐项关闭。

## 到期机构

- [OpenAI 同期 Research index](https://web.archive.org/web/20230306160716id_/https://openai.com/research)可读，相关 Whisper 是旧材料；本地重滤 [News RSS](https://openai.com/news/rss.xml) 1,492 个日期项，本窗 0，不推断开放研究目录完整。Anthropic Research、DeepMind 旧 Blog、FAIR Publications 同期具名入口 CDX 空。
- Google [官方 Atom 定窗](https://blog.research.google/feeds/posts/default?published-min=2023-03-06T16%3A00%3A00Z&published-max=2023-03-07T16%3A00%3A00Z&max-results=50)有且只有 [USM 博文](https://research.google/blog/universal-speech-model-usm-state-of-the-art-speech-ai-for-100-languages/)，原字段 `2023-03-06T10:06:00.004-08:00` 确属北京时间 03-07。[技术稿 v1](https://arxiv.org/html/2303.01037v1)在 [Fri 3 Mar 原榜 #111](https://web.archive.org/web/20230305162918id_/https://arxiv.org/list/cs/new)，已有 YouTube 字幕用途、公开/内部 ASR 对照和长音频机制。博文单独新增可发研究访问申请的入口，不证公众可用、API 承诺、延迟或新模型；先作为发布边界校准，本文不移旧论文日期。Google Pubs 精确窗无快照，最近 03-06 03:37:20 UTC 已在本窗之外，不能替代当前历史目录。
- [Meta Newsroom](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-06T16%3A00%3A00&before=2023-03-07T15%3A59%3A59&per_page=100&_fields=link,date,date_gmt,title) 1 条，原 `date_gmt=2023-03-07T15:00:42`，为平台策略而非研究机制；不代 FAIR。DeepSeek、Z.ai、Seed、ERNIE、MiniMax 具名技术入口精确窗 CDX 空（初次 TLS 失败的具名线路已重取）；要求同期带日题录或具名第一方材料。Qwen、Moonshot 和 MiMo 具名起点均晚于本窗；Hunyuan 未访问。
- Seed 终审补取：[官方 2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)按 `article_type=1..4` 及 `x-tt-locale: en-US`、`x-tt-locale: zh-CN` 发起八个请求。非作者收到成功状态且均为 `has_more:false`；英文四类依次 11/0/0/0，中文 0/0/0/0；可见标签在 02-20 和 05-25 之间没有北京 03-07 条目。不新增候选，也不解除 Seed 同期档案缺口；要有同期可读官方题录或带公开日期的具名原发布才重开。

## 具名补充与 Replace 校准

[非作者后续实物回执](REPLACE_ADMISSION_INDEPENDENT.md)通过 #356 及 #668／#765／#877／#903，未让 USM 访问申请冒充另一个研究首发；只采用以下确版差额。下列早期「拟」判断由回执和日报正文闭合。

- #356 [xCodeEval v1 §3.1](https://arxiv.org/html/2303.03004v1#S3.SS1)、[§4.1](https://arxiv.org/html/2303.03004v1#S4.SS1)、[§5.2.1／Tables 3–5](https://arxiv.org/html/2303.03004v1#S5.T4)：精确 HTML 确有普通程序执行与切分。基础协议按相同给定输入比较输出，明确区分能够执行但不符合单元测试的结果；Table 3 固定编译器／解释器版本，Table 4 的 Program Synthesis 是 11 种语言、训练 5,545,785 程序样本，而 108／979 个验证／测试只按题目描述计，并非每种语言都再乘一次；该任务评 pass@k，测试通过不是全部可能输入的语义等价。当前公开仓的主线提交接口总数 3,125，按 `limit=50` 定到[末页](https://huggingface.co/api/datasets/NTU-NLP-sg/xCodeEval/commits/main?p=62&limit=50) 25 条最早可见提交为 `2023-04-09T11:02:35.000Z`，不作早于本窗的正文或实物发布证据。请定点独立判定这个首版的普通执行协议，不获取数据集、复刻代码、越权测试或查后版。
- #656 [Quantifying Memorization v3](https://arxiv.org/abs/2202.07646v3) 的 Replace 身份由原榜及官方提交史（v3 提交 `2023-03-06T06:28:18Z`）合读锁定，未采用正文或任何提取流程。仅当可取得只含合规聚合性防御评估尺度、人口界限以及相对 v2 的实际新增证据而不依赖操作性材料时，才可重新判断项目贡献；不称无修订或作正面结论。
- #668 [LIMPQ v5 §4/Table 3](https://arxiv.org/html/2203.08368v5#S4.T3) 逐行对 [v4](https://arxiv.org/html/2203.08368v4#S4.T3)：真正新增行仅 DiffQ（混合权重、32 位激活、76.3 对其 full 77.1、11.1× 权重压缩）；LQ-Net 已有且量化 74.2 不变，full 70.3→76.0、印刷差 -2.1→-1.8，不能拿 v4 三数互相复算；HAWQ 已有、尺寸 7.99→7.96，量化/full 不变。自家 76.9/77.5、3MP/4MP 与 12.2× 不变。已有 layer importance 和 BitOps 预算不重报；不同权重、激活位宽/FP 基准不能作同成本归因。拟采新增比较与旧表读法的纠正。
- #765 [U-ViT v3 Table 3](https://arxiv.org/html/2209.12152v3#S5.T3) 与 [v2](https://arxiv.org/html/2209.12152v2) 对读：v2 已有深宽、patch size、长跳连因素；v3 新增 ImageNet 256×256 的 DPM-Solver 步数对照，U-ViT-H/2 在 200K 训练步下 4／10／20 步 FID 16.48／3.87／2.91，500K 行 15.44／3.18／2.53，LDM 178K 的 34.48／4.51／3.68 改变训练步数及模型路线。从同 checkpoint 采样只能看质量随步数，不能据跨行数字称等训练资源、等时或净加速；拟纳入实测更版。
- #826 [Score-based Continuous-time Discrete Diffusion v2](https://arxiv.org/html/2211.16750v2#A3.T6) 与 [v1](https://arxiv.org/html/2211.16750v1) 的通用转移主张与主图像对照无新实验，附表 2spirals Masked+Analytical 的 0.1431→0.143 为精度末位变化，不推重跑。只看普通图像统计和核心方程，不取媒体。不重列；仅有影响的具体方程／指标新信号才重开。
- #841 [Img2Prompt v2 Table 2](https://arxiv.org/html/2212.10846v2#S4.T2) 对读 [v1](https://arxiv.org/html/2212.10846v1)，OK-VQA 表头 `val` 改 `test` 而对照数值同；应以新表头校准数据分割的引用，不将表头纠正推成新评测或重跑。零样本标注条件与代表性对照不变，不重列。
- #877 [CoH v5 §4/Table 4](https://arxiv.org/html/2302.02676v5#S4.T4) 对读 [v4](https://arxiv.org/html/2302.02676v4#S4.T4)，默认列名从 `HF Diversity` 到 `HF Number`、默认值 `20` 到 `all`；26.90/78.8 不变。明确列出的 1、5、15 行以及 SFT-with-feedback 和全数据 SFT 比较是旧有。v5 App. C 明列增反馈模板和实现入口，App. A 细分原模板。只把它定为公开复现和输入预算口径纠正，不反解 `all` 的精确条数、不声称已从运行日志证明新版重跑。
- #885 [CEIL v2](https://arxiv.org/html/2302.05698v2) 对读 [v1](https://arxiv.org/html/2302.05698v1)，DPP 对 TopK、多初始值和语义组合主表未变，非新 exemplar 机制；不重列。
- #903 [Hyena v2 视觉迁移 Table 4.7](https://arxiv.org/html/2302.10866v2#S4.T7) 对读 [v1 同表](https://arxiv.org/html/2302.10866v1#S4.T7)，v1 已有 ImageNet-1k 的 78.5/78.5 及 CIFAR-10 行；v2 标明原 ImageNet 行是 16×16 patch／长度 196，并新增 8×8／1024 的 ViT 80.0、Hyena-ViT 79.8，另有 A.5 训练设置。它是新图像 token 设定下约 87M／88M 受限质量比较，未证明同吞吐、同内存、普遍优于注意力或新的长卷积核心；拟纳入。
- #921 [Plain Transformers for Point Clouds v2](https://arxiv.org/html/2303.00086v2) 与 [v1](https://arxiv.org/html/2303.00086v1) 主表、少 epoch 附录数值一致，标题拼写变化不重列。#943 [EcoTTA v2](https://arxiv.org/html/2303.01904v2) 与 [v1](https://arxiv.org/html/2303.01904v1) 的 Tables 1、2、8 内存、误差和墙钟代表行不变，主要是引文和表述；本窗不重复认作 v1。
