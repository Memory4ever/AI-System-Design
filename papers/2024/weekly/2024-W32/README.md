# Weekly Research — 2024-W32

**规范：** V3
**窗口：** 2024-08-04 ～ 2024-08-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T15:02:24+08:00

## 1. 结论

本次五家族经独立复核分开了服务入口与执行进程、按层搬运与缓存有效性、FP8 KV 存储与 attention 执行、模型原生 latent 与运行时物理布局，以及客户端流式包装与真正的协议。书中已有相应设计主线，这些确版优先作为历史实例；整周已独立验收。

## 2. 来源覆盖

[08-05 至 08-11 七份 Daily](../_sources/DAILY_REUSE.md#2024-w32)分别核到完成及独立通过，来源日依次为 08-04 至 08-10；[日级触发](../_sources/DAILY_TRIGGERS.md)与原 §5 仍保留。不重扫每日源。周频复用[机构账](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)、[Release A](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[Release B](../_sources/RELEASES_B.md#全年-github-release-时钟索引)、[具名 spotcheck](../_sources/LATER_RELEASE_SPOTCHECKS.md#w32transformers-v4440)与[包账](../_sources/PYPI.md#2024-w32)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 7/7 原日查过 | 已检查 | 限所见日级切片 |
| SRC-ANTHROPIC | 2/7 原日查过；缺档日沿用原停点 | 受阻 | 同窗原件和重开条件见相应 Daily §5 |
| SRC-GOOGLE-AI | 6/7 原日查过；缺档日沿用原停点 | 受阻 | 同窗原件和重开条件见相应 Daily §5 |
| SRC-META-AI | 7/7 原日查过 | 已检查 | 限所见日级切片 |
| SRC-QWEN | 7/7 原日查过 | 已检查 | 限所见日级切片 |
| SRC-DEEPSEEK | 7/7 原日查过 | 已检查 | 限所见日级切片 |
| SRC-MOONSHOT | 7/7 原日查过 | 已检查 | 限所见日级切片 |
| SRC-TENCENT-HUNYUAN | 七日暂停，不访问 | 受阻 | 仅明确用户授权 |
| SRC-ZAI | 2/7 原日查过；缺档日沿用原停点 | 受阻 | 同窗原件和重开条件见相应 Daily §5 |
| SRC-BYTEDANCE-SEED | 1/7 原日查过；缺档日沿用原停点 | 受阻 | 同窗原件和重开条件见相应 Daily §5 |
| SRC-BAIDU-ERNIE | 2/7 原日查过；缺档日沿用原停点 | 受阻 | 同窗原件和重开条件见相应 Daily §5 |
| SRC-MINIMAX | 2/7 原日查过；缺档日沿用原停点 | 受阻 | 同窗原件和重开条件见相应 Daily §5 |
| SRC-ARXIV | 7/7 原日查过 | 已检查 | 限所见日级切片 |
| SRC-XIAOMI-MIMO | 指定公开研究线晚于本窗 | 不适用 | 限该项目 |
| SRC-MISTRAL | 08-07 官方托管微调范围补充、早期 Agents、公示 SDK 1.0 | 已检查 | SDK 以固定迁移文档核；训练/服务扩展不重报为新机制 |
| SRC-AI2 | Research 页到 2023 年底及 Papers 主题截面 | 已检查 | 年度归档／索引不替确日 |
| SRC-BLACK-FOREST-LABS | 08-01 FLUX.1 已在前窗；本窗没有共享档所列具名技术发布 | 已检查 | 仅已查官网切片，不扩模型仓 |
| SRC-PHYSICAL-INTELLIGENCE | 可见 Research 最早 10-31 | 受阻 | 同期官方目录或当周具名原件 |
| SRC-WORLD-LABS | 最早可见机构技术原型 12-02 | 受阻 | 更早同期机构原件 |
| SRC-SSI | 官网使命和 09-04 条目，未取早期技术档 | 受阻 | 具名同窗技术原件，限安全范围 |
| SRC-REFLECTION-AI | 可见 Blog 最早到 2025-08-09 | 受阻 | 同期官方档 |
| SRC-AMI-LABS | 官方公开启动 2026-03-10 | 不适用 | 限此项目 |
| SRC-THINKING-MACHINES | Connectionism 与 News 最早为 2025 | 受阻 | 同窗官方公开材料 |
| SRC-PRIME-INTELLECT | 07-11 OpenDiLoCo、10-11 后续具名条目夹界 | 已检查 | 不以晚出资料补本周 |
| SRC-SAKANA-AI | 08-02 EvoVLM-JP 早于本窗，对照原博客日期 | 已检查 | 仅同核去重 |
| SRC-RECURSIVE | 正式公开线始于 2026 | 不适用 | 不以前身替代 |
| SRC-MIND-LAB | 该研究线原始介绍为 2025-12-01 | 不适用 | 不查母机构历史 |
| SRC-SAND-AI | 官方 Research 可见始于 2025-04-21 | 受阻 | 同期可定日官方研究原件 |
| SRC-EVERMIND | 博客可见最早到 2025-11-18 | 受阻 | 同机构同期研究原件 |
| SRC-METR | 已查目录 02-29 前后夹界及后续 2024 普通评估原件 | 已检查 | 只采普通评估；范围外材料不打开 |
| SRC-PYTORCH | A 本窗无正式对象，PyPI 无首件 | 已检查 | 只限这两个渠道 |
| SRC-MEGATRON-LM | A 本窗无正式对象，PyPI 无首件 | 已检查 | 不覆盖主线 |
| SRC-DEEPSPEED | A 本窗无正式对象，PyPI 无首件 | 已检查 | 不覆盖主线 |
| SRC-VERL | A 正式目录触底 11-01 RC | 已检查 | 不倒推更早研发 |
| SRC-VLLM | A: v0.5.4 08-06；PyPI 同日独立上传 | 已检查 | 主要取入口进程边界 |
| SRC-SGLANG | A 无正式对象；PyPI 0.2.10/0.2.11 北京 08-05/08-07 | 已检查 | 确版源码与分发事件分开 |
| SRC-TRITON-LANGUAGE | A 早期正式目录不及 2024；本窗 PyPI 无新首件 | 受阻 | 需同期具名正式对象 |
| SRC-FLASHINFER | B 正式 v0.1.4 08-09，取固定 tag 与实物 diff | 已检查 | 不推全配置测试 |
| SRC-NCCL | B 同期具名旧正式对象在原 API 恢复后仍 404；本窗 PyPI 无首件 | 受阻 | 缺可定日正式 Release 原件 |
| SRC-HF-TRANSFORMERS | B 正式 4.43.4／4.44.0 与 PyPI 分别为 08-05／08-07 | 已检查 | 版本内子差额分开 |
| SRC-KSERVE | B 正式目录 07-24 与后续 v0.14.0 系列夹界，无本窗对象 | 已检查 | 限已见正式对象 |
| SRC-RAY | B 正式列册本窗无对象，PyPI 无新首件 | 已检查 | 不代主线 |
| SRC-MCP | 正式公开协议及 Python SDK 晚于本窗 | 不适用 | 限该协议与 SDK |
| SRC-OPENREVIEW | 共享日账有一次未触发记录，未见具名深挖授权 | 未触发 | 只复用原日触发判断 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [vLLM v0.5.4](https://github.com/vllm-project/vllm/releases/tag/v0.5.4) | 2024-08-06 | API 进程通过 RPC 使用引擎实现，兼容分支保留进程内客户端；2+2+2=6 | 深入完成 | 已有覆盖：`INFER-VLLM` [Ch50 进程与状态 owner](../../../../books/part-05-inference-system/50-vllm.md#v1-案例中的稳定架构边界) |
| [Transformers v4.44.0](https://github.com/huggingface/transformers/releases/tag/v4.44.0) | 2024-08-07 | 逐层 KV 换出/预取与消费同步；3+2+2=7 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54 层粒度搬运与按步消费](../../../../books/part-05-inference-system/54-gpu-memory.md#扩展层级容量读取窗口与恢复)，不改 Ch45 cache 身份 |
| [FlashInfer v0.1.4](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.4) | 2024-08-09 | FP8 KV 的 append attention 配出混合类型 kernel，而非全阶段改为 FP8；2+2+2=6 | 标准完成 | 仅报告：Ch45 的 KV 精度和 Ch49 的组合支持边界不变 |
| [SGLang 0.2.10 分发](https://pypi.org/pypi/sglang/0.2.10/json) | 2024-08-05 | 受支持的 MLA 路径以压缩内容和位置 key 分账物理 KV；2+2+2=6 | 标准完成 | 已有覆盖：`MODEL-MULTI-HEAD-ATTENTION` [Ch15 内容与位置旁路](../../../../books/part-02-model/15-multi-head-attention.md)；Ch51 保运行时条件 |
| [Mistral SDK 1.0 公告](https://mistral.ai/news/build-tweak-repeat/) | 2024-08-07 | 客户端方法分流及流事件返回包装迁移；2+2+1=5 | 标准完成 | 仅报告：版本化客户端迁移，不改服务端 wire 语义或通用工具协议 |

## 4. 证据与知识整合

### [vLLM v0.5.4](https://github.com/vllm-project/vllm/releases/tag/v0.5.4)

正式 UTC `08-05T22:38:28Z`、包 UTC `23:46:53.142239Z` 均北京 08-06。[#6883](https://github.com/vllm-project/vllm/pull/6883.diff)与[确版入口](https://github.com/vllm-project/vllm/blob/v0.5.4/vllm/entrypoints/openai/api_server.py#L88-L131)区分两条路径：embedding 模型或显式禁用前端 multiprocessing 使用进程内 `AsyncLLMEngine`；另一路启独立 RPC server 托管引擎、前端通过相同客户端接口组织请求。已进入 yield 生命周期的清理分支终止、关闭并 join，但 setup 在该 try 之前，不能推所有启动异常都由同一 finally 回收。只有一条例示的 HTTP 调用链，不代表所有 worker、设备或 KV 状态复制，更不证明跨进程故障恢复、吞吐或 P99。现有 Ch50 已划清 HTTP 生命周期、调度与设备执行的所有权，不改书。

独立子差额 [#6926](https://github.com/vllm-project/vllm/pull/6926.diff)只在 draft runner 选用 FlashInfer 时为相应路径准备 wrapper/workspace，CUDA Graph 已具 runner 时复用其 decode wrapper，另一支用本地 wrapper。是 backend 元数据与运行时资源接入，不改变接受／拒绝算法，不把候选覆盖推成所有 target、dtype 或图捕获组合可用。

### [Transformers v4.44.0](https://github.com/huggingface/transformers/releases/tag/v4.44.0)

08-07 与同日包分别是 UTC `08-06T18:39:34Z` 与 `18:39:24.740868Z`。[OffloadedCache](https://github.com/huggingface/transformers/blob/v4.44.0/src/transformers/cache_utils.py#L469-L535)先同步当前流，再按条件把前层移到 CPU；读当前层前同步 prefetch stream，按原设备取 K/V 并消费延后的 beam 重索引；对下层另发非阻塞迁移，末层索引回到首层。保当前消费与搬运依赖，没有免等待：上一层切出和下一层补给若与计算不能重叠，容量扩张可变慢，beam 操作仍付重排成本。与 [Ch54 的逐层跨步预取](../../../../books/part-05-inference-system/54-gpu-memory.md#扩展层级容量读取窗口与恢复)同一设计约束，只作确版实例。[#30788](https://github.com/huggingface/transformers/pull/30788.diff)的静态 cache／整图 compile 是受限路径，不能由编译时长推线上吞吐，也不能由这个路径证明 offload 可编译；[#32168](https://github.com/huggingface/transformers/pull/32168.diff)另为 export 把需更新的静态缓存注册为 buffers，新增测试是 batch 1 的 SDPA 前向及显式 `cache_position`，不是生成服务或所有后端已导出。

同周 [4.43.4](https://github.com/huggingface/transformers/releases/tag/v4.43.4)在 08-05，[#32214](https://github.com/huggingface/transformers/pull/32214.diff)对非量化 ZeRO-3 在收集权重的作用域读真实 vocab 维度，并将新 Parameter 而不是只换旧 Parameter 的 data 放入 embedding；不是给每 rank 静态分片外形恰好等于全局词表，也不推量化分支同等支持。作为相邻系列的重要修订，不重复评分或扩到模型质量。

### [FlashInfer v0.1.4](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.4)

08-09 正式对象 UTC `09:07:16Z`。原 [#420](https://github.com/flashinfer-ai/flashinfer/pull/420.diff)在生成矩阵中把 FP16 Q/output 与 e4m3/e5m2 KV 的类型组合分开，涉及 single、paged 和 ragged prefill/append；Q/K 和 V 使用相应读出转换，不能把低位宽存储叫全 FP8 计算。部分带位置处理的 FP8 路径在源码明确限制 head dimension，不用 instantiation 数证明所有 shape 或数值一致。同版 [#430](https://github.com/flashinfer-ai/flashinfer/pull/430.diff)另修启用 FP8 构建时 FP16 dispatch 生成，说明已有配置不能由新增类型直接覆盖；不把 sampling、融合 RMSNorm 或低位 decode 已有路径当该增量本身。仅报告，未运行或申报吞吐。

### [SGLang 0.2.10 分发](https://pypi.org/pypi/sglang/0.2.10/json)

北京 08-05 首件 `08-04T23:53:16.153831Z`；0.2.11 北京 08-07 首件为另一上传，不计第二家族。[0.2.9.post1 同路径](https://github.com/sgl-project/sglang/blob/v0.2.9.post1/python/sglang/srt/model_executor/model_runner.py)没有 `enable_mla` 分支。[#905](https://github.com/sgl-project/sglang/pull/905.diff)和[0.2.10 model runner](https://github.com/sgl-project/sglang/blob/v0.2.10/python/sglang/srt/model_executor/model_runner.py#L199-L218)在适用架构且显式启用时用 `kv_lora_rank + qk_rope_head_dim` 计容量；[分配](https://github.com/sgl-project/sglang/blob/v0.2.10/python/sglang/srt/model_executor/model_runner.py#L254-L277)换到专门池，而不是压缩任意 MHA；确版 [0.2.11](https://github.com/sgl-project/sglang/blob/v0.2.11/python/sglang/srt/model_executor/model_runner.py#L250-L275)仍保分支。以 tag 核机制，以 PyPI 核分发，不把同版本两种原件当已证二进制同一。位置旁路不因 latent 维度小而消失，既有 Ch15 已给内容上投影吸收和独立 RoPE key，不能据代码存储字节推满负载净速。

同族 0.2.11 的 [#960](https://github.com/sgl-project/sglang/pull/960.diff)在请求对象上保 CPU 侧分配索引，让释放或缓存回调不用再从 batch 的 GPU 张量回取该索引；batch 准备仍在 CUDA 上建立所需视图，不能说索引全留主机、移除了所有同步或释放已无条件安全。

### [Mistral SDK 1.0 公告](https://mistral.ai/news/build-tweak-repeat/)

作者日签 08-07，记公告的可用状态，不替包文件首传时钟。[固定 v1.0.0 Migration](https://github.com/mistralai/client-python/blob/v1.0.0/MIGRATION.md)把原分开的 sync/async 客户端收进 `Mistral`，普通完成与 stream 分别是 `chat.complete`／`chat.stream`，async 另用相应方法；旧消费代码读 `chunk.choices`，新例要先取 `chunk.data`。这需要改客户端调用／类型测试，不能推出 SSE wire 事件改变、服务端模型换代或工具授权。官文同日的 Large 2/Codestral 托管定制范围和 Agents alpha 另记：前者扩可用模型，后者描述指令和上下文包装，原文仍把连接工具及数据放在后续，不作为新 Agent 执行机制。

已对照 [Ch83 Data Layer 与 Transport Layer](../../../../books/part-07-agent/83-mcp.md#data-layer-与-transport-layer)：章内已要求分开核 SDK、传输 revision、已协商能力与实际授权。Mistral 此处是量产客户端的对象形状，非 MCP SDK、MCP 传输或能力协商的证据，不向 Ch83 添加协议例。

**代表排除：** BFL 的 08-01 FLUX.1 以及 Sakana 08-02 EvoVLM-JP 在前一窗；不能把周内再次提到当首发。[08-06 Daily](../../08/06/README.md#2-来源覆盖)的 Gemma 2 v2 只更新署名，不另作蒸馏新结果；本周日期确证过的团队目录不等所有未列项目都没有公开。

## 5. 缺口与下一步

**本窗可执行事项：** 已处理，详见 §6。

**本窗终态保留项：** 日级具名缺口沿原 §5，旧 Triton/NCCL GitHub 正式对象与无同期机构原档在 §2 界定，只接受同版可定日的原始资料重开。混元只随用户明确授权。不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调（非作者）
结论：通过

核 08-05～08-11 七份 Daily 时间与原书稿结论，本周无注册按需触发、不丢表外记录；A 的 vLLM 正式对象和 B／PyPI 事件分开。实读 vLLM #6883 进程内/RPC 分支及 #6926 FlashInfer draft workspace，HF OffloadedCache 的分流同步及 #32168 窄 export、#32214 非量化 ZeRO-3 读取，FlashInfer #420 混合算子和 head 反例，SGLang #905 专池及 #960 host 索引，Mistral 固定 v1.0.0 Migration 的 stream 包装。抽检前窗 FLUX.1、EvoVLM-JP 与已验 Gemma 2 v2；不把公告、包和实现日期混成一个新机制。Ch15/50/54 等现有覆盖、量化项只留报告；无书稿修改，未运行历史环境。V3 一致性校验通过。
