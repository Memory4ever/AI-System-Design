# Daily Research — 2026-11-25

**规范：** V3
**窗口：** 2026-11-24 ～ 2026-11-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-25T10:05:15+08:00

## 1. 结论

本窗有 62 个通过贡献筛选的材料家族：36 项标准审阅，26 项因较高评分、重要修订或实际改变发布和安全边界做定点深入。不把 arXiv 分栏的原始数量当候选。10 项整合进 9 个现有章节，2 项已有覆盖，50 项仅报告。

三个可复用的判断：裁短量化缓存不等于恢复分支前状态；Action 风险的整体识别不能替代同状态候选排序；结构和路由的收益必须先排除参照未调校、或漏掉同样合法的便宜动作。保留前日已公开机制的归属，只收实质新增的本窗证据。部分目录、停查入口及确切版本首发线索在 §5 隔离。今日无周报到期。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 日期索引](https://openai.com/research/index/)首项 11-24 后接 11-20；[模型发布日志](https://help.openai.com/en/articles/9624314-model-release-notes)11-24 后接 11-17。 | 已检查 | 不采暂缓的科学应用；当日垂直行业配置未公开可推广的系统新机制；Jagged Frontier 属 11-18。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)上沿 11-23 后至 11-17；[新闻](https://www.anthropic.com/news)正文表上沿 11-20，[Engineering](https://www.anthropic.com/engineering)至 11-13。 | 已检查 | 未将日期较早的职场访谈作为模型/系统证据。 |
| SRC-GOOGLE-AI | [DeepMind 原始新闻](https://deepmind.google/blog/)和机构研究切片：七个目标主题条目日期落在 11-05～18；[论文目录](https://deepmind.google/research/publications/)前沿 10-27；[Google Pubs](https://research.google/pubs/)年度表及官方域 11-24 定点。 | 受阻 | 年表不是日批次，不能证明所查主题当天无论文；停查原件及替代入口未访问。 |
| SRC-META-AI | [官方研究](https://ai.meta.com/research/)到[出版入口](https://ai.meta.com/results/?content_types%5B0%5D=publication)第一页上沿 11-12，再做日期和语言/模型/系统主题补检，命中最近 11-13 主题项。 | 受阻 | 旧直达入口失效，日期混排且无独立日滤镜；不据此报整日零事件。 |
| SRC-QWEN | [原 Research](https://qwenlm.github.io/)转新 SPA；[Qwen3.8 author repo](https://github.com/QwenLM/Qwen3.8)核公开模型日期，[Qwen Code Releases](https://github.com/QwenLM/qwen-code/releases)稳定版查至 11-22。 | 受阻 | 新站当前仅得到未枚举日期的页面；替代公开模型、代码与计费条目不证明 Research 日批已覆盖。 |
| SRC-DEEPSEEK | [动态](https://www.deepseek.com/news/)上沿 09-10、研究 06-24；[API 日志](https://api-docs.deepseek.com/updates/)前沿 11-13；当前组织内具名 [chat-demo](https://github.com/deepseek-ai/chat-demo/releases/tag/v0.1.4)及 DeepJIT 发布旁查。 | 已检查 | 11-24 Demo 用户侧导入、进度和兼容变化不引出核心机制；DeepJIT 未见对应 release。 |
| SRC-MOONSHOT | [Platform](https://platform.kimi.com/blog)旧档前沿 2025-11-07，[Kimi 技术博客](https://www.kimi.com/en/blog/)到 2026-10-24；公开组织定点 [CLI 2.7.3](https://www.kimi.com/code/docs/en/kimi-code-cli/changelog.html#_2-7-3-2026-11-24)及对应 release/合并。 | 已检查 | Desktop stable 同一个修复不重复；canary 和厂商 verifier 更新元数据不证明新机制。 |
| SRC-TENCENT-HUNYUAN | 按用户要求不访问原站或替代入口。 | 受阻 | 不作零命中判断；仅收到恢复授权后重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)全部列表该轮可见 GLM-5.4 11-22 后接 08-26；[发布档](https://docs.z.ai/release-notes/new-released)上沿 08-26；[组织](https://github.com/zai-org)查到日期相关 plug-in 市场，无正式 release。 | 已检查 | 不把库更新时间当发布；GLM-5.4 本次不重复。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)模型条目查至 11-16/09，[论文目录](https://seed.bytedance.com/en/public_papers)新到旧第 1/14 页，另回查当日 [VeOmni 合入](https://github.com/ByteDance-Seed/VeOmni/pull/1466)和作者报告。 | 已检查 | 分开 11-24 合并、作者试验与更早设计 RFC；并非所有 CI 通过或后端默认切换。 |
| SRC-BAIDU-ERNIE | [官方博客](https://ernie.baidu.com/blog/zh/)最新三项跨到 11-11、11-09、11-05；定点 [ERNIE Release](https://github.com/PaddlePaddle/ERNIE/releases)。 | 已检查 | 未见此范围内的新正式 release，不据此断言全组织零提交。 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/)研究卡上沿 06-29、博客具名上沿 09-27；[MiMo-Code releases](https://github.com/XiaomiMiMo/MiMo-Code/releases)查过 11-13。 | 已检查 | 首页博客卡不用作事件日期；以对应原文和代码版本为准。 |
| SRC-MINIMAX | [英站](https://www.minimax.io/blog)前沿技术项 11-20、[中站](https://www.minimaxi.com/blog)11-10～11、Agent 技术前沿 11-05，回[安全信息入口](https://www.minimax.io/security-center/appeal)核 11-24 厂商更正。 | 已检查 | MiniApps 更新时间无对应 release；保留本窗厂商处置，不报为独立安全确认。 |
| SRC-ARXIV | [11-24 官方公告主题切片](../_sources/daily-20261125/DISCOVERY.md)覆盖 12 类 New / Cross / Replacement，核关键题摘、精确版本和少量必要的旧稿日期；来源主题以当日原榜页为止。 | 已检查 | 窄主题检索不是逐篇读完。Gossamer 的较早公开正文日待确认；撤回项不作证据。 |
| SRC-OPENREVIEW | 仅响应 [DisSparse 具名首稿日期](https://openreview.net/forum?id=zcxTKrFsxv)；取作者、标题、公开稿关联，不扩扫 open submissions。 | 已检查 | 更早同一核心稿；没有访问被停止的另一个 OpenReview 原件或替代入口。 |
| 表外：[Data-Juicer](https://github.com/datajuicer/data-juicer/releases/tag/v1.6.3) | 11-24 稳定发布对点 [#1184](https://github.com/datajuicer/data-juicer/pull/1184)及其回归示例，不扫组织历史。 | 已检查 | Piccolo 公告不重列已有模型；采用的事件只是过滤算子的稳定版本。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MiniMax 传递路径数据边界更正](https://www.minimax.io/blog/update-on-url-access-in-forwarded-api-requests-20261124) | 2026-11-24 | 安全相关定点深审：推理留存策略不能独自覆盖辅助处理的保留和回连；2 + 2 + 2 = 6 | 深入完成 | 仅报告：厂商对特定历史路径的事故与修复说明，不证明独立验收或路由协议全量合规。 |
| [Kimi Code CLI 2.7.3](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai%2Fkimi-code%402.7.3) | 2026-11-24 | 发布行为定点深审：会话引用的模型失效，历史仍可读而生成必须显式换绑；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84](../../../../books/part-07-agent/84-agent-platform.md) 的冷读、有效会话和交互资格分离；本日稳定版提供实例。 |
| [VeOmni × HyperParallel](https://github.com/ByteDance-Seed/VeOmni/pull/1466) | 2026-11-24 | 在 Ascend NPU 训练路径中分开暴露通信、物化拷贝与优化器成本；3 + 2 + 2 = 7 | 深入完成 | 仅报告：具体后端与拓扑的作者对照，跨模型差别不另设通用默认后端。 |
| [Data-Juicer v1.6.3](https://github.com/datajuicer/data-juicer/releases/tag/v1.6.3) | 2026-11-24 | 稳定版纠错定点深审：不同 benchmark 不能共用未绑定身份的去污染统计；2 + 2 + 2 = 6 | 深入完成 | 仅报告：显式键合同和既有缓存重用共存，不把新 key 当内容指纹或语义去污。 |
| [RefineKV](https://arxiv.org/html/2611.28171v1) | 2026-11-24 | 固定淘汰无法满足变化的 query；按簇的重要度与代表失真选择展开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch45 已有按摘要误差而非只按注意力质量选择；不把本论文局部误差界扩成端到端保证。 |
| [Feedback Shortcut](https://arxiv.org/html/2611.28227v1) | 2026-11-24 | 潜状态反馈令下个位置依赖深层结果；把近似反馈修正嵌入后续草稿的验证；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定反馈 Transformer 的近似路径，不替换 Ch48 的精确验证规则。 |
| [Grammar-as-a-Draft](https://arxiv.org/html/2611.28349v1) | 2026-11-24 | 重要修订：更早 PR 已公开机制；本窗补 FP32 分词辨析和混跑反证，不重复评分。 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#lossless-verification-是分布契约) 的字符串唯一与 token 路径唯一。 |
| [Contrastive On-Policy Distillation](https://arxiv.org/html/2611.28359v1) | 2026-11-24 | 弱模型不必作为正教师使用；以同学生前缀下三方的概率分歧构造双向监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告：是教师对照目标的一个实例，未证按整体成绩可普遍选教师。 |
| [Muted Distillation](https://arxiv.org/html/2611.28445v1) | 2026-11-24 | 把学生私有思考从教师条件中拿掉，仅监督可见行动和回答；2 + 2 + 2 = 6 | 标准完成 | 仅报告：在两个特定知识工作任务与教师上成立，未将截去思考等同于可靠行为。 |
| [abc index](https://arxiv.org/html/2611.28555v1) | 2026-11-24 | 学习稀疏检索的近似索引不总占优；硬窗口按词累加与块上界使精确分支在较大 top-k 可竞争；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定距离、量化、CPU和检索深度，不改变 Ch76 的端到端索引选择约束。 |
| [Exchangeable Self-Distillation](https://arxiv.org/html/2611.28638v1) | 2026-11-24 | 位置偏置可由数据顺序习得；把弹性位置与只看答案文档的教师配对；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch22/Ch76 的选位与读取不是同一问题，本次不扩写。 |
| [NoHairCache](https://arxiv.org/html/2611.29006v1) | 2026-11-24 | 用 attention 累积与 token age 的幂律把两类淘汰评分写为连续取舍；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限范围的校准迁移，不采全模型、全领域不变量。 |
| [ARC](https://arxiv.org/html/2611.29156v1) | 2026-11-24 | 同步 RL 的提前停止能改变训练人口；暂停与有界回补需同时检查效率与被接受样本分布；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#long-context-rl-先证明-state-lifetime再证明-gradient-boundary) 前的组暂停与恢复边界。 |
| [Position-Skipped Distillation](https://arxiv.org/pdf/2611.29664v1) | 2026-11-24 | 稀疏 indexer 可用短序列暴露长相对位置，分开 dense teacher 的序列成本与位置支持；2 + 2 + 2 = 6 | 标准完成 | 仅报告：位置范围与模型边界仍有限，不能等同长上下文训练。 |
| [Hopper 4-bit KV decode](https://arxiv.org/html/2611.30027v1) | 2026-11-24 | 重要修订：机制有早稿，本窗补强 FP8 kernel 基线与长上下文反例；不重复评分。 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#概率与-kv-低比特消费必须保持同一套单位) 的低位执行与强参照。 |
| [Post-Training Agents for Long-Document Reasoning](https://arxiv.org/html/2611.30090v1) | 2026-11-24 | 长文档任务的证据分散与图文输入改变训练/评测接口；同时追踪长度、可见证据与交付；2 + 2 + 2 = 6 | 标准完成 | 仅报告：联用特权蒸馏与 rubric RL 不是单组件因果对照。 |
| [Optical Context Compression](https://arxiv.org/html/2611.30130v1) | 2026-11-24 | 可 OCR 的图像输入仍能增加解码思考；应把可比输出费用与被取消的尝试纳入路由核算；3 + 2 + 2 = 7 | 深入完成 | 整合：`PLATFORM-COST` [Ch70](../../../../books/part-06-ai-infrastructure/70-cost.md#推理成本) 的输入、输出与回退费用。 |
| [PackLoop](https://arxiv.org/html/2611.30205v1) | 2026-11-24 | 并发循环模型成本以每个请求与循环层读 KV 的行计；在本来要读的行并进多个位置；2 + 2 + 2 = 6 | 标准完成 | 仅报告：是循环模型专用的行约束，不外推普通解码器。 |
| [Independently Distilled Memory and Retrieval Policies](https://arxiv.org/html/2611.30230v1) | 2026-11-24 | 独立训练的记忆写者、查询者能用共同接口组合，但模块成绩不决定组合成绩；2 + 2 + 2 = 6 | 标准完成 | 仅报告：交接验证原则保留，实验用户、写入语法与消费者均有限。 |
| [Near–Far Attention](https://arxiv.org/html/2611.30554v1) | 2026-11-24 | 把近区与远区的页排序证据分开，最后共用 token 预算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部二级 selector，不认证页淘汰或常驻变化。 |
| [Testing Quantized KV-Cache Maintenance](https://arxiv.org/html/2611.30720v1) | 2026-11-24 | 相同编码次数也会因重新分组而漂移；裁成当前可见前缀不等于恢复分支前编码状态；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#recurrent-state-也需要写回与回滚协议) 的裁切与历史恢复。 |
| [Tail-CRC](https://arxiv.org/html/2611.31065v1) | 2026-11-24 | 固定预算下把求解器与提交门分开，用独立校准控制边际错误提交；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不能继承到分布漂移或“已提交样本”的条件错误率。 |
| [LiveLoRA](https://arxiv.org/html/2611.31105v1) | 2026-11-24 | 冻结最终层的输入和 K/V 低秩基后，旧会话状态可按新版本重建，再原子发布下一 token 状态；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#跨-adapter-复用要分开语义近似与物理共享) 的受限精确迁移。 |
| [Corrective Prefix Attention](https://arxiv.org/html/2611.31112v1) | 2026-11-24 | 用候选对表把大部分块内依赖挪到并行准备，保留廉价串行选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：布局是草稿侧优化，不能把接受长度写成服务速度或把验证规则省掉。 |
| [TipSweep](https://arxiv.org/pdf/2611.31166v1) | 2026-11-24 | 跨可训练层数迁移学习率时，应区分更新累积精度而不是只记前反传 dtype；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测指数是受限 tuning 先验，不是直接可用的全深度公式。 |
| [RouteAudit v3](https://arxiv.org/html/2610.02808v3) | 2026-11-24 | 重要修订：原 v2 把部分净收益归于路由；v3 加同融合完整固定子集与零调用弃答，主价格下残差不再为正；不重复评分。 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#可复用状态的评估必须冻结-visibility--commit-boundary) 前的合法固定参照。 |
| [Delayed Consequences](https://arxiv.org/html/2611.28158v1) | 2026-11-24 | 用成对模拟、旧轨迹起点与可重放结果区分发现、持续行动和真实收益；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单类批发模拟的反事实诊断，不外推经营或跨环境泛化。 |
| [Attention Latent Feedback](https://arxiv.org/html/2611.31154v1) | 2026-11-24 | 当前浅层读取前一 token 的深层状态；训练两遍近似与服务的跨 token 状态不同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：新增架构实例，未确认与多 token 草稿或长上下文服务兼容。 |
| [Attention Temperature Confounds](https://arxiv.org/html/2611.31113v1) | 2026-11-24 | 归一化 gain 的更新精度会改变外推基线；默认温度不能单独归因结构优势；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#共同前提先验证目标距离上的位置有效性) 的默认基线、独立校准与实际更新。 |
| [Can Search Agents Correct Their Own Errors?](https://arxiv.org/html/2611.30243v1) | 2026-11-24 | 用金页置顶、证据直送和完成度定位 RAG 纠错失效；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定错误前置与 harness，保留阶段诊断而不照搬比例。 |
| [Where Do Fact-Checking Errors Arise?](https://arxiv.org/html/2611.29697v1) | 2026-11-24 | 证据进包后仍可被判决后规则推翻；用易发现与完整库区分检索和验证损失；2 + 2 + 2 = 6 | 标准完成 | 仅报告：selected store 特意降低发现难度，需另验完整库与后置规则。 |
| [Verifiable On-Policy Distillation](https://arxiv.org/html/2611.30325v1) | 2026-11-24 | 用验证器和教师方向的一致性调按 token 的密集目标，不是简单相加两项损失；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两组数学 teacher/student，非所有正确性信号可转为可用的反事实 token 奖励。 |
| [CCAMoE](https://arxiv.org/html/2611.28550v1) | 2026-11-24 | 显存受限时以已驻留专家产生近似草稿，并在 target 精确路径前准备缺失权重；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch48/54 的少并发、CPU offload 实例，不外推全 GPU 或并发。 |
| [IndexerStage](https://arxiv.org/html/2611.28625v1) | 2026-11-24 | 按层扫描完整 index 不要求全部层同时在服务 HBM；把常驻容量与按时到达分别准入；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md#扩展层级容量读取窗口与恢复) 已明确远端 K-index 分层预取、可复用 HBM staging 和共享 fabric 的 admission。 |
| [Controlled GPU Topology Comparison](https://arxiv.org/html/2611.29104v1) | 2026-11-24 | 同总设备与固定请求流条件下，阶段失衡可逆转 PD、PP 与复制的排序；3 + 2 + 2 = 7 | 深入完成 | 仅报告：只约束固定对称单机配置；Ch55 不据此否定弹性阶段容量。 |
| [Loop-PP](https://arxiv.org/html/2611.30581v1) | 2026-11-24 | 循环层共享参数但调用身份不同，调度 DAG 和通信匹配显式区分 recurrent step；3 + 2 + 2 = 7 | 深入完成 | 仅报告：固定 DAG/FIFO 通信语义下的实现，未证明弹性重配、任意拓扑可恢复。 |
| [TideSand](https://arxiv.org/html/2611.31118v1) | 2026-11-24 | 工具测量的空闲环境可暂存，但恢复有效性和工具时延读数须分别验证；3 + 2 + 2 = 7 | 深入完成 | 仅报告：受限回放测量机制，不延伸到安全隔离或线上任务吞吐。 |
| [GC-MoE K3](https://arxiv.org/html/2611.30542v1) | 2026-11-24 | 同卡共享 FFN 与路由/载荷用不同完成条件，并用有限队列重叠；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49 的设备侧调度实例，单层结果不能验证完整图。 |
| [CGSpec](https://arxiv.org/html/2611.30455v1) | 2026-11-24 | 端云草稿协调的 verify 优先级显式计入未来工作与 RTT；2 + 2 + 2 = 6 | 标准完成 | 仅报告：人工注入链路延迟，非真实 WAN/SLO。 |
| [HiPerfCC-KVCache](https://arxiv.org/html/2611.28702v1) | 2026-11-24 | 并行 stream 仍可因共享驱动状态等待；分开计量提交、分配和受保护状态回载；3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch54 的恢复资源冲突证据，不是安全或通用吞吐认证。 |
| [2-bit SRFT](https://arxiv.org/html/2611.29092v1) | 2026-11-24 | 使远区 Value 的归一化免独立 scale，与高精局部窗口分开读取和归一；2 + 2 + 2 = 6 | 标准完成 | 仅报告：填充的长缓存容量与真实长输入任务质量分开。 |
| [Fork-JEPA](https://arxiv.org/html/2611.28350v1) | 2026-11-24 | 被动日志不能核实没试过方向的动作响应；同一状态实测分叉可分离局部干预效果；3 + 2 + 3 = 8 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) 的行为支持与同状态实测配对。 |
| [Detecting Is Not Choosing](https://arxiv.org/html/2611.29553v1) | 2026-11-24 | pooled hazard 识别与同状态候选的安全排序可能分离；3 + 2 + 3 = 8 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#safety-envelope) 的跨状态检测与组内选择。 |
| [Agent or Retry?](https://arxiv.org/html/2611.28116v1) | 2026-11-24 | 加强单工具用同一判分器重试的基线，分出搜索预算与工具编排增量；3 + 2 + 2 = 7 | 深入完成 | 仅报告：不同论文比值不是统一实测，保留真实有增量的反例。 |
| [UNIFIED / aligned readouts](https://arxiv.org/html/2611.29064v1) | 2026-11-24 | 共享去噪、重构主干需要对齐序列接口和模式条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单域生成质量实验，未证明所有模式或运行时提速。 |
| [LoopQ](https://arxiv.org/html/2611.30178v1) | 2026-11-24 | 开环量化样本不含策略误差改变的下一批状态，按自身 rollout 补入校准；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不同环境和重复迭代可退，低位权重储存不等低位硬件执行。 |
| [Decomposed JEPAs v2](https://arxiv.org/html/2611.16639v2) | 2026-11-24 | 重要修订：对齐冗余上界扩至显式 PID 分解、充分性损失与成立条件；不重复评分。 | 深入完成 | 仅报告：保留等号反例；不采纳普遍坍缩、普遍信息保存或保证融合作用。 |
| [SpQt v2](https://arxiv.org/html/2511.04477v2) | 2026-11-24 | 重要修订：对照表明激活稀疏并不会按比例少读稠密分组权重；不重复评分。 | 深入完成 | 仅报告：用跨后端反证限定 Ch49 布局分支，不以提速覆盖质量退步。 |
| [Cascade v2](https://arxiv.org/html/2608.06557v2) | 2026-11-24 | 重要修订：加入积压计价、拒绝不了却可降级的等待队列和回填；不重复评分。 | 深入完成 | 仅报告：Ch56 中取数与重算选择仍依赖预测及模拟条件。 |
| [Energy per Successful Goal v3](https://arxiv.org/html/2605.22883v3) | 2026-11-24 | 重要修订：拆提交、完成和成功分母，以相同目标核对超时重试代价；不重复评分。 | 深入完成 | 仅报告：不把远端服务能耗等同客户端测量。 |
| [GDNShift v2](https://arxiv.org/pdf/2611.26153v2) | 2026-11-24 | 重要修订：新增纯 GDN 部署与混合 KV×GDN 路径矩阵，最优路径随联合状态变化；不重复评分。 | 深入完成 | 仅报告：离线事后挑出的上限不作为在线策略承诺。 |
| [Hyperion v3](https://arxiv.org/html/2511.14450v3) | 2026-11-24 | 重要修订：更强的 PD/调度参照压缩早期增益，增加中断突发控制；不重复评分。 | 深入完成 | 仅报告：不同切分和调度同时变化，不能分配单一因果。 |
| [ANOR](https://arxiv.org/html/2611.30417v1) | 2026-11-24 | 把稀疏选中但未缓存的计算交给数据所在端，而不只扩大 GPU Cache；2 + 2 + 2 = 6 | 标准完成 | 仅报告：候选状态分工可用作设计点，不认可通用 PNM 实测。 |
| [ProtoBridge](https://arxiv.org/html/2611.30191v1) | 2026-11-24 | 将集合通信估计接到包级因果与完成边界并以高成本模拟复核部分候选；2 + 2 + 2 = 6 | 标准完成 | 仅报告：区别实测校准与大集群推演。 |
| [Dynamic Datalog tool state](https://arxiv.org/pdf/2611.29709v1) | 2026-11-24 | 工具能更新事实或规则，并由引擎维护跨轮派生状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch78 的有界逻辑工具分支，不替代一般查询或 Agent 记忆。 |
| [Synapse](https://arxiv.org/html/2611.29901v1) | 2026-11-24 | 近数据编排以写回作为下游可消费边界，非仅搬运到另一层；2 + 2 + 2 = 6 | 标准完成 | 仅报告：用模拟辨分潜在取舍，不称硬件验证。 |
| [EdgeALM](https://arxiv.org/html/2611.30216v1) | 2026-11-24 | 音频负载以滚动播放缓冲达标而非文本峰值吞吐作为落地约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单 FPGA 和两模型，局部量化与延迟边界不普遍。 |
| [LIELLA](https://arxiv.org/html/2611.29343v1) | 2026-11-24 | 私有本地适配中的反向转置访问和正向梯度替代需分别结算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：光学误差及资源估算非多站测试或隐私证明。 |
| [EgoStudy](https://arxiv.org/html/2611.30490v1) | 2026-11-24 | 固定机器人数据比较人类视角数据增量后，腕部平移和手指动作的迁移分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测架构与训练配方不能排序整个 VLA/WAM 家族。 |
| [Latent Transition Geometry](https://arxiv.org/html/2611.30064v1) | 2026-11-24 | 守住中心预测而缩放候选动作间的非仿射响应，将模型误差和规划排序分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部响应诊断不替代新动作支持或真实世界动力学。 |
| [Classifier-Free Guidance in AR Image Models](https://arxiv.org/html/2611.29002v1) | 2026-11-24 | 条件/非条件分支的共享重复信号可与图像纹理差分区分，以此试探复用边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：浅层分析与少数模型不证明普遍无需第二分支。 |
| [FlowMap Distillation of AR Video](https://arxiv.org/html/2611.31164v1) | 2026-11-24 | 分开学生滚动偏离与运动区域的难学流场，分别修改监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测长片段和生成基准不证明消除漂移、交互真实或生产效率。 |

## 4. 证据与知识整合

### [MiniMax 传递路径数据边界更正](https://www.minimax.io/blog/update-on-url-access-in-forwarded-api-requests-20261124)

11-24 供应商说明区分主推理和独立的安全监测。声明部分请求中派生记录引发推理结束后的非预期外连，即使请求带零留存约定也受影响；适用工程边界是将「保留」「外发」「下游访问」作为独立可检查的承诺，而不从主推理请求日志没有正文推出全部侧路径同样受限。供应商称已关闭、核验并清理已识别的路径，未给独立审计或者任意产品和协议的合规证明。上游转发方较早说明与本日供应商整改是不同事件。正文不复述触发方法、目标选择或任何复现实验；Ch72 不据此批准当前供应商安全性。

### [Kimi Code CLI 2.7.3](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai%2Fkimi-code%402.7.3)

正式包的 UTC 11-23 16:30 对应 11-24 北京自然日，和官方 changelog 相符。[#5212 变更与测试](https://github.com/MoonshotAI/kimi-code/pull/5212/files)显示旧别名失效不再阻止读历史；服务不替用户使用默认模型，不重写存量记录，返回 typed `model.not_configured`，需要用户主动选择并在成功后恢复交互。Desktop 同修复只算一族。Ch84 既有冷读/重放论证已明确当前交互资格不明应保留只读历史，本版本不改该长期结论。

### [VeOmni × HyperParallel](https://github.com/ByteDance-Seed/VeOmni/pull/1466)

11-24 合入 `cc1681b` 将依赖和后端引入为非默认选择，[作者当天实验](https://gist.github.com/Cui-yshoho/3fbbe7ae1a626b5c6baaac81e0d07126)分别切 FSDP 和优化器。相同配置内可看复制、暴露通信和整步差异；不同模型中 Flash-Next 长输入收益收窄且存在额外显存，不能将 Qwen3.5 对照复制过去。相同模型在 16/64 卡分别用 GBS16/64、合成多模态数据及有限训练步，不能称固定总量扩展或训练收敛；短确定性比较不替代 checkpoint、长跑、失败恢复或发布验证。只报告当前后端路径。

### [Data-Juicer v1.6.3](https://github.com/datajuicer/data-juicer/releases/tag/v1.6.3)

11-24 稳定版收进 [#1184](https://github.com/datajuicer/data-juicer/pull/1184) 较早合并的纠错。对同样本依次使用 A/B 过滤时，B 若误读 A 的比例可通过本应过滤的完全重合样本；修订让调用者分别传入统计 key，保留既有默认。源码/回归用例只证这类键分隔与精确重合，不自动给数据来源绑定语料指纹、不判断语义污染或安全性，也未独立执行分布式测试。

### [RefineKV](https://arxiv.org/html/2611.28171v1)

v1 §3–5 将所有簇先由代表计算注意力，再以近似质量和失真决定展开原 K/V；不是永久清除低频 token。阈值改变原始行读取和摘要误差的平衡，单 head 输出界不推出层间传播或任务准确率；§7 也指出混合状态并未逐簇重新打分。Ch45 已区分高 attention mass 与最值得精读的块，不将此界扩成生产门槛。

### [Feedback Shortcut](https://arxiv.org/html/2611.28227v1)

v1 §2–4 把上一位置的顶层状态改为低成本 stand-in 的投影，随后在未来验证调用内使用 newly available 前驱状态纠正既有位置。将主干适配替代状态和额外训练映射分开做消融；两种所测规模的 BPB 与速度可对比，论文明确算法仍不精确且未测大尺度。只依据此说明何处失去经典 verifier 前提。

### [Grammar-as-a-Draft](https://arxiv.org/html/2611.28349v1)

[官方原 PR](https://github.com/vllm-project/vllm-torchtpu/pull/3321) 11-15 已公开 v0.33.0 试验路径，包括规范分词、直接接受和 TPU 数据，不把机制重新认作首发。11-24 v1 §5.4 的 FP32 reference 与按输出比较将这一差异和 BF16 调度近并列区分：字符唯一不推出 token 唯一，直接选规范 token 路径后下游状态可能分叉。§5.6 的结构化/自由文本混跑另付同步和自由文本 TPOT；独立 Rust 路径和按输出比较是这次新增证据，不从有效字符推采样等价或任务准确率。

### [Contrastive On-Policy Distillation](https://arxiv.org/html/2611.28359v1)

v1 §3.1–3.3 在学生生成的前缀上，取学生候选列表里被强弱教师在足够 margin 下夹住的 token，将正、负分歧分别监督；弱模型不是单独蒸馏教师。§4 的数学、指令和拒答对照支持所测组合的改进，不把理想化概率解释当具体 reasoning 步骤的因果真值。

### [Muted Distillation](https://arxiv.org/html/2611.28445v1)

v1 §2.2–2.3 比较教师延续学生私有思考与空 thinking block 的条件，学生自身仍读到自己思考；蒸馏损失施于可见尾部。§3–4 在 OfficeQA Pro 与 SpreadsheetBench 报告准确率和每 episode 输出长度；这一目标改变可能减少对学生推理序列的依从，不证明隐藏思考改善通用正确性或工具安全。

### [abc index](https://arxiv.org/html/2611.28555v1)

v1 §3–4 用文档 ID 硬窗口使分数组合留在片上高速缓存，再用块分数上界提前裁剪；packing 版本压缩 postings。§6 对四种 MS MARCO learned sparse 表示分开核对精确和近似索引；精确是就既定索引打分及权重编码、并列口径而言，不是无损原模型或证据正确性。较小 k 时近似分支仍可能较快；不把单索引吞吐当 RAG 后端 SLO。

### [Exchangeable Self-Distillation](https://arxiv.org/html/2611.28638v1)

v1 §3.2–3.3 将答案文档槽位均匀采样，把难负例打散；教师只看答案文档并给出冻结模型生成的输出。训练需知道哪个文档含答案，主设置还筛掉教师不对齐答案的样本。§4 同 prompt 比较平均与最差槽位，受控 LoRA 中最差位置收益比均值更稳定；不等于线上排序先验不再有用。

### [NoHairCache](https://arxiv.org/html/2611.29006v1)

v1 §3 给累计注意力乘随 age 衰减的评分；指数为零是累积信号，趋极端时接近保最近项，StreamingLLM 的 sink 是额外规则。§4 校准自 WikiText 并在 PG19/arXiv 验证 PPL，四选一 QA 的逐格差异不显著；所测小模型不能认证跨域指数对长尾任务不变。

### [ARC](https://arxiv.org/html/2611.29156v1)

v1 §3.1–3.3 对已产生部分证据的 group 动态判断是否继续，朴素提前停掉会选择性改变 accepted population；不确定组进入有界可恢复池而非永久删除。§3.2.4、§5 标记采样策略版本，设计上屏蔽仍保留的旧策略部分前缀；作者报告实际两个在线配置未出现该部分前缀，仅单测覆盖掩码路径，已完成样本仍可能跨版本。§4 的同目标组数在线消融比较吞吐、被保留长度和质量，先停不回补的偏置比完整 ARC 明显；这不是保留所有组或严格单策略的证明。

### [Position-Skipped Distillation](https://arxiv.org/pdf/2611.29664v1)

v1 §3–5 只让实际 token 序列保持短，将跳跃的位置编号同时交给冻结 dense teacher 与学生 indexer。比较位置范围、机制和 positional compression；附录 J 的 DeepSeek-V2-Lite 跨范围结果和 Llama 的反侧说明该办法主要省训练开销，不授任意长位置外推。选择器 key 的低比特 scan 是独立结果，不由蒸馏结论认证端到端收益。

### [Hopper 4-bit KV decode](https://arxiv.org/html/2611.30027v1)

[11-22 可公开的原稿快照](https://github.com/thomaszhang2661/kv4-hopper/blob/1a56fdfa25dd15ce3d2cb6505f6d34e78e45cca7/paper/main.tex)已有指令发射诊断、cache writer 调布局、寄存器反量化和 TMA 双缓冲。本窗 [差分](https://github.com/thomaszhang2661/kv4-hopper/compare/1a56fdfa25dd15ce3d2cb6505f6d34e78e45cca7...f09e2d31)与 arXiv v1 §§6–8 加更强的 FA4 原生 FP8 参照，限定原 FP8 prefill 差异来自 kernel/配置，不是位宽本身；也补长历史针题质量退步。算子、整轮、B1 和长输入分别看，不从仓库实验推当前 vLLM 新能力或生产 SLO。

### [Post-Training Agents for Long-Document Reasoning](https://arxiv.org/html/2611.30090v1)

v1 §3–5 针对专业文档组合分散证据与图像评测，缺标准答案时以 rubric 定义任务；先由同 checkpoint 在特权反馈下给采样 token 打分，再做多轮可核 rubric RL。训练文本与评测文字加选页图并不相同；§6 行为轨迹是案例分析，固定域与开放 GDPval 的奖励也不是同一指标。只作长文档评价方案实例。

### [Optical Context Compression](https://arxiv.org/html/2611.30130v1)

v1 §2–4 将输入节省与输出增量按各自价格权重比较，保留负担转移；OCR 恢复与将转录重新作为文本输入的对照说明，字面不可恢复不足以解释全部输出增量，在高压缩下仍可能丢信息。§5 的图像到文字回退付已用输出和重启成本，延迟由单并发测得的流拼接且不含取消/重派成本，不是在线多并发实测。已将诊断和回退计费边界补入 Ch70。

### [PackLoop](https://arxiv.org/html/2611.30205v1)

v1 §3–4 说明循环层虽共享权重但各轮是不同 KV，原 wavefront 在并发下把不同未来位置展开成不同读行；改为在已有读行内打包，并使失效单元不提交。§4.4 的 exact/FP32 同运行参照须和 §5 Ouro BF16、GPU、闭环负载的实测分开；结果依赖吸收额外 position 的算子边际成本与 admission，不是所有等形状 BF16 实现的逐位承诺。

### [Independently Distilled Memory and Retrieval Policies](https://arxiv.org/html/2611.30230v1)

v1 §2 分别蒸馏写入与顺序检索操作，接同一冻结答题器，再用交叉换模块消融测试组合作用。§3.2 的 LongMemEval 子集只有三名用户，另有 PersonaMem-v2 配置；解除下游训练也不解除 memory schema、历史口径与答题器相容性。没有在线长期状态演化与跨组织授权的证据。

### [Near–Far Attention](https://arxiv.org/html/2611.30554v1)

v1 §III 先给 prefill 区域门和共享低维特征，再近区用 mean key、远区用 min/max 页分数，汇合之后按公共预算精选 token。§IV 的 GQA、MLA、LongBench 与 RULER 覆盖不同但非等价人群；质量与实际 decode 要计 selector 读写，不能由忽略某区就推状态可回收。

### [Testing Quantized KV-Cache Maintenance](https://arxiv.org/html/2611.30720v1)

v1 §II–III 固定再编码次数对照同形重编与 repeat-select，定位 HQQ 不同 axis 的 group membership 变化，而非单靠次数。§IV-E/F 分开测当前 prefix view、branch flush 后的旧历史恢复、以及完整 checkpoint；前者修好仍可能改变下个消费者的 logits。证据只及固定 codec、shape、模型与实验样本，不能估计线上故障率，且拒绝测试的 logits 差异未必改变 greedy token。

### [Tail-CRC](https://arxiv.org/html/2611.31065v1)

v1 §3 用 binary correctness 先适配硬预算，然后冻结求解器、decoder 与 verifier，对单条输出答案 span 的上尾 surprise 设提交门槛；§3.4 控制的是来自可交换总体的新问题族的一次边际错误提交概率，不保证给定某一族或已经提交条件下的错误率。§5/7 较长预算下保守 native decoding 仍能竞争，不把两个数学基准的选点变成通用风险保证。

### [LiveLoRA](https://arxiv.org/html/2611.31105v1)

v1 §3.1–3.4 冻结 final block 之前及 K/V adapter 下投影，保存 base projection 与低秩坐标；发生版本变化后重建全历史 final-block K/V，重算最新 token 后在同一提交点发布 adapter、缓存与 logits。若期间会话前缀变化则拒绝候选。等价定理要求唯一跨 token 隐状态是 KV、确定性、固定前缀/位置及精确算术；§5–6 独采小模型实测，不证任意多层 LoRA、任意并行或已可生产。

### [Corrective Prefix Attention](https://arxiv.org/html/2611.31112v1)

v1 §3.2–3.5 让未来位置从候选短名单读取之前位置已选候选，通过并行预计算两两影响把串行步骤限于表计算；验证仍由 target 处理，greedy 与 sampling 各依赖自己的验证口径。§4–5 在 Qwen3/Ascend 的 draft width 取舍说明更多接受位置并不总降低延迟；不证明任意硬件、未知输入/输出和 SLO。

### [TipSweep](https://arxiv.org/pdf/2611.31166v1)

v1 §3–5 对同底座与数据分别扫描 BF16 直接累积及 FP32 master；有效舍入改变可施加更新，尾部代理层试验可提议较便宜的候选学习率。Appendix E 将 cache build 与每个代理 trial 分开，prototype 的收益不含最终全深度训练；这些指数依赖优化设置，阶段与范围不一致时仍需重新校准。

### [RouteAudit v3](https://arxiv.org/html/2610.02808v3)

同一 arXiv 家族 11-24 Replacement。[v2 摘要](https://arxiv.org/abs/2610.02808v2)仍报告特定协议下正路由差额；v3 §3–6 补齐固定目录的所有子集和合法零调用选项，在同一候选、融合、计费和质量评估下比较。主价格下测试家族的观测包络不超过固定参照，不等于已证明静态占优：后验 oracle 仍未排除有意义余量，多比较功效与包络覆盖也不足。仅及缓存 GSM8K、同源小模型与离线路由；不能把它当在线 RL、实时价格或并发性能结论。

### [Delayed Consequences](https://arxiv.org/html/2611.28158v1)

v1 §3/5 将记录诊断、迟到前做出行动、以及最终结果作不同读数；训练从可恢复的旧营业状态继续，不照抄完整轨迹。§8 的任务是受控批发模拟，留出单个企业条件；改善承诺行为不证明净利润提升。保留为对长期行动评价与回放起点的受限实例。

### [Attention Latent Feedback](https://arxiv.org/html/2611.31154v1)

v1 §3.3 用两遍 Jacobi 训练近似非线性跨 token 依赖，decode 可直接读取完整前一个 token 的各子层，不等于 prefill 已精确递推。§4/6 采用从已训 checkpoint 分支的标准残差、最后层反馈和 ALF 及固定深度窗口对照；缓存额外状态和多层读取是模型生命周期成本，不能把少量 FLOPs 当线上 decode 保证。

### [Attention Temperature Confounds](https://arxiv.org/html/2611.31113v1)

v1 §3.2 的温度在 QK 归一化后施加，按独立校准窗口、长度和模型选择；不同于采样温度。§4 对照 BF16 直接更新、解冻增益与原 FP32 master 设定，检查训练中 gain 是否真的离开初值；调温使一些名义结构优势消失，NTK-aware 正对照仍保有部分收益。模型尺度、部分种子数量和验证人口有限，不能据此取消长上下文结构研究或把某一温度写进部署默认。

### [Can Search Agents Correct Their Own Errors?](https://arxiv.org/html/2611.30243v1)

v1 §3.6/5 把金页置顶、普通片段和决定性片段分别作为干预；置顶仍需模型打开，直接给片段后也可能因继续搜寻耗尽预算未交答案。§7 指出注入的自答错误、固定语料与金答案字符串不是复杂多跳充分性声明，现场应另验可见性、纠正与最终交付。

### [Where Do Fact-Checking Errors Arise?](https://arxiv.org/html/2611.29697v1)

v1 §3–5 逐段跟踪参考证据入库、取到、交给 judge、以及验证后是否保留判决。selected store 由标注构造，增加控制轮次不必增加可得证据；完整 store 则可能在发现阶段先失分。后置规则能在证据已达时改变最终标签；§6.4 的单主模型、有限重复和不同来源真值粒度限制横向比较。

### [Verifiable On-Policy Distillation](https://arxiv.org/html/2611.30325v1)

v1 方法把 verifier 的采样信号投影到教师隐式奖励方向，再在词表上进行条件平均以减少单样本方差；依赖可获取教师分布而不是由一条正确轨迹给所有 token 打独立真值。§5–6 两组 teacher/student 的数学对照有限，数据、答题长度与教师相容性变化仍要重验。

### [CCAMoE](https://arxiv.org/html/2611.28550v1)

v1 §3.3–3.5 用 target 已驻留的部分专家产生草稿，并用提示安排 CPU 专家预取；最终验证仍用完整原路由。§5.1–5.4 的两套本地单 GPU（分别 RTX 4090 与 RTX 3080）、batch 1 的 CPU offload 设置中，热缓存和 graph replay／预取各有影响，单做 eager draft 可反慢，未验证线上多并发或隔离全 GPU 基线。

### [IndexerStage](https://arxiv.org/html/2611.28625v1)

v1 §2–3 将完成写入的旧层 indexer keys 放在辅助设备，服务设备使用逐层双缓冲拉取，写入活跃层另留本地；单层完整扫描未变。§5 中静态 staging 在小批增加 TPOT，调大批后才取得吞吐增量；按容量与传输完成时间联合 admission 可避免只看 HBM 的队列拥塞。后备 H800 另占资源，变体写回路径也变，不能当同 GPU-hour 或任意 fabric 对照。

### [Controlled GPU Topology Comparison](https://arxiv.org/html/2611.29104v1)

v1 §§III–VI 在相同单 VM 四张 A100 和同一 Qwen3/SGLang 到达流比较多种部署。固定对称的 PD 分池受 phase imbalance；适中长输入时 PP 有较好 TTFT，但流量变化后混合路线或副本才占优。固定的设备、工作负载、无跨主机不允许外推，弹性和非对称配置仍是共存分支。

### [Loop-PP](https://arxiv.org/html/2611.30581v1)

v1 §§3–4 将 stage、重复调用轮次、microbatch、方向作为调度身份，参数 owner 不因展开变多；计算走合法的 DAG，静态 P2P 序列另做匹配。匹配方案依赖节点有进展及已知通信顺序，不是任意乱序网络的容错；30B 的较细 PP 分段可使单段计算不足以盖住循环间等待，容量能放下更大模型不等于同配吞吐总改善。

### [TideSand](https://arxiv.org/html/2611.31118v1)

v1 §§4–7 在工具调用边界安排 CPU 测量环境，回收无活动的本地状态，另验可恢复的环境和记录工具耗时。六组记录负载的对照仅覆盖该回放、Graviton3 与固定工具，不视为任意 live Agent 的带宽、隔离、外部副作用回滚或用户工作流 SLO。

### [GC-MoE K3](https://arxiv.org/html/2611.30542v1)

v1 §§3–5 以不同的 ready 条件通知路由载荷和共享 FFN，有限 ring 通过生产/消费 epoch 复用。GB200 的单层合成 replay 中可以减少部分等待；历史 vLLM 曲线使用不同 PyTorch，不并入匹配结果；并行 replay 也不能共用同一个工作区。

### [CGSpec](https://arxiv.org/html/2611.30455v1)

v1 §§III–VI 将预估剩余工作和网络时间加入验证调度，并用截断分布差异另定结构草稿大小。成对实验用相同设备和 draft pairs、注入链路延迟；更多客户端草稿与较短队列之间有取舍，真实 WAN 波动与质量边界尚未受测。

### [HiPerfCC-KVCache](https://arxiv.org/html/2611.28702v1)

v1 §§4–6 将驱动层的串行访问限制与 GPU stream 的可并行性分开，管理分配生存期、提交批量和状态恢复调度。H200 和 RTX PRO 6000 的不同任务拐点不一致，恢复主导情形仍显著弱于关闭机密执行后的参照；不授信任、安全或跨设备泛化结论。

### [2-bit SRFT](https://arxiv.org/html/2611.29092v1)

v1 §§II–V 令远区 Value 具有单位 RMS（均方根），该区不加相对偏置；保留近区 BF16 的局部偏置和 sink，分路读出后再正确合并。压缩远区仍是有损。实测 1M 槽是填充生成容量计时，不是完成过 1M 文本质量测试；短 WikiText 和 ≤32K 单针题不补这一缺口，不把仅远区有效位宽报作全缓存。

### [Fork-JEPA](https://arxiv.org/html/2611.28350v1)

v1 §3/附录的局部线性反例只说明只在行为方向取样会混淆动作项与公共状态项。模拟器恢复同一个状态，分别执行可核动作并对预测响应差进行监督，约束的是已测动作支集；§4 Table 2/4 的实测、假想分叉与若干环境对照支持增量，单独 lookback 在一个环境也更强。不能把成对模拟数据宣称任意真实世界反事实或普遍动力学辨识。

### [Detecting Is Not Choosing](https://arxiv.org/html/2611.29553v1)

v1 §§2–5 对比 pooled risk、每个当前状态下多个动作的排序、以及实际选择结果。只读 state 的分数也能达到高 pooled AUROC，不能在同一 state 区分动作；按有竞争候选的状态分组和做扰动比以上游 pooled 分数签发选择更接近实际。模拟器中扰动显著影响排序并混有后备策略效果，部分成功率受损，不能对实机安全作保证。

### [Agent or Retry?](https://arxiv.org/html/2611.28116v1)

v1 §§3–5 使同一个工具能拿同类判分反馈并按相同最大生成预算重试，以避免把 best-of-N 的收益都归给控制回路。作者检查四个官方评价实例，部分效应可由这一基线解释；也留有 GenEval 2 的质量及有编排路线的作者估算成本反例。相同生成上限不等实测成本匹配；跨文章硬件、solver 与部分样本未重跑，不作为等成本或普遍无用的结论。

### [UNIFIED / aligned readouts](https://arxiv.org/html/2611.29064v1)

v1 §§4.1–4.3 在 ImageNet-1K 的配对设计中对齐编码、重构和去噪特征为共享序列，保留 mode 条件。未经处理的共享读出使重构变差，即使生成近似；排查接口对齐比笼统地要求共享参数更能说明变化。只及所测模型、训练与分辨率，不承诺运行时间。

### [LoopQ](https://arxiv.org/html/2611.30178v1)

v1 §3/Table 1/附录 A 以量化 policy 自己生成的 rollout 给校准增加闭环漂移样本，再验 readout；第二轮可退，其他环境静态优于只换样本的配置。Jetson 示例把低位储存权重读成 int8 后走 W8A8 底层，不是原生 2-bit 算术或完整现场质量签发。

### [Decomposed JEPAs v2](https://arxiv.org/html/2611.16639v2)

[v1](https://arxiv.org/abs/2611.16639v1)已有精确对齐与冗余比较；v2 §2/附录 A 新引入潜在状态条件独立和局部编码器下的分解。四个信息组成项同时保持须联合与边际充分性差额都为零，且采用由目标与各源边缘关系确定的 PID（如所述 I_min 或 BROJA）。不能把作者坍缩措辞用于边界等号：当共享项系数为零，保留共享分量可以和常量表示同目标值；总量保持也不意味着每种融合法都能正确读取。只保留分解及适用条件，不采用争议外推。

### [SpQt v2](https://arxiv.org/html/2511.04477v2)

§§2/6 的新增读取对照显示，现有分组下共有权重块仍会因至少一个 active column 被带进来； stock skip 在所测设备上反而慢。改排连续列再均衡工作，但稀疏选点损失部分任务质量；硬件和布局、模型/量化、人群与有效字节必须同口径，不能以较大稀疏率作为部署阈值。

### [Cascade v2](https://arxiv.org/html/2608.06557v2)

相对 v1，§IV/C–D 对入队顺序加 backlog 加权，降级仍保留排队，并用可用预约回填；同时按搬运和重算等待选择路径。§V 的实现和 profile 不等于 Vidur 规模模拟得到实机 SLO，长短任务之间重新分配时须验公平，相对改进受弱基线影响。

### [Energy per Successful Goal v3](https://arxiv.org/html/2605.22883v3)

v2 已经有成功分母和重试放大；v3 §§3–5/7 将同一能耗分子下的提交、完成、成功三个分母显式并列，无成功时成功单位费用未定义。新增 §7.3 的 GB10/Mistral 成对强制超时实验对比近乎稳定的每次调用与变化的每目标费用。远端 NIM 只计客户端字段，不能补造成完整服务能耗。

### [GDNShift v2](https://arxiv.org/pdf/2611.26153v2)

v1 已有两个纯 GDN 部署和初步 hybrid；v2 §§4–6 加第三个纯 GDN 双 GPU 位置、预先指定的反向 host 留出，以及九种完整混合 KV×GDN 路径。§6.1–6.2 固定版本和 token frontier 检查联合排序，并不支持各自选最快再拼起来。纯 GDN 的前瞻性选择、混合路径的事后重放与放宽计算等价分别是三件事；未展示生产故障和异构副本恢复。

### [Hyperion v3](https://arxiv.org/html/2511.14450v3)

§V.B 加入更强的 PD-WRR、CP-JSQ 与人工突发。相对于早期 pipeline 基线的优势不能直接移给新对照；切分与派发均有变化，不能将全部差额归给一种调度。链路与请求模型为受控，未量真实开放服务。

### [ANOR](https://arxiv.org/html/2611.30417v1)

§§4–6 将 GPU 拥有的热页与近数据设备的完整历史分开，选中的 miss 就地读算，以刷新调整后续热读而非本轮正确性。校准服务并发同时受到 PNM 算力瓶颈和 GPU 容量限制；只适用于提案所用平台与模拟，不能套在普通 CXL 设备上。

### [ProtoBridge](https://arxiv.org/html/2611.30191v1)

§§III–VI 将集体通信操作拆成可串接的数据包、链路和完成规则；快估计先筛选，ns-3 深化有歧义路径。对 H200 和 C500 的局部实测校准和大规模 GB200 模拟有不同证明范围；不能把后者视为真实设备或没有拥塞误差。

### [Dynamic Datalog tool state](https://arxiv.org/pdf/2611.29709v1)

正文 pp.2–7 让递增 engine 消费规则或事实 delta，避免只记有变化的输入而沿用过时派生结果。三张知识图的限量问答中某小模型配对查询更快，另一个模型在稳定数据用 SQL 也能竞争；未证比通用逻辑引擎快。使用时仍需保有安全、可界定的规则接口和一致版本。

### [Synapse](https://arxiv.org/html/2611.29901v1)

v1 把 HBM/HBF 拆成状态驻留和可编排读写路径，依赖的结果完成写回后才供其他工作消费。H100 profile 加定长模拟，与被动 HBF 的能耗、磨损和延迟比较是设计建模，不能声称量产硬件上已跑通。

### [EdgeALM](https://arxiv.org/html/2611.30216v1)

v1 语音/语言系统分开卷积和矩阵执行，再调内存搬运；U50 的物理路由限制分区并行。Table 11/14 将量化质量、实测板级运行和滚动音频缓冲分开，某些模型可实时并不等于文本峰值可预测任意音频服务 SLO。

### [LIELLA](https://arxiv.org/html/2611.29343v1)

§§3–6 中本地适配以流式读取冻结权重减少驻留，但精确反向需支付转置读取和 activation；仅前向的估计用更多求值换取近似梯度。光学扰动及端侧账本为仿真或估算，不能认证端到端能耗或隐私。

### [EgoStudy](https://arxiv.org/html/2611.30490v1)

§3–4 保持机器人池及暴露量固定，改变可见人类数据与配准。离线动作误差须按平移、旋转与手指拆分并另看 RoboCasa 闭环；平移改善更稳定，细粒度动作没有统一规律。默认 VLA/WAM 的 backbone 与配方并不等同，仅说明相同机器人预算下的限域趋势。

### [Latent Transition Geometry](https://arxiv.org/html/2611.30064v1)

§3–6 的冻结模型干预在 CEM proposal 均值处维持原预测，只改非仿射部分对不同候选的区分，随后比较 elite 与闭环。当曲率更强时，终点总体更靠近，不同任务的目标方向却可能得到不同程度保留；过强不一定好。此为特定状态/规划器的诊断，不是所有 latent 一步拟合的因果解释。

### [Classifier-Free Guidance in AR Image Models](https://arxiv.org/html/2611.29002v1)

§4 区分两路共同的前 token 重复倾向与差分中较强纹理；§5 是简化分布和浅层训练分析，不是所有生成模型的语义定理。§6/Appendix A.5 在选定中间层做的重用仅转移部分注意力计算，不证明端到端延迟等比例下降或条件/无条件 logits 可以原样混用。

### [FlowMap Distillation of AR Video](https://arxiv.org/html/2611.31164v1)

§4–5 用近似学生偏移的支路帮助教师纠偏，再对难学的运动区域加不同引导，区别时序误差与区域局部流场。受控消融固定每块函数调用次数，对照有限教师/采样预算；沿教师轨迹的蒸馏依旧保留一部分长时偏移，基准接近不能当任意时序稳定或等成本证明。

## 5. 缺口与下一步

**本窗终态保留项：不用于正面证据、Books、无遗漏断言或性能/安全保证。仅在下列条件满足后定点重开。**

- [Gossamer v1](https://arxiv.org/abs/2611.29497v1)：arXiv 当窗可见，[官方 MICRO 程序](https://mail.microarch.hosting.acm.org/micro59/program/)却给出同核心的更早会议线索，[同名 DOI](https://doi.org/10.1109/MICRO67795.2026.00030)直接正文未读得；录取/报告不证明首份公开全文日期，也不能断言 arXiv 才首公开。若取得出版带日期正文或带公开时间的作者原稿，只重开其日期和实质差额。
- Google 和 Meta 的年表、置顶及搜索都不是 11-24 独立论文切片；只接受可列目标日相关题名和日期的 [Google Pubs](https://research.google/pubs/)、[DeepMind](https://deepmind.google/research/publications/) 或 [Meta 目录](https://ai.meta.com/results/?content_types%5B0%5D=publication)快照，或可用的当日具名原件。不得以这次定点查询断言机构未发布论文。此前按用户要求停查的 Google/OpenReview 材料不请求替代，仅在明确恢复后重开。
- [Qwen Research 入口](https://qwenlm.github.io/)的更新列表动态、未取得可枚举同期日期；官方代码和发布记录的覆盖不能代替研究目录。接受目标日的原站日期列表、作者技术稿或可复查的同期镜像；届时只查该入口差额。
- 腾讯混元按用户指令不访问研究页或替代入口；本窗没有此源的覆盖结论，不以候选缺失推定零发布。只在用户明确解除停查后定点恢复。

## 6. 复核

复核者：`/root/nov25_day_independent`（非作者）；首批准入校准与必要证据前审由相应非作者完成。
结论：通过

独立复核覆盖 62 个候选、12 类当日官方公告切片、四项外部发布/作者事件，以及范围外、既有身份和重要修订信号的分层代表抽查（至少 8 个普通/争议样本，见[发现记录](../_sources/daily-20261125/DISCOVERY.md)；非整榜复读）。纠正了跨日标签、Harness 与两项早稿关系、SRFT 量化分区、CCAMoE 设备条件及重要修订的版本差额。读回 9 个章节的 10 个实际改动及两项已有覆盖，保留撤回与确切来源缺口边界。本次自动运行未启动跨模型复核。

V3 格式与一致性、42 项报告窗口回归测试、内部链接/锚点及 `git diff --check` 通过；语义验收以上述独立检查为准。
