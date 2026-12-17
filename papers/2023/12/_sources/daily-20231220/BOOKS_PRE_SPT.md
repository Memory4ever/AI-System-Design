# 2023-12-20：SPT 确版证据与 Books 写前

- 非作者定点复核 [exact v1 §§4–5](https://arxiv.org/html/2312.10365v1#S4)：对每个 query 用 product quantization 提议近似 top-k 支持，保留项再算权和归一，不是精确 dense softmax。FFN 从既有中间投影分块，按 token 路由并将使用同块的批量 gather 成较规则的 GEMM，回包输出；不等只限制可训练参数或 LoRA 降秩，反向也沿改变的图。新索引、码本更新、重排与稀疏 kernel 的费用需实测。
- [§6.2/T3、Fig. 8](https://arxiv.org/html/2312.10365v1#S6.SS2)：四张 24 GB RTX 3090、单精度、DeepSpeed 激活与参数卸载。作者同时报固定长度 512 的计时协议和 Full 最大无 OOM 256；还报告 MMLU 反退（OPT-2.7B Full/LoRA/SPT 27.0/27.0/26.1），不从 T3 得等质量或可完全复跑的速度。Fig. 8 是随机序列单块微测，不代表真实整训。
- `2+2+3=7`。唯一 `TRAIN-SFT` Ch29「监督位置与反向计算路径也要分开」：把稀疏执行作为改变实际训练前向/反向的独立轴，与同前向的 backward routing 及不改计算图的 loss 策略并列。只写局部机制、实际配对测量及稠密回退；不改推理页、不引用性能倍率、不运行代码。Books 实存后须由非写作者核正文、直接邻接和末注。
