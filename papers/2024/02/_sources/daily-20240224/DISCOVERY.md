# 发现记录 — 2024-02-24 Daily

- 接力 `ASD-DAILY-2024-0102-RELAY`。本日重读合同及 ROADMAP，无已验收文件。来源 2024-02-23 北京时间（UTC 02-22 16:00～02-23 16:00，末端不含），核查时点 2026-12-03T13:35:22+08:00。混元暂停、不用 Catchup。

## 原榜与首批校准

读取共享原件 `/private/tmp/asd240102-boards/20240223-20240223021707.html`，不重下。[同一 Internet Archive 回放](https://web.archive.org/web/20240223021707id_/https://arxiv.org/list/cs/new)索引 UTC 02:17:07，CDX digest `WT6IJIQVLY4AFTYSSZBAN3RPJCE4QJFZ`。本地实际 SHA-256 `690dca823a91b699235f462cef67dc38ccb03fb06734988cca736feb25458b64`；H1 `Computer Science`、H2 `New submissions`，New/Cross/Replace h3 均为 `Fri, 23 Feb 24`；实数 378/40/244，单页 1–662。首批从语言模型、speculative decode、检索、生成、训练、评估、多模态等同义标题进入完整题摘，不将总数变成逐篇队列。

| 原件 | 本窗 New 首批，待非作者校准 |
| --- | --- |
| [2402.14160v1 RSD](https://arxiv.org/abs/2402.14160v1) | 固定树深度比较给树草稿隐含更多计算 → 无放回增加候选多样性，并报告固定目标计算预算 → 必须分离相同长度、相同验证计算和实际整链时延；拟归 INFER-SPECULATIVE-DECODING。 |
| [2402.14167v1 T-Stitch](https://arxiv.org/abs/2402.14167v1) | 扩散全轨迹大模型成本高 → 早步小模型、晚步大模型接续 → 验证切换是否同噪声/尺度及数据分布下有效，检查早期步数占比和全轨迹加速不能混报；拟归 MULTIMODAL-GENERATIVE-PARADIGMS。 |
| [2402.14409v1 Tug-of-War](https://arxiv.org/abs/2402.14409v1) | RAG 不能假定检回即服从事实 → 拆真、无关、误导材料与参数记忆的冲突，另测试对比解码 → 核材料重复次数与一致性是否混淆，限于可控对照的净效果；拟归 AGENT-RAG。 |
| [2402.14499v1 My Answer is C](https://arxiv.org/abs/2402.14499v1) | 常用首 token 多选概率并非用户可见答案 → 对比自由文本选项、拒绝、位置分布及提示扰动 → 核何种模型和评价协议存在系统偏差，不能套用一个全局不一致率；拟归 PLATFORM-EVALUATION-SYSTEM。 |
| [2402.14547v1 OmniPred](https://arxiv.org/abs/2402.14547v1) | 传统回归 often 逐任务 fit → 用自然语言格式化参数和评价值并跨任务训练 → 待核 Vizier 任务拆分、新任务组及采样预算是否支持泛化，不能由专有资产上效果推出所有优化问题。实际榜在 02-23；[DeepMind 同家族目录](https://deepmind.google/research/publications/78451/)虽标 02-22，并未给更早公开全文证据；续核该站可读版本，不为 arXiv 和机构另计。 |

代表排除：[2402.14136v1 GDTM](https://arxiv.org/abs/2402.14136v1) 主体是室内追踪传感器采集与数据集，不是多模态基础模型可复用机制；[2402.14533v1](https://arxiv.org/abs/2402.14533v1) 观察三 API 模型的文体及小范围分类，不给跨分布溯源可靠性或模型训练机制。均读原榜完整题摘。暂缓 AI for Science、双用及攻击条目，不追操作证据。

## 次批准入与代表排除

- [02-23 02:17:07Z 原榜](https://web.archive.org/web/20240223021707id_/https://arxiv.org/list/cs/new)：实际 HTML 1,304,734 bytes，SHA-256 `690dca823a91b699235f462cef67dc38ccb03fb06734988cca736feb25458b64`，378 New + 40 Cross + 244 Replace = 662 个不同 family。此轮以榜上分类、标题和必要摘要核语言模型架构、训练与偏好、推理执行/KV、评测与证据、Agent、生成及世界模型、量化与系统成本信号；不是 662 篇全文通读。仅当日榜，不用 Catchup。
- 供非作者准入校准的优先 New：**N6 AgentScope**（本地/远程 actor 与隔离的系统成本；先核公开代码/文字是否同期新增）；**N62 Linear Transformers**（把带预条件的内层学习写成受限 Transformer 类；仅在原设定谈外推）；**N86 COPR**（历史偏好保持与当前偏好学习的比较）；**N187 VLM conformal**（覆盖、集合大小、点准确率分开）；**N232 ClusterClip**（跨簇采样减少长尾缺口，重复上限与同训练预算）；**N341 REINFORCE RLHF**（在线采样成本与监督信号预算不混）；**N362 Snap Video**（时空压缩和高分辨率不同阶段成本、任务和硬件须配对）；**N364 MoE**（分别核权重裁剪与执行跳过，不从活跃专家直接推墙钟）；**N371 RelayAttention**（共享前缀物理读取、各请求自己的状态和 softmax 合并；对照已有复用）。仅作者定位，未投影为已准入或完成。
- 次序保留线索：N181 无动作视频先验（仅安全模拟聚合），N315 Q-Probe（仅普通代码补全，比较选择重加权和微调预算），N338 因果结构设定，N344 能力量级估算，N350 OOD reward 校准，N351 对话评估协议，N372 CriticBench `2402.14809`（与 R659 `2402.13764` 是不同 arXiv ID，未完成家族对齐），N374 实体追踪电路只限该模型和任务。不能把题名初筛写作全部重要排除。
- 优先 New 确版：[N6](https://arxiv.org/html/2402.14034v1) §§4/6、[N62](https://arxiv.org/html/2402.14180v1) §§4–6、[N86](https://arxiv.org/html/2402.14228v1) §§3–4、[N187](https://arxiv.org/html/2402.14418v1) §§III.D/V–VI、[N232](https://arxiv.org/html/2402.14526v1) §§3–5、[N341](https://arxiv.org/html/2402.14740v1) §§3–5、[N362](https://arxiv.org/html/2402.14797v1) §§3–4、[N364](https://arxiv.org/html/2402.14800v1) §§3–4、[N371](https://arxiv.org/html/2402.14808v1) §§3–5。AgentScope 边界：v1 提交 02-21 `04:11:28Z`，02-22 真实原 New/Cross/Replace 定点查均不含，**02-23 原 New #6** 直接确认本次 arXiv 公告；[DataCite](https://api.datacite.org/dois/10.48550/arxiv.2402.14034)登记 02-23 `02:52:52Z`。作者 v1 已链代码，不能反推代码首开秒；[PyPI 0.0.1 的实际文件](https://pypi.org/pypi/agentscope/0.0.1/json)最早上传 02-26 `09:53:41.133543Z`。本窗拟入的是 v1 论文机制，不合计 0.0.1，也不采用 README 回顾标签断言更早 arXiv 已公告。
- Cross：同榜 **C379 AdaGrad** [v1](https://arxiv.org/abs/2402.13794v1)周三 `13:24:14Z` 提交，[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2402.13794) `arxiv.content/findable` 登记 02-22 `05:02:30Z`；名义下界 02-22 `01:00Z` 与登记均在 BJT 02-22，不算本窗，也不改旧日。**C392 SICRN** [v1](https://arxiv.org/abs/2402.14225v1) 02-22 `02:08:35Z` 提交、[登记](https://api.datacite.org/dois/10.48550/arXiv.2402.14225) 02-23 `02:57:49Z`，提议仅限压缩频率路径与双路径状态空间结构的语音增强成本；**C411 PeriodGrad** [v1](https://arxiv.org/abs/2402.14692v1) 02-22 `16:47:15Z`、[登记](https://api.datacite.org/dois/10.48550/arXiv.2402.14692) 02-23 `03:09:41Z`，仅 pitch 相位条件与声码器质量/延迟，不采用身份仿冒用途；**C416 BaM** [v1](https://arxiv.org/abs/2402.14758v1) 02-22 `18:20:22Z`、[登记](https://api.datacite.org/dois/10.48550/arXiv.2402.14758) 02-23 `03:11:17Z`，仅通用生成概率近似、score divergence 的比较及其高斯/理想批假设。**C400** [v1](https://arxiv.org/abs/2402.14434v1) 02-22 `10:26:46Z`、[登记](https://api.datacite.org/dois/10.48550/arXiv.2402.14434) 02-23 `03:03:18Z`，受限为平滑强对数凹目标与并行梯度 oracle；没有项目生成器接用证据，建议主题排除而非断言无新意。后四项的[同期名义下界](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L28)均为 02-23 `01:00Z`，结合当榜和本日 DOI 登记可定 BJT 日，不能给出单篇真实公开秒。C399 AlphaTensor Quantum 与 C401 专域应用不纳相关机制；不取领域实操。

## RelayAttention Books 停点

作者原提出补写 Ch45 的“共享驻留 vs 批内物理共读”；非作者指出并经作者对读 [Ch47 PAT 实际正文](../../../../../books/part-05-inference-system/47-pagedattention.md#L231)：共用 leading 物理 blocks、tile 内跨 query 加载、每 query 的 max/LSE/value partial、兼容与失配回退均已写。[ROADMAP](../../../../../ROADMAP.md) 的唯一现有 owner 为 `INFER-PAGED-ATTENTION`；[Ch45 L236](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L236) 是相邻共享物化与 LSE 场景，不另写。撤回 PRE 待办，日报已改已有覆盖；RelayAttention 系统前缀的窄对照仅留日报，没有 Books 实际写入。

## 具名 Replace 对照

十项[独立准入](INDEPENDENT_ADMISSION_REPLACEMENTS.md)的正式作者证据见[日报 §4](../../24/README.md#4-证据与知识整合)，不是新首发。MuGI 复用 [01-16 已验收母证据](../../../01/16/README.md#L227)和原分；E²-LLM 复用 [01-18 作者母证据](../../../01/18/README.md#L54)和原评分 7，该日尚未独立验收，本次核必要母机制和 v2/v3 受影响位置，不签原日。其他八家族定点查旧报告未读到有效可复用评分，在本次核对的母机制基础上各记唯一一次家族判断：R508/R512/R522/R525/R543/R549/R553 各 `2 + 2 + 2 = 6`，R563 `3 + 2 + 2 = 7`（同稀疏契约下的实际读取与驻留取舍）。各自母稿及实质差异见 §4，这不是给修订新增第二个分，也不投影母稿到本窗。

- **R563 SparQ，建议重要修订**：[v1](https://arxiv.org/html/2312.04985v1)无该硬件段；[v2 §6/Table 3](https://arxiv.org/html/2312.04985v2#S6)新增实际算子微基准及两份 K 布局。A100 40GB、B64/S4096/r32/k128 的 dense、单 K Triton、双 K Triton 为 49/38/16 μs；A10G 为 128/79/31 μs。在原 K/V 缓存合计上多存一个 K，约多 50%，不是所有内存或状态翻倍。6.4 倍是理论传输节省，不是墙钟或端到端吞吐。v2 提交 02-22 `16:07:47Z`，当窗原榜确列。不重打首发分。
- **R586 E²-LLM，建议重要修订**：[v2](https://arxiv.org/html/2401.06951v2)→[v3 App. A.3–A.4](https://arxiv.org/html/2401.06951v3)，v3 02-22 `12:49:10Z` 提交、当窗原榜确列。新增短上下文 Table 7：LLaMA2-7B，4096 原模型与 32K 扩展模型，PIQA 78.1→77.6、SIQA 48.1→45.9，而均值 53.7→54.8，不写“短能力完全保留”。附录 200K 仅有限 PPL，不证新增机制或同预算收益，暂不作为采纳密度。不重打首发分。
- **R508 MCQ/PriDe，建议重要修订**：[v3 App. F/Table 5](https://arxiv.org/html/2309.03882v3#A6)→[v4 App. C/Table 4](https://arxiv.org/html/2309.03882v4#A3)，v4 02-22 `01:40:35Z` 提交。旧版明确资源不足，v4 给 5-shot Llama-65B/2-70B/2-chat-70B 新增行。ARC Llama-2-70B 的 default RStd/Acc 1.4/84.4，PriDe 5%（标成本 1.15×）3.1/84.1，提到 80%（3.4×）为 0.7/86.3；成本是作者比例，不是延迟实测。低预算反侧改变适用范围，不能只当增模型名单。数据人数表符号和编号变化但分数人口不变，URL 表/无 BOS 注记本身不构成证据。本条不重打分，也不把 PriDe 当 N224 的自由回答机制。
- **R608 RAG-Fusion，建议排除修订**：[v1](https://arxiv.org/html/2402.03367v1)→[v2 §局限和未来方向](https://arxiv.org/html/2402.03367v2#Sx7)，v2 02-21 `21:19:39Z`。3 表、2 图题不变；新增讨论 RAGElo/Ragas、本地托管/减小请求规模是后续选项，没有新的评价结果、与变体的实测延迟或已采用的新方法；原人工判读和定性 relevance 反侧仍在。
- **R659 CriticBench，建议排除修订**：[v1](https://arxiv.org/html/2402.13764v1)→[v2](https://arxiv.org/html/2402.13764v2)，v2 02-22 `02:39:02Z`，39 表、29 题注、其余段落相同；摘要的预告仓库由 `gmftbyGMFTBY/CriticBench` 改为 `open-compass/CriticBench`，仍是将开源，不证明有新工具发布。v3 02-23 `02:44:52Z` 晚于原榜捕获，不能用。不要并入 N372。
- **R499 Time Travel，建议只保排除**：[v2](https://arxiv.org/html/2308.08493v2)→[v3](https://arxiv.org/html/2308.08493v3) 02-21 `22:02:26Z`。从防御审计只读聚合表和题注：主结果表及 bootstrap 数值表不变；原 11 个 HTML 表中仅附录提示材料表变动，额外编号是少数定性标签对照例而非新增聚合试验或证明审计特异性。不能写“纯排版”，也不采提示材料、运用或复现。#636 见后文正式对照。

## 同榜主题补漏与候选证据定位

- 首批之后的明确主题信号（读同期榜上完整题摘）：[N44](https://arxiv.org/abs/2402.14146v1)将多风格奖励从静态加权改为梯度量级动态配重，拟保冲突奖励的盲点而非可控内容；[N181](https://arxiv.org/abs/2402.14407v1)把无动作视频的未来 token 先验接到有少量动作标注的策略，只核安全模拟或普通聚合；[N315](https://arxiv.org/abs/2402.14688v1)在冻结模型输出之上做候选完备度受限的采样重权，仅普通软件补全和有限样本优势；[N338](https://arxiv.org/abs/2402.14735v1)用受限二层 Transformer 的梯度重建潜在图，不把假设内结构辨识当现实因果；[N350](https://arxiv.org/abs/2402.14760v1)将 reward 跨分布元训练与测试地再优化分开，定点核 20 个 held-out 域的分组和代价；[N351](https://arxiv.org/abs/2402.14762v1)的准入命题是分轮/能力解聚改变模型比较，不仅是增加对话数；[N374](https://arxiv.org/abs/2402.14811v1)候选机制为跨模型移植所显示的既有实体位置回路与增强，非任意微调保机制。这些仍待准入、证据和 Books 处置，不是完成行。
- [N372](https://arxiv.org/html/2402.14809v1#S3)是 generation、critique、correction 的错例与自身/跨模评价；[R659](https://arxiv.org/html/2402.13764v2)是另一作者团队的 feedback/comparison/refinement/meta-feedback 四维、九任务协议，确定不是同家族。N372 可作为“批评正确与改正成功分测、跨模型评估并不单调”的窄准入提议；不读操作型附录。
- 近邻排除分层：应用/数据（N105 顺序问卷生成数据集，N120 立场分类，N259 图表文本角色分类，N39 室内跟踪数据，C401 专域控制）；综述（R476 知识图谱应用、R592 可解释性综述，不以领域关联升格）；流程组合 [N137](https://arxiv.org/abs/2402.14320v1) 的三角色问答拼接及两基准 F1 没有确证新执行/错误边界，较 N6 actor 运行语义弱。[N344](https://arxiv.org/abs/2402.14746v1)暂只保理论线索，须核“训练集唯一序列”到“技能数”的建模假设才可进一般扩展定律。
- **N154 OpenTab，定点消融后拟入**：[v1 §5/Tables 5–6](https://arxiv.org/html/2402.14361v1#S5)区分表召回、执行生成式结构化读出与最终答案。Table 5 固定 closed-domain，完整 0.710、去掉 Simple-to-Complex 0.539，累积删行选择 0.515、再缩 Reader 0.421，不能将累积消融当各模块独立收益。Table 6 固定 open-domain/top2，带按有效执行结果回退的完整路径 0.523，三个单独档 0.367/0.406/0.390。拟保“把精简结构化读出和回退的证据独立于召回计量”，不授 SQL 执行正确性保证、跨库权限或用户安全。
- **N371 确版预读**：[v1 §3.3 / Table 4 / §5](https://arxiv.org/html/2402.14808v1#S3.SS3)，按段的 softmax 分母合并，不把各段输出平均；只在同一批的共同前缀压低重复读，私有上下文仍逐请求。Llama2-13B、1024 system token、ShareGPTv3 离线表中原 vLLM / prefix sharing / Relay 为 0.66/1.23/1.69 req/s；并非同一基线下所有模型均 +156%，单请求无益、私有上下文变长收益变薄，缓存命中不等每次 decode 不重读。待对照 Ch45/现有 owner 中“共享存储”和“批内物理读取”是否已同时覆盖。
- **N341 确版预读**：[v1 §§3–5 / Table 1](https://arxiv.org/html/2402.14740v1#S5)在 Pythia-6.9B 的 TL;DR 上，held-out 的模拟评判 RLOO k=4/RAFT k=4 为 77.9/73.2；HH(Pythia) 上 RLOO k=2 47.6 高于 k=4 43.7。低方差/MSE 或 value head 并不等策略预计收益，leave-one-out 仍需同提示多次 rollout；不上升为人类胜率、所有训练时延或同预算 DPO 排名。
- **N86 确版预读**：[v1 §§3–4/Tables 2–4](https://arxiv.org/html/2402.14228v1#S4.T2)把当任务拟合、历史参考与 replay 分开；默认 Llama-7B、5% 历史数据、固定次序，COPR 对 DPO+ER 的 AA 0.774/0.758 但 BWT -0.029/-0.024，平均改善并不代表遗忘更小。换任务顺序或 replay 档会变；待正式审阅保守判训练成本和 owner，不能宣称无访问历史或在持续线上对齐成立。
- **N62 确版预读**：[v1 §§4–6/App. C Table 1](https://arxiv.org/html/2402.14180v1#A3)的受限线性注意力将一个模块与标签依赖的更新比例分开；在四层均匀噪声上限 5 的调整损失，GD++/Diag/Full 为 0.344/0.059/0.065，零噪声 GD++ 9.91e-5 略优于另两者。只在模型类别和数据生成器内谈对预条件／步长观点的边界；不是语言模型 softmax 注意力总体解释。

## 同榜后批准入交接

仅 02-23 原榜补漏的具名项。下列是作者按完整题摘与所列直接对照定位的准入请求，不是 §3 已审候选，也不归首批、A/B 或十项修订回执。是否进入正式证据由独立复核决定。

| 榜位 | 候选命题与必要止点 |
| --- | --- |
| N44 [动态多奖励 v1](https://arxiv.org/html/2402.14146v1#S4.T2) | 共享 PPO 里静态标量和动态分配不能只看单指标；Table 2 的组合命中 60.25/56.8、PPL 31.46/32.34（作者动态/二值），同作者也报告重复现象。只取普通风格的聚合收益、分类器代理与独立文本质量，不取特定目标的制备/操纵配方。 |
| N154 [OpenTab v1](https://arxiv.org/html/2402.14361v1#S5) | 表召回、有限结构化读取、下游判答可以分责；Tables 5–6 给累积消融及固定 top2 的 0.523 对各单独档 0.367/0.406/0.390。仅良性离线表格问答，不授 SQL 效果、运行权限或新执行安全。 |
| N181 [无动作视频预训练 v1](https://arxiv.org/html/2402.14407v1#S5.T1) | 公共未来表征先验与动作标注/局部观察分开；§3、§5 Table 1 的有限演示、三 seed 和仿真行为对照可问后续动作预算是否实际减少。只取正常仿真聚合，不取实际设备操作、任务步骤或风险场景。 |
| N315 [Q-Probe v1](https://arxiv.org/html/2402.14688v1#S6.T1) | 不改生成模型，拿冻结模型的嵌入在有限候选上改变选择；MBPP/HumanEval 的有限软件基准与额外 K=48 不能混作等采样。Table 1 PG 0.46/0.34、针对成功训练的 SFT 0.42/0.32；另有更弱的 probe 目标。只用普通软件聚合，不取可用攻击内容或工作流。 |
| N338 [梯度与潜在因果图 v1](https://arxiv.org/html/2402.14735v1#S4) | §§2–5 建立受限两层、合成因果数据和信息差假设下的图边偏向；Markov 的 induction 是特例，不能把统计可识别性移给现实因果或一般架构。 |
| N350 [OOD 奖励建模 v1](https://arxiv.org/html/2402.14760v1#S4) | 共享奖励的跨域外层训练和新域仍做 policy 优化是两份费用；§4 的独立域和内部评估协议必须分清，不能写零适配。只取普通文本任务的效果、评判人口和计算。 |
| N351 [MT-Bench-101 v1](https://arxiv.org/html/2402.14762v1#S3.T2) | Table 2 是 1388 对话/4208 回合/13 任务；作为候选不是因数据规模，而是 §4 的按轮、能力分解与方法排序反侧，待判断评价协议及基模混杂。 |
| N372 [CriticBench v1](https://arxiv.org/html/2402.14809v1#S4) | 与 R659 不同作者与数据协议，独立家族。Figs. 5–6 分测生成、批评、纠正，同模型和跨模型表现不能等同；只用常规推理聚合及判分误差，不读操作指令。 |
| N374 [实体回路 v1](https://arxiv.org/html/2402.14811v1#S4.T1) | 原 Llama-7B 回路在 Goat/FLoat 两个数学微调模型的受控任务中分别 0.73/0.72，原模型完整读出 0.66，但比对应微调全模型 0.82 低。只核定点诊断与稳定功能，不能从共用回路证任意微调不改变机制。 |

同范围代表性排除仍交独立抽检，不以肯定候选回执替代：N137 三角色串接的局部 F1 不直接支持新执行契约；N344 [Scaling Efficient LLMs v1 实际 PDF](https://arxiv.org/pdf/2402.14746v1#page=2) pp.2/7 以 unique sequences 作为技能的代理，还假设自然语料有同形累计概率；条件计数界不能支持实际模型能力或数据倍数决策。稿头 Feb 4 是作者日期，非窗外公开证明，不以日期排除，也不采一般技能 scaling。应用/资料/综述三层的抽样见上节，余项未当成全文队列。

## 后段 Replace 具名筛查

以下均以本日 Replace 榜位和 02:17:07Z 前的实际精确版本读件，不借更晚定稿；仅对影响部位做版本差分。

- **R525 FLATTEN，建议重要修订**：[v1](https://arxiv.org/html/2310.05922v1)→[v2 App. F–G](https://arxiv.org/html/2310.05922v2#A6)，v2 02-22 `13:37:09Z`。新增 flow 噪声和 RAFT/GMA 的定性应力例（噪声仍可出伪影，非误差界）；新 Table 5 给单 A100 32 帧的阶段耗时，FLATTEN inversion 3m52s + sampling 3m45s 与 TokenFlow 3m41s + 3m29s，不能用单个阶段或作者定性表述宣称普遍更快。既有编辑机制不复打分。
- **R549 Monkey，建议重要修订**：[v2 Table 5](https://arxiv.org/html/2311.06607v2#S3.T5)→[v3 Table 5 与 App. G](https://arxiv.org/html/2311.06607v3#S3.T5)，v3 02-22 `06:23:26Z`。旧任务行大部保留；新增 throughput/FLOPS 列与同分辨率去掉全局特征对照。896×896 patch/零独立 LoRA 的表列 throughput 49.634，896×1344/6 为 28.542，TextVQA 67.5/67.3；分辨率、形状、adapter 数共变，不能拆因果或借吞吐值宣称线上延迟。App. G 只报告单点加全局特征指标增益，勿擅写百分点。
- **R553 GistScore，建议重要修订**：[v1 §§5–6](https://arxiv.org/html/2311.09606v1#S6)→[v2 §6/Table 3 与 App. A](https://arxiv.org/html/2311.09606v2#S6.T3)，v2 02-22 `05:15:55Z`。旧稿有逐样本检索与 held-out 结果；新稿明确集合覆盖、贪心选组以及 8-shot StarCoder 解析实验：Set-BSR、Set-GS[M,15]、Set-GS[F,15] 平均 72.1/71.3/75.7。多任务不必胜过 Set-BSR，不能把独立检索微基准的速度直接授给集合和端到端。
- **R582 MuGI，建议重要修订**：[v1 §§3–4](https://arxiv.org/html/2401.06311v1#S4)→[v2 §5/Table 3](https://arxiv.org/html/2401.06311v2#S5.T3)，v2 02-22 `14:50:49Z`。原查询改写/两级检索仍在，新增固定 AMBv2 的生成器交叉比较（IID/OOD、初检/重排/管线）。例如 Qwen1.5-7B vs 72B 的 OOD 初检 nDCG@10 43.7/49.2，重排 48.5/48.4，不能把局部初检增益当统一的模型尺度规律。不取专域数据机制。
- **R578 LLaVA-Phi，撤回与修订分开**：[v3](https://arxiv.org/abs/2401.02330v3)明确 withdrawn，本次不用、不评分。[v4](https://arxiv.org/abs/2401.02330v4)提交 02-22 `07:12:44Z`且恢复可读正文，版权/数据集合不完整的元数据备注仍在。将有效 [v2](https://arxiv.org/html/2401.02330v2) 与 [v4](https://arxiv.org/html/2401.02330v4) 的 §§3–5 比较，方法段和实验数据表数值无改，变化是引文重编号及机器人例证加文献；不是新增机制，也不证明数据授权或重训练已完成。只保留撤回/恢复与许可边界，不以 v3 空壳与 v4 重出现计新机制。
- **R605 DiffStitch / R615 Step-On-Feet**：[R605 v1](https://arxiv.org/html/2402.02439v1)→[v2](https://arxiv.org/html/2402.02439v2) 02-22 `00:05:12Z`，68 正文段/17 HTML 表/10 题注逐文本不变；[R615 v1](https://arxiv.org/html/2402.07610v1)→[v2](https://arxiv.org/html/2402.07610v2) 02-22 `04:53:46Z`，103/13/18 显示同样无变。**R624 BlackJAX** [v1](https://arxiv.org/html/2402.10797v1#S2.SS2)→[v2](https://arxiv.org/html/2402.10797v2#S2.SS2) 02-22 `10:58:50Z`，公众说明是小修/新增技术贡献署名。实际 §2.2 更新描述，从 proposal 生成器名称改成对称与非对称的接受概率组件名，两个采样组件的替换仍原样；没有新 kernel、benchmark 或可绑定日窗的发行证据。这是文档层分责校正，不宣称 API 或算法零改动；三项不作新机制。
- **R635 SlimPLM，建议排除**：[v1](https://arxiv.org/html/2402.12052v1#S3.T1)→[v2](https://arxiv.org/html/2402.12052v2#S4.T3) 02-22 `03:23:55Z`。Table 3 增 Vanilla Chat 作为同页基线，两组数值已逐项在 v1 Table 1；Table 1 的 Direct/Vanilla 名称改写，代理模型的表 3 行没有新测量。不能把对比变易见当新证。
- **R512 ReConcile，建议重要修订**：[v1](https://arxiv.org/html/2309.13007v1)→[v2 §6/Tables 4–5、App. B/Table 11](https://arxiv.org/html/2309.13007v2#S6)，v2 02-21 `23:07:11Z`。StrategyQA 的三投票变体和置信重标定不是全新；正式新增专长模型组合在 MATH 的对照（best single 50.5、debate 48.7、ReConcile 58.3），以及 ANLI 和系数敏感性。它扩大验证范围但模型构成与 API 调用成本不同，不把数学提高算协作本身的等预算收益。
- **R522 Reverse Chain，建议重要修订**：[v2 §3/Table 5](https://arxiv.org/html/2310.04474v2#S3.T5)→[v3 §4/Table 4](https://arxiv.org/html/2310.04474v3#S4.T4)，v3 02-22 `09:53:02Z`。v2 126 API/492 条与 v3 825 API/1550 条是不同评估人群；GPT-3.5-turbo-0301、温度 0.1 保持，所报 GPT-4 自动判定只用 200 样本校人工，作者的 89% 不能写全库准确率。三级参数完成同名消融由 94.9/72.2/46.9 到 92.06/74.19/38.71，组内仍保持顺序，跨版本分数不能写退步幅度或同协议收益。仅限授权的正常工具参数依赖，不取自动攻击链应用。
- **R543 DoIT，建议重要修订**：[v1](https://arxiv.org/html/2310.19651v1)→[v2 §4.3/Fig. 7 及限制](https://arxiv.org/html/2310.19651v2#S4.F7)，v2 02-22 `13:21:27Z`。重建与合成比例主表数值原样；新增以短样本能力间迁移/长度等做代理，关联参数量和数据量扩展敏感性的经验分析。64 样本探测有离群，附录 1000 数据点是另档且多付训练，不是小样本普适预测或原表刷新。只保一般指令微调分析，不采用专域结果。

## 机构补查边界

本轮恢复到实际近邻原件、据各目录内容停：

- [02-27 07:44:26Z Google Research Publications](https://web.archive.org/web/20240227074426id_/https://research.google/pubs/) 解压 197073 bytes、SHA-256 `f1c8e0776e472c4face1a100f6adb081fa177f8df1ddfdd865f9060b42fee94e`，实际首屏 15 个不同作品链接、Year 2024 声明 65，不提供作品日字段。具名定点对齐 [Demystifying Embedding](https://arxiv.org/abs/2310.04475v1)、[Conformal LM](https://arxiv.org/abs/2306.10193v1)、[Chain-of-Table](https://arxiv.org/abs/2401.04398v1)、[Diversity and Diffusion](https://arxiv.org/abs/2311.00056v1)均是已有窗外文本；不能因此把 65 项全划成已读。首位 [Symbolic Tensor Shapes](https://research.google/pubs/dynamic-inference-of-likely-symbolic-tensor-shapes-in-python-machine-learning-programs/)为通用代码运行时形状诊断，只见会议年份、未提供本窗大模型选择差额，不将年字段归入。恢复条件为同期逐日 Publications 或带当时日期的独立作者正文。
- [02-23 00:36:48Z Meta Research](https://web.archive.org/web/20240223003648id_/https://ai.meta.com/research/) 解压 210476 bytes、SHA-256 `2527e6f0bcf6bfdbbbda662d3636a5e309721d4efed69fa996cc76673ba6c249`，标题明确 curated，实际 6 研究卡无本窗日期字段。[02-22 23:12:34Z Meta Blog](https://web.archive.org/web/20240222231234id_/https://ai.meta.com/blog/)正文首个精选为 02-15 V-JEPA，存在 p2，无完整当日日切；止于用于核近邻日期的首屏，不以未来出版顺序证明当日无项。FAIR 全 Publications 归窗入口的近邻索引仅回到 2026，须真正同期目录补证，既有具名水印仍按 02-26 原榜隔离。
- DeepSeek [02-22 01:39:28Z 英语首页](https://web.archive.org/web/20240222013928id_/https://www.deepseek.com/)、[02-25 05:35:55Z 中文首页](https://web.archive.org/web/20240225053555id_/https://www.deepseek.com/zh)分别 20418/25384 bytes，实际上各只给 Chat 和开放平台入口；[02-29 09:52:36Z 平台](https://web.archive.org/web/20240229095236id_/https://platform.deepseek.com/) 2200 bytes、无技术条目（应用壳）。这限定首页，而非当时技术发布零项，配合下面两个具名主线检查停止。
- 在同一历史回放目录查询以 02-23 12:00Z 为标，ERNIE 技术博客最近回 2025-06，Seed 论文目录回 2025-08，Kimi Blog/MiniMax 中文 Blog/Z.ai Research 回 2026。不是当窗快照，不用于零命中；同日可执行的官方实体/主线替代已分列。恢复只需可读同期档/具名作者原件，不扩大到后出机构或恢复暂停来源。

- Google：同期 [Google Research 02 月博客](https://research.google/blog/2024/02/)有 02-22、21、14、13、06、02 实体，无 02-23 日标；[DeepMind Publications 第 6 页](https://deepmind.google/research/publications/page/6/)标 02-23 的 [AlphaTensor Quantum](https://deepmind.google/research/publications/77240/)和 [Genie](https://deepmind.google/research/publications/60474/)分别主题排除和日期隔离。OmniPred 目录只链同一 arXiv，不新计。Research 普通论文库仍无同时期逐日切面，不能称 Google 全站在窗无项。
- Meta：[Engineering 02 月档](https://engineering.fb.com/2024/02/)实际日期 20、12、07、06；只止该索引。FAIR 的同期日切没有恢复；具名水印原件按后文公告日期隔离。
- Anthropic：[02-14 News](https://web.archive.org/web/20240214143224id_/https://www.anthropic.com/news) / [02-29 News](https://web.archive.org/web/20240229121208id_/https://www.anthropic.com/news)及 [02-10 Research](https://web.archive.org/web/20240210054736id_/https://www.anthropic.com/research) / [03-02 Research](https://web.archive.org/web/20240302122948id_/https://www.anthropic.com/research)均为实际目录。02-29 News 解压 210884 bytes、SHA-256 `e04cdc9d6962dbb98d8a3b953ed6a77d68188c752ac704432d1755da526f0b5d`，最新可见 02-16 公司条目，随后是 01-14 研究；03-02 Research 99795 bytes，最新具日技术链接仍 01-14。没有当窗可见条目；只止这些实际目录，不断言所有渠道完整。
- Qwen：官方 [Blog p8](https://qwenlm.github.io/blog/page/8/)实际日卡 03-28、02-04、01-25，包住本窗；[Qwen-VL 当窗 master](https://github.com/QwenLM/Qwen-VL/commits/master/?since=2024-02-22T16%3A00%3A00Z&until=2024-02-23T15%3A59%3A59Z)有效分支、零行且终页；Qwen1.5 仓路径现重定向到 Qwen3，不当作 2024 历史分支零行。
- DeepSeek：现站 Research 无同期日切；[DeepSeek-MoE](https://github.com/deepseek-ai/DeepSeek-MoE/commits/main/?since=2024-02-22T16%3A00%3A00Z&until=2024-02-23T15%3A59%3A59Z)与 [DeepSeek-LLM](https://github.com/deepseek-ai/DeepSeek-LLM/commits/main/?since=2024-02-22T16%3A00%3A00Z&until=2024-02-23T15%3A59%3A59Z)确为两条可用主线且相同 UTC 窗零行；不外推团队的论文/私有工作。
- Seed：按 2024 年 locale 真实实体分页重筛，[论文目录](https://seed.bytedance.com/en/public_papers) en-US 18+17+12=47 个唯一项/声明 52，zh-CN 同年返回零实体但声明 52；Blog en-US 2/31、zh-CN 2/43，均达到实际 `has_more=false`，不是全库。唯一当日日标的 MegaScale 实体 id 21 `1708617600000`（BJT 02-23）只外链 [arXiv v1](https://arxiv.org/abs/2402.15627v1)，提交周五 02-23 `22:10:59Z` 晚于截止，[findable 登记](https://api.datacite.org/dois/10.48550/arXiv.2402.15627) 02-27 `05:09:15Z`，名义下界 02-27 `01:00Z` 与其同 BJT 02-27；未见同期独立可读稿，不计入本窗、不挪日期。剩余目录恢复须原始实体或同期存档。
- 智谱：当前 [Research p2](https://www.zhipuai.cn/zh/research?page=2)实际末页数据 `hasMore=false`，最早列到 2025-12，不是 2024 覆盖。ChatGLM3 短窗主线见 commit `2f688097` 与 `2775b855` 分别在显式 resume 与选最近数字 checkpoint 分支用 `os.path.join`，改掉路径分隔符拼接；`afadd9` 只变量改名、`da1d9f389866acd997807966d4365dfa57bdcf01` 合并。04 UTC 小时 GHArchive 已完整解 227652 行，该仓仅 watch 与不相关评论，不能据此证明合入时已公开；补查后续具名 push/PR。未测运行，也不把它写作存档格式或保存策略变更。
- ERNIE：[PaddlePaddle/ERNIE develop](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2024-02-22T16%3A00%3A00Z&until=2024-02-23T15%3A59%3A59Z)有效分支，精确窗零行且终页，当前技术博客未给当窗历史切面；不外推所有产品型号。
- Moonshot：[Kimi Platform Blog](https://platform.kimi.com/blog) 的 26 份实际日字段最早 2024-05-29，[官方 changelog](https://platform.kimi.com/blog/posts/changelog)相邻旧记录到 04-30，05-29 自记博客空间上线；当前 [Moonlight](https://github.com/MoonshotAI/Moonlight) 是后设仓，不能补当窗团队索引。须当时可读官方发文或旧档，不能据后设目录写当日零发布。
- MiniMax：当前 [英文](https://www.minimax.io/blog)/[中文](https://www.minimaxi.com/blog)实际日期列表分别 17/19 项，最早 2025-10-27/2025-01-15；[MiniMax-01](https://github.com/MiniMax-AI/MiniMax-01)与当前 [Agent 博客](https://agent.minimax.io/docs/techblog)均无当年可验证日切，不能覆盖 2024 abab 技术索引。须同期作者正文/站档。
- 智谱后续：公开 GHArchive 05 UTC 小时 234837 行，此仓五项均 watch；04/05 无匹配 push 或 PR。GitHub commit→PR 请求返回 403，停止，不绕过。两个补丁确有路径正确性 delta，但目前没有能把同一提交/合并与本窗公开事件绑定的原始记录；未获可访问的具名 PR merged/push 证据前隔离日期，不当作主线无改动。

## 官方日期去重

- [Genie DeepMind 目录](https://deepmind.google/research/publications/60474/)标 02-23；[arXiv v1](https://arxiv.org/abs/2402.15391v1)提交 `2024-02-23T15:47:26Z`（周五美东 10:47:26），官方日程最早周日 20:00 美东（UTC 02-26 01:00Z），[同 DOI](https://api.datacite.org/dois/10.48550/arxiv.2402.15391) `registered=2024-02-26T03:02:02.000Z`、`arxiv.content/findable`，两界同为北京时间 02-26。目录标签不重写发榜；是否更早公开了完整作者稿仍需当时可见原件。本窗不采用；候选机制留真实日期处理。
- 对 Meta [水印论文](https://arxiv.org/abs/2402.14904v1)只做日期去重，首稿提交 `2024-02-22T18:55:22Z` 实为周四美东 13:55:22（**在**周四 14:00 cutoff 之前）；日程最早可能是北京时间 02-23，然而 [同 DOI](https://api.datacite.org/dois/10.48550/arxiv.2402.14904) `registered=2024-02-26T02:50:31.000Z`、`arxiv.content/findable`，组合区间跨日，不能单靠登记分配其实际公告日。本窗原榜未将其作为具名证据；待后续直接公告对照，不以 [Meta 目录的 02-21](https://ai.meta.com/research/publications/watermarking-makes-language-models-radioactive/)倒填。
- OpenAI [Weak-to-Strong 活动页](https://forum.openai.com/public/events/virtual-event-weak-to-strong-generalization-2024-02-22) 为论坛活动线索，不将录制或会议标题计入新研究；具名讨论需看是否公开了新实验而非原论文复述。

官方域当窗查询首批使用 `"February 23, 2024"` 与开放模型、训练、安全/可靠性，近邻 02-21～02-26，止于首批及具名招回。其余每日来源、按需触发与 Cross/Replace 精确版本尚待收口。初筛不能充作证据审阅或独立验收。

## 窗外 arXiv 原榜定点复核

只为裁决上节两个具名归属，读取共享 [02-26 02:34:57Z cs/new 原榜](https://web.archive.org/web/20240226023457id_/https://arxiv.org/list/cs/new)，SHA-256 `8a393d5359adcaa32389922a954801207f144d957a0ffa32ec003fe9633d458d`，三段标题实际为 Mon, 26 Feb 24、单页 1–629。Meta `2402.14904` 在 New #60，Genie `2402.15391` 在 New #281。它直接确认当次 arXiv 公告批次在窗外，解决 Meta 的跨日登记歧义；不证明站外此前从未公开。若得到当窗可读作者全文/具时间绑定的官方原件，分别重开，不挪现有候选或触碰窗外日报。

## OpenAI 原件与 Replace #636

- [02-23 12:02:03Z OpenAI Research 原样回放](https://web.archive.org/web/20240223120203id_/https://openai.com/research) HTTP 200，解压正文 SHA-256 `cf8314f8645aba07bc1b8bfc4364415ed545ecc13d1e35a3ef7c9ff70164d3f5`；可见 Research Papers 首项 [Sora 技术稿](https://openai.com/index/video-generation-models-as-world-simulators/)标 02-15。[官方 RSS](https://openai.com/news/rss.xml) 1,441 个 `pubDate` 换算北京时间，本窗 0。具名 [Weak-to-Strong 活动](https://forum.openai.com/public/events/virtual-event-weak-to-strong-generalization-2024-02-22)实际 02-23 01:00–02:20Z；作者页议程是演讲与问答，其关联原 [论文 PDF](https://cdn.openai.com/papers/weak-to-strong-generalization.pdf)也是 [2023-12-14 原文](https://openai.com/index/weak-to-strong-generalization/)链接的技术稿。未发现另发的书面实验或机制；不根据活动当日或录制存在重计旧稿。只有得到当日公开且能区别于旧文的实质证据才复开；未声称逐分钟比对视频。
- 原榜 Replace #636 [Tables as Images? v2](https://arxiv.org/pdf/2402.12424v2) 及直接父版 [v1](https://arxiv.org/pdf/2402.12424v1) 都是 17 页，SHA-256 顺序为 `edba50852f489a93484b8dc084ec6bba8afe4b5eae85f5f50623a933cb87a05b` / `9110e1f9a9fb465b6662ed683a2320d6555af428d1e69bd4fb85165b802e65f5`。逐页文字差异集中在页眉、图例文字读取次序、Figure 6 与 Table 5 浮动顺序、致谢版位；定点核 Table 5 条目与 RQ3 的行区分条件，未见新对照或不同数值，不把重排变成新论文/纠错。首发保留实际日期；如独立抽看图轴与数据后证实数值变化，才定点重开。
