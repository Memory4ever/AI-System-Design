# 2023-05-03：尾批原件与版本对照

基于 [05-02 当期 CS 公告](https://web.archive.org/web/20230502005320id_/https://arxiv.org/list/cs/new)，12 个约定分类内模型、训练/评估、系统与感知。此页为作者建议，不是独立回执。拟新入选均实读当天完整题摘和下列 v1 对照，待主协调校准。

## 四个 v1 拟补入

- [PAC v1](https://arxiv.org/pdf/2305.00131v1) §§3–4/Tables 1–3：把 RGB 聚类与深度分割相合的对象区域另作像素级约束，帮助抑制伪标签的源域错误，而不依赖人工目标语义标注。Table 1 针对同一 UDA 策略做有无正则成对设置，并跨三种做法和两个域迁移评估；深度有效性、区域语义和置信超参数改变都可能影响结果。拟 `MULTIMODAL-REPRESENTATION`、2+2+2=6，限分割伪标签，传感器缺损和开放模型不外推。
- [Modality-invariant Visual Odometry v1](https://arxiv.org/pdf/2305.00348v1) §§3–4/Table 1、Fig.3：同一个视觉里程计训练阶段随机缺一个输入模态；部署在 Habitat 的 RGB／Depth 缺失用同基线消融。Depth 缺失的 S 从 26.1 到 60.9，和仅 RGB 模型的 59.3 可比；不等于两种都缺还能导航，额外动作先验、MultiMAE 和模拟时序条件不删。拟 `MULTIMODAL-EMBODIED-VLA`、2+2+2=6，非真机或安全证明。
- [Control Variate Sliced Wasserstein Estimators v1](https://arxiv.org/pdf/2305.00402v1) §§3–4/Tables 1–2：用拟合高斯的可积代理控制随机投影的估计方差，不用代理代替原分布；同投影数的点云流程和 SNGAN 图像实测既有受益也有成本。CIFAR10 三次 `L=10` 的无控制/下界控制 FID 21.72±0.37/18.67±0.39，但上界控制 21.71±0.36；增加投影数后差异口径变化。拟 `MULTIMODAL-GENERATIVE-PARADIGMS`、2+2+2=6，不外推到大扩散或所有估计量。
- [CORSD v1](https://arxiv.org/pdf/2305.00918v1) §§2–3/Tables 1–3：把同一网络深浅层关系作为蒸馏信号，类别关系网络由辅助分类器监督；有标准分类、同类关系蒸馏与自蒸馏对照。CIFAR100 各行并非同幅提升；§3 的 ResNet18 个例从 2.6 到 4.3 小时、1.4 到 2.4 GB，不把歧义百分比写成净增幅，也不能把训练开销当推理成本。按[独立尾批](TAIL_INDEPENDENT.md)仅报告有限分类上的代价，2+1+2=5。

代表性排除：[Instruction-ViT v1](https://arxiv.org/pdf/2305.00201v1) Fig.2/§4.3、Table 1 的确有 CLIP 按相似度选类提示并与 VPT 比，但评估围绕四个分类数据集，额外标签语义和视觉模型／提示消费共变；现有对照不能区分“指令学会新任务”和有了更好的类别先验。暂不作指令归纳新例。[A2PM v1](https://arxiv.org/abs/2305.00194v1)精确摘要是语义几何匹配约束既有 matcher 的区域与点，不支撑生成／环境状态更新或基座训练预算的设计变化。[ArK v1](https://arxiv.org/abs/2305.00970v1)题摘具名模型组合，尚无同数据、模型和交互预算下区分记忆角色与管线效果的设计对照，不能据“涌现”收录。[PCG-KT v1](https://arxiv.org/abs/2305.00644v1)是范围内游戏生成的旧技术分类视角，没有改变长期生成机制或证据边界。

## Replace：当窗新信息与旧机制分开

- [GPU min-reg v2](https://arxiv.org/pdf/2303.06855v2) vs [v1](https://arxiv.org/pdf/2303.06855v1)，提请保留为重要修订、不重复评分。v2 §§IV–V/Tables IV–V、Fig.4 新给同 4437 DAG 的组合反证，clustering+RP-reduction 平均 MaxRP/optimal 1.171，叠加 MaxRPi adjustment 反而 1.194。实际编译器还有 register-limited latency 后级，图形负载是相对比例、设备和详尽基准未披露，不推出 GPU kernel/LLM 实际收益。v1 已有 clustering 和优先调度思路，不能重收。拟 `INFER-GPU-MEMORY` 仅报告。
- [MiniALBERT v2](https://arxiv.org/pdf/2210.06425v2) vs [v1](https://arxiv.org/pdf/2210.06425v1)，提请按重要修订只采用普通 GLUE 的对照。v2 Table 1 首次明确添加 ALBERT6/12（同数据/同训练步）、DistilBERTbase 与 TinyBERT 改口径，并改变部分表数；两稿已具备递归共享和逐层蒸馏，连 Table 4 embedding loss 消融也已有。新对照支持“参数共享的附加收益需要同深度/数据预算基线”，不保证相同预训计算、可训练参数非模型大小、未实际测跨任务服务账。拟 `TRAIN-SFT` 仅报告，不读取/纳入非项目领域的试验细节。
- [Multilevel Diffusion v2](https://arxiv.org/pdf/2303.04772v2) vs [v1](https://arxiv.org/pdf/2303.04772v1)，提请作为条件清晰的重要修订。v1 已提出逐级逼近与粗级训练；v2 明列有限维反向过程在路径测度上趋近及 Theorem 13 下的跨分辨率 score 近似，要求一致 Lipschitz 和特定高斯例。只支持分辨率变更下的理论条件，不能代训练中任意网络满足假设的证明、图像质量或在线收益。拟 `MULTIMODAL-GENERATIVE-PARADIGMS` 仅报告，待复核假设与旧版 §本质差别。
- [AccelTran v2](https://arxiv.org/pdf/2302.14705v2) vs [v1](https://arxiv.org/pdf/2302.14705v1)，两份 14 页做实际文本对照，差异不改变 DynaTran、稀疏执行或主要基线；待非作者复核这处代表性排除，不把后来公开日期另算效率机制。
- [ChatVideo v2](https://arxiv.org/pdf/2304.14407v2) vs [v1](https://arxiv.org/pdf/2304.14407v1)：两个表述版本都已有 tracklet 数据库、LLM 转查询与视频 QA。变化集中在背景叙述、tracklet 定义位置和增加引文；没有新的执行对照。不重收。
- [工业 Agent v2](https://arxiv.org/pdf/2304.14721v2) vs [v1](https://arxiv.org/pdf/2304.14721v1)：两稿都已有可执行、任务完成、最少步骤的 50 轮普通任务计数；新版改摘要及限制段表达，没有可比较的新控制策略。v1 是此前已入日的事件，v2 排除，不带入物理操作细节。
- [BM3 v3](https://arxiv.org/pdf/2207.05969v3)与 v2 各 10 页，归一文本主要删除作者旧单位说明，现有 dropout bootstrap、无辅助图及三数据集对比已经公开。 [多角度关系预测 v2](https://arxiv.org/pdf/2301.01664v2)与 v1 各 13 页，核心 KRST 路径表征和三个评估数据集无改变，文本变动小于版式本身。不作为两项新机制。
- [基础模型综述 v3](https://arxiv.org/pdf/2302.09419v3)和 v2 各 99 页，定点读超出排版的部分，v3 增已公开 SAM 简介和分类链接，未新增基础模型机制对照或否定已有观察。[LLM 意识 v2](https://arxiv.org/pdf/2303.07103v2)增加对循环、全局工作空间及统一 agency 的主观概率讨论，并用 GPT-4 叙述替换较早转述；这不是对架构、系统能力或 consciousness 的新受控实验。排除理由不是“综述/哲学一律不收”，而是此次确版变化不支持具体项目判断。

## 日期补证

- [EACL 04-28 入库](https://github.com/acl-org/acl-anthology/blob/62e185d148c00f9c8f2504d30f7b567aa6e775fe/data/xml/2023.findings.xml#L2087)的 paper 183 已包含同标题、摘要、页 2371–2384 与哈希 `b30d1012`；PR #2495 的实际合并是 2023-04-28T21:54:23Z（BJT 04-29）。[05-04 UTC 重入库](https://github.com/acl-org/acl-anthology/blob/f116bb5c74a236f6ac463c15ac6277e13d694e9a/data/xml/2023.findings.xml#L2087)改至 2416–2429 和 `0bfa1f77`。 Wayback 单文 PDF 唯一可见捕获在 [05-06T13:49:16Z](https://web.archive.org/web/20230506134916id_/https://aclanthology.org/2023.findings-eacl.183.pdf)，晚于两版入库。Crossref 的创建/登记为 09-09 与发表字段仅年份，不能定日。只有可读早版 PDF 与公开记录，或官方档能按内容核归属，才重开 2305.00593；现先隔离，不认首公开。
- 同项补查：[IBM 作者机构索引](https://research.ibm.com/publications/reliable-gradient-free-and-likelihood-free-prompt-tuning)实际网页写 `02 May 2023`，页面同时含 `2023-05-02T00:00:00.000Z`，不把日期型午夜当发布时钟。窗前 [Anthology 卷 PDF CDX](https://web.archive.org/cdx/search/cdx?url=aclanthology.org%2F2023.findings-eacl.pdf&from=20230401&to=20230502&output=json&filter=statuscode%3A200)与 [IBM 索引 CDX](https://web.archive.org/cdx/search/cdx?url=research.ibm.com%2Fpublications%2Freliable-gradient-free-and-likelihood-free-prompt-tuning&from=20230401&to=20230502&output=json&filter=statuscode%3A200)均无 200 捕获，不能排除 04-28 后更早实际可读。恢复条件不变；IBM 页面缓存 `/tmp/asd-may01-10/0502/ibm-00593.html`。
- 同项另核实际发布记录：[PR 的公开预览通知](https://github.com/acl-org/acl-anthology/pull/2495#issuecomment-1523944435)于 04-26 19:37:44Z 宣告构建成功并指到具体 Findings 卷的预览页；[04-28 审阅](https://github.com/acl-org/acl-anthology/pull/2495#pullrequestreview-1406368590)确认有已上传卷，但未逐一指明本论文 PDF 是否外部可读。该预览卷、单篇页和 PDF 三个精确地址现均 404，04-26～05-02 CDX 返回空；合并 SHA 的 [GitHub deployments 查询](https://api.github.com/repos/acl-org/acl-anthology/deployments?sha=62e185d148c00f9c8f2504d30f7b567aa6e775fe)也未给部署记录。预览把早稿信号变强，但还缺可核的早版正文或具体 PDF 的公开日志，保留隔离。
- [POUF 正式 PMLR](https://proceedings.mlr.press/v202/tanwisuth23a.html)列 07-23～29，不能构成更早公开障碍；只采用 05-02 公告同家族的 v1 正文。
- ChatGLM-6B 368 个可达提交和 ERNIE `legacy/*` 512 个可达提交按 committer UTC epoch `[1682956800,1683043200)` 实测 0；仍未补到机构同期完整 Research 目录。

## 已恢复的 ICLR 早稿实体

- Consolidator：由 [ICLR 官方 poster 11225](https://iclr.cc/virtual/2023/poster/11225)反查 [03-14 21:46:11Z 的 OpenReview PDF 实体](https://web.archive.org/web/20230314214611id_/https://openreview.net/pdf?id=J_Cja7cpgW)，实读 17 页，标题作者与 [2305.00603v1](https://arxiv.org/pdf/2305.00603v1)一致。旧正文 §§3–4 已有分组连接、适配→存储再加载→推理的两次合并，Table 1 同有 0.35% 和 76.53。两份 17 页文本的显著词差仅提取/排版类，关键表和命题人工核对；早稿实体证明核心正文最迟 03-15 BJT 可公开获得，不认具体首发日。建议不重收本日论文 v1，待非作者核准。
- PEDA：由 [ICLR 官方 poster 11257](https://iclr.cc/virtual/2023/poster/11257)反查 [03-14 21:44:13Z OpenReview PDF 原体](https://web.archive.org/web/20230314214413id_/https://openreview.net/pdf?id=Ki4ocDm364)，实际 18 页，题名作者与 [2305.00567v1](https://arxiv.org/pdf/2305.00567v1)一致。本窗所筛的偏好/return 条件、Decision Transformer 离线框架和 Pareto 对照均已公开；两个 18 页原件 NFKC 文本对比约 0.992，定位关键主张后未见新评测或机制。只追最迟公开日，不重新定早稿首发；建议当前去重。
- SSL ViT：[官方 poster 11292](https://iclr.cc/virtual/2023/poster/11292)反查 [01-25 06:55:54Z OpenReview 匿名 PDF](https://web.archive.org/web/20230125065554id_/https://openreview.net/pdf?id=azCKuYyS74)实读 16 页，同题且已有 CL/MIM 的频率、层与混合核心。另实取 [03-15 03:26:59Z OpenReview PDF](https://web.archive.org/web/20230315032659id_/http://openreview.net/pdf?id=azCKuYyS74)，是同作者的 19 页 ICLR 稿，与 [2305.00729v1](https://arxiv.org/pdf/2305.00729v1)重点段落一致。1 月稿之后新增的附录 C/D/E/F/H 相关多模型复查、MoCo 限制局部注意的 linear probe／finetune 反侧、3,528 token t-SNE 与 beyond ImageNet 的说明在 3 月实体已可见。两份 19 页的 NFKC 词归一相似度约 0.998 仅作定位；抽取器略过个别图字，不称图件全等。建议不把 5 月 arXiv 记作新机制或重要修订，待非作者核准。
