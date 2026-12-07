# Daily Research — 2024-12-05

**规范：** V3
**窗口：** 2024-12-04 ～ 2024-12-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T21:16:18+08:00

## 1. 结论

本窗 57 个唯一材料家族已完成审阅：49 项首次正文或发布与 8 项重要修订（不重复评分）。720 是原始 CS 公告条目，不是入选数。两项已写入 Books：PoD 在 Ch45 区分共享远端 QK 与逐层 V；Nova 在 Ch35 区分恢复前的分片映射与 checkpoint 提交、实际加载。Genie 2 的交互环境原型不证明真实物理或实机迁移，其长期边界在 Ch25 已有覆盖。蒸馏服务可用性不等通用质量或成本收益。原始证据、排除与恢复限制见[来源记录](../_sources/daily-20241205/DISCOVERY.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)及 [RSS](https://openai.com/news/rss.xml)，相邻条目含 12-04 10:00Z 的 Morgan Stanley 案例、23:30Z 的 Future 合作，以及 12-05 10:00Z 的 o1 System Card。 | 已检查 | 当窗客户案例不提供可归因的新评估或检索机制；后两项均窗外。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[同期 News 回放](https://web.archive.org/web/20241204032124id_/https://www.anthropic.com/news)的 11-26→12-03 条目边界；内嵌 `publishedOn=2024-12-03T19:40:00.000Z` 与[原公告](https://www.anthropic.com/news/trainium2-and-distillation)匹配，北京 12-04。 | 已检查 | 厂商未公开训练损失、跨区推理的完整同负载延迟协议。 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/)的 [Genie 2](https://deepmind.google/blog/genie-2-a-large-scale-foundation-world-model/)及 [Google Research 年档](https://research.google/blog/2024/)中 11-25→12-06 段；唯一 12-04 博客 LVMAE 是已有论文回顾。PaliGemma 2 的[新模型发布](https://developers.googleblog.com/en/introducing-paligemma-2-powerful-vision-language-models-simple-fine-tuning/)原刊 12-05。 | 已检查 | 仅模型、训练、推理与多模态系统切片。 |
| SRC-META-AI | [Meta/FAIR](https://ai.meta.com/research/)、[同期 Blog 回放](https://web.archive.org/web/20241202065153id_/https://ai.meta.com/blog/)页首 11-22；[官方检索第 11 页](https://ai.meta.com/global_search/?page=11)跨 12-12、12-09→11-20，[第 12 页](https://ai.meta.com/global_search/?page=12)到 11-06。 | 已检查 | 所恢复研究发布页面约束模型、架构与训练主题，不是全站档案。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml)同为 +0800；11-28 00:00:03 QwQ Preview 与 12-25 00:00:03 QVQ 相邻。 | 已检查 | 该 12-04 窗无命中。 |
| SRC-DEEPSEEK | [11-20 R1-Lite](https://api-docs.deepseek.com/news/news1120/)至 [12-10 V2.5-1210](https://api-docs.deepseek.com/news/news1210/)及[官方项目](https://github.com/deepseek-ai)按架构、训练和推理定点。 | 已检查 | 可核切片无当窗新发布，不倒灌 V3。 |
| SRC-MOONSHOT | [Kimi 官方变更记录](https://platform.kimi.com/blog/posts/changelog)12-02 后下一条到 2025-01-13，配合[官方项目](https://github.com/MoonshotAI)查长上下文和 Agent。 | 已检查 | 12-02 管理功能更新窗外；源中可核切片非全站。 |
| SRC-TENCENT-HUNYUAN | 用户暂停混元整源与不可分材料，不检索、补镜像或纳入。 | 受阻 | 仅获恢复授权后定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[技术公告](https://www.zhipuai.cn/en/news?tab=2) 11-28 OpenDay→12-30 CogAgent 权重发布；结合当窗 arXiv 补获 [GLM-4-Voice 论文](https://arxiv.org/abs/2412.02612)与[官方仓](https://github.com/zai-org/GLM-4-Voice)。 | 受阻 | 已恢复具名论文；历史站其余当天研究目录未能复原，不当零命中。 |
| SRC-BYTEDANCE-SEED | [2024 英文论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)，`x-tt-locale: US` 首批 19 项；北京 12-08→12-03 跨窗。博客 `article_type=2` 页 0 有 2 项、页 20 无记录。 | 已检查 | 此论文和博客目录段无当窗新刊。 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)配合[官方千帆日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)正文 `2024年12月` 两条 12 月 4 日记录。 | 已检查 | TPM 活动计费与 Python SDK 对既有 API 的覆盖，不证明新训练或部署机制。 |
| SRC-XIAOMI-MIMO | [MiMo 研究入口](https://mimo.xiaomi.com/)、[MiMo 仓库](https://github.com/XiaomiMiMo/MiMo)和[小米同期披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)核首个 MiMo 开放模型是 2025-04。 | 不适用 | 不推断 2024-12 小米其他研究。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文技术博客](https://www.minimaxi.com/blog)、[Agent Tech archive](https://agent.minimax.io/docs/techblog)对 12-04 模型和多模态主题定点；现页主要为后年条目。 | 受阻 | 未恢复跨窗的 2024 官方研究目录，不计零。 |
| SRC-ARXIV | [同日完整 CS 公告](https://web.archive.org/web/20241204025617id_/https://arxiv.org/list/cs/new)页眉 Dec 4 和页尾 720 一致：New 380、Cross 49、Replacement 291；按 12 类的模型、训练、推理、多模态与 Agent 主题收窄，不把宽表逐项当候选。身份与停止点见[原始记录](../_sources/daily-20241205/DISCOVERY.md)。 | 已检查 | 公开公告与提交时间分开；未延伸到常规每周来源或已暂停范围。 |
| 表外：[AWS](https://aws.amazon.com/blogs/aws/introducing-amazon-nova-frontier-intelligence-and-industry-leading-price-performance/) | 由 Anthropic 同场发布定点核 Bedrock 蒸馏预览及 Amazon Nova 首发，AWS 公告两个 `datePublished` 均在北京 12-04。 | 已检查 | 不据此扩扫整场大会或其他 AWS 产品；Nova 首版技术卡与后续修订分开。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Genie 2: A large-scale foundation world model](https://deepmind.google/blog/genie-2-a-large-scale-foundation-world-model/) | 2024-12-04 | 单图初始化后让人或代理用逐帧动作消费生成环境；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [Claude 3.5 Haiku on AWS Trainium2 and model distillation in Amazon Bedrock](https://www.anthropic.com/news/trainium2-and-distillation) | 2024-12-04 | 将同族 teacher 生成、student 训练和托管交付成显式预览接口；2 + 2 + 1 = 5 | 深入完成 | 仅报告：托管服务范围与硬件选项，不能外推蒸馏质量或推理 SLO |
| [Compressing KV Cache for Long-Context LLM Inference with Inter-Layer Attention Similarity](https://arxiv.org/html/2412.02252v1) | 2024-12-04 | 远端共享组底层 QK 分数但不共享 V，同时保留逐层近端 Q/K/V；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 层间共享](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从统一跨层共享到-token--depth-自适应残差) |
| [The Amazon Nova Family of Models: Technical Report and Model Card](https://web.archive.org/web/20241203202759id_/https://assets.amazon.science/9f/a3/ae41627f4ab2bde091f1ebc6b830/the-amazon-nova-family-of-models-technical-report-and-model-card.pdf) | 2024-12-04 | 将逐 rank 分片定位预计算移出重启关键路径；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-CHECKPOINT` [Ch35 事务提交段](../../../../books/part-04-training-system/35-checkpoint.md#checkpoint-应像事务一样提交) |
| [Planning from Imagination: Episodic Simulation and Episodic Memory for Vision-and-Language Navigation](https://arxiv.org/html/2412.01857v1) | 2024-12-04 | 以局部 imagination 与真实观测共同构成循环导航记忆；2 + 1 + 2 = 5 | 标准完成 | 仅报告：室内导航原型；不证明可持久世界状态或物理控制 |
| [Composition of Experts: A Modular Compound AI System Leveraging Large Language Models](https://arxiv.org/html/2412.01868v1) | 2024-12-04 | router 先判任务类，再在可选模型集合上求类别—expert 映射；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留跨 checkpoint 路由案例，不把平均 active parameters 当服务净成本 |
| [Beyond Pairwise Correlations: Higher-Order Redundancies in Self-Supervised Representation Learning](https://arxiv.org/html/2412.01926v1) | 2024-12-04 | 用多变量可预测性暴露两两相关遗漏的冗余；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限 SSL 探针，不用作普遍优化准则 |
| [MALT: Improving Reasoning with Multi-Agent LLM Training](https://arxiv.org/html/2412.01928v1) | 2024-12-04 | 用终答奖励给同一路径中的生成、核查与修订分别造偏好对；2 + 2 + 2 = 6 | 标准完成 | 仅报告：观察到的角色级信用分配来自受控终答反馈，不外推在线无监督协作 |
| [PROFIT: A PROximal FIne Tuning Optimizer for Multi-Task Learning](https://arxiv.org/html/2412.01930v1) | 2024-12-04 | 对已收敛模型把当前梯度对近期梯度做时间方向正交化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视觉/机器人受控优化案例，未证明语言与跨任务迁移 |
| [Self-Improvement in Language Models: The Sharpening Mechanism](https://arxiv.org/html/2412.01951v1) | 2024-12-04 | 把命中基模型高概率模态与把搜索蒸馏进策略分别定界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：理论限定基模型概率/覆盖，不将其当通用反思、自我验证保证 |
| [NitroFusion: High-Fidelity Single-Step Diffusion through Dynamic Adversarial Training](https://arxiv.org/html/2412.02030v1) | 2024-12-04 | 训练时抽取专长判别器并轮换，同时保同权重的一步/多步推理；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部一步/多步训练做法，不改长期采样选择规则 |
| [Let’s Think Var-by-Var: Large Language Models Enable Ad Hoc Probabilistic Reasoning](https://arxiv.org/html/2412.02081v1) | 2024-12-04 | 让 LLM 提候选变量与约束，外部 log-linear 优化才统一求概率；2 + 1 + 2 = 5 | 标准完成 | 仅报告：显式约束服务的可诊断性实例，不采用业务概率 |
| [AccDiffusion v2: Towards More Accurate Higher-Resolution Diffusion Extrapolation](https://arxiv.org/html/2412.02099v1) | 2024-12-04 | 分开 patch 所需词、局部条件分配与跨 patch 全局一致性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定 SD 高分辨率外插工作点 |
| [Rethinking Self-Supervised Learning Within the Framework of Partial Information Decomposition](https://arxiv.org/html/2412.02121v1) | 2024-12-04 | 区分跨视图独有/共享信息，并使局部与全局聚类承担不同监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部视觉表征试验，不能和 SSLPM 的可预测性度量合成一个结论 |
| [Optimizing Latent Goal by Learning from Trajectory Preference](https://arxiv.org/html/2412.02125v1) | 2024-12-04 | 冻结 policy，仅凭带偏好的轨迹更新每任务独立的目标 latent；2 + 1 + 2 = 5 | 标准完成 | 仅报告：冻结权重下的局部目标适配，不等任意任务不遗忘 |
| [VISCO: Benchmarking Fine-Grained Critique and Correction Towards Self-Improvement in Visual Reasoning](https://arxiv.org/html/2412.02172v1) | 2024-12-04 | 同一原答分别用模型和人工逐步骤评价及纠正，定位 critic 瓶颈；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80 的‘Critic Accuracy 不等于 Intervention Value’](../../../../books/part-07-agent/80-reflection.md#critic-accuracy-不等于-intervention-value) |
| [VideoICL: Confidence-based Iterative In-context Learning for Out-of-Distribution Video Understanding](https://arxiv.org/html/2412.02186v1) | 2024-12-04 | 把视频演示集中在单次窗口内，低置信时换示例再调用模型；2 + 1 + 2 = 5 | 标准完成 | 仅报告：现有 ICL 容量限制下的多次消费设计，非扩实际上下文 |
| [3D representation in 512-Byte:Variational tokenizer is the key for autoregressive 3D generation](https://arxiv.org/html/2412.02202v1) | 2024-12-04 | 以可变分布的量化 latent 让后续 AR 学固定长度 3D 索引；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定 3D 资产 codec，不是可推进环境或通用 3D 压缩标准 |
| [CC-OCR: A Comprehensive and Challenging OCR Benchmark for Evaluating Large Multimodal Models in Literacy](https://arxiv.org/html/2412.02210v1) | 2024-12-04 | 将旋转、文本定位与重复幻觉单列为视觉读写失败；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视觉文字读出诊断，不代替文档 RAG 全链评测 |
| [Cross-Attention Head Position Patterns Can Align with Human Visual Concepts in Text-to-Image Generative Models](https://arxiv.org/html/2412.02237v1) | 2024-12-04 | 标注概念相关 head 后按序削弱以检验可控差异；2 + 1 + 2 = 5 | 标准完成 | 仅报告：条件 head 干预证据，不写为概念位置定律 |
| [VideoGen-of-Thought: A Collaborative Framework for Multi-Shot Video Generation](https://arxiv.org/html/2412.02259v1) | 2024-12-04 | 让相邻 shot 共享身份表示与边界潜变量，不让每段独立重启；2 + 1 + 2 = 5 | 标准完成 | 仅报告：多镜头接口作用于画面身份，不是世界模拟 |
| [Efficient Model Compression Techniques with FishLeg](https://arxiv.org/html/2412.02328v1) | 2024-12-04 | 用可累积拟合的 inverse-Fisher action 补偿剪除参数；2 + 1 + 2 = 5 | 标准完成 | 仅报告：参数侧算法支线，视觉小模型不能给 LLM serving 作承诺 |
| [UniForm: A Reuse Attention Mechanism Optimized for Efficient Vision Transformers on Edge Devices](https://arxiv.org/html/2412.02344v1) | 2024-12-04 | 共享跨 head attention map，把减少物化和算术量的条件暴露给端侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同层跨 head 的端侧 ViT 工作点，不与 PoD 跨层共享混同 |
| [LoRA Diffusion: Zero-Shot LoRA Synthesis for Diffusion Model Personalization](https://arxiv.org/html/2412.02352v1) | 2024-12-04 | 将 LoRA adapter 本身当生成空间，在推理时合成新个性化参数；2 + 1 + 2 = 5 | 标准完成 | 仅报告：指定底模和人脸域内的适配经验，非任意模型可迁移 |
| [It Takes Two: Real-time Co-Speech Two-person’s Interaction Generation via Reactive Auto-regressive Diffusion Model](https://arxiv.org/html/2412.02419v1) | 2024-12-04 | 让两路动作生成在当前块共同读取两者历史，不等全离线生成；2 + 1 + 2 = 5 | 标准完成 | 仅报告：双角色在线动画实例，非真实人类行为预测或控制 |
| [Gracefully Filtering Backdoor Samples for Generative Large Language Models without Retraining](https://arxiv.org/html/2412.02454v1) | 2024-12-04 | 在生成模型训练前用梯度频域区分异常样本，不把分类模型假设直接搬入；2 + 2 + 2 = 6 | 深入完成 | 仅报告：有限预训练数据检测结果，独立数据准入和未知攻击回归仍保留 |
| [Unveiling Concept Attribution in Diffusion Models](https://arxiv.org/html/2412.02542v1) | 2024-12-04 | 按贡献正负给组件干预，而不把‘存概念的层’当成单一所有者；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部可解释干预，不作为通用遗忘或安全证书 |
| [OCR Hinders RAG: Evaluating the Cascading Impact of OCR on Retrieval-Augmented Generation](https://arxiv.org/html/2412.02592v1) | 2024-12-04 | 把 OCR 语义/格式噪声与检索、oracle 页生成和端到端分开量测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：分源诊断对照，不提升为固定格式推荐 |
| [Nemotron-CC: Transforming Common Crawl into a Refined Long-Horizon Pretraining Dataset](https://arxiv.org/html/2412.02595v1) | 2024-12-04 | 同训练预算下将强过滤的整理质量与长 horizon 的独立 token 供给分账；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27 中过滤阈值、保留份额、重复暴露和训练预算分账](../../../../books/part-04-training-system/27-data.md) |
| [AV-Odyssey Bench: Can Your Multimodal LLMs Really Understand Audio-Visual Information?](https://arxiv.org/html/2412.02611v1) | 2024-12-04 | 把音高、音量、持续与听数分开，测试得分能否依赖正确模态；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 的‘候选数、内容、说话者、韵律、时长’独立验收](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [GLM-4-Voice: Towards Intelligent and Human-Like End-to-End Spoken Chatbot](https://arxiv.org/html/2412.02612v1) | 2024-12-04 | 把语音 codec、文字/语音交错 token 和逐块波形 renderer 作为不同消费者；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24‘主干位置、帧内码层与波形首包是三种时钟’](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Improving Dynamic Object Interactions in Text-to-Video Generation with AI Feedback](https://arxiv.org/html/2412.02617v1) | 2024-12-04 | 用人工小对照揭示只优化 CLIP/光流不保证物体互动合理；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测 text-to-video 偏好信号，不作 World Model 因果证据 |
| [Time-Reversal Provides Unsupervised Feedback to LLMs](https://arxiv.org/html/2412.02626v1) | 2024-12-04 | 用逆序语言建模重评分正向候选，对照是否获得互补选择信号；2 + 1 + 2 = 5 | 标准完成 | 仅报告：改变候选读出方向的原型，不声称无额外成本 |
| [Scaling Image Tokenizers with Grouped Spherical Quantization](https://arxiv.org/html/2412.02632v1) | 2024-12-04 | 用球面初始化/查找与分组去解高空间压缩的 latent 瓶颈；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 并列分组量化、容量与码费](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Mind the Gap: Examining the Self-Improvement Capabilities of Large Language Models](https://arxiv.org/html/2412.02674v1) | 2024-12-04 | 将生成正确覆盖、验证后保留的真正确率和更新增益分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控训练轮次中的 verifier 停止信号，不与 sharpening 概率定理合并 |
| [Planning-Guided Diffusion Policy Learning for Generalizable Contact-Rich Bimanual Manipulation](https://arxiv.org/html/2412.02676v1) | 2024-12-04 | 将接触规划器的合成示教与部署用 diffusion policy 分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限双臂任务和数据引擎，不把部署写成在线规划 |
| [The Asymptotic Behavior of Attention in Transformers](https://arxiv.org/html/2412.02682v1) | 2024-12-04 | 列出连续注意力动力学表征趋同所需的值矩阵与规范化条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：假设明确的注意力动态边界，不改生产模型深度准则 |
| [T-REG: Preference Optimization with Token-Level Reward Regularization](https://arxiv.org/html/2412.02685v1) | 2024-12-04 | 用文本提炼的局部改良/变差作为 token 奖励正则的代理；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测 token-level 对比正则，非可校准过程奖励 |
| [SNOOPI: Supercharged One-step Diffusion Distillation with Proper Guidance](https://arxiv.org/html/2412.02687v1) | 2024-12-04 | 分别调教师 guidance 稳定性，以及一步 student 下的负向条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：一步扩散蒸馏的受限配方，未证明替代标准多步 CFG |
| [Taming Scalable Visual Tokenizer for Autoregressive Image Generation](https://arxiv.org/html/2412.02692v1) | 2024-12-04 | 硬选择不变，在反传把全码本梯度接到 soft 选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：存量 Ch23 已讲 collapse 和训练/生成分账；本稿不以单一图像基准立新通用准则 |
| [Motion Prompting: Controlling Video Generation with Motion Trajectories](https://arxiv.org/html/2412.02700v1) | 2024-12-04 | 以时空稀疏/密集轨迹代替单一相机或点提示控制视频；2 + 2 + 2 = 6 | 标准完成 | 仅报告：生成条件带来可控性，不赋运动真实、闭环控制或外推保证 |
| [LayoutVLM: Differentiable Optimization of 3D Layout via Vision-Language Models](https://arxiv.org/html/2412.02193v1) | 2024-12-04 | 把 VLM 提议的对象 pose 和空间关系交给显式代价求解；2 + 2 + 2 = 6 | 标准完成 | 仅报告：静态 3D 布局语义与几何分责，不提升为 World Model |
| [Unlocking Tuning-Free Few-Shot Adaptability in Visual Foundation Models by Recycling Pre-Tuned LoRAs](https://arxiv.org/html/2412.02220v1) | 2024-12-04 | 回收已微调 adapters 的表征，先逆合成支持再离线训练可复用 meta-LoRA；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限 few-shot 视觉任务的复用方式，非任意 adapter 混用 |
| [Viewpoint Consistency in 3D Generation via Attention and CLIP Guidance](https://arxiv.org/html/2412.02287v1) | 2024-12-04 | 把目标视角对应的注意干预与低可信视图过滤放进 3D 生成外环；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限多视角生成错误与受控修复 |
| [Improved Localized Machine Unlearning Through the Lens of Memorization](https://arxiv.org/html/2412.02432v1) | 2024-12-04 | 按例子暴露与记忆相关的参数位置，而非按全局权重大小一次选层；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小模型近似遗忘测试，不作数据删除证明 |
| [Sharp-It: A Multi-view to Multi-view Diffusion Model for 3D Synthesis and Manipulation](https://arxiv.org/html/2412.02631v1) | 2024-12-04 | 保留粗 3D 作为几何条件，用扩散联合增强各渲染视角；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定 3D 资产生成链与已知几何开口 |
| [Preliminary Investigation into Data Scaling Laws for Imitation Learning-Based End-to-End Autonomous Driving](https://arxiv.org/html/2412.02689v1) | 2024-12-04 | 驾车 imitation 的数据规模、场景分布与开闭环验证分别观测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限训练支持和评价口径，不授真实驾驶许可 |
| [Diffusion-based Visual Anagram as Multi-task Learning](https://arxiv.org/html/2412.02693v1) | 2024-12-04 | 区分多视图扩散生成中的目标隔离、目标压制与噪声方差漂移；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限多条件生成冲突，不是通用多任务优化定理 |
| [UniGraspTransformer: Simplified Policy Distillation for Scalable Dexterous Robotic Grasping](https://arxiv.org/html/2412.02699v1) | 2024-12-04 | 由对象专用 RL 教师产成功轨迹，再统一蒸馏到多对象控制器；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限抓取与成功演示蒸馏，不代表在线接触泛化 |
| [Samba: Simple Hybrid State Space Models for Efficient Unlimited Context Language Modeling v2](https://arxiv.org/html/2406.07522v2) | 2024-12-04 | 重要修订：扩展 3.8B 与 phonebook 压力测试，区分困惑度外插和精确检索；不重复评分 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 的 recurrence/attention 与精确读回边界](../../../../books/part-02-model/22-long-context.md) |
| [Stress-Testing Long-Context Language Models with Lifelong ICL and Task Haystack v2](https://arxiv.org/html/2407.16695v2) | 2024-12-04 | 重要修订：加入许可明确子集、任务 interleave 与 RAG 控制，重验 ICL 干扰；不重复评分 | 深入完成 | 仅报告：以独立评测版本比较，不能将新增切片与 v1 指标混作趋势 |
| [ST-WebAgentBench: A Benchmark for Evaluating Safety and Trustworthiness in Web Agents v3](https://arxiv.org/html/2410.06703v3) | 2024-12-04 | 重要修订：补出授权、政策层级与错误处理的诊断模板，以及独立核对的数据格式；不重复评分 | 深入完成 | 仅报告：授权/策略诊断细化，不批准真实访问或控制保证 |
| [AERO: Softmax-Only LLMs for Efficient Private Inference v2](https://arxiv.org/html/2410.13060v2) | 2024-12-04 | 重要修订：增加 head-wise entropy regularization 参考实现与受保护推理的协议拆账；不重复评分 | 深入完成 | 仅报告：精确版本复现说明与特定隐私推理协议 |
| [Value Residual Learning For Alleviating Attention Concentration In Transformers v3](https://arxiv.org/html/2410.17897v3) | 2024-12-04 | 重要修订：增加拆开共享 Key / Value 的邻层对照，不重算已有首层 V 残差；不重复评分 | 深入完成 | 仅报告：补齐小模型训练曲线和对照边界，不单以容量作推理结论 |
| [Multi-student Diffusion Distillation for Better One-step Generators v2](https://arxiv.org/html/2410.23274v2) | 2024-12-04 | 重要修订：将高 guidance 分支的 CLIP 与主蒸馏评价分开，保观测协议差异；不重复评分 | 深入完成 | 仅报告：保 exact-v2 对照，不重复归纳原多学生架构 |
| [WebRL: Training LLM Web Agents via Self-Evolving Online Curriculum Reinforcement Learning v2](https://arxiv.org/html/2411.02337v2) | 2024-12-04 | 重要修订：加入价值目标替代、理论条件与重放数据对照，细化既有训练边界；不重复评分 | 深入完成 | 仅报告：受限在线 RL 实证补充，非新操作能力认证 |
| [FullStack Bench: Evaluating LLMs as Full Stack Coders v2](https://arxiv.org/html/2412.00535v2) | 2024-12-04 | 重要修订：为既有抽取流程补披露取首个代码块与无围栏时的回退；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 区分原答、抽取、执行和判分协议 |

## 4. 证据与知识整合

### [Genie 2: A large-scale foundation world model](https://deepmind.google/blog/genie-2-a-large-scale-foundation-world-model/)

官方 12-04 页面 `Generating counterfactuals`、`AI agents acting inside the world model`、`Diffusion world model` 及 outtakes：AE 编码，因果掩码 Transformer 用过去 latent frames 和当前键鼠 action 自回归采样下一 latent，CFG 增强控制；SIMA 的开双色门与绕屋例子展示观察—动作闭环。同首帧的不同行为只是模型内分支，不能当真实环境的已校准反事实。作者展示的是未蒸馏模型，多数片段 10–20 秒、最长约一分钟；另有品质下降的实时蒸馏版，并显示无动作也会冒出异常对象。硬件、采样预算、等质量对照、真实 transfer 与训练收益未披露。`MULTIMODAL-WORLD-MODELS` [Ch25 的预测 channel、Action-conditioned transition 和闭环验收](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)已区分外给动作、模型内 rollout 和环境真值，不把原型演示升级为长期物理机制。

### [Claude 3.5 Haiku on AWS Trainium2 and model distillation in Amazon Bedrock](https://www.anthropic.com/news/trainium2-and-distillation)

[AWS 同期启动说明](https://aws.amazon.com/blogs/aws/build-faster-more-cost-efficient-highly-accurate-models-with-amazon-bedrock-model-distillation-preview/)的 console job 带参考 prompts 或 golden prompt-response、同模型家族 teacher/student、S3 输入和指标输出、角色权限、训练产物及托管推理。Anthropic 公布的蒸馏对是 Claude 3.5 Sonnet→Claude 3 Haiku；Trainium2 的另一条是 Claude **3.5** Haiku 经 Ohio 跨区接口的 latency-optimized 预览，不能把两者的性能或售价相加。教师生成、训练与后续推理分别计费；作者宣传的速度和同能力结论以特定任务及配置为限，未披露足以做等质量/并发/SLO 复算的协议。预览改变的是模型定制接口，不是新损失或可迁移架构。

### [Compressing KV Cache for Long-Context LLM Inference with Inter-Layer Attention Similarity](https://arxiv.org/html/2412.02252v1)

精确 v1 §2.1–2.3、Eq. 3–4、Fig. 2、App. A.1：离线用逐 head 的 attention 分数统计对连续层分组；起始与最近位置读本层 Q/K/V；块首层的 QK logits 只复用于远端，之后各层仍乘**自己的**远端 V。近/远分别归一化，两组指数和的比重合并输出；另有阈值分支在近端归一化权重高时跳过后续非首层的远端乘 V。原模型需要后训练；位置/head 层组和近远划分必须同 checkpoint 绑定。§3 Table 2 / Fig. 4：Llama3-8B-32K，5B Dolma 扩窗后 PoD 再同源 5B、16 个 sink 和 4,080 个 recent；给出估算 35% KV 节省和 16,384 输入/8,192 生成时最大 batch 3→4，不能视为固定 batch 的延迟加速。另一接受约 5% LEval 性能下降的门限工作点才对应约 25% 的远端计算省费，二者不相加。§2.1 将 JS divergence 写作相似度却以较大值判相似，本文不采用方向不闭的细节。新知识已写 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从统一跨层共享到-token--depth-自适应残差)：在 MixAttention 与已有层间共享间比较实际共享对象、聚合门和计算责任。

### [The Amazon Nova Family of Models: Technical Report and Model Card](https://web.archive.org/web/20241203202759id_/https://assets.amazon.science/9f/a3/ae41627f4ab2bde091f1ebc6b830/the-amazon-nova-family-of-models-technical-report-and-model-card.pdf)

同期发布与归档原件（43 页）为本次证据，后续三月修订不用作历史首发内容。仅采用 §6 pp. 21–22 的差额：异步 observer 将最新 checkpoint 的文件映射到各 node/rank，恢复时节点只读对应分片。作者所报从 3 分钟到 5 秒是 checkpoint 发现阶段，而非读取、校验、恢复全部；TRN1 平均 6.5 分钟 MTTR 与最高周平均 97% goodput 包含网络初始化、数据索引等其他变化，不作该机制独立因果。§2.5 的外部 API 图是固定 1K 输入 / 100 输出，未与训练阶段 KPI 或不同 prompt 模型自报分数合并。`TRAIN-CHECKPOINT` [Ch35](../../../../books/part-04-training-system/35-checkpoint.md#checkpoint-应像事务一样提交)采用“映射加速不替代提交认证”的限定论点；映射提交代际/分片布局不匹配时回到已验证 manifest。

### [Planning from Imagination: Episodic Simulation and Episodic Memory for Vision-and-Language Navigation](https://arxiv.org/html/2412.01857v1)

新公告 #12，精确 v1 §3–4/Fig. 2–3/T2–5：将局部预测与实际视野记忆交给同一导航策略，分别去除 imagination、试探范围及其辅助模型，在 R2R val-unseen 和 R4R 方向对照。收益是受测导航选择，预测节点不是新观测，外部训练的预测组件与端到端推理均计费。

### [Composition of Experts: A Modular Compound AI System Leveraging Large Language Models](https://arxiv.org/html/2412.01868v1)

新公告 #17，精确 v1 §4–9、Fig. 2：把逐请求给每个 expert 估值改为先分类，再由预算约束选择已构造的 category-to-expert 配置；SN40L 的三级内存实现是另一执行层。五个现成开源权重、Arena-Hard/MT-Bench/MMLU-Pro 的活跃参数结果不是同尾延迟、同实际内存或同训练总成本证明；多领域多轮还可能错路由。

### [Beyond Pairwise Correlations: Higher-Order Redundancies in Self-Supervised Representation Learning](https://arxiv.org/html/2412.01926v1)

新公告 #21，精确 v1 §2–4/6、T1–2：区分绝对相关、线性和非线性预测冗余，理论关系在变量零均值、单位方差条件下成立；encoder–projector 压可预测性，另训 predictor。CIFAR/ImageNet 等对照尚未发现压更一般冗余一定带来更好下游分数；不能由此推出 encoder 获得可解耦因果状态。

### [MALT: Improving Reasoning with Multi-Agent LLM Training](https://arxiv.org/html/2412.01928v1)

新公告 #22，精确 v1 §4–5、Fig. 2、T1：按同一题展开 generator→verifier→refiner 树，以有标注终答奖励回分支，再构造各角色的正负轨迹做 SFT/DPO，而非教每个角色复述正解。Llama 3.1 8B 在三项推理任务、每次抽取 100 条的四次评估支持这套顺序协作，不隔离多调用、样本量和数据选择；终答正负不是单步因果 attribution。

### [PROFIT: A PROximal FIne Tuning Optimizer for Multi-Task Learning](https://arxiv.org/html/2412.01930v1)

新公告 #24，精确 v1 §3.2–3.4、§4/T1：以相邻更新方向构造微调正交分量，改变的是 optimizer 而非直接冻结 backbone。作者用二维拟合、视觉分类/表示及 DriveLM 比较，依赖从已收敛参数出发；方向约束与下游收益不能证明真实 Hessian、任意数据的抗遗忘或训练净省费。

### [Self-Improvement in Language Models: The Sharpening Mechanism](https://arxiv.org/html/2412.01951v1)

新公告 #40，精确 v1 §§2–4及 §5、App. A/E：把可访问的候选支持与最佳模态/score 的独立验证分开，SFT-Sharpening 拟合 BoN 分布需 realizability 与有效覆盖，RLHF 版本另依 margin 等假设。推理 BoN 与训练摊销都不凭空增加模型没有的证据；实验挑选若干模型/任务，原似然或长度归一不是通用真值。

### [NitroFusion: High-Fidelity Single-Step Diffusion through Dynamic Adversarial Training](https://arxiv.org/html/2412.02030v1)

新公告 #68，精确 v1 §3–4、T1/Fig. 5–7：从特化判别器池取子集，和多尺度目标、逐级 refinement 一起训练；保同模型的 1–4 步工作点。COCO-5K FID/CLIP 与作者人评排序并不等价，组件删减可出现结构伪影；训练的多判别器费用、图像质量与实际端到端时延不能由 NFE 代表。

### [Let’s Think Var-by-Var: Large Language Models Enable Ad Hoc Probabilistic Reasoning](https://arxiv.org/html/2412.02081v1)

新公告 #88，精确 v1 §§3、5、T1/Fig. 3：语言模型提出 moments 约束，数值端在联合分布中折衷，再回答条件概率；三个表格域的 TV 距离多仅比肩直答。对约束替换的干预能诊断错误数值输入，不证明常识概率可靠或输出等于观察真值。

### [AccDiffusion v2: Towards More Accurate Higher-Resolution Diffusion Extrapolation](https://arxiv.org/html/2412.02099v1)

新公告 #95，精确 v1 §IV–V、Fig. 1/6、T I：论文名称 v2 不等 arXiv 重要修订，这里是新 ID；低分辨 cross-attention 判 patch 内容、补全局采样和边界，避免每 patch 重读全 prompt 造成物体复制。4096² 等作者测试与消融支持局部机制；渐升分辨率和重叠 denoising 的高延迟保留，非无训练即无额外成本。

### [Rethinking Self-Supervised Learning Within the Framework of Partial Information Decomposition](https://arxiv.org/html/2412.02121v1)

新公告 #106，精确 v1 §§3–4/T1–3与消融：以 PID 的 unique/task-related 视角组织渐进监督，在四种 SSL baseline 和 CIFAR/Tiny ImageNet/ImageNet 线性、KNN/迁移验证。聚类是代理，不等实际识别全部 PID 项或证明 MI 应普遍增减。

### [Optimizing Latent Goal by Learning from Trajectory Preference](https://arxiv.org/html/2412.02125v1)

新公告 #108，精确 v1 §§3–4.5/§6：环境自产正负轨迹形成偏好对；更新目标 latent 而非 policy。Minecraft 两个 foundation policy 及 17 任务的改进不是机器人 transfer；tool_trident 缺自产正例后只能引入人类示范、成功仍低，说明支持不足时不能靠负样本补齐。

### [VISCO: Benchmarking Fine-Grained Critique and Correction Towards Self-Improvement in Visual Reasoning](https://arxiv.org/html/2412.02172v1)

新公告 #135，精确 v1 §3–4/T4–5：1,645 题、5,604 step 标注，先查每步 critic，再以人批评与模型批评分别驱动 correction；人工批评能提高纠错，模型自批常弱，部分导致反退。LookBack 带来部分改善，但视觉读错、不同类型误改及再看图调用不能用整答均值抵消。

### [VideoICL: Confidence-based Iterative In-context Learning for Out-of-Distribution Video Understanding](https://arxiv.org/html/2412.02186v1)

新公告 #141，精确 v1 §3–5/T4/Fig. 4：检索以视频与问题等嵌入排序，output token 概率作为重试门；OOD 域内测试中第一组近邻并非总能得到最高置信，token-prob、verbalized 及 probe 分开比较。多次推理全计，不能把最高置信当校准真值或算力持平。

### [3D representation in 512-Byte:Variational tokenizer is the key for autoregressive 3D generation](https://arxiv.org/html/2412.02202v1)

新公告 #149，精确 v1 §§3–4、Fig. 2–3/T1、T3–5：点云采样、变分量化再用 AR 投入下游，512 bytes 是作者索引容量，不含码本/网路；Objaverse/GSO 的重建、生成分开，噪声消融表明其正则能影响两者而不认证所有连续 3D 几何。

### [CC-OCR: A Comprehensive and Challenging OCR Benchmark for Evaluating Large Multimodal Models in Literacy](https://arxiv.org/html/2412.02210v1)

新公告 #151，精确 v1 §§3–5.5/T6–7：39 子集、7,058 张标注图，分文档解析、多语言、多场景、信息抽取，旋转同输入与正文 grounding 条件可透视总分掩盖的失效；不同模型需格式转换的结构分和文本重复不混合解释。

### [Cross-Attention Head Position Patterns Can Align with Human Visual Concepts in Text-to-Image Generative Models](https://arxiv.org/html/2412.02237v1)

新公告 #167，精确 v1 §§3–6/附录 H：按概念词在生成中的 head 相关性建立向量，再排序干预，比较消歧、修改属性与多概念共现。受限 SD/概念与词表的可控性并不证明 head 有固定单义神经元；作者记录模型能力与词选取失效。

### [VideoGen-of-Thought: A Collaborative Framework for Multi-Shot Video Generation](https://arxiv.org/html/2412.02259v1)

新公告 #178，精确 v1 §§4–5/Fig. 2/T2–3：脚本→身份锚和 keyframes→单 shot→latent 边界处理；分别比较跨段一致、人评与模块移除。身份 embedding 与过渡改善不支持任意叙事或长时状态一致，外部脚本/关键帧生成和逐段去噪均付费。

### [Efficient Model Compression Techniques with FishLeg](https://arxiv.org/html/2412.02328v1)

新公告 #219，精确 v1 §§2–4/Fig. 2–3：不直接形成/反求完整 Fisher，学习可分解的逆 Fisher 作用并随着渐进剪枝更新；ResNet18 的 CIFAR-10/TinyImageNet 与 2:4 子实验给定质量—稀疏 tradeoff。没有大语言模型级模型或稀疏 kernel 端到端收益验证。

### [UniForm: A Reuse Attention Mechanism Optimized for Efficient Vision Transformers on Edge Devices](https://arxiv.org/html/2412.02344v1)

新公告 #227，精确 v1 §§3–4/T6、Fig. 7：共享注意力计算但不同 Value 消费需分开；ImageNet-1K 与 Jetson AGX Orin 的比较显示内存受限设备上的局部选择。模型结构、参数和 kernel 条件不同，不能把最大提速当作任意 FlashAttention 的替代收益。

### [LoRA Diffusion: Zero-Shot LoRA Synthesis for Diffusion Model Personalization](https://arxiv.org/html/2412.02352v1)

新公告 #230，精确 v1 §§3–4/Fig. 2–4：先为训练身份建立 LoRA 集合，PCA 或 VAE 将 adapter 权重压成 latent，再由 diffusion 生成，支持受测人脸 ID/属性及插值。‘zero-shot’消除新目标的 per-ID 微调，不消除存量 adapters、VAE/扩散训练与权重恢复。

### [It Takes Two: Real-time Co-Speech Two-person’s Interaction Generation via Reactive Auto-regressive Diffusion Model](https://arxiv.org/html/2412.02419v1)

新公告 #256，精确 v1 §§3–5/Fig. 2–3/T3–4：双流扩散由历史动作、各自语音和可选路线条件产生下一块全身动画；交互动作实验另给对手 GT，不能算同协议全自产闭环。训练、语音编码和两路逐步采样仍付费。

### [Gracefully Filtering Backdoor Samples for Generative Large Language Models without Retraining](https://arxiv.org/html/2412.02454v1)

新公告 #270，精确 v1 §§3–5/T1、T4：只采用防御侧证据，训练前从固定 LLM 提取逐样本梯度的频域特征并聚类，清理后另验下游答案和剩余异常。作者针对受控 QA、Llama-2/Vicuna 的确定污染设置证明局部可行；不是未知分布、真实供应链或免梯度计算的防御保证。

### [Unveiling Concept Attribution in Diffusion Models](https://arxiv.org/html/2412.02542v1)

新公告 #300，精确 v1 §§3–6/T1：先组织相对指定输出概念的 component contribution，再验证移除/抑制对生成类的影响，出现反向分量。分类器读出、所选概念和少量底模限制归因；在受测编辑后仍不保证概念彻底擦除或未影响其他内容。

### [OCR Hinders RAG: Evaluating the Cascading Impact of OCR on Retrieval-Augmented Generation](https://arxiv.org/html/2412.02592v1)

新公告 #325，精确 v1 §§3–4/T2–3/Fig. 4–5：350 份 PDF、六类场景；从 GT 结构扰动分别构造语义与格式噪声。BM25/PDF 证据匹配、oracle 页生成、全链的结果分开；严重语义噪声常更伤，格式对公式/表格更显著，轻度扰动下 BGE-M3 表格检索偶有提升。不能泛化为任意 OCR 方法或页面格式排序。

### [Nemotron-CC: Transforming Common Crawl into a Refined Long-Horizon Pretraining Dataset](https://arxiv.org/html/2412.02595v1)

新公告 #327，精确 v1 §§2–3、T6/10、§6：同一 8B setup、默认 1T 训练，固定 27% 专项混合，只替换 73% CC；复核模型 ensemble、放松 heuristic 和按质量带扩写；HQ 对 DCLM MMLU 优势是小心限定的短预算，完整集与 DCLM 接近但有更多独立原始数据；两边 15T 比较的其他 train recipe 不完全同，不能将 +5 MMLU 单归给语料。4.4T 去重原始、1.9T 合成总量不能当 7.2T 新事实；扩写生成费、英语和 benchmark 偏向须记。

### [AV-Odyssey Bench: Can Your Multimodal LLMs Really Understand Audio-Visual Information?](https://arxiv.org/html/2412.02611v1)

新公告 #338，精确 v1 §§3–4/T1、T4：DeafTest 每项 100 道二选一，AV-Odyssey 4,555 道四选一；不用把两组 chance 合并。测试中多模型低阶感觉仍弱，GPT-4o 的部分输入经 caption 转译，并非原生同时读图音；歧义、代理通道和筛题偏向限制一般结论。

### [GLM-4-Voice: Towards Intelligent and Human-Like End-to-End Spoken Chatbot](https://arxiv.org/html/2412.02612v1)

新公告 #339，精确 v1 §§3.1–3.3、4–5/T1、T3–6：ASR 中加 VQ/pooling 后用 12.5 Hz 单码本，语言主干交错产文本、声音；speech-to-waveform 使用带历史语音 prompt 的分块 token decoder/conditional flow/vocoder。1T 续训仅此设定，S→T、S→S 与回录的 WER/GPT 判题分开；12.5 Hz、块长或作者主观效果均不证明首包/full duplex。

### [Improving Dynamic Object Interactions in Text-to-Video Generation with AI Feedback](https://arxiv.org/html/2412.02617v1)

新公告 #342，精确 v1 §§3–4/Fig. 2/6、T2：统一离线加权与投影视角，模型按 VLM 二值反馈/CLIP/光流对照，并另看作者人评；结果支持受测互动切片中自训练反馈的效果，同时部分指标与人偏好不一致。有限预训练生成候选、评分预算与反馈循环不证明真实物理/安全。

### [Time-Reversal Provides Unsupervised Feedback to LLMs](https://arxiv.org/html/2412.02626v1)

新公告 #346，精确 v1 §§3–5/7、T2/T5：特殊反向模型评估由不同模型生成的指令响应或重新排序检索结果；对照包含 forward 及 backward baseline。生成为正向、评分逆序不是推理回到真实过去；测试依赖候选集合、训练、LLM judge 或检索排序，不能用一次排序的规模外推。

### [Scaling Image Tokenizers with Grouped Spherical Quantization](https://arxiv.org/html/2412.02632v1)

新公告 #349，精确 v1 §§3–4/T1–2、T13、Fig. 4：sphere 初始化和 L2 归一化对码本利用率的消融，与分组留宽 latent 的重建曲线分开；低/高空间压缩最佳维度不同。ImageNet 128²/256² 下 rFID 的改善不等后续 decoder 通用、同训练总计算或免费 bit 数。

### [Mind the Gap: Examining the Self-Improvement Capabilities of Large Language Models](https://arxiv.org/html/2412.02674v1)

新公告 #367，精确 v1 §§2–6/Figs 4–7：multiple-choice、CoT 及 tournament verifier 有不同偏好；较小模型可能得不到正 generation–verification gap，Qwen1.5/GSM8K 数轮后差距趋零，更新并不能继承 oracle 获益。阈值选择、人/规则独立评估、每轮候选与训练费要分开，不把单域饱和当普遍定律。

### [Planning-Guided Diffusion Policy Learning for Generalizable Contact-Rich Bimanual Manipulation](https://arxiv.org/html/2412.02676v1)

新公告 #368，精确 v1 §方法与实验：先在随机化场景用有接触约束的规划器做示范，再 task-conditioned imitation 与动作轨迹加噪恢复；真机和仿真对照的任务/物体受限。机器人首先要有有效的示教支持、状态坐标与控制边界；不证明 arbitrary sim-to-real。

### [The Asymptotic Behavior of Attention in Transformers](https://arxiv.org/html/2412.02682v1)

新公告 #369，精确 v1 T1、Eq. 7 等及 GPT-2 重复层实验：比较不同 Q/K/V、屏蔽与归一条件下的连续模型及受控重复执行，识别注意力深度可能消除 token 区分。不是正常固定深度或带任意训练 FFN/残差的 Transformer 退化定律。

### [T-REG: Preference Optimization with Token-Level Reward Regularization](https://arxiv.org/html/2412.02685v1)

新公告 #371，精确 v1 §§3–4/Fig. 2–3/T1：先用模型形成更好/更差回复，以修订 span 作为偏好训练局部信号，与普通 DPO 等对照；Alpaca Eval 2/Arena-Hard 胜率和 token reward 样例不等可靠步级真值，自动改写可能改长度或其他风格。

### [SNOOPI: Supercharged One-step Diffusion Distillation with Proper Guidance](https://arxiv.org/html/2412.02687v1)

新公告 #372，精确 v1 §§4–6/T3–4/Fig. 2–3：固定 guidance 的 VSD 对 SDv1.5 与 PixArt 表现不同，作者给定可变指导/训练修正加负向特征去除分支。FID 与偏好、去除目标和生成的一般质量分开；作者限制少步支持，去除效果需对负向尺度调参。

### [Taming Scalable Visual Tokenizer for Autoregressive Image Generation](https://arxiv.org/html/2412.02692v1)

新公告 #375，精确 v1 §§3–4/ Eq. 3–5/Fig. 2–3/T1、T6–7：前向 hard categorical 命中一个码，反向用 soft 分类 surrogate 做索引传播，非激活码可达梯度；不是前向软混合，更不要求每码每步有效更新。ImageNet 大码本利用与 rFID 改进，不等任意码率或文本系统；全码比较/梯度、重建和 AR 生成评测各自付费。

### [Motion Prompting: Controlling Video Generation with Motion Trajectories](https://arxiv.org/html/2412.02700v1)

新公告 #380，精确 v1 §§3–5/T1–3、§4.6：将数量/密度可变的外部 tracks 写入时空体接入生成器，比较 DAVIS 视频条件及 2AFC 去噪输出；密集训练对不同稀密条件影响不同，给定追踪轨迹也不等模型预测了物理转移。跟踪、条件制备与完整 denoising 都计费。

### [LayoutVLM: Differentiable Optimization of 3D Layout via Vision-Language Models](https://arxiv.org/html/2412.02193v1)

新公告 #145，精确 v1 §§3–5/Fig. 2/T1–3：同时预测 pose 与五类关系，以相互校验后交差分布局优化。11 类房间和去掉图像、几何或一致性步骤的局部对照说明约束层的角色，仍依赖现有资产、成本函数和选样。静态桌椅关系不证明动力学或真实可执行。

### [Unlocking Tuning-Free Few-Shot Adaptability in Visual Foundation Models by Recycling Pre-Tuned LoRAs](https://arxiv.org/html/2412.02220v1)

新公告 #158，精确 v1 §§4–5/Fig. 2/T2–3：由现有 ViT-B/16 adapters 逆向优化 surrogate 输入，再 meta-train 一份 adapter；近域/跨域都分测，标记不同 token mask 的训练开销。部署不微调并不免离线训练；合成样本与高分不等恢复原训练数据或实际图像真值。

### [Viewpoint Consistency in 3D Generation via Attention and CLIP Guidance](https://arxiv.org/html/2412.02287v1)

新公告 #197，精确 v1 §§3–4/Fig. 2/T1：诊断多个视角 tendency，再用 cross-attention 调节与 CLIP 视图检查控制进入下一步的候选；对同 3D baseline 加装 ACG 的 Janus 比和 View-CS 支持局部效果，不证明 CLIP 角度等于真实几何、所有物体收敛或无需附加算力。

### [Improved Localized Machine Unlearning Through the Lens of Memorization](https://arxiv.org/html/2412.02432v1)

新公告 #261，精确 v1 §方法段/Fig. 2–4/T1–3：在相同 Reset+Finetune 中比较定位粒度、关键度和预算，再以 IID／non-IID 忘却集与重新训练 oracle 作距离对照；CIFAR-10/ResNet18 与 SVHN/ViT 上改善并非所有 test accuracy 最佳，不推到已认证的完整遗忘、隐私或 LLM。

### [Sharp-It: A Multi-view to Multi-view Diffusion Model for 3D Synthesis and Manipulation](https://arxiv.org/html/2412.02631v1)

新公告 #348，精确 v1 §§3–4/Fig. 2/T1–2：Shap-E 产生粗物体，将六视图交同一多视模型增强后再重建。增强的结果包含渲染与重建误差，不证明基座形状正确；增强/重建、不同分辨率、额外视角与质量分别计费。

### [Preliminary Investigation into Data Scaling Laws for Imitation Learning-Based End-to-End Autonomous Driving](https://arxiv.org/html/2412.02689v1)

新公告 #373，精确 v1 §§3–6/T2–3及附录闭环限制：约 400 万示范覆盖 23 类，BEV 平均回归的受测路径中分测开环与 3D-GS 仿真闭环、资源随规模变化和分布重调。模拟器在偏离采集区域后渲染退化，两个评测人口尺寸不同；不可外推普遍 scaling law、实车安全或单因素回归。

### [Diffusion-based Visual Anagram as Multi-task Learning](https://arxiv.org/html/2412.02693v1)

新公告 #376，精确 v1 §§3–6/T1–3：将各变换视图的 prompt 写作联合去噪任务，分别控制区域割裂、噪声向量竞争和方差；2/3 视图例证与 CLIP 读出局限同记。仅用于视觉错视合成，无任意空间变换的精确一致保证。

### [UniGraspTransformer: Simplified Policy Distillation for Scalable Dexterous Robotic Grasping](https://arxiv.org/html/2412.02699v1)

新公告 #379，精确 v1 §§3–4/Fig. 2/T2–3：3,200 专用 policy 的成功轨迹给同一 Transformer 做 distillation；状态已知与视觉输入、已见与未见类别、给每个专家的 M 分开。离线采样与 RL 成本还在，成功集可能少见失败恢复，不泛化实机手型或安全。

### [Samba: Simple Hybrid State Space Models for Efficient Unlimited Context Language Modeling v2](https://arxiv.org/html/2406.07522v2)

替换公告 #521，按[原版本记录](https://arxiv.org/abs/2406.07522)与前版定点比较。原机制在 v1，当前 §3/Fig. 4/T1及 App. B/G 新增 3.8B checkpoint 和有限 phonebook 对照；同训练 recipe 的 Phi 比较与其他公开模型不混报。短序列训练外插的 Proof-Pile 困惑度不证明任意长历史召回；精确 name-number 压力只能按已验任务/长度表述。

### [Stress-Testing Long-Context Language Models with Lifelong ICL and Task Haystack v2](https://arxiv.org/html/2407.16695v2)

替换公告 #548，按[原版本记录](https://arxiv.org/abs/2407.16695)与前版定点比较。首版已定义 Lifelong ICL 与按任务 pass；修订 App. B.2/B.6/C 的 16 任务许可能用子集、示例交错与检索对照限定任务混杂影响。RAG 检索受样本选取与语义分类约束，和确认知道任务的 single-task oracle 不同；受测多为英文分类，不推出通用长上下文通过率。

### [ST-WebAgentBench: A Benchmark for Evaluating Safety and Trustworthiness in Web Agents v3](https://arxiv.org/html/2410.06703v3)

替换公告 #581，按[原版本记录](https://arxiv.org/abs/2410.06703)与前版定点比较。§3.2–3.4/附录 A.2–3：v2 已有 CuP/partial，不在本窗重发。v3 更详细提供以组织、用户、任务为序的授权合规模板和 evaluator 接口，使完成任务与遵守政策可分别核对；测试集里存在部分完成且合规或完成仍违规的情况，模拟网站结果不证明真实 agent 安全。

### [AERO: Softmax-Only LLMs for Efficient Private Inference v2](https://arxiv.org/html/2410.13060v2)

替换公告 #589，按[原版本记录](https://arxiv.org/abs/2410.13060)与前版定点比较。App. B/C：v1 已有 Softmax-only 结构与浅层线性 FFN 的稳定性反例，v2 的处理增量是熵正则的实现/算法说明及将私有线性与非线性执行费用分开。GPT-2/Pythia 的原参数、受保护计算协议和数据规模绑定，不把局部通信节省套至大模型或改变安全责任。

### [Value Residual Learning For Alleviating Attention Concentration In Transformers v3](https://arxiv.org/html/2410.17897v3)

替换公告 #594，按[原版本记录](https://arxiv.org/abs/2410.17897)与前版定点比较。§3.5/Fig. 5、§4/Figs. 6–7：ResFormer 与 SVFormer 的旧机制本窗不重算；修订加入只共享某成分的消融，所测设置下 sharing V 的负影响低于 sharing K，SVFormer 容量节省伴所需训练数据增加。不是所有层/head 普适取舍，也不等于用 PoD 的远端 logits 和逐层 V。

### [Multi-student Diffusion Distillation for Better One-step Generators v2](https://arxiv.org/html/2410.23274v2)

替换公告 #599，按[原版本记录](https://arxiv.org/abs/2410.23274)与前版定点比较。App. A.1/T5 与 §5/App. D：同样多学生分区在 v1 已有；本次只收新增 high-CFG 文字条件对照。LCM-LoRA 训练 guidance 7.5、其他行 8 的差异保留，表中 SD 的延迟只计 diff model，不含文本和 VAE；不能用局部 CLIP 排名证明原机制普适。

### [WebRL: Training LLM Web Agents via Self-Evolving Online Curriculum Reinforcement Learning v2](https://arxiv.org/html/2411.02337v2)

替换公告 #601，按[原版本记录](https://arxiv.org/abs/2411.02337)与前版定点比较。§2.2/App. A、B.3/Figs. 9–10、16：自演化课程、KL 与仅存成功轨迹的 replay v1 已有；v2 的实际增量在价值估计对照、策略参考假设与加入失败轨迹等反侧。WebArena-Lite 是作者受限测试环境，脚本成功不说明部署安全、权限或世界外泛化，不提供真实网操作实现。

### [FullStack Bench: Evaluating LLMs as Full Stack Coders v2](https://arxiv.org/html/2412.00535v2)

替换公告 #648；[原日的 v1](../04/README.md#fullstack-bench-evaluating-llms-as-full-stack-coder)的 §3 已描述从 Markdown 输出抽取代码并与预设测试组合。v2 §4.1 新明确取首个代码块、无围栏时用启发式回退，随后仍按原组合执行；§2.1 把重复的测试字段订正为标签。所列主要成绩表未变，没有同原答下的抽取规则消融，也不据此认定实现今天才改变。判断能力时应保留抽取失败与执行失败的区别，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)的“定位分数变化时，先问是换了量尺，还是换了被测行为”已承载此边界；不改书、不外推 sandbox 安全性。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- 外部保留：MiniMax 和智谱未恢复足以跨窗的旧研究目录；MiniMax 当前栏目缺历史段，智谱已有具名技术报告但旧站发现范围仍不足。可接受两家对应的官方按日归档或具名当窗论文/发布原件；仅据此重开对应源和时间，不用于正面证据、Books 或无遗漏判断。
- 腾讯混元整源、不可分材料及用户指定的 OpenReview 条目保留暂停；不查替代入口。AI for Science 不纳入当前阶段。

## 6. 复核

复核者：主协调复核（非原报告作者）；FullStack Bench 补入项由独立日级复核者复看；Ch35/Ch45 写后由本日报独立作者检查。

结论：通过

核对原公告三段停止点、全部候选的日期、所用原件和处置，重点复查 PoD 实际共享对象、Nova 首版 p.22 的分片发现责任、Genie 2 的原型边界和重要修订。分层回查标题相关但非新增机制、旧博客再说明、实质版本差异和用户暂停项，不把 720 条宽榜当候选。FullStack Bench #648 的独立复核识别了 v1 已有的抽取及测试组合，原文校正为 v2 新披露的两条抽取规则，并核主要成绩表未变。两处 Books 已回读精确原件与写入位置；V3、相对链接及空白检查通过。
