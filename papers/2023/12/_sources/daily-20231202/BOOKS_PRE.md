# 2023-12-02 Daily：DMD 与 CompWoB 独立写前

主对话非本日报作者，依首批独立准入和[作者证据](../../02/README.md#4-证据与知识整合)定点复核以下两项。其余候选、源范围和日级验收不在本回执。已查 ROADMAP 各唯一 owner 与实际相邻正文；未在此步骤写 Books。

## DMD：只解释分布参照和逐样本锚的分工

- [精确 v1 §§3.2–3.4](https://arxiv.org/html/2311.18828v1#S3)：学生直接从噪声产生样本，给当前学生样本加噪，在同一带噪状态用固定目标 denoiser 和不断更新的学生分布 denoiser 估 score 差来优化学生。不是沿教师采样轨迹逐步对齐，学生 score 随学生分布改变。另一项 loss 只在预先制备的噪声与多步教师终点配对上做 LPIPS 回归，不替代 score；两支是训练组件，并非一步部署都要运行。
- [v1 §4.1/T2](https://arxiv.org/html/2311.18828v1#S4.T2) 在 ImageNet 64² 的 FID 为两项齐全 2.62、去分布匹配 9.21、去回归 5.61；论文实验不是普遍必要或所有模式被保持的证明。若保数值只绑定该配置，不转为速度。这一最小机制尚未由已有 DMD 消费段落说清。[Ch24 由一次求值进入跨时间目标](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从瞬时-velocity-到区间-map缺的是哪份信息)已区分区间轨迹和瞬时场，适合在“删除 solver 节点不能学习长跳转”段后接一个**只约束输出分布、并另给样本锚、并不学习同一轨迹**的分支，或在后文实际消费 DMD 前紧贴定义。建议整合，必须另验实际文本和位置。

## CompWoB：区分动作顺序与指令的文字次序

- [精确 v1 §5 F1](https://arxiv.org/html/2311.18751v1#S5) 的变序表达不是把真实任务下发为相反动作序列：它保留要按 A→B→C 执行的任务，用「先写 B、C，然后用 after 引用 A」打乱文字表述。应比的是同一任务和成功条件的配对，不是把语义改过的两份指令视为一种工作负载。用合成 MiniWoB 固定环境的 50 个组合；[§6 F2/F3](https://arxiv.org/html/2311.18751v1#S6) 的不同方法组给基础→组合→变序，prompted 为 94.0/24.9/18.0，transfer 为 85.4/54.8/31.0。只反驳由原子成功率替代组合或由一种表述代另一种；不能把差异归因尺寸、任务 DOM 深度或独立证明生产浏览器可靠。
- `PLATFORM-EVALUATION-SYSTEM` 的 [Ch66 Agent Outcome](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#agent-and-outcome-evaluation) 已有工具、参数、中间事实、重试和副作用；同章合成关系图段只分已见 primitive 的新组合、QA 未见 primitive。就此事实差额建议将具名配对写在 Agent Outcome 的目标清单之后、真实开发日志之前，保目标与执行顺序不变、只变文字次序这个条件，强调环境/重置/副作用的独立回归，不重复章节概念。须另验实际写入。
