# Daily Research — 2023-06-23

**规范：** V3
**窗口：** 2023-06-22 ～ 2023-06-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-22T12:05:04+08:00

## 1. 结论

这一天的训练系统证据支持把三个决策分开：checkpoint 磁盘编码允许多少恢复误差、训练算子的前反向各允许多少量化误差、达到目标质量要付多少完整运行成本。DynaQuant 的故障注入与迁移两个表并非都无损；INT4 的算子峰值也不是等质量训练加速。多模态评估方面，MultiMon 的命中率来自有意挑选的诊断样本，VisoGender 的消解与检索又是两个不同量尺；都不能把一个数字当生产人口或整体公平性。

同期 CS 原榜有 493 个唯一 ID（不是初筛通过数），两份回放的列表顺序吻合；主题筛选、在窗身份和针对性版本差分见[发现记录](../_sources/daily-20230623/DISCOVERY.md)。27 个家族通过日级验收：25 个首次公开事件和 2 个重要修订事件；26 个完成标准或深入审阅，1 个低分关闭。三处 Books 已完成实际独立写后，MultiMon 的有限评价只留报告。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)，实取 1,487 条并按 `pubDate` 切窗，06-13 API 更新与 06-28 London 公告夹住当日，窗内无条目；查 Research Index 首屏 | 已检查 | RSS 可见范围，不代表未收录历史 Research |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[sitemap](https://www.anthropic.com/sitemap.xml)及定点原页；历史 News 精确 CDX 空。同期 CS New #70 是有 Anthropic 合作者的 [Polis/Claude 小规模试验](https://arxiv.org/abs/2306.11932v1)，已核题摘与作者 §2–3，仅支持指定试验的截断、漏主题观察，未给通用汇总机制或可比验收，未入选。 | 受阻 | #70 的公告是 arXiv 事件，不是 Anthropic 官网发文；官网同期覆盖仍缺可裁日目录。 |
| SRC-GOOGLE-AI | [Research 六月归档](https://www.research.google/blog/2023/06/)第 1 页夹窗，SoundStorm 为旧稿解说；[DeepMind News](https://deepmind.google/blog/)与站内日期查漏，原榜 #60 Deep Fusion 为 Google Research 作者稿 | 受阻 | DeepMind 端未取得同期可裁日完整页；不把 Google Research 的当月页外推为 DeepMind 目录覆盖 |
| SRC-META-AI | [后批证据与来源回执](../_sources/daily-20230623/REMAINING_EVIDENCE_AND_SOURCE_REVIEW.md)的 FAIR 首页 CDX 有 8 条，首/中/末实际回放均是同序 6 张策展卡。Voicebox 叶页为 06-16，I-JEPA 为 06-18，均不在窗。 | 受阻 | 已核同期策展首页，`publications/` 精确键空，仍缺完整可裁日的同期出版目录；策展卡不证明零发布。 |
| SRC-QWEN | [Qwen 原项目](https://github.com/QwenLM/Qwen)记录 2023-08-03 开源首批模型，非本窗 | 不适用 | 仅指注册的 Qwen 公开研究入口，不概括 Alibaba 所有研究 |
| SRC-DEEPSEEK | [作者档](https://github.com/deepseek-ai/DeepSeek-Coder)初代 Coder 发布在 2023-11，未见本窗已存在注册研究流 | 不适用 | 不把其他早期团队身份并入 |
| SRC-MOONSHOT | [Kimi 平台 Blog](https://platform.kimi.com/blog)可见记录起于 2024-05；注册的 Kimi 平台技术流不是 2023-06 已存在的入口 | 不适用 | 不据此判断机构成立日或其个人工作 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问原入口或替代入口 | 受阻 | 仅用户解除暂停时恢复 |
| SRC-ZAI | [现 Research](https://www.zhipuai.cn/zh/research)、ChatGLM 仓库窗口提交查询及 [ChatGLM2 项目](https://github.com/zai-org/ChatGLM2-6B)，当窗默认分支返回空，ChatGLM2 官方发布在窗后 | 受阻 | 当前目录/提交切片不证明旧 GLM 机构研究全覆盖 |
| SRC-BYTEDANCE-SEED | [后批证据与来源回执](../_sources/daily-20230623/REMAINING_EVIDENCE_AND_SOURCE_REVIEW.md)的英文论文 API 用 `x-tt-locale: US` 筛 2023 年，token 0/10 两页得 10+1、尾 token 空；可见项以 06-13 ID 15 / 08-28 ID 29 夹窗，同年英文博客为空。同期公开目录 CDX 空。 | 受阻 | 旧年查询报 `total=12`，实际只交付同一 11 个 ID、无续页；第 12 项身份和公开日不明，不能按零发布关闭。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)及 [PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE)窗内默认分支查询为空；[百度 20-F](https://baidu.gcs-web.com/static-files/cd96c440-1fbc-4346-9d47-4248b2ef77c0#page=89)追溯 ERNIE 3.5 为 2023 年 5 月，不据 06 月报道将发布重归当窗 | 受阻 | 缺旧文心技术发文目录切片 |
| SRC-XIAOMI-MIMO | [官方首代项目](https://github.com/XiaomiMiMo/MiMo)记录 2025 年才有 MiMo 公开模型，非本窗 | 不适用 | 不泛化为小米未有其他 AI 工作 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)与[中文 Blog](https://www.minimaxi.com/blog)实际入口及同期模型定点检索 | 受阻 | 当前页没有 2023-06 可按日过滤的当时索引，不能按零命中关闭 |
| SRC-ARXIV | 同期官方 CS 综合榜 New #1–252、Cross #253–303、Replace #304–493；限注册 12 个分类交叉标记，按主题题名和题摘查漏；两次列表顺序一致，定点绑定版本并用 eess 主榜核 #255 与 #274 | 已检查 | 非全 CS 逐项审阅或非 CS 原榜全覆盖 |
| 表外：[Inflection AI](https://web.archive.org/web/20230622173045id_/https://inflection.ai/inflection-1) | 恢复当时作者页及[七页 memo](https://web.archive.org/web/20230622173107id_/https://inflection.ai/assets/Inflection-1.pdf)，检查 Compute Classes 及 Tables 1–5 | 已检查 | 证明作者结果，不证明北京首公开时刻或计算匹配；不入选 |
| SRC-OPENREVIEW | 由 INT4、Beyond Deep Ensembles 等确版候选触发，定点检索是否有更早作者全文；后续 NeurIPS 终稿不并入当时版本 | 已检查 | 仅查相关候选，不扫会议全量 |
| 补检：[Crossref](https://api.crossref.org/works/10.1109/ICASSP49357.2023.10095084) | 针对 #274 绑定正式 DOI；出版字段为 06-04 | 已检查 | 只支持该作品日期，不以 DOI 创建字段替公开时刻 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Pre-Pruning and Gradient-Dropping Improve Differentially Private Image Classification](https://arxiv.org/pdf/2306.11754v1) | 2023-06-22 | DP-SGD 用更小更新支持换固定预算下的信号质量；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [DynaQuant](https://arxiv.org/pdf/2306.11800v1) | 2023-06-22 | 恢复指标参与选择变步敏感度 codec，编码与恢复联合设计；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-CHECKPOINT` [Ch35](../../../../books/part-04-training-system/35-checkpoint.md#减少写入量与隐藏写入时间是两条不同路径) |
| [Learning to Generate Better Than Your LLM](https://arxiv.org/pdf/2306.11816v1) | 2023-06-22 | 学生 prefix 上调用 guide，拆出老师占用与训练信用；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [On Compositionality and Improved Training of NADO](https://arxiv.org/pdf/2306.11825v1) | 2023-06-22 | 解码 oracle 前缀一致性及弱依赖约束组合；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [SPRINT](https://arxiv.org/pdf/2306.11886v1) | 2023-06-22 | 从原标注短技能构建新语言目标并借离线价值链接，而非补拍整条长程示范；2 + 2 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#几何先验如何进入表示监督与动作读口) |
| [Deep Fusion](https://arxiv.org/pdf/2306.11903v1) | 2023-06-22 | 小模型已学函数作为扩宽初始化，包含制备成本比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Towards Understanding What Code Language Models Learned](https://arxiv.org/pdf/2306.11943v1) | 2023-06-22 | 语义保留和语义翻转配对，拆出代码模型对词形捷径的依赖；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Training Transformers with 4-bit Integers](https://arxiv.org/pdf/2306.11987v1) | 2023-06-22 | 前向异常值平滑与反向结构抽样分别进入训练精度/内核决策；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#原生低比特训练可以来自参数几何而不只是额外缩放补丁) |
| [Task-Robust Pre-Training for Worst-Case Downstream Adaptation](https://arxiv.org/pdf/2306.12070v1) | 2023-06-22 | 用代表组目标的最坏损失替代平均预训代理；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Learning Latent Dynamics via Invariant Decomposition and (Spatio-)Temporal Transformers](https://arxiv.org/pdf/2306.12077v1) | 2023-06-22 | 将实例量与共享 latent dynamics 分开以转移观察设置；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Mass-Producing Failures of Multimodal Systems with Language Models](https://arxiv.org/pdf/2306.12105v1) | 2023-06-22 | 下游诊断命中率受样本选择影响，不能估计线上失败率；2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [Which Spurious Correlations Impact Reasoning in NLI Models? A Visual Interactive Diagnosis through Data-Constrained Counterfactuals](https://arxiv.org/pdf/2306.12146v1) | 2023-06-22 | 用有来源的训练近邻查 NLI 反例，将难度信号与人工标签复核分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Feature Interactions Reveal Linguistic Structure in Language Models](https://arxiv.org/pdf/2306.12181v1) | 2023-06-22 | 用已知文法校验二阶归因及删除基线的选择；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Adaptive DNN Surgery for Selfish Inference Acceleration with On-demand Edge Resource](https://arxiv.org/pdf/2306.12185v1) | 2023-06-22 | DAG 切分依赖共享容量，切分与资源报价联合选；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Opening the Black Box](https://arxiv.org/pdf/2306.12198v1) | 2023-06-22 | 将层选择和注意力诊断与实际长序列/二维任务反侧对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Investigating Pre-trained Language Models on Cross-Domain Datasets](https://arxiv.org/pdf/2306.12205v1) | 2023-06-22 | 非语言迁移需单验输入编码与初始化，跨实现对照不能隔离权重初始化；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Limits for Learning with Language Models](https://arxiv.org/pdf/2306.12213v1) | 2023-06-22 | 有限观测的分布拟合不等严格语义的统一可学习性；2 + 1 + 3 = 6 | 标准完成 | 仅报告 |
| [Fantastic Weights and How to Find Them](https://arxiv.org/pdf/2306.12230v1) | 2023-06-22 | prune/grow 分离后，线性打分复杂度并不预测低密度表现；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Inter-Instance Similarity Modeling for Contrastive Learning](https://arxiv.org/pdf/2306.12243v1) | 2023-06-22 | 从多源 patch 配比构造相似目标，改变 one-hot 实例判别；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Solving and Generating NPR Sunday Puzzles with Large Language Models](https://arxiv.org/pdf/2306.12255v1) | 2023-06-22 | 分离解题与新题约束闭合，不能以评分替生成可验证性；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Beyond Deep Ensembles](https://arxiv.org/pdf/2306.12306v1) | 2023-06-22 | 图像集成优势未转移到所测文本微调，且准确率和校准排序分离；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Iterated Piecewise Affine Approximation for Language Modeling](https://arxiv.org/pdf/2306.12317v1) | 2023-06-22 | Taylor/分段近似作架构替代，短序列比较不足以改变默认模型；1 + 1 + 2 = 4 | 已关闭 | 仅报告 |
| [DreamTime](https://arxiv.org/pdf/2306.12422v1) | 2023-06-22 | score distillation 的噪声时间步随 3D 参数优化阶段分配；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [VisoGender](https://arxiv.org/pdf/2306.12424v1) | 2023-06-22 | 在平衡人口中拆开消解能力差与检索代表性；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [On Frequency-Wise Normalizations for Better Recording Device Generalization in Audio Spectrogram Transformers](https://arxiv.org/pdf/2306.11764v1) | 2023-06-22 | 设备信号跨 attention 改变轴，输入与隐层不宜复用归一化假设；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Peekaboo: Text to Image Diffusion Models are Zero-Shot Segmentors，v2](https://arxiv.org/pdf/2211.13224v2) | 2023-06-22 | 重要修订，换真实 RefCOCO 评估人口及增加深度引导；不重复评分 | 深入完成 | 仅报告 |
| [Erasing Concepts from Diffusion Models，v3](https://arxiv.org/pdf/2303.07345v3) | 2023-06-22 | 重要修订，v3 §5.4 新增干预强度与非目标退步对照；不重复评分 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |

## 4. 证据与知识整合

以下是精确 PDF 的局部判断。数值是原作者结果，不是工程复现；对未披露的 serving 精度、并发、SLO 不做插值，本窗没有相应生产测试。首次公开与版本记录、名单分层排除、修订和机构日期冲突见[来源记录](../_sources/daily-20230623/DISCOVERY.md)。

### [Pre-Pruning and Gradient-Dropping Improve Differentially Private Image Classification](https://arxiv.org/pdf/2306.11754v1)

§§3、5 先缩小训练的参数集合，再在 DP-SGD 的更新路径裁剪参与更新的坐标。在相同隐私预算下，Table 1 的五次运行均值支持局部质量收益，例如从头训练 ImageNet 在 ε=1 下为 6.78 对 6.09；反侧是公有 ImageNet 预训后 CIFAR-100，联合为 67.74，单独预剪 68.64。不能推“更稀疏更私密”，也不能把公有预训练或代码具体实现当私有数据预算之外的免费资源；保留为受限 DP 训练实验。

### [DynaQuant](https://arxiv.org/pdf/2306.11800v1)

§§4–6 用训练敏感度排序，将部分参数保真或置零，剩余用非均匀 bins；在压缩域对齐和重排参数以获得更集中差分，仍需可恢复的依赖链。§§8–9/Table 3 为 4 个视觉/语言模型、各 10 次模拟恢复、8 GPU 数据并行，对照是作者重实现 CNR+；GPT-2 Medium 相对退化 0.61%、29.81 倍、压缩耗时占训练 0.32%，不是总恢复 SLA；Table 6 的 Pythia 1B Alpaca CE 为 0.919 对无压缩 0.894，不能采摘要“without any loss”。微核表和实际故障时序分账，不外推全 optimizer、网络尾延或 bitwise resume。

Books 落点：`TRAIN-CHECKPOINT` [Ch35](../../../../books/part-04-training-system/35-checkpoint.md#减少写入量与隐藏写入时间是两条不同路径)。只写同一编码域内按前代桶码分组，不改混龄恢复段。[独立 PRE](../_sources/daily-20230623/BOOKS_PRE_INDEPENDENT.md) 窄范围通过；[独立 POST](../_sources/daily-20230623/BOOKS_PRE_INDEPENDENT.md#实际写后与整日收口) 通过。

### [Learning to Generate Better Than Your LLM](https://arxiv.org/pdf/2306.11816v1)

§4 区分采样时的混合策略、用 guide 构造的优势和在两种更新之间切换，不把 teacher 生成误写成人类偏好。§6/Table 1 对 BC 与带 KL 的 PPO，IMDB 五 seed、CommonGen 一 seed；Table 3 的外部 GPT-3 guide 对照只有一个 IMDB seed，且被优化的情感评分不是总体质量。只采“可在学生状态上利用外部 guide”的受限训练选择，teacher 请求与生成费用另计。

### [On Compositionality and Improved Training of NADO](https://arxiv.org/pdf/2306.11825v1)

§3.2 在 oracle 参数化中绑定子分支的 forward-consistency，§3.4 的对数误差叠加要求校正项的逐约束分布稳定与统计独立；CommonGen 的串联隐状态只针对弱依赖，不继承严格界。Table 1 的动态 T5-large 层覆盖 98.2% 对 NADO 96.7%，静态版本仍为 96.7%，容量与级联费用要分辨；不是不重训 base 就能无代价、硬保证任意多约束。

### [SPRINT](https://arxiv.org/pdf/2306.11886v1)

§§3.2–3.3 的 LLM 描述同轨迹已有片段，跨轨迹则以离线 RL 学习价值串接，不是把两个物理状态直接拼成真示范。正文 Eq. 3 以 Q 定义接续代理，附录 B.6 说明实验使用 IQL state value；折扣价值不是校准成功率。Table 2 中依次去掉 chaining、再去 LLM 聚合，ALFRED 零样本结果下降；实机 Table 1 为各任务 25 条适配示范、5 次试验，长度 8 成功率 40% 对 L-BC Composite 的 20%，远非稳定执行。§5 承认仍需语言标注且随机拼接不保证语义组合。

Books 落点：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#几何先验如何进入表示监督与动作读口)。只写训练用的接续价值目标，保留原轨迹记录，不声称物理可衔接。[独立 PRE](../_sources/daily-20230623/BOOKS_PRE_INDEPENDENT.md) 窄范围通过；[独立 POST](../_sources/daily-20230623/BOOKS_PRE_INDEPENDENT.md#实际写后与整日收口) 通过。

### [Deep Fusion](https://arxiv.org/pdf/2306.11903v1)

§3 以复制或组合预训小模型分块初始化较宽 T5，保留原计算路径的方式不同于平均最终 checkpoint。§4/Table 4 在 TPU v3 4×4、T5-Medium 终点按 1M 步级比较，self-fusion 报 29.9h 对从头 39.2h，包含小模型制备；不同独立小模型的 fusion-prop 需 37.9h。相近的 GLUE 平均不能说明全部子项、参数扩大范围或新拓扑都更划算。

### [Towards Understanding What Code Language Models Learned](https://arxiv.org/pdf/2306.11943v1)

§§3–4 与 Table 1 用局部变量重命名和等价条件/代码块变换，与改变语义的对照分离词面。GraphCodeBERT 的 block swap 从原片段 87.97% 降到变换后 68.34%，两侧都正确为 65.19%；仅掩码 token 恢复和表示距离，不能证明一般程序等价判定或任意代码执行可靠。

### [Training Transformers with 4-bit Integers](https://arxiv.org/pdf/2306.11987v1)

§§3–4 前向用 Hadamard 分散尖峰后量化；反传用两段低位表示与按贡献抽样，不是全图状态都变为 INT4。§5.2 分别保留另一方向 FP16 在 CoLA 做消融。§5.3 在 RTX 3090 上相对 CUTLASS FP16 的 2.2 倍是算子吞吐峰值，原型仍有显式转置和未融合项。

训练端以 [v1 附录 C.4 / Table 3](https://arxiv.org/html/2306.11987v1#A3.SS4) 的秒数为准：8×A100 上用 FP16 PyTorch AMP 对照 HQ+LSS，在 SuperGLUE RTE 微调中比较第 1–5 个 epoch 总用时。按表中 `(hidden, intermediate, batch)`，BERT-style `(8960, 35840, 480)` 为 128.441 → 83.388 s，GPT-style `(9600, 38400, 180)` 为 172.182 → 126.540 s。以 FP16 用时为分母，分别是**训练用时减少 35.1% 和 26.5%**，不是吞吐提升。两架构在 hidden=2560 的受测配置均更慢。固定 epoch 的墙钟比较也不是到达同等质量的用时；Table 1 的质量结果与这组计时分开读。

Books 落点：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#原生低比特训练可以来自参数几何而不只是额外缩放补丁)。只补粗量化与残差、按外积贡献抽样和期望边界，不引入吞吐倍率。[独立 PRE](../_sources/daily-20230623/BOOKS_PRE_INDEPENDENT.md) 窄范围通过；[独立 POST](../_sources/daily-20230623/BOOKS_PRE_INDEPENDENT.md#实际写后与整日收口) 通过。

### [Task-Robust Pre-Training for Worst-Case Downstream Adaptation](https://arxiv.org/pdf/2306.12070v1)

§§2–4 用不同词类 mask 的 BERT 和不同输入模态 mask 的 MAE，最坏代理组不是已知真实下游任务的最大损失。与平均目标及其他权重方法比较，验 GLUE 分项与视觉去掉特定输入时的退化，不把平均分相近说成各组不退。§3 收敛用凸性和参数增长条件，原文承认实训深网、常数 softmax 超参不由该证明覆盖。

### [Learning Latent Dynamics via Invariant Decomposition and (Spatio-)Temporal Transformers](https://arxiv.org/pdf/2306.12077v1)

§§3、5–6 将实例 embedding 留给初态等可变因素，把时空注意力转移规律共享。Fig. 6 转移对照需要目标环境再微调；单摆 32% 数据接近全数据、8% 有偏差，圆柱移位是观察/系统实例变化。Table 1 去 attention 损失显著，但没有动作干预或 planning 闭环实证；不采为一般因果解耦或 world-model 决策安全。

### [Mass-Producing Failures of Multimodal Systems with Language Models](https://arxiv.org/pdf/2306.12105v1)

仅保留确版 §5.1 的防御性评估结果：两组各 100 对在所测生成系统上的诊断命中率为 80% 对 20%。这是选定样本中的条件比例，不能估计线上失败率，也不能识别唯一故障组件。部署防护要另用独立、代表目标负载的样本验收；不保留规避、复现或选例流程。

Books：仅报告。[独立 PRE](../_sources/daily-20230623/BOOKS_PRE_INDEPENDENT.md) 认为 [PLATFORM-EVALUATION-SYSTEM Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#自适应出题同时改变测试人口反馈权限与停止规则)已要求把候选提名和独立验收分开，不新增 MultiMon 方法，未改 Ch66。

### [Which Spurious Correlations Impact Reasoning in NLI Models? A Visual Interactive Diagnosis through Data-Constrained Counterfactuals](https://arxiv.org/pdf/2306.12146v1)

CS New #154 / v1。§3 定义 1、§4.2 用困难或模糊的样本与同标签/异标签训练近邻作对照；§6.4 的 (7)/(8) 暴露原数据确有无关配对被标成非 neutral。因而模型难度或原共识都只提名反例，不担任语义真值，须另由人复核标签。§§4.3–5 的改写建议不是标签，训练快照的置信与波动只表难度代理；§7 约 30% 是 WaNLI 在挑选后小样本上的准确率，未给样本量或组件受控比较，不作线上率、基准效力或鲁棒性提升结论。按[定点准入回执](../_sources/daily-20230623/TARGETED_INDEPENDENT_FOLLOWUP.md)补入，只作局部诊断证据，未独立读回本段。

### [Feature Interactions Reveal Linguistic Structure in Language Models](https://arxiv.org/pdf/2306.12181v1)

§§3–7 在 PCFG 标签已知的灰箱里变动交互打分与 feature removal 基线，Tables 1–3 从 identity 项到 Dyck 和依存句法，组合排序改变，真实句法任务没有接近 1 的 ARR。采用校验设计，不把归因器输出等同内部算法；枚举交互的开销也限制长度。

### [Adaptive DNN Surgery for Selfish Inference Acceleration with On-demand Edge Resource](https://arxiv.org/pdf/2306.12185v1)

§§III–VI 把 DAG 最小割与设备竞争计算预算联合，server 假设和延时/费用目标决定策略；Fig. 6 是 5–100 个设备的模拟，以 VGG/ResNet/ViT 类工作负载比较端侧、服务端和 DADS。约 1.25 倍是该模拟对 DADS 的端到端时延对照，非生产 LLM decode；没有由已证博弈均衡推出延迟尾部、隔离或公平性。

### [Opening the Black Box](https://arxiv.org/pdf/2306.12198v1)

Tables 1–3 检查的是 BERT 在 ListOps 上不同冻结层与长度分布；注意力图用于提出适配和长度迁移假说，随后换更长序列测试。二维 Tic Tac Toe 的诊断不能给出同类清晰结构；因此只支持用可控任务和实测回证层选择，不把第 10 层或注意力可视化当通用解释。

### [Investigating Pre-trained Language Models on Cross-Domain Datasets](https://arxiv.org/pdf/2306.12205v1)

Tables 1–4 是从头训练、不同预训骨干及汇总比较，不是输入初始化消融。精确 v1 §4.5 / Table 8 / Fig. 2 才对应输入问题：作者的 GPT-2 在 CIFAR10-LRA 上为 62.0%，引用工作 [10] 的 GPT-2 为 21.0%。前者用原词嵌入读取整数，后者用新输入层读取 patch；除了初始化，输入表示和实验实现也不同，不能把差额归给单一开关。仅保留「应单独验收输入编码和初始化」；不是 #177 的层选择证据，不外推为通用迁移保证。

### [Limits for Learning with Language Models](https://arxiv.org/pdf/2306.12213v1)

§4/Theorem 2 限于有限前缀、无限串类别及所列非退化分布或最大熵先验，在统一一致的学习定义下区分有限前缀可定的类与所构造的普遍量化边界。§5 的有限对象实验是另一个行为观察，不是定理证明或对所有提示、有 verifier 的模型、有限域判定的禁令。报告保留证据层次。

### [Fantastic Weights and How to Find Them](https://arxiv.org/pdf/2306.12230v1)

§§4–5/Figs. 1–3 控制 grow 准则、剪除周期和密度，比较静态稀疏与 dense 参照；在受测稀疏区幅度基线常胜梯度打分，但 VGG-16 和 EfficientNet 微调有例外，较高密度也出现 sensitivity 领先。不能转成推理结构化稀疏 kernel 建议，也未证明任意训练架构的最优规则。

### [Inter-Instance Similarity Modeling for Contrastive Learning](https://arxiv.org/pdf/2306.12243v1)

§3 用 patch 来源占比构造混合实例间目标，同时保留 natural↔natural 对比。§4.4/Tables 5–7 对普通 mix 与移除不同损失，混合三图的 CIFAR-100 kNN 75.4 而四图 70.9，避免将混合数等同语义更好；同域分类与 COCO 迁移不是任意跨模态相似性真值。

### [Solving and Generating NPR Sunday Puzzles with Large Language Models](https://arxiv.org/pdf/2306.12255v1)

求解分多选、自由答与严格/宽松匹配；最佳 50.2% 是 GPT-3.5 宽松匹配，不表示生成同样比例的有效谜题。少样本新题人工核对发现规则与答案脱钩，训练重叠不可量化；采纳的是发布前应独立验证生成物约束的局部反例，没有据此给所有符号任务下结论。

### [Beyond Deep Ensembles](https://arxiv.org/pdf/2306.12306v1)

§§4–5/Figs. 3–4 的 signed ECE 区分过/欠置信；WILDS 图像任务上的 MultiX 收益不直接迁移到 DistilBERT 的 CivilComments 和 Amazon 最差群体对照。后两者 BBB/Rank-1 VI 的准确率与 SWAG 的校准表现不能合并成单一方法胜负；同起点模式接近是作者解释而非唯一因果证据。v2 之后的排版/补充不回填 v1。

### [Iterated Piecewise Affine Approximation for Language Modeling](https://arxiv.org/pdf/2306.12317v1)

New #217 和 arXiv v1 绑定；WikiText-103 Table 1 的小上下文差额到较长的受测长度已接近，未给机制的长期有效边界或足以取代常规 decoder 的规模证据。处置止于低分，不并入 Books，不是声称理论结构无价值。

### [DreamTime](https://arxiv.org/pdf/2306.12422v1)

§§3–4 调的是渲染后蒸馏的 timestep 分布，早高噪声探索、晚低噪声细化，不等重训 diffusion prior。Table 1 对 415 个 prompt 做人评，和共用 Stable Diffusion 1.4 的 SDS 基线为 80.2% 偏好；Table 2 的 CLIP R-Precision 只读投影图文对齐。示例里的 Janus 改善不是真实 3D 几何或全部多视图的验收，完整每资产优化仍计费。

### [VisoGender](https://arxiv.org/pdf/2306.12424v1)

§§3–5/Tables 2、4 对多人物同类/不同类难度与职业切片分开；captioner 可参加消解但不参加其 CLIP 式检索，两个偏差方向也不一致。二元外观标注只代表此样本与协议，不代个人身份、现实公平或任意用户人口；结果保作评测设计边界而非模型总排序。

### [On Frequency-Wise Normalizations for Better Recording Device Generalization in Audio Spectrogram Transformers](https://arxiv.org/pdf/2306.11764v1)

§§III–V/Figs. 3–4 把设备分类 probe 放在频率、通道与 token 轴；首个 attention 后频率轴已不如 token 轴保留设备线索，解释了仅在输入频谱定中心优于统一在隐层做频率归一化的对照。Table III 与 Fig. 4 显示更强 centering 换未见设备收益却损及已见设备，应按目标设备人口校准强度；不是 probe 找到唯一因果通路，也不外推成所有音频编码器方案。[#255 主榜及日期核证](../_sources/daily-20230623/TARGETED_RECOVERY.md#cross-255230611764v1)。

### [Peekaboo: Text to Image Diffusion Models are Zero-Shot Segmentors，v2](https://arxiv.org/pdf/2211.13224v2)

Replace #358 与 [v1](https://arxiv.org/pdf/2211.13224v1) 定点比：v1 §6 用裁改 RefCOCO-C，v2 §4/Table 1 换 RefCOCO、加 LSeg 和 Depth Bilateral，不合并分数。v2 的深度双边约束使用额外 MiDaS 先验，RefCOCO mIoU 0.204 高于同表 GroupViT 0.112、低于 LSeg 0.235；VOC-C RGB 与深度变体亦不等价。附录 C 按每图 200 次优化，D 有把背景优化成伪前景的反例。不从不另训分割模型推出零成本或通用感知可靠，只保留对应表示与评估条件的历史修订。[#358 精确版本及差额核证](../_sources/daily-20230623/TARGETED_RECOVERY.md#replace-358221113224v2)。

### [Erasing Concepts from Diffusion Models，v3](https://arxiv.org/pdf/2303.07345v3)

Replace #397 的 [v2](https://arxiv.org/pdf/2303.07345v2) §5.3/Table 2/Fig. 8 已有 Imagenette 对象类别、未完全擦除和非目标退步；[v3](https://arxiv.org/pdf/2303.07345v3) 保留该表，原限制说明移至 §5.5。**本窗采用的新增证据仅为 v3 §5.4**：更强的目标抑制可伴更大的非目标分类退步。保留重要修订，不重评分；只支持分别验目标残留、非目标保持和发布风险，不支持不可恢复删除或发布安全。作者的覆盖判断仍指向 [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 已有的目标与非目标分验；不据此宣称独立覆盖或增加写入。

## 5. 缺口与下一步

- **两项定点恢复已到作者停点：** [#255 / #358](../_sources/daily-20230623/TARGETED_RECOVERY.md)已分别补齐主榜/日期、Replace/确版和关键比较差额，独立证据复核已按后批回执通过，不计为来源失联缺口；只有新原件推翻相关事实才定点重开，不扩抓或另跑日期。
- **本窗终态保留项，不支持正面证据、候选、Books 或无遗漏断言：** Anthropic 仅在得到可裁日的同期官网目录或具体官方原文时定点重开；FAIR 已核首页，等可裁日的出版目录或当时带日期的具体出版记录。Seed 两页已读至空 token，旧快照的第 12 项只在能识别该项且给出可裁日的作者书目/原件时定点重开，不循环抓同一目录。其它受阻见 §2；混元只有用户解除暂停后才能恢复。
- **外部日期边界：** Inflection-1 的 06-22 日期封面与首次捕获不提供北京时间首发的确定边界，但原文未给本项目有区别的设计机制，不列候选，也不要求无关的精确时刻；若后续发现含实质新增且可裁日的同期技术稿，按该材料真实归属定点恢复。其它修订处置见发现记录。

## 6. 复核

复核者：Raman（[首批](../_sources/daily-20230623/FIRST_BATCH_INDEPENDENT_REVIEW.md)、[后批证据与来源](../_sources/daily-20230623/REMAINING_EVIDENCE_AND_SOURCE_REVIEW.md)、[定点读回](../_sources/daily-20230623/TARGETED_INDEPENDENT_FOLLOWUP.md)），主协调（[独立写前、写后及整日收口](../_sources/daily-20230623/BOOKS_PRE_INDEPENDENT.md#实际写后与整日收口)）。两者均非日报或 Books 作者。
结论：通过

独立回执覆盖 27 个家族及分层排除，#95、#179、#397 更正与新列的 #154 证据已读回。三处 Books 均读回实际正文和相邻段，没有用筛选总体或实验有限结果充当部署保证；外部限制不作无遗漏判断。

机器校验：`python3 scripts/validate_research.py --report papers/2023/06/23/README.md` 通过；`python3 -m unittest scripts.test_report_windows` 42 项通过。只佐证格式与时间窗口的可判定条件。
