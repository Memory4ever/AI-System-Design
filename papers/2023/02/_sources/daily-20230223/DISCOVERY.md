# 2023-02-23 Daily：当窗发现与首批准入

作者为 02-21～03-02 分区，此窗仅北京时间 2023-02-22，UTC `[02-21 16:00, 02-22 16:00)`，未用 Catchup。原始缓存 `/tmp/asd-0223.g3uywucm`。

## 来源与停止点

- [本窗全 CS 精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230221160000&to=20230222155959&output=json&filter=statuscode%3A200)与 cs.CL 均实返空。Availability 的 02-22 01:10Z、09:10Z 都定位到 [02-20 21:38:01Z](https://web.archive.org/web/20230220213801id_/https://arxiv.org/list/cs/new)，15:40Z 探针超时；实际近邻原件页头明确 Thu 16→Fri 17 收件、Mon 20 Feb 公告，不能作本窗，也不覆盖本窗的 Cross/Replace；仍缺含 Wed 22 Feb 公告日的原始发布/邮件。
- [DataCite 定窗](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-02-21T16%3A00%3A00Z+TO+2023-02-22T15%3A59%3A59Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1) 的 1–3 页实取 300/300/108，唯一 DOI 708；第 4 页空。只按语言/多模态目标、训练/优化、推理/注意力计算、生成、检索/评估做相关标题和命名邻域发现；公开分类范围不等全类题摘队列。下表九个拟入选逐一读完整 arXiv v1 题摘，与当时官方公告日程核提交后最早 UTC 02-22 01:00Z，exact DOI 是 `arxiv.content/findable`、登记界同北京时间 02-22，采用仅该日 arXiv 公告，不擅定时刻。公开发行线索与早版须另核。
- 定点补检：同一时窗的 `arxiv.org/list/cs.LG/new`、`arxiv.org/list/cs.AI/new`、`export.arxiv.org/list/cs/new` 精确 CDX 都实返 `[]`，不是各分类无发布。2302.10305 的具名 [OpenReview forum](https://openreview.net/forum?id=ybEotpTpa5) 返回 challenge HTML，notes API HTTP 403，2 月至窗尾的 exact forum CDX 空；后续 workshop 题录不能为这份 v1 合围日期。
- 另用同窗 CS 和 cs.CL 的 `/list/.../new` 前缀 CDX 查仅换分页参数的公开捕获；两次请求均 13 秒超时、未收到响应，不记空索引。没有访问 Catchup。
- [FAIR 02-22 11:40:43Z 实物](https://web.archive.org/web/20230222114043id_/https://research.facebook.com/publications/) HTTP 200，首屏十张出版卡，[下一页](https://web.archive.org/web/20230222114043id_/https://research.facebook.com/publications/page/1/?s)实际跳到 02-06 11:52:15Z，后者不属于本窗。题录中的 [UNIREX](https://proceedings.mlr.press/v162/chan22a.html)、[ArchRepair](https://arxiv.org/abs/2111.13330)与 [Multiple-Object Rearrangement](https://arxiv.org/abs/2301.09854)有早于本窗的根稿，卡片不是技术更新。Newsroom [唯一命中](https://about.fb.com/news/2023/02/meta-quest-direct-touch-use-your-fingers-in-vr/)是手势操作产品开放，不披露可采用模型机制。Google Research 定窗 Atom 仅一篇 Natural sciences（02-21 14:16 PST，BJT 02-22），命中但明确在项目暂缓范围，止于标题；Google Pubs、DeepMind 与 Anthropic 精确 CDX 空，不假称已覆盖。OpenAI News RSS 已取 1492 项，本窗为零。GLM-130B 与 ERNIE 查询 403；DeepSeek、Kimi、MiniMax、ERNIE、Z.ai 具名同期精确 CDX 空，不等于研究目录零。Hunyuan 明确暂停，未查询。

## 首批候选

提交戳及 `registered` 都是 UTC；本组登记日期统一 02-22。

| 原件 | v1 提交 → 登记 | 需要改变的解释或选择 |
| --- | --- | --- |
| [Deep Transformers without Shortcuts](https://arxiv.org/abs/2302.10322v1) | 02-20 21:26:25 → 01:50:49 | 用注意力图、初始化及位置缩放补无归一化/跳连的信号传播；区分无归一化与两者都去。局部成功但 vanilla 多约五倍训练迭代，不能推出任意模型残差可删。 |
| [MaskedKD](https://arxiv.org/abs/2302.10494v1) | 02-21 07:48:34 → 01:54:58 | 学生读完整图像后为教师定 token 掩码，把昂贵教师计算从固定开销改为依样本选择；需核相同学生质量、训练全成本及高遮挡反侧。 |
| [Dual Pseudo Training](https://arxiv.org/abs/2302.10586v1) | 02-21 10:24:53 → 01:57:16 | 先实样本伪标签训生成者，再用它生成标签图回训分类器，减少实标签需求但引入两个互相传播的误差；需对照真实标签预算和总训练/采样开销。 |
| [On Calibrating DPMs](https://arxiv.org/abs/2302.10688v1) | 02-21 14:14:40 → 01:59:44 | 固定预训练 score，校准反向随机过程相关的误差而非重训生成模型；核有界鞅条件及受测 likelihood、样本质量是否同步，不将任意替换说成可靠。 |
| [Hyena Hierarchy](https://arxiv.org/abs/2302.10866v1) | 02-21 18:29:25 → 02:04:11 | 隐式长卷积与输入门控交替改变长序列的信息路由；分开记忆代理任务、语言模型训练、算子时延及推理系统是否真的等价。 |
| [kNN-Adapter](https://arxiv.org/abs/2302.10879v1) | 02-21 18:54:21 → 02:04:30 | 不能更新权重但能读概率接口时，为域内 datastore 学插值而非永久固定比例，需核对仅有生成文本的端点不满足，并计索引收入、数据预算与访问边界。 |
| [Optical Transformers](https://arxiv.org/abs/2302.10360v1) | 02-20 23:30:23 → 01:51:45 | 原型提供光噪声下受限矩阵算术，模型宽度影响推算的光能耗；需分别核原型、模拟及数电 I/O 实费，不把百倍情景作实测。 |
| [LMD](https://arxiv.org/abs/2302.10326v1) | 02-20 21:34:59 → 01:50:55 | 用生成者对人工噪化样本的重建偏移判断训练域外，选择信号不同于 logits；只看普通分布漂移评价，需核特征距离、无标签假设、推理成本与重建失败的替代解释。 |
| [DiagFusion v1](https://arxiv.org/abs/2302.10512v1) | 02-21 08:28:28 → 01:55:25 | 单源监测的定位缺口 → 以实例依赖图组合 traces、logs、metrics → 改变故障证据是否应在实例层对齐的选择。只限普通服务故障处置，待查同数据单源消融、跨拓扑或流量分布的外推代价；不是漏洞或攻击分析，也不是 LLM Serving 验证。 |

**分层边界：** [2302.10315](https://arxiv.org/abs/2302.10315v1) 的检图再继续预训练缺分开控制，唯一受测任务 BLEU 小增不支撑通用模型设计；传统推荐、自然科学预测和不在允许范围的部分不打开全文。与机制相关的 [Analyzing Multimodal Objectives](https://arxiv.org/abs/2302.10305v1) 的 v1 提交是 02-10 11:17:20Z，登记 02-22 01:50:24Z，最早界跨多个北京自然日；确实可用指导生成比较训练目标，但只有原榜、同窗作者确版公开或其他完整联合证据才能把它列进本窗，不以登记归零或硬填本日。DiagFusion 后来的 [IEEE 正式版](https://ieeexplore.ieee.org/document/10165686/) 的 Date of Publication 是 2023-06-27，不拿后发稿或第三方日期替 v1。无已批准新 Books 写入。
