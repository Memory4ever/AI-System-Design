# Daily Research — 2023-11-04

**规范：** V3
**窗口：** 2023-11-03 ～ 2023-11-03
**状态：** 进行中
**Books：** 纳入本次
**检查时间：** 2026-12-11T13:37:32+08:00

## 1. 结论

首批证据集中在三个边界：FlashDecoding++ 用工作区间换更少同步，越界仍须重算；训练混合可帮助 ICL 区分已覆盖的函数族，不自动获得族外组合能力；在 CFG 中将训练对齐实际采样目标可能用额外训练计算换低步数质量，不能直接当实际请求提速。

本稿入表 30 项：7 个首批 arXiv 家族、2 个窄准入项目事件、11 个后续 New、2 个 Cross 及 8 个后批重要 Replacement。第六批只收 E3 TTS 的单说话人定量评价，三项首公开归属留在 §5。#165 仅留非操作性排除，Cross #380 不重复旧稿。FlashDecoding++ 的 Ch44 窄整合已通过独立写后检查。同期原榜的 605 是全 CS 原始分区行数，不是候选总数。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 完整解析 1,457 项，`pubDate` 换算北京本窗为零 | 已检查 | 仅该 RSS 公告切片 |
| SRC-ANTHROPIC | [官方 Research](https://www.anthropic.com/research)、[峰会发言](https://www.anthropic.com/news/uk-ai-safety-summit)与[东道主测试声明](https://www.gov.uk/government/publications/ai-safety-summit-2023-chairs-statement-safety-testing-2-november/safety-testing-chairs-statement-of-session-outcomes-2-november-2023)定点查模型、可靠性与测试 | 受阻 | 非操作性治理声明没有新增实验；本窗 exact Research CDX 空，未恢复历史目录，不计零 |
| SRC-GOOGLE-AI | [Research 11 月博客](https://research.google/blog/2023/11/)的 [KwikBucks](https://research.google/blog/best-of-both-worlds-achieving-scalability-and-quality-in-text-clustering/)对读 [ICLR 2023 原文](https://openreview.net/pdf?id=p0JSSa1AuV#page=9)；[DeepMind RoboVQA](https://deepmind.google/research/publications/63605/)与同期 arXiv 有日期层级差异 | 受阻 | KwikBucks 的级联和主要图证已在旧论文，无本日新候选；RoboVQA 早稿公开权限和其他 Publications 旧档未恢复 |
| SRC-META-AI | [近窗 Research 实体](https://web.archive.org/web/20231103180658id_/https://ai.meta.com/research/)取到闭合页尾并核六条精选条目；目录捕获为北京时间 11-04 | 受阻 | 仅能确认具名旧内容，缺 11-03 的日期完整 Research/Publication 切片 |
| SRC-QWEN | [官方 Blog](https://qwenlm.github.io/blog/)、[10-31 首发](https://www.alibabacloud.com/en/press-room/alibaba-cloud-launches-tongyi-qianwen-2?_p_lc=1)与[云栖旧站](https://yunqi.aliyun.com/2023/)；本窗行业新闻回指旧大会活动 | 受阻 | Qwen 2.0 不重复；现有公告不能恢复同期 API/模型卡的日期切片 |
| SRC-DEEPSEEK | [Coder 主干近窗](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-11-02&until=2023-11-04)17 条 Git 时钟；[HumanEval 公开讨论](https://github.com/deepseek-ai/DeepSeek-Coder/issues/5)已窄准入为评测协议案例，demo 差分另核 | 未完成 | 继续点查当窗不同制品的具名公开事件，不重复权重首发或用次日固定答案回填 |
| SRC-MOONSHOT | [现行官方 Blog](https://platform.kimi.com/blog)至最早展示 2024-05-29；本窗按长上下文与模型技术补检 | 受阻 | exact CDX 空，需旧官网/官方公告的当窗实体，不用现行下限证零 |
| SRC-TENCENT-HUNYUAN | 用户授权继续暂停 | 未完成 | 本日未恢复、未采集 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)及 [ChatGLM3 主干](https://github.com/zai-org/ChatGLM3/commits/main/?since=2023-11-02&until=2023-11-04)本窗 7 个 Git 时钟；#151 已窄准入为公开接口提案，#153 原补丁仅文档转介 | 未完成 | #151 次日合并不回填；继续定点核具名制品，Research 需同期实体 |
| SRC-BYTEDANCE-SEED | [2023 接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)在 `x-tt-locale: US` 返回 11/12 条实体，已转北京时间，已返回部分无 11-03 | 受阻 | `has_more=false` 但缺 1 条，不能用零响应覆盖 |
| SRC-BAIDU-ERNIE | [技术 Blog](https://ernie.baidu.com/blog/zh/)和[官方年报历史回顾](https://ir.baidu.com/static-files/cd96c440-1fbc-4346-9d47-4248b2ef77c0#page=93)，核 11-03 的订阅报道实际回指 11-01 | 受阻 | 订阅开放不是模型新版本，本窗仍缺同期技术目录或 API 更新原件 |
| SRC-XIAOMI-MIMO | [官方 MiMo 仓](https://github.com/XiaomiMiMo/MiMo)首批模型技术原件为 2025 | 不适用 | 不外推到 2023 其他小米研究 |
| SRC-MINIMAX | [英文 Research](https://www.minimax.io/blog)与[中文入口](https://www.minimaxi.com/blog)按生成、训练和模型技术补查；中文旧入口不可读，exact CDX 空 | 受阻 | 2024 Partner Day 原件不倒填；仍缺同期中文目录及可核发布正文 |
| SRC-ARXIV | [窗尾同期原榜](https://web.archive.org/web/20231103153506id_/https://arxiv.org/list/cs/new)显示 `announced Fri, 3 Nov 23`、单页 605；New #1–346、Cross #347–383、Replacement #384–605；已浏览 Cross 题名并定点读 12 个完整摘要 | 未完成 | [三个分区的下一批榜位及核查问题](../_sources/daily-20231104/DISCOVERY.md#还能执行的覆盖核查)已列；不把已恢复原榜等同筛选或独立复核完成 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FlashDecoding++: Faster Large Language Model Inference on GPUs](https://arxiv.org/abs/2311.01282v1) | 2023-11-03 | 交换分段同步与数值范围/回退，并按 shape 区间选择 GEMV/GEMM；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-DECODE` [Ch44「为什么单请求难以喂满 GPU」](../../../../books/part-05-inference-system/44-decode.md#为什么单请求难以喂满-gpu)，保留稳定重算和净成本验收 |
| [Pretraining Data Mixtures Enable Narrow Model Selection Capabilities in Transformer Models](https://arxiv.org/abs/2311.00871v1) | 2023-11-03 | 用受控训练混合分离家族选择和族外组合泛化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控行为现象不证明真实序列模型内部选择机制 |
| [Bridging the Gap: Addressing Discrepancies in Diffusion Model Training for Classifier-Free Guidance](https://arxiv.org/abs/2311.00938v1) | 2023-11-03 | 以训练时联合两分支换低采样步质量，区分训练预算与采样效率；2 + 2 + 2 = 6 | 标准完成 | 仅报告：CIFAR-10/DDIM 转移不足、定性模型反例及未知等费用 |
| [Self-Influence Guided Data Reweighting for Language Model Pre-training](https://arxiv.org/abs/2311.00913v1) | 2023-11-03 | 以在线 microbatch 信号重权替代一次性离线筛选，并用温度切换显示不同下游方向；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖当前模型与所测语料，权重不等稳定数据质量 |
| [AWEQ: Post-Training Quantization with Activation-Weight Equalization for Large Language Models](https://arxiv.org/abs/2311.01305v1) | 2023-11-03 | 把校准均值偏差修正在有/无通道均衡条件中交叉比较；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只收组合增量，不重收通道缩放或推断 kernel/服务收益 |
| [GPT-4V(ision) as a Generalist Evaluator for Vision-Language Tasks](https://arxiv.org/abs/2311.01361v1) | 2023-11-03 | 把人评协议、交换后逐例稳定性与平均方向性偏差分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不同任务的人口不同，不作可移植自动放行标准 |
| [QUIK v2: 低比特 prefill 的运行边界与下投影消融](https://arxiv.org/abs/2310.09259v2) | 2023-11-03 | 重要修订 v2：新增按层精度消融、峰值显存/量化开销拆分并限定 Falcon 基线；不重复评分 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 从表示压缩到可执行路径](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从表示压缩到可执行路径)已经分开未量化算子、转换费用与真实全链测量 |
| [Reproducing HumanEval scores（公开复跑）](https://github.com/deepseek-ai/DeepSeek-Coder/issues/5) | 2023-11-03 | 同名 33B Base 的重生成分数在权重、生成和后处理未分别冻结时不可直接比较；2 + 2 + 1 = 5 | 标准完成 | 仅报告：协议案例，不作模型质量、单因素因果或严格复现证据 |
| [ChatGLM3 PR #151：兼容 openai function call 接口](https://github.com/zai-org/ChatGLM3/pull/151) | 2023-11-03 | 公开提案把模型消息表示与旧式 HTTP 返回结构、传输模式分开；2 + 2 + 1 = 5 | 标准完成 | 仅报告：历史接口提案，不证明完整兼容、发布、运行或权限隔离 |
| [WTaG：分开评价指导触发与内容](https://arxiv.org/abs/2311.00738v1) | 2023-11-03 | 将触发判断与给定时点的内容质量分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部测量反例，不证明实时端到端有效 |
| [DataSculpt：弱标签函数过滤](https://arxiv.org/abs/2311.00739v1) | 2023-11-03 | 消融准确率与冗余门，区分弱标签覆盖和下游质量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定通用分类任务，依赖标注验证 |
| [Training Dynamics of Contextual N-Grams in Language Models](https://arxiv.org/abs/2311.00863v1) | 2023-11-03 | 用同一单位的探测和消融分开可读信号与功能影响；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部早期训练观察，不归因训练日程 |
| [Gaussian Mixture Solvers for Diffusion Models](https://arxiv.org/abs/2311.00941v1) | 2023-11-03 | 用高阶矩拟合反向转移，少步质量依赖步数与拟合费用；2 + 2 + 2 = 6 | 深入完成 | 仅报告：保留定点反例和局部预算，不改采样通则 |
| [DistilWhisper：语言专用专家与蒸馏](https://arxiv.org/abs/2311.01070v1) | 2023-11-03 | 同一低资源训练预算下区分专家蒸馏的平均与单语差异；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不是通用蒸馏或部署速度结论 |
| [QA 一致性与正确性预测](https://arxiv.org/abs/2311.01152v1) | 2023-11-03 | 用标注留出检验一致性与置信代理，显式保留类别先验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不转为答案质量、跨域校准或自动放行判据 |
| [CRUSH4SQL：面向真实 Schema 的组合检索](https://arxiv.org/abs/2311.01173v1) | 2023-11-03 | 分开 Schema 召回和同生成器的执行匹配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限通常授权的查询任务，不作跨库权限或等成本结论 |
| [Factual Consistency：检索输入干预](https://arxiv.org/abs/2311.01307v1) | 2023-11-03 | 固定模型干预同事实释义的检索输入，分开一致性和答案正确；2 + 2 + 2 = 6 | 标准完成 | 仅报告：检索对照局部，不改模型规模或正确性结论 |
| [SDE/ODE 编辑：边缘 KL 的收缩与保持](https://arxiv.org/abs/2311.01410v1) | 2023-11-03 | 区分两种共享演化下的初值偏差传播；2 + 2 + 2 = 6 | 深入完成 | 暂缓：`MULTIMODAL-GENERATIVE-PARADIGMS` 已报有覆盖，当前未定位同一论点的具体段落，不另写 |
| [Implicit Chain of Thought Reasoning via Knowledge Distillation](https://arxiv.org/abs/2311.01460v1) | 2023-11-03 | 把显式推理的部分成本换到教师和层级蒸馏，质量依任务变化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：历史任务比较，不作普适或等准确率速度结论 |
| [E3 TTS：直接波形扩散的单说话人定量评价](https://arxiv.org/abs/2311.00945v1) | 2023-11-03 | 新增直接波形和两阶段方案的同表自然度对照，不重收旧机制；2 + 1 + 2 = 5 | 标准完成 | 仅报告：专有单说话人、不同文本配置，不能归因架构或说明等延迟 |
| [FreeStyleTTS：以描述检索标注风格参考](https://arxiv.org/abs/2311.01260v1) | 2023-11-03 | 固定参考编码器，比较随机与按描述选择的参考；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定普通话语料的风格评价，不是任意风格或等延迟证据 |
| [PPI++：带人工残差的预测代理调权](https://arxiv.org/abs/2311.01453v1) | 2023-11-03 | 调整代理权重评估区间效率，保留人工配对误差；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66「自动 Metric 不必冒充人工判断，也可以用来减少人工样本」](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#自动-metric-不必冒充人工判断也可以用来减少人工样本)，同人口人工残差与二元渐近条件 |
| [SIESTA v3：新增标准长流与细粒度评测](https://arxiv.org/abs/2303.10725v3) | 2023-11-03 | 重要修订：新增 Places365-Standard 和 CUB-200 的实测对照；不重复评分 | 深入完成 | 仅报告：局部训练与硬件口径 |
| [CAMEL v2：新增合成会话训练的代码评测](https://arxiv.org/abs/2303.17760v2) | 2023-11-03 | 重要修订：新增 HumanEval+ 证据而非首次角色机制；不重复评分 | 深入完成 | 仅报告：任务与预算未配平 |
| [Online Continual Learning v2：新增近未来评估](https://arxiv.org/abs/2305.09253v2) | 2023-11-03 | 重要修订：固定特征与延迟后新增近未来评价；不重复评分 | 深入完成 | 仅报告：未识别完整因果或全链成本 |
| [UniControl v3：新增共享与多分支参数预算](https://arxiv.org/abs/2305.11147v3) | 2023-11-03 | 重要修订：新增共享与独立控制分支的静态预算并保留 adapter 口径冲突；不重复评分 | 深入完成 | 仅报告：不采精确压缩比或运行费用 |
| [AVIS v3：新增可分层的视觉问答失败反例](https://arxiv.org/abs/2306.08129v3) | 2023-11-03 | 重要修订：新反例区分证据利用、抽取与工具输出错误；不重复评分 | 深入完成 | 仅报告：无分母，不是新性能或策略 |
| [VoxPoser v2：更正现实域扰动列汇总](https://arxiv.org/abs/2307.05973v2) | 2023-11-03 | 重要修订：更正现实域一组基线的汇总百分比；不重复评分 | 深入完成 | 仅报告：同一原始分子，不是新实验 |
| [BDIA v5：新增采样评价人口与步数](https://arxiv.org/abs/2307.10829v5) | 2023-11-03 | 重要修订：新增数据集和 NFE 工作点，剔除父版已有机制与数字；不重复评分 | 深入完成 | 仅报告：不推广 EDM 可逆或等延迟 |
| [EMO v3：新增回收指令集的独立对照](https://arxiv.org/abs/2310.04691v3) | 2023-11-03 | 重要修订：新增同底模、同回收指令集的目标函数对照；不重复评分 | 深入完成 | 仅报告：固定自动评审，非人类偏好 |

## 4. 证据与知识整合

### [FlashDecoding++: Faster Large Language Model Inference on GPUs](https://arxiv.org/abs/2311.01282v1)

[v1 §3](https://arxiv.org/html/2311.01282v1#S3) Eq. 3–4 给每个分片使用同一参考常数，不是预先求整行 max；各块独立累计分子分母，末尾仍归约。如果任一 logit 的偏移量越过上下界，作者方案回退到同步算法重算整向量。Figure 5 只是作者样本的 logit 分布，不等于按请求的回退率，OPT-6.7B 因范围大直接不采用本分支；不把 Fig. 6 的演示数值当阈值。§4–5 小 M 下的 tiling/双缓冲与查离线阈值是另两项贡献，不能将整引擎收益归为 softmax。§6.2 的 `1.37x` 是 A100 对 FlashDecoding 的 decode 子集，在列明两块 NVIDIA 卡的同一基线平均为 `1.24x`；Fig. 1 的 Llama2-7B batch 1/1K 输入只是一个工作点，不能当所有柱的设置。AMD 仅有 HF 基线，空格为作者不能运行项；全文未给线上并发/SLO 或全柱统一协议，故不照抄摘要综合倍数。实际写入 [Ch44「为什么单请求难以喂满 GPU」](../../../../books/part-05-inference-system/44-decode.md#为什么单请求难以喂满-gpu) 的采用点只限共享参考常数、保留最终归约与越界整行稳定重算；按 dtype、累加误差与请求形状验收，检查、重算及尾延迟都计费。不写入论文示例阈值，不把整方案倍数转为该分支的 TPOT/SLO，原稳定归并保留。[Nash 独立写后回执](../_sources/daily-20231104/CALIBRATION.md#ch44-flashdecoding-独立写后复核)确认新增段、原前后文与采用边界，未复跑源码，不替代整日复核。

### [Pretraining Data Mixtures Enable Narrow Model Selection Capabilities in Transformer Models](https://arxiv.org/abs/2311.00871v1)

[v1 PDF](https://arxiv.org/pdf/2311.00871v1) §3 图 2 用稀疏/稠密线性家族的单族与混合训练模型比较：混合模型接近同族参照，单族交换到另一族就掉点。§4 图 5–6 刻意构造家族之间的组合和训练频率尾部：远离支持时退化，稀见不等于从未见。§5 的离散 token 探索未能有效降训练损失，因此不把连续函数条件的结论当真实语言 LLM 的机制证明。

### [Bridging the Gap: Addressing Discrepancies in Diffusion Model Training for Classifier-Free Guidance](https://arxiv.org/abs/2311.00938v1)

[v1 §2/3](https://arxiv.org/html/2311.00938v1)把推理使用的条件与无条件预测的组合直接写入训练目标，训练每个 batch 常需两次分支计算。CIFAR-10 在 DDIM 下录多步数和 guidance 的 FID，作者调整 baseline batch，仍缺同等总训练成本与实际端到端速度。Stable Diffusion v1.4 微调只给定性图，并记录 `w=2` 失败，不能由小数据定量结果推断其他采样器、模型和质量标准。

### [Self-Influence Guided Data Reweighting for Language Model Pre-training](https://arxiv.org/abs/2311.00913v1)

[v1 §5–6](https://arxiv.org/html/2311.00913v1) 从部分层的 microbatch 梯度范数构造相对权重，按训练阶段换温度方向；不离线删文档，也不把分数解释成独立于模型的真实数据质量。§6.2 的 200K 步短跑与主实验不同，§6.3 表 5 同步数的 mT5-base 两段权重在 TyDi QA 零样本从 49.09 降到 46.47，translate-train 则从 52.75 升至 56.90。范数求取、语料任务差异和每步计算均影响正负；不证明同墙钟优于均匀或离线筛选，也不把两段换向经验移植到任意 checkpoint 或 corpus。

### [AWEQ: Post-Training Quantization with Activation-Weight Equalization for Large Language Models](https://arxiv.org/abs/2311.01305v1)

[v1 §3.2–3.3](https://arxiv.org/html/2311.01305v1)的反向通道缩放与已有均衡思路重叠；新增论点限于比较在不同底座上扣除用 The Pile 校准的平均权重误差项。§4 表 4 在 OPT-175B W8A8（A800 80GB）单加 BC 的 ARC-e 从 48.26% 到 48.22%，在已有均衡时再加 BC 从 70.02% 到 70.29%。大部分增益来自均衡，未量化小差异显著性；统计平均偏差不消除逐例或激活量化误差。W8A8 基线不是同协议 SmoothQuant，权重低 bit 在另表；不由准确率表证明实际执行无成本、线上吞吐或同模型/同质量制品可替换。

### [GPT-4V(ision) as a Generalist Evaluator for Vision-Language Tasks](https://arxiv.org/abs/2311.01361v1)

[v1 §2/§5](https://arxiv.org/html/2311.01361v1)分绝对评分与成对选择，用同一对输出交换位置验单例。表 7 的 image-to-text 100 项 92% 交换一致，text-to-image 70 项只报 51.5%；均衡的总体位置偏好不能替逐例稳定，两个任务不共享样本来源或生成基线，百分比也不反推裁判原始票数。作者案例显示细节清晰度与专业知识仍会影响评分；没有全量人工真值或跨 judge 通用一致性。将交换一致性作为独立验收量，不能用同一个视觉 judge 同时生成和验收真值。

### [QUIK v2: 低比特 prefill 的运行边界与下投影消融](https://arxiv.org/abs/2310.09259v2)

[v1](https://arxiv.org/html/2310.09259v1)已保留离群列的高精分流；[v2 §4.2](https://arxiv.org/html/2310.09259v2#S4.SS2) 的增量是 PyTorch 1.13、CUDA 11.8、RTX3090 条件下的 prefill 单 batch 2048 tokens，拆出峰值显存与其它算子/转换开销。图 9 的 Falcon-180B 无法在同机装入全 FP16：作者报量化全模型 542 token/s，但是速度比分母由 FP16 单 Transformer block 估算，不是同机双全模实测。§4.3 表 7 的 LLaMA2-70B 把 down-projection 从混精 8 bit 改成 4 bit，WikiText2 PPL 从 3.74 到 6.91（FP16 3.20），说明不能用单一 bit 标签决定质量；表 8 则改变模型其余 outlier 数及对应层的数量，不能混为同一消融。两张表不测逐 token decode 或服务 SLO，量化边界用作现有 Ch49 的历史实例，不改共享书稿。

### [Reproducing HumanEval scores（公开复跑）](https://github.com/deepseek-ai/DeepSeek-Coder/issues/5)

首帖于 `2023-11-02T19:14:26Z` 创建，列厂方所报的 33B Base HumanEval pass@1 56.1% 与发帖者用默认 HumanEval 提示、BF16、贪心重生成的 51.2%。发帖者随后同时更换提示和清理方式；[另一位复跑者](https://github.com/deepseek-ai/DeepSeek-Coder/issues/5#issuecomment-1792079352)以 FP32、batch 1、生成上限 650、`do_sample=false` 报 53.6585%，仍未锁权重 revision，不能把配置中 temperature 字段解释为采样因果。只采用这一比较边界：权重、生成与后处理须分别冻结，否则重生成分数不可直接比较。不能据此归因单个参数、判定模型质量或称厂方亲自复跑。[发帖者对厂方既有输出的复评分](https://github.com/deepseek-ai/DeepSeek-Coder/issues/5#issuecomment-1793036761)在 BJT 11-04，既非本窗，也不是按相同协议重新生成。本文未运行评测。

### [ChatGLM3 PR #151：兼容 openai function call 接口](https://github.com/zai-org/ChatGLM3/pull/151)

GitHub PR 创建于 `2023-11-03T05:00:52Z`。[独立二批回执](../_sources/daily-20231104/CALIBRATION.md#独立二批两个项目公开事件)核到开帖 head `e8c0639a`，其首父为 `0ea4b117`。二者提交时钟分别为 `04:59:27Z`、`04:59:12Z`；父提交已在开帖树内，不是开帖后的修订或第二次公开。[开帖 base→head 差分](https://github.com/zai-org/ChatGLM3/compare/111787e743dbbdd47b499bd2ad5572146f9d99e1...e8c0639aa73bc5307a50eadf1e3a2e63ad5cc3d0.diff)只用来区分模型消息和传输层的结构化返回，不证明完整兼容、实际发布、运行验收或权限隔离。合并至 `dev` 在 BJT 11-04。

### [WTaG：分开评价指导触发与内容](https://arxiv.org/abs/2311.00738v1)

[v1 §6.2、Fig. 5(c)/7](https://arxiv.org/html/2311.00738v1) 的三条触发路径在判断何时开口时接近随机；内容评价却固定在真人教师已开口的时点，并不把该次真人话语输入模型。6 段录像的 936 个时间点各由两人评，helpfulness/annoyance 的 Cohen κ 为 .14/.02。分开报告触发失误和条件内容质量；时间点不是独立用户，也不是能取代真人的端到端对照。

### [DataSculpt：弱标签函数过滤](https://arxiv.org/abs/2311.00739v1)

[v1 §§3.3–3.5、Table 6](https://arxiv.org/html/2311.00739v1) 用已标注验证样本挑选 ICL 示例并估计标签函数准确率，部分示例还需人工标注。去掉准确率门或冗余门都会增加覆盖，前者却经常让下游结果变差，后者随任务而变。把覆盖、弱标签质量和模型效用分别验收；这里只采用通用非生医分类，不称免标注或移植到其他域。

### [Training Dynamics of Contextual N-Grams in Language Models](https://arxiv.org/abs/2311.00863v1)

[v1 的训练轨迹与消融](https://arxiv.org/html/2311.00863v1) 在 Pythia-70M 追同一德语神经元，ckpt 13 的探测 F1 为 .90，但均值消融对德语损失在 ckpt 20 只影响约 .4%，到 ckpt 100 才超过 10%。所选 n-gram 的损失影响是另一个对照，ckpt 30 前近乎没有。结构可被读出不等已经承担实质功能；时间相邻不归因 warm-up，也不能外推其他单位、层或模型。

### [Gaussian Mixture Solvers for Diffusion Models](https://arxiv.org/abs/2311.00941v1)

[v1 §3、附录 D.1/E.6/E.9](https://arxiv.org/html/2311.00941v1) 以估计的前三阶矩拟合少步时的非高斯反向转移，额外高阶矩网络与每步混合拟合都有成本。附录 D.1 表 2 的 8-Gaussian 期望对数似然越大越好：K=10 时 GMS .0035 低于 SN-DDPM .0661，K=5 时高于基线（−.6304 对 −.7885），直接收窄作者的概括。E.9 的 CIFAR-10 近似预算比较另给基线约 10% 更多步数并画单批时间，不是此 toy 对照的等墙钟复验，也不包括额外模型训练或证明适用所有逆过程。

### [DistilWhisper：语言专用专家与蒸馏](https://arxiv.org/abs/2311.01070v1)

[v1 §5 Table 2](https://arxiv.org/html/2311.01070v1) 的相同 3K 语句、Whisper-small 对照中，语言专家加教师后 FLEURS 三语平均 WER 20.4→20.1，但泰米尔语 25.4→25.7。10K/28K 的不同训练人口和增参不算相同预算，不推吞吐。Naver 的同论文 [ICASSP 2024 正式条目](https://europe.naverlabs.com/research/publications/distilwhisper-efficient-distillation-of-multi-task-speech-models-via-language-specific-experts/)不同于 Hugging Face 同名工作；9 月投稿记载不是窗前公开。

### [QA 一致性与正确性预测](https://arxiv.org/abs/2311.01152v1)

[v1 §4 Tables 5–6](https://arxiv.org/html/2311.01152v1) 的值是已标注 PopQA 的 20% 留出上预测回答正确与否的准确率。Flan-UL2 用改写一致性、多次采样置信代理、合用分别为 .886/.892/.902，常猜错误基线 .874；正确先验 >.1 的切片上，合用 .781、基线 .696。留出未证明实体/模板族隔离，多次采样与监督都付费；不解释成回答准确率或跨域校准。

### [CRUSH4SQL：面向真实 Schema 的组合检索](https://arxiv.org/abs/2311.01173v1)

[v1 Tables 2–3](https://arxiv.org/html/2311.01173v1) 的 SpiderUnion 是半合成同一人口，假设 Schema 只引导真实登记列的组合选择，不用于执行。10 列时，相对 Single DPR(OpenAI)，召回 .83 对 .77、同 RESDSQL 执行匹配 .60 对 .53；同 CRUSH 从 30 列增至 100 列，召回 .92→.97 而执行匹配 .64→.62。扩大基准上的候选范围不等改进查询，不能推出权限边界、跨库授权或等预算性能。

### [Factual Consistency：检索输入干预](https://arxiv.org/abs/2311.01307v1)

[v1 §5.2 Table 3](https://arxiv.org/pdf/2311.01307v1#page=7) 固定 Atlas-base，为同一事实的不同问法共享相关输入，一致性 .74→.79 而准确率 .80 不变；无关输入两种设置的准确率均 .42、一致性 .61/.58。控制输入证明两指标可分别变化；不能把跨规模结果说成等 FLOPs，也不能以改写一致性替代真值。这与 #212 用一致性预测回答正确性不同。

### [SDE/ODE 编辑：边缘 KL 的收缩与保持](https://arxiv.org/abs/2311.01410v1)

[v1 §3.2 定理 3.1/3.2、附录 D.1](https://arxiv.org/html/2311.01410v1) 的对象是两个不同初值分布。在同一反向 SDE、共享漂移与扩散且满足密度正则性时，两分布的边缘 KL 在反向演化中按扩散系数平方加权的相对 Fisher 项衰减；对同一个可逆确定性 ODE 流则保持。证明在密度演化中把共享漂移项相消，扩散才产生耗散；不是拿一条 SDE 与一条 ODE 的边缘直接求 KL。表 2 的小掩膜 25 步修补 FID 是 DDPM 5.18、DDIM 5.84；两个求解器和掩膜设置不是只改噪声的对照，连续定理不承诺任意有限步、学得漂移下的保真度。主会话已报 Ch24 覆盖，本稿不再写书；当前检出尚无法给同一 KL 命题的具体段落。

### [Implicit Chain of Thought Reasoning via Knowledge Distillation](https://arxiv.org/abs/2311.01460v1)

[v1 §§3/5 Table 3](https://arxiv.org/html/2311.01460v1) 将显式推理的中间表示用于层级蒸馏，推理输出不再需要同样的显式轨迹。同 GPT-2 Medium 的 5×5 乘法无/隐式/显式准确率 .02/.96/1.00、batch 1 相对吞吐 1/.73/.14；换 GSM8K-Aug 为 .17/.22/.44。教师、蒸馏训练和模型质量均未配平，不把乘法数字转成等准确率提速或过程可解释性。

### [E3 TTS：直接波形扩散的单说话人定量评价](https://arxiv.org/abs/2311.00945v1)

8 月 12 日公开推送的[固定演示页](https://raw.githubusercontent.com/e3tts/e3tts.github.io/97c73911ed65c6bcf6f2330a28d6812e39da25b0/index.html)已讲迭代精炼波形并给试听；同树的架构 PDF 未见这组 MOS。[v1 §4 表 2](https://arxiv.org/html/2311.00945v1#S4.T2)才是本次采用点：专有美式英语单说话人评测约 600 样本，E3 用 1000 步 DDPM，听感自然度 4.24±0.06，高于直接生成的 Wave-Tacotron 4.07±0.06、低于两阶段 Tacotron+WaveRNN 4.36±0.05。评测人口较窄，子词和字符前端不同，因此不能把差值归因于是否有独立声码器，也不能推出等时延、端到端省费或多声线质量；§5 表 4 的抽样次数不是这里的生成步数。本稿未试听或重跑评测，只报告本窗定量表。

### [FreeStyleTTS：以描述检索标注风格参考](https://arxiv.org/abs/2311.01260v1)

[v1 §§2.2、3.3–3.4](https://arxiv.org/html/2311.01260v1#S3.SS3)把风格描述映射到已经标注的声学参考。表 3 的 60 条未见风格描述中，同一参考编码器配随机参考为 2.75±0.12 RMOS，配 LLM 检索参考为 3.33±0.13；无风格模型 2.70±0.12 是另一基线。Fig. 3 含标注量与选择器判断；表 4 的 66.7% 是隐式风格偏好，不能替表 2 的自然度。只采固定普通话语料和选择器的局部比较，仍付标注与检索费用，不推多语言、任意新风格、相同标注预算或净提速。

### [PPI++：带人工残差的预测代理调权](https://arxiv.org/abs/2311.01453v1)

[v1 §2.2、§6、§7.1](https://arxiv.org/html/2311.01453v1#S7.SS1)区别于固定权重的旧 PPI：均值例仍保留人工样本均值以及配对与无标签两组的预测差量，权重由配对协方差与样本比例决定；0 是纯人工，1 是固定 PPI。固定权重的恒等式不能证明同数据拟合权重后有限样本无偏。Fig. 1 是 N=10,000、三种人工噪声、100 次、名义 90% 区间的模拟，只比较特定条件下的区间宽度与覆盖。[Ch66「自动 Metric 不必冒充人工判断，也可以用来减少人工样本」](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#自动-metric-不必冒充人工判断也可以用来减少人工样本)已把同人口代理与人工残差分开，并在二元例中说明同 iid 人口、随机缺失、正有限样本比、内部参数和正辨别力下的渐近等价；不据模拟外推跨域、用代理替人工或批准逐例输出，不另写书。

### [SIESTA v3：新增标准长流与细粒度评测](https://arxiv.org/abs/2303.10725v3)

[v2](https://arxiv.org/html/2303.10725v2) 已有 ImageNet 计时和 Places365-LT；[v3 附录 L Tables 10–11](https://arxiv.org/html/2303.10725v3) 真正新增 Places365-Standard 与 CUB-200。Places365-Standard 采用同 SwAV/MobileNetV3-L 初始化、不使用增强、总更新上限 7.21M；作者报同硬件相对 REMIND 4.4×，但回放节奏、学习率和实现未配平。CUB-200 用 42K 更新上限和全缓存，不混成同预算收益或普遍无遗忘。

### [CAMEL v2：新增合成会话训练的代码评测](https://arxiv.org/abs/2303.17760v2)

[v1](https://arxiv.org/html/2303.17760v1) 早有角色方法、没有该评测；[v2 §5.3 Table 3](https://arxiv.org/html/2303.17760v2) 的 HumanEval+ pass@1 为 CAMEL-7B 12.2、Vicuna-7B 9.9、gpt-3.5-turbo 61.7，LLaMA-7B 该栏空缺。基础 HumanEval 的 14.0/10.5 是 CAMEL/LLaMA、不是 HumanEval+。新版角色流程的单答和评审另测，训练语料、调用量、协议不等，不由表归因角色架构，不采危险任务。

### [Online Continual Learning v2：新增近未来评估](https://arxiv.org/abs/2305.09253v2)

比对 [v1](https://arxiv.org/html/2305.09253v1)，[v2 附录 B Fig. 5](https://arxiv.org/html/2305.09253v2#A2) 新增固定特征器、相同评估延迟的 CGLM/CLOC 近未来对照，作者报 5–10% 优势。这降低了相邻标签相关作为全部解释的充分性，不证明未利用相关。附录 C 的 512/2048 同时换骨干，不能单归维度；单独 CPU 计时在特征提取后，不报全链训练费用。

### [UniControl v3：新增共享与多分支参数预算](https://arxiv.org/abs/2305.11147v3)

[v3 Table 1](https://arxiv.org/html/2305.11147v3#S1.T1) 相对 [v2](https://arxiv.org/html/2305.11147v2) 新列约 1.44B/4.32B，双方均含共同的 1065.7M 底座，分支是 361M 对 361M×9。表中 adapter 0.06M 与 Fig. 2/附录 A.1 的约 70K 每任务、共九个不能当同一总数。采用共享对重复分支的结构比较，不采精确 adapter 总量、显存或速度；旧质量表不重收。

### [AVIS v3：新增可分层的视觉问答失败反例](https://arxiv.org/abs/2306.08129v3)

[v3 附录 F Figs. 20–22](https://arxiv.org/html/2306.08129v3#A6) 比 [v2](https://arxiv.org/html/2306.08129v2) 新增三种可区分的定性路径：证据已返回但规划忽略、证据抽取选错、工具本身给错信息。只看检索是否成功不能定位错答；没有人口分母，不推失败率、工具策略改变或主表准确率重测，不复述工作流。

### [VoxPoser v2：更正现实域扰动列汇总](https://arxiv.org/abs/2307.05973v2)

[v1](https://arxiv.org/html/2307.05973v1) 和 [v2](https://arxiv.org/html/2307.05973v2) 现实域 Table 1 的 LLM+Prim. 扰动列五项均为 0/10；总计 v1 误印 14.0%，v2 改成 0.0%。同一基线静态 24.0% 及本法静态/扰动 88.0%/70.0% 不变。只更正表格汇总，不报算法改进、整个总体成功率或设备安全。

### [BDIA v5：新增采样评价人口与步数](https://arxiv.org/abs/2307.10829v5)

[v4](https://arxiv.org/html/2307.10829v4) 已有 BDIA-EDM、EDM 不保证同样可逆的声明和 CIFAR-10 35 NFE 的 1.85→1.79。只收 [v5 Tables 2–3、附录 C](https://arxiv.org/html/2307.10829v5) 新增的 CelebA/40 步、FFHQ/AFHQV2/ImageNet64 等工作点；如 FFHQ 39 NFE FID 2.64→2.54，每设置 50K 图。CIFAR-10、ImageNet64 对应类条件 checkpoint，无文本不等于无条件；NFE 不等墙钟。

### [EMO v3：新增回收指令集的独立对照](https://arxiv.org/abs/2310.04691v3)

[v3 Table 10](https://arxiv.org/html/2310.04691v3) 在 [v2](https://arxiv.org/html/2310.04691v2) 之外新增 Recycled Evol-Instruct-70K 的 MLE/EMO 对照：LLaMA2-7B 76.2→78.8、13B 82.6→84.8，805 条指令，同 text-davinci-003 参照、GPT-4 评审。只计实际两组底模，不将表题的四组补齐，不混旧表 9 或其它 judge；不是目标函数首次公开或人类偏好。

## 5. 缺口与下一步

**可交独立复核**

- **证据与 Books 复核范围：** 已入表 30 项，按 §4 复核其确版证据与采用边界。#270 已在 [Ch44「为什么单请求难以喂满 GPU」](../../../../books/part-05-inference-system/44-decode.md#为什么单请求难以喂满-gpu) 落共用参考常数与越界稳定重算，[Nash 独立写后回执](../_sources/daily-20231104/CALIBRATION.md#ch44-flashdecoding-独立写后复核)已完成，未写入示例阈值、整方案倍数或线上收益保证。#568/#383 复用 Ch49/Ch66 的现有论点；#315 仅需定位 Ch24 已报覆盖的具体段落，不重写。
- **New 排除：** [第三批](../_sources/daily-20231104/CALIBRATION.md#独立三批11-个表外-new)的 #165 仅留非操作性测量排除：同题建库与评价，不是独立效果。只凭与建库隔离的题集、分组覆盖和已答错误统计重开，不保存双用途样例。
- **Cross 定点已办：** [Cross 独立回执](../_sources/daily-20231104/CROSS-CALIBRATION.md#cross-三个具名项)的 #373/#383 已入表；#380 在 [2021 正式稿](https://proceedings.neurips.cc/paper_files/paper/2021/file/f2b4053221961416d47d497814a8064f-Paper.pdf#page=8)已有同机制、Alg. 1 与 Table 1，不重收。其他榜位及主题覆盖不由这三项外推。
- **Replacement 已落实的差额与排除：** [独立第四批](../_sources/daily-20231104/CALIBRATION.md#独立四批8-个重要-replacement)的八项已按确版差额入表；[独立五批](../_sources/daily-20231104/CALIBRATION.md#独立五批代表排除与防御边界)的 #463/#483/#584 维持版本排除，#88 仅保留非操作性防御边界。其余榜位仍按主题和重要修订信号继续，不把两批回执外推成整个分区。

**覆盖待办与外部保留**

- **下一批可独立校准：** [#444 RPRS、#476 TWIST 的确版差额](../_sources/daily-20231104/DISCOVERY.md#第六批之后的作者定点)已提出，不计入现有 30 项。#104 先定点核同题匿名稿的表 2／4 及公开权限，#308 继续核语言现象的评价对照；并行继续未处理的 New 和重要修订。
- [可继续核查的分区和具体榜位](../_sources/daily-20231104/DISCOVERY.md#还能执行的覆盖核查)分别列 New 题摘的去留、Cross 未决主题、Replacement 尚未做确版差分的主题命中，以及两个项目的其他公开事件。以上是剩余工作，不是外部阻塞或已完成覆盖。
- **RoboVQA 隔离：** [8 月公开旧全文、v1 与 workshop 确版差额](../_sources/daily-20231104/DISCOVERY.md#robovqa-公开早稿和具名差额)已经对读。v1 的 854 步、46% 和三种干预场景也见于同题 workshop 稿；只在得到其公开日期/权限、DeepMind 11-01 的同期同版原件，或确切新结果时重开；不计候选或 Books。
- **第六批首公开隔离：** [#92 M3L、#194 LAFT、#244 OTCS 的逐项原件与重开条件](../_sources/daily-20231104/DISCOVERY.md#第六批公开归属保留)见发现记录。分别只接受同对照的历史公开版本及权限记录，或原 arXiv v1 对已知材料可定位、足以改变采用的新差额。三项不计候选、不进 Books，也不把论坛或 CDX 缺件当作候选为零。
- **外部来源恢复：** Anthropic、Meta、Google Research/DeepMind、Qwen、ERNIE、Moonshot、MiniMax、智谱 Research 和 DeepSeek 具名制品的缺件及接受的替代原件见[逐源清单](../_sources/daily-20231104/DISCOVERY.md#只凭指定外部原件重开)。Seed 只在补得第 12 个可识别的带日实体或同范围历史目录时重开。空 CDX、邻窗捕获和现行目录都不证明零；混元维持暂停，不列执行待办。

## 6. 复核

[独立首批](../_sources/daily-20231104/CALIBRATION.md)放行 6 个 v1 与 QUIK v2 并校准代表排除；[独立二批](../_sources/daily-20231104/CALIBRATION.md#独立二批两个项目公开事件)窄准入 #5/#151；[独立三批](../_sources/daily-20231104/CALIBRATION.md#独立三批11-个表外-new)放行 10 个 New，#165 不入；[Cross 独立回执](../_sources/daily-20231104/CROSS-CALIBRATION.md#cross-三个具名项)完成三个定点；[Nash 独立写后回执](../_sources/daily-20231104/CALIBRATION.md#ch44-flashdecoding-独立写后复核)只验实际书稿窄改。[独立第四与五批](../_sources/daily-20231104/CALIBRATION.md#独立四批8-个重要-replacement)完成八个重要修订和四个排除。[独立六批](../_sources/daily-20231104/CALIBRATION.md#独立六批new-余项与同事件新意)放行 #102 的定量表，另三项留归属保留。以上不代表机构覆盖或全日验收；作者未签 §6。
