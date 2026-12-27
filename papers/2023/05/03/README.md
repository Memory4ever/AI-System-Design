# Daily Research — 2023-05-03

**规范：** V3
**窗口：** 2023-05-02 ～ 2023-05-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T10:34:38+08:00

## 1. 结论

05-02 arXiv CS 公告有 692 个位置，主题初筛提取 70 条线索，均不计作审阅量。本窗完成 20 个唯一家族的审阅（16 个首版、4 个重要修订）。Self-Notes 给出额外计算的位置与内容对照，窄结论已写入 Ch8 并通过独立 POST；4 个家族已有覆盖，其余 15 个仅报告。三份 ICLR 旧稿去重，另隔离一份 EACL 日期未定材料及机构资料缺口。整日非作者复核通过，范围止于已核窗口和主题。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)实际读 1,492 个日期节点按 BJT 本窗为 0；注册 Research 当窗精确 CDX 无正文记录。 | 受阻 | 需要历史 Research 日档或具名原件，不把 RSS 当同一研究人口。 |
| SRC-ANTHROPIC | [旧 Research](https://web.archive.org/web/20230527043826id_/https://www.anthropic.com/research)近邻有 05-04 条目；注册入口当窗精确 CDX 无捕获。 | 受阻 | 晚档切片不替当窗研究页或正文。 |
| SRC-GOOGLE-AI | [当窗 Blog Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-01T16%3A00%3A00Z&published-max=2023-05-02T16%3A00%3A00Z&max-results=50)零条；[当窗 Publications 的实际 JSON](https://web.archive.org/web/20230501185006id_/https://research.google/static/data/publications-f5a16c70a12efcb4fe21934d9791631f58d6603a2f6e8441a06861fddf3cf601.json)15,081 条跨年记录，2023 年 178 条且 [字段不含日粒度](../_sources/daily-20230503/ADMISSION_HANDOFF.md)；旧 DeepMind Pubs 精确 CDX 无捕获。 | 受阻 | Blog 零条只限此 Atom；历史论文目录已恢复但不能据此判日，仍缺具体发布日志或具名定日原件。 |
| SRC-META-AI | [旧 FAIR Publications](https://ai.facebook.com/research/publications/)当窗精确 CDX 无正文；另实读同期 Meta Research [首页](https://web.archive.org/web/20230502032555id_/https://research.facebook.com/)、[论文首屏](https://web.archive.org/web/20230502082056id_/https://research.facebook.com/publications/)和 [Blog](https://web.archive.org/web/20230502082642id_/https://research.facebook.com/blog/)，限实际可见。论文目录首屏 10 条，继续页和五个相关分类无当窗捕获，见[停点](../_sources/daily-20230503/ADMISSION_HANDOFF.md#日期和修订补核)。 | 受阻 | 缺同期分页或具名定日原件，不以首页和未来目录日期判发布。 |
| SRC-QWEN | [Qwen](https://qwenlm.github.io/)精确 CDX 无捕获；[阿里云 04-11 原公告](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)确认模型此前已存在。 | 受阻 | 缺 05-02 官方档，不能据晚建开放仓判不适用。 |
| SRC-DEEPSEEK | [官方首页](https://www.deepseek.com/)精确 CDX 无捕获。 | 受阻 | 缺可验证的 05-02 研究原件。 |
| SRC-MOONSHOT | [Kimi 平台博客](https://platform.kimi.com/blog)当窗精确 CDX 无捕获。 | 受阻 | 缺 05-02 模型、长上下文或 Agent 历史资料。 |
| SRC-TENCENT-HUNYUAN | 按授权暂停，未访问。 | 受阻 | 只有用户解除暂停才重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)当窗精确 CDX 无捕获；[ChatGLM-6B](https://github.com/zai-org/ChatGLM-6B)保存的 368 条可达提交按 BJT committer 日界为 0。 | 受阻 | 需实际日期内技术发布或同期目录，旧仓不代全源。 |
| SRC-BYTEDANCE-SEED | [官方 2023 年筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)四切片终页，论文 US 11 条且 PublishDate 无落窗，其余为 0。 | 已检查 | 仅当前可筛原始目录。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)当窗精确 CDX 无捕获；[旧 ERNIE 分支](https://github.com/PaddlePaddle/ERNIE/branches/all?query=legacy)保存的 512 条可达提交按 BJT committer 日界为 0。 | 受阻 | 缺旧目录或 05-02 技术发布，不由可达分支推全源零。 |
| SRC-XIAOMI-MIMO | [小米公告第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)MiMo 公开推理模型首推 2025-04。 | 不适用 | 限 MiMo 项目。 |
| SRC-MINIMAX | [技术博客](https://www.minimax.io/blog)当窗精确 CDX 无捕获。 | 受阻 | 需 05-02 可核验原件，不从今日列表推零。 |
| SRC-ARXIV | [05-02 00:53:20Z 实体](https://web.archive.org/web/20230502005320id_/https://arxiv.org/list/cs/new)和 [01:29:04Z 实体](https://web.archive.org/web/20230502012904id_/https://arxiv.org/list/cs/new)三段同为 Tuesday 2 May，1–692，372 New / 63 Cross / 257 Replace，顺序一致。按 12 个约定分类与标题补检收敛到 46/5/19 条主题线索，分层检查见[首批](../_sources/daily-20230503/ADMISSION_HANDOFF.md)及[独立尾批](../_sources/daily-20230503/TAIL_INDEPENDENT.md)；跨学科登记 973 条仅交叉核对。 | 已检查 | 不等于逐篇审阅全部列表；单篇历史会议旁证仍受 §5 的 EACL 限制。 |
| SRC-OPENREVIEW | 定点复查 ICLR [视觉表征 03-15](https://web.archive.org/web/20230315032659id_/http://openreview.net/pdf?id=azCKuYyS74)、[PEDA 03-14](https://web.archive.org/web/20230314214413id_/https://openreview.net/pdf?id=Ki4ocDm364)、[Consolidator 03-14](https://web.archive.org/web/20230314214611id_/https://openreview.net/pdf?id=J_Cja7cpgW) 的旧 PDF；[非作者独立逐件对比](../_sources/daily-20230503/TAIL_INDEPENDENT.md)确认本次命题与关键实证均已在旧稿，不重复采用。 | 已检查 | 范围只限三条由本窗候选触发的旧稿，不重定它们的绝对首公开日或扩扫会务。 |

机构 CDX 的窗为 20230501160000–20230502155959 UTC，limit 为本日全部精确地址捕获，无向广泛机构资料扩检。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Causal Reasoning and Large Language Models: Opening a New Frontier for Causality](https://arxiv.org/pdf/2305.00050v1) | 2023-05-02 | 用有限行为任务界分背景知识与从观测样本识别因果；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#相关分布能支持因果推演但不能自动识别干预关系)。 |
| [Explainable Verbal Reasoner Plus (EVR+): A Natural Language Reasoning Framework that Supports Diverse Compositional Reasoning](https://arxiv.org/pdf/2305.00061v1) | 2023-05-02 | 用可执行运算与局部状态支持嵌套步组合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：五类合成任务，非通用递归 Agent。 |
| [MMViT: Multiscale Multiview Vision Transformers](https://arxiv.org/pdf/2305.00104v1) | 2023-05-02 | 各尺度视图分别编码，在同阶段交互后继续下采样；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限 backbone 对照，不是跨模态联合训练。 |
| [Segment Anything Model (SAM) Meets Glass: Mirror and Transparent Objects Cannot Be Easily Detected](https://arxiv.org/pdf/2305.00278v1) | 2023-05-02 | 通用分割在镜像和透明材质上的 oracle 选 mask 上限，与远景镜面反例；3 + 2 + 2 = 7 | 深入完成 | 仅报告：具体分割评估，无部署事故率或传感器结论。 |
| [POUF: Prompt-oriented unsupervised fine-tuning for large pre-trained models](https://arxiv.org/pdf/2305.00350v1) | 2023-05-02 | 用双向实例/类原型对齐替代人工 target 标签；2 + 2 + 2 = 6 | 标准完成 | 仅报告：可见无标签 target 和类平衡假设下的适配。 |
| [Exploring the Effectiveness of Large Language Models in Generating Unit Tests](https://arxiv.org/pdf/2305.00418v1) | 2023-05-02 | 同类生成器的小题与既有项目覆盖不同，覆盖和断言质量必须分开；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#测试意图实际执行与缺陷判决分层取证)。 |
| [Class-Balancing Diffusion Models](https://arxiv.org/pdf/2305.00562v1) | 2023-05-02 | 固定长尾训练情境，用平衡标签条件正则改善尾类多样性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定图像分类长尾和采样配置，不泛化生成基座。 |
| [How does GPT-2 compute greater-than?: Interpreting mathematical abilities in a pre-trained language model](https://arxiv.org/pdf/2305.00586v1) | 2023-05-02 | 用路径替换区分两位年份任务的直接与间接 logit 作用；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从可读出到机制证据应逐级变强)。 |
| [Learning to Reason and Memorize with Self-Notes](https://arxiv.org/pdf/2305.00833v1) | 2023-05-02 | 把模型生成的工作状态放在读取过程中，并用等量空 token 区分位置和内容；2 + 2 + 2 = 6 | 深入完成 | 整合：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8 单段](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#context-与-working-memory-决定可计算的层级深度)；[独立 PRE](../_sources/daily-20230503/SELF_NOTES_PRE_INDEPENDENT.md)、[实际 POST](../_sources/daily-20230503/SELF_NOTES_POST_INDEPENDENT.md)通过。 |
| [Outline, Then Details: Syntactically Guided Coarse-To-Fine Code Generation](https://arxiv.org/pdf/2305.00909v1) | 2023-05-02 | 普通代码合成把 AST 结构和词面填充拆成两阶段，配实际候选校验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练、候选和过滤一起付费，竞赛题不代通用程序正确性。 |
| [Synthetic Cross-language Information Retrieval Training Data](https://arxiv.org/pdf/2305.00331v1) | 2023-05-02 | 用目标域的原始文本对生成英语区分 query，拆开证据来源与查询合成；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#训练支持路径时答案节点命中不等于关系证明)保留证据资格与任务生成信号分工。 |
| [Multimodal Graph Transformer for Multimodal Question Answering](https://arxiv.org/pdf/2305.00581v1) | 2023-05-02 | 句法和区域图给可学习 attention prior，跨模态交互仍显式保留；2 + 2 + 2 = 6 | 标准完成 | 仅报告：给定图构造和 QA 对照，不泛化为稀疏加速或跨域语义有效性。 |
| [Regularizing Self-training for Unsupervised Domain Adaptation via Structural Constraints](https://arxiv.org/pdf/2305.00131v1) | 2023-05-02 | 用图像与深度一致的对象区域额外约束像素伪标签；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测域迁移与指定深度假设，不改变通用多模态训练方案。 |
| [Modality-invariant Visual Odometry for Embodied Vision](https://arxiv.org/pdf/2305.00348v1) | 2023-05-02 | 训练随机缺一种模态后定位缺 Depth 时的性能差，区分单 RGB 基线；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Habitat 模拟协议，非真机诊断或部署保证。 |
| [Control Variate Sliced Wasserstein Estimators](https://arxiv.org/pdf/2305.00402v1) | 2023-05-02 | 可解析高斯代理校正有限投影估计，在同投影数下对照两种代理；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模型与估计器依赖，不改写大规模生成训练的默认损失。 |
| [CORSD: Class-Oriented Relational Self Distillation](https://arxiv.org/pdf/2305.00918v1) | 2023-05-02 | 用类关系监督浅层，并把新增训练分支和推理路径分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：图像分类的训练资源反例，非通用 SFT 或服务成本结论。 |
| [PERKS: a Locality-Optimized Execution Model for Iterative Memory-bound GPU Applications](https://arxiv.org/pdf/2204.02064v3) | 2023-05-02 | 重要修订：新增 Bricks/PPCG 实验族和 Fig.5 强基线对比，定位旧持久计算机制的小收益边界；不重复评分 | 深入完成 | 仅报告：对所测 memory-bound stencil 的强基线分桶，不新增通用 GPU/LLM 推理约束。 |
| [Optimal and Heuristic Min-Reg Scheduling Algorithms for GPU Programs v2](https://arxiv.org/pdf/2303.06855v2) | 2023-05-02 | 重要修订：同一 DAG 集上，叠第三步不一定比两步更低寄存器压力；不重复评分 | 深入完成 | 仅报告：调度顺序对峰值活跃量的边界，不据此判 kernel 延迟或吞吐。 |
| [MiniALBERT: Model Distillation via Parameter-Efficient Recursive Transformers v2](https://arxiv.org/pdf/2210.06425v2) | 2023-05-02 | 重要修订：增加同数据、同训练步数的 ALBERT 6 层与 12 层基线；不重复评分 | 深入完成 | 仅报告：限定 GLUE 与作者对照，不把共享及蒸馏机制算本窗首发。 |
| [Multilevel Diffusion: Infinite Dimensional Score-Based Diffusion Models for Image Generation v2](https://arxiv.org/pdf/2303.04772v2) | 2023-05-02 | 重要修订：明确有限维反向过程的路径收敛与跨分辨率 score 近似条件；不重复评分 | 深入完成 | 仅报告：理论条件保留，不转写成通用图像质量或训练效率规则。 |

不重复收的早稿与修订见[首批](../_sources/daily-20230503/ADMISSION_HANDOFF.md)和[尾批](../_sources/daily-20230503/TAIL_SCREEN.md)；日期仍未确认的只在 §5 保留。

## 4. 证据与知识整合

[精确版本作者证据](../_sources/daily-20230503/EVIDENCE_AUTHOR.md)记录对照、限制和实际 Books 位置；未复现实验。非实质 Replace 对照见[差分原件](../_sources/daily-20230503/ADMISSION_HANDOFF.md#日期和修订补核)。

### [Causal Reasoning and Large Language Models: Opening a New Frontier for Causality](https://arxiv.org/pdf/2305.00050v1)
§§2、3.1.1/Table 2：Tübingen 语义提示来自 37 个数据集的 108 对，改变变量的说明可影响表现。给变量语义和仅给数值观测是不同信息权限，不能把这个行为评测当正式识别。Ch8 已引用该实验说明此差别。

### [Explainable Verbal Reasoner Plus (EVR+): A Natural Language Reasoning Framework that Supports Diverse Compositional Reasoning](https://arxiv.org/pdf/2305.00061v1)
§§4–5 用 T5 模型生成解释器消费的调用和状态，固定训练深度 0–2，评估 3–4。深度 4 需约 26–27 次模型调用，且不同基线架构、合成监督一起变；只保留可回放分工及成本。

### [MMViT: Multiscale Multiview Vision Transformers](https://arxiv.org/pdf/2305.00104v1)
§§3–4/Table 2 的 ImageNet 两视图 83.2%，对照 MViTv2 为 82.7%，第三视图反退。音频与视觉各自训练/转移，更多尺度 token 及交互都有额外成本，不证明跨模态对齐。

### [Segment Anything Model (SAM) Meets Glass: Mirror and Transparent Objects Cannot Be Easily Detected](https://arxiv.org/pdf/2305.00278v1)
§2 对 GDD 的候选 mask 允许用真值选最大 IoU，作者报告 48.47 IoU；这不是可部署选择器。PMD 的一类清晰远镜不支持“全部失效”，而定制基线的训练数据不同。

### [POUF: Prompt-oriented unsupervised fine-tuning for large pre-trained models](https://arxiv.org/pdf/2305.00350v1)
§§3–4 构造双向条件传输，为目标实例分配类别同时避免陷入少数类；批内边际约束的类别平衡是设计假设。Table 4 的组件对照支持有限目标域适配，不支持不可见 target 的 zero-shot。

### [Exploring the Effectiveness of Large Language Models in Generating Unit Tests](https://arxiv.org/pdf/2305.00418v1)
Table III 查 Codex(-2K) 行／分支：作者轻量 HumanEval Java 子集 87.4%／92.1%，SF110 2.5%／1.4%；不是摘要所写的所有覆盖都低于 2%。普通测试的编译、执行、覆盖和断言均不是同一门槛；项目环境共变不能证明规模单因果。

### [Class-Balancing Diffusion Models](https://arxiv.org/pdf/2305.00562v1)
§3 在原噪声预测损失外加分布平衡相关正则，§4 的 CIFAR100LT 多尾类改善与 IS／多样性并不同向。额外训练、采样和 guidance 配置须一同核，不写“重采样即可复现”。

### [How does GPT-2 compute greater-than?: Interpreting mathematical abilities in a pre-trained language model](https://arxiv.org/pdf/2305.00586v1)
§§3–5 在 GPT-2 Small 对两位年份做激活替换，MLP8 direct 下降 14%，由后层 MLP 的路径为 39%；某项迁移中原回路只能回收原模型 probability-difference 的 52.7%。局部任务的读出不等通用算术能力。

### [Learning to Reason and Memorize with Self-Notes](https://arxiv.org/pdf/2305.00833v1)
因拟补 Books 的具体诊断，深入读 v1 §2 的暂停输入、生成 note、再续读原输入，以及 §4.4 的必要对照。Fig.5 的合成关系任务把等量空 token 放在关系出现处或读完后，中途位置有益；同一中途位置的真实 notes 又优于占位。Table 5 另比训练时都提供 notes、推理时提供真值或禁用生成，结果不能等同于普通模型的对照。Table 6 是其他任务上的 dummy 对照，不把其结果当成位置对照。位置含关系结构先验，notes 的训练也引入中间问答监督，不能把差距都归内容。已写入 Ch8 CoT 算例和函数复合下界之间，保留直接作答或末尾 CoT 对照及实际上下文/耗时核查，不授予同墙钟、真实长文或任意模型泛化；[实际独立 POST](../_sources/daily-20230503/SELF_NOTES_POST_INDEPENDENT.md)确认这一个段落的位置与范围。

### [Outline, Then Details: Syntactically Guided Coarse-To-Fine Code Generation](https://arxiv.org/pdf/2305.00909v1)
§§3–4/Table 2 对普通 APPS 程序以同一 1,000 候选、选 5 的协议比较 tokenizer 与 warmup。生成骨架和后填词不替代行为测试；主榜的训练数据、输入表示和过滤不全独立。

### [Synthetic Cross-language Information Retrieval Training Data](https://arxiv.org/pdf/2305.00331v1)
§§3–6 用自然目标域成对段落合成英语查询，再用跨编码器发现句意不分的样本。推文相对机器翻译基线的收益较明显，新闻和推文不能合并；query 可生成不赋予负例、源文或其事实以真值。

### [Multimodal Graph Transformer for Multimodal Question Answering](https://arxiv.org/pdf/2305.00581v1)
§3 和 Tables 2–3：MultimodalQA 无图到有图 EM 50.1→52.1、F1 56.4→57.7。额外句法／场景图生产者改变输入信息并计费，且注意力没有因此全面稀疏；不把差异只归给融合算子。

### [Regularizing Self-training for Unsupervised Domain Adaptation via Structural Constraints](https://arxiv.org/pdf/2305.00131v1)
§§3–4/Tables 1–3：RGB 聚类和深度分割相合的候选区域给像素级额外约束；同一域适配方法的有无正则做成对比较，覆盖三种基础策略和两组域迁移。只采纳区域先验能约束给定伪标签的条件性证据；深度来源、可靠性及区域语义都可能改变收益，不写通用无标签迁移规律。

### [Modality-invariant Visual Odometry for Embodied Vision](https://arxiv.org/pdf/2305.00348v1)
§§3–4/Table 1、Fig.3：以训练阶段的随机缺失作对照，实测 Habitat 缺 Depth 时作者的成功率指标 S 为 26.1→60.9，单 RGB 模型为 59.3。实验改变的是在已有一类输入时的退化方式；MultiMAE、动作先验和模拟时序保留，不能推广到两类皆缺或真机安全。

### [Control Variate Sliced Wasserstein Estimators](https://arxiv.org/pdf/2305.00402v1)
§§3–4/Tables 1–2：用可积高斯代理修正有限投影估计，不用高斯取代数据分布。CIFAR10 三次、共同投影数 `L=10` 下，无控制、下界控制、上界控制三者的 FID 分别为 21.72±0.37、18.67±0.39、21.71±0.36。额外估计有计算代价，上界代理在此不改善；不外推到其它生成架构或预算。

### [CORSD: Class-Oriented Relational Self Distillation](https://arxiv.org/pdf/2305.00918v1)
§§2–3/Tables 1–3：用辅助分类训练类关系，对照标准分类与其它关系蒸馏；训练引入监督和额外资源，并非所有设置都同幅改善。CIFAR100 ResNet18 个例从 2.6 到 4.3 小时，显存从 1.4 到 2.4 GB；不把有歧义的百分比写成净增幅，也不把训练用量当成实际推理成本。

### [PERKS: a Locality-Optimized Execution Model for Iterative Memory-bound GPU Applications](https://arxiv.org/pdf/2204.02064v3)
[旧 v2](https://arxiv.org/pdf/2204.02064v2)已有 persistent time loop、部分结果留在寄存器／SM、本轮同步和 Ginkgo 对照。v3 §§6.2、6.4 与 Fig.5 增 Bricks／PPCG 实验族及强基线切片，其中 V100 对 STENCILGEN 的几何均值约 1.02 倍；v2 的同数值出现在另一比较，不能转写成同一证据。采用的是 memory-bound stencil 在已有 locality 优化时的低增益边界，非 GEMM、LLM 或第一次披露机制。

### [Optimal and Heuristic Min-Reg Scheduling Algorithms for GPU Programs v2](https://arxiv.org/pdf/2303.06855v2)
[v1](https://arxiv.org/pdf/2303.06855v1)已有 clustering 和优先调度；v2 §§IV–V/Tables IV–V 与 Fig.4 在 4,437 个 DAG 上比较组合。clustering 加 RP-reduction 的平均 MaxRP/optimal 为 1.171，再加 MaxRPi adjustment 反升至 1.194。仅证明在这一调度目标和对照下多一步可能有害；后级寄存器受限延迟、真实 kernel 性能和 LLM 吞吐不是同一指标。

### [MiniALBERT: Model Distillation via Parameter-Efficient Recursive Transformers v2](https://arxiv.org/pdf/2210.06425v2)
[v1](https://arxiv.org/pdf/2210.06425v1)已有递归参数共享、逐层蒸馏和 embedding loss 消融。v2 Table 1 新增同数据及同训练步数的 ALBERT6/12 等比较，区分节省参数与一定深度、训练协议下的普通 GLUE 收益。同训练步不等同 FLOPs、服务内存或端到端时延，不将旧机制或旧消融再算一项。

### [Multilevel Diffusion: Infinite Dimensional Score-Based Diffusion Models for Image Generation v2](https://arxiv.org/pdf/2303.04772v2)
[v1](https://arxiv.org/pdf/2303.04772v1)已有逐级逼近、粗级训练思路与相关 Lipschitz 条件。v2 Theorems 10、13 的增量是有限维反向过程路径测度的收敛以及跨级 score 近似的定量表述；需要所列一致条件、噪声与高斯构造假设。该理论没有验证任意训练网络满足假设，也不推出生成质量、速度或稳定性保证。

## 5. 缺口与下一步

本窗无可执行待办。下列为本窗终态保留项，不用于正面证据、不进入 Books、不支持无遗漏断言或性能保证。

- [2305.00593](https://arxiv.org/pdf/2305.00593v1) 已审软输入 API 的证据，但 [EACL 04-26 预览、04-28 正式入库和 05-04 重入库](../_sources/daily-20230503/TAIL_SCREEN.md)留下更早同摘要及不同 PDF 哈希；未取得可读预览 PDF 或具体公开日志。[IBM 作者机构索引](https://research.ibm.com/publications/reliable-gradient-free-and-likelihood-free-prompt-tuning)标 05-02，但不是历史上传时间或同版公开证据。先隔离日期归属，不用于正面采用、Books 或无遗漏断言；只有取得旧 PDF 实体及公开日期、或等价发布日志，重开该项。
- §2 标受阻的机构历史目录或日期缺口，仅在取得可归属 BJT 05-02 的同期官方目录、公开时间日志或具名一手原件时重开对应切片。Hunyuan 按用户暂停，只有解除暂停才重开，不由其他来源代填。

## 6. 复核

复核者：主协调（非日报作者及 Ch8 该段写入者）

结论：通过

[整日独立复核](../_sources/daily-20230503/FINAL_INDEPENDENT.md)核查公告范围、20 个候选的日期和确版关键证据、旧稿与代表性排除、Books 处置以及 §5 的隔离条件；未将来源目录或样本抽检当整日无遗漏。[尾批与 ICLR 旧稿回执](../_sources/daily-20230503/TAIL_INDEPENDENT.md)和 [Self-Notes 实际写后回执](../_sources/daily-20230503/SELF_NOTES_POST_INDEPENDENT.md)随日级结论保留。V3 结构与一致性校验通过，语义结论由上述非作者复核负责。
