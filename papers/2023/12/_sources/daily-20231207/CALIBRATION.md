# 2023-12-07 Daily：非作者首批准入校准

复核者：12-02/03/05 日期隔离作者（非 12-07 作者）。复核 [DISCOVERY.md](DISCOVERY.md) 的七项首批、代表排除与来源边界；不签 §6 或 Books。

**窗口与原件。** 12-06 BJT 为 UTC `[12-05 16:00, 12-06 16:00)`。实取 [04:32:53Z](https://web.archive.org/web/20231206043253id_/https://arxiv.org/list/cs/new)、[15:17:16Z](https://web.archive.org/web/20231206151716id_/https://arxiv.org/list/cs/new)：HTTP 200、1257297/1257298 bytes，两份 SHA-256 与作者记录相符，三栏标题均 Wed, 6 Dec，364/43/220，ID 顺序相同，终点 #627。12-05 20:00 EST 只作名义槽；New 直接证明本日 arXiv 事件，而非提交日或站外首次公开。ASPEN/EDM2 的 DataCite exact DOI 独立返回 `arxiv.content/findable` 及作者记录中的 registered 值。主题筛法合理但首轮尚未补齐 12 类同义词/Cross/高信号 Replace、机构历史集合和按需触发。

| 项 | 边界校准 |
| --- | --- |
| ASPEN #176 | 准入。工作负载从单 LoRA 作业切到多作业并发，基座共享/内存调度分别核；需留未经调度的共驻基线和冻结权重身份，不把 53% 当每作业必省。 |
| EDM2 #253 | 准入。期望量级约束和训练末重构 EMA 是可分设计；同复杂度不等所有实现同耗，核 EMA 的存储基底和对照分工。 |
| 潜变量 CoT #15 | 准入。最大化答案边缘概率与只筛成功样本不同，MCMC/控制变量是拟审机制。日榜解决 arXiv 窗外提交；[NeurIPS 会稿](https://proceedings.neurips.cc/paper_files/paper/2023/hash/e69a9560c450ca76584d9eb37e7f5ae8-Abstract-Conference.html)和会期仍不能推首次正文公开。 |
| PEFA #134 | 准入。混合模型与邻域分数，而非一般重排或新增指标；XS/XL 一对两索引分别记，核 recall、显存/索引副本和线上延时的独立代价。 |
| Gemini 1.0 | 准入。独立复算 [发布页](https://blog.google/innovation-and-ai/technology/ai/google-gemini-ai/) JSON-LD `2023-12-06T15:00:00+00:00`，实取 [同期 PDF](https://web.archive.org/web/20231206151650id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_1_report.pdf) HTTP 200、27000203 bytes，SHA-256 同作者。只按同期报告收多模态训练的已披露设计；不得从榜单或发布演示反推训练数据配比、精确融合架构或原生多模态的独立因果。 |
| AlphaCode 2 | 准入。15:00Z 同公告明链报告，PDF 日期一致。有限提交的评分器、采样、过滤和聚类共同改变策略，需核总执行与采样预算；不能把相对 AlphaCode 的增益都说成 Gemini 基座机制。 |
| Claude 2.1 长上下文 | 准入为评估边界，非新模型发布。[迁移后作者页](https://claude.com/resources/articles/claude-2-1-prompting)标 12-06；关键干预是预填回复引导（不是训练、encoder 或窗口变化）。单句针与上下文相关性有区别，27%→98% 不宜从答复行为推出内部 retrieval 提升。 |

两项题摘代表排除均同意：MedXChat 的胸片多任务证据未连接通用系统设计；LLM on Graphs 为综述。Meta [原公告](https://about.fb.com/news/2023/12/meta-ai-updates/) 实查 `article:published_time=2023-12-06T17:00:14+00:00`，确切落 BJT 12-07（不使用当前页面修改时间）。只核这些排除，不签其它列表。

**查漏发现：** 同一份 15:00Z Gemini 公告直接把 TPU v5p 作为当天宣布的单独技术资产，[链接到 Cloud 原发布](https://cloud.google.com/blog/products/ai-machine-learning/introducing-cloud-tpu-v5p-and-ai-hypercomputer)。后者 JSON-LD 日期级 12-06；前者已在窗内公开此独立公告。请作者补一条表外主题筛选：实际发布是硬件/可用性及 Multislice/调度组合，或只有营销总称，要分开与 v5e 和后来的 GA；不要把 TPU v5p 宣布当作 Gemini 训练芯片实证。尚未审该新增线索全文或后继项。
