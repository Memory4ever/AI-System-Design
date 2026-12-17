# 2023-12-12 Daily：六个后到 New 与三个修订的独立准入、确版证据

主对话，非本日报作者。限 2023-12-11 BJT [作者六个 New](DISCOVERY.md#追加筛选与机构停点)和三组具名 [Replace](DISCOVERY.md#replace-精确父子补批)，沿用当日实榜。以下均不复制为 Books，明确的修订不另评分或改归原稿。

| 条目 | 处置及需保留的证据 |
| --- | --- |
| N36 [Path Crawlers v1 §§2–4](https://arxiv.org/html/2312.04657v1#S2) | **收，2+1+2=5。** 用文本游戏 simulator 将已有奖励切成分段发现，按动作组试浅策略，用开发组确定可泛化的示教路径，再测试于不同的 100 个变体；不是在最终 test 组搜路径。T1 自监督总体 .64、专家示教 .72，TWC .89/.90 但平均步数 15/6；约 500 有效动作/步时该枚举已不能越过三步。仅报告狭窄可恢复文本环境，Ch81 不改。 |
| N43 [Latent Skill Discovery v1 §§3、5–6/T1](https://arxiv.org/html/2312.04684v1#S5) | **收，2+2+2=6。** 训练阶段读问题与理由形成潜表示，在线用只见问题的映射召回示例，不用目标题金理由；取真理由的 Retrieval-R 仅作 oracle。T1 GPT-3.5 Turbo 的 Spider 49.9→53.0，但 text-davinci-003 同任务 50.2→48.6，原文"consistently"不作全局保证；人标 200 条 t-SNE 也不证明发现真实因果技能。付嵌入、潜空间训练和提示预算，仅报告 Ch74 受限选择比较。 |
| N114 [LODS v1 §§3.3–3.7、4/T1](https://arxiv.org/html/2312.04820v1#S3.SS7) | **收，2+2+2=6。** 用可更新的嵌入或 LoRA 给二维去噪分数适配当前生成物，再推动三维表示；相对 SDS 多一次 U-Net 前/反向，合并前向会有退化。T3Bench 单物体综合 52.3/51.3（嵌入/LoRA），对 ProlificDreamer 49.4；不是所有渲染后端、同预算或真实几何的对照，T1 不授等服务质量。仅报告 Ch24。 |
| N132 [Apollo's Oracle v1 §§3、5.2/Figs. 3–7](https://arxiv.org/html/2312.04854v1#S5.SS2) | **收，2+1+2=5。** 检索给证据候选、各 debater 自行筛证据，judge 判断是否一致，summarizer 再交答案；一致不能当真值。Fig.4 Wikipedia 增援 NQ 反退 2.0 点，Fig.5 对相同入口启用自选才是另一项消融；完成 QA 与 GPT-4 判分和分类判据分看。各来源噪声、轮次和调用费未配平，不把结果归成“多代理一定正确”。仅报告 Ch82。 |
| N187 [BiDiff v1 §§3–4/T1](https://arxiv.org/html/2312.04963v1#S4.SS2) | **收，2+2+2=6。** 三维几何先验与二维条件互相约束；去先验/随机初始化的 ShapeNet-Chair 图例不能当几何真值。T1 对 50 个手选提示，采样 .79/40 秒、后优化 .85/20 分、ProlificDreamer .83/3.4 小时（CLIP R-Precision、作者计时）。采样和带后处理结果不拼同工件，不能推出任意 3D 策略或端到端成本。仅报告 Ch24。 |
| N259 [PathFinder v1 §§2–4/T2](https://arxiv.org/html/2312.05180v1#S4.T2) | **收，2+1+2=5。** 为一个候选的下一步扩多个分支、约束去冗余、用受测 scorer 剪枝；不等直接取最佳完整答案。LLaMA-7B 原文称至少分叉 8 才胜端到端，GSM8K 表 2 batch 16、buffer 8 下 0.8→5.3 GPU 小时，不是同预算或整个用户请求墙钟；检查器及节点选择条件在结论内。Ch79 已有 trial/评分器边界，仅报告。 |
| R405 [Max-Margin Token Selection v3 §2.1](https://arxiv.org/pdf/2306.13596v3#page=5) → [v4 §2.1、附录 E Fig.8](https://arxiv.org/pdf/2306.13596v4#page=45) | **实质更正，作为修订。** v3 在 A/B 与步长条件下并未把方向结论限单样本；v4 的范数发散不变，但任意初始化趋向全局 max-margin **方向**的保证只在 `n=1`，`n` 是样本数，不是头或上下文长度。Fig.8 用固定线性头的 logistic ERM、`n=T=d=2` 区分 GMM/LMM 轨迹；不外推多头网络的 loss 或一般训练全局性。Ch4 现有优化/训练边界，报告更正。 |
| R442 [SmartPlay v2 附录 A/B](https://arxiv.org/html/2310.01557v2#A1) → [v3 §2/附录 B](https://arxiv.org/html/2310.01557v3#S2) | **实质文档边界，作为修订。** v2 附录已列各游戏的能力/等级，不称 v3 首创 taxonomy；v3 §2 将等级展开（如规则数阈值已有措辞改动），附录 B 公开 Minecraft 方向文本观察如何由环境特权结构得到。该文本不是模型自主从像素 grounding；未证实转换首次实现或分数复跑，保协议可审计性，不更新 Ch66。 |
| R339 [Julia CMM v2](https://arxiv.org/pdf/2205.07421v2) → [v3 §§3.6–4/Fig.3/T4](https://arxiv.org/pdf/2205.07421v3#page=7) | **实质修订。** v2 的调度/tiling 不是新发；v3 新的通信 profiler 给出改变 master 与 worker 资源分配的边界。Fig.3 六节点 Markov 的配置同时改 master 实例，3.4 秒→2.2 秒不归因于一个开关；T4 分实际与预测时间，受测 CPU Amazon 实例上规模拐点不推 GPU collective 或大模型训练结论。仅报告边界。 |

以上不替代上述条目并入后的分母/版本链接核对，也不替代本日机构、会议触发和终签。
