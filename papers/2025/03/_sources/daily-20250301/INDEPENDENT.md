# 2025-03-01 Daily 独立复核

**复核者：** Codex 非作者独立复核者。仅复核北京时间 2025-02-28；本文件是阶段记录，不是全日报验收。

## 公告日期与原页恢复

- 2026-12-02 09:32–09:33 BJT 独立请求 [Wayback 归档的 arXiv 原始 CS new 列表](https://web.archive.org/web/20250228133038id_/https://arxiv.org/list/cs/new)，HTTP 200、2,596,773 字节，SHA-256 `0a4f8986d7dfe568d395228b0ebd5931900f1afe9cd09c8de8c6122ed80bfb1c`；独立解析 `#articles` 下 Abstract 标识，得到 New 477/477、Cross 54/54、Replacement 339/339，870 条、870 个不同 ID；终止于该页最后一项，不扩扫学科或相邻日。这里的 870 是官方宽列表记录数，不是项目主题初筛数量。当前月目录请求返回 429；未将其解释为无公告。
- 原页题头为 `Showing new listings for Friday, 28 February 2025`。归档时间 `2025-02-28T13:30:38Z`（Memento 与原 HTTP Date 同值）是 `2025-02-28 21:30:38 BJT`，只证明此时原页已可见，不是公告实际时刻。[2025-01-06 官方规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)中周四批次的计划公告为 `2025-02-27 20:00 EST` = `2025-02-28 01:00 UTC` = `2025-02-28 09:00 BJT`；列表题头是星期五榜单标识，不另加时差，也不解作周五 20:00 ET 有第二场公告。Cross 本身不是首次，Replacement 本身不证明实质变化；以及作者渠道更早公开的线索，均需逐项判断。
- 具名日期正控（非新增候选决定）：原页 New #20 Mixtraining [arXiv v1](https://arxiv.org/abs/2502.19513v1) 的提交是 `2025-02-26T19:25:27Z`（周三 14:25:27 EST），[精确 DOI 原件](https://api.datacite.org/dois/10.48550/arxiv.2502.19513)的 v1 Submitted 相符，client `arxiv.content`，state `findable`，created `2025-02-28T02:54:28.000Z`、registered `2025-02-28T02:54:29.000Z`。按[发号规则](https://info.arxiv.org/help/availability.html#id-before)和 [DataCite 字段定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)，条件日期区间为 02-28 BJT 09:00 至 10:54:29，整段落窗，与原页一致。registered 只是上界，created 与 v1 Updated 均不是公告时间；此组合不证明全球首公开，亦不用于推断 Replacement 的日期或重要性。

## PRE：首批题摘校准

从本窗归档导出的完整题摘核对下列八条（另两条安全项只核身份和标题）。「过门槛」允许进入证据审阅，不代表已通过首公开去重、得分、主张或 Books 验收。

| 原页条目 | 独立判断及下一道证据检查 |
| --- | --- |
| #175 [Mixtera](https://arxiv.org/abs/2502.19790v1) | 通过。由训练前固化数据混合，转为对现有只读数据的属性、比例、顺序声明，以及受模型反馈驱动的混合调整；改变数据决策与训练读取的接口。核 256 GH200 对照、读取链路与开销，区分数据面的可行性和 ADO 配方本身的收益。 |
| #232 [SkipPipe](https://arxiv.org/abs/2502.19913v1) | 通过。异构 pipeline 的固定全 stage 路径改为受跳层/收敛约束的逐微批路径调度；审查相同训练进展所需 wall-clock、有效计算量和网络设定，不把最多 55% 迭代时间改善写成等质量端到端收益。 |
| #315 [LongRoPE2](https://arxiv.org/abs/2502.20082v1) | 贡献通过。针驱动困惑度搜索和长短上下文混训针对长窗扩展与短窗退化的联合约束；核高维欠训是受支持的解释而非普遍因果，128K 有效性、短窗保留率和训练预算限定到作者对照。首批原有的日期疑点已在下文核清：微软题头所链是同一 arXiv 正文。 |
| #433 [RAPID](https://arxiv.org/abs/2502.20330v1) | 通过。给同等或更大 draft 模型缩短输入以换取成本/接受折中；区分短检索 draft 与把检索分布信息融入目标过程的另一组件。不将后者及其质量增益写作原目标分布保持不变；核实现协议、精确性前提和速度基线。 |
| #87 [OFT](https://arxiv.org/abs/2502.19645v1) | 通过。OpenVLA 上比较动作解码、表示和训练目标；并行连续动作块改变 autoregressive decoding 与控制节拍的选择。先拆清组件对照、模拟与实机的控制频率；26 倍是摘要所报动作生成吞吐，不是实际控制频率或所有 VLA 的加速。 |
| #268 [Lookahead Limitation](https://arxiv.org/abs/2502.19981v1) | 通过。探针与按位错误分析指出多操作数进位链突破单步启发式适用域，改变仅靠分词解释算术错误的判断；这是局部反证，不是所有 LLM 或所有数学推理任务的上界。核进位分层、分词/模型覆盖和干预与相关性区别。 |
| #39 [Repurposing the scientific literature with vision-language models](https://arxiv.org/abs/2502.19546v1) | 排除：贡献和评价针对神经外科出版、教育与临床应用，没有题摘要能支持的通用多模态机制增量；按 ROADMAP 暂缓范围处理，不因适配一个 VLM 重纳。 |
| #141 [Speculative Decoding and Beyond](https://arxiv.org/abs/2502.19732v1) | 排除当前题摘主张：生成/修正分类和部署场景盘点未给出新增可比实验、反证或能改变 draft/verifier 选择的设计边界。不是按“综述”体裁排除；有具名新实证或具体反证可局部重开。 |
| #192 `2502.19820`、#467 `2502.20383` | 安全信号保留，身份与题头已核；不读取或复述攻击执行机制，不给相关证据或 Books 通过。防守层面仅认可应分别验证多轮状态隔离与 Web Agent 最小权限、外部内容和高风险动作确认；这是审查边界，不是两篇论文效果或安全保证。 |

本轮实读完整题摘 8 条：首批 6 条机制入审和 2 条代表排除；另核 2 条安全项身份。其余分类/主题、机构来源、候选证据与 Books 变更均未在本轮验收。未使用旧 Weekly 或 Catchup，也未访问或变相查找已暂停的腾讯混元来源。

### A/C 批补充校准

对照 [A](./ARXIV_AUTHOR_A.md) 和 [C](./ARXIV_AUTHOR_C.md) 的样本，另读 10 条完整题摘；复用已读 #39、#87 和仅核身份的 #467。下表只判准入，不签作者提议分数或正文证据。

| 批次／题摘 | 独立判断及下一道证据检查 |
| --- | --- |
| A #44 [Stay Focused](https://arxiv.org/abs/2502.19559v1) | 通过。把增加讨论轮次的假定收益变成可检测的问题漂移，并提出检测和干预；核 v1 任务、人工标注与干预分母，31% 是摘要所称缓解的漂移案例，不是所有任务准确率提升。 |
| A #96 [HALO](https://arxiv.org/abs/2502.19662v1) | 通过。把临界路径延迟引入 PTQ 权重选择，在 MAC 延迟依操作数且允许改频的实现中，同位宽并非同成本。核 v1 是真实硬件、RTL/综合还是系统建模，各数字如何定义；不可泛化为现有 GPU 改量化权重即可提频。 |
| A #87 OFT | 复用通过；首公开仍待核。项目 FAQ 的 02-22 更新字样不是可验证的公开正文事件。先验收作者拟采用的 LIBERO 组件对照；不因摘要报告实机结果就自动采用。 |
| A #65 [Introduction to Sequence Modeling with Transformers](https://arxiv.org/abs/2502.19597v1) | 排除。二元序列按组件逐步解释成熟机制；题摘未提出需要修改既有模型/设计判断的新证据。不是因为模型或数据小而排除。 |
| A #39、#82 [MedVLM-R1](https://arxiv.org/abs/2502.19634v1)、#93 [Med-RLVR](https://arxiv.org/abs/2502.19655v1) | 范围排除。#39 同上；#82/#93 的摘要确有局部 RL/SFT 或 OOD 比较，但评价与所支持的增量限于医学影像/医学问答适配，未给出当前主线的通用奖励机制或其跨领域适用边界，不借 TRAIN-RLHF 重新纳入。 |
| C #336 [FlexiDiT](https://arxiv.org/abs/2502.20126v1) | 通过。由固定每步预算变为同一骨干随去噪步分配计算，改变只有减少采样步数一类的成本选择；题摘支持动态预算主张，具体 token 粒度/适配器回到方法核实。FLOPs 不能直接换成延迟，核相同质量、CFG 及静态对照。 |
| C #339 [Finite State Automata Inside Transformers with CoT](https://arxiv.org/abs/2502.20129v1) | 通过。晚层 MLP、状态可分性以及中间步骤、噪声和长度扰动构成可复核的状态更新线索。核训练任务、干预与读出区别；接近 100% 对应报告的状态神经元集合/条件，不预判通用算法或自然语言 CoT 忠实性。 |
| C #461 [PhantomWiki](https://arxiv.org/abs/2502.20377v1) | 通过。按需生成事实一致的语料与问答，独立改变语料规模和题目难度，提供比固定榜单更可诊断的检索／推理压力测试；核题难代理、两轴控制与残余混杂，不宣称无泄漏或完全因果解耦。 |
| C #357 [Re-evaluating Open-ended Evaluation](https://arxiv.org/abs/2502.20170v1) | 贡献通过，日期待定点核。重复性使 Elo 偏置并提出抗冗余替代评分，改变基准选择；本窗若排除应依据更早同核公开正文，而非体裁或会议标签。 |
| C #417 [M³Builder](https://arxiv.org/abs/2502.20301v1)、#467 | #417 题摘的工作区、代理分工和评测均聚焦医疗影像，未支持一般 Agent 运行机制的新边界，范围排除。#467 复用前述安全限制，不读取操作材料。 |

A/C 受检样本未发现按「仅小模型／局部／负面／评测」误排；#357 明确单列为日期问题。未检 A/C 整批余项或实际证据／Books 草稿。

## 具名证据预核：RAPID 原目标分布

独立对照 [v1 §2.4 与 Appendix B](https://arxiv.org/html/2502.20330v1#A2)：Eq. 25 的条件接受率是 `min(1,p̂ᵢ/qᵢ)`；Eq. 26 的 `min(qᵢ,p̂ᵢ)` 实为乘上 proposal 概率后的逐 token **无条件**接受质量，即便原文标签写了条件。Eq. 27–30 要让 residual 成为概率分布，须先保证每个 token 的 `min(qᵢ,p̂ᵢ) ≤ pᵢ`，而 Eq. 8–9 不保证这一点。

从 `p=(.5,.5), q=(.7,.3), η=1` 代入 Eq. 8（温度在 softmax 输入中的调整项抵消），`p̂ = normalize(p × exp(q−p)) = (.5986876601,.4013123399)`，两项均不触发 Eq. 9 的 0.1 倍最大值门槛。终端独立复算得接受质量 `(.5986876601,.3)`、尚需计入的原目标残差 `(−.0986876601,.2)`。负分量不是概率；即使将残差截为非负，首 token 已被提交的质量仍至少为 0.5986876601，不能恢复原目标 0.5。反例只否定 v1 所称针对原 `p` 的无条件精确性，不否定检索短 draft 配合标准原目标验证的可能性，也不推翻作者的特定质量/吞吐测量。

Table 1、§3 与 Appendix C 把 2.10× 绑定在 LLaMA-3.1-8B 同规模检索草稿、LongBench v2（Long, CoT）吞吐相对长上下文直接生成基线；同表 prefill time 并未随该数字下降（26.37s 对 25.89s）。较大草稿使用另外七块 A800，不与单卡设置作等资源对比。未复现实验或校验公开代码与 v1 的等价性。[Ch48](../../../../../books/part-05-inference-system/48-speculative-decoding.md) 第 1286 行 EARS 的同构反例已承载“已接受的逐点过量不能靠非负补样撤回”：`INFER-SPECULATIVE-DECODING` 已有覆盖，不另改书；这不等于书中已经覆盖 RAPID 论文或它的全部实验。

## B 批第一次证据及 Books 回执

对 [B 作者稿](./ARXIV_AUTHOR_B.md) 限定以下具名主张。以下是固定版证据及 Books 判断的分批回执；作者尚未写入的章节不算 `整合`，发生写入后仍须独立 POST。

| 榜位 | 独立证据判断与 Books 处置 |
| --- | --- |
| #175 [Mixtera v1](https://arxiv.org/html/2502.19790v1) | §4–5 的配方控制、消费端 iterator 与 §6.1 Fig. 6 可区分：控制器更新的是采样目标；Books3 约 21K step 耗尽时，best-effort 重分到其他域；strict 与 tokenized 模式有不同的样本/单位合同。固定语料或选择某个 chunk 不是 tag/token 实际消费记录。Ch27 [数据分布就是优化权重](../../../../../books/part-04-training-system/27-data.md#数据分布就是优化权重)已有动态权重/样本对 token 的区别；拟审唯一差额是有限语料耗尽后 requested/actual 及降级政策的可观测性，不重写控制器或把 ADO 孤立地证成普遍提升。允许作者准备这一窄 Books 论点；未验写后。ETH 编目直取 403：作者交接记录指同一 arXiv，泛 Date 不能证明窗前有另一个公开全文；未独立复核该页字段，不称已排除此线索。 |
| #189 [Comet v1](https://arxiv.org/html/2502.19811v1) | 完整题摘准入，§3.1–3.2/Figs. 4–7 支持按消费者依赖选切分轴：输入按 token 行重组为 tile，按源 rank 排序先算本地可用；输出按独立列块调序，待所需 Top-k 同列就绪再归并发送。CTA 分工和 NVSHMEM 不替代就绪或资源验收。§5.1–5.2 的 31.8%–44.4% 是四基线各自的相对受测前向延迟改善，勿写全训练/服务 SLO；比较范围受 FasterMoE 仅 EP 所限。[Flux v1](https://arxiv.org/html/2406.06858v1)已有 dense TP 的 GEMM 与 AllGather/ReduceScatter 融合及 All-to-All 变体，不计为 Comet 新增；所读旧论文未支持同一 MoE Top-k 双向轴，不能据此确认早期仓库的全部实现史。[Ch36 MoE Dispatch Contract](../../../../../books/part-04-training-system/36-distributed-training.md#moe-多维并行必须共享一份-token-dispatch-contract)已讲 readiness、Top-k 齐备及数值顺序；仅准作者准备补充双侧轴为何不同并保留 buffer/争用代价，不能把“通信计算可重叠”再写一遍。未验写后。 |
| #232 [SkipPipe v1](https://arxiv.org/html/2502.19913v1) | §2–3 明定同步更新但每微批可改实际 forward/backward stage 路径；将首要 stage 不跳过（CC1）、至多一次相邻 swap（CC2）与其他 stage 等曝光（CC3）写成作者调度约束，不改称证明全局收敛或一律保留最后编号 stage。§4.1/Fig. 3(b) 为 1.5B、6 stage/20 逻辑节点、33% skip、16K tokens/微批；一次迭代的流水计时不含 DP 聚合，18 节点 baseline 乘 18/20；多个逻辑节点同 H100，50 个采样网络条件，不是 20 台实体等质量训练实验。保留 Fig. 4 独立全模型 validation loss 的 500M 预训和 8B LoRA，勿与延迟拼成同构端到端结果。Ch38 [改变精确求值与更新目标的替代分支](../../../../../books/part-04-training-system/38-pipeline-parallel.md#改变精确求值与更新目标的替代分支)已有近似求解、局部更新，尚可补局部覆盖、改变训练计算图的 stage 子路径；保留精确 1F1B 和同图故障替换为并存/回退。允许作者准备窄稿，未验写后。 |
| #268 [Lookahead Limitation v1](https://arxiv.org/html/2502.19981v1) | 标准证据通过，`仅报告`。§2–5/Appendix F 将低位决定条件及逐位失败分层，Table 3 Llama 零样本整答案 2/4/8 操作数分别 .992/.595/.037，不是逐位率；分词与 probe 支持局部解释，不能认证上下文、数学任务或 Transformer 的形式下界。[Ch8](../../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#表示可读干预有效与原生计算是三种证据)已规定行为、读出与原生算法分开验收；未见该局部对照需要改变章节论证。 |
| #433 [RAPID v1](https://arxiv.org/html/2502.20330v1) | 受影响的精确性与吞吐证据按上节通过；须删除无条件原目标保持结论。保留 Ch48 已有覆盖。Table 1 不自行补统一输入/输出上限，具体实验数字必须绑定对应设置。[作者仓可见主支历史](https://github.com/real-absolute-AI/RAPID/commits/main/)起于 2025-02-27 题头的代码提交（最早可见 `83daff0`），README 更新见 02-28；提交不是公共可见的起始时间，README 的 `2024.2.28` 与所见历史不合，不能用作更早论文或同步 release 证据。未重试受限 API。 |
| #315 LongRoPE2 | **解除论文日期保留，准入 2025-02-28 BJT。** 独立读取[微软 README 原文 News](https://raw.githubusercontent.com/microsoft/LongRoPE/main/README.md)：`paper` 直接是 `https://arxiv.org/abs/2502.20082`，`code` 是仓库另一分支，现文无第二份早期正文。02/27 未标时区，和周四 ET 公告、周五 BJT 的原榜相容，不主张 README 实际用的时区。[Microsoft Research 目录](https://www.microsoft.com/en-us/research/publication/longrope2-near-lossless-llm-context-window-scaling/)是 July 2025 ICML 后续事件。以原榜 New #315 确认论文事件，不把代码上线日期当论文日期，不为假想早稿长期阻塞；仅有具名早期同核正文证据时定点重开。此条只签日期和准入，不签量化主张或 Books。 |

B 其余 #211/#228/#259/#311/#333、#185 日期待决及余题摘不在本节。作者稿已读不等原件复核；上表的 Books 预判也不代替待写正文的实际验收。#175 在日期锁定前不进入 Books 写作；#189 / #232 的窄稿由章节作者准备，本复核者不写书。

现有日报已对读 #232/#268/#433。#232 的“首尾保留”须明确成 v1 CC1 的首个关键 stage 不跳、CC2 相邻交换、CC3 其余 stages 等曝光，不从首尾表述推保留最后编号 stage；Fig. 3–4 是 §4，不是 §3。#268 v1 行数和证据边界一致。#433 的 120K 截断后输入和 1K 最大输出另由 v1 §3.2 Efficiency 明示，当前日报把二者绑定 LongBench v2（Long, CoT）时可以保留；其余实验不继承这个上限。

## B 批第二次证据回执

六篇均已独立重读归档完整题摘，均属 New；下表签固定版的受限定主张，不声称复现、代码核验或已完成整个 B 批。

| 榜位 | 原件对位、改法与处置 |
| --- | --- |
| #205 [ConvCodeWorld v1](https://arxiv.org/html/2502.19852v1) | 标准证据通过，`仅报告`。§3–4/§5.3：静态版用较弱 CodeLlama-7B-Instruct 的固定历史作接续题；0.82–0.99 是同一研究两协议的 Spearman **模型排序**，不是轨迹一致率或真实用户验证。Table 3 支持终点解题与更早解题分记；建议报告把区间定位改为 §5.3，并保留更换参考模型会改变难题人口。只审正常代码任务评分，不采用操作或权限机制。 |
| #227 [Optimus-2 v1](https://arxiv.org/html/2502.19902v1) | 标准证据通过，`仅报告`。§4.1/4.2 将高层 MLLM 子目标、动作条件历史摘要与低层执行分开。Table 2 仅对原子采集列，logs 为 GOAP-VPT 15.0、GROOT 14.3、GOAP-MLP 7.2 的平均奖励，不是成功率；编码/训练监督共变，不能归因为历史压缩单因。不要以文中模块名 Causal Perceiver 宣称从观察恢复环境因果动力学。 |
| #235 [Meta-Reasoner v1](https://arxiv.org/html/2502.19918v1) | 标准证据通过，`仅报告`。§4.3 Table 5 的 Game of 24 89/85/82/4 是 GPT-4o-mini 的完整、去进度、改直接选策略、CoT 四臂，Table 6 动态臂同时使用更多策略；Fig. 3 的归一化曲线不提供配平 token、时延和任意任务停机保证。 |
| #278 [Joint Fusion and Encoding v1](https://arxiv.org/html/2502.20008v1) | 标准证据通过，`仅报告`。§3.2 的早融合仅在**单侧**表示内，独立 embedding 后做匹配；不是跨 query/candidate 挨对交互。GeneCIS Table 2 的平均 R@1 20.1 对 17.9 局限于复合检索和受测两条训练路径；即便监督数据对齐，也不能从 Table 2 隔离 backbone 与适配。保留 M-BEIR 反侧，如 VisualNews 文搜图、图搜文均低于各自的 CLIP 多任务对照。 |
| #293 [AsymLoRA v1](https://arxiv.org/html/2502.20035v1) | 深入证据通过，Books 差额待 owner 定点对位，不当已整合。Eq. 2 共训共享 A 与 task-specific B；Eq. 3 更精确是先给定任务 `i`，再按输入给专家 `j` 加权 `Bᵢʲ`。因式分解只在同一 A、对齐尺度和相同输入下成立；不能以此保任意历史 adapter 无损同 rank 合并或全请求复用 cache。Table 4 中 TextVQA 54.25/53.84 与 VizWiz Unanswerable 23.65/24.80、Yes/No 78.10/82.15 方向并不一致，§6 明示推理路由费。窄差额是**结构上共同学输入基**，不是静态插值或基座复用；Ch30 具体邻接命题和拟文仍待核。 |
| #312 [GPU Frequency Switching Latency v1](https://arxiv.org/html/2502.20075v1) | 标准证据通过，`仅报告`。§V–VII 区分稳定微基准分布、单次切频判定和重复测量停止的 RSE；Table II 的 22.716/477.318 ms 是 A100 SXM-4 / GH200 在过滤后受测频率配对的 worst-case 汇总最大，不是同一配对、生产 tail 统计或硬保证。保留初末 MHz、驱动/负载相依。Ch56 已要求切换和相位成本入账，不据微基准改默认 serving。 |

## 机构 A 首批校准

核对 [机构 A 交接](./SOURCES_A.md) 的核心说明与代表排除，不扩大扫描。

- **GPT-4.5：通过准入和发布事件 BJT 日期。** 独立从 [OpenAI 官方直播原页](https://www.youtube.com/watch?v=cfRYp0nItZ8)读取 `startTimestamp=2025-02-27T19:55:21+00:00`、`endTimestamp=2025-02-27T20:14:09+00:00`，另有 `publishDate=2025-02-27T12:29:41-08:00`。前者对应 BJT 02-28 03:55:21，后者是页面元数据，不能混用。[公告](https://openai.com/index/introducing-gpt-4-5/)与[随发卡片](https://openai.com/index/gpt-4-5-system-card/)均为日级题头 February 27、同模型公开事件；不主张 PDF 上线秒数。准入仅为 SimpleQA、推理类任务与人评的评价对象不能相互替代；对照不是等模型/训练/推理预算消融，不能归因两类 scaling。
- **3FS：通过贡献与 Day 5 发布日。** [官方索引](https://github.com/deepseek-ai/open-infra-index#day-5---3fs-thruster-for-all-deepseek-data-access)明确 Feb 24 开始、每日一个 drop，Day 5 为 Feb 28，并链接 [3FS](https://github.com/deepseek-ai/3FS) 与 smallpond。公开实现与三个不同 workload 测量支持将分离式存储按聚合读、排序、客户端 KV 查询分别验收；不合并分母，不称在线 SLO、持久恢复或任意混部无争用。具名贴 403 的时间推导只作为旁证；无公开秒数断言。smallpond 是否有独立贡献/采用不在本次首批签收。
- **代表排除通过。** Meta 的[同题 arXiv](https://arxiv.org/abs/2410.21680)已显示 2024-10-29 v1、2025-02-06 v2 的提交历史；机构目录题头不是同题新正文或重要变化的证据。[Transparency Hub](https://www.anthropic.com/news/introducing-anthropic-transparency-hub)本次是披露治理和统计入口，不以所链接既有评价方法算本次新增技术协议。[Mind the GAP](https://research.google/blog/mind-the-gap-geometry-aware-passthrough-mitigates-cybersickness/)改变的是 VST 显示几何和体验，用户研究有技术价值但不是当前基础模型或环境动力学。未将后二者的无时区题头转成当窗已核公开日。
- **补充：Moonlight 中间 checkpoint 说明，贡献通过、公开日期继续保留。** 独立看[固定提交](https://github.com/MoonshotAI/Moonlight/commit/9c7a5a9ac65a6436ece3e9dcabc5ad48383ed0de)的唯一文件新增和 [PDF 原件](https://raw.githubusercontent.com/MoonshotAI/Moonlight/9c7a5a9ac65a6436ece3e9dcabc5ad48383ed0de/Moonlight_intermediate_checkpoints.pdf) §1–4：同数据和 schedule 下的 Muon/AdamW 中间点、任务曲线与奇异谱是以审计轨迹补终点指标的增量。提交 authoredDate/committedDate 同为 `2025-02-28T12:35:43.000Z`、PDF CreationDate `D:20250228201734+08'00'`；只确认生成与提交时间，不当公共 push、文档首次可见或权重首发。没有对应公开时间证据前不计当窗事件。

## Books 实际写入 POST

单独核对工作树实际 diff、目标节完整论证、直接相邻内容、两条 Review notes、固定版链接锚点及日报回链。不以本节替代报告、来源覆盖或其他候选的验收。

- **Comet / Ch36：通过。** [目标节](../../../../../books/part-04-training-system/36-distributed-training.md#moe-多维并行必须共享一份-token-dispatch-contract)现文第 970 行、Review notes 第 2447 行。新段从既有 token identity/readiness 延伸到 [v1 §3.1–3.2](https://arxiv.org/html/2502.19811v1#S3.SS1) 的两种消费者依赖轴，输出段仍等齐同 token、同列块所需 Top-k 贡献，不与前文约定归约次序冲突；后接 UniEP/KOSMOS 是执行调度，不误作 Comet 已实施。保留细切的计算效率、同步、重排与缓冲状态代价；Review notes 把 8×H100/NVLink 支持限制在受测前向，没有引入实测生产或跨节点长训承诺。索引已有的 Ch36 ARC rollout 是另一段已暂存内容，本次不计入 Comet，未改动索引。
- **SkipPipe / Ch38：通过。** [目标节](../../../../../books/part-04-training-system/38-pipeline-parallel.md#改变精确求值与更新目标的替代分支)现文第 439、441 行、Review notes 第 489 行。新段夹在同图数值近似和局部更新之间，确实区分省去实际 stage、故障时同 stage 副本替换、完整 1F1B；写明同步迭代和关键起始 stage，未继承日报旧稿的“首尾保留”歧义。按 [v1 §2–4](https://arxiv.org/html/2502.19913v1#S3) 保留路径曝光并不保证梯度等价/收敛、逻辑节点共置、不计 DP 聚合、另组完整模型 validation loss 不是等质量端到端结果。原精确路径、完整 step 记账和同预算质量验收仍在。

两章的工作树和相对 HEAD 的 `git diff --check` 无告警；两个 arXiv 锚点及日报目标文件存在。仅签以上两项 Books POST，未运行/复现实验，未签日报。

### Ch27 Mixtera 与 Ch57 3FS 追加 POST

- **Mixtera / Ch27：通过。** [正文](../../../../../books/part-04-training-system/27-data.md#静态-mixture-到版本化-data-control-plane)第 384、386 行与 Review notes 第 2171 行。实际新增在配比控制权与域版本变化之间，分开期望配比、loader 实际交付、mask 后计入 loss 的 token 及归一口径；30 个计划样本只交付 12 个的例子没有把重分配记回原配比。[v1 §5.2.2–5.3、§6.1 Fig. 6](https://arxiv.org/html/2502.19790v1)支持 strict 无法满足配额时不继续生成该 chunk，以及 Books3 约 21K 步耗尽后 best-effort 重分配。等待补给、记录降级和有效 token 属于一般训练设计，不是 Mixtera 已实现或验证的行为。尾注与正文一致，不认逐 token 血缘、普遍吞吐或收敛收益。
- **3FS / Ch57：通过。** [正文](../../../../../books/part-06-ai-infrastructure/57-what-is-ai-platform.md#control-planedata-plane-与-evidence-plane)第 94、96 行与 Review notes 第 237 行。三平面示例之后仍在执行与验收的边界内：同一存储后端给普通文件 I/O 和原生异步批量接口；按 [c450ee0 Design Notes](https://github.com/deepseek-ai/3FS/blob/c450ee0cf7b422c53337d585a314c7a6b66405ff/docs/design_notes.md#asynchronous-zero-copy-api)，原生路径仍由 FUSE daemon 处理 open/close/stat 等元操作。聚合读、GraySort 作业和在线尾延迟/争用是不同验收对象；[固定 README](https://github.com/deepseek-ai/3FS/blob/c450ee0cf7b422c53337d585a314c7a6b66405ff/README.md#performance)未提供生产尾延迟或隔离保证。现文保留集成、队列、缓冲及争用代价与通用路径回退，没有把文件可读写成 checkpoint 已提交或 KV 已可复用。尾注未宣称部署或复现。

仅验两章当前新增及尾注，日报回链存在；两章相对 HEAD 的 `git diff --check` 无告警。不涉及其他候选或日级验收。

## AsymLoRA、Mixtera 与 3FS 定点处置

- **AsymLoRA #293：已有覆盖。** [Ch30「共享哪些方向，哪些系数保持独立」](../../../../../books/part-04-training-system/30-lora.md#共享哪些方向哪些系数保持独立)第 442 行已明确共训共享输入因子、限制专家可用方向、不能无损重参数化任意旧独立 adapter、输入依赖混合不能静态 merge；相邻段还区分固定线性增量可 merge 和不同因子共享策略。与前述 [v1 Eq. 2–3 / Table 4](https://arxiv.org/html/2502.20035v1)的窄差额相符，`TRAIN-LORA` 不另写；不称书已复核该论文所有实验。
- **Mixtera #175：解除论文日期保留，准入 2025-02-28 BJT；Ch27 窄稿可准备。** 公开归属以独立复取的原榜 New #175 及 [arXiv v1](https://arxiv.org/html/2502.19790v1)为准。[ETH 编目](https://www.research-collection.ethz.ch/entities/publication/076c5139-d5f4-4a7a-9461-572c35633f95)直取 403 的历史限制保留；协调者已核该记录只指同一 DOI、无独立全文，作者个人所见 PDF 是后续版本。现有线索不足以设立第二个早期正文事件，不再把泛 Date 隔离成待证首公开。§5.2.2 明确 strict 无法满足配额时 chunk 生成失败，best-effort 按其余组分重分；§5.3 有 payload/样本与 tokenized 读口；§6.1 Fig. 6 的 1B 轨迹是 Books3 约 21K 步耗尽的实例。只同意在 [Ch27「静态 Mixture 到版本化 Data Control Plane」](../../../../../books/part-04-training-system/27-data.md#静态-mixture-到版本化-data-control-plane)增加「逻辑期望 → loader 实际交付 → 有效 loss token（含 mask/归一配置）」分账和耗尽策略。等待补给、记录重分配/有效 token 是设计建议，不是论文已实现/已测的逐 token lineage；不纳入 ADO 普遍收益、收敛或训练吞吐。实际写后未验。
- **3FS：固定版证据通过，Ch57 窄稿可准备。** [官方 Day 5](https://github.com/deepseek-ai/open-infra-index#day-5---3fs-thruster-for-all-deepseek-data-access)与独立复取的 [公开 issue #1](https://github.com/deepseek-ai/3FS/issues/1)原字段 `2025-02-28T01:35:53Z`（BJT 09:35:53）共同支持当日开放制品事件；issue 只证此时原仓已可见，不是 release 秒数。对读 [c450ee0 固定 Design Notes](https://github.com/deepseek-ai/3FS/blob/c450ee0cf7b422c53337d585a314c7a6b66405ff/docs/design_notes.md#asynchronous-zero-copy-api)及[同提交 README](https://github.com/deepseek-ai/3FS/blob/c450ee0cf7b422c53337d585a314c7a6b66405ff/README.md)：同一数据面有普通 FUSE 文件 I/O 与 native 异步批量零拷贝，但后者仍用 FUSE daemon 处理 open/close/stat 等元操作，不能称全链绕过 FUSE。6.6 TiB/s 聚合读、3.66 TiB/min GraySort 作业，和[维护者澄清](https://github.com/deepseek-ai/3FS/issues/109)的约 40 GiB/s 当时最忙单客户端分别是不同度量，不用其推导 job time、服务尾延迟或多租户隔离。只同意在 [Ch57 三平面示例后](../../../../../books/part-06-ai-infrastructure/57-what-is-ai-platform.md#control-planedata-plane-与-evidence-plane)讲同一数据面两个消费接口及独立的 bulk、job、tail/SLO 验收；加客户端集成、缓冲与资源争用，保通用路径回退。Ch35 checkpoint 事务、Ch52/55 KV 语义与生命周期及 Ch56 调度成本不迁入。未编译、部署或复现，实际写后未验。

## A 批正式候选实际证据复核

范围为当前日报正式列出的 A 首批 17 项，逐项对照 [A 作者稿](./ARXIV_AUTHOR_A.md)、原榜身份和固定 v1 必要证据。以下只签窄证据结论；形成书稿的项仍须实际 POST。未将 A 追加拟稿或不在正式候选表的 #87/#137 算作已经过证据签收。

| 榜位 | 独立结果与需改项 |
| --- | --- |
| #20 [MixTraining](https://arxiv.org/html/2502.19513v1) | 通过，`仅报告`。图 1 的 +8.81 是百分点，1.29× 是作者所报 ViT-Tiny/TinyImageNet 总训练时间收益，保留两阶段基线与共享前向、两目标费用；不称等 FLOPs 或 LLM 扩展。 |
| #44 [Stay Focused](https://arxiv.org/html/2502.19559v1) | 通过窄证据及 Ch82 写前差额：Table 1 ETPC 88.6% 的总体是任务样本，19.8% 的分母是漂移者；31% 仅漂移案例，Skywork-70B judge 是额外代理，不认证 gold。Ch82 允许补逐轮首退、恢复和终值的区分，不泛化成轮数定律或已获独立运行期验证。 |
| #45 [Viability Filters](https://arxiv.org/html/2502.19564v1) | 通过，`仅报告`。§7.2/7.3 的 1.0 m 仿真为 .11/.64/.99；单引导样本对批量 filter 是不同工作量，不把 0.387s 对 0.105s 当等质量逐样本或保证现场安全。 |
| #50 [LORENZA](https://arxiv.org/html/2502.19571v1) | **现稿指标绑定未通过。** v1 Table 3 三列是 60M/130M/**350M**，18.87 对 18.95、1.24G 对 1.22G 来自第三列，不是正文所写的 1B；1B 后续 GSM8K 段、以及 7B Table 4 是另两套设置。改正作者稿和日报，仍保 Full-Rank 18.80 的反侧；不要把 G 当整机峰值。Ch28 只支持先花额外前向换掉 SAM 上升反传、再检验低秩投影的独立成本；书稿可不引用错配指标，未签写后。 |
| #52 [ProtoFM](https://arxiv.org/html/2502.19577v1) | 通过，`仅报告`。FunnyBirds 的 .92 为 mX 聚合，不是人类一致、自然场景因果忠实或分类准确率；PIP-Net 的低分绑定部件指标，不借入领域应用。 |
| #61 [RAMEN](https://arxiv.org/html/2502.19592v1) | 通过，`仅报告`。§V-A 三 agent、全连通与 50% 通信成功率下，scene0000 是来自已采录像的可视化示例；不借用实机组或推出任意拓扑共识。 |
| #72 [Self-rewarding correction](https://arxiv.org/html/2502.19613v1) | 通过窄证据及 Ch80 写前差额。§4 的首轮增强和净修订分账、Table 4 的格式有效人口，与 §5 的 1.65/1.25 采样分开。现文已有运行期自评分门；只补已知答案在**训练侧**制作自检/修订/停机判据、部署条件无需逐次外部模型打分的区别，不把这理解为可撤销独立验收。 |
| #76 [Mixture of Opinions](https://arxiv.org/html/2502.19622v1) | 通过，`仅报告`。§3.3/T2 的无最弱 Mistral 三列都小幅下降，最大是 AQuA-RAT 53.15→51.57；将“只在部分切片有效果”改为“三列均有观察值变化、幅度不均、无稳定性证明”。不称每个弱模型独立有效或等在线成本。 |
| #96 [HALO](https://arxiv.org/html/2502.19662v1) | 通过窄证据及 Ch49 写前差额。§IV-A 明确为 22 nm 综合/行为模拟及基于 2080 Ti 的 AccelSim；将表中“实际 MAC 时序”限定为“目标 MAC 的建模时序，需时序能力及可切换时钟域”，不暗示实卡已部署。现章已有位宽/布局到 kernel；只补可实现时码值也是时序成本输入。 |
| #99 [Typographical Errors](https://arxiv.org/html/2502.19669v1) | 通过，`仅报告`，须保留 App. Table 6 反侧：随机与选定头在若干模型都使准确率近崩而难区分，不能把选定头强于随机泛化给所有 Llama/Gemma/Qwen；神经元和头对照分开。 |
| #106 [FOReCAst](https://arxiv.org/html/2502.19676v1) | 通过，`仅报告`。定量点误差与 CRPS 的排序可反转；布尔、时间和数量各用相应人口及量尺，保知识截止风险。 |
| #109 [Video Frame Selection](https://arxiv.org/html/2502.19680v1) | 通过，`仅报告`。§3.3 的时间信号读的是候选字幕；T4 同 reader 下训练 selector 胜 uniform，但低于直接用空间加时间标签，不能称蒸馏完全保留 teacher 或冻结 reader 带来净时延。 |
| #127 [Listwise Distillation](https://arxiv.org/html/2502.19712v1) | 通过窄证据及 Ch76 写前差额；T3 给 BGE/DL20 的 40.6→39.5/44.8 和 74.2→70.7/75.9，也有 GTE 反侧。现文是指定 reader 的效用监督，这里是相关性重排教师：只补目标域教师正控、原 retriever 与专域适配的召回反退，不用相关性等同读者效用。 |
| #143 [R1-T1](https://arxiv.org/html/2502.19735v1) | 通过，`仅报告`。FLORES-101 T2/T3 分别列已训、未训语言的自动评价，不外推医疗和法律领域的语义保证或普遍无遗忘；该边界保留。 |
| #150 [HaLoRA](https://arxiv.org/html/2502.19747v1) | 通过噪声模拟、`TRAIN-LORA` 窄写前差额；T2 的 21.7/15.8 是原 LoRA 对自身干净结果的下降。只补混合介质条件下保持固定底座与可更新分支的独立交付验收，不称芯片实测、寿命或普遍不宜合并。 |
| #161 [EdiText](https://arxiv.org/html/2502.19765v1) | 通过，`仅报告`；仅 Enron 情感编辑 T3 及正常编辑控制。Hamming 距离与情感分类是两指标，不给原意保真，不采用其他方向或实施细节。 |
| #168 [InPK](https://arxiv.org/html/2502.19777v1) | 通过，`仅报告`。§3/T6 把属性词、反复使用、文字到视觉投影分开；只在受测 CLIP 分类报告 base/novel 和 HM，不吞并跨数据集 16-shot 口径或称全 VLM 通用。 |

#87 OFT 另预核 [v1 Table I](https://arxiv.org/html/2502.19645v1)：同输入（第三人称图像＋指令）下，OpenVLA 76.5%、加入 PD/AC 90.2%、再用 continuous-L1 95.3%；97.1% 是包含额外观测输入的完整配置，不能将全部增益归解码或动作块。只有修正人口后才继续其正式证据验收；本节不把未入表项计作已签。

**#50 LORENZA 指标更正复查：通过。** [A 作者稿](./ARXIV_AUTHOR_A.md#50-lorenza-v1)第 104 行和[日报证据段](../../01/README.md#lorenza-v1)第 128 行均已更正为 [v1 Table 3](https://arxiv.org/html/2502.19571v1)的 350M、H200/C4 对照：LORENZA 18.87、GaLore 18.95，并保留更低的 Full-Rank 18.80。1B 后续任务和 7B Table 4 均单列；1.24G/1.22G 未当整机峰值或吞吐。关闭上表原指标绑定问题，不签 Ch28 写后或其他条目。

## B 批第三次证据回执

- **#215 [C-Drag v1](https://arxiv.org/html/2502.19868v1)：标准证据通过，`仅报告`，指标范围须修正。** 回读 New 榜完整题摘和 v1 §3–5：把指定 drag 与其他物体的候选轨迹分开，再用这些轨迹条件化良性视频生成。Table 1 是 72 视频、711 条经检查的标注轨迹。Eq. 3 是所有评估中的**移动物体**在相应帧的二维位置欧氏偏差均值（越低越好），不是只算未被控制但受影响的物体，也不是 FID/FVD。Table 2 的 46.47、71.50、72.09 分别为完整 C-Drag、DragAnything、DragNUWA；Table 4 另有同 DragNUWA 起点的只加推理模块 67.13，不能把完整路径与基线的全部差值归给单模块。保留感知、轨迹与生成各阶段开销，不授机械控制、物理正确或线上性能。
- **#216 [MMKE-Bench v1](https://arxiv.org/html/2502.19870v1)：标准证据通过，`仅报告`。** 回读 New 榜完整题摘及 v1 §3–5。Table 3 明确是 BLIP-2、SERAC、**单次编辑**，实体（I-Loc/I-Gen/Port）99.69/20.49/19.76，视觉语义 99.16/17.96/3.81；高 locality 只反映无关输入保留，不是编辑成功或泛化的比例。作者统一用 token-level editing accuracy；序列组在连续编辑后只回测第一条知识，不能改称所有历史保留。合成／人工核改题库只做静态评估，不作为在线个人资料更新、权限或真实用户回归保证。未复现实验。

## B 原正式候选剩余项收尾

按六个 New 榜完整题摘及 [B 作者稿](./ARXIV_AUTHOR_B.md)、[实际日报](../../01/README.md) 对照固定 v1。五条 6 分项只核标准审阅所需的问题、机制、直接对照及失败边界，不扩大到附件或实现；#315 补足既有日期签收之后的必要证据与 Books 判断。

| 榜位 | 独立结论与 Books 处置 |
| --- | --- |
| #211 [RingAda v1](https://arxiv.org/html/2502.19864v1) | 标准证据通过，`仅报告`。§III 的 initiator 拥有当前样本和 head loss，激活沿环转运，反向只到最低层已解冻 adapter 的拥有者。无需反传的是本轮全部冻结的前段；更新段仍遵循其前/后向顺序，下一批可在未更新处等待；没有跳过 encoder 前向、所有传输或给任意放置无陈旧性保证。§IV/Fig. 3 的 mBERT/SQuAD 是 RTX3090 四次运行及 trace-based 模拟，不是移动节点实装。该特例不改变 [Ch38 的路径与参数版本责任](../../../../../books/part-04-training-system/38-pipeline-parallel.md#异步-pipeline去掉-bubble-会把成本移到参数版本)。 |
| #228 [Order-Centric Augmentation v1](https://arxiv.org/html/2502.19907v1) | 标准证据通过，`仅报告`。§§4–6/Tables 1/2/4：前提重排与答题步骤依赖 DAG 是不同训练臂；LLaMA3-8B-Instruct 的 RuleTaker shuffled 比较 68.65→80.15% 是 Vanilla SFT/前提增强，78.80→82.70% 是 CoT SFT/答题步骤增强，不合并基线。FOLIO shuffled 的 DAG 76.85% 对随机步骤 69.21%，LogicNLI sequential 则有随机步骤 45.20% 高于 DAG 43.80% 的反侧。四个 epoch、每数据集单独训练并加入额外样本，等 epoch 不等样本或训练量；自动抽取依赖不保证忠实。保留逻辑任务局部结果，不据此改通用数据增强规则。 |
| #259 [SAE Answerability v1](https://arxiv.org/html/2502.19964v1) | 标准证据通过，`仅报告`。§3–4/Figs. 2–3、6 确认 Gemma 2 IT、Gemma Scope 131K 宽、第 20/31 层末 token，默认用平衡 SQuAD 2K 选 1-sparse/readout 并与 residual probe 比；Fig. 3 的第 31 层 pre-activation 对照中，组合提高域内表现，但 OOD 没超过最好的单特征，换 BoolQ 选点也可退步。不同域仍有可读特征，不等默认选法稳定找得到，也不等模型实际使用它拒答。[Ch5](../../../../../books/part-01-worldview/05-what-neural-networks-learn.md)的读出与因果使用区分不变。 |
| #311 [Collab-Overcooked v1](https://arxiv.org/html/2502.20073v1) | 标准证据通过，`仅报告`。§4–5/T2/Fig. 3：两角色隔离资源且任务知识不对称；10 模型、30 任务、6 难度，每任务 10 次，时间阈值系数 1.5。GPT-4o 的 Level 1/5 分别是 SR/PC 94.00/85.92 与 2.00/29.13；PC 是受规则定义的进度完整度，不是成功率。Fig. 3 的协作发起/响应为另两量尺，不与 SR/PC 累加；最少协作动作与可用步数同时变化，不能把难度差单归通信或模型规模。仅保留游戏诊断，不另立生产协同 KPI、权限或规模阈值。 |
| #333 [Concise Reasoning v1](https://arxiv.org/html/2502.20122v1) | 标准证据通过，`仅报告`。§3–5/T2 的 8 路 few-shot 条件＋8 路默认采样是**训练数据生成的候选条数**，与 16 路 Naive BoN 配平，不与零样本配平。五模型的后续评测 GSM8K 76.24%/160.59 token 对零样本 78.06%/241.87，MATH 47.52%/384.43 对 46.40%/480.37；若报告等候选对比，应另用 Naive BoN 的 77.12%/214.22 和 47.64%/433.26。训练按题取最短正确路径、剔除没有正确候选的题；这些长度不是造数成本、推理时延、一般准确率保持或停止规则。 |
| #315 [LongRoPE2 v1](https://arxiv.org/html/2502.20082v1) | 必要证据与 `仅报告` 通过。§3.2–3.3 的 needle PPL 只计与远处检索相关的答案 token，随后原 RoPE 短文段内 mask / 重标长文段混训；高索引 RoPE 维度欠训是该设置的解释，不是普遍因果。§4.1/Table 1 是 64 A100、10B token 的 mid-training（长度桶 3B/3B/4B），作者称 Table 2 的重标对照用相同 mid-training 程序；不是与 LLaMA3.1 的异配方预算等价比较。Table 2 在 Phi3-mini 的 13 个合成 RULER 任务上，128K LongRoPE→LongRoPE2 为 53.71→58.81，**同一表的 4K RULER** NTK/LongRoPE2 为 91.34/90.41，不能称普通短任务的均分。若需说明普通短任务相对原 checkpoint 的反侧，Table 4 的 Phi3-mini 63.2→61.7、LLaMA3-8B 56.5→55.7 才是对应均分。不把 128K 合成分数当所有自然长文有效、跨配方等质量提速或成本倍数。[Ch22 已区分可接长度与目标任务有效长度](../../../../../books/part-02-model/22-long-context.md#effective-utilization-为什么不能由长度推出)；这组局部配方不改变该选型及短/长回归规则，不写 Ch22/Ch13。日期结论不重开。 |

此处收尾只覆盖这六项；未接手 B 追加六篇，未重试 #185 的外部访问挑战，不代签其他角色或日报整体验收。未运行实验或增加 Books 改动。
