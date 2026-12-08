# W07 旧周报：仅复用可核家族

旧稿只读入口：`git show 2040758:papers/2025/weekly/2025-W07/README.md`。其 02-10～16 窗口、把若干提交日写作首发、候选权重及 Books Gate 均不是本次事实。先从旧 Sources/Spillback 取具名身份，与 [七份日报](./DAILY_REUSE.md)正文及来源筛选账按精确 ID 对照；只对未处置、有实际贡献信号的日期、同版正文或版本差额重开。不重抓 Daily 全组，也不把旧榜的 73 家族转成审核配额。

## 已同日报归并

- [02-12 Daily](../../../02/12/README.md)：Compute-Optimal Test-Time Scaling、OREAL、Matryoshka Quantization、Jakiro、Hephaestus、ReasonFlux、EVEv2。保持日报的实际 02-11 公开归属和具体证据；旧稿的 “02-10” 多为提交日。
- [02-13 Daily](../../../02/13/README.md)：Online Scheduling with KV Constraints、100B VLM、Auditing Prompt Caching（仅可隔离的非操作性防御层）、LASP-2、CodeI/O、Mask-Enhanced AR、BenchMAX、DPO-Shift、Next Block Prediction。保留安全审阅边界和各家族既有处置，不复述风险方法。
- [02-14 Daily](../../../02/14/README.md)：TransMLA、Distillation Scaling Laws、Continuous Concepts、WorldGUI、Danger of Overthinking、Selective Self-to-Supervised Fine-Tuning、Coupled Adam。只在综合引用必要证据。
- [02-15 Daily](../../../02/15/README.md)：CRANE、IHEval、EmbodiedBench 已审；[泰语合并、CALM、多模态 RAG 综述](../../../02/_sources/daily-20250215/DISCOVERY.md#早稿版本与排除)已按具名理由排除，无新证据不翻案。

## 具名可判的日期和筛选

使用[当期归档规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)的美东 14:00 截止、20:00 公告；2 月为 EST，公告最早界 `01:00Z` 对应北京 09:00。取精确 v1 的 arXiv 提交与同 DOI 登记的 `arxiv.content / findable / registered`。以下原字段统一 UTC，注册只提供最晚界。此处不靠宽榜重开当日日源。小分/旧稿据称全文通过不能替代本次证据。

| v1 家族 | Submitted / Registered（UTC） | 判读与具体筛选 |
| --- | --- | --- |
| [Efficient-vDiT](https://arxiv.org/abs/2502.06155v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2502.06155) | 02-10 05:00:56 / 02-11 04:27:08 | 北京 02-11。v1 将空间 tile 稀疏与少步蒸馏分开且给出组合反侧，不能仅以视频任务窄排除；拟定点核 §3、§4、App.D/Table 7。 |
| [Interpretable and Testable Vision Features via SAE](https://arxiv.org/abs/2502.06755v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2502.06755) | 02-10 18:32:41 / 02-11 04:41:56 | 北京 02-11。发现特征与干预测试分开是有意义的差额，拟查固定编码器/任务下的控制；不以现版改题重写 v1。 |
| [InSTA](https://arxiv.org/abs/2502.06776v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2502.06776) | 02-10 18:54:05 / 02-11 04:42:26 | 北京 02-11。由固定站点人工示例切到广域候选轨迹，再用可测误差的判定筛选并比较行为迁移，有直接数据系统取舍；只审常规站点导航数据及判定盲点。现 [作者页](https://data-for-agents.github.io/) Qwen 3 等结果不属 v1。 |
| [Sky-T1 学术技报](https://arxiv.org/html/2502.07374v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2502.07374) | 02-11 08:48:48 / 02-12 03:08:56 | 北京 02-12。相比 [01-10 Preview](https://novasky-ai.github.io/posts/sky-t1/) 已公开的示例配方，v1 §§4.1–4.2 增加内容/结构两类干预。拟入选技术证据而不是新模型；[02-11 小模型 RL 发布](https://github.com/NovaSky-AI/SkyThought#news)另为工件线索，不和 32B 证据合并。 |
| [Goedel-Prover](https://arxiv.org/abs/2502.07640v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2502.07640) | 02-11 15:27:35 / 02-12 03:15:41 | 北京 02-12 arXiv 公告。[权重历史](https://huggingface.co/api/models/Goedel-LM/Goedel-Prover-SFT/commits/main)含 01-29 北京上传；[02-06 固定卡](https://huggingface.co/Goedel-LM/Goedel-Prover-SFT/blob/64f961758ab18f4ae31bb830dab7ac2ee6b53067/README.md)、[02-07 早期项目文件](https://raw.githubusercontent.com/goedel-lm/goedel-lm.github.io/85ed7cf79bc4989e55c0e67ddca0b614d1bb533d/index.html)已讲训练与双形式化器，且项目文件中的 arXiv 引用仍为待出。[窗中页面差分](https://github.com/goedel-lm/goedel-lm.github.io/compare/85ed7cf79bc4989e55c0e67ddca0b614d1bb533d...70571a073bc503a3faaf14b50f2c20adff8d243e.patch)才接 arXiv；提交不是 Pages 部署证明。候选仅限 v1 切分编译、保义与证明成功的 Tables 1、2、7 对照，不作新模型或新玩法。 |
| [DarwinLM](https://arxiv.org/abs/2502.07780v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2502.07780) | 02-11 18:59:35 / 02-12 03:19:07 | 北京 02-12。以阶段性恢复后排序筛选剪枝结构，改变不能靠零步剪枝分数选择的判断。拟定点核 §3/4 及搜索成本，后续 v2–v4 不倒填。 |
| [We Can't Understand AI Using Our Existing Vocabulary](https://arxiv.org/abs/2502.07586v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2502.07586) | 02-11 14:34:05 / 02-12 03:14:18 | 北京 02-12。保留立场与两个 PoC 的身份，不说完全没有测试；题摘只表明长度/多样性可控，未隔离新控制器相对已有 steering 的收益或成立边界，暂不进入本项目审阅队列。 |
| [Show Me the Work](https://arxiv.org/abs/2502.09083v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2502.09083) | 02-13 08:56:25 / 02-14 02:57:35 | 北京 02-14 arXiv。职业访谈支持该任务的证据定位、可复核性与未知项需求；题摘没显示超出已有溯源设计的通用干预或反证，不因访谈体裁本身排除。 |
| [ImageRAG](https://arxiv.org/abs/2502.09411v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2502.09411) | 02-13 15:36:12 / 02-14 03:05:27 | 北京 02-14。既有 reference-conditional 生成器可接动态检索而不专训 RAG，有条件替代；拟核检索/手选参照、质量反侧和成本，使用 v1 不倒灌 2026 v2。 |
| [EQ-VAE](https://arxiv.org/abs/2502.09509v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2502.09509) | 02-13 17:21:51 / 02-14 03:07:50 | 北京 02-14。改变 latent 几何可使下游生成更易学习，即使重建相近；拟核 §3–4 的两个阶段费用、重建及反侧。v2 周五提交不能当同周公告。 |
| [CAPI](https://arxiv.org/abs/2502.08769v1) · [DOI](https://api.datacite.org/dois/10.48550/arxiv.2502.08769) | 02-12 20:17:10 / 02-14 02:50:03 | 北京 02-14。稠密 teacher cluster target 替代原始重建或直接 embedding 距离，值得核表示稳定性与 matched linear probe；[同名 TMLR 正式版](https://openreview.net/pdf?id=Ycmz7qJxUQ)日期为 2025-05，根论坛 challenge 后停止。暂无证据需要倒填 TMLR 后版。 |

## 不按旧稿移入本窗

- [LLaDA v1](https://arxiv.org/abs/2502.09992v1) / [DOI](https://api.datacite.org/dois/10.48550/arxiv.2502.09992)：UTC 02-14 08:23:51 提交，周日美东公告最早界 UTC 02-17 01:00，上界 02-17 02:53:41，均北京 02-17。当前[作者 README](https://github.com/ML-GSAI/LLaDA#news)回顾将提交与权重都标 02-14；所指 [Base](https://huggingface.co/api/models/GSAI-ML/LLaDA-8B-Base/commits/main) / [Instruct](https://huggingface.co/api/models/GSAI-ML/LLaDA-8B-Instruct/commits/main) 主支最早记录均 02-19；权重分别见 [02-20 Base](https://huggingface.co/GSAI-ML/LLaDA-8B-Base/commit/a4db48e28f0b236d6c5f91687838185a3fb7d25a)、[02-20 Instruct](https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct/commit/6059b30c9531767ce47e0ca6a8161a6bb0c67693)。这两个工件不支持该 README 的日期，后续评论和索引也不代替记者/作者当时已发布正文的原件。只有同内容较早实物或当时官方发行记录可重开。
- [MUDDFormer](https://arxiv.org/abs/2502.12170v1) / [DOI](https://api.datacite.org/dois/10.48550/arxiv.2502.12170)：UTC 02-13 10:26:27 → 02-19 03:01:03 仅为提交/最晚界，单靠正常日程不能压成一个自然日。[已验收 02-20 Daily](../../../02/20/README.md)用其精确公告证据归北京 02-19，不改归属。
- FoNE `2502.09741`、ZeroBench `2502.09696` 的提交晚于美东周四截止；Precise Parameter Localization `2502.09935`、Diverse Inference `2502.09955`、Data Valuation `2502.09969`、V2V-LLM `2502.09980`、Small Models Big Impact `2502.10140`、STMA `2502.10177`、Step-Video-T2V `2502.10248`、AdaPTS `2502.10235`、CLaMP 3 `2502.10362`、Region-Adaptive Sampling `2502.10389`、MM-RLHF `2502.10391`、TSP3D `2502.10392` 是美东周五截止前批。上述逐个请求精确 DataCite DOI，均为同客户/findable，注册 UTC `02-17T02:46:31Z～03:03:33Z`，最早界 UTC `02-17T01:00Z`，均北京 02-17，不把旧 UTC 提交日或 HF 推荐日期移回。
- Native Sparse Attention `2502.11089`、Mirage of Model Editing `2502.11177`、ReLearn `2502.11190`、Knowledge Circuits `2502.11196`、Talk Structurally `2502.11098`、Dyve `2502.11157`、SURGE `2502.11167`、Cuckoo `2502.11275`：初次提交 UTC 02-16 起，最早可公开界已在 W07 外，同 DOI 注册也都在 02-18 UTC。只排 arXiv 事件，本次不替以后日报确定每项确切日期。
- CounterMATH `2502.10454`、ThinkDiff `2502.10458`：同一 v1 提交分别 UTC 02-12 02:01:10、05:30:08，登记 UTC 02-18 04:17:14、04:17:20。两包络跨周边界；[CounterMATH 项目](https://countermath.github.io/)及 [ThinkDiff 项目](https://mizhenxing.github.io/ThinkDiff/)作身份证据，先不拿页面题名/后续会议 PDF 判当窗。只在带日期官方原榜、寄送件或能界定的同核心作者发布到件时重开。
- MaRS `2502.07856`：UTC 02-11 14:57:33 提交、02-13 02:43:29 登记，下界 UTC 02-12 01:00 跨自然日；[ICLR 2025 正式稿](https://openreview.net/pdf/bc06d66af9a37a8dbca8de65f9cbe7ae98f26b65.pdf)具名同核，需根稿日期/明确新版差额才重开。当前不把新 arXiv 号当首公开。
- Google [Building AI for the pluralistic society](https://research.google/blog/building-ai-for-the-pluralistic-society/) 是当窗公开的研究方向综述：没有命题级新机制或独立反证，原件只列入筛选。旧稿具名金融 QA 属垂直应用（不强行映射长上下文 owner）；科学领域材料和可操作攻防只记排除范围，不访问必要外的方法/样本。
