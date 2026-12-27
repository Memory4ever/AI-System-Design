# 2023-05-06：尾批、确版差与项目事件独立复核

复核者：本轮主协调，非日报作者。与[首批回执](ADMISSION_INDEPENDENT.md)和[作者定点依据](TAIL_SCREEN.md)分工；这里不代整日验收。

- 按实际 05-05 公告原件、exact v1 保限定准入：低端硬件 [Table 1 与显存对照](https://arxiv.org/pdf/2305.02350v1#page=3)中冻结与全量 RoBERTa 的 20NEWS 是 85.81/85.59，TREC-6 是 78.53/96.67；基线动过 batch，不能用设备显存数字保证其他任务，更不是生成/LoRA 实验。普通视觉与触感 [Table 2](https://arxiv.org/pdf/2305.03051v1#page=7)中移除重建损失，两种 LPIPS 的变化分别 .070→.084、.676→1.035；组合架构与单个损失的消融分开，限平面设备和所给图样。
- [MSG v1 §4/§5](https://arxiv.org/html/2305.02869v1#S5)事实增量是宽、深等扩展可先保持函数，再将 mask 在 5,000 步逐渐打开，作者对旧/新参数分别恢复/初始化 AdamW 一阶和二阶状态。Table 3 BERT-base 的固定全模型、Net2Net 同日程及 MSG 同日程是 26h10/14h36/14h32；主要工时差不能全归给 mask。保留 RTE 反例和 BERT/语料限制，区分小模型日程、增长算子和优化器续接；采用前仍需给出实际 Books 去重落点，不预签修改。
- [OctFormer v1 §3/§4.2](https://arxiv.org/html/2305.03045v1#S4.SS2)准入等点数而非等几何体积窗口。`17×` 是 RTX 3090 上 200K 点、96 通道、6 heads 的单块实验，整体图另为 250K、不同体素大小，不能跨为端到端。作者 [项目页](https://wang-ps.github.io/octformer)及出版为 SIGGRAPH 2023，与 v1 评论误写 2022 不同；不拿提交字段或发表月份替首公告。 [PerSAM v1 §3.2/3.3 与 Tables 1–3](https://arxiv.org/html/2305.03048v1#S4)保冻结主干与两尺度权重的受限例，训练版还关闭两项语义引导，不能把所有质量差只归参数数量；DAVIS 的已用视频训练人口另算，不用于身份或追踪人物。
- 代表排除：AutoML-GPT Fig.7 确有一项实际终点，但非同搜索预算比较；稀疏 world model Fig.6 保虚拟任务回报相近，不给外部因果干预真值；Panda Table 4 的 C3-d 随 checkpoint 非单调，无法识别语料或比例主因。五个旧/新确版也已比较：MiniDisc v2 Tables 4–5 实增因素拆分，但既有候选采样与表内部分估计不能重记机制；DataComp v2 补附录及采集/过滤说明，79.2% 与固定算力 Table 3 在 v1 已有；SeqDiffuSeq 和 DiffFit 目标主文版本变更不改采用；KB-BINDER v2 主要增公开仓信息，区分项目可见和新机制。
- 同期项目：MPT-7B 迁移原始 `datePublished`、可读的 StoryWriter 当期模型卡和原帖共同支持窗内，同源官方结果只用于约 68K 续写的有界展示；ChatGLM #851 独立从事件内 MERGED 和 15:23:25Z 定位普通 history turn 约束，不推 token、生产或显存；Shap-E #1 的 02:04:59Z 与当期官方仓 README 可证工程 artifact，跟当日公告中的 v1 为一项；不拿 05-04 对象时间覆盖已证公开日。Shap-E 核 Point-E 对照和共同失败，可有两消费者，不承诺几何真实或渲染成本消失。Google Pubs 按作者列出的同期 HTML 版本 URL 与晚档标识核验，保年字段不能定日的缺口；Meta 三个同期切片与实际后续页空的限制不代日级全覆盖。

BranchNorm 的确版、实验和 Ch17 窄比较另见[独立 PRE](BRANCHNORM_PRE_INDEPENDENT.md)；只有实际章稿落盘后才能做 POST。ICLR 只以具名作者原件核贡献/日期，不能由会议日程判同家族首发。
