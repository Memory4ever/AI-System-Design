# 2025-03-05 Daily：Books 协调交接

本页依据 [Wegener 独立证据复核](INDEPENDENT.md)。除下列三处明确授权并实际写入外，其他内容是给协调方的可分批建议，不是实际变更、授权锁或写后验收。若并发正文已承载同一命题，改作已有覆盖，不重复落稿。

## 已落稿且独立 POST 通过

用户授予的三处窄 ownership 已实际保存。主协调 Codex（非作者）逐项查阅新增段、两侧正文和原件，[三处 POST 均通过](INDEPENDENT.md#三处实际书稿写后复核2026-12-02)，不代整日验收。

| Owner / 实际位置 | source-family | 独立 POST 范围 |
| --- | --- | --- |
| `INFER-TENSORRT-LLM` / [Ch49 「稀疏与条件计算」开场后、Routed Activation 标题前](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#稀疏与条件计算省掉工作前先保留执行身份)（落稿时第 2990 行） | `SF-2025-GITHUB-TENSORRT-LLM-2851` | [#2787 实际 diff](https://github.com/NVIDIA/TensorRT-LLM/pull/2787.diff)：`bid` 保留临时 workspace 索引，`slot` 索引持久 finished/end ID/累积分数；未写动态 API、全 logprob 保证或运行复现 |
| `TRAIN-PPO` / [Ch32 「Value、Return 与 Advantage」末端、旧策略概率之前](../../../../../books/part-04-training-system/32-ppo.md#valuereturn-与-advantage)（第 100 行） | `SF-2025-ARXIV-2503-01491` | [原文 §3，Alg. 1、§4](https://arxiv.org/html/2503.01491v1#S3)：初始固定策略回报训练 critic，actor advantage 和 critic return target 分取 λ，未授无偏或长 CoT 普适结论 |
| `MODEL-LONG-CONTEXT` / [Ch22 「从 Dense Checkpoint 迁移到 Hybrid State Model」](../../../../../books/part-02-model/22-long-context.md#从-dense-checkpoint-迁移到-hybrid-state-model) 中 mLSTM 双路径段之后、Norm/MLA 路径之前（第 1442 行） | `SF-2025-ARXIV-2503-01496` | [原文 §3 Eq. 6–10](https://arxiv.org/html/2503.01496v1#S3)：`W_K` 双用途而不是以 gate 替换 key；窗口 KV 与 recurrence 同存，含额外全注意力层时不赠全模型固定状态 |

Ch45 的 PSA、EliteKV 与 Ch38 的 PipeOffload 当时和 03-06 同章，冻结实际写入。RSQ 未随 #2787 修改，现已按下文关闭为仅报告。没有修改 State、索引或其他 Books。

<a id="ch72-google-cfa-单段待-pre"></a>

## Ch72 Google CFA 独立 POST 通过

唯一 owner：`PLATFORM-SECURITY`。主协调独立 PRE 通过，依授权在 [Ch72「Weight Streaming 的保密边界在片上明文状态才结束」小节](../../../../../books/part-06-ai-infrastructure/72-security.md#weight-streaming-的保密边界在片上明文状态才结束) 保存单段（第 704 行），上肩为第 702 行，原下肩移到第 706 行，两肩文字与章尾未改。写前复查 Ch72 工作树、暂存区均与 HEAD 一致（原 blob `9301ed75e64c71955e7a4bbe0797ac5b8ddceb6e`）。主协调核 Git 差分、原证及两肩，独立 POST 通过。

- 上肩：以「VM 机密执行仍可能把 Guest 内管理权留在应用 TCB」开头，以「完整 provisioning、验证、CPU–GPU I/O 及回归均计费」结束。
- 下肩：以「秘密也可按『谁形成表示、谁算数值、谁批准 effect』拆成三个信任域」开头。

> 当数据持有方还要求外部能查到获准的处理路径，远程证明和签名背书本身并不够：背书可能只交给某台设备，外部看不到。可以把公开透明日志的纳入证明设为上传前置条件，让客户端核验账本二进制和数据访问策略的签名背书，并确认对应背书已记入约定日志。[Gboard 的生产披露](https://research.google/blog/discovering-new-words-with-confidential-federated-analytics/)采用这条路径，后续仍由通过证明的账本按策略发钥。纳入证明依赖对约定日志签名方的信任，只说明对应签名背书已有公开记录，不证明代码按预期运行、DP 预算正确或 TEE 无漏洞，也不代表已采用多方独立背书。签名、日志登记、客户端验签和验纳入证明，以及外部复现构建与审阅都计费。若要求公开可查而签名、日志证明或其绑定无法核验，就不上传，或改走符合相同保护要求的已核验本地或独立可信路径。<!-- source-family:SF-2024-ARXIV-2404-10764 -->

原件：[v1 §3.6](https://arxiv.org/html/2404.10764v1#S3.SS6)、[v2 §3.8](https://arxiv.org/html/2404.10764v2#S3.SS8)与当日公告。[独立 PRE/POST 记录](INDEPENDENT.md#google-cfa-实质修订证据与-books-写前复核)只签此稿，不代整日验收。

<a id="本次实际落稿待独立-post"></a>

## 本次三处独立 POST 通过

只按三处窄位授权和[独立 PRE](INDEPENDENT.md#前三项-books现文与精确稿-pre)保存，按 PRE 顺序执行。Ch20 原工作树无差分；Ch31 既有差分不在下列两个位置。写后自读三段与原两肩，去掉新增段及其后空行所得两个 Git blob 均等于各自写前版本；未修改原段、章末或暂存区。主协调已对实际段、直接两肩与 Git diff [独立 POST 通过](INDEPENDENT.md#三处实际-books-写后复核)；下方保留作者实际写入凭据。

| 处置与唯一 owner | 实际位置与 POST 两肩 |
| --- | --- |
| Self-Calibration → `MODEL-SAMPLING` Ch20 | [预算小节](../../../../../books/part-02-model/20-sampling.md#统一核算生成筛选与选择的预算) 第 737 行；上肩第 731–735 行生成/筛选全费，下肩第 739 行 NAR/CTC。只采离线答案组相对置信质量、在线单响应读出；保硬 cap、固定小批和独立 verifier。 |
| Four Habits → `TRAIN-RLHF` Ch31 | [可验证反馈小节](../../../../../books/part-04-training-system/31-rlhf.md#rlhfrlaif-与-verifiable-reward) 第 705 行；上肩第 703 行终局 verifier，下肩第 707 行中间提案奖励。只采匹配底座下的起点行为，不扩到通用错误示教。 |
| DR-RLHF → `TRAIN-RLHF` Ch31 | [偏好分账小节末](../../../../../books/part-04-training-system/31-rlhf.md#个性化-agent-rl-必须把通用能力与个人偏好分账) 第 478 行；上肩第 475–476 行偏好回退及原 end marker，下肩第 480 行奖励模型识别标题。两种抽样对象各自设 TV 邻域，Chat Hard 反退限奖励模型，实测 PPO 不继承 NPG 界。 |

## 开放 Books 状态

本批原开放七项已关闭：按[共享章三项 PRE](INDEPENDENT.md#共享章节三处窄写前及-flashmask-v2-回读)和 [Euclid 四项 PRE](INDEPENDENT.md#四处开放-books-候选的独立写前复核)，独占写权仅限下列七处，全部已落盘并获[独立 POST](INDEPENDENT.md#本轮七处追加-books-写后复核通过)。前七处签收继续有效，不代表日级签收。下表行号供回读，定位仍以两肩为准。

| 实际段 | 材料与唯一 owner | 直接两肩 |
| --- | --- | --- |
| 第 3594 行 | [ReMDM](#remdm--multimodal-generative-paradigms--ch24) → `MULTIMODAL-GENERATIVE-PARADIGMS` Ch24 | CDLM 错误条件段及原标记后、视觉条件段前。 |
| 第 347 行 | [Large-Scale Data Selection](#large-scale-data-selection--train-data--ch27) → `TRAIN-DATA` Ch27 | 固定 subset 比例成本段后、小预算去冗余前。 |
| 第 2823 行 | [STAR-Gen](#star-gen--multimodal-embodied-vla--ch26) → `MULTIMODAL-EMBODIED-VLA` Ch26 | 实机闭环验收段后、可执行性课程训练前。 |
| 第 916 行 | [DuoDecoding](#duodecoding--infer-speculative-decoding--ch48) → `INFER-SPECULATIVE-DECODING` Ch48 | SpecStream 同 GPU 空窗及原标记后、CPU 执行 target chunk attention 前。 |
| 第 148 行 | [PipeOffload](#pipeoffload--train-pipeline-parallel--ch38) → `TRAIN-PIPELINE-PARALLEL` Ch38 | 「分块、保存与重算怎样共同选择」标题后、长序列 Attention 例前；1F1B 和 ChronosPipe 不变。 |
| 第 1152 行 | [EliteKV](#elitekv--infer-kv-cache--ch45) → `INFER-KV-CACHE` Ch45 | Gemma4 精确别名成本段后、跨层共享小节前；不重复 Ch15 的原生 MLA。 |
| 第 1070 行 | [RefreshKV v2](#refreshkv-v2--infer-kv-cache--ch45) → `INFER-KV-CACHE` Ch45 | SnapKV-D 只刷新可见 KV 段后、未知未来的重建评分前；Beyond RAG 不变。 |

## 首批协调记录

### Four Habits → TRAIN-RLHF / Ch31

已实际写入，以上方位置为准。实稿如下；不改 Ch29 的 SFT loss 所有权。[精确 v1 §3.1–3.5](https://arxiv.org/html/2503.01307v1#S3) 用同底座条件，不是 Qwen/Llama 跨模型差异。

> 可验证的终局反馈能筛选已采出来的轨迹，却未必能让起点策略采到值得强化的中间行为。[Four Habits v1](https://arxiv.org/html/2503.01307v1#S3) 固定 Llama3.2-3B 和 Countdown，含核验、回溯等行为的示教比空 CoT 或等长占位更能支持后续 RL；含这些行为的错误解在该设置下也能提供相近的启动效果。这区分初始化可探索的行为与答案标签，不是说答案正确性或外部验证可省；应分别核算示教数据和 RL 预算与 held-out 成功率。<!-- source-family:SF-2025-ARXIV-2503-01307 -->

### DR-RLHF → TRAIN-RLHF / Ch31

按独立 PRE 的限定修订实际写入：

> 明确偏好人口后，仍不能把奖励拟合对训练分布变化的稳健性移交给 policy optimizer。[DR-RLHF v1](https://arxiv.org/pdf/2503.00539v1)分别在成对比较分布和策略优化的 prompt 分布上设 TV 邻域，各自按本阶段目标选择不利重权。训练了鲁棒 reward 不等于后一步已经做过这次检查。半径依赖数据支持和估计，较大值并不单调改善；论文的奖励模型对照中，平均分上升而 Chat Hard 反退。理论用指定线性结构和自然梯度，实测 PPO 不继承其收敛界。应分开核算加权、拟合、rollout 与分组回归；没有可信偏移范围或分组退步时，保普通拟合/更新以及分组验收，不把重权当任意标签污染或部署稳健保证。<!-- source-family:SF-2025-ARXIV-2503-00539 -->

### VC-PPO → TRAIN-PPO / Ch32

下文是早先拟案。最终落点改在本章 GAE 与 value loss 之后，见上方实际位置。[精确 v1 §3–4](https://arxiv.org/html/2503.01491v1)。

> 长轨迹里，critic 起步偏差和稀疏终局反馈的传递距离是两件事。VC-PPO 在 PPO 前用终局回报监督 critic，再分别为 actor 的 advantage 与 critic 的回归目标选择 GAE 的 λ；不要求两个消费者共享同一个偏差–方差旋钮。作者在所测 Qwen 长 CoT 的同表消融中分开比较两步，但多做 critic 预训练不保证单调改善；不能据此断言 PPO 普遍不适合长 CoT，或这两个因素穷尽训练崩溃的原因。

### Liger → MODEL-LONG-CONTEXT / Ch22

已落稿，以上方实际位置为准。[精确 v1 §3–4](https://arxiv.org/html/2503.01496v1#S3) 说明 K 投影继续用于 key，同时用无参数聚合派生 gate，不是用门控替代 K 路径。

> 将已有注意力层转为门控递归时，预训练 K 投影仍产生 key，并在同一输出上用无参数变换派生门控；双用途参数、两类部署状态与后续 LoRA 恢复分别核对。约 93% 是 Llama 受测指标相对底座的恢复，不是通用准确率或数据节约率，故未在书中写入数字。

### PipeOffload → TRAIN-PIPELINE-PARALLEL / Ch38

实际位置：[分块、保存与重算怎样共同选择](../../../../../books/part-04-training-system/38-pipeline-parallel.md#分块保存与重算怎样共同选择)小节开头，见上表。旧拟稿保留下文；实稿按 PRE 改为检验卸载后的新峰值，不插入 1F1B 背景。原件为[精确 v1 §2–5](https://arxiv.org/html/2503.01328v1)。

> 固定 pipeline 排程时，卸载比例不能替代卸载对象的选择。[PipeOffload v1](https://arxiv.org/html/2503.01328v1#S2)优先考虑激活生存期较长的阶段；不同排程下，阶段对峰值的贡献会变。仍要用实际在途 microbatch 对应的驻留轨迹检验：如果副本在原峰值时还驻留 GPU，卸载的总字节不能计作该峰值的节省。把实测峰值、重载等待、host 缓冲和完整吞吐分开记账；传输赶不上消费或 host 放不下时保 GPU 驻留或重算。论文跨 PP/TP 的整套吞吐差额不是固定排程的单因 offload 消融。<!-- source-family:SF-2025-ARXIV-2503-01328 -->

## 明确不重复写

- EAGLE-3 → [INFER-SPECULATIVE-DECODING / Ch48](../../../../../books/part-05-inference-system/48-speculative-decoding.md#drafter-的演进从辅助模型到受治理的-serving-artifact)：已有 feature loss、低中高层融合、自产驱动和 target 绑定，不重复。
- SEM-CTRL → [MODEL-SAMPLING / Ch20](../../../../../books/part-02-model/20-sampling.md#约束输出合法前缀完整序列与内容正确)：已有合法前缀、完整输出与内容正确的三分；保留报告中的 ASG+MCTS 有界实例，不重复原则。
- UVA → [MULTIMODAL-EMBODIED-VLA / Ch26](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#world-action-model)：这里已有共享训练、分头消费以及动作推理可删视觉辅助头，v1 仅作报告实例。
- KVCrush 与 SDRT 仅报告：前者的特定分桶例不重复 Ch45 冗余修正/集合选择，后者尚未给出超出受限 LLaVA/Mistral 的通用表示条件。
- Adaptive IPI 防守评价 → [PLATFORM-EVALUATION-SYSTEM / Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#自适应出题同时改变测试人口反馈权限与停止规则)：既有正文已经分开人口、预算、停止规则与结果外推；本篇仅留论文的防守反证。未重写 Ch72 的生产权限边界。
- AlphaGeometry2 v2 → [AGENT-PLANNING / Ch79](../../../../../books/part-07-agent/79-planning.md#从原始语义到形式对象的边界)：已有编译资格、求解和证明各自验收。复核 v2 后只在日报记载初始化/拓扑筛选这一实现差别，不用不可比的计时或有冲突的打印式另立论点。
- [追加十四项经独立复核](INDEPENDENT.md)，均只留日报：DDO / CacheQuant / DiffRhythm（Ch24），WeightedKV（Ch45），AdaptVis / Visual-RFT（Ch23），ST-BoN（Ch20），DOVE（Ch66），PreSelect / SampleMix（Ch27），LADDER / Safety Tax（Ch31），Phantom（Ch26），U-NIAH（Ch76）。没有衍生新书稿或请求写权限。
- PSA → Ch45 已有「从固定 Top-k 到估计 Attention Mass」正文 932–953 的累计权重、稀疏精算、未选 KV 慢层可取，也已有物理 I/O 预算。论文的逐块早停和层级分配是实现例，保日报，不写第二套通用读/算分责。
- ToolRet → Ch78 第 325 行和「Tool Discovery 与选择」开头已明确检索漏召、选错和实参责任。oracle/ranked 的输入干预实证留日报，不用一次受限对照再立一条同义归因原则，也不把 oracle 当权限。
- CoSMoEs → **已有覆盖**：[MODEL-MOE / Ch21「Router 连续性必须与 Expert Residency 共同设计」](../../../../../books/part-02-model/21-moe.md#router-连续性必须与-expert-residency-共同设计) 当前第 1289–1299 行已逐项解释逐 token 改选的搬运代价、质量与批均衡之外的时序约束、相邻 token 重叠的训练目标、runtime 对实际驻留/搬运的所有权及全驻留回退。BlES 的软变化 × 硬计数、服务器性能反侧仍在日报；这一个损失实现不产生新的职责或采用条件。撤原 Ch21 PRE。
- RSQ → **仅报告**：[INFER-TENSORRT-LLM / Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md) 当前第 1175 行已解释 activation row 重权改变重建二阶矩、不是运行时删 token；第 1856 行已要求旋转和重构/补偿联合验收并保质量反侧，第 2192 行已明确 GPTQ 类实测的校准代价不等推理快。RSQ 新证据只到特定 AR GPTQ/QuaRot 的强度交互和任务反退，留日报，不把它写成一般定律或产品支持。撤原 Ch49 PRE。

## 推理和缓存

### DuoDecoding → INFER-SPECULATIVE-DECODING / Ch48

位置：接既有 SpecStream 段之后，精确两肩见上表；不在 Accepted Progress 处另写。

> 与在同一 GPU 寻找空档不同，[DuoDecoding v1 §3](https://arxiv.org/html/2503.00784v1#S3)让 CPU 沿带未验证尾部的共同输入继续草拟，同时 GPU 验证上一轮的尾部；若此前的尾部被拒，新草稿随分歧丢弃，不进入已提交状态。草稿步数按 CPU 单步时间与 GPU 验证窗口估计，还要计概率同步、首次草稿和分歧重起。受测机上的 TTFT 仍高于普通 AR；个别负载的静态两序列也略胜动态分支。硬件、链路、并发或接受率不匹配时，保同设备方案或普通 AR。<!-- source-family:SF-2025-ARXIV-2503-00784 -->

### EliteKV → INFER-KV-CACHE / Ch45

实际位置：[压缩表示：从少存条目到降低每条记录的成本](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#压缩表示从少存条目到降低每条记录的成本)的 Gemma4 精确别名段后。下文为先前拟稿；实稿明确 K/V 联合分解及各自上投影，见上表。

> 对含 RoPE 的 K，缓存压缩不能把旋转顺序当作实现细节。[EliteKV v1](https://arxiv.org/html/2503.01586v1#S3)在校准时按头用原注意力分数挑要保留的旋转频率对，把非旋转 K 与 V 投到共享低秩 latent；选频不是运行时重选，也不等训练了新的频率。设备同时保旋转分支和 latent，选频、模型适配和 kernel 的费用都要计；缩减的是 KV 表示大小，不等整机 HBM 或无训练加载。旋转语义、kernel 或质量回归不允许改表示时，保原 KV 或可逆工程路径。<!-- source-family:SF-2025-ARXIV-2503-01586 -->

### RefreshKV v2 → INFER-KV-CACHE / Ch45

> 刷新步用全历史给 KV 评分重选，与同一步用全历史的 V 生成注意力输出，是两个选择。[RefreshKV v2 §5.2 表 4](https://arxiv.org/html/2411.05787v2#S5.SS2)保留完整 KV；固定每 10 步刷新、0.5K 输出长度组的 HTML→TSV 对照中，两种刷新输出方式得分相同，关闭刷新退步，两种方式均落后完整 attention 基线。只对稀疏集聚合仍要付全历史评分，不能外推其他任务或总显存。完整历史驻留、刷新重扫、重选与端到端延迟都入账；存不下、刷新信号不稳或质量退步时，保已验证的稀疏方案或完整 attention，不能说已逐出的 KV 可恢复。<!-- source-family:SF-2024-ARXIV-2411-05787 -->

### TensorRT-LLM #2851 → INFER-TENSORRT-LLM / Ch49

已落稿，以上方实际段为准；动态 processor 公告仅留日报。

> 批内的紧凑工作行不等于持久请求槽。TensorRT-LLM 的 [beam search 修复](https://github.com/NVIDIA/TensorRT-LLM/pull/2787.diff)保留 `bid` 定位本轮临时结果，却先经 `batchSlots` 得到 `slot`，再读取该请求的 finished、end ID 与累计分数。压紧或复用请求槽时应分别核验两套索引及相应状态寿命；单 kernel 修复不是所有 logprob 路径的保证。

### Self-Calibration → MODEL-SAMPLING / Ch20

已实际写入，[统一核算生成、筛选与选择的预算](../../../../../books/part-02-model/20-sampling.md#统一核算生成筛选与选择的预算) 的两肩见上表。第 329 行的单轨迹末答监督不动。

> 预算判断也可以不在每个请求上先付齐多次采样，再计算一致性。[Self-Calibration v1](https://arxiv.org/html/2503.00031v1#S3)离线按最终答案分组，用同一模型给各响应的置信度计算答案组占全候选的置信质量，将它作为一致性监督；在线则对已生成的一条响应读出置信，用来决定是否追加候选或作为投票权重。这与判断当前前缀和同一条长轨迹末答是否一致不同。多个答案可以一致地错，平均 responses/query 既不是单请求 cap，也不是等墙钟。离线造样和训练、额外置信读出及继续采样均计费；代理漂移或预算失配时，保硬 cap、固定小批或独立 verifier，不以高置信批准答案正确。<!-- source-family:SF-2025-ARXIV-2503-00031 -->

## 生成、数据和 Agent

### ReMDM → MULTIMODAL-GENERATIVE-PARADIGMS / Ch24

位置：[Self-revision：并行位置必须在 Commit 前保持可撤销](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#self-revision并行位置必须在-commit-前保持可撤销) 的修订机制段；不重复 commit 安全原则。

> 重掩码可以不是外接启发式：[ReMDM v1](https://arxiv.org/html/2503.00307v1#S3)在给定真值的逆向转移中，从已揭示状态分出一段受界概率退回 mask，并调整未揭示位置的转移，使指定单时刻边缘保持；重掩码概率为零回到原 MDLM。此性质不保证有限 denoiser 的联合生成分布、每轮纠错或更短墙钟。应与强未重掩码基线按同预算比较，质量失配时保守停止。<!-- source-family:SF-2025-ARXIV-2503-00307 -->

### Large-Scale Data Selection → TRAIN-DATA / Ch27

位置：[Data Selection 要从单点评分演进为 Recipe Search](../../../../../books/part-04-training-system/27-data.md#data-selection-要从单点评分演进为-recipe-search)。

> 数据选择扩规模需分开两条验收轴：固定选中量时扩大候选池，测候选增加是否改善下游结果及值不值额外搜索；固定池时扩大选中量，另测增量数据值不值额外训练。[Large-Scale Data Selection v1 §4](https://arxiv.org/html/2503.01807v1#S4)做了两类对照，小池排序不能直接外推到百万量级。应保匹配的随机基线、评分和训练成本与分布外测试；最大池中未运行的高成本方法不能记为失败，扩大子集的结果也不能扩给没参加该对照的方法。<!-- source-family:SF-2025-ARXIV-2503-01807 -->

### STAR-Gen → MULTIMODAL-EMBODIED-VLA / Ch26

位置：[可执行评测先暴露控制缺口，低延迟生成再缩短缺口](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#可执行评测先暴露控制缺口低延迟生成再缩短缺口) 的实机分项验收处。

> 实机泛化可从同一基础任务构造变体，并标明它改变了图像、指令还是任务所需动作。[STAR-Gen v1](https://arxiv.org/html/2503.01238v1#S4)区分只改措辞的语义扰动和同时改变输入与所需动作的扰动；例如改物体位置即使指令不变，也不能当作纯视觉变化。部署需要组合变体时应单独设对照，不从边际得分外推；论文已有有限组合测试，不能覆盖未测组合或作单一因素归因。记录变体构造、每项试验次数与重试条件，计入真机重置和评估费用；不能控制扰动或结果不稳时保原任务及独立闭环验收，不把平均成功率当控制安全。<!-- source-family:SF-2025-ARXIV-2503-01238 -->
