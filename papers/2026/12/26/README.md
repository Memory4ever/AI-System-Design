# Daily Research — 2026-12-26

**规范：** V3
**窗口：** 2026-12-25 ～ 2026-12-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:34:36+08:00

## 1. 结论

本窗 48 个唯一候选，35 项深入、13 项标准，10 项同族重要修订、论文证据或发布不重评分。主要认知是有限窗口模型的分支恢复可有界计算但不代表固定总存储；等成本 chunk 不保证前后向峰值配对后等时。Ch25、Ch38 的这两点已实际整合；其他实现、实验边界与勘误分别记录，不为增加书稿变化重列早期机制。 已通过独立复核；§5 保留明确外部缺口，不存在本窗未处理的普通待办。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 当窗前上沿 12-23，12-22～21 再验；[Codex releases](https://github.com/openai/codex/releases.atom) Atom 候选版本跨窗，实核 .18–.22 当窗发布（.17 窗外），用[确版 diff](https://github.com/openai/codex/compare/rust-v0.181.0-alpha.18...rust-v0.181.0-alpha.19.diff)定位 schema 和 mock 测试 | 已检查 | 预发行合并一个重要同族事件；无对应新模型研究正文。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news) 近端列至 12-23/22/21；[Claude Code feed](https://github.com/anthropics/claude-code/releases.atom) 近端 2.1.358 (12-24)→2.1.357 | 已检查 | 无当窗具名论文/发行。页面日历标题不当条目公开日。 |
| SRC-GOOGLE-AI | [DeepMind 论文](https://deepmind.google/research/publications/)日期 12-04、11-29/15/10；[DeepMind RSS](https://deepmind.google/blog/rss.xml) 12-22、[Google Research RSS](https://research.google/blog/rss/) 12-23；[Pubs](https://research.google/pubs/)首屏近期主题 | 受阻 | 前述可定日入口已核；Pubs 的按日出版子入口缺失，见 §5。 |
| SRC-META-AI | [FAIR 公开论文目录](https://ai.meta.com/results/?content_types%5B0%5D=publication)较新研究条目显示 12-18，核 [Muse runtime releases](https://github.com/meta-models/muse-inference/releases.atom) 上沿 12-19 再到 12-18 | 已检查 | 结论限可核近端目录及发布，不以目录里其他领域的主题卡数量解释窗口。 |
| SRC-QWEN | [EN](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)/[CN](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=zh-CN) 各 42 条、按 extra.date 排序至 12-10→11-16；[CLI 发行](https://github.com/QwenLM/qwen-code/releases.atom)跨 12-26→12-24 | 已检查 | 本窗 CLI nightly 合计一个重要同族合同；稳版及 desktop 不重复记。 |
| SRC-DEEPSEEK | [Research/News](https://www.deepseek.com/en/news/) 12-14→09-10；[Harness](https://github.com/deepseek-ai/deepseek-harness/releases.atom)顶部 12-23 v0.4 alpha.1／rc.5 | 已检查 | 无当窗具名官方研究、制品发布；不把第三方样例归厂商。 |
| SRC-MOONSHOT | [Kimi 研究](https://www.kimi.com/en/blog/) 12-22 K3.2 Flash→10-24；[Kimi Code](https://github.com/MoonshotAI/kimi-code/releases.atom) 从 12-25 21:49Z 到 12-24 旧版，回读夹间 desktop canary 的发布说明 | 已检查 | 夹间可见为 desktop 构建和源版本指针，未提供本窗核心机制或改变 CLI 合同。 |
| SRC-TENCENT-HUNYUAN | 依用户暂停[记录](../_sources/daily-20261204/DISCOVERY.md)不发请求，不使用替代站绕过 | 受阻 | 只在用户明确解除后回官方「全部」分页核本窗；不视为零命中。 |
| SRC-ZAI | [智谱 Research](https://www.zhipuai.cn/zh/research) 11-22→08-26；[ZCode releases](https://github.com/zai-org/ZCode/releases.atom) 上沿 11-23，[默认分支 Atom](https://github.com/zai-org/zcode-plugins/commits/main.atom) 12-25 三条后到 12-24 | 已检查 | 只收作用域扩展的具名提交；另两条是配额恢复和入口索引/供应商插件并入，不证通用机制。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers) newest-first 11-14 OpGuard→11-08→11-05；[Research](https://seed.bytedance.com/en/research)近端项目并核已有 Seedance 线索 | 已检查 | 同平台视觉消息不记为论文首公开；arXiv 内另核归 Seed 作者的 RSI-Scale v1，本表事实不增加候选家族数。 |
| SRC-BAIDU-ERNIE | [文心 Research](https://ernie.baidu.com/zh/research/)可见日界 11-11→11-09→11-05，回读技术卡片与 [发布入口](https://github.com/PaddlePaddle/ERNIE/releases) | 已检查 | 未见当窗发布。 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/)研究入口、[HF 作者制品](https://huggingface.co/api/models?author=XiaomiMiMo&sort=createdAt&direction=-1&limit=20)创建上沿 09-27；[MiMo-Code feed](https://github.com/XiaomiMiMo/MiMo-Code/releases.atom) 11-27→11-13 | 已检查 | 仅可见的模型制品及发布；创建时间不作研究正文首发。 |
| SRC-MINIMAX | [技术博客](https://www.minimax.io/blog)近端 EDA 12-22→12-16/12-07，复查 [MFlashKV](https://github.com/MiniMax-AI/MFlashKV)具名合并线索 | 已检查 | 12-24 已处理的 Shared NVMe merge 不重列，当窗未见该项实质新公开。 |
| SRC-ARXIV | [日榜与停止位置](../_sources/daily-20261226/DISCOVERY.md#arxiv-公告边界) 12 类确有 BJT 12-25 New/Cross/Replacement；其主题线索按基础 ID 去重，再核精确版本 | 已检查 | 主题限定，不称逐个审阅宽列表；较早同族技术另核。 |
| SRC-OPENREVIEW | HyLin 早稿有具名 [ICLR Forum](https://openreview.net/forum?id=OAX2QPoTJg)，实际 forum/PDF/API 受挑战/403 | 受阻 | 此早稿需要精确有日期正文方能核本次增量，见 §5。 |
| 表外：[inclusionAI 与 vLLM](https://github.com/vllm-project/vllm/pull/77379) | 由确名模型线索核冻结 merge 及 [作者制品提交](https://huggingface.co/api/models/inclusionAI/Ling-3.3-flash/commits/main)；原 PR 12-24，合并落当窗 | 已检查 | 只采用合并的兼容行为；上传时间及晚于 BJT 窗的正式公告均不当首开放时间。 |

未扫描每周发现组。按需 OpenReview 仅核 HyLin 的已知早稿。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Qwen Code nightly v0.31.1](https://github.com/QwenLM/qwen-code/releases/tag/v0.31.1-nightly.20261224.45019275) | 2026-12-25 | 同族重要修订（CLI 发布），不重复评分；一次性 CLI 对符合条件的待批准调用接入已配置的权限 hook | 深入完成 | 仅报告：确版执行合同，原有系统授权原则不变 |
| [Ling 3.3 Flash 的 vLLM 兼容合并](https://github.com/vllm-project/vllm/pull/77379) | 2026-12-25 | 同族重要修订（兼容合并），不重复评分；明确识别 CSA indexer 和 MLA DSpark draft 检查点所需的服务路径 | 深入完成 | 仅报告：精确版本兼容性，不重复宣称模型机制首次公开 |
| [Linear-Attention Transformers Are Turing Complete: A Machine-Checked Proof in Lean 4](https://arxiv.org/html/2612.39772v1) | 2026-12-25 | 精确有理数下的状态模拟与固定精度反界；3 + 2 + 2 = 7 | 深入完成 | 仅报告：框架已区分状态字节与能力，新增形式化边界不外推 |
| [HandyMem: A Live Conversational Memory System for Edge Devices](https://arxiv.org/html/2612.39825v1) | 2026-12-25 | 写入不调用 LLM，移动端能耗与召回分别验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：移动端读写分账对照 |
| [RIO: Recursively Self-Improving Cloud Operations Agent via Evolving Its Ontology](https://arxiv.org/html/2612.39831v1) | 2026-12-25 | 由已核准的 executable 关系提案扩张，并沿依赖回撤；3 + 2 + 2 = 7 | 深入完成 | 仅报告：有局部约束，企业操作的部署证据不能代替通用权限或验证 |
| [Magnet: Cache-Aware Push&Pull Scheduling for Serverless Inference Services](https://arxiv.org/html/2612.39965v1) | 2026-12-25 | 同族重要修订（论文说明），不重复评分；论文把已公开部署组件逐项对应 workload、对照和 cache-affinity 与弹性伸缩的边界 | 深入完成 | 仅报告：FaaS 特定实例生命周期，不能代替通用路由结论 |
| [The Cost of Going Wide: LLM Training across Geo-Distributed GPU Networks](https://arxiv.org/html/2612.39967v1) | 2026-12-25 | 同步训练跨地域后，最慢路径及每道切分的 egress 分别限制；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仿真价格边界和地域取舍 |
| [Scalable Decentralized Training on Heterogeneous GPU Clusters](https://arxiv.org/html/2612.39911v1) | 2026-12-25 | 异构 DiLoCo 要比较 local 步、样本占比与外层步长；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部架构适配和负面结果 |
| [MCMC-Guided Remasking for Discrete Diffusion: Bias-Controlled Parallel Inference](https://arxiv.org/html/2612.39913v1) | 2026-12-25 | 并行 remask 要分别控制转移漂移和陈旧邻居；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限采样路径证据 |
| [Surrogate-Guided Measured Search for Cost-Efficient LLM Serving Configurations](https://arxiv.org/html/2612.40066v1) | 2026-12-25 | 成本先选硬件/精度/并行栈，再用目标机小批测量纠偏；3 + 2 + 2 = 7 | 深入完成 | 仅报告：相同工作点的成本搜索证据，不能保证新环境排序 |
| [Godwit: Burning Model Weights for KV Cache During a Single Generation](https://arxiv.org/html/2612.40182v1) | 2026-12-25 | 单请求生成中可不可逆释放嵌套模型权重给 KV，但要验旧缓存兼容；3 + 2 + 2 = 7 | 深入完成 | 仅报告：特殊嵌套 checkpoint/分配器工作点 |
| [LiveDraft: Speculative Revision for Streaming Vision-Language Inference](https://arxiv.org/html/2612.40183v1) | 2026-12-25 | 实时草稿的可改状态与交付状态分开，验证新观测后再选择重写；3 + 2 + 2 = 7 | 深入完成 | 仅报告：流式草稿验证而非一般动作提交 |
| [Everett: Exact and Efficient State Restoration for Autoregressive World Models](https://arxiv.org/html/2612.40198v1) | 2026-12-25 | 精确分支回放按层依赖追溯有限历史，而不是从根重算；3 + 3 + 2 = 8 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS`，[正文](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#恢复-world-state-要重放因果历史而不是只补最后一帧) |
| [Faster Inference and Training of Large Language Models using Strassen-like Matrix Multiplication Algorithms](https://arxiv.org/html/2612.40290v1) | 2026-12-25 | 次立方乘法的位宽、融合、通信和预和驻留决定实际收益；3 + 2 + 2 = 7 | 深入完成 | 仅报告：指定设备、形状与数值路径 |
| [Data-Centric Reward Model Debiasing via Annotation Auditing](https://arxiv.org/html/2612.40318v1) | 2026-12-25 | rubric 改善标签可预测性可作加权信号，但不是标签真值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：为多指标偏差审计提供受限对照 |
| [Continuous Diffusion Language Models Can Beat GPTs on Intelligence Tasks](https://arxiv.org/html/2612.40371v1) | 2026-12-25 | 块扩散保持干净前缀编码，并用轨迹置信而非 AR verifier 决定提交；3 + 2 + 2 = 7 | 深入完成 | 仅报告：限定规模架构与训练预算对照 |
| [Why Do So Few Tokens Suffice for On-Policy Distillation? A Gradient-Based Analysis](https://arxiv.org/html/2612.40441v1) | 2026-12-25 | 按 token 梯度贡献筛而非只看表示长度，保留正负贡献；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练目标和组成依赖的实证 |
| [Rivus: Out of HBM? Serving Infinite Remote CPU KV Cache at Local GPU Speed](https://arxiv.org/html/2612.40458v1) | 2026-12-25 | 远程 CPU KV 命中的读取要同时调度层消费和网络/PCIe；3 + 2 + 2 = 7 | 深入完成 | 仅报告：特定网络和引擎实现的机制证据 |
| [KVSteer: Configuration-Aware Mixed-Precision KV Cache Allocation for Sparse MoE Models](https://arxiv.org/html/2612.40477v1) | 2026-12-25 | 量化某层会改变后续 MoE 专家路径，逐层独立分数不可直接相加；2 + 2 + 2 = 6 | 标准完成 | 仅报告：量化搜索约束与样本代价 |
| [The 2KB Token: Attending Directly to a Shared Cross-Layer KV Cache](https://arxiv.org/html/2612.40502v1) | 2026-12-25 | 跨层共享压缩码，按层读取子扇区而不是先物化所有原始 KV；3 + 2 + 2 = 7 | 深入完成 | 仅报告：带学习恢复及读算子改造的局部路径 |
| [TokenBox: Reusing Vision Tokens for Fast and Efficient VLM Serving](https://arxiv.org/html/2612.40534v1) | 2026-12-25 | 复用视觉 token、KV、或重编码分别有不同身份和重算成本；3 + 2 + 2 = 7 | 深入完成 | 仅报告：视频重访体系的部署对照 |
| [Deconstructing Selective Full-Parameter LLM Post-Training:ZeRO-2 State Integrity, Prefix Cost Laws, and When Static Masks Suffice](https://arxiv.org/html/2612.40610v1) | 2026-12-25 | 选择性更新的 optimizer state 不能以权重不变验完；3 + 2 + 2 = 7 | 深入完成 | 仅报告：锁定 ZeRO 实现的验证条件与实验 |
| [Does Sparse Attention Fail the Heads That Copy?](https://arxiv.org/html/2612.40731v1) | 2026-12-25 | 共享 sparse selector 会漏稀有 copying head，需分辨预算与模仿误差；3 + 2 + 2 = 7 | 深入完成 | 仅报告：局部头级诊断，不把人工任务结果扩为默认配置 |
| [MacroFit: Hardware-Efficient Macro Scaling for MXFP4 Quantization](https://arxiv.org/html/2612.40738v1) | 2026-12-25 | 低比特 scale 可按输出误差选择而不是只按重构权重；2 + 2 + 2 = 6 | 标准完成 | 仅报告：显式绑定量化格式与硬件 |
| [The Ontology Bound: Measuring What Evaluations of Enterprise LLM Agents Can Detect](https://arxiv.org/html/2612.40776v1) | 2026-12-25 | 同族重要修订（论文证据），不重复评分；评价中缺可描述的规则，就不会发现对应类型的错误 | 深入完成 | 仅报告：具体评价故障诊断；不替代线上验证 |
| [PanPipe: Generalized Sequence Pipeline Parallelism across Attention Mechanisms for Long-Context LLM Training](https://arxiv.org/html/2612.40826v1) | 2026-12-25 | 序列 chunk 的最慢 1F1B slot 由阶段与前/后向峰值共同决定；3 + 3 + 2 = 8 | 深入完成 | 整合：`TRAIN-PIPELINE-PARALLEL`，[正文](../../../../books/part-04-training-system/38-pipeline-parallel.md#跨层-kv-共享会改变-pipeline-的真实-stage-cost) |
| [Higher-Order Confidence Intervals for Large Language Model Evaluation](https://arxiv.org/html/2612.40927v1) | 2026-12-25 | 同一固定题集的随机生成误差可用少量随机复测估计，不等样本抽样误差；3 + 2 + 2 = 7 | 深入完成 | 仅报告：有限前提下的评价统计证据 |
| [CREMA: Stable RL in LLMs without importance ratios or router replay](https://arxiv.org/html/2612.40955v1) | 2026-12-25 | 异步 RL 中 generator、trainer 和 reference 可以是三种不同职责；3 + 2 + 2 = 7 | 深入完成 | 仅报告：针对既有异步分责的目标函数局部分支 |
| [SURCO: Survivor Compensation for Recurrent State Pruning of State Space Models](https://arxiv.org/html/2612.40980v1) | 2026-12-25 | 修剪 recurrent state 后，保留维可再拟合输出而非只被动丢信息；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限 SSM 剪枝分支 |
| [DualGate: Early Stopping for Reasoning Language Models via Selective KV Cache Probing](https://arxiv.org/html/2612.41054v1) | 2026-12-25 | 稳定性信号只能触发核验，不能单独决定提前停；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线与直播证据不能通约 |
| [When Can a Disconnected Agent Act? Budgeted Policy Leases and Safe Abstention Under Stale State](https://arxiv.org/html/2612.41317v1) | 2026-12-25 | 离线工具判定使用权威方实际约束的 lease，而非缓存旧 verdict；3 + 2 + 2 = 7 | 深入完成 | 仅报告：可操作性取决于外部权威兑现条件 |
| [CDLM-Solver: Continuous Diffusion Language Models Can Generate One Thousand Tokens in 16 Steps](https://arxiv.org/html/2612.41338v1) | 2026-12-25 | 较准确的 ODE 积分仍可能选错 token 组合；采样需区分模型兼容性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练外采样分支及代理边界 |
| [Auditing LLM-as-a-Judge Biases in Decision Models](https://arxiv.org/html/2612.41429v1) | 2026-12-25 | 返回概率的 judge 仍要在同一对题上测顺序、来源或措辞反转；2 + 2 + 2 = 6 | 标准完成 | 仅报告：评价协议内的权威与位置混杂 |
| [WAM Beats VLA on Most Tasks in a Controlled Comparison](https://arxiv.org/html/2612.41454v1) | 2026-12-25 | 控制同动作头和数据时，视频训练监督与推理时渲染是两种成本；3 + 2 + 2 = 7 | 深入完成 | 仅报告：有界对照不改变控制器归属 |
| [Rill: Reclaiming Memory from Live Agent MicroVMs](https://arxiv.org/html/2612.40713v1) | 2026-12-25 | 管理等待中的 microVM 要区分保全冷页与由 guest 实证释放；3 + 2 + 2 = 7 | 深入完成 | 仅报告：特定虚拟化实现与回放对照 |
| [NDGuard: Detecting and Fixing LLM Inference Nondeterminism on Edge NPUs](https://arxiv.org/html/2612.40881v1) | 2026-12-25 | 重复贪心推理要测试在热态和长上下文时的算子顺序；3 + 2 + 2 = 7 | 深入完成 | 仅报告：绑定精确芯片和 runtime，记录可靠性反例 |
| [Memory Is Not Permission: Guarding Tool Calls Driven by Agent Long-term Memory](https://arxiv.org/html/2612.40629v1) | 2026-12-25 | 衍生记忆可以提供候选值，但不能令工具扩大受信授权；3 + 2 + 2 = 7 | 深入完成 | 仅报告：防御性验证边界，不改长期授权 owner |
| [Authorization-Preserving Context for AI Agents](https://arxiv.org/html/2612.40743v1) | 2026-12-25 | 逻辑请求的 context 进入队列前须绑定当前权限，效果证据再绑定到该请求；3 + 2 + 2 = 7 | 深入完成 | 仅报告：约束清晰但实现/部署证据限定 |
| [Audit Starvation: When Budget-Constrained Oversight of LLM Agents Neglects Violation Types, and What Fixes It](https://arxiv.org/html/2612.41276v1) | 2026-12-25 | 总违规召回最优仍可能让某类违规比随机审计更难被看到；3 + 2 + 2 = 7 | 深入完成 | 仅报告：分层观测设计的定点证据 |
| [Strongly Language-Centric Causal World Models](https://arxiv.org/html/2612.41447v1) | 2026-12-25 | 文字何时承担世界状态，而不是仅负责开局 prompt；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限生成方案与反例 |
| [RSIBench: Can AI Agents Improve Their Own Harnesses?](https://arxiv.org/html/2612.41450v1) | 2026-12-25 | 迭代修改 harness 必须冻结权重并用独立 holdout 比较，不由训练增益定进步；3 + 2 + 2 = 7 | 深入完成 | 仅报告：重用现有 holdout/版本控制判断，新结果受协议限制 |
| [How Hybrid Language Models Use Attention and Recurrent State for In-Context Memory v2](https://arxiv.org/html/2612.28608v2) | 2026-12-25 | 同族重要修订，不重复评分；更正两种 27B 在 30K 的 donor 改写读数，补充长度扫描与分状态干预 | 深入完成 | 仅报告：不改已有候选日期，只保修订证据 |
| [Delta-Softmax Attention: Unbounded Recall with Key-Selective Erasure and Constant-Memory Scaling v3](https://arxiv.org/html/2612.20844v3) | 2026-12-25 | 同族重要修订，不重复评分；更新 matched baseline、33-seed 合成汇总 和全 RULER；收窄固定 pool 的边界 | 深入完成 | 仅报告：新版本可复查对照，未达到改写通用记忆合同的证据 |
| [Short Prompts, Still Trapped: A Metastable Prefix-Cache Failure in vLLM v2](https://arxiv.org/html/2612.37815v2) | 2026-12-25 | 同族重要修订，不重复评分；澄清冷态文献对照和开放负载中回复重叠的混杂 | 深入完成 | 已有覆盖：`INFER-SCHEDULING`，[容量承诺与恢复边界](../../../../books/part-05-inference-system/56-inference-scheduling.md#session-admission-是驻留时间上的容量承诺) |
| [Jumpin' Jack Flash: Enabling Long-context Decoding at Scale with ASU v3](https://arxiv.org/html/2612.14543v3) | 2026-12-25 | 同族重要修订，不重复评分；把存储结论定位为 prototype 的尾部观测而非服务保证 | 深入完成 | 仅报告：修正原型证据表述范围 |
| [OpenAI Codex app-server alpha.19 的模型目录失效通知](https://github.com/openai/codex/compare/rust-v0.181.0-alpha.18...rust-v0.181.0-alpha.19.diff) | 2026-12-25 | 同族重要修订（预发行协议），不重复评分；变更通知让分页客户端废弃旧 cursor 并重新读取 | 深入完成 | 仅报告：确版协议行为，不改通用目录失效机制 |
| [ZCode 三类 3D MCP adapter 的按请求作用域](https://github.com/zai-org/zcode-plugins/commit/5b12369cf365bd0b7cf9bbbe65c16111765b8893) | 2026-12-25 | 同族重要修订（适配覆盖），不重复评分；复用常驻进程时仍按当前调用选择工作区和生成制品落点 | 深入完成 | 仅报告：限定 adapter 的接口落点 |
| [RSI-Scale: Evolving Agentic Data Synthesis Systems at Scale in Minutes](https://arxiv.org/pdf/2612.40527v1) | 2026-12-25 | 把会话权威状态留在 runtime，快速限压控制和慢速策略替换分开；3 + 2 + 2 = 7 | 深入完成 | 仅报告：作者部署范围及诊断协议，新策略并未获得系统级证明 |

## 4. 证据与知识整合

### [OpenAI Codex app-server alpha.19 的模型目录失效通知](https://github.com/openai/codex/compare/rust-v0.181.0-alpha.18...rust-v0.181.0-alpha.19.diff)

对比官方不可变 release tag：该通知第一次见于 .18→.19 tag 差分，[alpha.19 发布](https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.19)原件是 12-24 21:06:28Z（北京 12-25）；Atom updated 不用作发布日期；原件生成的 ModelListChangedNotification schema 只给 modelProvider，要求以相同 filter、无 cursor 从第一页取目录；通知不是快照或逐项 delta。作者 app-server mock 测试检查 provider 与变更事件；未运行这个 preview，不能外推所有兼容客户端的补偿时序。

### [ZCode 三类 3D MCP adapter 的按请求作用域](https://github.com/zai-org/zcode-plugins/commit/5b12369cf365bd0b7cf9bbbe65c16111765b8893)

默认分支 Atom 确版 12-25 03:24:14Z；Hi3D、Hyper3D、Meshy 的 server 和测试将 submit、后续查询和输出位置绑定请求 workspace。与前一日 finance/legal 复用同类作用域，新增证据是会产生远端任务和本地制品的工具适配，非新认证机制；未复现插件调用或证明租户级隔离。

### [RSI-Scale: Evolving Agentic Data Synthesis Systems at Scale in Minutes](https://arxiv.org/pdf/2612.40527v1)

确版 PDF §§4.3、5.1、6.6、7：生成新策略先在估计的 CPU 集群模型上比较，线上按 guardrail 验证、可回退，快速调参应对短时压力，而 JIT 策略替换解决持续偏移。验证限定固定规模同构集群、局部降级与若干轨迹的吞吐及完成量；模拟排名迁移不等引擎内部自动改写或公平/尾延迟、安全证明。

### [Qwen Code nightly v0.31.1](https://github.com/QwenLM/qwen-code/releases/tag/v0.31.1-nightly.20261224.45019275)

GitHub 发行 12-24 22:02:06Z；[正式 PR](https://github.com/QwenLM/qwen-code/pull/22109)及文档/测试区分明确拒绝、需由人确认、可交给已配置 hook 的请求；一次性 CLI 并不把授权交给模型。机制和 desktop 发布在北京时间前一日，只纳这个可确认的 CLI 版本差额，不公开可复现越权步骤，不等所有 host 模式都已覆盖。

### [Ling 3.3 Flash 的 vLLM 兼容合并](https://github.com/vllm-project/vllm/pull/77379)

合并提交 [14ba234](https://github.com/vllm-project/vllm/commit/14ba2347ad3eb3e4a50bf60959fbaf5058b68b85) 官方为 12-25 11:22:36Z，不是 12-24 的 PR 开立。平台按实现选择 prefill/decode indexer、复用 QSA 缓存和 sparse MLA，另配 DSpark draft 配置校验。只证该合并与作者测试披露；最早开放权重时刻未从上传元数据推出，也未独立运行其性能基准。

### [Linear-Attention Transformers Are Turing Complete: A Machine-Checked Proof in Lean 4](https://arxiv.org/html/2612.39772v1)

§§3.4–3.6、4–6：输出 token 保持程序标签，attention state 保存计数器，逐步模拟计数机；对应有限精度构造只能识别正则语言。Lean 核证明相对定义成立；依赖精确有理数、可增长位宽和无界推理步，不等有限精度训练模型、计算复杂度或可部署能力。

### [HandyMem: A Live Conversational Memory System for Edge Devices](https://arxiv.org/html/2612.39825v1)

§§3–5、Limitations：保存原对话，规则解相对日期，读时检索/重排再交小 reader；复用同读器、提示和设备区分日期处理与写入能耗。和大 writer 基线的 held-out 区间未完成非劣判定，小模型结果不外推到强读器或需即时抽取的任务。

### [RIO: Recursively Self-Improving Cloud Operations Agent via Evolving Its Ontology](https://arxiv.org/html/2612.39831v1)

§§3–6：错误 join 可产生格式正确结果；先提案，用可证伪探针限定成立人口；源变化后追随 justification 边复查，而非把先前成功轨迹当规则。生产端与合成受控分支分开，后者才固定候选流隔离 probe；不能推广任意企业 schema 或证明错误零积累。

### [Magnet: Cache-Aware Push&Pull Scheduling for Serverless Inference Services](https://arxiv.org/html/2612.39965v1)

[早公开 artifact](https://zenodo.org/records/25283610)已链接此文同一批 tables、figures 和冻结代码；当窗只记可查的论文体纳入及组合/证据边界，不将代码与实验首发挪到本窗。§§2.1、3.2–3.5、4–5：新请求可向实例推送或由就绪实例领取；Affinity Controller 与负载共同决定分派，用户函数不负责引擎状态。GH200/vLLM 特定回放内对照 push-only/路由权重，跨服务 workload 不混用收益；维护 token/block hash 一致和协同队列有成本。

### [The Cost of Going Wide: LLM Training across Geo-Distributed GPU Networks](https://arxiv.org/html/2612.39967v1)

§§III–VI：扩展 vTrain 以跨站 pipeline stage 与 TCP 模型分别计算关键链路时间、流出计费和地区折扣。Megatron-Turing 530B 为仿真基线、带延迟的实测/仿真用于 transport 敏感性；多供应商费率与故障假设限制阈值，不等生产集群复现。

### [Scalable Decentralized Training on Heterogeneous GPU Clusters](https://arxiv.org/html/2612.39911v1)

§§4–7：节点数量不对称时，不同 cluster 的批量与本地更新不再同等，论文比较 throughput 权重、学习率缩放和外层动量；异步与 proximal 方案为负对照。V100/MI250 与 40M/150M 验证不能替代大型 TP/PP 或跨真实 WAN 测量。

### [MCMC-Guided Remasking for Discrete Diffusion: Bias-Controlled Parallel Inference](https://arxiv.org/html/2612.39913v1)

§§2–4：在理想目标和坐标更新下用平衡转移控制 drift；多 token 同时从旧上下文更新时仍有耦合偏差，用在线代理压制高干扰更新。文本生成与 LLaDA 对照支持局部质量取舍；代理约束不保证整条并行链精确采样。

### [Surrogate-Guided Measured Search for Cost-Efficient LLM Serving Configurations](https://arxiv.org/html/2612.40066v1)

§§3–6：先剔除不可行配置，用分阶段 roofline 排序，再测少量真实候选重校；固定栈时与公开调参器差距缩小，多个来源的收益来自实例或 TP 选择。实测参照不是全空间最优，价格、质量与工作负载漂移都需重测。

### [Godwit: Burning Model Weights for KV Cache During a Single Generation](https://arxiv.org/html/2612.40182v1)

§§2–6、8：住留预算分配随 cache 增长向下换配置；必须实际卸载独立权重分配且避免复制整段 KV。Qwen 非训练嵌套证明容量算术；Gemma 3n 分支才查外来 KV 的质量/重叠取舍，二者不合并为普遍无损，也不是随意退层。

### [LiveDraft: Speculative Revision for Streaming Vision-Language Inference](https://arxiv.org/html/2612.40183v1)

§§3–4：每轮新观测先并行核草稿前缀；不符才重生成，阈值和一致性门控提交。三阶段消融分别看重生成比例、重用和提交质量；视频/GUI评测不能替代控制器实时安全或用户确认，功能调用不可按文本草稿回滚。

### [Everett: Exact and Efficient State Restoration for Autoregressive World Models](https://arxiv.org/html/2612.40198v1)

§§2.3–3.4、5.1、5.3、5.5–5.6：causal 有限滑窗内，按层展开依赖得到有界三角；逐 chunk 保存 lineage anchor，按需保留 KV 或中间张量以缩短恢复。共享权重版本/执行语义/随机性不匹配则不宣称 bitwise；单机 8×A100、同分层预算，恢复计算有界并非总存储有界或尾延迟保证。

### [Faster Inference and Training of Large Language Models using Strassen-like Matrix Multiplication Algorithms](https://arxiv.org/html/2612.40290v1)

§§3–7：低精度要处理输入/权重和的数值变化；将激活量化与算子一起融合，权重和与 KV 争 HBM 并按需搬运，窄矩阵退回原核。H200 对照覆盖 vLLM 服务和 FSDP LoRA，不代表端到端预训练或任意 batch 的加速。

### [Data-Centric Reward Model Debiasing via Annotation Auditing](https://arxiv.org/html/2612.40318v1)

§§3–5、Limitations：对比有无评价准则时的标签预测 loss，校准并调整多维反馈训练权重；在受测 cue 扰动中压低风格关联。影响预测性的 rubric 未必忠实，单一偏好及跨准则迁移未证。

### [Continuous Diffusion Language Models Can Beat GPTs on Intelligence Tasks](https://arxiv.org/html/2612.40371v1)

§§3–5、App B：分离因果 prefix 与带噪 proposal，两分支用训练过的 K/V 接口；按轨迹置信提交领先序列。Qwen3-0.6B 同基座/数据对照为作者小模型，辅助 NTP 训练和因果 prefix 仍在；没有推理时 AR 核验不等没有 AR 依赖或通用提速。

### [Why Do So Few Tokens Suffice for On-Policy Distillation? A Gradient-Based Analysis](https://arxiv.org/html/2612.40441v1)

§§3–5：用同一模型的训练梯度投影核证高范数 token 的集中贡献，实际用 advantage 幅度与学生概率构造代理；等 token 预算比筛选规则，再以消融区分因子。代理不是各任务的真实影响函数，选得少也不直接等于墙钟省同一比例。

### [Rivus: Out of HBM? Serving Infinite Remote CPU KV Cache at Local GPU Speed](https://arxiv.org/html/2612.40458v1)

§§2.3、3、5：缓存命中并不保证及时可用；按连续布局远端直送，再以逐层准备时间分配传输队列。SGLang 和 H200/NDR 构型内与同步读取比较；短 extend、首层启动和拓扑改变仍会暴露等待。容量、就绪和降级分别核算。

### [KVSteer: Configuration-Aware Mixed-Precision KV Cache Allocation for Sparse MoE Models](https://arxiv.org/html/2612.40477v1)

§§3–5、App G：同 token、确定性执行时共用首次位宽差异以前的状态，不预测后续专家；部分样本下界剪除不可能优胜的配置。保证限定到给定的 calibration objective、剪枝和复用条件，不是任务总体全局最优或未来专家稳定性。

### [The 2KB Token: Attending Directly to a Shared Cross-Layer KV Cache](https://arxiv.org/html/2612.40502v1)

§§2–3、Limitations：预处理 RoPE/白化后，把全局与循环扇区接到 kernel；用折叠读出和自由生成 KL 愈合。Qwen/Llama 不同成本，编码仍有精确 prefill、固定参数开销须摊销；任务质量和 kernel 收益都不等通用无损。

### [TokenBox: Reusing Vision Tokens for Fast and Efficient VLM Serving](https://arxiv.org/html/2612.40534v1)

§§3.2–4.4、5：把可复用的视觉 token 作为 KV 舍弃以下的中间层缓存；根据任务计算重算边界，跨模型共享需同编码/接口而非只看同帧。权威输出仍走读入模型；并发视频复访对照不外推至不同预处理或任意模型。

### [Deconstructing Selective Full-Parameter LLM Post-Training:ZeRO-2 State Integrity, Prefix Cost Laws, and When Static Masks Suffice](https://arxiv.org/html/2612.40610v1)

§§3–4：ZeRO-2 多组状态区分只是 view 失配及不可逆损坏，后者 fail closed；前缀截断反传另核省下的成本，能量探针和在线选择的固定费用可能抵消。OpenCodeInstruct/GSM8K/MBPP 等受测分支不能跨引擎照搬静态掩码/损坏恢复。

### [Does Sparse Attention Fail the Heads That Copy?](https://arxiv.org/html/2612.40731v1)

§§3–6：用理想的共享集合、逐 head 集合和所训 indexer 对照，分别隔离集合共享与漏召；给关键 heads 独立 token 可救部分人工复制任务。Qwen3-1.7B 与指定索引训练，不能由植入 look-alike 集合推广所有真实负载或 physical memory traffic。

### [MacroFit: Hardware-Efficient Macro Scaling for MXFP4 Quantization](https://arxiv.org/html/2612.40738v1)

§§3–4：MXFP4 基线保 activation scaling，调权重 macro-factor 的候选并考虑跨组误差；对三模型分别测质量，MI355X 给特定部署效率。逐行共享和校准代价不同，W4A4 对照不外推到其他格式和 kernel。

### [The Ontology Bound: Measuring What Evaluations of Enterprise LLM Agents Can Detect](https://arxiv.org/html/2612.40776v1)

[Evalogy 旧版](https://github.com/rinaldofesta/evalogy/releases/tag/v0.5.0)早已公开，选的是论文的可检测故障空间与配对删减对照，不把工具当新版本。§§III–V、X-E：按类型和治理规则从本体生成受限 suite；规则删减与随机删题对照用同一运行记录，评估覆盖缺口。事后发现 scorer 缺陷，不将探索性重计当预注册原结果，合成企业也不认证开放系统。

### [PanPipe: Generalized Sequence Pipeline Parallelism across Attention Mechanisms for Long-Context LLM Training](https://arxiv.org/html/2612.40826v1)

§§2.2、3.3–3.5、4、App 6：以算子吞吐校准各 stage 的 forward/backward cost，直接优化这些方向配对后的 slot 上界，而非只均衡每个 chunk 总 FLOPs。实验为三架构缩放模型、固定流水设置、BF16，不认证旗舰训练或任意通信拓扑。

### [Higher-Order Confidence Intervals for Large Language Model Evaluation](https://arxiv.org/html/2612.40927v1)

§§2–5：先明确 estimand 是固定 benchmark 上模型的生成均值差，再随机抽题独立复测估方差与第三累积量，作同时区间；二阶覆盖阶要求非退化方差与固定比较集。预算优势不推出对新题人口的覆盖保证。

### [CREMA: Stable RL in LLMs without importance ratios or router replay](https://arxiv.org/html/2612.40955v1)

§§3–5：固定 generator/reference 时 score centering 与逐 token KL 推导倾斜目标；实战把 reference 设为 EMA 并周期替换采样版本，这一步不继承固定分布的收敛证明。单模型合成推理和指定步数的消融不证明所有 staleness 或 MoE 无需纠偏。

### [SURCO: Survivor Compensation for Recurrent State Pruning of State Space Models](https://arxiv.org/html/2612.40980v1)

§§3–4、App A：把状态响应映射到输出空间 Gram，按剩余集合必要性做删减，再做最小二乘并折入读出；收益需要真的物化瘦 state。所测 Mamba 小模型的 calibration、倍率及长程任务不认一般 SSM 无损。

### [DualGate: Early Stopping for Reasoning Language Models via Selective KV Cache Probing](https://arxiv.org/html/2612.41054v1)

§§3–4：先用轨迹漂移/页相似判断冗余，再用只读 probe 估计此时停止的正确性，不重走试答；两者均通过才停。离线 completed-length 采样与少量实时配对分开，谓词和阈值受模型/题目分布限制。

### [When Can a Disconnected Agent Act? Budgeted Policy Leases and Safe Abstention Under Stale State](https://arxiv.org/html/2612.41317v1)

§§III、VI、X：仅在承诺集合允许所有可能状态下的判定时才允许/拒绝；不确定则 abstain。离线可用性以冻结部分策略变化为代价，紧急撤销能力需独立。模拟脚本而非 LLM/真实工具，不能给整体安全保证。

### [CDLM-Solver: Continuous Diffusion Language Models Can Generate One Thousand Tokens in 16 Steps](https://arxiv.org/html/2612.41338v1)

§§3–6：放大已学习的跨位置反馈，在敏感噪声区集中 NFE，比较同 checkpoint 的原生、数值求解及不同预算。LangFlow/FLM 改善局部流畅与代理评分，文档级一致性改善较弱，单样本熵不等样本间多样性。

### [Auditing LLM-as-a-Judge Biases in Decision Models](https://arxiv.org/html/2612.41429v1)

§§3–4、Limitations：比较模型和已知 backbone，固定决策题和答案只干预一个 cue；训练压低一些偏移但同底座模型差异仍大。英语两选项及短 verdict/成对开放回答，不可给任意阈值安全认证。

### [WAM Beats VLA on Most Tasks in a Controlled Comparison](https://arxiv.org/html/2612.41454v1)

§§3–5、App E：配对两骨干并固定动作 expert 设计、演示和计划；删除视频辅助监督的消融影响结果，在线生成未来视频是另一个设置。骨干、预训练和表示不同，受测场景不支持 WAM 普遍取代 VLA，扰动分不认证物理安全。

### [Rill: Reclaiming Memory from Live Agent MicroVMs](https://arxiv.org/html/2612.40713v1)

§§3.1–3.4、4.1–4.3：宿主保留冷页内容并按需恢复被访问的小页；只有 guest 验明空闲且符合布局才交还，不由工具停止或 host hint 直接丢弃会话状态。Arm 服务器、两条轨迹回放下结果分歧，等待驻留下降也可能拉长后继调用的尾延迟。

### [NDGuard: Detecting and Fixing LLM Inference Nondeterminism on Edge NPUs](https://arxiv.org/html/2612.40881v1)

§§3、5–8：冻结模型、提示、设备和贪心解码，观察多轮热态复测并对比多个 runtime；核验证据限定为零温也可能因设备同步而不复现。更保守的更新/读取顺序会花时延；局部修复不能认证所有 NPU 或不同软件栈。

### [Memory Is Not Permission: Guarding Tool Calls Driven by Agent Long-term Memory](https://arxiv.org/html/2612.40629v1)

§§3–5：把认证委派与记忆正文分开，生成有来源和适用条件的参数级 receipt，执行器在行为生效前核证；摘要/合并不授予新权限。作者面板衡量指定目标的执行前拦截，不是对任意宿主或操作的整体安全保证。本报告不展开越权手法。

### [Authorization-Preserving Context for AI Agents](https://arxiv.org/html/2612.40743v1)

§§5–7：阶段分开被封存的逻辑请求、单次申领和实际效果证明；论证依赖完整介入及保存作用域/血缘。两种冻结 CLI 使用的是逻辑 adapter，provider-free checker 和静态覆盖不是网络已发送或生产副作用实现证据。

### [Audit Starvation: When Budget-Constrained Oversight of LLM Agents Neglects Violation Types, and What Fixes It](https://arxiv.org/html/2612.41276v1)

§§2–6、Limitations：任务切分保持两模型同任务不跨折，区分 pooled recall 与最差类，再对比混合随机和预算优化；审查者看不到真实要求时会少抓该类，增加信息还可能只是把饥饿移到其他类。合成七到八 B 模型与标签可用性限制部署。

### [Strongly Language-Centric Causal World Models](https://arxiv.org/html/2612.41447v1)

§§3–5：每段前更新细粒度文本状态，生成路径共享历史，联合训练；与冻结 LM、单写文本、不同噪声历史的对照有助区分接口设计和训练方式。Minecraft、VLM 评估与受限历史内有效，不认证世界状态真值或开放物理控制。

### [RSIBench: Can AI Agents Improve Their Own Harnesses?](https://arxiv.org/html/2612.41450v1)

§§3.3–4、6：采用同任务实例、模型预算和 verifier 比较首尾版本；训练与 holdout 的改进方向可反转。无固定初版 proposer 的对照，因此不把提升归给递归本身或开放式自我改进；本窗只使用评价合同。

### [How Hybrid Language Models Use Attention and Recurrent State for In-Context Memory v2](https://arxiv.org/html/2612.28608v2)

§5.1、App D/表 21–23：新增评测在 exact KV 下联合更换 recurrent state 与 recent buffer，短输入下迁移仍可能改语言；分组件归因见旧 §3–4；在测试长输入及 27B 设置中，注意力中原指令仍能主导，不能泛称模型不依赖 recurrent。文章按共享样本分组区间，值只作确版纠正，不认可部分缓存的通用迁移。

### [Delta-Softmax Attention: Unbounded Recall with Key-Selective Erasure and Constant-Memory Scaling v3](https://arxiv.org/html/2612.20844v3)

§§3.3、4.4、图 1/表 2/表 6、App D.4：将旧版 headline 改为在具名合成条件及实占页留存量下的经验结果；区分按语义阈值抹除与 pool 到水位回收。保留池是物理上界，不等任意事实精准召回、额外元数据为零或固定 SLO。

### [Short Prompts, Still Trapped: A Metastable Prefix-Cache Failure in vLLM v2](https://arxiv.org/html/2612.37815v2)

表 1、§§4.3、7、App D：此前同团队数据已更早公开；本版采本次证据限定，不重立新机制。严格闭环与计划发下一轮有两个差异，后者可在前一轮结束前重叠，不能以该对照证明闭环是必要原因；受测 Qwen3-4B/RTX3090/合成日程不足以预测任意负载。

### [Jumpin' Jack Flash: Enabling Long-context Decoding at Scale with ASU v3](https://arxiv.org/html/2612.14543v3)

确版摘要与评估以专用存储原型和 vLLM 接口为对象，修订已明确微基准 P99.99 是实测值而非普遍上界；集中批量读取及双微批重叠与不同 SSD/网络的控制不是同一对象。没有新生产 SLO；不把更早结果重计。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于候选肯定、Books 或无遗漏断言；取得指定材料后仅重开对应项。

- [Google Research Publications](https://research.google/pubs/)：首屏只到年份，主题详情无法给当日的完整边界，需要日期索引或具名正式原件。RSS 与 DeepMind 的限界在 §2，不把论文库当作零命中。
- [HyLin](https://arxiv.org/html/2612.41283v1)：有确名同核心 ICLR 早稿且评审线索已涉及拟采用的模式，早期 [forum/PDF](https://openreview.net/forum?id=OAX2QPoTJg) 和 API 403/验证墙；只有取得有日版本与本次可证增量才重新进入。
- [WorldShop v1](https://arxiv.org/abs/2612.41455v1) 日期由官方 cs.CV New 定位；题摘的跨视角同步写回可能改变后续生成的状态合同，但精确 HTML 未获、[同版 PDF](https://arxiv.org/pdf/2612.41455v1)传输超时（48 MB 文件只取得前段），主站、export 和论文阅读入口未能读到 §3–4。仅在获得同版方法和对照后复开，未从题摘采用实验结论。
- 混元暂停，取得明确解除指示才恢复官方列表，不用技术性替代入口绕过。

本窗确版撤回及定点纠错见[发现记录](../_sources/daily-20261226/DISCOVERY.md#代表排除与日期纠错)。[旧 05-19 日报](../../05/19/README.md)和 Ch45 的 ProxyKV 依赖已撤出，其余旧材料未重审。

## 6. 复核

复核者：`dec26_independent`（非本报告及 Books 写入者）

结论：通过

独立复取 12 类官方日榜，核分段、停止位置、北京窗口及去重；对照全部 48 个家族的日期、证据篇幅与处置。核查 4 条确版撤回、4 项具名重要修订及重要发行的真正发布边界；抽检交通、照护和金融三类领域排除，PlateauTree、Looped KV、TorchSpec 三种同族较早证据，以及 PeerEval 的评价准入边界。HyLin 和 WorldShop 隔离为具名外部保留，混元暂停不解除；未复做全部宽列表正文。Ch25 和 Ch38 的新增推导、两侧衔接和条件，以及 Ch45、05-19 旧采用链的实际定点修正均经独立写后核验。
