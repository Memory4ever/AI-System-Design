# 2025-04-26：第二批四项修订的作者证据

窗口为北京时间 2025-04-25 自然日。仅处理已准入的 [#255](INDEPENDENT_STAGE2.md#第二批具名准入不签正式证据)与[三个 Replacement](INDEPENDENT_STAGE2.md#三组原定-replacement-入口)，榜位和事件归属不变，不重计家族评分。以下为作者定点证据和 Books 判断，待非作者正式回读；未改日报、Books，未执行论文代码或复现实验。

## #255 Step Selection：同族方法扩展到 Stable Diffusion 3

**实际差额。** 早稿 [OpenReview HEi70bBquo](https://openreview.net/pdf?id=HEi70bBquo) 的旧核以 [准入回执](INDEPENDENT_STAGE2.md#第二批具名准入不签正式证据)为依据：旧稿已做验证集选单次 IterRef、早期弱及颜色/实体时点分离。本次 PDF 返回验证，未重试，也不声称自己重新读到早稿或给它定日。[v1 §3.1 与 Appendix A.2](https://arxiv.org/html/2504.17525v1#A1.SS2) 实读新增 SD 3 Medium 路径：从 joint attention 取 image-patch query 对 text-key 的子矩阵，按各编码器的 token 对齐目标词，去特殊 token、按 head/block 和对齐后的 CLIP/T5 map 聚合，再用原 latent 修正损失。更换了读出的层与坐标，不是安装同一 SD 1.4 attention hook，也没重训生成模型。

**对照与反侧。** bf16、FlowMatchEulerDiscreteScheduler、28 个采样步、CFG 7.0；一次 IterRef 里面还有 50 步 Adam 更新，不等一次反传。v1 [Fig. 10/Table 6](https://arxiv.org/html/2504.17525v1#A1.T6) 每个验证切片 10 prompts、每 prompt 使用固定 8 seeds，比前五步，经各切片内 min-max 汇总选第三个采样步；Table 6 的各列最优并不一致。持出 [Table 2](https://arxiv.org/html/2504.17525v1#S4.T3.fig1) 是同一 SD 3 无 GSNg 的 no-IterRef vs one-IterRef：无颜色三实体 TIAM 63.4→70.7，但两着色实体 27.3→24.2，三着色实体 9.69→9.71。TIAM 用检测及颜色归属而非物理或通用语义正确性；§4.2 人评是 SD 1.4，不转授 SD 3。选步、attention 读出与逐图反传都计费；没有新端到端 wall-time 对照来宣称省时，也不是逐请求在线决定时点。

**Books：仅报告。** `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 预测分布、采样网格和随机状态](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#预测分布采样网格和随机状态是三种扩展) 已区分改时钟、换读出和外部引导的费用；本次仅为既有时点干预增加一个模型-调度器-读出条件下的工作点，反侧不足以约定通用第三步。

## #447 AIME-NoB：v1 → v2 新增仿真反侧、成本和条件论证

**实际差额。** [v1 App. F/Fig. 7](https://arxiv.org/html/2404.18896v1#A6.F7) 已用 simulator 真 reward 替代 VIPER，在三个 DMC 任务上做比较，不能把 oracle 分支或 EKB/DKB 分解说成本次发明。v2 [App. H Tables 2–3](https://arxiv.org/html/2404.18896v2#A8) 新列逐任务结果，DMC 看最终 return，MetaWorld 看 500K 环境步的最终成功率，不能合并。v2 [App. I Figs. 13–14](https://arxiv.org/html/2404.18896v2#A9.F14) 新增同一 cartpole-swingup 下 AIME-NoB 默认、减弱 AIME/去掉 data-driven regularizer 的联合调参、以及环境真 reward；示教关键 swingup 在视野外且 embodiment 数据偏高速旋转，调参可比到 OT 但仍不稳，真 reward 变体才可靠解决。每条 return 先平均 10 次策略运行，再跨 5 seeds，阴影为作者 95% CI；不是一个变量的因果归因，真 reward 是 simulator 提供、部署不能假定有。

**比较与费用。** App. I [Figs. 17–19](https://arxiv.org/html/2404.18896v2#A9.F17) 的 Dreamer 用真 reward，即便从预训 world model 初始化也需另训 reward decoder；与 AIME-NoB 借 demonstrator 的信息权限不同。AIME-NoB 在 8/9 个 DMC 任务上有作者报告的样本效率优势，但 hopper-hop、quadruped-run 终值被 Dreamer 超过，cartpole-swingup 是反例。Fig. 19 以时间重画原聚合结果；本实现 AIME-NoB 每梯度步约为 AIME 的 2.86 倍，且其第一点已有 2,000 步 AIME 预训练。样本效率不是同训练成本、真实部署收益或真实机器人结果。

**理论边界与作者复算。** [App. J Eq. (19)–(20)](https://arxiv.org/html/2404.18896v2#A10.E20) 的 DKB 分解需要有界每步 reward、离散初态分布，并假设学得策略在示教初态支持上实际匹配示教 return（不能由网络容量单独推出）。剩余项才被支持外质量 `1−η` 与支持外回报下界控制，不证明任意未见状态都会泛化。[Eq. (17)–(18)](https://arxiv.org/html/2404.18896v2#A10.E18) 则假设可表达策略能匹配各自监督分布、且示教人口上的平均 KL ≤ ε；HTML 和 [PDF p.30](https://arxiv.org/pdf/2404.18896v2#page=30) 都把 EKB 上界排成对 ε **线性**。所引 [Xu et al. Theorem 1](https://proceedings.neurips.cc/paper_files/paper/2020/file/b5c01503041b70d41d80e3dbe31bbd8c-Paper.pdf#page=4) 对 KL 上界使用的是平方根。最小复算：单一历史、单步、动作奖励 (+1,−1)，两可表达策略取 (0.51,0.49) 和 (0.50,0.50)，前向 KL≈0.0002000133，而回报差为 0.02，式 (18) 右边约 0.00113145。按原 ε 定义不成立；不擅自给新有限期常数，也不把该争议扩到仿真数据或 DKB 分解。只在有作者勘误/独立有限期推导时重开该 EKB 率。

**Books：仅报告；Eq. (18) 不采用。** `MULTIMODAL-WORLD-MODELS` [Ch25 imagined-state owner](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#搜索价值与策略必须共享同一个-imagined-state-owner) 已分 learned rollout、value 代理及原环境验证；本次只支持有限反侧与有条件的支持分解，不能写成线上预算必优或真实策略保证。

## #523 MAS：v3 → v4 是评价方法披露，并非新图或新结果

**版本差额纠偏。** v3 Fig. 7 确为 Transformer 架构，但真正的旧对应图是 [v3 Appendix Fig. 8](https://arxiv.org/html/2501.06164v3#A1.F8)，不是同号比较。[v4 Fig. 7](https://arxiv.org/html/2501.06164v4#A1.F7) 与它都加载各自版本的 `mas_vs_rsa_all.svg`：实际下载均 186,596 字节，SHA-256 都是 `5910cff9b263371fe723d24f62604f0fc659cc03b34731379768bbb4e3f6599c`。v4 增加 DAS/CKA 的说明，但图像没有变；[v3 §3.2](https://arxiv.org/html/2501.06164v3#S3.SS2) 已报 Transformer 隐态间 RSA 0.78、CKA 0.96，不能当新 CKA 值或重跑。实际新增是 [v4 Appendix A.4](https://arxiv.org/html/2501.06164v4#A1.SS4) 的 CKA 协议，另有 [v3 A.3](https://arxiv.org/html/2501.06164v3#A1.SS3) 描述 300 个样本、样本相关矩阵，改至 [v4 A.3](https://arxiv.org/html/2501.06164v4#A1.SS3) 描述 1,000 个 latent、余弦距离矩阵下三角的 Spearman，重抽 10 次取均值。新文字不能反推旧图到底用哪套代码。

**支持与反侧。** v4 CKA 在每个数量 1–20 取 15 条序列的各模型受训任务中采 1,000 个 latent，沿样本维标准化、作余弦 kernel 和归一 HSIC，重抽 10 次；这是重抽 representation，不是十次模型重训或反事实干预。MAS IIA 则核持出的反事实输出中所有确定 token，取干预方向中的最差配对。§3.1 的 Transformer 隐态 IIA 0.087 和 embedding 0.961 也涉及不同层/干预变量，不能拿两个相同小数尺度做相减、相关性推断或给 CKA 换算成功率；DAS 只在单 model seed 内。原例是合成计数任务、单 recurrent cell 或两层 Transformer、通常 48 维，选取激活、核矩阵、互换训练和行为回归各有成本，不推广到通用大模型或重计 UniMAS。

**Books：已有覆盖。** `WORLDVIEW-REPRESENTATION` [Ch5 从可读出到机制](../../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从可读出到机制证据应逐级变强) 已明确观测相关、可读出、局部定向干预和跨模型验证是不同证据等级；新披露改进比对协议，不改变这条边界。

## #583 NACD：v1 → v2 扩增压缩比例、Dolly 和三种子对照

**实际差额。** [v1 §5.1/Table 3](https://arxiv.org/html/2504.09818v1#S5.T3) 在 OPT-1.3B、All*、ARC-Easy、5% 的 RAND 52.5 / NACD 53.7；[v2 Table 3](https://arxiv.org/html/2504.09818v2#S5.T3) 三 seed 报 52.7(0.2) / 53.6(0.4)。只保留原括号；正文称 error bars，未定义 SD、SE 或成对运行的方差，也未展示显著性检验。旧 §3 已用 full-data expert 参数轨迹匹配来训练与所选真实样本配对的软前缀；跨 embedding 时用旧词表最近词解码为文字、再用目标 tokenizer 编码，并非 v2 新增算法或任意架构无损迁移。

**对照与反侧。** [v2 Table 5](https://arxiv.org/html/2504.09818v2#S5.T5) 在同 OPT-1.3B/All*/ARC-Easy 中，LESS→LESS+NACD 的 10% 为 53.2→53.8，0.02% 为 51.1→51.6，均低于全池 54.0，0.02% 的 LESS 恰同未微调 51.1。Table 6 单独换 Dolly，不能与 All* 曲线拼接：5% 的 LESS 50.8，`β=100,k=5` 为 52.0；同 β 的 `k=2` 只有 51.0，`β=20,k=2` 为 51.3。原文提 k=10 退化但表无对应数字，不能量化或保证 k=5 普遍最好。v2 [Table 7](https://arxiv.org/html/2504.09818v2#S5.T7) 的 8 A800、约 36h 抽轨迹 + 28h 蒸馏 + 15min 后训来自 OPT-1.3B/Flan v2/ARC-Easy 例子，与 [v1 Table 5](https://arxiv.org/html/2504.09818v1#S5.T5) 相同，并未报告新增 Dolly/比例试验的总费或调参摊销。数据条数比例不等于等 token 或端到端更便宜。

**Books：仅报告。** `TRAIN-DATA` [Ch27 Recipe Search](../../../../../books/part-04-training-system/27-data.md#data-selection-要从单点评分演进为-recipe-search) 已要求绑定真实 subset、训练/搜索开销和独立验收；三次复测与有限新工作点细化原方法边界，不支持修改通用配方。
