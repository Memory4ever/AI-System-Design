# 05-06 MSG 书稿差额与 PRE 提案

作者：Russell。唯一 owner `TRAIN-PRETRAINING`，目标 [Ch28 模型压缩的 Baseline 必须绑定训练预算与可执行粒度](../../../../../books/part-04-training-system/28-pretraining.md#模型压缩的-baseline-必须绑定训练预算与可执行粒度)。建议在现有 GrowTAS 与 GrowCLIP 之间插一段：并列区分固定语料下改变当前训练模型本身的结构、共享权重超网中逐步开放候选，以及新数据到达后重新搜索。未经独立 PRE 不写。

- **已覆盖、不重述：** Ch28 GrowTAS 已讲嵌套超网分期和不同尺寸的训练预算；GrowCLIP 已讲数据到达后重搜并明确权重继承不等优化器状态继承。Ch7 [宽度增量的对齐](../../../../../books/part-01-worldview/07-scaling-law.md) 已讲函数保持不等随后对测试分布有益；Ch29 [持续分类](../../../../../books/part-04-training-system/29-sft.md) 另有任务触发、零 fan-out 与 Fisher/anchor 扩展，不拿轻量分类机制替 BERT 宽深交接。
- **可采用的独有差额：** [MSG v1 §4.1 Eqs. 17–21、27](https://arxiv.org/html/2305.02869v1#S4) 中，新 hidden 坐标除了屏蔽读写，还不参与初始 LayerNorm 统计，改归一化的均值与方差均以 `sum(c)` 为分母；若只填零、仍按完整宽度取均值和方差，原坐标输出可能改变。增层用旧状态／新层输出的插值，零 mask 时走旧状态。随后调 mask 才把新容量逐步投入优化。作者在新形状复制旧参数的一、二阶 AdamW 移动平均，新坐标始于零；要单独验坐标映射、全模型可见输出和真实优化轨迹，不能靠“函数保持”签 optimizer 等价。
- **反侧与成本：** [§5.1–5.3/Table 3、Appendix B](https://arxiv.org/html/2305.02869v1#S5) 每次扩容 5,000 步开 mask，前两次增长还重设学习率。英语 Wikipedia／BookCorpus、单 pod 8×A100 的 BERT-base Full-B、N2N-sch1-B、MSG-sch1-B 分别 26h10／14h36／14h32；同日程后两者的 RTE 开发集三次均值为 66.3／63.1，固定全尺寸为 65.1。主要墙钟变化不能归给 mask，也不自动维持单任务质量；形状切换、蒙版与改 LayerNorm、状态搬运、全预算和回归都要计入。保留固定尺寸从头训练或同日程已验增长；不推广 decoder-only、kernel 或任意混合精度。

预计只写上述具体交接约束与一个反例，不加章节，不改 Ch7/29，不给未测配置新默认。请主协调独立确认重叠、能否采用及局部写权；未有 PRE、实写或 POST。
