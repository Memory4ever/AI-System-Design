# 2024-04-12 Daily 原始发现与筛选

目标窗：北京时间 2024-04-11 00:00 到下一日 00:00 前；检查 2026-12-03 11:19～11:33（UTC+08:00）。仅复用历史原件，不复用其他报告的候选、评分或验收。没有扫描 Weekly、当日日报、Catchup 或暂停入口。

## arXiv 公告边界

[官方 CS 原榜回放](https://web.archive.org/web/20240411061046id_/https://arxiv.org/list/cs/new)捕获的三组均标 `Thu, 11 Apr 24`；New 284 行（2404.06516–2404.07206）、Cross-lists 33 行（首 2404.05746、末 2404.07183）、Replacements 214 行（首 2103.09900、末 2404.06507），读到这一公告页末。原捕获 HTML sha256 `dbf408be4f8f15f6149834d5caf06c2002cb5774c3fb8c970af9827d85a6d313`。捕获时间是回放身份，公开日来自公告组标题；abs 提交史只用于定位精确版本，不等于公开时刻。Cross-list 标签也不单独证明首次公开；CoVoMix 的 eess 主分类同次发表见精确 v1 和当日身份一致，只算一个家族。

用分类字段和标题语义定位十二分类的主线：CL/LG 的语言建模、上下文、表示/优化与监督；AI/IR/MA 的代理状态、工具执行、问答与证据检索；CV/RO 的跨模态接口、生成、静态三维和闭环感知；DC/AR/PL/OS/PF 的推理关键路径、设备代价、批处理、并行与调度。复查同义类别和不含常见 LLM 词却有实质设计信号的题名。相关或含糊项读完整题摘并在需要时点读精确 v1；用 ID 跨分类合并，只检查主线修订实际受影响的正文。宽榜 531 行不是逐项筛选队列或有效命中数。

## 每日机构入口

机构只在目标日和模型、训练、推理、多模态、Agent 主题内使用中英日期变体查漏。未恢复日档的记录不能推出对应机构当日没有相关贡献。

| 来源 ID | 实际入口、边界与停止点 |
| --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)与[新闻 RSS](https://openai.com/news/rss.xml)目标日小窗；解析 `item/pubDate` 并转北京时间，四月前段最近条目 04-05 Klarna／04-14 OpenAI Japan。未见 04-11 候选技术正文。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)和[Alignment 筛选](https://www.anthropic.com/news?subjects=alignment)，定点主题/日期检索停在官方原件候选结果；现可见索引没有恢复 2024-04-11 的日级段，非零命中保证。 |
| SRC-GOOGLE-AI | [Google Research 四月档](https://research.google/blog/2024/04/)扫到月档末、[DeepMind News p9](https://deepmind.google/blog/page/9/)的四月段，核验唯一 04-11 [Patchscopes 官方文](https://research.google/blog/patchscopes-a-unifying-framework-for-inspecting-hidden-representations-of-language-models/)与 [原稿](https://arxiv.org/abs/2401.06102)。同窗的 arXiv Gemma v2 单列新评价。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)和[Blog p8](https://ai.meta.com/blog/?page=8)跨近日的公开档，止于临近条目；04-11 [OpenEQA](https://ai.meta.com/blog/openeqa-embodied-question-answering-robotics-ar-glasses/)定点下钻原件和作者仓，既有 04-10 Meta MTIA 不搬入本窗。 |
| SRC-QWEN | [Blog p8](https://qwenlm.github.io/blog/page/8/)夹在 04-02–04-16 的两个日期条目，官方域主题补查未见目标日独立技术正文。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[更新说明](https://api-docs.deepseek.com/updates/)和作者 [VL](https://github.com/deepseek-ai/DeepSeek-VL)/[V2](https://github.com/deepseek-ai/DeepSeek-V2#2-news)邻端 03-11／05-06。目标日日档未恢复。 |
| SRC-MOONSHOT | [Kimi 平台 Blog](https://platform.kimi.com/blog)、[官方组织](https://github.com/MoonshotAI)与 04-11 日期+模型/长上下文/Agent 补检。未得目标日技术档，第三方版本传闻不可用。 |
| SRC-TENCENT-HUNYUAN | 本轮暂停；未访问或镜像替代。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布档](https://docs.z.ai/release-notes/new-released)、[GLM](https://github.com/zai-org/GLM-4)／[CogView3](https://arxiv.org/abs/2403.05121)有限定位；可见条目无法恢复目标日技术档。 |
| SRC-BYTEDANCE-SEED | [研究](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)的[论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)读 `page_token` 0/20/40 后 `has_more=false`（实返 47/声明 52），[文章接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true) 0/20 后终止（实返 2/声明 31）。独立按 `PublishDate` 毫秒转北京时间，在这 49 条内无 04-11，差额不能当零。北京 04-09 Magic-Boost（1712592000000）、04-15 HQ-Edit（1713110400000）是目录日，不以其取代作者首次公开。 |
| SRC-BAIDU-ERNIE | [官方技术博客](https://ernie.baidu.com/blog/zh/)、[ERNIE 仓库](https://github.com/PaddlePaddle/ERNIE)、[季度公告](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2024-results)及日期/主题定点补查。无可恢复的本日技术档。 |
| SRC-XIAOMI-MIMO | [官方仓](https://github.com/XiaomiMiMo/MiMo)、[开篇技术报告](https://arxiv.org/abs/2505.07608)定点到 2025 年首发边界，本窗不适用。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent 技术博客](https://agent.minimax.io/docs/techblog)、[GitHub 作者组织](https://github.com/MiniMax-AI)、[04-17 abab6.5](https://www.minimax.io/news/abab65-series)邻期记录和目标日检索。日级技术档未恢复。 |

## 具名原件去重与版本

- OpenEQA 为 04-11 当日官方 benchmark 发布。Meta 的链接进入[项目页](https://open-eqa.github.io/)及[作者稿](https://open-eqa.github.io/assets/pdfs/paper.pdf)（25 页，所读文件 SHA-256 `88db22d1a8a575763e2f699f413e86ed84210f023e40719f25b26e3b4be8e8cc`）；[公开数据仓首提交](https://github.com/facebookresearch/open-eqa/commit/cf472c8a26b1ec7edf6e7cd867af9f5a25998532)原记录 `2024-04-11T15:36:02Z` 对应北京时间 04-11（不把它改名为博客发表精确时间）。[CVPR 论文](https://openaccess.thecvf.com/content/CVPR2024/html/Majumdar_OpenEQA_Embodied_Question_Answering_in_the_Era_of_Foundation_Models_CVPR_2024_paper.html)同作品并非新候选。本次按确切标题/作者复核具名 arXiv 线索，误标的论文不是 OpenEQA；未用后出会议条目重定日期。
- Patchscopes：Google 04-11 技术博客链接的论文为 [2401.06102](https://arxiv.org/abs/2401.06102)，2024 年 1 月已有；博客中的 hidden-state 转接、跨模型读出及纠错实例与原稿一致，不把同家族说明计成新机制。
- 重要修订由当日 Replacements 与 abs 提交史共同确定。仅在新实验口径、参数流程或对照内容影响处置时点对读相邻版：[DIA v1](https://arxiv.org/html/2210.16101v1)、[MiniLLM v3](https://arxiv.org/html/2306.08543v3)、[SALMON v1](https://arxiv.org/html/2310.05910v1)、[VMamba v1](https://arxiv.org/html/2401.10166v1)、[Gemma v1](https://arxiv.org/html/2403.08295v1)、[μ-Transfer v1](https://arxiv.org/html/2404.05728v1)。更新过的通用 arXiv 总页仅用于去重/版本定位，不拿晚版段落覆盖本日报精确稿。

## 代表性排除

| 条目 | 停止理由 |
| --- | --- |
| [2404.06675](https://arxiv.org/abs/2404.06675v1)、[2404.06750](https://arxiv.org/abs/2404.06750v1) | 跨层电力与 Agent 伦理主张有主题关系，完整题摘分别总结 Zeus/Perseus 旧工作与风险展望，未给合窗可采用的新机制或受控反证。 |
| [2404.06553](https://arxiv.org/abs/2404.06553v1)、[2404.07164](https://arxiv.org/html/2404.07164v1#S5) | 前者为一般 CiM 的 ADC 预算估算器，未见大模型设计/运行时对照；后者实测 UPMEM 的传统稀疏/密集特征训练任务与处理器/通信瓶颈，仅用所测模型做设备取舍，不足以推广目标主线的算子/并行判断。 |
| [2404.06714](https://arxiv.org/abs/2404.06714v1)、[2404.06760](https://arxiv.org/html/2404.06760v1#S4)、[2404.06948](https://arxiv.org/abs/2404.06948v1) | Llama 特征接入单一 VITS、潜扩散在两个既有对话设置的配方、SemEval 不确定性 ensemble。后两者看对应实验/摘要的因子：没有建立独立可迁移的控制、成本或系统失效边界；不因应用分数提高扩池。 |
| [2404.06679](https://arxiv.org/html/2404.06679v1#S5)、2404.06674 | 复核后排除。前者确实同时搜索更新、decay 和日程，但 §4–6 的局部视觉试训、迁移结论未隔离三轴增量，也不足以支撑在同计算/搜索成本下选这组自由度；保留试验事实，不把候选多或换视觉数据集算受控新证据。后者评估主轴依赖身份相似，未保留复现个体身份的技术材料；与后文 CoVoMix 所采的双流时间状态不是同一命题。 |
| [2404.07066](https://arxiv.org/html/2404.07066v1#S5)、[2404.07045](https://arxiv.org/abs/2404.07045v1)、[2404.06972](https://arxiv.org/abs/2404.06972v1) | 标签/任务不同会改层探针分数，稿中层深度和抽象难度没有独立操纵，不采用“哪一层已学会概念”；驾驶检测仿真、工业类别增量指标没有基础模型或本项目闭环接口的实质通用证据。 |
| 2404.06641、2404.06680、2404.06798、2404.07194；2404.06694、2404.06856、2404.06997、2404.07139 | 医学/化学领域应用不在开发主线；后四是攻击构造、可能用于漏洞探索的硬件 fuzzing、远程监控及隐私攻击侧研究，仅记排除信号，不采用/复述操作细节。此限定不否认独立防御证据；SafeGen/简化文本对照在日报只采防御侧。 |
| [2211.02736v4](https://arxiv.org/html/2211.02736v4)、[2401.13138v4](https://arxiv.org/html/2401.13138v4) | 前者防御性可达分析本次重排措辞，已有的墙色对照与 Fig.11 不变，不新增闭环条件；后者 Agent 标识/监控/记录已见相邻版，段落与引文边界变更未新加可核的运行时结果。 |
| [2311.07811v2](https://arxiv.org/html/2311.07811v2#S4)、[2312.10908v3](https://arxiv.org/html/2312.10908v3)、[2404.03384v2](https://arxiv.org/html/2404.03384v2)、[2404.04125v2](https://arxiv.org/html/2404.04125v2) | 句法 ICL 把原 v1 App. D 的 HANS 600 项提到正文，加按 entailment 汇总；原三类结果与同样本仍在，无新盲点。CLOVA/LongVLM/Zero-shot Frequency 的受影响表对照为命名、引文、列组织或描述，不新增实际评价。 |
| [2306.13812v3](https://arxiv.org/html/2306.13812v3)、[2310.02003v5](https://arxiv.org/html/2310.02003v5)、[2310.11230v4](https://arxiv.org/html/2310.11230v4)、[2312.10144v4](https://arxiv.org/html/2312.10144v4)、[2404.03729v2](https://arxiv.org/html/2404.03729v2)、[2404.04044v2](https://arxiv.org/html/2404.04044v2)、[2404.06474v2](https://arxiv.org/html/2404.06474v2)、[2404.06480v2](https://arxiv.org/html/2404.06480v2) | 比较影响原结论的精确相邻版正文或表/图。L2MAC 重述 agent 与流程并保结果表；JUICER 为描述；其余所核核心方法/实验协议及表没有实质变化。仅保本次修订去重，不重看早稿全部证据。另 2404.04125 不借晚版加入。 |

## 首批准入校准

独立复核者 root 对首批 RULER、CQIL、Superposition、GoEX、句级 groundedness、Infini、训练数据过滤、BRAVE 及 Graph-CoT/Revision Distance/工业类别增量/远程监控等边界项给出校准。按有效长度口径、非等价层依赖、独立文档可见性与端到端费用、受控事务与外部副作用、压缩状态非精确回读限制推进。Graph-CoT 只采显式图状态与固定图/纯文本检索对照；Revision Distance 定点补读后有限纳入（自动评分盲区+小样本偏好），不采真实编辑工时或通用用户效用；监控与工业窄域不进池。OpenEQA 的独立身份用作者发布和同日公开仓验证。本记录只承载发现与校准，最终验收见日报 §6。
