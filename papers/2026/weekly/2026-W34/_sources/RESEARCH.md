# 2026-W34 来源、复用和冻结依据

作者 `/root/w34_recover`。检查于 2026-11-22 晚间（Asia/Shanghai）。北京时间 08-16～22，08-23 汇总；本轮只写本周目录，书稿所有权另协调。没有重跑七份 Daily，没有重新评分历史行。

## 七个日窗

七日均已保存 V3 “完成”、独立“通过”。原 09:00 滚动窗的旧候选仍冻结，验证七日覆盖靠后补的**自然日窗口**；按日 §2、§5、§6 复用真实覆盖、证据和停止条件。下表仅统计 §3 从 arXiv 和其他源的记录行，说明复用规模，不以行数代本周候选数或首公开家族数。

| Daily（§2/§5/§6 可在该页直达） | V3 自然日补窗 | arXiv / 其他表行 | 重点复用限制 |
| --- | --- | --- | --- |
| [08-17](../../../08/17/README.md) | 08-16 | 16 / 1 | 旧时分表非新日期；Seed、MiMo、MiniMax 历史 Blog；IJCAI SAFER 原文排除依据 |
| [08-18](../../../08/18/README.md) | 08-17 | 55 / 1 | 保存早提交/date interval；Kimi／Seed 等独立目录；oMLX 0.6.0 窗外线索准确路由到 08-16 |
| [08-19](../../../08/19/README.md) | 08-18 | 61 / 4 | Seed CoE，OpenReview 同题根记录受阻；Google/Meta 历史片；oMLX #2775 具名问题 |
| [08-20](../../../08/20/README.md) | 08-19 | 41 / 2 | Anthropic／Google／Meta/Seed/MiMo/MiniMax 历史片；四个日期保留 |
| [08-21](../../../08/21/README.md) | 08-20 | 38 / 3 | HB-SJD/TokenPowerSandbox 日期、`2608.20290` 删出的明示反证；复用 b10524 |
| [08-22](../../../08/22/README.md) | 08-21 | 28 / 3 | Google/Meta/MiMo/MiniMax 历史、6 个早提交日期保留；V4-Flash-Vision 公告与后来开源不同 |
| [08-23](../../../08/23/README.md) | 08-22 | 0 / 1 | Anthropic／Google／Meta 历史目录不完整；仅采用公开的 Qwen 具名变更 |

源表共有 239 个 arXiv 候选行（基 ID 在七个 §3 未出现重复）和 15 个其他候选行，已验结果不无差别重读；旧档同名以 exact ID 定点比对。这些是当前七份 Daily 的**记录行**，不乘入本周的周级候选统计。逐日日期及其证据口径不搬移，例如 `2608.16798v1`（ClawGym II）及 `2608.17007v1`（SkillEffect）在分属不同日报的历史表和旧周表的日期表达不同，保持两套历史原字段，复用现行已验结论、不作旧日期的背书。FreeBalance、AgentRewind、Rollplex 在旧周报标为 W33 spillback而新日表保留滚动窗字段；同一版本不重复准入。日级明确失效的依据优先作为反证，如 Phantom Gains 的旧标识不作本周候选。

## 冻结旧档

实读 `git show 20407589620098ebaf209b5737a0510084907a63:papers/2026/weekly/2026-W34/README.md`；`git ls-tree` blob `639c2b87e32cfe7a9d19eebe753ef764d81af756`，文件 291 行，SHA-256 `2ca8dd62415dc5f7dfe7d6576d52e21d4d6c3b20f1bc11dd6afa144fdb3b10ca`。旧 ISO 周一～周日 08-17～23、08-24 spillback 与旧 Gate 都是历史信息。下表是旧身份、原 Event Date、六维旧总分和旧处置；未转写为 V3 审阅或声称恢复了全部当时代码、文章及 17 个旧书稿处置。

| 冻结候选 | 旧日期 | 旧分 | 旧处置 |
| --- | --- | --- | --- |
| [ClawGym II](https://arxiv.org/html/2608.16798v1) | 2026-08-17 | 29 | Refine |
| [CAPO / DCAPO](https://arxiv.org/html/2608.16068v1) | 2026-08-17 | 28 | Refine |
| [RUPA](https://arxiv.org/html/2608.16002v1) | 2026-08-17 | 26 | Refine |
| [CASE / Decodability](https://arxiv.org/html/2608.17124v1) | 2026-08-17 | 27 | Refine |
| [Fool's Gold](https://arxiv.org/html/2608.17202v1) | 2026-08-17 | 28 | Refine |
| [SkillEffect](https://arxiv.org/html/2608.17007) | 2026-08-17 | 29 | Refine |
| [The Lazy Pod That Lies](https://arxiv.org/html/2608.19412v1) | 2026-08-19 | 29 | Refine |
| [Outcome Monitors](https://arxiv.org/html/2608.19303v1) | 2026-08-19 | 29 | Refine |
| [R2-OPD](https://arxiv.org/html/2608.19408v1) | 2026-08-19 | 26 | Refine |
| [CacheRoute](https://arxiv.org/html/2608.19677v1) | 2026-08-20 | 29 | Refine |
| [StateMem](https://arxiv.org/html/2608.19648v1) | 2026-08-20 | 29 | No Change |
| [Adaptive Edge RAG Compression](https://arxiv.org/html/2608.19535v1) | 2026-08-20 | 28 | Refine |
| [Mixed-Criticality AV Scheduling](https://arxiv.org/html/2608.19557v1) | 2026-08-20 | 29 | No Change |
| [Scientific Data Skills](https://arxiv.org/html/2608.19625v1) | 2026-08-20 | 26 | No Change |
| [CAMA](https://arxiv.org/html/2608.19701v1) | 2026-08-20 | 28 | Refine |
| [SafeBranch](https://arxiv.org/html/2608.19729v1) | 2026-08-20 | 28 | Refine |
| [Pandora's AI Model Routing Box](https://arxiv.org/html/2608.20316v1) | 2026-08-20 | 29 | Refine |
| [MidTool](https://arxiv.org/html/2608.20314v1) | 2026-08-20 | 29 | No Change |
| [Phantom Gains](https://arxiv.org/html/2608.20290v1) | 2026-08-20 | 29 | Refine |
| [Spyre HF Adapters](https://pytorch.org/blog/harnessing-ai-for-day-one-model-enablement/) | 2026-08-20 | 26 | No Change |
| [SGLang v0.5.18 — capture-safe startup overlap](https://github.com/sgl-project/sglang/releases/tag/v0.5.18) | 2026-08-22 | 29 | Refine |
| [Dynamo v1.4.1 — overload state reconciliation](https://github.com/ai-dynamo/dynamo/releases/tag/v1.4.1) | 2026-08-22 | 30 | Refine |

原稿末尾两条工程 spillback：SGLang v0.5.18 的 [#32017](https://github.com/sgl-project/sglang/pull/32017) 与 Dynamo v1.4.1 的 [#13432](https://github.com/ai-dynamo/dynamo/pull/13432)，原称 08-24 replay 恢复；08-24 不是现 W34 第八份 Daily。两条实际日期见下。原有文献按唯一 ID 复用；未在七份正文找到的旧 arXiv 名称不引用作正面证据；Scientific Data Skills 的领域应用不借 Agent owner 重启 AI for Science；`2608.20290` 的 [08-21 旧档及当前 §5](../../../08/21/README.md#5-缺口与下一步) 有从正式公告身份集剔除的反证，不能为保留历史表而撤销。要恢复这些旧档缺证线索只接受同一 DOI/精确 v1 的官方日期及正文，不新建待扫日期。

旧周顶部列 14 个 *Delta Audit Queue Pending* 名称：TREEWY、ACES、XKV、SAGE AI Functions、Weighted Memory Tree、DIREAG、ForeTime、Space AI Infra、Hiera、PowerSlider、Sync Tax、NeuroPrefetcher、GRAB-RAG、RLVR-PII。这是旧窗待证队列，不是 14 个已核实的 W34 家族。定点对照 [08-24](../../../08/24/README.md#3-候选与判断) 的 ACES/ForeTime 和 [08-25](../../../08/25/README.md#3-候选与判断) 的 PowerSlider/Sync Tax/NeuroPrefetcher/RLVR-PII 已有相邻报告归属／处置；本次不覆盖或重跑，不从这几个映射推断其余旧别名。未唯一对齐的别名保留原 Git 对象；只在获得与原记录一致的正式标题、精确 ID 与自然日后按真实归属去重。

## 发行日期与停止点

复用同轮已获取的 [GitHub 官方 releases 首 30 条或接口足量终止快照](../../2026-W44/_sources/)（无需刷新此前 403/429 请求），时间过滤只用 `published_at` 或官方 HTML 中 `released this` 的 `relative-time[datetime]`，转 `Asia/Shanghai`；不按 tag 创建、commit time 或版本数猜发布日期。主要判定：

| 来源/身份 | 原字段 | BJT / 停止点 |
| --- | --- | --- |
| [Megatron 0.19.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.19.0) | `2026-08-19T19:02:15Z` | **08-20**；已获首 30 中较早 0.18.x、新 0.20 夹界；该版标题、#4451、Known Issues |
| [Transformers 5.15.1](https://github.com/huggingface/transformers/releases/tag/v5.15.1) | `2026-08-19T10:50:47Z` | 08-19；相邻为 08-10 的 5.15.0 与 08-26 的 5.16.0/1 |
| [SGLang 0.5.18](https://github.com/sgl-project/sglang/releases/tag/v0.5.18) | `2026-08-22T00:09:15Z` | 08-22；08-08 0.5.17 与 09-05 0.5.19 相邻 |
| [Dynamo 1.4.1](https://github.com/ai-dynamo/dynamo/releases/tag/v1.4.1) | HTML `2026-08-22T17:07:43Z` | **08-23**；旧日期冻结。#12540 08-02 主支与 #13432 08-20 所示 release/1.4.1 合入不是这一发行事件；已有 [Ch52](../../../../../books/part-05-inference-system/52-dynamo.md) 的 dirty-state 重发布及事件流局限，不重开已验 W35 |
| [oMLX 0.6.0rc1](https://github.com/jundot/omlx/releases/tag/v0.6.0rc1) / [GA](https://github.com/jundot/omlx/releases/tag/v0.6.0) | HTML `2026-08-15T19:25:11Z` / `2026-08-16T14:09:39Z` | 两次发行皆 **08-16** BJT；两份 notes 均列 #2550 / #2620，不把 GA 当机制首次出现 |
| [Ray 2.58.0](https://github.com/ray-project/ray/releases/tag/ray-2.58.0) | `2026-08-23T05:42:08Z` | **08-23**；2.57.0 `08-11T01:15:44Z` 在前，[W35](../../2026-W35/README.md) 已验 |
| [FlashInfer 0.6.18 四条 nightly](https://github.com/flashinfer-ai/flashinfer/releases) | UTC `08-16T04:14:55Z`、`08-17T03:23:59Z`、`08-18T05:59:09Z`、`08-19T03:55:09Z` | 各同名 BJT 日；均 prerelease/自动构建，描述无具体修正；0.6.17 `08-11T05:09:14Z` 与 0.6.18 `08-29T02:01:33Z` 才是旁界稳定发行 |
| [PyTorch Spyre Blog](https://pytorch.org/blog/harnessing-ai-for-day-one-model-enablement/) | `article:published_time=2026-08-20T15:45:59+00:00`，JSON-LD 同一时刻 `2026-08-20T08:45:59-07:00` | 08-20；冻结已核旧行，PyTorch core 2.14.0 与 2.13.0 的邻段无本窗 Release |
| [DeepSpeed 0.19.5 ↔ 0.19.6](https://github.com/deepspeedai/DeepSpeed/releases) | `08-10T19:00:51Z` → `08-27T19:08:33Z` | BJT 08-11 → 08-28 |
| [vLLM 0.27.1 ↔ 0.28.0](https://github.com/vllm-project/vllm/releases) | `08-11T10:47:49Z` → `08-26T09:46:30Z` | 08-11 → 08-26 |
| [Triton 3.7.1 ↔ 3.8.0](https://github.com/triton-lang/triton/releases) | `06-18T14:38:51Z` → `08-28T18:25:56Z` | 06-18 → 08-29 |
| [NCCL Core 2.31.2-1 ↔ 2.32.3-1](https://github.com/NVIDIA/nccl/releases)、nccl4py 0.4.1 ↔ 0.5.0 | `08-11T00:24:08Z` → `09-17T21:09:42Z`；binding `08-11T23:00:19Z` → `09-01T19:41:28Z` | Core 08-11 → 09-18，binding 08-12 → 09-02 |
| [verl 0.9.0 ↔ 0.9.1](https://github.com/verl-project/verl/releases)、[KServe 0.20.0 ↔ 0.21.0-rc0](https://github.com/kserve/kserve/releases) | `08-14T07:55:09Z` → `09-20T07:24:43Z`；`08-06T15:07:42Z` → `09-10T17:44:50Z` | verl 08-14 → 09-20；KServe 08-06 → **09-11**；MCP 最新 GA `07-28T16:47:49Z` 为 07-29 BJT |
| [TensorRT-LLM RC24 → RC25](https://github.com/NVIDIA/TensorRT-LLM/releases) | `08-12T07:07:24Z` → `08-31T03:24:43Z` | 本窗无这两种交付，具名核查停止于此 |

## 准入校准、题摘与排除

- 首批具名正项 Transformers 5.15.1（固定发行的正确性变化）、旧 SGLang 0.5.18（冻结分，定点核）、Ray 2.58.0（08-23 日期负样）、Sakana Translate（产品变更）的原证、门槛和拟决定及时交独立校准者。复核反馈确认区分 patch/发布和后续版、不是功能名称就等设计贡献。继续对照 Megatron 精确 tag、Mistral 三组评估、oMLX 具名 cache 差额；独立整周结论另见正文 §6。
- [Sakana Translate](https://sakana.ai/translate-update/)（官方显示 08-21）：完整核心说明含 160 题双边 judge，和较早相同 Namazu 模型的 [API](https://sakana.ai/namazu-api/) 分开。服务范围不变、基础模型/后训练变化无可归因分解，未给足以改变通用系统设计或评估逻辑的新对照；不以单场景品质胜率准入。目录 `time` 的当地午夜是日期展示，不强行当实发时刻。
- [FLUX Video Upscale](https://bfl.ai/blog/flux-video-upscale)（目录 `2026-08-20T17:21:00.000Z`，正文显示 08-20）：Precise 与 Creative 同时改变步数和重生成强度，公开的是价格、最高分辨率及 identity trade-off 主张；没有等强度/等预算基线或可审生成细节。不从 4/8 steps 或厂商单样例推工作质量。目录时分和正文日期的语义不明，因贡献可排除，不延伸定点确定实际 BJT 公开日。
- EverMind 的 [08-17 AI Twin](https://evermind.ai/blogs/how-to-build-an-ai-twin-that-actually-remembers-you)、[08-19 Personal Memory](https://evermind.ai/blogs/your-personal-ai-memory-own-your-digital-mind) 与 [08-20 Shared Memory](https://evermind.ai/blogs/shared-memory-ai-agents-connect-across-platforms-in-claude)：分别是 avatar＋外置记忆栈、已有 EverMemOS/LoCoMo 结果的介绍、跨客户端 MCP/shared-store 指南。没有新增表示、并发读写一致性合同或新对照，相关但不入选。已读公开博客的实际核心，不从概念工作流声称新的 durable memory。
- Ai2 08 月癌症研究合作标题与首页核心描述明确属暂缓领域，不审扩散工程或生物实现；同期科研开放合作本身不等模型/训练机制。Reflection 独立 Blog 和停止的 Newsroom 区分；不读取后者。
- FlashInfer 4 条自动产物均读 release 短说明；没有可诊断的发表变化，不把 W35 稳定版条目倒灌。SGLang 0.5.18 的 #29328 验证范围保留，但同版本不计算第二家族。

## 会议触发与外部缺口

IJCAI-ECAI [官网会期](https://2026.ijcai.org/) 08-15～21（[SAFER](https://2026.ijcai.org/accepted-workshops/) 的具名材料已经在 [08-17 Daily](../../../08/17/README.md#2-来源覆盖) 核核心，旧议程不是论文公开证据）。本轮用 [974 项正式目录](https://ijcai.org/proceedings/2026/) 仅做有界补检：站内官方正本用 `KV Cache` / `Speculative Decoding` 切入，索引查漏限 `site:ijcai.org/proceedings/2026` 的 LLM serving/cache/training 与 agent evaluation/VLA/world model；读到具名的 [M-LoRA](https://ijcai.org/proceedings/2026/502)（adapter residency 与增长的 KV 预算共同调度）、[SplitScaling](https://ijcai.org/proceedings/2026/568)（突发下将 prefill/decode 配给作为策略动作）、[Tool Call Dependency Graphs](https://ijcai.org/proceedings/2026/64)（从调用参数与观察到的工具产物建有向依赖评价）和 [AC2-VLA](https://ijcai.org/proceedings/2026/228)（[01-29 Daily](../../../01/29/README.md#4-证据与知识整合) 已有已验 arXiv 原稿）。宽目录没有成为逐项待关闭材料。

前三个题摘足以说明为何需保留具名日期缺口，而不是把它们记作零或预定入选。三个 publisher 页面 HTML（HTTP 200）均 `citation_publication_date=2026`，结构化 `datePublished=2026`；[64](https://api.crossref.org/works/10.24963/ijcai.2026/64)、[502](https://api.crossref.org/works/10.24963/ijcai.2026/502)、[568](https://api.crossref.org/works/10.24963/ijcai.2026/568) 的出版商 Crossref deposit 都给 `published-print=[2026,9]`、无 `published-online`，登记 `2026-09-16T22:01:13Z`；它们不证明 8 月会期首次公开。按三个确切标题的有界检索只恢复现行页/无日期作者线索，没有匹配首份正文的可证日期（AC2-VLA 例外，为已证窗外旧件）。只请求合法日期化的 exact 作者版本、下载归档或出版社首发布清单，不重复扫描全年。

访问声明：日级混元全源、Physical Intelligence、Reflection Newsroom，及已交代的 OpenReview、HF/MCP、MLSys、TensorRT-LLM、Megatron、EverOS、NCCL、Recursive、ICML 精确停止条件一并继承；不请求、绕行、委派或回读禁原件。其他尚未恢复的动态目录与具名日期按各日记录定点重开，不将缺口写成零结果。

## Ch35 写后核对

书稿作者 `/root`；实际写后核对 `/root/w34_recover`。读回 [Ch35 的低精度参数恢复段](../../../../../books/part-04-training-system/35-checkpoint.md#低精度参数恢复要区分数值编码与更新状态) 及前后原段：新增句承接数值／编码／更新不变量，不覆盖已有高精度 canonical param 和恢复等价逻辑。用 `core_v0.19.0` 的 [resolve/commit](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.19.0/megatron/core/dist_checkpointing/strategies/torch.py)、[bulk fallback](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.19.0/megatron/core/dist_checkpointing/serialization.py)、[tensorwise 参数守卫](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.19.0/megatron/training/arguments.py#L1089-L1098)、[tag 单测](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.19.0/tests/unit_tests/dist_checkpointing/test_stream_ckpt_dequant.py#L319) 分别核默认、目的 identity、`amax` 快照恢复、暂存界与共同尺度回退；PR 初稿默认关不能替精确 tag。实际书稿保单活体 BF16 的限定，并发活体与 I/O 费用、原生 view 和编码/完整续训反证，没有把源码或发布测试作本机运行。标记 `SF-2026-MEGATRON-0-19-0-STREAM-CHECKPOINT-DEQUANT` 实在原论证肩部，仅该处改动；`git diff --check` 无输出。单项通过，非整周自签。
