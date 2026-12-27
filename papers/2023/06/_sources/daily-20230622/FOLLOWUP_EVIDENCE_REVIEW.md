# 2023-06-22 Daily：后批独立复核

复核者：主协调，非当日报告与证据作者。实际核精确原件必要切片、当日报告中的相对口径及 Books 边界。不按整份论文或版本史扩大标准审阅。不重复[第二批](SECOND_EVIDENCE_REVIEW.md)判断。

## 标准候选已读证据

| 精确材料 | 必要证据及验收边界 |
| --- | --- |
| [EM-Network v1](https://arxiv.org/pdf/2306.10058v1) | Fig.2–4/Table 1–4：CTC 和 Seq2Seq teacher 都多见训练标签，但路径和解码口径不同；受测 LibriSpeech/IWSLT 中的获益不能推广到不提供同种监督的服务路径。 |
| [Neural Priming v1](https://arxiv.org/pdf/2306.10191v1) | §3、Table 1/2、Limitations：目标无标签图像参与 transductive 检索，不是纯 zero-shot。ImageNet 提升而 Food101 有相邻反侧，不能换网络或数据权限后照搬。 |
| [Typo-Robust Retrieval v1](https://arxiv.org/pdf/2306.10348v1) | Fig.1、Tables 1–3：成对错拼自蒸馏不是只缩小一个距离，合成增强和保持干净样本是两验；不外推语言或生产流量。 |
| [CLARA v1](https://arxiv.org/pdf/2306.10376v1) | Fig.1、Tables 1–4：分类置信、场景可行性及问澄清分开；模拟的动作支撑与手递展示不能当实体安全。 |
| [Instant Soup v1](https://arxiv.org/pdf/2306.10460v1) | Figures 2–3、Tables 2–5：找多份短程 mask、聚合和后续 finetune 三份费用独立，原结果是相同稀疏度的模型适配，并非少做推理步骤。 |
| [Hearing Lips v1](https://arxiv.org/pdf/2306.10563v1) / [MIR-GAN v1](https://arxiv.org/pdf/2306.10567v1) | 前者 Tables 1/3/6 有独立的未见噪声与语音映射读出；后者 Tables 1–4 在同骨架拆共同帧表示和融合，语言模型重排另分。两篇不能共用数据集、噪声或评估结论。 |
| [AdaSelection v1](https://arxiv.org/pdf/2306.10728v1) / [MotionGPT v1](https://arxiv.org/pdf/2306.10900v1) | 前者 Fig.3 是 CIFAR10 小模型训练计时，Table 3 有择优自由度。后者 Tables 1–3 的姿势与文字条件在人体片段中评估，不能移交执行权限。 |
| [Multilingual ICL Retrieval v1](https://arxiv.org/pdf/2306.10964v1) / [Cross-modal Attributes v1](https://arxiv.org/pdf/2306.11065v1) | 前者 Fig.2/3/5 分模型与示例间隔，固定近邻不是全胜；后者 Tables 1/2 的 MR/R 与文本蕴含不是共用分母，保人工属性校验和有限协议。 |
| [Few-shot Robustness v1](https://arxiv.org/pdf/2306.11066v1) / [DecodingTrust v1](https://arxiv.org/pdf/2306.11698v1) | 只读前者 Tables 3–5 与后者 §6 Tables 11–12 的公开评价结果，确认单独的原始准确、在既定对照下的相对下降与适当拒答；不并入测试生成或规避过程，不授任何系统安全保证。 |
| [LoSparse v1](https://arxiv.org/pdf/2306.11222v1) / [HSSD v1](https://arxiv.org/pdf/2306.11290v1) | 前者 Fig.2 和 Table 1 是低秩主项与稀疏残差的任务质量/参数证据，不是 LoRA 或真实 kernel 加速。后者 Tables 3–5 的视觉近度、场景规模与 episode 预算各异，未做实体泛化。 |
| [SPLADE HT v1](https://arxiv.org/pdf/2306.11293v1) / [MuDPT v1](https://arxiv.org/pdf/2306.11400v1) | 前者 Tables 1–3 和 Fig.2 把查询/文档词项选择分两端，深度 1000 的阶段计时非整个请求；后者 Fig.5 某些新类不如 CoCoOp，双向软提示不保证通用对齐。 |
| [Mobile Transformer v1](https://arxiv.org/pdf/2306.11426v1) / [Query Distillation v1](https://arxiv.org/pdf/2306.11550v1) | 前者按 A71/S20、FP16/FP32/INT8、CPU 与 delegate 实测，运行内存不等文件字节；后者 Fig.1–2/Table 1 固定文档向量后换查询编码，查原分布不等索引随模型更新免重新验收。 |
| [Headline to Practice v1](https://arxiv.org/pdf/2306.10555v1) / [BayLing v1](https://arxiv.org/pdf/2306.10968v1) | 前者 Tables 2–6 的人评参考已标明，人评排序和自动分数不可互代；后者 §§3–4 的单轮翻译、词汇约束和多轮任务分开，非与更大模型等效。 |
| [Multi-pass ASR v1](https://arxiv.org/pdf/2306.11309v1) / [Lingua Manga v1](https://arxiv.org/pdf/2306.11702v1) | 前者 Table 2 是英文 WER、Table 3 是中文 CER，不能合算迁移率；后者架构的规则/缓存/代理/主模型是可行路径，实体对齐数值之外以演示为主，不签延迟或泛化保证。 |
| [AdaStop v1](https://arxiv.org/pdf/2306.10882v1) / [GD-VDM v1](https://arxiv.org/pdf/2306.11173v1) | 前者按设计停止，不把反复查显著性变成独立检验；后者 Table 1 是短视频主观比较，单目深度的条件先验不等真实可逆状态。 |
| [Dynamic Perceiver v1](https://arxiv.org/pdf/2306.11248v1) / [Diverse Prompts v1](https://arxiv.org/pdf/2306.11372v1) | 前者 Table 2 说明低层直接加早退头与分支读出不同，FLOPs 与部署设备须分开。后者翻译的受测语言方向与 Table 4 的 ROUGE-L/模型评审分属不同任务，不能归为同一个质量增量。 |
| [Caption Descriptiveness v1](https://arxiv.org/pdf/2306.11593v1) / [Bootstrapped Representations v1](https://arxiv.org/pdf/2306.10171v1) | 前者 Table 2 / Fig.5 对同一评价人口的人评与参照重叠出现不同排序，不能泛化为图像忠实度。后者固定策略的 cumulant 与转移假设绑定理论目标，FourRooms/Mountain Car 不证明任意非线性训练。 |

## 重要修订及扩展读回

- [Foley v1](https://arxiv.org/pdf/2306.10359v1)和[旧技术稿](https://arxiv.org/pdf/2305.15905v1)：旧 CLAP 筛选不重计；新 Table 1 调整输入嵌入后 FAD 有 3.53→3.36 与 9.76→10.00 两方向，保任务配置限制。
- [Grounded Words v1](https://arxiv.org/pdf/2306.11371v1)和[旧稿](https://arxiv.org/pdf/2305.15937v1)：新增 Yorùbá 的 36.3/62.0 为有无英文预训同组，早稿的示例挖掘已有。英文评分不是对称反侧。此处只签材料差额；Cross 归属另查附原字段的包络。
- [CEIL v3](https://arxiv.org/pdf/2302.05698v3) 对[v2](https://arxiv.org/pdf/2302.05698v2) 是 Table 8 才新增 30/55/118 秒的离线搜索与真实反侧，不是服务耗时；[Input Perturbation v3](https://arxiv.org/pdf/2301.11706v3)对[v2](https://arxiv.org/pdf/2301.11706v2)才有 FFHQ 的 17.00/6.89，同 80 steps 不证单步更快。
- [MoE Deployment v2](https://arxiv.org/pdf/2303.06182v2)对[v1](https://arxiv.org/pdf/2303.06182v1)：新版 §V 的 6.21×/3.32× 在论文的单节点和各自较大可行 batch 下，不可放回 v1 延迟口径或换成相同批；旧路由/缓冲不是新增。
- [OCR v4](https://arxiv.org/pdf/2305.07895v4)对[v3](https://arxiv.org/pdf/2305.07895v3)：v4 Table 1 对 BLIP-2 FlanT5 XXL 的 CAR-A 为 17.73；原件 CAR-A 指 3,784 个支票手写金额测试图，不是车牌。作者已更正，旧 IAM/ReCTS 不重计，新汇总不可与旧分母直接比。
- [SinFusion v3](https://arxiv.org/pdf/2211.11743v3)对[v2](https://arxiv.org/pdf/2211.11743v2)确有 Table A1，保真与多样性指标有相反排序，仍不外推视频/物理可控。

## 收口复核

- [SGR v1](https://arxiv.org/html/2306.10474v1#S4) 实见 Fig.4 的见过/未见颜色形状和 Table 2 的 Franka 8 项日常台面任务、各 10 次，出现新法不占优行；实机与 RLBench 当作两种评价。[结构扩散 v2](https://arxiv.org/pdf/2210.11633v2) 对[v3](https://arxiv.org/html/2210.11633v3#S4.SS1) 的 Fig.6 及附录 A 均为配置从 16,16,8 到 16,10,8；v3 Fig.5 的独立基准仍有旧起始维度。[图文变形 v2](https://arxiv.org/pdf/2306.00974v2)对[v3](https://arxiv.org/pdf/2306.00974v3) 同一编号 Fig.8 是两张不同用途图；v3 Fig.8 增邻近变形的有限观察，原残差图后移。不采复现流程。[Euphonia](https://research.google/blog/responsible-ai-at-google-research-ai-for-social-good/)原段明确自发对话 37%、提示朗读 53%，均为相对旧底座，不签适配器单因或切片外推。
- 实读[落盘原榜](ARXIV_CS_NEW_20230621024236.html.gz)，三段 682/131/486 均为 06-21；抽对 #98/#244（系统）、#396（跨语）、#513（视觉/环境）、#619（检索）和 Cross #729/#731/#783。Cross 的 DOI 登记三秒值分别为 `01:50:27Z`、`01:50:33Z`、`02:09:44Z`，均 findable；结合公告期历史规则和[原材料 v1 时间](SOURCES.md#cross-的首公开)，最早界 00:00Z 与三条登记上界均落北京时间 06-21。没有用提交日或精确公开秒值替代，亦不宣称 Cross 本身证明首发。
- **分层排除。** 沿用[首批](FIRST_BATCH_REVIEW.md)的 3 项，再抽 [#94 STA](https://arxiv.org/html/2306.10196v1#S3) 的执行形式与局限、[#671 GenPlot](https://arxiv.org/abs/2306.11699v1)的数据扩量与未成立下游对照、[#82 同期 earlier CVF 原件](https://web.archive.org/web/20230522094912id_/https://openaccess.thecvf.com/content/CVPR2023/papers/Yeh_Meta-Personalizing_Vision-Language_Models_To_Find_Named_Instances_in_Video_CVPR_2023_paper.pdf)的前窗时间与已有核心，以及 [#1227](https://arxiv.org/html/2306.02207v2#S5) 的已记录删诊断行信号。复核检查对象是决策证据，不重读无关学科、完整旧版本或原榜其余条目；防御评价项以无可操作风险的测试范围为限。
- 实取 Anthropic News 的相邻卡、Google 月页、Meta Newsroom 同窗空切片与 Seed 英文末页；历史目录缺失、用 11 个可见对象替代第 12 个、暂停 Hunyuan 各不能当作源已全覆盖。保 §5 原件重开条件。博客与作者发布只覆盖确读页面及日期，归属不改。

与前两份独立回执合用：59 个唯一家族审阅处置可复用，五处实际 Books 写后完成；通过日级核证，不对外部保留项签无遗漏。
