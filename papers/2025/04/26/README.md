# Daily Research — 2025-04-26

**规范：** V3
**窗口：** 2025-04-25 ～ 2025-04-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T07:00:30+08:00

## 1. 结论

已恢复本窗 arXiv 原始公告并完成有界主题切片。独立抽检纠正两项原排除，共 22 项：18 个新作、4 个重要修订（不重评），14 项标准、8 项深入。Sailor、Sparse Frontier 与 UCCL 三处整合均通过独立写后；其余 4 项已有覆盖、15 项仅报告。整日独立复核通过，未能定日或取到当期原件的项按 §5 保留。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-ARXIV | [Friday 原榜](../_sources/daily-20250426/DISCOVERY.md#arxiv-原始公告)，377 New / 42 Cross / 244 Replacement；[原榜主题、Cross 标题及具名修订](../_sources/daily-20250426/DISCOVERY.md#原榜具名续筛与三项修订差额) | 已检查 | 限实际原榜主题范围和具名版本；不把 663 条当逐篇审阅队列 |
| SRC-OPENAI | [实际官 RSS 与次日 Research 实档](../_sources/daily-20250426/DISCOVERY.md#机构窗口的实际发现) | 已检查 | 限两实际切片 |
| SRC-ANTHROPIC | 历史 News、SDF 具名页，以及 [Engineering 当期邻近正文与索引](../_sources/daily-20250426/DISCOVERY.md#来源补核与可交接的停止点) | 受阻 | 当期 Research/Engineering 的实际可读历史目录未恢复，不以现页首页认定零命中 |
| SRC-GOOGLE-AI | 04 月 Research Blog、DeepMind Publications p2、Blog p7 与具名 Music AI Sandbox 原文；[Google Research Pubs 05-04 实档](https://web.archive.org/web/20250504055331id_/https://research.google/pubs/)有 15 张真实卡 | 受阻 | Pubs 实档卡片无日粒度，仍缺 04-25 可定日切片；不能以年级筛选或 DeepMind 代替 |
| SRC-META-AI | FAIR p8 的 24 个论文卡链接及 [ReasonIR](https://ai.meta.com/research/publications/reasonir-training-retrievers-for-reasoning-tasks/) 04-25 卡 | 受阻 | [ReasonIR 同版正文或制品当窗公开](../_sources/daily-20250426/DISCOVERY.md#来源补核与可交接的停止点) 不由卡片、事后实档或提交字段确认 |
| SRC-QWEN | [相邻技术卡与 Qwen3 官文](../_sources/daily-20250426/DISCOVERY.md#机构窗口的实际发现) | 已检查 | 限具名相邻切片 |
| SRC-DEEPSEEK | 官方 Research 当前界面、[API 更新史](https://api-docs.deepseek.com/updates/#date-2025-03-24) 的 03-24 / 05-28 相邻更新及 V3 Releases | 已检查 | 只盖这三处实际切片；新版首页不能代表全部旧技术目录 |
| SRC-MOONSHOT | [平台相邻切片与 Kimi-Audio 同核日期](../_sources/daily-20250426/DISCOVERY.md#来源补核与可交接的停止点)，定点复用邻日已独立核原件 | 受阻 | Kimi-Audio 04-25 / 04-26 两种一手日期无法收敛，不再普通复跑 |
| SRC-TENCENT-HUNYUAN | 用户停查，未访问 | 受阻 | 不替代、不重试；仅用户解除后重开 |
| SRC-ZAI | 官方 Research 未取可读结果；GLM-4 官仓 04-14 / 07-02 具名声明及当前 API 列表 | 受阻 | [旧 Research 日级原件](../_sources/daily-20250426/DISCOVERY.md#来源补核与可交接的停止点)未复原，不替其报零 |
| SRC-BYTEDANCE-SEED | [实际论文、Blog 分页与 ShadowKV 原卡](../_sources/daily-20250426/DISCOVERY.md#机构窗口的实际发现) | 已检查 | 限实际时序分页，新请求仅元数据，卡片不是模型首发 |
| SRC-BAIDU-ERNIE | Create 2025 当日原文、旧 Blog 返回的新版首页、ERNIE Releases | 受阻 | 有 4.5 Turbo / X1 Turbo 发布事实；[旧目录或可复查设计差异](../_sources/daily-20250426/DISCOVERY.md#来源补核与可交接的停止点)未恢复，价格非技术证据 |
| SRC-XIAOMI-MIMO | 官方开源时间线、MiMo 最早具名技术材料与 HF 边界、MiDashengLM 具名官仓及年报 | 已检查 | MiMo 所核文件在窗后；MiDashengLM 粗月卡不覆盖 08-04 初版原件；不以两型号推全站 |
| SRC-MINIMAX | [实际 MCP PyPI、Speech 02、三现行 Research 入口](../_sources/daily-20250426/DISCOVERY.md#来源补核与可交接的停止点) | 受阻 | 仅核实具名发布与当前重定向，当期中英文技术目录仍缺 |
| SRC-OPENREVIEW | ICLR 官方日期与 Google 两具名日程；[Hidden State Matching 官方论文集 PDF](https://proceedings.iclr.cc/paper_files/paper/2025/file/2fb462e23667ad5e6471a4e9af8e4774-Paper-Conference.pdf)已读 | 受阻 | [精确论坛](https://openreview.net/forum?id=IcVSKhVpKu)进验证页，不重试；官方 PDF 与海报不能给同版首公开日期 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Backslash](https://arxiv.org/html/2504.16968v1) | 2025-04-25 | 把参数率代理纳入任务训练，编码另做；2 + 2 + 2 = 6 | 标准完成 | 仅报告：平均码长与可执行模型内存不是同一对象 |
| [(Im)possibility of Automated Hallucination Detection](https://arxiv.org/html/2504.17004v1) | 2025-04-25 | 给出固定生成集合在正例枚举、全域带标注枚举下的不同可识别条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：形式 oracle 不提供实际评测真值或停止证书 |
| [Sailor](https://arxiv.org/html/2504.17096v1) | 2025-04-25 | 异构 GPU、跨区拓扑、并行配置和资源费用联合进入同步训练计划；2 + 3 + 2 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 地域布置](../../../../books/part-04-training-system/36-distributed-training.md#L2458) |
| [MCAF](https://arxiv.org/html/2504.17213v1) | 2025-04-25 | 从片段到帧细筛，围绕锚帧扩张，由回答置信触发再读；2 + 2 + 1 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 长视频回读](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#长视频从固定输入窗口走向可回读的视觉记忆) |
| [HMI](https://arxiv.org/html/2504.17449v1) | 2025-04-25 | 局部领域激活查表与任务 adapter 分驻，按实例换入；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测 PLM 层构造和负载不足以改多租户隔离合同 |
| [L3 DIMM-PIM](https://arxiv.org/html/2504.17584v1) | 2025-04-25 | decode MHA 与 KV 下沉，配合重布局和跨设备调度；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54 异构近数据](../../../../books/part-05-inference-system/54-gpu-memory.md#从单设备-hbm-到异构近数据与池化状态)；实现点留报告 |
| [Energy Considerations of LLM Inference](https://arxiv.org/html/2504.17674v1) | 2025-04-25 | 测 GPU 能量，再按输入/输出分布估离线分批成本；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-COST` [Ch70 实际负载与利用率](../../../../books/part-06-ai-infrastructure/70-cost.md#utilization-应由实际负载推出而不是由计算器假定) 及 GPU/主机边界 |
| [The Sparse Frontier](https://arxiv.org/html/2504.17768v1) | 2025-04-25 | 同总计算量比较更大稀疏与更小稠密模型，分阶段核质量反侧；2 + 3 + 2 = 7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 同阶段算量选择](../../../../books/part-02-model/22-long-context.md#L279) |
| [Ordered AR](https://arxiv.org/html/2504.17069v1) | 2025-04-25 | 抽取视觉 patch 次序再微调同一模型；2 + 2 + 2 = 6 | 标准完成 | 仅报告：视觉码本与选位对照 |
| [MIRAGE](https://arxiv.org/html/2504.17137v1) | 2025-04-25 | 固定混合试验与实际检索分别评价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控混合与检索分母不同 |
| [NeuS-E](https://arxiv.org/html/2504.17180v1) | 2025-04-25 | 失败子命题定位与后缀重生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同源评价与编辑代价 |
| [UCCL](https://arxiv.org/html/2504.17307v1) | 2025-04-25 | 分开 host transport 控制与 NIC 数据路径；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 传输控制](../../../../books/part-04-training-system/36-distributed-training.md#L437) |
| [LiveLongBench](https://arxiv.org/html/2504.17366v1) | 2025-04-25 | 分 KV 降精度与转写删减；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定数据、任务及压缩人口 |
| [Dynamic Generative Retrieval](https://arxiv.org/html/2504.17519v1) | 2025-04-25 | 多块复用旧 PQ ID 约束新文档；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定索引设计与取舍 |
| [Grounded Reasoning](https://arxiv.org/html/2504.17665v1) | 2025-04-25 | 可执行、答案正确和是否使用规则分别验收；2 + 2 + 1 = 5 | 标准完成 | 仅报告：结构标签不能证明内部机制 |
| [EnVAE](https://arxiv.org/html/2504.17622v1) | 2025-04-25 | 样本能量分数及平方端点反证；2 + 2 + 2 = 6 | 标准完成 | 仅报告：分布边界与任务对照 |
| [Step Selection：SD 3 扩展](https://arxiv.org/html/2504.17525v1) | 2025-04-25 | 同核新增 SD 3 读出和时点对照；重要修订，不重复评分 | 深入完成 | 仅报告：特定生成器、采样器和读出 |
| [AIME-NoB v2](https://arxiv.org/html/2404.18896v2) | 2025-04-25 | 仿真反侧、费用与新条件论证；重要修订，不重复评分 | 深入完成 | 仅报告：仿真反侧，不采用 EKB 上界 |
| [MAS v4](https://arxiv.org/html/2501.06164v4) | 2025-04-25 | 补评估方法而未新添图像或结果；重要修订，不重复评分 | 深入完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5 读出与机制](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从可读出到机制证据应逐级变强) |
| [NACD v2](https://arxiv.org/html/2504.09818v2) | 2025-04-25 | 补三种子、低数据比例与 Dolly 对照；重要修订，不重复评分 | 深入完成 | 仅报告：有限数据比例与代价 |
| [Dynamic Superblock Pruning](https://arxiv.org/html/2504.17045v1) | 2025-04-25 | 用父块及子块的贡献上界分别停止搜索；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定稀疏索引的保序布局与成本 |
| [DeepDistill](https://arxiv.org/html/2504.17565v1) | 2025-04-25 | 同 72B 的学习率对照限定长推理 SFT 配方；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两个受测学习率不能定义通用最佳值 |

[首批作者证据](../_sources/daily-20250426/EVIDENCE.md)、[后续新作](../_sources/daily-20250426/NEW_STAGE2.md)、[四项版本对照](../_sources/daily-20250426/REV_STAGE2.md)与[独立分项回执](../_sources/daily-20250426/INDEPENDENT_STAGE2.md)。重要修订不改变早稿归属。

## 4. 证据与知识整合

### [Backslash](https://arxiv.org/html/2504.16968v1)

训练时把权重分布的率代理加到任务失真上；量化、频次映射和熵编码发生在训练后。[Table 4](https://arxiv.org/html/2504.16968v1#S5.T4) 的 BERT 在同 10-bit 固定长度对照下，EG 平均码长 7.31→2.64 bits，准确率 93.63%→92.59%。Ch28 已要求区分训练质量和运行时可执行性；不把平均码长当完整存储、训练显存、部署速度或无损结论。

### [(Im)possibility of Automated Hallucination Detection](https://arxiv.org/html/2504.17004v1)

检测的是固定生成集合是否包含在未知真语言中。候选族的成员查询不等于真语言 oracle。[Thm. 2.1](https://arxiv.org/html/2504.17004v1#S2.Thmtheorem1) 下仅正例的极限检测与极限识别等价；[Thm. 2.3](https://arxiv.org/html/2504.17004v1#S2.Thmtheorem3) 要最终覆盖整个可数域的带标签枚举，不是少数负例就足够。没有已知有限停止时刻；不以定理替代 Ch66 的独立真值和 Unknown 责任。 §3.2 印出的 `1{w∈G}=y` 不能按字面作为判定条件：当 `G` 严格小于 `K` 时，`K\G` 的正例即为反例。这里只用完整真标签枚举中见到 `G` 内负例才否定的规则。

### [Sailor](https://arxiv.org/html/2504.17096v1)

用每类 GPU 和消息尺寸的 profile 估峰值与迭代时长，在节点内 TP、同地域 DP、跨地域 PP 的约束下搜索。OPT-350M 异构实机的平均迭代预测误差 4.5%，不是所有规划结果的误差界；另一算例可用 128 A100 + 128 V100 时却只选 A100。搜索时间不含通信组重建、重分片与 checkpoint 恢复。Ch36 只补保持同步更新约定的地域和并行方式选择；见[实际写后](../_sources/daily-20250426/INDEPENDENT_BOOKS.md#sailorch36实际-post-通过)。

### [MCAF](https://arxiv.org/html/2504.17213v1)

粗选 clip 后用跨模态相似度细找帧，再从锚帧做时序扩张；低置信继续复查，高置信也可能错停。[Table I](https://arxiv.org/html/2504.17213v1#S4.T1) 作者行印作 CLARF，按正文称 MCAF。EgoSchema 为 73.4 对表中最高基线 68.2，NExT-QA 平均仅 75.8 对 75.6；不把异配置差额归单个组件。Ch23 已有粗找、密读、停止和错首区/漏帧边界；不增书稿。

### [HMI](https://arxiv.org/html/2504.17449v1)

领域定长 n-gram 的低层近似激活在主存查表，缺项回 root；任务 adapter 按实例换入，与共享上层分开。[Table 2](https://arxiv.org/html/2504.17449v1#S7.T2) 的万实例使用合成租户人口、以主存存放实例参数，不是全部 GPU 常驻或万并发。全数据任务得分 0.7929 对 BERT-dedicated 0.8034；hGPT 的 OPT-125M 服务对照不由 8B 层适配实验外推。Ch71 已有复用身份与使用权限分账，不改书。

### [L3 DIMM-PIM](https://arxiv.org/html/2504.17584v1)

GPU 保留权重、投影和 prefill attention，PIM 主存承接 decode MHA；K score 与 V context 需不同映射，用 rankset 和交错子批隐藏部分传输。真实请求轨迹驱动基于 DGX-A100 参数的模拟，最高 6.1× 分母为模型中的 HBM-PIM；不是实 DIMM-PIM/GPU 测量，也不外推到 GQA/MQA 或 TTFT。Ch54 已区分容量、可兑现带宽和重叠的成本。

### [Energy Considerations of LLM Inference](https://arxiv.org/html/2504.17674v1)

NVML 量的是 GPU，输入/输出长度二维上取桶按满批估离线工作负载，排除输入 >8K、输出 >512，不保到达顺序与队列。原文在 batch 128 的 speculative 配置用能比自回归高 25.65%；增 TP 卡数也可降延迟、升总 GPU 能量。[Table 4](https://arxiv.org/html/2504.17674v1#S4.T4) 百分数是偏离理论值，不是跨后端直接节省百分点。Ch70 已区分真实负载、SLO、GPU 与主机计量边界。

### [The Sparse Frontier](https://arxiv.org/html/2504.17768v1)

Qwen2.5 BF16 上，32K 未出现 7B 与 14B 的等 FLOP 交叉，128K 才观察到更大稀疏模型可超较小稠密模型；prefill 的高压缩点先掉出前沿，decode 7B 在 128K、Quest 20× 时聚合分从 0.29 降至 0.06。单尾检验未检出下降不等于证明等效；Quest 少读不等少驻留，分母计选择 FLOPs 仍不是墙钟。Ch22 只补固定计算预算下模型规模和可保留边的共同选择；见[实际写后](../_sources/daily-20250426/INDEPENDENT_BOOKS.md#sparse-frontierch22实际-post-通过)。

### [Ordered AR](https://arxiv.org/html/2504.17069v1)

Table 1 同随机顺序训练，仅推断次序不同，FID 4.07→3.02；再按提取次序微调为 2.56。位置编码对照另算，提取、候选前向、KV 批处理均有成本。不会由 patch 次序推断视觉因果。

### [MIRAGE](https://arxiv.org/html/2504.17137v1)

固定 Mixed 预置 gold，实际检索不保证。Table 1 的 LLAMA2-7B Top-1 换检索器后 Noise Vulnerability 47.63→18.21、Context Acceptability 35.33→64.75；另两指标只看 base/oracle，不变不等鲁棒。标注、检索与多次推理各计。

### [NeuS-E](https://arxiv.org/html/2504.17180v1)

关键帧编辑可选，实际过程包括截断和从锚帧生成后缀。Pika-2.2 的 NeuS-V 0.577→0.811，VBench 0.789→0.772，14.7 秒对逐步基线 11.2 秒；限制是同源局部反馈，不证明真实场景或等预算。

### [UCCL](https://arxiv.org/html/2504.17307v1)

CPU 做拥塞和选路，NIC 保 GPU 数据 DMA；UC/UD 软件可靠性，RC 可保 NIC 可靠性。UC/RC 的控制合并不推广到 UD。关闭 NVLink+SHM 的 EFA，大 All-to-All 比 SRD 最高 3.27×，≥256 MB AllReduce 无同向改善；CX-7 的读数另计。Ch36 只整合传输责任分离，见[实际写后](../_sources/daily-20250426/INDEPENDENT_BOOKS.md#ucclch36实际-post-通过)。

### [LiveLongBench](https://arxiv.org/html/2504.17366v1)

Table 5 的 KIVI 4/2 bit 在 Policy 都为 Score 80.0、EM 75.0，Reasoning Avg Score 则 36.1→13.6。Full 在同表 OOM，不能比较其质量。降 KV 精度、删输入、减注意力边不改同一对象；转写误差和服务另算。

### [Dynamic Generative Retrieval](https://arxiv.org/html/2504.17519v1)

MDGR 不是生成任意文本 ID，而是给新文档块匹配旧库存的数字 PQ ID。Table 6 新文档 NQ D5 Hit@10 为 0.633，NCI 0.323、SEAL 0.725；Table 7 同 Top-10 为 241/619 ms，不外推 p95 或不计索引更新。

### [Grounded Reasoning](https://arxiv.org/html/2504.17665v1)

自动裁判对 Disorganized 的 recall 0.16；另一人审中该预测类别 16 个有 14 个误分，不混分母。不由代码能执行或答案相同反推真实内部推导；人审、执行和调用各计。

### [EnVAE](https://arxiv.org/html/2504.17622v1)

保 latent KL。平方距离且二阶矩有限时，两项抵消分散度只剩均值误差，不保证识别整分布。FEnVAE 一次噪声不等单次 decode。Table 1 CIFAR-10 生成 FID 90.132→92.167，不能与 EC-VAE 的重建指标混用。

### [Step Selection：SD 3 扩展](https://arxiv.org/html/2504.17525v1)

旧稿已选单次 IterRef。本次新增 SD 3 joint attention 读出和 token 对齐，一次 IterRef 内仍有 50 步 Adam。Table 2 无颜色三实体 TIAM 63.4→70.7、两着色实体 27.3→24.2；不能写成任意模型收益或同墙钟。

### [AIME-NoB v2](https://arxiv.org/html/2404.18896v2)

v1 已有真奖励；v2 新增 cartpole-swingup 等反侧，示教可视性和支持失配时调参仍不稳，模拟真 reward 才恢复。样本效率不等每步时间或真实机器人优势。App. J 的 DKB 依支持内匹配，Eq. (18) 线性 KL 上界已有最小反例，隔离该式。

### [MAS v4](https://arxiv.org/html/2501.06164v4)

v3 Fig. 8 与 v4 Fig. 7 同 SVG 和 SHA，v3 已报告 RSA/CKA；v4 补取样、kernel 和重抽协议。不能反推出旧图如何执行，也不能把观测相似当反事实干预正确率。

### [NACD v2](https://arxiv.org/html/2504.09818v2)

OPT-1.3B/ARC-Easy 的 5% 随机对照扩至三个种子，括号不自称 SD/SE。0.02% 的 LESS→LESS+NACD 为 51.1→51.6，仍低于全池 54.0。Dolly 条件另算，Flan 的轨迹、蒸馏、后训计时非当前新增设置的实际总费。

### [Dynamic Superblock Pruning](https://arxiv.org/html/2504.17045v1)

在稀疏索引的连续子块上建立 superblock，可先用父块贡献上界跳过整组，再决定是否读子块和打分。等分要遵循既定 tie 顺序；放松竞争阈值的路径另外验。MS MARCO / SPLADE 在 i7-1260P 单线程、预读索引、`k=10` 时，Table 1 的 rank-safe 平均检索时延从 BMP 2.70 ms 到 SP 2.15 ms，MRR@10 同为 38.1；未压缩索引最大约 37/39 GB。近似列的 recall budget 是相对准确搜索的 recall，不是返回 ID 重合率。Ch76 已有上界停止与 tie 合同；只留这一实现及内存、排名、成本边界，不补通用 RAG 加速。

### [DeepDistill](https://arxiv.org/html/2504.17565v1)

选取同题答案质量的归一变异只是难度代理，§3.2 没隔离出 CV 自身的收益。§4.4.2 在 Qwen2.5-72B 上另比较 `8e-5` 与 `8e-6`，AIME2024 pass@1 79.2→72.5、LiveCodeBench 63.8→60.2，Fig. 4 是训练损失。较低学习率在这组配方表现更差，不证明普适欠拟合阈值。32B 的第二阶段同时换数据、packing、训练轮数及学习率，Table 2 中代码结果 64.2→61.7，与该单点比较分开。Ch28 已将优化选择绑定模型及训练配方，不把作者有限条件写成通则。

## 5. 缺口与下一步

本窗有界筛选、22 项证据处置和三处实际写后均已收口；不把完整原榜或会议论文集展开为未审队列。

**本窗终态保留项不用于正面证据、Books 或无遗漏断言；按下列证据定点重开。**

- **同核日期。** Kimi-Audio 只等能区分北京 04-25/26 的同期正式公开记录（现有 PDF 实档只给 04-26 00:45:01 的可见上界）；ReasonIR 只等能在本窗锚定同版正文或正式制品的官源记录。都不按卡片、上传或提交自行移动日期。
- **会议信息。** Hidden State Matching 正式 PDF 已读，只等带可核发布日期的同版公开记录；论坛验证不重试。Step Selection 早稿的窄差分已有实际旧资料支撑，未将受验证的旧论坛作为作者新读材料，旧稿精确公开日期不据此推断。
- **历史目录。** Anthropic Research/Engineering、Google Research Pubs、Z.ai、ERNIE、MiniMax 只在本窗相关类型的可读历史切片或具名可定日技术材料出现时重开。现有替代一手材料与各自的边界见[作者来源记录](../_sources/daily-20250426/DISCOVERY.md#来源补核与可交接的停止点)和[独立回执](../_sources/daily-20250426/INDEPENDENT_STAGE2.md#2025-04-26-整日独立验收)；Google Pubs 实档的无日粒度卡片不消除这一缺口。
- **证据争议。** AIME-NoB v2 的 EKB 线性 KL 上界 Eq. (18) 被反例隔离，只在原件给出修正公式或足以排除该反例的前提时复核该命题；不影响已分开的模拟对照。
- **混元。** 受阻：用户停查，未访问、不重试；仅用户解除才重开。

## 6. 复核

复核者：Codex（本日非作者）

结论：通过

见[整日独立验收](../_sources/daily-20250426/INDEPENDENT_STAGE2.md#2025-04-26-整日独立验收)：复用 [Mencius 的首批准入](../_sources/daily-20250426/INDEPENDENT.md)和分项回执，验收全部 22 项实际投影、分层排除与来源边界。#42 的局部检索执行、#273 的独立学习率对照均已纠正准入；四项重要修订不重评。Sailor、Sparse Frontier、UCCL 复用 [Feynman 的三处实际写后](../_sources/daily-20250426/INDEPENDENT_BOOKS.md)并核对日报锚点和实段指纹。§5 缺口不算来源覆盖通过。机器检查：单报 V3、限定修改文件的 diff whitespace 检查通过。
