# 2023-02-24 Daily：原始来源与首批准入

作者范围 02-21～03-02；本日报只用北京时间 2023-02-23、UTC `[02-22 16:00, 02-23 16:00)`。原始材料缓存 `/tmp/asd-0224.wajytcsa`。

## 原件与限制

- [全 CS 精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230222160000&to=20230223155959&output=json&filter=statuscode%3A200)和 cs.CL 原列表实返空；Availability 在 01:10、09:10、15:40Z 返回同一 [02-20 21:38Z 原榜](https://web.archive.org/web/20230220213801id_/https://arxiv.org/list/cs/new)，页内是 Mon 20 Feb 批，不作为 Wed/Thu 后续日公告。缺实际 Thu 23 Feb 的 New/Cross/Replace 名录、同日邮件等同期原件；未用 Catchup。
- 同一 UTC 窗另外精确查 `arxiv.org/list/{cs.CV,cs.AI,cs.LG,cs.DC}/new`，四路 HTTP 200 均实返 `[]`；没有恢复相应原公告，亦未从空索引否定该类发布。FAQD 及其它候选的公开日仍按各自证据处理。
- [DataCite](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-02-22T16%3A00%3A00Z+TO+2023-02-23T15%3A59%3A59Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)取 1–3 页 300/300/82，唯一 DOI 共 682，第 4 页空。以组合生成、模型表示/训练、提示和推理、知识蒸馏等查标题及命名邻域，先按主题和边界再读题摘，不逐项打开原宽列表。六个具名 v1 的 arXiv 核唯一提交戳，再将正常最早界 UTC 02-23 01:00 和 `arxiv.content/findable` 的 exact DOI 登记界相交，均在北京 02-23；不采用时分精度，不给全天原榜覆盖。
- [Google Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-02-22T16%3A00%3A00Z&published-max=2023-02-23T16%3A00%3A00Z&max-results=50) 一条量子硬件研究（02-22 08:05 PST），明确范围外，仅标题。Meta Newsroom 四条是非项目主线的治理/政策，不打开无关风险内容或把四条视作 FAIR 检索；FAIR 精确 CDX 与 Anthropic/DeepMind 精确 CDX 空，Google Pubs 精确 CDX 请求 TLS 失败，目录仍须找原始近邻或具名证据。Hunyuan 按用户暂停，不访问。
- Pubs 后续正向重试：[02-22 16:53:49Z 原榜 HTML](https://web.archive.org/web/20230222165349/https://research.google/pubs/) 已读，标记为北京 02-23 00:53；HTML 的 identity 响应不是同等有效正文，以上普通回放可读。关联 [02-22 16:53:57Z 指纹数据](https://web.archive.org/web/20230222165357id_/https://research.google/static/data/publications-95dd7ba9d499c1ad903245d241eb1871a9ec30959f7755c46ea2866cf61c36b7.json) 实取 gzip，解码 `publications` 15,053 条，其中 `year=2023` 为 90。字段只有年、作者、题名、刊会等，不能按北京日筛选。同期有可用日期的具名原发或题录才解除这项限制。Anthropic 最近 03-09，DeepMind 02-16，FAIR 02-22 11:40:43Z 在本窗前；没有用窗外目录补当天覆盖。

## 首批拟入选

以下 v1 唯一提交和 DataCite 登记用 UTC，登记列日期为 2023-02-23。

| 原始确版 | 提交 → 登记 | 新机制、约束或反证 |
| --- | --- | --- |
| [Reduce, Reuse, Recycle v1](https://arxiv.org/abs/2302.11552v1) | 02-22 18:48:46 → 02:03:09 | 多个噪声层 score 的组合通常不是从组合 clean density 做前传所得；既有逆向 sampler 不能简单沿代数合并结果走，测试分层 MCMC 和显式能量的得失，须分清附加模型求值和 Metropolis 资格。 |
| [Test-Time Distribution Normalization v1](https://arxiv.org/abs/2302.11084v1) | 02-22 01:14:30 → 01:51:30 | CLIP 单例打分缺训练时的负样本分布，作者用现批均值代理而不更新参数；系统行动是选择是否允许同批例参与读出，须核 batch 组成、分布偏移且不当单请求基线。 |
| [Directional Stimulus Prompting v1](https://arxiv.org/abs/2302.11520v1) | 02-22 17:44:15 → 02:02:22 | 小策略为每个输入生成不同离散提示，冻结生成端不是没有优化；分开训练 reward、调用预算和下游评价，只审普通摘要/对话，不研究权限规避。 |
| [How Does ICL Help Prompt Tuning? v1](https://arxiv.org/abs/2302.11521v1) | 02-22 17:45:12 → 02:02:24 | 不把离散示例与学习向量当简单叠加；示例相似性、跨任务迁移和训练波动决定组合收益，保 IPT 退步对照。 |
| [Debiased Distillation by Transplanting the Last Layer v1](https://arxiv.org/abs/2302.11187v1) | 02-22 07:41:09 → 01:54:01 | 即使教师去偏，偏样本仍会把学生重新推向伪相关；直接迁最后层和重权中间表征相较 logits 模仿是不同决策，后续核 worst-group、平均表现及偏差标签的权限。 |
| [KS-DETR v1](https://arxiv.org/abs/2302.11208v1) | 02-22 08:48:08 → 01:54:32 | 标注掩码辅助的权重/值从辅助 attention 直接共享到推理主路径，不只输出蒸馏；训练使用额外标注、推理不读取，须核不同检测器配置及训练侧代价，不推广成所有视觉模型。 |

分层排除/待核：Prompt Pattern Catalog [2302.11382](https://arxiv.org/abs/2302.11382v1)只审普通题摘，目录化已使用的提示写法且没有本项目需要的新机制或共同评价，未打开原文附录或受限应用；Edgeformers [2302.11050](https://arxiv.org/abs/2302.11050v1) 的文本边注入是固定图上的局部表示接口，实验是边/节点分类与链接预测，不把它当通用检索或语言训练，若有新受控迁移方向再定点核。旧日提交的 [FAQD v1](https://arxiv.org/abs/2302.10899v1) 是有潜在贡献的量化中间教师约束；提交 02-10 01:00:49Z，登记 02-23 01:46:57Z，最早界跨多日，须同日原榜、具名作者原发或可直接绑定确版公开的证据。无 Books 写入，等非作者首批校准并继续机构来源。

FAQD 后续具名恢复：[作者 UCI 书目](https://www.math.uci.edu/~jxin/signals.html)只列同题 IEEE Access 2023；[Crossref 正式刊版](https://api.crossref.org/works/10.1109/ACCESS.2023.3297890)实返 `published` 仅 2023、`created` 为 07-21 17:36:26Z，二者均不给 2 月 v1 首公开日。[作者仓](https://github.com/lzj994/FAQD)指向同 arXiv PDF，官方 repository API 403；作者仓与未加版本 arXiv abs 的精确 CDX 自 02-01 至窗尾均实返 `[]`。不以第三方的提交日或后发元数据代公告；仍待同期原榜、原邮件或可定日的同版正文。六份首批 exact v1 HTML 已缓存，仅准备原件，未提前签证据或 Books。
