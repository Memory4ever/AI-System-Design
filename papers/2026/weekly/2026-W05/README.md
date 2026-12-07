# Weekly Research — 2026-W05

**规范：** V3
**窗口：** 2026-01-25 ～ 2026-01-31
**窗口说明：** 按七个北京时间自然日重建当前差额；旧 ISO 周 01-26～02-01 的候选、日期、评分和有效证据保留在不可变原档，不搬旧归属。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T16:27:00+08:00

## 1. 结论

复用七份 [Daily 的 364 条主链接记录](./_sources/DAILY_REUSE.md)，保留 [43 条旧评分与全文证据原稿](./_sources/LEGACY_POINTER.md)；两者不相加为新候选。新增周级材料最值得注意的是：MoE 路由重放不能只交换形状正确的专家 ID，跨引擎还须对齐捕获有效性、逻辑专家命名和全局层身份；实时输入也不能套用完整 prompt 的一次性请求，输入追加必须与已提交的 token 历史共同推进。评估侧，METR 的同一模型分数随任务人口和 harness 更新而变，不能把所有变化解释成模型进步。

当前周频、日级精确缺口及实际工程触发见 [原件与停点](./_sources/WEEKLY_CHECKS.md)。当前差额为 9 个候选家族（6 个深入、3 个标准）：Ch33 已整合并通过非写入者回读；7 项已有具体覆盖，1 项仅报告。整周非作者语义终审尚未完成。没有运行训练、推理、性能复现或漏洞验证，也不以缺失的历史目录支持无遗漏。

## 2. 来源覆盖

日频只复用[逐源分段和对应原日 §2/§5 证据](./_sources/DAILY_REUSE.md)；不把目录局部缺段扩大成重复扫描。周频实际日期以[入口与停止范围](./_sources/WEEKLY_CHECKS.md)为据。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七日日级 Research、RSS、具名内部数据 Agent 原文 | 受阻 | 01-26～30 历史 Research/News 完整日段缺失，不抹去有效具名发布 |
| SRC-ANTHROPIC | 七日日级 Research 和 01-29 coding skills 原始条目 | 受阻 | 01-25～27、01-29～30 官方目录不完整，具名研究不重评 |
| SRC-GOOGLE-AI | DeepMind 可读部分、Google Research 月段和具名博客 | 受阻 | DeepMind/Research pubs 部分历史缺段，Scaling Agent Systems 已是重复传播 |
| SRC-META-AI | 七日日级当前/历史 Blog、Research 及具名正文 | 受阻 | 动态或混合排序不构成历史全段 |
| SRC-QWEN | 七日日级旧新 Blog、官方 01-29 发布和具名工件 | 受阻 | 动态 Blog 缺日期片段；原 01-25 字段冲突保持 |
| SRC-DEEPSEEK | 事件级 Research/News、OCR2 原项目 | 受阻 | 若干日只能读精选，未授历史全段 |
| SRC-MOONSHOT | 平台旧 Blog、Kimi CLI 发布及 K2.5 具名作者发布 | 受阻 | 平台 Blog 止于 2025；PARL 技术页修订日不足 |
| SRC-TENCENT-HUNYUAN | 只复用已有本地证据与停止记录，本轮全源 Stop | 受阻 | 不访问、不重试、不绕行或委派，等合法公开原件或用户明示解除 |
| SRC-ZAI | Research/release 的原日有限日期和证据 | 受阻 | 01-26 局部恢复未齐，其余原有效源切片不重扫 |
| SRC-BYTEDANCE-SEED | 原研究目录、有限论文 API、Keel 具名发布 | 受阻 | 01-25/26/29/30 目录或原字段限度保持 |
| SRC-BAIDU-ERNIE | 官方技术 Blog 和 PaddleOCR-VL 具名发布 | 受阻 | 01-26、01-29 的 Blog 历史目录缺段，不因单项明确授全量 |
| SRC-XIAOMI-MIMO | 具名论文段和 Blog 现有切片 | 受阻 | Blog 没有足够日期，不能从 Paper 相邻记录推全站 |
| SRC-MINIMAX | 中英文/Agent Blog、M2-her 原始日级结果 | 受阻 | 01-25、01-29～30 中文或 Agent 历史切片限制 |
| SRC-ARXIV | 七天有界主题、旧/日家族去重；01-25 三个具名提交的 arXiv 公告限 01-27 BJT，二者归并 Daily、一项新增；W04 错日交接另补两项 | 受阻 | 具名日期/旧稿边界见 §5，仅定点恢复 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 02-04 Voxtral→01-27 Vibe→01-21；Vibe 原文核心贡献关闭 | 已检查 | 联合实时技术原文与 vLLM 同家族，不把 02-04 模型发布倒填 |
| SRC-AI2 | [Latest `?o=36`](https://allenai.org/research?o=36) 第5页 Jan28/Jan27→第6页 Jan21；SERA 旧家族去重、Theorizer 范围关闭 | 受阻 | Latest 的目标段已核；Papers 年级精选欠日级段，不能拿两条结果代 Papers 全量 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 03月→11月旧年；[Blog](https://bfl.ai/blog) 02-24→01-15 | 已检查 | 限各自可见技术切片 |
| SRC-PHYSICAL-INTELLIGENCE | 继承访问停止；本轮未访问、绕行或委派 | 受阻 | 需正常公开入口恢复或收到合法一手具名原件 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 03-03→01-21 World API，访谈独立 | 已检查 | 日期边界不证明早于作者正式发布的开发活动 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 可见 2026 夏季→2025/2024 | 已检查 | 不以机构愿景或融资替研究 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 可见工程卡日期 2026-10→2025-08；Newsroom 继承停止未访问 | 受阻 | 合法可读的 Newsroom 当窗原件欠缺，不从 Blog 或旧首屏证明零 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 官方组织启动 03-10 | 不适用 | 组织入口在窗后，不推断人员个人工作 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 2026-05→2025-10；独立 News 03月→2025-12 | 已检查 | 仅可见日期和类别窗口 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 02-10→01-01 RLM | 已检查 | 日期之外普通项目变更不扩扫 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 02-16→01-23 战略合作→01-20 | 已检查 | 当窗不列具名相关事件，不扩大到学术库存 |
| SRC-RECURSIVE | [Updates](https://recursive.com/updates) 可见 06-11 文章、05月组织公开节点 | 已检查 | 仅可核公开目录，不用之后公司动向填历史 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 02-28→01-28 Router Replay→01-24 | 已检查 | 一项纠错实证；不把 vLLM 待审 PR 当当时已发布 |
| SRC-SAND-AI | [MagiAttention](https://github.com/SandAI-org/MagiAttention/releases?page=1) 10 条，02-28 v1.1.0→2025-11-19 v1.0.5；MAGI-1 官方发布页空 | 已检查 | 只限发布页；不把空表说成整个仓库史无事件 |
| SRC-EVERMIND | [EverMind](https://evermind.ai/blogs) Jan05 作者研究夹窗；[EverOS 发布](https://github.com/EverMind-AI/EverOS/releases?page=3) 第3页末版 06-06 v1.0.0 | 已检查 | 论文预发、中文研究年表与正式制品发布时间不互替 |
| SRC-METR | [Research](https://metr.org/research/) 01-29 TH1.1→01-22；Notes 另有 Jan29 政策参考；Updates 相邻分账 | 已检查 | TH1.1 的协议差异入选，法规索引不当方法论文 |
| SRC-PYTORCH | [Releases 页1](https://github.com/pytorch/pytorch/releases?page=1) 10 条，03-24 v2.11.0→01-22 v2.10.0，已跨窗 | 已检查 | 限原发布页，不用预构件名称扩大 |
| SRC-MEGATRON-LM | [Releases 页2](https://github.com/NVIDIA/Megatron-LM/releases?page=2) 10 条，02-07 Core v0.15.3→01-08 Core v0.15.2/.1 | 已检查 | Mind Lab 消费端原变更与正式发行不同 |
| SRC-DEEPSPEED | [Releases 页2](https://github.com/deepspeedai/DeepSpeed/releases?page=2) 10 条，02-13→01-31 v0.18.5→01-08 | 已检查 | 深审版本承载的两项确定边界与一项后续纠错，不逐条补 PR |
| SRC-VERL | [Releases 页1](https://github.com/verl-project/verl/releases?page=1) 10 条，03-16 v0.7.1→01-05 v0.7.0；Router Replay 的具名变更为作者证据 | 已检查 | 当窗普通 PR 不当独立 release |
| SRC-VLLM | [Releases 页3](https://github.com/vllm-project/vllm/releases?page=3) / [页4](https://github.com/vllm-project/vllm/releases?page=4) 02-05→01-29 v0.15.0→01-25 v0.14.1→01-20，及 Jan31 作者技术文 | 已检查 | 防御侧只用版本/修复范围，不看复现；不同版本边界分项 |
| SRC-SGLANG | [Releases 页2](https://github.com/sgl-project/sglang/releases?page=2) 10 条，02-24 v0.5.9→01-24 v0.5.8；页3 更早 | 已检查 | 不拆主分支普通提交，不混同 gateway/engine 发布 |
| SRC-TRITON-LANGUAGE | [Releases 页1](https://github.com/triton-lang/triton/releases?page=1) 8 条，05-08→01-22 v3.6.0 | 已检查 | 不混入 Triton Inference Server、下游依赖或普通提交 |
| SRC-FLASHINFER | [PyPI 正式工件历史](https://pypi.org/project/flashinfer-python/#history) 0.6.3 02-06→0.6.2 01-23；vLLM v0.15.0 已列依赖 v0.6.1 | 已检查 | 本窗不重记依赖，未以 Python 历史代证任意 nightly 开发制品 |
| SRC-NCCL | [Releases 页2](https://github.com/NVIDIA/nccl/releases?page=2) 8 条，02-03→2025-12-24 | 已检查 | 只核已发布软件，不拿普通 tag 时间推迟发布 |
| SRC-HF-TRANSFORMERS | [Releases 页5](https://github.com/huggingface/transformers/releases?page=5) 10 条，02-05 v5.1.0→01-26 v5.0.0/rc3 条目→01-16 v4.57.6；与 PyPI rc3 工件分账 | 已检查 | 记稳定版新可用合同，先前 RC 讨论/工件不按 01-26 重新发明 |
| SRC-KSERVE | [Releases 页2](https://github.com/kserve/kserve/releases?page=2) 10 条，03-07→2025-11-03 | 已检查 | 发布页窗口，不等整个控制器 API 发展史 |
| SRC-RAY | [Releases 页2](https://github.com/ray-project/ray/releases?page=2) 10 条，02-19→2025-12-20 | 已检查 | 主仓发布，非旧分支提交库存 |
| SRC-MCP | [规范 Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1) 9 条，2026-05-29 RC→2025-11-26 | 已检查 | 只核规范正式发布，不把 SDK 或外部 realtime WebSocket 等同 MCP 修订 |
| SRC-OPENREVIEW | ICLR CFP 01-25 AoE 决定节点和 01-29 Daily 七份具名同稿信号；只复用原平台停止状态 | 受阻 | 决定日期不证明公开正文；不再访问挑战/API、委派、换路径或扫会议 |

## 3. 候选与判断

只列日稿和旧档之外的周级事件差额；版本首次公开的发布事件与更早实现、公告和后续同家族说明分开。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [vLLM v0.14.1：媒体获取的安全边界](https://github.com/vllm-project/vllm/releases/tag/v0.14.1) | 2026-01-25 | 访问策略必须约束实际网络获取边界，而不只是预检；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 执行环境与外围边界](../../../../books/part-06-ai-infrastructure/72-security.md#执行环境与生命周期假设内层可能失陷再检查外围边界) |
| [Transformers v5：加载时权重转换](https://github.com/huggingface/transformers/releases/tag/v5.0.0) | 2026-01-26 | 将文件中的逻辑 tensor 与消费侧需要的形状/布局分开，可在构建 load plan 时组织转换；2+2+2=6 | 标准完成 | 仅报告：稳定快照的转换接口，未改变训练恢复的一致性合同 |
| [Agentic Search in the Wild](https://arxiv.org/abs/2601.17617v1) | 2026-01-27 | 检索重复与证据词汇回流要在 session/intent 上度量，单请求统计看不见；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-MONITORING` [Ch67 轨迹观测](../../../../books/part-06-ai-infrastructure/67-monitoring.md#从单次-query-指标到-session-level-search-trajectory-sensor) |
| [Faramesh：执行时授权的防御性边界](https://arxiv.org/abs/2601.17744v1) | 2026-01-27 | 审批日志不等执行硬门；治理以确定动作、权威状态与当前 policy 形成决定，由执行器确认能否放行；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 Canonical Action 与 Effect-time Authorization](../../../../books/part-06-ai-infrastructure/72-security.md#canonical-action-与-effect-time-authorization) |
| [On the Emergence and Test-Time Use of Structural Information in Large Language Models](https://arxiv.org/abs/2601.17869v1) | 2026-01-27 | 源规则可读、见过的原子变换成功，不等没见过的两步组合成立；评测要隔离读出、具体步骤和精确输出；2+1+2=5 | 标准完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8 表示可读、干预有效与原生计算](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#表示可读干预有效与原生计算是三种证据) |
| [Mind Lab Router Replay R3：跨引擎重放纠错](https://www.mindlab.im/updates/router-replay-r3-why-it-failed-and-how-we-fixed-it) | 2026-01-28 | rollout route 要从有权生产者取回，并以逻辑专家、全局层和真实稀疏计数交给 learner；3+2+2=7 | 深入完成 | 整合：`TRAIN-GRPO` [Ch33 路由重放段](../../../../books/part-04-training-system/33-grpo.md#moe-route-replay-也属于-behavior-policy-identity)，非写入者实际复核通过 |
| [METR Time Horizon 1.1](https://metr.org/blog/2026-01-29-time-horizon-1-1/) | 2026-01-29 | 更新任务样本和 harness 会同时改变估计对象、上尾支持与区间，不把新旧成绩差等同能力变化；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 Versioned Evaluation Object](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从模型名评分到-versioned-evaluation-object) 的 workload/evaluator 绑定 |
| [vLLM v0.15.0：增量输入和混合模型前缀边界](https://github.com/vllm-project/vllm/releases/tag/v0.15.0) | 2026-01-29 | 同一 engine session 追加输入要继承实际执行历史；可用 prefix 状态也须包含匹配的 recurrent checkpoint；2+3+2=7 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 流式输入](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#流式输入把-cache-变成可续租的-session-state) 与 [稀疏 checkpoint](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#sparse-recurrent-checkpoint-让-partial-prefix-hit-变成可恢复状态) |
| [DeepSpeed v0.18.5：ZeRO-3 临时参数视图与反向回归](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.5) | 2026-01-31 | 逐参数 gather 和合并 gather 在临时分配与 launch 间取舍，重入的 backward 不能复用失效的 reduction bucket；2+2+2=6 | 深入完成 | 已有覆盖：`TRAIN-ZERO` [Ch39 参数分片](../../../../books/part-04-training-system/39-zero.md#stage-3连-parameters-也分片) 的短生命周期 full view 和 bucket 的峰值/重叠边界 |

## 4. 证据与知识整合

### [vLLM v0.14.1：媒体获取的安全边界](https://github.com/vllm-project/vllm/releases/tag/v0.14.1)

精确版 `d7de043` 的官方 release 日期转换为 01-25 BJT，正文只写少量安全与泄漏修补；同家族 [项目维护方公告](https://github.com/vllm-project/vllm/security/advisories/GHSA-qh4c-xf7m-gxfc) 于 01-27 公布影响范围与修复版 0.14.1。两件事分日期，不把公告日当版本发布时间。只取防御决策：使用维护方修复版本，服务端实际媒体抓取仍应受网络出口/目标策略约束，不能只相信请求层某次输入检查或宣称 patch 解决所有服务隔离。不采利用、复现、载荷、绕过方式或拓扑侦察，不从该版本事实推通用安全保证。[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) 已分开接入认证、下游实际能力与最小网络权限，因此本次是具名部署约束，不重写通用策略。

### [Transformers v5：加载时权重转换](https://github.com/huggingface/transformers/releases/tag/v5.0.0)

精确稳定 release `Dynamic weight loading` 显示 `WeightConverter` 绑定 source/target key 集合及顺序转换操作；例如三个独立投影在消费模型初始化时拼为一个，保存的数据布局不必直接等于执行布局。启动顺序、暂存和目标 dtype/layout 仍依赖具体映射，发布文的 round-trip 主张不意味着任意有损量化或自定义转换都可逆，也不支持任何配置都会更快。先前 5.0 RC 已见加载大方向；01-26 差额只记稳定版具体接口及兼容责任，不把 RC3 GitHub 记录日期当首次公开的包工件。Ch35 的模型权重交付≠原训练 step 完整恢复不受它替代，本周不借库迁移重写 Checkpoint。

### [Agentic Search in the Wild](https://arxiv.org/abs/2601.17617v1)

精确 v1 [§3.1～4.2、§7.3，表 6 和 App. A](https://arxiv.org/html/2601.17617v1#S4)：作者 2025-06～12 的单个 DRGym API 记录，后端为固定英语语料快照。按去标识端点的请求归组、语义连续性与最长间隔形成会话，二至十步样本有单独 judge 标签，不能把 session 当真实 Agent 身份或全长分布。CTAR 对新加入 query 词计算其在最近一次、或此前累计检索上下文中的出现比例；累计文本范围天然更大，高重合不是因果采纳、正确引用或答案质量，低重合也可能是转述，重复有时是合理重试。保留“轨迹指标只能触发调查/预算调整候选”的测量增量；不批准按阈值自动提前终止。v2/v3 窗外非本次采用版本，[Ch67 的 Session-level Search Trajectory Sensor](../../../../books/part-06-ai-infrastructure/67-monitoring.md#从单次-query-指标到-session-level-search-trajectory-sensor) 已明确这些约束。

### [Faramesh：执行时授权的防御性边界](https://arxiv.org/abs/2601.17744v1)

精确 v1 的 [§2、§5.6～5.7、§6.6、§7 与 §13](https://arxiv.org/html/2601.17744v1#S7)：强制执行模式下，规范化动作、版本化政策和权威执行状态产生允许、延后或拒绝，执行器仅能消费适用于实际动作的决定；Shadow Mode 只评估不强制，不能为该执行硬门或所有模式背书。决定回放验证的是当时规则/状态下的判断，不替代真实效果、补偿或分布式一致性。信任假设明确要求执行端遵守授权判决，不能用原型测试授全路径拦截、通用不绕过、政策语义正确或恰好一次。M1 单机、Python 3.11、单进程本地账本和有限 schema/政策集合只支撑作者所列受控微基准；不跑复现、不采操作性安全测试。只保留 defensive enforcement 与日志分责，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#canonical-action-与-effect-time-authorization) 已有精确动作、状态绑定、过期/撤销和效果分账的论证。

### [On the Emergence and Test-Time Use of Structural Information in Large Language Models](https://arxiv.org/abs/2601.17869v1)

精确 v1 的 [§3.1、§4.1～4.3 和表 2](https://arxiv.org/html/2601.17869v1#S4)：人工定义语法规则、用合成句对控制变换；Pythia-410M 的变换前后池化表示差能分辨部分类型，不是原生因果链。§4.1 对语言建模与推理相关性的结果文字和总结方向不一致，不采用相变或“结构就是推理原因”。真正反侧是 Llama3-8B 的受限行为：表 2 的普通 LoRA 单项 exact match 为 96.40%，两个未见嵌套组合在没有中间结果时为 0%；在提供中间结果的表格分段，两个 LoRA 模式都不到 9%，partial overlap 不等变换精确成功。零化干预只做单级，不能解释 OOD 完整嵌套路径；小训练集的全参结果也不能推广为通用 PEFT 胜出。保留受限负面证据，[Ch8](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#表示可读干预有效与原生计算是三种证据) 已分层区分读出、干预、原生计算和更长组合的行为验证。

### [Mind Lab Router Replay R3：跨引擎重放纠错](https://www.mindlab.im/updates/router-replay-r3-why-it-failed-and-how-we-fixed-it)

原作者 01-28 文章的 `Experiments with veRL + vLLM + Megatron` / `Fixing Router Replay R3` 表明：producer 的捕获器比模型模块晚创建时，不能把尚未捕获所留下的填充值当真实路径；记录逻辑专家身份应先于 worker 的负载均衡物理映射；混合 dense/MoE 的全局层序不能按局部 router 数组偏移猜，派发计数要与实际稀疏路由 map 对齐。记录这些状态增加版本校验、传输和运行时接缝，不能为了保留样本而吞掉失配。R2 只使 trainer 内部重复一致；R3 修好上述接缝后才使 trainer 可以消费 rollout 的离散选择，仍不能补齐执行数值与 gating 权重的差别。

作者用 Moonlight-16B-A3B、DAPO 数学任务、vLLM rollout/verl/Megatron 对照 baseline、rollout correction 与无额外修正的 R3。Figures 2–8 支持该联合修补的局部概率差、KL、梯度和验证变化；与 LoRA Qwen3 对比不是相同架构/微调配方的因果实验，硬件、并发、精度、长程代价未给足，不证明两端 bitwise、全模型泛化或无需守卫。作者称 verl 分支当时已合入、vLLM 修补待审，二者的原文链接只证明所述相关接口，不由后续合并倒填版本。工程差额已落实在 [Ch33 的 R3 离散 mask 论证](../../../../books/part-04-training-system/33-grpo.md#moe-route-replay-也属于-behavior-policy-identity) 与 RSPO 不重放的替代分支之间，章节记录 `SF-2026-MINDLAB-ROUTER-REPLAY-R3`；Ch21 的专家选择及 Ch36 的分布式派发保留各自 owner。

### [METR Time Horizon 1.1](https://metr.org/blog/2026-01-29-time-horizon-1-1/)

原 01-29 更新、`task composition` 与附录 `Comparison of Old and New Estimates` / `Moving from Vivaria to Inspect`：任务 170→228、8 小时以上 14→31，长任务只有 5 项实测人类耗时，其余用估计；重新估计的模型是旧 33 个中的 14 个，早期模型未按新协议重测。更新减少最近若干模型上尾估计的不确定性，但长任务时间标定、筛选、任务修改与遗漏模型仍影响 estimand。既比较上升也比较旧模型下降，不能以任务变长或区间收紧直接解释为真实自治时长增加。旧任务的五模型配对 harness 检查及新任务的三个模型对照只约束框架迁移的局部影响；它们不把整个 14 模型重估变成冻结任务、模型与 scaffold 的同一实验，也不能以混合早期旧系列的拟合确认机制因果。本次只取“task population / human time / harness / checkpoint 四者是协议身份”，不采其他高风险测例或操作性内容。

### [vLLM v0.15.0：增量输入和混合模型前缀边界](https://github.com/vllm-project/vllm/releases/tag/v0.15.0)

版本 `f176443`。[#30877 的 Design Details](https://github.com/vllm-project/vllm/pull/30877) 写明 Prefill 对齐 block 边界、区间末端为实 recurrent state、前面的 slots 可只占位，检索命中仍需有效物理状态，worker 从上一步或命中点拷贝到当前步。注意力 KV 是位置历史，recurrent state 是特定位置的模型状态，任意 overlap 不意味着有同位可恢复点。历史精确版本没有给此路径所有 speculation 角落的可用性；只采用已存 checkpoint 的回放粒度，不采发布摘要速度数字或推 SLO。[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#sparse-recurrent-checkpoint-让-partial-prefix-hit-变成可恢复状态) 已明确最近 checkpoint、未存尾部回放与错配重算边界。

[#28973](https://github.com/vllm-project/vllm/pull/28973) 与 [01-31 联合作者说明的 How It Works / Anchor Request](https://vllm.ai/blog/2026-01-31-streaming-realtime) 是同一增量输入 family 的工程实现与解释，不另计一个发布。与“完整输入、只流式输出”相比，推理请求尚未结束就需要接受依次追加的新输入并续算，把选定的既有输出归入同一历史；仍在飞的片段不能假装已经撤销，需要原请求 abort 边界。暂存、后压、终止清理和持有 KV 都要付费；同一连接不保证持久重连、未逐出缓存、所有模型因果性、任何输入长度性能或 WebSocket 自身带来低时延。02-04 Mistral 权重 release 是另一个窗外事件。

### [DeepSpeed v0.18.5：ZeRO-3 临时参数视图与反向回归](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.18.5)

精确 patch `b19987c`，[#7661](https://github.com/deepspeedai/DeepSpeed/pull/7661) 公开可选的逐参数 all-gather，避免该路径的大 coalesced 临时缓冲；聚合方案仍可摊薄 launch、保吞吐和重叠，不从结构变化承诺各 accelerator 都提速。作者明确 NVIDIA 环境未见可测收益，另有未披露 accelerator 的实用边界，不采为可复制性能结论。[#7780](https://github.com/deepspeedai/DeepSpeed/pull/7780) 的 Jan15/17 变更被稳定版本纳入：使用 reentrant activation checkpoint 和外部 grad 的 PyTorch 式 backward 时会重入前向，旧 reduction bucket 跨迭代残留使生命周期错位；其回归明确为受影响组合，非所有 Checkpoint 反向问题。`#7817` 不用作可靠原位写检测保证：后续 [#7832](https://github.com/deepspeedai/DeepSpeed/pull/7832) 纠正说明原版只检查设备而非参数内容。Ch39 已解释 view、生命周期、分片峰值和 bucket trade-off；本例不改全局训练目标、持久参数所有权或保存协议。

## 5. 缺口与下一步

本窗终态保留项：日级已有证据、历史范围和周级实际入口详见 [原件与停点](./_sources/WEEKLY_CHECKS.md) 和 [七份 Daily §5 的精确路由](./_sources/DAILY_REUSE.md#日期和原件幸存边界)。下列缺口不用于正面证据、Books 或无遗漏判断，只在取得各项指定的日期或原件后定点重开。

- Hunyuan 全源停止，Physical Intelligence 和 Reflection Newsroom 先前访问停止；OpenReview 仅保七个同稿身份的原挑战停点。当前均不访问、绕行、请求重试或委派。只在明示解除/正常公开恢复允许下或收到合法同身份原件重开，不能将现状作为零命中。
- Ai2 Papers 缺当窗官方日级目录；Latest 第5/6页有界结果不代替精选 Papers。每日研究目录缺段只按 §2 和原日报 §5 的具体源/日恢复。可接受带日期的作者首发、原目录或可核一手快照，不以搜索片段或现代目录替代。
- 具名早 arXiv 提交项（含五个公告公式推得 02-02、但 `2601.*` 月份身份冲突的条目）、MDPI 原题摘、KsanaDiT v0.2.2 权威精确变化与 Kimi PARL 修订日等依 [Daily 逐项记录](./_sources/DAILY_REUSE.md#日期和原件幸存边界)；缺必要版本/日期时不计新候选、不进入 Books、不用于保证或完整性结论。已知 arXiv 月份冲突只凭具名官方公告切片、原字段冲突的权威解释或可核同正文作者事件单独重开。

窗外：02-03 的 HyperOffload/GRASP arXiv v1 以及 Ai2 SERA-14B 更新、02-04 的 Voxtral 原制品以后只在实际归属周恢复；不重跑 W05 日记或为旧原文重新分配归属。[对应具体身份与界](./_sources/WEEKLY_CHECKS.md#定点日期恢复与相邻周去重)。

## 6. 复核

复核者：`/root`（非本报告研究作者）；独立 Books 写后复核者：`/root/w05_recover`（非 Ch33 写入者）。

结论：通过

独立复核七日复用与旧档冻结、29 项周频和九个新增家族；用官方 release 区块纠正相邻 tag 对应日期，对五个 arXiv 月份冲突不授精确日期，复核 Faramesh 的观察/强制执行分界及 DeepSpeed 后续更正。Books 写后已回读实际新增段、前 R3 mask／连续权重、后 RSPO 不重放分支及对应 Review note。采用有值/形状不等身份、实际 route-map 计数和回退，不把 Jan28 已公开文章写为任何稳定版本已包含此组改动。
