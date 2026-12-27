# 2023-03-11 Daily：来源与首批准入

作者：本对话协调者。本日只处理北京时间 2023-03-10（UTC `[03-09 16:00, 03-10 16:00)`），未用 Catchup；暂存原件 `/tmp/asd-20230311-coordinator`。

## 窗口与来源

- [精确窗 CS CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230309160000&to=20230310155959&output=json&filter=statuscode:200)为空；同形 CL/LG/export 也为空。定点 Availability 找到 [16:58:26Z CS 原始榜](https://web.archive.org/web/20230310165826id_/https://arxiv.org/list/cs/new)。虽然捕获在窗末之后，正文页头及三个分组均明确 Fri, 10 Mar 23；名义纽约公告为前一晚 EST 20:00，对应北京 09:00；不写成单篇精确时刻。原始 HTML 的 SHA-256 `67717989d2f8d49f9f06d8bfedf23cf0c6433eca48548a07f83c3851ecf77ecb`。实物显示 1–529，共 529 个不同 ID，New 1–285、Cross 286–328、Replace 329–529。另一个较晚快照也载此公告，不能拿快照日重新归属。
- [DataCite UTC 窗](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-03-09T16%3A00%3A00Z+TO+2023-03-10T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000)元数据 `total=696`、实际 683 个唯一 DOI、无 next；登记均为 03-10 01/02Z。以实际数为准；不能推断差额为缺论文，不能代原榜或更版时间。只对语言及多模态训练、 Serving/基础设施、扩散、后训练、Agent、评估的标题、同义主题与相关分区做定位；仅相关和含糊线索进一步读题摘或确版，不把 529 或 683 转为证据队列。
- OpenAI [News RSS](https://openai.com/news/rss.xml)实取 1492、窗口内零条；[GPT-4 发布](https://openai.com/index/gpt-4/)署 03-14，研究内部活动不能算本日首发。Anthropic [窗内快照](https://web.archive.org/web/20230309171557id_/https://www.anthropic.com/research)回放为 gzip 内容，解开有 Research 条目而非日期全集；可核线索如 Moral Self-Correction（02-15）、Constitutional AI（2022），[观点原文](https://www.anthropic.com/news/core-views-on-ai-safety)署 Mar 8，[Claude 正式发布](https://www.anthropic.com/news/introducing-claude)署 Mar 14，均不算本窗。缺可界定同日新增的完整题录。
- Google Research [原 Atom 切片](https://blog.research.google/feeds/posts/default?published-min=2023-03-09T16%3A00%3A00Z&published-max=2023-03-10T16%3A00%3A00Z&max-results=50)实际一条，BirdCLEF 2023 在 03-09T11:27:00.002-08:00，即北京 03-10，属暂停的 AI for Science，不进正文审阅。Pubs/DeepMind 精确 CDX 实空，Pubs 03-12 19:46Z、DeepMind 03-12 05:38Z 近邻不代现窗。
- Meta Newsroom [精确窗](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-09T16:00:00&before=2023-03-10T15:59:59&per_page=100&_fields=link,date_gmt,title)实返 `[]`，不代 FAIR。FAIR [原目录 03-09 16:55:13Z](https://web.archive.org/web/20230309165513id_/https://research.facebook.com/publications/)窗内可读，包括可定位的 Avatars Grow Legs、Active Image Indexing、Que2Engage、TPP；聚合卡片不证明首发，[下一页](https://web.archive.org/web/20230309165513id_/https://research.facebook.com/publications/page/1/?s)实际回放至 02-06，仍缺连续同期目录。[Casual Conversations v2 同数据集公告](https://about.fb.com/wp-json/wp/v2/posts?slug=more-inclusive-dataset-to-measure-fairness-in-ai&_fields=link,date_gmt,modified_gmt,title)有 `date_gmt=2023-03-09T14:30:14`（北京 03-09 22:30:14，早于本窗），修改时间不代公告。另核本窗原榜 New #6 [确版论文](https://arxiv.org/html/2303.04838v1#S3)，DOI 登记 UTC 03-10 01:49:28；只检查论文明细（采样人口与属性的自报/标注口径及其缺口）相对既有发布是否值得保留，绝不重报数据集首次发布。
- [Seed 历史回填](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)同形四类均 `total=0/has_more=false`。Z.ai [GLM-130B](https://api.github.com/repos/THUDM/GLM-130B/commits?since=2023-03-09T16%3A00%3A00Z&until=2023-03-10T15%3A59%3A59Z&per_page=100)、ERNIE [官方项目日志](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-03-09T16%3A00%3A00Z&until=2023-03-10T15%3A59%3A59Z&per_page=100)均明确 API 限额，不代技术目录。现行目录不能建立 DeepSeek、MiniMax 或 ERNIE 的同窗历史覆盖。[通义千问初发](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)、[MiMo 路线](https://github.com/XiaomiMiMo/MiMo)和 [Moonshot 发行人资料](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)的具名计划均较晚，不回推母机构；Hunyuan 用户暂停未访问。

## 拟入选的当窗首发

| 原榜位置 / 确版 | 需要验证的增量 |
| --- | --- |
| #20 [nl2spec](https://arxiv.org/abs/2303.04864v1) | 使人能逐段纠正形式规格与文字的映射；规格证据不同于模型生成成功，限普通规格验证。 |
| #37 [Baldur](https://arxiv.org/abs/2303.04910v1) | whole-proof 候选与失败反馈修复替代一步步搜索；比较普通 Isabelle 形式证明，保 checker 和预算，不适用于密码或漏洞研究。 |
| #48 [X-Pruner](https://arxiv.org/abs/2303.04935v1) | 可学习的归因掩码改变结构裁剪选择；分类、预算与实际算子收益要分开。 |
| #54 [InfoBatch](https://arxiv.org/abs/2303.04947v1) | 用随机保留与重标权控制剪样的期望梯度；无偏不等单步、收敛或最终质量等价。 |
| #72 [Masked Visual Prompt](https://arxiv.org/abs/2303.04998v1) | 让下游读口保留掩码图像生成训练的接口，和判别式 prompt 比较需分任务。 |
| #81 [Edge Quantization](https://arxiv.org/abs/2303.05016v1) | 该 arXiv v1 是扩展稿：先比既有出版版与新增平台/对照；只核原稿真正新且可归属的证据。 |
| #99 [LDGM](https://arxiv.org/abs/2303.05049v1) | 条件、布局属性范围和去噪状态解耦；只看结构化布局机制，不把视觉好坏当布局约束。 |
| #104 [ICL-D3IE](https://arxiv.org/abs/2303.05063v1) | 文档布局与困难示范的覆盖分开构造，改变示例选择决定；核模板、输入与评价是否同人口。 |
| #116 [Dynamic Token Halting](https://arxiv.org/abs/2303.05078v1) | token 何时不再更新成为可训练决策；核计算 proxy 与部署开销分开，限视觉检测不授安全。 |
| #133 [SLCA](https://arxiv.org/abs/2303.05118v1) | 特征慢更新与分类器后校准分别影响类增量偏置，核固定旧任务信息及新域反侧。 |
| #134 [R-Tuning](https://arxiv.org/abs/2303.05122v1) | 冻结视觉语言模型在开放集的标签偏置和未知词条件；不同于后来 LLM Refusal-Aware Tuning。 |
| #136 [Cones](https://arxiv.org/abs/2303.05125v1) | 梯度选择、替换与多概念合成可分核；受限图像概念干预不等知识地址或版权素材。 |
| #144 [Frozen LM for Neural Retrieval](https://arxiv.org/abs/2303.05153v1) | 以实体上下文目标和冻结表示的普通检索对照改变零样本检索验证；不当所有 RAG 都受益。 |
| #198 [Dynamic Stashing Quantization](https://arxiv.org/abs/2303.05295v1) | 压缩的是供反传使用的激活副本，需同时核读/写、量化偏差和原精度计算，不能当 INT8 推理。 |
| #207 [Replacement as Self-supervision](https://arxiv.org/abs/2303.05313v1) | 图文对原句替换提供弱监督硬负例，不等人工区域注释或因果视觉对齐。 |
| #214 [Cloudless-Training](https://arxiv.org/pdf/2303.05330v1) | 跨地域训练的资源调配与参数版本同步为两个问题；核 WAN 下局部计算、异步老化与实际模型/规模。确版 HTML 失败，已取 PDF。 |
| #215 [Adaptive Calibrator Ensemble](https://arxiv.org/abs/2303.05331v1) | 同一温度随校准数据难度移位而失配，以预备难度分层和适配比较。 |
| #219 [MMCosine](https://arxiv.org/abs/2303.05338v1) | 较强模态控制分类头和模态表征塌缩不等同；限论文音视频普通表征与分类实验，不取音视频媒体。 |
| #232 [3DGen](https://arxiv.org/abs/2303.05371v1) | 三平面 AE 和条件扩散分工后仍需渲染/曲面质量的独立比较；不冒充可交互世界模型。 |
| #233 [Quantizing Code Models](https://arxiv.org/abs/2303.05378v1) | 代码普通任务能力、内存与量化配置的权衡；限定善意任务汇总，不读安全攻击。 |
| #245 [MathPrompter](https://arxiv.org/abs/2303.05398v1) | 比较独立形式的解与一致性，而不是只看一次采样；一致并非正确性证明。 |
| #252 [disco](https://arxiv.org/abs/2303.05431v1) | 先分布施加软/硬约束、再近似抽样和训练，待核更早工件、增加的实现和受测范围。 |
| #257 [Restoration based Generative Models](https://arxiv.org/abs/2303.05456v1) | 拆分前向退化与逆向恢复目标，明确假设及速度/保真对照。 |
| #267 [Cal-QL](https://arxiv.org/abs/2303.05479v1) | offline value scale 会影响 online 探索，分别测离线初始化和少量在线交互成本；只检视善意 RL benchmark。 |
| #277 [Grounding DINO](https://arxiv.org/abs/2303.05499v1) | 语言条件在特征、查询与联合解码三处实现，分开 closed/open 的测试人口和配置；不采用 v2 之后补录。 |
| #283 [PG-TD](https://arxiv.org/abs/2303.05510v1) | 用普通程序测试结果反馈候选树搜索，而非独立抽取完成字符串后只看 token；额外测试及探索预算计费。 |

## Replace 的定点增量

- #414 [Explanation Evaluation v2](https://arxiv.org/html/2210.07126v2#A2.SS4)：完成 v1/v2 定点对照。100 题池／抽取 25、Bonferroni、三组 agreement .42/.30/.33 与原历史图片对照已在 v1 附录，不算已验证的新增人评或样本；初筛建议撤回，不重报数据。
- #427 [BT² v2](https://arxiv.org/html/2211.03989v2#A5)：新表 8 有 50k ImageNet 子集的五次新模型训练重复，旧模型只训一次；限作为跨版本兼容评价的不确定性增量，不重收转换方法。
- #440 [Style Transfer v2](https://arxiv.org/html/2211.13203v2#S4.SS3)：stochastic inversion 在 v1 已有；v2 新增反演本身的消融、强度与条件注意力的拆项及人评。只取普通图像编辑的内容/样式取舍，不采素材、不称产权或任意文本控制。
- #458 [TW-BERT v3](https://arxiv.org/html/2301.01953v3#S3.SS3)：v2 相同位置讲细粒度对齐；v3 增层次式 frame selector 和更新的评估，需分清跨模态读取和帧筛选的差异，而非普通长视频宣传。
- #497 [DREAM v2](https://arxiv.org/html/2302.14416v2#S4.SS3)：v2 Tables 3/5/7 的三处对照分别可对 v1 Tables 4/6/8，聚类、匹配消融和 10 IPC 的早晚工作点不是 v2 首增。速度概括从 10 倍修到超过 8 倍不是新对照；不从修订重收方法。
- [Structured-SSM RL v2](https://arxiv.org/html/2303.03982v2#S4.F4)：§4 的 Fig. 4 及 Algorithm 1 的观测／动作投影和三次 seed 口径 v1 已有，未发现有实质变化的新实验。
- [VQ Tokenizer v2](https://arxiv.org/html/2212.03185v2#S3.F5)：[独立复核](ADMISSION_EDGE_VQ_INDEPENDENT.md)定位到 v1 Fig.4 已有同一个 baseline 与增强版的重建／AR 反例，v1 §3.2 已有真值 token 上文，v2 只是重排图并重述。Tables 2、3 数值亦相同，不重收。不获取原图。
- [Check Your Facts v3](https://arxiv.org/html/2302.12813v3#A1.T7)：原人评 Table 3 的 usefulness／humanness 仍为 34.07/30.92 对 45.07/35.22，新增附录 T7–T9 是三个场景提示词模板，没有足以重收的机制、对照或能力证据。

新条目去重：#252 [NAVER 发表页](https://europe.naverlabs.com/research/publications/disco-a-toolkit-for-distributional-control-of-generative-models/)明署 03-08，已公开同一工具、目标与实现身份，页面时刻未强行归给任何日起；未核得 v1 另有独立实质贡献，不以 03-10 榜重报。#81 的 arXiv 备注只写 ICFEC 接收的短文，不足以证明更早已发布；[正式会议出版](https://doi.org/10.1109/ICFEC57925.2023.00009)在 05 月会议批次，[NSF 保存稿](https://par.nsf.gov/servlets/purl/10428367#page=1)确认是同一长版 v1，待独立确认历史首公开和平台对照的项目相关性。

代表性排除：医学建模/测量用词的因果图，以及生物、医学、材料等按范围停在相关性；[RBF coresets](https://arxiv.org/abs/2303.05151v1)理论只为 RBF 特定损失，不当作深度模型训练的通用数据缩减。安全/加密/攻击指向材料不打开、不给方案，也不派发。当前为准入稿，不能代 §6。
