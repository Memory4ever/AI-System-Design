# 2026-12-01 Daily：arXiv 模型、后训练、Agent 与检索证据

窗口仅北京时间 2026-11-30。读取官方 catchup 的 New / Cross / Replacements，从 ROADMAP 的位置与深度、参数/训练预算、蒸馏和 RL credit、检索/上下文、工具调用与 Agent 运行、评价归因出发，按术语及同义表达检索，再补看相关标题及替换公告的更正/撤回说明。以下计数是官方宽入口，不是待逐项关闭的队列：

| 官方入口 | New / Cross / Replacement | 停点 |
| --- | --- | --- |
| [cs.CL](https://arxiv.org/catchup/cs.CL/2026-11-30) | 119 / 69 / 114 | #302，三组均 showing 全部 |
| [cs.LG](https://arxiv.org/catchup/cs.LG/2026-11-30) | 218 / 176 / 241 | #635，同上 |
| [cs.AI](https://arxiv.org/catchup/cs.AI/2026-11-30) | 176 / 234 / 246 | #656，同上 |
| [cs.IR](https://arxiv.org/catchup/cs.IR/2026-11-30) | 21 / 10 / 17 | #48，同上 |
| [cs.MA](https://arxiv.org/catchup/cs.MA/2026-11-30) | 7 / 10 / 11 | #28，同上；协作相关补检 |

按 arXiv 根 ID 归并跨分类，不把 Cross 作再公开事件、Replacement 作新家族。范围内潜在设计变化以精确题摘判断，计划保留者补正文方法/评价/限制。普通领域任务、传统 IR/推荐、工程/视觉专项不在此笔记深化，系统/多模态交各自切片。列表标签 Mon 30 Nov 是官方公告批次；[发布日程](https://info.arxiv.org/help/availability.html)的周日晚 20:00 美东换算为北京时间周一，且精确 v1 [2611.36826 DataCite](https://api.datacite.org/dois/10.48550/arXiv.2611.36826)给出提交 `2026-11-27T02:56:44Z`、findable 登记 `2026-11-30T08:30:43Z`，校对同日上下界，不将任何字段写作实际公开时点。历史报告仅用于已收录、撤回与显式更正的定点去重。

## [2611.36826v1 More Informed Teachers, Less Reliable Supervision](https://arxiv.org/html/2611.36826v1) — 2 + 2 + 2 = 6

§§3–5、A/B 与 Limitations：学生采样 token 由有／无额外金证据的教师重评；较懂问题与逐位置给出有用训练信号是两件事。HotpotQA 全 dev、同学生状态/预算三种子，答-only 对证据+答 F1 69.33±0.33 对 67.28±0.29；同 782 条保存轨迹，教师更常选中正确短答，但其 472 个正确 trace 中 57.63% 的 answer span 净负权。将 SFT/OPD 对齐到同一答案序列，可收窄原逐层梯度一致性差 93.8–99.3%，并非所有梯度已等价；这是局部诊断，不能重建历史更新。调量纲未解决教师排序；投影与语义 gate 的收益看可达性、抽取和 token 支持，QASC 是相反边界，额外 gate 反退。代价包括额外候选与教师重评，不能概括为“少给证据更好”。`TRAIN-SFT` Ch29「Distillation：先定义目标与 Prefix，再比较 Teacher」已有 prefix/target/weight 分责；新增可用的是把答案选择命中和同一答案序列上的 token 更新分别验收，不必重写训练机制。

## [2611.35936v1 On-Policy Self-Distillation Does Not Require Verified Privileged Information](https://arxiv.org/html/2611.35936v1) — 2 + 1 + 2 = 5

§§2–3/Tables 1–3/Limitations：以同模型自蒸馏教师读取较强专家的正确或错误结尾数学轨迹，另比换答案和错题轨迹；正确、错误同题轨迹的 teacher–student logit 更新余弦相近，净变化主要落在少数最终答案 token。文字和视觉数学的 OPSD 改善对“专家最后答案是否正确”不太敏感，但直接把错误示范当 SFT 标签有明显损失。轨迹仍来自较强专家；不支持任意原因、任务或模型的错误参考均无害，亦不省采样、轨迹熟练度与校验成本。与 36826 的证据来源和干预轴不同。`TRAIN-SFT` Ch29 已区分 teacher target 与 student occupancy；仅报告此数学条件反例，不取消验证。

## [2611.35558v1 Which Signal Should Select a Compressed LLM?](https://arxiv.org/html/2611.35558v1) — 2 + 1 + 2 = 5

§§3–6/Tables 2–4、App. A/C：共同 block-replacement 候选、同恢复预算下评估 proxy 对最终排序的能力。Qwen2.5-1.5B full/LoRA、3B LoRA，三档 RTX 5090 block-latency 目标 80/70/60%，FineWeb-Edu 校准/训练文档分离，五项任务以区分后的题例选择与评估；恢复固定为 2,000 步而非证明收敛。预恢复 calibration KL 对强候选的成对排名未显著优于机会，即使能粗分去层弱基线；3B 100/2,000步后任务 zero-shot 对已判定 pair 88%（KL 75%，训练 loss 73%）；每候选约需一次完整恢复成本的 10–12%，自己的候选池还有筛选预算。只两种尺寸、33–48 可判断 pair、统计分母不全等同、前瞻选择实验尚在进行，不从 3B 推缩放律，也不把 block latency 当服务 SLO。`INFER-TENSORRT-LLM` Ch49「压缩预算也必须面对真实 Kernel 成本」已有代理/实际代价分账；仅报告恢复前后排序反例。

## [2611.37471v1 Scaling Laws for LLM Memory Sparsity](https://arxiv.org/html/2611.37471v1) — 2 + 2 + 2 = 6

§§3–5/Figs. 5.2–5.5/Appendices B/F：同 H-family backbone、DCLM-Edu、GPT-NeoX tokenizer 比 dense、PKM、STEM 与 MoE，44 个架构/容量配置得到 421 个训练停止点（同一 lineage 非独立重复），最多 21.9B total、128B 训练 token。分开 active capacity、total memory 与训练 token 拟合，检查未见谱系、容量家族和预算角的外推；预测在容量相对富余、算力受限的区间细粒度 PKM 优势较强，MoE 居中，算力富余但容量受限时 dense 胜。硬件校准的耦合预算是推算；7.61×是 W=512、容量扩张率 8、特定 flash/DRAM 模型下带宽 roofline，不是手机实测、GPU e2e 或通用速度比。`MODEL-MOE` Ch21「扩大容量时，先决定稀疏单位与共享边界」已拆 active/total；拟合前沿作为报告中的边界证据，不发布一条全局稀疏率推荐。

## [2611.37814v1 Rectifying Latent Dynamics inside Looped Transformers](https://arxiv.org/html/2611.37814v1) — 2 + 1 + 2 = 5

§§3.1–3.4/4.1–4.4/Tables 2–4、§8：显式 depth 信号调残差更新、以已有 latent state 做方向修正、限制单步更新范数；共享 block 不变，故执行深度增加时多一项状态控制而非“更多轮次总是更好”。4× A800-80GB，在 Ouro-1.4B/2.6B（关闭 early exit）及嵌套 H/L 的 LoopVL 对照原模型、SFT/DS，与部分复现 STARS；19.2% vs 95.2% 是 ChartQA 在 H4L3 相对 vanilla 默认深度的保留率，不是 76 个 accuracy 点。超深 GSM8K 的强烈退化受模型、训练随机深度 [2,16]、任务、CoT 模板和按模型设定 clipping 阈值影响；“latent drift”是受控干预支持的描述，不认证所有深度或独立解释两类失败。`MODEL-TRANSFORMER-LAYER` Ch17「Parameter Depth 与 Execution Depth 可以分离」已解释执行次数非有效计算；报告保留抑制漂移这个局部替代设计，不把它当通用默认 SFT。

## [2611.36802v1 Self-Regression-Test](https://arxiv.org/html/2611.36802v1) — 2 + 2 + 2 = 6

§§3–5、Tables 2–3、Appendices C/F/K/S、Limitations：为一个 skill 保留可版本化 outcome/trace/negative predicates，候选编辑先在对照片段运行，再 commit／有界 repair／回滚；旧 policy 和 proposer 不变。四个更新器×三个 benchmark 额外保留 8.3–11.4 pp，代价为近新任务适配 0.8–1.5 pp 及 11.4–16.4% overhead。6 个同 proposal/seed/verifier-token 对照和 persistence×repair 实验，固定 repair 后持久化相对重建降低约 1.6 pp erosion；生成 predicate 的 600 人工审计 F1 .90、150 自然候选 .85，不是 soundness。错旧标签会阻断改正，多 skill bundle 检出从 71% 到 52%，跨调用状态/不可逆动作不受 reset fixture 保障。唯一建议深入比较的书稿接点：`AGENT-WORKFLOW` [Ch81「稳定 Procedure 可以编译为 Skill，但 Workflow State 不能一起隐藏」](../../../../../books/part-07-agent/81-workflow.md#稳定-procedure-可以编译为-skill但-workflow-state-不能一起隐藏)。现段已有 artifact 版本治理与回退（约 962–966 行），另有固定验证集选优、独立测试（约 999 行）；本篇增加的是跨版本持久的 per-skill 行为断言，对编写/验收门和运行 effect 分权，非又一个排序器，也不保证跨 skill 可组合。

## [2611.37136v1 Recall or Recheck?](https://arxiv.org/html/2611.37136v1) — 2 + 2 + 2 = 6

§§2–4/Appendices C/E：截止点前形成的记忆、评估时 app 状态分开入账，构造只历史、仅当前可答、已更新、两源联合四类；直接给需要记录作 oracle 诊断。10 个合成双语世界 513 任务，三 agents/八 backends；Qwen3.8-Max + NaiveRAG 双源 56.3%，无记忆 29.2%，无 device search 18.1%，预给正确记录 79.3%。技术结论是已写入记录与召出足够记录是两件事，历史源不能代替当前状态，当前 app 也没有历史已消失记录；补记至评估时并非净增益。粗朴 dense 仅在共同文本投影/有限存储条件下与复杂后端相若，不证明用文本可无损抽取 UI，更不证明真实用户体验。`AGENT-MEMORY` Ch77「Memory IR 把事实、来源与用途分开」「评估 Memory」已拆来源/构造/召回；可作为独立历史×当前配对反例。

## [2611.36974v1 Lightweight Tool Probing](https://arxiv.org/html/2611.36974v1) — 2 + 2 + 2 = 6

§§3–5.7、Tables 2/9/11、App. D：部署前由工具文档引导一次隔离探查，冻结返回体示例库；任务时检索至多 3 条/1,800 字符，运行 ID 仍来自当前工具。BFCL800 初批 DeepSeek-V4-Flash-0731 334→398（41.75→49.75%），108.05→118.02M 总 token，含 8.18M 前置探查；另批三配对 seed +6.29 pp，固定检索/字数换为只保调用比 raw 少 3.58 pp。与保真重写分数接近，与最强现成方法 accuracy 差不显著，优势主要在成本。地址重命名受限对照不支持新版本语义不变；少数 SFT 模型补示例反退。不授权重放旧调用，也不比较实服务延迟。`AGENT-TOOL-CALLING` Ch78：示例解释 shape/约束，live receipt 才承载 ID、权限和实际 effect。

## [2611.37839v1 A Single Pass Captures the Gain of Document Assessment in RAG](https://arxiv.org/html/2611.37839v1) — 2 + 2 + 2 = 6

§§3–6、Tables 1–2/5、App. C/E：固定候选池、问题、回答器和文档预算，单篇相关评估、重复同指令评估、多角色、答案投票同接口；再分开入选集合和展示次序。英语短答 CONFLICTS/RAMDocs/NQ Open、五个 4B–70B 开源模型；池 ≤20，常给 3/5 篇，额外重复未稳增，3 次平均相同指令至多 0.6 pp 变化，质量评分个别领先可来自呈现次序而非多次采样。两 held-out 的熵规则只是哪个配置先验证，不能替代标签，MuSiQue/AmbigQA 同质量指令只打一次亦近似。成本是模型调用数，不是 token/墙钟；逐轮新检索、长文证据覆盖和小 assessor×大生成器仍属其他假设。`AGENT-RAG` Ch76「Packing 提交的是有预算的实际证据，而非完整排名」已有；报告保留增加计算不能代替改变证据集合的反证。

## [2611.35510v1 ClawShiftBench](https://arxiv.org/html/2611.35510v1) — 2 + 2 + 2 = 6

§§3–5/Table 1–5/§7：50 个依据 workspace+skill 产出可执行 checker 答案的任务；Proxy 无/错/对 skill 成功率 .413/.418/.988。7 模型家族代表×3 复合 exposure×3 seed×50 task×4 contract = 12,600 episodes；固定 task/选中 skill/selector/checker/seed，换 Proxy 直接插入 vs OpenClaw/Hermes/GenericAgent 整套运行合同。三个目标对 Proxy 的模型次序逆转分别 8/21、6/21、7/21；每合同加偏移仍不能做好留一模型外推。exposure regret 相对较小，不能称所有配置不可迁移。因为工具可见性、交互循环与放置方式共同变化，不归因其中一个；构造小人口且材料按接受后计划释放。`PLATFORM-EVALUATION-SYSTEM` Ch66「Evaluation Object 必须携带依赖图、时间与可复现条件」已要求绑定 harness；本研究增加的是同语义下决策迁移必须重验的对照。

## [2611.35727v1 The Cost of Failure](https://arxiv.org/html/2611.35727v1) — 2 + 2 + 2 = 6

§§3.1–3.4/4/5.4、Tables 1–2、App. E/H：自然 ALFWorld 失败 token 占比与成功率混杂，但固定环境状态、后续动作预算、turn 和 token 数后，插入失败回合相比中性回合额外降 1.9–3.8 pp。删除的效应还包含缩短 context，且删除一/两条为不同合格样本；留失败证据可能有恢复价值，不等系统性删日志。TFAS 的执行有效性与成功 reward 分别归一并混合，六个局部模型/环境下减少失败历史；权重太大在 OpenThinkImg 反损任务。只支持受控环境中的自回归上下文效应，失败标记与部署协议不同，不保证真实外部工具可靠性。`AGENT-CONTEXT` Ch75 区分工作上下文与证据留存：若采纳，应拆“保留 trace”和“总把错误全文送回决策”。

## [2611.37158v1 Beyond Sharpening](https://arxiv.org/html/2611.37158v1) — 2 + 2 + 2 = 6

§§2–4/6–7/App. A：用同题输出分布把单样本错误分为降温、投票可挽回、正确在少数、未见正确；实测 GRPO 多在前两层改善，第三层可能升，未见正确的层没有明显改善。按答案等价类，pass@1 精确拆成与正确标签有关的 Brier 项和与标签无关的两样本同答概率（系数各 1/2，按文中评分定义），因而正确不是 mode 时，提高一致性不是正确率保证；共享参数的全局作用不是独立题的恒等式。PSPO 用有限组 leave-one-out 校正并先去锐化后加回，实际训练方案只共享参数仿真，依赖调度、答案规范和固定样本预算，尚未验证真实 LM 增益/端到端成本。`TRAIN-GRPO` Ch33：只保目标分离与错误层观察，不采用 PSPO 作为生产替代。

## [2611.37660v1 Spontaneous Reasoning Reorders Gains from Chain-of-Thought](https://arxiv.org/html/2611.37660v1) — 2 + 2 + 2 = 6

Results/Methods/S5/S14：同问比较 explicit CoT、仅要求短答但允许模型自行展开、预填并截断的操作性 forced answer。29 开源主面板三推理 benchmark 加持出 HotpotQA，另六大模型与一商业模型；后者在关闭 API reasoning 的协议下对 requested baseline +2.7 pp、forced baseline +16.0 pp，但两条路径仍不能观测隐含推理。两基线可反转约五分之一模型对的增益排序，五样本提示结论可翻转；报告有模板/reasoning 和 scoring 容忍度敏感性。forced scaffold 本身改变可输出内容，不能称“真正无推理”的因果控制；任何结论绑定 stop/prefill、输出分布与可用的 reasoning 开关。`PLATFORM-EVALUATION-SYSTEM` Ch66：把实际对照实现列为评估对象，可报告其反例而不更改关于 CoT 普适性的判断。

## [2611.35388v1 Token-Level Credit Assignment via In-Context Value Learning](https://arxiv.org/html/2611.35388v1) — 2 + 2 + 2 = 6

§§4–7/Fig. 3：critic 条件化同题的辅助 rollout+reward，不允许给它目标 trajectory 的当前 suffix/outcome（否则 advantage 泄漏）；线性 feature model 的结果是带假设的稳定性分析。用同一 critic 提供至多 32 条上下文，AMC 2023/AIME 2025 价值误差随数量下降；9 个位置以每位置 8 条独立分支近似有噪声参考，不是真值。离线大规模轨迹预训，再在同 1,024 在线样本预算做小步策略提升；critic 预训/辅助轨迹/重采样和更长输入不能算相同端到端成本，也不证明 long-horizon 业务通用。`TRAIN-PPO` Ch32：可以把训练期有独立信息的 critic 与部署 actor 可见字段分离；仅报告数学/离线预训边界。

## [2611.35302v1 UniCoRn](https://arxiv.org/html/2611.35302v1) — 2 + 2 + 2 = 6

§§3–6/Fig. 1、App. C–E/H/J：压缩+重排拆成无检索诊断、固定候选池、动态 Agent 检索三档；对比 hard/soft 可用同数据/基座训练，另测答案证据覆盖与重排-剪枝对齐，绝不能只报端到端正确率。单元 10×10 构造题，集成 17 数据集、10 域、5 语言，Cohere Embed-4 固定 top-50 并补入缺失 gold 后压到 5，系统为 BrowseComp-Plus/OfficeQA 的有限设置。带 gold 的固定池是归因测量，不是召回实绩；三档更换任务与消费者，不能跨档读作单变量因果差。成本须计入在线检索/压缩与后续 generator，见 App. J。`AGENT-RAG` Ch76「先拆开证据交付、实际消费与评价人口」已有责任划分；报告保留分层回归设计。

## [2611.35455v1 FINDER](https://arxiv.org/html/2611.35455v1) — 2 + 1 + 2 = 5

§§3–6、Limitations/App. C：错误轨迹按阶段症状归类，同类标签进经验库却不保证下一动作变好；用成功/失败分歧加真实 retriever 回馈梳理 Find/Verify/Decide 分阶段 playbook，冻结策略权重。BrowseComp-Plus 四骨干、judged accuracy +3.7–19.2 pp，分别展示故障迁移和回退、搜索次数未增；额外归因、轨迹与写库仍付费，同一个 benchmark+检索协议、LLM 辅助错误分类与成功参照并非完备 failure truth。`AGENT-REFLECTION` Ch80：仅报告条件化纠错机制，不以覆盖标签替代更正验收。

## 重要替换、纠错与撤回

- [2508.16636v2](https://arxiv.org/html/2508.16636v2)（CL #194 / AI #507）：不重复评分；作者保留路由问题却明确撤回 v1 计算节省与专业任务结论，原 [2025-08-27 日报](../../../../2025/08/27/README.md)已不将混合总表数字写入 Books，不再作为正面证据。v2 §§4–6/8/Appendix A 对同一 arithmetic/ledger 情境构造不同错误位置，固定原草稿后比短 review、加预算或 restart；同一处理对不同局部状态可能修复也可能损原正确，算术预算加宽／重启效果不能外推出任意服务预算。`INFER-SCHEDULING` Ch56 现有受约束工作预算原则不由 v2 改默认。
- [2604.14414v2](https://arxiv.org/html/2604.14414v2)（CL #205）：不重复评分；更正对齐、缺失处理和人数（5→4）。v2 §§4.3/5.2/6/样本限制：202 德语会话、11,639 turn pair，113 tests 中 65 经 pooled BH screen，35 达名义确认，30/65 未确认（v1 34/81）；会话 bootstrap 而非仅 ACF 修正决定这一队列的筛除。公开三个语料未确认率 0/0/5.3%，不能称 46.2% 为假阳性率或普遍率，按会话抽样仍假定会话单位独立，且最大用户贡献 79.1%。原 [2026-04-17 日报](../../../04/17/README.md)旧人数不得复用；`PLATFORM-EVALUATION-SYSTEM` Ch66 的相关/聚类抽样原则没有绑定旧数字，已有覆盖。
- [2611.25916v2](https://arxiv.org/html/2611.25916v2)（CL #255 / AI #633）：不重复评分；明确加入 Qwen3-30B-A3B 与 Gemma-4-26B-A4B，§§3–6/Appendix E 追加可判定的 ZebraLogic/规划与新结构类、统计及顺序对照。固定解集，用不同声明/搜索排序作干预；同样正确的答案可能可召回却非默认，明确顺序变化对 Symbolic/ZebraLogic 的 breadth 比增温或要求随机更稳，但有限 32 请求、breadth 只数有效解，联合保证 validity 才可选择。训练阶段效应混有系统 prompt；排序预测是行为级解释，不是内部求解器反演。`MODEL-SAMPLING` Ch20：仅报告当前版本边界。
- 一条替换公告的作者因方法问题影响主要结论而撤回，已排除、不评分、不采用；定点未见书稿或本窗有依赖该结论的正面证据。

## 代表性不纳入与其他切片分工

- [2611.35712](https://arxiv.org/abs/2611.35712) 循环 Transformer：三轴综述和两个选型示例，未独立建立可改变现有 Ch17 解释的原始对照；相关的直接证据是 37814 的特定动力学干预。
- [2611.31113v2](https://arxiv.org/html/2611.31113v2)（CL #300 / LG #522 / AI #644）非实质修订，不进候选、不重评分。与 [v1](https://arxiv.org/html/2611.31113v1) 定点比 §§3.1/4.1–4.5、Appendices A–B/Limitations，v2 明示准确测量的是 Q/K 的 22 frozen-gain checkpoints、单例的其他 norm、实际训练配方与校准支撑人口，以及校准窗相关可能使置信区间偏乐观。后者只作为已有置信边界的说明；原窄命题（低精度 gain 不更新和独立温度校准导致外推比较变化）与 [11-25 Daily](../../../11/25/README.md)及 `MODEL-LONG-CONTEXT` [Ch22](../../../../../books/part-02-model/22-long-context.md#共同前提先验证目标距离上的位置有效性) 当前论点均不改变。
- [2604.15490v5](https://arxiv.org/html/2604.15490v5) 的 MT/SFT 关联为已见框架；限定 v4→v5 比较新增聚合/中介分析与表述，不将事后语义关联升格为“混语导致更会推理”。旧报告谨慎结论不重开；前后样本数/回归若引用务必跟随精确版。
- [2610.31272v2](https://arxiv.org/html/2610.31272v2) 定点同 v1 比，方法/结果大段未变，代码链接和标注说明微调，不重复评分。
- [2509.26076v3](https://arxiv.org/html/2509.26076v3) 的 catchup 评论仍写 v2 扩展；此次 v3 主要澄清数学研究级证明 benchmark/IRT/标注细节，不是 v2 的题集翻倍事件，更不证明通用推理机制；范围外的具体研究任务不重新入池。
- [2611.36936](https://arxiv.org/abs/2611.36936) 词法条件联想检索：四个人工场景 24 个 pair，硬过滤又漏掉共享库全部六个高词法相关 pair；尚无与成型双通道检索、跨任务语料、端到端决策的可比较边界。暂不改变既有 lexical/dense 互补论点。
- [2611.37273](https://arxiv.org/abs/2611.37273) 直接跨 LLaMA/Mistral/Qwen 三 checkpoint 比 GQA/滑窗/词表；架构、训练与 tokenizer 同时变化，不能充当其中任一因素的布置决策证据。
- [2611.35121](https://arxiv.org/abs/2611.35121) reranker API 的成本/排名按单测供应版本、订单和价格，候选位置敏感是具体反例但本文单次运行且输入级延迟与多配置选择未闭。此处不保跨供应商最优点；不能把 nDCG 同秩当工作负载成本或等价证据。
- [2611.37140](https://arxiv.org/html/2611.37140v1) 局部 QLoRA forensic audit 的“新 adapter 完全消除遗忘”和“Pareto 优越被拒”表述过强：rank、batch、数据与校验 gate 同时改变，p=1 不证明等价；144 对近似平局的分辨率确有限，但在单模型/特定中文 CS 样本、prompt／judge/相关性假定下为局部例证，不推出通用样本量门槛。若报告引用，仅作复核点，不单独算通用机制。
- [2611.34958](https://arxiv.org/abs/2611.34958) HPC 自愈主测 DFT 工作流，按当前暂缓科学应用范围，不以有 Agent 名称回流。医学、领域解释、专用需求等明确偏题不逐项排队；不保留任何限制类别的实现机制。
- 2611.34954、2611.35764、2611.36044、2611.36349、2611.36424、2611.36480、2611.36634、2611.36893、2611.37527、2611.37942 等推理核/量化/设备专门切片交系统审阅；本文件不另计。
