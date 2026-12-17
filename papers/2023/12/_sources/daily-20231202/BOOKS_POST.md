# 2023-12-02 Daily：DMD、CompWoB 独立写后

复核者：Codex `01a25b22-1b90-7ee0-b169-d41976d98a09`，未写入两个 Books 段落，也不是本日报作者。仅验 [写前回执](BOOKS_PRE.md) 的两个 source-family 实际正文和相邻论证。结论：两处均通过；不代替日级 §6。

## DMD · Ch24

- `MULTIMODAL-GENERATIVE-PARADIGMS` 的 [Ch24 区间 map 小节](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从瞬时-velocity-到区间-map缺的是哪份信息)确有一段 `SF-2023-ARXIV-2311-18828`。它紧跟「删求值节点不能学到长跳转」的论点，提供另一种要求：放弃教师同轨迹，分别约束输出分布及一小批同噪声样本。不与随后直流和端点 coupling 的讨论混为一谈。
- 复核 [v1 §§3.2–3.3](https://arxiv.org/html/2311.18828v1#S3) 的两条数据流和 [§4.1 Table 2](https://arxiv.org/html/2311.18828v1#S4.T2)：固定教师和更新中的学生分布 denoiser 处理同一带噪学生输出，预生成教师终点只供感知回归；ImageNet 64² 在本表的 FID 是 2.62，对照去分布匹配 9.21、去回归 5.61（越低越好）。落盘文字没有把 FID 当速度、把局部消融当普遍必要性、或声称所有模式都保留。部署只取学生生成器，正文仍保留训练制备与运行评价的不同成本。

## CompWoB · Ch66

- `PLATFORM-EVALUATION-SYSTEM` 的 [Ch66 Agent and Outcome Evaluation](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#agent-and-outcome-evaluation)确有一段 `SF-2023-ARXIV-2311-18751`，在任务/工具/副作用验收清单之后、开发 trace 之前。它补的是同任务、同终点下的表述配对，不重述一般动作 tracing 或工具授权。
- 复核 [v1 §5/Fig. 1](https://arxiv.org/html/2311.18751v1#S5) 与 [§6/Fig. 2、3](https://arxiv.org/html/2311.18751v1#S6)：任务仍要求原动作次序，指令先说后续动作再补前置条件；原子成功不支持组合或变序成功。落盘没有把限定合成网页的差异外推到真实站点；保留环境复位、动作链、终局及生产副作用的独立核验。这些是本书的验收建议，不是论文逐项验证过的指标声明。

两段在 Books 的 source-family 标记均唯一；未改书稿、共享索引或 Learning State。
