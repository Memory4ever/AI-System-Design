# 2023-03-11 Daily：Dynamic Stashing Quantization 写前申请

目标 `TRAIN-PRETRAINING`，[Ch28「Activation checkpointing 移动了什么瓶颈」](../../../../../books/part-04-training-system/28-pretraining.md#activation-checkpointing-移动了什么瓶颈)已有原样保存/重算、无损编码与按对象有损保存三分支，且 mixed-precision 节已有数据流和张量格式的区别。拟在按对象的有损压缩之后、动态 rematerialization 之前只加一句到一个段落：同样的保存对象，其存储与再读取精度也是跨训练阶段可改变的；不是重算选择，不自动等于累加/最终模型 dtype 或低位推理。

已按 [五项准入](ADMISSION_INDEPENDENT.md)读 [v1 §3 Fig.2](https://arxiv.org/html/2303.05295v1#S3.F2)、[§4/Table1](https://arxiv.org/html/2303.05295v1#S4.T1)与[附录 B](https://arxiv.org/html/2303.05295v1#A2)。作者把前向量化、供反传使用的激活及相关梯度保留格式按阶段配置；条件是验证 loss 连续数轮停滞/升高后在已准备的 BFP 设置中提升精度，不推出停滞原因必为量化或所有模型必须单调升位。表1 IWSLT 的六层训练中，DSQ 的 BLEU 34.81 与静态 BFP 34.78 接近，FP32 为 35.22；算术工作与 DRAM 访问另由成本模型估算，且模型假定部分中间量落 DRAM，有融合时未必节省相同字节。附录 B 的固定极窄设置出现显著退化，限制降低存储目标。现文不采用作者的通用 LLM 或低比特倍数措辞、不复制未经独立复现的位宽配方。任何采用要保编解码/尺度、转换、保存跨度、真实一步费用和落点质量，验证开关及保守回退；只提交 Ch28 实际写前判断，不跨写其他章节。
