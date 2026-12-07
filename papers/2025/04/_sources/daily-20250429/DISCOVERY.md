# 2025-04-29 Daily：原榜、首批准入与来源停点

作者：Codex。唯一窗口为北京时间 2025-04-28，即 UTC `[2025-04-27T16:00:00Z, 2025-04-28T16:00:00Z)`。不跑当前日报、Weekly 或 Catchup，不访问用户暂停的混元，不绕过访问限制。旧候选不改日期；无 Books/State 写入。

## arXiv 原榜与时界

- [周一 CS 原榜](https://web.archive.org/web/20250428050542id_/https://arxiv.org/list/cs/new)本轮重新实取 HTTP 200，1,915,307 B，与提供的 `/private/tmp/aisd-author-0427-mon` 的 SHA-256 `d6a7eae671245e307c2bd1afd8772774e11854627907d01c88e2bedf8653051f` 相同。标题 Monday, 28 April 2025，独立用 HTML 的三段 `dl/dt` 复算 357 New（#1–357）、39 Cross（#358–396）、252 Replacement（#397–648）。UTC 捕获 05:05:42 是北京 13:05:42，只认证当日榜非首次分钟。
- 定点重读[周日后段旧档](https://web.archive.org/web/20250427153250id_/https://arxiv.org/list/cs/new)对应本机 `aisd-0428-arxiv-sun-late.html`：2025-04-27 15:32:50Z（北京 23:32:50）仍是 Friday, 25 April，377/42/244。[当时官方公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)的 Sunday 20:00 EDT 对应北京 04-28 08:00，正式依据仍是周一实际原榜。旧档只校时界，不借旧日候选。
- 同档按 low-bit/activation、serving、推理轨迹、视觉压缩，再按视听表征、VLA、Agent/RAG、训练理论和并行／编译补题摘；[收口补检](#同一原榜的具名补检)记录触发词和最后核到的材料，不把 648 条排成逐篇任务。

## 首批准入校准

下列为作者从原榜完整题摘得出的具体准入问题和拟分；不是正式证据通过，也不预判 Books。

| 原榜与精确 v1 | 可改变的选择与独立读点 |
| --- | --- |
| New #47 [Token Sequence Compression](https://arxiv.org/abs/2504.17892v1) | 拟 2+2+2=6、标准。视觉压缩不必只靠 top-k 与 attention 分，聚类后按组聚合可能保留不同空间证据；核匹配保留比例、实际表示插点、定位任务反退和聚类成本。候选 owner Ch23。 |
| New #99 [Streaming, Fast and Slow](https://arxiv.org/abs/2504.17999v1) | 拟 2+2+2=6、标准。把实际生成与用户可消化的流速分账，考虑按内容复杂度主动调整节拍；须辨浏览端显示节拍、真实后端暂停/让出容量与作者估算，不能把读取速度等同实际算力节省。候选 owner Ch56。 |
| New #176 [EcoServe](https://arxiv.org/abs/2504.18154v1) | 拟 3+2+2=7、深入。普通以太网下，不必在同实例实时干扰和跨实例强制搬 KV 之间二选一：实例内沿时间分 P/D，多个实例错峰持有 prefill 窗口。核宏实例的调度位置、各模式 SLO 与资源分母、轻负载或过载反侧。候选 owner Ch55。 |
| New #223 [Efficient Single-Pass Training for Multi-Turn Reasoning](https://arxiv.org/abs/2504.18246v1) | 拟 3+2+2=7、深入。将当前轮推理目标与后续轮允许读取的简化历史同时放进一次训练，靠复制响应位置并显式限制注意力；核间接可见性、位置及监督分母等价、长对话和实际训练费用。原榜无 HTML 键，已实取[精确 PDF](https://arxiv.org/pdf/2504.18246v1) 154,840 B。候选 owner Ch29，Ch14 是 mask 消费者参照。 |
| New #300 [BitNet v2](https://arxiv.org/abs/2504.18415v1) | 拟 3+2+2=7、深入。权重原生低比特并不能覆盖激活异常；把可组合的旋转和原生 4-bit 激活训练绑定，核 8-bit 匹配、4-bit 反退、和矩阵消费的低位真实性；不能以计算量模型代实测。候选 owner Ch49，需与 Ch14 数值边界比差。 |
| New #324 [Fast-Slow Thinking for LVLMs](https://arxiv.org/abs/2504.18458v1) | 拟 2+2+2=6、标准。自适应长短不是全局固定长度限额：把问题难度代理用于训练奖励／KL，保简短答案和困难任务质量各验。需核同底座、评价生成预算、训练阶段、困难子集及不独立归因。候选 owner Ch33。 |

### 代表性排除

- New #24 [EduBot v1](https://arxiv.org/abs/2504.17824v1)：完整题摘给递归提示、讲解与有限人介入的作业开发过程；其 20 个场景及时间未隔离新执行、验证或可靠性机制，是真应用但目前不增加主线设计选择。若正文有单独可归因的失败恢复对照，再定点开，不因教育标签机械拒绝。
- New #84 [PharmaSwarm v1](https://arxiv.org/abs/2504.17967v1)：完整题摘的贡献是药物发现特定工作流，跨代理调度说法没有可迁移的新执行权限或条件对照；属于暂缓的 AI for Science。不记录化学／生物实现，不将该理由扩到一般 Agent。

## 具名同核与未决

- Cross #388 [Kimi-Audio exact v1](https://arxiv.org/pdf/2504.18425v1) 与 [窗前归档的作者技术 PDF](https://web.archive.org/web/20250425164501id_/https://raw.githubusercontent.com/MoonshotAI/Kimi-Audio/master/assets/kimia_report.pdf) 均实际取得（2,711,565／2,433,108 B；SHA-256 `b0242652500385de781a0d36d048425518f679c15042037738a8bb513233ea66`／`8928bbfc59d21811a2ecdbaabe277763973aa3ff761682efb8c614bc6fc77666`）。PDFKit 逐页提取，p2–26 归一文本逐页相同；p1 去掉 arXiv 版本标识后唯一差别为 `12.5hz`／`12.5Hz`。这是技术文本同核证据，不主张版式或二进制相同。Web Archive 抓档 04-25 16:45:01Z（北京 04-26 00:45:01）早于本窗，是公开上界而非精确首发。Cross 不重收已公开技术主体，不重收已另有处置的 Base 权重，不改旧归属。
- MiniMax MCP [精确对象](https://github.com/MiniMax-AI/MiniMax-MCP/commit/bb7a79cd77f25085fb77722e67d3e6a7825760f4) 的作者／提交字段为北京时间 04-28 14:32:21／14:33:41，是版本线索，不是公开时刻。[项目 Releases](https://github.com/MiniMax-AI/MiniMax-MCP/releases) 实页未给该对象独立的本窗发行时间；辅助 Releases API 返回 403，未重试。[PyPI 官方发行数据](https://pypi.org/pypi/minimax-mcp/json) 相邻轮子 `.13`、`.14` 分别上传于北京 04-21 19:55:48、04-30 12:25:15，同版 sdist 紧随；本窗没有这个项目的 PyPI 上传。这个停点不声称 GitHub 当时不可见；只凭 commit 不纳入，回查条件是带窗口时间的公开发行、标签公开记录或足以证明本窗首公开的官方归档。
- 具名替换已实取 [十一组精确版本对](REVISIONS.md)：六项有实质差分进入候选，五项版面、口径说明或同机制替换不重列；独立需核实际版本差分，不核全宽榜。

## 第二批主题筛选

在同一档 New/Cross 对视觉/具身、检索/评测、训练理论和并行主题补相关题目。补做一轮 Transformer、vision-language、flow matching、RAG、retrieval、representation、reward、parallel、compiler 及同义标题索引，再加已知具名条目（不是以正则定取舍）；定位后读下列完整原榜题摘。这里是拟准入与需检条件，尚未进正式候选表。

| 原榜 | 理由及作者拟分档 |
| --- | --- |
| New #17 [Subject-driven Video Generation](https://arxiv.org/abs/2504.17816v1) | 2+2+2=6。身份来自图像训练、运动继承基座及无标注视频；核随机图像 token 消融、身份与运动的独立测量，不当已证明通用解耦。 |
| New #52 [Task and Skill Planning](https://arxiv.org/abs/2504.17901v1) | 2+2+2=6。层级规划不再要求每项技能都是一条运动学轨迹，改以交互接口接闭环已训练技能；原文说机器人实验进行中，核接口定义与已有验证的边界。 |
| New #122 [RAG LLMs are Not Safer](https://arxiv.org/abs/2504.18041v1) | 3+2+2=7，只核防御。模型和检索材料各自达标仍不推出组合安全，核共同选择人口、reference/judge 与端到端执行前验收；不采用攻击设置或复现步骤。 |
| New #129 [DREAM](https://arxiv.org/abs/2504.18053v1) | 2+2+2=6，安全证据仅定点加深。训练与评估分开标跨模态联合风险和无害可答性，核未付出的泛化条件及是否控制过拒；不采用攻击或规避实现。 |
| New #139 [PropRAG](https://arxiv.org/abs/2504.18070v1) | 3+2+2=7。离线以命题构图，在线无生成器的检索段用 beam 走多跳；核同样候选/跳数预算，分别算离线构图、线上检索和最终生成。 |
| New #159 [Mirage of Hallucination Detection](https://arxiv.org/abs/2504.18114v1) | 2+2+2=6。检测指标对不同生成器、领域和解码方式可能得出不同行为结论；核逐切片人评参照，不能把汇总指标作为模型或解码换代的单一闸。 |
| New #160 [Think, Prune, Train, Improve](https://arxiv.org/abs/2504.18116v1) | 2+2+2=6。拟入点不是“正确轨迹反哺”本身，而是同族不同容量、自采数据量与迭代轮次的条件对照；核质量筛选、生成成本与无增益/反退单元。若原件无独立比较再改判。 |
| New #201 [Gradient Descent as Shrinkage](https://arxiv.org/abs/2504.18207v1) | 2+2+2=6。把学习率与迭代预算同 Jacobian 频带联系起来，激活单调性限制解释；框定一维浅层及近似区间，不能因无 LLM 实验排除理论贡献。 |
| New #211 [Pleias-RAG](https://arxiv.org/abs/2504.18225v1) | 2+2+2=6。小模型训练将逐字引用和多语检索上下文放进目标，而不只事后标来源；核正确引用与回答正确分别如何计分，防止直接把引用率当事实真值。 |
| New #222 [DualRAG](https://arxiv.org/abs/2504.18243v1) | 2+2+2=6。将逐步查询与证据状态更新拆成不同受训职责，核与“反复再问”控制以及 oracle 的可比性，不从单局准确率宣布一般流程优势。 |
| New #293 [HRScene](https://arxiv.org/abs/2504.18406v1) | 2+2+2=6。合成固定答案区域、改变干扰块位置，能测高分辨率弱位置和中部丢失，而不只扩充榜单；核输入 resize/裁块和存在信息条件，不跨模型直接归咎同一 encoder。 |
| New #318 [NoiseController](https://arxiv.org/abs/2504.18448v1) | 2+2+2=6。多视角视频将场景前后景和共享/残差噪声分开，允许分别核一致性与变化代价；核双去噪支路归因和算量，不把生成画质变成世界状态一致。 |
| New #322 [Pseudo-Asynchronous Local SGD](https://arxiv.org/abs/2504.18454v1) | 3+2+2=7。改变 Local SGD/DiLoCo 的同步合同以容许更长间隔，兼有收敛条件；核实线程/更新协调、匹配预算、实际波动与小模型下的结论边界。 |
| New #332 [Action Flow Matching](https://arxiv.org/abs/2504.18471v1) | 2+2+2=6。在线动力学失配时改变采集侧的动作提案，而非只回放或换规划器；仅核作者声明的受控适应与回放边界，不做实际控制部署。 |
| Cross #390 [Multi-View Representation Generalization](https://arxiv.org/abs/2504.18455v1) | 2+2+2=6。分布式观察并非必然去冗余：联合 prior 的可编码性及独立编码约束可能偏向共享信息；核 MDL 界和实验假设，不当一般多模态融合定理。 |

本批代表排除：New #204 [Dynamic Memory Management on GPUs with SYCL](https://arxiv.org/abs/2504.18211v1) 的核心为现有 Ouroboros 迁移到 SYCL、比较 CUDA/Intel 后端；题摘未提出新的分配、碎片或跨流正确性机制或模型路径，不因系统规模小排除，有具名、可归因的新分配合同可重开。Cross #396 [Distributional Perturbation Extrapolation](https://arxiv.org/abs/2504.18522v1) 题摘的可辨识性清楚，但命题依赖其学科干预/测量问题；尚未将其作为通用模型训练/部署的可归因设计证据，不采生物实现。两项排除均需抽检。下一步只办这些具名原件和对相同理由敏感的近端材料，不把未抽取条目变队列。

## 同一原榜的具名补检

继续使用本日同一份 CS 原榜。New/Cross 按实际 `dl/dt` 原编号，补查 learned sparse / retrieval、multimodal translation / audio(-visual) / composed、policy / reward 相关标题的完整题摘。Replacement 只补 DMA / compute overlap、ternary / FPGA、zero-shot quantization、representation / neural collapse、failure detection 和 conformal / UQ 六个具体信号的精确版本对，停在 #434/#502/#538/#549/#597/#631。域外声学 PDE、人员排班和量子算法不作逐项流程；只增一条音频范围抽样。没有复跑 Catchup 或扩到别日。

| 原榜／已取精确正文 | 作者证据与处置 |
| --- | --- |
| #32 [CaRL](https://arxiv.org/html/2504.17838v1) | 2+2+2=6，标准。§3/Table 3 特权观测下 CARLA 模拟，mini-batch 256→1024 时旧 shaped reward 的 DS 为 34±7→2±2，完成度为主的方案为 21±11→38±3。Table 4 再扩规模也同时改变样本数/mini-batch，不把它当单变量或真实道路安全。仅报告：`TRAIN-PPO` 的条件反证，奖励与 PPO batch 需要联验，不新增实车控制或统一奖励规则。 |
| #94 [From Mapping to Composing](https://arxiv.org/html/2504.17990v1) | 2+2+2=6，标准。§3 先学图像到 pseudo-word，再用合成编辑三元组教同一文本模型消费 pseudo-word 和修改指令。Table IV CIRR R@1：仅映射 26.10、仅组合 25.22、联合 29.16；Table X 合成源不同（87k/32k）也改样本质量，不能推纯粹的规模优越或无监督。仅报告：`MULTIMODAL-REPRESENTATION` 的局部表示/消费错配，不把两阶段复制为通用接口。 |
| #105 [Memory Reviving, Continuing Learning and Beyond](https://arxiv.org/html/2504.18012v1) | 2+2+2=6，标准。§4.3/Table 3 分别固定标准 Transformer decoder 或 encoder，替换另一侧；架构、参数量和预训练并非一个变量。§4.4/Table 4 英德 Qwen2.5-0.5B 从有图到无图，Test2016 BLEU 98.7→98.9，视觉消歧 CoMMuTE BLEU 30.0→29.8（原 HTML 中有图 `fa-check`、无图 `fa-times`）。只报总体译文分数与视觉消歧的反向对照，不宣称任意 decoder 比 encoder 好。Books 仅报告，`MULTIMODAL-REPRESENTATION`。 |
| #173 [Leveraging Decoder Architectures for Learned Sparse Retrieval](https://arxiv.org/html/2504.18151v1) | 2+2+2=6，标准。§4/Table 1 在 MS MARCO dev 未微调时 FlanT5 多 token 扩词 RR@10 1.30，去扩词 3.67，仍低于 BM25 18.8；§5/Table 4 的 DistilBERT 与 FlanT5-base 前两行同训 600k 步，RR@10 同为 36.8。该表 FLOPs 列的 4.0／2.8 是 query–document 平均词项重叠数（效率代理），不是训练开销、实测 FLOPs 或线上墙钟。沿用文献 BM25，并非等成本新重跑；不将生成 LLM 当免训练扩词器。仅报告，`AGENT-RAG` 的训练/稀疏表示边界。 |
| #239 [Seeing Soundscapes](https://arxiv.org/html/2504.18283v1) | 2+2+2=6，标准。§3/Fig. 3 把混合声先拆再交给图像生成，混合/分别产图是两个视觉任务，不是恢复同一真实视觉场景。§4/Table 1 A2A 单项的 CRS 0.11±0.12，叠 A2V 回落为 0.09±0.11，不能把作者约 7 个百分比点的差当稳健可辨真或可加性；用原表的小数读值而不声称显著性。官方注记 2024-11-15 为 CVPR 提交，未作公开版本日；本日为原榜公告。仅报告，`MULTIMODAL-REPRESENTATION`。 |

音频范围抽样：#153 [Tracking Articulatory Dynamics in Speech](https://arxiv.org/abs/2504.18099v1) 的完整题摘给固定权重的 BiLSTM-CNN 跨语料发音部位回归，没有针对通用音频表示或训练/推理系统的可归因新选择，保存代表排除。不是按任务样本少、不会服务于通用语音模型而否定研究价值。
