# 2023-05-03：首批准入校准

来源窗：2023-05-02 BJT（UTC `[2023-05-01T16:00:00Z,2023-05-02T16:00:00Z)`）。本页为作者需校准的初筛，不是整日签署。

[05-02 00:21:01Z](https://web.archive.org/web/20230502002101id_/https://arxiv.org/list/cs/new)实取仍是 05-01 期 432 条；[00:53:20Z](https://web.archive.org/web/20230502005320id_/https://arxiv.org/list/cs/new)和 [01:29:04Z](https://web.archive.org/web/20230502012904id_/https://arxiv.org/list/cs/new)实取都是 05-02 期完整三段，1–692，372 New / 63 Cross / 257 Replace。以正文 dateline 不是抓取时刻定期；同期例行 EDT 排期支持日界，不推准确的分钟。DataCite 20230502 登记查询取于 09:18:26.304113+08:00，四页共 973（跨学科登记、与 cs/new 不同人口）。按注册 12 个分类的主题检索与正文标题补检；初轮词面中有 46 New / 5 Cross / 19 Replace，含范围外与重复线索。收窄至语言模型架构/推理、训练适配与质量评测、多模态 backbone/生成/机器人、检索与执行预算；不逐条审 692 条。

## 完整题摘已读的首批提案

| 原件（v1） | 约束 → 增量 → 可检查的判断 | 拟评分与 owner |
| --- | --- | --- |
| [Causal Reasoning and Large Language Models](https://arxiv.org/abs/2305.00050v1) | 从自然语言取得背景约束，不等由数据识别因果；作者以不同类型的因果任务、提示和失败给出行为侧边界，需区分静态常识与正式识别。 | 2+2+3=7，WORLDVIEW-LLM-INTELLIGENCE。Ch8 已明确引用这篇，不先申请写入；核可比信息权限、误差人口及内部机制不可识别。 |
| [Explainable Verbal Reasoner Plus](https://arxiv.org/abs/2305.00061v1) | 自由文字分解不能直接执行和回放；EVR+ 让模型提出可执行符号 operator，显式支持嵌套循环/递归；需等训练和受控评估核可组合长度。 | 2+2+2=6，AGENT-PLANNING。限五个合成逻辑任务，不把它写成通用工具控制。 |
| [MMViT](https://arxiv.org/abs/2305.00104v1) | 多视图统一到单分辨率会损失计算/表达选择；不同视图各用多尺度编码，各尺度 cross-attention 融合；可比改动须隔离 view 与 stage。 | 2+1+2=5，MULTIMODAL-REPRESENTATION。核音频和图像分类是否是分别训练，不从多域等于跨模态联合。 |
| [SAM Meets Glass](https://arxiv.org/abs/2305.00278v1) | 通用分割不等透明材质或镜面有效；检查提示固定时玻璃边界的具体失败，以限定 zero-shot 感知可用性。 | 3+2+2=7，MULTIMODAL-REPRESENTATION。核 mask/提示模式、反侧与原评价数据；不把材料限定失败写成实际部署事故。 |
| [POUF](https://arxiv.org/abs/2305.00350v1) | 下游标签不可得时不能采用普通 SFT；以词或类提示给目标实例赋离散分布，在无标签目标域做提示或模型适配；核假标签/类别均衡假设及不可提供目标域时的边界。 | 2+2+2=6，TRAIN-SFT。 |
| [LLMs in Generating Unit Tests](https://arxiv.org/abs/2305.00418v1) | 对小程序的覆盖不能认证真实项目；HumanEval 与 EvoSuite SF110 设置下出现巨大覆盖差，并发现空断言和重复断言等独立质量问题。 | 3+2+2=7，PLATFORM-EVALUATION-SYSTEM；仅普通单元测试质量。检验语言、上下文、编译率和数据混杂，只采用支持外推边界的对照。 |
| [Class-Balancing Diffusion Models](https://arxiv.org/abs/2305.00562v1) | 平衡数据的样本质量结论未涵盖长尾；有限 CIFAR100/LT 实验证明存在类内多样性退化，作者加入分布调整正则作为训练侧选择。 | 2+2+2=6，MULTIMODAL-GENERATIVE-PARADIGMS；核尾类 FID/多样性和训练预算，不提前承诺普适。 |
| [How does GPT-2 compute greater-than?](https://arxiv.org/abs/2305.00586v1) | 行为输出只能推出局部比较规律；通过原模型路径干预验证近似充分的子图，区分 MLP 的阈值写入与输出 token 读出。 | 2+2+3=7，WORLDVIEW-REPRESENTATION；核转移任务、失败输入及方法选择，不宣传通用算术。 |
| [Reliable Gradient-free and Likelihood-free Prompt Tuning](https://arxiv.org/abs/2305.00593v1) | 某些接入只有推理 API 而无梯度/概率；逐步剥离观测权限并保持概率化提示分布以估计不确定性，需区分普通文本接口和可传 soft embeddings 的接口。 | 2+2+2=6，AGENT-PROMPT。核调用预算、温度、标签权限和不确定性评价。 |
| [Consolidator](https://arxiv.org/abs/2305.00603v1) | 适配时学习自由度、分发资产大小和推理成本并不相同；使用组连接并分训练→存储、加载→推理两个合并阶段，核代数等价与可比较存储费用。 | 2+2+2=6，TRAIN-LORA。限预训练 ViT 所测任务。 |
| [Learning to Reason and Memorize with Self-Notes](https://arxiv.org/abs/2305.00833v1) | 一次只读输入、末尾写 scratchpad 的分工，可变为边读边插入的离散工作状态；应核插入监督、可见窗口、实际 token 成本和长度外推。 | 2+2+2=6，WORLDVIEW-LLM-INTELLIGENCE。 |
| [Outline, Then Details](https://arxiv.org/abs/2305.00909v1) | 单次平坦 code 序列把全局结构和局部词面一起预测；用 AST 拆骨架与填充并分阶段生成，核同输入、样本预算与校验。 | 2+2+2=6，AGENT-PLANNING；只普通程序合成与评价，不处理漏洞或攻击自动化。 |
| [Synthetic Cross-language Information Retrieval Training Data](https://arxiv.org/abs/2305.00331v1) | 翻译英语训练源固定域及 translationese；让生成器基于本地语言原段落提出区分正/负段的英文 query，把内容来源和查询合成分开。 | 2+2+2=6，AGENT-RAG；核同语言域、人数及 positive/negative 质量处理。 |

## 初排、修订与仍待定点

- 排除样本 [2305.00447 TALLRec](https://arxiv.org/abs/2305.00447v1)：完整摘要是把少样本 LoRA/SFT 用于电影/图书推荐，两任务收益和单卡配置不是新的训练或推理机制；需独核是否有可迁移反证，而不只是领域指标。排除 [2305.00948 Linguistic Models](https://arxiv.org/abs/2305.00948v1)：主要是理论语言学定性实验题型和提示指南，暂无改变项目评价接口的可比证据。
- 近线 [2305.00581](https://arxiv.org/abs/2305.00581v1) 的多模态图先验有可比图/非图机制，暂待短查到底改变信息权限、bias 或只增加预处理模块；[2305.00567](https://arxiv.org/abs/2305.00567v1) 的 offline preference/return 条件和 Pareto front 在 MuJoCo，待核是否比建立应用 benchmark 更多一层可迁移决策控制。
- [2305.00729](https://arxiv.org/abs/2305.00729v1)题摘完整已读，目标变化导致全局/纹理表征差异有准入潜力，但已找到 ICLR 2023 同机制正文版本线索；先核可追溯公开日、是否早稿和重要新内容，未先列为新候选。
- Replace 定点：H3、BLIP-2、Dataless Knowledge Fusion、PERKS 与 AccelTran 等先恢复当期确版和同一机制的差分，不读无关整篇，也不由版本号认证重要修订。对有潜在安全风险或离题的条目仅在安全范围内记录排查边界，不读启用细节。

请主协调校准首批和近线排除；只读到题摘的项目尚未计任何精确证据审阅，没有 Books PRE。

## 日期和修订补核

- 精确 [2305.00586 DOI](https://api.datacite.org/dois/10.48550/arxiv.2305.00586)：原件显示 `arxiv.content`、`findable`、`Submitted(v1)=2023-04-30T21:44:21Z`、`registered=2023-05-02T01:15:28.000Z`。以当期日程下界 05-02T00:00:00Z 和登记上界组合，整个区间均在 BJT 05-02；与实际 05-02 公告相符。这是单篇交叉核对，不扩大日期到所有条目。
- [H3 v3](https://arxiv.org/pdf/2212.14052v3) 对 [v2](https://arxiv.org/pdf/2212.14052v2)：精确两 PDF 共 27 页，PDF 文本逐页归一空白后只第 1 页有词差（主要作者通讯身份、页脚版号），第 2–27 页文本一致；当窗未见改变 SSM 机制或公开的同协议结果。只建议关闭本次修订，不声称复验图件二进制。
- [BLIP-2 v2](https://arxiv.org/pdf/2301.12597v2) 对 [v1](https://arxiv.org/pdf/2301.12597v1)：逐页定位核心变化是 EVA-CLIP 的 ViT-G → ViT-g 写法，§2 引文增加、参考文献重排。p4 的 EVA-CLIP Fang 2022 来源不变，p6–8 相应行的组别、参数量与数值不变，附表 7 的 COCO caption 设置同一；没有实际换模型的证据。冻结视觉编码器与 LLM、两阶段 Q-Former 和比较协议早已披露，不重收。
- [Dataless Knowledge Fusion v3](https://arxiv.org/pdf/2212.09849v3) 对 [v2](https://arxiv.org/pdf/2212.09849v2)：19 页中正文修改集中于第 6 页 Table 1 标题补明 RoBERTa-base，并修正排版；表数与融合机制不变。建议关闭修订，不把补标签变成异架构结果。
- [PERKS v3](https://arxiv.org/pdf/2204.02064v3) 对 [v2](https://arxiv.org/pdf/2204.02064v2)：核心 persistent time loop、协作同步和部分输出寄存器/SM 缓存已是旧稿；v3 §§6.2、6.4 新增 Bricks / PPCG 竞争路径，Fig.5 更新 2D/3D 同类比较，且对 STENCILGEN 的均值在 V100 仅约 1.02 倍。这是持久驻留在强基线与小/大空间下的适用边界，不是 v1 机制再发。请校准此项是否作重要修订保留（不重新评分，拟 INFER-GPU-MEMORY）。同为 A100/V100；CG 的 Ginkgo 对照在 v2 已有，不误称 v3 新增。
- Google Pubs [当期 HTML](https://web.archive.org/web/20230501185005id_/https://research.google/pubs/)的卡片是 Angular 模板，但内嵌 `publicationsJsonPath`；实际读取了[配套 JSON 05-01 18:50:06Z 回放](https://web.archive.org/web/20230501185006id_/https://research.google/static/data/publications-f5a16c70a12efcb4fe21934d9791631f58d6603a2f6e8441a06861fddf3cf601.json)，HTTP 200，Memento 同时刻（05-02 02:50:06 BJT），5,049,911 字节，原实体 SHA-256 等于文件名中的摘要。数组 15,081 条，2023 年 178 条、176 标 `is_google`，只读到 `year`，BibTeX 无 month，无法按日定论文。跨年论文不扩成逐项队列。原件缓存 `/tmp/asd-may01-10/0502/google-publications-replay.raw`。Google Research [Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-01T16%3A00%3A00Z&published-max=2023-05-02T16%3A00%3A00Z&max-results=50)为 0；对目录缺口只接受带日粒度的官方记录或具名同期原文。
- Meta 同期 [Research 03:25:55Z](https://web.archive.org/web/20230502032555id_/https://research.facebook.com/)、[Publications 08:20:56Z](https://web.archive.org/web/20230502082056id_/https://research.facebook.com/publications/)与 [Blog 08:26:42Z](https://web.archive.org/web/20230502082642id_/https://research.facebook.com/blog/)三份原件均实际 HTTP 200 且原 Memento 匹配。首页 6 个论文入口、3 则 04-13～17 的消息，Blog 为编辑展示。论文首屏 10 条显示日期 06-18～08-06，误当发布日会倒置证据；[实际 Load More 路径](https://web.archive.org/cdx/search/cdx?url=https%3A%2F%2Fresearch.facebook.com%2Fpublications%2Fpage%2F1%2F%3Fs&from=20230501160000&to=20230502155959&matchType=exact&output=json)及异步分页路径 `/mcresearch/async/publicationsloadmore/` 的当窗精确 CDX 返回空。FAIR、机器学习、语言、视觉、系统 5 个实际主题入口亦无精确捕获；不扩到其它学科或重扫。缓存 `/tmp/asd-may01-10/0502/meta-*.raw`；只按同期后续页、定日机构发布或具名原件重新检查。

## 主协调首批校准回执

主协调独立读过本期 13 个拟入选及 TALLRec、理论语言学原始摘要。12 项按表中限定主张进入精确证据流程；2305.00603 Consolidator 有 ICLR 同稿信号暂不确认首发。2305.00581 的图 adjacency 作为 quasi-attention prior，有基线比较，进入待日期确认的证据流程；2305.00567 先查 ICLR 早稿。TALLRec/理论语言学两项说明可保留。特别边界：常规单测不扩为攻击流程，00593 的 soft input API 不等文本 API，MMViT 的不同输入 view/scale 不签共同跨模态训练，因果 benchmark 不等数据识别，GPT-2 区间仅两位年份不签通用算术。EACL 及其他更早发表信号仍需定点核，准入不等证据通过。

作者另由 [2305.00729 原仓 04-18 README](https://github.com/naver-ai/cl-vs-mim/blob/7092ea4ca233dd64f7aa3dd3e584c89ee722d633/README.md)查到精确 [OpenReview forum azCKuYyS74](https://openreview.net/forum?id=azCKuYyS74)。仓提交时间只表明对应快照存在，待独核论坛日期和是否同一正文；不可按 05-02 arXiv 重新签首公开。
