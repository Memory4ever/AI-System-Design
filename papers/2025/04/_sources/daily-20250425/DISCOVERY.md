# 2025-04-25 Daily：发现与准入

## 窗口与官榜

- 北京时间 2025-04-24 自然日，即 `[2025-04-23T16:00:00Z, 2025-04-24T16:00:00Z)`。使用 [arXiv 官方 2025-01-06 版日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，该时段为 EDT，周三 20:00 计划公告对应北京周四 08:00。计划不当实测发稿时间。
- [04-24 05:35:43Z 实际官榜](https://web.archive.org/web/20250424053543id_/https://arxiv.org/list/cs/new) 页头 `Showing new listings for Thursday, 24 April 2025`。New 388/388、Cross 52/52、Replacement 272/272，共 712 个唯一列表 ID。原件 2,121,893 bytes，SHA-256 `df4251378a0142fc780361f5ecc0f7e1390650725a1075b336b63b13bf8d269c`。[02:34:10Z 实际重放](https://web.archive.org/web/20250424023410id_/https://arxiv.org/list/cs/new) 同页头、同字节。不以 Availability/CDX 当公告，不宣称找到了换榜时刻。
- 一次标题补检实际覆盖三段的训练数据、LM 推理/并行/硬件、Agent、跨语种、世界模型相关词；再定点读拟选和代表排除的完整题摘或官方说明。名单只记录已作决定及具名必要待办；712 不是逐篇阅读或候选数量。

## 首批等独立校准

以精确 arXiv ID 或作者正式发布做定点去重；下表拟选不是实验或 Books 结论。arXiv New 是已证公告归属，不用提交时间，也不宣称无全球早稿。

| 位置 | 精确原件 | 准入或排除理由 |
| --- | --- | --- |
| Anthropic 04-24 | [Modifying LLM Beliefs with Synthetic Document Finetuning](https://alignment.anthropic.com/2025/modifying-beliefs-via-sdf/) | 拟选 2 + 2 + 2 = 6。官方作者文标 April 24，`Basic Science` 的非敏感知识测量显示：直接选择、开放问答和迁移问题可能不一致，因而不能用答对原问题替代跨任务知识泛化。后续只核非敏感对照、模型与评测口径，不记录双用应用、危险主题、实现配方或规避细节。 |
| New #17 | [HPU v1](https://arxiv.org/html/2504.16112v1) | 拟选 3 + 2 + 2 = 7。把大批次带宽受限的注意力交给外接带宽设备，而 GPU 保留计算密集路径，是设备放置选择；题摘有 PCIe FPGA 样机线索，待区分实际原型、扩规模推算、PCIe 与负载代价。 |
| New #204 | [QuaDMix v1](https://arxiv.org/html/2504.16511v1) | 拟选 2 + 2 + 2 = 6。固定 token 额度下，把逐样本质量与域多样性放进同一个采样决策，而非先筛质量再独立调域配比；待核小模型搜索、训练预算及独立策略对照。 |
| New #277 | [A Post-trainer's Guide to Multilingual Training Data v1](https://arxiv.org/html/2504.16677v1) | 拟选 2 + 2 + 2 = 6。控制双模型家族的语言组合后比较摘要、指令和数学；若迁移受任务与混合设置共同制约，不能从单语言或单任务做全体数据分配。待核语言样本、任务配比及反侧。 |
| New #278 | [Offline Robotic World Model v1](https://arxiv.org/html/2504.16680v1) | 拟选 2 + 2 + 2 = 6。离线策略使用想象 rollout 时惩罚不可靠转移，区分状态预测质量与策略能否安全消费它；待核不确定性与对照、真实数据来源、实际评价环境和任务边界。 |
| DeepMind 04-24 | [Music AI Sandbox / Lyria 2](https://deepmind.google/blog/music-ai-sandbox-now-with-new-features-and-broader-access/) | 代表排除。官方原文的新事件是更广美国访问与 Lyria 2 宣布，介绍延长已有音频、按文字局部编辑、Lyria RealTime 表面功能和 SynthID 水印声明；没有交代 2 的新生成/流式算法、同条件测量或可复查的代价。不能从功能演示倒推出扩散架构或实时延迟，也不把当前外链版本回填到当窗。 |
| Seed 04-24 | [Let the Code LLM Edit Itself When You Edit the Code](https://seed.bytedance.com/en/public_papers/let-the-code-llm-edit-itself-when-you-edit-the-code) | 代表去重。目录正式卡虽标 2025-04-24，下载直链 [arXiv:2407.03157](https://arxiv.org/abs/2407.03157)，旧 [v1](https://arxiv.org/abs/2407.03157v1) 同作者、题名、PIE 缓存口径。Seed 卡没有宣布另一个精确版本或给出新证据，不按目录重收；列的 DeepSeek-Coder 是实验模型，不是 DeepSeek 当日发布。 |
| New #25 | [LegalRAG v1](https://arxiv.org/html/2504.16121v1) | 代表贡献排除。题摘的双语政府公报实验比较普通与改造 RAG，未指出可迁移的新检索、状态或执行约束；不是因法律主题就排除通用机制，若后续发现具名可靠性纠错只重开相应判断。 |

## 具名修订定点与下一轮校准

| 官榜位置 | 精确版本差额与初判 |
| --- | --- |
| Replacement #590 EAGLE-3 | [v2 Table 4](https://arxiv.org/html/2503.01840v2#S4.T4) → [v3 Table 4](https://arxiv.org/html/2503.01840v3#S4.T4)。同一 H100、LLaMA-Instruct 3.1 8B、MT-Bench，SGLang 基线/EAGLE-2/EAGLE-3 的 158.34/244.10/373.25 tokens/s 未变；v2 表题、列名及引出句写 latency，v3 更正为 `throughput at batch size = 1`。不新增延迟测量，也不把大批 SGLang 那个无树链长配置自动套给此表。v3 [§4.4](https://arxiv.org/html/2503.01840v3#S4.SS4) 仍写 RTX3090、[Table 5](https://arxiv.org/html/2503.01840v3#S4.T5) 仍标 A100，冲突未解决，不能按卡种采用这组数。重要口径纠错拟收、深入、不重复评分；既有 [v1 日报](../../../../2025/03/05/README.md) 与 [v2 日报](../../../../2025/03/26/README.md) 只用于事件去重和照录原有冲突。 |
| Replacement #622 MegaScale-Infer | [v2 §5](https://arxiv.org/html/2504.02263v2#S5) → [v3 §5](https://arxiv.org/html/2504.02263v3#S5)。旧版已有预注册缓冲、接收轮询及可选拷贝；v3 新披露发送方 completion、接收方确认后的 GPU 可见性 flush、以及后续计算流等待。该差额说明远端写入完成不等于 GPU 消费可见；不声称是代码新引入，也不从说明推导零同步。v3 §7.1 补 vLLM `0.6.6.post1` / TensorRT-LLM `0.15.0` 基线版本，非新跑表。重要实现说明拟收、深入、不重复评分；[v1 日报](../../../../2025/04/05/README.md) 只查同族。 |
| Replacement #662 MoE Parallel Folding | [v1](https://arxiv.org/html/2504.14960v1) → [v2](https://arxiv.org/html/2504.14960v2)。比较摘要、正文段落、机制/评价小节及图表内容：抽出的 62 个正文段落标准化文本均相同，图表正文一致；可见的作者/排版变化不新增并行布局、dispatcher 语义或实测。[非作者复核后按非技术修订关闭](INDEPENDENT.md#六个新见修订与一处关闭)，不重跑旧实验；并不声称 TeX 字节或未读取附件完全相同。 |

## 当前定点停点

- 下表保留四项的原准入范围；现已按[独立正式回读](INDEPENDENT.md#四项定点续筛)投影日报，04-24 官榜归属不变。#270 的表文冲突按定点深入、#372 只列 Fig. 2 额外证据。有关安全标题只进防御性筛选，不展开攻击工作流。

| 同一官榜位置 | 定点信号及拟准入边界 |
| --- | --- |
| New #80 [TeLLMe v1](https://arxiv.org/html/2504.16266v1#S4) | 拟 `2 + 2 + 2 = 6`。三值权重的查表算子和重排 Attention 让预填/解码同在 KV260 上运行，是明确的设备可行性问题。§IV/Tables III–V 的 0.7B、9.51 tok/s 与 64-token TTFT 0.55s 限该原型；先前 FPGA 和手机 CPU 的模型/量化与预填条件不同，不用 16.4× 作等配置证据。正式需核两相资源、功耗分母和 host 责任。 |
| New #180 [ManipDreamer v1](https://arxiv.org/html/2504.16464v1) | 拟 `2 + 2 + 2 = 6`。动作树将原各自的语言 primitive 关联为生成条件，首帧深度/语义另一路；Table 1 同 RoboDreamer 替换有局部改善，但 held-out FID `7.336→7.433` 反退。不把视频条件当可执行动作树或真实 robot success；正式核各对照和下游边界。 |
| New #270 [Skywork R1V2 v1](https://arxiv.org/html/2504.16656v1#S3.SS3) | 拟 `2 + 2 + 2 = 6`，具名表文纠错定点深入：缓存有非零优势的既有样本改变训练人口；Table 2 报有效样本 `<40%→>60%`，但 MathVista 两行均 74.0，正文写 74.0 vs 73.8，不能拿正文签增益。Table 3 加 GRPO 后作者幻觉率却 8.7→9.1。发布者 [官方 GitHub](https://github.com/SkyworkAI/Skywork-R1V/blob/main/README.md) 标 04-24，[HF 模型 API](https://huggingface.co/api/models/Skywork/Skywork-R1V2-38B) 的 `createdAt=04-22T09:05:50Z` 只证仓创建，不能代公开权重或同报告；不把阶段改进转为硬安全或习得因果。 |
| New #372 [AIMO-2 v1](https://arxiv.org/pdf/2504.16891v1#page=6) | 拟 `2 + 2 + 2 = 6`，只交 §4/Fig. 2 的变候选数对照：每次最多看 16 份摘要、对八个选择再取多数，超过 32 个生成候选效果不稳。NVIDIA [04-15 官文](https://blogs.nvidia.com/blog/reasoning-ai-math-olympiad/) 是竞赛回顾、说正文将来发布；现行 [NeMo-Skills release 说明](https://github.com/NVIDIA-NeMo/Skills/blob/main/docs/releases/openmathreasoning/index.md) 标 04-23、内容已与 v1 Table 7 的固定 64 候选比较重叠，不能用 Table 7 区别发布。数据 registry 创建时间不是正文或权重可用时刻；不声称没有更早的 Fig. 2，见[定点备审](EVIDENCE.md#new-372-aimo-2-v1)。 |

## 后段主题实读与新一批准入

复用同份全 CS 官榜，以 `language model / LLM / reasoning / policy optimization / distill / retrieval / memory`、`kernel / GPU / accelerator / FPGA / quantiz / attention / compiler`、`world model / JEPA / vision-language / diffusion / agent` 等同义组交叉看标题，覆盖 New #1–388、Cross #389–440、Replacement #441–712；不是把正则命中一律入池。以下是实读的高信号项与代表停止点，安全相关不追攻击材料，不声称逐项核了 712 篇。定位回本页榜位、精确 HTML；公开归属用同页 04-24 公告，不取 v1 页眉 UTC 日期、提交或后版日期。

下表原准入记录中六个 Replacement 已[正式独立通过](INDEPENDENT.md#六个新见修订与一处关闭)并投影；本组的五项 New 和下方八项 New 留给 Harvey 校准。

| 位置 | 只交独立准入校准的新增主张 |
| --- | --- |
| New #116 [Transitive Array v1](https://arxiv.org/html/2504.16339v1#S3) | 拟 3 + 2 + 2 = 7。普通位稀疏跳过零项；这里在同一输入上按位掩码子集的包含关系重用已算部分和，scoreboard 同时约束执行先后和多 lane 均衡。需核 §§3–5 静动态元数据、scoreboard 成本与真实／随机数据差异；FC/Attention 硬件评价不当部署端到端。 |
| New #138 [SplitReason v1](https://arxiv.org/html/2504.16379v1#S3) | 拟 2 + 3 + 2 = 7。小模型学到何时交接一段推理，大模型生成后交还控制，非逐 token 概率校验，也不是请求级路由。§§4.4–5 明确精度评价原型未流水 overlap，延迟收益是用 A6000 profile 模拟，GRPO 奖励没有真实大模型代做，双份 KV；拟收控制/资源契约，不采模拟倍率当实测。 |
| New #163 [TCSM v1](https://arxiv.org/html/2504.16431v1#S3) | 拟 3 + 2 + 3 = 8。把离散扩散的分数匹配置于干净目标分布的局部概率比，给只能在干净空间定义的教师与偏好留下接口；需核 §3 推导使用条件及 §§4–5 的有限预训/后训对照，不把等价特例、奖励和蒸馏当作同一经验命题。 |
| New #333 [RAMba v1](https://arxiv.org/html/2504.16795v1#S3) | 拟 3 + 2 + 3 = 8。在递推主路径之外，仅一次块选择/搬运并复用跨层共享 KV，让精确读取与 GPU 内驻规模能分别设计。§4.3 Fig. 3 的 64M 是单一 passkey；RULER 单针只到约 4M，Table 3 其他检索随长度衰退；需核 §4.4 主机驻留、实际搬运与编解码设置，不当无损长上下文。 |
| New #384 [GNA v1](https://arxiv.org/html/2504.16922v1#S3) | 拟 3 + 2 + 3 = 8。逻辑稀疏不等于硬件跳块；用 stride 把邻域内若干 query 的读集合对齐，再以多维 tile 估计实际 Q/KV 成本、按 Blackwell FMHA 实做。须区分 simulator 上界、kernel 与端到端模型数据及质量变化，只讨论论文自身，不恢复停查机构来源。 |
| Replacement #522 [MSSBench v1](https://arxiv.org/html/2410.06172v1) → [v2](https://arxiv.org/html/2410.06172v2#A1.SS1) | 重要安全评价变化；v2 主表结果有变，新增 A.1/Figs. 8–9 的逐类别 instruction-following，旧 intent binary 分类移至 A.2，不从同号图推同一测量。只交安全/不安全聚合指标、模态条件、评价版本差额；不展开样本、输入构造或规避。 |
| Replacement #533 [Sufficient Context v2](https://arxiv.org/html/2411.06037v2#S5) → [v3](https://arxiv.org/html/2411.06037v3#A2.SS1) | 重要适用范围缩减；v2 Table 3 同列 Llama 3.1 8B 与 Mistral 3 7B，v3 把微调移入 Appendix B.1，仅保留相同 Mistral 行；v3 不再支持用此表做两模型复证。保留 Mistral 负结果，不猜为什么删、也不把作者修订当官方撤回。 |
| Replacement #541 [Critic-V v4](https://arxiv.org/html/2411.18203v4) → [v5](https://arxiv.org/html/2411.18203v5) | 重要实验口径冲突；29,012 样本和 Qwen2-VL-7B 一致，但正文 critic 配置从全参 DPO、1024 tokens 改为 LoRA rank 8、2048 tokens，并有不同的 DPO 系数/训练超参。原表文字未变，不能推出重跑、增益归 LoRA 或旧配置仍可复现 v5。 |
| Replacement #592 [RDP v2](https://arxiv.org/html/2503.02881v2) → [v3](https://arxiv.org/html/2503.02881v3#A0.SS7) | 重要新消融；新增 App. G/Table VI 只核同一 force-sensor peeling，默认 0.95 overall，只有法向力 0.48、对称 tokenizer 0.58、DP 0.44。已有慢规划/快反馈与三任务主表不重计；不以单任务确认所有输入和速率的因果。 |
| Replacement #601 [MAST v1](https://arxiv.org/html/2503.13657v1) → [v2](https://arxiv.org/html/2503.13657v2#S3.SS3) | 重要新增泛化检查；固定旧 taxonomy，在 OpenManus/MMLU、Magentic-One/GAIA 新轨迹上做一致性评估，§3.3 报 κ=0.79；不是 v1 的 κ=0.88，也不与 Table 2 的 judge few-shot κ=0.77 混算。Fig. 1 新注不同任务不可横比；谨防文内 κ 主体表述混杂。 |
| Replacement #626 [EMPO v1](https://arxiv.org/html/2504.05812v1#S4) → [v2](https://arxiv.org/html/2504.05812v2#S4) | 重要评价重设；数学 Table 1 数字仍同一组，Table 2 从 Instruct 上常识问答换成 Base 上 MMLU-Pro（7B 32.1→50.1，但 Instruct 55.2），不是原常识表的同比扩展，不把不使用外部正确标签等同无模型依赖。 |

### 代表排除与停止点

- New #150 [Less is More v1](https://arxiv.org/abs/2504.16408v1) 完整题摘说明共享任务、24 个训练示例，反向构造 prompt、检索合成和两段筛选统一进入 LoRA+；本窗不据竞赛名次把各既有模块的组合当通用执行或可归因的蒸馏机制。New #206 [MFRA v1](https://arxiv.org/abs/2504.16516v1) 完整题摘的对照是 VLN 基准上多层视觉/语义融合，未提出独立于导航配置的新状态/动作契约。Cross #440 [2504.16917](https://arxiv.org/abs/2504.16917v1) 标题明确为钙成像活动解码，不入主线，不读领域正文。
- New #242 JEPA for RL v1：原排除撤销，独立改判 `2 + 1 + 2 = 5`。像素 CartPole 的对照区分方差反塌缩与 PPO 梯度塑造的控制表示，非单任务换组件；[作者标准证据](EVIDENCE.md#来源回执改判的两项证据)待 Mencius 正式回读，不延伸至真实动作证据。
- Replacement #527 Attention Tracker v1 → v2：原「同表、重复」撤销。Table 1 两块增加模型行，既有防御检测切片亦同版不同方向；Table 2 汇总 AUROC 随人口变化，应作重要修订，不重复评分。仅核聚合防御评价；[作者版本证据](EVIDENCE.md#来源回执改判的两项证据)待 Mencius 正式回读。
- Replacement #529 [LumosCore v3](https://arxiv.org/html/2411.01503v3) → [v4](https://arxiv.org/html/2411.01503v4)：比 Interleaved Wiring 主张、训练 testbed 和合成规模结果，三者无新配置与数值差额；v4 的摘要/引用显示调整不是新版机制，不借 2026 年改题版。Replacement #610 [单序列并行推理 v2](https://arxiv.org/html/2503.20533v2) → [v3](https://arxiv.org/html/2503.20533v3) 的 §4 实验配置与表不变，实际差异落在引用表示／附录例句格式，不将旧机制重列。Replacement #652 [CAOTE v1](https://arxiv.org/html/2504.14051v1) → [v2](https://arxiv.org/html/2504.14051v2) 比 §3、实验表与新增/删除的段，变化在引文呈现，不重审既有 eviction 机制与数字。
- New #103 [Symmetry-Aware v1 §2.2／Tables 2、4](https://arxiv.org/html/2504.16312v1#S2.SS2) 保持限定排除。Random Label Embeddings 是固定随机初始化标签向量，encoder 仍用真实标签监督训练；Table 2 的 Random Baseline 是另列 50% 的猜测。表中训练法在同一 Wikidata 关系与模板族上饱和，训练样本量和 MNLI 遗忘也是该设置下的读数，不能隔离跨关系／跨模板收益及搜索预算；不是随机未训练模型也达 100%。只在有实质跨关系或模板对照时定点重开。
- New #185 [Harden and Catch v1 §§2–3/6](https://arxiv.org/html/2504.16472v1#S3) 区分回归测试与面向新功能的失败判据，保留“旧版通过、新版失败也可能正是预期改动”的条件；§2 是旧团队工作回顾，§6 是挑战与示例分析，未给新 JiT 系统的验证对照。按新证据不足排除，不据此否认该问题，未读取或生成攻击材料。
- New #228 [GoalAct v1 §4.2.2/Table 3](https://arxiv.org/html/2504.16563v1#S4.SS2) 拔掉全局计划后同 GLM-4-Plus 在单个 LegalAgentBench 上 0.8710→0.7896；这证明在该组合删除该步骤有代价，不是与同工具和预算下另一种层次规划的对比，未支持现有感知/计划/执行分层之外的新合同。New #314 [HEMA v1 §§3.6/4.1/4.3](https://arxiv.org/pdf/2504.16754v1#page=6) 是摘要与向量检索并用；AUPRC 0.72 对 compact-only 0.46，不是翻倍，0.53 绝对差对应 Raw 0.19；年龄剪枝是检索时延而非整轮时延。保留指标冲突交排除复核，不把试验配置写成新持久化机制。

### 首轮题摘后再定点准入

这八项仅按已决定的疑点回读，不转成新的宽榜队列。均待独立准入；下列是各自的最小可复核证据，不是第二份正式候选表。

| 位置 | 拟准入与证据边界 |
| --- | --- |
| New #30 [MARFT v1](https://arxiv.org/html/2504.16129v1#S5) | 拟 2 + 2 + 2 = 6。动作级和 token 级的 critic 在双 agent 的 rollout 上面对不同信用粒度，§5 Fig. 3 与 App. B.2 的超参反侧表明单体 PPO 不一定崩；只在 3B、单步数学演示，不外推长程工作流或多 agent 优势。 |
| New #39 [SparseJEPA v1](https://arxiv.org/html/2504.16140v1#S5) | 拟 2 + 2 + 2 = 6。给隐空间加语义组稀疏惩罚，改变预测表示可以共享什么；Table I 是同一自行实现的 JEPA 和 SparseJEPA 小规模 CIFAR-100 预训后线性探测，不是原 ImageNet recipe 或真实闭环。grouping 的信息论不替代预测表征有效性。 |
| New #83 [COBRA v1](https://arxiv.org/html/2504.16269v1#S3) | 拟 2 + 2 + 2 = 6。让二值正负及零激活矩阵路径共享单一 RBMM，在小 FPGA 上三份较宽中间矩阵放不下而回 DDR，解释名义二值与可执行的差额。Table II 是 encoder BERT 及 GOPS/W，不同于 #80 生成模型；GPU 分母与 FPGA 功率测量须分，不能由 311× 签净优。 |
| New #151 [PonTE v1](https://arxiv.org/html/2504.16411v1#S2) | 拟 1 + 2 + 2 = 5。保同 causal LM 的末 token 读出，只把所需属性放进 prompt，使同文产生随任务而变的聚类/相似度表示，不为各属性微调；Table 4 有同基座 PromptEOL 对照且某些设置仍弱于监督 embedding，不当无成本通用索引。 |
| New #235 [PIS v1](https://arxiv.org/html/2504.16574v1#S5) | 拟 2 + 2 + 2 = 6。token 保留与句子抽样决定不同层级的输入可见性，§5.3 Tables 4–6 能分去除组件和局部计时；§7 仍需按比率训练、技术材料断句会错。先核压缩代价、单独比率/输入长度、理论采样论证不授生成无偏。 |
| New #259 [ParetoHqD v1](https://arxiv.org/html/2504.16628v1#S4) | 拟 2 + 2 + 2 = 6。按偏好方向从 Pareto 近邻取样，再复用有限数量的生成集，不同偏好并非共享一个独立同质监督池；Table 1 的 `N=5/11` 不同且增强占作者开销约 83.5%，固定每偏好还有 SFT，非任意 reward 对齐。 |
| New #285 [PIN-WM v1](https://arxiv.org/html/2504.16693v1#S4) | 拟 2 + 2 + 2 = 6。可微刚体与可对齐渲染先做系统辨识，再围绕识别值随机化而非任意随机化；§IV Tables I/III 两种域、真机 20 次及未随机化反侧要分。低维刚体假设、视角与阴影、无 Dreamer/DP 真机同配置对照，不能推广至任意变形或真机安全。 |
| New #386 [Latent Diffusion Planning v1](https://arxiv.org/html/2504.16925v1#S5) | 拟 2 + 2 + 2 = 6。在同一可执行潜空间中把无动作序列给 planner、次优带动作轨迹给 inverse dynamics，保留不同数据义务。Table 1 只加无动作数据的仿真增量小且有反侧；Table 3 是 Franka 单一 Lift、小样本和不同数据组合，不以文摘“仿真”抹去真机证据，也不通用外推。 |
