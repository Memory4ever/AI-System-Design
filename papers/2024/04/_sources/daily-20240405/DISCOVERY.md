# 发现记录 — 2024-04-05

报告日 2024-04-05；公开窗口 2024-04-04 北京时间自然日。历史单日补跑，执行于 2026-12-03（UTC+08）。以 [V3 日报](../../05/README.md) 为候选/证据维护入口。未跑 arXiv Catchup，未扫描 Weekly 组，未访问腾讯混元及被暂停的 OpenReview 材料，也没有把 AI for Science 改投通用节点。

## arXiv 原件与窗口

- [arXiv 历史 CS 公告原件](https://web.archive.org/web/20240404213247id_/https://arxiv.org/list/cs/new)：栏头 `Thu, 4 Apr 24`，捕获 2024-04-04 21:32:47 UTC；New #1–322、Cross #323–368、Replacement #369–657，同日三组各至尾。SHA256 `ba8c094dff5f22f24ca20ebe92a7c9cfb5be7e0c22a3224a83eed317e91d413a`。用历史官方榜原件，捕获时间不是单论文公开事件时刻。
- 依据 [arXiv 公告日程](https://info.arxiv.org/help/availability.html)，该榜对应前一晚 EDT 的公告，落入 04-04 北京日；个体提交戳不作公开戳。Cross 与 Replacement 本身不是首发。对 [2404.02254v1](https://arxiv.org/abs/2404.02254v1)（提交 2024-04-02 19:21:28 UTC）、[2404.02538v1](https://arxiv.org/abs/2404.02538v1)（04-03 07:50:53 UTC）的 Cross 另查 [DataCite DOI 元数据 02254](https://api.datacite.org/dois/10.48550/arXiv.2404.02254)、[02538](https://api.datacite.org/dois/10.48550/arXiv.2404.02538)：`findable`、`arXiv`，`registered` 分别为 2024-04-04T01:49:01Z 和 01:55:38Z。两者分别过 EDT 04-02 cutoff 且在 04-03 cutoff 前，最早公告约束 04-04 00:00Z，组合在同一北京时间自然日而不是用 CS Cross 位次冒充首发。未见更早公开正文线索。02538 PDF 首页的模板式出版字段与实际身份分开，以 arXiv 和 DOI 联合依据为准。
- 原件可用 `ruby /private/tmp/asd-marapr24.AM2I2D/find-board.rb 2024-04-04` 对入口/分组/哈希；同目录 `board-rows.rb SNAP [ids]` 以 ID 取题目、分类及有附摘要的整段原件。精确候选源链接在报告 §3–4 逐项列出；未将本地下载的 HTML/PDF 当新入口。

| 分类主题切片 | 实际检索或补检 | 停止依据 |
| --- | --- | --- |
| cs.CL / cs.LG / cs.AI / cs.IR | language/LLM、Transformer、tokenization、self-training/collapse、fine-tuning、pretraining、distillation、calibration、evaluation、reasoning、prompt、tool/agent、retrieval/grounding | New/Cross 同日期标题查漏；潜在相关读题摘，命中主题的版本看标签或精确页 |
| cs.DC / cs.AR / cs.PL / cs.OS / cs.PF | optimizer、sparse/quantize、GPU/parallel/serving、communication/state、cache、kernel/compilation、compute/memory/capacity、inference cost | 止于同三组尾；排除通用网络/非主线 HPC；未把硬件术语本身当相关 |
| cs.CV / cs.RO / cs.MA | multimodal/VLM、vision-language、generation、diffusion/consistency/flow、world model、closed loop/trajectory、control、agent/multi-agent | 只读有通用表征、生成或交互机制线索的摘要；机器人、视频领域任务不自动入池 |

先按 subject + 两组同义词搜索主题行，再用当日标题补检新命名（例如 APEX、T-GATE、RealHumanEval、CherryQ）；同 ID 以及厂商与其 arXiv 原件归一，Replacement 不并入首发。全分类名称只是入口；CS 其他主题是查漏线索，不把 657 条当逐篇队列。限当窗及实际主题，不用检索命中数或论文预印本标签作贡献证据。

## 准入校准与停止点

- 首批独立 PRE：MoD 的固定槽数与因果 decoder、LASP 的可传线性注意力状态、推理最优 MoE 的模型族预算、RealHumanEval 的真人/代理差异、AKL 的可表示与有限训练边界。主会话同意初筛，并要求强调 LASP 仅限能保递推状态的线性 attention、KL 结论只在同教师分布可表示时成立，RealHumanEval 不由偏好签发生产率；MoD 和 MoE 必须先查目标章节是否已有机制。
- 同批抽检代表排除：2404.02261 LLM 标注加 active learning 在低资源分类的组合，未提出训练/标注机制新边界；2404.02318 依自然语言、分割与几何处置局部编队，无可迁移的闭环控制协议；2404.02532、2404.02637 没有可独立采用的防御贡献，按身份和范围排除，不读、不转述攻击实现。
- 其他有辨别价值的排除：2404.02249 面向 CTR 的相似样本 Transformer，不当通用生成检索；2404.02357 面向通用多核/SPEC 类切片的 interposer topology（作者实测模拟用 PARSEC），未给主线 AI 端到端结果；2404.02285 为 CLIP 特定 few-shot linear probe，非表征预训练或融合机制；2404.02340 比较标注人建模在特定主观 NLP 数据集上的效用，不提升为模型生产链标签机制；2404.02523 提供 egocentric affordance 数据及感知输出，没有借反馈执行/校正；2404.02407 定点看题摘及设计，只对局部控制方法作比较，未给足支撑 foundation policy、真实环境安全或通用跨任务交付边界；2404.02702 是任务内音频 codec 的双路条件适配，不采身份生成方向；2404.02742 是 driving 场景渲染/重建，没有可独立采用的通用世界状态转移；2404.02540、2404.02456 以题集覆盖为主，未说明影响基准可比性的具体失效；2404.02675 只核题录与一般披露治理方向，未见项目所需可核的技术增量，不读风险操作材料。2404.02831 与医学/生物条目按阶段暂停或主题排除，不审实现。
- Replacement 源榜把评论和完整摘要分开。对主线辨别项核精确版与原有判断所需的最小差额，不比整文。**入选**：2311.07463v2 的污染诊断/扩展，2403.02694v2 的客户端适用范围证据，2403.11322v2 的新交互环境、2312.11805v2 的后训练与交付分责。**不重收**：2311.01235v2 的 CACM 接收不是新的 Agent 实验；2311.09144v2、2311.09533v3 的 NAACL 状态不当新机制；2312.09056v2 的 CVPR 与既有同核心 auxiliary regularizer、以及来源指出的文本重合不当首发；2311.01544v3 对 FDT 与压缩结论的题录/核心说明未给实质变更信号；2312.00968v2 仍为同一低秩专家/路由机制；2403.08730v2 的核心偏好构造与 [既有 03-15 审阅](../../../03/15/README.md)相同，未见需要重开的结论；2403.13352v3 同家族 [既有 03-22 审阅](../../../03/22/README.md)，未另计偏好工程变化；2404.00228v3 与 [04-03](../../03/README.md)已记 freeze/子空间机制同家族；2404.01700v2、2403.19866v2 的同核心更新无可核的新机制或边界。2310.03903v2 的版本说明与核心游戏设定检查未将旧 coordination benchmark 重收；2311.09619v2、2311.13148v3、2312.17296v4、2403.18346v3 未据可见的精确题录或已有核心确认实质更新；2401.17377v2 的 n-gram/suffix-array 不能从更新日期重收。Gemini v2 的定点恢复见下与日报 §4。
- 安全/纠错排除单查题录：2305.14710、2307.16888、2401.12255 不因会议接收或 tag 更改恢复攻击操作，未提出可独立采用的本次技术增量；2305.14910 与 2311.13127 的防御方向只看当日公告的接收备注；不把会议接收变成新防御机制，也不打开与攻击不可分的实现步骤。标题中的 `Off-Policy Correction`（2111.11229）是既有 MARL 算法术语、不是论文勘误。
- Gemini 2312.11805v2 先只找到同摘要/无评论的 Replacement，后恢复官方 [v1](https://arxiv.org/pdf/2312.11805v1) 与 [v2](https://arxiv.org/pdf/2312.11805v2) PDF；实际新增独立的 Apps/API 后训练和模型工具循环小节，达到重要修订门槛，已单列 §3–4，不再列为恢复缺口。页数只用于定位，不单独作为实质变化；未读与攻防、生物等操作不可分的范围。补核两条近门槛的新论文 SoA 及比较三种消费者的翻译检索，按局部实证接纳，不从题级或单任务结果授权跨域泛化。

## 机构和工件原件

| 来源 | 核验入口及停止位置 |
| --- | --- |
| OpenAI | [Research](https://openai.com/research/)、[News RSS](https://openai.com/news/rss.xml) 的四月历史条目、[API changelog](https://developers.openai.com/api/docs/changelog) Apr 4 以及 [作者公告](https://openai.com/index/introducing-improvements-to-the-fine-tuning-api-and-expanding-our-custom-models-program/)。官网日期 April 4，RSS 字段 Thu, 04 Apr 2024 00:00:00 GMT 为日期佐证，不冒称真实午夜发布。公告顶端 2026-05-08 的停用更新不是旧事件。 |
| Anthropic | [Research](https://www.anthropic.com/research)、[Interpretability](https://www.anthropic.com/research/team/interpretability) 与 [News/Alignment](https://www.anthropic.com/news?subjects=alignment) 的四月模型、Agent、可靠性查询；News 可见 04-02 与 04-23 条目，Interpretability 04-23/26 已出窗，不以分类目录断言全机构无条目。 |
| Google | [DeepMind Blog](https://deepmind.google/blog/) 历史月份 p8–9 与 [Google Research Pubs](https://research.google/pubs/) / [Blog](https://research.google/blog/) 2024-04 切片，后者本地原件可见 04-09～23 题目；当日实际原件 MoD、Gemini 放 arXiv 家族内，旧 Gemini 发布不重收。 |
| Meta | [Blog p8](https://ai.meta.com/blog/?page=8) 跨 03-20 到 04-25，日期邻接 03-20/04-11；[Research](https://ai.meta.com/research/) 的模型与训练机制同范围。 |
| Qwen | [历史 Blog p8](https://qwenlm.github.io/blog/page/8/) 04-02 / 04-16；[Qwen1.5 技术 Blog](https://qwenlm.github.io/blog/qwen1.5/) 最初日期早于本日。[Base commits](https://huggingface.co/Qwen/Qwen1.5-32B/commits/main)：04-03 09:03:04Z 权重上传（北京时间仍 04-03），04-03 20:06:06Z README（04-04 BJT），04-04 04:19:13Z 配置（04-04 BJT），04-05 10:36:46Z 新增 LICENSE（04-05 BJT）；[Chat commits](https://huggingface.co/Qwen/Qwen1.5-32B-Chat/commits/main)：04-03 20:10:45Z 权重提交、04-04 02:01:53Z 与 03:15:52Z tokenizer 配置（04-04 BJT），04-05 10:36:02Z 许可（04-05 BJT）。从作者版 [GQA 配置](https://huggingface.co/Qwen/Qwen1.5-32B/blob/f6a7044caa8b012fcccbaeeff0d5e6897a49701a/config.json) 只能核模型工件而非新架构研究及实际服务；差 n_token/chat template 可能影响兼容但不据 commit 定公开，保日报 §5。 |
| DeepSeek | [Research](https://www.deepseek.com/) 定点以及 [DeepSeekMath](https://github.com/deepseek-ai/DeepSeek-Math)、[DeepSeek-V2](https://github.com/deepseek-ai/DeepSeek-V2) 官方原件作前后身份边界；未恢复逐日 Research。 |
| Moonshot | [平台 Blog](https://platform.kimi.com/blog) 的 2024 语言模型/上下文切片及 [MoonshotAI GitHub](https://github.com/MoonshotAI) 的相关项目线索，停止在窗口相邻材料；未把媒体新闻和当前文档归为本日。 |
| Z.ai | [Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released) 与 [ChatGLM-Math 作者稿](https://arxiv.org/html/2404.02893v1)；一个论文家族，不由作者报告的“部署”推出产品版本或能力。 |
| Seed | [论文目录](https://seed.bytedance.com/en/public_papers) / [Research](https://seed.bytedance.com/en/research)，按 2024 与语言/视觉/系统筛：缓存 `m16-seed-1-{0,20,40}.json` 实际 19/18/10 条、末页 `has_more=false`；`m16-seed-2-{0,20}.json` 为 2/0 条、20 处停止。离本窗近的目录项 Magic-Boost 标 04-09，是窗外，不冒认 04-04。回包 `total` 分别为 52 和 31，差额没有由返回的尾页或日期证明可排除，见 §5。 |
| ERNIE / MiMo / MiniMax | 分别看 [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/) / [仓库](https://github.com/PaddlePaddle/ERNIE)、[MiMo](https://github.com/XiaomiMiMo/MiMo)、[MiniMax Blog](https://www.minimax.io/blog) / [中文](https://www.minimaxi.com/blog) / [Agent 技术博客](https://agent.minimax.io/docs/techblog) 的相关项目和日期；ERNIE/MiniMax 未恢复本日历史索引，没有用当前页当过去；MiMo 这一品牌入口和模型在窗后。 |
| Cohere | [公告原件](https://cohere.com/blog/command-r-plus-microsoft-azure) Ghost 元数据 `datePublished=2024-04-04T09:30:07.000-04:00`，北京 04-04。只纳公告事件，[作者 card](https://huggingface.co/CohereLabs/c4ai-command-r-plus) 用于核接口，HF API 的 repo create 时间（2024-04-03T13:27:04Z）不作首次公开权重时间；当前 gated，不绕过认证，不用 08-2024 版回填。 |

- Qwen 逐键检查的是 [Base 此次提交](https://huggingface.co/Qwen/Qwen1.5-32B/commit/f6a7044caa8b012fcccbaeeff0d5e6897a49701a)与 [Chat 第一次](https://huggingface.co/Qwen/Qwen1.5-32B-Chat/commit/a877c2d934bd5f86a5c7915936f22d636066d1e1)/[第二次](https://huggingface.co/Qwen/Qwen1.5-32B-Chat/commit/40d7e8ff3f0c55eb259796eb581d97695cfd0e38)的原始 JSON；Base 只变 `chat_template`，Chat 首次变附加特殊标记、`eos_token` 与模板，第二次只变模板。仅是工件兼容性实质信号，不把已存在的 GQA 写成这一天独立技术首发，也不由当前 raw URL 的可读性证明当时可见。

表外与辅助定位只限这些有具名相关线索的官方入口。按需触发的判断是目标窗未确认独立会议批次、协议变化或评测套件更新，旧论文的接收标签只属本日 arXiv 修订筛查。2024-04-04 可恢复的历史窗口、筛选证据与隔离项按日报 §2 和 §5 解释。
