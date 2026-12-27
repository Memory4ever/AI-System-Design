# 2023-03-03 Daily：来源恢复与首批准入

北京来源窗：2023-03-02（UTC 2023-03-01 16:00:00 至 2023-03-02 16:00:00，右端不含）。作者只负责 03-03～03-12；本文件不是独立回执。

## 实际公告与补助入口

- [全 CS 窗内 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230301160000&to=20230302155959&output=json&filter=statuscode:200&fl=timestamp,length,original&limit=50) 返回空数组；UTC 03-01 00:00 至 03-04 00:00 去状态约束和放宽为 `/list/cs/new*` 仍空。[同月最近命中回放](https://web.archive.org/web/20230305162918id_/https://arxiv.org/list/cs/new) 的实际头为 `announced Fri, 3 Mar 23`、1–598，排除作为本窗依据，不拿抓取日期充公告。
- [cs.AI 分类 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs.AI%2Fnew&from=20230301000000&to=20230304000000&output=json&fl=timestamp,statuscode,original&filter=statuscode:200&limit=10) 命中 [20230302233348 原公告回放](https://web.archive.org/web/20230302233348id_/https://arxiv.org/list/cs.AI/new)，实际头 `announced Thu, 2 Mar 23`；一页 1–94，New #1–5、Cross #6–46、Replacements #47–94。原件在 `/tmp/asd-20230303-csAI.html`（gzip 正文）；站外可回查同一回放链接。扩展 UTC 窗内同形请求 cs.CL/LG/DC/CV/RO/AR/PL/OS/PF/IR/MA 为空数组。只称实际取得的 cs.AI 榜；先读相关题摘，只定点查可能影响主张的替换，不逐条闭宽表。
- [DataCite](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-03-01T16%3A00%3A00Z+TO+2023-03-02T15%3A59%3A59Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1) 用 `client.id:arxiv.content AND registered:[2023-03-01T16:00:00Z TO 2023-03-02T15:59:59Z]` 取 300/300/151 条，三页共 751 个不同 DOI。原件 `/tmp/asd-20230303-dc{1,2,3}.json`；12 个研究分类合计 220 个带标签线索，仅按主题取样，不是 220 个有效命中，不用它覆盖 Replacements/Cross-lists。使用 language model、prompt、decoding、training、retrieval、vision-language、embedding、diffusion、transformer、GPU、quantization、kernel/compilation、parallel/runtime、planning、world model、reinforcement 等及同义词，再读完整题摘和 cs.AI 有界标题补检。
- 组合定日：具名条目的 [2023 同期公告日程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51) 在该周无延期。下表各 DOI 的唯一 v1 提交（与 arXiv 版史一致）在纽约周二 14:00 之后、周三 14:00 之前；最早名义公告 03-02 01:00Z（北京时间 09:00）。用[官方发号规则](https://info.arxiv.org/help/availability.html)和[登记字段定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)：逐个 exact DOI 均为 `arxiv.content` / `findable`，原 `registered` 如下，提供晚界。整个区间同为北京时间 03-02；只限定 arXiv 公告，不是全球首发或精确公开时刻。每篇原 JSON 可按 `https://api.datacite.org/dois/10.48550/arxiv.<id>` 复查，临时文件同 ID 后五位。
- [OpenAI 社区官方公告原始 JSON](https://community.openai.com/t/80485.json) 的主题创建时间为 `2023-03-01T18:18:08.427Z`、首帖时间 `18:18:08.496Z`，均属北京 03-02；首帖是独立可定日的上线公告。它链接[原发布正文的迁移页](https://openai.com/index/introducing-chatgpt-and-whisper-apis/)，后者的 2024-04-24 更新（及当前 RSS 同日期）不是初始事件时间。明确限于 2023 当时可核对的发布变化。

## 首批拟入选及独立准入

以下为发现层已读精确 v1 完整题摘（OpenAI 读发布核心说明）留存；[11 项独立准入](ADMISSION_COORDINATOR.md)与[正式作者证据](../../03/README.md#4-证据与知识整合)现均已落。表内时间为 DataCite 的 `registered`（UTC 03-02），不是公开时刻。

| 原件 / 日期依据 | 暂定 owner | 准入增量与证据止点 |
| --- | --- | --- |
| [VDI](https://arxiv.org/abs/2303.00040v1)，01:51:06 | MULTIMODAL-REPRESENTATION | 静态配对对动词的时间变化无监督；把帧动态与动作短语显式对齐，检验新场景/词汇；必须核动词对齐与视频特征本身能否隔离。 |
| [Plain Point Transformers](https://arxiv.org/abs/2303.00086v1)，01:52:13 | MULTIMODAL-REPRESENTATION | 用 drop-patch 阻断稀疏点云 MAE 可从相邻 patch 推回遮挡输入的捷径，检验通用编码器能否在同设置受益，不采跨点云任务总括。 |
| [Conv visual prompts](https://arxiv.org/abs/2303.00198v1)，01:54:59 | MULTIMODAL-REPRESENTATION | 从高维自由 additive prompt 改为结构化卷积输入适配，缓和无标签测试时自监督过拟合；核冻结模型、适配参数和跨域批次条件。 |
| [Hidden Markov Transformer](https://arxiv.org/abs/2303.00257v1)，01:56:28 | MODEL-SAMPLING | 流式翻译同一个目标 token 可能在多个输入时点发射；训练把发射时刻当潜状态边际化，需核延迟/质量同协议与停止条件，而非仅翻译分数。 |
| [Collage Diffusion](https://arxiv.org/abs/2303.00262v1)，01:56:35 | MULTIMODAL-GENERATIVE-PARADIGMS | 将单文本控制改为层级 alpha-mask 的交叉注意力及层特有语义，分离对象位置、个体特征与整体协调。v1 不借新版 ControlNet 证据；核同一构图/协调量尺。 |
| [GPT-3.5 robustness](https://arxiv.org/abs/2303.00293v1)，01:57:24 | PLATFORM-EVALUATION-SYSTEM | 同一变换套件比较干净能力与普通输入扰动退化，检验排名反转、提示及数字敏感；仅常规语言稳健性与防御性评价，不能归因为模型规模或训法。 |
| [Mask-Shift / Hierarchical Restoration](https://arxiv.org/abs/2303.00354v1)，01:58:53 | MULTIMODAL-GENERATIVE-PARADIGMS | 大图独立裁块无法保持相邻及全局一致性；把固定分辨率去噪器的平移遮罩与跨尺度约束分工，核同 backbone 对照、边界指标及局部代价。 |
| [Teriyaki](https://arxiv.org/abs/2303.00438v1)，cs.AI New #2、02:01:05 | AGENT-PLANNING | 在受限的普通符号规划任务中，学习生成 PDDL 计划与搜索求解有不同时间/有效性权衡；须分开生成、可验证性和实际执行，本窗不审危险任务或自动攻防。 |
| [Lazy MBRL](https://arxiv.org/abs/2303.00694v1)，02:07:41 | MULTIMODAL-WORLD-MODELS | 不是先拟合全转移再反复求精确策略；用同一优势目标联系 value-aware 模型拟合与低成本策略计算。核探索分布、与专家比较的假设及仿真条件。 |
| [StraIT](https://arxiv.org/abs/2303.00750v1)，02:09:13 | MULTIMODAL-GENERATIVE-PARADIGMS | 把图像离散表示拆成互相依赖的粗/细 token 层，使层内并行填补不等同于单层全并行；核 tokenizer 与解码策略消融，区分步数与实际速度。 |
| [ChatGPT / Whisper API 公告](https://community.openai.com/t/introducing-chatgpt-and-whisper-apis/80485)，北京 03-02 已公开 | INFER-REQUEST-LIFECYCLE | 从产品/基础模型到结构化消息 API 及专用实例的能力接口变化；要区分版本、共享/专用、端点特性和服务承诺。内部成本百分比未披露拆解，不能当机制；仅普通文本/语音，不获取媒体。 |

## 分层排除样本与具名待裁

- 数据/行业应用：[2303.00004v1](https://arxiv.org/abs/2303.00004v1) 的 RL 围绕具体功率转换器目标与仿真约束，并不改模型训练/部署设计。硬件范围：[2303.00031v1](https://arxiv.org/abs/2303.00031v1) 是表格分类数百逻辑门电路搜索，与模型计算、量化/编译或可迁移的硬件主线约束未建立关系；不把报告的面积/功耗数字外推。
- 相关词但无新增证据：cs.AI Cross #8 [2303.00077v1](https://arxiv.org/abs/2303.00077v1) 是 LLM 在心理语言学中的工具及解释边界讨论，题摘没有评测或可核验训练机制。
- 真实早稿（不把新 arXiv ID 当新家族）：cs.AI Cross #13 [DPF 的 OpenReview 原项](https://openreview.net/forum?id=ik91mY-2GN)、#40 [LS-IQ 原项](https://openreview.net/forum?id=o3Q4m8jg4BR) 与 [对比学习普适性/标签效率原项](https://openreview.net/forum?id=rvsbw2YthH_) 都有 `everyone` 可见的同核心正文和 2023-02-02 北京前后（UTC 2023-02-01）的公开记录，早于本窗；原件查询是 `api.openreview.net/notes?id=<id>` 或同题搜索。cs.AI Cross #6 [Reward Design](https://openreview.net/forum?id=10uNUgI5Kl) 同核心的更早会议事件及差异还要定点核验。不能把会议稿当本窗新首版。
- 一般 MARL 的 cs.AI Cross #29 [2303.00451v1](https://arxiv.org/abs/2303.00451v1) 有原榜 arXiv 管理员重叠提示，需定点核 [2006.02732](https://arxiv.org/abs/2006.02732) 后裁决，不以主题靠近 Agent 或内容重叠提示自动入选/排除。#46 SpeechPrompt v2 源题摘新增任务覆盖，前作到 v2 是否有独立变化留待具体模型接口比较。
- 仍需定点看 cs.AI Replace #57、#58、#62（重叠提示）、#66、#68、#75、#77、#79、#88、#90 的版本史、差异/说明与可能的设计反证；这不是把 #47–94 全部版本号扩大成待审队列。不获取安全边界以外的摘要/正文，不列为拟入选，不要求独立复核者展开。
- Apple/Microsoft 等非注册每日独立机构不扩扫；只为具名结果回原件。Hunyuan 按用户指令暂停，不访问、不替代恢复。其余每日机构同时按日期与主题恢复；本文件仅首批，不作覆盖终结或 Books 结论。

## 机构窗、早稿与实质更版续查

后续非作者[确版修订回执](REVISION_INDEPENDENT.md)已落，优先于本页较早的拟判：Analog Bits v1 App. F 已有 EMA、自引导及其表，v2 新增的是 App. E 的 DPM-Solver/DDIM 和离散编码效应；IRIS v2 新增两个闭环实证，原资源说明只是移位；#57 的对照变更已核。三项已在[日报 §3–4](../../03/README.md#3-候选与判断)入表，未把它们当整日验收。

- OpenAI Research 有 [03-01 17:11Z](https://web.archive.org/web/20230301171100id_/https://openai.com/research) 与 [03-02 00:07Z](https://web.archive.org/web/20230302000722id_/https://openai.com/research) 两次实取快照；可见题录包括旧 [Whisper Research](https://openai.com/research/whisper)，两处链接列表不见本次 API 发布。News RSS 当前完整解析 1,492 条，无原时间窗内条目，发布迁移页的记录被后续 2024 更新时间取代。不能以两入口沉默否定已取得的 03-02 北京官方 API 公告；分开算已有模型正文与本窗部署/API 事件。
- Anthropic Research 历史精确入口当窗 CDX 200 空；现行 News/Research 可读但非历史完整目录，可见[前置的 01-05 研究](https://www.anthropic.com/research/superposition-memorization-and-double-descent)和[后续 03-14 官方 Claude 发布](https://www.anthropic.com/news/introducing-claude)，不据此宣称窗口无别的材料。重开条件为同期可定位的研究目录/作者原始发布。
- Google [带时区精确 Atom 条目](https://blog.research.google/feeds/posts/default?published-min=2023-03-01T16%3A00%3A00Z&published-max=2023-03-02T16%3A00%3A00Z&max-results=50) 只有 1 条；原 `published=2023-03-01T10:15:00.000-08:00` 转换北京 03-02 02:15。[Teaching old labels new tricks](https://research.google/blog/teaching-old-labels-new-tricks-in-heterogeneous-graphs/) 全文只回顾已在 NeurIPS 2022 发布的 KTN、节点类型之间的标签迁移及原实验人口，不见新的数据/方法或机制变化，不计新候选。Google Publications 与 DeepMind 旧 Research 入口精确 CDX 空，实际当前 Publications 页与 DeepMind News 年参数未给可核的同期题录；需要本窗静态题录或具名作者原文。
- Meta [Newsroom 日期 API](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-01T00%3A00%3A00&before=2023-03-02T23%3A59%3A59&per_page=100&_fields=link,date,date_gmt,title) 实返空数组；[Research Blog 页 16](https://ai.meta.com/blog/?page=16) 只见 01-09/01-11 与 03-08/03-09 的日期片段，页 15 同期片段从 03-24 起；不能用有缺段的 Blog 证明没有 FAIR 研究。尝试旧 `ai.facebook.com/research/`、`research.facebook.com/publications/` 的精确当窗 CDX，均空；需要同期 FAIR 发布分页或具名论文日期。
- Qwen 具名模型线的[阿里云原始介绍](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)日期为 04-11；Xiaomi MiMo [小米 2025-05-27 披露第 3 页](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)只用于首代 MiMo 于 2025-04 开源，不外推集团此前工作。DeepSeek 已知 [DeepSeek-Coder 公开线](https://github.com/deepseek-ai/DeepSeek-Coder#news)晚于本窗，现名旧址 CDX 空；缺同期官网目录，不以只查具名后发项目认定没有前身研究。Kimi 平台旧址 CDX 空、现行目录晚于目标日期，缺同窗实物。GitHub REST 的相关组织或目标分支当前限流，不能写成零提交。
- Z.ai/字节 Seed/百度 ERNIE/MiniMax 的历史主入口当窗精确 CDX 空。已核 [ChatGLM-6B 官方仓](https://github.com/zai-org/ChatGLM-6B)，当前可见技术活动晚于目标、不代已有 GLM 的同期题录；GLM-130B 与 PaddlePaddle/ERNIE develop 的定窗 API 返回限流，不签空记录。[Seed 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)默认四类均 `total=0,has_more=false`；[非作者终审实际重取](FINAL_INDEPENDENT.md)加 `x-tt-locale: en-US` 为 11/0/0/0、四类终页，论文类最早两个北京标签 02-20、05-25，未见本窗 03-02 标签。当前区域切片不能代同期完整档案。[MiniMax 当前 Blog](https://www.minimax.io/blog) 可达，[公司资料](https://ir.minimax.io/corporate-information/company-profile) 说明该公司已存在，但当前 Blog 不代同期研究页。各只在原始同窗目录或具名作品、发布、版本及可复算日期出现时重开。未访问 Hunyuan。
- cs.AI Cross #6 Reward Design 的 [同核心会议原文](https://openreview.net/forum?id=10uNUgI5Kl)由原 API 搜到 `readers=["everyone"]`、`pdate=1675279380060` 与会议 PDF，远早于本窗。Cross #29 与[管理员指向的旧稿](https://arxiv.org/abs/2006.02732)的完整题摘对读：两者都以 joint action mutual information、潜变量、变分下界及 VM3-AC 解释同一机制。最新题摘多了最大熵解释措辞，但没有新边界或独立证据；此处不加一次首版、不将重叠提示当撤回。
- 已通过具名修订独立证据的 Replace：#57 [2203.00162v3 §§4–5/Table 2](https://arxiv.org/html/2203.00162v3#S4) 对 [v1](https://arxiv.org/html/2203.00162v1) 重做 T5 序列生成/分类与词表翻转、零样本设置（v2 标撤回，v3 不在撤回态）；#66 [Analog Bits v2 App. E](https://arxiv.org/html/2208.04202v2#A5) 增 DPM-Solver/DDIM 及三类离散编码的反侧，App. G momentum/self-guidance 已在 v1 App. F；#68 [IRIS v2 Tables 7–8](https://arxiv.org/html/2209.00588v2#A5) 新增空间粒度回报和时段/更新比不同的闭环验证，资源说明移位不算新增。原榜版本史与独立回执均已同步到日报。
- 其他具名 Replace 初步处理：#62 [v3/v5](https://arxiv.org/html/2206.00518v5) 的正文段落、表行、节标题一致，卷内 v2/v4 撤回不延伸到其它版，本窗不能把相同核心作为新贡献。#79 [v2/v3](https://arxiv.org/html/2212.12990v3) 抽对摘要、正文方法/主实验及表头，差异集中排版和少量表项表现，未见新结论。#88 [v1/v2](https://arxiv.org/html/2302.12813v2) 主实验与表无变，新增伦理声明和制式说明没有改变既有自动反馈证据；#90 [v1/v2](https://arxiv.org/html/2302.13259v2) 对过全部 18 个渲染正文段和关键表行，相同。#58、#75、#77 已取得父版/本版，尚须判断增量是不是新增可采研究证据，不据渲染差异数量直接裁。

## 后续具名项的准入与关闭

[后续具名独立准入](FURTHER_ADMISSION_INDEPENDENT.md)通过 #46、#75、#58，关闭 #77；随后在日报补齐证据和 Books 作者处置。以下为变化依据，不代整日验收。

- #46 [SpeechPrompt v2 的 arXiv v1](https://arxiv.org/abs/2303.00733v1)是本榜 Cross，正式名称的 v2 不是 arXiv 更版号。定点对 [2022 年早作](https://arxiv.org/abs/2203.16773v1)，冻结 spoken LM 与可训练 prompt 并非新增；[本窗 §3.2](https://arxiv.org/html/2303.00733v1#S3.SS2)新增可学习分类读口，从模型离散单元输出分布映射类别，不再只用固定／频率配对。Table 1 与固定随机映射相比，Lithuanian 命令分类的 GSLM 93.2→95.5%，pGSLM 却从 90.9→79.5%，模型稳定性与读口增量要分开。只采普通分类，不重报此前提示方法。
- #75 [EnGCN v2 Table 4](https://arxiv.org/html/2210.07494v2#S5.T4) 对读 [v1 Table 4](https://arxiv.org/html/2210.07494v1#S5.T4)：作者撤回在最大图 ogbn-products 的 SOTA 文字声称（非官方撤稿），表中 EnGCN 87.99% 改为 75.59%，另加无 SLE 76.35% 行。实际训练比较的数字被修正，保留为有影响的候选，不把它推广为任意训练规模、模型或图上 SLE 效果；未披露改值原因，不猜测。
- #58 [WSGAN v5 App. D.1](https://arxiv.org/html/2203.12023v5#A4.SS1) 对读 [v4 附录](https://arxiv.org/html/2203.12023v4#A4.SS1)：伪标签 ACGAN 和 WSGAN 主对照原来已在；v5 新补直接使用原始弱标投票的 ACGAN、projection GAN 未收敛，作用是限制“直接条件化就能替弱监督建模”的说法。没有可比胜出的数字，也不证明硬条件化一般不可能。
- #77 [Regression via Classification v2](https://arxiv.org/html/2211.05641v2) 对读 [v1](https://arxiv.org/html/2211.05641v1)：一维、两层 ReLU 与稀疏支撑的结论，深模型反侧 v1 已有；v2 的参数化/推导更新目前未发现改变主假设、任务证据或拟采用命题，建议不重新收录。只重开能够指出主定理适用域或实际对照改变的新证据。
