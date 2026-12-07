# 2025-03-13 Daily：独立复核

复核者：协调 Codex（本日报作者之外）。窗口：北京时间 2025-03-12。只签首批准入、两个代表排除与 Gemini 归属，不签全部证据、Books、源或整日。

## 首批准入与代表排除

实际重新获取 [arXiv CS 当期公告快照](https://web.archive.org/web/20250312055327id_/https://arxiv.org/list/cs/new)。页头 Wednesday, 12 March 2025，1022 个实际榜位（作者三段 570 New、52 Cross、400 Replacement）。按当窗榜位取这 7 个精确 ID 与 v1 原件，不把存档时钟或 v1 提交日当公开日；使用官方公告批次，未用 Catchup。稿中使用主线主题做补检、另核具名重要修订的入口适当，不把整榜变成复核队列；尚未审作者的最终分层范围。

| 原榜记录 | 实际准入判断 |
| --- | --- |
| #47 [Hierarchical Balance Packing v1](https://arxiv.org/abs/2503.07680v1) | 3+2+2=7，通过。不同 pack 长度分别选择序列并行和梯度检查点，不只改数据排序；读支持动态路径的分组和 loss 归一条件，以及大规模吞吐、分项质量与切换成本，不以消除 padding 保证负载均匀。 |
| #94 [Training Domain Draft Models v1](https://arxiv.org/abs/2503.07807v1) | 2+2+2=6，通过。针对 target/domain shift 对比同目标 draft 的离线/在线及可见 logits 的方案；核函数调用/中文等可比表、获取并训练样本的费用、接受长度与独立服务指标，不采用全域摘要优势。 |
| #45 [PLADIS v1](https://arxiv.org/abs/2503.07677v1) | 2+2+2=6，通过。复用一次去噪函数调用内的 QK，计算 softmax 与稀疏变体的响应差作为引导。证明范围是计算位置、质量和新增操作，不把无额外 NFE 或稀疏分布写成 kernel 加速。 |
| #429 [TokenSim v1](https://arxiv.org/abs/2503.08415v1) | 2+2+2=6，通过。以真实部署观测校验模型，再做服务配置和设备参数的反事实模拟。须将实际测量的 engine、迹线范围、指标和外推分开，不写「误差不到 1%」作为任意场景保证。 |
| #134 [Gemini Embedding v1](https://arxiv.org/abs/2503.07891v1) | 2+2+2=6，通过，仅针对训练正文的增量。[03-07 API 原页](https://developers.googleblog.com/en/gemini-embedding-text-model-now-available-gemini-api/)已披露 API 和 MRL 截断，不重新算模型首发；[03-11 DeepMind 摘要卡](https://deepmind.google/research/publications/157741/)不是当天正文。直证取当窗同 ID New #134，不须把 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2503.07891) 时间当公告秒。查新披露阶段化训练/负样本及对照，若无逐宽度数据不许补推。 |
| #25 [TS-RAG v1](https://arxiv.org/abs/2503.07649v1) | 维持范围排除；检索和 MoE 融合服务于数值序列预测，不凭 RAG 名称推文本证据恢复、引用或 LLM 服务收益。未否认专域贡献。 |
| #30 [GraphT5 v1](https://arxiv.org/abs/2503.07655v1) | 维持范围排除；训练与读出针对分子图和分子语言任务，题摘未给出需据以改变本书通用系统选择的跨模型对照；AI for Science 不扩。 |

下一步：允许作者按这些理由处理首批必要证据，后批沿用同一准入范围。报告 §2 已查无命中写「已检查」并保实际读到哪里，不用单独枚举值「无候选」。本轮无 Books 写权或整日报结论。

## Feynman：第二批原件、标准审阅与窄 PRE

复核者为本日报作者 Zeno 之外。按 [作者交接](DISCOVERY.md#第二批独立证据切片)只核此批及下列写前。独立取回 [CS 公告原 HTML](https://web.archive.org/web/20250312055327id_/https://arxiv.org/list/cs/new)，页头 Wednesday, 12 March 2025，实有 1,022 个榜位；读 `item64/103/358/375/786` 与各 `/abs/` 身份，不遍历其余项目。四 New 直取各精确 v1；CCE 的 [版本史](https://arxiv.org/abs/2411.09009)只有 2024 v1 与 03-10 23:08:54Z 提交的 v2，Replacement #786 配对 v2；提交时钟不当公告。只签北京时间 03-12 的这批事件，不复签首批准入、Gemini Robotics 或全源。

| 原件 | 独立判断 |
| --- | --- |
| #64 [Seedream 2.0 v1 §4.3](https://arxiv.org/html/2503.07703v1#S4.SS3) | **标准通过，6，仅报告。** 只计已直接核到的报告级差额，不把旧项目、双语模型或文字对齐首发重计。三个双语 CLIP RM 为图文对齐、美学、渲染；最后一项按提示的文字渲染标签在训练启用。联合调 DiT/文本 encoder 后，对更新生成器产物重新标偏好，训练识别失败案例的下一轮 RM；不是每步同时更新。Fig. 12 不能隔离 always-on 对条件启用，也不证净成本，须计标签、偏好重采与 RM/生成器复训。Ch31 奖励识别及现有 policy→data→RM→policy 段已分代理与独立验收，不另写此组专用标签。 |
| #103 [Magnet v1 §3–4、Table 4、App. C](https://arxiv.org/html/2503.07826v1#S4) | **机制和仅报告处置可收；第 4 节表头需修。** Merge/Insert/Split 为合成工具依赖路径；路径与用户问法、参数往返生成，正负提示蒸馏不等在线执行。Table 4 同一三行 Multi-turn Overall 12.75→20.63→29.25；94.44→77.78→88.89 是 `Relevant`，`Irrelevant` 为 78.95→76.87→78.90，两列均有非单调反侧。App. C 明列使用部分 BFCL 后端及序列重合测量，不能由低 exact-match 推整个数据无污染。取数据、teacher 生成和 SFT/mDPO 都计费；Ch78 已分合成训练和可信执行、副作用及权限，不写特定合成脚手架。已将修正回传 Zeno，作者实改后只需回看该句。 |
| #358 [OminiControl2 v1 §3.3/Fig. 5、Table 1](https://arxiv.org/html/2503.08280v1#S3.SS3) | **深入证据通过，7。** 条件不读 noise token、noise 仍读双方；训练时使用该 mask，才避开未经适配的 naïve cache 误用。F.R. 和 C.T.R. 分别改可复用性和 token 数；multi-condition 原 31.63s/FID 7.296、组合 8.18s/10.718、仅 F.R. 9.78s/8.492，5.9× 不与表并用。保无跨模型/任意 timestep 条件不变量，以及适配、存储、筛减、采样和重算代价。 |
| #375 [Mind the Memory Gap v1 §§V–VI/Table IV](https://arxiv.org/html/2503.08311v1#S6) | **标准通过，6，仅报告。** 作者的 H100 trace 与批配置不能跳过 attention 带宽、矩阵乘和无 GPU kernel 的主机空隙之分。OPT-1.3B 的 batch 96 两副本将吞吐 9.12→12.31 tokens/ms，但 ITL 13.78→18.98 ms；这里只是由 strict 条件挑出的 batch 设置，不代表复制后各请求过同一生产 SLO。Llama-2 所测档没有此副本容量；同到达假定、旧执行栈、权重和 KV 驻留及 MPS 争用都限制外推。Ch56 已把负载曲线、MPS cap 非硬隔离、放置与尾部验收分开，不补通用 batch 默认值。 |
| #786 [CCE 精确 v2 §5.3、Table 1/Fig. 5](https://arxiv.org/html/2411.09009v2#S5.SS3) | **重要修订通过，不重复评分。** [v1](https://arxiv.org/html/2411.09009v1) 已有融合 LSE 和微调曲线，v2 才给罕见／未见目标的 classifier 小梯度长期积累与低精度全局归约的预训练反例。CCE-Kahan-FullC 保完整 classifier 梯度，所测 embedding 侧仍可过滤，5% OWT 训练／0.25% 验证曲线与 torch.compile 接近不等梯度恒等。Table 1 的 loss+gradient 是 Gemma 2 2B、8192 token、256000 词表的局部测量：2326 MB/313 ms 对 16000 MB/143 ms，不能拿来作整次预训练吞吐。 |

**写前边界：** OminiControl2 只认可 [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 第 1944 行定向 guidance 段后、第 1946 行部分负条件段前的单段：章节已讲当前图像会反写文字，本段新增训练时切断反向读取作为图像条件 K/V 复用前提；不能把 guidance 的消息干预当成同一实现。CCE 只认可 [Ch28](../../../../../books/part-04-training-system/28-pretraining.md) 第 101 行 logit 梯度示例后、`Perplexity 能回答什么`标题前的单段：前向不物化与两侧反向近似、累加精度不是一个承诺，按词频分验是采用时要求而非该 v2 已给独立词频表。二者的 [作者拟稿](BOOKS_HANDOFF.md)按以上范围 **窄 PRE 通过**；均仍需主协调核共享写权、作者实际单段落盘和独立读正文/两肩/source-family 的 POST。未核实现、未运行复现、未改 Books 或日报。

## Feynman：第三批原件与 HBP 写前

与 [作者切片](DISCOVERY.md#第三批独立证据切片)对齐，复用本节上方独立实取 CS 公告原件，仅匹配 `item563/132/270/107` 的身份及精确 v1，均为 03-12 报道窗。Gemma 单独以官方档案作证。以下不签全源或整日。

| 原件 | 独立判断 |
| --- | --- |
| [Gemma 3 历史官宣](https://web.archive.org/web/20250316083055id_/https://blog.google/technology/developers/gemma-3/) / [早期官方 PDF](https://web.archive.org/web/20250315211541id_/https://storage.googleapis.com/deepmind-media/gemma/Gemma3Report.pdf) | **日期和标准证据通过，6，仅报告；表日期须改为日级。** 读取保存的官宣原 HTML：`2025-03-12T07:30:00+00:00` 和 `goo.gle/Gemma3Report`；独立以 PDFKit 读取该官方 03-15 快照原字节，25 页、`sha256:9e889e22b139ffb3449bf95058fde625ab08b50988779acd29201503cf39afd9`。发布页证明 03-12 报告已挂出，03-15 快照支撑所取正文，不声称当日与快照逐字相同，也不用后发 arXiv 替代。§2 为 5 local:1 global、1B 32K 例外，Table 3 的 27B BF16/INT4 权重 54.0/14.1 GB，配 32,768 context 的 8-bit KV 时 72.7/32.8 GB；不是 128K 或单卡服务 SLO。另有 §5.2 Figs.3–5 的 text-only 层比例／滑窗对照，Table 3 本身不是该对照；可补一句界定，不能外推 27B 全任务、视觉或生产。Ch22 已分层放置、单层读取与表达边界，保报价表和文本消融作局部证据即可。§3 日期写 `2025-03-12`，精确发布元数据留 §4。 |
| #563 [CoT in the Wild v1 §2、§3](https://arxiv.org/html/2503.08679v1#S2) | **深入证据通过，7，仅报告；建议收紧分母一句。** 同 Sonnet 3.7 的 30.6%（不开 extended thinking）、7.4%（64K budget）依其问对判定与回答分类：问对先过准确率差、题组偏向及正确答案反向条件，再在较低准确率问法上给回答贴标签。不是任意 CoT 的错误率、所有问对不一致率，也不是预算的普遍因果保证。§3 的 73/2817 是真实 IMO 解答步骤被 autorater 标记，不等经人证实 73 个错误。自动判分、歧义和人工核查均保留。Ch66 的构念、代理和证据一致性足以承载；不另造因果解释认证。 |
| #132 [RoboGuard v1 §IV–VI/Table I](https://arxiv.org/html/2503.07885v1#S6) | **防守证据通过，7，仅报告。** 第一层把人设规则和当前语义地图变成约束，第二层在约束与环境表示下做合成；符号合规不能兜底过期或错误观察、连续动力学与真实执行。Table I 92.3%→2.3% 只属当行配对的防护评估，安全任务行 100%→100% 不等整体可用性，自适应结果也不与此基线拼接。模拟量化与少量真机展示分开，防护开销与回退不能省；Ch26 的高层请求、可信低层控制和独立闭环验收已容纳该边界。只核防守，不采攻击实现或操作。 |
| #270 [Toward Stable World Models v1 §§3–5/Table 1](https://arxiv.org/html/2503.08122v1#S5) | **标准通过，6，已有覆盖。** 用正动作和已知逆动作后的返回观察，且按途中变化归一，不等同逐帧逼真或潜态相同。Table 1 在 DMLab 的 Base training 保持不变，采样 Base→Refinement 的 WS-MEt3R 1.1798→1.1117，WS-LPIPS 0.9846→0.9946 反退，额外 refinement 算在完整采样墙钟。不能按正文概括把分项反例覆盖。Ch25 第 2442 行已明确回环依赖可逆、可观测、近似对称，不可逆保真实状态或外部验证，不新增机制段。 |
| #107 [RefactorBench v1 §3–6/Table 2/Fig. 5](https://arxiv.org/html/2503.07832v1#S4) | **标准通过，6，仅报告。** 100 个手工多文件重构、三种信息量、AST 子测试诊断不是完整语义或权限认证；状态接口显示累积变更历史，有额外跟踪/上下文成本。43.9% 只作作者 §6.1 跨指令相对均值，不重算：Table 2 Base 是 22%，紧邻正文为 18%；Fig.5 写 gpt-4，§6.1 写 gpt-4o。Ch77 已保有序轨迹与派生状态分账、真实 effect 外验；仅留受控任务证据，不另写可跨仓部署的机制或安全解释。 |

**HBP v1 / Ch36 窄 PRE 通过，独立证据限拟用命题。** [精确 v1 §4.1–4.3、Table 4](https://arxiv.org/html/2503.07680v1#S4)中 128K 的同档 SP4 OOM，SP8/29 checkpoint 层/10.2s，SP16/23 层/10.5s，为十次迭代均值、配置间非同重算；32K 236B 的 57.1→23.8 GPU-days 是混合整个配方，含调整课程、装箱与 loss 归一；8B LongBench 44.0→43.1，不能由吞吐倒推目标等价。现 [Ch36](../../../../../books/part-04-training-system/36-distributed-training.md#长上下文训练负载不能只按-token-数均衡) 已有同一次 attention 的 nested groups（第 927 行）和 token/平方代理/实测校准；只采 [作者拟稿](BOOKS_HANDOFF.md#hbp-v1ch36-长上下文负载均衡)里的**不同 pack 长度档选择 SP 与重算并尽量让短样本守 shard 边界**。位置在 `二次 proxy 不覆盖` 段和原 source-family 标记后、第 943 行「负载均衡还能跨过」前。仍需主协调核共享写权；落盘后须由非 writer 回读两肩、新段、标记及 Git diff，现未 POST。

**未覆盖的工作：** Gemini Robotics 的当日技术原件归作者处理或待协调回报，本次不与作者并行争抢、不重签主协调的官宣日期；首批除 HBP 窄命题之外的正式证据、后来新增条目、其余具名 Replacement 与全文来源停点均不由本两节签收。未改日报、Books 或 Git index。

## Feynman：Gemini Robotics 早期 PDF 独立副读

仅在 Zeno 恢复并落入其[交接](DISCOVERY.md#机构来源与窗口)后核正文，不重签已经通过的官宣日期。独立重取[旧官方 DeepMind 发布页](https://web.archive.org/web/20250314015202id_/https://deepmind.google/discover/blog/gemini-robotics-brings-ai-into-the-physical-world/)，DOM 的 href 直指 GCS 原 PDF；[实际旧 generation](https://storage.googleapis.com/deepmind-media/gemini-robotics/gemini_robotics_report.pdf?generation=1741789625937910) 的 HEAD 返回 200、`Last-Modified: Wed, 12 Mar 2025 14:27:05 GMT`、`content-length: 101344895`、ETag `b6cdbef175e0e61c9778398e3c09ffab`。完整 64 页本地原件的 MD5 与 ETag 一致、SHA-256 `0a326fa9a810fa5c187ec0391a7608fd33c81e9fb29f645cfebc667123d4bbbe`，与[存档响应](https://web.archive.org/web/20250312210129id_/https://storage.googleapis.com/deepmind-media/gemini-robotics/gemini_robotics_report.pdf)已保存的 9,958,503 bytes 前缀逐字节相同。应在稿中分开「存档解析出的对象／日期」与「按该 GCS generation 取得的完整件」，不要说 Wayback 本轮直接传齐 101 MB。旧官宣直链、其 03-12 北京日期与原对象时间共同支持当日技术正文，存档抓取的北京 03-13 时钟不参与首公开；后续 arXiv 不作本窗证据。

**标准证据通过，6，仅报告。** PDF §3.1/Fig. 14 的三个口径是云端蒸馏骨干 query-to-response `<160 ms`、两组件合起来从 raw observation 到 low-level action chunk `约 250 ms`、多动作块内部有效控制频率 `50 Hz`。第三个不是每 20 ms 重新观察或调用云端，前两个不是生产尾延迟。§2.3/Table 6 的 ALOHA 2 是另一条 ER 路径：报告的零样例代码生成 25 与 10 demonstrations 的 ICL 轨迹 65，三任务分母分别 10/9/9，折叠零样例为 0；输出接口也变，不作单因素提示增益。§5 保留低层安全职责，网络、解码、队列/观测过期、真机回归不能用控制频率代验。[Ch26「通用语言推理不是每次低层动作调用的必经接口」](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#通用语言推理不是每次低层动作调用的必经接口)及章内观测时钟已分高层响应与低层控制；不另写此组产品数字，不签安全认证、真实部署或整日。

## Feynman：首批四项标准证据，不重签准入

以下日期和身份继承主协调已签的 03-12 原榜准入；本节独立读精确 v1 的正文、实际对照和对应 Books，只补此前未签的正式证据与 Books 判断。HBP 的正式证据限拟写命题见上节。

| 原件 | 独立证据与 Books 处置 |
| --- | --- |
| [Domain Draft Models v1 §§3–4/Tables 2–3](https://arxiv.org/html/2503.07807v1#S4) | **标准通过，6，仅报告。** Held-out 按作者 proposal 长度 `k=9` 计平均 token acceptance；相同目标的 Hermes-FC 基线 60.3%，2k 同域与 20k 相关 API 数据各自最好为 82.6% 和 72.1%，最佳学习率不同；中文相同 19k 的真实同域与合成各自最好 36.7%、33.2%，不能当相同 LR 或单因归因。离线白盒消费 logits、黑盒只见输出，在线还付 draft rollouts 及取分布；均未测这组表的服务墙钟。Ch48 的目标版本绑定、监督来源、线上验收和 target-only 退路已涵盖采用合同，不另写特定数据量或 LR。 |
| [PLADIS v1 §§3.1/3.4 Eq.15、Tables 2/5](https://arxiv.org/html/2503.07677v1#S3.SS4) | **标准通过，6，仅报告。** 同一前向 cross-attention 上以 sparse 减 dense 的差分加入原输出，不新增另一个去噪前向但需算 entmax；把类似替换用于 self-attention 在该对照失败。Table 2 SDXL/COCO 的 CFG 下 FID 23.39→19.01，Table 5 是另一个 25 步、含 CFG/PAG 的成本对照，默认 1.5 报 2.521→3.087 s/prompt，alpha=2 也不是所有质量指标更好。搜索 alpha、额外算子和部署后端都计费；Ch24 的 guidance 分支和 NFE/墙钟分账已成立，不把本案写成通用稀疏执行。报告若称表 5 为 supplement，应改为正文 §6 Table 5，非语义改判。 |
| [TokenSim v1 §§III-C/D、IV–V](https://arxiv.org/html/2503.08415v1#S3.SS3) | **标准通过，6，已有覆盖。** 单 A100/LLaMA2-7B/vLLM 0.6.2，2000 ShareGPT 请求变 QPS，吞吐/P99 几何平均误差 0.109%/0.254%。另两 A100 DistServe 实机以实测带宽、64/64 tokens、8 QPS 对照，省略 SwiftTransformer 与总线波动仍有偏差。异构/PIM 是模拟，不从一条验证迹线授生产 SLO；profiling、轨迹和模拟成本分开。Ch56 第 1739 行已明确状态驱动模拟、实机校准、聚合误差不能替尾部和 PIM 非实测。 |
| [Gemini Embedding v1 §§3.2–3.3、6/Tables 6/8](https://arxiv.org/html/2503.07891v1#S6) | **标准通过，6，仅报告。** 阶段从先大批无 hard negatives 转单数据集内较小批与 hard-negative triples；多语言 retrieval-only 对 diverse-task English 同时改语言和任务，XTREME-UP 65.06 vs 49.34，MTEB 多语言任务均值反向 58.24 vs 66.75，且比较不含 souping。MIRACL 过滤平均 59.8→63.7 但有语言退步，过多难负例也可过拟合；难负挖掘、训练与重建索引成本不能省。共享训练宽度不是逐档实测质量或 ANN 延迟，已有 Ch12/Ch76 的宽度验收及采样分母；本窗只算技术正文差额，不再算 API 开放。 |

## Feynman：第四批两项就绪标准证据

只在同一 03-12 CS 原榜原 HTML 核 `item449/486`，续 [作者四批](DISCOVERY.md)，不扩大到同批代表排除。

| 原件 | 独立判断 |
| --- | --- |
| #449 [FastCache v1 §§3.2–3.3/4.3/5.1](https://arxiv.org/html/2503.08461v1#S5.SS1) | **标准通过，6，仅报告。** §3 把共享 KV 池的容量与 prefill/压缩/decode 调度放在一起，不由可容纳性推出质量。Fig.9 的 GQA 12.1× 是 `p1c1d8` 静态对照的吞吐峰值，Fig.10 的 19.3× 是 MileBench 的 TTFT 峰值，两组不合成同工作点。BLEU/ROUGE 参考是 full-KV 生成文本，不是真值；Fig.11 的压缩组 TPOT `0.06–0.09s` 仍高于 FullCache 约 `0.04s`，不把所有服务指标写成统一胜出。批、池、压缩和排队全计费，Ch56 已有显存/阶段调度及分指标验收，不给未拆归因的整套配置另立通用 Books 原则。 |
| #486 [Position-Aware Depth Decay Decoding v1 §§3.2–3.4、4/Table 7](https://arxiv.org/html/2503.08524v1#S4) | **标准通过，6，已有覆盖。** 位置驱动让后续执行层不再要求历史已跳过层的 K/V，`floor(L×alpha^i)` 是作者选层表达，不认证普适指数律或按内容早退。GSM8K 三档实测 1.12×/1.23×/1.14× 分开实际墙钟和操作量，验证集搜索、batch、不同机型以及独立 exact-match 都要计入采用。Ch45 第 2066 行已把未来层读状态完整性设为先决条件，mask/重算/轻量补状态不同，本稿仅保限制未来可读层这一实例，不另写。 |

以上各批仅签已读的证据和明确处置。三处窄 PRE 不替实际写权或 POST；其余具名 Replacement、后续新增候选与日级来源／代表排除尚待对应独立复核。

**作者修稿定点回读：** [日报](../../13/README.md)已正确分开 Magnet Table 4 的 `Relevant`／`Irrelevant` 两列；Gemma 3 候选已改日级并补 §5.2 的 text-only 消融；CoT 已区分被筛中的问对与较低准确率问法上的响应标签。这三处文字整改通过。已另回传 PLADIS 的主文 Table 5 定位、Gemini Robotics 的存档前缀与可复查完整 GCS generation 分账、FastCache 的 TPOT 反侧，不改作者日报或判为整日通过。

## 分层抽检后的四项准入纠正

非本日报作者核对 [当日原榜](https://web.archive.org/web/20250312055327id_/https://arxiv.org/list/cs/new)的 Cross #586/#595、New #454/#141，均为 03-12 公告的精确 v1，未动已有日期。上一轮把缺生产验证、模型受限或理论构造当成范围外，理由过窄；按研究合同 §3 重新考察是否改变明确设计判断。以下是同一门槛下的准入与必要证据回执，不等于任何部署通过或日期整体验收。

| 材料 | 独立核定的命题与取舍 |
| --- | --- |
| Cross #586 [A Theory of Learning with Autoregressive Chain of Thought](https://arxiv.org/html/2503.07932v1#S3.SS1) | **3+2+2=7，深入。** Definition 1–2 是可实现、确定性、同一时间不变生成器，训练输入为独立同分布 prompt；有完整轨迹与只有最后 token 的两种训练，都只以最终答案做测试。Theorems 3.1–3.5：固定有限函数类时，二者的样本上界都可不显含链长；只给二值生成器类 VC 维度时，终答监督有最坏构造需要随链长线性增长，完整轨迹上界只带 `log T`；若有更强的 Littlestone 维度约束，终答也有近对数界。§4 的线性阈值族又把样本可学与多项式训练可解拆开，终答计算困难依 Assumption 1，不是对实际 Transformer、随机教师、任意监督或墙钟的保证。每个轨迹样本还带 `T` 个标签，prompt 数的界不等标注/训练总费。现 Ch4「多步学习还取决于反馈验证的是哪份前驱状态」讨论另一组梯度条件；请作者只比差是否补入「样本数、每样本标签和计算可解性分开」，待具体段落独立写前。 |
| Cross #595 [Computational bottlenecks for denoising diffusions](https://arxiv.org/html/2503.08028v1#S2) | **3+2+2=7，深入。** §1.2 式 (7)–(8) 可先均匀采样已知稀疏符号向量再取外积；直接在 `n²` 维矩阵用 Gaussian noising 学 drift，却要从噪声观测估稀疏秩一结构。§3.1 Theorem 1 在参考量范数和阈值前小范数条件下，构造可多项式求值、在真轨迹人口上与参考 drift 极近，却在自产轨迹上估计输出分布仍偏离的实例；§3.2 Theorem 2 给谱估计具体例，近最优解释依 Conjecture 3.2。§2 明确不排除所有 drift；知道 latent 的直接采样、以及不服从 M2 的好 sampler 都是反侧。不能说所有扩散难采、loss 差必然、训练步越多越不准。与 Ch24 已有「经验 vs population、拟合 vs 终态」不同的潜在差额是**已知生成表示可让采样容易，但原空间条件估计仍难**；请作者比差后只采受限命题或留报告，不以理论替代训练/部署实证。 |
| New #454 [MoEShard](https://arxiv.org/html/2503.08467v1#S3.SS2) | **2+2+2=6，标准，仅报告。** §3 把每个 expert 的 input 矩阵按列、output 按对应行分给同组 GPU，所有卡读到相同专家输入，再加总输出分片；热点的计算散在卡间但复制输入会吃通信/显存。§4 在 4×A100 80GB、单 NVLink 节点的 encoder forward；Figure 3 的扫 expert/扫 batch 使用受控人工偏斜，batch=10 慢于 DeepSpeed，容量策略又可令 DeepSpeed 丢 token，不能将峰值当同处理量或解码 TTFT。该配置切分没有更改模型 router，部分结果还和 MegaBlocks 实现相关；[Ch21 routing 与 dropless](../../../../../books/part-02-model/21-moe.md#expert-parallelism-为什么需要-all-to-all)、[Ch56 放置与副本](../../../../../books/part-05-inference-system/56-inference-scheduling.md)已要求实际传输及热点和负载分账；只保这条局部对照，不升普适 TP 策略。 |
| New #141 [MemReasoner](https://arxiv.org/html/2503.07903v1#S3) | **2+2+2=6，标准，仅报告。** §3 在 Larimar 宿主中以位置/时间线索编码片段，由先前读出更新查询做多跳，再让 decoder 读终端 latent；可额外以 supporting-fact 索引监督读出，不是把证据正文或来源变成可恢复的长期记录。§4 表 2 的 bAbi 二跳训练→BABILong 单跳、4k 干扰对照，无额外标签/1%/全标签为 14/53/38；同表 0k 各档仍明显弱于部分基线，不能说少标签越好。表 3 VT 单跳外推是另一类合成任务；表 1 的 1% 两跳值与相邻正文不同，不采用冲突口径。需要片段编码、存取与中间读出监督，不能由合成分数推出开放检索、来源确证与吞吐；Ch22 已分接受长度、有效读取和组合推理，不把局部监督率写成生产规则。 |

这四项修正共同理由后，须继续扩查同窗以「没部署实证」排除的直接同类集合；不能因为它们需要新增作者正文而反向保留先前排除。没有重跑已通过的 18 个候选。两项深入报告的 Books 位置或不写理由请作者落实后再核，本节不代替实际报告正文或写后验收。

## 两处实际写后复核：通过

复核者为未写下列 Books 段落的协调 Codex。实读作者工作树新增 hunk、新段前后、ROADMAP 稳定 owner 与精确原件，结果如下。

- **CCE v2，`TRAIN-PRETRAINING` [Ch28](../../../../../books/part-04-training-system/28-pretraining.md#一个-token-loss-小例子)。** 一段新增位于小例子的 logit 梯度之后、PPL 定义之前；原公式和 PPL 验收没有被改掉。`SF-2024-ARXIV-2411-09009` 引到实际 [§5.3](https://arxiv.org/html/2411.09009v2#S5.SS3)，分开丢失低频分类器更新与精度不足的累加；保完整 classifier 梯度加补偿和，限所测验证观察，不授无差异预训练或普遍更快。按词频切片是采用验收提议，不当作原文实验。与 PRE 一致，实际 POST 通过。
- **HBP v1，`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../../books/part-04-training-system/36-distributed-training.md#长上下文训练负载不能只按-token-数均衡)。** 一段新增在原 proxy、实测校准之后、变更稀疏预算之前；不改既有同次 attention nested groups 解释。`SF-2025-ARXIV-2503-07680` 与 [v1 §3.3 Table 4、§4.1–4.3](https://arxiv.org/html/2503.07680v1#S3.SS3)对齐：128K 档 SP4 OOM，SP8/29 重算层略快于 SP16/23；短样本按 shard 守边界，承认预置配置、通信及重算费。没有把整套 32K 数据课程和 loss 归一混杂写成隔离的并行因果。与 PRE 一致，实际 POST 通过。

OminiControl2 实际没有新增段。回读 [Ch24 的静态条件 cache 与双消费分支](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cacherollback-与-exactness)，现文已有首步物化、动态支路不反写、固定依赖和改 mask 的质量回归。论文的仅复用与多机制组合是受限工作点，维持已有覆盖；不要求为了旧 PRE 再写同一机制。

## 两项新理论差额的窄写前：通过

- **#586，Ch4 `WORLDVIEW-WHY-MODELS-LEARN`。** 回读「多步学习还取决于反馈验证的是哪份前驱状态」和紧随的收敛标题。现文讲局部监督梯度条件，未分固定函数类下的 prompt 数上界、每 prompt 标签量和求解复杂度。认可 [拟段](BOOKS_HANDOFF.md#586ch4-分开多步学习的三份预算)只补三项预算，保持确定性/可实现+同生成器限定，有限类、仅 VC 界和更强类性质分示，计算困难只归 Assumption 1。不要把完整轨迹称忠实证明，不加另一份 Ch29。
- **#595，Ch24 `MULTIMODAL-GENERATIVE-PARADIGMS`。** 回读经验 score 的表示构造和后继轨迹记忆。现文已分 score 表示与训练误差，但不对照同一分布「已知生成表示易抽样、原坐标 noisy posterior 仍难估计」。认可 [拟段](BOOKS_HANDOFF.md#595ch24-易采样不等原坐标-drift-易估计)只接 oracle 表示之后，保具体稀疏秩一、高斯路径、条件复杂性，不把反例扩展到所有 sampler 或教人用任何方法学习真实 latent。该段不是 OminiControl2 的重复 chunk。

只认可这两处实读的窄作者拟稿。实际写入之后须重新读 hunk、正文及前后文，再签 POST。

## 两项新理论差额的实际写后：通过

- **#586，Ch4。** 实读 [Ch4 新增段与前后](../../../../../books/part-01-worldview/04-why-models-learn.md#从基础机制继续追问学习边界)，hunk `@@ -488,4 +488,6`。原反馈/关键梯度段和紧邻的估计方程、收敛小节均保留。新段分开独立 prompt 数、每个 prompt 的整轨迹标注和可计算性；[v1 Definition 1/2、Theorems 3.1–3.5](https://arxiv.org/html/2503.07932v1#S3)的固定有限类、二值 VC 最坏例和更强类性质不互相替代，§4 障碍仍注明依赖假设。标记 `SF-2025-ARXIV-2503-07932` 在实际论点内，未加普适 RL/SFT 结论。
- **#595，Ch24。** 实读 [Ch24 新增段与前后](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#精确拟合有限样本也没有结束生成质量与复制审计)，hunk `@@ -1505,4 +1515,6`。原 tight-cover 表示段、独立训练误差的标记及下一段轨迹记忆诊断保留。新段以 [v1 §1.2、§2–3](https://arxiv.org/html/2503.08028v1#S2)区分已知稀疏符号先验直接取外积和原坐标高斯观测的条件估计，不将受限 drift 障碍写成全部扩散、任意表示或不可学习。标记 `SF-2025-ARXIV-2503-08028` 对应实际段，未改条件复用段。

## 具名修订和一处机构排除

对 [REVISIONS](REVISIONS.md) 的五个排除信号逐一核当日原榜 Replacement 顺序和精确版本，而非把旧命题打新分。CCE 的正面差异另见本回执实际写后。

| 榜位 | 实读依据与处置 |
| --- | --- |
| #831 SCBench | [v1](https://arxiv.org/html/2412.10319v1) 和 [v2](https://arxiv.org/html/2412.10319v2) 的 Table 2/4/5/6/10 结构化单元格内容相同；Table 1 新列 NSA/MoBA，不新增这两法的匹配性能行。原 HashHop 与注意力图在两版内容相同、位置变动；不将参考表、挪图或既有 Tri-shape 当成新证据。 |
| #866 MambaQuant | 定点对 [v2](https://arxiv.org/html/2501.13484v2) 与 [v3](https://arxiv.org/html/2501.13484v3)；差异在相关工作两段，量化配置及性能表无实质新增，不入选本窗重要修订。 |
| #896 FR-Spec | [v1](https://arxiv.org/html/2502.14856v1) 与 [v2](https://arxiv.org/html/2502.14856v2) 的主体和结果表相同，摘要的会议信息和代码指向没有改变已有词表裁剪验证，不重复计数。 |
| #920 (How) State | [v1](https://arxiv.org/html/2503.02854v1) 附录 Fig.14 与 [v2](https://arxiv.org/html/2503.02854v2) 正文 Fig.6 使用同一训练曲线文件（SHA-256 `d981961f34fa0d460cb2c2a1946ce3594421dc6783d3dc28f11ddbef916738f8`）；读回 §5.1 可知是旧证据前移，并未加固对 Ch5 原选择边界的反证。 |
| #951 Silent Hazards | 直接读 [v1 PDF](https://arxiv.org/pdf/2503.06794v1#page=6) 和 [v2 PDF](https://arxiv.org/pdf/2503.06794v2#page=6) Table 1：LOFI 的 VQAv2 / TextVQA 绝对准确率保持，三档的归一百分比都修了，`β=6` 的两处 `98.6%` 改为 `97.57% / 97.17%`，`β=4` 两处 `98.1%` 改为 `96.99% / 96.8%`，`β=2` 两处 `97.74%` 改为 `95.35% / 95.86%`。这是表格纠错，不是新运行；其他三幅表图字节相同。正文一致性的文字定义与印式方向仍不能互相证明，不采其为普适安全或性能证据。 |

另独立查了 [ShieldGemma 2 03-12 开发博客](https://developers.googleblog.com/en/safer-and-multimodal-responsible-ai-with-gemma/)：确认是把既有分类接口扩展到图像的官方发布；本日给类别、接口和内部比较，独立评估留给后续，不能由内部 F1 推广任意阈值、语种或安全范围。当前模型卡不作历史等同；从 [原卡存档查询](https://web.archive.org/cdx/search/cdx?url=ai.google.dev%2Fgemma%2Fdocs%2Fshieldgemma%2Fmodel_card_2&from=20250301&to=20250331&filter=statuscode%3A200&output=json)见到 03-24 快照，不能用它补造 03-12 的完整披露。就当日可核增量，保留已有规则条件和独立阈值验证，不额外开候选或改书；如找到确属本窗的新对照或行为约束再核。该排除不为 Google 来源整日无遗漏背书。

## 同理由扩查的两项标准证据与三项排除

在同一 [03-12 CS 日榜](https://web.archive.org/web/20250312055327id_/https://arxiv.org/list/cs/new)复核五个精确 New 榜位与官方 v1，日期仍为北京时间 03-12；没有按元数据提交日搬动。

- **#32 SplitQuantV2：通过，6 分标准、仅报告。** [v1 §3 Fig.1、§4/Table 1、§5](https://arxiv.org/html/2503.07657v1#S3)和[原 SplitQuant](https://arxiv.org/abs/2501.12428v1)已比对：按数值把权重/偏置拆成三份后相加并非这版的新机制，新增可核的是 LLM 的不做 activation split、无校准数据路径和所测 INT4/INT2 边界。单个 Llama 3.2 1B Instruct 在 ARC Challenge 的 45.92% → 57.68% 是 +11.76 个百分点，浮点 57.94%；INT8 两者同为 57.85%，INT2 都是 0。采用 §4.3 的 M4 CPU 平均 1:58 + 0:08，仅制备（早侧叙述有 1:56/0:07，不混用）。不采用结论段 11.72、异硬件制备比较或 §5 未实测的运行时倍率。Ch49 实文的 [粒度与校准](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#粒度与校准决定谁共享同一份误差预算)已经分出例外值、额外表示费和无需 activation 数据的 weight-only，当前单任务/未测运行代价不足以把这组簇数、CPU 和执行配方扩为长期选择。
- **#364 D3PO：通过，6 分标准、仅报告。** [v1 §3 Eq.12–13、§4/Fig.1、Appendices C–E](https://arxiv.org/html/2503.08295v1#S3)确有转移率构造新代理，而非沿用已知 AR 全序列对数似然。代理同时有按条件 rate 加权的对数比和 rate 差，Jensen 可抽取的是该离散时间取极限的期望代理上界，不是端点偏好损失等式；多维 factorization 和 absorbing mask 的化简是限定条件。二值结构整数中 odd 占比升到 0.9 以上、合法率先跌后回，只证明该对照支持存在性，不认证保持端点分布、自然语言/图像或端到端资源。Ch24 [终点偏好与逐步反馈](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#终点偏好人口控制与逐步反馈对应不同目标)已把端点目标和路径代理分开，保留这项机制在报告，不把二值演示扩成长期训练接口的确定性优选或泛化。本文与名同的其他 D3PO 不合并。
- **#93 Reward Model 公平性：范围内但不入池。** 完整题摘之后只补读 [§4.1–4.3](https://arxiv.org/html/2503.07806v1#S4)的决定性对照。八个学科各 2,000 对由标题/摘要构成，组标签是 arXiv 学科，不是被观测职业或固定内容的群体比较；作者也明示假定各组题目分开并省略共享题。ANOVA 可支持这个拼接样本上的平均 reward 差异，不能把内容/领域或量表起点的变化归因群体偏见；Table 3 用两组平均值的均值作分母且出现负值，平移原分数即可改变跨模型比较。它没有给这两类替代解释独立受控的反证，不把局部相关升为设计判据。
- **#25 [TS-RAG](https://arxiv.org/abs/2503.07649v1)、#30 [GraphT5](https://arxiv.org/abs/2503.07655v1)** 完整题摘分别是同类时间序列段检索服务专项预测、图和 SMILES 服务分子属性表示；原排除依据是无本项目可采用差额或范围暂缓，不是缺部署。维持排除，不开更深审阅。

## 两个日源的附加边界复核

- **OpenAI：** 除报告所列两份官方 Research Index 存档，重新解析 [官方 News RSS](https://openai.com/news/rss.xml)的 1,434 个原始 item 的时区字段，2025-03-12 北京全日零卡，结论限已读的官方公开列表，不能覆盖官网外或已删发布。
- **Anthropic：** 独立解析 [03-11 Research](https://web.archive.org/web/20250311172133id_/https://www.anthropic.com/research) 和 [03-14 Research](https://web.archive.org/web/20250314092355id_/https://www.anthropic.com/research) 的 58/59 个不同 `publishedOn`，后者新日期为 `2025-03-13T16:00:00.000Z`，北京时间 03-14，不归本窗。[News 原响应](https://web.archive.org/web/20250312105835id_/https://www.anthropic.com/news)可读切片 100 个不同发布时刻，3 月最近有效时间为 03-06；[Engineering 原响应](https://web.archive.org/web/20250315011023id_/https://www.anthropic.com/engineering)的 5 个不同发布时间无 3 月。复用作者对稍后 News 档的前后夹窗检查，仅确认这些可读切片，不声称全站不存在撤回或未被归档的当日页面。

## 终验前补核的本窗来源和具名漏项

- **Meta 两条目录独立。** [03-11 Blog 原档](https://web.archive.org/web/20250311090315id_/https://ai.meta.com/blog/)实取 179,291 bytes，[03-14 Blog 原档](https://web.archive.org/web/20250314032353id_/https://ai.meta.com/blog/)实取 198,507 bytes。后档新增实读 [Smartly 官方案例](https://ai.meta.com/blog/smartly-improving-customer-service-llama/)标 03-12，内容为已有 Llama 3、few-shot 提示和私有部署的工单工作；没有相同工作量下的质量、GPU 规格、队列/服务延迟对照或新机制，作为站内案例记录，不进候选。原文未披露时区，不补造时钟。另核 [FAIR Publications p9](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=9) 中 02-28 可靠性与 03-13 Subobject 邻接；不向两份列表之外作无遗漏断言。
- **Google 的出版目录不重复计数。** [03-05](https://web.archive.org/web/20250305195617id_/https://research.google/pubs/) 和 [03-12 16:38 UTC](https://web.archive.org/web/20250312163842id_/https://research.google/pubs/)的首屏各有 15 个唯一原卡，后一个快照是北京时间窗后 38 分。后首屏三个相关卡片指向此前已有正文的 [SSDTrain](https://arxiv.org/abs/2408.10013v2)、[YETI](https://arxiv.org/abs/2501.09355v1) 和 [Sufficient Context](https://arxiv.org/abs/2411.06037)，不从目录更新推首发或实质修订。用已签 Gemini Embedding、Gemma 3、Gemini Robotics 原件回执和上节 ShieldGemma 排除作具名补充，范围不含其它未载入分页。
- **Seed 的目录标签、项目页、报告分账。** 按当日北京时间重新解析前端公开 [论文页 0](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&order_desc=false&page_token=0&count=20)、[论文页 20](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&order_desc=false&page_token=20&count=20) 与 [博客页 0](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&order_desc=false&page_token=0&count=20) 原响应 19/15/17 个项；目标日只有 [03-12 技术报告博文](https://seed.bytedance.com/en/blog/doubao-text-to-image-technical-report-released-full-disclosure-of-data-processing-pre-training-and-rlhf-workflow)，论文列表卡为 03-10，项目页标 03-11，非同一次事件。只计新披露的训练奖励差额；03-10 COMET 与 03-14 目录项不搬入。到跨本窗的历史目录就停止，不刷全部仓库。
- **New #15 MoE-X：与小模型排除不同，独立准入通过。** [原榜](https://web.archive.org/web/20250312055327id_/https://arxiv.org/list/cs/new) New #15 与 [官方 v1](https://arxiv.org/abs/2503.07639v1)匹配；03-05 是提交，不挪原榜的北京时间 03-12 公告。完整题摘、[§4.3.2/Eq. 3–7、§5.1/5.3/Tables 1 和 3](https://arxiv.org/html/2503.07639v1#S4.SS3.SSS2)支持 ReLU 专家内部稀疏、用可微的权重列统计近似该 token 将触发多少激活，再决定要算哪些专家。这不等普通路由已经读到专家内部激活，亦不需要实际前向全部专家。印式 `σ` 与平方差统计／加权二阶项混用，不接管精确实现。棋局 2-of-8 下，只给原网络替换路由，Coverage 0.424 → 0.404、Reconstruction 0.734 → 0.740；只在 ReLU expert 基线增此路由为 0.418 → 0.428 和 0.829 → 0.840。不能把棋局 probe 和另做的自然语言自动解释读成可证明的语义独占、因果解释或真实推理延迟。已交作者同步正式条目；整日需读回其处置。

## 整日独立终验：通过

复核者：协调 Codex（非本日报作者）。从实际报告复核北京时间 2025-03-12 的 25 个唯一条目、25 个证据小节和 14 个日源。逐项三类 Books 处置为 **4 整合、4 已有覆盖、17 仅报告**；复用前面的证据与原件回执、纠正过的六个窄入池，不以报告状态或机械校验推语义通过。四个真实书稿改动的独立写后见上文；无余下的写前、写入或写后。

- **MoE-X 的实际稿与处置已回读通过。** [v1 §5.2/Table 2](https://arxiv.org/html/2503.07639v1#S5.SS2)同为 8×124M 的 Switch-S 与 MoE-X-S 在 OpenWeb 列为 18.36 和 19.42 PPL（高更差）；WikiText103 则为 45.22 和 43.80，不能称普遍下降或提升。核到日报保留两组 Table 3、路由统计符号不齐、自动解释检测非因果与全成本，且两处回指 Ch21 路由分数和 Ch5 可读性。独立接受 6 分标准、仅报告；该实验未改变既有先验或选型。
- **来源及分层排除。** 原 CS 榜 570/52/400 三段齐，以 cs.LG 补同事件交叉身份；只签 [按主题发现和有界停止](DISCOVERY.md#第四批及有界主题停止)及 [受影响排除复查](DISCOVERY.md#受影响排除与独立改判)，不是全 1,022 条逐项复读。复用上述五个具名修订，单查 MOE 和理论类的共同误判，不重跑其他日。Google 的另一个 [03-12 原生图像开发官文](https://developers.googleblog.com/en/experiment-with-gemini-20-flash-native-image-generation/)是把 [2024-12-11 已披露的小范围预览](https://developers.googleblog.com/en/the-next-chapter-of-the-gemini-era-for-developers/)开放给更多开发者，并展示交错图文/编辑；未新增训练机制或有比较条件的效果实证，不入候选。Qwen p3、DeepSeek API 与开源周、Moonshot 官博与具名对象、MiMo 发布方对象分别读回所报的邻接或晚于本窗；仅签已列切片，不把仓库创建当首发。OpenAI/Anthropic、Google、Meta、Seed 的补核见上两节。
- **剩余外部保留不阻当日验收。** Z.ai 的目标历史 Research 仍缺，当前 release 与月级里程碑不能定日；百度署名发布是 03-16、可读技术目录为 06-30，不能回填 03-12；MiniMax 现有公开技术目录未跨旧窗，具名 01/M1 发布在窗外。三者只在有原始日期与正文或同期目录时重开，不用于正面证据、Books 或无遗漏断言。混元继承用户暂停，从未访问，只等用户恢复授权。
