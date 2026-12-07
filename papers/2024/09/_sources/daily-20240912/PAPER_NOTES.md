# 2024-09-12 Daily 论文筛选与精确版本

北京时间 2024-09-11 自然日。[原榜保存日期和完整边界](SOURCE_NOTES.md#arxiv-原榜)与[日报逐项证据](../../12/README.md#4-证据与知识整合)各有用途。以十二类加主题和具名入口扫描，标题信号覆盖 108 New、9 Cross、69 Replacement。类别为 cs.CL、cs.LG、cs.DC、cs.AI、cs.CV、cs.RO、cs.AR、cs.PL、cs.OS、cs.PF、cs.IR、cs.MA。使用模型训练、低秩、量化、长上下文、检索与生成、CUDA/GPU、分布式、语言/视觉/音频、视频、机器人教学、Agent、可靠性及同义词。标题交集只用于定位，再检查相关连续原榜段和本日作者源。原榜读完 Cross 和 Replacement 实际分节，整体为 355/62/243 个条目，跨类按 arXiv ID 合并，预印本首页提交日和后到作者页不作为 arXiv 向外可见日的替代。未覆盖非项目选题，也没有把标题命中转为全量逐项任务。

## 当日本版录取

| 原榜位置 | 精确原稿 | 独立贡献范围 |
| --- | --- | --- |
| New #45 | [FLoRA：异构 rank 的成对拼接聚合](https://arxiv.org/html/2409.05976v1) | 用各端成对因子保持完整增量的加权和，误差与通信增长有不同来源。 |
| New #180 | [Ferret：全参数本地更新与随机投影传输](https://arxiv.org/html/2409.06277v1) | 本地用一阶更新，传共享可复算的随机投影坐标以近似重建权重增量。 |
| New #333 | [MIG 推理放置的可行重排](https://arxiv.org/html/2409.06646v1) | 把合法起点、迁移临时副本和即时/未来可用显卡当分开的约束。 |
| New #338 | [LLaMA-Omni：文字隐状态和语音解码并行消费](https://arxiv.org/html/2409.06666v1) | 把语音输出接在增量语义状态上，不等待完整回复文本才送语音生成。 |
| New #201 | [Dolce：长上下文中的检索覆盖与整体评分](https://arxiv.org/html/2409.06338v1) | 改变采样片段及位置来对照局部可找与整篇必要证据。 |
| New #267 | [AIG：奖励调优后的去噪阶段控制](https://arxiv.org/html/2409.06493v1) | 让早期采样保留原先验的覆盖，后期更多消费调优分数并单独报告取舍。 |
| New #33 | [USCD：用 token 分布门限选择何时做代码对比解码](https://arxiv.org/html/2409.05923v1) | 将普通解码与移去示例的对比支路按步分流，减少对确定位置的扰动。 |
| New #110 | [LFR：阶段性重采样低置信的训练数据](https://arxiv.org/html/2409.06131v1) | 让当前模型困难程度改变数据重复率，再插入整集回看以限制永久偏移。 |
| New #247 | [GenieRedux：行为覆盖改变互动训练数据](https://arxiv.org/html/2409.06445v1) | 以训练过的探索器改变场景和动作的采样半径，并比较随机数据的互动质量。 |
| New #343 | [E2LLM：将长文档表示的消费接口前移](https://arxiv.org/html/2409.06679v1) | 长上下文按块经外部 encoder 和 adapter 编成较短表示，再供 LM 问答和生成。 |
| New #38 | [Alt-MoE：交替选择跨模态对齐的方向和参数](https://arxiv.org/html/2409.05929v1) | 将两个方向的预测与对比目标错开，各步仅更新相关参数。 |
| New #123 | [RPP：逐层替换 Q、K、V 的独立提示](https://arxiv.org/html/2409.06166v1) | 比较同参数预算下的共享与分开提示，识别少量可训量之外的接口差异。 |
| New #214 | [条件扩散的似然与语义相符性可以分离](https://arxiv.org/html/2409.06364v1) | 用重打分和分辨率/引导对照检验似然能否替代条件一致性。 |
| New #326 | [SaRA：分开稀疏可训坐标与实际存梯度的对象](https://arxiv.org/html/2409.06633v1) | 在选定的小幅值参数上训练，约束更新的有效秩，用索引 scatter 回填，只为较短的可训练叶向量保留梯度。 |
| New #90 | [ClarQ-LLM：评价交互者何时问到所需条件](https://arxiv.org/html/2409.06097v1) | 保留任务信息的依赖顺序，拆分任务所需信息覆盖和多问的代价。 |
| New #196 | [G3PT：先改变三维 token 预算再比较生成方式](https://arxiv.org/html/2409.06322v1) | 查询式多尺度 tokenizer 将 3D 表示编码给逐尺度自回归生成，另核离散表示的重建上限。 |
| New #232 | [LD-DPO：只折减成对响应超过共同长度的后缀](https://arxiv.org/html/2409.06411v1) | 按每对响应的共同 token 数保留等权前段，单独折减长侧的余下 logprob。 |
| New #348 | [GDPO：将近并列偏好转成小更新而非强制两边平衡](https://arxiv.org/html/2409.06691v1) | 同样的软标签可改变预测要拟合的目标，也可主要改变这一对的优化压力。 |
| New #186 | [HEM-LLM：把视频段内记忆和跨段注入分别限额](https://arxiv.org/html/2409.06299v1) | 把相邻帧变化用来分段，让当前片段可消费压缩的早先片段状态。 |
| New #315 | [DemoStart：让模拟重置状态随当前能力移动](https://arxiv.org/html/2409.06613v1) | 用示范的中间状态初始化教学任务，排除同一起点全成或全败的采样，再另行蒸馏可部署观察。 |
| New #126 | [随机化示例能检验主观任务 CoT 的先验依赖](https://arxiv.org/html/2409.06173v1) | 分别打乱解释、标签和两者，比较预测相似性与原任务表现。 |

Pixtral 不是论文原榜项。[来源页](SOURCE_NOTES.md#pixtral-发布和安装工件)按当日发布消息、轮子、伴随配置和后到角色记录。

## 本窗适用的修订去重

下表连接当日 Replacement 原榜与被比较的原件，列出足以影响本日报道的差异。已有发布及仅改日期、题注、格式、相关工作或版权不获取第二份技术评分。当日三家族有新增或修正证据，见正文。

| 原榜位置 | 版本 | 处置 |
| --- | --- | --- |
| R#443 | [v1](https://arxiv.org/html/2305.01457v1) → [v2](https://arxiv.org/html/2305.01457v2) | 线性系统的正交化子空间、样本估计偏差及主要数值曲线已在 v1，v2 扩写假设/证明和讨论，本窗不独立采用。 |
| R#483 | [v1](https://arxiv.org/html/2312.12391v1) → [v2](https://arxiv.org/html/2312.12391v2) | §V-A Table II 的三个实机单迭代验证新增；§IV 的简化通信模型解释分开。重要修订。 |
| R#484 | [v1](https://arxiv.org/html/2401.05618v1) → [v2](https://arxiv.org/html/2401.05618v2) | GPT-3.5 数学子集退化 27.69%、两个准确率检验与成本对照已在 v1，v2 重排、术语和图注更正。无新项。 |
| R#491 | [v1](https://arxiv.org/html/2402.02636v1) → [v2](https://arxiv.org/pdf/2402.02636v2) | v2 主表把 v1 分盛的 ACRE/RAVEN 定向结果合并，原 Fine-tuned-Specific 数值在 v2 组合标为 oracle 才能路由。序列式 ACRE→RAVEN 对照也已见 v1 Table 3。v2 正文由 PDF 复核。 |
| R#496 | [v1](https://arxiv.org/html/2402.13598v1) → [v2](https://arxiv.org/html/2402.13598v2) | v1 §4、Figure 3 和 Tables 3/11/12 已有冻/不冻与长表示加短文本、FLOPs 定义及训练条件。比较的稳定接口不再计，作者总倍率涉及统计口径。 |
| R#513 | [v1](https://arxiv.org/html/2404.09654v1) → [v2](https://arxiv.org/html/2404.09654v2) | v1 §4 与报告跨语义歧义、运行时提示和 MVTec/VisA 的主要对照已在。修订的措辞和引用不支持再列。 |
| R#516 | [v2](https://arxiv.org/html/2404.12281v2) → [v3](https://arxiv.org/html/2404.12281v3) | §IV-F 杯子 DP3 对照、50 次演示与 40% 结果已在 v2。v3 补相关工作与文字，不能从仍存在的真机差别判为新增证据。 |
| R#546 | [v1](https://arxiv.org/html/2406.12044v1) → [v2](https://arxiv.org/html/2406.12044v2) | 文字区域与图像因素解耦、§3.3 前后主张和评测对照延续，两版定点未见改变机制或对照资格。 |
| R#548 | [v2](https://arxiv.org/html/2406.18197v2) → [v3](https://arxiv.org/html/2406.18197v3) | 精确 v3 与 v2 主要机制与实验相同，极少文本项变化；之后 v4 是另一登记事件。 |
| R#562 | [v1](https://arxiv.org/html/2407.15002v1) → [v2](https://arxiv.org/html/2407.15002v2) | 较少 embodiments 下零样本曲线和辅助运动学损失的有/无图结构反向效果均已见 v1 §5.1/Fig.5，v2 扩写五种随机初始化描述。未重列。 |
| R#565 | [v2](https://arxiv.org/html/2407.18276v2) → [v3](https://arxiv.org/html/2407.18276v3) | 接受通知、用语小改，原层次化提示与实验保持。 |
| R#572 | [v1](https://arxiv.org/html/2408.05211v1) → [v2](https://arxiv.org/html/2408.05211v2) | Fig.5 自四项增至十项，其中仍只一项 Video-MME。互动与双工机制是旧内容。重要修订。 |
| R#577 | [v1](https://arxiv.org/html/2408.11795v1) → [v2](https://arxiv.org/html/2408.11795v2) | 主要 token/数据效率机制及评测延续，定点版本差额以引用/格式扩写为主。 |
| R#583 | [v1](https://arxiv.org/html/2409.00055v1) → [v2](https://arxiv.org/html/2409.00055v2) | 奇异向量正交约束与分解训练不变，摘要/图文整理。没有新 PEFT 证据。 |
| R#592 | [v1](https://arxiv.org/html/2409.02076v1) → [v2](https://arxiv.org/html/2409.02076v2) | 长文评测三任务、少样本评估、时间/空间两类要求在 v1；v2 明化场景文字与局限，未得到新对照。 |
| R#597 | [v1](https://arxiv.org/html/2409.02813v1) → [v2](https://arxiv.org/html/2409.02813v2) | [09-06 既有 MMMU-Pro](../../06/README.md#4-证据与知识整合)的文本捷径筛除、选择数和图像条件已在 v1。v2 相关工作与作者/参考文献更动无本窗新量尺。 |
| R#598 | [v2](https://arxiv.org/html/2409.02897v2) → [v3](https://arxiv.org/html/2409.02897v3) | §2.4 Table 3 移除一模型对照、校正 220 引文均长所指。单表变化，不扩展成全产品模型撤回。重要修订。 |
| R#602 | [v1](https://arxiv.org/html/2409.03701v1) → [v2](https://arxiv.org/html/2409.03701v2) | [09-07 LAST](../../07/README.md#4-证据与知识整合)已有音频 token 机制。归档许可标签和致谢变更不产生技术证据或任何新增用权声明。 |
| R#607 | [v1](https://arxiv.org/html/2409.04249v1) → [v2](https://arxiv.org/html/2409.04249v2) | v1 已有逐层加载的流水，v2 主要补相关系统、边端讨论和表述，未从同一计时量抽新证据。 |
| R#623 | [v1](https://arxiv.org/html/2409.05463v1) → [v2](https://arxiv.org/html/2409.05463v2) | 预印本定点更新未变更选用的驾驶场景主要条件，驾驶应用不单列 AI 系统候选。 |
| R#628 | [v1](https://arxiv.org/html/2409.05591v1) → [v2](https://arxiv.org/html/2409.05591v2) | 表中 36.7 保持，+2.8 校正为 +1.8，数据名 LongDomain 改 UltraDomain。保留精确更正，不用旧派生增益，不单独作本次新实验或架构贡献。 |

## 代表性关闭及首公开归属

- New #25 [OPAL](https://arxiv.org/html/2409.05902v1) 同于 [作者机构 DAC 原件](https://scholar.dgist.ac.kr/handle/20.500.11750/57857)（DOI 10.1145/3649329.3657323，2024-06-25）。按 4/128 离群与精度分路等同一性查，9 月版未识别本窗独立机制或量尺，不作重复候选。
- New #23 [MOOFA](https://arxiv.org/html/2409.05900v1) 限传统卷积子网、分层预算和 ImageNet 的平均/峰值占用。New #143 [PIM-MMU](https://arxiv.org/html/2409.06204v1) 实机表征是 UPMEM 的 CPU/PIM 数据搬运，改动为特定通道下 PIM 扩展；两者未给项目大模型算子/运行时约束下的新证据。New #301 [Transtreaming](https://arxiv.org/html/2409.06584v1) 实际为自动驾驶检测帧的未来时刻与 sAP 对照，设备运行预测不移作通用模型 serving SLA。
- New #36 [SVFit](https://arxiv.org/html/2409.05926v1) 的奇异值独立可训与既有谱适配相邻，单看冻结奇异向量和保留能量无法产生可泛化验收阈值，本窗不另扩章节。对照 R583 的 SORSA v2 是更新奇异向量并加正交正则的早稿修订，数值和对象不同，未混称同一论文。
- New #50 [MessIRve](https://arxiv.org/html/2409.05994v1) 是联想词询问和 Wikipedia 的西语资源，语言覆盖和近期公告不构成新的面向 LLM 的检索预算、真实性对照或 RAG 接口。New #166 [Self Example Retriever](https://arxiv.org/html/2409.06243v1) 实际限 ChatGPT 文本检索示例加 MultiWOZ 跨域状态追踪，保留同一数据集的应用尺度。
- New #96 [Doppelgänger's Watch](https://arxiv.org/abs/2409.06107v1) 报理论分离，实验明确留后续，材料不足以声称独立监督效果。New #165 [DiPT](https://arxiv.org/abs/2409.06241v1) 题摘可读，HTML 正文 404，当前尚无可辨认的新训练或评测控制，代表性提示变化未达到审阅准入；此处没有记为读完正文。New #308 [Skepticism Modeling](https://arxiv.org/html/2409.06601v1) 使用追加语料/微调再报不确定，标签语义和模型分数不足作新校准机制。
- New #157 [时序音频 QA](https://arxiv.org/html/2409.06223v1) 是生成时序问题和课程微调的受限试验，与模型评审量尺耦合，暂不从该轮把合成题量或自动判断当真实时间理解。New #264 [RBD](https://arxiv.org/html/2409.06485v1) 读 §3.2–4.3 的 LLaVA 类图像对比分支，受较窄幻觉指标和基准条件制约，先沿已有视觉对比解码的原机制，未从 attention 表象采用一条因果或校准断言。
- New #7、#122、#138、#206 和 #212 属生医/临床情境，#132 是 AI-for-Science，Cross #362 同属范围外。New #199、Replacement #471/#563 仅以原榜身份关闭，未进一步采用可操作的隐私提取或攻防材料。原榜与本地主题表均不是需逐请求的候选列表。

## 日期交接

- [DeepMind 机器人博客](https://deepmind.google/blog/advances-in-robot-dexterity/)显示 09-12，与本日报 DemoStart 论文同家族。博客机制不向前填，ALOHA Unleashed 核其原稿和自己的公开角色。
- [DeepMind GDPO](https://deepmind.google/research/publications/92798/)是 09-26 当期编排。其晚到机构列表不能替代 New #348 的 arXiv 日期或造第二份当日机制候选。
