# Daily Research — 2025-03-21

**规范：** V3

**窗口：** 2025-03-20 ～ 2025-03-20

**状态：** 完成

**Books：** 纳入本次

**检查时间：** 2026-12-02T18:30:00+08:00

## 1. 结论

已恢复本窗 arXiv CS 原榜，409 New／63 Cross／306 Replacement。39 项证据及整日已通过独立复核：四处 Books 整合、1 项已有覆盖、34 项仅报告。八项同家族证据差额不重新评分；其中 ReAttention 的同显存吞吐与同批 TTFT 要分读。榜项不是候选数，§5 的外部保留不代表已覆盖或无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 历史夹窗与官方 RSS](../_sources/daily-20250321/DISCOVERY.md#机构夹窗补查)，命中一个音频发布家族 | 已检查 | 无；仅限该目录和 RSS |
| SRC-ANTHROPIC | [Research、Engineering、News 后界与 Think Tool 原文](../_sources/daily-20250321/DISCOVERY.md#官方目录后界与具名日期纠正) | 已检查 | Think Tool 当窗；Web Search 实晚于窗；Frontier Red Team 既有候选同族不重收，保日期冲突 |
| SRC-GOOGLE-AI | [月 Blog、DeepMind Publications、News 与 Research Publications 后界](../_sources/daily-20250321/DISCOVERY.md#官方目录后界与具名日期纠正) | 受阻 | 已查卡与博客可用；Research Publications 实际首页没有日级遍历范围 |
| SRC-META-AI | [全局搜索及 Research 同期实档](../_sources/daily-20250321/DISCOVERY.md#官方目录后界与具名日期纠正)，加[同筛选器 Publications p9](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=9)的 03-24／03-17 相邻卡 | 已检查 | 仅覆盖官方论文和原 Research 所见切片，不外推未载渠道 |
| SRC-QWEN | [Blog p3 的 03-06／03-24 dated 卡](../_sources/daily-20250321/DISCOVERY.md#机构夹窗补查) | 已检查 | 只签所核官方发布流 |
| SRC-DEEPSEEK | [API 日志、实际历史首页、V3/R1 发布页、现 Research Index](../_sources/daily-20250321/DISCOVERY.md#机构夹窗补查) | 受阻 | 具名入口有实际覆盖；仅缺 03-20 带日 Research 历史切片，待官方原件定点重开 |
| SRC-MOONSHOT | [Kimi 官博客、MoBA 和 Moonlight Releases](../_sources/daily-20250321/DISCOVERY.md#机构夹窗补查) | 已检查 | 限两个具名仓和 03-03／04-07 博客切片 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 只在用户恢复授权后重开 |
| SRC-ZAI | [当窗归档查询、Research 与版本日志](../_sources/daily-20250321/DISCOVERY.md#官方目录后界与具名日期纠正) | 受阻 | 无当窗历史正文，现行技术卡和后期日志不补覆盖 |
| SRC-BYTEDANCE-SEED | [实际论文／技术源数组和 ID 216](../_sources/daily-20250321/DISCOVERY.md#官方目录后界与具名日期纠正) | 已检查 | 实质 v2 差额的精确公开日不确定，见 §5；不重收已公开 v1 |
| SRC-BAIDU-ERNIE | [技术 Blog 原入口、归档与具名发布](../_sources/daily-20250321/DISCOVERY.md#官方目录后界与具名日期纠正) | 受阻 | 无窗内历史目录，后置开源与早版服务发布不重计 |
| SRC-XIAOMI-MIMO | [小米 2025 Q1 原件 p3](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)确认首支开源推理模型 MiMo 4 月公开 | 不适用 | 本窗无此技术线 |
| SRC-MINIMAX | [实际官方 Blog、归档查询与具名公开](../_sources/daily-20250321/DISCOVERY.md#官方目录后界与具名日期纠正) | 受阻 | 没有覆盖目标日的历史目录，不用不同产品线夹窗推零 |
| SRC-ARXIV | [3 月 20 日原榜](../_sources/daily-20250321/DISCOVERY.md#原榜和初筛)、[四路主题 New/Cross 补检](../_sources/daily-20250321/DISCOVERY.md#new-与-cross-的主线补检)、三批准入及 [13 个具名修订](../_sources/daily-20250321/REPLACEMENTS.md) | 已检查 | 有界的题摘与版本差分，非 778 条全文逐项 |
| SRC-OPENREVIEW | [SkyLadder、MMDT 的具名记录](../_sources/daily-20250321/INDEPENDENT.md)及 [Seed ID 216 的会议原页、具名论坛](../_sources/daily-20250321/INDEPENDENT.md#来源与停止范围) | 受阻 | 仅具名范围；论坛验证或当时精确版未取得，不声称全会覆盖、不重试验证 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Stored KV Cache Economics](https://arxiv.org/abs/2503.14647v1) | 2025-03-20 | 将持久化 prefix 的预生成、请求计算、留存与读取成本分开，与重做 prefill 对比；2 + 2 + 2 = 6 | 标准完成 | 仅报告：4×V100/AWS 的假定复用成本例，不改 Ch70 的分账或设跨平台阈值 |
| [Uncertainty Distillation](https://arxiv.org/abs/2503.14749v1) | 2025-03-20 | 把训练期的回答级不确定性估计变成可生成的离散置信度监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告：英语短答的离散监督案例，排序与正确率反侧不改 Ch66 的置信测量资格 |
| [Visual AR Cache Limits](https://arxiv.org/abs/2503.14881v1) | 2025-03-20 | 讨论 v1 所声称的流式下界并纠正空间边长与 token 数混读，证明细节留疑；2 + 1 + 2 = 5 | 深入完成 | 仅报告：保留模型设定与符号纠错，不采用未闭合的下界证明 |
| [Right Answer, Wrong Score](https://arxiv.org/abs/2503.14996v1) | 2025-03-20 | 同批输出的人判和抽取对照，将评分误差与格式改变后真实生成变化分开；3 + 2 + 2 = 7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 生成协议与抽取区别](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#合法完成输出合规与授权边界不能相互代签)，已通过[实际 POST](../_sources/daily-20250321/INDEPENDENT.md#03-21-208-ch66-单段实际-post) |
| [SkyLadder](https://arxiv.org/abs/2503.15450v1) | 2025-03-20 | 固定 token 预算时按训练阶段改变实际可见窗口，需要独立验收训练成本和长短任务；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不同数据、掩码及任务的有限课程对照，不写默认长窗训练配方 |
| [FP4DiT](https://arxiv.org/abs/2503.15465v1) | 2025-03-20 | DiT 浮点权重舍入与在线激活量化对应该架构的数值分布，质量改善与实际执行成本分开评价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：低位生成质量对照，没有实测支持改变执行策略或选卡 |
| [SWEET-RL](https://arxiv.org/abs/2503.15478v1) | 2025-03-20 | 训练阶段利用额外任务信息构造逐轮 credit，不扩大执行策略的输入；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线协作 benchmark 的特权 critic 和 DPO 案例，不改 Ch32/34 的可见性或对照原则 |
| [OpenAI 语音 API 发布](https://openai.com/index/introducing-our-next-generation-audio-models/) | 2025-03-20 | 将转录与可控的预设音色 TTS 分组件提供与评价；2 + 2 + 1 = 5 | 标准完成 | 仅报告：当时的接口事实与厂商分项评价，未证额外机制 |
| [Anthropic Think Tool](https://www.anthropic.com/research/claude-think-tool) | 2025-03-20 | 获得外部工具结果后留出可记录的复核节点，区分请求首轮扩展思考、业务门禁与真实执行；2 + 2 + 2 = 6 | 深入完成 | 仅报告：局部复核机会，不是授权器或验证器，冲突数据不支持统一收益 |
| [同步／异步真机 RL](https://arxiv.org/html/2503.14554v1) | 2025-03-20 | 固定墙钟试验区分动作周期与更新次数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch26 已分动作 tick 与学习更新；同墙钟试验不单独归因异步。 |
| [Unique Hard Attention](https://arxiv.org/html/2503.14615v1) | 2025-03-20 | 特定形式模型中并列选择方向改变可识别语言；2 + 1 + 3 = 6 | 标准完成 | 仅报告：形式识别语言受精度、mask 和位置编码限制，不改 Ch14 实作。 |
| [HaploVL](https://arxiv.org/html/2503.14694v1) | 2025-03-20 | 多模态共享前栈通过既有视觉知识初始化和双模态训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 已分融合接点、源表示、训练与预算，留该工作点。 |
| [GR00T N1](https://arxiv.org/html/2503.14734v1) | 2025-03-20 | 重要修订证据，不重复评分：原发布不重计，仅保两种视频动作标签在数据量变化时的反向对照 | 深入完成 | 仅报告：保仿真数据量反侧，不用真机 IDM 唯一结果给标签方法排序。 |
| [Quantized Diffusion Personalization](https://arxiv.org/html/2503.14868v1) | 2025-03-20 | 以冻结权重的前向重跑换少量可学状态和更低峰值显存；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch30 已分参数、前后向与实际费用，局部估计器不迁移。 |
| [Wireless TP](https://arxiv.org/html/2503.14882v1) | 2025-03-20 | 同家族重要修订，不重复评分：仅保条件驻点与集中／分布式每 token 成本分账 | 深入完成 | 仅报告：无线配置和定理不说明 Ch37 真实 GPU collective 最优。 |
| [MASS](https://arxiv.org/html/2503.14917v1) | 2025-03-20 | 用技能关联重排预训练子集，并比较不同语料的保留率；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保同 token 下语料比例不同与重复危害，不设统一阈值。 |
| [Driving Next-Scene Prediction](https://arxiv.org/html/2503.14945v1) | 2025-03-20 | 拆时序、帧内关联与 ego-motion 坐标对齐，并分别证伪；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch25 已分地图／预测与真控制，生成失效率不是实车安全。 |
| [Reasoning Effort](https://arxiv.org/html/2503.15113v1) | 2025-03-20 | 成功子集与全样本的 token 规模曲线可以不同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66 以原始总体为分母，无法外推普遍计算缩放。 |
| [CoLT](https://arxiv.org/html/2503.15301v1) | 2025-03-20 | 在相同跨文件提示下以仓库原代码和筛出的模型响应形成偏好对；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不能将有限软件完成增益等同 Ch22 实际消费远端证据。 |
| [EfficientLLaVA](https://arxiv.org/html/2503.15369v1) | 2025-03-20 | 校准样本有限时比较层级剪枝分配与视觉 projector 修补；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch49 已分剪枝比例与实际 kernel，保 CPU 对照。 |
| [Solla](https://arxiv.org/html/2503.15338v1) | 2025-03-20 | 将语音指令与背景声音分开监督、分开验证；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 已分语言与环境声，有限混合不移为用户意图真值。 |
| [PromptPRF](https://arxiv.org/html/2503.14887v1) | 2025-03-20 | 初检反馈特征可离线生成，但线上仍要完成第二次检索；2 + 2 + 2 = 6 | 标准完成 | 仅报告：深度与特征配置的取舍 |
| [UPME](https://arxiv.org/html/2503.14941v1) | 2025-03-20 | 由同池第三个模型负责出题兼裁判，按互评更新权重；2 + 2 + 2 = 6 | 标准完成 | 仅报告：互评流程不能替代独立真值 |
| [CMCL / DNS](https://arxiv.org/html/2503.14963v1) | 2025-03-20 | 在模态绑定的线性适配层保持旧跨模态相似性；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 旧配对保护](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L296) |
| [API Documentation RAG](https://arxiv.org/html/2503.15231v1) | 2025-03-20 | 分开正确文档 oracle、实际召回及文档内示例贡献；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 同模型 oracle 分责](../../../../books/part-07-agent/76-rag.md#L1777) |
| [BigO(Bench)](https://arxiv.org/html/2503.15242v1) | 2025-03-20 | 按输入增长拟合经验时间和空间成本；特定生成任务同时要求功能通过；3 + 2 + 2 = 7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 实测规模曲线](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L175) |
| [MAMM-Refine](https://arxiv.org/html/2503.15272v1) | 2025-03-20 | 按阶段组织 critique 和对已有候选的编号决策；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限任务及评估代理，Ch82 已分角色 |
| [Inside-Out](https://arxiv.org/html/2503.15299v1) | 2025-03-20 | 同候选重排与补入金答案分开定位生成和选择；3 + 2 + 2 = 7 | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION` [Ch5 固定候选诊断](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#L555) |
| [Programmer Attention](https://arxiv.org/html/2503.14936v1) | 2025-03-20 | 按任务检验人眼注意线索给代码模型的监督增量；1 + 2 + 2 = 5 | 标准完成 | 仅报告：摘要条件下的有效性与跨任务反侧 |
| [Conversational Repair](https://arxiv.org/html/2503.15050v1) | 2025-03-20 | 同调用预算上限检验反复修补与独立尝试；1 + 2 + 2 = 5 | 标准完成 | 仅报告：普通修复的有限反证，不改普遍规划建议 |
| [Hyperbolic Alignment Calibration](https://arxiv.org/html/2503.15166v1) | 2025-03-20 | 同几何内部给 retain/forget 的目的分开做消融；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控分类对照，不声明删除训练数据 |
| [Robotics Failure Handling](https://arxiv.org/html/2503.15202v1) | 2025-03-20 | 依据运行期间的技能实际前后条件提出重规划；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限模拟与真机分开的闭环对照 |
| [Detect-and-Guide](https://arxiv.org/html/2503.15197v1) | 2025-03-20 | 固定生成模型，对比局部防护与正常图文效用；2 + 2 + 2 = 6 | 深入完成 | 仅报告：防守代理对照不构成真实误判率 |
| [Active Exploration v2](https://arxiv.org/html/2312.00267v2) | 2025-03-20 | 重要修订，不重复评分：增加固定偏好池的离线数据选择 | 深入完成 | 仅报告：固定池与代理评价的对照不改 Ch34 已有配对选择合同 |
| [Chat LLM Calibration v3](https://arxiv.org/html/2402.13213v3) | 2025-03-20 | 重要修订，不重复评分：5-shot 中两种置信度量尺的相关性结果分化 | 深入完成 | 仅报告：闭集数据的反侧，Ch66 已区分评分和概率校准 |
| [SC-VLA v2](https://arxiv.org/html/2405.17418v2) | 2025-03-20 | 重要修订，不重复评分：加入分开的真机和仿真闭环评价 | 深入完成 | 仅报告：具体设备与任务结果，不重写 Ch26 闭环或授安全保证 |
| [ReAttention v3](https://arxiv.org/html/2407.15176v3) | 2025-03-20 | 重要修订，不重复评分：新增 TTFT 和不同可容纳 batch 的吞吐对照 | 深入完成 | 仅报告：单卡容量工作点，不改 Ch43 的指标与净收益约束 |
| [AVQA RL v3](https://arxiv.org/html/2503.11197v3) | 2025-03-20 | 重要修订，不重复评分：补正训练集标称大小与实际可用子集 | 深入完成 | 仅报告：历史样本口径，不改变 Ch27 的数据身份与独立验收 |
| [SemHiTok v2](https://arxiv.org/html/2503.06764v2) | 2025-03-20 | 重要修订，不重复评分：新增外部重建对照，更换生成评测并修订读数 | 深入完成 | 仅报告：比较口径已变，不能把结果归因于码本或跨任务收益 |

## 4. 证据与知识整合

第二批的关键文字、边界和 Books 决定已按[正式独立回读](../_sources/daily-20250321/INDEPENDENT_SECOND.md)同步，[长证据](../_sources/daily-20250321/EVIDENCE_2.md)保精确版和实验条件。

### [Stored KV Cache Economics](https://arxiv.org/abs/2503.14647v1)

v1 [§2](https://arxiv.org/html/2503.14647v1#S2) 拆成一次性 context prefill、逐请求后缀 prefill/decode、留存和为 TTFT 保留的传输成本；缓存省掉的是重复 prefix prefill，而非后缀 prefill 与 decode。[§3](https://arxiv.org/html/2503.14647v1#S3) 在 AWS EC2 p3.8xlarge（4×V100，Hugging Face model parallelism）用 Llama-7B、TriviaQA 的 200 个上下文，假定每个复用 5 次，分别变化输入 1K～10K 与输出 1～100。较长 prefix 放大可节省部分，较长生成稀释其占比；低输入端仍要支付读取延迟。文中的 io2 与 V100 小时价格仅支撑算例，不能作为跨平台复用阈值；并发、量化、尾部 SLO 在此对照中未披露。

### [Uncertainty Distillation](https://arxiv.org/abs/2503.14749v1)

v1 [§3.2–3.3](https://arxiv.org/html/2503.14749v1#S3.SS2) 用校准集答对标签拟合 isotonic map，把采样得到的回答级估计映射为五个固定档，再用其监督 SFT；校准集只相对初始模型持出，不等于独立的蒸馏后测试集。训练时增加采样和标签开销，不要求部署时每次重采样。[§4–5 与表 1](https://arxiv.org/html/2503.14749v1#S4) 对照限 T5-base/SQuAD 与 Instruct-T5/15 个英语短回答任务；强 baseline 也校准平均 token 概率。前者排序 AUROC 改善但总准确率下降。[§6.1–6.3](https://arxiv.org/html/2503.14749v1#S6.SS1) 中前两组去掉后验校准变化小；见过部分校准样本的 FLAN-T5 去掉该步骤反而提高 AUROC。不能把 AUROC 或档位名当绝对风险保证，不外推长文本与难判对任务。

### [Visual AR Cache Limits](https://arxiv.org/abs/2503.14881v1)

v1 [定义 3.7](https://arxiv.org/html/2503.14881v1#S3.SS3) 的输入按尺度追加位置矩阵，softmax 读取累计 K/V。[定理 4.5–4.6](https://arxiv.org/html/2503.14881v1#S4.SS5) 在按倍数增长的金字塔、末层边长 `n`、特征维 `d = Ω(log n)` 下，对任意 Q/K/V 流的精确输出或指定逐元素乘性近似，作者声称最坏下界为 `Ω(n²d)` **bits**；累计位置数本身为 `Θ(n²)`，并无按 token 数平方的结论。[§4.4](https://arxiv.org/html/2503.14881v1#S4.SS4) 未展开固定查询数的归约条件，§4.5 的共享投影与算法成功事件没有在概率乘积处闭合，§4.6 也只给了简写。仅定点对照后版确认问题未解决，不用后版补当窗；不把作者下界当独立证实，更不外推到固定训练权重、可重算或约束分布的实用压缩。

### [Right Answer, Wrong Score](https://arxiv.org/abs/2503.14996v1)

v1 [§3.2–3.3](https://arxiv.org/html/2503.14996v1#S3.SS2) 分开三条路径：在同一生成文本上换 RegEx 或 xFinder；更换 prompt 的格式指令（不是强制约束解码）；在 assistant 后缀后对候选标签做首 token Logprobs 选择（不解析原生成）。[§5 表 1、图 2/4、表 2](https://arxiv.org/html/2503.14996v1#S5) 用 50 个 MMLU-Redux 问题、5 个模型、4 种 prompt 的 1,000 个应答做人判对照，只有 200 个复标。格式指令有助抽取，却也改变生成，不可从总分反推解析或模型推理的独立效果。xFinder 在人判无有效唯一答案时仍可能给标签；定向矛盾答案的失败率不代表线上总体失效概率。限文中英语多选基准。

### [SkyLadder](https://arxiv.org/abs/2503.15450v1)

v1 [§3.1、§4.1–4.3](https://arxiv.org/html/2503.15450v1#S4.SS1) 不改打包长度，而是逐步增加块内因果可见范围；最终消失的是该调度附加的分块界，Random 恢复全因果，IntraDoc 仍保文档边界。8K 对照用 100B token、固定学习率和 batch 等条件，对 Random/IntraDoc 同组比较 1B 模型。常规与长窗结果可分离，Table 1 的 1B/CC Random 对照中常规均值提高、长项均值反而下降。[§4.5–4.6](https://arxiv.org/html/2503.15450v1#S4.SS5) 另有小模型慢扩张消融和 1B 的训练用时比较，不能拼出任何短到长都更优的配方。3 月 20 日只作为已核的 arXiv 公告，未借晚版或 workshop 录用日填写。

### [FP4DiT](https://arxiv.org/abs/2503.15465v1)

v1 [§3.2–3.3、表 1](https://arxiv.org/html/2503.15465v1#S3.SS2) 给低位浮点权重选相邻码字并逐 token 在线处理激活尺度；增加的在线计算是否划算取决于 kernel 集成。[§4 表 2](https://arxiv.org/html/2503.15465v1#S4) 比较 PixArt-α/Σ 和 Hunyuan 的生成质量，Q-Diffusion 和 TFMQ-DM 改用相同在线路径；ViDiT-Q 的 W4 标签仍是混合精度，W4A6 也未恢复全精度。表 5 表注虽称 latency，列头和方法实际给 TBOPs 与文件大小；表 6 给硬件峰值。补充 B.4 披露实验服务器为 A100/V100；没有同配置的 Blackwell 端到端延迟或吞吐实测。

### [SWEET-RL](https://arxiv.org/abs/2503.15478v1)

v1 [§4.2–4.3](https://arxiv.org/html/2503.15478v1#S4.SS2) 用同任务下的整条轨迹偏好拟合逐轮 advantage，在固定历史前缀中每轮采样 16 个行动，从 critic 排名的上下半区各取一项做 DPO。训练 critic 可见参考代码或参考网页，策略只见交互历史；这不是部署时给策略参考解。[§5.1–5.4](https://arxiv.org/html/2503.15478v1#S5) 用 ColBench 离线历史、最多 10 轮模拟协作，比较同基模型的拒绝微调和多轮 DPO，后端完整单测成功和前端 CLIP 代理胜率分别解释；少样本时仍可落后多轮 DPO。代价包括每轮重新采样及额外 critic；有参考解的 Best-of-N 仅用于诊断 credit，不属于线上扩搜索，也未与在线 PPO 实配对照。

### [OpenAI 语音 API 发布](https://openai.com/index/introducing-our-next-generation-audio-models/)

以 3 月 20 日原发布的 STT、TTS、训练技术及 API Access 为证据；独立校准匹配原文的 [官方 RSS](https://openai.com/news/rss.xml) 时间，8 月 Realtime GA 非本窗。厂商以公开语音数据集对照转录 WER，这不是 TTS 表达风格效果或端到端延迟证据。合成支持自然语言控制表达但受预设音色限制；中训练、蒸馏及 RL 仅披露方法方向，无可分离归因消融。可确认接口和分项验收边界，不据此确认底层实现或生产优势。

### [Anthropic Think Tool](https://www.anthropic.com/research/claude-think-tool)

原文的机制和 τ-Bench 对照只支持一条有限设计：执行外部动作之前，可把已有的工具结果和规则放入模型的独立复核节点；示例工具只追加日志，不获取业务信息、不更改外部业务状态，也不执行独立授权。airline 的最强组合同时用了优化提示，未设 prompt-only 对照；正文与表格给不同 pass¹ 值，不合并效果量，表中单加 Think 的 pass⁵ 未超过 baseline。retail 的同页数值一致，只是另一域比较。额外 token、端到端时延与真实业务风险均未在这种设置下独立归因；12 月更新的推荐不是本窗结论。

### [同步／异步真机 RL](https://arxiv.org/html/2503.14554v1)

[§§5–8/Figs. 6–7](https://arxiv.org/html/2503.14554v1#S6)只核单台 Franka 的 6 秒 visual reaching；40 ms 异步有 150 步，同步为 80/75 步，且高分辨率异步组梯度更新反而更少。动作周期、训练步数和策略滞后不是一项，Ch26 现有限制不变。

### [Unique Hard Attention](https://arxiv.org/html/2503.14615v1)

[v1 §§4–7](https://arxiv.org/html/2503.14615v1#S6)在有限精度、严格 mask、无位置编码的形式问题分辨最左／最右并列策略的语言类。语言类等价不是普通 softmax 的逐位置模拟或实际可训练性，留理论对照。

### [HaploVL](https://arxiv.org/html/2503.14694v1)

[Tables 3–4](https://arxiv.org/html/2503.14694v1#S3.SS2)区分以 CLIP 初始化并约束共享前栈、后段语言/prompt 和视觉指令。55.5→60.5 控了 336 分辨率及 4M 指令样本，不配平早期训练费，不能替 Ch23 选择融合点。

### [GR00T N1](https://arxiv.org/html/2503.14734v1)

相对早发架构，本窗只认 [Fig. 9](https://arxiv.org/html/2503.14734v1#S4.SS4) 的新增对照：RoboCasa 24 个任务每任务 30/100/300 示范，各共训 3k neural trajectories，30 档 LAPA 略优而后两档 IDM 优势扩大。真机低数据分支另有合成轨迹、没有 LAPA 横向对照；不据此做实机方法排序。

### [Quantized Diffusion Personalization](https://arxiv.org/html/2503.14868v1)

[v1 §§3–4](https://arxiv.org/html/2503.14868v1#S3)的冻结权重前向差用历史子空间限制估计噪声；30 个对象、每个 25 提示、每提示 5 张图不等多次训练复现。nvidia-smi 峰值与不同精度 iter/s 不是同质量训练时长，Ch30 的预算合同不变。

### [Wireless TP](https://arxiv.org/html/2503.14882v1)

[Thm. 1/Table IV](https://arxiv.org/html/2503.14882v1#S3.SS4)是早稿之外的条件驻点和网络／本地时间分账。不同设备数的集中 114.2 与分布 26.0+11.8 ms/token 只在所设模拟，不能推全局最优或设施部署，留日报。

### [MASS](https://arxiv.org/html/2503.14917v1)

[Fig. 5/Table 3](https://arxiv.org/html/2503.14917v1#S3.SS3)的共现代理不是技能因果图，两语料分别重复样本补齐相同 token 数，比例方向不同；40.8 与 37.2 直接读数不采用表中不符的括号降幅。已有训练数据选择原则不添通用阈值。

### [Driving Next-Scene Prediction](https://arxiv.org/html/2503.14945v1)

[v1 §3.2、Table 4/Figs. 6–7](https://arxiv.org/html/2503.14945v1#S4.SS5)分同位置跨帧、帧内和动作对齐；去 OAR 的生成碰撞比率 5.1%→5.6% 只支撑该仿真评价，不能替真实车端安全、延迟或整体复杂度。

### [Reasoning Effort](https://arxiv.org/html/2503.15113v1)

[Figs. 2–3](https://arxiv.org/html/2503.15113v1#S4)的条件拟合只用成功且有可见 token 的尝试；所测面积大于 100 又无成功。前者的近似线性不描述全部任务，更不是某模型放弃的内部因果。

### [CoLT](https://arxiv.org/html/2503.15301v1)

[v1 Alg. 1、Table 2](https://arxiv.org/html/2503.15301v1#S3.SS2)先整理、截断跨文件提示，在同提示上采多个 SFT 模型完成；仓库原代码为 chosen，按规则筛 rejected，没有移除上下文的成对实验。EM 30.9→44.5 只指 Python structured-span 子集，不证明实际读取原因、执行正确或数据/SFT/DPO 的独立归因。

### [EfficientLLaVA](https://arxiv.org/html/2503.15369v1)

[Tables 1–2、§4.3](https://arxiv.org/html/2503.15369v1#S4.SS3)的同平均剪枝率质量与明确 CPU DeepSparse 的 1.47×、0.45% 准确率下降是不同口径，未用 NVIDIA CUTLASS。舍弃无法与实物工作点对齐的约 1.8×，不拿逻辑稀疏批准 GPU 性能。

### [Solla](https://arxiv.org/html/2503.15338v1)

[Table 3/App. D](https://arxiv.org/html/2503.15338v1#S5)的 hard 条件同时改重叠和音量；去 ASR 后 Clotho-AQA All 55.4→55.6、不可答项及 FSD50K 反降。转录、背景判断与执行授权仍分开，不由代理分替人证。

### [PromptPRF](https://arxiv.org/html/2503.14887v1)

[证据及采用边界](../_sources/daily-20250321/EVIDENCE_3.md#promptprf)：首检→取候选特征→再检索；TREC 深层反馈反侧与费用拆分，单次编码不是全链增益。

### [UPME](https://arxiv.org/html/2503.14941v1)

[证据及采用边界](../_sources/daily-20250321/EVIDENCE_3.md#upme)：三个评价量尺、互评排名、人类意见和逐项判真分别保留，出题/裁判共源风险仍在。

### [CMCL / DNS](https://arxiv.org/html/2503.14963v1)

[证据及采用边界](../_sources/daily-20250321/EVIDENCE_3.md#cmcl--dns)：核双侧局部线性投影、截断 SVD 近似和二阶残差；[Ch23 旧配对保护](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L296)已写后复核。

### [API Documentation RAG](https://arxiv.org/html/2503.15231v1)

[证据及采用边界](../_sources/daily-20250321/EVIDENCE_3.md#api-documentation-rag)：四库定点核示例移除，Ivy 用不匹配示例对照；oracle 成绩不是线上系统表现。

### [BigO(Bench)](https://arxiv.org/html/2503.15242v1)

[证据及采用边界](../_sources/daily-20250321/EVIDENCE_3.md#bigobench)：固定输入轴、测量区间及标签抽验，经验曲线不证明最坏复杂度；[Ch66 测量域](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L175)已写后复核。

### [MAMM-Refine](https://arxiv.org/html/2503.15272v1)

[证据及采用边界](../_sources/daily-20250321/EVIDENCE_3.md#mamm-refine)：独立比较候选支持、检测、重排和最终有证据的输出，计多个模型和 judge 成本。

### [Inside-Out](https://arxiv.org/html/2503.15299v1)

[证据及采用边界](../_sources/daily-20250321/EVIDENCE_3.md#inside-out)：探针与答复似然分别核，人工补入标准候选只作诊断；[Ch5 固定候选诊断](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#L555)已写后复核。

### [Programmer Attention](https://arxiv.org/html/2503.14936v1)

[证据及采用边界](../_sources/daily-20250321/EVIDENCE_3.md#programmer-attention)：摘要、补全和翻译的指标不是统一任务；眼动代理与推理机制分开。

### [Conversational Repair](https://arxiv.org/html/2503.15050v1)

[证据及采用边界](../_sources/daily-20250321/EVIDENCE_3.md#conversational-repair)：只核正常软件修复，重复候选不等更大探索，等调用上限不等真实费用。

### [Hyperbolic Alignment Calibration](https://arxiv.org/html/2503.15166v1)

[证据及采用边界](../_sources/daily-20250321/EVIDENCE_3.md#hyperbolic-alignment-calibration)：只用同 MERU 的开关判断何种条件改变目标可分性，保保留反侧和删除证据界限。

### [Robotics Failure Handling](https://arxiv.org/html/2503.15202v1)

[证据及采用边界](../_sources/daily-20250321/EVIDENCE_3.md#robotics-failure-handling)：新差额在运行期，不重报已有事前验证；原型 planner 可自动扩展行为树，未展示独立授权或物理安全门，实际部署须另设。

### [Detect-and-Guide](https://arxiv.org/html/2503.15197v1)

[证据及采用边界](../_sources/daily-20250321/EVIDENCE_3.md#detect-and-guide)：只保已有冻结 backbone 的防护对照，独立验良性表现，不从自动计数及冲突分母估误杀率。

### [Active Exploration v2](https://arxiv.org/html/2312.00267v2)

[附 E/H](https://arxiv.org/html/2312.00267v2#A5)在既定 context、候选 pair 和偏好标签上用 reward 区间排序，训练不重新问 oracle，却消费历史标签并付 QLoRA 训练和 GPT-3.5 评价费用。与 [v1](https://arxiv.org/html/2312.00267v1)的在线 Borda 分支不合比同预算优越性；种子和离线波动仍限制结论。Ch34 已要求冻结 pair 来源、比较信息量和预算，本次只报特定离线对照。

### [Chat LLM Calibration v3](https://arxiv.org/html/2402.13213v3)

[附 B/C](https://arxiv.org/html/2402.13213v3#A2)相对 [v2](https://arxiv.org/html/2402.13213v2)加 5-shot 与多 token 连乘。前一对照中 MSP AUROC 与准确率仍正相关，Max Logit 的跨模型相关性不再显著。MSP 图注与正文系数冲突，不采用具体值；跨模型相关、单模型区分能力和概率校准不等价，Ch66 已区分校准与读数，不能用闭集结果替自由生成拒答。

### [SC-VLA v2](https://arxiv.org/html/2405.17418v2)

相对 [v1](https://arxiv.org/html/2405.17418v1)，[v2 Table 2](https://arxiv.org/html/2405.17418v2#S4.T2)新增 FR3 四项真机跨模型对照，各任务各方法试 10 次，未隔离快慢切换或回写。[Table 7](https://arxiv.org/html/2405.17418v2#A5.T7)另在 RLBench 五个仿真任务分 Fast 与 Fast+Slow，不能拼成真机净收益。Ch26 已分闭环指标与安全责任，本次只记录小样本实证。

### [ReAttention v3](https://arxiv.org/html/2407.15176v3)

[v2 §3](https://arxiv.org/html/2407.15176v2#S3)已有九模型与局部 Triton 测量。[v3 附 C](https://arxiv.org/html/2407.15176v3#A3)单 A800 上 32K、batch=1 的 TTFT 为新方案 3984.66 vs 3592.32 ms，反而较慢；吞吐列用 batch 8 vs 2，仅是同显存容量工作点，256K 的 TTFT 基线 OOM。Ch43 已分局部加速与端到端 serving，结果不能外推同批胜出或生产 SLO。

### [AVQA RL v3](https://arxiv.org/html/2503.11197v3)

[§4.1 脚注](https://arxiv.org/html/2503.11197v3#S4.SS1)补正 [v2](https://arxiv.org/html/2503.11197v2#S4.SS1)称约 38k 为训练集全量：原集约 40k，部分源失效，实用约 38k。MMAU Test-mini 的 1k 两版本已用，9k 无答案部分都未参与。不是重做 RL/SFT，也不凭名义数量推断样本可重建；现有 Ch27 已分真实训练人口与采集口径。

### [SemHiTok v2](https://arxiv.org/html/2503.06764v2)

[v2 Table 1](https://arxiv.org/html/2503.06764v2#S3.T1)新增两个外部 FQGAN 多码本对照，自己的两行重建值与 [v1](https://arxiv.org/html/2503.06764v1#S3.T1)不变；[Table 3](https://arxiv.org/html/2503.06764v2#S4.T3)另换生成评价集且同名 MJHQ30K 的 gFID 从 11.0 变 9.4，未披露可归因于码本的等配置对照。Ch23 已分 token 消费、重建与生成，不重写长期原则。

## 5. 缺口与下一步

- **本窗终态保留项**：Google Research Publications、DeepSeek Research、Z.ai Research、ERNIE 技术目录与 MiniMax 历史目录分别缺 03-20 带公开日期的原页或官方分页；只有取得对应原件或具名官方发布才重开，不重跑已查切片。混元按用户暂停，未访问。
- **具名终态保留项**：TokenSim 作者增加链接且主文未变；仅取得同期可核发布/归档时重开制品。Seed ID 216 的 v2 真实新增附 C.2 消融，但当日卡链接不固定版本，目标榜不含该 ID；仅有当时官方公告、定版正文或带公开日会议修订记录才推进。Anthropic Frontier Red Team 原有同族归属不改，只有能排除日期冲突的同核发布原件才重开。OpenReview 验证限制只隔离实际具名项；见[复核与原件条件](../_sources/daily-20250321/INDEPENDENT.md#来源与停止范围)。
- 以上本窗终态保留项仅按对应条件定点重开，不用于正面证据，不进入 Books，不支持无遗漏断言。六项新增修订的投影已回读，Agent-R、EXAONE Deep v2 不重复入选。本窗无未处理的可执行事项。

## 6. 复核

复核者：独立 Codex（非本日作者，[整日验收回执](../_sources/daily-20250321/INDEPENDENT.md#03-21-独立-day-验收)）。

结论：通过

实核原榜、代表排除、39 项证据、四处书稿写后和具名外部保留。V3 仅校验格式与一致性，不替代独立复核。
