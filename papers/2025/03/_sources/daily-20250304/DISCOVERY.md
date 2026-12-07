# 2025-03-04 Daily：作者发现与准入记录

执行：2026-12-02 10:56 CST（北京时间）；唯一窗口为 2025-03-03（北京时间），对应 UTC `[2025-03-02 16:00, 2025-03-03 16:00)`。腾讯混元沿用用户停查，不请求其入口；不扫其他 Daily、Weekly 或 Catchup。Books 仅做事实判断和交接，不由此作者写入。

## arXiv 入口与日期

官方历史规则：[2025-01-06 arXiv 可用性原件](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)、[DataCite 字段定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)。EST（UTC−5）周四 14:00 至周五 14:00 的稿件，通常最早周日 20:00 公告，即 2025-03-03 01:00 UTC / 09:00 北京。最终 arXiv ID 不在公告前分配；假日或审核可延后。以下使用确切 v1 页与同一 arXiv DOI 的 `registered` 作上界，未将其称为实际公开时刻；均为 `arxiv.content` / `findable`。独立作者更早正文另核，不能从包络推出全球最早。

发现入口：[DataCite 登记日期 + arXiv 类目](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2025-03-02T16%3A00%3A00Z%20TO%202025-03-03T15%3A59%3A59Z%5D%20AND%20subjects.subject%3A%28cs.CL%20OR%20cs.LG%20OR%20cs.DC%20OR%20cs.AI%20OR%20cs.CV%20OR%20cs.RO%20OR%20cs.AR%20OR%20cs.PL%20OR%20cs.OS%20OR%20cs.PF%20OR%20cs.IR%20OR%20cs.MA%29&page%5Bsize%5D=250)。API 返回 382 个 DOI 记录、2 页，已取第 1 页作定向查漏。只在模型推理、训练并行/低精度、LLM 机制与评估等主题定点打开原件，不把 382 项当候选或关闭队列。登记入口不能枚举重要修订，也不能覆盖登记滞后的全部公告。

| 精确事件 | arXiv v1 提交（UTC） | DOI 原件及原始 registered（UTC） | 拟处置与理由 |
| --- | --- | --- | --- |
| [TeleRAG](https://arxiv.org/abs/2502.20969v1) | 2025-02-28 11:32:22 | [2502.20969](https://api.datacite.org/dois/10.48550/arxiv.2502.20969) · 2025-03-03T03:07:07Z | 拟入选：大语料库放不进同一 GPU 时，把等待当前 query 再搬运改成在生成 query 期间预取 IVF 候选簇；从静态全驻留/同步搬运改为评估预取命中与时序。 |
| [ByteScale](https://arxiv.org/abs/2502.21231v1) | 2025-02-28 17:01:03 | [2502.21231](https://api.datacite.org/dois/10.48550/arxiv.2502.21231) · 2025-03-03T03:13:29Z | 拟入选：固定 DP/CP mesh 对混合长度产生多余通信和尾部空闲；HDP 按长度动态组合数据分片、上下文与设备分配，使 mesh 可从固定配置变为调度变量。 |
| [MXFP4](https://arxiv.org/abs/2502.20586v1) | 2025-02-27 23:01:31 | [2502.20586](https://api.datacite.org/dois/10.48550/arxiv.2502.20586) · 2025-03-03T02:57:49Z | 拟入选：把训练低精度的更新噪声拆成偏置与方差问题，结合随机舍入和随机 Hadamard 变换，改变哪些 GEMM 可以在质量约束下尝试 FP4 的判断；估算不算实机。 |
| [CODI](https://arxiv.org/abs/2502.21074v1) | 2025-02-28 14:07:48 | [2502.21074](https://api.datacite.org/dois/10.48550/arxiv.2502.21074) · 2025-03-03T03:09:42Z | 拟入选：隐式 CoT 与显式 CoT 存在质量差距；共享模型双路径用回答位置的隐藏状态做蒸馏，在潜步数和显式 token 之间提供可检验的取舍。二级汇编把 2 月 28 日标为 first public，但只关联相同 arXiv 提交；未见更早独立正文原件。 |
| [ECLeKTic](https://arxiv.org/abs/2502.21228v1) | 2025-02-28 16:59:30 | [2502.21228](https://api.datacite.org/dois/10.48550/arxiv.2502.21228) · 2025-03-03T03:13:25Z | 拟入选：普通多语 QA 不分知识来源与迁移；按维基源语言独有条目配对跨语问法，暴露源语答对不代表目标语可访问的评价盲区；训练集暴露为代理，不是因果证明。官方 Google 博客是 4 月 2 日。 |
| [ESG Activity Detection](https://arxiv.org/abs/2502.21112v1) | 2025-02-28 14:52:25 | [2502.21112](https://api.datacite.org/dois/10.48550/arxiv.2502.21112) · 2025-03-03T03:10:40Z | 代表排除：完整摘要的贡献是 ESG 标签集及在领域真/合成数据上微调的分类增益，没有对可迁移训练机制、合成数据有效性边界或系统设计的独立命题。 |

前五项 v1 完整题摘已读；候选取决于独立准入校准。首批停止点：第 1 页的上述具名事件，不代表其他主题或修订已关闭。下一步：读第 2 页的相关线索、恢复历史公告/修订入口，继续每日机构与实际触发源，定点核首公开冲突；校准返回后推进受影响候选正文。

## 当日原榜复得与定向补检

取得 [arXiv 官方 cs/new 的当日归档原页](https://web.archive.org/web/20250303035013id_/https://arxiv.org/list/cs/new)；页面标题为 Monday, 3 March 2025，捕获时间 2025-03-03 03:50:13 UTC。按归档时仍生效的周日公告时段，页面日期、抓取时点和关联 v1 日程一致，均指向北京时间 03-03。页面列出 New 434/434、Cross 42/42、Replacement 361/361，共 837 个原始榜位。原始页面 SHA-256：`28d4d64b15df06a6a751008b61ba79263a4a076aebef7bf100438377cdb1b155`。首批 TeleRAG #267、ByteScale #394、MXFP4 #88、CODI #325、ECLeKTic #392、ESG #348 均在 New 段；DataCite 第 2 页也已获取，作为补检入口，不再用登记批次推断榜的召回。

扫描入口是同一个跨分类总榜，原始停点为 #837；仅以语言/基础模型、CoT/价值或回报学习、并行/GPU/低精度、上下文与 decode、RAG/检索、VLM/生成/世界模型/VLA、Agent/评价和纠错安全信号的同义标题定位，再对歧义/实质信号读榜内完整原始题摘。跨分类依据 arXiv ID 归并。以下列出实际进入作者处置的具名子集；837 个榜位不等于 837 项独立论文，不逐项关闭。

| 榜位 | 原件 | 首轮语义判断或要核的命题 |
| --- | --- | --- |
| New #9 | [MobiLLM](https://arxiv.org/abs/2502.20421v1) | 可能入选：把端侧冻结 backbone 和云侧可训练 side-network 解耦，改变端上反传及上行载荷；不能把不上传原始样本等同于 activation 隐私保证。 |
| New #38 | [Misleading Visualizations](https://arxiv.org/abs/2502.20503v1) | 可能入选且具名评价反证：图表操纵可使视觉问答跌至随机对照；先提取表格再问答，需要检验表格恢复误差和非误导图上的代价。只记录防御侧，不展开恶用步骤。 |
| New #66 | [SoS1](https://arxiv.org/abs/2502.20545v1) | 代表排除：完整题摘给出单类多项式判断的数据集、领域专家指导和任务内 SFT；结果不能建立更一般的推理机制、预算归因或跨题型结论。 |
| New #69 | [Q-sharp](https://arxiv.org/abs/2502.20548v1) | 可能入选：相对于凭未正则化价值引导，学习 KL 正则化最优 Q 后再导引 reference policy；要核确定性 MDP、可实现性及训练/搜索预算。 |
| New #74 | [ConfLVLM](https://arxiv.org/abs/2502.20560v1) | 可能入选且需定点核保证：将输出拆成声明，以校准筛选证据替代裸置信度阈值；要核保障对象、可交换性和拒答代价。 |
| New #77 | [Stochastic Rounding](https://arxiv.org/abs/2502.20566v1) | 可能入选：分析 BF16 参数更新中随机舍入的优化影响与分布式成本，是与 #88 训练 GEMM 降为 MXFP4 不同的命题；核会议是否已给出更早正文。 |
| New #81 | [ECCOS](https://arxiv.org/abs/2502.20576v1) | 可能入选：把能力预测、成本和约束分配接成多模型路由；核预测误差、成本定义及约束是否实测达标。 |
| New #87 | [LiteASR](https://arxiv.org/abs/2502.20583v1) | 可能入选：不是按参数幅值剪枝，而由校准 activation 的低秩结构约束 ASR encoder 与 attention 的表示/成本。 |
| New #106 | [SafeText](https://arxiv.org/abs/2502.20623v1) | 可能入选且具名约束变化：对齐位置从生成器换到文本编码器，核安全输出与正常质量双侧；仅讨论防御及评测边界。 |
| New #138/#386 | [Two-Stage Training](https://arxiv.org/abs/2502.20681v1)、[Multi-step GD with CoT](https://arxiv.org/abs/2502.21212v1) | 两个独立潜在设计命题：类型分离的特征结构与学习次序；单层线性 Transformer 在指定线性回归任务里为何能借 autoregressive 中间状态执行多步更新。数学假设不外推到真实 LLM。 |
| New #146 | [WorldModelBench](https://arxiv.org/abs/2502.20694v1) | 可能入选：通用视频质量不能代替指令和物理一致性；分轴标注及判分让评估能够发现局部违规；并非对 action-conditioned dynamics 的验收。 |
| New #151 | [Fuzzy Speculative Decoding](https://arxiv.org/abs/2502.20704v1) | 可能入选：显式撤销 exact 分布契约后，用分布差异决定放宽接受条件；速度必须和可观测质量损失一并说明。 |
| New #161 | [SPD](https://arxiv.org/abs/2502.20727v1) | 可能入选：以选择性移除 attention 输出的同步点换 TP 通信，须和保持语义的通信/计算重叠区分。 |
| New #175 | [FlexPrefill](https://arxiv.org/abs/2502.20766v1) | 可能入选：固定稀疏样式或比率改为 query/head 的样式分流及累计注意力预算，需核选择成本与长短输入交叉点。 |
| New #218 | [TetraJet](https://arxiv.org/abs/2502.20853v1) | 可能入选：ViT 的量化器分拆指向前向权重格点振荡，不等同于 #88 对反传 gradient estimator 的分析；核反证、Q-EMA/Q-Ramping 对照及发表日期。 |
| New #239/#359 | [DexGraspVLA](https://arxiv.org/abs/2502.20900v1)、[GW-Dreamer](https://arxiv.org/abs/2502.21142v1) | 可能入选：核 planner 和低层策略间表征瓶颈能否隔离域差；核 multimodal latent rollout 相对同环境 PPO/Dreamer 在缺模态下的边界。 |
| New #266 | [Beware of Your Po](https://arxiv.org/abs/2502.20968v1) | 具名安全信号：微调影响跨角色而异；应核对照与防御，不写训练诱发不安全行为的操作方法。 |
| New #302/#339 | [Beyond Words](https://arxiv.org/abs/2502.21030v1)、[Re-evaluating ToM](https://arxiv.org/abs/2502.21098v1) | 前者不能仅凭小 GPT 训练 loss 指认推理改善，待核是否有机制与对照的独立命题；后者区分行为匹配和计算过程，但题摘是观点/研究议程，未提供新的可执行对照或反证，代表排除。 |
| New #329 | [AdaSpa](https://arxiv.org/abs/2502.21079v1) | 可能入选：跨 denoising step 的结构稳定性作为低开销 sparse pattern 更新依据；不访问混元额外来源。 |
| New #385 | [ARIES](https://arxiv.org/abs/2502.21208v1) | 可能入选：相对预写静态变换日程，graph state 驱动策略 Agent 选择变换，核推理总调用、失败深度和任务迁移。 |
| New #396/#429/#433 | [Semantic Volume](https://arxiv.org/abs/2502.21239v1)、[FANformer](https://arxiv.org/abs/2502.21309v1)、[ImageNet T2I](https://arxiv.org/abs/2502.21318v1) | 潜在命题分别为提问歧义/模型知识不确定性的可测分离、attention projection 中的周期先验、增强小语料对 T2I 数据规模的有界反证；待核正本和对照。 |
| Replacement #509/#512/#561/#571 | [Fiddler v2](https://arxiv.org/abs/2402.07033v2)、[DropBP v4](https://arxiv.org/abs/2402.17812v4)、[Cascading KV v3](https://arxiv.org/abs/2406.17808v3)、[Speculative RAG v2](https://arxiv.org/abs/2407.08223v2) | 原榜直接确定精确后缀及当日修订事件，尚未证明修订重要。只差分有关执行路径、硬件实测、资源限制及推理质量的具体论点；会议信息本身不准入。 |
| Replacement #619/#675/#721/#791 | [REPA](https://arxiv.org/abs/2410.06940)、[BrowserGym](https://arxiv.org/abs/2412.05467)、[AQUA-KV v4](https://arxiv.org/abs/2501.19392v4)、[Concise Reasoning v2](https://arxiv.org/abs/2502.20122v2) | 仅核会议增补、评价边界/混杂因素、压缩质量或测试成本的受影响段；前两项版次待核。榜的 REPA comments 本身只列 ICLR Oral 和项目地址，不单独视作机制变化。 |
| Replacement #754 | [Emergent Misalignment v3](https://arxiv.org/abs/2502.17424v3) | 具名安全信号，当前归属仅 v3 修订；要据 [v2](https://arxiv.org/abs/2502.17424v2) 定点确认新对照/纠错是否改变原结论。不会重收早期 v1，也不写失配训练复现。 |

## 每日机构覆盖与停点

| 清单 ID | 原始入口、取证停点与结果 |
| --- | --- |
| SRC-OPENAI | 已检查：[Research Index](https://openai.com/research/index/)的 Publication/Conclusion/Milestone/Release 文章，`skip=135, limit=9` 中 02-27 GPT-4.5 card 与 03-10 reasoning monitoring 相邻；该目录范围无相关项。 |
| SRC-ANTHROPIC | [融资原件](https://www.anthropic.com/news/anthropic-raises-series-e-at-usd61-5b-post-money-valuation)标 03-03（原站无时区），融资/投资方向无新技术正文，回引的[模型公告](https://www.anthropic.com/news/claude-3-7-sonnet)标 02-24，已独立排除。[历史 Research](https://web.archive.org/web/20250303042700id_/https://www.anthropic.com/research)只有入口，[历史 News](https://web.archive.org/web/20250303042800id_/https://www.anthropic.com/news)在本窗中途捕获，不覆盖其余时段；完整 Research 日期切片未核。 |
| SRC-GOOGLE-AI | [Google Research 三月博客](https://research.google/blog/2025/03/)无本窗条目；[DeepMind 出版目录第 3 页](https://deepmind.google/research/publications/page/3/)用 HCI for AGI 02-27 和 KiVA 03-05 夹窗；[ECLeKTic 官方博客](https://research.google/blog/eclektic-a-novel-benchmark-for-evaluating-cross-lingual-knowledge-transfer-in-llms/)04-02 不重计。官方 [Publications](https://research.google/pubs/?category=natural-language-processing)实点 NLP 与 2025 组合，首批 15/18，但仅有年或学会归属、没有日级首发排序；[Speculative RAG 目录条目](https://research.google/pubs/speculative-rag-enhancing-retrieval-augmented-generation-through-drafting-2/)是同实体，不提供新增实验何时首次可取。缺日级索引，不把一年的列表当作本窗素材。 |
| SRC-META-AI | [Meta Research](https://ai.meta.com/research/)、[Blog 第 12 页](https://ai.meta.com/blog/?page=12/)未提供连续日夹窗；本窗附近 Research 归档也只见分类导航。仍缺可复查日期索引，不把主题筛检空结果作全源无命中。 |
| SRC-QWEN | [官方 Blog 第 3 页](https://qwenlm.github.io/blog/page/3/)同页按日期倒序，QwQ-Max-Preview 02-25 与 QwQ-32B 03-06 夹住本窗，该页没有 03-03 发布；不回溯它们的机制或证据。 |
| SRC-DEEPSEEK | [官方变更日志](https://api-docs.deepseek.com/updates/)的 R1 01-20 与 V3-0324 03-24 相邻；[开源周](https://github.com/deepseek-ai/open-infra-index/tree/main/202502OpenSourceWeek)Day 6 的具名文件停在 03-01。[03-03 20:16 北京时间的 DeepSeek-V3 README 改动](https://github.com/deepseek-ai/DeepSeek-V3/commit/408e6e188a6a583370c66d3c0f85fc8a68b8a4c6.patch)仅删重复 LightLLM 字样，独立核过，不是 release。DeepEP/DeepGEMM 历史 release 元数据请求 403，与已读日志分开，不据此宣称无 release。 |
| SRC-MOONSHOT | 已检查：[旧站官方目录留档](https://web.archive.org/web/20250308000524id_/https://platform.moonshot.cn/blog)标 03-03 [Moonlight/Muon 文章](https://platform.kimi.com/blog/posts/moonlight)；[技术报告 v1](https://arxiv.org/abs/2502.16982v1)及 [DOI](https://api.datacite.org/dois/10.48550/arxiv.2502.16982)日期包络在北京时间 02-25，§3.4/附 F 已有 SVD 熵。带训练轨迹、Srank 和下载入口的[官方检查点附件原页](https://web.archive.org/web/20250228140900id_/https://github.com/MoonshotAI/Moonlight/blob/master/Moonlight_intermediate_checkpoints.pdf)在 02-28 14:09 UTC 已留档；[归档所指固定版本 PDF](https://raw.githubusercontent.com/MoonshotAI/Moonlight/9c7a5a9ac65a6436ece3e9dcabc5ad48383ed0de/Moonlight_intermediate_checkpoints.pdf)与当前附件 SHA-256 同为 `13ecaabe0cf93aff25b7e9b64a194adb9fad10f8794b483ee662de4355fbcfdc`。03-03 文为上述同核心复述，不视为新的机制或附件发布。 |
| SRC-TENCENT-HUNYUAN | 继承停查，未请求。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)「全部」在实点「查看更多」后，2025-12-08 GLM-4.6V 为最后一条，随后标「没有更多」；[发布说明](https://docs.z.ai/release-notes/new-released)不含本段历史，[官方里程碑](https://www.zhipuai.cn/en/about)的 AutoGLM Rumination 只有月级。CogView4 日期冲突见下；没有将 03-03 平台建仓当公开。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)、[技术博客](https://seed.bytedance.com/en/blog_list/frontier-research)首屏不是历史边界。ByteScale 归并当日 arXiv；FlexPrefill 和 Babel Tower 两个具名日期冲突见下。 |
| SRC-BAIDU-ERNIE | [旧技术博客路径](https://ernie.baidu.com/blog/zh/)呈现新版主页；[百度供稿发布原件](https://www.prnewswire.com/news-releases/baidu-unveils-ernie-4-5-and-reasoning-model-ernie-x1--makes-ernie-bot-free-ahead-of-schedule-302402490.html)把 4.5/X1 界在 03-16；其余历史技术目录未恢复。 |
| SRC-XIAOMI-MIMO | 不适用：[官方季度材料](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)给首个 MiMo 推理模型 2025-04，本窗尚无该产品线公开项。 |
| SRC-MINIMAX | [Director 原件](https://www.minimax.io/news/01-director)标 03-03，未披露可复用机制和对照，独立排除；[MiniMax-01](https://www.minimax.io/news/minimax-01-series-2)标 01-15。[中文研究博客](https://www.minimaxi.com/blog)迁移，[Agent Tech Blog](https://agent.minimax.io/docs/techblog)重定向到当前 Code 研究页，均未提供本窗历史切片；不作全源无命中判断。 |

## Seed 同实体与按需日期冲突

- **FlexPrefill（New #175）：** [Seed 02-28 官方稿卡](https://seed.bytedance.com/en/public_papers/flexprefill-a-context-aware-sparse-attention-mechanism-for-efficient-long-sequence-inference)与 [arXiv v1](https://arxiv.org/abs/2502.20766v1)同题、同五位作者、同完整摘要和两条核心机制。稿卡所谓 Download PDF 实际目标是 `https://arxiv.org/abs/2502.20766`，即未锁版本的题摘入口，随后才可取 v1 PDF；它不是 Seed 独立托管且定版的 PDF。卡面日期与 arXiv 提交日相同，未找到字段映射或当期稿卡快照，不能断言它只是提交字段，也不能认证 02-28 同全文已可取；它是早于本窗的官方同核心旁证。[ICLR 官方 proceedings PDF](https://proceedings.iclr.cc/paper_files/paper/2025/file/03645743ea35690f30d795d6bac149a5-Paper-Conference.pdf)是独立文件载体，首页与核心相符；当前可取不等于历史日期。官仓 [Releases](https://github.com/ByteDance-Seed/FlexPrefill/releases)目前未见 release，[具名 ICLR forum](https://openreview.net/forum?id=OfjIlbelrT)要求验证，未绕过。03-03 只能定为 arXiv New，不定为全球首次公开。可由窗前官方稿卡快照、带公开标记的早期会议附件或明确链接同核心的官仓公开事件定点解决；单独提交时间、论文接受或仓库提交不裁决。
- **Babel Tower：** [Seed 03-03 稿卡](https://seed.bytedance.com/en/public_papers/the-rise-and-down-of-babel-tower-investigating-the-evolution-process-of-multilingual-code-large-language-model)的作者及核心与 [arXiv v1](https://arxiv.org/abs/2412.07298v1)相同，v1 [DOI](https://api.datacite.org/dois/10.48550/arxiv.2412.07298)已有 2024-12-11T03:03:27Z 的登记上界。[v2](https://arxiv.org/abs/2412.07298v2)于 03-03 06:33:49 UTC 提交，晚于当日官方榜快照，常规公告最早 03-04 北京时间；稿卡没有 v2 专有的明确公开正文，不能把同核心稿卡或修订提交作本窗候选。只在取得可核的 03-03 官方 v2 精确全文、且显示实质变化时重开。
- **CogView4（Z.ai）：** [作者官仓中文发布记录](https://github.com/zai-org/CogView4/blob/main/README_zh.md)标 2025-03-04，作者在[官方账号发表的转载载体原件](https://developer.volcengine.com/articles/7478518869519237161)页面机读 `datePublished=2025-03-06T03:26:35.000Z`，也不在本窗。相对地，[模型平台元数据](https://huggingface.co/api/models/zai-org/CogView4-6B)显示仓库 03-03 12:19:58Z 创建、现在公开，[同窗 13:14:18Z 的固定文件树](https://huggingface.co/zai-org/CogView4-6B/tree/fb6f57289c73ac6d139e8d81bd5a4602d1877847)已有主模型、编码器和 VAE 权重分片；[首个可见讨论](https://huggingface.co/zai-org/CogView4-6B/discussions/1)为 03-04 05:07:23Z。分别记录创建、完整内容存在与实际公开；目前公告处置在本窗之外，不以当前可读历史文件树倒推 03-03 公众可取。重开只接受作者当日可复查发布、平台可见性历史或当日公开存档。
- **TRAE 中国版（Seed 邻接产品的代表排除）：** [豆包 MarsCode 预告原件](https://developer.volcengine.com/articles/7477422784222593050)写预定 03-03；其[团队上线正文](https://developer.volcengine.com/articles/7478002487048273929)的页面机读发布时间是 03-05 03:20:51Z，不能把文中「今日」倒填。正文是地区版本、现成模型选配、IDE 功能和获取路径，没有 03-03 新模型、Agent 契约或匹配对照，排除为研究候选（不依赖是否已上线的精确时刻）。
- **实际按需其他：** [DeepEP 现有 Releases](https://github.com/deepseek-ai/DeepEP/releases)可见 09-16 v1.2.1；[DeepGEMM Releases](https://github.com/deepseek-ai/DeepGEMM/releases)可见最早 09-29 stable v2.1.0。页面 HTML `datetime` 提供年份，不把相对显示当日期；均未覆盖本窗，历史 API 403。无其他具名按需触发，未扩扫。

## 补查具名结果

- New #4、#89、#90、#189、#244、#284、#320、#412 已用原榜与精确 v1 处置，见 [日报第 3–4 节](../../04/README.md#3-候选与判断)。其中较早提交的 Pause-tuning 仍以官方 New #4 为本次 arXiv 公告观察点；没有拿提交日期代替公开日。
- New #302 [Beyond Words v1 §3–5/Figs. 3–5](https://arxiv.org/html/2502.21030v1#S5)：仅见 Shakespeare/nanoGPT 的训练损失，以及作者关于变大模型的外推。未给出独立的推理任务和资源匹配证据来区分多加容量、复用状态与推理能力；不计为设计反证或新候选。独立排除复核可直接检查该对照。
- New #120 [Gungnir v1 §4.2/Table 2](https://arxiv.org/html/2502.20650v1#S4.SS2)：两种检测器在该测试中失败，只是窄失败观察；没有新的防御分支、正常样本对照或跨掩盖因素的校准，不能扩大为一类图像检测器失效。New #258 [Freeze Training v1](https://arxiv.org/abs/2502.20952v1)的 §4–5 测局部适配下行为失稳，未提供具独立验收的防御方案或可分离的因果控制。两项进入具名安全信号排除复核；不记录诱发流程，也不以“不在正文”代替核对。
- New #386 [Multi-step GD with CoT](https://arxiv.org/abs/2502.21212v1)：现 [ICLR proceedings 正文](https://proceedings.iclr.cc/paper_files/paper/2025/file/da3d4d2e9b37f78ec3e7d0428c9b819a-Paper-Conference.pdf)确为同一核心，中心是限定线性回归中，一层线性 Transformer 用 autoregressive 中间状态复用单步更新，不推广到通用推理；[具名论坛](https://openreview.net/forum?id=r3DF5sOo5B)旧附件的公开条件未核。暂不定为本窗新增；需本窗前有时间戳的同核心原件，或有公开时间的版本链显示 03-03 首次有该结果。

受阻目录与归属保留只限上面实际范围。历史全文、目录或发布事件后来出现时，仅重开对应来源或实体；不据这部分欠缺写负面全覆盖，不需要遍历更宽机构历年记录。
