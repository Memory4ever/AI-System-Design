# Weekly Research — 2024-W14

**规范：** V3
**窗口：** 2024-03-31 ～ 2024-04-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T14:50:54+08:00

## 1. 结论

三个已通过独立复核的家族分别说明了 KV 预约不等于提交、CollNet 算法入选不等于本次缓冲区能注册，以及 CPU 快速 GEMM 的资格与回退。Transformers 4.39.3 是已处理家族的重要兼容修订，核本次位置不变量，不重复评分。七份 Daily 只复用其已审结果。Books 仅写 Ch36 的注册条件，已通过独立写后复核。

## 2. 来源覆盖

[逐日复用与独立 §6](_sources/FIRST_PASS.md#七份-daily-的实际复用)覆盖七个北京时间自然日。机构范围以[实际入口和停止点](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)为准；[正式 Release A](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[Release B](../_sources/RELEASES_B.md#全年-github-release-时钟索引)、[PyPI](../_sources/PYPI.md#2024-w14)是三个独立时间口径。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 日级 7/7 | 已检查 | 限日报所见入口 |
| SRC-ANTHROPIC | 日级 7/7 | 已检查 | 限日报所见入口 |
| SRC-GOOGLE-AI | 日级 7/7，含 ReALM 和 Gecko 的实际时钟对照 | 已检查 | 不把后一天的榜补进周末日 |
| SRC-META-AI | 日级 7/7 | 已检查 | 限日报所见入口 |
| SRC-QWEN | 5/7 已查，2/7 继承当日缺口 | 受阻 | 需原停点所列同窗官方材料 |
| SRC-DEEPSEEK | 2/7 已查、5/7 缺档 | 受阻 | 同期带日期的官方目录或具名作者原件 |
| SRC-MOONSHOT | 七日按原入口的历史停止点 | 受阻 | 后补 README 链接不补同期研究目录 |
| SRC-TENCENT-HUNYUAN | 7/7 沿用暂停，不访问 | 受阻 | 仅用户恢复授权后重开 |
| SRC-ZAI | 2/7 已查、5/7 缺档 | 受阻 | 缺档日有日期的同期研究原件 |
| SRC-BYTEDANCE-SEED | 7/7 沿用原目录范围限制 | 受阻 | 需同期可定日实体或原始文章 |
| SRC-BAIDU-ERNIE | 7/7 继承日级历史档边界 | 受阻 | 需同期带日期的发布档 |
| SRC-XIAOMI-MIMO | 本窗早于指定公开项目线 | 不适用 | 限项目本身 |
| SRC-MINIMAX | 7/7 继承历史入口缺口 | 受阻 | 需同窗官方目录或具名原件 |
| SRC-ARXIV | 7/7 日级榜、周末边界与正对照 | 已检查 | 不使用 Catchup，不重新抓榜 |
| SRC-MISTRAL | 官档 03-28 JSON mode 早于本窗，下一具名技术发布 04-17 | 已检查 | 限官方 News/Release Notes 已见切片 |
| SRC-AI2 | Research 年页与 Papers 限定查询；04-12 后续具名稿窗外 | 已检查 | 出版年份不替首公开日 |
| SRC-BLACK-FOREST-LABS | 官方公开启动 08-01 | 不适用 | 限正式发布线 |
| SRC-PHYSICAL-INTELLIGENCE | 已取得的 Research 最早为 10-31 | 受阻 | 需更早同期档 |
| SRC-WORLD-LABS | 已取得的机构技术演示最早为 12-02 | 受阻 | 需同期机构技术原件；不拿个人外链填档 |
| SRC-SSI | 使命页与 09-04 条目，不含本窗可定日技术档 | 受阻 | 需同期原件 |
| SRC-REFLECTION-AI | 已见公开 Blog 最早到 2025-08-09 | 受阻 | 需同窗官方发布，不由成立年份补日期 |
| SRC-AMI-LABS | 官方 2026-03-10 公开启动 | 不适用 | 不扩成员历史 |
| SRC-THINKING-MACHINES | Connectionism/News 已查可见 2025 晚档 | 受阻 | 需可定日原始起点或本窗档 |
| SRC-PRIME-INTELLECT | 当前所见 Blog 最早 04-23 | 受阻 | 需更早同期官方档 |
| SRC-SAKANA-AI | 同一官博可见 03-21 合并、04-22 后续；无 W14 具名差额 | 已检查 | 限实际可见的稿件 |
| SRC-RECURSIVE | 公开启动及初期技术原件均在 2026 | 不适用 | 限该公开线 |
| SRC-MIND-LAB | 官方研究线自我介绍 2025-12-01 | 不适用 | 不追母机构项目 |
| SRC-SAND-AI | 已见 Research 最早 2025-04-21，另有具名仓 | 受阻 | 缺同期可定日官方研究记录 |
| SRC-EVERMIND | 已见官方博客最早 2025-11-18 | 受阻 | 需同期自有研究原件 |
| SRC-METR | 可见 Research 目录，限普通评估；02-29 已在窗前 | 已检查 | 风险条目只按目录排除 |
| SRC-PYTORCH | A 恢复后本窗无正式对象；PyPI 无新首件 | 已检查 | 限正式目录和分发 |
| SRC-MEGATRON-LM | A 恢复后本窗无正式对象；PyPI 无新首件 | 已检查 | 不以此覆盖主线提交 |
| SRC-DEEPSPEED | A 恢复后本窗无正式对象；PyPI 无新首件 | 已检查 | 限这两类渠道 |
| SRC-VERL | A 触底于 11-01 v0.1rc | 已检查 | 限正式发布，不推更早研发活动 |
| SRC-VLLM | A 本窗唯一对象 04-03 post1；基础 0.4.0 正式对象在 W13，03-31 才见 PyPI 首件 | 已检查 | post1 PyPI 为 04-04，不能替代 GitHub 时钟 |
| SRC-SGLANG | A 恢复后本窗无正式对象；PyPI 无新首件 | 已检查 | 限正式目录与分发 |
| SRC-TRITON-LANGUAGE | 04-05 分发含 cp312；官方旧 Release 列表不及本窗 | 受阻 | 分发已处置；历史正式对象另需同期原件 |
| SRC-FLASHINFER | B 已取正式对象夹窗，03-08 旧项不重报 | 已检查 | 不推普通主线提交 |
| SRC-NCCL | 04-03 PyPI 是独立时钟；厂商旧档和 tag 可核技术；恢复后具名正式 Release API 404 | 受阻 | 仅正式 Release 时钟缺，不能否定分发 |
| SRC-HF-TRANSFORMERS | B 准确 v4.39.3，PyPI 与同一北京时间日 | 已检查 | 同家族修订，只核确版新失败条件 |
| SRC-KSERVE | B 前后相邻正式对象为 02-26 与 04-23 | 已检查 | 限正式目录 |
| SRC-RAY | B 前后相邻为 03-22 与 04-18，PyPI 无新首件 | 已检查 | 不扫描无具名线索的主线 |
| SRC-MCP | 正式协议和官方 SDK 晚于本窗 | 不适用 | 不推更早工具能力不存在 |
| SRC-MLCOMMONS | [04-02 Daily](../../04/02/README.md#2-来源覆盖)实核 Inference v4.0 轮次归 03-27 | 已检查 | 不随本周引用移入 |
| SRC-OPENREVIEW | [04-03 Daily](../../04/03/README.md#2-来源覆盖)定点确认 DeFT 03-05 | 已检查 | 日报保留项仍按原 §5，不重开受限页 |
| SRC-TENSORRT-LLM | [04-03 Daily](../../04/03/README.md#2-来源覆盖)分开底层 TensorRT EA 与后来 TensorRT-LLM v0.9.0 | 已检查 | 后者 PyPI/Release 双时钟均窗外 |
| SRC-LLAMA-CPP | [04-06](../../04/06/README.md#2-来源覆盖)、[04-07](../../04/07/README.md#2-来源覆盖)，#6495 已审 | 已检查 | llamafile 不是同项目 Release |
| 表外：[llamafile](https://github.com/Mozilla-Ocho/llamafile/releases/tag/0.7) | 03-31 发布，与 04-06 Daily 具名窗外判定相容；固定 sgemm 和调用者 | 已检查 | 不采安全实现细节和未经同条件核实的速度 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [vLLM v0.4.0.post1](https://github.com/vllm-project/vllm/releases/tag/v0.4.0.post1) | 2024-04-03 | decode KV 为未知 token 做有条件的槽位预约；3+2+2=7 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48 容量规划](../../../../books/part-05-inference-system/48-speculative-decoding.md#memory-limited-speculation-要联合规划树与驻留状态)、`INFER-VLLM` [Ch50 准备与提交](../../../../books/part-05-inference-system/50-vllm.md#异步执行提前准备不提前提交) |
| [NCCL 2.21.5 CUDA 12 PyPI 分发](https://pypi.org/pypi/nvidia-nccl-cu12/2.21.5/json) | 2024-04-03 | CollNet 支持与当次发送/接收用户缓冲注册分别判定；2+2+2=6 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 SHARP 与 CollNet](../../../../books/part-04-training-system/36-distributed-training.md#当网络开始执行-reductionsharp-与-collnet)，[独立 PRE](_sources/CH36_PRE.md)后已写入并回读，独立写后通过 |
| [llamafile 0.7](https://github.com/Mozilla-Ocho/llamafile/releases/tag/0.7) | 2024-03-31 | CPU GEMM 能力/输入门控及不匹配回退；2+1+2=5 | 标准完成 | 仅报告：Ch49 的实现选择维度与 Ch43 的计时分责已在，不把局部 ISA 快速路径立成新机制 |

## 4. 证据与知识整合

### [vLLM v0.4.0.post1](https://github.com/vllm-project/vllm/releases/tag/v0.4.0.post1)

[v0.4.0](https://github.com/vllm-project/vllm/blob/v0.4.0/vllm/core/scheduler.py)的同一路径没有 lookahead；当窗确版 [scheduler](https://github.com/vllm-project/vllm/blob/v0.4.0.post1/vllm/core/scheduler.py#L630-L641)在 prefill 返回 0，decode 可按配置为本步未知 token 多留槽位。[v2 block manager](https://github.com/vllm-project/vllm/blob/v0.4.0.post1/vllm/core/block_manager_v2.py#L137-L179)先按预计触及的 block 检查 free blocks，再追加；[v1](https://github.com/vllm-project/vllm/blob/v0.4.0.post1/vllm/core/block_manager_v1.py)不接非零，配置默认 0，v2 也不是默认。若预计位置跨 block 边界，未验证 token 尚未执行就可能需要额外 block；被拒绝的候选不会因为有槽位就成为提交状态。这是容量前置条件，不是 draft、验证或 speculative decoding 在本版已经可用。Ch48 已区分调度预算、写入和拒绝尾部回收；Ch50 已区分准备与已提交进度。

同版 [#3801](https://github.com/vllm-project/vllm/pull/3801.diff)把 7.0/7.5 等架构交给发布 wheel 的构建配置，旧 CMake 架构表已列它们；低于 capability 8 的确版 FlashAttention 选择仍回退 XFormers。未验 wheel 内 GPU 二进制，不推所有 kernel、精度或硬件组合可用。[#3768](https://github.com/vllm-project/vllm/pull/3768.diff)则只修 TTFT 统计事件为有实际 content 的 delta；与 [Daily 的 llama.cpp #6495](../../04/07/README.md#4-证据与知识整合)首 SSE 事件并读可见两个分母不同，不混计，也不把服务事件当 prefill kernel 时间。

### [Transformers v4.39.3](https://github.com/huggingface/transformers/releases/tag/v4.39.3)：同家族重要修订

04-02 正式对象和分发同日。本次修订接 [W12 的生成／cache 记录](../2024-W12/README.md#4-证据与知识整合)和 [W13 同 release 线记录](../2024-W13/README.md#4-证据与知识整合)，不重复评分、不移动旧版日期。[#29976](https://github.com/huggingface/transformers/pull/29976.diff)与[确版代码](https://github.com/huggingface/transformers/blob/v4.39.3/src/transformers/generation/utils.py#L2985-L2992)显示 beam search、beam sample、group beam、constrained beam 在 `inputs_embeds` 存在时用其序列维初始化 `cache_position`，否则仍用 token-ID 长度。反例是 ID 输入视图与真实 embedding 前缀长度不一致；用前者初始化会给错位置，不意味着 beam 排序改变或任意模型支持 embedding 输入。[#29965](https://github.com/huggingface/transformers/pull/29965.diff)另在三个模型路径安全取 `self_attn`，允许缺该属性的包装落到非静态分支；既不证明新量化格式，也不证明所有融合模型兼容。已有 `INFER-KV-CACHE` [Ch45 读取前状态不变量](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#每次读取前必须满足的状态不变量)，不改书。

### [NCCL 2.21.5 CUDA 12 PyPI 分发](https://pypi.org/pypi/nvidia-nccl-cu12/2.21.5/json)

04-03 UTC `15:32:57.427233Z` 的 CUDA 12 和 [CUDA 11](https://pypi.org/pypi/nvidia-nccl-cu11/2.21.5/json) `15:33:12.879896Z` 同属北京 04-03；用 [NVIDIA 固定说明](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2223/release-notes/rel_2-21-5.html)及 tag `v2.21.5-1` 定技术，不把它们当当天正式 Release 或首次实现的证据。[初始化](https://github.com/NVIDIA/nccl/blob/v2.21.5-1/src/init.cc#L1188-L1206)单独维护注册资格，任一节点超过一个 rank 就禁该注册，不等同于一律关闭 CollNet 算法。

[enqueue 入口](https://github.com/NVIDIA/nccl/blob/v2.21.5-1/src/enqueue.cc#L588-L599)初始为普通缓冲；[注册路径](https://github.com/NVIDIA/nccl/blob/v2.21.5-1/src/enqueue.cc#L683-L714)仅于 CollNetDirect/Chain、符合该版本该分支的注册资格且不是列出的两个 reduction 包装才尝试。本地注册的发送标志未置位，该次尝试根本不调用接收注册；发送标志已置而接收标志仍未置，则已取得一侧也不足以升级。两类反例均可在持久 plan 且启用 graph 注册时重新从发送侧尝试；graph 尝试仍是发送成功才尝试接收，最终双标志均非零才进入注册缓冲。若仍未取得双侧，[proxy 工作项](https://github.com/NVIDIA/nccl/blob/v2.21.5-1/src/enqueue.cc#L1784-L1815)保留原 pattern/collective/root 并令 `reg=0`，不是改通信组、操作或重新选算法。这里说的是未取得注册标志的普通路径，不替任意系统错误保证继续执行，也不推无拷贝或性能。

旧 [v2.20.3 节点内 P2P/IPC](https://github.com/NVIDIA/nccl/blob/v2.20.3-1/src/enqueue.cc#L627-L685)不是同一跨节点注册支路，厂商资料中的 multi-node NVLink 也不是它。Ch36 已有插件、算法、operation 与拓扑；只在 CollNetChain/Direct 段后加一段注册资格与回退，并加一条末注。作者核了实际相邻段和末注，见 [PRE 与写后回执](_sources/CH36_PRE.md#作者实写与回读)。

### [llamafile 0.7](https://github.com/Mozilla-Ocho/llamafile/releases/tag/0.7)

[CPU sgemm 入口](https://github.com/Mozilla-Ocho/llamafile/blob/0.7/llamafile/sgemm.cpp#L68-L129)返回 bool：先要求 F32 输出，再按 dtype、编译架构及运行时 ISA 选择，并检查 K 对齐；例如具名 AArch64 F32 NEON 要求 `n>1` 且 K 是 4 的倍数，`n=1` 不走这个分支。[GGML 调用者](https://github.com/Mozilla-Ocho/llamafile/blob/0.7/llama.cpp/ggml.c#L11225-L11312)会在输入原态和适用转换后尝试，失败保原 dot-product 路径；不是替换所有 matmul。GPU tinyBLAS 的数值实现与 CPU 分派是两条证据，不用 prefill 宣称推单 token decode、整机吞吐或位级等价。Ch49 已分开形状、布局、类型与架构能力，Ch43 分开 prefill kernel、排队和交付，故仅报告。

**复用与排除：** [04-02 Daily](../../04/02/README.md#4-证据与知识整合)的 AttentionStore 已区分容量、搬回和关键路径；[04-05 Daily](../../04/05/README.md#4-证据与知识整合)的 Command R+ 工具消息不是执行授权，均不重列。基础 vLLM 0.4.0 正式对象属 [W13](../2024-W13/README.md)；Triton 2.3.0 的 cp312 是可定日分发差额，未取得绑定该制品且足以改变编译/执行判断的证据，不拿系列分支冒充确版。NCCL 2.20.3 的同窗 CUDA 12 分发不把 [厂商旧档已有的 alternating rings](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2203/release-notes/rel_2-20-3.html)和[确版连接条件](https://github.com/NVIDIA/nccl/blob/v2.20.3-1/src/graph/connect.cc#L382-L395)改成当周首发；未见由该分发另带的新机制。

## 5. 缺口与下一步

**本窗可执行事项：** 已处理；Books 写后与整周独立复核见 §6。

**本窗终态保留项：** NCCL 旧版本的正式 Release API 已恢复、具名对象仍 404；只接受同版同期的正式原件作定点补证，不影响已证的 PyPI 事件。Triton 2.3.0 的历史正式对象须有原始定日对象才能改来源结论；只有与该制品确切绑定的实现差额才重开技术筛选。同期机构档与日级原件的缺口按 §2 和[具名日级停点](../_sources/DAILY_TRIGGERS.md)重开受影响项目；混元仍只等用户恢复授权。保留项不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调（非作者、非写入者）
结论：通过

核 04-01～04-07 七份日报的实际窗口及 MLCommons、OpenReview、TensorRT-LLM、llama.cpp 四个实际触发。对照 A/B、PyPI 与发布原件，复核 vLLM prefill 零预约和 v1 非零不支持、Transformers 选 embedding 实际长度的修订、NCCL 本地与持久 graph 注册的两侧反例、llamafile CPU 不满足 ISA/shape 时的原路径。抽检排除基础 0.4.0、Triton cp312、NCCL 2.20.3 和 Command R+ 已审工件，不重计。实际回读 Ch36 新段、完整 CollNet 与 operation/algorithm 两侧及独立末注，确认未取双侧注册标志时不改操作和组，独立写后通过。未运行历史环境；V3 一致性校验通过。
