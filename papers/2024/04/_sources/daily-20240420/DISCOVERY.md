# 2024-04-20 Daily：原始发现和定点排除

本日窗口是北京时间 2024-04-19，不覆盖 04-20。完成判断仍由 [日报 §6](../../20/README.md#6-复核) 维护。

## 原始板、发现切片和停止点

[arXiv 当日日榜原件](https://web.archive.org/web/20240419044123id_/https://arxiv.org/list/cs/new) 页内日期 Fri, 19 Apr 2024。捕获戳 `20240419044123` 及 SHA-256 `f6791f45dcb5d89afb29b9d2fdc8cf508e158c0879abe35f561befdeef73a8c6` 是原件身份，不是每天每篇发行的时间。按对象 ID 抽出 New 345、Cross 30、Replacements 230，三组互无重复。相关 New 的归日证据是该原始公告，因为提交时间不是公开时间；相同 ID 的厂方首发和论文原件按家族核，相关非每日分类的 Gboard 原件仅按作者线索点查。

基于 title/subject 做模型训练和表征（CL/LG/AI，LLM/Transformer/position、pretrain/SFT、preference/MLP/quantization、evaluation）、模型执行（DC/AR/PL/OS/PF，GPU/cache/kernel/accelerator、speculation/activation、低比特与压缩）、多模态（CV/RO，foundation encoder、attention/diffusion、video representation/world model、robot policy 和生成）、Agent（AI/IR/MA，planning/feedback、合作、显式读写与 retrieval）四个切片。每个切片到原板当日三组尾部；再用相关标题浏览补同义遗漏，例如 EdgeFusion 的 on-device 生成与 NonGEMM 的运行时 profile。完整题摘决定贡献；含糊案例、重要修订或安全信号按下文补正文。大量明确传统 ML、硬件单元、科学/医疗、普通 NLP 应用以及 CS 非本项目主题只作宽板背景，不逐条扩为任务。未使用 Catchup，未扫描每周来源，未触发新增按需会议批次，关闭暂停项。

TriForce、DPO/Q、LazyDiffusion、EvalGen 均出现在此 New 组，分别对应 [11912](https://arxiv.org/abs/2404.11912v1)、[12358](https://arxiv.org/abs/2404.12358v1)、[12382](https://arxiv.org/abs/2404.12382v1)、[12272](https://arxiv.org/abs/2404.12272v1)；最早可证的是本板。对准确题名、原始 v1 与具名作者/项目站（[TriForce artifact](https://github.com/Infini-AI-Lab/TriForce)、[LazyDiffusion](https://lazydiffusion.github.io/) 和 [EvalGen 作者正式稿](https://people.eecs.berkeley.edu/~bjoern/papers/shankar-validators-uist2024.pdf)）做定点查重；未见需要改归的更早公开同核心正文。仓库存在或后续会议论文不代替这一证据。

## 代表性排除与归属

- [Reka 2404.12387](https://arxiv.org/abs/2404.12387v1)：同作者标题/模型家族/报告，作者 [04-15 公告](https://reka.ai/news/reka-core-our-frontier-class-multimodal-language-model) 已链 [完整报告](https://publications.reka.ai/reka-core-tech-report.pdf)。本日起不重列。不是因报告本身没有贡献。
- [2404.12150 v1](https://arxiv.org/html/2404.12150v1) 是 Korbak 的博士论文，Bayesian/KL、distribution matching、pref/pretraining 主线可追到其 [2022 KL Bayesian](https://arxiv.org/abs/2205.11275)、[2022 RL 与 distribution matching](https://arxiv.org/abs/2206.00761)、[2022 conditional distribution alignment](https://proceedings.mlr.press/v162/korbak22a.html)、[2023 pretraining preferences](https://arxiv.org/abs/2302.08582) 等作者工作；摘要所列不是本窗首次技术增量，未将整篇 thesis 当一个新训练贡献。
- [2404.12195 v1](https://arxiv.org/abs/2404.12195v1)：不同合成指令来源、GPT-4 过滤、QLoRA 连续训练、HH-RLHF SFT→DPO 的 3B recipe；未分离换数据、阶段和评委，不从 leaderboard 位置推出稳定阶段设计。[2404.11932 v1](https://arxiv.org/html/2404.11932v1) 另核 §4–5 的单模型交叉语言数据再配比及翻译输入，主要是特定指令混合和配套语言一致性分，未验证共享表示机制/推广到不同语言或目标数据取舍。
- [2404.11730 v1](https://arxiv.org/abs/2404.11730v1) 主要用一个新文字 puzzle 测 LLM；题摘未给能区分记忆、常识和推理的独立设计判断。[2404.12283 v1](https://arxiv.org/html/2404.12283v1) 的文本清洗/重写主要改善单一分类切片，两个近邻任务无同向普遍结果，不证明 embedding 检索或索引机制。对照：CompAct 控制 atomic vs compound 分布，LongEmbed 将位置扩展与召回分开，因有诊断机制保留。
- [2404.11964 v1](https://arxiv.org/html/2404.11964v1)：有限软件代理案例让模型从终端逐步制作用过的工具；不单由工具拼装论证受治理 lifecycle、安全权限、隔离回归或可靠 self-improvement。仅保留身份与设计理由，不复述操作方案。[2404.12135 v1](https://arxiv.org/abs/2404.12135v1) 以七角色和贡献/专长票权组织微服务特定 RCA，未给消除共同错误或权限治理的机制；不把 blockchain 类比和任务提升当通用协作证据。
- [2404.12038](https://arxiv.org/abs/2404.12038v1) 的具体主增量是主动修改安全机制以绕过行为约束；攻击方式、可执行细节或改进不采证、不评分、不入 Books。明确防御评估的 CHANGE、SelfDenoise 只采检查边界及代价。替换组 `2404.10335v2` 同样不采操作攻击路径；`2404.03027v1→v2` 的安全相关改动只核必要的前言/表述与评估对象，未发现本次版本改变防御指标或资格，不载荷、不导出数据。
- 生医/科学应用和普通控制反例：[2404.12355](https://arxiv.org/abs/2404.12355v1) 面向 PDE 解算，按当前阶段排除；[2404.12314](https://arxiv.org/abs/2404.12314v1) 合成健康记录、[2404.11843](https://arxiv.org/abs/2404.11843v1) 胸片诊断，没有本项目的基础模型或系统判断增量。

## 替换组重点对照

精确变更以 [原板](https://web.archive.org/web/20240419044123id_/https://arxiv.org/list/cs/new) 的 Replacement 行和各 [版本链](https://arxiv.org/abs/2312.06585) 对齐，版本链 UTC 提交不替代原板公开日。报告六件重要修订逐项链接，Gboard 同日官宣与原稿 v2 合并一族。关闭实例：

- [MVDream v3](https://arxiv.org/html/2308.16512v3) 至 [v4](https://arxiv.org/html/2308.16512v4) 的多视图一致、用户研究、视图数消融、随机相机以及 SDXL+Zero123XL 对照原先已存在，主要把附录消融搬到正文、重排限制；不把原结果当新增。
- [Mobile-Agent v1](https://arxiv.org/html/2401.16158v1) 至 [v2](https://arxiv.org/html/2401.16158v2) 主流程和评估不变，主要引言/案例文案；[SelectLLM v4](https://arxiv.org/html/2401.16553v4) 至 [v5](https://arxiv.org/html/2401.16553v5) 增相关工作引用，非标注选择机制变化。
- [Spiral of Silences v1](https://arxiv.org/html/2404.10496v1) 至 [v2](https://arxiv.org/html/2404.10496v2) 正文主要段落与评价结果一致；[LAPTOP-Diff v1](https://arxiv.org/html/2404.11098v1) 至 [v2](https://arxiv.org/html/2404.11098v2) 主要损失公式排版，选择/蒸馏及结果相同，现行后续版本不倒填本窗；[LongVQ v1](https://arxiv.org/html/2404.11163v1) 至 [v2](https://arxiv.org/html/2404.11163v2) 公式显示/排版变化不构成新增压缩机制；[Octopus v3 v1](https://arxiv.org/html/2404.11459v1) 至 [v2](https://arxiv.org/html/2404.11459v2) 为中文示例文字差分，不是新的模型/执行约束。
- [Gboard v1 归属](https://web.archive.org/web/20240418013637id_/https://arxiv.org/list/cs/new) 是 04-18 New，04-19 为 Replacement 与作者发布。中央界已经在 v1 的 §3/§4.1 条件化，v2 保相同参数，并在摘要和结尾明确条件口径；不得把报告当首次提出 trie。Blog 独立公开面向产品的路径和在研边界，不在本日采传闻供给。

## 厂方入口边界与停点

- [OpenAI RSS](https://openai.com/news/rss.xml) 的精确字段 `Fri, 19 Apr 2024 19:00:00 GMT` 对应 04-20 03:00 BJT；arXiv [提交 UTC](https://arxiv.org/abs/2404.13208v1) 为 04-19 22:55:23Z，也不能替代原件的公开日期。报告 §5 将窗外线索单列。
- [Google Research 四月页](https://research.google/blog/2024/04/) 的 04-19 卡链接同日 Gboard 原文。DeepMind [官网](https://deepmind.google/blog/the-ethics-of-advanced-ai-assistants/) 明标 Apr19，PDF 封面同为 `2024-04-19`；后上 arXiv 不另计。独立的 [Anthropic Circuits Updates](https://www.anthropic.com/research/circuits-updates-april-2024) 日期官方给 04-26；不能凭 month 标题填本日。Meta 及 Qwen 的邻接档案见 §2。
- Seed 论文页实际读到 19/18/10 条，`has_more=false` 在 offset 40；Blog offset 0 为 2，next=20，之后缺 `sub_article_list` 但 `has_more=false`。声明 52 / 31 与实到 47 / 2 不同，49 条按原 `PublishDate` 毫秒换为 +08:00 日过滤；不把网站总数或原始 metadata 当当日首发或全历史档案。需要重开时只恢复该窗缺失的官方片段。

完整源覆盖和复核停点见日报 §§2/5/6。
