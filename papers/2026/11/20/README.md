# Daily Research — 2026-11-20

**规范：** V3

**窗口：** 2026-11-19 ～ 2026-11-19

**状态：** 完成

**Books：** 纳入本次

**检查时间：** 2026-11-20T10:10:08+08:00

## 1. 结论

- **性能状态不是代理信号。** OpenAI 用线上指标回到原基线或拆出残余问题来关闭回归，不以部署成功结案（Ch81）；Cap-and-Track 用资源处明确的容量拒绝驱动异步派发，不能拿未知超时当反馈，也不能忽略高峰低优先级等得更久的代价（Ch56）。
- **用便宜指标筛选，用真实消费路径验收。** 同前缀 KL 能让量化搜索更快，但候选自回归生成仍可能循环或截断，发布必须另验（Ch49）；在约定的流量和解析器下，可为省略消息后答案变化的概率设统计上界，但不能因此跳过独立验证，且每次请求都要付探针成本（Ch82）。
- **把 World Model 要证明的对象拆开。** 模型对动作敏感并不给出同一扰动的反事实；有多条未来也不等于每种结局频率对。Ch25 分别补反事实的短时条件、每历史频率、独立步幅标尺与修订/过滤资格，不把这些局部证据当真实动力学或部署安全。
- 本窗共 56 个独立候选家族，41 项标准、15 项深入均完成必要审阅；12 项实际整合、2 项已有覆盖、42 项仅报告。[筛选记录](../_sources/daily-20261120/SOURCES.md)另列原始命中与有界范围。Books 写后已通过 Ch25 六项，Ch49 量化排序代理与真实长生成，Ch56 公平调度与异步准入两项，Ch81 恢复验证，Ch82 发前省略消息的统计资格，Ch84 空闲挂起后的写者代际与继续资格。没有普通待办；三处来源限制隔离，不支撑完整覆盖声明。

## 2. 来源覆盖

查询、停止点与代表性排除见[来源记录](../_sources/daily-20261120/SOURCES.md)；下表不将目录的抓取或搜索命中记为证据完成。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index](https://openai.com/research/index/)最新为 11-18；[Engineering](https://openai.com/news/engineering/)由 11-19 的 Performance Factory 至 11-18 的 sandbox，回原始正文判定 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) Most recent 由 11-17 Science 至 11-16 Frontier Red Team；日期补检的 IPO 新闻不属于研究 | 已检查 | 无 |
| SRC-GOOGLE-AI | [DeepMind 新闻](https://deepmind.google/blog/)当月顶部项目回官方日级原文；[Google Research Blog](https://research.google/blog/2026/11/)11-19 仅见范围外的量子游戏条目；[Pubs](https://research.google/pubs/)已有两条具名相关论文定点对照 | 受阻 | Pubs 年份字段无法代替目标日发布索引；仅收到带确切研究公布日的官方原件/目录才重开这部分 |
| SRC-META-AI | [Meta AI Research](https://research.meta.ai/)18 条 Latest 头项 11-09，无窗内；[注册 Research](https://ai.meta.com/research/)零行可读正文、公开替代出版入口要求登录 | 受阻 | MSL 切片不代表 FAIR/SAM/DINO；仅在官方可读日级出版目录或确切原件到达时复开该缺口 |
| SRC-QWEN | [正式英文目录接口](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)与中文各 41 条，11 月只见 11-16 Qwen4-Max；[GitHub 发布](https://api.github.com/repos/QwenLM/qwen-code/releases?per_page=15)第 1 项是在窗 nightly、下一项窗外，必要域以冻结 HEAD 审阅 | 已检查 | 无 |
| SRC-DEEPSEEK | [首页](https://www.deepseek.com/)与[研究与动态](https://www.deepseek.com/news/)顶部动态 09-10、技术索引 06-24，下一条均更早 | 已检查 | 无 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)可见上沿及 [GitHub](https://github.com/MoonshotAI)CLI 2.7.0 / Desktop 1.4.0 同 HEAD 的正式事件；核心变更与已审 canary 去重 | 已检查 | 新增合仓是发布组织事实，未核运行时迁移兼容性，不产生新机制候选 |
| SRC-TENCENT-HUNYUAN | 历次明确平台 Stop 仍有效；本轮未访问、未绕行 | 受阻 | 仅等用户明确可恢复或提供可核目标日官方原始目录；不支撑未命中结论 |
| SRC-ZAI | [官方研究目录](https://www.zhipuai.cn/zh/research)可见最新 08-26，[发布说明](https://docs.z.ai/release-notes/new-released)最新亦 08-26；GitHub 首项仓库最后更新 11-17 UTC | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)与[论文目录](https://seed.bytedance.com/en/public_papers)头部 10-25；官方两项窗内 push 的 release 上沿均窗外；Seed 作者的 FlashMorph2 归 arXiv 唯一家族 | 已检查 | 无 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) Latest Updates 顶部 11-11；[官方仓库 Releases](https://github.com/PaddlePaddle/ERNIE/releases)结果仅 `ernie-4.5`（2025-06-30） | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [官网 Paper](https://mimo.xiaomi.com/)报告 06-29；[MiMo-Code](https://github.com/XiaomiMiMo/MiMo-Code/releases)四条正式发布上沿 11-13 | 已检查 | 无 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog) / [中文](https://www.minimax.cn/blog)头部 11-11 / 11-10，[Agent 技术博客](https://code.minimax.io/docs/techblog)头部 11-05；OpenAgentCore/MiniApps 只见窗外/空正式 release 列表 | 已检查 | 无 |
| SRC-ARXIV | 4 组主题提交查询+12 个官方分类 Thu19 日列表的相关标题补检；同家族去重，具名首发用公告窗口与 DOI 精确 v1 包络 | 已检查 | 仅所列主题及时间界：不证明全分类完整召回；候选仍按证据与处置独立验收 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [How OpenAI’s Performance Factory keeps ChatGPT fast](https://openai.com/index/how-openai-performance-factory-keeps-chatgpt-fast/) | 2026-11-19 | 用真实生产指标分开部署与关闭任务，并把部分恢复后的残余问题另立任务；2 + 3 + 2 = 7 | 深入完成 | 整合：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md#recovery-与-verification-必须产生不同-artifact) |
| [On-Policy Morphing into Hybrid Attention Models](https://arxiv.org/abs/2611.24809v1) | 2026-11-19 | 在固定全局注意力层预算下，联合适配参数并用离散结构自身状态重估层选择；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限转换实现；现有恢复感知选层论证无需修改 |
| [NarrowSpec: Draft Hidden Width Need Not Match the Target in Speculative Decoding](https://arxiv.org/abs/2611.23835v1) | 2026-11-19 | 把 residual width 变为 draft 的独立设计变量，受限条件下将 DFlash 输出适配器并入借用的头；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 drafter、硬件和测量设置的可选分支 |
| [LoopCache: Accelerating Long-Context Self-Speculative Decoding for Looped Transformers](https://arxiv.org/abs/2611.24301v1) | 2026-11-19 | 按 loop 轮转长前缀 KV 读取，允许草稿借 KV，但按正确循环重算才提交；2 + 2 + 2 = 6 | 标准完成 | 仅报告：循环模型的限定调度与缓存读开销，不改通用验证合同 |
| [Towards Fair Resource Sharing in Agentic LLM Serving](https://arxiv.org/abs/2611.23558v1) | 2026-11-19 | 用相对理想处理器共享的根任务/后裔归一化 slowdown 驱动 admission 与调度，扩容看绝对 slowdown；2 + 3 + 2 = 7 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#agent-serving-把调度单位从单次-query-扩展为-conversation-与-task-dag) |
| [DexAttention: Distributed Sparse Attention through Rapid Online Planning and Persistent GPU Execution](https://arxiv.org/abs/2611.23512v1) | 2026-11-19 | 粗调度不显式铺开全部数据依赖；persistent GPU 控制按到达信号逐片释放工作；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测 topology、mask 与规划压力下的实现 |
| [A Fast, Programmable GPU-to-CPU Invocation Layer for GPU-Initiated Communication](https://arxiv.org/abs/2611.23848v1) | 2026-11-19 | 将 GPU 发起和 CPU 执行 transport 控制解耦，用工作负载定义的操作服务 MoE EP；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限拓扑、代理资源与低 token EP 场景的替代路径 |
| [eFAIR: Fair LLM Serving under Hourly Electricity Commitments](https://arxiv.org/abs/2611.24119v1) | 2026-11-19 | 用按 entitlement 与独占吞吐归一的请求进展协调派发、预算预留和 DVFS；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小时能量承诺是另一个调度条件，主结论依赖画像重放 |
| [Qwen Code v0.28.0-nightly.20261118.d9ac287c9f](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.0-nightly.20261118.d9ac287c9f) | 2026-11-19 | 统一多个流接口的占用/准入核算；空闲 Hosted Session 须基于已结算输入与代际条件释放、重新打开；2 + 2 + 2 = 6 | 深入完成 | 整合：`AGENT-PLATFORM` [Ch84](../../../../books/part-07-agent/84-agent-platform.md)（挂起/恢复）；流占用只报告版本事实 |
| [Measuring and Charging for Retained Context in Long-Context LLM Services](https://arxiv.org/abs/2611.24071v1) | 2026-11-19 | 区分历史内容相关性、位置代理与热/冷缓存成本，给按历史计价的约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：估计定价边界与局部反例，不给现网收费建议 |
| [LEDGE: An Efficient Simulator for Distributed LLM Serving on Heterogeneous Edge Devices](https://arxiv.org/abs/2611.24085v1) | 2026-11-19 | 非均匀 TP/PP 在事件图中显式共享链路，复用按设备精度画像的代价模型；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仿真与有限画像验证，不代替生产实测 |
| [HeteroVLM: Edge Multi-Request Vision-Language Model Serving on a Heterogeneous Versal SoC with AI Engines and Programmable Logic](https://arxiv.org/abs/2611.23878v1) | 2026-11-19 | 在静态 AIE 图上引入可中断工作单元，PL 按 batch/时限与 AIE 分工；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测异构 SoC 的可调度性，不是机器人可靠性证据 |
| [A Runtime System for Mitigating Crossbar Port Contention on SM-Partitioned GPUs](https://arxiv.org/abs/2611.24458v1) | 2026-11-19 | 等 SM 数不隔离共享 GPC 端口，分散/聚集取舍应看共享排队与可用带宽；2 + 2 + 2 = 6 | 标准完成 | 仅报告：未公开的拓扑映射及局部工作负载限制的放置对照 |
| [Keeping Up with the Kernel: Can LLMs Adapt Linux Drivers to Interface Changes?](https://arxiv.org/abs/2611.24269v1) | 2026-11-19 | 让旧代码尚能编译的语义迁移独立计量，区分 build、参考相符与人工有效替代；2 + 1 + 2 = 5 | 标准完成 | 仅报告：编程 Agent 迁移评价口径，不涉及漏洞复现 |
| [Agentic Harness Engineering Beta: Requirement-Centered Evolution of Agent Harnesses](https://arxiv.org/abs/2611.24924v1) | 2026-11-19 | 用互动中的实证要求控制变更放行，而不以 benchmark 分选择 harness；2 + 2 + 2 = 6 | 标准完成 | 仅报告：此受限人机评价与多角色变更流程 |
| [Isabelle Pool Server: a pooled verification service for prover training and multi-agent proving](https://arxiv.org/abs/2611.24788v1) | 2026-11-19 | 将可归还的暖验证会话与最终干净重建分责，并对内存压力拒领；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体证明工具服务的操作合同与测量 |
| [Resolution as Attention for Efficient Agent Memory Perception](https://arxiv.org/abs/2611.24422v1) | 2026-11-19 | 对每份仍保留的历史按下一步相关性动态分配视觉分辨率；2 + 1 + 2 = 5 | 标准完成 | 仅报告：感知开销轴，不能冒充无损压缩或硬预算 |
| [Thinking Fast, Anywhere: One System-1 for the Decision Points of Any Agent Workflow](https://arxiv.org/abs/2611.23751v1) | 2026-11-19 | 从技能可枚举决策提取统一小模型入口，置信不足保留强模型回退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限可编译工作流与比较基线，不把高置信当权限 |
| [Does the Action Matter? Probing Action-Conditioned Semantic Forecasting as a World Model for Autonomous Driving](https://arxiv.org/abs/2611.24840v1) | 2026-11-19 | 固定历史改动作输入，用匹配 no-action 比较区分 factual 分与条件依赖；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#条件与支持域先判定预测在回答什么) |
| [Counterfactual World Models: JEPAs That Reason About “What If”](https://arxiv.org/abs/2611.24778v1) | 2026-11-19 | 已观察结果可在短时加性条件约束下给同扰动反事实提供锚，区别于动作样本覆盖；3 + 2 + 3 = 8 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#policy-支持内的续写不等于任意干预下的动力学) |
| [Comparing Each Generation with Independent Siblings Gives Video World Model Post-Training a Proper Objective for Outcome Frequencies](https://arxiv.org/abs/2611.24512v1) | 2026-11-19 | 独立同历史样本与经校正的频率权重令目标约束结果单元概率，而非只匹配一个未来；3 + 2 + 3 = 8 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#条件与支持域先判定预测在回答什么) |
| [Z-sight: Unifying Vision-Language-Action and Latent World Modeling](https://arxiv.org/abs/2611.24940v1) | 2026-11-19 | 动作步直接消费联合去噪的原生视觉 token，固定 checkpoint 的输入干预分开预测内容和噪声标记；2 + 2 + 2 = 6 | 标准完成 | 仅报告：本模型的可用表示与梯度路径，不证明动作提交或视频真值 |
| [Render the Robot, Generate the World: One Video World Model Across Embodiments](https://arxiv.org/abs/2611.24925v1) | 2026-11-19 | 把已知本体运动的逐相机渲染交给条件编码，区分机器人外观与需学习的物体动态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已见本体之间共享条件、保新域反侧，不泛写跨本体泛化 |
| [DiWALI: Diffusion Policy Learning in World Models via Latent Action Inference from Human and Robot Play](https://arxiv.org/abs/2611.24836v1) | 2026-11-19 | 先以无 action 标签的 play 学预测表征，再用有标签 robot play 单独训练依赖当前状态的 action decoder；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对 Ch25/26 既有 latent 与动作 schema 分工的新实证，但实机未验证零机器人示范 |
| [HandWorldBench: A Unified Benchmark for Hand-Centric World Models](https://arxiv.org/abs/2611.24731v1) | 2026-11-19 | 用共同案例与任务窗口分开手部控制、物体状态达成及随后保持，显现模型排名反转；2 + 2 + 2 = 6 | 标准完成 | 仅报告：原生条件不齐，分项结果不能认证因果或实机安全 |
| [Every Query Routes Itself: Accelerating Video Diffusion Transformers with Per-Query Routed Sparse Attention](https://arxiv.org/abs/2611.24479v1) | 2026-11-19 | 每 query 自选簇由簇主序同位码反向组成批任务；上一去噪步 LSE 只负责数值偏移，坏行重算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定视频扩散模型、H100、预热密度下的 kernel 选型，不改通用精确注意力合同 |
| [When to Refine: Selective Search for Frozen Visual World Models](https://arxiv.org/abs/2611.24470v1) | 2026-11-19 | 同一个 solve 以首 chunk 的迁移与 elite 分歧决定是否续算，保原执行接口；2 + 1 + 2 = 5 | 标准完成 | 仅报告：早停的显式收益与同成本未决，保固定深度 |
| [ShoWorld: Shape-Faithful Multi-Hypothesis Occupancy World Model](https://arxiv.org/abs/2611.24457v1) | 2026-11-19 | 在固定真实运动下校 shape，再把多条候选位姿渲染成边缘占据，分离单帧几何与未来动态；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定占据网格和姿态支持下的受限对照 |
| [StrideWorld: Benchmarking Scene Rigidity and Action Consistency in Interactive Video World Models](https://arxiv.org/abs/2611.24408v1) | 2026-11-19 | 固定源图几何与独立持键标定步幅后验多动作组合，避免用被评路线重拟合吞掉错误；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#action-conditioned-world-model-要先通过-integrity-gate) |
| [Towards Pose-Robust Few-Shot Vision-Language-Action Models](https://arxiv.org/abs/2611.24360v1) | 2026-11-19 | 静态背景和腕姿运动学分别约束相机变化、底座变化，校准后按图像和状态双通路对齐；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定场景锚和有限位姿偏移下的几何桥 |
| [Spark-H3: Adaptive Block Sparse Attention for Video Diffusion Models](https://arxiv.org/abs/2611.24256v1) | 2026-11-19 | 根据注意偏好对均匀 GPU blocks 重新分组，并用 anchor query 的一阶近似对缩略块质量重估；2 + 2 + 2 = 6 | 标准完成 | 仅报告：压缩视频去噪注意的特定权重近似，与逐 query 的不同分支 |
| [ProbeShare: Probing a Few, Sharing Across Many for Fast World-Model Planning](https://arxiv.org/abs/2611.24229v1) | 2026-11-19 | 一次观察内共享少量真实 predictor grids，重建再排名，局部不支持时主动补 probe；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定冻结预测器的近似规划，保真实观察刷新和高误差时直接展开 |
| [Target-Consistent Action Guidance via Semi-Unbalanced Optimal Transport for Drifting World Models](https://arxiv.org/abs/2611.24222v1) | 2026-11-19 | 先检查正确未来是不是指导场零点，再用条件竞争与基线减除消掉单目标误推；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)（一步生成目标下的额外指导） |
| [Worth Another Look: Constrained World-Model Planning for Visual Inspection](https://arxiv.org/abs/2611.24187v1) | 2026-11-19 | 学感知效益，预算、合法性与执行状态用显式机维护，区分查询费与总时延；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定工具、离线收费标定与多步对照 |
| [Efficient World-Model Planning via Physics-Guided Search Distillation](https://arxiv.org/abs/2611.24171v1) | 2026-11-19 | 候选池无可行解才尝试池外修复，内容条件不替独立执行验证；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟地图、车辆与跟踪器的修复合同，现有候选与执行分权保持 |
| [WM^MLLM: Turning MLLMs into World Models](https://arxiv.org/abs/2611.24193v1) | 2026-11-19 | 从视觉状态的 revision 身份解释旧视图哈希正确却过时，分开候选安装、确定性再渲染与视频呈现；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#world-state-的可编辑性与假设隔离) |
| [SemPhys: Semantic-Physical Co-Learning for Humanoid Motion Generation via Differentiable World Models](https://arxiv.org/abs/2611.24074v1) | 2026-11-19 | 监督固定 controller 实际完成而非名义参考；全事件给语义梯度语境，只有局部 surrogate 传播；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单控制器、模拟回放与少量展示，非真实安全 |
| [JEPA Dots: Dual-Latent World Model for Language-Guided Robot Control](https://arxiv.org/abs/2611.24062v1) | 2026-11-19 | 固定观测与动作，换语言不改变训练预测流，策略流则能改动作；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) 的 clean/noisy 掩码和独立 goal |
| [Measuring the Conservatism of Latent Safety Filters for World Models](https://arxiv.org/abs/2611.23685v1) | 2026-11-19 | 同一 latent/动作或量化格混入危险样本时拒绝安全动作成本不可忽略；校准允许比较负担而非物理安全；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#从平均预测误差到分层的-rollout-admission) |
| [How Uncertain Is My Action? Self-Correcting Visual Planning with Frozen World Models](https://arxiv.org/abs/2611.23620v1) | 2026-11-19 | 残差能量不能定位执行变化，沿受限动作变化方向检验且按当次会话基线定标；3 + 2 + 2 = 7 | 深入完成 | 仅报告：受限假设下的执行诊断与测试边界，不转写成控制配方 |
| [Cap-and-Track: Optimizing LLM Inference Request Dispatch Across Shifting Capacity](https://arxiv.org/abs/2611.24891v1) | 2026-11-19 | 在资源处快速拒绝、在持久队列延迟，区别容量拒绝与网络/时间错误，再单域闭环调整派发；3 + 3 + 2 = 8 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#drop-决策从超时后的反应演进为剩余预算准入) |
| [Safe to Omit, Worth Omitting? Keeping the Answer and Cutting Latency When an LLM Agent Skips Another's Message](https://arxiv.org/abs/2611.23570v1) | 2026-11-19 | 校准不发消息的答案变化率而非相信置信值，独立测全部请求付探针的净时延；3 + 2 + 2 = 7 | 深入完成 | 整合：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md#接收方可以决定何时停止发送但要验收后续对话) |
| [QDA: Closed-Loop LLM Quantization Design with Agents](https://arxiv.org/abs/2611.23388v1) | 2026-11-19 | 隐藏全精度轨迹给真实 kernel 跑便宜排序，候选自由长生成作为独立失效检验；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化验收不能只看平均分逐例一致性与分布漂移) |
| [MoE-Context: Show the Model Only What It Needs](https://arxiv.org/abs/2611.24379v1) | 2026-11-19 | 决策与回答能看不同块，保留一个 KV 而对未选块 mask，可再召回但不销毁；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小模型 toy 有限定且可错选，不能当遗忘或容量收益 |
| [PhysResponse: Probing the Physics of Video Generation with Controlled Interventions](https://arxiv.org/abs/2611.24419v1) | 2026-11-19 | 固定非干预条件反解参数，独立保留临界区成对响应与测量资格，揭示视觉分漏检；2 + 2 + 2 = 6 | 标准完成 | 仅报告：静态评估协议和故障分账，不是物理识别或控制保证 |
| [A Mechanistic Analysis of In-Context Learning and Out-of-Context Hallucination](https://arxiv.org/abs/2611.24000v1) | 2026-11-19 | 固定前缀下分解指定输入段对下一 token 的有符号效应，区分可读信息与真正作出的选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限白盒归因和定点干预，不是防幻觉机制 |
| [FutureBench: A Renewable Framework for Evaluating Knowledge–Context Conflict in LLMs](https://arxiv.org/abs/2611.23601v1) | 2026-11-19 | 同题同 passage 拆验证指令、来源优先权及知识日期，在覆盖率与错误采纳不同人口读结果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定提示与数据的 RAG 评估，不导出统一来源策略 |
| [GRAFT: Execution-Guided Genetic Recombination for Agent Design](https://arxiv.org/abs/2611.23509v1) | 2026-11-19 | 用父代身份保留有限成功/失败轨迹指导重组，fitness 只决定选谁与留谁；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控任务优化与证据分责，非通用或自主部署 |
| [SpecLook: Speculating Where to Look for Fast and Reliable Agentic MLLMs](https://arxiv.org/abs/2611.23483v1) | 2026-11-19 | 便宜模型先猜观察区域，再局部核证据并有界回退，不只是猜答案；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定视觉选择题和服务边界，不称准确证书 |
| [Depth Before Breadth: Reverse-to-Forward Curriculum with Advantage Decomposition for LLM Agent](https://arxiv.org/abs/2611.24697v1) | 2026-11-19 | 将到达更可解中间状态的信用与从该状态成功收尾分开，按参考逆展开再拓自采状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：需能复用端点、验证成功和参考轨迹的任务训练分支 |
| [LProp: Propagating Latent Uncertainty through Evidence-Conditioned Belief Revision in LLM Agents](https://arxiv.org/abs/2611.23564v1) | 2026-11-19 | 交接保留候选身份、内容与概率，后续证据可修改候选内容和权重，而不只是读一个风险分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定支持及白盒模型下的偏信更新，非任意工具信任或速度保证 |
| [Where Should a Diffusion Transformer Meet Its Teacher?](https://arxiv.org/abs/2611.24380v1) | 2026-11-19 | 全 batch 只在一个层用 teacher，按所采层当前梯度兼容观测更新后续采样；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定视觉 teacher 与生成训练的实测备选 |
| [Meaning Reaches Object Choice but Not Completion: Where Is a VLA Vulnerable to Landmark Synonyms?](https://arxiv.org/abs/2611.24076v1) | 2026-11-19 | 用双任务和 connector 前后干预拆开选中目标与实际完成，并区分闭环/初帧读数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两项模拟操作的诊断分责，不移植模型修改为控制保证 |
| [3DTouch: A Tactile-aware VLA Model with 3D Geometric Relations for Dexterous Manipulation](https://arxiv.org/abs/2611.23961v1) | 2026-11-19 | 动作头用统一底座系的触觉力与位置、RGB-D 和显式物体/手部关系，而非把触觉当未标定 proprio 数列；2 + 2 + 2 = 6 | 标准完成 | 仅报告：校准与已见物体条件下的小样本实机替代 |
| [Can Programs Replace LLM Judges? Executable Program Judges for Scalable and Efficient Relevance Labeling](https://arxiv.org/abs/2611.24849v1) | 2026-11-19 | 每检索主题生成可核程序代逐文付费 LLM，把逐条相关性与全系统排名分别对 NIST 验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：深池摊薄评分及适用协议，保独立人审 |
| [Communicative On-Policy Distillation: Distilling Black-Box Teacher Capabilities through Communication for Long-Horizon Tasks](https://arxiv.org/abs/2611.23673v1) | 2026-11-19 | 晚于此前咨询的成功记录只作为特权训练输入，当前学生两视图对同一 fresh 自己采 token 评分；2 + 1 + 2 = 5 | 标准完成 | 仅报告：良性任务上的学习和部署隔离，不涉及安全测试细节或泛执行 |

## 4. 证据与知识整合

### [How OpenAI’s Performance Factory keeps ChatGPT fast](https://openai.com/index/how-openai-performance-factory-keeps-chatgpt-fast/)

官方 11-19 Engineering 正文的 *The Performance Factory system’s four parts* 与 *The first workflow: from alert to recovery* 显示，原先将诊断发到 Slack 的执行链止于报告；新流程将证据、阶段和待处理工作放到任务记录，由审批或上线事件触发继续执行。在已受影响与未暴露请求群间比较、检查上线或回退后一致性，由单独会话尝试反证初始归因；工程师保留合并和发布判断。上线后再读指标；完全恢复结案而无残余，部分恢复关闭原单另开残余任务，无改善重回排查。关闭原单不证明全问题消失，残余也不继承未验证的根因。

*Evaluating investigations* 限制历史回放可见性，用原始告警、信息受限的 telemetry 和事后 transcript 检查区分受影响范围与根因准确性；交接摘要单独评分。原文超过 1,700 次调查、超过 600 个已定位案例及人工检查 100 个建议中的 70% 准确均是作者披露的运行记录，不是 reviewer 隔离对照，不能推出减少 MTTR 或全域根因正确率。模型/硬件、精度、批量、并发与成本分项 `Not Disclosed`；输入输出长度和 serving SLO 不是这些运行计数的评价口径。没有内部代码核验或复现。Ch81 已有 recovery / verification 分责但没有原基线与部分恢复对应的控制边，新增一段并通过实际写后独核。

### [On-Policy Morphing into Hybrid Attention Models](https://arxiv.org/abs/2611.24809v1)

官方新列批次结合 [DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2611.24809) 将 exact-v1 公告限定在 11-19；见[来源记录](../_sources/daily-20261120/SOURCES.md)。[exact-v1 §4.1–4.3](https://arxiv.org/html/2611.24809v1#S4) 在给定预算下采样离散的 full/linear 层布局，沿该布局传播真实 hidden states，以相同 logits 蒸馏目标训练选层分数及共享权重。有效输出离散，选层梯度仍需同时求两支输出并采用有偏 straight-through estimator，不能视为单支路训练开销。正式恢复只保留选出的布局，重载原 Stage 1 对齐权重；不是把额外选层训练的权重收益带入对照。

[§5、表 1–3、附录 A.2](https://arxiv.org/html/2611.24809v1#S5)：表 1 同 full 层预算、对齐起点与后续恢复，对比 Uniform、FlashMorph 等，主要为 Qwen3 0.6B/1.7B × 三种线性算子，默认线性比全局 3:1，DCLM、vLLM 评估。相对 FlashMorph 的均值改善不保证单任务；例如 0.6B Lightning 的 LongBench SQA 22.90 低于 23.36。1.7B GDN 消融中 Full / 无离散传播 / 无同时适配 / 两者均无的 RULER 为 74.46 / 44.91 / 69.58 / 73.07，说明一组条件下明显交互，不能把它们的贡献相加；未核独立复现。8B 是选层开销范围的上沿，0.72–3.57 GPU 小时仅选择阶段且较 FlashMorph 用时 1.9–2.4 倍；后续恢复与推理服务成本另计。附录披露四阶段 batch 32/32/96/128、序列 512/<4096/512/16384；这些是训练而非 serving 参数。不把相同层数预算当作硬件/精度/在线并发/SLO 已做可比测量，后者对本选择结论未给出。

仅报告。Ch22 [从 Dense Checkpoint 迁移到 Hybrid State Model](../../../../books/part-02-model/22-long-context.md#从-dense-checkpoint-迁移到-hybrid-state-model)已有 Apriel 受限分支，具体论证是结构改动后其他层的输入与互补关系会变，因此要用当前结构和受限恢复重测可恢复性。本次是一次性联合采样与蒸馏的另一实现，既未反驳原论证，也不足以替代既有搜索/恢复路径。本轮不将这一 5 分局部实现写入 Books。

### [NarrowSpec: Draft Hidden Width Need Not Match the Target in Speculative Decoding](https://arxiv.org/abs/2611.23835v1)

[exact-v1 §2–4、表 2–3](https://arxiv.org/html/2611.23835v1#S2) 把 teacher/draft 的 residual width 解耦并训练适配器；DFlash 的末端 norm 放在两次线性映射之前，加载时才将输出适配器乘入 BF16 vocabulary head。代数等价不等于逐位相同，也不能先量化目标头后随意折叠；折叠增加一个驻留的 draft 头。EAGLE-3 并不借同一输出头，它的可选折叠在输入 embedding。固定骨架各项和训练数据预算/顺序/seed，学习率与 EAGLE 初始化按宽度选；不是匹配训练 FLOPs 或收敛的试验。需要重新训练 draft，不能把已有宽模型只改一个配置。

一张 B200/GB10、TP=1、SGLang 0.5.18 nightly、paged KV、radix cache 关闭，Qwen3-8B NVFP4 与 GPT-OSS-20B MXFP4（头用 BF16），主面板 880 提示、配置上限 32,768 context / 最多 4,096 新 tokens、batch 1，主表温度 0（温度 1 另报）。表 3 的 TPOT 排除有 prefill 的第一步；Qwen3 DFlash 半宽从 0.834 到 0.764 ms、四分之一宽 0.787 ms；§5 表 5 同条件验证时间几乎不变。附录 D 表 16 相同 Qwen3 DFlash 四分之一宽的 RAG 子组反为 0.95×，对应接受长度下降；不采平均提速为逐任务保证。宽度缩减没有改变目标 KV，也不能推出任意上下文长度、线上请求并发或 TTFT/P95 SLO；未复现。仅报告，供 Ch48 的 draft 设计问题参考，不把具体组合建成长期默认。

### [LoopCache: Accelerating Long-Context Self-Speculative Decoding for Looped Transformers](https://arxiv.org/abs/2611.24301v1)

[exact-v1 §4](https://arxiv.org/html/2611.24301v1#S4) 对单条活跃候选按新旧 logits gap 决定改写与剪后代；安排每个全局步读一个循环完整长前缀 KV，若草稿循环与之不一致也可近似前推，少数 shallow layers 例外精读。对照路径仍为每个存活候选在下一完整周期用正确 KV 从前向后重算（候选 token 对了也要重算状态）；目标分布的 greedy / rejection 判断是唯一提交依据，未通过则剪后代。减少的是每步 KV 读取流量，不是取消各循环状态或压缩总驻留；重算、浅层额外访问、误猜剪枝都是成本。

[§5、图 8–12](https://arxiv.org/html/2611.24301v1#S5) 六种 0.84–3.5B looped 模型，4 或 32 次循环，8×A100，长上下文使用 context parallelism，超原生上下文用 YaRN。LongBench/RULER/LongReason，输入 4K–128K；仅 4K 的 batch 1–32 sweep 独立比较，不把它搬到 128K。相对 AR/DtV/WFD/LoopSpec 的作者均速比分别 5.12/2.52/10.25/14.56；不同 baseline 不能混用，TPF 与 KV read 独立记录。精度、在线到达率/并发、SLO、评估输出长度细节未在这段条件中给出；无线上 E2E 或复现主张。浅层访问更多会增加 forward 时长、置信阈值存在非单调取舍。仅报告：有 loop-specific KV 时可用近似状态低成本提出草稿，质量损失尝试用条件性浅层读取补偿，不改变通用 speculative commit 规则。

### [Towards Fair Resource Sharing in Agentic LLM Serving](https://arxiv.org/abs/2611.23558v1)

[exact-v1 §3 eq.1–3、§5 Alg.1](https://arxiv.org/html/2611.23558v1#S3) 把绝对 slowdown `S=(执行+累计排队)/独占时间` 和 PS-relative `U` 拆开：理想 processor sharing 在有 outstanding request 的根任务间平分可用 worker，子 Agent 分父额度、单 Agent 不超过一 worker，工具等待不计该 Agent 请求时钟。U 是理想额度累计与实际完成的独占等效工作的比率，根任务按子 Agent 独占工作加权；不等于任务 DAG 的关键路径或人感知总时延。独占时间由同配置离线 prefill/decode 网格和在线插值估计；尚未开始的请求用未来五个迭代的估计启动。router 与 worker 按 U 排序兼顾 KV fit；长期超出公平门槛才允许工作集软门例外，容量不允许不能直接运行，转换为暂停/驱逐与重建等成本。扩容用绝对 slowdown 而不是公平分；控制估计和硬件资源门槛各有权威。

[§6–7 表 2/图 9](https://arxiv.org/html/2611.23558v1#S6) MI300X/H100，Qwen3-Coder-30B-A3B、Llama-3.3-70B、DeepSeek-V4-Flash（具体组合并不全排列）；Azure Copilot、TraceLab、AgentX traces，每配置固定策略间并发并令聚合 KV 工作集为容量约 1.2–1.5×，主对照均 LMCache host offload。15 个组合对 Dynamo::ThunderAgent+FCFS，p99 U 几何均值降低 44.4%，吞吐只有基线的 91.8–127.4%；Azure+Qwen/H100 的公平反退，作者以长 prefill 干扰解释（Azure 每输出 token 新追加输入约为 TraceLab 的 2.3×）。这些是 trace 人口，不把 token 分布、batch 或各组合未给出的权重数值口径补作常数；更大 8–256 H100、TP1 Qwen FP8 是 DynoSim 重放，无 host offload，不能当作同分支实测或生产保证。校准/统计、offload/恢复、等待与副本用量须全计；没有实现或复现核验。Ch56 已有 token-time/virtual finish、aging 与不授 GPS 硬界；已在相邻论证后补 PS 相对公平与绝对 slowdown 两个时钟，独立写后复核通过。

### [DexAttention: Distributed Sparse Attention through Rapid Online Planning and Persistent GPU Execution](https://arxiv.org/abs/2611.23512v1)

[exact-v1 §3–4](https://arxiv.org/html/2611.23512v1#S3) 用 GPU 聚类选择分配、CPU 粗排传输与计算，把细粒度 readiness 交给 persistent block 按每片完成信号判定；当前 epoch 与跨调用 buffer credit 分开，部分结果返回 owner 合并 softmax 统计。片就绪不必等待整个传输，节省的是调度/启动和可避免的数据搬运，不改变框架中 attention 内核或把稀疏计算等同于通信稀疏。

§4.1–4.4、图 6/表 4：16×RTX A5000（4×4，24GB，PCIe 无 NVLink，实测远端 RDMA 约 7 GB/s/节点/方向）、16-bit QKV、FP32 汇总；示例 Qwen3-4B prompts 32/64/128K 各 8 组、每组 16 个回复，另有动态视频和 Llama prefill；完整训练每 step 4 个输入。11 个训练设置相对最快适用基线 1.39× 几何均值，但 paired 仅双方完成、剔除 OOM/timeout/不支持，一次训练运行且暖步少。静态预排缓存，动态算子测时含规划和交换但**不含选 mask**；训练/预填的端到端含选择。W4 只 1.00–1.12×；W6 prefill 对 Ring 0.98–1.07×，不加重分配的变体反为 1.11–1.16×，W4 很稀疏仍触及每卡近全前序 KV。未给出线上并发或 SLO，未复现；仅报告此负载上规划/执行分工。

### [A Fast, Programmable GPU-to-CPU Invocation Layer for GPU-Initiated Communication](https://arxiv.org/abs/2611.23848v1)

[exact-v1 §III、V–VII](https://arxiv.org/html/2611.23848v1#S3) 的 KIWI 让 GPU wave 发布请求，绑定单 producer / 单 consumer endpoint，CPU 代理轮询并执行应用定义的 transport 操作；KIWI-EP 用 multicast、count 同步等将通信控制合并到代理，而张量搬运不因此变成 CPU staging。按活跃度与跨 workgroup 请求分布映射线程，避免低 token 与高 token bin 都压在同一代理。四代理核/GPU 是 EP 配置成本，代理可被 OS 抢占；回调在一档高并发压测只达到裸队列吞吐的 62%，不能照搬“无成本”。

实测 Table II、Fig7–9：每节点 8×MI300X、每卡一 400 Gb/s RoCE NIC 与就近 PCIe/NUMA，至少 3 轮取 median。DeepSeek-V3 形状 BF16 EP microbench 相同输入下在小 token 或跨较多节点受益，2/4 节点高 token 时 MORI 的每节点一次转发能减少重复远端发送；朴素代理变体 64 tokens/GPU 的延迟可高于 GDA。GLM‑5.3 FP8、vLLM PD 分离、8K→1K、prefill 固定 MORI-EP，decode 对照切换，TPOT 最大降低 29% 不是 TTFT/E2E SLO，configured concurrency 不同于实际 decode batch。GSM8K/NIAH 是有限质量回归，不证明普遍 bitwise 一致。仅报告此部署分支，无硬件外推或复现。

### [eFAIR: Fair LLM Serving under Hourly Electricity Commitments](https://arxiv.org/abs/2611.24119v1)

[exact-v1 §3–5、附录 C](https://arxiv.org/html/2611.24119v1#S3)：每项请求的输出率除以独占吞吐和服务 entitlement；排序向量按 leximin 改善弱请求，同时按小时总能量约束。派发、给未来负载留的份额与频率选择以共同的 normalized service 目标协作。它衡量请求级服务，不等于 Duru 的根任务相对 PS；调频、留给未到负载的预算、校准与选择候选频率都有代价。不能从 leximin 目标推出在线算法全局最优。

主比较为 profile 校准的小时 trace 重放而非 32 卡线上实测：两配置均 32 replica / TP1 / Qwen3.8-27B-FP8，H20/H200 用不同的一小时 Azure 请求（35,597/60,686），entitlement 为 1/1.5，给主对照真实输出长度和准确的总需求预算，输出 cap 8,192，batch 随策略改变。表 1 P10 对满足承诺最佳基线 +31.0%/+28.0%，能量偏离 0.257%/0.017%，但不是同焦耳比较（H200 用多约 3.1–3.2%）；表 D.1 的 H200 P0.1 低于 vLLM，最小值全为 0。扰动单条长度时保持总需求估计不变，不能证明聚合预测漂移下照样满足预算；实际 H200 NVML 校准残差可大于 0.26% 的重放结果。无线上时延/电力 SLO 推断；仅报告该预算约束实例与局部归因。

### [Qwen Code v0.28.0-nightly.20261118.d9ac287c9f](https://github.com/QwenLM/qwen-code/releases/tag/v0.28.0-nightly.20261118.d9ac287c9f)

GitHub prerelease 正文标记 `2026-11-18T22:29:34Z`（11-19 +08）；精确 HEAD 为 `d9ac287c9fd5fe46382aa28d6222f0c7d058f51f`，两项 PR 进入目标的 compare 已证实，非稳定版/生产启用确认。评分之外对新的可用性/状态恢复约束深入，但未扫不相干 release 修复。

- 流的占用范围：[PR #17662](https://github.com/QwenLM/qwen-code/pull/17662) + [冻结的占用实现](https://github.com/QwenLM/qwen-code/blob/d9ac287c9fd5fe46382aa28d6222f0c7d058f51f/packages/cli/src/serve/sse-occupancy.ts#L34)。不仅 REST events，所列 generation、Agent events、ACP stream 等也消耗 listener slot；一个共用计数同时给出总量、surface 和 listener 分账，并匹配相应的显式拒绝/退避与关闭释放。订阅建立中断仍要回收计数。admission 为软门，不是并发握手预留，listener 本身另有硬连接上限；其他 WS（例如 voice）仍有单独门，stalled writer 回收器并未随核算统一扩展到全部流。发布稿不能证明线上容量或所有系统状况下无槽泄漏。
- 挂起/冷开与写者资格：[PR #17690](https://github.com/QwenLM/qwen-code/pull/17690) + [冻结的 gate](https://github.com/QwenLM/qwen-code/blob/d9ac287c9fd5fe46382aa28d6222f0c7d058f51f/packages/cli/src/serve/hosted-session-suspension.ts)、[恢复视图代码](https://github.com/QwenLM/qwen-code/blob/d9ac287c9fd5fe46382aa28d6222f0c7d058f51f/packages/managed-agent-server/control-plane/src/main/java/com/alibaba/qwen/code/managedagent/session/SessionRecoveryService.java#L130)及[有界恢复补记](https://github.com/QwenLM/qwen-code/blob/d9ac287c9fd5fe46382aa28d6222f0c7d058f51f/docs/design/2026-11-18-managed-suspension-bounded-recovery.md)。进入不可逆 teardown 前重核 admission 中工作、实时工作和待输入；任何待输入（含未来 wake）不合 idle 条件。移除 resident 不会解除 blocked；writer 与 activation 的续约都停止后，才按写者租期和 Store 请求时间上界开对账窗口，下一 acquire 在旧 lease 过期后提升 generation、fence 旧 seal。被卡住的本次 Turn 不因后续可冷开变成成功，Store 持续不可达仍是外部失败，timeout 单独不证明无副作用。持久 ready 还需 sealed head、当前 revision 的 released activation、同 revision 的 wake 无待输入证明及无未清 durable work；仅 cache miss 或 sealed 不足。以冻结源码修正 PR 初始说明，不采“只靠人工解锁”或 bare seal 即 ready。作者的受控测试不替代真实 MySQL/进程故障验收；租期、Store timeout、margin 与可接受 cold-open 成本须在启用前现场重估，未运行或复现。

### [Measuring and Charging for Retained Context in Long-Context LLM Services](https://arxiv.org/abs/2611.24071v1)

[exact-v1 §3–5](https://arxiv.org/html/2611.24071v1#S3) 将内容相关性、系统可见代理及可审计位置权重拆开。CUAD 100 份（中位 9.6K、最大 63.2K）另加代码与合成 Agent，deepseek-flash 温度 0；长度相同的无关块替换比近/远移动更损答案质量。相关性二值 oracle 的 test RMSE 0.303，三种单调衰减更差、分段线性 0.311 的差异区间包含零；长距离干预样本很少，不否定所有非单调位置作用，也不可部署成精确内容定价。

§5.2 真实 llama.cpp、RTX 3050 Laptop 4GB、4-bit Qwen2.5-1.5B-Instruct，4K–64K、每格 30 次、并发 1/2/4；64K 热命中的作者计算成本/冷成本差 237×，显存持有不计、较短输出使成本下偏。§5.3 两 API 冷/热对照还混 tokenizer 和价差，不把切换总账当纯缓存效应。§5.4 校准模拟在相同 token 流较低 P99、但中位账单增加；同收入的非线性基线能重现相近尾部改善。用户/价格需求响应未实测，不采倍率做通用成本/质量/SLO。

### [LEDGE: An Efficient Simulator for Distributed LLM Serving on Heterogeneous Edge Devices](https://arxiv.org/abs/2611.24085v1)

[exact-v1 §3–4](https://arxiv.org/html/2611.24085v1#S3) 用非均匀 TP/PP 的依赖图描述 prefill/decode、保留 collective 内消息路线与字节，计算/链路参数按设备/精度从实测 TTFT/TPOT 校准；链路 startup 与分块占用分别计时，共享链上交替推进。查评估 §4.1–4.6：10 端侧设备（Jetson Orin/Xavier、Raspberry Pi 4/5），CPU/CUDA llama.cpp + MPI/NCCL，模型 17 种 Q8_0/FP16 × Qwen 等配置，基础是合成 32/64/128/256 输入、16/32 固定输出、关 EOS；不给交互请求自然长度或生产 SLO。63 个 Qwen 配置 E2E MAPE 3.59% / P90 8.05%；跨 Llama/Mistral/Yi E2E MAPE 7.44%，存在 transfer 误差。135.3× 是 Apple M5 的仿真耗时相对重复物理测量，不是 serving 加速；扩到 16 GPU/CPU worker 的 sim-overhead 测试忽略可部署内存资格，同拓扑合并多组还须算库存和净带宽。未核源码或复现。

### [HeteroVLM: Edge Multi-Request Vision-Language Model Serving on a Heterogeneous Versal SoC with AI Engines and Programmable Logic](https://arxiv.org/abs/2611.23878v1)

[exact-v1 III–V](https://arxiv.org/html/2611.23878v1#S3) 由 AIE 负责 encoder/prefill/attention，PL 小 batch decode 与 scheduler、较大 batch 改用 GEMM groups；紧急任务等待已发 work units/attention 收口，暂停状态留 DDR。因此是静态硬件图上的可调度工作单元而非任意中断，也要为恢复状态及普通任务排队付费。

VC1902（PL 240 MHz / AIE 1.25 GHz）、LFM2.5-VL-3B 整数算术、同 int8 权重/提示的 T4、Orin Nano、3090 Ti；camera 177 tokens / text 60 / 3-image 555 / long text 4,088。空载首 token 140/303 ms 依输入不同，3090 Ti 单请求 decode 明显更快（18.4 vs 66.5 ms/tok）。§V-E 0.3 req/s 的十段 Poisson traces、1s 首 token 约束、正常输出 32–128：保留紧急 slot 的方案与只按优先级的对照均无紧急超时，紧急 P99 分别 0.61s、0.97s；普通请求被抢占后可额外等待。模型任务分数差亦非等效证明。不能外推 real-time control、安全或不同位宽/硬件；未核实现或复现。

### [A Runtime System for Mitigating Crossbar Port Contention on SM-Partitioned GPUs](https://arxiv.org/abs/2611.24458v1)

[exact-v1 II–IV](https://arxiv.org/html/2611.24458v1#S2) 对同量 SM 分配测 GPC→L2 共享端口；spread 让背景流与前景排同端口，而 pack 可能牺牲端口数及繁忙 L2 仲裁带宽。按目标卡和成对负载标定干扰代价，CUDA 启动回调选择已有 mask；不从优化结果推无开销/严格隔离。§IV 测 14 张 NVIDIA 卡、每卡 112 局部配置、取 5 次 median；受影响项含 8 层 Llama‑3‑8B Triton/cuBLAS 或单 attention decode（batch16、2K context），配 LLM prefill/AdamW 等背景，不是完整模型生成。均速 Ada 最好 1.15×、A800/H20 约 1.00–1.01×；始终 pack 在 RTX4090 有 0.58× 反侧。总 STP 的 median 1.00× 不是每个任务不退步；精度、完整输入输出与生产 SLA 未据此核验。只报告这项硬件画像选择，不给 GPU 平台普遍规则。

### [Keeping Up with the Kernel: Can LLMs Adapt Linux Drivers to Interface Changes?](https://arxiv.org/abs/2611.24269v1)

[exact-v1 §3、§5–6](https://arxiv.org/html/2611.24269v1#S3) 的 316 项基于上游接口更新（x86 allmodconfig，kernel v6.19→v7.2）；固定目标配置，检查有实质改动能编译、与开发者版本严格/条件相符及人工替代判断。DeepSeek Flash 温度 0 无 thinking，Direct 默认含有限反馈，build-breaking 55/134 严格相符 vs 尚能编译 6/182；后者默认有 109 项未改却能编译。作者只手审该模型 Direct 通过 build 且源码不同的 103 份：接受 49 份，另有 27 份引入缺陷、23 份漏掉迁移，亦有 reference 差异但合理的替代。统一输入不代表方法 token/工具预算相同；比较依赖特定编译配置与人工审样，没有实机行为保证。仅采用评测分层，不处理漏洞、攻击或复现。

### [Agentic Harness Engineering Beta: Requirement-Centered Evolution of Agent Harnesses](https://arxiv.org/abs/2611.24924v1)

[exact-v1 §3–4、附录 E/F](https://arxiv.org/html/2611.24924v1#S3) 由模拟用户提 issue、证据核查后归并成跨任务需求；隐藏测试与用户对话不交给开发角色。设计审与代码审分别针对既定验收，head 变后原批准不得合并，benchmark 留给后验评价。作者记录 137 个 verifier 通过的会话中 34 个没交可见回复；交付行为不能由工作树 grader 代签。N=32 一次进化（GLM‑5.3‑Flash 执行/模拟用户、GLM‑5.3 工程团队），38 个持出 Harbor 任务、主比较三次评价；执行 tokens 降 40.8% 的分母不含模拟用户或进化，Appendix E 的记录进化成本 1.92B tokens 且部分变体缺 usage，不是总生命周期净省。盲测 6 个编码任务合计 48 对有效样本，31 偏好作者分支，不能证明普遍真人效果。跨 GLM‑5.3 的 pass@1 上升却从 1.91M 到 1.99M tokens；无安全授权/控制保证。

### [Isabelle Pool Server: a pooled verification service for prover training and multi-agent proving](https://arxiv.org/abs/2611.24788v1)

[exact-v1 §3–7](https://arxiv.org/html/2611.24788v1#S4) 单容器池按租约管理会话，内存门先回收空闲再显式拒绝，暖会话给验证/回滚与逐步时限；最终整理论的 fresh build 不消费会话状态。无出错、没有未闭合目标、不使用占位证明须分别核；两种判定都不证明题意与请求匹配，且新公理须另由默认可配置的命令约束管。物理 32 核 128GB Ubuntu、Isabelle2026 RC2 与对照 PIDE MCP Oct19 commit，不是新版 PIDE AI。§5.2 32 worker 已启动的 24× 是每分钟验证块；按 theory 启动计入只约 8×，HOL-Analysis median cold start 从空载 6s 到并发 32 的 156s。单主机的证明单位/并发不是 token 或 GPU 指标，长重写留下的进程内存不会随 rollback 归还。Oct21b 旧测量产物不当作本窗首次实现；本次是 v1 文稿的证据判断，未跑 artifact 或复现。

### [Resolution as Attention for Efficient Agent Memory Perception](https://arxiv.org/abs/2611.24422v1)

[exact-v1 §4–5](https://arxiv.org/html/2611.24422v1#S4) 用任务与最近交互作 query，为每个历史交互独立评分；单调映射控制从保存的原 canonical 图重渲染，不在前一轮低清图上反复压缩，也没有全局硬 token cap。Qwen3‑Reranker‑0.6B 用 teacher 相关性和决策一致性信号训练，agent 冻结，最新交互保留文本。OpenClaw 的 ClawGym‑Bench 200 项 6 类、三 backbone temperature 0，Qwen‑3.8 的历史 tokens/task 89,733→38,169、hybrid score 78.23→78.69；不同子任务并非同增，Software 等分开看，Analysis 82.43→79.30。OCR‑Memory 只复用 recency 分辨率基线，不比较完整系统。指标是历史 token，不含等量工具费用或架构预保证，总 token/SLO、精确字符串保真、场景外模型适用未由此验证；只报告。

### [Thinking Fast, Anywhere: One System-1 for the Decision Points of Any Agent Workflow](https://arxiv.org/abs/2611.23751v1)

[exact-v1 §3–4](https://arxiv.org/html/2611.23751v1#S3) 从技能里提取有地面状态和枚举选项的 E 节点，独立保留确定步骤及开放生成节点；隔离容器执行数据、4B 单次 pointer 与 label smoothing，超过校准阈值才交小模型，否则用 System‑2。阈值以 agreement 而非真实权限/执行正确性校准；冷路径 153 个独立技能开发例，暖路径每 workflow 50 个额外轨迹。SOPBench 268 / ALFWorld 134 / WebShop 500，DeepSeek‑V4.1‑Flash/GPT‑6 Sol，系统共享准确的 System‑2 请求缓存；自托管 L4 与 API 列表价用于估算费用，计的是关键路径模型调用时间而非完整环境墙钟。Flash 时编译全 System‑2 平均已省 81%，暖路 89%，不能全归 4B；硬 ALL‑S1 的 ALFWorld 40.3% vs All‑S2 96.3%，冷阈值在 WebShop agreement 80%，不能无条件转移。容器制备、训练、校准与 fallback 要另计，未复现。

### [Does the Action Matter? Probing Action-Conditioned Semantic Forecasting as a World Model for Autonomous Driving](https://arxiv.org/abs/2611.24840v1)

[exact-v1 §3.2–3.4、§4–5](https://arxiv.org/html/2611.24840v1#S3)：同一 U-Net 有 FiLM、输入拼接、无动作重训；固定过去的分割/动作，只替换预测段动作，仍对**本来已记录的**标签打分。量到的是模型依赖程度，不是替换动作的真实结果。Cityscapes（500 Val、gtFine，短/中 0.18/0.54s）与 BDD100K（3,658/3,646 Val、SegFormer-B5 伪标签，0.2/0.6s），各 4 历史帧、1/3 步预测、batch 16、三种子、训练 epoch 60/12，不把两个 domain 的值作同口径 pooled；硬件及精度不从标准表推演。Cityscapes 中期 FiLM 加实际动作较 no-action +2.46 mIoU，同模型打乱输入 -23.17；BDD 中期 concat 的 movable-object 分低于无动作（33.14 vs 33.23）。单次合成世界的动作由机制定义，shuffle-training 的阴性对照基本不动，但不填补真路缺失的同事件反事实标签。不把拟合或更强依赖当控制保证。Ch25 已分别讨论固定记录的模型条件干预、无输入重训/错当真值，以及动作由历史冗余时的支持约束；这里是新数据上的对应实证，不需要重写。

### [Counterfactual World Models: JEPAs That Reason About “What If”](https://arxiv.org/abs/2611.24778v1)

[exact-v1 §2–3、Proposition 3.2、eqs.13/21/25/26](https://arxiv.org/html/2611.24778v1#S2)：已知所有动作的事实分布，也未观察同一隐藏扰动在不同动作之间的配对。给定实际后继 `y`，回用 `y+μ(z,a')−μ(z,a)`；这里 μ 须是可识别的动作干预条件均值（同扰动律、共享输入条件与支持），并非任意观测数据可得。转移的动作与扰动可加时，动作差与扰动无关，理想均值精确；小窗口第一阶分离且有统一平方可积余项时，L2 误差 O(h²)、平方风险 O(h⁴)，另需一阶可分离性/非零扰动方差才有相对风险 O(h²)。由同事实律/不同隐扰配对构造的 minimax 下界也仅适用声明光滑模型族、无同扰动配对数据；有限模型估计误差另算。接触、乘性故障、像素/折叠状态或不能固定源 context 时不可套用。

[§4.2–4.4](https://arxiv.org/html/2611.24778v1#S4) 四个模拟环境、8K factual episodes、冻结 DINOv2/MAE 特征、3 seed：同 factual predictor 38.1–45.6% R²，观察后在物理 readout 中校正为 85.6–95.7%，真实 simulator 均值但不观测结果的参考 49.1–51.1%。这不是相同 test information；copy/shuffle 的诊断反证说明要同事件，而非随便借 observation。BlueROV2 强结果依赖 16× 数据及有标注物理 readout；直接特征校正低。Push-T 接触型状态即使用真均值也有负 R²，实证目标只覆盖指定坐标、非完整任务状态或未知真实动作。训练预算/标签、双动作查询与真后继获取均计费；文章 hindsight 不等先验规划或部署控制。Ch25 已在动作支持边界后补**同一**扰动的配对缺口、条件性近似与停止边界，写后已复核。

### [Comparing Each Generation with Independent Siblings Gives Video World Model Post-Training a Proper Objective for Outcome Frequencies](https://arxiv.org/abs/2611.24512v1)

[exact-v1 §3–5、Prop.1/2、附录 A](https://arxiv.org/html/2611.24512v1#S3)：每条历史仅一条记录，单样本匹配的期望对模型概率线性，容易模式集中。对固定 readout outcome cells，与记录匹配项乘独立同历史 siblings 估计的截断逆频率 `w_M`，再减同权重的 sibling 配对项，理想期望梯度由 `w_M(p)(q-p)` 决定（`λ=1`），成为该单元定义的严格适当目标，不是所有像素/轨迹密度已识别。完全排除当前样本的重算基线、独立于本组的尺度以及同历史独立初始/逐步 noise 是必要条件；共享随机性或跨历史混配退化，group std 的全抹除结论只对二分类单元。理论的理想期望不能替 PPO clipping、KL、readout errors 或有限训练的实际收敛证明。

[§6、附录 B/C/D/F](https://arxiv.org/html/2611.24512v1#S6)：Cosmos-Predict2.5-2B 主、Wan2.2 5B / Cosmos 14B / CogVideoX 扩展，4×A100 80GB BF16、LoRA rank64、组 8×4 histories/update、150 updates、25 帧/10 去噪步、3 seed；50 PisaBench 起始帧 ×128 生成对模拟，KS 0.241 vs DPH-RL 0.276（bootstrap 差区间 [-0.052,-0.018]）。同预算切片验证了分布目标的价值，不是“所有模型显著”：CogVideoX 区间含零；跨历史配对池化正确却压窄分布，模拟政策评价接近但单视频 MSE 有反侧。全实验约 81,000 A100 GPU 小时主要在评估，不能把同每组 samples 读成完整免费，多次生成、冻结读出误差与独立校准账要保留。Ch25 已在原多未来分支后补上每历史结果频率的限定目标与失败方式，写后已复核。

### [Z-sight: Unifying Vision-Language-Action and Latent World Modeling](https://arxiv.org/abs/2611.24940v1)

[v1 §3–4、A.2](https://arxiv.org/html/2611.24940v1#S3)：时空编码只把末帧视觉 token 接给 VLM，EMA teacher 定义未来目标；预测与动作各有 flow expert，动作可读预测流，但不能读真实未来或 FAST 监督 token。中训以 stop-gradient 隔离两 expert，对目标适配则动作梯度进 VLM、未来损失仍阻断，不能混成“VLM 始终冻结”。推理共享步长联合更新，不含像素解码。对同中训 checkpoint 控制后训练：移除视觉目标但保支路，SIMPLE Hard 从 73.1% 降到 25.0%；同权重 swap 有效但不对应本回合的预测则到 11.7%，用高噪声标记的假流为 61.7%，并非任意预测有益。RTX 4090 比较同权重 10 步联合 114.8ms、10+10 顺序 208ms（工作量不同），同一独立 profiling 表 GR00T 仍 60.0ms；两项均只量模型内 chunk、不含物理回路。32 H200、2k 人类/2.75k robot 小时、目标示范与实际动作校核是独立费用；该分支只呈现不同视觉空间条件的对照，不替代既有状态/控制分责。

### [Render the Robot, Generate the World: One Video World Model Across Embodiments](https://arxiv.org/abs/2611.24925v1)

[v1 §4–7](https://arxiv.org/html/2611.24925v1#S4)：用已知未来配置与离线相机外参渲染本体，渲染 token 作 query、数值配置作 KV，得到每 token 的 flow-timestep 条件，固定 VAE 保持对齐；共享可训练参数不是共享物理 joint 含义，每本体有各自的 renderer 和统计。先测 Droid / Bridge / RoboMind，扩至共八本体（含拟合人手/人体）；每 split 同 200 clips、评价本体训练时都见过，OOD 是场景、任务或物体。相同数据的全帧 PSNR 改善 0.2–1.5dB，而八本体较三本体在 Bridge OOD -0.24dB（按相等单库 exposure 的比较 -0.05dB）；独立 object 跟踪指标也不等接触真值。单库 8、共享 32 H100，49.5k/189k steps，重复 draws 不是 unique data 或 wall-clock；25.6s 自回灌是少量示例、持续给未来动作与渲染，非闭环反馈。保相机校准、遮挡误差、目标本体及底层动作控制单独确认。

### [DiWALI: Diffusion Policy Learning in World Models via Latent Action Inference from Human and Robot Play](https://arxiv.org/abs/2611.24836v1)

[v1 §IV–V、A.1](https://arxiv.org/html/2611.24836v1#S4)：两帧 inverse dynamics 产生 latent，RSSM 重构/KL 不读 robot 命令；冻结后，仅合适的 robot play 带命令可训练读取 latent+当前状态的 MLP decoder。policy 从无动作视频克隆，奖励另用示范目标状态训练；想象更新保留 BC 正则与平滑约束，离开预测/译码支持会虚高。CALVIN-D 的“人类”样本是六小时 robot play 对半划分后重渲染，11任务、3 seed；按顺序加冻结 9.5→18.7，再加当前状态 61.6%，不是独立主效应。机器人 play 仅 1% 时只 7.4%；无任务 robot demo 仍用了带标签 robot play。真实 Franka 2h+2h play、每项 50 human+5 robot demos，三个任务各 20 回合/seed，想象前 53% 后 70%，尚未把数据支持、标签成本或独立控制验收消除。不把不读示范命令升级为零实机监督或自由跨本体。

### [HandWorldBench: A Unified Benchmark for Hand-Centric World Models](https://arxiv.org/abs/2611.24731v1)

[v1 §3.2–3.4、§4.1–4.5](https://arxiv.org/html/2611.24731v1#S3)：先钉住 reference-defined 评估窗与缺失检测罚，再分别测手运动、状态改变、状态保持/遮挡复现；17 指标与六维按各自适用人口聚合，后续保持先要求达成，不能视两项完全独立。11 个发布模型、500 案例（322 human/108 模拟/70 真实 hand），用各自原生观测+控制，不是同输入预算重训。Hand2World Pose Control .529 但 State Regulation 0，JointControlVideo .416 与 .425；全貌光度排名可反向。固定 Qwen3.5-9B rubric、检测/追踪器均可能失配，153 人/2,911 对综合 pairwise 同意 81.7% 不代表每片标签，也不证明动力学。覆盖率、裁判运行成本和目标场景真实反馈分别计；只保分项评估的选型证据。

### [Every Query Routes Itself: Accelerating Video Diffusion Transformers with Per-Query Routed Sparse Attention](https://arxiv.org/abs/2611.24479v1)

[v1 §4–5、App A–C](https://arxiv.org/html/2611.24479v1#S4)：仅聚 K、逐 query 选簇，未读簇仍作 centroid 补偿；按相同簇组内代码反向聚合查询，避免整组 union 重复计入。固定行偏移后乱序累加可行；跨步 LSE 不复用当前概率，第一稀疏步取最后 dense 步统计，越界行在设备上按同一选择和补偿重新 online softmax，仍不是全注意力。单 H100、四个 13–14B 视频模型、720p、50 T2V prompts / 50 I2V pairs，共用 dense 预热前 20% 和第一块、非注意力算子相同；1.66–2.10× 只对 dense E2E 对照，密度与其他稀疏版非全匹配。更宽组会因 (2^g) 组合分裂导致半空任务；分配、聚类、Q gather、实际总 latency 和质量阈值都要计。同 kernel 重验硬件与步长，不把数值修复当模型语义等同。

### [When to Refine: Selective Search for Frozen Visual World Models](https://arxiv.org/abs/2611.24470v1)

[v1 §3–4、§6](https://arxiv.org/html/2611.24470v1#S3)：冻结任务 LeWM 上的 CEM 先计五轮，看前两轮首 chunk 均值变化、elite 方差及完整计划端部代价的改进；一次决定保持五轮还是沿原 proposal 跑到 15。控制只交同一执行器，不延长 action horizon。RNG padding 抽丢而不查世界模型，计入时间；不同动作导致结束/重规划顺序变了，后续仍可能错位。PushT 16 场景 ×2 CEM seeds、校准场景隔离；SCR 比固定 15 少 45k 已评候选和每批 .738s，但少 3/32 次成功，只留住 25/28 旧成功。所谓等价费用的端点插值不是实测匹配随机 gate，中间固定深度未测、条件区间含零且两 seed 反号；Cube 仅固定深度对照，机器人 wall-clock 没测。保留固定深度和新 cohort 同状态、同 proposal 分叉作下一验证，不能用目测“不值得续”替当前状态的因果收益。

### [ShoWorld: Shape-Faithful Multi-Hypothesis Occupancy World Model](https://arxiv.org/abs/2611.24457v1)

[v1 §3–4](https://arxiv.org/html/2611.24457v1#S3)：背景按 ego 变换+细化；动态物体在当前帧预测一次亚体素点与占据，未来按平面刚体假设渲染，各假设先做 any-hit，再按权重混合。单物体轨迹间的边缘占据非多物体联合概率，跨物体求和裁剪不做碰撞动力。形状损失使用 GT 运动，防通过膨胀形状补轨迹错；在 GT 位姿下相对点中心 1/2/3s IoU +2.8/+3.3/+3.3。Occ3D-nuScenes 700 train/150 val、2Hz、2s 历史，报告必须分 GT/相机占据和 GT/估计 ego；GT 输入与路径相对 GAST +6.56 mIoU，GT 占据但估计路径只 +.30，不能只报有 oracle 的设置。RTX3090 84.91ms 只模型、相近 GAST，较低 FLOPs 不同于较少 launch 或控制延迟。Waymo 仍按标签映射与已定义评估协议，不认证真实安全。

### [StrideWorld: Benchmarking Scene Rigidity and Action Consistency in Interactive Video World Models](https://arxiv.org/abs/2611.24408v1)

[v1 §3–5、Appendix B/C/F/G/H/M](https://arxiv.org/html/2611.24408v1#S4)：固定首帧真值深度和相机内参，把 pose anchors 与评价 anchors 隔离；用测得路径在相同视频格式重渲染刚性对照给跟踪噪声基线。剩余残差可源于固定深度错，不直接等动态变形（Lyra 2.0 自由重拟合深度后接近刚性基线）；被评路线另一项必须用同模型、首视图、seed 的独立单指令前四步标定步幅，在 SE(2) 按顺序合成，不能从待评路线重拟合 scale。看起来响应方向可正确却停步或漂移，未完成轨迹分母保留。15 模型、14 有可排步幅、12/14 单指令中位步速在定义区间，但 11/14 完成路线的中位位置误差仍超过一步；已完成和全体分母不同，原生接口/步长也不统一。

只验静态、可见首视图支撑与主平面动作，不把固定步幅当真实单位，不覆盖探索、回访或多轴动力学。形变可污染相机求解，低运动和遮挡需 Unknown/失去计量资格；新支持不足时回真实姿态、受控路径或独立模拟。采样、首视图真深度、跟踪/位姿恢复、刚性对照重渲染、多次验证均有代价。Ch25 在完整性门后已补独立动作标尺，拒绝以被评组合反馈调尺，几何残差另计；不把该评估当控制 verifier。实际写后已独核。

### [Towards Pose-Robust Few-Shot Vision-Language-Action Models](https://arxiv.org/abs/2611.24360v1)

[v1 §III–IV](https://arxiv.org/html/2611.24360v1#S3)：仅看机械臂或仅看背景无法分辨相机外参和底座同时移动；背景和已知姿态的臂各提供锚，单独转换图像及状态/动作（不把旋转直接当平移增量）。地面约束只能发现不一致而非判坏在哪，少背景 inliers 可退图像校正，需接受残余误差或退原策略。目标场景支持预先静态模板与标定，不按每新任务暗中取专家成功轨迹。UR5e 的几项固定任务 shift 平均 43%→80%，名义条件近，在桌面点云滑移仍可漏判：模拟 240 reset 中 41 个灾难估计删 23 个、18 个漏过且误禁 9 个好估计。前置 CPU 每试验约 .8s，不能把运行时和适配训练/模板采集拆没。未观察任意环境、传感故障或真实安全，Ch26 现有几何/动作坐标 bridge 下保局部证据。

### [Spark-H3: Adaptive Block Sparse Attention for Video Diffusion Models](https://arxiv.org/abs/2611.24256v1)

[v1 §3–4](https://arxiv.org/html/2611.24256v1#S3)：Q/K 分组按对端所诱导的注意偏好、树节点 landmark 方向与等容量 rank 切分，输出固定 64 token tiles 交规则块 kernel；精算选中块，压缩块的一阶 log-mass 与局部 value 聚合以 anchor 校准，只 anchor 处匹配，不是远端保真。MiniMax-H3 14.4s、20步/前4 dense，在 10% 精算块密度 DiT 2.49× 对 dense，PSNR 仍较最佳对照低 .07dB；20% 有 26.76dB 与 2.26×，只报 DiT 而非解码/传输的总 latency；该处硬件、精度未披露。LTX2.5、H3 Turbo 有另外配置，不混作同预算。20% 消融有/无重排对一阶纠偏的基线出发点不同；成本要含 landmark 构造、分区、路由、精算与压缩并行。质量/步数超出协议保 dense 或既有块路由；不将配方泛迁移语言模型。

### [ProbeShare: Probing a Few, Sharing Across Many for Fast World-Model Planning](https://arxiv.org/abs/2611.24229v1)

[v1 §3–4](https://arxiv.org/html/2611.24229v1#S3)：在每次实际新观测固定的同一映射下，零动作、对向 probes 用同观察 KV，未来缓存彼此独立，近邻/学得距离之后沿测得方向修正（权重可负）。局部仿射且在 probe 方向内才可能精确；应先重建 feature grid，再做非线性目标距离，不能把混合标量代价当等价。对有希望但离 bank 远的候选簇补实际预测并复评；新观察重建 bank。四个 RoboCasa 任务各四起点，A800、RoboJEPA 1B，比较包括候选采样/更新、不含机器人全部时间；同配置编译 batch8 的固定输入与闭环批大小/执行策略不同。Obstacle 约 569s 对 587s 下距离减少 26cm vs 17cm，但 Push 两方改善都仅亚毫米。在线 probe 选择/重建、离线 teacher 回应和失败回归计费；小样本接触失败不能被最高相对速度抹掉。

### [Target-Consistent Action Guidance via Semi-Unbalanced Optimal Transport for Drifting World Models](https://arxiv.org/abs/2611.24222v1)

[v1 §4.2–4.4、Propositions 1–5、§5](https://arxiv.org/html/2611.24222v1#S4)：从固定条件的单条 future 与实际当前帧（重复成 no-motion）定义运动方向。原负样本增强会在正确目标仍给非零推力，RMS 仅缩放方向，不移动零点；条件强度为零不出现即时力，不能把共享网络性能降低当直接证据。新目标保存源质量、目标端自由，在 actual/no-motion 两目标竞争并对 detached 预测给 soft share；减掉正确未来的非零 share，把平均量用作同一运动方向平移，基场仍平衡 transport。一致正确目标/单点云时偏差消失，带散布因曲率残余可非零，近静态跳过且正交误差由 base 处理；随机多未来的真实分布未保零。局部界是向量场，不授神经训练收敛、可执行动作或 E2E 计划精度。

[§5.1/5.3/5.5/5.7–5.9](https://arxiv.org/html/2611.24222v1#S5)：同一步 latent U-Net、SD3 VAE、数据/步与噪声种子；kernel 主对照不是原特征空间 DriftWorld。可达 GT 的 T-block 显示合乎理论的过冲，而实际 PushT 学得 slope 都 <1，不得将其当真实模型已过冲；BridgeV2 motion progress .533 vs ≤.443，但 off-motion error .337 高于 W-Flow .326、FID 也最差；校正对照噪声有退步。训练仍含 Sinkhorn、no-motion 处理、校正/重标定与回归，一步推理无需另 guidance 并不表示训练免费。Ch25 已在一步生成目标原处补充真实单目标的额外偏置检查，不把 transport 配方泛化，实际写后已独核。

### [Worth Another Look: Constrained World-Model Planning for Visual Inspection](https://arxiv.org/abs/2611.24187v1)

[v1 协议、方法及实验](https://arxiv.org/html/2611.24187v1#Sx3)：维护精确预算、viewport、query history 与合法动作 mask；只由小 GRU 推 latent 与查询收益，收费和编辑零即时收益由规则注入，beam 候选执行首动作后重规划。短视时编辑不如停止，有限展开才估计随后查询收益；高预算保守早停可由不改模型的动态定价和 fallback 执行修改。8 数据集、3 seed、共享训练轨迹和 11 线上对照，3 步紧预算胜最强外部对照 5/8，COCO-5/TACO-4 的固定优先级反高 1.2/1.4AP 点，DUO 同份成本有收益而召回/计数可反退。RTX5070 Ti 串行只前 32 配对图/集/seed，实际包含工具、搜索、解码和日志；入账 tariff 是训练中位值，不是墙钟或在线传感器。工具和场景 support 改变时保固定顺序和真实 query，不把静态数据当具身运行。

### [Efficient World-Model Planning via Physics-Guided Search Distillation](https://arxiv.org/abs/2611.24171v1)

[v1 §3–4、App C–E](https://arxiv.org/html/2611.24171v1#S3)：Top-5 先用同 vehicle/controller 的地图 rollout 选可行原轨迹；池空且反馈有效才让冻结 future feature+执行误差给训练过的小 remapper 出一个候选。新候选另验初态也含的轨迹 clearance 与角度等约束；若 rejected 只是保 reference，不能记成修复成功或安全。NAVSIM v1 12,146、v2 225 groups/5,912 frames 的不同协议不能合平均，已有地图与 ego 状态相较只用视图不是同 sensor 权限。相同 241 references、同匹配 teacher coverage、3 seeds，以执行裕度替最小变形教学生提升接受 17.15pp，但有负尾、11/241 退步。106 个触发下每个额外一次验证 vs teacher 约 1,040 次查询，25.13ms 是有缓存单 CPU correction，而不是总时延；硬件、训练、地图、原 planner 与验证费用留存，不认证真实驾驶。

### [WM^MLLM: Turning MLLMs into World Models](https://arxiv.org/abs/2611.24193v1)

[精确 v1 TeX 原件](https://arxiv.org/src/2611.24193v1) `sections/03_method.tex`（World State/Turn Transition/Rotation and Return/Editing/Properties）、`04_experiments.tex`（Ablations/Verification）、`05_limitations.tex` 和 `07_appendix_runtime.tex`。每视场的 4096×2048 双 panorama、patch 相机与 alpha、revision、当前视角、对象事实分账；同中心改朝向不改 revision，物理编辑推进。回访需匹配 revision、view identity、camera、render profile，之后才核 panorama/arrival 哈希；漏 revision 时 198 lookup 有 60 个返回编辑前图且仍过 hash。局部合成在声明支持域外逐 panorama pixel 保原，编辑支持可在候选生成后重新划定；此 invariant 仅保护界外，**不能**证明界内正确或响应用户。正式提交需有效观察、路由几何/安装检查、语义无 Fail；Uncertain 可随标提交，二次 Fail 保留当前状态或终止，视频从不写状态。同版本可重复像素是确定渲染条件，不等真实 3D 或任意回访。

公开 MBench-A 共同基线 224，回转阈值下 191/224 vs 最多 114/224；模型原生接口不同且多数返回为确定性几何，不把裁判和格式差异当 generation 能力。97/112 通过的局部项界外无变，92 得到盲 judge 的请求区域认可；有 280 failure holds 且影响外观分，语义 verifier 与盲 judge 也有错过和误认，错提交传播。边界一中心，迁移/未见空间需生成，多数样本有 seam 标记，视频首播约十分钟，生成、图像比较及持久全景计费。Ch25 在已有防旧安装的分工外，已补**读取**端身份/版本决定回访资格、哈希只验完整性，写后已独核。

### [SemPhys: Semantic-Physical Co-Learning for Humanoid Motion Generation via Differentiable World Models](https://arxiv.org/abs/2611.24074v1)

[v1 §3–4](https://arxiv.org/html/2611.24074v1#S3)：同一冻结跟踪器运行生成的 reference；frozen text-motion matcher 为实际执行评分，只把 .64s 的可微窗口插入已记录的全 6s 时序提供局部梯度，prefix/suffix 不反传；同 instruction/noise 的 frozen prior 保并行参照。13,302 BONES-SEED clips（稳定性分母 13,082 upright）、MuJoCo G1 50 Hz 控制/200 Hz 仿真，同 controller 和 3 生成种子；部分模型原 release、部分相同处理数据，不将系统 R@1 差推为单因素。而续训 control 匹配更新且复放，窗口 32→96 更低 MM 但 R@1 峰在 64；全轨与 surrogate 梯度一致只在 32 prompts 评估。实际 G1 是单个转身后前进展示，不是同分母闭环；大量模拟、重拟合、回验与 controller 成本分别计。

### [JEPA Dots: Dual-Latent World Model for Language-Guided Robot Control](https://arxiv.org/abs/2611.24062v1)

[v1 §3–5、S2/S4](https://arxiv.org/html/2611.24062v1#S3)：共享 ResNet 可受两目标训练；dynamics query 仅历史 proprio/视觉和 clean 动作输入，policy 读 FiLM goal 与 causal noisy 动作，不通过中间 tokens 偷读 clean／语言。固定模型、动作、观察、采样 randomness 换指令，world max abs change 为 0；policy 行为可变，因此实际世界路径不会被断言不变，表征也非统计独立。40 LIBERO 任务 ×50 初态 ×2 run streams（每 model 4000 episodes），参考 84.9% vs 冻结 V-JEPA2.1-B/L 配相同 flow 容量 68.8/69.9%，但特征训练、预处理不同；三次训练消融的 FiLM 增益按任务变，60 同场景两个目标皆成 50。执行八步提案的前两步后重观，world head 仅训练；小适配试验需要冻结整个共享路径，而非只禁前向语言。Ch25 既有 clean/noisy 与 goal 单向合同，本稿是显式固定输入验收及小对照，不写重复机制。

### [Measuring the Conservatism of Latent Safety Filters for World Models](https://arxiv.org/abs/2611.23685v1)

[v1 §4–6、A.1/A.4](https://arxiv.org/html/2611.23685v1#S4)：同表示和动作下混入 hazard 则下游不能区分；若采用固定分格且要求零漏，所有同格安全动作也须拒绝，其占比是**特定分格规则/样本**的拒绝负担下界，不涵盖直接读连续 latent 的分类器。第二编码器可补规划编码丢掉的观测信息，不能补传感缺失；在合资格启动集、备用策略确实保持安全、模型/评分事先冻结且 hazard 分数可交换下，校准约束的是对新 hazard 的边际错误接纳（跨校准抽样），不保证任一子组、在线早停或累计部署安全。随机 PointMaze 3000 episodes、按 episode 分 train/dev/calibration/test；δ=.02 三个总体漏接均约 0.018–.021，但规划表征 block 子群 .153，独立安全表征 .029，安全动作拒绝 .302 vs .161；真实 state 是另设参考，目标到达提升仍伴更多墙接触事件。在旧标签训练、按新标签评估，不能把合成场景当真实环境认证。Ch25 已补**固定分格的零漏拒绝代价**与总体/具名危险子群分账，写后已独核。

### [How Uncertain Is My Action? Self-Correcting Visual Planning with Frozen World Models](https://arxiv.org/abs/2611.23620v1)

[v1 §3–5](https://arxiv.org/html/2611.23620v1#S3)：冻结预测器的残差能量可能因执行偏差抵消原预测错误而下降；名义条件下固定零点、误差投影与校准，检测只看声明的动作变化子空间并要求正信息。在共同会话/episode 偏移下直接 pooling 不会消掉系统误差，单会话名义参考有独立成本；侦测置信/归因不同于补偿后成功，候选越界和报警时间无法由更准拟合复得。推杆/方块的同 shift draws 上相对冻结 +21.2/+5.4pp，后者仍低于提前知道真偏移的 oracle .467（实际 .432），保 nominal .520；真实 SO-101 桌面仅八目标开环到点、报告对自身重复噪声的 endpoint 误差，不是通用实机闭环。JVP、记录与复测、拟合和重新规划费都计；变化不在声明域或无可信名义数据时保不补偿/维护和真实反馈，不分享物理故障注入或执行配方。

### [Cap-and-Track: Optimizing LLM Inference Request Dispatch Across Shifting Capacity](https://arxiv.org/abs/2611.24891v1)

[v1 §4–6、§9](https://arxiv.org/html/2611.24891v1#S4)：资源邻近的 Cap 用小队列保 batch，超量用明确容量拒绝返回；durable priority queue 留下工作、在租约内退回本地 staged 任务，返工与超时预算并不相同。Track 按同一容量域读成功和已标记容量拒绝的比例，不用未归因 timeout，随供给试探、持续退让；空闲时抑制升速，滚动重启暂冻结控制而仍靠 Cap，存在真掉容量不能退速的反侧。短队列省无用执行但拒绝消耗网关/网络，持久等待、lease/重投与公平由上层负责；不从 retry 说 exactly once。2× 拥塞 A100 回放三次，Cap 阻住过载，光统计 timeout 调速或中途 drop 不恢复；同 classifier 而固定 Cap，三主机真实引擎回放在稳定态 108.5 req/s/host vs 固定估容量上方 109.5，同时拒绝 3.8% vs 15.5%，正常固定率拒绝更低（1.1%）；中幅掉容可能缓慢，过长 Cap queue 提高延迟。

同时同流量同模型/vLLM classifier A/B 39 vs 68 H100，Cap+Track+队列配置共同改变、不能单归 Track；高峰低优先带 6.6h vs .5h，strict priority 无 aging 默认。零样本另一 A/B 两侧约 600 MI300X，同卡每 GPU 在饱和时约 +9% 模型请求，不是实际减少 48 卡或推理交互。其他资源曲线是观察或模拟。对照 Ch56 已有 timeout/drop owner、endpoint 对 route 有否决权；缺额是用可归因的快速容量拒绝当**上游异步派发的反馈**，让外部保留工作而非换处隐性超时。商业优先级/容量隔离、延迟可排队、同一容量域和拒绝可归因是前提，不复用为同步会话或硬公平。

### [Safe to Omit, Worth Omitting? Keeping the Answer and Cutting Latency When an LLM Agent Skips Another's Message](https://arxiv.org/abs/2611.23570v1)

[v1 §2–4、§6、App G.6/I](https://arxiv.org/html/2611.23570v1#S2)：固定参考通信路径与 parser，fit split 定阈值候选、独立 calibration 以 route 被省略时是否改 parsed label 做精确二项检验，多候选校正；无合格阈值保持通信。证书依赖 IID/固定解析器，不测原始文本或正确率，两个无效输出也一致；标签少的另一项只核真实失去的 correction，不能混入 5% change 合同。三 Qwen pair、贪心、题型多为选择，A100 两卡 batch1 交替实际 replay 计每请求探针；OBQA/ARC Text mean 319–718ms，KV 37–111ms 且已认证 KV 子集都比独立 receiver 准确率低。盲 QASC 验证器预注册：2,000题，省 39.9%，保 12.55/12.80pp，但那个表以少量真值标签控制 lost corrections。ARC 替换官方 parser 后部分不通过，GSM8K 无合格阈值，batch/模型变更应重校。只优化消息选择，非删除验证权限、压缩证据或跳过不可逆动作确认；Ch82 原有读到部分再 interrupt，而此处是在发送前校准省掉整段的资格及净成本。

### [QDA: Closed-Loop LLM Quantization Design with Agents](https://arxiv.org/abs/2611.23388v1)

[v1 §4–6、App C/D](https://arxiv.org/html/2611.23388v1#S4)：真实 vLLM kernel 上以全精度参考生成轨迹固定 prefix，比 whole-model next-token KL，比分层重构更接近代理目标；缓存 top tokens+尾桶，汇并只给全 KL 下界，九 checkpoint 差 0–.4% 不作普遍近似界；重建采样差使 KL .5–1.6% 变，需挡住虚假排序。44 个候选对 KL 与实际准确率排序一致 .82 vs 分层误差 .73。开放候选搜索不能读参考轨迹或最终测试，只收分项 KL；生成可见集与 final 任务需版本、采样、阈值与污染审计。不持续学 evaluator，长生成另走真实解码，低 KL 不保停止或外部任务；35B W4A16 的试验 KL -30% 却截断 12/191（原模型 3），属明确反侧。每次候选 build+评测+长解码和 kernel 验收仍付费；同目标固定 recipe 事后来自该搜索，不能当独立基线或认为全部 GPU-hours 都是模型打分。Ch49 有 aggregate/逐例/内部 drift 的 release 门，本稿补 cheap teacher-forced 排序与**自产长输出上的独立准入**之间不可替代。

### [MoE-Context: Show the Model Only What It Needs](https://arxiv.org/abs/2611.24379v1)

[v1 §3–6](https://arxiv.org/html/2611.24379v1#S3)：选择 pass 仍读完整候选块，回答看到 pinned、selected 或其余的一行说明；常驻 KV、训练 probe 塞入未使用 output rows 并在回答时禁止；位置不重编号，已编码后块可能仍携早块信息，所以 mask 不是测过的排除、隐私或物理释放。Qwen3-1.7B BF16、8GB laptop GPU、16块/约3450 tokens、120 个合成 lookup：oracle 单块 119 vs full 93，实际 probe 答对110，keyword 选对120并答对119，换 log 类型时 probe 排首由 61 降到16。每块前向约1s/question 的整轮开销、无泛吞吐证据，单缓存与商业 prefix-cache 账本分开；保简单词检与明确召回，隐藏不等删除。

### [PhysResponse: Probing the Physics of Video Generation with Controlled Interventions](https://arxiv.org/abs/2611.24419v1)

[v1 §4–7](https://arxiv.org/html/2611.24419v1#S4)：已知几何、相机和非目标条件下扫单参数，候选格不含提示值；对齐后用同一模拟拟合全物体轨迹，低残差不能消去摩擦与重力等混淆，区分点估计、单侧界与不可量。另在同 scene/seed 下选 reference 事件翻转边界，报告双方都正确与可判覆盖，不能用只在单点正确或只算 decidable 代替全体。十模型、Core100、4 prompt/单 seed 共 4000 视频；同 pipeline 真值误差 3.6%/1.4%/1.1%，预测在保留条目的最优误差亦高一个数量级；Top NearAcc 约 67/70%，对应 PairAcc 仅 23/19%，无 outcome 描述时更退；Qwen judge 与盲人标、可量资格有限。不是据未观察动作推同扰动反事实，而是受控物性干预的两级诊断；供应模拟、标注、跟踪及裁判都付费，不给联合参数辨识或安全认证。

### [A Mechanistic Analysis of In-Context Learning and Out-of-Context Hallucination](https://arxiv.org/abs/2611.24000v1)

[v1 §4–5、C](https://arxiv.org/html/2611.24000v1#S4)：保持 query/response prefix 不变，对匹配的规则或证据片段作角色替换，逐层求该片段直接注意更新对目标 token 的一阶效应，梯度与差向量的大小、符号能相加或抵消；未选坐标、间接路径及非线性进余项。Qwen2.5-7B、Mistral-7B、Llama3.1-8B，固定轨迹 teacher-forced、自由输出贪心；移除指定路径在 RAGTruth 固定错答前缀后证据读出 61.5–62.3%→7.7–13.5%。同范数随机方向对照下部分事实可恢复，但规则恢复多弱，强干预不保单调或全文正确。需要白盒精确片段、梯度和匹配控制，不把 role 可见当遵循或因果泛化。

### [FutureBench: A Renewable Framework for Evaluating Knowledge–Context Conflict in LLMs](https://arxiv.org/abs/2611.23601v1)

[v1 §3–6、限制](https://arxiv.org/html/2611.23601v1#S3)：同英语事件题按每模型无上下文能答、年月和固定真/假/中性 passage 分层，假采纳、真正确、拒答和其它错分别计。1,827 cutoff 前（5 模型）及 1,802 cutoff 后（6 模型）API temperature0，不当训练污染已排。cutoff 后 902 题的探索性四 prompt 对照，单加 passage priority 的 Passage-first 相较 Baseline 在 5 模型均提高假采纳，再从 Passage-first 改到带核查的 Verify 在 5 模型均降低；Verify 对 Baseline 的净变化依模型而异，主后窗只有 o4-mini 上升。GPT-5.1 前窗真文本从 92.3% 降 62.5%，后窗有些模型压假主要变成拒答；固定模型名也须重做日期与 prompt。生成与主 judge 同 Gemini，200 样本独立 GPT-5.1 judge 92% 同意，留重复标注成本；不由陷入合成文本就说真实来源一律听参数或只提示。

### [GRAFT: Execution-Guided Genetic Recombination for Agent Design](https://arxiv.org/abs/2611.23509v1)

[v1 §3–5、§7](https://arxiv.org/html/2611.23509v1#S3)：验证阶段已有的逐例执行记录绑定父代程序、分别抽成功与失败；给变异器看执行反馈但不给参考答案，候选被有界 revision 后用独立执行重新计分。主要本地 Qwen3.5-35B-A3B FP8，池5、每代2 proposal，消融与 GA-only 同 selection/retry/预算；MGSM 56.7→91.6、ARC 56.7→58.0，同台幅度不同，不以 token/机器时等价于候选数。子代仍会无效，选择依据是验证、测试切片留出，不保证跨 executor 或长期部署；保 benign 短任务泛化边界、付额外上下文与执行费用，不提供自主安全相关执行配置。

### [SpecLook: Speculating Where to Look for Fast and Reliable Agentic MLLMs](https://arxiv.org/abs/2611.23483v1)

[v1 §3–4、App S7.8](https://arxiv.org/html/2611.23483v1#S3)：Scout 读全图提 glimpse，再读所选 crop；一致与阈值只给早停，升级让 Overseer 单独读整图并核/修区域，融合再有界搜索弱项，完全不跑工具 loop。score 主要供 selective rank，不能叫逐项正确。H100 NVL BF16、Scout Qwen3-VL-2B 与两 7B 角色、V*/HR 4K/8K/POPE，主表分 batch6/2/8，排加载；DeepEyes 平均 82.3→87.2%、7.7× 是固定不同路径的报告，在该设置超过半数仍升级，agent 单 pass 不过5%。同 view 融合误差可相关、答案妨碍/裁剪错与 POPE label 问题保留；有多视角或真实工具费用时重新核整条链。

### [Depth Before Breadth: Reverse-to-Forward Curriculum with Advantage Decomposition for LLM Agent](https://arxiv.org/abs/2611.24697v1)

[v1 §3–4](https://arxiv.org/html/2611.24697v1#S3)：以已记录可重建的动作序列去重 prefix 端点，从同一端点另采 suffix；prefix 比该端点与按原 prefix 数加权的总体成功，suffix 比同端点内完成，后者全同奖信号消失但前者可非零。先用成功参考从尾向前直到阶段可靠，再从真实起点延长自采 prefix；近边界不等全环境可解集显式已知。两 Qwen2.5-Instruct 规模、ALFWorld/WebShop、4H100、每更新16 task×8 rollouts；WebShop 1.5B reverse-only 68.8→加 forward 74.7、完整80.2%，而 Clean/Cool 子组有较强对照，离线参考和重复 suffix/重置计费。对齐环境步不等 token/工具墙钟；部分可观测环境相同行动串未必同状态，不给通用优越。

### [LProp: Propagating Latent Uncertainty through Evidence-Conditioned Belief Revision in LLM Agents](https://arxiv.org/abs/2611.23564v1)

[v1 §3–4、A.2/F](https://arxiv.org/html/2611.23564v1#S3)：训练的固定答案风险 reader 与可修改 carrier 不同；carrier 仅给候选身份、来源投影与质量权重，不传原始私有内容不代表潜态保密。接收方取新证据相对于参照的变化共同修 latent/mass；候选身份固定，尾桶不自动长出新答案。冻结 Qwen3-8B/Mistral-7B，两模型×四 QA 任务，披露新证据的受控协议，不是自然多 Agent 并发；匹配相同支持的冻结内容对照在 StrategyQA 可略多恢复但回归也明显多。8 设置中算入编码与打分的 tokens 最少，但不包含隐藏态提取/载荷驻留的可比 wall-clock。分开错误恢复与破坏原正确项；隐态空间跨实现不兼容，不能随模型升级沿用版本。

### [Where Should a Diffusion Transformer Meet Its Teacher?](https://arxiv.org/abs/2611.24380v1)

[v1 §3–4](https://arxiv.org/html/2611.24380v1#S3)：初始化各层打分后按与 flow gradient 的有符号兼容度平滑／采层，只有本步选中层在全 batch 对齐并刷新旧分数，避免逐步全层反传，不等真实同时最优。固定 DINOv2 B/14、四 SiT、ImageNet‑256、FP16 400K steps/batch256，以同 50K 样本、250 step sampler 评 EMA；CFG1 的 L/2 FID 8.430 略差 HASTE 8.425，而 CFG1.5 在四个规模均更低。逐样本选层更不稳定只在所测模型验证；实际插入 projector、逐层观察和训练费用不为零，移除 projector 才不改生成路径。保单层固定和关闭 teacher 的对照，不推训练阶段与层的固定通则。

### [Meaning Reaches Object Choice but Not Completion: Where Is a VLA Vulnerable to Landmark Synonyms?](https://arxiv.org/abs/2611.24076v1)

[v1 §3–6](https://arxiv.org/html/2611.24076v1#S3)：发布 GR00T N1.7、LIBERO-Spatial 镜像任务，分开靠近指定碗和任务成功，比较同义、无义词、以及 connector 前后的受控表征读写，不据离线初帧片断签闭环。典型 t9 67.6% 完成 vs 原词 100%，失败的 81 中 54 曾靠近正确碗，t7 的整体差未分辨。后侧单组与双组变化的观察未做相同位置数对照，不能写“已找到唯一存放位置”。每 cell 约50、同环境 seed 却非 episode 逐一配对，修正规模和训练种子结论局部；实际执行、多个同义变体与 held-out 测试都费，保原词/控制器回归，不给广义抗扰认证。

### [3DTouch: A Tactile-aware VLA Model with 3D Geometric Relations for Dexterous Manipulation](https://arxiv.org/abs/2611.23961v1)

[v1 §3–4](https://arxiv.org/html/2611.23961v1#S3)：触点位置和力都转换到与场景一致的 robot-base；场景采样与密集触点编码分开，离线合成参考表面及姿态伪标签再训实时 pose reader，附带几何关系进入 action suffix，每观察一次供当轮去噪。UR7e/XHand、五桌面任务各约100示范、每设置20回合，方法共用示范但输入不同；平均65% vs 最强45%，有一项只持平，难样本仅35%，有限目标姿态变化仍退约5pp。真实标签、传感、标定、物体模板与额外编码计费，没验证未知形状/触觉故障或接触安全；保持几何条件与可信 controller 分责。

### [Can Programs Replace LLM Judges? Executable Program Judges for Scalable and Efficient Relevance Labeling](https://arxiv.org/abs/2611.24849v1)

[v1 §3–6](https://arxiv.org/html/2611.24849v1#S3)：每 topic 由 Claude Opus 5.5 先写少量独立 CPU 程序，冻结规则从关键词/句法及 pool 统计判维度、聚合等级；程序运行时间/内存有界、无网络和模型调用，不能因可检查就认为没有错。七 TREC collections，DL2021 是 pilot、另列 DL2023；同16人标对照，长文 Robust04/TREC‑COVID 比 listwise Sonnet 低约 .05 agreement，DL 官方 run Kendall .87–.91（无标）/.93–.94（16 标）不等能正确选最佳。以文中报价约200–350 文档/题后才摊过 listwise，CPU、样本取得和审阅/版本更新不免费。规则可被针对性过拟合，需要持出/金标准和可见审阅；不移植做其他分布的真人替代。

### [Communicative On-Policy Distillation: Distilling Black-Box Teacher Capabilities through Communication for Long-Horizon Tasks](https://arxiv.org/abs/2611.23673v1)

[v1 PDF §4、§5.1/表1 的良性切片](https://arxiv.org/pdf/2611.23673v1)：只把真实咨询且通过本任务验证的旧轨迹作特权参考，干净重跑本人无顾问轨迹；同一当前学生对同一 token/自己的前缀做两次评分，只有特权视图附带同任务成功，教师既不输出 logits 也不执行。两规模 Qwen3.5、固定文本顾问、100×64 training episodes，异步记录实际行为概率来校正，不等严格无滞后；成功过滤和环境原 reward 仍重要。良性 General 测试各域 128 task、顾问禁用，4B 66.4% 高于冻结39.8%却低于无咨询 CAMP‑I 68.8%；Visual 为不同判分量尺，不拿混合平均推泛化。跨任务错误参考不适用；保前期教师采样、二次评分和运行成本，审阅不延伸到终端安全、探索或执行配置。

## 5. 缺口与下一步

没有尚可执行的普通待办。以下为终态保留项，逐项给出定点重开条件；不用于正面证据、Books 或无遗漏断言。

- Hunyuan 保持既有平台 Stop，未访问、不绕行。只在用户明确允许恢复或提供可核的目标日官方目录／带日期原件时复开该来源。
- [Google Research Pubs](https://research.google/pubs/) 只得年度级入口及具名旧稿，缺目标日公布目录。只在获得可读官方日级列表、或能够独立定日的相关原件时复核此分支。
- [Meta FAIR Research](https://ai.meta.com/research/) 主入口无可读记录、出版入口需登录；可读 MSL 切片不覆盖 FAIR/SAM/DINO。只在等价公开日级目录或确切官方原件到达时复核该分支。

## 6. 复核

复核者：root（独立非作者）

结论：通过

独立复核检查了 14 条到期来源、查询边界和分层排除，逐项核对 56 家族的日期、证据与处置，并对 12 项 Books 实际改动逐处写后复核。收窄 Google/Meta 覆盖、Moonshot 去重及受限实验主张后，R32 日级语义通过；完成版实际写后核对另记于同一[独立复核原始记录](../_sources/daily-20261120/REVIEW.md)。V3 通过只表明格式一致，不替代语义判断。
