# 2025-04-16 Daily：首批材料独立复核

复核者：主线程 Codex（非本日报作者）。仅北京 2025-04-15；核作者 [DISCOVERY](DISCOVERY.md) 所指的实际 arXiv 公告日期、精确 v1 和具名外部原件。本节复核准入和以下正式证据；余下覆盖、待拟 Books 及整日未签。

## 七项 arXiv 正文与知识比差

- **#39 [SLOs-Serve v1](https://arxiv.org/html/2504.08784v1#S3)。通过。** §§3–4 的候选 token 组合与约束不仅包括两个队列先后，还涵盖阶段内 SLO、分组草拟长度及 deadline 计算。超过估计负载时 admission 可以移交/降为可抢占 best-effort；不能在总图里当这些请求免费或仍受相同 SLO。§6 Tables 2–4 中到达过程、语料、模型、A100/H100、允许失败比例共同定义容量，不把高负载不同基线当相同 slack 下的固定倍率。不改 Ch56；概率与预算限定的调度目标已有。
- **#74 [SD² v1](https://arxiv.org/html/2504.08838v1#S3.SS2)。通过。** §3.2/theory MACs 包含 lm-head 负担，非结构稀疏在实测 kernel 环境不能直接兑换延迟；精确稀疏与量化分支均需实际 layout。相同约束下更多省 MAC 不必胜密集草稿，Fig. 7 的计算资源账包含验证、接受损耗。仅报告，不替 Ch48 的按接受进展和 totaltime 选 drafter。
- **#218 [DISC v1](https://arxiv.org/html/2504.09135v1#S3.SS1)。通过窄机制，可提一段 Ch44。** 在给定前缀，逐步 mask 后重归一仅排除死枝；把合法整串的原概率除以总合法质量是另一个目标。若每步可行支持完整、原始合法总质量正且产品计算一致，逐步提议的整串似然可乘所走前缀的局部保留质量来还原原似然，作为接受概率；有限次候选全拒后采用额外重要性重采样，不能签 exact。Theorem 3.1 的显示式在固定 `p_b<1` 时极限是 `1/(1-p_b)`，而文中的 `(1+e)/(1-p_b)` 是该式上界，不是同一个极限；只保低事件质量会提高花费。PPV 的 top-`M`（实验 50）会丢掉低排名合法 token，不能沿用精确支持条件也不能固定 `K` 授无偏。Ch44 现「约束生成还要维护Parser与未来支持」只有预测 future mass 的 HMM surrogate，没有用整串提议的拒绝修正及有限预算残差。作者可拟一短段作为与 lookahead 正交的选择，先回独立 PRE；不得落精度、无偏实测或一般语法保证。
- **#291 [DynaServe v1](https://arxiv.org/html/2504.09285v1#S3.SS3)。通过，Ch55 比差可提。** Lead 到 Follow 的切点可在 prompt 内，也可在若干生成 token 后，同一请求的 token commit 和 KV/位置只交接一次、后半接续；不是动态换 GPU 类型、跨请求重新调批或把层划成流水。实际 workload 长度与合成 Poisson arrival 分开；站在所列 A100/A40 条件下，不拼 static PD 与 colocated 的参照比。Ch55 已讲部分 prefill 及现有阶段重分配，本候选可补**切点能越过首 token**、不能重复 commit/stream 的窄选择，不另起章节；无实际拟段仍不是 PRE。
- **#73 [VL-Rethinker v1](https://arxiv.org/html/2504.08837v1#S3.SS2)。通过。** replay 按绝对 advantage 加权取旧 rollout，不给本轮同质组凭空加奖励；重思训练的 NLL 是另一干预。Table 3 的同 SSR 29.8→32.3 仅在该模型和数据上，不能与同时改筛组的 26.0 比成一因；强迫反思也会改坏正确答案，不把“第二步”当事务真值。Ch33 的采样支持保持、旧策略与回归足以承接，不写书。
- **#672 [The Mirage of Performance Gains v1](https://arxiv.org/html/2504.10020v1#S4)。通过。** Tables 4/5 的 base-rate、mask 和抽样对照直接支持“单一、类别平衡的二元基准涨分不足以证明 grounding”；不能说单一机制解释所有结果或测试 cover 非二元模型能力。Ch66 已把 prevalence、混淆矩阵和在同人口下做独立对照分开；此反证可留报告举例，不需要新书稿。
- **#55 [DCD v1](https://arxiv.org/html/2504.08809v1#S4)。当窗独立家族，准入 2+2+2=6，归因反侧加深通过。** 两个 projector 独立更新并保共享 LM，与 #672 的无训练扰动机制不可混；非二元和 POPE 指标有配置反退，caption/人口不齐时不采取单列排名。没有同解码/二元先验的直接对照，不能说项目排除了 #672 的替代解释。只报告，不改 Ch66 或以评价为生产安全批准。

## 具名纠错与排除

- [OpenAI Preparedness Framework v2](https://openai.com/index/updating-our-preparedness-framework/) 是 04-15 当窗发布，不凭 RSS 日期转成首发分钟。新门槛、提供评测和减缓效果的不同报告职责是实际变更，读公告和定点正文的治理段；不同风险等级有不同实施要求、外部评估受条件制约，不等生产上不会失效。仅核防护治理，不展开安全测试或高风险技术路径。仅报告。
- [Skywork 数据卡 d3dd0a](https://huggingface.co/datasets/Skywork/Skywork-OR1-RL-Data/blob/d3dd0aaddf1f74f14d37331b574ebf5746670645/README.md)：复读实际厂商卡的误发修订与最低更正版 `b48ac2ee`，及 105,055 math/14,057 code。计数按模型逐题抽样并非真难度，修订改变可复现数据版本，应作重要纠错，不重评旧家族。无须下载大 shard，不造数据质量论证。仅报告。
- [GLM 固定 commit](https://huggingface.co/zai-org/GLM-Z1-Rumination-32B-0414/commit/6ae9ac6152a7d85761409d6d6ef201d9e8e8aeb1) 只有 README 使用示例改动，不可代替运行中的工具协议或模型更改，维持排除。#12 是现有多模态 RAG 综述；#67 是范围外的临床应用，不据内容提医疗建议。Seedream 的 04-15 刊卡与 arXiv 正文的最早提交、详文不是同一事件，必须按可读新证据或官方公告各自范围，不倒填方法到本窗。

## Ch44 与 Ch55 写前核准

非作者主线程 Codex。核 [作者完整拟文](BOOKS_HANDOFF.md)、当前完整直接前后段及原件；每处只授一段，不授章末和其它文件范围。有章内并行修改冲突或两肩变化须先复核。

- **Ch44，PRE 通过一处替词。** [实际 Ch44](../../../../../books/part-05-inference-system/44-decode.md#约束生成还要维护parser与未来支持) SHA-256 `fda37f4c598f83c09b9bd5645ac71232c2669481782f8428ada44eec49e21ac2`，git blob `95f3abea7feecc0e93ca9e3dde479e6d56661584`。正好置于原 HMM surrogate 说明与下一节停止/恢复标题之间，不重复前者的 future support。只把拟文「能保证结果合法，却不等于」改为「在合法支持和结束条件满足时可保证结果合法，却不等于」；有限 budget 不能穿透合法终止条件。其它逐字，允许附唯一 `SF-2025-ARXIV-2504-09135`。逐步权重乘积、被接受串的条件分布、重采样上限及 GPU shortlist 造成的支持缺口彼此分开，未把错误等式写入。
- **Ch55，PRE 通过原文。** [实际 Ch55](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#L526) SHA-256 `07949ca954639db826885c4f1408e3a69b4fe43472708e287f2e702c1429fe69`，git blob `1da0fcbc2a0106e804862c75d6e2cf0297280ef7`。左边分割同一请求的 Prefill，右边讲同 GPU 上逻辑阶段干扰，中间本段只补普通交接可过首 token，以及已面向客户端提交的输出不能由下一段盲目重发。此为必要执行约束，不说论文已验证端到端 exactly-once、无中断接管或节省租户 GPU。允许附唯一 `SF-2025-ARXIV-2504-09285`。03-28 的 Adrenaline 实写在另一段且已通过、写位释放，不做并排重写。

## Ch44 与 Ch55 独立写后复核

复核者：主会话（非本日报、拟文与实际章节增补作者）。逐字比对实际段落与批准稿（Ch44 使用 PRE 核准的替词），核对左右完整邻段、原 fallback、两个 source-family 标记均唯一。从实际章全文分别去掉本段、独立标记与下接空行，在内存复算 SHA-256，均精确还原写前摘要；两章 `git diff --check` 无输出。

- **Ch44 POST 通过。** [书稿实际位置](../../../../../books/part-05-inference-system/44-decode.md#L269) SHA-256 `b510021916eb949e3b04de765b4911a1483cb515ada5bc96081b0cc9c8ccadee`；移除本差分还原 `fda37f4c598f83c09b9bd5645ac71232c2669481782f8428ada44eec49e21ac2`。保留左侧 HMM 未来概率代理和右侧终止/恢复，不把被接受候选的条件律外扩到有限预算、重采样或不完整支持。
- **Ch55 POST 通过。** [书稿实际位置](../../../../../books/part-05-inference-system/55-pd-disaggregation.md#L530) SHA-256 `71513a0885cd479364c4a72f6ddab592f3a819afbd45f7563a54d9301169220f`；移除本差分还原 `07949ca954639db826885c4f1408e3a69b4fe43472708e287f2e702c1429fe69`。保留左侧同一请求内按前缀切分、右侧共享 GPU 的逻辑阶段；输出提交位置是续写的工程约束，不是论文验证了故障下的 exactly-once。

两处实际写后均通过，可同步正式 Books 处置、释放章节写位；不签本日其它候选或整日。

## 第二批四项正文与代码差分复核

复核者：主会话（非本日报及证据作者）。只审 [作者第二批证据](EVIDENCE.md#moe-lens-v1) 下列四个精确 v1、一个窗内代码版和实际触发的具名排除；此前已签内容不重读。原榜可定位窗内 New，代码公布以官方精确提交的时标为准。

- **MoE-Lens，证据与仅报告通过。** [§7/Fig.11–12、§8/Fig.13](https://arxiv.org/html/2504.09345v1#S7)中复制样本的大批 MTBench、分开的 RAG 表、70/210 GB 界、各输出上限不是同分母。单 GPU 装不下模型时 CPU KV 工作集能阻挡继续接收，CPU attention 与权重搬运共争带宽；确认作者没有用仿真上界认证真实 SLO，Ch54 已解释分层带宽和活跃容量，无新通用配置。
- **BROS，证据与仅报告通过。** [§5、Fig.13](https://arxiv.org/html/2504.09590v1#S5)两个物理地址方向的 KV slot 共存不同于 prefix 内容复用；RT 压力下需要 CPU 保存和恢复 BE 段。No Bi-cache 在不足时重算，是组合分支反侧；1.23×/1.63× 限 OPT-30B 固定到达率的 TTFT/TPOT 达标率比，不能称时延倍率或独立地址净收益。
- **HERMES，证据与仅报告通过。** [§IV、Figs.5–6 和 §V](https://arxiv.org/html/2504.09775v1#S4)的 80 GPU 分离验证是复用真实到达 trace 的模拟器对照，不是实机；单 client vLLM 可比校准不能转授 80 GPU 精度。嵌入、外部上下文拉取和多分支负载改变排序的证据限作者模拟，Ch56 现有真实尾部验收不改。
- **AlayaDB，证据与仅报告通过，修一条内链。** [§6.1、§9.1/Table 5](https://arxiv.org/html/2504.10326v1#S6.SS1)的比例相对当前最高注意分数，不是累计 top-p 概率。相同 L20、同八任务，Top2000 在表中 SLO 列为 ✗；14.0/25.0 是名为 Retr.KV 的质量子任务列，不是 reclaim/速度数据，保该反侧。作者 `EVIDENCE.md` 的 Ch45 链接上溯仅四层，需改五层并复核目标段，不需要扩大书稿。
- **Kimi-VL-A3B-Thinking e784cd9，版本资格与仅报告通过。** 固定 diff 与 [v1 配置](https://huggingface.co/moonshotai/Kimi-VL-A3B-Thinking/blob/e784cd9efca8f89557c3fa6d2d94f5c5b2a39f53/config.json)实对：greedy 分支及训练期 aux 拓展不动常规推理分支，`noaux_tc` 仍是该版默认，执行训练段会触发断言，不能由 README 或提交名签字。未执行模型代码，不外推到其它家族或运行时。
- **#147 MCP Bridge 不准入成立。** [精确 PDF §3–4](https://arxiv.org/pdf/2504.08999v1)仅独立 REST 包装与现有 transport 的适配；授权和访问隔离仍是后续规划，[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports)已包含 Streamable HTTP，不把第三方接入例算新协议或安全证据。

只签上述分项。新一批和重要变更需着眼必要证据；不把当前 V3 或两处 Books POST 当本日终验。

只授 Harvey 保存两处并作者回读；必须再独立验实际稿、两侧和标记，当前无 POST 或整日签字。交接文件的相对链接应比报告多上溯一层，审核实际章节不以当前错误路径作证。

## 第三批与整日独立验收

复核者：主会话（非当日报、作者证据、Ch44／Ch55 书稿撰写者）。本轮复查 [实际日报 §2–5](../../16/README.md)、[第三批作者证据](EVIDENCE.md#第三批训练和低比特证据)及 [来源原件](SOURCES.md)，继承前两批与两次实际 POST；不重新给已验家族评分。直接对原榜抽出 #12、#67、#179、#265、#303、#459、#491、#498、#1015、#1102，原榜 SHA-256 `4040b44bba8ceaaa74f5a3e4bb463c4dafee3e377631d87f56a3c648974a999b`、页头 April 15，原编号和实际正文身份匹配，不拿提交时间定首公开。

- **#303 Lumos，6 分标准，通过，仅报告。** [§§3.2–3.3、4.2–4.3、Figs. 5–7](https://arxiv.org/html/2504.09307v1#S4)明确 correlation ID、stream 内序及 event 依赖，和空隙推断的 CPU 依赖不等。原位训练回放 3.3% 是对应多配置平均；4.2% 只同一 15B 起始条件下合改 DP/PP，通信时长来自内部集群模型。Fig. 6 是 1 ms 区间内有任一 stream 活动的时长比例，不能认证硬件 SM occupancy。现 Ch69 的实测、估计与重建边界不冲突；保模拟器结果及标定代价。
- **#491 GRPO-LEAD，5 分标准，通过，仅报告。** [§3、§4.4/Table 1、§5.2](https://arxiv.org/html/2504.09696v1#S4)明确正确率与答案长度的奖励，以及归一后按答案正负与组成功率重权。AIME24 由只改长度到加入重权后 Pass@1 0.438→0.458、平均长度 5,275→5,323；加负错答奖励会再变，非严格同成本。Table 1 对 Cons@32 的表注与方法段不同，报告正确隔离该列。Ch33 已分别讲同组正负 credit 与语言/预算回归，不引入固定阈值或本配方。
- **#498 DUMP，6 分标准，通过，仅报告。** [§§3.2–3.3、4.1–4.2/Fig. 2](https://arxiv.org/html/2504.09710v1#S4)是近期绝对组优势驱动下一批权重，并保探索；不是围绕当前已经生成的组加权。八块 A100、7B、K&K 十二个桶、九人物图的纵轴 test answer reward 两个方向属原设置；不给等 token、秒数或普适采样结论。实际 [Ch33](../../../../../books/part-04-training-system/33-grpo.md#L161)已区分采样人口与更新幅度并处理非平稳难度，保本实验作为报告对照。
- **#265 DL-QAT，5 分标准，通过，仅报告。** [§3.2、§4/Tables 3–4](https://arxiv.org/html/2504.09223v1#S4)先学后冻网格，幅值仍在反量化后可学。相同 3-bit g128 网格有／无组幅值 68.3／66.7；学习网格加幅值 67.7 是另一实现。MI250 的表只支持训练模拟；运行期转 BF16，不能迁移为整数量化 kernel 性能证据。
- **#459 QEP，6 分标准，通过，仅报告。** [§5、§6/Tables 1–3](https://arxiv.org/html/2504.09629v1#S6)连续校正追逐原浮点层输出，之后才过离散网格；LLaMA2-7B WikiText2/RTN INT3g128 有收益，INT2 无分组大幅反退。单 V100 的 1.7h 属 70B QEP+RTN 总校准，和 GPTQ 2.9h 不是单因子、不可换算线上吞吐。实际 [Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#L1163)已有实际输入与目标参照的区分，不重复写。
- **#1102 MimiQ v4，重要修订，通过，仅报告。** 实比[旧 v3](https://arxiv.org/html/2407.20021v3)与[新 v4 的成本和位宽段](https://arxiv.org/html/2407.20021v4#S4)，新增 Table 7 明分生成与训练，4k→10k 从 10.31h 到 22.18h 而准确率 62.59→62.91，训练两者都 2.39h；该新增改变预算判断，不再计首发，不把合成成本等同 serving。
- **分层排除成立。** #12 是现有 RAG 分类综述，无新机制；#67 为任务域专用医疗预测，不外推；[#179 PQS Fig. 5](https://arxiv.org/html/2504.09064v1#S5)的 80–95% 稀疏极窄累加和 MNIST／CIFAR10 没有真实 LLM reduction/重排费用，窄算术线索非本日系统候选；[#1015 AdaDim v3](https://arxiv.org/html/2309.15531v3)／[v4](https://arxiv.org/html/2309.15531v4)对 article 内标题、段、表行及图注另作 183 项相同序列对照，未查图像二进制，因此只排未见实质新版差额。#147 复用已审协议反例。
- **日级来源抽核。** 直接解析官方 OpenAI RSS 原件 1,434 条，本窗 Preparedness 04-15 00:00Z 与顾问任命 13:00Z 分开。Anthropic Engineering 实查前档 `d80cf2d25aed662063da156e42cf442aa9740f83fc91ea87fc7ae95da6bdd82d`，后档仅引用邻日独立回执；News 原 `publishedOn=2025-04-15T16:35Z` 已越窗。Seed 直接解析 19 条论文与 17 条博客，论文 830→209→248、博客 2129/2437→2079 越窗，04-15 Seedream 技术材料不能用 04-16 正文代签。核固定 Kimi Thinking 已签、Base 401 分离，不扩大访问。Google Pubs、Z.ai、ERNIE、MiniMax 是明确旧档缺口，具名普通工作未留空；混元按授权暂停，均不支持无遗漏。
- **日级投影。** §3 共 20 个家族，已有三项同家族重要修订不重复评分；两条实际 Books 整合，余项有仅报告理由。AlayaDB 内链已修，未修改任何日期。检查两处先前 POST 的书稿边界及实际门控，没有把分项或校验器当全日语义证据。

结论：通过。可同步日报正文为两处写后已验、全 20 项有分项处置及独立回读；去掉普通待审状态，保上述本窗终态保留和精确复开条件。未代作者修改日报或 Learning State。
