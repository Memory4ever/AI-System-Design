# 2023-09-19 Daily：原始查询与首批校准

2026-12-16 10:42:49+08:00。仅处理 2023-09-18 北京时间自然日；UTC `[2023-09-17T16:00Z, 2023-09-18T16:00Z)`。由当前写稿会话建档，§6 留给非作者，未触碰其它日期、Books、State、索引和暂停来源。

## 公告档案与查询边界

- [Wayback Availability](https://archive.org/wayback/available) 对 `https://arxiv.org/list/{cs,cs.CL,cs.LG,cs.DC,cs.AI}/new` 取 `20230918100000` 近邻：CS 09-16 12:09:22Z、CL 09-15 17:48:38Z、LG 10-09 05:35:40Z、DC 08-09 14:37:37Z、AI 10-10 06:06:29Z。另对 `20230919120000` 查 recent，CS/CL/AI/LG 最近指针均为 09-16，CS pastweek 近邻为 2024-04-11。实取 [CS new](https://web.archive.org/web/20230916120922id_/https://arxiv.org/list/cs/new)，New、Cross-lists、Replacements 三栏都是 Fri 15 Sep；[CS recent](https://web.archive.org/web/20230916121000id_/https://arxiv.org/list/cs/recent) 首栏 Fri 15 Sep 2023，默认页只显示 385 条中的前 25 条。CDX 对 `https://arxiv.org/list/cs/*` 的 09-17～20 变体查询超时，非空索引的证明。暂缺标题实际为 Mon 18 Sep 的原榜、分栏邮件或官方公告导出。
- [arXiv 官方 Atom 查询](https://export.arxiv.org/api/query?search_query=submittedDate%3A%5B202309141800%20TO%20202309151800%5D%20AND%20%28cat%3Acs.CL%20OR%20cat%3Acs.LG%20OR%20cat%3Acs.AI%20OR%20cat%3Acs.DC%20OR%20cat%3Acs.CV%29%20AND%20%28all%3Atransformer%20OR%20all%3A%22language%20model%22%20OR%20all%3Adiffusion%20OR%20all%3A%22model%20serving%22%29&max_results=100)：题摘发现用 `submittedDate:[202309141800 TO 202309151800] AND (cat:cs.CL OR cat:cs.LG OR cat:cs.AI OR cat:cs.DC OR cat:cs.CV) AND (all:transformer OR all:"language model" OR all:diffusion OR all:"model serving")`。起点 0、上限 100，Atom 总数和实取均为 80 个唯一 ID（去掉当前版本后缀），停止在该页；SHA-256 `daf604c04e4ce6f98f9f2a0b8b76cda940141e274e1ff8c12cdfb277fb461b53`。这是名义同批提交区间的回填发现，不覆盖早提交晚公开，不代表当窗有 80 篇。不把 Atom `published` 或返回的最新摘要版本当当窗公告；采用前回精确 v1。
- DataCite 按 `registered` 时间字段直接做集合查询返回 0，结果与可查到的下列具名登记记录不相容，不能用作负证。数号前缀 09/10 的，09 前缀 API 下载超时，10 前缀读取 1,000 条只是该前缀，不解决目标批次。改为单 DOI 取原始字段后复算，没有使用 Catchup。

## 具名公告日期

[适用的历史公告日程和发号规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)与 [DataCite 日期定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)联合使用。每条精确 DOI 原始 JSON 的 client 为 `arxiv.content`，publisher 为 `arXiv`，state 为 `findable`，version identity 回对提交史。所列 v1 均是周五纽约 14:00 前的同批提交，最早公告为纽约 09-17 20:00 EDT，即 `2023-09-18T00:00:00Z`。以原字段 `registered` 为最晚界，两界全部落入单一北京时间日期才采用；[只读复算工具](../../../../../scripts/arxiv_publication_date.py)对每份精确 raw JSON 执行，不把它当原始日期证据或全球首次公开的证明。

| 精确 v1 原件 | 提交 UTC | DataCite 精确记录 / registered UTC | 结论 |
| --- | --- | --- | --- |
| [Draft & Verify](https://arxiv.org/abs/2309.08168v1) | 09-15 05:34:32Z | [08168](https://api.datacite.org/dois/10.48550/arXiv.2309.08168) 09-18 01:07:26.000Z | 09-18 BJT，首批拟入选。 |
| [Headless Language Models](https://arxiv.org/abs/2309.08351v1) | 09-15 12:20:00Z | [08351](https://api.datacite.org/dois/10.48550/arXiv.2309.08351) 09-18 01:11:36.000Z | 09-18 BJT，首批拟入选。 |
| [Sparse scaling laws](https://arxiv.org/abs/2309.08520v1) | 09-15 16:29:27Z | [08520](https://api.datacite.org/dois/10.48550/arXiv.2309.08520) 09-18 01:15:32.000Z | 09-18 BJT，首批拟入选。同 [v1 署名](https://arxiv.org/html/2309.08520v1)显示 Google DeepMind/IST Austria，不另建机构家族。 |
| [Expansion 失效](https://arxiv.org/abs/2309.08541v1) | 09-15 17:05:43Z | [08541](https://api.datacite.org/dois/10.48550/arXiv.2309.08541) 09-18 01:16:02.000Z | 09-18 BJT，首批拟入选；created 早一秒，未代替 registered。 |
| [Sparse Autoencoders](https://arxiv.org/abs/2309.08600v1) | 09-15 17:56:55Z | [08600](https://api.datacite.org/dois/10.48550/arXiv.2309.08600) 09-18 01:17:22.000Z | 09-18 BJT 为 arXiv 公告日；created 早一秒。前稿已公开，差额待核。 |
| [Compositional Foundation Models](https://arxiv.org/abs/2309.08587v1) | 09-15 17:44:05Z | [08587](https://api.datacite.org/dois/10.48550/arXiv.2309.08587) 09-18 01:17:04.000Z | 09-18 BJT，准入待核。 |
| [Chain-of-Thought Policy Improvement](https://arxiv.org/pdf/2309.08589v1) | 09-15 17:44:17Z | [08589](https://api.datacite.org/dois/10.48550/arXiv.2309.08589) 09-18 01:17:07.000Z | 09-18 BJT，准入待核。 |
| [CoCA](https://arxiv.org/abs/2309.08646v1) | 09-15 09:36:51Z | [08646](https://api.datacite.org/dois/10.48550/arXiv.2309.08646) 09-19 01:53:23.000Z | 上下界跨 09-18/19，保留待直接公告，不截取窗口。 |
| [InvestLM](https://arxiv.org/abs/2309.13064v1) | 09-15 02:59:31Z | [13064](https://api.datacite.org/dois/10.48550/arXiv.2309.13064) 09-26 02:07:12.000Z | 仅说明提交日不能定公告日。范围排除后不再为该条追公告。 |

## 首批原件与分流

- **拟入选四项**：Draft & Verify 的 [§3–4](https://arxiv.org/html/2309.08168v1#S3) 支持跳层改变 proposal 费用，验证必须由完整模型执行；Headless 的 [v1 目标与 Table 1–2](https://arxiv.org/html/2309.08351v1) 支持区分全词表训练投影、对比目标和匹配训练预算；Sparse scaling 的 [§2–4](https://arxiv.org/html/2309.08520v1#S2)区分名义大小、非零参数和训练预算；Expansion 的 [§3–5](https://arxiv.org/html/2309.08541v1#S3) 不是新检索增强机制，而是跨多种检索器与分布变化的反证。详见日报 §4，未完成独立校准。
- **后批同窗线索**：SAE 的 [7 月 17 日作者原文](https://www.lesswrong.com/posts/ursraZGcpfMjCXtnn/autointerpretation-finds-sparse-coding-beats-alternatives)已有稀疏字典、自动解释评价和 PCA/ICA 对照，[9 月 v1](https://arxiv.org/html/2309.08600v1) 只比较新增因果消融或架构/层覆盖；作者 [9 月 21 日综合稿](https://www.lesswrong.com/posts/Qryk6FqjtZk9FHHJR/sparse-autoencoders-find-highly-interpretable-directions-in)不得反代 09-18 当窗证据。层次规划的 [v1](https://arxiv.org/abs/2309.08587v1) 待核候选长程规划的重规划条件、同任务归因和仿真边界；算术自训练待核 [v1](https://arxiv.org/pdf/2309.08589v1) 过滤前提、监督起点与错误积累，尚不泛化到开放域任务。
- **首批代表排除**：[InvestLM v1](https://arxiv.org/abs/2309.13064v1)完整题摘只支持 LLaMA-65B 的金融领域指令集适配与领域评测，不提供可分离的通用训练机制；[LLM Failure Mode Classification](https://arxiv.org/abs/2309.08181v1)中的 failure mode 是特定领域分类工作，不是 LLM 或服务组件的失效机制；[遥感显著物体检测](https://arxiv.org/abs/2309.08206v1)仅将 Transformer 用到该任务的局部指标，不支撑基础模型表示交接。后两条只作范围例，不声明其公开日。安全相关的具名信号仅在非作者复核防御采用边界时定点处理，不提取利用流程或攻击构造。

## 日频记录

- [OpenAI RSS](https://openai.com/news/rss.xml) 1,470 条，`pubDate` 解析到 +08:00。09-13 到 09-19 的记录间无 09-18；之后一批为 09-25。只对现存发行档有效。
- [Anthropic 作者 News 后补回放](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)长度解压后 202,505 bytes，提取页面 2023-09 的有时区刊日，最近两侧 09-14 20:00 与 09-19 20:00/22:00 BJT。仍须恢复同期 Research 切片。
- [Google Research Blog 月档](https://research.google/blog/2023/09/)跨 09-15/21，[DeepMind Publications 第 9 页](https://deepmind.google/research/publications/page/9/)在 09-11 后到 09-19；营销或博客日不代替论文首次公开。精确 v1 的稀疏 scaling 与 Google DeepMind 同一材料，不双计。
- [Meta Publication 第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24) 实取得 267,920 bytes，页内 2023 日期从 08-24 到 09-21，近邻 09-12 与 09-19。无目标日期只是该页的观察，未查作者工件。
- [Qwen README 原文](https://raw.githubusercontent.com/QwenLM/Qwen/main/README.md) 和 [Qwen-VL README 原文](https://raw.githubusercontent.com/QwenLM/Qwen-VL/master/README.md) 的 2023 更新记录均跨 09-12 与 09-25；查下一步可定日制品时限原窗口，不外推当前主支为当时状态。[MiMo 厂商报告](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)支持注册表条目在本窗不适用。

## 本轮作者侧交接

- 独立定点补查（非作者）：精确 CDX 重试 CS `/new` 和 `/recent`（UTC 09-17 16:00 至 09-20 16:00）均返回空；同日期的第三方 SciRate 入口本轮 403。[第三方 cs.CL 09-15 切片](https://nullscc.github.io/2023/09/15/cs.CL_2023_09_15/)按 ID 解析 36 条，含已定日 Draft & Verify，不含 CoCA 与 Expansion 论文，无官方版本栏、无法解决 CoCA 跨日；[标 09-18 的切片](https://nullscc.github.io/2023/09/18/cs.CL_2023_09_18/)出现不同后续号段。只将原 DOI 与确版证据用于候选日，不拿任何聚合日证明首发、Cross 或 Replacement。若取得目标官方邮件、分栏快照或 CoCA 的当窗直接制品，只重开相关条目。

- 日期不重分配。SAE 的早稿已含稀疏字典和自动解释；只送确版 §4 的干预对照。HiP 核准入差额是用当前观察交叉约束语言子目标及视觉规划，而非笼统的 LLM 规划；Table 1 的 oracle 与可运行路径分开。SECToR 的筛选依赖加法的交换律、初始监督和逐轮错误率控制；无开放域结果。另四项作者证据的机制、反侧与初判已落 [日报 §4](../../19/README.md#4-证据与知识整合)。非作者核拟入选全部、上述三条代表排除和来源抽样。
- 目标日直接查 [Wayback Availability](https://archive.org/wayback/available)，参数 `timestamp=20230918120000`。Anthropic Research [09-13 正文回放](https://web.archive.org/web/20230913123147id_/https://www.anthropic.com/research) 68,976 bytes，索引最近一期 08-08；与本日此前核对的 News 日期并用。Google Publications [09-22 页面](https://web.archive.org/web/20230922124758id_/https://research.google/pubs/) 75,164 bytes，只给资产入口，不把页面日期视为单篇发布日期。百度 [09-19 19:45Z](https://web.archive.org/web/20230919194546id_/https://yiyan.baidu.com/) 1,812 bytes，只有产品壳。
- 同一查询得到 DeepSeek 主站 11-07、Kimi 旧域 12-09、智谱现代 Research 2026-06-28、Seed 论文索引 2025-08-17、MiniMax 中文博客 2026-06-03。日期与公开时钟范围不符，保留各原始入口的同期档缺件，不作零命中。Qwen 7B、Qwen-VL-Chat、ChatGLM2-6B、Code Llama 7B 分支 API 实得 30/50/50/26 条并按 UTC 转 BJT，本窗均无；范围限这些分支。
- 后续取 [09-22 Google Publications 静态资产](https://web.archive.org/web/20230922124758id_/https://research.google/static/data/publications-66674a24c0b34dbc2ce627b3313b5f54b0c1c07b95aff92a9aa1e20305073a98.json)实得 20,472,930 bytes，SHA-256 与文件名一致。15,017 条中 413 条的 year 为 2023，字段并集没有日级出刊时间，也未命中 Sparse Scaling 题名。窗后恢复原件仍不够粒度，后续需带可核验日级的目录或具名链接。
- 官方 Atom 窄查：同一 `202309141800 TO 202309151800`，分类 `cs.DC OR cs.AR OR cs.PL OR cs.OS`，主题 `transformer OR "language model" OR "deep learning" OR "model serving"`，起点 0、上限 100、用 `cat:` 和 `all:` 绑定各子项，实现返回 1/1：Folding Attention，与首批 Atom 唯一重合。取 [原 v1](https://arxiv.org/pdf/2309.07988v1) 与 [DOI JSON](https://api.datacite.org/dois/10.48550/arXiv.2309.07988)：submit `2023-09-14T19:01:08Z` 过纽约周四 cutoff，最早仍在 `2023-09-18T00:00:00Z`；arXiv client、findable，registered `2023-09-18T01:03:18.000Z`（created 早 1 秒）。日期限 BJT 09-18，Meta AI 首页署名与日源按一家族计。

## Seed 与百度当窗补查

2026-12-16T11:29:36+08:00 只处理 UTC `[2023-09-17T16:00Z, 2023-09-18T16:00Z)` 对应的北京时间自然日。对当前目录的日期使用页面原标签和可得的日期字段；目录上架、公榜／出版、研发提交和版本发布分别记录。

### ByteDance Seed／历史 AI Lab

- [现站 Publications 年筛](https://seed.bytedance.com/en/public_papers?order_desc=true&publish_year=2023&offset=0)：实际操作 Year 2023，页面 `1–11 of 11`、`Page 1 of 1`、Next 禁用。403 不作空档；此切片 HTTP 200，原始页面数据 `total=11, has_more=false`，日期没有 09-18。两侧是 AudioLDM 2（列表 09-09，[arXiv 原家族](https://arxiv.org/abs/2308.05734)早于本窗）和 SALMONN（列表 10-20），不可作为本窗候选。2023 年栏目是现站选编而非当时的组织全表。
- 技术博客从 Blog & Publication 的 Research / Models 两个 View all 进入。[Research 升序页](https://seed.bytedance.com/en/blog_list/research?view_from=research&order_desc=false&offset=0)实取 12/12，最早 2025-02-12；[Models 升序页](https://seed.bytedance.com/en/blog_list/models?view_from=research&order_desc=false&offset=0)覆盖第 1 页 12/36，最早 2025-01-20。升序取到最早即停止，不读后续更晚页。
- 旧站 [ByteDance AI Lab 最近可读回放](https://web.archive.org/web/20230131071820id_/https://ailab.bytedance.com/)是 2023-01-31，4,920 bytes 的前端壳。主脚本可取并定位 NLP、视觉、机器学习、系统四条研究路由；其四个已指明的现 CDN 业务分包均为 HTTP 404，本窗 CDX 定点请求超时。停止在旧壳、路由和资产缺件，不把 2025 品牌站或空响应回填为同期技术档。
- [机构日期切片](https://api.openalex.org/works?filter=institutions.id%3AI4405256866%2Cfrom_publication_date%3A2023-09-18%2Cto_publication_date%3A2023-09-18&per_page=50)按 ByteDance China `I4405256866` 实读 1/1，仅用来发现 [Multi-view fusion for universal translation quality estimation](https://www.sciencedirect.com/science/article/pii/S156625352300338X)，其中一位作者的索引署名为 ByteDance AI Lab。出版方题摘是无参考翻译质评，核心实验在 MLQE-PE/WMT19，预训练／大语言模型只供构造译文对比视图，未证适用于一般生成系统评测；按任务边界不入。出版预览标卷期 2024-02，[Crossref](https://api.crossref.org/works/10.1016/j.inffus.2023.102022)只有 `created=2023-09-18T12:29:50Z`，无 `published-online`；Elsevier 阅读和元数据/API 不足以核首公开日。记录发现及范围排除，不拿记录创建日当机构发布，不为已排除项追更远版本。

### 百度 ERNIE／千帆／Paddle

- [Baidu Research 2023-09-06 出版档](https://web.archive.org/web/20230906031959id_/http://research.baidu.com/Publications)原 HTML 有 356 项，按出处年份抽出 35 项 2023；日期标签仅为会议／刊物与年份，并且回放早于本窗。对项目相关年份条目做具名反查，[Dataset Pruning](https://openreview.net/forum?id=4wZiAXD29TQ)、[Beyond Intuition](https://openreview.net/forum?id=rm0zIzlhcX)不以目录年份当本窗技术发布。[Research Blog 09-06 回放](https://web.archive.org/web/20230906141830id_/http://research.baidu.com/Blog)最新可见文章是 08-18，不能覆盖此后日期；Publications 本窗 CDX 返回无记录，只对该索引查询有效。官网日粒度用具名条目交叉核验，区分[千帆社区 09-11 18:12:36](https://cloud.baidu.com/news/news_11ecdd3e-3da3-4e3a-b5bc-9b3d92c8bf59)、[09-20 10:41:41 演讲刊发](https://cloud.baidu.com/news/news_eeec774d-8a95-4df3-8a16-7753977c0dde)及其内部 09-14 演讲日，均不在本窗；云新闻总入口 404，Wayback 对该入口无快照，后来的产品页不代替日档。
- [PaddleNLP develop 日期筛](https://github.com/PaddlePaddle/PaddleNLP/commits/develop/?since=2023-09-17&until=2023-09-19)页面数据 17 条（09-19 八条，09-18 九条），`hasNextPage=false`；按 `committedDate` 的 `+08:00` 只取当窗九条。[ERNIE develop](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-09-17&until=2023-09-19) 与 [release/v1.5](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-09-17&until=2023-09-19)目标日期筛均无记录，无下一页。REST 限流后用上述真实原站数据；只给分支范围，不把 commit 时钟当正式版本发布。相邻可确认 [PaddleNLP 2.6.1](https://github.com/PaddlePaddle/PaddleNLP/releases/tag/v2.6.1) `2023-09-14T03:57:43Z`，[2.7.0](https://github.com/PaddlePaddle/PaddleNLP/releases/tag/v2.7.0) `2024-01-03T04:07:25Z`，不外推两个版本间无其它软件工件。
- 当窗提交按实物核：[fuse RoPE](https://github.com/PaddlePaddle/PaddleNLP/commit/3bd4bc3daf3b99ca5ddf98fc7e96cc2d33788c68) 18:10:45，已有 fused 分支改为单开关并显式传 position IDs；无设备或算子仍回退，fused 仍不支持带历史 KV，不是首次 fused RoPE 或 decode 加速证明。[流式 `decode_token`](https://github.com/PaddlePaddle/PaddleNLP/commit/5db3d2a992da49566d6438c547739ae1cdd90c95) 16:51:17，保留前缀以处理边界空白及未完整字符，已有 [TGI v1.0.0](https://github.com/huggingface/text-generation-inference/releases/tag/v1.0.0)（07-28）[确版实现](https://github.com/huggingface/text-generation-inference/blob/v1.0.0/server/text_generation_server/models/model.py#L62)同构；仅记 Paddle 接口与测试之增量。[BLOOM TP](https://github.com/PaddlePaddle/PaddleNLP/commit/da02adde36aac781b14584f874be0fafba389ab4) 20:16:07 和[推理生成后处理](https://github.com/PaddlePaddle/PaddleNLP/commit/7f09a411e996e8711957deb11a2b9656500f81be) 16:02:44 是局部实现修正；[函数调用提交](https://github.com/PaddlePaddle/PaddleNLP/commit/de6953debba2d4b5cfd8605f7063f2a10e8a2a0e) 15:55:56 是示例，不是新的运行控制模型。其余四条为 ChatGLM 层名、README、安装和 CI，按身份关闭。具名 commit patch 可读，相关 PR 路径 404，不补造合入事件时钟。
- [机构日期切片](https://api.openalex.org/works?filter=institutions.id%3AI98301712%2Cfrom_publication_date%3A2023-09-18%2Cto_publication_date%3A2023-09-18&per_page=50)按 Baidu China `I98301712` 实读 1/1。回到 [Springer 原件](https://link.springer.com/chapter/10.1007/978-3-031-43424-2_18)及[出版者 DOI 在线字段](https://api.crossref.org/works/10.1007/978-3-031-43424-2_18)，均给 09-18，且正文元数据明确两位 Baidu Inc. 作者。确认是当窗出版事件，不是 ERNIE 模型发布。摘要只支持 GAN 输入分布渐变与特征频谱多样性两个迁移设计；[作者仓库历史](https://github.com/zezeze97/Transfer-Pretrained-Gan/commits/main/?until=2023-09-19)已有 2022 年技术提交，不能据 Git 时钟断言当时公开；仓库目标日可见性未核，出版方完整对照资料受限。当前列具名外部保留而非候选：若取得确版正文或能绑定该版本的作者证据，定点核同预算消融能否拆出两项收益；否则不得推广到扩散模型或一般持续训练。

恢复先读 [日报 §5](../../19/README.md#5-缺口与下一步)。Seed 旧站仅在 09-18 日级目录／原作者制品到达时重开；百度仅在当日文心、千帆技术 release 到达时重开。上一条 GAN 的外部保留是初筛停点，后由作者正文及 Table 4 关闭，取舍见[终审存证](#终审指出的两条实际存证)；已核范围不是机构全量。

## Books 差额复核

Archimedes 只读核对了三处实文和确版。此处不是写前批准，未改书。

- `INFER-SPECULATIVE-DECODING`：[Ch48](../../../../../books/part-05-inference-system/48-speculative-decoding.md)的 LayerSkip 段前，对比原 checkpoint 不重训、不另驻留 drafter 权重，仅在起草时跳过离线选出的 Attention/MLP 子层，完整模型仍负责验证。只采 [v1 §3–4](https://arxiv.org/html/2309.08168v1#S3)的 greedy 边界，计搜索、接受率与拒绝成本，不签缓存免费、逐字随机轨迹一致或线上加速。
- `TRAIN-PRETRAINING`：[Ch28 的训练计算路径](../../../../../books/part-04-training-system/28-pretraining.md#目标扩展与训练计算路径)开头，分开批内对比替换 CE 与优化同一个 CE。单设备 `K` 个监督位置时点积项从 `O(KDV)` 到 `O(K²D)` 需 `K<V` 才可能获益，不等整步成本。v1 展示式未写 log，不补名为标准 InfoNCE；[§4.2](https://arxiv.org/html/2309.08351v1#S4.SS2)的 causal 实验另需词表预测微调，直接转置读出不是对等选项。
- `WORLDVIEW-SCALING-LAW`：[Ch7](../../../../../books/part-01-worldview/07-scaling-law.md)的稠密与 MoE 参数口径段后，固定最终非零参数与训练预算做静态稀疏对照。稠密执行和理想稀疏 FLOPs 分账，已有稠密 checkpoint 的增量账本与计回预训的结论分开。[§3.3 与 §4.2/Table 4](https://arxiv.org/html/2309.08520v1#S3.SS3)只支持 ViT/JFT-4B、T5/C4 拟合范围，从零对照依拟合而非实测，不能推广到线上时延或普遍稀疏阈值。

随后由 Archimedes 单独核具体拟稿及相邻论证，三项获准按上述窄边界写入；读回实际改动后，Ch48 与 Ch28 通过。Ch7 首次写后要求写明比较的是验证损失，且把稠密等效计算明确列为估算而非计时。

## 当窗 DOI 登记补检

[DataCite](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-09-17T16%3A00%3A00Z%20TO%202023-09-18T15%3A59%3A59Z%5D&page%5Bsize%5D=1000)去掉早先查询的额外名称条件，保留 `arxiv.content` 与整个北京日的登记字段：返回 `meta.total=683`、一页无下一页；683 个唯一、可查 DOI，登记范围 01:01:46Z 至 01:17:29Z，编号主体 2309.07922 至 2309.08605。以项目相关分类的并集和宽主题词分流，在 271 个相关分类命中中读过 77 个带主题信号题名；这不是 77 次候选审阅。与 Atom 并用核显式具名线索，不以此替代 Cross、Replace、非 DOI 版本或同家族更早作者公开。CoCA 的登记在下一批，仍须同期原榜或作者确版来定日，不能通过缩窄这次集合强行归窗。

## 定点补检：多主题与四条推荐线索

2026-12-16 北京时间。仍只处理 2023-09-18。按同一名义提交段 `[202309141800 TO 202309151800]` 运行 [arXiv Atom](https://export.arxiv.org/api/query)，主题用括号内 `all:` 各项做 OR，各分类用 `cat:`，四组均从 0 开查、限 150，实读首批 ID 与题名、总数均不跨页。有重合且有早提交晚公开，不能相加称当窗公告量；最新题名仅作发现，采用回 v1。

| 主题 | 分类 | 查询词 | Atom 总数 |
| --- | --- | --- | ---: |
| 训练 | cs.LG / cs.CL / stat.ML | scaling law、pretraining、fine-tuning、preference optimization、mixture of experts | 19 |
| Agent 与检索 | cs.AI / cs.CL / cs.IR / cs.MA | prompt optimization、agent、tool use、retrieval augmented、language model | 42 |
| 多模态 | cs.CV / cs.RO / cs.AI / eess.AS | diffusion model、world model、vision-language、foundation model、text-to-audio | 20 |
| 系统 | cs.DC / cs.AR / cs.PL / cs.OS / cs.PF | transformer、GPU kernel、serving、large language model、distributed training、deep learning | 2 |

[HF 09-18 推荐当天切片](https://huggingface.co/papers?date=2023-09-18)可见七个条目，读到下一日导航；SAE、HiP、稀疏 scaling 已在日报，其余四条逐项回到 v1 和原始 DOI。以下均为 `arxiv.content` / `findable`；v1 提交在适用排程的周四 14:00 EDT 之后、周五 14:00 EDT 前，最早界 09-18 00:00Z。最晚登记均在 09-18 北京时间窗，二者之间不跨界；推荐不是公告，提交时间本身也不是公告。

| 版本 | 提交 UTC | 原始 DOI 登记 UTC |
| --- | --- | --- |
| [EvoPrompt v1](https://arxiv.org/abs/2309.08532v1) | 09-15 16:50:09 | [08532](https://api.datacite.org/dois/10.48550/arXiv.2309.08532) 09-18 01:15:49.000 |
| [Replacing softmax with ReLU v1](https://arxiv.org/abs/2309.08586v1) | 09-15 17:43:40 | [08586](https://api.datacite.org/dois/10.48550/arXiv.2309.08586) 09-18 01:17:03.000 |
| [Re-AudioLDM v1](https://arxiv.org/abs/2309.08051v1) | 09-14 22:35:39 | [08051](https://api.datacite.org/dois/10.48550/arXiv.2309.08051) 09-18 01:04:44.000 |
| [ViewNeTI v1](https://arxiv.org/abs/2309.07986v1) | 09-14 18:52:16 | [07986](https://api.datacite.org/dois/10.48550/arXiv.2309.07986) 09-18 01:03:15.000 |
| [Oobleck v1](https://arxiv.org/abs/2309.08125v1) | 09-15 03:27:02 | [08125](https://api.datacite.org/dois/10.48550/arXiv.2309.08125) 09-18 01:06:27.000 |

- CoCA 定点查 [2023-09-15 cs.AI 聚合](https://nullscc.github.io/2023/09/15/cs.AI_2023_09_15/)找到 08646，但没有公告时间/栏目；该聚合还指 [Luban 项目](https://github.com/luban-agi/coca)，API 返回 404、目标日 Wayback 无记录。[CodeFuse 实现仓](https://api.github.com/repos/codefuse-ai/Collinear-Constrained-Attention)元数据最早建立于 11-02，不足以支撑 09-18。ScienceCast 的 [cs.LG 历史首页](https://sciencecast.org/podcasts/arxiv_daily/machine-learning)最新可见 09-14；实取当页 3446 有效，目标日前后尝试 3477、3508、3471 都是 404，不把猜测 ID 当日历。CoCA 仍缺同期作者公开物或原榜；不支持本窗候选或 Books。
- 涉安全线索仅核能否在当窗采用防御性评价结论。[08650v1](https://arxiv.org/abs/2309.08650v1) 09-15 15:03:33Z 提交、[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.08650) 09-19 01:53:28Z 登记，不能证明本窗，且聚焦表格单任务；不使用其攻击构造。[08474v1](https://arxiv.org/abs/2309.08474v1)是现有表征在特定合约检测集的融合，不能据局部分类证明代码 LLM 或通用系统防护机制。[2311.12803v1](https://arxiv.org/abs/2311.12803v1) 09-15 提交、[原 DOI](https://api.datacite.org/dois/10.48550/arXiv.2311.12803) 11-23 登记；试查作者页、同期稿和当窗目录未得当窗同版本公共证据，不把其版权风险结论回填。
- 代表范围排除项：08583 是形式改写解释任务的稀缺示例与自反馈，尚未改变通用监督合同；08448 以语言区域的任务集适配为主，需验证数据污染或等价评价等实际新边界才考虑；11510 是数字病理任务对比，不把领域反侧迁作基础模型通用判定。08272 为学位论文归纳多个早期方法，先查是否有新的独立当窗结果，不按新 v1 把旧方法重发为首次。
- 系统侧新见 Oobleck；不因 `cs.CL` 缺失而排除。另待处置的具名主题线索集中在 [07974](https://arxiv.org/abs/2309.07974v1)、[08590](https://arxiv.org/abs/2309.08590v1)、[08185](https://arxiv.org/abs/2309.08185v1)、[08531](https://arxiv.org/abs/2309.08531v1)、[07970](https://arxiv.org/abs/2309.07970v1)、[08508](https://arxiv.org/abs/2309.08508v1)、[08523](https://arxiv.org/abs/2309.08523v1)、[08172](https://arxiv.org/abs/2309.08172v1)、[08345](https://arxiv.org/abs/2309.08345v1)、[08227](https://arxiv.org/abs/2309.08227v1)、[08380](https://arxiv.org/abs/2309.08380v1)、[08594](https://arxiv.org/abs/2309.08594v1)、[08163](https://arxiv.org/abs/2309.08163v1)、[08395](https://arxiv.org/abs/2309.08395v1) 和 [08347](https://arxiv.org/abs/2309.08347v1)。这些已读完整 v1 摘要不能算候选审阅或 Books 结果。按对应机制或清楚的现有早稿定点续，不扩大到四组全条目、全文或所有版本。

上一段的 `08272` 查核已由[终审存证](#终审指出的两条实际存证)结案；只纳第 9 章 SDS 的独立对照，不重列早期工作。

### 前七项确版与联合定日

实际重取 arXiv Submission history 与下列同 DOI JSON。v1 均在纽约 09-15 周五截止前提交，最早可能公告 `2023-09-18T00:00:00Z`；原登记均为 `arxiv.content/findable`，最晚界与最早界同落在 09-18 北京日。不是实际上线时钟或所有渠道的首次公开证明。现存会议稿、作者仓不倒填；`08185` 的匿名同名 [OpenReview PDF](https://openreview.net/pdf?id=uV0Ek9r1V_r)不单独证明何时已匿名公开，如得到会议记录定日后只重开该家族归属。

| arXiv v1 | 提交 UTC（09-15） | DOI 登记 UTC（09-18） | 采用差额 |
| --- | --- | --- | --- |
| [08590](https://arxiv.org/abs/2309.08590) | 17:44:21 | [01:17:08](https://api.datacite.org/dois/10.48550/arXiv.2309.08590) | 冻结模型读示范后的空输出不由 BLEU 表显出 |
| [08185](https://arxiv.org/abs/2309.08185) | 06:22:37 | [01:07:50](https://api.datacite.org/dois/10.48550/arXiv.2309.08185) | 多语适配和单语/双语近似同点与反侧，另计训练成本 |
| [08172](https://arxiv.org/abs/2309.08172) | 05:44:08 | [01:07:32](https://api.datacite.org/dois/10.48550/arXiv.2309.08172) | 可观察状态与当前动作分工，预算终止备选消融 |
| [08227](https://arxiv.org/abs/2309.08227) | 07:54:49 | [01:08:49](https://api.datacite.org/dois/10.48550/arXiv.2309.08227) | 一遍外部输入但内部有回放，准入率随顺序变化 |
| [08594](https://arxiv.org/abs/2309.08594) | 17:47:59 | [01:17:14](https://api.datacite.org/dois/10.48550/arXiv.2309.08594) | 只取被动对照的参照一致性与轮数边界，不取诱导构造 |
| [08163](https://arxiv.org/abs/2309.08163) | 05:19:39 | [01:07:19](https://api.datacite.org/dois/10.48550/arXiv.2309.08163) | 自报量尺随既有提示与选项变动，缺独立行为真值 |
| [08347](https://arxiv.org/abs/2309.08347) | 12:10:03 | [01:11:31](https://api.datacite.org/dois/10.48550/arXiv.2309.08347) | 结构奖励选何种代理会反转结果，两种质量不能合报 |

七项作者侧必要证据已记 [日报 §4](../../19/README.md#4-证据与知识整合)，待非作者看准入和 Books 处置。另八项仍单独筛选，不因此重复审已决定的 DOI。

### 后八项独立确版与联合定日

Plato 独立对比原 arXiv v1 提交和同一 DOI 的 `arxiv.content/findable` 登记；八项的最早可能公告时间均为北京时间 09-18 08:00，以下登记上界都落同日。只据此定 arXiv 公告日，不等其它渠道的首发。

| 固定 v1 | 09-18 BJT 登记上界 | 独立处置 |
| --- | --- | --- |
| [07974](https://arxiv.org/pdf/2309.07974v1) | [09:02:58](https://api.datacite.org/dois/10.48550/arXiv.2309.07974) | [AAAI 06-26 正文](https://ojs.aaai.org/index.php/AAAI/article/download/26017/25789)已含结构化状态和 Table 2；v1 补测混有上下文截断或不同预训练，排重复 |
| [08531](https://arxiv.org/pdf/2309.08531v1) | [09:15:48](https://api.datacite.org/dois/10.48550/arXiv.2309.08531) | 收 decoder 迁移和压缩质量反侧，不采推理加速 |
| [07970](https://arxiv.org/html/2309.07970v1) | [09:02:52](https://api.datacite.org/dois/10.48550/arXiv.2309.07970) | 相对 [LERF](https://arxiv.org/abs/2303.09553)收对象、部件与结果指标分责，不采部署或动作操作细节 |
| [08508](https://arxiv.org/pdf/2309.08508v1) | [09:15:16](https://api.datacite.org/dois/10.48550/arXiv.2309.08508) | 收按属性衡量附加观察，拒把离线选择当在线取回 |
| [08523](https://arxiv.org/pdf/2309.08523v1) | [09:15:37](https://api.datacite.org/dois/10.48550/arXiv.2309.08523) | 相对 [TEXTure](https://arxiv.org/abs/2302.01721)收 3D 表示重新协调视图，不采任意场景一致与几何主张 |
| [08345](https://arxiv.org/pdf/2309.08345v1) | [09:11:28](https://api.datacite.org/dois/10.48550/arXiv.2309.08345) | 相对 [TIARA](https://aclanthology.org/2022.emnlp-main.555/)收训练监督的差额及迁移反侧 |
| [08380](https://arxiv.org/pdf/2309.08380v1) | [09:12:16](https://api.datacite.org/dois/10.48550/arXiv.2309.08380) | 收拆分补标训练与在线证据预测；金标近似不算运行路径 |
| [08395](https://arxiv.org/pdf/2309.08395v1) | [09:12:36](https://api.datacite.org/dois/10.48550/arXiv.2309.08395) | 收训练 critic 反馈与全数据反侧，不采因果解释或推理时能力 |

### 终审指出的两条实际存证

- [`2309.08272v1`](https://arxiv.org/abs/2309.08272)提交 `09-15 09:30:45Z`、[登记](https://api.datacite.org/dois/10.48550/arXiv.2309.08272) `09-18 01:09:50Z`，`arxiv.content/findable`。最早界和上界均在北京 09-18。只收第 9 章 SDS 与 Tables 9.1/9.5 的证据，非[已公开的词替换目标](https://aclanthology.org/2022.findings-emnlp.405/)或[候选句选择](https://aclanthology.org/2023.acl-short.40/)。
- [百度联署 GAN 出版](https://link.springer.com/chapter/10.1007/978-3-031-43424-2_18)仍按出版方 09-18 日标；新取得[作者公开底稿](https://www.researchgate.net/publication/373997628_Overcoming_Catastrophic_Forgetting_for_Fine-Tuning_Pre-trained_GANs)明确 10-19 上传，含 §3、Table 4 已能判定适用边界，不再把正文记作缺件。不把该上传回填为 09-18 的工件上线，也不移动旧候选日期或称文心机构发版。
