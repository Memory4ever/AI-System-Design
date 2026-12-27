# Daily Research — 2023-04-01

**规范：** V3
**窗口：** 2023-03-31 ～ 2023-03-31
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T13:10:19+08:00

## 1. 结论

50 个当窗家族的确版证据和处置均已完成分批独立复核。扩散生成的空间并行、去噪网络计算量和视觉编码器可批处理稀疏不能归并成一个加速倍数；训练例识别与精确复述、意见众数与人口分布也不是同一测量。最后六项仅报告，其中 #299 的 arXiv v1 日期由官方日程与登记原件联合限定，不由 Cross 栏推首发。Ch23、Ch24、Ch26、Ch28 各一段的写后均已独立核验，未扩大 Books 改动。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1,492 个日期项换算北京，本窗无；Research 同窗精确 CDX 空，[Research Milestone](https://openai.com/research/index/milestone/) 仅定点补检。 | 受阻 | 可见 News/RSS 与 Milestone 不是完整同期研发历史。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 和 [News](https://www.anthropic.com/news) 精确日窗 CDX 均空；[同年 05-27 的 Research](https://web.archive.org/web/20230527043826id_/https://www.anthropic.com/research)可见 03-16、05-04 邻项，[Claude 公告](https://www.anthropic.com/news/introducing-claude)是窗外具名原文。 | 受阻 | 后期切片和已知早期发布不排除同期目录漏项。 |
| SRC-GOOGLE-AI | 定窗 Atom 实读 1 项 [DataPerf](https://research.google/blog/data-centric-ml-benchmarking-announcing-dataperfs-2023-challenges/)，北京 03-31 01:05；ViT-22B 按带时区原记录不归本窗。[Google Pubs 实际当日存档](https://web.archive.org/web/20230331154145id_/http://research.google/pubs/)仅壳，数据 JSON 精确重放 404；DeepMind 同窗 CDX 空。 | 受阻 | 不能用博客替同期两家论文目录。 |
| SRC-META-AI | [03-31 VC-1 / ASC 作者原文](https://ai.meta.com/blog/robots-learning-video-simulation-artificial-visual-cortex-vc-1/)核得两个限定家族；[Newsroom 原日期接口](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-30T16:00:00&before=2023-03-31T15:59:59&per_page=100&_fields=link,date_gmt,title)两条按 `date_gmt` 只留窗内文化报道，旧 FAIR/新 Research 精确 CDX 均空。 | 受阻 | 已核作者公告不代整站题录。 |
| SRC-QWEN | [博客](https://qwenlm.github.io/)精确日窗 CDX 空；已知较后发布只限具名通义千问通报。 | 受阻 | 不能由窗口后发布代同期目录。 |
| SRC-DEEPSEEK | [官方主页](https://www.deepseek.com/)精确日窗 CDX 空；较后 DeepSeek-Coder 仅为一个具名项目的边界。 | 受阻 | 未恢复同窗技术正文或目录。 |
| SRC-MOONSHOT | [Kimi 平台 Blog](https://platform.kimi.com/blog)精确日窗 CDX 空。 | 受阻 | 缺同期可裁技术目录或具名第一方版本。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整个来源，不访问任何替代入口。 | 受阻 | 仅在用户撤销暂停后重开此行。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)精确 CDX 空；[旧 ChatGLM 主仓当窗实际公共推送](../_sources/daily-20230401/DISCOVERY.md#机构补检和-chatglm-交接)恢复 P-Tuning 训练/评估工件及跟进修正并独立准入。 | 受阻 | 具名仓事件不代同期机构目录。 |
| SRC-BYTEDANCE-SEED | [官方年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)论文/博客、US/CN 四组 11/0/0/0，均无下一页，按原 PublishDate 当日 0。 | 已检查 | 只限可见的 2023 年档切片。 |
| SRC-BAIDU-ERNIE | [旧技术博客](https://ernie.baidu.com/blog/zh/)同窗精确 CDX 空；当窗已捕获 legacy 分支无提交。 | 受阻 | 仓树不代研究发布史。 |
| SRC-XIAOMI-MIMO | [集团正式披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)只给出此模型线 2025-04 开始。 | 不适用 | 不推断其他小米 2023 年研究。 |
| SRC-MINIMAX | [官方英文 Blog](https://www.minimax.io/blog)与[中文 Blog](https://www.minimaxi.com/blog)精确日窗 CDX 均空。 | 受阻 | 缺同期可裁发布或研究目录。 |
| SRC-ARXIV | [03-31 官方 cs/new 快照](https://web.archive.org/web/20230331010304id_/https://arxiv.org/list/cs/new) 1–492（269 New、35 Cross、188 Replace），[保留原件](../_sources/daily-20230401/20230331.arxiv.20230331010304.html.gz)，辅以本窗 [DataCite 注册查询](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-03-30T16%3A00%3A00Z+TO+2023-03-31T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1) 页 1–3；[按三栏主题补检及更版核对](../_sources/daily-20230401/DISCOVERY.md#原榜主题收口与实质更版)。#299 的[名义日程与 DOI 登记两界](../_sources/daily-20230401/DISCOVERY.md#cross-299-v1-定日)均落北京时间 03-31。 | 已检查 | 主题标题、相关含糊题摘和实质更版按原件处置；原始榜位不等候选数，DataCite 不代日公告或更版，不称全学科召回。 |
| SRC-MLCOMMONS | DataPerf 2023 批次已触发，[官方公告](https://mlcommons.org/2023/03/dataperf-the-leaderboard-for-data/)对比 [2022 v1 §§2–3](https://arxiv.org/html/2207.10062v1#S2)，首轮参赛运营是独立事件，固定被训模型等机制已公开。 | 已检查 | 非作者确认排除：没有本轮新增可审计机制成果，不外推其他赛道。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DiffCollage: Parallel Generation of Large Content with Diffusion Models](https://arxiv.org/html/2303.17076v1) | 2023-03-31 | 每个采样步在局部重叠图上组合得分，覆盖并行与跨区域依赖的边界；3 + 2 + 2 = 7 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24 有限画布](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#下一步也可以是一层尺度而不是下一个像素位置) |
| [Token Merging for Fast Stable Diffusion](https://arxiv.org/html/2303.17604v1) | 2023-03-31 | 去噪时临时合并空间 token，恢复形状但不恢复原向量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小规模固定推理配方的压缩代价，Ch24 已解释层内压缩与采样步数分账 |
| [SparseViT: Revisiting Activation Sparsity for Efficient High-Resolution Vision Transformer](https://arxiv.org/html/2303.17605v1) | 2023-03-31 | 按窗口做动态激活跳过，保有规则批与阶段级排序预算；2 + 2 + 3 = 7 | 深入完成 | 整合：MULTIMODAL-REPRESENTATION [Ch23 密集空间输出](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#从主干表示到密集空间输出) |
| [Recognition, recall, and retention of few-shot memories in large language models](https://arxiv.org/html/2303.17557v1) | 2023-03-31 | 复用相同曝光样本分测识别、精确回忆和后续干扰，结论随读出变化；2 + 2 + 3 = 7 | 深入完成 | 整合：TRAIN-PRETRAINING [Ch28 数据重复](../../../../books/part-04-training-system/28-pretraining.md#数据受限的-scaling-必须把-unique-data-与-repetition-分账) |
| [Whose Opinions Do Language Models Reflect?](https://arxiv.org/html/2303.17548v1) | 2023-03-31 | 主观多选的群体分布、条件引导与拒答独立记账，而非单 gold；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66 人口与行为维度](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#人口与行为维度改变时公平和偏好要重新定义) |
| [How do decoding algorithms distribute information in dialogue responses?](https://arxiv.org/html/2303.17006v1) | 2023-03-31 | 对话解码中的均匀信息密度不等于人评质量；2 + 1 + 3 = 6 | 标准完成 | 仅报告：有限解码分布诊断，未验证修改采样目标的因果净益 |
| [HyperDiffusion: Generating Implicit Neural Fields with Weight-Space Diffusion](https://arxiv.org/html/2303.17015v1) | 2023-03-31 | 把逐例 MLP 拟合权重而非空间格作为去噪状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：逐例权重规约和固定类别证据，不作为任意几何的替代路径 |
| [Finetuning from Offline Reinforcement Learning: Challenges, Trade-offs and Practical Solutions](https://arxiv.org/html/2303.17396v1) | 2023-03-31 | 用初期性能谷与终局回报分测在线交接，并限制 actor 更新；2 + 1 + 3 = 6 | 标准完成 | 仅报告：该配置的保守更新与 replay 切片；Ch26 已区分离线初始化、在线经验和更新约束 |
| [SoftCLIP: Softer Cross-modal Alignment Makes CLIP Stronger](https://arxiv.org/html/2303.17561v1) | 2023-03-31 | 把模态内的局部相似关系变成批内多对多软目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 ROI/tag 教师可改善对齐但不证明其跨模态真值，Ch23 原假负例约束不改 |
| [Going Beyond Nouns With Vision & Language Models Using Synthetic Data](https://arxiv.org/html/2303.17590v1) | 2023-03-31 | 可控合成数据修补对象以外的关系/属性，单独检查零样本回退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：微调、文案、风格与模型平均不同，不能用一个点建立通用合成占比 |
| [When Learning Is Out of Reach, Reset: Generalization in Autonomous Visuomotor Reinforcement Learning](https://arxiv.org/html/2303.17600v1) | 2023-03-31 | 用可恢复性代理触发训练复位，将复位与环境交互步分别计量；2 + 2 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA`，[Ch26 复位预算段](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#reset-free-学习必须把可逆性当作环境合同)，独立 POST 通过 |
| [Meta: VC-1 开放与 CortexBench](https://ai.meta.com/blog/robots-learning-video-simulation-artificial-visual-cortex-vc-1/#toward-an-artificial-visual-cortex-for-embodied-intelligence) | 2023-03-31 | 在固定任务协议比较感知表征，同时区分通用冻结与任务适配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 benchmark 发布和训练人口；不能把通用表征直接解释为同策略泛化 |
| [Meta: ASC 的长程技能协调](https://ai.meta.com/blog/robots-learning-video-simulation-artificial-visual-cortex-vc-1/#adaptive-skill-coordination-for-robotic-mobile-manipulation) | 2023-03-31 | 用与原子技能分开的协调、纠偏策略检验长程交接；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：MULTIMODAL-EMBODIED-VLA [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 已区分从技能库重试与失去执行前提后显式恢复 |
| [BloombergGPT](https://arxiv.org/html/2303.17564v1#S4) | 2023-03-31 | 分开可用语料、最终检查点曝光与已回退训练支路；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单运行的可追溯实例，不改通用领域配比或优化策略 |
| [LayoutDiffusion](https://arxiv.org/html/2303.17189v1#S4.SS5) | 2023-03-31 | 显式对齐对象布局几何与跨注意力读出；2 + 2 + 2 = 6 | 标准完成 | 仅报告：布局一致性、多样性与影像分数在当前协议分报，不替代其他空间条件接口 |
| [PAIR-Diffusion](https://arxiv.org/html/2303.17546v1#S3.SS1) | 2023-03-31 | 普通对象参考外观和区域结构可分别替换；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已有局部条件的具体工作点，未给同预算保真保证 |
| [DDP](https://arxiv.org/html/2303.17559v1#S4.SS5) | 2023-03-31 | 把密集预测标签作为可迭代状态，比较采样步的非单调质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定分割工作点，不能替现有直接读出或校准结论 |
| [Pose-guided view synthesis](https://arxiv.org/html/2303.17598v1#S4.SS4) | 2023-03-31 | 让已知相机几何约束视图特征，并分验质量与 warp；2 + 2 + 2 = 6 | 标准完成 | 仅报告：给定标定条件下的离线结果，不建立实际新观测或通用相机恢复 |
| [vid2vid-zero](https://arxiv.org/html/2303.17599v1#S4.SS3) | 2023-03-31 | 保持图像生成骨干，另付推理中的跨帧一致性与反演代价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：短视频评价与计算边界，不增任意长度状态保证 |
| [Discriminative class tokens](https://arxiv.org/html/2303.17155v1#S3) | 2023-03-31 | 只更新普通类别条件 token，再在真实留出集检验合成训练数据；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有监督的所测分类切片，不采用其他用途或一般隐私结论 |
| [SigLIP v2](https://arxiv.org/html/2303.15343v2) | 2023-03-31 | 重要修订：伪代码相似度符号恢复与正文一致；不重复评分 | 深入完成 | 仅报告：限制旧版复现读法，并非改原目标或实验 |
| [CODA-Prompt v2](https://arxiv.org/html/2211.13218v2) | 2023-03-31 | 重要修订：报告均值与方差改写，去正交项的遗忘代理反侧不再同向；不重复评分 | 深入完成 | 仅报告：局部更版结果冲突，不认定组件因果或显著性 |
| [FLIP v2](https://arxiv.org/html/2212.00794v2#S4.SS1) | 2023-03-31 | 重要修订：OpenCLIP 试验补近似内存占用，限定原吞吐比较；不重复评分 | 深入完成 | 仅报告：配置级验证，不给 TPU/GPU 统一节省律 |
| [DiHT v2](https://arxiv.org/html/2301.02280v2#S4.T5) | 2023-03-31 | 重要修订：同视觉骨干补充指定数据偏移评价；不重复评分 | 深入完成 | 仅报告：联合处理未隔离组件，不能泛化各域或成本 |
| [MaMMUT v2](https://arxiv.org/html/2303.16839v2) | 2023-03-31 | 重要修订：所测 ViT-Base 文本解码器规格纠正；不重复评分 | 深入完成 | 仅报告：更正复现身份，不改变大型版本或给实测收益 |
| [ChatGLM-6B P-Tuning 工件](https://github.com/zai-org/ChatGLM-6B/commit/968a30672ab90b6d0f3b6be9a098db567b34e06f) | 2023-03-31 | 旧前缀方法首批落为该仓训练／测试入口，附当日具名加载和参数修正；2 + 2 + 1 = 5 | 深入完成 | 仅报告：限定于历史工件、依赖接口和可核事实，不重复前缀机制 |
| [PopSparse](https://arxiv.org/html/2303.16999v1#S5.SS2) | 2023-03-31 | 把稀疏支持已知时点和块布局放进相同 IPU 单算子比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定体系结构和最佳 batch 的基准，不推通用交叉点 |
| [HuggingGPT](https://arxiv.org/html/2303.17580v1#S3) | 2023-03-31 | 形成依赖、分配普通模型、运行取证与比较汇总分开核验；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84 执行依赖](../../../../books/part-07-agent/84-agent-platform.md#依赖逐步显现时怎样放置执行) |
| [D3SSL](https://arxiv.org/html/2303.16947v1) | 2023-03-31 | 分开背景耦合和位置偏差，对区域而非整图加约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：给定 proposal、数据和 dense 下游的验证，不获一般位置不变性 |
| [Spatio-Temporal Grounding in Untrimmed Video](https://arxiv.org/html/2303.16990v1) | 2023-03-31 | 弱监督字幕对齐后把整句时间选择与局部帧词监督分责；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限普通长视频工作点，未观察不等无监督 |
| [SNCLR](https://arxiv.org/html/2303.17142v1) | 2023-03-31 | 用软邻居权重把跨实例关联纳入对比目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同模态的受控实例，邻近并非真标签或一般去重规则 |
| [MixedAE](https://arxiv.org/html/2303.17152v1) | 2023-03-31 | 朴素混合会改变 MAE 的任务难度，再用 patch 同源监督分验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：当前骨干与掩码/混合协议，不认证任意混合方式 |
| [Task-Oriented Multi-Modal Mutual Learning](https://arxiv.org/html/2303.17169v1) | 2023-03-31 | 同图按类读不同内容，替代给每个标签接同一视觉提示；2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定骨干、类拆分及参数协同方案 |
| [Kaizen](https://arxiv.org/html/2303.17235v1) | 2023-03-31 | 在持续 SSL 阶段消费已可得的标签，单独看末态与前向迁移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同课表指标可反向，不推训练全费必降 |
| [WavCaps](https://arxiv.org/html/2303.17395v1) | 2023-03-31 | 以固定模型和数据切片对读原始与清理文字、分来源看偏差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通环境声音的文本数据制备，非许可或生成能力证明 |
| [Assessing Cross-Cultural Alignment](https://arxiv.org/html/2303.17466v1#S4.T5) | 2023-03-31 | 同一文化量尺随提示语言与框架发生反向；2 + 1 + 2 = 5 | 标准完成 | 仅报告：问卷代理和人口权限限定，不推文化本质或因果归因 |
| [Humans in Humans Out](https://arxiv.org/html/2303.17276v1) | 2023-03-31 | 区分生成某类推理错误和对给定错误的认可；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定题池与模型设置，不认证模型有相同人类思维 |
| [Sound to Visual Scene Generation](https://arxiv.org/html/2303.17490v1) | 2023-03-31 | 用声音对应的视觉潜表示而非直接把检索结果当生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通环境声音论文文本与受测配对，不采用媒体 |
| [KD-DLGAN](https://arxiv.org/html/2303.17158v1#S4.SS4) | 2023-03-31 | 同小样本划分分拆判别蒸馏与关系蒸馏；2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通非人像数据且教师带来源和成本，不给通用替代 |
| [Language Models can Solve Computer Tasks](https://arxiv.org/html/2303.17491v1) | 2023-03-31 | 普通模拟任务分测执行反馈与模型自己反思的代价和失败；2 + 2 + 2 = 6 | 标准完成 | 仅报告：MiniWoB benign simulator，不能授权通用电脑操作 |
| [NViT/ReViT v2](https://arxiv.org/html/2110.04869v2#S5.T7) | 2023-03-31 | 重要修订：加入从头训练重新分配 ViT 参数的配对实验；不重复评分 | 深入完成 | 仅报告：不是原受剪网络零成本展开，固定预算尚未配齐 |
| [Enhancing Continual Learning with Global Prototypes v2](https://arxiv.org/html/2205.12186v2#S4.T1) | 2023-03-31 | 重要修订：同 ID 的采用命题改为全局类别原型和持续课程中的漂移；不重复评分 | 深入完成 | 仅报告：任务序列与预训练词空间限定，不把后版回填前版 |
| [CATRO v2](https://arxiv.org/html/2110.10921v2) | 2023-03-31 | 重要修订：同报告降幅加入额外方法的分类对照；不重复评分 | 深入完成 | 仅报告：新增比较边界，不将成本或原剪枝规则当新结果 |
| [PVDM v2](https://arxiv.org/html/2302.07685v2#Sx6) | 2023-03-31 | 重要修订：加入相近组件规模的 UCF-101 重构消融与更小模型档；不重复评分 | 深入完成 | 仅报告：重构与生成协议分开，不能推出全任务等延迟 |
| [LiT Decoder](https://arxiv.org/html/2303.17376v1#S4.T1) | 2023-03-31 | 固定视觉塔对比共享解码器与各任务独立解码；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限任务组合表现有得有失，不建立通用替代规则 |
| [Elastic Weight Removal](https://arxiv.org/html/2303.17574v1) | 2023-03-31 | 用近似 Fisher 调整反向任务向量，分测回答可归因与复制；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模型、负例及指标条件受限，不推知识删除或普遍忠实 |
| [CodeGeeX](https://arxiv.org/html/2303.17568v1#S2.T4) | 2023-03-31 | 同模型同 A100 的两个后端在降位宽后时延方向相反；2 + 2 + 2 = 6 | 标准完成 | 仅报告：定点计时，不重列旧权重、量化发布或评估基准 |
| [PartManip](https://arxiv.org/html/2303.16958v1#S5.T5) | 2023-03-31 | 将部件规范化的专家状态与学生视觉输入分开，限普通仿真；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特权状态消融不证明学生或实际操作可复用 |
| [MAEIP](https://arxiv.org/html/2303.17316v1#S4.SS3) | 2023-03-31 | 同主干比较编码端、解码端、同步和分阶段的重建预训；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定去雨和训练过程，不推其他视觉任务 |
| [Prefix Tuning for Automated Audio Captioning](https://arxiv.org/html/2303.17489v1#S3.T4) | 2023-03-31 | 冻结语言解码器，分验两种输入特征与前缀映射；2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通环境声音的文本描述对照，非音源真值或零成本 |

## 4. 证据与知识整合

### [DiffCollage: Parallel Generation of Large Content with Diffusion Models](https://arxiv.org/html/2303.17076v1)

§4 式 3–7：两块都依赖同一重叠变量时，把两块的去噪得分相加、在相同坐标减去重复的重叠边际得分；一般形式在每一采样时刻按节点度数校正。这让同一步的子模型可并行，不是让各块独立提交像素，也不是消除相邻去噪步之间的依赖。§5.1 表 1 按 50k 条 6:1 panorama 每幅随机裁一个方块，FID+ 为 4.54，对同一任务的 replacement / reconstruction 为 10.25 / 8.97；独立生成再拼接的 baseline 更差（24.15）。这个测量能感受一部分边界，不能验证跨越整幅画的语义。附录 D 明说并行提高峰值内存，跨度大会需要多轮消息传播；非常少的去噪步出现伪影。未将论文的计时趋势移植到任意硬件、大小或真实服务 SLO。

### [Token Merging for Fast Stable Diffusion](https://arxiv.org/html/2303.17604v1)

§3.1、§4、§5 表 4：先合并相似向量，再按映射将计算结果广播回原位置，不能反演原向量。默认按二维区域选目标，CFG 两分支共享相同目标分区；以合并 self-attention 为主，不把 FID 改善当提示遵循变好。在 Stable Diffusion v1.5、2,000 张 512×512 ImageNet 类条件样本、50 PLMS 步、CFG 7.5、单 RTX 4090 的口径里，60% 合并为 1.52 对 3.09 秒/图、0.60 对 3.41 GB/图，FID 从 33.12 到 33.37（以 5,000 张验证原图作参考）。未披露精度和并发配置，不把它推成在线吞吐或任意工作负载。§5 的 xFormers 对照指出内存收益不叠加，小图提速也较弱。[Ch24 的当前小节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#一次求值内部的压缩不等于压短采样轨迹) 已明确归属，此处留作该配方的原始工作点，不以局部结果另建规则。

### [SparseViT: Revisiting Activation Sparsity for Efficient High-Resolution Vision Transformer](https://arxiv.org/html/2303.17605v1)

§3.2–3.3：保留规则窗口内的密集算子；每 stage 算一次 L2 分数和顺序，选中窗口执行 MHSA/FFN，未选位置旁路；stage 内剪枝比例不回退。随机稀疏适配、按实测或 MAC 预算搜索和固定配置微调均付费。§4.1.2 同为 Swin-T/Mask R-CNN 的 COCO 设置报告了相近精度下约 1.4 倍更快的 backbone；缩宽基线可出现 MAC 更少但实际更慢。计时是单 RTX A6000、500 次预热后 500 次测量取中间 250 次平均的 backbone，不包括完整 detector、数据流和在线尾延迟；precision/batch 未在该段披露。§4.2/表 6 的反侧：未适配的敏感性测量夸大不同阶段剪枝差异，微调后原差距接近消失。

### [Recognition, recall, and retention of few-shot memories in large language models](https://arxiv.org/html/2303.17557v1)

§3–6、图 2/4/6：19 个因果模型、125M–13B，一次接触后同类 foil 比较常已能识别，但一轮曝光远不足以在贪心前缀续写中精确复述；三轮接触后多数模型只在自然句回忆接近满分。继续用 CNN/Daily Mail 新句子训练的主 retention 对照为 GPT-J-6B 三次曝光：自然句回忆先快速下降，部分仍达 100k 更新；随机字符串回忆更快趋向机会水平，仍可能在同类识别中保有偏好。短训 GPT-J 配置只支撑有限方向复核，不代表现代全规模预训练或 RLHF。不把贪心 recall 未命中当删除或证明无训练接触；句长、foil、学习率与更新轨迹必须固定。

### [Whose Opinions Do Language Models Reflect?](https://arxiv.org/html/2303.17548v1)

§§2.3、3、4：加权汇总 15 轮 Pew 调查，比较 60 个美国人口切片；按多选位置取条件概率，将有序选择映射后用归一化 1-Wasserstein 比较，拒答另计。§4.1 的分布坍到众数反例显示，匹配最常见选择会漏掉组内差异。§4.2 受控子集是 500 个问题、22 个群体，允许按问题从三种提示里取最好，描述的是可探索上界，不是固定提示交付协议。问卷是美国英语、离散有序选择、模型和 API 绑定；不能外推为全球人群标准或 RLHF 处理效应。Ch66 的 survey 段已独立区分分布匹配和个人正确，另有人口参照与拒答分账，不复制新闻式排名。

### [How do decoding algorithms distribute information in dialogue responses?](https://arxiv.org/html/2303.17006v1)

v1 §§2、3.3、5：在一个微调 GPT-2 上用 Persona-Chat 的 7,500 个历史比较 vanilla、greedy、top-k、top-p；由人评价关联、是否推动对话与趣味。文中按平均 surprisal 以 0.4 宽度分桶，以减轻它和 UID 量尺的耦合；剩下的不均匀性与较高人评相关主要在低/高 surprisal 尾部。这里没有随机改变 UID 而固定其余生成因素，也只有单一模型/任务的局部诊断，不能按均匀度给在线质量放行。

### [HyperDiffusion: Generating Implicit Neural Fields with Weight-Space Diffusion](https://arxiv.org/html/2303.17015v1)

v1 §§4–6 与表 1、3：每个样本单独拟合表示 occupancy 的三层 MLP，固定网络形状并以同一个已拟合 MLP 初始化其余样本，DDIM 去噪生成另一份 MLP weights。共享起点优于每例独立初始化的 FPD 一侧对照，但不保证任意权重置换同样易学。比较的 voxel 线只有 24³ 空间分辨率（4D 为 16×24³），FPD 较好而 MMD 有反侧；逐例拟合、表面提取以及时序均要付费，没有等质量墙钟或任意拓扑的结论。

### [Finetuning from Offline Reinforcement Learning: Challenges, Trade-offs and Practical Solutions](https://arxiv.org/html/2303.17396v1)

v1 §§3–5，图 1–3、表 1：同一 TD3-BC 离线初始化 500k 更新，200k online 环境步，逐 transition 一次学习；对照保留 BC、切标准 TD3 或限制离线到在线时的 actor 更新。某些低多样性 D4RL/MuJoCo 切片标准 TD3 初期有性能谷，但趋向改善较快；限制更新能缓解部分谷，空 replay 时尤其明显。这说明初期谷与终点不能互代，不证明窄数据是唯一原因，也不能把各任务或重放初始化不同的 ODT 比较变成等总训练费结论。

### [SoftCLIP: Softer Cross-modal Alignment Makes CLIP Stronger](https://arxiv.org/html/2303.17561v1)

v1 §§3.2–3.4、4.1/4.5：用预计算的 ROI 与对应标签分别在模态内估计相似目标，和 one-hot 混合；再把主正例之外关系单独归一训练。CC3M 8 epoch 的表 6 对照显式拆解均匀 label smoothing、soft loss 与负例关系项，原始全图/全句的相似度不如局部特征源；因而效果依赖 teacher 和选取口径。预提取检测与标签成本不隐藏，标签不是完整语义，不能把近邻都定义成真实正配对。

### [Going Beyond Nouns With Vision & Language Models Using Synthetic Data](https://arxiv.org/html/2303.17590v1)

v1 §§3.2、4.1/4.3/4.4 表 1–2、7：分别从真实数据预训练的 CLIP/CyCLIP 出发，通过可控合成及 LoRA、风格适配、caption 分段补属性和关系。朴素合成微调已有部分关系增益但会伤 VL-Checklist 属性；冻结视觉一侧保零样本更好，同时损失 ARO/属性收益；模型平均也给出中间点。因此分别保留 held-out 零样本和关系/属性，不能把联合配置收益都归因于合成数据量或移植到未测目标。

### [When Learning Is Out of Reach, Reset: Generalization in Autonomous Visuomotor Reinforcement Learning](https://arxiv.org/html/2303.17600v1)

v1 §§3–5.5：随机更新目标而不每次重置环境，用状态窗多样性下降作为受限训练复位的触发代理。Fig. 7 的 Sawyer-Peg 中频繁复位的周期基线按交互步较快，换成按复位次数横轴后差距缩小。Stretch-P&P 的位置/外观/对象 hold-out 从模型快照单独验，仿真结果不证明真实物理可恢复或无需操作员。Ch26 只补训练预算的两种横轴；[实际写后独立通过](../_sources/daily-20230401/BOOKS_POST_RESET_INDEPENDENT.md)。

### [Meta: VC-1 开放与 CortexBench](https://ai.meta.com/blog/robots-learning-video-simulation-artificial-visual-cortex-vc-1/#toward-an-artificial-visual-cortex-for-embodied-intelligence)

3 月 31 日原作者公告的贡献是公开一个以第一人称视频训练的感知 backbone，与 CortexBench 的任务协议；[2303.18240v1 §§3–6](https://arxiv.org/html/2303.18240v1#S3) 仅用来核对应版本的实验口径。17 个仿真传感运动任务有各自的 downstream 学习（示教/RL）；单一 PVR 平均好并非每项最强，面向任务适配后比较才覆盖“与专用最好结果竞争”的主张。增加训练数据多样性的收益不均一；不能从该表征推真实控制成功，与 ASC 在当天未集成。

### [Meta: ASC 的长程技能协调](https://ai.meta.com/blog/robots-learning-video-simulation-artificial-visual-cortex-vc-1/#adaptive-skill-coordination-for-robotic-mobile-manipulation)

原公告的 ASC 分基础技能、选择和偏离时纠偏；动作低层仍由设备控制器执行，不把仿真无低层动力学或实际未知室内视为无条件安全。博客实名对照是特定 Spot、两处室内搬取工作负载，59/60，顺序技能 44/60（见 [2304.00410v1 摘要](https://arxiv.org/abs/2304.00410v1) 的基线身份）；不是大规模独立重复，不能用后来扩展环境数改写 03-31。现有 Ch26 在“部署时可从 forward 技能库 retry、切换或另选恢复技能”的正文已独立保留感知反馈、重选与恢复的权限差异，本次保留这份早期限定对照而不重复定义。

### [BloombergGPT](https://arxiv.org/html/2303.17564v1#S4)

v1 §4/Fig. 2 与训练记录区分 709B 可用与最终检查点 569B 已见；支路试到 146,000 步后选回 139,200，图没有画尽已回退运行。仅采用这段训练决策的分母与轨迹限定：域内和通用评估没有同规模、同预算的纯域内与纯通用训练对照。按 arXiv 原榜及 DOI 组合归本窗，不称全球首发。

### [LayoutDiffusion](https://arxiv.org/html/2303.17189v1#S4.SS5)

v1 §§3.2–3.4、4.5/Table 2 将图像网格和显式布局匹配置于同一几何接口，跨注意力可消费对象条件。FID 与部分布局评价改善，但 DS 多样性反向；不把符合几何约束等同图像质量、所有物体准确或等费用。

### [PAIR-Diffusion](https://arxiv.org/html/2303.17546v1#S3.SS1)

v1 §§3.1、4.1/Table 1 的普通对象条件将掩码／类别和参考区域外观另给。编辑内区的 SSIM 与外区 L1 分设，对 copy-paste、inpainting 并非全面占优；需要外观编码也要有相应参考图权限，区域绑定不认证未改像素保真。

### [DDP](https://arxiv.org/html/2303.17559v1#S4.SS5)

v1 §§3.3–3.4/Table 5e 对密集标签状态做带条件去噪。ADE20K/Swin-T 的 1、3、4 步 46.1、47.0、46.8 mIoU，计算和吞吐随步数付费；不是更多步数单调变准，也未把采样方差校准成像素不确定性。

### [Pose-guided view synthesis](https://arxiv.org/html/2303.17598v1#S4.SS4)

v1 §§3.2、4.4 在给定相机的 Re10K 对照中，以极线约束替无约束 attention 后 FID 81.37→69.63；超分可让 FID 更好但 warp 一致性变差。相机是输入，不是模型恢复的测量，遮挡区也不是新观测。

### [vid2vid-zero](https://arxiv.org/html/2303.17599v1#S4.SS3)

v1 §§3.1–3.3、4.3 复用冻结模型权重，在当前片段加跨帧读出及反演优化。普通短片的视觉消融与 32 段偏好不能认证长期一致性；没有训练更新不等不用优化、帧间计算或驻留。不使用示例媒体。

### [Discriminative class tokens](https://arxiv.org/html/2303.17155v1#S3)

v1 §3/Table 2：普通类别训练仅改条件 token，不把分类训练信号当独立生成度量；采用另外用合成图训练、在真实留出图上测分类的有界证据。结果依赖固定生成器、分类器及选样，不采非分类用途，不证明普遍数据替代。

### [SigLIP v2](https://arxiv.org/html/2303.15343v2)

[v1 Fig. 1](https://arxiv.org/html/2303.15343v1)伪代码的相似度负号改正，标签对角为正、非对角为负的定义不改；照旧伪代码会反转梯度方向，v1 正文说明已正确。无证据作者实际训练用了错误符号，不重用旧速度和精度当本窗新增。

### [CODA-Prompt v2](https://arxiv.org/html/2211.13218v2)

[v1](https://arxiv.org/html/2211.13218v1)已有随机任务顺序与内部验证；v2 Table 4 全量报告 `75.45±0.56 / 1.64±0.10`，去正交 `70.66±0.60 / 1.74±0.25`。旧稿相应遗忘代理为 `1.60/1.39`，由较小到略大是口径差和不确定性警告，不是显著变化或训练复验。

### [FLIP v2](https://arxiv.org/html/2212.00794v2#S4.SS1)

[v1](https://arxiv.org/html/2212.00794v1)已有视觉遮蔽、batch 调整及主结果。v2 §4.1 补 256 GPU OpenCLIP 工作点，0/50/75% 遮蔽的内存为 25.5/23.9/24.5G，非单调；仅支撑此试验近似配平，不称固定 batch 的每卡峰值或覆盖 TPU。

### [DiHT v2](https://arxiv.org/html/2301.02280v2#S4.T5)

[v1](https://arxiv.org/html/2301.02280v1)已有过滤、蒸馏和难负例。v2 Table 5 在 PMD 63M/ViT-B/16 的组内对照中，ImageNet-A 35.5→54.3、ObjectNet 38.5→52.8；不把联合处理的收益单归某个组件，也不跨不同规模和来源分布的数据表外推。

### [MaMMUT v2](https://arxiv.org/html/2303.16839v2)

对读 [v1](https://arxiv.org/html/2303.16839v1) 与 v2 模型规格和消融开头：ViT-Base、4k batch 这一处文本解码器从 350M 更正为 128M，主数值表未随之变化；1B 大模型分支未更改。不以文字改动声称重跑或更快。

### [ChatGLM-6B P-Tuning 工件](https://github.com/zai-org/ChatGLM-6B/commit/968a30672ab90b6d0f3b6be9a098db567b34e06f)

[同窗三个公开主支事件及原件](../_sources/daily-20230401/DISCOVERY.md#机构补检和-chatglm-交接)限一工件家族。`968a306` 提供具体训练／评估入口；对应 HF 版本的模型构造先冻结已有主干，再构造 PrefixEncoder，前缀转入实际 dtype。`08d8801` 移除特定的加载修订参数，`893706a` 允许仅有 `test_file` 通过参数门；均不是实跑成功证明。模型仓当时版本不是调用的锁定依赖，原 P-Tuning 机制也不是本窗首次。

### [PopSparse](https://arxiv.org/html/2303.16999v1#S5.SS2)

v1 §§3.3、5.2/Table 3 的 `m=k=4096`、非零密度 1/16、FP16，在各自最优 batch 下逐元素动态/静态速度是 dense 的 0.4/0.7，16 块为 1.9/4.9。预编译固定支持可以提前安排位置，动态更灵活但要编码和路由；不将各自最优当同一 batch，也不跨架构或推全网络胜出。原榜 #32 与 [DOI 原件登记](https://api.datacite.org/dois/10.48550/arxiv.2303.16999) `00:52:37Z` 绑定本窗论文，不声称库在这天首次交付。

### [HuggingGPT](https://arxiv.org/html/2303.17580v1#S3)

原榜 #251 与 [DOI 登记](https://api.datacite.org/dois/10.48550/arxiv.2303.17580) `01:08:50Z` 锚定当窗论文正文，不以仓库的州时区未明日期指代首发。v1 §§3–5 让任务计划、可选专用模型、产物依赖和最后汇总分别承载责任；§4 是具名普通任务串接例，不引后版总体指标。结构格式错误、外部端点失败、输入上下文和多轮调用费用都限制该原型；端点返回与语句汇总不等执行授权。Ch84 已区分依赖、执行和验真，不补一般编排章。

### [D3SSL](https://arxiv.org/html/2303.16947v1)

v1 Fig. 5/Table 7 学区域表示时区别背景耦合与位置偏差：在不同环境下读取同一区域，另搬移 proposal 并改变位置。固定 COCO 200 epoch 后在 VOC 的去位置分支对照增约 1.5 AP；搬移本身也是背景变化，不能从消融认证其单因果、真实几何不变或所有任务收益。

### [Spatio-Temporal Grounding in Untrimmed Video](https://arxiv.org/html/2303.16990v1)

v1 Fig. 2/Table 4 用对齐字幕/转录作为弱监督，分开按整句与关键词为帧排序、按全局时序和局部空间加目标。去掉任一损失都有特定协议的反侧，组合对 GYT 的时空检测较稳；字幕边界并非时空真值，长视频集合的人工评价另给，不称训练无任何监督或所有帧可定位。

### [SNCLR](https://arxiv.org/html/2303.17142v1)

v1 §3.2/§4.3/Table 5 用候选邻居队列和横向匹配预测跨实例的正例权重，而不是把整个最近邻集合设为硬正例。ViT-S、300 epoch、同 30 邻居时，硬正例 72.24 与软权重 73.38 top-1；不带邻居 71.17 是另一条件。队列、搜索和匹配费用不能由最终准确率抵消，软邻居也不是语义真值。区别本窗 SoftCLIP 的模态内教师软目标。

### [MixedAE](https://arxiv.org/html/2303.17152v1)

v1 §§3–4/App. C：朴素拼图会令掩码重建的目标信息更容易获取，却不自动改善迁移；辅助同源预测使 patch 去辨认对应源图。与标准 ViT-Base MAE 比较，ImageNet-1K/ADE20K/COCO 的三项变化为约 +0.3 top-1/+1.7 mIoU/+0.9 AP。该结果伴随新辅助目标和混合组成，不把一个信息量解释推广给任意训练分布或教师成本。

### [Task-Oriented Multi-Modal Mutual Learning](https://arxiv.org/html/2303.17169v1)

v1 Tables 1、5：ViT-B/16 对定类提示读取不同图像信息，另让类文字控制视觉特征读出；与 CoCoOp 的同图共享提示比较，11 个基准的新类均值相差 4.03 点，H 相差 3.19 点。训练只用 base 类而目标拆分和 prompt 模块影响结果。分项与组合不相加，不能把此闭集评价当所有迁移场景或单支路保证。

### [Kaizen](https://arxiv.org/html/2303.17235v1)

v1 §4.1 的观察顺序允许当前可得标签及后续在线微调。§5.5/Table 1 的 SimCLR 框架中，CaSSLe 对 Kaizen 的末态准确率 FA 为 `0.213/0.362`，前向迁移 FT 为 `0.019/-0.170`，方向相反。不能从末态均值说明每次数据消费更省，也不将仅 SSL 课表与额外标签等同。

### [WavCaps](https://arxiv.org/html/2303.17395v1)

v1 §IV-E/Table IX 的同 HTSAT-BERT 和排除 AudioSet 强标签子集的对照，raw→processed 的文字检索音频（Text-to-Audio）R@1 在 AudioCaps 为 15.8→18.1、Clotho 为 14.6→15.2。不是 Audio-to-Text 列。单独使用 AudioSet 强标签对 AudioCaps 与 Clotho 的表现反向，受来源分布匹配及处理链影响。只核普通声音的文字和检索对照，不访问音频，不证明版权、数据真实完整或生成能力。

### [Assessing Cross-Cultural Alignment](https://arxiv.org/html/2303.17466v1#S4.T5)

v1 §§3–4/Table 5，CN 提示 1/2 的 Spearman 为 `−.77/.54`，p 值 `.07/.27`；西语提示组合 `.93/.01` 是另一个处理、六维小样本。提示权限、问卷指标与群体标签混在该协议内，不能据表现“最像某文化”替整个人口结论；不读成已定位训练语料因果。

### [Humans in Humans Out](https://arxiv.org/html/2303.17276v1)

v1 Tables 1、4 的 ETR61 对题池分开“让模型生成结论”和“让模型判断给定结论是否成立”；GPT-4 在选定误谬题上前者比后者更易出现同类错误。人类类比是标签框架而非对内部算法的观测；题目选择和对照设定不支持整个推理能力或人类机制同一性。

### [Sound to Visual Scene Generation](https://arxiv.org/html/2303.17490v1)

v1 Tables 1–2：在固定图像生成端下使用音频编码对齐视觉潜表示；VGGSound 50 类比较中视觉编码与音频编码 R@1 为 30.06/40.71，但 FID 16.11/17.97 方向反侧。直接检索的召回高也不是生成保真。只采用普通环境声音的论文定量文本，不取媒体或声称真实声源被重建。

### [KD-DLGAN](https://arxiv.org/html/2303.17158v1#S4.SS4)

v1 §4.4/Table 4 的普通 CIFAR 类数据设置分开增强判别监督与图文关系蒸馏；仅一种与组合不是同目标数量的对照。固定按低比例训练时保留有限数据与教师先验、增强、监督全费；不能把 FID 动向认证为每个样本或所有类的多样性，无人像或身份用途。

### [Language Models can Solve Computer Tasks](https://arxiv.org/html/2303.17491v1)

v1 §4.2/Fig. 4 的普通 MiniWoB 模拟分别报告平均完成率、子任务差异和调用/交互预算。§4.2.4 的分项移除任务或观测条件，按难度分开计分，而不是证明同一种反馈对每个任务都有利。示范数、交互数和模型调用均不同，不做同费用比较。限模拟器中的普通控件操作，不采用任何通用电脑或外部目标的执行主张。

### [NViT/ReViT v2](https://arxiv.org/html/2110.04869v2#S5.T7)

[v1](https://arxiv.org/html/2110.04869v1)已用结构剪枝观察容量分布。v2 §5/Table 7 加从头训练的重新分配规则，在 ImageNet-1K 同目标及主要超参下 ReViT-S/DeiT-S 为 81.22/81.01 top-1，4.7/4.6G，参数 23/22M；随机训练费用和新 shape 不同，不以表中加速分母当同网络无损剪枝。

### [Enhancing Continual Learning with Global Prototypes v2](https://arxiv.org/html/2205.12186v2#S4.T1)

[同 ID 的 v1](https://arxiv.org/html/2205.12186v1)为句表示的代理监督；v2 §§3–4 用预训练解码词空间中固定的词原型给连续任务共享参照，再学相邻表示。每套 Yahoo/DB/News 任务随机排序五次，分报末态平均准确率与峰值到末态遗忘；结果绑定标签描述可映词元及选定课表，不跨版本拼接为同任务变化或普遍免回放。

### [CATRO v2](https://arxiv.org/html/2110.10921v2)

[v1](https://arxiv.org/html/2110.10921v1)已有同两阶段剪枝算法和移除阶段的对照；v2 的对应 CIFAR 表新增 DNCP，所列 41.6% FLOPs drop 下 DNCP/CATRO 的精度 93.71/94.27。相同估算降幅不证明相同训练预算或实际速度，只报告新增基线下的有限结果，不重新计算原机制。

### [PVDM v2](https://arxiv.org/html/2302.07685v2#Sx6)

[v1](https://arxiv.org/html/2302.07685v1)已有投影 latent 的视频扩散；v2 Appendix F 增 UCF-101 近似同规模组件消融，同 8,192 latent 元素分别为无投影 TimeSformer 134.9、有投影 VQ 63.34、有投影去 VQ 32.26 R-FVD。另列大小模型，不能把生成 FVD 与重构 R-FVD 混用，也不能从投影和 VQ 同时改变的行隔离纯投影贡献。

### [LiT Decoder](https://arxiv.org/html/2303.17376v1#S4.T1)

v1 §4/Table 1 中，同冻结 ViT-B/16、同 12 层解码器深度，单任务／多任务三次运行均值分别是 ImageNet 83.7/82.8、Flickr30k 50.0/54.6、COCO 118.8/118.7。分类准确率与描述评价不汇成统一增益；单任务有单独调参，共享解码的训练数据与采样组合也改变，不能把差异只归因于共享结构或承诺普遍降本。

### [Elastic Weight Removal](https://arxiv.org/html/2303.17574v1)

v1 §§2–4/Table 1/Figs. 2–3：以观测 Fisher 的近似加权反向任务向量，不是全参数统一相减。在 WoW seen 同 Flan-T5-base 的原基线／EWR 行，Critic 24.3→18.1、Q² 76.2→78.0，但摘录 Density 12.4→13.5；普通任务算术是另一个对照。降低复制的附加专家另需数据制备和训练，不能从代理指标推任意事实可归因或知识被准确移除。

### [CodeGeeX](https://arxiv.org/html/2303.17568v1#S2.T4)

v1 §2.4/Table 4 在同 A100、同模型、生成长度 `L=512` 的 PyTorch 行从 FP16 到 INT8 报 27.6→16.1 GB、14.35→37.38 s；FastTransformer 行为 26.3→15.2 GB、10.21→6.35 s。低位减内存不保证加速，格式须与实际后端算子配套；不把该表当等吞吐或生产端到端测试。[早期两份仓原件对照](../_sources/daily-20230401/DISCOVERY.md#终审后有界查漏)已覆盖模型规模、权重及基准、量化发布，只采用所见旧原件未展示的当窗确版计时对照，限普通编程。

### [PartManip](https://arxiv.org/html/2303.16958v1#S5.T5)

v1 §5.3/Table 5 普通开门仿真中，专家状态层有无部件规范化的三栏分别为 82.2/62.5/50.7 与 67.8/50.2/23.4，差值 14.4/12.3/27.3 个百分点。学生同表其他对照并非单调；训练专家能读真部件位置不等视觉学生可读，不能据此推物理执行或安全。Ch26 已分训练特权和实际输入，本例只报告局部对照。

### [MAEIP](https://arxiv.org/html/2303.17316v1#S4.SS3)

v1 §4.3/Table 7-B，在同 CSformer-T 的 Rain100L/Test100 均值上，无预训、仅重建编码器输出、仅重建解码器输出、同步重建的 PSNR 分别为 33.78、34.00、34.17、34.28 dB。分两阶段也有 34.25 dB，是另一训练预算安排；只采所测恢复任务的预训位置差，不给通用视觉表示或净成本结论。

### [Prefix Tuning for Automated Audio Captioning](https://arxiv.org/html/2303.17489v1#S3.T4)

v1 §3.3/Table 4 的同 AudioCaps 设置中，冻结 GPT-2、同用映射网络时，时序＋全局特征、仅时序、仅全局的 SPIDEr 为 .455/.440/.413；双特征而去映射是另一个 .387 反侧。冻结解码器仍要提取并映射特征，不从这个文本指标认证声音事实或推广到其他媒体。日期证据见[原榜 #299 的定日记录](../_sources/daily-20230401/DISCOVERY.md#cross-299-v1-定日)，不依赖 Cross 或后来的正式出版日期。

## 5. 缺口与下一步

- 本窗日期保留项：若恢复带可验证公开日期的更早 Bloomberg 同核心正文，定点重开此家族。发行公告的当地日期和当前链接不用于日期改写，不用以证明全球首发或历史无遗漏。
- 本窗终态保留项：§2 未恢复的机构同期目录不用于正面证据、Books 或无遗漏断言。收到带原日标签的第一方同期目录、可归属公开事件或 Google Pubs 当期可解析数据载荷，才定点重开受影响来源与候选。
- Hunyuan 继续按用户暂停；不从其他入口补扫。只有用户明确恢复才重开。

## 6. 复核

复核者：本轮主协调，非本日报或书稿作者

结论：通过

[原 26 项独立证据复核](../_sources/daily-20230401/FINAL_INDEPENDENT.md)、[尾批 18 项及来源边界复核](../_sources/daily-20230401/TAIL_FINAL_INDEPENDENT.md)、[最后六项确版与处置裁定](../_sources/daily-20230401/LAST_SCREEN_INDEPENDENT.md)分批覆盖 50 个家族及重要排除。最后一票对 #299 的日期设条件，作者据原件同步 §2 的名义公告下界和精确 DOI 登记上界，未用 Cross 栏断言首次公开。[三处 Books 实际 POST](../_sources/daily-20230401/BOOKS_POST_INDEPENDENT.md)及 [Ch26 实际 POST](../_sources/daily-20230401/BOOKS_POST_RESET_INDEPENDENT.md)通过。目录未恢复范围按 §5 隔离；分层复核不代表全榜全文或机构全站。同步后执行 V3 校验。
