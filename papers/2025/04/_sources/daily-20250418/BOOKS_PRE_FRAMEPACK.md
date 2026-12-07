# FramePack：Ch24 待独立比差与写前确认

候选只依 [当期作者 PDF](https://web.archive.org/web/20250417095920id_/https://lllyasviel.github.io/frame_pack_gitpage/pack.pdf)和[精确同核版 §3.1 Eq. 1–3、Tail options](https://arxiv.org/html/2504.12626v1#S3.SS1)。作者证据与反侧在 [NEW_EVIDENCE](NEW_EVIDENCE.md#framepack表外但在窗的同核主稿)。唯一 owner `MULTIMODAL-GENERATIVE-PARADIGMS`。现稿已讲远近不同精度和历史损失，这里不再介绍一套系统，只解释为什么“远处更粗”**有时**能得到每段上下文上界，以及最小 token 粒度如何打破这个上界。

放在 Ch24「自产画面、压缩历史和 teacher 参照要在训练中对齐」小节已有「历史压缩还有一条不同于 recurrent state」之后、「推理继续消费自己生成的历史」之前；两肩不改。写前全章 SHA-256 `b5e2f0b992badf0bb002b868fa5c67f99384d83abbc4eadf9f25029b954cbc9a`，上肩 `b2a1ef55fab901e29b46622c2272e7d6f7f2595cd0c31a7f8f05f3aaae6251f9`，下肩 `21344c156f24ab395d6c1bcd4ff0de33f1bec02678d17c3b6c11efd713de3d7c`。如果此处机制已因并行书稿修改而被覆盖，改已有覆盖，不重复落盘。

> 但“越旧越粗”不自动限制历史 token 总数。一个[预算例子](https://arxiv.org/html/2504.12626v1#S3.SS1)让最高优先级的历史帧用 `L` 个 token，次一级用 `L/2`，再下一帧用 `L/4`；按这个理想档位累加，给当前生成段读取的历史始终少于 `2L`，当前段的 token 另计。现实不能保半个 token：如果落到最小粒度以下的低优先级历史帧仍逐帧至少保留一个 token，尾部就会随历史增长；若必须固定预算，就得把这部分合并表示或舍弃，无法再逐帧取回细节。低优先级并不等于时间最旧，例如首帧仍可承担 anchor。位置编码也要与各档采样位置对齐；预算约束的是每段读取的条件，不等于整个视频只做常数工作，更不能防止错误随着自产历史传下去。<!-- source-family:SF-2025-ARXIV-2504-12626 -->

未写 Books；等待非作者核原件及真实两肩，实盘写入后另核 POST。
