# 2023-12-02 Daily：首批前八项独立证据复核

非作者主对话。对 [§§3–4](../../02/README.md#4-证据与知识整合) 首批前八项复核确版方法、关键对照和处置。来源日为 2023-12-01 BJT；日期和首批准入沿用原回执，不另动归属。不是日级 §6 签收。

| 确版 | 独立复核结论 |
| --- | --- |
| [Splitwise v1 §V-A/B](https://arxiv.org/html/2311.18677v1#S5) | Prompt 机先生成首 token，KV 由修改过的 vLLM/MSCCL++ 跨池。真实双机 coding trace 对单机均无 batching，H100 重叠传输约 0.8% E2E 增量但第二 token 增 16.5%；以 TBT、TTFT 和 E2E 九个相对 SLO 定 cluster throughput 的是离散事件仿真，不外推到实机集群规模、不同负载或当前产品。Ch55 的交接与成本比较承载原结论，现有覆盖。 |
| [DMD v1](https://arxiv.org/html/2311.18828v1) | 复用实际[独立写前](BOOKS_PRE.md#dmd只解释分布参照和逐样本锚的分工)和[独立写后](BOOKS_POST.md#dmd--ch24)对 §3、T1–3 和 Ch24 的确版复核；匹配加噪输出分布不是逐步复制教师，配对锚是另一损失，分开 ImageNet、COCO、推理步与训练代价。整合边界保持。 |
| [CompWoB v1](https://arxiv.org/html/2311.18751v1) | 复用实际[独立写前](BOOKS_PRE.md#compwob区分动作顺序与指令的文字次序)和[独立写后](BOOKS_POST.md#compwob--ch66)对 §§5–6、附录 T4 和 Ch66 的确版复核；保持同组合的措辞顺序对照与改成组合任务的差异，仿真不认证 Web 实际动作。整合边界保持。 |
| [VLM ICL v1 §§3、6](https://arxiv.org/html/2311.18021v1#S6) | 把演示图像去除、替换成空图，与去查询图像设计成不同干预。T2 IDEFICS-9B VQAv2 4-shot 的 56.15 vs 54.79 对上；T3 OF-9B 该任务 53.11 vs 54.03，提供直接反侧，不断言视觉筛选在每个模型都带来增益。保仅报告。 |
| [COSMA v1 §§III–V](https://arxiv.org/html/2311.18246v1#S5) | 软件控制 scratchpad，静态图中按整个算子调度，式 (12) 只最小化非必要溢出与取回字节；四基线交叉组合顺序和替换，共用 TFLite allocator，三预算为单算子下界、无溢出峰值与其中点。M1Pro 是解优化的宿主，NAS 切分不保全局最优、不证设备墙钟。Ch49 已有原则，只留实例。 |
| [DiffuSSM v1 §§4–5](https://arxiv.org/html/2311.18257v1#S4) | Hourglass 保持线性双向 SSM 的较长输入，但 MLP 可以缩短长度。表 1 条件 ImageNet 有工作点；LSUN 非条件表 2 Bedroom 3.02 vs ADM 1.90（作者称约四分之一训练预算），不是统一预算的胜负，不能从结构 FLOPs 换算墙钟或替架构做服务保证。保仅报告。 |
| [HiPA v1 §§3–4/T4](https://arxiv.org/html/2311.18158v1#S4.T4) | 在固定的扩散基座和一步上，rank-16 适配与高频损失是可区别的设计；T4 MS-COCO 2014 一 epoch 消融 spatial-only 17.57/.29 对两种高频项都加的 15.89/.31（FID-30k/CLIP），不能和其他配置的训练时长或 COCO 2017 合成同协议结果。保仅报告。 |
| [ROBBIE v1 §§2.3、3.1–3.2](https://arxiv.org/html/2311.18140v1#S3) | T2 六套英语提示由两类代理判分；T6 的两种受测模型对缓解方法排序不同，局部人工评价与组指标也不是同口径，不能据单一分数认证现实公平性。只采防御验收的种群、判分器和外推边界，保仅报告。 |
