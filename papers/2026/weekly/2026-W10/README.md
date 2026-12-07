# Weekly Research — 2026-W10

**规范：** V3
**窗口：** 2026-03-01 ～ 2026-03-07
**窗口说明：** 按 2026-11-22 授权保留旧档 03-02～03-08 的候选、日期及原评分；新增仅按当前七个北京时间自然日判断。原小时窗材料不搬移、不重复评分。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T16:49:23+08:00

## 1. 结论

这周最值得保留的是**同一训练样本可以给教师和生成学生不同的可见信息**。Self-Flow 不再事先准备外部教师表示，让 EMA 教师看同一样本的较清晰视图，学生在不改变单个 token 噪声边缘分布的条件下从较清晰 token 中取上下文。代价转成训练期的教师状态、额外前向和对齐，而不是免费取得语义表示。这个受限机制已写入 Ch24。

推理工程的共同教训是**把兼容与失败当作执行契约**：vLLM 的远端 KV 加载默认由重算转为显式失败；Transformers 的模型覆盖方法仍接收完整序列、基础方法才按长度切片；FlashInfer 的架构守卫和打包产物要同时兼容。它们不证明端到端吞吐、训练速度或上线 SLO。

[七份已验 Daily](./_sources/DAILY_REUSE.md) 原样复用，[36 个旧评分行与原证据](./_sources/LEGACY_ARCHIVE.md) 在冻结档中，不重复入选。本轮新增 8 个家族，7 项深入、1 项标准审阅；Ch24 一处整合、一项具体已有覆盖、6 项仅报告。未亲自运行训练、推理、部署或 benchmark。

## 2. 来源覆盖

各日报的实际窗口、原目录切片和 §5 限制见 [Daily 复用](./_sources/DAILY_REUSE.md)；相邻发行和机构页的实际停点在[补查记录](./_sources/SUPPLEMENT_20261122.md)。检索或覆盖缺口不可用另一来源的阴性结果抵销。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用日频 Research 与具名 GPT-5.4、Descript 日期／原卡 | 受阻 | 历史索引切片和具体版本限制按各日报 §5 |
| SRC-ANTHROPIC | 复用 Research、Alignment 与具名 BrowseComp 日期 | 受阻 | Abstractive 仅具月份级官页，缺同一事件的日级公开证据 |
| SRC-GOOGLE-AI | 复用 DeepMind 原公开邻段、Research March 目录与 Gemini 具名原件 | 受阻 | Pub 历史日级、部分归档切片不能由 RSS／Blog 代证 |
| SRC-META-AI | 复用 Research 壳与窄域主题补检 | 受阻 | 无必要历史日期切片，不记零命中 |
| SRC-QWEN | 复用旧 Blog/动态目录及具名 Code 更正 | 受阻 | 现 API 返回不完整，不能代原史 |
| SRC-DEEPSEEK | 复用 Research 可见段与官方更新现存切片 | 受阻 | 隐藏 News/API 不由可见配置证明 |
| SRC-MOONSHOT | 复用 Platform Blog 与具名官方仓库结果 | 受阻 | 有限目录不授隐藏日期段完整，不拿 repo 状态当公告 |
| SRC-TENCENT-HUNYUAN | 只指向原七日报本地记录，本轮不补查 | 受阻 | 停止继续生效；无新访问、替代或转交 |
| SRC-ZAI | 复用已经实际检查的 Research 与具名发布/状态 | 已检查 | 仅原日报可见段，收录日不是新首发 |
| SRC-BYTEDANCE-SEED | 复用 Blog/论文 API 两种 locale 与原题摘 | 受阻 | 未覆盖 Blog 和历史分页，不用宽库存替代 |
| SRC-BAIDU-ERNIE | 复用官方中文技术 Blog 及仓库可见范围 | 已检查 | 仅原有范围 |
| SRC-XIAOMI-MIMO | 复用八张可见 paper 卡与 Blog 检查 | 受阻 | Blog 无日期的 More/历史段未恢复 |
| SRC-MINIMAX | 复用英文/中文主 Blog、旧 Agent Tech 原记录 | 受阻 | 历史 Tech Blog 目标日期切片 |
| SRC-ARXIV | 复用原日级主题检索、具名题摘/状态、已成立的日期；BFL/Ai2 仅核精确对应原件 | 受阻 | 保留 §5 各家族未决日期、撤回或版本边界；不做全分类重搜 |
| SRC-MISTRAL | News 03-11→02-04，Changelog 03-12→02-04 | 已检查 | 只限主线相关的可见目录 |
| SRC-AI2 | Papers 精选页、March newsletter、03-05 Olmo Hybrid 正文 | 受阻 | 精选／公告不证明 Papers 的连续日期段 |
| SRC-BLACK-FOREST-LABS | Research 03-03 Self-Flow、Blog 相邻卡及作者正文 | 已检查 | 作者日级不捏造精确时刻；arXiv 是单独发布渠道 |
| SRC-PHYSICAL-INTELLIGENCE | 继承停止，无新请求 | 受阻 | 不用其他入口替代 |
| SRC-WORLD-LABS | 04-14 Spark → 03-03 3D as code → 01-21 API | 已检查 | 概念文非实现或对照 |
| SRC-SSI | Updates 三则公告跨窗 | 已检查 | 无未披露机制推断 |
| SRC-REFLECTION-AI | 独立的注册 Blog 相邻技术卡；不查 Newsroom | 受阻 | Blog 只覆盖其自身，Newsroom 停止 |
| SRC-AMI-LABS | 官方公开启动 03-10 | 不适用 | 组织启动在窗后 |
| SRC-THINKING-MACHINES | Connectionism 可见八条研究卡跨窗 | 已检查 | 只查公开技术流 |
| SRC-PRIME-INTELLECT | Blog 03-16 合作→02-10 Lab | 已检查 | 不把普通提交当正式发布 |
| SRC-SAKANA-AI | Blog March–February 邻段，主线具名补检 | 已检查 | 经营/领域应用没有新的技术证据 |
| SRC-RECURSIVE | Recent Stories/Updates 可见最早技术稿 06-11 | 已检查 | 只按当时组织的公开技术内容 |
| SRC-MIND-LAB | Updates 02-28 条目向上核日期、Publications 精选 | 已检查 | 精选范围，不称全量论文目录 |
| SRC-SAND-AI | MagiAttention v1.1.1→v1.1.0；MAGI-1 Releases | 已检查 | 非所有 Git 提交或私有开发 |
| SRC-EVERMIND | Blog 03-18→01-05；EverOS 最早可见正式软件版 06-06 | 已检查 | 研究和版本分开 |
| SRC-METR | Research／Notes／Updates；定点核 03-03 CLI 分析及后更 | 已检查 | 两次探索不提供独立、匹配的评估证据 |
| SRC-PYTORCH | p1 v2.11.0→v2.10.0 | 已检查 | 不含 nightly |
| SRC-MEGATRON-LM | p2 core_v0.16.1→core_v0.16.0 | 已检查 | 不扩普通提交或后到说明 |
| SRC-DEEPSPEED | p2 v0.18.8→v0.18.7→v0.18.6；核 #7832 精确代码 | 已检查 | 仅一个稳定版交付事件 |
| SRC-VERL | p1 v0.7.1→v0.7.0 | 已检查 | 不扩普通提交 |
| SRC-VLLM | p3 v0.17.1→v0.17.0→v0.16.0；核 #34896 及精确 tag | 已检查 | 不外推全部 connector/backend |
| SRC-SGLANG | p2/3 v0.5.10rc0→v0.5.9 和独立 gateway | 已检查 | 不混合推理与网关 tag |
| SRC-TRITON-LANGUAGE | p1 v3.7.0→v3.6.0 | 已检查 | 非推理服务器 |
| SRC-FLASHINFER | PyPI stable 与 GitHub v0.6.5，SM121 两个具名 PR | 已检查 | 不扫 nightly 或宣称全 kernel 兼容 |
| SRC-NCCL | p2 v2.30.3-1→v2.29.7-1 | 已检查 | 窗外相邻版本不迁入 |
| SRC-HF-TRANSFORMERS | p5 v5.3.0→v5.2.0；核发布与精确生成代码 | 已检查 | 同一库版本，不替代各模型回归 |
| SRC-KSERVE | p2 v0.17.0 RC0→窗外 RC1/稳定版；#4839 | 已检查 | RC 无生产保证 |
| SRC-RAY | p2 2.54.1→2.54.0 | 已检查 | 不扩普通提交 |
| SRC-MCP | 协议 p1 2026-07-28-RC→2025-11-25 | 已检查 | 非 SDK 与桥接 |
| SRC-TENSORRT-LLM | Dynamo 兼容跟踪触发；官方 release 指明上游 v1.3.0rc3 与 #11247 | 受阻 | 所依赖的精确上游 PR 原件未恢复，不采用其内部机制 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases/tag/v0.9.1) | 旧档工程缺口，定点核 0.9.1 公告与依赖说明 | 已检查 | 不把启用测试说成测试已通过 |

## 3. 候选与判断

只列当前补查新增家族；关系相近的库发布与模型公开不是同一事件。同一家族的测试、补丁或后续论文不重复计数。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Self-Flow：Self-Supervised Flow Matching](https://bfl.ai/techblog/self-flow/index.html) | 2026-03-03 | 依赖外部表示教师 → 同一样本的不对称噪声与 EMA 自教师 → 对齐目标改由生成训练内部提供。3 + 2 + 2 = 7 | 深入完成 | 整合 — `MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从瞬时-velocity-到区间-map缺的是哪份信息) 该节前实际写入，已独立回读 |
| [FlashInfer v0.6.5](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.5) | 2026-03-04 | SM121 能用同族 kernel 仍可能被守卫排除、或缺打包 AOT 产物；分开验证选路与分发。2 + 2 + 1 = 5 | 深入完成 | 仅报告 — 明确版本的兼容补齐，非新 kernel 或普遍性能机制 |
| [Ai2 Olmo Hybrid 公开说明](https://allenai.org/blog/olmohybrid) | 2026-03-05 | 将大部分 sliding-window attention 换为 Gated DeltaNet，保留周期性全注意力；把混合架构的选择带进同目标训练 token 对照。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `MODEL-LONG-CONTEXT`，[Ch22](../../../../books/part-02-model/22-long-context.md) 已有同家族数据效率和预算／配置边界 |
| [Transformers v5.3.0](https://github.com/huggingface/transformers/releases/tag/v5.3.0) | 2026-03-05 | 不以 `cache_position` 推基础切片，但要保模型覆盖函数接收的完整序列与显式下一段长度。2 + 2 + 1 = 5 | 深入完成 | 仅报告 — 特定生成 API 及行为迁移，不改变通用 KV 布局 |
| [Dynamo v0.9.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.9.1) | 2026-03-05 | 更换上游 TRT-LLM 预发布依赖后移除下游 KVBM workaround、重启相应测试；兼容需绑定配对版本。2 + 2 + 1 = 5 | 深入完成 | 仅报告 — 依赖配对纠正，不推断上游内部修复或已测性能 |
| [DeepSpeed v0.18.7](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.7) | 2026-03-06 | ZeRO 临时聚合的参数写入由静默不一致风险转为显式检查，并在稳定版交付。2 + 2 + 1 = 5 | 深入完成 | 仅报告 — 稳定版交付纠错；不重复采用 W05 具名 PR 的机制 |
| [vLLM v0.17.0](https://github.com/vllm-project/vllm/releases/tag/v0.17.0) | 2026-03-07 | 分离推理的 KV 加载由默认重算改为默认失败；显式保留重算策略，从而把恢复成本与请求终态纳入验收。2 + 2 + 1 = 5 | 深入完成 | 仅报告 — 具体版本默认值；Ch55/67 的通用恢复和观测分责不改 |
| [KServe v0.17.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.17.0-rc0) | 2026-03-07 | 暂停时保留声明对象而协调删除受管 workload/router/scheduler，把服务对象保留与停止执行分开。2 + 2 + 2 = 6 | 深入完成 | 仅报告 — RC 中的具体操作合约；不新授请求级 drain 语义 |

## 4. 证据与知识整合

### [Self-Flow：Self-Supervised Flow Matching](https://bfl.ai/techblog/self-flow/index.html)

正式 Research 卡日期为 03-03；[arXiv exact v1](https://arxiv.org/html/2603.06507v1) §§3.3–3.4 是相同方法的后续精确可读版本，不将其提交日倒填。训练从同一分布抽两个时刻，随机选位置用较高噪声，其余用较低噪声；学生保留 flow 目标并对齐 EMA 教师较深层的特征，教师只看较低噪声的均一序列。两个学生噪声来源留住每位置的边缘分布，不要求 token 之间的联合分布不变。图 2(b) 中仅双时刻调度的改善有限，图 11 中去掉对齐损失退步更明显，窄化第二时刻或替换对齐指标也会退；图像控制实验、层选择与时刻安排不证明全部模态或全部训练开销同降。

Ch24 的旧段已讨论外部教师对齐，本次实写同源较清晰噪声视图与 EMA 自教师这一训练分支，保留旧基线和额外状态、前向、对齐代价。Ch23 的已有频谱衰减 codec 分支同时改变 latent/重建目标，不能替代本次固定表示下的噪声可见性；两章各有 owner。非写入者回读实际段落、两侧和 Review note，无实现复现。

### [FlashInfer v0.6.5](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.5)

[#2631](https://github.com/flashinfer-ai/flashinfer/pull/2631) 把 SM121 纳入相关 SM120 架构守卫；[#2654](https://github.com/flashinfer-ai/flashinfer/pull/2654) 作者的 AOT 前后列表表明该目标原只预制了 FP4 量化模块中的对应条目，而相关 fused MoE／GEMM／FP4 GEMM 模块缺席；修正把对应内核纳入预编译名单。同族实现并不等于轮子里已存在该目标的 AOT 产物。验收要分别看设备资格、分发包里的实际模块与运行时能否编译或调度；本次没有设备验证，也不把清单差额等价为所有设备的冷启动收益。

### [Ai2 Olmo Hybrid 公开说明](https://allenai.org/blog/olmohybrid)

Architecture 与 Controlled Studies：用三个 Gated DeltaNet 接一个全注意力子层的重复结构，替换原 Olmo 3 大部分 sliding-window attention；1B 和 7B 对比及约 6T-token 路线提供受限数据效率证据。按同目标比较 token 用量不同于匹配 wall-clock、硬件、kernel 或完整后训练成本；官方完整论文 [§5](https://arxiv.org/html/2604.03444v1#S5.SS1) 是较晚的补充证据，且训练形状、recipe 与部分任务反侧限定归因。Ch22 已明确包含同家族同设计的搭配、固定预算／同目标两种比较和部分 held-out、代码／QA 反退，不重复写。

### [Transformers v5.3.0](https://github.com/huggingface/transformers/releases/tag/v5.3.0)

Release 的 Generation 总述写了切片，但也列出了 #44226 保持完整 `input_ids`；在 [精确 v5.3.0 `generation/utils.py`](https://github.com/huggingface/transformers/blob/v5.3.0/src/transformers/generation/utils.py#L461) 核基类及 `_sample` 调用，调用端传完整 `input_ids` 与独立 `next_sequence_length`，基础方法视该长度切末段并按有效长度处理对应输入。正文兼容注仍照顾某些旧远端实现使用的 `cache_position`，因此不是“所有模型彻底删除此字段”或“调用端预切后才交覆盖方法”。[#44130](https://github.com/huggingface/transformers/pull/44130) 与 tag 源限定了变化证据；模型自定义覆盖、首段 embeddings、多模态位置输入仍需各自回归。

### [Dynamo v0.9.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.9.1)

维护者的相同版本说明明确 TRT-LLM v1.3.0rc1→rc3，取消因上游行为而保留的 KVBM 分离服务 workaround，并重新启用 TRT-LLM+KVBM 测试。v0.9.1 是 Dynamo 发行，依赖自身仍是 RC，二者不同。必要证据只采用明确公开的版本配对、删除和测试恢复；没有取得上游 PR 指明内部修复，未主张性能或所有配置兼容，不把测试回到计划视为通过。

### [DeepSpeed v0.18.7](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.7)

稳定 release 清单含 #7832；精确 tag 的 [`GatheredParameters.__enter__ / __exit__`](https://github.com/deepspeedai/DeepSpeed/blob/v0.18.7/deepspeed/runtime/zero/partition_parameters.py#L2328) 只在无 `modifier_rank` 且启用 `enable_sanity_checks` 时检测存储指针／PyTorch 版本变化，在已初始化组内用 MAX 汇总；退出仍重分片，再报告违规。有意写入时应指定可广播的 modifier rank。不是全内容校验、任意跨 rank 错误检测或事务回滚，不覆盖可能不改变这两种元数据的写入。W05 已核更早 PR/纠错，现有 Ch41 已承载外部参数的写入／广播语义，本周只记 03-06 稳定制品落点。

### [vLLM v0.17.0](https://github.com/vllm-project/vllm/releases/tag/v0.17.0)

维护者 [#34896](https://github.com/vllm-project/vllm/pull/34896) 说明默认重算可能让 P/D 配错仍返回，但传输问题只表现为性能恶化。b31e932 的 [KVTransferConfig](https://github.com/vllm-project/vllm/blob/v0.17.0/vllm/config/kv_transfer.py) 与 [scheduler](https://github.com/vllm-project/vllm/blob/v0.17.0/vllm/v1/core/sched/scheduler.py) 确认 `fail` 为默认，显式 `recompute` 仍可按请求重排并补算失败块。版本选择在 transport 问题上转移 fail/recover 的默认策略；监控应区分被恢复的请求和满足 SLO 的请求，后者不是维护者实验结论。Ch55 已解释交接数据就绪和恢复路径，Ch67 已区分传输、语义与重试结果；不把本次版本事实移入书稿。Runner V2 并行与 ModelState 仅是本版发布说明的第二条范围提示，不用来推出默认启用或性能。

### [KServe v0.17.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.17.0-rc0)

[#4839](https://github.com/kserve/kserve/pull/4839) 与 RC0 清单交叉确认：`serving.kserve.io/stop` 标注使协调器删除受管工作负载、router、scheduler，但保持 LLMInferenceService CR 并使用 Stopped conditions；作者涉及单/多节点、TLS 协调和 stop/restart 测试。和删 CR 不同，和只把一组副本数置零也不同。该发布改变允许的编排状态，故深入核此受影响链，而不遍历无关 PR。证据不保证请求 drain、活动流何时中止或外部挂载由谁删除；Ch53 已明确 controller 条件与请求 drain 分工，本次只记 RC0 的精确行为，不以 03-14 BJT 的稳定版状态倒证。

## 5. 缺口与下一步

本窗无可执行的普通待办。下列为本窗终态保留项，不用于正面证据、Books、性能/安全保证或无遗漏断言；按列出的证据条件定点重开，不扫描其他来源或日期。

- [七份 Daily §5](./_sources/DAILY_REUSE.md) 的具名首公开/精确版次及 OpenAI、Google、Meta、Seed、MiMo 等目录限制仍按原停点；如取得当时可读的、带公开日期的正确版本或目标历史分页，仅核对应日和家族。03-07 自然日的 Anthropic Abstractive 技术页仅月份级、相关 arXiv Submitted 不是公开日，等待同事件的官方日级公告或可定位的作者原稿，不重跑完整研究源。具名已解决的 BrowseComp/Descript 日期继续复用，不计补查新候选。
- Ai2 Papers 不具连续的历史窗口，等日级官方归档/准确分页；公开 Olmo 正文不填满整个目录。Physical Intelligence、Reflection Newsroom、腾讯混元及既有明确拒绝的辅助入口维持停止，不重新访问、转交或绕行。只在授权状态改变并有合法原件时定点恢复。
- Dynamo 上游 TRT-LLM #11247 未得原件，安全隔离的范围仅是修复内部触发条件、各模型回归与实际增长；等待精确上游补丁或可核运行报告，不能从下游稳定 tag 推出这些结论。
- 窗外：METR 03-10 独立研究、KServe RC1/稳定交付及 Olmo Hybrid 正式 arXiv 论文不是本窗的新评分行。旧档撤回条目仅被保存，不是当前待审项或启用任何旧结论的证据。

## 6. 复核

复核者：`/root`（非本报告研究作者）；Ch24 实际写入由非写入者 `/root/w10_recover` 回读。

结论：通过

独立核七份日证、29 个周频、实际 TensorRT-LLM 触发和 Dynamo 具名检查、冻结 36 行旧档及八个差额家族。核 Self-Flow 作者公布与后续 arXiv 分开，逐 token 边缘不等联合且不作成本承诺；复读 vLLM、Transformers、DeepSpeed 实际 tag 的默认值、逻辑与异常边界，区分 KServe 发布候选版、保留声明对象与未证明 drain。核 FlashInfer 架构允许与包内模块、Olmo 训练 token 与全链成本、Dynamo 测试恢复与结果之间的分工。抽核窗外发行、历史撤回与机构概念文；机械检查不代替语义结论。
