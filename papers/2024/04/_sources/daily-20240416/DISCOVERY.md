# 2024-04-16 Daily：发现及日期证据

检查：2026-12-03 11:38～11:57 +08:00；归属：2024-04-15 北京时间。仅本日。

## 原始板与范围

[Wayback 捕获的 arXiv /list/cs/new 原件](https://web.archive.org/web/20240415045515id_/https://arxiv.org/list/cs/new) 的原页日期为 Mon, 15 Apr 2024；捕获时间是 04-15 04:55:15 UTC，不当作论文发布时刻。原件 SHA-256 `60154b6d2f94f1448cb9f053691867409db88747c92f95ad13cc29d84d81bfe3`。读到 New / Cross / Replacement 三组页尾，分别抽出 276 / 34 / 224 个不同 ID，三组互无重复 ID。只将这 534 条作为原始宽板，不声称 534 个有效主题命中或摘要均已读。

在原始标题/subject 切片中按五组检索和交叉检查：LM 架构、tokenizer、pretrain/finetune/偏好/评价（CL/LG/AI）；inference/调度/量化/架构（DC/AR/PL/OS/PF）；foundation encoder、生成、视觉表示/VLA（CV/RO）；Agent/检索/协作（AI/IR/MA）；相关替换与安全信号。发现组覆盖 tokenization、Markov、模型解释、CLIP/MIM、跨语言训练、微调稳定性、低资源训练、输出长度、视觉 token、输入/流式风险、RAG、可重置 RL 等同义线，选中主题再读完整题摘，必要时点读论文。无须逐项关闭无关标题；医药、各领域应用的窄分类任务以及租户外不相关安全内容不扩池。不使用 arXiv Catchup，不触达暂停来源。跨组同论文版本不重复计数。

三个相关 Cross 条目按同日官方窗和联合约束确认，精确 v1 的提交均早于纽约美东 2024-04-12 14:00 EDT 截点（UTC 18:00），最早可能公告是 2024-04-14 20:00 EDT（UTC 04-15 00:00，BJT 08:00）；[当期官方公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)与 `arxiv.content/findable` DOI 的登记晚界同落 04-15 BJT。登记字段不是发布时间：

| arXiv / 检查原件 | 精确 v1 提交（UTC） | DOI registered（UTC） |
| --- | --- | --- |
| [2404.08164 v1](https://arxiv.org/abs/2404.08164v1) · [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2404.08164) | 2024-04-12 00:03:56 | 2024-04-15 01:46:56 |
| [2404.08580 v1](https://arxiv.org/abs/2404.08580v1) · [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2404.08580) | 2024-04-12 16:23:42 | 2024-04-15 01:56:45 |
| [2404.08602 v1](https://arxiv.org/abs/2404.08602v1) · [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2404.08602) | 2024-04-12 17:01:25 | 2024-04-15 01:57:16 |

## 代表性关闭与首发去重

- [2404.07999](https://arxiv.org/abs/2404.07999v1) 的 Coalescing → De-coalescing → Interpolation V-cycle 不因 arXiv 新号成为首次公开。对齐 [ICLR 2024 同标题、同作者、同机制正文](https://proceedings.iclr.cc/paper_files/paper/2024/hash/33f2c200b71ce947d356d171022458ec-Abstract-Conference.html)、[OpenReview 同稿历史附件](https://openreview.net/notes/edits/attachment?id=Oz2gFtBSpH&name=pdf) 与 [会议规则](https://iclr.cc/Conferences/2024/CallForPapers)：2023-11 已进公开 review 流程，2024-01 最终决定。只判定该公开会议稿机制先于本窗，未把通用会议截止时刻填为精确首发。
- [2404.08471](https://arxiv.org/abs/2404.08471v1) 的 V-JEPA 特征预测、冻结下游评价与 [Meta 2024-02-15 原始发布](https://ai.meta.com/research/publications/revisiting-feature-prediction-for-learning-visual-representations-from-video/) 重合；不是本窗新事件。[MathGPT](https://ai.meta.com/blog/llama-2-mathgpt-mathpresso-qanda-upstage-open-source-llm/) 04-15 发布的是 Llama 2 垂域落地，未披露足以归因新训练或部署机制的条件。
- [2404.08189](https://arxiv.org/abs/2404.08189v1)：既有检索加生成用于企业结构化流程；题摘所称小 retrieval encoder 允许较小 LLM 不足以核验在等资源/等质量的新取舍；未将业务案例当 RAG 机制。
- [2404.08262](https://arxiv.org/abs/2404.08262v1)：日语商务模型与业务 QA 增量主要是领域数据和更新案例，未给出改变既有持续预训练适用条件的结论。[2404.08480](https://arxiv.org/abs/2404.08480v1)：ChatGPT 数据分析能力综述，不是可核的内部执行架构。[2404.08555](https://arxiv.org/abs/2404.08555v1)：归纳 reward misspecification、稀疏反馈等已知分支，题摘未新增独立实验或设计纠错。
- [2404.08010](https://arxiv.org/abs/2404.08010v1)：可微分层量化搜索以分类/超分卷积网络为证据，不给 LLM 或平台 attention、KV、matmul 精度/执行合同的新条件。[2404.08005](https://arxiv.org/abs/2404.08005v1) 属于通用 accelerator-aware NAS，不是基础模型 kernel 或移植性证据。
- [2404.08398](https://arxiv.org/abs/2404.08398v1) 的 multi-agent 是区块链模拟角色，不是模型驱动协作。[2404.08246](https://arxiv.org/abs/2404.08246v1) 是双足低层专用跟踪控制，不进入 VLA 泛化。[2404.08001](https://arxiv.org/abs/2404.08001v1) 为高能物理领域模型应用，按阶段边界排除。
- 独立复核后，[2404.08403v1](https://arxiv.org/html/2404.08403v1) 从候选改为初筛关闭：在 ICLR 摘要/作者关键词的 45 个专题标签上用 kNN 验表示，TF-IDF 胜过若干专用句向量是该词面强相关分类协议的有用基线，不检验 RAG 检索消费、开放语义表示或实际系统取舍。保留具体证据位置 §2–3 和附录 B，不改公告日。
- `2404.08144` 与 `2404.08309`：主动漏洞利用路径和绕过素材不采证、不评分、不进入 Books；仅在原板保留排除身份，同时保留防御评价类 Latent Guard 和 Online Safety Analysis 的有限证据，不把它们当攻击教程。
- [Scaling (Down) CLIP](https://arxiv.org/abs/2404.08197v1)：本窗原板属实，但 [同核心 TMLR 正文](https://openreview.net/pdf?id=t4nnCi5AO6) 只有 04/2024。两版关键覆盖均为小预算 WebLI 的数据质量、CNN/ViT 与 CLIP/SLIP/FLIP/augmentation，属于实质相关线索。确切先公开日期受 OpenReview 论坛、revisions、v1/v2 notes API 访问挑战限制；不凭二手日期、刊期或 arXiv 唯一公告推断首公开。仅此候选留 §5。

## 替换组的定点对比

入选七项均在本日原始 Replacement 组，精确版本按当前 arXiv 历史与原板对齐（寄存器 v2、Safe-VLN v2、Safe-CLIP v2、Lyrics v2、加减法 circuit v3、Re-Ex v2、rDPO v2）。只重开变化直接涉及的诊断、结论或评价；其余有效机制证据不重算分。Skim 层的具体排除样本：

- [2308.09372v1](https://arxiv.org/html/2308.09372v1) → [v2](https://arxiv.org/html/2308.09372v2)：efficiency taxonomy 和结果展现重排；ImageNet 同模型对应表数值、吞吐与精度的主要取舍未变。现行 v3 新模型/缩放评论不得倒推为这次增量。
- [2310.02557v2](https://arxiv.org/html/2310.02557v2) → [v3](https://arxiv.org/html/2310.02557v3)：核心章节/图表相同，实验结论未见实变。
- [2310.07923v4](https://arxiv.org/html/2310.07923v4) → [v5](https://arxiv.org/html/2310.07923v5)：camera-ready 证明分节、pre-norm 表述重排；Theorems 2–4 的模拟步数、时间/空间界与理想化 attention 适用边界维持，无第二次计分。
- [2403.04643v1](https://arxiv.org/html/2403.04643v1) → [v2](https://arxiv.org/html/2403.04643v2)：固定版正文的关键段/图表未变，不按 KV 主题自动纳入。[2404.06654v1](https://arxiv.org/html/2404.06654v1) → [v2](https://arxiv.org/html/2404.06654v2)：RULER 正文/评价无变化；其首次公开才是材料。
- [2403.15388v3](https://arxiv.org/html/2403.15388v3) → [v4](https://arxiv.org/html/2403.15388v4)：表 1 已在 v3 比较 PruMerge 与 PruMerge+，表 3 保留原 token 对照；图注补充不是新视觉压缩方案。后续 v5/v6 不属于本窗。
- `2404.06407v2`：安全评价题名在替换组，元信息未见撤回，未将现行 v3 或绕过细节当 04-15 增量；没有据此承诺安全。

## 厂源与日期异常

- OpenAI Research RSS 的 04-14～04-18 是定点切片，只有 04-14 Introducing OpenAI Japan；不是所有 API 事件的目录。历时费率档和 job contract 见 [官方 changelog](https://developers.openai.com/api/docs/changelog#april-2024) 04-15 Batch API 与 [staff 首帖](https://community.openai.com/t/batch-api-is-now-available/718416)（[JSON](https://community.openai.com/t/batch-api-is-now-available/718416.json) 的 `created_at` 为 `2024-04-15T17:19:47.059Z`，用户界面 JSON-LD `datePublished` 为 `17:19:46.994Z`）。两字段均推出 BJT 04-16；这是已核公告日期，不假定真实后端切换时刻。
- Seed 2024 论文目录的 ArticleType 1 顺读 offset 0、20、40，第三页 `has_more=false`；Blog 对应 ArticleType 2 的后页未给额外条目，另在官方 Research/Blog 做目标日与题名检查。唯一 04-15 目录条目 ArticleID 215 的 `PublishDate=1713110400000`（04-15 00:00 BJT），只外链 2404.09990；当前 `Journal=ICLR 2025` 也不是 2024 年公开依据。作者数据仓创建 `2024-04-13T09:52:03Z`，初版卡内容 commit `5cc857e735244781691683b2986d136e31eb6bb5` 在 04-13 10:03:02 UTC；这些字段不证明 04-13 对公众可见，也不能反向把 04-15 目录时间当独立数据版本发布。[次日官方原板](https://web.archive.org/web/20240416042920id_/https://arxiv.org/list/cs/new) 命中该 ID，而 [精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2404.09990) 的 `registered=2024-04-16T04:21:09Z` 与精确 v1 `2024-04-15T17:59:31Z` 提交共同确认 arXiv 04-16 BJT。作者项目页当前可读，但页面内容不含当时公开状态。
- Hugging Face M4 的 [Idefics2 作者原公告](https://huggingface.co/blog/idefics2) 明标 Published April 15, 2024，JSON-LD 日期字段 `datePublished=2024-04-15T00:00:00.370Z` 同落北京时间 04-15；不将这种接近午夜的字段当精确上传事件时刻。发布明确给出机制、两档 token 配置和可获取权重，独立于更早只有 config 的未证公开线索、不与后来的论文重复计为本日第二项。
- 其余官方入口、目标分页/前后日期与停止依据在日报 §2；只处理 04-15 的公开机制窗口，不作全站召回声明。
