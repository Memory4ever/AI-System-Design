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

这是一条阅读路线，不是固定流水线。可以用一段夹爪靠近物体的视频来区分四个问题：哪些像素和时刻被编码成表示，生成器如何形成一段可能的后续画面，给定不同动作时哪些环境状态会变，以及实际动作是谁批准、下发并依据反馈纠正。画面合理不等于转移可预测；能预测也不自动授予物理控制权。Ch23～26 分别展开这四个责任，不要求所有系统依次采用同一种生成器或 World Model。

## 章节分工

- [Ch23](23-multimodal-representation.md) 拥有 modality representation、fusion、alignment 与 provenance identity。
- [Ch24](24-multimodal-generative-paradigms.md) 从 AR、Diffusion/Flow Matching、Masked/Block Diffusion 的路径与目标推到采样、并行、cache 与 commit。
- [Ch25](25-multimodal-world-models.md) 区分视频生成、环境预测、causal control 与 persistent world state。
- [Ch26](26-multimodal-embodied-vla.md) 连接 perception、VLA proposal、low-level controller、sim-to-real 与 physical safety。

## 退出契约

读完后，应能区分“生成看起来合理的 observation”与“预测可干预的环境 transition”，也能说明模型 action proposal 为什么不能拥有最终执行权。Part IV 接手这些能力的数据、目标与训练状态，而不重新定义它们的语义。
