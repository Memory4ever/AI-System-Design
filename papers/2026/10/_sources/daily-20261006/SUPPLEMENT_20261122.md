# 2026-10-06 Daily：增量补查证据

执行：2026-11-22 北京时间，范围为 2026-10-05 北京自然日。保留旧报告的 09:00～次日 09:00 窗体、原两家族、日期、评分、URL 和有效证据。只处理[本日发现](DISCOVERY_20261121.md)的具名线索和已触发的精确版本；不复访已明确停止的混元入口、不扫周源、不扩科学领域。

## 日期、初筛与停止位置

- arXiv 用[官方 CL Catchup](https://arxiv.org/catchup?subject=cs.CL&date=2026-10-05)和[官方 LG Catchup](https://arxiv.org/catchup?subject=cs.LG&date=2026-10-05)定位本次十个具名条目：CL New 为 02744、03515，其余八条均在 LG New。本轮去重按 arXiv ID，未在本仓 2026 年报告中找到这些十个精确 ID 的原候选身份。原十二分类目录的取数与边界见发现记录；这里只读具名十篇完整题摘，未把其他标题、交叉和旧版本升级为待审队列。
- 八篇拟采用版本均为 v1；官方 New 归属 10-05，已定点核唯一 v1 提交。八个同 DOI 的 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2610.02324) `registered` 交叉记录（UTC）：02324 02:07:39、02359 02:08:31、02381 02:09:04、02700 02:17:00、02781 02:18:59、02860 02:20:57、02953 02:23:17、03515 02:35:50，均为 2026-10-05、findable。登记不是实际公开时间。SlimKV 的 arXiv 备注写已获会议接收，不能用作更早公开正文的证据；现有公开出版信号不改 arXiv 日期。
- [2610.02744v1](https://arxiv.org/abs/2610.02744v1)：学习型预测器、政策 Agent 与受约束技能库的闭环实际研究问题是疫情干预决策和公共卫生政策，不以通用世界模型的命题重新引入，范围排除。[2610.02957v1](https://arxiv.org/abs/2610.02957v1)：客户端分区与轨迹覆盖用于临床疾病轨迹任务，题摘给的是该 benchmark 的覆盖、参与和 horizon 分解，没有拟采用的 LLM/多模态基础世界模型或可泛化新运行机制，范围排除。不扩领域全文。与此不同，02781 改变的是通用后训练中 rubric 的角色和可见性，领域对照只作该读法的限定证据。
- 撤回定点：[2609.35881v2](https://arxiv.org/abs/2609.35881v2)、[2609.35882v2](https://arxiv.org/abs/2609.35882v2)、[2609.35883v2](https://arxiv.org/abs/2609.35883v2) 在官方 LG Replacement 段，官方事件页均明确 v2 withdrawn；记录仅供排除，不采用其技术陈述或数值，不评分、不恢复旧稿。原候选表无这三个 ID 的采用链。
- 仅对旧窗具名 04721 校核：[10-06 官方 cs.CV New](https://arxiv.org/catchup?subject=cs.CV&date=2026-10-06)确列 2610.04721；[10-07 已有日报](../../07/README.md)用发号规则和原登记限制北京时间 10-06，但可能区间 00:00Z～04:40:41Z 跨旧窗口 01:00Z 截止，不能替旧窗口补造时刻；不进入 10-05 补充窗口，也不重复处理 10-07 的研究。

## OpenAI：同日两条原件，一技术一排除

[官方 RSS](https://openai.com/news/rss.xml)实得 10-05 的广告 10:00 GMT（北京 18:00）、文本溯源 15:00 GMT（北京 23:00）。两篇事件页实际读核心；[广告原文](https://openai.com/index/new-chatgpt-ads-format-and-measurement/)的视觉广告位、商业归因接入、地理增量实验合作和隐私受控的品牌适配试点，是产品与测量合作。文中未公开能检查的独立模型/系统机制、合规检测实现或实际受控防护效果，客户广告指标不回答本项目问题。排除，不用机构声明认证广告独立性或会话安全。

### textGrain

[官方事件](https://openai.com/index/eu-text-provenance/)直接链接的 [2026-10-05 技术报告](https://cdn.openai.com/pdf/e9508624-d767-41b6-a26d-e34ca798ada6/textgrain-entropy-calibrated-watermarking-for-language-model-text.pdf)合为一事件。§2、§3.1 式 (1)–(6) 先固定温度/截断后的 next-token 分布，以词表块的原概率和密钥随机性的边际约束耦合，在块内保留相对概率。只有在有效边际耦合下，相对独立耦合的 KL 才等于该前缀的原熵减去跨密钥随机性的平均条件熵；这是平均强度预算，不是每个部署密钥的熵下界。数值求解要核实现后的边际、实际预算及收敛状态，不能用论文理想最优性替真实品。A.4 的全序列结论另外要求对相应文本历史的条件均匀；固定前缀边际和检测端去重均不能代替生成端处理重复上下文。

§3.2 的生成端需要概率、耦合和强度预算；检测端只需文本、正确的 tokenizer/分区/上下文参数和密钥，不需要生成模型或强度参数。只对各 distinct context 的首次作分数：理想 null 在文本独立于密钥且随机构造/上下文满足独立假设时才有理论阈值；固定部署密钥、有限精度及未知语料仍要校准。公告在 ELI5 类题上同报目标 FPR 1%，开放心理文本 200/400 token 检出率约 80%/95%，数学受约束文本更低，编辑后检测亦下降。图给的是作者特定条件、不是任意文本概率；Astra max 的开启/关闭表不是固定密钥多次同 prompt 的重复多样性证明，也没有披露可复核的完整生产耗时/硬件/并发。§3.1 对投机采样的条件性衔接不代表净加速。本次不运行模型、检测代码或编辑压力流程。

Books 深入的窄差额：Ch72 既有段分开统计检出与来源、讨论固定 bias 和原分布扰动门槛，也警告跨密钥平均不等于固定密钥下无损；已有内容没有在边际固定时量化平均条件熵损失并与生成序列/检测校准分开。已在同一 owner 的「检测单位与生成分布必须对应」插入一段及章末证据注；独立 PRE/POST 只覆盖此两处。

## Qwen Code：夜版仅验证未覆盖合约

[Nightly 官方 release](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.7-nightly.20261004.9915c7ff8f)、[标签发布时间字段](https://api.github.com/repos/QwenLM/qwen-code/releases/tags/v0.24.7-nightly.20261004.9915c7ff8f)为 `2026-10-04T22:14:03Z`（北京 10-05 06:14:03，npm 22:19:20.288Z 是晚登记，不是新事件）。[夜版和 stable 精确头对照](https://api.github.com/repos/QwenLM/qwen-code/compare/dd15fbd...6788c035)：共同祖先 `9915c7ff8ff17a6c5e0840053a0c05bb72eec510`，夜版侧独有 [`dd15fbd95dd6f26c1ef4550361879614061f07d5`](https://api.github.com/repos/QwenLM/qwen-code/compare/9915c7ff8f...dd15fbd) 只更新 package/extension 版本 manifest；stable 侧 13 commits（含包装提交、原 #13406）。夜版说明列出的共享改动在共同基线，不属于夜版独有运行合约。同家族复用已审 stable，夜版无新评分或第二候选；不以名称或修改文件数认定逐条实现，不打开无关 PR，也无生产验证。

## arXiv v1：标准审阅位置和反侧

### 2610.02324 — 只在教师更新方向逆向时校正

[SF-MOPD exact v1](https://arxiv.org/html/2610.02324v1) §2.1–2.4、§3.1–3.3，Tables 1–2：当前学生与 EMA 慢参考的中心化 log-prob 差给回拉方向；只校正教师指向远离慢参考的分量，保留同向/近似正交分量，再保留未校正 MOPD 正则。是函数空间局部校正而非参数更新硬保证；ridge 和 MOPD 项都不能许诺整体更新绝不偏离。Qwen3-VL 8B 教师、2/4/8B 学生的一轮匹配训练，同预算数据，对照含 MOPD 和直接拉向 EMA；8B 专门/通用两组有局部恢复，但通用仍可低于原 instruct，低冲突设置净收益较少且构造破坏细粒度效果。规则失败回退 LLM judge；额外 EMA 状态、前向和各 teacher 不计免费。只报告局部能力保护对照，不引入通用梯度保证。

### 2610.02359 — 分开教师分配和优先级投影

[LMOPD exact v1](https://arxiv.org/html/2610.02359v1) §3.1–3.4、§4、§5.1–5.3 与 §6。当前轮冻结锚采样，按最早未过阈值的目标路由一个教师；对比较低目标的更新，用高优先级教师方向在函数空间做局部投影，不等词典序全局最优，单扫可能仍冲突。30B-A3B 专有数学设置，AIME24/25、HMMT 2025；Table 3 用随机路由/仅路由/完整方法分开开销和作用。二教师配置约束很少触发，四教师匹配 checkpoint 才明显把 retention 转回优先目标，后级目标付出代价或样本饥饿；多种子只覆盖二教师主方案。Retained gain 的分母是 base→单项 specialist 差，不能把各项汇总当准确率、泛化或处理成本。

### 2610.02381 — 隐层路由不只决定教师，还决定更新人口

[Latent-MOPD exact v1](https://arxiv.org/html/2610.02381v1) §3–5、Tables 1–2、Fig.3(c)：在同一份学生轨迹上由领域标签选冻结教师，联合 token 与少数后层表征监督；同族可直接末层配对，跨族改为末输出状态加共享映射，随后按该教师自己的更新步退去隐藏态 loss。训练仍要教师 forward/hidden state，部署仅学生。1.5B 同族、7B→1.5B 跨族、数学/代码/逻辑有限样本；同族全层仅表征受控消融中，只改变域纯 batch 和交错 batch 即有坍塌反侧，但不等所有混域 batch 有问题，不能外推至联合损失或任意 teacher 家族。少存所选层不等训练峰值显存账单或跨族预训练等价。

### 2610.02700 — 在重试链上重新定位蒸馏区间

[Air-OPD exact v1](https://arxiv.org/html/2610.02700v1) §4.1–4.3、§5–7.2、Table 2、Fig.2。已验证失败后对最新失败响应找锚点，用参考衍生短指导；学生重试看该指导，但评分当前失败轨迹时新指导仅教师可见。用 error anchor 到保留主要纠正信号的 block 终点做局部监督，轨迹内按 stage depth 和紧随重试成功与否加权归一。Qwen3-4B/8B、DAPO-Math 已验证参考、AIME24/25 与 HMMT25；failure-only OPSD、全响应和仅 error block 对照均保留。K=1 已有一些增益，之后趋平，不能把全部改进归于多轮。指导生成、额外轨迹和验证都收费；规则终答不是步骤真值，OOD 基准不保证跨任务收益。

### 2610.03515 — 用修补后继续推理决定本地或回退监督

[RC-OPD exact v1](https://arxiv.org/html/2610.03515v1) §5.1–5.3、§6.1–6.4、Table 2 和 Figs.5–6：诊断器找最早实质错步、生成与有效前缀相容的局部修补；冻结当前学生从修补后前缀续写且不给完整参考。成功链路把有效前缀和错步分开给训练期指导，预算用尽保原失败轨迹和参考回退，无可支持修补则跳过。与 Air-OPD 的软指导重试和区间加权不同。OpenThoughts-Math、Qwen3 1.7/4/8B、三组各三十题 Avg@4；小模型 matched 消融支持分流，但诊断正确性、最终答对与因果步骤不等价；更多修补提高冻结模型 recovery，不单调提高训练结果。部分外部基线评估口径来源不同，不当严格同预算，诊断、LoRA、所有续写与验证单列。

### 2610.02781 — rubric 先导监督、后进入奖励

[OPD Before RL exact v1](https://arxiv.org/html/2610.02781v1) §3–6、Figs.2–5/8、Table 1：阶段一 rubric 只供教师给学生自采响应逐 token 概率监督，阶段二同 rubric 交给评分器，给用 GRPO 更新的学生产生轨迹级回报。学生不需要 rubric 作为部署输入。匹配阶段二 RL 配置，比 direct RL、SFT→RL、只蒸馏；同 warm-start 分数不代表后续学习性，较小 Qwen2.5-3B 在独立 HealthBench 切片区别不如较大模型显著。作者把重判与训练评分器分开报告，RubricHub Science 的 shortcut-aware 结果不能转成所有 reward hacking 受控或医学/科学能力主张。Ch29 已有 rubric 为 privileged teacher 语义；此处只保留两阶段动态和对照，不另改书。强教师、同任务 rubric 和额外前向预算皆是前提，总成本未成对测。

### 2610.02860 — 操作改变是否活过观测链

[JEPA 诊断 exact v1](https://arxiv.org/html/2610.02860v1) §3–6、Figs.2–6：以同模拟状态分叉改变动作，沿真实粒子→量化 raster→target latent→预测器逐段度量；把同 checkpoint 的 input shuffle 与独立 no-action 训练区分。所测变形物理 testbed 中，一步动作造成粒子变化却约 41.5% raster 完全相同；在可见子集，归一化及匹配幅度的 state 扰动也显示模型对动作反应不足、并非全局缩尺或全部观测瓶颈。幅度不保证方向正确，低 latent error/高 rank 不证明状态充分；材料刚度在上游观测/机械状态都难判而特权参数能读出。整个 episode 为 bootstrap 单位，效果来自该小模拟器/特定激励及种子；未测计划、真实视频或闭环控制。仅记诊断分层受限证据。

精确早稿信号检查：arXiv 备注的[作者复制包登记](https://api.datacite.org/dois/10.17605/OSF.IO/T432P)是 `2026-10-02T05:37:12.000Z`，[OSF 项目文件](https://api.osf.io/v2/nodes/t432p/files/osfstorage/)仅一个匿名 ZIP。定点读 ZIP 末尾 128 KiB 中央目录全 213 条，并单独读 README 与候选图图注。前者明确不含稿件 LaTeX、编译的研讨会 PDF 或参考文献，实际包括 checkpoint、数据、复现入口、候选图和缓存指标；后者描述同状态分叉的图中各指标，是配套材料，不是带完整约束、证据与结论的公开正文。未运行 artifact。将 10-02 复制包单列为窗外同家族事件，不用它覆盖 10-05 已核 arXiv 正文事件日期，亦不重新创建 10-02 工作。

### 2610.02953 — 去掉 beacon Key 的显式位置旋转才可换计算次序

[SlimKV exact v1](https://arxiv.org/html/2610.02953v1) §§3–5、Fig.2、Tables 6–7 与 Limitations：在 token 维用学习 beacon 汇聚历史，再分层设 K/V rank。raw Key 与所有 Query 仍有 RoPE；训练 beacon Key 不做显式位置旋转，才能把高维 K 上投影移到 Query 侧、V 上投影移至聚合后。若不适配只在推理去掉旋转，可能掉质量；这不是原 checkpoint 的无损压缩。LongBench/Needle 有有限压力对照；运行时对照为 Llama-3.1-8B、A100 80GB、BF16、batch 1、PyTorch eager、32K–128K context、生成 128 tokens、三次中位数，full KV 过长用合成张量避免 prefill OOM。这里的端到端只是每 token decode，不是全请求 SLO；表中 reconstruction 对照也换了 beacon RoPE 设定，不能把全部差额归为重排单因果。只报告机制约束和可比边界，不将标题数字当可部署收益。
