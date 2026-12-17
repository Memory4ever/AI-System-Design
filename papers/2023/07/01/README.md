# Daily Research — 2023-07-01

**规范：** V3
**窗口：** 2023-06-30 ～ 2023-06-30
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-12T11:30:05+08:00

## 1. 结论

已恢复 arXiv 当窗公开公告的原始列表，含 276 条 New、39 条 Cross-list 和 160 条 Replacement。475 是全 CS 列表行数。候选表已列 54 个材料家族，含 42 个 arXiv v1 公告、10 个重要修订和 2 个 Google 官方事件。54 项的准入、证据与 Books 处置已分批独立复核。已把交错图文数据的曝光量定义写入 Ch27，把 SWARM 的完整模型阶段对照写入 Ch38。机构历史目录、OSP 更新式和 ViP artifact 日期的外部保留见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 对读 [06-27 的旧 Research 索引](https://web.archive.org/web/20230627055419/https://openai.com/research)及[同索引 07-14 回放](https://web.archive.org/web/20230714043541/https://openai.com/research)。后者的 07-06 Frontier AI Regulation 与前一条 05-31 过程监督之间无研究条目。补查官方站点的 06-30 日期命中。 | 已检查 | 仅覆盖旧 Research 索引与同日主题补检。 |
| SRC-ANTHROPIC | 对读 [Research](https://www.anthropic.com/research)、[06-18 的旧 Index](https://web.archive.org/web/20230618082025/https://www.anthropic.com/index)与[完整旧新闻列表](https://web.archive.org/web/20240117110819/https://www.anthropic.com/news)。07-11 Claude 2 和 06-13 AI Accountability 之间有 [GlobalOpinionQA](https://www.anthropic.com/research/towards-measuring-the-representation-of-subjective-global-opinions-in-language-models)。旧列表 publishedOn 为 06-29 00:00 PDT；同家族 v1 的 arXiv DOI 06-29 04:33 UTC 已登记，均在本窗前。 | 已检查 | 旧列表与原件时间均核对，当前范围无当窗研究增量。 |
| SRC-GOOGLE-AI | [Google Research 06 月官方目录](https://research.google/blog/2023/06/)与[当窗 Atom 原件](../_sources/daily-20230701/GOOGLE_RESEARCH_ATOM_20230630.xml.gz)对读，Atom 到期范围内完整返回 2 条，均入选。另查[旧 DeepMind Blog](https://web.archive.org/web/20230630210013/https://www.deepmind.com/blog)及 [Research 2023 类别分页](https://research.google/pubs/?category=2023&category=natural-language-processing)的 10 类 56 页，758 条去重 581。公告联查确认 Google/DeepMind 共同作者 [Conditional Generation](https://arxiv.org/html/2306.16793v1)。 | 已检查 | Blog 日期用原始时区换算。全年论文目录仅辅助检索，正式发表日期不用于推定首次公开。 |
| SRC-META-AI | [FAIR Blog 07-01 快照](https://web.archive.org/web/20230701081945/https://ai.facebook.com/blog/)的两条 06-29 推荐材料已筛。[Engineering AI Research 第 3 页](https://engineering.fb.com/category/ai-research/page/3/)及[后页](https://engineering.fb.com/category/ai-research/page/4/)中 08-14 与 05-18 相邻。ViP v2 从当日 arXiv 联查。 | 受阻 | 研究与论文索引有 [06-30](https://web.archive.org/web/20230630025050/https://ai.facebook.com/research/)、[07-06](https://web.archive.org/web/20230706190537/https://research.facebook.com/publications/)档案指针，原始回放未返回正文。 |
| SRC-QWEN | [阿里云 04-11 公告](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support)、[Qwen-7B 08-03 团队首代开源稿](https://qwenlm.github.io/blog/qwen/)和 [09-13 官方 API 公告](https://developer.aliyun.com/article/1326924)分开核对。另查[旧通义 07-04 回放](https://web.archive.org/web/20230704190429/https://tongyi.aliyun.com/)及[现行通义技术历史](https://tongyi.aliyun.com/news?id=pxwhvf%2Fsuodqg%2Fgbzl80oylrcv43kv)。 | 受阻 | 旧回放是产品应用壳，2023 年 06-30 技术列表的页面数据不可得。 |
| SRC-DEEPSEEK | [深圳罗湖政府的历史说明](https://www.szlh.gov.cn/zmhd/wdzsk/content/post_12009943.html)给出 2023 年 7 月成立。与[官方 DeepSeek-Coder](https://github.com/deepseek-ai/DeepSeek-Coder)首模发布历史对读，最早具名模型节点已经晚于本窗。 | 不适用 | 本窗早于 DeepSeek 研究与模型来源。 |
| SRC-MOONSHOT | 对读 [Kimi Platform Blog](https://platform.kimi.com/blog)、[官方 GitHub](https://github.com/MoonshotAI)及[团队里程碑](https://www.moonshot.cn/about)。里程碑为 2023 年春成立、10 月 Kimi 亮相。公司站与平台站最近历史索引均在 12 月。 | 受阻 | 当前入口没有同期论文或技术列表，须原始历史目录或带公开日的具体报告。 |
| SRC-TENCENT-HUNYUAN | [Research 实际 API](../_sources/daily-20230701/DISCOVERY.md#机构目录原始结果)中文 16/16、英文 14/14，均至最早 2026-02-03。对读 [腾讯云团队 06-19 MaaS](https://cloud.tencent.com/developer/article/2305109)、[混元 09-07 首次对外发布](https://www.tencent.com/tencent-unveils-hunyuan-its-proprietary-large-foundation-model-on-tencent-cloud/)和[产品动态](https://cloud.tencent.cn/document/product/1729/97765)。 | 已检查 | 覆盖混元家族及前置 MaaS 的公开归属。06-19 是行业模型工具链，09-07 是该 LLM 开放，均为窗外。 |
| SRC-ZAI | [Z.ai 研究目录](https://www.zhipuai.cn/zh/research)、[团队历史](https://www.zhipuai.cn/en/about)、[06-25 ChatGLM2-6B](https://github.com/zai-org/ChatGLM2-6B)、[代码提交](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-06-29&until=2023-07-01)及[模型仓](https://huggingface.co/zai-org/chatglm2-6b/commits/main)交叉检查。公开模型仓 checkpointing/prefix 修订在北京时间 06-29。 | 受阻 | 旧研究页没有可回放的论文目录，缺其他系列当日的有日期官方技术实体。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)进入 2023 官方 API。普通分页到 token 10 终止，11 个具名实体中 06-13 PolyVoice 与 08-28 MagicEdit 夹住本窗。单条分页按 token 0→11 走完，空槽在 token 0。博客 type=2 返回 0。 | 受阻 | 论文 API 声明 12、实际 11，首槽无可核实的身份和日期，缺同期索引或修复后的实体。 |
| SRC-BAIDU-ERNIE | 对读[技术博客](https://ernie.baidu.com/blog/zh/)、[公司二季报](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-second-quarter-2023-results/)及 ERNIE 的 [develop](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-06-29&until=2023-07-01)、[release/v1.5](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-06-29&until=2023-07-01)。两分支无本期提交，二季报记录 05 月底座发布。插件线索指向 06-21 升级。 | 受阻 | 缺早期插件及平台同期技术目录。06-27 媒体稿只用于排查底座/插件日期。 |
| SRC-XIAOMI-MIMO | [小米公司一季报第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)列出 2025-04 首次推出小米 MiMo 开源推理模型。 | 不适用 | 该 MiMo 来源尚未出现。 |
| SRC-MINIMAX | 查 [MiniMax 技术博客](https://www.minimax.io/blog)、早期中文产品域及[公司发行文件第 202 页](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)。公司记载 05 月 abab5.5，06 月 Talkie，11 月语音模型。现行英文博客及旧中文 News 可定位最近档分别为 2026-06、2024-05。 | 受阻 | 发行文件给 Talkie 月份及产品身份，缺与当日关联的技术发布或版本原件。 |
| SRC-ARXIV | [窗内原始公告](../_sources/daily-20230701/ARXIV_CS_NEW_20230630010230.html.gz)实际 475/475，含 New/Cross/Replace。与同公告后置快照逐行匹配，对 12 类执行模型、系统、多模态、检索/Agent 主题筛选和撤回、纠错补检。[检索与筛选停点](../_sources/daily-20230701/DISCOVERY.md)。 | 已检查 | ViP artifact 首公开与 OSP 更新式见 §5。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [OBELISC: An Open Web-Scale Filtered Dataset of Interleaved Image-Text Documents](https://arxiv.org/html/2306.16527v1) | 2023-06-30 | 图文训练从孤立 pair 扩展到保留篇章顺序的图文交错样本，混合对照检验两种监督如何互补。3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DATA` [Ch27 数据分布就是优化权重](../../../../books/part-04-training-system/27-data.md#数据分布就是优化权重)。 |
| [An Efficient Sparse Inference Software Accelerator for Transformer-based Language Models on CPUs](https://arxiv.org/html/2306.16601v1) | 2023-06-30 | 模型剪枝模式与 INT8 CPU 点积宽度、计算布局及图融合协同，给 BERT 编码器部署提供端到端对照。2 + 2 + 2 = 6 | 标准完成 | 仅报告：当前证据适用旧一代 CPU 编码器服务与给定 runtime，保留同硬件比较及 latency 口径。 |
| [OSP: Boosting Distributed Model Training with 2-stage Synchronization](https://arxiv.org/html/2306.16926v1) | 2023-06-30 | 参数服务器将即时同步集中到部分重要梯度，以剩余梯度延后同步换取重叠，并把旧参数误差纳入更新设计。2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留调度及同配置对照，暂缓子集精确更新式隔离至 §5。 |
| [LLaVAR: Enhanced Visual Instruction Tuning for Text-Rich Image Understanding](https://arxiv.org/html/2306.17107v1) | 2023-06-30 | 固定视觉分辨率后，以 OCR 与图像描述生成文字密集视觉指令，定点检验监督与输入分辨率的收益。2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留匹配分辨率的局部结果与消融反例。论文正文与项目 release 日期已区分。 |
| [DNA-TEQ: An Adaptive Exponential Quantization of Tensors for DNN Inference](https://arxiv.org/abs/2306.16430v1) | 2023-06-30 | 量化先用张量分布选择指数编码，并将指数形式纳入点积执行，提出了从格式到算子的同一设计。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 量化为何不自动加速](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速)。 |
| [Towards a Better Theoretical Understanding of Independent Subnetwork Training](https://arxiv.org/abs/2306.16484v1) | 2023-06-30 | 在二次目标中将子网直接参加局部训练与只压缩通信分开，核查它们在优化上的不同近似。2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留指定二次目标及其定点条件，暂无证据外推到 Ch36 所讨论的模型训练。 |
| [KITE: Keypoint-Conditioned Policies for Semantic Manipulation](https://arxiv.org/abs/2306.16605v1) | 2023-06-30 | 从语言和图像先预测语义关键点，再让条件技能消费 RGB-D 几何，明确动作精度依赖的中间接口。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26 空间目标交给动作消费者](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#vlm-conditioned-controller)。 |
| [SRL: Scaling Distributed Reinforcement Learning to Over Ten Thousand Cores](https://arxiv.org/abs/2306.16688v1) | 2023-06-30 | 把 RL 推理、环境交互和学习拆成数据流上的独立角色以伸缩各自供给，给出规模和学习质量对照。2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 RL 数据流](../../../../books/part-04-training-system/36-distributed-training.md#agent-rl-从-trainer-中心演进为版本化-dataflow)。 |
| [Sparse Model Soups: A Recipe for Improved Pruning via Model Averaging](https://arxiv.org/abs/2306.16788v1) | 2023-06-30 | 从同一剪枝掩码分叉重训，再合并权重，保留稀疏结构又能使用多路训练差异。2 + 2 + 2 = 6 | 标准完成 | 仅报告：报告中的受限视觉对照支持固定掩码后分叉合并，部署加速没有对应实测。 |
| [CLIPAG: Towards Generator-Free Text-to-Image Generation](https://arxiv.org/abs/2306.16805v1) | 2023-06-30 | 从鲁棒化视觉语言打分器的输入梯度迭代合成，检验表示本身是否可以提供感知相关的生成方向。2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留直接优化像素的研究路线，生成质量和代价还不足以推荐替换已验证的生成器。 |
| [Pre-Training Multi-Modal Dense Retrievers for Outside-Knowledge Visual Question Answering](https://arxiv.org/html/2306.16478v1) | 2023-06-30 | 先用图像描述召回外部段落，再由段落生成问题和 hard negative，以弱监督预训练图像/问题与纯文本的非对称检索。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：该数据构造的质量和收益绑定 OK-VQA 证据检索任务。 |
| [Automatic Calibration and Error Correction for Large Language Models via Pareto Optimal Self-Supervision](https://arxiv.org/html/2306.16564v1) | 2023-06-30 | 以模型输出和外部弱标注共同拟合风险排序，让高风险例额外查询并保留校准的独立测试边界。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限闭集抽取与分类对照支持将风险作为复判信号，效果依赖外部监督质量。 |
| [CMATH: Can Your Language Model Pass Chinese Elementary School Math Test?](https://arxiv.org/html/2306.16636v1) | 2023-06-30 | 在中文数学题固定答案的配对样本中注入无关数值，把平均准确率与干扰敏感性分开。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：保留配对扰动及自动提取误差，现有评测方法无需因单数据集改写。 |
| [Probabilistic Linguistic Knowledge and Token-level Text Augmentation](https://arxiv.org/html/2306.16644v1) | 2023-06-30 | 比较 token 级替换、交换、插删与混合，并用 n-gram 选择变体，给出增广无普遍收益的反证。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：两份二元问句匹配数据和固定增广强度限制作一般训练选择的证据。 |
| [Deep Equilibrium Multimodal Fusion](https://arxiv.org/html/2306.16645v1) | 2023-06-30 | 通过多个模态分支及融合状态的固定点迭代，使融合深度随输入和求解精度变化。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：报告受测固定点融合模块及质量反侧，求解成本与收敛需在目标系统另验。 |
| [ZeroGen: Zero-shot Multimodal Controllable Text Generation with Multiple Oracles](https://arxiv.org/html/2306.16649v1) | 2023-06-30 | 将文字和图片打分分别转成解码约束，用动态权重调节控制信号与语言模型之间的取舍。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定到作者的受测图像描述与新闻设置，多路控制的质量与服务成本仍需实测。 |
| [Stop Pre-Training: Adapt Visual-Language Models to Unseen Languages](https://arxiv.org/html/2306.16774v1) | 2023-06-30 | 先保持视觉路径再学跨语言 token 表示对齐，一起检验理解迁移与检索退步。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测优化只推进视觉-语言理解，原文明确不适用需多语言 decoder 的生成。 |
| [Benchmarking Large Language Model Capabilities for Conditional Generation](https://arxiv.org/html/2306.16793v1) | 2023-06-30 | 量化条件生成评测中少样本示例、长度及指标选择对比较结果的影响，并给出缩减评估量的可检验范围。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留评分规则和抽样边界，现有评估章节已分开长度、模型族和任务切片。 |
| [One-2-3-45: Any Single Image to 3D Mesh in 45 Seconds without Per-Shape Optimization](https://arxiv.org/html/2306.16928v1) | 2023-06-30 | 把逐对象三维优化改为先生成多视角图像并由通用重建器一次提升到 3D，转移重复优化成本。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留依赖上游多视角一致性和相机仰角的设计约束，区分图像先验与真实观测。 |
| [Michelangelo: Conditional 3D Shape Generation based on Shape-Image-Text Aligned Latent Representation](https://arxiv.org/html/2306.17115v1) | 2023-06-30 | 先对齐形状、图像和语言的表示，再让条件扩散只生成形状 latent，分开表示建立和条件采样责任。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：给出有限生成与重建证据，缺支持通用 3D 几何和生产成本的比较。 |
| [Filtered-Guided Diffusion: Fast Filter Guidance for Black-Box Diffusion Models](https://arxiv.org/html/2306.17141v1) | 2023-06-30 | 使用图像域滤波在每步去噪前施加结构约束，避免依赖去噪器内部特征。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留黑盒条件下低层结构控制的机制及预处理代价。 |
| [An Efficient General-Purpose Modular Vision Model via Multi-Task Heterogeneous Training](https://arxiv.org/html/2306.17165v1) | 2023-06-30 | 用任务条件路由在不同标签的视觉数据上共享 MoE backbone，并用路由使用率测试适配和剪枝边界。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限视觉任务下支持选择性适配的空间，模型/训练参数口径与端到端效率分开。 |
| [SWARM Parallelism: Training Large Models Can Be Surprisingly Communication-Efficient](https://arxiv.org/html/2301.11913v2) | 2023-06-30 | 重要修订，增加包含 embedding 与词表投影 stage 的完整共享层模型通信对照，不重复评分。 | 深入完成 | 整合：`TRAIN-PIPELINE-PARALLEL` [Ch38 Stage Balance](../../../../books/part-04-training-system/38-pipeline-parallel.md#stage-balance-比平均-layer-数更重要)。 |
| [KDEformer: Accelerating Transformers via Kernel Density Estimation](https://arxiv.org/html/2302.02451v2) | 2023-06-30 | 重要修订，从已有推理/局部测试扩展到包含反向传播的 LRA 训练对照，不重复评分。 | 深入完成 | 仅报告：本次差额是小规模任务对照，保留训练单步时间和检索反侧，不扩展为其他模型的算法选择。 |
| [Effectiveness of Data Augmentation for Parameter Efficient Tuning with Limited Data](https://arxiv.org/html/2303.02577v2) | 2023-06-30 | 重要修订，在源模型、任务和数据增强方式上新增 LoRA 对照，显示 P-tuning v2 与 LoRA 对同一操作的收益可能相反，不重复评分。 | 深入完成 | 仅报告：新增的句级分类反侧限定到两种基座和五个任务，缺可推广的增广选择规则。 |
| [Bring Your Own Data! Self-Supervised Evaluation for Large Language Models](https://arxiv.org/html/2306.13651v2) | 2023-06-30 | 重要修订：复核跨指令数据来源与模型规模的解释范围，并厘清均值标准误适用的统计量；家族不重复评分。 | 深入完成 | 仅报告：论文澄清及扩张了既有对照的解释边界，现有实测不支持独立于数据来源和规模的一般结论。 |
| [Prompt Ensemble Self-training for Open-Vocabulary Domain Adaptation](https://arxiv.org/html/2306.16658v1) | 2023-06-30 | 在无标注目标域用视觉与文本提示协同生成伪标签，再用时间集成控制单轮预测波动。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：模型与数据只验证于已给出目标类名的图像分类，自训练能否跨任务仍无对照。 |
| [BinaryViT: Pushing Binary Vision Transformers Towards Convolutional Models](https://arxiv.org/html/2306.16678v1) | 2023-06-30 | 固定 1-bit 限制后，用多级空间降采样、分支、池化及残差缩放改变 ViT 的精度，检验架构对极低位宽的敏感性。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：报告只采用 ImageNet 精度与理论操作量，等待真正同配置端侧延迟才能选择部署形态。 |
| [Exploring the Representation Power of SPLADE Models](https://arxiv.org/html/2306.16680v1) | 2023-06-30 | 对同一个稀疏检索器换可训练的输出词表，发现倒排坐标能表征与词面无直接关系的排序信号。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：检索语义与倒排资源须分别验收，本文局限英语 passage corpus 与 SPLADEv2 配方。 |
| [Rapid-INR: Storage Efficient CPU-free DNN Training Using Implicit Neural Representation](https://arxiv.org/html/2306.16699v1) | 2023-06-30 | 先把训练图像压成独立小网络常驻 GPU，再在 GPU 上并行解码，换取少往返的输入路径。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：收益限数据可驻留且视觉任务容许近似重建，预编码及 GPU HBM 的机会成本需要复算。 |
| [Unified Language Representation for Question Answering over Text, Tables, and Images](https://arxiv.org/html/2306.16762v1) | 2023-06-30 | 用表行模板及全局／局部图像文字化把异质证据并入一套检索、重排和生成，减少跨模态表示维护。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：采用边界是证据可可靠文字化，图像原内容的缺失和表格关系错误仍需原模态复验。 |
| [Performance Analysis of DNN Inference/Training with Convolution and non-Convolution Operations](https://arxiv.org/html/2306.16767v1) | 2023-06-30 | 扩展 CNN 加速器模型到训练反向和 non-conv 执行，显示阵列扩展会把瓶颈挪给向量及访存路径。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留模型中的瓶颈迁移，实际生产硬件或 Transformer 比例需要对应算子图。 |
| [PFB-Diff: Progressive Feature Blending Diffusion for Text-driven Image Editing](https://arxiv.org/html/2306.16894v1) | 2023-06-30 | 沿 U-Net 表示层次融合原图及生成区域，再以词的注意力约束定位，检验局部编辑的语义与保真目标。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：指标方向不一致且需给 ROI 掩码，留作条件式扩散编辑的反例。 |
| [Leveraging Cross-Utterance Context For ASR Decoding](https://arxiv.org/html/2306.16903v1) | 2023-06-30 | 把跨话语历史提早放进 ASR 首遍 beam，以便前序上下文影响候选生成而非只重排已截定的候选。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：只保留 AMI 对照中的搜索路径与上下文边界，较少会话线索的语料不保证同幅改进。 |
| [The ELM Neuron: an Efficient and Expressive Cortical Neuron Model Can Solve Long-Horizon Tasks](https://arxiv.org/html/2306.16922v1) | 2023-06-30 | 用并存的慢快状态做长距序列的定长记忆，在分类任务区分更宽时间常数和单一状态的能力。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据是小模型长序列分类及模拟，不能换算成长上下文语言建模或加速。 |
| [Spatial Reasoning via Deep Vision Models for Robotic Sequential Manipulation](https://arxiv.org/html/2306.17053v1) | 2023-06-30 | 用视觉任务相关性给任务与运动联合搜索缩枝，把漏掉必要实体的失败率与求解时间联合验收。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：当前是模拟谓词与 LGP 的有限比较，保持低置信度扩候选和原求解器。 |
| [RAPGen: An Approach for Fixing Code Inefficiencies in Zero-Shot](https://arxiv.org/html/2306.17077v1) | 2023-06-30 | 对已定位的 C# 性能缺陷检索可复用的修复指令，而非原样放入整段历史补丁。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：论文比较建议和补丁相似度，实际性能与功能回归仍需执行基准。 |
| [Re-Rank - Expand - Repeat: Adaptive Query Expansion for Document Retrieval Using Words and Entities](https://arxiv.org/html/2306.17082v1) | 2023-06-30 | 先用神经排序改善待反馈集合，再按词与实体扩展并增量复用检索候选，检验初排误差是否必须传入二次召回。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：报告采用文档检索实证，新增 ranker 开销及整条 RAG 的答案质量另验。 |
| [Generate Anything Anywhere in Any Scene](https://arxiv.org/html/2306.17154v1) | 2023-06-30 | 将个性化主体的身份先验与空间约束解耦，比较训练时变换、预训位置适配层与区域采样的作用。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：主体保持与定位效果绑定构造的布局和基线，区域扩散外推需另证。 |
| [Language Models as Knowledge Embeddings](https://arxiv.org/html/2206.12617v3) | 2023-06-30 | 重要修订：删除 FB15k-237 上跨指标都更优的矛盾表述并收紧对传统结构方法的比较；家族不重复评分。 | 深入完成 | 仅报告：该修订纠正的是由描述编码支撑的图谱推断范围，没有改变长期检索机制。 |
| [Lossy Image Compression with Conditional Diffusion Models](https://arxiv.org/html/2209.06950v5) | 2023-06-30 | 重要修订：增补 X-prediction 解码参数化以及步数、重建质量和有界耗时对照；家族不重复评分。 | 深入完成 | 仅报告：视觉有损编码保留为 conditional diffusion 的端到端设计参照；Neural decoder 用时需与实码流解压区分。 |
| [Temporal Robustness against Data Poisoning](https://arxiv.org/html/2302.03684v2) | 2023-06-30 | 重要修订：扩大时间切片基分类器的消融，明确干净准确率与时序污染稳健下界的取舍；家族不重复评分。 | 深入完成 | 仅报告：特定新闻分类证据和受限认证保留在报告，不能据此授予生成模型训练安全。 |
| [Can AI-Generated Text be Reliably Detected?](https://arxiv.org/html/2303.11156v2) | 2023-06-30 | 重要修订：扩充检测稳健性负面证据，并把全变差约束延伸到给定 PRG 假设下的高效检测；家族不重复评分。 | 深入完成 | 仅报告：支持将内容检测作为弱证据，论文范围不单独决定真实性、身份或生产处置。 |
| [Defending Black-box Classifiers by Bayesian Boundary Correction](https://arxiv.org/html/2306.16979v1) | 2023-06-30 | 预训练分类器保持冻结，用后置概率校正防御；与较早骨骼分类版本对照，新增直接图像分类证据。2 + 2 + 2 = 6 | 深入完成 | 仅报告：视觉小任务的防御模型要增加推理与训练，不能据同族骨骼重复实验或作者鲁棒率保证生产安全。 |
| [Detect Any Deepfakes: Segment Anything Meets Face Forgery Detection and Localization](https://arxiv.org/html/2306.17075v1) | 2023-06-30 | 将冻结 ViT-H 的多尺度适配与重建辅助监督用于定位，检验定位和判别、域内和域外指标分开验收。2 + 2 + 2 = 6 | 深入完成 | 仅报告：跨数据集结果较弱，内容检测单独不能判定来源。 |
| [A geometrically aware auto-encoder for multi-texture synthesis](https://arxiv.org/html/2302.01616v3) | 2023-06-30 | 重要修订：Table 1 更正两方法耗时次序，Eq. (10) 补齐正文已有的几何 SSL 项。家族不重复评分。 | 深入完成 | 仅报告：报告保留纠正后的同任务耗时与质量，2D 示例纹理不足以改变一般生成模型的选型。 |
| [Increasing Performance And Sample Efficiency With Model-agnostic Interactive Feature Attributions](https://arxiv.org/html/2306.16431v1) | 2023-06-30 | 把专家纠正的局部特征归因作为反馈对象，通过合成邻域样本影响受训模型的局部依赖。2 + 2 + 2 = 6 | 标准完成 | 仅报告：反馈可信度与扰动范围支配作用。实验只覆盖小模型和表数据。 |
| [Palm: Predicting Actions through Language Models @ Ego4D Long-Term Action Anticipation Challenge 2023](https://arxiv.org/html/2306.16545v1) | 2023-06-30 | 将帧叙述和显式历史动词/名词作为两个可删减的语言接口，定点观察其对未来动作预测的影响。2 + 1 + 2 = 5 | 标准完成 | 仅报告：单挑战、上下文预算和识别误差绑定，保留模态接口的局部证据。 |
| [Beyond CO2 Emissions: The Overlooked Impact of Water Consumption of Information Retrieval Models](https://arxiv.org/html/2306.16668v1) | 2023-06-30 | 尝试把检索训练、建库和服务的用水分成机房冷却及用电上游，让同一能耗在地点、时段和电力结构变化时可重算。2 + 2 + 2 = 6 | 标准完成 | 仅报告：此处是给定 WUE/PUE 和模型运行记录下的估算，实测核算和容量安排仍需本地数据。 |
| [Spectral Batch Normalization: Normalization in the Frequency Domain](https://arxiv.org/html/2306.16999v1) | 2023-06-30 | 同一 CNN 的特征在频域归一化以改变幅度分布，比较叠加普通 BN 及计算代价。2 + 1 + 2 = 5 | 标准完成 | 仅报告：频域归一化的准确率收益只对应受试 CNN，FFT 开销和高学习率退步限制泛化。 |
| [ID-Pose: Sparse-view Camera Pose Estimation by Inverting Diffusion Models](https://arxiv.org/html/2306.17140v1) | 2023-06-30 | 把冻结的视角条件扩散模型当反问题评价器，用多图一致性优化未知相对位姿。2 + 2 + 2 = 6 | 标准完成 | 仅报告：估计质量与已知参考、输入物体分布和逐实例去噪成本绑定。 |
| [On-device diffusion plugins for conditioned text-to-image generation](https://research.google/blog/on-device-diffusion-plugins-for-conditioned-text-to-image-generation/) | 2023-06-30 | 将静态图像条件编码移出每一个去噪步，并比较端侧生成质量与总延迟。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 Cache、rollback 与 exactness](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cacherollback-与-exactness)。 |
| [Announcing the first Machine Unlearning Challenge](https://research.google/blog/announcing-the-first-machine-unlearning-challenge/) | 2023-06-30 | 把忘却效果、保留效用及相对全量重训时限绑入同一评测协议，并公开玩具任务起始包。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 “不再回答”不是 Deletion Evidence](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#不再回答不是-deletion-evidence)。 |
| [Log-linear Guardedness and its Implications](https://arxiv.org/html/2210.10012v2) | 2023-06-30 | 重要修订：把后置二分类仍受保护的命题放到固定离散化的对数线性探针族。家族不重复评分。 | 深入完成 | 仅报告：保护保证只覆盖给定探针族及二值属性，实际下游泄露须按生产评分接口核验。 |

## 4. 证据与知识整合

### [OBELISC: An Open Web-Scale Filtered Dataset of Interleaved Image-Text Documents](https://arxiv.org/html/2306.16527v1)

精确首版的标题写作 OBELISC，当前材料名 OBELICS 是同家族后来的命名。2023-06-30 公告 New 第 24 行给出日期。v1 §3 在整理网页 DOM 后保留图文顺序，§3.5 处理可识别的 opt-out、URL、图片集合和段落重复，不能据此认证全量同意、匿名或无污染。§5 Fig. 7 在同一 9B 模型路线比较 LAION pairs、网页交错序列及混合。序列 token 数匹配，图像数不同。交错网页的 VQA 优势与仅 pair 在部分 caption、classification、OCR 上的优势可同时成立。Appendix A.3 Table 8 的混合配比按有效 token 各占 50%，单源各用 32 张 80 GB A100，混合用 64 张，三组有效 batch 相同。80B Table 1 与 Flamingo 的比较仍有数据、骨干、prompt ensembling 及训练进度差别。Books 在 `TRAIN-DATA` 的[数据配比段](../../../../books/part-04-training-system/27-data.md#数据分布就是优化权重)落实样本包装、图像曝光和 tokens 分账，以及依目标任务比较监督混合的取舍。

### [An Efficient Sparse Inference Software Accelerator for Transformer-based Language Models on CPUs](https://arxiv.org/html/2306.16601v1)

2023-06-30 公告 New 第 54 行。v1 §3.1–3.4 让 4×1 权重块对齐 INT8 VNNI 的累加维度，以重排激活布局和图算子融合减少跨核及中间往返。Fig. 3 中 QK 点积及后续的 scaled dot-product attention 仍是 dense。§4.3／§5.2 Table 6 的同 Xeon DeepSparse 对比在 16–384 tokens 的稀疏 DistilBERT、BERT-Base 和 BERT-Large 上报告 1.3–1.4× 几何均值、1.5–1.8× 最大值。BERT-Mini 无这一基线，BERT-Large 双方的稀疏模式不同。各模型有代理延迟门槛，原文容许某些配置的最佳延迟超过代理门槛后按最佳可达延迟报告吞吐。可采信的是在这些编码器、ISA 和运行配置下，块形状要与执行路径共同设计。具体倍数留作 CPU 受限对照。

### [OSP: Boosting Distributed Model Training with 2-stage Synchronization](https://arxiv.org/html/2306.16926v1)

2023-06-30 公告 New 第 190 行。v1 §§3–4 将高重要性梯度保留在同步路径，低重要性梯度放入可与下一轮计算并行的路径，并用本地梯度做临时参数校正。§4.2 相邻文字将暂缓子集的预更新描述为使用本地梯度，式 (6) 的写法却使用全局梯度符号。式 (7) 又把本地替换为真正的全局量合并。[v2](https://arxiv.org/html/2306.16926v2) 同一冲突仍在，作者原件及 [ICPP 记录](https://icpp23.sci.utah.edu/accepted-papers/)没有提供可访问的勘误或实现。报告采用的是分阶段同步的调度及原文受限实验，更新式保留在 §5。§5 只在同机架 8 worker + 1 参数服务器、10 GbE、Tesla T4 上比较 ASP、BSP 和 R²SP，NLP 是 BERT-base 的 SQuAD1.1 微调。Fig. 6–8 将吞吐、准确率/F1 与训练到达质量的时间分开观察。对 LLM 预训练、collective 同步和不同拓扑的结论仍无对应证据。方向归 `TRAIN-DISTRIBUTED-TRAINING` [Ch36 的异步训练段](../../../../books/part-04-training-system/36-distributed-training.md#异步训练必须分开-throughputfreshness-与-objective-ownership)。

### [LLaVAR: Enhanced Visual Instruction Tuning for Text-Rich Image Understanding](https://arxiv.org/html/2306.17107v1)

2023-06-30 公告 New 第 259 行。[作者项目说明](https://llavar.github.io/)列有 06-29 的数据、代码和模型 release 标签，标签本身没有提供更早的同版正文。v1 §3 以 OCR 处理 422K 文字密集图像，并用来自两个 OCR 识别器的文本与图像描述为 GPT-4 合成 16K 对话。图像描述为避免重复读字做遮盖/修复再经 BLIP-2 生成，正文记录 caption 仍会幻觉。以 §5.1 Table 2 同为 336² 的模型为主要对照。Table 3 的 OCR-VQA 在单独新增预训练数据设置为 26.1，同时增添指令设置为 23.8。该反例保留了监督来源与任务切片应单独验收的约束。[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)已经按分辨率与 OCR 读出区分表示效果。当前作者证据支持的是 LLaVA 系列特定配方的 SFT 侧对照，技术数值留在日报。

### [DNA-TEQ: An Adaptive Exponential Quantization of Tensors for DNN Inference](https://arxiv.org/abs/2306.16430v1)

New #5。精确 v1 §III-B/C 每层给权重和激活共享指数底数，离线按分布拟合和量化误差选底数、系数与 bit width。点积用指数加法与有符号计数归并主项，但偏移交叉项及最终缩放仍付 LUT、累加和乘法。§IV Table IV 的 Transformer 是英德翻译，FP32/INT8/DNA-TEQ 的 BLEU 为 27.93/27.87/27.11。两个视觉模型使用 ImageNet top-1，不能把 0.82 BLEU 点标成统一的相对百分比。能耗是 32 nm 逻辑综合与 CACTI 存储模型的一次操作加权，未报告整机推理能耗或端到端 LLM 延迟。[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速)已有表示、scale、数据搬运和目标算子须共同满足的约束，数字留在本日报。

### [Towards a Better Theoretical Understanding of Independent Subnetwork Training](https://arxiv.org/abs/2306.16484v1)

New #10。精确 v1 §§2–4 在 full-batch、每轮一个本地步骤、有限维对称二次目标中，先用 sketch 选择参数再求梯度，返回时再次施加 sketch。即使 sketch 本身无偏，期望梯度也从 `L x − b` 变成对 `C L C x − C b` 的平均，因此普通压缩通信的无偏性不能直接搬用。Theorem 1 的插值结果依赖总体 Hessian 正定、对称交叉项半正定及给定步长界，并要求文中的交叉项满足 `E[B L B] ≼ θ W`。§4 在非插值时出现由 sketch 与客户端差异决定的极限偏差，小步长不能一般消除。Appendix D／Fig. 1 的验证是合成二次问题，并未测真实 Transformer 或网络吞吐。

### [KITE: Keypoint-Conditioned Policies for Semantic Manipulation](https://arxiv.org/abs/2306.16605v1)

06-30 New #55 给出 arXiv 公告日。[精确 v1](https://arxiv.org/html/2306.16605v1) §3 让 grounding 模型把文本目标指向二维图像点，再通过 RGB-D 点云标注向技能执行传递空间约束。§4 表 1 桌面任务每个难度只做 12 次，Tier 3 四动作成功率 0.58，Table 2 对未见可变形物体仅 0.54。Appendix A 的 RobotMoo 复现沿用作者技能库，PerAct 体素大小也做了适配。现有 Ch26 已分别写明二维语义关键点、坐标标定、低层动作专家消费带深度空间目标的接口，本次保留特定技能库对照。[作者项目页](https://sites.google.com/view/kite-website/home)给出了论文和仓库链接，页面没有更早公开同版正文的原生日期。

### [SRL: Scaling Distributed Reinforcement Learning to Over Ten Thousand Cores](https://arxiv.org/abs/2306.16688v1)

06-30 New #98 给出 arXiv 公告日。[精确 v1](https://arxiv.org/html/2306.16688v1) §3 将环境步进、策略批推理和 learner 分开调度。观测与动作走请求/响应流，训练样本走并行传送和缓冲，参数服务按版本发布策略。§5.1.3 Fig. 8 比较一套 runtime 里的三种放置，actor CPU 数和推理 GPU 放置不同。§5.2 的 Rapid 对比没有对方资源与源码，不能把论文折算的到达学习阶段时间写成同费复现。本文策略网可在每个 trainer 完整复制，迁移到大模型 rollout 须另算模型驻留、通信与策略滞后。Ch36 的 RL 组件数据流和分角色服务段已承载角色解耦及策略发布边界。本文给出旧系统设置的受限旁证。

### [Sparse Model Soups: A Recipe for Improved Pruning via Model Averaging](https://arxiv.org/abs/2306.16788v1)

New #138。精确 v1 §3.1 从同一剪后掩码分叉重训，平均合并后作为下一轮剪枝起点。固定掩码使被剪坐标在合并后保持零。独立完成多轮剪枝后再平均可能得到不同支持集，Table 1 的 IMP-AVG 也较弱。ImageNet ResNet-50 在 90% 稀疏度、10 分支 uniform 平均是 74.96±0.16，延长单分支重训 IMP+ 是 74.50±0.09。Table 2 标注理论加速，分支需要累积训练预算，实施并行可以节省等待而不能抵消计算消费。§3.2 负例显示从过远的重训轨迹平均可能破坏性能。Table 10 另有 WMT16 单次剪枝翻译对照，前述两个精度读数只对应受测视觉设置。

### [CLIPAG: Towards Generator-Free Text-to-Image Generation](https://arxiv.org/abs/2306.16805v1)

New #145。精确 v1 §3 冻结文本编码器，在视觉分支做稳健微调，再将更贴近感知的图像梯度交给已有 CLIP 引导方法或直接迭代 RGB 像素。§4.2 与 Appendix A.3／D 的直接生成需要反复前后向，其中一个设置用 1,000 次更新，并从 GMM 或高斯初始化产生候选。Table 2 的 COCO FID 42.3 高于 DALL·E 的 27.5 和 GLIDE 的 12.2。CLIPScore 会受评价编码器偏好影响，参数数少不能替代同样质量下的延迟或能耗。选择限受测视觉语言梯度与任务，正文没有给完整代价对照。

### [Pre-Training Multi-Modal Dense Retrievers for Outside-Knowledge Visual Question Answering](https://arxiv.org/html/2306.16478v1)

New #8。§4 把图片先转成描述，由 BM25 召回 Wikipedia 段落，经名词短语、问句生成和 QA 反查后产出对比样本。§5 Table 1 在 OK-VQA 测试集上的监督 P@5 为 0.4274，未做这种预训练的 BERT-LXMERT 为 0.3329。Zero-shot 要单独比 BM25，受益包含额外合成样本和语料。P@5 衡量支持段落检索，不能据此推断答案端到端正确。

### [Automatic Calibration and Error Correction for Large Language Models via Pareto Optimal Self-Supervision](https://arxiv.org/html/2306.16564v1)

New #43。§3–5 以多目标损失学习 harmonizer，比较外部程序化标签与模型输出。Table 1 的 SemEval GPT-4 上，POLAR ECE 0.0792，Snorkel 0.0683，蒸馏 0.0627，不能沿用表注的全部胜出措辞。动态重问只在 CDR 的两个模型上做，错误率与更新触发是不同指标。监督函数噪声、覆盖、额外请求费用及非闭集生成迁移需各自检查。

### [CMATH: Can Your Language Model Pass Chinese Elementary School Math Test?](https://arxiv.org/html/2306.16636v1)

New #68。§3 主要以零样本回答内的数值匹配验结果。200 条人工抽查给出提取 precision/recall 96%/98%，只能量化自动评分误差。§4.3 用每年级 10 题共 60 个原题，每题加 1–5 个无关数字条件，对比答案保留时的准确率轨迹。不能从当前题的扰动迁移到长期上下文或声称已测过程推理。

### [Probabilistic Linguistic Knowledge and Token-level Text Augmentation](https://arxiv.org/html/2306.16644v1)

New #73。§4–6 的 REDA 与 REDA-NG 对比未经扩增数据、直接 token 编辑和 n-gram 选样，两份中英二元问句匹配数据分样本规模。固定编辑率与样本扩增数，没有验证所有搜索设置。作者见到收益只出现在特定配置且 n-gram 附加改善有限，不能把该结论推广到生成式大模型训练。

### [Deep Equilibrium Multimodal Fusion](https://arxiv.org/html/2306.16645v1)

New #74。§3 用模态内投影、融合和反馈迭代求固定点，结合隐式求导。§4 Table 5 的 VQA-v2 在 Mutan 路径上 63.73→64.57，在 MCAN 路径上 67.02→67.38。Table 9 只观察受测 solver 残差，不能从收敛轨迹推出任意输入均能收敛，也不能用迭代公式推断端到端时延等价。

### [ZeroGen: Zero-shot Multimodal Controllable Text Generation with Multiple Oracles](https://arxiv.org/html/2306.16649v1)

New #77。§3 先用 token 文字约束处理候选，再用句级图像打分与动态控制权重重排。§4 Table 1 的 MS-COCO CIDEr 55.4，高于无监督 MAGIC 48.3，低于弱监督 CapDec 91.8。表中相对速度 ZeroGen 16.4× 对 ZeroCap 1×，低于 MAGIC 26.6×。作者设置的词候选和图像打分是计算成本的一部分，不能把免微调写成免推理成本。

### [Stop Pre-Training: Adapt Visual-Language Models to Unseen Languages](https://arxiv.org/html/2306.16774v1)

New #130。§2–3 在已有视觉语言系统上用翻译文本和跨语言 token 表示对齐适配，而非重跑图像预训练。Table 2 的 XVNLI 78.15、MaRVL 68.09；同时 xFlickr&CO 检索落后 CCLM4M。所谓无图是语言对齐步骤，不代表前序训练不消费图像。比较对手分数来自已有评测，不能作为全链同算力实验。

### [Benchmarking Large Language Model Capabilities for Conditional Generation](https://arxiv.org/html/2306.16793v1)

New #140。§3–5 统一随机挑选少样本示例，比较少样本与微调在不同语言、任务及输出长度上的表现。Table 2 保留长文本和多语切片，§5 讨论输出长度就能移动重叠指标。Fig. 2 的采样曲线在强弱差较大时显示小样本可降低测评开销，接近分数的模型需更多样本，不能把固定 500 作为所有任务最低样本数。

### [One-2-3-45: Any Single Image to 3D Mesh in 45 Seconds without Per-Shape Optimization](https://arxiv.org/html/2306.16928v1)

New #192。§3–4 由 Zero123 合成视角并用 SDF 重建器生成网格。Objaverse/GSO 每个 20 个测试形状且评估需尺度对齐。§4.3 的分解试验显示去掉两阶段视角选取后重建更不一致，仰角偏差会扭曲形状。作者的每对象耗时留在特定 pipeline，合成背面不能作真实几何证明。

### [Michelangelo: Conditional 3D Shape Generation based on Shape-Image-Text Aligned Latent Representation](https://arxiv.org/html/2306.17115v1)

New #262。§3 先由 SITA-VAE 将点云编码到与图文相关的潜空间，再用 ASLDM 学采样，decoder 还原几何场。§4 Table 1 的 ShapeNet 重建总体 IoU 0.966 对 3DS2V 的 0.955，Table 2 同时用独立 ULIP 与作者 SITA 分数；部分指标会继承对齐器偏好。训练需要有真值形状，不能推广到仅用图文语料或分布外精度。

### [Filtered-Guided Diffusion: Fast Filter Guidance for Black-Box Diffusion Models](https://arxiv.org/html/2306.17141v1)

New #271。§4 将上一轮估计的结构与指导图用于每步滤波。§6 Table 2 的 PLMS 增加采样 0.143 秒，而计入前处理后增加 2.817 秒。表内可选 DDIM inversion 为 52.013 秒，PLMS 与 DDIM 的基线和 FGD 均可承担这笔成本，应按同管线比较。§7 和 Fig. 11 的前景语义失败说明滤波结构不能替代目标语义对齐。

### [An Efficient General-Purpose Modular Vision Model via Multi-Task Heterogeneous Training](https://arxiv.org/html/2306.17165v1)

New #276。§3 让分类、检测、分割消费异质数据，各有任务输出头与专家路由。§4 Table 3 的 Router-only 用 0.4M trainable parameters，平均 70.3，落后全参 79.9。放开两名专家后 79.4；按低频专家裁剪保留 60.2M model parameters 的设置中平均仍为 79.9。参数量和 FLOP 不能代替运行吞吐或多任务长期能力保证。

### [SWARM Parallelism: Training Large Models Can Be Surprisingly Communication-Efficient](https://arxiv.org/html/2301.11913v2)

Replace #379 对应 [v2 提交历史](https://arxiv.org/abs/2301.11913v2)，直接父版为 [v1](https://arxiv.org/html/2301.11913v1)。§4.2 Table 2 在之前的两个四层对照上增加完整共享层模型，包含 48 次共享层应用和 embeddings，最后一个 stage 只持有词表投影。16 个 V100-PCIe worker、双向各 500 Mb/s，一批 6,250 个长度 512 的序列，完整模型单个 microbatch 1 条序列。同机架前后向折算的分钟/批为 SWARM 432.2、GPipe 420.0、1F1B 408.5、ZeRO-Offload 372.0。内核注入 100±50 ms 时为 452.9、602.1、569.2、372.0，All-Reduce 按单独列计量。v2 §4.4 的重平衡模拟、阶段数与成本对照可在 v1 §4.4 和附录 I、K 找到原证，本次只采用 Table 2 的新增完整模型对照。该对照的本章增量是把特殊 stage 和随时延变化的调度排序落实到验收，见 `TRAIN-PIPELINE-PARALLEL` [Ch38 Stage Balance](../../../../books/part-04-training-system/38-pipeline-parallel.md#stage-balance-比平均-layer-数更重要)。

### [KDEformer: Accelerating Transformers via Kernel Density Estimation](https://arxiv.org/html/2302.02451v2)

Replace #388 对应 [v2 提交历史](https://arxiv.org/abs/2302.02451v2)，直接父版为 [v1](https://arxiv.org/pdf/2302.02451v1)。v2 §4.4 Table 3 新增五个 LRA 任务，以 2 层小 Transformer 做训练。KDEformer 平均准确率 57.15，低于 Reformer 57.22，高于精确 Attention 56.45。Retrieval 单项从精确 Attention 的 81.07 降至 73.52。Text 单批从 0.479 s 降到 0.058 s，比较的是前后向单步。§4.4 未注明硬件，整程训练到目标质量仍需另证。v2 的新增任务证据不能直接移植到 LLM、长上下文生成或生产 SLO。方向归 `MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md)。

### [Effectiveness of Data Augmentation for Parameter Efficient Tuning with Limited Data](https://arxiv.org/html/2303.02577v2)

Replace #398 对应 [v2 提交历史](https://arxiv.org/abs/2303.02577v2)，直接父版为 [v1](https://arxiv.org/pdf/2303.02577v1)。v1 主表只比较 full fine-tuning 和 P-tuning v2，v2 §3／§5.1 Table 1 新增 BERT、RoBERTa 两组 LoRA。BERT 在 COPA 的纯样本与 back-translation 对照里，P-tuning v2 为 72.3→75.0，LoRA 为 72.7→67.0。增强只作用于 premise，按验证准确率选 epoch，各设置可单独调参。Table 1 未披露多随机种子不确定性。另有三次重复的表示相似度实验只比较 P-tuning 与 full fine-tuning，不能解释 LoRA 结果。方向归 `TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md)，本次保留证据边界。

### [Bring Your Own Data! Self-Supervised Evaluation for Large Language Models](https://arxiv.org/html/2306.13651v2)

Replace #456。比较[精确 v1](https://arxiv.org/html/2306.13651v1)、[v2](https://arxiv.org/html/2306.13651v2)与双方源码包后，26 个生效图文件的 SHA-256 均相同，三个显示公式去空白后相同。v2 §4.2 保留并细化 Cohere 基座对照，同时把跨指令数据来源的表述扩张为“regardless of source”。§6.2 把两种 Dolly-v2 规模的观察推广为效果似乎不随基座规模变化，补上原文范围限定后仍只涉及受测设置。§7.1 对 5,000 次句序置换澄清 0.002 是均值标准误的量级例示，实际报告中位数。中位数的估计误差及跨模型/数据泛化没有新增证据。涉及 [Ch66 平台评价系统](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)的既有证据边界，保留解释差异用于审阅，不据此改写通用统计准则。

### [Prompt Ensemble Self-training for Open-Vocabulary Domain Adaptation](https://arxiv.org/html/2306.16658v1)

New #80。精确 v1 §3.2–3.3 允许源域和目标域类别不同，但目标类别名称已知。§4.5 的 ImageNet 对照固定 CLIP ViT-B/16，PEST 准确率 78.7，MUST 为 77.7，ST 为 76.5。Table 6 的 Office 对照中，单视觉提示、单文本提示、双提示及再加时间集成逐项比较，双提示为 78.7，完整为 80.1。目标域输入参与训练，不能将该结果写成不接触目标数据的零样本分类。

### [BinaryViT: Pushing Binary Vision Transformers Towards Convolutional Models](https://arxiv.org/html/2306.16678v1)

New #92。精确 v1 §3 Table 3 的二值 DeiT-S 依次加入 global average pooling、分支、残差缩放和 pyramid，ImageNet top-1 从 48.5 变为 67.7。§4 Table 5 的最终二值 BinaryViT 是 70.6，FP32 两者均 79.9。Table 4 对部分 patch embedding 保留全精度，表中 OPs 及 FLOPs 分列。当前比较支持按位宽重新选模型布局，未给端侧实测吞吐。

### [Exploring the Representation Power of SPLADE Models](https://arxiv.org/html/2306.16680v1)

New #93。精确 v1 §3.3 限制的是训练可用的检索输出词表，不能把其当自然文本出现次数。MS MARCO dev Table 2 的 RR@10：BM25 18.7、随机 150 token 的 SPLADE 23.4、随机 768 token 为 28.4、完整 SPLADEv2 为 35.5。移除停用词的结果也没有显著变差。结果既支持稀疏坐标能承载隐式信号，也说明小词表损失排序质量。索引大小及 posting 工作量的总体收益没有同设置端到端时延证据。

### [Rapid-INR: Storage Efficient CPU-free DNN Training Using Implicit Neural Representation](https://arxiv.org/html/2306.16699v1)

New #103。精确 v1 §III–IV 的编码是逐图拟合 INR，并额外剪枝量化；训练中 GPU 解码并生成增强样本。§VI Fig. 7–8 在 A6000 与 Intel 6226R 上以 ResNet-18 训练 10 epoch，对照原流程的 CPU/GPU 传输、解码和增强，论文报告相对 PyTorch 最大约 6×、相对 DALI 最大约 1.2×。这不是含完整逐图拟合的总时长。其显存份额相对原始图像的压缩比只在特定数据、分辨率和 MLP 下成立，训练准确率及空间边界会受重建影响。

### [Unified Language Representation for Question Answering over Text, Tables, and Images](https://arxiv.org/html/2306.16762v1)

New #125。精确 v1 §2.1–2.2 把表行线性化，用全局 caption 和局部对象/属性补回图像证据。Table 3 的 MultimodalQA overall EM/F1 为 59.8/66.1，ID 为 48.8/55.5。§3.3 另外报告文本证据只存约 186 MB，相对该对照 AR 的 78 GB 视觉特征，但算法及表示均不同。§5 承认 caption 与检测错误会向后传递，故不把配置比较归因于统一表示这一因素。

### [Performance Analysis of DNN Inference/Training with Convolution and non-Convolution Operations](https://arxiv.org/html/2306.16767v1)

New #126。精确 v1 §II–III 模拟 ASIC 上的 systolic + SIMD；训练模型包含梯度相关 non-conv，能耗基于实现工作流及访问模型。§VII-A Table VI 的 ResNet-50 batch 32 训练步中，non-conv 时间占 16×16 阵列 41.9%、64×64 时 59.5%。对应 FP32 训练与混合位宽的 batch 1 推理是不同配置。模拟明确揭示累计瓶颈随阵列扩大而变，未给生产芯片实测或 Transformer 外推。

### [PFB-Diff: Progressive Feature Blending Diffusion for Text-driven Image Editing](https://arxiv.org/html/2306.16894v1)

New #176。精确 v1 §4.2–4.3 复用预训练 latent diffusion，在去噪器多层交换保留侧和生成侧特征，并对 cross-attention 施加区位限制。Table 3 的 COCO 背景更换中，baseline→PFB+AM 的 CLIPScore 31.3→32.3，FID 12.0→13.4（低更好）。§6 需要用户提供掩码，Table 1 的基线掩码获取规则也不同。改动可在不微调的情形起作用，无法认定提升全部观测指标。

### [Leveraging Cross-Utterance Context For ASR Decoding](https://arxiv.org/html/2306.16903v1)

New #181。精确 v1 §3.3–3.5 对早遍 beam 使用语句历史并共享同样前缀的状态；§4–5 Table 3 区分预测历史和真实转录历史。AMI 的可用预测历史拉到 500 tokens，作者报告开发/测试错误率分别下降约 0.7、0.3 个百分点，较近的 50 tokens 已解释大部分改进。Tedlium-1 增益更小，且真实历史控制受部署可得性限制。该比较不代表未披露的线上延迟或更长上下文收益。

### [The ELM Neuron: an Efficient and Expressive Cortical Neuron Model Can Solve Long-Horizon Tasks](https://arxiv.org/html/2306.16922v1)

New #188。精确 v1 §2 在循环状态中组合不同时间尺度的衰减与非线性整合，§4.2 Fig. 5 对长/稀疏合成序列做时间尺度干预。§4.3 Table 1 的 16,384 步 Pathfinder-X 准确率是 ELM 77.3、Chrono-LSTM 51.85、S4 88.1、Mega 97.98。自注意力两项的 FAIL 是论文采用的配置。该证据说明状态时间尺度可产生重要差额，无法外推到语言建模或断言胜出于同资源的状态空间模型。

### [Spatial Reasoning via Deep Vision Models for Robotic Sequential Manipulation](https://arxiv.org/html/2306.17053v1)

New #232。精确 v1 §IV–V 用视觉模型给候选对象标任务相关性后缩小逻辑几何搜索。§VI-E 对 on-top 谓词调整阈值，Fig. 7–8 报告误删相关物体与 LGP 求解收益。§IV-C 用分数 > β 判为相关，§V-B 说明降低 β 会保留更多候选。§VI-E 末段用相反方向叙述阈值，应以判别式为准。遮挡和误删相关项会影响可行性，§V-A 描述了先求缩小集合、失败则回到全对象的独立退路。超过 40% 是论文较简单数据情形的观察，未验证跨场景实体闭环。

### [RAPGen: An Approach for Fixing Code Inefficiencies in Zero-Shot](https://arxiv.org/html/2306.17077v1)

New #246。精确 v1 §3 Fig. 4 从历史性能补丁抽取与具体代码线配对的文字指令，并在下一次请求检索提示。§4.2 Table 1 的逐字匹配是 RAPGen 38.6%、检索一例原补丁 28.8%、静态提示 26.5%。测试提供已定位的昂贵行，专家认可也只绑定原数据。没有从现有结果推出自动找出瓶颈、功能正确或性能达标。

### [Re-Rank - Expand - Repeat: Adaptive Query Expansion for Document Retrieval Using Words and Entities](https://arxiv.org/html/2306.17082v1)

New #247。精确 v1 §3–5 用 T5-3b 划分反馈与第二次排序。Table 3 在 Robust04 description 的 R@1000 为 BM25+RM3 后排序 0.750、先神经排序后 LEE 0.855，再做第二次神经排序仍 0.855、NDCG 则 0.687→0.715。Table 4 的自适应 LEE R@1000 为 0.834，CODEC 为 0.887（两次完整排序 0.883）。收益依查询及指标变化，没有端到端生成或 SLO 证据。

### [Generate Anything Anywhere in Any Scene](https://arxiv.org/html/2306.17154v1)

New #272。精确 v1 §4 用训练重定位/缩放减少学到的身份位置共现，推理接预训 GLIGEN 控制层。§5.1 Table 1 对 32 个单概念数据集求平均，位置框取自 DreamBooth 产物的检测，IOU 为 PACGen 0.795、GLIGEN 0.787、DreamBooth 0.395。多主体时文本对齐有下降（0.818 对 Custom Diffusion 0.841），§4.3、§5.3 也承认增强会引入拼贴等伪影，需另付区域采样。

### [Language Models as Knowledge Embeddings](https://arxiv.org/html/2206.12617v3)

Replace #341。比较[精确父版](https://arxiv.org/html/2206.12617v2)与 v3。官方注记说是修复数据泄漏后的文案更正。以精确 v2、v3 比较，本次变化是收窄比较的文案。§4 Results 的 v2 段落先称 FB15k-237 和 WN18RR 均在 MR、MRR、Hits@{1,3,10} 领先，末句又说 FB15k-237 落后结构基线。v3 把领先限定为 WN18RR，并保留该反例、Table 2 和两个数据集上的结构/描述差别说明。实验数字并未因此变成对任意知识图谱的泛化。该纠错影响何时以预训练文本编码替代结构特征，不增加后训练或系统收益。

### [Lossy Image Compression with Conditional Diffusion Models](https://arxiv.org/html/2209.06950v5)

Replace #350。比较[精确父版](https://arxiv.org/html/2209.06950v4)与 v5。v4 的训练/推断核心以 ε-prediction 写出；v5 方法新增从噪声状态直接预测干净数据，并在 §4 Fig. 2 和 Appendix H 将两种参数化分开量测。v5 主对照用 17 步 X-prediction 给 DIV2K 的码率–感知/失真比较。Appendix C 的 RTX A6000 运行以 24 张 Kodak 图像平均，只量 Neural decoder 的前向路径，不含熵解码。图中随机初始化还可改变纹理；相近 FID 或 PSNR 未必代表完全保真。

### [Temporal Robustness against Data Poisoning](https://arxiv.org/html/2302.03684v2)

Replace #389。比较[精确父版](https://arxiv.org/html/2302.03684v1)与 v2。v1 §5 已有时窗聚合、起始/持续时间边界与 16 个配置。v2 §5 Table 2 和 Fig. 7–9 新增仅最近 1 个月数据的基学习器与四个聚合规模，合计 20 组。用预训练 RoBERTa 提取新闻标题表示，1 个月的干净准确率 54.09%，12 个月为 53.15%。论证依赖记录的时间戳、指定的可污染时窗和受保护多数表决；结果只反映当期类别漂移下的基分类器，不支持无条件防污染。

### [Can AI-Generated Text be Reliably Detected?](https://arxiv.org/html/2303.11156v2)

Replace #400。比较[精确父版](https://arxiv.org/html/2303.11156v1)与 v2。v1 Theorem 1 已有理想分布间总变差限制和选定水印、分类器的脆弱性。v2 §3.3 Theorem 2 为多项式时间评分提出附带伪随机可区分误差的上界，取决于论文给定 PRG 模型。§4 Fig. 8 从 WebText 及 GPT-2 小到 XL 比较有限序列分布差异，估算与真实人类语言分布存在误差。§2 的新增实验以多类检测器记录分布变化后的性能衰减。可以用该修订解释检测不稳定为何需要非正文来源证据，不能用来证明所有检测均无效，或为未验证的工作负载授予清白/违规判断。

### [Defending Black-box Classifiers by Bayesian Boundary Correction](https://arxiv.org/html/2306.16979v1)

New #210。官方 v1 标注与 [2203.04713v6](https://arxiv.org/html/2203.04713v6) 文本重合；父类方法及骨骼动作对照已存在。本次独立保留 v1 §3.5 及 §4.1 对静态图像输入的后置防御扩展。Table 2 中，在受测 CIFAR-10／VGG-16 下，冻结基础模型的清洁准确率 93.6，增加后置防御后为 93.3。鲁棒结论只对应论文明确的评测威胁和额外训练/推理计算。Table 2 的 STL-10 一档也不全面胜过对照，需按具体输入分布独立验证。

### [Detect Any Deepfakes: Segment Anything Meets Face Forgery Detection and Localization](https://arxiv.org/html/2306.17075v1)

New #245。精确 v1 §3 定位更依赖受任务监督的中间特征与可训练 decoder，保留冻结的 SAM backbone。Table 1 的 FF++ HQ PBCA 为 96.64，SAM+Prompt 为 94.60。FMLD 的 IINC（越低越好）为 2.64，Locate 为 2.53。Table 3 跨数据集平均 AUC 53.40，不能用Table 4 的同数据评测分类 ACC 95.94 解释泛化；Face X-ray 跨数据集 AUC 为 51.81，但部分替代基线及切片另有优势。题名的广范围不用于定性真伪。

### [A geometrically aware auto-encoder for multi-texture synthesis](https://arxiv.org/html/2302.01616v3)

Replace #387。官方注记为 Table 1 更正。与[精确 v2](https://arxiv.org/html/2302.01616v2)对照，v3 MacroTextures 单 RTX 6000 的合成时长：TAE 从 0.0072 s 修为 0.085 s，Neural Texture 从 0.085 s 修为 0.0072 s。SIFID 和 LPIPS 未随这两行的耗时交换。Eq. (10) 的总损失新增写出正文已有的几何 SSL 项，§3.9 记录 60 万步、batch 8。结果支持同时验收质量和时延，不能延用 v2 的相对速度排名，也不能把裸合成时间替代含拟合的完整成本。

### [Increasing Performance And Sample Efficiency With Model-agnostic Interactive Feature Attributions](https://arxiv.org/html/2306.16431v1)

New #6。§4.1–4.2 把归因差额换算为局部邻域的合成目标，再以查询样本和合成样本重训。§5.1 Fig. 2–3 在线性/逻辑设置由数据生成真值提供归因，Fig. 4 的 Boston Housing 使用树模型近似作为老师。§5.2 Titanic 才采用手工领域规则，§7 承认实际专家反馈会错。要验证的是有足够准确的局部监督能否改变已知特征依赖，不能直接用于判断序列模型归因或保证更省真实学习成本。

### [Palm: Predicting Actions through Language Models @ Ego4D Long-Term Action Anticipation Challenge 2023](https://arxiv.org/html/2306.16545v1)

New #35。§2 将视觉 caption 和动作识别交给 LLM 作为两类历史表示，按相似性及多样性选示例。§3.2 Table 3 的动作编辑距离，只有历史动作为 0.9006，只有叙述为 0.9206，合并为 0.8934；动词单项并非合并最好。Table 4 的 GPT-Neo 与 GPT-2 对照同时改变示例数 8 对 3，模型能力与 prompt 容量不能混归。§3.3 Fig. 4 也保留历史动作识别失败的传播。

### [Beyond CO2 Emissions: The Overlooked Impact of Water Consumption of Information Retrieval Models](https://arxiv.org/html/2306.16668v1)

New #86。§3.1 把站内冷却用水与发电侧用水分别建模，后者使用 PUE、电源占比和相应发电用水强度。Table 1 的 MS MARCO-v1 对照沿用既有耗电估计，各方案有训练、索引、查询、扩展等不同阶段。在受测情景，TILDEv2 将原 TILDE 扩展换成 docTquery的整实验估算约 927 L，其中扩展阶段约 868 L。§3.4 Fig. 3–4 的 Brisbane 季节/时段效应亦是敏感性估计，不能当实测或通用排放因子。

### [Spectral Batch Normalization: Normalization in the Frequency Domain](https://arxiv.org/html/2306.16999v1)

New #216。§III 在常规 BN 外增加频域变换/归一化后再返回空间特征。§IV-C Table IV 的 ImageNet ResNet-50 对照训练 400 epochs、3 seeds、4×1080 Ti，末 block 增强 top-1 约 0.71 点，双普通 BN 约 0.10 点。§V Table V 较大学习率 0.5 在 CIFAR-100 可令 SBN 退步。Table VI 明确每 epoch 进展与运行时间不同，ResNet-50 的 Fourier 确实增加本地训练开销。

### [ID-Pose: Sparse-view Camera Pose Estimation by Inverting Diffusion Models](https://arxiv.org/html/2306.17140v1)

New #270。§3.2–3.3 用 Zero-1-to-3 在假设位姿下的噪声预测误差作为搜索信号，多图时加入成对关系。Table 2 的 OmniObject3D 两视图 15° 准确率为 48.77，对照 RelPose++ 有 mask 为 6.17；八视图加三角关系 52.38，对应无三角关系 49.65。§4.1 需符合白底/对象输入的处理和一个参考位姿，§5 报告单张 NVIDIA V100 的 100 步约 30 s，未支持无额外推理预算或通用视觉定位。

### [On-device diffusion plugins for conditioned text-to-image generation](https://research.google/blog/on-device-diffusion-plugins-for-conditioned-text-to-image-generation/)

官方 Atom 的 published 为 06-29 12:10 PDT，折合北京时间 06-30 03:10。谷歌作者的端侧发布介绍训练一个约 6M 参数、独立多尺度的时刻无关条件网络。一个图像生成只运行它一次，各步仍消费其输出并执行主 denoiser。Evaluation 的 5,000 张图像 face-landmark 对照用 Stable Diffusion 1.5。Galaxy S23 同为 20 步时，基座/ControlNet/插件是 11.5/18.2/11.8 s。V100 各用 50 步，不能用跨设备比值推断加速。总体质量表给 ControlNet/插件 FID 6.51/6.50、CLIP 0.31/0.30。精度、batch、并发和 SLO 未披露，条件可复用机制由 Ch24 的静态条件和逐步状态分工承载。持有静态条件的运行时路径已知，未独立复现手机测量。文中所引 T2I Adapter 与 06-15 GPU-aware 工作是前序材料，当前发布是针对移动端条件网络及设备测量。

### [Announcing the first Machine Unlearning Challenge](https://research.google/blog/announcing-the-first-machine-unlearning-challenge/)

官方 Atom 的 published 为 06-29 14:08 PDT，折合北京时间 06-30 05:08。发布原帖的 Announcing 段明确启动包当日可用。输入是既有年龄预测模型及 forget/retain 数据，输出是更新后的权重。评测设计检查 forget 质量与保留能力，运行速度须快于重新训练所需时间的给定比例。预告与 [starting kit](https://github.com/unlearning-challenge/starting-kit) 说明是竞赛协议及玩具任务，没给当日竞赛成绩或通用删除认证。正式赛期在后续日期。Ch66 已承载重训基准、遗忘探针、保留效用和验证边界。

### [Log-linear Guardedness and its Implications](https://arxiv.org/html/2210.10012v2)

Replace #357。v1 §2.2 用两个 logistic 判别边界保持线性的观察解释二元任务；[v2](https://arxiv.org/html/2210.10012v2) Definition 3.1 和 Theorem 3.2 将二元保护结论限定到固定 δ 的离散 log-linear 族、二元属性和下游二元硬标签，Appendix A.1 用组成封闭性支持，且假定下游线性决策不在分界超平面上平局。不能从线性边界相同推出连续得分的同一概率模型。v1 §2.3 已给多类反例，v2 §3.3 保留多类反例。§5 实测用 RLACE 近似保护条件。可支持的修订是比较模型输出接口与保护主张必须绑定同一探针族，不能宣称连续分数、任意后置模型或任意敏感属性均无泄露。

## 5. 缺口与下一步

下列为本窗终态保留项。相关缺失的原件与未决主张不用于正面证据、Books、无遗漏断言或安全及性能保证。取得替代材料时按定点重开条件局部恢复。

| 保留项 | 为什么保留 | 定点重开条件 |
| --- | --- | --- |
| Meta FAIR 论文目录 | 历史快照指针及官方 Engineering 日期界已经查过。旧论文索引回放未取得正文，后者覆盖工程文章。 | [06-30 Research 原件](https://web.archive.org/web/20230630025050/https://ai.facebook.com/research/)、[07-06 Publications 原件](https://web.archive.org/web/20230706190537/https://research.facebook.com/publications/)恢复回放，或有确切日期的官方研究实体。 |
| Qwen 早期技术目录 | 04 月模型公告、08 月首代开源和 09 月 API 公开日期各有原件。07-04 历史站没有技术列表数据。 | 同期通义技术公告或项目版本正文及原始公开日期。 |
| Moonshot 早期技术目录 | 06-30 落在公司成立与 Kimi 亮相之间，12 月存档不足以回溯首公开。 | 同期官方文章原件或研究目录的当日条目，能核对身份和首公开日。 |
| Z.ai 其他研究系列 | ChatGLM2 权重日期已核，现行列表没有同期其他系列的首发日期与技术正文。 | Z.ai 当日原始研究目录或具名版本稿。 |
| Seed 2023 总数差额 | 论文目录 total=12、11 个实体。按单条翻到终点仍有一个空槽；该槽无可复核身份、原文和公开日期。 | [Seed 原 API](../_sources/daily-20230701/DISCOVERY.md#机构目录原始结果)补齐该实体，或同窗原件明确被省略的条目和首公开日期。 |
| 百度 ERNIE 早期技术/插件目录 | 官方代码分支、技术博客和二季报可界定已知事件。06-21 升级的媒体线索不足以证明有 06-30 另外的实质变更。 | 06-30 带原生日期的百度官方技术公告、变更记录或原件。 |
| MiniMax 早期技术目录 | 发行文件支持 Talkie 为 06 月产品发布，博客及近档都没有同期技术实体。 | 公开于 06-30 的团队技术发布或可回放的同期目录。产品月级时间本身不触发重开。 |
| [ViP 代码首公开](https://arxiv.org/abs/2306.08842v2) | v2 是首次可确认的代码 URL 注记。Git 作者时间和 07-27 存档指针无法确认仓库首个公众可见日。 | 可核实的 public release 标签、仓库公开事件、作者公告或 06-30 可回放仓状态，定点重开 artifact。 |
| [OSP 暂缓子集更新式](https://arxiv.org/html/2306.16926v1) | arXiv v1/v2 的相邻文字与式 (6)/(7) 索引仍冲突。[正式 ACM PDF](https://dl.acm.org/doi/pdf/10.1145/3605573.3605650)未返回可读正文，未找到作者原实现或勘误。 | 获取作者勘误、可核验实现或正式论文对该预更新分支的消歧证据，单独重审该公式及 Ch36 推论。 |

窗外线索含 06-29 GlobalOpinionQA、ChatGLM2 权重更新、LLaVAR 资料发布、Meta 推荐卡和 09-07 混元 LLM 发布。若对应日报尚未处理，依原日期和实际时区定点恢复，当前日报保留原件指针。

## 6. 复核

复核者：独立复核代理 july_review、整日复核代理 /root
结论：通过

- july_review 核对 26 个候选的准入、精确版本、原始证据与 Books 处置。独立复抓两档公告并按 New、Cross、Replace 比对全部 475 组序号与 ID。抽检否定任务、小数教学与 MRI 领域边界，并完成 [Ch27、Ch38 实际写后复核](../_sources/daily-20230701/REVIEW_FIRST_BATCH.md)。对照后收紧图文对回退条件、SWARM v2 新增内容、BYOD 统计量及各代表性反例。
- /root 核对其余 28 项与全日来源停点，复查论文 v1、父子版本、Google Atom 和原帖、Anthropic 日期及两处新增已有覆盖位置。分层抽检了特定任务、应用与风险排除、政策及 UX 研究、Cross 领域边界、无实质版差、撤回和 ViP artifact 边界。样本包括 New #9、23、69、71、120、179、180、256、263，Cross #287、305，Replace #336、337、408、416、431、434、445、471、472。上述明确排除项按分层抽样复核，其他明确排除项保留在 [原始筛选记录](../_sources/daily-20230701/DISCOVERY.md)。复核推动补回两项 Google 事件，纠正 Anthropic 目录枚举、TAMP 阈值方向和退路、ID-Pose 计时设备及剩余替代版本说明。未解决的九项外部保留限于 §5 各指定原件和命题。
- 机器校验通过 V3 报告结构与一致性、42 项窗口测试、gzip 完整性、Markdown 本地引用及差异空白检查。
