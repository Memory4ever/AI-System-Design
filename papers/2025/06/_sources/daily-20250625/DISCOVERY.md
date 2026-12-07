# 2025-06-25 Daily｜检索、日期与筛选底稿

仅处理北京时间 2025-06-24；2026-11-23 16:24～16:30 +08:00 回查。从原始入口重建，不使用其他日报摘要或 Weekly。未访问用户已停止的混元入口及 OpenReview `FDruZlKWUb`。

## 公告日与有界查询

- 使用 [Wayback CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20250623&to=20250624&filter=statuscode%3A200&collapse=digest&output=json) 定位 arXiv 原页。读取 [20250624022202 UTC 存档原页](https://web.archive.org/web/20250624022202id_/https://arxiv.org/list/cs/new)（实际 4,273,878 bytes，SHA-256 `f923e46b60c19900348eb8cde705d448585eb702584437e823468acc9dd7e971`），页头 **Tuesday, 24 June 2025**。单页显示全部 1,427 行：New 856、Cross 79、Replacement 492；这不是贡献候选数。新稿公告段至 #856、cross 段至 #935、replacement 段至 #1427，无后页。按[适用的 2025 arXiv 公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，目标批次对应美东周一晚 20:00 EDT，即北京时间周二 08:00 的公告惯例；存档标注与实际抓取也在北京时间 06-24。没有把提交、抓取时间当作实际首发时刻，也不推定全球首发。
- 主线查询用 `cs.CL/LG/DC/AI` 的架构、注意力、KV、测试时计算、后训练、压缩/量化、分布式/GPU、路由/调度、Agent 证据/验证；补切片 `cs.CV/RO` 视觉生成、world model、VLA，`cs.AR/PL/OS/PF` 编译/kernel、runtime，`cs.IR/MA` 检索、memory、协作。取同单页各条目的 title/subjects；使用同义术语（例如 `latent attention`、`AllReduce`、`prefill`、`KV cache`、`action verification`、`view memory`、`data curation`、`post-training`）和标题邻近浏览支持发现；不按关键词决定准入，不把宽列表转为 1,427 篇待审。用 arXiv ID 去重后，可能改变设计的记录读取当版完整摘要，原件及判决见下。未对所有学科或新命名机制声明召回率。
- [Hugging Face 当日页](https://huggingface.co/papers/date/2025-06-24)和 [当日 API](https://huggingface.co/api/daily_papers?date=2025-06-24) 单次补标题，API 39 条，至末尾；只作发现，ReDit、RLPR、LongWriter-Zero、ConsumerBench、CommVQ 等回到原公告/原文。像 `2506.19028` 不能因 HF 收录日直接当窗；`2506.10597` 同理不视为本日首次公开，不在此详查安全操作。
- 首批由主流程独立复开精确题摘，核准 17254、17286、17417、18472 及代表排除 17223；此为准入而非整日报通过。当前候选页轻量检查版本和显式撤回/勘误；部分存在后续修订，仅以 exact-v1 支撑本窗技术判断。未把 v2/v3 换入本日；若后来有确切纠错或重要修订另按日核验。

## 机构入口的实际停止点

| 源 | 范围与现场结果 |
| --- | --- |
| OpenAI | [Research](https://openai.com/research/) 首页专题，不提供目标日历史翻页；域限检索公开研究/模型/系统。回查 [Enterprise/Edu 6 月发布说明](https://help.openai.com/en/articles/10128477-chatgpt-enterprise-and-edu-release-notes) 的 06-18→06-24→07-17 段：命中项目文件上限及 API Priority Processing 的产品说明，不含可归因到具体调度机制的设计证据。另有现行 Fast mode，不以现行文档回填当年能力。Research 历史窗口不完整。 |
| Anthropic | [Research](https://www.anthropic.com/research) 当前 Publications 首尾不穿透目标日，域限对准 06-24 ± 1 天的模型、Agent 和可靠性主题；常见误报 [Agentic Misalignment](https://www.anthropic.com/research/agentic-misalignment) 原站 06-20，06-24 二次传播不算。独立 arXiv `2506.18032` 作为新分析保留；不等同此条。 |
| Google | [DeepMind Research](https://deepmind.google/research/) → [Gemini Robotics On-Device](https://deepmind.google/blog/gemini-robotics-on-device-brings-ai-to-local-robotic-devices/) 日期 06-24；站内链接技术报告为 [2503.20020v1](https://arxiv.org/html/2503.20020v1)，三月论文，不当作六月新稿。 [Google Research June 2025 index](https://research.google/blog/2025/06/) 有 9 篇六月博客，唯一 06-24 是气候韧性（暂缓范围），25 日 MUVERA 属窗外；[Pubs](https://research.google/pubs/) 首屏及日期主题补查，不将无自然日细粒度的目录解读为全面无命中。 |
| Meta/FAIR | [Research](https://ai.meta.com/research/) 当前入口与 06-24 ± 1 天官方域主题查询。已回到 [V-JEPA 2 研究与发布](https://ai.meta.com/blog/v-jepa-2-world-model-benchmarks/)，06-11 外；当前入口日期覆盖不完整。 |
| Qwen | [博客第 2 页](https://qwenlm.github.io/blog/page/2/)，降序穿过窗口：06-26 Unified Multimodal、06-27 Qwen VLo 在窗外，前项 06-05，目标日无目录条目。 |
| DeepSeek | [公开研究与动态](https://www.deepseek.com/news/) 的研究列表和动态公开项；用 06-24 ± 1 天域限主题及 [官方 GitHub 仓库发现](https://api.github.com/search/repositories?q=org%3Adeepseek-ai+created%3A2025-06-23..2025-06-25) 补查（total_count=0, incomplete_results=false）。目录列出 2025-05-14 与之后晚于 06-24 的记录，不能证明已有 repo 无发布。 |
| Moonshot | [Kimi Platform Blog](https://platform.kimi.com/blog) 降序跨过 07-11 至 05-06，[MoonshotAI 创建窗口](https://api.github.com/search/repositories?q=org%3AMoonshotAI+created%3A2025-06-23..2025-06-25) 同上 0；只覆盖该目录和新建 repo，不否定既有 repo 变更或非博客首稿。 |
| 混元 | 用户明确停止；没有进入官方页、项目或替代源。 |
| Z.ai | [Research 入口](https://www.zhipuai.cn/zh/research) 当前动态目录不能以 06-24 历史自然日筛回；[zai-org](https://api.github.com/search/repositories?q=org%3Azai-org+created%3A2025-06-23..2025-06-25) 0；官方域按 GLM/训练/推理/Agent 做窄补，但不能作历史零事件结论。 |
| Seed | [公开论文目录](https://seed.bytedance.com/en/public_papers) 与 [Foundation 技术博客](https://seed.bytedance.com/en/blog_list/foundation) 首段、[Seed1.6](https://seed.bytedance.com/en/seed1_6/) 披露及 [ByteDance-Seed 创建窗口](https://api.github.com/search/repositories?q=org%3AByteDance-Seed+created%3A2025-06-23..2025-06-25) 0。当前分页和产品页不能证明覆盖自然日；继续用当日日榜具名作者/机构核交，未为 06-29 事件扩窗。 |
| ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 与 [ERNIE 4.5 官方发布](https://ernie.baidu.com/blog/posts/ernie4.5/) 和 [技术报告（06-29）](https://ernie.baidu.com/blog/publication/ERNIE_Technical_Report.pdf) 外窗；仅对照近窗官方材料，不推断所有研究公开记录为零。 |
| MiMo | [MiMo Paper/Blog](https://mimo.xiaomi.com/) 目录从 09-19 跨到 06-04 及 05-12；[XiaomiMiMo 创建窗口](https://api.github.com/search/repositories?q=org%3AXiaomiMiMo+created%3A2025-06-23..2025-06-25) 0；未命中本窗发布，既有仓变更不由此断言。 |
| MiniMax | [技术博客](https://www.minimax.io/blog) 当前页，官方域按窗口与架构/视频/Agent；近窗手核 [M1](https://www.minimax.io/news/minimaxm1) 06-16 和 [Hailuo 02](https://www.minimax.io/news/minimax-hailuo-02) 06-18，均外；[MiniMax-AI 创建窗口](https://api.github.com/search/repositories?q=org%3AMiniMax-AI+created%3A2025-06-23..2025-06-25) 0，无法替代历史按日目录。 |

## 分层筛选与处置

- 范围负例：[17223](https://arxiv.org/abs/2506.17223v1) 将 DistilBERT/LIME 应用于教育反馈分类，没有新模型/解释机制；[17357](https://arxiv.org/abs/2506.17357v1) 是车辆路径搜索而非 LLM runtime；[17332](https://arxiv.org/abs/2506.17332v1) 是场景特定跌倒检测；[17471](https://arxiv.org/abs/2506.17471v1) 有 GPU 编译贡献但针对有限元算子，没有显示可迁移至本书模型系统约束；[17238](https://arxiv.org/abs/2506.17238v1) 是当前暂缓的专域科学方向。
- 代表反证排除与防御边界：[17296 exact-v1](https://arxiv.org/html/2506.17296v1) §§3.3.1–2、4.2.2、5.4.2 的 Pythia/Summarization 结果比较整套解码设置，未对准同一严格目标分布保持合同，故其差异不是该合同的反证；这是排除结论而不是等证据。[18600](https://arxiv.org/html/2506.18600v1) 是对 LLM 社会模拟的回复，Data Leakage and Prior Knowledge 与附录有跨模型成对/群体元提示，但只碰解释方向，训练来源和泄漏归因未独立证明，主要结果取自更早实证，不把回复称为通用泄漏检验或项目原观点纠错。[17231](https://arxiv.org/abs/2506.17231v1)、[17279](https://arxiv.org/abs/2506.17279v1)、[18756](https://arxiv.org/abs/2506.18756v1) 的贡献中心是规避技术，未提取任何操作方法、不作采用；复核仅看防御意义与使用边界。
- [OmniGen2](https://arxiv.org/abs/2506.18871v1) 归属已经按事件解决：[作者仓 News](https://github.com/VectorSpaceLab/OmniGen2#-news) 逐条区分 06-16 权重、06-20/offload、06-23 依赖更新、06-24 技术报告，日榜确认后者；本日报只评价报告新增机制/评价证据，不将早先 artifact 当作今日新模型。
- 重点 replacement 点验：本窗 [RAPID 2502.20330v2](https://arxiv.org/html/2502.20330v2)（榜 #1153，新加检索费用与其他对照）、[HybridVLA 2503.10631v3](https://arxiv.org/html/2503.10631v3)（#1168，动作组合对照变化）、[DUMP 2504.09710v2](https://arxiv.org/html/2504.09710v2)（#1208，温度与静态课程）、[SLED 2506.09397v2](https://arxiv.org/html/2506.09397v2)（#1299，替换 RTT 与容量证据）、[How Far is Video Generation from World Model 2411.02385v2](https://arxiv.org/html/2411.02385v2)（#1075，新增跨基座反例），逐项进入正文审受影响的证据；不用 06-23 提交日代替 06-24 公告。对 [GAF 2506.14135v2](https://arxiv.org/html/2506.14135v2)（#1331）和 [STAGE 2506.13138v2](https://arxiv.org/html/2506.13138v2)（#1323），原证相应方法和评价正文未见决策差额，摘要表述微调不作新系统证据；不继承其它版本结论。
- 已核增补：原榜 #18 `17252` SamS、#21 `17255` UltraSketch、#143 `17475` 低秩优化器几何、#244 `17671` TPTT、#282 `17768` LMD、#519 `18237` AdapThink、#587 `18349` SlimMoE、#696 `18582` PCCoT、#121 `17419` UProp、#389 `17967` UNIVERSE、#515 `18226` ADSA、#676 `18537` MATWM、#731 `18655` RDPO、#820 `18839` 4Real-Video-V2；精确 v1 和证据落在正文 §3、§4。先前未能用 HTML 恢复的 [17369](https://arxiv.org/pdf/2506.17369v1)、[18896](https://arxiv.org/pdf/2506.18896v1) 已用精确 PDF 恢复。没有具名原件仍待执行，也不将其余宽榜变成逐项队列；机构历史日切片仍受 §2 限制。

补查档案（发现最近快照不等读取成功，以下确实读到内容）：[OpenAI Research 2025-07-01](https://web.archive.org/web/20250701212322id_/https://openai.com/research/) 是历史主题首页，另见该页 Research Index 链接；[Anthropic 2025-06-25](https://web.archive.org/web/20250625032059id_/https://www.anthropic.com/research) 解出研究概要但未附逐日条目；[Meta Research 2025-06-25](https://web.archive.org/web/20250625035424id_/https://ai.meta.com/research/) 是静态 FAIR/featured 页面，06-24～27 的 publications URL CDX 无 200 记录；[DeepSeek 2025-06-25](https://web.archive.org/web/20250625105359id_/https://www.deepseek.com/) 主页顶栏链接 05-28 R1 更新；[ERNIE 2025-06-30](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/) 中文博客页仅 06-30 正式开源。它们不填补所有机构版面的历史覆盖。

## Books 写后核对

核对者 `/root/day_20250625` 未写两处 Books；主流程 `/root` 完成独立写前对照并负责实际落盘。两项均通过本次写后核对，未对日报其他材料或整日签字。

- GTA：实际 [Ch15](../../../../books/part-02-model/15-multi-head-attention.md#一个-gqa-分组例子) L203/L205，文件 SHA-256 `888335682b272afed9c73df6b1346bddb921c9236c37b7b34b6ab796d1b7a6ae`。与 [exact-v1 §3.2–3.3 Eq.6/8](https://arxiv.org/html/2506.17286v1#S3.SS2) 对回，共用 Q/K 的一组输出 heads 共享归一化行，当前 query token 的 gate 对本行历史位置相同，可在 latent 加权聚合后用各头投影和 gate，不能恢复各头独立位置打分。前肩普通 GQA 共享状态不共享权重，后肩进入参数/驻留；没有把架构替换写成 checkpoint 等价或速度保证，衔接成立。
- CommVQ：实际 [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) L1250/L1252，文件 SHA-256 `d92e40571486ab96bf38d5469bc473800a673e8163666c26193e385c9e87b14f`。与 [exact-v1 §4.2 Eq.16–19](https://arxiv.org/html/2506.18879v1#S4.SS2) 对回，仅满足相应二维 RoPE 旋转可交换的码本矩阵允许跨历史位置复用 query–码本乘积，仍保每位置旋转；数学等价作用于已量化重建，不扩到原始 Key 或任意 codec。前肩 VecInfer 直接码本查询，后肩旋转后剪枝，正文清楚区分并保留编码/kernel/净成本及常规路径。
