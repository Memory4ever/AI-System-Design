# Daily Research — 2023-01-31

**规范：** V3
**窗口：** 2023-01-30 ～ 2023-01-30
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:08:54+08:00

## 1. 结论

本窗完成主题筛选，入选并审阅 23 个家族：22 篇新稿标准审阅后仅报告，另 1 项重要修订深入核对后整合到 Ch36。FedAvg 只抽部分客户端时，参数求和和样本计数必须取同一集合；用全体样本作分母，甚至无法保持不变的模型。另有两个选型反例：视频按问题检索帧仅在部分长视频上优于均匀采样，逻辑谬误分类加入更多相似案例反而退步。两者均不足以固定通用检索预算。机构目录限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 全响应 1492 条按 pubDate 转北京时间取本窗；无匹配条目 | 已检查 | 仅公开流 |
| SRC-ANTHROPIC | Research、News 首屏与 sitemap 对齐发布字段，按本窗找模型及对齐；同期目录存档未命中 | 受阻 | 无逐日完整目录 |
| SRC-GOOGLE-AI | [Research Atom](https://blog.research.google/feeds/posts/default?published-min=2022-12-30T16:00:00Z&published-max=2023-01-30T16:00:00Z&max-results=100) 4/4 按 published 转北京时间，无同日博文；[DeepMind 存档](https://web.archive.org/web/20230124223413id_/https://www.deepmind.com/blog) 首项为上年 12 月；[Pubs](https://web.archive.org/web/20230130172022id_/https://research.google/pubs/) 为动态目录 | 受阻 | 博客以外未恢复逐日论文索引 |
| SRC-META-AI | Research、Blog 与 [同期出版目录](https://web.archive.org/web/20230114115637id_/https://research.facebook.com/publications/)、[月底快照](https://web.archive.org/web/20230131082620id_/https://research.facebook.com/publications/) 首屏按日核对；未定位当日主线发布 | 受阻 | 出版日非首次公开，目录不全 |
| SRC-QWEN | 官方站与 [Qwen 仓库](https://github.com/QwenLM/Qwen)；该模型公开仓始于 2023-08 | 不适用 | 不覆盖阿里其他研究 |
| SRC-DEEPSEEK | 官网及 [DeepSeek-LLM](https://github.com/deepseek-ai/DeepSeek-LLM) 公开仓始于 2023-11 | 不适用 | 限该系列 |
| SRC-MOONSHOT | 平台 Blog 与 MoonshotAI 公开项目页按长上下文与推理核日，博客可见日期始于 2024 年，未取到同期快照 | 受阻 | 无本窗原目录 |
| SRC-TENCENT-HUNYUAN | 依用户暂停设置未访问，不以镜像绕过 | 受阻 | 暂停 |
| SRC-ZAI | 智谱 Research 首查，交叉 zai-org、发行说明与 [GLM-130B 时间线](https://github.com/zai-org/GLM-130B)；未定位同日模型事件 | 受阻 | 研究页未回溯至完整日表 |
| SRC-BYTEDANCE-SEED | Research、论文目录与项目页查模型与训练；[团队介绍](https://seed.bytedance.com/en/)仅给成立年份，未取得同期目录 | 受阻 | 无法仅据年份判断当日 |
| SRC-BAIDU-ERNIE | 博客及 [ERNIE](https://github.com/PaddlePaddle/ERNIE) 公开时间线核文心模型训练；历史提交区间 API 返回 403 | 受阻 | 无逐日变更索引 |
| SRC-XIAOMI-MIMO | 官网及 [MiMo 公开仓](https://github.com/XiaomiMiMo/MiMo) 始于 2025-04 | 不适用 | 限 MiMo 系列 |
| SRC-MINIMAX | 中英文博客、MiniMax-AI 与 Agent Tech Blog 当前可见条目按日期查语言、多模态、Agent；未能追至同期，存档无日表 | 受阻 | 历史索引缺失 |
| SRC-ARXIV | [发现与筛选](../_sources/daily-20230131/DISCOVERY.md)：1 月 30 日公告三栏至 #427，十二分类主题查询及标题补检 | 已检查 | 限约定主题与公开说明 |
| SRC-OPENREVIEW | [ICLR 在审稿与公开日程](../_sources/daily-20230131/DISCOVERY.md)，对照 #102、103、113、243 | 已检查 | 仅判早稿，不猜精确首日 |
| 表外：[ACL Anthology](https://aclanthology.org/2022.emnlp-main.314/) | [#52、70 论文原件](../_sources/daily-20230131/DISCOVERY.md) | 已检查 | 仅判 EMNLP 2022 已刊 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Improving Cross-modal Alignment for Text-Guided Image Inpainting](https://arxiv.org/pdf/2301.11362v1) | 2023-01-30 | 修补图像时，可要求受损视图保留完好视图的词与图块对应；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有配对参照的修补任务，不能证明通用语义对齐 |
| [A Symbolic Emulator for Shuffle Synthesis on the NVIDIA PTX Code](https://arxiv.org/pdf/2301.11389v1) | 2023-01-30 | 相邻线程可复用一次访存，但静态位移和运行时可用性都要确认；2 + 2 + 2 = 6 | 标准完成 | 仅报告：性能依赖访存模式及具体 GPU 代际 |
| [3DShape2VecSet: A 3D Shape Representation for Neural Fields and Generative Diffusion Models](https://arxiv.org/pdf/2301.11445v1) | 2023-01-30 | 形状表示可用向量集合替代固定网格，容量要分别按重建和生成验收；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限 ShapeNet 与指定解码器 |
| [How poor is the stimulus? Evaluating hierarchical generalization in neural networks trained on child-directed speech](https://arxiv.org/pdf/2301.11462v1) | 2023-01-30 | 常见问句上的正确率无法区分线性与层次句法规则；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定英语儿童导向语料与小型网络 |
| [Projected Subnetworks Scale Adaptation](https://arxiv.org/pdf/2301.11487v1) | 2023-01-30 | 持续适配不必冻结独立层段，也可约束少量梯度步后可恢复的任务参数；2 + 1 + 2 = 5 | 标准完成 | 仅报告：依赖具体任务顺序及部分旧样本 |
| [Semi-Parametric Video-Grounded Text Generation](https://arxiv.org/pdf/2301.11507v1) | 2023-01-30 | 长视频可先按问题检索帧，再让语言解码器融合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受帧索引召回与视频时长限制 |
| [Matching Linear Algebra and Tensor Code to Specialized Hardware Accelerators](https://arxiv.org/pdf/2301.11659v1) | 2023-01-30 | 识别矩阵运算和决定是否交给加速器，是两次不同判断；2 + 2 + 2 = 6 | 标准完成 | 仅报告：随机对照不能担保重写等价 |
| [Probing Out-of-Distribution Robustness of Language Models with Parameter-Efficient Transfer Learning Methods](https://arxiv.org/pdf/2301.11660v1) | 2023-01-30 | 部署轻量微调前，要在目标底座单测分布外检测；2 + 1 + 2 = 5 | 标准完成 | 仅报告：能量排序不能提供生产拒答阈值 |
| [Can We Use Probing to Better Understand Fine-tuning and Knowledge Distillation of the BERT NLU?](https://arxiv.org/pdf/2301.11688v1) | 2023-01-30 | 不能只凭句法探针结果决定蒸馏保留了多少任务能力；2 + 1 + 2 = 5 | 标准完成 | 仅报告：探针可解码性与泛化不等价 |
| [Input Perturbation Reduces Exposure Bias in Diffusion Models](https://arxiv.org/pdf/2301.11706v1) | 2023-01-30 | 缓解逐步采样的输入失配，可以只扰动训练输入而保留原噪声目标；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不同采样步数受益不等，尚未确定真实误差分布 |
| [Pre-training for Speech Translation: CTC Meets Optimal Transport](https://arxiv.org/pdf/2301.11716v1) | 2023-01-30 | 按语音识别错误率选预训练目标，可能错过更利于翻译的表示；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局限双语开发集和特定预训练组合 |
| [Incorporating Knowledge into Document Summarization: an Application of Prefix-Tuning on GPT-2](https://arxiv.org/pdf/2301.11719v1) | 2023-01-30 | 检验摘要事实增强前要先核对推理时能否获得输入关系；2 + 1 + 2 = 5 | 标准完成 | 仅报告：参考摘要提供了额外信息，不能归因于前缀 |
| [Diffusion Models as Artists: Are we Closing the Gap between Humans and Machines?](https://arxiv.org/pdf/2301.11722v1) | 2023-01-30 | 调扩散引导强度时，类别可辨度要与偏离参照的范围一起看；2 + 1 + 2 = 5 | 标准完成 | 仅报告：代理距离不等于人的创造性判断 |
| [Meta-Learning Mini-Batch Risk Functionals](https://arxiv.org/pdf/2301.11724v1) | 2023-01-30 | 全数据风险直接套在小批次可能失真，可用验证目标学习批内损失权重；2 + 1 + 2 = 5 | 标准完成 | 仅报告：收益随风险定义而变 |
| [Moûsai: Text-to-Music Generation with Long-Context Latent Diffusion](https://arxiv.org/pdf/2301.11757v1) | 2023-01-30 | 长音频可拆成文本到压缩序列和序列到波形两次生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：四分类听辨无法验证长程结构 |
| [Reinforcement Learning from Diverse Human Preferences](https://arxiv.org/pdf/2301.11774v1) | 2023-01-30 | 有分歧的偏好监督下，可按各奖励模型的置信信号加权；2 + 1 + 2 = 5 | 标准完成 | 仅报告：用回报模拟的标注者不能代表真实人群 |
| [BOMP-NAS: Bayesian Optimization Mixed Precision NAS](https://arxiv.org/pdf/2301.11810v1) | 2023-01-30 | 部署低比特模型时，量化微调放在搜索内还是搜索后会改变得到的前沿；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仅核小型视觉网络的精度与存储取舍 |
| [Reading and Reasoning over Chart Images for Evidence-based Automated Fact-Checking](https://arxiv.org/pdf/2301.11843v1) | 2023-01-30 | 图表核验先控制文本序列化方式，再判断是否需要换视觉编码器；2 + 1 + 2 = 5 | 标准完成 | 仅报告：未独立分离坐标嵌入的贡献 |
| [Learning the Effects of Physical Actions in a Multi-modal Environment](https://arxiv.org/pdf/2301.11845v1) | 2023-01-30 | 动作后果模型要分开验收可见图像和显式状态两种输入权限；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只测属性预测，未检查闭环规划 |
| [Case-Based Reasoning with Language Models for Classification of Logical Fallacies](https://arxiv.org/pdf/2301.11879v1) | 2023-01-30 | 检索库规模和推理时拼入多少案例需要分开选；2 + 2 + 2 = 6 | 标准完成 | 仅报告：任务与编码器限定，不能固定通用检索条数 |
| [Tree-structured Policy Planning with Learned Behavior Models](https://arxiv.org/pdf/2301.11902v1) | 2023-01-30 | 按自车动作分支预测他车反应时，要在闭环中重选预测器；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖仿真器和预测分布，不能外推实车安全 |
| [Large Language Models Are Implicitly Topic Models: Explaining and Finding Good Demonstrations for In-Context Learning](https://arxiv.org/pdf/2301.11916v1) | 2023-01-30 | 挑选上下文示例时可先估任务概念，再联合考虑示例顺序；2 + 1 + 2 = 5 | 标准完成 | 仅报告：任务分类增益不能证明模型按该隐变量推理 |
| [Communication-Efficient Learning of Deep Networks from Decentralized Data](https://arxiv.org/pdf/1602.05629v4) | 2023-01-30 | 重要修订：v4 更正 FedAvg 部分参与时的求和范围和归一化分母；不重复评分 | 深入完成 | 整合：TRAIN-DISTRIBUTED-TRAINING [Ch36](../../../../books/part-04-training-system/36-distributed-training.md)「联邦协作：先定义共同对象，再定义 Merge」 |

## 4. 证据与知识整合

### [Improving Cross-modal Alignment for Text-Guided Image Inpainting](https://arxiv.org/pdf/2301.11362v1)

v1 §2.3 式 5–11、表 7、图 3。将原图与掩码图各自同文本编码，匹配两张词与图块相似度矩阵，另约束视觉先验。去掉跨模态蒸馏或样本内蒸馏都使重建指标下降；增大对齐权重时 FID 先降后升。需额外原图前向及损失计算，修补指标不独立衡量词义。

### [A Symbolic Emulator for Shuffle Synthesis on the NVIDIA PTX Code](https://arxiv.org/pdf/2301.11389v1)

v1 §5、清单 6、§7 图 2。符号执行 PTX，找各控制路径上位移一致的读，先保留源值再由 warp 内 shuffle 取回；源越界或 warp 不完整时执行原读。KernelGen 套件跨四代 GPU 有正有负，Volta 生成许多 shuffle 的例子反降。条件判断、寄存器与占用率都会影响代价，未验证模型端到端加速。

### [3DShape2VecSet: A 3D Shape Representation for Neural Fields and Generative Diffusion Models](https://arxiv.org/pdf/2301.11445v1)

v1 图 3、6，表 4–6。交叉注意力把点云压成向量集合，自注意力交换信息，再按查询点读出形状；扩散发生在该集合上。增加向量数改善重建但扩大注意力开销；每向量的压缩通道从 32 增至 64，重建 IoU 略升，无条件生成的渲染 FID 却变差，不宜仅按重建选容量。

### [How poor is the stimulus? Evaluating hierarchical generalization in neural networks trained on child-directed speech](https://arxiv.org/pdf/2301.11462v1)

v1 图 2–3、附录 G。特制问句使第一个助动词与主句助动词不同，才让两条规则给出不同预测。十次重复下 LSTM 与 Transformer 在冲突题上都更偏线性选择，且不同词对差异较大。增加下一词预训练对两类模型方向不同，首词正确也不表示整句生成成功。

### [Projected Subnetworks Scale Adaptation](https://arxiv.org/pdf/2301.11487v1)

v1 算法 3–4、表 4。控制元参数漂移，保留旧样本时还约束重新适配得到的旧任务参数。CLIP ResNet-50 从 MSCOCO 转 ImageNet 后，SNP 比直接微调保留更多旧任务零样本准确率，新任务零样本准确率却较低。多次计算适配和距离有代价，不能保证消除遗忘。

### [Semi-Parametric Video-Grounded Text Generation](https://arxiv.org/pdf/2301.11507v1)

v1 图 2、表 2–4。预计算各帧表示，按问题向量内积取候选，各帧与问题独立编码，再边缘化或在解码器融合。相对均匀采样，解码器融合版本在超过 60 秒的 Next-QA 子集受益，在短子集和 MSRVTT-QA 则略降。仍需建库、检索及多次编码，未入选帧无法由后续融合恢复。

### [Matching Linear Algebra and Tensor Code to Specialized Hardware Accelerators](https://arxiv.org/pdf/2301.11659v1)

v1 图 3、§5.3、§8、图 10、表 2。先分类、动态推断变量和维度，再用约束与名称距离缩小 API 参数映射，随机输入比输出，另预测给定形状上是否值得替换。50 个 GEMM 案例识别 42 个，存在候选过多及剪枝漏检；收益预测在平台交界处也有误判。合成与测试有成本，行为匹配不能替代等价证明。

### [Probing Out-of-Distribution Robustness of Language Models with Parameter-Efficient Transfer Learning Methods](https://arxiv.org/pdf/2301.11660v1)

v1 表 1–2。对意图分类器的 logits 取能量分数。CLINC 远分布外样本上，调 0.1% 参数的前缀方案在 GPT-J 的 AUROC 略高于全量微调，在 GPT-Neo 则落后，增至 1% 还下降。少更新权重不免除底座、比例和检测器选择成本；点估计不证明优势显著。

### [Can We Use Probing to Better Understand Fine-tuning and Knowledge Distillation of the BERT NLU?](https://arxiv.org/pdf/2301.11688v1)

v1 图 3、表 2、§5。用非上下文基线扣除词面线索后，比较微调 BERT、蒸馏学生及 Tiny Transformer。三者在 Leyzer 末层条件边探针的分数相同，Malicious NLU 准确率却相差很大。探针依赖额外标注和读出器，低分分不清信息缺失和难以读出。

### [Input Perturbation Reduces Exposure Bias in Diffusion Models](https://arxiv.org/pdf/2301.11706v1)

v1 算法 3、式 7–8、表 2、5。额外独立扰动只进带噪输入，监督仍是原噪声，区别于同步增加噪声和目标。CIFAR-10 上按千步训练、用确定性 DDIM 采样时，十步 FID 较基线降低，到千步几乎无差。要调扰动幅度，不能推断误差本身独立同分布或墙钟等比缩短。

### [Pre-training for Speech Translation: CTC Meets Optimal Transport](https://arxiv.org/pdf/2301.11716v1)

v1 图 3、表 1、3。语音侧用 CTC，再按内容和位置以最优传输匹配语音与文本序列。MuST-C 英德、英法开发集上，CTC 相对交叉熵的识别词错率更高，翻译 BLEU 却提高；加对齐损失后 BLEU 再升。需成对编码和额外计算；机器翻译预训练下共享权重还有退化，不能直接套用。

### [Incorporating Knowledge into Document Summarization: an Application of Prefix-Tuning on GPT-2](https://arxiv.org/pdf/2301.11719v1)

v1 表 5–6、图 2 及第 9 页讨论。GPT-2 前缀微调引入从参考摘要抽出的关系，CNN/DailyMail 与 XSum 的 ROUGE 提高，CoCo 反而下降。该指标依赖遮住源文关键词前后的预测差，可能偏向照抄。部署还要从可见信息抽关系；不等输入下，两项指标都不能确认事实更可靠。

### [Diffusion Models as Artists: Are we Closing the Gap between Humans and Machines?](https://arxiv.org/pdf/2301.11722v1)

v1 §3.2、图 3–4。把 QuickDraw-FS 单样本条件生成结果按与参照的 SimCLR 特征距离分箱，再看原型网络的识别率。增大无分类器引导强度提高可辨度，却收窄与参照的距离范围。分箱需要额外编码与分类，只按平均识别率挑模型会忽略这一损失。

### [Meta-Learning Mini-Batch Risk Functionals](https://arxiv.org/pdf/2301.11724v1)

v1 算法 1、表 3–4。按样本损失排序，展开数步内层训练，再用较大验证批的目标更新聚合函数。CIFAR-10 上五次实验，学习方案的 CVaR 低于直接批内计算及热启动对照，均值方差风险却比二者差。需预留验证数据、反传展开步骤，不保证无偏。

### [Moûsai: Text-to-Music Generation with Long-Context Latent Diffusion](https://arxiv.org/pdf/2301.11757v1)

v1 图 3–5、§4.3、§6.1–2。训练时先压缩幅度谱，生成时在文本条件下扩散得到潜变量，再以其为条件扩散解码波形。压缩减少前级序列长度，后级仍要迭代。三名听者对两种方法共 80 个片段四选一，作者报告比 Riffusion 更容易辨认目标曲风；不证明分钟级结构连贯或实时运行。

### [Reinforcement Learning from Diverse Human Preferences](https://arxiv.org/pdf/2301.11774v1)

v1 §3.2–3.3、图 6–7。以潜变量分布相对先验的 KL 构造权重，汇总多个奖励估计。Walker walk 中相对等权平均，回报曲线波动较小；Cheetah run 仅有一名受限标注者时仍落后理想反馈。须训练并维护多个模型，稳定性不是价值判断正确性的证据。

### [BOMP-NAS: Bayesian Optimization Mixed Precision NAS](https://arxiv.org/pdf/2301.11810v1)

v1 §VI 图 6–8、表 IV。贝叶斯搜索同时选结构与位宽。CIFAR-10 上直接做训练后量化会压低极低位宽候选的早期分数，搜索结束才补量化感知微调，精度与体积前沿仍不及在搜索中就微调。后者增加搜索成本；不能推出同等预算优势、推理延迟或语言模型收益。

### [Reading and Reasoning over Chart Images for Evidence-based Automated Fact-Checking](https://arxiv.org/pdf/2301.11843v1)

v1 图 3、表 2–3。ChartBERT 在识别文本之外编码位置和轴信息。ChartFC 上模板组织比顺序拼接准确率高，强视觉语言基线加入图中文字也改善。需要 OCR 与结构处理；不能把组合收益全算作空间推理能力。

### [Learning the Effects of Physical Actions in a Multi-modal Environment](https://arxiv.org/pdf/2301.11845v1)

v1 图 2、表 1。PIGPeN-Vis 上预测动作后全部对象属性，动作输入加图像提高整体完全匹配率，仍远落后直接给符号属性。符号上再加图像，整体略升，零样本均值却降且有波动。多付视觉编码成本，不保证泛化改善。

### [Case-Based Reasoning with Language Models for Classification of Logical Fallacies](https://arxiv.org/pdf/2301.11879v1)

v1 表 3、图 2。将近邻案例与待判文本交给 ELECTRA 判断逻辑谬误。该消融中用一成案例库表现最好；域内、域外都以取一例优于不取和多取。查询与编码增加开销，结果未把上下文容量和检索噪声拆开，不能据此认定库越小越好。

### [Tree-structured Policy Planning with Learned Behavior Models](https://arxiv.org/pdf/2301.11902v1)

v1 图 1、表 III。候选动作树上接条件环境响应树，为观测到不同后续情况预留决策。nuScenes 的 BITS 闭环模拟中，默认离散潜变量 Agentformer 下碰撞率低于稳健和贪心的非分支策略，改用高斯潜变量则高于二者。分支增加预测与搜索量，开环精度不能担保规划收益。

### [Large Language Models Are Implicitly Topic Models: Explaining and Finding Good Demonstrations for In-Context Learning](https://arxiv.org/pdf/2301.11916v1)

v1 图 1、算法 2、图 2–4。用标注数据拟合概念词元，按后验得分取前若干例，再枚举其排列选序。八个分类任务的四样例实验中平均优于随机，指令微调 GPT-3 系列上优势较小。另付概念训练和排列打分代价，不能直接扩到大量示例。

### [Communication-Efficient Learning of Deep Networks from Decentralized Data](https://arxiv.org/pdf/1602.05629v4)

[v3 第 5 页](https://arxiv.org/pdf/1602.05629v3#page=5)算法 1 只为抽中的客户端计算新参数，聚合时却遍历全部 K 个客户端，分母也取总样本量，未抽中者本轮的新参数无定义。本窗 v4 第 5 页算法 1 与脚注 4 将求和限制到抽样集合 Sₜ，并以该集合样本数之和 mₜ 为分母。全员参与时两式一致；部分参与时若只改求和范围，权重和会小于一。不能由勘误倒推原实验实现有误。

Ch36 已交代一轮可归并什么状态，缺少分母选择的可执行检查。已在「Federated Tensor Type 定义一轮协议能表达什么」补入 2、6、12 条样本的三客户端例：只抽前两家且均返回，权重应为 2/8 和 6/8。即使只归并参数加权和与计数，也须保证两者来自同一轮同一集合。超时处理、抽样代表性和本地多步更新偏差仍是不同问题。

## 5. 缺口与下一步

本窗无可继续执行的待办。

终态保留项：§2 中 Anthropic、Google、Meta、Moonshot、智谱、Seed、文心、MiniMax 的入口只支持所列可见范围。当前目录、同期存档或官方变更接口未能还原完整当日发布，无法据此排除遗漏；若取得任一对应日期的官方目录、公告或带日期的原稿，只定点重开该源和关联判断。腾讯混元仅待用户解除暂停后再查当日研究列表。上述限制不用于正面证据、Books 或无遗漏断言。

窗外线索（不阻塞本窗）：[筛选记录](../_sources/daily-20230131/DISCOVERY.md)中 #52、70 的 EMNLP 2022 稿、#102、103、113、243 的 2022 年公开审稿，以及 #220、234 的 2022、2021 年相关原件，若处理原归属窗口，先据当时原件确认准确首次公开日，再查该次贡献是否已审。

## 6. 复核

复核者：主协调者（非作者）

结论：通过

核三栏、机构与按需来源，逐项检查 23 个家族的准入、证据范围和处置，抽查 #76、102、103、113、220、243 及替换 #298、389、400、420。定点核 #228 检索消融、#277 两版算法 1 和 Ch36 写后衔接：确认权重不变量与参与集合边界，不以伪代码勘误推断实验使用了错误实现。未逐项复读其余宽表或复现实验。 V3 单份校验通过。
