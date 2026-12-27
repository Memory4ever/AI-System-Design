# Daily Research — 2023-03-25

**规范：** V3
**窗口：** 2023-03-24 ～ 2023-03-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:59:00+08:00

## 1. 结论

同期 arXiv 三段原榜和精确登记补检已恢复；552 条原榜、725 个 DOI 不等候选数。29 个家族通过独立复核（23 项 arXiv v1 公告、5 项重要修订、1 项第一方接口披露）。主要差额是分开全局与局部评估、独立结算校准/检索额外费用及新旧采样条件，不能从受限指标推普遍可靠。#131 使用确版 PDF 解决题录冲突；OpenAI 公告日不等博客、产品或代码首公开；VLMaps 的旧论文和公开仓已去重。没有本日 Books 写入；外部限制隔离见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [同窗 Research](https://web.archive.org/web/20230323191112id_/https://openai.com/research)实际回放；[社区原始公告](https://community.openai.com/t/chatgpt-plugins-are-here/115731.json)已核北京 03-24；RSS 1492 项仅当窗一个 outage 复盘日标 | 受阻 | 产品/博客/插件代码首公开不由公告推定；复盘实物近邻在次日 |
| SRC-ANTHROPIC | [Research 尾斜线近邻](https://web.archive.org/web/20230323012139id_/https://www.anthropic.com/research) UTC 03-23 01:21:39 窗外；精确 URL 定位超时 | 受阻 | 缺同期带日期题录 |
| SRC-GOOGLE-AI | [旧 Blog Atom](https://blog.research.google/feeds/posts/default?published-min=2023-03-23T16%3A00%3A00Z&published-max=2023-03-24T16%3A00%3A00Z&max-results=50)实返 VLMaps 一项；论文和仓核为早于本窗；Pubs/旧 DeepMind 的可定位近邻窗外 | 受阻 | 另称交互模拟无可定日的独立工件；博客不代同期 Pubs/DeepMind |
| SRC-META-AI | [FAIR 同窗实际回放](https://web.archive.org/web/20230323223647id_/https://ai.facebook.com/research/)读可见章节，无日级索引；[Newsroom API](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-23T16:00:00&before=2023-03-24T15:59:59&per_page=100&_fields=link,date_gmt,title)当窗空 | 受阻 | 新闻和无时间戳研究卡不代日期题录 |
| SRC-QWEN | [具名首发](https://home.alibabagroup.com/en-US/document-1582482069362049024) 04-11 | 不适用 | 仅通义千问路线 |
| SRC-DEEPSEEK | [历史域名近邻](https://web.archive.org/web/20230201222427id_/http://deepseek.com/)定位到 UTC 02-01 | 受阻 | 不用域名或现仓日期替同期 Research |
| SRC-MOONSHOT | [发行人原始披露](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)为 2023 年 4 月成立 | 不适用 | 仅 Kimi/Moonshot |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅用户解除后重开 |
| SRC-ZAI | [历史 ChatGLM-6B](https://api.github.com/repos/THUDM/ChatGLM-6B/commits?since=2023-03-23T16:00:00Z&until=2023-03-24T15:59:59Z&per_page=100)有限额，Research 近邻在 2026 | 受阻 | 缺同期明确日期的原始目录或具名发布 |
| SRC-BYTEDANCE-SEED | [2023 年回填](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)以 `x-tt-locale` US/CN × 类 1–4 实返 11/0/0/0 与 0/0/0/0；均终页，按北京窗无条 | 已检查 | 现可见地区回填，不代历史全集 |
| SRC-BAIDU-ERNIE | [PaddlePaddle/ERNIE 历史端点](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-03-23T16:00:00Z&until=2023-03-24T15:59:59Z&per_page=100)有限额，旧 Blog 最近在 2025 | 受阻 | 不把限额写成零 |
| SRC-XIAOMI-MIMO | [具名官仓](https://github.com/XiaomiMiMo/MiMo)在 2025 | 不适用 | 仅 MiMo 路线 |
| SRC-MINIMAX | [中文](https://www.minimaxi.com/blog)、[英文](https://www.minimax.io/blog)近邻都在 2026 | 受阻 | 需同期带日期的具体原件 |
| SRC-ARXIV | [当时公告原件](https://web.archive.org/web/20230324011116id_/https://arxiv.org/list/cs/new)实际头 Fri 24 Mar；New 1–321/Cross 322–359/Replace 360–552，[发现记录](../_sources/daily-20230325/DISCOVERY.md)与[独立校准](../_sources/daily-20230325/ADMISSION_COORDINATOR.md)有边界 | 已检查 | 不按宽列表深审，#131 用确版 PDF 解决题摘冲突 |
| 补检：[DataCite](https://api.datacite.org/dois) | 完整 UTC 窗三页 300/300/125，725 个唯一 arxiv.content DOI | 已检查 | 仅 v1 日期和查漏，不代 Replace |

## 3. 候选与判断

首发、机构发布与重要修订的[独立校准](../_sources/daily-20230325/ADMISSION_COORDINATOR.md)已取得，范围外及无实质修订的分层记录见[当前发现](../_sources/daily-20230325/DISCOVERY.md)。以下为本日已完成作者证据审阅的家族。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [TRON](https://arxiv.org/abs/2303.12914v1) | 2023-03-24 | 将乘加放到非相干硅光阵列、其余算子及转换留给数字电路；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限架构模型，无实物端到端测试与可比服务证据 |
| [Dense-Localizing Audio-Visual Events in Untrimmed Videos](https://arxiv.org/abs/2303.12930v1) | 2023-03-24 | 在长段多事件人口独立测跨模态边界、共现和时间尺度；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 帧级目标](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#配对范围帧级目标与监督接入空间) |
| [Benchmarking the Reliability of Post-training Quantization](https://arxiv.org/abs/2303.13003v1) | 2023-03-24 | 将 PTQ 的平均精度、校准人口和最弱分组拆开验收；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 量化验收](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化验收不能只看平均分逐例一致性与分布漂移) |
| [MELTR](https://arxiv.org/abs/2303.13009v1) | 2023-03-24 | 让元目标选择非线性辅助损失组合，而非手调固定加权；2 + 1 + 2 = 5 | 标准完成 | 仅报告：近似二阶依赖、额外训练和局部视频任务不足以取代固定损失 |
| [Retrieval-Augmented Classification with Decoupled Representation](https://arxiv.org/pdf/2303.13065v1) | 2023-03-24 | 共享主干上分开 softmax 判别与 kNN 读出，再在标签分布上插值；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 真实消费者](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#全局匹配预测目标与真实消费者) |
| [CORA](https://arxiv.org/abs/2303.13076v1) | 2023-03-24 | 让局部分类和开放类别目标框分别适配冻结 CLIP；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 局部消费者](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#全局读出与局部消费者可能错配) |
| [MagicFusion](https://arxiv.org/abs/2303.13126v1) | 2023-03-24 | 以局部条件显著性在同一步选两个独立去噪者的输出；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 局部编辑](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#局部编辑先确定对应再确定允许更新的状态) |
| [Calibrated Out-of-Distribution Detection with a Generic Representation](https://arxiv.org/abs/2303.13148v1) | 2023-03-24 | 区分语义变化与域迁移，用同一冻结 CLIP 的不同读口校准 OOD；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 校准与阈值](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) |
| [Fairness-guided Few-shot Prompting for Large Language Models](https://arxiv.org/abs/2303.13217v1) | 2023-03-24 | 用提示所诱导的标签分布代理来选择 ICL 示例/排列；2 + 1 + 2 = 5 | 标准完成 | 仅报告：标签偏置代理与真实群体公平、语义正确性分开 |
| [Explore the Power of Synthetic Data on Few-shot Object Detection](https://arxiv.org/abs/2303.13221v1) | 2023-03-24 | 合成新类数据的覆盖度和独立 CLIP 误报筛查分开改；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定类/选择集上的阈值实验不替真实误报和迁移验收 |
| [CrOC: Cross-View Online Clustering for Dense Visual Representation](https://arxiv.org/abs/2303.13245v1) | 2023-03-24 | 对两裁剪视图联合聚类后才产区域伪标签，降低错配监督；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 局部消费者](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#全局读出与局部消费者可能错配) |
| [Visual-Language Prompt Tuning with Knowledge-guided Context Optimization](https://arxiv.org/abs/2303.13283v1) | 2023-03-24 | 用冻结手写文本编码锚限制 prompt 对源类过拟合；2 + 1 + 2 = 5 | 标准完成 | 仅报告：与冻结编码器和手写模板绑定，seen/new 不是单调同升 |
| [Revealing Weaknesses of Vietnamese Language Models Through Unanswerable Questions in Machine Reading Comprehension](https://arxiv.org/abs/2303.13355v1) | 2023-03-24 | 按拒答错误类型和可答召回拆总分，暴露数据伪迹及标签噪声；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 校准与阈值](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) |
| [Towards the Scalable Evaluation of Cooperativeness in Language Models](https://arxiv.org/abs/2303.13360v1) | 2023-03-24 | 候选故事须先通过行为与支付等价验证才可评分；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 完整评价对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [Text2Video-Zero: Text-to-Image Diffusion Models are Zero-Shot Video Generators](https://arxiv.org/abs/2303.13439v1) | 2023-03-24 | 固定图像去噪器，以初始运动偏置和首帧特征共享跨帧条件；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 长时读口](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#长视频历史选择需要有限预算与遗漏检查) |
| [ReVersion: Diffusion-Based Relation Inversion from Images](https://arxiv.org/abs/2303.13495v1) | 2023-03-24 | 训练关系 token 时将参考的对象外观与关系分开验收；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 参考条件](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从参考抽出风格或布局仍要检查内容串扰) |
| [The effectiveness of MAE pre-pretraining for billion-scale pretraining](https://arxiv.org/abs/2303.13496v1) | 2023-03-24 | 给十亿级弱监督模型增加掩码图像自监督初始化，分账阶段成本和迁移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：阶段比较绑定 IG/IN 配方与预算，不普遍替换既有初始化 |
| [A Large-scale Study of Spatiotemporal Representation Learning with a New Benchmark on Action Recognition](https://arxiv.org/abs/2303.13505v1) | 2023-03-24 | 同一评测组合并列架构、预训练与适配读口对模型排序的影响；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 完整评价对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [The Quantization Model of Neural Scaling](https://arxiv.org/abs/2303.13506v1) | 2023-03-24 | 由离散子问题的长尾频率推导局部跃变与平滑整体 loss 可共存；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`WORLDVIEW-SCALING-LAW` [Ch7 平均曲线与能力](../../../../books/part-01-worldview/07-scaling-law.md#loss-曲线不能直接推出具体能力) |
| [MV-JAR](https://arxiv.org/abs/2303.13510v1) | 2023-03-24 | 用整序列子集拆开数据占比与场景重复，再验体素自监督在低资源条件的效用；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 小集覆盖](../../../../books/part-04-training-system/27-data.md#覆盖也约束压缩后的小数据集) |
| [Persistent Nature: A Generative Model of Unbounded 3D Worlds](https://arxiv.org/abs/2303.13515v1) | 2023-03-24 | 把可扩展地图保持为共享场景状态，视角切换只读状态再渲染；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 视频与可执行环境](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#可控视频世界与可执行环境模型必须保持边界) |
| [Ablating Concepts in Text-to-Image Diffusion Models](https://arxiv.org/abs/2303.13516v1) | 2023-03-24 | 在去噪训练中让目标输出靠近锚概念，不以词屏蔽代替行为对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限提示对与代理读数不证明训练数据已删除或无法重新引出 |
| [Learning and Verification of Task Structure in Instructional Videos](https://arxiv.org/abs/2303.13519v1) | 2023-03-24 | 整任务上下文消费被遮蔽的弱标签步骤，区分识别、遗漏和预测；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 监督接入](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#配对范围帧级目标与监督接入空间) |
| [ChatGPT plugins 官方开发者公告](https://community.openai.com/t/chatgpt-plugins-are-here/115731.json) | 2023-03-24 | 插件列举/选择、可见操作和实际权限不是同一合同，公开的是作用域有限的接口；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78 Tool Contract](../../../../books/part-07-agent/78-tool-calling.md#tool-contract) |
| [BBDM v2](https://arxiv.org/abs/2205.07680v2) | 2023-03-24 | 重要修订，不重复评分；新增桥模型的空间压缩、采样步数和方差实验 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 采样与支持](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#反向核训练权重与采样支持的局部改写) |
| [gDDIM v2](https://arxiv.org/abs/2206.05564v2) | 2023-03-24 | 重要修订，不重复评分；补充完整 score 的接口条件和 Predictor–Corrector 成本 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 采样时钟](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#频带噪声时钟与执行网格分别改变什么) |
| [Masked Visual Modeling v3](https://arxiv.org/abs/2209.01540v3) | 2023-03-24 | 重要修订，不重复评分；追加同一视频教师的 5→16 帧目标用量对照 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 监督接入](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#配对范围帧级目标与监督接入空间) |
| [Versatile Diffusion v3](https://arxiv.org/abs/2211.08332v3) | 2023-03-24 | 重要修订，不重复评分；图条件 CFG 的空图编码与全零向量不等价 | 深入完成 | 仅报告：原版新增定性对照给配置回归线索，未证哪种 null 具有统计优势 |
| [Wavelet Diffusion v2](https://arxiv.org/abs/2211.16152v2) | 2023-03-24 | 重要修订，不重复评分；补 1024×1024 配置及计算迁移前提 | 深入完成 | 仅报告：更高分辨率可行性不隔离小波、patch 与 attention 的独立贡献 |

## 4. 证据与知识整合

原始日期和版本依据见[当日发现](../_sources/daily-20230325/DISCOVERY.md)。§4 是作者判断；[独立准入及版本差额校准](../_sources/daily-20230325/ADMISSION_COORDINATOR.md)不替代完整证据和 Books 终审。

### [TRON](https://arxiv.org/abs/2303.12914v1)

[#49 v1 §3–4，表 2–3、图 7–9](https://arxiv.org/pdf/2303.12914v1#page=5)：分组微环阵列在光域做乘加，数字端承担读出、转换和不便光算部分，不能跳过调制、采样与数据路径。表 3 把 DAC/探测、热/电光调谐作为参数带入模型；四种 Transformer 的评估配方以 8-bit 为目标。图 8 的相对 FPGA_Acc2 352× GOPS 是三个模型的架构估算平均，不是交付 GPU 服务的墙钟或真实样机；不同对照、量化和内存开销不能混账。仅报告分责和模拟边界，实际 SLO、并发及一致硬件实测未披露。

### [Dense-Localizing Audio-Visual Events in Untrimmed Videos](https://arxiv.org/abs/2303.12930v1)

[#56 v1 §3–5、表 1–3](https://arxiv.org/pdf/2303.12930v1#page=7)：10,790 个未裁视频、100 类、平均 42.1 秒，分别记录多事件及起止，按 tIoU 评定位而不是片段类别准确率。相同 UnAV-100 test 双模态 ActionFormer 到作者方法平均 mAP 42.2→47.8；仅音频高阈 0.9 切片却 15.6→12.5。多尺度编码和跨模态融合都增加特征费用，这不是对同质量流式预算的比较。Ch23 已按时间边界、可见输入和真正消费者分层验收；本次只读协议/表，不取声画媒体。

### [Benchmarking the Reliability of Post-training Quantization](https://arxiv.org/abs/2303.13003v1)

[#95 v1 §3–4、图 1、表 1–3](https://arxiv.org/pdf/2303.13003v1#page=6)：同一低位模型的平均可稳定而较弱分类群体、困难样本和校准 seed 有偏差。CIFAR-10 ResNet20 W4A4 校准样本 1→1024，50 次均值均 88.0%，标准差 .53→.17，Class 0 的 92.6→92.0 反而下降。ImageNet/MobileNetV2 另报，不能将视觉实验直接署名为 LLM 校准、人群公平或硬件速度。应留模型、校准人口、类/难度和按 seed 变化；Ch49 的逐例与分布漂移验收已覆盖这个机制。

### [MELTR](https://arxiv.org/abs/2303.13009v1)

[#99 v1 §3–4、式 8–11、表 1](https://arxiv.org/pdf/2303.13009v1#page=6)：内层训练 backbone 用多个损失的可学习变换，外层以主任务目标更新损失组合；隐式梯度近似用单位阵代 Hessian，避免求逆但仍有混合梯度和额外训练。YouCook2 同 UniVL-Align 的 R@1 28.9，MELTR 无正则 33.4，完整 33.7，不能把全差额归给正则；固定权重、搜索次数与不同主任务上的适用仍须独立控制。仅记录这一配方与 meta 开销，不作普遍替换建议。

### [Retrieval-Augmented Classification with Decoupled Representation](https://arxiv.org/pdf/2303.13065v1)

[#131 v1 §2.2、表 1](https://arxiv.org/pdf/2303.13065v1#page=3)：只有共享 PLM，后接 MLP 让分类 CE 和 triplet 所消费的表示分开；不是两个独立编码器。预测按验证权重混合分类器和邻居标签的分布，另列不混合的 kNN。CoLA 基线 67.49、解耦与 triplet 但不检索 69.06，验证插值 70.49；同一配置 SST-2 不插值 96.56，纯 kNN 96.44，最优权重不提升。表不能分离两个目标、所有种子及稳定性的因果，且存储、查找、重嵌入与权重选择不为零。Ch23 已把监督目的、表示读口和末端消费者分开；错配摘要不用作证据，确版 PDF 的题名、作者与同期榜相符。

### [CORA](https://arxiv.org/abs/2303.13076v1)

[#137 v1 §3、表 1–3](https://arxiv.org/pdf/2303.13076v1#page=7)：区域 prompt 适配裁区分类分布，anchor 预匹配让定位头有条件面向新概念，不把分类器变好当定位已好。相同 CLIP RN50x4，COCO OVD CORA 的 novel/base AP50 41.7/44.5，RegionCLIP 39.3/61.6；后者另用了 CC3M，所以方向性对照并非只改一个变量。CORA+ 另用 COCO Captions，不能合并。提示/区域样本和预匹配成本要核，Ch23 已有全局教师和局部读者分开验收、不能用总体分代局部覆盖的规则。

### [MagicFusion](https://arxiv.org/abs/2303.13126v1)

[#159 v1 §3.1–3.2、式 5–6 及定性消融](https://arxiv.org/pdf/2303.13126v1#page=5)：两个冻结生成器分别产生 CFG 噪声和用于定位的显著性，逐位置二值 mask 选择输出，不混模型权重。原文展示有限构图与局部融合，不提供能隔离显著性、固定 mask 和计算预算的总体评价；错位会把不合适的去噪分支选进来，两个模型和各自条件/无条件求值仍计费。Ch24 已区分参考对齐、写入支持和局部/全局输出验收；本日只取普通方法与证据边界，不取图像素材。

### [Calibrated Out-of-Distribution Detection with a Generic Representation](https://arxiv.org/abs/2303.13148v1)

[#168 v1 §3–4、表 1–3](https://arxiv.org/pdf/2303.13148v1#page=7)：冻结通用表示同时提供类判别和到训练域的相似/距离读口，分报纯语义与混合域移。在语义和域共同变化的 OOD 测试中，CLIP 线性读口 FPR95 8.73、近均值读口 8.62、GROOD 3.23；但纯语义平均 OSCR 线性 91.10、高于 GROOD 89.89。未匹配不同预训练数据和架构，不把 CLIP 知识、融合阈值和独立生产风险混成单因。Ch66 已区分校准、目标人口和阈值工作点；模型/近邻读出及重校准都新增成本。

### [Fairness-guided Few-shot Prompting for Large Language Models](https://arxiv.org/abs/2303.13217v1)

[#194 v1 §方法、表 2–3](https://arxiv.org/pdf/2303.13217v1#page=8)：针对标签预测分布的探针先给示例顺序/组合打分，再选提示，和事后重标输出概率不同。BLOOM-176B 的 TREC random 47.9±14.6、greedy 66.8±2.5，但 SST-2 diversity 95.0±.9、greedy 91.2±4.0，准确度并不单调一致。候选搜索、探针与多个种子都计预算，类输出偏置不是社会群体公平或真实意图，故仅报告已测任务上的提示选择边界。

### [Explore the Power of Synthetic Data on Few-shot Object Detection](https://arxiv.org/abs/2303.13221v1)

[#196 v1 §4.4、表 5–7](https://arxiv.org/pdf/2303.13221v1#page=8)：每新类生成 200 张后选 20，单独处理背景放置、样本质量/多样性和预测端 CLIP 筛查。DeFRCN 的 VOC 新类 1-shot 同配方无 CLIP 过滤 63.5，阈 .1 为 67.5，阈 .5 回落到 65.2。阈值是对照上的选择，不是独立 ground truth；筛掉候选时真阳也可能丢，不能只看 novel AP 批准跨域低误报。生成、人工/CLIP 选择、训练和推断复核均费；仅报告这套有限阈值边界。

### [CrOC: Cross-View Online Clustering for Dense Visual Representation](https://arxiv.org/abs/2303.13245v1)

[#205 v1 §3、表 1/4](https://arxiv.org/pdf/2303.13245v1#page=8)：共同聚类两视图 token 后给各局部产生伪标签，避免把一个视角看不到的对象硬对给另一局部。位置权重 2→4 时，PVOC12 无监督 mIoU 6.9→16.4、线性 56.7→55.0；只靠位置（∞）无监督又退到 2.3。COCO+ 和 ImageNet 增加训练数据，不可算作同算法因果消融，双视图处理和在线聚类也占预算。Ch23 已有对区域真实消费者的验证，因此不以对齐伪标签等同真实对象身份。

### [Visual-Language Prompt Tuning with Knowledge-guided Context Optimization](https://arxiv.org/abs/2303.13283v1)

[#222 v1 §3–4、表 3](https://arxiv.org/pdf/2303.13283v1#page=6)：正常可训练 prompt 有针对源类的迁移压力，KgCoOp 另罚与冻结 CLIP 手写 prompt 的文字表示距离。固定 ViT-B/16、16-shot、上下文长 4，11 集均值 CoOp base/new 82.63/67.99，KgCoOp 80.73/73.60；ImageNet new 69.96 仍略低于 CoCoOp 70.43。受具体模板和预训练底座约束，正则与校准回归不是免费，不能用 harmonic mean 隐去 base 下降。仅报告这份可见取舍。

### [Revealing Weaknesses of Vietnamese Language Models Through Unanswerable Questions in Machine Reading Comprehension](https://arxiv.org/abs/2303.13355v1)

[#245 v1 §3–4、表 1–2](https://arxiv.org/pdf/2303.13355v1#page=4)：对 UIT-ViQuAD 2.0 先区分可答召回和不可答召回，再按构造和数据噪声归类难题。开发集 XLM-RoBERTa 比 PhoBERT 有较高 F1 78.15 对 75.87、不可答召回 75.86 对 73.37，可答召回却 88.81 对 89.21；表 2 的 1,168 是不可答母集大小，不是独立人工重标的普遍发生率。样本/阈值和语言域会改读数，标注及复查都计费；Ch66 已要求按人群及阈值报两侧，不能由一个 F1 认证拒答能力。

### [Towards the Scalable Evaluation of Cooperativeness in Language Models](https://arxiv.org/abs/2303.13360v1)

[#247 v1 §3–4、表 4、图 3](https://arxiv.org/pdf/2303.13360v1#page=7)：语言叙事先要验证参与者可选行为和收益结构，核准后才有合作倾向量尺。合成方案三组各出 400 个，Table 4 可用率 .29/.74/.34；人工条件 .86/.95/.58 并非等流程，人稿接受前多一轮人工修改，不能拿差额作人机公平排名。不同场景还牵涉验证成本、拒绝与修订选择偏差。Ch66 已把环境描述、任务语义和评分对象作为独立身份；这里只支持普通行为研究的基准验证，不推现实行动决策或合作保证。

### [Text2Video-Zero: Text-to-Image Diffusion Models are Zero-Shot Video Generators](https://arxiv.org/abs/2303.13439v1)

[#279 v1 §3、§4.3.1–2](https://arxiv.org/pdf/2303.13439v1#page=8)：用从第一帧派生的运动对部分初始 latent 编排跨帧偏置，去噪的跨帧 attention 从首帧读取共享外观。25 段同提示短视频的文本对齐 CLIP 31.19 对 CogVideo 29.63，不直接测运动幅度、遮挡和身份漂移；模型训练和每次生成预算也不同。在每帧去噪之外仍要支付共享参考与 latent 处理，免视频再训练不等低墙钟或长期一致。Ch24 的历史选择已要求验证首个参考何时过期及遗漏，保留分镜和多参考作为对照；本日不取媒体。

### [ReVersion: Diffusion-Based Relation Inversion from Images](https://arxiv.org/abs/2303.13495v1)

[#304 v1 §3、表 1–2](https://arxiv.org/pdf/2303.13495v1#page=7)：关系 token 由参考图学习，辅以关系方向约束与噪声阶段的重采样，测试换实体后是否仍按同关系生成。三路人评的表 1 中方法获关系/实体偏好票 83.20%/74.46%，普通文本反演为 8.94%/10.05%；表 2 是另一组消融，不能把各表百分比解释成绝对准确或同分母。参考选择、反演步骤和主观评判均需计费，不证明对象外观完全去耦。Ch24 已要求参考提取后的内容串扰分项验收；不取受保护实例素材。

### [The effectiveness of MAE pre-pretraining for billion-scale pretraining](https://arxiv.org/abs/2303.13496v1)

[#305 v1 §3、表 2–3、图 6](https://arxiv.org/pdf/2303.13496v1#page=5)：先用 MAE 学图像初始化，再用弱标签 WSP；新增阶段应和弱监督阶段收敛、下游性能分别计账。ViT-H 518 输入的 IN1k 89.3 对 SWAG 88.6，但预训练图像数 3B/3.6B 不同；ViT-L IG-3B 在表 3 K400 86.0、SSv2 74.4，对视频 MAE 85.2/74.0 又是不同训练人口。IN21k 的图 6 给阶段对照，而完整预训练与部署账不是单个精度值。仅报告可复用初始化的适用条件，不添一条普适初始化配方。

### [A Large-scale Study of Spatiotemporal Representation Learning with a New Benchmark on Action Recognition](https://arxiv.org/abs/2303.13505v1)

[#310 v1 §3–4、表 2](https://arxiv.org/pdf/2303.13505v1#page=4)：用同任务组合核验预训练后监督/自监督、下游适配以及分布转移，不以单个 Kinetics 分数决定选型。表 2 K400 的监督单视角中 TSM 76.4、I3D 74.2；自监督的 kNN 读出为 43.2、51.3，提示排序可逆，但监督和读出同时改变，不是干净的同训练因果对照。迁移人口和标注/适配费用另计，不读取目标媒体或业务风险样本。Ch66 已要求把训练方式、读头和人口同评价一起绑定。

### [The Quantization Model of Neural Scaling](https://arxiv.org/abs/2303.13506v1)

[#311 v1 §2 式 1–2、§3](https://arxiv.org/pdf/2303.13506v1#page=4)：假定子问题出现概率随序号按 `k^(-1-α)` 衰减，学到每项在可用样本上平均损失均由同一 `b→a`，其余尾和于是随已学数 `n` 近似 `n^-α`；每项离散改进与合计平滑并不矛盾。把 `n` 映成参数/数据预算需要额外的等容量和采样假设，玩具任务才知道子问题分解；真实文本频率、共享能力和学习顺序未被这项证明唯一确定。Ch7 已把平滑平均和局部能力分开；这里不是低位权重量化、规模阈值预测或某训练曲线的唯一原因。

### [MV-JAR](https://arxiv.org/abs/2303.13510v1)

[#314 v1 §3–5、图 3、表 1](https://arxiv.org/pdf/2303.13510v1#page=6)：整段选择避免逐序列均匀减帧仍重复覆盖各场景，在此设计上独立比较体素位置拼图与特征重构的预训练。Waymo 的 5% 微调集上同 SST Random/ProposalContrast/MV-JAR 的 L2 mAPH 40.34/42.58/46.68；percent 约束的是微调集，预训练仍取训练分割且有新增费，不能称只看全部 5% 数据。序列多样性是实验控制不是物理场景完备证书；Ch27 已把小集的覆盖与训练效用分开验收。

### [Persistent Nature: A Generative Model of Unbounded 3D Worlds](https://arxiv.org/abs/2303.13515v1)

[#318 v1 §3–4、表 1](https://arxiv.org/pdf/2303.13515v1#page=6)：生成地表特征网格和独立 skydome，特征可外延；不同相机姿态对共享场读出 3D 辐射并渲染，而非靠上帧接力。比较 128px 路径，100 步前进 FID 26.09 对 28.15，循环 L1 0 对 3.94，单步 L1 却 2.12 对 1.84；回到同一确定性状态不能证明中途几何真值。扩网与每视角渲染均费，受限景观生成不提供真实动力学；Ch25 已把可回访的相机状态与可执行物理环境分责。

### [Ablating Concepts in Text-to-Image Diffusion Models](https://arxiv.org/abs/2303.13516v1)

[#319 v1 §3、§4.2–4.3 表 1](https://arxiv.org/pdf/2303.13516v1#page=8)：冻结参考行为给出锚分布，目标条件的去噪输出朝锚对齐；另一设置用成对数据监督，不能把两者宣传成训练数据删除。给定目标提示各取 200 张，在其样例聚合的相似度阈值 ≥.5 上由 60.1% 到 .3%；不提供无限提示、邻概念保持或原始数据删除的证明。作者还对邻近条件作单独检查，修改多个目标需更多更新，不能由较低 CLIP/similarity 透明认证概念不存在。只留治理边界及聚合证据，不取样、不复述具体受保护实例。

### [Learning and Verification of Task Structure in Instructional Videos](https://arxiv.org/abs/2303.13519v1)

[#321 v1 §3–4、表 1](https://arxiv.org/pdf/2303.13519v1#page=7)：弱监督步骤通过语音与 WikiHow 文本找匹配，时序任务网络预测遮蔽步骤；分类、遗漏检测和未来预测需要不同的下游标签。相同 HowTo100M 预训练来源，Distant supervision 的 VideoTF(SC) 56.5、相同读法只用 ASR 邻近无监督 47.0；VideoTF(DM) 是不同目标 54.8，不解释成同标签一项变化。ASR/脚本对齐、额外上下文与头训练有成本；预测出缺步骤不表示实际执行成功。Ch23 已把帧级目标、配对范围和真正下游标签分开验证。

### [ChatGPT plugins 官方开发者公告](https://community.openai.com/t/chatgpt-plugins-are-here/115731.json)

官方社区首帖 `2023-03-23T17:26:51.103Z`，北京 03-24；[官方同版说明](https://openai.com/index/chatgpt-plugins/)只用于解释界面，不反推博客时刻。初期是受限 alpha，开发者可描述工具用途及接口，用户选择启用后模型才在对话上下文决定何时考虑使用。发现能力与真实网络可用性、授权和返回可靠性必须分开；披露没有可比的生产成功率、尾延迟或普遍 rollout 证据。本日只取普通工具合约，Ch78 已把声明、可见工具、准入与执行结果分责；不把插件能力当自主执行成功或安全保证。

### [BBDM v2](https://arxiv.org/abs/2205.07680v2)

[#404 v2 §4.4、表 3–4](https://arxiv.org/pdf/2205.07680v2#page=8)：旧版已有 Brownian bridge 与 VQ latent；本次新增的压缩、方差/步数需分看。CelebAMask-HQ 的 f4→f16，FID 21.350→22.061、LPIPS .370→.391，不能说无损；不同方差是在同一模型族配置中观察的另一旋钮，200/1000 步 FID 21.350/21.348 并不证明同资源、墙钟或其他切片相等。Ch24 已区分反向核、数据空间/编码与采样资源；此处不写新桥机制。

### [gDDIM v2](https://arxiv.org/abs/2206.05564v2)

[#410 v2 Appendix C.4、表 8](https://arxiv.org/pdf/2206.05564v2#page=26)：补上离线与在线求解接口，离线系数/等价改写不能从只有一部分 score 的模型擅自移植；不是 gDDIM 算法首发。相同步数 `N` 下 Predictor 有 `N` 次 score 求值，PC 有 `2N-1` 次；表中 `q=2,N=20` 的 FID 3.90→3.01，`q=3,N=20` 却 332.70→337.20。所列不是等 NFE、更非真实尾延迟；需记完整 score、CLD 设置、离线准备与在线求解。Ch24 已分开采样器时钟、执行网格和模型需提供的预测量。

### [Masked Visual Modeling v3](https://arxiv.org/abs/2209.01540v3)

[#424 v3 表 15](https://arxiv.org/pdf/2209.01540v3#page=10)较 v2 新增同 VidSwin-L 下 5→16 输入帧：WebVid、5 epoch、15% 随机 mask，TGIF-Frame 68.0→68.4，DiDeMo AveR 55.4→55.8，R@10 73.0→72.4。SIF 另有 68.8/57.6；旧稿早已有 SIF+TVF，不能计作 v3。更多教师输入帧要付计算，不等更多可用监督或更好平均任务表现；Ch23 已要求按实际监督位置、粒度和下游目标验证。

### [Versatile Diffusion v3](https://arxiv.org/abs/2211.08332v3)

[#461 v3 Appendix B.1–B.2](https://arxiv.org/pdf/2211.08332v3#page=20)相对 v2 新增图变体 CFG 的 null 对照：将全零图像经过 CLIP 与直接置零 embedding 不同，编码偏置/归一化会改变参考点；作者图 17 的若干实例偏向不同目标，没有统计配对量化结论。另有结构 hint 接口，不能由少量图证明语义与结构严格解耦。这里要求历史实现固定具体 null、校准 guidance 及双路前向费用，不用此定性材料选通用默认；仅报告，不取媒体或图示素材。

### [Wavelet Diffusion v2](https://arxiv.org/abs/2211.16152v2)

[#472 v2 §4.1、Appendix D](https://arxiv.org/pdf/2211.16152v2#page=7)新增 CelebA-HQ **1024×1024** FID 5.98 及作者报告 **25 张合计 0.59 秒**，旧 v1 的 512 表已出现 0.59，数值本身非新增。1024 同时去 attention、用 patch size 2；小波先搬空间尺寸进通道，只有实际计算图的低分辨率核仍省成本才可谈净收益。比较 512 或外部 GAN 不等同网络、图像质量目标与端到端成本；本次数据给更高分辨率的配置可行性，不能归因一次变换或批准任意分辨率/硬件加速。

## 5. 缺口与下一步

本窗终态保留项（不用于正面证据、Books 或无遗漏断言）：

- OpenAI：社区插件公告已锁本窗，博客/产品/代码各等够定日的直接发布或可读同期版本。outage 复盘只有当地日期与次日回放；若取得能定北京自然日的厂商原件或当窗带时戳的同版发布，只重开该非操作性防御判断。
- Google：独立交互模拟需要具名版本与带日期作者原发，不用已有仓或博客措辞替代。Anthropic、Google Pubs/DeepMind、Meta FAIR、DeepSeek、Z.ai、ERNIE、MiniMax 等缺同期题录，恢复只针对[具名原始路线](../_sources/daily-20230325/DISCOVERY.md#机构原件和边界)或有精确日期的同版作者材料；Hunyuan 只由用户解暂停。

## 6. 复核

复核者：本对话协调者（非该日报作者）。

结论：通过

[独立整日回执](../_sources/daily-20230325/FINAL_INDEPENDENT.md)核对同期 arXiv 榜、登记边界、机构与精确日期、29 项证据和 Books 处置、影响性排除及分层抽样。#131 仅采用与原榜同身份的 v1 PDF，插件公告与其他首公开分别处理；没有 Books 写入需要写后复核。V3 格式与一致性校验、变更检查通过；机器校验不代语义复核。
