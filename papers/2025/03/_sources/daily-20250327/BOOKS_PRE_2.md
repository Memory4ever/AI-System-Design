# 2025-03-27 后批：两处拟写复核

依据[正式证据与实际比差](INDEPENDENT.md#后批前五的正式证据与三处-books-比差)。下列是待核逐字稿，不代表写入。同批的 Personalized RLHF 已有覆盖，不再补书。

## Ch48：分段验证的最终读出归谁

`INFER-SPECULATIVE-DECODING`。位于 [Ch48 HyCo 限制段](../../../../../books/part-05-inference-system/48-speculative-decoding.md#L1286)后、“声学草稿让验证分成两级仲裁”前。写前章 SHA-256 `4eecbe3529883601952ea1363c580f2b6062ffef24bf9380951a09c4662eaf45`。

> 还可以只把 target 的中段放在云端，而不是把最终读出也留在服务器。[一种固定切分](https://arxiv.org/html/2503.18989v1#S3.SS4)在端侧保存原模型前部与同一输出头，draft 用中间 adapter 把这两者接起来；真正验证时，浅层 hidden 上行、经云中段计算后深层 hidden 下行，再由端侧原输出头计算 target 并匹配候选。云回包仍是中间状态，不是可提交 token；草稿停止门也不等于验证门或保分布证明。这种拆法减少端侧模型重复，却新增两向状态流量、端侧读出和落空草稿的费用；链路、内存或验证规则不满足时，保已验的共置 target 或普通 draft，不由组网方式推隐私或无损。<!-- source-family:SF-2025-ARXIV-2503-18989 -->

## Ch49：高精度残量也是微调接口

`INFER-TENSORRT-LLM`。位于 [Ch49 联合保真子空间](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#L2636)的 AQNM/回退段后、“保留更多二阶相关性”前。写前章 SHA-256 `9b6bf7f79016c7e4cd2f3244cfd469b01add6de7b23b9563a25888cfee49e67c`。

> 选定的保真方向若还要承载适配，就不再只是一次校准的结果。[一个受限分支](https://arxiv.org/html/2503.19353v1#S4.SS3)把用校准激活划出的高精度残量作为训练接口，更新 U-type 子矩阵和 U/D 两类量化权重的 scale，不再额外叠一组通用 LoRA。保存的应是同一坐标分解、更新后的残量和 scale，以及能够分别消费两路再合流的算术实现；原先有效的校准分布也须在目标任务上回归，而不是由低维近似假设代签。分解、适配、packing、合流与质量复验均收费，校准漂移或缺少匹配 consumer 时，保已验量化路径或更高精度，不因可训练就假定可部署或更快。<!-- source-family:SF-2025-ARXIV-2503-19353 -->
