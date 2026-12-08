# W24 确版证据与作者交接

## 日级复用

| 北京来源日 | 日报及实际停点 | 复用边界 |
| --- | --- | --- |
| 06-09 | [06-10 §5](../../../06/10/README.md#5-缺口与下一步)、[§6](../../../06/10/README.md#6-复核) | 周日历史边界；核原日具名证据，不用当代目录补旧稿 |
| 06-10 | [06-11 §5](../../../06/11/README.md#5-缺口与下一步)、[§6](../../../06/11/README.md#6-复核) | Seed 的 47/52 论文、2/31 博客不作完整覆盖 |
| 06-11 | [06-12 §5](../../../06/12/README.md#5-缺口与下一步)、[§6](../../../06/12/README.md#6-复核) | Meta Cookbook 分支与正式合入分开 |
| 06-12 | [06-13 §5](../../../06/13/README.md#5-缺口与下一步)、[§6](../../../06/13/README.md#6-复核) | FLUX TP 通信位置及 Ch37 实际验收；Smart Paste 仍依日档恢复 |
| 06-13 | [06-14 §4](../../../06/14/README.md#4-证据与知识整合)、[§5](../../../06/14/README.md#5-缺口与下一步)、[§6](../../../06/14/README.md#6-复核) | DiscoPOP New #394、OLMES New #411 均已深审；保原分配和仅报告 |
| 06-14 | [06-15 §5](../../../06/15/README.md#5-缺口与下一步)、[§6](../../../06/15/README.md#6-复核) | 视频、工件和版本按已证时钟隔离 |
| 06-15 | [06-16 §5](../../../06/16/README.md#5-缺口与下一步)、[§6](../../../06/16/README.md#6-复核)、[GLM-4 来源记录](../../../06/_sources/daily-20240616/SOURCE_EVIDENCE.md) | GLM-4 当日的 vLLM 0.5.0 字串是依赖注释，未审此发布家族 |

七份路径、V3 窗口、状态和非作者通过记录逐份复用。七份实际来源行皆无按需登记；论文页的已有链接不触发重扫。以版本、#5230/#5478/#5420/#5555 及提交短身份对日报与现有附录做具名去重，无重复发布机制。

## 窗内时钟

| 对象 | GitHub published_at / 北京日期 | PyPI 版本首件 UTC / 北京日期 |
| --- | --- | --- |
| [vLLM v0.5.0](https://github.com/vllm-project/vllm/releases/tag/v0.5.0)（A ID 159947407） | 2024-06-11T18:16:12Z / 06-12 | 2024-06-11T23:05:48.302219Z / 06-12 |
| [DeepSpeed v0.14.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.14.3)（A ID 160148995） | 2024-06-12T18:14:16Z / 06-13 | 2024-06-12T18:15:57.979949Z / 06-13 |
| [vLLM v0.5.0.post1](https://github.com/vllm-project/vllm/releases/tag/v0.5.0.post1)（A ID 160406131） | 2024-06-14T02:43:10Z / 06-14 | 2024-06-14T06:10:04.685728Z / 06-14 |

[A](../../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)按完整公开名录 85 个对象裁到本周三项；[B](../../_sources/RELEASES_B.md#2024-06)正式对象为 0；[公共 PyPI](../../_sources/PYPI.md#2024-w24)实际三项分发均有上表对象，不重拉。名录不证明正文，不覆盖 GitHub 裸 tag、开发提交、发行镜像或机构档案。NCCL 正常恢复的八个正式对象 404 不替厂商同期时钟。

## vLLM

- [v0.4.3 config L586–599](https://github.com/vllm-project/vllm/blob/v0.4.3/vllm/config.py#L586-L599) 已有 Ray 和 mp 两选项，默认看 Ray 能否导入；[v0.5.0 L595–626](https://github.com/vllm-project/vllm/blob/v0.5.0/vllm/config.py#L595-L626)看 `torch.cuda.device_count()`、`world_size` 和已给/当前 Ray placement group，显式 backend 优先，缺设备且 Ray 不存在报错。该 tag 的 L628–631 仍拒绝 `pipeline_parallel_size>1`，不能从乘积公式推 PP 可用。
- [初版 FlashAttention L317–365](https://github.com/vllm-project/vllm/blob/v0.5.0/vllm/attention/backends/flash_attn.py#L317-L365)使用 `out=`；[post1 L317–365](https://github.com/vllm-project/vllm/blob/v0.5.0.post1/vllm/attention/backends/flash_attn.py#L317-L365)恢复返回值再写入输出，普通 prefill 额外做形状比较。对外兼容性与吞吐不从静态补丁推出；未执行算子或历史环境。
- [post1 FP8 linear L251–289](https://github.com/vllm-project/vllm/blob/v0.5.0.post1/vllm/model_executor/layers/quantization/fp8.py#L251-L289)的 CUTLASS 路径确实被 [#5505](https://github.com/vllm-project/vllm/pull/5505)禁用，另一 GEMM 分支仍存；不能给 KV Cache、其他算子、所有设备或吞吐下结论。release 中测试可用的 prefix/speculative、普通模型注册、初期 TPU 集成并不证明再次首发或生产支持；同事件不加行。

## DeepSpeed

- [#5420](https://github.com/deepspeedai/DeepSpeed/pull/5420.diff)的配置默认 False；[确版 L1282–1311](https://github.com/deepspeedai/DeepSpeed/blob/v0.14.3/deepspeed/runtime/zero/partition_parameters.py#L1282-L1311)在多参数分支通过唯一 dtype 构建平坦零缓冲，本地分片按 rank 寻址、异步 SUM；[句柄 L719–741](https://github.com/deepspeedai/DeepSpeed/blob/v0.14.3/deepspeed/runtime/zero/partition_parameters.py#L719-L741)等 collective 后再置 AVAILABLE。另一侧的非量化 all-gather 按 dtype 分组；单参数、量化、次级分片并未被该路线统接。
- [分片 L1577–1639](https://github.com/deepspeedai/DeepSpeed/blob/v0.14.3/deepspeed/runtime/zero/partition_parameters.py#L1577-L1639)区分实际元素与分片填充；all-reduce 新分支总长度使用对齐大小，却以逻辑长度推进每参数基址，并复制整片，静态审查不能放行不对齐的相邻参数。[晚出的 #8158](https://github.com/deepspeedai/DeepSpeed/pull/8158)正改为对齐步长并附回归。只作反证，不借该修复补回本版或另分 2024 日期；不运行历史代码。
- [#5555](https://github.com/deepspeedai/DeepSpeed/pull/5555.diff)的 [v0.14.2 dense helper L2338–2358](https://github.com/deepspeedai/DeepSpeed/blob/v0.14.2/deepspeed/runtime/engine.py#L2338-L2358)对照 [v0.14.3 非专家路由 L2406–2426](https://github.com/deepspeedai/DeepSpeed/blob/v0.14.3/deepspeed/runtime/engine.py#L2406-L2426)和 [sparse L2481–2505](https://github.com/deepspeedai/DeepSpeed/blob/v0.14.3/deepspeed/runtime/engine.py#L2481-L2505)。dense 原先默认使用实际通信组大小；sparse 原先在 helper 内有 SP 修正，两者不能叙述成此前都没有修正。保 PP 显式分支，不套到专家组。
- [#5516](https://github.com/deepspeedai/DeepSpeed/pull/5516.diff)只把四处旧等待改由 accelerator 是否解决依赖来分流，不删除整个同步协议，不借它说明 all-reduce 等待可省。#5461 回退、#5493 复引同类 norm 路线，后补错误 sentinel 与相关张量同设备；未见由本版建立一种新 norm 算法。普通模型注册/CI 归兼容跟进，不拆 release 家族。

## Books 处置与写后交接

- [Ch50「从机制演进到系统设计」](../../../../../books/part-05-inference-system/50-vllm.md#从机制演进到系统设计)已有运行器归属与真实执行路径的验收条件。非作者确定历史默认、post1 输出路径和 FP8 回退只作为报告实例，不添书稿段。
- [Ch41「Stage 3 Parameter Lifecycle」](../../../../../books/part-04-training-system/41-deepspeed.md#stage-3-parameter-lifecycle)获非作者窄 PRE，只在 13 元素例后和 Review notes 写入 `SF-2024-DEEPSPEED-5420`。落盘段用旧版第 14 个槽解释实际冲突，区分 SUM 拼装、取平均和完成后读；保留 all-gather 回退。作者已回读新增段、完整前后相邻段和该条 Review notes，交非作者 POST。#5555 保告警/对照于周报，不另写书。
