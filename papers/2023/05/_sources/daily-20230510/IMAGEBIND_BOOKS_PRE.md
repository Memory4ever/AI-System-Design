# 2023-05-10 ImageBind：作者写前票

独立原件、日期、相邻正文和窄写权限见 [IMAGEBIND_INDEPENDENT.md](IMAGEBIND_INDEPENDENT.md)。事件是 05-09 BJT 项目发布，arXiv 与当时能否下载全文分别判断。拟仅在 `MULTIMODAL-REPRESENTATION` [Ch23 的 Pivot 小节](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#软关系与-pivot-不能冒充缺失观测)标题后、SOTAlign 前写一段，稳定标记 `SF-2023-META-IMAGEBIND`；不改其它章、节或索引。

相邻 Procrustes 用相同图像刺激拟合两套坐标，SOTAlign 用真实少量配对加软关系。本段补的是监督配对拓扑：用同一个冻结图像 encoder 和真实图—新增模态边训练独立生产者；已对齐的文字 encoder 与已有图文训练不消失。目标消费者可直接比较两个非图像向量，不表示事件对齐。Table 2 的 ESC 66.9／68.6 监督和预算不配平、不是所有模态对结论；§4/Table 3 有分开的检索与分类读出。保全部采配、既有图文预训、各路训练与编码、索引以及有边／缺边和目标域的独立验证费用。

拟写原文：

> 缺的是某些模态之间的直接配对时，可以把真实配对组织成以图像为中心的星形，而不是为每一对模态都造训练数据。[ImageBind 的受限对照](https://dl.fbaipublicfiles.com/imagebind/imagebind_final.pdf#page=4)冻结已对齐的图像与文字编码器，再用真实的图像—新增模态配对分别训练各路编码器。若音频与文字可在同一空间比较，检索时不必再输入图像；这不表明一段声音与一段文字记录了同一事件，也不能补回缺失帧。在 ESC 零样本分类上，ImageBind 为 66.9，使用音频—文字监督的 AudioCLIP 为 68.6，监督和总预算并不配平。原图文预训、各路采配与训练、编码和索引都要计费；分别验有直接配对和无直接配对的模态对，并留出目标域。支持不足时保留直接配对及原模态读出，不把共同坐标当作同步或完整观测。
