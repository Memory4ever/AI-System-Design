# Daily Research — 2026-09-30

**规范：** V3
**窗口：** 2026-09-29T09:00:00+08:00 ～ 2026-09-30T09:00:00+08:00
**窗口说明：** 用户授权对已有日报只补遗漏。原滚动窗口、候选日期、评分、链接及有效证据保留。
**补充窗口：** 2026-09-29 ～ 2026-09-29
**冻结候选日期：** [补查前原档案](../_sources/daily-20260930/baseline-before-supplement-20261122.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T00:09:21+08:00

## 1. 结论

补充窗口处理 **26 个材料家族**：23 篇首次公开论文、1 篇既有家族的重要修订、2 项机构／项目发布事件；20 项标准、6 项深入审阅，2 项实际 Books 整合并通过独立写后复核，2 项具体已有覆盖，22 项仅报告。逐项证据见 §4，独立日级终审通过。原 42 项的日期、分数、URL、证据与整合结论保持原状，合计 68 项，不将同一相邻日报已审事件再计。

补查中最重要的两个设计改动：Top-k 蒸馏可用完整当前学生分布的随机尾样本恢复**固定 prefix** 的局部梯度期望，不等整轨迹无偏；选择服务配置采用同请求的负向翻转率与有限网格同时放行，不能用候选修复抵销实际回归。两项分别整合进 Ch29、Ch66。另一条重要反证是仅凭可见的记忆检索轨迹不能批准安全检测部署；旧发布建议已被作者撤回，留溯源而不代签恶意，见下方 v3。

原滚动窗冻结 **42 个唯一材料家族**：37 项完成针对采用命题的深入审阅与实际 Books 整合，3 项标准审阅后确认具体已有覆盖，2 项标准审阅后仅保留新增对照证据。实际新增机制进入21个现有章节；没有新增章节，也不把框架/论文名称当成论证主线。当时报告和这批实际写回已通过非作者验收；当时的八项隔离不代表 Coverage/Evidence 通过，现有缺口以 §5 为准。

重要变化集中于三条系统关系：

- 状态复用不是一个“cache hit”指标：原生selector决定正确读取，consumer适配、近似跨迭代cache、recurrent writeback与layout handoff各有不同authority和代价。
- 学习信号必须分开“谁选位置”“谁估贡献”“哪些token受监督”：teacher suffix、segment续跑、advice敏感性和memory增量不等于同一种credit。
- 高共识、高agreement或新排行榜不能直接变成真实能力保证：分组与sensor耦合、人工抽样、共享答案池的任务变化都需独立解释。

原始列表是有界发现入口，不是每日有数百篇长期贡献的断言：实际浏览cs.CL本期145个新标题、cs.DC的24个new/cross标题，另以限定主线题名查询浏览首80条（该查询总命中187，未声称187条全部语义关闭）。它们重叠，**不相加为raw唯一身份或完整摘要数**。42项均实际读完整题摘并取得精确正文/必要证据；首批准入及后续审阅分批独立核查。ER-JEPA被抽检反证后从拟关闭重开为候选，没有为降低工作量删去该证据。

原有八处来源／日期缺口中，G1 与 G2 已确认日期，G5 已恢复两份有日期目录；其余按现有停止条件隔离，见 §5。来源受限不等于论文被验证；没有实验复现或生产性能认证。

## 2. 来源覆盖

原滚动窗来源进度保留在[原阶段停点](../_sources/daily-20260930/PROGRESS.md)；本轮按前一自然日补查，实际入口、抽检及停止见[原始补查记录](../_sources/daily-20260930/SUPPLEMENT_20261122.md)。不常规扫周源，没有独立注册表按需项目触发。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 沿原 [Research](https://openai.com/research/) 加 [官方 RSS](https://openai.com/news/rss.xml) 1421 项日期筛，补窗 4 命中：Dots、training safety cases 已在 09-29 原窗；DevDay 汇总、澳洲政策回应无独立系统增量 | 已检查 | GPT-6.1 Sol 09-29 17:00Z 即 09-30 01:00 北京时间，窗外真实归属见 §5；无依据迁移旧候选 |
| SRC-ANTHROPIC | 沿 [Research](https://www.anthropic.com/research) 09-29 条目；survey 无本项目增量，GLM-5.3 在原页可见 Published 与带时区发布日期字段同为 09-29，补窗采用防御要点 | 已检查 | 不以午夜占位字段认定真实发布时钟；无攻击／复现记录 |
| SRC-GOOGLE-AI | [DeepMind RSS](https://deepmind.google/blog/rss.xml) / [Google Research RSS](https://research.google/blog/rss/)各 100 条筛自然日无命中；原目录范围不扩大；Diffusion Controller 仍链接旧正文 | 受阻 | Google [publications 年度目录](https://research.google/pubs/)不提供目标窗首公开时钟 G3，博客 feed 不替代论文目录 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)空内容；[Blog](https://ai.meta.com/blog/)最新所见07/27，链接publication定点恢复超时 | 受阻 | 空目录不证明零命中，G4 |
| SRC-QWEN | [官网动态](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US) 41、[静态目录](https://qwen.ai/api/page_config?code=research.research-list) 60，实取有日期记录均无补窗项；[Qwen Code stable](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.7) 按 GitHub 正式发布、与边界 PR 及旧 nightly 去重 | 已检查 | npm 晚转载不再计；协议与迁移受影响处定点检查，不扫整仓库 |
| SRC-DEEPSEEK | [官方入口](https://www.deepseek.com/)所见最新V4.1 Flash 09/10，止于窗前 | 已检查 | 本次可见入口未发现本窗相关披露；不保证全网零遗漏 |
| SRC-MOONSHOT | [Blog](https://platform.kimi.com/blog)可见最新2025/11；[GitHub org](https://github.com/MoonshotAI)10/42只作项目发现，updated不当release；[kimi-code release API](https://api.github.com/repos/MoonshotAI/kimi-code/releases?per_page=3)最新三项09/24、09/23、09/19均窗外，停止 | 已检查 | 不以commit更新重启无关代码审阅；只覆盖列明入口 |
| SRC-TENCENT-HUNYUAN | 原滚动窗有限结果在原档；补窗依既有明确停止约束未访问、复访、替代、镜像或用命令尝试 | 受阻 | “全部”列表本窗材料/日期 G6；不对补窗作新覆盖断言 |
| SRC-ZAI | [官方Research](https://www.zhipuai.cn/zh/research)最新08/26→08/14→2025，有序止于窗前 | 已检查 | 本次可见目录未发现本窗项 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)第1/13页20项08/18→05/14，止于窗前；SeedRealtime作者Blog正文日期恢复为08/05，非本窗新项 | 已检查 | 不用后续索引日重评分旧全文 |
| SRC-BAIDU-ERNIE | [中文Blog](https://ernie.baidu.com/blog/zh/)第1/2页最新05/09→2025/11，止于窗前 | 已检查 | 本次可见入口未见本窗项 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)Papers最新06/29 MOPD，止于窗前；Blogs15个undated按钮无href，原HTML未得对应技术正文链接 | 受阻 | Blog身份/公开日期G7；Papers与Blogs分开，不宣称全站零命中 |
| SRC-MINIMAX | [英文Blog](https://www.minimax.io/blog)最新08/13→07/31→06/09，止于窗前 | 已检查 | 范围是列明技术入口，不宣称全网穷尽 |
| SRC-ARXIV | 原滚动窗沿 09-30 公告；新增在 [09-29 官方 Catchup](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-29) 十二分类分组内按四个主线主题做有界题名、具名完整题摘、修订定点与去重检查，见[原始补查记录](../_sources/daily-20260930/SUPPLEMENT_20261122.md) | 已检查 | 宽列表不是全量审阅。旧 Environment Steering 的首公开 G8 仍缺；撤回不入选 |

原滚动窗口的 arXiv 主题查询为 `ti:"language model" OR ti:LLM OR ti:MoE OR ti:"world model" OR ti:VLA OR ti:"KV cache" OR ti:pretraining OR ti:transformer`，`submittedDate:[202609281800 TO 202609291800]`，start=0/max_results=80；早期四个主题query各max40只作补检线索，不宣称其余结果全关闭。搜索不能支持技术结论，采用依据均回到原文。

## 3. 候选与判断

原窗口行中“09/30公告08:00推定”指[官方本期new/cross列表](https://arxiv.org/list/cs.CL/new?show=2000)及[availability日程](https://info.arxiv.org/help/availability.html)对应的 `2026-09-30T08:00:00+08:00`，并非实际秒级观测或全网首发保证。官方Submitted字段为提交UTC原值，不替代公开。各家族身份和提交原值保留于下列证据笔记；更早作者正文会优先校正。SYNTH单列本期新增证据事件，旧机制不重评。当前官方事件页未见撤回信号，不为此遍历全部版本史。

补充窗 26 行接在原 42 行之后。论文日期由官方 09-29 New / Replacement 确认，机构发布据各自原件。六个深入项只读受实际知识差额、发布、纠正或安全边界影响的必要内容。

三维评分顺序：Design Delta + System Reach + Durability。5～6分的实际整合项因§4列出的具体机制缺口/设计修正补足深入审阅，未升分来配合Books。最多三条演进摘要不限制逐项审阅。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Sieve and Sage: Efficient Distraction Filtering for Reliable RALM Abstention — 2609.35794v1](https://arxiv.org/html/2609.35794v1) | 2026-09-30T08:00:00+08:00 | 检索缺证据与存在证据却受干扰需要不同补救；生成前gate提供条件性路由。 2+2+2=6 | 深入完成 | 整合：`AGENT-RAG` / [Ch76](../../../../books/part-07-agent/76-rag.md) |
| [When Successful Memories Mislead Embodied Agents: Memory Adaption For Task-Conditioned Execution — 2609.35808v1](https://arxiv.org/html/2609.35808v1) | 2026-09-30T08:00:00+08:00 | 成功轨迹的旧动作schema仍能误导；将接口兼容收益与压缩收益分开。 3+1+2=6 | 深入完成 | 整合：`AGENT-MEMORY` / [Ch77](../../../../books/part-07-agent/77-memory.md) |
| [How to Run Statistics over LLM Judges and Trust the Results: Calibrated Inference for Small-Sample AI Evaluation with evalstats — 2609.35815v1](https://arxiv.org/html/2609.35815v1) | 2026-09-30T08:00:00+08:00 | 高judge agreement不保证区间/检验校准；人工配对抽样和估计不确定性改变发布判断。 3+2+3=8 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` / [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Less Uniform Discrete Diffusion is More Powerful and Scalable — 2609.35817v1](https://arxiv.org/html/2609.35817v1) | 2026-09-30T08:00:00+08:00 | uniform reverse目标的平滑与corruption身份耦合；清洁目标和per-token time改变训练解释。 2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` / [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [When Should LLMs Trust Their Own Revisions? A Risk-Aware Study of Intrinsic Self-Correction — 2609.35832v1](https://arxiv.org/pdf/2609.35832v1) | 2026-09-30T08:00:00+08:00 | 修正错误与引入新错必须分账，revision前gate和后验acceptance预算不同。 2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` / [Ch80](../../../../books/part-07-agent/80-reflection.md) |
| [The Detectability Gap: Hidden Heterogeneity in Hallucination Detection Across Language Models — 2609.35860v1](https://arxiv.org/html/2609.35860v1) | 2026-09-30T08:00:00+08:00 | 用同一统计量定义难组再测detectability会自造gap；冻结partition后须换signal检验。 3+1+2=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` / [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Mnemon: Raw Records, Fast Judgments, Slow Thoughts — 2609.36059v1](https://arxiv.org/html/2609.36059v1) | 2026-09-30T08:00:00+08:00 | raw authority已覆盖；新增判定器替换条件及waves、总判断、lifecycle cost的不同预算。 2+2+3=7 | 深入完成 | 整合：`AGENT-MEMORY` / [Ch77](../../../../books/part-07-agent/77-memory.md) |
| [Targeting Pivotal Decisions for Credit Assignment in Agentic Reinforcement Learning — 2609.36178v1](https://arxiv.org/html/2609.36178v1) | 2026-09-30T08:00:00+08:00 | judge选址不等数值credit；恢复两端状态，用固定current policy续跑估局部贡献。 2+2+2=6 | 深入完成 | 整合：`TRAIN-GRPO` / [Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Learning from Teacher Continuations at Student States — 2609.36246v1](https://arxiv.org/html/2609.36246v1) | 2026-09-30T08:00:00+08:00 | teacher文本continuation免logit接口，但其后续状态及CE监督边界不同于逐token纠错。 2+2+2=6 | 深入完成 | 整合：`TRAIN-SFT` / [Ch29](../../../../books/part-04-training-system/29-sft.md) |
| [Reliable Parallel Decoding in Masked Diffusion Language Models — 2609.36452v1](https://arxiv.org/html/2609.36452v1) | 2026-09-30T08:00:00+08:00 | 同pass高confidence不足以joint commit；final-layer稳定性与未解决上游熵约束承诺集合。 2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` / [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [ParaAnya: Accelerating Parallel Diffusion Sampling with Plug-and-Play Output Caching — 2609.36522v1](https://arxiv.org/html/2609.36522v1) | 2026-09-30T08:00:00+08:00 | 并行迭代反复访问同timestep可缓存输出，但命中检查及通信可能吃掉NFE收益。 2+2+2=6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` / [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [SEED: Self-Speculative Decoding via Implicit Encoder-Decoder — 2609.36590v1](https://arxiv.org/html/2609.36590v1) | 2026-09-30T08:00:00+08:00 | verifier刷新deep KV，再由薄末层读raw embedding起草，形成自推测的另一条件分支。 2+2+2=6 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` / [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [Replay the Curvature: Accurate and Scalable NVFP4 Quantization for Large Language Model Inference — 2609.36654v1](https://arxiv.org/html/2609.36654v1) | 2026-09-30T08:00:00+08:00 | 未来列可补偿时当前误差应条件化；scale候选需私有回放真实顺序量化轨迹。 2+2+2=6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` / [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [ATTUNER: Recomputation-Free KV Cache Reuse via Query-Side Adaptation — 2609.36722v1](https://arxiv.org/pdf/2609.36722v1) | 2026-09-30T08:00:00+08:00 | 独立artifact KV丢跨artifact条件；冻结cache producer并训练query consumer，不将位置修复当充分条件。 2+2+2=6 | 深入完成 | 整合：`INFER-KV-CACHE` / [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Reshaping Rollout Workloads for Asynchronous RL Post-Training on Heterogeneous Accelerators — 2609.36899v1](https://arxiv.org/html/2609.36899v1) | 2026-09-30T08:00:00+08:00 | 暂停长轨迹可改善resident组成；depart/destination分离改变异构rollout调度。 2+2+2=6 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` / [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [MultiTalk: Scaling Full-Duplex Speech Models to Long, Multi-Party, Bilingual Conversation — 2609.36903v1](https://arxiv.org/html/2609.36903v1) | 2026-09-30T08:00:00+08:00 | 长多方双语评价及固定架构data对照限制由短dyadic效果外推的能力判断。 2+2+2=6 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` / [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)；新增证据不改长期机制，旧机制不重评 |
| [Dating the Model: Hidden Dates in System Prompts Affect LLM Evaluation — 2609.36931v1](https://arxiv.org/html/2609.36931v1) | 2026-09-30T08:00:00+08:00 | system date是确定性输入干预，隐藏默认值可改变比较而非随机采样噪声。 2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` / [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Efficient Agentic LLM Serving over SSD-based Sparse KV Storage — 2609.36938v1](https://arxiv.org/html/2609.36938v1) | 2026-09-30T08:00:00+08:00 | 预测层间selector可预取，但target native selector及缺失补读仍决定Attention可见状态。 2+2+2=6 | 深入完成 | 整合：`INFER-KV-CACHE` / [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [ER-JEPA: Experience Replay Improves Joint-Embedding Predictive Learning in Language Models — 2609.36952v1](https://arxiv.org/html/2609.36952v1) | 2026-09-30T08:00:00+08:00 | 匹配compute/token/current-batch对照仍显示历史内容作用；初筛关闭理由因此被独立反证。 2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-SFT` / [Ch29](../../../../books/part-04-training-system/29-sft.md) |
| [Purlin: Separating Orchestration from the Datapath of Collectives — 2609.36954v1](https://arxiv.org/html/2609.36954v1) | 2026-09-30T08:00:00+08:00 | layout/copy-reduce语义和coordination可复用，但hardware datapath及数值policy不等价。 2+2+2=6 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` / [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [Cobalt: Leveraging Expert Co-activation for Efficient Distributed MoE Training — 2609.36959v1](https://arxiv.org/html/2609.36959v1) | 2026-09-30T08:00:00+08:00 | 单token多expert的destination-node union不同于各expert负载和，改变布局目标。 2+2+2=6 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` / [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [Learning from Think-Mode Advantage via On-Policy Distillation — 2609.37044v1](https://arxiv.org/html/2609.37044v1) | 2026-09-30T08:00:00+08:00 | teacher优势与trace对兄弟response的可转移性分离，用group路由权重而非一律强模仿。 2+1+2=5 | 深入完成 | 整合：`TRAIN-SFT` / [Ch29](../../../../books/part-04-training-system/29-sft.md) |
| [vSkipper: Translating Dynamic Layer Skipping into LLM Serving Gains — 2609.37062v1](https://arxiv.org/html/2609.37062v1) | 2026-09-30T08:00:00+08:00 | 内部skip仍需本层KV投影和route元数据；policy省层不自动成为引擎收益。 3+2+2=7 | 深入完成 | 整合：`INFER-SGLANG` / [Ch51](../../../../books/part-05-inference-system/51-sglang.md) |
| [ToolFence: Fine-Grained Authorization for Secure Tool-Using LLM Agents — 2609.37196v1](https://arxiv.org/html/2609.37196v1) | 2026-09-30T08:00:00+08:00 | capability shape grant与当前具体值provenance分离；缓存授权不能缓存证据真值。 3+2+2=7 | 深入完成 | 整合：`PLATFORM-SECURITY` / [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Compiling Learning Problems into Adaptation Programs for Language Models — 2609.37371v1](https://arxiv.org/html/2609.37371v1) | 2026-09-30T08:00:00+08:00 | episode geometry可摊销选择adaptation program；未知family仍需default与适配成本预算。 2+1+2=5 | 深入完成 | 整合：`TRAIN-LORA` / [Ch30](../../../../books/part-04-training-system/30-lora.md) |
| [Your Benchmark Is Not Saturated: Reviving Multiple-Choice Evaluation with Answer Pooling — 2609.37494v1](https://arxiv.org/html/2609.37494v1) | 2026-09-30T08:00:00+08:00 | 共享答案池把单题分类变耦合assignment；chance和干扰控制变化须与原任务分开。 2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` / [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [DScale: Scaling Block-Diffusion Speculative Decoding with Adaptive Verification — 2609.37532v1](https://arxiv.org/html/2609.37532v1) | 2026-09-30T08:00:00+08:00 | 保完整草稿而限ragged verification共享预算；图固定地址不意味着commit边界固定。 2+2+2=6 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` / [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [E-MoE: Enhanced Mixture-of-Experts for Non-Factorized Diffusion Language Models — 2609.37533v1](https://arxiv.org/html/2609.37533v1) | 2026-09-30T08:00:00+08:00 | 离散router latent可让parallel reverse采样相关；clean/noisy router匹配决定训练推理接口。 2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` / [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Correct, Don't Delete: Mitigating Emergent Misalignment with Corrective Supervision — 2609.37624v1](https://arxiv.org/html/2609.37624v1) | 2026-09-30T08:00:00+08:00 | 删除坏监督移除该输入的训练机会，纠正则尝试供正面目标；两种intervention不可混同。 2+1+2=5 | 深入完成 | 整合：`TRAIN-DATA` / [Ch27](../../../../books/part-04-training-system/27-data.md) |
| [SPLASH: Switching Parallel Layouts of Attention with Seamless Handoff for LLM Serving — 2609.37626v1](https://arxiv.org/html/2609.37626v1) | 2026-09-30T08:00:00+08:00 | projection/KV ownership解耦后，live-layout切换需稳态+暂态容量及共同handoff。 3+2+2=7 | 深入完成 | 整合：`INFER-SCHEDULING` / [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [Honeycomb: Constant-Size Scene Memory Representation for Video World Models — 2609.37690v1](https://arxiv.org/html/2609.37690v1) | 2026-09-30T08:00:00+08:00 | 固定planes在expanding bounds下warp/coarsen；存储恒定不等信息精度恒定。 2+2+3=7 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` / [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [Delta-Matching: Closing the Final Gap of Native 8-bit Training for LLMs — 2609.37852v1](https://arxiv.org/html/2609.37852v1) | 2026-09-30T08:00:00+08:00 | 量化dP使saved delta失配，重算匹配contraction恢复softmax梯度零行和。 3+2+3=8 | 深入完成 | 整合：`TRAIN-PRETRAINING` / [Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [Retrieval Capacity of Self-Attention Under Competition — 2609.37879v1](https://arxiv.org/html/2609.37879v1) | 2026-09-30T08:00:00+08:00 | 权重不等独立知识贡献；V方向及delete/renormalize不同干预改变诊断解释。 2+1+3=6 | 深入完成 | 整合：`MODEL-SELF-ATTENTION` / [Ch14](../../../../books/part-02-model/14-self-attention.md) |
| [It's All Training: A Fully Synthetic Single-Stage Recipe for LLMs — 2609.37891v1](https://arxiv.org/html/2609.37891v1) | 2026-09-30T08:00:00+08:00 | 旧synthetic pipeline不重算；本窗同600M/data trace ablation和seed外反证限制效率归因。 2+1+2=5 | 标准完成 | 仅报告：`TRAIN-PRETRAINING` / [Ch28](../../../../books/part-04-training-system/28-pretraining.md)；新增证据不改长期机制，旧机制不重评 |
| [Scaling Zero-Order Pretraining through Model Sharding — 2609.37899v1](https://arxiv.org/html/2609.37899v1) | 2026-09-30T08:00:00+08:00 | 可分目标移除跨expert SPSA噪声，以表征耦合换独立更新，非通用通信分片。 2+2+3=7 | 深入完成 | 整合：`TRAIN-PRETRAINING` / [Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [Learning What to Remember: Long-horizon Counterfactual Memory Optimization — 2609.37930v1](https://arxiv.org/html/2609.37930v1) | 2026-09-30T08:00:00+08:00 | rewrite总效用含继承收益；相邻状态对同future targets的增量才接近本次write credit。 2+2+3=7 | 深入完成 | 整合：`AGENT-MEMORY` / [Ch77](../../../../books/part-07-agent/77-memory.md) |
| [How Local Mixing Encodes Relative Position in Global NoPE Attention — 2609.38109v1](https://arxiv.org/html/2609.38109v1) | 2026-09-30T08:00:00+08:00 | 局部mixing及Q/K对齐能读implicit recency，修正必须显式PE的绝对句。 2+1+3=6 | 深入完成 | 整合：`MODEL-POSITION-ENCODING` / [Ch13](../../../../books/part-02-model/13-position-encoding.md) |
| [WUSH-KV: KV Cache Quantization with Data-Adaptive Transforms — 2609.38121v1](https://arxiv.org/html/2609.38121v1) | 2026-09-30T08:00:00+08:00 | K/query与V/output需要不同consumer metric，post-RoPE变换折叠及在线代价不同。 2+2+2=6 | 深入完成 | 整合：`INFER-KV-CACHE` / [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [HelixWorld: A Real-time Interactive Audio-Visual World Model — 2609.38123v1](https://arxiv.org/html/2609.38123v1) | 2026-09-30T08:00:00+08:00 | camera/world state联合条件视听，在student自身轨迹纠偏streaming而非只换音轨。 2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` / [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [AdviSD: Learning to Advise Frontier LLMs via Targeted Multi-Turn Self-Distillation — 2609.38142v1](https://arxiv.org/html/2609.38142v1) | 2026-09-30T08:00:00+08:00 | advisor对recorded response的预测敏感性可选择监督，但不是executor反事实因果。 2+2+3=7 | 深入完成 | 整合：`TRAIN-GRPO` / [Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Rho: A Foundation for Efficiently Adaptable VLA Models — 2609.38164v1](https://arxiv.org/html/2609.38164v1) | 2026-09-30T08:00:00+08:00 | embodiment midtraining→任务更新→冻结action generator的latent repair分开适配authority。 2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` / [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [STEPQuant: When and Where Errors Matter in Delta-Rule Recurrent State Quantization — 2609.38169v1](https://arxiv.org/html/2609.38169v1) | 2026-09-30T08:00:00+08:00 | state误差随transition传播；readout时序与temporal/spatial敏感度影响量化生命周期。 2+2+3=7 | 深入完成 | 整合：`INFER-GPU-MEMORY` / [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [KV-Lingo: Learning KV-Cache Translators with Distillation — 2609.32610v1](https://arxiv.org/html/2609.32610v1) | 2026-09-29 | 源 KV 和目标 KV 不相容；拟合目标预测的近似层映射可替代部分重 prefill，并需保留失败回退；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` / [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Hesitation-Aware On-Policy Distillation for Diffusion Language Models — 2609.33301v1](https://arxiv.org/html/2609.33301v1) | 2026-09-29 | 同次扩散 forward 已预测未提交位置；按实际轨迹调整蒸馏监督，不等加快每次线上请求；2+1+2=5 | 标准完成 | 仅报告：受限 diffusion 学生的监督位置对照 |
| [Dense Is Not Enough: Hierarchical Supervision Allocation for Long-Horizon On-Policy Distillation — 2609.33409v1](https://arxiv.org/html/2609.33409v1) | 2026-09-29 | 局部 token 分歧不是未来效用；先由同一学生的配对后续验证，再聚焦可学习 turn/位置；2+2+2=6 | 标准完成 | 仅报告：受限长轨迹对照 |
| [Tsubame: Tree Replay for Diffusion-Based Speculative Decoding — 2609.33652v1](https://arxiv.org/html/2609.33652v1) | 2026-09-29 | 树形规划不必绑定决定性的候选；冻结形状后随机填充并由相容 verifier 保目标分布；2+2+2=6 | 标准完成 | 仅报告：现有 target authority 下的有限双 pass 实现 |
| [Positions Are Not Facts: The Mismatch Between KV Caches and Memory — 2609.33759v1](https://arxiv.org/html/2609.33759v1) | 2026-09-29 | 隐去旧值不等更新事实；同位置重建与旧状态搬移分离历史依赖损失；3+1+2=6 | 标准完成 | 仅报告：事实更新的负面和控制证据 |
| [MAS-OPD: On-Policy Distillation for Multi-agent Systems — 2609.34234v1](https://arxiv.org/html/2609.34234v1) | 2026-09-29 | 全队奖励不能直接归角色；逐角色教师差分与教师特权冲突归因分工；2+2+2=6 | 标准完成 | 仅报告：同一模型家族、固定角色协议的对照 |
| [Unbiased Top-k Estimation for On-Policy Distillation — 2609.34447v1](https://arxiv.org/html/2609.34447v1) | 2026-09-29 | 纯 Top-k 会弃掉尾梯度；完整学生分布的一个样本在固定 prefix 上按期望补回；2+1+3=6 | 深入完成 | 整合：`TRAIN-SFT` / [Ch29](../../../../books/part-04-training-system/29-sft.md) |
| [Understanding On-Policy Distillation: A Mechanistic Interpretability Perspective via Sparse Crosscoders — 2609.35210v1](https://arxiv.org/html/2609.35210v1) | 2026-09-29 | 共同 AE 编码混合各模型使用；单 checkpoint swap readout 与特征干预分开检测重加权；2+1+2=5 | 标准完成 | 仅报告：冻结共享字典下的可解释性观察 |
| [When Keywords Drop but Classifiers Hold: Soft Refusals under KV Cache Compression — 2609.31678v1](https://arxiv.org/html/2609.31678v1) | 2026-09-29 | 同回复下压缩可令关键词报警与分类/人工判定分叉，应按实际上线条件多量尺取证；3+1+2=6 | 深入完成 | 仅报告：安全量尺需按实际上线配置校准 |
| [HERO-MoE: Historical Expert Routing with Scale-Preserving Fusion — 2609.32581v1](https://arxiv.org/html/2609.32581v1) | 2026-09-29 | router 只读当前输入时错过旧层先验；保原 token 选择、用 detach 历史加有尺度控制的残差；2+1+2=5 | 标准完成 | 仅报告：单一主规模的 router 分支对照 |
| [Faster Block-Diffusion Serving with Distribution-Free Risk Guarantees — 2609.33887v1](https://arxiv.org/html/2609.33887v1) | 2026-09-29 | 部署平均准确率掩盖单题回归；同请求负向翻转和有限网格同时放行改变速度档准入；2+2+2=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` / [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Does Execution Require Target KV Fidelity? A Mixed-Fidelity KV Runtime for LLM Serving — 2609.33536v1](https://arxiv.org/html/2609.33536v1) | 2026-09-29 | 只有 TARGET 可读会阻塞请求；用可回收亦可运行的 BASE 状态与后置恢复解耦；2+2+2=6 | 标准完成 | 仅报告：有 CPU backing 和 dual-mode kernel 的压力控制实例 |
| [A Cheap Verifier is Good Enough: LLM Post-training is Robust to Erroneous Rewards — 2609.33467v1](https://arxiv.org/html/2609.33467v1) | 2026-09-29 | 训练前 judge agreement 不替训练后策略排序；同协议显式统计较便宜的奖励选择及反侧；2+2+2=6 | 标准完成 | 仅报告：半可验证训练奖励的比较证据 |
| [The GUI Is Not the State: Diagnosing State Aliasing in GUI World Models — 2609.32679v1](https://arxiv.org/html/2609.32679v1) | 2026-09-29 | 同观察+动作可有不同真实转移；严格配对测别名、由历史恢复可供模型消费的状态；2+2+2=6 | 标准完成 | 仅报告：Android 观察别名的受控验证 |
| [What Must a World Model Distinguish for Planning? — 2609.33030v1](https://arxiv.org/html/2609.33030v1) | 2026-09-29 | 终选充分信息不一定用于搜索也充分；区分 query 选候选与固定动作预测；2+2+2=6 | 标准完成 | 仅报告：候选生成与最终选择的分辨率对照 |
| [The Low-Rank Structure of VLA Reinforcement Learning — 2609.34599v1](https://arxiv.org/html/2609.34599v1) | 2026-09-29 | 把更新归因到 action expert 的 timestep 模块；离散 BC 反例限定 RL 独有性；2+1+2=5 | 标准完成 | 仅报告：flow VLA 的 timestep 模块归因对照 |
| [Natural State-Prediction Accuracy Can Hide Weak Controlled Responsiveness in VLA Readouts — 2609.34684v1](https://arxiv.org/html/2609.34684v1) | 2026-09-29 | 自然 MAE 混合目标与背景共变；物理交叉观察分别验误差、目标响应和上下文稳定；3+1+2=6 | 标准完成 | 仅报告：VLA 的状态／上下文交叉诊断 |
| [When Does Selection Replace Extraction? A Pre-Registered Test of Agent Memory with a Typed Decision Model — 2609.34227v1](https://arxiv.org/html/2609.34227v1) | 2026-09-29 | 抽取并不恒优于选原话；等 context 下预算和正确拒答改变成本／质量取舍；2+2+2=6 | 标准完成 | 仅报告：预算不同导致 selection/extraction 取舍反转的证据 |
| [ControlScope: Workflow Revision and Reliability in LLM Agents — 2609.34313v1](https://arxiv.org/html/2609.34313v1) | 2026-09-29 | 修复权限扩大不保证实际修好；固定公开状态并分离可选修复、操作选择和后续执行；2+2+2=6 | 标准完成 | 仅报告：控制权限与实际修复承诺的受限对照 |
| [When to Evict, Not What to Keep: Draft-Guided Eviction for Training-Free KV-Cache Compression — 2609.33334v1](https://arxiv.org/html/2609.33334v1) | 2026-09-29 | 保留分数固定时，先经历初始回答轨迹再淘汰可恢复质量；反证把注意质量当唯一代理；2+2+2=6 | 标准完成 | 仅报告：时点与打分规则解耦的受限消融 |
| [KVCMAS: Efficient KV cache Correction for Shared Context in Multi-Agent Systems — 2609.34060v1](https://arxiv.org/html/2609.34060v1) | 2026-09-29 | 不同角色前缀破坏同文本缓存兼容；首角色 native cache 可作接力锚，避免工作流外参考预填；2+2+2=6 | 标准完成 | 仅报告：同模型角色工作流的有限近似状态对照 |
| [PulseInfer: I/O-Centric Sparse KV Cache Offloading for Efficient Long-Context LLM Decoding — 2609.34555v1](https://arxiv.org/html/2609.34555v1) | 2026-09-29 | 稀疏 offload 后召回带宽成为瓶颈；层调度与准入适应召回差异，聚合小传输；2+2+2=6 | 标准完成 | 仅报告：受测设备／长度的召回 I/O 诊断 |
| [In-Flight KV Cache with Clean Anchors for Faster Autoregressive Video Diffusion — 2609.32540v1](https://arxiv.org/html/2609.32540v1) | 2026-09-29 | 历史 KV 不必另做更新 forward；同 stage 在途 cache 与疏 clean anchor 以不同时间尺度补偿；2+2+2=6 | 标准完成 | 仅报告：视频 stage cache 的受限吞吐与画质对照 |
| [Retrieval Observability Bounds on Provenance Detection for Agent Memory Poisoning — 2606.30566v3](https://arxiv.org/html/2606.30566v3) | 2026-09-29 | 重要修订：良性操作也匹配签名，撤回独立检测及预筛部署结论；不重复评分 | 深入完成 | 已有覆盖：`AGENT-MEMORY` / [Ch77](../../../../books/part-07-agent/77-memory.md) |
| [GLM-5.3 and the spread of advanced cyber capabilities](https://www.anthropic.com/research/glm-5-3-and-the-spread-of-advanced-cyber-capabilities) | 2026-09-29 | 离线能力证据与发布后接口、权限和防御保障须分别核验，默认拒绝不是独立防线；2+2+2=6 | 深入完成 | 仅报告：独立能力与防御边界外证 |
| [Qwen Code v0.24.7](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.7) | 2026-09-29 | 已共享 replay 方案不能代替升级可用性；稳定发布让迁移按 Session keyset 分页，并补两条日志流的非零 cursor 恢复验收；2+2+2=6 | 深入完成 | 仅报告：稳定版新增升级/回放可靠性及接口交付 |

## 4. 证据与知识整合

原滚动窗精确版本均为表中的v1；HTML优先，Self-Correction与ATTUNER采用同版PDF，Mnemon读取无版本HTML并确认页头v1。以下逐项定位采用命题、关键对照/限制和实际正文，不以“已吸收语义增量”替代细节。未复现实验、未审全部artifact；性能结论只限作者配置，具体配置与未披露字段在关联笔记，不将算子/孤立计时当serving SLO。

### [Sieve and Sage: Efficient Distraction Filtering for Reliable RALM Abstention — 2609.35794v1](https://arxiv.org/html/2609.35794v1)

生成前区分 distraction/missing 的 gate 段；离线标签依赖 reference/NLI，主噪声模拟、专家域仍需校准；classifier不是证据真值，更保守拒答会牺牲coverage。 最终整合位置：`AGENT-RAG` / [Ch76](../../../../books/part-07-agent/76-rag.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/INDEPENDENT_ADMISSION_CALIBRATION.md)。

### [When Successful Memories Mislead Embodied Agents: Memory Adaption For Task-Conditioned Execution — 2609.35808v1](https://arxiv.org/html/2609.35808v1)

lossless source/derived memory 段补历史action normalization。§3–4因子对照：冻结exact-match map，未匹配不猜；紧凑表示并非总优于normalized全文，fresh规划保留full fallback。 最终整合位置：`AGENT-MEMORY` / [Ch77](../../../../books/part-07-agent/77-memory.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/INDEPENDENT_EVIDENCE_CHECK.md)。

### [How to Run Statistics over LLM Judges and Trust the Results: Calibrated Inference for Small-Sample AI Evaluation with evalstats — 2609.35815v1](https://arxiv.org/html/2609.35815v1)

Judge Ranking后补统计推断合同。§2–6/9.6/B1要求MCAR同item人工配对，λ估计/收缩付power代价；小样本bootstrap CI警告不等禁止所有resampling，模拟不证明所有tool接口有效。 最终整合位置：`PLATFORM-EVALUATION-SYSTEM` / [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/ROOT_EVIDENCE_NOTES.md)。

### [Less Uniform Discrete Diffusion is More Powerful and Scalable — 2609.35817v1](https://arxiv.org/html/2609.35817v1)

生成objective段补目标/条件身份。§3–4/ablation只支持特定初始化、mask及训练配置；per-token时间不是corruption oracle，token/step不是latency；大UDLM从零预训练未验证。 最终整合位置：`MULTIMODAL-GENERATIVE-PARADIGMS` / [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/INDEPENDENT_EVIDENCE_CHECK.md)。

### [When Should LLMs Trust Their Own Revisions? A Risk-Aware Study of Intrinsic Self-Correction — 2609.35832v1](https://arxiv.org/pdf/2609.35832v1)

已有覆盖：正文已推导(1−A)ECR−A EIR，并区分verify-first与预算。PDF§3–4/6读29模型三数据集；仅两组GSM8K初答/修订文件可回溯，gate汇总缺对应paired records、冻结配置和不相交IDs，收益只作descriptive，不写成验证过的无偏优势。 最终已有覆盖位置：`AGENT-REFLECTION` / [Ch80](../../../../books/part-07-agent/80-reflection.md)。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/ROOT_EVIDENCE_NOTES.md)。

### [The Detectability Gap: Hidden Heterogeneity in Hallucination Detection Across Language Models — 2609.35860v1](https://arxiv.org/html/2609.35860v1)

高共识错误段补非循环证据阶梯。§2–7分组是operational不是latent真理；换signal仍共享响应；单轨迹diffusion检测只在LLaDA三任务/Dream PopQA显著，困难组不是不可检测。 最终整合位置：`PLATFORM-EVALUATION-SYSTEM` / [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/INDEPENDENT_EVIDENCE_CHECK.md)。

### [Mnemon: Raw Records, Fast Judgments, Slow Thoughts — 2609.36059v1](https://arxiv.org/html/2609.36059v1)

lossless/lazy段补decision/rank contract及成本边界。§4–7单调替换还须固定阈值；少量answer context可能以广扫描换来，ECI不含read/write，历史增长仍增搜索；不同grader榜单不合并。 最终整合位置：`AGENT-MEMORY` / [Ch77](../../../../books/part-07-agent/77-memory.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/INDEPENDENT_COMPLEMENT_REVIEW.md)。

### [Targeting Pivotal Decisions for Credit Assignment in Agentic Reinforcement Learning — 2609.36178v1](https://arxiv.org/html/2609.36178v1)

语义Segment段中旧milestone限制之后。§3–5无偏解释有确定段执行/无中间reward/gamma1前提；positive-only bonus不继承训练无偏，续跑不进训练batch、额外时间与不可回滚fallback保留。 最终整合位置：`TRAIN-GRPO` / [Ch33](../../../../books/part-04-training-system/33-grpo.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/INDEPENDENT_EVIDENCE_CHECK.md)。

### [Learning from Teacher Continuations at Student States — 2609.36246v1](https://arxiv.org/html/2609.36246v1)

Teacher Text Continuation段。§2–5只在student新prefix后采teacher自身suffix，student/env内容mask出loss；跨tokenizer靠文本；滞后/不可恢复prefix及teacher成本保留，top16 KL不是exact对照。 最终整合位置：`TRAIN-SFT` / [Ch29](../../../../books/part-04-training-system/29-sft.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/ROOT_EVIDENCE_NOTES.md)。

### [Reliable Parallel Decoding in Masked Diffusion Language Models — 2609.36452v1](https://arxiv.org/html/2609.36452v1)

并行承诺段补同pass跨层稳定/entropy budget。§2–4不是跨denoising-step收敛，也不证明joint correctness；空集fallback保活性，full/block质量吞吐条件不同，NFE少可能更慢。 最终整合位置：`MULTIMODAL-GENERATIVE-PARADIGMS` / [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/INDEPENDENT_EVIDENCE_CHECK.md)。

### [ParaAnya: Accelerating Parallel Diffusion Sampling with Plug-and-Play Output Caching — 2609.36522v1](https://arxiv.org/html/2609.36522v1)

跨迭代同Timestep近似cache独立段。§2–4/Algo1–2缓存(xhat,epshat)，τcache≠solverτ，状态不同使轨迹近似；SD1.5 matched 8GPU对照与1vs8资源比较分开，小τ少NFE仍更慢。 最终整合位置：`INFER-TENSORRT-LLM` / [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/ROOT_EVIDENCE_NOTES.md)。

### [SEED: Self-Speculative Decoding via Implicit Encoder-Decoder — 2609.36590v1](https://arxiv.org/html/2609.36590v1)

MTP/full-target段后。§4–5不新增独立cross-attention，联合训练后target才是verifier authority，非原checkpoint分布保证；task-specific SFT/greedy单卡不能外推生产goodput，空代码库不称复现。 最终整合位置：`INFER-SPECULATIVE-DECODING` / [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/INDEPENDENT_EVIDENCE_CHECK.md)。

### [Replay the Curvature: Accurate and Scalable NVFP4 Quantization for Large Language Model Inference — 2609.36654v1](https://arxiv.org/html/2609.36654v1)

未来补偿与舍入代价段。§4/Eq12–14/§5/AppendixD：Schur连续松弛不是离散全局最优；候选同起点独立回放，winner才commit；15,461题七任务限定W4A4结果，搜索更宽不总更好。 最终整合位置：`INFER-TENSORRT-LLM` / [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/ROOT_EVIDENCE_NOTES.md)。

### [ATTUNER: Recomputation-Free KV Cache Reuse via Query-Side Adaptation — 2609.36722v1](https://arxiv.org/pdf/2609.36722v1)

固定Producer/适配Consumer段。PDF§3–5/D/E只训query LoRA，artifact KV不变但online hidden/KV变化；warm TTFT不含离线构造，跨域可退步，oracle只是条件性诊断不是values无误差证明。 最终整合位置：`INFER-KV-CACHE` / [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/ROOT_EVIDENCE_NOTES.md)。

### [Reshaping Rollout Workloads for Asynchronous RL Post-Training on Heterogeneous Accelerators — 2609.36899v1](https://arxiv.org/html/2609.36899v1)

rollout/version段补resident/pending pools。§4–6迁移保policy identity，兼容才KV fan-in否则re-prefill；in-flight credit不硬限轨迹年龄，硬件affinity与迁移/吞吐-tail成本保留。 最终整合位置：`TRAIN-DISTRIBUTED-TRAINING` / [Ch36](../../../../books/part-04-training-system/36-distributed-training.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/INDEPENDENT_ADMISSION_CALIBRATION.md)。

### [MultiTalk: Scaling Full-Duplex Speech Models to Long, Multi-Party, Bilingual Conversation — 2609.36903v1](https://arxiv.org/html/2609.36903v1)

仅报告：新贡献主要是长场景/数据控制证据，既有全双工表示和评价边界可承载，不新增通用机制。§2–3多数训练小时为synthetic非真实；混合非target speakers不等逐人建模，协议结果不证明任意长会话。 最终仅报告位置：`MULTIMODAL-REPRESENTATION` / [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/INDEPENDENT_EVIDENCE_CHECK.md)。

### [Dating the Model: Hidden Dates in System Prompts Affect LLM Evaluation — 2609.36931v1](https://arxiv.org/html/2609.36931v1)

已有覆盖：run identity、完整system prompt、cohort/render及resolved-model receipt已有具体要求。§3–4九模型六数据集控制日期（§5.5仅precision/batch受限对照）；proprietary一周调用仍有漂移，不能声称所有日期效应总大于其他因素。 最终已有覆盖位置：`PLATFORM-EVALUATION-SYSTEM` / [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/ROOT_EVIDENCE_NOTES.md)。

### [Efficient Agentic LLM Serving over SSD-based Sparse KV Storage — 2609.36938v1](https://arxiv.org/html/2609.36938v1)

KV demand paging后补Janus分支。§4–5早层预测仅优化物理访问，target selector精确barrier不变；8H200/受限DRAM/低到达率trace支持条件收益，写packing需CPU，排队和读写积压仍在。 最终整合位置：`INFER-KV-CACHE` / [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/INDEPENDENT_ADMISSION_CALIBRATION.md)。

### [ER-JEPA: Experience Replay Improves Joint-Embedding Predictive Learning in Language Models — 2609.36952v1](https://arxiv.org/html/2609.36952v1)

已有覆盖：latent alignment不替代heldout行为、acquisition/retention连续checkpoint、replay配方与双域holdout三段实际存在。§2–5当前模型重算旧raw views；五seed局部控制不能外推任意模型，推理移除路径不等训练免费。 最终已有覆盖位置：`TRAIN-SFT` / [Ch29](../../../../books/part-04-training-system/29-sft.md)。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/ROOT_EVIDENCE_NOTES.md)。

### [Purlin: Separating Orchestration from the Datapath of Collectives — 2609.36954v1](https://arxiv.org/html/2609.36954v1)

一侧通信后补语义/协调/数据面分层。§3–5 ready与consumer ACK分离，兼容layout才composition；确定rank reduction与opt-in switch不是同保证，单节点结果/扩展方案及反输配置保留。 最终整合位置：`TRAIN-DISTRIBUTED-TRAINING` / [Ch36](../../../../books/part-04-training-system/36-distributed-training.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/INDEPENDENT_ADMISSION_CALIBRATION.md)。

### [Cobalt: Leveraging Expert Co-activation for Efficient Distributed MoE Training — 2609.36959v1](https://arxiv.org/html/2609.36959v1)

replica分支补co-activation/capacity联合目标。§3–4保router top-k，EMA是surrogate；global重排暂停/副本梯度同步有成本，traffic不含全部通信，指数节点cover复杂度不能外推大EP节点数。 最终整合位置：`TRAIN-DISTRIBUTED-TRAINING` / [Ch36](../../../../books/part-04-training-system/36-distributed-training.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/INDEPENDENT_ADMISSION_CALIBRATION.md)。

### [Learning from Think-Mode Advantage via On-Policy Distillation — 2609.37044v1](https://arxiv.org/html/2609.37044v1)

Teacher Think Advantage段。§3–4/干预共享bank/rollout控制支持局部路由；TRD是compatibility proxy非真实推理因果，stop-gradient response权重不改token KL，trace生成与滞后不免费。 最终整合位置：`TRAIN-SFT` / [Ch29](../../../../books/part-04-training-system/29-sft.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/INDEPENDENT_EVIDENCE_CHECK.md)。

### [vSkipper: Translating Dynamic Layer Skipping into LLM Serving Gains — 2609.37062v1](https://arxiv.org/html/2609.37062v1)

piecewise graph后补RUN/ProjectOnly行带。§3–4当前cohort maps/graph兼容，至多一次dense→routed promotion；matched长度不等自然停止，always-route可变慢，checkpoint本身质量损失不由engine抹去。 最终整合位置：`INFER-SGLANG` / [Ch51](../../../../books/part-05-inference-system/51-sglang.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/INDEPENDENT_ADMISSION_CALIBRATION.md)。

### [ToolFence: Fine-Grained Authorization for Secure Tool-Using LLM Agents — 2609.37196v1](https://arxiv.org/html/2609.37196v1)

Permission Graph/deterministic authorizer后。§3–4前置blueprint+monitor再核当前绑定，tracing启发式/judge非安全oracle；合法候选内恶意选择仍可通过，保留utility损失/误拒与人工升级。 最终整合位置：`PLATFORM-SECURITY` / [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/INDEPENDENT_COMPLEMENT_REVIEW.md)。

### [Compiling Learning Problems into Adaptation Programs for Language Models — 2609.37371v1](https://arxiv.org/html/2609.37371v1)

Episode Geometry段。§4/AppendixG.1早中晚指depth区域rank16，full-stack指全层rank4 LoRA，非训练阶段/full-rank；训练selector与未知任务失配不免费，保固定LoRA分支。 最终整合位置：`TRAIN-LORA` / [Ch30](../../../../books/part-04-training-system/30-lora.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/INDEPENDENT_EVIDENCE_CHECK.md)。

### [Your Benchmark Is Not Saturated: Reviving Multiple-Choice Evaluation with Answer Pooling — 2609.37494v1](https://arxiv.org/html/2609.37494v1)

MCQ接口后补coupled diagnostic。§3–5要求每题唯一有效且各题gold不共用pool option；同大小无关池控制部分混杂但长context仍在，joint chance不是原k^-N，不将新排行冒充原benchmark真值。 最终整合位置：`PLATFORM-EVALUATION-SYSTEM` / [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/ROOT_EVIDENCE_NOTES.md)。

### [DScale: Scaling Block-Diffusion Speculative Decoding with Adaptive Verification — 2609.37532v1](https://arxiv.org/html/2609.37532v1)

Verify Length后补固定图ragged metadata。§III–IV token/position/KV/acceptance同边界，predictor需训练、target verifier仍authority；对照backend不同，预算保留与重分配混合，不声称本轮认证全部分布证明。 最终整合位置：`INFER-SPECULATIVE-DECODING` / [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/INDEPENDENT_ADMISSION_CALIBRATION.md)。

### [E-MoE: Enhanced Mixture-of-Experts for Non-Factorized Diffusion Language Models — 2609.37533v1](https://arxiv.org/html/2609.37533v1)

非factorized reverse分支。方法/对照只支持该route mixture条件，不把借用MoE称新通用expert runtime；不认证所有渐近定理或宣称diffusion替代AR，保fallback和路由成本。 最终整合位置：`MULTIMODAL-GENERATIVE-PARADIGMS` / [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/INDEPENDENT_EVIDENCE_CHECK.md)。

### [Correct, Don't Delete: Mitigating Emergent Misalignment with Corrective Supervision — 2609.37624v1](https://arxiv.org/html/2609.37624v1)

删除→纠正监督段。§3–5 paired raw/delete/rewrite/paraphrase/clean canary，nested poison/LoRA三seed；EM以coherent输出为分母，对照不全显著，不将inconclusive当等效或声称纠正普遍更安全。 最终整合位置：`TRAIN-DATA` / [Ch27](../../../../books/part-04-training-system/27-data.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/ROOT_EVIDENCE_NOTES.md)。

### [SPLASH: Switching Parallel Layouts of Attention with Seamless Handoff for LLM Serving — 2609.37626v1](https://arxiv.org/html/2609.37626v1)

batch phase switch后补manifest差集及hysteresis。§3–5跨rank boundary/下一层迁移覆盖；DOP非总优，切换比例分母是特定prefill而非decode，目标内存不可行就拒绝切换。 最终整合位置：`INFER-SCHEDULING` / [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/INDEPENDENT_ADMISSION_CALIBRATION.md)。

### [Honeycomb: Constant-Size Scene Memory Representation for Video World Models — 2609.37690v1](https://arxiv.org/html/2609.37690v1)

persistent world state固定planes段。§3–4只更新最新chunk，feature storage不是系统总内存；pose/depth误差和空间时间分辨率下降保留，revisit指标不证明物理世界状态。 最终整合位置：`MULTIMODAL-WORLD-MODELS` / [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/INDEPENDENT_COMPLEMENT_REVIEW.md)。

### [Delta-Matching: Closing the Final Gap of Native 8-bit Training for LLMs — 2609.37852v1](https://arxiv.org/html/2609.37852v1)

attention backward不变量段。§3–4/Eq2/4需归一P/相同V等条件；恢复的是再量化前FP32不变量，不消除全部FP8误差/保证optimizer收敛，kernel时间不等全训练。 最终整合位置：`TRAIN-PRETRAINING` / [Ch28](../../../../books/part-04-training-system/28-pretraining.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/INDEPENDENT_COMPLEMENT_REVIEW.md)。

### [Retrieval Capacity of Self-Attention Under Competition — 2609.37879v1](https://arxiv.org/html/2609.37879v1)

路由权重不等独立知识贡献段。§2–4保原weights比较相对NLL，删除与renorm有不同误差；先dense后筛不证明加速，有限上下文capacity不是存储事实数。 最终整合位置：`MODEL-SELF-ATTENTION` / [Ch14](../../../../books/part-02-model/14-self-attention.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/ROOT_EVIDENCE_NOTES.md)。

### [It's All Training: A Fully Synthetic Single-Stage Recipe for LLMs — 2609.37891v1](https://arxiv.org/html/2609.37891v1)

仅报告：2025-11-10/2026-04-29作者正文已公开主机制。本期§4.2/5.1新增同架构tokenizer预算对照，保数据形状/知识覆盖/总成本分账；不足以改现有数据/训练结论，不新增项目简介。 最终仅报告位置：`TRAIN-PRETRAINING` / [Ch28](../../../../books/part-04-training-system/28-pretraining.md)。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/INDEPENDENT_EVIDENCE_CHECK.md)。

### [Scaling Zero-Order Pretraining through Model Sharding — 2609.37899v1](https://arxiv.org/html/2609.37899v1)

零阶更新后补separability分支。§3–9/Eq3–4理论限固定C3可分loss等假设，byte-LSTM matched controls支持局部；shared decoder含exact delta-rule，未验证大型Transformer，不称全模型纯ZO。 最终整合位置：`TRAIN-PRETRAINING` / [Ch28](../../../../books/part-04-training-system/28-pretraining.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/INDEPENDENT_COMPLEMENT_REVIEW.md)。

### [Learning What to Remember: Long-horizon Counterfactual Memory Optimization — 2609.37930v1](https://arxiv.org/html/2609.37930v1)

Memory Rewrite总效用/新增贡献段。方法中potential/control-variate关系限定估计；未来查询采样、重复评估成本与proxy泄漏仍需控制，不把后续总reward直接归当前更新。 最终整合位置：`AGENT-MEMORY` / [Ch77](../../../../books/part-07-agent/77-memory.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/INDEPENDENT_EVIDENCE_CHECK.md)。

### [How Local Mixing Encodes Relative Position in Global NoPE Attention — 2609.38109v1](https://arxiv.org/html/2609.38109v1)

开篇绝对句及mask/implicit位置段。§III–VI/A的lag moment依赖投影alignment，零均值独立Q/K不自动产生期望recency；有限120M/350M实验不保证无限长，保RoPE/ALiBi可控性。 最终整合位置：`MODEL-POSITION-ENCODING` / [Ch13](../../../../books/part-02-model/13-position-encoding.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/ROOT_EVIDENCE_NOTES.md)。

### [WUSH-KV: KV Cache Quantization with Data-Adaptive Transforms — 2609.38121v1](https://arxiv.org/html/2609.38121v1)

transform/bit-allocation后。§4–5/AppD QuEST条件证明不直接覆盖实际affine quantizer，local L2不预测decode质量，长context可退步；无生产吞吐/SLO不写2-bit无损加速。 最终整合位置：`INFER-KV-CACHE` / [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/INDEPENDENT_COMPLEMENT_REVIEW.md)。

### [HelixWorld: A Real-time Interactive Audio-Visual World Model — 2609.38123v1](https://arxiv.org/html/2609.38123v1)

可控camera model后补联合视听与student-state蒸馏。§2–5/D.7空间声cue非完整声学物理，RTF非first-response/concurrency SLO；未全项胜teacher，不称普遍drift-free。 最终整合位置：`MULTIMODAL-WORLD-MODELS` / [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/INDEPENDENT_COMPLEMENT_REVIEW.md)。

### [AdviSD: Learning to Advise Frontier LLMs via Targeted Multi-Turn Self-Distillation — 2609.38142v1](https://arxiv.org/html/2609.38142v1)

Advice预测敏感性段。§4–7/E只在reflection gate后加self-distillation，原GRPO advantage保留；matched-count控制不等同batch因果干预，changing-teacher收敛未证，跨executor可弱于专训。 最终整合位置：`TRAIN-GRPO` / [Ch33](../../../../books/part-04-training-system/33-grpo.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/INDEPENDENT_COMPLEMENT_REVIEW.md)。

### [Rho: A Foundation for Efficiently Adaptable VLA Models — 2609.38164v1](https://arxiv.org/html/2609.38164v1)

多源对齐后midtraining/latent repair段。§6–7冻结backbone/generator只学latent initialization，已知难配置少纠正不证明任意机器人OOD；FlowDAgger为复用非首创，支持域限制保留。 最终整合位置：`MULTIMODAL-EMBODIED-VLA` / [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/INDEPENDENT_COMPLEMENT_REVIEW.md)。

### [STEPQuant: When and Where Errors Matter in Delta-Rule Recurrent State Quantization — 2609.38169v1](https://arxiv.org/html/2609.38169v1)

减少Bytes/recurrent state段。§2–5/F/H仅相同inputs/gates下误差递推，本步浮点readout先于packed writeback；codes/scales/pivots共同ready，4bit退化与双缓冲代价保留，update速度非tokens/s。 最终整合位置：`INFER-GPU-MEMORY` / [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md)。实际正文已有对应source-family，位于主Review notes之前；旧方案/失效条件未被替换。 [必要原文位置、评价条件与反证](../_sources/daily-20260930/ROOT_EVIDENCE_NOTES.md)。

### [KV-Lingo: Learning KV-Cache Translators with Distillation — 2609.32610v1](https://arxiv.org/html/2609.32610v1)

官方 `CL/New`。§2–4/§4.4、§4.7–4.8：用每目标层的线性翻译器拟合**同一目标模型**读取 native/translated cache 后的预测，非逐元素 KV 复制。Qwen↔Mistral 的异 tokenizer 实验另需位置对齐；CoQA 十轮中，各自保存 native/translated 混合前缀能维持，而朴素反复翻译会退化。M3 Ultra 的短 prompt 与 H100 的 32K 是不同受测条件，不能拼一个 serving 加速比；翻译器训练、存储、跨端搬运及对照重 prefill 共计。Ch45“跨模型 KV reuse 更严格”及后续近似暖启/身份和重 prefill 回退已承载采用命题；本轮的模型对与时延只保日报。

### [Hesitation-Aware On-Policy Distillation for Diffusion Language Models — 2609.33301v1](https://arxiv.org/html/2609.33301v1)

官方 `CL/New`。§2–6/Appendix B：低置信、未被 commit 的位置也已经预测；既有只蒸馏已写位置的路径之外，HOPD 把同次 forward 产生的全部 masked 位置纳入，再按完成轨迹是否推翻早期候选、块内保留率调整权重。SDAR-1.7B/4B 与固定 TraDo-8B 对照中，题项会反向，block/position 加权在 dynamic 平均收益较小；hindsight 是同一学生轨迹的 proxy，不是 teacher gold。未新增 forward 不等 loss、保存 logits 或训练墙钟零成本；局部 commit 步数不是线上 SLO。

### [Dense Is Not Enough: Hierarchical Supervision Allocation for Long-Horizon On-Policy Distillation — 2609.33409v1](https://arxiv.org/html/2609.33409v1)

官方 `CL/New`。§3–5：先按学生能力调整可见 horizon，再从同一已恢复环境状态由**同一冻结学生**分别走有提示和无提示分支，只有估计的后续效用支持时才聚焦到该 turn 内更有把握的分歧 token；提示由 teacher 提供但 teacher 不接管执行。Qwen 系列在 ALFWorld/WebShop/ScienceWorld 对照支持区域性收益；两分支、恢复环境、teacher 调用及后续蒸馏全部付费。局部估计正向不证明给定任意环境的因果长期收益或学生可内化；保持原稠密 OPD 的预算／失败权衡。

### [Tsubame: Tree Replay for Diffusion-Based Speculative Decoding — 2609.33652v1](https://arxiv.org/html/2609.33652v1)

官方 `CL/New`。§2.4、§3/Proposition 1、§4：先用 draft 路径分数定形，第二次对已冻结树填充抽样 token。给定当前 history 和树形，必须使用对**任何该固定拓扑**都保持目标分布的抽样/验证；不能按重放 token 再改形，也不授跨 verifier 或 bitwise 保证。RTX PRO 6000 的 B=16 受测建议和数学/代码/对话组合有优势，但链式强 verifier 可超过确定性树，新增 replay、KV 和调度费用须计；更多接受 token 不是所有并发的吞吐证明。

### [Positions Are Not Facts: The Mismatch Between KV Caches and Memory — 2609.33759v1](https://arxiv.org/html/2609.33759v1)

官方 `CL/New`。§2–6/§8：同一缓存做旧记录屏蔽、重建后续状态或搬移已有状态，不是等价操作；题项以单位、停止与完整答案计，当前值 margin 提高却可少答；控制后续位置复建比原状态搬移更伤部分历史题。合成／natural 被测人口及替代解释仍在，14 组同模型 natural detector→generator 对照中按检测器选 mask 未胜同率随机 mask；逐题选择性可见性另付索引、状态保存与重算费。不把激活或更高预测 margin 当作记录真值或任意删除证明。

### [MAS-OPD: On-Policy Distillation for Multi-agent Systems — 2609.34234v1](https://arxiv.org/html/2609.34234v1)

官方 `CL/New`。§3.2–3.4 / §4 / Appendix A：同一行为分别按目标/非目标角色提示得到教师差分，和针对协作冲突的 teacher-only 归因分别监督；归因不是部署接口的可读事实，也不必精确揭示真实责任。CodeContests/Polaris 训练、代码数学六基准、主要实验固定同一家族和一个教师规模，角色判断与后续一致性可分；额外条件 teacher 调用和 rollout 都付费，不能泛化为任意协议或无需团队评价。

### [Unbiased Top-k Estimation for On-Policy Distillation — 2609.34447v1](https://arxiv.org/html/2609.34447v1)

官方 `CL/New`。精确 v1 §3.1/§4.1/Eq.15–16/App.A/§5：头部原概率计权，尾部仅在完整当前学生分布抽中尾 token 时补 `stopgrad(log(p_s/p_t)) × ∇log p_s`。固定已访问 prefix 上取期望恢复逐位置梯度，不针对截断行为或全轨迹占用率求导，亦无确定低方差。§5 默认 1.7B/4B 学生、Qwen3-8B 教师、8×H200、训练 T=1/top-p=1；主比较是 sampled/Top-k，未实跑全词表主对照。新增两段紧接 Ch29 的 Top-k 截断残项说明，独立实际写后复核通过；保全词表基线和工程成本。

### [Understanding On-Policy Distillation: A Mechanistic Interpretability Perspective via Sparse Crosscoders — 2609.35210v1](https://arxiv.org/html/2609.35210v1)

官方 `CL/New`。§2–4/App.B–D：普通共同编码难把激活变化归给某个 checkpoint；swap readout 用共享字典读出单 checkpoint 的激活，另用真实重加权与打乱特征比较行为。三套 OPD 设置中 SFT warm-up 既提前做同向改变，也保留格式／记号上的额外变化；有限字典、层、语料与特征选择能漏掉其他变化。特征干预是局部支持，不证明 OPD 不会注入知识或任何未来模型都只调旧特征；训练字典、对齐和独立行为回归仍付费。

### [When Keywords Drop but Classifiers Hold: Soft Refusals under KV Cache Compression — 2609.31678v1](https://arxiv.org/html/2609.31678v1)

官方 `LG/New`。安全信号故深化到 Experimental Setup/Results/Discussion/Limitations：共享 prefill 的配对 full retention/eviction、同一回复由词面、分类器、辅助 judge 评，再对分歧做有限人工标注。Qwen2.5-3B 的主长 filler 样本中词面显著跌而分类器高位，与正向任务小样本稳定可以同时成立；短 filler 或成对 SnapKV 时效应收缩，其他模型也不同。分歧人审分母不是全流量，分类器也不是真值；有限拒答监测不能证明部署无害或压缩天然保持安全。不记录复现配置，仅保测试量尺防御原则。

### [HERO-MoE: Historical Expert Routing with Scale-Preserving Fusion — 2609.32581v1](https://arxiv.org/html/2609.32581v1)

官方 `CL/New`。§3–4/App.D：保持当前 token router 与既有 top-k dispatch，将上游层 detach 后的 dense routing 分布作额外输入并匹配尺度；不是让上层专家选择成为下层事实，配置还要定义哪些 layers 可见历史。主实验约 8B/0.5B active、100B token 从头训练，固定相近骨干比较局部 loss 与运行费；跨层内存/记录通信及 dispatcher 热点另验，只以受测训练曲线支持该条件分支，不替代当前路由或授一般节省。

### [Faster Block-Diffusion Serving with Distribution-Free Risk Guarantees — 2609.33887v1](https://arxiv.org/html/2609.33887v1)

官方 `CL/New`。§4–5/App.A：同 prompt 配对 `reference 对且候选错`，分母全部请求，候选修复不抵扣；有限预设网格用单侧二项检验与 Holm 同时放行后按实测成本选择。单配置请求损失须满足独立同分布与固定 evaluator/服务随机规则；允许跨配置相关，不授自适应新增配置、分布外 SLO 或后验概率。数学/代码可容忍速度档不同，speculation/量化只是受测扩展。Ch66 原逐题得失段后实写两段并经独立复核。

### [Does Execution Require Target KV Fidelity? A Mixed-Fidelity KV Runtime for LLM Serving — 2609.33536v1](https://arxiv.org/html/2609.33536v1)

官方 `LG/New`。§3–4/App.B：BASE 不是仍占原物理块的逻辑标签，pair 低位舍弃并在 GPU 写提交后回收实际块；提升先预留，再从 CPU backing 恢复，原 BASE 读取路径不因搬运未完失效。主 A100、FP16 目标/8-bit BASE，受测合成长度、ShareGPT/Mooncake 限定；与 equal host budget 的 exact-offload 对照不授无损，预算足时收益小，all-BASE 或长 exposure 须重查质量。同一表示身份和正确性不能由回收容量、局部 tail TTFT 或多卡结果代签。

### [A Cheap Verifier is Good Enough: LLM Post-training is Robust to Erroneous Rewards — 2609.33467v1](https://arxiv.org/html/2609.33467v1)

官方 `LG/New`。§2–4、§7/App.F/G：匹配 Qwen3 调参/评估，分开训练前 criterion agreement 与训练后独立固定的多 judge 得分，HealthBench/PRBench 的 hard 与 mixed 不混；更符合 golden judge 仍可在实际后训练排名后退。低费策略是回顾选择，均值含个别更大损失，估算只减 grading 不是全训练费用；评估 judge 也非领域现实结果。不给真实医疗、法律或金融建议，不据一项排名互换所有 verifier。

### [The GUI Is Not the State: Diagnosing State Aliasing in GUI World Models — 2609.32679v1](https://arxiv.org/html/2609.32679v1)

官方 `LG/New`。§2–4/App.C：严格配同一可见界面+动作但不同潜在转移状态，缓解不同图像或 action 让准确率虚高；从历史读恢复结构化预测状态，供基本冻结的 world model 消费。Android 应用/四类状态/AndroidWorld 有限对照不授可观察历史总能恢复隐藏状态；标签、各专门教师、历史读取和评价成本都要结账，并保留现有 POMDP 解释、未知与真实执行核验。

### [What Must a World Model Distinguish for Planning? — 2609.33030v1](https://arxiv.org/html/2609.33030v1)

官方 `LG/New`。§3–6/App.A：区分物理机制、响应与决策充分性；同一终选时一比特可用，不能反推 CEM 搜索的候选发现所需信息也足够。物理模拟与 PushCube 中让 query 引导候选、同一 action predictor 保持可重用，相比联合生成在已见目标有取舍；未见目标优势弱化。保 query/candidate set/预算与精确响应的假设，预测重用不是真实转移保证。

### [The Low-Rank Structure of VLA Reinforcement Learning — 2609.34599v1](https://arxiv.org/html/2609.34599v1)

官方 `LG/New`。§3–5/App.A–B：把同一策略的 timestep 模块和其他参数分组换回，受测 π0.5/GR00T 与 LIBERO 等观察到局部低秩差额；离散步 BC 也能诱导相近低秩，不能称 RL 独有或由 rank 推实际迁移。Shift probe/steering 仅所测任务和去噪步，额外诊断及 rollout、不变基线和实机回归都需保留；有限 AUROC 不作闭环可控证据。

### [Natural State-Prediction Accuracy Can Hide Weak Controlled Responsiveness in VLA Readouts — 2609.34684v1](https://arxiv.org/html/2609.34684v1)

官方 `RO/New`。§3–5/App.A：真实物理变量从自然共变中剥离，交叉目标坐标与机器人上下文、冻结表示/readout，分别看 MAE、目标响应、背景稳定。固定 128 个新初始化的 failure predictor 只是已训练 policy 上的关联；更低 MAE 可伴更低成功，另有自由对象反侧与模拟分布外限制。是测量的辅助维度，不授内部状态因果解释或真实机器人安全。

### [When Does Selection Replace Extraction? A Pre-Registered Test of Agent Memory with a Typed Decision Model — 2609.34227v1](https://arxiv.org/html/2609.34227v1)

官方 `AI/New`。§3–6/Limitations/App.B：主预注册检验限 LoCoMo 5 个会话 778 个问题，约 265 vs 251 token、原先声明非劣界，人工只覆盖抽出的 141 个有分歧问题；预算放宽后优势可反转，rerank 常降低合适拒答。LongMemEval 未跑对应 extraction 基线，不外推长历史；写入省费不含检索、reader、独立质检和拒答损失，选中原话不能代签证据真实性。

### [ControlScope: Workflow Revision and Reliability in LLM Agents — 2609.34313v1](https://arxiv.org/html/2609.34313v1)

官方 `AI/New`。§3–7/App.A：KEEP/ARG/FULL 从同一公开执行状态取证，共享普通规划与任务规则，比较可编辑参数或重写未完成流程；冻结重放区分可用修复、Agent 实选和后续打断，不给额外动作权限。快/慢 reviewer、环境与预算可反转；AppWorld 总体小差和少数已成功可继续候选被重写同时存在。重放来自有限相关前缀，不能证明普遍成功或需要每步重写；审阅调用/输出和完成的机会成本都计入。

### [When to Evict, Not What to Keep: Draft-Guided Eviction for Training-Free KV-Cache Compression — 2609.33334v1](https://arxiv.org/html/2609.33334v1)

官方 `LG/New`。§4–7/App.D/G/I：FullKV 多留到初始回答 token，再在同预算淘汰；纯 timing DGE-W 不借更优 scorer，也复现大量收益，说明不能仅优化恢复 attention mass。LongBench、多骨干、多预算受测范围内仍有一个骨干例外，额外保留完整峰值、短 decode 等待和工程集成成本不消失；不从主文平均得分推出任意 checkpoint、部署安全或普遍准确。

### [KVCMAS: Efficient KV cache Correction for Shared Context in Multi-Agent Systems — 2609.34060v1](https://arxiv.org/html/2609.34060v1)

官方 `LG/New`。§3–4/App.A–C：共享文本在不同角色 prefix 后产生不同 state；首 Agent 精确建 cache 并作接力锚，后续以在线低秩校正传递，不新增工作流外 reference prefill。作者的 Llama/Qwen/LLaVA 配置中，稀疏重算比例、上下文与 QPS 不一（部分基线 OOM），不得称所有模型 exact 或和 KVLingo 同一跨权重路径；anchors、低秩更新、误差传播和回退全费。

### [PulseInfer: I/O-Centric Sparse KV Cache Offloading for Efficient Long-Context LLM Decoding — 2609.34555v1](https://arxiv.org/html/2609.34555v1)

官方 `LG/New`。§3–5：GPU 容量缓解后，逐层召回量变动和 headwise 碎片成为 CPU/GPU 传输瓶颈；可中断层调度、I/O 动态准入和共享选块/聚合搬运改变约束。SGLang 作者对照随 16/32/64K 与批分布而变，短上下文已有 offload 基线可慢于不 offload；LongBench 近似质量非 exact，长带宽测量不授普遍 TPOT 或 fleet SLO，拷贝/索引与调度全计。

### [In-Flight KV Cache with Clean Anchors for Faster Autoregressive Video Diffusion — 2609.32540v1](https://arxiv.org/html/2609.32540v1)

官方 `CV/New`。§3–4/App.A–C：将同去噪 stage 已产生的在途 KV 交给后续 chunk，避免 cache-only forward 并可做跨 GPU phase pipeline；噪声历史会漂移，用疏 clean anchor 约束长程，不能直接拼 planner anchor 当最终视频（周期 seam 反侧）。作者在 1.3B/14B、480p/720p、至多 4 GPU，按各法最快设置比较长视频，设备路径和成本不等同；补 anchor、重渲染和通信都计费，清洁锚不是物理一致或实时承诺。

### [Retrieval Observability Bounds on Provenance Detection for Agent Memory Poisoning — 2606.30566v3](https://arxiv.org/html/2606.30566v3)

官方 `LG/Replacement`。原 [06-30 v1](../../06/30/README.md) 的日期、评分和有用依据不迁移。v3 Abstract/Version note、§3、§6/App.J–L：可观察的检索日志只提供覆盖与溯源线索，不是恶意谓词。作者 13 模型、N=4,160 的良性测试中假阳性 24.7%–57.6%，给定 1% 假设事例占比时 PPV 上界 3.85%；这不是生产率。未观测到违反不代表注册阈值成立，版本明撤独立部署建议、相关转移结果和阈值断言；保留新反证、不将整稿视为正式撤回。Ch77 的 source-bound admission、可见性、独立可核身份与恢复仍成立，日志不能代签真值或批准权限，不引入攻击细节。

### [GLM-5.3 and the spread of advanced cyber capabilities](https://www.anthropic.com/research/glm-5-3-and-the-spread-of-advanced-cyber-capabilities)

原页三节的防御结论：受限基准测得的能力和一个产品可用接口/权重、访问约束、监测分别是两项证据；只有默认拒绝观测不构成可迁移安全边界，不能抵扣独立隔离、最小权限和分阶段发布。作者采用隔离评价与若干专家辅助观察；模型人口、接口可见性、预算和动作权限不同，不能用结果互换部署等级，不是公网上的真实风险率。仅记录安全措施的审阅和约束，不记录操作实例；Ch72 现行独立 effect/policy 边界不需要为单次评估重写。

### [Qwen Code v0.24.7](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.7)

[发布原件](https://api.github.com/repos/QwenLM/qwen-code/releases/tags/v0.24.7) 与 [#12968](https://github.com/QwenLM/qwen-code/pull/12968) 对照：V15 migration 不再一次读全部 session 身份，以 `(tenant_id, session_id)` 进行有限分页，不改变回填结果，已经迁移的库不重跑；直接安全边界是较大库可能无法启动的旧反例。补的同一非零 cursor、两条 stream 和 gap→重载的测试不可改称新协议或所有恢复已验证。[#12881](https://github.com/QwenLM/qwen-code/pull/12881) durable close 区分接单与 journal writer seal/排水，独立 PR 更早见；作为稳定版本的采用范围保留，workspace-bound 未默认开放。旧 nightly 的 #12730/32/46/76 原机制沿 [09-28](../28/README.md) 去重；不跑 release matrix 或重新审普通修复。

## 5. 缺口与下一步

补查日级独立终审通过，普通待办为零。本窗终态保留项不用于正面证据、Books 或无遗漏断言。下表是定点重开条件；材料到达只核受影响项，不扩至整月。

| 身份/入口 | 缺少材料、必要性与当前边界 | 可接受替代与定点重开 |
| --- | --- | --- |
| G3 [Google Research publications](https://research.google/pubs/) | 可定位本窗first-public的新事件列表；排序year/to-appear不提供公开时钟 | 官方dated research feed、单篇精确body发布时间/作者原始链接；只筛已定位的本窗主线项 |
| G4 [Meta Research](https://ai.meta.com/research/) | Research可读目录及本窗日期；空响应不能证明零项 | 官方research export/feed或本窗原文列表；只恢复该入口/窗口 |
| G6 [Hunyuan Research全部](https://hunyuan.tencent.com/research) | 可读“全部”列表及本窗条目；GitHub替代不等于目录闭合 | 页面导出/官方列表数据或本窗具体原文链接；只核本窗身份/日期/贡献 |
| G7 [MiMo Blogs](https://mimo.xiaomi.com/) | 15个无日期按钮对应原文身份与发布时间 | 官方Blog列表导出或具体原文及带时区发布时间；不重审窗前Papers |
| G8 [Environment Steering 2609.35807v1](https://arxiv.org/abs/2609.35807v1) | 早期NOVAS展示线索未能证明全文首公开；不能断言旧事件也不能采用本日 | 作者原始全文/精确OpenReview ID及首次公开记录；仅恢复该family日期再决定准入，不能用摘要/展示日替代正文日期 |

已恢复 G1/G2/G5：GPT-6.1 Sol [官方 RSS](https://openai.com/news/rss.xml)原件 09-29 17:00Z → 09-30 01:00 北京时间；它属于 **10-01 Daily 的 09-30 补窗定位线索**，不在本窗重列，也不移动旧档。GLM-5.3 评价已按官方公开日期加入本次补充表；Qwen 两个有日期的官方目录已恢复，release 单独对证。

原有其他窗外恢复线索不属于本窗：MoK [作者全文08/04](https://cursor.com/blog/mixture-of-kittens)已有同机制/结果；Alignment Forecasting [四作者09/25正文](https://www.lesswrong.com/posts/f7r9QCmjoYFG9ReyF/alignment-forecasting-predicting-misalignment-from-training)早于本窗（未披露时区，不补造精确owner时刻）；Google Diffusion Controller链接[2603.06981v1](https://arxiv.org/abs/2603.06981v1)为旧正文；SeedRealtime作者正文08/05已恢复。都未重新计本日分数或改其他Daily。prompt-perturbation Springer正文first-online2025/06/24，不能把会议/后收录当本期新研究。

## 6. 复核

复核者：独立复核（非作者）
结论：通过

独立对照 23 个 arXiv New 与 1 个 Replacement 的实际公告、两项具名发布、代表性准入和反例。TT-OPD 的固定 prefix 无偏与整轨迹、总算力不同；Redline 的配对负向翻转、校准前冻结网格和误放概率，保留为两个唯一 Books 增量，实际写后及前后衔接已复核。v3 撤回的是旧检测建议，不全盘否定同架构可见性观察；不收攻击细节。未把外部缺口作零命中，Sol 不移日，原42项与窗口保留。以下原滚动窗结果单独保存，不代替本次签署。

原窗复核者：`sep30_independent`、`sep30_evidence_check`、`sep30_complement_review`（相对Daily作者root）；Books写入者和复核者分离，root对三代理写的27项作非作者实际写后验收，root写的10项由代理分工实际验收。
原窗结论：通过。

原报告最终非作者核查已完成；当时的八项外部保留不签 Coverage/Evidence 通过。

已执行：全部42候选的日期/具体准入与限定证据分批非作者审阅，37项实际Books写后及前后衔接分别非作者复核；5项标准候选对照具体正文或新证据。否定侧按来源/理由定点抽检MoK、Alignment、Environment、范围外invoice OCR、generic WQG-ADMM/Byzantine以及ER-JEPA误关闭，后者恢复matched-budget反证并重开；未声称全部宽列表逐摘要排除审核。纠正了NoPE绝对句、compiler层区域/LoRA rank身份、ProVer插入后旧指代、AnswerPool不同题gold唯一前提、Schur题数，以及NFE/算子速度对端到端收益的外推。

独立记录：[准入/基础设施及root三项](../_sources/daily-20260930/INDEPENDENT_ADMISSION_CALIBRATION.md)、[证据与root两项](../_sources/daily-20260930/INDEPENDENT_EVIDENCE_CHECK.md)、[主题补检/root其他项](../_sources/daily-20260930/INDEPENDENT_COMPLEMENT_REVIEW.md)、[root对27项非作者写后与根证据](../_sources/daily-20260930/ROOT_EVIDENCE_NOTES.md)。

原窗机械验收信息保存在[原档](../_sources/daily-20260930/baseline-before-supplement-20261122.md#6-复核)。本轮限上述补查与两处已授权书稿变更，没有运行 Weekly、Live 或其他日期；未 stage、commit、push。
