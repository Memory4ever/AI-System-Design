# Weekly Research — 2024-W12

**规范：** V3
**窗口：** 2024-03-17 ～ 2024-03-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T14:38:00+08:00

## 1. 结论

本周验收四个候选家族。Sakana 的模型合并除了混合权重，还可按预先搜索的路径和比例连接冻结层；Transformers 的因果遮罩取决于有效位置，不能把缓存分配宽度当可见前缀；Ray Serve 的 Router 待分配上限不能代替副本并发限制；SGLang 0.1.14 的轮件差额限于既有权重格式的接入和依赖调用兼容。Books 整合 Sakana 与 Ray Serve 两处。未取得的同期材料按 §5 保留，不作无遗漏断言。

## 2. 来源覆盖

七份 [Daily 03-18～24](../_sources/DAILY_REUSE.md#2024-w12) 原窗及实际触发，[周频机构](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)、[Release A](../_sources/RELEASES_A.md)、[Release B](../_sources/RELEASES_B.md#2024-03) 与 [PyPI](../_sources/PYPI.md#2024-w12) 按原证复用，分别计包、Release、公告与技术论文。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 6/7 日原件已查，一日存目录边界 | 受阻 | 依该日报 §5 定点重开 |
| SRC-ANTHROPIC | 5/7 日范围已查，两日继承同期档限制 | 受阻 | 需当时可访问官档 |
| SRC-GOOGLE-AI | 7/7 原 Research／Blog 及具名切片 | 已检查 | 不推未枚举的渠道 |
| SRC-META-AI | 7/7 日所见所核目录 | 已检查 | 仅原范围 |
| SRC-QWEN | 7/7 日实际博客及项目边界 | 已检查 | 仅实际所查发行和仓 |
| SRC-DEEPSEEK | 5/7 确切回执、其余保具名停止点 | 受阻 | 同期官方档不完整 |
| SRC-MOONSHOT | 2/7 有界实查 | 受阻 | 五日按原目录止点 |
| SRC-TENCENT-HUNYUAN | 七日仍暂停，不访问 | 受阻 | 只待用户授权 |
| SRC-ZAI | 3/7 有界实查 | 受阻 | 四日缺有日期的同期研究档 |
| SRC-BYTEDANCE-SEED | 七日承接实际可列原件，不由年度目录补零 | 受阻 | 未返回实体与可定日材料 |
| SRC-BAIDU-ERNIE | 3/7 有界实查 | 受阻 | 按原目录保四日缺口 |
| SRC-XIAOMI-MIMO | 指定公开入口开始晚于本窗 | 不适用 | 限此项目 |
| SRC-MINIMAX | 3/7 实查，其余档案不完整 | 受阻 | 同期具名原件或有效目录 |
| SRC-ARXIV | 7/7 原榜和日级主题控制；Sakana 机构线索只定点补 | 已检查 | 不将机构补件作为重抓整个原榜 |
| SRC-MISTRAL | News 与 release-notes 实见 02-26→03-28 | 已检查 | 仅可见颁布目录 |
| SRC-AI2 | RewardBench 官博及精确 v1 已由 [03-22 Daily](../../03/22/README.md#rewardbench) 实际处置 | 已检查 | 两个渠道不另加家族 |
| SRC-BLACK-FOREST-LABS | 08-01 官方公开启动在后 | 不适用 | 限该正式公开线 |
| SRC-PHYSICAL-INTELLIGENCE | Research 最早实见 10-31 | 受阻 | 需更早同期档，不以较晚页面否认存在 |
| SRC-WORLD-LABS | 官研最早可验演示为 12-02 | 受阻 | 需本窗实际档 |
| SRC-SSI | 使命页与 09-04 融资条目 | 受阻 | 需可定日早期归档，不扩风险例子 |
| SRC-REFLECTION-AI | 实见页尾卡片晚至 2025 起 | 受阻 | 需要当时可读原件 |
| SRC-AMI-LABS | 官方 2026-03-10 公开启动 | 不适用 | 不代其成员过往研究 |
| SRC-THINKING-MACHINES | 2025 技术页/News 夹界 | 受阻 | 尚不能由晚出页给机构定历史起点 |
| SRC-PRIME-INTELLECT | 五项历史 Blog 最早 04-23 | 受阻 | Q1 同期档未取回 |
| SRC-SAKANA-AI | 英日同期 Blog 与 03-21 固定原件，明确区分 2025 修订 | 已检查 | 限可见稿件和 exact v1 |
| SRC-RECURSIVE | 2026 公开启动与初版技术入口 | 不适用 | 不追后来产品或前身 |
| SRC-MIND-LAB | 官站最早公开介绍在 2025-12-01 | 不适用 | 限该研究线 |
| SRC-SAND-AI | Research 最早实见 2025-04-21 及两具名官方仓 | 受阻 | 同期可定日原件才重开 |
| SRC-EVERMIND | 官方可见 Blog 到 2025-11-18 | 受阻 | 需同机构同期正文 |
| SRC-METR | 可见目录及上周 03-15 范围排除；限一般评估 | 已检查 | 无操作性任务，也不外推当前协议 |
| SRC-PYTORCH | 2.2.1、2.2.2 已见夹窗；PyPI 无本窗首件 | 已检查 | 不查普通提交 |
| SRC-MEGATRON-LM | 03-23 core_v0.5.0 正式项与 02-26 同号 CP310 wheel 的固定文件比对 | 已检查 | 两时钟分开，执行同版证据不重报 |
| SRC-DEEPSPEED | A 实取 03-08 v0.14.0 至 04-16 v0.14.1 夹窗；包本周无新 | 已检查 | 仅正式对象和分发 |
| SRC-VERL | 正式列表触底于 11-01 v0.1rc | 已检查 | 仅官方正式对象 |
| SRC-VLLM | A 实取 03-02 v0.3.3 至 03-30 v0.4.0 夹窗；包本周无新 | 已检查 | 不倒填 W13 确版机制 |
| SRC-SGLANG | A 本窗无正式对象；0.1.14 北京 03-23 首包与 0.1.13 官方 wheel 已对读 | 已检查 | 只采用确版兼容/接入差额，不用分发时钟代正式 Release |
| SRC-TRITON-LANGUAGE | 当前正式列表最低到 2025，分发此窗无新 | 受阻 | 旧正式具名资料缺失 |
| SRC-FLASHINFER | 实查正式分页夹 03-08 和 05 月 | 已检查 | 限已读官方正式对象 |
| SRC-NCCL | 厂商旧版目录与分发另记；原入口恢复后具名对象 404 | 受阻 | 缺所列旧版正式公开时钟，不否定已有分发 |
| SRC-HF-TRANSFORMERS | 03-21 v4.39.0 与 03-23 v4.39.1；确版 Llama 与具名 LLaVA 变化分别核 | 已检查 | 本周发布系列，不把 Llama 的条件外推到所有模型 |
| SRC-KSERVE | 已取得 B 的 02-26→04-23 两边正式对象 | 已检查 | 限正式目录 |
| SRC-RAY | 03-22 正式 2.10.0 与包上传同 BJT 日；定点核 Serve Router、Train storage 和 Data 两处修订 | 已检查 | 三条路径独立取证；不推 checkpoint 原子提交或运行表现 |
| SRC-MCP | 协议/官方 SDK 均晚于此窗 | 不适用 | 不代更早工具能力 |
| SRC-LLAMA-CPP | [03-18](../../03/18/README.md#2-来源覆盖)末页 18 条与[03-24](../../03/24/README.md#2-来源覆盖)有界七项 | 已检查 | 只复用实际触发 |
| SRC-OPENREVIEW | 03-19 CoAT、03-21 AffineQuant/FFA-LoRA、03-23 CMD/C-TPT | 受阻 | 保具名确版时钟外部条件，不重试受限页 |
| SRC-TENSORRT-LLM | [03-20](../../03/20/README.md#2-来源覆盖)只复用 #1316 与确切提交 | 已检查 | 预发布/公开开发事件不代 GA |
| SRC-USENIX | [03-23](../../03/23/README.md#2-来源覆盖)定点 Parcae 的 NSDI 身份 | 已检查 | 会议日期不代早期作者稿 |
| 表外：[xAI](https://x.ai/news/grok-os) | [03-18](../../03/18/README.md#5-缺口与下一步)、[03-19](../../03/19/README.md#2-来源覆盖)按原时钟复用公开公告与固定代码身份 | 受阻 | 更早权重公开时钟未能绑定，不改已验时间 |
| 表外：[01.AI](https://huggingface.co/01-ai/Yi-9B-200K) | 03-19 的精确变更比原 03-16，对照同家族状态 | 已检查 | 不由新文件回填性能 |
| 表外：[NVIDIA GTC](https://nvidianews.nvidia.com/online-press-kit/gtc-2024-news) | 03-19/20 对照官方时区、原 Blackwell/NVLink/NIM 具名记录 | 已检查 | 仅实际技术公告 |
| 表外：[Microsoft Research](https://www.microsoft.com/en-us/research/project/llmlingua/) | 03-21 的 LLMLingua-2 与 TnT 具名关系 | 已检查 | 限该报告已查技术差额 |
| 表外：[NVIDIA Technical Blog](https://developer.nvidia.com/blog/?p=79917) | 03-22 定点 EDM2 v2 文章与 Git 路径 | 已检查 | 不重报同核心 |
| 表外：[ACL Anthology](https://aclanthology.org/) | 03-23 固定 FiD 旧正文 | 已检查 | 仅同核去重 |
| 表外：[PyTorch Dev Discuss](https://dev-discuss.pytorch.org/) | 03-23 定点 depyf 早期调试机制 | 已检查 | 复用精确差额，不重扫讨论 |
| 表外：[IEEE Micro](https://ieeexplore.ieee.org/abstract/document/10477550/authors) | 03-23 对比后来发表与更早作者文 | 已检查 | 正式出版日窗外 |
| 表外：[上海开发者大会](https://www.shanghai.gov.cn/nw4411/20240324/24342d87aa4346dabd3f3883a35edfeb.html) | [03-24 Daily](../../03/24/README.md#2-来源覆盖)对万卷、RWKV-6、Step 定点回读；前两项未识别新证据，Step 仅有现场披露 | 受阻 | 缺 Step 当时版本的原演讲技术段、作者原件或同版公开实现与可比评价 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Sakana 模型合并 v1](https://arxiv.org/html/2403.13187v1) | 2024-03-21 | 把同架构参数混合和冻结层的静态执行路径分为两个问题；3+2+2=7 | 深入完成 | 整合：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md#layer-冗余取决于干预协议) 已写入，独立 PRE/POST 通过；Ch59 不重写 |
| [Transformers v4.39.0](https://github.com/huggingface/transformers/releases/tag/v4.39.0) | 2024-03-21 | 区分真正位置所需 causal mask 和缓存可分配的形状；2+2+2=6 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) 的物理余量、有效位置和可见边界 |
| [Ray 2.10.0](https://github.com/ray-project/ray/releases/tag/ray-2.10.0) | 2024-03-22 | 待分配队列回压门不等副本并发；2+2+2=6 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#routingplacement-与-autoscaling) 已写入，独立 PRE/POST 通过；Train staging 与 Data 两处修订仅报告 |
| [SGLang 0.1.14](https://pypi.org/project/sglang/0.1.14/#files) | 2024-03-23 | 已打包 Marlin 权重的加载分派与依赖 ABI 的明确反侧；2+2+1=5 | 标准完成 | 仅报告：Ch49/Ch51 的量化消费者、观察与执行分责不变 |

## 4. 证据与知识整合

### [Sakana 模型合并 v1](https://arxiv.org/html/2403.13187v1)

§3.1 在固定架构上为权重混合设搜索变量，§3.2 则从重复的有序块表选冻结层并对跨父模型激活作比例调整；后一结果是静态执行路径，不是 MoE 或每输入动态选层。§4.1 的同基座日文数学实验固定 tokenizer、embedding 与路径端点：结合方案相较仅参数混合的模型从 7B 到 10B，MGSM-JA 从 52.0 到 55.2，而报告的通用日语均分从 70.5 到 66.2，不能当同规模净收益或全能力提升。分开保搜索预算、处理日语和末值的评估限制；不由无整模重训推出运行成本不变。[原日期与精确版本](_sources/FIRST_PASS.md#sakana模型参数混合和固定层路径)。

### [Transformers v4.39.0](https://github.com/huggingface/transformers/releases/tag/v4.39.0)

固定版 Llama 这一分支按 query 行和目标 key 范围构造遮罩，并使用本次 cache position 判断允许读取的位置；静态路径的宽是 `max_position_embeddings`，不是当前有效前缀。FlashAttention 2 有提前返回，CUDA SDPA 的全遮挡行处理在 tracing/compiling 时跳过，并没有解决所有场景的图捕获。03-23 的同族 [4.39.1](https://github.com/huggingface/transformers/pull/29389.diff) 把合并后的 padding embedding 置零；[原 LLaVA](https://github.com/huggingface/transformers/blob/v4.39.1/src/transformers/models/llava/modeling_llava.py#L449-L478)还修了历史 mask 与当前后缀的顺序，但 [LLaVA-Next](https://github.com/huggingface/transformers/blob/v4.39.1/src/transformers/models/llava_next/modeling_llava_next.py#L563-L591)仍是旧拼接，[VIP-LLaVA](https://github.com/huggingface/transformers/blob/v4.39.1/src/transformers/models/vipllava/modeling_vipllava.py#L443-L471)的相应分支从 `[B,T,D]` 的最后一维读取长度，`T != D` 即是静态反例。零和值不是通用 padding 判据，不因一个家族号推所有模型已修；现有 Ch45 背景已覆盖，无需另写。

### [Ray 2.10.0](https://github.com/ray-project/ray/releases/tag/ray-2.10.0)

确版 Router 在分配域 count 达阈值时提供回压，默认 `-1` 不限。计数覆盖上游结果依赖解析、选副本和派发，在分配域退出时归还，不等 replica 完成计算；不能将它当成副本本地的内部调度队列、全局上限或 SLO。某公开 schema 的说明复用了在跑并发文字，判据以内部配置和实际调用链为准。

针对入书差额深入到确版的三个边界：[本地 guard](https://github.com/ray-project/ray/blob/ray-2.10.0/python/ray/serve/_private/router.py#L88-L116)在增计数之前拒绝，正常或取消离开分配域均走 `finally`；[派发链](https://github.com/ray-project/ray/blob/ray-2.10.0/python/ray/serve/_private/router.py#L451-L501)返回 ref 就离开该域，在启用 handle 指标的分支用另外的 completion callback 处理在跑计数；[副本执行业务的限流入口](https://github.com/ray-project/ray/blob/ray-2.10.0/python/ray/serve/_private/replica.py#L482-L506)检查 `max_ongoing_requests`，不是 Router 配额本身。例：同一 Router 限 1 时，有一个未解析上游依赖的请求就可拒绝它的下个请求，即使副本尚未被派活。第一个请求派发成功后已归还 Router 额度，但副本仍可能忙。静态对读，不推全局之和、请求排序、所有部署默认强制相同 limiter 或性能数据。

同一版 Ray Train 的另一条原件是 [driver staging、worker working directory 与持久位置分离](https://github.com/ray-project/ray/blob/ray-2.10.0/python/ray/train/_internal/storage.py#L539-L587)。`persist_artifacts` 只按启用选项上传非空工作目录；[调用方](https://github.com/ray-project/ray/blob/ray-2.10.0/python/ray/train/_internal/session.py#L419-L436)的显式 checkpoint 复制是独立路径。不能从本地有文件推已提交或各 worker 原子可恢复；标准审阅只取职责分离，Ch35 已有，不另写。

同版 Ray Data 的两处 diff 分开处置。[#43015](https://github.com/ray-project/ray/pull/43015.diff) 在按 split 出队且该 split 的 deque 为空时，才在锁内把主队列按 FIFO 分流到各 split 的 deque；不按 split 出队的路径仍保留混合顺序。这是出队边界，不是 W06 按分片 EOF 语义的首发，也没有运行测量。[#42958](https://github.com/ray-project/ray/pull/42958.diff) 在达到 `Limit` 时标记执行停止，`completed()` 还要求算子输出读尽；逆拓扑传播只在至少一个、且全部下游依赖均已 `completed()` 时标记上游执行停止，不等于上游输出也已读尽。不推已释放引用、已取消在途 GPU 工作或任何管线都无死锁。作为同一发布下的独立子差额标准审阅，已有 Ch27 区分停止、EOF 和引用回收，这两处不另写。

### [SGLang 0.1.14](https://pypi.org/project/sglang/0.1.14/#files)

同窗无此正式 Release 对象，但官方轮件为独立可定日分发。`model_runner.py:304` 对已带 `is_marlin_format` 的 `gptq` 权重选择 `MarlinConfig`，不是新增 kernel 或所有 GPTQ 权重自动重打包；`model_runner.py:133` 只在所见环境的 FlashInfer prefill wrapper 签名有七个参数时补 `head_dim`，是 ABI 兼容，不是首次加入 FlashInfer。Anthropic Messages、Outlines 构造器分叉及参数透传是同包配套；没有安装或跨组合实测，不外推兼容矩阵和速度。[签名与 wheel](./_sources/FIRST_PASS.md#续做)。

## 5. 缺口与下一步

**本窗无可继续执行的待办。** A 的正式名录已恢复；Megatron 03-23 正式对象与 [W09 的四个机制文件](../2024-W09/_sources/EVIDENCE.md#megatron-core)逐字节相同，另记发布时间但不另列同机制。

**本窗终态保留项：** OpenReview 只待三份日报所列同身份、可定日的历史附件；xAI 更早权重可取性需要同期固定树回执；机构早期资料、NCCL/Triton 正式对象与保留范围见 §2。Step 预览只在取得[原报告的进场证据](../../03/24/README.md#5-缺口与下一步)后定点重开：当日原演讲技术材料、作者同期卡或报告，或同版可定日实现和可比评价；不以后来的正式版倒填。混元仅等用户恢复授权。保留不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：`Arendt`（非报告作者、非 Books 写入者）
结论：通过

按北京时间 03-17～03-23 核对 7/7 份已验 Daily 的对应来源窗及具名停点，复核周频机构、Release A/B 和 PyPI 的实际覆盖边界，未重扫日报全组。逐项检查四个家族：Sakana 确版静态层路径与规模／任务反退；Transformers Llama mask 与 4.39.1 的三条 LLaVA 路径；Ray Serve 入口／派发／副本的三个边界、Train staging 分责及 Data 两处原始 diff；SGLang 两个确版 wheel 的 Marlin 分派和 FlashInfer 参数边界。

分层复核三条未入表路径：Ai2 RewardBench 已由 Daily 处理，Megatron Core 03-23 正式时钟不重报 W09 同版机制，GDC Step 当时技术材料未取回，已从 03-24 Daily 继承定点重开条件。其余非关键排除未逐项重扫，不将抽检等同全量核验。Ch17 `SF-2024-ARXIV-2403-13187` 与 Ch56 `SF-2024-RAY-2-10-0-ROUTER-BACKPRESSURE` 的实际正文、相邻内容和末注均完成独立 POST。Ray Data 只作静态对读，不另入 Books。V3 结构与一致性校验通过。
