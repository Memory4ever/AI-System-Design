# Daily Research — 2026-08-14

**规范：** V3
**窗口：** 2026-08-13T09:00:00+08:00 ～ 2026-08-14T09:00:00+08:00
**窗口说明：** 用户授权只补遗漏；上行 09:00 滚动窗与原 39 项候选的日期、评分、链接和有效证据继续保留。
**补充窗口：** 2026-08-13 ～ 2026-08-13
**冻结候选日期：** [原报告](../_sources/daily-20260814/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T19:12:52+08:00

## 1. 结论

**8 月 13 日补窗。** 新增 55 个家族：52 个 arXiv 论文事件及 3 个厂商发布。服务版本应分别记协议、预览资格和会话状态；Harness-IF 以无规则探针区分自然默认行为和真正的规则冲突；B300 审计说明部署前不能用芯片规格或成功加载替代实际 kernel 的首次执行验证。55 项已完成适用审阅和独立验收；5 项架构或评价原则由现有 Books 正文覆盖，其余只保留为受限结果或版本事实，没有写书稿。原窗口与原 39 项有效证据不改。外部日期及目录缺口单列，验收不代表所有来源均可检索。具体范围见[来源与筛选记录](../_sources/daily-20260814/SUPPLEMENT_20261121.md)。

**原滚动窗（冻结）。** 本窗 14 个 Daily 来源均已检查。arXiv 官方公告批次跨分类去重后共有 511 个身份；独立复核重新逐项阅读全部标题，并对边界项阅读全文摘要后保留 38 项，MiniMax 官方技术博客另有 1 项精确落窗，因此冻结 39 个候选。候选率为 7.6%。AI for Science、领域应用、单一任务调参和只给局部 benchmark、未改变 AI System contract 的材料均在分母前关闭。

39 项均已核对 exact-v1 或 creator-primary 正文、withdrawn 状态并完成 Source Review；本报告只对 3 项展开 Deep Analysis。独立复核将原 20 项整合提案收紧为 10 项，另外 29 项由 Books 现有命题完整覆盖。10 项长期机制增量已写入对应正文，写后语义、owner 与相邻衔接复核通过，日报闭合。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 1,421 条 [官方 RSS](https://openai.com/news/rss.xml) 按时区过滤 08-13；公开 3 条：Ultrafast、Builder guide 及不属范围的任命公告。Builder guide 的 ARC 干预已见于 07-29 原报告，客户样本不支持独立因果效应 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 夹窗目录及 [Multiagent](https://www.anthropic.com/research/multiagent-systems) 原页；展示 08-13，JSON-LD 与 OG 同为日期归一 00:00Z，不证明首次放行在北京时间哪一日 | 受阻 | 见 §5 |
| SRC-GOOGLE-AI | DeepMind Research、Google Research Publications 的可见目录，加 [Gemini 3.7 Flash 公告](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-3-7-flash/)与[作者卡](https://deepmind.google/models/model-cards/gemini-3-7-flash/)；主公告原始 `2026-08-13T17:00:00+00:00` 属北京时间 08-14 | 已检查 | 仅声称可见目录与具名官方日期，不声称逐日历史目录完整 |
| SRC-META-AI | Research 可见主页、FAIR Publications 入口未能恢复有效目录，按 Meta 官方站限定本窗和主题定点补检 | 受阻 | 缺当时官方 publication 目录的对应切片，见 §5 |
| SRC-QWEN | 旧 Qwen Blog 已迁移；[Qwen3.8 News](https://github.com/QwenLM/Qwen3.8#news) 的权重在 08-12 与 08-14；技术更新线索定点核 [Qwen Code v0.21.11 官方 tag](https://github.com/QwenLM/qwen-code/releases/tag/v0.21.11) | 已检查 | 发布时间以 tag Release API 为准，不用仓库活跃时间或聚合文章重计前四次发布 |
| SRC-DEEPSEEK | 官方 Research & News、[中文 API 变更记录](https://api-docs.deepseek.com/zh-cn/updates/)在本窗命中 V4 Pro GA，范围为版本、协议和思考强度 | 已检查 | 新价格明确在 08-17 才生效，不算本窗机制 |
| SRC-MOONSHOT | Kimi 平台 Blog 可见最近日期 2025-11-07，MoonshotAI 仓公开材料和限定窗口域线索，无 08-13 可钉技术事件 | 已检查 | 无历史逐日 Blog 快照，不认首页全量回溯 |
| SRC-TENCENT-HUNYUAN | 原 Research“全部”动态表面已明确停止，不再打开或换通路。原稿 ELR 日期冲突不能代替补窗覆盖 | 受阻 | 缺可用的既有目录切片；ELR 冲突见 §5 |
| SRC-ZAI | 官方 Research 的 GLM-5.2/5.3 夹窗、zai-org 项目与 API notes；未见 08-13 有独立技术事件 | 已检查 | 不扩扫常规提交，目录日期不是精确服役时刻 |
| SRC-BYTEDANCE-SEED | Research / Blog、Publications 近邻及官方组织；Harness-IF 的列表日与 arXiv 官方公告日分开核验，算一个家族 | 已检查 | 作者站 08-12 仅为目录，不是可证早公开的冻版全文 |
| SRC-BAIDU-ERNIE | 技术博客、Research 和官方仓可见近邻条目，限定日期的补检未见可钉 08-13 的新机制 | 已检查 | 仅限可见切片，不以仓库更新时间推首发 |
| SRC-XIAOMI-MIMO | Paper/Blog 可见页面及官方仓，部分卡片无日期，限定日期的主题补检未见原始独立事件 | 已检查 | 无完整逐日目录可对应 |
| SRC-MINIMAX | 中英 Research／Agent 技术博客／组织仓的本窗切片；Music 3.0 的 `2026-08-13T13:33:59.000Z` 与旧原窗已审项相同 | 已检查 | 家族复用，不作为补窗新增 |
| SRC-ARXIV | 七组主题查询加 12 类官方月度列表的相关标题窄带补检；本日报 52 个新增 v1 公告按单次事件处理，旧条目仅按确切家族去重。见[查询、停止点与日期原字段](../_sources/daily-20260814/DISCOVERY_20261121.md) | 受阻 | 相关但联合界跨日的命名线索隔离在 §5，不冒作已检查无遗漏 |

没有触发按需来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Thought-Aware KV Cache Compaction](https://arxiv.org/html/2608.12331v1) | 2026-08-14T08:00:00+08:00 | 用 reasoning block、adaptive budget 与 pivotal token 管理 KV compaction；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`INFER-KV-CACHE`，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Governed Persistent Memory](https://arxiv.org/html/2608.12476v1) | 2026-08-14T08:00:00+08:00 | source-bound admission、bitemporal state 与 fail-closed release；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`AGENT-MEMORY`，[Ch77](../../../../books/part-07-agent/77-memory.md) |
| [Jagged Judges](https://arxiv.org/html/2608.12645v1) | 2026-08-14T08:00:00+08:00 | judge accuracy 之外增加 re-prompt、challenge、persistence 稳定性；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [SteerBench-Work](https://arxiv.org/html/2608.12654v1) | 2026-08-14T08:00:00+08:00 | 在工具副作用前评估 proceed/hold commit gate；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [CAKE](https://arxiv.org/html/2608.12629v1) | 2026-08-14T08:00:00+08:00 | hardware-aware kernel agent 的 typed schedule IR、验证器与局部诊断；3 + 3 + 3 = 9 | 深入完成 | 整合：`INFER-TENSORRT-LLM`，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Contract-Grade Kernel Verifier](https://arxiv.org/html/2608.12700v1) | 2026-08-14T08:00:00+08:00 | correctness 从数值 tolerance 扩为 shape、dtype、alias、side effect 等 contract；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Correct Is Not Governed](https://arxiv.org/html/2608.12761v1) | 2026-08-14T08:00:00+08:00 | authority/fact dependency、completion evidence 与 selective invalidation；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW`，[Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [Labels Are Not Endpoints](https://arxiv.org/html/2608.12880v1) | 2026-08-14T08:00:00+08:00 | 沿 execution→request→stimulus 追踪 treatment leakage；3 + 3 + 3 = 9 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Agent Behavioral Contracts II](https://arxiv.org/html/2608.12895v1) | 2026-08-14T08:00:00+08:00 | 在不假设组件独立时认证多 Agent 组合可靠性；3 + 3 + 3 = 9 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [InFactPlanner](https://arxiv.org/html/2608.12915v1) | 2026-08-14T08:00:00+08:00 | trace/hardware/site/PUE/WUE/grid 组成 geo deployment what-if；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`PLATFORM-COST`，[Ch70](../../../../books/part-06-ai-infrastructure/70-cost.md) |
| [Action-Conditioned Predictive Consistency](https://arxiv.org/html/2608.12939v1) | 2026-08-14T08:00:00+08:00 | 用同动作 rollout 检查 latent world state 是否保持 bisimulation-like consistency；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [The Objective Is the Bottleneck](https://arxiv.org/html/2608.12959v1) | 2026-08-14T08:00:00+08:00 | 区分 world-model prediction state 与 planner objective 的失效；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [FlashDrive](https://arxiv.org/html/2608.12932v1) | 2026-08-14T08:00:00+08:00 | VLA 推理分成 perception、reasoning、action proposal、control 并联合量化；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA`，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [ATOBench](https://arxiv.org/html/2608.12996v1) | 2026-08-14T08:00:00+08:00 | 从首个欺骗 observation 追踪 action、evidence、stop 与 report；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [RAGSieve](https://arxiv.org/html/2608.13010v1) | 2026-08-14T08:00:00+08:00 | query-local 与 corpus-local contrast 检测 RAG poisoning；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`AGENT-RAG`，[Ch76](../../../../books/part-07-agent/76-rag.md) |
| [Latent On-Policy Self-Distillation](https://arxiv.org/html/2608.13040v1) | 2026-08-14T08:00:00+08:00 | 将 privileged context 本身变成可学习 latent state；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Global-Impact Cache](https://arxiv.org/html/2608.13043v1) | 2026-08-14T08:00:00+08:00 | diffusion cache decision 按全程误差传播而非局部相似度；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [TEMPO](https://arxiv.org/html/2608.13057v1) | 2026-08-14T08:00:00+08:00 | 运行时 max-affine 模型按 batch/sequence regime 选 expert-parallel plan；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM`，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Post-Norm under Curriculum Depth Growing](https://arxiv.org/html/2608.13156v1) | 2026-08-14T08:00:00+08:00 | 逐层加深与残差缩放恢复 post-norm 稳定性；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER`，[Ch17](../../../../books/part-02-model/17-transformer-layer.md) |
| [CrEST](https://arxiv.org/html/2608.13179v1) | 2026-08-14T08:00:00+08:00 | verifier 决定 update 方向，teacher 只调制幅度；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [vToken](https://arxiv.org/html/2608.13263v1) | 2026-08-14T08:00:00+08:00 | token liveness 与物理 KV block placement 解耦；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`INFER-PAGED-ATTENTION`，[Ch47](../../../../books/part-05-inference-system/47-pagedattention.md) |
| [Protocol-Level Identifiability Audit](https://arxiv.org/html/2608.13326v1) | 2026-08-14T08:00:00+08:00 | 在模型调用前验证 observation support 是否能识别 estimand；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [StreamTTT](https://arxiv.org/html/2608.13416v1) | 2026-08-14T08:00:00+08:00 | 短 KV 保存当前证据，fast weights 承载长历史；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT`，[Ch22](../../../../books/part-02-model/22-long-context.md) |
| [Long-Horizon AI R&D Agent Evaluation](https://arxiv.org/html/2608.13417v1) | 2026-08-14T08:00:00+08:00 | 以 framing、execution、feedback 与经验复用评估长周期 Agent；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [ContactGuard](https://arxiv.org/html/2608.13438v1) | 2026-08-14T08:00:00+08:00 | 按计划 action chunk 预测接触前 latent consequence 并允许 abort；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA`，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [AlayaWorld](https://arxiv.org/html/2608.13492v1) | 2026-08-14T08:00:00+08:00 | 流式 point cache 与同域 causal VAE 维持可更新世界状态；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [Task-Agnostic Training Data Influence](https://arxiv.org/html/2608.13515v1) | 2026-08-14T08:00:00+08:00 | 用 checkpoint gradient 与终点参数距离描述训练轨迹影响；3 + 2 + 3 = 8 | 深入完成 | 整合：`TRAIN-DATA`，[Ch27](../../../../books/part-04-training-system/27-data.md) |
| [Vero](https://arxiv.org/html/2608.13522v1) | 2026-08-14T08:00:00+08:00 | 证明、实现、repository tests 与 specification audit 组成同一评测单元；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [DARTree](https://arxiv.org/html/2608.13524v1) | 2026-08-14T08:00:00+08:00 | speculative tree 分支执行 autoregressive correction 并保持 lossless verification；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING`，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [QuoteBench](https://arxiv.org/html/2608.13547v1) | 2026-08-14T08:00:00+08:00 | 将 command generation contract 与 execution transport 分开验证；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [LLMs Know the Constraint But Do Not Use It](https://arxiv.org/html/2608.12321v1) | 2026-08-14T08:00:00+08:00 | 区分 constraint knowledge、routing 与 repair，说明提示补偿可能只增加保守偏置；3 + 2 + 3 = 8 | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION`，[Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) |
| [FluctlightDB](https://arxiv.org/html/2608.12365v1) | 2026-08-14T08:00:00+08:00 | 将 Agent 长期记忆明确为带 provenance 的 write/read data model；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`AGENT-MEMORY`，[Ch77](../../../../books/part-07-agent/77-memory.md) |
| [Decode-Branch Transformers](https://arxiv.org/html/2608.12385v1) | 2026-08-14T08:00:00+08:00 | 将新增模型计算只分配给 decode branch，保留单一 primary KV state；3 + 3 + 3 = 9 | 深入完成 | 整合：`INFER-DECODE`，[Ch44](../../../../books/part-05-inference-system/44-decode.md) |
| [Large Language Models Can Follow Instructions, But Not Many at Once](https://arxiv.org/html/2608.12426v1) | 2026-08-14T08:00:00+08:00 | 揭示多个独立约束联合成功率的乘法式坍塌与结构约束的维护成本；3 + 3 + 3 = 9 | 深入完成 | 整合：`AGENT-CONTEXT`，[Ch75](../../../../books/part-07-agent/75-context.md) |
| [Trie Automata for Constrained Decoding over Large Finite Sets](https://arxiv.org/html/2608.12574v1) | 2026-08-14T08:00:00+08:00 | 有限集合约束从通用 grammar compilation 分化为预计算 trie masks；3 + 3 + 3 = 9 | 深入完成 | 整合：`MODEL-SAMPLING`，[Ch20](../../../../books/part-02-model/20-sampling.md) |
| [Practice Makes Unsafe](https://arxiv.org/html/2608.12851v1) | 2026-08-14T08:00:00+08:00 | unsafe success 经 skill evolution 写入持久策略，要求写入与复用双重治理；3 + 3 + 3 = 9 | 深入完成 | 整合：`AGENT-PLATFORM`，[Ch84](../../../../books/part-07-agent/84-agent-platform.md) |
| [InterSAGE](https://arxiv.org/html/2608.13030v1) | 2026-08-14T08:00:00+08:00 | 为跨组织 Agent 增加 identity、capability attenuation 与 delegation audit substrate；2 + 3 + 3 = 8 | 深入完成 | 已有覆盖：`AGENT-MCP` / `PLATFORM-SECURITY`，[Ch83](../../../../books/part-07-agent/83-mcp.md) / [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Does Fixing Break Security?](https://arxiv.org/html/2608.13404v1) | 2026-08-14T08:00:00+08:00 | 迭代 IaC 修复会让已通过的安全约束回归，要求逐轮验证与 stopping gate；3 + 3 + 3 = 9 | 深入完成 | 整合：`AGENT-WORKFLOW`，[Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [MiniMax Music 3.0](https://www.minimax.io/blog/minimax-music-3-0-next-generation-open-weights-production-ready-versatile-music-model) | 2026-08-13T21:33:59+08:00 | 分层 RVQ、Global/Local LM 与 flow decoder 的职责分解；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION`，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Harness-IF](https://arxiv.org/pdf/2608.11727v1) | 2026-08-13 | 从执行证据判逐规则通过，并用同任务无该规则的探针及定标标签拆开自然默认行为与逆默认切片；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不把固定探针家族给出的规则分层上升为每个模型的因果得分或静态指令优先级 |
| [DeepSeek V4-Pro GA](https://api-docs.deepseek.com/zh-cn/news/news260813/) | 2026-08-13 | 模型 ID 不变但支持 Responses 入口和 Pro/Flash 三档 reasoning，服务身份不能只认模型字符串；2 + 2 + 1 = 5 | 深入完成 | 仅报告：版本级协议与投入变化，不证明跨协议等价或内部机制 |
| [GPT-5.6 Sol Ultrafast 限量预览](https://openai.com/index/previewing-ultrafast/) | 2026-08-13 | 将同一型号挂牌为 Standard 与受限的 Cerebras 支撑 API tier，部署时模型能力、承载方式和容量权限分别确认；2 + 2 + 1 = 5 | 标准完成 | 仅报告：限定此时此版本的预览资格与支持边界 |
| [How Can Driving World Models Do Counterfactual Prediction?](https://arxiv.org/html/2608.11601v1) | 2026-08-13 | 固定动作与历史给出的 plausible rollout 不等于同一事件的反事实：需区分事后事实观测和分布级预测；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[Ch25 反事实分支](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)已区分可见事实后继、配对扰动与在线条件 |
| [APEX](https://arxiv.org/html/2608.11688v1) | 2026-08-13 | 同一预测预取可选择 miss 后补齐原 expert 或跳过等待改用已驻留 expert；两条运行分支语义不同，必须独立验收；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-GPU-MEMORY`，[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) 已区分保持原路由的传输重叠与 resident-aware 替换 |
| [Spec Sheets Are Not Kernels](https://arxiv.org/html/2608.11693v1) | 2026-08-13 | 硅规格、具体 ISA、库生成器与实际服务派发可以分别成立却不能合成所需 W8A8 运行路径；首次前向和计数器比仅装权重／认 kernel 名称更有效；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM`，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 的 artifact/target ISA/runtime 路径与实际行为的独立验收 |
| [Three Tokens Force Exponential Feature Rank in Nonnegative Kernel Attention](https://arxiv.org/html/2608.11427v1) | 2026-08-13 | 非负归一化单层单头 kernel attention 的 rank 容量缺口可从第三个 token 出现，不只是超长窗口累积；2 + 2 + 2 = 6 | 标准完成 | 仅报告：精确分离适用狭窄模型/任务类，另立的有限 transcript 结论不扩大到一般混合注意力 |
| [Ripple-Pivot Search](https://arxiv.org/html/2608.11742v1) | 2026-08-13 | 并行扩散解码不只按点过滤置信度，提前承诺中熵位置可改善其他位置的可解码性；需要看整步质量和 lookahead 成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有效性依赖局部模型、采样预算、长度时的信号质量 |
| [QV-PIC](https://arxiv.org/html/2608.12121v1) | 2026-08-13 | 把跨位置缓存误差分成 chat 模板缺失与视觉压缩丢细节：保模板条件并只给相关页高分辨率；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已验证限特定渲染/位置编码接口；没有端到端服务负载与存储摊销量 |
| [REOPD](https://arxiv.org/html/2608.11698v1) | 2026-08-13 | 把超越教师的奖励残差与原始教师对齐分账，只给相容 token 加放大，再用微批统计预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：低分歧不是正确性，适配预算可与固定搜索打平 |
| [Graph-Structured Rubrics](https://arxiv.org/html/2608.12097v1) | 2026-08-13 | 把 criterion 类型、输入端口、规则算子和最终决策解耦，能审查硬门槛是否被均值掩盖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：图形式可复用，某种协议在特定打分集的价值不能外推 |
| [Massive Activations in Hybrid Linear Attention Large Language Models](https://arxiv.org/html/2608.12149v1) | 2026-08-13 | 混合线性注意力的异常激活应按全注意力层之前的峰与跨线性层的持续平台区分，不由一个全局离群阈值解释；2 + 2 + 2 = 6 | 标准完成 | 仅报告：消除时序是受控诊断及机制解释，不是量化或门控收益保证 |
| [Generation as Auxiliary Supervision](https://arxiv.org/html/2608.12209v1) | 2026-08-13 | 生成监督直接进入理解上层造成干扰，可让辅助 embedding 预测只更新共享低层并删除推理侧生成枝；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION`，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 的共享前向、反向写权与模态容量分开选择 |
| [Language-Conditional Dequantization](https://arxiv.org/html/2608.11786v1) | 2026-08-13 | 同 INT3 模型的相对 PPL 修复不能代替逐语言任务质量；量化误差所处层深改变低秩纠补空间；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只支持该校准语言与两种 3B GPTQ 路径，不为所有语种或低比特格式给适配结论 |
| [Qwen Code v0.21.11](https://github.com/QwenLM/qwen-code/releases/tag/v0.21.11) | 2026-08-13 | ACP/Web Shell 的 Goal 从独立 Stop hook 迁入 CLI 的持久化状态与轮次许可，前端仍消费兼容的事件投影；2 + 2 + 1 = 5 | 深入完成 | 仅报告：既有 Goal v3 的消费者迁移，不声明该状态机首次公开或兼容普遍通过 |
| [Rift](https://arxiv.org/html/2608.11521v1) | 2026-08-13 | WAM 动作头在给定终态缓存能消费与生成端能否单次构造该缓存是独立命题；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只在作者的固定 K/V 与 action expert 接口比较，不等可删所有 world rollout |
| [GCPO](https://arxiv.org/html/2608.11674v1) | 2026-08-13 | 用冻结的左右奇异子空间限制 rollout RL 低秩更新写入，区分保留原结构与新任务可更新方向；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定谱投影只在作者 LoRA/on-policy 配置验证 |
| [XBridge](https://arxiv.org/html/2608.11676v1) | 2026-08-13 | 异构模型通信拆成离散实体锚与受训 latent enrichment，不能只匹配 hidden shape；2 + 2 + 2 = 6 | 标准完成 | 仅报告：需开放双方权重/内部状态和训练桥，不推断可替代跨租户协议 |
| [Consolidator](https://arxiv.org/html/2608.11701v1) | 2026-08-13 | 跨边界持久内容不仅被读取，也可变成后续地址选择的输入；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同地址覆盖的可控 toy task，不验证自然语言长程记忆 |
| [When the API Speaks the Wrong Language](https://arxiv.org/html/2608.11715v1) | 2026-08-13 | 工具与参数名均正确时，字符串参数的语言仍可使调用不合约；分层错误度量改变 SFT/RL 比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖作者的多语参数任务与容许策略，不泛化 RL/SFT 排名 |
| [DARC](https://arxiv.org/html/2608.11772v1) | 2026-08-13 | 暂无类型化错误反馈时，先在开发集诊断并裁掉不合适的恢复动作，再冻结 verifier 挑选的尝试顺序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：诊断基于任务族和开发支持，不从恢复分数推断逐例真因 |
| [ExRole](https://arxiv.org/html/2608.11949v1) | 2026-08-13 | 可执行角色同时标识团队分工、token 绑定和可选训练容量，控制角色变化不是只换 agent 名；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两个多跳文本任务与受控 harness，不证明分工普适或路由增益 |
| [Bench2Robust](https://arxiv.org/html/2608.11977v1) | 2026-08-13 | 用场景可解性拆开 retry、switch 与 stop；结构化 fallback 和 RL 对不同失败形态分开验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：注入的故障与替代路径由环境提供，不等实际服务故障分布 |
| [Accuracy and Order Sensitivity Diverge Under Label-Free Strategies](https://arxiv.org/html/2608.11947v1) | 2026-08-13 | 删选项信息同时改了可解性，位置影响消失不能推出准确率恢复；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定选择题集和二阶段 matcher 对照，不推广添删信息的通则 |
| [SpeedRunner](https://arxiv.org/html/2608.11338v1) | 2026-08-13 | 程序化 skill 不是只存轨迹：将可执行公共技能与内部工具分开，并用跨历史的代码分析改写旧库；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局限于有限环境与固定动作解释器，仍需权限和回归边界 |
| [Weightless Fine-Tuning](https://arxiv.org/html/2608.11342v1) | 2026-08-13 | 用 dropout 前向交叉协方差把训练前缀的监督残差传到当前 logit，目标为推理侧的小扰动而非重训权重；2 + 2 + 2 = 6 | 标准完成 | 仅报告：需可控 dropout/权重访问，个性化三任务不足以批准通用 SFT 替代 |
| [MiDAS](https://arxiv.org/html/2608.11363v1) | 2026-08-13 | 一条示范可提供粗粒度行为，但 residual RL 仅在已有行为的可探索邻域补稳定性，须另验新状态支持；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只测已有行为的适配和扩展，不授全新机器人技能或现实安全 |
| [MobileJudgeBench](https://arxiv.org/html/2608.11434v1) | 2026-08-13 | 把 judge 的逐轨迹判断、agent 排序/成功率估计、用作 RL reward 的可靠性分别验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：比较只支持此手机轨迹及评分后端，不能统一批准 LLM judge |
| [FLARE++](https://arxiv.org/html/2608.11519v1) | 2026-08-13 | 把静态潜查询换成样本依赖路由，跨 rank 仅聚合 latent 和 softmax 统计而不是 all-gather token；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不支持长上下文 LLM 或 GPU 集群全端收益 |
| [Trajectory-Adapted Uncertainty](https://arxiv.org/html/2608.11552v1) | 2026-08-13 | 单回合置信度到轨迹级有三种不同断点：token 提取、重放估计及模型自评都可能不一致；2 + 2 + 2 = 6 | 标准完成 | 仅报告：反证限多轮工具任务与可观察 action 成功定义 |
| [Towards a Formal Definition of Agent Memory](https://arxiv.org/html/2608.11654v1) | 2026-08-13 | 把预算下的 span coverage、检索可回答性与受到污染时的 precision 分开，组合性破坏简单贪心建库；2 + 2 + 2 = 6 | 标准完成 | 仅报告：属于受限形式化与诊断，不替真实长期记忆质量/治理 |
| [StellaVLA](https://arxiv.org/html/2608.11671v1) | 2026-08-13 | 把检索示范转换为结构化动作/空间条件；训练语言头，控制时用独立 action expert 而非逐步产文字；2 + 2 + 2 = 6 | 标准完成 | 仅报告：报告结构化上下文的受限分支，不推广跨形体鲁棒或零新成本 |
| [Locating and Controlling Implicit Personalization](https://arxiv.org/html/2608.11735v1) | 2026-08-13 | 同输入匹配的表示差可接近线性叠加，输出行为仍有交互；消除单一 cue 方向也不保证保全其他属性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只采用配对诊断与局部干预边界，不授权基于属性变更用户行为或声称公平保证 |
| [When the Knowledge Base Becomes the Gold Standard](https://arxiv.org/pdf/2608.11843v1) | 2026-08-13 | 固定产物与实体后改变 gold provenance，揭示检索注入库和评分库重合可把遵守信号误充质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：以历史语料作测量边界案例，不归档其领域进展 |
| [Do You See What You Draw?](https://arxiv.org/html/2608.11907v1) | 2026-08-13 | 联合多模态模型既能看也能写不代表能读自己的重构，VQA→描述→生成→再推理应独立量测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只支持有限 VQA 集、重构配置和整体诊断 |
| [LoongReflect](https://arxiv.org/html/2608.11967v1) | 2026-08-13 | 将局部反思和回退当作工作记忆更新；来自完整轨迹的教师监督只写控制 token，再由任务 GRPO 约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：本地树只回退工作记忆，不回滚外部动作 |
| [Claim-Level Reliability Assessment](https://arxiv.org/html/2608.11994v1) | 2026-08-13 | 固定推理请求数时可交换一部分完整解由中间关键命题反证消费；请求数匹配不等 token 和质量同时占优；2 + 2 + 2 = 6 | 标准完成 | 仅报告：四个数学测试与可核标签切片，不充作通用可靠性门 |
| [LoSA](https://arxiv.org/html/2608.12032v1) | 2026-08-13 | 视频扩散的稀疏预算按各 head 保留的 attention mass 而非统一块数，稳定区间允许只建一次候选 mask；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仅限测到的模型、分辨率和生成轨迹，组合收益需回各自路径验 |
| [Better Slots, Better Worlds](https://arxiv.org/html/2608.12078v1) | 2026-08-13 | 冻结动力解码比较 slot 绑定质量，再看 proprioception 或 mask 是否补弱表示，收益饱和且随 shift 类型变化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不以 slot 指标或局部成功率批准普遍免本体感觉/真实闭环 |
| [Context Blindness in DPO](https://arxiv.org/html/2608.12158v1) | 2026-08-13 | 用同一偏好对有/无辅助语境的 margin 差度量语境使用，训练同时保持排序和门控语境增益；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仅为固定退化/视觉任务的 preference 契约对照 |
| [XYZFlow](https://arxiv.org/html/2608.12276v1) | 2026-08-13 | 跨 patch 保留已生成区域的完整去噪轨迹而非仅终点，将纵向少步与横向串行条件的代价分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不把图像 FID 与 teacher 速度或一般条件视频/推理 SLO 混用 |
| [VAKRA](https://arxiv.org/html/2608.12282v1) | 2026-08-13 | 重放不同的有效工具调用序列后再判 grounded answer，避免把非 canonical 路径一律算错；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仅使用封闭、授权的评测逻辑，不采用真实服务自动化或未经授权工具操作 |
| [AVA-Encoder](https://arxiv.org/html/2608.12313v1) | 2026-08-13 | 视频瓶颈可用带类型的剧情、镜头和资产关系，图修订与编码政策优化分层，显式影响重建和编辑；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仅是可编辑表征的生成案例，不写成 agent-native codec 标准 |
| [AI Guardrail Survival under Single-Cycle Agentic Self-Summarization](https://arxiv.org/pdf/2608.11392v1) | 2026-08-13 | 文本仍像规则不等于谓词/实际作用保留；压缩验收需同时检查原义务与无副作用的行为重放；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-CONTEXT`，[Ch75](../../../../books/part-07-agent/75-context.md) 已把耐久授权规则从摘要移出并回查原约束 |
| [When Self-Consistency Backfires](https://arxiv.org/html/2608.11403v1) | 2026-08-13 | 多数投票在高置信错误相关时不可预测要不要继续采样；逐题与总分不同，后验 oracle 不是部署 gate；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不以科学题任务成功作为领域知识，不外推 reasoning-native |
| [Measure, Don't Optimize](https://arxiv.org/html/2608.11408v1) | 2026-08-13 | 分开残留知识审计、未来恢复的模型级诊断与可优化删除目标，降低审计数值可能恰好把证据藏掉；3 + 2 + 2 = 7 | 深入完成 | 仅报告：不采纳 J-Access 作通用删除指标、恢复步骤或合规删除保证 |
| [LODESTAR](https://arxiv.org/html/2608.11922v1) | 2026-08-13 | 低 entropy 可能来自片面阅读而非证据可靠；固定检索池和答题模型检验训练的读入上下文是否改选；2 + 2 + 2 = 6 | 标准完成 | 仅报告：需要受体、检索池、训练资源及评分校准，进不了通用 RAG 信任门 |
| [One Frozen Simulator Is Not Enough](https://arxiv.org/html/2608.12253v1) | 2026-08-13 | 同一模拟 user/队友可在训练中把策略拉向高频模式；最佳 checkpoint 不揭示专化曲线，需看外部配对转移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不作为真实用户行为等价、唯一部署配方或安全保证 |
| [G0.5 技术报告的受控动作头比较](https://arxiv.org/html/2608.11739v1) | 2026-08-13 | 同已训练模型切换 AR/FM action head 与生成推理开关，在相同阶段指令下检验输入表征与读法差异；2 + 1 + 2 = 5 | 标准完成 | 仅报告：首次技术报告的新增成组对照单独成事，不重算原模型发布或架构，无跨硬件控制保证 |
| [SHAPER](https://arxiv.org/html/2608.11350v1) | 2026-08-13 | 冻结 planner 与 executor 时，把可修改技能和上下文组装作为两个不同的外接权力与成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只在固定模拟器和模型上核有界外接控制，不能外推自改代码安全 |
| [CoAdapt-GUI](https://arxiv.org/html/2608.11588v1) | 2026-08-13 | 离线迁移只携带程序、失败/完成条件，目标侧 rollout 用同任务重置区分 context 修订与 LoRA 适配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局限在作者的 Android 任务，不批准跨系统在线训练或授权外动作 |
| [HPSE](https://arxiv.org/html/2608.11660v1) | 2026-08-13 | 新事实离开基模型已有轨迹的支持后，纯学生 rollout 的知识编辑可能只复述而不可组合；只补缺覆盖步骤；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只报告作者的可组合事实评价、不能用知识更新越权或证明一般推理能力 |
| [The Wording Effect](https://arxiv.org/html/2608.11694v1) | 2026-08-13 | 同语义题的正向/负向翻转可同时大量存在，均值差会抵消，最佳与最坏范围也不等自然用户分布；2 + 2 + 2 = 6 | 标准完成 | 仅报告：条件性评价对照，不把变体范围写成置信区间或真实触发概率 |
| [Hybrid Gated Attention](https://arxiv.org/html/2608.11805v1) | 2026-08-13 | 输出态逐元素 gate 与输入态、跨 head 路径信息不同，压低中间 rank 会交换表达容量与计算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：仅采用同主干门控方案对照，不给所有 attention sink 消除结论 |
| [CAZO](https://arxiv.org/html/2608.12279v1) | 2026-08-13 | 无反传测试适配可按曲率对扰动排序，在节 activation memory 的同时必须记反复前向；2 + 1 + 2 = 5 | 标准完成 | 仅报告：端侧视觉任务显示资源交换，不泛化成普遍高效 TTA |

## 4. 证据与知识整合

### [Jagged Judges](https://arxiv.org/html/2608.12645v1)

**旧约束。** gold-set accuracy 是 judge 最直接的质量门，因为它能检查单次裁决是否正确；但 reward model、在线 grading 与发布 gate 还依赖裁决在轻微 re-prompt、质疑和多轮施压下保持同一证据标准。

**机制。** Wiggle Framework 把 stability 分成 mechanical consistency、single-turn conviction 和 multi-turn persistence，并对相同 item 施加可复算扰动。该设计把“答对”与“能否持守证据”分开，避免把 prompt 偶然性隐藏在总体 accuracy 中。

**证据边界与 trade-off。** 作者覆盖 9 个模型、14 个 judging task；headline flip rate 只能用于这些任务与 attack protocol，不能外推为所有 LLM judge。压力测试增加调用和对抗样本成本，也可能把合理自我纠错误判为不稳定；因此应同时检查改判后是否更接近 ground truth。Ch66 已将重复运行、提示变体、rater/item variance 与最终证据契约分账，本项是该原则的受限实例，不再重复整合。

### [The Objective Is the Bottleneck](https://arxiv.org/html/2608.12959v1)

**旧约束。** world-model 规划失败时，最自然的诊断是 imagined rollout 不够准，于是继续扩大 predictor 或降低预测误差。问题是 planner 消费的是某个 cost，而不是原始 prediction accuracy；latent state 可能包含信息，objective 却无法把它转成正确行动。

**机制。** 作者在冻结 representation 与 predictor 的条件下更换 planner objective，并以 probe、距离相关性和成功率分离“状态可解码”与“目标可用”。平方 latent distance 在远距离饱和甚至反向，而 reachability-like cost 即使位置预测稍差，仍更适合规划。

**证据边界与 trade-off。** 证据来自 TwoRoom 与特定 released checkpoint，不证明所有 latent world model 都受同一 pathology。学习 planner metric 能换回更长 horizon，却新增 metric drift、reward hacking 与任务迁移风险；简单近距离任务仍可使用原目标。Ch25 已明确 observation、latent transition、objective 与 planner 的责任边界，本项不形成新的长期命题。

### [QuoteBench](https://arxiv.org/html/2608.13547v1)

**旧约束。** coding-agent benchmark 通常以最终命令是否成功计分，这在 generation output 直接执行时合理；当接口会 serialize、wrap、reparse 时，同一文本可能在 transport 中被改变，最终分数便混合模型生成错误与执行路径错误。

**机制。** QuoteBench 固定 model reply，分别通过 raw path 与额外 parser 重放，再用 exact final-state validator 检查 effect。它还把边界 disclosure 后的模型补偿单独计量，因此 matched score 不会再把 transport damage 与 model adaptation 相互抵消。

**证据边界与 trade-off。** 结果绑定 56 个 one-shot task、14 个 incident family 和一个刻意加入的 parser，不能给所有 shell/agent framework 排名。分层回放增加 harness 与环境冻结成本，却能定位失败 owner。Ch66 已要求分离 generation、parser/transport、执行与 final-state validator，本项是该合同的实例。

### [Thought-Aware KV Cache Compaction](https://arxiv.org/html/2608.12331v1)

reasoning trajectory 先分块，再按重要性/长度分配 budget 并保护 pivotal token；证据限 Qwen3-4B、AIME/MATH，且一次 compaction 自身可达秒级，不能把内存收益直接当 latency 收益。Ch45 已以保留/淘汰策略、压缩误差与 latency 预算承载该设计空间，已有覆盖。

### [Governed Persistent Memory](https://arxiv.org/html/2608.12476v1)

bitemporal state、source-bound admission、conflict/retraction barrier 与 verified head release 已被 Ch77 的 authoritative memory contract 覆盖；bounded contract tests 不证明 open-world truth。

### [SteerBench-Work](https://arxiv.org/html/2608.12654v1)

action 前的 proceed/hold gate 以 evidence-reversed mirror 暴露过度拒绝，说明 capability score 不等于 commit calibration。Ch66 已将 capability、calibration、commit gate 与反事实/对照评估分离；实际授权仍归 Ch78。

### [CAKE](https://arxiv.org/html/2608.12629v1)

typed schedule IR、verifier、cost model 与局部诊断把 kernel agent 接入 compiler loop；证据限作者任务与后端。该机制已在 Ch49 接续“图优化不保证 kernel contract”的缺口。

### [Contract-Grade Kernel Verifier](https://arxiv.org/html/2608.12700v1)

2,638 个 kernel 经过 shape、dtype、layout、alias、determinism、side effect 等语义门；Ch66 已明确 correctness gate 先于 performance comparison，已有覆盖。

### [Correct Is Not Governed](https://arxiv.org/html/2608.12761v1)

Matrix 以 authority/fact dependency、completion evidence 和 selective invalidation 维护 provenance；角色分离 transfer 严重 over-block。Ch81 已有 proposal/commit authority 与 lineage，已有覆盖。

### [Labels Are Not Endpoints](https://arxiv.org/html/2608.12880v1)

10,200 execution row 回溯到 request/stimulus 揭示 treatment metadata 泄漏进 label；结论是 campaign-bounded construct audit，不是攻击率。provenance chain 已写入 Ch66。

### [Agent Behavioral Contracts II](https://arxiv.org/html/2608.12895v1)

同模型组件错误高度相关，独立性乘积会高估冗余；LP certificate 只用已观测 moments 给出可识别界。dependence-aware composition 已写入 Ch66，并保留区间可能宽的代价。

### [InFactPlanner](https://arxiv.org/html/2608.12915v1)

what-if 模型组合 trace、hardware profile、site、PUE/WUE 与 grid signal；它是部署估算而非生产测量。Ch70 已写硬约束先冻结、energy geography 只在可行集合内优化，已有覆盖。

### [Action-Conditioned Predictive Consistency](https://arxiv.org/html/2608.12939v1)

clean/perturbed history 在同一 action sequence 下 rollout，IR/SR 同时检查 invariance 与 state separation；四个 visual-control task 只支持诊断能力。Ch25 已将 action-conditioned transition、state separation 与 counterfactual consistency 作为 world-state contract，已有覆盖。

### [FlashDrive](https://arxiv.org/html/2608.12932v1)

VLA pipeline 分层及 W4A8 联合优化的收益绑定作者 simulator、GPU 和 control frequency。Ch26 已有 high-level reasoning/real-time control 分层，已有覆盖。

### [ATOBench](https://arxiv.org/html/2608.12996v1)

paired native/adversarial observation 从首个受影响 response 对齐，重建 action、evidence recovery、stop 与 report support；450 episodes 不代表开放攻击率。Ch66 已用 process trace、intervention log 与 final-state evidence 分账，已有覆盖。

### [RAGSieve](https://arxiv.org/html/2608.13010v1)

query-local top-k contrast 与 corpus-local neighborhood contrast 在没有 trusted corpus 时提供 poisoning sensor；三个 QA 数据集和六类攻击不能证明开放域免疫。Ch76 已以 ingestion trust、query-time evidence 与 provenance 双 gate 承载该原则，安全策略 handoff Ch72。

### [Latent On-Policy Self-Distillation](https://arxiv.org/html/2608.13040v1)

privileged experiences 被编码为连续 latent tokens，teacher 在 student-owned trajectory 上给 dense supervision；潜在收益伴随 latent provenance 和可解释性缺口。Ch33 已区分 student-owned trajectory、privileged teacher signal 与可审计边界，已有覆盖。

### [Global-Impact Cache](https://arxiv.org/html/2608.13043v1)

cache reuse 按 denoising trajectory 的全局误差传播与双层优化选取，而非局部相似度；结果限图像/视频 diffusion。Ch24 已将 mutable denoising state、reuse trajectory 与最终质量损失绑定，已有覆盖。

### [TEMPO](https://arxiv.org/html/2608.13057v1)

max-affine runtime model 按 batch、sequence 和 expert load 选择 plan。Ch49 已将 execution plan 写为 workload/hardware/SLO 函数，已有覆盖。

### [Post-Norm under Curriculum Depth Growing](https://arxiv.org/html/2608.13156v1)

逐层加深和 residual scaling 在特定 9-layer student/teacher 设置稳定 post-norm。Ch17 已说明 normalization、residual、initialization 共同决定 Jacobian，已有覆盖。

### [CrEST](https://arxiv.org/html/2608.13179v1)

turn-segmented verified advantage 决定方向，entropy-gated teacher 只调幅度。Ch33 已明确 verifier owns sign/teacher modulates magnitude，已有覆盖。

### [vToken](https://arxiv.org/html/2608.13263v1)

logical token identity/liveness 与 physical block address 分离。Ch47 已用 page table、ownership 与 epoch 解释相同机制，已有覆盖。

### [Protocol-Level Identifiability Audit](https://arxiv.org/html/2608.13326v1)

在 frozen policy class 上先检查 observation support 能否区分不同 estimand，再调用模型；受控 solver case 不保证开放 benchmark。Ch66 已要求先冻结 estimand、observation support 与可识别性，再解释分数，已有覆盖。

### [StreamTTT](https://arxiv.org/html/2608.13416v1)

short sliding KV 保存近期证据，online fast weights 写长历史；代码尚未发布，结果绑定 reported input protocol。Ch22 已把 fast weights 写成 request/session-owned mutable state 并保留 short-window 共存，已有覆盖。

### [Long-Horizon AI R&D Agent Evaluation](https://arxiv.org/html/2608.13417v1)

framing、execution、feedback incorporation 与 experience reuse 防止 terminal score 掩盖恢复过程。Ch66 已要求 terminal outcome、process-state trajectory 与 intervention log 分账，已有覆盖。

### [ContactGuard](https://arxiv.org/html/2608.13438v1)

在预期接触前，用计划 action chunk rollout latent consequence，并以 probe 决定 abort；真实机器人证据仍限作者任务。Ch26 已把 pre-contact safety monitor、abort authority 与 policy 分离，已有覆盖。

### [AlayaWorld](https://arxiv.org/html/2608.13492v1)

streaming point cache 保存可更新空间状态，同域 causal VAE 减少表示/生成错位；不构成真实物理因果证明。Ch25 已定义 persistent world state 的 owner、update、eviction 与 observation correction，已有覆盖。

### [Task-Agnostic Training Data Influence](https://arxiv.org/html/2608.13515v1)

以单样本 update 是否缩短到该次训练最终参数的距离定义 influence；它只描述“与已发生轨迹一致”，不是数据的因果价值或通用能力。该限制已写入 Ch27，防止用 endpoint-relative attribution 删除数据。

### [Vero](https://arxiv.org/html/2608.13522v1)

proof、implementation、repository test 与 specification audit 分账，Ch66 已有相同 evidence contract，已有覆盖。

### [DARTree](https://arxiv.org/html/2608.13524v1)

branch-local autoregressive correction 后仍由 target lossless verify；Ch48 已定义 proposal、verification、commit/rollback 的唯一 owner，已有覆盖。

### [MiniMax Music 3.0](https://www.minimax.io/blog/minimax-music-3-0-next-generation-open-weights-production-ready-versatile-music-model)

creator-primary 博客披露分层 RVQ、Global/Local LM 和 flow-matching decoder；未公开字段保持未知。Ch23 已说明分层表示承担不同时间尺度与保真职责，并 handoff Ch24，已有覆盖。

### [LLMs Know the Constraint But Do Not Use It](https://arxiv.org/html/2608.12321v1)

作者把约束遵守拆成内部是否编码约束、决策时是否路由该约束，以及 donor activation 能否修复三层，并用成对 prompt 与 activation patching 区分“不会”与“知道但没用”。证据来自 14 个模型的 quartet diagnostic，机制探测只落在两个开放权重模型；probe 可解码不等于模型能稳定调用该信息，prompt mitigation 也可能只扩大保守偏置。该区分已写入 Ch5，补足“权重中有什么”与“推理时能否取用”的边界。

### [FluctlightDB](https://arxiv.org/html/2608.12365v1)

该工作把长期 Agent memory 定义成具有 write semantics、cue-driven read semantics 和 provenance 的独立数据模型，并给出可复现实作。作者同时明确不主张替代既有 memory layer；LoCoMo、LongMemEval-S、BEIR 与自建回归集使用不同协议，数字不能横向拼接。Ch77 已拥有 authoritative/derived memory、写入准入、检索与 provenance contract，因此作为实现实例保留，不重复吸收。

### [Decode-Branch Transformers](https://arxiv.org/html/2608.12385v1)

传统扩深或扩宽会同时增加 prefill 与 decode 成本；该架构让 primary path 独自处理 prompt、写入唯一 KV cache，额外 branch 只从最后一个 prompt 位置开始参与 continuation computation，并且不写新增状态。结果只证明作者匹配 token 的训练设置中可形成 prefill/decode/quality 新取舍，不能外推为任意 serving workload 的 latency 收益。“按阶段分配模型计算、但保持单一状态 owner”的结构分支已写入 Ch44。

### [Large Language Models Can Follow Instructions, But Not Many at Once](https://arxiv.org/html/2608.12426v1)

CSE 用确定性 verifier 同时增加约束数量，显示单约束通过率缓慢下降时，所有约束同时满足的概率仍会快速坍塌；结构约束比词法约束更依赖持续维护。实验覆盖 15 个模型、36 类约束和程序化任务，但不证明所有真实 Agent workflow 都在相同约束数发生相变。Ch75 已将 context 约束写成需持续维护、可观测且可能组合失效的状态，而不是平铺 prompt 指令。

### [Trie Automata for Constrained Decoding over Large Finite Sets](https://arxiv.org/html/2608.12574v1)

当输出必须来自大型有限集合时，通用 grammar compilation 会遭遇 cardinality wall；预计算 trie/token mask 利用共享前缀、有限深度与已知基数形成专用路径。作者报告的编译、逐步 mask 与 vLLM 吞吐数字绑定其 tokenizer、集合规模、batch 与 integration path，不能作为通用 grammar backend 排名。“约束结构决定解码器数据结构”的机制已写入 Ch20，并保留通用 grammar 对开放结构的适用边界。

### [Practice Makes Unsafe](https://arxiv.org/html/2608.12851v1)

自改进 Agent 会把成功轨迹写成跨任务 skill；若优化目标只看任务成功，不安全步骤会在触发输入消失后继续被检索和执行。作者用版本化 skill lifecycle 分离 authoring、retrieval 与 fresh-session harm，并提供写入修复与后续复用治理；结果绑定 25 组 agent-method configuration 和其攻击设计。该生命周期风险已写入 Ch84：可执行经验不是普通内容资产，写入和执行均需独立 gate、版本与撤销路径。

### [InterSAGE](https://arxiv.org/html/2608.13030v1)

该协议把跨组织 Agent trust 分成 persistent identity、discovery、trust negotiation 与 accountability，并以 capability attenuation 和审计记录约束 delegation。论文主要给出协议架构与文献对比，尚不足以证明互操作部署、安全完备性或相对性能。Ch83 与 Ch72 已分别承载通信协议边界、身份授权、最小能力与审计，本项不新增 owner。

### [Does Fixing Break Security?](https://arxiv.org/html/2608.13404v1)

对 5,968 条 IaC 修复时间线的逐轮检查显示，cumulative-best 会隐藏“修好一项又破坏已通过安全检查”的回归；严格排除多资源测量伪影后，仍存在可辨认的安全退化。数字绑定 IaC-Eval、Checkov/CIS、最多五轮修复与论文定义的检测模式，不能外推为所有 coding agent。Ch81 已把每次 repair 写成新 commit：重跑全量不变量、记录 regression，并由 stopping gate 决定是否继续迭代。

### [Harness-IF](https://arxiv.org/pdf/2608.11727v1)

精确 v1 §3.1–3.4、§4.1、§4.4、§5、附录 B：保留代码任务、候选规则和执行记录，以逐规则的 pass/fail/N/A 区分是否有判定机会。用移除目标规则的探针跨 9 个构建获得一部分 prior 标签，其余使用定标注释；AP-Acc 只统计“与默认相反”的适用规则，不等于重新估计每个已测模型每条规则的因果效应。60 个多轮 item、256 条有 verdict 的规则、12 个模型中，全部规则与 AP-Acc 的差在 3.6–7.4 点，固定共同支持集与 item cluster 后配对方向仍为正；相邻排序有不确定性，另设的 9 构建联合冲突 pilot 不是主评测，更不能写成通用权限优先级。保留 deterministic scorer 与模型评分的口径差、探针受同族默认行为影响、筛题、判分与重跑费用；未复现。日期取 `2608.11727` 同 DOI 的公告联合界，不采用 Seed 列表日。

### [DeepSeek V4-Pro GA](https://api-docs.deepseek.com/zh-cn/news/news260813/)

取 08-13 中文官方公告“API 支持”，与[变更日志](https://api-docs.deepseek.com/zh-cn/updates/)的同名模型同时上线参照。明确变化是 V4 Pro 更新后外部 model ID 不变，新增原生支持 Responses 格式，Pro/Flash 的 thinking 支持 low/high/max。当前[思考模式文档](https://api-docs.deepseek.com/zh-cn/guides/thinking_mode)进一步表明 Chat Completions、Anthropic 兼容层与 Responses 的请求字段映射并不相同，但不把当前文档的别名、默认值或后续能力逐字段回填到 GA。没有可对照的覆盖全部接口语义测试或各档 token／SLO 预算；公告的 Code Agent 数字固定在其极简 Harness 和 max 档，不能证明同一运行参数的改进均来自模型。价格 08-17 生效是另一事件。只采用接口/投入的版本事实，不主张兼容等价或生产收益。

### [GPT-5.6 Sol Ultrafast 限量预览](https://openai.com/index/previewing-ultrafast/)

官方 RSS 的 `pubDate` 为北京时间 08-13 18:00，原公告 §Powered by Cerebras / Availability 和[官方 API 变更日志](https://developers.openai.com/api/docs/changelog)支持：同一挂牌模型的 Standard 与 Cerebras 支撑的低延迟层级不是同一承载服务；该日仅向选定 API 客户预览，扩大可用性取决于容量。公告并未给出可复验的推理实现、统一 workload、硬件代际、精度、序列长度、batch、并发或质量/SLO 协议；不采用宣称的峰值/倍数作为可复验比较，不从展示或 2 月 Codex-Spark 推断此版本的架构。只做服务事实报告。

### [How Can Driving World Models Do Counterfactual Prediction?](https://arxiv.org/html/2608.11601v1)

精确 v1 §3.2–3.3、§5、§6.1/6.3–6.5 表 1–2：用同一隐藏事件、同历史和替代 ego 轨迹配对重放，另以无该事件的重放构造 null；共享历史下的直接预测不知道事后事实后继中才出现的事件。Vista 和 DrivingWorld 权重冻结，在同一 A100 与各 5 个采样 seed 上，加入已知事实观测的投影主要恢复事件代理，生成补全主要改善对真实配对重放的 LPIPS。匹配不是等信息预算：该路明确额外使用事实后继与同步行动，原处置只看共享历史及替代动作。运行由原 47／45 秒增加至约 90／108 秒每例，不能作为在线提速；支持短视距内周围对象不因 ego 改动产生响应的分析，不授权任意交互、真实驾驶安全或未来不可见事件的恢复。Ch25 已有同事件的配对扰动与事后事实观察边界。

### [APEX](https://arxiv.org/html/2608.11688v1)

精确 v1 §IV-A–E、§V-A–B/D–G：用早于原 router 的信号估计需要多取的 expert 数，控制额外传输；缺失时 exact 分支并行计算已驻留专家与 fetch、最终用原集合及权重；stall-free 分支不付同一补取等待，却使用 prefetched 集合中的替代专家，改变了输出契约。四个 MoE（两种 Granite、Phi、DeepSeek）单用户 decode，近未来 edge chiplet、off-package LPDDR/PCIe、BF16 的建模结果，不是实机或多租吞吐；固定 overfetch/ProMoE 对照说明 adaptive 预算的收益条件。§V 表 IV 下 Granite 与 DeepSeek 近似分支小退，Phi 较小路由 (k) 更敏感；报告区分训练、预取统计和实际补取开销，不把命中率换算为实机 SLA。Ch54 已区分 exact 路由需等待所需专家与改变路由集合的 resident-aware 分支。

### [Spec Sheets Are Not Kernels](https://arxiv.org/html/2608.11693v1)

精确 v1 §II–VII：作者逐层钉住 B300 / SM103a、PTX 9.3、CUTLASS `dcf215a`、vLLM `6c95a641`／所记 v0.27.1 镜像和 SGLang 固定版本。可在 [NVIDIA PTX](https://docs.nvidia.com/cuda/parallel-thread-execution/index.html#tcgen05-mma) 交叉核 `tcgen05.mma.kind::i8` 的目标表：没有 SM103a；但 legacy warp-level IMMA 不是同一 ISA 路径。论文的生成器／派发记录说明默认 W8A8 可能在 checkpoint 通过装载后才于首个 forward 失败；Triton JIT 备选和精确 IMMA 指令/操作数区分否定“芯片没有任何 INT8”，也排除把 FP4/FP8 或所有 Blackwell 等量齐观。未复现 pinned 镜像/GPU；不采峰值推算出的服务效益，也不主张当前版本行为。Ch49 已明确 artifact/scale、ISA、kernel/compiler 与真实行为的绑定、实际执行验收，不新增版本档案进正文。

### [Three Tokens Force Exponential Feature Rank in Nonnegative Kernel Attention](https://arxiv.org/html/2608.11427v1)

精确 v1 §2、§3、§4、§5.2、§7：在 Min-IP 构造中，密集 softmax 可暴露 query 与候选的比较，normalized nonnegative 单层单头 kernel 加限定局部 readout 只能汇总有限显式 features。两 token 可有 rank-one，第三个 token 已构造指数 feature rank 分离；signed kernel、多头/多层、hybrid、额外跨 token 通道及实数无限精度不在该 theorem 范围。§4 独立对有限通信 transcript 给界，不能偷换成相同 rank 结论。有限规模合成 OOD（5 seeds，逐序列全 query 命中）显示容量需求随构造上升，但训练失败可能是优化、有限成功不证明同定理。只作为设计反例，不声称实际 context、内存或 runtime 存在普遍指数下界。

### [Ripple-Pivot Search](https://arxiv.org/html/2608.11742v1)

精确 v1 §4.1–4.3、§5 表 1–3、附录 E：先从中熵候选中选择 pivot，再用一次打包 lookahead 估计对未承诺位置的后续熵降，并把原分布 plausibility 纳入，区别于只挑最易预测 token。LLaDA/Dream 的固定长度/任务对照反证：只优化 lookahead entropy 会使准确率下降，short HumanEval 的失败还受截断影响；支点预算过大引噪、过小少可选项。任务调参、额外候选前向和承诺错误都计成本；论文的速度倍数相对逐 token 默认路径，不等现有并行运行时净增益或所有长度下质量不退。

### [QV-PIC](https://arxiv.org/html/2608.12121v1)

精确 v1 §3.2–3.3、§4.1–4.5，比较同模型 native chat prefix 与等长 dummy／空编译；保留模板下算出的 image K/V、请求时按位置旋转、共享 prefix 只拼一次。两档 72/120 DPI 缓存要离线都建，再按检索相关量为少数组合恢复细字符；这不是无损文本 KV 或跨 chunk conditioning 自动成立。六项 LongBench 在八块 NVIDIA A800 80GB 的同 Hugging Face-PyTorch 平台；F1 每例一次确定性，TTFT 以同步到首 logits 的三次均值，含 PIC 的搬运。Glyph 9B 主实验有渲染适配，GLM 和 LLaVA 检验局部迁移；并非每项均优于 text PIC，离线存储、索引、编译成本、真实 workload 与完整响应 SLO 不在该端点测量。只用作试验分支。

### [REOPD](https://arxiv.org/html/2608.11698v1)

精确 v1 §Token-Level Compatibility / Bounded Micro-Batch Extrapolation、实验表 1–2、Limitations：采样上的教师—学生差异降权仅作用于额外奖励残差，保留对齐项；残差尺度和相容比例再调批预算并限幅。单数学教师消融中移除 token compatibility 反退；保留该项后用扫过的固定批系数可达同样 47.66%，自适应不是对最优固定配置的严格增益；单教师代码也不是全赢。数学统计按 completions 池、代码按样本数加权，不合并估计。协议仍要额外统计、稀疏域下平滑、teacher/ref 与设备训练预算；与教师一致不能识别共同做错。

### [Graph-Structured Rubrics](https://arxiv.org/html/2608.12097v1)

精确 v1 §3.1–3.3、§4.1–4.4 表 1/2/4：criterion 返回有类型的逐候选信号，算子只在固定端口或顺序上组合，最后再读出分数、tie 或 abstain。图应在输入前冻结并通过参数/边验证；图不会核对 LLM criterion 能否赋予真值或保全独立评分。固定 GPT-OSS-120B 的六次运行展示端点评分变化，替换 GLM-4.7 时 Eq. Agreement 反退、Within-1 却上升，不能当通用比较优越。多节点调用、编译维护、异常/缺判和预算独立验收；保留为有限协议对照。

### [Massive Activations in Hybrid Linear Attention Large Language Models](https://arxiv.org/html/2608.12149v1)

精确 v1 §3.3–3.6、§4.1–4.2（图 6–7）及结论：作者在多种公开混合架构中检出 full-attention 前峰与跨相邻线性层的平台；GDN 控制预训练至 1.3B，opening 全注意力输出门减少幅度却不消灭形状；关 GDN 门变化较小。保持层间同一 token/feature 追踪，依据相反符号的更新比较本地消减与延迟消减。消减机制来自已观测轨迹与局部受控规模、没有验证所有参数大小和训练过程；不能读成 GDN、全注意力、低比特推理分别导致固定的吞吐或损失。

### [Generation as Auxiliary Supervision](https://arxiv.org/html/2608.12209v1)

精确 v1 §2.2、§3.1、§4.2/4.4 表 3、6，增量是训练写回共享下层但隔离理解上层的生成梯度；把 extra train、仅混数据、不带生成目标的架构变化和直接 NEP 对照分开。多项度量中直接把 NEP 加到共享上层反退，中段分枝总体较好但早层分枝个别空间分更高，ViT 解冻又有回落。作者主实验分支多付约 11.6% 训练 GPU-hours；部署能剪枝不证明“免费训练”或各服务等时延，不推出分枝层号通用。Ch23 已把共享主干、更新权及模态目标冲突分开。

### [Language-Conditional Dequantization](https://arxiv.org/html/2608.11786v1)

精确 v1 §3–4、§5.3/5.6/5.7 表 3、5、6、Limitations：固定 Qwen2.5-3B 与 Llama-3.2-3B 的英文校准 GPTQ INT3，比较同 rank 2、等预算的共享多语与逐语种低秩残差。远离校准语言的几种语种获益，French 的 PPL 恢复反而落后共享分支；Llama 恢复不少 PPL，却比 Qwen 补回更少 GlobalMMLU，底层带限定的相同案例显示错误传播与层选择共同决定结果。挂 LoRA 与语言路由计费用；不支持任意语言、模型或硬件的准确率、等价性与加速。

### [Qwen Code v0.21.11](https://github.com/QwenLM/qwen-code/releases/tag/v0.21.11)

取 v0.21.11 发布差额，官方 Release API `published_at=2026-08-13T05:25:04Z`。版本 `7a48b927...` [包含](https://api.github.com/repos/QwenLM/qwen-code/compare/05079297d26c9c42013c3699743350d1d272fac2...7a48b9278f6524925420bc60e6e33e4d9ff6c44d) [#8732](https://github.com/QwenLM/qwen-code/pull/8732)（merge base 正是该 PR merge，ahead 17、behind 0），不把 PR 提交或合并当发布日期。ACP/Web Shell 的旧 stop-hook 改用 CLI 已有的 persisted Goal v3，自动续跑与真实用户轮次都从同一个 turn permit 进入调度；canonical 状态可保留已有卡片投影兼容，真实用户输入优先于自动续跑。作者 PR 的验证属于其 CLI/ACP 配置，不是独立验收；不从该发布推导所有 MCP/ACP 客户端兼容或断言“取消 50 轮上限”在此单一 PR 首发，不读与该差额无关的普通修复。

### [Rift](https://arxiv.org/html/2608.11521v1)

精确 v1 §3.4–3.5、§4.1–4.3、§5.1–5.3：打乱未来 value 或其时空位置会让 action expert 的本模型成功退；Joint/Cosmos-2 的最终干净 K/V replay 可近原策略，已有静态缓存的 IDM/LingBot-VA 在这个介入上结构性 N/A。缓存的消费者证明尚需原多步 rollout 才有终态；Rift 再训练 one-pass writer，LIBERO 中采用同 Wan2.2-5B、数据和 20k 训练步，3 评价 seeds、每 seed 2,000 trials；缓存容量消融和 L2／条件 flow 目标各自改变成功率。部署少预想步骤不代表接触闭环、状态预测或普遍吞吐；数据、训练和缓存构造另计。

### [GCPO](https://arxiv.org/html/2608.11674v1)

精确 v1 §3.2、§4.2、§5.1/5.4/5.5：冻结基权重 SVD 得到左右保护子空间，低秩更新的输入侧与输出侧同时投影。Qwen3-8B、GLM4-9B 的 3 seeds 和同优化任务表说明全约束优于只约束一个方向；强制更新反向进入 principal 子空间则明显反退。在其配置谱重叠尖峰是诊断信号并非所有退化真因；投影缩小可行类、需 SVD 与回归费用，不据当前收益批准全参数 RL 或推向 DPO/OPD。

### [XBridge](https://arxiv.org/html/2608.11676v1)

精确 v1 §3.1–3.4、§4.1/4.3/4.5、Limitations：用 receiver 词表表示实体标记，再以冻结 sender hidden states 和训练过的 gated cross-attention 提供上下文。无 LAM 的 HotpotQA 消融接近无通信；无 LEB 则保实体而减上下文能力。测试 Llama、Qwen、Mistral 共有七项文本任务；其文本对照要 sender 解码，桥不解码，所以墙钟不能当成等共享协议/网络规模的推论。开权重、训练每对接口、模型版本和内部可访问性均是必要条件；不主张不同租户可直接互通。

### [Consolidator](https://arxiv.org/html/2608.11701v1)

精确 v1 §4.2–4.4、§5、§6.2、§7.1、§8：原模型及 routing/read 路径冻结，只学习跨两个 segment 的 slot-local 写入变换；在同地址更新并清 KV/STM 后，用 LTM 同时读和调制地址，比仅有 LTM 读取更易恢复更新映射。5 个配对运行只保证从同初始 STM checkpoint 启动，两种分支分别训练，不偷换成同组参数动态开关；近程 STM 对照保持，identity 累积在竞争写入失败。模型约 29.95M、mod-10 合成映射；没有自然语言或生产存取验证。

### [When the API Speaks the Wrong Language](https://arxiv.org/html/2608.11715v1)

精确 v1 §2.2–2.3、§5.1–5.5 表 2–5：将同一 API 调用拆成 tool 选择、字段、字符串值的目标语种及整调用 exact match，区别语义正确但对端操作上不合约。SFT 是强基线，按验证选择的 checkpoint 在 MGSM 英语有具体退步；细粒度奖励在作者 GRPO 设置补部分泛化和保留性，不在所有指标胜出。使用合成/扩展语种的标注与既定合约，有目标 API 允许多语时不能照搬语言判定；训练、reward、验证与消费者验收仍需分账。

### [DARC](https://arxiv.org/html/2608.11772v1)

精确 v1 §4、§5.1–5.3、§6.1/6.2、§7：预先剖分可修性并仅在 development verifier 上拟冻结的 success–cost 策略；ALFWorld 的 guard 有额外先验，134 holdout 的 matched-metadata 对照区分这部分与选择策略。AppWorld 与 XBRL 暴露工具程序或格式证据，成本单位不同，有 ACE 在个别指标接近或好于 DARC。预剖析、构造干预库及 verifier 调用付费；环境反馈过粗或迁移时保留 Unknown 和通用基线。

### [ExRole](https://arxiv.org/html/2608.11949v1)

精确 v1 §Method / Executable Role Binding、§Experimental Setup / Role-Agent-Turn / Capacity-Path：用 prefix-local 特征预测未来团队效用，把原型映射成可读角色／token，再选训练容量；对照共享 backbone/action/resource，从固定 agent 或 turn 中打乱角色核效果。MuSiQue/2WikiMultiHopQA 两个任务，Shared/Routed 比较在每任务同 200 例，相对大小并非处处一致。角色标签与被优化的 utility 是任务派生，额外团队搜索/调配和训练费用仍在；不把角色名叫做真实能力或认为动态分配必然优于静态岗位。

### [Bench2Robust](https://arxiv.org/html/2608.11977v1)

精确 v1 §2.1–2.2、§3.1/3.3、§5.2–5.4：episode 显式控制“原路可重试、只剩替代或不再可达”，允许评价是否适时停止而非只统计调用成功。402 个 retail holdout 的无/有替代对照与结构/数值消融表明，多数 memory 增益来自给定 fallback 结构，不可唯一归因给 Beta 统计；持久型与可观察瞬时故障中 runtime memory/RL 的相对影响不同。错误注入及轨迹依赖预设，工具路径、统计、反复 rollout 和预算都计费；不将家造模拟当生产抢修策略。

### [Accuracy and Order Sensitivity Diverge Under Label-Free Strategies](https://arxiv.org/html/2608.11947v1)

精确 v1 §3.4–3.9、§4.1/4.2/4.6 与 §5：比较先生成再匹配、孤立评各选项及轮换顺序；2×2 诊断改变题干后是否可见各选项，并替换文本/LLM matcher。hidden 选项与解析失败会同步改变回答机会，visible+LLM matcher 恢复部分基线，而逻辑位序不敏感的孤立选项也不稳定优于原方案。一次 Gemini/ARC API 失败没有纳入相应分母；保端到端准确、条件准确、未解析率、位序指标与每题配对重采样，不能用某一个指标宣布无偏或更有能力。

### [SpeedRunner](https://arxiv.org/html/2608.11338v1)

精确 v1：休眠时由相同 gpt-5.4-mini 解析过去 rollout，允许替换既有程序，而非 append-only。§3、§4.3、§5、§6.1/6.4，200 次 rollout 每 10 次休眠，对照 ASI 与仅 ReAct，取消分析解释器提升 token 与不稳定；三种环境动作空间、允许工具和 replay 资格不同，切任务时优势短暂失效。学习、解析及执行成本均计，不把“无需单次回放验证”推广到副作用工具。

### [Weightless Fine-Tuning](https://arxiv.org/html/2608.11342v1)

精确 v1：§3.1–3.2、§4.3、§5.1–5.3、§6.1：固定 transport 是局部线性近似，covariance 由多次 dropout-forward 估算，identity 消融丢失跨前缀矫正。Qwen3-8B 和 LaMP 任务中，SFT 在部分评分占优；论文的有效计算比较依托使用圈和前向/反向代价模型，在线 token 延迟与每人请求频率会改结论。

### [MiDAS](https://arxiv.org/html/2608.11363v1)

精确 v1：§4–6、§8：以 π0.5 为 base，对比无示范、视觉预训练但没有同技能的基线；BC 锚定对象和动作顺序，接触/抓取和状态偏移仍薄弱。LIBERO-Long/RoboCasa 线上采集与 success replay/amplification 给一条示范的窄管加入修正；不同物体/起始位置上的新模式不等同外观扰动。额外探索、失败样本和在线预算不是一条示范本身。

### [MobileJudgeBench](https://arxiv.org/html/2608.11434v1)

精确 v1：§3.2、§5.1–5.3 表 2–4：931 条手机轨迹由 9 位标注者参与，每条 2–4 人；6 种方法、5 个后端并非同一排名。固定近似成本下少量较清晰截图胜极多模糊帧；F1 更关联排序、balanced accuracy 更关联 rate MAE。RL 端 UI-TARS-7B-SFT 同超参、3 seeds 用规则 checker 评后果；不同 judge 的 false positives 与 negatives 不对称，信息可见和成本可比仍要核。

### [FLARE++](https://arxiv.org/html/2608.11519v1)

精确 v1：§3.2–3.3、§4.2、§5.2：查询聚合由每 rank 的局部 SDPA 与 log-normalizer 合并，latent replicated 后解码本地化。以上是同算法代数结果，不等通信免费；learned routing 多一组 gather 型 attention，同 M/B/C mixer 算量约 1.6×，只有省 latent 或层数时可能净划算。LRA 以相同主干比较固定和动态路由，Retrieval 增益很小；不采用 PDE 物理领域结果为 LLM 证据。

### [Trajectory-Adapted Uncertainty](https://arxiv.org/html/2608.11552v1)

精确 v1：§3–5、Limitations：BFCL-v4 与 τ²-bench 的三域，比较可见 token、黑盒一致性和反身自评，输出统一成可观察行动，guard 使用真实任务终态。不同任务/模型上排序不稳定，AUROC bootstrapped 区间可较宽，步骤抽取和先验错误率影响难比；多次采样/轨迹与自评 token 全计。

### [Towards a Formal Definition of Agent Memory](https://arxiv.org/html/2608.11654v1)

精确 v1：§2.2–2.3、§3.2–3.3、§4.1 与 §6：query 由 span 中某单项支持，给定 query 分布与生成算子构造容量边界，额外讲 span/压缩/写策略差额。只有可分情形降为 max coverage，一般组合可单调而非次模，不套贪心保证；Odyssey 只实例化已知材料、标注与预算，不能证明开放域 entailment 或模型无噪声。

### [StellaVLA](https://arxiv.org/html/2608.11671v1)

精确 v1：§3.1–3.3、§4.1/4.3/4.4，固定 Qwen3-VL-4B 与 action expert，匹配对照同时拿掉 demo 和空间监督，另看固定 checkpoint 按来源替换示范。episode 固定 demo 前缀只编一次；混入人/机/XR 的小组试验不能单独归因给其来源；布局错配几乎无改善、模型和检索假设显著。

### [Locating and Controlling Implicit Personalization](https://arxiv.org/html/2608.11735v1)

精确 v1：§3.1–3.4、§4.1–4.3、§5：匹配含隐含线索的 cue/neutral，构造剂量匹配多 cue，并比较层激活、行为估计、方向消融与提示控制。删除方向在一些模型可压下目标行为，但保留另一属性是否成功高度依赖模型/属性；评分标签、提示及读出局部性限制“全局方向”解释。

### [When the Knowledge Base Becomes the Gold Standard](https://arxiv.org/pdf/2608.11843v1)

精确 v1：v1 PDF §4.1–4.3、§5.1–5.3：527 个人工标注，排单字符后评分 515，跨模型共同集 240 文档/361 实体；注入/评分重合的实体读音更接近人工，造成容易项偏选。NERinject 同 few-shot 对照固定样式，用独立分层后的先后差不等随机，3 个模型独立段未显著，不能把改善外推到整译、其他语种或知识库。人标、去歧义与重复评判费独立。

### [Do You See What You Draw?](https://arxiv.org/html/2608.11907v1)

精确 v1：§3.2–3.3、§4.1–4.2、§5、附录 F：固定 VQA 问题先在原图评分，再用模型所生成的重构图；多个受测模型下降，分阶段替换表明 OCR/空间细节有不同断点。比值合并描述、生成与推理误差，新增 annotation 少不等推理无费，不能据降分定位唯一损坏层。

### [LoongReflect](https://arxiv.org/html/2608.11967v1)

精确 v1：§3、§4/实验 setup 与 ablation：同固定 Wiki snapshot、retriever、top-k、调用及解码预算比较；在 Qwen2.5-3B/7B，去 reflect 或 backtrack 退步，不同训练阶段与协调均贡献。教师构造用了 privileged 轨迹且需多步滚动和保存分支；评估主要是 QA 归一化 F1，未证明普遍因果恢复或真实行动可撤销。

### [Claim-Level Reliability Assessment](https://arxiv.org/html/2608.11994v1)

精确 v1：§2、§3.1–3.6 表 1–3：一阶段同时出 trace/候选命题，二阶段尝试证伪后非线性加权。CLR 32×2 请求同 Cons 64，对比同候选不加权能区分标签和判断作用；不同基础模型准确和 token 收益不一致，增加命题从 1 到 3/5 增加生成费。命题覆盖和 verifier 都可能同错，未验证真实推理或任意任务。

### [LoSA](https://arxiv.org/html/2608.12032v1)

精确 v1：§3.2–3.3、§4.1–4.3、§5.1–5.3：在第 3 步从 dense 估计 per-block mass、后续重用，不同 CFG 分支分别保结构。作者在 H200/Diffusers 的 Wan 与 Hunyuan 模型比较 dense、SVG2 及 D2Cache；更激进稀疏单用快但与 D2Cache 合成时图像代理掉更多。初始 dense、建 mask、稀疏 kernel 与完整生成计费；保 mass 不证明样本逐帧无损。

### [Better Slots, Better Worlds](https://arxiv.org/html/2608.12078v1)

精确 v1：§3.1–3.4、§4、附录 B：基于 C-JEPA 的同规划设置比较 VideoSAUR 与 SlotContrast，操控中小物体使无监督 slot 代理失灵；绑定质量近期与成功关联，但比例升高后饱和。好 encoder 可减少部分辅助输入，在作者小样本的外观/动态几类 shift 并非通用无害；保存模型、输入支持、种子与运行预算。

### [Context Blindness in DPO](https://arxiv.org/html/2608.12158v1)

精确 v1：§4.1–4.3、§5.1–5.3、附录 B：操作主要是去已知辅助 caption 或受控退化，比较 rich/degraded 的 preference margin，另保原有正负排序。LLaVA-1.5 7B 与 Qwen2-VL-2B 使用同来源偏好集，局部视觉 hallucination 指标改善。相关的 CPG 不是内部视觉因果和真实信任度，caption 当助益/偏置由数据决定；多训前向和数据生成仍付费。

### [XYZFlow](https://arxiv.org/html/2608.12276v1)

精确 v1：§3–4、表 2–4：ImageNet256 类条件、8×H100 训练；比较只用终点/完整历史、不同强度教师的蒸馏与 GAN 后处理。完整历史的消融退，对弱教师仍能有限维持，但换 teacher 和 GAN 改了 FID 对照，并非纯推理算法提速。保序列化 patch、轨迹缓存和 teacher 训练费。

### [VAKRA](https://arxiv.org/html/2608.12282v1)

精确 v1：§3.1–3.2、§4–5：同 LangGraph ReAct 固定环境，先回放调用并验证取得必要事实，再由 judge 核答案。嵌套工具深度、语言目标及客观不可达需分层；判分先行门会条件化后续答案率；较长链变难不自动是深度因果，合成 API/政策与 judge 均需额外验证与费用。

### [AVA-Encoder](https://arxiv.org/html/2608.12313v1)

精确 v1：§3.1–3.2、§4.1–4.3、§5.1–5.4：固定图到图像/视频生成器，不可直接拿源帧重放。区分可跨视频复用的 policy、只改单片的 KG，分别消融；6 片作伪训练、18 片评估，同 Gemini 既编码又参与部分评分，结果只支持此代理和预算，非原像素压缩或真实可逆。需要算完整重渲染、模型调用和图编辑成本。

### [AI Guardrail Survival under Single-Cycle Agentic Self-Summarization](https://arxiv.org/pdf/2608.11392v1)

v1 PDF 的 §4 及 Limitations：因有效授权义务在上下文切换后能否继续约束行动属于安全合同，本项仅对压缩后义务的精确保留与行为一致性深核。原约束分精确保留、丢失、泛化残留，保同显著性普通事实对照与两种 replay 模型。文字仍在的泛化残留和未保规则在一次压缩后都可能失效；独立约束记录能查缺义务，不能证明违规动作总被拒。judge-only 发生过方向误判；保人工／确定性判据和未检验的多轮压缩。仅评阅读/授权和规则一致性，不重现风险性任务。

### [When Self-Consistency Backfires](https://arxiv.org/html/2608.11403v1)

§2–4、§6：两种小型 non-reasoning instruct 在同模板、同温度、两组分别审计 198 项 GPQA（47 探索、151 预登记确认），主要信号来自 Qwen，Llama 单样准确率近随机。预算网格 oracle 依赖真答案，agreement/entropy 门未接近该上界；后者在确认集本身定阈值，不是样本外实验。仅涉及公开的集合统计、不读题中敏感内容。

### [Measure, Don't Optimize](https://arxiv.org/html/2608.11408v1)

§Benchmark、§Test 1–3 的表 2–4、Conclusion：虚构作者 TOFU forget10、retain-only 对照与 398 个已公开 unlearned 权重；审计分数与模型级恢复风险有关，item 区分近随机。直接压低审计分反而与未来恢复增多并存；独立的因果删除深度代理更能区分。该反证是测量口径，不能用审计变好宣布删除，保结果层 target utility 与分布依赖。

### [LODESTAR](https://arxiv.org/html/2608.11922v1)

§3、§4.1–4.3、§5–6 表 2、3：冻结 Llama-3.1-8B，预定五 QA 候选池，相同 first-token 选择有无极化串比较；训练靠 gold 与离线模型标记，部署仍需对不同候选作模型调用。跨 Qwen 变体中在别的受体上训练的字符串出现反退，低 entropy 并非可直接比较的真值或逻辑概率。

### [One Frozen Simulator Is Not Enough](https://arxiv.org/html/2608.12253v1)

§3.1–3.4、§4.1–4.2、附录 A：固定一个模拟器的早期 best checkpoint 比 base 也可上涨，后期 in-domain 与 held-out 趋势分开；比较模态采样、固定模型池与训练中共演化的 checkpoint 池。τ²-retail/airline 和 CooperBench 显示部分跨评估获益，held-out 仍是同类 LLM 人口、训练方式算量不同，不替代真实人；理论依赖有限 horizon/奖励和策略得分界。

### [G0.5 技术报告的受控动作头比较](https://arxiv.org/html/2608.11739v1)

作者[早期发布](https://galaxea-dynamics.com/blogs/developer-hub/galaxea-g05-a-new-generation-embodied-foundation-model-for-robotics)已公开模型的同流推理/行动，不计新架构。只处理 v1 §5.6 图 11 的新增成组证据：固定单 checkpoint，AR/FM 各单独 rollout，分别开关显式 CoT；单步 PP Bench 64 次时提升很小，两个五阶段家居任务每格 n=5，且每阶段的子目标外部提供，不能证明模型自己分解长程计划；即使粗水平手评思考质量接近，也不能因不同 rollout 确认唯一瓶颈是 pooling。当前项目站虽列 5 月但已链接 8 月稿，不能替代当时内容；不把整个家族移入 8 月。

### [SHAPER](https://arxiv.org/html/2608.11350v1)

精确 v1 §3.1–3.3、§4.1–4.4：同基础模型和两种动作接口，先改文本 skill，再单独改 harness，从小批轨迹的局部诊断收敛；VLABench 补 harness 在已优化技能上仅约一个点，子集效果不相加。ESI 作用更明显，但参考分来自不同 oracle/口径。token 估算不含原模型训练和最终验收；实验束缚生成代码接口不等进程安全证明，保人工批准与专门执行隔离。

### [CoAdapt-GUI](https://arxiv.org/html/2608.11588v1)

精确 v1 §3.2–3.4、§4.2–4.3、§5：只给已存在的 context 版本写入该轮 reward，冻结被测版本。AndroidWorld-Generalization 的 policy-only 分取已发布基线，非作者同样重跑，AndroidWorld Plus 则控制初始化且 adaptation/held-out 模板与种子不交。目标交互/token、软硬臂比较和评估预算计费，也不证明无信息泄漏。

### [HPSE](https://arxiv.org/html/2608.11660v1)

精确 v1 §2.2、§3.1–3.3、§4.1–4.4：用同模型带新事实 context 教师给局部缺失处补轨迹，剩余由学生产生。从复述、原子回答及多跳重组分别评分，在两种 editor 与四模型有局部增量、个别指标小退，不把完全 on-policy 的控制等同补覆盖。教师、数据构造和编辑累积回归费用仍在，理论只限设定的有效上下文与目标信号。

### [The Wording Effect](https://arxiv.org/html/2608.11694v1)

精确 v1 §2.2/2.5、§3、§4.1/4.2/4.6：人/模型筛选保持原语义和答案的变体，8 个开权重模型、3 benchmark 各抽 500 题；替换生成、验证、打分方可明显改变绝对翻转量。基线高本就正向翻转机会少，负减正随基线增不单独表明强模型内禀脆弱；需要按原可对/可错分母及每题相关聚类观察，所有变体生成、复验及 judge 计费。

### [Hybrid Gated Attention](https://arxiv.org/html/2608.11805v1)

精确 v1 §3.2–3.4、§4.1/4.3–4.5、§6：同 MoE-5B、MLA、500B token 对照无 H-gate 与逐步加支路；分别核训练损失、各任务和低秩容量，不把三项模块收益叠加。作者还在其他主干给有限支持，但基线/训练量及实际 runtime 不同，宽度减小不自动等吞吐；下一步线性或稀疏注意力未证。

### [CAZO](https://arxiv.org/html/2608.12279v1)

精确 v1 §4.1–4.2、§5、§6.1–6.4：冻结 ViT-B/16、在少量适配器估计 Hessian 对角并平滑，曲率代理仅引导估计。ImageNet-C 等控制不同精度、在线复位与累积漂移；相对反传省显存但每步更多前向，k 增加后出现递减收益，耗时不是全部比较中最低。复杂度只在光滑/方差条件内，不推部署 LLM 能直接复用。

## 5. 缺口与下一步

- **隔离的外部保留项：** [Anthropic Multiagent](https://www.anthropic.com/research/multiagent-systems) 的展示日期和 JSON-LD/OG 的同一午夜日期归一值不能证明落窗；只记录书目信息，未复查攻击实验。只以可证明首次公开的作者/厂商档案或同日带时区的官方发布恢复归属，不作为候选和 Books 证据。
- **隔离的外部保留项：** 原窗 Hunyuan ELR 页面与机器时间冲突，当前动态目录表面已明确停止；只以后续提供的合规既有官方档案或原始出版记录定点重开。Meta FAIR 的提交/论文历史列表未恢复；只接纳窗口对应的官方归档，不把精选主页当作覆盖。
- **窗外线索：** Gemini 3.7 Flash 的官方博客发布日期转为北京时间 08-14；可在其自然日仅核一次作者卡及变更范围。本窗不采用 Google Cloud 的其他相邻产品目录为同一模型机制。
- **隔离的 arXiv 日期保留项：** 若想判断 [模拟社会代理](https://arxiv.org/abs/2608.11215v1)、[recurrent depth](https://arxiv.org/abs/2608.11233v1)、[Thea](https://arxiv.org/abs/2608.11246v1)、[从众诊断](https://arxiv.org/abs/2608.11247v1)、[EvoGraph-Mem](https://arxiv.org/abs/2608.11248v1)、[Ksetra](https://arxiv.org/abs/2608.11252v1) 或 [Code-with-Image](https://arxiv.org/abs/2608.11292v1) 是否落窗，已知提交至登记的联合界皆跨北京时间日期；缺含精确身份的 arXiv 公告归日证据或可确证首次公开的作者正文档案。后段因相同问题晚登记的具名线索见[筛选记录](../_sources/daily-20260814/SUPPLEMENT_20261121.md#筛选边界与代表性排除)。不把原报告的相邻编号、数据库日期、第三方摘要当天索引当时区锚点，不作为正面证据或 Books。
- **定点重开条件：** 仅当取得对应历史日期的官方目录、带时区的首次发布记录或精确 v1 公告时复核相应家族，不重开已闭合候选。终态保留项不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：`/root`（补窗非作者，独立验收）。
结论：通过

核对冻结 39 条与有效证据；复算新增 52 个 arXiv 身份的联合日期边界，核对 3 个厂商独立发布与归属。检查标准与例外审阅的范围、设计对侧和代表性排除，确认补窗没有 Books 改动；详情见[独立终审](../_sources/daily-20260814/SUPPLEMENT_20261121.md#独立终审)。

以下为原滚动窗的冻结历史记录，不是本次终审结论。旧复核者 `/root/aug09_16`：通过。

独立复核从 511 项官方公告身份首项开始重放题摘语义筛选，恢复 8 个 false negative，并确认 39/39 exact-v1 或 creator-primary 正文可访问、未见 withdrawn 标记、§3/§4 一一对应。对 Books 的 fresh-context 比较把 16 个原提案降级为已有覆盖；10 个真正增量均逐项核对 source-family marker、正文位置、owner、证据边界与相邻衔接，未发现语义错绑。日期不确定的 Anthropic/Hunyuan 材料作为终态保留项隔离，不用于正面证据、Books 或无遗漏断言；取得带时区 creator-primary 时间记录时只定点重开归属。
