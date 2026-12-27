# Part V Inference System：从模型资产到在线能力

## Part Question

模型资产怎样变成持续生成 token 的在线系统？在 Prefill、Decode、KV、显存、通信与 SLO 共同约束下，Runtime 应怎样分配状态和执行机会？

## 进入条件

Part IV 已交付版本化模型资产。本 Part 从 request lifecycle 开始，区分模型语义、执行机制、Serving Engine、分布式拓扑与 fleet policy，避免把单个 kernel benchmark 外推为服务能力。

## 演进主线

```text
Model artifact
→ Request state machine
→ Prefill and Decode
→ KV lifecycle
→ Iteration batching and paged placement
→ Draft / verify / commit
→ Compiled execution and serving engine
→ Distributed state-aware runtime
→ Memory tiering and phase disaggregation
→ SLO scheduling
```

这是一条追踪请求的阅读路线，不是每个引擎的必装流水线。Continuous Batching 改变谁能在下一轮执行，因而需要考虑公平性；PagedAttention 改变 KV 放在哪里，因而需要页映射、引用和回收规则；Speculation 是另一条优化选择，为推进同一请求的多个输出，引入暂态与接受／回退边界。跨设备后还要协调跨 worker 的状态新鲜度、路由和故障恢复。

拿三条长度不等的请求走一遍：[Ch45](45-why-kv-cache-speeds-up.md#一个容量小例子)算出保住了哪些计算、留下了多少历史；[Ch46](46-continuous-batching.md#一个-iteration-小例子)跟踪哪个请求何时取得执行名额；[Ch47](47-pagedattention.md#沿五轮调度追踪分配与归还)再把同一轨迹落到物理页。扩容、补位和归还不是一件事，下一轮可分配的页也不能预借给本轮。

怎样知道一次改动真的有用？固定模型、适配器、输入和生成条件，先在算子层量搬了多少字节、耗了多久，再看引擎同一轮占了几页、谁多等了一轮。最后用相同资源和到达轨迹，在客户端数有多少请求同时满足首词和后续间隔目标。比如 Prefill 端先发了首词，移交缓存时多等的时间就可能落在第二个词上。只看首词，会把等待换了位置误判成等待消失。

## 章节分工

- [Ch42～45](42-what-happens-during-inference.md) 定义 request、Prefill、Decode 与 KV lifecycle。
- [Ch46～48](46-continuous-batching.md) 拥有 iteration batching、paged placement 与 speculative commit。
- [Ch49～53](49-tensorrt-llm.md) 将机制放进执行计划、单机 Engine、结构化 Runtime、分布式 Runtime 与声明式拓扑。
- [Ch54～56](54-gpu-memory.md) 以 memory hierarchy、P/D 分离和多时间尺度 scheduling 收束。

## 退出契约

读完后，应能说明每项推理优化改变了哪类 work、state 与 SLO，而不是只比较吞吐数字。Part VI 随后把模型资产、服务、资源与 evidence 纳入组织级控制面。

