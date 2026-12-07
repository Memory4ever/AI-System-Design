# 2024-11-13 Daily：2024-11-12 北京时间窗口的发现记录

检查日期：2026-12-02（Asia/Shanghai）。本日由官方目录、日期源与榜单重建；未读取旧 Weekly、Catchup 或其他日报来反推本窗。相邻日期只用于目录停止边界、已知家族首公开与确切版本判断。

## arXiv：宽榜只作原始索引

[官方 CS new 公告的历史快照](https://web.archive.org/web/20241112035156id_/https://arxiv.org/list/cs/new)返回 HTTP 200，`memento-datetime=Tue, 12 Nov 2024 03:51:56 GMT`（北京时间 11 月 12 日上午）；页面标题 `Showing new listings for Tuesday, 12 November 2024`。接收正文 3,681,283 字节，等于回放及 `x-archive-orig-content-length`，SHA-256 `f8d3032afc6c03a329144c4d647c9d4bbf03dfe22b6c6c2af209055bd90e68a2`。逐段配对实际 `<dt>` 的 item number、`/abs/` ID 和随后完整 `<dd>`，不是只读页头：

| 段 | 实际存在 | 首尾 item/ID |
| --- | ---: | --- |
| New | 694 | 1 `2411.05789` → 694 `2411.07240` |
| Cross submissions | 102 | 695 `2411.04370` → 796 `2411.07166` |
| Replacements | 470 | 797 `1309.0193` → 1266 `2411.03520` |

三段共 1,266 个唯一 arXiv ID，只是宽 CS 榜索引；不是本日新增相关论文数。先取 CS.CL/LG/DC/AI 和 CV/RO/AR/PL/OS/PF/IR/MA（含交叉标签，按 ID 合并）。按语言/基础模型、长上下文和对齐、生成/多模态/VLA/世界模型、训练/推理通信与资源管理、Agent/RAG 和评价切片；检索 `foundation/language model`, `Transformer`, `inference/serving`, `speculative`, `GPU`, `parallel`, `kernel`, `quantization`, `resource/scheduling`, `MoE`, `diffusion`, `multimodal`, `world model`, `representation learning`、长上下文检索等词族。再对相应分类相关标题补检（例如《The Super Weight》《Edify Image》《Contextualized Evaluations》不靠首轮检索关键词决定贡献）；仅可能相关者读完整题摘和必要变更/纠错字段。扫描到三个分段实际尾项，未对宽榜创建逐项关闭队列。目标日以公告和实际捕获约束，不以 arXiv 提交、目录回填或搜索日期代替。

## 范围、增量与时间取舍

| 原始线索 | 判断及依据 |
| --- | --- |
| [SSSD](https://arxiv.org/abs/2411.05894v1)、[EcoServe](https://arxiv.org/abs/2411.06364v1)、[4D Parallelism](https://arxiv.org/abs/2411.06465v1) | 分别测试以主机检索换验证预算、借用 decode 未来 KV 预留、训练静态内存公式不能吃掉动态余量。目标日榜 + 明确论文身份。不能把后续版本测量合并到 v1。 |
| [WebDreamer](https://arxiv.org/abs/2411.06559v1) | 只保留候选后果与实际执行分开的控制边界，评价仅读研究环境的作者报告，不求真实站点执行方法。TMLR [具名公开根帖](https://openreview.net/forum?id=c6l7yA0HSq) `odate=1753983053905` 晚于此榜；无 odate 的 arXiv 汇入记录不作早稿。 |
| [Stronger Models are NOT Stronger Teachers](https://arxiv.org/abs/2411.07133v1) | 固定指令后换生成教师和学生，检验单体教师得分不能排学生 SFT 效果。OpenReview [同题 `3ivDGmeGoa`](https://openreview.net/forum?id=3ivDGmeGoa) `odate=1736460501709` 晚于本窗，早 `cdate` 不是公开；[改名 ICLR 记录](https://openreview.net/forum?id=9lHqiFIUJI) 也晚。 |
| [SeedEdit](https://arxiv.org/abs/2411.06686v1) | 本日是 arXiv 上榜；[Seed 原目录](https://seed.bytedance.com/en/public_papers/seededit-align-image-re-generation-to-image-editing)的 11-11 官方发布家族已给出同一编辑/重生成取舍和从弱生成器构造编辑数据的核心机制。目录本身的日期加 PDF 按钮不独立证明 arXiv 正文早一天上线。v1 §2–3 展开实现和 HQ-Edit/Emu Edit 对照，未能定位足以独立改变先前判断的可证新事件，不把同一机制再计候选。 |
| [Generative Adapter](https://arxiv.org/abs/2411.05877v1) | [OpenReview 作者公开根帖](https://openreview.net/forum?id=bc3sUsS6ck) `odate=1728008565725`（北京时间 2024-10-04）。同核是用一次推理生成低秩适配器而非把测试上下文留在每次 prompt；不得移到 11-12。 |
| [Transformer Scaling Laws](https://arxiv.org/abs/2411.06646v1) | [NeurIPS 2024 公开根稿](https://openreview.net/forum?id=N2wYPMpifA) `odate=1730873981196`（北京时间 2024-11-06）。同核是在内禀低维流形及平滑度约束下的 Transformer 误差尺度理论；更早的 `cdate` 非公开证据。 |
| [The Super Weight](https://arxiv.org/abs/2411.07191v1)、[ManyICLBench](https://arxiv.org/abs/2411.07130v1) | [Super Weight 旧稿](https://openreview.net/forum?id=0Ag8FQ5Rr3)、[ManyICLBench 旧稿](https://openreview.net/forum?id=j8HU5aNpd3) `odate` 均为 `1728008565725`，北京时间 2024-10-04。前者已有单标量消融及超激活、量化保护主张；后者已有检索与全局理解分离及 ManyICLBench，不把 arXiv 分发当新机制。 |
| [Contextualized Evaluations](https://arxiv.org/abs/2411.07237v1) | [11-08 21:35 UTC 的作者历史 README](https://huggingface.co/datasets/allenai/ContextEval/blob/0f7e5a9ff48af137a17f51c4029f485bdd03c422/README.md) 已列同题作者正文，发布人评/机评数据，并逐项列出生成和评审是否提供上下文的同核协议；[原文链接](https://drive.google.com/file/d/1girNKIhwf63DO8KIPNs6v17hEcBaCOA4/view)的下载版是完整 PDF（3,694,236 bytes，有终止标记，`CreationDate` / `ModDate` 均为 `D:20241108212841Z`）。以联合证据给同核公开上界（北京时间 11-09），不把文件日期单独当发布时间或声称逐字历史一致。 |
| [Zyda-2](https://arxiv.org/abs/2411.06068v1) | [Zyphra 原发布](https://www.zyphra.com/our-work/building-zyda-2)和[作者数据卡引用](https://huggingface.co/datasets/Zyphra/Zyda-2#citation)都已把同一 5T 语料、跨源去重/质量筛选、数据交付指向 2024-10-15。当前短报告没有明确新机制/比较，arXiv 入口不是新数据发布。 |
| [ZeroG](https://arxiv.org/abs/2411.05936v1)、[多模态综述](https://arxiv.org/abs/2411.06284v1)、[信息效率](https://arxiv.org/abs/2411.05789v1) | 前者是黑盒蒸馏、prompt、图与元数据的文档系统组合，摘要未显示新连接语义或可改变主线取舍的控制证据；综述整理既有任务/架构；信息论范围控制例题尚未建立到本项目模型系统的约束。 |
| [GitChameleon](https://arxiv.org/abs/2411.05830v1)、[M-Longdoc](https://arxiv.org/abs/2411.06176v1)、[机器人模型比较](https://arxiv.org/abs/2411.05821v1) | 版本条件执行测试是有用的专用评价样本，题摘比较绝对通过率不足以隔离版本条件本身；长文档基准与检索感知微调合并，题摘未展示足以改变检索/阅读划分的对照；Open-X 多任务间表现不稳受执行输出接口、提示和评测人口同时影响，不能把它们当同质 VLA 比较或新控制结论。 |
| [BitNet 训练切片](https://arxiv.org/abs/2411.05882v1)、[1.58-bit 算法](https://arxiv.org/abs/2411.06360v1) | 前者是已有三值训练在几类架构的可行例，摘要没有提供何时换精度的受控部署边界；后者是静态矩阵预索引的局部算术方案，不能从方阵向量乘推 production end-to-end，Ch49 已独立覆盖低位码/查表消费者的执行边界；本日筛选焦点是影响选型的新资源对照，不整队深读。 |
| [恶意样本辅助分析](https://arxiv.org/abs/2411.05982v1)、[蛋白应用](https://arxiv.org/abs/2411.06090v1)、[遥感](https://arxiv.org/abs/2411.05826v1) | 只记范围处置：恶意样本分析例的领域应用，不复述操作；蛋白应用按 AI for Science 暂缓；遥感案例没有通用多模态机制增量。 |
| [DC-AE](https://arxiv.org/html/2410.10733v2)（replacement item 1121） | 原榜 comments 明示新增模型 scaling；v2 是 11-11 UTC 提交、11-12 公告。v1 §4.3 已有 UViT-S/H 条件和大小模型分歧；v2 在 Table 3/Fig.9/App. B 补 UViT-2B，并区分 500K 与 2,000K 的训练档。本日只纳入变更证据，不另计首次、不重复评分。 |
| [Variational Low-Rank Adaptation Using IVON](https://arxiv.org/pdf/2411.04421v2)（replacement item 1190） | 逐读 v1/v2 §2 Eq.1 后一段。v1 公式 `v0B` 修成 v2 `v0I`，本来紧邻文字已明确零均值、各向同性、共享标量方差；`B` 不是可变 prior 所属参数。此次纠正数式与已明示语义的冲突，未见 objective 权衡、lambda 的含义、算法或结果发生改变；引用必须用 v2，不另收技术增量。 |
| [IC/DC](https://arxiv.org/abs/2411.00003v2)（replacement item 1162） | 精确 v2 按公告和作者提交历史撤回，理由为主文实验错误；不评分、无采用。2025 的 v3/v4 恢复/改题不是本窗版本，不用于替代。 |
| [Divide-and-Conquer Posterior Sampling](https://arxiv.org/abs/2403.11407v2)（replacement item 1234） | 指明 significant updates 的也是 Bayesian inverse problems 的去噪先验后验采样；定位旧版同一中间后验路径后，未见本窗有改变通用生成 factorization、采样接口或系统边界的具体题摘信号。不能仅凭变更标签整评。 |
| `2411.06037` 与指定单条暂停范围 | 公告有独立命中，但可分性尚未确认。其 arXiv 项目身份、作者及公开索引不等于确认不在 `FDruZlKWUb` 范围内；不给结论、分数或 Books。Google、OpenReview 的其余可分工作照常。 |

OpenReview 定点日期恢复只用已命中具名材料的 [`notes/search`](https://api2.openreview.net/notes/search) `content=title&term=<精确标题>`，核 `readers=everyone`、`odate` 和作者稿同核。没有把 `cdate`、索引的归档年开始 `pdate` 或空值当成公开证明；未扫会议投稿/评审全集。

## 日级来源回执细节

- [OpenAI RSS](https://openai.com/news/rss.xml) 以具时区 `pubDate` 取日，本次 feed 1,434 项、尾端到 2015；只取目标窗及前后边界。Estée Lauder 不是目标窗内模型事件。[Anthropic Alignment Science](https://alignment.anthropic.com/) 只读 2024-11 表段的模型可靠性；Rapid Response 未在本榜，已明确区分 11-12 提交与公开，不采攻击细节。Anthropic 其余来源限定新闻及相关研究索引，不把新闻产品功能当模型机制。
- Google 双目录加 dated 博文：目标日 UniAR 先读核心方法和应用边界。统一 UI/真实图像的人类关注与反馈任务，文章不建立语言模型、基础视觉表征或 Agent 机制的新取舍，报告趋势只在原场景；Google 与 OpenReview 的具体受限材料见报告 §5。Meta 的日期补检仅用 `site:ai.meta.com OR site:research.facebook.com`、`Nov 12, 2024`、`model/training/FAIR`，与 arXiv 相关切片对读，不把当前发布目录的搜索空页当确认全部历史。
- [Qwen RSS](https://qwenlm.github.io/blog/index.xml) 精确 `pubDate=Tue, 12 Nov 2024 00:00:02 +0800`；`Diverse`、`Practical`、`Model License` 核新增档与不同评价合同，11-15 Qwen2.5-Turbo 是另一事件。DeepSeek/Minimax/Z.ai/Moonshot 使用报告表中的官方入口，目标日模型/训练/推理/Agent 窄查询。未从当前产品首页向往年追全部仓库或旧产品。
- [Seed 出版 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true) 请求头 `x-tt-locale: US`，`publish_year=2024`、`count=20`、`order_desc=true`，论文 `article_type=1`、博客 `article_type=2`，各取 `page_token=0,20`。读取 `ArticleMeta.PublishDate`（UTC ms）再转东八区，以 `ArticleSubContentEn.Title/TitleKey` 对照原文。论文两页从 12 月覆盖到 11-04 越过目标边界，满足停止；不将是否取得全年第三页当验收。论文 `LSH-MoE` 的 `1731427200000` 是北京时间 11-13 00:00，`SeedEdit` 的 `1731254400000` 是 11-11 00:00。博客 0、20 读到 `has_more=false`；没有 11-12 目标技术发布。
- 百度：[千帆原长页](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 的 HTML 后部截断，但本月段完整。按 `h2` 起始及下一 `h2` 切分 `2024年11月`（下一为 `2024年9月`）；读原表 `<tr>`，不搜索跨年裸 `11月12日`。实际命中两行：训练/推理促销（11-13～12-31，商用优惠非统一成本测量）和原服务文档移目录/改名，未显示训练和推理运行契约发生变化。
