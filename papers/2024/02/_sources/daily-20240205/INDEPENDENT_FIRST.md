# 首批独立校准：2024-02-05 Daily

- 复核者：Codex 续班对话，非本日作者；北京时间 `2026-12-03T15:40:04+08:00`。报告日 2024-02-05，来源窗北京时间 2024-02-04，UTC `[2024-02-03T16:00:00Z, 2024-02-04T16:00:00Z)`。
- 本轮校准 [当日发现记录](DISCOVERY.md) 的 arXiv、Qwen1.5、6 个 llama.cpp 主线提交及代表排除。其他机构停点、日报投影、Books 与 §6 留待最终非作者检查；未跑历史构建、GPU 测试或模型评测。

## arXiv：抓取在窗，公告不在窗

- 实读[回放标识 20240204020310](https://web.archive.org/web/20240204020310id_/https://arxiv.org/list/cs/new)对应共享原件 `/private/tmp/asd240102-boards/20240204-20240204020310.html`，SHA-256 `db3db5f1fd7fcd06051bc3c2b5f02121950eb0890e1f1b7d0f9e0be5e8136448`。CS 页面 H3 三段均为 `Fri, 2 Feb 24`，New 379（2402.00002 至 2402.00868）、Cross-list 49（2402.00014 至 2402.00833）、Replacement 215（1902.09604 至 2401.17910）；643 条，页首尾 total 643、最大 2000，只有 `skip=0` 的容量切换。旧榜共 643 条只按日期拦截，不当本窗逐篇初筛量。
- [同期排期](https://github.com/arXiv/arxiv-docs/blob/13add154e884df8501b38a929340c452660dac29/source/help/availability.md#L10-L43)的下一常规批次当地周日 20:00，为北京时间 02-05 09:00，已越窗尾。[本窗 DataCite](https://api.datacite.org/dois?query=registered%3A%5B2024-02-03T16%3A00%3A00.000Z%20TO%202024-02-04T15%3A59%3A59.999Z%5D&client-id=arxiv.content&state=findable&page%5Bsize%5D=1)独立复算为 `total=0,totalPages=0,page=1`。三者支持本窗无可确认的常规 CS 公告，不证明旧 DOI 无修订；只在发现具名的窗内版本或公告原件时定点重开。

## Qwen1.5：保留此次公开发布，范围限定到首发制品

- [官方博客](https://qwenlm.github.io/blog/qwen1.5/)和[官方 RSS](https://qwenlm.github.io/blog/index.xml)同指向 02-04；RSS 原值为 `Sun, 04 Feb 2024 13:33:00 +0800`。独立实读 [20240205162344 UTC 英文回放](https://web.archive.org/web/20240205162344id_/https://qwenlm.github.io/blog/qwen1.5/)，87,204 bytes、SHA-256 `c886a60b5f69c709e15984a87968c5c12c20d8f7975402ed375699abff0f5bb0`。近同期正文明确首发 0.5B/1.8B/4B/7B/14B/72B 六档、base/chat 与若干量化制品，并写明从 Transformers 4.37.0 可用原生实现。现页混有后续尺寸和 MoE，不能回填首发。
- [7B 固定配置](https://huggingface.co/Qwen/Qwen1.5-7B/raw/9dedb0ec5a2e89303a5123f4cf1701460805f82c/config.json)对应配置提交 02-03 07:38:31Z，[72B 固定配置](https://huggingface.co/Qwen/Qwen1.5-72B/raw/a3dcaf7d3ae0ee874e4a2f92817037903fcac5e4/config.json)为 02-03 07:39:27Z。是现可回查的仓历史，不证明 02-03 已公开可下载，不能据此改发布归属。两制品均为 `Qwen2ForCausalLM`、`model_type=qwen2`、`max_position_embeddings=32768` 与 `use_sliding_window=false`；Q/KV 头分别 32/32、64/64，[v4.37.0 实现](https://github.com/huggingface/transformers/blob/v4.37.0/src/transformers/models/qwen2/modeling_qwen2.py#L215-L229)的 KV 分组因子为 1，故这两份为 MHA，不推断整个家族、后续 Qwen2 正式发布、GQA 或 SWA。
- 准入点是模型配置、权重与 tokenizer 可以交给上游原生加载器，而不是靠附带私有模型实现；这是制品与消费者的兼容边界，不是 Attention 创新。早期博客的 L-Eval 和对齐结果为作者指定协议，不能证明 32K 普遍有效、DPO/PPO 贡献可分离或跨运行时等价。Ch35 的制品与目标消费者回归是合适的比较点，尚不在本回执验收 Books。

## llama.cpp：6/6 精确版，按机制分开

独立解析[官方主线](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-02-03&until=2024-02-05)的 `payload.commitsRefRoute.commitGroups`，首尾 UTC 02-05 18:33:00 / 02-03 08:11:37，24 条中 6 条当窗、18 条仅核日期；不查开发支线。下表时间为 02-04 北京时间主线纳入，不是作者编写时间或 PR 开启时间。

| 精确主线事件 | BJT | 独立判断 |
| --- | --- | --- |
| [#5302 imatrix 工具](https://github.com/ggml-org/llama.cpp/commit/5ed26e1fc9fab4ce96ecf2d84183fe45bdcab0d4.patch) | 16:39:58 | **保留校准制品复用机制并深入边界。** 相对于 [旧收集器 #4861](https://github.com/ggml-org/llama.cpp/pull/4861)，`--continue-from` 装入已有统计后继续扫描，`--from-chunk` 只切输入前缀，不认证游标、语料及模型对应。反面的关键证据是 `--combine` 逐文件调用 `load_imatrix(true)`，只是不清整个 map；同名项的 values 和 `ncall` 后读覆盖前读，不累加样本，只有互不重叠的键能共存。不能作分片全量合并、恢复等价或量化质量保证。 |
| [#5301 Intel Vulkan](https://github.com/ggml-org/llama.cpp/commit/e920ed393d989ed35625ddaf182ebb52cda07fcd) | 01:15:00 | **深审原 Vulkan 后端 #2059 的重要修订，不作全新后端。** 比较精确版及父提交 `52bb63c7082c859c3f1dfc527227e6a95b299c7c`：[shader 生成](https://github.com/ggml-org/llama.cpp/blob/e920ed393d989ed35625ddaf182ebb52cda07fcd/ggml_vk_generate_shaders.py#L158-L200)中若干反量化中间值改走 float，Intel 的矩阵乘选择偏小 pipeline；有校验/测试入口。ARC/K-quant 的错值是 PR 所报场景，driver 归因未独立证实，也没有关闭所有 FP16。[最终函数表](https://github.com/ggml-org/llama.cpp/blob/e920ed393d989ed35625ddaf182ebb52cda07fcd/ggml-vulkan.cpp#L4773-L4790)的 set/get/copy async 与 synchronize 四个外部槽仍为 NULL，父版也如此。内部传输改动不等公开异步 API 或可重叠执行。若日报已有 [#2059 原版](https://github.com/ggml-org/llama.cpp/commit/2307523d322af762ae06648b29ec5a9eb1c73032)有效审阅，链接母记录后写“不重复评分”。 |
| [#5309 nvcc flag](https://github.com/ggml-org/llama.cpp/commit/3cc5ed353c07201d8d5b98b0a4713ab633da6d04.patch) | 03:14:59 | **工具链纠错信号已实核，可留版本上下文。** Makefile 普通分支增加 `-O3`，`LLAMA_CUBLAS` 的 `-use_fast_math` 改追加，避免覆盖已有 `MK_NVCCFLAGS`；最终参数进入 nvcc。原 Jetson 分支命令已有显式 `-O3`，不外推所有路径。PR 作者自述其机器无性能变化；无定量测试，不能写为计算内核提速或 CMake 改动。 |
| [#5298 Windows CMake](https://github.com/ggml-org/llama.cpp/commit/277fad30c60ef3559dc2d01b19d05e659d40a824.patch) | 12:18:51 | **真实构建资格纠错，不能与日志一并排除。** 布尔 `option()` 改成默认 `0x602` 的 `CACHE STRING`；本版 CMake 确实用此值定义 `_WIN32_WINNT`。[PR](https://github.com/ggml-org/llama.cpp/pull/5298)记录未显式传值时旧默认成 OFF，作者的 MinGW/JNI 构建失败；不能升格为新运行时机制、全 Windows CI 或实测通过。建议日报独立记录受影响的版本兼容边界，Books 不增版本特例。 |
| [Nix Vulkan](https://github.com/ggml-org/llama.cpp/commit/60ecf099eddfe70fec797ef6790572e452054add.patch) | 03:13:07 | **排除独立后端机制，保留分发上下文。** Nix 增可选 `useVulkan`、headers/loader 依赖和 `LLAMA_VULKAN` CMake 开关，新 flake 包选择既有后端，Darwin 受限。补丁头 `Date` 为 01-28 作者时间，不能拿来否认 02-04 主线纳入，也不证明打包可运行。 |
| [#5310 nvcc banner](https://github.com/ggml-org/llama.cpp/commit/3c0d25c4756742ebf15ad44700fabc0700c638bd.patch) | 03:15:13 | **排除：编译器版本信息。** 仅在 `LLAMA_CUBLAS` 分支打印 nvcc 版本，不改变编译参数、工具链选择或运行时。时间紧邻 #5309 不是同一个纠错。 |

分层：6/6 读到精确补丁或精确版与父版比对。除 imatrix、Vulkan 的有效增量外，CUDA flag 和 Windows CMake 的纠错信号逐项查了消费路径，Nix 打包与工具版本输出各核一项。Qwen 配置提交日和 arXiv 旧榜是两种不同的日期排除，不计作新候选。待作者汇总其余来源，再复核终稿 §2–§6；本文件不签 §6。
