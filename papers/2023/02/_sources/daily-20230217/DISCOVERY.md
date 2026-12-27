# 2023-02-17 日报：来源恢复与首批准入提案

唯一来源日为北京 2023-02-16，UTC `[2023-02-15T16:00:00Z, 2023-02-16T16:00:00Z)`。作者提案，待非作者复核。不用 Catchup，不访问暂停的 Hunyuan。

## 实际档案边界与精确联合日期

- [CS 精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230215160000&to=20230216155959&output=json&filter=statuscode%3A200) 200 `[]`。随后 CS/CL/LG/CV/DC 扩展窗口请求分别 TLS 35，无 HTTP 正文，不能合写为索引为空。`export.arxiv.org/list/cs/new`、`www.arxiv.org/list/cs/new` 和官方 CS/CL RSS 变体定点 CDX 返回空。本日 Availability 仍给 [`20230213210638` 原件](https://web.archive.org/web/20230213210638id_/https://arxiv.org/list/cs/new)，实际标题是 02-13，不能代替本日。
- [当窗 DataCite 查询](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-02-15T16%3A00%3A00Z+TO+2023-02-16T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000) 实回 `total=604 / totalPages=1`。关注示例策划、训练标签及误差评估、离线约束、联合压缩、生成 latent 与受约束条件，及邻接关键词；以精确 v1 题摘做范围校准，不把登记池变成队列。表中 v1 收件在 02-14 19Z 后至 02-15 19Z 前，按[同期官方公告与发号规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)名义最早为 02-16 01:00Z，精确 DOI 由 `arxiv.content` 发号、状态 `findable`、登记值为上界；两端均北京同日，不把任一端冒作真实公告时分、版本比对或全球首发。
- 原件缓存在 `/tmp/asd-20230217/{arxiv-cdx.json,arxiv-near.json,*-archive.json,datacite-all.json,*-v1.abs}`。若恢复带实际 Thu, 16 Feb 页头的 CS 公告或能核定的同日修订原件，只定点补缺失的相关 Cross/Replace 及具名材料。不填宽榜零候选或覆盖完成。
- [扩展 CS CDX 定点重试](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230216000000&to=20230217030000&output=json&filter=statuscode%3A200&fl=timestamp%2Coriginal&limit=30)后实回 200 `[]`，存 `/tmp/asd-20230217/arxiv-cdx-extended-retry.json`；与上次扩展 TLS 无正文分开记录，其他类别的结果不由此替代。本页十项的 exact v1 HTML 已成功取到（同缓存的 `2302.*v1.html`），仍待按准入复核逐项展开，不当作已完成证据。

## 首批拟入与证据责任

下表已读完整 v1 题摘，原字段均 UTC 2023 年 2 月。仅入选建议，不用后版和媒体补未证实的结果。

| 版本 | 收件→登记上界 | 拟核的实际判断 |
| --- | --- | --- |
| [2302.07346v1](https://arxiv.org/abs/2302.07346v1) | 14 21:13:31 → 16 01:47:05 | 随机或人工直觉示例容易漏掉输入切片；用主动找未覆盖/未饱和切片指导标注，检查同标注预算下的文本转换效果和人机负担分开。 |
| [2302.07351v1](https://arxiv.org/abs/2302.07351v1) | 14 21:27:10 → 16 01:47:12 | 同一离线 Decision Transformer 随约束阈值条件改变回报/代价，而非训练一个固定折衷；只核受测普通模拟中的约束选择和真实性边界，不签真实系统安全。 |
| [2302.07371v1](https://arxiv.org/abs/2302.07371v1) | 14 22:07:57 → 16 01:47:40 | 固定人工模板覆盖有限，受条件约束的生成评测句可改变偏差测量方差和发现面；只核公平性测量的生成/评估角色、模板对照和真实效度边界，不复制触发示例。 |
| [2302.07388v1](https://arxiv.org/abs/2302.07388v1) | 14 23:00:42 → 16 01:48:05 | 预训练阶段可把内容毒性标签作为数值字段或指令上下文，而不是只删除例子；核生成偏差代理变化与五任务准确率，非拒答绕过或通用保障。 |
| [2302.07457v1](https://arxiv.org/abs/2302.07457v1) | 15 04:14:20 → 16 01:49:46 | 由示范反推奖励会继承不准的 dynamics；将世界模型的不确定性约束放入专家策略的下层求值，只核普通 MuJoCo/D4RL 试验和定理口径。 |
| [2302.07459v1](https://arxiv.org/abs/2302.07459v1) | 15 04:25:40 → 16 01:49:49 | 本窗 arXiv 完整技术稿开放：比较无提示、自纠提示及受测模型大小和人类反馈训练，核三类偏差测试中具体收益和反侧，不称 22B 普适阈值。机构网页现可核 02-15 日期标签和摘要，不能证明该日已公开完整技术稿，保留同家族两事件，不改归属或重复评分。 |
| [2302.07612v1](https://arxiv.org/abs/2302.07612v1) | 15 12:02:30 → 16 01:53:30 | Fisher 代理把剪枝与混合位宽放入同一搜索而非独立后处理；核约束和一次微调的预算、所报操作数与真实生产收益的区别。 |
| [2302.07685v1](https://arxiv.org/abs/2302.07685v1) | 15 14:22:34 → 16 01:55:17 | 把视频体投影成二维因子潜空间，扩散计算不须直接扫视频全体；核长视频条件/时间连贯与基线分辨率、计算条件。 |
| [2302.07856v1](https://arxiv.org/abs/2302.07856v1) | 15 18:46:42 → 16 01:59:25 | 词典可在 prompt 中给罕见源词软约束，不依重训或硬指定译文；exact v1 §2 说明实验使用词级词典，延伸到词组留给未来。核域外罕词与错误候选副作用，不外推所有翻译。 |
| [2302.07864v1](https://arxiv.org/abs/2302.07864v1) | 15 18:56:06 → 16 01:59:37 | 盲超分给复合退化先验、训练及推断加噪条件；用同训练数据的对照区分退化处理与规模收益，质量结论只限受测图像重建。 |

## 分层排除与机构切片

- [2302.07842v1](https://arxiv.org/abs/2302.07842v1)为现有推理、工具调用及上下文手段的综述，读摘要未找到本日新的可靠性对照，不从旧方法汇编新家族。[2302.07400v1](https://arxiv.org/abs/2302.07400v1)虽含函数空间理论，完整摘要的实证着重 PDE/科学算子；仅保一般理论日后核能否支持主线表征，不核或采用 AI for Science 应用。[2302.07267v1](https://arxiv.org/abs/2302.07267v1)以合成被试复做社会科学实验，不是对模型训练/系统机制的有效增量；同时收件在 02-13 17:57:50Z，早于本批截止下界，登记不能单独证本日。
- OpenAI News RSS 实物 1,492 项、UTC 窗一条 [How should AI systems behave?](https://openai.com/index/how-should-ai-systems-behave/)，RSS 档案时间 02-16 08:00Z，原页标 02-16。正文区分已有预训练、基于人审反馈的微调、周度澄清规则及计划提供的用户定制；没有同窗新训练算法、实验、服务契约或已交付用户定制。本日非新增技术候选。
- Google [精确 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-02-15T16%3A00%3A00Z&published-max=2023-02-16T16%3A00%3A00Z&max-results=50) 一项，原 `2023-02-15T10:52:00.004-08:00` 到北京 02-16 02:52。[FriendlyCore 官方介绍](https://research.google/blog/friendlycore-a-novel-differentially-private-aggregation-framework/)的稳健预处理、有效直径和私有聚合证据已见 [2022 PMLR 同作者稿](https://proceedings.mlr.press/v162/tsfadia22a.html)，不把介绍当首次公开。Google Pubs 最近 02-22 不代当日，旧 [DeepMind 本窗博客实际回放](https://web.archive.org/web/20230216145333/https://www.deepmind.com/blog) 已取；当前仅使用可见的首页迁移切片，不作全研究覆盖。
- Meta Newsroom 原响应 `[]`；[FAIR 同窗回放 02-16 07:57:46Z](https://web.archive.org/web/20230216075746/https://research.facebook.com/publications/) 200，十张首页卡片，最邻窗口标 02-15 的四位作者家居物体重排已在 [1 月 v1](https://arxiv.org/abs/2301.09854v1)，卷会标签不代首发，后续动态页仍有缺口。Anthropic 研究页标 02-15 但不将网页日期改作该论文的 arXiv 公告日期。
- 本日 FAIR 实物的 “Load More” 路由为 `/publications/page/1/?s`、已加载计数 10；[当窗精确路径 CDX](https://web.archive.org/cdx/search/cdx?url=research.facebook.com%2Fpublications%2Fpage%2F1%2F%3Fs&from=20230215160000&to=20230216155959&output=json&filter=statuscode%3A200&fl=timestamp%2Coriginal&limit=30)实回 HTTP 200 `[]`，存 `/tmp/asd-20230217/fair-next-exact-cdx.json`。只有恢复当窗分页载荷、同期完整历史索引或具名官方原件才定点补该缺口；首屏计数不替代后续动态列表。
- GLM、ERNIE 官方当窗默认分支本次实际为 200 `[]`，只限这两个已裁窗 API，不代同期机构研究目录；其他来源中存在原 CDX TLS 失败，并非全为 200 空。Seed 年档仅当前回填，Hunyuan 用户暂停未访问；分别列待可读同期正式目录或具名原件的恢复条件。
