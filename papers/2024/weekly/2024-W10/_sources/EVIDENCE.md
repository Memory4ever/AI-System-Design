# 2024-W10 作者证据与验收交接

范围：北京时间 2024-03-03～03-09（UTC `[2024-03-02T16:00:00Z, 2024-03-09T16:00:00Z)`），03-10 周日汇编。独占作者目录 `2024-W10`；不编辑 W01、共享索引或 Learning State，不自行签 §6。

## 七日复用

| 日报 | 窗内来源日 | 停点 |
| --- | --- | --- |
| [03-04](../../../03/04/README.md) | 03-03 | 实际 §6 通过；复用 llama.cpp 合入与周末 arXiv 页界。 |
| [03-05](../../../03/05/README.md) | 03-04 | 实际 §6 通过；复用公告回放、Claude 3、llama.cpp、具名 OpenReview 及已有 Books POST。 |
| [03-06](../../../03/06/README.md) | 03-05 | 实际 §6 通过；复用 arXiv/TripoSR/SD3、llama.cpp 与独立 Books 记录。 |
| [03-07](../../../03/07/README.md) | 03-06 | 实际 §6 通过；RT-Sketch/MaskDiT 仅复用早稿/修订证据。 |
| [03-08](../../../03/08/README.md) | 03-07 | 实际 §6 通过；复用公告、具名 llama.cpp 与 LM Evaluation Harness #1533/#1536。 |
| [03-09](../../../03/09/README.md) | 03-08 | 实际 §6 通过；复用公告、R2I/ALOE 的早稿边界。 |
| [03-10](../../../03/10/README.md) | 03-09 | 实际 §6 通过；复用周末原榜/Mamba 合入和 Answer.AI 主机容量撤回，均不移日；该纠错附有 03-06 原发可供点查。 |

逐份核对文件题名、窗口、完成状态和 §6。对四个家族按名字、版本和具名事件定点查七日 README 与相应 `_sources`：两版 DeepSpeed 和 FlashInfer 的发行未在 Daily 独立审阅；FP6 旧稿及旧博文不另计。03-10 日报明确从该日窗口排除的 Answer.AI 初发在 W10 窗内；其另一天容量纠错已验收，不重报。NCCL 发行另按 `ncclCommSplit` 和版本定位确认，保代表排除。机构源复用 [INSTITUTIONS](../../_sources/INSTITUTIONS.md)，工程入口复用 [A](../../_sources/RELEASES_A.md)、[B](../../_sources/RELEASES_B.md)、[PyPI](../../_sources/PYPI.md) 的实际分页和日期。没有重查 Daily 的厂商组、arXiv 分类或被暂停入口。

## 正式 Release A 恢复后的 W10 切片

复用 [同一官方 API 恢复收据](../../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) 的 9 个实际分页及 85 个年度窗口内对象，按原 W10 窗口选取，不另扫。W10 共两件：

| 正式对象 | UTC `published_at` / 北京日 | 对象 ID | 处置 |
| --- | --- | --- | --- |
| DeepSpeed v0.13.5 | `2024-03-06T01:16:25Z` / 03-06 | 144970607 | 已审 #5216，早先官页分钟值补为精确对象时钟；候选日期不变 |
| DeepSpeed v0.14.0 | `2024-03-08T01:10:38Z` / 03-08 | 145388109 | 已审 FastGen/FP6 与单列的 Top-2 分支；不重复入选或移动日期 |

PyTorch、Megatron-LM、verl、vLLM、SGLang 无当窗正式对象；Triton 全年正式对象为空但裸 tag 公开时钟仍为外部缺口。NCCL 属 B，原 API 恢复后 `v2.20.5-1` 与其余七个具名旧对象均 404、有剩余额度，见 [B 停点](../../_sources/RELEASES_B.md#nccl-旧档与受阻)。只证对象当前不可取得，不否证版本发布；仍仅采用 NVIDIA 确版档及 PyPI 支持的边界。

## 作者首批准入与代表排除

| 处置 | 事件与日期依据 | 最少读件／不采用 |
| --- | --- | --- |
| 准入通过，3+1+2=6；正确性局部深入 | DeepSpeed v0.13.5，GitHub 官页 03-06 UTC 01:16，包 `01:17:22.260500Z`，BJT 同为 03-06。 | [Release](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.13.5) → [#5216.diff](https://github.com/deepspeedai/DeepSpeed/pull/5216.diff) → 确版 `partition_parameters.py` 的 `_partition_param_sec`。保真实未填充尾部、临时 current stream 同步与后续 all-gather 读可靠性；不称全局 barrier、普遍 race 修复、吞吐改善。 |
| 准入通过，3+2+2=7，深入 | Answer.AI FSDP+QLoRA [初发](https://www.answer.ai/posts/2024-03-06-fsdp-qlora)官页及 `dcterms.date` 同为 03-06，日签无时刻，落窗不涉周边界。 | [bnb #970](https://github.com/bitsandbytes-foundation/bitsandbytes/pull/970) 01-17 已合入，明确默认 uint8、特定浮点载体及原测试条件，故不重报 4-bit 格式或早期提交。读同周 [loader L189–215](https://github.com/AnswerDotAI/fsdp_qlora/blob/a920ad4942c968b8c5fc5b6b1b6456e5e1ae246f/train.py#L189-L215) 与 FSDP 构造 L692–706，仅采可复查的 rank 初始化和广播配套。固定 commit 是 03-09 的可核近邻，不说它是 03-06 的初始 SHA。03-09 只撤回并且日级已复核，不用于量产资源保证。 |
| 准入通过，2+2+2=6，标准；MoE 受影响分支定点补读 | DeepSpeed v0.14.0，GitHub 官页 03-08 UTC 01:10，包 `01:11:46.865466Z`，BJT 同为 03-08。 | [Release](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.14.0) → [#5234.diff](https://github.com/deepspeedai/DeepSpeed/pull/5234.diff)、[确版实现](https://github.com/deepspeedai/DeepSpeed/blob/v0.14.0/deepspeed/inference/v2/modules/implementations/linear/quantized_linear.py#L160-L198)、[测试](https://github.com/deepspeedai/DeepSpeed/blob/v0.14.0/tests/unit/inference/v2/modules/test_quantized_linear_module.py#L86-L137) 与 [确版发布博文](https://github.com/deepspeedai/DeepSpeed/blob/v0.14.0/blogs/deepspeed-fp6/03-05-2024/README.md#llms-serving-with-fp6)。同 release 的 [#5156.diff](https://github.com/deepspeedai/DeepSpeed/pull/5156.diff) 单独取 Top-2 采样、无丢弃下的容量与 TP 对齐；**不是** FP6 支持 MoE。 |
| 准入通过，2+2+2=6，标准 | FlashInfer v0.0.3，GitHub `2024-03-08T10:06:10Z`，BJT 03-08。无此窗常规 `flashinfer-python` PyPI 记录不否证 GitHub；不声称当时全部 wheel。 | [Release](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.3)、[#156 patch](https://github.com/flashinfer-ai/flashinfer/commit/66ee066.patch)、[paged decode](https://github.com/flashinfer-ai/flashinfer/blob/v0.0.3/python/csrc/batch_decode.cu#L185-L221)、[prefill fallback](https://github.com/flashinfer-ai/flashinfer/blob/v0.0.3/python/flashinfer/prefill.py#L253-L261)。低比特输入分派不等低比特计算全路径；不采用当前 API 的 `k_scale/v_scale` 或后续独立 FP8 MMA / append 支持。 |
| 代表排除，保版本边界 | NCCL 2.20.5，cu11/12 首包同为 BJT 03-06，时间见 PyPI。 | [2.20.5 精确发布说明](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2205/release-notes/rel_2-20-5.html#fixed-issues)的具名 `ncclCommSplit` 修补仅是 UDS 连接崩溃修复，不作新 collective 或部署语义依据。保兼容性事实，不开崩溃复现。旧正式对象已定点 404，只待同版可定日的同期证据。 |
| 同族与范围排除 | FP6-LLM [v1](https://arxiv.org/html/2401.14112v1)/[v2](https://arxiv.org/html/2401.14112v2)，v1 提交 01-25，v2 提交 03-04。 | 两个精确 HTML 的 article 归一化文字比较仅见摘要中“将公开”变为链接 standalone kernel；不重报方法或试验，保可用性线索，不从提交日定代码可见性。FastGen 使用该机制的确版交付另列。通用 CI、版本滚动、单模型兼容不另计，#5217/#5220 的确版边界在正文。 |

## 独立首批校准

主协调者实读以下原件，四个家族全部通过首批准入；仅限以下命题，不签周级 §6 或 Books PRE/POST。

| 家族 | 独立核准的精确边界 |
| --- | --- |
| DeepSpeed v0.13.5 | [#5216.diff](https://github.com/deepspeedai/DeepSpeed/pull/5216.diff)：按 `ds_numel` 未填充真实尾长截断拷贝，拷贝后 `current_stream().synchronize()`；这是临时等待，非跨 rank barrier。 |
| Answer.AI FSDP+QLoRA | [同周 `a920ad49` L193–196](https://github.com/AnswerDotAI/fsdp_qlora/blob/a920ad4942c968b8c5fc5b6b1b6456e5e1ae246f/train.py#L193-L196)：同步的是参数/buffer，`quant_state` 另建。用该提交核同窗 loader，不称 03-06 首版 SHA；既有 03-09 容量撤回不重列。 |
| DeepSpeed v0.14.0 | [确版 L172–181](https://github.com/deepspeedai/DeepSpeed/blob/v0.14.0/deepspeed/inference/v2/modules/implementations/linear/quantized_linear.py#L172-L181)：fake FP6 先存在 FP16 载体上，L179 打包成 2-bit/4-bit 两部分；不称 FP6 算术。只收 FastGen 交付差额，03-05 既有论文/博客不重复计。 |
| FlashInfer v0.0.3 | [确版 L194–212](https://github.com/flashinfer-ai/flashinfer/blob/v0.0.3/python/csrc/batch_decode.cu#L194-L212)：FP8 分支随 `q` dtype 选择，Q/KV 同用 `c_type`，输出 `nv_half`。不授 FP16 Q + FP8 KV 或所有 kernel 的算术精度。 |

## Books 比较和待独立复核

- **Ch41 原双提案对照。** W04 解决混合桶中各梯度的数值缩放职责；W10 解决次级分片的内容边界与读取时序。共用章，不共用段，不拿一次归约成功代签另一条件。以下保留原比较，不构成 W04 文稿或 PRE 结果；W10 独立 PRE 和实际写入另记。
- **Ch30 仅报告。** [QLoRA 小节](../../../../../books/part-04-training-system/30-lora.md#qlora-进一步减少冻结权重存储)已有冻结权重的量化存储、高精度计算与 adapter 更新分离。此处确版 loader 新证据只支持特定低内存 FSDP 初始化需另备解码状态，不改变 QLoRA 的数值格式、计算路径或更新目标；3 月 9 日撤回的是主机容量估算，不是训练机制，没有新口径可写入。保留工程证据，不宣称 Ch30 已描述该 loader 实现。
- Ch49 已区分存储、格式转换与实际算术；FastGen 的 `fp_quantize`、双 packed 权重和 FP16 消费，是发布实例而非新 owner。MoE Top-2 是同版不同分支，需独立验容量，不能借 FP6 验收。
- Ch45 已区分压缩后的状态身份与读者、临时解压/读出的费用；FlashInfer 的 decode/prefill 反侧是固定历史 API 证据，仅报告。

**W04 拟文位置：** [Ch41 Batch Invariant](../../../../../books/part-04-training-system/41-deepspeed.md#batch-invariant-必须显式推导) 的有效 token 分母例之后、合并归约之前。

> 固定 loss 的分母以后，还要确认归约前的缩放由哪一层负责。同一梯度桶若同时包含普通参数和专家参数，不能假定它们使用同一数据并行组。[DeepSpeed v0.13.1 的 ZeRO-1/2 修复](https://github.com/deepspeedai/DeepSpeed/pull/4957.patch)在入口按参数所属的普通或专家 DP 组应用一次既定的缩放，并停用两个下层调用点的重复除法，不更换 collective。归约完成不证明梯度尺度正确；用同一批数据的一步梯度或更新对照分别核普通与专家参数，不凭 loss 下降验收。

**W10 拟文位置：** [Ch41 ZeRO++](../../../../../books/part-04-training-system/41-deepspeed.md#zero-表明瓶颈会继续迁移) 小节末、Checkpoint 前，与前面一般的分片/工作集形状相衔接。

> 次级参数分片不仅要拷对，还要等它写完再取。[DeepSpeed v0.13.5 的 ZeRO++ 修复](https://github.com/deepspeedai/DeepSpeed/pull/5216.diff)按未填充的参数长度计算尾片实际拷贝量，并在拷贝后临时同步当前 accelerator stream，避免后续 all-gather 过早读取。尾部有效元素与消费端何时可读要分别检查；这个本地等待不替代跨 rank 的一致性协议，等待时间也要计入整步成本。

## 尚待交接

四项首批准入与 Ch41 窄段独立 POST 已闭。作者证据均为静态阅读；正文 §5 的周频历史缺口与独立终验仍待。Ch30 不写。不可自己签独立审阅或把结构校验当语义结果。

### 独立 Books PRE 2024-W10

主协调者独立实核 [#5216 确版差分](https://github.com/deepspeedai/DeepSpeed/pull/5216.diff) 的 `sec_numel` 尾段、`current_stream` 同步和后续 all-gather 可能先于 partition 的注释，复核 [ZeRO++ 小节](../../../../../books/part-04-training-system/41-deepspeed.md#zero-表明瓶颈会继续迁移) 只有通用拓扑、Stage 3 的物理长度区分未覆盖次级复制消费。仅批准 W10 提案放在 ZeRO++ 小节末、Checkpoint 标题前；等待谁可读与真实长度必须分开，等待是临时、当前 stream 的补救，非全局 barrier 或跨 rank 顺序约束。Ch30 独立同意仅报告。PRE 时 W07 持有同章写入权，先等协调者确认释放；不扩及 W04，也不签周终验。

### 写后交接

W07 已落盘且独立 POST 后，协调者明确释放 Ch41 给 W10 单段及末注。实际新增在 [ZeRO++ 段末](../../../../../books/part-04-training-system/41-deepspeed.md#zero-表明瓶颈会继续迁移)，Checkpoint 标题前；在 [Review notes](../../../../../books/part-04-training-system/41-deepspeed.md#review-notes) 末附 `SF-2024-DEEPSPEED-5216` 一条。作者回读新增、直接两侧和末注；从写后字节流仅去掉这两处新增即恢复写前 SHA-256 `cd4ac91ecc18f7dd1f52674cf730e0c882e12ca1604950580d2b6840250e1f0a`，含 W04、W07 和已有 2025 段落。

独立 POST：主协调者实读 Ch41 第 224 行正文、第 416 行末注、原 ZeRO++ 取舍、相邻 Checkpoint 节和 [#5216](https://github.com/deepspeedai/DeepSpeed/pull/5216.diff)，结论通过。只认尾部有效长度、当前流临时等待及下次取参可读，不认全局或跨 rank barrier、零性能成本、全面消除 race。未运行历史 GPU 回归；不是整周 §6。
