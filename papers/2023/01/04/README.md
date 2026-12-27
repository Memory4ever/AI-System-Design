# Daily Research — 2023-01-04

**规范：** V3
**窗口：** 2023-01-03 ～ 2023-01-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:51:02+08:00

## 1. 结论

同时预测多个位置时，逐个提交能缓解同轮独立抽样的错误，却不能消除模型在不同掩码下的偏好矛盾。剪枝也有类似的验收问题：零值比例相同，允许自由选位置和强制每四个留两个，重构代价与可执行性都不同。

公告宽表 493 条。按主题和标题补检后审完 12 个家族，深入 3、标准 9；Ch24 与 Ch49 各补一处，Muse 由 Ch24 现有论证覆盖，其余仅报告。机构历史目录仍有限制。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 全响应 1492 条按 pubDate 转北京时间取本窗；Waymark 视频生成微调案例，无可对照训练机制 | 已检查 | 仅公开流 |
| SRC-ANTHROPIC | Research、News 首屏与 sitemap 对齐发布字段，按本窗找模型及对齐；同期目录存档未命中 | 受阻 | 无逐日完整目录 |
| SRC-GOOGLE-AI | [Research Atom](https://blog.research.google/feeds/posts/default?published-min=2022-12-30T16:00:00Z&published-max=2023-01-30T16:00:00Z&max-results=100) 4/4 按 published 转北京时间，无同日博文；[DeepMind 存档](https://web.archive.org/web/20230124223413id_/https://www.deepmind.com/blog) 首项为上年 12 月；[Pubs](https://web.archive.org/web/20230130172022id_/https://research.google/pubs/) 为动态目录 | 受阻 | 博客以外未恢复逐日论文索引 |
| SRC-META-AI | Research、Blog 与 [同期出版目录](https://web.archive.org/web/20230114115637id_/https://research.facebook.com/publications/)、[月底快照](https://web.archive.org/web/20230131082620id_/https://research.facebook.com/publications/) 首屏按日核对；GliTr 已有 [早稿](https://arxiv.org/abs/2210.13605)，多视图配准属对应估计 | 受阻 | 出版日非首次公开，目录不全 |
| SRC-QWEN | 官方站与 [Qwen 仓库](https://github.com/QwenLM/Qwen)；该模型公开仓始于 2023-08 | 不适用 | 不覆盖阿里其他研究 |
| SRC-DEEPSEEK | 官网及 [DeepSeek-LLM](https://github.com/deepseek-ai/DeepSeek-LLM) 公开仓始于 2023-11 | 不适用 | 限该系列 |
| SRC-MOONSHOT | 平台 Blog 与 MoonshotAI 公开项目页按长上下文与推理核日，博客可见日期始于 2024 年，未取到同期快照 | 受阻 | 无本窗原目录 |
| SRC-TENCENT-HUNYUAN | 依用户暂停设置未访问，不以镜像绕过 | 受阻 | 暂停 |
| SRC-ZAI | 智谱 Research 首查，交叉 zai-org、发行说明与 [GLM-130B 时间线](https://github.com/zai-org/GLM-130B)；未定位同日模型事件 | 受阻 | 研究页未回溯至完整日表 |
| SRC-BYTEDANCE-SEED | Research、论文目录与项目页查模型与训练；[团队介绍](https://seed.bytedance.com/en/)仅给成立年份，未取得同期目录 | 受阻 | 无法仅据年份判断当日 |
| SRC-BAIDU-ERNIE | 博客及 [ERNIE](https://github.com/PaddlePaddle/ERNIE) 公开时间线核文心模型训练；历史提交区间 API 返回 403 | 受阻 | 无逐日变更索引 |
| SRC-XIAOMI-MIMO | 官网及 [MiMo 公开仓](https://github.com/XiaomiMiMo/MiMo) 始于 2025-04 | 不适用 | 限 MiMo 系列 |
| SRC-MINIMAX | 中英文博客、MiniMax-AI 与 Agent Tech Blog 当前可见条目按日期查语言、多模态、Agent；未能追至同期，存档无日表 | 受阻 | 历史索引缺失 |
| SRC-ARXIV | [发现与筛选](../_sources/daily-20230104/DISCOVERY.md)：三栏 1–493，十二类主题检索、标题补查与修订说明 | 已检查 | 无 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Memory Augmented Lookup Dictionary based Language Modeling for Automatic Speech Recognition](https://arxiv.org/pdf/2301.00066v1) | 2023-01-03 | 词典加深上下文也增加索引冲突，应按长尾和整体分开验收；2 + 1 + 2 = 5 | 标准完成 | 仅报告：识别重排依赖训练词频 |
| [On the Inconsistencies of Conditionals Learned by Masked Language Models](https://arxiv.org/pdf/2301.00068v1) | 2023-01-03 | 串行填充也需核验不同掩码给出的条件能否来自同一联合分布；2 + 2 + 3 = 7 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS [条件相容检验](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#masked-generation未知位置与已知位置) |
| [Bidirectional Cross-Modal Knowledge Exploration for Video Recognition with Pre-trained Vision-Language Models](https://arxiv.org/pdf/2301.00182v1) | 2023-01-03 | 用文本给帧加权、再读预测属性，检验额外分支的边际价值；2 + 1 + 2 = 5 | 标准完成 | 仅报告：属性对不同骨干的互补不稳定 |
| [Cap4Video: What Can Auxiliary Captions Do for Text-Video Retrieval?](https://arxiv.org/pdf/2301.00184v1) | 2023-01-03 | 离线生成的字幕能帮检索，但替换视觉证据和提供辅助分数效果不同；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部检索证据 |
| [Disjoint Masking with Joint Distillation for Efficient Masked Image Modeling](https://arxiv.org/pdf/2301.00230v1) | 2023-01-03 | 同图多视图错开重建位置，需要同时核算唯一图片数和预测覆盖；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部预训练预算对照 |
| [Rethinking with Retrieval: Faithful Large Language Model Inference](https://arxiv.org/pdf/2301.00303v1) | 2023-01-03 | 先采样多条推理，再检索各句证据并对答案加权，不必改模型参数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：检索支持度不是推理正确性 |
| [MIGPerf: A Comprehensive Benchmark for Deep Learning Training and Inference Workloads on Multi-Instance GPUs](https://arxiv.org/pdf/2301.00407v1) | 2023-01-03 | 按模型尺寸和尾延迟选择隔离粒度，还需验证运行时能否枚举实例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：硬件与驱动栈限定 |
| [Analysing Discrete Self Supervised Speech Representation for Spoken Language Modeling](https://arxiv.org/pdf/2301.00591v1) | 2023-01-03 | 评估语音码本时，压低说话者可辨性与保留音素差异不是同一目标；2 + 1 + 2 = 5 | 标准完成 | 仅报告：语音单位诊断未直测生成任务 |
| [Multimodal Sequential Generative Models for Semi-Supervised Language Instruction Following](https://arxiv.org/pdf/2301.00676v1) | 2023-01-03 | 共享瓶颈吸收轨迹与指令长度差异后，可利用未配对轨迹辅助训练；2 + 1 + 2 = 5 | 标准完成 | 仅报告：任务环境与配对分布受限 |
| [Muse: Text-To-Image Generation via Masked Generative Transformers](https://arxiv.org/pdf/2301.00704v1) | 2023-01-03 | 离散图像码并行预测后逐轮冻结高置信位置，降低串行轮数但改变依赖近似；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [掩码生成与提交](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#masked-generation未知位置与已知位置) |
| [Massive Language Models Can Be Accurately Pruned in One-Shot](https://arxiv.org/pdf/2301.00774v1) | 2023-01-03 | 跨输出行共享冻结顺序，让不同剪枝掩码也能复用局部重构计算；2 + 2 + 3 = 7 | 深入完成 | 整合：INFER-TENSORRT-LLM [共享冻结顺序](../../../../books/part-05-inference-system/49-tensorrt-llm.md#两种稀疏性必须共享地址合同却不必共享-kernel) |
| [ConvNeXt V2: Co-designing and Scaling ConvNets with Masked Autoencoders](https://arxiv.org/pdf/2301.00808v1) | 2023-01-03 | 掩码预训练和微调是否使用同一种通道归一化，决定替换能否保留收益；2 + 1 + 2 = 5 | 标准完成 | 仅报告：卷积通道上的阶段消融 |

## 4. 证据与知识整合

### [Memory Augmented Lookup Dictionary based Language Modeling for Automatic Speech Recognition](https://arxiv.org/pdf/2301.00066v1)

v1 §2 以最近若干词元的 ID 生成有限大小的地址，每个地址存多条向量，语言模型通过注意力读取，训练时按概率更新。§3–4 图 2 与表 1–3 对照外接 Transformer LM：中文语音搜索集扩大词典有利，但小词典时四元键反不及一元，作者选一万桶二元键；LibriSpeech 也单测尾词错误。冲突、词频更新与额外内存都是代价，不能推成可任意延长记忆或通用解码零开销。

### [On the Inconsistencies of Conditionals Learned by Masked Language Models](https://arxiv.org/pdf/2301.00068v1)

v1 §3 式 3–4：固定左右上下文，整段遮住后比较两个同首词的二元组，概率比应等于显露首词后两个尾词的概率比，前提是来自同一联合分布且分母为正。用 BART 在部分 C4 上构造替代项，表 1 的 19,399 对中，T5-base 与 T5-11B 的排序冲突率分别为 9.64% 与 6.54%，规模增大未消去冲突。§4 图 2、表 2 对 RoBERTa 用四个二元组的条件概率环检验，避免要求模型直接给整段概率。

自由度计数只说明不一致有可能，不是必然性证明；人工选择的短片段也不能估计任意语言或图像模型的总体错误率。Ch24 已讲同轮边际相乘的错误，这里是另一问题：先揭一个再重算也可能依赖揭示顺序。已接在三槽反例后，明确两项检验不能互相替代。

### [Bidirectional Cross-Modal Knowledge Exploration for Video Recognition with Pre-trained Vision-Language Models](https://arxiv.org/pdf/2301.00182v1)

v1 §2 图 2 用文本概念定位显著时刻，另把视频匹配成辅助文本属性参与识别。§3.3 表 5(i) 的 Kinetics-400 八帧实验，ViT-B/32 单视图加属性后 top-1 从 78.9 到 81.4；ViT-L/14 多视图则同为 87.1。属性提取和额外打分要付费，两组同时换了骨干和视图，不能孤立归因到模型规模，也不证明新类别的属性可靠。

### [Cap4Video: What Can Auxiliary Captions Do for Text-Video Retrieval?](https://arxiv.org/pdf/2301.00184v1)

v1 图 2、§3.3 表 5 把生成字幕分作增广、特征交互与末端评分。MSR-VTT 1K 验证集、ViT-B/32 细粒度匹配下，使用过特征交互后，仅视频分支的文搜视频 R@1 为 48.5，仅字幕 30.7，两者合分 49.3。末端小增量不同于整个方法的收益；字幕离线生成、存储和内容失真都要单独处理，未证明能替代视频或适用于任意索引。

### [Disjoint Masking with Joint Distillation for Efficient Masked Image Modeling](https://arxiv.org/pdf/2301.00230v1)

v1 图 4 与表 I–III：从未遮住的区域继续抽取下一视图的遮挡位置，另有双分支对可见及不可见位置蒸馏。仅看错开遮挡：ImageNet-1K ViT-Base MAE 的统一随机遮挡对照为 1600 轮，DM 为 800 轮，但二者有效轮数均为 1600，微调准确率同为 83.6%。必须区分按图和按视图计费；学习率也按有效批量调整。不能把少读图当成前后向计算同比减少，更不能把蒸馏收益全归于遮挡。

### [Rethinking with Retrieval: Faithful Large Language Model Inference](https://arxiv.org/pdf/2301.00303v1)

v1 §3 式 1 将同答案路径的支持分数相加。§4.2、表 1/3 在 StrategyQA 用 BM25 找段落，再以 MPNet 筛选并估计蕴含和矛盾；text-davinci-002 自洽与重排各以温度 0.7 抽 10 条，常识题成绩 73.36 对 77.73。逐句检索多付出检索和判别开销；证据缺失或多条路径共享同一推理错误时，加权也无法保证正确。表 3 第二列任务名与表 1 的分数对应含混，不用它论证跨任务一致增益。

### [MIGPerf: A Comprehensive Benchmark for Deep Learning Training and Inference Workloads on Multi-Instance GPUs](https://arxiv.org/pdf/2301.00407v1)

v1 §4.5 图 4–7，A30、PyTorch，四个 MIG 实例对四个 MPS 进程；小批量 ResNet 的均值接近，batch 8 的 BERT 系列比较中大模型更能看到 MIG 的 P99 优势。隔离也限制每个实例可用容量，不能跨模型按均值直接排序。§4.6 表 1–2 的 A30、470.82.01 驱动、CUDA 11.4、cuDNN 8.2 创建两个实例，受测框架仅能用第一个，逐容器绑定又引入重配成本。推理精度、具体序列长度与目标 SLO 为 Not Disclosed；不把该历史组合写成当前兼容性矩阵。

### [Analysing Discrete Self Supervised Speech Representation for Spoken Language Modeling](https://arxiv.org/pdf/2301.00591v1)

v1 §3–4 在 LibriSpeech 上比较直接聚类与再聚类中心。表 3 同为 50 个 CPC 单位，二次 K-means 把跨说话人 ABX 错误从 7.83 降至 6.77；层次聚类下说话者探测读数从 42.22 降至 19.26，跨人 ABX 反升到 11.46。再聚类增加离线代价。丢失说话者信号对发音识别和对保留音色的合成意义不同，不能把单一探测指标当作通用码本质量。

### [Multimodal Sequential Generative Models for Semi-Supervised Language Instruction Following](https://arxiv.org/pdf/2301.00676v1)

v1 §3.2–3.3 用瓶颈注意力、未配对轨迹重建及分布距离正则连接两种序列。表 2 BabyAI BossLocal 的完整组成功率 76.7%，去掉距离项为 69.2%，仅简化版本 42.0%，低于监督组 45.8%。表 3 R2R unseen 联用 speaker-follower 为 39.7%，基线 35.5% 是引自早作，不能按同步复跑归因。需要额外生成训练与分布约束，未验证真实环境闭环。

### [Muse: Text-To-Image Generation via Masked Generative Transformers](https://arxiv.org/pdf/2301.00704v1)

v1 §§2.5–2.8、图 5：在预训练文本表示下随机遮住 VQGAN 码，按余弦日程并行采样并冻结部分高置信位置。基础层 256 码用 24 步，高分辨率层在低分辨率码条件下生成 4096 码用 8 步。后者有额外条件，不是“码越多步越少”。单轮多点近似条件独立，早期错误会进入后续条件，额外的无条件引导和解码也要计费。

§3.2 表 3 的 Muse 与 Parti 在 TPUv4 内测，LDM 取自 A100，250 步耗时还是按 50 步线性外推。未披露的实际 batch、精度、并发与 SLO 为 Not Disclosed；不算跨硬件速度比。图像质量依赖引导强度与采样温度；人工比较还需区分候选筛选和单次生成。Ch24 三槽联合依赖反例及后续置信提交段已经区分并行边际、调度、内部冻结与外部提交，不再添加模型榜单。

### [Massive Language Models Can Be Accurately Pruned in One-Shot](https://arxiv.org/pdf/2301.00774v1)

v1 §3.1–3.4 图 2–4：保留权重的局部最小二乘问题依赖每行掩码。先求完整二阶矩的逆再取子块，一般不等于对子块求逆。按同一列序冻结，所有行可以共享逐步缩小的未处理集合；删列元素时借尚未冻结的列修正输出误差，代价是不能回头改已有决定。非结构化版本每 128 列更新选择，2:4 则每行按四个一组选。算法 1 展示分块和延迟更新，不能用印刷伪码代替实现核验。

§4 用 C4 随机 128 段、每段 2048 tokens 校准。表 1 原始 WikiText2 上，OPT-175B 稠密、非结构化 50%、2:4 的困惑度为 8.34、8.21、8.73，表 2 五项零样本任务均值却为 70.29、69.27、68.18。小幅困惑度改善不说明任务无损；同表 OPT-125M 由 27.66 到 36.89，不能外推给小模型。离线重构、格式元数据和稀疏内核成本另验，未据此声称服务净加速。Ch49 的 Wanda 对照已经谈到不重构，现已在该对照前补入共享冻结和补偿限制。

### [ConvNeXt V2: Co-designing and Scaling ConvNets with Masked Autoencoders](https://arxiv.org/pdf/2301.00808v1)

v1 §3–4 用稀疏卷积处理可见区域，再用全局响应归一化促进通道间竞争。表 2(f) 在 ImageNet-1K、ConvNeXt-Base 上，两阶段都使用为 84.6，不使用为 83.7，仅微调引入为 80.6，微调移除为 78.8。中途切换还会改变特征分布，因此不能只归因于减少通道冗余；若已持有旧权重，不能假设仅微调插入就收获同一效果。

## 5. 缺口与下一步

本窗无普通待办。

终态保留项：§2 中 Anthropic、Google、Meta、Moonshot、智谱、Seed、文心、MiniMax 的入口只支持所列可见范围。当前目录、同期存档或官方变更接口未能还原完整当日发布，无法据此排除遗漏；若取得任一对应日期的官方目录、公告或带日期的原稿，只定点重开该源和关联判断。腾讯混元仅待用户解除暂停后再查当日研究列表。上述限制不用于正面证据、Books 或无遗漏断言。

窗外线索：#116、261 的早期正文见发现记录；只在各自首次公开窗口核验，不在本窗重审。

## 6. 复核

复核者：主协调者（独立于作者）

结论：通过

按三栏与机构实际范围复核 12 个家族的日期、证据、处置和两处写后上下文；核对掩码概率比与稀疏逆矩阵原件、Muse 的设备差异及 Ch24 置信提交，区分顺序采样与相容性、补偿与可执行稀疏。抽查 116、261 早稿与视觉分支，未逐条复读无关目录或复现实验。 V3 单份校验通过。
