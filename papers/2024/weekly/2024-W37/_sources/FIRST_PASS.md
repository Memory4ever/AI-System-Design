# 2024-W37 首批准入与停点

北京时间 2024-09-08～09-14，09-15 汇编。直接核对 [09-09～09-15 七份 Daily](../../_sources/DAILY_REUSE.md#2024-w37) 的路径、标题、前一日窗口、完成及 §6 通过，7/7。只用原日级具名证据与周级来源，不重扫日源。

## 送首批独立校准

- **NCCL 2.23.4（2+2+2=6，标准候选）**。采用发行件时钟：[cu12 包首件](https://pypi.org/pypi/nvidia-nccl-cu12/2.23.4/json) `09-11T23:29:56.861605Z` → BJT 09-12。确版 [厂商发行说明](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2243/release-notes/rel_2-23-4.html#key-features-and-enhancements) 的 PAT 只具名 AllGather/ReduceScatter、每节点一个 GPU 的路径；独立的 profiler plugin API 不是 PAT 的必选配置或算法选择证明。另列 scalable initialization，不能由三项同版就推出普遍收益或把多 GPU/节点也写成适用。本次没有运行。已有 [TRAIN-DISTRIBUTED-TRAINING · Ch36](../../../../../books/part-04-training-system/36-distributed-training.md#先分清五个通信层次) 区分通信原语/算法层；后续按确版 API 枚举再判是否需要小段，不先提 PRE。共享 [Release B](../../_sources/RELEASES_B.md#2024-09) 当周无匹配正式对象，NCCL GitHub 老对象的精确时钟另保留，不以厂商页面更新时间替代。

## 已验收复用和待恢复

- **确版 NCCL 补证。** [PAT 启用判断 L108–115](https://github.com/NVIDIA/nccl/blob/v2.23.4-1/src/graph/tuning.cc#L108-L115) 在自动分支另要求 host net device，不将参数强制值绕过检测当受支持；[L169–179](https://github.com/NVIDIA/nccl/blob/v2.23.4-1/src/graph/tuning.cc#L169-L179) 限 AllGather/ReduceScatter 的 SIMPLE 候选，排除 AllReduce，不保证自动选择。确版 [Profiler 配置档](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2234/user-guide/docs/env.html#nccl-profiler-plugin) 明示无插件就不启用 profiling；这是测量通道，不是切换 collective 算法，也不代表已有诊断事件或性能测量数据。

- **Pixtral 12B 不重列**。[09-12 Daily §4](../../../09/12/README.md#pixtral-12b-初次公开的图像输入工件) 已核作者 09-11 BJT 公告、`mistral-common 1.4.0` wheel、哈希和可变网格实现，连同当时分发权重。官方 HF 后到同配置不重定首次公开；09-17 API/评测为 W38。
- **vLLM 0.6.1 分层**。[09-13 Daily §4](../../../09/13/README.md#4-证据与知识整合) 已验 Qwen2-VL 后端入口。原 REST `09-11T21:44:44Z`（BJT 09-12）与 [A 恢复表](../../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) 相符；PyPI 又晚。两件后续正式对象分别为 `09-13T04:40:28Z`（BJT 09-13，ID 174885040）和 `09-13T18:35:43Z`（BJT 09-14，ID 175018870）；[包时钟](../../_sources/PYPI.md#2024-w37) 仍分记。[0.6.1.post1](https://github.com/vllm-project/vllm/releases/tag/v0.6.1.post1) 的视觉调度边界与 [0.6.1.post2 #8468](https://github.com/vllm-project/vllm/pull/8468.diff) 对 delta 输出条件为同族独立差额，不挪原日记录。
- 机构只用 [有界官方索引](../../_sources/INSTITUTIONS.md)，排除风险题目，不打开技术正文。企业产品或已审付费入口不因在本周再出现就重报。下一步只做本周具体候选、熟知来源缺口和独立校准。
