# 2023-02-21 Daily：发现与首批准入校准

本窗：北京时间 2023-02-20；对应 UTC `[2023-02-19T16:00:00Z, 2023-02-20T16:00:00Z)`。本文件是作者记录，不是独立复核。

## 原始公告和范围

- [Wayback CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230219&to=20230221&output=json&filter=statuscode%3A200) 返回一条 HTTP 200。实际[重放原页](https://web.archive.org/web/20230220213801id_/https://arxiv.org/list/cs/new) HTTP 200，`Memento-Datetime: Mon, 20 Feb 2023 21:38:01 GMT`。页内 dateline 为 `Submissions received from Thu 16 Feb 23 to Fri 17 Feb 23, announced Mon, 20 Feb 23`，New #1–211、Cross #212–260、Replace #261–445，全榜一页。重放发生在北京次日，不作公开时刻。原页临时缓存 `/tmp/asd-0221.HUJ7KWFi/cs-new.html`，SHA-256 `42f1f8c831302e57f820a60ff89eb35346daa21c96d1aa36a7cb77e14cf065dc`。
- [同期公告规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51) 对应页头的通常批次为美东 02-19 20:00，不能当逐篇最早界。按[独立校准](ADMISSION_INDEPENDENT.md)，LayoutDiffuse v1 实际提交 `2023-02-16T14:20:25Z`，早于美东周四截止；本窗归属直接用 New #151 的同期公告，不把该篇的名义提交窗口套成北京 02-20。逐项同名 `arxiv.content` 的 `findable` DOI 登记只作交叉核对和较晚上界，不作实际时刻、全球首发或 Replace 的证明。
- 入口先分语言训练、生成/多模态、模型评估、工具/规划、模型计算/分布式训练等主题看相关标题，再读入围完整题摘；不把 445 条变成逐条任务。题名可明确判在限制范围外的内容不打开摘要或正文。机构、替换与补检的收口待续。

## 首批准入：待独立校准

下列 DOI 登记均为 2023-02-20 UTC；可从 `https://api.datacite.org/dois/10.48550/arXiv.<ID>` 复查。评分为预审最低深度，不按数量停止。

| 原件 | 原榜序号；UTC 登记 | 建议和实际新增 |
| --- | --- | --- |
| [THC v1](https://arxiv.org/abs/2302.08545v1) | New #6；01:44:02 | 拟入选 `TRAIN-DISTRIBUTED-TRAINING`。逐向套用压缩器仍有服务器解压、聚合与再压缩；作者改为可直接聚合的量化表达，需按收敛目标比较通信节约、聚合位置和精度误差。这里的同态指压缩域数值聚合，不处理密码。 |
| [PAC Prediction Sets v1](https://arxiv.org/abs/2302.08703v1) | New #80；01:47:52 | 拟入选 `PLATFORM-EVALUATION-SYSTEM`。候选程序集合指数增长；缩成带洞的 AST 并以校准约束覆盖率，改变模型该交完整答案还是只交可承诺部分的接口。覆盖参考答案不等于已证明语义正确。只看普通结构化输出与不确定性。 |
| [LayoutDiffuse v1](https://arxiv.org/abs/2302.08908v1) | New #151；01:52:47 | 拟入选 `MULTIMODAL-GENERATIVE-PARADIGMS`。直接全量训练不是接入几何约束的唯一途径；在预训练扩散器装布局感知注意力与任务提示，比较参数/样本开销与空间对齐，不能据题摘判普遍优于全调。 |
| [Massively Multilingual Shallow Fusion v1](https://arxiv.org/abs/2302.08917v1) | New #154；01:53:00 | 拟入选 `MODEL-MOE`。密集外部 LM 推高每步打分计算；用既有 top-2 GLaM 跨语言扩容，在相近活跃计算下检验浅融合长尾收益。不把这篇当作新增路由，也不从计算相近推出服务时延或常驻内存相近。 |
| [A Simplistic Model of Neural Scaling Laws v1](https://arxiv.org/abs/2302.09049v1) | New #207；01:56:07 | 拟入选 `WORLDVIEW-SCALING-LAW`。以构造过程和记忆型预测器分开“能看到幂律”和“知道自然语言渐近熵率”，可改变对经验拟合的外推边界。检查定理条件，不把人造过程当真实语料证据。 |
| [Consistent Diffusion Models v1](https://arxiv.org/abs/2302.09057v1) | New #211；01:56:18 | 拟入选 `MULTIMODAL-GENERATIVE-PARADIGMS`。标准 score 损失只约束前向加噪样本；训练加入自身轨迹上的跨时刻一致性，处理推理时迭代漂移。需厘清新增训练成本、理论条件及与少步生成的区别。 |
| [JEIT v1](https://arxiv.org/abs/2302.08583v1) | Cross #217（主 eess.AS）；01:44:56 | 拟入选 `MULTIMODAL-REPRESENTATION`。分离 ASR 适配阶段不是引入非配对文本的唯一方法；在共享内部 LM 上并行配对音频/文本损失与仅文本损失，检验分支隔离下罕见词收益，和外接解码 LM 是不同路径。 |

## 分层排除与待定样本

| 原件 | 处置理由 |
| --- | --- |
| [Foundation Models for Natural Language Processing](https://arxiv.org/abs/2302.08575v1) | New；题摘明确是教科书型综述、应用索引与展望，未提出新机制、反例或对照。 |
| [InstructABSA](https://arxiv.org/abs/2302.08624v1) | New；完整题摘指出在三种情感子任务上用含正、负、中性例子的指令微调，报告域内数据结果；没有识别既有指令微调的新成立条件。不是因为效果只见小模型而排除。 |
| [Multimodal Subtask Graph Generation](https://arxiv.org/abs/2302.08672v1) | New，边界样本；题摘支持从弱标注视频构图及下一步预测提升，尚不能把图指标当作可执行因果前置条件，拟定点检查是否有对齐噪声的可迁移新机制，不预先关掉。 |
| [State Augmentation for Preference RL](https://arxiv.org/abs/2302.08734v1) | New，边界样本；题摘中加状态增强训练几项控制任务，在 PEBBLE 上较早提升；拟定点看不变性是否只是把既有图像增强用于控制状态，不能将结果直接扩为语言偏好学习。 |
| [Transformer Locality for Speaker Verification](https://arxiv.org/abs/2302.08639v1) | Cross，范围样本；需与 JEIT 的非配对数据接口区别，以说话人判别为目标，不以语音分类标签或领域指标推断模型系统贡献。 |
| [Sparse Upcycling](https://arxiv.org/abs/2212.05055) / [ToM Task Alterations](https://arxiv.org/abs/2302.08399) | Replace #380/#443；不是既有初版重复入选。已取官方版本页，待定点比对稀疏继续训练对照及 ToM 反例是否确有变化。 |

## 独立校准后增量

- [独立回执](ADMISSION_INDEPENDENT.md)通过首批 7/7；不是最终复核。确版 HTML 已取得，关键证据入正文。
- [DataCite 原查询](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-02-19T16%3A00%3A00Z+TO+2023-02-20T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)两页 `meta.total=556`；缓存 `datacite1.json`、`datacite2.raw`，只用登记字段、同版身份和主题补线索。未用 Catchup。主题停止点同榜 #445，不以 556 冒充本窗原榜或候选规模。
- #64 MSG2 有可核的候选增量：[v1 §4.1–4.2](https://arxiv.org/html/2302.08672v1#S4) 用视觉–字幕读出缺失的 subtask 状态，再从只有“进行中即前置满足”的观察推断稀疏布尔条件；未开始不是负标签，朴素正例准确率会偏向空条件。需另看人工图和离线下一步，不称干预因果或执行保证。建议 `AGENT-PLANNING`，等待增量准入复核。
- #95 Preference RL 补读[确版 §3–Results](https://arxiv.org/pdf/2302.08734v1#page=2)。叠加前后帧像素 mask 的高斯模糊、沿用原比较标签和 reward 向量一致性；式 (4) 将变化像素设为 1，式 (5) 按 1 取模糊值，但文字把风格像素描述为应扰动对象，不能把该版读成已验证的标签保真掩码。三组只对照 PEBBLE 的整套配置，以模拟器奖励充当人类效用，不能分离扩增与一致性贡献或证明不变性条件。作者建议不纳入，保留该高影响机制/证据冲突供独立复核。
- Replace #404 [Multimodal-CoT v4](https://arxiv.org/pdf/2302.00923v4) 的正文增量见 **§6.4/Table 8/App. C Fig. 12**（早期手稿位置有误，按[非作者复核](ADMISSION_SUPPLEMENT_INDEPENDENT.md)修订）；正确 CoT 却错误选项占答错组 3/50。结论修正百分点但导言仍写 16%，Table 8 和正文旧常识比例不一致，不采用冲突百分比或重收旧性能。#386 [GENIE v2](https://arxiv.org/pdf/2212.11685v2) 相比 v1 添 CommonGen、同预训预算的 γ 与时间抽样对照及摘要外部评价（Tables 3、5、7、8）；已校准，保留五次择优和指标反侧。
- Replace #380 [Sparse Upcycling v2 §4 Fig. 3](https://arxiv.org/html/2212.05055v2#S4.F3) 和 [v1 Fig. 3](https://arxiv.org/html/2212.05055v1#S4.F3) 的 SVG 实际不是同一组标点：右图 SuperGLUE 点值及零额外预训练的 dense 参照线变了，v2 App. A.2.1 新明确每点平均 3 次微调，正文由特别强调不单调改为趋势更明确；初始预算的 Base upcycling 点仍落在 dense 参照线之下。右图横轴是额外预训练 TPU-core-days，不含旧 dense 沉没成本，也不是全链路微调开销；Base/Large 两侧学习率和 expert dropout 并非完全相同。未给逐次方差、没有因果隔离或确认每个点怎样重采，不采用同一视觉图的标点变换来判断语言。Fig. 4 的 120% 交叉论证和复制专家机制是旧的。按变更版证据拟加入、不重复评分，不改 Ch21 的初始化与路由所有权。#443 [ToM v2](https://arxiv.org/pdf/2302.08399v2) 对 v1 定点核：补文献、改文字、明确 GPT-3.5 指可用迭代，关键设定和案例结果未见改变，不采用后来 v3。#279 FQ-ViT 实质纠错另列。
- 已限读的非实质更版：#306 [Write and Paint v3](https://arxiv.org/pdf/2206.07699v3) 相对 v2 的提取正文归一后仅见页分隔与 arXiv 版头；#400 [Input Perturbation v2](https://arxiv.org/pdf/2301.11706v2) 只见致谢/分页差；#402 [AudioLDM v2](https://arxiv.org/html/2301.12503v2) 对 [v1](https://arxiv.org/html/2301.12503v1) 的主文段落差值只见致谢，不采用样本音频或重报旧实验；#403 [Stable Target Field v2](https://arxiv.org/pdf/2302.00670v2) 是版面和后续研究措辞，未替换目标场约束或实验证据；#442 [Efficiency 360 v2](https://arxiv.org/pdf/2302.08374v2) 可提取内容只变版本标识，无可见技术新主张。同一修订有后来版本时不合读。
- Replace #344 [Kernel view v2](https://arxiv.org/html/2210.05643v2#S6) 的官方提交为 02-17 14:43:20Z；v3 提交在 05-03，不能用于本窗。对 [v1](https://arxiv.org/html/2210.05643v1) 的 §5/Fig. 2 对照，本版 Table 1/§6.2–6.3 将 eNTK 替代任务、线性化与固定特征分别打标：14 个少样本任务中 11 个核模型可比较但仅 9 个满足作者的核行为判据；AG News 是前者不蕴含后者的具名反例，学习率是作者解释而非单变量因果。SignGD 理论、LoRA 近似和线性化检验在 v1 已有，不重报原机制，表内人工阈值与单一协议不外推。作为评价证据差分拟加入、不重复评分；Ch4 现有正文已把核近似与实际轨迹/漂移分开，不把新表转成全局诊断阈值。

## 机构来源快照

- 原 UTC 窗逐条按域查询 [CDX](https://web.archive.org/cdx/search/cdx?url=openai.com%2Fresearch%2F&from=20230219160000&to=20230220155959&output=json&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Clength&limit=20)。OpenAI 同页有一次[原榜重放](https://web.archive.org/web/20230219232645id_/https://openai.com/research/)（原件 gzip，解压见 `OpenAI Research`，含 Milestones/Blog/Publications），可见条目无具名當窗相关技术发布，[官方 News RSS](https://openai.com/news/rss.xml) 实查 1492 项、可见尾至 2015、按原 pubDate 过滤北京时间本窗。后者是可见发布 archive，不签内部漏项无误。
- [Google Research Blogger 官方 Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-02-19T16%3A00%3A00Z&published-max=2023-02-20T16%3A00%3A00Z&max-results=50) 窗口无 entry；Google Pubs 与 DeepMind 同期 research/blog 精确 CDX 为空，不能说目录无发布。Google 作者确版 JEIT、GLaM 由同一 arXiv 家族核对，不重复计。
- [Meta Newsroom API UTC 范围](https://about.fb.com/wp-json/wp/v2/posts?after=2023-02-19T16%3A00%3A00Z&before=2023-02-20T16%3A00%3A00Z&per_page=100&_fields=link%2Cdate_gmt%2Ctitle) 1 条，实际 `date_gmt=2023-02-19T20:00:52` 在本窗，但 Meta Verified 创作者订阅是范围外；旧 FAIR Publication 和 blog 同窗精确 CDX 空。Anthropic Research/News、Qwen、DeepSeek、Moonshot、Z.ai、ERNIE、MiMo、MiniMax 英文/中文所注册入口的同窗精确 CDX 亦空。空索引不是来源无材料。
- [Seed 公开论文年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)的默认返回 `total=0/has_more=false`，不能代英语原始响应。协调方授权核本批取得的对应 200 原件 `/tmp/asd-febmar23/seed-US-1.raw`：共 11 项、无下一页；独立读取 `ArticleMeta.ID=22`、`PublishDate=1676822400000`（北京 02-20 00:00），英文标题 ByteTransformer，外链只到 [2210.03052](https://arxiv.org/abs/2210.03052) 和[作者仓](https://github.com/bytedance/ByteTransformer)。同一原发 v1 为 2022，[已验收 02-01 当日正文](../../01/README.md#bytetransformer-v2)核 v2 的北京 01-31 Replace （#855），属于已处理的重要修订；没有 02-20 新版正文或工件事件，不用目录重定日期。同期 UTC 过滤，[GLM-130B](https://api.github.com/repos/THUDM/GLM-130B/commits?since=2023-02-19T16%3A00%3A00Z&until=2023-02-20T16%3A00%3A00Z&per_page=100) 和 [ERNIE develop](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-02-19T16%3A00%3A00Z&until=2023-02-20T16%3A00%3A00Z&per_page=100) 均 HTTP 200 空；只证明所查分支接口无返回，无法替代同期研究目录。

到期来源已据实际可得材料处理，保留机构恢复条件。三处 Books 写权已释放；[整日独立验收](FINAL_INDEPENDENT.md)通过。Hunyuan 按用户暂停，未查询。

## 尾批主题回读与有影响的更版

只补同窗筛选中机制比较明确的条目及具名更版，不把原榜各类变成全量审阅队列。下表登记时刻均为同一 UTC 2023-02-20，公告日仍以原榜为主。

| 条目 | 原榜 / 登记 | 处置供独立核证 |
| --- | --- | --- |
| [Explicit and Implicit KD v1](https://arxiv.org/html/2302.08771v1#S3) | New #109 / 01:49:31 | 候选：教师可用而原训练样本不可用时，把无标签替代数据的置信筛选与蒸馏目标分开；Table 1 有阈值和类别过滤的反侧，强过滤时退化，影响如何纳入替代数据。局部 CIFAR 蒸馏，不作 LLM 或无数据承诺。 |
| [MixNeRF v1](https://arxiv.org/html/2302.08788v1#S4) | New #116 / 01:49:55 | 候选：在少视图下将单射线的目标改写为混合分布、加入深度约束；比较相同 ray 样本预算和附加几何目标，不把不同样本数的比较称为同墙钟。CVPR 正式稿后发，不替代本版。 |
| [Referential Communication v1](https://arxiv.org/html/2302.08913v1#S4) | New #153 / 01:52:55 | 候选：冻结异构视觉网络，以共同任务训练投影通信层；对比成对与多方训练、离散/连续瓶颈及留一网络学习，变化是共享表示与适配边界，不是通用 Agent 协议。后期 TMLR 记录不充当初版。 |
| [LaGoNN v1](https://arxiv.org/html/2302.08957v1#S5) | New #173 / 01:53:56 | 候选：对近邻检索条件化小型分类器，四个训练标签先验下补足长尾评估；须计索引、额外编码/输入长度，限普通文本分类机制，不复用具体有害文本。 |
| [CreamFL v1](https://arxiv.org/html/2302.08888v1) | New #143 / 01:52:19 | 日期/版本保留：交换公共样本表示而非同形权重，是实质机制；[非作者恢复的 ICLR 参考正文](https://openreview.net/references/pdf?id=dIZ6LlUuis#page=1)确认机制相同。原论坛/API 验证屏与早期 CDX 空仍无公众可见时点，须可核公开日期的版本史/精确早稿或 v1 影响机制的差分，不能靠身份改归属。 |
| [Tensorized Optical Fusion v1](https://arxiv.org/html/2302.08744v1#S3) | Cross #230 / 01:48:51 | 分层排除：§2 沿用低秩多模态融合与张量化光学运算；§3 的情感模型模拟支持原型，但 Table 1 MZI 1540/1691、级数 20/16，不是同硬件约束的独立算子比较。未呈现本主线基础模型的成立边界，不能把整模型 MAC/J 或参数差归因到单一算子；不是仅因仿真排除。 |
| [FQ-ViT v4](https://arxiv.org/pdf/2111.13824v4) | Replace #279 | **重要纠错候选**。实比 v3/v4，§3.2 Eq. (10) 的 zero-point 分母从 (s) 改为共同粗尺度 (2^K s)；App. A.1 Eqs. (31)–(34) 用 `abs(A)` 定点并把 `sign(A)` 带回，显式覆盖负乘数。不是新的 PTQ 基准或证明作者运行用过错式。 `A=0` 不由修订的 log 公式自动闭合。仅保这两个可验证改点。 |

尾批范围、确版主张和分层排除已按[尾批独立回执](ADMISSION_TAIL_INDEPENDENT.md)复核。#344 只取 v1→v2，不采用 05 月 v3；#380 是更新 Fig. 3 的数据点和三次均值说明，没有新增方差量或显著性证明；上述两项和 #279 已进入日报。其他具名修订排除沿用上节的精确比较。

## 原始目录与已落实写入

- [Google Pubs 近邻原始 HTML](https://web.archive.org/web/20230222165349id_/https://research.google/pubs/)的 Angular 索引引用能恢复[真正目录 JSON](https://web.archive.org/web/20230222165357id_/https://research.google/static/data/publications-95dd7ba9d499c1ad903245d241eb1871a9ec30959f7755c46ea2866cf61c36b7.json)；解 gzip 后 15,053 项，2023 年 90 项。保留年、场刊、标题和链接字段，目录没有逐日发布字段；定点补查语言、训练/并行、生成和检索等标题。可确认 [2210.07313](https://arxiv.org/abs/2210.07313v1)、[2302.05578](https://arxiv.org/abs/2302.05578v1) 等并非本窗首次公开，不能由近邻目录替 Google Pubs 或 DeepMind 整体签零。DeepMind 当前 `?year=2023` 未取得可信同期按日索引；Anthropic 2023-05-27 Research 原页仅核可见时段；现行接口、Meta Blog 邻页和 Newsroom 各限其范围。
- [三章写前](BOOKS_PRE_INDEPENDENT.md)及[实际写后](BOOKS_POST_INDEPENDENT.md)均通过，写权已释放。整日结论单见[最终回执](FINAL_INDEPENDENT.md)。
