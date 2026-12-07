# 2024-09-17 Daily 论文筛选与精确版本

北京时间 2024-09-16 自然日。[原榜保存日期和完整边界](SOURCE_NOTES.md#原榜目录边界与定点事件)与[日报逐项证据](../../17/README.md#4-证据与知识整合)各有用途。以十二类加主题和具名入口扫描，标题信号覆盖 91 New、14 Cross、66 Replacement。类别为 cs.CL、cs.LG、cs.DC、cs.AI、cs.CV、cs.RO、cs.AR、cs.PL、cs.OS、cs.PF、cs.IR、cs.MA。使用模型训练、低秩、量化、长上下文、检索与生成、CUDA/GPU、分布式、语言/视觉/音频、视频、机器人教学、Agent、可靠性及同义词。标题交集只用于定位，再检查相关连续原榜段和本日作者源。原榜读完 Cross 和 Replacement 实际分节，整体为 314/70/227 个条目，跨类按 arXiv ID 合并，预印本首页提交日和后到作者页不作为 arXiv 向外可见日的替代。未覆盖非项目选题，也没有把标题命中转为全量逐项任务。

## 当日本版录取

| 原榜位置 | 精确原稿 | 独立贡献范围 |
| --- | --- | --- |
| New #251 | [Adjoint Matching：区分初始条件路径归一和全局终点倾斜](https://arxiv.org/html/2409.08861v1) | 分开固定初态下的路径优化、训练噪声条件和部署求解器。 |
| New #49 | [WikiAtomic：在同向证据中比较输入原子句和先验读出](https://arxiv.org/html/2409.08435v1) | 固定问题和原子句，改变上下文长短并保留无上下文基线作为来源代理。 |
| New #115 | [HCoT：用显式训练序列监督隐藏推理槽](https://arxiv.org/html/2409.08561v1) | 先用辅助模型训练思路压缩表示，再用回答模型沿实际槽位置消费。 |
| New #243 | [AIPO：让逐轮新参考的成对差进入偏好 margin](https://arxiv.org/html/2409.08845v1) | 针对同一周期自产偏好样本，用冻结参考两侧的似然差调整优化门槛。 |
| New #155 | [CPL：把少数关键规划决策做成步骤级偏好](https://arxiv.org/html/2409.08642v1) | 让搜索和验证为同一父状态下可比的候选规划步骤提供训练对照。 |
| New #59 | [VLTP：用语言条件决定分割 token 的保留与回填](https://arxiv.org/html/2409.08464v1) | 使同一图像按当前任务选择空间 token，再在后继 mask 解码恢复网格接口。 |
| New #174 | [xTED：为已采轨迹做目标域分布适配](https://arxiv.org/html/2409.08687v1) | 将既有轨迹有限加噪后交目标域学习的去噪器，分别保起点与核连续一致性。 |
| New #310 | [CLOVER：用视觉子目标误差重新规划或推进](https://arxiv.org/html/2409.09016v1) | 把视频规划给出的子目标和实际观察配对，按进展选择继续执行或重规划。 |
| New #233 | [弱模型偏好：把标注者规模、置信和独立质量分开](https://arxiv.org/html/2409.08813v1) | 将弱模型标注池与人工子集和不匹配样本对照，比较弱评和学生输出。 |
| New #135 | [LA-RAG：按识别候选分歧检索声学 token](https://arxiv.org/html/2409.08597v1) | 使用可对齐的语音词元而非仅文本作检索键，再比较 N-best 条件。 |
| New #134 | [MT-LLM：把多说话人的指令目标与语音编码分开](https://arxiv.org/html/2409.08596v1) | 把识别所有人、指定声源或语言对应的转录条件共用同一输入管线，验各任务冲突。 |
| New #306 | [直接语音翻译的稀有词检索与示范](https://arxiv.org/html/2409.09009v1) | 分别对照语音检索、文字检索、示范和额外数据的收益与开销。 |
| New #189 | [密集奖励下的目标条件值函数约束](https://arxiv.org/html/2409.08724v1) | 条件分开有界稠密奖励中可保的三角结构与实际网络近似。 |
| New #33 | [Scores as Actions：把连续生成的 score 与动作价值分开](https://arxiv.org/html/2409.08400v1) | 分别在有扩散噪声路径和确定性 sampler 定义中解释参考差的作用。 |
| Cross #325 | [Diffusion Flow Matching 的两类误差分别进入终点 KL](https://arxiv.org/html/2409.08311v1) | 在 Brownian bridge / 投影漂移配置下，显式保留学习误差与时间离散化。 |

Cross 表中同身份精确版本只计一次。

## 本窗适用的修订去重

下表连接当日 Replacement 原榜与被比较的原件，列出足以影响本日报道的差异。已有发布及仅改日期、题注、格式、相关工作或版权不获取第二份技术评分。当日六家族有新增或修正证据，见正文。

| 原榜位置 | 版本 | 处置 |
| --- | --- | --- |
| R#413 | [v3](https://arxiv.org/html/2310.00898v3) → [v4](https://arxiv.org/html/2310.00898v4) | 核心隐式反馈与提高行为的实验不变，极少表述和引注变化。 |
| R#445 | [v1](https://arxiv.org/html/2403.07319v1) → [v2](https://arxiv.org/html/2403.07319v2) | v1 已有四步感知项活动；v2 新 Tables I–IV 局部消融、附录 D GoPro 表，重要修订。 |
| R#446 | [v3](https://arxiv.org/html/2403.07556v3) → [v4](https://arxiv.org/html/2403.07556v4) | 检测再掩输入、相关指标与实验范围延续，语句/引注不足重计。 |
| R#448 | [v1](https://arxiv.org/html/2403.10704v1) → [v2](https://arxiv.org/html/2403.10704v2) | 已有 reward、policy/value 的参数高效选择与 rank/model 尺寸消融。v2 论文重编并补超参数、提示和同意率说明；没有在相同任务预算下隔离新的系统路径，不复算。 |
| R#450 | [v1](https://arxiv.org/html/2403.11793v1) → [v2](https://arxiv.org/html/2403.11793v2) | 原 CoT/LtM/ToT、DSL 分析在 v1，v2 §3.2 Tables 3–4 新做人工描述 × 是否提供测试输出，重要修订。 |
| R#455 | [v1](https://arxiv.org/html/2403.16218v1) → [v2](https://arxiv.org/html/2403.16218v2) | 普通回归测试的覆盖引导、重跑 flaky、iterative tests 和多套基线已在 v1；新版行/分支细项和重排不转作独立软件系统证据。 |
| R#463 | [v1](https://arxiv.org/pdf/2404.01332v1) → [v2](https://arxiv.org/pdf/2404.01332v2) | 两个 exact HTML 404，取得官方 PDF 并核 §案例：标题、范围措辞和应用介绍改写，原提示片段 Shapley 与两类案例条件延续。 |
| R#466 | [v1](https://arxiv.org/html/2404.03275v1) → [v2](https://arxiv.org/html/2404.03275v2) | 形式化 planning 是旧。v2 §IV 新 GPT-4o 主行及 Llama-3.1 对照；GPT-4-turbo v1 已有。重要修订。 |
| R#469 | [v4](https://arxiv.org/html/2404.04167v4) → [v5](https://arxiv.org/html/2404.04167v5) | 中文预训练架构和规格、文化量尺的主要条件不变，换用描述和图注。无新预训练鉴别。 |
| R#515 | [v1](https://arxiv.org/html/2407.12665v1) → [v2](https://arxiv.org/html/2407.12665v2) | 前四表及 patch 方案保留，T5 新 mapping 反例使 patch/token PPL 方向相反。重要修订。 |
| R#528 | [v1](https://arxiv.org/html/2408.04667v1) → [v2](https://arxiv.org/html/2408.04667v2) | 基本 5/20 个使用场景、解析答案与原文字的一致率均可见于 v1。v2 图表重整，不能把相同重复试验视为独立数据。 |
| R#538 | [v2](https://arxiv.org/html/2408.09632v2) → [v3](https://arxiv.org/html/2408.09632v3) | Type-I Algorithm 1 及 Proposition 1 改用完整 Cσ 并修谱界。重要公式修订。 |
| R#542 | [v1](https://arxiv.org/html/2408.10718v1) → [v2](https://arxiv.org/html/2408.10718v2) | Macro F1 与难度分级原有；§4.3 Fig.6/表 7 替换初期展示并加普通 vs 带解释 1-shot。重要修订。 |
| R#554 | [v1](https://arxiv.org/html/2409.03992v1) → [v2](https://arxiv.org/html/2409.03992v2) | H100 NVL/vLLM 4db5176、固定和动态 batch、TPS/QPS/TTFT/ITL、三表和三张 output-length 图已见 v1，数表数值相同。[09-10 Daily](../../10/README.md#4-证据与知识整合)既有证据。 |
| R#558 | [v1](https://arxiv.org/html/2409.06223v1) → [v2](https://arxiv.org/html/2409.06223v2) | 合成时间 QA、课程和同 LTU 对照已在 v1；v2 未增加独立人工校准或实测额外任务。复用[同一家的窗口判断](../../12/README.md#5-缺口与下一步)。 |
| R#563 | [v1](https://arxiv.org/html/2409.06613v1) → [v2](https://arxiv.org/html/2409.06613v2) | 逐段对读关键模拟 reset、蒸馏和实机表。v2 仅页首、参考/并列署名，无重要修订。维持[09-12 原榜正本](../../12/README.md#4-证据与知识整合)。 |

## 代表性范围、先到和保留项

- New #68 [RAG 文档切分](https://arxiv.org/html/2409.08479v1)是针对小说、书、文章试不同现成切分器，单组问答指标不足在同 Reader/budget 下分辨检索边界与生成。New #217 [ROPE](https://arxiv.org/html/2409.08775v1)聚焦人写规格的行为干预，未形成可采用的模型训练或程序执行差额。New #232 [共同心智理论](https://arxiv.org/html/2409.08811v1)只保固定人机协作环境的观察，作者量表不能认证真实意图掌握或部署授权，本次候选差额不足。
- [SGFormer](https://arxiv.org/html/2409.09007v1) New #305 原榜明写扩展自 [NeurIPS 2023 家族](https://arxiv.org/abs/2306.10759)。两稿都以一层、全图高效近似和全局图结构为主。补充图任务分析不搬入语言长上下文的结论，也不按首次机制重复计。
- New #276 [Weight Normalization](https://arxiv.org/html/2409.08935v1)的一般理论限定光滑激活和模型前提，未为现有大模型归一化给不同执行或泛化判据。New #262 [动作表示 rate-distortion](https://arxiv.org/html/2409.08892v1)是小模型行为解释框架，未呈现独立的真实控制或 VLA 对照。
- New #19、#25、#97、#127、#177、#223、Cross #321 与 #349 是行为经济、创新统计、临床或科学主线以外。New #43、#62、#70、#244 和 Replacement #420/#529 只作风险范围辨识，未进入渗透、隐私攻击、军事或规避实作证据。New #314 是领域综述，后补文献不触发自己的机制候选。
- H100 TEE、DemoStart、MoDeGPT 的同名先前库只用作具名跨日比较或 Books owner 查找，不用 Weekly 反推。源目录仍缺的情况只在本日报 §5；没从这一主题池缺少证据推断全源无发布。
