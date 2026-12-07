# 2025-04-17 Daily：官方公告与首批准入

作者范围仅北京 2025-04-16，自 `2025-04-15T16:00:00Z`（含）到 `2025-04-16T16:00:00Z`（不含）。本文件不是独立复核。不查混元、不用 Catchup，不扩成 Weekly。

## 原榜实际回放

- [2025-01-06 官方日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)确认为工作日美国东部 20:00 发布，EDT 与 UTC+8 相差 12 小时。按实际列表确认公开日，不按提交日或猜快照时钟。
- [Availability](https://archive.org/wayback/available?url=arxiv.org%2Flist%2Fcs%2Fnew&timestamp=20250416050000) 与 [CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20250416&to=20250416&output=json)只定位。[01:49:31Z 原样回放](https://web.archive.org/web/20250416014931id_/https://arxiv.org/list/cs/new)实际页头仍是 Tuesday, 15 April 2025，排除。[04:51:46Z 原样回放](https://web.archive.org/web/20250416045146id_/https://arxiv.org/list/cs/new)取到 2,481,979 bytes，SHA-256 `c19149255a7c0a4778a3588875dbcfb68a9fe440b426a8271ef46f59a342bf31`，页头为 Wednesday, 16 April 2025。正文显示 436 New、57 Cross、319 Replacement；结构化提取 812 个唯一 arXiv ID。未声称全榜初筛或审阅。
- 先用 KV/长上下文、推理调度、MoE/SSM、训练与对齐、生成与世界模型、Agent/检索等题名语义定位；已读下表七个完整原榜题摘。其余线索只留主题与具名续查，未入候选；在 New/Cross 做有界类目补检、Replacement 只查有影响信号。

## 首批独立准入交接

| 位次与精确版 | 拟分与准入理由 | 证据需保留的反侧 |
| --- | --- | --- |
| #37 [H3AE](https://arxiv.org/abs/2504.10567v1) | 3+3+2=8。视频 AE 是扩散训练/生成的可学习接口；重新分布计算、共享 T2V/I2V AE、替换重构目标，可能改变潜空间压缩与落地解码的选择。拟 `MULTIMODAL-REPRESENTATION`。 | 核同压缩率和训练规模损失对照、潜空间端到端 DiT 反侧、移动端 AE 而非整条生成链。 |
| #48 [Better Estimation of the KL Divergence Between Language Models](https://arxiv.org/abs/2504.10637v1) | 3+3+2=8。从采样序列的对数比改为对当前前缀的条件 token KL 做 Rao–Blackwell 化；会改变对齐与评估在方差、全词表代价之间的选择。先比 Ch31/Ch32 的唯一 owner。 | 方差及无偏的条件、估计值与梯度分开，受限情感微调非任意 RL，实核全词表成本及对照。 |
| #90 [HELIOS](https://arxiv.org/abs/2504.10724v1) | 3+3+2=8。早退跳层不等释放显存；以样本探测同时决定驻留深度与模型，在线重测需求，改变批量/延迟/质量边界。拟 `INFER-SCHEDULING`。 | 核实际运行范围/模型、所用 SLO、选型漂移、探测/装载/切换开销与不止一个独立分母。 |
| #379 [Seedream 3.0](https://arxiv.org/abs/2504.11346v1) | 3+3+2=8。同族 [Seed 官网 04-16 技术发布](https://seed.bytedance.com/en/seedream3_0)，不把官文和 arXiv 分为两篇。主张按 resolution 变化调整时间步条件，再单独核加速目标，改变多分辨率扩散训练与推理选择。拟 `MULTIMODAL-GENERATIVE-PARADIGMS`。 | §级核混合分辨率、时间步和蒸馏取舍；2K 输出不等所有分布都可保真，4–8× 先核比较对象、步数和延迟定义。 |
| #407 [Group-Aware SSM Pruning](https://arxiv.org/abs/2504.11409v1) | 3+2+2=7。注意力/FFN 剪枝不能省掉混合模型的 SSM 状态接口，按结构分组保住状态映射并联合恢复训练。拟 `MODEL-LONG-CONTEXT`，与部署 owner 比差。 | 核组/轴实际约束、同参数与同恢复成本对照、长上下文和硬件反侧，不把 token/吞吐比当完整训练节省。 |
| #77 [MACE 训练优化](https://arxiv.org/abs/2504.10700v1) | 代表范围排除。完整题摘的可核增量是变长 3D 分子图在 MACE 中的调配与对称张量收缩，不把其专用图/算子和倍数移植至 LLM 工作负载；AI for Science 暂缓。 | 不否定其领域工程贡献，不扩查会议。 |
| #220 [Japanese Medical KG-RAG](https://arxiv.org/abs/2504.10982v1) | 代表范围/贡献排除。小模型接现有 KG-RAG 的有限负侧只落在日语医疗 QA 和外源匹配；保留这个反侧，不拿它否定通用 RAG，也未见新的检索接口或同预算可移植比较。 | 不作临床结论，不把负结果本身当排除理由。 |

请非作者校准以上五项及两个代表排除的日期、贡献与最低证据深度。作者并行继续机构来源和有界主题筛选；首批准入通过后再据精确原件正式落证，不代签。

## 第二批主题补检与准入

同一原榜结构化提取 `Subjects`，定位 CL/LG/AI、CV/RO、DC/OS/PF/AR/PL、IR/MA 四组（可重叠）。New / Cross 的相应分组有 212/34、150/8、23/1、29/0 个标题位置；这些是过滤入口大小，不是逐项题摘或审阅数。实际用近义主题 `serving/early exit/memory constraint`、`diffusion cache/feature reuse`、`sparse retrieval/distributed RAG`、`process reward/rejection/validator` 补查。读到下列具体项，尚不声称关闭所有研究主题。下列七项交独立准入，可与首批分开核。

| 榜位与精确版 | 拟分与准入 | 审阅反侧 |
| --- | --- | --- |
| New #34 [ActPRM](https://arxiv.org/abs/2504.10559v1) | 2+2+2=6。把 process 标签的昂贵 teacher 调用放到当前 PRM 不确定的数据上，决定何时标注和更新，不只是固定过滤常数。拟 `TRAIN-DATA`。 | 核同标签预算/同样本、初始模型与动态筛选、后续 1M 轨迹筛选别混入前一轮因果。 |
| New #135 [CSPLADE](https://arxiv.org/abs/2504.10816v1) | 3+2+2=7。因果语言模型用于可倒排 learned sparse retrieval，先适配稳定训练，再核不同双向信息构造及索引/量化。拟 `AGENT-RAG`。 | 核模型范式与 token pooling、索引大小和 query 侧运行成本，不能凭同参数规模推线上吞吐。 |
| New #317 [DRAGON](https://arxiv.org/abs/2504.11197v1) | 3+3+2=8。端云各用本地文档做生成，再适配网络条件批量同步；改变知识驻留与通信边界。v2 的提交是 `04-16T03:32:23Z`，不当本榜 New v1 的正文。拟 `AGENT-RAG` 与 `INFER-SPECULATIVE-DECODING` 二比一。 | 只核可见交换的数据与信任条件，原文质量/延迟相对中心化的比较须回到同模型和网络；不输出隐私保证或绕过流程。 |
| New #364 [WAIT / Nested WAIT](https://arxiv.org/abs/2504.11320v1) | 3+3+2=8。以动态 KV 预算和多阶段请求的 fluid 上界决定接纳；已知/未知输出长度需不同 admission。拟 `INFER-SCHEDULING`。 | 核重流量、分布与 oracle 假设，压测与理论口径分开；A100/Llama-7B 与 baselines 的公平边界。 |
| New #376 [Reinforce-Rej](https://arxiv.org/abs/2504.11343v1) | 3+2+2=7。用 RAFT 与 GRPO 分项比较，问同组全错/全对删去的是何种训练人口而非一项归一化魔法。拟 `TRAIN-GRPO`。 | 核采样、prompt/response、更新轨迹和 KL 约束；不把有限任务的消融归因为普遍 GRPO 收益。 |
| New #397 [RankAlign](https://arxiv.org/abs/2504.11381v1) | 2+2+2=6。比较候选答案整体排序的自我一致性，而不只测首选答复自评，同模型生成/验证可因此重新划分。拟 `PLATFORM-EVALUATION-SYSTEM`。 | 核候选如何生成、排序相关与正确率的边界以及跨任务持出。 |
| Cross #443 [AB-Cache](https://arxiv.org/abs/2504.10540v1) | 3+2+2=7。扩散特征做历史外推而非静态重用，可能改变跳步的数值误差与 cache 成本。拟 `MULTIMODAL-GENERATIVE-PARADIGMS`。 | 核求解器阶数/步长假设和 FLUX 等可用对照，FLOPs 不代端到端；不访问已暂停的混元来源。 |

## 具名后续与去重边界

- #254 Meta Motivo 的同题 [2024-12-12 作者论文入口](https://ai.meta.com/research/publications/zero-shot-whole-body-humanoid-control-via-behavioral-foundation-models/)与[该日发布](https://ai.meta.com/blog/meta-fair-updates-agents-robustness-safety-architecture/)实有同核心前后向表征与 whole-body 控制；不把 04-16 榜重复作首发。#356 [Meta 04-14 作者论文页](https://ai.meta.com/research/publications/autoregressive-distillation-of-diffusion-transformers/)带可见题摘及 Download the Paper，和[官榜 v1](https://arxiv.org/abs/2504.11295v1)同作者，均披露 ARD 轨迹历史、逐 token 时间表示、block causal mask、仅低层读历史；不把 04-16 作为该原件首发。无本窗实质新事件，不挪写 04-14 归属。
- **#560 System-1.x v1→v2，非重要修订。** 实比 [v1](https://arxiv.org/pdf/2407.14414v1) 和 [v2](https://arxiv.org/pdf/2407.14414v2) 的 §4.1/4.2、v2 附录 C。Maze 13.6 states→70.4% valid、27.3 states→96.7%、Blocksworld 工作点及 A* 组合均有旧证据；v2 Fig. 10 的同一 Maze 案例已在 v1 §4.4 Fig. 8，主线只改措辞和位置，不重计 camera-ready。
- **#594 AFlow v3→v4，非重要修订。** 比 [v3](https://arxiv.org/pdf/2410.10762v3) 与 [v4](https://arxiv.org/pdf/2410.10762v4) 的方法/评测以及 PDF 规范化提取：两份均 38 页，第 2–38 页文本一致；首页变化是版号及从 `geekan/MetaGPT` 改为 `FoundationAgents/AFlow` 的项目 URL。不给仓链接更新附会算法或评价变化，未扩大查仓。
- **#616 Tülu 3 v4→v5，非重要修订。** 题注宣称 405B 数据，但 [v4 §8.1](https://arxiv.org/html/2411.15124v4#S8.SS1) 已含，和 [v5 §8.1](https://arxiv.org/html/2411.15124v5#S8.SS1) 文本和数表相同。余处是词拼写、评估表注指向 appendix 和比较符印式小改，未变数据、overlap 数值或安全评估资格。
- **#677 Linear-MoE v1→v2，非重要修订。** 实比 [v1](https://arxiv.org/html/2503.05447v1#S2) 与 [v2](https://arxiv.org/html/2503.05447v2#S2)；§2.1.1/2.2.1 换引用，附录 A.1.2 添 Gated DeltaNet、TTT、Titans 的相关工作，原右乘优先 SP、机制和数表未变。
- **#712 DeepResearcher v2→v3，非重要修订。** [v3 §6.1](https://arxiv.org/html/2504.03160v3#S6.SS1)多两句解释既有训练曲线中性能与调用数增加，附录 A.3 新披露 QA 计划提示；[v2 §6.1](https://arxiv.org/html/2504.03160v2#S6.SS1)与 v3 同训练/取证机制和实验值，§5.2 重新指向 A.3 不能当新增 judge 协议或新实验，不重复计。未摘录提示或执行路径。
- **#779 InternVL3 v1→v2，非重要修订。** [v2 §3](https://arxiv.org/html/2504.10479v2#S3)加“多数使用 VLMEvalKit”、不指明哪几项变更；比 [v1 §3](https://arxiv.org/html/2504.10479v1#S3) 各小节，主结果、GUI 比率及消融未变，其它为引用编号。该文献归属说明不证明换了配置或可新增结论，不重复计。

### 第三批只交准入

下列是已看实际差额或完整题摘的准入请求，**不**进入 README §3/§4 或正式 EVIDENCE，等不同作者通过后才写。前面的六个修订排除与两个窗外去重请一并核停止点，不必重读无关全文。

| 榜位、精确版 | 准入差额/最低范围 |
| --- | --- |
| Repl. #528 [Bonsai v2→v3](https://arxiv.org/html/2402.05406v3#S3.T1) | 重要修订仅由 v3 Table 1 支持，不重评家族分：FP16 的 14GB 仅权重 vs B=1/4096 约 20GB forward，不是等协议峰值实测。[v2 App. C Table 12](https://arxiv.org/html/2402.05406v2#A3.T12)已并列 1.58×、19.47、8.89，v3 Table 2 为旧数的主表复列，不算新证据。 |
| Repl. #708 [ModelSwitch v2→v3](https://arxiv.org/html/2504.00762v3#S5.SS0.SSS0.Px1) | 拟**重要纠错**。§5 Eq. (2) 从旧式改成首停概率和，同时声明最后必终止；印式仍没乘停在第 i 轮时已付的 i 轮采样，一般化简为 `K/n` 而不等真实期望。拟仅核固定预算阶段的可复算反侧/条件式，排除论文理论倍率，不能倒推实际代码或完整 token/时间。 |
| Repl. #714 [Nemotron-H v2→v3](https://arxiv.org/html/2504.03624v3#S5) | 重要修订。v2 已有三阶段粗述和 512k/32k 上限；v3 §5 新披露短样本拼接、回指 turn、主题相关分段，以及 stage 2 用 stage 1 会话做原 32k 扩展。§6 改列 56B/47B/8B base 两种资产入口，不作全模型可用性、精确部署事件或新 RULER 结果。 |
| New #417 [DSKD-ETA v1](https://arxiv.org/html/2504.11426v1#S3.SS2) | 拟 3+2+2=7（若按同系列重要扩展则不重复评分）。[2024 v3 §3](https://arxiv.org/html/2406.17328v3#S3)已双投影共享 head，异词表靠跨模型 attention；本版 §III-B/C 改为只在精确匹配位置蒸馏并加学生采样训练，具名机制差额可核。比较覆盖率、未匹配位置与 on/off-policy 成本，不把双投影算新。 |
| New #52 [ReDis v1](https://arxiv.org/abs/2504.10647v1) | 拟 2+2+2=6。把 few-shot 规范从语义捷径移向潜在规则，用教师蒸馏、增强和筛选，核四个归纳任务上的真对照与简单 prompting；不以某些任务超教师签能力无界。 |
| New #185 [Cross-Lingual Context Retrieval v1](https://arxiv.org/abs/2504.10906v1) | 拟 2+2+2=6。分上文语言、问题语言与 post-training，分析上下文读出而非外部索引；核测试 oracle 与内部阶段分析是否隔离规模/训练，留下同语言及持出边界。 |
| New #230 [ReZero v1](https://arxiv.org/abs/2504.11001v1) | 拟 2+2+2=6。显式把首次取证失败后的 retry 行为放到训练信号，改变何时放弃；只核同检索预算/相同 verifier、误重试和额外工具调用承诺，不以摘要 46.88/25 跨配方外推。 |

### 本轮具名范围排除

- **#413 [Embodied World Models v1 §4.2](https://arxiv.org/html/2504.11419v1#S4.SS2)。** 原题摘和决定范围的架构图 15/GRU 输入输出：3×3 局部观察与保留 hidden state 更新，动作头在四方向选择，下一观测由真实迷宫返回；CCA 与状态干预检查表征参与局部导航，不测试独立可调用的 action-conditioned 环境转移、状态预测或 imagined rollout。按主线增量排除，不认为循环隐藏状态不能学空间记忆，也不否定论文的干预结论。
- **#249 / #305 / #350 防御限定停点。** 本轮只定位三个原榜 v1 摘要中的防护范围：#249 `2504.11038v1` 未提供可采防御机制或对照；#305 `2504.11168v1` 有检测器测试与防御提示，但没有可由本次安全范围采用的替代防护评估；#350 `2504.11281v1` 只留 GUI 欺骗风险需独立验证的防御线索，无可采保护承诺。三者不入正面安全证据、不记概率、工具或复现流程；仅当取得独立防御原件/对照时定点重开。请不同作者仅核这份防御处置范围，不查攻击方法。

**续跑停点：** 第三批已获[独立准入](INDEPENDENT.md#kl-修后证据ch32-写前与第三批准入)，七项[作者正式证据与 Books 比差](EVIDENCE.md#第三批七项)已落盘。#417 按作者附录 A 为同家族重要扩展，不重计分；#230 只采「第二次及以后搜索、最终答复标签完整才给奖励」，不再使用首次失败独立判别/预算收益作判断。上面排除不改至正面正文；日级仍核实际停止点。未恢复的历史目录和访问限制另见 SOURCES。
