# Daily Research — 2023-01-24

**规范：** V3
**窗口：** 2023-01-23 ～ 2023-01-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:53:20+08:00

## 1. 结论

同样四张卡，按哪个方向切输入决定了哪些输出可以拼、哪些必须求和。Ch37 增补二维网格推导。公告宽表 283 条，主题筛选后审完 7 个家族（含 1 个会议扩展），2 项深入、5 项标准，1 项整合，其余仅报告。机构历史目录有限。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 全响应 1492 条按 pubDate 转北京时间取本窗；[微软合作延长](https://openai.com/index/openai-and-microsoft-extend-partnership/)属合作声明，不构成训练或部署机制 | 已检查 | 仅公开流 |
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
| SRC-ARXIV | [cs/new 公告存档](https://web.archive.org/web/20230123090900id_/https://arxiv.org/list/cs/new) 新稿/交叉/替换 143/29/111，单页到末项；按三栏日期，非提交或抓取日 | 已检查 | 只覆盖所列主题 |
| SRC-OPENREVIEW | [#73 同题早稿](https://openreview.net/pdf?id=L9YayWPcHA_)，仅核 NeurIPS 2022 归属 | 已检查 | 不扩扫会场 |

按 cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 主类或交叉标签，在题名、所附摘要和备注中查 language model、Transformer、prompting、预训练、视觉语言与扩散、GPU 并行及修正信号，结合标题补查优化、状态、检索与控制。按 ID 合并；宽表仅供查漏。编号对应当日存档。

筛选记录：#2 交通、#40 通用容器扩缩与 #57 路径规划启发式没有模型执行状态；#73 已有 [NeurIPS 稿](https://openreview.net/pdf?id=L9YayWPcHA_)；#100 故事素材与 #124 视频解码未给出通用基座选择；#143 等基数窗口依赖点云空间重排，Waymo 对照没有分离可迁移的语言或多模态骨干约束。替换 #203、204、210、219、223、236、259、261、265、279、280、282 未示影响原设计的实质改动。另见[替换栏排除依据](../_sources/daily-20230124/screening.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Which Features are Learned by CodeBert: An Empirical Study of the BERT-based Source Code Representation Learning](https://arxiv.org/html/2301.08427v1) | 2023-01-23 | 检验代码表示对标识符命名的依赖；2 + 1 + 2 = 5 | 标准完成 | 仅报告：改名也改变词元分布 |
| [Revisiting Estimation Bias in Policy Gradients for Deep Reinforcement Learning](https://arxiv.org/html/2301.08442v1) | 2023-01-23 | 折扣目标和实际采样的状态权重可能不同；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不推广到语言偏好训练 |
| [Latent Autoregressive Source Separation](https://arxiv.org/html/2301.08562v1) | 2023-01-23 | 在离散潜空间分离源先验与混合似然；2 + 1 + 2 = 5 | 标准完成 | 仅报告：依赖局部混合假设 |
| [ATP: Adaptive Tensor Parallelism for Foundation Models](https://arxiv.org/html/2301.08658v1) | 2023-01-23 | 网格方向改变部分和的归约域及下一层的输入；2 + 2 + 3 = 7 | 深入完成 | 整合：TRAIN-TENSOR-PARALLEL [Ch37](../../../../books/part-04-training-system/37-tensor-parallel.md)「为什么 TP 偏好高速互联」 |
| [Holistically Explainable Vision Transformers](https://arxiv.org/html/2301.08669v1) | 2023-01-23 | 让视觉归因依赖整个网络的输入条件线性结构；2 + 1 + 2 = 5 | 标准完成 | 仅报告：定位指标并非因果检验 |
| [Baechi: Fast Device Placement of Machine Learning Graphs](https://arxiv.org/html/2301.08695v1) | 2023-01-23 | 重要修订：SoCC 旧稿扩展：核 PyTorch 跨设备通信依赖；不重复评分 | 深入完成 | 仅报告：特定图执行协议，非通用调度承诺 |
| [Batch Prompting: Efficient Inference with Large Language Model APIs](https://arxiv.org/html/2301.08721v1) | 2023-01-23 | 区分单提示内共享示例与运行时批处理；2 + 1 + 2 = 5 | 标准完成 | 仅报告：任务和格式决定摊销空间 |

## 4. 证据与知识整合

以下限定于作者原文的对照或推导，不声称复现、代码验证或线上 SLO。

### [Which Features are Learned by CodeBert: An Empirical Study of the BERT-based Source Code Representation Learning](https://arxiv.org/html/2301.08427v1)

2301.08427v1。图 1–2、表 1–2。对变量、定义与调用名分别随机化或统一替换，再重训并评价代码搜索和克隆检测。两种任务都对改名敏感；改名和再训练另有代价，且改变可利用的信息与切词，不能据此断言模型没有学习程序逻辑。

### [Revisiting Estimation Bias in Policy Gradients for Deep Reinforcement Learning](https://arxiv.org/html/2301.08442v1)

2301.08442v1。§4–6、附录 D。在折扣回合目标中，按出现频率直接平均可能高估后期状态。MuJoCo 对照调小步长、适应性优化与 KL 约束，可减轻某些偏移的训练损失，但缩小更新也可能放慢收敛，稳定不等于恢复无偏梯度。

### [Latent Autoregressive Source Separation](https://arxiv.org/html/2301.08562v1)

2301.08562v1。式 4、表 3、5。固定各源自回归先验，用同位置离散码的混合频次估计观测似然，再搜索或抽样。MNIST 测试混合的随机解优于逐步最大后验，SLAKH 鼓与贝斯验证混合却偏向宽束搜索。须付出码本统计与候选扩展成本；跨位置退化不保证可这样分解。

### [ATP: Adaptive Tensor Parallelism for Foundation Models](https://arxiv.org/html/2301.08658v1)

2301.08658v1。按 [§3.2 图 5 的分片定义](https://arxiv.org/html/2301.08658v1#S3.SS2)，在 d₁ 行、d₂ 列的网格上，要把同一输出分片的各个部分和加起来。上投影用 column-first，输入特征分在不同列，同行沿 d₂ 求和（f₃）后再做逐元素激活。结果在同行复制，正好供 row-first 下投影使用。下投影的输入特征分在不同行，同列沿 d₁ 求和（f₄），保留按列划分的输出通道。

原文 §3.2.1 和图 6 图注把 f₃、f₄ 的前向归约轴写成先 d₁ 后 d₂，与上述分片推导相反。[§3.3 式 (2)](https://arxiv.org/html/2301.08658v1#S3.SS3) 中两项分别使用第二维带宽 B₂ 和第一维带宽 B₁，与推导一致。Ch37 的四卡算例沿用这一判断，下一层能直接读列分片时可省去 AllGather，只有每卡都需要完整输出时才需拼齐。

§3.5、图 11 与表 3 后讨论。相对一维划分，两维能缩小部分通信组，但并发组可能共用带宽；IC1 须校准，不能把估算的通信节省当作实测训练收益。沿批次切块使一块的通信有机会与另一块的计算并行，局部 GEMM 变小与框架开销也可抵消收益。应在相同设备拓扑和形状下对照每层关键路径；无需切输入或小矩阵退化时保留一维。

### [Holistically Explainable Vision Transformers](https://arxiv.org/html/2301.08669v1)

2301.08669v1。§§3–5、图 3–7。B-cos 改造图块投影、注意力与 MLP，使给定输入的映射可展开到输入贡献；乘性位置编码与无位置等消融共同限定效果。拼图定位集中不说明对所有扰动忠实，须改变模型与训练，不能给既有普通 ViT 直接加同一解释器。

### [Baechi: Fast Device Placement of Machine Learning Graphs](https://arxiv.org/html/2301.08695v1)

2301.08695v1。[SoCC 2020 原稿](https://doi.org/10.1145/3419111.3421302) 的扩展见首页脚注；本次只核 §3.2.2 算法 1、表 7 和 §6。按模块恢复依赖后，父节点输出就绪即向子设备推送，接收侧用事件等待输入；相同张量的后续原地写若早于发送结束仍可能破坏快照。与子节点阻塞式 .to() 包装相比，Inception-V3 部分受益，Transformer 的串行主路径几乎不给重叠机会。多流、缓存寿命和同步都有成本，不能从放置算法推出执行一定更快。

### [Batch Prompting: Efficient Inference with Large Language Model APIs](https://arxiv.org/html/2301.08721v1)

2301.08721v1。图 3、§4.3 图 4。多个问题共享一次提示的示范，摊低重复输入，但也占用共同上下文且需对齐输出。随问题数增加质量并不单调，WikiTQ 的 Binder 还放入表结构和样例行，单题最好；API 限速条件下计时不等于服务端调度或延迟保证。

## 5. 缺口与下一步

终态保留项：§2 中 Anthropic、Google、Meta、Moonshot、智谱、Seed、文心、MiniMax 的入口只支持所列可见范围。当前目录、同期存档或官方变更接口未能还原完整当日发布，无法据此排除遗漏；若取得任一对应日期的官方目录、公告或带日期的原稿，只定点重开该源和关联判断。腾讯混元仅待用户解除暂停后再查当日研究列表。上述限制不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：jan_a（非作者）

结论：通过

核 13 行机构来源范围并抽查 RSS 合作公告，确认三栏及末项。复核 7 项 v1 的机制、反例、处置与 Ch37 四卡推导及两侧交接；抽查排除 2、40、57、73、100、124、143 及替换 204、280、282，另核撤回信号，已收窄路径规划描述。未逐篇复查无关宽表。 V3 单份校验通过。

补核（2026-12-27T22:23:23+08:00）：jan_early 独立对读 ATP v1 图 5、图 6(b)、式 (2) 和 Ch37 四卡算例，确认 §4 已区分图注与分片推导的冲突。原准入与整合结论不变，链接和 V3 单份校验通过。
