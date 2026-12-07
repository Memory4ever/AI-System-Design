# Weekly Research — 2026-W08

**规范：** V3
**窗口：** 2026-02-15 ～ 2026-02-21
**窗口说明：** 2026-11-22 增量恢复；旧档 02-16～02-22 的候选、日期、证据与分数冻结；本轮差额按当前七个北京时间自然日判断。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T16:37:03+08:00

## 1. 结论

本周值得保留的增量是**不要把两个不同的计量边界混成一个**。并行 Agent 会话的活跃时间按人日去重，仍不是无 AI 反事实或真实生产率；一批请求可以在同一个窗口收集，却必须按模型身份拆开执行；模型架构与缓存格式也必须经过实际配置和 kernel 支持检查，不能从发布号、GPU 世代或缓存 dtype 单独推断。RynnBrain 1.0 补回的是精确原报告；在视频上指出哪一帧的哪个区域，是可复核的中间条件，不是物理动作批准。

[旧档](./_sources/LEGACY_ARCHIVE.md)保留全部 23 个原候选和旧审阅，不重复评分，不继承旧 Gate。[七份已验日报](./_sources/DAILY_REUSE.md)的 436 个原表链接行不等于当前新增或去重家族数。当前补充 5 个可核家族事件：4 项深入、1 项标准；METR 的计时口径整合于 Ch66、1 项具体已有覆盖、3 项仅报告。未运行模型、代码、部署或 benchmark。

## 2. 来源覆盖

日频复用只引用[七份 Daily 自然日及原实际停点](./_sources/DAILY_REUSE.md)；周频精确入口、原日期和按需触发见[补查证据](./_sources/SUPPLEMENT_20261122.md)。到期来源有缺口不传递为候选已审，也不等零事件。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用七日报 Research/RSS 原切片、EVMbench/First Proof 原处置 | 受阻 | RSS 不是完整目录；First Proof 精确原新增附录与范围不扩大 |
| SRC-ANTHROPIC | 复用 Research 日期、02-17 Sonnet 发布和 02-18 autonomy 方法等原范围 | 受阻 | 现网页后来修改，不提供当日系统卡条款或首版统计 |
| SRC-GOOGLE-AI | 复用 Blog/RSS 和 Publications 的日期/主题窄切片及 MapTrace 身份 | 受阻 | Publications 历史日级段不由博客证明 |
| SRC-META-AI | 复用官方动态入口、可读页及限窗补检 | 受阻 | 历史日期切片不足；空页不是零 |
| SRC-QWEN | 复用旧 Blog/迁移入口、Qwen3.5 具名代码与日期 | 受阻 | 当时技术页版本证据缺失；后到当前模型说明不代初版 |
| SRC-DEEPSEEK | 复用 Research/更新日志与具名日期分界 | 受阻 | 当前主页不复原当时历史研究目录 |
| SRC-MOONSHOT | 复用 Platform Blog、官方仓库具名处置 | 受阻 | Blog 止于 2025 年；不拿 repo updated 当首公开 |
| SRC-TENCENT-HUNYUAN | 仅保持本地七日报旧证指针、本轮不补读停止源 | 受阻 | 指令停止；没有增量覆盖判断 |
| SRC-ZAI | 复用 GLM-5 首发布、精确 v1 和 02-21 后收录终点 | 已检查 | 官网页面收录和库适配是独立事件，不移动旧日期 |
| SRC-BYTEDANCE-SEED | 复用 type1/type2 主题目录、locale 和相邻日期字段 | 受阻 | 目录 total 与返回不同；旧 Blog/隐藏项不冒充已审 |
| SRC-BAIDU-ERNIE | 复用中文技术 Blog 第一页 02-06 及后续跨窗 | 已检查 | 仅原留存范围 |
| SRC-XIAOMI-MIMO | 复用 Paper 时间片、具名原审阅证据 | 受阻 | 无日期 Blog 不能从 Paper 补全 |
| SRC-MINIMAX | 复用英中 Blog 原日期及 Agent Tech 有限页 | 受阻 | 历史 Agent Tech 目录仍缺；不由当前单稿推零 |
| SRC-ARXIV | 复用原四主题/补类标题、期刊日界和逐日身份；仅具名 RynnBrain、DreamZero 定点补核 | 受阻 | 非完整历史批次、早稿/date/撤回等不改变原保留 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 03-11→02-04；官方 Changelog 03-12→02-04 | 已检查 | 窄技术目录，非全站 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 精选页；[Latest 第 5 页](https://allenai.org/research?o=36) 当前官方日期切片 02-25→02-13，未见 02-15～21 项，另做有界官网补检 | 受阻 | Latest 可见切片不替代 Papers 的独立连续日期段 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 03-03→11-25；Blog 02-24→01-15 | 已检查 | 只按公开可见卡 |
| SRC-PHYSICAL-INTELLIGENCE | 继承停止，无新访问、替代入口或代理 | 受阻 | 正常访问与授权原件未恢复 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 03-03→01-21；News 有 02-18 资金 | 已检查 | 资金没有相应新增系统机制 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 仅三原公告跨窗 | 已检查 | 未披露研发不从宣传推断 |
| SRC-REFLECTION-AI | [注册 Blog](https://reflection.ai/blog) 2026-10-05→2025-08-09，Newsroom 停止 | 受阻 | Blog 只证其自身范围 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 官方公开启动 03-10 | 不适用 | 本窗不以创始人个人作品替组织 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 八项，05-11→2025-10-27 | 已检查 | 只按当期保留研究目录 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 03-16→02-10 Lab→01-01 | 已检查 | 不按普通提交作正式发布 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 02-24→02-19/16→01-23 | 已检查 | 两个窗内经营条目不构成模型或训练新证据 |
| SRC-RECURSIVE | [Recent Stories/Updates](https://recursive.com/updates) 最早可见机构研究 06-11 | 已检查 | 不从后来历史叙述追未披露研究 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 02-28→01-28；Publications 精选补界 | 已检查 | Updates 日界不代表全部论文 |
| SRC-SAND-AI | [MagiAttention](https://github.com/SandAI-org/MagiAttention/releases) 第 1 页 10 项 02-28→2025-11-19；MAGI-1 原 Releases | 已检查 | 未把旧 empty release 当无开发 |
| SRC-EVERMIND | [Blog](https://evermind.ai/blogs) 03-18→01-05，EverOS 第 3 页最早 06-06 | 已检查 | 论文与软件分开计 |
| SRC-METR | [Research](https://metr.org/research/) 02-24→01-29，Notes 02-19→02-17→02-13，Updates 02-17→01-29 | 已检查 | 02-17 transcript 方法为有限内部样本；02-24 不提前 |
| SRC-PYTORCH | Release 第 1 页 v2.11.0→v2.10.0，见原字段 | 已检查 | 仅公开 release |
| SRC-MEGATRON-LM | Release 第 2 页 Core v0.16.0→v0.15.3 | 已检查 | 不以随后公告给本周修复 |
| SRC-DEEPSPEED | Release 第 2 页 v0.18.7→v0.18.6 | 已检查 | 旧 Feb12 UTC = 02-13 BJT，窗前 |
| SRC-VERL | Release 第 1 页 v0.7.1→v0.7.0 | 已检查 | 不扫全年普通 PR |
| SRC-VLLM | Release 第 3 页 v0.16.0→v0.15.1 | 已检查 | 只证窗界两侧正式版 |
| SRC-SGLANG | Release 第 2/3 页 v0.5.9→v0.5.8／gateway 边；具名旧 #19137 | 已检查 | 旧 roadmap 只支持计划信号 |
| SRC-TRITON-LANGUAGE | Release 第 1 页 v3.7.0→v3.6.0 | 已检查 | kernel language，不比较同名服务产品 |
| SRC-FLASHINFER | PyPI 历史 + GitHub v0.6.4 及具名兼容修复 | 受阻 | 稳定版已核，夜构未到且 #2477 exact PR 超时；不引申其性能 |
| SRC-NCCL | Release 第 2 页 v2.29.7-1→v2.29.3-1 | 已检查 | 不扩已往补丁的 liveness 范围 |
| SRC-HF-TRANSFORMERS | Release 第 5 页 v5.3.0→v5.2.0→v5.1.0；#43876 | 已检查 | 不授所有模型或运行时的兼容矩阵 |
| SRC-KSERVE | Release 第 2 页 v0.17.0-rc0→v0.16.0 | 已检查 | 区分 RC 与稳定版 |
| SRC-RAY | Release 第 2 页 2.54.0→2.53.0；#59334 原说明与维护者澄清 | 已检查 | 封装层不等 token scheduler 或生产 SLO |
| SRC-MCP | 协议 Release 第 1 页 9 项 2026-07-28-RC→2025-11-25 | 已检查 | SDK schema bridge 不重复归规范 |
| SRC-OPENREVIEW | 复用 02-17、02-20 Daily 具名早稿访问保留；无新读取 | 受阻 | 必须由当时可信原件证公开日期，不重试受限入口 |
| SRC-LLM-D | [依赖 #821](https://github.com/llm-d/llm-d/issues/821) 02-20 与官方 v0.5.0 | 已检查 | 上游观察不是 downstream 新功能或构建 |
| SRC-LLAMA-CPP | [维护者联合公告](https://huggingface.co/blog/ggml-joins-hf) 02-20，定点核 Technical focus | 已检查 | 暂无通用转换实现，以经营/未来方向关闭 |
| 表外：[NVIDIA Dynamo](https://docs.nvidia.com/dynamo/latest/reference/releases) | 旧工程缺口定点核 02-11→03-04，另 02-13 UTC Helm-only | 已检查 | 不由 Helm 修订补造本窗 engine release |
| 表外：[RynnBrain 作者原档](https://github.com/alibaba-damo-academy/RynnBrain#news) | 具名 Daily 日期差额，1.0 正文与 02-09 权重/代码分层 | 已检查 | 作者日期级，不推到精确时刻或初版本档 |

## 3. 候选与判断

只列本轮差额；旧档与已验 Daily 的同身份不重复评分，确立首发日才作为新事件。范围外及未能定日的材料分开保留。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [METR：Analyzing coding agent transcripts to upper bound productivity gains](https://metr.org/notes/2026-02-17-exploratory-transcript-analysis-for-estimating-time-savings-from-coding-agents/) | 2026-02-17 | 会话活跃时间不能直接加总成人力投入，按人日取并集与无 AI 估计分账。2 + 2 + 3 = 7 | 深入完成 | 整合 — `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从可观测结果到可发布结论还需要识别与证明边界)，实际正文和末注已写，非写作者回读 |
| [RynnBrain: Open Embodied Foundation Models v1](https://arxiv.org/html/2602.14979v1) | 2026-02-17 | 文本推理显式插入帧/区域定位，把视频证据指向与动作许可分离。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，已有时间语义、目标/waypoint 提案与实际控制回执分责 |
| [Transformers v5.2.0](https://github.com/huggingface/transformers/releases/tag/v5.2.0) | 2026-02-17 | 模块转换不应把派生模型的默认层型覆盖为父类，模型支持须核实际配置。2 + 2 + 1 = 5 | 深入完成 | 仅报告：稳定版本的具体配置纠错，不改通用 MoE 论证 |
| [Ray v2.54.0](https://github.com/ray-project/ray/releases/tag/ray-2.54.0) | 2026-02-19 | 同一个收集窗口内按 model ID 拆出执行小批，修复 multiplexing 的批兼容。2 + 2 + 2 = 6 | 深入完成 | 仅报告：Serve 封装层已有通用兼容原则；不由该版本改写 token 迭代调度 |
| [FlashInfer v0.6.4](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.4) | 2026-02-19 | Hopper BF16 Q/FP8 KV 条件下自动选路回落 FA2，cache 与 query dtype 联合约束 backend。2 + 2 + 1 = 5 | 深入完成 | 仅报告：精确版本的 dispatch 兼容事实，无普遍性能或质量命题 |

## 4. 证据与知识整合

### [METR：Analyzing coding agent transcripts to upper bound productivity gains](https://metr.org/notes/2026-02-17-exploratory-transcript-analysis-for-estimating-time-savings-from-coding-agents/)

Methodology/Validation/Limitations：7 名 METR 技术人员 2026 年 1 月的 5,305 条 Claude Code 轨迹；带人工输入的 10 分钟格按人日取并集，重叠会话只计一次。这只估活跃交互，不含会话外工作，也不把等待与设备忙时计成人时。无 AI 分子是 GPT-5 读取压缩轨迹/保留的代码 diff 后对净成功工作耗时的估计；34 个校准样本是人的估计，不是真正对照用时，常有 2～3 倍误差，不能完全辨识跨会话重试、放弃及成功标准。AI 让人选择不同的任务，参照通用工程师可能遗漏人员专长，工作产出的价值也不与估计工时成正比。并行使用与该比率同向仅为观察，其他任务的改善甚至可使全工作产出超过这个所谓上界。区别于旧档的 autonomy 时长，新增的是评价的**聚合单位与反事实证据**。[Ch66 现文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从可观测结果到可发布结论还需要识别与证明边界)已增加一段及来源注，非写作者 `w08_recover` 核对了实际段落、前接 OBS/EXP/SIM、后接 propensity 与 LLM surrogate、精度改句及末注；未复制效应倍数。

### [RynnBrain: Open Embodied Foundation Models v1](https://arxiv.org/html/2602.14979v1)

作者 News 公开日为 02-17，早先 02-09 权重/代码是另一事件。§2.1 复用 Qwen3-VL 架构，§4 的 CoP 让文本推理在相关时点带入视频像素位置/区域；冷启动提案的文字实体及定位需教师制备，后续奖励针对任务的图像标注/轨迹代理，不是连续物理真值。§6.5 Table 5 所比为打开 reasoning 的模型在 affordance/area/trajectory 的离线代理结果，没有严格控制基座/数据/训练预算来单独归因 CoP，也不证明人机交互或机器人闭环。§5.2 的具名 Planning、§5.3 VLA 是不同后训练与执行环节。Ch26 的 D3D-VLP 条件串联、当前帧的目标像素与 depth/pose 回投、以及低层真实回执已覆盖“显式定位提案不能当执行”的命题；不迁入后版或复制排行榜。

### [Transformers v5.2.0](https://github.com/huggingface/transformers/releases/tag/v5.2.0)

[修复 #43876](https://github.com/huggingface/transformers/pull/43876) Summary/Validation 指明 `GlmMoeDsaConfig` 的模块转换曾内联父类初始化，用父类「首层 dense，其后 sparse」覆盖子类的「前三层 dense，其后 sparse」默认配置。修复保存子类默认，不是改变 GLM-5 论文机制，也不代表所有显式配置、checkpoint、转换后的服务权重均不受版本迁移影响。发布按 GitHub UTC 02-16 18:55:53 折算 BJT 02-17；PR 更早，二者不是两次新机制。版本化配置纠错支撑在具体模型转换/装载验收中核实际层图；不采与首次公开、产物等价或运行性能有关的外推。

### [Ray v2.54.0](https://github.com/ray-project/ray/releases/tag/ray-2.54.0)

Ray Serve Release 中的 [#59334](https://github.com/ray-project/ray/pull/59334) 确认 `@serve.batch` 的 multiplex batching：先对所有 model ID 共享的到达窗等到最大 batch 或 timeout，再拆成每个同模型的小批；不是每个模型独立等满、不是将异模型放进同一次执行。维护者用收集上限 8 后拆成 1/4/3 澄清；它是封装正确性的示例而非线上性能样本。合并 2025-12，稳定发行是 02-19 BJT。Ray Data 的对象存储在途输出预估、TaskConsumer 的 broker 队列 scaling 是另外的作用域，不给该修正加性能背书。Ch46 既有执行兼容性先于合批资源预算；这一增强保留版本/封装差异，不写成 LLM token 级 continuous batching 的新原理。

### [FlashInfer v0.6.4](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.4)

Release 与 [#2536](https://github.com/flashinfer-ai/flashinfer/pull/2536) 作者说明核实：在 Hopper、BF16 Q、FP8 KV cache、backend=auto 的组合，选 FA2 而非不支持该组合的 FA3。这里是 dispatch eligibility 的保守回落，不是转换 KV 格式、推广任意混合精度或提供端到端 SLO；PR 更早合并，02-19 稳定版交付单列。参数、支持矩阵和调用路径要绑定具体版本；本轮未核运行。Skip-Softmax 仅 release 可见、对应原 PR 未取得，未采用其近似质量、通用精度或加速机制。已有 dtype、模型和执行路径兼容性主线无需按版本加一段。

## 5. 缺口与下一步

无本窗尚可执行的普通待办。来源和材料的本窗终态保留项如下，不支持正面证据、Books、无遗漏断言或性能/安全保证。

- [七个 Daily §5](./_sources/DAILY_REUSE.md) 的历史目录与精确日期/合法版本缺段保留：取得相同家族的正式公告、当时作者可读首稿/勘误或可核日级目录后只重开对应身份/事件。旧 Anthropic autonomy 引用只支持旧方法的有限读法，需 02-18 初版或明确改订差额才能复用初版统计；Opus/Sonnet 卡、First Proof 及 arXiv 正文争议保持原来证据/范围，旧已验层不重扫。
- DreamZero 首公开日尚缺直接公告、可界定日期的同版作者发布，或满足规则的精确联合原件；旧日期指针不改，不给新日期。OpenReview 论坛早稿停在原独立限制，等待授权的原始日期材料，不重试或绕行。
- Ai2 Papers 连续历史日期、FlashInfer 早期夜构与 #2477 原件没有恢复。分别等官方日期切片/足够版本原件、正规归档或该 PR 版本的 test/方法。Hunyuan、Physical Intelligence、Reflection Newsroom 的停止继续生效；仅在收到合法可核原件且仍在授权范围内时定点重开，不拿其他源无命中替代。
- 窗外：Mistral 02-04 Voxtral 及其不同版本、Dynamo 02-13 UTC Helm-only、SGLang 02-24 稳定版、METR 02-24 实验设计和 RynnBrain 1.1 不在本周差额。旧约束、已验模型或消费者保持原处置。

## 6. 复核

复核者：`/root`（非本报告研究作者）；Ch66 实际写入由非写入者 `/root/w08_recover` 回读。

结论：通过

独立确认七个日报补窗、日级/周频目录分工、旧档 23 项冻结和五个新增家族的证据及处置。核对实际官方 release 与具名变更：区分 FlashInfer 精确回落条件、Ray 全局收集与同模型执行、Transformers 派生配置默认值；核对 RynnBrain 作者原档的 1.0 报告/权重分日及精确论文的离线代理边界，和 METR 人日时间并集与模型反事实。按有界来源核 Ai2 Latest 相邻条目、经营公告和 GGML 尚未交付的方向；修正 FlashInfer 已知兼容性涉及的必要审阅深度，未扩大到整份发行。保留原待外部来源的具体重开条件；机器校验另行，不代替语义验收。
