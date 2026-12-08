# 2024-W51 Books PRE 提案

## Ch41 唯一写前提案：LoCo 的通信反馈状态

`TRAIN-DEEPSPEED` 的 [Ch41 ZeRO++](../../../../../books/part-04-training-system/41-deepspeed.md#zero-表明瓶颈会继续迁移) 已要求给通信压缩计量化计算、数值和拓扑成本，也保有同节次级参数分片的尾片/stream 修复；尚未写可选压缩反馈的状态归属和失效方式。Ch36 通用压缩与外层动量路径不替代这个 ZeRO++ 梯度通信实现。提议只在 W10 的次级参数分片段之后、Checkpoint 标题之前加下列一段，并增独立末注。不动 W10 既有文字、既有末注或 Ch36。

主协调（非作者）实读正式 v0.16.2 的 12-19 北京时钟、`stage3.py` L1385–1394/L2018–2053、`coalesced_collectives.py` L90–151 和 #6730 CUDA 的 `err_beta` 更新，通过独立 PRE 并授权上述两个窄位。按 PRE 收紧为这个 ZeRO-3 步检测训练数值溢出才删除已存在的两份缓冲；未溢出而 loss scale 变化只调已有缓冲的量化 scale；明确逐张量的维度及整除回退。

> 通信压缩还可能引入跨训练步的状态，而不只是换一种编码。[DeepSpeed v0.16.2 的可选 LoCo 路径](https://github.com/deepspeedai/DeepSpeed/pull/6730.diff)在多节点的量化梯度通信中分别保留节点内、节点间的误差缓冲：量化前加回旧反馈，再用本轮量化重建的误差更新缓冲。这个 ZeRO-3 步骤检测到训练数值溢出时，会删除已有的两份误差缓冲；未溢出但 loss scale 改变时，只调整已有缓冲的量化 scale。同一多节点路径未启用 LoCo 时仍用原量化归约。启用也不覆盖全部梯度：一维张量，或元素数不能被全局 rank 数的两倍整除的张量，仍走 reduce-scatter。比较时要把缓冲驻留、编解码和溢出后的数值回归计入整步成本；低位通信不保证同质量净提速，也不意味着现有 checkpoint 已保存反馈状态。<!-- source-family:SF-2024-DEEPSPEED-6730 -->

```markdown
- `SF-2024-DEEPSPEED-6730`（DeepSpeed v0.16.2）— [2024-W51](../../papers/2024/weekly/2024-W51/README.md)、[#6730](https://github.com/deepspeedai/DeepSpeed/pull/6730.diff)、[ZeRO-3 溢出与缩放](https://github.com/deepspeedai/DeepSpeed/blob/v0.16.2/deepspeed/runtime/zero/stage3.py#L2018-L2053)、[逐张量回退和两级反馈](https://github.com/deepspeedai/DeepSpeed/blob/v0.16.2/deepspeed/runtime/comm/coalesced_collectives.py#L90-L151)。仅取确版多节点量化梯度分支、反馈失效与缩放边界；非 LoCo 论文首发，未运行、未验 checkpoint 恢复或性能。
```

**实际保存与作者回读：** 已回读 [Ch41 新增段](../../../../../books/part-04-training-system/41-deepspeed.md#L228)、其前完整 ZeRO++ 论证及 W10 次级分片段、其后 Checkpoint 标题与首段，以及[本项独立末注](../../../../../books/part-04-training-system/41-deepspeed.md#L424)和紧邻的 W10 末注。对照写前 diff，本次只增加授权段和独立末注，既有文字及其他改动保留。独立 POST 待主协调执行，未签。本记录不代整周终验。
