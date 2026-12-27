# 2023-07-14：深入项 Books 判断与写前提案

报告作者拟稿。只针对 [独立准入通过的三个深入项](INDEPENDENT_CALIBRATION.md#首批四项)，不为已有覆盖堆新例，不改共享书稿，等待非作者审核下列具体落点。

## PPD：把当前 token 后半段与下一 token 前半段重叠

唯一 owner `INFER-SPECULATIVE-DECODING` [Ch48](../../../../../books/part-05-inference-system/48-speculative-decoding.md#为什么验证可以并行)。本节现有论证是给定草稿序列后的同一次跨位置验证，后文 Jacobi 也是先有一段暂定窗口，复用 target feature 分支改的是草稿接口。PPD 改为在同一层栈、跨相邻 token 的时间依赖上开始预计算，适合作为替代分支，不改经典采样分布正文。拟在“生成是串行的，但验证一段给定序列可以并行”段末后、`## 它不是近似替代` 前加：

> 如果不等一整段草稿，而想缩短相邻两个 token 之间的等待，还可以先从同一 target 的中间层为当前 token 提出少量猜测。在当前 token 的余下层继续运行时，用额外可用的计算单元按各猜测预跑下一位置的前段；当前完整 logits 的 greedy 结果出来后，只接续与实际提交 token 及原前缀一致的分支。若没有匹配分支，就从正确的已提交前缀为下一位置跑完整前向，不重算当前 token，也不回滚已提交前缀。[Predictive Pipelined Decoding 的受限分析](https://arxiv.org/html/2307.05908v1#S3)改变的是关键路径，不是一轮接受多 token。受测 Vicuna-13B 的中间层命中率为估算提供输入，实际层时延、额外执行资源、分支状态、同步与搬运都要另算；这不证明线上加速或随机解码分布保持。

## SayPlan：已有覆盖，不写

唯一 owner `AGENT-PLANNING`。[Ch79 可行性小节](../../../../../books/part-07-agent/79-planning.md#把可行性检查交给明确的模型与求解器)已将语言提议、已编码的形式域、可信可行性判定、真实执行及实际回证拆开。该节地图程序替代分支还明确指出抽象图改变搜索支持、真实观察冲突时回退。SayPlan 是具体不同的抽象方式（展开房间子图、找路、反驳重规划），但不创造一条遗漏的长期通用契约。保日报的静态图、否定/距离/计数反例、有限实体机器人展示，不再把同一合规分责写一遍。Ch26 仍只负责状态/低层控制。

## NaViT：打包容量与样本语义身份分开

唯一 owner `MULTIMODAL-REPRESENTATION` [Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#一个思想实验同样是-256-个-token)。思想实验已指出相同 shape 不产生相同语义，并列图像二维邻接；训练目标侧另有遮蔽 token 的跨图隔离。未见可变尺寸处理与 pooling/Loss 样本归属的系统级接口。拟在“Tensor compatibility 不是 semantic compatibility”段末后、`## 表示演进` 前加：

> 即使都是图像，也不必先把每张图拉伸成同一个正方形再组成 batch。可以用原分辨率，也可以保长宽比重采像素后再切 patch，把不同大小的样本装入同一固定长度序列，同时保留图像身份及各图的二维位置。[NaViT 的 Patch n’ Pack](https://arxiv.org/html/2307.06304v1#S2)用 attention mask 阻止读到另一张图，再用 pooling mask 为每张图分别生成表示。打包可少付逐图统一形状的填充浪费，但整包仍可能有尾部 token padding；为对比训练补齐图像数的占位样本也必须从对比损失中排除，真正的其它图文对仍可当负例。以同一图像、预处理和 checkpoint 比较独立读出与打包读出，再单独验证对比样本的归属；实际计算量还要看 kernel、分辨率采样和 token dropping，不由逻辑掩码保证跳过密集计算。
