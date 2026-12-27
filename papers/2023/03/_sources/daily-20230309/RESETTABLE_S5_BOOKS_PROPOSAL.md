# 03-09 作者写前提案：Resettable S5 的状态与 scan

本窗 New #237，[精确 v1 §3.1](https://arxiv.org/html/2303.03982v1#S3.SS1)、[Appendix B](https://arxiv.org/html/2303.03982v1#A2)及 [§4.1–4.2](https://arxiv.org/html/2303.03982v1#S4)。独立首批见 [ADMISSION_COORDINATOR](ADMISSION_COORDINATOR.md)。此页是作者提案，不是书稿实物、独立 PRE 或 POST。

唯一 owner：`MODEL-LONG-CONTEXT` [Ch22](../../../../../books/part-02-model/22-long-context.md#从累加到定向编辑写入擦除与训练并行)。拟放在「仿射 scan 的并行条件还允许另一种写入折中」及其反侧之后、「非扩张的状态转移也可以包含旋转」之前。当前前肩已载 input-known 仿射转移的并行条件、代价与失败；Ch22 前文已单独列记忆窗口、训练流 reset、梯度地平线，但没有这处归约的机制。后肩接表示几何；Ch21 的路由不拥有此机制，Ch23 接观测表示契约，不在章节边界复述。

拟采用一段：

> 一个训练 rollout 可能从 episode 中间起步，又在批内跨过多个 done；因此「rollout 起点继承已保存状态」和「真边界后的新状态不能读上个 episode」不能都靠切张量解决。[Resettable S5 的受限推导](https://arxiv.org/html/2303.03982v1#S3.SS1)把 reset 标志与仿射段一起归约：右段没有 reset 时继续有序组合并传播左段已有的边界信息，右段自身已有 reset 时只保右段最后一次 reset 以来的有效后缀，不让左段状态跨过它。Appendix B 证明该算子的结合性，允许按有序前缀并行，不能重排序列；外部 done 与第一条应清空的输入对齐也必须单验，不能把任意训练 chunk 边界视为 reset。短程记忆实验的 scan 深度不消除串行环境采集；未见任务里仍有显著迁移失败，也未提供长序列 Transformer 的完整后续对照。保留初态、边界与有效步身份及数值回归，计保存/搬运、前反向和轨迹采集；边界不可信时，独立分段的串行 recurrence 或显式历史 mask 仍是对照和回退。

只请求上述单段写位的非作者 PRE 与共享写授权；未授权或 PRE 不通过均不写。若获准落盘，再由非作者实际检查段落、两侧及引用。
