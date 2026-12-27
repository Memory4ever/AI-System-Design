# 2023-05-12 整日非作者复核

复核者：主协调（非本日报作者）
结论：通过

- 独立复算 [05-11 01:41:59Z CS 原榜](https://web.archive.org/web/20230511014159id_/https://arxiv.org/list/cs/new) 1026100 bytes，SHA-256 `9e519fbae0310b7eeec96feaab00145f1d75085498811c09323ecf42d2b40cda`。三栏 313/29/178，13 个 arXiv ID 都在实际历史榜；第 14 个 PaLM 2 是当窗作者原报告，历史 PDF 实物与 Google 官网发布同窗，之后 arXiv 收录不重计。100K 作者帖可定在下一来源窗，官网正文的午夜是原字段不是独立首发证据，按 §5 本窗外部保留，不移动已确定日期。
- 读原报告 §2 两个规模点、表 1 及下游表：8.95B 的验证 loss 2.400、14.7B 的 2.406，后者下游略优是匹配算力配置下两种指标不同，不借仅作近似的 `6ND` 反解实际商用模型。FastServe 由另一个非作者的 [PRE](FASTSERVE_PRE_INDEPENDENT.md) 与 [POST](FASTSERVE_POST_INDEPENDENT.md)相互独立通过，语义、实际 Ch56 段和前后相合。服务首轮与 KV 粒度、平均完成时间与上线 SLO 分开。
- 全部候选的机制、主要证据、处置读回；代表确版核：IMP 的 47.6/49.9 只限同设图像任务下联合与交替，AttributionScore 的真实/生成样本不能合池，Embedding API 和 anchor 反馈有按语言/任务反退，跨语 ICL 的中西条目不共用外推，MMoT 的 Text/Sketch 可反向。XTab 是限定显存的表格任务，PMPO 只核既定提示配置，SGVL 关系 probe 与普通分类下降并存。ANALOGYKB 的同样本伪组合和 ChinaOpen 的同源同量清洗对照均足有界准入，分别不推通用推理或跨语因果。其余 Books 落点与实际正文或仅报告条件相合。
- QAMPARI 真增的是 v3 长尾答案覆盖和带真证据的 reader oracle；47.5/71.5 引用的是开发集参考，不能当真实检索效果。压缩子层、QuaLA、Out of BLEU 等具名旧版本定点核查，不从编辑或已在旧版的指标反侧凑新增。Meta 广告对照不能替基础系统选择；来源档案按各入口与原件类型隔离，Hunyuan 不重开。全日不作穷尽主张；结构校验不代逐项语义回执。
