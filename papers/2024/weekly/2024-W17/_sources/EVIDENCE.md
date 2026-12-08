# W17 受影响代码、对照及 Books 处置

工程六件经[实际独立准入](FIRST_PASS.md#实际独立回执)后写入，Sakana 后另校准。本页是作者的有限确版读回；未运行历史测试、模型或 GPU benchmark。

## PyTorch v2.3.0

- [正式对象](https://github.com/pytorch/pytorch/releases/tag/v2.3.0) UTC `2024-04-24T16:12:17Z` → BJT 04-25；[包首件](../../_sources/PYPI.md#2024-w17) UTC `2024-04-24T15:43:59.579025Z` → BJT 04-24；[官博](https://pytorch.org/blog/pytorch2-3/)日签 04-24，未用它确定 BJT 时刻。只取 Beta 自定义 Triton 分支，不把同版 TP、异步 checkpoint 原型或稀疏倍率拆作候选。
- [TTIR 写入分析与失败退路](https://github.com/pytorch/pytorch/blob/v2.3.0/torch/_higher_order_ops/triton_kernel_wrap.py#L579-L638)返回可能变更的张量参数名；[functionalization 消费](https://github.com/pytorch/pytorch/blob/v2.3.0/torch/_higher_order_ops/triton_kernel_wrap.py#L719-L750)将它们送入 wrapper，随后 `replace`、`commit_update` 并 `sync`。同段保留两个互为 view 时的既有别名问题说明；不能把 wrapper 成功当任意输入图无 break 或别名等价。CompositeExplicitAutograd [L754–767](https://github.com/pytorch/pytorch/blob/v2.3.0/torch/_higher_order_ops/triton_kernel_wrap.py#L754-L767)实际克隆所列 Tensor、保 stride，再执行原 mutation 并返回被选输出；“期望 Inductor 去掉”不是 runtime 实施证据，也没测更少复制后是否等价。
- [Ch49 的等价约束](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#先证明候选等价再选择执行方式)已要求保副作用；[执行计划验收](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#验证执行计划数值接口与状态分别负责)已验接口、stride、别名、buffer 和状态，但没有解释写入识别失败时的保守克隆如何形成费用。只提一个通用机制加确版反例；不扩成 Triton 教程或声称所有 opaque kernel 都可 trace。

### Ch49 逐字 PRE

下列是提交时尚未签 PRE、尚未写入的逐字提案。建议仅在「验证执行计划：数值、接口与状态分别负责」首段之后、`先声明数值参考、合法输出与可重放要求` 之前插入一段；末注只加一条来源。实际批准与写入见下一节。

> 用户自定义 kernel 被捕获进图，不等于编译器已经知道它会改写哪些输入。[PyTorch v2.3.0 的 Triton 包装器](https://github.com/pytorch/pytorch/blob/v2.3.0/torch/_higher_order_ops/triton_kernel_wrap.py#L719-L767)先分析写入的张量参数；分析失败时，把所有 Tensor 输入都视为可能被改写。对应 functional 路径在调用原 kernel 前对这些参数做保 stride 克隆，再返回改写后的值。这把未知写入的代价留在复制和临时内存里；只有确认后端确实消去这些复制，才能从预算中扣除。验收仍要对照原调用的输入写入和别名行为，尤其是互为视图的实参；捕获成功既不证明别名正确，也不证明零拷贝。`<!-- source-family:SF-2024-PYTORCH-2-3-TRITON-MUTATION -->`

> `SF-2024-PYTORCH-2-3-TRITON-MUTATION` — [v2.3.0 官方发行](https://github.com/pytorch/pytorch/releases/tag/v2.3.0)、[TTIR 写入分析失败退路](https://github.com/pytorch/pytorch/blob/v2.3.0/torch/_higher_order_ops/triton_kernel_wrap.py#L579-L638)、[functionalization 与 CompositeExplicitAutograd](https://github.com/pytorch/pytorch/blob/v2.3.0/torch/_higher_order_ops/triton_kernel_wrap.py#L719-L767)。只采可能写入的参数集合及隔离成本；不采所有别名／后端正确、零复制、无 graph break 或加速保证。未运行历史测试。

### Ch49 实际写入与待 POST

主协调先通过逐字 PRE 并释放该段及一条末注，作者随后于 2026-12-08 实际落盘。[正文](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#验证执行计划数值接口与状态分别负责)写入时在第 3384 行，位于执行计划验收导语和数值参考小节之间；[末注](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#review-notes)在第 4002 行，紧接原有 2025-W05 末注。两处均可用 `SF-2024-PYTORCH-2-3-TRITON-MUTATION` 定位。

作者实际回读新增、正文两侧与末注邻项，两处均逐字匹配 PRE；剥离本次两处新增后，Ch49 与写入前快照逐字节一致。只说明失败退路与保 stride 克隆的隔离成本，不授别名等价、复制消除或加速；历史测试未运行。非写入者 POST 和整周终验均待主协调。

## DeepSpeed v0.14.2

[确版 FP16 optimizer L212–244](https://github.com/deepspeedai/DeepSpeed/blob/v0.14.2/deepspeed/runtime/fp16/fused_optimizer.py#L212-L244)按未扁平参数位置收副本区间，含 pipeline 标记和非 model-parallel 参数在更高 TP rank 上的副本条件；只给有梯度且满足条件的参数登记。确版 [L282–324](https://github.com/deepspeedai/DeepSpeed/blob/v0.14.2/deepspeed/runtime/fp16/fused_optimizer.py#L282-L324)在扁平梯度中留缺失项的零位，只给非专家组登记、随后复用；专家的 norm 经 `get_norm_with_moe_layers` 单独进入。消费者 [L409–443](https://github.com/deepspeedai/DeepSpeed/blob/v0.14.2/deepspeed/runtime/utils.py#L409-L443)在有限 p-norm 路径掩掉区间再按 model parallel group 合并；`inf` 分支另走最大值，不套同一个掩码。掩的是 norm 的临时读数，不是原梯度，不能用一次固定 mask 担保后续激活布局改变时的正确性。只在报告记版本局部纠错，不与 [Ch41](../../../../../books/part-04-training-system/41-deepspeed.md#mixed-precision-是状态策略)已有幅度、尺度和执行分责再混写。

## EvoSDXL-JP

[04-22 官页](https://sakana.ai/evosdxl-jp/)的模型第 6 行是 SDXL 1.0、Juggernaut-XL-v9、SDXL-DPO 和 JSDXL 的合并，第 7 行再与第 5 行 SDXL-Lightning 合并。原文 FID 使用 STAIR Captions 约一万条验证日语描述；HPS 使用翻成日语的提示，且评估与演化搜索使用的数据分开。两种评估的分母不是同一指标。[作者原表](https://sakana.ai/assets/evosdxl-jp/results.png)读到第 5 行 4 步 42.56/21.62（FID/HPS），第 6 行 40 步 13.51/27.19，第 7 行 4 步 15.88/28.85；没有取宣传句覆盖第 6 行更低的 FID。未区分搜索收益、快模型基底效果和修改后的配置成本，步数不是整机测速。同期[固定仓](https://huggingface.co/SakanaAI/EvoSDXL-JP-v1/tree/fa559b161e2842a6a2d96a233618361d26fc6b77)含实际重建入口，但不证整个融合 checkpoint 首次上传。只采用相对 [W12 原家族](../../2024-W12/README.md#sakana-模型合并-v1)新增的扩散对照，不写 Books。
