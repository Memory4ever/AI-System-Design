# 2023-06-21 Daily：首批独立回执

复核者：Wegener（非报告/提案作者；Bohr 已确认不重叠）。窗为北京时间 2023-06-20（UTC `[06-19 16:00, 06-20 16:00)`）。本回执通过 RoboCat 准入、核心证据和已核样本，保留下面的限定；不签整日 §6、不改主稿、原发现或 Books。

## RoboCat：通过，保留证据限定

- 独立重取[作者公告](https://deepmind.google/blog/robocat-a-self-improving-robotic-agent/)和[官方托管 PDF](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/robocat-a-self-improving-robotic-agent/robocat-a-self-improving-foundation-agent-for-robotic-manipulation.pdf#page=14)。公告标 06-20；页面零点字段不作精确发文时刻。技术稿 50 页、26,052,124 字节，SHA-256 `16c45e674707d77e71750a5540e64c45298dd56e783538c51fc57bd9370748ee`，对象 `Last-Modified` 是 06-19 16:59:18Z；只证当前核验载体及元数据，不证历史匿名 ACL。[arXiv v1](https://arxiv.org/abs/2306.11706v1) 06-20 17:35:20Z 提交，见窗后 06-21 公告 New #674；[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.11706)登记 06-21 02:17:36Z，由 `arxiv.content`、`findable`，不改称首发秒值。两事件不重复计分。
- §2.1.2 与 §2.2：先由真人示教适配专用采集策略，再执行采集、据相应目标规则做事后重标记，然后用新旧数据离线训练下一代通用策略。**建议正文写窄：** 学得的成功判据用于语义等价目标的 hindsight 重标记，亦可辅助复位决策；不能将「筛选」写成每条自产轨迹都必须经同一成功分类器。判据本身使用人工标记，最终评价单独人工计数；不是无监督、自主在线改权重或安全保证。
- §5.3／PDF 第 14 页实际读图：Figure 10 的两侧同为 364M、各目标任务同有 500 条人类示教，本体两栏是 Sawyer 蓝叠绿 27%→46%、Panda 水果提起栏 1%→13%；后者是图给的栏，不拆成每个水果都获得同样效应。增加自产轨迹不保持总样本数/采集复位费相同。Figure 11 的 Sawyer 搭塔 37%（产数据策略）、42%（自产记录与演示的合并口径）、23%（通用策略评价）不是三套部署策略；这是通用模型并非每项获益的反例。博客 36%／74% 是各适配 500 条情况下初始/最终模型的相同未见任务集合比较，训练混合与轮次一并变化，不给自产数据单一归因，不把「更丰富训练」解释成已核实模型参数数变化。
- 接受 2+2+3=7 和不另改 Books。最接近的实读正文是 Ch26 [数据演进](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#数据演进从专用演示到多来源对齐)的派生标签 provenance 与本体实际验收，及同章 [受限离线增广相邻正文](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md:637)明确分离执行、成功筛选、训练与独立回归。那一例是模拟二技能组合，不是 RoboCat 的真实采集或同口径数字；覆盖的是这一分工与预算原则。RoboCat 的特别价值是具名历史实机对照，留日报，不套模拟数字，不把它升级为通用机制或生产结论。

## 榜单与已覆盖的机构切片

- 实取[06-19 16:57:00Z](https://web.archive.org/web/20230619165700id_/http://arxiv.org/list/cs/new)、[06-20 15:21:33Z](https://web.archive.org/web/20230620152133id_/https://arxiv.org/list/cs/new)、[窗后 06-21 01:39:34Z](https://web.archive.org/web/20230621013934id_/https://arxiv.org/list/cs/new)。只取 `<dt>` 主 Abstract ID，两窗内样本同序 294/39/159（492），窗后 682/131/486（1,299）；按榜位、Tab、ID、LF 的两种哈希复算等于原记录。旧榜题头 Mon 19 Jun 不是美东 06-19 晚复刊；[时期官方日历](https://github.com/arXiv/arxiv-docs/blob/5d5a52ed02cbb4ab5b41286936d12bbbeb42c689/source/help/availability.md#L33-L40)明确 Mon 19 June 停发。同窗 CDX 有 60 个捕获、五摘要；本回执只签已核的两种响应摘要窗口样本及下一期边界，不签其余三种响应或独立分类回放。
- 实取 OpenAI RSS 的 1,481 条本窗为 0，邻接 06-13 和 06-28；Anthropic 旧 News 的两个六月公开日 06-13、06-29，限旧 News 切片。Google 月档两页实取，06-18 至 06-21 夹界，不能替两家 Publications。Meta 窗口切片实取 Omni3D 与 CITADEL 标签的上下文；[Omni3D v1](https://arxiv.org/abs/2207.10660v1)、[CITADEL v1](https://arxiv.org/abs/2211.10411v1)已含各核心机制，后来索引标日不是实质修订；未签 Meta 历史目录。Seed 英语现行论文 10+1，最后页无下一页，博客英语年筛 0；不代旧分页。抽核 [ERNIE-M 4.27.0 实现](https://github.com/huggingface/transformers/blob/v4.27.0/src/transformers/models/ernie_m/modeling_ernie_m.py)与 [03-15 发布元数据](https://api.github.com/repos/huggingface/transformers/releases/tags/v4.27.0)，文档日期不作新技术发布。其余机构只保持主稿原约束，不以此次样本声称 14 行全已独核。未访问腾讯。

## 留给作者的恢复项

Google Research／DeepMind 的同窗 Publications 后端或具名原发、Meta/FAIR 同期可分页旧目录、Seed 旧分页缺项及中文论文/博客、MiniMax 中文旧档仍归 Bohr；没有证据则按相应原件恢复条件隔离。若要把 arXiv 从两份代表提升到全摘要组，再看三组 `G4A6...`、`TPIQ...`、`N2W3...` 的有界回放，不扩成 492/1,299 篇队列。新增当窗候选需另交独核；未处理完不得调用本回执签整日。
