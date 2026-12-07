# 2024-07-23 Daily：来源与筛选记录

北京时间证据窗：`2024-07-22 ～ 2024-07-22`。手工补跑，2026-12-03（UTC+08:00）；不复用其他日报判断或旧 Weekly，不检查每周分组。检查按 [来源清单](../../../../../docs/RESEARCH_SOURCES.md) 和 [研究合同](../../../../../docs/RESEARCH_CONTRACT.md) 的主题切片止步。

## arXiv 原件与日期

- [Wayback 的官方 arXiv `cs/new` 原件](https://web.archive.org/web/20240722013504id_/https://arxiv.org/list/cs/new)，捕获时间 `20240722013504` UTC，CDX digest `N3K3GTA2ZTXDAEXY7UXXGNHQQC5LQCFL`。页面抬头 `Monday, 22 July 2024`，原始列表的 New `316/316`、Cross `44/44`、Replacement `272/272`，三个分节均读至列表末。以上是原始分节条数，不是已审、项目候选或去重贡献数。分节里的 ID 以对应 PDF/HTML/提交记录核对版本，不把跨列或旧修订再计为新论文。
- [官方公告日程](https://info.arxiv.org/help/availability.html)：星期日纽约夏令时 20:00 为周一榜，对应北京时间星期一 08:00；捕获原字段 `2024-07-22 01:35:04 UTC` 同样落在该北京时间自然日。采集时间不当作论文精确发布时刻，提交时间不是公开日。
- 在三个原始分节中，对 `cs.CL/LG/DC/AI` 用 language/foundation model、alignment/reward、long context/recurrent state、expert serving、quantization、optimization/robustness 等主题；对 `cs.CV/RO/AR/PL/OS/PF/IR/MA` 补查 multimodal/generative、robot/world model、tile/kernel/memory/isolation、RAG/tool/agent/benchmark，并浏览相关分类的标题补掉不含直白术语的名字。按原始 arXiv ID 合并，再读完整相关题摘。Replacement 先看具体修订、纠错、安全与反证信号；只为具体信号核版本边界。没有把 632 行变成逐条处理队列。

## 机构首查和现场边界

| 来源 | 实际入口、时间条件与停止点 |
| --- | --- |
| OpenAI | [官方 RSS](https://openai.com/news/rss.xml) 按 PubDate 转北京时间筛 07-22，邻近可见 07-18 GPT-4o mini 与 07-24 Rule-Based Rewards，未见本窗相关研究正文。 |
| Anthropic | [Research](https://www.anthropic.com/research) 与主题定日检索；[Circuits Updates](https://www.anthropic.com/research/circuits-updates-july-2024) 是 07-31，不因标题只指月份而算 07-22。 |
| Google Research / DeepMind | [July 2024 Google Research Blog](https://research.google/blog/2024/07/) 回到 07-22 的 [NeuralGCM](https://research.google/blog/fast-accurate-climate-modeling-with-neuralgcm/)；天气/气候建模属于已暂停的 AI for Science。[DeepMind ICML 前瞻](https://deepmind.google/blog/google-deepmind-at-icml-2024/) 是当地 07-19；没有把会期改写为作者工作首次公开日期。 |
| Meta / FAIR | [官方 Publications 搜索切片](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=14) 的 07-22 两条按标题追到 [The Llama 3 Herd of Models](https://ai.meta.com/research/publications/the-llama-3-herd-of-models/) 和 [CyberSecEval 3](https://ai.meta.com/research/publications/cyberseceval-3-advancing-the-evaluation-of-cybersecurity-risks-and-capabilities-in-large-language-models/)；两个文章详情均标 07-23，[作者的发布公告](https://about.fb.com/news/2024/07/open-source-ai-is-the-path-forward/)同日。目录日期冲突不能把对应事件前移；Llama 报告 [arXiv](https://arxiv.org/abs/2407.21783v1) 更晚，也不能倒推报告窗口。 |
| Qwen | [官方博客 Feed](https://qwenlm.github.io/blog/index.xml) 按提供的 PubDate 查询本日，未见相关正文。 |
| DeepSeek | [官方更新日志](https://api-docs.deepseek.com/updates/) 当月夹在 06-28 和 07-24/25；[作者 GitHub](https://github.com/deepseek-ai) 用本窗/模型主题检索，未见当日相关正文。 |
| Moonshot/Kimi | [平台日志](https://platform.kimi.com/blog/posts/changelog) 与 [MoonshotAI](https://github.com/MoonshotAI) 的本日/模型主题切片；现存官方索引不是 2024 全量日志。 |
| Hunyuan | 用户暂停整个来源及不可分割事件；未访问。 |
| Z.ai | [官方 Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)和 [THUDM owner](https://github.com/THUDM)，限定本日/GLM 切片；未以当前索引的结果证明旧目录完整。 |
| ByteDance Seed | [官方目录](https://seed.bytedance.com/en/public_papers)，`get_article_list_v2` 的 `publish_year=2024`；US/CN 各读论文 0/20/40，技术博客 US 0/20、CN 0/20/40 到 `has_more=false`，按原字段缩到北京时间本日。US 论文原样 19/18/10 共 47 条、报称 52，CN 论文页空，技术博客首批两条但不含目标时段；不足作完整覆盖。 |
| Baidu ERNIE | [官方更新记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)与 [作者仓库](https://github.com/PaddlePaddle/ERNIE)的本日/文心模型机制定点；服务活动不当作技术正文。 |
| Xiaomi MiMo | 目标时间早于 [MiMo 首个公开推理家族](https://mimo.xiaomi.com/)；不适用。 |
| MiniMax | [英文技术博客](https://www.minimax.io/blog)、[中文技术博客](https://www.minimaxi.com/blog)、[作者仓库](https://github.com/MiniMax-AI) 的本日/模型切片；当前博客及 Agent Tech Blog 不是 2024 的完备归档。 |
| ICML/PMLR | 触发点只核 [ICML 2024 PMLR v235](https://proceedings.mlr.press/v235/) 的原始日期：会期 07-21～27，但卷首写 `Published ... on 08 July 2024`。不另开 07-22 全会议池。LazyLLM 的作者页把技术文稿与 ICML workshop 联系，故只定点核 `gGZD1dsJqZ`（不是用户暂停的 `FDruZlKWUb`）。 |
| Stability AI | [Stable Audio Open 技术论文公告](https://stability.ai/news-updates/stable-audio-open-research-paper) 标明 07-22，说明论文跟在 6 月开放模型之后，是同家族不同事件。 |

## 首批筛选与复核入口

原件题摘的关键分歧分别是：低于门槛的论述不能因名字相关混入；证据是否够强则留到审阅。首批由 `/root` 独立校准：LazyLLM、Missile、Longhorn、JumpReLU、Catastrophic Goodhart、FANTASE 有可审设计差额；继续核首日或证据，不提前移入 Books。Grayskull 需要能拆开 SRAM 放置与选择的对照；硬件局部实现不单独批准普遍收益。NeuralGCM 按暂停排除，Meta 和 ICML 依具体原文日期处置。其余同理由影射到最小主题切片，不逐个关闭宽榜行。

最终精确版本、日期、准入和证据以[日报 §3–4](../../23/README.md#3-候选与判断)为准。23 个候选家族含新正文 19 个、Replacement 重要修订 4 个；按家族去重，Stability 作者公告与其 arXiv 正文只计一项。用当前 abs 的作者说明与版本记录轻核异常，引用仍绑定日榜精确版本；后续重要变化不倒灌。下列为做过题摘/信号复查的边界样本，并非全榜清单：

| 样本 | 本日处置与理由 |
| --- | --- |
| [2407.14057v1 LazyLLM](https://arxiv.org/html/2407.14057v1) | §3.2 区分已建深层 KV 与可从上一层隐藏状态恢复的跳过项；§4/§5 的 A100、LongBench、同 checkpoint 两模型比较与动态恢复是真差额。因精确 workshop 正文的公共日期无法核实，隔离日期，不纳入候选或 Ch43。Apple 列出的 workshop 会期晚于 arXiv，不等于先前没有公开稿。 |
| [2407.14503v1 Catastrophic Goodhart](https://arxiv.org/html/2407.14503v1) | 作者 05-15 已写出重尾误差/任意小 KL 条件下的反例和有限轻尾观察；07-22 的 §§4–6 只详化两个奖励模型在选定参考分布上的有限代理回报审计。不能从代理尾部推误差尾部，也不为新版格式重计 theorem。 |
| [2407.14435v1 JumpReLU](https://arxiv.org/html/2407.14435v1) | [同家族作者正文链接帖](https://www.lesswrong.com/posts/wZqqQysfLrt2CFx4T/jumprelu-saes-early-access-to-gemma-2-saes)原始公开字段 `2024-07-19T16:10:54.664Z`，与同帖链接的 Google 托管论文、讨论 §4 的同期评论吻合。证据日为北京时间 07-20，不把 07-22 arXiv 公告当首公开。后来的上传对象有修订，当前 arXiv v2/v3 提示 Appendix J 伪代码勘误；不把该伪代码作为机制证据。 |
| [2407.13885v1 Grayskull SRAM](https://arxiv.org/abs/2407.13885v1) | 明确比较单片 SRAM fusion 与 CPU/专用 softmax，没有控制 token selection 或 GPU 同等精度服务条件；仍为二次复杂度，当前只支持已知 memory locality 的单硬件实例。 |
| [2407.13943v1 Werewolf Arena](https://arxiv.org/html/2407.13943v1) | 有竞价发言规则，但主要报告两家模型在一种游戏的竞技策略对比，论文没有从环境更改分离可泛化的规划能力，也没有证明不同发言机会下的比较公平性。 |
| [2407.14008v1 Mamba IOI](https://arxiv.org/html/2407.14008v1) | 特定模型一项闭合任务中把已有定位技术搬到 recurrent 槽位；单层位置/读出结果不足以修改项目通用状态、干预准入或评价判据。和新增已知对照电路的 InterpBench 区分。 |
| [2407.14177v1 EVLM](https://arxiv.org/abs/2407.14177v1) | 以 Flamingo 式 cross-attention 与多层 ViT 特征、MoE 组合的模型，在有限任务展示竞争分；题摘未给独立的新模型/状态约束，不能用组件名称入选。 |
| [2407.14331v1 FaaS Is Not Enough](https://arxiv.org/abs/2407.14331v1) | 群组调用/数据局部性是真分布式系统增量，但验证的是泛用 CPU burst-parallel、TeraSort/PageRank；没有 AI 运行时新增需求，未以类比重新归入。与有模型和图拓扑工作负载对照的 TorchGT 区分。 |
| [2407.14364v1 Music Replication](https://arxiv.org/html/2407.14364v1) | 人工混入受控精确重复的相似度检测实验，不能给出真实生成器记忆发生率；源稿未证明改变生成训练或评价准入的长期门槛。 |
| [2407.14439v1 文档视觉 token 压缩](https://arxiv.org/html/2407.14439v1) | 局部 patch 相关性和 CLS 采样是变化；同一 DocOwl 裁块路径下近似保分，未独立揭示现有质量门或通用表示压缩选择的新边界。 |
| [2407.14506v1 图表理解预训练](https://arxiv.org/html/2407.14506v1) | 使用结构化标注、数据表示替换和二阶段输出，增量落在特定图表任务；不将科学图表场景跑成 AI for Science，也不把该配方作基础模型一般证据。 |
| [2012.09852v3 SpAtten](https://arxiv.org/html/2012.09852v3) | 精确 v2→v3 差分增加代码链接并说明长序列二次注意力成本，未补替换模块、正确性或新实验；不当作新论文。 |
| [2405.17398v3 Vista](https://arxiv.org/html/2405.17398v3) | 与 v2 去除参考编号偏移后对照，世界模型主线相关；修改比较段文字/引用，未找到新增机制、对照或版本特定限制。 |
| [2402.08070v2](https://arxiv.org/abs/2402.08070v2) | 档案及当前元数据是他人文本重叠说明，无新机制，不把它误叫撤回。 |
| [2407.00741v4 → 当前 v6](https://arxiv.org/abs/2407.00741) | 当榜 v4 有文本重叠标记，当前官方 v6 明确因实验和方法需重新设计而撤回。整家族不采、不评分、不写书；不是访问缺口。 |
| [2407.13796v1](https://arxiv.org/abs/2407.13796v1)、[2407.14206v1](https://arxiv.org/abs/2407.14206v1)、[2310.08419v4](https://arxiv.org/abs/2310.08419v4)、[2406.08754v2](https://arxiv.org/abs/2406.08754v2)、[2407.11282v3](https://arxiv.org/abs/2407.11282v3) | 按安全或修订信号只复查公开身份、当版作者说明与防御性有效边界。不纳入操作性规避/攻击方法；不把单模型胁迫、检测代理或不明确的版本号当作安全保证、部署建议或本窗可采用增量。`2407.11969v2` 仅保留明确新增已部署模型与评价覆盖边界。 |

本日报所归属的书稿差量仅 `MODEL-LONG-CONTEXT`（Longhorn 近端更新与对角化）。早先为 JumpReLU 形成的技术段落不归本日报，按真实日期移交；未改 Ch31、Ch43 或 Ch63。本记录不代替独立 POST。
