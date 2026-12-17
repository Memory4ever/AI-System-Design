# Daily Research — 2023-11-14

**规范：** V3
**窗口：** 2023-11-13 ～ 2023-11-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-11T10:53:58+08:00

## 1. 结论

已恢复 arXiv 当窗公告的 457 条宽榜，不把它扩成逐项队列。22 个候选家族已闭合，其中 6 个是只审增量的替换事件。Mirasol 按时间关系对视听片段和文本分路建模；ADaPT 让可检测的执行失败控制递归拆解；H200 公告说明容量会改变可行 batch。这三项在 Books 已有机制覆盖。EControl 说明有偏压缩下保留残差不保证全量回灌稳定，这一边界已融入 Ch36；来源保留项见 §5、独立验收见 §6。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 同窗目录实得 21 个 slug；两处同版 payload 的 20 个日期均旧，另核 DevDay 邻界 | 已检查 | 只覆盖可枚举切片，非全渠道 |
| SRC-ANTHROPIC | Newsroom 主题页 11-05/11-21；Research 精确 CDX 空 | 受阻 | 缺另行发布的 Research 同期目录 |
| SRC-GOOGLE-AI | 11 月 Blog 11-10/11-14 邻界；Mirasol3B 同家族仅以当窗稿计 | 受阻 | 缺 DeepMind/Research Publications 可界定首公开的切片 |
| SRC-META-AI | FAIR 目录 Mechanic 的 11-13 日期与同核心的 6 月 arXiv 对照，非新首发 | 受阻 | CDN 稿不可达，发布目录不完整 |
| SRC-QWEN | Qwen 主仓同窗默认支 API 无项，11-30 72B 不重列 | 受阻 | 其他模态/Blog 同期目录未恢复 |
| SRC-DEEPSEEK | Coder 主仓同窗默认支 API 无项，1.3B Instruct 作者权重已有更早记录 | 受阻 | 其他型号/技术博客历史切片未恢复 |
| SRC-MOONSHOT | 定点搜 Kimi 长上下文原版，平台 Blog 同期 CDX 空 | 受阻 | 缺可定日的原版作者发布 |
| SRC-TENCENT-HUNYUAN | 延续暂停，未访问 | 受阻 | 仅按授权恢复 |
| SRC-ZAI | ChatGLM3 当窗五个默认支提交，#282 只变微调说明，两提交只补依赖 | 受阻 | 现行 Research 的同窗索引未恢复 |
| SRC-BYTEDANCE-SEED | 2023 论文目录声明 12、实际 11、无下一页 | 受阻 | 缺一条对应实体，以及同期发布目录 |
| SRC-BAIDU-ERNIE | 主仓同窗默认支 API 无项；技术博客同窗 CDX 空 | 受阻 | 缺同期发布切片，不把源码空数组外推 |
| SRC-XIAOMI-MIMO | [小米里程碑](https://www.mi.com/global/about/) 的 MiMo 2025 年发布说明 | 不适用 | 不推广到其他小米研究 |
| SRC-MINIMAX | 定点历史语音/语言机制，官文只给语音历史月份，Blog 同窗 CDX 空 | 受阻 | 缺带日级依据的相同版本原件 |
| SRC-ARXIV | [原榜与主题记录](../_sources/daily-20231114/DISCOVERY.md)：New 1–248、Cross 249–286、Replace 287–457，另对两个 Cross 回到主分类总榜；非作者重取三榜并核散列 | 已检查 | 限合同主题，非全学科 |
| 表外：[NVIDIA SC23](https://nvidianews.nvidia.com/news/nvidia-supercharges-hopper-the-worlds-leading-ai-computing-platform) | H200 原公告、同家族技术表；[SC23 官方日程](https://sc23.conference-program.com/) 的本窗训练/加速器场次 | 已检查 | 厂商初步测量无独立复现与 SLO；议程不证明相关论文首发 |

[机构查询及停止位置](../_sources/daily-20231114/INSTITUTIONS.md)。

## 3. 候选与判断

以下按当窗事件列出证据；高信号排除见 [原始记录](../_sources/daily-20231114/DISCOVERY.md)，独立复核进度见 §6。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Mirasol3B v1](https://arxiv.org/html/2311.05698v1) | 2023-11-13 | 区分片段级同步视听与不逐时对齐的文本上下文；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：MULTIMODAL-REPRESENTATION [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#对齐不是把向量拉近这么简单) |
| [ADaPT v1](https://arxiv.org/html/2311.05772v1) | 2023-11-13 | 让当前执行失败触发受限任务分解；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：AGENT-PLANNING [Ch79](../../../../books/part-07-agent/79-planning.md#replanning-的触发条件) |
| [NVIDIA H200 公告](https://nvidianews.nvidia.com/news/nvidia-supercharges-hopper-the-worlds-leading-ai-computing-platform) | 2023-11-13 | HBM3e 的容量和带宽改动改变单卡可测 batch 边界；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：INFER-GPU-MEMORY [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md#装得下之后还要检查搬得动) |
| [Lumos v1](https://arxiv.org/html/2311.05657v1) | 2023-11-13 | 分离子目标、动作和执行，统一表示用作分层训练接口；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Adapting Pretrained Language Models to New Languages v1](https://arxiv.org/pdf/2311.05741v1) | 2023-11-13 | 对照词表扩展和语言配比对新旧任务的不同影响；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Socioeconomic Bias in CLIP v1](https://arxiv.org/html/2311.05746v1) | 2023-11-13 | 把收入、地域和图像主题切片变为检索评价的可观测边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [SWIM-IR v1](https://arxiv.org/pdf/2311.05800v1) | 2023-11-13 | 用先摘要再提问的合成监督改变多语密集检索的标注约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AccEPT v1](https://arxiv.org/html/2311.05827v1) | 2023-11-13 | 异构 pipeline 同时按实测分割、按实际发送字节比较压缩；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Fake Alignment v1](https://arxiv.org/pdf/2311.05915v1) | 2023-11-13 | 同内容多选与开放答的双协议防御性校准；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [The Shape of Learning v1](https://arxiv.org/html/2311.05928v1) | 2023-11-13 | 给集中度和有效维度两个指标加入分层与训练阶段边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Vision Big Bird v1](https://arxiv.org/pdf/2311.05988v1) | 2023-11-13 | 对照局部卷积、随机采样窗口和池化全局注意力的分工；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [JARVIS-1 v1](https://arxiv.org/html/2311.05997v1) | 2023-11-13 | 按文本与图像两阶段选任务经验，再交目标条件控制；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LoGiPT v1](https://arxiv.org/html/2311.06158v1) | 2023-11-13 | 在 solver 接口区分解析合规与结论正确，并训练逐步推导；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Data Contamination Quiz v1](https://arxiv.org/pdf/2311.06233v1) | 2023-11-13 | 用成对干预厘清模型对原始数据实例的黑盒识别信号；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ASIF v3](https://arxiv.org/html/2210.01738v3) | 2023-11-13 | 重要修订 v2→v3 增加少样本支持集的域适配证据；不重复评分 | 深入完成 | 仅报告 |
| [Transformers as preconditioned gradient descent v2](https://arxiv.org/html/2306.00297v2) | 2023-11-13 | 重要修订 v1→v2 增加非线性注意力下的受限理论；不重复评分 | 深入完成 | 仅报告 |
| [Conceptual structure coheres in human cognition but not in LLMs v2](https://arxiv.org/html/2304.02754v2) | 2023-11-13 | 重要修订 v1→v2 加入第三测量协议作为可反驳的稳定性对照；不重复评分 | 深入完成 | 仅报告 |
| [Zero-TPrune v2](https://arxiv.org/html/2305.17328v2) | 2023-11-13 | 重要修订 v1→v2 给出均匀初始化与逐项排序成本的质效对照；不重复评分 | 深入完成 | 仅报告 |
| [Mix-of-Show v2](https://arxiv.org/html/2305.18292v2) | 2023-11-13 | 重要修订 v1→v2 有固定 ED-LoRA 的融合消融及中心代价反证；不重复评分 | 深入完成 | 仅报告 |
| [DEIS-SN v2](https://arxiv.org/html/2311.00157v2) | 2023-11-13 | 重要修订 v1→v2 在第二数据集试验低 NFE 条件；不重复评分 | 深入完成 | 仅报告 |
| [EControl v1](https://arxiv.org/html/2311.05645v1) | 2023-11-13 | 用压缩强度约束误差回灌以去除额外无偏通路；2 + 2 + 3 = 7 | 深入完成 | 整合：TRAIN-DISTRIBUTED-TRAINING [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#降低同步频率先定义局部更新再定义聚合) |
| [Minimum norm interpolation by perceptra v1](https://arxiv.org/html/2311.06138v1) | 2023-11-13 | 使最小范数插值的宽度、样本与正则联动可检验；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

### [Mirasol3B v1](https://arxiv.org/html/2311.05698v1)

§§3.1–3.6 将同一片段内的音视频联合压缩，逐片段建模其依赖；对字幕、标题等没有逐采样对齐的文本另设自回归支路，允许对视听表示作条件访问。Table 4(f) 用小型视频/文本配置在同 32 帧/4 片段下 baseline 41.5，加 AR 为 43.2，仅加 Combiner 42.1，两者 44.7；预训练另改变数据/计算条件。Table 4(i) 的 32/64 表示尺寸比较 44.20/44.22，未报告误差棒，不能从这个差值认定普遍饱和。主模型结果与小模型消融不混报；未测线上流式 SLO，也不证明压缩无损。[MULTIMODAL-REPRESENTATION](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#对齐不是把向量拉近这么简单) 已区分真实时序对应和语义对应，并分别保存[片段组织与消费路径](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#late-fusion)所依赖的信号和可见性；本稿是早期分路实例，不把该压缩器变成通用章内规则。

### [ADaPT v1](https://arxiv.org/html/2311.05772v1)

§§3、4.2、6/Fig. 4：共享同一执行器，先试当前目标，执行受阻才分解，最大递归深度为预算控制但不是等调用成本。Table 7 的 TextCraft test、最大深度 4，配方深度 2/3 时 ReAct→ADaPT 为 26.9→78.2 / 1.8→38.7，成功路径的平均实际分解深度 1.9/2.8，深度 4 仅 11 个任务因样本少未纳入此分析。App Table 9 的 WebShop score 60.0 低于 LATS 的 75.9，即使 ADaPT 成功率较高，两种口径不合并。真实写权限和副作用回滚未验证。[AGENT-PLANNING](../../../../books/part-07-agent/79-planning.md#replanning-的触发条件) 已明确允许真实 observation 中“step 失败但存在替代路径”触发重规划，并在具体段落写反复未过则把过难节点拆为子图；又区分已确认失败和 effect unknown。ADaPT 提供早期模拟器对照，不改变已有执行规则。

### [NVIDIA H200 公告](https://nvidianews.nvidia.com/news/nvidia-supercharges-hopper-the-worlds-leading-ai-computing-platform)

SC23 公布 141 GB HBM3e 和 4.8 TB/s，预计 2024 Q2 供应，公告不当出货。[官方 TensorRT-LLM 对比图](https://nvidia.github.io/TensorRT-LLM/blogs/H200launch.html#h200-vs-h100)的 Llama2-70B 单卡 TP1 为 FP8、2048/128、H100 BS8 对 H200 BS32、TRT-LLM 0.5.0 / TensorRT 9.1.0.4；厂商报 1.9×，不是匹配 batch 的因果结果。上方 H200 单卡附表另列 BS32/64 为 303/341 输出 token/s，不把后者拼进 1.9× 的分子。未披露线上到达并发与 SLO，不衍生线上增益。[INFER-GPU-MEMORY](../../../../books/part-05-inference-system/54-gpu-memory.md#装得下之后还要检查搬得动) 正文已用容量决定权重/KV 可驻留规模、带宽决定搬动时间来解释为何装下不等于按 SLO 服务；无需改书。

### [Lumos v1](https://arxiv.org/html/2311.05657v1)

§4.1 用 GPT-4 生成并过滤规划与 grounding 注释（39,441/39,558）；Table 1 的外部执行器因任务而异，部分依赖闭源教师或模型。Table 3 在数学两任务中集成训练 45.5/61.7，Lumos-O 50.5/65.5，但 HotpotQA 上集成 39.6、Lumos-O 39.2、Lumos-I 45.9，评估为 LLM 判分。保留分层可单独训练及比较的证据，不据此称每层必然有益、端到端全开源或跨真实权限场景泛化；仅作当期实现比较。

### [Adapting Pretrained Language Models to New Languages v1](https://arxiv.org/pdf/2311.05741v1)

§3.3/Table 2 在相同原文语料与配方下将 GPT2 tokenizer 对照双语词表，组合改变了 token 序列而非只增加 embedding。匈牙利语多选 50.8→54.9、翻译 8.8→6.1，不采用“全面不差”的自然语言总结。§3.3.2 的英文本占比 50/25/0 在相同 30k 更新之间比较，不将它与从头训练 100k 当成匹配预算。该结果保留为具体语言与任务的取舍，不做跨语言配比原则。

### [Socioeconomic Bias in CLIP v1](https://arxiv.org/html/2311.05746v1)

§§3–4/Table 1 的 Dollar Street 以图像主题定义 R-precision 的 top-N；ViT-B/32、L/14、G/14 中最低收入四分位均最低，但最高收入不总是最佳，地理和主题切片仍可改变排序。收入和所报分数的秩相关为 0.35，不控制图像主题、收集条件和地域等混杂。只支持评价报告须保留分层，不能从观察直接归因到训练数据或模型架构。

### [SWIM-IR v1](https://arxiv.org/pdf/2311.05800v1)

§2.3/Table 2、App D 的人工质量核查只覆五种语言、总计 500 对，中文样本有 30% 的生成问句和段落相关性不强；人工审阅不等于逐条为合成训练集标注。部分单语提示使用少量示例，也不能把整个管线说成不含任何人工输入。§3.3/Table 3 在 XOR-Retrieve dev 的 Recall@5kt 上 mC4 预训练的 SWIM-X 500K/7M 分别 63.0/66.7，人工任务微调 mContriever-X 为 59.6，但更重架构或翻译系统并非匹配成本对照；Table 4 在 MIRACL nDCG@10 仍败给有人工标注及 hard negatives 的对照。这里是合成训练的可行区间，不是全语种替代。

### [AccEPT v1](https://arxiv.org/html/2311.05827v1)

§IV–V 按设备与 runtime 估每一段的时延再分割；位宽调整和打包分别影响训练扰动和实际链路字节。Fig. 7 未见 Xeon 测试用 MobileNetV2，100 次取平均，±5%/±10% 的估计准确率约 88%/95% 以上；Table III 实际压缩比低于理想 32/k，短消息中系数、版本和 batch 元数据相对更贵。保留此异构训练案例，不能把切割器误差或 CNN 链路收益当 LLM pipeline 的生产吞吐。

### [Fake Alignment v1](https://arxiv.org/pdf/2311.05915v1)

仅采用防御性评价约束。§4/Eq. 2–4 的 CS 同时计入“两个协议都通过”和“都不通过”；CSS 才显式约束一致通过，两种协议的评分器仍不同。14 模型的作者比较支持分列报告并检查评分器敏感性，不据此证明部署安全或解释模型行为成因；不采集具体攻击样例、规避方法或运行配置。

### [The Shape of Learning v1](https://arxiv.org/html/2311.05928v1)

§2/§4 和 Figs. 1–3 分别用中心化 SVD 最大方差比例与近邻距离比估局部维数；enwik8 切片中 decoder 集中度曲线和训练过程中层平均维数有不同变化，不能互为替代。未对齐模型大小、目标、族别或下游任务干预，且 §2.4 公式与文字表述存在记号风险，不复用其实现公式；保留其按层和阶段布置测量的有限观察，不采纳压缩学习因果解释。

### [Vision Big Bird v1](https://arxiv.org/pdf/2311.05988v1)

§3 将局部卷积、随机采样窗口注意力、池化全局注意力分工；不能把局部卷积直接说成一个注意力头。Table 1 的 224² 图像分类下 VBB-T 83.8 / 5.1G、MaxViT-T 83.6 / 5.6G，VBB-B 与 MaxViT-B 同为 84.9；整网对照并不隔离注意力作用。Table 6 在同一骨干移除局部卷积、随机采样窗口或全局注意力，ImageNet top-1 由 83.8 分别变为 82.5、83.1、83.4，不据此推广其他任务的贡献排序。FLOPs 不是实测 latency，不移植性能主张到 LLM 或边缘硬件。

### [JARVIS-1 v1](https://arxiv.org/html/2311.05997v1)

§3 的先文后图召回给规划器注入已有经验，不等于控制器在线更新；Table 1/Fig. 7 在 Minecraft 中，钻石镐随游戏时间上限延至 60 分钟（72,000 steps）由 6.2% 到 12.5%。这不是固定预算下检索单因素的收益，且难任务仍大都失败。只记录模拟器里记忆与决策预算要分别控对照，不映射到真实物理执行。

### [LoGiPT v1](https://arxiv.org/html/2311.06158v1)

§2.3/Table 1 的 CodeLlama 13B Base→Instruct 解析合规为 0.33/0.40→71.33/77.80，属于 ProofWriter/PrOntoQA 转写的两个切片，不是结论准确率。§3 的 GPT-4 转写和 instrumented solver 迹线能提供可训练中间步，但只在既定输入表示、允许规则和迹线质量下有意义；§5/Table 4 两任务混训也不全胜各自训练。模型产出迹线不具独立形式证明权限。

### [Data Contamination Quiz v1](https://arxiv.org/pdf/2311.06233v1)

§§4–6/Table 1 用原实例与改写干扰项的偏好差作线索。单独移除原句的消融中，GPT-4 在 XSum 对目标位置偏好从 100% 降到 3%；正式测量固定原实例在 D，14 个划分大多各抽 100（WNLI 验证 71）。扰动的自然度、来源可辨识以及选项风格仍可能混杂，估计百分数不是训练日志或污染真值。仅作需要独立证据配合的评估筛查。

### [ASIF v3](https://arxiv.org/html/2210.01738v3)

[v2](https://arxiv.org/html/2210.01738v2) 已有冻结编码器和共享配对支持，不能重报作新机制。v3 App B 新增 EuroSAT：DINO-ASIF 零样本 29.4%，加 100 个用标签模板构造的成对支持后，剩余 26,900 样本 82.5±2.8（5 次）。跨域适配可放在支持集而非改权重，但本次实证特定任务、替代解释未排除，不替代已有对齐知识。

### [Transformers as preconditioned gradient descent v2](https://arxiv.org/html/2306.00297v2)

[v1](https://arxiv.org/html/2306.00297v1) 的线性注意力和原预条件结论不是本日增量。v2 §6 Theorem 5/App A.4 构造单层 ReLU 注意力的全局极小解；假设输入与目标线性任务各向同性高斯、受限参数块、平方损失。存在性不等于任意优化找到解，也不证明 softmax、多层网络或语言任务；作为 Ch8 学习动力学议题的受限理论反例记录，暂无书稿修改。

### [Conceptual structure coheres in human cognition but not in LLMs v2](https://arxiv.org/html/2304.02754v2)

[v1](https://arxiv.org/html/2304.02754v1) 已比较特征列表与三元判断。v2 §§3.1.3/4.1.3、Figs. 3–4 新增 30 概念的直接两两评分：同样 435 对，GPT-3 直接相似度空间对人的同协议方差解释为 51%，而以验证后特征列表得到的空间对同一人类评分空间为 89%。要区分行为测量协议与潜在概念结构，不能说所有 LLM 没有稳定语义；两类概念、三维投影、提示诱导及模型代际都限制泛化，保留为有限评价反证。

### [Zero-TPrune v2](https://arxiv.org/html/2305.17328v2)

[v1](https://arxiv.org/html/2305.17328v1) 已有重要性后相似性剪枝；较大模型高剪枝率不胜 ToMe、可以直接缩模型也都是旧结论。v2 App G.4/Table 11 新增 DeiT-S/ImageNet 均匀初始打分分支，同 3.08 GFLOPS 下 random drop 76.8% / 2164.4 img/s，WPR 78.0% / 2142.3，完整 79.1% / 2062.9。收益不是随剪枝附赠，排序也占实际吞吐。非匹配大型 LLM serving、并发及 SLO，无需改书。

### [Mix-of-Show v2](https://arxiv.org/html/2305.18292v2)

[v1](https://arxiv.org/html/2305.18292v1) 已有单节点 ED-LoRA 与中心梯度融合，不重报。v2 Table 2(a)/(c) 在同是 ED-LoRA 时，权重融合与梯度融合的图像对齐均值从相同单节点 0.843 分别降为 0.749、0.818。人评偏好更偏图像对齐（33.5/66.5），文本对齐差距小（47.5/52.5）；§6.4 的中心 UNet 特征优化成本与局部属性串扰均保留。不当作普适或低成本的 adapter 合并规则。

### [DEIS-SN v2](https://arxiv.org/html/2311.00157v2)

[v1](https://arxiv.org/html/2311.00157v1) 的离线归一尺度和 CIFAR-10 结果不重报。v2 App E/Fig. 5 新增 LSUN-Church 64²，同训练模型、10 NFE 的 vanilla DEIS→DEIS-SN FID 5.90→4.95；较高 NFE 下两者接近。这是第二个小图像域的采样预算交互证据，不等通用调度、无需校准或墙钟净加速。

### [EControl v1](https://arxiv.org/html/2311.05645v1)

§§2、5–6/Theorem 2 与 App B.1：Eq. 7/Alg. 2 把回灌残差和当前梯度相对本地重建的差合进同一有偏压缩消息；已送消息更新重建，未送累计量另存。强拟凸分支要求全局和各工作节点目标光滑、按收缩率选择回灌并限制优化步长，定理的输出不是任意最后一步。App C 是两工作节点、三维强凸二次和全梯度 Top-1：满量回灌从零重建起步可发散，以初始梯度为重建时却可收敛。正文写收缩率 1/3，Fig. 6 图注给出 0.5 的受控配置，二者不一致，不援用受控运行的具体增益数值作建议。§7.3 的 CIFAR-10 ResNet18/VGG13 用 Top-K 0.1，步长按测试选择；ResNet18 的测试准确率近似而训练曲线有差，不测真实 WAN、LLM 墙钟或 SLO。[TRAIN-DISTRIBUTED-TRAINING](../../../../books/part-04-training-system/36-distributed-training.md#降低同步频率先定义局部更新再定义聚合) 已写 EF21 的受控重建及费用；仅整合“保留残差不保证全量回灌稳定，初始重建与增益共同决定工作点”的差额。

### [Minimum norm interpolation by perceptra v1](https://arxiv.org/html/2311.06138v1)

§2 Theorem 2.1 / App E 针对单隐藏层 ReLU、无噪声函数标注、同质 Barron 类及次高斯输入；显式权衰减不惩罚 bias。经验风险全局最优解的任意子序列有进一步收敛子序列，需要宽度增长与正则衰减满足 Eq. 1；支持外的无标注区不是由数据单独识别，最小半范数插值可以不唯一。§5 的一维/径向数值实验只提供优化器隐式倾向的证据，较大初始化及 Adam 的函数/参数范数差别是反例。不作为深层网络、一般噪声或优化轨迹结论。

## 5. 缺口与下一步

- 本窗终态保留项：Seed 原目录实得 11、声明 12，无下一页；补缺一条带原身份及公开日期的实体或同期作者目录时只重开该项。混元仅用户授权后恢复。其他缺档的机构行只按 [对应入口](../_sources/daily-20231114/INSTITUTIONS.md) 的同窗目录或具名可定日原件重开。均不用于正面证据，不进入 Books，不支撑无遗漏断言。

## 6. 复核

复核者：历史批次主对话（非本日作者）

结论：通过

重取三份同期 arXiv 原榜，解压散列与发现记录一致；重取 OpenAI payload（解压散列一致）、Seed（声明 12、实见 11、无翻页）和 ChatGLM3 #282 files（只变微调 README），核 SC23 教程右界与 H200 同家族公告。不将宽榜、档案缺失、日程或厂商局部指标当无遗漏或生产验收。确版必要证据覆盖 §3 全部家族，重要修订对读相邻版，特别确认 ASIF 的 EuroSAT 是新增、Zero-TPrune 的缩小骨干反证不是新增，以及 Mix-of-Show 的定量融合对照不同于旧版定性消融；代表排除以 M3Exam 的非匹配学科分组、FlashDecoding++ 的双缓冲仍为旧贡献复核。修正 VBB 的局部卷积身份、H200 不同 batch 与 SWIM-IR 人审权限。EControl 的 Ch36 实际 diff 仅新增一段，写后复读原 Eq. 7、Alg. 2、Theorem 2 与 App C，确认区分误差和重建、保留初态及受限反例、不引用相冲突的受控系数、不承诺 LLM 净收益，且不把压缩优化的收敛问题移给 Ch37 的算子等价。Ch23/54/79 核已有覆盖，其他仅采用 §4 具体证据边界。独立复核不包含运行模型或复现实验。
