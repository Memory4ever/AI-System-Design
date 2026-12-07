# 04-09 Daily：04-08 官方原榜与首批准入

## 原榜和窗口

- 本窗北京时间 2025-04-08，即 `2025-04-07T16:00Z` 至 `2025-04-08T16:00Z`（右开）。按 [arXiv 当时的官方公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，周一 20:00 美东对应北京周二 08:00 的日程；实际公告日期由原榜确认，不把提交或抓取时刻当每篇首公开时钟。
- 取 [04-08 CS 官方原榜 03:22:39Z](https://web.archive.org/web/20250408032239id_/https://arxiv.org/list/cs/new)和 [09:42:13Z](https://web.archive.org/web/20250408094213id_/https://arxiv.org/list/cs/new)第二个原始重放，正文 SHA-256 均 `393ff4d3302d163feba3a5ffa6ec226d24481573893063da63c8d8c884e90420`。榜头 `Tuesday, 8 April 2025`，同页 New 828、Cross 94、Replacement 526，总 1,448。CDX 只用于定点定位真实快照；不使用 Catchup。
- 首轮在 New/Cross #1–922 按标题找推理/KV、训练/并行、工具验证和鲁棒检索，采用 `KV cache / speculative decoding / flash attention / inference serving / LLM inference / MoE / prefill / pipeline parallel / world model / VLA / verifiable reward / post-training / test-time scaling / RAG / tool calling` 等词作入口。只读以下具名条目的原榜完整摘要与核心候选的官方精确 v1 版本页；同一 ID 不因分类另计。Replacement 只做下方两条具名差分，1,448 不是题摘或全文审阅量。

## 首批准入交接

七条都来自 New。表中是发现时的判别理由。现已由[非作者校准](INDEPENDENT.md#原件与拟入选)，七项过准入；另核 #176 的防守限定。八项作者证据见 [EVIDENCE](EVIDENCE.md)，未签正式证据或日级验收，不因提交字段改版本或日期。

| 原榜材料 | 判别增量与独立校准范围 |
| --- | --- |
| #13 [MILLION v1](https://arxiv.org/abs/2504.03661v1) | 低比特 KV 压缩不只受异常值约束，反量化算子与流水线也能吃掉收益；本文把乘积码本、非均匀量化与注意力执行联合设计。应核对码本和索引实际开销，以及同模型/长度的质量、kernel 和端到端基准；原版提交字段是 03-12，此处仅以 New 公告和 v1 定 arXiv 日期，作者仓声明 02 月录用不等公开正文。 |
| #97 [FlowKV v1](https://arxiv.org/abs/2504.03775v1) | PD 交接中 KV 离散块导致的传输调用成本与固定 P/D 角色失衡是不同问题；拟核传输批量化、动态角色切换及各自如何改变请求时延、吞吐和异构适用性，防止把传输局部均值当全请求收益。 |
| #134 [HeterMoE v1](https://arxiv.org/abs/2504.03871v1) | 以整层配比衡量 GPU 异构会掩盖 attention 和 expert 对硬件的敏感度差异；分配专家到旧卡并用 zebra overlap 与非对称 expert 配比。核 workload、网络、基线是否同卡同预算，何时跨卡通信反吃掉利用率。 |
| #231 [QE-RAG v1](https://arxiv.org/abs/2504.04062v1) | 干净问题的 QA 不足以判查询退化时的检索/生成责任；三类输入错误在六个已有任务上构成受控反例，并对照改写和鲁棒 retriever。核真实错误代表性、注入分母、是否伤及干净输入、原 query 保留与额外检索成本；不因 benchmark 名字入选。 |
| #248 [PipeDec v1](https://arxiv.org/abs/2504.04104v1) | 单请求串行多节点部署空泡会削弱独立 draft；把 draft 和目标流水结合，先把未证实预测沿流水送出，动态树处理后续更新裁剪。拟核确认/回退、同 14-stage 基线及为何只计 decode，不从单请求推并发或端到端。 |
| #541 [LagKV v1](https://arxiv.org/abs/2504.04704v1) | 以 KV 自身的相对变化作保留代理，不要求取得注意力权重；可能改变 Attention 权重不可得时的淘汰选择。核层/头/步粒度、预算相同的注意力基线、8× 退化、压缩开销与实际内核兼容，不能当无损复用。 |
| #551 [T1 v1](https://arxiv.org/abs/2504.04718v1) | 小模型的候选生成与自检可能共享能力盲点，工具仅替换验证中可执行的子问题。需核验证训练、失败分母、测试时预算和工具有效性，不把数学对照推广为事实核对或可执行结果即原题正确。与混元 T1 无关，不触发暂停来源。 |

## 代表排除与具名回查

- New #1 [What Every Computer Scientist Needs To Know About Parallelization v1](https://arxiv.org/abs/2504.03647v1)：原榜完整摘要是 PRAM、BSP、Actor 等已有概念的通识教学，不是新的训练通信、调度机制或受控系统反证。贡献排除。
- New #678 [RS-RAG v1](https://arxiv.org/abs/2504.04988v1)：原榜完整摘要以卫星图像与地标知识组成特定语料，再用联合向量化、重排和提示评估该遥感任务；未披露可复用的检索接口更改、评价漏洞或对通用 RAG 的代价反证。范围/贡献排除，不因此排除多模态 RAG 主线。
- New #130 [Deep Supervision with Linear Probes](https://arxiv.org/abs/2504.03861v1)：显示向训练注入少量可解码世界状态标签可能改变观测预测与长阶段漂移；但同核心[作者 under-review 稿](https://azaho.org/papers/2025_Linear_Probes_World_Models.pdf)及 [OpenReview workshop 版](https://openreview.net/pdf/4139b9594c0e4e2aeeee99cef8d175c898531868.pdf)已定位，作者稿公开日和版本差额尚未绑定。先隔离首公开，仅定点核原件时间与实际技术差，不扩扫 workshop。
- New #176 [RAG 污染防守反例 v1](https://arxiv.org/html/2504.03957v1#S6)，仅看 §6 已报告的防守对照。提示端的拦指令和模型判显式指令能挡住某类提示注入，却不能把同结果推广到索引内容污染；可信额外证据也未在全部设置里恢复。建议作为单条防守面补充校准，核两类失效是否应分开验，不入首批七条，不审攻击构造、效果优化或复现。
- New #720 [RWKV-7 State Tuning v1](https://arxiv.org/html/2504.05097v1#S4) 定点读 §3.4 与 §4.1–4.2：离线初态更新与推理中靠 70B 引导和每 token 多轮梯度更新的路径确实分开，但 Table 1 脚注明讲实验仍在进行、仅基线结果有效，且没有分别计 teacher 与梯度成本。不能据表把小模型状态更新视为可替代提示或更省的已验证选项；保留提案形态，当前不入选，交独立核这一具名反证。未扩读无关附件。

## 具名重要修订补检

对同一 CS 页的 Replacement #923–1448，仅用 `KV cache / speculative decoding / FlashAttention / LLM serving / mixture of experts / long-context inference / pipeline parallel / PagedAttention / tool calling / world model` 做一轮标题定位。命中两条，榜载精确 v2；下列只核会改变旧判断的差额，不把其余替换送逐篇审阅。

- #1283 [ZSMerge v2](https://arxiv.org/html/2503.10714v2)（旧名 [ZeroMerge v1](https://arxiv.org/html/2503.10714v1)，原事件归 03-18 日报）。除 §3.2 展示顺序和 §3.5 分母哑变量外，§§3.5/4.3 新增 `α∈[0.6,0.8]` 最优范围、`α=0` 等同纯驱逐的解释。后者不成立为文内一般结论：Eq. 8 令 `α=0` 只取消 log 权重修正，§3.2 的 residual slots 要 `B_r=0` 才移除；只关前者仍可发生 residual merging。§4.3 仍以 `α=0.6` 报告，无本版新增 sweep 或替代设置结果，不采用最优范围。Tables 1/2 未改；Fig. 3 的重绘归一后 18/19 个内存点和合计 33 个吞吐柱最大差小于 `1.2e-7` 轴高。v1 大 batch 叙述 116.2s、52.8% 与表 178.36s 不一致，v2 删除具体错数改称 “halved”，表不变，不采用该倍率。按[独立回执](INDEPENDENT.md#04-09-第二批准入与具名版本处置)仅记录未充分论证的解释修订，不重报、不改原归属。
- #1369 [MegaScale-Infer v2](https://arxiv.org/html/2504.02263v2)（[v1](https://arxiv.org/html/2504.02263v1)原事件归 04-05 日报）。归一对比正文段、图注和表后，两处实际差额：§2.3 将能力/带宽符号对齐正文公式的 `F/B`，A100 例的 156 tokens、每专家 39、25% 未变；§4.3 Table 3 的 H800 带宽从 3350 改 3430.4 GB/s、每价格带宽 634.5 改 649.7，仍低于 H20 2214.1，未改变文中异构部署判断。只记本版表项更正，不用它当设备规格权威或新系统结果；[独立核具名差分](INDEPENDENT.md#04-09-第二批准入与具名版本处置)通过，不重报。

## 同页系统与多模态有界补检

在同一原榜 New/Cross #1–922，把合同列的 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 作为标题与分类取交集。系统组以 `collective communication / all-to-all / GPU scheduling or cluster / LLM serving / model or tensor parallel / distributed training / attention kernel / GPU or kernel compilation / Transformer acceleration` 命中 1；多模态组以 `VLA / vision-language foundation / world model / video diffusion / image tokenization or generation / multimodal reasoning or foundation or generation / action chunk` 命中 6；Agent/后训练组以 `agent memory or collaboration or planning / tool use or learning or augmentation / RAG / test-time reasoning or scaling / verifier` 命中 9。止于同页 Cross #922；第一轮已发现的 #130/#176/#231/#678/#720 不重入。下列五条实读完整摘要与官版 v1；其他标题只是查漏入口，不称逐项关闭。

| 定点线索 | 新问题与剩余动作（不计首批） |
| --- | --- |
| #14 [Galvatron v1](https://arxiv.org/abs/2504.03662v1) | **贡献排除，独立通过。** 与 [2022 Galvatron](https://arxiv.org/abs/2211.13878) 和 [Galvatron-BMW](https://arxiv.org/abs/2307.02031) 作者不同，不当同一发布。原 PDF §4 对跨并行布局迁移的具体动作仍用推测语气；在本窗前提交的 [selector](https://github.com/Esmail-ibraheem/Galvatron/blob/2f8f6e34b88d9a0386af1ba633c68753f0297659/strategy_selector.py#L985-L1010)可更新 `current_config`，但同版本 [manager](https://github.com/Esmail-ibraheem/Galvatron/blob/2f8f6e34b88d9a0386af1ba633c68753f0297659/parallelism_manager.py#L291-L357)只初始化包装一次，`train_step` 的更新路径未见重绑模型、权重/优化器重分片或执行 group 切换；没有该新增机制可比的持续训练对照。不将选择器输出等同于已验证热切换；提交日期只锁定审读版本，不替代论文公开钟。 |
| #499 [AI in a vat v1](https://arxiv.org/html/2504.04608v1) | **建议 2+1+2=5，标准。** §4.2 满秩时不能用更少有限状态给出同一接口；§6.1 Theorem 4 则另要求在给定下一状态时，过去状态的反推分布不再依赖当前动作以外的动作序列；Appendix A 的例子能大幅压缩预测状态却仍不可逆。增量是把前向接口等价与逆向解释能力分开验，不推广为一般模拟器的内存下界，也不研究绕过隔离。 |
| #558 [SWiRL v1](https://arxiv.org/html/2504.04736v1) | **建议 2+2+2=6，标准。** §4.2/Fig. 4 同轨迹数比较四个过滤策略，过程筛选可保留终态答错的轨迹并在该组表现最好，结果过滤通常不如无过滤但 MuSiQue 例外。不能从固定条数推相同工具调用、token 或训练 compute，也不把 Table 1 的外部基线当相同工具预算；增量是终态过滤会取走过程 RL 可用的轨迹，而非取消终态验收。 |
| #637 [SCAM v1](https://arxiv.org/html/2504.04893v1) | **建议 1+2+2=5，仅防守面定点加深。** §§5–6 按实际图像与合成评价各自的参照基线看聚合变化，本文发现降幅可接近；英语与单一提示协议限制外推，跨模型结果不是同骨干、单变量换 encoder 的因果实验（§6 把这一控制留到未来）。只核评价和防守验收边界，不打开样本、生成、复现或优化路径。 |
| #703 [DOWN v1](https://arxiv.org/html/2504.05047v1) | **建议 2+2+2=6，标准。** §4.2/Tables 1–2 的门限按模型大小与任务调，平均调用随门而降但质量非单调；例如同一 Qwen 72B 在 MUSR 的 DOWN-Judge 57.76%/1.33 calls 不及 Single-CoT 58.93%/1 call。保留这一反侧；不同基线不是等调用、等 token 或等线上延迟的对照，不把门限当跨任务校准。 |

后四条都在当窗 New 原榜，版本为 v1，暂未找到同实体既有 Daily 或 Books 记录。[独立准入](INDEPENDENT.md#04-09-第二批准入与具名版本处置)同分通过，已入正式候选，[正式证据与 Books 处置](INDEPENDENT.md#04-09-第二批正式证据与处置)已独立回读。到此停查普通 New/Cross 标题；两条具名差分已有独立回执，#130 只凭新的公开日期或正文差额重开，不扩成整页审阅。
