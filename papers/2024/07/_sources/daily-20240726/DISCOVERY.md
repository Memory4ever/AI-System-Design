# 2024-07-26 Daily：来源停点

本窗为北京时间 2024-07-25。执行于 2026-12-03（Asia/Shanghai）。本页保存查询与筛选依据，最终证据和状态见[日报](../../26/README.md)。

- [arXiv CS 官方三段回放](https://web.archive.org/web/20240725015411id_/https://arxiv.org/list/cs/new)抓取于 `2024-07-25T01:54:11Z`，本地原正文 `/private/tmp/asd-julaug24.Wfv7wY/20240725.html` 的 SHA-1 Base32 `W774DMK5J7VOGQH2IKHOIMFXQEX2S6ZB`。三段均为 Thursday, 25 July 2024，分别 331 New、50 Cross、245 Replacement；不是候选数，不以时间戳当逐篇发布日期。
- [OpenAI SearchGPT 原发布](https://openai.com/index/searchgpt-prototype/)为 07-25；[官方 RSS](https://openai.com/news/rss.xml)该条 `Thu, 25 Jul 2024 00:00:00 GMT`。只检查是否明确披露新的检索/出处呈现接口和证据，不能由原型名称反推出排序、索引、幻觉表现或生产效果。
- [Google DeepMind 07-25 AlphaProof / AlphaGeometry 2](https://deepmind.google/blog/ai-solves-imo-problems-at-silver-medal-level/)同一发布面，原文后来补了 2025 年的方法文章链接，不能倒入 2024。只定点判断可迁移的“可验证目标、搜索与训练反馈”是否是当日机制增量；不研究领域求解、竞赛题或 AI for Science 应用。作者明确题目经人工形式化、部分题用时超过比赛时长，不能把分数写成等条件参加比赛或通用自然语言推理结果。
- [DeepSeek 07-25 API 更新](https://api-docs.deepseek.com/updates/#date-2024-07-25)列 JSON Mode、Function Calling、分属两个接口的 Prefix/FIM Beta 及输出上限；原文可证版本化接口，不证明约束解码算法、任意 schema 服从、权限授予或一般模型质量。前一日 Coder-V2 型号更新是不同事件，8 月磁盘缓存晚于本窗。

## 发现切片与停点

- 官方回放三段均为完整单页，SHA-1 hex `b7ffc1b15d4feae340fa428ee430b7812fa97b21`。对 `cs.CL/LG/DC/AI` 查基础语言模型、训练/遗忘与微调、事实性、检索/长上下文、Agent/runtime、部署测量、GPU 和通信；对 `cs.CV/RO` 查多模态基础模型、生成、世界状态与控制；对 `cs.AR/PL/OS/PF` 查编译、kernel、显存、调度和性能；对 `cs.IR/MA` 查 RAG、证据迁移和 Agent 协作。复用了 `browse.rb` 对题名及可见题摘进行主题/同义表达提取（如 `large language model`、`foundation model`、`LLM`、`multimodal`、`vision.language`、`world model`、`GPU`、`CUDA`、`KV cache`、`speculative decod`、`mixture.of.expert`、`low.precision`、`quantization`、`fine.tun`、`throughput`、`tool.call`、`retrieval.augmented`、`consistency`），另浏览同主题标题确认 Cheems、CMR、Scalify、VisMin、OpenDevin、PyBench 和 SPLAT 等不同命名。身份按 arXiv ID 去重；在三个段落各自结束处停止。未作全 CS 或所有替换逐项审阅。明确暂停主题及不可分割来源不处理。
- 初筛通过的论文用正式榜定当窗公开事件、用官方 abs submission history 固定 v1 或当时替换版、用 exact HTML 证据正文；正文页顶的提交日/时刻不冒充公告日期。有现成后续替换时仅查会影响原结论的标记，不把 2025 改版倒灌给历史 v1。官方机构稿沿首发正文/正式更新记录去重；证据供归属用，不用候选之外的辅助榜单替代结论。
- 来源补查限当日并用相邻日期夹住窗口；Seed 官方接口 2024 年过滤，论文英文页 token `0/20` 的日签越过 7/25（07-29→07-10），后页 `40` 显示终止；博客英文 `0/20` 与中文 `0/20/40` 均到 `has_more=false`，没有把 `total` 当实收材料数。英论文实收 19+18+10/52，中文三个页 0/52；英博客 2/31、中文 2/43。两 locale、两类型用 `count=60` 复查，`next_page_token` 仍为 20，同样欠行。用 Wayback CDX 对 Anthropic Research、智谱 Research、Seed 英文论文目录、文心中文博客、MiniMax 两语博客精确 URL 查询 `from=20240724&to=20240727&filter=statuscode:200` 均 HTTP 200 空索引，不作为官方源零命中。百度另可恢复千帆 2024 年 7 月官方更新记录，但现有档案范围与替代条件见日报 §2/5。ICML 只核被触发的版本归属，不扫描同年 OpenReview 条目；PMLR v235 的官方发布仓注明卷 7/08 出版，会议日程本身不是逐篇首发日期。

## 分层排除和修订边界（供独立抽检）

| 事件 | 最近影响判断的证据与处置 |
| --- | --- |
| [CompBench](https://arxiv.org/abs/2407.16837v1) | 读完整题摘，并定点 §3–5 问题构成：比较视觉/语义相关自然图对可扩大比较切片，未提供只变一个视觉语义因素的干预，也未在所查结果建立影响主线假设的独立反证；不把八个类别和排行榜本身当贡献。它与 VisMin 的最小编辑对照不是重复。 |
| [PyBench](https://arxiv.org/html/2407.16732v1#S5) | 原先只见五类新任务拟排；完整题摘提示四类训练数据，定点 §5.1–5.2/Table 4 发现同家族数据不足、加多轮执行反馈才改善的对照与移除同类数据后的逆向现象，因此改判入选。只采 benign 评价/训练的高层证据。 |
| [Cheems](https://arxiv.org/html/2407.16958v1)；[NTK-CL](https://arxiv.org/html/2407.17120v1) | 前者定点 §2–3，SSD/Attention/位置编码/专家改动并列，未以本窗可采证据隔开单个安排对主线的独立适用边界；不从综合小模型数值颁发通用替代。后者有 NTK 假设下的任务特征约束与 EMA，但首版对照只支持局部图像类增量适配，未闭受训 adapter 与实际语言模型异时知识更新之间的条件桥；不推广其结论。 |
| [Generation Constraint Scaling](https://arxiv.org/abs/2407.16908v1)；[The Price of Prompting](https://arxiv.org/abs/2407.16893v1) | 前者把外部记忆 readout 缩放用于实体短文生成，摘要没有给支持比例变化与基础模型一般 factuality 之间的证据；不从一个生成任务迁移到通用控制。后者采集部署能耗与 prompt 属性的相关性；没有快慢/质量配平后的新控制选择，不从相关性决定变更预算；与 MELT 可定位的同设备同模型功耗档对照不同。 |
| [Tree-Planner arXiv v2](https://arxiv.org/html/2310.08582v2) | v2 对 v1 确增 Best-First 对照，但 [ICLR 2024 正式稿 p.18 Table 7](https://proceedings.iclr.cc/paper_files/paper/2024/file/d53538ba21c05fa361d2b21704172753-Paper-Conference.pdf#page=18) 已有同设置与相同的四行对照；本窗同步不是新证据。 |
| [Arrows of Time v4](https://arxiv.org/html/2401.17505v4) | exact v3→v4 的 §2/Table 2 纠错：原 v3 把 Transformer 参数行复制到了 GRU/LSTM；v4 的 RNN 参数为 26.1M–101M，表中正/反方向损失与相对差仍一致。不可再引用 v3 主张两表同尺寸跨架构对比；该更新不改变原稿的架构内方向结论，不当独立新机制。 |
| [Q-Sparse v3](https://arxiv.org/html/2407.10969v3)、[低秩训练短稿 v2](https://arxiv.org/html/2407.09835v2)、[LWM v3](https://arxiv.org/html/2402.08268v3)、[MambaMixer v4](https://arxiv.org/html/2403.19888v4) | 分别定位到 §2 的旧稀疏机制表述、与较长前稿对应的 Related Work、文内引用/术语调整、以及恢复与 v1 相同的章节/实验正文；未拿标题/修订标签另立设计增量。 |
| [LayTextLLM v2](https://arxiv.org/html/2407.01976v2)、[无关输入 v3](https://arxiv.org/html/2404.03302v3)、[MetaLLM v2](https://arxiv.org/html/2407.10834v2) | LayTextLLM 的 coordinate 附录只说明已用布局边界的解码/可视化，现有 layout 表示机制无新对照，§4 主要报告口径修正，ChartQA 有自用 OCR 所以仍不能横比；后两篇对前版逐节正文/表格无实质改动。 |
| [Watermarks in the Sand v4](https://arxiv.org/abs/2311.04378v4)；[RigorLLM v2](https://arxiv.org/abs/2403.13031v2)；[LLMmap v2](https://arxiv.org/abs/2407.15847v2) | 仅核防御证据边界。前者 v3→v4 不改变理论适用前提/指标；RigorLLM v2 的防御讨论继续限定在局部 benchmark 与已有防线，没有独立部署或新增覆盖结论，不采用攻击生成或未证明的安全承诺；LLMmap 的版本差额集中在主动识别策略/测量，不纳入实现或利用路线。 |
| [AlphaProof / AlphaGeometry 2](https://deepmind.google/blog/ai-solves-imo-problems-at-silver-medal-level/) | 同一官方 Science 发布不进入本阶段；2024 公告证明的有限形式核验描述不足以把 2025 方法与独立模型系统结论前置，未转读领域求解、竞赛细节或后出的正文。 |
| [千帆 2024 年 7 月更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) | 同页还有 2025 年 7/25；严格取 2024 月表。SFT/DPO/KTO/RLHF 的四种数据形态单样本最多 150 轮；SFT ERNIE-3.5-8K、KTO ERNIE-Tiny-8K 单条 8192 tokens 是该配置限制，模型广场 0701 并非今天首次发布模型。仅接口边界，无训练机制/质量可独立采用，关闭；不采定价动向。 |

连续时间信号：MINT-1T 的 Salesforce 页面 `article:published_time=2024-07-24T20:43:23+00:00`（北京时间 07-25 04:43:23），[同时代作者仓固定提交](https://github.com/mlfoundations/MINT-1T/commit/932950b025a5a98bb2770d26c09c8f2b05a18b00) metadata 07-24 18:18:40 UTC 为增加数据链接，不把提交时间等同可下载时刻。作者 README 另标原报告 06-17。ALT 的 [MFHAIA 日程](https://sites.google.com/view/mhf-icml2024/home)现场 07-26；Scalify 的 [JAX repo 公开 issue](https://github.com/graphcore-research/jax-scalify/issues/89) 已有 1 月实现，2024 WANT 论文与 arXiv 稿去重不倒推代码首发。两个允许条目的 OpenReview 论坛遇验证页、notes API 403；作者关联的稿与 ICML 公开日程、arXiv replay 仍能区分本次论文证据及早期 artifact；不把私有投稿截止当证明早已公开。OpenDevin 有 [4 月公开项目 commit 列表](https://github.com/OpenHands/OpenHands/commits?after=c5ace563c440a11f8f8f0f01f9a8d79ee09ce4d7+3814)，不称新软件首次上线，只评当窗精确作者论文的共同架构/评估记录。

AIR-Bench [exact v1](https://arxiv.org/abs/2407.17436v1) 位于本窗 New；[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2407.17436) 的唯一 v1 提交是 07-11 `21:16:48Z`、登记 `2024-07-25T01:54:51Z`。同一作者团队的 [Lapis Publications](https://www.lapis.rocks/#publications) 标示 07-11，但只指向同一 arXiv 记录，不是独立早发原件；[Stanford artifact 元数据](https://huggingface.co/api/datasets/stanford-crfm/air-bench-2024/commits/main)有 6 月仓库活动，不代表 v1 论文正文早发，也不据 commit 时间声称 artifact 当时可下载。故只以本窗正式榜的论文新证据入选，定点防御评价，未打开或使用题目/输出或其它敏感内容。课题首发不同于作者的既有治理分类与数据物料。
