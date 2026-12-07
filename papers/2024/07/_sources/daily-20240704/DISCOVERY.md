# Daily 2024-07-04：发现、日期和准入记录

本窗为北京时间 `2024-07-03`，即 UTC `[2024-07-02T16:00:00Z, 2024-07-03T16:00:00Z)`。实际检查分批开始于 2026-12-02 晚（BJT）；正文的报告日期没有移到检查当日。仅执行历史 Daily，不使用 Catchup、旧周报或其他日期的候选表，跨日只作首公开和同族版本点查。

## arXiv 日期和选择范围

- [原始 CDX 查询](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20240703&to=20240704&output=json) 限单 URL 和两 UTC 日期；使用同批第一个确认匹配的 [2024-07-03T12:51:02Z 原响应](https://web.archive.org/web/20240703125102id_/https://arxiv.org/list/cs/new)、CDX digest `DEHEAYM3HK76M54EXJUOJBKEO4KS3Y74`。捕获于北京时间 20:51，页头、页尾三分段均为 Wednesday, 3 July 2024，`New 448/448 (#item1–448)`、`Cross 47/47 (#item449–495)`、`Replacement 302/302 (#item496–797)`。读到 replacement 页末，无相同页内待翻。使用直接日公告而非个人提交时间、月份或 Catchup；核[同周官方发榜规则](https://web.archive.org/web/20240704195030/https://info.arxiv.org/help/availability.html)，周二 `20:00 America/New_York` 通常等于周三 `08:00 BJT`；这是日程对齐，不冒充逐篇精确时刻。现存精确 `v1` HTML、各自官方 Abs 版本记录及下列具名跨渠道证据用来确认身份及排查早稿或撤稿信号。
- 限 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 任一列出的类别；不限定主分类。第一遍标题用词族：LLM/MLLM/VLM、foundation、Transformer、attention/长上下文/缓存、并行/GPU/核/压缩/量化、预训练/指令/对齐/偏好、agent/tool/检索/推理、multimodal/diffusion/world model/embodied、评价；去掉用户暂停的同族，并对明显领域应用只做题名排除。117 New、4 Cross、82 Replacement 是这次标题查询命中位置，不是计分分母或所有新论文。先判主题，再读相关题目的完整摘要；同 ID 跨来源/版本按家族去重。
- 反漏题名抽样按非语词命中的相关分类位置重新编号，从第 1 项起各取 New 每 5 项、Cross 每 4 项、Replacement 每 7 项（48/8/20 个）；另定点回看别名附近的视觉/控制标题、非 LLM 名称的工具和反馈项与明确勘误。反漏发现 `2407.02397` DCR；`2407.02008`、`2407.01742`、`2407.01608`、`2407.02345` 纳入题摘检查而非机械关闭。抽样后检查完各段；没有把 797 个列表位置、分类交叉记录或题名命中等同逐篇证据审阅。

## 首批准入校准与代表性排除

- 非作者首批校准确认 MInference、SwiftDiffusion、S2D、ESFT、RankRAG、ReClaim、TokenPacker、Choices-Only、IR CI、PWM 的待核命题；Transformer 分布式实测须限消息大小/等待时间与阶段显存，不能接受笼统策略胜负；VSP、CoT、Separability、Predicting vs. Acting 仅按真实对照准入。第二批反馈接受硬身份/软说明压缩、续训 allocation、PromptIntern、QSync 的机制假设、LLaVA 输出语言干预、Attention sink 以及有限的 DCR 和 MLLM 高低层混杂检验；QSync 此后因早稿改判。DD、SR、Durability 在正文按增量逐项填写。两次校准不代替最终复核。
- 代表性标题/题摘排除：`2407.01551` 教育文本不平衡中的提示再采样，未提供基础训练或部署新约束；`2407.01627` 医疗搜索应用，领域范围外；`2407.01725` DiscoveryBench 面向科学发现，按阶段规则暂缓；`2407.02337` Azerbaijani 模型发布未见与常规单语言适配分离的机制或分布条件；`2407.02409` 的不同段落筛选比较只对科研排行榜特定实体抽取，未控制跨问题的关键取捨；`2407.01548` Cross 为人类注意类比综述；`2407.01644` 罕见制造事件、`2407.01648` 分子领域优化、`2407.01718` 通用 OTM embedding 无具体本项目主线改变。GVDIFF/图文生成和局部控制论文另以实际条件增量决定，不因生成关键词自动收。
- 非关键词样本：`2407.01608` 是通用 ML 工作流 FAIR 注册及追踪，未暴露基础模型训练状态恢复或生产契约增量；`2407.01742` 连续张量抽象从实数索引定义一般编程语义，未给模型 kernel 具名执行分支；`2407.02008` 车载数据选片主要是该应用的行为图数据选择；`2407.02345` 历史对话角色 latent 仅角色扮演生成命题，未验证通用状态/来源一致性或记忆失效边界。`2407.02397` 读 v1 §3–5 和固定编辑的 critique 比较后保留，不能因标题没有 LLM 就丢弃。
- 其他具名判定：`2407.01942` synthetic IDK 对依赖生成器/遮补条件，confidence-weighted accuracy 将高置信正确和低置信错误的排序用于同一统计，未将认识性 vs 随机性不确定的 ground truth 独立识别；保留对照设计线索，不把复合分数冒充校准改善。`2407.02209` 的人类来源书评与模型样本不是同生产过程，温度/提示反侧不隔离具体对齐因素，保留测量线索但不采用因果声称。`2407.02352` 同一视觉理解协议里加入 claim 分解、状态缓存和模型验证，未获得独立对象身份真值与可转移执行合同；不以框架组件命名当运行时独有机制。`2407.01920` 保留忘却必要性和保留数据变化的防御线索，不以特定敏感材料的去除/输出榜单宣称删除或隐私机制，未纳入正文证据。涉及冒犯性实践或有害启用的边界样本只保留高层排除/防御分类，不追踪复现或提供操作内容。

## 重要修订及首公开同族

| 家族 | 窗口核验及本次处置 |
| --- | --- |
| [FormatSpread v2](https://arxiv.org/html/2310.11324v2) | Replacement #554；比 arXiv v1 新增的非法输出分析与开放生成连续指标（v2 Appendix B.2/Figs. 20–21、17 个开放任务、10 种格式、ROUGE-L/BERTScore）已见于 [ICLR 2024 正式稿](https://proceedings.iclr.cc/paper_files/paper/2024/file/6c0e99d736da621403018ca7b32b1a4d-Paper-Conference.pdf) Appendix B.2/Figs. 19–20。同核心证据的 arXiv 链路迟到，不重复计重要修订或 Books。 |
| [ReXTime v2](https://arxiv.org/html/2406.19392v2) | Replacement #709，Abs 历史明确当窗版本为 v2；[v1](https://arxiv.org/html/2406.19392v1) 无此修复，v2 Appendix A.1 说明漏评 149 样本。纠错成立，未把后来分数替换进去。 |
| [Mooncake v2](https://arxiv.org/html/2407.00079v2) | Replacement #719 对照[v1](https://arxiv.org/html/2407.00079v1)，题名撤 Kimi 加 Disaggregated，补同范围 replay 表述，机制/量测表未重做；[作者时序](https://github.com/kvcache-ai/Mooncake#-news) 单列较早报告，不将 arXiv 再送首发。 |
| [WallFacer v2](https://arxiv.org/html/2407.00611v2) | #728 对照[v1](https://arxiv.org/html/2407.00611v1)，精确原稿抽取差异只见作者信息和版本头；不新记机制。 |
| [Diffusion Forcing v2](https://arxiv.org/html/2407.01392v2) | #744 对照[v1](https://arxiv.org/html/2407.01392v1)，归一原文差异仅版本头，未见重要新增。 |
| [ColPali v2](https://arxiv.org/html/2407.01449v2) | #746 对照[v1](https://arxiv.org/html/2407.01449v1)，作者与 Idefics2 文字说明调整，检索核心/相关对照未改，不再评分。 |
| [Observational Scaling Laws v2](https://arxiv.org/html/2405.10938v2) | #660，比[v1](https://arxiv.org/html/2405.10938v1) 突出标准能力度量而非耗费 FLOPs、重排文字/图注；原已有低秩能力和各实证对照，作者版本注也称澄清。不是本窗首发，未从改写推断新定律。 |
| [Automatic Evaluation v3](https://arxiv.org/html/2402.10770v3) | #597，和直接前版 [v2](https://arxiv.org/html/2402.10770v2) 的归一证据正文无相关变化，早先 v1 的更大变动不归本窗。 |
| [Dual Process Learning v2](https://arxiv.org/html/2406.00053v2) | #668，比较[v1](https://arxiv.org/html/2406.00053v1) 发现联系人、排版/笔误、检查表变化，关于 temporary forgetting 和词内/上下文迁移的受限判断不变。 |
| [Judging the Judges v2](https://arxiv.org/html/2406.12624v2) | #686，比较[v1](https://arxiv.org/html/2406.12624v1) 补代码链接与脚注、实验口径未改，不从后续大型修订倒推本版方法。 |
| [Step-Controlled DPO v2](https://arxiv.org/html/2407.00782v2) | #730，比较[v1](https://arxiv.org/html/2407.00782v1) 归一正文仅版本头变化。 |
| [QSync IEEE 论文](https://ieeexplore.ieee.org/abstract/document/10579088) | arXiv New #366，先据机制通过准入校准；但同作者、方法和结论在 IPDPS 2024 已发表，官方会议日期 5 月 27–31；DOI [Crossref 发行记录](https://api.crossref.org/works/10.1109/IPDPS57955.2024.00025) `published` 与 `issued` 都列 2024-05-27（`created` 7 月 8 日不是首次公开）。同核心，不用较迟 arXiv 补入当天。 |
| [Meta 3D Gen](https://ai.meta.com/research/publications/meta-3d-gen/) 同族 | [TextureGen](https://ai.meta.com/research/publications/meta-3d-texturegen-fast-and-consistent-texture-generation-for-3d-objects/) 与 [AssetGen](https://ai.meta.com/research/publications/meta-3d-assetgen-text-to-mesh-generation-with-high-quality-geometry-texture-and-pbr-materials/) 均由 Meta 各自标 `July 02, 2024` 并给原稿，集成卡同日发布，明确列两组件。7 月 3 日 arXiv New #417 [`2407.02430v1`](https://arxiv.org/html/2407.02430v1) / #424 [`2407.02445v1`](https://arxiv.org/html/2407.02445v1) 未构成对先前两个组件机制的重发评分：各自 Meta 卡和 arXiv v1 的摘要、题名、作者一致，前者已披露 3D 条件渲染→UV 融合/升采样、后者已披露多视图阴影/反照率分离、PBR/SDF 和 UV refinement，AssetGen 的对比数据亦已出现在卡中。没有发现需要按独立技术更新归入 7/3 的证据；保留给 `2024-07-03` Daily 的 7/2 中心事件复核，不将不同 arXiv ID 当三个本窗新家族。 |
| [MInference 作者时序](https://github.com/microsoft/MInference/blob/main/README.md#more-news) | 7 月 3 日作者已给 export.arxiv 的 PDF 替代入口，直接公告 New #448。仓有 [6 月 8 日开发提交](https://github.com/microsoft/MInference/commit/ce133f3d506a9453e5ac9efbc87d8b790dd73995)（onepage），以及后来的 release；commit author date 不等同当时公网上可取论文。当前 Microsoft 研究页、ICML 展示均不提供更早正文公开证据。 |
| [DeepSeek ESFT 原仓](https://github.com/deepseek-ai/ESFT#-news) | 论文 New #169；[仓库元数据](https://api.github.com/repos/deepseek-ai/ESFT) `created_at` 2024-07-04T09:48:48Z，作者训练代码公告为 8 月 11 日，后续部署/训练 artifact 不搬动 7 月 3 日论文。 |
| [PWM 原项目](https://policy-world-model.github.io/) | 论文 New #435，arXiv v1 提交 7 月 2 日 `17:47:03Z`、当窗公告。项目有 [5 月项目文稿提交](https://github.com/policy-world-model/policy-world-model.github.io/commit/398c2d02aa4c69b68bb828b7a679c71a915f8c92) 和 [6 月结果提交](https://github.com/imgeorgiev/PWM/commits/main/?until=2024-07-03)，7 月署名仓 [03:39:53Z 提交加入 arXiv 链接](https://github.com/imgeorgiev/PWM/commit/18a0167fdba8e7231e623392c062440b9b467397)。另有[作者视频](https://www.youtube.com/watch?v=RulQmghf6BI)显示 `2024-07-02`（日期级，未证明北京时间与同核心正文）；今日页面亦非早期部署证据。项目 CDX 定点未提供可用匹配；GitHub 部署查询 HTTP 403，未用其宣称零。保留已读 v1 §4–5/Figs. 2–3、7–8 作为仅供定点恢复的线索，不作本窗正面证据或 Books 决定。 |

## 机构源的实际停点

| 来源 | 日期锚点、窄查边界与终点 |
| --- | --- |
| OpenAI | 官方 RSS 1435 项，从 2026-12-02 至 2015-12-11（BJT），对日期切分并读已列末项；窗前 6/27 CriticGPT，后 7/10 研究合作。仅报告 RSS 的 0 命中。 |
| Qwen | 官方 RSS 44 项，从 2025-09-23 至 2022-12-24（BJT）；7/3 无 RSS 记录，6/7 Qwen2 与 8/9 Qwen2-Audio 是已验相邻技术帖，终点为该 feed 末项。 |
| Anthropic | Research 首页及官方域 `after:2024-06-28 before:2024-07-07`，限定模型、Agent、可靠性、系统报告；当日未找到具名原文，附近 7/31 月刊不归当日。首页/域索引非全量历史。 |
| Google | Research 官方 July Blog 最早 7/9，DeepMind Publications 第 4 页的公开日期跨 6/17 至 7/16，双官方域 7/3 的 LLM、训练、系统窄查无新具名原文；Google Research 发布目录没有还原全日段。 |
| Meta | 官方 Research 入口与官方域 `after:2024-07-01 before:2024-07-06`，限定 FAIR 开放模型和系统；当前目录为后续研究，绕开窗外 Llama 3 系列和 SAM 2 发布，不作全源零。 |
| DeepSeek | 官方 API updates 6/28 至 7/24/25 之间未列 7/3；V2 与 ESFT 具名原仓/历史查去重，独一当窗论文由 arXiv 找回。产品 changelog 不等研究目录。 |
| Kimi | 官方平台 changelog 7/1、7/10 两锚间没有当日记录；检查 MoonshotAI 组织根与 Mooncake 具名版本，没恢复相当的历史技术目录。 |
| Z.ai | 先读官方 Research 及其日期；现存列表的主要内容更晚，补开发者发布说明、GLM-4 原仓、WAIC 官方后续展会页；在当日窄查停，未从旧会报反推 7/3。 |
| Seed | [2024 paper API 起页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)，Blog 同请求 `article_type=2`。US paper `0→20→40` 实收 `19/18/10`，声明 `total=52`；CN paper `0→20→40` 为 `0/0/0` 同总数。US Blog `0→20` 为 `2/0` 对总数 31；CN Blog `0→20→40` 为 `2/0/0` 对总数 43。每条返回的 `PublishDate` 毫秒按 BJT 核窗，去重检查无 7/3，均到 `has_more=false`；条数与计数不合，保留目录缺口。不把厂商论文线索或更早正式发表重新计数。 |
| ERNIE | 技术博客现存目录、产品上架官方历史、PaddlePaddle/ERNIE 原仓和 Baidu 两官方域窄查当日术语，目录未达目标日期；无相关当天公开的确认原文，不由标名 0704 的跨年项目推归本日。 |
| MiniMax | 中英文博客/Agent Tech 可见入口、官方域 7/3 的 WAIC/模型/多模态窄查；7/3 官网页只公告参加 7/4–7/7 及展位互动，未发布新结构、算法、权重、评估或系统配置。原声明排除，不冒充完整博客日期覆盖。 |
| Xiaomi MiMo | 原仓 2025-04-29 起的官方 release 纪年；目标日期不适用。 |

## 表外定点：InternLM 公开工件

复核时在 7 月 3 日的模型发布线索中定点检查两个独立家族，未扩扫上海 AI Lab 全站。仓创建、开发提交和工件公开是不同事件；日期采用作者公开发布纪年，原卡锁到北京时间当窗的可用 revision。

- **InternLM2.5-7B / Chat / Chat-1M，同一家族；首发工件已核，未准入。** [作者 News](https://github.com/InternLM/InternLM#news) 明列 2024-07-03；[Chat-1M 当日原卡](https://huggingface.co/internlm/internlm2_5-7b-chat-1m/blob/442df3149642781a2d725cfa9def0d474bbb5e49/README.md) 的对应提交为 `2024-07-03T03:36:09Z`。[同一版本配置](https://huggingface.co/internlm/internlm2_5-7b-chat-1m/blob/442df3149642781a2d725cfa9def0d474bbb5e49/config.json) 声明 `max_position_embeddings=262144`、dynamic RoPE factor `2.5`，卡中的 TurboMind 例是 `session_len=1048576`、batch 1、TP4、4×A100 80GB，并将普通 Transformers 示范限制为非 1M；这是一组需要同验的配置，不是以 `max_position_embeddings` 直接签发 1M 无损。与[上一代 Chat-7B 配置](https://huggingface.co/internlm/internlm2-chat-7b/blob/main/config.json) 已有 dynamic RoPE 不同的是上下文与运行预算参数，不是新算子；[长上下文说明](https://github.com/InternLM/InternLM/tree/main/long_context) 的自然/合成配方没有受控归因，Needle/LongBench 概述不证明任意长输入收益，且可定位量化结果的模型卡更新 `8d1a709a` 为 `2024-07-04T03:11:26Z`。保留实物与版本限制，不当本窗新增机制、系统验收或 Books 证据。
- **InternLM-XComposer2.5-7B，工件通过有限技术准入。** [作者 News](https://github.com/InternLM/InternLM-XComposer#news) 明列 2024-07-03 开放模型；精确 release 快照 [README](https://huggingface.co/internlm/internlm-xcomposer2d5-7b/blob/853a0b4d25788700dcc208bd3a7cd7f2ab1c88f3/README.md)、[模型代码](https://huggingface.co/internlm/internlm-xcomposer2d5-7b/blob/853a0b4d25788700dcc208bd3a7cd7f2ab1c88f3/modeling_internlm_xcomposer2.py)、[输入工具](https://huggingface.co/internlm/internlm-xcomposer2d5-7b/blob/853a0b4d25788700dcc208bd3a7cd7f2ab1c88f3/ixc_utils.py)，该提交 `2024-07-03T14:21:32Z`。相对 4KHD 的 `HD_transform` 高分辨率图分片，新版 `encode_img` 明确识别 video，`load_video` 时域采样（默认上限 32 帧），`frame2img` 将选帧加序号合成长图，`Video_transform` 留用图像编码路径，再和历史文字/图像交错进入 LLM。独立增量是「先把有顺序的帧组变成同一高分辨率图像消费者的输入」，不是只支持了更多任务。作者卡的 24K 交错训练/96K RoPE 扩展是版本描述；实际配置 `max_position_embeddings=24576`、包装 `max_length=16384`，不能把外推上限说成默认在线预算。快照中有 video 与多图范例、没有控制相同视觉 token/采样数量的性能对照；复核仅采用可读代码和前代实现差异，不声称重跑或质量更强。推荐 `2 + 2 + 2 = 6` 标准审阅，Books 仅报告（高分辨率视觉表示复用的局部供给契约，不证明新时序建模或物理世界机制）。[完整技术稿 2407.03320v1](https://arxiv.org/abs/2407.03320v1) 是 7 月 4 日 New #405，不从后到论文向 7 月 3 日反灌未公开的比较；报告事件可在后一天独立进入原件审阅，同家族不重复评分相同贡献。

用户暂停的腾讯混元整源及不可分同族、`FDruZlKWUb`（精确单项）和 AI for Science 不查询、不改用其他路径，也不计零。除文中特定同族取证，不触发每周、其他日期或整个会议的额外扫描。
