# 2023-03-15 Daily：确版首批、工件与修订独立准入

复核者：本对话协调者，非当日报告作者。源日期北京时间 2023-03-14。复点[最早恢复的本批原件](https://web.archive.org/web/20230314004754id_/https://arxiv.org/list/cs/new)为 Tue 14 Mar；00:44:56Z 实物仍是 Mon 13。New 1–557、Cross 558–628、Replace 629–1004。按主题定位与下列确版摘要/增量，未将宽榜作为证据队列，也不代日级终审。

| 当窗项 | 独立准入及限界 |
| --- | --- |
| #51 [LLM-GROP](https://arxiv.org/html/2303.06247v1)、#93 [OCCL v1](https://arxiv.org/html/2303.06324v1) | 继续。前者限普通物品的语义提议与几何可行性两阶段评价，不获取或外推现实操作。后者只核良性 collective 的确定性/进度假设、队列/调度/抢占和测量；口径用原榜与确版名称，不以现行 DFCCL 摘要给 2023 实现背书。 |
| #120 [Grounded Video](https://arxiv.org/html/2303.06378v1)、#137 [Regularized VQ](https://arxiv.org/html/2303.06424v1) | 继续。视频的缺失真边界、双向段级目标与匹配标签分开验。量化的先验、赋值随机性和重建目标须各验并保部署确定性，不从码本更满推保真或更快。两件都不取媒体。 |
| #150 [ZeroNLG](https://arxiv.org/html/2303.06458v1)、#160 [Sequential Training KD](https://arxiv.org/html/2303.06480v1) | 继续。区分使用已有对齐与不需目标 paired data，不称全链无配对。跨训练复用教师必须结算蒸馏产生和保存的费用，不能把局部节省套最终大模型。 |
| #189 [VLOSS](https://arxiv.org/html/2303.06547v1)、#201 [GRAM](https://arxiv.org/html/2303.06571v1) | 继续。像素/框/图文粒度和真实弱标注可见范围各验；冻结主干的 prompt 初始化与梯度控制属不同组件，不等 LoRA、同标签或跨域表现无条件改善。 |
| #203 [LLM4CS](https://arxiv.org/html/2303.06573v1)、#213 [CLIP4VLA](https://arxiv.org/html/2303.06591v1) | 继续。多次改写/假设答案只给检索提议，不能直接供事实；音频类型 token 是模型接口，不等语音/环境信号严格可识别，核单多模态训练与汇总，不取音频。 |
| #229 [ZSCL](https://arxiv.org/html/2303.06628v1)、#325 [DDFM](https://arxiv.org/html/2303.06840v1) | 继续。参考集蒸馏和权重平均是两项，公开参考不须相同训练图库仍须验零样本保持和旧任务。DDFM 只核一般生成先验与观测一致性的分工，不采用医学、热成像部署或实体应用效果。 |
| #336 [Min-Reg Scheduling](https://arxiv.org/html/2303.06855v1)、#449 [TWM](https://arxiv.org/html/2303.07109v1) | 继续。可解小图上 17%/约 6% 尾部是寄存器度量，不用其支持实际 GPU throughput。自回归世界状态、动作、奖赏和假想样本是有限游戏协议，核真实交互数和训练墙钟，不推现实物理。 |
| #503 [VLM Sparse MoE](https://arxiv.org/html/2303.07226v1)、#530 [SuccessVQA](https://arxiv.org/html/2303.07280v1) | 继续。MoE 需要可比活跃计算与训练稳定、路由或规模不要混；任务成功评价限视觉读出，主观标签、词形迁移与执行目标分开，不把检测器当行动保证。 |
| #556 [Concept Erasure](https://arxiv.org/html/2303.07345v1) | 继续仅模型防护和普通良性概念的汇总评价；核心是改变参数行为而非运行时输出拦截，不确认永久消失、无法绕过或训练数据删除，不复读敏感例子或给规避步骤。 |
| [ChatGLM-6B 首发](https://raw.githubusercontent.com/THUDM/ChatGLM-6B/4f4d3e5df0677a1eb152bd8bc4129c5befa35225/README.md) | 通过工件披露。官方时间线 03-14 与本窗 [09:21Z 同期作者仓实物](https://web.archive.org/web/20230314092105id_/https://github.com/THUDM/ChatGLM-6B)支持具名公开。首发 README 将 13/10/6 GB 绑定 FP16/8/4 位和少量对话轮，说明长度增加还涨；不当作静态权重大小、最长上下文实测、质量无损或通用 SLO。HF `createdAt` 不当首发时刻，不修改前日报的候选时间。 |

新差额通过，原方法不重复评分：[FlexGen 本窗 v1](https://arxiv.org/html/2303.06865v1#S6)相比 [2 月仓所载原 PDF](https://raw.githubusercontent.com/FMInference/FlexGen/f69a645fbb2768bc9f529fc4f85b2624f0e6c485/docs/paper.pdf)只收实增 HELM 30B 端到端范围与时间组成，不重报 offload 与低位；ILM-VP v3 只收 ImageNet-R/Sketch 迁移及同 V100 的新增分项；SinFusion v2 只收预测取样和帧数/速度的评估改写；Adaptive MT v2 只取 ModernMT 有无 translation memory 的对应对照；Prismer v2 只取 NoCaps 和参数/估算开销更正，不用 v1 的旧值当本窗结果。按[发现中的父版定位](DISCOVERY.md#当窗重要修订提案只取版本差额)核正反条件，不获取媒体样例。

[GPT-4 原研究页的最接近实际回放](https://web.archive.org/web/20230314165432id_/https://openai.com/research/gpt-4)的 16:54:32Z、[CDN PDF 最近入口](https://archive.org/wayback/available?url=cdn.openai.com%2Fpapers%2Fgpt-4.pdf&timestamp=20230314120000)的 16:56:32Z、[具名官方公告](https://x.com/OpenAI/status/1635687373060317185)的 17:00:33.996Z 分属三个事件，均在北京次日。对研究页和 PDF 同时做本窗 200 档案 CDX 都为空，仍不证明绝对首可见；需要本窗实物方可把对应事件纳入，不用后续 arXiv 稿回填。Claude 官方公告可定具体帖子为右界之后；产品网页日期字段非真实时钟，且没有足以准入的训练、性能或版本工件增量。Google 当窗确为 PaLM API 私测，文章未揭露机制或同预算结果。五个产品用例、两件综述、#263 无独立规划/生成预算控制、#987 无实质更版均分层排除。机构后续页保有各自恢复条件，不改变停用来源。

结论：17 个首版、1 个具名工件与 5 个实际发布／修订差额准入，保留上述限定。未验收具体数字、Books 或日报完成状态。
