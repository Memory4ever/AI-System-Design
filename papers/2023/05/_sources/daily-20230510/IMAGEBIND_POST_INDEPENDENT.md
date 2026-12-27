# 2023-05-10：ImageBind 实际 Ch23 写后独立复核

复核者：本轮主协调，非书稿写入者。结论：通过，仅写后。实读 [Ch23 Pivot 小节新增段和两侧](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#软关系与-pivot-不能冒充缺失观测)，`SF-2023-META-IMAGEBIND` 唯一。保训练有图文预训和真实图—新模态配对，推理只在已适用的相似度读取可以不重复输入图像，不恢复缺失观测。ESC 的 66.9/68.6 保监督及总预算不配平；分模态对和目标域回归、编码/索引费用、回退均仍有。前不可由坐标保证任务、后续 SOTAlign 是不同的软约束，没重复或修改前后 owner。官方发布 README 的公开日期不转借给作者 PDF；详[写前日期和证据](IMAGEBIND_INDEPENDENT.md)。书位释放。
