# Daily Research — 2026-09-26

**规范：** V3
**窗口：** 2026-09-25T09:00:00+08:00 ～ 2026-09-26T09:00:00+08:00
**窗口说明：** 按用户 2026-11-21 的授权，只补已存在日报的遗漏；保留原滚动窗、原候选与有效证据。补窗用前一北京时间自然日，不移动已处理事件的归属。
**补充窗口：** 2026-09-25 ～ 2026-09-25

**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T23:57:37+08:00

## 1. 结论

原窗的 Proaction、Nine Loops 两条机构事件按原判断分别为客户场景与暂缓的科学应用，没有原候选、评分对象或 Books 写入。原报告及原通过记录逐字保存在[补查前备份](../_sources/daily-20260926/baseline-before-supplement-20261121.md)。

补窗处理 44 个唯一家族：40 个新增家族、4 个重要修订家族（不重复评分），已逐项做到表中审阅或关闭深度。Qwen Code 的正式版＋预发布只算一家族；相邻日报对同一 arXiv 公告的既有审阅不重复入选。原始宽清单、Cross、旧修订、客户案例和撤回稿不作为入选数量。没有默认按机构或版本收录。

两条值得保留的设计变化已落到 Books：时变关系既是随机状态、也是下一步消息传播的依赖，见 Ch25；缓存命中与客户端仍重发对话历史不是同一层，长会话才可能摊销持久服务端状态开销，见 Ch51。其余为已有覆盖或有条件的技术证据，不新增章节。独立日级与写后复核通过；未运行实验或代码，不作生产性能或安全保证。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index](https://openai.com/research/index/) 原有序研究停点 09-23；[News RSS](https://openai.com/news/rss.xml) 1,421 项仅补窗两条 | 已检查 | Wayfair 08:00、Lowe’s 15:00+08 均为业务案例；Proaction 保原窗 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 对读邻近期 Project Swap 和 Nine Loops 的官方 publishedOn／核心内容 | 已检查 | Project Swap 02:37+08 按项目贡献排除；Nine Loops 原窗不搬移 |
| SRC-GOOGLE-AI | [DeepMind RSS](https://deepmind.google/blog/rss.xml)、[Research Blog RSS](https://research.google/blog/rss/) 各读 100 项日级字段；精读两篇命中 | 受阻 | Blog 已恢复；[Publications](https://research.google/pubs/) 年份目录仍非可靠日级序列 |
| SRC-META-AI | 原 [Research](https://ai.meta.com/research/)、Blog、Publications 失败范围保留 | 受阻 | 需要补窗具名、可信官方日级清单或原文，不以空响应断零 |
| SRC-QWEN | 原 Research 静态60/动态40停点，增核官方 GitHub 两个 exact tags 和 npm | 已检查 | 只读实际变更；npm 时间非首发，普通 commit 不入池 |
| SRC-DEEPSEEK | [News](https://www.deepseek.com/news/) 原最新09-10，十项可见研究索引最新06-24 | 受阻 | “全部”及 API Docs News 未恢复，不能外推全组织 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog) 原26条最新2025-11-07、选定新仓/releases 条目，npm 日期映射 | 已检查 | 没有补窗 npm 关联系列新版本；未枚所有分支与普通提交 |
| SRC-TENCENT-HUNYUAN | 原窗结果仅保留；本补窗依用户要求停止访问动态 Research | 受阻 | 未复访或走替代入口；需用户允许后由具名官方原件定点恢复 |
| SRC-ZAI | 原 Research 可见有序15条停点08-26及选定 Notes/ZCode release | 已检查 | 只复用窗前有序段，不宣称全年全扫 |
| SRC-BYTEDANCE-SEED | 原 US 论文首批18/242、Blog15/95，实际 PublishDate 最大08-18/08-05 | 已检查 | 停在首批窗前段；未用更新时间代发布时间 |
| SRC-BAIDU-ERNIE | 文心 Blog 第1页原05-09至2025-11-21、选定 ERNIE 发布 | 已检查 | 以对应窗前实际停点收束，不扫描普通提交 |
| SRC-XIAOMI-MIMO | 原 Paper8/Blog14官方日期恢复、选定 MiMo-Code发布，最新可核09-22 | 已检查 | 材料科学案例按当前范围排除，不用空壳卡片判零 |
| SRC-MINIMAX | 原英/中 Blog 12/13条，最新08-13；Agent技术目录一条05-13，选定发布在窗前 | 已检查 | 只核官方定点有序入口 |
| SRC-ARXIV | [当日 Catchup](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-25) 十二分类实际 New/Cross/Replacement，主题有界缩池；核少数已命中 Cross 的主类 | 已检查 | 目录非候选池；重要修订/撤回仅处理具体影响与原家族，不宣称全网首次公开覆盖 |

[补查证据](../_sources/daily-20260926/SUPPLEMENT_20261121.md)保存时间转换、各源停止范围、短名单去重、代表性排除、修订/撤回。原机构日志、原 arXiv 判断及原复核见[补查前备份](../_sources/daily-20260926/baseline-before-supplement-20261121.md)。补窗 09-25 常规公告是原滚动窗起点前同一批，见[官方时程](https://info.arxiv.org/help/availability.html)；只补本日尚未处理的家族/重要事件。不扫每周或 Live 队列。

## 3. 候选与判断

原窗无候选。下表是补窗唯一家族清单，三项依次为 Design Delta、System Reach、Durability；先准入后评分。重要修订保原分，新增证据只限该精确版本。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Training Object Permanence in World Models](https://arxiv.org/html/2609.28654v1) | 2026-09-25 | 不是只测画面连贯：固定任务逻辑改变视角等表面条件，检查遮挡后物体延续。 2+1+2=5 | 标准完成 | 仅报告：受限物理能力训练与比较口径 |
| [Beyond Static Graph World Models](https://arxiv.org/html/2609.28670v1) | 2026-09-25 | 将可变拓扑作为下一步消息传递使用的随机状态，并检验拓扑与属性的联合分布。 2+1+3=6 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#单次合理-rollout-之后评估条件分布是否对齐) |
| [HelloWorld: Towards Practical Applications of Generative Driving World Models](https://arxiv.org/html/2609.28931v1) | 2026-09-25 | 用因果观察生成组合 ego pose、地图/框和自生成历史，七相机与条件 LiDAR 的证据需分开。 2+2+2=6 | 标准完成 | 已有覆盖：MULTIMODAL-WORLD-MODELS [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#可控视频世界与可执行环境模型必须保持边界) |
| [AquaMend](https://arxiv.org/html/2609.28973v1) | 2026-09-25 | 把再探测、物理回退与有依据续行放在同一预期损失比较，而非一律重启。 2+1+2=5 | 标准完成 | 仅报告：合成恢复任务中有条件的反证 |
| [Representation World Model](https://arxiv.org/pdf/2609.29171v1) | 2026-09-25 | 局部逆动力学配合端点构造 latent 路径，测试能否把搜索成本移到训练几何。 2+2+2=6 | 标准完成 | 仅报告：路径构造的实验替代分支 |
| [Visual Representation and History Modeling for Navigation World Models](https://arxiv.org/html/2609.29555v1) | 2026-09-25 | 固定动力学对比冻结 codec；把历史读取与目标片段互作解耦以复用候选查询。 2+2+2=6 | 标准完成 | 仅报告：导航共享历史的局部系统证据 |
| [Do World Models Make Better Robots?](https://arxiv.org/html/2609.29669v1) | 2026-09-25 | 按闭环是否真的消费预测核查基准，而非用开放环画质推断机器人更强。 2+1+2=5 | 标准完成 | 已有覆盖：MULTIMODAL-WORLD-MODELS [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#world-model-评测要分离三种结论) |
| [Aim Short to Reach Far](https://arxiv.org/html/2609.30036v1) | 2026-09-25 | 固定预测器和动作选择，改变目标说明短视域失败可能是 cost 而非模型。 2+2+2=6 | 标准完成 | 已有覆盖：MULTIMODAL-WORLD-MODELS [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#latent-geometry-不等于-planning-cost) |
| [HeteroReason](https://arxiv.org/html/2609.28717v1) | 2026-09-25 | 把轻草稿放 FPGA、PRM/修正放 GPU，以回溯和按步预推减轻严格前向轨迹风险。 2+2+2=6 | 标准完成 | 仅报告：量测／仿真混合的异构路径 |
| [Paging the Experts](https://arxiv.org/html/2609.29032v1) | 2026-09-25 | 专家权重闪存分页时，容量崖由访问序列和淘汰共同决定；要区分同 runtime 透明性与跨 runtime 等价。 2+2+2=6 | 标准完成 | 仅报告：钉住手机工作负载的容量与一致性 |
| [HBF-Sim](https://arxiv.org/html/2609.29246v1) | 2026-09-25 | 把固定到达率 replay 改为 GPU stall 与 NAND 页服务相互反馈的仿真。 2+2+2=6 | 标准完成 | 仅报告：GPU/NAND 联合仿真的设计约束，不作实机结论 |
| [FlashLoop](https://arxiv.org/html/2609.29812v1) | 2026-09-25 | 权重共享不等 KV 共享；用动态稀疏更新、列筛选及跨轮低比特残差利用变化量。 2+2+2=6 | 标准完成 | 仅报告：循环模型近似推理的受限替代方案 |
| [MILO: Efficient Many-shot In-Context Learning with Block-wise Low-rank Compression](https://arxiv.org/html/2609.29913v1) | 2026-09-25 | 把多示例 KV 分块按信息密度分 rank，而不是给每块同等预算。 2+1+2=5 | 标准完成 | 仅报告：多示例 CPU offload 的预算特例 |
| [KernelOPT](https://arxiv.org/html/2609.30059v1) | 2026-09-25 | 保持 vendor dispatch，只找生成子核收益，并从单核验证升到重拼整模型的数值及性能 gate。 2+2+2=6 | 标准完成 | 已有覆盖：INFER-TENSORRT-LLM [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [TRACK: Accelerating Video Diffusion via Training-Free Trajectory Routing](https://arxiv.org/html/2609.30096v1) | 2026-09-25 | 在同一大模型轨迹上标出低分歧步骤，部署每步只用一个 denoiser。 2+2+2=6 | 标准完成 | 仅报告：给定互容 denoiser 的离线校准 |
| [Reward-Tilted On-Policy Distillation for Acoustic Grounding](https://arxiv.org/html/2609.28778v1) | 2026-09-25 | 同一 student roll-out 下用有/无音频教师差重塑信号，区分语言猜测与声学监督。 2+1+2=5 | 标准完成 | 仅报告：声学教师条件对照的局部实证 |
| [Uncertainty-Gated Exploration Noise in Online Flow-Matching VLA RL](https://arxiv.org/html/2609.28838v1) | 2026-09-25 | 不要以汇总成功率掩盖在线更新让原有任务消失；比较探索方差如何分配。 2+1+2=5 | 标准完成 | 仅报告：有限 online RL 下的逐任务保留 |
| [Direction–Scale Decomposition in VLA Action Representation](https://arxiv.org/html/2609.28865v1) | 2026-09-25 | 方向/幅值分开后复用不同速度或规范的数据，但近零幅方向不应进损失。 2+1+2=5 | 标准完成 | 仅报告：离散姿态 token 的特定坐标设计对照 |
| [GRAFT: Estimating Step-Level Advantages via Trajectory Graphs](https://arxiv.org/html/2609.28963v1) | 2026-09-25 | 把全轨迹标量搬到状态图上，以局部 Bellman 差计算边级信号。 2+1+2=5 | 标准完成 | 仅报告：所测 rollout 图的 credit 估计 |
| [SLCA-GRPO](https://arxiv.org/html/2609.29050v1) | 2026-09-25 | 工具结构 token 与自然语言总结分发各自的信用，避免两段共用单一组优势。 2+1+2=5 | 标准完成 | 仅报告：可分工具段/总结段奖励时的局部路径 |
| [ELF-REG: Scaling Continuous Diffusion Language Models to Reasoning Tasks](https://arxiv.org/html/2609.29102v1) | 2026-09-25 | 把 AR 表示对齐引到连续去噪器，并测试不走完整 flow 时能否解码。 2+1+2=5 | 标准完成 | 仅报告：连续扩散不经中途 token 化的任务级证据 |
| [Baseline Shape Decides the Verdict](https://arxiv.org/html/2609.29397v1) | 2026-09-25 | 参数量匹配仍可能由宽深和训练预算决定基线；路由获益须比较不路由的同容量 SSM。 3+1+2=6 | 深入完成 | 仅报告：纠正微型 ternary 归因，不推广大模型选型 |
| [CataOPD](https://arxiv.org/html/2609.29518v1) | 2026-09-25 | 全失败组先自采，再用导师只提示恢复，监督的是学生生成并通过验证的轨迹。 2+2+2=6 | 标准完成 | 仅报告：有可验证成功、困难组重采样的数学训练切片 |
| [AV-GRPO](https://arxiv.org/html/2609.29816v1) | 2026-09-25 | 冻结一塔并锁轨迹时另一塔可分配更可比较的模态奖励，避免同步评价难度一起漂。 2+2+2=6 | 标准完成 | 仅报告：双塔联合生成的局部可拆分信用 |
| [Don’t Read the Log: Execution Traces Contaminate Verifiers in Video-Generation Agents](https://arxiv.org/html/2609.28564v1) | 2026-09-25 | 固定视频仅改变给裁判的信息时，测到的是裁判对过程陈述的依赖，不是画面进步。 2+2+2=6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [The Fellowship of the Query](https://arxiv.org/html/2609.28653v1) | 2026-09-25 | 下一检索动作准确率和端到端答案收益应通过固定另一角色分开判断。 2+1+2=5 | 标准完成 | 已有覆盖：AGENT-RAG [Ch76](../../../../books/part-07-agent/76-rag.md) |
| [Progressive Skill Discovery as Access Control](https://arxiv.org/html/2609.28693v1) | 2026-09-25 | 可发现角色的不确定步骤与工具层的确定授权不是同一个失败分母。 2+2+2=6 | 深入完成 | 已有覆盖：AGENT-PLATFORM [Ch84](../../../../books/part-07-agent/84-agent-platform.md#快速演进的-skill--tool-layer-不能拥有-primitive-effect-authority) |
| [MeshHeal](https://arxiv.org/html/2609.29015v1) | 2026-09-25 | 不响应和坏结果不是同一种失效；即时复核与跨任务降级判定使用不同时间尺度。 2+2+2=6 | 标准完成 | 仅报告：受控能力下降下的本次产出/未来路由分责 |
| [Policy as Code: A Coroutine-Bridge Harness](https://arxiv.org/html/2609.29251v1) | 2026-09-25 | 与评测器交换工具结果时保协程继续态，将模型调用时钟与工具往返分离。 2+2+2=6 | 标准完成 | 已有覆盖：AGENT-WORKFLOW [Ch81](../../../../books/part-07-agent/81-workflow.md#deterministic-spine-agentic-nodes) |
| [IterSynth](https://arxiv.org/html/2609.29444v1) | 2026-09-25 | 让 planner 和 synthesizer 各自消费同一持久摘要，区分二者的训练优势。 2+1+2=5 | 标准完成 | 仅报告：可变摘要与角色 credit 的深度搜索路径 |
| [Free the Language Model From the Vision Encoder](https://arxiv.org/html/2609.29601v1) | 2026-09-25 | 把可审计几何先编译成结构化文本，测试小 reader 能否不接像素完成确定性问答。 2+2+2=6 | 标准完成 | 仅报告：有检测覆盖的语义序列化接口 |
| [SmallReason-ColBERT](https://arxiv.org/html/2609.29652v1) | 2026-09-25 | 查询 token importance head 的训练分母和评测分母需要独立设计。 2+1+2=5 | 标准完成 | 仅报告：32M reasoning 检索器的目标/分布约束 |
| [EvLink](https://arxiv.org/html/2609.29695v1) | 2026-09-25 | 邻接相似不等支持推断；保留可读 passage 单元，给边带可追溯来源。 2+2+2=6 | 标准完成 | 仅报告：source-grounded 图边的受控 QA 证据 |
| [C3M: Cross-Session Multimodal Memory Maintenance](https://arxiv.org/html/2609.29735v1) | 2026-09-25 | 活跃指针预算与原始多模态证据预算分开，近似项不应自动合并。 2+2+2=6 | 标准完成 | 已有覆盖：AGENT-MEMORY [Ch77](../../../../books/part-07-agent/77-memory.md) |
| [Qwen-Planner-Agent](https://arxiv.org/html/2609.29892v1) | 2026-09-25 | 用受验行动反馈串数据、训练和 runtime，模型无 harness 对照与同模型加 harness 对照分开。 2+2+2=6 | 标准完成 | 已有覆盖：AGENT-PLATFORM [Ch84](../../../../books/part-07-agent/84-agent-platform.md#model-与-data-generating-harness-是共同演进的配对-artifact) |
| [Return or Revise?](https://arxiv.org/html/2609.30087v1) | 2026-09-25 | 可修复性是给定修改操作的增量，不是草稿正确率，也不能忽视第三个选项直接 RAG。 2+1+3=6 | 标准完成 | 仅报告：受限短 QA 的反证，避免把修订分数当下游效用 |
| [Screen Before You Serve](https://arxiv.org/html/2609.30137v1) | 2026-09-25 | 模拟用于候选筛选，生产指标用另立实验验收。 2+2+2=6 | 标准完成 | 已有覆盖：AGENT-WORKFLOW [Ch81](../../../../books/part-07-agent/81-workflow.md#offline-world-是可验证的数据工厂不是-live-workflow-的替身) |
| [Transformers as Cross-Task Learners](https://arxiv.org/html/2609.29060v1) | 2026-09-25 | 区分元训练任务覆盖与 prompt 新样本量，给非参数共享任务结构下的两类约束。 2+1+3=6 | 标准完成 | 仅报告：条件性的 ICL 理论，不把存在性构造当作拟合机制 |
| [Gemini 3.8 Live with Live Avatar](https://deepmind.google/blog/introducing-gemini-38-live-with-live-avatar/) | 2026-09-25 | 同一实时对话新增可选音视频输出路径，异步工具不必阻塞交互；不当作新架构。 1+2+1=4 | 已关闭 | 仅报告：新增视频输出与所披露接口上限是版本事实 |
| [Qwen Code v0.24.5 与同日 nightly](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.5) | 2026-09-25 | worker 证明通过才可采用；原始执行不确定时只接收原运行时终态证据，不盲重发。 2+2+2=6 | 深入完成 | 已有覆盖：AGENT-TOOL-CALLING [Ch78](../../../../books/part-07-agent/78-tool-calling.md)，同时关联 Ch84 的运行身份与恢复原则 |
| [A JoLT for the KV Cache v4](https://arxiv.org/html/2607.12550v4) | 2026-09-25 | 重要修订：融合解码的实测容量收益与高延迟反证。 不重复评分 | 深入完成 | 已有覆盖：INFER-KV-CACHE [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [ContactWorld v3](https://arxiv.org/html/2606.13877v3) | 2026-09-25 | 重要修订：新增长度受限的同触觉硬件表示对照，不再只依赖原单阀门实机。 不重复评分 | 深入完成 | 已有覆盖：MULTIMODAL-WORLD-MODELS [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#视觉不可观测的接触状态需要独立-sensor-provenance) |
| [Omni-Flow v2](https://arxiv.org/html/2606.31093v2) | 2026-09-25 | 重要修订：原设计稿新增可比较的单轮与 50 轮多模态服务定量证据。 不重复评分 | 深入完成 | 整合：INFER-SGLANG [Ch51](../../../../books/part-05-inference-system/51-sglang.md) |
| [ADJUST v3](https://arxiv.org/html/2509.22738v3) | 2026-09-25 | 重要修订：近似联合采样新增单卡吞吐对照，不重讲原采样器。 不重复评分 | 深入完成 | 仅报告：修订新增特定模型与采样预算对照 |

## 4. 证据与知识整合

以下两项保留原窗处置，不属于补窗计数：

[Proaction](https://openai.com/index/proaction/)的官方RSS时间为 `Fri, 25 Sep 2026 19:00:00 GMT`，即北京时间09/26 03:00。正文“Customizing demos”“Saving engineering hours”等描述已有模型与插件的业务使用，收益属于客户估算，没有提供可迁移的训练、推理或状态控制新机制，前分母关闭，不把销量/节省时间写入书稿。

[Yes, Claude can do Nine Loops](https://www.anthropic.com/research/yes-claude-can-do-nine-loops)的官方Research元数据 `publishedOn=2026-09-25T16:58:00.000Z` 对应北京时间09/26 00:58。文章核心为既知散射振幅方法的科学计算、脚本与物理学家核验；未披露可改变通用Agent正确性合同的独立设计增量。依当前范围关闭，不把一次任务成功外推为可靠性保证。原文实际读取及日期字段见机构A §4。

原机构记录：[机构 A](../_sources/daily-20260927/institution-a.md)、[机构 B](../_sources/daily-20260927/institution-b.md)、[arXiv 原窗核查](../_sources/daily-20260926/arxiv-window-check.md)。备份为原 README 的逐字副本，内部相对路径以原 README 所在目录为基准。

以下为补窗证据；定位到直接支持结论的原文版本与相关方法、对照及局限，不默认遍历无关附件。

### [Training Object Permanence in World Models](https://arxiv.org/html/2609.28654v1)

v1 §3–5，150 类任务生成训练数据，300 个评测问题；14 模型分续写、参考生成、编辑，361 次成对判断以评分者聚类 bootstrap。不把跨接口 Elo 排名当原理掌握；16B PWM-WROP 在续写组领先但对照没有单独隔离数据、训练 recipe， 不能授予内部持久状态或闭环动力学。Ch25 已解释可见连续与不可见状态的差别，数据/界面分组留日报。

### [Beyond Static Graph World Models](https://arxiv.org/html/2609.28670v1)

v1 §4–7、Fig. 2–3：GDM 对比确定性 Vanilla/EA-GWM、随机全对传播 G-RSSM；四类合成环境，50 节点、2–5 步的开放环分布比较以及递归邻接消融。固定、对齐的有限节点集下，MMD 联合核保分布区分性，另加分项距离以定位误差。独立采边无法表示额外边间联合依赖，预测边两两计分与采样成对计算昂贵；有限样本 GDD 小不证明分布相同，CF 长 rollout 部分点与基线接近或反退。Ch25 只承接联合变化的设计与验收，不声称真实环境或规划益处。

### [HelloWorld: Towards Practical Applications of Generative Driving World Models](https://arxiv.org/html/2609.28931v1)

v1 §§4.2–4.7、5.3–5.5、7：分开的 pose 与控制塔支持共同／单独条件；同前缀另姿态检验可控性，LiDAR 对照共用评分可见区但基线路径输入相机数不匹配。块因果主干不约束控制塔都因果；规定 ego 轨迹不等在线可控交通、低层动力学或政策反馈。Ch25 实际已区分可控观察生成与可执行环境、闭环控制及 causal access，不重写七相机产品表。

### [AquaMend](https://arxiv.org/html/2609.28973v1)

v1 §§3–4、Table 6：独立、可分离且探针能完全消除疑问才有逐 belief 的阈值最优，一般分支是一阶近视。32 配对模拟场景固定动作原语、安全约束与成本，恢复 28/32；较全重启损失低，调整多重比较后未确定胜决策论 troubleshooting；筛选整体省时但后段变慢。无真实域或全局最优结论。

### [Representation World Model](https://arxiv.org/pdf/2609.29171v1)

精确 PDF v1 §§3–5、Table 1–2：对照包含同 INTACT 协议和 goal-conditioned IDM；从端点构造中间表示、解码动作而非模拟前向候选。模拟四任务与 LIBERO-Goal 受测，相同构造外部发布结果不是配对组；重规划仍用真实回读，物体操作较大外部模型并非同训练预算，未证明任意几何路径可达/成本必降。

### [Visual Representation and History Modeling for Navigation World Models](https://arxiv.org/html/2609.29555v1)

v1 §§III–V、Table II/XI、系统消融：Global-Softmax、Cached-Linear 与分帧递归 GDN 各适合不同查询/画质条件，RECON/SACSoN/SCAND 中重建、直接预测、滚动的最优表示不同；图像端改善未稳定传给轨迹预测。共历史时的局部时间/内存对照不等真机多请求或规划收益；不能用一个表示排名或单位前向成本决定全链。

### [Do World Models Make Better Robots?](https://arxiv.org/html/2609.29669v1)

v1 §§2/4–6：160 项核实目录内，138 项模型无关，按同基准明确两分支的操作定义 11 项；作者仅列 4 项从预测走到执行。登记范围和规则会影响计数；没有汇总统一效果量或比较某些模型孰强。Ch25 已要求区分预测、闭环成功及预测增加的边际价值；统计仅为受限旁证。

### [Aim Short to Reach Far](https://arxiv.org/html/2609.30036v1)

v1 §2/4、Table 1–2：即使精确短步动力学，最优执行也可能先远离最终目标；冻结 LeWM、四环境中对比 CEM、回放动作排序、最终目标加搜索与检索中间目标。学习目标有较低预测误差却未稳定带来最高终局成功。Ch25 已通过冻结预测器的 cost 对照、局部短路与真实可达性分责承载该结论；不把受限的经验轨迹检索写为普遍最优。

### [HeteroReason](https://arxiv.org/html/2609.28717v1)

v1 §III–VI、VIII，Table III/Fig.8–10：Qwen2.5-Math 0.5B 草稿、7B PRM、7B/1.5B 目标；区分三 GPU BF16 算法对照与 U280/V80 混合仿真/实测，强对照也启用预推调度。回溯会作废计算，收益随目标能力、通信和闲置改变；作者明确没有完整一体化 E2E 实机。不能当 production 或等分布 speculative decoding。

### [Paging the Experts](https://arxiv.org/html/2609.29032v1)

v1 §§3–6：量化 Qwen3.6-35B-A3B 的 Swift/MLX 手机存储路径，五条 128-token 固定路由，512 MiB LRU 无需求命中而同容量随机有命中，576 MiB LRU 又变；固定轨迹不是端到端模型比较。Mac 同 runtime 复核 token 保持，五条 Python/phone 全序列均不同；保留热停机、缺匹配的小常驻模型对照及单次整机功耗估计，非部署推荐。

### [HBF-Sim](https://arxiv.org/html/2609.29246v1)

v1 §§4–7：cache-line 聚合至页、MSHR 与通道布置建模；采用 Accel-Sim 控制时序并对 MQSim 页服务交叉检查，含 Qwen3 decode trace 及定制放置、读写隔离。默认 15/200/2000µs 为模型参数；ECC、retry、热、真实硬件校准不在内。实际 HBF 吞吐与 SLO 不能由仿真数值签发。

### [FlashLoop](https://arxiv.org/html/2609.29812v1)

v1 §§3–5，Table 1/3 与 §5.4 单 A100-SXM4-40GB：比较按轮压缩 H2O、简单最后轮 KV 复用、子机制消融；基础模型比思考版稳定。prefill CUDA event 暖机后中位、decode 后 16 token 平均不是在线 P99。保注意力阈值/重建成本与任务退步风险，作者基本保持准确率不等精确或位相同。

### [MILO: Efficient Many-shot In-Context Learning with Block-wise Low-rank Compression](https://arxiv.org/html/2609.29913v1)

v1 §4–5、Table 1/Fig.4：Qwen2.5、相同 rank 预算的低秩对照和分类/推理任务；CPU 预编码块按请求搬运回 GPU，融合 Triton 取块/重建与压缩都影响吞吐。只在披露的多示例和搬运瓶颈有效，不把局部 1.8× 当全驻留、多租户或生成态持续可得。

### [KernelOPT](https://arxiv.org/html/2609.30059v1)

v1 §4.4/§5–6、Table 1：250 KernelBench、所测 H200；静态/多 seed/整模型 FP64 fallback/性能验证，保原 Inductor 基线。分 L1–L3 报告，整模型 L3 仅约 1.07× 几何均值，很多 fallback 由于库占主导；不由快子核推出全图收益。Ch49 现有 kernel 优化、图级重验和原路径回退承载原则；本次仅举受限证据。

### [TRACK: Accelerating Video Diffusion via Training-Free Trajectory Routing](https://arxiv.org/html/2609.30096v1)

v1 §§3–4：固定 latent/step/conditioning/guidance 做离线大小模型比较；对照等预算 First/Last/Uniform-K 与校准策略，四种视频族中保持各自 scheduler/步数，质量和基于多 seed 的多样性另测。在线混合轨迹不再严格等于离线参考，兼容 checkpoint、双权重成本与分布漂移限制推广。

### [Reward-Tilted On-Policy Distillation for Acoustic Grounding](https://arxiv.org/html/2609.28778v1)

v1 §§3–4、Tables 2–4：两个小学生、MMAU/MMAR/ADQA-clean，保音频不重叠；vanilla OPD、teacher response、无音频和不同音频参考、仅锐化对照。静音/更换录音 drop 支持更依赖音频，不证明每类真实因果听觉或换分布依然更准；多教师前向计费。

### [Uncertainty-Gated Exploration Noise in Online Flow-Matching VLA RL](https://arxiv.org/html/2609.28838v1)

v1 §§3–8，450M SmolVLA / PPO / LIBERO-10，固定、学习和不确定性控制噪声，仅变探索策略，多 seed；控制器在观察到的预算中缓解逐任务崩坏，三种均未超各自 BC 起点。bf16 无 FP32 主副本、有限步数和较少 seed；非全部方差控制原因已辨识，不能推广为总成功提升。

### [Direction–Scale Decomposition in VLA Action Representation](https://arxiv.org/html/2609.28865v1)

v1 §V–VII：平移方向与幅值、旋转轴与角，保留夹爪；BIN 与 BEAST 的受控实现，LIBERO、SimplerEnv 五 OXE 数据与实机四任务每方法每任务 30 次。任务和 pretraining 不统一提高；不把尺度不变视为力矩、本体动力学或跨机器人安全。

### [GRAFT: Estimating Step-Level Advantages via Trajectory Graphs](https://arxiv.org/html/2609.28963v1)

v1 §§3–4、Tab. 1–3：合并状态共享样本、Graph GAE 缓和估计偏差，测试 ALFWorld/WebShop/SearchQA，GRPO/GiGPO/GraphGPO 对照；正则和归一化也显著影响成绩。有限经验图的样本平均不能恢复所有未见动作和真实 MDP 的状态等价；额外建图、值迭代与近似误差须承担。

### [SLCA-GRPO](https://arxiv.org/html/2609.29050v1)

v1 §§3–4、Table 2：同日志结构和奖励定义比较统一 vs 锁段 estimator，Qwen2.5-7B 为主另两种骨架，Toucan/BFCL/τ²；模块同时改变归一和优势路由，不能从联合消融拆出各自贡献。模拟工具与分段奖励的构造成本、异常段或含混副作用需单验。

### [ELF-REG: Scaling Continuous Diffusion Language Models to Reasoning Tasks](https://arxiv.org/html/2609.29102v1)

v1 §§2–4、Table 1–4：REPA 对照、REPA+REG 及 inference 去 REG 仍保多数提升，与 per-task 小尺度 dLM 比数学和代码多个 NFE。不同规模 AR/大 dLM 数据预算不匹配；NFE、pass@1 与 pass@10 不可互换，早停不保证全任务或端到端壁钟收益。

### [Baseline Shape Decides the Verdict](https://arxiv.org/html/2609.29397v1)

v1 §§4–7、Tables 1/3/5：复核开放配置，60K byte LM 在 16M/130M bytes 预算下各组多 seed；短预算调强基线后原 22% 差距消失，长预算 routed 仍胜受测 Transformer 但 plain gated SSM 更好。位置嵌入保持高精度占比不同、第二阶段 LR 搜索不匹配、944K 反转没重跑，不授大模型量化优胜或纯精度因果。

### [CataOPD](https://arxiv.org/html/2609.29518v1)

v1 §§4–5、Table 1–2、Fig.7，三个小 Qwen、8×H100 80GB，比较 GRPO、提示与目标监督路径；移除自救的下降最广，指导、gap 加权也改变指标。额外搜索/导师/验证成本与可验题域共同构成收益，不等同纯蒸馏或任意任务的基本能力扩展。

### [AV-GRPO](https://arxiv.org/html/2609.29816v1)

v1 §§2–3、Tables 1–2：5DAV 难度因子、LTX-2.3 与 GDPO，JavisBench/VABench，LoRA 与全量微调分列、组件消融。冻结路径也需 rollout 和评价器；两塔原生交互或跨分布同步的泛化未验证，不能把分开训练写作全系统更低净成本。

### [Don’t Read the Log: Execution Traces Contaminate Verifiers in Video-Generation Agents](https://arxiv.org/html/2609.28564v1)

v1 §3–5，109 段人标二事件样本；既验同帧受控输入与多模型差异，也验被裁判分数抬高不意味着人标最终产物进步。只采用独立产物验收这一防御原则，未复现或展开诱导方法；小样本、模型族和特设流程不推出生产发生率。Ch66 已分过程凭据与独立结果验收。

### [The Fellowship of the Query](https://arxiv.org/html/2609.28653v1)

v1 §§2–4，Granite 4.1 3B、13,194 训练动作、1,646 held-out，七类并有 TF-IDF/zero-shot 对照；149 端到端轨迹交换 controller/generator，记录证据行为变好，controller-only 答案增益不显著，通用 MMLU 等会下滑。Ch76 已把 evidence、reader、最终答案和固定预算拆验，不能用 teacher action F1 代替最终准确率。

### [Progressive Skill Discovery as Access Control](https://arxiv.org/html/2609.28693v1)

v1 §§3–6：flat、delegated 与 mock role-server 比较，六模型、13 场景，前十每单元十次、制度组五次；先过角色学习才得到受限工具能力。证据只是模拟治理，模型未到 router 不能算未经授权执行或证明安全；实际权限还须在业务 primitive 层。Ch84 已区分 discovery、身份和真实 effect authority。

### [MeshHeal](https://arxiv.org/html/2609.29015v1)

v1 §3–5：快速评审/修正和慢速按任务能力切片检测，允许回归探针；BBH/MATH/MMLU-Pro、能力绑定具体模型、比较 Symphony 等及人工退化/恢复。任务 mix、合谋或共同偏差、评审 token/串行候选不是生产 SLA；报告不外推普遍分布式容错。

### [Policy as Code: A Coroutine-Bridge Harness](https://arxiv.org/html/2609.29251v1)

v1 方法/评测/限制：CAR-bench 公共场景中位两次模型调用对七 turn，hidden Pass³ 60%；静态规则由工具执行层持有、程序可继续回到相同执行位点。专用基准和快速 gpt-oss-120b 服务、提示缓存与 pipeline 同变，非与完整强控制同预算。Ch81 已有状态机分离确定流程与模型决策、原位恢复条件；不按 leaderboard 推生产可靠性。

### [IterSynth](https://arxiv.org/html/2609.29444v1)

v1 §§3–4，Qwen3-8B 先 SFT 再 RDPO，五个长任务；预存检索训练与在线检索评测条件不同，联合报告角色解耦、摘要更新及 turn rubric。强模型 zero-shot 对照只支持功能可移植的线索；摘要丢关键证据、训练数据偏差和串行成本未一般解决。

### [Free the Language Model From the Vision Encoder](https://arxiv.org/html/2609.29601v1)

v1 §VII、VIII：1328 个时间分开但非序列分开的留出样本，冻结已作域内训练的检测器；同级未微调 VLM 劣势在同等任务监督下不再明确，0.5B reader 反退，GT 支持 oracle 揭示感知上限。不宣称总算量更低或可替代全图感知，字段覆盖不足仍需原图或重测。

### [SmallReason-ColBERT](https://arxiv.org/html/2609.29652v1)

v1 §§2–4、Tables 1–7：固定 base 权重、brute-force MaxSim、BRIGHT 上同 recipe 改训练目标归一会停滞并落后；NanoBEIR 有反退，OBLIQ 某些字段近零；公开 baseline 的复算与论文数分列。不能略去编码、索引与搜索，未证明小模型端侧 E2E 普遍加速。

### [EvLink](https://arxiv.org/html/2609.29695v1)

v1 §§3–4，5 QA 套件，同 reader/检索预算，比较 KNN、同边量/同 seed、degree shuffle；support 边与 facet coverage 精选一起提高突破桥 passage 的机会，仍需原文证据读者验收。边构造费、关系提取漏报与未见域不能用 QA 均值覆盖。

### [C3M: Cross-Session Multimodal Memory Maintenance](https://arxiv.org/html/2609.29735v1)

v1 §§2–4，所有方案共享 Raw Nodes、embedding 与 reader 上限，活跃存储限定 36 项/6 页/384 KiB，原文/图像另读；两个 answerer 与同 judge，比较删/并/保或图记忆。长间隔支持保留互相冲突时间记录；未证明冷存取成本或 judge 可靠性。Ch77 已把派生索引与不可覆盖来源、版本冲突责任拆开。

### [Qwen-Planner-Agent](https://arxiv.org/html/2609.29892v1)

v1 §§2–3，MobilePA-Bench、27B/35B-A3B、CARE 固定训练消融、BEAM 中保持同权重切换 harness；长上下文优势明显、短窗较小，out-of-window 截断方案和 persistent retrieval 承担不同读写预算。原文系统规模和数据/验证器不支持将提升全部归于“闭环 AI 自研”。Ch84 已承载共同演进与训练数据／runtime 配对。

### [Return or Revise?](https://arxiv.org/html/2609.30087v1)

v1 §§2/4–5.6、Limitations：25,870 短开放 QA，同 judge 预先评草稿/修改；比较同模型草稿正确性评分，在 dense 检索组的 run-level 改善有显著，仍执行 38–46% 有害修订；加入 direct-RAG 后第三修订选项无清楚额外收益。裁判、Wikipedia 五 passage、同 checkpoint 与短答案限制，不能推广到长文本/高风险。

### [Screen Before You Serve](https://arxiv.org/html/2609.30137v1)

v1 §§3–5：四个部署版本的 simulation/production 版本级 judge 关联不构成普遍预测，同账户业务 A/B 检查真实效果；open-weight 方案的自助处理增长与 tNPS 未显著变动分开。工具 mock、用户分布和多项联合变化限制归因；Ch81 已声明沙盒验证与 live 权威 commit/实际人群验收不同。

### [Transformers as Cross-Task Learners](https://arxiv.org/html/2609.29060v1)

v1 §2/3.1–3.4、Theorems 1–2：用 task/function 与 input covering number 构造双层 softmax 锚点估计器，并构造标准 Transformer 逼近；任务/输入内在维度约束跨任务样本量，只有足够元训练任务等假设下才得到 prompt 项的维度退耦。适用于指定回归族与风险、不是现有 LLM 拟合过程证明，也不是实践模型的数据幂律验证。

### [Gemini 3.8 Live with Live Avatar](https://deepmind.google/blog/introducing-gemini-38-live-with-live-avatar/)

DeepMind RSS 对应当地 09-24，北京 09-25；对读[发布正文](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-8-live-with-live-avatar/)、[原 Live 公告](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-8-live-gemini-3-8-live-extended-thinking/)与[模型卡](https://deepmind.google/models/model-cards/gemini-3-8-audio/) Outputs/Known Limitations。异步调用原 Live 已有；本事件新增 optional Avatar 音视频输出，模型卡列 24K 输出上限（普通 Live 64K）及连续几分钟而不支持数小时，不是视频生成调度或端到端性能的独立证据。

### [Qwen Code v0.24.5 与同日 nightly](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.5)

GitHub 正式版与[同日预发布](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.5-nightly.20260924.ffea2d024e)作为独立发行事件、同一家族。正式版 [#12552](https://github.com/QwenLM/qwen-code/pull/12552) 只在 worker 证明后登记 ready，复用重新验证，连接失活不保留 ready，真实工具处理未接上；[#12547](https://github.com/QwenLM/qwen-code/pull/12547) 的私聊/群发言准入与会话 operator 另权不能互相继承。预发布 [#12655](https://github.com/QwenLM/qwen-code/pull/12655) 把原 generation、有效 lease 的只读原执行状态绑定终态证据，超时和无记录继续 UNKNOWN，不能据无证倒推没执行。原评审可定位 library slice、部分 mock 传输与对照；不覆写运行时状态路由/HTTP 实装和跨进程对账缺口，不声称复现。Ch78 已有执行状态未知、工具端权威状态与幂等责任；Ch84 已有 resume 与原执行身份核验。实现作为发行证据，不重复写机制。

### [A JoLT for the KV Cache v4](https://arxiv.org/html/2607.12550v4)

[原 07-15 v1](../../07/15/README.md) 保原分。v4 §3.1/4.5/5 补 A100 80GB、Mistral-7B-v0.3、bf16、batch 1：8192 context 的峰值 cache 降低，但所有测点均比 dense attention 慢；相同 NIAH 条件下 8192、250 题中位含压缩/每步重建，2×、3× 目标 20.7s/18.2s 对 dense 1.6s。RoPE 与 token-mode factorization 不可直接交换，Key 每 tile 重建，Value 则可先在 rank space 聚合。未测 batched serving/tokens-per-second；Ch45 已写 Key 逐位置重建、Value 延后上投影及容量不是速度，保留反证，不把 v1 误写为验证收益。

### [ContactWorld v3](https://arxiv.org/html/2606.13877v3)

[原 06-16 v1](../../06/16/README.md) 保原分和 120 次范围。v3 §V-B/V-D Table IX 固定 Panda/GelSight Mini、PointCloud、MPC 和留出初始—目标对：四任务每配置各 30 次，TacRGB 与 TacFF 来自同硬件；三组总成功率 31.7%/45.0%/55.8%。900 是跨平台全实验总数，非这组有效分母；reBot 不同传感器有混杂、未验跨设备/长程或安全。Ch25 已有传感证据 provenance、直接触觉条件与预测表示的分界、真实 contact outcome 复核；增强数据留报告，不改原限定。

### [Omni-Flow v2](https://arxiv.org/html/2606.31093v2)

[原 07-01 v1](../../07/01/README.md) 保原分和“当版无受控 benchmark”。v2 §6.1–6.3/Fig.9–10 同 Qwen3-Omni-30B-A3B、BF16、2×H20-3e、16 codec frames；各 128 条四模态集、并发 1/2/4，单轮客户 JCT 12 配置聚合较 vLLM-Omni/SGLang-Omni 高 1.2%/4.9%；固定 OmniBench 50-turn ×3 runs 三侧均复用 encoder、Thinker、Talker，Omni-Flow 只发当前轮，均值低 7.5%/19.3%。跨系统多项联合变化，不把差值归于单功能；句尾延迟、生产流量、QoS 与通用吞吐不作结论。Ch51 保留 v1 段，只增引擎复用与客户端重发相分、长会话摊销的选择条件。

### [ADJUST v3](https://arxiv.org/html/2509.22738v3)

[精确 v2](https://arxiv.org/html/2509.22738v2) 已有联合采样器、沿轨迹训练和低温 Dream/LLaDA 的 GSM8K/MBPP/Minerva 受限任务对照；本窗 v3 新增 §4.4 单 H100 batch 1 throughput–accuracy，对照 marginal/ADJUST 与另口径 greedy DPD。原比较的 MAUVE 以单 token/step 自身样本为参照。多 token/step 不等实际秒吞吐，任务子集和温度不证明其它模型、batch 或分布；未引入 11 月 v4。

## 5. 缺口与下一步

独立语义复核通过，普通待办为零。本窗终态保留项不用于正面证据、Books 或无遗漏断言。定点重开条件如下：

- **[Meta Research](https://ai.meta.com/research/)**：原 Research/Blog/Publications 不可读，缺 09-25 自然日可查官方研究目录或具名带可信日期的官方正文。材料可得后仅重开该家族；不重试挑战。
- **[Google Research Publications](https://research.google/pubs/)**：已恢复 Blog 的 RSS，但 Publications 的年份/标题目录不足以证明本日归属。可接受原始论文、公开公告或可核日级清单，保持与已经收束的 Blog 切片分开。
- **[DeepSeek News](https://www.deepseek.com/news/)**：官网 News、有限索引之外的“全部”/Docs News 范围仍缺窗内可读原件。有具名官方原文后定点重开，不从可见十条推出无更新。
- **混元动态 Research**：遵守明确停止受限访问的要求，未复访、未换入口；只有授权恢复且能取得窗内官方目录/具名原件时重新核对应事件。

## 6. 复核

复核者：独立复核（非作者）

结论：通过

原窗 `weekly39_discovery` 的通过只适用于原范围并保存在备份中。补窗独立对照官方公告身份、四条 Replacement 的事件归属、软件发布日期、候选与证据分账及有界正负样本。复核 Ch25 联合分布与实际控制不互代、Ch51 客户端所发历史与引擎内部复用分离，两处实际正文、接续及审阅注记均通过。38 项新论文以标准审阅为主；有限模拟、题材类比或技术接线不支撑通用部署，撤回稿及外部保留项不作正面采用。原滚动窗和原零候选不变。
