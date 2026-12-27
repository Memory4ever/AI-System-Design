# 2023-03-09 Daily：独立准入和重要修订

复核者：主线程，非本日报作者。北京 03-08 窗实读 [Wed 8 Mar 三段原榜](https://web.archive.org/web/20230308020408id_/https://arxiv.org/list/cs/new)与[现场记录](DISCOVERY.md)。New 1–297、Cross 298–339、Replace 340–560。原编号、ID、题摘和确版一致，保存 560 的宽榜边界，不据捕获或提交时钟许诺全源覆盖。

| v1 | 独立准入和证据最小范围 |
| --- | --- |
| [#4 DeFog](https://arxiv.org/abs/2303.03391v1) | 入普通离线模拟：用距离失效的时间信息区分真实旧观测和盲填；核同缺帧过程、无增信号配置与不同缺失率，不作真实控制保证。 |
| [#22 Spelling](https://arxiv.org/abs/2303.03457v1) | 入已见拼写相关与新词迁移的分开测量；核不同模型、语料频率、词表和长度，不推通用语法。 |
| [#29 LGX](https://arxiv.org/abs/2303.03480v1) | 窄入普通物体语义提议与检测反馈的职责，将仿真与实地分报；不读导航或实体操作复现。 |
| [#56 Human models](https://arxiv.org/abs/2303.03548v1) | 窄入普通互动评价人口与对手假设；核所测样本、对照和表中失配，不能从 LLM 代替真人反馈证明行为安全或工程可靠。 |
| [#77 Metric KD](https://arxiv.org/abs/2303.03600v1) | 入已有文本和音频空间的对齐代价和多粒度单位；核小数据与消费者、语音目标，不取音频。 |
| [#123 FDRL](https://arxiv.org/abs/2303.03714v1) | 入冻结比值难跨远分布，与迭代接触中间样本分开，缩窄参数、梯度/采样成本及正常图像证据。 |
| [#144 DLT](https://arxiv.org/abs/2303.03755v1) | 入同一布局的连续坐标与离散类别可受异种约束；核条件属性子集和评估公式，不称任意约束都可满足。 |
| [#157 Lformer](https://arxiv.org/abs/2303.03800v1) | 入块间依赖仍串行、块内可并行；采样步、图像分辨率和有效画质与墙钟分别核。 |
| [#162 Environment Transformer](https://arxiv.org/abs/2303.03811v1) | 窄入普通仿真的多步预测支持与离线策略价值，预测误差和实际回报是不同消费者；不涉及现实操作。 |
| [#174 ICL 标签](https://arxiv.org/abs/2303.03846v1) | 入反转标签和换无语义标签分担不同控制；核同家族规模、指令训练和数据，不能证稳定临界值。 |
| [#205 Data Portraits](https://arxiv.org/abs/2303.03919v1) | 仅入授权数据集的防御性溯源聚合及成本；只读需要的可靠性和误判，不读从模型提取数据、绕过或用例细节。 |
| [#209 VALL-E X](https://arxiv.org/abs/2303.03926v1) | 窄入普通多语声学/内容读口及所报汇总、只读正常方法与指标，不获取/重现声音、音乐或个体仿声，不扩展部署。 |
| [#237 S4 episode state](https://arxiv.org/abs/2303.03982v1) | 入并行训练中的 reset identity 与跨 episode 状态分开；核受测访问分布、时延与回报，不将后版重复。 |
| [#265 NLG evaluator](https://arxiv.org/abs/2303.04048v1) | 入人评维度/自动判断与相关性反侧；核不同数据、基准和端点，不能授可靠校准。 |
| [#283 InCA](https://arxiv.org/abs/2303.04105v1) | 入外部 cross-attention 消费相同冻结前向的不同中间态；分开激活读取、回传和适配器身份，不以训练权重数作推理成本。 |
| [#293 Diffusion Policy](https://arxiv.org/abs/2303.04137v1) | 窄入普通对象基准里多峰候选、评价和已执行窗口的区别，只用公开协议/反侧，不提供真实实体复现、操作或泛化保证。 |
| [#296 Predicting Parameters](https://arxiv.org/abs/2303.04143v1) | 入目标架构条件生成权重作为初始化，核与固定初始化/直接训练同条件和生成器预训练成本。 |

重要修订独立核对：

- #402 [v3 Fig.3](https://arxiv.org/html/2206.01288v3#S4.F3)新增延迟、带宽和调度开关在五种场景并列的证据，采用有限外部条件和 Case 5 的公开口径，不重报 v2 已有的 tasklet、异构放置和调度搜索。不是全规模在生产跨洋网络的同质量复跑。
- #403 [v3 Table 3](https://arxiv.org/html/2206.01299v3#S4.T3)新增 fw4/bw8 的 GPT2-1.5B 微批分解：100 Mbps 为 t_F 计算/通信 45/63 ms 和 t_B 135/125 ms。作者需保 10 Gbps 等邻近日常点不能推相同比例；未把串行相加替实际 overlap 或给 Adam 理论保证。
- #446 [VIP v2 App G](https://arxiv.org/html/2210.00030v2#A7)确有同 Ego4D 的额外 MAE/MoCo、LSTD 和对轨迹的条件对照；分报告，成功筛选后相关并不能度量碰撞、非法行动或全部人群。只读一般表征/标签统计。
- #467 [Few-shot Diffusion v3 §4.2](https://arxiv.org/html/2211.03264v3#S4.SS2)确版新增高频分解项与再验工作点，v2 既有 pairwise 与多样性，不重报旧方法。只采用统计和普通图像保真，禁复现媒体具体内容。
- #396、#511、#555、#556、#558：其余具名 Replace 依[前后确版核对](DISCOVERY.md#replace-定点确版补充)不重复收主数值或机制；#555 后提 v3 不回填。独立先排缺实际变更的 Self-Consistency 和数据顺序复现；另外三个只确认算子/原表未体现新边界。若确版原件出现新增实证，定点重开。

分层排除 #88 为标注工具，未有足够实际忠实性改变量；#138 至少需要普通等预算结构对照才将指定图当有效而非因果；#289 是综述。Google 当窗 HierText 属竞赛开放，[CVPR 原件](https://openaccess.thecvf.com/content/CVPR2022/html/Long_Towards_End-to-End_Unified_Scene_Text_Detection_and_Layout_Analysis_CVPR_2022_paper.html)足证同数据层级不是新机制。不得从索引或 Newsroom 空称整个研究源完整。未获取媒体、不签书稿或终审。
