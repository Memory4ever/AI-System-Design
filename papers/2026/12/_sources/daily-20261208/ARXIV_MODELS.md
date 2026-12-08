# SRC-ARXIV：模型、训练与多模态切片 — 2026-12-08

窗口：北京时间 2026-12-07 自然日。原始入口是 [cs.CL](https://arxiv.org/list/cs.CL/new)、[cs.LG](https://arxiv.org/list/cs.LG/new)、[cs.AI](https://arxiv.org/list/cs.AI/new)、[cs.CV](https://arxiv.org/list/cs.CV/new)、[cs.RO](https://arxiv.org/list/cs.RO/new) 页的 `Monday, 7 December 2026` 批次，[官方公告日程](https://info.arxiv.org/help/availability.html#announcement-schedule)中对应美东周日晚、北京时间周一。提交时间另列于论文 `Submission history`，不用于替代公告日。范围：基础语言模型结构/生成/训练、表征和多模态基础模型、World Model/VLA；跨分类同 ID 一次，推理服务运行时、平台评估与 Agent harness 交各自切片。这里只记录主题命中/筛选，不把宽列表当待逐篇关闭队列。检查始于北京时间 09:10；本文件增量更新。

## 发现入口及止点

列表实际单页含全组，标题和完整题摘/定点摘要用于按主题语义筛选。每页 stop 于 Replacement 末行，无第二页：cs.CL 45/50/46，cs.LG 128/108/135，cs.AI 89/130/120，cs.CV 188/39/99，cs.RO 61/13/36（顺序均 New/Cross/Replacement，跨分类有重复，**不是候选数或全文审阅量**）。初抓 CL 非压缩流发生传输超时；压缩重取成完整 453,935 bytes，官方组计数与解析条目一致。标题有界补检覆盖 LoRA/优化/梯度噪声/teacher-student/rollout&preference，token/positional/稀疏 attention/专家路由/long-context，latent reasoning 和 diffusion（mask/schedule/AR transfer），VLM representation/生成、persistent state/action-conditioned latent dynamics/video generation、VLA/grounding/contact&controller。其他领域视觉任务和传统规划未扩为逐项队列；AI for Science 排除。官方列表的旧版记录只在本批有 withdrawal、变更说明或正文差异线索时重开，Cross 不作为首次披露证据重复计数。

## 已关闭的撤回、行政更新及归口

- [LongCat Recall Sparse Attention `2611.27233v2`](https://arxiv.org/abs/2611.27233v2)，CL Replacement，12-07 北京时间公告，v2 记录 12-04 03:04:24 UTC 提交（withdrawn）。作者明确撤回：旧稿 §3 理论公式不正确，§6 实验设置有误并影响主要结论；不得使用残留摘要或旧 PDF 作为正面证据，不评分、不入选。已定位旧采用链：[11-24 Daily（已解除失效候选与 §4 采用）](../../../11/24/README.md)与 [Ch45 正文证据段](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#structured-knowledge-只有进入-physical-access-plan-才改变-kv-成本)，主编已移除这两处失效采用；写后独立复核另见报告 §6。不得把两条旧结论沿用；可接受恢复原件是作者新稿修正理论与对照再评估，不以旧文仍可下载解封。
- [KnowinBrain-1.5 `2612.03702v2`](https://arxiv.org/abs/2612.03702v2)，CV Replacement，12-07 公告，12-04 07:31:00 UTC 提交（withdrawn）。作者标格式、组织、技术叙述待修；不能据此臆断已证实验错误，也不采用撤回稿。按精确 ID/正文标题检索 Books、papers、docs 未找到旧采用链。
- [Gauge-Equivariant Attention `2609.31755v2`](https://arxiv.org/abs/2609.31755v2)，CV Replacement，12-07 公告，12-04 04:58:50 UTC 提交（withdrawn）。作者无法把部分结果回证到实验记录且认为新颖性夸张，并声明已申请期刊撤稿；这不等于出版方已处理。不采用旧稿，不评分；按精确 ID/正文标题未找到旧采用链。
- [LeVJEPA Scaling Laws `2612.06223v2`](https://arxiv.org/abs/2612.06223v2)，LG/AI Replacement：版本说明只改变作者 affiliation、技术无变化，本窗不重收。[AutoLogi 对照纠错 `2612.06329`](https://arxiv.org/abs/2612.06329) 属平台评价，已转专门切片追踪；[CORE-DRAFT `2612.06332`](https://arxiv.org/abs/2612.06332)、[Rider `2612.07680`](https://arxiv.org/abs/2612.07680) 与 [Level of Detail Attention `2612.06330`](https://arxiv.org/abs/2612.06330) 是推理近似/运行切片，不在本切片复列。

## 第一批准入校准（待完整范围收口）

- 拟入选：DOLA `2612.06391` 的采纳命题不是“见视频即可执行”，而是相邻特征差分加有标注 grounding 如何改变潜动作可读出，同时保留无动作监督负对照。连续潜推理 `2612.06444` 不是一般性能比较；删除逐潜变量 loss 加 pause-token/尾部消融对照可区分目标计算通道与模型忽略的占位位置。主编在源页核对阶段确认准入方向，要求保留这些限制。
- 题摘排除/归口抽检：[AutoG2P `2612.06464`](https://arxiv.org/abs/2612.06464) 的完整摘要为以配对数据和质量筛选建立波斯语 G2P，再训端到端标注模型；未有基础语音模型/跨模态表示机制的增量。其贡献排除不依赖精确公开日期。[VideoPkg `2612.06392`](https://arxiv.org/abs/2612.06392) 的方法中心是给小视频 Agent 的代码动作传递可重用视觉工具、状态和执行反馈，不是本切片的模型架构，转 Agent；[Beyond Translation `2612.06498`](https://arxiv.org/abs/2612.06498) 的适配题对差异检验是跨语言评估基础设施，转平台评估。同 ID 不在两切片复算。

## 已完成证据复核的候选（增量）

### [DOLA: Latent Action Representation Learning from Delta Observations](https://arxiv.org/abs/2612.06391v1)

公开：2026-12-07 full manuscript，cs.RO New（cs.CV/cs.LG cross）；v1。更早的[作者演示页成功部署](https://api.github.com/repos/dola-ssl/dola-ssl.github.io/deployments/8123857491/statuses)为北京时间 11-28（03:27:58 UTC），[固定旧快照](https://raw.githubusercontent.com/dola-ssl/dola-ssl.github.io/12f73e0a2d23eb16fbb2b187fef782c88daf4c18/index.html)已公开机制、部分对照和演示、没有 full paper；不把本窗当这些发现的首次披露。本窗采纳增量限精确论文首次可定位的新 App G/H 控制（匹配的短窗口 raw/delta 对照及 state probing），旧网页证据仅作上下文。`2+2+2=6`，对动作 grounding 缺口作定点深入。现有视频重构瓶颈能学到运动变化，却不能识别执行器坐标；差分视觉特征→双向逆动力学→用部分真实动作对齐线性 head，并让动作历史以因果前向预测约束学习，提供可分开测量视觉变化、可解码动作、真实执行的设计。[v1 §2、§3.1–3.3、§3.5–3.6、§5、App G/H](https://arxiv.org/html/2612.06391v1#S2)。

Push-T 表 1 同协议零标签 vs 5% 时，DOLA 冻结潜变量线性 probe MSE 0.84±0.05→0.01±0.01，均值基线 1.10；差分去除在四环境表 6 平均增 0.25 MSE，去协方差正则平均几乎不变，不能归功于全部组件。表 2 固定潜动作维数 128，三/四环境 probe 最优；LIBERO 90/10 用 90 个训练任务全部动作标签，不能把 5% 写成通用配置。表 3 共用下游 VQ-BeT 设置、用相同已标注动作重拟合线性头，三 seeds、报最佳 checkpoint，probe 不等同控制。Franka 21/25 是外部生成并经筛选的推移计划、用随机任务无关**有动作校准**训练后的单臂开环执行，不含对退回视频的全候选成功率、无需标签或安全闭环保证。参数量 47M vs DreamDojo 710M 是对所测配置的参数比较，不等于端到端省费；未复现。

Books：建议 `整合` 至 Ch26 `MULTIMODAL-EMBODIED-VLA` 的无动作视频/latent action 交接附近；[现有章节](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)已有未来预测只是表示、动作端须监督的原则，旧网页已有 0%/5% 可解码性差异，不当本窗新增；新 App G 单 frame pair 控制无时聚合/AR：Push-T 0.09→0.59、LIBERO .38→.82、MimicGen .20→.85，但 VizDoom 1.00→.99；App H state probe Push-T R² .59→.22（三 seeds），不是无状态或无未来泄漏，双向 IDM vs causal 更须权衡。不要另开 Ch25 或整段论文复述。主编落实和写后复核另记。

### [When Continuous Latent Reasoning Fails: A Controlled Study of Representation Collapse](https://arxiv.org/abs/2612.06444v1)

公开：2026-12-07 full manuscript，cs.CL New；v1。[作者公开代码事件](https://api.github.com/repos/khashalavi/representation-collapse-continuous-reasoning/events?per_page=15)的 `public=true` branch Create 为 11-18 21:07:33 UTC（北京时间 11-19），[固定 README](https://raw.githubusercontent.com/khashalavi/representation-collapse-continuous-reasoning/e5a3afcc7c4ca854c994535c8ba05fcdf574bd1c/README.md)已给出 99%/3.2×、pause 对照的简述和两类 recurrence 数字；非完整正文。本窗贡献限 v1 的量化诊断和正式对照（尾部依赖 vs 单槽，gold vs 自生成、seed 与预算），不把旧结果重新归日。`2+1+2=5`，已标准审阅；可针对诊断增量加深判断。连续槽不减少旧目标的质量门槛：在相同压缩代码中拿掉逐槽监督，再用无输入内容的 pause 位和替换潜槽的干预，能区分 curriculum 学来的答案计算、潜槽写得不对和根本没读潜槽。[v1 §4.1–4.2、§5–6，图 2–6](https://arxiv.org/html/2612.06444v1#S4)。

GPT-2 124M 合成四/六步算术；四步 c=1 自生成压缩 99.2±0.6%，去逐槽 loss 后 22.5±3.3%、reliance 0；projected recurrence 2× 为 36.2±0.3%、近同课程 pause 38.3±1.3%，预算配比需明确，勿直接把两组任意训练预算对齐。raw recurrence 1×→4× 四步准确率 30.1→60.7%，主要比较的四步 5 seed 中仅 3 个在尾部消融显著使用后续槽；六步 4× 34.8%，尾部联合作废与单槽处理的差别明显。c=2 gold 仍可读但自生成仅 22%，且仍读取错误内容，不能把生成错误归成未使用。soft mixture 的余弦上升用同熵随机混合即可重现，亦非坍缩证据。六步监督压缩仍有失败 seed；不证明无逐槽监督一般不可能，也不外推大模型/自然语言。若引用运行数字：同一 GPU、四步批量 1/64 约 3.2×/2.7×，是短位置数工作点，定长相同的 pause/recurrence/压缩同成本，不对应生产 TTFT、吞吐、precision、concurrency、SLO 保证。

Books：Ch18 `MODEL-DECODER-ONLY` [现有 Coconut 论点](../../../../../books/part-02-model/18-decoder-only.md#连续状态的更新修订与回灌)已记载逐步回灌、固定步数、课程和读出，并反对用抽出状态推原生搜索。真正具体的增量仅是实验诊断三件分开看（有效位置数对照/尾部消融/正确中间内容），建议 `仅报告`，保留现有通用机制，不把实验结论写成配方。主编判定另记。

### [What Does Cross-Source On-Policy Distillation Transfer?](https://arxiv.org/pdf/2612.06556v1)

公开：2026-12-07，cs.CL New；v1。`2+1+2=5`，标准完成。固定 teacher 和冷启动，使 OPD 在 student 访问的前缀上从不同 math / code / chat 数据池学习；将行为向量和任务准确率分开，比只用域内外准确率判断蒸馏数据更可靠。证据 §3–5、表 2–3、图 3/6–7、Limitations：MATH / MBPP / WildChat，固定 recipe 300 steps，两种模型家族和两 seed，教师 top-k 概率归一、学生不归一。MATH500 数学源比 chat 源多 +2.1/+16.0pp（Qwen3/Gemma3），但 Qwen3 distractor mention 数学源 +51.2pp、chat +8.5pp；Gemma3 HumanEval chat 与 code +22.8/+23.6pp 不等 Qwen3 可确认提升。Qwen3 三 copy-head 干预令冷启动的误继承下降 8.6±1.8pp，但 MATH500 改变 −0.8±1.0pp；仅这一类行为不能解释全部 transfer。权重近似可加有具体反例，训练 prompt 含不同系统提示及每 rollout token 数、cold baseline/teacher 强弱共变未完全因果剥离，未验证一般教师–学生差距阈值。Books 建议 `仅报告`，Ch29 `TRAIN-SFT` [蒸馏目标与 Prefix](../../../../../books/part-04-training-system/29-sft.md#distillation先定义目标与-prefix再比较-teacher)已有分开约束访达前缀与独立任务/行为回归，本次加的是局部跨域对照，不是新蒸馏接口。

### [Coordination or Conditioning? What Parallel Decoding Loses in Diffusion Language Models](https://arxiv.org/abs/2612.06600v1)

公开：2026-12-07，cs.LG New；v1。`3+2+2=7`，深入完成。以同模型、同批揭示位置与固定顺序的 chain law $P$ 为对照，不将它认作数据分布；[v1 §2–3.4](https://arxiv.org/html/2612.06600v1#S3)定理 3.2 将对独立旧 logits 分布 $\prod_jQ_j$ 的 KL 精确拆成 $\operatorname{KL}(P\|\prod_jP_j)$（coordination）和 $\sum_j\operatorname{KL}(P_j\|Q_j)$（stale conditioning）。条件一致且温度 1 才保证后项消失，greedy 时前项消失而后项可在贪婪路径出现不一致时保留分布差（理想极限 KL 可发散），不能靠同轮相关采样自动修 stale logits。§4、表 1/13 与 App D/F：CoDA 1.7B / LLaDA 8B instruct 的 HumanEval 同条件固定 4/8 位置 greedy pass@1 差 22.5–27.5pp；区间/任务依赖，GSM8K 部分未定论。高置信在两 backbone 的效果不同，LLaDA reconditioning 未复现改善；exact verifier 的额外模型评估下界不是墙钟。Books 建议 `整合` Ch24 `MULTIMODAL-GENERATIVE-PARADIGMS` [原章](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 已有独立并行与 stale-state 两种现象，但未用同模型同位置 chain 明确分账，新增这一条判断及选复核器的后果；不要承诺高置信或降低温度就可安全并行。

### [Autoregressive-to-Block-Diffusion Transfer Needs Its Anchor](https://arxiv.org/abs/2612.07364v1)

公开：2026-12-07，cs.CL New；v1。`2+2+2=6`，结构差额定点深入。[§2–3、表 1/5、App S1.10–11](https://arxiv.org/html/2612.07364v1#S2)改变的是第一去噪块一个 query 的可达集合，保留其对后继 query 可见性。冻结 AR 权重将 singleton 从位置 0 改到 4 会转移吸收角色，排除“只是 token 本身有特殊语义”的充分解释。Ling matched 500B CPT+SFT，六项均值 63.4→65.47（默认两种 first block geometry 在 S1.10 有匹配对照；仅 inference 64.24，从 SFT 65.03）；Qwen 与 Ling 的位置/预算对照只限所测任务，700B 出现保留能力退步（CMMLU/C-Eval）；确定性固定 checkpoint，不等训练重复、通用 sink 或原 AR 能力保持。Books 建议 `整合` Ch24 同上、仅“迁移时消费可见并不保证生产角色保留、通过单行几何定位”这一候选位置；不另在 Ch14 复制。

### [Separating Rate from Signal in Per-Token Masking Schedules in Diffusion Language Models](https://arxiv.org/abs/2612.07723v1)

公开：2026-12-07，cs.CL New（cs.AI cross）；v1。arXiv 标 non-archival PriGM workshop；定点 [OpenReview workshop 入口](https://openreview.net/group?id=NeurIPS.cc/2026/Workshop/PriGM) 仅见加载页，公开查询 API 403，[作者组织方入口](https://sites.google.com/view/prigmneurips2026/home)证会议身份，不证更早可读正文；精确标题/作者检索未见较早 primary paper，不据此声称全球绝无早稿。`2+1+2=5`，标准完成。80.1M DiT、GPT-2 tokenizer、WikiText-103 50K steps、seq256、每 arm 3 seed 为主，同 uniform ELBO 读出；[§3–6、表 1–2、App A/C](https://arxiv.org/html/2612.07723v1#S3)比较常数匹配、同权重置换与固定均值调整，分别检查全体 rate、spread、位置分配。BERT 的 43.46→42.26 PPL 增益中常数权重复现 79.1%，均值校正后 WikiText 近 seed noise，但 Lambada 有残差；频率排序在同权重 multiset 下反输置换，不能否定 assignment 机制。均值匹配不是逐 t 严格同掩码率，单 seed 的 diagnostic 不可当决定性证据，冻结 encoder 制备非零，BERT/KeyBERT/频率跨组硬件不同。Books 建议 `仅报告` Ch24，现有生成范式主线不需要一条 80M 权重配方；有必要时只采三层对照这一诊断，不承诺 OOD 更好或 rate-only 规律。

### [Distillation Without Completion: Decoupling On-Policy Distillation from Full Vocabularies and Full Rollouts](https://arxiv.org/abs/2612.07748v1)

公开：2026-12-07，cs.LG New；v1。`2+2+2=6`，因目标/运行时跨界作定点深入。[§3–5、App B](https://arxiv.org/html/2612.07748v1#S3)学生采 anchor+候选，仅在 K=16 词表投影上做重归一 restricted forward KL，不是完整 KL 的等价估计；causal teacher prefix 标签可 window 先交更新，训练累计窗口复用 pre-sampled prefix，actor 固定版本更新至 sync wall 时终止余轨迹，区分 within-version cache miss 和换权重后 KV 重建。表 3 的开窗+stochastic stop 本身让吞吐 −20.3%，尾重算非免费；候选 KL 单开反而耗时 5.93 h（Full 5.36）。完整 1×H100 80GB、FSDP2+vLLM 共置、BF16 投影/FP32 loss、Qwen3 4B-Instruct-2507→1.7B、12,800 DAPO-Math prompts、128 slots / max 1024+7168 tokens / 512-window / lag4：3.32 h vs 5.36（不含评估）、3634 vs 2814 obs/GPU-s（计复用、不能称新增 tokens）、6 math macro 55.02 vs 53.41，训练 seed 单一、各节设置不能外推 SLO，未运行作者实现。Books 建议 `整合` Ch31 `TRAIN-RLHF` [异步 OPD freshness](../../../../../books/part-04-training-system/31-rlhf.md#异步-on-policy-distillation-需要-sample-freshness)，原有 staleness 规则基础上只补 prefix 标签可先交与 actor 版本换代终止边界，候选 KL 细节不在多章重复。

### [VISTA: Efficient Multi-Teacher On-Policy Distillation for Large Language Models via Routing-Preserving Importance Sampling](https://arxiv.org/abs/2612.07534v1)

公开：2026-12-07，cs.LG New（cs.CL cross）；v1。`2+2+2=6`，对 teacher 消费语义作定点深入。[§3–6、表 1/2/7，App A–B](https://arxiv.org/html/2612.07534v1#S3)：保留 routed specialist 的主权重，以其本轮分数作控制变量；把小权重其他教师的差值用历史残差自适应 proposal 查询并作重要性修正，在 proposal 正支撑、固定 detached target 条件下对精确池**该次更新**无偏，非对最终能力或全 rollout 分布无偏。Qwen2.5 三种任务、三训练 seeds，中间预算 1.5 vs 3 teacher query/rollout 的 $R_{avg}$ .4454 vs .4576（相对 exact pool 97.3%，不是准确率 97.3%；hard .3358、plain IS .3743），其梯度代理 RelMSE .0132 vs .3760（plain IS），有限 empirical bias .0120 非测量零；其硬件/训练配置下 hard route 5.6 h、VISTA 6.3 h、exact pool 8.0 h；改善的是 exact pool 的查询—质量折中，不比硬路由更省时，query 数不是端到端时间，收益依赖 routed teacher 方向合理与辅助残差/覆盖，不能由三个老师推临界多老师规模。Books 建议 `整合` Ch29 `TRAIN-SFT` 蒸馏目标与 Prefix，若现有无偏声明只覆盖同师 token 截断，补这个“固定主监督、不重定义目标地估计稀疏辅助残差”的不同选择；实际算力交付需留原硬路由/精确池对照。

### [MiniMax Sparse Attention 2: Hardware-Efficient Long-Context Modeling at Frontier Scale](https://arxiv.org/abs/2612.07395v1)

公开：2026-12-07，cs.LG New（cs.CL cross）；v1。重要组件披露（本次不重复评分），深入完成。MiniMax M4 家族已在 [12-04 官方发布](https://www.minimax.io/blog/m4)及 [12-05 原审](../../../12/05/README.md#minimax-m4)披露预取前瞻和主要性能；本次的新增证据限索引头/LSE 与逻辑块分账。旧 MSA 的 128-token GQA block 能让 KV 复用填满 MMA tile，却读入较粗区域；[v1 §2–4、表 2–4、图 8/13/15、App B](https://arxiv.org/html/2612.07395v1#S2)把主 attention 的 128Q 对共享 KV（key 256、V 只拿非 rotary 的 192）与独立 16-head index 明确分开，16-token 是选择粒度，不是 MMA tile。共享 LSE 的蒸馏抑制跨 index head 的 logit 平移差异，推理才可 raw max-max 省指数；4-way learned softmax pooling 只压**索引** key 及其 dot products，不消原历史 block 候选数，不能当原始 KV 删除。2 层前的 pre-MoE state 提前算当前层 Top-k，增加对旧状态的训练/质量约束，用 host prefetch 与算/通信重叠换 HBM 预算。表 3 128K、128 blocks 的去 LSE 消融全层替换 13.24% 但 oracle attention mass recall 90.68→90.40%，靠近边界的 97–128 名变化约 40%；表 4 小模型 32K 对照，非数学等价。Key/value 共享窄头劣化，改宽度才恢复；仅一个 SKU/训练/工作负载以外不泛化。图 13 在每法各自 head config 比有用 attention TFLOP/s：BF16 训练前/反 3.98×/1.54×、FP8 prefill/decode 4.48×/8.00× vs MSA，测的是 kernel、精确 GPU SKU 和并发/SLO若不见不补填，该倍数不是 serving。MiniMax M4 vs M3 每 token 每 attention 层 cache 4× 是报告中的配置对照；MagiSparse 在 1000 个 512K 训练 packing 样本中 mask clipping 较 all-gather 少发 KV 68.7%，不是全模型吞吐。未独立跑官方 kernel/checkpoint。

Books 建议 `整合` Ch22 `MODEL-LONG-CONTEXT` [保留可寻址历史：从访问图约束到稀疏选择](../../../../../books/part-02-model/22-long-context.md#保留可寻址历史从访问图约束到稀疏选择)：现章已有 per-head 粒度和 selector revision；新增的是明确分账选择索引和原 KV、逻辑选择块和计算 tile，前瞻必须训练读兼容状态。系统侧 TFLOP/s、MagiSparse 与 host pipeline 可交叉引用、不复制 owner。官方 M4 发布与本篇属于同一家族，不把旧首发/前瞻数字挪为当窗全新。

## 模型优化与 World Model/VLA 批次补充

以下条目均在官方 12-07 北京时间 New 或 Cross 公告批、唯一 v1；按每个版本原文的机制/关键对照判断，不将作者实验写作复现。每个链接是本次读取的精确正文。

### [Critical Batch Size for LLM Policy Optimization](https://arxiv.org/html/2612.07110v1)

`2+2+2=6`，深入完成。§3–4、图1–4：把同 prompt 内 rollout 相关与 prompt 间差异分账；局部曲率 SGD 近似下增加 prompt 同时压两个方差项，加同 prompt rollout 只压组内项。Qwen2.5-Math-1.5B-Instruct / DAPO / AIME 1983–2024，目标 50% mean@1，从 128 prompts×16 rollouts 起 157 steps，翻 prompt 87 vs 翻 rollout 125；拟合沿两轴约 3.6k prompts（约 58k sequences）/ 60 rollouts（约 7.7k sequences），不是模型常数，拟合随目标变化；理论非 AdamW 步骤等价、step 数也非墙钟或 token 节省。Ch33 既有同一 prompt 分组与样本代价，增量是等总 rollout 预算的轴选择。 Books：整合 Ch33 `TRAIN-GRPO`，仅 prompt/group 两条方差和工作点不同。

### [Learning Token-Population Geometry for Sparse Mixture-of-Experts](https://arxiv.org/html/2612.07026v1)

`2+1+2=5`，标准完成。§3–5、图2/3/6、表5：使任务训练 router 使用历史 expert-population EMA 的中心/尺度坐标，并用目标方向变化与 task update 混合，selection-only bias 仍负责负载。1.79B Nemotron-CC-v2 同 seed 与同更新缩放消融，val loss 2.296 vs 2.300、全局 MaxVio .0368 vs .0605，65K-token window p95 MaxVio 却退步；只对两种 LFB 做了 3 个匹配训练 seed。两大型模型的几何图是观测而非其原路由实现，EMA 推导的平稳不相关噪声假设不等实际数据，不能自签生产路由/co-adaptation。 Books：仅报告；Ch21 `MODEL-MOE` 是 owner。

### [Learning Persistent-State World Models from Video](https://arxiv.org/html/2612.06840v1)

`2+2+2=6`，标准完成。§3–6、表1/2：history state 与语言/视觉 latent action、动作后果 rollout、语言 goal 做不同接口；同 378M Obs-WM 62.5/37.9/33.2 vs PAST-WM 65.6/49.6/37.6（单步/多步选择/PROSE）；无 rollout 多步 22.4，在线错误检测 AUROC/AP 不同（四组 AP 优先、AUROC 三组），部分 proprietary 模型仍强。PROSE 是选择题且区分合成监督/人工 ground truth；模型较擅长以往行动后果，不是已认证真实长期状态判定或闭环规划成功。 Books：仅报告；Ch25 `MULTIMODAL-WORLD-MODELS` 已区分 observation 与 history state。

### [A Simple World Action Model](https://arxiv.org/html/2612.07966v1)

`2+2+2=6`，深入完成。§3–4、表 2–6：在训练见过的 next-chunk 任务，同冻结预训练视觉表示 + L1 readout 一步回归可替视觉适配/未来想象/迭代动作去噪。LIBERO 40×50 cases 98.50% vs FasterWAM 98.75%，原生 H100 b1 CPU→CPU P50 46.74 vs 428.86 ms；5.70 ms 是另外的加速/no-I/O 工作点，不可拼比。RoboTwin 93.00% vs ImageWAM 93.45%，G1 单传送带 6 cm/s 12/20 而两基线 0/20；预训练编码器身份和模型族预算不同，没有证明未来想象在开放任务、新布局或较远决策中从此多余。 Books：整合 Ch26 `MULTIMODAL-EMBODIED-VLA` 或作现有 no-imagination 分支的反证补证。

### [Invariance Is Not Enough: Action-Grounding for Distractor-Robust Planning with JEPA World Models](https://arxiv.org/html/2612.07779v1)

`2+2+2=6`，深入完成。§3–5、表1–2：固定 CEM，加入预测等价和仅训练的 latent-delta inverse dynamics，同时用 simulator 真后果衡量候选计划排序。PEQ-only 到 CALI 的未见 distractor 成功率 PushT 72.2→90.2%、Two-Room 86.5→90.3%；有 probe 可读、跨视图相似仍排序差的反例，同扰动训练视图的 augmentation+ID 控制接近，非唯一原因。仿真 2 tasks、背景运动并非现实遮挡，把 probe、排序与结果三者分开，不能授实机 OOD/安全保证。 Books：整合 Ch25 `MULTIMODAL-WORLD-MODELS`，仅把计划排序加到 latent 验收。

### [Unified Continuous Diffusion for Multimodal Modeling](https://arxiv.org/html/2612.06732v1)

`2+2+2=6`，标准完成。§3–6、表1–3/App11.1：固定训练 data/backbone/视觉连续 diffusion，替换语言生成范式；30B tokens 下 text-vision 梯度 cosine/conflict 与单步 affinity 同向，图像 DPG 74.0 vs AR 65.2、vision-centric VQA +13.2；AR 优在语言/OCR/短 caption。长 caption 与短 caption 必须分开，文本 latent/T5 与生成读出有额外条件，作者明确未做 loss 权重的因果消融，不能把模型能力全归为同范式。 Books：仅报告；Ch24 owner，当前未控制 loss-weight，不能批准通用共训配方。

### [Denoising Predictive Coding: End-to-End Generative World Models](https://arxiv.org/html/2612.07941v1)

`3+2+2=7`，深入完成。§3–5、表1–2、图1/6/11：预测误差仅经干净过去更新 encoder，noisy future 自身和目标路径 stop-gradient，避免“让 latent 简单所以更好去噪”的捷径；slow target 防时间变平，不能只测 channel std。RoboCasa 对照 DINOv3 冻结 68.8→端到端 72.2，固定 end-to-end 的 deterministic 67.7→stochastic 72.2；这些是 RoboCasa-only 消融，不能和另一个 multi-robot 预训练及下游微调协议合并；后一协议作者称约 4,500 h，过滤后 4,478 h，指机器人视频数据时长，非 GPU-hours。工艺另含 skip-head，组合增益不全归单操作。Waymo AP 与 RECON 路线误差不同任务，均非通用实机可靠性。 Books：整合 Ch25 `MULTIMODAL-WORLD-MODELS`，只写上下文梯度与自身 noisy target 的权限。

### [ExAbs-JEPA: Learning Execution-Aware Abstractions for Hierarchical World Models](https://arxiv.org/html/2612.07358v1)

`2+2+2=6`，标准完成。§3–5、表2–4/6：AM 学同部署 controller 预算下的可达概率，兼作训练切段和计划评分；PETAL 用源相对效果 + waypoint anchor 对齐本地搜索。Button–Window 21.7% vs 两基线 0%、仍多数失败，本地 horizon 20、成功长轨迹约 210 actions；anchor 条件固定且禁线上 AM 的控制 +9.1pp，实际 AgileX 物理三项各方法 50 次，夹合/抽屉深度是失败，不当通用分解与 safety。 Books：仅报告；Ch25 已将高层建议和低层可执行性分开，本窗给局部实证。

### [MaD-WAM: Unified Masked Discrete World-Action Modeling](https://arxiv.org/html/2612.07090v1)

`2+2+2=6`，标准完成。§3–4、图2、表2–4 与固定延迟对照：单 transformer 同一组视频/动作符号可条件填 CoGen/FD/ID；提交位保留、只填未执行位，延迟大时在等 decoding budget 下 video-first 有助 action completion。LIBERO inverse 在完整 423 rollout 与 424 混合扰动 clips 比 32-step 端执行器误差，不能代物理闭环；Push-T 分 coverage 与模拟 score，双臂仅两项、各100条成功遥操示范，不能给统一掩码 recipe/普适性。 Books：仅报告；Ch26 已有已执行前缀与可修订动作的接口。

### [MemCWM: Memory for Revisits in Code World Models](https://arxiv.org/html/2612.06486v1)

`2+2+2=6`，标准完成。§3–5、表1/2/图4：已有代码/几何负责结构，生成外观历史不在该状态；用现有代理深度和相机重投 old keyframe 色彩，复用 renderer 的 reference channel 不加 attention token；gate 只在离开短时记忆或视角距离改变时读。CARLA 48 clips、365 pairs、同覆盖区358，回访 LPIPS .542→.474、约+8%成本（三 seeds，包含解码）；定义的 metric 并非真值，另有对 ground-truth 的指标，不普适可变世界或相机未知情况。 Books：仅报告；Ch25 持久状态已有独立记忆与复用验证，补局部作者对照。

### [Ithaca: Geometry-Aware 3D Memory for Revisiting Generated Worlds](https://arxiv.org/html/2612.06631v1)

`2+2+2=6`，标准完成。§3–5、表1–4：固定基座/几何 backbone，部分 LoRA 与投影将 RGB+几何向量写入持久点记忆，生成帧仅填尚无覆盖区域，观测不被新生成覆写。42,684 RealEstate10K clips；Journey 27 paths 将合成区 self-revisit 和出发点 ground-truth closure 区分，作者相比最近 3D memory 报前者误差低32%、后者+5.1dB；多基线只跑可用所列协议，记忆仍能长期固化自己生成错误，不是地图正确。 Books：仅报告；Ch25，空间记忆持久与真实世界事实状态继续分账。

### [Efficient Latent Planning with Pretrained Encoders](https://arxiv.org/html/2612.06637v1)

`2+2+2=6`，标准完成。§3–5/表1：冻结视觉主干、学习 192d task adapter 与动作 predictor，避免在 CEM 每候选反复传播密集 patch states。Push-T DINOv2 ViT-S 90%（DINO-WM 73.5%），.63s 是特定 planner 的预算；Cube 更差，换 cube-aware 代价而模型不动可缩差，证明判读损失还随阶段/目标。1.8h 已含离线抽 feature，DINO-WM 背骨和实测配置不能一概比成当前服务加速。 Books：仅报告；Ch25 已有充分状态/压缩容量与任务回退。

### [TrajPhysBench: Simulation-Grounded, Trajectory-Level Evaluation of Physical Realism in Video Generation](https://arxiv.org/html/2612.06538v1)

`2+2+2=6`，标准完成。§3–5：先从物理仿真生成有允许族/时钟的真轨迹，再端到端跟踪并评分，允许区分 lawful 事件与阈值噪声。798 clips 含684注入违规；exact trajectory ROC-AUC 1.00，图像追踪只有 .75，冻结阈值打中旗 75%违规亦误报 38/114 faithful，碰撞第二主体跟踪薄弱。v1 没有视频生成器分数，不能连这两个协议名猜排行榜或发布门禁。 Books：仅报告；Ch25，待真实生成器/追踪噪声校准的新证据后重开。

### [Detection Is Free, Diagnosis Is Not: Externally Validated Failure Characterization for Latent World Models](https://arxiv.org/html/2612.07580v1)

`2+2+2=6`，标准完成。精确版方法/§3–5：同一计划包分别用真实编码 latent 和模型预测 latent 排名，冻结 probe 只诊断表示再反事实干预及逐模块适配。重着色 plan ranking Spearman .45→.27；形体/速度复合变换同 set encoded .77 对 predicted −.09，动作除4的 intervention success 0→.28；encoder 单改仍能修一半，说明修复不独占定位。中轴偏移对照区间重叠，单源 backbone、程序对使用的环境设计，不能授普适故障隔离。说明标 InterpScience camera-ready，若取得 12-07 前同稿则改归属。 Books：仅报告；Ch25，修复不等定位的局部受控证据。

### [Beyond Generative Modeling: Harnessing Visual Latent Dynamics for Action Learning](https://arxiv.org/html/2612.07087v1)

`2+2+2=6`，标准完成。§3–5、表1–3/消融：固定视觉 teacher 的跨帧表征差分作为物理时钟上的辅目标，由 feedforward stream 读取当前帧预测；noise-time 去噪速度不是物理运动 target。RoboCasa-GR1 用100/1000示范分组，LIBERO-Plus 85.7% 作者结果，匹配的同特征选择表明 target 差分可有价值，但架构/预算 baseline 不全同，仿真结果不能取代现实长时动作闭环。 Books：仅报告；Ch26 的未来训练标签与控制目标差别已有正文，证据局部补充。

## 12-07 实质修订（同一材料家族不重复评分）

### [Blackout vs. Freeze: Analyzing Physical Failure Modes of VLAs under Camera Faults](https://arxiv.org/html/2609.39145v2)

RO/AI Replacement，v2 深入完成，不重复评分，[原 10-01 审阅](../../../10/01/README.md#blackout-and-freeze)。本次定点确认 v1 §3.1 的起点删对象控制没有 v2 的反向只保留、夹取后干预；v2 §3.1/E.3 的互补实验给“物体信息不同于 proprio”提供新证据。核心安全增量是 v2 App G.5 表25–27 按故障视角/phase 分开：同 LIBERO Spatial 模型，抓取后腕部 blackout 用全局均值使掉落 3.3→44.0%，同套拟合的 phase-conditional mean 恢复至 3.3%；freeze 4.0→44.7%→4.0%。但这是使用另一相机/本体状态预测 phase 的同套诊断，不具实机或跨域通用 mitigation 权限；其他相机/起点时全局均值可能更好，成功率与 non-target contact/step、drop/episode 仍独立。Books 建议在 [Ch26 safety envelope](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)的旧 fixed mean 段补“替换还可能泄露错误 task phase，不能当新观测”一个边界；不能用新仿真解封真实闭环。

### [Why Reconstruction Hurts Driving: Minimal Sufficient World-Action Models via Action-Sensitive Bisimulation Flow Matching](https://arxiv.org/html/2612.05187v2)

LG/RO Replacement，v2 深入完成，不重复评分，[原 12-05 v1 精确审阅](../../../12/05/README.md#minsu-wam)。本窗 §3/App B 补形式条件和证明，重构目标下的外生信息下界依赖条件独立和 observation map 的扩张性质，不能对任意背景或 encoder 适用。表2 真实 Occ3D-nuScenes 对比共用前景监督，是视觉诊断，Full-Recon clean mIoU 反胜；表3 5 training seeds ×25 scenarios ×4 个干扰层为每方法500/六方法3000 episodes，paired bootstrap/Wilcoxon（v1 无此比较），同一场景/seed 样本重复限制独立性推断，部分无干扰及碰撞对照不是全胜。Books `仅报告`，Ch25 控制相关状态，复用旧的 simulator ≠ 实车结论。

### [Slaying the Hydra: Interaction-Aware Circuit Discovery in Language Models](https://arxiv.org/html/2610.04017v2)

CL/LG Replacement，v2 深入完成，不重复评分。官方说明新增 sampled Shapley、learned masks 和 set-size schedules，不拿 v1 的原框架作本窗口新贡献。[v2 App G–H、表8](https://arxiv.org/html/2610.04017v2#A7)将同时有 Head interaction 和 controls 的条件显式化：无 pinned witnesses 且各子集尺寸均匀时采样对照排名与 Shapley 相关；实际算法只扫有限 k 并可固定下游见证，不等 Shapley。Qwen3 sampled Shapley kill .78 vs default .74，net .19 vs .35，faithfulness 与副作用不能互换；在 GPT-2 多数均值差不到 .04。完整 Shapley 对照约 124–252× 单头扫描，混有 A100/H100 且未在所有架构跑，有限任务不可推唯一 circuit。Books `仅报告`，Ch5 `WORLDVIEW-REPRESENTATION` 已区分可控干预、对照影响和可解释性；未见需先改书的 v1 采用链。

### [How Language Models Make Analogies: Their neurons keep abstract ideas apart from topics](https://arxiv.org/html/2611.07234v3)

CL/LG Replacement，v3 深入完成，不重复评分，[原 11-07 v1 审阅](../../../11/07/README.md)。新版整体重写，并以带明确题目/抽象范型的 3×3 九条合成文本执行双分离（表1及附录 B），替换一类局部表示后另一类可保留；原 v2 无此九条网格证据。作者另给跨语言同模型个案，但 Qwen 探针和调制条件、人工网格及非独立语义标签不支持跨模型普遍三类“神经元架构”或掌握一般类比。Books `仅报告`，Ch5 继续保留局部表示、分析坐标与功能验证分账。

## 模型、训练与安全对照：最后一组

### [High-Probability Generalization Analysis of LoRA Training by SGD](https://arxiv.org/html/2612.06649v1)

公开 2026-12-07，官方 New/Cross，v1；`2+1+2=5`，标准完成。§2–3、Theorems 3.1/3.4/3.8/3.10–11 与 Fig1：原矩阵光滑不推双线性因子全局光滑，先用有限时域和步长控制因子范数，再对 squared factor gradient 与有限样本泛化估计。通用阶 $T^{-1/4}$（含 log），额外 bounded-sublevel-set 与样本/步长条件才加快到 $T^{-1/2}$；自由度 $r(m+n)$ 不自动意味着下游误差或与 AdamW 等价，CIFAR 固定 ResNet 特征的 5 seed 仅说明轨迹。 Books：仅报告；Ch30 TRAIN-LORA（高概率驻点理论比较不是新的工作流）。

### [Equal Predictive Information, Unequal Context Utilization: Evidence Structure in Long-Context Language Models](https://arxiv.org/html/2612.07339v1)

公开 2026-12-07，官方 New/Cross，v1；`2+1+2=5`，标准完成。§2–5、表1–4：相同 CPI 是 Bayes log-loss 可利用信息而不是模型可利用量；以分享位将 evidence order 与总可用信息分开，一位 CPI 的 1→8 XOR share，在 20M / 310M 模型 utilization gap 大约 +.64/.33 bit。held-out RMSE 比长度基线低 63%、比近同参数描述基线低46%；外部任务 CPI 不可量测、只有方向验证。分区、逻辑运算与 distractor 结构为局部识别，不宣称复杂性下界或乘算到现实 RAG。 Books：仅报告；Ch22 已区分证据关系复杂度与 token 长度，作为局部同信息量对照。

### [ReLPO: Resolution-Lifted Policy Optimization for RL Post-Training of Autoregressive–Diffusion Language Models](https://arxiv.org/html/2612.06768v1)

公开 2026-12-07，官方 New/Cross，v1；`2+2+2=6`，标准完成。§3–5、表1–3/App D 表11–12：latent refine 修改固定前缀的后续分布，提交 token 缩小可完成集合。用共享 relaxation potential 给连续梯度和离散 value difference 生成不同信用，再将其蒸馏回共享 model；不是把 verifier 全部传入每个 latent。Evo-XXL 8.5B shared，3 seeds，等 rollout 2B 时 1.24× GRPO FLOPs、135 vs 120h（占用64 GPUs；不含 sweep），同 FLOP 的更长基线平均56.3/57.0 vs 59.7；反事实提前提交/冗余以有限8步 continuation 估计，非运行时安全保证。 Books：仅报告；Ch33 按状态/目的分信用，Ch24 仅概念交接不为单配方改书。

### [Known in Latent, Lost in Decoding: The Representation–Execution Gap in Full-Duplex Speech](https://arxiv.org/html/2612.07578v1)

公开 2026-12-07，官方 New/Cross，v1；`2+2+2=6`，标准完成。§3–5、表1 与 Limitations：固定模型读 hidden states，单独 gate Speak↔Listen，phase 双侧均从 prompt 同步真实发言时钟处理，验证“已有表示未被 native 连续解码消费”。DuplexAct Active Speaker 2291 项 2-fold OOF/GPT-5.4 judge，分 immediate rate、conditional subsequent adherence、joint success、恢复 stop lag；Lychee-FD 分离 4 层 control decoder 的基线强、补益小，User-Speaking 仍有表示/执行差。固定 gate 不能生成未学的主动语义，Interrupt-User 在修正 benchmark truncation 后 $S|I\leq15.4\%$；不能用旋转 latent 指标授权真实用户中断及网络/调度 SLO。 Books：仅报告；Ch23 与 Ch18 有表示/读出区分，语音用例未支持通用实时调度。

### [Seeing is Not Necessary: Rethinking the Limitation of Visual Grounding in Multimodal Reinforcement Learning with Verifiable Rewards](https://arxiv.org/html/2612.06700v1)

公开 2026-12-07，官方 New/Cross，v1；`3+2+2=7`，深入完成。§3–5、表1/图1 & ToySet：训练去图、评估恢复图，再对标准 RLVR、冻结 vision encoder vs LLM 和行为完成率。Blind RL 在 ViRL39K/PhysRL-38K/Thyme-RL 测量到部分 benchmark 提升，受益可来自语言段更少循环/完成率，不证明没图可以执行视觉任务；冻结 vision tower 与冻结 LLM 的非对称性只支持当前协议中的语言侧贡献，因果不是“视觉一直无用”。固定评估输入条件、图像随机化/任务分层与行为指标，保留模型视觉信息读取能力的独立验证。 Books：整合建议 Ch23 MULTIMODAL-REPRESENTATION 只补训练视觉可见以外的能力反证；若当前同类反证已实载可已有覆盖。

### [Learning Variable Length Visual Tokens for Efficient Vision Language Models](https://arxiv.org/html/2612.06803v1)

公开 2026-12-07，官方 New/Cross，v1；`2+1+2=5`，标准完成。§3–5、表1–3/表23：比较同 encoder 的固定池，以及固定池有/无后训练，更有意义的基线不是仅 training-free pruning。以不同长度 patch token 提示模型保留文字密集区域；LLaVA1.5 7B OCR 平均保留4×下89% vs固定池87%，8×约85% vs81%，其他任务未必同增，SigLIP2/Qwen2.5-14B 另有局部验证。保留率相对未经压缩者并非绝对准确率；训练、境界估计及端到端实际负载仍付费。 Books：仅报告；Ch23 作为动态分区诊断，而不是通用压缩 recipe。

### [World Model Predictive Safety Filtering](https://arxiv.org/html/2612.06735v1)

公开 2026-12-07，官方 New/Cross，v1；`2+2+2=6`，深入完成。§3–6、图1、表1–4：每步先取 nominal action，再经 world-model rollout 对若干 fallback 可达安全 margin 做检查，判定依赖模型而非既得事实。1000 held-out 仿真平面车场景比较 unfiltered/value/oracle/两 learned filter；预测方案的 residual failure 来自 timing/selection、不能称干预率越高越安全。硬件 27 trials/法，单条件 40.7→66.7% success、51.9→25.9% failure；只有 exact model 的递归安全成立，learned margin/dynamics 失配已实测违规，无 open-context 保证，独立真实观测/低层安全不得退让。 Books：整合建议 Ch26 SAFETY envelope（或已有明确显式 fallback 预测分账时仅报告）。

### [GaNsZO: Gauss-Newton Step-sized Zeroth-Order Optimization for Memory-Efficient LLM Fine-Tuning](https://arxiv.org/html/2612.07143v1)

公开 2026-12-07，官方 New/Cross，v1；`2+1+2=5`，标准完成。§3–5、表1–4：用方向 Gauss–Newton 曲率调零阶更新步长而不是存整参数尺度预条件。OPT-1.3B/Llama3.1-8B 多数任务1024训练/512验证；Llama 基线为避 OOM 换 HiZOO-L；NVIDIA 5880 48GiB 每步计时为 b16/100 steps，图3峰存是 MultiRC b1、约400 tokens，不拼同设。作者 43% 和最高6×仅相对选定低内存基线，第一阶部分模型 OOM 不是匹配质量对照，Gauss–Newton 近似非完整 Hessian 无通用步长。 Books：仅报告；Ch29 的低内存适配候选，不以作者局部内存/墙钟替代实际预算。

## 控制/数据闭环：最后六项的逐项处置

### [Beyond Visual Saliency: Physical Consistency-Guided Token Compression for Robust Vision-Language-Action Models](https://arxiv.org/html/2612.06518v1)

公开 2026-12-07，官方 New/Cross，v1；`2+1+2=5`，标准完成。现用视觉显著性并非控制依据；PCP 以**较早已执行的**动作、语义和观测历史作跨模态协方差剪 token，不将本次剪后的计算结果泄漏回选择。§3–4 表3 同30%保留，纯感知→action+guard 受扰 +6.3pp，action+covariance +10.4pp，整体 +10.8pp；固定预算下控制相关排序有实际差额，非单任务排行榜。真机单平台三任务25次/项，平均32→36%，延迟120.6–125.2→81.5–83.7ms为该工作点，非标准化或安全保证；作者 physical consistency 是 proxy，不估真实接触或本次动作后果。 Books：Ch26 仅报告。

### [Ψ₀.₁: A Steerable Humanoid VLA Model for Long-Horizon Loco-Manipulation](https://arxiv.org/html/2612.06431v1)

公开 2026-12-07，官方 New/Cross，v1；`2+1+2=5`，标准完成。同训练冻结 VLM 及相同 action expert 下游任务数据，§§4.2–4.4/表1 比 current-only、future goal 输入、固定/可变 chunk 预训练和 humanoid 后训练。固定未来 chunk 10/20与9/20，变长度14/20与13/20，完整15/20与16/20；输入未来图的 simple baseline 已有11/20与9/20，不能把全部收益归新的视觉 predictor。可执行决策是时间条件未来图作为可选引导与 controller 保留交接，局部实机 20 trials/项且混 in-domain/novel；未证明普遍长任务能力或安全。 Books：Ch26 仅报告。

### [Φ-WAM: A Latent World Action Model Conditioned on Control-Relevant Transitions for Vision-Language Manipulation](https://arxiv.org/html/2612.06836v1)

公开 2026-12-07，官方 New/Cross，v1；`2+2+2=6`，标准完成。§3.3/4.3：同预测主干下观测为动作主路径，future latent 由置信残差门注入，目标用 stop-grad 的学生–教师 feature MSE 映射，不是真实执行风险概率。LIBERO-Plus Long 纯 reactive 39.9%，控制相关预测无 gate 50.1%，有 gate 无监督52.3%，监督55.0%；泛预测约43.7→45.6，匹配能拆出 gating 与预测 target。512 heldout transition 的 gate activation 与 feature error 负相关不能代校准/真实安全，固定 horizon/少量真机任务及接触反侧不外推。 Books：Ch26 仅报告；若有真实缺口可定点加深、只补未来 latent 残差不替主观测。

### [TRACE: Tracking Intra- and Inter-Chunk Evolution via Action-to-Action Attention for VLA Failure Detection](https://arxiv.org/html/2612.06941v1)

公开 2026-12-07，官方 New/Cross，v1；`2+2+2=6`，标准完成。§4–5.6、表1–2/5–7：利用一次 policy replan 已生成的 action-to-action 矩阵，再比较随执行步迁移的 chunk 时间结构；同一个 policy 下比 pooled hidden 和外部 VLM，非只新评分任务。π0.5 同协议 AUC seen/unseen 比强对照 +3.6/+6.7 pp，对 Robometer 同200 rollouts 比；层/采样时点/attention materialization 有实际代价，非免费旁路。真机30 heldout AgiBot 轨迹、首报警只给正确检出样本，attention 变化是相关指标不是故障因果或应急权限。 Books：Ch26 仅报告。

### [Sight-RLT: Control-Oriented RL Tokens from Vision-Language-Action Models](https://arxiv.org/html/2612.07033v1)

公开 2026-12-07，官方 New/Cross，v1；`2+1+2=5`，标准完成。§4/6、表1/4：冻结 VLA 特征的全局 channel pooling 保原信息通路，Action-Q 另用示教动作监督局部注意力；同视觉/控制条件控 early vs context-conditioned late fusion，验证消费者而不是仅表示压缩得到收益。ManiSkill-Fine 四任务，表4 late 61.84%，pool-only 55.04%，同两路 early 53.73%，扩大 early proj 58.52%，不是单靠参数宽度或加一路就有效。五训练 seeds 与局部实机，不支持通用控制 decode/到部署 SLO。 Books：Ch26 仅报告。

### [AOPSI: Assisted On-Policy Self-Improvement for World Action Models](https://arxiv.org/html/2612.07980v1)

公开 2026-12-07，官方 New/Cross，v1；`2+2+2=6`，标准完成。§3–6、表2–4、App F：同训练预算比较一次/迭代采样×是否 engine scene graph 帮助，另有 Extended；AOPSI vs 迭代无帮助 Opsi 52.7 vs 43.8 首阶段、3.1 vs 0.9%完整（仍极少成功），25 轮得到1923 vs1144条，补的是失败状态动作暴露而非模型突然无监督。选择报告使用同 RoboCasa 验证集；末 checkpoint 67.6/51.3/2.9%相较各项最佳对照67.2/45.4/2.1%。助教来自仿真特权图和人工定义的援助动作，不能外推真实无专家闭环；训练预算匹配不等采集分布/成本匹配。 Books：Ch26/Ch31 只在 Ch26 记机器人环境接口；仅报告不承诺无需监督。

## 来源与交接止点

- 以上实质修订/三项撤回已定位。[`2611.37526v2`](https://arxiv.org/abs/2611.37526v2)官方标只改措辞、结果不变，和 `2612.06223v2` 一样不重复；其余没有增量说明的版本不能按版本号自动收，涉及已采用命题且有具体相反线索再定点比较。
- 模型、训练、多模态切片在上述六项关闭；五个官方 `/new` 列表读至 Replacement 末条。尚有由主编接力的三项精确证据而非未查宽列表：[`2612.07240` GraphGram](https://arxiv.org/abs/2612.07240v1) 拼写DAG压输入 embedding；[`2612.06913`](https://arxiv.org/abs/2612.06913v1) unnormalized linear attention 形式深度；[`2612.06721`](https://arxiv.org/abs/2612.06721v1) audio text-first 与音文联合的预算。其处置以主编正文为准，不在本切片重复计数或预报最终验收。
- 肯定范围外样本（标题足够、不逐项消耗摘要）：[波斯語 G2P](https://arxiv.org/abs/2612.06464)另见完整摘要，[Chopper](https://arxiv.org/abs/2612.06476)是金融欺诈预测、[Archaeo-NER](https://arxiv.org/abs/2612.07830)是考古实体标注、[IRMA](https://arxiv.org/abs/2612.07212)是通用不规则时序小任务、[TG-PFT](https://arxiv.org/abs/2612.06336)洪图降尺度、[GaitDiffusion](https://arxiv.org/abs/2612.07329)是医疗步态生成；不把词 Transformer、LLM 或 diffusion 当准入证据。
