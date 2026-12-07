# Daily Research — 2025-03-27

**规范：** V3

**窗口：** 2025-03-26 ～ 2025-03-26

**状态：** 完成

**Books：** 纳入本次

**检查时间：** 2026-12-02T21:19:05+08:00

## 1. 结论

恢复 03-26 官方 arXiv CS 原榜（440 New／53 Cross／394 Replacement，非审阅数）。19 项首发和 CalibQuant 的一项重要修订通过独立正式复核；7 处书稿经实际写后复核，整日报已验收。更低的预训练 loss 不保证微调后更强；量化分数的代数变形也不同于改变 softmax 分布。Gemini 2.5 首发属本窗，但本次没有足以隔离新技术增益的对照。Dita 已有旧机制，无法核实较早公开的差额不计入候选。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS、Research 根与当期 Index](../_sources/daily-20250327/SOURCES.md#定点补证与恢复条件) | 已检查 | 只覆盖可见目录；4o 图片家族已归前窗 |
| SRC-ANTHROPIC | [同期 News 与三路实际目录后界](../_sources/daily-20250327/SOURCES.md) | 已检查 | 限实际可见原卡 |
| SRC-GOOGLE-AI | [本窗首宣、DeepMind、月 Blog 与 Pubs 旧档](../_sources/daily-20250327/SOURCES.md) | 受阻 | Pubs 旧档无日级列表；其他读取结果各自有效 |
| SRC-META-AI | [FAIR 当期原根、分页和 Cornerstone 原件](../_sources/daily-20250327/SOURCES.md) | 受阻 | FAIR 精选不代缺失的完整日级发布目录 |
| SRC-QWEN | [官方 Blog 与 Omni 精确时界](../_sources/daily-20250327/SOURCES.md) | 已检查 | 限已读发布流；Omni 晚于收窗 |
| SRC-DEEPSEEK | [官网近邻档、API 日志、具名资产及原仓 diff](../_sources/daily-20250327/SOURCES.md#定点补证与恢复条件) | 已检查 | 本窗 V3 提交只是文档换链，不能作为机制升级 |
| SRC-MOONSHOT | [平台 Blog、两个具名仓与前后作者稿](../_sources/daily-20250327/SOURCES.md#定点补证与恢复条件) | 已检查 | 限当前主题及可见夹窗，非全组织 |
| SRC-TENCENT-HUNYUAN | 继承用户停查，未访问 | 受阻 | 只有用户恢复授权才可重开 |
| SRC-ZAI | [现 Research、历史定位及具名官方仓](../_sources/daily-20250327/SOURCES.md) | 受阻 | 缺当窗可定日历史原件 |
| SRC-BYTEDANCE-SEED | [2025 论文及 Blog 升序切片、后邻精选档](../_sources/daily-20250327/SOURCES.md#定点补证与恢复条件) | 已检查 | 原数组夹窗；精选仅作有限补证 |
| SRC-BAIDU-ERNIE | [旧档定位、03-16 与 04-25 具名官告](../_sources/daily-20250327/SOURCES.md) | 受阻 | 缺窗口技术目录，不能按两次产品作全源 |
| SRC-XIAOMI-MIMO | [官方 Q1 披露第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)载首个开源推理模型 MiMo 于 4 月发布 | 不适用 | 本日窗口早于该技术线 |
| SRC-MINIMAX | [三入口历史定位、当期前具名原件](../_sources/daily-20250327/SOURCES.md#定点补证与恢复条件) | 受阻 | 英文、中文、Agent 均无当窗可定日目录 |
| SRC-ARXIV | [原榜、题摘校准及定点旧新比差](../_sources/daily-20250327/DISCOVERY.md) | 已检查 | 限约定主题；Dita 早公开疑点另隔离 |

## 3. 候选与判断

[首批](../_sources/daily-20250327/INDEPENDENT.md#六项首批准入)及[后批](../_sources/daily-20250327/INDEPENDENT.md#第二轮主题及同义入口独立准入)已通过分项独立复核。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Mist v1](https://arxiv.org/html/2503.19050v1) | 2025-03-26 | 分阶段求内存/时间 Pareto 候选，再按流水不均与重叠联合选；3 + 2 + 2 = 7 | 深入完成 | 仅报告：有限实测与额外 kernel 差别，不能担保统一搜索最优 |
| [Overtrained Language Models v1](https://arxiv.org/html/2503.19206v1) | 2025-03-26 | 后段更低 pretraining loss 仍可降低规模有限的微调后适配和旧能力；3 + 2 + 3 = 8 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 目标适配与训练终点](../../../../books/part-04-training-system/28-pretraining.md#L1559) |
| [AdaptiVocab v1](https://arxiv.org/html/2503.19693v1) | 2025-03-26 | 固定容量替换并为输入和输出方向分别初始化 n-token；2 + 2 + 2 = 6 | 深入完成 | 整合：`MODEL-TOKENIZER` [Ch11 输入行与输出端的联合迁移](../../../../books/part-02-model/11-tokenizer.md#L499) |
| [TokenHSI v1](https://arxiv.org/html/2503.19901v1) | 2025-03-26 | 共享本体和可变任务输入，复用主干并训练新任务接口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仿真带新任务训练，不改真实具身控制合同 |
| [PS3 v1](https://arxiv.org/html/2503.19903v1) | 2025-03-26 | 粗全局与选择细节解耦，在高分辨率主视觉编码前选区域；3 + 2 + 2 = 7 | 深入完成 | 仅报告：具体训练与视觉路径证据，不以 patch 预算代完整执行成本 |
| [CalibQuant v2](https://arxiv.org/html/2502.14882v2#S4) | 2025-03-26 | 重要修订：逐通道低位、色散校准与布局实证；不重复评分 | 深入完成 | 仅报告：全行或局部校准影响不同，同容量 decode 不等同工作量或请求时延 |
| [SplitFrozen](https://arxiv.org/html/2503.18986v1) | 2025-03-26 | 冻结终端前段与服务端 LoRA 分开，再按阶段流水；2+2+2=6 | 标准完成 | 仅报告：具名模拟预算和数据偏斜，不能证端侧隐私 |
| [HAT](https://arxiv.org/html/2503.18989v1) | 2025-03-26 | 端侧复用 target 前部与最终输出头，中段走云；3+2+2=7 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48 切分 target 与提交责任](../../../../books/part-05-inference-system/48-speculative-decoding.md#L1288) |
| [Shared Low-Rank Personalized RLHF](https://arxiv.org/html/2503.19201v1) | 2025-03-26 | 偏好 reward 的低秩因子分共同和个人部分；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [Ch31 个体共享与低支持边界](../../../../books/part-04-training-system/31-rlhf.md#L346) |
| [Substance over Style](https://arxiv.org/html/2503.19328v1) | 2025-03-26 | 对照本人反馈、专家与自动评分在不同量尺的一致性；2+2+2=6 | 标准完成 | 仅报告：限定评估人群与指标，不写模型疗效 |
| [QUAD](https://arxiv.org/html/2503.19353v1) | 2025-03-26 | 激活 SVD 划分低位主体和高精度残量，联合微调残量及 scale；3+2+2=7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 残量与 scale 共同适配](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L2640) |
| [Flow 与 RBF](https://arxiv.org/html/2503.19385v1) | 2025-03-26 | 推理随机化与跨步滚存 NFE 分开；3+2+2=7 | 深入完成 | 仅报告：固定预算和替代奖励试验，不重写生成质量合同 |
| [VectorFit](https://arxiv.org/html/2503.19530v1) | 2025-03-26 | 调奇异值和 bias，按向量长度归一的 L1 位移 EMA 周期冻结整条向量；2+2+2=6，针对书稿差额加深 | 深入完成 | 整合：`TRAIN-LORA` [Ch30 整条谱系数的更新资格](../../../../books/part-04-training-system/30-lora.md#L531) |
| [SynthLLM](https://arxiv.org/html/2503.19551v1) | 2025-03-26 | 概念抽取与文档重组成合成问题分布；3+2+2=7 | 深入完成 | 仅报告：老师和任务特定的规模拟合，不作通用阈值 |
| [Inference Time Objectives](https://arxiv.org/html/2503.19595v1) | 2025-03-26 | 把多样本测试聚合收益作为训练目标；3+2+2=7 | 深入完成 | 整合：`TRAIN-GRPO` [Ch33 去一组效用和回退](../../../../books/part-04-training-system/33-grpo.md#L1217) |
| [Picard Consistency Model](https://arxiv.org/html/2503.19731v1) | 2025-03-26 | 先用适配迭代靠近终点，再切回原迭代；3+2+2=7 | 深入完成 | 仅报告：原算子和有限实验不能认证任意轨迹等价 |
| [PyGraph](https://arxiv.org/html/2503.19779v1) | 2025-03-26 | 数据放置、地址间接和捕获选择按成本分开；3+2+2=7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 同进程固定指针槽](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L3514)，不是 TensorRT-LLM 功能声明 |
| [PAVE](https://arxiv.org/html/2503.19794v1) | 2025-03-26 | 用可替换旁路表示扩开 video LLM 的输入；2+2+2=6 | 标准完成 | 仅报告：适配评价和外部 encoder 成本不互相代签 |
| [Scaling Evaluation-time Compute](https://arxiv.org/html/2503.19877v1) | 2025-03-26 | 按整答与步骤分项评分，再合成后重排；2+2+2=6 | 标准完成 | 仅报告：任务比较不能代独立验证或实际 serving 成本 |
| [Scaling Down Text Encoders](https://arxiv.org/html/2503.19897v1) | 2025-03-26 | 蒸馏图像生成需要的小 text encoder；2+2+2=6 | 标准完成 | 仅报告：有文字渲染退步和整条生成费用 |

## 4. 证据与知识整合

### [Mist v1](https://arxiv.org/html/2503.19050v1)

§§4–5.3 先在 stage 内枚举内存、耗时配置，再解决含 PP 首尾、不均衡和并行资源争用的全局计划；通信和计算可 overlap 不等无干扰。§6 的 L4/A100 配置独立，原文明确更强 LLaMA 收益部分来自 RMSNorm/RoPE kernel；Fig. 12 只按同图的比较配置读，Aceso 未开 FlashAttention；预测误差也经过均值对齐。仅报告该受限计划。

### [Overtrained Language Models v1](https://arxiv.org/html/2503.19206v1)

§2/Fig. 2/Appendix B 对各 OLMo-1B checkpoint 分别调 SFT 学习率，训练到 3.094T 比 2.353T 的表现可以在已有或新任务中倒退；不是统一 token 阈值。在从零独立训练到不同 token 预算、分别在各自终点衰减到零的 30M 对照中，较小适配率部分缓解旧能力反退但也限制新任务更新，§4 的线性/Gaussian 只作受限可发生性证据。Fig. 6 的 C4 困惑度只是旧分布能力代理，已经限域整合至 Ch28 的 checkpoint 交接选择，不写经验阈值。

### [AdaptiVocab v1](https://arxiv.org/html/2503.19693v1)

为 Ch11 的差额仅加深 [§3.3/Eq. 1](https://arxiv.org/html/2503.19693v1#S3.SS3) 和 Table 5：拆除被撤 token 再合并，untied 输入行偏组合末尾、输出列偏开头；两份初始化不同且非执行等价。均值与方向性初始化的 Table 5 是适配完成后的联合对照，不隔离两个方向。Table 2 的 History/Mistral 27.9% input saving 与生成质量分开，Games 适配后的 2.69 仍低于原词表微调 2.97。绑定现有与新模型资产，真实端到端收益及被删词的语种支持不能由节省 token 数推出；v1 的 QA 描述在是否给上下文上有冲突，只记录测试协议，不能导出普遍保留性；初始化的条件及回退已实际融入 Ch11。

### [TokenHSI v1](https://arxiv.org/html/2503.19901v1)

§3.4 经冻结主体、训练额外任务 tokenizer/action adapter 和新 discriminator 才能组合动作，输入 token 共用不是无需训练。§4.2 组合从早已持箱开始，长链还另作 height map 及逐技能适配；§5 明说不是自主。仅报告低风险仿真结果，不授真实执行。

### [PS3 v1](https://arxiv.org/html/2503.19903v1)

§§2–3 把主视觉 encoder 前的区域选择与之后的局部完整特征区分，低分辨率全局状态提供关联；多个高分辨率分组各自共享这份低分辨率状态，不是高分组全互通；主编码跳过部分 patch 仍付辅助高分辨率特征、选择和重新编码。固定局部 token 的 §4.2 不是等总延迟；§7.2 评测对象来自同源标签留出，不能代任意视图细节召回，保 Ch23 当前机制划分。

### [CalibQuant v2](https://arxiv.org/html/2502.14882v2#S4)

Eq.6 按逐通道 scale/bias 把同一已量化 K 的反量化移到 query 端，不恢复原浮点值；Eqs.7–8 是另一条改变 logits 的视觉校准。应用在整行的公共加数抵消，局部施加却可改变图文注意力竞争，版本正文不能替实测接口。Table 4 有质量反侧；Fig. 3 每个显存预算取各自最大 batch，是有限配置的 decode 吞吐，不代同批量或端到端。只报告受影响修订。

逐项[正式证据](../_sources/daily-20250327/EVIDENCE.md)与[实际书稿写后复核](../_sources/daily-20250327/INDEPENDENT.md#ch11-与-ch28-实际-books-post)均有记录；两处已写入，章的相邻论证和回退保留。

### [SplitFrozen](https://arxiv.org/html/2503.18986v1)

[必要证据](../_sources/daily-20250327/EVIDENCE_2.md#splitfrozen)：终端仅前向，适配和反传留服务端；模拟设备与各数据偏斜分开，不证明激活保密。

### [HAT](https://arxiv.org/html/2503.18989v1)

[必要证据](../_sources/daily-20250327/EVIDENCE_2.md#hat)：动态调的是 prompt chunk，target 验证经云端中段，最终读出和匹配在端侧。草稿停止阈值不代接受规则，不保证等分布或端云零传输。

### [Shared Low-Rank Personalized RLHF](https://arxiv.org/html/2503.19201v1)

[必要证据](../_sources/daily-20250327/EVIDENCE_2.md#shared-low-rank-personalized-rlhf)：五位高标注量评审的离线偏好对预测，不代表人的长期满意或逐人策略实测；现 Ch31 已分个体 reward 与相对 reference 的保守选择。

### [Substance over Style](https://arxiv.org/html/2503.19328v1)

[必要证据](../_sources/daily-20250327/EVIDENCE_2.md#substance-over-style)：31 个参与者的 155 段会话不是等量独立人群；本人、专家和模型评分只在对应量尺比较。

### [QUAD](https://arxiv.org/html/2503.19353v1)

[必要证据](../_sources/daily-20250327/EVIDENCE_2.md#quad)：分解等价不能代量化误差，W4A4/A8 的算术分布和在线 Hadamard 的非二幂反退都保留。

### [Flow 与 RBF](https://arxiv.org/html/2503.19385v1)

[实际证据与采用边界](../_sources/daily-20250327/EVIDENCE_2.md#flow-与-rbf)：在随机 flow 中以改进门决定当步是否留余量，reward 计算及墙时另计。

### [VectorFit](https://arxiv.org/html/2503.19530v1)

[实际证据与采用边界](../_sources/daily-20250327/EVIDENCE_2.md#vectorfit)：非训练左右基，受限坐标下较高的更新秩不等任意矩阵。

针对书稿新增的冻解规则，定点核 [v1 §3.2 式 (4)–(5)](https://arxiv.org/html/2503.19530v1#S3.SS2)：先按各向量维数归一位移再平滑，冻结与重新评估的单位都是整条向量。[§6.3 Fig. 4](https://arxiv.org/html/2503.19530v1#S6.SS3) 的 DeBERTaV3-base 对照中，去掉 AVF 后 SQuAD v1.1／v2.0 分别只差 0.2／0.5 个百分点；§6.4 显示设置仍依超参。DreamBooth SD1.4 的同可训练参数对照不隔离 AVF，也不等相同总内存。§3 加深仅用于该书稿差额，仍需支付初始分解、训练和导出成本；净收益不足时回退至固定预算或普通 LoRA。

### [SynthLLM](https://arxiv.org/html/2503.19551v1)

[实际证据与采用边界](../_sources/daily-20250327/EVIDENCE_2.md#synthllm)：老师出题/答题与独立验答分开，曲线递减与外推上限不是实测最优点。

### [Inference Time Objectives](https://arxiv.org/html/2503.19595v1)

[实际证据与采用边界](../_sources/daily-20250327/EVIDENCE_2.md#inference-time-objectives)：删一效用差是原组目标的控制变量，再减含自身的平均组优势则改成子组目标；数学与代码的模型、训练 k 与 top-p 分开。

### [Picard Consistency Model](https://arxiv.org/html/2503.19731v1)

[实际证据与采用边界](../_sources/daily-20250327/EVIDENCE_2.md#picard-consistency-model)：适配后算子的终点会变，切回原算子是不同阶段，计训练和并行成本。

### [PyGraph](https://arxiv.org/html/2503.19779v1)

[实际证据与采用边界](../_sources/daily-20250327/EVIDENCE_2.md#pygraph)：地址稳定、拷贝和捕获摊销必须实际比较，平均收益不是任意 workload 的保证。

### [PAVE](https://arxiv.org/html/2503.19794v1)

[实际证据与采用边界](../_sources/daily-20250327/EVIDENCE_2.md#pave)：原视觉 Q 与外挂 K/V 的残差修正不增交给 LLM 的 token；FT 交织是对照，报告 FLOPs 不含两个 encoder。

### [Scaling Evaluation-time Compute](https://arxiv.org/html/2503.19877v1)

[实际证据与采用边界](../_sources/daily-20250327/EVIDENCE_2.md#scaling-evaluation-time-compute)：过程分和整答分有反侧，参数量乘 token 是估算不是延迟。

### [Scaling Down Text Encoders](https://arxiv.org/html/2503.19897v1)

[实际证据与采用边界](../_sources/daily-20250327/EVIDENCE_2.md#scaling-down-text-encoders)：同图像骨干下语义、文字渲染和实际设备内存分别计，encoder 缩小不等比例加速。

## 5. 缺口与下一步

- 本窗终态保留项：[Google Pubs、FAIR、Z.ai、ERNIE、MiniMax](../_sources/daily-20250327/SOURCES.md#定点补证与恢复条件)分别等待可定日历史目录或同工件的原始技术证据。Dita 同核机制在 2024 已公开；另一个差额需更早具日期、可读同版本原件或可验证的当时公开部署，既遇限流不重试。腾讯混元用户暂停，未访问，只有用户恢复授权才重开。上述保留不支持正面证据、Books 或无遗漏断言，不用于性能与安全保证；只对取得对应原件的条目定点重开。

## 6. 复核

复核者：Feynman（非作者，日级）；Mencius、Feynman（分项）。

结论：通过

[整日独立回执](../_sources/daily-20250327/INDEPENDENT.md#日级最终独立验收)覆盖实际来源与限定范围、20 项正式证据、分层排除、7 处 Books 写后和最终 V3。VectorFit 只按书稿差额加深，不改分；三条实际章节跳转已校正。外部保留不计入覆盖或采用结论。
