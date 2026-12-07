# Daily Research — 2025-05-17

**规范：** V3
**窗口：** 2025-05-16 ～ 2025-05-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T12:11:35+08:00

## 1. 结论

37 个确定归属的材料家族完成审阅与独立复核，其中 6 项深入、31 项标准。ServeGen 的条件流量生成进入 Ch66；ParScale 的同权重多流与相关性条件进入 Ch7；两段均已通过写后复核。三个已撤回家族不参与采用。机构历史档和三件跨日资料留作外部限制，不据此声明无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)及[原研究预览](https://openai.com/index/introducing-codex/)和[同日系统卡](https://openai.com/index/o3-o4-mini-codex-system-card-addendum/)，按官网日期归并同一事件 | 已检查 | 保留原日期字段与 launch 配置，无当日全站完备性承诺 |
| SRC-ANTHROPIC | 官方 Newsroom 历史可读档：05-22 Claude 4/Agent API 到 05-14 web search；该切片无同日候选 | 已检查 | 见当前 Research 首屏与历史正式条目的范围差异 |
| SRC-GOOGLE-AI | DeepMind、Google Research + 当日前后专题查询；可读发布跨 05-14 至 05-20 | 受阻 | Google Research 按日历史目录未恢复；用户停查原件未访问 |
| SRC-META-AI | AI Research 和 Publications；日期+开放模型/训练主题，在返回早年同月同日时不归本窗 | 受阻 | 未恢复日期边界完整的历史页面 |
| SRC-QWEN | 旧官方 Blog 第 2 页 06-05→04-29，第 3 页始于 03-28；切片无同日候选 | 已检查 | 无；ParScale 已核同日 arXiv；Qwen 仓库 commit 不替代正文公告 |
| SRC-DEEPSEEK | 官网页和 Change Log 的 05-28 R1→03-24 V3，组织新仓限定查询 0；该发布切片无同日候选 | 已检查 | 不证明当日仓库没有其他活动 |
| SRC-MOONSHOT | Platform Blog 07-11 K2→05-06 长思考 API，组织新仓限定查询第 1 页 0；无同日候选 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 用户指示停止本来源和替代入口；未访问 | 受阻 | 仅在用户授权重开时检查原始研究目录 |
| SRC-ZAI | Research、官方发布说明、新仓限定查询 | 受阻 | 动态正文未恢复日期层，现行说明只给较新 release |
| SRC-BYTEDANCE-SEED | 官方 Research/论文目录和 Model Portfolio 05-13 Seed1.5-VL→06-25 Seed1.6 | 受阻 | 模型历史切片无同日事件，官方论文目录历史切片未恢复 |
| SRC-BAIDU-ERNIE | 双语研究博客及官方 release，当前旧切点 06-30 ERNIE 4.5 | 受阻 | 未恢复 05-16 的日期级博客目录，不以最新发布判断无结果 |
| SRC-XIAOMI-MIMO | 官网、旧文档 News 05-08 技术报告→05-30 RL 更新和 GitHub 查询；无同日新事件 | 已检查 | 无 |
| SRC-MINIMAX | 双语 Blog／Agent Tech Blog 及早期模型原页，组织新仓第 1 页 0 未截断 | 受阻 | 早期语音/多模态 Blog 日期层不完整 |
| SRC-ARXIV | [同日主题、十二分类补检与逐项处理](../_sources/daily-20250517/ARXIV.md)；原公告 90 天限制，以精确 v1 和同 DOI 发布商登记复算限定日期 | 受阻 | 已限定主题工作完成；三件跨日区间仍需外部历史公开原件，未纳入当窗采用 |
| SRC-OPENREVIEW | 只为 [SpikeVideoFormer v1](https://arxiv.org/abs/2505.10352v1) 定点核验同族会议原件、forum 与公开日期字段，未查询用户指定停查的 Google 原件。 | 受阻 | 合法公开入口未给可验证的论坛开放日；只采用已核验的 arXiv 公告界，不以当前会议索引推断全文首公开。 |
| SRC-MLSYS | [MLSys 2025 日程](https://mlsys.org/virtual/2025/calendar) 本窗对应当地 05-15 下午 serving session；定点比对 5 份同题更早公开稿 | 已检查 | 限该触发；日程和无日期 proceedings 不证明本窗新原件或实质修订 |

机构入口链接、查询参数、分页停止点和历史限制见[机构原始记录](../_sources/daily-20250517/OFFICIAL.md)。按需来源只做上述具名检查，未扩扫每周来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ServeGen: Workload Characterization and Generation of Large Language Model Serving in Production](https://arxiv.org/abs/2505.09999v1) | 2025-05-16 | 以分客户端的生产负载条件构造可组合的性能基准，揭示独立抽样的容量偏差；3 + 2 + 2 = 7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#benchmark-client-也是-measurement-instrument) 新增生成质量与留出回放，写后复核通过 |
| [FLASH: Fast All-to-All Communication in GPU Clusters](https://arxiv.org/abs/2505.09764v1) | 2025-05-16 | 先饱和最慢机间网络，再用较快机内路径重分发以削减异构链路的 stragglers；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#单一路径-p2p-到可重放的多路径传输) 两级重分配、matching、瓶颈下界与 completion 合同；局部实测在本报告保留 |
| [Lossless Compression for LLM Tensor Incremental Snapshots](https://arxiv.org/abs/2505.09810v1) | 2025-05-16 | byte-grouping + 自适应 Huffman/RLE 在可比增量 shard 上换取无损压缩吞吐与比例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留同平台 codec 对照，不改写 checkpoint 一致性、落盘与恢复合同 |
| [Predictability Shapes Adaptation: An Evolutionary Perspective on Modes of Learning in Transformers](https://arxiv.org/abs/2505.09855v1) | 2025-05-16 | 用稳定性和 cue 可靠度分别干预，发现 ICL/IWL 分工与顺序随任务变化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控 regression/Omniglot 行为，不从小模型扩大为语言模型普遍规律 |
| [SpecOffload: Unlocking Latent GPU Capacity for LLM Inference on Resource-Constrained Devices](https://arxiv.org/abs/2505.10259v1) | 2025-05-16 | 给 offload 的 GPU 等待窗口提供常驻 draft，并轮换批次重叠起草、传输、验证；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#memory-limited-speculation-要联合规划树与驻留状态) 的同机传输窗口、权重/KV 放置与验证分工；批次实现和离线吞吐仅留报告 |
| [Reinforcing the Diffusion Chain of Lateral Thought with Diffusion Language Models](https://arxiv.org/abs/2505.10446v1) | 2025-05-16 | 把反扩散 step 作为 RL 轨迹，并在离散掩码模型学习先选位置再填 token 的联合动作；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#reward-更新需要先定义采样路径上的-policy) 已分开选位与 token policy，并说明可见后态的边缘化；本稿保留 v1 分布作实例 |
| [Fine-tuning Diffusion Policies with Backpropagation Through Diffusion Timesteps](https://arxiv.org/abs/2505.10482v1) | 2025-05-16 | 保留 rollout 噪声，使 PPO 基于噪声增强状态的环境动作概率从整条去噪链回传；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留模拟样本效率，不从条件化似然声称精确原边缘目标或真实控制安全 |
| [MASSV: Multimodal Adaptation and Self-Data Distillation for Speculative Decoding of Vision-Language Models](https://arxiv.org/abs/2505.10526v1) | 2025-05-16 | 复用目标视觉编码，轻投影再用目标响应调 draft 分布，并用消融区分两步；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模型和任务条件内的视觉 drafter 适配实测，不改通用 target verification 合同 |
| [Introducing Codex](https://openai.com/index/introducing-codex/) | 2025-05-16 | 同家族含 system card；将可独立执行的 cloud coding task、受限环境、运行证据、用户审阅与外部提交分责；2 + 2 + 2 = 6，安全发布定点深入 | 深入完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84](../../../../books/part-07-agent/84-agent-platform.md#evaluation-从答案扩展到-trajectory) 的隔离执行、trace 证据与 Human Review／Done 分责；保留版本事实，不作现行设置说明 |
| [EWMBench: Evaluating Scene, Motion, and Semantic Quality in Embodied World Models](https://arxiv.org/abs/2505.09694v1) | 2025-05-16 | 场景、动作、语义分测，对照通用视频量尺的人评排序差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：保留原对照和局部适用约束 |
| [Exploring the generalization of LLM truth directions on conversational formats](https://arxiv.org/abs/2505.09807v1) | 2025-05-16 | 较长对话的早位置 truth probe 迁移失效及固定末尾控制；2 + 1 + 2 = 5 | 标准完成 | 仅报告：保留原对照和局部适用约束 |
| [Pre-Act: Multi-Step Planning and Reasoning Improves Acting in LLM Agents](https://arxiv.org/abs/2505.09970v1) | 2025-05-16 | 比较同模型滚动重规划与 ReAct 的 turn/E2E 两类结果；2 + 1 + 2 = 5 | 标准完成 | 仅报告：保留原对照和局部适用约束 |
| [ImagineBench: Evaluating Reinforcement Learning with Large Language Model Rollouts](https://arxiv.org/abs/2505.10010v1) | 2025-05-16 | 生成 rollout 和真实 rollout 在未见难任务上的替代差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：保留原对照和局部适用约束 |
| [Exploring the Deep Fusion of Large Language Models and Diffusion Transformers for Text-to-Image Synthesis](https://arxiv.org/abs/2505.10046v1) | 2025-05-16 | 深浅融合对照中对齐升而视觉质量可反退；3 + 1 + 2 = 6 | 标准完成 | 仅报告：保留原对照和局部适用约束 |
| [FlowDreamer: A RGB-D World Model with Flow-based Motion Representations for Robot Manipulation](https://arxiv.org/abs/2505.10075v1) | 2025-05-16 | 显式 3D motion 连接动作状态与下一帧渲染，反转 flow 核验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留原对照和局部适用约束 |
| [XRAG: Cross-lingual Retrieval-Augmented Generation](https://arxiv.org/abs/2505.10089v1) | 2025-05-16 | 从跨语 RAG 分离错答语言与跨语多证据整合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留原对照和局部适用约束 |
| [Mining Hidden Thoughts from Texts: Evaluating Continual Pretraining with Synthetic Data for LLM Reasoning](https://arxiv.org/abs/2505.10182v1) | 2025-05-16 | 同源、同 token 对照 raw text CPT 与生成推断 CPT；2 + 1 + 2 = 5 | 标准完成 | 仅报告：保留原对照和局部适用约束 |
| [Hierarchical Document Refinement for Long-context Retrieval-augmented Generation](https://arxiv.org/abs/2505.10413v1) | 2025-05-16 | 层次结构加可恢复片段引用，在同一 2k 上下文比 refiner；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留原对照和局部适用约束 |
| [UniEval: Unified Holistic Evaluation for Unified Multimodal Understanding and Generation](https://arxiv.org/abs/2505.10483v1) | 2025-05-16 | 让统一模型理解误差进入自评而不冒充独立外判；2 + 1 + 2 = 5 | 标准完成 | 仅报告：保留原对照和局部适用约束 |
| [KAITIAN: A Unified Communication Framework for Enabling Efficient Collaboration Across Heterogeneous Accelerators in Embodied AI Systems](https://arxiv.org/abs/2505.10183v1) | 2025-05-16 | 按加速器厂商域内走 native collective，再用通用域间桥与按设备吞吐分配的 shard；观察配置添卡与调度不能混作同变量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留原对照和局部适用约束 |
| [J1: Incentivizing Thinking in LLM-as-a-Judge via Reinforcement Learning](https://arxiv.org/abs/2505.10320v1) | 2025-05-16 | 把可验与不可验 prompt 变为可训练判决；定点测 pairwise 顺序翻转和 pointwise 平票的取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留原对照和局部适用约束 |
| [Rethinking Repetition Problems of LLMs in Code Generation](https://arxiv.org/abs/2505.10402v1) | 2025-05-16 | 用 grammar 识别 tokenize 后文本不同但代码结构相同的套用，再惩罚相应 token；2 + 1 + 2 = 5 | 标准完成 | 仅报告：保留原对照和局部适用约束 |
| [Learning to Think: Information-Theoretic Reinforcement Fine-Tuning for LLMs](https://arxiv.org/abs/2505.10425v1) | 2025-05-16 | 以 Fisher/低秩近似的 episode 信息贡献做 dense reward，与只在完整结果给 reward 分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留原对照和局部适用约束 |
| [Real-Time Out-of-Distribution Failure Prevention via Multi-Modal Reasoning](https://arxiv.org/abs/2505.10547v1) | 2025-05-16 | 慢频离线准备语义 fallback 目标与代价，运行期由 monitor 触发动态约束规划；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留原对照和局部适用约束 |
| [Parallel Scaling Law for Language Models](https://arxiv.org/abs/2505.10475v1) | 2025-05-16 | 以共享权重并行流＋学习汇聚增加参数规模与串行生成之外的并行计算轴；2 + 2 + 3 = 7 | 深入完成 | 整合：`WORLDVIEW-SCALING-LAW` [Ch7](../../../../books/part-01-worldview/07-scaling-law.md#把训练配置与部署期计算一起选择) 新增同权重多流约束，写后复核通过 |
| [ManipBench: Benchmarking Vision-Language Models for Low-Level Robot Manipulation](https://arxiv.org/abs/2505.09698v1) | 2025-05-16 | 把部分低级动作选择做成 MCQ，再用同一组有限模型的真实操作校准代理；2 + 1 + 2 = 5 | 标准完成 | 仅报告：作者对照的局部适用范围见证据段 |
| [EnerVerse-AC: Envisioning Embodied Environments with Action Condition](https://arxiv.org/abs/2505.09723v1) | 2025-05-16 | 分层动作条件、多视角射线与失败轨迹提高闭环替身对比较测试的可用性，但不替代实际成功率；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者对照的局部适用范围见证据段 |
| [Rethinking Circuit Completeness in Language Models: AND, OR, and ADDER Gates](https://arxiv.org/abs/2505.10039v1) | 2025-05-16 | 单向干预不保证覆盖可互代的 OR 通路；用双向替换和等边数量的反证分开完整与忠实；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者对照的局部适用范围见证据段 |
| [Towards a Deeper Understanding of Reasoning Capabilities in Large Language Models](https://arxiv.org/abs/2505.10543v1) | 2025-05-16 | 同一模型的反思与计划效果随动态任务、动作可见性和难度变化，静态题分不代行动验收；2 + 1 + 2 = 5 | 标准完成 | 仅报告：作者对照的局部适用范围见证据段 |
| [Out-of-distribution generalisation is hard: evidence from ARC-like tasks](https://arxiv.org/abs/2505.09716v1) | 2025-05-16 | 加入针对变换的归纳偏置能让 OOD 输出接近满分，但不证明学到可组合特征；2 + 1 + 2 = 5 | 标准完成 | 仅报告：作者对照的局部适用范围见证据段 |
| [Improving the Euclidean Diffusion Generation of Manifold Data by Mitigating Score Function Singularity](https://arxiv.org/abs/2505.09922v1) | 2025-05-16 | 把低噪声的 score 病态分解到切向和法向；不同噪声、训练目标与采样器选择有可观察限制；2 + 1 + 2 = 5 | 标准完成 | 仅报告：作者对照的局部适用范围见证据段 |
| [From Trade-off to Synergy: A Versatile Symbiotic Watermarking Framework for Large Language Models](https://arxiv.org/abs/2505.09924v1) | 2025-05-16 | logits 与 sampling 两种水印可组合或按 token entropy 分路，检测/文本质量分别验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者对照的局部适用范围见证据段 |
| [CAFE: Retrieval Head-based Coarse-to-Fine Information Seeking to Enhance Multi-Document QA Capability](https://arxiv.org/abs/2505.10063v1) | 2025-05-16 | 在有用证据召回和干扰噪声的折衷中，粗筛真删除，细粒度 steering 保留不确定候选；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者对照的局部适用范围见证据段 |
| [SpikeVideoFormer: An Efficient Spike-Driven Video Transformer with Hamming Attention and $\mathcal{O}(T)$ Complexity](https://arxiv.org/abs/2505.10352v1) | 2025-05-16 | spike Hamming 注意力可用线性 token/时间运算量保 joint 空时交互，和物理能耗分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：作者对照的局部适用范围见证据段 |
| [NVSPolicy: Adaptive Novel-View Synthesis for Generalizable Language-Conditioned Policy Learning](https://arxiv.org/abs/2505.10359v1) | 2025-05-16 | 自动选合成视角，再把语义／余量特征分给高层技能和低层动作，失真不直接拥有执行权；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者对照的局部适用范围见证据段 |
| [IN-RIL: Interleaved Reinforcement and Imitation Learning for Policy Fine-Tuning](https://arxiv.org/abs/2505.10442v1) | 2025-05-16 | 周期性交错 IL/RL 并投影分离冲突梯度，局部减少从 demonstration 出发的 online 崩退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者对照的局部适用范围见证据段 |
| [Does Feasibility Matter? Understanding the Impact of Feasibility on Synthetic Training Data](https://arxiv.org/abs/2505.10551v1) | 2025-05-16 | 控制同底图编辑与训练更新次数后，属性可行性不是一刀切的训练过滤准则；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者对照的局部适用范围见证据段 |

## 4. 证据与知识整合

### [ServeGen: Workload Characterization and Generation of Large Language Model Serving in Production](https://arxiv.org/abs/2505.09999v1)

总体到达过程在负载平稳或做单变量组件扫点时容易生成和复现。可是在真实请求混合里，少数客户端的突发会同时改变总 QPS、输入／输出长度及会话构成。[v1 正文](https://arxiv.org/html/2505.09999v1) §2.2 的百炼轨迹覆盖 2025 年 1–4 月、12 个模型、约 35.4 亿请求；这只是观察域，不是所有评测或客户人口。§3/§5 指出日内 rate/CV 漂移和会话内 ITT；§6.1 Fig.18 先为每个客户端分别抽请求时间和数据、按目标总速率缩放并做会话感知模拟，再按时间组合。§6.2 Fig.19 的 Naive 按总体重采样，也匹配 rate 与总体 burstiness，变化期同样允许 time-varying rate；仍不能很好重现三秒窗内的速率与数据形状联动，不是简单比较 Poisson 与任意非 Poisson。

§6.3 Fig.20 选取 M-large 的一段 10 分钟、30,000 请求轨迹；实际压测以 vLLM、每实例 2×A100 80GB、Qwen2.5-14B 与 PP 运行，不是 M-large 原生产模型。单实例先调速找 P99 TTFT/TBT 下的吞吐门，再用实际请求轨迹检查推导的实例数。TTFT 2.25s、TBT 0.5s 这一格中，Naive 建议 12、ServeGen 建议 25，报告的 50% 配置不足和 4% 超配对应实际需约 24 个实例。精度、并发分布与路由策略未在该实验设置披露（Not Disclosed）；短窗、较小模型、选择的单平台负载和不公开原日志均限制外推，§7 也指出没有覆盖插件调用的执行依赖。没有运行 artifact 或复现实验。

Books 的差异是**生成侧保留条件联动**，不是泛加「负载重要」：Ch56 已以给定 workload 做定容搜索，Ch70 已以突发与闲置估计利用率；Ch66 原有的是 client 施压器排队与 server 到达失真。Ch66 `Benchmark Client 也是 Measurement Instrument` 后的新增段落独立读回，区分生成质量与传输失真，按客户端保存关联，建议以未拟合的真实轨迹校准，不冒充原作者已经做了独立 holdout；保留稳定组件独立扫描并计入脱敏、切片、重校准与回放成本。

### [FLASH: Fast All-to-All Communication in GPU Clusters](https://arxiv.org/abs/2505.09764v1)

[v1 正文](https://arxiv.org/html/2505.09764v1) §4.2–4.4 把机间需求矩阵先按服务器配对聚合、用快机内链路把同一目的服务器的 payload 分到各 NIC 对应 GPU，再以 Birkhoff 分解安排每步的无 incast 匹配。收到数据后把块送回真实目标 GPU；流水按块大小递增，使本轮本地归位可与下一轮机间通信重叠，头尾不能完全隐藏。每节点有相同数量 $m$ 个 GPU、每 GPU 专用 NIC、节点内 mesh、节点内原生流量不大于假设的机间流量以及 $B_1>B_2$ 时，理想机间下界是最大服务器总发／收量除以 $m B_2$，作者 §4.4 的比例上界为 $1+(m+2)B_2/B_1$；没有把理论界外推到任意真实 NIC、机内争用、短包启动延迟或随机到达过程。§5 中每个控制线程交换流量矩阵后独立运行确定性调度器，dispatch／combine 的传输优化不更改 top-K 路由或正确性合同。

§6 Fig.12–17：实测是 4×8 MI300X、64 GB/s 机内链接、每 GPU 100 Gb/s NIC 及 RoCEv2；合成 balanced/random/Zipf 和 Megatron-LM MoE 的测量分开。训练 §6.2 Fig.14 的 top-2 expert 数扫描相对默认 RCCL fanout 报告 1.18–4.48×，固定 32 expert／4 节点的 top-4 是另外一个实验点，不能混入 top-2 的收益。模型参数、精度和 batch 未在该段披露（Not Disclosed）；请求长度、concurrency、serving SLO 不适用。固定 staging 让小消息固定时延显著，随机负载的额外中间 buffer 约 30%（Fig.17b）；TACCL 在非平衡负载的计划成本过高而被从后续比较中排除。更大规模、多种 GPU fabric 的比较是 §6.3 仿真，不是实测。没有复验实现或运行收益。

Ch36 已明确解释快机内重分配保持 server-pair aggregate、block/server matching 控制瓶颈，以及归位、重组、completion 仍归通信层，局部重分配付费并保直接路径。FLASH 新增的真实硬件、短包、在线 CPU 计划和 staging 对照限定了一个实证点，不需要新 owner 或重复写两级原理。

### [Lossless Compression for LLM Tensor Incremental Snapshots](https://arxiv.org/abs/2505.09810v1)

[exact-v1 正文](https://arxiv.org/html/2505.09810v1) §3–5 Fig.10–14：在公开模型的连续快照增量上研究字节通道的分布。将不同指数／尾数字节分组，按块适配 Huffman，并为整段重复值用 RLE；有损更小不适用 bit-exact 状态。AMD EPYC 7343 16 核、512 GiB 和 23 TiB NVMe 上统计各 shard-delta；固定字节分组后才比 codec。RAM-disk、128 MiB buffer 的并行扩展实验用 PLMC/PIGZ/PBZ2 得到 0.597/0.623/0.628 输出比，作者摘要的 2.78/3.76 GiB/s 是 16 核编码、解码，不是端到端保存。LZ4 可更快但比率差；压缩随训练阶段变化，字节准备、CPU、链路、持久存储和恢复路径都必须另测。未测灾难恢复成功率，serving 并发与 SLO 不适用。

### [Predictability Shapes Adaptation: An Evolutionary Perspective on Modes of Learning in Transformers](https://arxiv.org/abs/2505.09855v1)

[exact-v1 正文](https://arxiv.org/html/2505.09855v1) §3–4 Fig.3–5：用权重长期可见的任务稳定性和 context cue 对当前任务的可靠性作为两个变量，并构造当前 context 与权重记忆冲突的 probes；从响应选择给 ICL 使用作行为代理。高稳定性促 IWL，可靠 cue 在环境低稳定时更有用；Omniglot 类别数减少后，本来可能先 ICL 再 IWL 的时间顺序在受控条件下反过来。对比是受控正弦 regression 与 Omniglot，不是自然语言；probe 不定位实际电路，类比不等生物证据。没有将串行观察扩大成普适学习规律。

### [SpecOffload: Unlocking Latent GPU Capacity for LLM Inference on Resource-Constrained Devices](https://arxiv.org/abs/2505.10259v1)

[exact-v1 正文](https://arxiv.org/html/2505.10259v1) §4.1–4.3：把独立的 request batches 在 draft 与 target 间轮换，使当前批验证时另一批起草。旧 target KV 交 CPU，attention 与 GPU 端权重加载/FFN 按流水安排；planner 依硬件测量和验证通过数选择 batch、放置和 draft 长度，而不是仅最大化接受率。Target 完成轮次才交换批次，不把 draft 当提交者；论文的数值吞吐不能单独认证拒绝回滚、任意随机 sampler 的分布精确或服务 tail。§5 Fig.5/表1–4：Transformers 4.47.1、RTX4090、PCIe Gen3/4 ×16 两种 CPU/DRAM 条件、BF16 Mixtral 8×7B／8×22B 和 Mistral-7B draft。端到端吞吐相对 FlexGen 的两组平均 2.53×/2.54× 绑定上述试验；Fig.5 的 batch 可按 engine 调整，Fig.5 不是同参数单请求配对延迟，也无服务 SLO。SummEval 表4 的 8×7B 全策略示例为 80 prefill、192 decode 每组／两组轮换、draft 8×8；随机放置、串行 SD、无 SD 有单独对照。§5.5 8×22B 跨 disk 只剩无 disk 配置 29.3% 吞吐，但硬件和 DRAM 也不同，不能全归因于磁盘。两套模型状态、CPU 计算、搬运、失败回退均付费；无 I/O slack 时原 offload/target-only 合理。Ch48 的相邻现有分支分别覆盖在同机目标传输窗口运行 draft 与按 CPU attention/GPU FFN、实际 acceptance 联合放置；不重复新增一个机制 owner。

### [Reinforcing the Diffusion Chain of Lateral Thought with Diffusion Language Models](https://arxiv.org/abs/2505.10446v1)

[exact-v1 正文](https://arxiv.org/html/2505.10446v1) §3.2–3.3：SEDD 用 reverse transition 的 concrete score 参数化 policy；LLaDA 一步先由可学习分数以 Plackett–Luce 无放回采样 K 个**有序位置**，再给所选位置采 token，日志记录下的完整动作概率由两部分相乘。相乘并不等于只观察可见后态时的精确 marginal（不同内部顺序可以落到同一后态）。Outcome reward 只核最后答案，不能读出过程忠实度。§4 表2 的 LLaDA 8B GSM8K 78.3→88.1、MATH 38.9→44.6 是该论文零样本对照；后训练数据、采样预算、生成长度并非所有外部对照都相同，表4 的更长生成另算。表3 单训 UPM 比固定选位强、与模型一同训练又不同，支持受限设计而非普适排序策略。生成轨迹、打分、reference 计算、位置选择与检验都付费；不把得分升高写成净加速。Ch24 现有正文已经把离散位置抽样、填值随机性和可见后态的边缘化分开；v1 的显式联合参数化只留本日报实例，不为另一种概率分布重复写书。

### [Fine-tuning Diffusion Policies with Backpropagation Through Diffusion Timesteps](https://arxiv.org/abs/2505.10482v1)

[exact-v1 正文](https://arxiv.org/html/2505.10482v1) §5.1–5.2：将预采噪声放入增强 MDP 的状态／rollout buffer，更新时用同一噪声重新衔接各去噪步骤，PPO 只对真正与环境互动的一次动作结算，反传穿过去噪链。可算的是该扩展条件下的 likelihood，而不是原策略积分掉噪声之后的边缘 likelihood。§6 Fig.3–7/表1 的 D4RL medium locomotion、Robomimic 和离散多人足球对照 DPPO/标准 MLP PPO 等，报告三 seed 的平均与离散，支持本合同下的样本效率，环境不同的 normalized score 不横并。训练需存噪声并重算多步，数据效率不等墙钟或生产部署；模拟不证明真机安全，附录另有视觉单任务，不把它扩大为通用 VLA。

### [MASSV: Multimodal Adaptation and Self-Data Distillation for Speculative Decoding of Vision-Language Models](https://arxiv.org/abs/2505.10526v1)

[exact-v1 正文](https://arxiv.org/html/2505.10526v1) §3–5 表1–2：冻结并复用目标视觉编码，先调轻投影连接小语言模型，再用目标的图文生成结果做自蒸馏。Qwen2.5-VL 7B 在 $T=0$、proposal length=5 的同文本 draft 基线中，整体平均接受 2.46→3.20 tokens/目标 forward、wall-clock 1.28×，COCO 图像描述的 1.46×是特定子任务。Gemma3 的仅适配不蒸馏稿反而 2.74→2.33，再加蒸馏为 3.14；说明输入表示接通不等于 draft 分布已对齐。将训练、投影、共享编码 reuse 和 verification 的费用分开；原配置不认证新 models、长图序列、高并发或服务 P99；硬件／精度与服务并发未在主对照披露（Not Disclosed），未运行代码。

### [Introducing Codex](https://openai.com/index/introducing-codex/)

公告和[同日系统卡原件](https://cdn.openai.com/pdf/8df7697b-c1b2-4222-be00-1fd3298f351d/codex_system_card.pdf)共同声明了 2025-05-16 发布（日期级，保留官方原口径），合并为同一发布家族。按公告的 `How Codex works`、`Secure execution`，每个任务独立 workspace；用户可指定 repo/依赖及环境，完成 setup 后当时的任务运行禁网。Agent 可执行测试、在任务环境形成 diff/提交并给出日志与文件证据；这些是运行可归因性的链条，不是测试一定充分，更不授自动合并。Card §1–2 的标准、模型拒绝及控制风险评估仅为厂商对应发布态评价，不能由评测或任务级隔离推通任意工作区、依赖、secret 暴露、任意副作用或生产安全。本日不展开攻防任务流程；不采用 6 月 3 日新增联网等后来功能或当前产品设置说明。Ch84 已明确写了每 issue 隔离 workspace、证据轨迹和完整权限，以及一次成功 `AgentRun` 只能交给 `Human Review` 的外部 owner 分责，这次不同版本事实仅作历史例证。

### [EWMBench: Evaluating Scene, Motion, and Semantic Quality in Embodied World Models](https://arxiv.org/abs/2505.09694v1)

§3.2/§4 Fig.5–6、表2：场景比较 DINOv2 patch 向量，动作由适配的末端执行器 detector 追踪、与参考轨迹的偏移及形状比较，语义另算；三个评价对象不是一个画质分数。四种受评生成模型上人工排序与 EWMBench 的一致程度优于 VBench，支持特定受测片段的选择变化，不证明一点轨迹代理能够判所有交互因果。排序归并、标注与参考轨迹成本，运动/末端检出失败及未知场景泛化应单独列；无真实闭环控制验收。

### [Exploring the generalization of LLM truth directions on conversational formats](https://arxiv.org/abs/2505.09807v1)

§2–3、Fig.4–8：固定两种 8B 指令模型（Llama-3、Ministral），在三类基础对话的末句或长后缀版本、以及两者均加固定 phrase 的版本对比 activation probe 迁移；离末位更远时原 probe 明显退化。无关控制 phrase 对照部分改善，询问真假专用 phrase 平均进一步改善，支持一致读出和目标回顾的可能性，不证明恢复的激活维度是内部 universal truth。报告有关人工构造真假标签、句位和提示结构，不授真实欺骗检测或上线保证。

### [Pre-Act: Multi-Step Planning and Reasoning Improves Acting in LLM Agents](https://arxiv.org/abs/2505.09970v1)

§3–4、Table 2 与两级评价：在同样模型和任务上比较先生成多步计划、每次 tool result 重写后续计划与 ReAct 一次一步。Turn-level 对标注动作算召回、工具参数精确匹配；最终对话 E2E 走另一套模型辅助评价及工具响应，不能把两分母合并。Glaive/私有/Almita 相对于 ReAct 的局部增益与 fine-tuned 70B 对 GPT-4 跨模型对照分开；计划长度和推理 token 没有隔离到同预算，不承诺低延迟、独立变更安全或计划可执行。

### [ImagineBench: Evaluating Reinforcement Learning with Large Language Model Rollouts](https://arxiv.org/abs/2505.10010v1)

§3–5、Fig.6：先在有真实交互的训练任务上拟合语言模型，再生成未见指令的 imagined transitions，与环境轨迹共同喂入 BC、CQL 等离线策略；训练 batch 按 1:1 混合，3 random seeds，最后 5 checkpoints 均值。对新任务有真正环境 rollout 的参照，摘要 hard 条件 35.44% 比 64.37%，不是给定真/假轨迹完全可等同；同动作换说法的 rephrasing 有不遵从平均排序（如 CQL）的边界。文本 policy 目标、模拟域、生成算力/筛查成本保留，不能把新任务生成样本当无条件替代真实交互或真机安全。

### [Exploring the Deep Fusion of Large Language Models and Diffusion Transformers for Text-to-Image Synthesis](https://arxiv.org/abs/2505.10046v1)

§4–5 Tables 1–2：逐层共享 self-attention 对照长上下文 LLM 最末层条件的 shallow self/cross-attention，统一 VAE、训练配置（BF16/TPU v4，batch=512）及推理 25 步、CFG=6；三个架构参数仍是 2.45B/2.47B/2.62B，并非严格等量。相对 shallow cross-attention，deep fusion 的 GenEval 0.51 vs 0.49、DPG 76.6 vs 76.3，但 FID 27.33 vs 24.00 反退。另 A100/AMP/BS1 测得约 1.66s vs 1.86s，显卡及统计条件不能混成所有 setting 的净收益；文本契合、视觉质量与总开销需分开选。

### [FlowDreamer: A RGB-D World Model with Flow-based Motion Representations for Robot Manipulation](https://arxiv.org/abs/2505.10075v1)

§3–4 Fig.2/4/6/7：用动作与 RGB-D 先预测显式 3D scene flow，再让扩散根据此中间量渲染下一帧。反转 flow 使预测明显变差，支持渲染器消费了 motion 条件；相关性图不是误差的完整因果分解。VP² 下 RoboDesk 4 seeds/Robosuite 3 seeds，对照单阶段 RGB-D Vanilla 有帮助，但其他视觉视频模型平均仅可比（上下文设置有别）；作者另测 RT-1/Language Table 视觉预测。额外预测器、深度感知、累积误差、规划回放付费，漂亮图像不证明闭环控制或真实安全。

### [XRAG: Cross-lingual Retrieval-Augmented Generation](https://arxiv.org/abs/2505.10089v1)

§5 Table 4–6：给定两篇支持、六个 distractors，英文文档+非英提问常切回英文答案；多语检索对照分别替换 query、支持和干扰语言，支持证据融合是独立的失败点。5 个模型；三模型评审 majority vote 加语言检测，不是先用不同 retriever 再猜原因。人工一致性 Cohen’s κ 0.71，译文方案和新闻主题仍影响结果。同模型的检索、对齐和回答语言需要单独监控，不由一个 QA 分数抵消多个失败，非自然召回率测量。

### [Mining Hidden Thoughts from Texts: Evaluating Continual Pretraining with Synthetic Data for LLM Reasoning](https://arxiv.org/abs/2505.10182v1)

§3–4 Fig.1/4：用 Gemma2-9B-it 给 OpenWebMath/FreeLaw 文本附加合成假想推理，base Gemma2-9B 对照相同原文本常规 CPT；Fig.4 同累计 token 点仍有差，不只增加 token 数。MMLU 难题分类来自评估流程，局部 ~8 分差不等因果证明思维深度；同教师、语料处理、质量与 exposure／FLOPs 并非全消融。Law→STEM 的转移属于该设置，不证明还原了文本作者未写出的真实思考、任意专业语料都应改写，且要计合成筛查成本。

### [Hierarchical Document Refinement for Long-context Retrieval-augmented Generation](https://arxiv.org/abs/2505.10413v1)

§3–4, Table 1–2、Appendix C：用轻量 XML 表示层级概要和段落首尾片段，按引用恢复原文后，先按全局 query 目标组织、再自适应选择局部片段；缩表示可增 parser 损失，不能凭匹配断言引用正确。七个 QA 集中将其他 refiner 与 LongRefiner 放在同一 2k tokens 限制，full context 为单独无上限对照；可用输入、人评/打分与预算不混。附录的 vLLM/T=0 和 Qwen2.5-7B 迁移是限定对照，preprocess、reranker 和 `LongRefiner` 自己的额外训练推理需入账，不以单表均值保证所有语料 10×。

### [UniEval: Unified Holistic Evaluation for Unified Multimodal Understanding and Generation](https://arxiv.org/abs/2505.10483v1)

§3–4 Fig.2/4、表2：统一模型先生成视觉输出，再由自身理解路径回答多选题，题集覆盖 81 细标签；额外模型对照可做只评 generation。它把理解误差计入统一分而不是让外部 judge 独占误差，但生成与 scorer 同一模型不能提供独立 generation 证明。十种 open unified models 的 invalid 输出也进入结果，Fig.4 人评对照只支持所选样本、题型与分母。自评相关错误、多选猜测、生成成本与人评开销需保留，不从单榜推任意多模态质量。

### [KAITIAN: A Unified Communication Framework for Enabling Efficient Collaboration Across Heterogeneous Accelerators in Embodied AI Systems](https://arxiv.org/abs/2505.10183v1)

§3–4、Fig.2–3：组内复用 NCCL/CNCL，跨 NCCL/CNCL 用通用通信，profile 给不等算力分配训练样本。在 GTX1080 两卡与两 MLU 的 CIFAR-10 实验，4 accelerator 混合 137.4s 对 2GPU 236.4s 或 2MLU 166.3s，不是同卡预算的提速。Fig.3 比较的 adaptive/fixed 切分文字有示意表述，没完整给定设备比分配数据，不推 ‘最佳’。通信桥/同步、profile 漂移、故障和异构 numerical equality 均要求独立确认；不采用 42% 为同预算 LLM/VLA 或生产收益。

### [J1: Incentivizing Thinking in LLM-as-a-Judge via Reinforcement Learning](https://arxiv.org/abs/2505.10320v1)

§2.2–§3.2、Tables 2–3：构建成正确/错误响应判定，用可检验的判定反馈训练 8B/70B judge；交叉顺序下重复评估。同模型双序训练减少但不消除 position flip；pointwise 独立打分结构上避免比较位置，但同分变 tie，既非自动正确也不是独立人类验证。Table3 的正确性、consistency 与 flip/tie 不能合并解释为统一偏差；多样本测试增吞吐/latency 开销，长思路不自动是有效度证据。

### [Rethinking Repetition Problems of LLMs in Code Generation](https://arxiv.org/abs/2505.10402v1)

§3–5 Table 1–2：以程序结构而非同一子串匹配待惩罚位置，基于语法降低复读驱动 token 概率；对比普通解码策略的 CodeRepetEval 三类来源（合成、基准、现有仓库），另用 HumanEval/MBPP 观察任务质量。合成子集并不是所有 repetition 指标都最优，λ、语言语法、未完成片段和正常惯用重复的误伤边界均存在；未测生产执行安全，低重复不等正确。

### [Learning to Think: Information-Theoretic Reinforcement Fine-Tuning for LLMs](https://arxiv.org/abs/2505.10425v1)

§3–5、Appendix Fig.9–10：episode 贡献用参数信息增益代理、压缩惩罚和低秩 Fisher 近似，分开作用于 reward、参数变化路径和估计代价。作者对照 outcome reward 及替换 learned reward、去惩罚、随机层估计，读数包括准确率/生成 tokens；较少 token 不等更省总训练预算，估计、额外运行及与外部 correctness 的偏差要独立确认。A100 批量 64/128/256 等仅是该实验假设，通用 ‘不用 evaluator’ 不等能独立认证未见任务质量。

### [Real-Time Out-of-Distribution Failure Prevention via Multi-Modal Reasoning](https://arxiv.org/abs/2505.10547v1)

§4–5.3 Table 1–2、Fig.6：慢 VLM 校准风险/备用目标后缓存；仅由 monitor 触发较快 reach-avoid 规划，不能把 VLM 无限制直接变 actuator。ANYmal 数据主要是语义检测而非闭环 recovery；CARLA 轨迹与 Jetson Nano 无人机 hardware demo 分分母，组件均值 0.011s/1.28s（检测/规划）不等最坏时限或完整反应时间。作者仍需指定语义 fallback 策略与静态避让区，monitor 漏报、动态对象、真实硬件异常需冻结更安全状态，保已知控制规则与人工，不从声明 ‘不用人为干预’ 推生产实体安全。

### [Parallel Scaling Law for Language Models](https://arxiv.org/abs/2505.10475v1)

[exact-v1](https://arxiv.org/html/2505.10475v1) §2 Eq.2 让不同可学习 prefix 的并行流共享同一 backbone，再按学习的权重汇聚每步输出；不同于采样多条完整候选再外部挑选。§3.1 Eq.3–4 在等权、共同残差相关系数的简化模型下，残差完全相关就没有该平均收益；当两两残差不相关时，超过常数下界的 loss 项按 $1/P$ 缩小，不要求残差统计独立。实验用动态权重，不据此宣称实测曲线或任意 architecture 遵循该式。§3.2 使用 Qwen2.5 dense 架构、同 tokenizer，分别在 Pile 和 Stack-V2-Python 作局部训练拟合；作者报 P=8 1.6B 在代码接近 4.4B、一般任务在 2.8B 附近，不能将等 loss 换成普适等能力。§3.3 Fig.4 的 BS1/2/4/8 与输入输出 64/128/256/512 token 用 llm-analysis 分析估算，不是设备或产品实测；参数相同不等计算/缓存相同，独立历史 KV 随流数 $P$ 增长，训练、推理和合并都付费。Ch7 新正文经独立写后复核，把 per-token 同权重多状态与外部候选选择分开，含等权与动态加权边界，以及高相关或预算不足时的单流/扩宽保留。

### [ManipBench: Benchmarking Vision-Language Models for Low-Level Robot Manipulation](https://arxiv.org/abs/2505.09698v1)

[v1 正文](https://arxiv.org/html/2505.09698v1) §5–7 Table 4/10 对有动作/关键点的题与 7 个未见真机任务分轨测；主表八模型、每任务三次，聚合 MCQ 的 Pearson 0.889、Spearman 0.850 是这组试验的相关，不是每次预测的可靠度认证，模拟题子集的相关更弱。Hard 一项所有模型都为 0/3，所测模型即使有较高 MCQ 分也不能用同分对硬例部署放行。题面有明确备选方案，不测开放控制；动作执行、安全与生成策略的新任务外推仍须真机约束。

### [EnerVerse-AC: Envisioning Embodied Environments with Action Condition](https://arxiv.org/abs/2505.09723v1)

[v1 正文](https://arxiv.org/html/2505.09723v1) §3–4.2 Fig.6–7：trajectory-conditioned video diffusion 从预测动作产生下一段多视角观察，作者比较真机与生成视频的跨任务次序及一个 ‘Take a Bottle’ 的三个 checkpoint 趋势。3 名独立评审判断成功/失败；是否盲于来源、统计不确定性未在对应段落披露，绝对率并不相同。更长序列出现模糊；单视角约 30 chunk、多视角约 10 chunk 的观察边界不是控制 horizon 保证。§4.3 20 宗示范 vs 20 再加 30% 生成的案例从 0.28 到 0.36，新增量与真实性不可分；不可把弱相对校准变成无真机上线承诺。

### [Rethinking Circuit Completeness in Language Models: AND, OR, and ADDER Gates](https://arxiv.org/abs/2505.10039v1)

[v1 正文](https://arxiv.org/html/2505.10039v1) §2.2–§4.3.1 Table 1、Fig.4：一条 OR 支路受扰时另一条可代偿，单向 noising 可能只选一边或全漏；组合 noising 与 denoising 并对齐边数，分别检验保留子图对输出的 faithfulness 和移除它后性能是否退化的 completeness。GPT2-small 三任务 IOI/GT/句法一致性，在 ACDC/EAP/EdgePruning 比较等规模 circuit 的移除 KL/准确率；Ns+Dn 更常使剩余能力恶化，只证任务/干预约定下找回更多路径。门限/平行边、等边数但非同语义、探针/替换预算都可影响结果，不推出每条真实推理都可恢复为这些门。

### [Towards a Deeper Understanding of Reasoning Capabilities in Large Language Models](https://arxiv.org/abs/2505.10543v1)

[v1 正文](https://arxiv.org/html/2505.10543v1) §4 SmartPlay、Table 1–2：简单 Bandit/RPS 的 agent 并不因更长反思一律变好；更难环境的策略收益也有种子间差异。Table 2 的 Mistral-Nemo-12B 5 次运行中，2-disk Hanoi 无辅助条件 Reflection+Oracle 42% 对 base 2%，难到 3 disks 两者均 0%（随机 2%）；显示合法动作会改变效应，不能只归给语言推理。两项最靠近同模型对照的目的是说明收益不能搬进不同交互合同。不比较不同 horizon/episode 数的人类基准，不从相关图证明复杂计划是性能变化唯一原因。

### [Out-of-distribution generalisation is hard: evidence from ARC-like tasks](https://arxiv.org/abs/2505.09716v1)

[必要 v1 PDF](https://arxiv.org/pdf/2505.09716v1)。exact-v1 PDF Results Fig.3–5 对两种合成网格 Translate/Rotate、三个分布变化距离、MLP/CNN/Transformer 及轴向 pointer 变体；输出评分是整图正确，另检查网络实际从何位置复制像素。合适轴向模型在受测 Translate Distance2 可 100%，另一种数据上的排序不同；即使输出对，隐变量检查仍可拒绝因果主张。有限参数匹配调整了内部 MLP 容量，10 runs 置信区间支持受测任务，不证明所有 ARC 或自然文本模型不能 OOD，也不替代结构干预。

### [Improving the Euclidean Diffusion Generation of Manifold Data by Mitigating Score Function Singularity](https://arxiv.org/abs/2505.09922v1)

[v1 正文](https://arxiv.org/html/2505.09922v1) §2–5 Table 1–2、Fig.1：在嵌入曲面附近低噪声条件，normal 和 tangent score 的尺度不同。Niso-DM 改法向噪声、Tango-DM 只拟合切向；一般曲面后者未必能直接用原 reverse SDE，需要合适 annealing/投影等条件。toy plane 的 MMD 与 mesh 五次运行的 JS 分开，rescaling 是另一影响因素；不能从曲面上的样本直方图推出所有真实高维数据或生成吞吐。切向/法向估计与离散求解成本不能略；仅谈生成机制，不进入学科应用。

### [From Trade-off to Synergy: A Versatile Symbiotic Watermarking Framework for Large Language Models](https://arxiv.org/abs/2505.09924v1)

[v1 正文](https://arxiv.org/html/2505.09924v1) §3–4 Tables 1–2、Fig.4：比较串联、并联、混合和两种单一方案；熵门改变被添加哪种信号，阈值和文本质量的共变是结果条件。C4/OpenGen 与 OPT/GPT-J 的 TPR/TNR、AUC、PPL 与任务质量需保留不同分母。正文一处把 TPR=1 解释为无 false-positive，并不成立：它约束正类漏检，假阳性应看 TNR 或 FPR。同配置有限读数不能签来源归因，不覆盖分布漂移、阈值换档与新模型；不展开规避攻击步骤。

### [CAFE: Retrieval Head-based Coarse-to-Fine Information Seeking to Enhance Multi-Document QA Capability](https://arxiv.org/abs/2505.10063v1)

[v1 正文](https://arxiv.org/html/2505.10063v1) §3–4 Table 1、3：用 prefill attention heads 给候选文档分粗得分，然后对候选证据 span 加 bias，而非把剩下疑似 distractors 全删；因此有召回和注意力分配两道可对照的预算。SQuAD、HotpotQA、MuSiQue、不同输入长度及三种所测 instruct LLM 对照 first stage only；改进随任务而变，不认 head 权重为因果归因证书。需要在独立任务 profile 找头、访问/修改 attention、校准阈值并验 ground truth；不支持所有 attention backend、长程服务加速或无丢事实。

### [SpikeVideoFormer: An Efficient Spike-Driven Video Transformer with Hamming Attention and $\mathcal{O}(T)$ Complexity](https://arxiv.org/abs/2505.10352v1)

[v1 正文](https://arxiv.org/html/2505.10352v1) §3.2–4 Fig.4、Tables 1–2：二值 0/1 脉冲映射到 −1/+1 后，归一化 Hamming 相似度是常数项加内积项；去掉 softmax 后可先累积 KᵀV 与值的和，避免显式全配对矩阵。比较 joint/分层/按 channel factorized，在给定 D 时理论操作量 $\mathcal O(TND^2)$ 随帧数线性，D 维开销仍在，不等任何硬件端时间线性。C=32/64 为 15.1M/55.4M 参数、ImageNet-1K 初始、Kinetics 32 帧 stride2 等实验；同 spike 模型上的 joint/替代注意力不等拿模型代硬件省电。SOP/能耗估算受 firing rate、算子面积与硬件假设，未验所有真实设备，长序列/各下游任务不同分母。

### [NVSPolicy: Adaptive Novel-View Synthesis for Generalizable Language-Conditioned Policy Learning](https://arxiv.org/abs/2505.10359v1)

[v1 正文](https://arxiv.org/html/2505.10359v1) §III–IV Table II–IV：固定视角对照动态选择；CALVIN 归零合成视图、去 feature disentanglement 分别比较。去分责时五项连续成功长度均值 2.93→2.74，说明这个 bundle 的局部效用，不证明 synthetic view 与真实视觉等价，也不认证每个 latent 分别只带语义/几何。真机相对 SPIL 为 5 任务各 10 次且用共享 adaptation 模块；相机、渲染模型、出图退化、训练和推理时费应独立计，不由模拟 SOTA 代控制安全。

### [IN-RIL: Interleaved Reinforcement and Imitation Learning for Policy Fine-Tuning](https://arxiv.org/abs/2505.10442v1)

[v1 正文](https://arxiv.org/html/2505.10442v1) §3–5 Fig.8–9：在若干 RL steps 后加入 demonstration 的 IL 更新，同时按冲突投影，比较仅 RL、朴素交错及两种分离路径。DPPO 的一个 panel 在约 4M/9M 环境交互达到相近水平，反侧是在 Hopper/One-Leg 简单交错可更差；不同 m 使用相同 10M 环境步。梯度计算与 demonstration 处理不是免费，这个试验匹配的是环境 interaction 不是等 CPU/GPU 成本。条件性理论、模拟任务、实际错步率与真机安全各有不同分母。

### [Does Feasibility Matter? Understanding the Impact of Feasibility on Synthetic Training Data](https://arxiv.org/abs/2505.10551v1)

[v1 正文](https://arxiv.org/html/2505.10551v1) §3–4 Table 1 匹配底图和局部背景、颜色、纹理编辑，以同数优化步比较 real-only／合成可行和不可行／混合，合成/真图样本比 5:1，LoRA CLIP ViT-B/16。许多属性两类差值小，但 AirCraft 背景可行图高 1.8 点，颜色、纹理有不一致方向；背景与可行性的收益不能混为一条结论。编辑低级痕迹、LLava 自动过滤、同底图复用和固定有限人口可能混淆；原文一处百分比与计数括注不一致，因此不采统一占比、不把分类局部试验推广成所有 synthetic data 无需过滤。


## 5. 缺口与下一步

- 以下本窗终态保留项不用于正面证据、Books 或无遗漏断言；仅在取得对应原件或明确解除停查时定点重开。具体日期原字段与排除理由见[arXiv 原始记录](../_sources/daily-20250517/ARXIV.md)。
- [LAS exact-v1](https://arxiv.org/abs/2505.09659v1) 需要可核的 arXiv 历史日公告或对外开放原正文证据：日程的最早界在 BJT 05-15、DataCite 最晚界在 BJT 05-16；[作者代码仓](https://github.com/lc783/LAS) 虽于 5 月 14 日创建，但[按上界查仓历史](https://api.github.com/repos/lc783/LAS/commits?until=2025-05-16T16%3A00%3A00Z&per_page=4)没有可见提交，不能用创建日作公开正文日期。当前日期仍未确认，不列为本窗候选也不计零命中，不进入 Books。
- [Large Language Models Are More Persuasive Than Incentivized Human Persuaders](https://arxiv.org/abs/2505.09662v1) 及 [System Prompt Optimization with Meta-Learning](https://arxiv.org/abs/2505.09666v1)：恰有同类跨 05-15/16 的 arXiv 上下界；前者[作者出版页](https://www.benmtappin.com/publication/llms-vs-humans-w-philipp/)仅写 May 2025，后者[作者仓库](https://github.com/Dozi01/MetaSPO)及 paper 提交索引不证明原正文公开日期。缺可验证的 arXiv 历史日公告或带明确发布日期的原正文；不作为本日证据/Books，不用第三方索引补实际时刻。只在取得该原始日期依据时重开对应条目。
- 用户停止的腾讯混元（含替代入口）及指定 Google OpenReview 原件没有访问或恢复，不计零命中，也不用于覆盖或证据推断。精确重开条件：用户明确授权对应来源或原件。
- SpikeVideoFormer 的会议 forum 开放日期未恢复；不从会议索引或 PDF 上的会议名推断日期。若得到同族、同机制且更早公开的具名原件，仅重开该家族归属；本日采用的 arXiv v1 原文和公告界不依赖论坛日期。
- Google Research、Meta、Z.ai、Seed、ERNIE、MiniMax 的部分机构历史目录没有可核的本窗日期切片；[原始记录](../_sources/daily-20250517/OFFICIAL.md) 区分首要入口可见范围。保留限制，不把「当前归档最旧条目较晚」认作当日无材料；只有带日期的官方条目、API 分页或历史版本能闭合对应缺口。

## 6. 复核

复核者：`/root/audit_20250517`（独立日级及 Books 写后）；`/root`（分批准入校准）

结论：通过

复核 37 个候选的证据和处置，复算 36 篇 arXiv v1 的公告区间，并核同日 Codex 公告和卡片。定点读原始证据 20 项，含全部深入项；核验三个官方撤回及三个跨日保留项，抽检五项其他排除，并对照 MLSys 已有同族稿。明确 OpenReview 只定点查 SpikeVideoFormer，纠正 ParScale 等权模型中残差不相关与独立的区别。独立回读 Ch7、Ch66 的实际段及上下文，并检查 Ch24、Ch36、Ch48、Ch84 已有覆盖。未重新遍历宽目录、停查来源或无关附件。V3 及限定文件空白检查通过。
