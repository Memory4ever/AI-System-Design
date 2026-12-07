# 2025-03-06 Daily 独立复核

复核者：主协调 Codex（该日报、发现记录与书稿非作者）。窗口仅为北京时间 2025-03-05。状态：首批准入校准通过，整日未签。

## 日期与公告原件

独立用 [CS 原榜 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20250305&to=20250305&output=json&filter=statuscode%3A200&fl=timestamp%2Coriginal)定位存档，实际取回[原榜 03-05 04:20:02Z](https://web.archive.org/web/20250305042002id_/https://arxiv.org/list/cs/new)；HTML 标记 Wednesday, 5 March 2025，536/536 New、64/64 Cross、385/385 Replacement。存档时刻仅用于定位，985 是这份原榜分区条目，不是已审数或候选分母。用当日主线主题和具名 revision 作查漏，不逐项关闭宽榜。不使用 Catchup。该发现已通知作者恢复直接公告入口。

独立读取下列五项的精确 v1 完整题摘、官方提交历史及精确 DOI JSON。按纽约尚为 EST 的[同期官方日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，各自提交为 03-04 UTC 日内且在 19:00 截止前，常规最早界 03-05 01:00Z。五个 DOI 均为 `arxiv.content` / `findable`，以下实际 `registered` 上界与最早界同属北京时间 03-05；这不声称实际发布时刻，也不抹去后来核到的更早载体。

| 原件 | 独立取得的 DOI registered UTC | 首批判断 |
| --- | --- | --- |
| [Q-Filters v1](https://arxiv.org/abs/2503.02812v1)，[登记](https://api.datacite.org/dois/10.48550/arXiv.2503.02812) | 2025-03-05 03:25:01 | 同意 2+2+3=7 的深入审阅。在 KV 选择依赖注意力权重时，常规 fused attention 不暴露完整注意力图；用固定投影作代理，改变缓存策略与执行接口的耦合。需核校准和数据迁移、驱逐质量及真实压缩成本；长文探针不能单独证明有效上下文或服务收益。 |
| [ChunkFlow v1](https://arxiv.org/abs/2503.02356v1)，[登记](https://api.datacite.org/dois/10.48550/arXiv.2503.02356) | 2025-03-05 03:13:54 | 同意 2+3+2=7 的深入审阅。把混长序列的执行粒度改为统一 chunk，仍要保真实序列依赖及反传状态；须核状态生命周期、峰值与 P/D 无关的训练流水线气泡、混长条件及匹配基线。后来的 PMLR/修订不代 v1。 |
| [SpecInF v1](https://arxiv.org/abs/2503.02550v1)，[登记](https://api.datacite.org/dois/10.48550/arXiv.2503.02550) | 2025-03-05 03:18:39 | 同意 2+2+2=6 标准审阅。机会来自训练步的可观测闲置而非名义 GPU 配额；预测与退出存在扰动成本。需分开在线尾延迟与离线吞吐、TGS 与 MPS 各自对照，验证训练产出而非接受摘要 guarantee；不是 speculative decoding。 |
| [CQ CNN v1](https://arxiv.org/abs/2503.02345v1)，[登记](https://api.datacite.org/dois/10.48550/arXiv.2503.02345) | 2025-03-05 03:13:38 | 维持范围排除，不评分。少数类扩散样本与量子/经典 CNN 的对照限定 3D MRI 分类；没有支持通用生成或基础模型系统设计的可比边界。 |
| [BdSLW401 v1](https://arxiv.org/abs/2503.02360v1)，[登记](https://api.datacite.org/dois/10.48550/arXiv.2503.02360) | 2025-03-05 03:13:59 | 维持范围排除，不评分。确有地标参照、轨迹量化及固定分箱反侧，但题摘支持的是词级手语识别的姿势/视角条件；不足以推跨通用语义/感知的表示机制选择。不是按数据集体裁排除。 |

## 第一批证据与 Books 复核

- **Q-Filters v1。** 独立核 [§3.1–3.2、§4/Table 1、附录 A](https://arxiv.org/html/2503.02812v1)：打分是经 SVD、按符号定向的逐层逐头投影；GQA 使用组均值。Theorem 3.3 的近似量是按假设取期望的未归一化分数，不是显式 softmax 权重或逐请求排名。表 1 的 4096/8 倍压缩下，平均 56.1 对 50.5 与 QA 37.6 对 42.8 可以同时成立。与 Ch45「压缩率不是常数」及现有 key-QR 历史视觉项比较，离线 query 方向与运行时 key-only 投影不是同一个策略。允许窄写这个设计，须保留模型/域校准、选集、实际分页和任务反退，不把逻辑 token 数换算成实占或服务加速；待实际写后复核。
- **ChunkFlow v1。** 独立核 [§4.2–4.3、§5 Figure 7、§6 Tables 3–6](https://arxiv.org/html/2503.02356v1)：跨块 K/V 与逆序 dKV 生存，单块 activation 保留量不是总 HBM；4.53 倍比较不是单项版本基准，部分 baseline 的重算策略有别，Fig.7 有约 15% 反侧。Ch38「分块、保存与重算怎样共同选择」已经同时描述跨块状态、重算与重排，可作已有覆盖。报告勿把调度结果当收敛或吞吐保证。
- **SpecInF v1。** 核 [§3.2–3.3 与 §5](https://arxiv.org/html/2503.02550v1)：峰值 HBM 与在线 batch-1 时长门是前置约束；2ms 提交计数缩短可见时间但不是物理空闲，Kernel Barrier 控制放行而非提供硬截止。TGS 离线与 MPS 在线分别作分母，不能跨配置合成收益。现有 Ch63「GPU Sharing 的语义不同」已把应用准入、放置与 runtime 共享区分，作者窄结论可保留为已有覆盖的局部实证。
- **KiVA v2，局部修正后可通过。** [v1 Appendix C](https://arxiv.org/html/2407.17773v1#A3) 已有 KiVA-adults（正文也说明 2,900 transformations）；不能列为 v2 新增。确认 [v2 Results 与 App. B](https://arxiv.org/html/2407.17773v2#A2) 对 GPT-o1、多/单图与黄金文字规则做更强干预。在 number/rotation/reflection 仍可能失败的事实可支撑 stage-specific eval，不推出模型学到了什么。保留 Replacement #694、与 v1 的精确差分及 Ch66 已有覆盖，作者须从增量表述中删去「新增 KiVA-adults」。
- **PASA v1。** 核 [§2.1–2.3、Theorem 2.1 与 Table 2](https://arxiv.org/html/2503.01873v1)：先在 key block 上移位才可影响 QK 写回范围，跨块须恢复相对行偏移；恢复前不能直接归并分母。若 `J` 是 `s×s` 全一矩阵，其常向量特征值为 `s`，故 `I-λJ` 的非奇异条件为 `λs ≠ 1`，与论文印刷的 `λ ≠ 1` 不同。随机、Qwen2-7B 和视频中间件数值测试不授任意范围或在线收益。Ch14「数值与实现边界」可以在 row maximum 条目后具体区分上游溢出和跨块守恒；只采机制/反例及原精度退路，不搬精度配方或背景倍率。待实际写后复核。

## 第二批证据复核

- **PD-VLA v1，实质边界待修。** [§III-C Eq.5–6](https://arxiv.org/html/2503.02310v1#S3.SS3) 从严格因果 greedy 目标出发，但明确说实现替换为双向 Attention，Eq.6 也标整段条件。前缀限定 Jacobi 迭代在固定观测/确定性 argmax 下确有三角依赖和逐步固定前缀；这不是未限定的双向更新不动点定理。没有精确执行 mask 或原 AR 逐 token 一致性证据，不把论文实现写成证明与原 greedy 等价，也暂不采用作者这个 Ch26 落点。Table III 控制组的 1.81／3.60／4.56 Hz 对应 chunk-only 相对原基线约 1.99 倍、组合约 2.52 倍、同 chunk 对照约 1.27 倍；原文段落的 2.51 倍不合表内分母。52.84/41.44 token/s 也是约 1.28 倍，不与控制频率混称。报告可保留比较与证据不一致，不因此删候选。
- **Reactive Diffusion Policy v1。** [§IV、Table V 与 Fig.10](https://arxiv.org/html/2503.02881v1) 确认慢 latent 与快反馈执行分责、只丢过期预测步、短 chunk 或时域集成的失败不同。不能从多任务/传感差异中抽出一个通用频率保证。现有 Ch26 接触反馈闭环已经明确两时间尺度和动作提交界，已有覆盖成立。
- **(How) Do Language Models Track State? v1。** [§4.2–5.3 与 App. B](https://arxiv.org/html/2503.02854v1) 支持 GPT-2/Pythia 的 S3/S5 局部干预和至少两类长度外推；确认 AA 与 PAA 是 probe+patching 的经验类型，长度外推看 state 和 parity 的不同截止，且存在 neither。Ch5 可用一个窄反例连接「可读出」与「何时因果参与」；不得从该受控任务推通用 LLM 算法或认为所列机制穷尽。
- **Feynman-Kac Correctors v1。** [§3–4、§5.1/Table 3](https://arxiv.org/html/2503.02819v1) 支持加权修正理想边缘的区别；SDXL 例子 8 提示、16 图/提示，重采样配置有更多轨迹且 CFG 强度 7.5 与 FKC 5.5 不同。作者 §5.1 指到 §5.2，但该精确正文的图像数字实际在 Table 3，不是 Table 1。记录比较条件、不采倍数及非图像应用，Ch24 已有覆盖成立。
- **LLM-Safety Evaluations Lack Robustness v1。** [§2、§4 与 §6](https://arxiv.org/html/2503.02574v1) 中样本不确定性、输出随机性与评判误差可分开采用。§2 先说 uniform prior 再列 Clopper–Pearson 分位数，报告应把后者限定为频率学区间，75/150 只是同分布假设例。Ch66 已有分账与校准覆盖，不转录攻击流程；窗前同核日期若原合同要求仍须具名判断。

## 第三批标准证据复核

- **CoServe v1。** [§4.2–4.5 与 §5.2/Fig.13](https://arxiv.org/html/2503.02354v1) 确认 model-level DAG、离线 profile 和独立专家池而非 token MoE；「CoServe Best」同时改变内存分区和 executor 数。NUMA 4.5–10.5 与 UMA 4.6–12 是不同平台及任务对照的吞吐，不给 LLM serving 批量、尾延迟或 SLO。作为仅报告的局部实例成立。
- **ONE RULER v1。** [§3–4/Fig.6](https://arxiv.org/html/2503.01996v1) 的 11→34 是按 Wikipedia 规模分组的 aggregate 准确率差，不是控制预训练数据的因果比较。题干语言、无答案、模型和可构造的上下文长度共同改变测试条件。作者日报的仅报告边界成立。
- **MultiAgentBench v1。** [§3.3、§4.2–4.3、Table 2](https://arxiv.org/html/2503.01935v1) 的里程碑检测不等于可靠环境状态；任务、拓扑、agent 能力和调用代价需分开。仅在 Werewolf 样例局部验证主观/自动计分，不授跨环境 judge 或图拓扑普遍优势。仅报告合理。
- **AGDebugger v1。** [§5.2 与 §6](https://arxiv.org/html/2503.02068v1) 明示恢复 checkpoint 只是接近原状态，例如只保 URL/viewport，不恢复远端应用或全部 JS。作者的「还原到旧页面」不必扩大成完整回滚，限定为重新定位旧 URL 与视口。14 人的诊断和转向研究没有验证生产事务补偿；仅报告合理。

## 已实际写入的 Books 后验复核

1. **Ch45 Q-Filters：通过。** 实读[当前落点](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#压缩率不是常数response-spectrum-决定风险下界)中 query visibility 段、标注 `SF-2025-ARXIV-2503-02812` 的新段与下一段风险限制。新段没有把选集等同 physical page release；离线校准与 key-only 在线提案的推导足以独立成立，同时保留已有 query-aware / FullKV 分支及 QA 反退。未核引擎兼容、代码或运行。
2. **Ch14 PASA：通过。** 实读[当前落点](../../../../../books/part-02-model/14-self-attention.md#数值与实现边界)中 row maximum 路径、新段和后续 tensor layout/fused kernel 限制。块内数值与跨块分母恢复明确分责；`1 - lambda*s` 的零点/近零放大解释真实，未照搬印刷错误。高精度原路径保留，未写质量、延迟或普遍稳定保证。
3. **Ch5 受控置换：通过。** 实读[当前落点](../../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从可读出到机制证据应逐级变强)中 probe 反例、clean/corrupt 对照、新状态跟踪段与后面的机制证据阶梯。长度失败和 patch 判别语义与 v1 §4.2–4.5 对读一致，保留 neither/未知机制，不从能读奇偶推出原任务必经之路，未外推语言模型通用算法。

## 第四批候选复核

- **DivPrune v1。** 缩到 [§3.2–3.3 Alg.1 和 §4.5 Table 2](https://arxiv.org/html/2503.02175v1)核贪心子集与全局 optimum 的区别，层前距离矩阵和 gather 仍要付。视频 499 条对照对未剪枝可省 Prefill，对某些剪枝 baseline 则多约 6–7% Prefill；不同基线不能拼倍率。认可仅报告。
- **PromptCoT v1。** [§2.1–2.3/§3.2–3.3/§4.1–4.2](https://arxiv.org/html/2503.02324v1) 明确概念、出题理由、问答解算和筛选分开。相同解题 teacher 不等题集生成成本相同；移除 rationale 与移除 rejection sampling 的相对结果只来自受测 1.5B short-CoT，不映射所有训练方案。认可仅报告；没有结果支撑全部「奥赛质量」或真正独立正确性。
- **Union of Experts v1。** 从[精确 PDF §III、§IV Fig.6](https://arxiv.org/pdf/2503.02495v1)分别核原矩阵重组和部分激活路由。后者不是原 dense 等价。单 A100 上固定实现、合成输入的 forward/backward 随长度仍二次且短于 1024 有反侧；不得写成引擎端到端或某完整公开旗舰模型的实测。认可局部仅报告。
- **LADM v1。** [§3–5、Table 3/9](https://arxiv.org/html/2503.02502v1)按域内选择、目标模型续训和 Long Attention Calculator 的训练预算分账。Llama2-7B 的 1B LADM 37.83 vs 1B random 34.67 成立；OL-3B 1B 的 SUM 低于 2B random，不能因均分全胜。另有 1B 与 5B calculator 成本改变和表现不同，不推项目节省总 tokens。认可仅报告。
- **AKI v1。** [§3.3 与 §4.2/§6.2](https://arxiv.org/html/2503.02597v1)证实给定的图文输入有附加可见边、输出仍因果，现有缓存归属推断合理。须在报告加原作者反例：caption 预训练若混用同一掩码，先前目标文本可经视觉 token 间接读未来文本；区分已有用户文本条件和被监督生成目标。不能只核一层直接 mask 就签无泄漏。暂不核准书稿写入，先定位 Ch23 与 Ch14 已有命题，指出具体差额才能提追加采用；原文方法和边界可先留日报。
- **Rewarding Doubt v1。** [§3–5 Tables 1–4](https://arxiv.org/html/2503.02623v1)分开报告输出 confidence 和正确与否；表 3 中 CommonsenseQA 的 ECE 反侧与 AUROC 提升同时存在，不能把排序说成校准概率或临场判断。认可仅报告。

## 第五批候选复核

- **Multidimensional Reasoning Consistency v1。** [Table 3 / §5.3 Fig.5](https://arxiv.org/html/2503.02670v1) 的 19 条合并路径与 Fig.5 的等路径数实验是不同对照。后者以 8 种语言和固定采样设置比较；Llama-3.1 通常不及 English self-consistency，Qwen-2.5 方向可相反。认可把结论限定于相关数学题，等路径数不授等 token/时延，留日报。
- **AlignDistil v1。** [§3–4、§5 Table 1、§6](https://arxiv.org/html/2503.02832v1) 在 token 奖励的 KL 正则设定中构造教师；reverse DPO 与自适应外推是额外选择，非解析式保证。Qwen2 与 Qwen2.5 的 on/off-policy 排序随 benchmark 改变；额外训练和两个教师的消费不由较少 step 消失，留日报。
- **Mask-DPO v1。** [§2.2、§3.2 Tables 1–2](https://arxiv.org/html/2503.02846v1) 区分句级标签控制哪些 token 参与损失，与 by-response 标签或外部 judge 整体分数。Table 2 是同框架的 mask 比较；共用 ANAH-v2 与单独 FactScore、域外 Biography 需分列。表 2 的事实数和百分比不能互代，不授“没有奖励作弊”。留作具体例。
- **UPFT v1。** [§3/§4.2–4.3](https://arxiv.org/html/2503.02875v1) 仅截取每道题自生成样本的训练前缀，128 token 是 DeepSeek-R1-Distill-Qwen-7B 的实验选择，不是标题里的统一长度；用生成/训练 token 与质量各自比较，不推对策略的完整保持或服务收益。认可仅报告。
- **Self-taught lookahead v1。** [§3、§4 Table 2](https://arxiv.org/html/2503.02878v1) 的自改进依赖可读取、可分支的环境状态，部分 MCTS 只报 mini 50 而非 full 500，不能直接取同一列作强对照。方法不是免搜索成本、奖励 oracle 或部署权限；认可只留有限状态估计与选择实例。
- **Reward Margins v1。** [Eq.11、§4.1 top-40%、§5.2 Table 1](https://arxiv.org/html/2503.01864v1)：目标 RM 差额的绝对值减当前隐式差额的绝对值，不能用于鉴定偏好标签的正确方向。SimPO 约 24k 同规模选择与后面 EVA 10k 不是同实验；GPT-4 赞同也不是人工验真。认可暂将其留日报和克制的偏好样本筛选比较。

## 第六批常规与修订复核

- **AutoHete v1，需修正性能条件。** [§3.3 和 §4.2 Fig.3](https://arxiv.org/html/2503.01890v1) 的两就绪队列与 CUDA Events 保等待语义，优先权属于下轮先消费且已就绪的层。1.16× 平均是 **单 GPU**，4 GPU 实验另报 1.21×；作者行文不应把两者混成一个消融。2B/4B 的小收益在单 GPU 讨论内。保两对照及局部仅报告结论。
- **Attend or Perish v1。** [§4–5 Tables 2–3](https://arxiv.org/html/2503.01909v1) 用 attention rollout 对已知参考 token 计分。FFML 在错误实例中可有更高得分（Table 3），与 String Reversal 方向相反；这是诊断相关，未证明忽略或关注本身导致所有错误。认可仅报告。
- **WMNav v1，需修正观测边界。** [§III-C/IV-D Table II](https://arxiv.org/html/2503.02247v1) 的 PredictVLM 输入是**已经采集的六方向 RGB-D 全景**，推测的是全景所指方向未被直接证实的目标区域，不是对完全没观察方向估值。深度/位姿投影和 min 合并是地图维护而非 learned transition。Table II 的二阶段动作提案提高 SR 但 SPL 34.7→33.3；分项报告，认可局部仅报告。
- **MPO v1。** [§3.1–3.3, §5 Table 3](https://arxiv.org/html/2503.02682v1) 是 GPT-4o 归纳且人工核 seed plan、环境多次 rollouts 排序、DPO 优化 meta planner，非在线每步重训执行 agent。Qwen2.5-7B 的 SFT plan 在两域可降低，比单纯「计划有用」更窄；需要计执行成本与任务人口。认可仅报告。
- **MuCR v3，需修正增量。** [v2 Table 3](https://arxiv.org/html/2408.08105v2) 已有拼图/分图输入比较，不能说 v3 首加视觉呈现对照。按 [v3 §5 Tables 2–4](https://arxiv.org/html/2408.08105v3)只采文字提示/跨模态设置、dense captions 和细粒度反侧的新增结果；例如 VcCoT 的解释指标 83.00 低于同表 MMCoT 86.50。仍不把合成视觉重建当真实因果，Ch66 已有覆盖成立。
- **On Memorization v2。** [v1 §3.1](https://arxiv.org/html/2410.23123v1) 已有 K&K 六种扰动及 11 个模型；[v2 §3.1/App. E.1 Table 3](https://arxiv.org/html/2410.23123v2)扩大至 17，新增 o1 条件与 self-consistency 测试。40 次采样能提升 2 人题（0.63→0.74）但难题近零；非「所有推理都记忆」或预训练污染的证据，已有 Ch66 解释支持。
- **Randomly Sampled Language Reasoning v4。** 精确 [v3](https://arxiv.org/html/2501.02825v3) 未有 [v4 App. C Fig.5](https://arxiv.org/html/2501.02825v4#A3)的 28/30 难度切片。新条件报告各诊断方法选定 prompt 的 best，且只保至少 100 个 DFA 的模型；同 n-gram 类别不证明机制相同。仅报告。
- **VOILA v2。** 对读 [v1 含 51%/35% 的原结论](https://arxiv.org/html/2503.00043v1#S6)与 [v2 §5.1 及修正结论](https://arxiv.org/html/2503.00043v2#S6)。两版本实验 §5.1 已分出 LLaMa／GPT-4o 及约 58%／40%，此次是结论纠错，非新 benchmark；不用来泛化人机差距。仅报告。

## 第七批标准证据及具名排除复核

- **Nonasymptotic Generalization Theory v1。** [§V、IX–X，尤其式 79 后的偏差–方差讨论](https://arxiv.org/html/2503.02129v1)给的是正则化估计器的风险上界，随宽度改变时可选宽度相关与宽度无关的不同界；作者明确区分其形状和实际总体风险。ReLU/MSE 下界约束不同，不能推广成 Transformer 规模规律。认可只留日报，不替换 Books 泛化因果解释。
- **World Models for Anomaly Detection v1。** [§IV-B/C、§V-A/B](https://arxiv.org/html/2503.02552v1) 的同动作预测与实际观测偏差是域内部署诊断；LunarLander 图中用 16 步平均是可视化示例，不能当即时识别率。逐变量监控补全局平均可能淹没局部异常的反例，仍不能解释其原因、实际危害或可靠性。认可只留监测设计案例。
- **DSearch v1。** [§4–6、表 1 图 4–5 的图像部分](https://arxiv.org/html/2503.02039v1) 将推断期分支扩展和定时剪枝用于比选候选；固定生成计算预算与端到端时延不同，重采样变体可牺牲多样性，比较依赖奖励代理。认可图像部分仅报告，不当作目标分布校正或统一加速。
- **CUGA 与 Audio-Reasoner。** 抽查 Agent 运行与多模态数据两类边界。[CUGA §3–4](https://arxiv.org/html/2503.01861v1) 的 dashboard、轨迹工具和多次工程调整同在，未隔离新增执行约束；不能因有回放链接就写成新的执行语义。[Audio-Reasoner §3–4](https://arxiv.org/html/2503.02318v1) 用多种标注、合成 QA 与架构配置；跨模型和输入对照不能归因为新增 CoT。认可排除，不否定各自实证。
- **LTL Verification。** 定点核 [§2、§3.2 和 App.A](https://arxiv.org/html/2503.02512v1)：环境变量可取实数，不应笼统写成有限状态；有界检查和证明无界性质各有适用条件，BPT 是过近似，通用情形不可判定。排除理由是形式化环境、行为约束与可用模型接口未证明能外推到开放 LLM Agent，不是否定其形式验证贡献。请作者在来源记录落下此修正。

## 第八批与整日终验意见

- **ReSo v1。** [§3.2–3.4、§5 Fig.5](https://arxiv.org/html/2503.02390v1) 确认 DAG 分解训练、训练时评多个候选并更新 profile、测试时按 profile 选代理分开；权重不随每次测试更新。Fig.5(c) 裁判反侧属于 SciBench-MAS，不能移到 Math-MAS 或任意开放 Agent；同一家系得到更高代理分是局部观察。选择受任务分解和 judge 偏差影响，认可约束后的仅报告。
- **Epic50k v1。** [§3.2、§4.1、§4.5 Tables 1–3](https://arxiv.org/html/2503.02382v1) 核相对基线的续答正确率是过程贡献代理，错误步也可被后续纠正。Table 2 与 §4.5 的 800 样本口径分别写错误步骤和不正确解答，不能默认为 800 道独立题；同组 42.52M→27.30M token 差额混合自适应采样和起点，平均约 10 步下已验证位置只略减。Bo128 生成者条件与 PROCESSBENCH 不同。认可约束后的仅报告。
- **DeLTa v1。** [精确 PDF §3–4/Table 1](https://arxiv.org/pdf/2503.02343v1)里的 virtual layer 是对多层已有 logits 做回归、在末层保留集上重排，不实际多跑 Transformer 层。Qwen2.5-7B 在三个具体任务与 filter-only 持平，Llama-3.1 的 GSM8K 提升不能替其它模型或推理成本；接受仅报告。

**日期与覆盖。** 原榜首尾和新稿、交叉、替换三段核对见首节；本批三项分别是 New #303、#296、#278，不由提交日归窗。本日已核 OpenAI Research 官方存档实际日期相邻（03-10→02-27），[DeepMind 页 3](https://deepmind.google/research/publications/page/3/)的 KiVA 由 arXiv 精确 v2 合并，[Google 月博客](https://research.google/blog/2025/03/)的 03-06 与 03-04 相邻，[Kimi 官方博客](https://platform.kimi.com/blog)的 04-07 和 03-03 跨窗；独立读取 [Seed 同期官方网站快照](https://web.archive.org/web/20250427134132id_/https://seed.bytedance.com/en/research) 的 Seedream 与 Babel Tower 内嵌日期。官方研究、技术目录和限定主题的副入口不等普查；Z.ai、ERNIE、Meta/FAIR 独立历史详情若未恢复应保留为明确限制。未读周源；混元按用户停查，不能从未访问得零命中。

**排除与修订抽查。** LTL 实值环境和有界/无界条件已在实稿纠正；[SelF-Rocket v2 §§4–5](https://arxiv.org/html/2409.01115v2) 的 “incorrect evaluation” 修订仍为专门时间序列分类，不转为基础模型 kernel 证据；[Four Principles §3.4](https://arxiv.org/html/2503.02143v1#S3.SS4)提出输出分区但未给可判定的跨分区物理保证，维持不采用。另核上文 CQ CNN、BdSLW401、CUGA、Audio-Reasoner、LTL 五项分层样本和本日具名反证/修订处置（不代表对其它宽榜题名逐一复核）。[VQ-LLM 的会议原件](https://hpca-conf.org/2025/main-program/)是当地日程，不证印刷版实际开放；FoX 的会议作者身份确定但首稿公开证据不可取，不追挑战；StripedHyena 2 架构同核有更早机构证据，[通用训练仓库](https://github.com/Zymrael/savanna)当前文件不证历史公开时点，分别隔离，不借给正面命题。LLM-Safety 的当前同名会务材料并非已核的窗前同核公开，以当日精确原榜 v1 和独立证据为准，不采用后版内容。

**结论：通过实际核查范围。** 40 项均已接受独立证据与 Books 判断复核（含五项实质修订或纠错）；三处实际 Books 改动已通过写后复核。日报作者需同步末批条件和来源限制到终稿，在 §5 明确保留项不用于正面证据、Books 或无遗漏断言，并运行 V3 校验后再标完成。本回执不以外部保留项支撑任何覆盖或技术结论。
