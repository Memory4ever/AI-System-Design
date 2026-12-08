# 2024-W09 定点证据与 Books 写前协调

## 窗与停位

材料窗为北京时间 02-25 到 03-02（UTC 半开区间 `[2024-02-24T16:00:00Z, 2024-03-02T16:00:00Z)`），汇编在 03-03。七日报告头与 §6 分开核对，按 02-26/27/28/29、03-01/02/03 的报告顺序分别消费 02-25/26/27/28/29、03-01/02 公告窗，原判定退出和书稿回执均不复制成周级新增。非 arXiv 检查继承原报告 §2/§5 的实际入口和恢复条件；未重扫 Daily、未用 Catchup、未访问暂停来源。

依据是 [W09 日级复用](../../_sources/DAILY_REUSE.md#2024-w09)、[机构账](../../_sources/INSTITUTIONS.md)、[工程 A](../../_sources/RELEASES_A.md)、[工程 B](../../_sources/RELEASES_B.md) 和 [W09 PyPI](../../_sources/PYPI.md#2024-w09)。按项目名、确版、具名 PR 和潜在同族在这七份报告中定点核对：Mistral API、METR task standard、Megatron wheel、KServe 稳定差额、HF #29285、vLLM guided 未在日报候选中找到；TensorRT-LLM 只在 03-02 Daily 的日期边界出现，故周级恢复当窗版本。

首批作者提交：Mistral、KServe、METR、Transformers、vLLM；代表关闭是 DeepSpeed 0.13.4、窗外的 Transformers 4.38.0 旧能力、Megatron 三月正式对象不倒填。补充批：Megatron 的二月 wheel（获得可验证的两版分发原件）及 TensorRT-LLM（Daily 邻日发布信号在周窗）。第一次草稿时未收到独立首批准入回执。草稿落盘后、写 Books 前，主协调实际复核并通过 Megatron、Transformers 两项准入及逐项 PRE：前者重取 CP310 wheel 核 SHA 和真实 gather/reduce-scatter 链，后者核 #29285 的旧 `.float()`、关闭 autocast 的计算区与返回 dtype。同时授 Ch13/Ch21 各自窄位。其余五项实际复核发生在此之后，见下节；不回填早期回执。

## 独立候选阶段复核

主协调（非作者）在两处实际 POST 之后追加另外五项的真实原件复核。七候选阶段 7/7 通过；五项的已有覆盖/仅报告和两项 Books 整合均确认。不倒填初稿、不移 Daily 日期、不代工程 A 覆盖和整周验收。

- Mistral：02-26 Small/Large 的两个接口分开，无 effect 执行结论。
- KServe：固定 v0.12.0 L274/L316 的创建门与 status 赋值独立，旧对象不由该开关清除。
- METR：只取任务定义与可移植评估接口，适配依赖 runner；不纳有害任务或操作。
- TensorRT-LLM：v0.8.0 确版文档 Chunked Context 小节的 enable 前置条件及非末片 page 约束成立。
- vLLM：v0.3.3 chat/completion 两个请求类型的互斥字段和实际实验引导消费成立，不授工具安全。

| 事件对象 | 实查的原时间与北京时间 | 关系 |
| --- | --- | --- |
| [KServe v0.12.0-rc1](https://github.com/kserve/kserve/releases/tag/v0.12.0-rc1) | `2024-01-27T14:10:34Z` → 01-27 | W04 对照，非 W09 |
| [KServe v0.12.0 release](https://github.com/kserve/kserve/releases/tag/v0.12.0) / [包](https://pypi.org/pypi/kserve/0.12.0/json) | `2024-02-25T17:17:59Z` / `2024-02-25T17:18:23.673262Z` → 02-26 | stable 与包是两时钟，一个家族 |
| [Megatron Core 0.5.0 包](https://pypi.org/pypi/megatron-core/0.5.0/json) / [正式对象](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.5.0) | 最早包 `2024-02-25T21:48:43.152963Z` → 02-26 / `2024-03-22T16:44:29Z` → 03-23 | 二月下载实包，只核包内行为；不按三月正文反推包 |
| [DeepSpeed v0.13.4 release](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.13.4) / [包](https://pypi.org/pypi/deepspeed/0.13.4/json) | `2024-02-26T23:52:05Z` / `2024-02-26T23:53:30.430494Z` → 02-27 | 关闭 |
| [TensorRT-LLM v0.8.0 release](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.8.0) / [公告](https://github.com/NVIDIA/TensorRT-LLM/discussions/1193) | `2024-02-29T09:54:49Z` / `2024-02-29T09:54:50Z` → 02-29 | 同一次官方事件的秒级差，非额外版本 |
| [Transformers v4.38.2 release](https://github.com/huggingface/transformers/releases/tag/v4.38.2) / [包](https://pypi.org/pypi/transformers/4.38.2/json) | `2024-03-01T03:24:28Z` / `2024-03-01T03:24:16.271123Z` → 03-01 | 分开桶时钟，一个家族 |
| [vLLM v0.3.3 release](https://github.com/vllm-project/vllm/releases/tag/v0.3.3) / [包](https://pypi.org/pypi/vllm/0.3.3/json) | `2024-03-01T20:58:44Z` / `2024-03-01T22:41:10.059631Z` → 03-02 | 不按 UTC 页面日期写成北京 03-01 |

## 工程 A 正式对象恢复

复核[共享实际清单](../../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)：同一官方公开 API 恢复后，七源实取 9 页，全年目标周窗 85 个对象。W09 两条正式记录就是上表的 DeepSpeed v0.13.4（ID `143720493`，02-27，排除理由见下）和 vLLM v0.3.3（ID `144459643`，03-02，沿用原准入）。SGLang p1 为末页，本窗 0 个正式对象，独立 PyPI 账亦为 0。未重发年度查询，不新增、重排或重评分候选；Megatron 的二月 wheel 不按三月正式对象改日。Triton 裸 tag 与 NCCL 旧档不是本次清单恢复范围。

## Mistral

[02-26 工具/JSON](https://docs.mistral.ai/resources/release-note/2024-02-26-function-calling-and-json-mode)（网页 L63–70）明确初始只 Small/Large；[同日端点](https://docs.mistral.ai/resources/release-note/2024-02-26-mistral-large-and-mistral-small-api-endpoints)区分 `mistral-small-latest`、`mistral-large-latest` 滚动 alias 和已版本化对象，同页旧 open 模型名迁移不作额外机制。[03-28](https://docs.mistral.ai/resources/release-notes/2024-03-28-json-mode-available-for-all-models) 扩的是 JSON mode 模型面，不证明工具调用同步扩围或 schema 级适配。当期契约没有披露解码器、全部语法的一致性承诺、跨 SDK 兼容或授权；格式/合规/效果判断归应用不同阶段。对读 Ch78 L32–52 的 proposal → policy → effect，以及 L94 的 schema validation / authorization / effect commit；Ch59 的制品版本管理并非本次材料要增加的所有者。

## KServe

固定 [RC1 L267–319](https://github.com/kserve/kserve/blob/v0.12.0-rc1/pkg/controller/v1beta1/inferenceservice/reconcilers/ingress/kube_ingress_reconciler.go#L267-L319) / [stable L267–319](https://github.com/kserve/kserve/blob/v0.12.0/pkg/controller/v1beta1/inferenceservice/reconcilers/ingress/kube_ingress_reconciler.go#L267-L319)，前者 L274 只验 `!isInternal`，后者追加 `!DisableIngressCreation`；两版随后都分别写 status URL/Address/IngressReady。固定 [stable 配置 L239–270](https://github.com/kserve/kserve/blob/v0.12.0/config/configmap/inferenceservice.yaml#L239-L270) 显示默认 false。 [#3436 review](https://github.com/kserve/kserve/pull/3436) 关于开关反向切换的不对称与旧 Ingress 留存是代码边界，不宣称实际所有集群表现相同。真正停用旧路由须另核对象和入口路径，不能以状态字段签发撤回；未部署。

对照 [RC1 ConfigMap](https://github.com/kserve/kserve/blob/v0.12.0-rc1/config/configmap/inferenceservice.yaml#L94-L103) 与 stable：两者公开文件都已有 direct PVC true 片段（同文件也有 false 片段，不能概括所有分发模板或集群状态）；#3371 不当作 W09 首发。#3334、#3199 图分支按 W04 记录夹界；稳定 notes 的附加 HF runtime、可选 vLLM 后端不因此养出第二个机制，也不证明默认用 vLLM。Ch61 L122–144 现有 applied config 与 observed workload/route 及 eligibility，L152–167 已具体要求路由真实生效/撤回；W09 是有价值的固定反例但不新增 owner 规则。

## Megatron Core

PyPI [0.5.0 CP310 文件](https://files.pythonhosted.org/packages/a8/42/6a79769dfff860cae991f41bbf8d61ff1cf35de62b4f8e52cdb9037b4fad/megatron_core-0.5.0-cp310-cp310-manylinux_2_17_x86_64.manylinux2014_x86_64.whl)（SHA-256 `950f35ec5b8a3eea3578b7acf6d06f89d864f9751743b59c9480f797853eb333`）和 [0.4.0 CP310 文件](https://files.pythonhosted.org/packages/d1/29/ac4639a955b313d3eb336ca8d7a8491bbac7f737525a386162051ec9a43a/megatron_core-0.4.0-cp310-cp310-manylinux2014_x86_64.whl)（`4d1bdeb7d3f17d3e81a586782ca72f81bc03e1493fb97803bfaf619b87a23871`）。两份 zip 原 bytes 的 SHA-256 实算匹配各自发布页；用 `zipfile` 只读 .py，未安装、导入或运行 wheel。0.4.0 不含这个 `megatron/core/transformer/moe/` 模块树；不推同名项目此前没有 MoE。

0.5.0 的 `megatron/core/transformer/moe/moe_layer.py` L55–80 实连 TopKRouter → MoEDroplessTokenDispatcher → GroupedMLP/SequentialMLP → unpermutation。该目录的 `token_dispatcher.py` L100–160 跨设备条件是 sequence parallel 或 EP>1：先 gather hidden states/indices，按本地专家 id 过滤，k>1 还 gather 对应权重，按专家排序得到执行批。L196–235 逆置换，k>1 先加权，通过原 token 映射 scatter-add 到组范围缓冲，再 reduce-scatter。同一 wheel 的 `megatron/core/tensor_parallel/mappings.py` L132–162、L293–317、L353–357 实际落到 tensor-and-expert group 的 `_all_gather_base` / `_reduce_scatter_base`。只取所见分支，不推每种 dtype、组合、设备测量。组范围状态与返回缓冲、排序与通信是正成本；按目标路由的 All-to-All 仍是同一逻辑的另一物理实现，不能靠 wheel 推性能优劣。

### Ch21 写前协调

唯一 owner：`MODEL-MOE`。现 [Ch21 L171 后](../../../../../books/part-02-model/21-moe.md#L171) 标题问“为什么需要 All-to-All”，紧邻图说明这是 dispatch→本地专家→return 的一种走法；L187 对原 token/expert/slot/权重的保持正确，后文 Combine 也正确。此处确版反例纠正的是通信选择，不挪动路由公式、Grouped GEMM 或后文 ExFlow。提案：只把标题换为「Expert Parallelism 如何派发并恢复 Token」（若 repo 有旧标题锚引用则保持标题、改用直接正文限定）；把首段末句换为「系统必须把每条路由交给拥有目标 expert 的设备，但 All-to-All 不是唯一的通信方式；按 destination 排列并发送是其中一条路径。」保留其原图，并在图后、逻辑形状段之前只增下列一段：

> 另一条路径先把 token 与路由信息汇集到并行组内，各 rank 只筛选落到本地 expert 的分配；专家计算后，按原 token 索引累加局部贡献，再 reduce-scatter 回 token 原分片。对 Top-K 的多路分配，应先用对应权重加权再合并。Megatron Core 0.5.0 的确版 wheel 给出这一边界：它用组范围的状态复制与合并缓冲换掉按目标发送的两段 All-to-All，不消除排序、通信和热点专家压力。保留按目标发送作为另一有效选择，按组规模、活跃分配与物理拓扑衡量数据量、缓冲和长尾，不从 collective 名字推断吞吐。

**实际写入与 POST：** 主协调独立 C/PRE 与窄位授权后，已保存 [标题/首段](../../../../../books/part-02-model/21-moe.md#L173)、[新增正文](../../../../../books/part-02-model/21-moe.md#L186) 和[末注](../../../../../books/part-02-model/21-moe.md#L1387)。主协调（非作者）实际回读落盘正文和直接两侧，POST 通过：旧 A2A 图、route slot 与公式均保留，新增只限 SP/EP>1 确版分支，已有 Tutel 段不变。不授整周通过。

**旧锚定点复校：** 随后全仓核出历史记录仍引用旧锚；已在新标题前补回[兼容锚](../../../../../books/part-02-model/21-moe.md#expert-parallelism-为什么需要-all-to-all)，本地核对 5 个文件中的 6 处旧引用均解析到该唯一锚点。主协调已实际看到落盘锚点并确认通过。标题、正文及历史记录不变。

**W12 去重交接（不改 W12）：** 03-23 是同号 [GitHub 正式对象](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.5.0)，不是分发包日期。将上列已验 CP310 wheel 内四文件，与固定 tag `core_v0.5.0` 同路径逐字节对比，相同：[`moe_layer.py`](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.5.0/megatron/core/transformer/moe/moe_layer.py) SHA-256 `3d0e4fef40f023dc2fc50bf3515ad7155f3e048d8d1553e5ac69b489d6940790`；[`token_dispatcher.py`](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.5.0/megatron/core/transformer/moe/token_dispatcher.py) `705767db08b41d7e53cc69656c3cf4bf4553e1b211a46c89e055885cdf550664`；[`router.py`](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.5.0/megatron/core/transformer/moe/router.py) `9f4c9beb11a2d65d77c07ddfa7ca19beaf18cb5ed62b041a51843dd79e3f824c`；[`mappings.py`](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.5.0/megatron/core/tensor_parallel/mappings.py) `eed6bd47336ab32abc10b7230e34658728f4a47ebf8d1922373526b4bacbaddd`。因此上述 router/dispatch/return 机制在 W12 只登记正式公布时钟，不重报或重评分；未把四文件相同扩大成整 wheel/源码树或针对其他功能完全等价。

## METR

[原始发布日期与开头说明](https://metr.org/blog/2024-02-29-metr-task-standard/)（网页当期日期及一般接口；不采任务例子、操作过程、权限部署配置或风险能力结论）。任务定义、环境及可选判分能跨 runner 发布，runner 仍负责如何实际执行并验证兼容；不同环境、适配、预算或 scorer 的数不能由于包名相同而对比。只证明 02-29 公开的边界，未把当前 GitHub 规范等同当期格式或验现行 callable 签名。Ch66 L101–133 已将 EvalSpec（人口、scorer、阈值等）与执行及判分分开，L134–153 包含 protocol adapter、runtime 与环境版本；不再在 Ch84 复制平台的评估契约。

## TensorRT-LLM

[03-02 Daily §2](../../../03/02/README.md#2-来源覆盖)拒绝把 02-29 公告放进 03-01 日窗是正确的，但其时间确落周窗；未改日报，也不把同秒附近两个官方对象加成两个家族。[v0.8.0 固定文档 L144–153](https://github.com/NVIDIA/TensorRT-LLM/blob/v0.8.0/docs/source/gpt_attention.md#L144-L153) 的非末片整页条件、paged FMHA KV 要求及与 generation 混批是核心；[v0.7.1 同路径](https://github.com/NVIDIA/TensorRT-LLM/blob/v0.7.1/docs/source/gpt_attention.md) 对照没有该小节。[v0.9.0 后续正式说明](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.9.0) 是 KV reuse 同时支持、Medusa IFB 后出的对照，不以现行产品矩阵倒推 0.8。0.8 只提供可能的吞吐方向，没有可用于接受的同 SLA/服务预算对照；切得更小也需按预算测 TTFT/TPOT。Ch56 L168 的物理页/调度预算已有调度原则；历史版本的开关和组合限制仅作报告，Ch49 不另加同机制。

## Transformers

[#29285 改动](https://github.com/huggingface/transformers/pull/29285/files) Gemma 约 L246–254、Llama 约 L293–307；精确 [Llama v4.38.2 L134–146](https://github.com/huggingface/transformers/blob/v4.38.2/src/transformers/models/llama/modeling_llama.py#L134-L146) 和 [Gemma v4.38.2 L110–122](https://github.com/huggingface/transformers/blob/v4.38.2/src/transformers/models/gemma/modeling_gemma.py#L110-L122)。[Llama v4.38.1 L124–129](https://github.com/huggingface/transformers/blob/v4.38.1/src/transformers/models/llama/modeling_llama.py#L124-L129) 和 [Gemma v4.38.1 L111–115](https://github.com/huggingface/transformers/blob/v4.38.1/src/transformers/models/gemma/modeling_gemma.py#L111-L115) 的 operands 已显式 float、调用环境仍可再降低 eligible matmul 的精度；新区域关闭该设备 autocast 后再计算频率、相位与 cos/sin，最后在返回处转回 `x.dtype`。不推底层所有 matmul 精度选项、消除已发生的源输入舍入、后续旋转、模型更长上下文能力或端到端准确率。同 PR 的 Gemma LM logits.float 不与 RoPE 合成整个模型的 dtype 合同；v4.38.0 的 cache 能力与 #29241 其他存储变化不重列。

### Ch13 写前协调

唯一 owner：`MODEL-POSITION-ENCODING`。核 [Ch13 L378–384](../../../../../books/part-02-model/13-position-encoding.md#L378) 两侧：“数学对称与数值位置泄漏”讨论理想/有限精度差别，已有共同平移及 BF16 储存反侧；尚未指出相位和三角函数的局部执行精度不能由输入 dtype 或返回 dtype 判定。拟在现有“RoPE 有一个直接的数值检验”段之前加入下面一段，保留该段和后一小节内容：

> 位置误差可先出现在相位生成，而不只发生在旋转后的 Q/K。混合精度下，只把频率和位置张量转成 FP32，不保证随后矩阵乘法仍在 FP32 执行。Transformers v4.38.2 的 Llama/Gemma 路径在关闭 autocast 的局部计算中生成相位及 sin/cos，最后才把二者转回模型输入 dtype。验收时分开查相位计算和返回后的低精度旋转；前者修复不能消除后者的舍入，也不证明长上下文任务质量。

**实际写入与 POST：** 主协调独立 C/PRE 与窄位授权后，已保存 [Ch13 单段](../../../../../books/part-02-model/13-position-encoding.md#L382) 和[末注](../../../../../books/part-02-model/13-position-encoding.md#L494)。主协调（非作者）实际回读落盘正文和直接两侧，POST 通过：保留原代数与同 mask 的共同平移检验，不承诺消除返回后 BF16 舍入。未改既有 Review note，未跑历史数值回归；不授整周通过。

## vLLM

实读 v0.3.2 的同名 `protocol.py` / `serving_chat.py` / `serving_completion.py`，对照 [v0.3.3 protocol](https://github.com/vllm-project/vllm/blob/v0.3.3/vllm/entrypoints/openai/protocol.py#L89-L148)（completion 同类字段 L183–L185，互斥 L232–L242）、[chat](https://github.com/vllm-project/vllm/blob/v0.3.3/vllm/entrypoints/openai/serving_chat.py#L61-L75)、[completion](https://github.com/vllm-project/vllm/blob/v0.3.3/vllm/entrypoints/openai/serving_completion.py#L284-L298)。固定消费点传 engine tokenizer 给 [logits processor 工厂](https://github.com/vllm-project/vllm/blob/v0.3.3/vllm/model_executor/guided_decoding.py#L24-L99)，把返回对象挂到本次 sampling params；choice 在工厂内转为经转义的 regex 选项，失败能作为请求校验错误，不是“先照常生成、最后修 JSON”。只采用这次实验性 server 接口，不推任意 guide 组合或各格式覆盖与性能；Ch51 L190–206 已有 per-request constraint state、逐 token 过滤 vs 事后校验、前处理成本。

## 代表关闭与触发停点

- [DeepSpeed v0.13.4](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.13.4)：正式 notes 的 #5194 是 Ninja 默认构建开关，#5191 是 debug/实验后端，#5181 CPUAdam 是文档；不是本周新 optimizer/ZeRO 运行契约。发布号不自动准入。
- vLLM 同版 [#3007](https://github.com/vllm-project/vllm/pull/3007.diff) 的 patch 测试给 prefix prefill 单独的 query-head、KV-head 形状，属于既有 cache 路径的模型/头布局兼容证据，不另计新 cache 策略或 prefix 机制；同版 Marlin 是既有 Int4 GPTQ kernel 的接入线索，不从 release 摘要推新量化机制或通用提速。
- 会议录和模型支持标签只作身份层：USENIX 的 MegaScale 定点同族与 FAST ’24 panel 停点沿用原报告；只恢复 TensorRT-LLM 的具名周内 0.8.0，不开旧全版本列表。v0.8.0 的其他项目支持、常规量化矩阵等不自动产生独立候选。
- FlashInfer 02-16/03-08、Ray 02-23/03-22 只作工程 B 时间边界；MCP 的晚出官方规范/SDK 并非旧工具 API 证据。工程 A 已按上方恢复清单核对；NCCL 旧 Release 的既有 403 仍沿原恢复点，不换凭证或替代通道重试，不据后出说明证明窗内“零”。
- 按需其余未见新增触发：MLCommons、CRFM/HELM、LM Evaluation Harness、MLSys、JAX、TorchTitan、Kubeflow、llm-d、Gateway Inference Extension、Kueue、DeepEP、DeepGEMM、A2A。METR task standard 不触发别的 harness 版本；KServe 自身 raw Ingress 不触发 Gateway 扩展；Megatron 旧通信路径不触发后出的 DeepEP。
