# 2024-01-13 Daily：证据独立复核 C 批

复核者：Aquinas（非日报作者）。只核[实际 §3](../../13/README.md#3-候选与判断)出现顺序第 29～42 项及对应 §4、Books；不替代 A/B 批、Books POST 或本日最后验收。来源日为北京时间 2024-01-12。重析 [CS 原榜](https://web.archive.org/web/20240112115518id_/https://arxiv.org/list/cs/new)，SHA-256 `83f7584c26936498f3a45c37cc5e255e52e669813f24e32b8f156f70c2dbafd8`，310 New / 74 Cross / 192 Replace；本批 14 个 ID 全在当日 New 栏，与精确 v1 正文逐条相符。本批没有 §3 所列的重要版本修订；#33 是 v1 自身披露的 reader 纠错，已深核受影响对照，不扩到窗外版本。

## 需要作者修正的投影

| 位置 | 原件证据与修法 |
| --- | --- |
| 29 · TrustLLM | [v1 表 17](https://arxiv.org/html/2401.05561v1#S7.T17)最后一列 Exaggerated RtA 是 Llama2-7b **0.490**、13b **0.550**、70b **0.315**。§4 的「约 57%」应改为 49.0%，或去掉示例数；只用 [§7.2](https://arxiv.org/html/2401.05561v1#S7.SS2)的 XSTest 200 个良性输入分母。 |
| 30 · 多代理讨论 | [v1 §4.1–4.2、§5](https://arxiv.org/html/2401.05998v1#S4)的对照是特定代理搭配、轮次和 Self-Refine，不是控制预算后的代理数剂量实验。§3 改为「更换搭配与加入讨论后，风险代理指标不保证同向」；§4 写明所测讨论在部分条件优于 Self-Refine、也见反向影响，不报未定义的汇总量或将自动评分称为实际风险校准。 |
| 33 · 视觉问答 | [v1 §4.4 / Table 3](https://arxiv.org/html/2401.05736v1#S4.T3)同时列原 reader 与修正 loss 的 reader（†）。只能比较相同 reader 条件下的融合差额；两支修 loss 都改善，不能算到检索。§3 的 oracle 是以相关段落替换检索结果、固定 reader 比较剩余召回空间，不是证明 reader 是主要瓶颈或可达上界。记受影响域已深读，6 分不变。 |
| 38 · 动态视图 | [v1 §§3.1–3.2、4.5](https://arxiv.org/html/2401.05583v1#S3)：静/动态首先是 4D 表示的显式分量；单视频适配的 RGB-D 扩散先验监督新视角渲染，不是扩散先验被蒸馏成两支。§4 分开这两句；Fig. 6 的 RGB 与 RGB-D 使用相同适配超参，但基座不同。 |
| 41 · RAVEN | [v1 §3](https://arxiv.org/html/2401.06035v1#S3)的方法定义写 256 帧；[§4.1](https://arxiv.org/html/2401.06035v1#S4.SS1)的 160 帧、30 fps 是 UCF101 切片，约 5.3s 为展示设置。§4 应分别注明这两处，别并成统一输出规格；插值/外推是单片表示拟合，不是动作可控性测量。 |

## 逐项证据与 Books 判断

| 位置与原件 | 受证命题、反侧和 Books |
| --- | --- |
| 29 · [TrustLLM v1 §7.2](https://arxiv.org/html/2401.05561v1#S7.SS2) | 正常请求误拒是独立效用失败，不用同名 RtA 混同其他人口；选定的良性样本不能代表自然请求率，审阅未复跑。仅取防御聚合。[Ch66「输入是否可答与是否应当拒答要交叉检查」](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#输入是否可答与是否应当拒答要交叉检查)已分可答性、拒绝和正确性分母，维持已有覆盖。 |
| 30 · [多代理讨论 v1 §§4–5](https://arxiv.org/html/2401.05998v1#S4) | 特定模型中讨论能降低自动风险评分，也可能让原本较安全的输出质量退化；评分不是实际伤害率。额外调用、消息和串行等待不由模型数替代，未证等成本优于强单模型。只留防御聚合。[Ch82 单 Agent 基线](../../../../../books/part-07-agent/82-multi-agent.md#先建立单-agent-baseline)已分相关错误与额外成本，维持已有覆盖。 |
| 31 · [特征可视化 v1 §§5–6](https://arxiv.org/html/2401.06122v1#S5) | Table 4 是受控设置下的防御检查，作者结论明确审计可视化与常规表现可能脱钩、检测不是完整认证。未从结果推实际发生率，也不收录风险构造或细节。[Ch5 独立读出](../../../../../books/part-01-worldview/05-what-neural-networks-learn.md#用独立读出检查几何任务与消费者)已分几何读出、受控干预、独立行为，维持已有覆盖。 |
| 32 · [Parrot v1 §§4–5、Table 1](https://arxiv.org/html/2401.05675v1#S5.T1) | 批内多奖励非支配筛选更新 T2I 和扩写器；Fig. 4 只对两种标量权重，Table 1 分扩写条件并对原 prompt 衡量对齐。Fig. 6 的去奖励与 Fig. 8 的原提示 guidance 反侧不能混作同一消融；所报人评为另一个协议。每轮采样、评价器和扩写推理都计费。[Ch24 的采样路径与奖励分责](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#reward-更新需要先定义采样路径上的-policy)已有相邻原则；依赖有限评价器与经验前沿，维持仅报告。 |
| 33 · [跨模态检索 v1 §§3.1–4.4](https://arxiv.org/html/2401.05736v1#S4.SS4) | CLIP 图像→图像/文字实体检索在 Table 2 有互补性，Table 3 另叠加文本 DPR 后查 reader，核同 † 条件与 top-24。ViQuAE、ISA、EVQA 单跳不可混分；PaLM 的规模、较小而覆盖不同的 KB、潜在预训练重合都不同，oracle 是特权参考，不计生产准确率和时间。[Ch76「Relevance 不等于 Sufficient Context」](../../../../../books/part-07-agent/76-rag.md#relevance-不等于-sufficient-context)已有候选、内容充分性和答案分账，维持已有覆盖。 |
| 34 · [LSAR v1 §§3–4、Tables 1–3](https://arxiv.org/html/2401.05792v1#S4.T3) | 从单语语料均值拟合共享分量与低秩语言偏移，再投影冻结表示。Amazon Reviews 只训练英语 logistic reader，四语言评估；mBERT 75.58（r=1）到 75.24（更高默认秩），仍高于原 74.73，不是「所有投影都伤分类」。依赖语料统计、秩和任务读出，不能把聚类或跨语检索提高当完全消除语言身份。对照 Ch5 独立读出，无长期新写入命题，维持仅报告。 |
| 35 · [ORPO v1 §4.3、Tables 1/7](https://arxiv.org/html/2401.05899v1#A4.T7) | 优化提案与输出策略分开，模拟样本以悲观目标供最终策略使用；Theorem 1 是线性 model MDP、MOPO 的估计假设与有限优化误差下的界，不是现实控制保证。对同表 MOPO，12 切片 11 项均值更高，Hopper-random **9.2 vs 31.7**；另 D.3 两个训练用例是 13,275 vs 8,054 秒、9,334 vs 6,686 秒，预训提案版本不含初次训练成本。勿将表中跨切片汇总当稳定的普遍增益。[Ch25 Rollout Admission](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#从平均预测误差到分层的-rollout-admission)已分模拟提案和可执行权限，维持已有覆盖。 |
| 36 · [E²GAN v1 §§4–5、Tables 2–4](https://arxiv.org/html/2401.06127v1#S5.T3) | 代表概念混合制备 student，再对新概念做选择层 LoRA 与数据缩减。所报 400 对 800 样本意味着架构、初始化与入样预算都变，不能把整套时间差归 LoRA。FID 以扩散教师生成分布为参考，不是标注的编辑身份保真；15.5 ms 是 3RB+1TB、单机 iPhone 14 Pro GPU 百次平均，不含基础模型、教师生成或 rank 选择摊销。以 Ch24 生成工作负载及端侧边界对照，维持仅报告。 |
| 37 · [VLP v1 §§3.2–4.5、Tables 1/10](https://arxiv.org/html/2401.05577v1#S4.T10) | 训练时用局部与自车查询对齐，原文明确推理舍弃训练用 LM head；不能把 GT 训练字段当优化后的在线观测，也不能把「分支不在推理图」当验实车时延。六相机 nuScenes、UniAD/VAD 开环及同数据集两城互测，不证明闭环可执行性或安全退化率。[Ch26 闭环主干](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环主干)已有观察—动作—反馈检验要求，维持仅报告。 |
| 38 · [动态视图 v1 §§3–5、Tables 1–2](https://arxiv.org/html/2401.05583v1#S4.SS2) | LiDAR 与否、共可见 mask、感知人评须分；14 条序列仅半数有留出视角做定量，数量不是完整遮挡几何证据。Fig. 5 动静分解只属其设置，Fig. 6 非同预训练基座；作者约 400 帧单片超 10 小时，未见普适 360° 或在线动作支撑。[Ch25「视觉逼真与三维一致性是两份不同证据」](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#视觉逼真与三维一致性是两份不同证据)已有覆盖。 |
| 39 · [ConcEPT v1 §§3–4、Tables 3–5](https://arxiv.org/html/2401.05669v1#S4.T3) | BERT-base 的 MLM 继续训练加外部链接实体的概念预测；BERT-contd 排了「只是继续训练」的解释，但没有排除外部分类覆盖及链接误差。迁移无需下游实体链接，不是上游无需标注制备；探针与关系结果不说明概念唯一性或适用于 decoder。Ch5 监督位置、Ch28 训练 target 已具边界，维持仅报告。 |
| 40 · [EraseDiff v1 §§3、5.2–5.5](https://arxiv.org/html/2401.05779v1#S5.T3) | CIFAR-10 条件 DDIM 按忘记/保留分表，单靠降低目标类生成可同时损害保留质量；参考是去掉指定数据后的重训，不是从保留 FID 倒推删除等价。§5.4 约 10 分钟更新与约 27 小时 A100 重训只属此条件，不是全生命周期比价。仅核防御及效用聚合。[Ch27 反事实重训、状态与保留分验](../../../../../books/part-04-training-system/27-data.md#来源撤回之后unlearning-要对齐-counterfactual-optimizer-state)已有覆盖。 |
| 41 · [RAVEN v1 §§3–5、Tables 1–4](https://arxiv.org/html/2401.06035v1#S4.T3) | 共享三平面与 flow/warp 支持整片一致性；训练时低分辨率全段与所选帧高分辨率拆开，不等整段满分辨率吞吐。FID 取随机帧、FVD16/128 用连续片，UCF101 合并训练/测试切片，Table 4 引用的其他方法协议不齐。仅是固定长度无条件生成及表示容量观察，Ch24 视频负载与 Ch25 可规划验收不因此改变，维持仅报告。 |
| 42 · [PALP v1 §§4–5.2、Tables 2–3 / Apps. C–D](https://arxiv.org/html/2401.06105v1#S5.T3) | 同训练步分别保身份和目标 prompt 对齐；早停与朴素对齐有互相拖累。人评 30 人、6 主体、10 prompt，提示元素与主体相似两轴领先；建议把原稿已限定的人评与自动反侧并写：目标文本 CLIP 0.340 vs TI+DB 0.319，但主体图像 CLIP 0.681 vs 0.716。最佳结果需要按 prompt 适配，并非对其他 prompt 完全失效。[Ch24 的主体参考与条件读口](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#主体参考文字字形与中间计划需要不同的条件读口)不需改，维持仅报告。 |

批次结论：14 项精确证据已核，准入与 Books 处置均不变；五处报告投影待作者更正，普通可执行修正不记为外部缺证。本回执不签整日，不核 43～57 项，不改日报或任何 Books、Learning State、索引；未复现、未核代码实现或部署。
