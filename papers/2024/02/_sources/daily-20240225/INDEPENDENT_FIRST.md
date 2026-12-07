# 2024-02-25｜首批准入独立校准

复核者：Aquinas（非 02-25 日报作者）。只回读[本日发现](DISCOVERY.md)的四个补丁、点名排除及原榜，不替代日报证据、Books 判断或日级验收。来源窗为北京时间 2024-02-24，即 UTC `[02-23 16:00,02-24 16:00)`；不领其他日期。

## 准入决定

直接查 GitHub PR 对象（`base=master`、`merge_commit_sha` 与实际补丁一致）：四项 `merged_at` 分别为 [#5690](https://api.github.com/repos/ggml-org/llama.cpp/pulls/5690) `02-23 18:39:14Z`、[#5684](https://api.github.com/repos/ggml-org/llama.cpp/pulls/5684) `02-23 19:31:55Z`、[#5566](https://api.github.com/repos/ggml-org/llama.cpp/pulls/5566) `02-24 11:28:55Z`、[#5676](https://api.github.com/repos/ggml-org/llama.cpp/pulls/5676) `02-24 14:23:52Z`，均落本窗。#5684 的提交详情是 `19:31:54Z`，与合入字段相差一秒、同一北京日；不互相改名。PR 创建、提交分组及后续版本不替代本次合入。

| 精确补丁 | 准入与审阅边界 |
| --- | --- |
| [#5676 `4c4cb30`：IQ3_S](https://github.com/ggml-org/llama.cpp/commit/4c4cb30736582cacb1a164a9d4bc8e17b1014be7) | **准入，2 + 2 + 2 = 6。** 定点深入核量化块、混合配方和各后端消费边界。精确版 `ggml-quants.h` 中 `QK_K=256` 为 110 B/256 权重，即 3.4375 bpw；`QK_K=64` 的 CPU 声明用两个 scale 字节，不能套同一比率或默认所有后端均支持。`IQ3_M` 是混合配方，具体分支可改成 `Q4_K` 或 `Q5_K`，不是另一种通用固定 3-bit kernel。CUDA/Metal/CPU 有对应差分，不由代码存在推出设备运行成功、所有布局可用或合并日志里的历史速度/PPL 属于最终版。 |
| [#5566 `525213d`：server 初始化和状态汇总](https://github.com/ggml-org/llama.cpp/commit/525213d2f5da1eaf4b922b6b792cb52b2c613368) | **改判准入，2 + 2 + 1 = 5；只审服务器行为。** 模型加载前仍 `bind_to_port()`；同版本 `httplib.h` 的底层建 socket 在 bind 后即 `listen()`，只有 `listen_after_bind()` 的 HTTP accept/处理线程被移到模型加载和初始化后。不能写 TCP 端口原先开、现在要等加载才监听；TCP 探针也不能当 HTTP readiness。slot 汇总从 `available()`（`IDLE && command == NONE`）改为按输出中的 `state == IDLE` 计数；`IDLE+LOAD_PROMPT` 会进入报告的 idle 计数，但分配器仍照 `available()`。`/health` 的 `fail_on_no_slot` 用汇总 idle 数判定，不能再把该汇总直接当可立即调度人数。按行为/可靠性变化定点深入，未运行测试，不报实际启动延迟或断言全面消除竞态。 |
| [#5690 `54fbcd2`：Gemma GGUF 元数据](https://github.com/ggml-org/llama.cpp/commit/54fbcd2ce6c48c9e22eca6fbf9e53fb68c3e72ea) | **保留为既有 Gemma 导出链的正确性修订，不重复评分；窄深审。** Gemma 的 `set_gguf_parameters()` 补写 `add_file_type(self.ftype)`；同版本 writer 将值作为 `uint32 general.file_type` 写入。loader 先由实际张量类型猜测文件类型并带 `GUESSED`，存在该键才采用声明值。该 patch 改的是缺失的文件级元数据，不改变 `write_tensors()`、每张量 dtype 或量化 kernel；旧文件存在猜测路径，不等于原先必加载失败，也不把纠错归成 Gemma 首发。未转档，不能推广到所有历史制品或其他 reader。 |
| [#5684 `fd43d66`：server 接通 K/V 类型参数](https://github.com/ggml-org/llama.cpp/commit/fd43d66f46ee3b5345fb8a74a252d86ccd34a409) | **不另作机制候选；原始记录留版本事实。** server patch 只有参数帮助与解析；同版 `common/common.*` 已有 CLI、两个 `f16` 默认值及从字符串到 `cparams.type_k/type_v` 的转换。它确实使服务入口可独立选择 K/V，但没有新增 KV 存储格式、量化方法、kernel 或支持矩阵。和 #5676 的权重量化不是同一增量，不拼成一个 KV/权重量化收益。 |

后续参照：#5566 的部署含义可向 `INFER-REQUEST-LIFECYCLE` 的 readiness 与实际容量语义校对，#5690 只核制品元数据生产/消费，#5676 按静态与运行证据分账；本次未作 Books 最终处置，不授写权。

## 点名排除与来源边界

- [#5699 PR](https://api.github.com/repos/ggml-org/llama.cpp/pulls/5699) 合入 `2024-02-24T18:16:04Z`，实际北京 02-25 02:16:04，窗外；不能回填为 #5566 已解决的并行 slot 机制。
- [DeepMind 目录页](https://deepmind.google/research/publications/77946/)标 02-24；同题同作者同摘要已经出现在 [02-14 CS 原榜 Cross #359](https://web.archive.org/web/20240214020140id_/https://arxiv.org/list/cs/new#item359)。[arXiv 版史](https://arxiv.org/abs/2402.08164v1) v2 直到 02-26 22:12:37Z 才提交；DataCite 的原 DOI 登记在 02-14，当前字段 `version=2`，不单独作精确 v1 证书。目录重登不是本窗首次公开或已证实的修订。用户社区拒答帖仅是报告现象，不能当作厂商版本事故或受控证据。
- 实读[当窗 arXiv 快照](https://web.archive.org/web/20240224033026id_/https://arxiv.org/list/cs/new)的本地共享原件，SHA-256 `dbd6907bbf6b5b3657e2b5b310fd12c829be95464c3c7c71f2ae3d7c464c35f4`，三段标题均为 Fri, 23 Feb 24，末项 662。只核旧榜归属，不作整窗无遗漏推断，不重筛旧榜，不用 Catchup。
