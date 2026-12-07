# Daily Research — 2025-07-22

**规范：** V3
**窗口：** 2025-07-21 ～ 2025-07-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T12:34:40+08:00

## 1. 结论

已恢复 arXiv 本窗官方公告，CS 目录 655 条（363 New、42 Cross、250 Replacement），不是项目候选数。19 个家族为 16 个首次论文事件、1 个模型发布、2 次重要评价修订；19 项必要证据和 Books 决定均已独核。DistFlow 分开阶段数据布局与控制责任，NABLA 分开当前步的块支持与跨步缓存。当前 Books 判断为 2 处实际整合并通过独立写后、2 项已有覆盖、15 项仅报告。日级独立复核已通过。

## 2. 来源覆盖

查询、日期夹点及限制详见[本日来源记录](../_sources/daily-20250722/SOURCES.md)和[首批准入](../_sources/daily-20250722/CALIBRATION.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 已读 07-19/07-23 Research Index 原件；保 07-17 Agent 与 07-22 Penda。IMO 后续机构回顾指到具名 OpenAI 原帖 | 受阻 | 原帖正常访问 403，需可读当时原件或等价机构当日发布，不用回顾冒充原帖 |
| SRC-ANTHROPIC | 07-21 Research 原件无定日条目；News 有 EU Code、能源投入建议 | 受阻 | 需同窗 Research 正式目录或技术稿，News 不替代 |
| SRC-GOOGLE-AI | DeepMind Publications p2、07-21 IMO 与标注卡；Google Research Blog 07-22 → 07-17。AAAI 登记标注论文 10-15 出版 | 受阻 | 07-21 标注卡不是同日可读正文，Research Pubs 缺按日目录，部分来源保留 |
| SRC-META-AI | Research 历史回放仅主题入口；工程 AI Research p2 夹 08-04 与 07-16；专门 Publications 档无同期回放 | 受阻 | 需可定界 FAIR 正式历史研究流或具名原稿，工程流不替代 |
| SRC-QWEN | Blog p2 跨窗；Qwen3 官仓 07-21 声明与同日作者制品卡 | 已检查 | 只证所查发布和卡，不倒填后期模板/1M |
| SRC-DEEPSEEK | Research 10-21 → 05-14，API 08-21 → 05-28；R1/V3 默认分支按窗口 HTTP 200 空数组 | 已检查 | 限可见日期流与所查默认分支，不外推其他分支或部署 |
| SRC-MOONSHOT | Kimi Platform Blog 邻近 07-17/07-11；K2 默认分支本窗 200 空数组 | 已检查 | 限两条具名入口，不代表全部项目 |
| SRC-TENCENT-HUNYUAN | 用户指定所有渠道停查 | 受阻 | 只在用户明确恢复授权后重开 |
| SRC-ZAI | Research 无同期回放；GLM-V 作者仓 07-16 奖励制品与 07-28 GLM-4.5 官网首帖只作近邻 | 受阻 | 需要同窗 Research 历史原件或具名差额，两个项目不证明全流夹窗 |
| SRC-BYTEDANCE-SEED | [官方英文论文与 Blog 日流](../_sources/daily-20250722/INDEPENDENT_COVERAGE_20261123.md#原榜与外源独立实取)恢复两类限定目录；#127 与 07-18 作者 PDF 同核 | 已检查 | 论文 GR-3 卡标 07-21，但只链接未定版 arXiv PDF；日期字段不证明当时可读正文。见 §5，仅限可见目录 |
| SRC-BAIDU-ERNIE | 官 Research 08-14 → 06-30；旧 Blog 导航和官方仓可见，默认分支窗内查询 403 | 受阻 | Research 切片可用，代码子流需同窗正常响应或具名版本来确认 |
| SRC-XIAOMI-MIMO | 官网 Papers 09-19 → 06-04，MiMo 默认分支本窗 200 空数组 | 已检查 | 限官网可见切片与具名默认分支 |
| SRC-MINIMAX | 中英 Blog、Agent Tech 当前跳转、M1 默认分支和 07-14/07-23 原件均实际检查 | 受阻 | Agent Tech 最近存档落 2026；M1 此窗空查询只限主分支，缺同日研究/技术流 |
| SRC-ARXIV | [当日 CS 原公告](https://web.archive.org/web/20250721114742id_/https://arxiv.org/list/cs/new)止 #655；按十二分类做 155 个主题题名路由，实取 39 个具名题摘及强信号精确版本 | 已检查 | 仅指有界主题与具名样本；#335 的跨出版渠道日期保留，不用 Advanced Search 补日级证明 |
| SRC-OPENREVIEW | 仅按 NABLA 同核和 CUDA-L1 后续评价变化触发，论坛/PDF 的正常请求受限 | 受阻 | 验证不绕；CUDA-L1 的后续 arXiv v13 只作评价异动信号，不能代替精确 v1 |

## 3. 候选与判断

19 项均已完成必要证据和 Books 的独立复核；两个实际写入另有写后复核。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Tunnel Vision](https://arxiv.org/abs/2507.13361v1) | 2025-07-21 | 用三类非局部视觉任务区别局部识别与跨区组合；2+1+2=5 | 标准完成 | 仅报告：合成诊断加强已有分层评价，不单设视觉算法解释 |
| [MADI](https://arxiv.org/abs/2507.13401v1) | 2025-07-21 | 带噪输入再遮蔽，另用暂停占位增加推理侧选择；2+1+2=5 | 标准完成 | 仅报告：选档与保真代价有价值，不能支撑通用编辑或推理扩算机制 |
| [NABLA](https://arxiv.org/abs/2507.13546v1) | 2025-07-21 | 自适应块支持与固定邻域按并集合用，避免全由近似热度定可见域；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 当步注意力支持](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#current-step-adaptive-and-local-attention-support)，[独立写后通过](../_sources/daily-20250722/BOOKS_POST_20261123.md) |
| [LoopServe](https://arxiv.org/abs/2507.13681v1) | 2025-07-21 | 分用新输入和实际输出驱动 prefill 稀疏化、decode KV 重选；2+2+2=6 | 标准完成 | 仅报告：两阶段调参反例，未证长期读集的状态与恢复合同 |
| [DistFlow](https://arxiv.org/abs/2507.13833v1) | 2025-07-21 | 把阶段数据面分到节点，按 DP 变化决定本地读或重新分片；2+2+2=6 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 阶段消费布局](../../../../books/part-04-training-system/36-distributed-training.md#rl-stage-consumption-layout)，[独立写后通过](../_sources/daily-20250722/BOOKS_POST_20261123.md) |
| [CUDA-L1](https://arxiv.org/html/2507.14111v1#S2.SS4) | 2025-07-21 | 实测速分兼作梯度奖励和后续对照上下文；2+2+2=6 | 深入完成 | 仅报告：采用受限方法命题，不采用受基线变化影响的性能结论 |
| [Qwen3-235B-A22B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-235B-A22B-Instruct-2507/blob/0f2e3334491676a1dff8bfc6ea843408f40e4c63/README.md) | 2025-07-21 | 固定 non-thinking 改变标记与开关的客户端合同；2+2+1=5 | 深入完成 | 仅报告：版本接口事实，不代表所有历史消息、模型或 runtime |
| [The Illusion of Thinking v2](https://arxiv.org/html/2506.06941v2#S4.SS4) | 2025-07-21 | 重要修订：增加 Checker Jumping 给定算法对照，把首错步数按四环境分开；不重复评分 | 深入完成 | 仅报告：扩充特定输出协议下的反例，不是通用推理机制或能力上限 |
| [DyG-RAG](https://arxiv.org/html/2507.13396v1) | 2025-07-21 | 事件及时间锚同时成为候选单位，检索后按时间线交给生成；2+1+2=5 | 标准完成 | 仅报告：未证明时间声明真实，组合收益与代价未拆齐 |
| [Revisiting LLM Value Probing Strategies](https://arxiv.org/html/2507.13490v1) | 2025-07-21 | 读出稳定性与情境行动打分的相关性是两份证据；2+1+2=5 | 标准完成 | 仅报告：Ch66 已分开条件偏好读出与独立行为，本项是有限代理反侧 |
| [LoRA-Loop](https://arxiv.org/html/2507.13568v1) | 2025-07-21 | 任务生成器适配两端采样，合成回放只收旧模型高置信条目；2+1+2=5 | 标准完成 | 仅报告：有限回放实验，不改 LoRA 参数化或真实数据保留策略 |
| [PLUS](https://arxiv.org/html/2507.13579v1) | 2025-07-21 | 可读摘要条件化奖励模型，偏好预测回过头监督摘要者；2+2+2=6 | 标准完成 | 仅报告：具体奖励条件接口，不批准用户身份、长期记忆或隐私合同 |
| [When Seeing Overrides Knowing](https://arxiv.org/html/2507.13868v1) | 2025-07-21 | 用事实／反事实 token 相对读数对照跨模态冲突与局部干预；2+1+2=5 | 标准完成 | 仅报告：诊断受干预人口与排序分母限制，不采通用模型控制 |
| [Agent KB v3](https://arxiv.org/html/2507.06229v3#S4) | 2025-07-21 | 重要修订：把不同尝试数口径分开，重算同 `pass@3` 基线差；不重复评分 | 深入完成 | 仅报告：纠正评价比较，非新经验检索机制 |
| [VLA-Mark](https://arxiv.org/html/2507.14067v1#S3) | 2025-07-21 | 将视觉语义保持与水印检测分列，不把高检测率当作图文质量；2+1+2=5 | 标准完成 | 仅报告：同数据、有限长度的防御测量，不认真实来源或通用鲁棒性 |
| [KiC](https://arxiv.org/abs/2507.13666v1) | 2025-07-21 | 用弱模型多份自由回答选择代表并决定是否升级；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#从经验-confidence-threshold-到有条件的-risk-contract) 已区分开放回答等价、接受／升级及全账 |
| [THEATER](https://arxiv.org/abs/2507.13758v1) | 2025-07-21 | 成对 judge 防御测量中，分开可核事实题与人类偏好题后，受测模型相对表现会反转；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#reference-的来源与支持关系必须先被审查) 已要求分开参考资格、准确率与格式敏感性 |
| [DiViD](https://arxiv.org/abs/2507.13934v1) | 2025-07-21 | 扩散解码分别读取全局静态条件与本帧动态条件，并用联合交换和跨码泄漏互验；2+1+2=5 | 标准完成 | 仅报告：Ch24 可承载条件路由，现有对照未拆出组件独立贡献 |
| [Generalist Forecasting](https://arxiv.org/abs/2507.13942v1) | 2025-07-21 | 各冻结主干预测未来 latent，用仅在真实观测上训练的固定任务头贯通感知与预测评价；2+2+2=6 | 标准完成 | 仅报告：Ch25 的被动预测内评估；不改动作条件状态转移，也不单凭读出给主干归因 |

## 4. 证据与知识整合

准入只证明值得审阅；证据审阅进度从 §3 判断。

### [Tunnel Vision](https://arxiv.org/abs/2507.13361v1)

公告 New #6。[v1 §§3–4、附录 A/B](https://arxiv.org/html/2507.13361v1#S3)分双图比较、离散线索搜索与连续轮廓。局部块可读不等于整网格串联正确：单格 OCR 正控只覆盖抽样的模型与局部人口，scavenger 的 9.00% 随机基线下仍有强模型明显高于随机。在电路题，唯一颜色能用端点匹配绕开路径追踪；同色形态去掉这条捷径，最高 27%（随机 14.3%），不等于证明模型使用或缺少某个内部视觉算法。双图默认接近随机也不能抹掉其他变体的改善。Ch66 [视觉状态与干预约束](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视觉状态与阶段干预要分开记录信息权限)已要求拆局部可见性与联合归因；本项保控制设计及反例，只在报告中采用。

### [MADI](https://arxiv.org/abs/2507.13401v1)

公告 New #39。[v1 §3.1.3、§3.3、§4.1/Tables 1–3](https://arxiv.org/html/2507.13401v1#S3)中，MAgD 在某些较高噪声的训练步对带噪 latent 再遮蔽，监督仍是预测原噪声；单用该训练改动，不要求改变标准反向采样。Pause Tokens 是另一个仅推理的条件长度/候选档位旋钮，不是多跑去噪步；逐样本试多个档并按已算指标挑选要另付费，不能作在线单次保证。§4.1 的同口径示例 CLIP-Dir 0.126→0.134 时 DINO 0.873→0.869；重新微调并扩展提示是另一轴，不能把提示、训练目标和搜索收益相乘。Ch24 [局部编辑与保持](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#局部编辑先确定对应再确定允许更新的状态)已分未请求变化与编辑目标；该有限 OmniGen 图像对照不增加可单独验证的普遍保持机制，仅报告。

### [NABLA](https://arxiv.org/abs/2507.13546v1)

公告 New #96。[v1 §2.3、§3.1.2–3、§4](https://arxiv.org/html/2507.13546v1#S3)按块平均 Q/K，用缩小图逐头做 softmax、排序和阈值选块，后端仍在选中整块上做实际注意力。只用静态 STA 可能丢远处关系；只用自适应可出现块边界（附录 B 示例），因此取两套 mask 的并集交给 Flex Attention。并集会扩大支持，不从粗图质量推出 attention 误差界。§4.3 的 2B DiT、512×512 阶段比较为 10.9→7.5 秒/迭代；高分辨率 Wan2.1 14B 蒸馏、4×H100 计时及 50 人有限偏好测量是不同评价，Table 3 图注的 80% 也不等同单臂参数 0.7。Ch24 已补[当步动态块与固定邻域取并集](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#current-step-adaptive-and-local-attention-support)，不改跨步缓存或内核机制，[实际写后通过](../_sources/daily-20250722/BOOKS_POST_20261123.md)。

### [LoopServe](https://arxiv.org/abs/2507.13681v1)

公告 New #160。[v1 §5.1–5.3/Algorithms 1–3、§6.2–6.3](https://arxiv.org/html/2507.13681v1#S5)从上一轮回答＋当前输入抽样 query，对全历史 keys 估计每头竖线/斜线保留质量；这只约束抽样注意力分数，不保证全历史任务质量。生成把新 token 追加到序列，在周期边界按近期实际输出来重选每头 top-B 输入 KV 视图；不等于已证用更少永久存储、已实现淘汰后精确恢复或跨请求复用。H100 80GB、Llama3.1-8B/Qwen2.5-7B 的两个单轴消融见 Fig.7；256/512 预算时开头/中间问题反退，重选过频也增开销。Fig.6 严格只对作者 naive-attention 基线，不外推优化引擎与服务 SLO。Ch45 已有用真实输出延迟选择的分支；周期新信号与跨轮线图保留在报告，不以 v1 未交代的物理驻留协议改写书稿。

### [DistFlow](https://arxiv.org/abs/2507.13833v1)

公告 New #226。[v1 §§3–6、Figs.4/6–8](https://arxiv.org/html/2507.13833v1#S3)保留读取全局 DAG 的 Planner；它可串化逻辑同层操作以避免资源争用，各 GPU worker 执行任务链，并非无控制面或异步训练。每节点一个 Databuffer，例中 TP rank 0 写入中间样本；同节点匹配切片走共享内存，DP 变更时由 Databuffer 分片、all-to-all、拼接后按新 rank 交付。§7 的 vLLM/FSDP 是与 verl 0.4.0 共享的基线设置；PPO Fig.9 的 1.09–1.64×、GRPO Fig.10 上限 2.62×、基线 OOM 后按其可行 batch 调整才见的峰值（Fig.12）为不同人口。32B VLM 在 64→512 卡保留 80.5% 每卡吞吐；72B 超过 256 卡退化。Ch36 已补[消费布局与交接](../../../../books/part-04-training-system/36-distributed-training.md#rl-stage-consumption-layout)，保留原集中路径，区分同 DP 数与同布局，以及生产者就绪与消费者完成；后两者是设计约束而非作者验证的故障协议，[实际写后通过](../_sources/daily-20250722/BOOKS_POST_20261123.md)。

### [CUDA-L1](https://arxiv.org/html/2507.14111v1#S2.SS4)

公告 New #356。v1 §2.4/§3.1–3.4/Tables 4–5 把可执行、正确性和相对耗时评分的阶段分开；同一个性能分一边用于 GRPO 更新，一边作为后续上下文样例的标签。固定权重的演化式比较与增参数更新分开，`stage1+2 + GRPO` 是关键去掉比较上下文的对照；250 个 KernelBench 题、每题计时有上限，直接模型多次取优和多轮搜索的生成预算不能视为等同。后续 [arXiv v13 摘要](https://arxiv.org/abs/2507.14111v13)也明确改用/补报默认、compile、CUDA Graph 等基线；不能直接相减解释 v1 数字，也不将 v1 均值或跨 GPU 宣传采作证实。标准之外只加深评价边界；不读规避验证案例，不运行生成代码。仅报告反馈信号的双用途。

### [Qwen3-235B-A22B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-235B-A22B-Instruct-2507/blob/0f2e3334491676a1dff8bfc6ea843408f40e4c63/README.md)

官仓当日发布声明和当日制品卡可互证。对照[旧混合型号模板](https://huggingface.co/Qwen/Qwen3-235B-A22B/blob/d5280577feb14062e43e5d6ad97fcdf9d2f581cc/tokenizer_config.json)和[同日新模板](https://huggingface.co/Qwen/Qwen3-235B-A22B-Instruct-2507/blob/3d2db25e0e076aabc0e35029940678544eab7134/tokenizer_config.json)：旧版可按 `enable_thinking=False` 在生成入口补空标记，新版新生成入口没有该分支；官方卡声明此型号只输出非思考模式。新模板仍可把历史 assistant 的 `reasoning_content` 或已有闭标签序列化成历史标记，故不能要求整个输入没有标记，不能说缺少内部推理，也未运行服务 API。原卡仅 262,144 native，不倒填次月 1M；属于版本接口，不写 Books。

### [The Illusion of Thinking v2](https://arxiv.org/html/2506.06941v2#S4.SS4)

公告 Replacement #556，比较 [v1 §4.4/Fig.8](https://arxiv.org/html/2506.06941v1#S4.SS4) 与 v2 §4.4/Figs.8–9。旧稿的给定算法对照只在 Hanoi；v2 加 Checker Jumping，所测提示下未见给算法消除失败，另将 Claude 3.7 Sonnet thinking 的首错步数按四环境展开，同一环境难度增加也不必单调延后首错。§4.1 与附录绑定具体 Claude/DeepSeek 型号、格式筛选、样本数及部分配置 64k 输出上限；上限不是等实际计算，要求输出完整动作序列也不是外置执行器。只采用“提供算法说明不是已验证执行”这条评价差额，不从曲线推模型普遍不能推理、任意长输出下仍失败或不同模型的内部策略。不重复评分，仅报告。

### [DyG-RAG](https://arxiv.org/html/2507.13396v1)

New #35，§§3.3–3.5、4.1–4.5：用事件文本和时间锚构成检索单位；查询同样拆语义与时间，图按实体关联与时间邻近提供后续候选。时钟邻近不是事件真实或因果。统一 Qwen2.5-14B/BGE-M3 的三个改编时序 QA 集只测与参考答案的 token overlap；改事件索引同时改单位和边，去时间线的消融也同去提示，不能把成效单分给图或 CoT。HippoRAG/LightRAG 计时更低，须付抽取、图构建及重排。报告保事件单位这一受限方案，不改 Ch76 可信时间和证据身份边界。

### [Revisiting LLM Value Probing Strategies](https://arxiv.org/html/2507.13490v1)

New #70，§§3–5、7、9：token 概率、序列似然和生成式抽取，在同题轮换模板、选项顺序及标签；序列似然较稳不等于对人口或操作有效。与模型对合成情境行动的打分只弱相关，多在 0.1–0.3，部分 Qwen 用文本读出约 0.4，不能一概说无线索。后者由模型评分而不是真实行动；关闭共同误读，不给发布或价值普适结论。Ch66 已分开条件偏好和独立行动测试，属测量反侧，仅报告。

### [LoRA-Loop](https://arxiv.org/html/2507.13568v1)

New #106，§3.2、§4.2.2/Tables 3–4、§4.3.2：用更新后的 VLM 对本任务真实样本取高、低置信各半来适配冻结生成器的 LoRA，到下一轮用旧轮冻结 VLM 给合成候选打分、只留每类高置信回放。低置信是边缘候选不是独立验证的难例。MTIL 对照无 AWC 时两组件相对基础 +0.4 pp Avg、+0.9 pp Last，较高 rank 反退；不能由小写入量忽略所有候选生成、教师打分与旧能力回归，也不能推广为替换真实回放的无损方法。仅报告。

### [PLUS](https://arxiv.org/html/2507.13579v1)

New #113，v1 §§4.1–4.2、6.1–6.4/Tables 1–2：文本摘要是偏好评分器的输入，偏好预测质量又作为摘要策略的反馈，两者不是同一个 reward。相对直接上下文或零样本摘要，合成 Pets 跨主题对照较强；PRISM 来自真实用户但无 oracle 且表 1 仅一 seed，移植到 GPT 的评分/生成不代表真实用户接受。摘要可编辑只是接口，不证用户事实、同意、隐私或长期正确；保未个性化评分和原始偏好对为比较。只认具名条件化方案，不把 v4 结果倒填。

### [When Seeing Overrides Knowing](https://arxiv.org/html/2507.13868v1)

New #242，v1 §§3.2–3.4、4.3–4.4、Limitations：反事实视觉与模型既有知识构成两个预选 token 的相对读数。选定头干预能让 LLaVA-NeXT 的事实 token 胜过另一 token 的比例从 22% 到 74%，随机头对照影响较小；强干预的事实 token 平均全词表名次反从 3 退至 31，故相对读数不是实际生成正确率。保 Gemma 对照和局部视觉区域的范围，不将支持视觉的回答当成已证真实、不采用定点干预配方或生产控制。

### [Agent KB v3](https://arxiv.org/html/2507.06229v3#S4)

Replacement #586，定点复比 [v2 §4/Table 1](https://arxiv.org/html/2507.06229v2#S4) 与 v3 对应表。GPT-4.1 的增强分仍 73.94%；原表相对基础 55.15% 写 +18.79 pp，v3 用同为 `pass@3` 的 68.48% 得 +5.46 pp。普通 `pass@1` 55.15→61.21% 保持，不能混同额外反馈、生成与相同尝试次数。只采用 GAIA 分母纠正，SWE 只看评价协议、不取任务或复现。[原先发事件](../10/README.md)不移，不重复评分、仅报告。

### [VLA-Mark](https://arxiv.org/html/2507.14067v1#S3)

New #336，只采用 v1 §§3.1、3.2.1–2、3.2.4 的防御检测和正常输出质量对照。AMBER 图像描述限定最长 200 token；视觉语义参与分配后，DeepSeek-VL 的 PPL 比 SWEET 低（5.73 对 7.00），但检测 AUC 也低（97.36% 对 99.92%），不能宣称检测与质量同时全面改善。无 SCT 的行缺 PPL，且改变检测配置，不能当等检测预算的质量消融。PPL、BLEU 与文本相似度都不能认证图像事实；不读测试扰动操作、不外推短文本开放环境的误报与耐受，也不把水印分当真实来源证明。仅报告。

### [KiC](https://arxiv.org/abs/2507.13666v1)

New #153。[v1 §§III–IV、Tables I–III](https://arxiv.org/html/2507.13666v1#S3)在实际样本中选一个代表回答，再按词项加权的同组一致性判断接受或改求 GPT-4，不先把自由回答强制转成同一标签。每题先生成 10 份 GPT-3.5-turbo 回答；Table I 在同任务、同 GPT-4 自动判分下比较单用强模型、EM 和 KiC。固定表中阈值时，TruthfulQA 的 API 账单 $1.71→$1.15，但准确率 69.77%→63.89%；改成开放问答的 MMLU Sociology 为 $0.58→$0.46、61.19%→62.19%，不能将一个子集的净收益写成保质保证。Table III 的仅选代表比较也不是整条级联。所有弱采样、选择计算和实际触发的强调用都计成本，不拿强模型调用率代替全账，不用同模型判分或词面一致性给语义正确性、服务尾时延签字。Ch56 已覆盖开放回答分簇、经验阈值、整账和升级退路。

### [THEATER](https://arxiv.org/abs/2507.13758v1)

New #196，公告为 WIP。[v1 §§2.2–2.3、3.2、3.4](https://arxiv.org/html/2507.13758v1#S3.SS2)只取防御评价的成对判分。事实题用改编 MMLU-Pro 的单一正确答案；主观题用 Truthy-DPO、Orca-DPO 的人类偏好标签。准确率是 judge 的选择与相应参考相符的比例，不是生成器答题正确率。受测条件下，专门推理模型在事实切片相对更稳，而部分人类偏好切片上对应排序反转；不合并分母，不从不同训练、模型和数据推出专门推理训练是原因，也不把偏好标签当客观真值。部署中的防御结论仍各用可核参考或独立人审。Ch66 已有参考资格、格式偏好与有标签准确率的分责；仅取评价，不记录测试构造或操作。

### [DiViD](https://arxiv.org/abs/2507.13934v1)

New #274。[v1 §§3.1–3.3、4.2/Table 1](https://arxiv.org/html/2507.13934v1#S3)由首帧特征产出全局静态 token，后续帧相对首帧的特征残差经序列编码变成帧级动态 token；去噪时全帧读前者、各帧只读取自身的动态条件。MHAD 留出片段上交换条件后，DiViD 的身份和动作同时正确率为 28.4%，高于 DBSE 的 13.7% 和 SPYL 的 17.6%；DiViD 的静态单项 94.1% 低于 DBSE 的 99.0%，动态单项 29.4% 低于 SPYL 的 44.1%。冻结编码器的两个交叉分类探针给平均泄漏 70.9%，低于 DBSE 的 83.5%，并不等于零泄漏或信息独立。MEAD 示例不替代 MHAD 量化对照。训练和多步解码都付费；跨模型整套比较没有把路由、噪声日程、瓶颈和正则逐一配平。Ch24 保留既有全局／局部条件讨论，本项是有限交换反侧，不采作因果解耦或普遍视频控制。

### [Generalist Forecasting](https://arxiv.org/abs/2507.13942v1)

New #279。[v1 §§3–6、Fig. 3、Table 2](https://arxiv.org/html/2507.13942v1#S3)分别在各冻结主干的空间训练扩散预测器，从 4 个观测帧抽样后 12 帧的 latent；只用真实观测帧训练的任务读出在预测时保持固定。分别比较像素、深度、点轨迹和框轨迹，逐例 10 次采样的任务误差与数据集任务空间的 Fréchet 距离和时间方差不互相替代。ScanNet 深度逐例读数中 VideoPrism 看起来接近较强模型，而 Table 2 的深度 FD 为 948.14、W.A.L.T. 为 222.92（低为好）；同一 W.A.L.T. 的点轨迹 FD 又不及 VideoMAE。只把反侧归于所测主干、预测器和任务读出组合，训练、读出及重复去噪都计费，短观测窗和聚合分布均不证明给定历史的校准。Ch25 已区分预测观测与干预后转移；此项仅作前者的评价实例，不读入动作或规划因果。

## 5. 缺口与下一步

本窗候选已全部核对。两个实际 Books 写入通过独立写后复核，其他经核无需改书。

**本窗终态保留项。** 混元继续按用户授权停查。OpenAI 具名原帖、Anthropic Research、Google 日级学术流／标注稿、FAIR、Z.ai、MiniMax 技术史、ERNIE 代码查询、OpenReview 论坛及 #335 IEEE 出版先后，只按 §2 和[来源收尾](../_sources/daily-20250722/SOURCE_TERMINAL.md)各自的当时原件条件恢复，不重试访问限制。ClearVQA 的 ACL 月份和 06-05 作者仓材料、GR-3 的 07-21 目录标签都不足定同核心早稿日期；只有可定日的同核已公开正文才重开。EdgeVLA 保 2024 同核线索，仅在有具名 2025 增量时重开；FireQ/EOC 只接受本窗制品的实际版本差额。以上保留项不用于正面证据，不进入 Books，不支撑无遗漏断言。

## 6. 复核

复核者：主会话（非日报作者，首批准入、候选证据、Books 实际写后、来源与日级复核）。
结论：通过

范围：[独立日级核准](../_sources/daily-20250722/INDEPENDENT_DAY_20261123.md)合并首批与后续共 19 个家族的必要证据、实际两处书稿、来源与具名排除。四项后批是独立抽查发现并补审的结果，未调整候选的公开日，不把普通样本外推成全量。V3 仅校验结构与一致性。
