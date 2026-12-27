# 2023-09-01 Daily：作者证据审阅

窗口仅为 2023-08-31 BJT。非作者首批校准确认三项 v1 准入，亦确认 SAM-Med2D 和 CorrEmbed 两个样本的范围/贡献排除。这里记录作者审阅，不是 §6 独立证据回执。

## LM-Infinite v1：深入，3 + 2 + 2 = 7

[v1 §3–5、Fig. 2–4、Table 1–2、Appendix D](https://arxiv.org/html/2308.16137v1)。分开三个量：可读 token 身份、参与 softmax 的数量、位置打分所用相对距离。固定保留首段和近窗，丢掉视域之外位置的直接读取；近窗保留原相对距离，仅对超界、位于首段且不和近窗重叠的配对使用距离上限。两段 logit 一起归一；因此不是逐段 softmax 后拼 output。论文给定 RoPE 通过两段构造实现、ALiBi 通过 bias 实现；不能外推绝对位置方案或反称 RoPE 变换本身提高完整历史召回。它改变了训练长度内模型是否一定要重训才能在更长输入稳定生成的设计选择，范围跨位置/注意力与执行，长期保留的是语义与成本分账，不是固定数值。

证据：LLaMA/Llama 2、GPT-J 与 MPT 原模型/外推方案，在 ArXiv/OpenWebText2 分测困惑度和按位置的 BLEU/ROUGE；模型家族和位置的走势不同，MPT-7B-Storywriter 也有不同训练史，不能把并列结果读成配平的优化证据。Fig. 4 是合成 passkey，较 vanilla 更慢退化，仍有漏取；作者明确区分多层理论可达与实际信息保持。Appendix D 的计时是 Llama-2-7B、100 条 32k ArXiv 序列及单 A100 80GB，长 decode 用 ZeRO-3 并改计算代码以免 OOM；对外部整个服务而言并发、SLO 和推理精度等未完整披露，本报告不用摘要倍率作生产结论。没有复现、没有证明语义保真，也未把理论前提外推到所有位置实现。

**Books 差额建议（未写）：** `MODEL-LONG-CONTEXT` [Ch22 的位置有效性](../../../../../books/part-02-model/22-long-context.md#共同前提先验证目标距离上的位置有效性)已用“保同一读取集合、分组远端坐标”解释 logit 竞争；[固定前缀与近期状态](../../../../../books/part-02-model/22-long-context.md#immutable-task-prefix-与-recent-reasoning-state-可以分治)已有“保固定 prefix，继续绝对位置，训练匹配可见性”。具体缺一个不同的 no-retrain 例子：同时动访问集合与远端位置坐标，明确近窗、不重叠首段的不同规则及同一归一，保留 passkey 退化和需要精确旧事实时回完整上下文/可信原文检索。宜一句交叉引用加短例子，放在 Ch22 位置有效性与固定访问图之间；待独立证据复核和 ownership。

## BSDetector v1：标准，2 + 2 + 2 = 6

[v1 PDF §3.1–3.3、§4–5、Tables 1–4](https://arxiv.org/pdf/2308.16175v1)。固定原问题的一次低温参考回答；额外用改写提示采样若干候选，量化其与参考答的一致性（可混合 exact-match 与双向 NLI 的非矛盾分），再与离散多问自评加权。默认实验五份高温样本、两条自评问题，后续重排可复用一致性对照样本，但仍对新候选自评；这是生成负载，不把输出数硬写成 HTTP 调用数。没有 logits 也可以得到相对排序，但同样能稳定同错、NLI 可能跨域失灵、分数不是校准后的概率。

同任务和模型条件下，Table 1 的四个 QA 任务、两款 API 模型对照支持较好的正误排序（TriviaQA 的开放答案另有人核）。不要采 §5.3.1 “每数据集增加样本都更好”的文字泛化：Table 2a 的 TriviaQA 从 0.817 到 0.814，其他任务上升；Table 3 的 CSQA 上 Jaccard 0.857 高于综合方案 0.769。Table 4 是准确率，比较多候选重排和单次回答，生成预算不同，不能将收益纯归置信融合或称净成本下降。API 实体的硬件/推理精度、batch、端到端延迟和 SLO 为 Not Disclosed；离线 QA 不能直接证明线上门限有效。未运行 API 或代码复现。

**Books 初判：已有覆盖。** `PLATFORM-EVALUATION-SYSTEM` [Ch66 指标解释](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任)已把 AUROC 的正确性排序与概率校准及门限分开；[置信读出比较](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#正确性-sensor-的特征不是独立真值)已要求自评提示敏感性、多样本协议/费用、任务验证及独立标签。该 v1 增加组合实例和反例，不改这些长期规则。

## Hodel / West 类比反证 v1：纠错定点深入，3 + 1 + 2 = 6

[原主张](https://arxiv.org/abs/2212.09196) 涵盖多类类比，含矩阵任务；[反证 v1 Fig. 1–2 与 Study/Discussion](https://arxiv.org/html/2308.16118v1)只重检字母串 “zero generalization” 子任务。对照把字母在 alphabet 中的间距增大，并另改符号次序；有仅增间距、加字母表提示和合成表条件。复用原作者评测代码路径，每变换 50 例，text-davinci-003、temperature 0、max length 20；作者按单一规范答案打分，未重新做同设置的人类比较。

多个需生成/修正字符的变换在合成表上近零（<0.1），但删冗余和排序仍接近原报告；原表只改间距的若干类也下跌，带表提示的对照未消除主要现象。这个对照打断“原题成绩高即可推出普遍的零样本规则”推论；不能直接从失败归因训练记忆、原题污染或某一内部电路，也不反驳原文中没重测的任务。两种分布变化、提示/目标格式及可能的相对难度分开陈述；未核后来 v2 中新增内容、不复现 API。

**Books 初判：已有覆盖。** `WORLDVIEW-LLM-INTELLIGENCE` [Ch8 从局部到组合外推](../../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#从局部成功到更长组合还需要外推检验)已分开环境迁移与组合长度，并保留训练接触和非唯一机制归因；[held-out 对照设计](../../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#可表达的估计程序还要能被训练选中)已分重命名与生成过程变化。历史个例作为日报反证，不需要新增规则。

## RAFT v3：重要修订，深入，不重复评分

同期 CV Replace #120 对应 arXiv 08-30 提交的 v3，属于 BJT 08-31 公告；旧版与本窗 v3 的 [作者 PDF v2](https://arxiv.org/pdf/2304.06767v2) 和 [v3](https://arxiv.org/pdf/2304.06767v3) 实取且核首面版印。v2（[原件](https://arxiv.org/pdf/2304.06767v2)，26 页，SHA-256 `3a91860408f838129526a7ef7ce543297882c2631763d1ed4ef92c8ad7b51332`）的 pp. 5–6 原选样按 reward，p.9 的 reference KL 在 PPO 描述。v3（[原件](https://arxiv.org/pdf/2304.06767v3)，25 页，SHA-256 `a3ca24ac71a22437f7924e1227c36d041da0dba4f6fda294665a98966c30fa9f`）pp.4–5 改成可在选样阶段按 Eq.5 从原奖励扣样本的 current/reference log 比，随后按排序选训练监督；不把此项误写成 SFT 反传中的联合 KL loss，不说已求得全分布最优。Eq.3 的加号与 Eq.4 对正 KL 的记法、Eq.5 的减法有符号歧义；只按选样规则和实际对照解释。

Table 6/Fig.3 的 LLaMA-7B-SFT 同起点、HH-RLHF、固定 RAFT K=8 与其列明的参数下，增大 KL 系数使相对起点漂移较小，但 reward 随该组系数下降；各 RAFT 运行点的 PPL 也不优于原 SFT，不能从 reward 宣称质量全面提升。两边附加 forward、排序与造数都要计入，解耦允许不同时驻留但不等零成本；作者环境是 8×A40 48GB、bf16 的训练实验，不认证通用显存/收敛或部署胜过 PPO。

**Books 初判：暂缓。** `TRAIN-RLHF` [Ch31 参考分布段](../../../../../books/part-04-training-system/31-rlhf.md#目标扩展奖励对象参考分布与多样性)已有正则目标与可达前沿，但“参考模型在哪个执行阶段付费”可用此例讲清：选择监督数据时读参考分布，与反传时约束策略，是不同的位置和费用。只需一个短对照放在现有参考目标附近，并带符号、收益反侧及保留原排序/PPO 的边界；先交协调者复核和决定 ownership，不写书。

## TAPIR v2：重要修订，深入，不重复评分

同期 CV Replace #98 与 v2 提交记录匹配。[作者 PDF v1](https://arxiv.org/pdf/2306.08637v1)（[原件](https://arxiv.org/pdf/2306.08637v1)，16 页，SHA-256 `f28cb0969f59b6566610b89feca5aede848cdcf5eac964d17b1564bf6c2e2299`）讲跟踪框架、对照及附件；没有动画生成段。[v2 PDF](https://arxiv.org/pdf/2306.08637v2)（[原件](https://arxiv.org/pdf/2306.08637v2)，19 页，SHA-256 `cf636fc400e06f39e9987e78e100bb6ac0e6d2e72817b04309ad9b948e882569`）版印 08-30，§7/Fig.5（PDF p.10）新增静图动画，相关附录 pp.17–19 给出独立两个训练任务：先从视频用 TAPIR 制轨迹监督；轨迹模型从初帧提议稠密序列，像素模型用初帧与轨迹生成；测试没有未来轨迹真值。修订新增的是可把跟踪监督变成离线数据、让采样运动与像素代价分账的路径，不重报旧版点跟踪贡献。

作者 Fig.5 是选定样例，明确难以从静态图判断运动；未给物理动作真值或可靠干预评价，不把人看起来合理当真实世界预测、三维约束或机器人控制证据。另有生成器双训练、轨迹/像素采样和跟踪伪标签误差。只采修订的机制、训练/消费分工及反侧，未全审原有跟踪结果或复现。

**Books 初判：已有覆盖。** `MULTIMODAL-WORLD-MODELS` [Ch25](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) 现有点轨迹段明确写渲染器和控制器可消费同份预测，但视觉合理不能认证真实闭环；已有按轨迹与像素分别验收的稳定分工。此早期证据留日报作例，不新加等价规则。

## Hanayo v1：标准，2 + 2 + 2 = 6

[v1 §3–5，Fig. 5–10](https://arxiv.org/html/2308.15762v1)：把一份逻辑参数放到非连续子段，让微批沿设备以交替方向执行多个 wave；动作列表分离排程与执行，运行时有预取及异步通信。增波数可把部分空洞切细，却增加跨段通信。理论单调例子忽略通信并假设 backward 约为 forward 的两倍，不能直接作为选波数准则。比较中的 Chimera 是同一套参数的 Chimera-wave，不是拿未优化的双副本 Chimera 作唯一个对照。作者在 GPT/BERT 训练与几类 GPU 拓扑上测过峰值和吞吐，分别调 PP/DP/波数；连接弱的 TACC 中最优波数较小，强互联也有高波数反退。Fig. 8 的 32 GPU 峰值检查与 Fig. 9 正文各 8 GPU 的四个环境比较分开，不宣称跨集群共用 32 GPU、所有拓扑单调、time-to-quality 或服务性能。不采摘要最大倍率；实现和复现未另验。

**Books 初判：已有覆盖。** `TRAIN-PIPELINE-PARALLEL` [Ch38 Virtual Stages](../../../../../books/part-04-training-system/38-pipeline-parallel.md#interleaving-为什么引入-virtual-stages)已用一设备多子段解释 bubble 与 P2P、激活队列交换；[排程合法性](../../../../../books/part-04-training-system/38-pipeline-parallel.md#schedule-abstraction-要先证明依赖合法再比较-bubble)已把排程表达和执行成本分开。

## FPTQ v1：标准，2 + 1 + 2 = 5

[v1 §3–4，Tables 2–6](https://arxiv.org/html/2308.15987v1)：部署想装载 4-bit 权重、使用 INT8 矩阵路径；论文把不同层的激活幅度分别交给静态、动态或离线均衡处理，并用 groupwise 权重量化处理重尾。所谓对数用于生成离线通道尺度，不是把在线每个激活非线性求对数；一侧除尺度、另一侧乘尺度保持未量化的线性乘积，可融合指定前置 LayerNorm。校准用 512 条 Pile；另有随机 token 对照，不能据此说校准人口在别的任务上无关。BLOOM、LLaMA、Llama 2 上任务质量对照支持部分模型/任务的 W4A8 可行性；Table 4 的 LLaMA-7B/13B MMLU 反退，LLM-QAT 对照只报两个模型及列明任务，不把不同量化方案归为同一预算。理论 I/O 与 INT8 路径是工程动机，没用该质量表证明 kernel、TTFT/TPOT、硬件或服务收益。

**Books 初判：已有覆盖。** `INFER-TENSORRT-LLM` [Ch49 的量化与加速](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速)与[从表示压缩到可执行路径](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#从表示压缩到可执行路径)已要求分开格式、尺度与真实执行，保留精度与成本的双门。

## Peering Through Preferences v1：深入，3 + 2 + 2 = 7

[v1 PDF §3–5、Tables 3–4、Fig.3](https://arxiv.org/pdf/2308.15812v1)：绝对评分转成相对符号，和直接成对排序并不等价；不一致包含“一个协议判相等、另一个判出胜负”，不是约六成全部相反。42K AI 比较，500 组人类比较、每组 4 名工人，混合不了统一投票人口。用两种标注训练 Alpaca-7B 的 LoRA reward model；同一个 Alpaca-7B 的 SFT 源生成 64 个候选，选择时才替换 reward model。不是直接比较两款 PPO/RL policy。最终比较 553 条未见指令，用 DaVinci-003 作固定参考，切换 ratings/rankings 和人工/AI judge；在作者的人类对照中，相对 SFT 的增量排名随测量协议翻转，绝对评分侧的差距很小，也不是普遍显著差异或哪个协议更“正确”。候选池、reward 的训练目标和 judge 量尺同向匹配可能共同解释，不从该版定位唯一因果。两路 BoN 共享候选规模，但与随机单答参考的调用成本不同；未宣称生产胜率、净效用或跨用户偏好真值。

**Books 初判：暂缓。** `TRAIN-RLHF` [Ch31 偏好数据](../../../../../books/part-04-training-system/31-rlhf.md#preference-data-的难点不只是数量)有 ties、rater／rubric 和比较身份；这里可补具体发布检验：同一候选池与固定参考下交叉报告“标注协议 × 评测协议”，有并列/翻转时保留两轴，不批准单榜总序。与 Ch66 评估统计交接，不复制规则；待协调者判断是否需要增补。

## RoboTAP v1：深入，3 + 2 + 2 = 7

[v1 §III–IV、Tables III–V、App. C](https://arxiv.org/html/2308.15975v1)，与 DeepMind 同日条目去重。离线从少量示范找可复用的运动表示；线上不是让控制器消费离线算法已见未来帧的最终轨迹，而是把细化网络的时域卷积改为因果版本，缓存各相关层的输入历史并随步更新，再以当前点和目标点的误差赋给独立视觉伺服器。这里有两个可分的责任：每步可观察状态的因果/延迟契约，以及把该状态变成动作的控制误差。无需示范动作日志不等于没有示范与视觉对齐成本。

离线/因果版本比较限作者 TAP-Vid/RoboTAP 点跟踪人口和指定训练设置；9 项真实任务是描述性观察并非统一成功率基准，遮挡、堆叠误差、精细定位失败明确存在。没有泛化任意目标、人类示范跨平台免适配或物理动作安全证明。**Books 初判暂缓**：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)已有闭环反馈和观察／动作的权限边界；可以一个短例补“离线 tracker → 重训练的因果版与逐层历史 → visual servo”，把 future-frame 禁用与动作可信分开，不另改 Ch25。是否需要落稿交协调者。

## GREC v1：标准，2 + 1 + 2 = 5

[v1 §2–3.2、Tables 2–3](https://arxiv.org/html/2308.16182v1)。[早先 GRES](https://arxiv.org/abs/2306.00968v1)已用 gRefCOCO 定义零/一/多目标 segmentation，故本窗仅保新加的**框集合**验收。按 IoU 阈值匹配实例框，漏框、冗余框及错误非空都进入样本级是否全对；同时单独算无目标样本。作者对 MDETR 改规则，同一候选框使用固定 top-k 在无目标必定失败、也不能任意基数匹配，改阈值才可输出空集合但对阈值敏感；阈值结果和各检测器适配不代表所有 grounding 无误。Table 3 的 UNINEXT 另排除测试支图像；不混同旧预训练人口。空输出能在 N-acc 单独拿高分，所以必须同时验有目标样本；该点为本报告推断。**Books 初判仅报告**：数据与机制主旨已有先例，确版增加的是框集合测量的受限实例，不能作为通用 grounding 或拒答策略。

## MMVP v1：标准，2 + 1 + 2 = 5

[v1 §3.2–3.4 和 §4、Tables 2/3/6](https://arxiv.org/html/2308.16154v1)。不可约成一步光流：patch 相似性矩阵允许一处影响多处，运动头只看历史矩阵，直接预测从最后已观测帧到每一未来帧的矩阵，而外观头沿这些预测关系合成历史特征。这给“直接远期映射”与“逐帧传递误差”的可比较选择。UCF Sports 的局部合成/过滤消融与 KTH 给 10 帧、预测 20/40 帧的协议分开，比较子集存在自建拆分与不同模型尺寸；PSNR/SSIM/LPIPS 不等外观恒真、可控运动、实时或物理状态。**Books 初判已有覆盖**：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)已将运动/渲染及独立轨迹和结果验收分开，不重复列实现细节。

## MerA v1：标准，2 + 1 + 2 = 5

[v1 §2–4、Tables 1–3](https://arxiv.org/html/2308.15982v1)。多个预训练 adapter 的相同位置不保证同一计算角色；作者用按权重或激活的最优传输对齐后合并为目标 adapter 的初始化，再做目标少样本微调。与部署保留组合层的 AdapterFusion 不同，但不是不训练，也不是通用把 LoRA delta 合并到基座。BERT/RoBERTa 的 GLUE 对照、同轨 MRPC/MNLI 和跨轨减益支持来源与目标相关性要核；最好单 adapter 也可能赢融合，模型/任务/选参有限，不能外推现代 LLM 或生产成本。**Books 初判仅报告**：这个受限 adapter 固定人口验证不改变通用 PEFT 默认。

## Can transformers learn the greatest common divisor? v1：标准，2 + 1 + 2 = 5

[v1 PDF §2、§4–6、Tables 7–9 与 Discussion](https://arxiv.org/pdf/2308.15594v1)。算法目标不变，改输入进制、操作数采样分布和 GCD 结果采样分布；不能把三者记成同一“造更平衡数据”。对自然测试分布和按 GCD 分层的测试分开，普通均匀操作数与小进制使可正确的值高度依赖基数因子；适当重分布让更多非因子值可学，但最均匀标签反而破坏原确定预测模式。表中部分是 best-of-3 且训练长短不全配平，输出的筛法规律不等机理追踪发现了唯一 Euclid 程序。**Books 初判已有覆盖**：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8 组合外推](../../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#从局部成功到更长组合还需要外推检验)已有进制、生成器、目标与罕见任务切片分别验收的举例。

## AskIt v1：标准，2 + 2 + 2 = 6

[v1 PDF 接口及语义、§4、Tables 5–6](https://arxiv.org/pdf/2308.15645v1)：调用表面有同一类型化模板，系统可在每次调模型和预生成程序再运行之间切换；前者有远程推理成本，后者把成本前置到生成、验证/失败重试，只有已验可复用任务才能摊销。GPT-4/GSM8K 测试的 1,319 道题、TypeScript/Python 结果将运行时间与编译/验证时间分列，所报巨大倍率比较已成功生成程序的执行时间和模型延迟而非常规端到端请求。语法/类型/基准测试成功不证明语义通用或生成代码可直接信任；独立验证与受限权限仍另计。**Books 初判仅报告**：这一特定 DSL 的性能结论只可用作编译式复用案例，不直接改变既有工具执行契约；不运行仓库代码或示例。

## Qwen-VL-Chat-Int4：发布约束深入，2 + 2 + 1 = 5

见[来源确版对照](INSTITUTIONS.md#qwen-vl-08-31-发布与版本边界)及[末个当窗模型卡本地原件](raw/qwen-vl-int4-fixed-model-card.md)。作者量化分支改变了部署可选格式，并披露单 A100-SXM4-80G、PyTorch 2.0.1/CUDA 11.4、BF16 与 Int4 两组测试、图像条件与 GPT-4 judge 的 TouchStone 对照；不是不同任务、并发和服务协议的普适证明。模型卡的短输出长度将 1792 注作 2048−258，但相减是 1790，不能替它补实测运行长度。未执行脚本，不采用速度或显存数字为运行证据。

固定树缺视觉依赖是一条原始正面兼容性证据，而不是单凭模型未能访问推定不能用；补件在后窗，只限该 artifact 的同包加载路径。基础/Chat 的 RoPE 准备与 tokenizer 兼容变更保在同一家族，未证安全默认值变更是该 commit 引入。**Books 初判仅报告**：固定版本的可装配性、依赖和权重分别签收；不因该历史例给书稿新增通用量化效果。

## DINOv2：发布约束深入，2 + 2 + 1 = 5

[官方技术发布](https://ai.meta.com/blog/dinov2-facet-computer-vision-fairness-evaluation/)与 [81b2b64 确版补丁](raw/dinov2-license-81b2b64.patch)支持发布的代码及模型许可从 CC-BY-NC 变为 Apache-2.0，作者同时用已有 backbone 发布分割/深度的模型及实现。相对仅研究预览，这确实改变可选择的发布资产及使用限制；不把新头或许可证当新 backbone、预训练方法或性能对照。FACET 数据用途由另一份条款描述，不因同一博客获相同许可。**Books 初判仅报告**：是指定 artifact 类型和版本的使用约束，不改变现有的多模态表示机制。

## FACET：当窗技术发布，标准，2 + 2 + 2 = 6

[Meta 当窗博客](https://ai.meta.com/blog/dinov2-facet-computer-vision-fairness-evaluation/)的 FACET 设计及 DINOv2 比较段；[FAIR 官方摘要](https://ai.meta.com/research/publications/facet-fairness-in-computer-vision-evaluation-benchmark/)只补身份与任务。不是因公布更大数据集而准入：聚合视觉任务指标会遮住类别和相交标注组，作者的冻结视觉 backbone 对照显示模型在不同属性的差距排序不同、单职业类也可能偏离平均，改变是否足用一张视觉榜来签发。这里只用当窗技术发布的例证，不倒收后窗 2309.00035 PDF 的新增表格。标签是人工所感知属性而非自我身份，且更多切片需分账样本支撑；DINOv2/SEERv2/OpenCLIP 训练来源和架构并未配平，不能因冻结就把差异归某一训练数据因子，也不推所有视觉任务/人群。**Books 初判已有覆盖**：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#平均值切片与不确定性)已有聚合、子群样本/不确定性分别验收的论点；该组冻结视觉 case 保在日报。

## Learning to Navigate from Scratch using World Models and Curiosity v1：标准，2 + 1 + 2 = 5

[v1 PDF](https://arxiv.org/pdf/2308.15852v1)（[本地原件](raw/arxiv-2308.15852v1.pdf)版印确为 v1），只核 pp.3–5 的设置、Fig.1–4 与失败观察。内在奖励将观察到新状态时对状态预测的信息改变当作探索信号；如果状态模型把场景变化误当短暂误差，采集更多新图像不会自动更新物体位置。作者在三个 Habitat 公寓用覆盖和访问状态与 C-BET 对照，有条件改善；真机约 2×4 米受控空间只有两次运行，更大非受控空间出现好奇驱动的重复访问与物体移动后未正确更新预测。实际环境同时变了光照、规模和物体，不是能把退化唯一归某个奖励项的消融。

**Books 初判仅报告**：局部实机反侧足以限制模拟覆盖率的采用范围，但现有 Ch25 的反馈再校验与状态新鲜度设计不因这组非配平样例改默认。费用含真实交互、端侧采集和训练；不证明一般仿真迁移、持续适应或机器人安全。

## SyViC v2：重要修订，深入，不重复评分

CV Replace #85；[v1](https://arxiv.org/pdf/2303.17590v1) 与 [v2](https://arxiv.org/pdf/2303.17590v2) 各 19 页。§3.2 的 LoRA、域风格化、长 caption 分段及对应评估不是新增。会改变采用判断的差额在两版 p.8 Table 7：第 4 行（不冻结视觉编码器）21 项零样本平均由 54.54 变 55.27，第 5 行（再冻结）由 55.27 变 54.54；两行的 ARO 与 VL-Checklist 值未变，原 CLIP 的零样本平均 56.07 未变。表面上冻结相对不冻结的零样本差从 +0.73pp 翻为 -0.73pp，但 v2 §4.3 正文仍说冻结带来小增益。这是表内归属与正文不一致，不是新试验证实冻结有害，也不将行值自行交换回旧版。行 6 的模型平均是另一配置，不用于解冲突或证明零样本无损。

定点查证：[后出的 ICCV 正式稿 p.20162，Table 7 与相邻段](https://openaccess.thecvf.com/content/ICCV2023/papers/Cascante-Bonilla_Going_Beyond_Nouns_With_Vision__Language_Models_Using_Synthetic_ICCV_2023_paper.pdf#page=8) 保留 v2 的两行数值，也仍称冻结带来小增益。正式发表不是勘误，不能解除采用限制；不因后出核查增记本窗事件。

v2 §2 脚注声称放出代码和数据。作者[项目页 08-22 变更](https://github.com/Synthetic-ViC/synthetic-vic.github.io/commit/f2d9ccaf00b6e3c46d0cde44eef4108d78709753)已经挂同一仓库链接；[首次占位 README](https://github.com/uvavision/SyViC/blob/661a9e843105727df5762e3ba5876372fca5fae5/README.md)仍无下载，[仓库历史](https://github.com/uvavision/SyViC/commits/main/)到 `0df2d26` / `00ccd49` 才见微调与生成资产的提交（09-30 UTC）。这些是具名仓库历史证据，不能定别的渠道或 GitHub 转公开的时点。未证本窗首次可取得完整 artifact，不另入发布事件。

**Books 初判仅报告**：修订改变该试验中两行数字的归属，尚不能改变合成数据适配或冻结策略。中心事实限「表文冲突」；冻结取舍命题隔离，只有作者勘误或带配置身份的两行原始评测能重开，不需要靠重跑旧版解除。未运行资产或实验。

## DREAM v3：重要修订，深入，不重复评分

CV Replace #76；[v2](https://arxiv.org/pdf/2302.14416v2) 13 页、[v3](https://arxiv.org/pdf/2302.14416v3) 14 页，首面版印一致。v2 已有按类聚类后选代表样本作梯度匹配、聚类初始化、稳定性和聚类造数成本；v3 的增量是量化区分两者的到目标迭代数，并把有限测试扩到 ImageNet-1K。逐项对照 §4.3：Table 3 的 IDC 无改动／只改匹配／只改初始化／两者都改的新 Iter 列为 `1000 / 350 / 750 / 150`，相同原基线精度，支持在该 CIFAR-10、10 图/类、ConvNet-3 对照中，单改匹配比单改初始化更早追到基线。表列 `1000/150` 不是正文或 Fig. 2 所说的 `>8×`，不合并为一个倍率；表也不是端到端省时。两版附录 Clustering Analysis（旧 Table 7／新 Table 8）都记录聚类开销，本例 CIFAR-10 的平均 inner loop 由 0.2s 至 0.3s，不能把旧开销表说成这版新增。

v3 Table 6 在 IPC=10 报 TESLA 17.8、DREAM 18.5 top-1；作者称沿同设置，但该表没有波动或同预算 wall-clock，§6 仍承认大规模聚类开销。结果不支持稳定的 ImageNet 提升、训练成本等价或直接推广到 LLM 数据选择。未复现。**Books 初判仅报告**：新比较把选样与初始化在该 distillation protocol 下的收益拆开，不改变 Ch27 实际语言数据选择或模型训练默认。

## 主动提问式机器人规划 v1：标准，2 + 2 + 2 = 6

[确版 §III–V、Fig. 3–6](https://arxiv.org/html/2308.15684v1)：gpt-4-0314 输出方案后自判是否缺信息，再向人提出问题并用回答重写；停止也由该模型自判。两类厨房任务各三次，对照初稿/末稿、简略指令交互/人工详写指令。问答能补一些字段，但也问了不重要的问题，末稿会漏掉详写指令中的信息，作者还观察到模型把任务擅自扩展为另一目标。不是实机、没有可信独立终止门、没有隔离同 token 或同人工时间预算下主动提问的净效益。新增的防御证据是“已问过且自判明确”仍不能签发执行，不是让系统多问就更安全。采用只限要求外部确认与实际状态核对，属工程判断，不称论文实现。

**Books 初判已有覆盖**：`MULTIMODAL-EMBODIED-VLA` [Ch26 Embodied Abstention](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#embodied-abstention-必须由可观测风险触发并交回控制权) 已把不确定性提示和由独立控制器决定停机、重感知、人工接管分开，并保留未校准边界；该对话反例不要求新规则。

## ZIP v1：标准，2 + 1 + 2 = 5

[v1 PDF §4–5、Fig. 2–4、Tables 1–2](https://arxiv.org/pdf/2308.15854v1) 实取并核首面版印（SHA-256 `45dc2064503f910fab13cd4aaeaffe825b02eb062dcebb5cef39c1bcefcacff3`）。[Null-text inversion](https://arxiv.org/abs/2211.09794) 已有真实图反演与文本编辑，[pix2pix-zero](https://arxiv.org/abs/2302.03027) 已有文本编辑方向和结构保持，两条不是本窗贡献。ZIP 把文本生成的视觉参照编码成冻结 DDPM++ 编辑骨干中的增量，用文本方向与重建监督训练属性编码器；参照生成、反演与编码器训练都需付费，不能叫全流程 training-free。

Table 1 对 Asyrp 的域内 FID 四项均较差，部分 CLIP 分数较高但 Young 反退；Table 2 两个域外属性的 CLIP 分数高于列出的 Asyrp/ILVR，FID 仍不及 Asyrp。CLIP 同族评价不是独立人工验收，FID 不测逐图对象或背景保真；LSUN 的展示不等于表中面部属性结果的跨域复验，亦无与上述文本编辑路线的预算配平比较。**Books 初判仅报告**：保留生成参照对条件接口的局部分支与多指标反侧，不修改 Ch24 的范式取舍，未复现或给性能选型背书。

## DTrOCR v1：标准，2 + 1 + 2 = 5

[v1 §3、§4.3–4.5、Tables 5–7](https://arxiv.org/html/2308.15996v1) 把浅层图像 patch 直接接到预训练 GPT-2 的文字生成路径，不等视觉表示计算消失。相同 GPT-2 的有/无独立 ViT 对照：英文 STR 为 97.5 / 97.7，中文 CTR 为 90.0 / 89.6；不是“移除编码器普遍变好”。Table 6 从头训练与加载语言权重差异大，训练增强及真实数据微调也改变收益；同迭代较小合成集亦有退步。仅限固定尺寸 OCR、训练语料和逐任务评价，不外推到开放场景的多模态生成或等成本推理。未复现。

**Books 初判已有覆盖**：`MULTIMODAL-REPRESENTATION` [Ch23 多模态联合训练](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#多模态联合训练) 已区分共享主干里的视觉表示与显式视觉 encoder，并保留独立 encoder 在数据、细节与预算不合时的选择。OCR 同骨干正反例不新增长期默认策略。

## PROOFREAD v1：标准，2 + 2 + 2 = 6

[确版 Methodology / Experiment、Tables 1–3](https://arxiv.org/html/2308.15851v1)。冻结 BLIP-2 用图像作答，另一语言模型生成辅助文字；XGBoost 用原答／辅助答的置信度、相似度等信号预测这段文字会改善、损坏还是不改变答案，再按保留项投票。训练标记根据接入前后与数据真值是否一致生成，不是独立事实核验。A-OKVQA 多选验证集 Table 3 的完整配置为 77.8，换成直接选最高置信辅助答为 71.4，不加知识为 70.2；去筛选的对照同时换了最终选择策略，不能把全部差值归单个特征或独立验证能力。OKVQA 没超过表里所有基线；冻结两骨干仍有样本造数、分类器训练与多次生成，未报告同预算线上吞吐或独立事实正确率。**Books 初判仅报告**：具体 VQA 投票及筛分实例，不新增 RAG 证据授权或普遍过滤规则。

## AnoVL v1：标准，2 + 1 + 2 = 5

[确版 Methodology / Ablation，Tables 1、3、5、7](https://arxiv.org/html/2308.15939v1)：相对反复编码多尺度滑窗，以多层 V–V 读出取得 patch 特征，先做免训练适配；进一步的 TTA 用当前样本的伪标签更新适配层，不能合称免优化。两工业数据集的 Table 1 中，免训练分支相对 WinCLIP 的像素 AUROC 提升但 F1Max 两组都略低；适配后指标改善并增加时间。RTX 3090 单图计时，Table 1 与 Table 7 的 WinCLIP PRO（MVTecAD）不一致，不能据此做同 PRO、同开销的选择。证据限给定工业缺陷与测试协议，未复现，不能推广到任意定位或判定安全。**Books 初判仅报告**：是 CLIP 局部读出与重复编码的窄对照，不新增通用 patch 表示规则。

## ITERS v1：标准，2 + 1 + 2 = 5

[确版 §3–6、Tables 1–3、Fig. 2](https://arxiv.org/html/2308.15969v1)。在原环境奖励下收集高回报轨迹，让审阅针对局部不期望行为，再用带解释条件的样本扩展训练惩罚估计，作用于后续训练，不把原奖励函数恢复成已知真值。三个任务实际用规则模拟反馈，并非用户试验；三 seed 和不同惩罚强度下，最强不在所有任务最快，复杂模拟设置要多得多的反馈事件。Table 3 只报各任务表现最佳强度下的事件数，不等人的时间或可推广标注效率；公路模拟还用行为次数作代理，不是安全评价。**Books 初判仅报告**：受限 RL 纠偏和费用反例，不改 Ch31 的人类反馈、过程信用或奖励验收默认。

## 多模态翻译的视觉反事实 v1：标准，2 + 2 + 2 = 6

[v1 PDF §5.4、Tables 8–9](https://arxiv.org/pdf/2308.16075v1)，确认版印（SHA-256 `5cb93372eccc344a9f7c19e835bf519f42cf776a7b4879f2ff96fd1d536d732e`）。英译印地语、孟加拉语和马拉雅拉姆语，分别评普通集和挑战集；用同数据集的随机图片替代测试配对图，保持图像输入路径。部分噪声/图像配置下，无关图也比纯文本对照好；配对与随机在普通集接近，却不是所有挑战切片都等价。例如 Selective Attention、低噪声、裁剪特征时，Table 9 三语言平均为普通集 -0.02、挑战集 +0.40 BLEU（配对减随机）。这能反驳「任意图像路径增益都来自读到配对语义」，不能证明训练正则化是唯一原因或视觉从未参与，亦不是所有视觉必需任务的结论。**Books 初判仅报告**：保留同数据集错配对照的证据边界，不新增多模态融合规则；未复现。

## Shatter and Gather v1：标准，2 + 1 + 2 = 5

[确版 §3–4、Tables 2–4](https://arxiv.org/html/2308.15512v1)。先以聚合／交互更新视觉实体槽，配对图文提供监督而不用训练分割标注；推断是文字对各槽的权重乘各槽的空间注意力。RefCOCO val 的等 36 槽 mIoU：实体槽 34.76、随机槽 30.15、query 槽 18.16；原融合 34.76、取一槽 MAX 19.54，故不是单把槽数开大。无实体发现组变更了整个空间读出，不能把降到 5.91 全归于初始化；模型仍有候选发现训练、重构目标和多槽读出开销。**仅报告**：[Ch23 区域地址监督](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#从长描述覆盖到区域地址监督)已有 soft 聚合不保证对应词或物体，另已分报独立区域任务。不用受测掩码增分改写实体身份或确证跨域 grounding。

## LGCL v1：标准，2 + 1 + 2 = 5

[确版 §§3–5、Tables 1–3](https://arxiv.org/html/2308.15827v1)。L2P/DualPrompt 的冻结 ImageNet ViT-B/16 不变，任务侧把选到的 prompt 引向固定语言特征，类侧把用于分类的图像输出引向类别名语言特征；训练另用 CLIP 文本编码器，不是在推理端由文字重建过去数据。Split ImageNet-R 零 rehearsal buffer 的 DualPrompt 平均准确率 68.13→69.46、遗忘 4.68→4.20；Split CIFAR-100 遗忘 5.16→5.10，幅度远小。Table 3 可分两个损失；只覆盖两类提示和固定类划分，不证明任意长期域迁移或不会遗忘。**仅报告**：[Ch28](../../../../../books/part-04-training-system/28-pretraining.md)约 2553–2568 行已要求旧任务回归和 router／标签身份，不可因冻结部分参数省去旧任务核查；这里不改通用训练默认。未复现。

## MMC-Det v1：标准，2 + 1 + 2 = 5

[确版 §III-B–E、§IV、Tables I、II、VI–VII](https://arxiv.org/html/2308.15846v1)。词由配对 caption 提取，视觉教师在预筛 proposals 上做目标词掩码预测并加排他性约束，以尾层跨模态注意力替代弱相关权重监督学生的词—框相似度。不是拿注意力作真实框标签；测试不需要逐图 caption，但开放词汇标签仍需预训练文本编码所得的类别表征。COCO 同 RN50-C4、COCO Base box generator 的 novel AP50 是 Detic 27.8 对 33.5；LVIS RN50-FPN 的 rare AP 为 19.3 对 21.1。VI 表不含 divergence、加 distill 的一行仍低于完整，且前后有训练阶段区别，不将全差额归因于蒸馏或其权重。作者支付 V100 八卡双阶段训练，COCO 17h+10h、LVIS 25h+25h，没验证上线延迟。**仅报告**：[Ch23 区域地址监督](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#从长描述覆盖到区域地址监督)已有全局图文与区域读出的分工、教师不能代签下游；这里是检测器特定传权和长尾限制。

## LAUDNet v1：标准，2 + 2 + 2 = 6

[确版 §III-C–D、§IV、Table II、Fig. 8](https://arxiv.org/html/2308.15949v1)。块级 gating 先生成索引，再实际 gather、运行活跃块、scatter-add；预测器与 CUTLASS 调度不是假设无索引开销。Faster R-CNN 同 ResNet-101 骨干的 `LAUDs 4-4-2-1, t=0.6`：90.7 vs 141.2 GFLOPs，AP 40.3 vs 39.4；V100 上骨干 32.4 vs 33.9 ms，3090 上 36.8 vs 29.8 ms。不能把稳定的算量差当作设备无关收益。§IV-A 默认三块非边缘 GPU 测 batch 128、TX2/Nano 为 1；Fig. 8 另测 per-image 的 batch 曲线。对照含重训，既非 LLM token 路径也非 detector 整图服务 SLO，未复现。**已有覆盖**：[Ch49 “Execution Plan 必须联合逻辑稀疏、Tensor Lifetime 与硬件数据流”](../../../../../books/part-05-inference-system/49-tensorrt-llm.md)已计 launch／gather／中间写回并给形状阈值和参考 kernel 回退；不把本 CNN 的数值移植到书里。

## Efficient Adaptive Ensembling v3：重要修订，深入，不重复评分

[v2 PDF §4/Tables 4–5](https://arxiv.org/pdf/2206.07394v2) 与 [v3 PDF §5/Tables 4–5](https://arxiv.org/pdf/2206.07394v3)，版印 20 与 25 页，SHA-256 前 12 位 `8a04782c3729`、`844e61f3250d`。父版已有冻结弱分支特征接小组合层和主要比较表。v3 新增五弱分支结果与传统投票基线：CIFAR-100 两个定制分支 96.808%、五个 84.930%；同次新增传统投票两支 86.64%、五支 87.56%，说明不能笼统说分支数变多必退。更宽的定制分支同时让每个分支只看到原设置约三分之一图像；投票和定制分支还换训练方式。总参数／FLOPs 表的一部分 baseline 是估计，不转成实测墙钟。**仅报告**：数据分割、分支预算和融合同时改变，现有分开比较的选型规则不变。

## Prom-PATE v2：重要修订，深入，不重复评分

[v1 PDF §4.3/Table 4](https://arxiv.org/pdf/2303.12247v1) 与 [v2 PDF §4.3/Table 4、附录 Table 21](https://arxiv.org/pdf/2303.12247v2)，均 14 页，SHA-256 前 12 位 `43f26c951456`、`a83a49b2b9b1`。父版 Table 4 首行报 1.019、97.07%；后版把未经平滑的样本相关估计与可公布的 sanitized 量分列，首行依次 1.019、1.209、99.17%。实际比较应使用可报口径；不能把表中更高效用称为同预算改进，且新表用 Swin/EVA/FreeMatch，旧路径用 Swin/ViT/FixMatch。附录 CIFAR-100 的 88.33% 对应可报 5.043，91.47% 对应 10.026，不和基线 4／8 不配平比较。原文不一致的预算标题不替代数列；没有独立验证实现、组合预算或适用邻接。**仅报告**：保留防御性的核账与配平，不在书稿另设发布算法或从两表推出隐私保证。

## 作者续核：Books 写前差额

以下为作者 PRE 建议，未改书，不代表非作者批准。净差额只在这四个现有段落之间；新增六项无需另开 Books。

| 来源家族和知识 owner | 确切写点与只写的净差额 | 反侧／不要写入 |
| --- | --- | --- |
| `SF-2023-ARXIV-2308-16137`；`MODEL-LONG-CONTEXT` | [Ch22 当前位置有效性](../../../../../books/part-02-model/22-long-context.md#共同前提先验证目标距离上的位置有效性)，紧接约 236 行的 SelfExtend、在 CoPE 之前。用一个无权重更新例区分三个量：保不重叠的首段和最近窗口，中段不参与打分；只截已保留且超界配对的相对距离，近窗保持原分数，两个可见区共用一个 softmax。SelfExtend 改坐标不改读取集合，后文 trained prefix/window 分的是另一类设计。 | Fig. 4 的合成 passkey 仍退化；精确旧事实需保完整可读上下文或可信检索。不得用 Appendix D 的单机负载宣称生产吞吐或 SLO，不重写位置插值。 |
| `SF-2023-ARXIV-2304-06767`；`TRAIN-RLHF` | [Ch31 参考约束小节](../../../../../books/part-04-training-system/31-rlhf.md#目标扩展奖励对象参考分布与多样性)，在约 929 行“惩罚施加在哪些样本上”之后、参数邻域平坦性之前。v3 Eq.5 仅用逐样本 current/reference log 比修正 reward 排位，后续仍以入选数据做普通 SFT likelihood；与训练 loss 中对选定人口计 KL 是不同执行阶段。 | 单个 log 比不叫全分布 KL；不替 Eq.3/4 的符号冲突证明全局最优。Table 6 中较少参考漂移伴随 reward 代价，仍付前向／排名／造数，保原排序和在线策略约束的基线。 |
| `SF-2023-ARXIV-2308-15812`；`TRAIN-RLHF` | [Ch31 Preference data](../../../../../books/part-04-training-system/31-rlhf.md#preference-data-的难点不只是数量)，在人口、评分规则和 ties 清单后、长度偏置反事实前。以 Figure 3 的固定 Alpaca-7B SFT 的 64 候选与固定 DaVinci-003 参照，换一轴训练标签（绝对评分、成对排序），再独立换一轴评测协议，并保存并列和人／模型 judge 人口。 | 在作者的人工对照中相对提升次序随协议翻转，评分侧差异小；Tables 3–4 的协议分歧含一方判平局，不等相反偏好。并非 RL policy 对比，不宣布无条件 winner，也不重复 Ch66 的统计方法。 |
| `SF-2023-ARXIV-2308-15975`；`MULTIMODAL-EMBODIED-VLA` | [Ch26 Grounded language](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#grounded-language-是可消费观测不必成为控制关键路径的生成物)，约 3840–3845 行，保留现有分权段的引用标记后、对象失效段前。补观察供应方：§III-C/App. C 把时域细化卷积改并训练成因果，每个 depthwise 层的感受野 3、缓存 2 步输入，当前帧更新历史；独立伺服器消费当前点与目标点误差。 | 为每点保持有界但真实的逐层缓存（App. C 约 245K 浮点值/点），观测无未来帧并不签发控制正确；遮挡、堆叠漂移及精定位失败仍应重观测或回落。不要替换 Ch25 离线轨迹、现有动作权限或安全门。 |
