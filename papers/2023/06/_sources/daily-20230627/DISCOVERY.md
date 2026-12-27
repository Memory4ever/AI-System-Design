# 2023-06-27 Daily：来源发现与首批交接

窗口为北京 2023-06-26，UTC [2023-06-25 16:00, 2023-06-26 16:00)。只做本日报，不用 Catchup，不查暂停源。

## arXiv 当窗公告

[综合榜 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230625160000&to=20230627160000&fl=timestamp%2Coriginal%2Cdigest&filter=statuscode%3A200)含本窗和次日边界 231 个捕获，不是论文数。实读 [00:20:56Z](https://web.archive.org/web/20230626002056id_/https://arxiv.org/list/cs/new)仍为 06-23 旧期（230 New / 57 Cross / 152 Replace）；[00:35:29Z](https://web.archive.org/web/20230626003529id_/https://arxiv.org/list/cs/new)、[03:44:18Z](https://web.archive.org/web/20230626034418id_/https://arxiv.org/list/cs/new)及 [04:51:47Z](https://web.archive.org/web/20230626045147id_/https://arxiv.org/list/cs/new)出现 06-26 期。两份代表捕获 00:35:29Z 与 04:51:47Z 的 360 个主 Abstract ID（180/45/135）同序，按榜位、Tab、ID、LF 的 SHA-256 为 `75590ac4d25b5156fe5e99c6f3ee7d1cf0e2f5c942e8d7f77ac26af9098e6833`。未用提交日期回填公开日，也不从捕获推定精确上线秒值。

从整榜题名在 12 个注册类做主题投影：LLM/Transformer、知识/自回归蒸馏、检索/长上下文、扩散与图文、控制与表示、训练低精度/GPU/并行、Agent 与评价。以正文核准入差额而非固定关键词计数。具名例：配对视觉题、文内历史检索、on-policy 蒸馏和自监督监控均在表述/指标外另有设计差额。其余相关或含糊的确版信号在[后批](#后批版本与来源补查)按题摘和关键差额处理；停止于上述主题及具名补检，不把 360 个宽榜项当逐项深读队列。

[DataCite 辅助日期窗单页](https://api.datacite.org/dois?client-id=arxiv.content&page%5Bsize%5D=1000&page%5Bnumber%5D=1&query=registered%3A%5B2023-06-25T16%3A00%3A00.000Z+TO+2023-06-26T15%3A59%3A59.999Z%5D)实际 562 条、无下一页；其主题标签与注册 12 类相交的 157 个唯一 DOI 全能回到同期综合公告，不新增要核的榜外线索。登记索引仅为有界补漏，不能证明绝无遗漏，不覆盖后续修订。

### 首批独立校准与继续点

- #99 [MME v1](https://arxiv.org/pdf/2306.13394v1) §2–4、Tables 1–3：配对一真一假的图片问题，以逐题与成对同时正确分辨固定答 yes；不是仅收 14 分类排行榜。按[首批独核](FIRST_BATCH_REVIEW.md)，[Evaluation 的确版作者 README](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/blob/21149e63c333062e73fbebedf82b5e11c7a42ac4/README.md)与同论文和 ACC/ACC+ 相符；不把 commit 时刻当独立公开，不重计仓关系。具体 v1 复核以同期 New 公告为日期依据；没有可支持单独首发的更早原件信号。
- #107 [RPT v1](https://arxiv.org/pdf/2306.13421v1) §§3–5、Tables 2–4：最近块形成查询，只检索当前文档更早块，以参考 LM 对后继块有用性提供检索标签，使用门控与混合邻居训练；应纳入与固定 BM25/词面目标、oracle 及无 gate 的对照。不是外部数据库 RAG，也不以降低 PPL 证明问答有效上下文。
- #178 [GKD v1](https://arxiv.org/pdf/2306.13649v1) §4.1/Alg.1、§5：固定/学生轨迹的取样比例与 token 分布 divergence 独立选；学生采样不反传。是早期明确的训练人口/损失分责，现有 Ch33 的 student-owned OPD 已承载基本机制；保同 T5 人口中的反侧，不把 ImitKD 或后续稿日期混为本窗。
- #179 [BYOD v1](https://arxiv.org/pdf/2306.13651v1) §§4/6：在业务文本施有方向的变换，以能否与既有监督评价同向作校验；必须匹配语义和概率接口，不能用 PPL/JSD 证明事实准确或替代 gold。
- #281 [IRCoT v1](https://arxiv.org/pdf/2212.10509v1) → [v2](https://arxiv.org/pdf/2212.10509v2)：原交替检索和规模评价不重复入池；按[独立校准](FIRST_BATCH_REVIEW.md)，v2 §5/Figs.5–7 新增跨数据演示迁移和人工标记中间事实错误。确认仅采用这些增量，原文没有把中间事实分数当终答正确。
- 代表性排除：#154 MLLM survey [v1](https://arxiv.org/abs/2306.13549v1)题摘无新增对照；#55 [FedSelect v1](https://arxiv.org/abs/2306.13264v1)只提供 CIFAR 联邦个性化路径，不以微调词面等同 LLM 训练；#2/#34 仅按标题的攻防目的排除，不进入机制/正文研究；#118 医疗专门应用不进入研究。确版补查见下节。

### 后批版本与来源补查

- 后批准入 9 项及证据见[日报 §4](../../27/README.md#4-证据与知识整合)，分别是 #4、#28、#87、#102、#135、#156、#169、#180 和 Replace #257。宽榜停止于各 Tab 末尾（180 New、225 至 Cross 结束、360 至 Replace 结束），围绕上述 12 类的相关或含糊标题打开题摘；不宣称 360 条全文已读，不使用词面排除已打开的明确相关项。
- #257 [旧版](https://arxiv.org/pdf/2209.12127v1) §3、§4.2 Table 2 到[本窗 v2](https://arxiv.org/pdf/2209.12127v2) §3、§4 Figs.4–5：预测器、共享超模型、低精度演化及浮点/低位排序差异已有；实质差额是将选型对照从 MNLI 扩至其他任务，并显露 STS-B 例外。
- #318 [AutoPrompt revisited v1](https://arxiv.org/pdf/2304.03609v1) §§3.1–3.4、Table 1 对 [v2](https://arxiv.org/pdf/2304.03609v2) §§3.1–3.2、Table 1：六个任务、各 4 个 K、手写模板、AutoPrompt、DART 与直接微调已在旧稿；如 MNLI-Matched 在 K=100 的 63.1/42.3/72.1/74.1 顺序和评估条件相同。附录部分合表与 ACL 样式不是新的设计证据。
- #347 [INT4 v1](https://arxiv.org/pdf/2306.11987v1) 对 [v2](https://arxiv.org/pdf/2306.11987v2) §§3–5 临界机制与结果一致。本窗 v2 新增代码链接；[GH Archive 2023-06-22 19Z](https://data.gharchive.org/2023-06-22-19.json.gz) 的 public PushEvent `29946620104` 记录同库 `657298301` 的 `a3244e235c0ffdba2bd18f25491316096217ed2f` 已于 19:56:39Z 推到 main，早于本窗。该事件证明仓库的公开更新，不证明完整依赖已可复现；没有证据显示本窗链接动作引入新训练机制或此前不公开的运行能力。不改早期候选日期。
- #352 [SIDDM v1](https://arxiv.org/pdf/2306.12511v1) 对 [v2](https://arxiv.org/pdf/2306.12511v2)机制相同，核版差后不续收。#54 [Federated data shuffling v1](https://arxiv.org/abs/2306.13263v1)的梯度相异性条件依赖联邦客户端间可交换部分分布，不等于数据并行 replication、固定语料的批次洗牌或现有集群训练语义；题摘未建立到本项目主线的机制连接。

## 机构当窗检查

- [OpenAI RSS](https://openai.com/news/rss.xml)实得 1,487 条日期，逐项转北京时间，本窗没有条目，相邻 06-13、06-28；Research 确切 URL 同窗 CDX 未返回捕获。只限当前 RSS。
- [Anthropic 旧 News 回放](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)实际读取两张日期卡 06-13/06-29；[06-18 研究导览](https://web.archive.org/web/20230618082011id_/https://www.anthropic.com/research)只显示五月旧研究，同窗 Research 精确查询空，不能代当日独立目录。
- [Google Research 2023-06](https://research.google/blog/2023/06/)第一页降序通过 06-27 Prefix Conditioning 与 06-23 cache eviction；[06-27 博客](https://research.google/blog/unifying-image-caption-and-image-classification-datasets-with-prefix-conditioning/)实际链接 [2206.01125](https://arxiv.org/abs/2206.01125v1)，这不是当窗首稿。DeepMind 旧 [06-28](https://web.archive.org/web/20230628063015id_/https://www.deepmind.com/research/publications) 首屏静态 25 条均 05-29 或更早；Google/DeepMind 同窗 Publications 直查无捕获。
- [Meta Newsroom 同窗 UTC](https://about.fb.com/wp-json/wp/v2/posts?after=2023-06-25T16:00:00&before=2023-06-26T16:00:00&per_page=100&_fields=link,date_gmt,title)HTTP 200，0；`research.facebook.com/publications/` 和 `ai.meta.com/research/publications/` 同窗 CDX 空。旧入口在 06-20～07-02 唯一 200 为[06-23 回放](https://web.archive.org/web/20230623035757id_/https://research.facebook.com/publications/)。其中提示框写「06-26 17:00」的 HDD 论文卡实际 UTC 字段是 06-27 07:00、可见日期为 06-27，主题是硬盘故障预测而非模型运行机制；[检索论文](https://research.facebook.com/publications/reasoning-over-public-and-private-data-in-retrieval-based-system/)的卡字段为 06-29 07:00 UTC，不能当作 06-26 首公开。这个前档会展示未来日期，无法证明 06-26 研究目录覆盖；只有补到当窗目录或具名原件才重开。
- Qwen、DeepSeek、Moonshot、智谱、Seed、ERNIE、MiniMax 的七个精确入口键（对应本日报 §2）从 [Wayback CDX](https://web.archive.org/cdx/search/cdx) 实查：`from=20230625160000`、`to=20230626155959`、statuscode 200、按 digest 去重；响应空，不是零发布。GitHub UTC 日期过滤实取 QwenLM/Qwen、DeepSeek-Coder、MoonshotAI/moonshotai.github.io、ChatGLM-6B、PaddlePaddle/ERNIE、MiniMax-01 默认分支为 0。ChatGLM2-6B 为 17 条，其中 [多卡 demo](https://github.com/zai-org/ChatGLM2-6B/commit/08ffab941faab32c6f347bf5265daa1b5dc5162e.patch)复用既有层放置、改模块路径并调用 Accelerate dispatch，不是 TP 或新的模型发布；两笔 OpenAI API 例实为用法注释来回修订，不增加 API 能力。提交时刻不是公开时刻，如出现额外确证只点查实质新增。
- [百度作者披露的 06-26 演讲全文](https://cloud.baidu.com/news/news_a0af97bc-e5c3-4503-907e-a73b3e26a4eb)页面 06-27，确认 06-26 会上已经谈到 3.5 和若干总括速度/效果比，但不提供可复查的模型、硬件、长度/并发、指标及机制对照。[机构自述](https://cloud.baidu.com/news/news_747c5551-1df7-40d8-be08-8d7910df2531)说升级在 5 月；不把演讲当技术报告首次发布，也不重放倍率或写 Books。
- Seed [旧年筛](https://web.archive.org/web/20261114051229id_/https://seed.bytedance.com/api/get_article_list_v2?article_type=1&query=&page_token=0&count=20&order_desc=true&publish_year=2023&research_area_id=&work_team_id=)解析有 12 元数据/11 记录、空下一页；所见两端六月和八月并不能确定缺实体日期。只有可识别第 12 项的原始目录或新具名原稿才可补这个缺口。MiMo 仅据 [2025 一季度公司披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)对该模型系列记不适用。MiniMax Talkie 月级公开不能归 06-26，也不是模型或系统技术正文。
