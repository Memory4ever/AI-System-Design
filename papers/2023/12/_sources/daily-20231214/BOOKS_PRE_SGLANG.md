# 2023-12-14 SGLang 写前核验

主对话协调共享书稿；复用[确版非作者证据](EVIDENCE_REVIEW_FIRST_BATCH.md)，另读 [SGLang v1 §5.2、§6.4.1/Fig.10](https://arxiv.org/html/2312.07104v1#S6.SS4.SSS1) 与 §7。唯一 owner `INFER-SGLANG` [Ch51](../../../../../books/part-05-inference-system/51-sglang.md#prefix-tree-怎样节省-work) 已解释长命中匹配、缓存活跃引用和 LRU，但没有「新分支入队前借解释器已知结构先建立树内状态」的历史分工。置于 v2 后端调度说明之后、去结构化生成的导航之前；明确当时未给所有等待请求建共享树，不将前端提示承诺为后端命中或增加公平性；简单 MMLU 消融接近，不加速度数字。按现有兼容身份和实际驻留判断，不能把这段写成现版本默认、任意 API 的能力、或 CPU→GPU 预取。落盘后由非写入者检查本段及相邻，另签日报。
