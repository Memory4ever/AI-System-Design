# W26 独立复核回执

- 复核者：`Arendt`（非报告作者、非 Books 写入者）
- 检查时间：2026-12-08T15:26:48+08:00
- 首轮结论：未通过。窗口、来源账和三个已列主判断通过定点复核；当时两个同版本的重要工程差额尚未在作者正文处置。最终结论见下方补证回读。

## 来源、时钟与抽检

- 北京时间 2024-06-23～06-29。逐份检查 [06-24～06-30 的实际报告与 §6](../../_sources/DAILY_REUSE.md#2024-w26)：七份路径、前一完整自然日、完成字段和独立「通过」互相对应。只复用原日证据，不重抓。对 [具名触发账](../../_sources/DAILY_TRIGGERS.md)与实际 §2，W26 登记的 OpenReview 是 [06-29 N258 较早同题稿](../../../06/29/README.md#2-来源覆盖)：原件 ChallengeRequired，按原材料身份和合法的同期原件恢复条件保留，未重试。混元保持暂停。
- 实点共享正式 [A](../../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) **0**、正式 [B](../../_sources/RELEASES_B.md#全年-github-release-时钟索引) **6**、[PyPI](../../_sources/PYPI.md#2024-w26) **5**。B 是 Ray 2.31.0、Transformers 4.42.0/.1/.2/.3、FlashInfer 0.0.7；其中前五有对应包账，FlashInfer 用先前实取正式对象。Ray 的 UTC 前夜、HF 三个 post-release patch、FlashInfer 正式对象分别按本窗实际北京时间计，均不由包名或 tag 假定另一个时钟。未重试 FlashInfer 受限的 Release API，确版公开 diff 另核。
- 分层核三条未重列路径：[06-28 Daily Gemma 2](../../../06/28/README.md#4-证据与知识整合)已经审模型局部／全局层及两种 softcap，不能用 4.42 适配重报模型；[W25 旧 FlashInfer](../../2024-W25/README.md)的 split-KV/GQA 不因 v0.0.7 再列；[Ray 2.31.0 公告](https://github.com/ray-project/ray/releases/tag/ray-2.31.0#ray-serve)中的 2.32 Serve 默认值是预告。未逐项重扫非关键排除，机构、旧正式对象和日级具名缺口照作者 §2/§5 范围隔离。

## 逐项实际复核

| 家族 | 已核原件与通过范围 | Books |
| --- | --- | --- |
| Ray 2.31.0 | [#45919](https://github.com/ray-project/ray/pull/45919.diff)实核两条归还路径先取消匹配的待处理 lease，取消原因分别为 intended 与 placement group removed；已租 worker 的销毁是另一动作。另核 [#45854](https://github.com/ray-project/ray/pull/45854.diff) 的恢复清理，以及 [#46135](https://github.com/ray-project/ray/pull/46135.diff) 只在文件读 preserve-order 时切去该任务的多线程读取，不是全 DAG 保序。不推任意故障时 fencing 或活性。另有 #45882 未在正文处置。 | 仅报告；不改 Ch63 的资源交付阶段 |
| Transformers 4.42 | 逐版核 [#31661](https://github.com/huggingface/transformers/pull/31661.diff) 的 HybridCache 未知长度回退、[#31670](https://github.com/huggingface/transformers/pull/31670.diff) 的 Gemma 2 FlashAttention 2 分支不再套通用局部 mask、[#31698](https://github.com/huggingface/transformers/pull/31698.diff) 的 eager attention 分数在 mask 前做可配置 tanh softcap。末项不是词表输出截幅，也不替其它后端证明等价。 | 仅报告；沿用原日已验模型机制 |
| FlashInfer 0.0.7 | [#343](https://github.com/flashinfer-ai/flashinfer/pull/343.diff) 删除旧 padded batch decode 的 Python/C++ 入口、构建实例和 kernel；paged 消费 page indices/indptr、尾页有效长度，非简单重命名。保既有 paged 机制，不声称本次首发或保证性能。另有 #339 未在正文处置。 | 页表与尾页约束已由 [Ch47](../../../../../books/part-05-inference-system/47-pagedattention.md#逻辑连续物理离散)承载，不另写 |

## 两处作者补证

1. [FlashInfer §4](../README.md#4-证据与知识整合)：实核 [#339](https://github.com/flashinfer-ai/flashinfer/pull/339.diff)、[v0.0.7 CHANGELOG](https://github.com/flashinfer-ai/flashinfer/blob/v0.0.7/CHANGELOG.md) 和[固定 hook](https://github.com/flashinfer-ai/flashinfer/blob/v0.0.7/include/flashinfer/attention/logits_post_hook.cuh#L24-L54)。它把已有固定 softcap 改为调用方可给的值；正值走参数化 softcap，零保无 softcap，设备实现带内部 softmax 尺度。和 #343 删入口、Gemma 2 词表输出 softcap 均分开。只说明该版本中消费 attention 分数的接口和分流，不推所有 dtype、布局或后端等价。请在同一家族 §4 处理，不重复评分。
2. [Ray §4](../README.md#4-证据与知识整合)：实核 [#45882](https://github.com/ray-project/ray/pull/45882.diff)。在有 callable 实例但初始化尚未结束时，优雅关闭也可尝试析构；没有可用实例时跳过，已初始化与未完成初始化的异常记录分支不同。仍须考虑构造器未设置的状态，不能推清理一定成功、有界停止或任何资源／业务副作用已经撤销。它与 placement-group lease、已租 worker 销毁分开。请在同一家族 §4 明确处置，不重复评分。

回读仅需复核这两处实际字句与 Books 不写判断；不再扫七日。未运行历史代码或测试，没有 Books POST。

## 补证回读与终验

2026-12-08T15:30:47+08:00，`Arendt` 回读作者在 [§4](../README.md#4-证据与知识整合) 实际落的两段，结论通过。

- Ray #45882：核原差分的关闭调用条件和 `self._callable is None` 早退。有对象可尝试析构，不保证成功；排空仍由初始化条件限定，两条日志分支不作为构造阶段的真值。报告未推 placement group 资源已返回或业务 effect 已撤销。Ch63 的资源交付与回收职责不变，版本析构反例仅报告。
- FlashInfer #339：对照[确版选择分支](https://github.com/flashinfer-ai/flashinfer/blob/v0.0.7/python/csrc/single_prefill.cu#L56-L61)与[确版 hook](https://github.com/flashinfer-ai/flashinfer/blob/v0.0.7/include/flashinfer/attention/logits_post_hook.cuh#L24-L54)，正值进入参数化变换，零保 `kNone`，负值由所核入口拒绝。报告已分开 padded 入口迁移和 Gemma 2 词表输出，不外推所有 kernel。Ch47 已覆盖 paged 接口涉及的页表与有效尾页；softcap 的版本参数不改长期机制，两者均无需另写。

两项与首轮所核三家族、代表排除、既有 Daily 回执及外部保留合并，W26 独立终验通过。未改书或重扫 Daily，未运行历史代码；未重试受限入口。签后 V3 校验通过。
