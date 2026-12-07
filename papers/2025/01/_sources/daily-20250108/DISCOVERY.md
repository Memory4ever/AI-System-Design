# 2025-01-08 Daily：发现、日期与停点

检查时间：2026-12-02T10:10:53+08:00。本日窗口 2025-01-07（北京时间），UTC 区间 `[2025-01-06T16:00Z, 2025-01-07T16:00Z)`；只按公开日期归档。只查每日来源和实际触发项，不反向读取历史 Weekly 的候选。此文件记录进行中的发现，不是独立验收。

## arXiv：公告与主题入口

- 2025-01-06 版本 [官方历史日程与发号规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)：美东 2025-01-06 20:00 EST 对应 01-07 01:00 UTC／09:00 北京时间；当时假期名单不含 01-06。此处是允许的最早公告时间，审核或延期不能由排程排除。[DataCite 日期定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)与发号规则联合使用：只有核对原 `Submitted(v1)`、DOI 身份、登记方 `arxiv.content`、`findable` 和 `registered` 后，才可能确定 arXiv 公告的北京时间自然日。不是全球首公开证明。
- [DataCite DOI 查询](https://api.datacite.org/dois)共同约束：`prefix:10.48550 AND registered:[2025-01-06T16:00:00Z TO 2025-01-07T16:00:00Z]`。下表各分类以 `OR subjects.subject:"cs.<缩写>"` 合并；每个英文检索词用 `titles.title:"<词>" OR descriptions.description:"<词>"`；实际返回条目均在 01-07 UTC（无等于右边界项），按 DOI 去重，实际读取返回登记方，不能把 DataCite 的建档或更新写成原件公开时刻。

| 主题 | 分类 | 查询词 | 原始条目与分页 |
| --- | --- | --- | --- |
| 模型／训练 | CL、LG、AI | language model、foundation model、large language、LLM、transformer、tokenizer、attention、long context、context window、mixture of experts、state space model、reasoning、pretraining、post training、instruction tuning、preference optimization、test-time、in-context learning、reinforcement learning、quantization、distillation | 174；page 1 × 100，page 2 大响应截断后使用 page 5–7 × 25 读齐（25/25/24） |
| 多模态 | CV、RO、CL、AI、LG | vision language、vision-language、multimodal、visual language、diffusion model、flow matching、image generation、video generation、text to image、world model、action model、language action、VLA、video diffusion、multimodal generation | 56；page 1 × 100，1 页 |
| 训练／推理系统 | DC、AR、PL、OS、PF、AI、LG、CL | distributed training、model serving、speculative decoding、KV cache、LLM inference、GPU kernel、GPU scheduling、GPU memory、accelerator、compiler、parallelism、kernel、model quantization、efficient inference、ML systems、tensor parallel、communication collective | 13；page 1 × 100，1 页 |
| Agent／评价／检索 | AI、IR、MA、CL、LG | language agent、multi-agent、LLM agent、tool use、retrieval augmented、retrieval-augmented、RAG、agentic、tool calling、tool learning、LLM evaluation、model evaluation、hallucination、prompt injection、language model benchmark、LLM safety、jailbreak、trustworthy LLM | 30；page 1 × 100，1 页 |

上述 273 是跨主题有重叠的索引返回，按 DOI 归并为 219 个身份，不是 219 篇候选。泛词带回任务应用与非主线算法，先浏览主题相关标题；标题不明或处在相关边界才核题摘，未把任一列表当逐项待审阅的队列。2025-01-07 登记条件下，用 `client-id=arxiv.content`、`page[size]=1`、`sort=created/-created` 得用于标题回查的边界 `2501.01958`（注册 03:19:21Z）、`2501.03229`（03:50:41Z）；API 在该条件下报 1,272 条索引记录，只作限定编号带，不宣称这就是当日实际公告清单或任一领域新增数。

[官方分类月目模板](https://arxiv.org/list/cs.CL/2025-01?show=500)按 12 分类请求 `show=500`；仅在上述 ID 带内浏览相关标题，不以月目认定公开日。CL、LG、CV、RO 的首屏最后一条分别为 `2501.09993/06505/05436/18723`，已越过上界；AI 首屏混有置顶项，补 `skip=500`，第二页尾 `2501.05460` 停。AR、DC、IR、MA、OS、PF、PL 共七类第 1 页即列尽本月目录；其中 OS 在编号带内无项。13 个分页在编号带内归并为 426 个目录身份（与 DataCite 部分重叠），只用于对题摘检索遗漏的相关标题回查；活跃材料如 CAT、Dispider、FOLDER，不转成第二条 426 项工作队列。当前按下面停点推进少量有贡献信号的精确版本。

辅助修订查漏：[01-06 UTC](https://oaipmh.arxiv.org/oai?verb=ListRecords&from=2025-01-06&until=2025-01-06&metadataPrefix=arXivRaw&set=cs)、[01-07 UTC](https://oaipmh.arxiv.org/oai?verb=ListRecords&from=2025-01-07&until=2025-01-07&metadataPrefix=arXivRaw&set=cs) 的 OAI 单日 `datestamp`，各 281、655 个记录、无 resumption token。只对 12 分类的相关标题及必要版本信号查漏；UTC 元数据最近改动不是北京时间公告，也不能还原被后续更新覆盖的历史替换。拟入选修订需要单独的公告与实质差异证据。

## 首批准入校准与审阅边界

非作者 `/root` 核对原题摘及筛选边界，准入校准通过 TAPAS、Quantization Meets Reasoning、PRMBench 三个样本；接受 2501.02497v1 的综述排除；2501.02173v1 需定点确认 CTR 设计增量，FrameFusion 只有贡献信号、没有已核定窗内日期。其余新发现不等于已经完成独立复核。未访问指定 Google/OpenReview 家族、评审、镜像或替代原件；未访问腾讯混元机构入口、镜像或替代入口。arXiv 宽主题发现中有 1 个记录在核对身份时发现属腾讯混元停查范围，识别后停止，不采取其技术结论、不入候选，不作该来源覆盖判断。

| 精确版本及登记原件 | Submitted(v1) UTC | registered UTC | 最早公告 UTC／日期处置 |
| --- | --- | --- | --- |
| [TAPAS v1](https://arxiv.org/abs/2501.02600v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02600) | 01-05T16:51:17Z | 01-07T03:35:16.000Z | 01-07T01:00:00Z；两界同为 01-07 北京时间 |
| [Quantization Meets Reasoning v1](https://arxiv.org/abs/2501.03035v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.03035) | 01-06T14:23:02Z | 01-07T03:45:54.000Z | 同上 |
| [PRMBench v1](https://arxiv.org/abs/2501.03124v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.03124) | 01-06T16:31:45Z | 01-07T03:48:07.000Z | 同上；v2 提交在下一次常规公告批次，不借用后续版本 |
| [Domain specialization v1](https://arxiv.org/abs/2501.02068v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02068) | 01-03T19:28:53Z | 01-07T03:22:12.000Z | 同日包络；美东周五 14:00 之后提交 |
| [AVTrustBench v1](https://arxiv.org/abs/2501.02135v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02135) | 01-03T23:03:24Z | 01-07T03:23:50.000Z | 同日包络；美东周五 14:00 之后提交 |
| [AdaSkip v1](https://arxiv.org/abs/2501.02336v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02336) | 01-04T17:01:30Z | 01-07T03:28:50.000Z | 同日包络；作者标准审阅已写，待独立复核 |
| [FOLDER v1](https://arxiv.org/abs/2501.02430v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02430) | 01-05T03:28:45Z | 01-07T03:31:05.000Z | 同日包络；月目查漏得到的家族 |
| [ToolHop v1](https://arxiv.org/abs/2501.02506v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02506) | 01-05T11:06:55Z | 01-07T03:32:57.000Z | 同日包络；ByteDance 合作论文，同一家族只计一次 |
| [LeetDecoding v1](https://arxiv.org/abs/2501.02573v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02573) | 01-05T15:11:26Z | 01-07T03:34:35.000Z | 同日包络；作者标准审阅已写，待独立复核 |
| [Pheye v1](https://arxiv.org/abs/2501.02584v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02584) | 01-05T15:41:26Z | 01-07T03:34:51.000Z | 同日包络；保留 v1 精确训练与比较范围 |
| [HALO v1](https://arxiv.org/abs/2501.02625v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02625) | 01-05T18:41:54Z | 01-07T03:35:52.000Z | 同日包络；不用后来版本补写 v1 |
| [Segment-level RLHF v1](https://arxiv.org/abs/2501.02790v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02790) | 01-06T06:17:56Z | 01-07T03:39:55.000Z | 同日包络；作者标准审阅已写，待独立复核 |
| [DFA evaluation v1](https://arxiv.org/abs/2501.02825v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02825) | 01-06T07:57:51Z | 01-07T03:40:47.000Z | 同日包络；题名按 v1，而非当前目录版本 |
| [MotionBench v1](https://arxiv.org/abs/2501.02955v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02955) | 01-06T11:57:38Z | 01-07T03:43:57.000Z | 同日包络；清华/Zhipu 原件为同一材料家族 |
| [TransPixar v1](https://arxiv.org/abs/2501.03006v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.03006) | 01-06T13:32:16Z | 01-07T03:45:11.000Z | 同日包络；题名按 v1，而非当前目录版本 |
| [CAT v1](https://arxiv.org/abs/2501.03120v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.03120) | 01-06T16:28:47Z | 01-07T03:48:01.000Z | 同日包络；月目查漏得到的家族 |
| [Dispider v1](https://arxiv.org/abs/2501.03218v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.03218) | 01-06T18:55:10Z | 01-07T03:50:24.000Z | 同日包络；月目查漏得到的家族 |
| [G-Prune v1](https://arxiv.org/abs/2501.02268v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02268) | 01-04T12:14:42Z | 01-07T03:27:08.000Z | 同日包络；已入候选，待独立复核 |
| [FrameFusion v1](https://arxiv.org/abs/2501.01986v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.01986) | 2024-12-30T17:31:37Z | 01-07T03:20:03.000Z | 2024-12-31T01:00:00Z，跨日；待日公告或带同核心正文的作者当日发布 |
| [Towards Sustainable LLM Serving v1](https://arxiv.org/abs/2501.01990v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.01990) | 2024-12-31T03:18:10Z | 01-07T03:20:10.000Z | 01-01T01:00:00Z，arXiv 包络跨日；直接对照证实同核心早已公开，不按 01-07 收录 |
| [TART v1](https://arxiv.org/abs/2501.02007v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02007) | 01-02T05:22:17Z | 01-07T03:20:37.000Z | 01-03T01:00:00Z，跨日；已按范围关闭，不再补日期 |

表内没有单列年份的 UTC 字段均为 2025 年。表中「待独立复核」为最初日期点查时的记录；后来原 18 项已独立复核，见日报 §6。DOI 点查的身份、状态、登记方及版本日期已由 `scripts/arxiv_publication_date.py` 对原始响应复算；脚本不代替正文、独立复核或更早公开线索核对。

代表性排除：

- [2501.02497v1](https://arxiv.org/abs/2501.02497v1) 是已有 test-time 方法分类与发展综述，题摘未建立新的实验对照或会改写已有机制判定的反例。不继续追日期或全文。
- [2501.02173v1](https://arxiv.org/abs/2501.02173v1) 核对 [正文 §§3–6](https://arxiv.org/html/2501.02173v1#S3)：在三个 CTR 数据集，用 GCN 用户交互检索与多头信心阈值早退改善 AUC/RPS；输入到标签的预测不经过带 KV 的自回归解码，不支持通用生成推理停层或 RAG 取回策略的机制/失效边界。保留作者的局部结果，不纳入主线。此前仅为暂定；这次审阅结论针对实际负载，而非以推荐领域一概排除。
- [TART](https://arxiv.org/abs/2501.02007v1) 使用 Transformer 预测 DeepNets-1M 上通用网络架构性能，未给本项目基础模型架构、训练或 serving 选项的直接证据；不再为跨日归属追档。
- [SR-Reward](https://arxiv.org/abs/2501.02330v1) 处理 D4RL 连续控制下离线行为示范与 successor representation，不是语言模型反馈或当前 VLA 训练/执行；不以其题名 reward 扩大调用或追日期。
- Towards Sustainable Large Language Model Serving，[2024 年 HotCarbon 官方日程与论文链接](https://hotcarbon.org/2024#session-2-sustainable-ai-and-streaming)、[2024-07-09 具名会稿](https://hotcarbon.org/assets/2024/pdf/hotcarbon24-final3.pdf)已公开同样的 LLaMA 规模、T4/RTX6000 Ada、NvML 测量及运行/制造排放分账。针对 [arXiv v1 §§2–3](https://arxiv.org/html/2501.01990v1)核对方法、首表、主要测量结果与两个排放模型，无本日新核心增量；[ACM 的 Crossref 元数据](https://api.crossref.org/works/10.1145/3727200.3727220)另记 2024-12 issue 与 2025-04-17 online，不把任一出版字段当作首次公开。排除本窗重复，不修改其它日期。
- [FrameFusion 作者页](https://thu-nics.github.io/FrameFusion_Project_Page/)及其当前仓库不能标定旧日期；官方 catchup 以 `page`/`abs` 合法参数确认只允许过去 90 天，Wayback 对 `arxiv.org/list/cs.CV/new` 的 01-06～01-08 CDX 返回 `[]`。保留该具名日期缺口，不把搜索推荐或月度列表当历史公告。

## Seed 年筛记录

官方 Research 与 public_papers 的 `/api/get_article_list_v2`，`x-tt-locale: US`，`page_token=0&count=20`；2025 年 `order_desc=false`，2024 年 `order_desc=true`；`article_type=1` 为论文，2 为博客。公开返回：

| 目录 | 2024 倒序首条 | 2025 升序窗边界 | 停止 |
| --- | --- | --- | --- |
| 论文 | 12-19：FlowAR；`1734537600000`；另有同日项 | 01-14：Diffusion Adversarial Post-Training；`1736784000000` | 2024/2025 的第 0 页已跨窗，未翻后页 |
| 博客 | 12-12：北京大学–字节跳动实验室；`1733932800000` | 01-06：ICLR 研讨会征稿（`1736092800000`）；下一条 01-20：Doubao Realtime Voice（`1737302400000`） | 2024/2025 的第 0 页已跨窗；窗前征稿非当日会议论文发布 |

日期按目录 `ArticleMeta.PublishDate` Unix 毫秒转北京时间；不是论文首次公开证据，不把目录无 01-07 行推作没有作者合作论文。

## 相关修订：精确原件的局部差额

由 OAI 最新版本的提交信息定位原件，**不**以 UTC `datestamp` 或 DataCite `Updated` 为修订公告时钟。只核下列材料的变更部分，维护整篇老论文不是本日任务。

| 精确版本 | 在原件确认的差额 | 处置与剩余证据 |
| --- | --- | --- |
| [2307.10236v3](https://arxiv.org/html/2307.10236v3) → [v4](https://arxiv.org/html/2307.10236v4) | v4 §V-A/Table IV 含新通用/程序模型群，不只是改名，例如把对照从旧 Llama 扩至 Llama-3，并更新评价覆盖。 | 重要修订线索；[DOI](https://api.datacite.org/dois/10.48550/arxiv.2307.10236) 的 `Submitted v4=2025-01-05T06:15:04Z`、`Updated v4=2025-01-07T01:36:31Z` 不是该版公告。作者现有版本及[IEEE 的 Crossref](https://api.crossref.org/works/10.1109/TSE.2024.3519464)（2025-01-01 created、02 issue）也不能标定同增量正文首发日。 |
| [2410.14672v2](https://arxiv.org/html/2410.14672v2) → [v3](https://arxiv.org/html/2410.14672v3) | v2 已有文生图方向，不把 v3 文字当重复首发；v3 比较段实际把生成速度测量从 1×A100/batch 256 改为 1×4090/batch 64，并明确 AR 组使用 KV cache。不同条件的数值不得合并。 | 重要评价差额线索；[DOI](https://api.datacite.org/dois/10.48550/arxiv.2410.14672) 的 `Submitted v3=2025-01-05T10:51:24Z`、`Updated v3=2025-01-07T01:40:40Z` 与[作者现页](https://haoosz.github.io/BiGR)均未核定修订公告日。 |
| [2402.19047v3](https://arxiv.org/html/2402.19047v3) → [v4](https://arxiv.org/html/2402.19047v4) | 虽称 camera-ready minor edits，anti-symmetric signature 实验的 (v–vi) 从 ReLU 改为 GeLU。段落的模型设定发生变化，但未见新定理；不能在复现时把两个配置混成一样。 | 纠错线索；[DOI](https://api.datacite.org/dois/10.48550/arxiv.2402.19047) 的 `Submitted v4=2025-01-06T14:43:25Z`、`Updated v4=2025-01-07T02:17:40Z` 不等可核日的修订公告。 |
| [2501.00823v1](https://arxiv.org/html/2501.00823v1) → [v2](https://arxiv.org/html/2501.00823v2) | 独立复核确认 v1 §3 和式 (1)–(3) 已有全层共享 E 与层特异 Q/K/V，§4 偏置与 §5 folding 亦未变。v2 明文化设计要求，不是首次加入机制或实证。 | 普通修订，不需恢复该版发布日期，不入候选。 |
| [2308.08747v4](https://arxiv.org/html/2308.08747v4) → [v5](https://arxiv.org/html/2308.08747v5) | 可见文本差异只在版本标签、摘要和引言语句，比较的模型、指标、对照和已写结论没有改变。 | 普通修订，关闭；无需再追当日公告。 |
| [2412.19616v1](https://arxiv.org/html/2412.19616v1) → [v2](https://arxiv.org/html/2412.19616v2) | AAAI 标记、参考文献与附录呈现变化，正文机制与主要实验没有新增结果。不能把旧附录自动写成 v2 内容。 | 未发现足以改变本日采用判断的新证据；不重收此前首次公开结果。 |
| [2307.08941v2](https://arxiv.org/html/2307.08941v2) → [v3](https://arxiv.org/html/2307.08941v3) | 原来为 dense FFN，v3 §§III-A、IV 把 MoE 的路由与专家融合带入命题；不是 ICML 稿原样报送。 | 实质机制扩展，OAI v3 提交 `2025-01-06T05:08:53Z`；需准确修订公告，不按旧 ICML 稿日期或元数据日归档。 |
| [2404.11932v2](https://arxiv.org/html/2404.11932v2) → [v3](https://arxiv.org/html/2404.11932v3) | 正文可见差异是从将来计划改为网站链接已可得，机制、比较与结论未变。 | 普通论文修订；不当技术新事件。GitHub API 403 未拿到 release 记录，也无实际重要实现变更信号，不推断链接当日发布。 |
| [2404.14233v1](https://arxiv.org/html/2404.14233v1) → [v2](https://arxiv.org/html/2404.14233v2) | HSA-DPO 主线仍在；表 1–2 改为分别报告 Gemini 的 Self-Check/UNIHD 以及 MFHaluBench 设置，评价对照口径有实质差额。 | OAI v2 提交 `2025-01-06T13:58:45Z`；未核定新版发布日，待原件确认后只审变更，不能混两版表值。 |
| [2405.16833v1](https://arxiv.org/html/2405.16833v1) → [v2](https://arxiv.org/html/2405.16833v2) | Safe LoRA 对照新增 Gemma/摘要数据情形和 Vaccine 基线（表 7–9），扩展了原来的鲁棒性证据，不把 camera-ready 标签当普通拼写。 | OAI v2 提交 `2025-01-05T21:51:46Z`；未核定公开日。只做防护和评价边界判断，不采用攻击方法。 |
| [2410.18558v1](https://arxiv.org/html/2410.18558v1) → [v2](https://arxiv.org/html/2410.18558v2) | Infinity-MM v1 已有合成语料与 Aquila-VL-2B，v2 不是发布新模型；§4/表 4 的训练设置和对照覆盖有增量，并明确榜单引入的对照与本地评估不完全同源。 | OAI v2 提交 `2025-01-06T12:48:47Z`；未核定公开日，不能用更新当天突破既有机制或迁移榜单评价增量。 |

七项实质修订共享日期障碍，已按具名实例验证版本差异及日期字段，不再把原始 OAI 列表当逐项恢复队列。可接受的原件为带日期及版本的历史公告快照，或能标定该版实质改动首公开日的作者发布；首版 DOI 登记、OAI 当日更新、现行项目页都不是替代证据。

## 续跑停点

- **日期线索**：FrameFusion 的跨日包络；重要修订候选仅在取得上节所列精确原件后才能归属。Towards Sustainable LLM Serving 已找到更早同核心会稿，不再待日期恢复。常规范围之外不进一步枚举版本。
- **具名题摘分流**：原停点 35 个身份经独立抽检调整为 17 个具名 v1 入选、12 个按范围、技术增量或安全边界停止、5 个具体增量跨日、1 个保留停查边界。不从全部命中重启。
- **OAI 已处理批次**：具名 11 个修订差额已筛；当前 4 个未见采用增量，7 个有实质变化但未核定日期。仅若有实际漏项、可核日公告或已采纳结论变化才再开具体事件，不启动一整月的修订恢复。
- **真实按需信号**：Seed ICLR 研讨会征稿在 01-06，不是目标日正式论文批次；已见的 ICLR/AAAI/NeurIPS 标注是版本/发表线索，不自行触发全会议检索。百度 01-07 SDK 的记忆控制参数和私有资源池 API 不对应注册表中的具名代码/协议触发。已审组或当前元数据没有其它明确触发；后续遇到具名相关正式批次、重要版本/协议变化或证据依赖再按当前清单定点增加。
- **独立验收**：原 18 项及新增 17 项完成精确证据、日期和语义复核；Ch63 的 TAPAS 写后通过。已抽验排除、调正两个误排及复核隔离处置，日级完成以日报 §6 为准，不重跑原项。

### 具名题摘续跑：初筛短记

这里记录精确首版题摘的范围与贡献判断。排除项不另追日期；原有候选及独立审阅不重开。

- **表示假设和数据干预**：[2501.02481v1](https://arxiv.org/abs/2501.02481v1) 是深度 RL 中用代理间互学习获取对环境扰动不变的表示；v1 题摘的任务变化检验未建立基础模型表示或当前 VLA 接口的推断（不借用后续版本的题名和表述）。[2501.02683v1](https://arxiv.org/abs/2501.02683v1) 显示向 ELECTRA-small 的 NLI 训练添加对比扰动样本可改善对比集表现；未区分扰动族内拟合与跨来源泛化，不改写当前模型训练或评价选择。
- **局部探针与现有检索设计**：[2501.02688v1](https://arxiv.org/abs/2501.02688v1) 以 LM head 给神经元投影做概念命名并干预测试少数选择性响应；不把变化外推为整个概念或跨家族可移植的解释。[2501.02157v1](https://arxiv.org/abs/2501.02157v1) 给冷启动生成提供用户中心知识图；与稀疏历史对照同时改变可获取信息，不足以判断该知识要采用图结构还是普通检索。[2501.02702v1](https://arxiv.org/abs/2501.02702v1) 为单个建档站点用段落的候选问题倒排替代直接段落检索；题摘给出该站的自动评分收益，没有刻画何种查询/段落错配使这类扩展索引值得增加成本。
- **抽检改判**：[2501.02518v1](https://arxiv.org/html/2501.02518v1) §3 包括裸底座、DoLa 与监督读出及跨任务比较，足以保留迁移不能假定的具体证据；还不能将收益全归跨层轨迹。精确 [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02518) 为 `arxiv.content/findable`，v1 Submitted `2025-01-05T12:15:02Z`、最早公告 `01-07T01:00Z`、registered `01-07T03:33:15Z`，同北京日本窗。进入日报标准审阅。
- **工具、榜单与评估外延**：[2501.03112v1](https://arxiv.org/abs/2501.03112v1) 把样本生成、指标选取和运行封装为 Python 包，未提出新的评估有效性证据。[2501.02654v1](https://arxiv.org/abs/2501.02654v1) §5 有 TTSO++ 和成本表，但实证仍在 encoder 分类、相似度和 NLI；作者未验证 decoder LLM，不能据此改变当前大模型上线鲁棒性协议。[2501.02997v1](https://arxiv.org/abs/2501.02997v1) 题摘的主要增量是针对黑盒服务自动搜寻有害输出；不采用其搜索方法，不继续展开自动化探测，也不把其成功案例当防护有效性证据。
- **视觉模块组合与专用任务**：[2501.01998v1](https://arxiv.org/abs/2501.01998v1) 把深度指导、交叉注意控制和代理评分用于单图空间排布，未给出可迁移的几何约束或评价校准，不能推出带状态的场景一致性。[2501.02487v1](https://arxiv.org/abs/2501.02487v1) 把既有填充输入与两阶段微调延伸到更多编辑/生成任务，题摘是定性成品比较，未隔离格式、初始化与两阶段数据效果。[2501.02962v1](https://arxiv.org/abs/2501.02962v1) 把布局/文案模型和局部文字扩散用于自然场景 OCR 合成，未建立通用生成控制或时序机制。
- **抽检改判**：[2501.02964v1](https://arxiv.org/html/2501.02964v1) 的 Table 2 和附录 Table 10 分别提供训练／三轮推理与提问监督的切片，有明确系统评价增量。按 [精确 DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02964)，`arxiv.content`/`findable`；v1 Submitted `2025-01-06T12:16:56Z`、最早公告 `01-07T01:00Z`、registered `01-07T03:44:09Z`，整个区间在北京时间 01-07。v2 提交 `01-07T02:55:15Z`、按日程最早是下一批，不入本日。保留为标准审阅，不把增加训练或多轮的开销当配平。
- **题摘与实证边界**：[2501.02138v1 §§II-B–II-C](https://arxiv.org/html/2501.02138v1#S2) 只有一个算法题展示加入开发者测试后生成代码通过隐藏测试；真实输入上的运行时验证、函数间契约与性能校验均为未来工作。可作「要测试」的例子，尚不足以改变现有执行/验证方案。
- **范围保留**：`2501.02669v1` 的普通题录和题摘可见身份不足以排除指定停查范围；不取结论、不打开进一步的正文、镜像或替代入口。除非用户明确变更范围，或已有去重题录能确认与指定范围不相交，不重开。

### 具名题摘：跨日日期保留

五项题摘有具体主线信号，核对 arXiv 精确 v1 与 DOI JSON 后，`client=arxiv.content`、`findable`、身份与 v1 Submitted 一致；下列原字段区间却跨北京时间日，依同一公告/发号规则不能认作 01-07。没有据此深入或评分。只应在取得带 ID/精确版本的历史公告或可定日的同核心作者公开正文时定点重开。

| v1／DOI 字段 | Submitted(v1) UTC | registered UTC | 最早公告 UTC／信号 |
| --- | --- | --- | --- |
| [2501.01973](https://arxiv.org/abs/2501.01973v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.01973) | 2024-12-28T02:28:19Z | 01-07T03:19:44.000Z | 2024-12-31T01:00:00Z；把评价器对肤色的分类误差和生成模型的表征/对齐差异分开 |
| [2501.02009](https://arxiv.org/abs/2501.02009v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02009) | 01-02T11:56:59Z | 01-07T03:20:40.000Z | 01-03T01:00:00Z；跨模型概念表征的线性对齐，不采用行为操控细节 |
| [2501.02018](https://arxiv.org/abs/2501.02018v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02018) | 01-02T15:15:38Z | 01-07T03:20:53.000Z | 01-03T01:00:00Z；生成过程中加防护时需同时测安全、普通回答与性能 |
| [2501.02020](https://arxiv.org/abs/2501.02020v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02020) | 01-02T16:45:05Z | 01-07T03:20:56.000Z | 01-03T01:00:00Z；由独立 token 置信度改为实体、句间矛盾共同校准 |
| [2501.02029](https://arxiv.org/abs/2501.02029v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02029) | 01-03T07:01:15Z | 01-07T03:21:09.000Z | 01-06T01:00:00Z；首 token 的防护检测信号，不采用攻击或削弱防护细节 |

### 具名题摘：入选的首版公告界

新增候选均由精确 v1 题录与对应 DOI JSON 核对 ID、出版者 arXiv、登记客户端 `arxiv.content`、`findable`、唯一 `Submitted(v1)` 及 `registered`，用同一工具复算。共同最早公告界为 2025-01-07T01:00:00Z（美东 01-06 20:00）；以下 `registered` 是公告最晚界，不是实测公告时间。两界整个区间均落在北京时间 01-07；当前题录未见会改变处置的撤回或早稿线索，组合仍只证明该版 arXiv 公告日。UTC 日期表内均为 2025 年。

| v1／DOI 原件 | Submitted(v1) UTC | registered UTC | arXiv 公告日（北京时间） |
| --- | --- | --- | --- |
| [2501.02086v1](https://arxiv.org/abs/2501.02086v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02086) | 01-03T20:19:14Z | 01-07T03:22:40.000Z | 01-07 |
| [2501.02152v1](https://arxiv.org/abs/2501.02152v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02152) | 01-04T00:58:06Z | 01-07T03:24:15.000Z | 01-07 |
| [2501.02211v1](https://arxiv.org/abs/2501.02211v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02211) | 01-04T06:51:49Z | 01-07T03:25:44.000Z | 01-07 |
| [2501.02295v1](https://arxiv.org/abs/2501.02295v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02295) | 01-04T14:08:52Z | 01-07T03:27:49.000Z | 01-07 |
| [2501.02535v1](https://arxiv.org/abs/2501.02535v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02535) | 01-05T13:32:13Z | 01-07T03:33:40.000Z | 01-07 |
| [2501.02547v1](https://arxiv.org/abs/2501.02547v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02547) | 01-05T13:56:51Z | 01-07T03:33:58.000Z | 01-07 |
| [2501.02629v1](https://arxiv.org/abs/2501.02629v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02629) | 01-05T19:06:03Z | 01-07T03:35:58.000Z | 01-07 |
| [2501.02690v1](https://arxiv.org/abs/2501.02690v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02690) | 01-05T23:55:33Z | 01-07T03:37:26.000Z | 01-07 |
| [2501.02699v1](https://arxiv.org/abs/2501.02699v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02699) | 01-06T00:39:31Z | 01-07T03:37:39.000Z | 01-07 |
| [2501.02741v1](https://arxiv.org/abs/2501.02741v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02741) | 01-06T03:19:15Z | 01-07T03:38:43.000Z | 01-07 |
| [2501.02795v1](https://arxiv.org/abs/2501.02795v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02795) | 01-06T06:29:55Z | 01-07T03:40:02.000Z | 01-07 |
| [2501.02885v1](https://arxiv.org/abs/2501.02885v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.02885) | 01-06T09:55:55Z | 01-07T03:42:14.000Z | 01-07 |
| [2501.03012v1](https://arxiv.org/abs/2501.03012v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.03012) | 01-06T13:37:13Z | 01-07T03:45:20.000Z | 01-07 |
| [2501.03059v1](https://arxiv.org/abs/2501.03059v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.03059) | 01-06T14:49:26Z | 01-07T03:46:28.000Z | 01-07 |
| [2501.03225v1](https://arxiv.org/abs/2501.03225v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.03225) | 01-06T18:57:31Z | 01-07T03:50:35.000Z | 01-07 |
