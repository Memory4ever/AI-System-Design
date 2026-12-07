# 08-15 Daily：首批准入校准

仅 2025-08-14 BJT。先查 ROADMAP 的生成运行、MoE 执行与训练、分布式正确性、Agent 检索和评价主线。以[官方 CS 原榜](SOURCES.md#arxiv-官方日榜)按标题语义定位，再完整读下列 12 项的原榜题摘，不用摘要代必要证据。以下均是作者拟判，等待非作者校准；校准前不进日报 §3，不展开受该准入影响的必要审阅。独立复核可直接对榜位、全题摘、分值和限制，不必逐项读全文。

## 八项拟收

| 原榜与精确 v1 | 拟分／可改变的选择 | 必核边界（通过准入后） |
| --- | --- | --- |
| New #40 [Discrete Diffusion Forcing](https://arxiv.org/abs/2508.09192v1) | 2+2+2=6。纯块串行限制并行，完全双向又限制缓存；拟核保留块级因果接口而让后块在前块完成前开始计算的设计。暂指 `MULTIMODAL-GENERATIVE-PARADIGMS`（Ch24）。 | 缓存写入/冻结与后块实际可见条件，跨块并行的收益、代价和精度反侧；模型、任务、输出长度、硬件/解码口径不同不拼倍率。 |
| New #61 [Cluster Topology-Driven Placement of Experts](https://arxiv.org/abs/2508.09229v1) | 2+1+2=5。同样的 EP 放置可以有不同的跨节点传输，改为按拓扑与路由统计优化专家落位。暂指 `INFER-SCHEDULING`（Ch56）。 | 目标是预期传输量/次数之一而非直接端到端延迟；核拓扑权重、路由采样、映射和负载约束、对照及仿真/真实运行分界。 |
| New #87 [ParallelSearch](https://arxiv.org/abs/2508.09303v1) | 2+2+2=6。仅给顺序搜索的训练目标识别不了可并行子问；以显式考查独立拆问与回答正确性的奖励学习是否展开并行检索。暂指 `AGENT-PLANNING`（Ch79）。 | 独立与依赖题切片、拆分和并行奖励的隔离、回答质量、总调用和关键路径墙钟分别核；摘要调用量不是服务器吞吐。 |
| New #187 [GraphGuard：Distributed Model Refinement](https://arxiv.org/abs/2508.09505v1) | 2+2+2=6。分布式模型仅比最终误差会漏掉不合规的变换；以可从分布式输出重构顺序规格结果的 refinement 为独立检查。暂指 `TRAIN-DISTRIBUTED-TRAINING`（Ch36）。 | 关系、重写规则和浮点假设；核错误检出、未证明与确有反例的区别，语言/算子、规模及证据时耗。不签任意实现等价。 |
| New #307 [Group Filtered Policy Optimization](https://arxiv.org/abs/2508.09726v1) | 2+2+2=6。仅按答对给奖时训练可能保留冗余长轨迹；候选组扩大后按长度／奖励每 token 筛组内更新，改的是训练采样换推理预算。暂指 `TRAIN-GRPO`（Ch33）。 | 对照更大组而不筛和同训练采样量，明确长度膨胀相对哪一基线；分开 accuracy、生成长度与全训练费，保困难题/上限。 |
| New #321 [μ-Parametrization for Mixture of Experts](https://arxiv.org/abs/2508.09752v1) | 2+1+3=6。稠密 μP 直接迁移未必同时维持 router 与专家的特征学习；针对两者随宽度的参数化及专家数/粒度的实证变化。暂指 `MODEL-MOE`（Ch21）。 | 证明允许变化的维度与保持固定量、路由假设、专家数与粒度的学习率结论哪些只是实验；分开宽度迁移与跨专家数迁移。 |
| New #376 [PRELUDE](https://arxiv.org/abs/2508.09848v1) | 2+1+2=5。长文能答对不等搜到并合并了分散且间接相关的证据；以新剧情和原著一致性同时验跨段证据需求及推理正确性。暂指 `PLATFORM-EVALUATION-SYSTEM`（Ch66）。 | 样本 88% 多段依赖的标注依据、答案与理由分别计、人工对照和泄漏/熟悉原著影响；不同输入/检索预算不作普适排名。 |
| New #439 [LLMC+](https://arxiv.org/abs/2508.09981v1) | 2+2+2=6。单轮成绩不能替代多轮和细节条件；通过同台比较视觉 token 压缩与模型级压缩的独立和组合失效。暂指 `INFER-PREFILL`（Ch43，先核视觉输入削减而非开第二 owner）。 | 相同模型/输入/预算及多轮反侧、时间冗余和空间冗余切片、真实延迟/显存与压缩率分账；工具集合或 headline 不作准入依据。 |

## 四项代表排除

| 样本 | 拟排除的具体理由 |
| --- | --- |
| New #4 [Agentic TinyML Handover](https://arxiv.org/abs/2508.09147v1) | 有跨节点 rendezvous 和状态交接，不否定有机制；题摘证据仅移动网络切换/环境控制案例，未给模型或通用 Agent 执行中的状态一致性或可迁移比较。 |
| New #219 [Edge General Intelligence Through World Models and Agentic AI](https://arxiv.org/abs/2508.09561v1) | 综述以无线边缘应用组织 world model 和 Agent；没有新执行机制、对既有比较结论的纠正或受控反证。 |
| New #263 [VisFinEval](https://arxiv.org/abs/2508.09641v1) | 有 21 个模型、专家对照及真实错误分类，不是无评价。题摘增量按金融流程与视觉人口定义，未隔离图文或流程负载，也未提出能改变通用多模态评价的控制变量。 |
| New #348 [MeMoSORT](https://arxiv.org/abs/2508.09796v1) | 有滤波和关联机制及真实追踪指标，增量仍是特定多人追踪任务的运动补偿；不把 MOT 记忆当作 foundation-model temporal state 或 Agent memory。 |

## 不在本批计分

- New #314 [M3-Agent v1](https://arxiv.org/abs/2508.09736v1) 只记当日公告身份；[Seed 论文条目](https://seed.bytedance.com/en/public_papers/seeing-listening-remembering-and-reasoning-a-multimodal-agent-with-long-term-memory)标 08-13，现链到同 arXiv。条目日期、链接当前状态和 08-14 日榜各自是不同证据角色。08-14 Daily 前窗隔离不动；本窗欠同期可读原件，故不列候选、不裁首公开、不双计、不取机制。
- #26/#29/#49、#108/#278、#390/#395 为下一批定点线索而非候选。风险标题如 #148 仅存位置线索，未取机制、复现或样例；其后如有可分离防御评测，先单独校准。

## 独立的机构准入提议

这三条是作者实读官方发布核心及来源角色后单列的提议，不占上面的 arXiv 八项，也不把相关新闻、报告、权重和代码重复计成候选。日期原件、旧源比较和访问止点见[来源记录](SOURCES.md#机构具名事件与跨窗边界)。

| 官方材料／拟分 | 提议的精确边界 | 校准关注点 |
| --- | --- | --- |
| [Meta DINOv3](https://ai.meta.com/research/publications/dinov3/) · 2+2+2=6 | 允许全局表示变好的长自监督训练不保证局部稠密特征保持；拟取同一模型训练对局部特征的 Gram anchoring 保护。暂指 `MULTIMODAL-REPRESENTATION`（Ch23）。 | 官方 Research/Blog 事件标 08-14，arXiv v1 错过 08-14 BJT 档、权重仓 `createdAt` 不证公开。若通过准入，核 anchor 与教师选择的消融、全局/稠密反侧、冻结 backbone 的各任务配置；WRI 不独立评分。 |
| [Google Gemma 3 270M](https://developers.googleblog.com/en/introducing-gemma-3-270m/) · 2+1+2=5 | 同家族超小规格的新选择：约 170M embedding 对约 100M blocks、保 256K 词表，并分别发布常规与 INT4 QAT 相关制品。暂指 `MODEL-TOKENIZER`（Ch11）词表成本。 | 08-14 官方发布与同日 `270m-it` 变更角色不混；核固定 card/config 的词表和共享权重口径、标准与量化制品分别可用的形态。手机内测不外推全部设备，不能由参数分账推实际内存或性能。 |
| [Baidu FastDeploy 2.0](https://ernie.baidu.com/research/posts/fastdeploy2.0/) · 2+2+2=6 | 与原模型报告分开，只看混合/分离部署需要不同的负载信息、共享状态与派发策略，及缓存传输支持的限定发布差额。暂指 `INFER-SCHEDULING`（Ch56）。 | 仅采可定位到 08-14 厂商公告的明确行为；精确 GitHub release HTTP 429 不重试，不将命名镜像代固定实现。需比较 06-30 报告所写 EP、PD 和优化，尤其排除把组合 TPS 的提升单归调度。 |
