# 2024-04-24 Daily：当日发现、版本与筛选记录

唯一窗口：北京时间 2024-04-23 自然日。检查时间 2026-12-03 12:15～12:26 +0800。无 Catchup、无周度来源、未恢复暂停来源。正式证据见[日报](../../24/README.md)。

## 当日公告和查询边界

- [存档的 arXiv 官方公告](https://web.archive.org/web/20240424000243id_/https://arxiv.org/list/cs/new)页首 `Tue, 23 Apr 2024`，捕获 `2024-04-24 00:02:43 UTC`，不能将捕获日期替代公告日；原件 SHA-256 `7d583541ee5e903a57e9ec44fb7472cc4dd1fac8251047cb9cb2161e0bb5c16a`，`find-board.rb 2024-04-23` 查日，`board-rows.rb <原件> [arXiv IDs]` 取 New 627、Cross 77、Replacement 407；1111 行为宽列表的行数，不是审阅数。
- 主题用 `cs.CL/LG/DC/AI` 查 decoder/训练数据/对齐、稀疏与量化、上下文、推理服务和 Agent；`cs.CV/RO` 查多模态接口、蒸馏、状态、VLA/闭环；`cs.AR/PL/OS/PF` 查 layout、边端运行、kernel、硬件与内存；`cs.IR/MA` 查多轮检索、RAG、评审与协作。原榜标题用 foundation/large-language/LLM、vision-language diffusion、layout/GPU、KV/quant/LoRA、world/agent、retrieval/embedding 等同义方向补检；如 SmartMem 和 Two-Step SPLADE 来自第二次补检。读有界命中的题摘及当日版本，不把 CS 所有技术条目设计成逐项待办。AI for Science、一般传统算法和领域应用不扩扫。
- 日报 New 文章按精确 v1；重要 Replacement 为 `2306.00978v2→v3`、`2212.09412v2→v3`、`2311.17406v1→v2`、`2312.07509v1→v2`、`2402.01830v1→v2`、`2403.06098v1→v2`、`2404.07600v1→v2`。提交历史仅为了绑定公告中的版本，不改论文首公开：AWQ v3 `21 Apr 03:47:49 UTC`，其 v4 `23 Apr 19:51:53 UTC` 已晚于该公告正常批次的 cutoff；其余具体版本按版号原件和公告锚。候选链接和关键证据位置均在日报。DPO/PPO 的轻量对照没有移到本日重新评分。

## 机构范围及跨日身份

- OpenAI [RSS](https://openai.com/news/rss.xml)原字段转 BJT：`Introducing more enterprise-grade features for API customers` 与 `OpenAI’s commitment to child safety: adopting safety by design principles` 为 4 月 23 日；前者有项目作用域的新增部署接口，后者是原则说明、无新工程对照。`The Instruction Hierarchy` RSS 是 4 月 20 日 BJT，其[官方页](https://openai.com/index/the-instruction-hierarchy/)标 April 19，只有摘要、作者和正文外链；没有那时已经提供完全正文的可证原件。`v1` 提交是 `2024-04-19 22:55:23 UTC`，在[4 月 23 原榜 New #64](https://web.archive.org/web/20240424000243id_/https://arxiv.org/list/cs/new#item64)可证正文公告；只记一次。`GPT-4 API general availability` 等 RSS 重挂的是旧题名，不按迁站日期当本窗新技术。
- Anthropic [历史新闻筛选](https://www.anthropic.com/news?subjects=alignment)定位到 4 月 23 日儿童安全原则，4 月 2 日的旧研究与 4 月 26 日的 Circuits 不挪窗，当前可见窗口无新增技术原件。Google [2024-04 目录](https://research.google/blog/2024/04/)的上端 4 月 23 日 DIDACT build repair 是新部署实验，不是 2023 DIDACT 技术首发；DeepMind [第 8 页](https://deepmind.google/blog/page/8/)和[第 9 页](https://deepmind.google/blog/page/9/)覆盖 April 附近未另见当日正文。
- Meta [4 月检索切片](https://ai.meta.com/global_search/?page=17)的 canopy height 是领域测图，`Generating Illustrated Instructions` 同家族[旧 arXiv 正文](https://arxiv.org/abs/2312.04552)已在 2023 年出现，此数据库/会议信息不重算。Llama 3 4 月 18 日[责任说明](https://ai.meta.com/blog/meta-llama-3-meta-ai-responsibility/)宣布工具；本窗是 `2404.13161` 的可证正文与对照证据，不把工具宣布作首次研究正文日期。
- Qwen 的 [第 7 页](https://qwenlm.github.io/blog/page/7/)和[第 8 页](https://qwenlm.github.io/blog/page/8/)止于 4 月 25 与 4 月 16 的相邻发布；对 DeepSeek/Moonshot/Z.ai/MiniMax/ByteDance-Seed 核额外官方项目定位 `org:<组织> created:2024-04-23`（每条 `total_count=0` / `incomplete_results=false`），它只观察 repo 创建。Kimi 可见 2024 目录止于 5 月 29 日；Z.ai 与 ERNIE 列表及发布说明无法恢复该时段完整历史公告，MiniMax 双语目录目前未收回本窗日期切片。上述缺口不宣称零命中。MiMo 的 [2025 Q1 官方说明](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)确认首次推理模型晚于 2024。
- Seed [2024 筛选论文](https://seed.bytedance.com/en/public_papers)与[博客](https://seed.bytedance.com/en/research)，页起点 `0,20,40`：论文分 19/18/10 共 47/52，博客 2/0/0 对 31，均到 `has_more=false`；按 `ArticleMeta.PublishDate` 转 BJT，4 月 20–25 日的已返回记录只有 `Hyper-SD` 条目标 `04-21 00:00`，现页无证据当时已给研究正文。作者[仓库历史](https://huggingface.co/ByteDance/Hyper-SD/commits/main)与[项目](https://hyper-sd.github.io/)分出 4 月 20 日 artifact/demo、4 月 21 日示例，以及本窗 New #299、4 月 23 日作者仓库更正加入精确 arXiv 正文。日期不能互换。SEED-X 的[项目时间线](https://github.com/AILab-CVC/SEED-X)则是 4 月 22 日 demo、4 月 27 日权重、5 月 2 日训练代码；其 [v1](https://arxiv.org/html/2404.14396v1)属本窗原榜正文。
- Microsoft [Phi-3 公告](https://azure.microsoft.com/en-us/blog/introducing-phi-3-redefining-whats-possible-with-slms/) 原公开日期 April 23，[正式 v1](https://arxiv.org/html/2404.14219v1)同窗原榜 New；v1 提交 `22 Apr 14:32:33 UTC`，不是公开日。v2 `23 Apr 14:49:38 UTC` 是后续提交，不以此表述证实另一版本已在本窗公开。仅处理同窗权重交付和对应技术报告，一个家族。
- OpenELM [Apple 研究页](https://machinelearning.apple.com/research/openelm)仅标 April；`2404.14619v1` 提交 `22 Apr 23:12:03 UTC`，越过办公告所需的东部时间截点，完整原公告里未出现。CoreNet `9effa1d` 的 Git 作者时刻 `23 Apr 23:07:17 UTC`，加 arXiv 链接的 `5b50eca` 为 `24 Apr 01:34:14 UTC`，均不能代证明当时公开可读；HF 的 `datetime` 字段 `2024-04-23T18:25:56` 不带明确时区或 repo 可见性。保留可定点恢复的跨日界，不借 4 月条目宣告本窗首次开放。
- SuRe [会议正式页](https://proceedings.iclr.cc/paper_files/paper/2024/hash/428ceef2cd8a53add7213e04d1746479-Abstract-Conference.html)同名、同作者；[个人评述](https://hwaaaaanii.github.io/posts/SuRe/)标题带 `16 Jan 2024`，但其页面及元数据实际发布是 4 月 28 日，且链接 arXiv，不能用该标题锁定正文字段。未复开暂停入口，保留首公开不确定项。已读 exact-v1 §3 Algorithm 1/Fig. 2、§4 Tables 1–4：在同一检索池按答案候选构造条件摘要，再评分支持；结果局限是作者四个 QA 场景、不会补回缺失真答案、有重复生成/核验成本。该内容不支撑本窗采用，只为将来归属证据到达后复用。
- [商汤官网](https://sensetime.com/cn/news/51167729)正文页日期 4 月 24 日，[交易所发布记载](https://www1.hkexnews.hk/listedco/listconews/sehk/2024/0424/2024042400995.pdf)确认 4 月 23 日 Tech Day。端云边系列/SDK 与模型发布是事实，公告给分工例和自报数字，但没有公开足以改变本项目既有路由机制/比较条件的接口、对照或负载说明；仅关闭准入，不采指标，也不移技术报告日期。此为定点，不外扫商汤。

## 代表性排除与修订检查

| 项目 | 可复核的判断 |
| --- | --- |
| `2404.13074`、`2404.13501`、`2404.14294`、`2404.14387` | 读各题摘：语义解析综合性、Agent memory、LLM inference、自我演进综述，组织现有工作但未提供需改变当前训练/运行/评估的特别机制或控制反例。 |
| `2404.13414`、`2404.13957`、`2404.13710` | 教学场景、角色扮演或 SVG 上的特定任务/比较；未给出足以普遍改变模型、工作流或评估盲区的受控设计。 |
| `2404.13050` FlowMind | §3–4 的「讲课」接 API 与工作流建议已有对应模式，新增对照集中在 NCEN-QA 和输入措辞；未核实际通用权限边界，不能从模型不直接读数据推出完整保密。 |
| `2404.13062` EasyACIM、`2404.13990` QCore | 标题含糊已读摘要：前者为通用 analog CIM layout，缺少与本项目模型执行接口或访问边界的直接联系；后者是流式传感的通用视觉/边缘校准，在所见材料未见 LLM/生成模型的直接入口。与 SmartMem 明确包含 Transformer/LLM 布局对照分开。 |
| `2404.13706`、`2402.11753v3`、`2404.13320` | 仅核身份、当日版本和防守边界；针对绕过或削弱防护的操作不采用，不保留步骤。ArtPrompt v3 核心评价正文没有需要本窗另办的安全修订。像素/latent 的研究不将破坏原防护的操作作为部署分支或系统推荐。 |
| `2404.10719v2` DPO vs PPO、`2312.01201v4` PAC Privacy、`2404.02148v2` Diffusion² | 精确前一版和本窗版重点对照：DPO/PPO 主比较和配置未见实质改变；PAC 核心比较/图注修订不新增实施保证；Diffusion² 图/文字澄清未改 score 构成或评估归因，均不重复计家族。 |
| `2403.09450v2` | 对照精确版防守风险警示和摘要/正文差别，未见修订改变核心结论；不复刻攻击或训练流程，不用于推断未测模型的风险。 |
| 癌症医学、植被测绘、物理仿真、传统控制预测等 | 项目范围外。代表：`2404.14019` 肿瘤分割及 Meta canopy height；不透过多模态／模型关键词绕回暂停的 AI for Science。 |

以上列表为供独审用的明确排除和边界样本，未声称全量排除表。Books 写入只有 Hyper-SD 段，经非书稿作者对实际文本和相邻段复核。
