# 2023-12-15 Daily：独立首批校准

非本日作者：12-06～12-10 日期隔离作者。2026-12-09（北京时间）。核 [首批发现](DISCOVERY.md) 的十项拟入选、排除/修订样本和日期；不代证据及 Books 复核，不签 §6。

本窗 BJT 12-14（UTC `[12-13 16:00Z, 12-14 16:00Z)`）。独立重放 [05:02:40Z](https://web.archive.org/web/20231214050240id_/https://arxiv.org/list/cs/new)和 [15:47:41Z](https://web.archive.org/web/20231214154741id_/https://arxiv.org/list/cs/new)，均实际 HTTP 200、三栏 Thu, 14 Dec 23，339/60/208；校正解析为每条榜头第一个 arXiv ID 而非正文引用后，栏目、顺序、ID、标题、类别、题摘和备注一致，结构 SHA-256 `1eacb87e6bd8bbb39da2608eb6d6609aeb7b6ab227b7f2326e5dc7791fd7184c`。跨窗先前分发仍须按具名线索核查，不把 607 栏位当已审家族数。

| 首批样本 | 独立准入和证据要求 |
| --- | --- |
| N3 Elastic Reset | 留，深入。在线权重定期回到 EMA，EMA 另有回到底座的重置，不是同时操作三个模型或显式 KL 惩罚。逐组核相同步数和 reward–drift 取舍，不外推真实 RLHF 训练稳定性。 |
| N91 Tell, don't show | 留，深入。小幅 log-likelihood 偏移及规模趋势弱于“形成逻辑能力”，以冲突样本和关键词消融为主体，天气场景不是准入理由。 |
| N152 Modality Plug-and-Play | 留。选择模态与后部可连接 block 的运行时修改不是跳过全部视觉编码；核为实现适应承担的训练、时延和 GPU/FLOPs 分母，不从 QA 声称物理闭环。 |
| N181 CBQ | 留。分开重叠跨块误差传播、clip/scale 异常值、LoRA-Rounding，以及最终位宽。不同位宽的准确度不自动提供硬件内核或端到端吞吐。 |
| N197 SwitchHead | 留，深入。MoE 路由价值/输出层与所需注意力矩阵个数是不同工作量，不改变未跳过矩阵的序列长度阶数。保相同参数预算、场景长度、实际 kernel 和测量口径。 |
| N279 Chat-3D v2 | 留，窄审。项目名 v2 对应首版 arXiv v1；属性 token 与关系 token 需要稳定对象身份，不保证跨帧重识别。和更早 Chat-3D 比直接证据，不能拿整体 QA 分数单独归因给 ID。 |
| N332 Internet Petals | **改项只保实质新增证据。** [既有 Petals v2 §2.1、§3.2](https://arxiv.org/html/2209.01188v2)早已明记服务端 KV、客户端保存各 stage 旧输入、掉线换同块服务器及负载平衡，不能以“双缓存/故障恢复/分配首次出现”准入。对照 [12-14 新榜原稿 §3.2–4](https://arxiv.org/html/2312.08361v1)，只留旧稿未有的精确机制变化或地理部署/故障负荷对照；逐一核旧稿配置，未证明实质新增则去重。 |
| Weak-to-strong | 留，深入。官方 [RSS](https://openai.com/news/rss.xml)实取 `2023-12-14T00:00Z`＝BJT 08:00，早于同家族 arXiv 也不影响本窗作者技术公开。优先 TRAIN-RLHF（Ch31，仅若采用命题是弱教师标签与置信训练目标），Ch66 不重复收结果。强模型真标签上界和弱模型精度是不同参照；不可把设定中的恢复比例推成超人监督保证。 |
| Practices for Governing Agentic AI | 窄留为候选。[RSS](https://openai.com/news/rss.xml)实取 `2023-12-14T08:00Z`＝BJT 16:00；[作者原文](https://openai.com/index/practices-for-governing-agentic-ai-systems/)定性为待 operationalize 的建议。只核确有角色、可观察台账/责任交接、停止或验证条件的机制；宣言本身不能支撑工程采用或“效果已验证”。 |
| FunSearch | **窄留 Ch79 的通用 Agent 搜索机制，不采数学/科学应用。** [作者原发](https://deepmind.google/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/)和[出版方 DOI 日字段](https://api.crossref.org/works/10.1038/s41586-023-06924-6)皆为 12-14；Crossref created 12:02:21Z 不冒充网页公开秒。作者公开了生成、外部评价和候选库回流三角色，可独立审 evaluator 可定义、成本/预算和目标错设边界；不收专题数学成果、领域研究路线、未公开模型规格或通用正确性。若最终证据只剩领域成绩，按范围排除。 |

- **代表排除纠偏：** N116 Stable Rivers 是现有生成系统应用于地学，没有可归为本项目的新增机制。N7 [PaperQA v1 §3、Table 3](https://arxiv.org/pdf/2312.07559v1)确含查询/证据迭代、逐块摘要及相关度重排，也有 Vanilla RAG 和 No Search 对照（各消融单次，未单独隔离重排的跨域增量）。仍不纳入本窗：主要目标和实证是暂停范围的科学全文问答；不能声称其“没有对照”，也不能借通用 Agent/RAG 节点纳入 LitQA 成果。
- **Imagen 2：** 我重新确认 Cloud 原字段 `2023-12-13T15:00:02-0800`＝BJT 12-14 07:00:02；日期有效，产品许可/示例与训练架构证据不同。只按可证的服务/水印契约考虑，不从宣传提炼定量机制。DPO、ReST-EM 仍按具体修订及早版本去重，不把当前 abs 文本充当当天增量。
- **查漏抽样：** N264 [Clockwork Diffusion](https://arxiv.org/abs/2312.08128v1)以可训练低分辨率代理按步重用，与无训练直接缓存旧特征不是一机制；需补筛 8-step 条件、实测 latency/FLOPs 和蒸馏开销。N160 原榜真实 ID 是 [2312.07910v1](https://arxiv.org/abs/2312.07910v1)，非备注引用的 2306.04528；[PromptBench PyPI](https://pypi.org/pypi/promptbench/json)显示 0.0.2a0 为 11-27、0.0.1 为 12-05，所以只定点对照本日正文新增的防御性评估契约；已有实现和不安全复现不计入。修订 #516 Norm Tweaking 与 #572 Fast 2-bit LLM 列入按版本定点筛选，不计为当日新文。其它来源、完整修订和 Books 尚未验收。
