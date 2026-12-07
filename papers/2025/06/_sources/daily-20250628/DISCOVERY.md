# 2025-06-28 Daily｜发现和日期取证

窗口：2025-06-27 北京时间自然日。核查日：2026-11-23（`Asia/Shanghai`）。只查当日独立原件；不从 Weekly 或其他 Daily 回填候选。日级验收见[报告](../../28/README.md)。

## arXiv 公告证据与入口

- [窗前官方原档](https://web.archive.org/web/20250626133040id_/https://arxiv.org/list/cs/new)标题为 `Thursday, 26 June 2025`。[窗内 06-27 01:39:54 UTC](https://web.archive.org/web/20250627013954id_/https://arxiv.org/list/cs/new)与[窗内 06-27 15:00:33 UTC](https://web.archive.org/web/20250627150033id_/https://arxiv.org/list/cs/new)响应正文 SHA-256 同为 `4b21738f9fa544cfd04b3f7fbbaf2406cf79359837bab0ee667684c6850bee3c`，标题 `Friday, 27 June 2025`。北京时间 09:39、23:00 时正文均已公开；按[当时官方公告日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，周四 20:00 EDT 是周五 08:00 北京时间。归属用官方日榜与 v1 身份，不把六月 17 日、25 日或 26 日的提交当成公开，也不把归档抓取时刻当真实公告时刻。
- 原页 `skip=0`、`show` 上限 2,000，包含 New `[1–393]`、Cross `[394–447]`、Replacement `[448–718]`；页首末的目录计数不是项目候选或待逐篇审核数量。以精确 arXiv ID 跨分类去重；Cross 仅作为同日交叉展示/线索，单独核版本与必要的首公开事件；Replacement 只看具名变更信号，不把换版自动视作重要。
- 日期相邻的原档只用于区分公告事件。检索主题和标题同义词入口：`cs.CL/LG/AI` 的 LM/Transformer、MoE、长上下文、token/latent、扩散和训练/微调/后训练、模型能力或评估反证；`cs.DC/AR/PL/OS/PF` 的 speculation、verify、GPU trace/kernel、低精度、加速、通信、调度、吞吐与内存；`cs.CV/RO` 的 video/multimodal/dyadic、flow/diffusion、world model、action/VLA；`cs.IR/MA` 的 GraphRAG/检索生命周期、Agent、tool、评估来源及隐私边界。另读标题中的 microscaling、grokking、groundedness、TopK、sequential decisions 等近邻词，防止只匹配产品名；对范围清晰的学科应用不深读。定点发现身份排除或用户停止项不再访问原件。

## 首批的日期线索与初筛

| 名称/原件 | 位置或事件证据 | 准入或排除理由 |
| --- | --- | --- |
| [Cascade](https://arxiv.org/abs/2506.20675v1) | 日榜 New #3，v1；作者稿同题。 | MoE 的 verifier 代价随 token 触发 experts 的并集变化，可能使静态 K 从正收益变负；按可观测的 utility 试探/停止。 |
| [GPU Variability](https://arxiv.org/abs/2506.20674v1) | New #2，v1。 | 静态 SQL trace 按时间分片并并行聚合，然后定位高变异窗口，不再被单机驻内存限制；要检查 trace 的工作负载外推边界。 |
| [Mind2Web 2](https://arxiv.org/abs/2506.21506v1) | New #371，v1；[作者 06-09 WIP diff](https://github.com/OSU-NLP-Group/Mind2Web-2/commit/400ea7984147e0361fc630a579094a585c86791f)只有标题，未公开论文机制。 | 长程搜索不宜按单一不变答案打分；树状 rubric 分拆答案正确性和来源支持。 |
| [EraRAG](https://arxiv.org/abs/2506.20963v1) | New #115，v1；[另一原件同核心早稿线索](https://github.com/EverM0re/EraRAG-Official/commit/724dba6c074df13d4e8aea7333005fb2e652a8d4)是 06-25 05:22:19 UTC 提交，增加技术报告 PDF 和 LSH 树代码。 | 有贡献信号但首公开在核，原档只保证 arXiv 事件，不能当全球首公开。 |
| [Meta FAIR Seamless Interaction](https://ai.meta.com/blog/seamless-interaction-natural-conversational-dynamics/) | 作者公告、[研究页](https://ai.meta.com/research/publications/seamless-interaction-dyadic-audiovisual-motion-modeling-and-large-scale-dataset/)均写 06-27；[作者图文数据卡历史](https://huggingface.co/datasets/facebook/seamless-interaction/commits/main/README.md)的 signed initial commit `4632fa0baced57b691df6ceecca406109f5ceeae`，[平台原始记录](https://huggingface.co/api/datasets/facebook/seamless-interaction/commits/main) `2025-06-27T15:55:31.000Z`；[arXiv v1](https://arxiv.org/abs/2506.22554v1)是后续证据载体，提交 `2025-06-27 18:09:49 UTC` 已越过本窗。 | 音视双通道和时间对齐能建模倾听者响应；条件、数据与运动输出不同于仅以单人语音驱动。 |
| [RAG-VisualRec](https://arxiv.org/abs/2506.20817v1) | New #54，完整摘要。 | 电影描述/预告片生成特征、PCA/CCA 与排序是推荐侧场景应用，未发现一般 RAG 更新、归因或检索质量机制。 |
| [VLA post-training analogy](https://arxiv.org/abs/2506.20966v1) | New #117，完整摘要。 | 用人类动作学习整理环境/具身/任务和后训练类别，未增加可核验的 VLA 机制或反证。 |
| [CFD DaCe](https://arxiv.org/abs/2506.20994v1) | New #135，完整摘要。 | Neko 谱元小张量求解器的既有 DaCe codegen 移植不直接支持基础模型的 kernel、编译或运行时判断。 |

## 机构中必须区分的公告

- **Anthropic — [Project Vend phase 1](https://www.anthropic.com/research/project-vend-1)**：正文日期 `Jun 27, 2025`；现站结构化字段为 `2025-06-27T00:00:00.000Z` 的日级零点填充，不作为上线事件。作者[具名原公告](https://x.com/anthropicai/status/1938630297756876837)原始分发 JSON `created_at=2025-06-27T16:07:35.000Z`（北京时间 06-28 00:07），正文直接链接研究原件；[最近原档](https://web.archive.org/web/20250627180741id_/https://www.anthropic.com/research/project-vend-1)在北京时间 06-28 02:07。[同步独家预披露报道](https://time.com/7298088/claude-anthropic-shop-ai-jobs/)在 06-27 16:00 UTC（北京时间 06-28 00:00）并明说只是事先分享；本窗不按站点本地标签收录，结果也不是本窗“无命中”的依据。
- **Qwen — [VLo 站文](https://qwenlm.github.io/blog/qwen-vlo/)**：作者站正文日期 06-26；[原 repo 双语文件首加](https://github.com/QwenLM/qwenlm.github.io/commit/c926a7a0b70dd23e28973106e65a4b9c49a0ad22)的 author/committer 为 06-27 13:22:06 UTC，而文件 `date: 2025-06-26T00:00:04+08:00`。[窗内正文快照](https://web.archive.org/web/20250627144440id_/https://qwenlm.github.io/blog/qwen-vlo/)的原 metadata 给 `2025-06-26T22:00:04+08:00`，也明确 06-26；首次提交/成功抓取不能反证更早正式提供。[Qwen 官方视频演示](https://www.youtube.com/watch?v=MMAHiFoSQXs)的原页 `publishDate=2025-06-27T07:30:31-07:00`，是有据可查的 **06-27 独立演示**，并非已证明同日首次公开原机制。双语站文和视频只证动态尺寸、渐进按空间输出、编辑和标注预览；未给训练目标、具体生成 factorization、等质量成本或消融。不把展示顺序当 AR 或某种逐块扩散实现，演示不准入。
- **OpenAI — API 旧事件的当日社区公告**：[具名社区原件 JSON](https://community.openai.com/t/1299919.json) `created_at=2025-06-26T22:57:26.540Z` 为北京时间 06-27；[官方 API changelog](https://developers.openai.com/api/docs/changelog)在 2025 June 24 将 deep research 模型、webhooks 与新增 o3 搜索记在同一交付包。日榜以外匹配的是 reannouncement，模型 snapshot ID 中的日期也不是实际可用性证据。
- **Google Research — [REGEN](https://research.google/blog/regen-empowering-personalized-recommendations-with-natural-language/)**：官方六月目录可查的 06-27 博文，链接到 03 月的 [2503.11924](https://arxiv.org/abs/2503.11924)。用 Gemini 合成消费者评论和购买叙事，展示商品推荐/解释的专项评价及数据构造，不增加一般 RAG 检索/索引生命周期结论；同核心论文不因机构介绍重入。**DeepMind — [Gemini 2.5 Pro Card](https://deepmind.google/models/model-cards/)** 的真实 06-27 GA 卡加入分模态安全评估，是本日重要修订；原 GA 日期、限定表及未覆盖项见报告。

## 机构主题补检及停止点

本轮每个当期入口先取官方首屏、当日或日期相邻的目录段，辅以机构域名下主题/日期查询 `2025-06-27`、`June 27, 2025`、`after:2025-06-25 before:2025-06-30`。检索首段用作定位具名材料，再回官方原页；现站没有历史日归档的，只能说在下列有界入口没有确证新的主线项。

| 入口 | 本日主题查询与停止点 | 实际结果 |
| --- | --- | --- |
| [OpenAI Research](https://openai.com/research/) 和官方索引 | `openai.com/research`／`openai.com/index`；architecture、training、alignment、inference、agent、system card 与日期；停于第一组定点结果、API 公告和同包 changelog。 | 有上述社区复述，无另确证事件。 |
| [Anthropic Research](https://www.anthropic.com/research) | `anthropic.com/research`；long horizon agent、tools、system report 和六月边界；停于 Project Vend 原公告与文章档案，不转追其他日期。 | Project Vend 为北京时间下一个自然日。 |
| [Google Research 2025 June](https://research.google/blog/2025/06/)、[Publications](https://research.google/pubs/)、[DeepMind](https://deepmind.google/research/) | 六月官方 Blog 的 06-25 → 06-30 条目、DeepMind 模型/Robotics/Agent 相关日期结果和 Model Cards 指定行；停于同日 REGEN 及 Pro GA 卡。 | 一项模型卡修订；明确停止的 Google 原件及替代身份不访问。 |
| [Meta 官方索引](https://ai.meta.com/global_search/?page=8) | 研究发表结果 `page=8` 的 06-27 夹于相邻日期段；模型、动捕/视听条件、融合；查到作者发布和同一 dataset card 后停止。 | 同一家族 Seamless Interaction。 |
| [Qwen 官方站](https://qwenlm.github.io/) | 两种语言的 `VLo` 站文、创建提交及最近原档，官方视频时间原字段。 | 演示关闭，首披露时间不由其推断；见上。 |
| [DeepSeek](https://www.deepseek.com/)、[R1 更新原件](https://api-docs.deepseek.com/news/news250528) | 模型、MoE、训练和推理效率加目标日；原站当前首屏和定点 R1 新闻，没有继续翻普通提交。 | 已见具名 R1 新闻为 05-28；未确证本窗更新。 |
| [Kimi Platform Blog](https://platform.kimi.com/blog)、[MoonshotAI](https://github.com/MoonshotAI) | Blog 根页、组织公开 repo 首屏及长上下文、Kimi、Agent、Mooncake 的日期结果；不把推荐器露出的后续 K2 视作本窗。 | 未确证本窗主线项。 |
| [Z.ai Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)、[组织](https://github.com/zai-org) | Research 首查 HTML、release notes 与组织公开首屏，用 GLM／视听／Agent／training 和 06-27；当前目录没有历史逐日游标。 | 未确证本窗主线项。 |
| [Seed Research](https://seed.bytedance.com/en/research)、[Publications](https://seed.bytedance.com/en/public_papers)、[组织](https://github.com/ByteDance-Seed) | 两类首屏及索引域日期检索，定点 [Seed1.6](https://seed.bytedance.com/en/seed1_6)、BAGEL 等有明确信号的近邻；语言、多模态和系统效率。 | 未确证目标日首披露；近邻发布日期不得向本窗挪归属。 |
| [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)和 [PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) | 日限定 `文心 4.5`、MoE、开源及 PD；时间线停止于[开源原文](https://ernie.baidu.com/blog/zh/posts/ernie4.5/)与作者仓库。 | 所见后续开源不进入本窗，未确证新机制。 |
| [MiMo Paper / Blog](https://mimo.xiaomi.com/)、[XiaomiMiMo](https://github.com/XiaomiMiMo) | 首屏技术报告日期、组织首屏与目标日推理/蒸馏/多模态域查询。 | 官方 timeline 可见 06-04 技术报告节点，未确证本窗主线项。 |
| [MiniMax Blog](https://www.minimax.io/blog)、[中文技术博客](https://www.minimaxi.com/blog)、[Agent 入口](https://agent.minimax.io/docs/techblog)和[组织](https://github.com/MiniMax-AI) | 日期词 + long context／M1／Attention／Agent，在官网及组织根页；停于 [M1 发布有界近邻](https://www.minimax.io/news/minimaxm1)，未扫后续历史。 | 邻近版本不作为本窗发布。 |

腾讯混元日源及用户停止的精确 Google 原件隔离。未把每周来源当作每日来源；只为 GPU 追踪同核心判断定点进 SSDBM、为 Agent-RewardBench 身份进入 ACL Anthology，不作会议全扫。无其他按需触发。

## arXiv 后批与代表性排除

候选原题与当日公告对应 New 段编号：`#3 Cascade`、`#11 DTS`、`#17 MAGPIE`、`#23 MX`、`#39 多语功能测试`、`#69 LoRA memorization`、`#80 Omniwise`、`#122 Conformal-RAG`、`#195 Skip Middle Layers`、`#224 Cosmos`、`#228 Video-X²L`、`#256 Agent-RewardBench`、`#292 LPR`、`#356 TopK LM`、`#367 Offline/Online RL`、`#371 Mind2Web2`、`#379 Potemkin`、`#384 WorldVLA`、`#387 Data Efficacy`、`#392 Grokking`、`#393 PEVA`。Meta、Google 走当日机构披露入口，不以 tab 中 arXiv 的日期改归属。

| 主题/材料 | 事实检查与排除理由 |
| --- | --- |
| #2 [GPU Variability](https://arxiv.org/abs/2506.20674v1) | [SSDBM 06-23–25 会议议程](https://ssdbm.org/2025/program.html)、[接收海报名单](https://ssdbm.org/2025/posters.html)及[原海报](https://ssdbm.org/2025/assets/poster/7066_Lahiry.pdf)同一题作者，已经说明约 93M joined 记录、四 rank、时间分片、Parquet/MPI 流水线、rank 2 主机⇄设备 copy 的异常和流水线双阶段开销。同日榜论文 §3–4 没有独立新增 AI 运行条件与结果；窗外已披露的同核心不重复计。 |
| #1 [ClusterRCA](https://arxiv.org/abs/2506.20673v1)；#46 [GPU Kernel Scientist](https://arxiv.org/abs/2506.20807v1) | 完整题摘：前者是按相邻 NIC 构建分类与图回溯用于通用 HPC 故障集，无基础模型负载的对照；后者以 LLM 串已有 profile/迭代尝试，速度竞赛结果当时 embargo，未提供新的 kernel 选择、搜索开销或成立条件。不是因为标题不够热门而关闭。 |
| #14 [On Convolutions and Intrinsic Dimension](https://arxiv.org/abs/2506.20705v1) | 完整题摘：从 affine 放宽 FLIPD 局部维数估计前提，属专用估计器的数学可用域；不拿后验维数探针推断不同扩散目标、训练可行区或基础模型生成改进。 |
| #71 [Engineering RAG Systems](https://arxiv.org/abs/2506.20869v1)；#318 [Live RAG](https://arxiv.org/abs/2506.21384v1) | 完整题摘：前者组合 OCR、语义检索和场景模型、调查用户；后者将查询纠正、意图拆分和标准检索串联，都未展示独立的索引、归因机制或组件失效边界。 |
| #89 [FaSTA*](https://arxiv.org/abs/2506.20911v1)；#155 [STEP Planner](https://arxiv.org/abs/2506.21030v1)；#246 [WAP](https://arxiv.org/abs/2506.21230v1) | 完整题摘：典型相似编辑的可复用 A* 动作宏、带已知 primitive leaf 的树规划、视觉能力提示课程分别只在给定应用比较；未显示新动作提交、环境状态身份、缓存有效域或比通用搜索/单独组件可核实的新失效条件。不能把体验收益当普适跨任务规划机制。 |
| #98 附近传统应用；#113 蛋白设计；#135 [DaCe/Neko](https://arxiv.org/abs/2506.20994v1)；Cross #397 MegaFold | 领域边界：蛋白/医学/材料方法不可从标题中的模型词绕开 ROADMAP 暂缓；DaCe 完整题摘见首批，异构加速案例但不直接涉及本项目的模型关键执行路径。 |
| #54 [RAG-VisualRec](https://arxiv.org/abs/2506.20817v1)；#117 [VLA parallels](https://arxiv.org/abs/2506.20966v1) | 分别为应用域扩增/重排与认知类比分类型闭；理由见首批。 |

对本主题中确实出现资源或效能变更信号的 Replacement 定点核对：有明确撤回标记的内容按用户指令不保留材料身份或链接，不从后续版本反填证据；[#693 DiffuCoder v2](https://arxiv.org/abs/2506.20639v2)的窗内官方标注 `minor update`，没有新机制或纠错成立；[#606 Always Skip Attention v2](https://arxiv.org/abs/2505.01996v2)标注会议接收；[#678 Memories to Maps v2](https://arxiv.org/abs/2506.19686v2)标注资助/标题格式。旧预印本有同领域主题并不自动触发逐版全稿比较，其余宽列表不作为积压队列。未在此日报提升任何撤回论文、产品性能承诺或与停止原件同身份的内容。

精确的首发布边界抽查：Mind2Web 2 的[后续当天 README](https://github.com/OSU-NLP-Group/Mind2Web-2/commit/c97b676bafb3bfb0ee66acb551374e8eecacab71)为 06-27 02:03:56 UTC；此前已有仓库名与 WIP，不是当时可用论文。Agent-RewardBench 的 [ACL 书目](https://aclanthology.org/2025.acl-long.857/)属七月。WorldVLA 代码链接后来重命名，六月 23 日 repository 创建字段不能单独证明早稿可见，未找到带同核心首文的早稿；Potemkin 的[作者存档](https://sendhil.org/wp-content/uploads/2025/07/PlotemkinUnderstandingInLargeLangugeModels.pdf)是七月稿，保留日榜 v1。EraRAG 的窗前 commit 则确实加入疑似同核心 PDF，相关 GitHub 根页时段无公开正文存档、精确的 GH Archive 06-25 05 小时未见直接同提交 push；现阶段不把 commit author date 当公开日，等待能绑定全文的可见记录而隔离。
