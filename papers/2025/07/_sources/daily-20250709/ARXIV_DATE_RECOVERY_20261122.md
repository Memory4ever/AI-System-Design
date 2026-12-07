# 2025-07-08 BJT：arXiv 具名日期恢复

检查时间：2026-11-22T19:00:56+08:00。作者记录，等待新增事实独核。范围只限本日报已提出的日期缺口与相邻榜单日期正控，不检查邻日候选池，不使用 Catchup。

## 入口、边界和日期口径

- [Wayback Availability，目标 20250708140000](https://archive.org/wayback/available?url=arxiv.org%2Flist%2Fcs%2Fnew&timestamp=20250708140000) 返回 status 200、timestamp `20250708140244`。直读[未改写的原榜单](https://web.archive.org/web/20250708140244id_/https://arxiv.org/list/cs/new)，SHA-256 `2878f46cee9ef7cf1f38dbebc90c4dfc52d7219a99bcdadd17a22f7058767e36`。结构化提取 `h3` 区块及 `a[title=Abstract][id]`：原页标题 Tuesday, 8 July 2025；New submissions 1161/1161，2507.02865 至 2507.05260；Cross submissions 149/149；Replacements 在首 2000 条停止，显示前 690/733。只以具名 New submissions 交集恢复日期，不把榜单规模当筛选数，不以替换区或不在所取分页的材料断言无事件。
- 用[适用的 arXiv 公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)、2025-07-06 deferred mailing 和已核精确 v1/同 DOI 最晚界复算：周一 20:00 EDT 是周二 08:00 BJT；榜单标签 July 8 与 03211、05260 正控一致。Wayback 捕获时刻比公告晚，不是论文公开时刻。此前有效的联合日期判断不改写。
- [前榜单捕获](https://web.archive.org/web/20250707135055id_/https://arxiv.org/list/cs/new)（只核边界）：页面标题 Friday, 4 July 2025，New submissions 386/386，末项 2507.02864，说明 7 月 7 日 UTC 的捕获仍显示节假日前榜单，不能以捕获日期归属。
- [July 9 对照捕获](https://web.archive.org/web/20250709140344id_/https://arxiv.org/list/cs/new)：Wednesday, 9 July 2025，New submissions 449/449，起项 2507.05261；05261/05281/05300 三个具名对象都在 New submissions，不在 July 8 New 区。[July 10 对照捕获](https://web.archive.org/web/20250710135918id_/https://arxiv.org/list/cs/new)：Thursday, 10 July 2025 的 New submissions 390/390 中含 06261。公开日与目标不同，保留路由，不迁移报告，不读取邻日队列。

## 具名恢复结果

| 既有身份 | 原榜单位置 | 日期解决到哪一层 |
| --- | --- | --- |
| 2507.02871 ZettaLith、2507.02917 EST、2507.02944 Beyond Parallelism、2507.02946 Temporal Search、2507.02957 CS-VLM | July 8 New submissions | arXiv v1 公告日已找到；EST 另有可定年且同核心的早期 HAL 版本，见下，不入本日首次候选。 |
| 2507.02978 Infinite Ladder、2507.02985 GRF、2507.02997 Egocentric Instructional Video、2507.03015 DIVBENCH、2507.03069 ARF-RLHF | July 8 New submissions | arXiv v1 公告日已找到，原评分与准入限定保留；必要层及 Books 单独处理。 |
| 2507.02909 GSOP、2507.03054 LATTE、2507.03019 LookBack | July 8 New submissions | 不恢复到首次公开候选：[原作者记录 §51](RESEARCH_20261115.md#L1635) 与既有独核已经找到更早的同核心作者原件。 |
| 2507.03114 Symbiosis of Computation and Communication、2507.04456 BiVM、2507.04976 Answerability | July 8 New submissions | 只解决 arXiv 公告，不解决同题 ISPASS、IEEE、ICLR 正文更早公开或当窗新增命题；继续隔离，重开条件进日报。 |
| 2507.05261、2507.05281、2507.05300；2507.06261 | July 9 New submissions；July 10 New submissions | 分别为 2025-07-09、2025-07-10 BJT 的 arXiv 公告，排出本日，不等于已核邻日全球首公开。 |

同核心早发、已撤回、重要修订及其他独立判断仍以 [原作者记录](RESEARCH_20261115.md) 和 [R150 及上游独核](REVIEW_20261115.md#L1379) 为准。

### 原榜逐项定位

重新直读 [20250708140244 回放](https://web.archive.org/web/20250708140244id_/https://arxiv.org/list/cs/new)，解码后 5,944,329 字节，SHA-256 与上文一致。原页页眉 `Showing new listings for Tuesday, 8 July 2025`；下列位置是 `New submissions (showing 1161 of 1161 entries)` 起、`Cross submissions` 前 `a[title=Abstract][id]` 的一基行序。每项原 href 为 `/abs/<ID>`；只能证明该 ID 的 arXiv 新稿公告，不推断更早正文的有无。

| 位置 | 原榜 ID | 位置 | 原榜 ID |
| --- | --- | --- | --- |
| 7 | 2507.02871 | 32 | 2507.02917 |
| 54 | 2507.02944 | 56 | 2507.02946 |
| 59 | 2507.02949 | 67 | 2507.02957 |
| 84 | 2507.02976 | 85 | 2507.02977 |
| 86 | 2507.02978 | 91 | 2507.02984 |
| 92 | 2507.02985 | 96 | 2507.02990 |
| 102 | 2507.02997 | 114 | 2507.03010 |
| 118 | 2507.03015 | 135 | 2507.03038 |
| 145 | 2507.03051 | 146 | 2507.03052 |
| 156 | 2507.03069 | 164 | 2507.03114 |
| 804 | 2507.04456 | 1047 | 2507.04976 |

## 本日来源增量复查

- 主会话直接取得并解析 [arXiv 官方榜单保存件](https://web.archive.org/web/20250708140244id_/https://arxiv.org/list/cs/new)：New 1161/1161、Cross 149/149、Replacements 690/733；`02865`、`05260`、`02944` 在页，`05261` 不在。恢复的是原榜及边界，不把 1161 条当逐项审阅数，也不把截断的替换区当完整。沿旧日范围继续核真正相关的遗漏线索。
- [OpenAI 历史 Research Index](https://web.archive.org/web/20250712032550id_/https://openai.com/research/index/)回放 200，首项 06-18。解析 [官方 RSS](https://openai.com/news/rss.xml) 的 `pubDate` 并转北京时间，在 07-04～13 的可见新闻中只见 07-08 15:00 [AFT 合作](https://openai.com/global-affairs/aft/)及 07-11 政策。读 AFT 原文为教育资源与培训，不是有机制证据的新发布；RSS 不替完整 Research 目录。
- [Anthropic Research](https://web.archive.org/web/20250710032352id_/https://www.anthropic.com/research)回放 200，正文仅入口和部门简介，没有可枚举的历史研究列表。[News](https://web.archive.org/web/20250710051047id_/https://www.anthropic.com/news)回放 200 且正文夹在 07-07 政策和 07-09 教育集成、LLNL 合作原件之间；只关闭该 News 切片，不代替 Research。
- [DeepMind Publications](https://web.archive.org/web/20250707153550id_/https://deepmind.google/research/publications/)回放 200，实际列出 217 条精选论文，首项是 06-20 AuPair；抓取时间 `2025-07-07T15:35:50Z` 在窗前。[DeepMind News 第 6–7 页](https://deepmind.google/blog/page/7/)跨六月与七月，边界中的 [MedGemma 原文](https://research.google/blog/medgemma-our-most-capable-open-models-for-health-ai-development/)为 07-09，不是 07-08。可用目录不证明所有独立论文都可按日枚举。
- [Meta Blog](https://web.archive.org/web/20250709082434id_/https://ai.meta.com/blog/)回放 200，实读 06-27 Seamless Interaction 与旧条目；[第四页](https://ai.meta.com/blog/?page=4)跨过目标日。既有 Publications 分页覆盖单独保留，不把精选博文当论文全量目录。

### 替换与专名定点补检

以本日原榜可见的 New/Cross/Replacement 三段为输入，仅用模型训练与运行相关的同义专业名词（例如 expert parallel、speculative decoding、KV cache、CUDA / kernel、权重同步）寻找既有日报和本日证据记录未列 ID，得到 10 条，随后用原件而非词面判断；这不覆盖尚未恢复的 43 项替换，也不重新逐篇审全榜。

- New 的 [2507.03221v1](https://arxiv.org/html/2507.03221v1) 先过滤 router 输入，再做普通 Top-3。v1 §4.2 无专家均衡约束，两个 2 层、宽 50 的 WMT 子集试验计量的是小模型归一损失，并未实测路由负载或资源；§6 把均衡列为后续设想。初筛排除：现有增量不足以改变专家选择、负载均衡或系统开销的设计判断，不按题名收作专家专门化或 EP 证据。
- New 的 [2507.04123v1](https://arxiv.org/abs/2507.04123v1) 所示差额限于固定驾驶检测任务的端侧感知设计；[2507.04631v1](https://arxiv.org/abs/2507.04631v1) 所示差额限于固定深度任务的视觉基础模型适配。现有题摘所述增量未改变基础模型训练或系统设计选择；不以缺少跨域评测本身排除小实验。Cross 的 [2507.05190v1](https://arxiv.org/abs/2507.05190v1) 主要是量子电路分类；不因 MoE 名称收入。
- Replacement 的 [CAOTE v2](https://arxiv.org/html/2504.14051v2) 与 [v3](https://arxiv.org/html/2504.14051v3)：逐格结构比较 10 张表一致，正文主要改名、写法及引用；仍为 attention output 贡献下的同一 KV 淘汰问题，没有新实验/部署机制证据。`HPCTransCompile` [v1](https://arxiv.org/html/2506.10401v1) 与 [v2](https://arxiv.org/html/2506.10401v2) 4 张表一致，已定位正文改动限于介绍的实验文字，不形成同核心重要修订。`MENTOR` [v2](https://arxiv.org/html/2410.14972v2) 与 [v3](https://arxiv.org/html/2410.14972v3) 的章节/附录标题及比较到的正文段落、表格均无变化，不因版本号重收；不宣称图片字节或代码相同。
- `VocabTrim` [v1](https://arxiv.org/html/2506.22694v1) 与 [v2](https://arxiv.org/html/2506.22694v2) 五张表一致。Euclid 独立对比 §3、§4.1–4.2 及 v2 A.3；新增主要是 [FR-Spec](https://arxiv.org/abs/2502.14856v1) 的同机制归因，已有的校准语料和两类 drafter 没有新对照，不重列候选。`Sequoia` [v2](https://arxiv.org/html/2402.12374v2) 与 [v3](https://arxiv.org/html/2402.12374v3) 的 arXiv 文本确有二维接受率、限制段与实验变化；但追到 [NeurIPS 2024 官方正文 §3.1.1、附录 F.1.1 / Algorithm 4](https://proceedings.neurips.cc/paper_files/paper/2024/file/ea1f5f0878d43ff4fb8bf64ef4a2326c-Paper-Conference.pdf)，已含 `P[depth,b]`、offload 新模型与限制。两份 offload 数字也不是同模型/同负载变化。故不把较晚 arXiv 替换当该机制首次公开，不更改旧日期或书稿。
- `Deep Autoregressive Models as Causal Inference Engines` [v2](https://arxiv.org/html/2409.18581v2) 与 [v3](https://arxiv.org/html/2409.18581v3) 重组统计与因果段，增加棋类分析与附录 E 的半合成 IHDP 比较。原[期刊 03-30 当期发布提要](https://groups.google.com/g/tmlr-announce-weekly/c/Pk_H7AA6vTU)已披露给定图的序列化、干预推断和三类主实验，不因 arXiv 替换重列核心。附录 E 的二值动作、有限协变量和 ATE 误差对照支持一个窄工作点，因果森林均值更低；它未放宽已知 DAG、已观测混杂与 overlap，也没有把预测等同于干预识别。题名、附录扩充及 07-18 的正式出版通知不改变本窗的可采用知识，不写 Books；不把月度正式出版日期当精确首发。

### EST：原日期缺口已恢复到可定年早正文

[HAL 精确 v1 详情](https://hal.science/hal-05080235v1)（SHA-256 `fcd29ac830aedceb2cf501970b28331faba1474c891d886f2dc5c4a819ed2d16`）确列题名、Yannis Bendi-Ouis 和 Xavier Hinaut、`citation_online_date=2025/06/05`，Versions v1 同日。页面的 `citation_publication_date=2025/05/15` 不采为已核首次公开。API 以 `halId_s` 默认回当前较新版 v3，不覆盖精确 v1 网页。成功读取页面真实链接的 [HAL 精确 v1 PDF](https://hal.science/hal-05080235v1/document)（SHA-256 `a8805e775ed1d21185e91e08ab23c15d1d50d3d346e0b5165ca3a4f3c03a7bc3`），不使用无版本后缀的 meta PDF。PDF 封面同历史版本号，正文明确相同 fixed-size memory、并行 reservoirs、可训动力学超参、注意力读固定状态与 STREAM 对照。PDFKit 文字层去掉 HAL 封面和 arXiv 页首后逐页比较 31 页；29 页收敛为相等，另两页只是参考文献分页差，拼接并去页码后相等。结论只及核到的正文文字和拟采用命题，不声称图像逐像素/文件字节一致。主会话复取版本页日期与分别来自 HAL/arXiv 的本地精确 PDF（arXiv SHA-256 `8d8de47e6ba57561db279dfe4f70a8c5d2645cf766615977a0000060846ec67f`），独立对齐 32/31 页并复算归一比较：三处原始差异是正文首张的 arXiv 侧签及两页参考文献的页码位置，未触及机制或对照。维持 July 8 没有新事件，不改外日。

### Helix：独立博客事件的历史正控

[当前原页面](https://developer.nvidia.com/blog/asking-an-encyclopedia-sized-question-how-to-make-the-world-smarter-with-multi-million-token-real-time-inference/)和 [Wayback 20250709030743 的同正文](https://web.archive.org/web/20250709030743id_/https://developer.nvidia.com/blog/asking-an-encyclopedia-sized-question-how-to-make-the-world-smarter-with-multi-million-token-real-time-inference/)均保留 `article:published_time=2025-07-08T01:00:00+00:00`，即 July 8 BJT。近窗归档 SHA-256 `114723763e10d015bd27d67c6b135ff75bec8449852613800df0ce4f6ef11c08`；其 `article:modified_time=2025-07-08T23:46:38+00:00`，与当前页更晚改动字段分开。归档正文实际有 attention/FFN 阶段、KV 交错维护、Figure 4 的 Blackwell 仿真、1M/32×/1.5×范围与 NVIDIA 原论文锚。它证明近窗技术博客已经刊出这些核心，不证明首小时正文逐字相同，也不证明链接的完整论文具体版本何时可取。只为此具名去重核对 arXiv v1 身份，不纳入第二个家族。

## 新恢复候选的作者证据

以下是精确 v1 的作者研读，不是独立复核或实现复现。正文和表只支持列出的取舍，未披露的实验字段不从当前后稿代填。

- **02944** [Beyond Parallelism](https://arxiv.org/html/2507.02944v1)：§2.1–2.2 把单/多头图的传播抽象成 Markov 过程；只有在头图满足相应多样性与连通条件时，混合或最坏输入的保真度才可能变好，不能从多一个头单独推出提升。§3.1 与 §4.1–4.3 对照等参数配置的随机序列恒等和循环移位任务（长度 100、词表 256、每任务 5000 训练样本）。实测用有限截断的平均 hitting time，而定义需要指定人口的最大值；500 次模拟是每个起点/输入的代理估计，不是独立预训练重复。只保多样性条件和代理差额；不采用为任意 LLM 或端到端效率结论。是否需写入 `MODEL-MULTI-HEAD-ATTENTION` 待比对现有头分工论证。
- **02946** [Iterative Zoom-In](https://arxiv.org/html/2507.02946v1)：§3.1–3.2 的每段定帧预算、候选时段的自提议/均分和概率排序改变的是观测分配；关键帧描述另有编码和提示费用。§4.1–4.4，Table 2 的 Qwen2.5-VL 在该协议的 LongVideoBench 上从统一采样 51.5% 到 TS-BFS 57.9%；Table 3 的 16 帧/次省峰值内存不等总延迟，8 帧漏线索、深度/分支收益饱和，最高自信也非对错概率校准。全时段解码、模型多次前向、搜索、描述与回读均计费；总体尾延迟、并发及服务 SLO 不作保证。比较 `MULTIMODAL-REPRESENTATION` 的条件读口是否已有等价预算分账。
- **02957** [CS-VLM](https://arxiv.org/html/2507.02957v1)：§3–4 & §7 实际压的是 K/V 的序列轴，不是压 Q；对压缩空间打分后，将输出当稀疏基下的可恢复信号。一般非线性 softmax 不与随机投影交换，文中逐行恢复式也需要说明该行维度与投影空间怎样匹配；稀疏输入保证不自动成为压缩 attention 的等价保证。Table 2 LRA 为 84.2%，所列 full Transformer 为 85.0%；仅此设置的质量反侧，不作大型 VLM 性能证据。测量、稀疏解码深度、每层代价和密集视觉失败条件要计入；暂不采用一般恢复/净速主张，须独核再确定 Books。
- **02978** [Inf-Bench](https://arxiv.org/html/2507.02978v1)：§3–4 的确定性形状工具给状态变换真值，正向按操作推终态，反向按终态推操作，按每层五题的阈值晋级。§5.2–5.4、Table 2–4 对照纯文本编码、两档 Qwen2.5-VL SFT（各训练难度组 20k）与常见增加推理预算的方法；所测 3D 与反向任务仍弱，模型与人的同等观测、工具权限、答案非唯一和抽样终止规则限制归因。不能从 Shapez/魔方推广至连续或非刚体，也不把生成数据理论可无限等于实际无泄漏。保同探索预算分别量测感知、动作组合和逆解的评价边界。
- **02985** [GRF](https://arxiv.org/html/2507.02985v1)：§3.2–3.3 让共享状态与新模态做双向交叉读取，再由门控合并；相对每对模态都建分支，主要节省的是模态配对数，不等于每次 cross-attention 的 token 成本线性，也不证明顺序无关。§4–6 的 CMU-MOSI 三模态/小样本，次序消融不等结果、推理延迟/峰值内存取决于具体维度及编码。不把规模外推或 t-SNE 可分性当通用高模态验证；须保串行处理和完整 encoder 成本，比较 Ch23 的可覆盖范围。
- **02997** [Topological Affordance Memory](https://arxiv.org/html/2507.02997v1)：§3.1–3.2 用演示观测和可行动作作记忆候选，定位模块给高层动作生成/偏离后重规划读取，区别于直接照抄演示序列。§4.1–4.5 区分活动达成与动作一致、保留有无记忆/重定位的同环境对照；可执行动作字典和交互模拟器给了强先验，不能推长期真实控制、任意本体或新资源权限。须计演示、状态查询、重规划及真实执行验证，不将命中记忆视为状态真值。
- **03015** [DIVBENCH](https://arxiv.org/html/2507.03015v1)：§2.1–2.3、§3/Fig.3、§4 Limitations。60 个 prompt（20 未指定、20 指定性别、20 指定种族），分别观测欠多样化与覆盖已有属性，后者不是更低的多样性风险，而是条件失真。比较无上下文 steering 与有上下文改写，后者多一次分析/生成成本；属性分类和 60 个手写例限制外推，不用单项“多样性”比例当整体公平性。支持将保持显式条件与给未指定属性分配覆盖率分别报告，等待实际 owner 核对。
- **03069** [ARF-RLHF](https://arxiv.org/html/2507.03069v1)：§3.1–3.3、§4.1–4.8、§5.1 与 Limitations。用情绪分类换连续满意度代理，按反馈追踪偏好并生成优势更新；Table 1 的 70.05–76.00% 是这些指定情绪/满意数据的准确率，不是真实个体满意度。每 500 步切换偏置是注入的任务变化，且依静态模型/部分模型重标、使用同一冻结代理评分；经验回放提高一般性可能牺牲近期适配。不能把本协议的相对收益等同真人偏好、长期抗遗忘或任意 PPO/DPO 的理论等价。制备和多轮重评分、更新及独立人评费用都应保留。

## 同一榜单内其余可执行的作者审阅

- **02949** [RADIANT](https://arxiv.org/html/2507.02949v1) §3–7、§10–12。ECD 将共同实体的上下文差异、缺失与多加实体分别罚分，再用于 DPO 偏好；与同一实体共同出现不等于蕴含或真实引用，NER 漏识别、别名及正确引入的新实体可误罚。作者次序对照改变证据位置和干扰；生成、检索、抽取、构造偏好、训练及盲评都要计费，不将代理优化当证据忠实度已校准。
- **02984** [SMART](https://arxiv.org/html/2507.02984v1) §3.1–3.2、§4.1–4.4、§5、§8.3。正确/错误答案是训练期生成理由的额外权限，生成对被迭代用于偏好对齐。Qwen2-VL-7B 等模型在 MathVista、M3CoT、MM-Vet、MMCode 与 LLaVA-Bench 的对照支持局部作用；标注 SFT 与不同体量的生成偏好组不等训练预算。保答案泄漏和表面合理性不等过程忠实，不能从答案提示下的理由反推部署自纠；完整生成、筛选及迭代费用不可省略。
- **03038** [CNTP](https://arxiv.org/html/2507.03038v1) §3.2–3.4、§4.1–4.4 与 Limitations。用熵决定分支数，在自回归片段间按 PPL 选择，仍不提供外部事实信号。等预算/负相关分支消融不能证明普遍推断最优；TruthfulQA 消融表两列 3.80 对 74.0 的口径不采为干净因果增益，GSM8K 的单项敏感度表在 N=40 反低于小 N。分支采样和完整重新打分均费；理论有置信/条件假设，保局部候选调度，不将最低 PPL 当正确率保证。
- **03051** [GRPO 漏洞分类评价](https://arxiv.org/html/2507.03051v1) §2.2–§6，限定为防御检测研究。三数据集、不同语言及类别分开看；§3 的 Qwen2.5 插入理由提示后可能比无理由更差，LLaMA 方向可反；§4–5 的分类 F1 只能描述已标注评价样本。SFT、GRPO 的样本制作、生成和优化预算不能只比分类分数，场景内 F1 不能替代低误报独立验证、人工检查和真实生产回归。不读取或复述触发/利用样本。
- **03052** [8:16 稀疏](https://arxiv.org/html/2507.03052v1) §1、§3–5。较大的同密度分组允许更灵活选 mask，同时索引元数据、稀疏异常值和方差修正都要计费。LLaMA3 的 RIA+SQ 表内无异常值栏 2:4 PPL 19.13、8:16 10.55，但未压缩 6.24；异常值比例或额外微调改变对照，不能与无额外训练混称。此 PPL 比较不是有同等 kernel 支持的端到端吞吐证据。保编码、分布校准和真实硬件解码分别验证。
- **02976** [补丁安全审计](https://arxiv.org/html/2507.02976v1) §II-A、II-C–E、§III-A/B 与 §IV。以开发者补丁、单模型与 agent 工作流为比较分组，自动漏洞判定采用不同检测判断的投票；测试修复成功只表示功能验收的一个口径。《Threats to Validity》不允许把检测投票当人工逐条安全真值，也不能从套件任务外推出所有仓库/模型。保分别验收功能、漏洞和实际可达权限，不复述具体漏洞或重现条件。
- **02977** [显式禁令与监督](https://arxiv.org/html/2507.02977v1) §4.1.5–6、§4.2、§5.1、§5.3、§7。故意设置不能靠指定方式正常完成的小任务，比较给定预算下的观测违规率，未授权行为不等隐藏意图。已设置监控仍观测到失败，只证明该测试环境的防御缺口；单任务、模型规模不单调、受控场景与真实工作不同，不能用其估计实际事故概率。仅保权限隔离和真实操作审计，省略规避方式。
- **02990** [多轮高风险对话评估](https://arxiv.org/html/2507.02990v1) §4–6。平台与模型的高风险拒绝表现不一；少量限定语言、产品版本和人工评价限制外推，不能用一次拒绝替代逐轮高风险防护，也不等于临床有效性证明。只保评价边界，不转录情景脚本、提示或有害输出。
- **03010** [协作监控独立性](https://arxiv.org/html/2507.03010v1) §2、§3 主结果与 §4。共同优化的执行与监督角色不是独立对照，分成两个模型实例不足以建立可信监督；实验只限指定编程任务和外部评分，受模型/任务人口及先验关联限制。只保避免共享不受控的配置和分别校验权限、结果的要求，不复述规避手段、测试脚本或载荷。
