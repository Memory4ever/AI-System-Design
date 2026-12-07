# Daily Research — 2025-01-23

**规范：** V3
**窗口：** 2025-01-22 ～ 2025-01-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T11:50:58+08:00

## 1. 结论

本窗保留 21 个独立材料家族，原 20 项的验收保持有效；新增恢复的 Zep 作者正文已另作独立差分复核。证据审阅为 17 项标准、4 项深入（含两项安全边界核验）。三项已有书稿承载同一机制，其余 18 项仅报告本窗的条件性结果，不改 Books。未把宽元数据、同家族上架或未证日期的材料计入候选。官方当日榜用于恢复已识别的跨日材料，不作为逐篇审阅队列。完整查询和日期字段见 [发现与筛选记录](../_sources/daily-20250123/DISCOVERY.md)；防御和实验边界见[证据记录](../_sources/daily-20250123/EVIDENCE.md)。

三份推理系统材料回答了不同问题：Doubao-1.5-pro 依阶段和算子资源画像选执行策略；Glinthawk 移动 attention/KV，用额外通信和单 token 延迟换离线批量；AdaServe 不搬 KV，而是根据每请求的 TPOT 目标取舍同一轮的验证预算。后训练则不能把较强 checkpoint、更多 inference tokens 和另一个提取答案的模型混成一个处理变量。安全论文同样只支持局部证据：额外推理预算有未改善的反例，模拟机密 collective 的成本不是生产驱动验收。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research/o1 索引](https://openai.com/research/index/?tags=o1) 和当窗发布定点查；找到 [1/22 防御研究](https://openai.com/index/trading-inference-time-compute-for-adversarial-robustness/)，区分 1/21 投资公告与 1/23 Operator。 | 已检查 | 无；仅采用防御证据。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [Newsroom 对应日期切片](https://www.anthropic.com/news?subjects=alignment)，核 1/13 至 1/23 邻近相关项目；Citations 官方标 1/23。 | 已检查 | 当窗主线未核得发布。 |
| SRC-GOOGLE-AI | [DeepMind 目录近窗](https://deepmind.google/research/publications/page/3/) 与 [Google Research 2025-01 档](https://research.google/blog/2025/01/)：已核 MONA、视觉形状/纹理研究和 Parfait；Chain of Agents 博客 1/23。Google 合著的 `2501.10893v1` 由 arXiv 归并一次；按需 OpenReview 只做具名身份检查。 | 受阻 | 一项明确排除访问的 Google/OpenReview 家族未复核；其余已检查切片不受影响。 |
| SRC-META-AI | 当前 [Research](https://ai.meta.com/research/) 不是 2025 历史目录；以 1/21–1/23 站内原件线索与精确作者版补查。Meta AI 合著的 `2501.11747v1` 由 arXiv 保留一次。 | 已检查 | 当前站点呈现不能作为历史全目录；不据检索断言无遗漏。 |
| SRC-QWEN | [Qwen Blog](https://qwenlm.github.io/blog/) 定点查 1/21–1/27 的 MoE、VLM 与上下文；[Global Load Balance](https://qwenlm.github.io/blog/global-load-balance/) 的 1/21 作者机制首发，次日 arXiv 同核心，不重列。 | 已检查 | 无。 |
| SRC-DEEPSEEK | [R1 官方发布](https://deepseek.com/en/news/deepseek-r1/) 与 [API 更新](https://api-docs.deepseek.com/zh-cn/updates/) 核 1/20 事件；`2501.12948v1` 当窗提交、北京时间 1/23 才可确定公告，非本窗事件。 | 已检查 | 无。 |
| SRC-MOONSHOT | [API 博客](https://platform.kimi.com/blog) 跳接 2024-09 至 2025-02；[官方研发目录](https://www.kimi.com/en/blog/) 与 [Kimi Team 报告工程](https://github.com/MoonshotAI/Kimi-k1.5) 定点核同家族。技术报告卡显示 1/20，arXiv 登记不是首发。 | 已检查 | 无。 |
| SRC-TENCENT-HUNYUAN | 本窗按执行约束不查询、重试或替代找该源。 | 受阻 | 本源的 1/22 官方发布档和必要原件未获核验；见 §5。 |
| SRC-ZAI | [智谱 Research](https://www.zhipuai.cn/zh/research) 与 [Z.ai 发布说明](https://docs.z.ai/release-notes/new-released) 当前目录未提供当日切片；转 [THUDM T1 作者公告](https://github.com/THUDM/T1/blob/5dfb8fff7e3bc013f7c48a6be176b2d34d6b1d75/README.md) 和精确论文/SFT 历史。 | 已检查 | 1/22 取作者的论文发布事件，不把历史 commit 当数据首次可见证明。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers) 与 [模型组合目录](https://seed.bytedance.com/en/seed_model_portfolio)，定点核 1/20–1/23；1/22 Doubao-1.5-pro 技术材料留用；UI-TARS 与独立语音原件在先。 | 已检查 | 作者服役硬件、负载、基线等未披露，不用于性能外推。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 及 [PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE)，仅查当窗模型与部署机制；能核验的 [ERNIE 4.5 技术报告](https://ernie.baidu.com/blog/publication/ERNIE_Technical_Report.pdf) 是 6 月。 | 已检查 | 现站不提供 1 月历史全目录；本窗未核得主线原件。 |
| SRC-XIAOMI-MIMO | [MiMo 官方入口](https://mimo.xiaomi.com/) 与首代 [MiMo-7B 作者仓库](https://github.com/XiaomiMiMo/MiMo)；[官方首代说明](https://ir.mi.com/static-files/5aeb45ab-13ba-49aa-b57d-850b73472b58#page=5) 与首代 artifact 是本窗之后。 | 不适用 | 仅指 MiMo 研究来源当时尚未形成，不指小米当时没有 AI 项目。 |
| SRC-MINIMAX | [研究博客](https://www.minimax.io/blog) 与 [MiniMax-01 作者模型许可证](https://github.com/MiniMax-AI/MiniMax-01/blob/main/LICENSE-MODEL)，目标日前后查 01 系列与版本变化，正式 release 1/15。 | 已检查 | 本窗未核得另一重要技术/release。 |
| SRC-ARXIV | `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 的主线主题，DataCite 登记切片 3 页作身份线索、arXiv 官方月分类标题作有界补检；确定批次用日期包络，跨日的具名稿用 [1/22 原始 New 栏](https://web.archive.org/web/20250122115131id_/https://arxiv.org/list/cs/new) 直接恢复。详见 [登记与分页](../_sources/daily-20250123/DISCOVERY.md#来源查询与停止位置)。 | 已检查 | 不按登记总量/全榜断言完整；发现受限作者身份的单项并入 §5 范围保留。 |
| SRC-OPENREVIEW | [ICLR 2025 日期](https://iclr.cc/Conferences/2025/Dates) 与 Google 目录指向的具名 VLM 项；1/22 AoE 的通知截止在北京时间 1/23，不推定整批论文 1/22 首发，不扫会议全量。 | 受阻 | 指定单家族未访问，见 §5；具名形状/纹理项目已有在先版本。 |
| 表外：[Zep 作者发布原档](https://web.archive.org/web/20250122135332id_/https://blog.getzep.com/zep-a-temporal-knowledge-graph-architecture-for-agent-memory/) | 由后续 arXiv 同家族定点触发；已取得当日原发布 HTML 和所链 PDF，两份都在北京 1/22 的存档中真实可读。 | 已检查 | 只为核这个研究家族，不扫描 Zep 全站。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Doubao-1.5-pro](https://seed.bytedance.com/zh/special/doubao_1_5_pro/) | 2025-01-22 | 将阶段与算子瓶颈分别映射执行策略，2+2+2=6 | 标准完成 | 仅报告：厂商具名设计、无受控线上对照。 |
| [T1: Advancing Language Model Reasoning through Reinforcement Learning and Inference Scaling](https://arxiv.org/html/2501.11651v1) | 2025-01-22 | 对照不同 RL 进度与单轨迹推理前缀，2+2+2=6 | 标准完成 | 仅报告：结果限于作者测试与答案提取协议。 |
| [Trading Inference-Time Compute for Adversarial Robustness](https://openai.com/index/trading-inference-time-compute-for-adversarial-robustness/) | 2025-01-22 | 测试推理预算对防御的有效域与失效域，2+2+2=6 | 深入完成 | 仅报告：防御评价不构成权限或鲁棒保证。 |
| [Glinthawk: A Two-Tiered Architecture for High-Throughput LLM Inference](https://arxiv.org/html/2501.11779v1) | 2025-01-22 | 让 attention/KV 与权重算子独立扩，结算逐层通信，2+2+3=7 | 深入完成 | 已有覆盖：`INFER-PD-DISAGGREGATION` [Ch55 A/F 切分](../../../../books/part-05-inference-system/55-pd-disaggregation.md#从-pd-到-pdaf分离是条件化切分不是单向演进)。 |
| [AdaServe: SLO-Customized LLM Serving with Fine-Grained Speculative Decoding](https://arxiv.org/html/2501.12162v1) | 2025-01-22 | 按 SLO 与预期接受进度复用共享验证预算，2+2+3=7 | 深入完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56 调度预算](../../../../books/part-05-inference-system/56-inference-scheduling.md#exclusive-batching-的-phase-switch-是-workload-dependent-state)。 |
| [Parameters vs FLOPs: Scaling Laws for Optimal Sparsity for Mixture-of-Experts Language Models](https://arxiv.org/html/2501.12370v1) | 2025-01-22 | 区分约束不同的 MoE 稀疏度/总容量经验最优，2+2+2=6 | 标准完成 | 仅报告：拟合区间和 FLOP 代理不是部署规则。 |
| [Optimizing Pretraining Data Mixtures with LLM-Estimated Utility](https://arxiv.org/html/2501.11747v1) | 2025-01-22 | 估计域效用做配比，同时用 token 数启发式对照，2+2+2=6 | 标准完成 | 仅报告：目标/语料依赖，未验证一般效用迁移。 |
| [Characterization of GPU TEE Overheads in Distributed Data Parallel ML Training](https://arxiv.org/html/2501.11771v1) | 2025-01-22 | 分解重复的机密 collective 费用及其与反传的重叠，2+2+2=6 | 深入完成 | 仅报告：驱动外模拟的防御成本，不是驱动或隐私验收。 |
| [From Drafts to Answers: Unlocking LLM Potential via Aggregation Fine-Tuning](https://arxiv.org/html/2501.11877v1) | 2025-01-22 | 用 SFT 学合成多个草稿，而非只排序已有答案，2+2+2=6 | 标准完成 | 仅报告：受底模、训练数据和评委所限。 |
| [Improving Influence-based Instruction Tuning Data Selection for Balanced Learning of Diverse Capabilities](https://arxiv.org/html/2501.12147v1) | 2025-01-22 | 校正验证样本影响值标尺再补相对弱项，2+2+2=6 | 标准完成 | 仅报告：启发式标定和受测任务混合。 |
| [EmbodiedEval: Evaluate Multimodal LLMs as Embodied Agents](https://arxiv.org/html/2501.11858v1) | 2025-01-22 | 用任务状态谓词与变化观察检验闭环能力，2+2+2=6 | 标准完成 | 仅报告：仿真、离散动作空间，不证明实体可部署性。 |
| [InternVideo2.5: Empowering Video MLLMs with Long and Rich Context Modeling](https://arxiv.org/html/2501.12386v1) | 2025-01-22 | 分离时序覆盖的 token 预算和局部感知监督，2+2+2=6 | 标准完成 | 仅报告：与视频时长、任务和训练组合绑定。 |
| [DiffDoctor: Diagnosing Image Diffusion Models Before Treating](https://arxiv.org/html/2501.12382v1) | 2025-01-22 | 局部伪影检测反馈有过优化与全图质量反侧，2+1+2=5 | 标准完成 | 仅报告：特定检测器与两模型的局部负结果。 |
| [Mobile-Agent-E: Self-Evolving Mobile Assistant for Complex Tasks](https://arxiv.org/html/2501.11733v1) | 2025-01-22 | 将经验分成宏动作与提示，实证检验复用与先决条件，2+2+2=6 | 标准完成 | 仅报告：同场景露出后续目标与动作失效均制约外推。 |
| [Generating Structured Outputs from Language Models: Benchmark and Studies](https://arxiv.org/html/2501.10868v1) | 2025-01-22 | 分开语法编译、正反实例的约束保持和任务质量，2+2+2=6 | 标准完成 | 仅报告：实际覆盖受 schema 与引擎版本约束。 |
| [FSMoE: A Flexible and Scalable Training System for Sparse Mixture-of-Experts Models](https://arxiv.org/html/2501.10714v1) | 2025-01-22 | MoE 共调度节点内外通信与计算，前反传分别选分块，2+2+2=6 | 标准完成 | 仅报告：特定硬件、路由、模型和实现。 |
| [Ditto: Accelerating Diffusion Model via Temporal Value Similarity](https://arxiv.org/html/2501.11211v1) | 2025-01-22 | 用邻步差分换窄位宽计算，同时结算历史状态流量，2+2+2=6 | 标准完成 | 仅报告：量化与专用加速器研究，不外推通用 GPU。 |
| [Learn-by-interact: A Data-Centric Framework for Self-Adaptive Agents in Realistic Environments](https://arxiv.org/html/2501.10893v1) | 2025-01-22 | 用实际轨迹反构对齐的指令，区分 ICL 与训练消费路径，2+2+2=6 | 标准完成 | 仅报告：局部环境和有生成、过滤、训练成本。 |
| [The Alternative Annotator Test for LLM-as-a-Judge: How to Statistically Justify Replacing Human Annotators with LLMs](https://arxiv.org/html/2501.10970v1) | 2025-01-22 | 相对同协议的人际基线检验模型标注替换，2+2+2=6 | 标准完成 | 仅报告：具名人群/容许差距的统计协议，不核发替代人审。 |
| [Agent-R: Training Language Model Agents to Reflect via Iterative Self-Training](https://arxiv.org/html/2501.11425v1) | 2025-01-22 | 构造错误位置可回到有效轨迹的训练示例，2+2+2=6 | 标准完成 | 仅报告：模拟环境的可恢复性不保证真实动作可回滚。 |
| [Zep: A Temporal Knowledge Graph Architecture for Agent Memory — 作者发布期 PDF](https://web.archive.org/web/20250122135116id_/https://blog.getzep.com/content/files/2025/01/ZEP__USING_KNOWLEDGE_GRAPHS_TO_POWER_LLM_AGENT_MEMORY_2025011700.pdf) | 2025-01-22 | 对话原件和检索图分层；关系分别保留系统摄入时间与外界有效区间，并在 LongMemEval 测跨会话、时间推理与知识更新问答，2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-MEMORY` [Ch77 双时态关系](../../../../books/part-07-agent/77-memory.md#bitemporal-memory-把有效时间与写入时间分开)。 |

## 4. 证据与知识整合

### [Doubao-1.5-pro](https://seed.bytedance.com/zh/special/doubao_1_5_pro/)

1/22「高性能推理系统」在作者产品内区分 prefill 算力与 decode KV/通信压力：prefill 用 chunk pipeline 与跨 query batch，decode attention 用 TP、FFN 用 EP，FFN 两阶段使用 W4A8，attention 使用按每序列分 token 组量化。它描述的是条件化组合，非线上增益归因；9T 同分布训练对照不能当 Serving 对照，硬件、流量、并发、SLO、同协议精度评价未披露。只报告该工程案例。

### [T1: Advancing Language Model Reasoning through Reinforcement Learning and Inference Scaling](https://arxiv.org/html/2501.11651v1)

1/22 [作者论文发布公告](https://github.com/THUDM/T1/blob/5dfb8fff7e3bc013f7c48a6be176b2d34d6b1d75/README.md) 和当天 arXiv New 栏属于同家族，它链接 SFT 数据；数据历史早有提交，权重及 RL 训练数据当时未宣告可用。v1 §3.2/§4 与 Fig. 6–7：用试错和自验证轨迹热启动、RL 继续探索；同底模之后的 checkpoint 在更长截断轨迹上通常更能获益。基础模型从被截断轨迹提取答案，因此不是多轨迹投票、生产延迟或独立 RL 技巧因果对照。

### [Trading Inference-Time Compute for Adversarial Robustness](https://openai.com/index/trading-inference-time-compute-for-adversarial-robustness/)

取 1/22 发布期论文及官方局限。固定 o1-preview/o1-mini 的预算实验里，一些受测风险随额外推理降低，有些不下降且有非单调现象，配置预算与实际有效使用也不同。只记录防御评价与反例，不采用攻击细节、机制复现或生产保证；推理预算不是授权层，不能取消已验独立权限和提交门。

### [Glinthawk: A Two-Tiered Architecture for High-Throughput LLM Inference](https://arxiv.org/html/2501.11779v1)

§4.3/§5–7/Fig. 6 把每序列 KV 与 attention 放在第二 tier，第一 tier 批处理投影/FFN；中间激活按层来回，较大 batch 与更长单 token 时间可以共存。T4 与 CPU 节点原型、ShareGPT 长度分布，不含完备 prefill 路径；H100 等配对是模拟。`INFER-PD-DISAGGREGATION` 的 [Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md#从-pd-到-pdaf分离是条件化切分不是单向演进) 已覆盖按算子异质资源切分、跨池状态/激活、队列和回退取舍。

### [AdaServe: SLO-Customized LLM Serving with Fine-Grained Speculative Decoding](https://arxiv.org/html/2501.12162v1)

§3–6 先起草候选树，按请求 TPOT 目标的预计接受进度选连通节点，再把剩余目标 pass 的 slots 给高预期价值位置；target 才验证。slot 上限取自 profile，路径概率是估计，算法最优依赖给定假设。Llama-2 各档、三类 TPOT 流量与受测 baselines 的 goodput 不等一般尾延迟或随机采样精确性。`INFER-SCHEDULING` 的 [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#exclusive-batching-的-phase-switch-是-workload-dependent-state) 已把预计接受进度放进全局 token budget；[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#verify-length-不是孤立的固定超参数) 独占验证/提交契约。

### [Parameters vs FLOPs: Scaling Laws for Optimal Sparsity for Mixture-of-Experts Language Models](https://arxiv.org/html/2501.12370v1)

§2–4/Figs. 1–4 的 isoFLOP 面改变总参数和专家稀疏度并分别切片。总参数可变时可选更大但每 token 更稀疏的模型；总参数也固定时最优点随约束变化。训练 FLOPs/held-out loss 口径不测专家通信、量化路径或线上时延，经验拟合和下游任务结果不能代替部署验收。仅报告。

### [Optimizing Pretraining Data Mixtures with LLM-Estimated Utility](https://arxiv.org/html/2501.11747v1)

§3–6 比较 Dolma 1.7 的算力和数据受限场景。token 数启发式在部分条件是强基线；UtiliMax 把小规模消融或 MEDU 的目标任务相关估计转成配比提案，不省略配比后的同预算重训。附录可见估计样本/模型依赖与部分域偏差；不外推到新领域或把估计环节与训练墙钟混算。仅报告。

### [Characterization of GPU TEE Overheads in Distributed Data Parallel ML Training](https://arxiv.org/html/2501.11771v1)

v1 §IV–VI 区分输入链路与反传 ring collective，后者重复付出跨信任域保护的开销。§V 的多 GPU 单 CVM 驱动不可得，作者从驱动外加保护原语估算相对普通 DDP 的代价；2/4 GPU 测量和大规模估算不可混作真实 TEE 生产证据。不采用开销倍数或隐私保证，仅报告这个防御验收边界。

### [From Drafts to Answers: Unlocking LLM Potential via Aggregation Fine-Tuning](https://arxiv.org/html/2501.11877v1)

§3–6 的 on-/off-policy 草稿让模型学习输出新综合答案；同底模 SFT、AFT 单次与 AFT 多草稿/聚合分别比较。Llama 3.1 8B、Mistral 7B 的对话结果有评委与数据依赖，草稿生成、额外 prefill 和聚合回合均付费；不把更高 win rate 变成等钱/等延迟下的普遍质量收益。仅报告。

### [Improving Influence-based Instruction Tuning Data Selection for Balanced Learning of Diverse Capabilities](https://arxiv.org/html/2501.12147v1)

§3–5 的验证实例影响列先归一，再相对于已选集合补弱项。UltraInteract 上的 Llama-3-8B/Mistral-7B 对照显示直接排名可能偏向不同标尺任务；七个 test 的宏平均不代表所有任务均赢，估计值不证明因果。仅报告局部数据选择证据。

### [EmbodiedEval: Evaluate Multimodal LLMs as Embodied Agents](https://arxiv.org/html/2501.11858v1)

§3.2/§4、Table 2 在 LEGENT 里由动作改变观察并用谓词判定任务是否完成。采用 448×448 单帧口径，视频模型还需要自视角历史；在此离散动作/24 步预算中，长序列和多目标相对吃亏，不能单独归因给规划或感知，更不证明真实机器人控制。仅报告该评价边界。

### [InternVideo2.5: Empowering Video MLLMs with Long and Rich Context Modeling](https://arxiv.org/html/2501.12386v1)

§3.1–3.2 与 Tables 4–5 对照不同视觉 token 预算、HiCo 与 HiCo+TPO；长视频例子的压缩代价较明显，局部感知训练在一些任务提高但并不普遍。结果限于该底座/训练组合，未证明完整视频保真或生产延迟。1/23 权重公告是另一个事件。仅报告。

### [DiffDoctor: Diagnosing Image Diffusion Models Before Treating](https://arxiv.org/html/2501.12382v1)

§4.2–4.4/Fig. 5/Table 2 中，同一检测器标的伪影置信度下降，独立 ImageReward 并未同向改善；小规模配对人评支持部分伪影改善，无正则长训练可过平滑，有正则也只延后退化。面向局部伪影的损失不拥有整体图像质量验收。仅报告受测 FLUX.1/SD1.5 反例。

### [Mobile-Agent-E: Self-Evolving Mobile Assistant for Complex Tasks](https://arxiv.org/html/2501.11733v1)

§2.2、§3.3、§4.3/App. C 将经验沉淀为 Tips 和有前置状态的动作宏，比较同场景有无 evolution。作者让经验更新看到后续任务 query，且报告捷径前提判断与生成错误；这不是未知目标上的鲁棒性，也不把记忆命中当无条件执行许可。仅报告设计实例。

### [Generating Structured Outputs from Language Models: Benchmark and Studies](https://arxiv.org/html/2501.10868v1)

§4–6 用真实 JSON Schema 与官方关键字正反实例套件分别验编译、过度/不足约束与任务正确；Table 6 有编译错误较少但错收非法实例较多的历史引擎结果。效率比较需固定共同覆盖的 schema，封闭 API 与开源的底模不同，不能据此做普遍排名、语义正确性或工具授权判断。仅报告运行时独立验收实例。

### [FSMoE: A Flexible and Scalable Training System for Sparse Mixture-of-Experts Models](https://arxiv.org/html/2501.10714v1)

§3–6 profile MoE 模块的通信和算子成本，把跨节点 dispatch/combine 与节点内并行通信、expert GEMM 重叠；反传的梯度聚合单独选分块。配置层和 GPT-2/Mixtral 结果是不同实验；硬件、互联、路由和 baseline 绑定且 Table 3 与文字的 A6000 每节点数量口径冲突，不引用倍数。仅报告选择排程的实例。

### [Ditto: Accelerating Diffusion Model via Temporal Value Similarity](https://arxiv.org/html/2501.11211v1)

§III–V 对 8-bit 量化扩散观察邻步残差较窄，在线性层保上步结果以做差分计算；保留历史状态和为非线性重建会付出额外访存，因此部分层留在原路径。专用混合位宽/跳零架构的研究结果不构成通用 GPU 或任意模型/采样策略的提速证据。仅报告。

### [Learn-by-interact: A Data-Centric Framework for Self-Adaptive Agents in Realistic Environments](https://arxiv.org/html/2501.10893v1)

§2–4 对环境实际走过的轨迹反构语义匹配的指令，然后过滤，用于 ICL 或 SFT；支撑局部的数据/轨迹对齐，不证明对新网站、权限边界或所有任务的推广。不同评测的验收机制和预算不能合并，合成、交互、检索以及训练均付费。仅报告。

### [The Alternative Annotator Test for LLM-as-a-Judge: How to Statistically Justify Replacing Human Annotators with LLMs](https://arxiv.org/html/2501.10970v1)

§3–6 对同批题轮流留出一人，将模型和该人相对其余标注者的匹配作成对比较，允许预设差距并校正多重检验。人群能力、任务分歧与潜在污染限制解释；不能用通过某组人际比较验证专家真值或跨任务替代。仅报告。

### [Agent-R: Training Language Model Agents to Reflect via Iterative Self-Training](https://arxiv.org/html/2501.11425v1)

§3–4 比较成功轨迹、直接修订和由搜索选出可纠错分支的迭代 SFT；在三种模拟任务里看到错误轨迹继续与成功率改进，不能拆出预算不变下的单环节因果或迁移到真实状态操作。不提供复现或自动化执行，只报告受控恢复证据与生成/搜索/重训成本。

### [Zep: A Temporal Knowledge Graph Architecture for Agent Memory — 作者发布期 PDF](https://web.archive.org/web/20250122135116id_/https://blog.getzep.com/content/files/2025/01/ZEP__USING_KNOWLEDGE_GRAPHS_TO_POWER_LLM_AGENT_MEMORY_2025011700.pdf)

作者原始 HTML 显示北京 1/22 发布，而且同时日快照保有链接与 PDF；不是从较晚的 [arXiv v1](https://arxiv.org/abs/2501.13956v1) 反推。原 PDF §§2.1、2.2.3 与 §3：对话作为原始 episode 留存，实体和关系是派生索引。时间解析以消息引用时刻为参照；同一条关系分别记录系统何时创建/判废和事实何时有效/失效。新增冲突关系可以结束旧关系的有效期，而不抹除源 episode。这样支持区分「何时发生」与「何时获知」，但冲突识别仍由受条件限制的模型承担，图索引和实体归并有额外成本，不能当事实认证。

作者 §§4.2–4.3 表 1–3 中，短会话 DMR 对完整上下文的差距很小；更长 LongMemEval 中，知识更新切片在 GPT‑4o 上改善、在 GPT‑4o‑mini 上反退，两个模型的 single-session-assistant 切片都下降。全上下文与检索的差异也包含上下文构造与预算，不是只变双时态的消融，未单测乱序摄入、迟到更正或按系统时点查询。作者未跑成可比较的 LongMemEval/MemGPT 路径；不据此推出战胜全部记忆系统、端到端费用或生产时延。Ch77 已说明双时态与冲突 authority 以及索引视图的区别，不另改书。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。只在获得对应原件时定点重开，不扩大窗口。

- `SRC-TENCENT-HUNYUAN`：本次明确不查询或替代恢复此源，1/22 的原始官方发布档、具体版本正文及日期未复核；arXiv 通用发现中识别 `2501.10967` 作者归属于受限源后立即停止，不作候选、内容或归属结论。只有访问约束解除并提供本窗官方目录或带日期的确切发布原件，才重开该来源的本窗检查。
- `SRC-GOOGLE-AI` / `SRC-OPENREVIEW`：被限制的单独家族 `FDruZlKWUb` 未访问，不为日期或内容做结论。只有明确解除限制且获得可查首公开时间的精确原件，才对该 ID 重开，不重查其他 Google 家族或整会。

原 arXiv 具名普通日程跨日项已按 [1/22 New 栏直接恢复](../_sources/daily-20250123/DISCOVERY.md#假日跨界的定点恢复批次-d) 并逐项处置；超出本次明确访问边界的项目不恢复。

窗外、与本窗不混收：[MONA](https://arxiv.org/abs/2501.13011v1) 的 arXiv 包络及[作者组技术发布](https://gdmalignment.substack.com/p/mona-a-method-for-addressing-multi-step-reward-hacking) 指向北京时间 1/23；1/22 的 DeepMind 目录摘要不能替代完整原件。[UI-TARS](https://seed.bytedance.com/en/public_papers/ui-tars-pioneering-automated-gui-interaction-with-native-agents) 与 [Qwen 全批均衡](https://qwenlm.github.io/blog/global-load-balance/) 为在先的 1/21 作者事件。

## 6. 复核

复核者：`/root`（原日报，作者 `/root/jan23_author`）；`/root/jan23_zep_audit`（Zep 差分，非差分作者）。

结论：通过

按批次核了 20 个入选家族的题摘、日期、精确版本、必要证据和 Books 处置。直接从当年 arXiv 日榜 New 栏独立确认原跨日清单；恢复不改变在先的 Qwen、UI-TARS 家族归属。抽查 VARGPT、风险概念文、DeepMind 摘要目录等排除理由，不声称重读全日榜。修正了 T1 数据提交与作者发布的区别、GPU TEE 驱动外开销模拟、AdaServe 的配置预算、EmbodiedEval 的观察接口与 VARGPT 的无独立对照。已有的跨层切分、验证预算与结构验收论点不重复写书，未复现实验。

机械检查：V3 单日报校验、相对链接及空白检查通过，不替代上述语义复核。

新增差分独立实取并读取 1/22 作者 HTML、原 PDF，校验 PDF SHA-256，并对照 1/27 官方 New 栏与 arXiv v1 的同作者、双时态关系更新及评价。明确区分 LongMemEval 的知识更新切片与未单测的迟到摄入；记录 4o/mini 的反侧，不从该研究归因双时态的净收益。Ch77 相同论点已实际核过，无需改书。只重验新增项，不重抓旧 20 项。
