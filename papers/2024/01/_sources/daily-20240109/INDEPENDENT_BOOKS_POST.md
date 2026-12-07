# 2024-01-09 Daily：Books 写后独立复核

复核者：本对话主协调者，非作者、非以下两段写入者。依据 [PRE](INDEPENDENT_BOOKS_PRE.md)，检查实际段落、两侧过渡、相邻 owner 和确版证据。两处通过；不是 §6 的整日通过。

- **`INFER-KV-CACHE` / [Ch45 可寻址的分布式状态](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从进程私有缓存到可寻址的分布式状态对象)，`SF-2024-ARXIV-2401-02669`。** 实际位置在迁移成本之后、共享 prefix replica 之前。[§4.2 与 §6.5](https://arxiv.org/html/2401.02669v1#S6.SS5) 支持区分搬历史 KV 与在远端做活跃请求的 attention。各段最大值、指数和、未归一的 value 加权和经全局最大值重标定，先分别求和再归一，符合同一 softmax；写入限定相同 query、层头、位置、掩码、KV 版本、完整无重复分段和非逐位保证。单步交换、慢段、fallback 明确，不冒充 prefix hit、CPU 执行承诺或其他章节的容量/权重复用。未收入历史倍率。
- **`MULTIMODAL-REPRESENTATION` / [Ch23 视觉网格的密集读出](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#网格读出与直接像素接口)，`SF-2024-ARXIV-2401-02957`。** 放在“输出网格上采样不能恢复输入细节”之后，转向特征伪影而非又列位置编码。[§4](https://arxiv.org/html/2401.02957v1#S4) 的跨视图共同坐标、逐图离线 teacher、部署时冻结主干后小 denoiser 被区分，没把拟合 teacher 当逐请求重跑。[表 2](https://arxiv.org/html/2401.02957v1#S5.T2) 的 DeiT-III ADE20K mIoU 32.73→36.57 与 NYUd RMSE 0.5880→0.5891 为两个任务的证据，不混入 mAcc，也没有说所有空间误差都可消除。列出 head 回归、额外前向和保留原表示的触发条件，未挪用 Ch23 的码本或 Ch24 的生成目标。

两条对实际文本和相邻段落核验，无模型或系统复现实验。其余候选、覆盖与排除另记，不能用本回执单独完成日报。
