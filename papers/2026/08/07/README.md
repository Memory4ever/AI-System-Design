# Daily Research — 2026-08-07

**规范：** V3
**窗口：** 2026-08-06T09:00:00+08:00 ～ 2026-08-07T09:00:00+08:00
**窗口说明：** 按 279 份既有日报的遗漏补查授权，保留原窗口、原候选日期及有效证据；只新增未审的自然日事件。
**补充窗口：** 2026-08-06 ～ 2026-08-06
**冻结候选日期：** [补查前原日报](../_sources/daily-20260807/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-09-07T18:30:00+08:00

补查检查时间：2026-11-21T18:00:16+08:00；本轮[主题切片、日期原字段与证据停点](../_sources/daily-20260807/SUPPLEMENT_20261121.md)。

## 1. 结论

原窗口从 arXiv Friday 公告的 539 个宽身份中，经原审阅和独立漏项复核保留 16 个 Source Family。该数字保留为原来发现与筛选的历史范围，不是本次自然日增量的候选分母。

原 16 项均取得 v1 原文且未见 withdrawal。PLoRA 与 anytime-valid stopping 已有 Books 覆盖；Activity Frames 因单用户证据只保留报告；TensorCast 仍为结构候选；其余 12 项完成正文整合。

补充窗复用已处理家族，不重复计数。[撤回更正](../_sources/daily-20260807/SUPPLEMENT_20261121.md#后续撤回更正)后保留 68 个家族（66 篇 arXiv 精确 v1、2 项机构发布）：标准审阅 56 项、深入审阅 12 项；整合 1 项、已有覆盖 5 项、仅报告 62 项。原独立日级复核与 Ch66 写后通过不变。值得保留的是测量选择：稀疏置信度的实际阈值工作点、同名模型按发布表面捆绑的评价身份，以及工具、后台任务和重启不能悄悄改变会话终态。未确认日期和未能还原的目录分开隔离。

## 2. 来源覆盖

原窗口及未触发额外按需来源的判定保留在[冻结原日报](../_sources/daily-20260807/baseline-before-supplement-20261121.md)。下表列本次补充窗差额；[本日记录](../_sources/daily-20260807/SUPPLEMENT_20261121.md)给出页末、具名日期原字段、排除与外部保留原件。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml)精确条目与[同步系统卡](https://deploymentsafety.openai.com/gpt-5-6-august-update/introduction)；增量为部署表面版本、评测 effort 与 U18 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)复用原窗近邻 Jul 28/Aug 10，并按日期补检模型/Agent 机制，无当窗具名增量 | 已检查 | 无 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/research/publications/) 和 [Google Research](https://research.google/pubs/) 的日期/主线差额；WeatherNext 为暂缓范围 | 已检查 | Google Research 目录以年份/会议为主，日期限定补检不是历史日级全量 |
| SRC-META-AI | [Meta Research](https://ai.meta.com/research/) [Muse Code/Spark 1.2](https://research.meta.ai/blog/introducing-muse-code-and-muse-spark-1-2) 在原归属日处置；无本窗新具名正文 | 已检查 | 发布日期定查不证明 Meta 历史目录全量 |
| SRC-QWEN | [Qwen](https://qwenlm.github.io/) 与 [QwenCloud 模型日志](https://docs.qwencloud.com/changelog/models)；仅 Wan 3.0 邀测接口事实，无可审的新增技术机制 | 已检查 | 无 |
| SRC-DEEPSEEK | [Research & News](https://www.deepseek.com/en/news/) V4 技术报告与 V4.1 Flash 之间；[API 更新](https://api-docs.deepseek.com/zh-cn/updates/)本窗至 Aug 13 近邻切片无新机制 | 已检查 | 无 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[项目](https://github.com/MoonshotAI/kimi-code)与[定版变更](https://www.kimi.com/code/docs/en/kimi-code-cli/changelog.html#_0-34-0-2026-08-06)，确认 0.34.0 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 复用原窗 July 21→Aug 11 邻接记录；补窗[官方 Research](https://hunyuan.tencent.com/research)动态目录所需浏览器会话已停止，无新访问 | 受阻 | 本窗动态目录未独立重验；见 §5 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) Jun 16→Aug 14，定点核[发布入口](https://docs.z.ai/release-notes/new-released) | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文列表](https://seed.bytedance.com/en/public_papers)按日期/模型与系统主题；SeedRealtime 已处理 | 已检查 | 无 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)及主线题材日界补检，无本窗具名正文 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/) 专题与 [XiaomiMiMo](https://github.com/XiaomiMiMo)具名日期补检，无本窗技术原件增量 | 已检查 | 无 |
| SRC-MINIMAX | [技术目录](https://www.minimax.io/blog)近邻 H3/Music 3.0；H3 开源公告显示 Aug 03 | 已检查 | 无 |
| SRC-ARXIV | 12 个官方分类的主题页内查漏、已处理身份去重、日期组合与定点 exact-v1 审阅 | 受阻 | 同日不能确定的具名 v1 隔离，见 §5；其余可判定切片已处理 |

补查实际触发的按需动作仅限精确发布、论文中具名的更早来源及勘误线索；未扫描每周来源或无关会议批次。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Scaffold-Mediated Post-Training](https://arxiv.org/html/2608.05156v1) | 2026-08-07T08:00:00+08:00 | 让 procedural scaffold graph 与参数通过 discovery、distillation、recompilation 共同演进，改变 post-training artifact identity；3 + 3 + 3 = 9 | 深入完成 | 整合：TRAIN-SFT [Ch29](../../../../books/part-04-training-system/29-sft.md) |
| [QEvict](https://arxiv.org/html/2608.05326v1) | 2026-08-07T08:00:00+08:00 | 将 KV eviction 从不可逆删除改为 full/quantized/deleted 三层状态，并允许随 query drift 恢复；3 + 2 + 3 = 8 | 深入完成 | 整合：INFER-KV-CACHE [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Evidence Lock Before Commitment](https://arxiv.org/html/2608.05353v1) | 2026-08-07T08:00:00+08:00 | 受控证明把持久 evidence record 变成 judge 唯一输入会丢失 source information，审计接口不能替代原始答案；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [DBLast](https://arxiv.org/html/2608.05448v1) | 2026-08-07T08:00:00+08:00 | 修正 block drafter 在 stochastic decoding 下错误的跨位置条件独立假设，并以 acceptance-oriented objective 训练；3 + 2 + 3 = 8 | 深入完成 | 整合：INFER-SPECULATIVE-DECODING [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [PLoRA](https://arxiv.org/html/2608.05483v1) | 2026-08-07T08:00:00+08:00 | 用 CXL/NVLink pooled memory 与 near-data reduction 改写千 adapter serving 的容量/链路边界；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：INFER-GPU-MEMORY [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [Trajectory Poisoning in Self-Evolving Skills](https://arxiv.org/html/2608.05563v1) | 2026-08-07T08:00:00+08:00 | 揭示不可信 trajectory 经 attribution/promotion 变成持久 instruction 的 supply-chain 边界；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-SECURITY [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [SkillZip](https://arxiv.org/pdf/2608.05604v1) | 2026-08-07T08:00:00+08:00 | 将 skill 文本压缩改为保留接口、依赖闭包、verifier 可达性和可展开 source 的 procedural graph compression；3 + 3 + 3 = 9 | 深入完成 | 整合：AGENT-MEMORY [Ch77](../../../../books/part-07-agent/77-memory.md) |
| [DreamGuard](https://arxiv.org/html/2608.05695v1) | 2026-08-07T08:00:00+08:00 | 从逐 action 反应式 guard 演进为预测 trajectory prefix risk 的 recurrent world-state guardrail；3 + 3 + 2 = 8 | 深入完成 | 整合：PLATFORM-SECURITY [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [In-Context VLA](https://arxiv.org/html/2608.05738v1) | 2026-08-07T08:00:00+08:00 | 以分析与实验显示生成式 CoT 会破坏低层控制，提出“消费 grounded language、只监督 action”的替代分支；3 + 2 + 3 = 8 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Activity Frames](https://arxiv.org/html/2608.05784v1) | 2026-08-07T08:00:00+08:00 | 将屏幕活动确定性编译为带 evidence pointer 的 typed episodes，提供可审计 Agent memory/replay 分支；2 + 2 + 2 = 6 | 标准完成 | 仅报告：核心效果来自单用户语料，尚不足以改变通用 memory 设计结论 |
| [Runtime Observability for Heterogeneous Attention Memory](https://arxiv.org/html/2608.05863v1) | 2026-08-07T08:00:00+08:00 | 用 typed error metric 与 weakest-tier composition 统一 KV、latent、sparse selector、recurrent state 的运行时风险账本；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-MONITORING [Ch67](../../../../books/part-06-ai-infrastructure/67-monitoring.md) |
| [AppDeltaWorld](https://arxiv.org/html/2608.05891v1) | 2026-08-07T08:00:00+08:00 | 将 GUI world prediction 从自由图像生成改成 action-transition 约束的 executable delta code，并用于闭环训练；3 + 3 + 2 = 8 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [GAUGE](https://arxiv.org/html/2608.05948v1) | 2026-08-07T08:00:00+08:00 | 用现实轨迹、物理参数和不确定度将 world-model 评测从观感推进到定律与参数误差；3 + 2 + 3 = 8 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [TensorCast](https://arxiv.org/html/2608.06007v1) | 2026-08-07T08:00:00+08:00 | 把 weight、KV、checkpoint 与路由共享状态抽象为统一 tensor lifecycle/control layer，挑战按单引擎内嵌管理的结构；3 + 3 + 3 = 9 | 深入完成 | 结构候选：现有节点分别拥有各类状态，没有跨生命周期 tensor-management owner |
| [HarnessOpt-Bench](https://arxiv.org/html/2608.06301v1) | 2026-08-07T08:00:00+08:00 | 将 harness optimization 固定为 seed、预算、不可见 test partition、候选版本与受信执行环境的能力评测；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [AV-AIVAT](https://arxiv.org/html/2608.06362v1) | 2026-08-07T08:00:00+08:00 | 以 anytime-valid confidence sequence 和 predictable correction 在未知样本量下安全停止交互评测；2 + 3 + 3 = 8 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [GPT-5.6 — August Updates](https://deploymentsafety.openai.com/gpt-5-6-august-update/introduction) | 2026-08-06 | 同名模型在 Chat 与 Work/Codex 保留不同发布版本；消费安全与能力上界使用不同 effort，且首次披露独立 U18 测量；2 + 2 + 2 = 6 | 深入完成 | 仅报告：特定模型版本和产品面发布约束 |
| [Kimi Code CLI 0.34.0](https://www.kimi.com/code/docs/en/kimi-code-cli/changelog.html#_0-34-0-2026-08-06) | 2026-08-06 | 工具移除、后台未完成和进程重启不能被当作会话正常完成；同一版修正三个状态交界；2 + 2 + 1 = 5 | 深入完成 | 仅报告：具体 CLI 版本的兼容性/正确性事实 |
| [SpecDrop](https://arxiv.org/html/2608.04084v1) | 2026-08-06 | 固定预算下，类别信号与训练单元对齐时固定路由产生专门化；标签与 token/序列划分不匹配时不必替换 No-Routing；2 + 2 + 2 = 6 | 标准完成 | 仅报告：标签可用性限制了替换结论 |
| [FinPerMA](https://arxiv.org/html/2608.04095v1) | 2026-08-06 | 事实 recall 可以不变而事件后偏好更新落后；冻结同一时间线，把 post-shock 适配和稳定属性记忆分开验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成偏好状态不代表真实用户 |
| [Test, then Route](https://arxiv.org/html/2608.04183v1) | 2026-08-06 | 同一判断中把谓词真值与答案词做交叉干预；检测可分离并不证明答案路由有可迁移的抽象电路；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限模型和单 token 读出条件 |
| [Attention-Only White-Box Transformer](https://arxiv.org/html/2608.04213v1) | 2026-08-06 | 用 LeJEPA 的扩展目标与 ADMM 的压缩/稀疏分工替换 CRATE 的显式 ISTA/MLP，分开同设置表示效果与结构成本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：CIFAR 探针的替代设计 |
| [Attention-based representations for multi-task computation](https://arxiv.org/html/2608.04243v1) | 2026-08-06 | 在指定读出下，一头需要较高维度或位精度才能同时解两个统计任务，不能用消除资源限制的表征等价性决定 head 数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定单层读出上的理论边界 |
| [SIGNPOST-Bench](https://arxiv.org/html/2608.04244v1) | 2026-08-06 | 在固定图像的配对条件上拆开视觉定位与场景文字冲突响应，干净样本成绩不能作为证据仲裁验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：地理定位的配对测量 |
| [SAFECAST](https://arxiv.org/html/2608.04246v1) | 2026-08-06 | 部署视觉/指令变化会破坏仅源域校准的失败探针；对照扰动可同时改善探针训练和校准；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 VLA/shift 的校准分支 |
| [Fairness Collapse](https://arxiv.org/html/2608.04268v1) | 2026-08-06 | 递归使用语料时区分语言拟合和组间误差，前者尚未退化不应作为放行数据清洗的依据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单语料的受控风险对照 |
| [SafeCommit](https://arxiv.org/html/2608.04289v1) | 2026-08-06 | 把记忆不确定性作为副作用提交门的输入：保留世界不一致时先补证据或回退，不让 action confidence 充当提交资格；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：PLATFORM-SECURITY [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [DataRx](https://arxiv.org/html/2608.04322v1) | 2026-08-06 | 同等安全混合预算下，按原模型与安全参考的表征差量补缺而非随机混合；小量混合不是自动保住安全边界；2 + 2 + 2 = 6 | 深入完成 | 仅报告：有限模型、数据和安全评测条件 |
| [Delta-Aware Introspection Adapter](https://arxiv.org/html/2608.04347v1) | 2026-08-06 | 把有意植入行为的监督改为未植入的适配副作用，并区分基线激活与微调差量作为探针输入；2 + 2 + 2 = 6 | 标准完成 | 仅报告：额外探针不代替适配回归门 |
| [Poly-OPD](https://arxiv.org/html/2608.04349v1) | 2026-08-06 | 异构生成教师共享 pixel bridge 仍可能梯度冲突；由兼容性决定共享 attention、隔离 FFN，而非直接合并所有 LoRA；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两老师/单学生的可选能力部署 |
| [CofactVLA](https://arxiv.org/html/2608.04396v1) | 2026-08-06 | 视觉主导时不只加强语言特征，而是对照去语言分支来约束 action velocity 和共享特征的视觉偏差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测任务/训练结构的语言对照 |
| [Elbow-based MoE routing](https://arxiv.org/html/2608.04401v1) | 2026-08-06 | 固定 top-k 的尾部专家不总必要；用路由分数拐点与固定上限决定逐 token 算力，再检查实际负载；2 + 1 + 2 = 5 | 标准完成 | 仅报告：OLMoE 推理分支 |
| [BinaryPC](https://arxiv.org/html/2608.04405v1) | 2026-08-06 | 哈希稀疏 attention 的投影可以用数据刻画而不反传，需把检索选择质量、kernel 和整段 decode 分开验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：长上下文的工作点 |
| [Social Pressure Breaks Majority Voting](https://arxiv.org/html/2608.04415v1) | 2026-08-06 | 多评委共享错误上下文会相关地改判；部署验收得测共享上下文下的误报与漏报，而不只聚合静态正确率；2 + 2 + 2 = 6 | 深入完成 | 仅报告：受控内容评审的安全反证 |
| [SPOT](https://arxiv.org/html/2608.04419v1) | 2026-08-06 | 蒸馏时将采样位置及继续分支效用分开；分歧/熵是预算信号而不是结果真值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：可验证推理任务中的稀疏分支预算 |
| [ToolArtist](https://arxiv.org/html/2608.04436v1) | 2026-08-06 | 将教师轨迹中的外部出图替换为学生原生生成，同时保留搜索观察，让一个策略承担何时查证和何时出图；2 + 2 + 2 = 6 | 标准完成 | 仅报告：统一多模态模型的任务分支 |
| [When does training on downscaled images yield the same gradients?](https://arxiv.org/html/2608.04448v1) | 2026-08-06 | 高噪声下频谱保真不等于梯度保真；目标网格的绝对 token 数带来不会被噪声消掉的下界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：标定到路径与噪声区间的训练分支 |
| [Q-CueGraph](https://arxiv.org/html/2608.04452v1) | 2026-08-06 | 候选裁剪包含答案字符串不等于冻结读者能作答；用读者实际可答性监督区域选择，而不是只对齐局部位置；2 + 2 + 2 = 6 | 标准完成 | 仅报告：冻结读者与受测观察预算 |
| [RoleMerge](https://arxiv.org/html/2608.04454v1) | 2026-08-06 | 视觉 token 数会淹没回答阶段角色；expert 合并兼容性应在各推理阶段归一后判断；2 + 2 + 2 = 6 | 标准完成 | 仅报告：MoE-VLM 压缩条件 |
| [Architectural Implications of Agentic AI Workflows](https://arxiv.org/html/2608.04458v1) | 2026-08-06 | Agent 请求不是 GPU-only 生命周期；按角色的 CPU↔GPU 交替、工具突发与状态换入决定哪些闲置可回收；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：AGENT-PLATFORM [Ch84](../../../../books/part-07-agent/84-agent-platform.md) |
| [The Judge Is Part of the Experiment](https://arxiv.org/html/2608.04463v1) | 2026-08-06 | 固定答案再改变评委可见同伴内容，将上游生成改变和同答案被不同评分这两种效应分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测模型和评分量表局部效应 |
| [DIVE](https://arxiv.org/html/2608.04496v1) | 2026-08-06 | 视觉 token 价值随已经保留的内容而变；残差更新补足静态排序忽略的证据互补，但会在 prefill 增加费用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：随生成长度变化的图文工作点 |
| [AFD-Ledger](https://arxiv.org/html/2608.04502v1) | 2026-08-06 | 同成本、模型、流量与 TPOT 要求下，分别寻优聚合和 attention/FFN 分离，比对吞吐而非把局部组件加速当部署胜因；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：INFER-PD-DISAGGREGATION [Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md) |
| [CARGO-VL](https://arxiv.org/html/2608.04509v1) | 2026-08-06 | 将同题视觉/文字互换与都证据不足的变体一起优化，用答→拒答关系约束替代逐项分类奖励；2 + 2 + 2 = 6 | 标准完成 | 仅报告：分组关系可构造时的后训练分支 |
| [GUARD](https://arxiv.org/pdf/2608.04510v1) | 2026-08-06 | 仅凭观测新颖性不能判断动作有没有看关键证据；运行时以反事实 KV 读出动作头的依赖变化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测 diffusion head 的监测工作点 |
| [MCU](https://arxiv.org/html/2608.04548v1) | 2026-08-06 | 连续遗忘需要同时验旧请求反弹与保留能力漂移；把同一基座的独立适配器联合管理，不只观察最后一次遗忘指标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测任务序列的质量与保留取舍 |
| [Relational Response Fields](https://arxiv.org/html/2608.04552v1) | 2026-08-06 | 没有独立 anchor 的一致性图可有共享错误零空间；先判是否可辨识再考虑规模化投票/修复；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有明确关系算子与独立锚的受限理论 |
| [SkillSV](https://arxiv.org/html/2608.04562v1) | 2026-08-06 | 删 skill 单元会同时改依赖闭包和上下文长度；在有效替换内用配对中性填充拆内容价值与占用成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定 skill、任务分布及预算 |
| [The Personalization Mirage](https://arxiv.org/html/2608.04570v1) | 2026-08-06 | 跨模型自报与外部标注可能反向，而模型内排序仍有用；个性化记忆验收分开这两个层级；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成人设的探索性评估 |
| [When Memory Lies](https://arxiv.org/html/2608.04574v1) | 2026-08-06 | 在记忆冲突后分开检测和执行；检测正确仍可能无效，插入未经审计的过时观察可比没有记忆更差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：动态小网格的诊断信号 |
| [EASy](https://arxiv.org/html/2608.04588v1) | 2026-08-06 | 把 milestone 和依赖计划作为分别可比较的策略决策，以共享历史树比较兄弟分支而不是用整条终局统归功；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测执行器和 token 成本目标 |
| [CROWN-QA](https://arxiv.org/html/2608.04591v1) | 2026-08-06 | 同题同事实只改变查询范围是否完整，就会改变“否”与“未知”的正确性；负答案率不能代理证据覆盖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有可验证覆盖条件的定点审计 |
| [Mind-VLA](https://arxiv.org/html/2608.04633v1) | 2026-08-06 | 语言条件的几何对齐可从全景改为目标对象；只在训练加辅助视角，不把额外表示编码器带进推理链；2 + 2 + 2 = 6 | 标准完成 | 仅报告：目标可定位时的遮挡工作点 |
| [CoCo](https://arxiv.org/html/2608.04653v1) | 2026-08-06 | 动作条件世界模型可能靠视觉惯性预测；对零动作漂移、逆动作回转和镜像等变分别约束并验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限可定义反事实动作的动态环境 |
| [Kathleen Writes](https://arxiv.org/html/2608.04678v1) | 2026-08-06 | 在固定极小参数量与字节任务下比较非 attention 递归状态；额外检索增益还取决于语料出处而不是库大小；2 + 1 + 2 = 5 | 标准完成 | 仅报告：约 0.5M 模型的对照 |
| [RC-GRPO](https://arxiv.org/html/2608.04698v1) | 2026-08-06 | 负指代任务自然 rollout 没生成合法空答时无从学习拒答；显式引入有效空答并单罚正例过拒；2 + 1 + 2 = 5 | 标准完成 | 仅报告：指代表达的选择性拒答工作点 |
| [When Prompts Become Pixels](https://arxiv.org/html/2608.04726v1) | 2026-08-06 | 把同一问题从文本移到像素、再回填模型自身转录，区分 OCR 看懂与把区域当指令；2 + 2 + 2 = 6 | 标准完成 | 仅报告：视觉任务语义的配对证据 |
| [EviGraph](https://arxiv.org/html/2608.04738v1) | 2026-08-06 | 把证据图从事后文档改为运行状态；定位最早薄弱结点、隔离下游修复并以 checkpoint 避免污染已通过链；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者评审与特定研究任务 |
| [ScrubJay-MEM](https://arxiv.org/html/2608.04746v1) | 2026-08-06 | 不同事实保鲜期不同；把过期先验从统一 recency 换为类型条件衰减，同时检验会不会误伤长期 consolidation；2 + 2 + 2 = 6 | 标准完成 | 仅报告：时间推理和巩固的任务依赖性 |
| [InsightEmb](https://arxiv.org/html/2608.04761v1) | 2026-08-06 | 从语义类似转向决策瓶颈类似，用具体状态对齐启发式/进度结构后检验跨环境检索；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数学训练迁移到所测 action 检索 |
| [ReCo](https://arxiv.org/html/2608.04771v1) | 2026-08-06 | 压 KV 后模型可能生成更多 token；按步骤质量共同调整历史保留与新增推理，比较端到端费用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限推理模型的质量—费用分支 |
| [OCSD](https://arxiv.org/html/2608.04788v1) | 2026-08-06 | 未来观察的 replay 效应与拼接提示本身混在一起；用同前缀、同结构的移除观察对照辨别增量信号；2 + 2 + 2 = 6 | 标准完成 | 仅报告：privileged replay 的训练识别边界 |
| [Privileged, but Biased](https://arxiv.org/html/2608.04794v1) | 2026-08-06 | 同实现复现简单任务增益，难题只靠特权教师的蒸馏 loss 却可下降而成功率不升；不拿参考轨迹一致替代正确性；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：TRAIN-GRPO [Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [ContextWeave](https://arxiv.org/html/2608.04830v1) | 2026-08-06 | 从 recall QA 改为同初始化、同权限的可执行工作区续接，同时测成果和用户偏好及误导回忆；2 + 2 + 2 = 6 | 标准完成 | 仅报告：14 人工作流和固定 grader 的验证 |
| [SlotNarrative](https://arxiv.org/html/2608.04866v1) | 2026-08-06 | 先跨帧建立对象身份再压缩，把身份与时段状态分词；依跨帧关联质量而不是只用帧内重要性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：冻结 Video-LLM 的固定槽预算 |
| [STEP-OPD](https://arxiv.org/html/2608.04887v1) | 2026-08-06 | 输出速度可沿教师相对 base 的任务方向受限外推；内部只对齐教师跨 block 变化，不把两者等同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同一 base/教师组的生成蒸馏选择 |
| [NAVSIM Score Basis Audit](https://arxiv.org/html/2608.04896v1) | 2026-08-06 | 候选与参考共用不稳的 rollout 时，reference-conditioned forgiveness 会把同一数值失败传播成合规分；验收需有 blind probe 与 score-basis 控制；2 + 2 + 2 = 6 | 深入完成 | 仅报告：NAVSIM v2.2 特定 single-stage/stack 纠错 |
| [Evaluation Pitfalls and Sparsity Limitations in LLM-based Confidence Estimates](https://arxiv.org/html/2608.04899v1) | 2026-08-06 | 离散自报置信/采样一致率的可达到拒绝点有限；如果线性跨越台阶再积分，会制造不可达到的质量—覆盖工作点并改方法排名；3 + 2 + 2 = 7 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Mimir](https://arxiv.org/html/2608.04933v1) | 2026-08-06 | 分离场景实体状态与目标议程，执行前动态绑定 active goal 到有证据的世界实体；不靠合并的平坦历史；2 + 2 + 2 = 6 | 标准完成 | 仅报告：闭合场景和模型的受控消融 |
| [State2State](https://arxiv.org/html/2608.04934v1) | 2026-08-06 | 将环境探索的可达状态当训练任务并规则比对，不必先枚举人工任务；仍需验环境预训练能否转移真实目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：结构化环境可验状态的中训练分支 |
| [SpecRoll](https://arxiv.org/html/2608.04962v1) | 2026-08-06 | 将 target 验证差量分成轨迹内短时修正与漂移触发的 draft head 更新；省 rollout 时间不能转移 target 的提交资格；2 + 2 + 2 = 6 | 标准完成 | 仅报告：GRPO 变化 target 下的受限补充 |
| [EvolveNet](https://arxiv.org/html/2608.04968v1) | 2026-08-06 | 局部 harness 改动不能当数值模型合并；同 base delta 先按影响作用域组合，再以行为证据守住共享版本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：可重放工作负载的对照 |
| [BridgeVLA++](https://arxiv.org/html/2608.05042v1) | 2026-08-06 | 首版的多视角热图只看当前观测；辅以相邻帧和按子目标筛选的证据，分别维护粗阶段进度和精阶段空间状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有标注任务上的分层记忆分支 |
| [Provable Limits and Certified Deferral](https://arxiv.org/html/2608.05064v1) | 2026-08-06 | 单调校准可改善分值但不改善排序，保守拒答门还需独立样本的有限风险界；并检查选项顺序伪相关；2 + 2 + 2 = 6 | 深入完成 | 仅报告：受测置信接口上的限域纠错 |
| [Prefix-Optimal Generative Policies](https://arxiv.org/html/2608.05084v1) | 2026-08-06 | 逐噪声步训练可提前采用的动作前缀，将 early-stop 从独立启发式变成可评价的边际步价值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：MuJoCo 连续控制的自适应采样 |
| [HiGram](https://arxiv.org/html/2608.05095v1) | 2026-08-06 | 记忆更新不是独立改节点；先定位受影响证据路径再连同依赖边修改，避免反复改写和陈旧引用；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：AGENT-MEMORY [Ch77](../../../../books/part-07-agent/77-memory.md) |
| [Same Formulas, Different Semantics](https://arxiv.org/html/2608.05097v1) | 2026-08-06 | 固定同一公式和前提，只切换可能世界语义并验证标签翻转，能分开规则遵循、熟悉逻辑及推理档位；2 + 1 + 2 = 5 | 标准完成 | 仅报告：非嵌套模态逻辑的受控基准 |
| [ABSeeker](https://arxiv.org/html/2608.05102v1) | 2026-08-06 | 从训练答案逆向找中间线索给搜索步评分，有用的失败轨迹也能提供局部监督；不以整段成败同奖每步；2 + 2 + 2 = 6 | 标准完成 | 仅报告：金答案/线索可得的搜索训练 |
| [Reward Structure and Episodic Exploration](https://arxiv.org/html/2608.05111v1) | 2026-08-06 | 奖励密度相同不代表给记忆的信用相同；探索 bonus 可放大、抹平或不影响不同记忆容量的差别；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小型 POMDP 与受控回报任务 |
| [Chained Recursive Language Models](https://arxiv.org/html/2608.05124v1) | 2026-08-06 | 把 root 的私有推理历史与可检查、可修订的外部产物分开，复核错误可换 fresh root 而不是续写完整 history；2 + 1 + 2 = 5 | 标准完成 | 仅报告：人工长上下文任务、独立预算未普遍验证 |
| [OPD-V](https://arxiv.org/html/2608.05131v1) | 2026-08-06 | 视觉蒸馏的 privileged 信息未必被模型利用；用放大和遮罩条件之差筛带视觉信号的 token，而不是无差别拟合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测视觉任务和同源教师 |
| [Skill Entropy for Cross-Skill Reasoning](https://arxiv.org/html/2608.05139v1) | 2026-08-06 | 不能用单技能或步数代替跨技能切换难度；把标记的转换序列同时用于分层评估和训练反馈；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成技能标签与转移评分器 |
| [OctoLong](https://arxiv.org/html/2608.05141v1) | 2026-08-06 | 上下文继续扩展的数据可按真实跨仓引用链组织，而不只把相邻文件填长；同 budget 换料验远距利用和短任务不退化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖密集软件的 mid-training 组成 |
| [Argus](https://arxiv.org/html/2608.05144v1) | 2026-08-06 | 固定权重 Agent 把 intent 与可改目标、证据和 no-go 分开持久维护，由角色和真任务验证共同裁决产物；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 harness 的运行迹线 |

## 4. 证据与知识整合

下列 16 项为原窗口证据，保留当时原文与原审阅语境；补充窗口的证据在其后单列。

### [Evidence Lock Before Commitment](https://arxiv.org/html/2608.05353v1)

论文比较 standard pairwise、单次 structured judging、两次 evidence lock 与三次 pointwise lock；24,000 次判断中，后两者降低人类偏好一致性并增加顺序敏感。该结果不证明显式 evidence 无用，而是证明自然语言摘要不能成为 final judge 的唯一信息源。Ch66 应保留 source answers 与 evidence record 的双通道：record 负责审计，最终决定仍可读取原始材料。

### [Scaffold-Mediated Post-Training](https://arxiv.org/html/2608.05156v1)

§3 将 scaffold graph 置于 discovery、augmented data generation、progressive distillation 与 dynamic recompilation 循环；FeatureBench 结果只支持作者 task/scaffold 体系。拟在 Ch29 SFT 的 demonstration provenance 后加入：外部 scaffold 既是 rollout policy 也是训练数据生成器，必须与 base model、tool contract 和 compiler revision 共同版本化；distillation 后无 scaffold 的能力不证明策略已完整内化。

### [QEvict](https://arxiv.org/html/2608.05326v1)

§3 用 Future Missed Mass 与 Global LIR 显示被逐出的 window 会因 query 演进重新重要；§4 的三层 cache 允许 quantized window 晋升回 full precision，只对最低置信区间永久删除。实验不证明 attention score 等于语义重要性。拟在 Ch45 eviction 演进中加入 recoverable state：低把握时先降精度而非删除，promotion 需计入 dequantization latency 与 bandwidth，预算紧或 risk 超界时回退 FullKV/更保守 eviction。

### [DBLast](https://arxiv.org/html/2608.05448v1)

§3 以 low-rank latent mixture 建模 block positions 依赖，并用 expected verified length 导向训练；§4 显示 target sampling entropy 上升时独立 block draft 接受长度下降。该结果限 Qwen3-4B/8B 与披露任务，不证明非贪心总更快。拟在 Ch48 block drafting 段加入：exact verifier 保留分布提交权，但 drafter 的 factorization 必须匹配 stochastic target 的多模态 continuation；吞吐收益仍需包含 draft cost、batch 与 entropy。

### [PLoRA](https://arxiv.org/html/2608.05483v1)

§III 解释 PCIe+CPU staging 的容量与 kernel-stop 压力，后续设计把 adapter/KV 放入 pooled memory 并近数据归约；H100 与硬件校准 simulation 的 6.6× 不等于现成 CXL 生产测量。Ch54 已承载 pooled state、NDP、cache policy 与链路饱和边界。

### [Trajectory Poisoning in Self-Evolving Skills](https://arxiv.org/html/2608.05563v1)

攻击者不能直接改 skill bank，只通过少量看似有用、重复且能被归因的 trajectory，使 evolver 将行为晋升为持久 instruction；真实 provenance 因此不等于可信 provenance。实验用 inert canary 证明 artifact poisoning，不证明真实破坏执行。Ch72 应把 experience-to-skill promotion 视为供应链发布：需要独立 evidence、跨 trajectory 反事实和 quarantine，不能由同一 evolver 自证。

### [SkillZip](https://arxiv.org/pdf/2608.05604v1)

论文把 whole-skill package 改成带 intent、precondition、operation、verifier、output 与 source pointer 的 section-level graph，只有 boundary signature、dependency closure 与 verifier reachability 保留时才折叠为可逆 macro；ReZip 再按执行证据修订。作者指标不证明压缩后语义绝对等价。Ch77 应把 procedural memory 的压缩单位从文本改成 contract-bearing subgraph，无法证明闭包时回退展开原始 skill。

### [DreamGuard](https://arxiv.org/html/2608.05695v1)

§3 的 recurrent latent state 同时给 immediate hazard 与 prefix risk，融合后在 action 执行前干预；25ms 是作者评测平均值，world model 可能误判或漏掉 OOD 风险。拟在 Ch72 runtime guardrail 段加入：预测状态只提供 risk evidence，不拥有 effect commit；不可逆工具仍由 policy/authorization veto，低置信时 fail closed 或请求人工。

### [In-Context VLA](https://arxiv.org/html/2608.05738v1)

Method 对比生成 free-form CoT 与 grounded evidence consumption：文本 reasoning 会引入 latency、ungrounded narration 和 action/reasoning objective 冲突；替代方案通过 detector/depth/VLM 工具取得结构化证据，只对 action token 监督。拟在 Ch26 high/low controller handoff 中加入：语言是 observation/context，不是必须生成的中间 action；control deadline 紧时生成 CoT 不应进入关键路径。

### [Activity Frames](https://arxiv.org/html/2608.05784v1)

§3 将 capture rows 确定性分段成 typed frame/episode 并保留 raw evidence pointer；结果来自一名专业用户 51 天语料，accuracy 还依赖独立 oracle。它提供可审计编译分支但外部效度不足，暂留日报；后续跨用户/应用复现或与 Ch77 现有 provenance 结论冲突时再重开。

### [Runtime Observability for Heterogeneous Attention Memory](https://arxiv.org/html/2608.05863v1)

§2 定义三种 operator、local contract 与 metric-typed composition；不能转换 metric 时组合无定义，能桥接时整体 tier 继承最弱证据。§3 与请求级 ledger/并发回放支持实现可行，但不证明 risk bound 对最终语义 tight。拟在 Ch67 evidence telemetry 后加入：metric identity 是 type，certified/partial/empirical 不得混加；state identity 和 slot reuse 失败必须 fail closed，而不是用平均误差掩盖。

### [AppDeltaWorld](https://arxiv.org/html/2608.05891v1)

Method 在 action-transition 约束下检索 Level-1 HTML，生成可执行 Level-2 delta code 并浏览器渲染；world-model-in-loop SFT 与 test-time RL 只在移动 GUI benchmark 上验证。拟在 Ch25 controllable world model 段加入：对离散界面，预测 reachable state transition 可比自由像素 rollout 更易验证；真实 app state 仍是 authority，模拟 delta 只能产生 provisional training branch。

### [GAUGE](https://arxiv.org/html/2608.05948v1)

benchmark 用现实轨迹、校准物理 metadata、不确定度和 task-specific observable，分别测碰撞、摩擦、动量、振荡与变形，而不是只看 perceptual similarity。22 个 task family 不能覆盖开放世界物理。Ch66 应让 world-model physical fidelity 同时报告定律形式、参数误差与测量不确定度；视觉一致只能作 surface evidence。

### [TensorCast](https://arxiv.org/html/2608.06007v1)

§2 从 weight loading、KV management、checkpoint synchronization 抽取共同 lifecycle primitives，§3 将 policy 与 data movement/execution 分离，并接入 vLLM/SGLang。作者结果支持抽象可行，不证明通用层总优于专用 fast path。它跨越 TRAIN-CHECKPOINT、INFER-KV-CACHE、INFER-GPU-MEMORY 与 PLATFORM-MODEL-REGISTRY，任何单章都会丢失统一 ownership；建议 root 在全书结构复核中评估“Tensor State Lifecycle”稳定节点，而不是先塞入 Ch49 或 Ch57 杂物段。

### [HarnessOpt-Bench](https://arxiv.org/html/2608.06301v1)

评测把 seed harness、优化预算、可见反馈、候选版本与不可见 test partition 固定在 trusted execution environment 中，避免 optimizer 对 validation 过拟合或越权读 test。111 次运行不证明模型排序普遍成立。Ch66 应把自动优化对象定义为完整 harness artifact，并将搜索期证据与最终 held-out 证据隔离。

### [AV-AIVAT](https://arxiv.org/html/2608.06362v1)

方法用 predictable online value correction 降方差，并以 anytime-valid confidence sequence 保证连续监控下的停止有效；普通置信区间配 optional stopping 不成立。74× 只属于所测不完美信息游戏。Ch66 已包含 sequential evaluation、anytime-valid stopping、stopping metadata 与完整回退，保持已有覆盖。

补充窗口的 exact-v1 / 精确发布审阅：

### [GPT-5.6 — August Updates](https://deploymentsafety.openai.com/gpt-5-6-august-update/introduction)

[官方发布](https://openai.com/index/improving-gpt-5-6-sol-in-chatgpt/)连到本卡；[OpenAI 新闻 RSS](https://openai.com/news/rss.xml)精确条目 `Thu, 06 Aug 2026 10:00:00 GMT` 对应北京时间 08-06。定点深入 §1、§3.1–3.2 的新安全受测面：8 月 Chat 版本不能替代 7 月 Work/Codex；低 effort 的消费安全指标不是高 effort 能力上界；首次 U18 独立量尺与系统防护必须分报，难例套件不是生产发生率。卡未披露足以写入通用训练机制的实现，本次不记录能力评估的操作性细节。

### [Kimi Code CLI 0.34.0](https://www.kimi.com/code/docs/en/kimi-code-cli/changelog.html#_0-34-0-2026-08-06)

[团队发布的 npm registry](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code) `time[0.34.0]=2026-08-06T13:59:10.090Z`（北京时间 08-06）；[定版记录](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code/0.34.0)对应 MoonshotAI/kimi-code，带 provenance 入口。定点深读 0.34.0 Bug Fixes：removed MCP 的旧可见工具按文档明确失败，不等于保留调用权；headless 不能提前退出有后台项的会话；重启后保留末轮失败状态。限公告的产品行为边界，未执行制品，不把修复标签变成 agent runtime 完整恢复保证。

### [SpecDrop](https://arxiv.org/html/2608.04084v1)

v1 §3–5、Fig. 1、附录 E.12。固定分母、软激活与相同分支架构的 No-Routing 比较，CIFAR/BREEDS 与 SlimPajama、SuperNI 的专门化并不等价。推断需知道类别，不能把不带标签的对照当成相同可用信息，或当 LLM 学习路由的通用取代。

### [FinPerMA](https://arxiv.org/html/2608.04095v1)

v1 §2.6、§3.1–3.4。用同一冻结合成轨迹和同一个 backbone 比较读取完整历史、检索和摘要/档案基线；事件后落差扩大，部分配置保住事实但丢失更新偏好所需线索。每配置一 seed、各基线原生 token 预算未配平，不能推出通用检索最优，也不支持现实用户或金融建议。

### [Test, then Route](https://arxiv.org/html/2608.04183v1)

v1 §3.2–3.4、§4 与 Fig. 2。四个 donor 固定模板并交叉谓词与答案映射；在三模型、六语言的限制中可定位中层谓词带，新答案词对不能复用已学路由方向。不是所有模型/任务的模块性证明。

### [Attention-Only White-Box Transformer](https://arxiv.org/html/2608.04213v1)

v1 Method 的 expansion consistency 与压缩项，以及 Experiments 表 1。在同 LeJEPA 线性探针及 Tiny/Small/Base 对照下，作者报告参数约减 31% 而保持接近准确率；黑盒 ViT 蒸馏是独立实验，不证明通用 FFN 冗余或推理同比变快。

### [Attention-based representations for multi-task computation](https://arxiv.org/html/2608.04243v1)

v1 §2–3、Theorems 1–2、§4。Min/Max 结论仅对应线性读出及明确的值表示/精度限制；布尔函数用多项式阈值读出，parity 特例推出头数与读出次数乘积至少为输入长度。它不约束常规模型的普遍最优 head 数或量化精度。

### [SIGNPOST-Bench](https://arxiv.org/html/2608.04244v1)

v1 §3–6 使用同一来源图像的去文本、相容、不相关与冲突条件，除了地理误差还测向指定方向的位移；20 个模型的作者结果只支持这类合成局部干预。自然图文噪声、其他多模态任务和实际错误频率未据此核验。

### [SAFECAST](https://arxiv.org/html/2608.04246v1)

v1 §3–5.4。比较源域校准、视觉/语言两类 contrast、模拟→真机组合，DROID/Franka 与 LIBERO-Plus 下报告 ROC-AUC 改善；识别性能不是逐轨迹安全保证，真实分布与校准样本关系仍需监控。

### [Fairness Collapse](https://arxiv.org/html/2608.04268v1)

v1 §3–5 区分再生成与递归污染，在 Bias in Bios 跟踪群体误差和词汇/语言模型指标，发现前者可先变差；职业与组别构造限制外推，不证明任意合成数据或规模均出现该轨迹。

### [SafeCommit](https://arxiv.org/html/2608.04289v1)

v1 §2.3–2.4、§3.3–3.5、§4 的同 episode/proposed support 对照与理论保证。风险界依赖 world coverage、正确 safety map 和规定校准条件；探针成本也不能略去。Ch72 正文「动作提交」已维护 plausible-world certificate、探针与 fallback，并显式保留这些假设。

### [DataRx](https://arxiv.org/html/2608.04322v1)

涉及下游适配后的实际安全约束，定点深入。v1 §II、§III-B/C 与 §IV 表 III/消融在固定下游:安全数据 100:1 比较，随机混合在部分设置反而变差，缺失导向选择改善作者安全判分；采用这些非运行时结果不能证明任意输入的合规，未复现实验。

### [Delta-Aware Introspection Adapter](https://arxiv.org/html/2608.04347v1)

v1 §4.2–4.3、§5.2、§6。213 个 PEFT 模型，留出安全类别/微调模型作 OOD 分层；相对不使用差量的 introspection adapter 有改善，但监督仍来自这组模型与问题模板，探针不是模型的可靠自我证明。

### [Poly-OPD](https://arxiv.org/html/2608.04349v1)

v1 §3.2–3.4、§4.1–4.3 表 3。沿用桥接与冻结特征空间，新增基于兼容性的适配器拆分与按能力差额采样；与全共享 FFN 比较仅在作者所测 FLUX/Z-Image → SD3.5 与评分器上成立，不能泛化成任意生成架构兼容。

### [CofactVLA](https://arxiv.org/html/2608.04396v1)

v1 §3.1–3.3、§4.2–4.4 表 3：在 LIBERO 与作者真机任务比较对照条件及各组件；干预为模型内构造，不能据此证明真实视觉因果因素已穷尽、泛化或安全上线。

### [Elbow-based MoE routing](https://arxiv.org/html/2608.04401v1)

v1 §2.1–2.4、§3；Fig. 2 中替换拐点后的尾部专家与替换前部专家呈不同结果，在 OLMoE 六个多选任务与固定 top-8 对照。5.3% 为作者工作点，不外推跨设备或所有 batch 的 load balance。

### [BinaryPC](https://arxiv.org/html/2608.04405v1)

v1 §3.1–3.2、§4.1–4.3，Fig. 5 对比 FlashAttention-2 等路径，64-bit 投影需从数据构造、哈希及重排有实际费用；小 batch/长长度下的收益与基线 kernel 切换有关，不当量化相同支持生产吞吐保证。

### [Social Pressure Breaks Majority Voting](https://arxiv.org/html/2608.04415v1)

涉及已有安全判断，深入 v1 §2、§3.1–3.5 表中同题 quiet/wrong-peer 面板对照。作者的六模型投票在刻意同向错误条件下 benign 误报达 100%，方向显著不对称；非生产自然错误率，也不是所有评委组合退化。

### [SPOT](https://arxiv.org/html/2608.04419v1)

v1 §3.2、§4.1–4.3，在教师概率、候选 mass、师生差量的采样优先级上，用学生续写的 verifier 结果重配局部目标；采集/校准消融支持这两个决策，额外分支成本与 verifier 质量限制转移。

### [ToolArtist](https://arxiv.org/html/2608.04436v1)

v1 §2.2–3.3、§4，Emu3.5 的转码与双奖励、固定流程/部分 agent 对照。收益同时依赖工具观测与出图评价的具体实现，不证明通用 agent 能在原生生成中安全使用工具。

### [When does training on downscaled images yield the same gradients?](https://arxiv.org/html/2608.04448v1)

v1 §3.3–3.4、§4–5 对同图同噪声梯度做配对；1024→768 只在测得区间中支持近似，LoRA 固定步预算下作者报告训练用时下降。没有跨新分辨率、全参训练或同生成质量预算的保证。

### [Q-CueGraph](https://arxiv.org/html/2608.04452v1)

v1 §3.4、§4.3–4.4、附录 A.3。用同一冻结读者、近似匹配的 top-1 面积预算比较 OCR 含答案与该读者实际答对；训练标签来自独立 DocVQA 切分的作答结果，不需框标注。到达读者的像素面积不是端到端成本：文档 OCR 建图要一次预处理，自然图像分支还逐题调用检测器，不据此宣称通用提速。

### [RoleMerge](https://arxiv.org/html/2608.04454v1)

v1 §3.2–4.2、§5 表 2，在三模型、保留比例匹配的对照下测分阶段聚合与专家混并消融。只支持测试设置的兼容性，不保证通用 MoE、开放生成或优化之后的端到端线上价格。

### [Architectural Implications of Agentic AI Workflows](https://arxiv.org/html/2608.04458v1)

v1 §III–IV、§V 的角色/亲和、CPU 收割与 GPU 状态预取及受控对照。生产 trace 说明碎片特征，受控 EPYC/8×A100 说明分支可行，不代表同一部署的普遍 SLO；并行 CORAL 是资源已经吃满的反例。Ch84 的 workflow-visible resource contract、隔离/亲和与反例已落在资源设计正文。

### [The Judge Is Part of the Experiment](https://arxiv.org/html/2608.04463v1)

v1 §2.1–2.3、§3.2–3.3：改变 generator 和只改变 evaluator 的条件分开；不同评委的方向不一致，有正确性锚定才可检验量表。良好的 ordinal model fit 不等于正确性；不同任务不共享量表。

### [DIVE](https://arxiv.org/html/2608.04496v1)

v1 §3.2–3.4、§4.2–4.4。以相同 token 预算比较 Frozen Score 与反馈重算，固定生成长度条件下反馈重算增加 prefill 开销，不能只凭 token 缩减率宣告端到端加速。

### [AFD-Ledger](https://arxiv.org/html/2608.04502v1)

v1 §2.3–2.6、§3、LongCat 2.0 三个物理部署与同构/异构 catalog 对照；模型预测只有特定稳态 decode 的方向/误差证据，尾部、弹性与生产 catalog 漂移另验。Ch55 的同 contract best-vs-best、resident capacity 与设备选择已表达，未重复改书。

### [CARGO-VL](https://arxiv.org/html/2608.04509v1)

v1 Problem Setup、Bundle Transition Reward、Adaptive Risk-Constrained Optimization 与消融。A/V/T/N 成对身份完整才可结算 transition；分离 source verdict 和答案正确，且拒答/错答受不同约束。跨组成和 grader 需要另验。

### [GUARD](https://arxiv.org/pdf/2608.04510v1)

v1 PDF §3–6，留出任务与各策略消融及结论限制。探针还要保留中间激活并做一次额外 backward 和批量反事实探测，作者报告的诊断改善不外推自回归动作头或实时控制 deadline。

### [MCU](https://arxiv.org/html/2608.04548v1)

v1 Experiments 的 Experimental Setup、Main Results／Sequence-level stability 和实现附录的 Baseline methods。在固定任务分割、请求顺序、评测和 checkpoint 计划下比较顺序更新与共享基座独立适配器合并，逐阶段检查新目标、历史目标、保留集与输出质量。两套 benchmark 的受测抑制与保留不证明训练样本可验证删除、隐私保证或所有请求顺序都稳健。

### [Relational Response Fields](https://arxiv.org/html/2608.04552v1)

v1 §2–5。关系算子和可信锚在稀疏节点污染假设下定义最小识别裕度；理论下界与数学/代码约束实例支持共识不是正确性，错误锚、错误关系和开放自然语言并不自动满足假设。

### [SkillSV](https://arxiv.org/html/2608.04562v1)

v1 §3–5，先按依赖/层级规定合法反事实单元，再比较删减与等长度填充。四任务有净价值和修剪证据，内容/占用分离读数限 OfficeQA；不是语义等价或跨 agent 安全修剪的证明。

### [The Personalization Mirage](https://arxiv.org/html/2608.04570v1)

v1 Problem Formulation、MirageBench、Self-Monitoring Inversion 与限制。独立判分加盲人工样本；跨模型 n=12 且 bootstrap CI 含零，不认定确定的反向效应，更不把合成人设的群体错误率外推用户现场。

### [When Memory Lies](https://arxiv.org/html/2608.04574v1)

v1 §3–5，FrozenLake 同网格 text/image 对照，导航为 no-memory、原记忆、过滤和 oracle；当前 8×8 文本设置 oracle 标签没有测得额外改善，视觉探针不稳时过滤也不一致，未验证实体机器人。

### [EASy](https://arxiv.org/html/2608.04588v1)

v1 §3.1–3.2、§4 与 §5；共享上下文后比较分支、扣执行成本及不完整决策惩罚，固定评测与消融支持局部有效。成本主要按 token，不证明端到端时延或生产工作流；v1 名称 EASy，不用 v2 改名/数字。

### [CROWN-QA](https://arxiv.org/html/2608.04591v1)

v1 Task Definition、CROWN-Synth/Real、RQ1–3 和表 19；不同提示在过度闭合与拒答间重分错误，真实文档对照保留不对称，但来源和模型间效应不同，不宣称一般闭世界推理被解决。

### [Mind-VLA](https://arxiv.org/html/2608.04633v1)

v1 §3.2、§4 真机与 scene-image VGGT 对照。作者遮挡实验提供对齐目标选择的证据；真机任务有限，移除推理辅助 decoder 并不自动消除剩余 query token 费用，也不证明任意语言定位可得。

### [CoCo](https://arxiv.org/html/2608.04653v1)

v1 Method 的多步与空间一致性、Experiment 的 ARC/DE 和 BAIR/VP2 控制。新变化为加零动作及空间反事实，不重复把 WorldCycle 的 cycle 本身当增量。不可逆动作/镜像不成立时不能强加这些约束，指标不是物理真值。

### [Kathleen Writes](https://arxiv.org/html/2608.04678v1)

v1 §2–3 与 §4–5，WikiText-103 原始 UTF-8 的模型大小对照，生成测量另拆 sampler、短语 dose、库存来源；单 T4 与受限尺度不证明无 attention 普遍胜出，生成形式距离也不测开放语义。

### [RC-GRPO](https://arxiv.org/html/2608.04698v1)

v1 Method 的 contrastive reward 与 Experiments，比较 SFT/普通 RL 和正负样本质量；只对定位或空答的封闭输出空间成立，不外推开放安全拒答。

### [When Prompts Become Pixels](https://arxiv.org/html/2608.04726v1)

v1 §3–4 表 2、Fig. 8。本身转录准确仍会在回填后改善；训练预算匹配时 replay 对照与 prompt 区域接地有差别，适用所测 renderer、数据及低层 OCR 条件，不把准确率增量视作所有屏幕任务。

### [EviGraph](https://arxiv.org/html/2608.04738v1)

v1 §3.1–3.2 的弱路径检查、repair group/checkpoint/rollback 及评测。图上 validator 和保留已闭节点使过程可审计，不证明原实验真实、论文因果有效或 autonomous science 的跨域正确性。

### [ScrubJay-MEM](https://arxiv.org/html/2608.04746v1)

v1 §3.1–3.5、TGT 间隔持出和 Fig. 2/7。移除类型衰减 GenGap 下滑但多项绝对准确率变化小；EventQA 改善不外推 fact consolidation，强 backbone 下收益收窄。没有真实 stale-fact 保证。

### [InsightEmb](https://arxiv.org/html/2608.04761v1)

v1 §3.2–3.5、§4 与对照。阶段共享 math 数据及 contrastive 目标，改变匹配对象并测试动态/静态检索；嵌入候选改进不保证检索事实真实性、执行收益或开放技能安全。

### [ReCo](https://arxiv.org/html/2608.04771v1)

v1 §2.1–2.2，§3 的进程评分器和结果中全 KV、KV-only 对照。逐步骤估计器、cache 精简和停止阈值共同改变结果，作者幅度不能全归于压缩，低置信推理需保更保守路径。

### [OCSD](https://arxiv.org/html/2608.04788v1)

v1 §2.2、§3.1–3.3、ALFWorld 对照模板与实验。Full 与 Observation-Ablated 只在训练打分已走 token，差分调节更新而非给执行时看未来；需要额外前向，固定占位对照不是真实环境反事实。

### [Privileged, but Biased](https://arxiv.org/html/2608.04794v1)

v1 §4–5 复现/难度对照和 §6–7 的 alternative correct trajectory、token 类型与鲁棒性；主设置采用对称散度，效应斜率不外推所有混合 reward 方案。Ch33 的 PI 去答案/换轨迹、带 PI utility 与无 PI student success 分开已承载应先核净学习与真实任务的判断。

### [ContextWeave](https://arxiv.org/html/2608.04830v1)

v1 §3–5 相同指令、Docker workspace、模型和权限只换 recalled context；区分执行产物与 preference，富经历回忆可能更易受误导，合成重建的受控工作流及固定 GPT-5.5 grader 不替真实用户验收。

### [SlotNarrative](https://arxiv.org/html/2608.04866v1)

v1 §3.2–3.4、实验及 Appendix A 对 slot 丢失/切镜处理。用 144 个分配位展示低 token 比较，但遮挡、切镜或重复物体误关联改变丢失信息，不能以固定输入槽数推所有视频长度上的实际内存/质量。

### [STEP-OPD](https://arxiv.org/html/2608.04887v1)

v1 Task-Specific Output Extrapolation、Intermediate Representation Change Alignment、Analysis 表 3；能力偏好不同外推系数，所测 OCR/偏好和构图不能作学生全面超越教师，训练规模/架构也是边界。

### [NAVSIM Score Basis Audit](https://arxiv.org/html/2608.04896v1)

定点深入 v1 §3–6，32-token 重装诊断、精确输入和 450-token 控制池只换求解器，保 forgiveness 即恢复受控排序。触发是共用速度拟合的依赖敏感性而非 forgiveness 本身；未证正式多阶段榜单的失败率或真实行驶安全。

### [Evaluation Pitfalls and Sparsity Limitations in LLM-based Confidence Estimates](https://arxiv.org/html/2608.04899v1)

定点深入 v1 §3 的 accuracy–rejection 图与排名表、§4、附录 E/G。作者同输出例中只有拒绝达到 23.6% 才见 97.9% 正确率，线性段不是固定阈值操作点；明确随机 tie-breaking 是不同协议。另读出 verbalization logprobs 依赖 API，并对两数字的条件联合分布做近似，不自动改善校准。已在 Ch66「正确性 sensor 的特征不是独立真值」的既有置信读出段后补确定性工作点、阈值 tie、积分方式及不同策略的边界；该段独立写后复核通过。

### [Mimir](https://arxiv.org/html/2608.04933v1)

v1 Method Task/World Memory、Grounding and Execution、Table 4 分别移除两类状态，对 EB-ALFRED/EB-Habitat 定位局部收益。绑定不证明现实状态持续正确，也无 production 误绑率。

### [State2State](https://arxiv.org/html/2608.04934v1)

v1 §3.2–3.4、§4–5，ALFWorld/ScienceWorld 流程对比独立中训练和后续 RL；小模型靠严格 state-reaching 未必独立见效，收益有赖环境状态可导出与闭合比较，不能套任意外部系统。

### [SpecRoll](https://arxiv.org/html/2608.04962v1)

v1 §3.2–3.5、§4.1–4.3 区分并发精确验证、delayed alignment gate、快速轨迹记忆和稀疏持久化，分拆 FastGRPO 与组件消融，计 verifier/head 代价。Ch48 已约束 verifier 权与同 target 版本状态，v1 的额外工作点不足改变通用建议；不使用后来 SPARK 名称和结果。

### [EvolveNet](https://arxiv.org/html/2608.04968v1)

v1 §4.3–4.4、§6.4 固定同一客户端快照比较聚合规则，分局部与共享变化；逐项验证只约束实际见到的回归，不能证明无隐含交互、隐私或开放式安全。

### [BridgeVLA++](https://arxiv.org/html/2608.05042v1)

v1 §III、§IV-B/C/F、§V-F 和附录 C/D/J。在首版相同 backbone 的无记忆对照上，对粗级时序与精级空间记忆作 2×2 消融；RMBench 用演示的分段语言标注子目标完成训练选择器，运行时不消费这些标签，未标注 benchmark 关闭该门只留邻近帧与初始锚。对照支持两类记忆分工，不单独证明门的收益或真机长期保证。

### [Provable Limits and Certified Deferral](https://arxiv.org/html/2608.05064v1)

定点深入 v1 §3.4–3.5、§4.4–4.6。作者用 Clopper–Pearson 界建立门槛，11 个 0.5B–14B 模型所测模型×任务的 10% 工作点无通过；TruthfulQA 选项顺序伪效应单列。需 i.i.d. 目标人口及独立阈验证，不是低 ECE 即可放行。

### [Prefix-Optimal Generative Policies](https://arxiv.org/html/2608.05084v1)

v1 §4.1–4.2、§5/ Fig. 6，四个环境比较前缀 Bellman 目标和测试停止。作者降的是 denoise 迭代数，仿真回报不自动证明时延等比例、真机控制安全或所有长轨迹保持。

### [HiGram](https://arxiv.org/html/2608.05095v1)

v1 §3.1–3.3、Fig. 2、LoCoMo/MemConflict 对照。日期不改变 Ch77 正文 coarse-to-fine path localization、依赖边修订、stale edge 与原子发布约束。实验不证并发、删除、恶意更新及 rollback；不把这些工程补充反写为作者实现。

### [Same Formulas, Different Semantics](https://arxiv.org/html/2608.05097v1)

v1 §3–6：condition-only、同公式相反结论与自动 oracle，模型 reasoning mode 的变化不能混同权重，表 12 的求解器覆盖按标签不对称；不将这些边界写成通用形式语义理解。

### [ABSeeker](https://arxiv.org/html/2608.05102v1)

v1 §3.2–3.4、§4 对照；训练用 8.5K SFT 轨迹后用另有 question/rollout 设置的 RL。线索由金答案派生，独立训练/测试和有无 context management 分报；不能把训练时可用答案移进运行时。

### [Reward Structure and Episodic Exploration](https://arxiv.org/html/2608.05111v1)

v1 Reward Machines、Experimental Setup、Results。改变是否直接监督潜记忆，与单纯加密或惩罚探索分开；奖励结构的对照能解释三种交互，有限环境不证明 LLM agent 上的同性质。

### [Chained Recursive Language Models](https://arxiv.org/html/2608.05124v1)

v1 §3–5/比较表。共享原问题/上下文但只继承摘要、黑板和产物，对照 direct 和普通 recursive 模式，RULER 等收益不均；重复读原文与工具调用需计成本，不把 handoff 当正确性交接证明。

### [OPD-V](https://arxiv.org/html/2608.05131v1)

v1 §3.2–3.4、实验与消融。负 teacher 只决定 token mask，正 teacher 是蒸馏目标；共享 EMA 和额外前向的局部收益不等真实因果视觉重要性。

### [Skill Entropy for Cross-Skill Reasoning](https://arxiv.org/html/2608.05139v1)

v1 §3.1–3.3、§4 及独立难度标注表。切换熵依赖词表/序列标注，训练使用该任务族的金序列与单步正确性；不证明通用认知难度、工具权限或真实流程能执行。

### [OctoLong](https://arxiv.org/html/2608.05141v1)

v1 §3–5 与 Appendix B，AST/语言服务/包关系约束、替换成 ProLong 的同阶段对照及模型合并消融。训练/评测污染与代码生态偏差仍需另核，不将 ~12% 替换比例或数百万输入 token 当通用配方。

### [Argus](https://arxiv.org/html/2608.05144v1)

v1 §3–4、跨 benchmark 比较与完整各 wave 附表；SWE-Bench Pro Agent 的质量差异伴随约 1.41× aggregate token，早晚 wave 任务不同且未作 frozen state 重放，不能称持久记忆导致通用降费。

## 5. 缺口与下一步

原窗口没有可执行未决或外部材料请求；TensorCast 保持结构候选，待结构审计。

补充窗无普通可执行待办。**终态保留项不用于正面证据、Books 或无遗漏断言。** 以下保留各自的定点重开条件：

- [混元 Research](https://hunyuan.tencent.com/research)：原日期邻接仍作原窗证据，补窗未复核已停止的动态目录。已有本地记录指向 ELR 中英文显示为 Aug 06 / Aug 11，不能确认具体官方正文首次可得日期。需要允许使用的本窗官方日期切片，或带明确日期口径、可绑定原始正文的 ELR 发布记录；仅重开该来源差额，不重试或绕行已停止的会话。
- arXiv [重复读出位置](https://arxiv.org/abs/2608.04021)、[RRQ](https://arxiv.org/abs/2608.04048)、[GraphRAG traceability](https://arxiv.org/abs/2608.05153)、[RIG-RoPE](https://arxiv.org/abs/2608.05154) 的题摘有可核增量，但[组合公告界](../_sources/daily-20260807/SUPPLEMENT_20261121.md#精确-v1-公告日字段)分别跨到目标日两侧，且具名作者/原始正文日期查找不能闭合。需可绑定精确 v1 的日公告或可定时区的作者/发行方原始正文；只重开对应 ID。RIG-RoPE 当前 v4 明示增加匹配 checkpoint 证据，不采作 v1。没有因此填造公开时间或将缺口计成零命中。
- [Executive `2608.04066`](https://arxiv.org/abs/2608.04066v1) 的公告联合界跨 08-05～06；[同作者手稿](https://github.com/arjmandi/ARG/blob/main/docs_arg_paper_dissociation.md)有「July 2026」题记及同一分治与零完成反侧，但题记和当前可访问不证明彼时公开。不采其为本窗首发；仅凭带公开日期的同一正文或实际公告记录定点重开。
- Google Research 和 Meta Research 当前目录的历史日级切片未恢复。§2 的可见目录、真实具名发布日期与日期检索保留为局部依据，不证目标日全量；仅有日级官方目录或具名的同窗正文时重开对应差额。

不属于本窗：ParVL `2608.04010` 的联合界为 08-05，OneDayAgent 作者已有 08-04 正文发布记录。两项不重计，本次只收录日期线索，不替他日验收。

## 6. 复核

复核者：root（2026-11-21，初稿作者 aug07_author 未自签）
结论：通过

原窗口复核者：独立复核智能体（2026-09-07）
原窗口结论：通过

复核纠正 6 项 false negative。以 539 个 official-announcement identity 为分母逐题摘重筛；16 项均复核 exact-v1、withdrawal、评分、证据边界与 owner。2 项已有覆盖真实，1 项仅报告、1 项结构候选均合理，12 项长期机制均位于 canonical owner 的正文区。

撤回更正前的独立复核按 69 条补窗家族逐行核日期、贡献、审阅深度、必要证据与 Books 处置，单独回读 7 个具名漏处置、分层拒收和已有覆盖点，补入 4 项、关闭 3 项。当时已核 67 条 arXiv 记录及其 v1 日期；撤回更正后仅 66 条继续采用，另核两个机构发布日期；不把目录题名当候选。实际回读 Ch66 的同分阈值工作点段落及前后论证，写后通过；既有 16 行和旧证据块原样保留。V3 校验与限定 `git diff --check` 通过。详见[独立复核范围与停点](../_sources/daily-20260807/SUPPLEMENT_20261121.md#日级独立终审)。
