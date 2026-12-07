# Daily Research — 2025-04-16

**规范：** V3
**窗口：** 2025-04-15 ～ 2025-04-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T23:30:40+08:00

## 1. 结论

本日 20 个家族均已完成证据审阅及独立回读：[整日验收通过](../_sources/daily-20250416/INDEPENDENT.md#第三批与整日独立验收)。17 项为当窗新候选，3 项为同家族重要修订，不重复评分。DISC 与 DynaServe 已分别整合进 Ch44、Ch55，两处[实际写后均通过](../_sources/daily-20250416/INDEPENDENT.md#ch44-与-ch55-独立写后复核)，其余 18 项仅报告。本窗外部缺口按 §5 保留，不构成正面证据或无遗漏声明。

推理中，阶段 SLO 可以决定每轮 token 配额，也可以决定一个请求在哪里交接，两者不是同一调度变量。生成中，草稿少做 MAC 不代表端到端更快，逐步合法也不代表按原模型在完整合法事件上取样。两类结论都需要匹配对照；POPE 仪表上的改善还可能来自答案基率和采样规则。

## 2. 来源覆盖

[实际原件和来源停点](../_sources/daily-20250416/SOURCES.md)；[首批、公开时间与代表排除](../_sources/daily-20250416/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research Index 邻后回放和官方 RSS 1,434 条；窗内两条正文明细，Preparedness v2 及 beta。 | 已检查 | 一项流程修订、一项行政；GPT-4.1 及 o3/o4-mini 各有真实窗界。 |
| SRC-ANTHROPIC | Research、News 夹窗，`research` 同正文北京 04-16 00:35；Engineering 本日实取 04-07，复用实际 04-25 夹界，并核 04-18 官文。 | 已检查 | 只限三路可见目录；后档不是本日重新实取。 |
| SRC-GOOGLE-AI | DeepMind Publications p3 04-08／04-22，Research Blog 四月 04-08／04-17；DolphinGemma 官文北京 04-14 21:00。 | 受阻 | Pubs 直路径 CDX 空，官方年过滤和邻后档不能给日级；待本窗带日原件。 |
| SRC-META-AI | 实际 04-15 FAIR Research（精选）、p9 的 04-14 ARD／04-16 Locate 3D、Blog p5 与 04-17 官宣批次。 | 已检查 | 限已读的可见目录与具名身份；不以精选页宣称全 FAIR。 |
| SRC-QWEN | 官方博客 p3、p2 相邻页 03-28 QVQ-Max／04-29 Qwen3。 | 已检查 | 只限实际博客切片。 |
| SRC-DEEPSEEK | 官网页动态实提 03-25 V3-0324／05-28 R1；API 日志 03-24／05-28。 | 已检查 | 两个实际可见入口；不重开窗外模型资产。 |
| SRC-MOONSHOT | 平台 Blog 04-07／05-06，早稿 Kimi-VL 去重；Thinking 北京 04-15 00:03:46 固定代码修订。 | 已检查 | Instruct 可见窗内是 README，Base 提交接口 401 不重试；只采用 Thinking 固定 diff 与配置。 |
| SRC-TENCENT-HUNYUAN | 按用户暂停，未访问。 | 受阻 | 用户解除后才重开。 |
| SRC-ZAI | Research 现行目录与档案定位；GLM-Z1-Rumination 04-15 固定差分只有 README。 | 受阻 | 直路径窗内档空、最近 2026-06-28；需本窗带日官方旧目录或正文。 |
| SRC-BYTEDANCE-SEED | 实取论文 token40、官博 token0，夹窗唯一稿卡是 04-15 Seedream 摘要；北京 04-16 精确 v1 提交及官博另计。 | 已检查 | 仅原始目录已读；同日技术稿不足，不用窗后版本填。 |
| SRC-BAIDU-ERNIE | 现行技术博客、X1/Turbo、精确窗 CDX 与最近目录定位。 | 受阻 | 最近 06-30 已离窗，等待可定日历史目录或当窗官方原件。 |
| SRC-XIAOMI-MIMO | 首个注册开放系列，首发资产北京 04-30。 | 不适用 | 限 MiMo 注册线。 |
| SRC-MINIMAX | 英文当前博客及邻日前档、04-02 Speech-02；精确 Agent CDX 与中英旧目录边界。 | 受阻 | 中文/Agent 最近已到 2026，等待相邻带日目录或本窗技术正文。 |
| SRC-ARXIV | 04-15 官方 CS 原榜，New 898 / Cross 70 / Replacement 556；训练、量化、推理、评价与具名重要修订均有实际处置。 | 已检查 | 非作者已分层抽检；限项目相关主题及具名跨类线索，不将原榜改作逐篇队列。 |
| 表外：[Skywork](https://huggingface.co/datasets/Skywork/Skywork-OR1-RL-Data) | 04-15 数据提交、固定数据卡、固定文件树。 | 已检查 | 不称已复算 119,112 条难度，不由数据纠错重复申报原训练结果。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SLOs-Serve v1](https://arxiv.org/html/2504.08784v1) | 2025-04-15 | 不同阶段/应用的 SLO 直接决定 token 分配、chunked prefill 与可选草稿；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch56 已有进度包络、批预测与过载处置，保该组合的局部指标 |
| [SD² v1](https://arxiv.org/html/2504.08838v1) | 2025-04-15 | 自蒸馏稀疏草稿的接受与成本反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch48 已有 draft/verify 实际成本判据，保实测 dense 反侧 |
| [Efficient and Asymptotically Unbiased Constrained Decoding for Large Language Models v1](https://arxiv.org/html/2504.09135v1) | 2025-04-15 | 区分逐步合法和完整事件条件分布，校正有限集合；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-DECODE` [Ch44：约束生成还要维护Parser与未来支持](../../../../books/part-05-inference-system/44-decode.md#约束生成还要维护parser与未来支持)；实稿独立 POST 通过 |
| [DynaServe v1](https://arxiv.org/html/2504.09285v1) | 2025-04-15 | 请求的 Lead/Follow 切点可落在 prompt 中或 early decode 后；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-PD-DISAGGREGATION` [Ch55：共驻与分离之间](../../../../books/part-05-inference-system/55-pd-disaggregation.md#共驻与分离之间把同一资源池分时或分区使用)；实稿独立 POST 通过 |
| [VL-Rethinker v1](https://arxiv.org/html/2504.08837v1) | 2025-04-15 | 非零优势旧样本限时 replay，加独立二段反思训练；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch33 的零优势规则保留，该 VLM 结果无严格等预算反思归因 |
| [The Mirage of Performance Gains v1](https://arxiv.org/html/2504.10020v1) | 2025-04-15 | 二元基率/采样消融反证；3 + 1 + 2 = 6，具名纠错加深 | 深入完成 | 仅报告：限定 POPE 归因反侧，Ch66 已讲二元基率、混淆矩阵与对照 |
| [Decoupling Contrastive Decoding: Robust Hallucination Mitigation in Multimodal Large Language Models v1](https://arxiv.org/html/2504.08809v1) | 2025-04-15 | 学习而非手工破坏视觉负路，区分非二元支持与基率未控；2 + 2 + 2 = 6，具名反证加深 | 深入完成 | 仅报告：局部投影效果及表内反侧，非一般 grounding |
| [OpenAI Preparedness Framework v2](https://openai.com/index/updating-our-preparedness-framework/) | 2025-04-15 | 量测、减缓依据、上线与开发 gate 分责；2 + 2 + 2 = 6，发布安全约束加深 | 深入完成 | 仅报告：厂商版本流程，非部署安全证明 |
| [Skywork-OR1-RL-Data 修正](https://huggingface.co/datasets/Skywork/Skywork-OR1-RL-Data/blob/d3dd0aaddf1f74f14d37331b574ebf5746670645/README.md) | 2025-04-15 | 重要修订：[已有家族](../14/README.md#3-候选与判断)的数据难度字段错误与最低修正版，不重复评分 | 深入完成 | 仅报告：固定版本事实不等新训练机制 |
| [MoE-Lens: Towards the Hardware Limit of High-Throughput MoE LLM Serving Under Resource Constraints v1](https://arxiv.org/html/2504.09345v1) | 2025-04-15 | CPU KV 容量进入 MoE 活跃 token 性能模型，约束混合执行调度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限的大批 MoE 吞吐及 CPU 资源竞争，不代替 Ch54 的分层资源判据 |
| [Efficient LLM Serving on Hybrid Real-time and Best-effort Requests v1](https://arxiv.org/html/2504.09590v1) | 2025-04-15 | RT/BE 双向分配及冲突时按 slot checkpoint；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体布局与配套对照，不能单归布局或证明 BE 保障 |
| [Understanding and Optimizing Multi-Stage AI Inference Pipelines v1](https://arxiv.org/html/2504.09775v1) | 2025-04-15 | 多阶段事件模型用于比较瓶颈和 batching 反转；2 + 2 + 2 = 6 | 标准完成 | 仅报告：阶段假设及可验证性，不用模拟替 Ch56 的真实调度验收 |
| [AlayaDB: The Data Foundation for Efficient and Effective Long-context LLM Inference v1](https://arxiv.org/html/2504.10326v1) | 2025-04-15 | 用相对 Attention 峰值的范围查询代替固定数量，绑定索引和 TPOT；2 + 2 + 2 = 6 | 标准完成 | 仅报告：与 Ch45 的累计质量 Top-p 不同，未证普遍质量与冷启动改善 |
| [Kimi-VL-A3B-Thinking support training 固定代码](https://huggingface.co/moonshotai/Kimi-VL-A3B-Thinking/commit/e784cd9efca8f89557c3fa6d2d94f5c5b2a39f53) | 2025-04-15 | 重要修订：[旧家族](../11/README.md#3-候选与判断)加入显式训练路由，默认 `noaux_tc` 仍受断言；不重复评分 | 深入完成 | 仅报告：代码与默认配置的兼容边界，非训练或模型发布结果 |
| [Lumos v1](https://arxiv.org/html/2504.09307v1) | 2025-04-15 | 从 trace 恢复跨 stream 依赖，再改训练配置图；2 + 2 + 2 = 6 | 标准完成 | 仅报告：原型回放与带外时长模型的受限估算 |
| [GRPO-LEAD v1](https://arxiv.org/html/2504.09696v1) | 2025-04-15 | 组内正确回答长度奖励与归一后正负优势重权；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部反侧；Ch33 已有按成功率调正负 credit |
| [DUMP v1](https://arxiv.org/html/2504.09710v1) | 2025-04-15 | 按来源近期绝对组优势加探索，调下一批采样混合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部合成课程，不证明最优采样 |
| [DL-QAT v1](https://arxiv.org/html/2504.09223v1) | 2025-04-15 | 冻结初学量化网格，将低秩权重与组幅值分开优化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：量化训练消融，不授实际整数部署吞吐 |
| [QEP v1](https://arxiv.org/html/2504.09629v1) | 2025-04-15 | 逐层 PTQ 把上游浮点参考与量化输入分开并移目标权重；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49 已有上游误差与原目标，保极低位反退 |
| [MimiQ v4](https://arxiv.org/html/2407.20021v4) | 2025-04-15 | 重要修订：[v3 旧稿](https://arxiv.org/html/2407.20021v3)的成本和 W/A 位宽对照扩展；不重复评分 | 深入完成 | 仅报告：合成与量化训练成本分账，不是运行期效能 |

## 4. 证据与知识整合

### [SLOs-Serve v1](https://arxiv.org/html/2504.08784v1)

§3–4 将阶段 deadline 和 batch 时间模型用于 token/chunk/草稿联合规划，紧急过载仍走重新路由或 best-effort。§6 的 2.2× 平均容量受模型、4×40GB A100 及每 10 token 统计 TPOT、低于 10% SLO 违约定义限定，不把降级请求写成已达标。[配置和反侧](../_sources/daily-20250416/EVIDENCE.md#slos-serve-v1)。

### [SD² v1](https://arxiv.org/html/2504.08838v1)

§2–3、Fig.7：目标自产数据可提高剪后草稿的接受长度，理论 MACs 降低及草稿实测加速均未使所测压缩分支在整轮超越 dense。独立比较 head/验证、拒绝次数和蒸馏成本，不能批准任意稀疏硬件快于 dense。[配置和反侧](../_sources/daily-20250416/EVIDENCE.md#sd²-v1)。

### [Efficient and Asymptotically Unbiased Constrained Decoding for Large Language Models v1](https://arxiv.org/html/2504.09135v1)

§3 Theorem 3.1 和 §7.1 区分有限集合内整串条件化与逐 token 合法；精确支持、合法质量非零下随尝试预算增大收敛，低合法质量时更贵。其期望式的实际极限与文中错写成极限的上界不同；§4 的 A100、top-50 前缀校验和 `K≤4` 是有限工程折衷，top-50 可能失去合法支持，不由检索指标保证无偏。[Ch44 实稿](../../../../books/part-05-inference-system/44-decode.md#约束生成还要维护parser与未来支持)保留逐步 mask、整串接受和有限预算重采样之间的区别；[公式勘误](../_sources/daily-20250416/BOOKS_HANDOFF.md#ch44对完整候选做接受校正)不写成运行成本承诺。

### [DynaServe v1](https://arxiv.org/html/2504.09285v1)

§3–5：同一请求的 Lead/Follow 边界可让 Follow 补 prompt，也可越过首个生成 token；不是改派 GPU 常驻角色。接续须保 KV、位置及输出提交边界，不声称论文证明了安全重试。§6 的 A100/A40、真实长度及合成 Poisson 到达限定评价，capacity 与另测长 prompt goodput 分读。[Ch55 实稿](../../../../books/part-05-inference-system/55-pd-disaggregation.md#共驻与分离之间把同一资源池分时或分区使用)仅整合请求切点和续写约束。

### [VL-Rethinker v1](https://arxiv.org/html/2504.08837v1)

§3–4：SSR 选择曾有非零优势的旧样本，不是替当前全错/全对组补出信号；第二阶段强制二段并加只作用于正确二段的 NLL。Table 3、Fig.7 支持局部配方收益，也见重想改坏初答；无等输出预算的普遍反思能力保证。[训练时钟和消融](../_sources/daily-20250416/EVIDENCE.md#vl-rethinker-v1)。

### [The Mirage of Performance Gains v1](https://arxiv.org/html/2504.10020v1)

§4–5、Tables 4–5：POPE 类别均衡时，仅调预测基率或改变采样就能提升指标，原对比解码的正分数不充分证明真实视觉 grounding。#55 是学习投影的另一实现，不在自动否定范围。[具名反证及范围](../_sources/daily-20250416/EVIDENCE.md#the-mirage-of-performance-gains-v1)。

### [Decoupling Contrastive Decoding: Robust Hallucination Mitigation in Multimodal Large Language Models v1](https://arxiv.org/html/2504.08809v1)

§4–5 用冻结 LLaVA 的独立视觉投影学习正/负条件，推理需两条路径；Tables 1–3 有非二元对照，也有局部倒退和 POPE 子集标注不一致。没有同预算的基率/mask 独立负对照，既不搬 #672 概括性否定，也不把 DCD 局部改善当普遍 grounding。[配对范围与具体反例](../_sources/daily-20250416/EVIDENCE.md#dcd-v1同榜不等价对照)。

### [OpenAI Preparedness Framework v2](https://openai.com/index/updating-our-preparedness-framework/)

v2 把能力报告、减缓充分性及剩余风险分开，High 与 Critical 对开发/部署约束不同；保留重新评估及外部风险改变的例外条件。相对 beta 的版本比较仅覆盖防御性发布流程，不应当作已达安全门槛或已做外部独立测试。[原件和边界](../_sources/daily-20250416/EVIDENCE.md#openai-preparedness-framework-v2)。

### [Skywork-OR1-RL-Data 修正](https://huggingface.co/datasets/Skywork/Skywork-OR1-RL-Data/blob/d3dd0aaddf1f74f14d37331b574ebf5746670645/README.md)

卡明确早期误发难度字段错误。北京时间 04-15 16:02:05 数据修正，16:31:20 版卡确定字段、math/code 分割与按三个模型分别去掉难度 0、16；不回填早稿训练证明，亦不声称复算样本。[固定版本和 Z.ai 代表排除](../_sources/daily-20250416/EVIDENCE.md#skywork-数据纠错与-zai-文档差分)。

### [MoE-Lens: Towards the Hardware Limit of High-Throughput MoE LLM Serving Under Resource Constraints v1](https://arxiv.org/html/2504.09345v1)

§5–8 用 CPU KV 可支撑的活跃 token 数与 GPU 饱和点安排 prefill/decode 混合批。A40/BF16、大批复制 MTBench 的吞吐，不是在线服务时限；Fig.11 最大 12.4× 与 Fig.12 RAG 最大 25.5× 分读，Fig.13 还有 CPU attention 与权重搬运带宽相争的实测反侧。[必要证据](../_sources/daily-20250416/EVIDENCE.md#moe-lens-v1)。

### [Efficient LLM Serving on Hybrid Real-time and Best-effort Requests v1](https://arxiv.org/html/2504.09590v1)

§4–5 的 RT/BE 两路在同一块内相向增长，冲突时只保存将被覆盖的槽位；不是共享相同 KV 内容。§7 的合成 BE 下，Fig.13 改布局并把对照设为缺块重算，达标率比不等延迟或单算布局收益；部分配置牺牲 BE 吞吐。[配置与反侧](../_sources/daily-20250416/EVIDENCE.md#bros-v1)。

### [Understanding and Optimizing Multi-Stage AI Inference Pipelines v1](https://arxiv.org/html/2504.09775v1)

§III–V 的 HERMES 把 RAG、读 KV 与生成及传输放进一套事件模拟，可比较负载变化后的策略排名。单 client 对真实 vLLM，80 GPU 对另一个模拟器；机架能耗来自模型，不能当实测或 SLO 承诺。[验证边界](../_sources/daily-20250416/EVIDENCE.md#hermes-v1)。

### [AlayaDB: The Data Foundation for Efficient and Effective Long-context LLM Inference v1](https://arxiv.org/html/2504.10326v1)

§6.1 用相对当前峰值而非累计 Attention 质量决定候选范围，近似索引不能保证召回。§9 的长窗 BF16/L20 比较从预建索引起算，和 CPU 已存上下文后的首 token 试验分开；Retr.KV 有反侧，不把 0.24 s 门槛推广到冷启动或任意流量。[条件与 Ch45 比差](../_sources/daily-20250416/EVIDENCE.md#alayadb-v1)。

### [Kimi-VL-A3B-Thinking support training 固定代码](https://huggingface.co/moonshotai/Kimi-VL-A3B-Thinking/commit/e784cd9efca8f89557c3fa6d2d94f5c5b2a39f53)

窗内代码引入不同于已有推理执行的 training 路由与条件辅助 loss；同 SHA `noaux_tc` 默认训练态仍有断言，不能将明确新增分支读成默认 checkpoint 可训练。仅静态检查，不复现训练或宣称新权重。[修订与反侧](../_sources/daily-20250416/EVIDENCE.md#kimi-vl-thinking-窗内训练代码修订)。

### [Lumos v1](https://arxiv.org/html/2504.09307v1)

Kineto 事件重建计算与通信依赖，修改 DP／PP 后再估新配置，不直接改 TP。H100/GPT-3 的同配置回放平均误差 3.3%；另一项同时改 DP、PP 的误差 4.2%，依赖专有新 kernel 时长模型。都不证明新配置不会 OOM 或可准确预测能耗。[必要证据](../_sources/daily-20250416/EVIDENCE.md#第三批训练和低比特证据)。

### [GRPO-LEAD v1](https://arxiv.org/html/2504.09696v1)

在正确回答内部给长度奖励，并按组成功率重权正负优势。7B/AIME24 消融在重权上加入错误惩罚后，Pass@1 0.458→0.470，平均长度 5,323→6,104；不是无条件更短。正文与表注对 Cons@32 定义相冲突，不据此解释覆盖或投票。

### [DUMP v1](https://arxiv.org/html/2504.09710v1)

每个难度桶近期绝对组优势加探索项，改下一批训练来源，而非重加权已生成梯度。Qwen2.5-7B 在九人物合成逻辑题桶的 test answer reward 超过 0.5，均匀基线低于 0；只按步数和 reward 读，不等于正确率、等 tokens 或真实墙钟。

### [DL-QAT v1](https://arxiv.org/html/2504.09223v1)

先学再冻结量化 scale/bias，组幅值仍可在反量化后调整。LLaMA-7B/g128 的 3-bit 消融中，同一冻结网格有／无组幅值的常识均分 68.3／66.7。MI250 上训练为模拟量化，实际推理反量化到 BF16，不把参数和训练内存换成部署吞吐。

### [QEP v1](https://arxiv.org/html/2504.09629v1)

用量化上游输入拟合原浮点目标，先作连续校正再使用既有 PTQ。LLaMA2-7B 的 WikiText2/RTN INT3g128 PPL 6.662→6.330；无分组 INT2 大幅反退。V100 表中的 QEP+RTN 时间和 GPTQ 是不同组合的预处理，不是在线吞吐或 QEP 单因子。

### [MimiQ v4](https://arxiv.org/html/2407.20021v4)

新增 ViT-B 总成本以合成 1k／4k／10k 分出 4.37／10.31／22.18 h，准确率 59.32／62.59／62.91；训练均 2.39 h。新增位宽敏感性限所测 ViT，不外推运行期性能或统一位宽。[版本增量](../_sources/daily-20250416/EVIDENCE.md#mimiq-v4-重要修订)。

## 5. 缺口与下一步

- **本窗终态保留项：** [Google Pubs、Z.ai、ERNIE、MiniMax 的实际档界](../_sources/daily-20250416/SOURCES.md)以及 Kimi-VL Base 的 401 限制；仅在得到本窗带日官方目录、具名官方正文或原提交可正常访问时定点重开。Seedream 的 04-15 原卡不足以证机制与反侧，需要同窗当时技术原件；不拿 04-16 或六月稿补前。混元仅在用户解除后恢复。本窗限制不支持正面证据、Books、无遗漏或性能及安全保证。

## 6. 复核

复核者：主会话（非本日报、作者证据及 Ch44／Ch55 书稿增补作者）。

结论：通过

[第三批与整日独立验收](../_sources/daily-20250416/INDEPENDENT.md#第三批与整日独立验收)实读五篇精确 v1 与 MimiQ v4 差分，核验具名排除、分层样本及来源停点，继承前两批证据和 Ch44／Ch55 两次实际写后复核。全 20 项均有独立回读及处置，AlayaDB 的 Ch45 内链已按回执修正。外部边界见 §5。
