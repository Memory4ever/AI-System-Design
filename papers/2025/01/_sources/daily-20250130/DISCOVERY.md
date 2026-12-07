# 2025-01-30 Daily：来源与准入

本次重建仅覆盖北京时间 2025-01-29。没有复用历史 Weekly，没有调用 Catchup；仅检查每日源及由具体论文或发布触发的按需入口。暂停腾讯混元整个来源与用户指定 OpenReview/Google 论文家族，不通过其他入口补检它们；AI for Science 暂缓。

## arXiv 日期与三段停止点

- [Wayback Availability](https://archive.org/wayback/available?url=arxiv.org%2Flist%2Fcs%2Fnew&timestamp=20250129120500) 返回 `closest.available=true`、`status=200`、`timestamp=20250129120322`；读取的是 [未改写的官方 CS 列表快照](https://web.archive.org/web/20250129120322id_/https://arxiv.org/list/cs/new)，而非可访问性 JSON、arXiv 当前日榜或第三方摘要。
- 页头显示 `Showing new listings for Wednesday, 29 January 2025`，`Total of 614 entries`（页面上限 2000）：New 357/357，Cross 56/56，Replacement 201/201。取回的 1,803,953 B HTML 的 SHA-256 为 `7d936a616793001a269a7a3305cae607ff7296280c786c7e8a663534e27af16f`。按 [适用的 arXiv 公告日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) 周三标记对应周二晚 Eastern 公告，落在北京时间 1 月 29 日；快照本身是 12:03:22 UTC 的捕获点，不当成精确首次公开时刻。直接日榜已经提供日期边界，无需用 DataCite 估算落窗。
- 614 是 CS 广榜显示条目总数，不是筛选数量或当日新研究家族数。只在 cs.CL/LG/DC/AI、CV/RO、AR/PL、OS/PF、IR/MA 内按主线题名/类别/同义词查漏到三个段落末尾；按 arXiv ID 跨分类归并。主题为语言/多模态基础模型及分词、蒸馏/偏好/在线 RL、推理验证与 KV/低比特、GPU 竞争/调度、时序/世界模型与 VLA、RAG/工具和 Agent 策略/评价。题名无主线联系者不逐篇入队；题名有歧义或可能相关者读完整摘要。替换并非新稿；只按触发检查版本原件是否有实质变化。

## 首批可复查排除与日期线索

| 原件（榜内组） | 处理依据及停止点 |
| --- | --- |
| [2501.16352v1](https://arxiv.org/abs/2501.16352v1) · New · MoE 大数据综述 | 完整摘要：汇总 gating、专家、训练与行业用例，不新增对照、机制或失效边界，不因 MoE 关键词进入候选。 |
| [2501.16372v1](https://arxiv.org/abs/2501.16372v1) · New · LoRA/NAS 压缩 | 完整摘要标为 retrospective，主要回顾既有共享超网与低秩方案，不将叙述本身当新机制。 |
| [2501.16410v1](https://arxiv.org/abs/2501.16410v1) · New · DynAlign | 语义分割标签映射与域适配，希望迁移的是任务 taxonomy，并未形成通用 VLM 表示/系统的新边界。 |
| [2501.16365v1](https://arxiv.org/abs/2501.16365v1) · New · CAND | 医疗恶化预测；按标题明确的领域范围退出，不读无关正文。 |
| [2501.17117v1](https://arxiv.org/abs/2501.17117v1) · New · Histoires Morales | 完整摘要：翻译、标注和文化适配，偏好数据方向能改变输出；未隔离语言/文化/标注对通用评价的混杂，无法修正对齐机制判断。 |
| [2501.16839v1](https://arxiv.org/abs/2501.16839v1) · New · Flow Matching | 已有构造的数学回顾，从 transport plan 延伸到 Markov kernel、随机过程的统一表述，摘要没有对基础生成 trade-off 给出新对照；科学反问题不借此进入。 |
| [2501.16975v1](https://arxiv.org/abs/2501.16975v1) · New · Over-Tokenized Transformer | raw #292；[ByteDance Seed 同题、同七名作者目录](https://seed.bytedance.com/en/public_papers/over-tokenized-transformer-vocabulary-is-generally-worth-scaling) 的公开条目为 2025-05-23，不另计一篇，不替代 1 月精确正文。 |
| [2501.16825v1](https://arxiv.org/html/2501.16825v1) · New · Transformer Bayesian Inference | 完整摘要及定点问题设定：针对模拟任务分布专门训练 conditional flow 近似 GLM/latent-factor 后验，不能当成基础预训练 LM 已学 Bayesian inference 的证据；增量主要是已知模型族摊销后验工具。 |
| [2501.16790v1](https://arxiv.org/abs/2501.16790v1) · Cross · Exponential Family Attention | 完整摘要：混合观测值的指定 exponential-family 条件因子与留出值重建；统计模型有价值，但没有比较改变本项目基础模型训练/执行路径的通用 attention 取舍。 |
| [2501.16945v1](https://arxiv.org/html/2501.16945v1) · New · ToolFactory | 摘要加问题设定：主要交付科学 API 文档抽取/基准和领域工具；不采用通过已有验证工具猜补字段为真实/可信 schema，不据 AI for Science 演示扩展项目。 |
| [2501.16658v1](https://arxiv.org/html/2501.16658v1) · New · Contextual Reinforcement | 摘要有通用 token 压缩主张；只定点核方法与评价，描述图注意力与动态权重，但未找到可确定并与强基线可比的 tokenizer/backbone/任务预算身份，不能用未绑定的综合数字支持新增决策。 |
| [2501.16394v1](https://arxiv.org/html/2501.16394v1) · New · Transformer^-1 | 读摘要和 §2、§3.1–3.3、§4.2/4.4：以预测器能找到接近最优深度为前提得到预算表达；通用 NLP 和设备比较没区分分层图预编译、模型/策略训练和早退出的效果，不为所称动态深度优势新增可辨识边界。 |
| [2501.16689v1](https://arxiv.org/abs/2501.16689v1) · New · MACI | 完整摘要：拆 meta-planner、角色 agent 与独立检查器，指定依赖与约束；没有隔离这些既有部件/外部验证各自作用，未因“多智能体”名称收为新机制。 |
| [2501.16513v1](https://arxiv.org/html/2501.16513v1) · New · Deception | 故障/安全信号定点看评价对象与限制，未取得可独立区分文本、自主意图及真实环境已执行动作的受控证据；不采用生存倾向/攻击能力断言。 |
| [2501.16466v1](https://arxiv.org/abs/2501.16466v1) · New · Network Attacks | 题摘的增量依赖可执行的多阶段攻击工作流，没有独立可保留的系统防御对照；不采构造、复现或可迁移攻击结论。 |
| [2501.16534v1](https://arxiv.org/abs/2501.16534v1) · New · Targeting Alignment | 题摘的构造与潜在滥用不可分开，没有独立验证的防御机制；只记不要从平均拒答反推完整安全，无攻防复现材料。 |
| [2501.17132v1](https://arxiv.org/html/2501.17132v1) · New · ASTRAL | 只核「测试 oracle」评价及其限制。效果与作者生成/执行用例和同源分布绑定，固定样本的评分器差异尚不足以单独改变通用验收机制；不保存提示或其生产链。 |

上述为可复查的分层样本，不把处置理由扩张成整类结论。独立准入按批核核心候选；日级验收由独立主审签收。

## 窗外首公开与替换

| 当日命中 | 实际恢复并停止的位置 |
| --- | --- |
| [PhysBench 2501.16411v1](https://arxiv.org/abs/2501.16411v1) · New | [ICLR poster](https://iclr.cc/virtual/2025/poster/32088) 定向链接的 [OpenReview raw 2025-04-25 捕获](https://web.archive.org/web/20250425171521id_/https://openreview.net/forum?id=Q6a9W6kzv5) 显示公开标记 2025-01-22，Everyone 可见性显示 since 2024-10-04。同题同作者的 PhysBench/PhysAgent 核心早于本窗；不拿后续主页的样本数变化当 1/29 新增结果。 |
| [LoRA-X 2501.16559v1](https://arxiv.org/abs/2501.16559v1) · New | [ICLR poster](https://iclr.cc/virtual/2025/poster/30873) 定向链接的 [OpenReview raw 2025-01-30 捕获](https://web.archive.org/web/20250130073917id_/https://openreview.net/forum?id=6cQ6cBqzV3) 显示公开标记 2025-01-22，Everyone since 2024-10-04；对应同核心的子空间适配。两个 forum live 均返回验证挑战，恢复的是官方历史页正文，不以爬取时间当首发日。 |
| [TAID 2501.16937v1](https://arxiv.org/abs/2501.16937v1) · New | [NeurIPS 2024 workshop 作者正文](https://openreview.net/pdf?id=xorMT2QZRS#page=1)、[东北大学 NLP 同题公告](https://www.nlp.ecei.tohoku.ac.jp/news-release/11509/)和[作者报告](https://hermite.jp/talk/) 证同核心动态插值早于本窗。正文首公开与正式 ICLR/新展示不同；不重读旧日期，也不将发布的模型名作为新机制加分。 |
| [RESTA 2501.16497v1](https://arxiv.org/abs/2501.16497v1) · New | [NeurIPS 2024 Safe Generative AI Workshop 原作者稿](https://openreview.net/pdf?id=GkBRng3Hl9#page=1) 的题摘已含同一随机嵌入平滑、逐步聚合防御；未找到本窗改变机制的证据，非首发。未查攻击设置。 |
| [DynaPrompt 2501.16404v1](https://arxiv.org/abs/2501.16404v1) · New | 从 [ICLR poster](https://iclr.cc/virtual/2025/poster/30415) 定点取得 [OpenReview raw 2025-02-24 捕获](https://web.archive.org/web/20250224100457id_/https://openreview.net/forum?id=EFZEdHB3Mp)。历史根帖显示 `Published: 22 Jan 2025`、Everyone since 2024-10-04，且同题同核心在线 prompt buffer 与 dynamic appending。live forum 有验证挑战，历史原件足以排除当窗首公开。 |
| [LARRY/SAL 2410.17840v2](https://arxiv.org/html/2410.17840v2) · Replacement #511 | [旧 v1](https://arxiv.org/html/2410.17840v1) 与 v2 仅因当日实质性疑问定点对照：方法、单/多服务器、限制章节相同；对规范化后的 100 个正文段落和图表 caption 计算 SHA-256，两版相同，无证据表明服务机制、对照或安全约束变化。 |
| [2408.07978v3](https://arxiv.org/html/2408.07978v3) · Replacement #480 | [旧 v2](https://arxiv.org/html/2408.07978v2) 已有 drafter-invariant，但点态 Gumbel 对比未证；v3 有新定理，具体采用见日报。 |
| [2408.00989v3](https://arxiv.org/html/2408.00989v3) · Replacement #475 | [旧 v2](https://arxiv.org/html/2408.00989v2) 对照新版 §4、§5 安全相关的测试总体、故障传播与复核；不是改标题即算新稿，不进入执行材料。 |
| [2410.17127v2](https://arxiv.org/html/2410.17127v2) · Replacement #508 | 对照 [旧 v1](https://arxiv.org/html/2410.17127v1) §6，确认新版 §6.5 新增外部调用账费反例；保留新增部分，不重复评分或深读不相关附录。 |

## 机构原件的停止点

除日报第 2 节列出的来源外，无周频或其他按需扫描。窗口旁的定向搜索只用于定位、核验版本归属，摘要未充当正面证据。

| 来源 | 入口和实际停止位置 |
| --- | --- |
| OpenAI | Research 以 `January 29, 2025 + model/agent/research` 定位 [Model Release Notes](https://help.openai.com/en/articles/9624314-model-release-notes)，读 1/29 ChatGPT 4o 更新完整说明及 1/31 相邻项。4o 数据截止范围、图表/图像理解与 benchmark 宣称，无训练分解、评测成分或可归因的新对照；不为不改变贡献排除再追日期级站点时区。 |
| Anthropic、Meta | 历史恢复用 Wayback Availability `timestamp=20250129120500`，分别返回 20250129024440、20250127055408。Anthropic 取原页嵌入的 research 发表字段，最晚到 2024-12-19；补检 1/27–2/1 的模型/可靠性/Agent。Meta 原页到 Featured SAM2/研究目录，补点同期 Newsroom 的 Llama/FAIR，非完整历史论文目录。 |
| Google | DeepMind 历史原件 20250129142809 的 Latest posts 止于 2024-12-17；Google Research Publications 是现行主题索引，搭配 1/29 模型、推理、多模态、语言与系统原始查询。保 Google 作者 Conseca，已在 arXiv 计一。用户排除家族未访问。 |
| Qwen、DeepSeek、Moonshot | Qwen 主博客定点 VL、1M、Max 三条；Max 保留官方原始 HTML `2025-01-28T23:00:04+08:00`。DeepSeek 查官方 R1/Janus 发布及 API 变更记录而不以 arXiv 提交日推回；27 Jan Janus‑Pro 作者仓直接给报告。Moonshot 以官方研究索引 k1.5 1/20 与 MoBA 2/18 跨窗相邻记录为锚，再用平台 Blog 和原仓定点检查；不扫全部提交。 |
| Z.ai、ByteDance Seed | 目标日期查 GLM/多模态/Agent 或 Seed 基础模型/训练；Wayback 最近目录捕获分别是 20260628180638、20250817203449。处理了可定位的 GLM 官方发布/仓与 Over-Tokenized 同题目录事件；现站主题列表不等同为 1/29 穷尽。 |
| Baidu、Xiaomi MiMo、MiniMax | Baidu 历史入口最快照 20250630092452，与厂商 Q1 公告的 3 月主版本边界分开；MiMo 只查首代模型、正文/仓发布而不回扫当前模型全系。MiniMax 英文 Blog 最接近捕获 20260601015052，中文旧入口跳当前新站、Agent Tech Blog 无目标窗架构日期；同期锚只到 1/15 MiniMax‑01 和 2/28 Image‑01。 |

本记录不支撑机构历史目录无遗漏；日报 §5 的外部缺口只在有相应原件时恢复。腾讯混元按用户范围边界不访问，不记为零。
