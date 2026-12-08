# 2024-W01：首轮窗口、复用与准入

北京时间窗口 2023-12-31～2024-01-06，汇编日 2024-01-07。七份报告逐项核路径、标题、窗口、§2–6 与具名回执；不从文件数或旧周表推定，不代并行作者重抓机构、发行或 PyPI。

## 逐日窗口和回执

| 北京来源日 | Daily §2–6、具名回执 | 复用、触发与限制 |
| --- | --- | --- |
| 2023-12-31 | [2024-01-01](../../../01/01/README.md#2-来源覆盖)；[发现](../../../01/_sources/daily-20240101/DISCOVERY.md)、[Aquinas 签收](../../../01/_sources/daily-20240101/INDEPENDENT.md#日级签收) | 两端旧 CS 榜、窗后榜和登记对照；无候选、按需触发或 Books；FAIR 可见入口不是全目录；不创建 2023 Daily。 |
| 2024-01-01 | [2024-01-02](../../../01/02/README.md#2-来源覆盖)；[续核](../../../01/_sources/daily-20240102/CONTINUATION.md)、[主协调/Aquinas](../../../01/_sources/daily-20240102/INDEPENDENT_SECOND_FINAL.md) | 原榜 New/Cross/Replace，复用 DB-GPT v1、PixArt-α v3；FastConformer 早发已定。OpenReview 由 SPLiCe 具名触发。 |
| 2024-01-02 | [2024-01-03](../../../01/03/README.md#2-来源覆盖)；[续核](../../../01/_sources/daily-20240103/CONTINUATION.md)、[主协调 §6](../../../01/03/README.md#6-复核)、[Ch36／Ch56 POST](../../../01/_sources/daily-20240103/INDEPENDENT_BOOKS_POST.md) | Unicron 跨作业代价、VTC 回流复用实际写后；E5-Mistral 权重早公开，论文作监督配方比较。DiffusionNAG v2、SAS-Det v2 是具名早稿，不扩成会议批次。 |
| 2024-01-03 | [2024-01-04](../../../01/04/README.md#2-来源覆盖)；[Aquinas](../../../01/_sources/daily-20240104/INDEPENDENT.md)、[Ch24／Ch22 POST](../../../01/_sources/daily-20240104/INDEPENDENT_BOOKS_POST.md) | 复用扩散 attention reuse 与 Self-Extend 的已写后结果；Jina v2、CharacterEval 仅用已核局部，不抹平 §5 口径。无独立新触发。 |
| 2024-01-04 | [2024-01-05](../../../01/05/README.md#2-来源覆盖)；[Aquinas 末版](../../../01/_sources/daily-20240105/INDEPENDENT_COVERAGE.md#整日语义验收通过)、[llama.cpp 合入](../../../01/_sources/daily-20240105/INDEPENDENT_INCREMENT.md) | arXiv 止于 #428；DB-GPT v2 后端／硬件纠错；AutoRT 只取署名官文、千帆只取创建训练运行参数。OpenReview 受阻；llama.cpp 主线 7 条已判断，不重抓。 |
| 2024-01-05 | [2024-01-06](../../../01/06/README.md#2-来源覆盖)；[Lorentz 末版](../../../01/_sources/daily-20240106/INDEPENDENT_COVERAGE.md#修订版日级结论)、[BPipe POST](../../../01/_sources/daily-20240106/INDEPENDENT_BOOKS_POST.md) | arXiv 至 #401；BPipe/FA2 已验。llama.cpp 主线 4 条已判断；OpenReview CALM 受阻；表外 MMDetection v3.3.0 与窗前实现分开。 |
| 2024-01-06 | [2024-01-07](../../../01/07/README.md#2-来源覆盖)；[发现](../../../01/_sources/daily-20240107/DISCOVERY.md)、[Aquinas](../../../01/_sources/daily-20240107/INDEPENDENT_FIRST.md#整日复核) | 两端同为 01-05 旧榜，不推非例行公告零；llama.cpp 7 合入、3 项有限处置。OpenChat 权重仓首次实件窗外；Mixtral 只证提交对象，未定公开。 |

逐源分布与[公共逐日投影](../../_sources/DAILY_REUSE.md#2024-w01)一致。首批公共 [PyPI](../../_sources/PYPI.md#2024-w01)只给 W01 一个版本线索，不把后周分发移入。

## 首批准入与代表排除

- **收 `SF-2024-VLLM-0-2-7`，3+2+2=7。** [正式 release](https://github.com/vllm-project/vllm/releases/tag/v0.2.7)的 [published_at](https://api.github.com/repos/vllm-project/vllm/releases/tags/v0.2.7) 为 `2024-01-04T01:36:53Z`；公共 PyPI 首件 `02:00:15.174765Z`，同北京 01-04，不作第二家族。[#2221 API](https://api.github.com/repos/vllm-project/vllm/pulls/2221)的合入为 `2024-01-03T19:30:22Z`、`fd4ea8ef5c17a8b991107402a414f6ed355d854d`，也在北京 01-04。PR 的 35 个文件只打开引擎、worker、runner 和分布式通信 wrapper 的必要改动，不按数量追附件。非作者主协调 2026-12-08 实核正式 release 与开始分发、七日按名和 PR 去重、启动硬拒、对象广播和仍用 Ray；据此通过本批准入，未签最终。
- **不拆旧合入或功能矩阵。** [#2163](https://github.com/vllm-project/vllm/pull/2163)、[#2164](https://github.com/vllm-project/vllm/pull/2164)、[#2208](https://github.com/vllm-project/vllm/pull/2208)、[#2186](https://github.com/vllm-project/vllm/pull/2186)、[#2258](https://github.com/vllm-project/vllm/pull/2258)主干合入在 2023-12-18～26，作为 v0.2.7 早合入上下文，不另造周内事件。安装与 help 文档不是机制；[发布跟踪 #2332](https://github.com/vllm-project/vllm/issues/2332)延期 #2293，不把 MoE TP 新实现当已交。#2318 属同一版本的窄兼容分支。
- **重复／公开状态不足。** [MM-Grounding-DINO 回执](../../../01/_sources/daily-20240106/INDEPENDENT_COVERAGE.md#修订版日级结论)已分开 01-05 MMDetection 发行与 12-26 主要实现，不复报。[01-06 OpenChat 和 #4800](../../../01/07/README.md#5-缺口与下一步)分别限公告／制品和窗内提交／窗外讨论，不由日期或单榜结论补机制。llama.cpp #4134 OpenBLAS 只改头路径回退、Q2_K 只改块位率注释，复用[独立排除](../../../01/_sources/daily-20240107/INDEPENDENT_FIRST.md#首批校准)。[whisper.cpp #1714 官方页](https://github.com/ggml-org/whisper.cpp/pull/1714)查到上游说明和 Jan 3 合入，仅给 01-06 下游关联；详情 API 403 后未重试，不推上游恢复成功、不另立一项。ggml #681 同样沿日稿的上游时钟与下游实际资源变化复用。
- **重要反证不靠版本数。** [01-04 R375](../../../01/_sources/daily-20240105/INDEPENDENT_REVISIONS.md#六组指定版本)同一 Jina v3 主表与附录不一致，不采正面数值；[R363](../../../01/_sources/daily-20240105/INDEPENDENT_COVERAGE.md#整日语义验收通过)只是固定单头已有上界的形式化，不由表达式增量推出新防御能力。不纳入具体攻击、复现、双用生物、暴力或暂缓的 AI for Science。

## Books PRE 拟议

唯一建议写入 `INFER-VLLM` [Ch50 启动定容](../../../../../books/part-05-inference-system/50-vllm.md#kv-cache-从-hbm-分配器演化为分层数据面)，接「单机上还有一个与请求级 KV block 分配不同的启动约束」段之后、分层状态 release unit 之前。现段已有 profile/graph/workspace 与暖机后定容；[Ch54](../../../../../books/part-05-inference-system/54-gpu-memory.md#从逻辑字节到准入边界)已按物理页和共时预算判断可兑现资源，不重复。新差额限定为把跨 worker 容量下界与模型声明的最长序列比对并明确拒启，不合并运行时准入。Ch50 架构边界已有控制所有权和设备执行分离；Ray/张量传输作为历史实例仅报告。

写前送审文字：

> 启动定容还要核对服务声明的最长序列能否落在共同缓存池内。[vLLM v0.2.7 初始化](https://github.com/vllm-project/vllm/blob/v0.2.7/vllm/engine/llm_engine.py#L259-L298)让各 worker 先估可分配的 GPU block，再取最小值；本版在配置的 max_model_len 超过「最少 block 数 × 每 block token 数」时拒绝启动，CPU swap 不计入比较。通过这一比较只表示未触发这一拒绝，分配和暖机仍可能失败，也不替代请求长度、并发占用和有效上下文验证。无法兑现时先检查最紧 worker 的显存预算，再复核模型长度配置，不能把各卡容量相加或据单次启动承诺服务长度。

**独立 PRE／作者实际写入。** 主协调 2026-12-08 实核 v0.2.7 引擎 L258–292、Ch50 新版定容和 Ch54 通用准入后明确批准上述范围。作者重读 Books 上下文、Ch49/50/51 相关段和 Ch50 当时的差分，仅在 [Ch50 L257](../../../../../books/part-05-inference-system/50-vllm.md#kv-cache-从-hbm-分配器演化为分层数据面)插入一个 `SF-2024-VLLM-0-2-7` 正文段；未改既有段、末注或其他人的改动。落盘回读两侧：前段仍负责地址稳定、峰值与新版定容时序；后段仍负责分层状态的版本配套。

**非作者实际 POST 通过，限 Ch50 单段。** 主协调 2026-12-08 重读 [确版 raw 引擎](https://raw.githubusercontent.com/vllm-project/vllm/v0.2.7/vllm/engine/llm_engine.py) L259–298、实际 Ch50 L251–263 及 Git 差分。最少 GPU block、CPU swap 不计、失败早于分配和暖机、等号不是服务 SLO，均与原件一致。新增段衔接新版定容和后续分层发布单位；既有 W12 及其他 hunks 保留。此回执不作 W01 周级终验。

## 具名外部保留与重开

沿已验 Daily 停点；不重试验证页，不用于正面证据、Books 或无遗漏通告。

| 对象 | 缺件与最窄重开条件 |
| --- | --- |
| 01-01 SPLiCe | [日报 §5](../../../01/02/README.md#5-缺口与下一步)：待具公开访问记录的 ICLR 同身份原件或主办方可定日稿，定点比较检索改变长序列训练的证明。 |
| 01-02 DiffusionNAG v2／SAS-Det v2 | [具名差分](../../../01/_sources/daily-20240103/CONTINUATION.md#具名版本归属保留)：待两份同族固定早稿的精确正文与公开日，不重扫 Replace。 |
| 01-02 Skylark2-pro-character-4k | [日报 §5](../../../01/03/README.md#5-缺口与下一步)：发布已证，只在确版技术正文或可比较评价出现时重开贡献；Seed 普通目录另缺实体。 |
| 01-03 Jina v2／CharacterEval | [日报 §5](../../../01/04/README.md#5-缺口与下一步)：待绑定 GLUE 的原配置/参数勘误、能对应 v1 的会话划分与分母；保留日稿已核局部。 |
| 01-04 AutoRT／EconArena N179／LoG R333 | [日报 §5](../../../01/05/README.md#5-缺口与下一步)、[LoG 对照](../../../01/_sources/daily-20240105/INDEPENDENT_REVISIONS.md#六组指定版本)：分别待可定日匿名稿（不影响官文）、同身份可核公开旧文/同期作者材料、窗前固定 T3/4 同稿；不以目前索引或出版日代可读首日。 |
| 01-04 Jina v3 R375／Transducer TTS | [Jina 差分](../../../01/_sources/daily-20240105/INDEPENDENT_REVISIONS.md#六组指定版本)待作者勘误或固定模型/数据/评价逐项记录；[TTS 日证据](../../../01/05/README.md#neural-transducer-tts-v1)未证分段与运行限制维持原口径。 |
| 01-05 CALM | [日报 §5](../../../01/06/README.md#5-缺口与下一步)：待 01-05 前可定日的公开匿名全文以及新版本同核心实质差额。 |
| 01-06 Mixtral GGUF | [日报 §5](../../../01/07/README.md#5-缺口与下一步)：待绑定 `60c825d` 固定树的当窗公开原档、时戳公开链接或宿主记录；次日讨论不代制品日期。 |

未跑历史设备、构建或实验。除授权的 Ch50 单段外，未改共享书稿、任何 Daily、索引或 State；未 stage、commit、push。
