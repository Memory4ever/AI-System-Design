# 2023-05-02：有界尾批题摘

已读 [05-01 综合名单](https://web.archive.org/web/20230501023709id_/https://arxiv.org/list/cs/new)这些具名完整题摘；本页不作独立准入回执。

- [SGAligner v1](https://arxiv.org/abs/2304.14880v1)，拟 MULTIMODAL-WORLD-MODELS，2+2+2=6。多机器人/片段建图常预设已知重叠；对小或零重叠、对象会增删的两个 3D 场景图做实体对齐；拟核无重叠拒绝、3RScan 的实体映射及对已知重叠对照的增量，避免把注册精度写成持久状态真值。
- [Representation Matters v1](https://arxiv.org/abs/2304.14918v1)，拟 WORLDVIEW-REPRESENTATION，2+1+2=5。棋局搜索受每步执行时间限制，作者区分 ViT backbone、输入表示和 value loss；拟核输入、深度与模拟时间，限定所测棋盘与 AlphaZero 模型，不提前归因。
- [SSTM](https://arxiv.org/abs/2304.14418v1)限光流场和遮挡基准，未见基础模型世界状态、反事实预测或动作闭环。[Read My Mind](https://arxiv.org/abs/2304.14501v1)为对象上下文的意图数据集，未见失效对照或模型机制。[Sub-Terranean Dataset](https://arxiv.org/abs/2304.14520v1)提供 ROS 数据与初步里程计对照，无 VLA 训练/泛化或世界动力学回证。
- [ChartSpark](https://arxiv.org/abs/2304.14630v1)支持图表设计应用与界面可用性，没有改变基础生成目标、分块执行或表示的证据。[GNN Exact Compression](https://arxiv.org/abs/2304.14793v1)有图学习等价压缩主张但只证明/测试专用图状态，不能直接迁移到 Transformer token 或模型服务。[ROS2 日志解释](https://arxiv.org/abs/2304.14844v1)只给指定日志的问答，没有削除证据或操作的配对失效诊断。
- ICLR 具名早稿：[ReAct 作者博文](https://research.google/blog/react-synergizing-reasoning-and-acting-in-language-models/)及 [ReAct v1](https://arxiv.org/abs/2210.03629v1)均早于 05-01 会期。晚导览不代新方法，目录缺口只重开实际可定日的相关正式发布。

## 提交独核的四个尾批决定

- [CCpdf v1](https://arxiv.org/html/2304.14953v1) §3.6–3.9/[Table 3](https://arxiv.org/html/2304.14953v1#S3.T3)：原生数字 PDF 直接取带位置结构，图像/隐藏文字转 OCR。967 份文档中规则选出 219 份可绕开 OCR，人工标注的 precision 93.15%、recall 43.31%，15 个误报来自背景 logo 字；目标语言预置加速但质量有限，URL 和内容语言标签也不等价。不是只发布 PDF 索引：实际提出流水线条件及反侧。拟 TRAIN-DATA，2+2+2=6；仅针对预处理成本与路由精度，不宣称多语种预训练质量。
- [工业 Agent v1](https://arxiv.org/pdf/2304.14721v1) 的限制段：同一个 text-davinci-003 示例任务 50 次，作者分别记 96% 可执行、88% 完成任务、6% 使用最小步骤。可重复的判断是“可执行≠正确≠少步”，不是 REST/数字孪生外壳本身新；未同模型比较不同策略，没有安全、成本或可推广的部署证明。拟 PLATFORM-EVALUATION-SYSTEM，2+1+2=5；限普通任务验证，不采用物理操作细节。
- [SGAligner v1](https://arxiv.org/pdf/2304.14880v1) §§3–4/Fig.2、Tables 1–7：点云、语义、属性与图结构对比对齐，其候选对应用于配准；3RScan 用 validation 作 test，自同场景切子图、把真实与预测场景图区分。未知重叠需先做识别；阈值目标是数据集上的边界。Top-2 比把所有映射送入配准更稳，低重叠性能退步，对象复制时会错配。可支持“少而高置信对应优于盲合并”的有限规划选择，不支持场景长期真值或跨数据集免标注。拟 6 分，证据可仅报告。
- [Chess Representation v1](https://arxiv.org/pdf/2304.14918v1) §3/Tables 3–5、§4/Fig.5：固定结构比较位置 planes，表4 V1/V2 policy 58.63±0.05/58.67±0.17，不能把很小差写成普遍准确提升。价值损失另使 win/draw/loss 和剩余步数成为显式信号，局末表现和固定 move-time 下 Elo 变化随骨干而变。ViT-FX 与 vanilla 约 180 Elo 的宣称混合表示与 value objective，不归因 JPEG/ViT 或单一特征。拟 5 分，证据可仅报告。

## Replace 定点关闭建议（需独核）

从 05-01 综合 Replace 找到事件后，以官方版本史确定当期顺序，不以提交日当公开日。下列是改变首发判断可能性的项目，不重新筛 138 项宽表。

- [2304.07849v2](https://arxiv.org/pdf/2304.07849v2) vs v1：两个 PDF 36 页；新增公开仓链接，Figure 1 数据类及颜色说明更清晰，§5 的规模和 mT5 说明主要移到 setup，原基线和 OpenQA 等结果仍在。未见这次改动产生新检索机制或可比证据；不回收原版本范围外事件。没有读取/采用安全相关实验细节。
- [2304.09179v2](https://arxiv.org/pdf/2304.09179v2) vs v1：两稿已有 GPT-3 / Most Probable Action、Ego4D 对照与 tails；17→18 页主要重排引文/致谢/补充材料。固定 Fig.1、方法主体和已有 Table 5 对照，不把页数或章节重排当新实质。
- [2304.13559v2](https://arxiv.org/pdf/2304.13559v2) vs v1：14 页归一文字只改页脚日期及致谢（p.12）；同文检索机制不再评分。[2304.14381v2](https://arxiv.org/pdf/2304.14381v2) vs v1：15 页逐页精确文本对照只见页首版号日期变化；不称附件或像素完全相同。
- [TC-GNN v3](https://arxiv.org/pdf/2112.02052v3) vs v2：重排并增加实现叙述，但 SGT、TCU 的稠密块映射、邻聚合/边值两类数据流、RTX3090 的 GCN/AGNN 与 DGL/PyG/cuSPARSE，以及 tSparse/Triton 比较在 v2 已经存在。v3 Fig.6(a)/(b)若只看页码会误收旧数据；当前未见新增可独立改变 GPU 设计选择的对照，保留作者检查范围。
- [Diffsound v2](https://arxiv.org/pdf/2207.09983v2) vs v1：正文重排并把数据预处理独立成节，核心 VQ mel token + 离散去噪、AudioSet 预训、候选 caption loss 重排、老 AR 对照及 0.53 秒 mel-spectrogram 数字在旧稿已有。没有证据将排版后的结果重新算为新机制、整条音频生成速度或播放器能力。
- [PyFiXV v2](https://arxiv.org/pdf/2302.04662v2) vs [v1](https://arxiv.org/pdf/2302.04662v1)：普通 Python 教学语法反馈。两稿已有三段式生成与筛选、共享 Codex 的验证以及 Fig.6 精度/覆盖率对照。v2 脚注补列试过的不理想验证信号但未给对应可比量，并明确端到端计量及现有评价的属性可独立，未新增已验证的路由策略。不可把 v1 的可调阈值重新记作当窗研究。
- [PGPSNet v2](https://arxiv.org/pdf/2302.11097v2) vs [v1](https://arxiv.org/pdf/2302.11097v1)：v2 加 Bahdanau attention 引文与实现来源说明，改变相关工作引用，并增致谢和文献；图转几何子句、受限解码、标注数据集和主对照均已有。未新增多模态设计选择。
- [2304.09349](https://arxiv.org/abs/2304.09349)当期撤回由当前版本记录和综合版列互证，不入表、不复原其方法。

以上是具体可复查的修订核对，不宣称所有图像/补件字节全等。

## 主协调独立尾批准入

主协调独立原件复核消息回执：CCpdf、工业 Agent、SGAligner、Chess 四项均通过有界准入，均仅报告。CCpdf 以 Table 3 文档计数和 precision/recall、logo 误报为据，不支持预训练质量；工业 Agent 的 50 轮分别衡量三种结果，不支持部署；SGAligner 的 Top-2 是作者设置内的有限对照；Chess 的 Table 4 和 §4 不支持把综合 Elo 归给单特征。尾批旧机制排除通过；TC-GNN v2 Table 5 已有 RTX3090、tSparse/Triton，不作当前首次披露，重排和补链接不作证据，撤回明确排除。两条既有 Books PRE/POST 不重开。此回执不代整日验收。

## 补证边界

- ChatGLM-6B 历史 HEAD 368 条、PaddlePaddle/ERNIE `origin/legacy/*` 可达并去重 512 条分别用 committer UTC epoch 比较 `[1682870400,1682956800)`，均 0；只覆盖这两个保存的可达历史，不等于技术发布目录空。
- [ICLR 日程](https://www.iclr.cc/Conferences/2023/Dates)所列 2022 评审和 2023-01 通知早于会期，但不能推论每篇的正文已公开。单独核对 [ReAct v1](https://arxiv.org/abs/2210.03629v1)和 [DreamFusion v1](https://arxiv.org/abs/2209.14988v1)确有会前原文，故不按导览重复。OpenReview 当前会场只返回 Loading；若取得相关定日会前/会内正文，只重开该具体事件。
