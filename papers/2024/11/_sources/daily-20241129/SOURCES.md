# 2024-11-29 Daily 来源记录

窗为北京时间 **2024-11-28**。本次在 2026-12-02 20:39–20:47 +08:00 检查历史入口。报告 §2 是各源的覆盖判定，§4 是正式采用的证据。未使用历史日报、Catchup 或 Weekly 反推候选。

## 公告身份与 arXiv 查询停点

- [留存响应](https://web.archive.org/web/20241129010043id_/https://arxiv.org/list/cs/new)，原始地址 `https://arxiv.org/list/cs/new`，HTTP 200；`Memento-Datetime: Fri, 29 Nov 2024 01:00:43 GMT`；页面 <h3> 对应 `Thursday, 28 November 2024`。原始 HTML SHA-256 `9834845fd89c9c93ec00c7e31a163da1fcee860d333d692e77afd97d2794c701`。归档时钟不是公告时钟。按 [历史可核的 arXiv 日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) 标出的星期三美东晚间批次，对应北京时间星期四 11/28；此为日期约束，不称个别条目的实际分钟，也不把翌日假期停发套到本窗。
- 原始列表页上限 2000，页首和页尾均标 722 行，分计 New 407、Cross 64、Replacement 251；三个小节分别全部显示，无后续分页。这是全 CS 的宽目录数，既不是待处理总量，也不是贡献/去重后家族数。查看已知正学科和主次分类标签，先以标题/主题术语划小池，含糊与可能有增量的材料才回该条完整摘要，补看相邻相关标题和精确 v1/v2 事件。停点为此页三个小节的相关主题，不扩到月目录或无关行。

| 窗内切片 | 查过的主题/标题线索 |
| --- | --- |
| `cs.CL` / `cs.LG` | Language model、long context / KV、transformer、attention、tokenization / token grouping、MoE、quantization、reasoning、local optimizer / distributed sign、训练/后训练、可迁移负结果。 |
| `cs.DC` / `cs.AR` / `cs.PL` / `cs.OS` / `cs.PF` | GPU / accelerator / kernel、matrix / vector pipeline、scheduling、serving、preemption / context switching、cache / swap、speculative decoding、parallel / collective、execution engine。 |
| `cs.AI` / `cs.IR` / `cs.MA` | Agent / tool-use、runtime、retrieval-augmented、evaluation、检索与记忆、视觉多步反馈、协作与规划；不泛扫信息检索或操作系统综述。 |
| `cs.CV` / `cs.RO` | Vision-language、multimodal、diffusion / motion、4D / view consistency、video QA / streaming、3D representation、world model、action / reward transfer。与语言和系统跨列时按 arXiv ID 与精确事件归并。 |

舞台相同而输出不同的边界材料，用目录里的条目而不是近似同名的检索摘要。正式候选在 New 段下均可定位至对应 v1；例如原档 FastSwitch 正文标题附近 9173–9197 行，MiniKV 4838–4860，SVIP 9634–9657，Distributed Sign Momentum 2148–2171，Dynamic Tokenization 10481–10505，MMDuet 3644–3668，CAT4D 11025–11051，Cross-modal 信息流 11164–11187。arXiv 元数据 v1 的提交日期或精确 HTML 页头不拿来代替公开列表日期。SVIP 原文是交大与 Tencent AI Lab 合著，实验与机制使用独立公开的模型和框架，没有混元模型依赖；未把集团单位名当混元同族，也未调用混元入口。

## 一手入口的日期边界

- OpenAI RSS 同一有序段：11/21 Research → 12/04，候选日没有 feed 项。Qwen 的同段：11/15 Qwen2.5-Turbo → 11/28 QwQ-32B-Preview → 12/25 QVQ；QwQ RSS 原字段 `Thu, 28 Nov 2024 00:00:03 +0800`。Hugging Face [官方仓库版本记录](https://huggingface.co/Qwen/QwQ-32B-Preview/commits/main) 上，权重上传 `d233ae7673ea6b1ebbebcc01f354065142d46990` 记为 `2024-11-27T16:21:34Z`，创建卡 `fbc0ca8f1e38c503b659e72643d564b89f4c671e` 记为 `2024-11-27T16:40:41Z`，都换算到北京时间 11/28；提交字段不等于发布时刻。卡列 32.5B causal、64 层、40Q/8KV、32,768 context、基础模型标为 Qwen2.5-32B-Instruct，只说 pretraining/post-training；训练目标、计算预算和充分控制的 benchmark 细节没有写。
- Anthropic Research/News 补得原站同期 [Research](https://web.archive.org/web/20241201172924id_/https://www.anthropic.com/research) 和 [News](https://web.archive.org/web/20241129235416id_/https://www.anthropic.com/news) 原件，最新日期分别为 11-19、11-26 16:00Z。Meta 官方检索 `page=11` 可见 11/20、12/09–12，[官方 Blog 12-02 原站存档](https://web.archive.org/web/20241202065153id_/https://ai.meta.com/blog/)最晚 11-22；不把网页抓取时间当题材发表日。Google Research / DeepMind 用 `November 27/28, 2024` + 模型/训练/多模态/推理和 CAT4D 定点定位；两者本窗全部相关论文目录仍未恢复。
- DeepSeek 的官方 Research & News、API updates 与域限找模型原始公告，已见 11/20 R1-Lite，未定位本窗研究历史段。Moonshot API changelog 可核 11/04 后下一项为 12/02；组织页可定位公开仓库，不能替 Research Blog 的历史截面。
- Z.ai 原公告 [Agent OpenDay](https://www.zhipuai.cn/zh/news/68) 页面结构化字段 `2024-11-28T07:38:03.621Z` 属于本窗；[12/30 官方回顾](https://www.zhipuai.cn/zh/news/76) 把 GLM-OS/活动放在 11/29，日期按各原件分别记录。原公告是内测、接入和演示；同一 AutoGLM 技术家族已可由 [2411.00820v1](https://arxiv.org/html/2411.00820v1) 识别，本窗未见独立新机制或控制实验，不重列早稿。Research/Release 的历史索引缺段仍独立保留。
- Seed 以官网 US 2024 年份筛选结果检查 Publications/Blog。论文 `0→20` 页中 `2024-11-25 16:00Z`（DiG 目录字段）至 `2024-12-02 16:00Z`（FullStack Bench 目录字段）连续跨窗；博客第一页实际有两条相隔 10/10–12/11 的记录，第二页空且 `has_more=false`，年度总数元数据与实际返回行数不作为本窗计数。按 2024 年目录已读日期止步；arXiv 原档另见可直接核验的 CMU/ByteDance 合作论文 2411.17866v1，不因未列年度检索而排除。
- ERNIE 查看新版研究入口、官方仓库和百度原生文档的 [2024 年 11 月](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年11月) 小节及 [静态原档](https://bce.bdstatic.com/p3m/ai-doc/online/WENXINWORKSHOP/ai-doc/WENXINWORKSHOP/page-data/Dlfmc9dxj/page-data.json)。11-28 行是利用推理结果集发起 SFT、KTO/SImPO/RLHF 的数据配比配置、部分模型的 checkpoint 参数及 SDK/TPM 变更；Lite/Speed-8K 模型本身注明 11-21。四行证明平台表面可用性，不证明内部新调度、训练血缘或 checkpoint 策略。MiMo 首代公开在 2025。MiniMax 当前目录、Hailuo 回溯与 11/28 准确日期补检，只确认服务条款扩范围，未发现能代替技术档的同期原件。

## 代表性排除、修订与暂停

| 类型 | 一手定位 | 处理理由 |
| --- | --- | --- |
| 仅发布 | [QwQ-32B-Preview](https://qwenlm.github.io/blog/qwq-32b-preview/) | 可核模型/权重及局限，不披露形成机制；作者表和示例不识别归因或同计算预算，不入候选、无 Books。 |
| 同族发布 | [Agent OpenDay 原公告](https://www.zhipuai.cn/zh/news/68) | 11/28 公告与 11/29 活动回顾分开，前者未给新技术证据；未倒挂已公开论文。 |
| 原列表 Replacement | [XGrammar v1](https://arxiv.org/html/2411.15100v1) → [v2](https://arxiv.org/html/2411.15100v2) | 原始 11/25 公告的 New 条目有 v1；本窗第 654 条是 v2。比较关键正文、方法结构和实验，掩码分组、persistent stack、与引擎并行和主要效果均为 v1 已有；未发现新正确性条件或能改设计的本次修订。 |
| 原列表 Replacement | [Low-Bit Quantization Favors Undertrained LLMs v1](https://arxiv.org/html/2411.17691v1) → [v2](https://arxiv.org/html/2411.17691v2) | 11/27 公告已见 v1，本窗第 678 条是 v2；关键正文与拟议 QiD 条件对应，新版修正正文表引用，不重复采用旧实验或把 100T 外推当实测。 |
| 原列表 Replacement | [Bounded-Cache Transformer v1](https://arxiv.org/html/2411.15785v1) → [v2](https://arxiv.org/html/2411.15785v2) | 11/26 公告已见 v1，本窗第 659 条是 v2；对照方法和实验段，新增 RNN/Transformer/BCT 对照示意与固定槽写入解释，核心写规则、1B/2048 的证据和未经外部覆盖的 BLEU 主张没有改变。 |
| overlap 信号 | [ADAPTOR v1](https://arxiv.org/html/2411.18148v1) / [FAMOUS](https://arxiv.org/abs/2409.14023) | arXiv 管理注记文本重合，不等撤回或同稿。FAMOUS 是早先 attention 核；ADAPTOR 延至完整 encoder/decoder 的稠密矩阵路径，其 FPGA 配置与局部模型实现有别，但题摘与局部比较未提供本项目可采用的通用执行计划/部署边界，不将文本重合本身当否决依据。 |
| 有关但不足以采用 | [JPPO](https://arxiv.org/abs/2411.18010v1)、[TemplateMath](https://arxiv.org/abs/2411.18104v1)、[FAUN-Eval](https://arxiv.org/html/2411.18019v1) | JPPO 聚焦无线 LLM 服务的链路/功率和提示联合配置，不改变一般 serving execution 或 SLO 的可适用判断；TemplateMath 合成模板和代码答案增加题量，但摘要不足以区分真实数学迁移与同模板再采样；FAUN-Eval 分列问答、定位、编辑，主要是固定任务集措辞/定位/补丁相似度而非运行真实性，没有对阶段失败向实际修复传导给出可采用证据。 |
| 有关但不足以采用 | [Omegance](https://arxiv.org/html/2411.17769v1)、[FAM Diffusion](https://arxiv.org/html/2411.18552v1)、[From memorization to generalization](https://arxiv.org/html/2411.17807v1) | Omegance 在既有去噪的残差尺度提供细节旋钮，定点对比未给独立可转移的控制/总成本边界；FAM 的高分辨率调制支持 SDXL 具体配方，低分辨率转换指标可漏掉所主张的高频细节，未采用通用 resolution/延迟结论。理论稿对特定 Gaussian/可解析 score 模型下的距离定义和 phase transition 提供证据，但未据此改变大模型的训练数据或隐私验收条件。 |
| 防御/安全 | [检测器可靠性](https://arxiv.org/abs/2411.18216v1)、[信息冲突后门防御](https://arxiv.org/abs/2411.18280v1) | 仅核防御主张。生成检测器的受限实验不支持泛化检测保证；后门防御方案依赖额外冲突证据或模型合并，摘要中的局部防御收益不足以推服务级安全或未测试威胁覆盖，未转录操作或攻击样本。 |
| 非采用的安全入口 | 原档 2411.18000、2411.18143、2411.18275、2410.05295、2410.09804、2410.23558；2411.18015 仅有普通 issue 复现框架线索 | 以题名/安全信号区分一般软件质量、攻击和生成测试工作；不延展到漏洞复现、攻防策略复刻或绕过手段；有关材料不作正面证据。普通 issue 框架缺失能改变执行正确性的对照，不记为独立 Agent 机制。 |
| 明确范围外 | [Rapid Distributed Fine-tuning of a Segmentation Model Onboard Satellites](https://arxiv.org/search/?query=Rapid+Distributed+Fine-tuning+of+a+Segmentation+Model+Onboard+Satellites&searchtype=all)（原公告），医学影像与科学领域任务标题 | 专用卫星分割及医学/科学应用不自动建立训练平台主线的贡献；只做题名筛选，不扩扫。 |

用户指定混元和 OpenReview 单项未恢复。未按可能的主题/标题查找暂停材料；不因其他独立作者稿来自本窗而扩大暂停。以上只记录实际做过的主题筛选与定点判断，未检查宽目录的所有其他学科或每个版本。
