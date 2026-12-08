# Weekly Research — 2024-W04

**规范：** V3
**窗口：** 2024-01-21 ～ 2024-01-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T13:23:00+08:00

## 1. 结论

本周四个新增发布家族暴露了四种容易由“运行成功”掩盖的错误：SGLang 的未来 token 估算不能代实际 Decode 资源检查；Transformers 读到 4-bit 权重不等于拥有可解释的量化状态；DeepSpeed collective 返回不等于梯度规模正确；KServe 图已部署也不等于整个图完成了有效推理。四项均已验收（3 深入、1 标准），七份已验 Daily 只复用，不加到周级候选数里。DeepSpeed 的缩放分工融入 Ch41，其他机制已有章节覆盖。

## 2. 来源覆盖

依据：[七份 Daily 与精确窗口](../_sources/DAILY_REUSE.md#2024-w04)、[周频机构边界](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)、[Release A](../_sources/RELEASES_A.md#1-月先行核查)、[Release B](../_sources/RELEASES_B.md#2024-01)、[当窗包分发](../_sources/PYPI.md#2024-w04)。每一项只继承实查的入口，未对日报做同范围复抓。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 7/7 日报具名入口，含 [01-25 embedding 公告](../../01/26/README.md#4-证据与知识整合) | 已检查 | 推理服务能力不从服务公告外推 |
| SRC-ANTHROPIC | 4/7 已查，另 3 天部分目录可复用 | 受阻 | 以相应日报的同期 Research/News 为恢复范围 |
| SRC-GOOGLE-AI | 1/7 已查、6 天保留官方档案边界；原榜与 SpatialVLM 初稿分开 | 受阻 | 同期完整日期页及具名发布见 §5 |
| SRC-META-AI | 2/7 已查，其余继承 FAIR／工程史切片 | 受阻 | 缺同期可枚举技术目录，不补当前精选 |
| SRC-QWEN | 7/7 日报的博客与项目切片 | 已检查 | 不把 Transformers 模型注册当新权重首发 |
| SRC-DEEPSEEK | 7 日实际候选和官方仓边界，DeepSeek-Coder 同期版本 | 受阻 | 缺同期可核目录；早稿不自动拥有晚稿的 Table 7 |
| SRC-MOONSHOT | 仅复用 7 日旧站和定点记录 | 受阻 | 同期署日期的开发者/作者原件 |
| SRC-TENCENT-HUNYUAN | 继承 4 日暂停、3 日原记录不适用；本周未访问 | 受阻 | 仅用户恢复授权后定点查 |
| SRC-ZAI | 7 日具名仓和产品网页切片 | 受阻 | 同期 Research 档或具名作者稿 |
| SRC-BYTEDANCE-SEED | 7 日官方入口的实体及可见日期 | 受阻 | 未返实体或具名同期技术件 |
| SRC-BAIDU-ERNIE | 7 日官方产品/技术入口边界 | 受阻 | 可归窗的非产品技术目录 |
| SRC-XIAOMI-MIMO | 7 日沿用注册入口的 2025 公开起点 | 不适用 | 限该具体入口，不否认组织早期研究 |
| SRC-MINIMAX | 7 日可见旧站与接口，不从现产品反推 | 受阻 | 同期带日原件或可列旧档 |
| SRC-ARXIV | 7 日原历史榜及已验日期事件，继承本窗具名原榜停止位置 | 已检查 | 只覆盖日级实查主题，不用 Catchup |
| SRC-MISTRAL | release notes 01-16→02-26，News 2023-12-11→2024-02-26 | 已检查 | 窗口前后的两项不倒填 |
| SRC-AI2 | 共享 Research 可见分段与 Blog 01-16、02-01 夹界 | 已检查 | 仅已取得的标题/作者档；早期模型资产不补档 |
| SRC-BLACK-FOREST-LABS | 官网 08-01 公布机构项目与首模型套件 | 不适用 | 限该发布线，不精确推注册日 |
| SRC-PHYSICAL-INTELLIGENCE | 官研最旧 10-31 π₀，暂不能压到本窗 | 受阻 | 缺同期可定日发布或可枚举目录 |
| SRC-WORLD-LABS | 最早可见 12-02 官方原型；同期研究档未恢复 | 受阻 | 需具名原厂研究或当期目录 |
| SRC-SSI | 官网使命静态页，Updates 最早见 09-04 融资 | 受阻 | 需同期时间与原件；不扩到风险主题 |
| SRC-REFLECTION-AI | 公开卡片可见切片最早 2025-08-09 | 受阻 | 同期官方原始发布或历史切片 |
| SRC-AMI-LABS | Updates 明示 2026-03-10 Official launch | 不适用 | 不复用成员前身项目 |
| SRC-THINKING-MACHINES | 官研连接点 2025-09-10、新闻 10-01 | 受阻 | 需可定日的机构入口起点；不以较晚卡片证不存在 |
| SRC-PRIME-INTELLECT | 官网最早可见 04-23，实际 2024 五项中的本窗前段不可见 | 受阻 | 需带日期的同期原件或目录 |
| SRC-SAKANA-AI | 英日同页的 01-16 与后续技术稿夹界，Funding 不入 | 已检查 | 只覆盖注册官方可见目录 |
| SRC-RECURSIVE | 官原始公开启动与首技术线在 2026 | 不适用 | 只结算该公开发布线 |
| SRC-MIND-LAB | Updates 止于 2025-12-01 Introducing Mind Lab | 不适用 | 限该自报研究线，不裁定母机构前史 |
| SRC-SAND-AI | Research 止于 2025-04-21 的三项，原仓 Release 同查 | 受阻 | 需同期研究原件或可定日 Release |
| SRC-EVERMIND | 官页混排，早到 2025-11-18 EverMemModel | 受阻 | 同期具名作品或机构档 |
| SRC-METR | Research 的 2023-07-31→02-29 夹界，限一般评估范围 | 已检查 | 非操作性范围；不把后来协议当旧规范 |
| SRC-PYTORCH | 正式 2.1.2→2.2.0 夹界；两端均窗外 | 已检查 | 不结算主线日常提交 |
| SRC-MEGATRON-LM | 正式 core_v0.4.0→core_v0.5.0 档；窗内无包时钟 | 已检查 | 仅官方对象与共享分发 |
| SRC-DEEPSPEED | [v0.13.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.13.1) 北京 01-24；对照上一版和 #4957 | 已检查 | 不用主线合并时间替正式发行 |
| SRC-VERL | 正式列表触底于 11-01 的 v0.1rc；本窗无可见包 | 已检查 | 不说明未公开的活动 |
| SRC-VLLM | 0.2.7→0.3.0 夹界，分别是 01-04、01-31 | 已检查 | 限正式发行与包，不扫仓 |
| SRC-SGLANG | 0.1.6 Release 与 0.1.6→0.1.7→0.1.9 官方 wheel 源码差分已固定 | 已检查 | 0.1.9 的时钟是包分发，不作主线合入或正式对象声明 |
| SRC-TRITON-LANGUAGE | PyPI 2.2.0 01-10 窗外，GitHub Release 列表底 2025 | 受阻 | 缺可定位的旧 tag／正式发布档 |
| SRC-FLASHINFER | 正式对象最早 v0.0.1 在 02-01，官方介绍 02-02 | 已检查 | 不等 Git 初始化或全部实验起点 |
| SRC-NCCL | NVIDIA 历史说明档、包时钟；具名旧 Release API 限流 | 受阻 | [正常恢复界线](../_sources/RELEASES_B.md#nccl-旧档与受阻)，日期证据不作报告正向断言 |
| SRC-HF-TRANSFORMERS | 4.37.0 与 4.37.1 Release 和包时钟；后者导入兼容跟进 | 已检查 | 固定确版，不从新知识回填 |
| SRC-KSERVE | rc1 确版、与 stable 以及已有 v0.12.0-rc0 分开 | 已检查 | RC 不等正式稳定 |
| SRC-RAY | 2.9.1 正式与包均在 01-19；下一实际 2.9.2 见 B/PyPI 月切片 | 已检查 | 只按发布清单，不扫提交 |
| SRC-MCP | 规范和 SDK 官方对象跨界，公开项目到本年末 | 不适用 | 限注册协议，早期工具接口不等 MCP |
| SRC-OPENREVIEW | [定点复用](_sources/EVIDENCE.md#日报具体复用与限定)：日报日期 01-23～25 保有原件缺口，01-26～27 具名 LRR／DSnoT 已处置 | 受阻 | 论坛只能闭其时所见，不补早版公开时刻，不重扫会议 |
| SRC-LLAMA-CPP | 日报日期 01-22、23、25 三个实触发，#5041/#5047/#5050 与后续 #5060、#5100 合入分别复用 | 已检查 | 只看原主线和精确补丁，#5060 合入不回填为更早首次公开 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SGLang v0.1.6](https://github.com/sgl-project/sglang/releases/tag/v0.1.6) | 2024-01-21 | Decode 当步容量检查及 retract；编译缓存与请求状态分离；2+2+2=6 | 深入完成 | 已有覆盖：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md#structured-generation-也是-runtime-state) 的 runtime state、约束编译与请求进度 |
| [Transformers v4.37.0](https://github.com/huggingface/transformers/releases/tag/v4.37.0) | 2024-01-22 | 4-bit 序列化状态的消费契约；提示词候选生成与验证分离；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-MODEL-REGISTRY` [Ch59](../../../../books/part-06-ai-infrastructure/59-model-registry.md#producer-provenance-与-consumer-compatibility-evidence-不能由一张-model-card-混代) 的生产与消费证据；解码不重复改 Ch48 |
| [DeepSpeed v0.13.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.13.1) | 2024-01-24 | 将混合专家梯度桶的除法固定于正确组和单个边界；3+2+2=7 | 深入完成 | 整合：`TRAIN-DEEPSPEED` [Ch41 的归一化段](../../../../books/part-04-training-system/41-deepspeed.md#batch-invariant-必须显式推导)，独立 PRE、实际写入及非作者 POST 均已完成 |
| [KServe v0.12.0-rc1](https://github.com/kserve/kserve/releases/tag/v0.12.0-rc1) | 2024-01-27 | 图路由器可由 Deployment 与 Service 承载；RC readiness 检查不能代表图已可用；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-KSERVE` [Ch61 的图发布契约](../../../../books/part-06-ai-infrastructure/61-kserve.md#多模型依赖还需要一份可发布的计算图契约)及[就绪资格](../../../../books/part-06-ai-infrastructure/61-kserve.md#readiness-不是进程存活) |

## 4. 证据与知识整合

### [SGLang v0.1.6](https://github.com/sgl-project/sglang/releases/tag/v0.1.6)

[#36](https://github.com/sgl-project/sglang/pull/36.diff) 在 Decode 前先检查空闲与可返还 slot，必要时释放选择的运行中请求并放回队列；撤回会清空该请求的 `output_ids`，不能称为无损暂停。它不扩展 KV 或改写采样算法，容量补救仍要付再次处理的成本。#63 的正则及 tokenizer 词表决定 FSM 的编译输入；编译结果复用并不等于复用请求已经走到的状态。01-24 公开的 0.1.9 包为同族兼容演进，不重复评分：Extend 重算片段可返回逐位置的 prompt logprob 和归一化摘要。已有 K/V 不会直接还原未保存的逐位置观测，不能把这条局部返回承诺为完整 prompt 或所有生成 token 的概率，更不推出时延承诺。[确版、0.1.7 排除与边界](_sources/EVIDENCE.md#sglang)。

### [Transformers v4.37.0](https://github.com/huggingface/transformers/releases/tag/v4.37.0)

固定版 [4-bit loader](https://github.com/huggingface/transformers/blob/v4.37.0/src/transformers/modeling_utils.py#L809-L824) 按参数读取 FP4/NF4 状态及关联张量，而非只取裸量化数据；消费端还核存储 dtype 与依赖版本。只有这个 producer–consumer 路径得到确认，不等数值回归或跨 backend 可移植。提示词匹配可以提供候选，但仍由同版模型生成路径验证；候选来源与验证算法是两份契约。v4.37.1 只是另一项导入兼容边界，不增列家族。[固定代码与邻接](_sources/EVIDENCE.md#transformers)。

### [DeepSpeed v0.13.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.13.1)

在此 ZeRO-1/2 实现里，混合桶的入口已按每个参数所在组做归一化，下层在旧版又对带 MoE 的桶按 group world size / sequence-parallel size 缩放。懂得“用哪个 collective”不足够：入口与 helper 分工必须让同一缩放只应用一次。修复剥离重复缩放，不改变 collective 或 loss 公式；只能推出此处数学边界修正，不能推训练一定收敛或单步更快。[前后版本与补丁](_sources/EVIDENCE.md#deepspeed)。

### [KServe v0.12.0-rc1](https://github.com/kserve/kserve/releases/tag/v0.12.0-rc1)

[#3199](https://github.com/kserve/kserve/pull/3199.diff) 让 InferenceGraph 的路由器可由 Deployment 和 Service 承载，不是把计算图的每个节点转成 Deployment。这个 RC 的[确版条件路径](https://github.com/kserve/kserve/blob/v0.12.0-rc1/pkg/controller/v1alpha1/inferencegraph/raw_ig.go#L169-L184)只看条件类型是否为 `DeploymentAvailable`，未核 `Status=True` 就可以传播 URL 并写图 Ready。这里既不能用图 Ready 代 Deployment 真正就绪，也不能用对象可部署性代端到端图推理正确。#3371 是同时期资产装载默认值的变化，不作图语义上的第二个家族。[对象与状态路径](_sources/EVIDENCE.md#kserve)。

### 跨日复用

[TetriInfer/CaraServe](../../01/24/README.md#4-证据与知识整合) 的预算/Adapter 放置与 SGLang 当前步资源观察是两层决策：前者决定位置与准入，后者处理已经分配的具体执行。因此系统既要看预测余量，也要有实际不足的撤回机制；两类实验性能不可拼接。

## 5. 缺口与下一步

**本窗终态保留项：** 日级已独立隔离的来源与具体恢复条件由 [01-22](../../01/22/README.md#5-缺口与下一步)、[01-23](../../01/23/README.md#5-缺口与下一步)、[01-24](../../01/24/README.md#5-缺口与下一步)、[01-25](../../01/25/README.md#5-缺口与下一步)、[01-26](../../01/26/README.md#5-缺口与下一步)、[01-27](../../01/27/README.md#5-缺口与下一步)、[01-28](../../01/28/README.md#5-缺口与下一步) 原记录维持。SpatialVLM 的早期可见性需同期原件，AgentBoard 的早期性能差额需同任务固定配置；不修订日期、不重试验证页。无法取回的周频早期档案只在取得所列机构同期技术页或明确起点时定点重开；NCCL 旧正式对象按 [既定入口](../_sources/RELEASES_B.md#nccl-旧档与受阻) 恢复，混元等用户授权。上述保留均不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：Mencius（非本周作者、非 Ch41 新段作者）

结论：通过

逐份核对 01-22～28 的七份 Daily 与原窗口、通过回执及已隔离事项；核实 14 个每日源、29 个周频源和 2 个触发源的真实范围，其中 18 已检查、21 受阻、6 不适用。四个新增家族逐项对读，特别核查 SGLang 撤回及旧版本 logprob 口径、DeepSpeed 的确版归约 helper、KServe 真实条件判断和 Transformers 量化装载与候选验证边界。复核指出的 #27751／#27775 归因已修正，并定点回读通过。Ch41 新段、相邻段与章末注均已实际 POST，未运行历史 GPU 回归。

分层抽核 9 组代表不另收项：PyTorch、vLLM、FlashInfer、KServe 邻版、BFL 晚出的公开线、SGLang 0.1.7、Transformers 4.37.1、普通模型注册、llama.cpp #5060。保留 §5 的具体恢复界线，不把隔离写成遗漏为零。V3 和本地链接仅作一致性检查。
