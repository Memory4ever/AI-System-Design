# Daily Research — 2023-11-04

**规范：** V3
**窗口：** 2023-11-03 ～ 2023-11-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T17:07:19+08:00

## 1. 结论

首批证据集中在三个边界：FlashDecoding++ 用工作区间换更少同步，越界仍须重算；训练混合可帮助 ICL 区分已覆盖的函数族，不自动获得族外组合能力；在 CFG 中将训练对齐实际采样目标可能用额外训练计算换低步数质量，不能直接当实际请求提速。

本稿入表 30 项：7 个首批 arXiv 家族、2 个窄准入项目事件、11 个后续 New、2 个 Cross 及 8 个后批重要 Replacement。第六批只收 E3 TTS 的单说话人定量评价，三项首公开归属留在 §5。#165 仅留非操作性排除，Cross #380 不重复旧稿。FlashDecoding++ 的 Ch44 窄整合已通过独立写后检查。同期原榜的 605 是全 CS 原始分区行数，不是候选总数。

最终 58 个材料家族完成独立复核。TWIST 只收两组确版评价差额，不重新计早稿；QUIK v2 只采新增的显存、时间及运算精度账，旧下投影对照不重计。VideoDreamer 等缺同期确版的线索在 §5 独立保留。Ch24 对连续时间边缘 KL 的限定与 Ch44 对参考尺度及稳定回退的限定，均通过实际书稿的写后复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 完整解析 1,457 项，`pubDate` 换算北京本窗为零 | 已检查 | 仅该 RSS 公告切片 |
| SRC-ANTHROPIC | [官方 Research](https://www.anthropic.com/research)、[峰会发言](https://www.anthropic.com/news/uk-ai-safety-summit)与[东道主测试声明](https://www.gov.uk/government/publications/ai-safety-summit-2023-chairs-statement-safety-testing-2-november/safety-testing-chairs-statement-of-session-outcomes-2-november-2023)定点查模型、可靠性与测试 | 受阻 | 非操作性治理声明没有新增实验；本窗 exact Research CDX 空，未恢复历史目录，不计零 |
| SRC-GOOGLE-AI | [Research 11 月博客](https://research.google/blog/2023/11/)的 [KwikBucks](https://research.google/blog/best-of-both-worlds-achieving-scalability-and-quality-in-text-clustering/)对读 [ICLR 2023 原文](https://openreview.net/pdf?id=p0JSSa1AuV#page=9)；[DeepMind RoboVQA](https://deepmind.google/research/publications/63605/)与同期 arXiv 有日期层级差异 | 受阻 | KwikBucks 的级联和主要图证已在旧论文，无本日新候选；RoboVQA 早稿公开权限和其他 Publications 旧档未恢复 |
| SRC-META-AI | [近窗 Research 实体](https://web.archive.org/web/20231103180658id_/https://ai.meta.com/research/)取到闭合页尾并核六条精选条目；目录捕获为北京时间 11-04 | 受阻 | 仅能确认具名旧内容，缺 11-03 的日期完整 Research/Publication 切片 |
| SRC-QWEN | [官方 Blog](https://qwenlm.github.io/blog/)、[10-31 首发](https://www.alibabacloud.com/en/press-room/alibaba-cloud-launches-tongyi-qianwen-2?_p_lc=1)与[云栖旧站](https://yunqi.aliyun.com/2023/)；本窗行业新闻回指旧大会活动 | 受阻 | Qwen 2.0 不重复；现有公告不能恢复同期 API/模型卡的日期切片 |
| SRC-DEEPSEEK | [项目事件补检](../_sources/daily-20231104/DISCOVERY.md#项目公开事件及档案缺口)：源窗公开 PR 查询为零，release API 空；[HumanEval 公开讨论](https://github.com/deepseek-ai/DeepSeek-Coder/issues/5)保留为评测协议案例，GitHub 6.7B demo 与 HF 33B Space 分开核 | 受阻 | 已读上述项目切片；33B Space 有窗内创建与固定树，缺窗内可公开访问或运行的证据，不重复权重首发 |
| SRC-MOONSHOT | [现行官方 Blog](https://platform.kimi.com/blog)至最早展示 2024-05-29；本窗按长上下文与模型技术补检 | 受阻 | exact CDX 空，需旧官网/官方公告的当窗实体，不用现行下限证零 |
| SRC-TENCENT-HUNYUAN | 用户授权继续暂停 | 受阻 | 本日未恢复、未采集 |
| SRC-ZAI | [项目事件补检](../_sources/daily-20231104/DISCOVERY.md#项目公开事件及档案缺口)：GitHub release API 空，源窗单页五个 PR 都已作局部处置；#151 只采开帖的公开接口提案 | 受阻 | #151 次日合并不回填；#153 仅文档转介；官方 Research 同期实体仍缺 |
| SRC-BYTEDANCE-SEED | [当前 2023 接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)的 US 切片用 `count=5/20/50` 与正逆序交叉核得同 11 项，北京时间无 11-03 | 受阻 | 当前切片已查完；[旧计数与同期档案限制](../_sources/daily-20231104/DISCOVERY.md#seed-计数复核)尚不能绑定到特定缺项，不据当前集合证明历史为零 |
| SRC-BAIDU-ERNIE | [技术 Blog](https://ernie.baidu.com/blog/zh/)和[官方年报历史回顾](https://ir.baidu.com/static-files/cd96c440-1fbc-4346-9d47-4248b2ef77c0#page=93)，核 11-03 的订阅报道实际回指 11-01 | 受阻 | 订阅开放不是模型新版本，本窗仍缺同期技术目录或 API 更新原件 |
| SRC-XIAOMI-MIMO | [官方 MiMo 仓](https://github.com/XiaomiMiMo/MiMo)首批模型技术原件为 2025 | 不适用 | 不外推到 2023 其他小米研究 |
| SRC-MINIMAX | [英文 Research](https://www.minimax.io/blog)与[中文入口](https://www.minimaxi.com/blog)按生成、训练和模型技术补查；中文旧入口不可读，exact CDX 空 | 受阻 | 2024 Partner Day 原件不倒填；仍缺同期中文目录及可核发布正文 |
| SRC-ARXIV | [窗尾同期原榜](https://web.archive.org/web/20231103153506id_/https://arxiv.org/list/cs/new)显示 `announced Fri, 3 Nov 23`、单页 605；New #1–346、Cross #347–383、Replacement #384–605；12 类主题补检及末批 34 个具名榜位的作者处置已做 | 受阻 | [本批实际停止与复核范围](../_sources/daily-20231104/DISCOVERY.md#末批作者审阅和独立复核范围)；仍有具名首公开档件，保留 §5，不声称全量覆盖 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FlashDecoding++: Faster Large Language Model Inference on GPUs](https://arxiv.org/abs/2311.01282v1) | 2023-11-03 | 交换分段同步与数值范围/回退，并按 shape 区间选择 GEMV/GEMM；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-DECODE` [Ch44「为什么单请求难以喂满 GPU」](../../../../books/part-05-inference-system/44-decode.md#为什么单请求难以喂满-gpu)，保留稳定重算和净成本验收 |
| [Pretraining Data Mixtures Enable Narrow Model Selection Capabilities in Transformer Models](https://arxiv.org/abs/2311.00871v1) | 2023-11-03 | 用受控训练混合分离家族选择和族外组合泛化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控行为现象不证明真实序列模型内部选择机制 |
| [Bridging the Gap: Addressing Discrepancies in Diffusion Model Training for Classifier-Free Guidance](https://arxiv.org/abs/2311.00938v1) | 2023-11-03 | 以训练时联合两分支换低采样步质量，区分训练预算与采样效率；2 + 2 + 2 = 6 | 标准完成 | 仅报告：CIFAR-10/DDIM 转移不足、定性模型反例及未知等费用 |
| [Self-Influence Guided Data Reweighting for Language Model Pre-training](https://arxiv.org/abs/2311.00913v1) | 2023-11-03 | 以在线 microbatch 信号重权替代一次性离线筛选，并用温度切换显示不同下游方向；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖当前模型与所测语料，权重不等稳定数据质量 |
| [AWEQ: Post-Training Quantization with Activation-Weight Equalization for Large Language Models](https://arxiv.org/abs/2311.01305v1) | 2023-11-03 | 把校准均值偏差修正在有/无通道均衡条件中交叉比较；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只收组合增量，不重收通道缩放或推断 kernel/服务收益 |
| [GPT-4V(ision) as a Generalist Evaluator for Vision-Language Tasks](https://arxiv.org/abs/2311.01361v1) | 2023-11-03 | 把人评协议、交换后逐例稳定性与平均方向性偏差分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不同任务的人口不同，不作可移植自动放行标准 |
| [QUIK v2: 低比特 prefill 的显存、时间与运算精度](https://arxiv.org/abs/2310.09259v2) | 2023-11-03 | 重要修订 v2：新增实测峰值显存、端到端时间拆分和线性层运算精度分布；下投影精度对照为旧表重列，不重复评分 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 从表示压缩到可执行路径](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从表示压缩到可执行路径)已经分开未量化算子、转换费用与真实全链测量 |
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
| [SDE/ODE 编辑：边缘 KL 的收缩与保持](https://arxiv.org/abs/2311.01410v1) | 2023-11-03 | 区分两种共享演化下的初值偏差传播；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)已落实连续时间的边缘 KL 与有限步误差分责，通过独立写后复核 |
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
| [ZEETAD v1：定位与开放类别读出](https://arxiv.org/abs/2311.00729v1) | 2023-11-03 | 将时间定位与文本类别读出分开，直接对照两路共享表征；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定数据与切分，不授通用 VLM 迁移 |
| [SDFT v1：小样本微调的教师权重](https://arxiv.org/abs/2311.01018v1) | 2023-11-03 | 按噪声阶段调源模型教师信号，比较小样本适配的整体画质；2 + 1 + 2 = 5 | 标准完成 | 仅报告：没有按属性验收无遗忘，也未配平教师求值 |
| [Infusion v1：单视频内部扩散](https://arxiv.org/abs/2311.01090v1) | 2023-11-03 | 复用单视频内部观察，并比较扩散区间分治与共享更新；2 + 1 + 2 = 5 | 标准完成 | 仅报告：动态纹理的局部对照，逐视频训练成本保留 |
| [Visuotactile v1：示教修正与部署观测分责](https://arxiv.org/abs/2311.01248v1) | 2023-11-03 | 在相同触觉与模式配置下区分训练示教修正和部署观测，隔离局部消融；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定实机任务与评测，不授部署安全 |
| [Disfluency v1：WER 与非流利帧错](https://arxiv.org/abs/2311.00867v1) | 2023-11-03 | 相同总体 WER 掩盖不同非流利帧误差，支持声学与转写分开验收；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 角色、意图与说话者状态](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#角色意图与说话者状态) |
| [RPRS v2：新增法律检索的时间切片](https://arxiv.org/abs/2303.01200v2) | 2023-11-03 | 重要修订：新增 COLIEE 2020/2022 证据及频率修正的局部工作点；不重复评分 | 深入完成 | 仅报告：同候选集局部重排，不是生产 RAG 速度 |
| [ParroT v5：新增扩规模与提示反例](https://arxiv.org/abs/2304.02426v5) | 2023-11-03 | 重要修订：新增 BLOOMZ 两规模及 WMT22 提示反例；不重复评分 | 深入完成 | 仅报告：不归因训练规模或通用错误提示 |
| [Bridge3D v3：新增同架构的模态消融](https://arxiv.org/abs/2305.08776v3) | 2023-11-03 | 重要修订：新增模态选择与两分支合用对照；不重复评分 | 深入完成 | 仅报告：局部室内场景评测，不改 Ch23 机制 |
| [Socratic Questioning v2：新增推理预算对照](https://arxiv.org/abs/2305.14999v2) | 2023-11-03 | 重要修订：新增跨轮调用与时间口径；不重复评分 | 深入完成 | 仅报告：非等正确率、非同请求预算 |
| [Self-Supervised Image Captioning v2：新增同图人评](https://arxiv.org/abs/2306.15111v2) | 2023-11-03 | 重要修订：新增独特性与信息度的同图比较；不重复评分 | 深入完成 | 仅报告：偏好不能替事实、评审一致性或等成本 |
| [Meta-Reasoning v2：新增失败分责表](https://arxiv.org/abs/2306.17820v2) | 2023-11-03 | 重要修订：拆方法错误率及失败内归因占比；不重复评分 | 深入完成 | 仅报告：局部诊断，不建立通用规划机制 |
| [Incremental Robot Behaviors v2：新增示例预算](https://arxiv.org/abs/2309.04316v2) | 2023-11-03 | 重要修订：长程模拟对照中示例预算与成功率不单调；不重复评分 | 深入完成 | 仅报告：小样本模拟，不等真实执行或安全验证 |
| [TWIST v2：新增 13B 口语对照与转写评价](https://arxiv.org/abs/2305.13009v2) | 2023-11-03 | 重要修订：细粒度结尾辨别和话题连贯分报，另加校准多样性后的转写代理；不重复评分 | 深入完成 | 仅报告：作者评价工作点，不改 Ch23/Ch24 |
| [Mahalanobis-Aware Training v1：分布外拒判与干净域代价](https://arxiv.org/abs/2311.00808v1) | 2023-11-03 | 训练目标匹配密度读出，远域收益并不等近域收益；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#ood-sensor-要把-representation-与-detector-分账) |
| [In-Context Prompt Editing v1：音频提示的近邻示例](https://arxiv.org/abs/2311.00895v1) | 2023-11-03 | 固定生成器时，增加相似示例改善部分代理但不单调改善人评；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单一生成器的示例预算与评分反例 |
| [On the Open Prompt Challenge v1：音频反馈改写](https://arxiv.org/abs/2311.00897v1) | 2023-11-03 | 音文反馈训练改写器，开放提示及专家提示的偏好反向；2 + 1 + 2 = 5 | 标准完成 | 仅报告：所测提示人口的训练反馈收益与反侧 |
| [ViLaIn v1：格式、有计划与语义一致分验](https://arxiv.org/abs/2311.00967v1) | 2023-11-03 | 离线问题描述即使能产生有效计划，也可能对应错场景；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#模型整合改变学习接口不消除执行接口) |
| [COPAL-ID v1：原生测评与翻译测评](https://arxiv.org/abs/2311.01012v1) | 2023-11-03 | 同模型五样例读数随构题与语言变体而变，不能用翻译题替原生题；2 + 1 + 2 = 5 | 标准完成 | 仅报告：现有 Ch66 多语口径下的雅加达工作点 |
| [DLTPP v1：固定事件数的联合去噪](https://arxiv.org/abs/2311.01033v1) | 2023-11-03 | 以事件数而非时间窗为预测边界，时间与类别分开映射；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有类型的固定计数预测，不改变通用生成架构选择 |
| [CMTA v1：步内软混合与专家区别](https://arxiv.org/abs/2311.01075v1) | 2023-11-03 | 用同一任务内的状态历史调整模块组合并测试表示对比损失；2 + 1 + 2 = 5 | 标准完成 | 仅报告：密集软混合的模拟对照，不改 Ch21 稀疏执行结论 |
| [Continual Learning under Language Shift v1：旧语保留取决于训练路径](https://arxiv.org/abs/2311.01200v1) | 2023-11-03 | 共享旧语起点、分别交换后续两语，旧域损失可跨过初始基线；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#continual-pretraining-可以减少-replay但不能宣称消除遗忘) |
| [Scattering Vision Transformer v1：不同频带用不同混合](https://arxiv.org/abs/2311.01310v1) | 2023-11-03 | 分频混合的分类质量与算量不同步，分解可逆与截断分验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定视觉主干的消融，不替 Ch23 的通用表示验收 |
| [Distilling OOD Robustness v1：自然漂移与干净域分验](https://arxiv.org/abs/2311.01441v1) | 2023-11-03 | 视觉蒸馏配方的干净与自然漂移排名不同，合成漂移也不能代测；2 + 1 + 2 = 5 | 深入完成 | 仅报告：作者所测评价集的防御反例，不采攻击步骤 |
| [TopicGPT v1：主题生成、精炼与指派分验](https://arxiv.org/abs/2311.01449v1) | 2023-11-03 | 比较相同主题数下对人工标签的一致性，并将运行稳定性另验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：语料分析工作点，不扩成 Ch76 检索或引用保证 |
| [RainProof v2：追加 BLOOMZ 语言偏移反例](https://arxiv.org/abs/2212.09171v2) | 2023-11-03 | 重要修订：相同生成器下，复杂无参考检测未优于简单分数；不重复评分 | 深入完成 | 仅报告：有无参考人口为不同评测权限，不改 Ch66 |
| [Efficient Feature Distillation v4：新增区域候选召回证据](https://arxiv.org/abs/2303.12145v4) | 2023-11-03 | 重要修订：按新旧类与候选额度分报首阶段召回，明确训练可见性；不重复评分 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#区域标识与多种输出消费者) |
| [Physion++ v2：新增样本预算和显式读出消融](https://arxiv.org/abs/2306.15668v2) | 2023-11-03 | 重要修订：将加训练样本和加属性读出分别测；不重复评分 | 深入完成 | 仅报告：少量预测模型的诊断，不把负结果升级为模型内部无物性 |
| [Meaning Representations v2：语义相似度基线行改动](https://arxiv.org/abs/2310.18348v2) | 2023-11-03 | 重要修订：确版基线均值修正改变原来两方法的排序；不重复评分 | 深入完成 | 仅报告：表 7 基线纠错，不改 Ch12 通用读出边界 |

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

### [QUIK v2: 低比特 prefill 的显存、时间与运算精度](https://arxiv.org/abs/2310.09259v2)

[v1 表 1](https://arxiv.org/html/2310.09259v1#S3.T1)与[附录 A 表 4](https://arxiv.org/html/2310.09259v1#A1.T4)已给 LLaMA2-70B 的 WikiText2 PPL：下投影 W4A4 为 6.91，W8A8 停用权重 clipping 为 3.87，启用为 3.74（FP16 3.20）。[v2 表 7](https://arxiv.org/html/2310.09259v2#S4.T7)重列 6.91 与 3.74，不是新消融；这两行同时改变精度和 clipping，不能把全部差额归功于 8 bit。[表 8](https://arxiv.org/html/2310.09259v2#S4.T8)把其他线性层与下投影的离群列一起从 128/448 调到 1024/3584，对应 PPL 3.80→3.62；只保留可明读的计数配对，不当单变量或已证新实验。

实质增量在 RTX 3090、PyTorch 1.13、CUDA 11.8 的测量范围：[表 6](https://arxiv.org/html/2310.09259v2#S4.T6)给 LLaMA2-70B 基线/QUIK-8B/QUIK-4B 的端到端峰值 147.1/99.3/49.1 GB，含随层变化的辅助缓冲，不是纯权重大小，也未单列缓冲量；[图 8 右](https://arxiv.org/html/2310.09259v2#S4.F8)在 8 张 RTX 3090 上拆分端到端 MatMul、量化转换及其余算子用时，不同于 [v1 图 3](https://arxiv.org/html/2310.09259v1#S2.F3)按矩阵形状的拆分。[图 11](https://arxiv.org/html/2310.09259v2#S4.F11)在 2048 序列、其他层 256/下投影 896 个离群列下，LLaMA2-70B 线性层约 70% 运算用 INT4、27% 用 INT8；这不是端到端时间份额。单 batch 2048 tokens 的 [图 9](https://arxiv.org/html/2310.09259v2#S4.F9)只测 prefill：Falcon-180B 的 542 token/s 是量化全模型，FP16 分母按单 Transformer block 估算，不是同机双全模实测。以上不证明 decode 或服务 SLO；Ch49 已有覆盖，不改书稿。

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

[v1 §3.2 定理 3.1/3.2、附录 D.1](https://arxiv.org/html/2311.01410v1) 的对象是两个不同初值分布。在同一反向 SDE、共享漂移与扩散且满足密度正则性时，两分布的边缘 KL 在反向演化中按扩散系数平方加权的相对 Fisher 项不增，积分为正时才严格下降；对同一个可逆确定性 ODE 流则保持。证明在密度演化中把共享漂移项相消，扩散才产生耗散；不是拿一条 SDE 与一条 ODE 的边缘直接求 KL。表 2 的小掩膜 25 步修补 FID 是 DDPM 5.18、DDIM 5.84；两个求解器和掩膜设置不是只改噪声的对照，连续定理不承诺任意有限步、学得漂移下的保真度。Ch24 已有 TV 平滑与有限步误差的区分，不能替代这个 KL 基线；[具体差额与采用边界](../_sources/daily-20231104/DISCOVERY.md#books-交接315-不是已覆盖)已用于 Ch24 写前核验并落实，独立写后见 §6。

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

### [ZEETAD v1：定位与开放类别读出](https://arxiv.org/abs/2311.00729v1)

[v1 §§3.2–3.4、4.4 表 2–3](https://arxiv.org/html/2311.00729v1#S4.SS4)在 THUMOS14 的 75/25 类别切分，I3D 定位 + CLIP 分类、CLIP/CLIP、I3D/I3D 的 **AVG mAP** 分别为 43.2/29.7/31.5；不要把 AVG 当固定 IoU 的值。另一个 50/50 切分只调文字提示的 AVG 24.7，低于未适配 27.1。训练仍依已见动作及标注，不归因于同参数、同预算的单一分支替换，也不外推为通用 VLM 能力。Ch23 只保留表征与时间读口分工，此项仅报告。

### [SDFT v1：小样本微调的教师权重](https://arxiv.org/abs/2311.01018v1)

[v1 表 4](https://arxiv.org/html/2311.01018v1#S4.SS5)用冻结源模型为有噪的目标域样本提供教师信号，改变噪声阶段权重。Constant、Min-SNR-5、作者权重的 FID 为 45.21/44.75/35.11，LPIPS 为 .494/.476/.460。既有源模型和额外求值仍计成本；只据该评估报告工作点，不证明每个未见属性都不遗忘或跨目标域全胜，不改 Ch24。

### [Infusion v1：单视频内部扩散](https://arxiv.org/abs/2311.01090v1)

[v1 §§3.2–3.3、4.5–4.6](https://arxiv.org/html/2311.01090v1#S4)以单视频内部重复为训练人口。表 2 动态纹理训练时间按作者配平，区间训练相对基线 PSNR 29.54→30.27 dB、VFID 82→54；局部卷积对长期依赖和未露出区域仍会失败。逐视频制备和训练并未省去，不把所测时间外推整个视频服务或基础模型。

### [Visuotactile v1：示教修正与部署观测分责](https://arxiv.org/abs/2311.01248v1)

[v1 §IV-C、图 6、§V](https://arxiv.org/html/2311.01248v1#S4.SS3)同触觉/模式切换及相机条件下，有/无力匹配的总体成功均值 .96/.33（各 120 次）；无 STS 的 WR 不是这一成对比较。限定为同批示教与固定任务的对照，凝胶磨损、扰动和场地适配仍影响。此项只留 Ch26 的示教和部署观测分工，不采用真实机器人安全结论或操作配方。

### [Disfluency v1：WER 与非流利帧错](https://arxiv.org/abs/2311.00867v1)

[v1 表 II／V](https://arxiv.org/html/2311.00867v1#S5)只采用一般 Switchboard 对话。两个微调 ASR 总体 WER 都是 .08，非流利帧错误 FER-D 为 WavLM .66、Whisper .36；第一评价切片的 ASR-only、声学-only、融合未加权 F1 为 .35/.45/.52，第二切片为 .44/.45/.48。不同人口/融合器不是单独操纵对齐质量，不能作无转录通用替代或临床评价。Ch23 已明确词级误差不能替对停顿、重复和声学原证的验收。

### [RPRS v2：新增法律检索的时间切片](https://arxiv.org/abs/2303.01200v2)

[v1](https://arxiv.org/html/2303.01200v1)已有双编码句级匹配及频率/长度修正；[v2 §7.6 表 9–10](https://arxiv.org/html/2303.01200v2)新增 COLIEE 2020/2022。表 10 的同一 BM25+KLI 首阶段和 Legal SBERT-TSDAE 重排器，去/有频率的 F1 为 .3900/.4120；异法的 Siat 召回 .4782 高于 RPRS 的 .3904，表 9 也有 precision 反侧。只收新年份与工作点，不给候选召回上限以外的收益或生产链延迟断言。

### [ParroT v5：新增扩规模与提示反例](https://arxiv.org/abs/2304.02426v5)

[v4](https://arxiv.org/html/2304.02426v4)已有提示失败例和训练方法；[v5 §4.2 表 4](https://arxiv.org/html/2304.02426v5#S4.T4)扩至 BLOOMZ 两规模与 WMT22。560m 英译德在加 no-error 提示后 BLEU 13.3→12.8、COMET 57.7→56.8，另有不同语言对的反向表现。不把跨模型和基座的评价历史差异当同训练对照，不改 Ch29。

### [Bridge3D v3：新增同架构的模态消融](https://arxiv.org/abs/2305.08776v3)

[v3 §4.3 表 4–6](https://arxiv.org/html/2305.08776v3#S4.T4)相较 [v2](https://arxiv.org/html/2305.08776v2)增加同架构下的 ScanNet AP50：无图文两路、仅文本、仅图、合用分别为 37.9/42.5/43.3/44.2。表 6 有两路一起接入检测器，不能把它归为单模块收益；旧 mask 表改过口径，也不能拼成同组重跑。只报告有限室内 3D 工作点。

### [Socratic Questioning v2：新增推理预算对照](https://arxiv.org/abs/2305.14999v2)

[v1](https://arxiv.org/html/2305.14999v1)已有递归方法与无图像对照。[v2 附录 H 表 8](https://arxiv.org/html/2305.14999v2#A8.T8)新增作者测量：两轮至三轮平均调用 9.22→18.7，单样本 34.15→53.65 秒；SC-CoT 的 20 次、67.09 秒是另一策略。不是固定实际预算、等正确率或网络时延基线，不采用自主执行路径。

### [Self-Supervised Image Captioning v2：新增同图人评](https://arxiv.org/abs/2306.15111v2)

[v1 §4.3](https://arxiv.org/html/2306.15111v1#S4.SS3)以示例推断人偏好；[v2 §3.4](https://arxiv.org/html/2306.15111v2#S3.SS4)对 1,000 张 COCO 图、五名评审，不披露系统身份，与 Oscar 做同图对比，独特性和信息度偏好 58.6%／69.2%。未给逐人分母、评审一致性或错物体真值对照，不从偏好代答事实真实性。

### [Meta-Reasoning v2：新增失败分责表](https://arxiv.org/abs/2306.17820v2)

[v1 §5](https://arxiv.org/html/2306.17820v1#S5)已有实例错误分析；[v2 §4.1 表 4](https://arxiv.org/html/2306.17820v2#S4.T4)新增分母明确的失败整理。MultiArith 的方法错误率 5.5%，失败中 84.8% 归到语义分解，不是全题的 84.8%；Letter 错误率 14.0%，失败中归入符号项为 0%。只报告作者标签下的局部诊断，不承诺迁移到任意协议或结构化符号总是更优。

### [Incremental Robot Behaviors v2：新增示例预算](https://arxiv.org/abs/2309.04316v2)

[v1](https://arxiv.org/html/2309.04316v1)已有长程退步。[v2 附录 A 表 II](https://arxiv.org/html/2309.04316v2#A0.T2)新增同 GPT-3.5 的示例预算：各 15 个指令的 Structured 任务，`k=4/8/全量` 为 93/93/80%；Long-Horizon 为 47/27/47%。这些是模拟列，不能与 SayCan 的 plan/execute 列拼成同口径真机比较；不采用自主执行路径。

### [TWIST v2：新增 13B 口语对照与转写评价](https://arxiv.org/abs/2305.13009v2)

[v2 §3.3、表 4](https://arxiv.org/html/2305.13009v2#S4.T4)中，同表 7B→13B 的 SSC 准确率为 55.3%→55.4%，TSC 为 74.1%→76.4%。两列都是单说话人 TTS 合成语音；SSC 用原干扰结尾，TSC 的 T 指 Topic，负例结尾随机抽取。v1 已定义两种任务，其表 4 的独立文本基线不与这两列比较；这里不把两种增幅外推为等训练预算的规模因果或真实对话能力。[v2 A.2 表 5](https://arxiv.org/html/2305.13009v2#A1.T5)另测 25 Hz、OPT 1.3B 的冷启动→文本初始化：Whisper small 转写经 LLaMA-7B 评分，text-PPL 为 67.68→47.8，温度校准后 auto-BLEU 均为 0.29。[v1 A.2](https://arxiv.org/html/2305.13009v1#A1.SS2)只测 tokenizer 重合成 WER，不含此续写对照。转写代理不等于口语结尾准确率、听感或原声理解，不与表 4 合算；两组均为局部评价边界，只留报告。

### [Mahalanobis-Aware Training v1：分布外拒判与干净域代价](https://arxiv.org/abs/2311.00808v1)

[Methods、Results 与表 1](https://arxiv.org/html/2311.00808v1#Sx2)用类均值和共享协方差构造辅分类目标，结合原分类损失训练表示；小 batch 用协方差收缩及滑动统计，部署仍读 RMD。CIFAR-10 的 ResNet18 与 RMD 基线相比，far-OOD 的 FPR95（检出率 95% 处误报率）36.58%→17.79%，near-OOD 的 CIFAR-100 是 51.54%→49.53%；干净准确率 95.2%→94.7%。训练增加统计与损失，不是换阈值或新检测器免费改善；未证明大模型或未知漂移。Ch66 已要求分开验表示、检测器与阈值，本例不新增规则。

### [In-Context Prompt Editing v1：音频提示的近邻示例](https://arxiv.org/abs/2311.00895v1)

[§§3.2、4–5，表 1](https://arxiv.org/html/2311.00895v1#S3.T1)从训练描述选近邻给 LLaMA-70B 改写，固定 AudioLDM；测试有 1,525 条自由提示，人评由五位参与者按五分制打分。最近同域示例从 50 增至 100，作者人评音质 3.84→3.832、对改写提示的相关性 2.69→2.68，CLAP 增量却从 .042 到 .047；不以小差宣布显著性。额外检索和改写要计费，且相关性相对的是改写提示，不足以证明保留原用户意图。只留局部反例，不把该示例数写成 Ch24 的配置建议。

### [On the Open Prompt Challenge v1：音频反馈改写](https://arxiv.org/abs/2311.00897v1)

[§§2、3.1、4 表 3–4](https://arxiv.org/html/2311.00897v1#S4.T4)从 30 位非专家收集 300 条提示，使用音文对齐代理的排序反馈训练上游改写器，AudioLDM 作为固定生成器。五人评价中，FLAN-T5-large 的 Instruct+0-shot→Instruct+Feedback 在自由提示的偏好份额 29.6%→31.6%、相关性 3.65→3.71；MusicCaps 偏好 26.8%→25.2%。CLAP 同时参与训练反馈，不能独立认证人偏好；两篇音频研究的评分分母和人评口径不同，参与者与提示不能假定不重叠。新增训练和部署改写的净成本未据此成立，仅报告。

### [ViLaIn v1：格式、有计划与语义一致分验](https://arxiv.org/abs/2311.00967v1)

[§V-A、§VI-A–C 表 III–IV](https://arxiv.org/html/2311.00967v1#S6.T3)按同域 10 个基础问题、每题改组生成 10 份问题描述，按全体描述分别检查语法、是否有有效计划、是否与预期问题完全匹配。Hanoi 的分模块结果为 1.00/.58/.12，一次生成整份描述为 1.00/.94/.21；Cooking 的全量匹配却从 .71 降到 .54。不是层层条件概率，不把 100 次生成当 100 个独立问题或真机成功；不同生成路径的调用费用也没有配平。Ch26 已把感知、规划与实际执行职责分开，不纳入自主执行主张。

### [COPAL-ID v1：原生测评与翻译测评](https://arxiv.org/abs/2311.01012v1)

[§§4.4–4.5、5.2、表 5 与 §9](https://arxiv.org/html/2311.01012v1#S5.T5)先写本地因果选择题，再将同题改写成雅加达口语并交同行核对。BLOOMZ-7B 五样例在翻译题 XCOPA-ID、本地标准语、同题口语的准确率分别 76.20%、65.47%、59.57%；79.40% 来自微调 XLM-R-Large 的 XCOPA-ID 行，不是 BLOOMZ。翻译题和原生题并不配对，模板与示例人口也应绑定；本地人工审校和人评需要单独投入。只报告这一人口的测量差异，不把结果外推至印尼所有方言或一般推理机制。

### [DLTPP v1：固定事件数的联合去噪](https://arxiv.org/abs/2311.01033v1)

[§III-B、§IV-A、§VI-C 表 I](https://arxiv.org/html/2311.01033v1#S6.T1)读历史 20 个事件、联合预测接下来的 10 个；事件间隔取对数后可逆，类别用随机连续嵌入并另训解码器，整个映射并非无损可逆。StackOverflow 的时间 MAE 是 24.07，对 GNTPP-VAE 的 25.85；合成集的 4.65 不如 NHP 的 4.54。联合去噪去掉按事件逐个回馈，不去掉迭代；只保固定个数下的 MAE/类别诊断，不作固定时间窗的未知事件数估计、等墙钟或实际事件服务保证，故仅报告。

### [CMTA v1：步内软混合与专家区别](https://arxiv.org/abs/2311.01075v1)

[§4.1–4.2、§5.1、表 2 与 §6](https://arxiv.org/html/2311.01075v1#S5.T2)用状态历史与任务条件逐步软混合多个编码器，另用对比损失约束表示差异。Meta-World MT50-Mixed 每任务训练 240 万步，CMTA 去对比损失/保留的平滑曲线最大成功率为 62.66%/71.69%，不是最高未平滑读数或最终点；固定初始位置组的对比损失差异较弱。对比项随专家数二次增长，且结果限已测模拟任务。仅报告，不能用软混合和表示差异证实 Ch21 的稀疏算量或真实机器人泛化。

### [Continual Learning under Language Shift v1：旧语保留取决于训练路径](https://arxiv.org/abs/2311.01200v1)

[§3.2、§4.2 表 4 与附录 C 表 8](https://arxiv.org/html/2311.01200v1#S4.T4)用 126M GPT、共享 BPE、每语言阶段 35K 步。英语单训 3.45；English→Icelandic→Norwegian 末段英语测试损失为 3.42，交换后两阶段后是 4.32；附表 cosine 行确认该英语对比。挪威语正序末段为主表 3.07、附表 3.00，本次不用该列。联合训练共 105K 步、次序和曝光方式不同；两条增量路径的最终语言也不同，不将差额归唯一语序、语法相似或随机种子。Ch28 已要求独立测试旧域保留与新域适应；不因这一三语工作点新增配方。

### [Scattering Vision Transformer v1：不同频带用不同混合](https://arxiv.org/abs/2311.01310v1)

[§2.2、§3.4 表 6 与延迟表](https://arxiv.org/html/2311.01310v1#S3.T6)把视觉特征分解为低频和方向性高频，再分别选 token/channel 的混合；低频张量逐元素、高频 Einstein 混合为 3.9 GFLOPs/84.20% ImageNet top-1，对两频带都用 Einstein 的 3.7/83.70%。所列 A100 单样本延迟 SVT-H-S 14.7 ms，表内 EfficientFormer 13.9 ms；比较表沿用该文的基线，不能当同服务协议，精度、batch、并发和 SLO 未由这个延迟表闭合。完整分解的可逆性不保证截频、门控后无损。仅报告该视觉主干的工作点。

### [Distilling OOD Robustness v1：自然漂移与干净域分验](https://arxiv.org/abs/2311.01441v1)

只取[§4.1–4.3 的防御性结果](https://arxiv.org/html/2311.01441v1#S4.T1)：ImageNet-1K 训练的 ViT-B/16 从冻结 CLIP ViT-L/14 蒸馏。DAD 与 DAT+DAD 的自然漂移三集平均准确率 47.7% 和 40.2%，ImageNet/ImageNet-V2 两列平均 74.8% 和 76.8%，排名反向；表 2 的 ImageNet-C 又是独立的合成扰动切片。只保留比较设计与结果，不记录攻击构造，不把训练配方差都归教师、把干净域表现当通用鲁棒，或声称同成本。仅报告。

### [TopicGPT v1：主题生成、精炼与指派分验](https://arxiv.org/abs/2311.01449v1)

[§3、§4.5、§5 表 2–3 与 §6](https://arxiv.org/html/2311.01449v1#S5.T2)由人给种子，模型生成主题；可选精炼以模型合并和低频剔除得到主题表，再逐文指派。Wiki 在两法同 `k=22` 的精炼对照中，主题与人工标签的 harmonic purity 为 .74（TopicGPT）对 .64（LDA）；默认 `k=31` 为 .73/.59。表 3 是对默认运行的稳定性，不是第二份人工正确率；引文需回原文验证，截断和多轮模型调用有成本。只报告，不用局部聚类指标改 Ch76 的证据支持要求。

### [RainProof v2：追加 BLOOMZ 语言偏移反例](https://arxiv.org/abs/2212.09171v2)

[v1](https://arxiv.org/html/2212.09171v1)已有软分数检测和原评价框架；[v2 §6 表 7](https://arxiv.org/html/2212.09171v2#S6.T7)才加入 BLOOMZ 把 Tatoeba 翻成英语、将德语定义为 OOD 的对照。无参考 Rényi 检测 AUROC/FPR .58/.92、MSP .59/.90，两表一致，不能写成复杂分数更好；有参考的 .71 AUROC 需要另一个参考集，且其 FPR 主表 .80、[附表 13](https://arxiv.org/html/2212.09171v2#A3.T13) .82，Fisher–Rao 行也冲突，两处均不取冲突读数。仅报告这一拒判反例，不由 AUROC 或新增参考数据证明翻译收益、通用防护或更低部署费用。

### [Efficient Feature Distillation v4：新增区域候选召回证据](https://arxiv.org/abs/2303.12145v4)

[v3](https://arxiv.org/html/2303.12145v3)已有 CLIP 区域蒸馏；[v4 §1 表 1、§4.1 与 A.3](https://arxiv.org/html/2303.12145v4#S1.T1)新增对 RPN 训练集候选的诊断。COCO base/novel 的 AR@100 为 56.69/34.66、AR@1000 为 64.32/51.34；候选增多可缓和本例漏召，不是最终 AP 或多读零成本。ZAD 明示训练可知道新类名、可看到未标注新类实例，不能把它当训练完全未见的新类评估；新旧版 LVIS 分组也不能混比。Ch23 已分开首阶段预提框的召回上限和下游读出，本表保留历史边界、不重写。

### [Physion++ v2：新增样本预算和显式读出消融](https://arxiv.org/abs/2306.15668v2)

[v1 §4](https://arxiv.org/html/2306.15668v1#S4)已有物理接触预测和人评；[v2 §4.1 表 3](https://arxiv.org/html/2306.15668v2#S4.T3)新增每物性 200 至 2,000 个训练试次的比较，ALOE 在 1,000→2,000 时四物性的平均准确率 54.2%→53.4%。[附录 E 表 5](https://arxiv.org/html/2306.15668v2#A5.T5)另在拟合读出时加入显式物性辅助，DeiT-mlp 的接触预测从 55.4% 到 54.2%，SlotFormer 两支都是 56.7%。不能由局部辅助无益推出网络完全不编码物性，亦不等真实物理执行。Ch25 已区分读出与物理真值，这里只留两组诊断，不改模型选择规则。

### [Meaning Representations v2：语义相似度基线行改动](https://arxiv.org/abs/2310.18348v2)

对读 [v1](https://arxiv.org/pdf/2310.18348v1#page=19) 和 [v2 PDF p.19 §E.1 表 7](https://arxiv.org/pdf/2310.18348v2#page=19)。同为 LLaMA-13B、七个 STS 数据集的 Avg，作者复做的 PromptEOL 行由 41.4 改为 65.6，无提示轨迹表示的 65.3 和带提示的 70.5 均未变；无提示从领先改为略低，不再据旧表引用为占优。v2 表注仍保留对提示脆弱性的判断，不能拿该文字盖过更正行；没有证据断言数值为何改变、同推理预算或新增训练。只报告具体比较的修订，不改 Ch12 对读出任务与比较几何的区分。

## 5. 缺口与下一步

- **本窗终态保留项：具名公开与载荷。** [VideoDreamer 表 2/3 的窗前固定树](../_sources/daily-20231104/DISCOVERY.md#窄候选入表与确版保留)、[#104/#147/#319 的定版公开权限](../_sources/daily-20231104/DISCOVERY.md#排除归属保留与具体恢复)、[RoboVQA 当时同版权限或新对照](../_sources/daily-20231104/DISCOVERY.md#robovqa-公开早稿和具名差额)、[#92/#194/#244 已成对证据的历史公开记录](../_sources/daily-20231104/DISCOVERY.md#第六批公开归属保留)，以及[末批六个各自的确版与权限](../_sources/daily-20231104/DISCOVERY.md#34-个具名榜位的补筛结果)，只接受所列具体原件或足以改变采用的确定版本差额，作单项定点重开。不用于正面证据、Books 或无遗漏保证。Language Illusions 的同批评分和统计已证窗前公开，不在本窗重复。
- **本窗终态保留项：机构目录。** Anthropic、Meta、Google Research/DeepMind、Qwen、ERNIE、Moonshot、MiniMax、智谱、DeepSeek 及 Seed 的对应历史缺口与定点重开材料见[逐源清单](../_sources/daily-20231104/DISCOVERY.md#只凭指定外部原件重开)。空 CDX、邻窗捕获、现行目录或未绑定的 Seed 总数字段均不用于正面证据、Books 或无遗漏保证；混元只在用户授权后重开。

## 6. 复核

复核者：主会话独立复核（非日报作者 Boyle，复用 Nash 与 Carver 的独立写后回执）

结论：通过

按[分批独立回执](../_sources/daily-20231104/CALIBRATION.md)、[Cross](../_sources/daily-20231104/CROSS-CALIBRATION.md)和[末批实稿与版本复核](../_sources/daily-20231104/CALIBRATION.md#独立末批候选正文确版差额与排除)核完整 58 个入表家族以及具名高信号与分层排除。重算原榜哈希、三段 346/37/222、项目公开事件与窄机构入口，不将 605 个条目等同深读清单。两项实际书稿读回均通过：Ch44 的共享参考常数不省最终归约、越界重算；Ch24 的连续 KL 结论绑定同动力学与正积分，不签求解步数、图像质量或服务提升。机构非原档与版本归属缺失仅按 §5 定点重开，不主张全覆盖。
