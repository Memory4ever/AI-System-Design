# Weekly Research — 2026-W47

**规范：** V3
**窗口：** 2026-11-15 ～ 2026-11-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T12:14:02+08:00

## 1. 结论

本周最直接的工程判断是：**发行版本首先改变兼容条件，未必改变系统职责。** vLLM v0.34.0 移除的是 GPU Model Runner V1，不是掌管请求调度和 KV 状态的 Engine V1；启动期按实际余量确定 KV 池也不等于在线扩容。周内 FlashInfer、Transformers 的新版本不在这版 vLLM 声明的依赖组合里。[^1] 这处命名与启动容量的条件已补入 [Ch50](../../../../books/part-05-inference-system/50-vllm.md) 并经独立写后读回；没有把历史架构改写成新版本。

另外，循环模型应把存参、每 token 重复计算与完整任务成本分开；长程评估应把人类参考时长、当前任务群的成功概率、模型能力共同尺度分开。Inkling 2 Mini 的局部循环对照和 METR 切换量尺的证据有用，均不提供跨模型的通用吞吐或工期承诺。CoffeeBench 改环境、harness 和比较模型后，旧新分数不能接成趋势；HF 的 harness adapter 实验同样只支持声明过配置的训练与迁移。

七份已经逐日验收的 Daily 共 401 条 §3 事件记录，按 arXiv 基 ID、官方项目和发布事件合成 **398 个复用家族**：163 深入、234 标准、1 低分关闭；原日处置为 147 整合、107 已有覆盖、144 仅报告（含关闭）。这是继承的证据与处置，不是本周重审或新增书稿。[复用与日期账](./_sources/DAILY_REUSE.md)保留 Kimi Code 和 Qwen Code 的不同版本以及 Duplex 的同事件日期校正。

原通过的周报新增 10 个家族；11-22 补查新增一个已独立复核的 EverOS 发布家族，合计 **11 个**：7 项针对关键证据、正确性或兼容变化深入，4 项标准审阅；1 项已整合 Ch50、10 项仅报告。与复用归并后共 409 个家族（含 1 个低分关闭）。源受限部分不计零，不构成覆盖、安全或性能保证。

[^1]: 依据 [vLLM v0.34.0 官方 release](https://github.com/vllm-project/vllm/releases/tag/v0.34.0) 的依赖说明；非安装或兼容性实测。

## 2. 来源覆盖

每日组只复用 [11-16](../../11/16/README.md)、[11-17](../../11/17/README.md)、[11-18](../../11/18/README.md)、[11-19](../../11/19/README.md)、[11-20](../../11/20/README.md)、[11-21](../../11/21/README.md)、[11-22](../../11/22/README.md) 及其来源停点；七个实际日窗完整覆盖周窗。下表是有据切片，不重扫 Daily，也不把个别已知缺口扩为全源失败。独立新增机构与工程原件见 [ORG](./_sources/ORG.md) 和 [INFRA](./_sources/INFRA.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用七日 Research／Index、RSS 与必要具名原件；政策、模型、工程和评估按证据对象分开 | 受阻 | 11-18 日报的单个 system card 独立事件资格保留，其他已核切片仍有效 |
| SRC-ANTHROPIC | 复用 Research 近窗条目、具名 CVD 原文与各日停止位置 | 已检查 | 不扩读漏洞材料；无其他已识别本窗限制 |
| SRC-GOOGLE-AI | 复用 DeepMind、Research Blog/RSS 与 Pubs 实际切片；Duplex 同 GUID 原时刻校正为 11-21 | 受阻 | 独立 Pubs 日级片未恢复；TCO-ATLAS 见 OpenReview 保留 |
| SRC-META-AI | 复用 Research、FAIR 与 MSL 已返回片；核 MSL 不等检查 FAIR/SAM/DINO | 受阻 | FAIR/SAM/DINO 可读完整日级释出缺失 |
| SRC-QWEN | 复用中英文网站、具名官方 release、Qwen4-Max 及 Code 事件 | 已检查 | 同项目跨日只计一家族；日报中的后续稳定版新差额保留 |
| SRC-DEEPSEEK | 复用各日官方 News/Research 实际露出片，是相关主题限定，不把首页发布日期当论文日期 | 已检查 | 无其他已识别本窗限制 |
| SRC-MOONSHOT | 复用 Kimi Blog 和仓库具名 tag；三个 Code 事件归一 | 已检查 | 取消、交付与 fork 是不同版本合同，不抹掉原日限制 |
| SRC-TENCENT-HUNYUAN | 只继承七份 Daily 的已有平台 Stop 存证，周报未访问或替代 | 受阻 | 官方“全部”目录目标片未取到，不计零 |
| SRC-ZAI | 复用官方 Research 目录实际日期片与发布说明 | 已检查 | 不以仓库更新时间扩旧稿 |
| SRC-BYTEDANCE-SEED | 复用 Research/Public Papers 与 VeOmni 具名合并的差额 | 已检查 | 不用普通 push 日期判研究首发；非 AI for Science 扩展 |
| SRC-BAIDU-ERNIE | 复用 ERNIE Blog/Research、官方代码的有界窗口 | 已检查 | 不从空态模板推零 |
| SRC-XIAOMI-MIMO | 复用模型/技术卡及 MiMo-Code 具名 PR | 已检查 | SQLite 案例仅限原配置，非吞吐或线上 SLO 认证 |
| SRC-MINIMAX | 复用中英目录、Agent Tech Blog 及实际已读日期片 | 已检查 | 不复查或提供操作性攻击材料 |
| SRC-ARXIV | 复用 Daily 主线分类、官方公告日与精确版本；11-21 目标日已查 12 个分类 | 受阻 | Beam 11-20 公告可核，首次同正文或当周重要技术变更尚不能确认；不影响其他已核范围 |
| SRC-MISTRAL | News 11-05 Studio→10-29 Le Chonk；精选 Research 仅辅助，日期性检查止于周窗前 | 已检查 | 无目录内窗内项 |
| SRC-AI2 | Papers 首 10 项年份/会议；Latest 11-13→11-06/03 停 | 受阻 | 无窗内带日期卡；精选论文不是可复核日级切片 |
| SRC-BLACK-FOREST-LABS | Research 明列 4 项，最新 09-22；Blog 近端为 10-15 | 已检查 | 实查相关条目均早于窗口 |
| SRC-PHYSICAL-INTELLIGENCE | 首页与 Research 最近卡 10-13→04-16，VLA/闭环控制 | 已检查 | 无窗内目录项 |
| SRC-WORLD-LABS | Blog Atlas 11-12→Frameboy 11-05 到下界前停 | 已检查 | Atlas 明确窗外；不是 Google ATLAS |
| SRC-SSI | 全 3 条 Updates，最新 07-26；首页无额外有日期的技术入口 | 已检查 | 所见无窗口项 |
| SRC-REFLECTION-AI | Blog Featured/当窗卡至 11-05；Newsroom 11-20→11-09；分别看发行、合作和新评价 | 已检查 | Mr. Beam 入选；Trusted/Gray Swan/Texas 排除，能力 report 日期歧义见 `SRC-ARXIV` |
| SRC-AMI-LABS | Updates 03-10 launch 与官网公开范围 | 已检查 | 无附日期的新主线研究 |
| SRC-THINKING-MACHINES | Connectionism 最晚 11-13；News 11-20 Mini→11-05 Small；两张同日卡 | 已检查 | fixed Mini 与 variable-loop 研究工件同家族，证据不混用 |
| SRC-PRIME-INTELLECT | Blog 11-19/18→11-03；Model Factory 与 Residency 核心、具名原件点查 | 已检查 | 产品组合及项目回顾不形成新增独立实证，不重计旧材料 |
| SRC-SAKANA-AI | Blog 11-20/17→11-11；组织首 10/68 与相邻发布 | 已检查 | CoffeeBench 11-21 两 tag，仅 v2 工件为新贡献；领域题库及团队公告排除 |
| SRC-RECURSIVE | Recent Stories／Updates 至 10-21 Flint 与较早条目 | 已检查 | 无窗内模型训练/编译公告 |
| SRC-MIND-LAB | 官网迁移下的 Publications 7 条，最新 10-16；Updates 11-05→10-29 | 已检查 | 无窗内项 |
| SRC-SAND-AI | 组织定位四仓；release 页 MagiAttention 最新 11-07，MagiCompiler 最新 07-01，MAGI-1/2-preview API 真实空数组 | 已检查 | 无窗内 release；不推导全仓无普通提交 |
| SRC-EVERMIND | 官方 Blog 具名 11-19 对比仅是既有架构；补查 [EverOS Releases](https://github.com/EverMind-AI/EverOS/releases) 的 11-20 v1.7.1，下一版 11-13 在窗前 | 已检查 | 以发行原件限定新兼容行为，不代旧模型论文或全站断言 |
| SRC-METR | 主页 Recent／Research／Notes／Updates 查 11-20、11-16 到 11-05 | 已检查 | 两条独立评价；不用分数版本、媒体或附录抬数量 |
| SRC-PYTORCH | Releases p1 10 项，首 v2.15.0、末 v2.9.0，均早于窗口 | 已检查 | 无窗内 release；不翻旧页 |
| SRC-MEGATRON-LM | News + Releases p1 10 项，core_v0.20.1→core_v0.18.2；Bridge 官方定点公告与 tracker | 已检查 | 1 项；Bridge 计划晚近证据仍为 11-12 BJT，窗外 |
| SRC-DEEPSPEED | Releases p1 10 项，首 v0.20.0 为 11-13 BJT、末 v0.19.1 | 已检查 | 无窗内 release |
| SRC-VERL | Releases p1 10 项，v0.9.1→v0.4.0；另核 News 与官方迁移文档 | 受阻 | 发布无窗内项，recipe 搬迁 11-10 已说明；仅 mainline V0 删除的独立公告缺可核日期 |
| SRC-VLLM | Releases p1 10 项，v0.34.0→v0.26.0；含确切 PR/tag 源 | 已检查 | 1 项；GPU runner 与启动 KV 差额；不声称跨库组合或运行验证 |
| SRC-SGLANG | Releases p1 10 项，v0.5.23→v0.5.15 | 已检查 | 无窗内 release |
| SRC-TRITON-LANGUAGE | Releases 全 8 项，v3.9.0→v3.4.0 | 已检查 | 无窗内 release；非推理服务器 |
| SRC-FLASHINFER | News + Releases p1 10 项，v0.7.6rc1→v0.7.3；核五个窗内卡及区别 rc4 tag | 已检查 | 同家族；editorial 日期级与正式 tag 发行时刻不是同一证据 |
| SRC-NCCL | Releases p1 10 项，v2.32.6-1→nccl4py-v0.2.0 | 已检查 | 无窗内 release |
| SRC-HF-TRANSFORMERS | Releases p1 10 项，v5.24.0→v5.20.0；核正例、fallback 与 API 兼容 | 已检查 | 1 项；不逐读普通模型接线 |
| SRC-KSERVE | Releases p1 10 项，v0.21.0→v0.17.1 | 已检查 | 无窗内 release |
| SRC-RAY | Releases p1 10 项，2.58.2→2.56.0；对照旧分支 backport 与 W45 | 已检查 | 1 个旧线补丁事件，不作为新信任机制或候选 |
| SRC-MCP | Protocol Releases 全 9 项，2026-07-28→2024-10-07 | 已检查 | 无窗内协议发布；不扩扫 SDK、SEP 或 A2A |
| SRC-OPENREVIEW | 只复用 Daily 的 Google ATLAS `belb8ACgYV` 定点访问结果 | 受阻 | 真实平台 challenge，保留原件及日期需求，不重试或换入口 |
| 表外：[Hugging Face 作者发布](https://huggingface.co/blog/harness-adapters-at-scale) | 仅跟进 11-22 已存具名窗外(日)／窗内(周)线索，对照作者原文、正文日期和后续工件 | 已检查 | 一家族；无权以模型卡编辑或部署格式充当新研究 |

其他按需来源没有独立触发；CoffeeBench 的当周实质工件由 Sakana 的正式 release 核定，不据此扫描会议历史。已核源码、具名 PR、model card 和 API 元数据仅是候选证据或停点，不扩全站、论坛与提交史。

## 3. 候选与判断

下表只列本周补入的家族。已逐日审过的 398 个家族保留原证据、分数和 Books 决定，由[七份日报与复用说明](./_sources/DAILY_REUSE.md)承载；不把列表复制一遍来充当周级研究。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Inkling 2 Mini / 变循环同族研究工件](https://thinkingmachines.ai/news/inkling-2-mini/) | 2026-11-20 | 同额位置对照与单研究 checkpoint 的遍数对照，区别存参、重复 layer pass 和输出长度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部位置结果与配方，不改 Ch17 的执行—参数区分 |
| [METR Q4 能力评估更新](https://metr.org/blog/2026-11-20-q4-2026-capability-update/) | 2026-11-20 | 34 题的质量—时间锚只有 3 题直接成功实跑，其他 31 题是估计；同任务多阈值不是独立样本，MCI 则不使用这个时间轴；3 + 2 + 2 = 7 | 深入完成 | 仅报告：新协议的局部时间解释；不写趋势为通则 |
| [METR：Measuring alignment eval tells](https://metr.org/notes/2026-11-16-measuring-alignment-eval-tells/) | 2026-11-16 | 用能力评测作对照检验指定评测环境可被区分，限制从评测行为外推真实部署；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受任务、角色及 judge 所见信息限制 |
| [Mr. Beam](https://reflection.ai/blog/mr-beam-partnering-with-andon-labs) | 2026-11-20 | 端到端跨系统结果与例行人工／异常干预分开，发现付款与真实出单可能脱节；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单站观察，非通用自主性或安全证明 |
| [Hugging Face harness adapters](https://huggingface.co/blog/harness-adapters-at-scale) | 2026-11-20 | 在同训练配置分 verifier 与任务难度，并用专用、迁移、合并对照区分适配收益；2 + 2 + 2 = 6 | 标准完成 | 仅报告：一基模和给定任务/harness；没有完整成本或普遍迁移保证 |
| [CoffeeBench v2.0.0](https://github.com/SakanaAI/CoffeeBench/releases/tag/v2.0.0) | 2026-11-21 | 新的 camera-ready 工件联合改变环境、评估 harness、模型和对手口径，不可拼旧曲线；2 + 2 + 2 = 6 | 深入完成 | 仅报告：本 benchmark 的评价与复跑资格，旧工件不另列 |
| [Megatron Core 0.20.1](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.20.1) | 2026-11-20 | 将 pipeline 梯度连接与激活缓冲寿命分责，旧依赖 EP 空 shard 仍须满足 checkpoint 共同 schema；2 + 2 + 1 = 5 | 深入完成 | 仅报告：限相应 TE、跨流与 mesh 组合 |
| [vLLM v0.34.0](https://github.com/vllm-project/vllm/releases/tag/v0.34.0) | 2026-11-17 | 旧 GPU runner 退场和启动时实际余量定容改变升级与容量合同；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-VLLM` [Ch50](../../../../books/part-05-inference-system/50-vllm.md) |
| [FlashInfer v0.7.5 家族](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.5) | 2026-11-19 | 受限 kernel 的逻辑归约与父节点 path 明确数值／状态提交资格；2 + 2 + 2 = 6 | 深入完成 | 仅报告：RC、稳定及 post1 精确范围与产物边界 |
| [Transformers v5.24.0](https://github.com/huggingface/transformers/releases/tag/v5.24.0) | 2026-11-21 | verification 的 StaticCache 依赖各层能恢复接受前沿，统一名字不能抹掉回滚条件；2 + 2 + 2 = 6 | 深入完成 | 仅报告：受影响接口、回滚与明确 fallback |
| [EverOS v1.7.1](https://github.com/EverMind-AI/EverOS/releases/tag/v1.7.1) | 2026-11-20 | 共享提取和逐 owner 物化分别触发；检索限额从混合返回对象改为以 episode 为单位。2 + 2 + 2 = 6 | 深入完成 | 仅报告：精确版本的 payload 向后兼容、索引和接口计数变化；不重复写知识原则 |

## 4. 证据与知识整合

### [Inkling 2 Mini / 变循环同族研究工件](https://thinkingmachines.ai/news/inkling-2-mini/)

固定模型存 24 层，把中段 12 层跑三遍，因此每 token 实际执行 48 层次；26.4B 存参、3.4B 单次活跃、5.4B 含循环的权重激活量各有口径。相同循环次数和训练算量下，作者的中段位置在 28 个评估中有 27 个优于末段；它是局部位置对照，不证明一般网络应该循环中段。模型同时更换了专家容量、恢复训练和数值精度，少外显 token 或 BF16 理论带宽上限不能认证完整任务墙钟、能耗或并发吞吐。变循环 checkpoint 的训练配比、后训练和用途不同，合同只支持在同一研究权重内比较遍数，不能用此曲线给固定发布模型或安全观察背书。模型卡、协议与反侧见 [ORG](./_sources/ORG.md#inkling-2-mini局部层段共享但执行深度没有消失)。[Ch17 参数深度与执行深度](../../../../books/part-02-model/17-transformer-layer.md#parameter-depth-与-execution-depth-可以分离)已有通用解释；本次不写产品章节。

### [METR Q4 能力评估更新](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)

TH2 在 12 个任务家族中引入更长的任务和多个质量阈值。36 题中 34 题能建立 `(score,time)`，其中只有 3 题来自直接成功实跑的人类基线，其他 31 题使用研究者估计。不同阈值共享题目，文章按家族、运行层重采样，趋势还重采样模型，并检查时间估计扰动；不能把阈值扩增当作增加独立任务。50% horizon 是人类参照时间轴上的拟合交点，不是模型工作了多久。另一条 MCI 轴使用 IRT 对共测任务拟合，不使用人类工时；门槛、任务支持与专业化差异仍影响可比性。合并趋势和可验证子集并不等价，不能从中读出通用研发提速。证据见 [ORG](./_sources/ORG.md#metr-q4分开可测任务人工时间锚和共同能力尺度)。[Ch66 人类参照](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#人类参照与两样本距离只在明确量尺内可比)与[共同尺度](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#跨榜聚合必须先建立共同尺度而不是平均百分数)已承载一般问题；本周只保留该版协议的证据。

### [METR：Measuring alignment eval tells](https://metr.org/notes/2026-11-16-measuring-alignment-eval-tells/)

独立的研究 Note 让受委任作调查的模型面对 19 项 alignment 评测和 36 项能力评测，对每任务重复 judge 后比较两类可区分度。一些受测模型能区分这批环境；这说明评测结果可能包含环境差异，不证明模型在未经提示时也会这样判断，或正常真实部署有同样行为。任务人群非完全匹配、开放式与直接读出的差异、judge 复用和真实环境缺参照继续保留。不收录绕防方式或将结果解释为生产安全。见 [ORG](./_sources/ORG.md#metr-alignment-eval-tells评测对象与环境类型不能混作一个标签)。

### [Mr. Beam](https://reflection.ai/blog/mr-beam-partnering-with-andon-labs)

Pion 连接日常沟通、付款、记录和人工收货的实体评价；判断不能停在一次模型回复或工具成功。作者纽约站 10-08～30 记 23 次额外介入，12 次是财务监督或工作流修正，还另有正常由人承担的实体工作；不能混成一个人工率。付过款但没有真实供应商订单是一条可查的跨系统断点，不表示一定由模型、harness 或通信中的某一层引起。另一部署未在本主要样本比较，后续阶段未开始；不推广为无人接管率或某模型的普遍安全。[ORG 必要证据](./_sources/ORG.md#mr-beam跨状态交接需要跟踪实际结果和人工介入)和[Ch81 已有的真实交付与结算边界](../../../../books/part-07-agent/81-workflow.md)分开，不另整合产品案例。

### [Hugging Face harness adapters](https://huggingface.co/blog/harness-adapters-at-scale)

固定 Qwen3.8-27B、OpenCode、LoRA／GRPO、48 次调用上限及 8×H200，短跑分别改变 verifier 资格和基模难度。已通过语义检查的任务仍可能全会／全不会；用成功率筛选任务不能替代验收 verifier。最终用 2×B200 训练专用 adapter，又比较跨 harness、思考开关，并在固定 rank-96 的合并模型上比较权重系数。它不是与专用 rank-32 完全匹配的干预，½ 系数在 Terminal-Bench 上选择；相同 harness 中减少调用、训练任务与测试任务隔离策略、短跑局部结果，都不能认证通用迁移或端到端成本。专用在部分配对更好，成功交集中的 token 优势不等全人口收益。正文日期和后出工件不重计，详见 [ORG](./_sources/ORG.md#hugging-face-harness-adapter本-harness-训练效果与合并后可迁移性分别验证)。

### [CoffeeBench v2.0.0](https://github.com/SakanaAI/CoffeeBench/releases/tag/v2.0.0)

两个 tag 的 UTC 发布都在 11-21；v1.0.0 是给六月已公开的 v1 工件补标签，v2.0.0 才带新的 camera-ready 执行协议。[正式对比](https://api.github.com/repos/SakanaAI/CoffeeBench/compare/v1.0.0...v2.0.0)显示 v2 的市场动力学/核算、harness 与可恢复的运行状态、模型及背景参与者一起换了，不能用 v1/v2 差异归因模型进步或单一 harness；三 seed 与配置不是跨版校准。作者同时记录某配置的现行 provider 行为与论文运行时不同；恢复原条件或更新配置是新资格，不把当前工件当已复现结论。不采用具体操作方法或榜单外推；限本对象的重测与回归比较，见 [ORG](./_sources/ORG.md#coffeebench冻结版本而不是把新环境当作新的分数)。

### [vLLM v0.34.0](https://github.com/vllm-project/vllm/releases/tag/v0.34.0)

GitHub release `2026-11-16T23:22:00Z` → 11-17 BJT。代码 [平台启动检查](https://github.com/vllm-project/vllm/blob/v0.34.0/vllm/platforms/interface.py#L1475-L1491) 拒旧的 runner 选择，v1 Engine 仍在。[Worker 的启动定容](https://github.com/vllm-project/vllm/blob/v0.34.0/vllm/v1/worker/gpu_worker.py#L887-L985)与[Engine 最终提交](https://github.com/vllm-project/vllm/blob/v0.34.0/vllm/v1/engine/core.py#L380-L420)分开：固定虚拟地址、探测预热峰值再确定可兑现物理页与最终块数；连接器必须见最终规格。显式 utilization／旧式不可扩展路径仍保留，不能宣称运行中任意扩容、无损迁移或纯加速；固定同 .92 在作者 GB200 比较中可能容量更小，高并发结果有 TPOT 变差。已在 [Ch50 架构边界](../../../../books/part-05-inference-system/50-vllm.md#v1-案例中的稳定架构边界)、[GPU KV 分层](../../../../books/part-05-inference-system/50-vllm.md#kv-cache-从-hbm-分配器演化为分层数据面)及自检题精确修正并独立读回，历史案例仍按旧版。不是本地 GPU 复测。

### [Megatron Core 0.20.1](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.20.1)

流水线 node 接回梯度的是不持大块激活的 leaf；丢掉原输入 storage 前，消费 stream 仍需要显式寿命关系。开启全量重算则在 backward 重建计算，不等原 buffer 存活。旧 Transformer Engine 过滤掉的专家本地空 shard 增加占位，保证同 mesh 的 state keys／collective 顺序一致，不证明 checkpoint 能任意换拓扑。补丁、测试身份和旧 TE/硬件反侧见 [INFRA I1](./_sources/INFRA.md#i1--megatron-core-02012026-11-20)。Ch38 已管跨流水线的激活读写与重算，Ch35 管 checkpoint 兼容；本次是实际版本实例，不追加书稿。不把作者的 regression code、TE wheel 号或全量 release 文本当作本地验收。

### [FlashInfer v0.7.5 家族](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.5)

稳定版正式发布为 11-19 BJT；保留 11-16 rc2、11-17 rc3 与 11-21 post1/0.7.6rc1，rc4 只是签名 tag。对明确支持列表，逻辑 KV 轴固定归约顺序能隔离 batch/pages 排布；不自动涵盖低比特 KV、其他架构或重新 plan 的图。GDN 分支只对可提供父节点与接受路径的验证提交成立，路径语义不是普通扁平前缀。`.post1` 的外部产物定位/校验变更不是 kernel 证明；后续 RC 的拒绝不支持 sinks 等行为不可倒写回稳定版。详见 [INFRA I3](./_sources/INFRA.md#i3--flashinfer-v075-家族稳定版-2026-11-19)。这些是受限数值、接口和运行组合资格，未做硬件 bitwise 或端到端复跑。

### [Transformers v5.24.0](https://github.com/huggingface/transformers/releases/tag/v5.24.0)

assisted decode 的静态 verifier cache 可以就地调整写游标并维持地址，仍须检查所有参与层能裁剪；首轮 prefill 与 assistant 不归这一 compile 路径。逐出的 sliding-window 状态或不可逆 recurrent state 不会被移动游标自动复原，因此保旧的动态/普通路线。合并 public 名字没有改变不同 cache 状态的职责，旧别名有过渡期限、双传明确报错，自定义 Cache 还需迁移调用签名。[INFRA I4](./_sources/INFRA.md#i4--transformers-v52402026-11-21)保留两个 PR 与兼容限定；Ch48 既有拒绝后恢复已接受状态的逻辑没有改变，不增加版本手册或性能声称。

### [EverOS v1.7.1](https://github.com/EverMind-AI/EverOS/releases/tag/v1.7.1)

实际发布原件 Changed（11-20，`f1fa762`）：同一 memcell 的 episode 事件发布一次，atomic facts 抽取与聚类 embedding 分别在 owner 间复用；逐 owner 的更新由单独事件触发，事实条目仍指向对应 owner 的 episode 副本；此前 v1.7.0 的单副本事件仍可按单副本读。摘要由后台处理，只覆盖占位内容，不覆盖中间人工编辑。检索现在用 `top_k` 限 episode，而不是让 fact 和 episode 争同一组槽；只在某条 fact 匹配更好并决定分数时，最多附该 fact 一条。实际消费者的版本兼容和返回对象发生变化，故仅深入受影响部分。它不是新授权机制，也无匹配条件的速度或质量证明。Ch77 已分开[共享写入、访问权和事实状态](../../../../books/part-07-agent/77-memory.md#共享-memory-需要分离选择性写入访问权与事实状态)，并按返回单元和候选预算分别验收；这版触发、读回和具体计算是工程实例，保留在报告，不再为一次升级写成普遍要求。

### 三条有独立证据支持的技术关系

1. **共享权重不是减少执行步。** [11-17 的 Folding Language Models](../../11/17/README.md#folding-language-models-into-themselves)以共享权重加逐步差额保留原深度；Inkling 2 Mini 则从训练中选择共享层段并实际增加迭代。两条是不同设计分支，不是演进的前后版。做容量规划时分别记存储、每轮 KV／状态身份、完整生成的执行次数；出 token 变少只降低一项成本。
2. **新评测该先校准量尺，而非补出一条平滑曲线。** [11-21 CompAct-Bench](../../11/21/README.md#compact-bench-a-benchmark-for-working-context-compaction-in-long-horizon-agent-tasks)校准同一目标字符保留比例，固定继续执行器与剩余步数，比较恢复边界的外部状态；CoffeeBench v2 同时改了环境和执行接口，不能用前后榜单做这种归因；METR 则在同题多阈值与估计人类时间上明确数值的来源。三项测的是不同对象，不能互相验证模型排名，实际可复用的是对照、量尺和分母的约束。
3. **证据要锁定完整部署组合。** vLLM v0.34.0 的新定容改变 engine 先交给 worker 的预算和最终提交；同周 FlashInfer 或 Transformers 更新自己的接口，不会自动改变该 vLLM 已声明的 FlashInfer `0.7.3`、Transformers `>=5.16.1,<5.23.0` 支持组合。分别验证 engine、worker/backend 和替代路径；不能用「都是当周最新」替交集做验收。

## 5. 缺口与下一步

11-22 具名来源补查已完成；原独立通过和旧候选日期全部保留，新增 EverOS v1.7.1 的独立复核见 §6 和[补查证据](./_sources/SUPPLEMENT_20261122.md)。无普通待办。以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言，也不支持总体安全或性能保证；各项给出定点重开条件。

- 七份 Daily 的 [Google Research Pubs](https://research.google/pubs/) 与 [FAIR Publications](https://ai.meta.com/results/?content_types%5B0%5D=publication)缺可读、可证日级切片。仅在可读官方日期目录或能独立确认日期的具名原件就绪时补对应分支。腾讯混元官方 Research 继续沿用 [Daily 存证](../../11/_sources/daily-20261121/OFFICIAL.md)：平台 Stop 未解除，不访问、不重试、不换入口；只在限制明确解除且原目录正常可读时重开。
- 日报留存的 [OpenAI system card 日期资格](../../11/18/README.md#5-缺口与下一步)只显示 11-17，未独立建立该卡与 GPT release 的各自公开事件；需要该卡可靠日级发布依据或精确版本，不能从模型 release 借日期或新增评分。Beam [公开正文身份](../../11/_sources/daily-20261121/ARXIV_MODEL.md#首发关系保留beam)不能由 arXiv 公告或现有 PDF `Last-Modified` 倒推；只接受具可信日期的作者版本、档案或明确可比较的当周实质差异。
- Google [TCO-ATLAS](https://research.google/pubs/atlas-automated-tco-oriented-llm-migration-with-agentic-systems/) 只得年份元数据；[OpenReview 原唯一 ID](https://openreview.net/forum?id=belb8ACgYV) 曾具体返回平台 challenge。接受有权读取的同记录正文、版本/发布日期，或作者明示同一精确版本的有日期正式原件；延续原停点，不重试或绕行。
- [Ai2 精选 Papers](https://allenai.org/papers)缺相关主线同周日级目录；时间排序 Latest 的已见片仍有效，是否补齐只看带日的 Ai2 官方片或具名作者首发原件，非历年目录。
- [verl README News](https://github.com/verl-project/verl#news) 仅标月，由资料可证 recipe 搬迁早于本窗，mainline PPO V0 删除的独立公开日不能借迁移文档或提交推断。只在带日 maintainer 公告、正式 tag/release 或同一删除决定的有日期官方原件到达时复开；当前不评分入表。

窗外、不阻塞本周：World Labs Atlas 正文 11-12 与 Thinking Machines 4-bit 正文 11-13 已确定不属于本窗；不启动上一周，也不改 Daily 原档。

## 6. 复核

**11-22 来源补查复核。** 复核者：`/root/w42_rebuild`（非增量作者），结论：通过。实际核 `f1fa762` 发布原字段、Changed 的检索返回对象、双事件分工、单副本旧 payload 和摘要占位边界；确认与 W46 范围删除不是同一变化，原 10 项不重审、不改期。对照 Ch77 既有计数及共享边界，版本案例仅报告。根据复核收窄“分析只做一次”为具体可复用的两类操作，并明确至多附一个参与得分的 fact。无新 Books 写入。

以下为原报告独立通过记录。

复核者：root（非作者）

结论：通过

独立核了七份日报的交接窗、各自通过状态与 401 条事件的归并，重点回核 Kimi Code、Qwen Code 和 Duplex；没有移动原日报候选或把 398 个复用家族算作新审。对照 14 个日频、29 个周频和本次 OpenReview 触发的实际切片与停点，并核对具名 Hugging Face 作者原文。十个新增家族逐项核原发布和必要证据：固定/变循环并非同权重，METR 的估计/实测锚与共同量尺分开，Beam 的运行观察不等于原技术报告重新首发，评估适配的比较不等于完整成本，CoffeeBench 两个同日 tag 只计 v2 新事件。工程项核到了 exact release 及相关 PR/tag 的变化；5～6 分只在明确影响修订、发布兼容或执行正确性的局部加深，不重读无关版本。

定点复核 Ray 旧分支回补、Prime 产品与历史回顾、World Labs 窗外条目，以及 Ai2、verl 主线公告和 ATLAS 等受限边界；不把已读部分推成全目录覆盖，也不复访明确停止的入口。复核修正了 CompAct 的字符保留比例、合并 adapter 的控制变量及两处证据锚点。Ch50 独立写前、写后核对实际正文和相邻职责：旧版 Engine 请求职责保留，撤掉的是 GPU Runner V1；启动保址与捕获后定容不等于运行期伸缩。同利用率容量反例和 TPOT 反侧仍紧邻主张。未运行训练、GPU 性能或安全复现实验。
