# W36 工程发布：顺序、精确版本与证据

读取 2026-11-22 官方 release 列表响应（GitHub `per_page=30`，HTTP200），此次按北京周界等价的 `2026-08-29T16:00:00Z <= published_at < 2026-09-05T16:00:00Z` 筛整页。只复用原始列表字段，不移用其他周版本结论。发现不等逐提交审核；只在对设计、兼容、正确性有实际变化的具名条目定点展开。

| 项目 | 页和截止依据 | 当窗正式发布字段 |
| --- | --- | --- |
| [PyTorch](https://api.github.com/repos/pytorch/pytorch/releases?per_page=30) | 30，最晚 10-28、页末 2022-10-28，已跨窗 | `v2.14.0 2026-09-02T17:40:10Z` BJT 09-03 |
| [Megatron-LM](https://api.github.com/repos/NVIDIA/Megatron-LM/releases?per_page=30) | 30，最晚 11-19、末 2025-07-21 | 无 |
| [DeepSpeed](https://api.github.com/repos/deepspeedai/DeepSpeed/releases?per_page=30) | 30，最晚 11-12、末 2025-05-19 | 无 |
| [verl](https://api.github.com/repos/verl-project/verl/releases?per_page=30) | 全页 16，最晚 09-20、末 2024-11-01 | 无 |
| [vLLM](https://api.github.com/repos/vllm-project/vllm/releases?per_page=30) | 30，最晚 11-16、末 2026-01-24 | 无 |
| [SGLang](https://api.github.com/repos/sgl-project/sglang/releases?per_page=30) | 30，最晚 11-02、末 2025-11-17 | `v0.5.19 2026-09-05T02:27:42Z` BJT 09-05 |
| [Triton](https://api.github.com/repos/triton-lang/triton/releases?per_page=30) | 全页 8，10-27→2025-07-30 | 无 |
| [FlashInfer](https://api.github.com/repos/flashinfer-ai/flashinfer/releases?per_page=30) | 30，11-20→08-17，两端覆盖 | `v0.6.18.post1 2026-09-05T03:19:53Z` BJT 09-05 |
| [NCCL](https://api.github.com/repos/NVIDIA/nccl/releases?per_page=30) | 全页 18，11-09→2025-10-06，Python bindings 与 NCCL C++ tag 不混同 | `nccl4py-v0.5.0 2026-09-01T19:41:28Z` BJT 09-02 |
| [Transformers](https://api.github.com/repos/huggingface/transformers/releases?per_page=30) | 30，11-21→05-05 | 无 |
| [KServe](https://api.github.com/repos/kserve/kserve/releases?per_page=30) | 30，09-25→2024-06-05 | 无 |
| [Ray](https://api.github.com/repos/ray-project/ray/releases?per_page=30) | 30，11-18→2025-04-29，维护分支时间非单调，实筛整页 | 无 |
| [MCP](https://api.github.com/repos/modelcontextprotocol/modelcontextprotocol/releases?per_page=30) | 全页 9，首 `2026-07-28`，末 2024-11-06 | 无 |

## PyTorch v2.14.0

[精确 release](https://github.com/pytorch/pytorch/releases/tag/v2.14.0) 与 [项目 Release Blog](https://pytorch.org/blog/pytorch-2-14-release-blog/) 相互界定（blog 公布日与 GitHub 发布事件不互移）。`Backwards Incompatible Changes → Autograd` 和 [#191142](https://github.com/pytorch/pytorch/pull/191142) 明说 clamp equality、min/max tie 的梯度必须按实际 dispatcher schema 的 differentiable inputs 判：scalar 固定边界的导数从 1 改为 0；Tensor 界限的 tie 转为两个 diff operands 分 0.5。只适合所列非光滑点和 schema，不声称整个 op 或训练轨迹改变同一幅度；用户若依赖旧边界值须跑自己的梯度与数值回归。release 还将 `nccl2` c10d 后端与在位 reconfigure 能力分开标为 preview/具体 backend，支持条件才可用设备侧 communicator/RMA；PyTorch 默认路径、集群恢复和训练一致性未因此统一改变。`torch.switch`/`while_loop` capture、`dynamic_spec` 并列说明编译合同变化，但不能以一项 dynamic DSL 证明用到的图完全可捕获和可移植。证据只到明确迁移边界，不报告匹配吞吐、完整版本矩阵或 port 安全。新平台端、例子、格式重构/普通 CI 不作为额外新机制。

## SGLang v0.5.19

[精确 release](https://github.com/sgl-project/sglang/releases/tag/v0.5.19)列 786 PR；只核主要机制和明确变更，非各 PR 队列。`Breaking Changes`、[#35081](https://github.com/sgl-project/sglang/pull/35081) 的接口变化是 full-only 也使用 UnifiedRadixTree，老 feature-flag 弃用；原 0.5.16 已为若干 hybrid state 使用，不称本周才发明 unified cache。增加默认支持范围仍要读 sequence-specific payload、release/rollback 验收和 PD 的跨引擎一致性，不能推所有组合。

- [#33722](https://github.com/sgl-project/sglang/pull/33722) fused KDA accept 可显式启用、缺省关闭。精确索引须把 staging/work slots 与实际 request slot identity 结合，才可在 verify 后以接受路径 state 初始化/提交；作者 B200、FlashInfer 0.6.14、Kimi-Linear-48B shape (20 KDA layers, BF16 state, draft T=4) 两轮 bitwise control 与分开计时，单路径收益不授端到端或新 release 的所有装法。
- [#35640](https://github.com/sgl-project/sglang/pull/35640) 把跨 DP-attention rank 的 schedule/replay eligibility 共用精确 helper，cached-prefix capture capacity 和替代 embedding 仍 gate；作者 48 样本，prefill/decode KL 为 0、实际 replay 断言两种 graph，不替任意组合及下游质量。以前的主干可见时间和现在发布装法是两个事件。
- [#35371](https://github.com/sgl-project/sglang/pull/35371) 的 DFlash2 conv+selector 早在 8-19 main 合并；本窗只记录该 release 实际带入的兼容，不重宣机制首现，不把不同 batch/MTP 或其他 drafter 数字合为全模型倍数。本窗支持的 DeepEP v2 固定缓冲跨节点 graph 仅限 release 所列 FP8/MoE backend；[DeepEP 注册项目](https://github.com/deepseek-ai/DeepEP/releases)可读正式条目为 9-16 的 v1.2.1，不从 SGLang 包名反推 DeepEP 有本窗独立新发布。没有扩大为一整站按需扫描。

动机不同的 W4A8、DCP 等端到端测量必须绑定 model/cache/route；本周采用的是标明边界的 execution/category 变化、没有把支持模型清单或局部调优重计为新候选。

## FlashInfer v0.6.18.post1

[精确 tag](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.18.post1)只有 compare 链接，实际 [2 commits/4 files](https://github.com/flashinfer-ai/flashinfer/compare/v0.6.18...v0.6.18.post1) 除版本更新，cherry-pick [#4931](https://github.com/flashinfer-ai/flashinfer/pull/4931) 把 TRTLLM ragged DeepSeek prefill 的 active-row check D2H 回归变成 opt-in 能跳过的验证路径：调用方能证明 Q/KV 长度均为正才可走快路，默认仍保 empty-row 安全语义。分支保留下游用例差异，两新增配置测试不能当 patch 验过所有 CUDA graph；未提供匹配吞吐/TTFT 实证。不是新的通用访存机制，只报告实际版本的条件修复。

## nccl4py v0.5.0

[精确 release](https://github.com/NVIDIA/nccl/releases/tag/nccl4py-v0.5.0)的 `Compile Before Creating NCCL Resources` + [tag 内例子](https://github.com/NVIDIA/nccl/blob/nccl4py-v0.5.0/bindings/nccl4py/examples/cute/07_compile_with_fake_args.py)：同一 DSL kernel 可用类型和布局所需的 fake 参数做 compile，不等 runtime 能以 fake communicator/window 发 collective，真实资源仍在正确拓扑/安装后必需。每调用 collective config、CTA/transport 能力查询和 CFT 地址资源是附加合同；此版 CFT communication/barrier 尚未暴露。CuTe DSL 需配 NCCL 2.31.2 headers/动态库/device bitcode，代码不自动核版本，EFA GDA 某 JIT 路径有具名限制；不外推 NIC、IR ABI 或大规模训练生产兼容。仅报告版本边界与源码示例，不把后续版本能力倒签为本次提供。
