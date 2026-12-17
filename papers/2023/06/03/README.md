# Daily Research — 2023-06-03

**规范：** V3
**窗口：** 2023-06-02 ～ 2023-06-02
**状态：** 进行中
**Books：** 纳入本次
**检查时间：** 2026-12-12T11:24:34+08:00

## 1. 结论

恢复的 arXiv 公告包含 817 个唯一 ID，其中 New 450、Cross 68、Replace 299。17 个候选已有作者证据，其中 5 项是重要修订。首批四个家族通过独立证据复核。Ch49 已补输入通道缩放、分组量化和内核消费的关系，并通过写后复核。Google 的当窗 REVEAL 博文复述 2022 年原稿的机制和结果。其余主题、机构历史覆盖及 Books 处置从 §5 继续。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)实取 1,459 条并检查北京时间 05-30～06-05。PRM800K 原件已按 06-01 窗处理，另一个近窗命中是网络安全资助公告。 | 未完成 | 从同期 Research 目录核可见历史及有无未进 RSS 的技术正文。 |
| SRC-ANTHROPIC | 实取 [Research](https://www.anthropic.com/research) 与 [News](https://www.anthropic.com/news)，定位 05-23 融资公告、06-13 问责评论。 | 未完成 | 两项具名公告不能代表本窗技术覆盖，继续找同期研究目录。 |
| SRC-GOOGLE-AI | [Research/Pubs](https://research.google/pubs/) 与 [DeepMind News 分页](https://deepmind.google/blog/page/11/)已取，定点恢复[旧官方博客 Atom](../_sources/daily-20230603/GOOGLE_RESEARCH_BLOG_ATOM_20230602.xml.gz)全 1 条。北京时间 06-02 的 REVEAL 博文与 2022 年 v1 去重。 | 未完成 | 机构出版条目与当窗 arXiv 同家族仍需核对。 |
| SRC-META-AI | 已取 [Research](https://ai.meta.com/research/)，本日 arXiv 榜有含 FAIR 作者的 Hiera 待核。 | 未完成 | 缺同期机构目录，Hiera 的首公开与作者 artifact 继续查。 |
| SRC-QWEN | 已取 [Qwen Blog](https://qwenlm.github.io/)首页。 | 未完成 | 核历史通义发布，当前博客的可见年份无法覆盖本窗。 |
| SRC-DEEPSEEK | 已取[官网](https://www.deepseek.com/)，定位[模型公开索引](https://github.com/deepseek-ai/DeepSeek-LLM)。 | 未完成 | 核早期技术发布边界，现行目录不足以给出本窗判断。 |
| SRC-MOONSHOT | 已取 [Kimi Platform Blog](https://platform.kimi.com/blog)现行目录。 | 未完成 | 可读时间从 2024 年开始，待核早期研究发布原件。 |
| SRC-TENCENT-HUNYUAN | 已取[官方 Research](https://hunyuan.tencent.com/research)页面。 | 未完成 | 页面壳需核动态目录及同期可见记录。 |
| SRC-ZAI | 已取 [Research](https://www.zhipuai.cn/zh/research)现行目录入口。 | 未完成 | 核 ChatGLM 当期原仓记录及技术文档边界。 |
| SRC-BYTEDANCE-SEED | 实取[官方论文查询](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=10&page_token=0&order_desc=true)的 2023 年第一页。 | 未完成 | 查剩余分页与 2023 技术博客，记录缺失实体。 |
| SRC-BAIDU-ERNIE | 已取 [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)现行目录。 | 未完成 | 定点核当期发布与 ERNIE 原仓。 |
| SRC-XIAOMI-MIMO | 已取 [MiMo 项目](https://mimo.xiaomi.com/)首页。 | 未完成 | 需核项目自身最早公开记录来界定是否适用。 |
| SRC-MINIMAX | 已取[官方 Blog](https://www.minimax.io/blog)分页起点。 | 未完成 | 核中文技术发布及当期正式公开边界。 |
| SRC-ARXIV | [06-02 原始公告回放](https://web.archive.org/web/20230602013024id_/https://arxiv.org/list/cs/new)覆盖 1–817/817，[去重、主题与初筛记录](../_sources/daily-20230603/DISCOVERY.md)保存原件和主要线索。 | 未完成 | 12 类主题、早稿补证、Cross 与相关 Replacement 需继续处理。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [AWQ: Activation-aware Weight Quantization for LLM Compression and Acceleration](https://arxiv.org/html/2306.00978v1) | 2023-06-02 | 用输入活跃度分配权重通道的相对量化精度，保留规则分组与可消费布局。2 + 3 + 3 = 8 | 深入完成 | 整合 `INFER-TENSORRT-LLM` [Ch49 校准人口与重构目标](../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准人口与重构目标不能互相代替)。 |
| [SnapFusion: Text-to-Image Diffusion Model on Mobile Devices within Two Seconds](https://arxiv.org/html/2306.00980v1) | 2023-06-02 | 在低算力推理中把去噪次数、单步网络和末端解码作为可单独调优和计时的成本。2 + 3 + 2 = 7 | 深入完成 | 暂缓：继续与 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)现有论点逐项比较。 |
| [Würstchen: Efficient Pretraining of Text-to-Image Models](https://arxiv.org/html/2306.00637v1) | 2023-06-02 | 将文本条件主生成与高分辨率恢复拆为不同潜空间，把一部分计算移至后段重建。2 + 3 + 2 = 7 | 深入完成 | 暂缓：继续与 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)现有论点逐项比较。 |
| [Exposing Attention Glitches with Flip-Flop Language Modeling](https://arxiv.org/html/2306.00946v1) | 2023-06-02 | 控制对最后一次写入的读取和干扰密度，将平均拟合与稀疏、密集外推错误分开。2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控合成任务能分离评价条件，错误机制尚未在自然语言模型中确证。 |
| [PreQuant: A Task-agnostic Quantization Approach for Pre-trained Language Models](https://arxiv.org/pdf/2306.00014v1) | 2023-06-02 | 将共用预训练模型量化与任务侧高精度局部纠偏分开，限制每个任务重新制备的范围。2 + 2 + 2 = 6 | 标准完成 | 仅报告：原对照是编码器任务和参数数量，低位训练/推理成本仍需独立实测。 |
| [Toward Understanding Why Adam Converges Faster Than SGD for Transformers](https://arxiv.org/html/2306.00204v1) | 2023-06-02 | 固定方向长度后量局部曲率，并检验逐坐标裁剪如何改变方向与优化进程。2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留局部曲率解释及其受测设置。 |
| [Transformers learn to implement preconditioned gradient descent for in-context learning](https://arxiv.org/html/2306.00297v1) | 2023-06-02 | 在线性回归任务族上说明预训练目标最优解如何对样本分布和样本量做预条件。2 + 1 + 3 = 6 | 标准完成 | 仅报告：结果限线性注意力、特定参数与任务分布，不能推及真实语言上下文。 |
| [FlexRound: Learnable Rounding based on Element-wise Division for Post-Training Quantization](https://arxiv.org/html/2306.00317v1) | 2023-06-02 | 让离线每权重除数调整舍入而共用最终网格，分开校准自由度和产物格式。2 + 2 + 2 = 6 | 标准完成 | 仅报告：实验证明确切方案的任务质量，未给相同硬件的运行性能对照。 |
| [Make Your Pre-trained Model Reversible: From Parameter to Memory Efficient Fine-Tuning](https://arxiv.org/pdf/2306.00477v1) | 2023-06-02 | 将参数高效适配设计为可逆结构，用训练重算减少激活保留，并保留接近基座的初始化。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测激活收益伴随数值精度、重算和任务质量条件。 |
| [StyleDrop: Text-to-Image Generation in Any Style](https://arxiv.org/html/2306.00983v1) | 2023-06-02 | 以不同内容的合成样本反复训练风格适配器，分开风格保持和参考内容泄漏。2 + 2 + 2 = 6 | 标准完成 | 仅报告：对照限 Muse 的风格适配、评审与任务，风格相似度存在混杂。 |
| [StableRep: Synthetic Images from Text-to-Image Models Make Strong Visual Representation Learners](https://arxiv.org/pdf/2306.00984v1) | 2023-06-02 | 用同一提示的多张合成图建立跨图正样本，并验证生成指导强度和下游特征质量的关系。2 + 2 + 3 = 7 | 深入完成 | 暂缓：继续核 `TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md) 中合成监督及样本族的具体差额。 |
| [Hiera: A Hierarchical Vision Transformer without the Bells-and-Whistles](https://arxiv.org/html/2306.00989v1) | 2023-06-02 | 使 MAE 保留单元同时成为局部注意力单元，逐项去掉需要填充和重叠的数据流。2 + 2 + 2 = 6 | 标准完成 | 仅报告：效率、准确率与掩码机制绑定该视觉预训练及实现。 |
| [Canary in a Coalmine v2](https://arxiv.org/html/2210.10750v2) | 2023-06-02 | 重要修订，新增隐私审计在模型宽度、训练隐私预算及验证成本下的边界。 不重复评分 | 深入完成 | 仅报告：新增受限分类审计，无法直接改变语言模型发布保障。 |
| [Bag of Tricks for Training Data Extraction from Language Models v2](https://arxiv.org/html/2302.04460v2) | 2023-06-02 | 重要修订，澄清填充排除并增加多项组合效果对照。不重复评分 | 深入完成 | 仅报告：保留特定审计协议下指标和组合边界。 |
| [Diffusion Policy v4](https://arxiv.org/html/2303.04137v4) | 2023-06-02 | 重要修订，不重复评分。robomimic 实际环境初始条件从一般描述的 50 个收窄到 22 个。 | 深入完成 | 仅报告：修订影响原评测的样本分母，方法与表格未改。 |
| [Emergent and Predictable Memorization in Large Language Models v2](https://arxiv.org/html/2304.11158v2) | 2023-06-02 | 重要修订，不重复评分。分析代码错误曾大幅高估早期 checkpoint 对最终模型记忆样本的召回。 | 深入完成 | 仅报告：纠正特定 Pythia 实验的风险解读，未定位依赖旧数值的 Books 正文。 |
| [Tree-Ring Watermarks v2](https://arxiv.org/html/2305.20030v2) | 2023-06-02 | 重要修订，将水印亮度扰动的测试定义从固定值改为区间采样。不重复评分 | 深入完成 | 仅报告：评价语义修订不构成在新数据上的实验或普遍鲁棒性。 |

## 4. 证据与知识整合

### [AWQ: Activation-aware Weight Quantization for LLM Compression and Acceleration](https://arxiv.org/html/2306.00978v1)

New #443。v1 §2.2 按输入通道搜索互逆缩放，先用通道尺度扩大重要权重再做统一分组量化，配对缩放作用于激活。激活均值提供主要信号，v1 式 (2) 同时允许权重幅值指标，表 2 单加权重信号的增益有限。表 3 的 LLaMA-7B、INT4 g128 下，AWQ 的 MMLU 5-shot 为 37.71%，RTN 为 37.37%，带重排 GPTQ-R 为 36.72%。同表的常识 QA 平均则是 GPTQ-R 67.05%，高于 AWQ 的 66.62%。§3.3 Fig. 6(a) 的单张 A100 80 GB 端到端 1.45× 对比的是 AWQ INT4 与当时官方 GPTQ INT3 内核，不能从中归因同位宽算法速度。Fig. 6(b) 定点改变尺度和零点读址，说明该 CUDA 内核的间接寻址成本，线上 batch、并发和 SLO 不沿用。Ch49 原有校准人口与输出目标的划分，本次在该处补入影响分辨率分配的互逆缩放及对应执行条件。[作者仓历史](https://github.com/mit-han-lab/llm-awq)标出 2023 年 7 月 TinyChat 发布，[MLSys 2024 正文](https://proceedings.mlsys.org/paper_files/paper/2024/hash/42a452cbafa9dd64e9ba4aa95cc1ef21-Abstract-Conference.html)的端侧框架与速度属于后续证据。

### [SnapFusion: Text-to-Image Diffusion Model on Mobile Devices within Two Seconds](https://arxiv.org/html/2306.00980v1)

New #445。v1 §§2–3 测出 UNet 单步瓶颈，再沿实际设备时延替换冗余块。较小的图像解码器使用教师生成成对训练样本。§4.2 对条件与无条件预测组合后的指导轨迹增加蒸馏目标。§2.2 表 1 在 iPhone 14 Pro、512×512 图片设置中分列 8 ms 文本编码、1,840 ms 的 8 次潜空间去噪和 116 ms 解码，三项相加为 1,964 ms。该和数是披露组件总计，冷启动、宿主集成、并发及完整应用开销未披露。§5 在 MS-COCO 上的 8 步对照限作者的采样与质量协议。附录的 A100 40 GB TensorRT 单精度结果另有运行配置，不能用来补手机端精度或测速细节。

### [Würstchen: Efficient Pretraining of Text-to-Image Models](https://arxiv.org/html/2306.00637v1)

New #291。v1 §3 与 Fig. 2–3 让 Stage C 在 16×12×12 的连续表示上做文本条件生成，Stage B 以该表示和文本为条件在较大 VQ latent 上迭代重建，Stage A 恢复图像。§4 在 512×512 的 COCO-30k 报告 FID 11.32，作者复测 SD 1.4 得 8.27。表 1 的 9,200 个 A100 GPU 小时明确只对应 Stage C，150,000 来自 SD 1.4 model card，训练范围、数据、预算和生成质量没有配平。Stage C 的 60 步之外还需 Stage B 8 步和像素解码。Fig. 7 显示 Stage B 在未见分辨率上出现重复图案，解释了高压缩方案为何仍须独立验收重建与实际生成总成本。

### [Exposing Attention Glitches with Flip-Flop Language Modeling](https://arxiv.org/html/2306.00946v1)

New #426。v1 §3 用写入、读出和忽略指令构造可验证序列，正确输出取最近写入。§§4–5 分开考察更稀和更密的分布外测试。Fig. 4 汇总 10,625 个 Transformer 模型在合成任务上的结果，测试不同位置编码、dropout 和注意力正则，部分改善在两种分布间存在取舍。除把外推数据直接用于训练的不同设置外，作者所测方案仍留错误长尾。小型注意力模型和合成序列可以支持这一诊断，但没有排除真实语言幻觉的其他机制。

### [PreQuant: A Task-agnostic Quantization Approach for Pre-trained Language Models](https://arxiv.org/pdf/2306.00014v1)

New #12。v1 §4 先量化未适配的预训练基座，再冻结多数权重，只为任务学习异常权重所在维度及所选激活尺度等少量参数。表 1 开发集的 RoBERTa-Large 中，4-bit PreQuant 为 1.47M 可训练参数、GLUE 平均 87.6，同位宽 QAT 为 302M、87.9。参数不计 embedding。该结果说明复用量化基座可以改变多任务产物制备成本，参数数量不能替代训练显存和同硬件完整延迟。

### [Toward Understanding Why Adam Converges Faster Than SGD for Transformers](https://arxiv.org/html/2306.00204v1)

New #88。v1 §§2–4 在同一点用给定优化器更新方向的归一化二次型诊断曲率，区分方向本身与步长。机器翻译的表 1 中 SGD 为 8.674583，裁剪较大 10% 梯度坐标后为 0.527104，Adam 为 0.252707。图 6 的训练曲线在机器翻译和自回归任务上给出对照。自适应方案只将裁剪值用于分子一阶矩，分母仍读取原梯度。局部 Hessian 读数和受测收敛曲线不能证明一个机制解释所有优化器或模型。

### [Transformers learn to implement preconditioned gradient descent for in-context learning](https://arxiv.org/html/2306.00297v1)

New #137。v1 §4 定理 1 的单层线性注意力、Gaussian 回归样本和参数化条件下，有全局最小值实现一步预条件梯度更新。高样本量时正的预条件因子近协方差逆，有限样本时有与协方差迹除以样本数相关的正则项。§5 的多层结论针对特定临界点，§7 也明确存在多个临界点。证据说明从任务分布学习的更新可以受统计约束，不能据此认定一般 Transformer 或自然语言上下文在执行同一优化器。

### [FlexRound: Learnable Rounding based on Element-wise Division for Post-Training Quantization](https://arxiv.org/html/2306.00317v1)

New #149。v1 §3 将逐元素的离线可学除数与公共量化格点分开，由块级重构决定每个权重应该落入的格点。§4.3 表 7 中 LLaMA-33B 的 WikiText-2 PPL 是 FP16 6.35、QDrop 设定下 AdaRound 10.39、FlexRound 6.82。该实验使用非对称逐通道权重和逐张量输入激活的 8-bit 设置，例外如 softmax/归一化的输入仍高精度。块级重构还消耗离线样本和反传，现有数字只支持质量比较。

### [Make Your Pre-trained Model Reversible: From Parameter to Memory Efficient Fine-Tuning](https://arxiv.org/pdf/2306.00477v1)

New #218。v1 §3–4 从适配器与近身份初始化构造可逆层，反传时重算中间激活。表 2 的 RoBERTa-Large、batch 32、seq 128、同为 FP16 时，常规反传 MEFT1 峰值 6.19 GB、激活 4.81 GB、GLUE 平均 89.6，可逆反传为 3.11 GB、1.73 GB、87.8。FP32 可逆设置为 3.63 GB、2.25 GB、88.9，改善部分质量但改了精度口径。报表不把激活节约当作峰值节约或训练加速，也不将重算视为数值无损。

### [StyleDrop: Text-to-Image Generation in Any Style](https://arxiv.org/html/2306.00983v1)

New #446。v1 §§3–4 让 Muse 的风格适配器先从参考图学习，随后生成并选择不同内容的图做第二轮适配。Fig. 8 的有限消融里，从单轮到 CLIP 反馈迭代，文本分数由 0.303 到 0.339，风格分数由 0.560 到 0.542。图像相似度会奖励参考图的内容泄漏，故两项指标要结合内容抽检，跨底座对照不能隔离迭代筛选本身。精确纸稿和[作者项目](https://styledrop.github.io/)按同家族处理。

### [StableRep: Synthetic Images from Text-to-Image Models Make Strong Visual Representation Learners](https://arxiv.org/pdf/2306.00984v1)

New #447。v1 §3 用同一文本提示采样多个图像，作为不同图之间的对比正样本。§4 表 5(a) 中 ViT-B/16 在 CC12M/35 epochs 的引导强度对照，较低 guidance 的 ImageNet linear probe 为 72.8，较高 guidance 为 70.8。相同生成器的引导选择会影响表征学习，单张图提示遵循度不能代替该指标。图像往往继承源生成模型的人口偏差；多样本生成成本和训练轮数需要计入，20M 合成对 50M 真实图像的样本数并非完整成本对照。

### [Hiera: A Hierarchical Vision Transformer without the Bells-and-Whistles](https://arxiv.org/html/2306.00989v1)

New #450。v1 §3.2 令空间池化核与步幅一致，并在 MAE 的有效掩码单元内做注意力，减少要填充的窗口。表 1 在 A100 FP16 上，分步消融由保留 `KV` pooling 的 374.3 img/s、85.6% 转为 mask-unit attention 的 531.4 img/s、85.6%。MViTv2 的首对照使用监督训练，整体差距含训练配方变化；局部核替换的耗时取决于 PyTorch 实现和输入配置。作者 [FAIR 仓](https://github.com/facebookresearch/hiera)及后续 ICML 条目与 arXiv 正文按同家族处理。

### [Canary in a Coalmine v2](https://arxiv.org/html/2210.10750v2)

Replace #598。与[直接父版 v1](https://arxiv.org/html/2210.10750v1)对比，主体段落与主实验表保持，v2 新增 Appendix A.1–A.5。幅度限定、模型规模变化、隐私预算和低误报区间都会改变受测诊断的有效性。Table 6 在单张 A4000 的局部计时明确排除了准备参考模型的预算，因此不用于审计全程成本。适用范围限受测视觉分类，不外推为语言模型或任意部署环境的隐私结论。

### [Bag of Tricks for Training Data Extraction from Language Models v2](https://arxiv.org/html/2302.04460v2)

Replace #662。对照[直接父版 v1](https://arxiv.org/html/2302.04460v1)，v2 §4 明确困惑度排除填充 token，避免输入编码细节直接改变审计指标。v2 §6.3 增加表 10 的单次组合实验，多项组合未体现显著的追加改善。其结论限给定前缀的 GPT-Neo 评估设置，不能用单次结果的近似分数推断公开 API 的资料泄漏率或者所有情况的重现性。

### [Diffusion Policy v4](https://arxiv.org/html/2303.04137v4)

Replace #688。与[直接父版 v3](https://arxiv.org/html/2303.04137v3)比较，v4 §V-B 新增脚注披露：代码错误令 robomimic 任务仅使用 22 个环境初始条件。一般评价描述中的 50 和 1,500 不能作为这些任务的样本规模。当前版本未更改主表。作者称基线采用同样口径，但正文亦列出部分基线来自已有论文，因此保留此次分母更正及证据归属，不把相对排序写成使用 50 个初始条件复现的结果。

### [Emergent and Predictable Memorization in Large Language Models v2](https://arxiv.org/html/2304.11158v2)

Replace #712。对照[直接父版 v1](https://arxiv.org/html/2304.11158v1) §4 表 3 与 v2 §§4、6 表 2(b)，同一 Pythia-12B 的最早 2,300 万序列 checkpoint 对最终记忆集合，召回率从 v1 的 0.918 改为 0.500，精确率从 0.500 改为 0.918。v2 将原因标为分析代码错误，并把“早期可可靠预测”改为大体负面。v2 Fig. 2 中，完全训练的 70M 模型预测 12B 的精确率 0.956、召回率 0.197，也说明高精确率不能作为未发现数据不会被记忆的依据。结论限给定 Pythia 数据、样本匹配与阈值，不能代替实际模型上的隐私保障。

### [Tree-Ring Watermarks v2](https://arxiv.org/html/2305.20030v2)

Replace #813。对照[直接父版 v1](https://arxiv.org/html/2305.20030v1)，§4.3 的亮度扰动描述从固定因子改为在区间内均匀抽样，评估表的数字与其他五种已测扰动保持。固定强度与分布内平均是不同的稳健性读数。本次记录评估口径的更正，原表不能同时支撑两种定义或任意图像变化下的来源判断。

## 5. 缺口与下一步

1. 从[原始发现记录](../_sources/daily-20230603/DISCOVERY.md#续跑入口)继续同窗 New、Cross。已读对应的完整榜单题摘，待将 `.00186`、`.00354`、`.00409`、`.00424`、`.00738`、`.00739`、`.00813`、`.00887`、`.00924`、`.00942`、Cross `.00452` 与 `.00802` 的精确 v1 证据落实为保留或排除。五项 Replace 已有正文，先独立校准这些增量及 779、780 的排除，再补查其余重要修订和安全信号。
2. 逐项收口 §2 机构原件，优先完成 Google Research Publications 的技术主题与首公开查漏、Meta Hiera 项目和公告去重、Seed 2023 官方目录的后页与缺失项。未恢复来源仅作覆盖缺口。
3. 逐项完成后批候选的证据与 Books 独立复核。SnapFusion、Würstchen 和 StableRep 的 Books 处置分别停在 Ch24、Ch27 现有论点比较。若有机制差额，先协调共享段落，再写后核查实际正文。

## 6. 复核

复核者：主协调会话（非本日报作者）  
结论：未通过

首批准入独立校准已通过，覆盖四项拟入选和微控制器应用、固定模型地理评价、临床预测三个排除样本。独立复核已对读 AWQ v1 式 (2)、Figure 6 的位宽边界及 Ch49 校准段实际落稿与相邻内容。SnapFusion 的 iPhone 分阶段计时、Würstchen 的单阶段费用与整体质量、Flip-Flop 的合成外推条件均已通过证据复核。V3 结构校验通过。后批候选、其余排除、机构覆盖及整日复核仍待完成。
