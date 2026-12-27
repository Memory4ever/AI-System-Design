# 2023-02-01：来源与阶段停点

唯一来源窗为北京时间 2023-01-31，即 UTC `[2023-01-30T16:00:00Z, 2023-01-31T16:00:00Z)`。不是 1 月日报。

## arXiv 原件

- [精确日 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20230131&to=20230131&filter=statuscode%3A200&output=json&fl=timestamp,original,digest) 后实际取回 [02:57:39Z](https://web.archive.org/web/20230131025739id_/https://arxiv.org/list/cs/new) 与 [15:29:20Z](https://web.archive.org/web/20230131152920id_/https://arxiv.org/list/cs/new) 的实体；两个原件均标 `Tue, 31 Jan 23`、每页上限 2,000、实际 1–1,017/1,017。New #1–565、Cross #566–644、Replace #645–1017，合计 1,017 个唯一 ID、顺序相同。分别校验 SHA-256 `2abe16240b6cfbf99ef27696974b8e62e72be197d5196ce419b537438f2d6552`、`30f66d2f001ee4b7059fed696073b2a0210639431a47b5f4e4fe7105e892dd6c`。这确认的是公告日及实际覆盖边界，不拿回放抓取时刻或投稿时刻作公开时间。
- [精确 UTC 注册窗 DataCite 查询](https://api.datacite.org/dois?query=client.id%3Aarxiv.content%20AND%20registered%3A%5B2023-01-30T16%3A00%3A00Z%20TO%202023-01-31T15%3A59%3A59.999Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1) 读第 1–5 页（300/300/300/300/80），为 1,280 个唯一 ID，原榜相交 642；其余 638 的主题字段未出现清单的十二个 CS 二级标签。仅用于查漏，不代公告或正式候选分母。
- 三栏分别以模型表示/推理、训练/蒸馏、GPU 并行/执行、生成/融合、检索/Agent 与评测为实际浏览主题；辅助检索包含 Transformer、attention、language model、diffusion、retrieval、multimodal、parallel、quantization、distillation、inference 等同义及机制词。浏览题名和相关/含糊题摘；未逐篇通审 1,017 条。#44 的领域科学教育预训、#243 的 MapReduce/Tez 数据服务无本项目机制增量，按[首批独立准入](ADMISSION_INDEPENDENT.md)关闭。
- 相关确版 New 已能访问：除首六项外，优先裁 #55/#159/#182/#186/#240/#241/#269/#372/#428/#472/#563/#564，另看 #609 Cross 的本版/date 结合、再裁不足的具体证据而非广榜通审。波形生成或音乐线索只在独立的通用结构结论必要时看文献文字，不获取或复现录音或作品。范围外的科学应用不进入确版机制审阅。
- 已从官方题录读回具名 Replace 的可行版本：#855 ByteTransformer v1→v2（新增 IV-F 和独立对照），#762 Zero-shot-CoT v3→v4，#777 low-rank bias v2→v3，#806 DIVISION v3→v4，#836 Mega v2→v3，#848 Complexity-Based Prompting v1→v2，#853 Log-Precision Transformer v2→v3，#907 Discriminator Guidance v1→v2，#916 Structured Diffusion Guidance v1→v2，#930 OPT-IML v2→v3，#972 Dr.Spider v1→v2，#1008 OOD PEFT v1→v2。现按标题/实际受影响版差而非大小或位次定去留；原件已可读取，不写作外部缺口。

## 归窗和分层筛选收口

- 初榜续审定位到 #157/#196/#267/#299/#300/#323/#338/#344/#345/#403/#453/#458/#465/#552/#563；候选及数值、反侧只在日报 §3–4 保留。#609 是 Cross，不能凭题录把跨列当天当首次发布；独立取回 [v1](https://arxiv.org/abs/2301.12596v1) 与 [精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2301.12596)，登记方、findable、时段与最早公告窗口核算见日报。普通场景的语音/环境音只看论文方法与 aggregate 对照，不获取示例内容。
- 相关但不通过的代表样本：#43 TiLT 处理流式查询窗口，#163 是通用光互联芯粒设计，未识别本合同多卡模型执行上的可分离新机制；#227 是特定旧式对话机器人的混合召回，#339 是电商多模态检索应用，不由排名提升当可迁移训练—索引接口；#69 用 InstructGPT 作社会性/真值概念分析，指出置信不是证据但没有新的系统机制或对照，未只凭词命中准入；#450 caption→扩散→伪标是有用增广，但是特定人群计数结果没有隔离合成样本效用或质量约束，新机制不足。与项目无关的生物、隐私/安全不适合继续处理的内容以及涉及作品重现的音乐用例，不展开原件和行为机制，不纳入 Books。
- 具名 Replace 关闭：[DIVISION v4](https://arxiv.org/html/2208.04187v4) 与 [v3](https://arxiv.org/html/2208.04187v3) 定点比较 §5.4–5.7 与 Table 1。固定 2-bit、混合精度、Swin 对照和吞吐的数值表未改；新增重述段把多个非同维基线的劣势合述，没有新的约束或实验，“无损”措辞也不由接近准确率保证。不重收。[Dr.Spider v2](https://arxiv.org/html/2301.08881v2) 的主要方法/关键对照没有改，版本说明的 ICLR 状态和术语不代替论文机制增量。[OOD PEFT v2](https://arxiv.org/html/2301.11660v2) 与 v1 比较原主要实证表和数据设置也未见结论变化，不能引用后续 v3/v4 代替本次。九份重要修订逐条在日报给出父版和实际差异。
- #458 ERA-Solver 的[原题录](https://arxiv.org/abs/2301.12935v1)明确提示撤回的是后来 [v2](https://arxiv.org/abs/2301.12935v2)，不是本窗 v1；后版理由仅标 typo，v2 无 PDF，不重填成正式候选或据复行许可补证。日报保留 v1 可读且成立的局部作者结果，不用它支撑 Books、工程保证或代后续日期处理撤回事件。

## 机构证据与待处理范围

- OpenAI [官方 News RSS](https://openai.com/news/rss.xml) 当前 1,492 条，经逐项日期过滤本窗一项，[AI classifier 技术原文](https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text/)标 01-31。RSS 的当日时间只用于归窗，不当实际发布钟点；作者现页后来停止产品是另一个事件，不能回填当时状态。已读原版披露和局限，准备独立日期与技术审阅。
- Google [精确窗 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-01-30T16%3A00%3A00Z&published-max=2023-01-31T16%3A00%3A00Z&max-results=50) 原响应显示 `totalResults=0`，不能覆盖 Publications/DeepMind。Google Publications 精确 CDX 返回三条捕获，实际取回[本窗实体](https://web.archive.org/web/20230131111850id_/https://research.google/pubs/)；它是页面壳，指向 `publications-dfd6954d7e006ae8c9fd48b291f0da42e989918a4e40d8441a30b1a17ba9dbcf.json`，现址 404、精确 CDX 空。DeepMind 的 Research/旧 Blog 精确 CDX 有界空，现页可达但非同期。见日报 §5 保留条件。
- [Meta Newsroom 日期 API](https://about.fb.com/wp-json/wp/v2/posts?after=2023-01-30T00:00:00&before=2023-02-01T23:59:59&per_page=100&_fields=link,date,date_gmt,title) 只返一条带 `date_gmt=2023-02-01T11:35:10` 的窗外内容。另取回 [20230131082620Z 的 FAIR Publications](https://web.archive.org/web/20230131082620id_/https://research.facebook.com/publications/)，首屏 10 个卡片含回放日之后的出版日期，最近夹窗 01-11/02-07；页面载有 next `/publications/page/1/?s`，该同期精确 CDX 未返。保留分页缺段，不能用 Newsroom 及目录首屏互相替代。
- Seed [官方年档 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true) 论文/博客×US/CN 四组实查 11/0/0/0，`has_more=false`，用 `ArticleMeta.PublishDate` 毫秒时间定窗，所见最早论文切片为 02-20，本窗零。不是机构全历史。
- Anthropic [精确 CDX](https://web.archive.org/cdx/search/cdx?url=www.anthropic.com%2Fresearch&matchType=exact&from=20230130&to=20230201&filter=statuscode%3A200&output=json) 重取 200 空数组；单一搜索阴性不算历史目录覆盖。Hunyuan 仍按用户暂停，不访问。其他机构详细状态以日报实际查询结果为准。
