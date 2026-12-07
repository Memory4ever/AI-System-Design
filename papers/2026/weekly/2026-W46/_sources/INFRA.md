# W46 周频工程源：实际发布窗口与受影响机制

2026-11-22 13:55～13:56（北京时间）实际读取下列 GitHub 官方 release 列表第一页 JSON（请求 `per_page=30`，HTTP200），逐条以 `published_at` 筛 `2026-11-07T16:00:00Z <= t < 2026-11-14T16:00:00Z`，不以 `created_at`、commit 或 tag 日期代正式发布。代码验证只追会改变相关结论的具名 PR/版本正文，未跑 benchmark。日级首次发现的 vLLM PR66190 不当 release 再评分。

| 源 / API | 返回项、首末（UTC 日期） | 窗内记录 |
| --- | --- | --- |
| [PyTorch](https://api.github.com/repos/pytorch/pytorch/releases?per_page=30) | 30；v2.15.0 2026-10-28 → v1.13.0 2022-10-28 | 无。 |
| [Megatron-LM](https://api.github.com/repos/NVIDIA/Megatron-LM/releases?per_page=30) | 30；core_v0.20.1 2026-11-19 → core_v0.14.0rc2 2025-07-21；紧邻窗前 core_v0.20.0 10-29 | 无。 |
| [DeepSpeed](https://api.github.com/repos/deepspeedai/DeepSpeed/releases?per_page=30) | 30；v0.20.0 2026-11-12 → v0.16.8 2025-05-19 | v0.20.0 `2026-11-12T23:02:58Z`，BJT 11-13。 |
| [verl](https://api.github.com/repos/verl-project/verl/releases?per_page=30) | 16；v0.9.1 2026-09-20 → v0.1rc 2024-11-01 | 无。 |
| [vLLM](https://api.github.com/repos/vllm-project/vllm/releases?per_page=30) | 30；v0.34.0 2026-11-16 → v0.14.1 2026-01-24；紧邻 v0.33.0rc3 11-02 | 无新的 release 事件。 |
| [SGLang](https://api.github.com/repos/sgl-project/sglang/releases?per_page=30) | 30；v0.5.23 2026-11-02 → gateway-v0.2.1 2025-11-17 | 无。 |
| [Triton](https://api.github.com/repos/triton-lang/triton/releases?per_page=30) | 8；v3.9.0 2026-10-27 → v3.4.0 2025-07-30 | 无。 |
| [FlashInfer](https://api.github.com/repos/flashinfer-ai/flashinfer/releases?per_page=30) | 30；v0.7.6rc1 2026-11-20 → nightly-v0.6.18-20260817 2026-08-17 | v0.7.4rc2 `2026-11-10T09:22:23Z`（BJT 11-10）；v0.7.4 `2026-11-11T02:18:17Z`（11-11）；v0.7.5rc1 `2026-11-12T22:21:33Z`（11-13）。 |
| [NCCL](https://api.github.com/repos/NVIDIA/nccl/releases?per_page=30) | 18；v2.32.6-1 2026-11-09 → v2.28.3-1 2025-10-06 | v2.32.6-1 `2026-11-09T19:28:46Z`（BJT 11-10）。 |
| [Transformers](https://api.github.com/repos/huggingface/transformers/releases?per_page=30) | 30；v5.24.0 2026-11-21 → v5.8.0 2026-05-05 | v5.23.0 `2026-11-13T14:10:57Z`（BJT 11-13）。 |
| [KServe](https://api.github.com/repos/kserve/kserve/releases?per_page=30) | 30；v0.21.0 2026-09-25 → v0.13.0 2024-06-05 | 无。 |
| [Ray](https://api.github.com/repos/ray-project/ray/releases?per_page=30) | 30；ray-2.58.2 2026-11-18 → ray-2.45.0 2025-04-29；维护分支排序不同，整页筛 | 无。 |
| [MCP](https://api.github.com/repos/modelcontextprotocol/modelcontextprotocol/releases?per_page=30) | 9；2026-07-28 → 2024-10-07（published 2024-11-06） | 无。 |

## DeepSpeed v0.20.0

核官方 [exact release](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.20.0) 与以下受影响路径。优先实际损坏的语义、不是每条修复：

- [#8949](https://github.com/deepspeedai/DeepSpeed/pull/8949) ZeRO-1/2：多次 request boundary 后延迟 `step()`；普通路径不在每个边界清掉累积梯度，CPU offload 按参数参与区分本次首次写入与已有 gradient。迭代跨界还要清掉失效累积，覆盖 overflow；二次 backward 才需要额外 FP32 buffer 并非多 backward 提速。作者两 CPU/Gloo rank、16 case 和实际参数更新的参考；无 GPU 性能。
- [#8809](https://github.com/deepspeedai/DeepSpeed/pull/8809) 地址执行器而不是新几何：显式绑定 source/target rank，保 stride/offset 并在前置拒绝非法别名与请求顺序分歧；有界 per-peer staging 直接写 frozen packed target，不重建完整逻辑张量。回归含标量、mixed window、跨进程，2 H100 记录是前一 revision、后一轮边界调整 CPU/Gloo 核，旧 8-H100 性能不是此版复现。仅 scale-1、frozen weight；传输期错误可能部分写入，非事务、非 optimizer 恢复。
- [#8928](https://github.com/deepspeedai/DeepSpeed/pull/8928) AutoTP 的 GPTBigCode MQA：复制的 K/V rows 与分片 Q 的 reduction owner 不能按参数整体一刀切；仅对 K/V weight/bias rows 在 TP 内 `SUM`，保 Q shards 和原 input-gradient 路径。CPU 2/4 ranks、SGD/无 clipping 对照；默认 clipping 的重复计数仍是单独边界。[#8478](https://github.com/deepspeedai/DeepSpeed/pull/8478) 专修 MoE fp32 clipping 的唯一 expert 贡献，不把两件修复混同或推任意 AutoTP 等价。
- [#8985](https://github.com/deepspeedai/DeepSpeed/pull/8985) DeepNVMe 必须检查完成长度/失败；显式不对齐 staging 为受限兼容代价，不能以已提交 I/O 当成功。作者 GH200/ext4/md RAID0 与两 rank 局部核对，未推任意分布或端到端吞吐。

灰度 CI、设备名支持、文档、一般重构、版本升级不独立列候选。Release 显式列出这些正确性/资源迁移信息，并不赋 affine 的发布全事务或 AutoTP 跨后端保证。

## FlashInfer v0.7.4 与 v0.7.5rc1

[v0.7.4rc2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.4rc2)正文只给 [compare](https://github.com/flashinfer-ai/flashinfer/compare/v0.7.4rc1...v0.7.4rc2)，实读其 17 commits/52 files：已含 FP4/MXFP8 batch-invariant 与 KDA padding/MoE empty rank 的传播，因此不能以 README 短为由改记事件。另核 [#8968](https://github.com/flashinfer-ai/flashinfer/pull/8968) FP8 ReplaySSM tiny-state 缩放在格式正常值/fast-math 约束下避免 reciprocal overflow 和 NaN，不改变 checkpoint layout、INT8 或正常值域；原作者在 compare 说明未跑需 GPU 的新增用例，不能将半精度速度和普遍同步从这里推导。[#9036](https://github.com/flashinfer-ai/flashinfer/pull/9036) 仅接受真实 `c_row_stride` 的 BF16 分片输出 view、保输入的原 contiguous 合同；作者 SM107 对照 8 失败修正，B200 该分布用例无验证。CUDA13.0 单 load 的量化 codegen 反退修订 [#7834](https://github.com/flashinfer-ai/flashinfer/pull/7834) 保为 compiler-specific 回退，不赋所有 kernels 加速。其余 CI、局部 shape 调优、版本标签不足以改变系统设计。

[v0.7.4](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.4)给正式版本的用户入口；[v0.7.5rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.5rc1)对重复列出的 PR 不二次计。RC 不当正式支持，实验 API 安装条件保 release 公告，下面逐条按具名版本判断。

- [#8537](https://github.com/flashinfer-ai/flashinfer/pull/8537) / [#8536](https://github.com/flashinfer-ai/flashinfer/pull/8536) 是 NVFP4/MXFP4 与 MXFP8 的 `batch_invariant=True` 可选 GEMM。输出同一行依赖输入、block scales 等既定参数，不随同批其他行、布局中 row placement 或实现择路任意改变。稳定版声称 B200/B300/Rubin 下若干明确算子，不等所有模型、所有异构设备与整段 generation 位一致。作者微核对照选各点最快非 invariant backend；FP4 decode geomean 有 0.87～0.95× 的反退，不是性能升级承诺、无 E2E/SLO 可比。
- RC [#8590](https://github.com/flashinfer-ai/flashinfer/pull/8590) 进一步把类的固定 KV tile/chunk、online-softmax 运算与合并顺序应用于 paged decode / paged and ragged prefill 的受限 BF16 attention。仅 D=64/128/256、Blackwell 族、所列 mask 和 layout；作者 50/50 kernel tests + 受限 graph/accuracy；固定 softmax arithmetic 的 tile 和测试不能推出任意后端或训练端同步。作者 cold-L2 graph-replay、指定 heads/pages 在 GB200/300 对各点最快可用非 invariant backend 的 prefill geomean 0.60～0.71×，质量不同目标，非服务实测。
- RC 对合法性/兼容须深入：[#8909](https://github.com/flashinfer-ai/flashinfer/pull/8909) GLM intra KDA gate backward 的对称对要用一致 TF32 取整；快衰减测试中改善 gate 精度，但 `dk` 有局部精度代价，不是全梯度更准。det saved-state/workspace [#8915](https://github.com/flashinfer-ai/flashinfer/pull/8915) 先拒非 det 类型而不是只靠命名；[#8599](https://github.com/flashinfer-ai/flashinfer/pull/8599) 令 KDA chain 非有限 padded `V` 不泄进有效输出/状态，作者 B200+CUDA13 部分回归，不签 B300/全套；[#8821](https://github.com/flashinfer-ai/flashinfer/pull/8821) two-sided combine 空本地 batch 用明示维度同时仍参与 collective，zero compute 不等 zero participation；[#8854](https://github.com/flashinfer-ai/flashinfer/pull/8854) GDN TMEM free 前等消费者，作者无新的可观测注入竞态回归，静态修复非整版本安全证书。
- 发布还列 [#8905](https://github.com/flashinfer-ai/flashinfer/pull/8905) 同节点 TP2/4/8 的 SM90 FP8 rowwise GEMM+AllReduce 组合、单 shape 调优、cache 路线增补。前者是已有同类融合路径迁新硬件（明确不改 Blackwell），不另算机制；其余非新增语义或仅局部特化，不扩扫每个 kernel 日志。

## NCCL v2.32.6-1

[Release](https://github.com/NVIDIA/nccl/releases/tag/v2.32.6-1) 的 Device API/Runtime/Diagnostics 精确适用范围：Flow/GENK 仍 experimental 且 GENK 有 build + runtime opt-in，`LSA`/`GIN` 不是同一 transport；NCCL 本周还使两类插件的连接初始化接受 abort，并明确 peerArray 代 rankStride，版本迁移必须对齐插件 ABI。具体正确性：[NVLS #2377](https://github.com/NVIDIA/nccl/pull/2377) 单机非注册 NVLS 快路以前用 NVLink 内部 dense rank 去索引逻辑 rank 段，设备顺序变后 payload 次序错；按已有 rank map 搬送到 OS 可见设备绑定下的用户 rank 顺序，不把多节点/已注册路径一同重写。[#2435](https://github.com/NVIDIA/nccl/pull/2435) 对齐到幂次之后仍须受每调用 CTA 上界约束；否则资源选择可能破坏调用者契约。Diagnostics 安全修复只保厂商提供的输入清洗与限制声明，不转录触发/利用实现；其他合适路径按 release 说明辨别，未复现挂起、注入或调整软件。已知问题段保留 CUDA PTX link 的例外和 `sm_120` FP8 symmetric kernel/工具链边界。无可比端到端 workload、完整组合 allowlist 或安全证明。工具调节、一般 build/cleanup 只作发布上下文。

## Transformers v5.23.0

[Release](https://github.com/huggingface/transformers/releases/tag/v5.23.0) 的 KV contract 与加载分别为：

- [#47290](https://github.com/huggingface/transformers/pull/47290) 把尾部 KV sharing 的截断惯例替成显式 producer、consumer、independent；consumer 占逻辑层号但 `DummyLayer` 不持有 K/V，专用共享容器配合移动/dtype/FSDP2 加载。使 consumer 可存在于中间层，不等未训练模型可任意重接，也不提供全模型缓存节省/吞吐。相关但另一个 correctness [#50528](https://github.com/huggingface/transformers/pull/50528)：只在 static cache、无 padding、SDPA、prefill last-token query 裁剪时错误地看到预分配空槽；保全 prompt query 直至有效 mask，作者 CPU FP32 21/1000→0/1000，退出这条 prefill 裁剪加速。不授其它 mask/backends 或稳态 decode 变化。
- [#50284](https://github.com/huggingface/transformers/pull/50284) DeepSpeed ZeRO-3 只 rank0 物化权重数值，其他 rank 看 meta schema，逐 group 转换/装载，buffers 从 rank0 广播，不等读取 storage 都免费。作者 Qwen3-30B-A3B 双 GPU，CPU load 内存 56/56 GiB → 3/1 GiB，明确排除 OS checkpoint cache、时间约同，不外推稳态总内存或其他 loader。[#45649](https://github.com/huggingface/transformers/pull/45649) FSDP2 `cpu_ram_efficient_loading` 给到 rank0 广播必覆盖的参数留 meta；要本地存在的 buffer 不同。作者 bisect 的配置是两节点各八 H100、Qwen3-30B-A3B，修复的是错误物化峰值，不包办 IO、精确 dtype 或并行组配置。
- [#50293](https://github.com/huggingface/transformers/pull/50293) HSDP/EP 实际消费组合 mesh，不等所有后端；[模板安全修复 #50431](https://github.com/huggingface/transformers/pull/50431) 仅作为特定运行时/输入边界更新，不描述触发过程或签全面 safe。普通 model plumbing、一次 CI 期望调整、无差额的格式改名排除，不因新版本标签扩展架构读书队列。
