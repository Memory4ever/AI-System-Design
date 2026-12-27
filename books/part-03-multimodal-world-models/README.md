# Part III 多模态、生成与世界模型：从表示到物理行动

## Part Question

当输入不再只是文本，系统怎样表示不同模态、生成可修正输出、预测环境转移，并最终把模型 proposal 接入具有真实副作用的行动闭环？

## 进入条件

Part II 已经建立 token、Transformer、KV 与生成语义。本 Part 复用这些组件，但为 modality、time、space、provenance、mutable state、action schema 和 safety 增加独立契约。

## 演进主线

```text
Raw multimodal signal
→ versioned representation
→ autoregressive or iterative generation
→ action-conditioned world transition
→ trajectory / action proposal
→ controller and safety envelope
→ environment observation and correction
```

这是一条阅读路线，不是固定流水线。先停在夹爪靠近杯子的那一帧。如果刚才的接触只持续了两帧，而采样恰好跳过两帧，两个不同的过程就可能留下同一份输入。先查时间戳和编码结果，再问下游模型为什么没看出接触。

若要给这段视频续一秒，生成一段合理的后续画面就能满足一类需求。若要决定是否继续推，问题变了：从同一估计出发，分别输入“停住”和“继续推”，预测的杯子位置能否经受真实观测检验？即使两个预测都可靠，推理期间杯子也可能已经滑动。此时要查的是谁能依据新观测否决旧命令。Ch23～26 分别展开这四个责任；只做续写的系统不用因此接入控制器，控制器也不必以视频生成器为前提。

## 章节分工

- [Ch23](23-multimodal-representation.md) 拥有 modality representation、fusion、alignment 与 provenance identity。
- [Ch24](24-multimodal-generative-paradigms.md) 从 AR、Diffusion/Flow Matching、Masked/Block Diffusion 的路径与目标推到采样、并行、cache 与 commit。
- [Ch25](25-multimodal-world-models.md) 区分视频生成、环境预测、causal control 与 persistent world state。
- [Ch26](26-multimodal-embodied-vla.md) 连接 perception、VLA proposal、low-level controller、sim-to-real 与 physical safety。

## 退出契约

读完后，应能区分“生成看起来合理的 observation”与“预测可干预的环境 transition”，也能说明模型 action proposal 为什么不能拥有最终执行权。Part IV 接手这些能力的数据、目标与训练状态，而不重新定义它们的语义。
