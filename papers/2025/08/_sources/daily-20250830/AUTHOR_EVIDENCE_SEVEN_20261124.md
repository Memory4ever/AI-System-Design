# 08-30 · 七项作者证据

只处理[独立准入第一节](INDEPENDENT_ADMISSION_REMAINDER_20261124.md#决策容易误读的七项)的 #180、#127、#218、#314、#301、#302、#271。日期复用 [CS 官方公告题录](https://web.archive.org/web/20250829113836id_/https://arxiv.org/list/cs/new)及准入回执，均为 2025-08-29 BJT；不以提交、题页生成或随后发表日期代替。§3/4 是作者可合并成稿，未由作者自签独立复核。移入日报时，Books 相对链接少一层 `../`。仅核静态良性评测、合成普通对象/图、理想只读键值表及开放文本，不采用实际网络／工具执行或部署保证。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Languages Still Left Behind：FLORES+ 四语复核 v1](https://arxiv.org/html/2508.20511v1) | 2025-08-29 | 参考译文的直接错项与重算量尺须分开，模型的本域排名也可能与基准异向；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 保留旧参考与重标谱系](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#跨-query-的共同尺度与参考重标不能静默改写旧人口)，已区分量尺、参考及评价人口 |
| [TLinFormer v1](https://arxiv.org/pdf/2508.20407v1) | 2025-08-29 | 重新划分历史分支和生成窗，令 hit/miss 在固定窗下都有线性成本但斜率不同；2+2+2=6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 历史压缩的信息交接](../../../../../books/part-02-model/22-long-context.md#将原文改为压缩表示先完成信息交接)，已区分全历史贡献、保真和实际成本 |
| [A Graph Talks, But Who’s Listening? 图语言评价 v1](https://arxiv.org/html/2508.20583v1) | 2025-08-29 | 单通道已足够答的节点题不能验图文融合；结构已文本化时要测额外图编码的边际贡献；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 先确认模态是否必要](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视频评估先确认模态与时间信息是否必要)，已有不同输入条件的对照及消融证据限权 |
| [Evaluating Compositional Generalisation in VLMs and Diffusion Models v1](https://arxiv.org/html/2508.20783v1) | 2025-08-29 | 把属性绑定、关系反向和已见候选的竞争拆开，暴露只在窄候选下成立的组合成绩；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 关系与组合难度切片](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#难度切片沿生成约束展开而不是只沿输入长度)，已要求保持输出协议与难度轴可比 |
| [Provable Benefits of In-Tool Learning for Large Language Models v1](https://arxiv.org/html/2508.20755v1) | 2025-08-29 | 用有限位宽的最坏事实族与理想只读表分别界定记表和读表的模型容量；2+2+2=6 | 标准完成 | 仅报告：`AGENT-RAG` [Ch76 外部知识的位置取舍](../../../../../books/part-07-agent/76-rag.md#外部知识放在哪里是-workload-dependent-branch)不由正确检索预言机下的存在性构造改写 |
| [GUARD v1](https://arxiv.org/html/2508.20757v1) | 2025-08-29 | 用熵的长短时偏差调候选与重复惩罚；固定衰减的全局均值不具 v1 所称一致性；2+2+2=6 | 深入完成 | 仅报告：`MODEL-SAMPLING` [Ch20 截断熵与参考校准](../../../../../books/part-02-model/20-sampling.md#截断熵与参考校准)不把熵当事实置信度；不引入有反例的一致性保证 |
| [MobileCLIP2 v1](https://arxiv.org/html/2508.20691v1) | 2025-08-29 | 固定学生消融教师集合、蒸馏尺度和生成图注，分类与检索收益不同步；2+2+2=6 | 标准完成 | 仅报告：`TRAIN-DATA` [Ch27 派生记录的谱系](../../../../../books/part-04-training-system/27-data.md#provenance-必须追踪到派生记录与-token而不只停在数据集版本)仍适用；未建立跨学生或设备的配方保证 |

## 4. 证据与知识整合

### [Languages Still Left Behind：FLORES+ 四语复核 v1](https://arxiv.org/html/2508.20511v1)

New #180。仅深入参考质量纠错的受影响处：[FLORES-101 §3.3/§4.4](https://aclanthology.org/2022.tacl-1.30.pdf)的 90% 是评估供应商针对逐语 TQS 的流程阈值，各语评的是同一批全体 20% 抽样句；即使过阈值也不等每句正确。v1 §3.1–3.2 在 FLORES+ 2.0 对英语到 Asante Twi、日语、Jinghpaw、南阿塞拜疆语各查 dev 前 50 句，每语一位母语评阅者，不能估计评阅者间一致性或总体发生率。Table 2/Fig. 1 的直接证据有 Jinghpaw 仅 1/50 句判正确、13 句判严重错误，而 Twi 无严重错误。因旧文未披露 TQS 完整计算式，v1 自拟按句严重度加权的 TQS，并另算按词数归一的 TQS-MQM。Table 4 的四语重算 TQS 均低于 90%，但 Twi 的两列是 70.0% 和 94.07%；不能把任一列认作旧流程同口径未过关。

§4.2/Table 6(b) 另显示目标域反侧：英语到 Jinghpaw，NLLB-600M 加 PARADISEC 训练后，PARADISEC 测试 BLEU 3.67→10.99，而 FLORES+ devtest 9.68→1.65。该对照混合域和参考，并没在同样测试样本上只替换错译，不能把落差全归参考错误。人工核对与修订都付费。Ch66 的参考重标与人口保留已覆盖应做的选择：逐语向、按真实目标域另验参考，保原版和量尺，不按总分替全语种背书。

### [TLinFormer v1](https://arxiv.org/pdf/2508.20407v1)

New #127。以精确 PDF v1 §3/Figs. 3–5、§4/Eqs. 4–5、§6/Table 1 和 Fig. 9 为准；[HTML v1](https://arxiv.org/html/2508.20407v1)题页日期不同但不构成新版或新公告。历史分支以较少 query 聚合全历史 K/V，中间层在压缩表示上计算，需要堆叠时最后一层再展开；生成窗保因果自注意力，并逐层读取对应历史表示（边界也能接原始历史）。所谓 exact 是对所选连接做 softmax，不是与全层全历史 dense Transformer 等价。固定历史观测窗 `Woh`、生成窗 `Wog`、宽度 `D` 和深度时，作者算式给 miss 的历史长度斜率 `D(2Woh+Wog)`，hit 为 `D`，不是常数状态或无历史读取。首 token／历史窗滑动后的首 token 都有重算费用。

约 41M 参数、WikiText-103 验证集同 1K 训练长度，Table 1 第 10 epoch：Base 1K PPL 22.5，TLinFormer 1K-512-0.5 为 23.0；同 2K 比 29.5 对 30.9。单 RTX 4090 的批 1 随机整数输入只生成 6 token，取第 1／3 token 区分 miss／hit；Fig. 9 对照还含基线 `torch.cat` 的缓存复制，不把近基线 OOM 的比值当与优化过的 dense serving 的净收益。精度、真实并发和生产 SLO：Not Disclosed；§6.1 明确未做长距离检索验证。Ch22 已要求压缩后重新验可读性、物理驻留与任务性能，本台架不改此门。

### [A Graph Talks, But Who’s Listening? 图语言评价 v1](https://arxiv.org/html/2508.20583v1)

New #218。v1 §§3.1–3.3/Table 1 的节点分类按五个 seed 报准确率。同为 Llama3-8B，Arxiv 上文本 soft prompt 76.03±0.45，对 G-Token 75.49±0.28；Cora 上文本臂跌至 28.69±2.70，而 G-Token 为 86.72±0.93、单独 GraphSAGE 87.31±0.81。二者给出相反的输入充分性证据；可支持单一通道在这些题上已足够，不证明联合模型从未用另一通道，图 token 的线性探针也不是行为干预。

§§4–5/Fig. 4 另在合成地铁图按图划分 3:1:1，分开节点／边属性查询与组合结构题，报告五个 seed、greedy 和作者的答案正确性量尺。CLeGR 的 soft-prompt 对照也能看到文本化的图，比较的是额外图编码的边际贡献，不是去除结构信息；作者观察到属性查询接近饱和，结构题下 GraphToken/TEA-GLM 没有明显超出 soft prompt。G-Retriever 的退分还可能来自子图没有取全，原文未隔离这个原因，因此不能由退分断定编码器无用。构造、文本化与检索成本不以准确率代签。Ch66 已有在可比输入下区分任务需要什么、模型是否从额外通道受益的判断，保此静态图对照，不采用网络场景或实现。

### [Evaluating Compositional Generalisation in VLMs and Diffusion Models v1](https://arxiv.org/html/2508.20783v1)

New #314。v1 §§3.2–3.3、§§4.2–4.5/Tables 3–6 用合成普通几何物体分测颜色／形状绑定和左右关系。ZSL 的正确类别与干扰项局限在给定切片；关系 GZSL 给五选一（随机 20%），把反向关系或对象顺序交换作为硬负例，并让已见标签与新组合竞争。对同一个关系微调模型，Table 5/6 的 CLIP-FT OOD test 从 94.08±3.86% 降为 34.75±16.33%，但 GZSL 的 ID test 仍 72.22±3.97%；同一个 GZSL OOD 人口中，CLIP-FT 又优于冻结 CLIP 的 23.75%。DC-FT 在该协议的 OOD test 38.25% 高于自己的 ID 34.72%，不是所有架构都呈相同下降方向。另一个两物体绑定任务 ViLT-FT 在 Table 4 的 GZSL OOD test 仍有 83.46%，不能用关系切片给属性绑定判死刑。

跨 ZSL/GZSL 的候选数、负例困难度与已见标签能否参与竞争同时改变，因此差值不能唯一归因于对已见类的偏向；要诊断成因仍需在相同候选集合另控制信息。这里只测候选排序式分类，非生成图像质量或真实场景空间推理；数值精度与运行时延不在该对照中。Ch66 已覆盖关系绑定、组合留出与候选协议的分账，不把有限几何失败写成内部成因或普遍能力结论。

### [Provable Benefits of In-Tool Learning for Large Language Models v1](https://arxiv.org/html/2508.20755v1)

New #301。v1 §§2–4 的 Theorem 3.2 是对最坏事实族的计数下界：若每参数 b 位，模型族必须区分所有名字×属性的任意赋值，所需参数至少为「名字数 × 各属性可选值数的以 2 为底对数之和 ÷ b」。相关事实可能压缩，不能拿这个式子估真实语料的统一每事实成本。Theorem 4.2（Appendix B 的假设）是存在性：固定词表和可解析问答边界、问答能放入窗口、属性集固定、只读表对合法键总返正确值，至多 8 个 Transformer block、参数随属性数平方级增长，而不随允许的人名／取值数直接增加。外部表保存事实的存储与读取费用仍在，非免费无限记忆，构造也不保证训练可达。

§5/Figs. 2–4 用四属性的合成静态事实、2 层约 2K–0.6M 参数模型，比较达到 95% recall 的最小模型规模（10 次运行）；作者台架约 1,000 facts 后读表臂趋平，小于转折点时仍会背原表，换未见表可比无输入依赖的参照还差。引入事实相关性也降低权重臂的最小容量。故只采固定接口的容量分责，不用转折点推开放文档检索、生产延迟、授权或真实工具执行。Ch76 已分开外部证据、参数化和实际消费，当前理想表无召回错配的结果只作边界实例，Ch79 不另立工作流 owner。

### [GUARD v1](https://arxiv.org/html/2508.20757v1)

New #302。§3.1–3.2 的窄采用是：用近窗熵变化和指数平滑的熵趋势调 top-k 宽度与重复惩罚，以已生成 token 计数代替 (A)CS 的候选与历史 hidden state 相似度；不把代理当模型真值置信。Prop. 1 只在平稳条件给平滑量期望等于该过程的固定均值，不给逐时点真实熵。针对 Prop. 2/Appendix A.2 深入点核：取符合其平稳、遍历、有界和协方差衰减假设的非退化 iid 熵序列；固定 `0<λ<1`，归一权重平方和是 `(1−λ)/(1+λ) × (1+λ^t)/(1−λ^t)`，方差趋正值而非 `O(1/t)`。有界下，若依概率收敛到常数均值则方差也须趋零；v1 的固定衰减一致性不成立。保平滑作为有限窗工程量，不以此否定实测。

§4 Tables 1–3、5 只采良性开放文本。Qwen2.5-7B 的 WikiText Divers. 为 92.86 对 ACS 的 81.57，但同列 MAUVE 90.82 仍低于温度采样 92.85；BookCorpus 的人工流畅偏好 47.5% 对 ACS 52.5%，GPT-4 事实性偏好胜／负／平是 4%／10%／86%。30 个测速样本的 GUARD／ACS(q=1) 为 4.42／15.7 s/story，255.9／255.7 token/story，表中另报 28.3／16.3 token/s；GUARD 的长度除墙钟与所列 token/s 不同，缺逐样本计时及计量区间，不合成统一端到端倍率。生成上限 256 token；§4.1 列 RTX 4090 与 H100，具体计时行的设备、精度、输入长度、batch／并发和 SLO 为 Not Disclosed。额外概率全表熵、计数与选择仍付费。Ch20 只保局部质量与成本取舍，不授长文本、事实性或安全保证。

### [MobileCLIP2 v1](https://arxiv.org/html/2508.20691v1)

New #271。[旧 MobileCLIP](https://machinelearning.apple.com/research/mobileclip)已把合成图注、多个 CLIP 教师与预制特征放进强化数据，v1 §§2.1–2.5 的增量是换 DFN 教师／数据、为蒸馏另选教师 logit scale、微调 CoCa 和比较多教师图注。§2.1/Tables 1、3–4、6 的消融量尺是同 MobileCLIP-B 学生、12.8M 图、30K 次更新。Table 1 保持 DFN-5B12M 和旧 CoCa 设定时，换教师组合的 IN-val 63.1→65.4、Avg.38 54.1→56.2；这是教师组合及其选定温度，不是单独温度的因果收益。Table 3 分教师选 logit scale，未联合优化 ensemble 的尺度。Table 6 固定 DFN 教师、CoCa 基座和学生，`5×2` 对 `10×1` 等图注数比较，Avg.38 为 56.3±0.2 对 56.5±0.3，不能宣称多教师越多越好；最终 MSCOCO-38k 单图注器配方也是 56.5±0.3，Flickr30k 75.4 对 `10×1` 的 75.1。§2.5/Table 7 的 5B 与 2B 底库差距也未保留到大规模，§4.1 明示检索并不总占优。

固定学生的步数／样本曲线不承担教师训练、图注生成、30 份图像增强特征的制备与驻留成本，也不是同质量、同设备的应用端到端延迟。Ch27 保数据、教师、增强和评价的谱系；Ch23 只接表示消费者，不能把特定分类增益当统一视觉表示改善。[Apple 页面](https://machinelearning.apple.com/research/mobileclip2)标 9 月，不搬移官方榜上的 v1 日期，不据此断言权重上线。仅保同学生的局部证据，不改书。
