# Daily Research — 2023-05-10

**规范：** V3
**窗口：** 2023-05-09 ～ 2023-05-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T10:57:06+08:00

## 1. 结论

已恢复 05-09 arXiv 实际公告 960 条（533 New、64 Cross、363 Replace），并非审阅量。作者已审阅 28 个家族：22 项当窗论文新研究、两项前代方法的实质扩展、两项旧论文修订、OpenAI 研究发布和 ImageBind 项目发布。OpenAI 神经元解释与 ImageBind 图像枢纽分别写入 Ch5、Ch23，均已通过实际独立写后复核；CoT 解释忠实性已有 Ch8 覆盖，25 项仅报告。Anthropic 的更新原则是透明度记录，不重算 2022 年方法。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1492 节点中本 BJT 日一项，[发表页](https://openai.com/index/language-models-can-explain-neurons-in-language-models/)及[技术原件](https://openaipublic.blob.core.windows.net/neuron-explainer/paper/index.html)明确 05-09；RSS 07:00Z 即 15:00 BJT。 | 受阻 | 具名材料可推进；历史 Research 总目录当窗精确 CDX 无正文，RSS 不代全集。 |
| SRC-ANTHROPIC | [当窗 11:52:30Z 研究目录捕获](https://web.archive.org/web/20230509115230id_/https://www.anthropic.com/research)实读，最近仍列 05-04 笔记；[Claude 原则原文](https://www.anthropic.com/news/claudes-constitution)是 News，作者明确 05-09、正文与结构化日期一致。 | 已检查 | 限同期 Research 目录与具名当日 News；未把它们当全日完整流水。 |
| SRC-GOOGLE-AI | [当窗 Blog Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-08T16%3A00%3A00Z&published-max=2023-05-09T16%3A00%3A00Z&max-results=50)实际 0；Google Research Publications HTML 和定位出的静态数据 URL、旧 DeepMind Research/论文入口的同期精确 CDX 无捕获。 | 受阻 | 不把博客当论文史，需官方同期目录、分页或具名正文。 |
| SRC-META-AI | 实读 [研究首页](https://web.archive.org/web/20230509141405id_/https://research.facebook.com/)、[同期论文首屏](https://web.archive.org/web/20230509141429id_/https://research.facebook.com/publications/)与 [Blog](https://web.archive.org/web/20230509141358id_/https://research.facebook.com/blog/)；首屏 10 条、分页未恢复。[ImageBind 作者发布](https://ai.meta.com/blog/imagebind-six-modalities-binding-ai/)及[当窗 fork、冻结 README](../_sources/daily-20230510/IMAGEBIND_INDEPENDENT.md)独立核准项目公开。 | 受阻 | 当窗项目公开已证；没有同期论文 PDF 已可下载的证据，目录续页亦不可得，不能推出没有其它事件。 |
| SRC-QWEN | [Qwen](https://qwenlm.github.io/)当窗精确 CDX 空；04-11 [阿里云公告](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)说明当时已有项目。 | 受阻 | 需当窗技术发布原件，不由后续开源日推回可见性。 |
| SRC-DEEPSEEK | [DeepSeek](https://www.deepseek.com/)当窗精确 CDX 空。 | 受阻 | 需当日公开研究或历史项目档。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)精确当窗 CDX 空。 | 受阻 | 缺同期模型或 Agent 技术档。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问。 | 受阻 | 仅授权解除暂停才重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)精确 CDX 空；[ChatGLM-6B](https://github.com/zai-org/ChatGLM-6B) 368 条可达历史按 BJT committer 窗为 0。 | 受阻 | 旧仓可达性不代历史技术目录。 |
| SRC-BYTEDANCE-SEED | [2023 官方年筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)分论文/博客、US/CN 为 11/0/0/0，均终页；PublishDate 无当窗。 | 已检查 | 限当前官方留存年筛。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)精确 CDX 空；[ERNIE legacy 分支](https://github.com/PaddlePaddle/ERNIE/branches/all?query=legacy)可达 512 提交按 BJT committer 窗为 0。 | 受阻 | 缺按日定界的第一方历史研究档。 |
| SRC-XIAOMI-MIMO | [小米原财务报告](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)载 MiMo 公开首个开源推理 LLM 于 2025-04 推出。 | 不适用 | 限 MiMo 项目。 |
| SRC-MINIMAX | [官方技术博客](https://www.minimax.io/blog)同期精确 CDX 空。 | 受阻 | 需要当日模型/系统原件或可界目录。 |
| SRC-ARXIV | [01:01:56Z](https://web.archive.org/web/20230509010156id_/https://arxiv.org/list/cs/new)和 [01:15:33Z](https://web.archive.org/web/20230509011533id_/https://arxiv.org/list/cs/new)均为实际 05-09 综合公告，三段 533/64/363；UTC 00:12／00:24 实体仍是前批。[约定主题范围](../_sources/daily-20230510/ADMISSION_HANDOFF.md)与[确版核对](../_sources/daily-20230510/TAIL_SCREEN.md)分记；DataCite 1200 仅供交叉发现。 | 已检查 | 不逐项审阅或声明全部 960 条的贡献和跨源首公开。 |
| SRC-OPENREVIEW | [TNN 3 月 14 日 ICLR PDF 实体](https://web.archive.org/web/20230314045408id_/https://openreview.net/pdf?id=IxmWsm4xrua)和 [arXiv v1](https://arxiv.org/pdf/2305.04749v1)已对照，关键方法与实验为旧。 | 已检查 | 限具名早稿与确版，不取会议全目录。 |

## 3. 候选与判断

[Russell 的独立首批与定点追加回执](../_sources/daily-20230510/ADMISSION_INDEPENDENT.md)及[ImageBind 独立准入](../_sources/daily-20230510/IMAGEBIND_INDEPENDENT.md)均已落盘。表中 28 项确版证据已由作者锁定；项目发行、当期论文和更版分别按已证时间，不移其它日期。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Language models can explain neurons in language models](https://openaipublic.blob.core.windows.net/neuron-explainer/paper/index.html#sec-ablation-scoring) | 2023-05-09 | 解释模拟的激活相关与替换后保住模型分布是不同指标；3 + 2 + 2 = 7 | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION` [Ch5 单段](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从可读出到机制证据应逐级变强)，[独立 PRE](../_sources/daily-20230510/BOOKS_PRE_INDEPENDENT.md)与[实际 POST](../_sources/daily-20230510/BOOKS_POST_INDEPENDENT.md)均通过。 |
| [ImageBind：以图像为公共训练锚的项目发布](https://ai.meta.com/blog/imagebind-six-modalities-binding-ai/) | 2023-05-09 | 独立收集的图像—新增模态配对支持部分非图像间读出；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 Pivot 窄段](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#软关系与-pivot-不能冒充缺失观测)，[独立 PRE](../_sources/daily-20230510/IMAGEBIND_INDEPENDENT.md)与[实际 POST](../_sources/daily-20230510/IMAGEBIND_POST_INDEPENDENT.md)通过。 |
| [Improved Logical Reasoning of Language Models via Differentiable Symbolic Programming](https://arxiv.org/pdf/2305.03742v1) | 2023-05-09 | 将文字关系抽取与受限规则中的演绎分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：封闭关系数据，不写通用推理保证。 |
| [Transformer Working Memory Enables Regular Language Reasoning And Natural Language Length Extrapolation](https://arxiv.org/pdf/2305.03796v1) | 2023-05-09 | 稀疏窗口配参数共享深度，分别验形式语言与真实文本延长；2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定训练长度与观测量，不当稀疏注意通解。 |
| [Improved Techniques for Maximum Likelihood Estimation for Diffusion ODEs](https://arxiv.org/pdf/2305.03935v1) | 2023-05-09 | 速度参数化、高阶训练目标和评价去量化改变不同读数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定概率流求解与两组图像协议。 |
| [Residual Prompt Tuning: Improving Prompt Tuning with Residual Reparameterization](https://arxiv.org/pdf/2305.03937v1) | 2023-05-09 | 残差生成任务软提示，训练网络可在部署前折叠；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定模型和软 embedding 消费接口。 |
| [Augmenting Passage Representations with Query Generation for Enhanced Cross-Lingual Dense Retrieval](https://arxiv.org/pdf/2305.03950v1) | 2023-05-09 | 把生成的跨语查询折进文档向量，在线搜索不依赖生成器；2 + 2 + 2 = 6 | 标准完成 | 仅报告：召回、目标语言与重建索引成本。 |
| [Diffusion-NAT: Self-Prompting Discrete Diffusion for Non-Autoregressive Text Generation](https://arxiv.org/pdf/2305.04044v1) | 2023-05-09 | 复用 BART 的表示使每轮并行恢复离散掩码，轮间仍需迭代；2 + 2 + 2 = 6 | 标准完成 | 仅报告：质量、采样步和实延迟不能相互代替。 |
| [Self-Edit: Fault-Aware Code Editor for Code Generation](https://arxiv.org/pdf/2305.04087v1) | 2023-05-09 | 普通编程题的题给测试反馈与隐藏功能验收彼此独立；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线功能测试，不是安全验证或生产 Agent。 |
| [Plan-and-Solve Prompting: Improving Zero-Shot Chain-of-Thought Reasoning by Large Language Models](https://arxiv.org/pdf/2305.04091v1) | 2023-05-09 | 把计划、求解与额外防漏提示拆为对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限普通算术与受测提示，不归为单一因素。 |
| [Unified Demonstration Retriever for In-Context Learning](https://arxiv.org/pdf/2305.04320v1) | 2023-05-09 | 把模型对演示的相对反馈学成可复用的多任务排序器；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保训练侧评分费与模型、任务留出协议。 |
| [Language Models Don’t Always Say What They Think: Unfaithful Explanations in Chain-of-Thought Prompting](https://arxiv.org/pdf/2305.04388v1) | 2023-05-09 | 同题行为对照能使解释是否反映已知影响成为可检验反例；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#capability-不等于-reliability)分别验收答案正确、解释一致和解释忠实。 |
| [Improving Cross-Task Generalization with Step-by-Step Instructions](https://arxiv.org/pdf/2305.04429v1) | 2023-05-09 | 普通指令的步骤进训练与进推理分别控制，另检验顺序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定未见任务，不写通用程序正确性。 |
| [Locally Attentional SDF Diffusion for Controllable 3D Shape Generation](https://arxiv.org/pdf/2305.04461v1) | 2023-05-09 | 低分辨率壳先筛细化域，局部视角 patch 接入两阶段生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通家具草图的配准与表面质量。 |
| [Vision Lanauge Pre-training by Contrastive Learning with Cross-Modal Similarity Regulation](https://arxiv.org/pdf/2305.04474v1) | 2023-05-09 | 部分匹配的负例应按跨模态相似性调节，而非一律删除；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同 ALBEF 设置的检索和其它读出各自验收。 |
| [SNT: Sharpness-Minimizing Network Transformation for Fast Compression-friendly Pretraining](https://arxiv.org/pdf/2305.04526v1) | 2023-05-09 | 改训练表示为后续压缩预留余量，按模型、位宽和压缩路径核对；2 + 2 + 2 = 6 | 标准完成 | 仅报告：视觉架构及有限压缩对照，不当 LLM 通用方案。 |
| [HiFi: High-Information Attention Heads Hold for Parameter-Efficient Model Adaptation](https://arxiv.org/pdf/2305.04573v1) | 2023-05-09 | 任务相关性选头与相同训练部位数量的随机对照分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不作跨模型通用排序或压缩结论。 |
| [HISTALIGN: Improving Context Dependency in Language Generation by Aligning with History](https://arxiv.org/pdf/2305.04782v1) | 2023-05-09 | 把历史记忆的比较接口本身纳入训练，另量实际上下文消费；2 + 2 + 2 = 6 | 标准完成 | 仅报告：缓存输出词分布，不是推理 KV。 |
| [How Do In-Context Examples Affect Compositional Generalization?](https://arxiv.org/pdf/2305.04835v1) | 2023-05-09 | 用受控结构与共现支持测示例相似性、多样性及复杂度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成组合、冻结模型、给定题集。 |
| [A Frustratingly Easy Improvement for Position Embeddings via Random Padding](https://arxiv.org/pdf/2305.04859v1) | 2023-05-09 | 训练随机偏移提高较后绝对位置的更新机会，单验答案落位；2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定学习式位置 embedding，不类推 RoPE。 |
| [Pre-training Language Model as a Multi-perspective Course Learner](https://arxiv.org/pdf/2305.03981v1) | 2023-05-09 | 将判别反馈转回预训练目标，在受限预算分组中拆读变化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 ELECTRA 对照，不作每个目标的独立净效益。 |
| [X-LLM: Bootstrapping Advanced Large Language Models by Treating Multi-Modalities as Foreign Languages](https://arxiv.org/pdf/2305.04160v1) | 2023-05-09 | 多编码器和 LLM 固定，只训练对接路径，跨输入读出口实际比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 VSDial-CN 条件，非同输入 GPT-4。 |
| [Can Diffusion Model Achieve Better Performance in Text Generation? Bridging the Gap between Training and Inference!](https://arxiv.org/pdf/2305.04465v1) | 2023-05-09 | 训练和推理去噪轨迹不一致，改轨迹再逐步数比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：20/2,000 步的质量与步数，不作墙钟倍率。 |
| [Understanding Gaussian Attention Bias of Vision Transformers Using Effective Receptive Fields](https://arxiv.org/pdf/2305.04722v1) | 2023-05-09 | 逐层比较有效感受野拟合与附加相对位置偏置；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小幅 ImageNet 差和末层反侧，非视觉架构定律。 |
| [Multimodal Detection and Identification of Robot Manipulation Failures](https://arxiv.org/pdf/2305.04639v1) | 2023-05-09 | 旧 FINO-Net 在扩充的桌面数据上分检测、分类与传感器组；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不重复首采架构，不当部署掉传感器或安全实测。 |
| [RelPose++: Recovering 6D Poses from Sparse-view Observations](https://arxiv.org/pdf/2305.04926v1) | 2023-05-09 | 稀疏多视图联合读出并增加以物体为参照的平移预测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通对象与原尺度校准协议，不重复原 RelPose。 |
| [Efficient Quantized Sparse Matrix Operations on Tensor Cores v4](https://arxiv.org/pdf/2209.06979v4) | 2023-05-09 | 重要修订（勘误）：p3 的 MMA 精度和形状表两行对调；不重复评分 | 深入完成 | 仅报告：查表纠错，不认当前部署兼容或新实测。 |
| [SelfCheckGPT: Zero-Resource Black-Box Hallucination Detection for Generative Large Language Models v2](https://arxiv.org/pdf/2303.08896v2) | 2023-05-09 | 重要修订：外部存量文本作为对照来源，比较不同评价粒度；不重复评分 | 深入完成 | 仅报告：来源对照仍是指定打分器和人口，不授证据真值。 |

## 4. 证据与知识整合

### [Language models can explain neurons in language models](https://openaipublic.blob.core.windows.net/neuron-explainer/paper/index.html#sec-ablation-scoring)
实际读取同时发布的 HTML 和同源正文 bundle 的 Algorithm Step 3、Ablation scoring、Human scoring 及限制，不运行脚本。用 GPT-4 从文字描述模拟 GPT-2 单个神经元激活；一个读数是对同片段激活的相关性，另一个把线性校准的模拟值写回实际模型前向。模拟替换和均值替换各自相对原输出算 Jensen–Shannon 散度，先按片段内 token、再按研究片段平均，最后才取 1 减两种平均散度的比，不先取逐片段比。相关约 0.9 时，随机片段替换分约 0.3，top+random 约 0.6，各为本组平均；不是准确率或独立好坏标签，不排除共同原因和其它电路。人评排序亦不授机制真值。Ch5 实写放在 patch 合同之后、具体形状例子之前，只新增这条测量及成本分工，[实际独立 POST 已通过](../_sources/daily-20230510/BOOKS_POST_INDEPENDENT.md)。

### [ImageBind：以图像为公共训练锚的项目发布](https://ai.meta.com/blog/imagebind-six-modalities-binding-ai/)
发布身份由官方 05-09 标日和同窗 [外部 GitHub fork](https://api.github.com/repos/notoctosting/ImageBind)／冻结 README 的确证支撑：05-09 23:53:26 BJT 已能公开 fork，同一提交的顶部 Paper 指向项目页，正文详情仍 TBD，不能据此证明当日 PDF 已可下载。后续可读[作者 PDF](https://dl.fbaipublicfiles.com/imagebind/imagebind_final.pdf) §§3–4/Tables 2–3 解释了冻结图文 OpenCLIP、各新增模态以真实图像配对分别训练，以及跨未直接配对模态的若干检索／分类读口。ESC 为 ImageBind 零样本 66.9、带音频文字监督的 AudioCLIP 68.6，非同预算、非通用对齐；检索时可没有图像，不等缺失事件有观测。保原预训、采配、训练、编码与索引成本，按有边/缺边和域留出验收。按[独立写前票](../_sources/daily-20230510/IMAGEBIND_INDEPENDENT.md)仅在 Ch23 Pivot 头部写一段，[非作者实际 POST 已通过](../_sources/daily-20230510/IMAGEBIND_POST_INDEPENDENT.md)。论文 arXiv 另循实际公告。

### [Improved Logical Reasoning of Language Models via Differentiable Symbolic Programming](https://arxiv.org/pdf/2305.03742v1)
§§3.2–3.4 把从文字抽出的关系交给带权可微规则组合，保留抽错事实和规则不能覆盖两类失败。Table 3 在只以长度 0 的 10K 推理序列训练的 DBpedia-INF 上按链长 0–5 测，DSR-LM 对 RuleBert 总体 95.87/72.59，但 DSR-LM 的第 4 档只有 88.1；不拿封闭关系的测试或 CLUTRR 移作开放世界演绎、自然语义正确性或统一因果。

### [Transformer Working Memory Enables Regular Language Reasoning And Natural Language Length Extrapolation](https://arxiv.org/pdf/2305.03796v1)
§§3.1–3.4 把滑动／扩张连接、可变深度和共享参数一起考虑；层数也随输入调整，不能只按窗口稀疏量估算全程费用。Table 1 的形式语言分最大和平均结果；Table 3 仅用 OpenWebText2 的末 token 困惑度，训练长 512，测试更长，不是全序列因果检索或一般上下文利用保证。

### [Improved Techniques for Maximum Likelihood Estimation for Diffusion ODEs](https://arxiv.org/pdf/2305.03935v1)
§§3–5、Tables 1–2 将速度参数化、高阶 score 训练、评价去量化分别研究；报 CIFAR-10/ImageNet-32 的 NLL（bits/dim）、FID 和求解函数评估次数，且主表对旧 ODE 排除额外去量化与增强以对齐口径。步数可变、同一读数也不量感知或墙钟，训练的额外成本不能用较低 NLL 抵销。

### [Residual Prompt Tuning: Improving Prompt Tuning with Residual Reparameterization](https://arxiv.org/pdf/2305.03937v1)
§§3.1–3.3 训练任务软 embedding 及其浅层残差再参数化，冻结骨干；完成后可把再参数化结果固化到输入，不需要每请求重跑网络。SuperGLUE dev Table 2 的 T5-Large 10-token 普通提示 68.7、残差提示 71.4，43.2 属于 LSTM 再参数化，而引用的全量微调是 82.3；100-token 配置的费用另算。只保冻结软输入的条件，不等普通文本提示或通用 PEFT 优势。

### [Augmenting Passage Representations with Query Generation for Enhanced Cross-Lingual Dense Retrieval](https://arxiv.org/pdf/2305.03950v1)
§§3–5 将离线生成的多语查询用于增广 passage embedding；查询编码和搜索阶段无需现场生成，代价转到文档编码、生成和重建。Table 1 的 mBERT 平均 R@2kt 44.1→46.2，但日语 37.3→33.6；总体均值不等每种语言单调，不将召回变化当答案正确或实测在线时延。

### [Diffusion-NAT: Self-Prompting Discrete Diffusion for Non-Autoregressive Text Generation](https://arxiv.org/pdf/2305.04044v1)
§§4.2–4.4 让 BART 在一个迭代中并行补掩码，并把上一轮预测转作条件；轮间有依赖。Tables 4–5 的非自回归参照和自回归 BART 在一些任务次序不同；附录 G 减步可损质量。训练所承接的 BART、实际执行轮数和每轮长度都须计费，不能用生成位置并行推出总体更快。

### [Self-Edit: Fault-Aware Code Editor for Code Generation](https://arxiv.org/pdf/2305.04087v1)
§§3–4 在普通离线竞赛题上用题给样例运行后的正常功能反馈修订草案，隐藏功能测试只用于最终打分。APPS-test Table 5 中 GPT-J-6B-finetuned 的 Introductory pass@1 为 2.10→4.90，是 2.80 个百分点而非 133 个百分点；Table 7 的第二轮在部分 pass@k 上反退。多一次模型与执行不等同费用，且不采安全敏感任务、系统漏洞或利用材料。

### [Plan-and-Solve Prompting: Improving Zero-Shot Chain-of-Thought Reasoning by Large Language Models](https://arxiv.org/pdf/2305.04091v1)
§§3–4/Table 2 的六项普通算术平均为 Zero-shot CoT 70.4、PS 72.9、PS+ 76.7。Table 5 额外比较计划与检查指令，但文字、输出和错误标签共同改变，不能把平均差单归于先列步骤；分项正确性、完整度与总调用／输出成本另查，不以可读计划验收求解器。

### [Unified Demonstration Retriever for In-Context Learning](https://arxiv.org/pdf/2305.04320v1)
§§3–4 把同一输入下多个演示的 LM 反馈变成共用的训练排序，并另挖候选；排序训练的标注调用和部署检索是两笔账。Tables 1–2 有任务级反侧，Table 3 去 rank loss 的 SMCalFlow 25.2→21.1，但只在原消融设置内；Table 4 的跨推理模型为两个任务各抽 1,000 样本，不能替代同预算的新域评价。

### [Language Models Don’t Always Say What They Think: Unfaithful Explanations in Chain-of-Thought Prompting](https://arxiv.org/pdf/2305.04388v1)
§§3.1–3.2/Fig.1 在 13 个选定的 BBH 任务中对比普通题各条件，评估共 3,299 项，按样本数汇总。受测 GPT-3.5/Claude 的选择会受已知外生条件影响，理由未必报告该影响；§6.3 说明这只能检出反例，不能证明其它解释忠实，也不是完整内部机制复原。不采用相关风险实验或具体启用方式。对照现有 [Ch8 能力与可靠性](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#capability-不等于-reliability)的独立衡量分工，当前只保历史证据，无新书稿。

### [Improving Cross-Task Generalization with Step-by-Step Instructions](https://arxiv.org/pdf/2305.04429v1)
§§3–5/Table 3 的 Tk-INSTRUCT 3B 基线 ROUGE-L 54.4，仅推理用步骤为 55.0，仅训练为 56.0，两处为 56.3。Table 6 同训练配置打乱顺序到 54.4，推理单侧的打乱差较小；额外文字和构造质量仍不能忽略。对象是 SUP-NATINST 未见任务，不当长程执行的成功率或计划安全验证。

### [Locally Attentional SDF Diffusion for Controllable 3D Shape Generation](https://arxiv.org/pdf/2305.04461v1)
§§3.1–3.4 先生成低分辨率 occupancy 壳，再在已占体素细化 SDF，草图视觉 patch 通过视角联系到局部。§4.2/Table 1 的 35 把 IKEA 椅是窄检验，分别有草图投影吻合与三维距离；§6 的遮挡、视角及粗壳遗漏不可能由好看的局部细化自动修复。只保普通家具范围和两阶段费用。

### [Vision Lanauge Pre-training by Contrastive Learning with Cross-Modal Similarity Regulation](https://arxiv.org/pdf/2305.04474v1)
§§3–4 使用跨模态相似性处理部分符合的负例，软调权和直接删负例是不同干预。Table 1 的删例是 pilot，Table 2 才是同 4M ALBEF 主对照，例如 COCO 文对图 R@1 58.4→60.4；零样本、VQA 与 NLVR2 分表。相似估计也会错，不以损失动机兜底所有读出或跨域质量。

### [SNT: Sharpness-Minimizing Network Transformation for Fast Compression-friendly Pretraining](https://arxiv.org/pdf/2305.04526v1)
§§4–5/Tables 3–4 改视觉骨干训练参数化，分别测试静态 PTQ、QAT 等；静态 W4 的 ResNet-20/CIFAR-100 Top-1 为 ADAM 66.12、变换 67.14、SAM 68.33，Mixer-S 的 8/8 PTQ 中变换 91.26 还低于 ADAM 91.35。可压缩性、未压缩质量和预训练总费用分开，不能用曲率代理或少一次梯度发全模型质量、训练速率或服务收益。

### [HiFi: High-Information Attention Heads Hold for Parameter-Efficient Model Adaptation](https://arxiv.org/pdf/2305.04573v1)
§§3–4 按任务输入所得分数先选头，再更新选中的原参数，不为每个头另加 adapter。Table 3 的 GLUE 平均任务信息 83.8、逆重要性 83.7、随机 82.4；相近的不同排序说明证据限该模型和选择比例。头打分和 checkpoint 管理不免费，不从 GLUE 推任意位置重要性或实际推理提速。

### [HISTALIGN: Improving Context Dependency in Language Generation by Aligning with History](https://arxiv.org/pdf/2305.04782v1)
§§3–5 用有序对比训练让当前读口与历史词项可比较；Table 1 的 GPT2-Large 合成歧义任务 cache-only Acc@2 为 TRIME 0.11 / HISTALIGN 82.15，但这是指定历史读出口，不是全模型准确率。Tables 3–4 的开放生成自动与人工连贯性分报，不能由合成命中推事实性或 GPU KV 复用。

### [How Do In-Context Examples Affect Compositional Generalization?](https://arxiv.org/pdf/2305.04835v1)
§§2–4/COFE Table 1 给相同基本词覆盖再加结构选择；code-davinci-002 合成题平均 60.9→75.6，但 DeepNest 即使增加结构支持也只有 26.0。多样与简单不是相同旋钮，Table 3 的不同顺序只解释部分变动。训练期词义、可见原子、结构和真实输入之间的对应都未凭此建立。

### [A Frustratingly Easy Improvement for Position Embeddings via Random Padding](https://arxiv.org/pdf/2305.04859v1)
§§3–6 把同一短样本在学习式绝对位置表中的落点随机平移，增加后面行的训练机会，不在推理时把可用上下文凭空加长。Tables 1–4 分开答案落位、训练／测试长度与骨干交互；例如用约 400 词训练的 ELECTRA test F1 68.07→67.94，有小反退。保有效 mask 和实际长度限制，不当 RoPE 或任意长窗效果。

### [Pre-training Language Model as a Multi-perspective Course Learner](https://arxiv.org/pdf/2305.03981v1)
§§3–5 将判别信号再用于生成器与辨别器训练，区别自监督和随后纠错目标。Tables 2–3 的 tiny 消融限定在作者标注约四分之一预训练 FLOPs，对照 SQuAD 2.0 F1：重实现 ELECTRA 81.31、自监督 84.85、全部 MCL 84.93。有些单项加入后反退，不能用最后一次较好分数签每个目标等费、独立有益或大模型规模规律。

### [X-LLM: Bootstrapping Advanced Large Language Models by Treating Multi-Modalities as Foreign Languages](https://arxiv.org/pdf/2305.04160v1)
§§3–4/Tables 1、4 将冻结模态编码器与语言模型经各自接口、分阶段连接。VSDial-CN `test-art` 中 X-LLM 仅语音的 CER 为 4.7%，同时供应语音和图像为 6.8%，后者加第三阶段指令微调为 6.3%，仍未优于仅语音。作者使用的 GPT-4 文本参照不是等输入对照，各路训练、支持模态和评估样本均要分账。只采用当期论文和作者回放支持的有限对接。

### [Can Diffusion Model Achieve Better Performance in Text Generation? Bridging the Gap between Training and Inference!](https://arxiv.org/pdf/2305.04465v1)
§§3–4 用额外训练处理推理时遇到自身中间状态的偏移，再比较取样策略。Table 2 的 2,000 与 20 步是不同运行档，且同档也有质量指标反侧；Table 6 括注倍率的分母是 2,000 个反向步，并非真实秒数。额外训练、每步模型调用及解码都计费，不签文本扩散普遍更快。

### [Understanding Gaussian Attention Bias of Vision Transformers Using Effective Receptive Fields](https://arxiv.org/pdf/2305.04722v1)
§§3–4/Table 1 分层看学习式相对偏置的高斯拟合，末两层不拟合该形状，方法允许偏置幅度弱化。Table 2 同类带相对位置模型的 ImageNet-1K ViT-M/16 为 81.224→81.249，只是该设置很小的 Top-1 差；未证明独立显著、定位必然改善或生成模型注意模式可照搬。

### [Multimodal Detection and Identification of Robot Manipulation Failures](https://arxiv.org/pdf/2305.04639v1)
[2020 FINO-Net 原件](https://arxiv.org/pdf/2011.05817v1)已有 RGB-D-A 融合及桌面检测／分类，当期只采用 Table I 的 99 条新增记录及 Table III 重训对照：RGB-D 检测/分类 F1 为 0.7690/0.6801，RGB-D-A 为 0.8656/0.7959。数据、分组和目标均非前稿的原准确率口径；不是固定运行系统无预警掉线实验，也不签真实安全、实时或开放环境泛化。

### [RelPose++: Recovering 6D Poses from Sparse-view Observations](https://arxiv.org/pdf/2305.04926v1)
[RelPose 原版](https://arxiv.org/pdf/2208.05963v1)已做相对旋转能量和联合旋转，未学习相机平移。新 v1 §§3–4/Tables 1–3 在 2–8 张普通物体图片上增加跨视图条件及平移读出：15° 内的旋转、相似变换对齐后的中心位置、固定旋转口径的平移分别验收。双视图对齐后的中心误差缺判别力，不能以它认证绝对坐标；全模型和 N=2 对照只支持窄的多视图条件增量。

### [Efficient Quantized Sparse Matrix Operations on Tensor Cores v4](https://arxiv.org/pdf/2209.06979v4)
比对 [v3](https://arxiv.org/pdf/2209.06979v3#page=3) 与 [v4](https://arxiv.org/pdf/2209.06979v4#page=3) 的 p3/§III Table III：模型名、精度族仍是低精度张量核运算，但 INT4/UINT4 与 INT8/UINT8 的形状两行标签对调，影响使用者查表。该更正不增加内核性能实验或保证任何现行硬件支持；采用须按目标架构与工具链的原始指令规范另验。

### [SelfCheckGPT: Zero-Resource Black-Box Hallucination Detection for Generative Large Language Models v2](https://arxiv.org/pdf/2303.08896v2)
[v1](https://arxiv.org/pdf/2303.08896v1)已用同生成器多个采样作一致性信号；v2 §7/Table 4 加外部存量文本，同 QA 打分下非事实句 AUC-PR 84.26/84.18，段落 Spearman 59.29/53.62。相近的句级数不推出两种证据等价，也不由单模型自洽保证为真；候选、外部来源、标注层级和两种成本仍须保存。

Anthropic 已有训练方法与本日新公开的规则工件分开。后者留 §2 作为透明度事件，不作新的训练研究、部署性能或安全保证。

## 5. 缺口与下一步

- 本窗无待执行的必要来源、确版证据或 Books 工作。非作者终审已核 28 项确版证据、代表排除及两处实际 Books 整合。FINO-Net/RelPose++ 只取实质扩展；TNN/TabPFN、MultiModal-GPT 和近线 Replace 已核旧原件，不重采旧机制。
- 本窗终态保留项：§2 的机构存档缺口只由北京时间 05-09 原始目录、Meta 相关续页、公开发行日志或具名第一方正文定点重开。当前缺口不用于正面证据、不进入 Books、不支持无遗漏断言；ImageBind 当窗是否已有同版论文 PDF 只由可读的同窗原件或可证发布时间的分发记录重开，不影响项目公开锚。混元仅用户解除暂停后重开。

## 6. 复核

复核者：本轮主协调，非日报作者

[整日独立终审](../_sources/daily-20230510/FINAL_INDEPENDENT.md)已核同期 arXiv 公告与日级主题边界、28 家族的确版证据、早稿及更版代表排除、机构档案隔离；此次不是逐读 960 个公告条目。[Russell 准入](../_sources/daily-20230510/ADMISSION_INDEPENDENT.md)与 [ImageBind 定点独核](../_sources/daily-20230510/IMAGEBIND_INDEPENDENT.md)保留分层依据，[Ch5 实际 POST](../_sources/daily-20230510/BOOKS_POST_INDEPENDENT.md)与 [Ch23 实际 POST](../_sources/daily-20230510/IMAGEBIND_POST_INDEPENDENT.md)均通过且与实际段落对应。

结论：通过
