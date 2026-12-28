# Lab 11 — Distributed Inference

**远端命中 KV，值得把请求交过去吗？** 轮询完整副本不依赖缓存目录，短前缀时简单可靠。复用远端状态可能省去重算，也可能让排队、传输与接管成为主耗时。

## Books / Stable Node Mapping

| Stable Node | Chapter | Role in This Lab |
| --- | --- | --- |
| `INFER-SGLANG` / `INFER-DYNAMO` | Ch51～52 | Structured/distributed runtime cases |
| `INFER-KSERVE-TOPOLOGY` | Ch53 | Declarative serving topology handoff |
| `INFER-PD-DISAGGREGATION` | Ch55 | Phase split 与 KV transfer owner |
| `INFER-SCHEDULING` | Ch56 | State-aware selection owner |
| `PLATFORM-GATEWAY` | Ch62 | Request policy boundary |

## Prerequisites

从 [Lab 10A](../10-inference-serving-engine/README.md) 取得请求、调度事件和 KV 身份。A 可回放路由，B 至少需要同机两个实际进程和可消费的 KV 数据。

## A 机制验证

路由器持有带版本的摘要，worker 持有实际 KV。给两个副本分别设定排队时间和前缀命中长度，先手算本地重算与等待远端命中的完成时间。

1. 固定两个 worker 的容量和到达清单，从轮询改为负载感知，再引入前缀局部性。逐请求核对候选、预计等待、所选 worker 和实际可用状态。
2. 制造热点和过期摘要，比较按局部性选择与加入截止时间约束后的等待、饥饿和退回本地重算行为。
3. 画共驻与 Prefill/Decode 分离的关键路径。估算排队、重排、传输中无法重叠的部分与省下的重算或干扰，写出何时持平或没有交点。

## B 工程验证

1. 固定路由和资源总额，使用同一小模型在两个进程间传递 KV。锁定版本并定位发送、校验、接管与释放入口。对照本地重算，在长、短两档前缀上核对接管后的 logits 和下一 token。
2. 目的端验证模型、适配器、前缀、位置、布局、代次和校验值。源端确认后才释放。记录载荷字节和各阶段时间戳，复算一条请求从到达到交付的关键路径，分列实测时间与假设带宽下的 PD 估算。
3. 注入半包、旧代次或错误校验值，验证目的端拒用并重算。再在确认前中断源进程，按最后确认的提交位置恢复，核对可见序列和资源回收。

分开报告路由等待、命中、传输时延、重算、TTFT、TPOT、E2E、合格吞吐与恢复时间。跨进程计时使用可比时钟。旧代次不得继续交付。

## Acceptance Criteria

按[实验合同](../LAB_CONTRACT.md)分别验收。

- [ ] **A** 相同请求下复算路由与回退，定位过期摘要的影响，列出 PD 预算假设。
- [ ] **B** 两档真实进程间传输均通过数值对齐，损坏被拒用，故障恢复无重复提交。明确同机测量和跨机推演的边界。

**选做**　等设备总量实测双共驻与分离部署，再扩展跨机或异构节点。记录互联拓扑、真实并发和链路争用。

## Next Lab Handoff

11A 向 Lab 12 交付服务拓扑、worker 身份和路由回放。11B 补充进程版本、传输清单、逐请求时间线和恢复记录，供平台和治理实验复核。

**[G03 容量专项](../../tasks/todo.md#serving-投递补证)**　复用 11A 回放，在同一 GPU 预算下比较共享与固定分配遇到均匀、偏斜流量时的表现。按适配器列可路由副本、SLO 和切换、回退条件。四格测算可供 I10 答辩，11B 同机传输实测不能证明集群容量。
