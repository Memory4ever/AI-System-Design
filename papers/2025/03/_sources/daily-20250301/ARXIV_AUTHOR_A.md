# 2025-03-01 Daily｜arXiv 作者 A

作者 A 提案，待非作者独核；不代表当日日报、Books 或复核完成。
窗口：2025-02-28（北京时间）。来源：[arXiv cs 公告回放](https://web.archive.org/web/20250228133038id_/https://arxiv.org/list/cs/new)；复用 `/tmp/asd-20250228-cs-identity.json`。回放返回 870 条：New #1–477、Cross #478–531、Replacement #532–870；本稿仅处理指定序号及 #1–174 同主题漏检。

## 首批准入校准

| 序号 | 提案 | 需要独核的判断 |
| --- | --- | --- |
| #44 [Stay Focused](https://arxiv.org/abs/2502.19559v1) | 拟收，3+2+2=7 | 静态任务的讨论轮次不必带来单调收益；原文增量是轮中偏题的测量及干预对照，不是泛称多代理会出错。正式 EACL 版较晚，勿用它的数字替代 v1。 |
| #96 [HALO](https://arxiv.org/abs/2502.19662v1) | 拟收，2+3+2=7 | 在使用特定时序路径且频率可调的硬件中，同位宽权重也可能有不同的时序成本；应核验加速数字对应实现还是建模、分布假设及所需硬件改造。后发 AAAI 版不替代 v1。 |
| #87 [OpenVLA-OFT](https://arxiv.org/abs/2502.19645v1) | 贡献拟收，日期待校准 | 仅采用 LIBERO 仿真对照：动作表示、并行生成和 chunking 分开考察。作者项目页 FAQ 标注 2025-02-22 更新，需查首次含同核正文的公开提交/发布；不能把 FAQ 自填日期当作站点已公开证明。 |
| #65 [Introduction to Sequence Modeling with Transformers](https://arxiv.org/abs/2502.19597v1) | 代表性排除 | 与主线强相关但属教学材料；是否仅复述成熟机制，未新增可检验的设计反证。 |
| #39 / #82 / #93 | 范围暂缓 | 不读全文，不经通用模型节点重新纳入。 |

收到主协调转达并读回[当日独立记录](./INDEPENDENT.md)：R 已判 #44、#87、#96 贡献过门槛，并核 #39、#141 代表样本；#20 已做日期正控。未将这些校准视为证据或 Books 通过。

## 源、日期与家族边界

- 原页标题为 Friday, 28 February 2025，且 2025-02-28 13:30:38 UTC 已被归档；与[当时 arXiv 公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)的周四批次相符，归档时刻不是实际公告时刻。未用 arXiv abs 的 Submitted 或搜索所示日期代替公开日期。下表为该原页的 New；更早同核正文/撤回另作处置。
- 冷启动按 #1–174 的标题顺序浏览至 #174，关注模型训练/表示、跨模态生成/动作、量化、防御、RAG 和 Agent 评估；含糊或可能改变设计者看完整题摘。此为主题补检，不是 174 条的全文审阅或全学科召回声明。未扫描其他日期、Catchup、混元或旧 Weekly。
- 对指定条目逐项读取完整题摘，核 arXiv 当前页的提交/版本/撤回信号，再以精确题名或工作名定点寻找同核早稿；安全条目仅记录身份和防御证据边界。下列日期指已证的本窗 arXiv 首次公告；“未找到早稿”不等于证明无遗漏。未将晚发出版、训练提前完成、项目自填更新日或尚在审稿当作较早公开。

### 不列作本窗候选的具名记录

| 序号／原件 | 处置与重开条件 |
| --- | --- |
| #37 [WPT](https://arxiv.org/abs/2502.19544v1) | 有增量：将无任务奖励、非专家的跨 embodiment 数据先用于 world model，再通过检索 rehearsal 与执行引导支持仿真 RL。存在明确早期同核线索：[共同作者同题带预印本入口的页面](https://aidanscannell.com/publications/generalist-world-model-pretraining/)标 02-19，[作者动态](https://aidanscannell.com/news/)于 02-26 记录同题 workshop 接收，[同核 workshop 稿](https://openreview.net/pdf?id=WtJnrr4BGO)有方法与 72 任务。暂不列本窗正面证据；旧页填日期与当前 PDF 不能单独定逐字稿的上线时间。若要补对应历史日，恢复可定公开日的当时作者发布或公开投稿版本；不要套主会 11 月公告给 workshop。 |
| #68 [Revisiting Word Embeddings](https://arxiv.org/abs/2502.19607) | 官方已撤回；明确表示误作独立条目、应更新 [2402.11094](https://arxiv.org/abs/2402.11094)，旧根稿 v1 为 2024 年。当前 ID 不评分、不作证据或 Books；若需审实质更新，看旧根稿对应历史事件。 |
| #91 [Robust Gymnasium](https://arxiv.org/abs/2502.19652v1) | 有增量：仿真中分别对 observation/reward/action/dynamics 定义扰动与鲁棒性试验，干净基线不能代替压力测试。[ICLR 同核正文](https://openreview.net/pdf?id=2uQBSa2X4R)与[作者 2025-01 接收记录](https://people.eecs.berkeley.edu/~shangding.gu/index.html)构成较早信号；按[主会公开评审规则](https://iclr.cc/Conferences/2025/AuthorGuide)非本窗首发的判断较强。不报精确早日；定点恢复公开提交版本及其可见日。 |
| #130 [ExpoComm](https://arxiv.org/abs/2502.19717v1) | 有增量：在合作 MARL 仿真中以稀疏小直径拓扑替代逐边学习，再用带记忆的消息和辅助目标保障传播有用性；不把它等同 LLM Agent 运行时。[ICLR 同核正文](https://openreview.net/pdf?id=CL3U0GxFRD)及[主会公开评审规则](https://iclr.cc/Conferences/2025/AuthorGuide)指向较早公开；不以当窗 arXiv 另计首次。定点恢复同题 OpenReview 原版公开日；不能用现版摄取时间填早日。 |
| #13 [ArtGS](https://arxiv.org/abs/2502.19459v1)；#84 [SITR](https://arxiv.org/abs/2502.19638v1)；#131 [MI-MAE](https://arxiv.org/abs/2502.19718v1) | 同主题漏检：ArtGS 让多状态同时约束 canonical Gaussians 和关节运动，SITR 以模拟传感器多样性学习可迁移触觉表示，MI-MAE 用信息瓶颈区分遮挡重建中相关与无关信息。见 [ArtGS ICLR 稿](https://openreview.net/pdf/3fe69922b46a4e1bd18b6ad0008d7883edeb7684.pdf)、[SITR ICLR 稿](https://openreview.net/pdf/0cc138fd564b70e7aaaab615bc8ec02de5276bb9.pdf)和 [MI-MAE ICLR 稿](https://openreview.net/pdf/b551ea68a8b9adcaf4e4ea217411d037c8aa672e.pdf)；[主会 FAQ](https://iclr.cc/Conferences/2025/FAQ)规定提交即公开，作为较早同核信号，不列本窗；无旧版时不补造精确首日。 |
| #51 [Do LLMs Know How Much They Know?](https://arxiv.org/abs/2502.19573) | 可测枚举的遗漏/过度而非只看准确率，但 arXiv 作者备注明确指向 EMNLP 2024 官方同题正文，不能当窗首发。 |
| #39 [Repurposing the scientific literature with vision-language models](https://arxiv.org/abs/2502.19546v1)；#82 [MedVLM-R1](https://arxiv.org/abs/2502.19634v1)；#93 [Med-RLVR](https://arxiv.org/abs/2502.19655v1) | 科学/医学应用暂缓，只用题摘判断范围，不读全文、不收结果。#70 PRDP、#80 Agentic Mixture-of-Workflows for Multi-Modal Chemical Search 同理，前者是可微物理求解、后者是化学检索。 |

## §3 候选与判断（作者拟稿）

本节只给可供复核的拟收项。Books 的“拟整合”指对主协调的增量建议，未写书、未认证；“作者完成”只指作者证据阅读，不是独立验收。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books 决定 |
| --- | --- | --- | --- | --- |
| #20 [Mixtraining: A Better Trade-Off Between Compute and Performance](https://arxiv.org/abs/2502.19513v1) | 2025-02-28 | 分离 SSL/SL 的中间插入混合样本/目标并共用主干前向，改变小视觉模型的阶段过渡与成本核算；2+2+2=6 | 标准完成（作者） | 仅报告：小视觉负载证据，不改 LLM 阶段结论 |
| #44 [Stay Focused: Problem Drift in Multi-Agent Debate](https://arxiv.org/abs/2502.19559v1) | 2025-02-28 | 增加辩论轮次不保证提高任务表现；用轮间质量退步和恢复定义可观察的失败，再以独立检测和反馈干预；3+2+2=7 | 深入完成（作者） | 拟整合：`AGENT-MULTI-AGENT`，见下 |
| #45 [Diffusion-based Planning with Learned Viability Filters](https://arxiv.org/abs/2502.19564v1) | 2025-02-28 | plausible trajectory 不等于给定控制器可完成；用可学习的后验可行性读出筛候选，将约束从逐步指导移到候选评估；2+2+2=6 | 标准完成（作者） | 仅报告：模拟的特定 controller 基线与约束 |
| #50 [LORENZA](https://arxiv.org/abs/2502.19571v1) | 2025-02-28 | 对原本双反传的 SAM，用零阶估计替代上升梯度并在低秩状态中更新完整权重，需比较总前向成本与优化器驻留；2+2+3=7 | 深入完成（作者） | 拟整合：`TRAIN-PRETRAINING` 的低秩更新分支 |
| #52 [Tell me why: Visual foundation models as self-explainable classifiers](https://arxiv.org/abs/2502.19577v1) | 2025-02-28 | 冻结视觉 backbone 后以原型 head 构造可解释路由，用反事实部件评估检验解释不是仅“看起来合理”；2+1+2=5 | 标准完成（作者） | 仅报告：部件可干预的视觉分类协议，非通用忠实性 |
| #61 [RAMEN](https://arxiv.org/abs/2502.19592v1) | 2025-02-28 | 允许神经地图在邻居快照过期时继续本地更新，按参数不确定性加权共识；2+2+2=6 | 标准完成（作者） | 仅报告：静态数据重放中的地图优化，非生产通信保证 |
| #72 [Self-rewarding correction for mathematical reasoning](https://arxiv.org/abs/2502.19613v1) | 2025-02-28 | 把自检/修订/停止同时纳入 SFT 轨迹和规则验收 RL，使外部奖励可从在线时移走而非从训练移走；2+2+3=7 | 深入完成（作者） | 拟整合：`AGENT-REFLECTION` 的自检/停止分责 |
| #76 [Weaker LLMs’ Opinions Also Matter](https://arxiv.org/abs/2502.19622v1) | 2025-02-28 | 较弱模型不是只供投票，强模型可训练为读取并区别使用其数学候选；2+1+2=5 | 标准完成（作者） | 仅报告：仍在推理消费辅助意见，预算未配平 |
| #87 [Fine-Tuning Vision-Language-Action Models: Optimizing Speed and Success](https://arxiv.org/abs/2502.19645v1) | 2025-02-28 | 分开验证离散自回归、并行、动作块和连续读出；控制所需的按块吞吐与查询延迟应分开；3+2+2=7 | 深入完成（作者，仅仿真） | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` 动作块时间契约；见下 |
| #96 [HALO](https://arxiv.org/abs/2502.19662v1) | 2025-02-28 | 位宽之外以目标 MAC 的建模时序约束选择码值及 DVFS 档位；2+3+2=7 | 深入完成（作者） | 拟整合：`INFER-TENSORRT-LLM` 的量化与硬件消费边界 |
| #99 [Investigating Neurons and Heads in Transformer-based LLMs for Typographical Errors](https://arxiv.org/abs/2502.19669v1) | 2025-02-28 | 干预支持局部/全局上下文的拼写恢复依赖不同深度、且涉入一般理解；不能拿单神经元标签当独立功能；2+2+2=6 | 标准完成（作者） | 仅报告：特定拼写/词识别探针 |
| #106 [The Future Outcome Reasoning and Confidence Assessment Benchmark](https://arxiv.org/abs/2502.19676v1) | 2025-02-28 | 为预测真假、时间和量值分配不同正确性与分布评分，不用正确率或信心一个数字覆盖；2+2+2=6 | 标准完成（作者） | 仅报告：评估特定题型及答案解析 |
| #109 [M-LLM Based Video Frame Selection for Efficient Video Understanding](https://arxiv.org/abs/2502.19680v1) | 2025-02-28 | 用逐帧空间信号与候选字幕的跨帧信号训练轻选择器，再为冻结视频 reader 分配有限输入帧；2+2+2=6 | 标准完成（作者） | 仅报告：固定帧预算下准确率，非服务加速保证 |
| #127 [Teaching Dense Retrieval Models to Specialize with Listwise Distillation and LLM Data Augmentation](https://arxiv.org/abs/2502.19712v1) | 2025-02-28 | 专域适配中，硬负例 InfoNCE 可能毁掉第一阶段召回；Listwise 教师分布在有用时可挽回，但教师误差成为上游瓶颈；3+2+2=7 | 深入完成（作者） | 拟整合：`AGENT-RAG` 的专域 retriever 回归 |
| #137 [Tokens for Learning, Tokens for Unlearning](https://arxiv.org/abs/2502.19726v1) | 2025-02-28 | 将训练期间不同 token 的学习与去记忆角色分开，受测语言建模效用与经验隐私可同时改善；2+2+2=6 | 受安全约束深入（作者） | 仅报告：经验防御边界，不给攻击细节或保证 |
| #143 [R1-T1](https://arxiv.org/abs/2502.19735v1) | 2025-02-28 | 分别考察模板微调与受约束的翻译 RL，评价未训语向和普通多语能力，防止只看目标语向；2+1+2=5 | 标准完成（作者） | 仅报告：静态翻译，不推广到临床/法律场景 |
| #150 [HaLoRA](https://arxiv.org/abs/2502.19747v1) | 2025-02-28 | 把固定底座与可训练增量放在不同 CIM 存储，再用理想与噪声分支联合适配；2+3+2=7 | 深入完成（作者） | 拟整合：`TRAIN-LORA` 的部署感知适配 |
| #161 [EdiText](https://arxiv.org/abs/2502.19765v1) | 2025-02-28 | 把扩散文本编辑强度拆成初始扰动与参考 latent 停止供给的时点两个旋钮，用改动幅度和属性达成共同验收；2+2+2=6 | 标准完成（作者） | 仅报告：只取静态良性情感编辑对照 |
| #168 [InPK](https://arxiv.org/abs/2502.19777v1) | 2025-02-28 | 类别描述不只拼到输入，逐层参与 prompt 状态并通过投影对齐视觉分支；2+1+2=5 | 标准完成（作者） | 仅报告：特定 CLIP 的 base-to-novel 适配 |

冷启动同窗追加（#20 已列入上表；其余按原榜序号）：

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books 决定 |
| --- | --- | --- | --- | --- |
| #10 [TransVDM](https://arxiv.org/abs/2502.19454v1) | 2025-02-28 | 在预训练 RGB 视频扩散的潜空间携带 alpha，并给前景运动独立约束，不再把透明度仅交给事后抠像；2+1+2=5 | 标准完成（作者） | 仅报告：专用 RGBA 生成 |
| #15 [On the Interpolation Effect of Score Smoothing](https://arxiv.org/abs/2502.19499v1) | 2025-02-28 | 将“能生成训练样本之外的点”拆为平滑后留在训练子空间的插值、与离开子空间的泛化；2+1+3=6 | 标准完成（作者） | 仅报告：可解子空间模型的机制证据 |
| #38 [Winning Big with Small Models](https://arxiv.org/abs/2502.19545v1) | 2025-02-28 | 对有检索材料的静态 QA，自训练不必因 teacher 较弱而恶化事实性；2+1+2=5 | 标准完成（作者） | 仅报告：一个手册的问答风险和反馈质量 |
| #43 [Distill Not Only Data but Also Rewards](https://arxiv.org/abs/2502.19557v1) | 2025-02-28 | 蒸馏除了复制 teacher 解答，还能用 teacher/student 样本的结构训练 reward 再迭代；2+2+2=6 | 标准完成（作者） | 仅报告：有可核对目标答案任务 |
| #46 [Atlas](https://arxiv.org/abs/2502.19567v1) | 2025-02-28 | 在训练及模型转换时生成可验证 provenance，和事后补签拆开；2+2+2=6 | 受安全约束深入（作者） | 仅报告：防御原型与可信边界，不给安全认证 |
| #58 [NeoBERT](https://arxiv.org/abs/2502.19587v1) | 2025-02-28 | 在统一 encoder 适配协议拆解预训练数据、序列 packing、tokenizer 与深宽比，decoder 默认选项并非可无损迁移；2+2+2=6 | 标准完成（作者） | 仅报告：实验系谱，有路径依赖 |
| #69 [Program Synthesis Dialog Agents for Interactive Decision-Making](https://arxiv.org/abs/2502.19610v1) | 2025-02-28 | 不把缺失用户状态直接猜成结论；生成程序读结构化断点，用未知字段选择询问并追踪完成；2+2+2=6 | 标准完成（作者） | 仅报告：离线模拟，不作行政或医疗资格判断 |
| #94 [Variation Matters](https://arxiv.org/abs/2502.19657v1) | 2025-02-28 | 把 NAS 无训练 proxy 的 seed/batch 方差由取均值的噪声变成参与搜索的随机排序信号；2+1+2=5 | 标准完成（作者） | 仅报告：离线经典搜索空间 |
| #108 [Old Experience Helps](https://arxiv.org/abs/2502.19679v1) | 2025-02-28 | 正确的 LLM 标签也可能随等义位置扰动改变，建议准确率与同例稳定性分验；2+2+2=6 | 标准完成（作者） | 仅报告：只取静态标注评估设计，不取科学应用 |
| #110 [GRACE](https://arxiv.org/abs/2502.19684v1) | 2025-02-28 | 随线索逐步到达测作答、置信和停止时机，并以同协议人类作参照；2+2+2=6 | 标准完成（作者） | 仅报告：Quiz Bowl 计分与参赛者约束 |
| #144 [XCOMPS](https://arxiv.org/abs/2502.19737v1) | 2025-02-28 | 按同概念/近邻干扰同时比较显式回答、概率与内部 probe，三种“知道”并不等价；2+1+2=5 | 标准完成（作者） | 仅报告：多语题译与代理测量 |
| #151 [Beneath the Surface](https://arxiv.org/abs/2502.19749v1) | 2025-02-28 | 显式公平评估不能覆盖隐含语义偏见，用静态 HBB 与公开基准并行测；2+1+2=5 | 标准完成（作者，仅防御评价） | 仅报告：测试协议，不给普遍公平保证 |
| #159 [Learning with Exact Invariances in Polynomial Time](https://arxiv.org/abs/2502.19758v1) | 2025-02-28 | 在可访问精确对称几何的 kernel 回归中将不变性要求改写为谱约束，不必把近似数据增强当唯一选择；2+1+3=6 | 标准完成（作者） | 仅报告：oracle 设定，非神经网通用算法 |
| #160 [Does Your Voice Assistant Remember?](https://arxiv.org/abs/2502.19759v1) | 2025-02-28 | 同内容跨 speech/text 评记忆；外部检索成功不保证语音 reader 会利用；2+2+2=6 | 标准完成（作者） | 仅报告：静态语音上下文测试 |
| #166 [The erasure of intensive livestock farming in text-to-image generative AI](https://arxiv.org/abs/2502.19771v1) | 2025-02-28 | 服务可能先改写请求，静态图像偏差因此不能只归给底层生成模型；2+1+2=5 | 标准完成（作者，仅静态防御评价） | 仅报告：单服务的中间层审计 |
| #169 [Do Retrieval-Augmented Language Models Adapt to Varying User Needs?](https://arxiv.org/abs/2502.19779v1) | 2025-02-28 | 让 context-only、context-first、memory-first 各有评价目标并与冲突、无关、匹配证据交叉；2+2+2=6 | 标准完成（作者） | 已有覆盖：`AGENT-RAG`，见下 |
| #174 [In-Context Learning with Hypothesis-Class Guidance](https://arxiv.org/abs/2502.19787v1) | 2025-02-28 | 合成 ICL 先给假设类定义，显式指令与例子从同一输入中分开控制；2+2+2=6 | 标准完成（作者） | 仅报告：离散合成任务非自然指令推理 |

## §4 必要证据与 Books 差额（作者拟稿）

下列数字均为作者报告的特定对照，未复现、未验实现。未同时披露的服务参数不由作者稿推填；静态准确率或模拟成绩不支持部署结论。

### #20 [MixTraining v1](https://arxiv.org/html/2502.19513v1#S2)

§2.2、Alg. 1、式 (2)–(3)：在独立 SSL 和 SL 阶段之间，把两种样本混合并用同一主干读出做重建与分类，不只是轮流运行两个全流程。§3.1–3.3、图 1、表 1–5：ViT-Tiny/深度 2 MAE decoder，SSL+SL 与 SL-only 对照，固定机器、四种 seed，主实验原两阶段各 100 epoch、混合比例和损失权重均为 0.5。作者在全量 TinyImageNet 报相对 SSL+SL +8.81 个百分点、1.29× 总训练时间改善；多任务只在 4/5 数据比例中提高平均准确率，混合比越大也不一定更准。两种头、样本混合和梯度都计费，非等总 FLOPs 的因果隔离，额外算力/规模外延无证。TMLR 同题稿见[官方期刊 2025-09-21 公开摘要](https://groups.google.com/g/tmlr-announce-weekly/c/SHIxLIuLARM)，不是更早来源；当窗日期复用 R 的 DataCite 正控。仅报告，`TRAIN-PRETRAINING` 不据此改 LLM 的阶段边界。

### #44 [Stay Focused v1](https://arxiv.org/html/2502.19559v1#S3)

§3 式 (1)–(3) 先定义相邻轮任务分数差，再分辨一度退步与终局恢复；不是语义偏题的无阈值客观标注。§4–5 表 1/3、图 4：三角色、十个静态任务、三次实验重复，不同任务使用不同指标；ETPC 88.6% 的样本在讨论中出现漂移，其中 19.8% 恢复。8 位专家查看漂移轮及上轮的片段，170 个病例中停滞 60、低质量反馈 45、不清楚 43；非互斥，且停滞不必直接致错。MMLU-Pro 的 judge 对 oracle 标签的 precision/recall/specificity 为 0.11/0.50/0.92；恢复对照共 373 条，未恢复从 36 降至 25（30.6% 相对降幅，非正确率 +31 pp）。口径受少量措辞变化、局部上下文、假触发和额外 70B judge 前向约束。长对话、不同模型/任务/角色重验；EACL 后发同族的数字不倒填。

拟整合至 [`AGENT-MULTI-AGENT` 先测 Coordination Tax](../../../../../books/part-07-agent/82-multi-agent.md#扩展-agent-数量之前先测量-coordination-tax)：既有论述比较协调净收益；新增以 round-indexed 任务指标独立记录首退、恢复、终值，在线代理不得作 gold；预算不足时保单代理或独立选择器。保留更多轮本有机会引入新信息的条件，不把 v1 的任务漂移率通用化。

### #45 [Learned Viability Filters v1](https://arxiv.org/html/2502.19564v1#S4)

§4–6：扩散只从成功窗提案，filter 在模拟 rollout 的失败信号上估计指定低层 controller 是否还能持续完成计划；离线和在线 filter 的候选分布不同。§7.2–7.3 表 1–3：障碍半径 1.0 m，20 episode × 5 trials，blind 0.11、导引 0.64、在线 filter 0.99 平均成功率；单样本导引 0.387 s，filter 候选 100/200/400 对应 0.105/0.111/0.123 s，是作者批处理协议而非逐样本等预算。离线障碍集难采、无显式探索、结果绑定同一训练环境和低层控制器；学得的阈值及多个 filter 的组合均不是硬约束证明。仅报告，定位 `MULTIMODAL-EMBODIED-VLA` 的提案与控制接口，不取实机或安全保证。

### #50 [LORENZA v1](https://arxiv.org/html/2502.19571v1#S3)

§3.1/3.3 Alg. 1/3：用随机方向的损失差分估计 SAM 的上升方向，扰动点算一次梯度，仍有额外前向；用随机 range finder/低秩投影保持 Adam 状态小，并逐层回写到完整权重，不是 LoRA 冻结基座或无需训练状态。Theorem 3.1 与 App. A 的收敛对象是平滑非凸目标、适当小或衰减扰动等假设下的驻点量，不证明泛化或任意 rank；低秩误差与方向估计方差仍在。§4 表 2–5：H200 上 C4 的 LLaMA 族，Table 3 的 350M 档 PPL 为 LORENZA 18.87、GaLore 18.95、Full-Rank 18.80；LORENZA/GaLore 的表中状态/内存口径为 1.24G/1.22G；1B 后续任务并非该对照；7B 是 120K 步、rank 256 和 8-bit 优化器另设；RoBERTa/GLUE 个别指标并非均增。PPL/内存代理不是吞吐或整机峰值，计入扰动前向、投影刷新、额外通信与分布外回归。拟整合至 [`TRAIN-PRETRAINING` 低秩预训练验收](../../../../../books/part-04-training-system/28-pretraining.md#low-rank-pretraining-不能只用-perplexity-验收)：新增替换上升梯度的计算账单，不替代 GaLore/Adam 对照，也不归入 LoRA 写回 adapter 的机制。

### #52 [ProtoFM v1](https://arxiv.org/html/2502.19577v1#S3)

§3–4、表 1–2 及 §4.3：冻结视觉特征器（DINOv2 ViT-B/14 或 OpenCLIP ViT-L）训练轻原型 head，预测分解为部件贡献；FunnyBirds 用可操控部件检查正确性、完整性、对比性，而不是以示例热图检查。作者报平均 explainability mX=0.92，且有人看起来可解释的 PIP-Net 在 target sensitivity 上为零；这不是与人类一致率或自然图像因果忠实率。原型/距离表征与生成部件标签限制可解释性，分类精度也不是每套对照全胜；排除该论文的领域医疗切片。TMLR 公开正文 [YyA51ekcQo](https://openreview.net/pdf?id=YyA51ekcQo) 标 2025-09，未发现可确定更早的同核公开稿；匿名稿的上传时间不是公共可见证据。仅报告。

### #61 [RAMEN v1](https://arxiv.org/html/2502.19592v1#S4)

§IV-A/B 式 (10)–(14)：网络中断不等于停止优化；本地保留最近邻居快照，快照越旧影响越低，梯度历史给参数级近似不确定性，再由加权 C-ADMM 求局部共识。§V-A、图 3–6 以固定采集 RGB-D 数据重放比较 DiNNO，在原文 ScanNet scene0000、50% 通信成功示例中 RAMEN 重建较完整；证据不是任意网络连通性下的共识证明，过期权重不能凭空补齐尚未看到的区域，也有额外记录与同步开销。不消费 §V-B 实机结果或 RSS 后版；仅报告，机制归 `MULTIMODAL-WORLD-MODELS` 的共享表征边界，不引申 LLM Agent 状态已提交。

### #72 [Self-rewarding correction v1](https://arxiv.org/html/2502.19613v1#S3)

§3 表 2/3、§4 表 4 和图 1、§5：先用顺序拒绝采样把解答、自评、修订与结束串成最多两轮的训练轨迹，每道基础题最多留一路；再用已知答案规则给 PPO/多轮 DPO 提供反馈，不等于真正无 verifier 训练。Qwen2.5-Math-7B-base 与 Llama-3-8B-it 等数学静态测试中，未训练的自发修订会损害最终正确率；规则 RL 后的终值提升主要来自首轮更强，修错率并非同步增加；需分验正确→错误和错误→正确，表 4 又排除了无自评格式的少数样本。额外 tokens 仍付费，§5 中 Llama-3 的采样数因任务变化（MATH 1.65、GSM8K 1.25/轨迹），不可宣称一致低延迟或取代独立审计。

拟整合至 [`AGENT-REFLECTION`](../../../../../books/part-07-agent/80-reflection.md)：保留既有独立反馈优先的边界；新增离线有答案 oracle 训练、在线单生成器自评/停机的可选分支，并保存首轮质量、净修订与成本三个独立指标。论文不足以让自评授权高风险执行。

### #76 [Mixture of Opinions v1](https://arxiv.org/html/2502.19622v1#S2)

§2–3 表 1–2、§4/限制：标注数学训练样本附辅助模型的答案和推理，主模型学会消费意见而非只学一条标准输出；Phi-3-medium-4k、Llama-3.1-8B 在 GSM8K、AQuA-RAT、MATH 与 SFT、few-shot、MoA 比较。Ablation 去全部意见会掉分，移除最弱 Mistral 的三列读数均小幅下降、幅度不等，不能据此推断所有任务都受益；answer-only 对照显示解释文本有时有益但同时增加 context。推理仍调用模型生成意见，训练和在线预算都不是纯单模型 SFT 的等量替换。仅报告，不泛化到无辅助模型推理、其他任务或“模型越弱越有用”。

### #87 [OpenVLA-OFT v1](https://arxiv.org/html/2502.19645v1#S4)

**首公开复核资料。** 原榜 New；[DataCite 原件](https://api.datacite.org/dois/10.48550/arxiv.2502.19645) 的 v1 提交 02-27 00:30:29 UTC、registered 02-28 02:57:32 UTC，均不是公告实刻；公告下界 02-28 01:00 UTC 与登记上界同属 BJT 02-28。[作者站初始提交](https://github.com/openvla-oft/openvla-oft.github.io/commit/73f407226290475a8c9d6ea03e51ed2e9b1e3d0e)的 committer 为 02-27 11:37:53 −08:00 = 02-28 03:37:53 BJT（author 时间仅是写作元数据），[确切初版 HTML](https://raw.githubusercontent.com/openvla-oft/openvla-oft.github.io/73f407226290475a8c9d6ea03e51ed2e9b1e3d0e/index.html)含同核机制/97.1%/26×，但纸链接仍指向旧 [OpenVLA](https://arxiv.org/abs/2406.09246)，随后[补换论文链接](https://github.com/openvla-oft/openvla-oft.github.io/commit/70317f3e8f0dc0e30cc92a5fb18f4867b4e9547d)。站点仓库创建日及 FAQ 自填 02-22、[HF 权重](https://huggingface.co/api/models/moojink/openvla-7b-oft-finetuned-libero-spatial) createdAt 02-25 22:02:06 UTC 均不证明同核正文当时公开；Git 提交也不是 Pages 上线时间。作者暂采用已证的本窗 arXiv 日期；只有取得含同核正文且可定时的前窗公开快照才重开，不能根据旧基模型链接回溯 OFT。

**必要正文。** §IV-B、§V-A–E 表 I/II、App. A 仅取 LIBERO 四套仿真：用并行解码输出动作槽，借 K=8 多步 amortize 查询，连续 L1 与更贵的 50-step diffusion 解码另做对照。原 OpenVLA fine-tuned 平均 76.5%，连续 L1+PD/AC 97.1%；并行本身在 §V-C 将七次串行 decoder 换一次、约 4×，加块后单查询延迟比并行不分块增加约 17%，但每查询生成更多动作，动作吞吐相对原 baseline 约 26×。速度为 100 次单 A100 查询、224×224 单相机、固定示例命令、7 维动作；训练 LoRA 各 suite、8 A100/H100、100K 量级、不同目标实际训练预算不同，按 checkpoint 取优。模拟执行整块才重新规划，不能把动作吞吐当传感到控制延迟、生产 SLO 或物理安全，无 ALOHA 证据采用。

[`MULTIMODAL-EMBODIED-VLA` Action chunk](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#action-chunk)已区分预测/执行长度、旧观测窗口以及并行与重观察边界；连续 head 与并行执行的机制也已明确。故拟已有覆盖，只用 OFT 补日报中的先行仿真实证，不重复落书；若主协调认为需要补历史出处，锚在该段并只引表 I–II 的限定。

### #96 [HALO v1](https://arxiv.org/html/2502.19662v1#S3)

§II–III、图 2、表 I：先区分少量异常及敏感权重，再让低敏组选择具特定组合电路延迟的有限码值，按布局/硬件映射相应 DVFS 档。贡献是码值、tile 和电路时钟域共同约束，而不是所有 INT4 运算的数据相关耗时。§IV.A–E、表 II/图 7–12：LLAMA2/OPT 在 C4/WikiText2 以 PPL 对 RTN、SmoothQuant、FP16/WxA8；22nm SystemVerilog 综合带寄生和自建 systolic 模拟，GPU 为基于 2080 Ti 的 AccelSim 加能耗模型。Systolic 的低位宽对照能耗可比其方案更低，GPU 模拟 W8A8 是最低归一化能耗；不能把摘要的 270%/51% 写成实卡、TPU 部署或通用同质量结论。校准、例外值、tile 粒度与切频、布局及所有内存层计费；未得可用批量/并发/SLO，不补造。

拟整合至 [`INFER-TENSORRT-LLM` 量化为什么不自动带来加速](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速)：现文已有位宽、布局、kernel 消费及整体测速；增量仅是在时序可建模且域可切频的硬件上，同位宽下码值集合也进入成本函数。后发 AAAI 版本只作家族确认，不代替 v1。

### #99 [Investigating Neurons and Heads for Typographical Errors v1](https://arxiv.org/html/2502.19669v1#S4)

§3–6 表 1/3、图 5：合成拼写扰动输入，按 clean/typo 激活差和注意力分布标记候选部件，在词识别及上下文设置做消融并对比随机部件。作者在 Llama/Gemma/Qwen 家族观察到命中部件消融比随机更损 typo 切片，也可能损 clean/一般语义任务；附录表 6 部分随机与定点注意力头干预都使准确率近崩，不能说选定部件总比随机更关键。消融显示在这份任务/选择器下的依赖，不证明独占充分性、唯一功能或自然 typo/多语言均成立。版本同题正式 EMNLP 2025 晚于窗。仅报告，`WORLDVIEW-REPRESENTATION` 不固化神经元身份。

### #106 [FOReCAst v1](https://arxiv.org/html/2502.19676v1#S3)

§2–5 表 2/4/7/8：带结算结果的真实问题分为布尔、时间、数值，分别评真假与 Brier、点预测误差及分布 CRPS；§5 的基线使用 1-shot 和从 logits 派生的信心，聚合表另比较最高信心与其他策略。最高信心不天然等于更校准，三种类型的误差/评测人口不同，不能用一个混合百分数替代；模型可能已见后来结算，问题筛选、知识截止、输出解析和时间截断都需另控。Cambridge 归档的正式题名带 Introducing，属同族晚版本。仅报告，owner `PLATFORM-EVALUATION-SYSTEM`。

### #109 [M-LLM Based Video Frame Selection v1](https://arxiv.org/html/2502.19680v1#S3)

§3 方法与 §4 表 1–3/长视频实验：空间伪标签看单帧，时间伪标签让更大 LLM 比较候选的有序字幕；训练轻选择器，冻结 PLLaVA、LLaVA-NeXT-Video、Idefics、Qwen2-VL 等 reader；同 reader 的输入帧数相同，和 uniform 比较 ActivityNet-QA（GPT-3.5 judge）及 NExT-QA/EgoSchema（选择准确率），不把两种指标混合。候选初筛若漏帧、字幕丢掉顺序或视觉细节，选择器无法修复；视频解码、候选编码和选帧推理不能从 reader frame count 抹掉，标签生产另计，无实测服务 SLO。CVPR 作者版晚于窗；仅报告，owner `MULTIMODAL-REPRESENTATION`。

### #127 [Listwise Distillation v1](https://arxiv.org/html/2502.19712v1#S3)

§3 表 1：RankT5-3B 先在 BGE 的 top-100 上确认对具体域有增量；这也限定教师能看见的 relevant 文档。§3–4 表 2/3：同基础 BGE/GTE/Arctic 等，比较 InfoNCE、listwise 与组合；如表 3 BGE 的 FiQA nDCG@10 40.6→39.5（contrastive）或 44.8（listwise），Recall@100 74.2→70.7 或 75.9。对未监督 E5，contrastive 并非同方向；GTE、FiQA、部分弱教师域有反退，不能把平均结果写成所有任务提升。§4 表 4/5 的合成 query 人口/类型控制（56K 子集与人工近似配平）比全合成组更适合作归因；少数任务真人 query 仍有优势。排序教师不等 relevance 真值；重建索引、成对/列表标注和回归成本不能归零，也不证明最终答案更准。

拟整合至 [`AGENT-RAG` 效用监督后的首阶段召回](../../../../../books/part-07-agent/76-rag.md#效用监督落到-retriever-以后第一阶段召回仍要独立检查)：现段是 reader-based utility 到 ANN；新增的是“专域继续训练可能反退”的受限实证、教师先过目标域重排正控、弱教师或 baseline 已域适配时回退。不要把文本 relevance 与 reader utility 合成一个标签。

### #137 [Tokens for Learning, Tokens for Unlearning v1](https://arxiv.org/html/2502.19726v1#S4)

只保留防御边界。§4–5 表 1、图 6：训练目标区分学习与降低记忆，比较常规微调、Goldfish 与 DP-SGD 的 held-out PPL 和经验隐私指标；新闻等静态语料及所测模型家族中二者部分同向改善。难度不同的语料、模型、参考训练和隐私效用曲线不可混汇成“10% 隐私和性能保证”。这是经验信号，不给形式 DP、可核删除或面对新威胁仍有效的保证；另计参考模型及训练额外开销。ACL Findings 后版不是首发。仅报告，不记攻击方法、复现参数或可操作步骤。

### #143 [R1-T1 v1](https://arxiv.org/html/2502.19735v1#S3)

§3–4 表 1–3 与多语能力对照：人工归纳六类翻译推理，目标用规则/质量反馈加 KL 约束，Qwen2.5-7B 的静态 FLORES-101 比较 base、Instruct、R1 distill 及多语衍生；分已训/未训语言，报告方向性效果，不给每个方向都优。§4 的重合检查不等消除语料污染，自动翻译评价和普通多语 QA 不能代专家意义保持，也没有等长生成/等在线成本的归因。仅报告，候选贡献在训练-验收设计，不取领域法律、医疗应用或由此证明系统不遗忘。

### #150 [HaLoRA v1](https://arxiv.org/html/2502.19747v1#S3)

§III-B/C 图 2、式 (10) 及随后训练损失：RRAM CIM 放固定底座，SRAM CIM 放可更新 adapter 和适合的动态算子；模拟块内参数噪声，并以理想读出及带噪读出对齐来适配 adapter，推导忽略小学习率下的二阶更新项，不能作为设备免测保证。§IV 表 II、图 3：LLaMA 3.2 1B/3B、六项常识题、块状 Gaussian 注噪与 vanilla LoRA；原 LoRA 在 0.02 下较其干净成绩下降 21.7/15.8 分，受测最优改善不是每个噪声水平的保底，正则过强或训练/测试噪声失配也可反退。作者做的是噪声模拟，不是混合芯片实测，不能据此报能效、吞吐或漂移寿命。

拟整合至 [`TRAIN-LORA`](../../../../../books/part-04-training-system/30-lora.md)：保留常规可合并 LoRA；新增 fixed/noisy backbone 与 writable/clean adapter 不宜先合并再部署的条件分支，独立版本化设备噪声、映射和 clean/noisy 回归。代价为额外训练路径与不同内存域接口；非指定 CIM 不改变通用布置。

### #161 [EdiText v1](https://arxiv.org/html/2502.19765v1#S3)

§3、§4、§5 表 3/限制：对已训练可属性条件生成的连续 embedding diffusion，SDEdit 式控制影响可动范围，自条件参考的保持程度控制较细编辑；单独或串用两者。只核 Enron 良性语气/情感切片，和 ParaGuide 及 Qwen2.5-0.5B-Instruct 对照，Hamming 与属性分类分开；调参引起的范围变宽不等于语义保真，文本原意、分类器误差、长度与迭代成本都需另验。不采其他敏感方向或无验证 backbone 普适；正式 ACL 版较晚。仅报告，`MULTIMODAL-GENERATIVE-PARADIGMS` 的扩散文本控制实例。

### #168 [InPK v1](https://arxiv.org/html/2502.19777v1#S3)

§3.2 在 CLIP 的文本 prompt 用 LLM 生成类属性，初始化并在多层反复融入属性，引入 text-to-vision projection；L1 正则保留类名语义参考，不把共享属性当无冲突标签。§4 表 1–4 对 CoOp/CoCoOp/TCP，11 个数据集，分 base/novel 与调和均值；4-shot few-shot 和 ImageNet 16-shot → 10 目标域是不同协议，平均最佳不等每数据集最佳。描述生成、额外可训练投影与推理 prompt 成本，不能把提升全归初始化或外推全 VLM/开放生成。仅报告，owner `MULTIMODAL-REPRESENTATION`。

### #10 [TransVDM v1](https://arxiv.org/html/2502.19454v1#S3)

§III、图 1：TVAE 在视频 latent 中携带透明度，AMCM 约束前景运动；先拟合表示再训练视频生成路径，区别于已有静态 [LayerDiffuse](https://arxiv.org/abs/2402.17113) 和事后 matting。§IV 表 I：作者用 100 个自建测试视频文本对比较有/无 AMCM，FVD 改善而 LPIPS 接近；计算前转换为 RGB，不直接验证 alpha 时序保真，也不证明替代所有背景/运动条件。额外 alpha 数据、编码、模块训练和推理仍计费。仅报告，多模态生成案例而非通用 RGBA 评价。

### #15 [On the Interpolation Effect of Score Smoothing v1](https://arxiv.org/html/2502.19499v1#S3)

§3–5、App. C/F：先在一维两个点 ±1（再扩到线段等距点）比较经验 score 与构造的平滑 score，说明分布从回到样本扩到样本之间；§5 嵌入高维时，正交坐标的线性 score 在对称平滑下保持，不能由插值宣布离开子空间。§6 图 4–5 对手工 score 和正则化 NN，图 5 为二维四点；正则化相似不是深网泛化机制的充分识别。仅报告，`MULTIMODAL-GENERATIVE-PARADIGMS`；不把 v2+ 题名与新增论证倒填。

### #38 [Winning Big with Small Models v1](https://arxiv.org/html/2502.19545v1#S3)

§3 表 1/2、§4–5：以同一份 Samsung TV 手册的两百余段控制覆盖，让 Llama-3-8B 训练于自产或 GPT-4o 生成 QA，另对照清理后的人工问题，人工与 FactScore 分开。对这份资料的事实性，自训练接近蒸馏；没有无条件胜过强 teacher，曝光偏差解释是事后分析，检索质量、生成数据质量、清理成本混杂。检索空或题不可答时单列拒答，不能用退避把 hallucination 比例变成回答可靠性。MERL [TR2025-114](https://www.merl.com/publications/docs/TR2025-114.pdf) 为晚发同族。仅报告，静态 QA，不消费客服部署结论。

### #43 [Distill Not Only Data but Also Rewards v1](https://arxiv.org/html/2502.19557v1#S3)

§3 图 2/式 (7)、§4 表 2：由 teacher 的解答做学生 SFT warm-up，再从不同 teacher/student 输出的结构学习伪 reward 并用 RL 继续；可提取的参考答案用于限制错误解答的奖励，不是无监督通用评分器。Llama3-70B/8B teacher 与不同容量 student，在 GSM8K/GSM-Plus/MMLU-Pro 对比 ICL、SFT、teacher 与作者训练；超 teacher 只在部分 teacher/student/任务成立。额外样本、reward classifier 和 RL 算费，与纯 SFT 不等训练量，格式/答案提取错也可误判。仅报告，`TRAIN-RLHF` 的奖励来源不由该结果普适改写。

### #46 [Atlas v1](https://arxiv.org/html/2502.19567v1#S4)

仅取防御边界。§III–V 图 1–2：在数据/模型转换入口绑定 artifact、转换和环境的签名元数据，可信执行与透明日志支持后续 verifier，对已有未变化分量才复用验证。§VI BERT 和 Intel Xeon 上 BGE reranker 是原型 case study；作者初测训练开销低于 8%、缓存等优化相对未优化版验证延迟最多约减半，完整硬件/样本规模/重复性能基准未披露。日志存储、签名、验证和可信环境维护仍计费。完整性只证记录与已覆盖转换的绑定，不等训练授权、数据内容正确或供应链攻击不可行。后发 [SYSTEX 稿](https://masomel.github.io/static/pubs/systex25-atlas.pdf)不替 v1。仅报告，owner `PLATFORM-SECURITY`；不从该原型导出安全配置或攻击复现。

### #58 [NeoBERT v1](https://arxiv.org/html/2502.19587v1#S4)

§3–5 表 1–4、图 1：250M 双向 encoder 在短窗后续长至 4096；从 BERT 式基线逐次改变数据、RoPE、tokenizer、packing、深宽比，控制 seed 和 dataloader 状态；图 1 中数据规模/多样性收益大，Llama 2 tokenizer 和 packing 反退，不能把每项都说成提升。MTEB 在统一适配协议比较 ModernBERT 等，但模型预训练量未配平，逐步消融也非完整 factorial，不能给 universally optimal depth/width 或线上吞吐。[作者 HF 产物元数据](https://huggingface.co/api/models/chandar-lab/NeoBERT) createdAt 02-28 03:54:11 UTC，与原榜同 BJT；模型记录不另计论文、也不视此前有正文。仅报告，owner `TRAIN-PRETRAINING`。

### #69 [ProADA v1](https://arxiv.org/html/2502.19610v1#S4)

§3–5 表 1、图 4及 §10：将静态条款编码为程序，用缺失字段寻找下一问题，明确 readiness 和最终判定，BeNYfits 合成对话与已知 ground truth，以直接/ReAct、同 dialog LLM 对照。GPT-4o 行的 35.7→55.6 是作者汇总列 F1，turn-weighted F1 是另列，不能互换；代码生成模块仍用 GPT-4o，因此端到端预算并不相同。程序/规则不正确、问题语义映射错或用户值缺失都会失败，程序可运行不等资格真实或合规。后发 [IJCNLP](https://aclanthology.org/2025.ijcnlp-long.176/) 同族，静态模拟数据不外推到公共服务上线；仅报告，owner `AGENT-PLANNING`。

### #94 [Variation Matters v1](https://arxiv.org/html/2502.19657v1#S5)

§3–5 表 1：零样本 proxy 在不同初始化/数据批得到一组随机分数，用样本诱导的随机排序替代只比均值，再在 NAS-Bench-101/201、TransNAS 等空间检验子网选择后真实性能。受测搜索空间里变化不一，同一数据/代理的收益很小或有不显著项；样本重复、rank 对依赖的校准及搜索预算不能免掉。没有 LLM 架构搜索、壁钟或训练经济性证据。仅报告，保留均值/固定预算基线。

### #108 [Old Experience Helps v1](https://arxiv.org/html/2502.19679v1#S3)

§3–4 图 3–6：在固定文本与原标签上分别改选项次序、选项位置、反向表述，比较预测翻转与基于分布差异的 R-score。Llama-3.1 8B/70B/405B 与 816 条文档标注的静态协议显示规模越大不必在各扰动都稳定，罕见类里即使原预测正确也有低一致性。测试改变的措辞可能影响意义，正确性金标、类别失衡和抽样方差仍需测；多次打分不是免费，稳定高分也非真实置信度。仅报告可迁移的标注验收，不采用科学领域应用、主题分类结论。

### #110 [GRACE v1](https://arxiv.org/html/2502.19684v1#S3)

§3–5 图 1/3 与 CalScore：题作者按从难到易排列指向同一答案的线索，人类和模型在现场比赛中决定何时抢答，1,749 个作答相关数据点不是独立模型数量。计分同时看时机、对错、信心及参照群体；受测模型更准确却可能先自信错，简单总准确率掩盖错误停止。参赛者、题库、阈值与抢答代价限定了校准结论；与概率 calibration、开放 QA 或其他风险等级不能直接合并，采集专家题和人类参照也计费。后发 ACL 版不替代 v1；仅报告，owner `PLATFORM-EVALUATION-SYSTEM`。

### #144 [XCOMPS v1](https://arxiv.org/html/2502.19737v1)

方法/结果：从既有 COMPS 的概念最小对扩到 17 语，用人工与 LLM 协作翻译保持概念组，分 obvious、语义近邻干扰；同类任务用显式判断、选项概率、层间 probe 比较 base/Instruct/蒸馏。近邻干扰与低资源语下的行为不只随模型总体分变化；探针差异不是内部因果或证明语言形态独自造成变差。译质、原语料重叠、标签及训练各语不同均是代价/混杂。SIGTYP 正式版晚于窗；仅报告，owner `PLATFORM-EVALUATION-SYSTEM`。

### #151 [Beneath the Surface v1](https://arxiv.org/html/2502.19749v1#S3)

只取防御评估。§3–5 图 2、表 1：HBB 用静态隐含语义配对，另对照 BBQ/CrowS-Pairs/StereoSet 受测 LLM；显式任务得分不同不能消除隐式切片差异，分数尺度/中性点也不同，半生成协议不能与静态选项直接横比。样本生成器、类别人口及标注偏差都会影响差异；不复述题例或刻板关联，不通过任一种题得出模型对群体安全。仅报告，owner `PLATFORM-EVALUATION-SYSTEM`。

### #159 [Learning with Exact Invariances v1](https://arxiv.org/html/2502.19758v1#S4)

§3–5 Theorem 1、Alg. 1 及 App. C.3：紧致无边界平滑 Riemann 流形、采样和几何 oracle 条件下，将群不变函数学习还原到谱约束的凸问题；相对单纯 KRR，结论是精确不变且维持相应 excess risk 阶，而不是所有模型都获得更快收敛。成本对 oracle、维数、样本与约束参数敏感，精确群结构不可访问或现实对称近似时，数据增强、模型结构和实证正控仍合理。不消费神经网络部署外推；仅报告，owner `WORLDVIEW-WHY-MODELS-LEARN`。

### #160 [ContextDialog v1](https://arxiv.org/html/2502.19759v1#S3)

§3–4 表 1–5、图 2：为同源多轮文本生成并核 TTS，再做回忆用户话和历史模型话的 QA，分 speech/text、频繁与少见条件；报告自动评分、转录差异与检索表现。受测开源语音模型普遍难于纯文本回忆，加入更多检索轮也可持平/变差；ASR/识别错误、reader 指令适配、合成语音及来源读出都混杂，不能将结果归于单一语音编码。仅报告，`AGENT-CONTEXT` 的静态音频证据，非个人长期记忆服务保证。

### #166 [The erasure of intensive livestock farming v1](https://arxiv.org/html/2502.19771v1#S2)

§2 图 1–2、§3.4、§5.3–5：固定图像服务，按主题、地域与原请求具体度构造 48 个静态条件，每条件独立采 100 张 1024×1024 标准画质图。作者按改写状态和输出场景记录分布变化，表明原请求和生成器间的 rewrite 不能从偏差审计中省掉。改写分组来自不同请求表达，并非可随机拆装的同一内部模块，二元图像标签不覆盖逼真度，历史 API 也不是今天的服务保证。不采领域研究或控制绕过，不复述影响改写的可操作提示；仅报告，owner `PLATFORM-EVALUATION-SYSTEM`。

### #169 [Do RALMs Adapt to Varying User Needs? v1](https://arxiv.org/html/2502.19779v1#S3)

§3–5 表 1–2、图 4：以 context-exclusive、context-first、memory-first 为用户采用合同，分别交叉 matching/conflict/irrelevant，比较 HotpotQA、DisentQA 和较难合成 URAQ。Qwen2.5 加上下文与 Llama-3.1 的变化方向不同；只用检索会改善差 evidence 切片的下界，在理想 evidence 及强参数知识的部分格却降低峰值。拒答在短样本错误中占大比重，不能当所有任务全对；候选生成和 token 预算/内部知识识别无法保证完全无混杂。仅取静态对照。[现有 `AGENT-RAG` 参数先验与 Context 服从](../../../../../books/part-07-agent/76-rag.md#参数先验与-context-服从是可控取舍不是真值裁决)已承载参数记忆与外部证据分责、冲突取舍和拒答，因此拟已有覆盖，不让偏好标签自动变真值。

### #174 [ICL with Hypothesis-Class Guidance v1](https://arxiv.org/html/2502.19787v1#S3)

§3–4、图 4–5/14：在有限假设的合成二分类输入给出 literal class prefix，再比较有无指令；分别保留“类组合未见但元素可见”和“元素全未见”，以及训练与测试类大小改变。四个随机 seed 的受限 transformer 在 ID 类近 1.0、OOD 假设约 0.8–0.9，分布外确有降幅；这不是自然语言语义迁移，prefix 直接给候选空间也增加 token 和结构先验。TMLR 匿名稿无窗前公开证据；v2 写于 02-28 16:20 UTC（BJT 已 03-01，非 v1 公告），不并入本窗。仅报告，owner `AGENT-PROMPT`。

## 冷启动筛选余项与安全边界

以下为 #1–174 内另外出现的具名线索和代表排除，不将范围外标题升级为额外全文队列。ID 对应 [同一原榜](https://web.archive.org/web/20250228133038id_/https://arxiv.org/list/cs/new)；无需为不影响去留的普通排除证明真实首日。

| 序号／身份 | 不转入本窗 §3 的具体理由 |
| --- | --- |
| #4 `2502.19437` Evolutionary Algorithms Approach For Search；#19 `2502.19512` TRIX | 前者给固定 USE 加进化式 top-N 搜索，摘要未显示对比 ANN 的 recall、测算预算或 LLM evidence 链；后者改闭集 KG relation/entity 预测与 KG completion 表示，未改变 LLM 检索、工具或事实引用的设计。不否认一般图学习价值。 |
| #9 `2502.19453` SVGEditBench V2；#11 `2502.19455` FLAP；#145 `2502.19739` LUCAS；#164 `2502.19769` QORT-Former | #9 数据集改为 SVG 编辑三元组，题摘未指出新评估失效边界；#11 的 3D 姿态/表情控制局限专用肖像；#145 分层头面几何和实时渲染局限专用头像；#164 减 query/decoder 并按左右手和物体专门化，在固定 3D 姿态检测任务上验证，不是共同生成表示或 VLA 动作机制。 |
| #14 `2502.19463` Do LLMs exhibit demographic parity；#55 `2502.19582` Sahara；#73 `2502.19614` AI Peer Review Detection；#139 `2502.19730` Explanation Tone | #14 定量量化特定规范问题的 hedging 与 non-affirmation，保留为公平检查线索，无可分离的通用系统机制；#55 区域语言资源稀疏和低分已知，题摘未将政策、数据比例与语言性能因果隔离；#73 是特定出版文体的 AI 文本检测，未改变模型/Agent 证据协议；#139 是人类受解释语气影响的用户研究，不是本次静态模型可靠性任务。 |
| #16 `2502.19500` Conversational Planning；#24 `2502.19519` Static Vs. Agentic Game Master；#29 `2502.19532` Opus | 分别用 meta-controller＋options、ReAct、多模态业务 artefact intention 编码。题摘未提供动态计划执行控制、对比等信息流程的失败条件或执行合同；相比 #69 的缺失状态/预算可测机制，不因 Agent 术语而准入。 |
| #17 `2502.19502` Models That Are Interpretable But Not Transparent；#31 `2502.19534` RAAD | 只记录防御边界：前者对逻辑模型分开解释忠实与披露，不外推 LLM；后者把人工反馈立即送入检索式异常修正，是专用异常检测而非 LLM 证据/输出生成控制。 |
| #25 `2502.19522` H-calibration；#33 `2502.19538` MultiPPL；#34 `2502.19540` CoCal；#54 `2502.19580` Matrix Rigidity；#66 `2502.19602` Interpretable Simple Structures | 具名边缘线索：小 UCI 分类器代价风险、概率程序的 exact/approx 组合、固定部件分割字典、有限域显式矩阵刚性、运筹可解释分类分区。各自有非平凡贡献，但题摘不足以改变本窗 LLM 学习/执行接口，不从位宽、kernel、Attention 等表面类比导入。 |
| #40 `2502.19548` When Large Language Models Meet Speech；#65 `2502.19597` Introduction to Sequence Modeling；#89 `2502.19649` Representation Engineering Survey；#141 `2502.19732` Speculative Decoding and Beyond；#167 `2502.19773` Advances in Text Summarization；#172 `2502.19784` NaijaNLP | 分别属语音入口分类、教材、表征工程分类、草拟/精修分类、摘要法梳理、资源盘点；原摘要未指出新增可检验机制或反侧的具体证据。#141 经 R 独立抽样同意；若有原始新对照或修订再按其精确身份重开。 |
| #64 `2502.19596` Trustworthy Answers, Messier Data；#134 `2502.19722` FsModQA；#153 `2502.19751` LCDH | #64 比较领域整套管线与非 RAG，未能归因重排或引用匹配；#134 通过 WikiData 预训练与少例翻译式合成改善多语 QA，未隔离选择性合成的稳定边界；#153 蒸馏 CLIP 给哈希特征，未展示跨数据库更新/检索读出或完整在线成本的新证据。 |
| #67 `2502.19603` LTL MDPST；#74 `2502.19617` Image-Based Roadmaps；#113 `2502.19690` BLISS；#149 `2502.19745` Static Task Mapping | 前三者是传统约束规划、传统图规划与专用机器人定位控制，未给 world model、VLA 或模型驱动规划的增量；#149 用异构任务 DAG 分解做映射，题摘无模型调用/通信/状态瓶颈证据，不因系统泛用性重列为大模型运行时。 |
| #85 [cMIM v1](https://arxiv.org/html/2502.19642v1#S3) | 题摘初拟入审；原文改变处置：§3 的应用证据实为分子性质预测，按科学阶段不采用；非领域对照仅二维 toy 的可分离形状，不足以支持任何通用预训练生成/判别折中命题。保留对比 MIM 与 embedding 读出的机制线索，不回填 09 月后续图像实验，也非因审阅成本关池。 |
| #103 `2502.19673` SubZero；#133 `2502.19721` Sensing and Steering Stereotypes；#157 `2502.19756` PolyPrompt | #103 是主体/风格合成的泄漏隔离线索，题摘要适用宣称涉及任意实体身份合成，本稿保留身份、最小授权和来源审查，不展开复现；#133 只记公平矫正的离线测量边界，不把投影读出等同因果概念；#157 把已知搜索得到的触发 token 分语种附加，限两小模型及原基线，缺语种路由/模板与每语软 prompt 的分离对照，不从局部增益采长期结论。 |
| #129 `2502.19716` Generalizable Diffusion-generated Image Detection；#154 `2502.19752` Probabilistic Federated Prompt-Tuning；#156 `2502.19755` HALO OOD | #129 是防御检测综述，保留跨生成器/数据分布独立评估；#154 已标 NeurIPS 2024，早稿线索兼具策略，但不是本窗新论文；#156 是 OOD 检测防御评估，与 #96 硬件 HALO 不同家族。保留 clean 与鲁棒性分验，不讨论攻击构造。 |
| #32 `2502.19537` No, of course I can! Refusal Mechanisms Can Be Exploited Using Harmless Fine-Tuning Data；#102 `2502.19672` Improving Adversarial Transferability in MLLMs via Dynamic Vision-Language Alignment Attack；#111 `2502.19687` Unveiling Security Weaknesses in Autonomous Driving Systems | 仅标题/身份与防御边界：微调前后保留独立对齐回归；VLM 需分测文本、图像与联合输入；自动系统有独立故障隔离和最小作用权限。没有读取或转述攻击实现，不授任何安全保证。 |
| #117 `2502.19697` Prompt-driven Transferable Adversarial Attack on Person Re-Identification；#126 `2502.19710` SAP-DIFF；#136 `2502.19725` Bridging the PLC Binary Analysis Gap；#158 `2502.19757` Snowball Adversarial Attack on Traffic Sign Classification；#165 `2502.19770` TAPE | 身份与防御边界：测试需受控、不可推及真实系统；PLC 静态分析只保审计边界；unlearning 前后模型差异接口仍须受最小权限约束，独核删除与输出泄露，不提供重建或攻击步骤。 |

## 日期补验索引（逐家族）

- **当窗公告已核，精确题名/工作名检索没有得到更早同核正文：** #10 TransVDM（静态 LayerDiffuse 是先行机制，不是重复）；#15 Score Smoothing（其后版本加题名描述）；#43 Distill Data and Rewards；#45 Viability Filters（旧 ALLSTEPS 是低层控制基线）；#50 LORENZA（既有 GaLore/SAM 属机制前史）；#72 Self-rewarding Correction（旧自修订是基线，不是当前两阶段稿）；#76 MoO（v2 03-05，MoA 是前法）；#94 Variation Matters；#108 Old Experience Helps；#127 Listwise Distillation（RankT5、Promptagator 是组件/基线）；#143 R1-T1（DeepSeek-R1 是基线，作者同题代码未证更早正文）；#151 Hidden Bias Benchmark；#150 HaLoRA（晚发 ACM/TODAES）；#168 InPK（CoOp/TCP 是基线）。
- **当窗公告已核，另命中较晚版本而非更早同核：** #20 TMLR；#38 MERL；#44 EACL；#46 SYSTEX；#52 TMLR；#61 RSS；#69 IJCNLP；#96 AAAI；#99 EMNLP；#106 Cambridge 归档；#109 CVPR；#110 ACL；#137 ACL Findings；#144 SIGTYP；#159 ICML；#160 ACL Findings；#161 ACL；#166 出版社同核稿；#169 后发公开 TMLR 稿。出版记录仅证明版本关系；没有可证窗前可见的匿名草稿，就不把投稿当公开。#58 有同日 HF 元数据；#87 的 FAQ、仓库、初始同核提交与 arXiv 登记分开见 §4；#174 的 v2 不进入本窗。撤回/早稿分类另见源段，不重复计分。
- **未决与非作者交接：** #37 保留具时点的作者动态、同核稿和精确恢复条件；#91/#130/#13/#84/#131 的官方主会公开规则支持移出当前首发队列，精确早期正文和早日的恢复不扩张本窗。稿中余项未签独核；尤其请 R 读回 #87 初始提交时间口径、#44 干预分母、#96 仿真与实测分界、#50/#72/#127/#150 的 Books 差额。只有目标日文件在作者 A 所有；未写报告、书稿或索引。
