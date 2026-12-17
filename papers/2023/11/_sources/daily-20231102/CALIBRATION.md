# 2023-11-02 Daily：独立首批准入校准

复核者：11-07～11-11 独立作者（非 11-02 作者）。2026-12-11 10:42 +08:00。交接对象：11-02 作者和主协调对话。仅校准 [DISCOVERY](DISCOVERY.md) 首批 4 个拟入选项与 3 个代表排除组，不签整日 §6。

独立取回[同期 06:49:40Z 原榜](https://web.archive.org/web/20231101064940id_/https://arxiv.org/list/cs/new) HTTP 200 且有闭合页尾，确认以下所有原榜身份属 New。榜头 Wed, 1 Nov 23；[同期 arXiv 时钟](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)周二 20:00 EDT 对应 11-01 00:00Z / 08:00 BJT；原榜捕获点在本窗 UTC [10-31 16:00, 11-01 16:00)。四个拟准入均对读完整原榜与精确 v1 题摘；主题限定在相关系统与设计问题，未把宽榜视为逐项全文待办。

| 首批 | 独立处置 |
| --- | --- |
| #57 [Depth and Width v1](https://arxiv.org/abs/2310.19956v1) | **贡献达到门槛，论文首次公开先保留。** 固定参数的三组深宽交换检验组合 OOD 收益随深度递减，必须区分固定参数、固定 FLOPs/墙钟及微调内分布；不推广到更大训练。找到同题匿名 [ICLR 2024 原 PDF](https://openreview.net/pdf?id=WIGsqpZpFT#page=1)，摘要已具备相同设计和三条核心结论，足以构成具体早稿疑点；[官方会议日历](https://iclr.cc/Conferences/2024/AuthorGuide)的 9 月截止与 11 月公开讨论不能替代单篇公开。该 note 的 [API](https://api2.openreview.net/notes?id=WIGsqpZpFT)返回 ChallengeRequiredError，暂无可核 `odate`/readers。接受具名公开日期、当时公开的同核心 PDF 捕获，或原版差异支持本窗实质增量；不把 arXiv New 当全球首公开。 |
| #110 [Beyond U v1](https://arxiv.org/abs/2310.20092v1) | **准入**。减少每步 denoiser 的资源不同于截短去噪链；在保持 DDPM 框架下用连续动力学构造替代 U-Net 的实现，能核验质量、算术量和算子效率取舍。审阅按 v1，分开固定步数与固定质量，对参数/FLOPs/实测速逐项报告。当前查到具名 [TMLR 正式版本](https://openreview.net/pdf/aeea08d8af033d8cba04815abc87f8959e25adfa.pdf#page=1)为 2024-04、作者列表及标题已变化，不把新版结果回填；未找到更早同核心公开稿的可靠时钟。 |
| #118 [Better Data Creators v1](https://arxiv.org/abs/2310.20111v1) | **贡献达到门槛；早稿疑点待定，不作无保留首公开确认。** 一个格式样例替代逐任务 prompt 工程，评估的是合成训练集对小模型 ID/OOD 的收益，不是生成者本身更强；核同训练预算和来源/评估隔离，只取通用非生医结果。[作者仓固定提交](https://github.com/microsoft/llm-data-creation/commit/ad1690c6ebfb5a57f911fa2c38dfcef9fa5d2892)原 committer 时间 10-19 17:58:58Z；仓库历史含同项目材料，单靠 Git 时钟不证当时公开，更不能等同论文全文。另有[同题会议稿 OpenReview](https://openreview.net/forum?id=2Rdfdri2oT)，API 返回 ChallengeRequiredError；[ACL Anthology](https://aclanthology.org/2023.emnlp-main.948/)标 12 月。恢复只需该 note 可核 `odate`/公开权限与同正文，或同期同核心稿/文档的公开捕获；若证据只支持此前发布代码，则不合并代码与论文事件。 |
| #45 [Jina Embeddings 2 v1](https://arxiv.org/html/2310.19923v1) | **限论文增量准入。** [10-25 原始发布](https://jina.ai/news/jina-ai-launches-worlds-first-open-source-8k-text-embedding-rivaling-openai/)加[同日固定模型卡](https://huggingface.co/jinaai/jina-embeddings-v2-base-en/blob/35180da371360580f794d8ceaf09f2f41769eda3/README.md)已披露 512 训练长度、双向对称 ALiBi 和 8192 支持，不作为本窗新机制。[模型仓 Add report](https://huggingface.co/jinaai/jina-embeddings-v2-base-en/commit/4e2ea98e8eb218d0d1324f681f3f182bef086c83)为 11-01 09:30:51Z；原发布/固定卡未见 v1 §6.2.2 的 NarrativeQA／BigPatent 与 WikiCities 相反走向。可收的是长短预算与任务信号位置的对照，不能说已有 8K 可以替代分块，更没测向量索引总成本。注意论文混合了其它模型上限、截断和未使用的 E5 特殊前缀。 |

代表排除复核：

- #19 [FuXi-Extreme v1](https://arxiv.org/abs/2310.19822v1) 与 [MetNet-3](https://research.google/blog/metnet-3-a-state-of-the-art-neural-weather-model-available-in-google-products/) 是两条不同材料家族，均为天气领域；未显示可改变当前通用生成机制的证据。只确认范围排除，不合并贡献。
- #99 `2310.20067`，依据原榜题名与题旨只作非操作性代码缺陷识别范围检查；不收攻击、漏洞复现、目标、语料细节或利用。仅发现一般缺陷检测主张，未显示改变本项目模型系统的防御边界，维持排除。
- [Anthropic 11-01 峰会发言](https://www.anthropic.com/news/uk-ai-safety-summit)保留政策说明归档、贡献排除。页自称是在重述 9 月既有 RSP；没有核到新的运行合同、模型实证或评估结果。仅以非操作性治理视角检查，不采危险主题细节；不必为此排除另补小时钟。

后续终核仍检查受影响候选与高信号排除、证据约束、Books 实际处置；本回执不涉及其余候选、其它凭据或终态。

## 第二批定向独立校准

独立复算 [同期原榜](https://web.archive.org/web/20231101064940id_/https://arxiv.org/list/cs/new)留存正文 SHA-256 `f3dd49faea69a3ee0018932f71ea5eb31fa14b64d2a7e99ff33f70d49dfc3c9f`，读取下表 New 项完整题摘，并点核确版，按 11-01 BJT 公开窗，不挪其它日。只签以下准入/范围与实查日期，不签 §6。

| 榜位 | 独立判断 |
| --- | --- |
| #247 [FollowBench v1](https://arxiv.org/html/2310.20410v1) | **准入。** 在同一初始指令上逐级只新增一项约束，输出按约束逐项判定，与直接评整段风格不同。Table 2 比五级，机械/语义规则混用 judge，题目的人标阶段不等于对所有输出复判；把全满足指标与局部满足、困难变化及 judge 偏差分开。 |
| #294 [Source Bias v1](https://arxiv.org/html/2310.20501v1) | **准入。** 用内容近似而来源不同的文本比较召回/精排，Tables 5–6 的 MiniLM/monoT5 重排固定首阶段 BM25 top-100，初召回反而偏人写的例子存在，不能把两个阶段或人口混成普遍网络排序优势。压缩解释是待验证机制，不证明因果、数据污染或所有判分任务。 |
| #348 [LeMa v1](https://arxiv.org/html/2310.20689v1) | **准入。** 错误轨迹而非只有正确 CoT 是训练输入，由教师提供错误定位、解释和修正；Fig 3 限定在 GSM8K 的同样例数 32,421，对照完整版 44,944。例数相同不等总 tokens、教师费用、分布一致或独立人工验证，不从结果推出模型在线会自纠。 |
| #352 [Vanishing Gradients v1](https://arxiv.org/html/2310.20703v1) | **贡献准入，保留早公开疑点。** v1 Theorem 1 的是固定输入下、当前模型输出分布对应的奖励标准差对预期奖励梯度的限制，不是对单次采样梯度、整批梯度或 optimizer step 的等式；§4 写 GRUE 中并非全数据集同程度，§5 少量 SFT 只是所测补救，不是通用处方。[作者机构记录](https://machinelearning.apple.com/research/vanishing-gradients-reinforcement)标 ICLR 2024，论文早公开疑点需具名公开 note 的可见时钟或较早原稿。 |
| #351 [SEINE v1](https://arxiv.org/abs/2310.20700v1) | **贡献成立，日期保留。** [10-30 13:31:46Z 固定项目页](https://github.com/Vchitect/SEINE-project/blob/19ae560f6bfbbc3825fe72b5c016e3b3d294dd3b/index.html)已有同作者、随机遮罩转场/预测段和指标摘要，早于本窗；但固定页链接还指向 LaVie，不能把该链接当已公开 SEINE 全文。[对应 Pages deployment](https://api.github.com/repos/Vchitect/SEINE-project/deployments/1146619361/statuses)只给后续 inactive、无可证的早期 success 时间或相应可访证据；独立恢复的 [公开项目页快照](https://web.archive.org/web/20231101062214id_/https://vchitect.github.io/SEINE-project/)已在本窗且连本 arXiv。若恢复早期部署成功/外部访问原件，提前的是同核心已公开摘要/演示，仍要和确版全文拆开；[同名论坛](https://openreview.net/forum?id=FNq3nIvP4F)另保首次可读疑点。原 HTML v1 返回 404；不以 v2/会议正文给 v1 数字签证。 |

- #330 `2310.20624` 和 Replace #581 `2306.06815`：只依原榜编号/题旨作非操作性安全边界抽核，均保留安全排除，不读取、复述或采用弱化保护、可操作复现、利用步骤与材料。不将排除说成实证无效。
- #351 续核：通过 [export arXiv 精确 v1 PDF](https://export.arxiv.org/pdf/2310.20700v1)取全 41,161,417 bytes，15 页，区分 HTML 不可用和正文已恢复。§4 Tables 1–2 明列 CLIPSIM 对照及 100 个转场、10 人的偏好评估；10-30 固定项目页和同窗实际公开快照均未见这些表或统计。若能排除旧公开稿已有同一证据，可只按论文新增实证准入，不把随机遮罩首次公开归给本窗。场景/相邻帧相似度也不是故事级一致性的保证。
