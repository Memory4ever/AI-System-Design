# Daily Research — 2025-01-10

**规范：** V3
**窗口：** 2025-01-09 ～ 2025-01-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T10:44:09+08:00

## 1. 结论

两项已读深证据有相同的系统含义：不能把不同费用压成一个总数。ZeRO-topo 将权重、梯度和 optimizer state 分别放在不同通信域，换来较少跨域逐层通信，却保留固定本地显存和全局同步；rStar-Math 通过代码执行筛步和搜索偏好逐轮改进小模型，但第一轮用 236B 模型做昂贵数据自举，测试选择仍另付 rollout 费用。Meta-CoT 与之相邻，但更多是搜索轨迹假说、局部训练和研究路线，不能作为完整配方已验证的第二个例子。

38 个候选家族按相称深度独立验收（33 标准、5 深入）。Ch39 增加拓扑分域与残余全局同步，Ch23 补上跨模态条件信息的理论边界；两处实际写入均经独立读回。3 项已有覆盖，33 项仅报告。DataCite 的 695 条是检索用登记元数据，不是本窗发表量；外部日期与目录缺口仍隔离，不支持全覆盖声称。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research index](https://openai.com/research/index/) 加 01-07～01-12 `/index` 站内主题补检；近日期原页 [Economic Blueprint](https://openai.com/global-affairs/openais-economic-blueprint/) 01-13、[Operator card](https://openai.com/index/operator-system-card/) 01-23。 | 已检查 | 未见本窗机制；只证此入口和搜索切片。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 和 [Alignment Blog](https://alignment.anthropic.com/) 的 2025-01 月段；定点核正文及作者链接，区分推荐研究方向与实验结果。 | 已检查 | 研究路线建议不提供新受控证据；有具体实证的 reward 文档项作者链接帖为 01-21，非当窗肯定证据。 |
| SRC-GOOGLE-AI | [DeepMind Publications p3](https://deepmind.google/research/publications/page/3/) 的 2024-12-31／2025-01-08／01-17 日期段，[Google Research](https://research.google/pubs/) 01-07～01-10 定向主题检索。 | 受阻 | DeepMind 所测日期段未见当窗机制；Google Research 未恢复该历史目录的日粒度相邻页，指定 Google/OpenReview 记录按用户停查，二者不支持零发布或覆盖断言。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/) 与[官方论文分页 p10](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=10&sort_by=most_recent)（原 HTML 200）；降序从 02-06 至 01-04 已跨窗，官方 Blog 补见 FAIR 02-07。 | 已检查 | 检视本窗相邻档案及主题域名查询，无窗内命中。 |
| SRC-QWEN | [官方档案 p4](https://qwenlm.github.io/blog/page/4/) 至 [p5](https://qwenlm.github.io/blog/page/5/) 的跨窗相邻项：数学过程监督 01-14、QVQ 12-25。 | 已检查 | 此段未见当窗记录。 |
| SRC-DEEPSEEK | [Research & News](https://www.deepseek.com/en/news/)，站域 01-07～01-12 主题切片，原页 [R1 Release](https://deepseek.com/en/news/deepseek-r1/) 01-20，[App](https://www.deepseek.com/news/deepseek-app/) 01-15。 | 已检查 | 未见当窗机制；不把后续 release 移本日。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 跨窗相邻段 2024-09-02～2025-02-17；[官方研究聚合](https://github.com/MoonshotAI) 和 K1.5 原始项目补看。 | 已检查 | Blog 该段无当窗项；后续 K1.5 不当 01-09。 |
| SRC-TENCENT-HUNYUAN | 用户停查整个来源；没有打开、不替代、不重试。 | 受阻 | 无本窗覆盖断言；只有用户恢复授权才重开。 |
| SRC-ZAI | [官方 Research 首屏](https://www.zhipuai.cn/zh/research) 最早可见 2025-12-09，补 [发布说明](https://docs.z.ai/release-notes/new-released)、[GLM-4-Voice 公开 repo](https://github.com/zai-org/GLM-4-Voice) 和 `GLM-4/Voice` January 2025 定向切片。 | 受阻 | 未见当窗技术报告；首屏不能证明历史完整，须可定位 2025-01 的原始目录批次。 |
| SRC-BYTEDANCE-SEED | [Research／Publication](https://seed.bytedance.com/en/public_papers) 公开目录的 2025 年升序入口，分别取论文与 Blog `page_token=0`。论文首项 BJT 01-14，Blog 01-06 征稿至 01-20 语音已夹住目标窗，详见[原始范围](../_sources/daily-20250110/DISCOVERY.md#机构目录与定点触发)。 | 已检查 | 目录未见窗内记录；征稿不是论文批次触发，不沿它扩扫会议。 |
| SRC-BAIDU-ERNIE | [研究](https://ernie.baidu.com/zh/research/) 与 [ERNIE repo](https://github.com/PaddlePaddle/ERNIE/) 定向查到发布说明的[千帆 2025-01 原档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2025年1月)，01-09 共有四行。 | 已检查 | 精调入口合并、SFT 新支持既有 ChatGLM4-9B（含 API）、BOS 导入评估、字数控制 RLHF 模板，没有披露新训练/评估机制或新效果证据。 |
| SRC-XIAOMI-MIMO | [MiMo 原站](https://mimo.xiaomi.com/) 和 [首个 MiMo 项目](https://github.com/XiaomiMiMo/MiMo) 日期追查。 | 不适用 | MiMo 公开模型/研究入口在目标窗之后；不把小米其他业务研究混入 MiMo。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Code/Agent](https://agent.minimax.io/docs/techblog) 当前目录及 [S2V-01 01-10](https://www.minimax.io/news/s2v-01-release)、[I2V-01-live 01-12](https://www.minimax.io/news/i2v-01-live-release)、[MiniMax-01](https://arxiv.org/abs/2501.08313v1) 定点。 | 受阻 | 近窗产品与 01 模型入口在窗外；原历史研究目录缺一个穿越 01-09 的完整页，不据零命中判断全部。 |
| SRC-ARXIV | [原始范围和 DOI](../_sources/daily-20250110/DISCOVERY.md)：695 登记的闭合页、12 类月目按本窗 ID 段做主题查漏、精确 v1 逐条日期/版本，日期有界且证据充分的项已审。 | 受阻 | 历史官方 catchup 90 天、export 403；未恢复完整直接替换/公告列表及少数特定 ID 的日期界，见 §5。 |
| SRC-OPENREVIEW | 按需，非会议全扫：`04234` 的 2024 讲演、`04443` PMLR 定点链接和 `04697` 旧匿名稿归属，具体访问及限制见[原始记录](../_sources/daily-20250110/DISCOVERY.md#机构目录与定点触发)。 | 受阻 | 取得 04697 匿名 PDF，未取得旧稿具有精度的公开日期；与用户停查的指定项无关，后者继续不访问。 |
| 表外：[Stability AI](https://stability.ai/news-updates/stable-point-aware-3d) | 仅 SPAR3D 正式 release 与同家族报告，复核官方 HTML `datePublished` 和相邻 CES 预告。 | 已检查 | 日期与事件分责见 §4，不扫机构全站。 |
| 补检：[HF Daily Papers](https://huggingface.co/papers?date=2025-01-09) | 单日页面全文，不扩周月；按 arXiv ID 合并。 | 已检查 | 仅发现；页面推荐日、显示提交日期都不作公开证据。 |

每周来源未扫描。按需仅触发已知早稿与出版链接的 OpenReview 定点核验，未发现目标窗会议论文批次、版本或协议触发。指定 Google/OpenReview 项按用户停查边界不尝试。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Chirpy3D](https://arxiv.org/abs/2501.04144v1) | 2025-01-09 | 固定部件名只支持重组，连续部件潜变量和一致性约束评估未见部件插值；2+1+2=5。 | 标准完成 | 仅报告：对比局限于动物部件先验，未证结构与纹理真正解耦。 |
| [MM-GEN](https://arxiv.org/abs/2501.04155v1) | 2025-01-09 | 视觉子群分类与任务条件描述分责，针对小 VLM 的缺项而不只追加通用 caption；2+2+2=6。 | 标准完成 | 仅报告：所测目标任务的教师描述与多样性对照，不改一般数据设计。 |
| [REST-PG](https://arxiv.org/abs/2501.04167v1) | 2025-01-09 | 个性化长文中只蒸馏 reasoning 可退，采样自训练与 reasoning 结合才在所测条件改善；2+2+2=6。 | 标准完成 | 仅报告：用户效用非训练代理自动成立。 |
| [Learning to Transfer Human Hand Skills](https://arxiv.org/abs/2501.04169v1) | 2025-01-09 | 示范重定向引入物体运动配对约束，不只让手指几何相似；2+1+2=5。 | 标准完成 | 仅报告：有限手对象与 motion-capture 条件，未证通用策略迁移。 |
| [Multimodal Multihop Source Retrieval](https://arxiv.org/abs/2501.04173v1) | 2025-01-09 | 实体图消息传播可替代所测多跳源选的部分 token 交互；2+1+2=5。 | 标准完成 | 仅报告：受 WebQA 候选限制，文本召回负例不支持统一替换。 |
| [CURing Large Models](https://arxiv.org/abs/2501.04211v1) | 2025-01-09 | 用真实行列与小 linking matrix 维持输入输出接口和结构特征；2+2+2=6。 | 标准完成 | 仅报告：压缩修复证据不能独立归因于分解，也未验证部署。 |
| [Statistical Uncertainty for Aggregate Metrics](https://arxiv.org/abs/2501.04234v1) | 2025-01-09 | 报告任务混合与聚合统计不确定性，避免把总分差当子任务赢家的一致性；2+2+2=6。 | 标准完成 | 仅报告：VTAB 的不确定性示例，不增加新的通用统计框架。 |
| [Scaling LLM Training on Frontier](https://arxiv.org/abs/2501.04266v1) | 2025-01-09 | ZeRO 参数、梯度与优化器状态按三层链路范围分别切分；3+2+2=7。 | 深入完成 | 整合：`TRAIN-ZERO` [Ch39](../../../../books/part-04-training-system/39-zero.md#zero-移动-communication-瓶颈)，写后复核通过。 |
| [Robotic Programmer](https://arxiv.org/abs/2501.04268v1) | 2025-01-09 | 从视频合成可执行的 VLA policy code，把语言计划连接到声明的技能 API；2+2+2=6。 | 标准完成 | 仅报告：合成 recipe 的受限 VLA 对照，未扩展技能执行语义。 |
| [Mapping the Edge of Chaos](https://arxiv.org/abs/2501.04286v1) | 2025-01-09 | 细扫 decoder-only 学习率二维稳定边界，反对用单阈代替训练动态；2+1+2=5。 | 标准完成 | 仅报告：固定初始化的字符模型，不作为 LLM 训练尺度规律。 |
| [ElasticZO](https://arxiv.org/abs/2501.04287v1) | 2025-01-09 | 分层选择无反传和直接梯度，缓解全零阶对显存和优化速度的硬取舍；2+1+2=5。 | 标准完成 | 仅报告：小分类网络的证据，不推 LLM 或真实端侧速度。 |
| [Circuit Complexity Bounds for VAR](https://arxiv.org/abs/2501.04299v1) | 2025-01-09 | 以模型维度、精度和电路深度给出可表达性的受限上界；2+1+2=5。 | 标准完成 | 仅报告：固定 scale/depth 的形式模型，不替代工程复杂度或速度判断。 |
| [DGQ](https://arxiv.org/abs/2501.04304v1) | 2025-01-09 | 扩散激活离群与 cross-attention 的文字对齐要用不同量化规则；2+2+2=6。 | 标准完成 | 仅报告：所测扩散模型 PTQ 质量对照，没有可交付运行时结果。 |
| [RoRA](https://arxiv.org/abs/2501.04315v1) | 2025-01-09 | 已知的 rank-stabilized 缩放在剪枝 LLM 恢复上补有限对照；1+2+2=5。 | 标准完成 | 仅报告：局部剪枝模型恢复，公式不是首发。 |
| [Eve](https://arxiv.org/abs/2501.04322v1) | 2025-01-09 | 可调视觉 encoder 与独立视觉 FFN 在小模型中分担视觉预算、保留语言通路；2+2+2=6。 | 标准完成 | 仅报告：有限同容量多模态/语言反侧，未测端侧资源。 |
| [GuardedTuning](https://arxiv.org/abs/2501.04323v1) | 2025-01-09 | 私有微调需分别检验训练数据、模型 IP 和真实训练成本；2+2+2=6。 | 标准完成 | 仅报告：限定威胁模型的架构对照，非正式隐私证明。 |
| [Edit as You See](https://arxiv.org/abs/2501.04325v1) | 2025-01-09 | motion fine-tuning 必须承认部署时的遮蔽范围，否则时间一致性覆盖参考图语义；2+2+2=6。 | 标准完成 | 仅报告：短低分辨率视频的遮蔽目标与供给对照。 |
| [VideoMindPalace](https://arxiv.org/abs/2501.04336v1) | 2025-01-09 | 稀疏证据用互动、活动区与空间布局编址，图结构与全视觉串读有不同假设；2+2+2=6。 | 标准完成 | 仅报告：不把图检索替代原始证据或世界状态。 |
| [Fine-Grained Complexity of VAR](https://arxiv.org/abs/2501.04377v1) | 2025-01-09 | 输入幅度决定 VAR 注意力近似与理论时间下界的不同区间；2+2+2=6。 | 标准完成 | 仅报告：形式边界，不提工程可兑现倍率。 |
| [Stochastic Experience Optimization](https://arxiv.org/abs/2501.04393v1) | 2025-01-09 | 文字经验更新先经随机样本验收，不等经验是参数变化或真值；2+1+2=5。 | 标准完成 | 仅报告：部署经验与优化器版本绑定的局部方法。 |
| [Revisiting LocalSGD and SCAFFOLD](https://arxiv.org/abs/2501.04443v1) | 2025-01-09 | 对弱凸和 Hessian 相似性条件重划局部更新相对 minibatch 的收敛区间；2+2+2=6。 | 标准完成 | 仅报告：有条件的收敛率而非 LLM GPU 训练收益。 |
| [When LLMs Struggle: Reference-less Translation Evaluation](https://arxiv.org/abs/2501.04473v1) | 2025-01-09 | 通用 LM judge 对低资源语种不自动优于专用 encoder，缺评分输出也改变分母；2+2+2=6。 | 标准完成 | 仅报告：受语言对、训练协议和人评信号限制的评价反例。 |
| [rStar-Math](https://arxiv.org/abs/2501.04519v1) | 2025-01-09 | 代码筛步、基于搜索的相对过程偏好与分轮迭代改变训练/测试计算分配；3+3+2=8。 | 深入完成 | 已有覆盖：`TRAIN-RLHF` [Ch31 过程信用与有限证据](../../../../books/part-04-training-system/31-rlhf.md#process-reward-必须携带有限证据强度)，具体自举成本作报告案例。 |
| [OpenOmni v1](https://arxiv.org/abs/2501.04561v1) | 2025-01-09 | 分离跨模态对齐和轻语音 decoder 的实时/情感生成；2+2+2=6。 | 标准完成 | 仅报告：文本枢轴与语音生成质量对照，不外推产品时延。 |
| [Supervision-free Vision-Language Alignment](https://arxiv.org/abs/2501.04568v1) | 2025-01-09 | 以自描述加预训练 grounding 回馈补视觉 alignment，不把外部监督算零；2+2+2=6。 | 标准完成 | 仅报告：外部反馈模型与训练采样下的局部改善。 |
| [InfiGUIAgent](https://arxiv.org/abs/2501.04575v1) | 2025-01-09 | 分开 GUI grounding 与层级/期望反思的合成 SFT，对长期任务反思保留执行验收；2+2+2=6。 | 标准完成 | 仅报告：阶段组合未单独识别反思的因果增益，执行尚弱。 |
| [Statistical Theory of Contrastive Pre-training](https://arxiv.org/abs/2501.04641v1) | 2025-01-09 | 近最优对比训练可保有限的跨模态条件信息，明确下游与生成假设；2+2+3=7。 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 对齐约束](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#对齐不是把向量拉近这么简单)，写后复核通过。 |
| [Multi-task Retriever Fine-tuning](https://arxiv.org/abs/2501.04652v1) | 2025-01-09 | 单个 instruction-aware encoder 共享多域检索，带未见任务评估；2+1+2=5。 | 标准完成 | 仅报告：企业检索的分域 recall，不是生成/部署收益。 |
| [Construction Grammar for LLM Comprehension](https://arxiv.org/abs/2501.04661v1) | 2025-01-09 | 构式覆盖对熟悉与新措辞的语义差能做定点反测；2+1+2=5。 | 标准完成 | 仅报告：英文构式挑战回答实证，不做无污染认定。 |
| [Origins of Cultural Biases](https://arxiv.org/abs/2501.04662v1) | 2025-01-09 | 平行语料的实体暴露、词义和脚本重叠拆出频率分词的一个失败条件；2+2+2=6。 | 标准完成 | 仅报告：语种与词片的关联，不认定分词单一因果。 |
| [Visual Correspondence Shortcomings](https://arxiv.org/abs/2501.04670v1) | 2025-01-09 | 可识别语义类不等同跨图实例身份绑定，按干扰线索切分并增加 object-level 学习对照；3+2+2=7。 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 多图条件](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#多图条件与训练中的局部证据)，实例、存在与关系分轴。 |
| [Meta Chain-of-Thought](https://arxiv.org/abs/2501.04682v1) | 2025-01-09 | 将可见 CoT 与曾被搜索的候选状态分开，区分行为证据、局部试验和拟议训练；2+2+2=6。 | 标准完成 | 仅报告：证据不改变 Books 对搜索与文字 trace 分权的稳定判断。 |
| [URSA v1](https://arxiv.org/abs/2501.04686v1) | 2025-01-09 | 视觉误读与过程逻辑错误分通道生成监督，测试 verifier 是否迁移；3+2+2=7。 | 深入完成 | 已有覆盖：`TRAIN-RLHF` [Ch31 过程证据](../../../../books/part-04-training-system/31-rlhf.md#process-reward-必须携带有限证据强度)及多模态 credit 分权；本日保两个负例源的局部反侧。 |
| [SPAR3D 开放发布](https://stability.ai/news-updates/stable-point-aware-3d) | 2025-01-09 | 首次发布的可编辑点云→网格路径同时开放研究产物和 API 入口，说明可用性与 license 条件；2+1+2=5。 | 标准完成 | 仅报告：产品发布和研究机制证据分责；不把产品号当技术首次公开。 |
| [EpiCoder](https://arxiv.org/abs/2501.04694v1) | 2025-01-09 | 用语义 feature tree 的深度/广度取代单 snippet 限制来控制训练代码人口；2+2+2=6。 | 标准完成 | 仅报告：训练人口的局部方法，repo 级正确性未证。 |
| [Re-ranking Context for Multimodal RAG](https://arxiv.org/abs/2501.04695v1) | 2025-01-09 | 用相关性重排加适应性至多 k，将检索和 noise injection 分别评估；2+1+2=5。 | 标准完成 | 仅报告：仅复用 evaluator 和 COCO 下的结果。 |
| [ConceptMaster](https://arxiv.org/abs/2501.04698v1) | 2025-01-09 | 独立条件注入隔开多个视觉概念身份，不额外逐请求微调；2+2+2=6。 | 标准完成 | 仅报告：所测 6 类视频定制、同训练数据接口消融。 |
| [EditAR](https://arxiv.org/abs/2501.04699v1) | 2025-01-09 | 用共享 AR token 接口在标准 next-token 下同时承载不同编辑条件；2+2+2=6。 | 标准完成 | 仅报告：一次单图条件的 AR 形式，非通用 diffusion 替代。 |

## 4. 证据与知识整合

### [Chirpy3D](https://arxiv.org/abs/2501.04144v1)

[v1 §3–4、Tables 1/4、Figs. 10–12](https://arxiv.org/html/2501.04144v1)：将 part id 变为可插值分布，不只从文字 embedding 菜单选固定部件；MVDream＋rank-4 LoRA 匹配底座，按有无 feature consistency 对没见过的部件采样做对照。3D 转换及相似度仍受基座和二维监督制约；20 人偏好只是局部视觉相干，犬只仅额外例子。作者说明纹理/结构未充分解耦、光照姿态有限，不把边界推成任意 object composition 或实物生物结论。

### [MM-GEN](https://arxiv.org/abs/2501.04155v1)

[v1 §4–5](https://arxiv.org/html/2501.04155v1)：从目标任务少量参考样本学习子群，强 VLM 为候选图造对应说明，再按重复和离群筛；对照有直接使用标准 caption、一般生成 caption、仅自然语言任务描述三种。LLaVA-1.5 7B 的 ChartQA、AI2D、SpatialMap 相对原模型约 +15/+14/+29 点；作者摘要对 AI2D 取 15%，这里用 Fig. 5 的精确语境。Table 3 ChartQA 子群生成消融在不做过滤时进行，因此不能拆得出过滤独立增益；SpatialMap 的人工/程序参照和测试生成协议关联，1.6× 只在 AI2D 对照。教师费用、任务支持与净收益未外推。

### [REST-PG](https://arxiv.org/abs/2501.04167v1)

[v1 §3–4、Table 1 Figs. 2–4](https://arxiv.org/html/2501.04167v1)：Gemma 2B 用同一 retriever 取用户材料，再比较常规 SFT、推理增强 SFT、不带推理 ReST-EM 和组合。四个 LongLaMP 任务的宏值对应 .3976/.3905/.4274/.4554；只有 reasoning 的 SFT 的宏值更低，更多 rollouts 亦非同任务单调增益。期待步多候选、奖励器和长推理均计费；无人能替原用户认定合意，未取到实际用户验收，不能当通用个性化改进。

### [Learning to Transfer Human Hand Skills](https://arxiv.org/abs/2501.04169v1)

[v1 §III–V、Tables II–III](https://arxiv.org/html/2501.04169v1)：以人手、机械手和被操作物体的运动合成三元组，学习 retargeting 而非单一按指尖或关节匹配。瓶、碗、书分别 10/10/11 episodes，使用相同持出人类轨迹；几何误差只在成功轨迹统计，须同时看任务成功和带噪对照。相同物体的未见轨迹改善不说明还可跨手、跨对象或从任意视频获得闭环成功。

### [Multimodal Multihop Source Retrieval](https://arxiv.org/abs/2501.04173v1)

[v1 Tables 2–4 与 Discussion](https://arxiv.org/html/2501.04173v1)：在 WebQA 的限制设置按每题 50 sources，比对 pairwise token cross-attention 与图特征间消息传播；换 CLIP 图特征本身也改变 F1。相对 VLP 的图像 F1 可升 4.6 点，纯文本切片反退（单向量的细节损失），其余设置以廉价 top-20 再排序而非全库精排；噪声负例过多造成 over-squashing。不能由受限 rerank 的延迟或图像 F1 推出百万库端到端加速或跨模态统一替代。

### [CURing Large Models](https://arxiv.org/abs/2501.04211v1)

[v1 §3–5](https://arxiv.org/html/2501.04211v1)：DEIM 选原权重的行列保留 `C/R`，小 linking factor `U` 控制近似，压后 healing 只改 `U`，不需要重写输入输出维数。Llama-3.1-8B 的 C4/WikiText2 perplexity 与 BoolQ/MMLU 方向不同；10 层 `r_max=256` 不做 healing 的 C4 从 23.79 恶化到 77.33，healing 到 17.56，但监督也取 C4（与单独校准样本不重叠），不是不经训练时的无损压缩。矩阵维度不变不保证原算子实现、语义或端到端吞吐不变。

### [Statistical Uncertainty for Aggregate Metrics](https://arxiv.org/abs/2501.04234v1)

[v1 §2–3、Tables 2–4](https://arxiv.org/html/2501.04234v1)：用共享 task 轴的 paired bootstrap 比较模型，还按不同任务难度、类别约束做归一化和层级建模。VTAB 的 19 项任务中，经三组比较的 Bonferroni 校正，未加权总分不足以区分 SR-100% 与 SE-100%，但两者均优于 S-100%；归一化或重新分配任务类权重会改变估计排名，不能把点估计与置信结论混用。频数自举和贝叶斯可信区间不是同一种不确定性，均不覆盖跨 benchmark、重训或部署漂移。第一页注明 2024 年做过报告；[作者目录](https://rlongjohn.github.io/research.html) 链接当前 arXiv，[workshop](https://sites.google.com/berkeley.edu/bb-stat/call-for-papers) 无 archival proceedings，定点未取得可带日期比对的 2024 版本。这里只确认 arXiv 公告，不声称全球首公开，获得早稿时重判。

### [Scaling LLM Training on Frontier](https://arxiv.org/abs/2501.04266v1)

[原文 v1 §IV–V](https://arxiv.org/html/2501.04266v1#S5)、Fig. 4–6 与 Tables IV–VIII 的增量不只是再多一层分片。前向主权重常驻 FP16，跨同 MI250X 的两颗 GCD 分片；反向的量化副本可以同一 GPU 内双 GCD，也可让 8 GCD 节点内分摊显存。只有前者令前后向都读双 GCD 域；二级副本 degree 2/8 分别每 GCD `1.5ψ`/`1.125ψ`，不同 worker 规模下固定。梯度先节点内做量化 reduce-scatter，再按对应 shard 跨节点 AllReduce；全局 optimizer state 更新后仍有更新权重 AllGather。设计移动跨域同步的时点与对象，没有删除全局一致性责任。

§VI Fig. 7–10：Frontier 384 GCD＝192 MI250X，GPT-NeoX-20B 在所测 FP16 mixed precision、开启 FlashAttention、batch 按利用率配置下，相对 AMD 移植 ZeRO++ 的 TFLOPS/GCD 增幅最高 70.7%；Pile Web 子集约 14B token 的 loss 曲线相近不证等价收敛或任意配置 speedup。§VII 单 MI250X 内双 GCD 的作者实现约 36B 限制，亦未验证其他拓扑或复现实现。Ch39 原来只概括分层/量化；根已将「三类训练状态各选择通信域，且不取消全局一致性」写入「ZeRO++ 移动 Communication 瓶颈」的 Frontier 段，`SF-2025-ARXIV-2501-04266`；独立写后复核通过。

### [Robotic Programmer](https://arxiv.org/abs/2501.04268v1)

[v1 §III–IV、Tables V/VII/VIII](https://arxiv.org/html/2501.04268v1)：将视频转成候选执行代码并 SFT，部署依赖预先定义的原子技能和 API，不是模型直接控制任意执行器。RLBench 留 9 个任务、每 25 episodes，策略代码类对照使用同套 API；LIBERO 与 Franka/D435i 8 个设计任务另测。去掉 115k Video2Code SFT 样本的臂检验这个数据包整体，而未匹配额外训练样本数量，因此不能把胜差全归给视觉/合成机制；未认证开放场景鲁棒或安全。

### [Mapping the Edge of Chaos](https://arxiv.org/abs/2501.04286v1)

[v1 §3–6、Figs. 4–21](https://arxiv.org/html/2501.04286v1)：固定初始化、Adam、64 字符 context 和 Shakespeare 数据，以训练首末各 5% loss 的均值/差值/方差定义收敛，在 attention LR 与其余参数 LR 的二维切片中不同尺度可观察多处交错。Box-count 结果随区域变化；论文无多架构和数据验证，不能把有限网格或固定初始化扩为数学普遍分形、更不是大模型默认 LR。

### [ElasticZO](https://arxiv.org/abs/2501.04287v1)

[v1 §4–5、Tables 1–2、Figs. 2–5](https://arxiv.org/html/2501.04287v1)：显存紧时，对前部层只做成对前向的 zeroth-order 扰动，较短的末端后缀保留 backprop；作者评估的切分对应末一或两层。INT8 分支仍需 INT32 accumulation buffers。LeNet-5/PointNet 分类与旋转微调对比 full-ZO/full-BP，有限步数下混合可缓解纯 ZO 慢收敛；内存分解是披露的张量模型和配置，不是任意设备峰值，双前向、随机扰动和末端反传都需计入。

### [Circuit Complexity Bounds for VAR](https://arxiv.org/abs/2501.04299v1)

[v1 §4–5、Thm. 5.11](https://arxiv.org/html/2501.04299v1)：先分 VAR Transformer、feature map 重建及 VQ-VAE decoder，再拼接多项式规模的常深度 uniform threshold circuits。合成深度需要常数 scale/块深度与多项式有限精度，明确不交易实测 FLOPs 或 wall-clock。与同作者 `04377v1` 的 SETH 条件时间下界不同：常深度的多项式规模电路不自动是次二次串行算法。

### [DGQ](https://arxiv.org/abs/2501.04304v1)

[v1 §3.2–4、Tables 1–3](https://arxiv.org/html/2501.04304v1)：区分激活的 pixel/channel outlier（保画质）与 prompt-dependent attention 分布（保语义对齐），以量化分组与专用 log 标尺分别处理。Stable Diffusion v1.4、MS-COCO 与异域 PartiPrompts；Q-Diffusion/TFMQ-DM 量化权重走匹配路径，跨注意 score 用相同 activation 位宽，区别于这些 baseline 默认的 16 位。W4A6 的生成仍相比全精度退化，group size 也会改效果；没有把质量对照当 kernel/端到端速度实测。

### [RoRA](https://arxiv.org/abs/2501.04315v1)

[v1 §III–IV、Table II](https://arxiv.org/html/2501.04315v1) 的 `α/√r` 与此前 [rsLoRA](https://arxiv.org/abs/2312.03732v1) 同形，不能作为首个 rank-stabilized formula。可保的是 81.4% 剪枝后的 Sheared-LLaMA-1.3B 八个 commonsense 任务对照：RoRA 最优 rank 128，相比 rank 32 最优 LoRA/DoRA 平均高 5.7/3.9 点。这是各方法最佳 rank 对比、不是相同更新自由度或通用剪枝恢复保证；梯度方差分析还依赖分布独立性假设。

### [Eve](https://arxiv.org/abs/2501.04322v1)

[v1 Methods、Tables 3–6](https://arxiv.org/html/2501.04322v1)：在共享基础模型上分离视觉和文字 FFN，保留各自能力；超视觉 capacity 时按 router 分数安排 token。ResNet50／PanGu-π-1.5B 同容量 `×2 top-1` 比较中，普通 MoE 使 VLM 平均 61.23→62.23、语言 58.65→55.03；EVF 对应为 61.93/58.65。最高 68.87 同时更换视觉 encoder、训练人口与配置，不能归给一种设计，不代表同一手机上的吞吐/能耗。

### [GuardedTuning](https://arxiv.org/abs/2501.04323v1)

[v1 §2、§4、Tables 1–2](https://arxiv.org/html/2501.04323v1)：对 split 与 offsite 的不同部署方式分别考察谁持有数据/权重、何时通信以及精调/推断时已测泄漏。OPT-1.3B/6.7B、四项答题任务上，相比无相应防护的 split learning 有验证准确率与暴露指标的取舍；共享层数只是 IP 替代指标、测试所据威胁模型有限，数据传输量不等计算时间或全部费用。这里只保防御边界，不外推到任意攻击者、DP 或可部署保证。

### [Edit as You See](https://arxiv.org/abs/2501.04325v1)

[v1 §4.2–4.3、§5.4 Table 2、Fig. 5](https://arxiv.org/html/2501.04325v1)：在逐帧编辑底座上只给 motion 分支微调以保留已有的帧内条件关系；按实际遮蔽输入训练，配光流参考而非每帧把参考无条件扩散。IVE-Benchmark 的 object modification 中普通去噪的 motion adapter 会产生大遮蔽下的平凡编辑，masked training 有所缓解，缺参考模块仍会漏目标语义。作者披露推断 16 帧、336×336 的显存限，不证长片段、全遮挡或生产级低延迟。

### [VideoMindPalace](https://arxiv.org/abs/2501.04336v1)

[v1 §3–6、Tables 2–3](https://arxiv.org/html/2501.04336v1)：从视频抽取手物互动、区域反复访问和环境布局，按时间和空间关系形成可查图，再耗用 LLM 读证据。VMB 按长短、问题类型对照，Active Memories 按 sequencing/concurrency/temporal grounding 分验；后一项总体 37.8%，若干子类仍落后 AMEGO。感知错误传导且图没有颜色/纹理等低级证据；预处理件也计费，图不是可执行世界模型或原视频等价物。

### [Fine-Grained Complexity of VAR](https://arxiv.org/abs/2501.04377v1)

[v1 §4–5、Thm. 4.4/5.8](https://arxiv.org/html/2501.04377v1) 固定 `d=O(log n)`、inverse-polynomial additive error：幅度 `R=Θ(√log n)` 的下界依赖 SETH，排除 `O(n^(4−Ω(1)))`；`R=o(√log n)` 给的是 `O(n^(2+o(1)))`（近二次，不是严格次二次）的构造。`n` 在其图像/层级模型定义下，不等于通用 context 长度；条件是数学输入范围，不是 BFloat16 kernel 性能或产品模型可达质量。

### [Stochastic Experience Optimization](https://arxiv.org/abs/2501.04393v1)

[v1 §2.3、§3–4、Table 8](https://arxiv.org/html/2501.04393v1)：GPT-4-0613 提议自然语言规则，固定的 generator 只在每轮从训练人口重采的验证 batch 上确认是否比旧版本好，另用 dev/test 检查。HotpotQA 的移除验证/固定验证集对照支持所测验收机制；WMT23 一些 GPT-3.5 翻译增益较小，不推出语言无关迁移。此方案要为每条候选经验、重判样本和附加 prompt 支付成本，不是梯度或免测保序。

### [Revisiting LocalSGD and SCAFFOLD](https://arxiv.org/abs/2501.04443v1)

[v1 §3.3、§5–7](https://arxiv.org/html/2501.04443v1)：LocalSGD 在弱凸条件下对部分梯度相似性要求可放松，较高阶平滑与 Hessian 相似可改善间歇通信率；SCAFFOLD 的控制变量在一些非二次目标也能取得相对 MbSGD 的界。不把不同定理的 smoothness/误差条件拼成一个不带前提的结论。图示实验为 10 个虚拟 worker、100 维 Huber 回归及非凸正则、CPU 三种种子，不是 LLM 训练收敛保证；[PMLR](https://proceedings.mlr.press/v258/luo25c.html) 正式记录为五月，链接的论坛未取得可归属的更早公开原文。

### [When LLMs Struggle: Reference-less Translation Evaluation](https://arxiv.org/abs/2501.04473v1)

[v1 §3–5、Tables 1–2、App. F–I](https://arxiv.org/html/2501.04473v1)：不用参考答案、给模型源文和译文，和人工评分做相关；比较 GEMBA/TE/标注指南 prompt、ICL、统一和按语言对精调。8 个低资源对中统一训练的 TransQuest/CometKiwi 优于所测通用 LLM；按语言对精调的 LLM 在个别语言对反超，结论是不能通用替换而非一律不行。无数值输出的零样本/ICL 项被排除，会改变相关性的评价人口；只对以开放、主要小于 14B 的模型和所测语言成立，不把人评量表当普遍 judge 标准。

### [rStar-Math](https://arxiv.org/abs/2501.04519v1)

[原文 v1 §3.2–3.4](https://arxiv.org/html/2501.04519v1#S3)：policy 同时生成文字步骤及代码，执行筛除不可运行节点，但无法证明能运行的推导逻辑正确；终答 success 在搜索树上回传，论文用高/低 Q 的局部相对偏好训练 PPM，避免把采样不充分的 Q 直接当步骤精确真值。PPM 的训练和测试时选择是不同角色；复验还须独立的终答尺。§3.4.2／Table 2 和 Appendix A.1 打破「完全由小模型从零自举」的直觉：首轮用 DeepSeek-Coder-V2-Instruct 236B（8 rollouts，10 节点各 8 H100 约两周），后续轮才转向 7B，然后由训练数据和 PPM 支持其他 policy；代码开放事件另在 01-21，不属于当日报告的新发布。

§4 Tables 4–5、Fig. 3：固定第一轮 policy 的 PPM 组对可比较评分器而非整个闭环；Qwen2.5-Math-7B 在作者 MATH-500 口径 baseline 58.8%、8 轨迹 89.4%、64 轨迹 90.0%。AIME 2024 的 64 轨迹配置得 16/30（I、II 各 8/15）；AIME/AMC 的常规轨迹预算是 16，不沿用 MATH-500 的 8。不能同默认思考时间的闭源服务推出等算力、等 wall clock、未污染或全域正确。Ch31 已有有限 continuation 证据、过程/终验分权和随着 policy 人口改变复验评分器的具体内容；此处保历史实证，不再为单配方增加平行章节逻辑。

### [OpenOmni v1](https://arxiv.org/abs/2501.04561v1)

[§3–4.5、Table 5 和解码附节](https://arxiv.org/html/2501.04561v1)：文本枢轴分别连接 speech-text 与 image-text，而不是假设获得三元大数据；然后另做语音 decoder 和情感偏好训练。7B 对 VITA 的 OmniBench 37.40/33.45 对照配置/训练数据不完全相同；EO2S-9K 的情感预测是 Emotion2Vec 分类，提高 60.3→67.9 清楚限定为该评判器。附节的 AR/NAR 有质量、CTC 稳定性和实时性取舍，条件特征出错会传给声学端；没有端到端 TTFB/SLO 或多轮同时说听的测量。

### [Supervision-free Vision-Language Alignment](https://arxiv.org/abs/2501.04568v1)

[v1 §3.2、§4、Tables 3–4](https://arxiv.org/html/2501.04568v1)：用模型自身文字样本和现成 grounding model 评分、选择并回训；LLaVA-1.6-7B 同框组件消融可区别仅采样、加评分、再加视觉提示。与 DPO 的 LLaVA-OV 对照每组标签规模、来源不同，SVP 的 POPE 还略低，不能称通用偏好方法优胜。没有追加人工标签不等无监督来源，外部 grounding、采样 K 次和对空间/专门知识的适用限制仍在。

### [InfiGUIAgent](https://arxiv.org/abs/2501.04575v1)

[v1 §3.1–3.2、§4 Tables 4–5](https://arxiv.org/html/2501.04575v1)：第一阶段用约 100 万 UI 理解样本，第二阶段用约 4.5 万合成轨迹训练层级推理和预期/结果比较，底座 Qwen2-VL-2B。仅靠原始截图，ScreenSpot grounding 76.3%，AndroidWorld 有状态任务仅 9%（ShowUI 7%）。二者分开才不会把准确定位当长任务成功；正文不是分模块同预算消融，不能将差距归于反思单独一项或外推到任意 UI、权限和安全。

### [Statistical Theory of Contrastive Pre-training](https://arxiv.org/abs/2501.04641v1)

[v1 §3.1 Prop. 1、Eq. 14–15](https://arxiv.org/html/2501.04641v1)：给定两个模态的联合分布，encoder 对另一模态丢失的互信息等于该方向对条件分布的平均 KL 损失；这不是其对本模态原始观测的充分性。对联合／边际乘积的密度比与 `exp(score)` 同时有上下界、相对于总体最优风险且 `K≥2` 时，score 的 sufficiency loss 受 finite-K contrastive excess risk 乘 `(1+C/K)` 控制。零样本分类另要求标签相对图像给定文字的条件独立及有限采样项；扩散去噪和 VLM next-token 测量的是不同 reader。§4–5 按共同根、独立子序列、受限转移的 JGHM 构造合成分布（4 层、10 状态、固定种子），与 Bayes、错设传播/浅模型的比较不证真实多模态预训练都满足理论假设。根已将「保另一模态的条件信息 ≠ 对所有下游充分」与读出边界写入 Ch23 `SF-2025-ARXIV-2501-04641`；独立写后复核通过。

### [Multi-task Retriever Fine-tuning](https://arxiv.org/abs/2501.04652v1)

[v1 §3–5、Tables 3–4](https://arxiv.org/html/2501.04652v1)：在共享 mGTE-base 编码器上区分 step、table、field 任务，校正训练人口；开发集三项 recall 从无平衡的 .77/.86/.73 到 .86/.88/.71，不同子项不是一起上升。加权 OOD 里的 BM25 比所有未适配 embedding 要好，所测混合微调的加权 recall 更高；这不等增加参数就有效，更未证多个独立生产 index 的端到端费用差。

### [Construction Grammar for LLM Comprehension](https://arxiv.org/abs/2501.04661v1)

[v1 §3–9、Tables 2–4](https://arxiv.org/html/2501.04661v1)：8 类英文构式，分别测常规 NLI、填充罕见词项的挑战 NLI 和语义推理；相似示例与标准 SNLI 示例影响方向可不同，GPT-4o/o1 在常规和挑战间差距明显。o1 只运行有限 shot／子集，选项中「信息不足」和提示会改变行为；不能由罕用措辞或拟词证明未见过训练范式，更不以此推出跨语言普遍不懂句法。

### [Origins of Cultural Biases](https://arxiv.org/abs/2501.04662v1)

[v1 §3–4、Figs. 4–8](https://arxiv.org/html/2501.04662v1)：同一实体在阿文／英文平行问答，结合 mC4 中外语共享脚本的词频、词典多义性、token fragment 数分层。高频的多义阿文地名在单 token 时最吃亏；较少多义的音译与英文条件差异缩小，外语触发在食物/地点比人名明显。mC4 不是各闭源训练语料原件，词表大小与训练配置共变，没有同模型改 tokenization 的干预；适用于所测抽取 QA/NER，不覆盖开放文本的文化偏见。

### [Visual Correspondence Shortcomings](https://arxiv.org/abs/2501.04670v1)

[v1 §3–5、Tables 1–4/7、Appendix B](https://arxiv.org/html/2501.04670v1)：MMVM 按尺寸、形状、文字标记、相对位置/运动/绑定关系等分八类。易靠对象自身 cues 的几组较强，身份需跨图与邻物比较的组更难。InternVL2-4B 基线 17.62，混合 LLaVA/MMVM SFT 后 32.38；单加未配合的视觉专家 32.25，专家和同区域 contrastive 预训练一起才升，继续加 instruction 扩充又改样本量。普通 VQA 时拆掉新增专家、仅沿用参数，不证同一完整 CoLVA 架构无通用退步；以正负区域构成、底座读入能力和单位预算约束外推。Ch23 实际已有多图存在/数量/身份分测、同类 hard negative、历次视图/对象关系分工，按覆盖处置，不因新 benchmark 另写一套身份定义。

### [Meta Chain-of-Thought](https://arxiv.org/abs/2501.04682v1)

[原文 v1](https://arxiv.org/html/2501.04682v1) §2 定义答案用 CoT 与形成该解轨迹的额外探索状态；§4.2.2 的 Llama 3.1-8B-Instruct 任务探索有限，最佳比初始化约高 2%，普通 SFT 还会退；§4.4 只把闭源模型的文本行为与搜索相联系，显式不声称它们在测试时实现树搜索。§6 的 Countdown 对照援引 Gandhi 等人 2024 年的图 5c，不是本文新做的 RL 实验；§7 instruction traces＋RL 是拟议路线，不是完整方案对照。没有把可见回溯字样当算法遥测，因而仅报告路线/诊断，不写 Books。

### [URSA v1](https://arxiv.org/abs/2501.04686v1)

[§3.3、§4.1–4.2、§5.2 Table 5](https://arxiv.org/html/2501.04686v1)：逻辑负例用有限终答续采定位过程失效（每次 16 samples）；视觉负例用合成 misinterpretation，与基于答案的逻辑 proxy 承担不同责任。有限 continuation 不证明唯一第一步错误，也不把合成失真当真实误读分布。固定测试候选数 N=32 时，MathVista-GPS 的 86.4 在移除逻辑／视觉训练源的组分别是 83.1／85.6；MathVerse 55.0 对 52.0／53.9。N=64 相比 N=32 不再改善这两个表内终点；训练人口也改变，不能把差异等同等成本干预或 verifier 拿到真实视觉事实。Ch31 已分别覆盖 process proxy 有限证据、终局独立验收与多模态信号分权，保留这组诊断证据于日报，不增独立实现承诺。

### [SPAR3D 开放发布](https://stability.ai/news-updates/stable-point-aware-3d)

正式可用性公告页的结构化 `datePublished=2025-01-08T19:43:40+0000`（01-09 BJT），说明可取得权重及代码、调用 API 和只在所列许可证范围内使用；不等本日报实装。较早的[官方研究页](https://stability.ai/research/spar3d-stable-point-aware-reconstruction-of-3d-objects-from-single-images) 标 `2025-01-08T08:21:00+0000`（01-08 BJT），现页已有相同两阶段简述；但该页后来修改过，不以元数据证明那时已挂出同一份精确 arXiv 正文。[CES 01-06](https://blogs.nvidia.com/blog/generative-ai-studio-ces-geforce-rtx-50-series/)是预告。不能把正式开放日期当作机制全球首公开。

[精确 arXiv v1 §3–4、Tables 1–3、App. A](https://arxiv.org/html/2501.04689v1)（同窗公告，作为同家族技术证据）：用轻量点云扩散提议不可见几何，再用图像条件与点云回归几何/纹理。GSO/OmniObject3D 去 point sampler 后部分几何指标退化，完整方法的 SSIM 对强基线仍有反侧；单图逆渲染多解，点云可有尖刺或断片。厂商单对象速度不是任意输入、负载和并发保证，不主张机制生产验证。

### [EpiCoder](https://arxiv.org/abs/2501.04694v1)

[v1 §2–4、Tables 1–4](https://arxiv.org/html/2501.04694v1)：先从代码抽取语义 feature tree 再演化，以子树深/宽控制生成样本的功能与文件级关系；与程序 AST 同为树，却非语法树。作者测 HumanEval(+)/MBPP(+)、BigCodeBench 与 XFileDep（Fig. 4），跨论文基线来源不全相同；代码复杂度还由静态指标和 GPT-4o judge（Table 7）评估。仓库级只是潜在扩展示例（Fig. 5），不能据函数/文件通过率推出仓库级可维护、可构建或没有污染。数据合成、过滤验证、训练都计费用。

### [Re-ranking Context for Multimodal RAG](https://arxiv.org/abs/2501.04695v1)

[v1 §III–V、Figs. 4–7](https://arxiv.org/html/2501.04695v1)：先用 CLIP 粗筛，再以 VLM 训练头的已提相关性分同场排序并截为最多 k，分别观察相关性与生成正确性。用 COCO-QA 子集 1,000 问题／1,281 图片比较候选池 `l=10/20`；在线相关分与评价的相关分复用，优化同一量尺不能独立证更真实，且不能找回 top-l 外的图。问答模型/自身评分细节只支持此数据分布，未验证开放库中的阈值迁移及净时延。

### [ConceptMaster](https://arxiv.org/abs/2501.04698v1)

[v1 §4–5、Tables 1–3](https://arxiv.org/html/2501.04698v1)：每个概念用配对文本和视觉分别建立表示，再以专用交叉注意注入已有 video DiT。相同训练数据的注入消融比较整合文字/视觉到同层与独立注入，另测 Q-Former／pair-level 表示；作者自建 MC-Bench 的 6 种概念组合中身份、跟指令、质量分开。其他方法可能需额外 few-shot 选片或串接弱 I2V；不能把跨方法结果完全归于单一组织方式或称已经建立任意长视频身份和运行成本保证。

### [EditAR](https://arxiv.org/abs/2501.04699v1)

[v1 §3–4、Tables 1–2、Figs. 5–6、限制附节](https://arxiv.org/html/2501.04699v1)：文本指令＋源图 token 成为共享条件，vanilla next-token 生成新图码，另以 DINOv2/CLIP 特征蒸馏修正空间和文字对齐。512×512 下对照 feed-forward 与 inversion 方法，前者可共用原图与指令，后者有的另要 source prompt；低 CFG 忽略语义，高 CFG 恢复削弱。更好的 FID 不证明结构条件始终准确；仅支持单条件图、非刚性和 3D 编辑仍弱，不给 AR 和 diffusion 的统一 Pareto 结论。

## 5. 缺口与下一步

下列为已隔离的终态保留项，无当窗可执行待办。它们不支持正面证据、Books 或无遗漏断言，只在取得各项指定原件或授权时定点重开。
- 外部日期保留：`2501.04012` FlexCache、`2501.04038` AVGER、`2501.04052` v1 Negative Zero、`2501.04070` DR-ICL、`2501.04150` 多模态模型边界的 arXiv/DOI 区间跨 BJT；`2501.04693` FuSe 和 `2501.04697` Grokking 的 arXiv 公告已定，但有正文早稿线索，尚无早稿公开时间的有界原件；Grokking 已证明所判机制和 GPT2 反侧存在于旧稿，不能靠 arXiv v1 作为实质新修订。仅在得到官方日公告、带时间的早期正文/部署、已核身份的作者公开帖等材料后按 [§处置缺口](../_sources/daily-20250110/DISCOVERY.md#处置缺口与负例)定点重开。以上不进分数、正面结论或 Books。
- 腾讯混元和指定 Google/OpenReview 内容由用户停查隔离；不得自行尝试镜像或替代入口。其余历史目录的精确恢复件见 §2：能跨过 01-09 的 Google Research/Z.ai/MiniMax 官方列表或同期间隔有完整边界的原始快照，以及 arXiv 当日 `new/replacements` 邮件或同等发布档。空首屏与登记页都不能替代。
- **窗外线索，不阻塞本窗：** `2501.05366` v1 的联合界为 01-10 BJT，`2501.02772` 为 01-07 BJT，`2501.06252` 的最早可能日已在本窗外、真实日期区间仍跨日。只按真实归属处理，不使用 HF 推荐日。

## 6. 复核

复核者：`/root`（独立首批准入）、`/root/jan10_independent`（独立终验与书稿读回）

结论：通过

复用三项首批准入、两项明确排除及 04052 版本测试；终验逐项检查 38 个家族的公开日期、精确证据和 Books 处置，并抽检 14 个 arXiv 排除、7 个日期保留和 3 个窗外线索，以及 Seed 官方两页停止边界。确认 SPAR3D 的可用性 release 不等早期技术正文，FuSe 早期 PDF 对象相同却无公开时点证据，Grokking 的旧正文已经有同一数值反侧。回读 Meta-CoT 的旧图归属、VTAB 显著范围、rStar 的两卷及轨迹预算、ElasticZO／EpiCoder 的受限准确写法；Ch23／Ch39 的实际写入及与上下文衔接均通过。没有访问停查范围、重扫宽列表或将未恢复材料计为零。V3 与 Git 差异检查通过，不代替上面的语义复核。
