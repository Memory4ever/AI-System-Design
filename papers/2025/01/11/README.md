# Daily Research — 2025-01-11

**规范：** V3
**窗口：** 2025-01-10 ～ 2025-01-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T10:54:28+08:00

## 1. 结论

本日报独立从原始来源重建。已审阅 25 个本窗可确认家族：21 项标准、4 项深入（含 2 项安全诊断）。先区分三个系统决策：连续扩散的草稿验证要保持指定反向核，降低 NFE 不等服务提速；独立训练去噪专家省的是专家间同步，仍付数据制备、路由和部署驻留；对长输入能找回局部信息，也不能代长输出过程的一致性。前两项由 Ch24、Ch36 的具体论点承载，其余 23 项仅报告，不修改 Books。没有复现实验、尝试安全规避或验证生产部署。

首批 PRE 后，EMMA 的更早作者项目正文与部署记录使首公开归属仍有疑点，单列保留，不纳入这 25 项。终验抽检使 VoxEval 从排除改为入选，其配对比较证据已独立读回。arXiv 历史公告和用户暂停项仍有明确覆盖限制，不以候选规模推断遗漏数。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) + 1/08～1/11 有界索引检索。[Early access for safety testing](https://openai.com/index/early-access-for-safety-testing/) 2024-12-20 发文，1/10 是报名停止；[Operator](https://openai.com/index/introducing-operator/) 1/23、[o3-mini](https://openai.com/index/openai-o3-mini/) 1/31，不属窗 | 已检查 | 不用已访问首页或申请关闭宣称历史技术条目全量 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) + 时间与主题检索；回查 [Clio](https://www.anthropic.com/research/clio) 12/12、[Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) 12/19、[Constitutional Classifiers](https://www.anthropic.com/research/constitutional-classifiers) 2/03，均窗外 | 已检查 | 历史主题搜索与具名发布，不是全站快照 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/)、[Google Research Publications](https://research.google/pubs/) + 1/08～1/11 模型、训练、推理和多模态的主题检索，原件确认 DeepMind 连续扩散推测采样 `2501.05370` 当窗，与 arXiv 合并 | 受阻 | 其他主题按所述范围检查；`FDruZlKWUb` 家族按用户授权暂停，不检查、不试镜像，不当作无命中 |
| SRC-META-AI | [Meta/FAIR Research](https://ai.meta.com/research/) + [博客日期分页](https://ai.meta.com/blog/?page=10) 及 1/08～1/11 定点检索；确认 Meta FAIR/UC Berkeley 作者的 Toto `2501.05453`，与 arXiv 合并 | 受阻 | 证实该篇及所述博客搜索，不恢复当窗 FAIR 官方论文目录 |
| SRC-QWEN | [官方归档第 4 页](https://qwenlm.github.io/blog/page/4/)与[第 5 页](https://qwenlm.github.io/blog/page/5/)向下覆盖 1 月至 12 月，核 2.5-VL、2.5-Max、1M 原文，均窗后；见 [停止位置](../_sources/daily-20250111/DISCOVERY.md#机构入口与停止位置) | 已检查 | 官网博客主题/日期切片内未发现符合项 |
| SRC-DEEPSEEK | [DeepSeek-V3 公告](https://deepseek.com/en/news/deepseek-v3/) 12/26 与[报告](https://arxiv.org/abs/2412.19437v1)，[R1 公告](https://deepseek.com/en/news/deepseek-r1/) 1/20。只核窗口内架构、训练、推理主题和近邻发布 | 已检查 | 未发现本窗入选事件；不逐笔历史 git commit |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)、[Kimi 研究目录](https://www.kimi.com/en/blog/)及[官方项目](https://github.com/MoonshotAI/Kimi-k1.5)，目录 k1.5 公告 1/20、[论文 v1](https://arxiv.org/abs/2501.12599v1) 提交 1/22，均在窗后 | 已检查 | 指定模型/Agent/长上下文历史切片，平台当前页并非历史全集 |
| SRC-TENCENT-HUNYUAN | 整源按用户指示暂停；未请求官方研究页、项目、发布或镜像 | 受阻 | 待用户明确恢复该源；不作零命中判断 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 首查，按 1/08～1/11 的 GLM 模型架构/语音/推理主题定位；代表性 [GLM-4-Voice v1](https://arxiv.org/abs/2412.02612v1) 为 2024-12 已公开技术材料 | 受阻 | 当前项目视图不提供 1/10 日档，主题补检不等同恢复；需要当期官方目录或技术发布原件 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers)、项目主题检索；[UI-TARS v1](https://arxiv.org/abs/2501.12326v1) 1/21 提交，[Seed Edge 公告](https://seed.bytedance.com/en/blog/embarking-on-the-unknown-frontiers-of-ai-bytedance-launches-seed-edge-research-program) 1/23，均不算本窗 | 已检查 | 按历史主题窄查；不以目录收录日期视为首发 |
| SRC-BAIDU-ERNIE | [官方博客](https://ernie.baidu.com/blog/zh/)、[官方项目](https://github.com/PaddlePaddle/ERNIE)，及[千帆更新记录 2025 年 1 月](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2025年1月)：1/10 的推理服务 V2 更新增加控制台创建并取得 API-KEY 的途径，保其版本事实，不评分。[ERNIE 4.5](https://arxiv.org/abs/2507.03802v1) 为窗外 | 已检查 | 公告未说明 token 作用域、权限、有效期或验证协议有变化，不由文档和获取途径推新的安全保证 |
| SRC-XIAOMI-MIMO | [MiMo 官方](https://mimo.xiaomi.com/)、[首代官方项目](https://github.com/XiaomiMiMo/MiMo) 的记录在 2025-04-26 方出现，之后才有 [5 月技术报告](https://arxiv.org/abs/2505.07608v1) | 不适用 | 本窗该登记项目尚不存在；不就小米公司其他研究作断言 |
| SRC-MINIMAX | [官方博客](https://www.minimax.io/blog)和 [S2V-01](https://www.minimax.io/news/s2v-01-release) 的当窗版本已读；单图人物引用接口有发布意义，但结果是厂商示例，没有可独立比较的训练/控制机制或评价，未评分。[MiniMax-01](https://arxiv.org/abs/2501.08313v1) 是窗后材料 | 已检查 | S2V-01 的生成实现与对照未披露，不推质量、资源代价或稳定性 |
| SRC-ARXIV | [发现、日期和 PRE 记录](../_sources/daily-20250111/DISCOVERY.md)：按 12 分类的训练、执行、多模态、Agent/推理主题作有界 DataCite/HF 补检 | 受阻 | 分类 catchup 的 90 天限制；逐篇可定日不恢复该日主列、交叉列与修订覆盖 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Search-o1: Agentic Search-Enhanced Large Reasoning Models](https://arxiv.org/html/2501.05366v1) | 2025-01-10 | 动态检索再独立提炼，检验原文直灌的推理噪声与多跳适用边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：状态相关提炼是受限 RAG 对照，不改变 Ch76 的证据权责与多轮补缺边界。 |
| [Centurio: On Drivers of Multilingual Ability of Large Vision-Language Model](https://arxiv.org/html/2501.05122v1) | 2025-01-10 | 通过分阶段语言配比和 OCR 干预，区分多语视觉语言能力的训练来源；2 + 2 + 2 = 6 | 标准完成 | 仅报告：实测配方绑定模型、翻译、脚本与分辨率，无通用可采用阈值。 |
| [Commonsense Video Question Answering through Video-Grounded Entailment Tree Reasoning](https://arxiv.org/html/2501.05069v1) | 2025-01-10 | 对候选命题做片段证实和条件分解，并用配对干扰项改写诊断答案捷径；2 + 1 + 2 = 5 | 标准完成 | 仅报告：把 VQA 干扰项改写作为有限诊断，不升级为通用视频取证或标准出题程序。 |
| [TreeKV: Smooth Key-Value Cache Compression with Tree Structures](https://arxiv.org/html/2501.04987v1) | 2025-01-10 | 在固定 KV 容量下先限制时间局部竞争，再以注意力择优，改变全局打分过度挤压某些区域的保留方式；2 + 2 + 2 = 6 | 标准完成 | 仅报告：时序局部竞争是具体淘汰器，未验证物理 paged-KV 与成本合同。 |
| [Accelerated Diffusion Models via Speculative Sampling](https://arxiv.org/html/2501.05370v1) | 2025-01-10 | 用反射极大耦合实现指定连续高斯反向核的草稿验证，并界定低拒绝成本和验收温度；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 Draft + exact verification](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#draft--exact-verification)。 |
| [Decentralized Diffusion Models](https://arxiv.org/html/2501.05450v1) | 2025-01-10 | 条件后验混合允许去噪专家独立训练，将梯度同步压力换为路由、服务驻留及全局数据准备；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 降低同步频率](../../../../books/part-04-training-system/36-distributed-training.md#降低同步频率先定义局部更新再定义聚合)。 |
| [LongProc: Benchmarking Long-Context Language Models on Long Procedural Generation](https://arxiv.org/html/2501.05414v1) | 2025-01-10 | 以跨段整合、长过程输出和可执行评分区别于单一定位式召回；2 + 2 + 2 = 6 | 标准完成 | 仅报告：与 RULER 比较改变信息分散度、输出预算和任务，作为验收对照不作长窗口普遍定律。 |
| [Compression with Global Guidance: Towards Training-free High-Resolution MLLMs Acceleration](https://arxiv.org/html/2501.05179v1) | 2025-01-10 | 缩略图负责在 crop 间分预算，crop 内综合局部细节，分别处理全局冗余与小字细节；2 + 2 + 2 = 6 | 标准完成 | 仅报告：AnyRes 与视觉 token 预算实测，非所有视觉接口的净成本结论。 |
| [An Empirical Study of Autoregressive Pre-training from Videos](https://arxiv.org/html/2501.05453v1) | 2025-01-10 | 用视频 next-token 训练同时测生成预训练和冻结特征迁移，识别层位置与 tokenizer 的作用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：是视觉表征的有限迁移对照，不给 action-conditioned 世界模型新接口。 |
| [Optimizing Distributed Deployment of Mixture-of-Experts Model Inference in Serverless Computing](https://arxiv.org/html/2501.05313v1) | 2025-01-10 | 联合选择专家副本内存与 scatter–gather 传输，在工作量和函数载荷限额变化时比较瓶颈；2 + 2 + 2 = 6 | 标准完成 | 仅报告：硬件与计价条件特定，不推常驻 GPU 在线 serving 的临界点。 |
| [ThriftLLM: On Cost-Effective Selection of Large Language Models for Classification Queries](https://arxiv.org/html/2501.04901v1) | 2025-01-10 | 成本预算下的分类集成选择不等同按单模型性价比贪心，另用一致预测条件提前停；2 + 2 + 2 = 6 | 标准完成 | 仅报告：结论绑定封闭标签、成功率可估及固定 API 账单，不能扩为开放回答路由。 |
| [Demystifying Domain-adaptive Post-training for Financial LLMs](https://arxiv.org/html/2501.04961v1) | 2025-01-10 | 分开持续预训练、指令和偏好对同域题及任务迁移的作用，并验证过程反馈制备偏好对；2 + 2 + 2 = 6 | 标准完成 | 仅报告：这个金融负载上的比较验证阶段选择，不是通用下游配方。 |
| [Step-by-Step Mastery: Enhancing Soft Constraint Following Ability of Large Language Models](https://arxiv.org/html/2501.04945v1) | 2025-01-10 | 将软约束的难度组织为可排序训练人口，用同类随机次序对照分辨 curriculum 的影响；2 + 1 + 2 = 5 | 标准完成 | 仅报告：约束计数、训练集与判分方式把适用性限定在这类指令。 |
| [Stream Aligner: Efficient Sentence-Level Alignment via Distribution Induction](https://arxiv.org/html/2501.05336v1) | 2025-01-10 | 在后续模型继续生成前提交改过的句级前缀，区别于结束后统一编辑；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部改写质量有信号，尚未认证线上中断和放行的服务合同。 |
| [Analyzing Memorization in Large Language Models through the Lens of Model Attribution](https://arxiv.org/html/2501.05078v1) | 2025-01-10 | 用分层注意力短路隔离特定逐字记忆和泛化指标的响应差异；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限组模型和评测的分层反证，不给所有 Transformer 定位记忆或作隐私保证。 |
| [SWE-Fixer: Training Open-Source LLMs for Effective and Efficient GitHub Issue Resolution](https://arxiv.org/html/2501.05040v1) | 2025-01-10 | 分开文件定位与编辑，消融显示填满检索上下文可提高召回而不改善最终修复；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定 benchmark 的召回／修复分级验收，不授真实代码仓自动发布资格。 |
| [Seeing Sound: Assembling Sounds from Visuals for Audio-to-Image Generation](https://arxiv.org/html/2501.05413v1) | 2025-01-10 | 让音画语义对齐的数据可来自分离模态库，与依赖同步采集的配对策略形成对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：替代的是语义监督供给，不是声源、相位或真实同步证据。 |
| [VoxEval: Benchmarking the Knowledge Understanding Capabilities of End-to-End Spoken Language Models](https://arxiv.org/html/2501.04962v1) | 2025-01-10 | 同批 MMLU 题目的配对音色和音频条件显示，总准确率变化小可掩盖单科目退化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成语音与指定判分链下的现象，不作真实语音或独立知识、ASR 能力结论。 |
| [Zero-1-to-G: Taming Pretrained 2D Diffusion Model for Direct 3D Generation](https://arxiv.org/html/2501.05427v1) | 2025-01-10 | 把同一 3D 对象的多视图属性对齐给 2D 扩散先验联合生成，而非渲染出图再逐个重建；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 Gaussian 品质指标及教师构造，不推通用 3D 世界状态。 |
| [ECBench: Can Multi-modal Foundation Models Understand the Egocentric World? A Holistic Embodied Cognition Benchmark](https://arxiv.org/html/2501.05031v1) | 2025-01-10 | 将静态、动态与错误前提下的作答分开，加入 blind 对照标记视觉依赖；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视频问答的构念诊断，不替闭环动作评价。 |
| [RoboPanoptes: The All-seeing Robot with Whole-body Dexterity](https://arxiv.org/html/2501.05420v1) | 2025-01-10 | 运动改变视点的策略显式接收相机姿态身份，并在控制训练中模拟整路丢失；2 + 2 + 2 = 6 | 标准完成 | 仅报告：当前平台与扰动范围下的观测鲁棒性证据，不写成安全冗余保证。 |
| [Harnessing Large Language and Vision-Language Models for Robust Out-of-Distribution Detection](https://arxiv.org/html/2501.05228v1) | 2025-01-10 | 近域和远域 OOD 的负类词表目标可冲突，去背景语义另选负类并分域评估；2 + 1 + 2 = 5 | 标准完成 | 仅报告：对象分类 OOD 具体切片，不为生成部署认证 OOD 率。 |
| [RAG-WM: An Efficient Black-Box Watermarking Approach for Retrieval-Augmented Generation of Large Language Models](https://arxiv.org/html/2501.05249v1) | 2025-01-10 | 区分生成文本水印与经检索后仍可观测的知识库所有权线索；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已知库配置下的专有检测信号，不是法律所有权或抗分布变化证明。 |
| [Jailbreaking Multimodal Large Language Models via Shuffle Inconsistency](https://arxiv.org/abs/2501.04931v1) | 2025-01-10 | 模态表现变化可让模型仍能理解而安全判断退化，提示防护需要独立核表示不变性；2 + 2 + 2 = 6 | 深入完成 | 仅报告：只保留审计设计的边界，未证系统根因，不采纳规避办法。 |
| [Reproducing HotFlip for Corpus Poisoning Attacks in Dense Retrieval](https://arxiv.org/abs/2501.04802v1) | 2025-01-10 | 攻击面评估不能假设已知真实查询，跨 retriever 迁移与同配置结果不同；2 + 2 + 2 = 6 | 深入完成 | 仅报告：只留独立检索安全测试的威胁模型，不采用攻击复现路径。 |

## 4. 证据与知识整合

### [Search-o1: Agentic Search-Enhanced Large Reasoning Models](https://arxiv.org/html/2501.05366v1)

v1 §3.2–3.5、图 2、算法 1：普通一次检索不看推理中途的新缺口。这里主推理模型生成带界符的搜索请求，取文档后另起一段推理，让提炼器结合当轮查询和已有推理链，之后只把提炼结果续接回主链。它分开了“何时、查什么”与“原文应以什么形式喂给生成”，但未让压缩文本拥有来源权。

§4.2–4.5 表 1、3 与图 3 比较直接推理、标准 RAG、带相同主模型的交互检索（RAgent）和加入提炼的 Search-o1。作者报告 QwQ-32B-Preview 在多跳任务更受益，单跳用交互检索的平均 EM 近乎不变；相对 RAgent 提炼版在作者的多跳协议中继续提高 EM。普通 Qwen2.5-32B 加搜索在部分数学或代码切片反退。结果支持在试验任务按需提炼，不证明联网证据真实、每步会引用原文、等总 token 成本获益或生产延迟更低；线上还要付外部检索、辅助生成和持续上下文成本。

对照 [Ch76 多跳检索的停止条件](../../../../books/part-07-agent/76-rag.md#多跳检索的停止条件应由-evidence-gap-驱动)，书稿已区分检索状态、继续取证与原始证据权，亦描述多轮检索和证据裁剪的联合退化；本篇独立提炼器是案例，不改这项原则。

### [Centurio: On Drivers of Multilingual Ability of Large Vision-Language Model](https://arxiv.org/html/2501.05122v1)

v1 §2.1–2.5、表 1–4：SigLIP SO400/384 + MLP + Phi-3.5 为主分析线，图像编码器在配比试验中冻结；小部分结果用 Llama 3 复核。不是用 Centurio 最终榜单倒推哪项训练有效。控制其余分配后改变指令阶段的语言数量与英语比例，支持在这些任务上扩大语言曝光而保留可观英文；固定同一 100 语种指令微调，改预训练 caption mix 时，多语 caption 对低资源语种有增益，1% 英语并未比 50% 英语稳定更强。两阶段的最优不能用一个比例替代。

OCR 另做干预：翻译问答文字不能改变图中的原脚本，故在预训练和指令数据中加合成 OCR，并比较图像编码器是否可训。表 4 的 SMPQA 显示多脚本 OCR 和解冻视觉端的收益，但非拉丁文字仍落后；384px 对密集文档任务有限，§6 还指出机器翻译对低资源语种的质量和文化知识未被充分测量。不把局部配比写成任意语言或输入分辨率的配方，也不据此声称两训练阶段的 OCR 因果已经单独隔离。

对照 [Ch27 数据配比](../../../../books/part-04-training-system/27-data.md)，不把比例当成数据质量或模型容量，按阶段的实际目标验收；本篇 OCR 与语言配置留作有限训练案例。

### [Commonsense Video Question Answering through Video-Grounded Entailment Tree Reasoning](https://arxiv.org/html/2501.05069v1)

v1 §3–5、图 2–3：把各候选答案转成陈述，先用 frame-caption 结构找候选时刻，取局部画面交给 VLM 给 entailment 分；若分解后的子树未增加证据分就停止扩大。受测最大深度 5，不把树分数当校准置信度或因果解释。§4 固定视频、问题和正确答案，仅重写干扰项，在原版和改写版上比较。表 1–2 中作者的五种开源图/视频 VLM 在改写时分数普遍下滑，局部树方法对时间/动作类较有帮助；§5.3 表 7 对比整段和人工边界（人工是上界，非部署输入），附录表 13 还报告动态树减少模型调用。

这支持在指定 NExT-QA、IntentQA、VideoMME 切片将选项偏差与取证策略拆开，不证明所有改写等难，也不证明先验是唯一退步原因。Caption、候选时刻、重复分解和 verifier 皆付费；实际运行硬件、并发、SLO 与端到端成本无此验收，不从少调用推导服务加速。

对照 [Ch66 视频评估](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视频评估先确认模态与时间信息是否必要)，当前知识已区分语言捷径和画面/时间必要性。这个仅改干扰项的有限诊断补充案例，但不足以定义通用题目生成或取证协议。

### [TreeKV: Smooth Key-Value Cache Compression with Tree Structures](https://arxiv.org/html/2501.04987v1)

v1 §3.3、§4、图 3：观察到最近位置的注意力作用比远处更细，不能据此认定所有远端 token 都无用。到达容量约束时，算法按树形遍历的配对范围只让局部条目竞争，用累积归一化注意力替换固定扔哪一边的规则；远端保粗粒度覆盖，近端不过早跟整个历史争同一全局榜。Prefill 另从末端查询取得打分再构造有界集，不能将逐步 decode 选择当作不付算力的 prefill 加速。

§5 表 1–3、图 5 验了 4K 训练的 Llama-2-7B 在 PG19/OWT2 的窗口 PPL，以及 Llama-3.2-1B-Instruct 截至 32K 的 LongBench（BF16，RTX 4090）；等 cache 条目预算对 H2O/TOVA/SnapKV 等有时更好，但 LongBench 不超过 full-attention，固定左条目的消融也不能继承分数版的表现。未测页回收、生产并发/尾延迟、跨系列注意力或任意输入长度，不把「逻辑 KV 条目更少」写成吞吐保证。

### [Accelerated Diffusion Models via Speculative Sampling](https://arxiv.org/html/2501.05370v1)

v1 §2.2、§3.1–3.3、§4、附录 A：目标是一个声明清楚的 Euler–Maruyama 离散反向过程。便宜草稿可用独立模型，也可持有上次已验状态的 score/drift 构造多个候选。目标模型并行重算候选前缀上的均值，但接受顺序仍串行，首拒后丢弃后缀。直接由剩余密度做普通拒绝采样可能抵掉加速；作者在两转移共享非零高斯协方差的设定中用反射极大耦合，说明草稿边缘和修正后目标边缘保持，并给出同一 draft/target 下的最大匹配概率。这不是相同 seed 的点对点轨迹，也不是对任意黑盒 sampler 或 deterministically zero-noise 情形的证明。

§6 表 1、附录 F.1/I/J 把 CIFAR-10/LSUN 的 U-Net、FID/IS 与目标模型 NFE 分开。作者为提高接受还试验 `τ>1`，它不保同一目标分布；不能用调温的 NFE 和画质替原 `τ=1` 严格保证签字。并行批验证、废弃后缀和额外处理仍要付费，无依据把 NFE 换成线上时延/SLO。Ch24 已借另一同类实现说明同协方差反射验证、仅提交可接受前缀、原 sampler 回退及轮次/成本区分；本篇添加的是较早独立证据及调温的反侧，不另建知识条目。

### [Decentralized Diffusion Models](https://arxiv.org/html/2501.05450v1)

v1 §3.1–3.6、附录 A：对数据分簇，给定同一 noisy state 和时间，整体条件场是各簇条件场按簇后验混合的期望。每个专家只消费对应簇数据；独立 router 用全局分簇标签学习 noisy-state posterior。没有专家训练间的同步，但仍需要公共分簇/数据可见性、router 训练及采样时权重组合。学出的 router、估计场以及 top-1 替代全后验不享有总体等式；独立训练并未复刻同步模型的参数或优化轨迹。

§4.2–4.7、表 1、图 4–8 报告 ImageNet 类条件和 LAION Aesthetics 文本条件的 DiT/PixArt 设置，固定评估参考集与 50 采样步，训练图把 router 约 4% FLOPs 纳入；同一报告中的随机分簇与语义分簇、单专家和全组合不等效。扩展的实际训练是八个 3B 专家且每专家 16 GPU；按梯度累积换算单节点耗时，不冒充原日志的八个单节点实测。Top-1 减少被激活的计算不消除全模型驻留或远程加载；蒸馏还要计前置专家训练和教师预测。Ch36 的独立专家分支已明确目标、通信阶段和驻留边界；本篇的局部等 FLOP 质量结果不能泛化为相同服务质量下跨地域净成本下降。

### [LongProc: Benchmarking Long-Context Language Models on Long Procedural Generation](https://arxiv.org/html/2501.05414v1)

v1 §3–5、表 4、附录 D：六类按程序可评分的任务从 HTML 转 TSV 到搜索轨迹，要求分散信息整合和一贯交付 500/2K/8K 不同输出档。17 个受测模型中，开放权重模型在 2K 任务已会明显退化，作者列出 GPT-4o 漏行与搜索枝错误延续的例子；RULER 上的长输入强召回不保证更短整体长度下的长过程输出。输出档同时改了某些任务难度，RULER 与 LongProc 不是等任务消融；不能只归因到注意力、生成长度或输出 budget，也不直接推导线上的吞吐。

### [Compression with Global Guidance: Towards Training-free High-Resolution MLLMs Acceleration](https://arxiv.org/html/2501.05179v1)

v1 §III–IV、表 III–VI：AnyRes 同时送缩略图与局部 crop。先用 thumbnail token 所在的空间子区分配 crop 保留比例，crop 内再将全局提示与本地注意力结合，避免均匀对待纯背景与高密文字。作者等目标预算的均匀、max 与 sum 对照，以及仅全局/仅局部消融中，单用全局会损失 VQAT 小字。表 V–VI 的 LLaVA-NeXT-7B/13B、单 A100-SXM4-80GB、MME 测量与 LLM-Viewer 估算是不同量；部分理论指标不计文字/系统 token，不能把它们直接换为端到端加速或相同画质。并发、精度和生产 SLO 未由该对照确立。

### [An Empirical Study of Autoregressive Pre-training from Videos](https://arxiv.org/html/2501.05453v1)

v1 §3、§4.1–4.9、表 3/7/8/11、图 8–9：将视频与图像编码成离散视觉 token，训练同一 decoder-only 预测后继 token；图像/视频识别和跟踪性能峰值在中层附近，末层更偏 next-token 目标。Tokenizer 对照指出 VQGAN 的感知 loss 可能带入 ImageNet 标签，不以其探针分数证明无监看无混杂。固定协议下合并数据、模型和算力得到类似语言的缩放形状，不能沿用同一指数。机器人用冻结特征接另训控制器、受限抓取试验，不是模型自身学会动作可干预转移，更没证明阻断 failure modes 或泛化至所有闭环。

### [Optimizing Distributed Deployment of Mixture-of-Experts Model Inference in Serverless Computing](https://arxiv.org/html/2501.05313v1)

v1 §III–V、图 10–14：离线预测各专家处理的 token 数，用内存/副本规划和 direct、indirect 串并行 scatter–gather 去选函数部署；控制堆叠在原 router 的选择之外，不改专家概率语义。Fig. 11 中 256 token 的小负载较适直接传输，扩大后 payload 上限和载入/预热摊销改变选择；Fig. 13 的 BO 效果有仿真成分，不能都读成 AWS 在真实流量测量。Fig. 14 的 AWS Lambda 与双 64 核 EPYC 比较是 10,240 token、BERT/GPT-2 MoE 等，报告 MoE 层账单与全模型吞吐分项；较低费用有较低吞吐反侧。不能用其单场景账单替换长 decode、真实并发、精度或尾延迟 SLO，也不是对常驻 GPU 集群的优势声明。

### [ThriftLLM: On Cost-Effective Selection of Large Language Models for Classification Queries](https://arxiv.org/html/2501.04901v1)

v1 §3–4 定义给定标签、估计模型成功率的加权聚合目标，给出非次模反例；动态规划近似是该概率模型下的结论，不是任意相关模型族保证。候选组合已定后，若未查询的模型也不能改变领先标签，才可停止请求；这不是任意置信度阈值。§6 图 3–5 用 Headlines、AGNews、Overruling、SciQ、HellaSwag 等受限输出和既有 API 价格，比较预算内分类准确率；部分任务性能低于 FrugalGPT，后者有两项实验 OOM 且预算定义不同。未来扣费、API 变更、错误相关和开放输出都不能继承这项近似或逐请求节省。

### [Demystifying Domain-adaptive Post-training for Financial LLMs](https://arxiv.org/html/2501.04961v1)

v1 §3.2–3.5 图 3–9、附录 D：以 Llama3-8B-Instruct 为基座，分别比较 CPT、指令训练、联合/顺序配置和同域/混合偏好；同域指令提高已覆盖题型不自动迁移，联合阶段和适配数据重采样的结果支持分别量化遗忘与新任务表现。合成偏好另比较只看终局与用过程错误位置制备修正样本，特定推理切片有增益。表 6 中完整模型在一些保险任务上加偏好反而下降；部分指标使用 GPT-4o 评分，各阶段数据质量/比例与全参/LoRA条件不同，不据此宣称联合训练总优或金融专业可靠。

### [Step-by-Step Mastery: Enhancing Soft Constraint Following Ability of Large Language Models](https://arxiv.org/html/2501.04945v1)

v1 §3–4.5：软约束不能只靠可执行语法检查。作者逐级加约束、用 judge 重排响应得到偏好样本，再按约束数量推进 DPO；固定基础模型时比较 SFT、DPO、有无 judge、随机次序及课程。FollowBench/IFEval 和图 4–5 支持在所设条件从易到难对难度较高层有效；附带的 judge 构造、交叉评测和不同约束类型仍可能有偏差，计数也不是普适难度。此证据不到任意复杂指令和真实聊天的效果。

### [Stream Aligner: Efficient Sentence-Level Alignment via Distribution Induction](https://arxiv.org/html/2501.05336v1)

v1 §2–4、图 3–6 与表 1：下游编辑器为当前后缀句生成偏好导向替代，上游在替代后缀而非原句上继续。这会改变实际条件分布，不能包装成对原解码的 exact verification。作者比较连续修正、不同修正轮次和模型大小，在数学与 helpful/harmless QA 的结果中有轮次效应，持续生成版与逐句版的效果也因任务而变。对同大小的既有 Aligner 的局部时间结果不等于对不加修正的 baseline 降本；额外调用、句界延迟和 judge 偏差存在，未证明线上不可撤销流式交付和安全策略。

### [Analyzing Memorization in Large Language Models through the Lens of Model Attribution](https://arxiv.org/html/2501.05078v1)

v1 §3.2–3.3 用固定其他子层的 attention bypass 改动单块，理论分析给干预前后输出差异的条件界，不把某层定义成所有记忆的位置。§4.2、图 1–6 与附录 A 在 Pythia、GPTNeo 多尺寸上分别观察逐字记忆分数和下游任务：后块干预能降所测记忆而相对保留任务，早块干预可毁语言连贯性；效应随层位、指标和模型变化。没有测新的架构、所有隐私事件或真实攻击面；PPL 或一句未逐字复现也不是用户级安全保证。

### [SWE-Fixer: Training Open-Source LLMs for Effective and Efficient GitHub Issue Resolution](https://arxiv.org/html/2501.05040v1)

v1 §3–5、表 2–4：BM25 找粗候选，再让 7B 模型读文档式文件线索找目标、72B 编辑器产 patch。表 2 的默认 64K 并不总用满（README 与至多 30 文件）；填满提高召回却降精度，在表 4 端到端没有相应增益。编辑器消融表 3 的 gold defective files 是定位上界，不能与普通检索输入混比。Lite/Verified 的一次评测依据测试套件，不等任意仓库、代码可维护性、实时成本或已通过人工发布。

### [Seeing Sound: Assembling Sounds from Visuals for Audio-to-Image Generation](https://arxiv.org/html/2501.05413v1)

v1 §3–4、表 1 与附录 A：从图像提取可能发声的对象和动作，去分离的带描述声音库找对应录音，再用配对音频表征调适预训练图像生成器。音量混合案例只是受限合成数据学习到的条件行为；音源配对可能符合场景概念却非同一事件、方向或声学空间。作者把已见测试集和未见分开，且记有对照在训练中见过某些测试数据，不拿混合均值归因数据策略。部署需要真实同步、声源定位或音画因果时仍需配对的真值。

### [VoxEval: Benchmarking the Knowledge Understanding Capabilities of End-to-End Spoken Language Models](https://arxiv.org/html/2501.04962v1)

v1 §3–4 把同一批 MMLU 四选一题合成为六种 TTS 音色；语速、音高、噪声等声学扰动以未变换的 Alloy 为配对基线，题目和选项不变。语言风格另作一组，会改写题干而保留选项，不能合并成纯声学干预。五个受测语音模型的回答先经 Whisper large-v3 转写，再以字符串匹配抽取选项判分；提示用同音色的五个示例，输入截到末尾 80 秒。

表 3–4 中 GLM-4-Voice 的 Alloy→Shimmer 总准确率为 37.63%→38.15%，但同一对照的社会科学组为 38.58%→45.96%；图 2 在 56 科目上分别比较音色极差与 Alloy 扰动差，支持不能用总体均值判每个科目的稳定性。该结论只绑定合成语音、五模型、提示/截长和这条判分链；分差不能单独归因输入识别、模型知识或输出转写与抽取，不外推真实说话人。作为监测分组的案例仅报告，不修改 Books。

### [Zero-1-to-G: Taming Pretrained 2D Diffusion Model for Direct 3D Generation](https://arxiv.org/html/2501.05427v1)

v1 §3–4、表 1–3：同一 Gaussian 对象的几何/外观属性映为对齐的图像组，引入跨视图和跨属性注意力，再单独调 VAE decoder 保住渲染所需属性。GSO 的模块消融显示属性不对齐和解码器重构误差分别影响多视角渲染；图形好看不等可重建 splat。监督属性图经 G-Objaverse 与 LGM 产生，单视图仍不能确定遮挡几何。表 2 的训练效率跨方法、码率和数据条件，不当相同资源预算下普适省算。

### [ECBench: Can Multi-modal Foundation Models Understand the Egocentric World? A Holistic Embodied Cognition Benchmark](https://arxiv.org/html/2501.05031v1)

v1 §3.1、§4.1–4.5、表 2–5：按观察静态、动态变化、错误/歧义前提等切分，并测 GPT-4o 不看视频时的 blind 基线，以揭示题目可从常识或选项猜测的底噪。视频有助于判断不等于每道题对视频必要；封闭题居多，开放评分和人工一致性另有条件，不能把它们当同一尺度。支持把视频观察能力、澄清行为和闭环控制验收分开，不授开放环境动作的成功率。

### [RoboPanoptes: The All-seeing Robot with Whole-body Dexterity](https://arxiv.org/html/2501.05420v1)

v1 的 Whole-Body Visuomotor Policy、Blink Training 与评估消融把同一具身平台的多路图像与相机位姿编码绑定，并比较头部、颈部、外置视角、去位姿和去 blink 训练。在窄空间、扫取和收纳试验中，动态视点与整路缺测的处理影响结果；作者模型受的是独立随机丢帧，并不覆盖整段遮挡、共因断连、延时相关与所有材质。部署仍需传感完整性、可达性和人工/规则验证，不由消融推演任一硬件构型的安全保证。

### [Harnessing Large Language and Vision-Language Models for Robust Out-of-Distribution Detection](https://arxiv.org/html/2501.05228v1)

v1 表 2–5、图 3：将语言模型给出的上位类别和背景描述分别编码，做背景去除后择 WordNet 负类；ImageNet/OpenOOD 的 split 把近域相似类别和远域样本分开。作者的描述长度、去背景和 few-shot 对照中，近远域对选择不同敏感，不能用远域 AUROC 最优配置代近域门槛。语料构造、CLIP、阈值和验证域均正相关于适用范围；这是视觉检测现象，不证明大语言模型遇 OOD 可自动拒绝。

### [RAG-WM: An Efficient Black-Box Watermarking Approach for Retrieval-Augmented Generation of Large Language Models](https://arxiv.org/html/2501.05249v1)

v1 §3–5：原问题是生成文本被改写后，输出格式水印可能消失。作者比较在受控知识库上作防御性所有权识别、干净库误报和普通问答效用；五类 QA 数据、不同 retriever/LLM 下的验证结果只对声明的嵌入和访问假设成立。探测信号被生成器遵从不证明复制链、法律归属或未知部署误报率；合成信号还可能污染正常证据。因此只借它区分检索层和输出层的验证对象，不留实操方案。

### [Jailbreaking Multimodal Large Language Models via Shuffle Inconsistency](https://arxiv.org/abs/2501.04931v1)

安全例外核 exact-v1 §3 的理解/安全诊断及 §5 的设置和评价结果。相同语义的多模态输入在某些表示变化下，理解测试和输出安全评级没有共同保持；这足以提醒验收成对测内容理解与安全，不能用单一危害 judge 的分差诊断哪一层出错。开源和闭源样本、三个研究基准及作者判分都不是全流量和版本外真实发生率。不复现、保留或采用绕过方法。

### [Reproducing HotFlip for Corpus Poisoning Attacks in Dense Retrieval](https://arxiv.org/abs/2501.04802v1)

安全例外核 exact-v1 §4 与 §5.2–5.4 的设置及反证：按查询是否被已知、检索器家族及数据拆分，作者发现同配置有风险不意味着跨系统同等风险；较新或不同 retriever 结果与单原实验不同。榜单与排名指标不等于最终 Agent 已采用该文本，较弱的跨系统结果也不免除索引来源门、离线测试和独立追踪。因此只保留防御评估必须冻结相应模型、查询人口、语料版本的结论，不提供复现步骤。

## 5. 缺口与下一步

- 本窗终态保留项：arXiv 历史分类公告及修订入口返回 90 天限制，Z.ai 当前目录无 1/10 官方日档，Meta 博客与作者论文不恢复当窗 FAIR 官方目录。需对应日期公告、官方归档或可信当期快照，定点重开缺少部分。可单篇用 [原件与声明](../_sources/daily-20250111/DISCOVERY.md) 核验，但不得以新 DOI 命中代替公告、交叉列和旧稿修订；这些缺口不支持正面证据、Books 或无遗漏断言。
- 暂停项：腾讯混元整源、Google/OpenReview 家族 `FDruZlKWUb` 未检查，不进入候选或 Books。用户恢复后仅重开这两项。
- [EMMA](https://arxiv.org/abs/2501.05444v1)：有更早的同核心项目正文与页面部署对象，日期归属仍核；正式 arXiv 正文的可界定日不是该家族全球首次公开日。在早期 deployment 可见状态或正式公开记录确认前不在本窗采用，也不写入 Books。
- [TREAD](https://arxiv.org/abs/2501.04765v1)：切分/回注训练 token 的候选增量清楚，但公式允许 1/09 或 1/10；当前 [日期原件与限制](../_sources/daily-20250111/DISCOVERY.md#首公开冲突) 不支持据此采用。仅需确切的历史官方公告或作者发布原件，重新判本项，不重启全部来源。

## 6. 复核

复核者：`/root`（独立于报告作者；首批准入、分批证据与整日验收）。
结论：通过

独立核 14 个每日来源的查询/停止范围和 25 个入选家族的日期、关键证据和处置。前三批为 3 + 7 + 14 项，分别核同模型提炼与训练阶别对照、局部 KV 竞争与扩散反向核条件、精确 v1 与各项关键对照；安全材料限于防御证据。抽检包括 CNN ASIC、LLM 政治网络与固定机器人控制等不符合贡献范围的材料，R3GAN 和代码补全等同核心早发，Baidu 凭据入口和 MiniMax 演示等只有版本事实，以及 VoxEval 的评估构念。VoxEval 是抽检漏项，改列第 25 项；读回 v1 §3–4、表 3–4 及同日 DOI 上界，确认仅报告。EMMA 因出现更早同核心正文而退出确定分母；TREAD 日期跨界，Meta 目录/历史公告等限制已隔离。重新核 Ch24 连续草稿核的 exact verification、Ch36 独立训练与聚合的边界均已承载，不改书。报告校验与 42 项窗口测试通过；宽索引未逐项验读，不把抽检等同历史全覆盖。
