# 2024-01-07 Daily 非作者首批与终审回执

复核者：Aquinas（非作者）。对象：[日报实际投影](../../07/README.md)及[发现记录](DISCOVERY.md)。唯一来源窗为北京时间 2024-01-06，即 UTC `[2024-01-05T16:00Z, 2024-01-06T16:00Z)`。未用 Catchup，未访问暂停的混元。

## 首批校准

- 重取 arXiv CS [早档](https://web.archive.org/web/20240106050235id_/https://arxiv.org/list/cs/new)、[右缘档](https://web.archive.org/web/20240106150152id_/https://arxiv.org/list/cs/new)，与[前一日原榜](https://web.archive.org/web/20240105050243id_/https://arxiv.org/list/cs/new)分别解析标题和 ID。均是 Fri, 5 Jan 24 的 New 206、Cross 27、Replacement 168；401 个唯一 ID 且三栏有序 ID 摘要同为 SHA-256 `6cca37c1528407bc00ed8dd64f7dd57117cbd681e05d2aedb5639baa4b4530d4`。`2401.01952` 与 `2312.12728` 分别是前一日新稿与修订跨日留存。重做 [DataCite 登记查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered:%5B2024-01-05T16:00:00Z%20TO%202024-01-06T15:59:59.999Z%5D&page%5Bsize%5D=2)返回 `total=0,totalPages=0`。依据是旧榜实物和登记边界，不推定所有非例行或架外公开为零，也不将提交时间等同于公告。
- 从 [主线原页](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-01-05&until=2024-01-07)解析 master 的 `commitGroups`，三组 10/2/7 合计 19，首尾跨窗且无后页。筛 `committedDate` 而非邮件补丁的作者日期，当窗 7 条。下列时间均为北京时间 01-06。

| 时间 / 精确版本 | 非作者判定 |
| --- | --- |
| 00:02:06 [1bf681f](https://github.com/ggml-org/llama.cpp/commit/1bf681f90ef4cf37b36e6d604d3e30fc57eda650.patch) | [whisper.cpp #1714](https://github.com/ggml-org/whisper.cpp/pull/1714) 已于 01-03T13:39:44Z 合入。llama.cpp 本窗只记下游重要修订，不重评分。后端函数与 vtable 从 void 改 bool；Metal command buffer 非 completed 时返回 false，wrapper 在失败处跳过正常成功分支的同步；CPU/CUDA 正常返回仍为 true，plan 路径未改。[同 SHA 的 llama.cpp](https://github.com/ggml-org/llama.cpp/blob/1bf681f90ef4cf37b36e6d604d3e30fc57eda650/llama.cpp#L6763-L6767) 中主推理 helper 与两处状态拷贝仍未消费此返回值；不宣称调用方传播、重试或恢复。 |
| 00:02:06 [91d3887](https://github.com/ggml-org/llama.cpp/commit/91d38876dfa10332359ac671b62353aeceb448d3.patch) | [ggml #681 的合入记录](https://api.github.com/repos/ggml-org/ggml/pulls/681) 为 01-05T14:30:52Z，原补丁只动 Metal loader。本窗下游把 CMake shader-debug 输出改成 `default.metallib`，改 loader 查找并移除 SwiftUI 自定义预编译规则；仍有 .metal 资源。源码回退条件是没找到预编译库路径，不是任意加载失败。属同一名称合同的下游重要修订，不重评分；不外推所有 Xcode/CMake 配置、数值或性能。 |
| 00:02:06 [d061bf9](https://github.com/ggml-org/llama.cpp/commit/d061bf9405cc5fd50792fb2dbdff9c9ea53d6bf9.patch) | 只改 Q2_K 的 2.5625→2.625 bpw 注释，原块字段与大小断言不改；不认定量化实现、块布局或整模型位率变化。 |
| 00:02:44 [be36bb9](https://github.com/ggml-org/llama.cpp/commit/be36bb946a6336238e92706464de6a30495fe825.patch) | Nix 文件中的 TODO 拼写；没有改包依赖或构建。 |
| 00:04:40 [#4134 / eec22a1](https://github.com/ggml-org/llama.cpp/commit/eec22a1c6378d9a013943cbddb4330c0da621442.patch) | 只在 BLAS 已找到、未提供 include dirs、OpenBLAS vendor 分支先探 `openblas64` 再探 `openblas`；命中的是头文件路径，实际链接仍取 `BLAS_LIBRARIES`，见[完整同版 CMakeLists](https://github.com/ggml-org/llama.cpp/blob/eec22a1c6378d9a013943cbddb4330c0da621442/CMakeLists.txt#L224-L282)。版本兼容事实，不授 ABI、LP64/ILP64 自动选择或 GEMM 效益。 |
| 17:40:24 [#4783 / 96e80da](https://github.com/ggml-org/llama.cpp/commit/96e80dabc6e73ff68b09b68947b1fc25883c5094.patch) | translate 示例接入可选 CLI 参数并不再固定 `-ngl 0`；不是纯注释，也不是新增 GPU offload 或翻译机制。 |
| 23:12:59 [#4797 / c75ca5d](https://github.com/ggml-org/llama.cpp/commit/c75ca5d96f902564cbbbdd7f5cade80d53c288bb.patch) | SwiftUI 从 context 改传 model，[同版头文件](https://github.com/ggml-org/llama.cpp/blob/c75ca5d96f902564cbbbdd7f5cade80d53c288bb/llama.h#L610-L613) 声明 `const struct llama_model *`，[实现](https://github.com/ggml-org/llama.cpp/blob/c75ca5d96f902564cbbbdd7f5cade80d53c288bb/llama.cpp#L10733-L10735) 读模型词表的 `special_eos_id`。长度结束条件保留，只采历史 binding 纠错，2+1+2=5，按纠错影响面深审。不是新的 EOS 判定、采样算法或对流式故障的全面修复。 |

## 整日复核

- 三项实际候选全核，主线另四条排除全核；包括兼容性反例 #4134 和 Q2_K 纠错。未跑旧工具链、依赖矩阵、Metal 真机或服务回归。Ch49 实际的[状态与接口验证](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#验证执行计划数值接口与状态分别负责)与[分发/目标执行及回归条件](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#lowering-与低精度执行都需要可回归的-commit-boundary)覆盖前两项可泛化约束；不表示已记具体旧版故障。EOS 是单调用点的版本纠错，仅报告。无必要 Books 写入。
- 14 个每日 ID 的报告状态逐行核对，外加已触发的 llama.cpp 和具名表外项；没有把其余按需源或宽机构列表纳入新队列。原件样本：OpenAI 的右邻 `Research index`、Anthropic 98,272 B Research 页的 01-14 条目、Meta 246,589 B 的精选页均不等于无遗漏的精确日库；[Google 当窗解压原件](https://web.archive.org/web/20240106094606id_/https://research.google/pubs/)重计 15 个论文详情路径，确含 MetaMix，和[同题同作者 2023 原稿](https://arxiv.org/abs/2311.06798v1)相比不是本窗贡献。DeepSeek 具名稿 `2401.02954` 不把提交当公告；[OpenChat 官方新闻](https://github.com/imoneoi/openchat#-news)只有 01-06 日级版本公告，[HF 历史](https://huggingface.co/openchat/openchat-3.5-0106/commits/main)首批在 01-07，旧 C-RLFT 和版本指标不另计机制。
- Seed 按官方 API `x-tt-locale: US` 重拉论文页 0/20/40，升序各页 18/17/12，降序各页 19/18/10；两方向合并仍是 47，声明为 52，最早为北京时间 01-19。2024 博客 US 与 CN 各实际可见 2 项，都在 10/12 月；不把分页耗尽等同于全部实体返回。Qwen、百度、MiniMax、Kimi、Z.ai、DeepSeek 和 MiMo 等其余来源以报告明确的入口止点和外部限制为范围，未重新穷举全站。混元只有用户解除暂停才重开。
- [#4800](https://github.com/ggml-org/llama.cpp/discussions/4800) 原讨论北京时间 01-07 01:25:37，窗外。[它所链接的 HF 提交史](https://huggingface.co/api/models/ikawrakow/mixtral-8x7b-quantized-gguf/commits/main)却有本窗 01-06 17:35:37 的 `60c825d`，[固定树](https://huggingface.co/api/models/ikawrakow/mixtral-8x7b-quantized-gguf/tree/60c825d236aa33d6c221b56abea4eb31e114b02a)实见 6 个 GGUF 对象，只证明提交记录/制品身份。定点查该 HF 仓根页面 01-05～07 CDX 返回空，精确仓址检索未见窗内公开见证；后来的讨论不能把对象可见性回推至提交时刻。不入候选、不取性能结论、不进 Books；只在有窗内可访问的原档、绑定该精确树的同期公开链接或宿主可见性记录时重开制品。未挪任何候选日期。

结论：本日通过。只对已审范围签收；§5 保留的真实外部门槛不是来源全覆盖。未写 Books、Learning State 或索引。
