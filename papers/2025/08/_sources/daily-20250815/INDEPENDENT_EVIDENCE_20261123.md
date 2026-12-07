# 08-15 · 首批余七项独立 Evidence

复核者：主会话（非作者），只核 2025-08-14 BJT [实际 §3/4](../../15/README.md#4-证据与知识整合) 与[必要证据附件](EVIDENCE.md)中未由三处 Books 回执签的七项。沿用前置日期、固定版本及候选身份；不复读当日报告另外三项，暂不授全部来源/日级。

- **Expert Placement：通过、Ch56 已有覆盖。** [v1 §§3–5/Table 3(a)](https://arxiv.org/html/2508.09229v1#S3.SS3) 只在固定 router 的加权拓扑 hops 上比较。FatTree 严格层容量时 Greedy 4755.52、裸 ILP 4952.75、ILPLoad 4391.73；不能因「ILP」或减少 hop 推 congestion、bytes 和 TPOT。所测 DeepSeek-Like 部署为模型化，现有 Ch56 请求/专家位置的概念与资源账完整。
- **ParallelSearch：通过、Ch79 已有覆盖。** [v1 §4/Table 3–4](https://arxiv.org/html/2508.09303v1#S4) 的 2.34/3.36 是与 LLM 的交互轮次，不是低层检索数量、实际时延或等算力。拆分/轮数/答案奖励分开，含自然顺序依赖，不从代理奖励训练宣布搜索天然可并行。实际 Ch79 把独立子问与依赖链分开。
- **GraphGuard：通过、Ch36 已有覆盖。** [v1 §§3、6.1–6.3](https://arxiv.org/html/2508.09505v1#S6) 的逻辑 witness 限可重构关系与同给定输入，不等数值逐位或未证明即有 bug。主要不到两分钟对照是单层、并行轴 size=2，对非内部模型只前向，不能外推整个训练。已有符号计划和运行验收分责。
- **PRELUDE：通过、Ch66 已有覆盖。** [v1 §3.3、5/Tables 3–5](https://arxiv.org/html/2508.09848v1#S3.SS3) 有 795 条不同人物和陈述的实际标注；人工子集和只挑部分 run 的理由评级不是同总体。RAG 可能产生误拒，无依据把其局部回归推广到全流程。区分答对、理由、原著和独立证据，Ch66 已覆。
- **LLMC+：通过、仅报告，精确保留硬件边界。** [v1 §§4–5/Tables 8–10](https://arxiv.org/html/2508.09981v1#S4)支持受测细粒度文档读数与双问条件翻转，不是泛化多轮指标，也不推联合近似免费。RTX 4090 的 v1 可读文本确实在视觉 INT8 路径引用 2026 的 q8 团队；不在取得能定日、同实现原件前采用硬件倍率或否定独立的精度表。Ch43 的视觉保真不改。
- **Gemma 3 270M：通过、Ch11 已有覆盖。** [官方公告](https://developers.googleblog.com/en/introducing-gemma-3-270m/)把大词表与小主干的参数分账；[IT 固定家族卡](https://huggingface.co/google/gemma-3-270m-it)的 IFEval 51.2 为零样本，不由此归因词表或缩放能力。端侧电量实测是厂商条件，PT/IT/QAT 和模型身份另记。401 受限 config 不重试、不授实际权重共享或训练费用。
- **FastDeploy 2.0：通过、仅报告。** [发布文档](https://ernie.baidu.com/research/posts/fastdeploy2.0/#real-time-load-aware-and-distributed-load-balancing-scheduling)在混部让空闲实例拉取待办，在 PD 用负载上报加低载集合随机派发。保旧报告已有大机制，本文只收明确的调度说法，作者 TPS 比较并改多项配置，不能给随机策略孤立归因。精确 release 429 后不重试，不核生产策略或历史镜像可跑。

三条 Books 的细节以 [独立 PRE/POST](INDEPENDENT_BOOKS_PRE_20261123.md)为准。GFPO 附件的一句“方差”和“原任务奖励”只需同步为筛前有长度项的响应级奖励、标准差，避免与已经实写并通过的书稿制造分歧。后批 6 项、需确认的版本事实和整日仍须独立处理。

## 后六项实际证据｜通过

复用同日的 [Gibbs 准入](TAIL_CALIBRATION_GIBBS_20261123.md)与[作者实证附件](TAIL_EVIDENCE.md)，不重复首批。后六项对照采用范围和 Books 处置如下：

- **Camel：** [v1 §§3–4](https://arxiv.org/html/2508.09173v1#Sx4.SSx2)的成本目标区分等待和设备计算，最终配置验证的 EDP 与搜索成本是两份读数。Jetson AGX Orin 的 29.94%/12.46% 低 EDP 只相对 max frequency/max batch，能耗并未同向变好；不以加权目标自称最优能源。Ch56 已覆队列、频率和批的多指标。
- **DQT：** [v1 §4/Table 1](https://arxiv.org/html/2508.09176v1#S4)支持由高位 master 按限制关系得到较低整数视图，量化误差与缓存没有消失。ImageNet ResNet50 约 4-bit 的 77.00/76.94/76.70 是同量级 BitOPs，不能以 bit-shift 次数代浮点或实际 LLM 延迟；Ch49 不增硬件接口。
- **内存侧遥测：** [精确 PDF §§II–IV](https://arxiv.org/pdf/2508.09351v1#page=2)的设备是真实采样，但 hot-page 依据是画像的受控放置；87% 是所辨热页准确性、约 6% 是预算覆盖，分母不能互代。DLRM 是主机层选择，不证明 GPU/KV 在线状态的回收、迁移或成本。仅报告。
- **EffiEval：** [v1 Tables 3–4、Appendix F](https://arxiv.org/html/2508.09662v1#Sx3.SSx1)默认指示模型是受评模型之一，替换指示模型不是训练完全隔离。446 题 GSM8K Kendall 96.3 对 94.6、MAE 1.99 对 1.03，精确排序和绝对误差确可反向，Ch66 留为目标人群和成本的受限对照。
- **Memory Decoder：** [v1 §§3、5/Tables 3–5](https://arxiv.org/html/2508.09874v1#S3)支持概率插值、已冻结的基模型及不同词表重训接口；金融域对 Qwen2-1.5B 的 10.96→3.61 只是受测 PPL。反例的 Llama3 法律域比较不能拼来自同词表台架。编造知识来源、事实保证或不花更新费用的说法均不可取，Ch76 仅报告。
- **RIZE v2：** 受影响的 [v1](https://arxiv.org/html/2502.20089v1#S4.SS2)与[v2](https://arxiv.org/html/2502.20089v2#S4.SS2)改变的是固定策略/目标最优点的占用差与有界项。占用率和为零的点不由表达式定义；最优点性质不等交替 SAC 收敛。新增点估计 critic 对照为特定模拟任务，不能补 LLM 或训练安全证据。按有界重要修订仅报告，不重复计分。

这些必要域/处置可复用。作者新发现的候选或板块回归不得借此跳过准入、证据或整日日级。
