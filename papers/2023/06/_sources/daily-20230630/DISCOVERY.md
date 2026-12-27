# 2023-06-30 Daily：当窗发现与首批准入

报告时间窗是北京时间 2023-06-29，UTC [06-28 16:00, 06-29 16:00)。不使用 Catchup、提交时间或新版本日期代替。

## arXiv 发现

[实际 CDX 查询](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230628160000&to=20230630160000&fl=timestamp%2Coriginal%2Cdigest&filter=statuscode%3A200)含目标窗口与下一日用于夹界。比对 [00:24:04Z](https://web.archive.org/web/20230629002404id_/https://arxiv.org/list/cs/new)的 06-28 前一期与 [00:47:34Z](https://web.archive.org/web/20230629004734id_/https://arxiv.org/list/cs/new)的 06-29 当期，后者实际有 New 296、Cross 45、Replace 157；按 HTML 的榜项结束，不把所有论文送到逐项审阅。日期按当期公告，不补造实际公布秒值。

主题投影：在注册的语言/学习、并行计算、AI、视觉/机器人、编译与运行时、检索/多 Agent 类中查语言模型、训练数据、模型与系统效率、近似 Attention、GPU 集体通信、推理/生成/评价、扩散条件、检索和多模态。后批具名线索包括 #16 共享多模态 workspace、#40 LLM 数据标注、#69 扩散色偏、#74 episodic 检索计算、#87 MAE 对比蒸馏、#97 数据生成的人口、#110 dense phrase 置信度、#154 ASR 域适配、#155 相邻 token 合并、#171 VLM 粒度与正确性、#180 联邦场景的基础生成、#235 语言/行动下的目标推断、#239 CBBQ、#272 扩散 3D 条件、#288 GPU 直读、#294 LENS、#295 MultiZoo 以及确版入口 #356/#385/#413/#487/#495/#498。是否有贡献须读题摘或定点比版本；#495 不是按榜上再次出现就重收，核对前一日报的 v1、v2 差额及时间。

首批所见：New #44 / #56 / #289 与当日 Google MediaPipe。代表性排除为同窗 OpenAI 用户/政策回顾（无受限技术机制与实验）；按标题确定的医疗应用及专门攻防条目不做机制审阅。Google 另一个竞赛公告的评价设计需回到当时规则和对照先判准入，不按机构当作新方法。

### 后批准入交接

下列 New 均见 06-29 的同期主榜，题摘与原文定位已读；先交非作者核增量，本轮不把任何候选直接加入已完成清单：

| 榜位与确版 | 实际差额及后续证据 |
| --- | --- |
| #16 [Multimodal Global Workspace v1](https://arxiv.org/abs/2306.15711v1) | 独立冻住多路编码器，再用共享空间及 cycle consistency 对不配对数据提供监督；对比全配对和去 cycle 的消融有不同设计含义。原文的近似倍数只限两个受控数据集。 |
| #40 [LLM Annotators v1](https://arxiv.org/html/2306.15766v1#S3) | 已有任务模型相对于基座的预测差，而不按单模型不确定度，来选择买哪些外部标签；Table 2 直观例不是 AUC 人口，需分别核 §§3–5 的域外标签误差和预算。 |
| #74 [SpotEM v1](https://arxiv.org/html/2306.15850v1#S3) | 用便宜预览索引承接全局判断，只让昂贵检索模型消费一部分短片。Table 1／Fig.3 要分计算量、片段选择率与检索保持，不授权全路径时延。 |
| #87 [Hybrid Distillation v1](https://arxiv.org/abs/2306.15876v1) | 同一学生从自监督掩蔽教师学关系、从对比教师学输出特征，不把教师混成一个 logits 表，更不证明适配任意模型。待反证二者有共同 backbone 和评价口径。 |
| #97 [AttrPrompt v1](https://arxiv.org/html/2306.15895v1#S3) | 先按任务类别选允许的变异属性再产生数据，与只给类别词的合成形成受限对照。须绑定类别重叠、下游真实数据与样本/查询预算；只保善意数据集机制，不采用商品/社交评论的发布或冒充样例。 |
| #110 [Confidence-Calibrated DPR v1](https://arxiv.org/abs/2306.15917v1) | 多种切分尺度的分数不能裸加，需可比的校准及每域控制；搜索多索引有额外费用，与单尺度 retriever 训练不同。 |
| #154 [LLM for ASR domain adaptation v1](https://arxiv.org/abs/2306.16007v1) | 同一个领域提示可只在候选末端重排，或提前影响解码器实际搜索支持；后者才有可能找出原候选没有的词。核各自预算及实体/整体 WER。 |
| #155 [Adjacent Token Merging v1](https://arxiv.org/html/2306.16009v1#S2.SS2) | 只合并相邻语音特征，而不把远处相似声段合成同一时间位；逐层阈值同时改变编码和 joint 网络成本。Table 1 的 token 率、CPU/GPU 计时和 WER 拆开。 |
| #171 [Zero-Shot VLM Granularity and Correctness v1](https://arxiv.org/html/2306.16048v1) | 以受控词层级、错误邻句区分语义具体性与描述真假，而不是扩类别排行榜；分别查层级标签和具体性负对照。 |
| #180 [Federated Generative Learning v1](https://arxiv.org/abs/2306.16064v1) | 让客户端传条件向量、服务器用生成基础模型消费这些向量，不传每轮局部梯度；这是不同的系统成本分配，不由向量表示推证隐私，也不复现任何攻击。 |
| #235 [Inferring Communicating Agents' Goals v1](https://arxiv.org/abs/2306.16207v1) | 把语言作为可能的协作意图观测与动作证据一起更新，和仅从动作猜目的对照；只验共同规则的网格模拟及受限人评分。 |
| #239 [CBBQ v1](https://arxiv.org/abs/2306.16244v1) | 人工核过的中文语境把信息充分与歧义人口配对，检查决策中不当先验是否跨条件；模板数不等独立个体数，不能把非歧义性能看成无偏。 |
| #272 [DiffComplete v1](https://arxiv.org/html/2306.16329v1#S3) | 多个观察的条件融合按占据区域赋权；未知区域可由生成模型补出多个可能形状，不改观测真值。核数量、可见度和误差/多样性分项。 |
| #288 [GIDS v1](https://arxiv.org/html/2306.16384v1#S3) | 由 GPU 并发读取图特征、避免 CPU page fault 的路径有可复用价值，但 Fig.15 的 SSD→PCIe 瓶颈转移仍限单卡 GNN 操作，不能迁移任意训练或 Serving。 |
| #294 [LENS v1](https://arxiv.org/html/2306.16410v1#S3) | 模块先转成可读视觉语汇，再让不可改权重的语言模型消费；消融需分开对象/描述及数据集，显式语汇不会携带所有几何和因果信息。 |

代表性后批：#69 色偏分支按作者题摘是既有方案的量化，不先排除其比例边界，待检查是否只是已知现象；#295 MultiZoo 先核是原始首次还是已有 MultiBench 的二次包装；#495 PI 已见相邻日报 v1，必须只核待定 v2 新颖性。其他具名 Replace 留到实际两稿定点比较，不能把旧机制默认新增。个别数据/机制不适合采用时，停在可独立核验的否定理由，禁用无关复现细节。

### 后批具名复判

| 榜位 | 确版差额与处置 |
| --- | --- |
| #69 [色偏 v1](https://arxiv.org/html/2306.15832v1#S3.SS2) | 独核同意准入。输入空间均值与去均值残差分开建模，把分辨率引起的信号尺度差隔离到旁路；无 `1/N` 因子作者报告更差。Figs. 3–4 以 FashionMNIST 重采样、少量样本看均值/标准差，不等真实复杂颜色、生成质量或大模型通用分辨率律。 |
| #295 [MultiZoo / MultiBench](https://arxiv.org/html/2306.16413v1) | 作者 Abstract 注脚明确 2021 已发表 MultiBench，§3 也将原核心比较指向 2021。当前软件说明强调复用已有指标、覆盖和实现，不重新收旧基准性能，除非恢复本窗新增的具名版本和改变对照条件的原件。 |
| #356 [HighMMT v3](https://arxiv.org/pdf/2203.01311v3) / [v4](https://arxiv.org/pdf/2203.01311v4) | v4 的编排多处变化，但同一 [TMLR 05-31 公告](https://groups.google.com/g/tmlr-announce-daily/c/cI_cEcHd7vk)已列两类异质性、优先融合、10 模态/15 任务及相应迁移结论；[出版社正文](https://openreview.net/pdf?id=ttzypy3kT7#page=5)也已描述相同共享 Perceiver、成对融合和任务 head，v4 自标五月 TMLR 发表版本。当前出版社全文因验证页不可完整逐行比较，不主张逐字相同；未得 v4 新增的具名结论，本窗不采用旧机制或指标。若 v4 具体新表或 TMLR 同期原件可得，只核有差异的部分。 |
| #385 [Optimus v3](https://arxiv.org/pdf/2212.01055v3) / [v4](https://arxiv.org/pdf/2212.01055v4) | 更新仍为同一 learned BFGS 式参数更新；两 PDF 20 页，所核方法、实验表与对 Rosenbrock 计时的实现限制无增量，正文主要为文字/排版改动，不重收。 |
| #413 [IRGen v2](https://arxiv.org/html/2303.10126v2#S4) / [v3](https://arxiv.org/html/2303.10126v3#S4) | 独核同意是重要修订。In-Shop P@10 比最高基线的差从 22.9 改为 20.2 个百分点；v2→v3 的 Table 2 Cars196 R@8 从 93.3 变 93.7，但 CUB 三个同列未变；不是只改摘要。v3 仍有慢 autoregressive search 的成本条件，不能把修订差额当可归因的重训练结果。 |
| #487 [MindDial v1](https://arxiv.org/pdf/2306.15253v1) / [v2](https://arxiv.org/pdf/2306.15253v2) | 元数据顺序为 06-27 07:24:32Z 和 06-28 03:49:17Z。本窗 v2 对前两级 belief 支持公共 belief 的消融没有新增具判别的机制：表 3 的 belief dynamics 四行精确一致，表 4 只因移版搬到前页出现块状差分。旧结论不再计入首次公开。 |
| #495 [Position Interpolation v1](https://arxiv.org/pdf/2306.15595v1) / [v2](https://arxiv.org/pdf/2306.15595v2) | 18 页正文归一化差分只移除模板的错误 ICLR 2021 页眉及相关排版字样；匹配技术内容，不变更相邻日报的 v1 归属，不重新审原机制。 |
| #498 [PoseDiffusion v1](https://arxiv.org/pdf/2306.15667v1) / [v2](https://arxiv.org/pdf/2306.15667v2) | 两版均 11 页，加入 SparsePose 的 related-work 说明及参考文献编号迁移，不是当前默认 v4 的新增指标/附录。核对同样的约束扩散和当前实验表后，不另计修订；若发现图表更正或真实的同期新对照，仅重开受影响权威数据。 |

## 机构与精确身份

- [Anthropic 06-29 来源](https://www.anthropic.com/research/towards-measuring-the-representation-of-subjective-global-opinions-in-language-models)连同作者及同窗 [v1](https://arxiv.org/html/2306.16388v1)相合，两个入口只算一个论文家族。
- [Google 月目录](https://research.google/blog/2023/06/)能直接看到 [MediaPipe 条件插件](https://research.google/blog/on-device-diffusion-plugins-for-conditioned-text-to-image-generation/)和 [第一届 Machine Unlearning Challenge](https://research.google/blog/announcing-the-first-machine-unlearning-challenge/)；前者是端侧对照，非 06-15 那篇基础 GPU 优化的同一发布，亦不重新计 T2I-Adapter 的静态条件。后者实有冻结训练后的输入资产/retain/forget 数据，提交模型同时通过遗忘和效用评价，再以相对从头重训时间的硬阈值拒绝。准入依据为可复用的删除后资产检验口径，而不是首次有竞赛；原公告时只有 toy 起步材料，实质结论不延伸到后续获奖者、基础模型或隐私认证，待独立校准。
- [Meta 06-23 FAIR 档](https://web.archive.org/web/20230623035757id_/https://research.facebook.com/publications/)已展示 ConcurrentQA 题名且卡片 UTC 字段为 06-29 07:00；[2203.11027 v1](https://arxiv.org/abs/2203.11027v1)前一年已有作者正文和同一任务/数据设定，[作者 04-18 博客](https://hazyresearch.stanford.edu/blog/2023-04-18-personalization)已讲多隐私范围与多分布。实际 [TACL 正文](https://aclanthology.org/2023.tacl-1.51/)页脚注明 08 月发表，[出版登记](https://api.crossref.org/works/10.1162/tacl_a_00580) `published-online` 2023-08-07，证据不支持把条目首发、期刊发表或 SPIRAL 对照新记到 06-29。同期 Newsroom 日期 API 只有一项，原新闻与 [22 张卡发布](https://ai.meta.com/blog/how-ai-powers-experiences-facebook-instagram-system-cards/) 同事件；[推荐技术摘要](https://ai.meta.com/blog/ai-unconnected-content-recommendations-facebook-instagram/)明确提到成熟召回/排序栈和若干未展开的异步更新等，未披露可复查条件或新通用设计，不以运营或既有技术名称作为候选。
- [OpenAI 新闻 RSS](https://openai.com/news/rss.xml)解析 `pubDate`，UTC 前邻 06-28 07:00Z 为伦敦办公室，本窗 06-29 07:00Z 为用户/政策交流报道（无模型机制和对照）。旧独立 Research 日档尚缺，不把 RSS 检查写成全 research 档覆盖。
- [Seed 英语论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)实际请求 `x-tt-locale: US`，11 个条目、末页 `has_more=false`，北京日期夹界为 ID 15 06-13 和 ID 29 08-28；[同期回填 Blog API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2023&count=20&page_token=0&order_desc=true)同样条件为 0、末页。不用现代回填目录证明历史完整。
- [ChatGLM 作者时间线](https://university.chatglm.cn/blog)给 06-25 ChatGLM2 家族，[百度公司披露](https://ir.baidu.com/static-files/57040d53-594b-43af-b885-8362db120c05#page=6)明确五月启动 ERNIE 3.5；两者只是版次边界，不自动排除这一天可能有续发。表外 InternLM 第三方 06-29 索引提示由[作者 06-07 公告](https://www.shlab.org.cn/news/5443407)与[07-06 公开升级](https://www.shlab.org.cn/news/5443430)区分；未恢复同窗可证的中间技术/权重发布，不移动主版本日期。
- 机构 CDX 目标窗参数为 `from=20230628160000&to=20230629155959&fl=timestamp,original,digest&filter=statuscode:200&collapse=digest`。空响应不计无命中；完成实际备选检查前，保留未完成状态。

## 独立入口补查的实际停止点

- [DataCite 注册方原始查询](https://api.datacite.org/dois?client-id=arxiv.content&page%5Bsize%5D=1000&page%5Bnumber%5D=1&query=registered%3A%5B2023-06-28T16%3A00%3A00.000Z%20TO%202023-06-29T15%3A59%3A59.999Z%5D)响应 `total=742,totalPages=1,page=1`，实际 742 个实体。按注册 Subjects 的 CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 取并集 249 个 ID，对照当窗归档 498 个事件槽，249 个全相交。这只证相应登记条件下没有新 ID 需追加，不证明所有公告或 Replace 都被登记/精读。
- [Anthropic Alignment 旧索引](https://alignment.anthropic.com/)实读列在 2023 年七月的两项均为 07-18；[公司研究稿](https://www.anthropic.com/research/towards-measuring-the-representation-of-subjective-global-opinions-in-language-models)的同窗项仍与论文去重，[Claude 2](https://www.anthropic.com/news/claude-2)为 07-11。Alignment 不是同期全部部门的 Research 目录。
- [Google Research 六月第二页](https://research.google/blog/2023/06/?page=2)实际末端 06-07、06-06、06-02、06-01，不隐藏月末条目；现行 [DeepMind Publications](https://deepmind.google/research/publications/)及具名日期搜索未提供当时全量书目，无同期可枚举技术目录而不签 0 命中。
- [Qwen 作者家族时间表](https://qwenlm.github.io/zh/blog/qwen/)列 Qwen-7B 08-03，不能据此否定四月已有产品家族；[DeepSeek-LLM 作者仓](https://github.com/deepseek-ai/DeepSeek-LLM)明确 11-29 版，均非本窗。现行 [Kimi Blog](https://platform.kimi.com/blog)可获取，但没有本窗同期索引；现行入口与初期公司里程碑不互替。
- [ChatGLM2-6B 主线记录](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-06-28&until=2023-06-30)页面数据回显参数，五条且无下一页，仅一条 `deeaa6c7` 的 commit 字段在 06-29 北京时。其[原 diff](https://github.com/zai-org/ChatGLM2-6B/commit/deeaa6c7bdd506abc6296e167ce37dc4e9985113.patch)只变更中英文 README 的社区链接，未更改模型或接口；commit 时间不当发布秒。[ERNIE develop](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-06-28&until=2023-06-30)过滤回显同区间、空 commitGroups 且无后续页；只限该分支，不替旧技术博客。
- [MiniMax 目前的技术入口](https://www.minimax.io/blog)200，[公司发行披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=271)只将 Talkie App 定到 2023 年 6 月、Web 到 12 月，不构成 06-29 研究/制品新增。只在取得具日期和机制正文的当时官方稿时重开。

## 声学、校准与版本纠错的定点补检

同一北京时间自然日，以综合榜外的声音模型、判别式重排、跨模型路由、分层指标及同 ID 改版为主题，不将医学、语音攻击或一般统计扩成审阅队列。[eess 当窗晚榜](https://web.archive.org/web/20230629145627id_/https://arxiv.org/list/eess/new)在 44 个 CDX digest 切片的晚端实取，29 New、37 Cross、28 Replace，正文 SHA-256 `e711931f9680dfd082fa9122303c266d1100155c087dc9f7a93e8c26eb5c9853`；[stat 晚榜](https://web.archive.org/web/20230629154559id_/https://arxiv.org/list/stat/new)是 47 个 digest 切片的晚端，33/21/32，SHA-256 `282c9b8be3c14578d71a19eed4d228bb1cfeb07258eb45868febae97791e48d6`。两页均到最后组最后一项。eess Cross 组内 #17（全页 #46）是已入的 CS #154；Voicebox 在 eess New #3/CS Cross #301，Meta [06-16 原文](https://ai.meta.com/blog/voicebox-generative-ai-model-speech/)已经发核心与论文，现榜不重收。ASR 以外的题名明确范围项（如医疗剂量扩散或通用光学相位恢复）停止在题名；有风险的声学攻击项只依据题名排除，不读取技术内容。

- eess New #9 [RescoreBERT scaling v1](https://arxiv.org/pdf/2306.15815v1#page=3) 未出现在 CS 榜，属于实际新增题摘范围。§§2–3 复用固定第一遍候选，对预训练初始化和随机初始化的判别重排器分别做尺寸/数据缩放，采用的转移等效数据是由曲线反推；§3.4 明列极端数据量不适用。当作 ASR 的有限例，不重收 RescoreBERT 自身。
- eess New #10 [置信度路由 v1](https://arxiv.org/html/2306.15824v1#S3.SS5) 与 CS Cross #312 同 ID。需要跑各模型才能选择，§3.3 的短音频反侧和 §3.5 中间层需额外训练的机制一起支持评估路由而不承诺生产时延。
- eess Cross 组内 #37／CS New #293 [ASR cascaded encoder v1](https://arxiv.org/html/2306.16398v1#S5)：不同掩码任务与基础声学表示分离；§5 Tables 1–2 的同管线初始化对照，把对应训练预算与重叠/单人 WER 分开比较。
- eess Replace #16／CS #416 [Auto-AVSR v2](https://arxiv.org/pdf/2303.14307v2#page=4)→[v3](https://arxiv.org/pdf/2303.14307v3#page=4)有实际表格纠错，非重复发表：Table 4 里 LRS3、1759h 的 AV-HuBERT 比较行 A／A+V 数字方向不同，作者自家数值不变。eess Replace #26／CS #488 [3D-Speaker v1](https://arxiv.org/pdf/2306.15354v1)→[v2](https://arxiv.org/pdf/2306.15354v2)修 Table 6 的 ECAPA-TDNN 跨距离/方言两格及 Table 8 minDCF 参数说明，不重收数据集。stat Replace #27／CS #444 [Human-Aligned Calibration](https://arxiv.org/pdf/2306.00074v2)对 [v1](https://arxiv.org/pdf/2306.00074v1)的定点差别是 Fig. 1 图形排列与措辞、脚注分页；定义、原实验条件及 EAE/MAE 公式内容未见增量，不当新机制；不从整页排版差异推实验变化。
- eess Cross #27／CS New #186 [UnitSpeech](https://arxiv.org/abs/2306.16083v1)不供 Books 或本报告技术采用。研究中心是个体语音复刻，当前不取实现、样本或操作。日期链已定点核过：[当窗项目回放](https://web.archive.org/web/20230629005011id_/https://unitspeech.github.io/)与 arXiv 同日可证；[作者历史](https://api.github.com/repos/gmltmd789/UnitSpeech/commits?per_page=100)早期 commit 时间本身不证明公开；不把发布日期推至更早，也不在其他日重复发现。
- 机构终止补记：OpenAI 独立旧 Research 和 FAIR 旧 Publications 精确窗的 200 CDX 均为空；并有上列 RSS/旧回放、原件及次发布去重，不把空查询当覆盖。其余受阻渠道只在获得 §2 列的原始材料时定点重开。
