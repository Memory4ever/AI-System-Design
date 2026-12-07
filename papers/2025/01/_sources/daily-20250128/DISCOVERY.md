# 2025-01-28 Daily：发现记录

- 北京时间窗口仅 `2025-01-27`（UTC `[2025-01-26 16:00, 2025-01-27 16:00)`）；首次检查于 `2026-12-02 12:33 +0800`。不回查 Weekly；AI for Science 暂缓。
- 用户明确排除 `SRC-TENCENT-HUNYUAN` 整源/团队及 Google/OpenReview `FDruZlKWUb` 整个材料家族：未查入口，不重试、不以镜像或关联版本替代。其余 Google 主线仍在范围。

## 原始日期依据

| 来源 | 原件、窗口依据及当前停点 |
| --- | --- |
| SRC-ARXIV | [官方 cs/new 原始存档](https://web.archive.org/web/20250127115059id_/https://arxiv.org/list/cs/new) `20250127115059`，HTML 标题 `Monday, 27 January 2025`；`New 372/372`、`Cross 61/61`、`Replacement 208/208`，HTML 1,911,711 bytes、SHA256 `2b667f78ddc080b7561ccc66a554f2e748ea00fe24f77195ae5eed76facd58b8`；到原页尾。`641` 是宽榜三段原始条目数，不是筛选或候选数。按 [当时的官方日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，Monday 日榜正常为前一美国周日 20:00 EST 公告，折算北京时间周一 09:00；不推定个人提交时间。完成窄主题和边界补检，版本与差分见下，不逐篇关闭全榜。 |
| SRC-QWEN | [原始发布 Blog](https://qwenlm.github.io/blog/qwen2.5-1m/) 页面及 HTML JSON-LD `datePublished`/`dateModified` 都为 `2025-01-27T00:00:03+08:00`；当页直链技术报告、7B/14B 权重与推理分支。相邻 [Blog 第 4 页](https://qwenlm.github.io/page/4/) 的 1/26 VL、1/28 Max 属不同家族和窗口。`2501.15383v1` 不在本日原榜，不以其提交时间置入当窗；作者首先发布的同核心技术材料按 Blog 的日期。 |
| SRC-DEEPSEEK | [Janus 原项目](https://github.com/deepseek-ai/Janus#news) 将 Janus-Pro 发布列为 `2025.01.27`，[1B 的 pinned card](https://huggingface.co/deepseek-ai/Janus-Pro-1B/blob/8da01dfc86587b12bd1d931104ee0860ef841e3f/README.md)（`11:54:05Z`）及 [7B pinned 权重树](https://huggingface.co/deepseek-ai/Janus-Pro-7B/tree/55acc6ec2ea14aeac1a900fa6727b338cd99757c)（`11:55:35Z`）均在 1/27 北京窗内。GitHub [技术报告 PDF 首提交](https://github.com/deepseek-ai/Janus/commit/a42ad6dab3e4515c4cf57487498fefb399b541e8) `2025-01-28T00:43:10+08:00`，不把本窗权重发布与该 PDF 或更后的 arXiv 事件混写；也不并入 R1。 |

## 窄主题与判定

从原榜三个区段读取条目题名、主/交叉类、主题词与必要摘要。固定分类为 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA`，按 ID 合并。同义主题组是语言模型/Transformer/基础模型，训练/偏好/量化，serve/scheduling/prefill/KV/parallel/kernel，高效 attention/模型状态，Agent 协作/记忆/RAG，视觉语言/生成/环境预测。宽词 `agent`、`attention` 仅用于定位；标题查漏补检不把传统视觉或单领域应用转为逐篇队列。题名查询返回 New 97、Cross 6、Replacement 49 条词面候选，不等同完整初筛或合格候选；另外具名补检 `cs.NI` 的 `.14205`。分层筛选经主线术语、主题题名查漏，再读可能有增量的完整摘要。同日日期与替换事件分开处理，实际保留结果见正文。

独立首批校准：`/root` 对 Qwen、DLPM、DeepFlow、OSTQuant、Zep、ZETA、HERMES 的原始题摘/核心切片和代表性范围排除完成准入校准；后续的首公开改判及新拟入选仍需独立核验。Janus-Pro 同日卡片的新权重有证，理解/生成分开视觉编码、共享 transformer 是前代 [Janus](https://arxiv.org/abs/2410.13848v1) 的原机制；同日 card 的两种尺寸不足以证明训练路线变化或贡献归因。等后续报告家族的真实归属日单独处理，不引用次日正文倒推本窗披露。

| 材料 | 停点与处置 |
| --- | --- |
| [Zep v1](https://arxiv.org/abs/2501.13956v1) | 独立恢复 [原 Ghost 作者页 01-22 快照](https://web.archive.org/web/20250122135332id_/https://blog.getzep.com/zep-a-temporal-knowledge-graph-architecture-for-agent-memory/)，HTML `datePublished=2025-01-22T04:28:40.000Z` 直链 [同日存档的作者 PDF](https://web.archive.org/web/20250122135116id_/https://blog.getzep.com/content/files/2025/01/ZEP__USING_KNOWLEDGE_GRAPHS_TO_POWER_LLM_AGENT_MEMORY_2025011700.pdf)，非后来改指 arXiv 的现代迁移页。作者相同，双时间、图更新、DMR 与 LongMemEval 核心相同。因此 01-27 v1 登榜不是首次公开，原材料归北京时间 01-22（日报 01-23），不在本日评分或入书。 |
| [HERMES v1](https://arxiv.org/abs/2501.14729v1) | 原榜 New。[项目后记](https://github.com/LMD0311/HERMES#-news) 称 01-24，实际 [01-24 10:09 +0800 初版 README](https://github.com/LMD0311/HERMES/blob/f4ff71b6a306812e845eb490c665f3b0c2c0e6a2/README.md) 只有摘要、示例与无效正文 `xxx`；[01-27 10:32 +0800 更新](https://github.com/LMD0311/HERMES/commit/21a5da8594022c72ca52b2440327025a3a2aa9e6) 才放入 arXiv 链接。后记只链该 arXiv；当前可核的正文日期为 01-27，不把早期 demo 视为论文事件。 |
| [ZETA v1](https://arxiv.org/abs/2501.14577v1)、[OSTQuant v1](https://arxiv.org/abs/2501.13987v1) | 具名论坛/API 遇 403 后，独立复核者恢复 [ZETA exact 论坛快照](https://web.archive.org/web/20250407122428id_/https://openreview.net/forum?id=j9VVzueEbG) 与 [OSTQuant exact 论坛快照](https://web.archive.org/web/20250508023933id_/https://openreview.net/forum?id=rAcgDBdKnP)，同题同核心且均明示 `Visible to everyone since 04 Oct 2024` 及 `readers:[everyone]`，原始 `odate=1728008565725`。正式 `published` 两条均 2025-01-22（原始 `pdate=1737562621103`、`1737562210252`），不误写成最早公开或实际 UTC 时刻。1/27 arXiv New 不是两家族的首公开；ZETA 早附件可见，未复原全部匿名版本字节，不对逐字差异作推论，未定位实际本窗新增命题，均不入日报候选。 |
| [Chat3GPP](https://arxiv.org/abs/2501.13954v1)、[SMMR](https://arxiv.org/abs/2501.13951v1)、[Fanar](https://arxiv.org/abs/2501.13944v1) | 完整题摘后的代表性排除：分别为领域定制 RAG 和电信指标；精神健康例上的熟悉分层专家合成；非等参不同基座的阿英部署、常用 RAG/路由组合，没有足以隔离的通用设计增量。 |
| [TFG-Flow](https://arxiv.org/abs/2501.14216v1) | 作者摘要定义的离散/连续指导及全部实证是暂缓的分子设计场景；不借多模态词重新引入 AI for Science，不读操作细节。 |
| [GraphRAG under Fire](https://arxiv.org/abs/2501.14050v1)、[Scientific-language safety evaluation](https://arxiv.org/abs/2501.14073v1)、[LibraChem](https://arxiv.org/abs/2501.13952v1) | 前两项只追读防御结论及界限。前者 §6 表 7/图 8–9 表明受测表层防御并不稳定，但没有独立可信来源/图证验真实验以形成新的防御选型；多次读取同一派生图不是独立证据。后者 §6/§9 是特定领域、模型和窄协议的防护探针，没有可独立采用的新控制。两者不提取攻击构造、提示或复现；后者之后的 LibraChem 是暂缓领域与受限双用途内容，未使用其数据/操作材料。 |

第二批已独立准入校准并完成作者标准审阅：本日 New 段 `2501.14082`（激活接口）、`2501.14315`（STM）、`2501.14204`（DyRate）、`2501.14723`（CodeMonkeys）、`2501.14492`（RealCritic）、`2501.13941`（GaussMark）。精确 v1 方法和对照见[工作稿 §4](../../28/README.md#4-证据与知识整合)；源/日期和证据仍待日级独立终审。CodeMonkeys 作者站旧日期有冲突：[作者站新增 blog 的实际提交](https://github.com/ScalingIntelligence/scalingintelligence.github.io/commit/1b769d2e6152d1289e17d1f243683ff6e823810d) 是 `2025-01-28 11:17:02 -08:00`，不存在由后来的页面旧日期自动否定本日原榜的依据。

另核 [RadiK `2501.14336`](https://arxiv.org/abs/2501.14336v1)，精确同作者同核心已有 [ACM ICS 出版](https://doi.org/10.1145/3650200.3656596) 2024-06-03 和[早期 artifact](https://zenodo.org/records/10996585)，非本日家族首公开。`2501.14119` 摘要泛述分层 embedding 与动态分配，未给出可判的运行时接口；`2501.14224` 为愿景议题列表；`2501.14225` 为已知 KTO 在局部社交推理游戏生成偏好，尚未在摘要显示新的优化机制；`2501.14276` 为单个 VLM connector 按全图相关性加权，缺少新的分辨率/计算决策边界。均不把相关主题自动记候选。

## 续跑闭合

第三批新材料：在本窗原榜 New 中保留 `.14002`、`.14195`、`.14275`、`.14300`、`.14713` 五个家族，精确 v1 的问题、方法、边界和对照写入 [§4](../../28/README.md#4-证据与知识整合)；按实际增量关闭其余具名线索：

- [AdEval v1](https://arxiv.org/html/2501.13983v1)：§3.6 用单一参考模型目标准确率对合成题做难度对齐，§4 的重复生成和 PPL 不提供独立的等构念、已知污染干预对照；因此没有支持“解耦污染变化与目标难度”的独立证据，不将生成重写本身当新长期机制。
- [Mobile edge v1](https://arxiv.org/html/2501.14205v1)：`cs.NI` 题名具名补检，§III–VI 用模型驻留、请求卸载、推理与质量代价的参数化模拟；没有可比的真实模型状态交换/运行时行为，不从模拟 actor-critic 或边域场景换名推出新 serving 机制。
- [MASTER v1](https://arxiv.org/html/2501.14304v1)：§3、§5.2–5.3 的局部 UCT 变体结果在 MBPP 不变；主要 LATS 计费不是等预算，缺少独立标定 LLM 分数/置信度为可靠价值的对照，不让自评代替客观回传或以榜分证明通用规划性。

替换段只定位窄主题下九个具名疑似差分。读确切 arXiv 提交记录定位本榜对应 vN，提取两版本的题摘、方法/结果段落、表格与图注定位变化，定点读修订前后涉及结论的正文（不把机械差分当证明）。

| 当窗 Replacement | 差额及处置 |
| --- | --- |
| [2406.14197 v2](https://arxiv.org/html/2406.14197v2) vs v1 | 定理 4.5 修正无界精度前提，与原理想构造与证明对齐，影响可采用边界；入候选，不重复评分。 |
| [2411.12692 v2](https://arxiv.org/html/2411.12692v2) vs v1 | §IV-A/图 2 改正统计对象和分布主张，表 I–III 不变；入候选，不重复评分。 |
| [2410.10989 v3](https://arxiv.org/html/2410.10989v3) vs v2、[2412.06394 v4](https://arxiv.org/html/2412.06394v4) vs v3 | Liger 相关段新增 CI 资助致谢，未披露新的 kernel/测量差额；GameArena 的题摘、实质段、评价方法和长段列表未发现新结论，不将具体 v4 编号当新事件。 |
| [2412.14809 v3](https://arxiv.org/html/2412.14809v3) vs v2、[2501.11747 v2](https://arxiv.org/html/2501.11747v2) vs v1 | ResoFilter 合并表并将原有大模型迁移结果前移，摘要不变，v2 已有该实验及可重复性数据；v3 重述描述性平均，不新增长期机制。UtiliMax §6.2 补充 compute-constrained 与 data-constrained 的解读差别；原 v1 已检两域、相同图表，不误读为新增实验或新的混配算法。 |
| [2501.06252 v3](https://arxiv.org/html/2501.06252v3) vs v2、[2501.06605 v3](https://arxiv.org/html/2501.06605v3) vs v2、[2501.07888 v3](https://arxiv.org/html/2501.07888v3) vs v2 | Transformer-Squared 改写自适应定义、引言和相关工作，保原 SVF 机制和评价。RoboHorizon 新增附录，补旧任务/奖励的演示和执行细节，核心方法及评价协议不变；不把例子写成新的物理执行或训练保证。Tarsier2 主要相关差异是图 4 的接近原义时间标签图注表述，证据协议不变。 |

来源停止：Z.ai 当前目录未复原全月，但有里程碑、两具名作者库和 `2025-01-27T14:33:05+0800` 的 CogAgent [实际依赖差分](https://github.com/zai-org/CogAgent/commit/491e5fa4407d6dea9449fc869a7d541928718d89)，后者只为既有 app 添加依赖，无核心服务路径证据；GLM-4 作者历史窗口无提交。Seed 作者公开论文/Blog、模型目录和主线中英定点查询有 01-21/22/23 日期锚；当前论文目录的公开 `year=2025` URL 仍回初始列表，[离窗口最近的当前 Wayback 查询匹配](https://web.archive.org/web/20250817203449id_/https://seed.bytedance.com/en/public_papers) 为 8 月快照且仅页面壳，没有可用 1 月记录；不将档案不全当具名论文欠缺，也不继续扩扫。百度千帆当前官方版本表完整 1 月组与源论文库定点无本窗研究证据；MiniMax-01 作者 release、GitHub 窄窗日志、中文/英文技术入口至 2/28 的相关锚及 Agent Tech Blog 无具名本窗事件。OpenAI、Google、Anthropic、Meta 采用正文所记原始边界，不重抓相同日段。此为有界覆盖，非全历史目录恢复。
