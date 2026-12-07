# Daily Research — 2024-04-09

**规范：** V3
**窗口：** 2024-04-08 ～ 2024-04-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T11:15:56+08:00

## 1. 结论

本窗从 4 月 8 日 arXiv 官方公告和具名来源中保留 38 个材料家族，已按投入要求审阅，其中 11 项为实质修订或长版增量，不重复计分。三个设计区别落实到书稿：DNO 的偏好信号依赖当轮对手池；FFN-only 跳过保留每层的 KV 路径但不是 exact decoding；SiD 免原图蒸馏不是免训练成本。概念频率研究只收长版新增的验证：无下游标签不等于预训练没见过概念。独审核回 llama.cpp 合入的输出索引接口变化，只保留为版本事实。所有性能与可靠性结论限原对照，不声称复现或生产实测；机构归档限界见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官方 [Research](https://openai.com/research/) 与 [RSS](https://openai.com/news/rss.xml)；RSS 中北京 04-05 与 04-14 相邻，定点补检原件 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[Alignment 新闻档](https://www.anthropic.com/news?subjects=alignment)旧段以及 04-08 定点官方域搜索 | 已检查 | 无具名合窗研究原件，不等于私下发布不存在 |
| SRC-GOOGLE-AI | [DeepMind p8–9 历史档](https://deepmind.google/blog/page/9/)、[Research 四月档](https://research.google/blog/2024/04/)与 [发表目录](https://research.google/pubs/)定点补检；[Cloud Next 原帖](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/google-cloud-next-2024-generative-ai-gemini/)为 04-09 | 已检查 | 无具名合窗技术正文 |
| SRC-META-AI | [研究](https://ai.meta.com/research/)及 [Blog p8](https://ai.meta.com/blog/?page=8)中 03-20 SceneScript、04-10 MTIA、04-11 OpenEQA 邻域，定点补检 Meta 官方域技术关键词 | 已检查 | 无具名合窗技术正文 |
| SRC-QWEN | [Blog p8](https://qwenlm.github.io/blog/page/8/)的 04-02 [Qwen1.5-32B](https://qwenlm.github.io/blog/qwen1.5-32b/)；定点分开技术正文与已发布权重版本 [base](https://huggingface.co/api/models/Qwen/Qwen1.5-32B/commits/main) / [chat](https://huggingface.co/api/models/Qwen/Qwen1.5-32B-Chat/commits/main) | 已检查 | 无具名合窗技术正文 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[更新档](https://api-docs.deepseek.com/updates/)可见旧端与 [VL](https://github.com/deepseek-ai/DeepSeek-VL)／[V2](https://github.com/deepseek-ai/DeepSeek-V2#2-news)时代锚点 | 受阻 | 当前入口未恢复 04-08 技术目录，见 §5 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)、[官方组织](https://github.com/MoonshotAI)及长上下文具名线索 | 受阻 | 当前博客旧端、仓库不能签认 04-08 的发布覆盖，见 §5 |
| SRC-TENCENT-HUNYUAN | 按授权暂停，未访问 | 受阻 | 缺恢复授权；不另用入口变相扫描 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)现档、[版本说明](https://docs.z.ai/release-notes/new-released)与 [GLM-4](https://github.com/zai-org/GLM-4)、[CogView3](https://arxiv.org/abs/2403.05121)日期锚点 | 受阻 | 无 04-08 GLM 技术发布旧档，见 §5 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)、[Research](https://seed.bytedance.com/en/research)和两类 2024 官方分页响应；末页止点及日期换算见发现记录 | 受阻 | 49 条实返零合窗；论文及博客总数与可见数量不符，见 §5 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[ERNIE 官方仓](https://github.com/PaddlePaddle/ERNIE)与季度原件技术线索 | 受阻 | 现有日期粒度未覆盖 04-08，见 §5 |
| SRC-XIAOMI-MIMO | [官方仓](https://github.com/XiaomiMiMo/MiMo)创建于 2025 年 4 月、[首代报告](https://arxiv.org/abs/2505.07608)属 2025 年 5 月 | 不适用 | 目标日早于本研究系列 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[技术博客](https://agent.minimax.io/docs/techblog)和[组织](https://github.com/MiniMax-AI)可见记录；[abab6.5 原帖](https://www.minimax.io/news/abab65-series)为 04-17 | 受阻 | 无当天可复查技术档，见 §5 |
| SRC-ARXIV | [04-08 公告](https://web.archive.org/web/20240408225509id_/https://arxiv.org/list/cs/new)冻结原档 252 New / 25 Cross / 213 Replacement；在各主线 CS 分类检索目标主题并浏览相关题名补漏，不将宽榜变成逐项队列 | 已检查 | 重要修订、代表排除及非操作性边界见发现记录 |
| SRC-LLAMA-CPP | 北京 04-08 合入的 [#6513](https://github.com/ggerganov/llama.cpp/pull/6513)、[#6519](https://github.com/ggml-org/llama.cpp/pull/6519)及其精确差分 | 已检查 | #6513 只更新 README；#6519 改输出索引，未运行验证 |
| SRC-OPENREVIEW | 仅定点核 [DPFM 短版](https://openreview.net/pdf?id=55iCzZ1TtD)为概念频率论文的早版；[Oxford 出版记录](https://ora.ox.ac.uk/objects/uuid%3Ab1d94a36-389e-491a-a21e-4e7a7f27790f)给出 03-04 出版日期，另有短稿可核正文 | 已检查 | 不全扫会议，恢复暂停条目不在授权内 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [RL for Consistency Models](https://arxiv.org/html/2404.03673v1) | 2024-04-08 | 一致性模型的有限采样链直接作策略而非在多步扩散上优化后再压缩；2 + 2 + 2 = 6 | 标准完成 | 仅报告：验证短 horizon 的具体奖励、配方和设备 |
| [Stream of Search](https://arxiv.org/html/2404.03683v1) | 2024-04-08 | 把中间错误、探索和回退作为可学搜索轨迹，并与仅正确路径对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限可判定算术实验 |
| [Direct Nash Optimization](https://arxiv.org/html/2404.03715v1) | 2024-04-08 | 对当前策略分布比较生成结果，形成可按轮更新的偏好目标，而非固定逐结果标量奖励；3 + 2 + 2 = 7 | 深入完成 | 整合 · TRAIN-RLHF · [Ch31 当轮对手](../../../../books/part-04-training-system/31-rlhf.md#reverse-kl-会把找到高奖励收缩成单一路径) |
| [SC4D](https://arxiv.org/html/2404.03736v1) | 2024-04-08 | 单视角动态物体用稀疏控制承载运动、稠密高斯承载外观；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限生成及运动迁移，非 action-conditioned dynamics |
| [Exploration is Harder than Prediction](https://arxiv.org/html/2404.03774v1) | 2024-04-08 | 在特定 block MDP 中把回归 oracle 的可用性与可有效探索分开；2 + 1 + 3 = 6 | 标准完成 | 仅报告：限所构造环境与计算假设 |
| [U-Hop](https://arxiv.org/html/2404.03827v1) | 2024-04-08 | 先学存储模式的分离映射，再做能量检索；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限关联记忆和图像实验 |
| [Outlier-Efficient Hopfield Layers](https://arxiv.org/html/2404.03828v1) | 2024-04-08 | 让权重总和可小于 1 从而允许近零输出，在同架构比较异常值与 W8A8；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练时改变 Attention 与现有产物后量化是两条路 |
| [Quote-Tuning](https://arxiv.org/html/2404.03862v1) | 2024-04-08 | 把目标语料逐字匹配变成偏好信号，并单验引用与真实性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不是来源链接或证据归属的保证 |
| [FFN-SkipLLM](https://arxiv.org/html/2404.03865v1) | 2024-04-08 | 仅绕过逐 token FFN、保留 attention/KV 路径，区分近似 compute 与缺失的解码状态；3 + 2 + 2 = 7 | 深入完成 | 整合 · INFER-DECODE · [Ch44 Depth State](../../../../books/part-05-inference-system/44-decode.md#depth-与-session-都可以成为-decode-state) |
| [Extract, Define, Canonicalize](https://arxiv.org/html/2404.03868v1) | 2024-04-08 | 把 schema 服从从整表 prompt 移到抽取后的局部关系检索与归并；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部 schema 对齐不等关系事实验真 |
| [Semantic SQL](https://arxiv.org/html/2404.03880v1) | 2024-04-08 | 区分近似语义谓词与计数/空间的结构谓词，用失效对照决定哪些条件不得交给向量近邻；2 + 2 + 2 = 6 | 标准完成 | 仅报告：原型使用人工真值框，实际 detector 误差另算 |
| [Nonparametric Modern Hopfield Models](https://arxiv.org/html/2404.03900v1) | 2024-04-08 | 用非参数回归统一稠密与稀疏记忆检索，明确保留正确候选的容量前提；2 + 1 + 2 = 5 | 标准完成 | 仅报告：稀疏核理论和其局部负载 |
| [Concept Weaver](https://arxiv.org/html/2404.03913v1) | 2024-04-08 | 先确定模板布局，再局部融合独立概念的去噪方向，隔离结构与身份；2 + 1 + 2 = 5 | 标准完成 | 仅报告：模板分割、概念训练和多分支采样尚需计费 |
| [Simple Techniques for Enhancing Sentence Embeddings](https://arxiv.org/html/2404.03921v1) | 2024-04-08 | 明确控制句末提示/读出位置，检验“用一个词”是否真为必要条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：主要是所测句对相似性与所测 checkpoint |
| [Continual Learning with Weight Interpolation](https://arxiv.org/html/2404.04002v1) | 2024-04-08 | 对每次任务训练后新旧权重插值，实测模型宽度/损失路径和 replay 改变遗忘收益；2 + 1 + 2 = 5 | 标准完成 | 仅报告：需共享权重坐标与实测连通性 |
| [A Comparison of Methods for Evaluating Generative IR](https://arxiv.org/html/2404.04044v1) | 2024-04-08 | 开放回答评价要分辨粗粒度判分的 ties 与分级判分带来的 disagreements；2 + 1 + 2 = 5 | 标准完成 | 仅报告：TREC 相关性代理校准不验证生成事实 |
| [Score identity Distillation](https://arxiv.org/html/2404.04057v1) | 2024-04-08 | 用生成器自己样本估计两个加噪分布的 score 差，免蒸馏阶段的真样本与多步教师采样而付梯度/驻留成本；3 + 2 + 2 = 7 | 深入完成 | 整合 · MULTIMODAL-GENERATIVE-PARADIGMS · [Ch24 Few-step Distillation](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#few-step-distillation-要在-student-实际访问的状态上验收) |
| [Robust Preference Optimization](https://arxiv.org/html/2404.04102v1) | 2024-04-08 | 用对称有界比较损失抑制异常强梯度，区分均匀偏好翻转保证和混合损失实测；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不将真实分歧当成均匀翻标 |
| [BEAR](https://arxiv.org/html/2404.04113v1) | 2024-04-08 | 对统一完整候选句做可比排序，解除 MLM probe 仅限单 token 的选样偏差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：正确选项排序不等于开放生成知识 |
| [No “Zero-Shot” Without Exponential Data：长版](https://arxiv.org/html/2404.04125v1) | 2024-04-08 | 重要修订：与 03-04 DPFM 短版同家族，新增文生图、相似度控制、合成干预和长尾验证；不重复评分 | 深入完成 | 已有覆盖 · TRAIN-DATA · [Ch27 语料版本覆盖与数据 lineage](../../../../books/part-04-training-system/27-data.md#data-lineage-是训练可复现性的前提)；具体实验仅报告 |
| [Dwell in the Beginning](https://arxiv.org/html/2404.04163v1) | 2024-04-08 | 把位置偏差定位到检索训练前、对比预训练及微调的不同 checkpoint；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单架构与 MS MARCO，不当作统一读出修复 |
| [CompMCTG](https://arxiv.org/html/2404.04232v1) | 2024-04-08 | 比较按属性组合漂移与随机切分的测量结果，用独立测试把组合外推从自然流畅度分出；2 + 1 + 2 = 5 | 标准完成 | 仅报告：多个局部属性和自动分类器对照，非通用组合能力 |
| [GroundCocoa](https://arxiv.org/html/2404.04237v1) | 2024-04-08 | 可操纵槽位依赖和选项可分性，定位条件组合在静态筛选上的失效；2 + 1 + 2 = 5 | 标准完成 | 仅报告：静态选择不是 Agent 任务执行 |
| [Conditional Optimal Transport Flow Matching](https://arxiv.org/html/2404.04240v1) | 2024-04-08 | 约束 transport 不混搬条件边缘，并用对应向量场做 flow matching；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有条件最优耦合估算与数值 ODE 成本 |
| [MuDI](https://arxiv.org/html/2404.04243v1) | 2024-04-08 | 独立遮罩组织训练对象并在生成初值注入其位置/身份，对照布局和主体串扰；2 + 1 + 2 = 5 | 标准完成 | 仅报告：参考/分割质量及小规模个性化对照 |
| [T2IScoreScore](https://arxiv.org/html/2404.04251v1) | 2024-04-08 | 把生成指标的偏序一致性与错量是否可分做成不同检验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：静态错误图不认证任意发布评价器 |
| [Watermark-based Detection and Attribution](https://arxiv.org/html/2404.04254v1) | 2024-04-08 | 按候选身份规模分开验检测、归因和误指，避免把单一检测阳性当用户身份；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 · PLATFORM-SECURITY · [Ch72 统计检出到抗伪归因](../../../../books/part-06-ai-infrastructure/72-security.md#从统计检出到抗伪归因还缺哪份证据)；只采可分离防御结果 |
| [AnnoLLM v2](https://arxiv.org/html/2303.16854v2) | 2024-04-08 | 重要修订：已知自动标注方法新增困难检索合成及人工校核；不重复评分 | 深入完成 | 仅报告：特定构造数据与有限人评 |
| [Complex Datasets Scaling v3](https://arxiv.org/html/2306.14975v3) | 2024-04-08 | 重要修订：用子样本加 bulk/熵诊断和 toy 神经网络附录区分有限样本及理论预测；不重复评分 | 深入完成 | 仅报告：数据谱不是语言模型 scaling 法则 |
| [Struc-Bench v3](https://arxiv.org/html/2309.08963v3) | 2024-04-08 | 重要修订：格式/内容合规与人评对照进一步分离；不重复评分 | 深入完成 | 仅报告：表格与格式任务，不等不受限结构验证 |
| [The Reversal Curse v3](https://arxiv.org/html/2309.12288v3) | 2024-04-08 | 重要修订：新 instruction 反向任务区分知识反向与表达/询问次序；不重复评分 | 深入完成 | 仅报告：人工模板、模型和任务布置限定 |
| [Parrot Mind v2](https://arxiv.org/html/2310.05452v2) | 2024-04-08 | 重要修订：层级模板/内容与 token 替换干预；不重复评分 | 深入完成 | 仅报告：玩具与统计 proxy，并非真实所有推理机理 |
| [Evaluating In-Context Learning of Libraries v2](https://arxiv.org/html/2311.09635v2) | 2024-04-08 | 重要修订：新增未配对资料、命名别名和合法零样本切片，分辨 API 文档与先验；不重复评分 | 深入完成 | 仅报告：不从形式正确推出工程执行可靠性 |
| [Visual Program Distillation v2](https://arxiv.org/html/2312.03052v2) | 2024-04-08 | 重要修订：新增直接网络与外置程序的运行成本口径；不重复评分 | 深入完成 | 仅报告：披露部署的有限代价比较 |
| [Self-Correcting Self-Consuming Loops v2](https://arxiv.org/html/2402.07087v2) | 2024-04-08 | 重要修订：新增 MNIST 锚投影实验，实证拆分固定旧数据和阶段校正；不重复评分 | 深入完成 | 仅报告：锚已知的受限循环，不能外推 LlM 自训练 |
| [Multilingual LLM Central Language v2](https://arxiv.org/html/2402.13917v2) | 2024-04-08 | 重要修订：新增 COMET-22 对照和多维语言距离，验证相对排序是否由 BLEU 单一口径造成；不重复评分 | 深入完成 | 仅报告：小规模 Llama2 翻译及语言分组 |
| [Regularized Best-of-N v2](https://arxiv.org/html/2404.01054v2) | 2024-04-08 | 重要修订：新增 helpful 与 harmless 两种评价，显示 WD/KL 正则化受人口影响；不重复评分 | 深入完成 | 仅报告：有限候选池与评分模型，不替代独立价值判断 |
| [llama.cpp #6519：采样默认输出行](https://github.com/ggml-org/llama.cpp/pull/6519) | 2024-04-08 | 稀疏请求 logits 的 batch 索引与已产出行并不相同；版本把默认选择改为最后一个已产出行，并保留非负索引的原语义。2 + 1 + 2 = 5 | 深入完成 | 仅报告：合入版客户端索引合同，不是新调度或数值路径 |

## 4. 证据与知识整合

### [RL for Consistency Models](https://arxiv.org/html/2404.03673v1)

v1 §§3–5 将一致性模型给出的终点估计和再次加噪组合成有限 horizon，终点用外部奖励训练；并非把奖励当 score 或把固定多步教师路径压缩后直接宣布奖励保持。Figs. 4–6 用压缩/反压缩、审美和 prompt-image reward 比较 DDPO、预训练基线，并把查询数、训练 GPU 小时和生成耗时分开：四张 RTX A6000 三种子计训练，单 A6000、每个时间预算 100 轨迹计生成；Fig. 7 的少步折中只在审美轴完整展开。没有等起点的跨模型服务基准或普遍人评胜率，也不能把审美和提示对齐互代。

### [Stream of Search](https://arxiv.org/html/2404.03683v1)

v1 §§3–6 / Figs. 2–6：将 DFS/BFS 等求解器尝试过的节点、状态与回退序列编码成 token，模型要预测下一次控制动作，不只模仿最佳路径。四整数 Countdown、250M GPT-Neo、4096 context、相同 50 万题设置下，与仅最优路径训练在 1 万场 held-out 题上比较；两个数据流的 token 数和访问状态不同，不能纯归因于回退标记。APA/STaR 使用可执行算术检查改善部分原先失败题，访问状态与算术错误也分别量化。构造搜索轨迹、较长上下文与在线改进均有成本，不能把可判定游戏推广到真实 Agent 的 rollback、权限或长程可靠性。

### [Direct Nash Optimization](https://arxiv.org/html/2404.03715v1)

v1 §§2.2–4（Eq. 9–12，Algs. 1–2）把单条回答的信号定义为相对当前策略随机对手的期望胜率；这允许原始成对关系成环，又能在单轮得到以当前策略为基准的 KL 正则软改进。回归的是新旧 policy 的 log-ratio 差与此轮胜率差；理想优化的比较只对本轮对手成立，精确软更新的平均混合收敛与一次近似神经网络训练的末轮策略不同。§5/Tables 1–4 中 Orca-2.5 7B 对比离线/在线 DPO、IPO-MD 和只收 teacher 获胜对，差异对准学生获胜样本是否可训练；GPT-4 标注/评审、5 样本抽样和采样/判对/训练三阶段均付费，Appendix C 的 A100 账显示 rollout 与标注不免费。AlpacaEval 及长度控制不能签独立人类偏好、无条件单调或必须替换所有标量 RM。Ch31 本已有成环与 regularized Nash，但这里缺的是把比较人口明确绑到当轮策略与采样近似，而非再解释一次成环。

实际写入 TRAIN-RLHF [Ch31](../../../../books/part-04-training-system/31-rlhf.md#reverse-kl-会把找到高奖励收缩成单一路径)，在移动锚双侧均衡与 HRC 之间。写后核对本轮对手、教师可混入与筛选约束，没有将理论收敛移植给实践损失。

### [SC4D](https://arxiv.org/html/2404.03736v1)

v1 §§3–5/Tables 1–2：粗阶段让稀疏控制高斯形成可动骨架；精阶段由其尺度初始化密集 Gaussians，保持对齐以减少单视角条件下的形状退化。对照 dense deformation 等方法，用新视角图像、参考对齐和 temporal error；拿掉初始化或对齐损失的消融分辨两者。单视角未观测区域仍依赖生成先验，稀疏点不是物理状态估计，也没有动作干预或闭环预测验证。

### [Exploration is Harder than Prediction](https://arxiv.org/html/2404.03774v1)

v1 §1.3、Defs. 4.9/4.11 与 Thm. 6.12/§8：构造隐状态由未知映射可从观测唯一解码的 block MDP，受支持的访问分布下回归可有效，而 reward-free 探索存在计算分离；相关 reward-directed 回归 oracle 结果同样不提供一般环境的降阶解。前提是所声明密码困难性、构造环境、样本/运行时间口径与 realizability，不对所有神经网络监督任务、RLHF 或现实 Agent 下结论。这里区分能从给定样本预测和能产生足够覆盖的样本，不报告系统实测。

### [U-Hop](https://arxiv.org/html/2404.03827v1)

v1 §2 先在存储模式上训练 feature map 以拉开核空间最小分离，然后在该空间按 Hopfield 动力学迭代；容量/收敛限定于分离、温度和查询邻域假设。§4/Fig. 3 用 MNIST、CIFAR10 的固定记忆规模与高斯扰动比较 dense/sparse Hopfield，Table 1 加分类任务但不证明 token 推理收益。映射训练和迭代都有代价；新的记忆库不自动满足原分离，不把它当持久 Agent 记忆或免费替代 attention。

### [Outlier-Efficient Hopfield Layers](https://arxiv.org/html/2404.03828v1)

v1 §2.2–2.4 增加额外维度/分母吸收余量，使可见注意力贡献能靠近零，而标准 softmax 真实 value 权重必须和为 1；给出对应能量解释及固定点条件。§§3–4、Table 1 与 App. D 比较 BERT、OPT、ViT 和 STanHop-Net 在 FP16、W8A8 下的峰值/峰度和任务指标，另有 clipped softmax、gated attention 对照。激活代理与量化后效果分开；不等免费修旧权重或低比特延迟提升，整网 kernel/硬件/服务约束未测。

### [Quote-Tuning](https://arxiv.org/html/2404.03862v1)

v1 §3 从候选生成的指定语料逐字重合（QUIP / 25 字符 gram）及长度约束构建偏好，用语料成员索引而不要求推理时有检索器；§§4–5 在 Llama 2 等、NQ/ELI5 与开放续写比对基础模型、引用指标与 TruthfulQA。逐字命中和事实评价只有局部关系，语料为缩小后的可核来源，训练与索引的代价仍在；命中不定位唯一来源、否定未命中拓展，也不能将其当来源、版权或事实证明。

### [FFN-SkipLLM](https://arxiv.org/html/2404.03865v1)

v1 §2、§3 Alg. 1 与 §4 Tables 2–3：整层退出需要解决后续 token 到达已跳层时的 K/V 缺口，论文基线中用状态近似填充；FFN-only 在冷区/暖机完整算，在中间区先按前后残差余弦探测，再绕过后继 FFN，每层依然执行 attention；用实际近似路径的输入生成 K/V，不搬别层历史，但不继承 dense 模型 logits 或原 K/V 数值。Llama 2 7B/13B 的事实问答、摘要与对话对照展示随机跳过、高跳过率或某些类别会退化；25–30% 是 FFN block 比例，不是端到端提速，precision、并发、packing/gather、TPOT 系列条件未足以量化服务收益。arXiv [重合说明](https://arxiv.org/abs/2404.03865v1)指向较早 [LLM-KICK v2](https://arxiv.org/html/2310.01382v2)；后者研究剪枝/量化评估，任务和前言有重合，未提供本项条件 FFN 执行策略，因此只收新的状态机制。Ch44 已有可回补的变深度和 state owner，此项是无需填补跳层的近似兼容分支。

已整合到 INFER-DECODE [Ch44](../../../../books/part-05-inference-system/44-decode.md#depth-与-session-都可以成为-decode-state)，接在 exact early-exit 补算分支之后、单一 KV owner 之前；写后核对状态归属、精确性与调度成本三份边界。

### [Extract, Define, Canonicalize](https://arxiv.org/html/2404.03868v1)

v1 §§3–4/Fig. 2、Tables 1–2：自由抽取关系再做局部 schema 检索、归并，避免在提示中塞完整 schema；区分有目标 schema 的映射和无目标 schema 的自规范化。WebNLG、REBEL、Wiki-NRE 对比 target alignment 的 partial F1、schema retriever 消融及人核 precision/redundancy，不能把合并减少同义关系解释成事实正确。端到端还要付逐步调用与 schema 检索成本，抽取遗漏和错定义会传递。

### [Semantic SQL](https://arxiv.org/html/2404.03880v1)

v1 §§3–5/Figs. 3–5：SQLglot 原型仅支持单个语义谓词，以 CLIP 做近似候选，以结构化框坐标/计数约束筛选，人工可校准候选阈值。COCO 2 万图中向量 top-3 的计数和空间条件与真值 SQL 比较，显示“相关”不等“准确数量/位置”。结构层使用真值框，故本例不同时验证检测器和 query plan；没有真实召回保证或索引/过滤开销的生产对照。

### [Nonparametric Modern Hopfield Models](https://arxiv.org/html/2404.03900v1)

v1 §§3–4 将关联检索写成非参数回归，换支持集合生成稀疏构造并分析分离、固定点和容量；预知随机/窗口支持可降低计算，而先给所有候选计算分数再取 top-K 仍可为二次。理论容量依赖存储模式位于适当支持并满足分离和样本假设；Appendix E 的 MNIST/CIFAR10 遮挡与噪声实验只验证局部。不能用最终非零条数估算寻找稀疏邻域的成本或首 token 延迟。

### [Concept Weaver](https://arxiv.org/html/2404.03913v1)

v1 §§3–4 与 Appendix E：先构造符合文本布局的模板并建立概念 bank，再用区域对应对多个概念的扩散更新做融合和结构保持。对照 Custom Diffusion 等、识别和文本一致性与模块消融；模板定位或分割错把局部属性送给错误目标时，identity 仍会串扰。仅是参考个性化机制，训练多个概念及每步计算不会因身份图改善而消失。

### [Simple Techniques for Enhancing Sentence Embeddings](https://arxiv.org/html/2404.03921v1)

v1 §§3–4、Tables 4–6：在语言模型不更新时，检查 One-word Limitation、提示前缀和末位置读出的影响；比较固定提示、Pretended CoT、Knowledge Enhancement，并核第二末层/最后层是容易混入的变量。七项 STS、OPT/LLaMA/Llama2/Mistral 与 OPT 不同规模下存在不均一收益；不是同一模板无条件优于专训 embedding，也未建立向量索引适配或检索质量无退。

### [Continual Learning with Weight Interpolation](https://arxiv.org/html/2404.04002v1)

v1 §§3–5/Figs. 2–3、Tables 1–2：将当前任务微调后的权重和上一任务巩固权重做线性插值，再给下一任务；在 split CIFAR、TinyImageNet 报五次运行平均 accuracy/forgetting，核 replay 和 interpolation 比例、最后任务塑性及网络宽度。宽度降低相邻权重的路径障碍是所测现象；不是多个任意训成模型可直接插值，也不能保证无 replay 时旧任务持续保留。

### [A Comparison of Methods for Evaluating Generative IR](https://arxiv.org/html/2404.04044v1)

v1 §§2–4/Figs. 2–6、9–12：在 TREC DL 2019/2020 同一 query 的 human qrels 下，对比二元、等级、子主题、成对、embedding，显式计 agreement、ties、disagreement。二元相关性很容易全部同判；分级更可分却增加部分异议。后续评估用八组 LLM 及生成非相关答复的负对照；成对校验双序询问、次序冲突记平，embedding 需绑定 exemplar，GPT-4 评估和子主题提示本身并非地面真值。该证据支持分开测区分能力与人工相符，不评价真实性或生产离线排名。

### [Score identity Distillation](https://arxiv.org/html/2404.04057v1)

v1 §§3–4、Eq. 24、§5 和 App. C：用冻结的 teacher score 给真实加噪目标、在线学生成样本的 score，再由生成器输出的样本加噪构建训练目标；不同 score identities 改变估梯度的策略。CIFAR-10、ImageNet 64²、FFHQ/AFHQ 上比较 EDM teacher、DMD/Diff-Instruct，消融 `alpha` 与样本预算并报 FID/IS/部分 precision/recall。Table 6 的 16×A100-40GB 对照中，每步比 Diff-Instruct 多驻留约 50–70%、时间多约 28–36%（依数据集）；更少训练迭代不等每步便宜。推理一 NFE 不调用辅助网络，但蒸馏需要三网络、有 score 反传；无真实数据限蒸馏阶段，FID 趋势不证明任意任务指数收敛或 teacher 未见数据。Ch24 已有在 student 状态评估的原则，差分为从 teacher rollout 搬到合成样本/score 的具体成本。

已整合到 MULTIMODAL-GENERATIVE-PARADIGMS [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#few-step-distillation-要在-student-实际访问的状态上验收)，接在 student-state 论点之后、sCM 的轨迹一致性分支之前。写后核对训练期三网与推理期单生成器及原教师依赖。

### [Robust Preference Optimization](https://arxiv.org/html/2404.04102v1)

v1 §4 Thm. 4.1 与 Appendix B：对每条以同一常数概率 `eta < 1/2` 翻转的二元标签，对称 ROPO 风险只是干净风险的正比例变换加常数；不涵盖按困难度或用户群改变的翻转率，实用 ROPO+DPO 混合也不继承纯损失保证。§5/Tables 1–3 报 HH/TL;DR 不同人工翻转率、Qwen 标签的合成样本和独立裁判抽验；八 A100-80GB 上不同模型的局部结果。不能从模型分歧或对 noisy judge 的胜率估真实错误率、擦掉少数真实偏好。

### [BEAR](https://arxiv.org/html/2404.04113v1)

v1 §§3–5/Tables 1–2：候选是表达同一关系的完整句（含不同长度、多 token 值），AR 用序列 likelihood、MLM 以伪似然分别评分，比较在各自候选内的排序，而不直接比较两类模型的绝对概率。22 个模型与 LAMA 旧流程对照，补检关系中的答案偏斜和单 token 删样效应；题库模板、候选分布和 scoring 仍限观测知识范围，不能签开放生成真实率。

### [No “Zero-Shot” Without Exponential Data：长版](https://arxiv.org/html/2404.04125v1)

[DPFM 短版作者存档](https://ora.ox.ac.uk/objects/uuid:b1d94a36-389e-491a-a21e-4e7a7f27790f/files/r6108vc55d)及 Oxford 出版记录已含 CLIP 零样本与概念频率关系，本日不重复认领。长版 v1 §§3–6 / Figs. 3–7 新增 Stable Diffusion 文生图的相同分层（审美等与人核）、按训练/测试相似度分层和合成数据频率干预，还有 Let It Wag! 尾类评价。相似度控制不等已删所有泄漏；频数是文本索引与 RAM++ 图标交集估计，词义、标签质量和共现也影响频率。合成条件能隔离局部频率效应，不证明开放世界普适指数规律。设计验收应分开“无此任务标注”“未见近似样本”“未见概念”；Ch27 已区分来源快照、去重/版本混合、留存权重和端点评估，且以簇配额与实际 exposure 两轴解释长尾，不需要用局部 log-linear 曲线替换已有认知。

### [Dwell in the Beginning](https://arxiv.org/html/2404.04163v1)

v1 §§3–4、Figs. 1–4：MS MARCO 1,130 条 query 的相关 passage 在同文档移到十处，比较 2K-T5 与 RepLLaMA 检索；对比预训后在 2.4 万文档看固定十等段向量与整文向量余弦，前段优先；span-corruption 预训对应位置正确率较平，不代表完全无 bias。微调改变测量和数据分布，不能把各阶段不同指标当统一因果强度，也不以长窗口容量断言尾部内容同等可检索。

### [CompMCTG](https://arxiv.org/html/2404.04232v1)

v1 §3 Figures 2–3：区分属性本身出现过与特定组合没见过，用 ACD/hold-out 与随机切分对照 accuracy、perplexity 和 ID→compositional gap。§4/Table 2 在 CTRL/ContraPrefix/DCG 等按短程组合模拟做 meta-learning；绝对改善有限、自动属性分类和数据密度会参与测量。仅保留切分/指标诊断，不认定任意受约束生成通用泛化。

### [GroundCocoa](https://arxiv.org/html/2404.04237v1)

v1 §§2–3 用可判定 POS 条件构造偏好，再换自然语言表述校核；记录槽位、minterm、依赖图最大连通分量与选项熵，使笼统准确率可分为条件/选项难度。GPT-4 Turbo、Llama 2 等在有/无 CoT 比较后仍有失败；难度代理之间相关，不能从图阈值推出模型实际内部算子。“候选选择”未包含库存更新、澄清、付款或真实执行，因此只留静态门槛。

### [Conditional Optimal Transport Flow Matching](https://arxiv.org/html/2404.04240v1)

v1 §§4–6/Thm. 16 固定共享条件边缘，以三角耦合只运输 `u|y`，三角速度场的条件分量为零；finite-dimensional 训练用 minibatch 近似耦合或事前 solve，仍需推理数值 ODE。§7.2 两个非配对图像翻译受预训练内容编码器影响，图示不能认证任意条件分布或真实世界对齐。可分离 Hilbert 空间理论、`1<p<∞` 的前提同实现/吞吐分开；不纳入科学应用实验内容。

### [MuDI](https://arxiv.org/html/2404.04243v1)

v1 §§4–5/Fig. 3、Table 1 用分割主体组成可控训练样本，再使推理初始噪声均值对应主体位置；这与事后用文案控制多主体不同。对比 DreamBooth/Custom Diffusion、相同随机种子的可视化和人工身份偏好，把训练 Seg-Mix 与初始化拆开；分割质量和外观相同下仍可能失败，额外前处理/训练/推理要计费，不推出真实身份鉴别。

### [T2IScoreScore](https://arxiv.org/html/2404.04251v1)

v1 §§3–6/Table 2 在 semantic error graph 内比较路径上的 Spearman 排序和相邻节点的 KS 可分性，分别看合成、自然模型错误和真实图像。所测问答/描述类 VLM 在较难自然错误不稳胜简单 CLIPScore，某些题的错误可被解释也不等总排序可靠；ties 对 ranking 指标有结构偏差，分级误差依赖标注和 prompt 支持。不从这套图认任意模型评价，也不把 CLIP 作为万能 judge。

### [Watermark-based Detection and Attribution](https://arxiv.org/html/2404.04254v1)

仅采 v1 §§3、5、6.2 的可分离防御结果：在标记识别概率和误报模型假设下，候选身份增加使误报/归因竞争变化，检测与正确身份归因有不同分母；报告不是对现实身份、所有权或授权的证明。经验仅为论文披露的载体、群体与阈值校准，不提炼复现、篡改或规避。Ch72 的[检出到抗伪归因](../../../../books/part-06-ai-infrastructure/72-security.md#从统计检出到抗伪归因还缺哪份证据)已经区分似然、身份竞争与独立来源验证；不再新增书稿。

### [AnnoLLM v2](https://arxiv.org/html/2303.16854v2)

对 [v1](https://arxiv.org/html/2303.16854v1) 的 explain-then-annotate 不重收。v2 §4 / Tables 6–7 新从 MS MARCO 段落构造 ConIR 对话（71,557/3,000），在零样本与微调 DPR 对照之外，三人抽 100 项独立评标相关/事实/流畅。支持合成设计可供特定检索器使用，不等独立真实历史对话或替代众包；上下文生成、训练、人工校准皆有费用。

### [Complex Datasets Scaling v3](https://arxiv.org/html/2306.14975v3)

与 [v2](https://arxiv.org/html/2306.14975v2) 比，v3 Fig. 7 和扩展附录用 FashionMNIST 与构造数据的 bulk 谱、全样本/子采样比较并新增 toy 网络附录。新证据区分有限样本与相关生成数据的谱形，不从某条谱预测“按参数加模型就按某幂律变强”；结论需要构造的分布假设，未做现代 LLM 模型/数据 scaling 对照。

### [Struc-Bench v3](https://arxiv.org/html/2309.08963v3)

[v2](https://arxiv.org/html/2309.08963v2) 已有 FormatCoT 与结构评测；v3 §§3.3.1、4.2、Appendix A.3 闭合 P-Score 交换真值/预测顺序、结构与内容独立及 Table 3 以 5 人×200 题核相关性。基线/评分扩展使两类错误可分别测，但相关性与纯格式回放既不验语义正确，也不能部署为独立 HTTP/schema 安全门。

### [The Reversal Curse v3](https://arxiv.org/html/2309.12288v3)

[v2](https://arxiv.org/html/2309.12288v2) 的事实方向问题已公开。v3 §2.3/Fig. 6 进一步训练逆序表示问答的指令并使用统一 Q→A 测试，比较同顺序和逆顺序；说明该受限 failure 不止人名/描述的模板，同序仍是合理 baseline。有限指令改写无法推出语义逆关系永远不可学，也不能替代实际任务验证。

### [Parrot Mind v2](https://arxiv.org/html/2310.05452v2)

对 [v1](https://arxiv.org/html/2310.05452v1) 已有模板—内容抽象，v2 §§4–5 与 Fig. 4 加入可层级依赖、内容替换方差及训练的 no/random replacement 对照。Llama-2-7B 的鸡兔同笼和 concatenate-last-letter 演示支持检测模板敏感度的实验构造，训练样本又经 GPT-4 合成；不是全网络按该分解因果运行或 CoT 普遍忠实。

### [Evaluating In-Context Learning of Libraries v2](https://arxiv.org/html/2311.09635v2)

与 [v1](https://arxiv.org/html/2311.09635v1) 相比，v2 §5、Figs. 7–8/Appendix C 新拆原词、随机/相似别名与未配对程序示例，并保合法零样本口径。未配对程序有时有益，暴露说明不足与缺先验不相同；限制于 VisProg/Isabelle 的解释器/证明核验，包装成陌生 API 不等安全生产可执行。

### [Visual Program Distillation v2](https://arxiv.org/html/2312.03052v2)

对 [v1](https://arxiv.org/html/2312.03052v1) 的程序监督设计不重收。v2 Appendix B.4 提供推理成本比较，§4/人评把 PaLI-X Instruct 与 VPD 的答案正确、有解释及解释一致性分账；训练预先付工具/程序与数据生成成本，不等部署学生真的调用原工具或保持原可验性质。对照受模型/硬件与视觉任务限制。

### [Self-Correcting Self-Consuming Loops v2](https://arxiv.org/html/2402.07087v2)

相对 [v1](https://arxiv.org/html/2402.07087v1) 的理论与动作实验，v2 §6 / App. D 增 MNIST 每类 K-means 锚，按相同增强份额比较有无投影纠偏的多轮 FID。仅建立一个有真实锚的早期反例：合成自循环的干预可以是外源矫正，而不止调整新旧比例；聚类是已知真数据、会丢掉细节，不证明自校无需外部真值或能保一般模式。

### [Multilingual LLM Central Language v2](https://arxiv.org/html/2402.13917v2)

对 [v1](https://arxiv.org/html/2402.13917v1) 的英文中心讨论，v2 §§2–3/Figs. 2–3 将 BLEU 与 COMET-22、多语言关系矩阵对照。inllama/outllama、按语言谱系和合并评分会改相关性解释；训练报告未列语言不等真实零暴露，COMET 也只支持语言子集，相关性非训练数据干预因果。该证据不签跨语言通用语料混比。

### [Regularized Best-of-N v2](https://arxiv.org/html/2404.01054v2)

[本项目 04-03 日报的 v1](../03/README.md#regularized-best-of-n) 已采 proxy overoptimization 与分布正则化。v2 App. C/Figs. 9–12 用 Mistral、`N=128`、两个子集各前 1000 条换 helpful/harmless 比较，WD 在作者两组较 BoN 改善，而 KL 在 helpfulness 较弱；低 proxy 偏差并不能让某一 regularizer 跨人口自动最优。Gold 仍是评分模型，采样、评分、参考分布估计及超参成本保留；不作独立有益/安全保证。

### [llama.cpp #6519：采样默认输出行](https://github.com/ggml-org/llama.cpp/pull/6519)

以最终公开合入的 [e3c337d 差分](https://github.com/ggml-org/llama.cpp/commit/e3c337d87ca650972105a51c6ce302dd236c07ad.patch)为准。旧采样默认 `idx=0` 走 `output_ids`，当 batch 第 0 个 token 没有请求输出时，不能代表第一个或最后一个已产出行。新默认 `-1` 直接索引逻辑 batch 的最后一条已产出行；非负索引仍先按 token 位置查表，负索引以实际产出行数而非 buffer 容量为边界。更改同时涉及 logits 与 embeddings 的读取接口，未改模型前向或逐请求归属；多请求仍须显式选择正确位置，不能把默认最后行当成每个请求的最后一行。公开提案早于合入，本窗只记录合入后的接口合同，不重新计入提案。未构建、不声称消除了任何数值退化，Books 不因这一版默认值改写既有主张。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。当前可执行的本窗工作已收尾。

本窗机构原件缺口：DeepSeek、Moonshot、Z.ai、ERNIE、MiniMax 缺 2024-04-08 的官方技术目录快照或带日期的可验证发布正文；Seed 需要 2024 年分页遗漏中的目标日日期切片，或同日官方目录归档。各入口和有界停点见[发现记录](../_sources/daily-20240409/DISCOVERY.md#每日机构入口)。现返目录与时代锚点不用于证明这些来源当天零发布；新增可核原件只重开本日对应行。

授权/安全隔离：腾讯混元不续查，恢复只依明确授权。多 GPU 共享互联的窄防御建议需要无攻击方法的独立隔离验证，不能从具名攻击论文需求或受控信号直接推出某配置已安全；本次不复现、不收攻击机制，也不是候选或全量无遗漏承诺。

窗外： [2404.04633v1](https://arxiv.org/abs/2404.04633v1) 04-06 为提交，[04-09 官方 New 组](https://web.archive.org/web/20240409041802id_/https://arxiv.org/list/cs/new#item180)才是公告归属；不得移入本窗，真实归属日另处理。Google Cloud Next 官方 04-09 公告、Seed Magic-Boost 目录 04-09 也不移入本窗。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。
结论：通过

对照 04-08 原始公告：28 个 New、1 个 Cross-list、10 个 Replacement 中，两项仅属局部应用或跨域类比，已移到发现记录；补回一项实际改变合入版 API 的 #6519。最终为 38 个候选（26 New 含一个长版、1 Cross-list、10 Replacement、1 工程合入），精确证据与表项一一对应。两阶段审核所有拟入选及保留的修订差分，定点抽核范围外/评价弱归因/工程空更新及安全边界；复查 04044 将 exemplar 只归于 embedding、pairwise 交换顺序的不一致计 tie；独立回读 Oxford 03-04 出版元数据、长版新增对照及 04-09 次日 arXiv 报名归属。Qwen、Seed 与官方历史发布边界不按搜索量推满覆盖。三处书稿的读回由非该处写者 `apr09_v3` 完成，精确来源的机制、限制、前后衔接和两处已有覆盖均与处置对齐。V3、相对链接、Markdown 与空白检查通过；未复现作者实验或扩大暂停授权。
