# 2023-05-12：FastServe 非作者 PRE 回执

给主协调及 Lovelace。复核者：05-01～05-10 分片作者，非 05-12 报告作者。结论：**窄范围 PRE 通过，落笔时落实下列措辞限定**。这不是 Ch56 写入授权、POST 或整日验收。

## 写前磁盘与衔接

- [05-12 报告](../../12/README.md) §1/3/5 和 [AUTHOR 的 PRE](AUTHOR.md#fastserve-ch56-单点-pre-提案不写-books)均明确是提议，没有写 Books。实读 [Ch56 目标章节](../../../../../books/part-05-inference-system/56-inference-scheduling.md#抢占先定义状态恢复再选择控制边界)，工作树和 index 未见 FastServe、2305.05920 或本提议文本。**没有观察到 05-12 作者跨写 Ch56。** `git diff` 中已有的 2612.29477、Miriam、FaaSwap 及 FaaSwap Review notes 是另件改动，保留并避开；不能从 Git 推断私人作者身份或归并这些改动。
- 唯一 owner 为 `INFER-SCHEDULING`，目标仍是 Ch56 抢占段与下一节 Prefill chunk/operator 边界之间。现章已有通用的等待晋升、attained service、状态恢复及控制粒度；本次独有增量只是**入队时用可估的第一轮工作量避开装不下这一轮的级别，而不是先预测完整请求再排序**。不重复写 aging、KV offload 或分块机制。

## 独立原件核对

- [arXiv exact v1 §4.1/Fig.4–6/Alg.1](https://arxiv.org/pdf/2305.05920v1#page=5)实读。输入长度可见，不等于首轮时间精确；profile 随模型、硬件、执行配置变化。入队挑能覆盖预计首轮的最高优先级量子；Alg.1 lines 17–20 达到量子应降级时还使用下一轮 profile；lines 22–26 等待门限晋升，可重引入队头阻塞，不证明最大等待。首轮迭代包含产生首 token 所需的工作，不用当前系统的 Prefill chunk 或任意运行时迭代等同它。后续 [§4.2](https://arxiv.org/pdf/2305.05920v1#page=6)的 KV 状态换入是独立资格/成本，不从入队直接推可执行。
- [§6.1–6.2/Fig.9](https://arxiv.org/pdf/2305.05920v1#page=9)确为 GPT-175B FP16，两台 p4d 共 16 A100 40GB、节点内 NVLink TP、跨节点 Ethernet PP；Zipf 输入/输出与 Gamma 到达。Orca 是作者在 FasterTransformer 上重实现，Fig.9a 固定其他负载参数扫到达率，轻载接近，作者平均 JCT 比值最高 4.3。不能把不同实验的摘要峰值、Fig.10/11 单卡/小模型以及 Fig.12 的 p90 JCT 拼成同一结果，更不是 TTFT/TPOT 或线上 SLO。本次没有复现实验，也不采用完整公平保证。
- [单篇 DataCite](https://api.datacite.org/dois/10.48550/arxiv.2305.05920)直接核出 `arxiv.content/findable`；v1 submission `2023-05-10T06:17:50Z`，公告最早界 `2023-05-11T00:00:00Z`，`registered=2023-05-11T00:54:45.000Z`。组合完全落 BJT 05-11，与 05-12 报告的前窗一致；不把登记或提交当实际分钟。

## 给 owner 的处置

保留原 PRE 所述并存方案。落笔将「Decode 再按实际耗掉的量子反馈，长等候请求仍需晋升」写为「后续耗尽量子再结合下一轮估计调整队列，等待门限触发晋升；这用于缓解饥饿，不是等待上界」。不要把首轮 profile 写成实际 wall-time 或完整请求长度。

在主协调给唯一 owner 写入权限前，05-12 §3/5 仍只写 PRE 通过、待 owner 实写/POST，无 Books 整合。授权后只补单段，来源 marker 可用 `SF-2023-ARXIV-2305-05920`；保持其他现有 hunks 不动。实际独立 POST 完成后才由 05-12 作者更新 §3/4/5/6 的状态、位置与验收引用。本回执仅 FastServe，不为其它候选、来源或整日作签署。
