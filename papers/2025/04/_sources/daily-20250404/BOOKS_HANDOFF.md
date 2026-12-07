# 2025-04-04 Daily：Slow-Fast Ch23 PRE 与 POST 交接

本单段的[完整独立 PRE](./INDEPENDENT.md#slow-fast-ch23-完整拟文独立-pre)和[实稿独立 POST 1/1](./INDEPENDENT.md#slow-fast-ch23-实稿独立-post)均由 Harvey 签收。此文件保留作者送审、落盘和验收指针，不代签整日。

用户此前只授权 04-04 Slow-Fast 写本单段。实际 POST 通过后，该写权已释放；04-04 不再改 Ch23。本交接不授权同时或后续修改其他位置，也不验收 03-15。

## 唯一位置与上下肩

- Owner：`MULTIMODAL-REPRESENTATION`，[Ch23 Cross-attention fusion](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#cross-attention-fusion)。现文把视觉 bank 的读取与改写分到不同层，说明保留 bank 不等无损；拟段只增加**同一层**同时消费压缩总览与较高时间分辨率旁路，对比的是读口，不重讲跨层分工或一般双路。
- 上肩：保留「若不同样本需要不同细化深度」开头的完整段，尾句「视觉 bank、改写层、子图集合、router 和预算须随接口一起验收；细节、路由或实际费用失配时，保留完整 shared-attention、固定预算和原视觉读取路径，而不以 token 未删批准质量或 serving SLO。」拟段置于此段之后。
- 下肩：原 `#### 双向交互不等于往返对应` 和首段「模态间交换也可以发生在两路encoder的中间层」保留不动。同层旁路只写文本 query 读取，不引出对视觉状态的反向改写；下一小节仍负责双向交换。

## 送审正文

```markdown
压缩总览和细节读取不必分属不同层。[Slow-Fast 的受限视频分支](https://arxiv.org/html/2504.01328v1#S3)先编码、投影并做 `2×2` 空间池化；一份逐帧特征不再做时间压缩，另一份经过时间采样或池化，与文本一同进入 self-attention。混合层再用同一层的文本 query 读逐帧特征另投影的 K/V，经门控把读出合回文本。门控在读取之后，不是先选帧；逐帧特征也不是原视频，读不到编码或抽帧时已丢的信息。精简训练对照中，去掉总览的 cross-only 平均分较低，直接采样的双路在 MLVU 又低于仅池化的自注意力；因此既要验总览怎样压，也要验谁能读逐帧特征。相同主干视觉 token 下，表中算量含首个 LLM forward 的跨注意力，却不含视觉编码，也不能代替对 K/V 投影与驻留、dense 读取、完整延迟和任务回归的实际验收。细节或预算不合时，保留固定预算的共享自注意力，或回到原视频做更密输入并重新验收。<!-- source-family:SF-2025-ARXIV-2504-01328 -->
```

## 证据与边界

[v1 §§3.1–3.3、附录 B](https://arxiv.org/html/2504.01328v1#S3)限定 slow bank 的表示、文本 query 和融合顺序。[§§4.2–4.4 Tables 3、6、8](https://arxiv.org/html/2504.01328v1#S4)限定精简训练人口、cross-only 反侧、直接采样的 MLVU 62.5 对仅池化 64.5、query 对照及首个 LLM forward 的算量分母；192 帧外推仍遗漏片尾。拟文不采用摘要倍率，不许诺稀疏 fetch、流式读、原像素回读、全任务无损或服务 SLO。以下是实际写入和复核结果。

## 实稿交独立 POST

已按[完整独立 PRE](./INDEPENDENT.md#slow-fast-ch23-完整拟文独立-pre)原样写入 [Ch23 Cross-attention fusion](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#cross-attention-fusion) 第 1609 行，紧接「若不同样本需要不同细化深度」整段，先于「双向交互不等于往返对应」。仅新增该段与其后分隔空行。作者自读了实稿和两肩；实稿行含末注与换行的 SHA-256 是 `0524b740a63686215cecad16ad47791a577997c9992c253f475357f11376f093`，与 PRE 一致。移除新增段及其后空行，整章 SHA-256 与本轮写前一致（`0e79ee74ce61f394385acc25dfc57aa554926a8a6c9d34275a72609f82615acb`），未更动既有共享修改。

Harvey 已[独立回读实稿与两肩并签 POST 1/1](./INDEPENDENT.md#slow-fast-ch23-实稿独立-post)：原样正文、唯一来源标记、移除本段后的整章哈希及上下肩均通过；逐帧表示、同层文本 query、读后门控、Table 3／8 分母和回退均保留。此狭位关闭，作者不再改章；日级验收另算。
