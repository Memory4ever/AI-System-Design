# Daily Research — 2023-06-09

**规范：** V3
**窗口：** 2023-06-08 ～ 2023-06-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-21T15:24:58+08:00

## 1. 结论

两份同期 arXiv 公告包含同一 598 个唯一 ID，是原始发现范围。38 个家族已完成审阅及独立复核，其中七条来自榜内修订，另有一个以 New 列出的旧家族扩展。两项多模态知识差额已写入且通过独立写后；其他读出与评价对照不新增 Books。抽取任务的人口边界和 GPTNeo 图表纠错均已写入并读回；未恢复的范围见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)1,481 条当窗无命中；[06-09、06-13 两份 Research 原始索引](../_sources/daily-20230609/INSTITUTIONS.md#本轮可以关闭的入口)20 个路径同批，最新研究条目是 05-31。 | 已检查 | 仅所读索引及 RSS，不外推其它渠道。 |
| SRC-ANTHROPIC | [官方旧 News](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)可解析的 58 个不同 `publishedOn` 中，06-08 位于 05-24 与 06-13 之间。 | 已检查 | 限恢复的目录，不推断未收录内容。 |
| SRC-GOOGLE-AI | [六月博客](https://research.google/blog/2023/06/)06-07/09 夹窗；AlphaDev 06-07 归属已证。[同期两份 Pubs 目录](../_sources/daily-20230609/INSTITUTIONS.md#本轮可以关闭的入口)新增 10 卡，中 3 条相关家族有先行公开原件，不重收。 | 受阻 | 目录按年，差分夹界跨窗；缺带公开日的同期出版记录。 |
| SRC-META-AI | [三份旧 Meta AI Blog 首屏](../_sources/daily-20230609/INSTITUTIONS.md#meta-的可检查切片与保留)同序 17 个链接；作者检索论文与 arXiv #52 去重；MusicGen 在次窗。 | 受阻 | 博客首屏已查，不声称已翻完；同期 FAIR 出版目录或带日期的作者制品可重开。 |
| SRC-QWEN | [官方发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)明确 04-11 的通义千问；[Qwen 原仓](https://github.com/QwenLM/Qwen)的当窗默认分支提交接口为 0 条。 | 受阻 | 无同期模型发布目录；可用当窗官方技术原件恢复。 |
| SRC-DEEPSEEK | [DeepSeek-Coder 作者仓](https://github.com/deepseek-ai/DeepSeek-Coder)现存发布与所查当窗默认分支提交未命中。 | 受阻 | 现存发布不覆盖历史窗；需同期具名技术公开记录。 |
| SRC-MOONSHOT | [Kimi 平台博客](https://platform.kimi.com/blog)可见归档晚于本窗；[Kimi-K2 作者仓](https://github.com/MoonshotAI/Kimi-K2)当窗默认分支接口为 0 条。 | 受阻 | 不能从现代项目推断历史空窗；需同期官方档或原件。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问。 | 受阻 | 只在用户解除暂停后恢复。 |
| SRC-ZAI | 官方 Research 当前目录及 [ChatGLM-6B](https://github.com/zai-org/ChatGLM-6B)当窗默认分支提交接口（0 条）。 | 受阻 | 现存目录与默认分支不构成同期论文或制品全量清单。 |
| SRC-BYTEDANCE-SEED | [2023 英文论文目录](../_sources/daily-20230609/INSTITUTIONS.md#本轮可以关闭的入口)10+1 条到底，博客 0；11 个论文 ID 均核版史，和当期榜交集为零。 | 受阻 | 可见回填分组已查；不代同期具日研究目录。 |
| SRC-BAIDU-ERNIE | 官方文心模型介绍页未返回可用于本日的历史正文；[ERNIE 原仓](https://github.com/PaddlePaddle/ERNIE)当窗默认分支接口 0 条。 | 受阻 | 需要同期公开的技术博客、论文版本或发布说明。 |
| SRC-XIAOMI-MIMO | [发行人一季报](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)记首个 MiMo 开放推理模型为 2025-04。 | 不适用 | 只限 MiMo 模型线。 |
| SRC-MINIMAX | [英语 Research](https://www.minimax.io/blog)与 [MiniMax-01 原仓](https://github.com/MiniMax-AI/MiniMax-01)均不能恢复到本窗；原仓当窗默认分支接口 0 条。 | 受阻 | 需同期作者/机构原件，而非后来的系列说明。 |
| SRC-ARXIV | [同期回放和校验](../_sources/daily-20230609/DISCOVERY.md#公告原件)确认 New 333、Cross 39、Replace 226；[主题和版差回读](../_sources/daily-20230609/REVIEW_CROSS_AND_POST.md#题榜确版排除与来源终态)核实有界查漏、重要排除和 §5 的版本纠正。 | 已检查 | 已恢复的两榜及登记主题范围，598 不是候选数；不宣称无遗漏。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ModuleFormer v1](https://arxiv.org/html/2306.04640v1#S4) | 2023-06-08 | 按训练阶段改路由目标，并以新、旧任务对照测插入专家后的干扰。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖 `MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md)：扩池影响及路由回归 |
| [Transformers as Statisticians v1](https://arxiv.org/pdf/2306.04637v1#page=12) | 2023-06-08 | 将上下文算法选择拆为任务识别与留出验证，给出受限的构造证明。2 + 1 + 3 = 6 | 标准完成 | 仅报告：Ch8 的解释边界已具备，不新增特定统计构造 |
| [Certified Reasoning with Language Models v1](https://arxiv.org/html/2306.04031v1#S3) | 2023-06-08 | 将静态合法格式推进到由证明状态决定的下一步候选，但自然语言前提仍需另验。2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch20 的约束边界已覆盖，保留此处的外部证明环境对照 |
| [Revisiting Neural Retrieval on Accelerators v1](https://arxiv.org/html/2306.04039v1#S4) | 2023-06-08 | 用廉价点积粗筛换取部分召回损失，把更重的查询与候选交互限制在候选集。2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留推荐检索的负载证据，不外推至文档问答 |
| [Increasing Diversity While Maintaining Accuracy v1](https://arxiv.org/html/2306.04140v1#S6) | 2023-06-08 | 将合成文本的多样化与后置纠标签解耦，对比只删除越界文本的效果。2 + 1 + 2 = 5 | 标准完成 | 已有覆盖 `TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#从删除坏监督到尝试纠正监督) |
| [M3IT v1](https://arxiv.org/html/2306.04387v1#S3) | 2023-06-08 | 将多模态目标统一成视觉到文本的监督接口，并单独比较训练任务数和每任务指令数。2 + 1 + 2 = 5 | 标准完成 | 仅报告：80 语种的翻译切片是评估材料，不另建训练配方 |
| [Multimodal Learning v1](https://arxiv.org/html/2306.04272v1#S4) | 2023-06-08 | 图文共享条件可改变图像自监督正样本选择，不要求部署时输入文字。2 + 2 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 对齐](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#对齐不是把向量拉近这么简单) |
| [Quantifying Multimodal Interactions v1](https://arxiv.org/html/2306.04539v1#S2) | 2023-06-08 | 只有单模态标签和无标签配对时，联合交互只能求界；预测分歧不能代协同。2 + 2 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 协同读出](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#各路监督图聚合与协同读出) |
| [GeLaTo v3](https://arxiv.org/pdf/2304.07438v3#page=8) | 2023-06-08 | 重要修订：[v2](https://arxiv.org/pdf/2304.07438v2#page=6)已有代理与搜索，v3 增加不同监督和概念数的计时边界；不重复评分 | 深入完成 | 仅报告：不改 Ch20 条件概率与合法性边界 |
| [ImageReward v3](https://arxiv.org/pdf/2304.05977v3#page=4) | 2023-06-08 | 重要修订：[v2](https://arxiv.org/pdf/2304.05977v2#page=13)已有排序，v3 扩充模型、重报数值并区分提示人口；不重复评分 | 深入完成 | 仅报告：Ch66 已区分指标、人口和单样本判定 |
| [PTQD v2](https://arxiv.org/pdf/2305.10657v2#page=13) | 2023-06-08 | 重要修订：相对 [v1](https://arxiv.org/pdf/2305.10657v1#page=8)补 DDIM 方差余量与截断条件；不重复评分 | 深入完成 | 仅报告：跨步校准已由 Ch49 处理，附录不替代该分支质量实测 |
| [Z-Code++ v2](https://arxiv.org/pdf/2208.09770v2#page=13) | 2023-06-08 | 重要修订：[v1](https://arxiv.org/pdf/2208.09770v1#page=7)已有联合预训练，v2 增消融和下游分档对照；不重复评分 | 深入完成 | 仅报告：明确反例，不改变 Ch28 训练目标与下游能力的分验 |
| [PTP v2](https://arxiv.org/pdf/2212.09737v2#page=5) | 2023-06-08 | 重要修订：相对 [v1](https://arxiv.org/pdf/2212.09737v1#page=5)成组更正微调检索和图像描述结果；不重复评分 | 深入完成 | 仅报告：不是新的 grounding 机制，不改 Ch23 |
| [Time-Conditioned Object-Centric Video v3](https://arxiv.org/pdf/2301.08951v3#page=8) | 2023-06-08 | 重要修订：相对 [v2](https://arxiv.org/pdf/2301.08951v2#page=8)增同场景单新视角的 IoU 曲线；不重复评分 | 深入完成 | 仅报告：补全、观测遮挡和可执行状态仍分开验收 |
| [Dialog Quality Annotation v1](https://arxiv.org/html/2306.03984v1#S5) | 2023-06-08 | 把整场专家标签与聚合逐轮评分分开，检验整场缺陷读出。2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch66 已分开任务级目标和局部代理，工作点不外推 |
| [LLMZip v1](https://arxiv.org/html/2306.04050v1#S4.T1) | 2023-06-08 | 通过普通无损文本压缩实例区分预测损失、理论码长、实际输出与上下文读取。2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限语料的操作性对照不等自然语言真实熵或理解 |
| [Multimodal Fusion Interactions v1](https://arxiv.org/html/2306.04125v1#S5) | 2023-06-08 | 对比标注者随机看单路或双路、同一人先后读取及直接标注交互，交互项依赖观察协议。2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch23 的实际融合验证分责不由这组小样本改写 |
| [Selective UR-QA v1](https://arxiv.org/html/2306.04176v1#S3.SS3) | 2023-06-08 | 让文档和 QA 历史分别读出，以校准信号挑候选，而不是所有输入拼一次。2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch76 已分开证据获取、整合和验收，特殊任务不推通用择答首选 |
| [LM-as-an-Examiner v1](https://arxiv.org/html/2306.04181v1#S4.T2) | 2023-06-08 | 将自动出题、无参考答案的评分、成对判断和多考官分开，测风格偏差。2 + 2 + 2 = 6 | 标准完成 | 仅报告：已有评委偏差机制，无充分新证据改变 Ch66 校准方案 |
| [MathWorld v1](https://arxiv.org/html/2306.04347v1#S5.T4) | 2023-06-08 | 从数学故事句级关系构造局部试题，分开检查整题正确和局部正确。2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成探针测的是可观察行为，不确定模型内部计算 |
| [Fine-Grained Visual Prompting v1](https://arxiv.org/html/2306.04356v1#S4.T3) | 2023-06-08 | 对候选掩码外区域模糊而非删除，保留语境并改变冻结视觉读出。2 + 2 + 2 = 6 | 标准完成 | 仅报告：小规模定位切片不能改写 Ch23 的对齐选择 |
| [AGG v1](https://arxiv.org/html/2306.04396v1#S5.T1) | 2023-06-08 | 复用反演估计约束逆向编辑，检验不逐编辑重训时的结构与风格取舍。2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定图像编辑工作点不改变 Ch24 的范式分工 |
| [Multi-modal Latent Diffusion v1](https://arxiv.org/html/2306.04445v1#S5.T1) | 2023-06-08 | 仅对待生成模态加噪；联合生成的跨模态类别一致率提高，同批样本的 SVHN 分量 FID 反退。2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 已解释干净条件、带噪目标与联合去噪 |
| [FBPrompt v1](https://arxiv.org/html/2306.04508v1#S3) | 2023-06-08 | 在检回的演示中标正确、错误和遗漏，和只提示示例输出比较。2 + 1 + 2 = 5 | 标准完成 | 仅报告：演示的金标反馈不是对当前测试回答做闭环验证 |
| [StudentEval v1](https://arxiv.org/html/2306.04556v1#S4.T1) | 2023-06-08 | 同题不同初学者自然语言提示构成新评价切片，报告对不同评价人口的排序变化。2 + 1 + 2 = 5 | 标准完成 | 仅报告：为 Ch66 的评价人口提供局部反例，不把分组相关性当因果 |
| [Stochastic Marginal Likelihood Gradients v1](https://arxiv.org/html/2306.03968v1#S4.SS1) | 2023-06-08 | 对线性化 Laplace 的切块下界做随机估计，分开所估目标与原似然。2 + 2 + 2 = 6 | 标准完成 | 仅报告：小型视觉模型的调参工作点，不改 Ch28 大模型预训练选择 |
| [ATST v1](https://arxiv.org/html/2306.04186v1#S3.SS4) | 2023-06-08 | 在既有 Clip 路线以外增加要求时间对齐的 Frame 和跨分支蒸馏，测任务读口的取舍。2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch23 已分开时间索引与下游实际读出，不新增所测音频配方 |
| [KADS v1](https://arxiv.org/html/2306.03959v1#S3) | 2023-06-08 | 用流程手册指导检索和动作相关预训练，分开文档匹配与真实动作执行。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控对话动作预测不改变 Ch81 的运行时执行责任 |
| [Hopping Prompts v1](https://arxiv.org/html/2306.04009v1#S2) | 2023-06-08 | 将图知识预注入权重和以软提示输出路径分开，再比较直接产路径和分阶段产路径。2 + 1 + 2 = 5 | 标准完成 | 仅报告：外显路径匹配不等内部推理或在线证据 |
| [PEFT Debiasing v1](https://arxiv.org/html/2306.04067v1#S5) | 2023-06-08 | 在同基座对比分别回归目标代理与原事实读出，而非把少参数当保能力证据。2 + 1 + 2 = 5 | 标准完成 | 仅报告：不改变 Ch29 原任务独立回归的条件 |
| [USTR-CT v1](https://arxiv.org/html/2306.04076v1#S3) | 2023-06-08 | 文本分支作为训练监督，部署不保留文字编码器；与外部 LM 融合后排序会反转。2 + 2 + 2 = 6 | 标准完成 | 仅报告：非流式语音工作点不提供通用部署保证 |
| [PRO-ConvQA v1](https://arxiv.org/pdf/2306.04293v1#page=6) | 2023-06-08 | 将候选跨度离线编码，比较上下文短语检索与在线段落再读取。2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch76 的检索和答案验收边界不变 |
| [Dial-MAE v1](https://arxiv.org/pdf/2306.04357v1#page=4) | 2023-06-08 | 不对称回复遮盖让训练期浅解码器更依赖历史编码，服务时不运行该解码器。2 + 1 + 2 = 5 | 标准完成 | 仅报告：候选回复的封闭排序不等开放域问答 |
| [Compositional Text-to-SQL v1](https://arxiv.org/html/2306.04480v1#S4) | 2023-06-08 | 重新组合依赖上一轮的修改方式，在相同构造的人口分开检验组合泛化。2 + 2 + 2 = 6 | 标准完成 | 仅报告：语句匹配不证明真实执行、权限或数据正确 |
| [GeoDiffusion v1](https://arxiv.org/html/2306.04607v1#S4) | 2023-06-08 | 把位置条件与扩散损失分开，同时用下游训练验证合成数据是否有用。2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部合成图像验证不改变 Ch27 的数据验收 |
| [BOSS v1](https://arxiv.org/pdf/2306.04618v1#page=7) | 2023-06-08 | 把示例来源作为跨域评估的条件，分开源域提示和目标域示例。2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66 不把有目标域数据的协议写成无目标信息泛化 |
| [GP-UNIT 扩展稿](https://arxiv.org/pdf/2306.04636v1#page=11) | 2023-06-08 | 重要修订（同家族扩展稿）：在远域对应中新增有监督定位补足与近域风格控制；不重复评分 | 深入完成 | 仅报告：定性图例不构成普适匹配或泛化结论 |
| [Test-Time Training on Nearest Neighbors v2](https://arxiv.org/pdf/2305.18466v2#page=9) | 2023-06-08 | 重要修订：纠正 Figure 8 的模型身份和近邻条件效果；不重复评分 | 深入完成 | 仅报告：只更正分组 bits/byte，不从图推在线训练成本或吞吐 |

## 4. 证据与知识整合

### [ModuleFormer v1](https://arxiv.org/html/2306.04640v1#S4)

§4.1 鼓励预训练的边际利用分散，但单 token 的路由仍可集中；§4.2 微调时最小化边际熵。§5.3 在 Python 微调语料的留出片上按层归一化激活频次，再按阈值剪枝，Figure 2 用 HumanEval pass@k 回归；不保证换域后仍保留低频路径。§4.3 的插入分支是另一种改动：有 replay 时可训全部 gate；无 replay 时只更新新 gate 行和新专家，旧 logits 虽未直接更新，新专家仍竞争 Top-k。§5.2 Table 4 混入英语，Table 5 只用越南语续训；后表同为 151M 可训练参数，路由正则从无到 1.0 时，英语 74.5→78.7，仍低于原模型的 80.9，越南语 68.0→63.0。不能推出零遗忘、自然领域分工、线上负载均衡或净加速。没有核实现或复现实验。

[Ch21](../../../../books/part-02-model/21-moe.md) 的「路由画像可以提出参数更新域」和「保留旧 experts 和旧 router 参数」已经区分扩池、冻结和新旧任务回归；后段还区分剪枝阈值、域与生成质量。这里保留早期反例和测量协议，不重复落书。

### [Transformers as Statisticians v1](https://arxiv.org/pdf/2306.04637v1#page=12)

§4.1 定理 16 需要上下文带指定的训练和验证拆分，且每个预设 ridge 候选满足良条件；可以构造一个 Transformer，使输出接近验证误差较小的候选参数的凸包。它不保证识别唯一最优正则参数。定理 17 的近贝叶斯风险限于预设高斯模型、有限噪声层级和样本量/维数条件；§4.2 是先看统计量再挑任务的另一分支。§6 Figures 2、4、5 与 Appendix K.1 的有限合成对照中，混合训练模型在所测的两噪声层级或回归/分类设置里接近各自基线，单任务模型则在另一任务退化；测试读口是回归平方损失与分类错误率，不是自然语言综合评测。构造与行为结果彼此补充，后者没有识别训练出的模型实际运行了该构造。不复现、不通读所有证明。

[Ch8](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md) 已区分可构造 comparator、训练是否找到它和实证中的机制干预；本例更换具体确定性程序和训练人口，不修改这一判断。

### [Certified Reasoning with Language Models v1](https://arxiv.org/html/2306.04031v1#S3)

同期 New #48。模型生成形式化前提并决定何时调用工具，Peano 根据背景理论和已承认的前提、推导状态枚举当前可推步骤；只在工具定界的片段内施加约束，不把自然语言解释全部交给证明器。§4.1 用 1–5 跳的合成任务测，ProofWriter 只保留有证明的题；有工具和无工具的 few-shot 示例数也不同。单列的 DeontiQA 有 60 道日历题；作者报告 GPT-3.5 Turbo 准确率 77.5% 到 81.3%，不从它反推每次答对题数或显著性，也不足以认证自然语言证据、权限或执行结果。形式化、求解和模型采样都计入费用。[Ch20](../../../../books/part-02-model/20-sampling.md) 已将前缀合法、预算内完成和最终内容正确分开；此处保留实现对照，不改书。

### [Revisiting Neural Retrieval on Accelerators v1](https://arxiv.org/html/2306.04039v1#S4)

同期 New #52，与 Meta 作者同一记录。§§3–4 将多分量相似度只用于精排；粗筛用点积，采样估计目标准入阈值后仍需扫描及取候选向量，不是无损 Top-k 或免费的索引。§5.2.1 Figure 3 对 10M 项测相对完整 MoL 的召回，随粗排保留量而变；§5.1 Table 6 中 Beauty 的点积+SS、MoL+SS 的 HR@10 为 .1379/.1288，Books 方向则相反，.0814/.0934。文档问答还要验检索是否带回充分证据，与推荐 hit rate 不同。[Ch76](../../../../books/part-07-agent/76-rag.md) 已分开召回和重排；不从专有数据和局部 kernel 计时批准 RAG 的端到端性能。

### [Increasing Diversity While Maintaining Accuracy v1](https://arxiv.org/html/2306.04140v1#S6)

同期 New #96；[作者机构书目](https://www.microsoft.com/en-us/research/publication/increasing-diversity-while-maintaining-accuracy-text-data-generation-with-large-language-models-and-human-interventions/)标记 7 月 ACL，不另计。§§3–4 的多样化为升温及抑制近期生成频词；§§6.1–6.2 保留原文本、改其监督标签，另比较过滤越界实例。Figure 3 的 14.4 个百分点是同为温度 1.3 加抑制、各任务全量重标对不重标的汇总差值；全量重标用各任务最佳模型（SST-2 为 GPT-3 few-shot），不同于部分重标代理。Figure 4 的过滤先用人工标记子样本再训代理；配平靠下采样，未见统一下游收益。三条处理不等于无噪声人工真值或人力成本试验。对应 [Ch27 的纠错与删除对照](../../../../books/part-04-training-system/27-data.md#从删除坏监督到尝试纠正监督)，未写入。

### [M3IT v1](https://arxiv.org/html/2306.04387v1#S3)

同期 New #218。§3 统一转写图文或视频语言任务；Table 3 所列 80 语种翻译切片仅含 validation/test（训练行是 0），独立于表中有训练数据的中文任务。§4.3 同为 5k 步、batch 64，随机改变训练任务子集并限制单任务样本数，和另变换单任务指令数的对照不同；不能从所用 ROUGE-L 与抽样 GPT-4 比较推出 80 语种真值或生产泛化。数据转写、保留独立测试、检查翻译及真实任务回归仍有成本。[Ch29](../../../../books/part-04-training-system/29-sft.md) 已定义训练监督的接口，本构建限论文报告。

### [Multimodal Learning v1](https://arxiv.org/html/2306.04272v1#S4)

New #158。§3.2 将指定的谱目标与图文共现矩阵分解联系；§4.1 Theorem 4.1 才说明共享文字条件怎样诱导图像正对权重。§5 的实作在冻结 CLIP 的**图像**特征中找批内邻居并混回原正对，不是逐对输入或读取真实 caption。Table 2 线性探针 61.2→67.4（加正对），仅去疑似假正对为 61.8；A.2 的学生是 ImageNet 上训练 100 epoch 的 ResNet-50，教师为 ViT-B。不能由该增益单独认定语言的因果贡献。[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#对齐不是把向量拉近这么简单)已写入“另一模态可以只影响正样本选择”的窄差额，不搬公式或性能；[独立写后确认](../_sources/daily-20230609/REVIEW_CROSS_AND_POST.md#限定差额回读)。

### [Quantifying Multimodal Interactions v1](https://arxiv.org/html/2306.04539v1#S2)

New #285。§2–3 假定两份分别有标签的单模态数据和一份无标签配对，共享同一有限离散人口，相应两两边际一般不能唯一决定联合。即使单模态预测器最优，分歧也可能只来自单侧的独有信息，且同预测仍可有协同；Table 1 的 .01/−.55 至 2.09 是估计约束，不是负协同或人口真值，.34 是另用配对标签估出的对照。Table 4 的 UR-FUNNY 80.0±.7→80.7±.5 有显著标记，Cartoon 38.6→39.3 没有。[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)已写入哪些输入支持区间、何时补有标签配对；[独立写后确认](../_sources/daily-20230609/REVIEW_CROSS_AND_POST.md#限定差额回读)。

### [GeLaTo v3](https://arxiv.org/pdf/2304.07438v3#page=8)

Replace #518。HMM 代理、搜索和 beam 已在 v2；v3 Table 2 新增单 A100 40GB、每个概念数 100 个 CommonGen dev 样本的秒/例。三个概念、非监督下 A*esque 472.9 对 GeLaTo beam16 13.5±4.4，监督条件变 8.5 对 11.1±2.8。不剪掉排序反转，不将代理当原 LM 精确条件分布，也不把秒/例当吞吐。

### [ImageReward v3](https://arxiv.org/pdf/2304.05977v3#page=4)

Replace #515。v2 已有五模型排序及箱图；v3 加 CogView 2，重报六模型并单列 COCO ImageReward。真实用户提示下 ImageReward/CLIP 的排序相关 1.00/.60；另一个 COCO 分数与用户提示人排的相关为 .77，FID 对用户提示人排 .09。不是只改指标的同数据因果对照；不同 prompt 人口不拼，归一化箱图不读绝对差。

### [PTQD v2](https://arxiv.org/pdf/2305.10657v2#page=13)

Replace #537。附录 A 才明确随机方差预算与截零条件；无随机方差时不靠该路径吸收残差。两版主文 ImageNet LDM-4/250 步的同条件 FID 保持不变，不能用旧 FID 证明新附录中的 deterministic DDIM 路径。只采方差补偿的成立范围，不改量化选择。

### [Z-Code++ v2](https://arxiv.org/pdf/2208.09770v2#page=13)

Replace #415。附录 A.4–A.5 补多任务与 GLUE 对照。Table 13 encoder-decoder 的同档 test 是 T5 Large 87.35 对 Z-Code++ 89.33，92.19 是 Z-Code++ dev；同 test 的 MRPC 89.9→89.6。encoder-only dev 的 91.23 还略低于 DeBERTaV3 Large 91.37，不从一项汇总代所有任务。

### [PTP v2](https://arxiv.org/pdf/2212.09737v2#page=5)

Replace #450。Table 2 的 14M/220M PTP-BLIP 在 MSCOCO 5K test 微调检索的 image→text R@1 从 84.2 改报 81.5，text→image 68.8 改为 64.9，BLIP 行未变。第 6 页 Table 3 同一 14M 行的 COCO Karpathy test CIDEr 改为 135.0（原 145.3）；NoCaps Overall 保持 106.3。只确认改表，不反推重训或改实现。

### [Time-Conditioned Object-Centric Video v3](https://arxiv.org/pdf/2301.08951v3#page=8)

Replace #457。旧 Table 1 已有 SHOP-C 模型对照和观察集 IoU/OOA；原 ± 数值不变但标签由 standard error 改为 std，不把它认作重新估计。v3 Fig. 6 相对 v2 Fig. 5，实质增量是用 2–9 个已观测视角预测一个新视角的新增 IoU 面板，不构成新的真实物理或控制实验。

### [Dialog Quality Annotation v1](https://arxiv.org/html/2306.03984v1#S5)

New #30。专家以五级标整场质量，1–3 为缺陷；模型用轮次表示的 max pool 与 TF-IDF 训练随机森林。Table 2 的多域 714 场从 mean∪last 到 DQM，F1 .77→.81，precision .82→.78；OOD Shopping 105 场的最好表列基线 .52，对 DQM .60，且 OOD 按 180 秒不活动切段。Table 3 的 30 场长对话用 AUC，不能并给 F1。标签、编码与拟合是额外费用，不从汇总判断实际服务缺陷的原因。

### [LLMZip v1](https://arxiv.org/html/2306.04050v1#S4.T1)

New #58。§§III–IV 和 Tables I–II 在同 tokenizer 与 LLaMA-7B 的设定下按上下文得下一 token 分布。1,000,000 tokens、4,568,863 字符，在 511-token 历史的预测负对数、理论前缀码长和实际 rank＋zlib 分别为 .7092、.8449、1.0733 bits/char，只有末者是实际产物。31→511 的公式码长改善伴所报推理约 16 倍变慢，同设置近年书籍则为 .9837；外引完整 text8 基线并非该切片同跑。只用普通文本压缩解释模型条件分布，不把预测代理当真实熵、语义或净速。

### [Multimodal Fusion Interactions v1](https://arxiv.org/html/2306.04125v1#S5)

New #90。VQA 2.0 是静态图像和问题。实验每数据集抽 10 点、每研究分组三人。不同标注者随机分到只看第一路、只看第二路或直接看两路；另有同一人先看一路再补另一路，以及直接标注交互的协议。Table 3 的直接评分和 partial+PID 以协同项为主但其独有项分别为 0/0 与 3.30/2.20；顺序方法又报 .63/2.03。尺度和人口不能横减，不能把自动统计当模型内部因果或标注流程互换。

### [Selective UR-QA v1](https://arxiv.org/html/2306.04176v1#S3.SS3)

New #113。文档与 QA 历史给同一 reader 两路候选，按生成分数、可答性和一致性择答；30 次采样用来做一致性训练标注，不是每次线上采 30 次。Table 2 NQ test T5-Large 的拼接 53.9 EM、Selective（50 文档＋1 段拼入 50 个历史 QA 的文本）55.4，10+1 反为 53.6。Table 4 的 56.0 与 oracle 62.7 是另一读口；不与前表混用。双索引和生成费用不省，未证明线上提速或证据一定支持结论。

### [LM-as-an-Examiner v1](https://arxiv.org/html/2306.04181v1#S4.T2)

New #116。将模型出题与打分或成对评价分开；100 条问题各抽三答，评分与成对评价分开计。Table 2 GPT-4/人总体评分 Spearman .633，成对一致率 .853，都不等答案正确率。Fig. 7 在人工选定质量相当的原答及改写样本上仍观察到措辞偏好，换考官不必同方向。输出生成、独立标注及给人复验都要计费。

### [MathWorld v1](https://arxiv.org/html/2306.04347v1#S5.T4)

New #199。§§3–4 把句子解释为容器和数量关系，生成额外局部问答。Table 3 的 GPT-3 三数据集合并测试中，带 1 条原题示例时把两条局部问答放在相关句后或统一放末尾，准确率为 78.6%/71.8%；零原题示例列是 71.3%/70.8%。Table 4 以不同的 zero-shot 提示分别问原题和局部题，原题对而局部错占 25.7%，反向占 11.0%。图、模板、解析与额外提示都有成本；这既不是物理世界状态，也不证明模型内部使用过该关系图。

### [Fine-Grained Visual Prompting v1](https://arxiv.org/html/2306.04356v1#S4.T3)

New #204。§§3.1–3.2 的 D4 保留候选掩码内像素、模糊外部，再由冻结 CLIP 给候选与文本打分；不保证背景对模型无影响。Table 3 在同一 UNINEXT proposals、ViT-L、无后处理下，RefCOCO val 的裁剪、红圈和 D4 为 45.3/48.9/52.8，testA 红圈与 D4 仅 56.4/56.6；不混入 gold 或换检测器的行。漏检、掩码和逐候选编码仍限制收益。

### [AGG v1](https://arxiv.org/html/2306.04396v1#S5.T1)

New #220。§§4.2–4.3 把正向 DDIM 的中间清洁估计作结构参照，仍要付正向过程和逆向梯度。Table 1 Landscapes 文本引导中 DiffuseIT→AGG 的 SFID 16.86→14.33、LPIPS .417→.414；FlexIT 的 LPIPS .243，VQGAN-CLIP 的表列用时 8 s，比 AGG 15 s 短。后者为 256² 预训练 score model、60 步/20 编辑步、RTX 3090 的方法计时，不能把该表认成同预算净加速。

### [Multi-modal Latent Diffusion v1](https://arxiv.org/html/2306.04445v1#S5.T1)

New #239。§§3–4 分别训练确定性 AE，再用共享 score network 处理拼接 latent；条件子集时刻置 0，目标块在此设计中共用噪声时刻。Table 1 MNIST–SVHN 五个种子，用预训练单模态分类器读取联合生成样本后得到的标签一致率 MVTCAE/MLD 为 48.78/85.22，但同批的 SVHN FID 52.92/56.36，后者反退。无条件 inpainting 的条件读口仍是近似。只报告这组切片，编解码、跨子集训练和采样成本不能迁移到高分辨率预算。

### [FBPrompt v1](https://arxiv.org/html/2306.04508v1#S3)

New #273。BM25 从标注示例中取样，T5-base 解示例题，对照其金标写反馈，再给 GPT-3.5-Turbo-0301 三例提示；测试题没有金标可查。Tables 3–5 的 MultiSpanQA EM 为 BM25 61.33、完整反馈 64.60、只报遗漏 63.48、随机反馈 60.95；QUOREF 又是只报错误的 F1 比只报遗漏高。其它任务存在抽样人口差异，等示例数不等 token、制备成本或严格隔离的反馈增益。

### [StudentEval v1](https://arxiv.org/html/2306.04556v1#S4.T1)

New #296。§§3–4 的 80 位一学期 Python 学生为 48 个入门题提供 1,749 条英文提示，分组来自收集时交互而非比较模型。Table 1 每提示抽样 200 次，First Failure/First Success 中 GPT-3.5-Turbo-0301 为 10.86/44.84，StarCoderBase 7.82/65.28；HumanEval 为 48.1/30.40，与 First Success 排序相反。应按题观察多提示差异，不能把同题提示视为独立采集，也不由单元测试认证实际代码正确性。

### [Stochastic Marginal Likelihood Gradients v1](https://arxiv.org/html/2306.03968v1#S4.SS1)

Cross #337，独立确版时间证据见[复核](../_sources/daily-20230609/REVIEW_CROSS_AND_POST.md#cross-与两条具名补项)。§4.1 定理 2 将经验 NTK 的 log-det 按样本、输出分块，均匀抽块的无偏性属于线性化 Laplace 下界，不是对真实边际似然梯度的保证。§5.2 Table 1 的 CIFAR-10、Wide ResNet-16-4、逐层 prior precision：KFAC-500-10 为 88.6%/81% 相对用时，KFAC-N-C 为 89.2%/100%，另一个 KFAC-N-1 为 88.8%/52%。近似、用时和准确率须同行看，不借下半表的工作点；需另算实际训练和重复调参。

### [ATST v1](https://arxiv.org/html/2306.04186v1#S3.SS4)

Cross #346，同一 [2022 原论文](https://www.isca-archive.org/interspeech_2022/li22p_interspeech.html)已公开 Clip 核心，只评 2023 续作的新 Frame、蒸馏和帧级对照。§III 片段分支允许裁剪有部分重叠，Frame 要保对应位置，组遮罩只加于学生。Table VI 的 DCASE 2022 Task 4、40 ms 线性评估，Clip/Frame 的 PSDS1 为 .115/.304、PSDS2 为 .293/.507；只解冻最后一个 encoder block 时，Frame .361/.581，C2F .357/.607，学习率也不同。不能把两表当单变量因果；预训练、蒸馏和下游帧标记仍计入成本。

### [KADS v1](https://arxiv.org/html/2306.03959v1#S3)

New #17。§3 先以对话、文档匹配让检索器热身，再做动作导向遮盖预训练；没有执行真实业务动作。Table 2 的 ABCD OOD 槽位/值，T5 0.0/11.6、加指南 2.7/17.9、KADS 11.6/21.4，含 OOD 训练数据的 94.6/85.7 不能作同预算零样本对照。Table 4 有单阶段反侧，不能据整组差值批准检索热身一定更好；流程手册、匹配训练和执行验收仍是各自成本。

### [Hopping Prompts v1](https://arxiv.org/html/2306.04009v1#S2)

New #39。§2 先训练单跳知识集成模型，再冻结基座训软提示产实体/关系路径，PaTH 分步、MixHop 直接产路径。Table 2 的 8,085 条路径验证集中 XXL EM/F1 为 58.36/92.82，F1 含部分匹配。Table 3 的 2WikiMultiHopQA 答案 EM，则是同 XXL 的 PaTH 29.37、MixHop 23.09；Large 两者均低于同基座完整微调 11.19。知识图、训练及读出均付费，外显路径不认证内部推理或外部事实。

### [PEFT Debiasing v1](https://arxiv.org/html/2306.04067v1#S5)

New #63。§§3、5–6 在反事实训练语料上分别比较 adapter、前缀和全量微调。Table 1 的 BERT CrowS-Pairs，从原模型的 57.25 到 adapter 的 51.68±0.52（五种子），只说明接近该代理的 50；Table 3 的独立事实线索 T-REx P@1 则为 29.48→26.92，只跑一个种子。两个表不可组装成统计显著性或表示不变结论。选择适配方案要付数据、训练与原任务回归费用，不能用较少可训练参数或单一读出签公平与知识全保。

### [USTR-CT v1](https://arxiv.org/html/2306.04076v1#S3)

New #67。§3 用独立语音和文本编码器对齐到共用 transducer，训练文字支路可用而语音部署去掉它。SPGISpeech 验证 Table 3 的 TTS 适配/多步加文字/单步 WER 为 14.99/13.38/13.25；Table 4 加 ILME 后多步/单步为 10.05/10.80，名次反向。训练路径、文字表征及外部 LM 都影响比较，不将它归给一个组件，也不将论文的非流式实验作实时延迟证据。

### [PRO-ConvQA v1](https://arxiv.org/pdf/2306.04293v1#page=6)

New #171。§§3–5 把可检回答的跨度预先索引，按对比训练保本轮及历史状态，而非每问检到段落后另跑 reader。§4.3 排除不可答题，TopiOCQA 用 rationale 替换自由形式 gold 答案，改为抽取评估；Table 1 的 23.13/36.67 F1 是在这个人口比较 DPR 段落检索+DPR 阅读与直接找跨度。Table 2 的检索到回答 1.91/29.6 问每秒是作者两张 24GB RTX 3090、基线 top 5 的同任务计时，未含离线词组索引和构建成本。组件消融来自 OR-QuAC，不能据此拆出此处速度或自由形式问答质量；不可抽取的任务还需另一条路径。

### [Dial-MAE v1](https://arxiv.org/pdf/2306.04357v1#page=4)

New #205。§§2–3 用较深 encoder 读历史，以浅 decoder 结合历史向量和被重遮盖的回复重建训练目标；微调双编码器后不再执行该回路。Ubuntu 的 R10@1 在 Table 3 为常规 MLM .910 对 .918，不加对比学习则为 .620/.783。是封闭候选池的排序，并且训练预算不能从部署删 decoder 倒推，不能视为开放事实问答或相同算力净收益。

### [Compositional Text-to-SQL v1](https://arxiv.org/html/2306.04480v1#S4)

New #256。§4 区分当前轮要新增、替换或沿用的语义，并重组历史语句与其修改样式以构造组合切片；§6 Table 2 同 LGESQL+STaR 的 SParC 非组合与组合 question match 为 75.4/25.8。Table 4 的 p-align 在不同基线的增益幅度不一致，也不能将人核成本或由样式构建的案例当真实线上分布。此处只研究合法的离线标注对照，不作真实数据库动作、授权或结果一致性判断。

### [GeoDiffusion v1](https://arxiv.org/html/2306.04607v1#S4)

New #316。§§3–4 将视角与框转成条件，并在前景区域单独调训练权重。NuImages Table 2 同 256²，对照中的 Taming FID 32.84、GeoDiffusion 14.58；前者 256 epochs、后者 64，生成器初始模型、损失和预算并未相同。Table 3 另一分辨率的合成制品把实际检测训练的 mAP 从 36.9 移到 37.4，不能与 Table 2 当同一模型工作点。生成、筛查、训练及真实持出集都要计成本；不推驾驶安全。

### [BOSS v1](https://arxiv.org/pdf/2306.04618v1#page=7)

New #320。§2 从样本与域差异组织评估，§4/Table 6 把提示示例从训练域取的 ICL 与从当前 OOD 评估数据集的原训练拆分取的 ICL* 并列。后者确实见过该域的示例，不能当无目标域接触的同协议提升。数据过滤和提示本身有成本，增强方案跨分类、QA 等任务并不一致。这里仅按 arXiv 原件，不访问暂停的机构入口；不把 benchmark 的难度等同实际鲁棒性保证。

### [GP-UNIT 扩展稿](https://arxiv.org/pdf/2306.04636v1#page=11)

New #331 仅为本窗列表位置，核心 BigGAN 生成先验和粗到细对应已在 [CVPR 2022 原稿](https://openaccess.thecvf.com/content/CVPR2022/html/Yang_Unsupervised_Image-to-Image_Translation_With_Generative_Prior_CVPR_2022_paper.html)，不重报。扩展稿 §§IV-B/C、V-D 与 Figure 15 增加近域内容/风格控制，以及远域无标注与少量标注的示例；浮现的是纯外观对应易失败、带标注的高层特征可以补足，并非单独识别出标注数量的因果。VGG 特征和定位监督同时引入，须付标注和学习成本；不再称该分支完全无监督，也不从所选图对推出跨域通过率。

### [Test-Time Training on Nearest Neighbors v2](https://arxiv.org/pdf/2305.18466v2#page=9)

Replace #552。[v1 同页](https://arxiv.org/pdf/2305.18466v1#page=9)的 Figure 8 误重复 Figure 7 的 GPT2-Large 柱和曲线；v2 才对应 GPTNeo 1.3B。50 个近邻的同图注口径，在 GitHub 子集柱的相对值由旧图 26% 更正为约 75%；这是相对的 bits/byte 读数，不是正确率、减少的训练步或墙钟。#552 不改原有近邻方法，随工作负载、邻居数量和适配成本另验。6 月 1 日采用的是原论文其他节，不重开既有日报，不写 Books。

## 5. 缺口与下一步

- [MusicGen v1](https://arxiv.org/abs/2306.05284v1) 及有日期的[作者制品发布](https://x.com/FelixKreuk/status/1667086356927901696)均属北京时间 06-09，交 [06-10 日报](../10/README.md) 处理。只有本窗更早、可验证且内容能绑定初版的公开制品才能重开这条线索；不以建仓/提交时间更改任何既有候选日期。

**本窗终态保留项，不支持正面证据、候选、Books 或无遗漏断言：**

- 机构的已查切片及实际阻断见[原件与停止位置](../_sources/daily-20230609/INSTITUTIONS.md)。只有恢复 §2 所指定的同期带日锚原件才定点重开；腾讯仅在用户解除暂停后恢复。来源停止范围已有独立检阅。

## 6. 复核

复核者：Dalton（整日回读，非作者），沿用 Helmholtz 的首批准入与其他分批非作者回执
结论：通过

[整日独立验收](../_sources/daily-20230609/REVIEW_CROSS_AND_POST.md#整日独立验收通过)回读 38 项及两批纠错、14 行来源、分层排除和两处实际 Ch23 写后；将 #5 依据早稿去重，#171 限定为抽取式可答任务，#552 仅采确版纠图。实际窗口、章节路径、候选和证据列经校验，不代原件未恢复范围的覆盖保证。
