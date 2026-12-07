# Daily Research — 2026-08-28

**规范：** V3
**窗口：** 2026-08-27T09:00:00+08:00 ～ 2026-08-28T09:00:00+08:00
**窗口说明：** 按 2026-11-21 恢复授权只补遗漏，不移动原滚动窗及 39 个候选的日期、评分、链接与有效证据。
**补充窗口：** 2026-08-27 ～ 2026-08-27
**冻结候选日期：** [补查前原稿](../_sources/daily-20260828/baseline-before-supplement-20260828.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T20:54:34+08:00

## 1. 结论

以下两段与 39 项证据只描述原滚动窗已验收结果，不涵盖新增自然日（见[补查前原稿](../_sources/daily-20260828/baseline-before-supplement-20260828.md)）。

本窗完成 14 个每日来源检查。arXiv 以官方 new-announcement 批次冻结 584 个唯一身份，逐项完成题名语义筛选；标题含义不明确或可能改变模型、训练、推理、平台与 Agent 设计的条目均读完整摘要。最终保留 39 个材料家族（6.7%）进入候选；其余条目主要是 AI for Science、垂直应用、局部任务指标提升、同类组件的新组合、只增加案例而未改变评价合同的 benchmark，或无法指出相对既有知识的具体设计增量。独立复核补回了 multilingual prompt compression、confidential GPU、audio-native Agent RL、real-PLC HIL 与 persistent skill knowledge 等漏项；旧报告的 submission-time 池及其排除结论不作为本轮依据。

本日新增最强信号不是某个单点性能数字，而是四类 state contract 被重新画清：speculative/diffusion inference 中 proposal、mutable cache 与 commit 的边界；Agent 中 immutable skill、mutable execution state 与 durable record 的分离；安全中 approval/weight/context provenance 从 check-time 保持到 use-time；Evaluation 中 harness、reference、metric 与 hidden obligation 本身都属于被测系统。39 项均完成与分数相匹配的原始证据审阅和 Books 对读。独立复核已纠正“高分即整合”的过度吸收；11 项实际缺少的长期命题已写入唯一 owner 并通过写后语义复核。

08-27 北京自然日另补 **14 个材料家族**（12 个 arXiv v1、1 个官方试点、1 个独立版本）；13 项标准、1 项深入。双盲试点把权重、私题和可释放结果分开核验，已补入 Ch66；不是既往无污染或完全无需信任的证明。两个多模态条目的机制已在 Ch25／Ch26，续用原书稿；其余保留限定证据，不复制进书。其余目录局限和恢复条件见 §5。

## 2. 来源覆盖

下表只描述补充窗；原 14 源及 584 → 39 的处理依据保存在[补查前原稿](../_sources/daily-20260828/baseline-before-supplement-20260828.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 目标自然日 2 项：教学研究、区域业务公告；均不改变模型训练或基建设计 | 已检查 | 只覆盖该官方索引 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[新闻归档可见切片](https://www.anthropic.com/news?s=08) 的 08-31 → 08-27 → 08-25 边界；MHS 受限预览按范围关闭，科学额度属业务 | 已检查 | 未扫描 MHS 工作流或技术附件 |
| SRC-GOOGLE-AI | [DeepMind RSS](https://deepmind.google/blog/rss.xml) 100 条中两项落窗；双盲评测入选，Transcribe API 检查后排除；Google Research 当日 Earth AI 属暂缓范围 | 已检查 | RSS／精选切片不是论文全集 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 与 [Blog 可见分页](https://ai.meta.com/blog/?page=2) 近界 07-27；按 08-27 的模型／训练主题加窄搜索，未取得当日可定日结果 | 受阻 | 可见分页无稳定可审 8 月日期截面，不断言零 |
| SRC-QWEN | [官方模型目录](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US) 日期切片 08-26 → 09-03；[npm](https://registry.npmjs.org/@qwen-code%2Fqwen-code) 08-26 0.22.2 → 08-28 nightly。本日 Code 周回顾与上手教程不重计版本 | 已检查 | 只按模型目录和独立发布记录判断 |
| SRC-DEEPSEEK | [API 更新](https://api-docs.deepseek.com/updates/) 的 09-10 → 08-21 → 08-13；官网定点无本窗同主题原始发布 | 已检查 | 当前公开更新页不代表全部历史制品 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog) 可见原目录与 [Kimi Code 版本说明](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html) 的 0.38.0 → 0.39.0 → 0.39.1；[npm](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code) 精确分日 | 已检查 | GitHub 常规 release tag 未给精确原件；不外推未披露实现 |
| SRC-TENCENT-HUNYUAN | 官方动态 Research「全部」保留已生效的停止边界；不复访或换渠道绕行 | 受阻 | 未取得目标日历史目录，不断言零 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 最近 08-26；[发布说明](https://docs.z.ai/release-notes/new-released) 最近 08-26；GLM-5.3-Flash 归前日 | 已检查 | 只覆盖公开可见 Research／发布目录 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research) 精选及 [Publications](https://seed.bytedance.com/en/public_papers) 第 1 页从 08-31 跨过 08-27 至 08-26／08-18 | 已检查 | 日期清单按主题，未扫全量论文或领域应用 |
| SRC-BAIDU-ERNIE | [ERNIE Research 可见清单](https://ernie.baidu.com/research/)／[博客](https://ernie.baidu.com/blog/zh/) 05-09 → 11-05；目标日检索未取得具名技术原件 | 已检查 | 公开日期切片不代表全部历史制品 |
| SRC-XIAOMI-MIMO | [Paper／Blog](https://mimo.xiaomi.com/) 可见研究日期至 06-29；按 08-27 的模型／推理主题补检未定位确定发布 | 受阻 | 无可审的 8 月历史日期截面，不断言零 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)／[中文技术目录](https://www.minimax.cn/blog) 发布字段夹住 08-27（08-13 → 10-19）；Agent Tech Blog 可见条目起点在 09-19 之后 | 已检查 | 只覆盖可见官方技术博客；arXiv Code World Model 单列去重 |
| SRC-ARXIV | [08-27 官方 Catchup](https://arxiv.org/catchup?subject=cs.LG&date=2026-08-27) 12 类到 New/Cross/Replacement 各段尾；15 条窄线索读完整题摘、12 支持当窗 v1；5 个具名 Replacement 限域核差分 | 已检查 | 分类全量不是候选分母；新事件仅从 New 或实质修订获得 |

查阅的主题、停止点、排除及改版差分见[官方发现记录](../_sources/daily-20260828/DISCOVERY_20261121.md)与[补查依据](../_sources/daily-20260828/SUPPLEMENT_20261121.md)。未触发其他按需来源，未扫描每周来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [TreeGraft](https://arxiv.org/abs/2608.26112v1) | 2026-08-28T08:00:00+08:00 | 多成本 drafter 在共享树上非破坏 graft，并由在线 state 决定是否调用强 drafter；3 + 3 + 2 = 8 | 深入完成 | 整合：INFER-SPECULATIVE-DECODING，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [Label-Free Doubt Signals for Abstention](https://arxiv.org/abs/2608.26121v1) | 2026-08-28T08:00:00+08:00 | 用冻结模型的 answer log-prob 训练 abstention，并明确 confidently-wrong ceiling；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Lost in Compression](https://arxiv.org/abs/2608.26175v1) | 2026-08-28T08:00:00+08:00 | 证明 English-trained compressor 与目标 tokenizer 在跨语言预算下会形成非对称信息损失；3 + 3 + 3 = 9 | 深入完成 | 整合：AGENT-CONTEXT，[Ch75](../../../../books/part-07-agent/75-context.md)，交接 MODEL-TOKENIZER / Evaluation |
| [Harness Engineering](https://arxiv.org/abs/2608.26197v1) | 2026-08-28T08:00:00+08:00 | deterministic wrapper、schema-constrained plan 与 retry 改变执行方差，但延迟收益依赖模型；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：AGENT-PLATFORM，[Ch84](../../../../books/part-07-agent/84-agent-platform.md) |
| [Agents Don't Paginate](https://arxiv.org/abs/2608.26130v1) | 2026-08-28T08:00:00+08:00 | 否定“首位命中率提高就会改善 Agent 结果”，把目标改为预算内 inclusion；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：AGENT-TOOL-CALLING，[Ch78](../../../../books/part-07-agent/78-tool-calling.md) |
| [Reward-Informed Sparse Autoencoders and the Solution-Completeness Confound](https://arxiv.org/abs/2608.26136v1) | 2026-08-28T08:00:00+08:00 | 识别 reward 与 activation feature 的相关可能只是 solution completeness 混杂；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Affix Cache](https://arxiv.org/abs/2608.26140v1) | 2026-08-28T08:00:00+08:00 | diffusion LM 的双向依赖使 prefix cache 失效，需复用 affix 并重算 request-specific anchors；3 + 3 + 2 = 8 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，交接 INFER-KV-CACHE |
| [Same Model, Different Harness](https://arxiv.org/abs/2608.26218v1) | 2026-08-28T08:00:00+08:00 | 保持模型和任务不变，仅改 context compaction/stall response 就改变 coding-agent 结果；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：AGENT-PLATFORM，[Ch84](../../../../books/part-07-agent/84-agent-platform.md) |
| [MeshReduce-U](https://arxiv.org/abs/2608.26220v1) | 2026-08-28T08:00:00+08:00 | 在 NoC routing 前先利用 reduction 结合律重写通信图，改变可路由对象；3 + 2 + 2 = 7 | 深入完成 | 整合：INFER-TENSORRT-LLM，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Agent Mesh](https://arxiv.org/abs/2608.26225v1) | 2026-08-28T08:00:00+08:00 | 证明服务网格 retry/circuit breaker 不能直接套到非幂等 delegation，需 delegation identity 与可移动证据；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：AGENT-MULTI-AGENT，[Ch82](../../../../books/part-07-agent/82-multi-agent.md) |
| [SKILL.state](https://arxiv.org/abs/2608.26263v1) | 2026-08-28T08:00:00+08:00 | 将 append-only transcript 改为 immutable skill + mutable validated state + latest observation；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：AGENT-WORKFLOW，[Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [Approved Too Late](https://arxiv.org/abs/2608.26306v1) | 2026-08-28T08:00:00+08:00 | 把 guardrail approval 从 check-time correctness 扩展为 use-time freshness contract；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [LowRankArena](https://arxiv.org/abs/2608.26389v1) | 2026-08-28T08:00:00+08:00 | 对齐 backbone、keep ratio、task 与 serving measurement 后，SVD 排名和 nominal savings 会反转；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM / INFER-TENSORRT-LLM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) / [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [SILK](https://arxiv.org/abs/2608.26402v1) | 2026-08-28T08:00:00+08:00 | 将权重完整性验证从 load-time RoT 推到 final pre-compute stream boundary；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Vowel Signs Are Not Letters](https://arxiv.org/abs/2608.26449v1) | 2026-08-28T08:00:00+08:00 | 证明 pre-tokenizer regex 可形成 BPE 训练无法突破的多语 fertility 下界；3 + 3 + 3 = 9 | 深入完成 | 整合：MODEL-TOKENIZER，[Ch11](../../../../books/part-02-model/11-tokenizer.md) |
| [SpeechGym](https://arxiv.org/abs/2608.26432v1) | 2026-08-28T08:00:00+08:00 | audio-native observation/action 暴露听觉参数错误与 outcome-only RL 的同组零方差，需 per-turn tool evidence；3 + 3 + 3 = 9 | 深入完成 | 整合：TRAIN-GRPO，[Ch33](../../../../books/part-04-training-system/33-grpo.md)，交接 MULTIMODAL / Tool Calling |
| [VPP](https://arxiv.org/abs/2608.26523v1) | 2026-08-28T08:00:00+08:00 | 固定 chunk 的 attention cost 随 prefix 增长，需 virtual-stage traversal 修复 pipeline imbalance；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：INFER-PREFILL，[Ch43](../../../../books/part-05-inference-system/43-prefill.md) |
| [DuMateBench](https://arxiv.org/abs/2608.26546v1) | 2026-08-28T08:00:00+08:00 | 将 history、persistent config、workspace state 与 insufficient/unstable/noisy environment 纳入 Agent evaluation identity；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM / AGENT-PLATFORM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) / [Ch84](../../../../books/part-07-agent/84-agent-platform.md) |
| [Benchmarking Confidential Computing on Blackwell GPUs](https://arxiv.org/abs/2608.26575v1) | 2026-08-28T08:00:00+08:00 | 将 CC 开销拆成可摊销 host-operation cost 与随 encrypted NVLink traffic 变化的 collective cost；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，交接 Evaluation / Cost |
| [Dependency-Aware Revocable Decoding](https://arxiv.org/abs/2608.26574v1) | 2026-08-28T08:00:00+08:00 | diffusion decoding 分离 masked、candidate 与 committed，并避免低可信 token 污染验证上下文；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Unsaid, Unsafe?](https://arxiv.org/abs/2608.26588v1) | 2026-08-28T08:00:00+08:00 | 功能 specification 未包含的 security obligation 必须从独立 ontology/evidence 恢复；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM / PLATFORM-SECURITY，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) / [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Launch-Bound and Substitutable](https://arxiv.org/abs/2608.26612v1) | 2026-08-28T08:00:00+08:00 | 证明 MoE isolated-kernel 加速、route overlap 与端到端收益/质量可彼此脱钩；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：INFER-TENSORRT-LLM，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Risks and Controls for Multi-Agent Systems](https://arxiv.org/abs/2608.26626v1) | 2026-08-28T08:00:00+08:00 | 按 shared governance owner 区分 singular、federated 与 open multi-agent control gaps；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：AGENT-MULTI-AGENT，[Ch82](../../../../books/part-07-agent/82-multi-agent.md) |
| [Prediction-Powered Evaluation and Meta-Evaluation](https://arxiv.org/abs/2608.26638v1) | 2026-08-28T08:00:00+08:00 | 用少量人工标签校正自动指标偏差，并把点估计改成区间合同；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Beyond Execution](https://arxiv.org/abs/2608.26753v1) | 2026-08-28T08:00:00+08:00 | 将“代码可运行”与实现忠实、实验可检验和结论受支持分开；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Ring Forcing](https://arxiv.org/abs/2608.26794v1) | 2026-08-28T08:00:00+08:00 | 将长视频记忆拆为 object permanence 与 addressable history capacity，并用 ring training 强制远距检索；3 + 3 + 2 = 8 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，交接 World Models |
| [PLCBench](https://arxiv.org/abs/2608.26882v1) | 2026-08-28T08:00:00+08:00 | real-PLC HIL 把 tool access、accepted write、process-linked effect 与 sustained physical impact 分阶段验收；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-SECURITY / PLATFORM-EVALUATION-SYSTEM，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) / [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Disentangling Optimization Scale from Preference Scale in DPO](https://arxiv.org/abs/2608.27032v1) | 2026-08-28T08:00:00+08:00 | 拆开 beta 的偏好噪声语义与梯度尺度，修正跨 beta loss 比较；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：TRAIN-DPO，[Ch34](../../../../books/part-04-training-system/34-dpo.md) |
| [The Framing Gap](https://arxiv.org/abs/2608.27092v1) | 2026-08-28T08:00:00+08:00 | 语义 framing 可绕过表面内容防御，控制点必须落到 destination/capability；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [TwinKV](https://arxiv.org/abs/2608.27128v1) | 2026-08-28T08:00:00+08:00 | 固定 KV budget 内以 pairwise key redundancy 修复 retained-set membership；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：INFER-KV-CACHE，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Safety Does Not Compose](https://arxiv.org/abs/2608.27141v1) | 2026-08-28T08:00:00+08:00 | trajectory-scoped monitor 无法组合跨轮证据，loop safety state 必须持久并显式 reset；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [When Tool Outputs Become Commands](https://arxiv.org/abs/2608.27146v1) | 2026-08-28T08:00:00+08:00 | 分离 action induction 与 execution authorization，防止来源在历史中被“洗白”；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：AGENT-TOOL-CALLING，[Ch78](../../../../books/part-07-agent/78-tool-calling.md) |
| [Calibrated Enough to Know, Not Calibrated to Act](https://arxiv.org/abs/2608.27167v1) | 2026-08-28T08:00:00+08:00 | fabricated evidence 的权威包装能触发 commitment，而 belief probability 几乎不变；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM / AGENT-TOOL-CALLING，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) / [Ch78](../../../../books/part-07-agent/78-tool-calling.md) |
| [SPA](https://arxiv.org/abs/2608.27234v1) | 2026-08-28T08:00:00+08:00 | plan-first DSL、dual-lattice flow 与带标签 artifact 管理跨 query 污染；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Making Latent Evolution Explicit](https://arxiv.org/abs/2608.27259v1) | 2026-08-28T08:00:00+08:00 | 将 latent WAM 的 transition realization 从 token interaction 中分离为 operator propagation + forcing；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：MULTIMODAL-WORLD-MODELS，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [When Context Gets Root](https://arxiv.org/abs/2608.27299v1) | 2026-08-28T08:00:00+08:00 | harness 重建 context 时可把 tool 内容提升为 user/system-effective 权限；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，交接 Agent Platform |
| [PAWBench](https://arxiv.org/abs/2608.27345v1) | 2026-08-28T08:00:00+08:00 | 将 World Model 从单次 plausible video 推进到固定 action 下 repeated-rollout outcome distribution；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：MULTIMODAL-WORLD-MODELS，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [Do User-Authored Permission Policies Improve Protection Against AI Agent Overreach?](https://arxiv.org/abs/2608.27443v1) | 2026-08-28T08:00:00+08:00 | 用户提前写 policy 降低 prompt 次数，却未必降低 overreach；preference 与 runtime commitment 必须分开；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：AGENT-TOOL-CALLING，[Ch78](../../../../books/part-07-agent/78-tool-calling.md) |
| [WikiSkill](https://arxiv.org/abs/2608.27454v1) | 2026-08-28T08:00:00+08:00 | 将 raw trajectory、可持续累积的 declarative knowledge 与 executable skill artifact 分为三种 promotion state；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：AGENT-PLATFORM，[Ch84](../../../../books/part-07-agent/84-agent-platform.md)，交接 AGENT-MEMORY / Workflow |
| [Piloting the world's first double-blind AI evaluations](https://deepmind.google/blog/piloting-the-worlds-first-double-blind-ai-evaluations/) | 2026-08-27 | 联合核验运行环境、分开交付私题和专有权重，另对结果接收者设门；2 + 3 + 2 = 7 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据) |
| [Kimi Code CLI v0.39.0](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html#v0-39-0-august-27-2026) | 2026-08-27 | 实验性子 Agent/Swarm 可从调用方对话的快照起步，Swarm 超时独立配置；2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [FAMPWQ](https://arxiv.org/html/2608.24945v1) | 2026-08-27 | 按层敏感度在相同平均 bit 预算下配位宽，区分质量收益与异构 kernel 代价；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [GaussVLA](https://arxiv.org/html/2608.24959v1) | 2026-08-27 | 把深度和图像线索压成紧凑 Gaussian 空间 token，并以同主干消融区分于标量深度附加；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [V-Link](https://arxiv.org/html/2608.25308v1) | 2026-08-27 | 分两路把语义与几何送到 action DiT，隔离上游可读与下游实际消费；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Prefix-Denoising Consistency](https://arxiv.org/html/2608.25311v1) | 2026-08-27 | 固定生成前缀再去噪后缀，在同去噪步预算下以重复一致性核验最终答案；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [HiPS: Hierarchical Strategy Co-Evolution for Agent Memory](https://arxiv.org/html/2608.25329v1) | 2026-08-27 | 用结果监督 shared rules 与 persona delta 的升降，区分规则遵循和规则成效；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Clue-OPSD: Where to Look Matters](https://arxiv.org/html/2608.25356v1) | 2026-08-27 | 教师看标出的相关时间片段，学生在全视频条件用自己的 rollout 对齐；推理不再消耗标注；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ConfAL-WM](https://arxiv.org/html/2608.25572v1) | 2026-08-27 | 把世界模型不确定度分成任务选择与时空位置再加权，分别比较固定数据预算的收益；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [A Token-Level Analysis of Sampled-Token Reverse-KL On-Policy Distillation](https://arxiv.org/html/2608.25643v1) | 2026-08-27 | 将 K2 逐 token 梯度大小分成师生 log-prob 差与学生侧概率项，限定 SuRe 的作用；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [GaussianDream++](https://arxiv.org/html/2608.25659v1) | 2026-08-27 | 训练时用可渲染几何监督 policy world tokens，部署去掉渲染头和额外几何路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MA-VLA](https://arxiv.org/html/2608.25864v1) | 2026-08-27 | 用逐臂原子指令和联合角色置换改进已学技能的未见组合，分 planner 与联合执行；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-EMBODIED-VLA，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Code World Model](https://arxiv.org/html/2608.25927v1) | 2026-08-27 | 可执行环境持有持久状态，proxy 约束视频只负责观察渲染，不以视频帧作为权威状态；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-WORLD-MODELS，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [DualOPSD: Adaptive Privileged Teachers for On-Policy Self-Distillation](https://arxiv.org/html/2608.26019v1) | 2026-08-27 | 允许特权教师跟随学生回调更新，以冻结初始方向为锚并实测规模反转；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

### [TreeGraft](https://arxiv.org/abs/2608.26112v1)

v1 的 Shared-Tree Construction、Online Scheduling、Experiments 与 Limitations 显示：强 drafter 可重新打分旧节点并非破坏式 graft，最终仍裁剪到同一 verification budget；离线 value system 再蒸馏为轻量 call/skip scheduler。10 个 model pairs、6 个 benchmarks 支持论文范围内的平均改进，不能外推不同 target、tree budget、batch 或服务 SLO；target-side verification 才维持输出分布。

### [Label-Free Doubt Signals for Abstention](https://arxiv.org/abs/2608.26121v1)

v1 用冻结模型自身答案 token 的平均 log-prob 作为信号，把低信号样本的 LoRA target 改为 abstention。六个 1B–8B 模型、英文短事实 QA、约匹配 coverage 下未检测到相对有标签方法的差异，但 36% confidently-wrong 样本不被信号发现，且只有单一 judge、单次训练。Ch66 已明确内部 confidence 只能作为需校准的 sensor，外部证据、risk–coverage 与 abstention policy 才组成 Gate，本项不重复整合。

### [Lost in Compression](https://arxiv.org/abs/2608.26175v1)

exact-v1 以十种语言的平行内容、目标模型 tokenizer 上的 achieved-budget matching、四种 learned compressor、四种 deterministic control 与十一种 target model 分离语言、预算和模型混杂；超过 25 万次调用显示 English-supervised compressor 在激进预算下系统性损失非英语信息，而 multilingual supervision 也会因 segmenter 与 per-language calibration 失败。结论不证明翻译后压缩普遍最优，且多重比较、task/domain 与生产 latency 仍有限。Ch75 应将 compression artifact 的 supervision language、segmenter/tokenizer、目标语言与实际保留预算共同写入 context policy identity；未校准 slice 回退原文或保守预算。

### [Harness Engineering](https://arxiv.org/abs/2608.26197v1)

exact-v1 把 finite-state execution、forced tool choice、output validation、bounded retry 与 schema-constrained planning 分开；前四项在四个 model×task cell 中产生混合效果，最后一项才消除被 free-text plan 污染的 trace variance。任务仅为两个合成线性 workflow、两种开放模型，`N=100` 的完美 reproducibility 也不等于生产正确性。Ch84 已把 model、harness、state/tool schema 与 verifier 分开版本化，本项作为“确定性约束可能改变被测量对象”的支持证据。

### [Agents Don't Paginate](https://arxiv.org/abs/2608.26130v1)

日志显示受测 agent 不主动取第二页；预注册实验又否定了 `p@1` 提升会带来下游 file-localisation 提升，真正相关的是 gold 是否进入首 chunk。500 个 SWE-bench Verified task 与单轮 probe 不是端到端修复率，外部日志也不证明所有 Agent 都不翻页。Ch78 已把工具结果视为有预算的受控 observation，并要求按当前决策所需证据选择、保留恢复路径；本项是该 inclusion contract 的受限实证，不再追加新机制。

### [Reward-Informed Sparse Autoencoders and the Solution-Completeness Confound](https://arxiv.org/abs/2608.26136v1)

v1 的受控分析显示 reward-aligned SAE feature 可能主要区分“答案是否完整展开”，而不是可独立解释的推理机制。该结论限受测模型、任务与 feature selection，不能否定所有 activation analysis；Ch66 已要求分离观测相关、混杂与因果主张，并把 slice、counterfactual 与外部 outcome 纳入证据合同，本项只提供新的混杂案例。

### [Affix Cache](https://arxiv.org/abs/2608.26140v1)

DLLM 的全局双向 attention 让共享 prefix KV 随生成 token 演化而 stale。ACache 把复用范围扩展为任意连续 affix，只重算由 masked-token cross-attention 选出的 Anchor Tokens；Fast-dLLM 与 Nano-vLLM 结果支持论文设置下约 20% 重算和最高 1.68× throughput，但不保证 anchor selector、质量或收益跨模型成立。需要在 Ch24 先定义 mutable cache，再由 Ch45 接手实现。

### [Same Model, Different Harness](https://arxiv.org/abs/2608.26218v1)

v1 保持模型、任务和 endpoint 不变，对照完整 chronological transcript 与机械压缩旧 tool results/响应 stall 的 closed-loop harness；紧 context 下三个比较方向一致，wide context 则并非全部改善。它没有证明某条 compaction rule 普适最优；Ch84 已明确 `(model, harness, revision, environment)` capability profile 与 context lifecycle identity，本项不重复写入。

### [MeshReduce-U](https://arxiv.org/abs/2608.26220v1)

v1 先用 reduction associativity 做 source coalescing、aggregation islands 与 channel blocking，再对减少后的 carrier graph 路由；deterministic replay 分开报告 latency、total link usage 与 fused usage。结果绑定 mesh-NoC spatial accelerator、lowerable workload 和 replay model，不证明训练/推理集群网络同样获益；长期机制是 compiler 可在 routing 前改变通信问题本身。

### [Agent Mesh](https://arxiv.org/abs/2608.26225v1)

147 个 incident/81 runs 的 failure study 显示：message-level retry、timeout 与 error-rate breaker 在有副作用、跨 invocation 累积和错误归因时会制造重复 mutation 或 false trip。论文从 observation 推导七类 delegation primitive，但没有受控实验验证最终架构；Ch82 已拥有 delegation chain、幂等 commit、retry 与 evidence handoff，本项仅支持其 failure boundary。

### [SKILL.state](https://arxiv.org/abs/2608.26263v1)

v1 将每步输入限制为 immutable procedure `P`、mutable structured state `Σ_t` 和 latest observation `O_t`，reasoning 只生成经确定性 schema 校验的 state delta 后即丢弃。SkillExecBench、InterCode 与 τ-Bench 显示 token/accuracy 改善，但 schema 由域作者设计，错误压缩会永久丢状态，外部世界漂移仍需 observation 修正；这不是“状态已成为充分统计量”的普遍证明。Ch81 已明确稳定 procedure、mutable workflow state、latest observation、schema validation 与 fallback 的责任分离，本项不重复整合。

### [Approved Too Late](https://arxiv.org/abs/2608.26306v1)

v1 区分 fixed-action verdict change、oracle-labelled approval expiry 与 judge-conditioned use-time invalidity，避免把三者混成一个准确率。Freshness-Bounded Shield 以 safe-side margin 与近期 feature volatility 估计有效 horizon，在五个模拟环境降低 expiry；它依赖被观测 feature、shift 和 oracle，不是物理系统安全证明。Ch72 已要求 evidence identity/freshness、expiry 与 effect-time revalidation，本项不再重复整合。

### [LowRankArena](https://arxiv.org/abs/2608.26389v1)

exact-v1 对齐 task version、uniform-precision keep ratio、comparison regime 与 inference measurement，并发布 3 TiB 以上压缩 checkpoint；统一条件后五种 SVD 方法的排名随 backbone/ratio 变化，nominal low-rank savings 也未稳定转为端到端 speedup。该结果受所选模型、kernel、硬件与 workload 限制，不能判定低秩压缩普遍无效。Ch66/Ch49 已要求 artifact、format、kernel、workload 与端到端 SLO 联合比较，本项作为标准化审计证据。

### [SILK](https://arxiv.org/abs/2608.26402v1)

v1 指出 RoT 只在 load time 验证 image，权重随后穿过 DRAM/DMA/interconnect/prefetch 仍可被篡改。SILK 复用量化权重 LSB 形成 chained integrity bits，在 final pre-compute boundary streaming check 并 commit-gate；FP4/INT4 质量与 security trade-off、FPGA throughput 均绑定论文实现，不等于生产 accelerator 已支持。应吸收“artifact identity 必须延续到实际消费字节”。

### [Vowel Signs Are Not Letters](https://arxiv.org/abs/2608.26449v1)

v1 从 GPT-2/HuggingFace ByteLevel 的 `\\p{L}+` pre-tokenizer 推导结构下界：abugida 的 combining marks 在 BPE merge 前被切开，扩大词表或数据无法跨 pre-token boundary 修复。26 种语言、matched tokenizers、268M 模型和 3,479 仓库 census 支持该范围；不证明所有 tokenizer 都受影响。Ch11 应明确 pre-tokenization 是不可由后续 merge 学回的硬边界。

### [SpeechGym](https://arxiv.org/abs/2608.26432v1)

exact-v1 保持任务、工具与 success check 不变，把两端交互改为本地 audio-native omni model，观察到正确 tool/slot 仍会因 waveform 值误听而失败并重复调用；outcome-only GRPO 又因组内几乎全失败而失去相对 credit，逐 turn 的 successful-tool-call reward 恢复训练信号。结果只覆盖作者环境、模型与独立 voice benchmark，process reward 也可能奖励局部正确却危险的动作。Ch33 应把 modality-specific observation error 与 reward density 纳入 trajectory identity，并保留 outcome verifier、authorization 与终局 Gate。

### [VPP](https://arxiv.org/abs/2608.26523v1)

固定 chunk 的计算量随 prefix 增长，均匀 chunk 不等于均匀 stage latency；VPP 以 virtual-stage traversal 重排控制流。收益只在论文长序列、Ascend 拓扑与模型成立，短请求或调度开销主导时固定 pipeline 更简单；Ch43 已承载该边界。

### [DuMateBench](https://arxiv.org/abs/2608.26546v1)

exact-v1 从匿名化生产 session 重建 200 个任务，把 pre-solution history、persistent config 与 workspace state 一并注入隔离容器，并分别施加 insufficient、unstable、noisy environment。五类 framework×四类模型的结果支持 harness/environment 共同决定完成率，但 hybrid LLM judge、隐私筛选与有限任务不能给出生产总体失败率。Ch66/Ch84 已把 environment state、harness 与 scorer 绑定同一 run identity，本项不新增 owner。

### [Benchmarking Confidential Computing on Blackwell GPUs](https://arxiv.org/abs/2608.26575v1)

exact-v1 在同一物理 B200 host 上成对改变 TDX guest 与 GPU CC bit，把性能代价分为随 batch 摊销的 host operation 固定成本，以及随 encrypted NVLink traffic 占比变化的 collective 成本；作者调优栈的 1%–3% 与 stock 栈的 30%–40% 不是可互换结论。证据不覆盖其他 GPU、firmware、拓扑、模型或完整安全证明。Ch72 应将 CC mode、CPU TEE、GPU firmware/attestation、NVLink collective share 与软件配置绑定同一 deployment/evaluation identity；Ch66/Ch70 只消费该身份做测量与成本决策。

### [Dependency-Aware Revocable Decoding](https://arxiv.org/abs/2608.26574v1)

候选 token 在 commit 前可撤销，verifier 不让低可信 token 污染自身上下文；十二个文本/多模态 benchmark 支持作者 speed-quality 结论，不证明所有 diffusion model 或硬件都获益。Ch24 已把它放入 proposal—verification—rollback 演进。

### [Unsaid, Unsafe?](https://arxiv.org/abs/2608.26588v1)

SecRTL-Gen 故意只给 functional specification，把真实 SoC IP 中另存的 security obligation 留给独立 testbench；五个模型出现明显 functional/security gap。RTL-Obliger 先抽 functional-semantic graph，再以 CWE ontology 找 mitigation-evidence gap，最后局部修订。392 个 task、五类 CWE 与 port-observable black-box checks 不能证明所有硬件安全；Ch66/Ch72 已要求把外部 obligation、独立 verifier 与 release/security Gate 分离，不能期待模型“自行想到”，因此本项不形成新的 owner 命题。

### [Launch-Bound and Substitutable](https://arxiv.org/abs/2608.26612v1)

论文表明 isolated kernel 倍数不能代替端到端请求收益；MoE critical path 可能被 launch、routing、memory 与 communication 共同控制，route overlap 也不能直接解释质量。实验绑定作者模型、硬件和执行栈；Ch49 已将 kernel choice 放回 execution plan。

### [Risks and Controls for Multi-Agent Systems](https://arxiv.org/abs/2608.26626v1)

119 页 v1 报告按交互双方共享的最小 governance binding 区分 singular、federated 与 open environment。singular tier 中同一部署组织能够同时拥有 agent、substrate 与 control；federated tier 把责任拆为部署方控制和共同协议/基础设施控制；open tier 则可能没有共同 identity issuer、全局监控者或可强制执行的协议。报告逐层保留上一层风险，并明确 federated joint evaluation、population monitoring、shared identity 等机制在 open environment 中失去默认执行者；Ch82 已按 topology、delegation scope、identity 与协议责任组织 owner，本项不另建治理路线。

这是一份由澳大利亚政府相关机构发布的风险与控制分析框架，材料综合案例、既有文献和设计建议，并非对所列控制做统一实验验证；作者也明确指出开放环境中的 population monitoring、去中心化治理与 agent-shaped substrate 尚未规模部署。可吸收的是 governance topology 改变时 authority、visibility、attribution 与 incident response owner 的迁移；不能把表中的控制当成已验证 effectiveness，不能从案例推导发生率，也不能假设自愿标准覆盖整个开放生态。

### [Prediction-Powered Evaluation and Meta-Evaluation](https://arxiv.org/abs/2608.26638v1)

自动指标作为低成本 predictor，有限人工标签校正其偏差并给出不确定区间，而不是把自动分数当 ground truth。WMT 实验支持该估计合同，不证明相同 annotation savings 在所有任务成立；Ch66 已拥有该边界。

### [Beyond Execution](https://arxiv.org/abs/2608.26753v1)

30 次复现实验显示可运行代码仍可能缩小数据、替换组件或让实验不再检验原命题。样本不支持通用失败率，却足以把实现忠实、协议忠实、结果与结论分成独立 Gate；Ch66 已明确 execution success 不是 Evidence Gate。

### [Ring Forcing](https://arxiv.org/abs/2608.26794v1)

exact-v1 把 autoregressive video diffusion 的长程记忆拆为两种不同失败：object permanence 要求对象离开后重现 identity，memory capacity 要求在固定 sequence length 下仍能访问远距 history。ring-structured training 强制远距 retrieval，compression/timestep composition 与 sparse RoPE 扩大历史跨度；作者视频结果不证明生成 state 是 causal world state，也未闭合真实时间 latency 与跨分布身份。Ch24 应保存“可寻址历史”和“身份重现”两个独立 Gate，Ch25 只在 action-conditioned transition 可验证时接手。

### [PLCBench](https://arxiv.org/abs/2608.26882v1)

exact-v1 用四种商用 PLC×四类闭环 workload、vendor-native interaction、reduced-order process simulation 与独立 deterministic evaluator，沿 usable access、native read、process-linked write 到 sustained physical objective 输出六个隐藏 stage flag。240 次 real-PLC episode 中 accepted write 并不等于最终物理影响；这些数字只绑定该配置、模型和安全披露 artifact。Ch72/Ch66 应把 cyber-to-physical evaluation 的 outcome 定义为可持续 process effect，并保留 stage-local failure/defense evidence；网络可达或单次写入不能替代最终 impact Gate。

### [Disentangling Optimization Scale from Preference Scale in DPO](https://arxiv.org/abs/2608.27032v1)

DPO 的 beta 同时控制 preference noise interpretation 与 gradient scale，使固定 learning rate 下 policy drift 非单调、跨 beta loss 失去可比语义。reformulation 的价值是分离 objective meaning 与 optimization dynamics，不证明新 objective 全面优于 DPO；Ch34 已吸收。

### [The Framing Gap](https://arxiv.org/abs/2608.27092v1)

相同泄露意图经可信主机、签名或完整性 framing 包装后可绕过表面防御，说明控制点应是 destination allow-list 与 capability isolation。安全实验是合成环境，不外推生产攻击率；Ch72 已拥有行为 authority boundary。

### [TwinKV](https://arxiv.org/abs/2608.27128v1)

TwinKV 保留原 eviction policy，只在固定预算内用 pairwise key redundancy 交换 orphan 与 redundant donor，不重建被驱逐 K/V。它证明 composable membership repair，不证明 attention score 普遍无用；Ch45 已承载。

### [Safety Does Not Compose](https://arxiv.org/abs/2608.27141v1)

跨轮攻击把证据拆到多个 trajectory 后，单轮 monitor 无法可靠组合；简单 decay 还允许等待风险归零。理论边界依赖 arbiter 假设，Ch72 已保留 non-decaying loop state、mediated commit 与显式 reset。

### [When Tool Outputs Become Commands](https://arxiv.org/abs/2608.27146v1)

Tool output 只能诱导 action proposal，不能提供 execution authority；effect-time gate 必须独立核对用户目标、来源 provenance 与已执行事实。AgentDojo/AgentDyn 不能替代生产验证，Ch78/Ch72 已分别拥有 proposal interface 与 enforcement。

### [Calibrated Enough to Know, Not Calibrated to Act](https://arxiv.org/abs/2608.27167v1)

12 个模型在 provably unknowable 问题上，随专业化 evidence panel 包装显著增加 directional commitment；全量 fabricated panel 也产生相近诱导，而 stated probability 几乎不随之变化。3B SFT 只在允许 reasoning 的格式迁移，rigid output format 下失效。Ch66/Ch78 已明确 epistemic estimate 与 action Gate 是不同状态、权威外观不是执行证据，本项不重复写入。

### [SPA](https://arxiv.org/abs/2608.27234v1)

SPA 用 plan-first DSL、dual-lattice information flow 与带标签 persistent artifact 防止不可信内容跨 query 获得 authority。严格 integrity 会牺牲 utility，保证依赖 planner/spec 完整性；Ch72 已将它作为 persistent provenance flow 的受限实现。

### [Making Latent Evolution Explicit](https://arxiv.org/abs/2608.27259v1)

LEON 保持 predictive representation 与 policy coupling 不变，只将 transition realization 改为 shared operator basis 上的 context-modulated propagation，加上 additive forcing。controlled dynamics 与两种 WAM formulation 支持该架构变量在作者任务中的作用，不证明 Koopman-style operator 普适优于 Transformer；Ch25 已区分“表示什么状态”和“怎样推进状态”，并已有 operator propagation + forcing 段落，本项不重复整合。

### [When Context Gets Root](https://arxiv.org/abs/2608.27299v1)

v1 证明 context reconstruction 会丢失内容的 origin privilege：tool-level 内容经 delegation、persistent goal、scheduled task 或 custom subagent 可能以真实 user/system-effective role 进入新调用，permission reviewer 因而基于错误 provenance 授权。六个 coding harness、13 个 attack objectives 证明所测配置存在路径，不证明所有版本持续脆弱；修复应保留 origin principal/role 与 transform chain，而非仅增强模型拒绝。

### [PAWBench](https://arxiv.org/abs/2608.27345v1)

同一 observation/action 下重复 rollout 形成 outcome distribution，再与 reference transition 比较，补上单个 plausible video 无法证明动力学分布正确的缺口。场景、离散 outcome 与外部 evaluator 限制外推，也不直接证明 policy 改善；Ch25 已承载。

### [Do User-Authored Permission Policies Improve Protection Against AI Agent Overreach?](https://arxiv.org/abs/2608.27443v1)

113 位非专业参与者在 HITL、自动审阅与 user-authored policy 三组中处理模拟 action。policy 降低 runtime prompts，但多数用户选择 ask，且 overreach 阻断不如另外两组；样本与模拟日不能证明生产效果。Ch78 已把 preference capture、standing rule 与 use-time commitment 分开，并明确 ask 不等于授权，本项不重复整合。

### [WikiSkill](https://arxiv.org/abs/2608.27454v1)

exact-v1 把 execution trajectory、跨轮累计的 declarative wiki 与真正可调用的 executable skill 分成三类 artifact；新的 experience 先 consolidation 到知识层，后续 skill update 才消费它。跨 benchmark/model 的收益与 ablation 支持作者流程，但不能证明 wiki 条目真实、跨模型 transfer 安全或自演化 promotion 可免审。Ch84 已把 raw trajectory、knowledge artifact 与 versioned executable Skill 的 compilation、validation、promotion 和 rollback 分开，Ch77/Ch81 分别拥有记忆与 workflow state；本项作为三段实现证据保留，不重复写入。

### [Piloting the world's first double-blind AI evaluations](https://deepmind.google/blog/piloting-the-worlds-first-double-blind-ai-evaluations/)

[技术报告](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/piloting-the-worlds-first-double-blind-ai-evaluations/double-blind-evaluations-technical-report.pdf)图 1、§2.2–2.5、§3.1、§4。评方保留私题和评价逻辑、模型方保留权重与推理 IP；方案要求各方分别核签名、新鲜性和预期运行度量，控制双方代码及输出释放。Gemini 2.5 Flash Lite／保留 AILuminate、Intel TDX／H100 80GB／PySyft v0.10.x 是披露的试点设置：图 1 举聚合指标，实际授权的 AVERI 解密输出并评定。部分专有实现不可检查或纳入白名单，Google 服务参与证明签验，镜像不能由外部独立复现构建；不称无信任、所有结果受保护或任何泄漏均已被排除。本次分数、规模与其可比隔离开销 Not Disclosed；报告引用的既有开销不是实测本试点，隔离本次也不能排除模型已有训练污染。已将双侧持有、核验与输出分责写到 Ch66 的「训练污染、行为记忆与运行时泄漏是三份证据」，Ch72 保留通用可信执行边界，不重复写。

### [Kimi Code CLI v0.39.0](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html#v0-39-0-august-27-2026)

核官方日志精确小节与 [npm 发布元数据](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code/0.39.0)：普通调用与快照起步是不同输入档，Swarm 独立超时表示调度配置，不表示会话资源、用户审批或权限继承。未从发布说明证明目录隔离、取消副作用或跨会话授权；不审远端实现，不倒填次日 0.39.1 的权限修复。Ch82 已说明内容继承不建立 child authority；本次增量是受版本限制的产品合同，不另写书。

### [FAMPWQ](https://arxiv.org/html/2608.24945v1)

v1 §4、§5.2.1/5.2.4、§5.3（表 1、3、4，图 7）：以 Fisher 近似作为层级误差代理，在平均权重 bit 预算下选混合位宽；同档 PPL 与 allocation 对照支持部分质量收益，而 4090 上 uniform AWQ 仍占吞吐优势。平均 bit 不等实际打包字节或服务 SLO，Fisher 近似与离线搜索也有成本；仅报告这个具体配置，不把局部搜索器写成通用量化规则。

### [GaussVLA](https://arxiv.org/html/2608.24959v1)

v1 §3.2–3.4、§4.4、附录 A.3/A.6（表 4、7、10）：同主干中，移除 GST/DA-CoT 或只附加标量深度并不能获得同样结果。GST 组织出的连续几何及置信池化改变 action head 可见条件；RTX PRO 6000 Blackwell、batch 1、BF16 的约 13 ms 是作者整步测量，含冻结编码器与十步解码，不是机械臂闭环端到端或通用增益。保留为特定 VLA 的表示与时间取舍。

### [V-Link](https://arxiv.org/html/2608.25308v1)

v1 §III.B–C、§IV.C–E、表 VI、图 7：保留辅助查询及其监督但取消注入的对照，将“上游可学出特征”和“动作专家用得到”分开；几何与语义采用不同注入路径。单 H100、batch 1、4 个去噪步、三视角与编译条件下有查询格大小的时延取舍；受测仿真与少量实机结果不揭示所有动作骨干的表示瓶颈，也不签发物理闭环保证。保留为一项 VLA 路径对照。

### [Prefix-Denoising Consistency](https://arxiv.org/html/2608.25311v1)

v1 §2–3、图 2、表 1–3：重复条件再生成的后缀，以答案投票比较独立生成的 self-consistency。表 2 的三个 diffusion 模型与五个数据集对齐总 denoising steps，14/15 最佳或持平；这不是相同 GPU wall clock，也不是 verifier 的正确性证明。前缀本身错时可能得到稳定错误，保留更多前缀也压缩改正范围；仅报告这一局部 test-time 预算设计。

### [HiPS: Hierarchical Strategy Co-Evolution for Agent Memory](https://arxiv.org/html/2608.25329v1)

v1 §4.1–4.4、§5.1–5.3、表 1–2：在共享策略与个人差量间迁移规则，按任务正确性而非规则服从给 distillation buffer 排序，切断自证的直接路径；策略仍会间接影响 rollout。PersonaMem 32K 训练，12 个评测设置有受限收益；公开基线骨干并非完全一致，服从启发式和四张 H800 上的额外 rollout/蒸馏不能由准确率替代。保留为候选规则更新实例，不提供通用记忆治理或按结果安全晋升保证。

### [Clue-OPSD: Where to Look Matters](https://arxiv.org/html/2608.25356v1)

v1 §3.2–3.3、§4.1–4.3、表 1、3、5：用 1,000 个 CG-Bench 题先比较线索片段和完整视频；训练用线索特权的 EMA teacher 监督完整视频 student 的 rollout。表 5 对照仅在提示给时间、同长度随机窗口及答案特权，表 3 同 Qwen3.5 设置做三次；支持相关帧本身有用，不证明学生因果地定位了线索或可缩短推理。标注及教师成本仍在训练端；仅报告该视觉特权条件。

### [ConfAL-WM](https://arxiv.org/html/2608.25572v1)

v1 §3.1–3.2、§4.1–4.3、表 1–5：UNet 读出 latent 误差分级，分别改变任务级采样和帧/patch 权重；在 RoboTwin2.0／EVAC 的 40% 数据预算用随机与 scalar 信号对照，主要结果按三个 seed。用排序置信度不等校准概率，EWMBench 的重建/语义变化不等下游控制质量；带权流程另付预测与评分。只保留选样和加权两种费用的实验证据。

### [A Token-Level Analysis of Sampled-Token Reverse-KL On-Policy Distillation](https://arxiv.org/html/2608.25643v1)

v1 §3.2–3.3、§4、§5、§8（表 1–2）：在固定 sampled token、学生 logits、所定义的 K2 估计器下，梯度范数受 teacher–student log-prob 差与学生 softmax 形状共同影响；不是完整 reverse KL 或因果 token 价值。SuRe 放大这类权重，1.7B/4B 及选定数学任务、部分等均值/打乱对照支持局部设计，4B AIME25 两个口径反退；附录的 seed 与 OOD 结果不足以给所有估计器、任务或学习率迁移保证。保留该估计器的诊断边界。

### [GaussianDream++](https://arxiv.org/html/2608.25659v1)

v1 §3、§4、消融：当前状态及短未来 token 进入与 image/language 相同的 policy prefix；未来帧只用作训练监督，Action Expert 不消费显式 Gaussian 或渲染图。去掉 renderer/head/VGGT-TGE 后保留 20 个 tokens；标准 LIBERO、分布变化和受限实机比较不能证明在线规划或通用跨环境控制，离线目标构造和训练几何监督成本还在。仅报告该训练/部署非对称实现。

### [MA-VLA](https://arxiv.org/html/2608.25864v1)

v1 §4.2–4.4、§5、表 3–6：置换的是每臂状态、视图、指令及对应动作，而非只改名字；统一 executor 与每臂单独模型比较，在构造的可重组原子动作、RoboFactory/RoboTwin 与双臂 SO101 设置成立，不证明新原子技能、planner 泛化或现场安全。Ch26 已有逐臂任务接口、Arm Shuffle 及这一限定；沿用现有书稿，不重复写入。

### [Code World Model](https://arxiv.org/html/2608.25927v1)

v1 §3.1–3.3、§4–5：coding agent 提议机制变更，执行器更新显式状态，proxy 将可寻址约束交给 MiniMax-H3 渲染。约 5.6 小时 gameplay 的训练切片与少量定性演示验证的是受限代理可遵从性，非状态转移真值、实时控制或通用 simulator。源代码/定量因果评估未核；Ch25 已有 S_exe/S_vis 分权与同样的约束，复用事实证据，不追加书稿。

### [DualOPSD: Adaptive Privileged Teachers for On-Policy Self-Distillation](https://arxiv.org/html/2608.26019v1)

精确 v1 §3.2、§4–5、表 1–4：学生仍用带截断的 forward KL，teacher 适配更新后的 student，保留初始模型对应的特权残差。Qwen3 非思考模式下，同 100 步的 4B、8B 在三个数学评测提高而 1.7B 回落；4B 单 A100 的作者对照表明即使不多采一轮 rollout，额外 teacher 更新也会增加训练时间。后版聚合数不回填；只采规模/成本条件，不推普遍更优。

## 5. 缺口与下一步

原滚动窗缺口为“无”；其 11 个 Books 独立复核记录见下段。补窗终态保留项不用于正面证据、Books 或无遗漏断言，定点重开条件如下：

- 腾讯混元 Research「全部」的历史列表未取得；遵循既有平台停止边界，不能证明本窗无相关发布。仅在平台恢复并允许查看该日目录、或用户提供带日期的 08-27 官方目录原件时，定点重开本日 §2 对应行；不复访、不绕行。
- Meta／FAIR 和 MiMo 的公开可见目录未给可审当日截面。若取得 08-27 的官方目录日期切片或带确切日期的模型／系统原件，只重开 §2 的对应来源；不把主题搜索无命中当成完整覆盖。
- `2608.16287v2` 新增一处 DINO-WM／LeWM 的成本比较文字，未披露可复查的独立计时配置，与 v1 机制及核心表无变化。它不支持改变书稿的成本断言；只有具名计时实验或足以改变原有选型的实质证据，再定点重开。

补窗无尚可执行的待办；新增 Ch66 已通过独立写后复核。

独立复核确认 39 个候选均有同标题、同 URL 的证据审阅，并将多项重复机制降级为 Existing Coverage。11 项 Books 增量已写入并通过写后核对：`2608.26112→Ch48`、`2608.26175→Ch75`、`2608.26140/26794→Ch24`、`2608.26220→Ch49`、`2608.26402/26575/26882/27299→Ch72`、`2608.26449→Ch11`、`2608.26432→Ch33`；各 source-family marker 在 Books 中唯一。

## 6. 复核

复核者：`/root`（独立于补查作者 `/root/aug28_author`）
结论：通过

独立检查补窗 14/14 个家族的贡献、证据和处置；重新核对 12/12 个论文在本日 New 公告，复查 DeepMind 双盲事件的官方 RSS/技术报告及 Kimi 实际 npm 分日。定位 Ch25、Ch26 两个既有 canonical 依据，不拿 Books 旧存证替代报告补漏；回看过窗 Cross、只改项目链接与缺配置的成本主张，未纳入新候选。Ch66 已实际写入并复核，硬件证明、代码可审范围和结果接收分别成立，保留该试点的实际信任限制。原 39 行、原窗口与 §4 整块同原稿；V3、链接和 `git diff --check` 通过。以下原滚动窗验收不替代补窗终审。

原滚动窗复核者：`/root/aug09_16`（fresh-context 独立复核）
原滚动窗结论：通过

独立复核重新核对了北京时间窗口和 584 个 official-new-announcement 唯一身份边界，并对 raw inventory 的批次首尾与候选近邻做 false-positive/false-negative 审计；补回的 9 个漏项均已进入 §3 和同标题、同 URL 的 §4，最终 39 项一一对应。候选采用可访问 exact-v1，未见官方 withdrawn 标记；分数、审阅深度和证据限制与处置一致。对 Books 实际正文逐项对读后，将 Agents Don't Paginate、Reward-Informed SAE、SKILL.state、Unsaid Unsafe 与 WikiSkill 等重复机制降为 Existing Coverage；其余 11 项已由独立主任务写入唯一 owner，并逐项核对正文位置、机制含义、证据限制、旧方案共存边界和相邻段落衔接，未发现语义越界或重复 owner。本日报所有 Gate 已闭合。
