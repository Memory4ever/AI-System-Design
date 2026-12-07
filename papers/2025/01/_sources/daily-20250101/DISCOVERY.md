# 2025-01-01 Daily：来源和筛选停点

核查时间：2026-12-02 09:27–09:42（北京时间）；窗口仅 2024-12-31（北京时间）。

## arXiv：公告、登记与精确版本

- [当时有效的官方日程](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)列美东 2024-12-25、26、31、2025-01-01 为假期；美东 12-30 20:00 是普通公告档（北京时间 12-31 09:00、UTC 12-31 01:00）。前一个周日档 cutoff 是美东 12-27 14:00；不是周日提交就在周日公告。日程不证明单篇已公开。官方 [2024-12 博客月检索](https://blog.arxiv.org/wp-json/wp/v2/posts?after=2024-12-01T00:00:00&before=2025-01-01T00:00:00)只返回 12-17 隐私更新，未取得目标批次公告。
- [cs.CL 2024-12 月目录](https://arxiv.org/list/cs.CL/2024-12?skip=0&show=25)实取第 1–25 项，报 1,626 项；是当月题名索引，不含历史日 New/Replacements 列表，未逐项展开。arXiv OAI [UTC 12-31、set=cs](https://arxiv.org/oai2?verb=ListRecords&from=2024-12-31&until=2024-12-31&metadataPrefix=arXivRaw&set=cs)有 688 条，无续页，是今日可见的最后变更数据，有旧稿、元数据维护与当日更新。限 12 分类、模型/系统/多模态/Agent 主题后 92 条多版本线索；不是 92 个需读差异的队列，仅查实际纠错、撤回及重要设计变化。后续修订会覆盖旧 datestamp。
- [HF Papers 日期补线索](https://huggingface.co/api/daily_papers?date=2024-12-31)有命中，取得 Certaindex、Overthinking 等身份及较少见标题；接口字段 `publishedAt` 不是 arXiv 公告日。基础 DOI 日期查询全学科 1,403 条，仅证明登记索引非空；加类别、不加主题时 488 条，均不作为论文公告或项目候选计数。

在 [DataCite REST](https://api.datacite.org/dois)上执行 `page[size]=1000`。共同限制如下，类别采用时回核 arXiv 原始分类（索引可匹配近似 subject）：

```text
prefix:10.48550 AND registered:[2024-12-30T16:00:00Z TO 2024-12-31T15:59:59Z] AND subjects.subject:("Computation and Language" OR "Machine Learning" OR "Distributed, Parallel, and Cluster Computing" OR "Artificial Intelligence" OR "Computer Vision and Pattern Recognition" OR "Robotics" OR "Hardware Architecture" OR "Programming Languages" OR "Operating Systems" OR "Performance" OR "Information Retrieval" OR "Multiagent Systems")
```

对共同查询加 `AND titles.title:(<主题>)`。4 组 181 命中，按 DOI 归并为 145 个**登记线索**；不全部转成逐条初筛或审阅队列。

| 主题 | OR 同义表达 | 命中数 | 停止位置 |
| --- | --- | --- | --- |
| 模型 | `"language model" OR "language models" OR "foundation model" OR "foundation models" OR LLM OR LLMs OR "scaling law" OR "test time" OR "tokenizer" OR "mixture of experts" OR "context window" OR "transformer"` | 85 | 1/1 |
| 多模态 | `"multimodal" OR "vision-language" OR "world model" OR "world models" OR "diffusion model" OR "diffusion models" OR "image generation" OR "video generation" OR "flow matching" OR "vision-language-action" OR "robot policy"` | 43 | 1/1 |
| 系统 | `"GPU" OR "kernel" OR "distributed training" OR "fault tolerance" OR "collective" OR "model serving" OR "prefill" OR "speculative decoding" OR "quantization" OR "inference scheduling" OR "throughput" OR "large scale training" OR "low precision" OR "model deployment" OR "LLM inference" OR "efficient inference"` | 8 | 1/1 |
| Agent／偏好 | `"agent" OR "agents" OR "agentic" OR "tool calling" OR "retrieval augmented" OR "RAG" OR "memory" OR "reasoning" OR "preference optimization" OR "instruction tuning" OR "alignment"` | 45 | 1/1 |

具体日期以 arXiv 唯一 v1 身份与 [DataCite 日期定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)联算。首十条均见 `arxiv.content`、publisher `arXiv`、`findable`，脚本 `scripts/arxiv_publication_date.py --arxiv-id <ID> -` 验得公告下界 2024-12-31T01:00:00Z；登记时刻为最晚界，整个区间在 12-31 北京时间内。后四条更早提交，`cross_bjt_dates`，不得据集中登记或当月 IDs 强推为本窗；只对贡献仍符合的家族寻其具名公告/作者原件。

| 精确身份 | Submitted v1 (UTC) | 同一 DOI registered (UTC) | 处置 |
| --- | --- | --- | --- |
| [2412.20501v1](https://arxiv.org/abs/2412.20501v1) | 2024-12-29T15:37:37Z | [2024-12-31T03:40:14.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.20501) | TokenRing |
| [2412.20993v1](https://arxiv.org/abs/2412.20993v1) | 2024-12-30T14:57:53Z | [2024-12-31T03:52:43.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.20993) | Certaindex（v1 标题不同于当前版） |
| [2412.21124v1](https://arxiv.org/abs/2412.21124v1) | 2024-12-30T17:55:28Z | [2024-12-31T03:56:00.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.21124) | Adaptive Batch Size |
| [2412.21023v1](https://arxiv.org/abs/2412.21023v1) | 2024-12-30T15:46:53Z | [2024-12-31T03:53:28.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.21023) | EdgeRAG |
| [2412.21139v1](https://arxiv.org/abs/2412.21139v1) | 2024-12-30T18:15:39Z | [2024-12-31T03:56:24.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.21139) | SWE-Gym（更早正文未排除，不入表） |
| [2412.20322v1](https://arxiv.org/abs/2412.20322v1) | 2024-12-29T02:20:33Z | [2024-12-31T03:35:26.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.20322) | GreenLLM |
| [2412.20166v1](https://arxiv.org/abs/2412.20166v1) | 2024-12-28T14:38:16Z | [2024-12-31T03:31:35.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.20166) | LoL-PIM（当前 DataCite 为后续 PIMphony 标题） |
| [2412.21187v1](https://arxiv.org/abs/2412.21187v1) | 2024-12-30T18:55:12Z | [2024-12-31T03:57:37.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.21187) | Overthinking |
| [2412.19925v1](https://arxiv.org/abs/2412.19925v1) | 2024-12-27T21:19:01Z | [2024-12-31T03:22:19.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.19925) | HADES（v1 PDF 已读原始验证与端到端未实现的反侧） |
| [2412.20299v1](https://arxiv.org/abs/2412.20299v1) | 2024-12-28T23:30:47Z | [2024-12-31T03:34:49.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.20299) | GDPO |
| [2412.19829v1](https://arxiv.org/abs/2412.19829v1) | 2024-12-19T14:50:11Z | [2024-12-31T03:19:50.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.19829) | GFormer（跨日） |
| [2412.19821v1](https://arxiv.org/abs/2412.19821v1) | 2024-12-15T22:18:20Z | [2024-12-31T03:19:38.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.19821) | NxFP（跨日） |
| [2412.19820v1](https://arxiv.org/abs/2412.19820v1) | 2024-12-15T12:28:13Z | [2024-12-31T03:19:36.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.19820) | GaLore+（跨日） |
| [2412.19806v1](https://arxiv.org/abs/2412.19806v1) | 2024-10-08T08:39:04Z | [2024-12-31T03:19:16.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.19806) | Vitron（跨日） |

后续定点补到 17 项 v1：同样确认 DOI 登记来源、v1 身份和最早公告 UTC 12-31 01:00，定窗依据及具体正文见下与日报。

| 精确身份 | Submitted v1 (UTC) | 同一 DOI registered (UTC) | 可限定公告日 (BJT) |
| --- | --- | --- | --- |
| [2412.20070v1](https://arxiv.org/abs/2412.20070v1) | 2024-12-28T07:50:00Z | [2024-12-31T03:29:07.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.20070) | 2024-12-31 |
| [2412.20422v1](https://arxiv.org/abs/2412.20422v1) | 2024-12-29T10:12:01Z | [2024-12-31T03:37:55.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.20422) | 2024-12-31 |
| [2412.20451v1](https://arxiv.org/abs/2412.20451v1) | 2024-12-29T12:24:31Z | [2024-12-31T03:38:58.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.20451) | 2024-12-31 |
| [2412.21037v1](https://arxiv.org/abs/2412.21037v1) | 2024-12-30T16:02:44Z | [2024-12-31T03:53:50.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.21037) | 2024-12-31 |
| [2412.21044v1](https://arxiv.org/abs/2412.21044v1) | 2024-12-30T16:06:31Z | [2024-12-31T03:54:00.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.21044) | 2024-12-31 |
| [2412.21059v1](https://arxiv.org/abs/2412.21059v1) | 2024-12-30T16:24:09Z | [2024-12-31T03:54:23.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.21059) | 2024-12-31 |
| [2412.21117v1](https://arxiv.org/abs/2412.21117v1) | 2024-12-30T17:44:23Z | [2024-12-31T03:55:50.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.21117) | 2024-12-31 |
| [2412.20105v1](https://arxiv.org/abs/2412.20105v1) | 2024-12-28T10:17:29Z | [2024-12-31T03:30:02.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.20105) | 2024-12-31 |
| [2412.20185v1](https://arxiv.org/abs/2412.20185v1) | 2024-12-28T15:51:02Z | [2024-12-31T03:32:03.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.20185) | 2024-12-31 |
| [2412.20215v1](https://arxiv.org/abs/2412.20215v1) | 2024-12-28T16:58:31Z | [2024-12-31T03:32:47.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.20215) | 2024-12-31 |
| [2412.20386v1](https://arxiv.org/abs/2412.20386v1) | 2024-12-29T07:21:33Z | [2024-12-31T03:37:02.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.20386) | 2024-12-31 |
| [2412.20622v1](https://arxiv.org/abs/2412.20622v1) | 2024-12-29T23:56:01Z | [2024-12-31T03:43:15.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.20622) | 2024-12-31 |
| [2412.20834v1](https://arxiv.org/abs/2412.20834v1) | 2024-12-30T09:58:31Z | [2024-12-31T03:48:44.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.20834) | 2024-12-31 |
| [2412.20895v1](https://arxiv.org/abs/2412.20895v1) | 2024-12-30T12:06:27Z | [2024-12-31T03:50:16.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.20895) | 2024-12-31 |
| [2412.21033v1](https://arxiv.org/abs/2412.21033v1) | 2024-12-30T15:58:41Z | [2024-12-31T03:53:45.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.21033) | 2024-12-31 |
| [2412.21036v1](https://arxiv.org/abs/2412.21036v1) | 2024-12-30T16:01:43Z | [2024-12-31T03:53:49.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.21036) | 2024-12-31 |
| [2412.21199v1](https://arxiv.org/abs/2412.21199v1) | 2024-12-30T18:58:58Z | [2024-12-31T03:57:54.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.21199) | 2024-12-31 |

第二批有界目录查漏后新增 7 项候选，登记方、状态和日期约束同上：

| 精确身份 | Submitted v1 (UTC) | 同一 DOI registered (UTC) | 可限定公告日 (BJT) |
| --- | --- | --- | --- |
| [2412.20104v1](https://arxiv.org/abs/2412.20104v1) | 2024-12-28T10:12:12Z | [2024-12-31T03:30:00.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.20104) | 2024-12-31 |
| [2412.20487v1](https://arxiv.org/abs/2412.20487v1) | 2024-12-29T15:02:50Z | [2024-12-31T03:39:53.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.20487) | 2024-12-31 |
| [2412.20662v1](https://arxiv.org/abs/2412.20662v1) | 2024-12-30T02:40:19Z | [2024-12-31T03:44:15.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.20662) | 2024-12-31 |
| [2412.21102v1](https://arxiv.org/abs/2412.21102v1) | 2024-12-30T17:25:58Z | [2024-12-31T03:55:27.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.21102) | 2024-12-31 |
| [2412.21200v1](https://arxiv.org/abs/2412.21200v1) | 2024-12-30T18:59:06Z | [2024-12-31T03:57:56.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.21200) | 2024-12-31 |
| [2412.20996v1](https://arxiv.org/abs/2412.20996v1) | 2024-12-30T15:01:48Z | [2024-12-31T03:52:48.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.20996) | 2024-12-31 |
| [2412.20034v1](https://arxiv.org/abs/2412.20034v1) | 2024-12-28T05:47:40Z | [2024-12-31T03:28:13.000Z](https://api.datacite.org/dois/10.48550/arxiv.2412.20034) | 2024-12-31 |

### 官方目录的有界题名补检

目录 `/list/<category>/2024-12?skip=0&show=25` 探到分类总数，随后取 `show=500` 的最后一页，仅把 ID 约在 .19806 之后的项目主题题名用于发现，不给单篇强造日期。新条目与交叉索引不严格按 ID 单序，尾页可能漏同日新稿；这不是公告恢复，不替代日期联算。记录实际停止点：cs.CL 1501–1626；cs.LG 总 3299、末页当前未取回；cs.DC 1–240；cs.AI 3001–3059；cs.CV 3001–3161；cs.RO 501–665；cs.AR 1–109；cs.PL 1–71；cs.OS 1–11；cs.PF 1–45；cs.IR 1–318；cs.MA 1–104。小类返回整月后只取尾段的主题题名作查漏，未通读该月摘要。先前 `show=1` 及未对齐页偏移返回 HTTP 400，不从失败推断条目为空。

## 版本、排除与恢复

- [2404.00234v2](https://arxiv.org/abs/2404.00234)：OAI 12-31 查漏出现撤回；官方 v2 提交 Mon, 30 Dec 2024 05:52:33 UTC，历史标 withdrawn，Comments 明确涉及 Tables 1/5 实验。排除此版及对所涉实验的依赖；Books 无该 ID/标题。OAI datestamp 不作为实际公告时刻。
- [2412.19994](https://arxiv.org/abs/2412.19994v1) 是化学领域综述，超出阶段主线；[2412.20138](https://arxiv.org/abs/2412.20138v1) 的角色组织/记忆/辩论面向金融交易，不用角色数给一般协调机制加分；[2412.20367](https://arxiv.org/abs/2412.20367v1) 是代码 RL 的整合概述，未提出具体可改系统选择的额外证据。明确排除的项不再为其追日。[2412.20070](https://arxiv.org/abs/2412.20070v1) 经准入校准和正文，改为只收“按成分交叉控制迁移”的可移植评价设计，不收医学指标结论。
- SWE-Gym 的 [12-27作者快照](https://github.com/SWE-Gym/SWE-Gym/blob/e7580c5ecb8006f890b711db677c5ebb00b59db7/README.md)提交 2024-12-27T06:26:50Z，绑定今日可取的 assets/paper.pdf；[作者发表页](https://xwang.dev/publications/)指向 X status 1871249410128322856（直接访问 403，ID 内含 2024-12-23T17:40:00.164Z，不能推出当时公开正文内容）。[数据仓提交史](https://huggingface.co/api/datasets/SWE-Gym/SWE-Gym/commits/main)有 12-09 上传及 12-23 更新；工件早不自动等于正文早。以上是具体更早线索，不写确定日期或本窗首发。
- SWE-Gym 继续核查：[12-23 PR #1](https://github.com/SWE-Gym/SWE-Gym/pull/1) 的公开合并原件能把代码活动定在 12-23，但 `18f61d5` 快照中 `assets/paper.pdf` 为 404，不证明该日公开论文。Web 事件汇总只支持仓库在 12-13 后有公开活动；12-23 17 UTC 与 12-27 06 UTC 的 GH Archive 小时 gzip 直接请求均超时、内容不完整，未从无命中推出无事件。若之后恢复带同核心原稿链接的作者帖、历史 GitHub 公开事件＋对应 PDF tree，或带理据的作者首发档，可定点界定更早日；不再用历史推荐日替代。
- 月尾有界初筛收录 2412.20104/20487/20662/21102/21200 及主题补线索 2412.20996/20034。明确不增量的项：2412.20429 的 Maha 仿真可行性未提供使跨模态理解/控制架构改选的受控机制；2412.20221 的 TTL 更新策略未在题摘表明模型、检索增量位置或服务语义贡献；2412.20848 是通用忆阻器神经计算 thesis，摘要未给与当前模型/训练/推理执行约束直接的具体依赖。2412.20846 检查到 §3.3 把 top-k token 和真值共有任意三连字符就算命中；仅增加宽松表面命中无法辨别可用知识与字符串匹配，更换表述/纠错的局部 QA 差值不能支撑原拟“模型已存储但未表达知识”，没有达到该贡献门槛。未为已排除项追日期。
- [Slow Perception 发布记录](https://github.com/Ucas-HaoranWei/Slow-Perception#release)标明 2024-12-24 已发布同核心稿，之后补附录再上 arXiv；12-31 不能列作首发。没有在本次发现的公告材料中识别出有确定差异的新技术事件；以 12-24 记录作归属线索。
- 代表性修订差额： [2408.09503v2](https://arxiv.org/html/2408.09503v2)对 v1 新增 §4.1 Pythia 不同大小模糊复制剔除干预（Fig.5），并增加 §4.2/Tab.1 数学 CoT 切片；v1 App.E.1 已有 CoT 剔除，不将整项机制当新增。[2412.12544v2](https://arxiv.org/html/2412.12544v2) Eq.5 探索项由整个商开方改为只给分子开方，并增实验扩展宽度/采样参数、细化 Fig.3 caption；实现是否随公式改动未核。两者的 v2 提交在 12-28 UTC、可见 OAI 最后更新日是 12-31 UTC；日期级字段无时分秒，跨两个北京时间日的更新范围不能冒充确切公告日。候选待公告日界，无 Books 采用。相比之下，[2410.24159v2](https://arxiv.org/html/2410.24159v2)对照 v1 的方法、实验结构与图表，正文差异为目标名/归因补注与小模型外推限制，没有新模型机制或新控制实验，不重收普通修订。
- 以上是主题、日期和实质变化门约束下的作者侧停点，不表示 92 个多版本条目的历史公告都能恢复。定点补查 API 与目录无法填满历史 New/Replacements 缺口，保留已识别具名原件问题和复核/Books，暂不做全学科或整月扩大遍历。

## 机构和限制

见[日报 §2](../../01/README.md#2-来源覆盖)的实际入口、前后窗口和缺口。补检以目标日及前后一天的域名＋模型/推理/Agent 查询定位原件；搜索、推荐不替代公告。智谱 [外部托管文本](https://developer.volcengine.com/articles/7455586738803572774)只见扩展 RL 名称、榜单与个案，未见能改变系统选择的机制或可比预算；不以第三方日期压过官方日期分歧。腾讯混元及 Google/OpenReview 特定家族遵守用户停查：未访问亦未从替代件恢复。

- Seed [首方年筛接口](https://seed.bytedance.com/api/get_article_list_v2)：请求头 `x-tt-locale: US`；`article_type=1` 论文、`2` 博客；`publish_year=2024` 按 `order_desc=true`，`2025` 按 `false`；`page_token=0&count=20`。两年分别在第 1 页到达近窗边界；论文距窗最近是 2024-12-19（FlowAR/Parallelized Visual Generation）和 2025-01-14（Diffusion Adversarial Post-Training）；博客 2024-12-12 和 2025-01-06。返回后续 `next_page_token=20`，排序向窗外远离停止。日期由官网 epoch ms 转北京时间，用于目录，不追为文章全球首发。
- 百度千帆 12-31 记录单项查询接受版本选择参数；新增的是运维查询契约，不披露为何支持、默认迁移语义与新部署机制，作有界排除。全文行上下文确认 01-02 SDK 的部署字段不是 12-31 发售；促销截止是第三种独立事件。
