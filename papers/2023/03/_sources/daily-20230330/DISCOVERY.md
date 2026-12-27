# 2023-03-30 Daily：发现与准入停点

北京 2023-03-29 00:00 至 03-30 00:00；UTC `[03-28 16:00,03-29 16:00)`。作者只按当窗恢复。

- [UTC 03-29 的 CDX 首段](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230329&to=20230329&output=json&filter=statuscode:200&limit=10)加 Availability 定位实际[01:04:57Z 回放](https://web.archive.org/web/20230329010457id_/https://arxiv.org/list/cs/new)（SHA-256 `2647574bbc49fe2308cd1cd5b1393325e2650f3a2bee65cd64bd264bd1f58ca3`）和[05:43:22Z 回放](https://web.archive.org/web/20230329054322id_/https://arxiv.org/list/cs/new)（SHA-256 `65f4035b2982b66c599cb8f4a3b88ef80ea9f1488c7bf7329c822efb443ac101`）。正文公告头与三节均 Wed 29 Mar；一页 570 原始条目，New #1–319、Cross #320–361、Replace #362–570。
- 两份回放的 570 个位置与 arXiv ID 有序序列相同，正文 SHA 不同并不意味着原榜换日；不将此检查宣称为逐篇证据审查。[DataCite 精确 UTC 窗](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-03-28T16%3A00%3A00Z+TO+2023-03-29T15%3A59%3A59.999Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)首次超时、再按同一范围补齐第 1–3 页 300/300/158，758 唯一 DOI。登记补 v1 发现和日期，不代替 Replace。
- 在约定分类的模型/系统方向做注意力、表示、个性化适配、持续学习、普通智能体反馈、生成及其评价等主题题名查漏。只读相关候选和边界所需完整题摘；不逐查宽榜、临床领域或受限操作。

## 首发候选与分层排除

| 位置和精确版 | 旧约束 → 实际新依据 → 值得核验的设计 |
| --- | --- |
| #6 [Robustness of Utilizing Feedback](https://arxiv.org/abs/2303.15453v1) | 可查询老师帮助的策略易依赖上线持续反馈 → 同一目标导航用混合有/无反馈训练 → 核老师失联时的基线、询问成本和不带物理安全保证。 |
| #17 [SMKD](https://arxiv.org/abs/2303.15466v1) | 同图 mask 恢复和仅实例级蒸馏难利用少量类标 → 跨同类图片的类别与 patch token 蒸馏 → 核额外标签/任务数据、崩溃和新类泛化。 |
| #29 [HA-Fedformer](https://arxiv.org/abs/2303.15486v1) | 联邦多模态通常假设客户端各有全部模态 → 单模态客户端、分层 encoder/decoder 聚合 → 核跨模态对齐与非 IID 控制，不由不传原数据推出形式隐私。 |
| #55 [CP-ViT](https://arxiv.org/abs/2303.15569v1) | 固定稀疏邻域难在低连接数中传播全局信息 → 稀疏核/边缘拓扑重构注意力通信 → 只核自然图像的稀疏表征与实际计算，不读医学专项。 |
| #61 [EXPRES](https://arxiv.org/abs/2303.15591v1) | 冻结骨干只插输入提示限制读出和控制点 → 可学习 output tokens 与块内 residual prompts → 核 prompt 长度、相同 PEFT 预算和训练/推理额外开销。 |
| #73 [ChatGPT Factual Inconsistency Evaluation](https://arxiv.org/abs/2303.15621v1) | 摘要事实性上的二分类、排序、严重度不能按一个总分互代 → 零样本分级计量并报告错推理反侧 → 核人评和 prompt 依赖，不认证 LLM 判断可靠。 |
| #82 [StyleDiffusion](https://arxiv.org/abs/2303.15649v1) | 编辑反演改一处会扰动非目标区域 → 主要调 cross-attention 值输入并约束空间注意力 → 分别验受控区域、非目标保真和迭代开销。 |
| #94 [DisWOT](https://arxiv.org/abs/2303.15678v1) | 普通训练最优学生不等于给定教师下最好蒸馏学生 → 用初始化时特征和样本关系相似度作筛选代理 → 核检索预算、代理与最终蒸馏开销，勿把搜索速度当训练/推理净速。 |
| #102 [Multilingual Fairness Evaluation](https://arxiv.org/abs/2303.15697v1) | 只给单语平等差会遮住跨语差与去偏质量损失 → 明确分量，另对比学习去偏 → 核敏感属性基线、语言组构成和任务质量与公平的反侧。 |
| #112 [Explicit Planning for Logical Reasoning](https://arxiv.org/abs/2303.15714v1) | 逐步贪心推理有局部选择累积问题 → 在纯逻辑问答用语言模型显式 look-ahead → 比较消融、计算预算与正确性，不外推自主工具工作流。 |
| #132 [qEUBO](https://arxiv.org/abs/2303.15746v1) | 成对偏好不直接观测潜在效用，标准 BO acquisition 可停在有偏选择 → 对可选组内决策者偏好的期望效用与反例 → 核一步最优的观察噪声假设与渐近条件，不等 RLHF 训练推荐。 |
| #144 [Ecosystem Graphs](https://arxiv.org/abs/2303.15772v1) | 单模型 card 未表达数据、模型到应用的上游暴露 → 有类型的依赖及资产级元数据 → 核可溯源/审计边界，不用图中缺边证明无依赖。[Stanford CRFM 署 03-29 的作者博文](https://crfm.stanford.edu/2023/03/29/ecosystem-graphs.html)明确链同一论文，另有[同窗项目页](https://web.archive.org/web/20230329034517id_/https://crfm.stanford.edu/ecosystem-graphs/)实际标题。03-16 只是统计截点，不是公开日；北京窗口以实际 arXiv 公告为主，博客链接不另计家族。 |
| #149 [HOICLIP](https://arxiv.org/abs/2303.15786v1) | CLIP 的图级表征难直接表示人—物的局部动词关系 → 交互解码、动词表征及全图先验分别读出 → 核对动词与人/物定位不要混成整体 mAP。 |
| #151 [KERM](https://arxiv.org/abs/2303.15796v1) | 普通室内导航候选图像特征不足以补对象关系 → 按局部区域检索事实，再按历史和指令聚合 → 核正确上下文与检索耗费，不以仿真准确率背书安全。 |
| #156 [Kernel Interpolation Generalizes Poorly](https://arxiv.org/abs/2303.15809v1) | 插值的训练误差为零不推出测试泛化 → 一类核回归插值误差下界 → 核条件、噪声/域/架构边界，不能推全部过参数化网络失败。 |
| #196 [Projected Latent Distillation](https://arxiv.org/abs/2303.15888v1) | 边缘设备独训后不能汇总原数据 → 中央用潜空间投影作双蒸馏 → 核极少数据时的教师传输量、长期遗忘与任务重叠；非隐私保证。 |
| #231 [MSc-iNCD](https://arxiv.org/abs/2303.15975v1) | 增量类别发现常借标签或太短学习序列 → 持续无标签加冻结预训练基线重估复杂法 → 核是否按同先验、长分段、未知类数公平比较。 |
| #260 [Unmasked Teacher](https://arxiv.org/abs/2303.16058v1) | 视频低层重建与跨模态语义对齐不一定互补 → 仅对可见的高信息 token 学冻结图像老师，分期增加交互 → 核语义选择与预算匹配、图像先验遗漏时间信息的反侧。 |
| #270 [LinK](https://arxiv.org/abs/2303.16094v1) | 三维稀疏数据扩大感受野立方涨成本 → 非空体素生成权重并复用交叠块聚合 → 核通用算子是否有独立复用价值、真实稀疏度与 kernel 成本。 |
| #277 [Variational Text-to-Image](https://arxiv.org/abs/2303.16105v1) | 缺配对图像文字常以伪标题作单点标签 → 对条件文本嵌入拟合近似后验 → 核样本分布相对于单点对齐、教师与 held-out 语义评价边界。 |
| #285 [Cross-Task Inconsistency](https://arxiv.org/abs/2303.16133v1) | 各任务高准确率不证明跨任务互相同意 → 同一语义最小扰动跨模态任务并排序一致性，加辅助秩损失 → 核一致性与准确率分别改善何处，不能将一致当正确。 |
| #308 [Visual CoT Diffusion](https://arxiv.org/abs/2303.16187v1) | 无条件生成难使用条件网络丰富语义 → 先采样语义 embedding 再条件图像采样并边缘化 → 核两个生成阶段的成本和中间分布覆盖，不把隐变量称为忠实推理链。 |
| #313 [SparseNeRF](https://arxiv.org/abs/2303.16196v1) | 弱深度估计不可靠却可能维持局部序 → 用 patch 内序和连续性替绝对深度 → 核标定误差、视图稀少和真实几何的证据边界。 |
| #315 [LLaMA-Adapter](https://arxiv.org/abs/2303.16199v1) | 窗前已公开基本机制，**只送当窗新增论文证据**：作者 [03-20 实际仓](https://web.archive.org/web/20230320155856id_/https://github.com/ZrrSkywalker/LLaMA-Adapter)已有 Zero Attention、52K 训练人口、推断示例和具名权重入口；[03-25 原仓](https://web.archive.org/web/20230325064905id_/https://github.com/ZrrSkywalker/LLaMA-Adapter)还明列 1.2M 参数/50 分钟。同窗 [03-29 原仓](https://web.archive.org/web/20230329054213id_/https://github.com/ZrrSkywalker/LLaMA-Adapter)才见精确论文链接（限已读的三个回放，不断言此前从未公开正文）。[论文 §5.3/Tables 4–5/Fig.5](https://arxiv.org/pdf/2303.16199v1#page=8)有具名定量差额：ScienceQA 验证入 10/20/30 层为 55.95/73.36/83.85（参数也变），零初始化注意与随机初始为 84.04/40.77。旧 README 的样例不是该受控对照。只审协议与局部反侧，不重称机制首发，不以本个任务保证冻结底座能力保留。03-25 回放直接指向树 `3e7c3ee78d418592accf53e1116d52ef692f2123`；现读该树具名模型路径 404/503，不给旧版实现逐行背书，不下载权重。 |
| #319 [Diffusion Classifier](https://arxiv.org/abs/2303.16203v1) | 生成网络只被当采样器 → 把固定扩散模型的标签条件重构评分当分类读口并测试关系推理 → 和窗外近邻 Imagen 的工作分开验证，区分近似打分、模型成本和精确似然。 |
| #330 [Speech De-warping Pretraining](https://arxiv.org/abs/2303.15669v1) | 少语种缺配对转录 → 以变形 mel 恢复学习时序对齐、再用少量配对 TTS → 仅核普通语音表征与数据效率，不生成声线、不采音乐样本。 |

分层排除：#71 [Typhoon](https://arxiv.org/abs/2303.15619v1)新增梯度导引 mask 但题摘只称一项 MRPC 与常规 whole-word 接近，暂留为可改变边界的抽检而非性能改进；#133 [TabRet](https://arxiv.org/abs/2303.15747v1)表示入口对未见表格列有机制线索，但现题摘只有公共健康调查和医疗分类，先由非作者判断其通用模型贡献是否能脱离已暂停的应用证据，不采用医疗结论。#238 [视频摘要蒸馏](https://arxiv.org/abs/2303.15993v1)任务级教师组合与秩相关提升不足以证明新的跨模态/基础模型机制；#91 结肠镜视频领域题名足以排除。明显受限的操作性项目不进入正文或复核任务。

## Replace 定点停点

已取下列相邻版本的确版原件。只按实际差异送独立校准：

- 拟入 #437 [LPT v2 表 16/21](https://arxiv.org/pdf/2210.01033v2#page=19)：v1 已有共享/分组提示与 `K=6` 消融，均不重收。新增同 ImageNet-21K ViT-B 同训练分割的六个 OOD 切片，ObjectNet 8.22 对 VPT 8.03，接近的低绝对分不能称稳健。表 21 另把同底座入多任务全调的 Places-LT 40.45% 与 LPT 50.10% 对照，CIFAR100-LT IF200 是另一任务；同底座不等相同目标/训练步骤。
- #445 [ERNIE-ViLG 2.0 v2 Table 3、Appendix C.1/D.2](https://arxiv.org/pdf/2210.15257v2#page=13)经独立复核纳入：v2 Fig.10 的收敛曲线已是 v1 Fig.6，v1 的 6.75 为本法、同表的 7.23 为 Parti；v2 才把本法的 7.23（无 rerank）与 6.75（4 选）单列。3.5B 单专家对应 8.07/7.62；Fig.11 比同 400M/1B/2B 样本预算的一专家比较。不把模型大小、专家切分、知识数据或 rerank 全差归于一个因素，生成更多候选另计成本。此结论修正发现阶段把旧表 7.23 误归本法的读法。
- 拟入 #488 [AQuaSurF v2 Table 2](https://arxiv.org/pdf/2301.05785v2#page=9)：旧版已给 MobileViTv2-0.5 的 ImageNet 搜索、CIFAR 结果；v2 新增转到 ImageNet ResNet-50 的多路激活，三次实验中位，最高 .7776 对 ReLU .7660，另有 .7635 低于 ReLU。候选已由前端筛选，不证明替代激活在所有任务或硬件更好；Fisher/前向代理、实际网格训练和部署算子成本分开。
- 具影响性待核排除：#410 [XR 加速器 v3](https://arxiv.org/pdf/2206.06780v3)相邻稿的方法和模拟设置定位，未见新的主张，待定点读数；#452 [PromptCap v3](https://arxiv.org/pdf/2211.09699v3)上一日已处理的下游 Flan-vs-GPT-3 对照未改变；#480 [Cap4Video v3](https://arxiv.org/pdf/2301.00184v3)、#501 [AdapterSoup v3](https://arxiv.org/pdf/2302.07027v3)、#533 [TIFA v2](https://arxiv.org/pdf/2303.11897v2)、#541 [LVLM 校准 v2](https://arxiv.org/pdf/2303.12748v2)、#551 [Fantasia3D v2](https://arxiv.org/pdf/2303.13873v2)、#566 [Role-Players v2](https://arxiv.org/pdf/2303.15078v2)，已从作者确版首轮对比核心结论，未据措辞及表图重排直接收，仍需按影响性复核。#537 [SUPMER/SUMMER v2](https://arxiv.org/pdf/2303.12314v2#page=8)改题名和方法缩写，元梯度、课程、任务增广及五 seed 的表 1/表 3 数值不变；正式排除以前只检查未保留部分是否改变适用限制，不重算旧方法。
- #540 Sparks v3 的版本位置明确；只处理能够安全定界的非操作性评价修订信号，不读或转交受限章节，不以页数或版本标题替实质差额，也不重复首发。

[最终独立回执](FINAL_INDEPENDENT.md)裁定 #410 由拟排除改为采用 v3 的模拟区间纠正，其他确版处置以日报 §3～5 和回执为准。#133 只有通用机制线索而未恢复早公开日及可用普通任务对照，作为终态保留，不用医疗人口证据补足。

## 每日机构切片

- [OpenAI Research 同窗回放](https://web.archive.org/web/20230328233816id_/https://openai.com/research)实为 Research index、RSS 1492 项裁窗 0；[Anthropic Research 同窗回放](https://web.archive.org/web/20230329065636id_/https://www.anthropic.com/research/)可读 Research 标头，皆非确定日级目录。
- [Google Atom 定窗](https://blog.research.google/feeds/posts/default?published-min=2023-03-28T16%3A00%3A00Z&published-max=2023-03-29T16%3A00%3A00Z&max-results=50)实返 [DP 图像迁移学习博文](https://research.google/blog/leveraging-transfer-learning-for-large-scale-differentially-private-image-classification/)一项，原 `2023-03-28T11:26:00.000-07:00` 即北京 03-29 02:26。所链论文 [2205.02973](https://arxiv.org/abs/2205.02973v1) 与 [2211.13403](https://arxiv.org/abs/2211.13403v1)在 2022 已公开，不能重复入论文。[同路径历史 API](https://api.github.com/repos/google-research/google-research/commits?path=dp_transfer&until=2023-03-29T15:59:59Z&per_page=100)早试 403，复取 200 两条，及[官方路径历史页](https://github.com/google-research/google-research/commits/master/dp_transfer/)同身份。[UTC 02-03 4Z 原件](https://data.gharchive.org/2023-02-03-4.json.gz)的公开 push `26844067035` 为 `2023-02-03T04:42:34Z`，目标是官方 `refs/heads/master` 的 [`c9a92f8`](https://github.com/google-research/google-research/commit/c9a92f82380ebc7964e6e3e4a26a89414d8b45dc)，对应目录加入而非 2 月邮件单边时间。本窗 [`1d4d2f1` patch](https://github.com/google-research/google-research/commit/1d4d2f1aa6f2883a790d2ae46a6ee8ab150d8f31.patch)只读 `dp_transfer/` 16 个路径，所有变化皆 2022→2023 版权头，无实现差额。故本窗博客、旧论文和旧代码分账，不计 artifact 首发或更新；不改此前其他日报。Google Pubs（03-31）和 DeepMind（03-27）近邻均在窗外。
- Meta Newsroom 实返一条民主治理政策新闻（题名直接排出主线），FAIR Research 近邻 03-25 窗外。智谱及 ERNIE 旧仓同窗均给 API 限额（不代零）；逐日独立不复用邻窗后来恢复为 200 的响应。Seed 实取 US/CN 四类 11/0/0/0 与 0/0/0/0，均第一/终页，本窗无日期标签；不等历史全覆盖。
- 具名 Qwen 04-11、Moonshot 2023-04、MiMo 2025 仅项目范围不适用。DeepSeek 历史入口定位超时；MiniMax 中文回放近邻只到 2026，英文定位超时。腾讯混元暂停、未访问。
