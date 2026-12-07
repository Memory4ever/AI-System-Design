# 2026-12-02 Daily：arXiv 模型、后训练、Agent 与检索

仅覆盖北京时间 2026-12-01。检查于 2026-12-02 09:11 起（UTC+08:00）。主依据是 arXiv `/new` 明示 `Showing new listings for Tuesday, 1 December 2026` 的当期 New/Cross/Replacements，所有组显示全部；同标签 `/recent` 是不含替换的交叉检查。部分 `catchup/<category>/2026-12-01` 返回零或少量项，与完整 `/new` 不一致，不据此断言无命中。按 [arXiv 公告规则](https://info.arxiv.org/help/availability.html#announcement-schedule)，当批对应纽约 2026-11-30 周一晚、北京时间 12-01；以 [2611.41906](https://api.datacite.org/dois/10.48550/arXiv.2611.41906)（Submitted `2026-11-30T18:59:37Z`, registered `2026-12-01T11:02:33.000Z`）和 [2611.39847](https://api.datacite.org/dois/10.48550/arXiv.2611.39847)（Submitted `2026-11-29T16:38:04Z`, registered `2026-12-01T10:09:34.000Z`）两个 `arxiv.content`/`findable` 精确根 DOI 补验批次，均支持同一北京时间日；登记字段非实际公告时刻。

| 原始入口 | New / Cross / Replacement | 公告停点 |
| --- | ---: | --- |
| [cs.CL](https://arxiv.org/list/cs.CL/new) | 142 / 78 / 124 | #344 |
| [cs.LG](https://arxiv.org/list/cs.LG/new) | 282 / 273 / 305 | #860 |
| [cs.AI](https://arxiv.org/list/cs.AI/new) | 208 / 392 / 272 | #872 |
| [cs.IR](https://arxiv.org/list/cs.IR/new) | 19 / 18 / 15 | #52 |
| [cs.MA 补检](https://arxiv.org/list/cs.MA/new) | 18 / 21 / 17 | #56 |

这些是原始宽入口、含重复的分组规模，不是全量审查分母。按模型几何和优化（Transformer、attention、Muon、长窗、状态）、数据与后训练（distillation、RL、sampling、credit）、Agent 执行和评价（tool use、orchestration、budget、state、provenance、handoff）、检索与记忆（evidence、recall、stopping、drift、compaction）、纠错与撤回（withdrawal、correction、revised proof、major revision）及同义表达查题、补浏览首尾的高信号标题和更正评论；潜在贡献读完整摘要，再定点核方法、实验、限制。只按根 ID 计一个家族；Cross 不另计公开，Replacement 不当首发。以下首次事件均属 2026-12-01 除非明确说明早期根稿；所列均为作者证据，未复现。

## [When and Why Muon Wins: A Complexity-Theoretic Separation from SGD — 2611.41906v1](https://arxiv.org/html/2611.41906v1) — 2 + 2 + 3 = 7

§§1.3、3.2–3.3、4.4 Theorem 5、5.1–5.3、6、App. D。欧氏光滑下 SGD 的既有最优性不是被推翻；换成算子范数光滑、核范数平稳度及矩阵噪声协方差界，比较固定步长/EMA 算法族的最坏随机梯度查询数。相对矩阵符号更新，SGD/SGDM 的确定性项多出较小矩阵维数 `m`，随机项多 `m χ(Σ)`；Muon 定理要求 `m≥3` 以及零噪声或协方差秩至少 2。CNN 与 LLM 实验补测谱集中：ResNet-20 对照中末端接近；nanoGPT / LLaMA 至 1.34B 是训练对照，Pythia-6.9B 是既有 checkpoint 探测、不是 7B Muon 从头训练。查询数不含极分解、Newton–Schulz、带宽和通信，既不是相对 AdamW 结论，也不是 wall clock。§1.3 明示旧会议稿覆盖向量分离与无动量矩阵更新；本事件只保留新增的矩阵 SGD/SGDM 分离和动量下界，不重复认领旧主张。归 `TRAIN-PRETRAINING` Ch28；可考虑在优化器边界简述几何和计量口径，不抄通用优选规则。

## [EnvOpt: Closed-Loop Environment Optimization for Agent Post-Training — 2611.41901v1](https://arxiv.org/html/2611.41901v1) — 2 + 2 + 2 = 6

§§3–5、Figs. 3–5、App. A/C/D：可执行环境不是普通文本数据；保留失败轨迹到目标、可执行任务/奖励及训练反馈的关联，分别修正任务生成失焦、验收不忠实和奖励饱和。以三个工具基准的 public split 指导迭代、private split 只测最终 checkpoint，GRPO 用 Qwen3 4B/8B/30B；与同样 agent 基线对照，4B 私有平均 38.30%，高 17.96 pp；learnable 定义为训练组 reward 非常数，21.4%→58.5% 是任务比例而非标签真率。4B 同模型、预算、训练设置的组件消融 (§5.4/App. D.4) 支撑互补，非独立多轮训练复现；三次评价重跑不是三个独立演化 seed。需计入构造、任务执行/复验及试训练，不从 benchmark gain 宣称通用递归自改良或真实环境授权。归 `TRAIN-DATA` Ch27：仅报告可执行奖励合格性及训练反馈分责实例。

## [MExAS: Measuring Exhaustive Agentic Search — 2611.41869v1](https://arxiv.org/html/2611.41869v1) — 2 + 2 + 2 = 6

§§2–4、Table 2、Limitations、App. B.5/C/D：固定闭集和逐文档目标，在十份任务用文档 ID 衡量 precision、recall；阅读覆盖与 agent 自报是否完整单独审计。半库对照的逐文件穷尽基线召回 80.8%，接近 Opus harness 81.9%，精度更低（弱 reader），所以“读全”也不等于“认全”，更不等于完整答案；64.4% 是论文所报全库最佳 F1，不是召回。证据是否呈现（包括对子 agent）只证可见，不证实际阅读或语义识别；语料标签漏项、特定 harness/任务和重复采样规模限制外推。成本含所有阅读与生成，不用固定模型代替成本归因。归 `AGENT-RAG` Ch76：已有初检、交付、消费分层；仅报告完整集合目标需要单独量完备性，开放库不得用自信停止代证书。

## [Seen Is Set in Stone: Do LLM Agents Know When Not to Look? — 2611.41883v1](https://arxiv.org/html/2611.41883v1) — 2 + 1 + 2 = 5

§§3.2–3.5、4、5.1–5.4、Figs. 2–3、Tables 1–2、Limitations：同一组信息读取规则，有无锁定机制只改变读取后的可行变更，精确解用于同隐藏情境对照。60 审计构造世界；Don't-look 子集 30 世界、每模型每条件 360 episodes。三种模型在无锁时保留解题能力，但有锁仍频繁读到阻断必要变更的记录；规则里提醒一次减少约三分之一至一半，在每记录就地附无对象映射的相同提醒，对三者 trap 率约 3%/6%/1%，另一模型不获益。换写规则与必须读的分组用于区分盲目少读。人为时间旅行规则不是生产 API 证明；迁移只是一条假设：执行器应区分字面读取与实际效果，提示不是授权和状态提交。归 `AGENT-TOOL-CALLING` Ch78；仅报告有局部对照的具副作用读取失败案例。

## [SuffiCE: Densifying Supervision for Context Compaction — 2611.41420v1](https://arxiv.org/html/2611.41420v1) — 2 + 2 + 2 = 6

§§3.2、4.1–4.3、5.1–5.5、Tables 1–2、Fig. 4/App. H、Limitations。先产压缩摘要但延后生效；保完整上下文走三步，回放同后缀到压缩视图按动作 logprob 差给局部奖励，处理任务总 reward 无法拆出压缩失败的 credit 问题；另有 context budget 奖励。Qwen 4B 与 7B、150 步、batch 16、每任务 8 条；在一般工具环境与购物环境对比同样可压缩 GRPO、无压缩及其它基线，三 seed；WebShop 4B task score 77.1%→84.4%。额外评分前向付费；论文 per-step 对照较压缩 baseline +5.7% 只成立于其一套 7B 任务设置，不是部署代价。局部后缀可能继承 full-context 策略错误，不保证事实保真、远期可恢复或压缩越短越好；不把暂缓的领域应用当作独立发现。归 `AGENT-CONTEXT` Ch75；仅报告不同于直接监督下一步证据的训练时间干预。

## [Where Self-Evolving Memory Systems Lose Their Gains — 2611.39847v1](https://arxiv.org/html/2611.39847v1) — 2 + 2 + 3 = 7

§§2–6、Table 4、App. B/C：在三个会话记忆基准把重放不改版、单阶段重跑、独立题级标签与父/子配对验收分开。半数以上被接纳的增益落在重评波动内，shared prompt / memory edit 可修复一题却损伤其它题；改版后必须同时跟踪稳定 repair、regression 和自然答案 flip。MemPro 主试验在 154 dev/1,386 held-out 上加入已验证 feedback、修复轮和 paired acceptance：主试验各臂 held-out 约 +3–4 pp、对旧循环的差异不显著；E1+repair 跨运行 held-out 增益 SD 0.29 pp vs E0 2.00，重复评价本身不能解释匹配次实验中的全部变化。不可把约 +3–5 pp 当作相对所有原循环的已证增益，不把多次同一 judge 当独立真值。增加重复、修复和标签成本。归 `AGENT-MEMORY` Ch77；可考虑增补演化 loop 的“无改动重评基线 + 同例净回归门”与持久记录正确性分开。

## [Muon-LoGo: Local Orthogonalization with On-Demand Global Corrections — 2611.39929v1](https://arxiv.org/html/2611.39929v1) — 2 + 2 + 2 = 6

§§4.1–4.4、5.2–5.4、6–7、Tables 1–3、§9/App. A：每矩阵根据 TP shard 谱范数离散度以及该矩阵历史作监控，大时执行整矩阵正交化；局部正交化看不见跨 shard 方向，proxy 只比较最大奇异值，也可能漏其它失配。0.4B dense / 0.4B MoE（0.21B 激活）、4× A800、TP4、BF16、C4；家族内匹配 token 及评估，MoE 4,000 步/4.19B tokens，选定档在 128k 次决策中全局 46,058 次，验证 loss 在 Full Muon 的 0.5% 内。通信是 full orthogonalization 的逻辑矩阵元素，不是字节实耗、不含所有标量监控/数据流；机器 CPU 配置异质，不能以每步壁钟断言提速。近似界另需未从 proxy 证明的逐点校准假设，单矩阵收敛不证明联合训练收敛。归 `TRAIN-TENSOR-PARALLEL` Ch37；仅报告几何和物理代价分账，不由样本结果选实际阈值。

## [When Local Guarantees Do Not Compose — 2611.39149v1](https://arxiv.org/pdf/2611.39149v1) — 2 + 2 + 3 = 7

PDF §§2.3–2.4、3.4 Proposition 1、5.1–5.5、7：在共同相关成本模型上测共享余量；只有预算绑定时把依赖闭包交联合 solver，然后在另一份场景样本做释放认证。2,728 请求、88 个旅行样例（生成请求，真实目录）；在有可行计划的预算请求，顺序执行 20.7% 破共享约束，独立再模拟未拒绝所提架构释放项，组件调用约 always-joint 的一半；同一模型仿真不是真实费用或线上延迟。Clopper–Pearson 只约束抽样前固定的 plan；一次失败后用同认证样本选替代会重新引入选择偏差，作者明确需要 fresh sample，错误联合成本模型也不能用认证救回；模型只负责解析/解释。归 `AGENT-WORKFLOW` Ch81；可考虑把共享资源绑定时联合与最终独立验收写进执行控制，而非把每组件局部承诺等同全链保证。

## [Rotation Is Not Enough — 2611.40896v1](https://arxiv.org/html/2611.40896v1) — 2 + 2 + 3 = 7

§§2.2–2.4 Theorems 1–3/Corollary A、3、4.1–4.5、Table 2/11、Limitations：只做循环位移能平衡每项所在位置，却保留环上的前后次序；用同一组 rotation 审计会看不见它本身保留的扰动。偶数选项的 reversal-closed、邻接平衡 Williams 设计仍只需同样 `K` 个评分 pass，在 6 选项 MMLU-Pro 的 7 个固定背骨均降低相对穷举顺序平均的 Brier 偏离和决策翻转。穷举平均不是金标；论文 8 个既定 gate 只通过 3 个，正确率优势及实证单独归因给 curl 均未确认，审计/校准和多次推理有成本，不能从匹配 pass 或固批延迟推出线上普遍优势。归 `PLATFORM-EVALUATION-SYSTEM` Ch66；建议只把“所用置换族决定未检扰动，平衡 slot 不等顺序去偏”纳入既有位置对称测试框架，不改默认 judge 准确率阈值。

## [Sampler Replay — 2611.41862v1](https://arxiv.org/pdf/2611.41862v1) — 2 + 2 + 3 = 7

PDF Fig. 1、§§3、4.1–4.2/4.6、5、8：区别训练/rollout 前向一致性的目标；将 rollout 时 sampler 的 logits/隐藏状态（MoE 另回放路由）作为 trainer 前向值、反向仍取可微代理。全词表 Score Centering 在特定条件等价于仅 logits 回放，不等价于恢复真正 sampler 梯度。0.6B 受控训练与 4B DAPO：W4A8+INT4 KV 下单回放可优于 SC；W8A8+INT4 KV 下不加 activation trust weighting 可反退，相关调权理论不足。完整采集/存放/重算与传输、额外梯度代理、训练方差均不能省账；论文模拟 staleness 而未实现真实异步 RLVR。归 `TRAIN-RLHF` Ch31：与 [上窗 Unimatch](../../01/README.md) 的“同算术不同 layout 可对齐”互补，不重复；这里只支持目标为已部署 sampler 时的有偏代理，与位级同路径和 off-policy 校正分开。

## [Derivation-Certificate Memory under Silent Environment Drift — 2611.40585v1](https://arxiv.org/html/2611.40585v1) — 2 + 2 + 2 = 6

§§3.1–3.4、4、5.1–5.3、6、Limitations：没有变更事件时，重读源前提以核记忆能否继续消费。AppWorld 通过同任务 stable/drift arm、噪声控制和证书覆盖分组对比分离环境变化与模板差异；作者主报 700 covered tasks，证书人工版在实验中拒绝 537/537 过时证书，但这是已经声明并覆盖的前提，不证明漏建/不支持的前提能发现，也不证明并发读写之间的状态仍不变。无需给派生记忆写权限；验证失败时缩窄采用及回读，读检查和维护计入总成本。归 `AGENT-MEMORY` Ch77；仅报告受控无通知漂移的覆盖边界，与 39847 的评审噪声不同。

## 重要修订（2026-12-01 公告；不重复评分）

- [2602.21368v2 Black-Box Reliability Certification](https://arxiv.org/html/2602.21368v2)（CL #307 / LG #600 / AI #724）：重开 [02-27 Daily](../../../02/27/README.md) 曾保留的量词与校准选择冲突。§§4–7、Theorem 7.4、early stopping 与实验 judge 审计：把有限样本保证改为交换性下对预定 `α` 的 **覆盖或标明候选之外的可能**，不是无条件覆盖；候选内不可接受、升旗、silent miss 分列，阈值大于 1 时连全票一致也都升旗。可接受众数率为估计并报单侧 Clopper–Pearson 下界，不是对每题/反选后的 `α` 认证；corrected early-stop 在典型 API 样本预算未省调用。旧强部署结论不恢复，相关性漂移、评审器假批准及最差下界继续单独验。`PLATFORM-EVALUATION-SYSTEM` Ch66；可考虑写清三档计量，但不背书黑盒部署认证。
- [2610.37676v2 Scoring Explanations Without Reading Them](https://arxiv.org/html/2610.37676v2)（CL #272）：与 v1 对照 §4.1、5–7；新验证将标记基线在 500 个未见特征上冻结（GPT-2 balanced accuracy 0.902 vs stored scorer 0.844，27 个 Gemma run 未确定），在固定上游 scorer fork 逐项校验 2,030 个已存 run 的 marks/order。无解释构造 cue 可以让分数很高；天然窗口下真实解释胜过乱序解释的证据仍成立，不能从高捷径分推所有评分/字典名次颠倒。`PLATFORM-EVALUATION-SYSTEM` Ch66：先对同题设无解释控制，不跳到“解释无用”。
- [2611.33943v2 What Does Skill Lift Actually Measure?](https://arxiv.org/html/2611.33943v2)（CL #344 / AI #683）：v1→v2 §§III–V 复核，IEEE notice 不算增量；正文把 v1 摘要/叙述不一致及正显著任务数修为 30/83（10% FDR，旧正文 26），第 3 个 grader 发现只按 source-definition gap 而非受控实验证实。8,769 公开 trials / 1,531 成对 cell；同一带噪 baseline 决定 loader 又兼 fallback score，置换的离线 replay 也见假 gain，独立保留 trials 不显著。每条件最多三次不足以宣布所有 task 无损；未反证整体 skill lift 或全部 grader。`PLATFORM-EVALUATION-SYSTEM` Ch66：用 v2 口径，报告此评估混杂而非修改运行策略。
- [2608.16043v2 Coverage Is Not Redundancy](https://arxiv.org/html/2608.16043v2)（IR #51）：§§2–5、Proposition 3.1、限制作了实质纠错。旧一般暴露下界换成**固定一次流程**计数恒等式 `min(K,H+d)`，依赖固定潜在返回/监控指示、每次命中贡献一份新 witness、立即生效；同 witness 缺额、流量日历及 ANN serving/monitor 不同的策略不能共用界。8.8M 向量、固定序列的入库/撤销/合并回放说明 ANN recall、覆盖和相关结果质量须分别验证；最后保留近 97% 与排除 64% 的原相关检索事件可以同时成立。不是端到端攻击证据、绝对安全保证或线上代价。归 `AGENT-RAG` Ch76；只采“维护中的局部索引资格改变检索质量，需独立回放”边界。

## 代表性关闭与交接

- [2610.19398v2](https://arxiv.org/abs/2610.19398v2)（IR #43，RCER）与 [2110.14157v2](https://arxiv.org/abs/2110.14157v2)（LG #556 / AI #689）作者撤回，后者明确补充推导待更正；不评分、不保留正面依据。具名 ID 定点未找到 Books 依赖（不否定将来的纠正稿）。
- [2611.30130v2](https://arxiv.org/html/2611.30130v2) 与 v1 定点比 §§2–4、核心路由条件；v2 更正 QuALITY 的提示位置及 Glyph 例外、表项和少量数字并发布 artifact，不改 [11-25 Daily](../../../11/25/README.md) / `PLATFORM-COST` Ch70 已采用的 Kimi-K3 三路对照和被取消图像尝试计费，不把已测价差扩为线上 SLO；同家族不再入池。
- [2611.16194v2](https://arxiv.org/html/2611.16194v2)（IR #45）确为实质扩展，近邻相似≠细事件断言、两平台风险差异，但 gate 针对冻结新闻事件卡与分类比较，未建立可迁移检索/生成主线机制；领域队列关闭，不当不存在修订。[2609.32367v2](https://arxiv.org/abs/2609.32367v2) 扩展的是领域动力系统时间序列预测，未证明通用生成/基础模型记忆取舍；不纳入。[2611.41871](https://arxiv.org/abs/2611.41871) 从草图生成多体仿真代码，仅做领域任务，不由 VLM 词回流 AI for Science。
- 复核确认 Millie 2、InfiX-V1、PrefixChain、KVSeal、SplitVerify、IndexServe、FP4 training、Teal 与 Hopper KV 更正由[系统切片](./ARXIV_SYSTEMS.md)承载。具名附加线索 `2611.37983`、`2611.38285`、`2611.38220`、`2611.38968`、`2611.39144`、`2611.40486`、`2611.39201` 也已在该切片逐项完成证据处置；本切片不重复计数。保持既有停查边界，不追踪替代入口。
