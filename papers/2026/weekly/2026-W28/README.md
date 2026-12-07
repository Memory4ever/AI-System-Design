# Weekly Research — 2026-W28

**规范：** V3
**窗口：** 2026-07-05 ～ 2026-07-11
**窗口说明：** 按 2026-11-22 恢复缺周、复用已验 Daily 不移动既有候选的授权，检查当前七个北京时间自然日；[旧 ISO 周全文](./_sources/RESEARCH.md#冻结旧档)的 2026-07-06～07-12、身份、日期、评分及有效证据保持原样。旧 Gate 不是本轮验收。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T18:30:33+08:00

## 1. 结论

**共享一个 batch 不等于共享一个 loss 分母。** Prime 的 Algorithms layer 把算法产出的逐 token 信号交给共享 trainer，分别归约策略梯度、监督和参考 KL；增加只用于监督的观察 token，不必稀释同批原有的策略梯度项。这一差额已写入 Ch33 并经非写入者读回。推理发行也暴露了两个应分开的合同：GLM-5.2 的推测路径选哪一份稀疏索引作为后续草稿的起点，和融合 TopK 的每个输出槽是否都能安全交给 paged-KV 消费者。Transformers 的兼容补丁则说明内部归一化即使不改变值，也不能默认获得自定义配置的写权限。

本轮新增 **7 个周级家族**，4 个完成受影响内容的深入审阅、3 个完成标准审阅；1 项写入 Books，其余仅报告。EverOS 的可复查评测入口与分步 artifacts 不证明首页指标可复现；Robostral 的模型发布与稍后 arXiv 稿不是同一事件；METR 的研发效率数字是条件模型推断，不是实测。七个已验日窗及 30 个旧档家族分开保存，不相加或重复评审；已知来源缺片及不采用的子主张见 §5。

## 2. 来源覆盖

[逐日入口、原始证据与独立回执](./_sources/RESEARCH.md#七个日窗)覆盖本窗七日。[发行字段和停止点](./_sources/RESEARCH.md#发行原字段与停止点)分清 release、分发包、文章、PR 和 commit；以下“无窗内命中”仅对实际列出的公开切片成立。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七份 Daily Research 已见卡与具名事件；07-09 北京窗复用 07-10 Daily §2／§5 | 受阻 | Jul09 未见的历史尾片遇既有挑战，不重试或换通道 |
| SRC-ANTHROPIC | 复用具名公开研究及既有审阅限制，不重读已验事件 | 已检查 | 双用与攻防附件不扩大，不外推技术安全性 |
| SRC-GOOGLE-AI | 复用日级 DeepMind 和 Google Research Blog、具名官方正文及已见 Publications | 受阻 | Publications 的 07-05～11 历史日片不能由现年级目录或 Blog 代签 |
| SRC-META-AI | 复用 FAIR/Meta Blog 可读片及具名论文 | 受阻 | 07-05～11 Meta Research 动态日级目录缺片 |
| SRC-QWEN | 复用已见 Blog/官方技术稿；旧 Qwen Code 周更保原字段 | 受阻 | 07-11 迁站 Research 可见目录不含 2026 切片 |
| SRC-DEEPSEEK | 复用官网 Research/News 及 DSpark 等具名原稿 | 已检查 | 明确原稿边界，不补扫普通 commits |
| SRC-MOONSHOT | 复用 Platform Blog 和 GitHub 指定日级技术入口及真实核回路由 | 已检查 | 限可读发布与具名版本 |
| SRC-TENCENT-HUNYUAN | 复用七份 Daily 的历史停止与已存可用判断；不发请求、不换通道或委派 | 受阻 | 未覆盖的历史研究日切片，见 §5 |
| SRC-ZAI | 复用逐日 Research、发布说明，以及具名版本事件 | 已检查 | 限原已验目录与具名发布 |
| SRC-BYTEDANCE-SEED | 复用日级 Research、Public Papers 与实际具名发布日期 | 已检查 | 不把推荐或目录更新当新的论文公告 |
| SRC-BAIDU-ERNIE | 复用日级技术 Blog 和具名仓库发布 | 已检查 | 限实际公开稿，不推断内部训练部署 |
| SRC-XIAOMI-MIMO | 复用日级实际 Papers/Blog、具名日期复核 | 受阻 | 07-05 的 blog1 无身份日期壳；已恢复的其余原件不重开 |
| SRC-MINIMAX | 复用中英发布 Blog 和可见当前 Agent/Code 目录 | 受阻 | 07-05～11 Agent Tech Blog 旧段不以迁站后目录替代 |
| SRC-ARXIV | 复用七份 Daily 实际题域、日期筛选、证据与已核反例；定点对照旧身份 `2607.08758`、Sakana 同作者早稿、Robostral 具名后发稿 | 受阻 | 原日公告、早稿、历史修订与中心争议按七日 §5 隔离；不重扫分类 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 08-04→07-09 Studio→07-08 Navigate→07-02 Leanstral；两本周原页已读 | 已检查 | 只证本周官宣与作者当时披露，不倒填后发 arXiv 正文 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 当前精选仅年/会议，另查 [Latest offset 9](https://allenai.org/research?o=9)／[offset 12](https://allenai.org/research?o=12) 07-13 Shippy→06-29 DiScoFormer→06-25 hybrid | 受阻 | 只能闭已见 Blog 日期切片；历史 Papers 日级专题切片缺失 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 09-22→03-03；[Blog p1](https://bfl.ai/blog) 07-23 技术卡→06-18 G7→06-17 案例 | 已检查 | 主题内公开相邻卡夹窗；不推断未列方案 |
| SRC-PHYSICAL-INTELLIGENCE | 沿用既有停止，不请求、不转交、不替代取回 | 受阻 | 需合法提供本周官方原件或先明确限制解除 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 07-28 R2S2R→06-03 taxonomy；News 07-21→02-18 | 已检查 | 限公开有日期的研究和技术稿 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 2026-07-26 合作→2025-07-03 更新 | 已检查 | 不推断未公开进展 |
| SRC-REFLECTION-AI | 独立 [Blog](https://reflection.ai/blog) 2026-10-05 Beam→2025-08-09；Newsroom 从未在本窗重取或读取旧响应 | 受阻 | 该 Blog 不是被停止子入口的代理，不授历史完整性 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 所见 03-10 launch 至当前列表止 | 已检查 | 仅有日期的公开条目，不推断未披露工作 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 07-31→07-10 愿景→05-11；[News](https://thinkingmachines.ai/news/) 07-15→06-30→05-19 | 已检查 | 07-10 愿景回链旧机制，不计独立技术发布 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 07-12 verifiers→07-08 融资→07-06 算法→06-22 1T；定点核算法正文和 0.2.0 正式包 | 已检查 | 07-14 prime-rl tag 和 07-12 博客不入当窗；#2746 普通页超时，不声称核发布日历史补丁 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 07-13→07-10 Picbreeder→07-06 Translate→07-05 Sheaf→07-04 BBO；组织仓库只定位具名项目 | 已检查 | 宣传、产品或同早稿不重计；晚出 PMLR 不是 07 月首公开 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 06-11 早期结果和 05-13／14 新闻；复核可见日期段 | 已检查 | 不重开 W24 已停止精确 API，不把当前官网当未出历史稿证明 |
| SRC-MIND-LAB | [Publications / Updates](https://macaron.im/mindlab) 07-16 REPL→06-07 Preview，07-21 V1 另记 | 已检查 | 不从后发版本倒推，未触达既有 HF 精确停止页 |
| SRC-SAND-AI | [MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases) 无正式卡；[MagiAttention p1](https://github.com/SandAI-org/MagiAttention/releases) 09-15 v1.1.2→05-21 v1.1.1 | 已检查 | 只判正式发布入口，不扩全组织普通 commits |
| SRC-EVERMIND | [Blog](https://evermind.ai/blogs) 07-14 LangGraph→07-10、07-08 导读→07-03；[EverOS Releases p3](https://github.com/EverMind-AI/EverOS/releases?page=3) 07-20→07-07 v1.1.1→06-24 | 已检查 | 导读不入选；独立核公开 release 和 exact tag benchmark README，不请求此前停止的递归树 API |
| SRC-METR | [Research](https://metr.org/) 07-21→05-19、Updates 07-28→06-26、[Notes](https://metr.org/notes/) 07-22/24→07-08→04-21；读具名模型敏感性正文 | 已检查 | 不把有条件模型或原始代码量代理当足量的 R&D 实测 |
| SRC-PYTORCH | [Releases p1](https://github.com/pytorch/pytorch/releases) 07-09 北京 v2.13.0→06-18 v2.12.1 | 已检查 | 既有 v2.13.0 旧发行分数/日期保持，不计第二个家族 |
| SRC-MEGATRON-LM | [Releases p1/p2](https://github.com/NVIDIA/Megatron-LM/releases?page=2) 07-21 core_v0.18.2→06-23 core_v0.18.0 | 已检查 | 限公开发行卡；不重开既有精确停止 |
| SRC-DEEPSPEED | [Releases p1](https://github.com/deepspeedai/DeepSpeed/releases) 07-23 v0.19.3→06-17 北京 v0.19.2 | 已检查 | 不扩普通 PR |
| SRC-VERL | [Releases p1](https://github.com/verl-project/verl/releases) 08-14 0.9.0→06-01 0.8.0 | 已检查 | 依赖变更不算本项目发行 |
| SRC-VLLM | [Releases p2](https://github.com/vllm-project/vllm/releases?page=2) 07-14 v0.25.1→07-12 北京 v0.25.0→06-30 v0.24.0 | 已检查 | v0.25.0 虽写 07-11 UTC，仍窗外，不从依赖版本倒填 |
| SRC-SGLANG | [Releases p1/p2](https://github.com/sgl-project/sglang/releases?page=2) 07-14 v0.5.15.post1→07-11 v0.5.15→06-27 v0.5.14 | 已检查 | 只加深明确受影响的索引与输出契约，不泛扫 PR |
| SRC-TRITON-LANGUAGE | [Releases p1](https://github.com/triton-lang/triton/releases) 08-29 v3.8.0→06-18 v3.7.1 | 已检查 | Triton 编译语言，与推理服务器分开 |
| SRC-FLASHINFER | [v0.6.14](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.14)→[v0.6.15](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.15) 联合 [PyPI 包版本](https://pypi.org/pypi/flashinfer-python/json) 07-02→07-17 | 已检查 | SGLang 的 kernel/A2A 接入不倒签新的 FlashInfer release |
| SRC-NCCL | [Releases p1](https://github.com/NVIDIA/nccl/releases) core 06-05→08-11、python wrapper 06-12→08-12、EP 06-09 | 已检查 | 分开产品，未请求此前停止的递归树 API |
| SRC-HF-TRANSFORMERS | [Releases p2/p3](https://github.com/huggingface/transformers/releases?page=2) 07-16 北京 v5.14.0→07-11 v5.13.1→07-04 v5.13.0 | 受阻 | release 和 #47245 可用；精确 #47174 单次 429，细粒度结论隔离，不改为零命中 |
| SRC-KSERVE | [Releases p1](https://github.com/kserve/kserve/releases) 07-17 北京 0.20.0-rc0、07-15 0.18.1→06-14 0.19.0 | 已检查 | 按 release 日期，不按版本数值排序 |
| SRC-RAY | [Releases p1](https://github.com/ray-project/ray/releases) 07-18 北京 ray-2.56.1→06-30 ray-2.56.0 | 已检查 | 限公开发行卡 |
| SRC-MCP | [Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 05-29 RC→07-29 北京 GA；[官方 Blog](https://blog.modelcontextprotocol.io/) 06-29 多语言 beta→07-27→07-28 | 已检查 | 两入口均无中间具名规范发布；不重开既有精确停止 |
| SRC-OPENREVIEW | ICML 当窗触发；[官方会期与 PMLR](./_sources/RESEARCH.md#主题筛选和跨周核对)定位两篇同早稿及后发正式版，复用 07-08／10 Daily 具名早稿限制 | 受阻 | ICML virtual JavaScript 壳／robots 已停止；旧 OpenReview 限制未解除，PMLR 09-29 不能代签 07 月会议版公开日 |
| SRC-USENIX | 邻窗 [OSDI ’26](https://www.usenix.org/conference/osdi26/technical-sessions)的全体可读 proceedings 开始 07-13 PDT；ATC 2026 路由回上一届 | 已检查 | 只查当年正式发布日；不把提前注册访问当公开，也不扩全会 |
| SRC-TENSORRT-LLM | 受 SGLang `flashinfer_trtllm_routed` 接入触发，定点查 [上游 p2](https://github.com/NVIDIA/TensorRT-LLM/releases?page=2) 06-30 rc20 →07-16 北京 rc21 | 已检查 | 本窗下游集成不等上游新发行；不访问既有精确停止 |
| 表外：[Prime verifiers 发布](https://github.com/PrimeIntellect-ai/verifiers/releases/tag/v0.2.0) | 被同机构技术博客触发，核 exact v0.2.0 与 PyPI 发布认证，包与后发 Blog 分账 | 已检查 | 只核包新增接口，不把 v1 预览当成熟接口或完整兼容认证 |

未见其他按需入口的具名当窗触发；不是对它们做了全站日历扫描。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [prime-rl Algorithms layer](https://www.primeintellect.ai/blog/algorithms-layer) | 2026-07-06 | 同一物理 batch 混跑每环境算法，成员资格和归约分母仍按 loss 分量分账；2 + 2 + 2 = 6 | 深入完成 | 整合 — `TRAIN-GRPO`，[Ch33 Loss Reduction](../../../../books/part-04-training-system/33-grpo.md#loss-reduction-也在重写-credit-权重) |
| [EverOS v1.1.1](https://github.com/EverMind-AI/EverOS/releases/tag/v1.1.1) | 2026-07-07 | 将记忆检索候选改为全局 top-N 竞争，并用分阶段评测文档界定消费边界、修复知识层并发写入；2 + 2 + 2 = 6 | 深入完成 | 仅报告 — 具体检索与事务变化限该发行；未证完整记忆一致性或通用性能 |
| [Mistral Robostral Navigate](https://mistral.ai/news/robostral-navigate/) | 2026-07-08 | 视野内以图像坐标提出 waypoint、视野外回到机体位移，动作接口随可见证据切换；2 + 2 + 2 = 6 | 标准完成 | 仅报告 — 单模型与指定协议证据，不扩大 Ch26 的坐标、校准或低层控制合同 |
| [METR：由合并代码量推断研发人员产出](https://metr.org/notes/2026-07-08-anthropic-researcher-uplift/) | 2026-07-08 | 把代码产出代理与全部工作产出分离，用可替代性和质量假设解释同一观察量；2 + 1 + 2 = 5 | 标准完成 | 仅报告 — 估算不改 Ch66 已有的代理／反事实区分，不写成实测量尺 |
| [SGLang v0.5.15](https://github.com/sgl-project/sglang/releases/tag/v0.5.15) | 2026-07-11 | GLM-5.2 MTP 草稿复用的稀疏索引对齐 verified anchor；另一条 TopK 融合路径对缺位显式写 sentinel；2 + 2 + 2 = 6 | 深入完成 | 仅报告 — anchor 的实现/效果限当时机型，填充修复限对应消费者版本 |
| [Transformers v5.13.1](https://github.com/huggingface/transformers/releases/tag/v5.13.1) | 2026-07-11 | 自定义模型的只读配置不能因一次 no-op layer-type 归一化被无条件改写；2 + 2 + 1 = 5 | 深入完成 | 仅报告 — 具名的加载兼容事实，非通用 ABI 或自定义模型保证 |
| [verifiers v0.2.0](https://github.com/PrimeIntellect-ai/verifiers/releases/tag/v0.2.0) | 2026-07-11 | 独立表达任务、harness 与 runtime，并把固定执行的 message graph 和评分分开回读；2 + 2 + 2 = 6 | 标准完成 | 仅报告 — 接口是预览，未授跨 runtime、预算与 harness 的同等评价 |

## 4. 证据与知识整合

### [prime-rl Algorithms layer](https://www.primeintellect.ai/blog/algorithms-layer)

07-06 作者原稿 “Before” 与 “The algorithms layer” 比较原来逐 batch `training_mode`（算法逻辑散落在 orchestrator、采样与 trainer）和按环境声明的替代路由。编排侧声明 rollout 来自在线 policy 还是冻结端点，并生成成员权重、credit 以及需要的 teacher logprobs；trainer 只消费固定的 RL/CE/参考 KL 分量接口。[v0.7.0 精确文档](https://github.com/PrimeIntellect-ai/prime-rl/blob/v0.7.0/docs/algorithms.md#loss-components)将权重为零的 token 排除出该分量的 mask 与分母；权重非零改变分子尺度，单个 token 可以进入多个分量。各分量单独全局计数再求和，因此只新增 CE observations、原 RL 人口不变时，不会通过共享分母稀释原来的 RL 项；不等于训练动态互不影响。原稿的组级 hook 不支持任意依赖图，后发版本再核相同接口而不倒写 07-06 代码或 benchmark。未找到同预算端到端对照、不声称质量增益或实际通信成本，原单目标仍可沿已验快路。

只深入已确认的混合目标分母知识缺口，写到 [Ch33](../../../../books/part-04-training-system/33-grpo.md#loss-reduction-也在重写-credit-权重) 同目标内 reduction/等长配对之后、Adam 更新边界之前，并把跨 rank 归约交回 [Ch41](../../../../books/part-04-training-system/41-deepspeed.md#batch-invariant-必须显式推导)。[实际写后读回](./_sources/RESEARCH.md#ch33-非写入者读回)核过原证与两肩；没有改其他知识 owner。

### [EverOS v1.1.1](https://github.com/EverMind-AI/EverOS/releases/tag/v1.1.1)

`15efd11` 的 Highlights 将混合检索的候选组织为惰性堆与全局 top-N 竞争；这解释检索候选在哪个集合竞争，不保证最后生成一定读对记忆。另一个必要正确性变化在 release Fixes：知识 cascade 的并发 upsert 改为数据库原子冲突更新。[关联发布 PR](https://github.com/EverMind-AI/EverOS/pull/327)的 Reliability 与已合并 `15efd11` 将两项绑定到同一 tag。单条键写入交给数据库，不给跨对象的 cascade、存储/索引两边或整个长期记忆系统授事务保证；合并检查不等持续并发实测。[同 tag runner README](https://github.com/EverMind-AI/EverOS/blob/v1.1.1/benchmarks/README.md) 的 Pipeline、Output、Evaluation methodology 使入库/ready、检索、生成、judge 可以分别定位，和 `run_spec`、逐题证据、失败记录分开；README 的示例报告头仍写 **1.1.0**，类别 5 被排除，评分是 LLM 重复判断的多数票。不能把示例、release 目标和后续当前主页指标相混，更不能单变量归因给 heap。最终只保发布差额与复现路径，未实际执行数据库或 runner；[Ch77](../../../../books/part-07-agent/77-memory.md)已明确存储原子性不授事实资格，未发现此窄版差额需要再写书。

### [Mistral Robostral Navigate](https://mistral.ai/news/robostral-navigate/)

07-08 官宣的 “Navigation via pointing” 把只用 RGB 的下一 waypoint 表达为当前相机画面中的点与到达取向，目标不在画面时切到 robot-local 位移。Point 只是带视图约束的建议，不是已知深度、相机不变性证明或控制执行。公告另披露约 240 万模拟轨迹、树 mask 训练和所报告的 R2R-CE validation seen/unseen 成功率 79.4%/76.6%；训练 token 节省是对逐时间步独立构样，不等端到端训练成本或匹配质量提速。控制器、真实场景分布、失败覆盖和部分基线配置 Not Disclosed（该官宣），不接受跨本体实机安全外推。[同标题 arXiv](https://arxiv.org/abs/2607.20785)为官方文章所链的后发稿，v1 Submitted 07-22 UTC，不能用当前 v3 结果替代该日协议。没有足量证据把这一接口示例升级成 [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#坐标系归一化是-representation-到-action-schema-的桥) 的普遍控制规则。

### [METR：由合并代码量推断研发人员产出](https://metr.org/notes/2026-07-08-anthropic-researcher-uplift/)

07-08 Notes 的 “Introduction”“Economic models” 把报道的每人每天合并代码量变化与有效研究产出区分。在简单 Cobb–Douglas 例子里，假设代码质量/冗长可比、非代码**产出**不变，取历史编码时间份额 0.5，8× 代理给出约 2.83× 的**模型输出**。CES 部分允许重新分配劳动时间，非代码**生产率**无提升不等于产出固定；同质代码在不同替代弹性下给出的估算可比 2.83× 高或低，加入代码贡献异质性又改变结果。这是替代性与代码价值假设的敏感性，不是观察到研究有效产出涨 2 倍、更不是随机对照。原作者明确指出代码冗长、低价值代码与未披露的内部数据；两个时代市场/组织/工作负载也未在这篇随笔中控制。仅保条件解释，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)继续按代理人口与反事实分账。

### [SGLang v0.5.15](https://github.com/sgl-project/sglang/releases/tag/v0.5.15)

Release 的 GLM/DeepSeek 分类明示两条不同路径。[IndexShare #29787](https://github.com/sgl-project/sglang/pull/29787) “Summary” 把种子从已开始草稿 decode 的 step-0 移到 draft-extend，即刚经目标模型验证的最后 token 所对应状态；GLM-5.2 NextN **draft-decode** 的 step-0 及以后可共享这个索引，缺种子仍可回退 step-0 重算。非 DSA/MTP 路径不改变，也不代 target verify。作者的同模型 TP4、NVFP4/FP8 KV、greedy、3 次每臂数据里，长上下文稀疏的 OpenHands 平均接受长 5.115→5.177，短密集集的变化在噪声量级；原声称的跨框架大差异被重复输出反例降级。这些是接受长度、不是请求延迟或随机输出等价。

当窗也有真实回退与负证：[#30842](https://github.com/sgl-project/sglang/pull/30842)于 `07-11T06:48:54Z` 合并到 **NPU regression** 分支，不是从已经发出的 v0.5.15 删去该机制。同个原 conversation 链到 [#30854](https://github.com/sgl-project/sglang/issues/30854) 的 PD 分离解码变批问题，说明种子能复用不等于种子身份跨状态边界天然齐全。后续 [#30839](https://github.com/sgl-project/sglang/pull/30839) 提出显式有效性、跨角色传递和缺种子重算，[#31083](https://github.com/sgl-project/sglang/pull/31083) 合入发行分支及 [v0.5.15.post1](https://github.com/sgl-project/sglang/releases/tag/v0.5.15.post1) 都在 07-14；不以它证明当窗 tag 已解决 PD、变批或图 replay 稳定性。

受影响的正式正确性修复是 release 所列 [#30559](https://github.com/sgl-project/sglang/pull/30559)（原 [#30512](https://github.com/sgl-project/sglang/pull/30512) 的 “Motivation”／“Modifications”／“Accuracy Tests”）。融合 TopK 在候选收集容量饱和且边界同桶时可能无法写齐，旧输出缓冲不能默认是有效 paged-KV 索引；修复用既有 no-token sentinel 显式覆盖剩余槽位，消费者不把旧数据当有效候选。作者在指定 GLM-5.2 运行环境诊断并报告该失败消失，cherry-pick 原记录同时显示 Base 测试失败、Extra 未通过取消状态，不能拿合并当全矩阵通过。只采用防御性输出契约与作者具名回归，不做漏洞复现，不等于所有后端和全部输入正确、TopK 始终选足有效项或质量不变；release 特定默认、索引布局和修复仍留报告。

### [Transformers v5.13.1](https://github.com/huggingface/transformers/releases/tag/v5.13.1)

本次 release 明确面向 vLLM 消费端，列三条兼容改动。可独立核的 [#47245 conversation](https://github.com/huggingface/transformers/pull/47245)将 `remap_legacy_layer_types` 定位到只读 property（Plamo3）：归一化后若名称未变，不应再 `setattr`。这消除的是一种 no-op 写入引起的实例化失败，不是只读配置真的需要变更时也能改写，更不是跨版本 `AutoMapping`、模型输出正确性或运行性能保证。#47174 返回 429 立即停，不据另一可读原件代签其完整 patch；候选只支持 #47245 此具名修复和 release 对消费者的声明。vLLM v0.25.0 正式发布时间为次日北京，不倒填本事件，未运行加载或跨版本回归。

### [verifiers v0.2.0](https://github.com/PrimeIntellect-ai/verifiers/releases/tag/v0.2.0)

精确 tag `6c64ce6` 的 Highlights 把序列化 `TaskData` 与 `Task` 的生命周期、工具、奖励、评测分开；`Taskset` 供任务、`Harness` 供执行策略、runtime 供执行环境。Trace 的 message graph、任务标识、reward、错误与 token/timing 记录供离线回评分。与把这些规则一起封进单一环境相比，可固定任务分支而换 harness，或固定轨迹而换评审器，前提仍是协议适配、工具/环境状态、截止条件和预算一致；离线改判不等运行另一 harness。[同 commit 的包证明](https://pypi.org/project/verifiers/0.2.0/#provenance)支持发行身份，非对照实验。[次日博客](https://www.primeintellect.ai/blog/verifiers-v1)区分保真代理与训练 token 记录，只作为后来说明，不把合成图节省或生产规模断言代入当窗发行。预览版本具体接口不改 [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的评价与执行身份分责。

## 5. 缺口与下一步

以下为**本窗终态保留项**，不用于正面证据、Books、性能或无遗漏判断；只按各项所列条件定点重开。

- **日频历史差额及具名冲突。** [七个日窗](./_sources/RESEARCH.md#七个日窗)逐一链接到原报告 §5：Google/Meta 日片、MiniMax 旧 Agent 目录、07-09 OpenAI 年代尾片、07-05 MiMo 无身份卡、07-11 Qwen 迁站、EdgeBench `2607.05155`、Train Smarter `2607.04969`、TSALM `2607.06973`、SC-Flow 同核心早稿、精确 arXiv 联合界与已隔离中心命题。重开只需对应官方历史目录、能确立同身份 BJT 公开日的原件或实际修改的关键方法/反证；不重新处理七个 Daily。腾讯混元精确停止延续，须许可解除或合法提供具名原件才重开；当前浏览器与搜索替代均未做。
- **Physical Intelligence 和 Reflection Newsroom。** 不使用已停止入口或其替代检索。合法提供的当窗正式原件或访问条件明确解除时，仅恢复对应来源日片。Reflection 独立公开 Blog 只支持自身检查结论。
- **Ai2 Papers、ICML/具名 OpenReview。** Ai2 Latest 日期卡不代 Papers 主题下的历史日片；只重开可归日期与正文的官方快照。ICML virtual 仅 JS 壳并遇 robots 停止，需届时合法可读的具名 session 版本及日戳，方能把独立 07 月版本与更早作者稿、9 月 PMLR 区分；旧 OpenReview forum/API 仍停，不绕过。仅会期和标题均不算新增候选或无遗漏。
- **Transformers #47174** 精确 PR 429：只锁其补丁内容、所涉模型和回归；等同一精确原件合法可用后只审此子变化，不重做 #47245 的已经审阅结果。不据 #47174 推断加载兼容矩阵。

窗外事件只作相邻归属线索：vLLM v0.25.0 的 07-12 BJT、verifiers 博客 07-12、prime-rl v0.7.0 的 07-14、Robostral 的后发 arXiv 与 OSDI、ICML 的独立正式出版。保候选旧记录，不自动启动其他周或日报。

## 6. 复核

复核者：`root`（非本周报告作者）；Ch33 写后复核：`w28_recover`（非书稿写入者）。

结论：通过

核七份日报及 43 个到期源、具名触发与旧 30 个评分家族的可复原原件。逐项复核本轮七个家族：Prime 的作者和发行日期分别确定，分量归约确实已写入 Ch33 并非写入者读回；EverOS 不把复现 runner 或较旧报告头当同版表现；Robostral 发布只采用动作接口；METR 的 CES 可上、可下，修正文案不以代理当实测；SGLang 区分照常发行的 anchor、NPU 分支撤回和下一版修补；Transformers 只采用独立可读的 no-op 兼容修订；verifiers 分开发行、包和官网解释。抽查 Studio、Thinking Machines、Sakana 早稿以及 ICML/OSDI 窗边，未重审普通宣传卡和日频清单。具名 429/robots 和历史窗口保留不用于正面证据。

V3、局部 Markdown 引用、空白检查与修改范围核对通过；机器不判断证据或覆盖语义。
