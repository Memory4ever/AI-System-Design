# Daily Research — 2023-07-04

**规范：** V3
**窗口：** 2023-07-03 ～ 2023-07-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-21T14:40:47+08:00

## 1. 结论

四份同期公告各有 423 个不同 ID（244 New、40 Cross、139 Replace），不是候选数。30 个家族中 29 项完成限定证据和独立复核，1 项修订差额有数值冲突、隔离不采用。SPAE、Shaped Transformer、HYDRA、mFTI 四项已分别整合到 Ch23、Ch17、Ch26、Ch29，实际书稿均完成写后复核。Act3D 已有覆盖，语言 CFG 的同估算算量对照只留日报。

首批已有两类具体边界：偏好排序的代理奖励提高并不保证 BLEU 同向，检索 rerank 的 pairwise 决策也不等于端到端吞吐提高；多模态编码中语义可交互性、重建质量与 token 数要分别验收，不从一个分数推导等预算优势。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 对 [官方 RSS](https://openai.com/news/rss.xml) 保留原 `pubDate` 重新筛北京 07-03；邻接 [06-29](https://openai.com/index/insights-from-global-conversations/) 和 [07-06](https://openai.com/index/frontier-ai-regulation/)。 | 已检查 | 仅限公开 RSS/研究条目。 |
| SRC-ANTHROPIC | [旧 News 目录](https://web.archive.org/web/20240117110819/https://www.anthropic.com/news) 的 `publishedOn`，06-29 GlobalOpinionQA 与 07-11 Claude 2 夹住本窗。 | 已检查 | 限公开目录。 |
| SRC-GOOGLE-AI | [两份近窗 DeepMind 回放与作者联查](../_sources/daily-20230704/INSTITUTIONS.md#机构作者联查)：博客 24 个带日期卡完全一致，最新 06-20；Google Research 旧 Atom 窗内 0，但 arXiv 有 PRP/SPAE、ReMaX（已独核）及署名排除。 | 已检查 | 不用博客零命中否认研究稿，不宣称当年全量召回。 |
| SRC-META-AI | 实读[官方博客近窗三页与确版作者署名](../_sources/daily-20230704/INSTITUTIONS.md#机构作者联查)；识别 #244 FAIR 合作稿。07-06 旧出版卡另核，不能代替首公开。 | 已检查 | #244 准入与证据通过；非 Meta 产品发布，不外推机构全量。 |
| SRC-QWEN | [07-04 通义原站回放](https://web.archive.org/web/20230704190429id_/https://tongyi.aliyun.com/)未返回同期技术目录；[2024 作者介绍](https://qwenlm.github.io/blog/qwen/)的版本表记 Qwen-7B 于 2023-08-03 开放，非本窗。 | 受阻 | 缺 07-03 当期研究目录、具名原件或可定日制品事件。 |
| SRC-DEEPSEEK | [官方组织仓](https://api.github.com/orgs/deepseek-ai/repos?sort=created&direction=asc&per_page=10)目前最早可见是 10 月仓；[政府说明](https://www.szlh.gov.cn/zmhd/wdzsk/content/post_12009943.html)仅给成立月份。 | 受阻 | 缺同期技术索引或研究来源启用原件，不判为不适用。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)和[作者仓](https://github.com/MoonshotAI)为定点入口；同期技术目录未恢复。 | 受阻 | 缺 07-03 可对读的官方稿或目录。 |
| SRC-TENCENT-HUNYUAN | 用户要求保持暂停，本窗不查入口或替代源。 | 受阻 | 只在授权恢复后重开本窗。 |
| SRC-ZAI | [8 条 GitHub 默认主线、5 个 Hugging Face 作者仓及 ChatGLM2 公开讨论](../_sources/daily-20230704/INSTITUTIONS.md#zai-确版停止点)已核实际分页、相邻时间和分支身份；北京 07-03 的已查范围内未见实质制品更新。 | 已检查 | 只限已查系列公开路径。未经归窗的提交字段不作首公开，不能代表全部制品。 |
| SRC-BYTEDANCE-SEED | [双 locale 与确版作者联查](../_sources/daily-20230704/INSTITUTIONS.md#机构作者联查)：显式英语请求仍是 10+1/11，按毫秒筛本窗为 0；中文响应独立为空。arXiv #393 已入表，作者单位 ByteDance，不擅指 Seed 子团队。 | 已检查 | 只核明确 locale 的返回；不把目录空白或旧 total 差异当机构无产出。 |
| SRC-BAIDU-ERNIE | [千帆历史模型版本](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u)明列 07-04 的 Lite-4K，非本窗；API 403 后实读 [develop](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-07-02&until=2023-07-04)、[release/v1.5](https://github.com/PaddlePaddle/ERNIE/commits/release%2Fv1.5/?since=2023-07-02&until=2023-07-04)两个网页的内嵌数据，区间均无记录或下一页。 | 已检查 | 限于公开模型版本表、技术入口和两分支；App 上架是应用分发线索，不据此认定同日模型更新。 |
| SRC-XIAOMI-MIMO | [MiMo 官方仓](https://github.com/XiaomiMiMo/MiMo)及[公司一季报](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)给首款开放 MiMo 模型在 2025-04。 | 不适用 | 仅针对 MiMo 来源。 |
| SRC-MINIMAX | [技术博客](https://www.minimax.io/blog)与[发行文件第 202 页](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)只为早期 abab5.5/Talkie/语音模型给月度里程碑。 | 受阻 | 无可核的 07-03 当期技术公告或论文目录。 |
| SRC-ARXIV | [2023 官方日程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L17-L41)、[四份实际 07-03 版](../_sources/daily-20230704/DISCOVERY.md#公告与窗口)逐对比对 New/Cross/Replace。已处置登记主题/Replace、64 个 New/Cross 作者联查及早发点检。 | 已检查 | 经非作者复核与具名隔离，不拿有界主题池等同逐件深审全部 423。 |
| 表外：[AquilaChat-7B 转换制品作者仓](https://huggingface.co/sammysun0711/aquilachat-7b-hf) | [公开 PR #6](https://huggingface.co/api/models/sammysun0711/aquilachat-7b-hf/discussions/6)服务器合并时点为 07-03 09:08:29 UTC，已与主线 SHA 和前版实物差异合证。 | 已检查 | [OpenVINO 文章](https://blog.openvino.ai/blog-posts/aquilachat-7b-language-model-enabling-with-hugging-face-optimum-intel)当前正文还标 Oct 5；不把后改内容当 07-03 制品证据。 |

## 3. 候选与判断

候选日期不变，独立证据及 Books 判断见 §6。仍有外部证据缺口的 `2304.13911v2` 仅保留既有日期及隔离记录，不计作正面证据。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Preference Ranking Optimization for Human Alignment](https://arxiv.org/html/2306.17492v1) | 2023-07-03 | 将同题完整偏好序列分解为逐级排序监督，比单一正负比较多利用次优样本之间的顺序；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Large Language Models are Effective Text Rankers with Pairwise Ranking Prompting](https://arxiv.org/html/2306.17563v1) | 2023-07-03 | 把生成完整排列或校准绝对相关性的要求替换为成对比较，暴露排序质量、初始顺序和模型调用量之间的取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Should you marginalize over possible tokenizations?](https://arxiv.org/html/2306.17757v1) | 2023-07-03 | 对同一字符串的多个 token 路径估计边缘概率，量化默认单路径评分何时是足够近的近似；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11](../../../../books/part-02-model/11-tokenizer.md#分词路径与模型概率不是同一件事) |
| [SPAE: Semantic Pyramid AutoEncoder for Multimodal Generation with Frozen LLMs](https://arxiv.org/html/2306.17842v1) | 2023-07-03 | 冻结词向量和语义引导得到可变长视觉词码，按位置平均各层嵌入以重建；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 共享离散编码协议](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#共享离散编码协议) |
| [Statler: State-Maintaining Language Models for Embodied Reasoning](https://arxiv.org/html/2306.17840v1) | 2023-07-03 | 将动作/查询的状态读口与文本状态更新分开，配对截断检验时序类任务受益；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Stay on topic with Classifier-Free Guidance](https://arxiv.org/html/2306.17806v1) | 2023-07-03 | 用条件与参照两路分布改变解码控制，且明确比较额外推理计算与更大单路径模型；2 + 2 + 3 = 7 | 深入完成 | 仅报告：已有两路状态与成本解释，保留较大单路的估算算量对照 |
| [Diff-Foley: Synchronized Video-to-Audio Synthesis with Latent Diffusion Models](https://arxiv.org/html/2306.17203v1) | 2023-07-03 | 将时序对齐加入跨模态表示，分开比较对齐分类器和 CFG；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [The Shaped Transformer: Attention Models in the Infinite Depth-and-Width Limit](https://arxiv.org/html/2306.17759v1) | 2023-07-03 | 给修正后的 attention 在宽深同步缩放时的初始化协方差条件，不将通常的宽度极限照搬到深网；2 + 1 + 3 = 6 | 深入完成 | 整合：`MODEL-TRANSFORMER-LAYER` [Ch17 尺度、几何与训练路径](../../../../books/part-02-model/17-transformer-layer.md#尺度几何与训练路径的条件控制) |
| [Accuracy Boosters v3](https://arxiv.org/html/2211.10737v3) | 2023-07-03 | 重要修订，不重复评分；低位宽训练的分块设置、翻译数据与硬件估算重新定义，不能沿用旧版跨表比较 | 深入完成 | 仅报告 |
| [Multilingual Finetuning with Translation Instructions v2](https://arxiv.org/html/2305.15083v2) | 2023-07-03 | 重要修订，不重复评分；细分两种语言均见时的有向监督覆盖，更新既有错误分解和单语指令对照 | 深入完成 | 整合：`TRAIN-SFT` [Ch29 多语校准](../../../../books/part-04-training-system/29-sft.md#多语校准标签分歧与解释监督) |
| [AquilaChat-7B v0.6 转换制品](https://huggingface.co/sammysun0711/aquilachat-7b-hf/commit/6a8efde5279fec095ac5f70f34796eb5cae33c5d) | 2023-07-03 | 转换器和 dtype 声明可改变而发布配置保留原特殊 ID；必须分验模型加载和 token 路径；2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [Learning Environment Models with Continuous Stochastic Dynamics](https://arxiv.org/html/2306.17204v1) | 2023-07-03 | 观测到离散状态的映射会改变主动补采所依赖的转移模型；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [HYDRA: Hybrid Robot Actions for Imitation Learning](https://arxiv.org/html/2306.17237v1) | 2023-07-03 | 稀疏位姿与稠密控制分责，只在稀疏段为模式误判时的稠密备用接口补监督，密集接触段不重标；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26 Action chunk](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#action-chunk) |
| [Modeling Parallel Programs using Large Language Models](https://arxiv.org/html/2306.17281v1) | 2023-07-03 | 同底座域适配暴露 perplexity、编译、测试和运行性能是不同验收量；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Citations as Queries: Source Attribution Using Language Models as Rerankers](https://arxiv.org/html/2306.17322v1) | 2023-07-03 | 冻结首阶段候选后，比较已有引用位置和完整配对监督的重排差；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Designing strong baselines for ternary neural network quantization through support and mass equalization](https://arxiv.org/html/2306.17442v1) | 2023-07-03 | 三值阈值对支持域和样本质量的取舍受训练、激活精度等条件影响；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FedBone: Towards Large-Scale Federated Multi-Task Learning](https://arxiv.org/html/2306.17465v1) | 2023-07-03 | 划分共享骨干和端侧任务头改变资源归属，不能把客户端降本当全栈降本；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Systematic Investigation of Sparse Perturbed Sharpness-Aware Minimization Optimizer](https://arxiv.org/html/2306.17504v1) | 2023-07-03 | 重要修订（同家族的系统扩展），不重复评分；记录结构掩码、被稀疏的梯度对象与单步计时，原 Sparse SAM 不重算 | 深入完成 | 仅报告 |
| [Class-Incremental Learning using Diffusion Model for Distillation and Replay](https://arxiv.org/html/2306.17560v1) | 2023-07-03 | 合成 replay 与 distillation 分开试验，二者收益并非每个阶段数下都可相加；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [X-RiSAWOZ: High-Quality End-to-End Multilingual Dialogue Datasets and Few-shot Agents](https://arxiv.org/html/2306.17674v1) | 2023-07-03 | 跨语实体校验建立可用监督，逐项 gold inputs 与端到端对话成功不能混报；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Look, Remember and Reason: Visual Reasoning with Grounded Rationales](https://arxiv.org/html/2306.17778v1) | 2023-07-03 | 以视觉 re-ID/跟踪中间监督验接地，不把生成解释直接当因果机制；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Act3D: Infinite Resolution Action Detection Transformer for Robotic Manipulation](https://arxiv.org/html/2306.17817v1) | 2023-07-03 | 保留深度证据，以局部重采样交换 3D 位姿提案的精度与预算；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26 几何先验与动作读口](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#几何先验如何进入表示监督与动作读口)，不单增段 |
| [Meta-Reasoning: Semantics-Symbol Deconstruction For Large Language Models](https://arxiv.org/html/2306.17820v1) | 2023-07-03 | 演示构造把结构与表面文字拆开，但反例显示它依赖任务和 prompt 分布；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Resetting the Optimizer in Deep RL: An Empirical Study](https://arxiv.org/html/2306.17833v1) | 2023-07-03 | 保留权重而按目标网络更新重置旧梯度矩，效果受更新周期和硬、软目标区别约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Magic123: One Image to High-Quality 3D Object Generation Using Both 2D and 3D Diffusion Priors](https://arxiv.org/html/2306.17843v1) | 2023-07-03 | 视角约束与外观细节并非同一先验，单图歧义下需分验视觉相似和新视角一致性；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [The Clock and the Pizza: Two Stories in Mechanistic Explanation of Neural Networks](https://arxiv.org/html/2306.17844v1) | 2023-07-03 | 同任务同验证准确率仍可对应不同内部计算，解释需用干预与输出图样交叉验证；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Layout and Task Aware Instruction Prompt for Zero-shot Document Image Question Answering v2](https://arxiv.org/html/2306.00526v2) | 2023-07-03 | 重要修订，不重复评分；固定 OCR 来源及 API 才能解释新版 ANLS 对照，重发不是新机制 | 深入完成 | 仅报告 |
| [Federated Prompting and Chain-of-Thought Reasoning for Improving LLMs Answering v2](https://arxiv.org/html/2304.13911v2) | 2023-07-03 | 重要修订，不重复评分；两版表值与说明无法只用舍入解释 | 受阻 | 暂缓 |
| [ReMaX: Relaxing for Better Training on Efficient Panoptic Segmentation](https://arxiv.org/html/2306.17319v1) | 2023-07-03 | 对照训练时语义掩码与部署删掉辅助头，找出可以裁撤所依赖的保幅路径；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Hardwiring ViT Patch Selectivity into CNNs using Patch Mixing](https://arxiv.org/html/2306.17848v1) | 2023-07-03 | 同视觉架构训练干预改变局部遮挡的表现，反对只按模块解释实测归纳偏置；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

下列摘要与[在途候选的确版证据](../_sources/daily-20230704/EVIDENCE.md)对应；未运行原代码或复现实验。

### [Preference Ranking Optimization for Human Alignment](https://arxiv.org/html/2306.17492v1)

§3 以直接 LM 分数做后缀共享归一，并另加优选回答的 SFT 损失，不是有 reference log-ratio 的 DPO；损失拆分没有减少必须评分的候选。表 2 的原始文本 HH-RLHF 为长度 2，LLaMA-7B 的 PRO／SFT 总代理 reward 为 55.35／48.83，BLEU 为 21.54／21.80，不能证明长榜收益。表 5 中长度 3 的扩充榜由 Alpaca 或 ChatGPT 补生成、由奖励模型参与排序；去掉后续排序项只检验这些构造的榜，报告的自动 BLEU/Reward 和 §4.6 的人评／GPT-4 评级也不是同一证据。主协调对读 Ch34「图中的路径还可成为整份比较集合」，共享归一已覆盖；该版本的训练及评价差异仅留日报。

### [Large Language Models are Effective Text Rankers with Pairwise Ranking Prompting](https://arxiv.org/html/2306.17563v1)

§3 对同一对候选采用两种顺序；全对比较的冲突作为平局，聚合并列可回退 BM25 顺序。排序及固定趟数的滑窗可降低比较次数，但串行 swap 决定后续比较的候选，和实际 batch、并行度、尾延迟、价格必须分报。表 2 的 BM25 top-100、FLAN-UL2 20B 同模型对比：DL2020 的 NDCG@10，Allpair 70.68、Sorting 69.43、Sliding-10 70.46。表 2–5 显示滑窗要连同遍历方向／往返、初始候选顺序和 K 读，不把逆序对照外推为顺序不敏感或吞吐结论。只保日报。

### [Should you marginalize over possible tokenizations?](https://arxiv.org/html/2306.17757v1)

§2 的目标是所有可解码为同一字符串的 token 序列概率之和；重要性估计的无偏恒等式需 proposal 覆盖目标支持。实作有字符块边界（附录 C）并按每块子 token 数截到 M=128（附录 D）；附录 E 的全枚举校验限少量短句，不能证明实际估计全支持、无偏。§3 表 1 的 GPT-2 Wiki 相对 BPC 差 0.45%，推特/转录分别 1.56%／1.99%；图 2 和 BLOOM 切片不支持统一零差。只限 likelihood 评分，不是生成质量或 tokenizer 替换建议。主协调对读 `MODEL-TOKENIZER` Ch11「分词路径与模型概率不是同一件事」，已有覆盖。

### [SPAE: Semantic Pyramid AutoEncoder for Multimodal Generation with Frozen LLMs](https://arxiv.org/html/2306.17842v1)

§3.1 将语言词表子集作 visual codebook，训练 codec 时冻结选定词向量，并加语义损失；这与推理时冻结语言消费者是两个不同条件。式 (3) 按位置对该处实际出现的粗、细层词向量取平均，不是普通 residual quantization 直接相加。表 4 同为 256 token，VQGAN、只冻码本、再加语义损失的重建 FID 分别为 5.48、7.44、5.17。表 3 的 341 对 597 token 是另一项预算比较。两表都不能批准冻结 LLM 的生成或覆盖能力。Ch23 保留冻结码向量、语义引导及逐位置平均，已通过实际段落写后核验。

### [Statler: State-Maintaining Language Models for Embodied Reasoning](https://arxiv.org/html/2306.17840v1)

§3 的 reader 读状态并给出行动/回答，writer 提案更新文本状态。附录 C 表 3 用共同首次失败截断：Simple Pick-and-Place 时序问为 9/28 对 24/28，非时序皆 62/62；不证明更长闭环能自动恢复。手工状态与执行成功假设限制归因，额外调用与纠错付费。`AGENT-MEMORY` Ch77 已分派生状态与可信观察，仅留日报。

### [Stay on topic with Classifier-Free Guidance](https://arxiv.org/html/2306.17806v1)

§2.2 对条件、参照两路 log-probability 外推并重归一，两路输入状态不同。§4 与附录 C.2 用估算 FLOP/token 拟合比较更大单路：9 项在 .01 阈值下 2 偏 CFG、2 偏单路、5 不显著。非等效检验，不替延迟、batch、KV 峰值或独立任务回归。Ch20 已区分两条前向、独立状态与成本，估算算量对照只作日报证据。

### [Diff-Foley: Synchronized Video-to-Audio Synthesis with Latent Diffusion Models](https://arxiv.org/html/2306.17203v1)

§3.1–3.4 用视觉时序表示作音频生成条件，再分开评价分类器梯度和 CFG。表 5 VGGSound-only、DDIM 250 步下，无／仅分类器／仅 CFG／两者的对齐为 67.59／62.24／85.88／89.08，KL 并非同向；不是表 1 的 25 步 DPM-Solver。这个评估器上的组合反例仅留日报，不当通用音质或实际速度结论。

### [The Shaped Transformer: Attention Models in the Infinite Depth-and-Width Limit](https://arxiv.org/html/2306.17759v1)

§4.2 式 (9) 去均匀 attention 分量、添回恒等并按宽度设温度。定理 4.2 与推论 4.3 分别关乎 attention-only 与加 shaped ReLU；按定义 4.1 只是越过协方差阈值前的局部收敛。§4.4 图 4 在极大初始范数和较大残差时数值失稳。不外推普通 Transformer 或训练全程。Ch17 已接入初始化尺度的推导，保留停止条件与训练稳定性的边界。

### [Accuracy Boosters v3](https://arxiv.org/html/2211.10737v3)

当日 #336；v2 的 WMT16 对 v3 的 IWSLT’14 De→En 不比跨版收益。v3 §4.2 表 3 的 FP32／HBFP6／HBFP4／Booster 为 34.77／34.47／32.64／36.08 BLEU。块 64 是原实验选择，§§2、4.2 是面积及算术密度估算，不是 §5 相关工作或实机提速。Ch28 已区分数值精度、训练和硬件验收，只留版本证据。

### [Multilingual Finetuning with Translation Instructions v2](https://arxiv.org/html/2305.15083v2)

当日 #393。v2 把两种语言都见过拆成同向、仅反向或两向均未训练。表 3 仅反向 mFTI-16 13.7 低于 8-shot ICL 的 14.5。v1 §5.3、表 4 已有错误分类和加入单语语料的对照；v2 明示单语生成指令形式并更新采样与表值，§4.4 表 4 分报错目标语、重复错误和 BLEU。表 5 剔除违规样本后不再代表全样本。Ch29 已写入有向监督覆盖和全样本验收，不写内部对齐结论。

### [AquilaChat-7B v0.6 转换制品](https://huggingface.co/sammysun0711/aquilachat-7b-hf/commit/6a8efde5279fec095ac5f70f34796eb5cae33c5d)

公开 PR 合并证实落窗。转换器启用 GPTNeoX tokenizer 保存并写显式 ID/auto-map；[前后发布配置](../_sources/daily-20230704/REVISIONS.md#aquilachat-7b-可定位的制品更新)实际保留同一 BOS/EOS 与词表，dtype 声明由 float32 变 float16。模型实现仅末尾换行变化。只记录发布差额，未验证加载、token 等价、权重数值或速度；不把缺失的 OpenVINO 当日文章用于证实。

### [Learning Environment Models with Continuous Stochastic Dynamics](https://arxiv.org/html/2306.17204v1)

§4–7 的 CASTLE 从聚类后的轨迹拟合有限转移，再按求得的策略补采样。表 1 中仅共享 2,500 条示教规模不能使 Lunar Lander 的手工 mapper 与自动 mapping 等价；离散状态混叠可能先于求解器限制回报。不是恢复真实动力学或安全证明。

### [HYDRA: Hybrid Robot Actions for Imitation Learning](https://arxiv.org/html/2306.17237v1)

§4 将稀疏位姿和稠密动作交给不同执行模式。只在稀疏段的原示教状态上为模式误判时的稠密备用接口补标签，密集接触段不重标，也未生成新轨迹。图 3 的重标消融是三 seed 的 best-checkpoint；图 4 的 41% 完成率限于 50 条示教后进行的 32 次真机 PegInsertion。模式专家标签及切错的后果不消失。Ch26 已补动作接口选择和备用分支监督，写后复核通过，不当作多本体证据。

### [Modeling Parallel Programs using Large Language Models](https://arxiv.org/html/2306.17281v1)

§7.1 图 5 同一 PolyCoder 续训时约 50k 样本后 perplexity 仍改善但下游变差；图 6–8 与 §7.4 分报构建、测试通过及两仓变更性能分类。一个门过了不能替代另一个，也无线上运行增益证据。

### [Citations as Queries: Source Attribution Using Language Models as Rerankers](https://arxiv.org/html/2306.17322v1)

§3–5 固定首阶段候选后比较有无精细配对监督，表 2 Wiki MRR .478（baseline）／.927（BART 全监督）／.895（仅 span）。已出现的引用能构造检索问句，不能使 RAG 新生成的材料自动成为真实出处。

### [Designing strong baselines for ternary neural network quantization through support and mass equalization](https://arxiv.org/html/2306.17442v1)

§2–3 分离占用均衡与支持域划分；表 1 BRECQ W2/A32 上 MQuant 63.54、TQuant 58.00，表 2 W2/A4 QAT 为 68.25、82.62。对照支持不固定默认阈值，不支持把反转只归因于训练，也无推理加速证据。

### [FedBone: Towards Large-Scale Federated Multi-Task Learning](https://arxiv.org/html/2306.17465v1)

§3 与表 3 的 Swin-B 说明从端侧挪走骨干，并未挪掉云侧 32.12 GB 的负担。只采通用多任务与场景视觉实验；梯度投影不提供隐私保证，分端显存不能推出集群规模或端到端耗时。

### [Systematic Investigation of Sparse Perturbed Sharpness-Aware Minimization Optimizer](https://arxiv.org/html/2306.17504v1)

与 [22 年原方法](https://arxiv.org/html/2210.05177v1)对读，只保 §IV-D／表 VI 的结构化隐式梯度及有限 ViT/A100 计时，不重报 Fisher 或动态 mask 为新贡献。一次迭代 4.10→3.53 s 不授通用提速。

### [Class-Incremental Learning using Diffusion Model for Distillation and Replay](https://arxiv.org/html/2306.17560v1)

表 3 的 25 阶段下，组合 61.73 略低于单 distillation 62.15，虽然均好于 LUCIR 57.07。应分开生成库、teacher 效果和回放容量；不能由合成增益推出 LLM 不再需要原数据。

### [X-RiSAWOZ: High-Quality End-to-End Multilingual Dialogue Datasets and Few-shot Agents](https://arxiv.org/html/2306.17674v1)

人工校对和实体对齐支持端到端监督；表 2 是 gold subtask inputs，表 3 自己传递状态，法语全方案 JGA 30.85 但 DSR 11.83。理解和 API 输出都对不等整段服务正确，不把多项一起变化的收益单独归给字典。

### [Look, Remember and Reason: Visual Reasoning with Grounded Rationales](https://arxiv.org/html/2306.17778v1)

§3／表 2、4 比较有无可核的 re-ID 与跟踪任务，CATER 移动相机 Top-1 75.1 对 49.3。支持中间表示的任务监督，不把合理文字解释提升为模型因果证明。

### [Act3D: Infinite Resolution Action Detection Transformer for Robotic Manipulation](https://arxiv.org/html/2306.17817v1)

§3–4 用 RGB-D 相对空间特征评分候选位置，再局部增加点密度；表 2 的五任务下全版 98.1、少一级采样并回归 offset 为 93.6。只给 keypose，依赖标定、粗选和后续控制，既不保证找到所有可行位姿，也不提供无限物理精度。 Ch26 已说明粗选后局部加密不增加观测；表 2 的直接三维点查询作为具体方案留在日报。

### [Meta-Reasoning: Semantics-Symbol Deconstruction For Large Language Models](https://arxiv.org/html/2306.17820v1)

§3–4 将任务结构放进合成演示；表 3 同 text-davinci-003 上多数受测项得益、AddSub 反降 3.3 个点。只证明特定演示控制有效，不证明通用符号求解或同 token 预算。

### [Resetting the Optimizer in Deep RL: An Empirical Study](https://arxiv.org/html/2306.17833v1)

§4 图 1–3 的收益取决于 hard target 刷新周期，§4.4 的 SAC 软目标对照效果较弱。只比较优化器状态清零与保留，不能泛化为重置模型、缓冲区或所有 RL 续训。

### [Magic123: One Image to High-Quality 3D Object Generation Using Both 2D and 3D Diffusion Priors](https://arxiv.org/html/2306.17843v1)

§3 表 2 单增 2D prior 权重可让 CLIP 相似上升而 PSNR 和 LPIPS 变差。单图约束下外观与未知面一致性要分验；07-03 是论文本身，作者记录的代码公开为 07-25。

### [The Clock and the Pizza: Two Stories in Mechanistic Explanation of Neural Networks](https://arxiv.org/html/2306.17844v1)

§2–4 的受控小模型以干预区分两个同样答对的机制；表 2 的解释率差有具体分量，图 6 又筛掉未学成者，不把可解释度或相变结论外推真实 LLM。

### [Layout and Task Aware Instruction Prompt for Zero-shot Document Image Question Answering v2](https://arxiv.org/html/2306.00526v2)

§4.1 新披露 DocVQA 使用 DUE/Azure OCR，其他两集使用官方 OCR；两版表 4 的 DocVQA Alpaca Plain 与 LATIN-Prompt 的 ANLS 均有变化。只收协议和数值版本差额，不将改表归因于 OCR，也不拿 OCR 文本路线与视觉模型直接做同输入比较。

### [Federated Prompting and Chain-of-Thought Reasoning for Improving LLMs Answering v2](https://arxiv.org/html/2304.13911v2)

表 3–4 数值有实质变化但原因未披露，且 v2 表 3 和讨论的改进幅度不能一致解释。已作[确版差额和恢复条件](../_sources/daily-20230704/REVISIONS.md#arxiv-replace)；不采任一表为性能结论，不等候该外部解释后才处理其他条目。

### [ReMaX: Relaxing for Better Training on Efficient Panoptic Segmentation](https://arxiv.org/html/2306.17319v1)

§3.1 以辅助语义掩码调节主路，保幅 identity 影响是否能在测试删头。表 5 的同配置保留／去掉语义辅助头为 52.4／52.4 PQ；无 identity 则 52.1／51.9。表 7 去 stop-gradient 未良好收敛，表 1 的 V100 帧率不是这次删头对照。独立复核通过，限留日报。

### [Hardwiring ViT Patch Selectivity into CNNs using Patch Mixing](https://arxiv.org/html/2306.17848v1)

§2.1 改数据与监督而不改骨干。表 1 ConvNeXt-T 的干净 ImageNet Top-1 都为 82.1，真实遮挡 ROD Top-5 40.4→42.6；同一增广使 Swin-T 的该项 41.9→40.2。补充表 3 只分 SMD 遮挡程度，不能推知统一的优劣或内部计算等价。独立复核通过，限留日报。

## 5. 缺口与下一步

**本窗终态保留项，不支持正面证据、候选、Books 或无遗漏断言：**

- [Qwen、DeepSeek、Moonshot、MiniMax](../_sources/daily-20230704/INSTITUTIONS.md#外部保留与恢复条件)当前缺当期具日官方目录或可核原件，仅取得足以定界 07-03 的史料时定点重开对应来源。
- [Aquila OpenVINO 博文](https://blog.openvino.ai/blog-posts/aquilachat-7b-language-model-enabling-with-hugging-face-optimum-intel)缺 07-03 当时的正文；后续修改不能佐证当日实现或性能。公开 HF PR 与确版制品是独立事件、证据有效。ChatGLM 的 OpenVINO 文章另有原稿日期疑点，恢复条件见[独立回执](../_sources/daily-20230704/INDEPENDENT_REVIEW.md#可直接闭合的缺项回读)，两家族不互作证。
- [Federated Prompting v2](https://arxiv.org/html/2304.13911v2)的前后结果与说明不能以舍入调和。保留原归属，缺同运行样本 ID、正确数与分母、模型版本或作者勘误才重开，当前不采用性能幅度。
- 腾讯混元继续暂停，未查主站或替代入口。只在用户明确解除暂停后针对本窗口恢复，不据此报零命中。

## 6. 复核

复核者：主协调（首批局部准入）；Averroes（非报告作者，独立证据、Books 写后）
结论：通过

[独立日签](../_sources/daily-20230704/INDEPENDENT_REVIEW.md#三处-4-状态回执)复核四份同期三分组、全部 30 项候选/保留记录、具名重要排除与分层来源样本，核实 HYDRA 重标范围、mFTI 版本差额、LATIN 表号、Patch Mixing 列名四处更正。四处 Books 实文及相邻内容通过写后复核；三项实际扩审经回读后与审阅状态一致，不改变原评分。§5 是外部保留，不签其完整覆盖。V3 校验通过，未核实现或复现。
