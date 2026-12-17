# 2023-08-04 Daily：来源发现停点

本窗为北京时间 2023-08-03 全天，对应 UTC `[2023-08-02T16:00:00Z, 2023-08-03T16:00:00Z)`。只处理本日；不访问混元，不用 Catchup。

## 同期 arXiv 原件

实际使用 [Wayback CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20230803000000&to=20230803155959&output=json&filter=statuscode:200&collapse=digest&limit=8) 限定 CS new 路径，从八个索引样本中取两份回放正文。[UTC 00:28:25](https://web.archive.org/web/20230803002825id_/https://arxiv.org/list/cs/new) 顶部仍显示 08-02，三段共 516 项；[UTC 01:46:10](https://web.archive.org/web/20230803014610id_/https://arxiv.org/list/cs/new) 顶部显示 08-03，三段共 409 项（第 1–225、226–250、251–409）。这些是宽榜原始序号，不是研究候选数。

[同期官方日历](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)中，美东周三 20:00 对应本窗北京周四 08:00；若按周四 20:00，则已是下一个北京自然日。同一捕获 UTC 日期不能替代条目公告，新旧榜页表头不能与其抓取钟互换。恢复时先定点核同期邮件或明确发布事件：分栏标题、实际公开证据、名义日程之间若不一致，以具名原件联合限界；不凭快照日期、提交时钟或 DOI 单独将现有候选重分配。

## 首批待独立校准

### Qwen-7B 发布工件

- [08-03 固定源码树](https://github.com/QwenLM/Qwen/tree/71ad2822e0e434cc71aef88e6f76bef8672d06e9)的 News、Quickstart、License、technical memo 支持独立 base/chat 两种制品、两个分发渠道及分别调用。版本提交字段是 `2023-08-03T15:48:58Z`；这是冻结点，不是首发钟。官方 [Blog](https://qwenlm.github.io/blog/qwen/)及 [News 历史](https://github.com/QwenLM/Qwen#news-and-updates)均标 08-03。未用 Blog 的后续合订内容推定首发实现。
- HF 基座 [权重提交](https://huggingface.co/Qwen/Qwen-7B/commit/e101d0b02e239b8d3b115dc0af9a0a842539a774)及 [资源树](https://huggingface.co/Qwen/Qwen-7B/tree/580a1830b4337b6b7a4736b0809900600982449a)分别有 `03:36:39Z` 和 `05:16:13Z` 的 Git 时间；Git 不等于公众可访问时刻。当天用户报告访问问题、[维护者回复](https://github.com/QwenLM/Qwen/issues/3#issuecomment-1663476306)于 `07:59:56Z` 确认已开放。未重放下载或核权重哈希。之前记录的许可证固定点 `8e68b4c...` 是 08-05 的提交，不能拿该提交日当许可发行日；已换用 08-03 GitHub 版及上述 HF 基座资源树的 LICENSE 作当期核对。
- [HF Chat main 提交 API](https://huggingface.co/api/models/Qwen/Qwen-7B-Chat/commits/main?limit=100)返回 36 条，尾端 `3ef28b8...` 为 09-24；不把这个可见历史起点当首发日，也不认证 HF 当日 Chat 工件字节或跨平台一致性。
- 后续在[作者 ModelScope Chat 仓](https://modelscope.cn/models/Qwen/Qwen-7B-Chat/files?revision=v1.0.0)用公开 Git tag `v1.0.0` 定点取树，tag 对象 `97e8226422f18ae97c89e2ecb2b77cb6d732b71b` 的 tagger 时间为 `2023-08-03T05:58:20Z`，被指向提交 `4f1dc2eec40dbf9b4652db44b1f9f31857d49a5d` 的 author/committer 同为 `05:49:21Z`。该树的 `configuration.json` 指定 `chat` 任务及 `qwen-chat` pipeline，`config.json` 为 `QWenForTextGeneration`、`seq_length=2048`，`generation_config.json` 为 `chat_format=chatml`、`max_new_tokens=512`。LFS 指针为 15442733145 字节，OID `sha256:c52355c65942ef1c18f8ac9e9f078116aa62912bf146bc16b34ed9bb546f044f`；这是指针，不是下载后验证的二进制。保留 tag 时间与公共分发证据的区分，不认证两平台字节相等。此条消解前款所述 Chat 树缺口。
- [作者 08-03 说明](https://github.com/QwenLM/Qwen/issues/8#issuecomment-1663740868)收回泛化的 tokenizer 安全措辞，只说明 ChatML 特殊标记处理边界；不授注入防护、越权隔离或实际攻击/修复结论，不另计权重事件。独立复核须覆盖该纠错信号。
- [Qwen Technical Report v1](https://arxiv.org/abs/2309.16609v1)是另一事件：提交 `2023-09-28T17:07:49Z`，[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.16609)登记 `2023-09-29T01:40:39.000Z`，最早界为 `2023-09-29T00:00:00Z`，二界均为北京 09-29。该字段只回答 arXiv 公告日，本日不纳入这个后续报告。

## 具名 v1 公告日

2026-12-16 09:50–09:54 +08:00 复取两版原件至闭合 HTML。00:28Z 回放首次请求超时且正文不全，较长时限重试成功，New #1–276、Cross #277–319、Replacement #320–516；01:46Z 回放 New #1–225、Cross #226–250、Replacement #251–409，最后 #409 后有页尾，无下一页。后者顶栏写收件 `Tue 1 Aug` 到 `Wed 2 Aug`，清单表头写 `Thu, 3 Aug 23`；不能把表头当成美东周四 20:00。两份记录是相邻实际榜单，不是同一批条目有两个日期。

用同期官方日程（本页上链的固定 commit，已打开；08-02/03 不在同期假日表）和发号规则、[DataCite 字段定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)核算。对下表同一 ID，arXiv 确版 history 和 DOI 的唯一 `Submitted/v1` 相符，登记方 `arxiv.content`、publisher `arXiv`、state `findable`。按 EDT 14:00 截止，列中各件名义最早界为美东 08-02 20:00，即 `2023-08-03T00:00:00Z`；最晚界取精确 DOI 的 `registered`，不是 `created`。全区间落在北京 08-03；不声称得到了公告的真实时刻或全球首公开。

| 榜中位置 / 确版 | v1 提交 UTC | DOI 原件的 registered UTC |
| --- | --- | --- |
| #39 [CASSINI](https://arxiv.org/abs/2308.00852v1) | 2023-08-01T21:34:45Z | [2023-08-03T01:03:27.000Z](https://api.datacite.org/dois/10.48550/arXiv.2308.00852) |
| #56 [ImageBrush](https://arxiv.org/abs/2308.00906v1) | 2023-08-02T01:57:11Z | [2023-08-03T01:04:43.000Z](https://api.datacite.org/dois/10.48550/arXiv.2308.00906) |
| #79 [Soft MoE](https://arxiv.org/abs/2308.00951v1) | 2023-08-02T05:20:55Z | [2023-08-03T01:05:48.000Z](https://api.datacite.org/dois/10.48550/arXiv.2308.00951) |
| #116 [DToP](https://arxiv.org/abs/2308.01045v1) | 2023-08-02T09:40:02Z | [2023-08-03T01:08:03.000Z](https://api.datacite.org/dois/10.48550/arXiv.2308.01045) |
| #159 [Markup-to-Image Diffusion](https://arxiv.org/abs/2308.01147v1) | 2023-08-02T13:43:03Z | [2023-08-03T01:10:24.000Z](https://api.datacite.org/dois/10.48550/arXiv.2308.01147) |
| #161 [Arithmetic with Language Models](https://arxiv.org/abs/2308.01154v1) | 2023-08-02T13:58:37Z | [2023-08-03T01:10:34.000Z](https://api.datacite.org/dois/10.48550/arXiv.2308.01154) |
| #189 [Multilingual Language Models](https://arxiv.org/abs/2308.01223v1) | 2023-08-02T15:29:22Z | [2023-08-03T01:12:10.000Z](https://api.datacite.org/dois/10.48550/arXiv.2308.01223) |
| #194 [Code Comprehension and Generation](https://arxiv.org/abs/2308.01240v1) | 2023-08-02T15:54:22Z | [2023-08-03T01:12:34.000Z](https://api.datacite.org/dois/10.48550/arXiv.2308.01240) |
| #203 [XSTest](https://arxiv.org/abs/2308.01263v1) | 2023-08-02T16:30:40Z | [2023-08-03T01:13:06.000Z](https://api.datacite.org/dois/10.48550/arXiv.2308.01263) |
| #213 [Flows](https://arxiv.org/abs/2308.01285v1) | 2023-08-02T17:14:22Z | [2023-08-03T01:13:37.000Z](https://api.datacite.org/dois/10.48550/arXiv.2308.01285) |
| #224 [Patch-DM](https://arxiv.org/abs/2308.01316v1) | 2023-08-02T17:58:01Z | [2023-08-03T01:14:20.000Z](https://api.datacite.org/dois/10.48550/arXiv.2308.01316) |

可将所链 DOI JSON 原样输入 `python3 scripts/arxiv_publication_date.py - --arxiv-id <ID>` 复算。对照样本：早榜的 [MetaGPT v1](https://arxiv.org/abs/2308.00352v1)据[准确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2308.00352)约束在北京 08-02，不把 v2 当 v1；后榜 #1 [2308.00703](https://arxiv.org/abs/2308.00703v1)从 06-29 提交到 [08-03 登记](https://api.datacite.org/dois/10.48550/arXiv.2308.00703)的区间跨日，工具返回 `cross_bjt_dates`，不能照搬主窗。它做通用科研实验环境的打包，不解决模型评估/训练系统的专门约束，未为该排除再追日期。

CASSINI、ImageBrush、DToP、Arithmetic、Multilingual、XSTest、Patch-DM 已在 08-05 候选表，按用户授权保留原位，只记录区别。早期稿件、XSTest 的仓库发布范围与后续修订仍是独立问题；不因为 v1 公告限定而改变任何已存候选。反过来，#79/#213 在 08-05 既有候选表未出现，已在本日记录。Flows 的[框架仓](https://api.github.com/repos/epfl-dlab/aiflows)和[实验仓](https://api.github.com/repos/epfl-dlab/cc_flows)的创建时间在 UTC 08-02 23:30/23:33，即同一北京日；创建字段本身不证明当时已公开。

## 本窗主题与继续点

- 实际在 409 条宽榜上做标题检索辅助发现，覆盖 tokenizer/LLM/Agent、MoE/优化、图像扩散/多模态、训练系统/GPU/分布式、量化、推理与检索评测等术语；三段均读取到末序号。宽榜数字不是候选池。本轮打开 #79/#213 确版，核 #39/#56/#116/#161/#189/#203/#224 的身份与公告，未为重复项重审正文。
- **New：** #4 [VeriGen v1](https://arxiv.org/html/2308.00708v1) §§3–6 对照了补充 Verilog 测试集及语料配比，和[已公开早稿](https://arxiv.org/abs/2212.11140)共享专域语料 SFT、语法/功能分判；新增对照限 HDL 评价场景，未证实新的通用训练与评估机制，暂不另列。原榜 overlap 注仅是对照线索，不据此裁定不端。#51 [Tango v1](https://arxiv.org/html/2308.00890v1) §§2–3 有实质 GPU 设计，但低位稀疏 kernel 与随机舍入策略绑定 GNN 图传播算子和数据流，本次未找到足以修改 LLM kernel/训练精度选择的比较，按项目范围排除，并非「没有工程贡献」。#159 与 #194 已按确版列入日报；不把各自局部对照当新通用配方。
- #77 [Compositional Questions v1](https://arxiv.org/abs/2308.00946v1)：唯一提交 `2023-08-02T05:00:12Z`，[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2308.00946)登记 `2023-08-03T01:05:41.000Z`，具名 v1 公告在北京 08-03，未解除[同机制匿名稿的公共时刻问题](../../05/README.md#5-缺口与下一步)。仅继续核 [OpenReview TMLR 原论坛](https://openreview.net/forum?id=d4Vr6E0jjm)的阅读权限生效时间或预先公开快照，不能把此日公告代作更早/更晚正文验证，不作本窗候选。
- **Cross** #244 仍须查主类与通用证据，不能根据交叉露出定首发。**Replacement** 见下，不将 New 的 DOI 推断移用于修订。补各指定主题中未被 CS 榜覆盖的相关主类入口。除已明确排除者外，不宣布某段无遗漏。
- 代表性排除待独立抽检：[Google Research 08-03 Multimodal medical AI](https://research.google/blog/multimodal-medical-ai/)是医学领域原型和近期工作概述，没有可独立归给当日 Blog 的一般新模块；OpenAI 08-03 发布日志的模型选择记忆、多文件入口和交互小改动是分阶段产品发布，未披露状态、模型或运行机制的新增证据。两条只处置具名材料，不替代其余官方渠道。

### Replacement 续跑

在 01:46Z 原榜选取下列具名修订，按精确版本抽取 HTML `article` 的正文段、标题、表格文本及图题并规范空白对照；没有比较图像像素、附件或未暴露版本。现阶段记录差异，不签其最终评价、全日日期或 Books。

| 原榜位置 | 已定位的差异 | 继续点 |
| --- | --- | --- |
| #343 LameR [v1](https://arxiv.org/html/2304.14233v1) → [v2](https://arxiv.org/html/2304.14233v2) | 新增 §3 对词法/稠密检索失败条件的观察，同时扩充候选提示、检索对照与代价描述 | 区分 v1 已有 query 扩写、v2 评测增量和具体检索配置；核性能开销的分母与本窗版本 |
| #365 DDM [v2](https://arxiv.org/html/2306.13720v2#S3.E12) → [v3](https://arxiv.org/html/2306.13720v3#S3.E12) | §3.4 式 (12) 的预测噪声项前从加号改为减号；v2 的式 (10) 和算法 2 已用减号，v3 把文字公式与既有采样路径对齐。不是实验表 1 的变更 | 当前作为局部公式纠错送独立抽检；不记新采样机制或性能变化，不声称跑过实现 |
| #366 DomainStudio [v1](https://arxiv.org/html/2306.14153v1) → [v2](https://arxiv.org/html/2306.14153v2) | 主文有小改，补充材料的若干从头训练/微调 FID 表格内容不再出现在 v2 HTML 比对结果 | 核确版 PDF 排除 HTML 转换差异、再判断有无实际改变费用或质量论断 |
| #392 SEED-Bench [v1](https://arxiv.org/html/2307.16125v1) → [v2](https://arxiv.org/html/2307.16125v2) | §3 表 2 交换 Attribute/Location 的位置；§4.3 将 VideoChat 的 39.98% 从属性识别改归位置定位。不是新基准首发 | 对照原图编码与实现标签映射，仅核维度引用是否要更正，不把正文改写算重评全部模型 |

另有 #282 MEMIT v2 与 #348 LMEye v5 的版本史已指向本榜相邻提交；尚未完成实质差额，不把同日期的 v1 登记当修订凭证。

### 机构补检记录

- OpenAI：用 RSS XML 的 `channel/item/pubDate` 作带时区日期计算，返回 1,470 条，最早 2015-12-11；近窗停在 08-01 会议纪要与 08-15 moderation。RSS 不含帮助中心的 08-03 产品更新，独立查询后按不新增机制排除，该差异不等于一个来源与另一个冲突。
- Anthropic：News 的近窗顺序和 Instant 1.2 发布页已核；Research 页面另有专题筛选，不把 News 当 Research 的归档证据。Meta、ChatGLM2、ERNIE 的 GitHub 定日期提交接口本次返回 403；可改查作者网页日期列表、固定 tag/history 或可读的同期存档，不退回「无发布」或无限重试同一接口。
- 百度平台日志：按官方 HTML 标题提取 2023 年 8 月全表，08-02 后紧邻 08-08，确无当窗行。仅证平台日志，不替代 ERNIE 研究出版。

## 定点续查结论

- 十二分类 `/new` 按北京时间 08-03 的 UTC 区间 `20230802160000..20230803155959` 作 CDX exact/200/`limit=5`，均返回 HTTP 200 空数组。[08-04 的 cs.CV recent](https://web.archive.org/web/20230804094912id_/https://arxiv.org/list/cs.CV/recent)指向 08-03 的 `pastweek?skip=64&show=25`，实际跳到 2021-12-03，不是有效恢复。该缺口不取消 409 条宽榜已读范围。

### 独立补查补录

- [ScienceCast 视觉类 08-02 切片](https://www.sciencecast.org/digest_issues/2484)实际得到 39 个 ID（`2308.00949–2308.01317`），[语言类 08-02 切片](https://www.sciencecast.org/digest_issues/2486)得到 8 个（`2308.00946–2308.01284`）。它们的标日不是北京归档日；号段与原始 CS 08-03 榜一致，且各含已核身份的 Markup-to-Image、DToP、XSTest 线索，不作为日级官方分类三栏。精确 CDX 再尝试 cs.CV `/new`、`/recent`、`/recent?skip=0&show=2000`（UTC 08-03 00:00 到 08-04 08:30）均为空。代表复核：`2308.01006` 的直接证据限 nuScenes 摄像头/LiDAR 规划协议，不认证一般开放世界执行；`2308.01127` 需判断旧类合成重放的本项目增量，不能仅按“扩散用于分割”排除。DToP 已冻结在原报告，不移动。
- [Seed US 2023 论文 JSON](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)精确参数 `x-tt-locale: US`，独立重取 11/11、`has_more=false`，读取毫秒 `ArticleMeta.PublishDate` 转北京日期，06-13 后至 08-28 之间无日标。type 2 同参数返回 `[total=0,items=0,has_more=false]`，当前空响应不证明历史博客无发布。
- #244 [Glass-Box Models v1](https://arxiv.org/pdf/2308.01157v1)的主类是 `stat.ML`。[单一 v1 的 v1 提交与登记](https://api.datacite.org/dois/10.48550/arXiv.2308.01157)分别为 `08-02T13:59:35Z` 与 `08-03T01:10:38.000Z`（`arxiv.content / findable`），与本窗名义最早界 `08-03T00:00Z` 一致；不是据 Cross 独立定日。[t2ebm 0.0.1](https://pypi.org/project/t2ebm/0.0.1/)早在 07-27 提供软件，不能替代正文日期。v1 Fig. 1–2 以可加模型的单变量图分解提示并再汇总，医学案例给调查假设且展示无模型输入也可生成貌似异常的反例，没有封装/层次汇总的匹配对照或通用验证，不将该案例升级为当前 Agent 调试或模型修复机制。
- #77 的 OpenReview 论坛、公开 notes 及编辑 API 当前均遇验证，CDX 对论坛和附件两个精确 URL 查 06-01 至 08-04 的 HTTP 200 均为空；不能把缺捕获当从未公开。仍须带公众可见时间的原始记录或同期回放。
- #343 LameR v2 确认是既有扩写管线的**证据修订**。v2 §3 增检索器瓶颈比较，§5.2–5.4 增无候选/单候选、二轮反退、稀疏与混合对照。图 5 的两段 QPS/索引大小不含远端生成；全文不据该图宣布总成本胜出。
- #365、#392 的纠错进入正文，仍分别等待独立核对：DDM 只采 v3 式 (12) 与既有式 (10)/算法 2 对齐，不当实现变更；SEED-Bench 只采论文对 VideoChat 维度的归属纠正，不从现行榜单倒推出 2023 年数据映射、模型重跑或稳定排名。
- #366 DomainStudio v2 的 [附录 G/H](https://arxiv.org/html/2306.14153v2#A7)仍保留从头训练的 FID 与预算表，需区分这一事实与 [v1 附录中的跨域适配表 14](https://arxiv.org/html/2306.14153v1#A9)未在 v2 同位置出现。真正的新内容是 [v2 附录 K](https://arxiv.org/html/2306.14153v2#A11)组合主体和域的两条训练路径；正文仅采此差额。两份全量 PDF 超时，不以 HTML 个别附表缺失证明作者全量撤回或已验证预算变化。
- #282 [MEMIT v2](https://arxiv.org/pdf/2210.07229v2)相对 [v1](https://arxiv.org/pdf/2210.07229v1)虽加运行成本与报表分析，[作者站的 ICLR 2023 全文](https://belinkov.com/assets/pdf/iclr2023-memit.pdf#page=8)已含相同 10,000 项编辑的 7.44/12.29 小时对照、§§4–5 及附录 C/E/F。两份 21 页全文去报头和空白后，含时延数据的页和附录一致，方法页可见排版分词差异，未见本窗机制或指标差额。关闭重列与外部请求，不因 arXiv v2 后补改变原公开日。
- #297 [Thinking Fast and Slow v2](https://arxiv.org/pdf/2212.05206v2#page=7)按 08-02 09:24:23Z 提交、[08-03 01:46:10Z 同期榜实见](https://web.archive.org/web/20230803014610id_/https://arxiv.org/list/cs/new#item297)限定修订日。[v1 §Results 和附录 C](https://arxiv.org/pdf/2212.05206v1#page=5)已含提示促反思与示例，v2 新增检验是 Study 2 在同一 ChatGPT-3.5/4 内改变输出协议，并保留 4 的正确率反退。只采“无书面解释仍可答对、但变化随配置”的窄评测证据；不把新增模型和实验解释成人类机制或训练因果。#342 [GENIUS v4](https://arxiv.org/pdf/2304.10970v4)对 [v3](https://arxiv.org/pdf/2304.10970v3)规范全文词文本后主要是 Figure 1 的缩写修正、致谢与引文定位，不重列。
- [llama.cpp #2483](https://github.com/ggml-org/llama.cpp/pull/2483)在北京 08-02 已有公开 PR，主线完整 SHA `468ea24fb4633a0d681f7ac84089566c1c6190cb` 合并于 08-02 16:04:04Z，官方 [master-468ea24](https://github.com/ggml-org/llama.cpp/releases/tag/master-468ea24) release 于 16:43:15Z，均属于北京来源日 08-03。同家族的旧 [#2480](../../03/README.md#llamacpp-cuda-输出尺寸修订-2480)按不齐整输出行数选择有界读取；本版保留分派，把可重用的 Q5 位域处理提到 shared tile 装入阶段并调整非 K-quant 点积工作量。PR 对照只证明特定模型/设备的 prefill 与生成结果可能分化，社区的下游显存异常不作上游归因；没有运行 release 工件。
- #348 [LMEye v5](https://arxiv.org/pdf/2305.03701v5)对 [v4](https://arxiv.org/pdf/2305.03701v4)新加 Table 2 的 SEED-Bench 九个图像切片，而非新互动接口。跨模型榜单未隔离数据、骨干和 IPN 的处理，不把外部基准分项增加本身读成新视觉执行机制；保留为排除抽检，另版不代入。
- [Anthropic Alignment 年月档](https://alignment.anthropic.com/)的 8 月可见项仍只有 08-08 influence functions 论文及说明；[Google 两组新闻](https://deepmind.google/blog/page/10/)与已核 Google Research Blog 不代替旧日论文目录。Meta [出版目录第 25 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=25)覆盖 08-22 到 08-01，出现有 08-03 标签的索引项；不能用出版标签替代首公开，除 AudioCraft 日期边界外仍需按标题核这些原件。DeepSeek [Coder 制品](https://huggingface.co/api/models/deepseek-ai/deepseek-coder-6.7b-base)创建在 10-23 UTC；Kimi 平台现有档末尾 2024-05-29；智谱现行 Research 与作者 07-31 更新切片均不代替完整旧档。Seed [2023 论文类型](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=5&page_token=0&order_desc=false)可见同批 11 项，06-13 与 08-28 夹住本窗；[2023 技术博客类型](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2023&count=5&page_token=0&order_desc=true)返回成功且为零，2024 正控制有条目。MiniMax 当前技术博客和[公司历史披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0109/sehk25122100270.pdf)没有可归给 08-03 的原始技术说明。

## 视觉语言具名续查

- 作者补证，不计独立回执。从原视觉 39 个去重 ID 与语言 8 个去重 ID 重取（辅助聚合器日期标 Wed 02 Aug，非官方时区字段），只重开保存的 `2308.01127` 和语言切片余 4 个确版。其余已核名字及原候选复用；宽榜未恢复部分仍由 §5 隔离。
- 新入选的 `arxiv.content` / `findable` 记录： [DiffusePast .01127](https://api.datacite.org/dois/10.48550/arXiv.2308.01127) `08-02 13:13:18Z → 08-03 01:09:56Z`，核 §§3.3–3.4、4.1/4.3、表 3/4、Fig.3 和 §5；[SALTTS .01018](https://api.datacite.org/dois/10.48550/arXiv.2308.01018) `08-02 08:59:52Z → 08-03 01:07:24Z`，核 §§3–5、Table 1 的 MOS/MCD 反侧；[检测 .01284](https://api.datacite.org/dois/10.48550/arXiv.2308.01284) `08-02 17:11:37Z → 08-03 01:13:36Z`，HTML/PDF 取证不稳定后从 arXiv `/src/...v1` 取原始 TeX，不用后版表格替代。均由 `08-03 00:00Z` 名义下界与各上界限同一北京日。
- [2308.01044v1](https://arxiv.org/abs/2308.01044v1)的 DOI 完整题摘是日英聊天错误标注、专用检测基线，未改变通用模型评价系统；[2308.01080v1](https://arxiv.org/abs/2308.01080v1)是 DSTC11 的 few-shot 合成与 waterfall prompting，题摘未给普适权限或等预算反证；二者仅题摘筛选关闭。 [Meta 08-03 卡](https://ai.meta.com/research/publications/zero-shot-spatial-layout-conditioning-for-text-to-image-diffusion-models/)是 ZestGuide， [2306.13754 v1](https://arxiv.org/abs/2306.13754v1)六月已有相同的 attention 引导和评测摘要，不重列。
- #77 重新读到同期匿名 PDF 与 TMLR 已出版 PDF，同一标题及检索机制；GitHub `created_at=2021-07-22` 只证仓身份，不能证明论文内容当时公开。论坛仍仅验证页，OpenReview API 单条和论坛 replies 均返回 403 challenge；公开政策不提供该稿可见时钟。旧 exact CDX 已核空，不改现有归属；只接受可核的公开 `pdate`/权限生效历史、带当时正文链接的公开记录或同期快照重开。
