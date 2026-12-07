# 2025-08-18 Daily：作者审阅与交接

作者处理一个 release/implementation 家族 `llama.cpp`，不把同一变更的 PR、合入 commit、发布 tag 分别计数。下列是作者结论，**无独立签署**。正反样本已提请主会话校准；以下证据及比较不冒充校准结果。

## 逐事件日期与准入

以 [官方 b6181…b6187 对比](https://github.com/ggml-org/llama.cpp/compare/b6181...b6187)的六个合入及 release 页为准。上一版 b6181 发布 08-16 09:32:33Z，下一个 b6188 的合入 08-17 16:08:58Z、发布 16:33:26Z，均在目标窗外。中间某些提案在较早时间公开，下面以本次已交付的合入或 release 为归属对象。

| 事件 | UTC 合入或 release 原字段 | 贡献门及审阅 |
| --- | --- | --- |
| [b6182](https://github.com/ggml-org/llama.cpp/releases/tag/b6182) / [#15252](https://github.com/ggml-org/llama.cpp/pull/15252) | 08-16 16:48:22Z 合入 `1fe0029`；17:20:48Z 发布 | 同形 F32 加法链的形状/设备门控，使后端能选择省中间物化的路径；标准审阅。 |
| [b6183](https://github.com/ggml-org/llama.cpp/releases/tag/b6183) / [#15347](https://github.com/ggml-org/llama.cpp/pull/15347) | 08-16 21:33:54Z 合入 `65349f2`；21:48:29Z 发布 | 旧端侧 runtime 尚无此模型的视觉契约；新增动态网格到 projector token 的可执行映射，改变端侧接入条件；标准审阅，非新模型首发。 |
| [b6184](https://github.com/ggml-org/llama.cpp/releases/tag/b6184) / [#15354](https://github.com/ggml-org/llama.cpp/pull/15354) | 08-17 08:41:45Z 合入 `de56279`；09:01:10Z 发布 | 固定大 workgroup 改为按列宽选择方案，小行不再都承担同一同步组织；标准审阅。 |
| [b6185](https://github.com/ggml-org/llama.cpp/releases/tag/b6185) / [#15365](https://github.com/ggml-org/llama.cpp/pull/15365) | 08-17 12:01:59Z 发布 | CI/release 配置变化；排除。 |
| [#15367](https://github.com/ggml-org/llama.cpp/pull/15367) | 08-17 12:47:42Z 合入 `4d19698`；独立 b6186 release 页 404，确认进入 b6187 | 整包 dtype 可生成可写但不可执行的视觉产物；用具体 consumer dtype 约束纠正转换，设计结论/跨制品与运行时/约束可复用，家族评分 3+2+2=7，深入审阅。 |
| [b6187](https://github.com/ggml-org/llama.cpp/releases/tag/b6187) / [#15370](https://github.com/ggml-org/llama.cpp/pull/15370) | 08-17 14:23:45Z 发布 | 补单一 F32 SQRT 算子及作者测试，非新增 diffusion 调度机制，排除该事件；同 tag 仍承载上项纠错。 |

## 可支持的证据边界

### GGUF：精度例外来自 consumer，不来自文件名

- [合入 diff](https://github.com/ggml-org/llama.cpp/commit/4d196981d4db79e0105b939eaa7ecd40385b721c)只改转换脚本。基类 `MmprojModel.tensor_force_quant` 对转换后的 `.patch_embd.weight` 设置 dtype，`MOSTLY_F16` 取 F16，其他模式取 F32。派生类保留自身独立例外，再调用父实现；不是给所有视觉权重强制 F32，也不是把 BF16 全局禁用。
- [图像图构建](https://github.com/ggml-org/llama.cpp/blob/4d196981d4db79e0105b939eaa7ecd40385b721c/tools/mtmd/clip.cpp#L708)传 patch-embedding 张量给 `ggml_conv_2d`；[该函数](https://github.com/ggml-org/llama.cpp/blob/4d196981d4db79e0105b939eaa7ecd40385b721c/ggml/src/ggml.c#L4338)把 `a->type` 用作 IM2COL 输出 dtype；[同 commit CUDA 后端](https://github.com/ggml-org/llama.cpp/blob/4d196981d4db79e0105b939eaa7ecd40385b721c/ggml/src/ggml-cuda/im2col.cu#L83)断言像素输入 F32、输出 F16/F32。PR 的重要反问是 IM2COL 不读权重值；答复是输出被提升为 BF16，源码支持。不能把形状依赖说成读取 BF16 权重数值不合法。
- 静态对照已闭上游的具体 dtype 传播链，但作者未提供跨所有 mmproj/后端的端到端矩阵；未自行导出或运行 GPU。合入后既有坏 GGUF 不会自行修复；应以精确转换器重导，检验实际目标后端能走视觉 encode / projector / 解码，再分别验证质量与带宽。成本是少量张量保高精度、需要重新导出及运行回归，未披露净容量/耗时数量。

### Vulkan：执行计划的容量条件与收益范围

- [b6182 exact patch](https://github.com/ggml-org/llama.cpp/commit/1fe00296f587dfca0957e006d146f5875b61e43d.patch) 的 `ggml_vk_fuse_multi_add`、`ggml_can_fuse` 与 shader：连着的 ADD 最多六个，不是看到六个同形节点就合法；检查 F32、对齐和图可融合性，允许各自 stride。合并后一次 dispatch 读输入并仅写最终输出。启用还要求约定 rounding、push constant 空间和 runtime descriptor array；该版本避开 Intel，并保留普通 ADD 路径。不能从实数加法推导 bitwise 等价；应在原输入、步进顺序、设备与驱动下单验。
- [#15252 对照](https://github.com/ggml-org/llama.cpp/pull/15252)：作者 Vulkan RTX 5090/4070、`ngl=99`、FA=1、`pp512` 与 `tg128`、10 次 bench。例：5090 的 Qwen3 30B-A3B Q4_K `tg128` 从 175.16 到 188.21 tok/s，但 DeepSeek2 16B Q2_K `pp512` 从 7544.08 到 7530.23 tok/s。固定单机合成 bench，不是服务压测；并发/SLO 不适用，完整 commit 配对、驱动版本、任务 evaluator 与每 token 正确性没有完整披露。非所有工作负载、设备都变快。
- [b6184 exact patch](https://github.com/ggml-org/llama.cpp/commit/de5627910df74298c998e6bb36ee3217375a5719.patch)的 `ggml_vk_op_get_pipeline`、`ggml_backend_vk_device_supports_op` 和 `argsort.comp`：选择 11 种二次幂 workgroup 之一，使用 shared values，padding 路径仍单独比较边界；上限 1024 列，未扩大适用域。diff 在原 8/16/60 列测试外加 1024 列，不能替代全部边界、结果排序及跨驱动正确性检查。 [#15354](https://github.com/ggml-org/llama.cpp/pull/15354) 的 RTX 5090/4070 同 `pp512/tg128`、5 次，Qwen3 30B-A3B **Q2_K**，5090 `tg128` 178.74→187.46 tok/s；不同量化和不同基线，不能与 #15252 相加或视作同一 A/B。额外 pipeline/schema 及 shared memory 有成本，启动与占用量未测。SLO/并发不适用，任务准确率和驱动无完整披露。
- 该两项没有产生新的跨后端定律：Ch49 既有 [融合先检查依赖和资源](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#三类基础优化) / [真实资源限制融合与调度粒度](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#融合范围与调度粒度都受真实资源约束)，已承载机制判断。版本分支与受限 benchmark 仅留日报，不加第二段核心论证。

### LFM2-VL：移植证据不是原实现等价

[b6183 exact patch](https://github.com/ggml-org/llama.cpp/commit/65349f26f2299e06477ec8e85e46243046801358.patch)的 `LFM2VLModel` 区分文本 backbone 与 mmproj 张量，CLIP 路径接入 SigLIP2 NaFlex 位置插值；处理网格量化到 patch size × projector scale 的倍数，再经 pixel unshuffle 输出较低空间格点的投影 token，代码目标区间 64–256 token，不外推任意纵横比硬界。与 [08-12 作者原实现说明](https://www.liquid.ai/blog/lfm2-vl-efficient-vision-language-models)对照，后者还说明 1.6B 的缩略图与分块；此集成 diff 看到的是 resize/pad 后送入一份图像，不证明模型原部署流程逐输入一致。

#15347 报告 CPU/CUDA、五个图像尺寸、F32/F32 与 Q4_0/Q8_0（backbone/mmproj）的 smoke 示例，没有对官方实现的成对质量或稳定延迟控制；明确不采用作者局部日志作性能数字。Ch23 已具体要求按实际网格、aspect policy 和 consumer 验质量/资源，现有书稿无需因新增一个后端适配而写重复内容，记仅报告。

## 唯一 Books 变更建议

**Owner：`INFER-TENSORRT-LLM`，Ch49** [Quantized Artifact 的 Portability 必须包含 Scale Semantics 与 Kernel Path](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#quantized-artifact-的-portability-必须包含-scale-semantics-与-kernel-path)。现有相邻两段是整份 artifact/scale 与执行器/ISA 联合绑定、不能重解释 scale、跨硬件需单独证明；没有这条从**存储张量 dtype → lowering 后的临时结果 dtype → 目标 kernel 资格**的具体链。建议在两段之后、Semantic Portability 前加一段，保原高精度回退和跨硬件约束，不另归 Ch23/Ch54：

> 整包精度策略不是每个算子的类型合同。以 llama.cpp 的视觉 patch embedding 为例，该版 Conv2D lowering 把权重 dtype 传给 IM2COL 的输出；CUDA 路径只接受 F16/F32 输出，因而即使卷积权重只为展开步骤提供形状，导出成 BF16 也可能使这条图无法执行。修正是在 mmproj 转换器为该张量保留受支持的 dtype，而不是要求整包回退或宣称新增 BF16 kernel。发布时同时验精确转换器、逐张量 dtype、实际 lowering/backend 和视觉分支 smoke，不能仅验容器能读或语言主干能跑。

作者未动 Books。2026-11-22 主会话通知：精确证据已独立复核，Ch49 唯一差额已写入，Zeno 写后复核通过。作者只读确认 Ch49 正文和尾注均存在 `SF-2025-LLAMA-CPP-15367`，不代记独立通过。整日复核仍由主会话处理：本窗两侧 arXiv 正控、行业历史目录缺口及代表性排除样本见[来源笔记](SOURCES.md#排除样本与安全信号交复核)。若有改判，仅重开受影响条目。

作者交接完成：本日 README 与本日 `_sources` 的写入 ownership 释放给主会话；整日签署、索引和 State 同步均不由作者执行。
