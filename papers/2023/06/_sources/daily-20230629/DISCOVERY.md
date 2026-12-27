# 2023-06-29 Daily：发现与首批准入交接

作者 Kuhn；本文件不是独立签收。来源窗为北京时间 2023-06-28，UTC `[2023-06-27T16:00:00Z, 2023-06-28T16:00:00Z)`。只用当窗和相邻边界的原榜，不用 Catchup，不恢复暂停源。

## arXiv 原榜

[CDX 原查询](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230627150000&to=20230628170000&fl=timestamp%2Coriginal%2Cdigest&filter=statuscode%3A200&output=json)含窗前后邻界，共 132 条捕获、9 个 digest，不是论文数。重新获取以下原始正文（均 HTTP 200），按每个 `dt` 的主 Abstract 锚计数，三个段都读到末锚，不数正文中的引文链接。指纹按全页一基榜位、Tab、ID、LF 计算。

| UTC 捕获 | 榜日与 New/Cross/Replace | 顺序指纹 |
| --- | --- | --- |
| [06-27 15:03:34](https://web.archive.org/web/20230627150334id_/https://arxiv.org/list/cs/new)、[06-28 00:26:54](https://web.archive.org/web/20230628002654id_/https://arxiv.org/list/cs/new)、[00:34:45](https://web.archive.org/web/20230628003445id_/https://arxiv.org/list/cs/new) | 06-27 旧榜，545/75/338 | `1d75d471312e5cc1ecdb6a5b7aefcbc28a55258703c45566e5ae60f6c6464b45` |
| [06-28 00:48:03](https://web.archive.org/web/20230628004803id_/https://arxiv.org/list/cs/new)、[15:47:53](https://web.archive.org/web/20230628154753id_/https://arxiv.org/list/cs/new) | 06-28 新榜，261/51/193 | `b5faca2111fef2cc68da62525921c510c441a8592edf0601d86efc43d5994cbb` |

两期变化夹在 00:34:45Z 与 00:48:03Z，不把回放当逐项发布时间。另核六个候选的精确版本栏；New 所证是该版次论文公开，保护作者发帖、代码或模型权重的独立事件，不用提交时刻移原论文归属。原回放临时路径为 `/tmp/asd-0629-<捕获号>.html`。

首批从新榜在十二个注册类的主/交叉身份做题名投影：language model/Transformer/ICL/instruction、视觉-语言/多模态/生成/world model、GPU/并行/量化/蒸馏/attention、agent/推理/提示。算术长度、指代坐标、稀疏执行等按具体问题补查，不以正则决定入选。三段停止位 261/312/505；只浏览有主题关系的标题并对下列项读完整题摘。未完成其他相关 New/Cross/Replace 或分类补集；505 不是逐篇必审清单。安全范围排除停在题名，不查正文。

## 首批独立校准请求

六个拟入选均在 New；审阅深度、Books 及全日尚未签收。请核归属及下列贡献是否超过主题关联，并抽检两种排除理由。

| 位置与精确版 | 拟入选理由与首个验证点 |
| --- | --- |
| #39 [2306.15063v1](https://arxiv.org/abs/2306.15063v1) | 从「更多任务」改为固定的合成线性回归族内比较不同训练任务多样性，检验何时拟合离散训练先验、何时更接近连续 ridge 估计。先问有限任务数、优化步骤与模型规模是否混杂；实验界不是通用 ICL 相变。候选 owner Ch8。 |
| #46 [2306.15091v1](https://arxiv.org/abs/2306.15091v1) | 依据目标 ICL 的梯度信号反选一小撮预训练数据，改变数据选择目标而不仅按领域相似度；后续对比随机子集、目标任务及预算，分开经验选择收益与低频 token/长上下文属性的相关性。[ACL 条目](https://aclanthology.org/2023.acl-long.708/)只用于同一材料身份与正式发表，不替换原榜。候选 owner Ch27。 |
| #88 [2306.15195v1](https://arxiv.org/abs/2306.15195v1) | 令同一多模态 decoder 以文本坐标同时读和写指代，不把定位都委托独立检测头；先核坐标表示、数据/任务混合和位置/文本分别验收，不由少模块推更稳或无成本。作者代码/权重只作独立可选核验。候选 owner Ch23。 |
| #161 [2306.15400v1](https://arxiv.org/abs/2306.15400v1) | 受控算术中相对位置支持加法长度泛化却未给乘法同样结果，再以少量长样本改变训练支持。应分开表示机制的外推与训练中已暴露的长样本，不从合成任务推出通用长上下文能力。候选 owner Ch13。 |
| #229 [2306.15595v1](https://arxiv.org/abs/2306.15595v1) | 长输入进入原 RoPE 模型时以线性缩放让位置落回已训练区间，再适配模型；应比较外推失配、插值后的近邻区分和微调费用。长程检索、困惑度、原窗质量及部署成本不能互代。v2 的提交记录在本窗，不自动当公开修订或并入 v1；确版差额留后核。候选 owner Ch13。 |
| #251 [2306.15656v1](https://arxiv.org/abs/2306.15656v1) | 精确 v1 HTML 已实取，标题与原榜一致。训练时内嵌稀疏化算子，再由编译路径消费该稀疏，值得检查「参数为零」何时真能减少执行。限定原 BERT/ALBERT 对照，实际稀疏布局、质量、硬件和 generic compile 基线需后核；不采倍数、通用性能或已开源声明。候选 owner Ch28 的训练目标，执行端仅作成立条件。 |

代表性排除：#208 [FM × FL v1](https://arxiv.org/abs/2306.15546v1)完整题摘是双向动机/挑战/未来工作，不见新机制、实证反例或比较条件；不以联邦和基础模型重合入选。#22 [LM4HPC v1](https://arxiv.org/abs/2306.14979v1)完整题摘的系统是把模型用于 HPC 软件分析的兼容 API 与评测原型，不是加速模型自身训练/推理，亦未给可改变模型服务设计的受控证据；不因 HPC/分布式分类收录。#44/#241 和 Replace #502 等实际主题命中留后查，不算排除或完成。

## 已启动的机构切片

- [OpenAI RSS](https://openai.com/news/rss.xml)实取 1,487 条日期并转北京时区，本窗唯一是 [Introducing OpenAI London](https://openai.com/index/introducing-openai-london/)，原页为机构扩张而非机制发布；两侧在 06-13 和 06-29。RSS 不代同期 Research 目录。
- [Google Research June Blog](https://research.google/blog/2023/06/)抓取到 12 个日期项，首末为 06-29 和 06-09；日期标签在 06-27 与 06-29 之间无 06-28。相邻日签只作定位，必要时核公告时区，不当出版/首发时间。DeepMind 与 Research Publications 单独待查。
- [Meta Newsroom 日期查询](https://about.fb.com/wp-json/wp/v2/posts?after=2023-06-27T16:00:00&before=2023-06-28T15:59:59&per_page=100&_fields=link,date_gmt,title)返回 1 条，[Cannes](https://about.fb.com/news/2023/06/three-insights-from-cannes/)原页不是模型或系统机制。FAIR 原入口未查完；Meta 作者论文已由 arXiv 归并，不把它重复计作另一个候选。

## 当窗机构回放与分类补集

- [Wayback CDX](https://web.archive.org/cdx/search/cdx)按精确入口逐个查询 `from=20230627160000&to=20230628155959`、200、按 digest 折叠。以下入口为空：`openai.com/research`、`www.anthropic.com/research`、`research.google/pubs`、FAIR 旧/新两域 Publications、`qwenlm.github.io`、`www.deepseek.com`、`platform.kimi.com/blog`、`www.zhipuai.cn/zh/research`、`seed.bytedance.com/en/public_papers`、`ernie.baidu.com/blog/zh`、`www.minimax.io/blog`。Seed 第一次超时，复取成功为空；空索引不作历史零发布或不适用。仍可查具名发布、旧地址或官方可分页/有日期目录；暂停源未查。
- DeepMind 旧入口命中并实取 [06-28 06:30:15Z](https://web.archive.org/web/20230628063015id_/https://www.deepmind.com/research/publications)。gzip 解开后原 HTML 有 25 个静态 publication 卡，`fs-cmsfilter-field="date"` 日期最晚 05-29、最早 01-25；只支持该首屏，不证明实际当日没有技术发布。Google 六月 Blog 仍按可见日签处理，不能代其 Publications。
- [DataCite 单页原查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-06-27T16%3A00%3A00.000Z+TO+2023-06-28T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=1)共 773 个登记 DOI，`totalPages=1`。从 `subjectScheme=arXiv` 的末尾括号码准确取 12 个注册分类，229 个 ID，228 同主榜；唯一榜外 `2306.14969`（quant-ph/cs.LG，登记 01:15:52Z）题名限量子 Boltzmann 模型样本复杂度，不进本项目基础模型/系统主题，只作题名范围排除。登记时刻不当公告，数据只用于本窗首发补索引，不覆盖 Replace 或登记延迟。

## 机构入口定点续查

- GitHub REST commits 返回 403，切换到公开网页 `/commits/main/?since=2023-06-27T16%3A00%3A00Z&until=2023-06-28T15%3A59%3A59Z`，从 `payload.commitsRefRoute.commitGroups` 取记录，再按 `committedDate` 过滤北京时间 06-28。对 QwenLM/Qwen、deepseek-ai/DeepSeek-Coder、MoonshotAI/moonshotai.github.io、zai-org/ChatGLM-6B、PaddlePaddle/ERNIE、MiniMax-AI/MiniMax-01 得到空组；只否定所查分支片，不证明网站或机构无发布。
- [ChatGLM2-6B 同查询](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-06-27T16%3A00%3A00Z&until=2023-06-28T15%3A59%3A59Z)网页日期带进数项窗外记录，转 UTC 后只留四条：`6fa53c645` 与其 [merge 53f010681](https://github.com/zai-org/ChatGLM2-6B/commit/53f010681717fc70144fbd15e973ef60bc863227.diff) 是示例 API 的跨域中间件；`d45d3dce6` 与其 [merge ba6019029](https://github.com/zai-org/ChatGLM2-6B/commit/ba60190296e3451c0e7e6a0f26c60a8ba7720dfe.diff) 是 FAQ 措辞。实际 diff 未见 API 请求/响应语义、模型、量化、调度或训练变更。不把合并与子提交重复计数、提交日当首次公开或 demo 配置当生产安全保证；仍缺同期 Research 正文。
- 当下 Seed [2023 论文目录原请求](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=10&order_desc=true)以 `x-tt-locale: US` / `Accept-Language: en-US` 返回 10 条、`next_page_token=10`；第 2 页返回 1 条、`total=11/has_more=false`。原 `ArticleMeta.PublishDate` 转北京时间，无 06-28，邻近 06-13（ID 15）和 08-28（ID 29）。这是现存论文目录，不能代英语 Blog 或同期覆盖。[小米发行人原件](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)将 MiMo 初代公开推理模型记为 2025 年 4 月；只对 MiMo 系列判本窗不适用。

## 机构具名原件与停点

- Anthropic 实读 [旧 News](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news) 两张卡和结构化 `publishedOn`：06-13 与 06-29 均为 00:00 PDT，即当天 15:00 北京时间；[06-29 原件](https://www.anthropic.com/research/towards-measuring-the-representation-of-subjective-global-opinions-in-language-models)不移入本窗。[旧 Research 06-18 回放](https://web.archive.org/web/20230618082011id_/https://www.anthropic.com/research)实际首条 05-24，不能覆盖本窗研究目录；待同期分页或具体作者材料。
- Google 两侧具名原件：[06-27 Prefix Conditioning](https://research.google/blog/unifying-image-caption-and-image-classification-datasets-with-prefix-conditioning/)指向 [2206.01125](https://arxiv.org/abs/2206.01125)，不是本窗首稿；[MediaPipe diffusion plugins](https://research.google/blog/on-device-diffusion-plugins-for-conditioned-text-to-image-generation/)原页标 06-29，未见绝对发布时间，不能当 06-28 BJT 首公开。仅限 Blog 卡与 DeepMind 的 25 个静态卡；补同期 Publications 或带时区作者原件才打开对应缺口。
- Meta [本窗 API](https://about.fb.com/wp-json/wp/v2/posts?after=2023-06-27T16:00:00&before=2023-06-28T15:59:59&per_page=100&_fields=link,date_gmt,title)的 Cannes 是 06-28 09:26:17Z、非技术正文；易混的 [Feed 设计公开页 exact slug API](https://about.fb.com/wp-json/wp/v2/posts?slug=how-ai-ranks-content-on-facebook-and-instagram&_fields=link,date_gmt)为 06-29 10:00:20Z，越过当窗上界。FAIR 窗内精确地址无捕获；[旧 06-23 前档](https://web.archive.org/web/20230623035757id_/https://research.facebook.com/publications/)的检索论文卡字段为 06-29 07:00Z，该页不能作体系当日切片。PI 用本窗 arXiv 版，不能拿作者单位、另一个技术 blog 或旧目录变相重收；缺可分页同期目录或新的具名作者原件。
- 百度 [英语技术公告原件的 06-27 12:59:51Z 回放](https://web.archive.org/web/20230627125951id_/http://research.baidu.com/Blog/index-view?id=185)已取到技术正文，明示页面 06-27，且正文说明 3.5 支撑的 ERNIE Bot v2.1.0 于 06-21 发布。前者在本日报 UTC 下界前约 3 小时，后者更早；不是本窗新模型或技术发布。直链目前为维护页，媒体 06-28 报道不能改原件日期。只在有 06-28 独立技术原件时重开。
- MiniMax [发行人原件 PDF 第 212 页](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100026_c.pdf#page=212)区分 2023 年 5 月文本模型 abab5.5 与 6 月 Talkie 平台；后者只精确到月份，不见技术对照。本窗精确博客索引空与 MiniMax-01 分支停点见上。需同期作者技术原件，不能从月级时间或其它仓的空响应确定当日发生或不存在。
- Seed 英语 Blog 改用 `article_type=2`。同一 US/en-US 请求头下，[2023 英语 Blog 年筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2023&page_token=0&count=20&order_desc=true) HTTP 200、`BaseResp.StatusCode=0`、`total=0/has_more=false`、下一页为空。为核接口口径，[不带年度过滤的对照](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&page_token=0&count=5&order_desc=true)实际返回 5 个博客项、`total=60/has_more=true`；不使用对照里的窗外条目。对[英语 Research 地址](https://seed.bytedance.com/en/research)和精确 Blog 年筛地址查本窗 CDX 皆空。旧 `article_type=0` 结果撤出判断；现在只证明此现行年筛空，未恢复 06-28 同期具日原件或可切分目录，不宣称网站无发布或其它日报通过。

## 作者后批证据与确版停点

- [首批 6 项证据及 Books 判断](../../29/README.md#4-证据与知识整合)已写入报告，独立首批准入见 [FIRST_BATCH_INDEPENDENT](FIRST_BATCH_INDEPENDENT.md)。其中 PI [v1](https://arxiv.org/pdf/2306.15595v1) 与 [v2](https://arxiv.org/pdf/2306.15595v2) 的可提取正文页差只见旧 ICLR 页眉移除，无采纳的修订差额；保本窗 New v1，不以 v2 提交时刻记一次公开。
- #44 [WinoQueer v1](https://arxiv.org/pdf/2306.15087v1) 和 #241 [LeanDojo v1](https://arxiv.org/pdf/2306.15626v1)是后批作者提案，实际证据见[报告 §4](../../29/README.md#4-证据与知识整合)；未独立签收。安全范围排除仍只读标题。
- Replace #502 [Kosmos-2 v1](https://arxiv.org/pdf/2306.14824v1) 到 [v2](https://arxiv.org/pdf/2306.14824v2)：两份 20 页 PDF 逐页查文字，显著差是致谢与参考文献补 WHOOPS 来源（含 Fig.1 示例），不变更 §2–5 grounding/token 设计、训练人口或实验表。无独立贡献，不移动早稿。
- Replace #495 [DragDiffusion v1](https://arxiv.org/pdf/2306.14435v1) 到 [v2](https://arxiv.org/pdf/2306.14435v2)：两份 7 页 PDF 的 motion supervision、point tracking、LoRA 与项目结果未见实质变更；v2 Fig.1 增[项目展示页](https://yujun-shi.github.io/projects/dragdiffusion.html)，精确 CDX 本窗为 `[]`，作者[仓库发布记录](https://github.com/Yujun-Shi/DragDiffusion)将最早所列 demo 代码版放在 07-08。发布表不证明此前没有任何项目页，但 v2 的链接不是实现发布证据；如取得能定位本窗并有单独可用内容的作者原件才重开制品判断，不重算论文机制。
- New #97/#113/#178 的确版、边界及 Books 判断已写 [§4](../../29/README.md#4-证据与知识整合)，均待独立准入。#178 额外取 [精确摘要 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Fabs%2F2306.15448&from=20230621164215&to=20230628155959&output=json&filter=statuscode%3A200)、首个 [00:49:20Z 正文回放](https://web.archive.org/web/20230628004920id_/https://arxiv.org/abs/2306.15448)和 `arxiv.content` DOI 01:27:58Z 的 v1 findable 登记。当前作者主页的 06-21 日期标签与提交日相同，无当日公开原件支持；原作者仓所查默认分支在窗前无组。采用 New #178 的 06-28 公告，不把过去提交、回放时刻或空分支当首公开秒值。
- Replace #355 SSD-LM v2 与 #392 SpikeGPT v4 的较早版本分别是 [SSD-LM v1](https://arxiv.org/pdf/2210.17432v1) 和 [SpikeGPT v3](https://arxiv.org/pdf/2302.13939v3)。只收 [§4](../../29/README.md#4-证据与知识整合)所列新版增加的可用对照，不重收词表 simplex 或事件架构。#360 [BLOOM v3](https://arxiv.org/pdf/2211.05100v3)→[v4](https://arxiv.org/pdf/2211.05100v4) 两版 73 页，核 §4.9.2/Table 12/Fig.12，文本变化为符号修整、脚注及分页，原有 probing 设计、各语言分数和规模反侧不变，不进候选。#463 [TEMPREASON v1](https://arxiv.org/pdf/2306.08952v1)→[v2](https://arxiv.org/pdf/2306.08952v2) 只改附录 Table 11：TempQuestions 来源标为 Freebase 而非 Wikipedia，TempQuestions/CronQuestions 的 L3 标记改为有；保留该对比表纠错，不以其证明主数据方案、闭卷/开卷对照或训练有改变。本报告未依赖原有独家 L3 对比，不重收。
- #486 [Attention v1](https://arxiv.org/pdf/2306.13596v1)→[v2](https://arxiv.org/pdf/2306.13596v2)：已对照主文 Theorems 1–7 及影响局部收敛的 Lemma 3 附近。局部锥域、学习率适用条件与极限方向在采用命题上未见变更，附录补出无驻点/局部相关说明和交叉引用；不是本窗新增 token selection 结果，也未重新验证全部证明。#482 [DiversiGATE v1](https://arxiv.org/pdf/2306.13230v1)→[v2](https://arxiv.org/pdf/2306.13230v2) 正文核心 Fig.2/Tables 1–2 对照不变，54.8%→61.8% 两版已有，差别主要是排版与参考文献，不重收。
- #445 LoReTTa 的 [v2](https://arxiv.org/abs/2305.14243v2)是作者撤回占位并写明将修订，不存在可下载正文。以最后可读 [v1](https://arxiv.org/pdf/2305.14243v1) 对恢复版 [v3](https://arxiv.org/pdf/2305.14243v3)：只在安全范围比较通用三模态机制和合成多模态对照；相关主文 pp.1–7 的提取文本去归档标记一致，新增附录未见改变该采用命题的证据，不重收、不推断撤回原因，也不读取或采用超范围的实验内容。
- 已落盘待独立准入的另三项：[§4](../../29/README.md#4-证据与知识整合) New #115 IDOL、#258 PoseDiffusion，Replace #423 RO-ViT v2（仅新增 LAION-2B 与汇总/罕见类的分裂复核）。截至本停点，共 16 家族具有作者证据/Books 处置；独立首批准入仍仅六项。
- 对标题投影再做主题抽检：#69 [SENSEi v1](https://arxiv.org/abs/2306.15155v1) 和 #346 [MGG](https://arxiv.org/abs/2209.06800) 的动作分别依赖 GNN 稀疏邻接矩阵的特定代数组合及全图 GNN 内核流水，题摘未把条件接到基础模型的通信、调度或编译路径。#72 [YouTube-ASL v1](https://arxiv.org/abs/2306.15162v1) 是手语视频翻译语料与 How2Sign 基线，未发现改变基础模型图文对齐或训练机制的对照。#349 [CADet](https://arxiv.org/abs/2210.01742) 只作范围核查：受测分布为通用图像分类，不当本项目模型评价差额、未查攻击细节。#454 [LLMZip](https://arxiv.org/abs/2306.04050) 的目标是用固定 LLaMA 文本预测器估英语熵与压缩文件，不是参数/KV、内存流量或生成服务的压缩；不迁基准。#503 [老年辅助机器人 workshop](https://arxiv.org/abs/2306.14830) 题摘是拟开展的语言调节与交流工作，未给可使用的模型控制、动作接口或评价对照。上述范围关闭不替代重要修订正例的确版检查。
- 最后一组确版：#20 [数据尺度律 v1](https://arxiv.org/abs/2306.14975v1)题摘的结论是样本特征协方差的谱和生成数据相关性，没有基础模型的规模、训练寿命或优化对照，不入。#450 [Pragmatic Speaker v2](https://arxiv.org/pdf/2305.17760v2)→[v3](https://arxiv.org/pdf/2305.17760v3) 双版 9 页，模型、实验与 RLHF 讨论未见采用命题的变化；新增参考文献和定性措辞，不重收。#361 [v1](https://arxiv.org/pdf/2211.07591v1)→[v2](https://arxiv.org/pdf/2211.07591v2)新增 Tables 5–6/Figs.13–14 的窗口/说话人标记联合消融和下一话语排序反侧；[§4](../../29/README.md#4-证据与知识整合)只收该差额，留主协调独立复核。
- 作者停止点：按 New、Cross、Replace 的 261/312/505 末锚读回注册 12 类的主题投影，覆盖基础模型训练、语言/多模态表示、检索与评价、GPU/稀疏等受约定主线；标题线索经具体机制、已公开版本、原件和范围判断，不能据关键词命中或论文总数冒充覆盖。17 个唯一家族的采用命题、原件与 Books 处置在报告，前 16 个见 [中段独立回执](MIDDLE_INDEPENDENT.md)，#44 已按 p.8/Fig.1 修正。最终来源边界、#361 与日报 §6 待主协调独立读回，不是外部阻塞。安全排除停在题名，未用 Catchup 或访问暂停源。
