# Part II 模型基础：一个 Token 如何变成答案

## Part Question

开放世界中的文本怎样被转换成张量，经 Transformer 逐层处理，再变成下一个 token 的概率？参数容量与序列容量为什么会成为两条不同的扩展轴？

## 进入条件

Part I 已经说明模型能力只是 AI System 的一层。本 Part 暂时冻结训练 recipe 和在线平台，只追踪模型语义、tensor shape 与生成状态，避免用 Runtime 优化解释模型能力。

## 演进主线

```text
Text
→ Token IDs
→ Embedding + Position
→ Self Attention + MLP
→ Residual Transformer Layer
→ Causal Decoder
→ Historical KV Reuse + Current Logits
→ Sampling → Append Token → Next Decoder Step

对生成主干的两条扩展轴：
Parameter Capacity / Sequence Capacity
```

本 Part 的前十章（Ch11～20）形成生成主干：Ch18 先定义完整自回归循环，Ch19 解释哪些历史计算可以复用，Ch20 再解释下一 token 怎样选出。MoE 和 Long Context 分别回答“如何扩大可用参数容量”和“如何扩大可用序列状态”。它们是两条可组合的扩展轴，不是生成流水线中的两个连续算子。

各章先闭合其基础机制，再按约束展开替代分支与诊断边界。首次顺读可先抓住每章开篇问题、基础推导和算例；后续分支回答的是基础方案何时触及边界，不代表所有技术都应串接到同一个模型中。

可以从一段包含重复片段的输入开始。先看分词边界：两段文字相同，切出来的 ID 也相同吗？假设切出的序列正是 [Ch12](12-embedding.md) 中的 `[2, 0, 2]`。首尾都从同一张表取第 2 行，为什么不能把第一个位置算出的结果直接复制到第三个位置？

沿着这个问题向下读。在因果模型里，第一个位置能读到的只有自己，第三个位置还可以读到前两项；至于先后与距离怎样影响打分，取决于位置进入计算的方式。**同一行向量可以复用，不代表不同位置的上下文计算可以互换。** 把序列末尾再接一个 token，问题就变了：原来三个位置各自能看到的内容有没有变化？这才是 [Ch19](19-kv-cache.md) 判断哪些历史状态可以复用的起点。至于怎样从 logits 决定追加哪一个 token，则交给 [Ch20](20-sampling.md)。

继续生成时，给同一层做两次不同的改动。让 8 个位置各选两位不同专家，把可选的同宽专家数翻倍，参数增多，路由仍只提出 16 次指派；实际跑多少行，还要看容量与补齐。反过来，只把已处理的历史长度翻倍，保持每个位置的 KV 形状和精度不变，全量保留的逻辑字节就翻倍。至于能否从中找到一条记录并据此改判，还得把它换个位置、改个值再试。

## 章节分工

- [Ch11](11-tokenizer.md) 建立离散输入；[Ch12](12-embedding.md) 解释 ID 查表和向量怎样学来；[Ch13](13-position-encoding.md) 解释同一内容出现于不同位置时如何表达先后与距离。
- [Ch14～17](14-self-attention.md) 推导 Attention、Multi-Head、MLP 与可堆叠 Transformer Layer。
- [Ch18～20](18-decoder-only.md) 建立 causal generation、KV state 与输出选择。
- [Ch21](21-moe.md) 拆开 total parameters、active parameters、routing、placement 与 communication。
- [Ch22](22-long-context.md) 联合位置有效性、Attention、KV capacity、信息利用和 SLO，并比较显式历史、SSM/线性状态与 hybrid 的取舍。

## 退出契约

读完后，应能沿 shape、state 与条件概率解释一次生成，并区分模型语义与 Runtime 实现。Part III 将文本 token 的经验扩展到图像、视频、音频、环境状态和动作，但不会假设 shape 相同就意味着语义统一。
