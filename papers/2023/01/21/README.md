# Daily Research — 2023-01-21

**规范：** V3
**窗口：** 2023-01-20 ～ 2023-01-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:58:55+08:00

## 1. 结论

小语料上加掩码重建能提高图文分类准确率，扩大语料后同池化读出却出现退步。选择预训练目标要复验数据与读出方式。CS 公告宽表 330 条，按主题筛选及机构日切后确认 13 个候选家族，均完成标准审阅；局部实验和受限理论只保留在报告，未改书。离线质量与理论结果不衡量在线并发、吞吐或 SLO。早稿归属和机构限制见 §5。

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
| SRC-ARXIV | [官方 CS 公告](https://web.archive.org/web/20230120100237id_/https://arxiv.org/list/cs/new)；Fri, 20 Jan 23，新 169、交叉 28、替稿 133，十二类按主题及标题补筛至 330/330，见[筛选](../_sources/daily-20230121/SCREEN.md) | 已检查 | 限清单主题 |
| 表外：[Gipp Lab](https://gipplab.uni-goettingen.de/wp-content/papercite-data/pdf/wahle2021a.pdf) | 与 08130 学位论文核早稿 | 受阻 | 缺存档上线日 |
| 表外：[ACL Anthology](https://aclanthology.org/) | 核两篇期刊日期，条目见筛选 | 已检查 | 限发表日 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Learning-Rate-Free Learning by D-Adaptation](https://arxiv.org/pdf/2301.07733v1) | 2023-01-20 | 初始点离最优解多远通常未知，在线估计距离下界可替代一轮学习率搜索；2 + 1 + 2 = 5 | 标准完成 | 仅报告：凸界不覆盖自回归预训练 |
| [Catapult Dynamics and Phase Transitions in Quadratic Nets](https://arxiv.org/pdf/2301.07737v1) | 2023-01-20 | 线性化失稳不必导致最终发散，保留非线性权重回缩的学习率区间；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只对特定齐次网络和数据给出充分条件 |
| [Understanding and Detecting Hallucinations in Neural Machine Translation via Model Introspection](https://arxiv.org/pdf/2301.07779v1) | 2023-01-20 | 流畅度难识别整句脱离原文，用源贡献分布代替生成概率筛查幻觉；2 + 1 + 2 = 5 | 标准完成 | 仅报告：内部归因和两种翻译方向不足以校准通用问答 |
| [Self Supervision Does Not Help Natural Language Supervision at Scale](https://arxiv.org/pdf/2301.07836v1) | 2023-01-20 | 小数据上重建辅助对比学习有效，扩展后同池化对照反转，需重验目标组合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练语料与规模同变，无法给出切换阈值 |
| [From English to More Languages: Parameter-Efficient Model Reprogramming for Cross-Lingual Speech Recognition](https://arxiv.org/pdf/2301.07851v1) | 2023-01-20 | 冻结英语识别骨干后比较相同参数量的残差适配与跨层重编程；2 + 1 + 2 = 5 | 标准完成 | 仅报告：仅七语种识别任务的容量折中 |
| [Multimodal Video Adapter for Parameter Efficient Video Text Retrieval](https://arxiv.org/pdf/2301.07868v1) | 2023-01-20 | 静态图文模型迁往视频时，把时序信息和跨模态共享置入小适配器；2 + 1 + 2 = 5 | 标准完成 | 仅报告：未独立证明更低运行成本或稳定优于全调 |
| [Understanding the diffusion models by conditional expectations](https://arxiv.org/pdf/2301.07882v1) | 2023-01-20 | 识别低维数据在去噪末端的目标奇异性，检查有界网络能否逼近；2 + 1 + 2 = 5 | 标准完成 | 仅报告：几何假设不能直接量化离散采样误差 |
| [A Nonstochastic Control Approach to Optimization](https://arxiv.org/pdf/2301.07902v1) | 2023-01-20 | 把反复训练中的步长等调参改写为反馈策略选择，限定事后最优的比较集；2 + 1 + 2 = 5 | 标准完成 | 仅报告：稳定性和轮次假设不推出单次非凸收敛 |
| [Fast Inference in Denoising Diffusion Models via MMD Finetuning](https://arxiv.org/pdf/2301.07969v1) | 2023-01-20 | 固定短采样链反传分布差异，以额外微调换低步数生成质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特征选择影响结论，不能推到通用采样器 |
| [AtMan: Understanding Transformer Predictions Through Memory Efficient Attention Manipulation](https://arxiv.org/pdf/2301.08110v1) | 2023-01-20 | 大模型梯度归因受显存限制，改以重复前向干预注意力衡量输入影响；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只改变特定解释器的内存和时间折中 |
| [Language Embeddings Sometimes Contain Typological Generalizations](https://arxiv.org/pdf/2301.08115v1) | 2023-01-20 | 探针可能只识别亲缘和接触信号，按语系及地域隔离再看学到了何种语序；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定平行译本和类型学标签，非所有语言模型的能力判决 |
| [An SDE for Modeling SAM: Theory and Insights](https://arxiv.org/pdf/2301.08203v1) | 2023-01-20 | 锐度惩罚会改变负曲率方向的稳定性，扰动半径需看局部谱；2 + 1 + 2 = 5 | 标准完成 | 仅报告：二次连续流并不等价于实际离散 SAM |
| [Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture](https://arxiv.org/pdf/2301.08243v1) | 2023-01-20 | 不重建像素而预测多个缺失块的上下文化表示，联合选择目标与可见范围；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部消融未隔离全部训练预算与空间几何 |

## 4. 证据与知识整合

### [Learning-Rate-Free Learning by D-Adaptation](https://arxiv.org/pdf/2301.07733v1)

v1 定理 1、§7.5–6：在凸、G-Lipschitz 且起始距离下界有效时，从累积梯度更新下界，用来缩放步长，给出渐近 O(DG/√n) 误差；不需要估计量收敛到真实距离。Book-Wiki 上原版 GPT 的困惑度接近调好参的基线只是经验支持，COCO 上初始过拟合仍需调整权重衰减，省的是一个搜索维度。

### [Catapult Dynamics and Phase Transitions in Quadratic Nets](https://arxiv.org/pdf/2301.07737v1)

v1 表 1、式 (12)、附录 B：在单样本 (1,0) 的纯二次模型中，学习率超过初始切核对应的线性阈值，输出误差可先放大；若能持续保证步长与当步核值乘积小于 4，参数平方范数反而不增。表中可行上界还取决于初值和特征谱，区间可能为空；不能把训练突升一律解释为会自行恢复。

### [Understanding and Detecting Hallucinations in Neural Machine Translation via Model Introspection](https://arxiv.org/pdf/2301.07779v1)

v1 §4–5、表 3–4：在扰动样本上用逐层相关性传播得到的源贡献训练小分类器，到域外天然译文的人标样本（英中 216、德英 230）检验。德英/英中 F1 为 90.9/95.5，高于 LASER，但德英 AUC 略低。要访问翻译模型内部，样本富集了正例，不能据此估算真实误报负担或局部事实错误。

### [Self Supervision Does Not Help Natural Language Supervision at Scale](https://arxiv.org/pdf/2301.07836v1)

v1 表 4、6：在图文对比上加掩码重建需要额外解码训练。固定 GAP 读出，CC 11.3M 上 ImageNet 零样本准确率由 29.3 到 33.5，换到网页 1.4B 后由 61.8 到 57.4；大集线性探针也未改善（75.9 对 75.7）。这反驳无条件叠加收益，不隔离数据规模、质量与优化预算的作用。

### [From English to More Languages: Parameter-Efficient Model Reprogramming for Cross-Lingual Speech Recognition](https://arxiv.org/pdf/2301.07851v1)

v1 表 2：在 MLS 七种语言上，冻结英语 Conformer，11M 可调参数的注意力重编程平均 WER 12.6±0.4，增加桥接后 11.9±0.3，残差适配 13.5±0.2，仍不及全调 270M 的 10.5。保留整套骨干前向，不能按可训练参数比例折算训练时长。

### [Multimodal Video Adapter for Parameter Efficient Video Text Retrieval](https://arxiv.org/pdf/2301.07868v1)

v1 表 1 与时序消融：冻结 CLIP ViT-B/16，聚合帧和局部时间特征并共享部分映射；MSR-VTT 用 2.56% 可调参数，文搜视频 R@1 为 46.0±0.4，全调 45.7。只适配帧特征也能达到 45.7；小差距不够证明时序模块单独获益，更不是免除多帧编码。

### [Understanding the diffusion models by conditional expectations](https://arxiv.org/pdf/2301.07882v1)

v1 定理 3.2–3.3：紧低维流形外一点若有唯一最近点且邻域密度为正、连续，噪声时间趋零时 score 大小按到流形的距离除以时间发散。与先加高斯噪声的平滑目标对照，限制目标幅度可能换来分布偏移；这不是实际网络都等价增噪或任意截断都有害的证明。

### [A Nonstochastic Control Approach to Optimization](https://arxiv.org/pdf/2301.07902v1)

v1 算法 2、假设 1–3 与定理 9：把当前与上一步迭代量、历史梯度组成状态，借历史扰动的线性组合更新控制量。梯度增长、初始范数和时变系统稳定性受控时，对文中受限策略类有次线性累积遗憾；需存扰动历史并跨轮更新，对照不是可任意预知未来的调参器。

### [Fast Inference in Denoising Diffusion Models via MMD Finetuning](https://arxiv.org/pdf/2301.07969v1)

v1 表 I、图 1：沿 DDIM 展开采样，按生成与真实特征的最大均值差异微调。CIFAR-10 无条件五步 Inception FID 从 32.7 到 5.48，用 CLIP 特征训练则为 6.79。训练特征与评价器重合可能有利于前者，十五步还落后表中 DPM-Solver Type-1；要支付反传成本，少步数不是实测加速。

### [AtMan: Understanding Transformer Predictions Through Memory Efficient Attention Manipulation](https://arxiv.org/pdf/2301.08110v1)

v1 §3、图 8：逐个抑制输入 token 及相关邻居的注意力，观察目标预测变化。在单张 A100 80GB、batch 1、128–1024 tokens、6.0–17.3B 的作者对照中，占用接近普通前向，部分梯度方案超显存，未聚合时耗时却随长度明显增长。精度 Not Disclosed；这是离线归因而非请求解码，干预响应不是因果真值。

### [Language Embeddings Sometimes Contain Typological Generalizations](https://arxiv.org/pdf/2301.08115v1)

v1 受限留一法、表 1、图 4b：1295 种语言的译本上，把同语系、同大区、疑似远距接触对象排出训练折。关系从句与名词顺序的投影 F1 为 0.851，分类仅 0.648；用这一标签训练的分类器反而更好地预测介词类成分位置。说明标注可提取不等于表示掌握该属性；筛掉关联样本也会减少监督，不能把差额全归泄漏。

### [An SDE for Modeling SAM: Theory and Insights](https://arxiv.org/pdf/2301.08203v1)

v1 §4.1 式 (15)、引理 5：在二次目标的未归一化 USAM 确定性流中，曲率 λ 变为 λ(1+ρλ)。正谱方向收敛更快，但负谱方向也可能变成吸引方向；若所有非零负方向均翻转，非退化鞍点也能吸引。不能套给归一化版本、随机训练或零曲率平坦方向。

### [Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture](https://arxiv.org/pdf/2301.08243v1)

v1 表 6–7：上下文编码器和预测器从可见区域推断动量目标编码器的块表示。ImageNet-1K 仅用 1% 标签线性评估，ViT-B/16 预训 300 轮、平均可见比例同为 0.25，多块与象限方案 top-1 为 54.2 和 15.5。ViT-L/16 表示目标优于像素，但为 500 对 800 轮，还要运行目标编码器，不能推出等算力收益或跨视频有效。

## 5. 缺口与下一步

终态保留项：§2 中 Anthropic、Google、Meta、Moonshot、智谱、Seed、文心、MiniMax 的入口只支持所列可见范围。当前目录、同期存档或官方变更接口未能还原完整当日发布，无法据此排除遗漏；若取得任一对应日期的官方目录、公告或带日期的原稿，只定点重开该源和关联判断。腾讯混元仅待用户解除暂停后再查当日研究列表。上述限制不用于正面证据、Books 或无遗漏断言。

另保留 [2301.08130](https://arxiv.org/pdf/2301.08130v1)：多教师预测加权可能改变蒸馏目标。封面署 2021 年、实验室存相近版本，文件修改时间非首次上线时间，不能认定本次公告为首次公开。待学校入库记录、作者发布记录或带日期的原稿快照可定日，只恢复此项及实际归属日，不计候选及 Books。

## 6. 复核

复核者：主协调者（非作者）

结论：通过

核 13 项机制、对照、证明假设及报告限定。抽查 07794、07836、07902、08243，按控制策略比较类追回 07902，检视 08115 分层反例；08130 年份不等于公开日，未用于正面证据。未逐篇核无关宽表或复算作者结果。 V3 单份校验通过。
