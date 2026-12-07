# Daily Research — 2025-01-28

**规范：** V3
**窗口：** 2025-01-27 ～ 2025-01-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T12:55:17+08:00

## 1. 结论

当天最清楚的两个设计问题都是**让近似的选择规则服从更硬的边界**：Qwen2.5-1M 让稀疏选择和最终位置打分各用适合自己的坐标，再单独校验选中的历史；DLPM 在前缀命中排序前放客户的实际工作额度，避免一个客户凭长共享前缀持续占据新准入。两条局部机制已分别进入 Ch43、Ch56；不采用百万窗能力的泛化、生产提速倍数或墙钟公平保证。

本窗 17 个候选家族，2 项新材料深入、13 项标准、2 项重要修订深入（不重复评分）。这两项修订收窄了旧稿读法：CoT 的理想 RNN 构造不能去掉无界精度前提，SparseInfer 的修订只支持特定分布的对称性假设而不是以符号票数确证门控。Janus-Pro 的本窗权重发布已确认，但不把次日技术报告的技术增量倒推到本窗发布。原始边界、排除和覆盖见[发现记录](../_sources/daily-20250128/DISCOVERY.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[官方 News RSS](https://openai.com/news/rss.xml) 2025-01 原始 12 项全部过窗，1/23 Operator 同家族三项至 1/30 10Z 无本窗记录；核 [Operator](https://openai.com/index/introducing-operator/) 1/23、[o3-mini](https://openai.com/index/openai-o3-mini/) 1/31 及 1/26–28 站点定向。 无本窗命中；RSS 不是全站/未索引内容。 | 已检查 | 无。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News 主题档](https://www.anthropic.com/news?subjects=alignment) 的 Citations 1/23 至 2/06，及 [Alignment Science](https://alignment.anthropic.com/) 2025-01 完整月组（1/10 技术方向、1/21 alignment 研究）；对 1/26–28 的模型和可靠性定点核。 核现存主题及日期锚、非逐页重建历史 News；无具名本窗命中。 | 已检查 | 无。 |
| SRC-GOOGLE-AI | [DeepMind Publications p3](https://deepmind.google/research/publications/page/3/) 从 2/02 跨至 1/22 MONA；[Google Research 2025-01 月档](https://research.google/blog/2025/01/) 读到底，仅 1/23 Chain、1/22 Parfait、1/16 音频，另查 [Publications](https://research.google/pubs/) 与本窗模型/架构/多模态。 无本窗命中；只排除用户指定家族，不排除其余 Google。 | 已检查 | 无。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)、[官方 Blog p12](https://ai.meta.com/blog/?page=12) 的 1/22、1/30、2/05 日期锚（非完全按日期序）、1/26–28 站点定向；[FAIR 2/07 研究更新](https://ai.meta.com/blog/machine-intelligence-research-new-models) 窗外。旧出版目录跳登录。 无具名本窗命中；当期旧发布索引非完整覆盖。 | 已检查 | 无。 |
| SRC-QWEN | [Qwen2.5-1M](https://qwenlm.github.io/blog/qwen2.5-1m/) 原发布页正文、元数据和随文报告，围绕 [Blog p4](https://qwenlm.github.io/blog/page/4/) 的 1/26 VL、1/27 1M 与 1/28 Max 查边界，三者不合并。 | 已检查 | 无。 |
| SRC-DEEPSEEK | [DeepSeek](https://www.deepseek.com/) 与 [Janus 项目发布](https://github.com/deepseek-ai/Janus#news)、1B/7B pinned 卡与权重、技术 PDF 提交史；同窗权重发布不等于新增架构。 后一天 PDF 与更后的 arXiv 另作实际归属核对。 | 已检查 | 无。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog) 最新侧到 2025-02-17 后跳 2024-09-02；[Kimi k1.5 作者库](https://github.com/MoonshotAI/Kimi-k1.5) 定点比对研究报告，无同窗新版本证据。 | 已检查 | 无。 |
| SRC-TENCENT-HUNYUAN | 用户明确排除整个来源及团队；不访问、不重试、不找替代。 授权排除，不作覆盖推断。 | 不适用 | 无。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 首查，[官方里程碑](https://www.zhipuai.cn/en/about) 2024-12 GLM-Zero 至 2025-03 AutoGLM；[GLM-4 窄窗提交](https://github.com/zai-org/GLM-4/commits/main/?since=2025-01-26&until=2025-01-28) 空，[CogAgent 1/27](https://github.com/zai-org/CogAgent/commit/491e5fa4407d6dea9449fc869a7d541928718d89) 仅补已有 app 的依赖，非新架构或行为变更。 当前 Research 不是完整 2025 年 1 月刊目；具名相邻材料、窗口和差分已查。 | 已检查 | 无。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)、[作者 UI-TARS 正文入口](https://seed.bytedance.com/en/public_papers/ui-tars-pioneering-automated-gui-interaction-with-native-agents) 1/21、[模型档案](https://seed.bytedance.com/en/seed_model_portfolio) Seed1.5 Pro 1/22、[Seed Edge](https://seed.bytedance.com/en/blog/embarking-on-the-unknown-frontiers-of-ai-bytedance-launches-seed-edge-research-program) 1/23；另核 [Frontier Blog](https://seed.bytedance.com/en/blog_list/frontier-research) 与窄窗中英模型/Agent/系统查询。 旧刊目未全量复原，现站和 8 月近邻快照不提供可核的 1 月列表；定向检查未发现具名本窗正文，不据此称完整历史目录已找回。 | 已检查 | 无。 |
| SRC-BAIDU-ERNIE | [官方中文博客](https://ernie.baidu.com/blog/zh/)、[千帆官方版本表的 2025 年 1 月组](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u) 收尾仅 1/23 iRAG 与 1/13 读文插件；[ERNIE 库](https://github.com/PaddlePaddle/ERNIE) 所链 4.5 正文在后，另核域名限定 1/26–28。 版本表并非所有历史研究；无具名本窗候选。 | 已检查 | 无。 |
| SRC-XIAOMI-MIMO | [MiMo](https://github.com/XiaomiMiMo/MiMo) 作者项目首个模型路线起于 2025-04；当前 [研究站](https://mimo.xiaomi.com/) 不追溯到本窗。 本窗尚无 MiMo 公开研究线。 | 不适用 | 无。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)；[MiniMax-01 作者发布](https://www.minimax.io/news/minimax-01-series-2) 1/15，主支 1/26–28 [窄窗提交](https://github.com/MiniMax-AI/MiniMax-01/commits/main/?since=2025-01-26&until=2025-01-28) 空，[Image-01](https://www.minimax.io/news/image-01) 2/28；技术入口未命中具名本窗事件。 不把现站全部文章当作连续历史发布目录。 | 已检查 | 无。 |
| SRC-ARXIV | [官方 1/27 原榜](https://web.archive.org/web/20250127115059id_/https://arxiv.org/list/cs/new) 显示 New 372、Cross 61、Replacement 208 至页尾。按 [限定分类与主题](../_sources/daily-20250128/DISCOVERY.md#窄主题与判定)筛选；主题内的九组重点替换核精确版本差分，保留两处实质纠错。 限本窗约定主题，不宣称 641 条逐项审阅或全学科召回。 | 已检查 | 无。 |
| SRC-OPENREVIEW | 具名恢复 [ZETA 原论坛快照](https://web.archive.org/web/20250407122428id_/https://openreview.net/forum?id=j9VVzueEbG) 与 [OSTQuant 原论坛快照](https://web.archive.org/web/20250508023933id_/https://openreview.net/forum?id=rAcgDBdKnP)；两项皆标 2024-10-04 对所有人可见、2025-01-22 published。 可证同核心在窗外公开，未取得全部匿名附件的逐字历史版本；无具名本窗实质增量，不作漏项或正面证据。 | 已检查 | 无。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Qwen2.5-1M — 作者发布与原技术报告](https://qwenlm.github.io/blog/qwen2.5-1m/) | 2025-01-27 | 分块位置外推与稀疏 prefill 合用时，分离选支集与最终打分的坐标，再以目标长度单独校验；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-PREFILL`，[Ch43 的保留质量与选择开销](../../../../books/part-05-inference-system/43-prefill.md)。 |
| [Locality-aware Fair Scheduling in LLM Serving v1](https://arxiv.org/html/2501.14312v1) | 2025-01-27 | 用按实际工作计量的客户额度门控最长前缀选择，使公平与局部性不必共用一个排序；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-SCHEDULING`，[Ch56 的请求年龄与服务份额](../../../../books/part-05-inference-system/56-inference-scheduling.md)。 |
| [DeepFlow: Serverless Large Language Model Serving at Scale v1](https://arxiv.org/html/2501.14417v1) | 2025-01-27 | 将冷扩缩拆分为预热执行器、权重装载与就绪阶段，针对可引用的热副本或 DRAM 分别选择装载路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限 NPU 复用路径案例，益处绑定拓扑/已有副本；不新增平台资源语义。 |
| [HERMES: A Unified Self-Driving World Model for Simultaneous 3D Scene Understanding and Generation v1](https://arxiv.org/html/2501.14729v1) | 2025-01-27 | 在多视角 BEV 上让文本上下文经 world query 参与未来观测预测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：未来点云的受限评估，不改为自主控制或通用世界状态。 |
| [Communicating Activations Between Language Model Agents v1](https://arxiv.org/html/2501.14082v1) | 2025-01-27 | 一次中间层 activation 消费替代中间文本生成，换来层与模型对身份绑定；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部白盒接口对照，未建立可移植或可审计协议。 |
| [Clear Minds Think Alike v1](https://arxiv.org/html/2501.14315v1) | 2025-01-27 | 在金标原序列上只掩高困惑度 token 的训练损失，可以分开检查内容重写和监督支集；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定指令 checkpoint 的监督优化对照，不将低困惑度变成广泛数据准入。 |
| [Dynamic Token Reduction during Generation for Vision Language Models v1](https://arxiv.org/html/2501.14204v1) | 2025-01-27 | 用每步头内注意力分布预测视觉删减率，增加相对于固定压缩率的可调节分支；2 + 2 + 2 = 6 | 标准完成 | 仅报告：未建成完整视觉 KV 生命周期或服务保证。 |
| [CodeMonkeys: Scaling Test-Time Compute for Software Engineering v1](https://arxiv.org/html/2501.14723v1) | 2025-01-27 | 把普通代码修复的串行修正、并行候选覆盖和实测选择分账；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定 benchmark 的预算/选择比较，未获得工具执行或测试安全权威。 |
| [RealCritic: Towards Effectiveness-Driven Evaluation of Language Model Critiques v1](https://arxiv.org/html/2501.14492v1) | 2025-01-27 | 不再只评价反馈文本，改以纠正后结果及错变对/对变错的分向统计评估 critique；2 + 1 + 2 = 5 | 标准完成 | 仅报告：协议对照有用，但质量影响来自评语与修订管线合成，不能给 critic 单独授信。 |
| [GaussMark: A Practical Approach for Structural Watermarking of Language Models v1](https://arxiv.org/html/2501.13941v1) | 2025-01-27 | 把可检测信号绑定模型权重而非解码循环，按密钥独立零假设校验假阳性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：检测分数不能当作者、真实性或授权证明。 |
| [Advancing Math Reasoning in Language Models v1](https://arxiv.org/html/2501.14002v1) | 2025-01-27 | 在可比较的数学题数据切片增加 CPT/SFT 放置对照，判断难题监督随阶段改变的收益；2 + 2 + 2 = 6 | 标准完成 | 仅报告：绑定该 Llama2 配方、任务和评价，不把阶段效果外推到同预算所有模型。 |
| [Leveraging Online Olympiad-Level Math Problems for LLMs Training and Contamination-Resistant Evaluation v1](https://arxiv.org/html/2501.14275v1) | 2025-01-27 | 拆开历史训练池和按首帖时间扩展的评估池，以月份、题类和答型检查表现漂移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：开放题库时间切片是风险信号而非训练纳入事实。 |
| [FlexiGPT: Pruning and Extending Large Language Models with Low-Rank Weight Sharing v1](https://arxiv.org/html/2501.14713v1) | 2025-01-27 | 复用其他层的基权重、为被剪的计算位置保留独立低秩差额，区分参数和执行深度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限恢复训练及 A100 实例，不据参数比例宣称延迟或泛化收益。 |
| [VideoShield: Regulating Diffusion-based Video Generation Models via Watermarking v1](https://arxiv.org/html/2501.14195v1) | 2025-01-27 | 视频生成器留下的标记可用于来源核验，但局部完整性需要另验时间及空间域；2 + 2 + 2 = 6 | 标准完成 | 仅报告：标记不构成内容真实、作者或完整性认证。 |
| [Fast Think-on-Graph: Wider, Deeper and Faster Reasoning of Large Language Model on Knowledge Graph v1](https://arxiv.org/html/2501.14300v1) | 2025-01-27 | 以局部图社区替代单节点/路径扩展单位，将结构候选过滤与 query 相关选择分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：已有知识图上的取舍，所省 LLM 轮次数不是完整时延。 |
| [On the Representational Capacity of Neural Language Models with Chain-of-Thought Reasoning v2](https://arxiv.org/html/2406.14197v2) | 2025-01-27 | 重要修订：定理 4.5 明确模拟随机机器的 CoT-RNN 构造具有无界精度；不重复评分。 | 深入完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE`，[Ch8 Context 与 Working Memory 决定可计算的层级深度](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#context-与-working-memory-决定可计算的层级深度)已有理想表达、精度与可交付性分界。 |
| [SparseInfer: Training-free Prediction of Activation Sparsity for Fast LLM Inference v2](https://arxiv.org/html/2411.12692v2) | 2025-01-27 | 重要修订：从点积近似 Laplace 的解释退到元素乘积对称这一受限假设，需重视幅值误判；不重复评分。 | 深入完成 | 仅报告：修掉具体分布解释，不改变 `INFER-GPU-MEMORY` 已有的近似跳过须另验实际计算和质量。 |

## 4. 证据与知识整合

### [Qwen2.5-1M — 作者发布与原技术报告](https://qwenlm.github.io/blog/qwen2.5-1m/)

[随 1/27 发布的原 PDF](https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen2.5-1M/Qwen2_5_1M_Technical_Report.pdf) §3–5 先把训练最大 256K、DCA 相对位置外推与 prefill 成本分开；chunked prefill 缩的是部分激活峰值，不自动释放全部历史 KV。§5.2 图 5 的关键是 DCA 在 successive/inter-chunk 边界让斜线相对位置不齐，先在选择阶段让这些坐标尽量一致以辨认关键列/斜线；最终注意力仍消费原 DCA 的位置映射。式 2–4、算法 1 的两个 softmax 分母须用同一最终打分域才对应保留质量；这是按层/head 在 1M 样本上与 full attention 比较、对不足者加预算的离线设计，并非在线保真证明。图 6 的 7B 单针检索显示原 MInference 超过约 400K 后出现显著损失，组合修正恢复大部分性能，但未隔离各修正，也未证明超长跨文档推理。§6.3 图 11 是组合引擎、不同模型/硬件的 1M prefill 对照，不迁移到 Decode、并发请求或服务 SLO；不采倍率。已在 Ch43 保留选择与最终位置、长窗校验成本及稠密回退，由非书稿作者核对写后正文、相邻推理与来源注记。

### [Locality-aware Fair Scheduling in LLM Serving v1](https://arxiv.org/html/2501.14312v1)

§3–4/算法 1 先在排队客户中检查正额度，仍在能容纳的候选中按最长前缀排序；准入扣未复用的 extend token，每个 decode 步扣该客户的输出工作。没有排队客户具正额度才补充，已准入生成会继续，单轮可超扣。定理 4.1 对持续积压的两客户约束的是加权实际服务差，边界依赖单请求输入上限、单步批容量及 quantum，不是等待时间上限。§5 的 D²LPM 把另一份客户端×worker 额度作为带命中约束路由，它在发单按全输入估账、结束补记输出，维持异步前缀索引；不拿该估账当本地扣账，跨 worker 服务上界亦有 worker 数因子。

§6/图 7–8：作者的 SGLang 派生实现用 Llama3.1-8B/A100 合成工作负载，以及 Llama3.2-3B/A10G 重采样 Arena 轨迹；外部客户服务率用全输入计分而不同于内部实际 meter，VTC 在一定条件公平更强，8-worker 长 QA 的一个配置 Preble 吞吐更高。未复现、不给生产承诺。Ch56 实际新增只保局部额度门与命中排序分责，保持 aging、公平队列与显存容量约束共存；写后已由非书稿作者检查正文、邻接和注记。

### [DeepFlow: Serverless Large Language Model Serving at Scale v1](https://arxiv.org/html/2501.14417v1)

读 §6.1–6.2、图 7–10。拆开 pods、执行器进程/NPU init、权重 load、warmup/块分配以及路由发布后，DRAM 命中绕开 SSD；有兼容活副本时可从另一个 Ascend worker 经 HCCS 或 RoCE 取权重，适用于已有一份模型的扩容而非零副本冷启动。TE 进程预热仍可能是 E2E 主成本，DRAM 预测失配回到 SSD；跨节点 HCCS/RoCE、TP rank 和 PCIe 共享改变结果。图 10 的 Llama3-8B TP1 并发 fan-out/源 worker 争用测试不能外推其他拓扑、精度或请求分布，作者生产声明非独立容量验收。现行 DeepServe v3 名称和后续指标不替换 1/27 v1。

### [HERMES: A Unified Self-Driving World Model for Simultaneous 3D Scene Understanding and Generation v1](https://arxiv.org/html/2501.14729v1)

§3–4/图 2 将当前多视角图像压为带几何先验的 BEV，再读入语言模型。理解用文本头；从原 BEV 初始化的 world query 从文本上下文取信号，与更新后的 BEV 一起消费在 current-to-future 链，最终解码成后续点云，不是将语言回答当未来几何真值。§5 的 nuScenes 点云指标、OmniDrive-nuScenes 语言指标与是否用 world query 的消融支持该基座和数据中的局部双消费者取舍。点云预测和场景描述仍是分别评价；文中此路以当前观测为条件，不证明对外生动作的干预响应、闭环驾驶、覆盖长时演进或真实环境的安全性。仅保留历史设计案例，未核实现或复现。

### [Communicating Activations Between Language Model Agents v1](https://arxiv.org/html/2501.14082v1)

§3.1–3.2 把冻结发送方最后 token 的中间表示交给接收方指定层，再从该层向后运行，不生成中间自然语言。相加、均值和替换不恒等；异质模型若用投影需为模型对额外拟合，即使不按任务重训。§4/表 2 的 LLaMA 同模型配对中替换优于部分语言对照，但简单求和在部分游戏大幅回落，输入全集的单模型上界也没有普遍达到；§4.2 的异质搭配仍主要在 LLaMA 家族和固定任务，层选点先用游戏扫描。报告的算量比较不能代表跨进程 activation 传输、接口授权、服务时延或行为可审计性；端到端证据不支持普遍替代文本。

### [Clear Minds Think Alike v1](https://arxiv.org/html/2501.14315v1)

§2–3 先比较原金标、经验证自生成和改写，再用原 instruct 模型对金标回答 token 打分，仅取消高困惑度位置的训练损失；保留原序列上下文。§5 表 2–4/图 3 的 MATH、MBPP 及 OOD 结果支持这种固定基座下的局部取舍，但 Gemma2-2B 在 BIRD、MBPP 等项仍可能低于未微调模型；换打分模型，即使近似删掉相同比例，也不保持所有收益。§6.1 的自生成正确性筛选与低困惑度不是同一条件。不推出统一阈值、高困惑度 token 都无用，或训练对难知识的普遍改进。

### [Dynamic Token Reduction during Generation for Vision Language Models v1](https://arxiv.org/html/2501.14204v1)

§III-B–C/图 3 把不同类型 token 的注意力占比送入轻量分类器选离散压缩率，具体剪去谁仍按 FastV 打分；训练通过可导掩码表达，推理直接丢弃条目，但正文不足以界定跨步永久释放的 KV、物理 allocator、恢复和混批语义。§IV 表 I–III/图 5 对 LLaVA-1.5 7B/13B 及固定短答和 16–64 token caption 测试呈现 FLOPs 与局部时间下降，但并非所有题目质量上升，计时和质量不跨服外推；作者测试框架用 4090，服务并发、显存布局和 SLO 未披露。保留原固定率与不剪分支。

### [CodeMonkeys: Scaling Test-Time Compute for Software Engineering v1](https://arxiv.org/html/2501.14723v1)

§2/图 4–6 将共享的相关上下文、一般软件问题的测试反馈、多个候选和最后选择分阶段支付。增加每条轨迹迭代与增加独立轨迹分别提高生成覆盖；真实选择只回收随机下界与 oracle 覆盖差距的一部分。作者以 Claude Sonnet 3.5（20241022）、SWE-bench Verified、固定迭代/候选预算测量，跨任务、候选重叠或不同能访问的测试集会改收益；现有提交的组合上限不能与同预算单新增样本合并。独立测试而非候选自己的反馈，仍是交付条件；此处仅采用普通代码缺陷上预算与验证独立性。作者站当前旧日期元数据与[其博客新增提交](https://github.com/ScalingIntelligence/scalingintelligence.github.io/commit/1b769d2e6152d1289e17d1f243683ff6e823810d)矛盾；提交是 1/28 11:17 PST（北京 1/29），不能据文章上的名义日期把它提到 arXiv 1/27 之前。

### [RealCritic: Towards Effectiveness-Driven Evaluation of Language Model Critiques v1](https://arxiv.org/html/2501.14492v1)

§3/图 3、§4/表 4/图 5–6 用修订后任务结果衡量反馈，在自评、跨模型和多轮中分别统计修好坏答与损坏好答。自评部分评测反降，跨模型数学与专门知识收益方向不同，增加轮数也不普遍受益。跨评的起始样本被人为平衡正确比例，且多来源模型不同，不能拿它和自评的自然初解分布直接比公平性；o1-mini 也保留自己的默认采样配置。结果支持按生成器/修订器、初解与轮次分层，不能分离地证明反馈文字的普遍有效性。

### [GaussMark: A Practical Approach for Structural Watermarking of Language Models v1](https://arxiv.org/html/2501.13941v1)

§2–3 让发布者与验证者共享可核的版本身份，候选文本与检测密钥独立时控制零假设的错误拒绝；这是对密钥随机性取边际的统计性质，不是任意固定密钥或依赖样本的判断保证。§4/图 2 在作者的 Llama3.1-8B 与 Phi3.5-Mini 等设置里，检测能力随文本长度和模型而变；正常生成与事后检测的成本应分别结算，短文本证据尤其有限。阳性只代表此检测下有来源信号，不证明人类作者、事实准确或授权；阴性也不证明文本是人写的。仅讨论防御性来源证据边界，不展开绕过、伪造或移除。

### [Advancing Math Reasoning in Language Models v1](https://arxiv.org/html/2501.14002v1)

§3/图 2 固定数学 token 总量，换一部分一般数学语料为解题题解；§5.1–5.3 用可对应的题解加入 CPT 混合或用于基座之后的 SFT，另测少量 SFT 与解题轨迹长度。Llama2 上的难题切片和若干分布内指标支持将解题数据更早用于 CPT 的局部路线；简单题、OOD、不同比例并不统一。CPT 的语料混合、监督位置、实际步数与 SFT 不完全相同，步骤数也只是难度代理，作者取 zero/few-shot 中较佳结果；不能把差异全归因于阶段、训练花费或抽象推理能力。仅采用数据放置要随目标能力核验的受限案例，不为 JiuZhang 规格入书。

### [Leveraging Online Olympiad-Level Math Problems for LLMs Training and Contamination-Resistant Evaluation v1](https://arxiv.org/html/2501.14275v1)

§3.2/附录 A 以帖子时间切分，独立从较晚问题中抽取可验答案并排除模型间校验不一致者；§4.2/附录 B 同时切月份、教育背景标签和答型。固定模型的不同月份分数并不单调；较新切片对一部分模型更难是评估时钟有价值的证据，不证明旧题已被训练，因为时间、题型、人群、回答筛选会共变，教育背景不是精确难度。把训练去重、题目发布时间和模型真实语料访问分验；没有已知训练清单/同难度抽样对照，不作污染因果归因或把 SFT 平均增益移植到其他分布。

### [FlexiGPT: Pruning and Extending Large Language Models with Low-Rank Weight Sharing v1](https://arxiv.org/html/2501.14713v1)

§3.1–3.5/图 3 先标记可剪块，再以低秩重构比较留下的块，借用最合适的基权重并在被替换位置保存独立残差适配器与输出归一化；还可把同一做法用在人为扩深的重复块。§4/表 1–4 的 Llama2/3、OPT 及 1B-token 恢复训练表明只剪块与复用块的质量/参数之间有局部取舍；表 4 的归一化和初始化影响起始 PPL，但恢复结果常比起始差距小。表 6 与 §7 把 A100 上的吞吐、计算量和权重占用分开：共享参数并不减少每次实际调用深度，额外适配器/训练有成本，不能把其参数节省比例写成普遍延迟或精度收益。普通删层和未剪基座仍是各自预算下的对照。

### [VideoShield: Regulating Diffusion-based Video Generation Models via Watermarking v1](https://arxiv.org/html/2501.14195v1)

§2.4 与 §3.2–3.5 分开测来源信号、时间位置匹配和局部完整性；可从生成结果检出模型绑定信号，不表示局部事件都能被正确核验。ModelScope、Stable Video Diffusion 及额外模型上的作者受控实验显示：即使总体标记仍可检出，后续普通图像/视频变换下的局部预测也会失去精度或召回；这不是未知变换、人类作者、授权、真实性或整段内容完整性的保证。需要独立参考、误报目标和模型版本配置，再计算生成与反向验证两侧费用；此处不引入工具、覆盖参数、规避或复现流程。

### [Fast Think-on-Graph: Wider, Deeper and Faster Reasoning of Large Language Model on Knowledge Graph v1](https://arxiv.org/html/2501.14300v1)

读方法的 Local Community Search 与 Reasoning：从当前邻域提出多个局部社区，先按图结构约束裁候选、再让模型依 query 选要读的组；沿所选组向下一轮扩展，而不是直接将全图合入 prompt。实验 Efficiency/Ablation 的 CWQ/WebQSP 设定中，增大社区有时减少推理深度，过大又引入噪声降分；结构裁剪与随机剪比较支持局部选择的作用，但选择上界仍依赖已有知识图拓扑。调用次数/平均深度没有包含图分组、序列化、实际模型 token、图读与长尾；未检到图证时退回模型自答也不构成有证答案，不作通用效率或可信度保证。

### [On the Representational Capacity of Neural Language Models with Chain-of-Thought Reasoning v2](https://arxiv.org/html/2406.14197v2)

本窗 Replacement 精确 v2，对照[原 v1](https://arxiv.org/html/2406.14197v1)仅为定位纠错。§4.2.1 定理 4.5 把对非确定概率图灵机作弱等价模拟的 CoT-RNN 的文字前提从 `without unbounded precision` 改为 `with unbounded precision`；Appendix F 的构造仍以不受固定 bit-width 限制的理想状态和中间可擦符号为条件，没有随文字变化引入新的模型。§4.1 有常精度与有限状态的另一结论，不能把它换读成前一无界模拟。反向也不能用此构造否定所有不同设计下有限精度可能性；不推出实机 transformer 自然训练获得算法。Ch8 已要求分别验证表达构造、训练能否习得、有限精度和执行预算，不为这项历史更正追加同义段。

### [SparseInfer: Training-free Prediction of Activation Sparsity for Fast LLM Inference v2](https://arxiv.org/html/2411.12692v2)

本窗 Replacement 精确 v2；[v1](https://arxiv.org/html/2411.12692v1)只作差分。§IV-A/Fig. 2 撤回“两向量点积近 Laplace”的解释，改为在独立、中心高斯采样假设下，**各元素乘积**围绕零对称。对称不等于符号多数决定带幅值的点积；浅层激活集中、相关和重尾均不由这一假设消除。§V 表 I–III 的实验数据没有随改稿更新：Jetson Orin 64GB、ProSparse-Llama2 7B/13B、decode-only 的作者有限对照；保守阈值切片不等于同质量的通用加速，不外推到常见 SiLU/GPU 批处理、prefill 或 SLO。仅报告科学解释的纠错；Ch54 已要求区分预测近似与真实跳过、按负载验证质量并保全计算回退。

## 5. 缺口与下一步

本窗没有可执行待办。**本窗终态保留项：** §2 所记未恢复的完整机构历史索引及用户排除范围，不用于正面证据、Books 或无遗漏断言。仅在取得可验证的当窗官方目录或具名正文时定点重开所涉来源；用户排除项不进入补查。实际 [主题与修订停止位置](../_sources/daily-20250128/DISCOVERY.md#续跑闭合) 已记录，没有将整榜扩展为复核队列。

窗外线索（不阻塞本窗）：Zep 同核心原作属 01-22，已交 [01-23 日报](../23/README.md) 定点补审；Janus-Pro GitHub 技术报告首提交是在北京时间 01-28，不能作为本日报的首次披露。[发现记录](../_sources/daily-20250128/DISCOVERY.md)保留各自的日期原件。

## 6. 复核

复核者：`/root`（非日报作者）；Ch43、Ch56 写后由日报作者独立复核，非书稿写入者。

结论：通过

审查 17 个家族，实核 1/27 原榜的 14 个首发 arXiv 与 2 个替换事件分区，另读 Qwen 官方发布和随文 PDF；标准项只复核影响处置的原段与评价限制。定点对照 CoT v1/v2 的无界精度前提和 SparseInfer v2 的统计对象，并抽核同家族早稿、无实质更新的依赖与版本、边域模拟和代理评价。ZETA/OSTQuant 的原论坛可见记录早于本窗，Zep 的作者 PDF 已独立恢复并定位原公告日；不从主题或后上榜重复入选。Ch43、Ch56 实际写回证据明确保留校准/服务范围，不外推质量、速度或公平保证。

`python3 -B scripts/validate_research.py --report papers/2025/01/28/README.md` 通过（1 份 V3）；本日两处新增文件与关联 Books 的 diff 空白检查无报错。校验不替代独立语义验收。
