# 2025-03-14 Daily：QLLM Ch46 窄 PRE 送审

作者拟文，送 Dirac 独立复核。协调方已条件授权：只有 Dirac 在本日 [INDEPENDENT](INDEPENDENT.md#qllm-ch46-完整拟文独立-pre) 明确通过下列完整拟文后，作者才独占写入 Ch46 这一段，保留所有现有工作树改动，无需另请写入授权。实际写入和待验范围见本文件末尾；此处不代签 POST 或整日。

## 唯一位置与差额

- Owner：`INFER-CONTINUOUS-BATCHING`，[Ch46 §计算前沿可以按层组推进](../../../../../books/part-05-inference-system/46-continuous-batching.md#计算前沿可以按层组推进)。本章已有普通 iteration 粒度、抢占后的 KV 去留和按连续层组保进度；这里新增的是 **同一 MoE 层中，各 token 路由已决定但只完成部分 expert 时的让出、恢复与提交条件**，不新增普通优先队列、KV 政策或多卡协议，不改 Ch56。
- 上肩：原「当MoE的小token chunk分散激活许多expert、却难以摊薄各自权重读取时」开头段的原尾句是「状态、负载或尾时限失配时，保固定token chunks、保守admission与原调度，不由stall-free名称批准零干扰。」保留该段及其独立行 `<!-- source-family:SF-2025-ARXIV-2510-08055 -->`，在该标记之后加一段。
- 下肩：紧接原 `## 搜索与验证引入新的工作类型`，其首段起句为「多候选搜索又会把逻辑样本数与实际工作数分开。」标题和首段不改；前者继续谈同一 token 的模型前向，后者才加入候选和验证工作。Ch46 已有其他在途 hunks，不在本次触及范围。

## 送审正文

```markdown
如果主要等待来自同一 MoE 层中尚未执行的 expert，调度器还可以在下一批 expert 工作提交前让出，不必等整层组走完。[QLLM 的受限实现](https://arxiv.org/html/2503.09304v1#S3)在 Attention 和路由之后按 expert 排队；低优先请求可留下未完成的工作，让已就绪的高优先工作先发，但不打断已提交的 kernel。恢复时要按请求、token 与层找回本次 top-k 选择及路由权重，保留已完成的 expert 输出和待补的工作；该 token 的所有必需输出齐备后，才按原权重合并，进入下一层的就绪检查。这用层内状态驻留、队列及小批执行开销换较早的让出机会；原型在单卡混合负载下改善高优先 TTFT 的同时拉长了低优先请求的周转，不能把同一结果外推到多卡。部署时还须核对跨 rank 的分发、回收与同步依赖，并分优先级看首字和完成尾延迟。状态难以保留、低优先等待或完整费用超出预算时，保留整轮或层组调度。<!-- source-family:SF-2025-ARXIV-2503-09304 -->
```

## 复核口径

[v1 §§3.1–3.3、Fig. 1](https://arxiv.org/html/2503.09304v1#S3) 支撑同一 Sequence 在多 expert 队列上的引用、保存输出、只推进完整 token；不据论文给可抢占 CUDA 内核、任意丢 expert、全量 bitwise 等价或实现已复现的结论。段中的多卡依赖、尾延迟和保守回退是验收条件，不是论文已做多卡验证。[§4 Figs. 2–4／§6](https://arxiv.org/html/2503.09304v1#S4) 为单 A100 80GB、Mixtral 8×7B 4-bit/FP16、ShareGPT Poisson 到达、20% 高优先、batch 上限 32 对优先级不敏感 TGI；低优先周转约 1.38×、峰 2.04×，饥饿和额外状态仍未解决。书稿不采用倍数、流量阈值或生产 SLO。

## 实稿交 Dirac POST

Dirac 已签原样单段 PRE，作者按授权落在 [Ch46 §计算前沿可以按层组推进](../../../../../books/part-05-inference-system/46-continuous-batching.md#计算前沿可以按层组推进)。实际新增在第 217 行（含唯一 `SF-2025-ARXIV-2503-09304` 标记），上肩正文/来源标记在第 213/215 行，下肩标题/首段在第 219/221 行。作者实读两侧、用 `cmp` 对比送审正文完全一致；从当前文件剔除新增段和随后的空行，Git blob 哈希与写前 `fdbed1c01ebea8d16d202a3bf91f4bbbe669b296` 一致；该文件 `git diff --check` 通过。请 Dirac 对实际文件签 POST，仅核此段、两肩、来源和唯一 Books 改动，沿用 13/13 证据与来源停点。尚无整日签收。
