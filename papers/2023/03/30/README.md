# Daily Research — 2023-03-30

**规范：** V3
**窗口：** 2023-03-29 ～ 2023-03-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:41:45+08:00

## 1. 结论

实际恢复同期 570 条三段公告与 758 个唯一登记 DOI，两者均非候选数。独立验收确版 30 家族：25 个首发、LLaMA-Adapter 的本窗论文新增消融和四项重要更版。相同部件的代理、实际墙钟和下游质量不能互代；不同评价切片也不可用平均排名覆盖。Google 博文链接的论文和可证已公开的代码不重收。8 项已有覆盖，22 项仅报告，无 Books 写入；机构档案缺口及具名版本信号按 §5 隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [同窗 Research 回放](https://web.archive.org/web/20230328233816id_/https://openai.com/research)实为入口；[News RSS](https://openai.com/news/rss.xml) 1492 项裁窗 0 | 受阻 | 新闻不代研究发布目录 |
| SRC-ANTHROPIC | [同窗 Research](https://web.archive.org/web/20230329065636id_/https://www.anthropic.com/research/)实取标题和可见内容 | 受阻 | 没有可定当窗日期的研究清单 |
| SRC-GOOGLE-AI | [Atom 精确窗](https://blog.research.google/feeds/posts/default?published-min=2023-03-28T16%3A00%3A00Z&published-max=2023-03-29T16%3A00%3A00Z&max-results=50)一篇 DP 迁移学习介绍：论文 2022，代码[原公开推送](https://data.gharchive.org/2023-02-03-4.json.gz)为 02-03，当窗 [patch](https://github.com/google-research/google-research/commit/1d4d2f1aa6f2883a790d2ae46a6ee8ab150d8f31.patch)只改该目录版权头 | 受阻 | Pubs/DeepMind 近邻仍窗外；需日期化 Research 目录 |
| SRC-META-AI | [Newsroom 窗内](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-28T16:00:00&before=2023-03-29T15:59:59&per_page=100&_fields=link,date_gmt,title)实返一条民主治理政策新闻，领域范围外；FAIR 近邻 03-25 | 受阻 | 新闻不互代 FAIR 发布目录 |
| SRC-QWEN | [具名首发](https://home.alibabagroup.com/en-US/document-1582482069362049024) 04-11 | 不适用 | 仅通义千问线路 |
| SRC-DEEPSEEK | [历史域](https://archive.org/wayback/available?url=http%3A%2F%2Fdeepseek.com%2F&timestamp=20230329080000)同窗定位超时 | 受阻 | 需具名可定日材料或同期 Research |
| SRC-MOONSHOT | [发行人披露](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2) 2023-04 成立 | 不适用 | 仅 Kimi/Moonshot |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅用户恢复后重开 |
| SRC-ZAI | [ChatGLM-6B](https://api.github.com/repos/THUDM/ChatGLM-6B/commits?since=2023-03-28T16:00:00Z&until=2023-03-29T15:59:59Z&per_page=100)当窗实际限额，Research 最近定位 2026 | 受阻 | 限额不是零结果；需当窗具名同版发布或原 PR |
| SRC-BYTEDANCE-SEED | [2023 回填](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true) US/CN × 类 1–4 为 11/0/0/0、0/0/0/0，均成功终页，标签没有本窗一项 | 已检查 | 限按地区的回填切片，不替完整历史 |
| SRC-BAIDU-ERNIE | [官方仓当窗](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-03-28T16:00:00Z&until=2023-03-29T15:59:59Z&per_page=100)实际限额；技术 Blog 近邻 2025 | 受阻 | 缺可定日的同期具名工件或目录；arXiv 的 ViLG v2 独立判断 |
| SRC-XIAOMI-MIMO | [具名官方项目](https://github.com/XiaomiMiMo/MiMo)为 2025 | 不适用 | 仅 MiMo 路线 |
| SRC-MINIMAX | [中文](https://www.minimaxi.com/blog)近邻在 2026，[英文](https://www.minimax.io/blog)定位超时 | 受阻 | 需同期具名材料 |
| SRC-ARXIV | [01:04:57Z 原件](https://web.archive.org/web/20230329010457id_/https://arxiv.org/list/cs/new)和[另一正文](https://web.archive.org/web/20230329054322id_/https://arxiv.org/list/cs/new)页头 Wed 29 Mar；New #1–319/Cross #320–361/Replace #362–570；主题和抽检见[发现](../_sources/daily-20230330/DISCOVERY.md)及[独立回执](../_sources/daily-20230330/FINAL_INDEPENDENT.md) | 已检查 | §5 仅列具名未采用的版本或日期信号 |
| SRC-STANFORD-CRFM | [署 03-29 的 Ecosystem Graphs 博文](https://crfm.stanford.edu/2023/03/29/ecosystem-graphs.html)定点读回，同一 arXiv 家族 | 已检查 | 统计截点不等公开日，博客与论文不重复计 |
| 表外：[LLaMA-Adapter 作者仓](https://github.com/OpenGVLab/LLaMA-Adapter) | 定点复取 [03-20](https://web.archive.org/web/20230320155856id_/https://github.com/ZrrSkywalker/LLaMA-Adapter)、[03-25](https://web.archive.org/web/20230325064905id_/https://github.com/ZrrSkywalker/LLaMA-Adapter) 的早公开机制与 [03-29](https://web.archive.org/web/20230329054213id_/https://github.com/ZrrSkywalker/LLaMA-Adapter) 的论文链接 | 已检查 | 只判本窗新论文对照，早仓精确树的实现未逐行核、权重未下载 |
| 补检：[DataCite](https://api.datacite.org/dois) | 同一完整 UTC 窗超时后补齐三页 300/300/158，758 唯一 DOI | 已检查 | 仅 v1 日期补检，不代历史 Replace |

## 3. 候选与判断

下列为已独立复核的证据与 Books 处置，见 §6。事件以[同期三段公告及确版](../_sources/daily-20230330/DISCOVERY.md)定位，不按提交日期或新页面的时钟重新归属。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Robustness of Utilizing Feedback v1](https://arxiv.org/pdf/2303.15453v1#page=1) | 2023-03-29 | 用训练时部分可用的外部提示抑制运行时无条件依赖；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#动作可以先为取证服务) |
| [SMKD v1](https://arxiv.org/pdf/2303.15466v1#page=7) | 2023-03-29 | 用有限类别标签约束跨图 patch/全局蒸馏，而不等同同例重建；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测图像标签和骨干 |
| [HA-Fedformer v1](https://arxiv.org/pdf/2303.15486v1#page=7) | 2023-03-29 | 单模态客户端与多模态消费者分开评价，服务端按 encoder/decoder 分路聚合；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测模态、联邦划分与数据分布 |
| [CP-ViT v1](https://arxiv.org/pdf/2303.15569v1#page=9) | 2023-03-29 | 视觉注意力从全连接改成可选核心/边缘图，连接率不等内核速度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视觉拓扑和搜索预算 |
| [EXPRES v1](https://arxiv.org/pdf/2303.15591v1#page=7) | 2023-03-29 | 区分仅在输入加提示、块中改变提示交互和把提示当输出读口；2 + 1 + 2 = 5 | 标准完成 | 仅报告：冻结视觉骨干的具体适配路线 |
| [ChatGPT Factual Inconsistency Evaluation v1](https://arxiv.org/pdf/2303.15621v1#page=7) | 2023-03-29 | 同一摘要的二分类、排序和等级回归不能用一个人评相关数替代；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#scorer-不是绝对真相) |
| [StyleDiffusion v1](https://arxiv.org/pdf/2303.15649v1#page=6) | 2023-03-29 | 编辑与原结构/非编辑区域保留分开约束和评价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部编辑、反演与读出代价 |
| [DisWOT v1](https://arxiv.org/pdf/2303.15678v1#page=7) | 2023-03-29 | 在指定教师和学生预算下用初始化关系选择待蒸馏结构；2 + 1 + 2 = 5 | 标准完成 | 仅报告：架构搜索代理不替代最终质量 |
| [Multilingual Fairness Evaluation v1](https://arxiv.org/pdf/2303.15697v1#page=13) | 2023-03-29 | 语内差异、跨语差异、处理后性能及质量退化分账；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布) |
| [Explicit Planning for Logical Reasoning v1](https://arxiv.org/pdf/2303.15714v1#page=7) | 2023-03-29 | 把候选前瞻和核验器作为两次可单独失败的判断；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md#学习到的-transition-只能验证候选不能提交环境事实) |
| [qEUBO v1](https://arxiv.org/pdf/2303.15746v1#page=5) | 2023-03-29 | 给偏好问询的批内选择目标及标准 acquisition 可能停滞的反例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限贝叶斯问询假设，不作 RLHF 优化器选择 |
| [Ecosystem Graphs v1](https://arxiv.org/pdf/2303.15772v1#page=10) | 2023-03-29 | 把单卡片无法表达的数据—模型—应用风险证据绑到有类型的依赖边；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-MODEL-REGISTRY` [Ch59](../../../../books/part-06-ai-infrastructure/59-model-registry.md#registry-的逻辑模型) |
| [HOICLIP v1](https://arxiv.org/pdf/2303.15786v1#page=7) | 2023-03-29 | 图像整体匹配和人物—物品之间的动作关系需要不同读出；2 + 1 + 2 = 5 | 标准完成 | 仅报告：普通人—物图级/局部表示对照，不取素材 |
| [KERM v1](https://arxiv.org/pdf/2303.15796v1#page=8) | 2023-03-29 | 区分区域视觉观察、检索事实及历史中真正能用于规划的信息；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#动作可以先为取证服务) |
| [Kernel Interpolation v1](https://arxiv.org/pdf/2303.15809v1#page=5) | 2023-03-29 | 零训练误差不排除有噪声时核模型预测风险收敛慢；2 + 2 + 2 = 6 | 标准完成 | 仅报告：定理依特定核谱和噪声，不泛化全部网络 |
| [Projected Latent Distillation v1](https://arxiv.org/pdf/2303.15888v1#page=8) | 2023-03-29 | 从无需旧样例与教师交互分开，使用投影特征联合蒸馏独立的本地模型；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限采样支持和教师/放置成本 |
| [MSc-iNCD v1](https://arxiv.org/pdf/2303.15975v1#page=6) | 2023-03-29 | 把长期无标签发现任务和任务联合可见的参照分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：增量协议及已知任务/支持集限制 |
| [Unmasked Teacher v1](https://arxiv.org/pdf/2303.16058v1#page=5) | 2023-03-29 | 视频学生只消费可见 token 及冻结图像老师，而非重建所有像素；2 + 2 + 2 = 6 | 标准完成 | 仅报告：视频-文本训练和冻结老师成本 |
| [LinK v1](https://arxiv.org/pdf/2303.16094v1#page=8) | 2023-03-29 | 以稀疏聚合复用扩感受野的计算，不把更大核写成相对小核净加速；2 + 2 + 2 = 6 | 标准完成 | 仅报告：稀疏三维任务及已测算子工作点 |
| [Variational Text-to-Image v1](https://arxiv.org/pdf/2303.16105v1#page=6) | 2023-03-29 | 把未知标题条件由一个伪标签改为可受控的文本嵌入分布；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限配对条件的图文训练实例 |
| [Cross-Task Inconsistency v1](https://arxiv.org/pdf/2303.16133v1#page=7) | 2023-03-29 | 同一语义反事实的跨任务排序一致性与各任务正确率分账；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布) |
| [Visual CoT Diffusion v1](https://arxiv.org/pdf/2303.16187v1#page=5) | 2023-03-29 | 先生成中间语义条件再生成高维像素，另验两次生成的成本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：图像分层生成，不认证忠实思维链 |
| [SparseNeRF v1](https://arxiv.org/pdf/2303.16196v1#page=8) | 2023-03-29 | 不可靠弱深度仍可提供局部顺序，但不等于绝对米制标定；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限稀视图几何约束 |
| [LLaMA-Adapter v1：当窗新增控制实验](https://arxiv.org/pdf/2303.16199v1#page=8) | 2023-03-29 | 本窗新增论文证据（同家族重要修订，不是 arXiv Replace）：只收新增插层与初始化消融；不重复评分 | 深入完成 | 已有覆盖：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#从输入控制到潜在中间目标) |
| [Diffusion Classifier v1](https://arxiv.org/pdf/2303.16203v1#page=5) | 2023-03-29 | 固定生成器的噪声条件误差可作为有限标签读口，未必优于判别式对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：代理条件评分与代价；后续版独立处理 |
| [Speech De-warping v1](https://arxiv.org/pdf/2303.15669v1#page=4) | 2023-03-29 | 少配对下学习非线性时序对应，不将声学距离等同语义正确；2 + 1 + 2 = 5 | 标准完成 | 仅报告：普通语音表示与有限配对资源 |
| [XR 加速器 v3](https://arxiv.org/pdf/2206.06780v3#page=4) | 2023-03-29 | 重要修订：模拟能耗倍率和已测吞吐工作点的边界更正；不重复评分 | 深入完成 | 仅报告：限定旧节点与视觉工作负载的模拟纠正 |
| [LPT v2](https://arxiv.org/pdf/2210.01033v2#page=19) | 2023-03-29 | 重要修订：新增同底座的域外与多任务对照；不重复评分 | 深入完成 | 仅报告：长尾视觉分类的新评价人口 |
| [ERNIE-ViLG 2.0 v2](https://arxiv.org/pdf/2210.15257v2#page=13) | 2023-03-29 | 重要修订：新增规模、训练样本和候选重排分项；不重复评分 | 深入完成 | 仅报告：作者图像扩散与候选范围，不取素材 |
| [AQuaSurF v2](https://arxiv.org/pdf/2301.05785v2#page=9) | 2023-03-29 | 重要修订：给搜索到的激活函数在另一骨干/数据组合的迁移和反例；不重复评分 | 深入完成 | 仅报告：候选筛选与实跑训练成本分开 |

## 4. 证据与知识整合

### [Robustness of Utilizing Feedback v1](https://arxiv.org/pdf/2303.15453v1#page=1)

§II–III 把向老师询问视为取得额外观察，PPO 训练中按 episode 调整老师在场率。Table I 的 AI2-THOR ObjectNav 在测试无老师、未见物体时，Baseline/Semi-25/Semi-75 的成功率为 13.0/13.3/18.5%，但已见物体 35.2/40.6/33.9%，不存在统一比例最优。老师给的是模拟器的目标分割，部署获证能力、询问开销与真实控制须另验。Ch26 已分证据不足、取得观察与执行。

### [SMKD v1](https://arxiv.org/pdf/2303.15466v1#page=7)

§3.2–3.4 先自监督，再允许同类不同样本的全局 token 和局部 patch 配对蒸馏，保留标签所提供的匹配资格。mini-ImageNet Table 5 同名 ViT-S/21M 的 HCT 与本法分别为 1-shot 71.27→74.28、5-shot 84.68→88.82；他法数值引自作者，非同样本或复跑。Table 4 的 8×RTX 3090 两方案阶段/epoch 不同，多视角、标签与训练时钟不归为 patch 机制净效。

### [HA-Fedformer v1](https://arxiv.org/pdf/2303.15486v1#page=7)

§3.2–4 分别处理单模态本地监督、编码器聚合和服务端跨模态解码器，不要求每客户端有所有输入。Table 1 CMU-MOSEI 单模态客户端下，FedMSplit 与完整方法的 Acc7 为 43.8/48.6，MAE .702/.638；简化版 Acc7 49.1 更高而 Acc2 78.5 低于完整版 79.1。哪种模态可见、聚合轮、客户端异质性和最终接收端输入必须分开；不传原记录不等同形式隐私或已知通信净利。

### [CP-ViT v1](https://arxiv.org/pdf/2303.15569v1#page=9)

§3–4 将图像 patch 注意力从全连接改成稠密核心及较稀疏外围，控制边比例而非直接缩小 patch 数。Table 3 CIFAR-100 微调 ViT-S 的连接比/准确率为 100%/91.10%，(110,90) 为 88.96%/91.32%，(130,120) 为 87.50%/91.11%。选择甜点本身需要搜索；稀疏算子格式、不规则内存和填充成本未由连接比验证，不外推 LLM 或采用医疗切片。

### [EXPRES v1](https://arxiv.org/pdf/2303.15591v1#page=7)

§3.3 用跨层传播的 prompt token 聚合作输出，对每层指定中间交互附加可训练残差；与每层直接替换 VPT-deep 提示不同。Table 1 VTAB-1k 同 ImageNet-21K ViT-B/16，三类均值中 natural 78.48/79.7、structured 54.98/55.0（VPT-deep/本法）；两者针对不同预算选取 prompt 数，不能把全部提升归给一个部位。额外 token、残差和学习过程都收费。

### [ChatGPT Factual Inconsistency Evaluation v1](https://arxiv.org/pdf/2303.15621v1#page=7)

§3–4 分开判断是否有事实冲突、对摘要排序、以及按严重度计量。Table 2 同 ChatGPT 零样本提示变体，CoGenSum balanced accuracy 63.3→74.3，XsumFaith 64.7→63.1；Table 3 排序和不同人群的数字不是同一实验。提示形式、源文抽象程度、评价模型与人工分歧限制可用性；增加请求 token 或复核次数也费，不能据一个总分替代人审或准入。

### [StyleDiffusion v1](https://arxiv.org/pdf/2303.15649v1#page=6)

§§3–4 通过值侧文字表示反演并保持注意力地图，分验原结构和非编辑区保真。Table 1 同实验中 DDIM word swap 对本法的结构距离 .094→.022、NS-LPIPS .3408→.0845，而 CLIPScore 84.2%→79.3%；相较 Null-text 为 77.8%→79.3%。不能同时宣布对所有基线全面提升；50 对图文与反演计算限制稳定性和端到端预算，不取受保护样例。

### [DisWOT v1](https://arxiv.org/pdf/2303.15678v1#page=7)

§§3–4 用初始化的特征表征和样本关系比较学生教师，而不是以普通分类可训练性代理替代蒸馏匹配。Tables 4–5 在 NAS-Bench-201 的代理 rank 相关 72.36，Synflow 74.61 反而较高；CIFAR-100 固定 1M 学生、ResNet56 教师、CRD 学生训练为 73.99→75.25（Synflow→本法）。代理排名、48k 搜索迭代、完整蒸馏与产品推理不共享时钟，不能称全程免训练。

### [Multilingual Fairness Evaluation v1](https://arxiv.org/pdf/2303.15697v1#page=13)

§4 分语内、跨语与策略破坏性；单一差距缩小可能只来自向多数类退化。§5.4/Table 2 合语种训练 BERT 的年龄 MUED .0306→.0159；另有属性与对照不发生显著改善。只采用论文汇总评价与样本边界，不使用个体属性推断；标准化人口、语种构成、任务分数和训练成本仍单验，不认证任意用户群公平。

### [Explicit Planning for Logical Reasoning v1](https://arxiv.org/pdf/2303.15714v1#page=7)

§3.2–3.3 对逻辑任务候选步骤前瞻、再单独修正证据验证器。Entailment Bank I Table 1 从 Base 到 A 的 AUROC .56→.87，但 AUACCNEG .78→.54；加精炼验证成为 B 后分别 .94/.82。工具规范、人类可证路径与训练目标受同一普通基准约束；额外候选扩展和验证算费不隐去。不是物理真值、自动工具权限或任意推理路径正确。

### [qEUBO v1](https://arxiv.org/pdf/2303.15746v1#page=5)

§4 Theorems 1–2 区分无噪声偏好下最优单步查询集合的包含关系、和 logistic 噪声下相对无噪最优值的有限界。§5 Theorems 3–4 的收敛与停滞例另需有限备选、先验或噪声设定。§6 Table 1 在各测试函数的 acquisition 搜索秒数相近但并非免费，也非模型训练；不把选择质量当真实效用或多轮策略通用保证。

### [Ecosystem Graphs v1](https://arxiv.org/pdf/2303.15772v1#page=10)

§3.5/Table 1 的 ecosystem card 将训练与使用链上声明按资产类型分开，再注明来源；§3.6 把查后未见、对象有但未知、未注释及不适用分开。人工 2023-03-16 截止的样本面板不是实时 SBOM 或所有未画边均无依赖；维护实体消歧、声明和安全披露时效都费。同日 CRFM 说明不重计；获知上游身份仍不批准下游合规/运行。Ch59 已把资产身份、使用声明和可验证 lineage 分开。

### [HOICLIP v1](https://arxiv.org/pdf/2303.15786v1#page=7)

§3 用检测器与 CLIP 空间表征读可能交互，再加入动词表示及全图先验，分开对象和关系。在 HICO-DET Table 5 顺序添加 CLIP/集成/动词/免训练读支的完整 mAP 为 32.72/34.13/34.54/34.69；逐步组合不是完全因子实验，稀有类也不是同一个分母。增加区域特征和交互解码是实际成本，不由图级 CLIP 词分推出人—物定位正确。

### [KERM v1](https://arxiv.org/pdf/2303.15796v1#page=8)

§§3–4 在受控导航候选图像区域检索文本事实，再按历史和指令聚合。REVERIE val unseen Table 5 baseline / 对象名 / 事实的成功率为 46.98/49.73/50.44；Table 6 五区到九区回落至 48.99。预训数据、事实质量、区域选择和召回/执行成本不能用成功率拆因，模拟器事件不是真实空间安全认证。

### [Kernel Interpolation v1](https://arxiv.org/pdf/2303.15809v1#page=5)

§3.1 Theorem 3.1 在 Assumptions 1–4 下，对固定 ε>0 的足够大样本，以训练输入随机抽样的高概率成立：给定整组训练输入时，按输入分布积分的平方 L² 预测误差的条件期望不低于常数乘 σ²n⁻ᵋ。这不是固定测试点的逐点界。条件包含非退化噪声方差、核 Hölder 连续性及嵌入/谱率关系。结论约束速率，不证明不一致，不外推有限宽一般训练网络、无噪任务或所有隐式正则。比较时把插值、核岭正则和数据生成假设分开。

### [Projected Latent Distillation v1](https://arxiv.org/pdf/2303.15888v1#page=8)

§§3–4 的中央阶段用本地教师输出和投影特征约束合并，不收原始旧样例不等于无需教师或辅助输入。Table 2 同 10 任务 SplitCIFAR100，当前数据 84.2±0.5、ImageNet 84.8±0.6、单张城市图 80.5±0.8、噪声 10.7±0.5；源规模、增强和分布都变，不能只归多样性。师生保存、传输、投影训练和不同任务的遗忘计费，不主张正式隐私。

### [MSc-iNCD v1](https://arxiv.org/pdf/2303.15975v1#page=6)

§4/Table 2 的 CIFAR100 五步，Baseline++ 冻结主干为最终 67.7、遗忘 12.3，联合冻结训练为 68.6、10.5；后者可见历史数据，不是可部署同预算竞争者。Table 3 增加分步后不同模块、旧类遗忘与当前类表现分开；任务数/类数可见性、冻结先验和回放授权不互换。

### [Unmasked Teacher v1](https://arxiv.org/pdf/2303.16058v1#page=5)

§3 通过冻结视觉老师选择/监督未遮盖 token，再做跨模态训练；被采样的时空位置不同也改变学习难度。Table 4 的 ViT-B/16、16 A100、batch 2048，在 image/text mask 50% 不变时 video mask 60%→80%，内存 35.6→18.6，MSR 66.9→67.0、SSV2 80.6→80.8；更高比例的同表配置并不单调。测量时区分该阶段与冻结老师前向/先验训练，不推端到端提速，不取视频。

### [LinK v1](https://arxiv.org/pdf/2303.16094v1#page=8)

§3 按非空体素输入复用重叠的聚合计算，避免直接扩为密集立方。Table 6 同单 RTX 3090、batch 1 的分割：Mink 小核/朴素大核/LinK 为 69/139/87 ms，mIoU 66.1/66.8/67.5；检测 Table 7 的基线 73 ms 与本法 109 ms 是另一费用。少于朴素大核不代表压过小核，稀疏度、索引与 layout 变化均须复测。

### [Variational Text-to-Image v1](https://arxiv.org/pdf/2303.16105v1#page=6)

§4–5 以文本与图像 embed 关系约束近似后验，由重建和分布匹配训练生成条件，不把采样文本表述当真实人工标注。Table 1 同 StyleGAN2、MS-COCO，LAFITE FID 18.04 对本法 13.22；Table 2 比到 30% 复现配对 LAFITE 时其 Simtxt .8385，而无配对本法 .6237，质量和语义读数不共优。来源/编码器/匹配损失与两个训练阶段均付费。

### [Cross-Task Inconsistency v1](https://arxiv.org/pdf/2303.16133v1#page=7)

§§3–5 用同一个语义局部改动派生多个任务的 1 对多候选，然后看真实/替代输出的相对排序是否跨任务一致。Table 1 在 OFA-Large 固定 472M 对照中额外连续预训、Hinge 与最终本法多路指标不同，例第二组 consistency 64.7→69.5 而一个任务准确读数 82.6→82.4。任务人口、对比候选和训练期额外损失成本不得合并；一致地犯错不是变正确。

### [Visual CoT Diffusion v1](https://arxiv.org/pdf/2303.16187v1#page=5)

§§4–5 用独立生成器采样 CLIP 条件表示，再交条件扩散生成图像；oracle 改用真实条件作为去掉辅助采样的参考对照，不是 FID 上界。Table 1 从头训练 64×64 的 AFHQ FID EDM 3.53、本法 1.83、oracle 1.57，但 class-conditional ImageNet 的本法 18.1、oracle 19.7，真实条件并不保证该代理更佳。作者每个辅助分支另用单 V100 一天；中间分布采样和像素生成都付费，CLIP latent 不是解释凭证。

### [SparseNeRF v1](https://arxiv.org/pdf/2303.16196v1#page=8)

§3–4 使用局部区域深度排序与连续性而不把预估绝对值当真值。Table 4 的 LLFF 基线/深度缩放/排序 PSNR 19.08/18.45/19.86，depth error 10.1/8.9/6.3×10⁻³；缩放在两指标上方向相反。弱标定、视域边界、来源选择与每场景优化成本限制推广；重建度量不背书机器运动可达或通用尺度。

### [LLaMA-Adapter v1：当窗新增控制实验](https://arxiv.org/pdf/2303.16199v1#page=8)

[03-20 原仓](https://web.archive.org/web/20230320155856id_/https://github.com/ZrrSkywalker/LLaMA-Adapter) 已披露名为 Zero Attention 的设计、52K 示范与权重入口；实际门控形式取自论文而非旧 README。本窗只采 arXiv New #315 的 v1 §5.3 Tables 4–5 新对照：ScienceQA 验证 10/20/30 层准确率 55.95/73.36/83.85，参数也变；随机与零初始化注意为 40.77/84.04。该项各自的实验设置不能跨表拼作同一预算。未证当时旧权重实物或精确运行行为；不给长时训练、其他任务或保留底座能力签字，不重复评分、不移动旧公开归属。

### [Diffusion Classifier v1](https://arxiv.org/pdf/2303.16203v1#page=5)

§3.3–4 对同一图重用相同噪声/时间样本估各候选标签之间的去噪差，不是精确 likelihood。v1 Table 1 的 MNIST 方法 17.4，对用目标训练标签的 SD 特征分类器 98.1 和零样本 CLIP ViT-L/14 62.6；ObjectNet 方法 38.56，CLIP 68.5。每标签/时间的前向和提示范围限制规模，不把生成 FID 或使用了 ELBO 说成分类更可靠。不合并 03-28 北京窗的独立 Imagen 研究或 03-30 北京窗该家族 v2。

### [Speech De-warping v1](https://arxiv.org/pdf/2303.15669v1#page=4)

§§2–3 先通过分段变形后的声学表示还原时间对齐，再用少量配对适配。Table 3 固定 0.5 shard 的直接上采样/本法 MCD 11.37/10.79，1 shard 为 10.88/10.40；MCD 是目标语音谱差，非理解、听众总体偏好或运行延时。语言组合、预训音频和转划分成本不同；不取声音、音乐或生成声线。

### [XR 加速器 v3](https://arxiv.org/pdf/2206.06780v3#page=4)

[v2 p.4](https://arxiv.org/pdf/2206.06780v2#page=4) 的缩放模拟节能上限 4.5× 在 v3 下改至 4×，旧对 Simba 的两项概括被删除，特定 7 nm DetNet 比较并未撤回。v3 p.6 另说明极端吞吐目标，但 Table 3 仍在作者原最低 IPS 设定；说明目标范围不等在该范围重做测量，也不是实硅。设计比较必须保留节点、网络、执行图和吞吐约束，不能只交换版间数字或将其移作现代 LLM 设备决策。依[独立核验](../_sources/daily-20230330/ADMISSION_REPLACE_INDEPENDENT.md)改判，旧架构不重报。

### [LPT v2](https://arxiv.org/pdf/2210.01033v2#page=19)

[v1](https://arxiv.org/pdf/2210.01033v1) 已有同主干的共享/分组提示。[v2 Table 16](https://arxiv.org/pdf/2210.01033v2#page=17) 新增 ImageNet-21K ViT-B 的多 OOD 切片，VPT/LPT 的 ObjectNet 为 8.03/8.22%；Table 21 新多任务全调与 LPT 的 Places-LT 为 40.45/50.10%，另一个任务为 CIFAR100-LT IF200、不能混归。额外训练和任务采样不同，既不证明稳健，也不外推跨模型。

### [ERNIE-ViLG 2.0 v2](https://arxiv.org/pdf/2210.15257v2#page=13)

[v1](https://arxiv.org/pdf/2210.15257v1)已有多去噪专家、主结果和收敛图。v2 Table 3 才对自家 24B 无重排明确给 FID 7.23；v1 同数字不能移用（属于 Parti 对照）。v2 的 3.5B 单专家 8.07（无重排）/7.62（4 选）；Fig. 11 补 400M/1B/2B 的单专家样本比较，模型尺寸、时间步分区与筛选预算不可合并归因。不同端到端评价须付去噪和额外候选费用；非 LLM token 路由证据。

### [AQuaSurF v2](https://arxiv.org/pdf/2301.05785v2#page=9)

[v1](https://arxiv.org/pdf/2301.05785v1) 已有 MobileViTv2-0.5 在 ImageNet 的搜索与原有迁移；v2 Table 2 单列 ResNet-50/ImageNet 上三 run 中位数，最高 0.7776、ReLU 0.7660、另一个候选 0.7635。搜索代理、幕后候选筛选和实跑三个预算不同，部署还受 kernel 融合影响；不能按最好的一个候选推广。


## 5. 缺口与下一步

无待执行的候选审阅、Books 修改或复核。

本窗终态保留项（不用于正面证据、Books 或无遗漏断言）：

- [Sparks v3](https://arxiv.org/abs/2303.12712v3)仅保留可由作者明确定位的普通评价修订作为重开条件；不从版本号/页数推差异，不查混合操作性内容，不移动旧首发日期。
- [TabRet v1](https://arxiv.org/abs/2303.15747v1)有通用表格输入的机制线索，但同核心 workshop 文本的早公开日未定，现有医疗人口的证据不采用。仅获得可定日的精确早稿和普通表格任务的新对照、且该差额可能改变准入时重开；不计本窗候选。
- §2 的其他机构证据缺口须同窗可读、日期化的原目录、具名报告或能定公开日期的原工件恢复，仅重开相应来源；混元须用户解除暂停。不把失败或近邻当零、终态采用或覆盖无遗漏。

## 6. 复核

复核者：Laplace（非作者），重要更版的确版复核与正文回读由非作者 Pauli 完成。

结论：通过

[独立终审回执](../_sources/daily-20230330/FINAL_INDEPENDENT.md)逐项核 §3/§4 的 30 家族、影响性排除和分层样本、到期来源停止点、终态隔离及实际 Books 章节。已核回核插值的积分条件期望、EdgeDiff 的真实条件参照、ERNIE-ViLG 的确版表和 XR 更正的模拟范围；未将宽榜当逐项全文队列。V3 结构另验，不替代语义复核。
