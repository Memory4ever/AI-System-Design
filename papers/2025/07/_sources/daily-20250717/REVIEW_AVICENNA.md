# 2025-07-17 独立复核回执

复核者：Avicenna（非日报作者、非书稿写入者）。唯一窗口：2025-07-16 BJT。已回读[当前稿](../../17/README.md)、[作者证据](./REVIEWS.md)和[准入记录](./CALIBRATION.md)，复核范围为最初九项、作者随后加入的 ThinkingViT / MultiVox / AQE、第二批其余具名提名和具名排除。只取必要精确版本、正反对照和可比 Books 实段；未核代码、跑实验或签 DAY。未访问用户指定停点；未使用 Catchup。SWE 与安全只取非操作的测量、正常效用及防御权限。

[当期官方 CS 档](https://web.archive.org/web/20250716123305id_/https://arxiv.org/list/cs/new)直接读取 200、`Memento-Datetime: Wed, 16 Jul 2025 12:33:05 GMT`，页面自身为 Wednesday, 16 July，New/Cross/Replacement 是 451/50/337。下列 `#` 是该档原序；无日期争议的项目用此证明该次公告，不用 abs 提交日替代，也不宣布全球最早。

## 最初九项：证据与 Books

| 材料、公告与标准 | 独立证据边界与处置 |
| --- | --- |
| [10613 Sub-Scaling](https://arxiv.org/html/2507.10613v1#S2.SS1) New #44，6 | §2.1 文字提最近簇，Eq. 2 实为全局质心；Table 1 5B 的预测 MAPE 新 0.00887、旧 0.00757，不能说全预算胜出。嵌入、聚类、拟合和异档训练配方均有成本。通过受限拟合/反侧；[Ch07](../../../../../books/part-01-worldview/07-scaling-law.md#L233)已分总 tokens 与有效训练数据，本来源特定代理和异口径留报告，不立统一密度或 Shannon 解释。 |
| [10628 GHPO](https://arxiv.org/html/2507.10628v1#S3.SS4) New #56，6 | 困难组用部分参考解重采样，非整条参考直接 SFT；严格说只有组总奖励等值才没有组相对差异，格式奖励可改变这一步。Mixed Base 7B 的 OlympiadBench 0.389 低于 GRPO 0.396（Table 2）；提示制备、验证、追加采样和无提示验收均计费。通过；[Ch33 ADHint](../../../../../books/part-04-training-system/33-grpo.md#L1126)已拆无提示/参考前缀及实际梯度范围，不另写。 |
| [11017 FOEM](https://arxiv.org/html/2507.11017v1#S3.SS2) New #223，6 | 逐列更新后，原重建驻点不能继续代替当前状态；Eq. 9–10 只保重建代理的一阶项，不等下游梯度。SpinQuant W4A4KV4 Llama3-8B 的 PIQA 为 76.0 vs GPTAQ 77.1（T2）；T4 的正文 weight-only 与三种位宽列均为 4 不齐，不迁移计时。通过、仅报告；[Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#L1948)已写当前量化参考点、校准成本和局部重构非 Serving 保证。 |
| [11507 MIRAGE](https://arxiv.org/html/2507.11507v1#S3.SS3) New #439，6 | §3.2–3.4/§5/§7.4、§7.6 支持以下 Ch54 窄差额。GH200、vLLM 0.7.3 的主机至 GPU 搬运和轻载反侧决不外推 PCIe 或任意请求；动态归还的 P50 反例只在作者 OPT-13b/Alpaca、1 RPS 的条件下，激进上限对平均与尾部可能相反。通过受限命题。 |
| [10990 Adaptive Actor Synchronization](https://arxiv.org/html/2507.10990v1#S3.SS3) New #206，5 | §III-C 要求比较当前 learner，Alg. 2 比本地 actor 和 cached 并在拉取后令两者同版，未交代比较前怎样获得新的 learner 参考，不能实现所写的有界陈旧。四节点 256 个 LunarLander-v2 环境、5M steps 的 Fig. 2–3 是回报/同步数，阈值 1.0 反迟收敛；非墙钟、真实 bytes 或 LLM rollout 对照。保测量与伪码反证，仅报告；不把论文意图写成 PPO/训练同步流程。 |
| [11371 SPaRK](https://arxiv.org/html/2507.11371v1#S4.SS1) New #386，5 | 评分阈值以上取最低者是合成采样策略，不是统计的真实工具稀有度；由 GPT-4o 对八工具和 CoT 打分，阈值 5 产生较多错结果，作者改 6。固定 MMLU-Pro 派生轨迹中 Table 2 有 0.408 对 0.330，但并非在线执行、标准在线 PPO 的分布保证或统一工具预算。计生成、judge、LoRA 训练和真正工具核验，仅报告。 |
| [11405 DCR](https://arxiv.org/html/2507.11405v1#S2.SS4.SSS2) New #395，6 | 训练注入的语义/信息/数据/标签四级及基线是受控人口；作者 Eq. 4 的模糊折减仅为风险调整。Table 2 中 Qwen2.5-7B SST-2 94.56→30.65 是折减值，§3.6 的措辞强于 §2.4 明示权限。需要注入、保留标签、独立样本和校准费用；既不推未知预训语料，也不当清洁反事实或可发布排名。仅报告。 |
| [11538 IFScale](https://arxiv.org/html/2507.11538v1#S4.SS6) New #449，6 | §3.2/§4.2/§4.6/§4.8、App. A 支持下列 Ch66 差额。500 条时 o3 62.8%、grok-3 61.9% 是受测设置的逐项命中均值。作者有重试、五 seed、API 默认及适用模型的高 reasoning effort；不可当整题合规率、任意业务硬容量或内在注意力因果。ArXiv 榜事件已核；[作者项目页](https://distylai.github.io/IFScale/)指向论文，无带时区早原件，现行 7/15 日期卡不能替公告倒推正文。 |
| [2411.02820v4 DroidSpeak](https://arxiv.org/html/2411.02820v4#S4.SS3) Replacement #572，重要修订 | [v3 §4.4–4.5/§5.1](https://arxiv.org/html/2411.02820v3#S4.SS4)已有同底座、离线轮廓、过渡 E、远端 KV/E。v4 §4.3–4.4/Fig. 13 确有先发过渡 E 让 receiver 开始关键层重算，然后传可复用 KV 的流水，通信 stream 与计算分开；Fig. 13 为单位时间示意，§5.7/Fig. 20 为不流水基线的链路比较、高带宽绝对 TTFT 收益较小。别从不同模型/实现的旧新峰值做归因，也没有自动跨底座、完全隐藏网络或按网络自调比例保证。修订通过；Books 已有覆盖，见下。 |

## 三项优先 Books 判定

**非写入者 PRE：MIRAGE / IFScale 窄范围通过；DroidSpeak 通过已有覆盖判定，不开写项。** 本签收针对精确 v1/v4、指出的现有正文和下列拟采用命题，只允许这些差额进入实际稿；不等于已写、POST 或 DAY。

- **MIRAGE：Ch54 有具体待写差额，未整合。** [Ch54 双精度段](../../../../../books/part-05-inference-system/54-gpu-memory.md#L362)的借页改变 fast/full 数值路径，[多模型段](../../../../../books/part-05-inference-system/54-gpu-memory.md#L418)已让空闲模型空间供 KV，[MoE 按层段](../../../../../books/part-05-inference-system/54-gpu-memory.md#L668)已讲预取、完成与回收。只补不改变对应权重的数值身份时，权威只读 host 副本使 GPU 权重页可撤销而无需回写；这与无等价 backing 的活 KV 恢复不对称。给出最后设备消费者完成、目标页恢复可读再执行和负载恢复时回退常驻/KV 配额的前提。不能写 remap 免费、活 KV 必须统一写回、任意链路吞吐或租户公平已证；Ch45 的缓存身份、Ch55 的网络和 Ch56 的调度不重复写。
- **IFScale：Ch66 有具体待写差额，未整合。** [Ch66 约束生成](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L297)和[场景逐项/合取](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L701)已分部分满足与整题。新差额是在同任务模板下沿同时约束数扫描，固定及记录词表、顺序、输出预算、checker 和重试，按早/中/晚保存计数，分别读省略与近似改词。§4.6 的末/首误差比用于诊断；高密度趋近不证明恢复正常，首桶近零时保原分项和分母。若要归因位置应再做同词跨位置和预算匹配，而非把原观察升格；保独立 rubric/全任务通过率，不复制模型排行或宣称通用 500 条上限。
- **DroidSpeak v4：已有覆盖，不新写。** [Ch55](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#L193)及随后两段已明确 boundary activation 到达后开始 receiver 重算，与其它前缀 KV 搬运重叠，两支消费/汇合均需验收；这正是 v4 实质调度变化的长期论点。 [Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L366)已有 paired compatibility/回退，约 [449 行](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L449)再处理近似表示与局部重算；v3 已有的同底座资格不重计作 v4，不在 Ch45 再加传输段。v4 版本与网络对照留日报。

## 第二批准入与后来入稿的三项

| 材料与 New 原序 | 实核处置 |
| --- | --- |
| [10590 Meta Self-Refining](https://arxiv.org/html/2507.10590v1#S2) #29 | 准入标准（5）。§II–III 的状态历史可把 A→B→A 与一次失败分开，额外元修复调用读取两类冲突后重试；一次 GPT-4.1-nano tweet 实例不能证明必然耗尽旧重试预算、普遍收敛或净省。原校验、重试上限与全部调用仍要计；编译期 bootstrap 是设计提案，未经该实验证明。 |
| [10623 Flows and Diffusions](https://arxiv.org/pdf/2507.10623v1) #52 | 机制够准入（5）；日期保留。PDF §4.1–4.2 Tables 2–3、App. F.1/F.3 的训练 checkpoint 不是只拟合终点；不同算法有不同 coupling，相应 JKOnet 分支检验真实相邻 checkpoint，Adam/编码后的该分支有失败；CIFAR10→STL10 的 NM-CFM 微调接近随机初始化，不能据部分 CNN/BN 任务外推普适权重生成。同核心 [TMLR 原件](https://openreview.net/pdf?id=d24Zv3QEdK)是新增并行版本信号，公开时间 API 返回 403；不绕，只在可核同核公开时间到达后定首发。 |
| [10800 ThinkingViT](https://arxiv.org/html/2507.10800v1#S3.SS2) #115 | 已入稿，标准通过（5），仅报告。宽子网再跑完整前向，窄子网末层 token 通过投影及可学习缩放加到新 embedding；熵门不能把高档当免费复用。Fig. 5 的困难域有更多高熵，App. B T5 同档为早退 74.51>73.58、两轮终点 78.08<81.44，绑定 A100/DeiT/ImageNet-1K；不是所有越难成本都省、LLM cache 或生产延迟定律。 |
| [10859 MultiVox](https://arxiv.org/html/2507.10859v1#S3.SS1) #141 | 已入稿，标准通过（6）。早期配对固定同词同画，改变声学环境/音色或语气等受控 cue，预期答案翻转；8 位专家制备、专业配音、每条两人核音。§3.3 的 CA 由 GPT-4 见 reference/rationale/hook；Fig. 5/§5.3 逐臂正确与答案响应不能互代，变化亦可能双错。 [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L983)已有文字与语音交付两层，[1160 段附近](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L1173)是生成声音的物理条件对；仅提名补“同词同画但正确答案应因声音翻转且两臂独立正确”的评估合同。不得推真实口音人口公平、内部机制或声学模型能力；未写。 |
| [11042 AQE](https://arxiv.org/html/2507.11042v1#S3.SS2) #233 | 已入稿，标准通过（6）。NQ/TriviaQA 训练任务里对同 query 生成 50 个，按已知支持文档的 BM25 名次选高低，RSFT/DPO 后一条 greedy；不是复制在线 DeBERTa 过滤模型。EntityQs/TriviaQA 的 DPO Top-1 47.0、串联 45.1，Top-100 则 81.7/82.0。 [Ch76](../../../../../books/part-07-agent/76-rag.md#L982)已有部署 ranker→候选 pair→改写器，[词面检索反馈](../../../../../books/part-07-agent/76-rag.md#L1000)已有同 BM25 与只发一条的净账；此处数据来源和离线两端标签属于受限实例，建议已有覆盖，不单写。离线候选、索引、真文档标签与回归全费，Top-N 不等答案或总延迟。 |
| [11059 SWE-MERA](https://arxiv.org/abs/2507.11059v1) #240 | 准入标准（5），只签测量协议。§3 基线稳定测试与待修正测试分开，滚动时间样本报告约 10,000 可选、约 300 现有样本，两者不可当同分母；Aider 单配置和 2024-09 至 2025-06 收集窗口不认证无污染，也不证明每题的公开解答/测试资格日期已独立定锚。保 task cutoff、资产公开边界、两类测试与分项失败；不读取或记录目标题、可利用过程或复现。 |
| [11408 KisMATH](https://arxiv.org/html/2507.11408v1#S5.SS2) #398 | 技术准入（5–6），首发保留。§3–5 从可见算术轨迹构图，干预图 token 后量首个答案 token 熵；§5.3 同 token 数随机路径不是同数学结构/位置，不是精确的路径转移概率。只支持这一可观察轨迹干预，不证明模型内部实现了图或低 p 值已拆掉输入混因。定点查标题/姓名、早稿词和正式 [TACL 原文](https://doi.org/10.1162/TACL.a.729)仅找到现行 2026 正式版及聚合页的提交日；若校准中的早稿线索另有原件，须给同核心稿及历史可见日期。当前不倒填正式版、也不据无命中断言无早稿。 |
| [11417 Energy Simulator](https://arxiv.org/html/2507.11417v1#S3.SS1) #401 | 准入标准（6）。Vidur 的 batch/阶段 MFU 经估计 GPU 功耗再接 Vessim 的地点与时间电网；模型用公开规格与 benchmark，**无配对实机 NVML 功率轨迹验证**。`PUE` 是估算项，GPU 本地模型不含 CPU、内存、链路及显式冷却实测，季节错配与 Vidur QPS 校准限制；只可情景比较，不签整设施实际能耗/节碳。 |
| [11506 Elk](https://arxiv.org/html/2507.11506v1#S6.SS2) #438 | 准入标准（6）。§3–5 把 tile layout、互联通信与 HBM preload 进同一规划；§6.2 的 94.84% 是 IPU-POD4 构建的 emulator 对作者理想 roofline（LLM decode 组），拓扑敏感性另用模拟器。片上 SRAM 复制和搜索成本不能省，不能签原生 HBM 的芯片生产性能。具名 [作者制品记录](https://zenodo.org/records/16541973)为 7/28，不作本窗实测或早证。 |

## 具名排除、改判与停点

- **10587 改判建议准入（5）。** [v1 §3.4/Figs. 5–6](https://arxiv.org/html/2507.10587v1#S3.SS4)保持同一 TriviaQA 题集合（250 题、六模型），改社会角色语境，数值/言语置信的使用和校准会重排。相同题干不等于整个配置不变，语言关联统计也不是 ECE 或用户信任；但“换一种表达语境不能沿用同一校准”是可迁移反侧，不应因综述身份关掉。Ch66 的 verbalized-confidence 段已把答案与读出分账，这里先作定点受限证据，不授用户效果和训练数据归因。
- **10624 维持排除。** [v1 §3.2–3.3/Figs. 2–4](https://arxiv.org/html/2507.10624v1#S3.SS3)确有受测 LLaMA2 的逐层相关、t-SNE 及质心 cosine，不应记成“只做提示”。输入体裁与任务本身共变，表征分开不足以证明独立执行通路，ReLU 的论证也不认证任意 Transformer 极限。没有支持作者强结论的分离因果对照。
- **11316 仅提名正常效用回归（5），不作为已证安全。** [v1 §4.3/T5](https://arxiv.org/html/2507.11316v1#S4.T5)四类无关 MMLU 任务中，vanilla 0.476、无 gate 0.272、带 gate 0.455，说明把正常效用单测可暴露干预损失，带 gate 有恢复但不是严格无损。此局部对照只支持受限报告提名；代理不是价值本体，不采产生危险输入、规避或机制操作，不签防护的部署效力。
- **普通关闭维持。** [10605](https://arxiv.org/abs/2507.10605v1) 的 SNS 继续预训/SFT/偏好不是可辨识独立机制；[10641](https://arxiv.org/abs/2507.10641v1) 是已有代码题和下游适配；[10849](https://arxiv.org/abs/2507.10849v1) 的 gain-cell 版图/工艺有贡献，但未给本项目模型系统消费选择；[11269](https://arxiv.org/abs/2507.11269v1) 的 replay 价值界属 Atari/MuJoCo，未接本线 rollout/训练接口；[11277](https://arxiv.org/abs/2507.11277v1)列流程与角色，未给受控执行、异步恢复或控制反馈反例。只签这五项题摘样本，不扩称整层全排。
- **Nexus / Agentic Benchmarks 两次修订不加候选。** Nexus #762 的 [v2](https://arxiv.org/html/2507.06608v2#S4.SS1) 已有逐算子计算/带宽争用、成本模型前瞻，v3 的 proactive 表述和旧公式不组成新机制。Agentic Benchmarks #747 的 [v3](https://arxiv.org/html/2507.02825v3#S5)→[v4](https://arxiv.org/html/2507.02825v4#S5) §5/十个基准、T1、A2/A4 的非操作测量文本及适用人口不变；§4 保留评价逻辑，定点见去掉三字措辞，无已证分母或失败标签实质变动。不签全文同一或靶标、漏洞和可利用过程。
- **EXAONE / CoT Monitorability 分清出版事件。** EXAONE New #397： [LG 作者博客](https://www.lgresearch.ai/blog/view?seq=576)和[官方仓](https://github.com/LG-AI-EXAONE/EXAONE-4.0#news)的资产事件已标 7/15，现链接同题论文却不证明当时已公开同正文；不以此次公告重计资产，也未定新可比机制。CoT New #421：[作者摘要帖](https://www.alignmentforum.org/posts/7xneDbsgj6yJDJMjK/chain-of-thought-monitorability-a-new-and-fragile)实核 `postedAt=2025-07-15T16:23:17.588Z`（本窗 00:23:17.588 BJT），[AISI](https://www.aisi.gov.uk/research/chain-of-thought-monitorability-a-new-and-fragile-opportunity-for-ai-safety)和 [Apollo](https://www.apolloresearch.ai/science/chain-of-thought-monitorability-a-new-and-fragile-opportunity-for-ai-safety)分别读题目、链接和公开日级信息，未证更早全文时点。内容只保监测覆盖和误漏权分开的防御问题，未核到新的独立设计对照；不进入候选或 Books，不取规避机制。

## 十六项现稿：新七标准复核增量

只回读[现稿](../../17/README.md)最新七个 §3–4 条目和必要证据，复用原九的既有结论。七项技术命题均达到 5–6 分标准的受限证据；10623 的首次公开仍是单列问题，不能用技术通过把它移出隔离。

- **10800（5），通过，图注有一处须收窄。** [App. B/T5](https://arxiv.org/html/2507.10800v1#A2.T5)两个反向结果与现稿一致，[§4.5](https://arxiv.org/html/2507.10800v1#S4.SS5)正文以 ImageNet-A 说明难输入常升级，但它所指 Fig. 8 图注的数值人口写的是 ImageNet-1K。保 Fig. 5 的 A/R 首轮熵偏高与“难人口可能更多进入高档，早退收益缩小”，不把 Fig. 8 的比例或“几乎全升级”签作 A 的实测。按当前仅报告。
- **10859（6）与 11042（6），通过。** 分别实核同词同画配对及相同索引真文档的名次监督，所测评价分别是条件回答与 Top-N 命中，不外推整个音频服务或最终答案。前者报告应留 pair 级反侧，后者 DPO/串联在 Top-1 与 Top-100 相反。Books 差额分别见下，不混为同一种训练或测量。
- **10590（5），通过。** 现稿明确区分 Fig. 2 的真实单例 A→B→A 及少量修订，与没实测的基线剩余尝试、广泛失败率和编译 bootstrap 效果；没有把建议变成硬约束裁决。仅报告，不新增 Agent 恢复流程。
- **10623（5），技术通过，公告日期通过，首发未通过。** [精确 PDF](https://arxiv.org/pdf/2507.10623v1) §4.1 Table 2 的无 VAE NM-MMFM 53.45 vs Original 63.38 是 CIFAR10 取验证准确率最高五个权重的均值，不是给分类结果算 top-5 标签命中。Table 3 则另有十 epoch 库、生成后再训二十 epoch 的初始化比较，不能合为同预算。§4.2 的跨域 fine-tuning 和 App. F.3 的 JKOnet 检查佐证限界。现稿宜写“7/16 arXiv 公告，TMLR 同核公开时点待证”；首发未闭前不签无条件本窗新作或 Books，不把 403 当日期事实。
- **11417（6），通过。** [§4.2](https://arxiv.org/html/2507.11417v1#S4.SS2)有 P:D 与同比“decode-heavy”的文字冲突、4×A100 与同时枚举 TP/PP ∈ {1,2,4} 的设备数未闭；不采用方向、最优档或逐设备数字。Fig. 4 的配置上限≠有效 batch，单次情景平均功率高而总能耗低可以共存；[§4.3](https://arxiv.org/html/2507.11417v1#S4.SS3)的电网联合仿真，与结论中展望的双向反馈不是一件事。仍仅报告，不采部署控制策略。
- **11506（6），通过。** [§4.2–4.4](https://arxiv.org/html/2507.11506v1#S4.SS3)直接支持预取生存期与当前执行共同占用 SRAM；[§5](https://arxiv.org/html/2507.11506v1#S5)实跑部分 tile/核间传输但 IPU-POD4 没有 HBM，由控制核发放数据并注入 HBM 时序；§6.2 的 94.84% 是 emulator 对理想 roofline。不能说量得新 HBM 芯片或通用设备性能。作者的整图最优性依赖给定合法顺序及逐候选成本，不作为通用算法保证。

## 新三项 Books 邻文与写前边界

- **MultiVox 有窄差额，建议 Ch66 补在[语音输入的配对段](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L983)附近。** 现有正文已讲音频与转录差、路径配对和答案交付，另一处[视频+音轨](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L3162)检查可不可以用声音；不是同样的文本和画面下，答案**应随声音 cue 改变**。仅补 pair 需两臂有独立参考且均正确，无响应/错误翻转/两臂缺失与单臂命中分报。[v1 §5.3](https://arxiv.org/html/2507.10859v1#S5.SS3)在两个受测模型的配对里超过 45% 不翻转，其中一臂可碰巧答对；翻转本身也不证明两臂都对。成对录音仍可能共变，文本 judge 不认证声学事实；全部配对采编、调用、评分和实际用户人审均费。只给该测量分支的写前支持，不写前端机制，不签真实人群公平、上线或 POST。
- **AQE 已有覆盖，Ch76 不另写。** [Ch76](../../../../../books/part-07-agent/76-rag.md#L978)已讲多个改写只执行一个及召回与答案效用分账；[部署 ranker 小节](../../../../../books/part-07-agent/76-rag.md#L982)已有冻结打分器、全候选评分、取配对更新与迁移回归，[词面反馈](../../../../../books/part-07-agent/76-rag.md#L1000)已有 BM25 给检索反馈再交单 query。AQE 的冻结监督文档高/低名次和 RSFT/DPO 是一条具体训练实现，足够留报告，不足再造一个检索反馈原则；它不等用在线 DeBERTa 给偏好，亦不由更少过滤授总时延。
- **Elk 有窄差额，建议 `INFER-TENSORRT-LLM` Ch49 补在[跨算子布局](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#L3066)的 buffer 生命周期段。** [分层 IR](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#L428)已分计算与搬运，跨算子段已讲转换代价、保留与重算，[异构 placement](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#L3724)已有设备位置；本项仅新增**同一待用权重**的 preload-state 与 execute-state 不必同布局。预取阶段可以少复制来压 SRAM live range，但执行之前必须完成核间重分布，并把该交换与正在执行算子争 SRAM/互连的费用一并算入。默认同布局并在预取就广播仍是较稳基线，晚预取也可能阻塞消费；模型或链路对不上须重做估计，不能拿 emulator roofline 签实际 HBM 加速。Ch54 只持有一般容量，不重复写编译策略。未写、未签 POST。

**停点：** 当前十六项有独立技术回执；10623 的同核首发仍须单列。未入稿的 11059、11408 与 10587/11316 提名按上面的精确边界处理，11273 复用[既有日期隔离](./REVIEWS.md#首批准入复核)。MIRAGE/IFScale 的窄 PRE 通过，DroidSpeak/AQE 已有覆盖，MultiVox/Elk 有可定位的窄差额。未改主报告、Books 或状态，不签 Coverage、实际 POST 或 DAY。

## 四处实际 POST

2026-11-23，非写入者 Avicenna。独立对读四处已保存正文及直接前后邻文，只复用或复点必要精确版本，不重读其它书稿或其它日报。

- **MIRAGE → Ch54：实际 POST 通过。** [实段](../../../../../books/part-05-inference-system/54-gpu-memory.md#L420)在跨模型的权重驻留分配旁，确实补出同模型数值身份不变的只读 host backing；[v1 §3.3–3.4／§4.1](https://arxiv.org/html/2507.11507v1#S3.SS3)给出无需权重写回、恢复后才可消费的前提。书稿另按等价副本或重算处理活 KV，保消费者完成和低压回退；[§7.6.2](https://arxiv.org/html/2507.11507v1#S7.SS6.SSS2)支持轻载激进策略平均延迟可升，不应读成所有尾部也变差。两点可小修消歧：“下一层”可改“消费该权重的层”，后段 Tangram 开头“这个分配”可明指前述跨模型驻留分配；均不改变本次采用命题。
- **IFScale → Ch66：实际 POST 通过。** [实段](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L299)夹在约束 checklist 与可行/偏好分验之间，新增并行要求数、早中晚分母和两类失败；[v1 §3.2/§4.2/§4.6](https://arxiv.org/html/2507.11538v1#S4.SS6)只证分桶观察，书稿把同一约束跨位置及预算配平留为额外归因条件，不冒认作者已做。可把“长度递增的关键词约束”改为“逐级增加同时要求命中的关键词条数”，防止误读成单条词长增加；不作阻塞。
- **MultiVox → Ch66：实际 POST 待一处语义窄修。** [实段](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L989)与前面的输入模态/交付分责、后面的历史替换配对衔接正确；固定同词同画、两臂有独立参答的规则和人群边界保留。但 [v1 §5.3/Fig. 5](https://arxiv.org/html/2507.10859v1#S5.SS3)观察答案不变或改变及其正确性，不能分别认定“听不到”或“受声音影响”，也不能给单臂正确认定偶然成因。最小修复：改为“区分答案不变与不符合预期的翻转”，把“单臂偶然命中”改“仅一臂命中（不归因）”。其余不用重写，修后仅复点两句。
- **Elk → Ch49：技术内容通过，实际 POST 待标记归位。** [实段](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#L3072)确实区分同一权重的预取和执行布局，比前后一般跨算子布局/生命周期多了一次消费前互连重分发；[v1 §4.3／§5](https://arxiv.org/html/2507.11506v1#S4.SS3)支持少副本与链路费用，IPU-POD4 无原生 HBM，片外 HBM 时序由控制核模拟。当前旧 `SF-2026-ARXIV-2608-21555` 标记被新段隔到后面，须移回其原 Layout Plan 段末，Elk 自己的标记仍留新段。可同时把“片外 HBM 时序部分来自仿真”明确为“IPU-POD4 没有 HBM；片外 HBM 时序由台架模拟”，不要改成真 HBM 测量。不需重审机制。

## 书稿窄修复验

- **MultiVox 实际 POST 通过，替代上轮待修。** [Ch66 改段](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L989)实际为“答案不变与不符合预期的翻转”“仅一臂命中（不归因）”。前后仍分别核语音交付、历史输入替换与配对分母，不从答案行为倒签听觉机制；标记归本段。
- **Elk 实际 POST 通过，替代上轮待修。** [Ch49 改段](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#L3073)明确 IPU-POD4 没有 HBM、外部时序只由台架模拟；旧 `SF-2026-ARXIV-2608-21555` 已紧随原跨算子 Layout Plan 段，Elk 标记独立，后续 buffer/顺序段的职责不变。
- **IFScale 实际 POST 继续通过。** [Ch66 改段](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L299)实际为“逐级增加同时要求命中的关键词条数”，已不可能读成单词字长；前后 checklist、整题通过和可行/偏好分账仍保留，位置归因未扩权。MIRAGE 用前一节已验实段，不重读其余章。至此四处实际 POST 均通过；不签报告覆盖或 DAY。

## 十九项现稿：新增四项证据

当前表 19 家族＝上一稿 16 去掉 10623 首发候选，再加下列 4 项；10623 保留 New #52 真实公告，但不把 TMLR 同核历史先后变成已知，当前 §5 隔离有正确权限。复用原 15 个未改变命题，不重扫。

- **11059 SWE-MERA（6），标准证据通过，改一处统计措辞。** [v1 §3、§4/Table 2、§6–7](https://arxiv.org/html/2507.11059v1#S4)核月度 Python 任务、候选测试资格、早胜停止与两种报告口径。`pass@1` 与 `pass@6` 是**同一任务分母上的两个成功条件**，不是两个任务级分母；逐尝试的定位、生成或测试诊断才有另一计数口径。每试另有反思预算，不能把任务通过率当每试表现、默认每题都运行六试或时间窗口能消除污染。现约 300 项；约 10,000 是扩时间及额外工作后的估计。 [机构宣布](https://mera.a-ai.ru/en/news/ai-aliance-launches-dynamic-swe-mera-benchmark-for-evaluating-code-models)为 9/24，仅分开发布日期。不取题目、目标、漏洞、可利用步骤、数据题例或运行；仅报告。
- **11408 KisMATH（6），标准证据通过。** [v1 §3／§5.1–5.3／Fig. 5](https://arxiv.org/html/2507.11408v1#S5.SS2)实证只到外部 o3 可见路径的图和所构造干预下的首答案 token 分布；Eq. 2 的可见前缀概率不是精确路径边缘，等 token 数随机参照未匹配数学结构和位置。不能指定某中介为唯一机制、推出整答小差等无差，也不由曲线归因 RLVR。早稿线索未出现可唯一识别的早期原件；以 #398 作为当日 v1 公开公告，2026 正式版不回填。仅报告。
- **10587 Anthropomimetic Uncertainty（5），标准证据通过。** [v1 §3.4/Figs. 5–6](https://arxiv.org/html/2507.10587v1#S3.SS4)同 250 个 TriviaQA 题干、六模型换角色与提问外框；数值 ECE 与 verbal category 的 Yule Y 构念不等。同题并未冻结整个输入；只支持场景变更应重验，不认作内部信念、训练因果或用户信任，亦不在 Ch66 重写置信读出。仅报告。
- **11316 ConVA（5），正常效用的窄证据通过。** [v1 §4.3/Table 5](https://arxiv.org/html/2507.11316v1#S4.T5)核四个一般 MMLU 切片同模型平均：原始 0.476、无门 0.272、有门 0.455。只证明此受测设置的正常效用恢复不等无损；不作已校准告警、误拒结果或防护保证，不读或采用有害输入、绕过方式或可操作过程。仅报告。

## arXiv 覆盖、分层与强信号增量

- **独立重解析。** [07-16 CS 当期原档](https://web.archive.org/web/20250716123305id_/https://arxiv.org/list/cs/new)按实际栏内全局编号 1–451 / 452–501 / 502–838 和 ID 去重，得到 451／50／337。按合同的 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 匹配主/交叉分类，入口为 347／28／253。再以 `language model|quantiz*|model serving|GPU|prefill|kernel|inference|KV cache|scheduling|benchmark|diffusion|reasoning|retrieval|agent|LoRA|multimodal|compiler|transformer` 的题名作独立补路由，命中 104／5／79。二次按撤回、重大错误、修正和新增实验等榜注读具名信号；均止于 #838。路由数不是题摘审阅量或最终分母。新四项精确版本正控分别为 New #240/#398/#28/#365；DroidSpeak、Nexus、Agentic Benchmarks 的修订比较复用上面已验回执，不重计。
- **强信号新增关闭。** Replacement #690 `2505.17460` 原榜作者因方法根本错误撤回，#789 `2507.09607` 因方法和结果将大修撤回：只核原榜的身份/理由，均不采用旧结论，也不取安全机制或复现。#774 [EXPO v2](https://arxiv.org/html/2507.07986v2#S5.SS5)榜注明增实验；对照 [v1](https://arxiv.org/html/2507.07986v1#S5.SS5)，核心 base/edit policy、选择与 TD backup 已有，§5 有增改，实验仍是 Antmaze/Adroit/Robomimic 一类的稀疏奖励连续控制，未证语言模型或视觉语言动作模型的新接口/结论；不因备注而无视实验，也不搬用其收益。#763 [SysML v2](https://arxiv.org/html/2507.06803v2)保留既有领域模板、SysML 图与验证链，实际比摘要和 §§4–5 未见本窗新执行或可比测量；定位为技术澄清而不另开候选，不宣称版本逐字相同。
- **分层样本。** 复用九个已读样本：应用迁移 10571/10605/10641、综述 11181、框架/接口 10593/11277、语义实验 10624、邻域硬件/控制 10849/11269；同层纠偏是 10587 的具体配对测量从综述疑点升为候选，而非照排所有综述。安全效用单独核 11316，修订/撤回与普通样本分开。以上九项不是对其它标题命中作全量排除；机构强信号和官方缺口由 Hume 补充，不据本条签机构来源。
- **尚须对齐最终 Coverage。** 可签当天公告、上述类别/题名路由、已复核样本与具名强信号；现有记录未把作者的主题题摘筛选补检终点逐类写明，不能以此签全题摘或整日。报告收尾应回链作者实际用过的主题同义词、停止范围及其尚未处理的具名项；无需重读 838 条。10623 的日期隔离按现稿维持，11273 与 CoT 等原日期判断照既有回执；不以群体缺日期本身作批量负证。

机构移交线索（来自切换分工前的定点核验，本回执不签该覆盖）：[Anthropic News 旧档](https://web.archive.org/web/20250717014542id_/https://www.anthropic.com/news)现存 `publishedOn` 时刻与[当前金融帖](https://www.anthropic.com/news/claude-for-financial-services)的 JSON-LD `datePublished=2025-07-15T00:00:00.000Z` 要按同条目/字段分别引，不能只以现网页定 BJT；Seed 论文 p0 复现只有 `total=94` 与分页字段，无条目正文，英文 Blog 当前响应数也与旧记不等。另从官仓发现表外 [FUDOKI](https://github.com/fudoki-hku/FUDOKI#news) 的 7/16 资产/示例信号：[作者权重分支](https://huggingface.co/LucasJinWang/FUDOKI/commits/main)两权重分片在 04:23:15Z、05:27:04Z 写入，配合 News 支持本日模型制品事件，不用提交瞬间冒充精确可见时刻；[原技术 v1](https://arxiv.org/abs/2505.20147v1)早已披露离散流机制。尚未核初版 demo 是否有新消费接口，不重计论文；只在该具名制品确需判断时定点核它，不扫描机构全站。

## 最终尾批：局部独立复核

只核 2025-07-16 BJT，[现稿](../../17/README.md)、[有界尾批](./FINAL_SCOPE_20261123.md)与[官方来源回执](./SOURCE_HUME.md)。未重读前 19 项，也不重签已完成的四处实际 POST。按原档重定位具名 11 条，复用作者 68 个题名入口的实际记录和原 #838 终点，不新增宽列表扫描。现稿为 22 个文本候选行（21 New、1 修订），Books 的 4 整合／3 已覆盖／15 仅报告与现判相符。当前 V3 结构检查通过，不能据此忽略下列语义、版面与来源问题。

### 最后三项标准审阅

- **10855 Sparse Fine-Tuning（#140，5）：技术命题通过，§3 须更正训练口径。** [v1 §3.2–3.5](https://arxiv.org/html/2507.10855v1#S3.SS2) Eq. 9 冻结的是预训练基座，用输入依赖的稀疏系数 `S` 与字典 `D` 产生特征增量；§3.3/Fig. 2 的固定系数、只调原子是 Fourier toy 的一臂，不能写成正式图像适配的统一合同，§3.5 还明确讨论由新增 `W_s` 适配系数。最小修复：§3 改为“冻结基座，以输入相关的阈值稀疏系数读取适配字典”，不把 toy 的冻结条件外推。固定 `ρ=.01` 的 [Table 2](https://arxiv.org/html/2507.10855v1#S4.T2) 里 M=16→2048 保真 .547→.692、diversity 5.867→3.525；rank-1 只对照表示，不能抵销参数、激活筛选和生成费。仅报告判断成立。
- **11423 Reasoning Strategies（#404，6）：通过。** [精确 PDF v1 §§3–4/Tables 1–3](https://arxiv.org/pdf/2507.11423v1)：策略遵循是 TruthQuest 所测样本的人工标签，不是读出内部推理；Phi-4 单个显式分支 49.0、verifier 46.9、vote+prob 57.3、oracle 82.9，后者是候选中有正确答案的上界而非在线路由。TruthQuest 与 ZebraLogic 的候选生成和 verifier 成本必须分算，后者部分显式策略低于不指定。原档为 12:33:05Z 的 #404 公告；v2 提交 13:02:26Z，不得进这个公告的证据，保 v1，仅报告。
- **11539 StreamVGGT（#450，6）：通过。** [v1 §3.2–3.3/Eq.6](https://arxiv.org/html/2507.11539v1#S3.SS2)里历史视觉 KV 是当前帧的因果输入；首帧相机 token 仅指定这段序列的坐标参照，双向教师蒸馏影响不能归零。7-Scenes Table 1 的 mean Acc 0.129 差于 VGGT 0.088；ETH3D Table 2 综合距离 0.577 优于 0.686，却非每列胜出。§4.6 A800/FlashAttention-2/至多 40 帧的是末帧时延，不等全序列、持久建图或端到端 SLO；§5 明示缓存随帧增加。当前仅报告和不外推物理/操作许可正确。

### 尾批排除与可执行重开

- **#266 `2507.11102` 须定点重开，原排除不能照签。** [NeurIPS 2024 KptLLM 原件](https://proceedings.neurips.cc/paper_files/paper/2024/hash/fe692980c5d9732cf153ce27947653a7-Abstract-Conference.html)已提出 identify-then-detect，但 [KptLLM++ v1 §3.4–3.5/Eqs. 5–8](https://arxiv.org/html/2507.11102v1#S3.SS4)明确把特殊 token 加坐标回归头/回归损失换为普通语言模型输出归一化数值坐标、用语言建模目标。对消费者，这是专用张量输出与数值文本解析、坐标系/精度、无效输出处理的不同合同，不是单纯规模扩张。[Table 5](https://arxiv.org/html/2507.11102v1#S4.T5)未扩数据的 76.2/55.9→77.6/59.1 同时换 CLIP→DINOv2 和解码头；同 DINOv2/文本端再增规模为 78.1/79.2。不能归因涨幅，但已反驳“未见独立改变消费者协议”的排除。建议同日标准收窄至数值输出合同（5 分量级）再核已有 owner/是否仅报告；若决定仍排，须以已覆盖的具体同行论点说明，不是以缺隔离涨幅代替设计判断。不改日期、不写书，也不扩大其余主题批次。
- **#22、#25/#58 维持关闭。** [10581 v1 §V](https://arxiv.org/html/2507.10581v1#S5)从连续性细分到余集可被单超平面分开不成立，不能由构造替代论证；不声称其它假设下的一层模型不可能。10584、10630 独读原榜完整题摘：前者是 Terraform/Rego 应用验证、后者是气象 KG 对虚拟接口的名称/幻觉/调用正确率，不支持可迁移权限门或广泛工具可靠性。本轮不取操作案例。
- **#142 WhisperKit 保公告，首发隔离通过。** [v1 §2.1.1/T1](https://arxiv.org/html/2507.10860v1#S2.SS1.SSS1)的 15 秒块对角可单独保存整静音块；块间 causal 依赖不能这样替换，较短 d250 的 WER 反退，表为 M3 Max Neural Engine encoder 局部计时。[Workshop 原议程](https://ttodlerfm.gitlab.io/program/)明示 7/18 与同核 OpenReview 链；验证停点复用不再次请求、不绕，也不拿 7/18 会期推投稿首公开。保持 §5 同稿历史原件的最小重开条件，不纳候选/Books。
- **三项 Replacement 均通过排除。** #677 [EntroLLM v2](https://arxiv.org/html/2505.02380v2#S4.SS3)→[v3](https://arxiv.org/html/2505.02380v3#S4.SS3) §III、§IV-B–D/表 II 的可见文本相等，四 CPU 线程、Jetson 分项和 GSM8K 已有；#734 [ContextCache v2](https://arxiv.org/html/2506.22791v2#S3)→[v3](https://arxiv.org/html/2506.22791v3#S3) §3.1–3.3 可见文本、1,000 条对照和 10.9/14.8 不变，演示段仅见轻微描述修订；#786 [ProactiveBench v1](https://arxiv.org/html/2507.09313v1#S6.T3)→[ProactiveVideoQA v2](https://arxiv.org/html/2507.09313v2#S6.T3)定点比数据源/PAUC 和 Tables 3–5，分栏、标注参照、低重复样本处理和数值保持。各自不宣称全篇、图像或代码相同，不另计修订。

### 来源切片与最终停点

- Hume 新补的[DeepSeek Research Index](https://www.deepseek.com/en/news/)、[ERNIE 官方 Research](https://ernie.baidu.com/research/)、[MiMo Papers](https://mimo.xiaomi.com/)只签各自可见片，按现稿保留 GitHub 403 和不可恢复历史子流，不把技术/产品邻点当所有发布。复取 [LG 官网早期 PDF](https://web.archive.org/web/20250716015244id_/https://www.lgresearch.ai/data/cdn/upload/EXAONE_4_0.pdf)及[现官网 PDF](https://www.lgresearch.ai/data/cdn/upload/EXAONE_4_0.pdf)：均为 3,116,433 bytes、SHA-256 `82e6e2c5b80add2a669d739b964b6885f3a1bc49531f333bcdf1d86526fdc2a4`；原件历史响应时刻只封住最晚可取的上界 07-16 09:52:44 BJT，不推出 07-15 或全球首发。Anthropic、Google、FAIR、Z.ai、MiniMax 等按 [Hume](./SOURCE_HUME.md)的取证与局限保留，不因页面框架/API 限流扩称覆盖。
- **Seed §2 须区分作者旧观测与可独立核证的切片。** [论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&page_token=0&count=100&order_desc=true)同一正常英文入口 p0 再取 HTTP 200，仅 `total=94`/`next_page_token=20`，没有条目；[Blog p0](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&page_token=0&count=100&order_desc=true) 15 条到 7/15，[p20](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&page_token=20&count=100&order_desc=true) 18 条从 7/14 开始，可单独签 Blog 的夹点。请给“论文/Blog 各首 18”的可回读原响应，或将旧观测标作者记录、论文独立不可重放的部分列终态保留，Blog 单列已核。不是继续变换请求或扫全机构。
- **最终语义暂不签。** 三个终批有独核结论、三次版本排除与首发隔离有效，但须关闭 #266 的有物证重开、修正 10855 的固定系数语义和 Seed 的源行。§3 Meta Self-Refining 后的空行令 9 个候选行脱离 Markdown 表格，收尾删除该空行，再按实际候选更新计数与 §2/§5/§6；当前 V3 通过未捕获此渲染问题。前批已有的 ThinkingViT §4 正文与 Fig. 8 的人口混写，收尾只保难域熵偏高、不给 ImageNet-A 具体升级比例。SWE-MERA 同任务分母的改句已实读闭合。其它 19 项和四处书稿实际 POST 不重复；仅追加本回执，不改日期、日报或共享文件。

## 最终独立复验：证据通过，当前文件待同步

复核者：Avicenna（非日报作者、非书稿写入者）。2026-11-23 回读 [07-17 实际稿](../../17/README.md)，仅 2025-07-16 BJT。此前 19 项、三项尾批候选、三个相邻版本排除、具名强信号与普通分层样本、四处实际 Books POST 复用本回执前节；没有重跑宽榜、重读附件或把分层样本当全审。以下结论取代上节的待复验判断。

- **#266 `2507.11102` 标准通过，5 分，仅报告。** §3/§4 已按原公告 New #266 定日。NeurIPS 旧文已有先识别后定位；v1 §3.4–3.5 将特殊 token 隐状态与专用坐标头/回归损失换为普通归一化数值文本与语言建模目标。下游须分开检查可解析性、精度和几何有效性。Table 5 不扩数据的一次对比同时换 encoder 与解码头，扩数据是第三个变量；不支持头部单因归因、通用定位能力或新 Books 写入。这里的首次事件指新版这项技术差额，不是旧任务、旧方法首次公开。
- **10855、ThinkingViT、表格均通过。** 10855 的 §3 与 §4 现在都只冻结基座，用输入相关的稀疏系数读取字典；固定系数是 Fourier 小实验的一臂。ThinkingViT 正文只留困难域熵偏高，不给 ImageNet-A 升级比例，A100/DeiT/ImageNet-1K 附录对照没有冒充服务指标。实数 §3 有连续 23 行、§4 有 23 个候选小节；22 个首次论文事件、1 次重要修订，Books 为 4 已整合、3 已覆盖、16 仅报告。SWE-MERA 保同一任务分母，只采用非操作测量。
- **Seed 与有界来源处理通过。** 英文 Blog p0/p20 的 15/18 项与 07-15/07-14 夹点可独立支持可见 Blog 切片；论文 en/zh p0 仅总数和游标，下一页见 06-12 SwiftSpec 不证明本窗无论文。CS 历史公告止于 #838（451/50/337）；68 个补检入口中取了 11 个具名题摘和三个精确相邻修订，配合前序多主题与分层检查，既不承诺逐项全文核完，也不替代机构来源。机构只签 §2 与 [Hume 原件记录](SOURCE_HUME.md)中可读的实际切片；FAIR、Anthropic Research、Google Research 日期级学术流、Seed 论文、MiniMax 及具名代码/版本子流等缺口按原件条件保留，不推为零。LG 历史 PDF 只界定 07-16 09:52:44 BJT 前可取，不倒推前日已随博客公开；FUDOKI 只认本窗制品供应，不认新机制或已验证运行。
- **可接受的终态外缺。** `11273`、`10623` 和 WhisperKit 保留各自可证事件或机制，不纳首发候选或 Books；仅在取得当时可读、带可定日期的同核原件或权威机构记录时定点重开。CoT Monitorability 仅认具名作者发帖在窗内，不以此推首公开、机构先后或正文链接当时可见。平台验证不绕；用户指定停点未接触，只有用户恢复授权才重开；未使用 Catchup。现有记录未指出还可执行的具名研究漏项。

**未通过的是当前文件收尾，不是 #266 的技术准入。**

1. 日稿 §3 标题是 `KptLLM++`，§4 是 `KptLLM++：数值坐标输出`，URL 相同而标题不同，实跑 V3 报缺同标题正文。只统一标题即可：在内存中仅将 §4 标题改为 `KptLLM++`，相同校验逻辑返回零错误；未动日稿，仍须作者改后对实际文件复跑。
2. [尾批记录](FINAL_SCOPE_20261123.md)的 #266 行仍写“未见独立改变本项目消费者协议”，与日稿和本回执的准入相反。将该行更新为已重开并纳为仅报告，或明确标成已被 §4 与本回执替代的初判，保留历史即可，不需要重查。作者同时应将日稿 §2 arXiv 的“未完成”、§5 的尾批待复核及 §6 的旧复核结论同步为实际终态，保留上述外缺。

独立签收：**23 项证据、Books 和上述限定来源语义通过；不签当前文件为“完成”。** 标题、尾批 #266 处置和状态同步后，实际 V3 通过即可按本回执收尾，不需重查已核内容。本次只写独立回执，不改报告、索引或共享书稿。
