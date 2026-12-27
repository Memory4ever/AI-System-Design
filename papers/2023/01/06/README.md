# Daily Research — 2023-01-06

**规范：** V3
**窗口：** 2023-01-05 ～ 2023-01-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:59:03+08:00

## 1. 结论

算子能融合，不代表每一层循环都值得插入前处理。Ch49 增补按操作数比较重算与缓存的例子。arXiv 宽表 311 条经主题筛查，入选 8 个家族，1 项深入并整合、7 项标准且仅报告。没有把作者实验外推为生产收益；机构缺口见 §5。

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
| SRC-ARXIV | [发现与筛选](../_sources/daily-20230106/DISCOVERY.md)：同页三栏逐项编号至 #311，主题检索与标题补查 | 已检查 | 限上述主题 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [oneDNN Graph Compiler: A Hybrid Approach for High-Performance Deep Learning Compilation](https://arxiv.org/pdf/2301.01333v1) | 2023-01-05 | 把图中前后处理放入内核模板的不同循环层时，要分别计算复用次数与缓存代价；2 + 2 + 3 = 7 | 深入完成 | 整合：INFER-TENSORRT-LLM [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)「从计算图开始」 |
| [Attribute-Centric Compositional Text-to-Image Generation](https://arxiv.org/pdf/2301.01413v1) | 2023-01-05 | 罕见组合缺真实配图时，可用属性重组与近似图像表示补充匹配监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告：代理表示和领域词表限定可迁移性 |
| [Semi-MAE: Masked Autoencoders for Semi-supervised Vision Transformers](https://arxiv.org/pdf/2301.01431v1) | 2023-01-05 | 伪标签筛掉低置信样本时，可保留弱增强图像的重建信号；2 + 1 + 2 = 5 | 标准完成 | 仅报告：无法从联合分类结果单独推断伪标签质量 |
| [The Predictive Forward-Forward Algorithm](https://arxiv.org/pdf/2301.01452v1) | 2023-01-05 | 以正负样本的局部学习和生成反馈替代贯穿全网的误差反传；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小型递归系统尚未验证扩大训练的资源收益 |
| [Audio-Visual Efficient Conformer for Robust Speech Recognition](https://arxiv.org/pdf/2301.01456v1) | 2023-01-05 | 融合模型是否仍利用弱模态，需要分别遮蔽输入检查；2 + 1 + 2 = 5 | 标准完成 | 仅报告：中间监督依赖可逐帧对齐的转写任务 |
| [On the Convergence of Stochastic Gradient Descent in Low-precision Number Formats](https://arxiv.org/pdf/2301.01651v1) | 2023-01-05 | 低精度下要分开处理梯度和参数写回误差，缩小步长未必收紧误差界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：拟凸与噪声前提不支持直接设定深网步长 |
| [Extending Source Code Pre-Trained Language Models to Summarise Decompiled Binaries](https://arxiv.org/pdf/2301.01701v1) | 2023-01-05 | 衡量代码语言模型迁移时要区分可见名称、上游恢复错误和训练重复；2 + 1 + 2 = 5 | 标准完成 | 仅报告：摘要重合度不能证明程序语义理解 |
| [Iterated Decomposition: Improving Science Q&A by Supervising Reasoning Processes](https://arxiv.org/pdf/2301.01751v1) | 2023-01-05 | 让开发者沿调用记录定位失败子任务，再分别改选择和生成步骤；2 + 2 + 2 = 6 | 标准完成 | 仅报告：人工可见标准答案，不能外推到自主纠错 |

## 4. 证据与知识整合

### [oneDNN Graph Compiler: A Hybrid Approach for High-Performance Deep Learning Compilation](https://arxiv.org/pdf/2301.01333v1)

v1 图 2–4。微内核外的循环模板预留插入位置，按张量切片、调用次数和临时缓冲估算代价，与不融合比较。图 3 的位置 4 和 5 只隔一个列循环：A 的切片不变，内移会按列块数重复执行，B 的切片随内移缩小。第 6 页对 B 的偏好和缓存成本描述不一致，只取伪码能直接读出的形状差别。若后处理要消费完整点积，必须等归约完成。Ch49 原有迭代域对齐讨论后接四列块例子，补入按操作数选择位置的推导。

表 1、图 7–8 及第 12 页：32 核 Xeon Platinum 8358 上以已做权重预处理和后操作融合的库为对照，另测关闭粗粒度融合的编译器。MLP_1 的 INT8 工作集可容入 L2，合并循环减少同步；MLP_2 首层 K=479 的单算子落后，循环也没合全。多头注意力的基线未融合前一矩阵乘与 softmax，不能把全部性能差归给插入位置。仅支持静态子图上的选择方法，不外推到 GPU 服务。

### [Attribute-Centric Compositional Text-to-Image Generation](https://arxiv.org/pdf/2301.01413v1)

v1 §3.2–3.6、表 3–4。真实图文对训练与重组属性的特征对训练交替，文本映射估计图像编码，独立判别器判断匹配。CUB 逐项加上属性对比和无配图训练后，R-Precision 提高；配套的 CLIP 范数惩罚在 CUB 上却未改善 FID。仍需真实图像训练映射并微调编码器，不能推成没有图像数据也能学到组合分布。

### [Semi-MAE: Masked Autoencoders for Semi-supervised Vision Transformers](https://arxiv.org/pdf/2301.01431v1)

v1 图 1、表 1–3。弱增强图像产生高置信标签，监督强增强视图；另对弱增强图像遮块，借共享编码器和小解码器恢复像素。ImageNet 一成标注的实验里，向 Semiformer 加分支改善分类，主表纯 ViT 与双骨干却不是等配置比较。增加编码和解码工作，不据此认定训练更快或伪标签必然更准。

### [The Predictive Forward-Forward Algorithm](https://arxiv.org/pdf/2301.01452v1)

v1 §2、图 2、表 1。表征回路用相邻层状态和本层好坏分数更新连接，另训练生成回路重建输入。两隐层、每层两千单元的五次试验中，MNIST 和 K-MNIST 分类平均错误率接近但均略高于反传前馈网。结构不同，且正负两阶段和多步状态更新也要计算，不能把省去全网反传当成降低总训练成本。

### [Audio-Visual Efficient Conformer for Robust Speech Recognition](https://arxiv.org/pdf/2301.01456v1)

v1 §2.3、图 4、表 7–8。定期用中间 CTC 预测监督融合前表示，并把预测投影回后续层。在 LRS2/3 音视频系统中遮掉声音时，加入模块后转写词错率下降；纯音频模型则无一致改善。模块增加参数与运算，且额外损失和预测回注未分离；不能用联合输入的准确率替代单模态可用性。

### [On the Convergence of Stochastic Gradient Descent in Low-precision Number Formats](https://arxiv.org/pdf/2301.01651v1)

v1 定理 4.3、图 5–8。在连续且满足 Hölder 条件的拟凸目标、闭凸集投影、单位噪声拟次梯度下，若两种误差序列各自独立同分布、零均值，且与梯度及彼此不相关，函数值下极限的上界中，方向误差的方差项随步长增加，写回误差的方差项与步长成反比。逻辑回归上仅梯度使用 Bfloat、写回保留单精度的经验界接近单精度基线；代价是保留高精度更新，且误差矩是估计值，不保证实际舍入噪声满足假设。

### [Extending Source Code Pre-Trained Language Models to Summarise Decompiled Binaries](https://arxiv.org/pdf/2301.01701v1)

v1 §VI 表 II、III、V。对 CodeT5-base 分别微调，真实去符号样本比合成删名样本得分更低，但前者还改变可恢复函数集合，不能全归因于失去名称。去重后反编译代码的 BLEU-4 和完全匹配率都下降；清洗也改变样本量与分布，另需处理成本，不能反推差额全是背诵。

### [Iterated Decomposition: Improving Science Q&A by Supervising Reasoning Processes](https://arxiv.org/pdf/2301.01751v1)

v1 §2.2、图 2、7 和表 4。用有参考答案的样本调试语言模型程序，在 ICE 展开的执行轨迹里找到出错步骤，再改分解或上下文。QASPER 的 100 道 NLP 论文问题上，按“不曾提及”的困惑度选择段落优于原基线，继续裁剪反而下降；改配自动选择的少样本示范后，人工语义判断与 F1 都更好。人工诊断、反复评估与多次调用未等预算，结论限开发流程。

## 5. 缺口与下一步

本窗无普通待办。

终态保留项：§2 中 Anthropic、Google、Meta、Moonshot、智谱、Seed、文心、MiniMax 的入口只支持所列可见范围。当前目录、同期存档或官方变更接口未能还原完整当日发布，无法据此排除遗漏；若取得任一对应日期的官方目录、公告或带日期的原稿，只定点重开该源和关联判断。腾讯混元仅待用户解除暂停后再查当日研究列表。上述限制不用于正面证据、Books 或无遗漏断言。

窗外：§2 筛选记录 #24、119、145 先行正文和 #275 引理更正应按各自公开日核对，不移至本日。

## 6. 复核

复核者：主协调者（非作者）

结论：通过

核当日来源范围、8 项机制和实验边界、oneDNN 伪码与 Ch49 写后 A/B 切片例；对照前稿、纠错 #275、280 记录，抽查 #119、134 等排除，未把已有选择依据算成新修订，未重读无关宽表。 V3 单份校验通过。
