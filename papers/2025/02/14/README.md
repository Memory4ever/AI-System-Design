# Daily Research — 2025-02-14

**规范：** V3
**窗口：** 2025-02-13 ～ 2025-02-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T15:14:19+08:00

## 1. 结论

本窗最值得保留的是**蒸馏的账从哪里开始算**：已有教师、仍要生成 soft targets、或要为唯一学生从零训练教师，是不同的比较协议。固定学生尺寸后，账本变化足以改变直接监督和蒸馏的选择；已在 Ch29 补入这项差额并对实际书稿做了写后复核。推理侧把近似读、动态搬移和异构部署拆开考量：减少 V 读取、节省显存、提高每美元吞吐是三个不同结果，都不自动成为端到端 SLO 或生产保证。

官方 arXiv 历史目录本窗分段有 447 个 New/Cross 条目，作为主题检索的边界，不是 447 份逐项审阅。筛出 39 个本窗家族，1 项深入完成、38 项标准完成。范围内的历史索引缺口、用户暂停范围及窗外线索见 §5；没有按目录命中数主张无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与 [Model Spec 更新](https://openai.com/index/sharing-the-latest-model-spec/) 的邻窗发布；官方公告标 02-12 | 已检查 | 未发现本窗另一实质技术事件；不将后见版本补到本日 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 的 02 月模型、Agent、评估切片；[Economic Index](https://www.anthropic.com/research/the-anthropic-economic-index) 02-10，[extended thinking](https://www.anthropic.com/research/visible-extended-thinking) 02-24 | 已检查 | 此切片无本窗入选 |
| SRC-GOOGLE-AI | [DeepMind Publications 页 3](https://deepmind.google/research/publications/page/3/) 02 月邻项及 [Research Publications](https://research.google/pubs/) 的主题定点；PAR 的 02-12 条目为书目、题摘，下载指回 arXiv；同期作者原件与 arXiv 合并 | 已检查 | 不把书目日期当独立正文公开；同步作者统计不重复计数 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 与 FAIR 的模型、注意力、部署主题定点；本窗作者原件 CoCoMix、Saap、SHARP 合并为各自 arXiv 家族 | 已检查 | 当前主页不是完整历史 release 日历；无独立新事件被确认 |
| SRC-QWEN | [Qwen Blog 第 3 页](https://qwenlm.github.io/blog/page/3/) 五项中最早 02-25，[第 4 页](https://qwenlm.github.io/blog/page/4/) 五项中最新 01-28；原始 [Qwen2.5-VL](https://qwenlm.github.io/blog/qwen2.5-vl/) 01-26，[技术报告](https://arxiv.org/abs/2502.13923v1) 不在窗口 | 已检查 | 此切片无本窗发布 |
| SRC-DEEPSEEK | [Research & News](https://deepseek.com/en/news/) 与 [R1 原始发布](https://deepseek.com/en/news/deepseek-r1/)；以本窗 arXiv 主题定点核作者归属 | 已检查 | 第三方以 DeepSeek 为对象的分析不是 DeepSeek 发布 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 的可见模型/Agent 目录最早至 02-17，定点核 [Kimi-k1.5 原件](https://github.com/MoonshotAI/Kimi-k1.5)、[v1 预印本](https://arxiv.org/abs/2501.12599v1) | 受阻 | 现存 Blog 不覆盖目标日，已知早期原件不补目录 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源及关联或不可隔离材料，本轮不访问该源、搜索或镜像 | 受阻 | 授权范围排除；不作零命中，也不作为缺源重试 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[GLM-4 正式仓库 Project Updates](https://github.com/zai-org/GLM-4#project-updates) 与[发布说明](https://docs.z.ai/release-notes/new-released)；主题切片的可核历史节点为 2024-06 与 2025-04 | 受阻 | 现时索引与具体模型节点之间缺可核目标日原始清单 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers) 与 [AI Infra Blog](https://seed.bytedance.com/en/blog_list/ai-infra)、[Frontier Research](https://seed.bytedance.com/en/blog_list/frontier-research) 的 02 月邻项；02-12 稀疏架构条目不算本日新事件 | 已检查 | 无本窗独立入选；不扫描暂缓领域 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 与 [ERNIE 仓库](https://github.com/PaddlePaddle/ERNIE) 的公开模型/报告切片；[ERNIE 4.5 技术报告](https://ernie.baidu.com/blog/publication/ERNIE_Technical_Report.pdf) 标 06-29 | 受阻 | 当前技术目录和后续报告不覆盖目标日 |
| SRC-XIAOMI-MIMO | [MiMo 首个开源模型说明](https://github.com/XiaomiMiMo/MiMo) 与[小米官方 2025 中期报告](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11) 核对首次发布在 2025-04 | 不适用 | MiMo 公开系列尚未开始 |
| SRC-MINIMAX | [Research](https://www.minimax.io/blog)、[Agent 技术博客](https://agent.minimax.io/docs/techblog) 与作者原始 [MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) 01-15、[Image-01](https://www.minimax.io/news/image-01) 02-28 | 受阻 | 确认了两邻窗原件，现行目录不能补全目标历史日 |
| SRC-ARXIV | [历史 cs/recent 固定页](https://web.archive.org/web/20250215015346id_/http://www.arxiv.org/list/cs/recent?skip=407&show=2000) 的 Thu, 13 Feb 2025 分段，12 分类按主题检索与补检，按 ID 去重；[发现记录](../_sources/daily-20250214/DISCOVERY.md) | 受阻 | New/Cross 部分已检查；必要历史 Replacements 分段未恢复，隔离见 §5 |
| SRC-OPENREVIEW | 只在有具体会议公开/实质修订触发时定点；没有另行触发的必要原件 | 未触发 | 用户暂停的单一材料家族不访问、不泛化到此源其他材料 |

## 3. 候选与判断

以下均为官方历史目录落窗的 v1 事件；同一家族的跨分类、机构索引和后续版本不另计。分数按 Design Delta + System Reach + Durability 书写，证据和边界见 §4。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Poly-Autoregressive Prediction](https://arxiv.org/html/2502.08646v1) | 2025-02-13 | 交错多实体输入不等于交错预测目标，保主体身份与同主体下一时刻；2+1+2=5 | 标准完成 | 仅报告：有观测的实体预测，未验证闭环世界状态 |
| [Re3Sim](https://arxiv.org/html/2502.08645v1) | 2025-02-13 | 真实几何、合成物理与混合渲染分别约束数据迁移；2+2+2=6 | 标准完成 | 仅报告：桌面仿真迁移的局部对照 |
| [Utility Engineering](https://arxiv.org/html/2502.08640v1) | 2025-02-13 | 检验问卷的独立偏好能否拟合同一效用并泛化；2+1+2=5 | 标准完成 | 仅报告：仅问卷可预测性，不从中推真实目标 |
| [Cross-Lingual Semantic Discrimination](https://arxiv.org/html/2502.08638v1) | 2025-02-13 | 用语义错误而表面相近的干扰项对照 direct/pivot 召回；2+1+2=5 | 标准完成 | 仅报告：特定语对及域 |
| [Robot Data Curation with Mutual Information Estimators](https://arxiv.org/html/2502.08623v1) | 2025-02-13 | 辨别状态覆盖与给定观测的动作一致性；2+2+2=6 | 标准完成 | 仅报告：观察空间上的局部过滤证据 |
| [Distillation Scaling Laws](https://arxiv.org/html/2502.08606v1) | 2025-02-13 | 固定学生尺寸，教师预训练和 logits 费用分账后会改变直接监督/蒸馏选择；3+2+2=7 | 深入完成 | 整合：`TRAIN-SFT` [Ch29 教师、目标与 Prefix](../../../../books/part-04-training-system/29-sft.md#distillation-不是teacher-越强越好) |
| [TV/SNR Disentangled Scheduling](https://arxiv.org/html/2502.08598v1) | 2025-02-13 | 独立控制整体方差与信噪比，构建匹配 SNR 的 schedule 对照；2+2+2=6 | 标准完成 | 仅报告：通用推导及有限图像任务，不包含科研领域应用 |
| [Quality-Aware Decoding](https://arxiv.org/html/2502.08561v1) | 2025-02-13 | 训练可对不完整翻译评分的 QE 并向前移动剪枝；2+1+2=5 | 标准完成 | 仅报告：翻译目标与搜索预算的条件性对照 |
| [LLMs can implicitly learn from mistakes in-context](https://arxiv.org/html/2502.08550v1) | 2025-02-13 | 错误示范有效不代表显式纠正理由净增益；2+1+2=5 | 标准完成 | 仅报告：指定数学提示及实例分布 |
| [LLM Pretraining with Continuous Concepts](https://arxiv.org/html/2502.08524v1) | 2025-02-13 | SAE 概念既做监督又成为中层下一 token 的条件；2+2+2=6 | 标准完成 | 仅报告：特定规模预训练、样本效率非墙钟 |
| [Revisiting 3D LLM Benchmarks](https://arxiv.org/html/2502.08503v1) | 2025-02-13 | 改变输入信息来源检验任务是否需要原声称的 3D 信息；2+2+2=6 | 标准完成 | 仅报告：有限协议的诊断结果 |
| [mmE5](https://arxiv.org/html/2502.08468v1) | 2025-02-13 | 对合成跨模态训练集进行生成、自评与真实图像锚定对照；2+2+2=6 | 标准完成 | 仅报告：局部数据和底座 |
| [Better Embeddings with Coupled Adam](https://arxiv.org/html/2502.08441v1) | 2025-02-13 | token 独立二阶矩影响 embedding 均值，共用统计可恢复整表抵消；2+2+2=6 | 标准完成 | 仅报告：不以几何改善代替训练和任务验收 |
| [Top-Theta Attention](https://arxiv.org/html/2502.08363v1) | 2025-02-13 | 校准阈值和补偿替代排序选 V；2+1+2=5 | 标准完成 | 仅报告：不是整份 KV 淘汰或硬预算 |
| [Inference-time sparse attention with asymmetric indexing](https://arxiv.org/html/2502.08246v1) | 2025-02-13 | 键分区与查询路由分训，消解一部分 Q/K 分布失配；2+2+2=6 | 标准完成 | 仅报告：单头计时不作部署采用依据 |
| [The Danger of Overthinking](https://arxiv.org/html/2502.08235v1) | 2025-02-13 | 交互任务预算应看执行反馈与计划推进，不只看推理 token；2+2+2=6 | 标准完成 | 仅报告：既有框架和任务的相关证据 |
| [EcoDatum](https://arxiv.org/html/2502.08211v1) | 2025-02-13 | 质量分数与去重不独立，同一重复组可优先保质量而非随机留样；2+2+2=6 | 标准完成 | 仅报告：未证明全训练规模净收益 |
| [Memory Offloading for LLM Inference with Latency SLO Guarantees](https://arxiv.org/html/2502.08182v1) | 2025-02-13 | 对实际形状 profile 并协调争用的 PCIe 带宽，再选 offload 间隔；2+2+2=6 | 标准完成 | 仅报告：局部策略，不把标题 SLO 当普遍保证 |
| [Enhancing LLM Character-Level Manipulation](https://arxiv.org/html/2502.08180v1) | 2025-02-13 | 同一个字符串改变分段粒度，字符探针与操作结果会变；2+1+2=5 | 标准完成 | 仅报告：受测字符级任务 |
| [SycEval](https://arxiv.org/html/2502.08177v1) | 2025-02-13 | 用前后独立判定把向正确修正与随用户改错分开；2+1+2=5 | 标准完成 | 仅报告：仅数学切片、无真实部署频率结论 |
| [LowRA](https://arxiv.org/html/2502.08141v1) | 2025-02-13 | 低比特基座微调须联合优化映射、混精度与解包 kernel；2+2+2=6 | 标准完成 | 仅报告：报表中平均基础权重位宽不作端到端容量 |
| [In-Context Learning of Linear Dynamical Systems](https://arxiv.org/html/2502.08136v1) | 2025-02-13 | 可构造的多层上界与受限单层下界拆开；2+1+2=5 | 标准完成 | 仅报告：稳定线性系统的构造，非真实 LLM 最低深度 |
| [Selective Self-to-Supervised Fine-Tuning](https://arxiv.org/html/2502.08130v1) | 2025-02-13 | 多个正确解时合格的自产答案可替换单一参考；2+1+2=5 | 标准完成 | 仅报告：外部等价校验仍是必要条件 |
| [Cognify](https://arxiv.org/html/2502.08056v1) | 2025-02-13 | 按预算嵌套搜索流程结构、步骤及参数；2+2+2=6 | 标准完成 | 仅报告：依赖任务评价器与搜参成本 |
| [WorldGUI](https://arxiv.org/html/2502.08047v1) | 2025-02-13 | 同一用户目标、不同初始状态可需要不同执行轨迹；2+2+2=6 | 标准完成 | 仅报告：特定环境及评价器 |
| [Break the Checkbox](https://arxiv.org/html/2502.08045v1) | 2025-02-13 | 选项顺序、答复自由度及不可分类率会改变对齐测量；2+1+2=5 | 标准完成 | 仅报告：样本文化组有限，不能作模型或社会真值 |
| [Franken-Adapter](https://arxiv.org/html/2502.08037v1) | 2025-02-13 | 目标语言 embedding 与指令主干可分别适配，组合后仍需生成任务回归；2+2+2=6 | 标准完成 | 仅报告：只验证有相容来源的检查点 |
| [Speculate, then Collaborate](https://arxiv.org/html/2502.08020v1) | 2025-02-13 | Draft/assistant 路径用于能力融合，不保 target 分布；2+2+2=6 | 标准完成 | 仅报告：主动改分布的实验，不能继承无损性质 |
| [Towards Training One-Step Diffusion Models Without Distillation](https://arxiv.org/html/2502.08005v1) | 2025-02-13 | 去教师 score 与去预训练初始化是不同目标，随机起点仍可能塌缩；3+1+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 少步蒸馏的初始化与训练目标分责](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#few-step-distillation-要在-student-实际访问的状态上验收) |
| [Training Sparse Mixture Of Experts Text Embedding Models](https://arxiv.org/html/2502.07972v1) | 2025-02-13 | 对比学习的批次/负样本与上采样层数影响稀疏 encoder 比较；2+1+2=5 | 标准完成 | 仅报告：密集对照反例，不授通用路由质量 |
| [ReTreever](https://arxiv.org/html/2502.07971v1) | 2025-02-13 | 用可学习树生成不同粒度的检索表示，联合比较表示大小、代价与召回；2+2+2=6 | 标准完成 | 仅报告：固定 encoder 的受测检索任务 |
| [Intrinsic Bias in Vision-Language Encoders](https://arxiv.org/html/2502.07957v1) | 2025-02-13 | 跨模态 bias 指标及下游关联依赖刺激、数据与任务；2+1+2=5 | 标准完成 | 仅报告：观察性比较 |
| [HexGen-2](https://arxiv.org/html/2502.07903v1) | 2025-02-13 | 异构拓扑下联合选择 P/D 角色、并行与 KV 流；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-PD-DISAGGREGATION` [Ch55 固定比例和带宽不是一个旋钮](../../../../books/part-05-inference-system/55-pd-disaggregation.md#xpyd-capacity-不是固定比例) |
| [TransMLA](https://arxiv.org/html/2502.07864v1) | 2025-02-13 | 将头重复从激活移到权重，再区分满秩改写和另行压缩；2+1+2=5 | 标准完成 | 仅报告：v1 小规模，不能用后版倍率 |
| [BalanceKV](https://arxiv.org/html/2502.07861v1) | 2025-02-13 | 有界流式数据结构与 softmax 比值误差共同约束删减；2+1+2=5 | 标准完成 | 仅报告：不从空间界替代硬件成本 |
| [Understanding Classifier-Free Guidance](https://arxiv.org/html/2502.07849v1) | 2025-02-13 | 理想高维下 CFG 的作用与失真时段可分离；2+1+2=5 | 标准完成 | 仅报告：精确分数的受限分布，不宜推广 |
| [SHARP](https://arxiv.org/html/2502.07832v1) | 2025-02-13 | 层权重复用并加恢复参数，参数 IO 和执行次数不同账；2+2+2=6 | 标准完成 | 仅报告：移动设备局部执行证据 |
| [Captured by Captions](https://arxiv.org/html/2502.07830v1) | 2025-02-13 | 以训练中有/无该图文对对比跨模态对齐，而非单编码器异常分数；2+1+2=5 | 标准完成 | 仅报告：非训练数据提取或隐私保证 |
| [Implicit Language Models are RNNs](https://arxiv.org/html/2502.07827v1) | 2025-02-13 | 将非线性状态转移放入隐式 fixed-point；并行近似训练与顺序执行分开；2+2+2=6 | 标准完成 | 仅报告：有界迭代、能力和真实算力尚不等价 |

## 4. 证据与知识整合

### [Poly-Autoregressive Prediction](https://arxiv.org/html/2502.08646v1)

v1 §3.1–3.4、Fig. 3、Tables 1/3/5 比较同一小型 decoder 的 ego-only AR、交错序列的普通 next-token 与保 agent ID 的同主体下一时刻预测。AVA 中只拼多人的普通 AR 反退；nuScenes 的位置编码、选邻居与 DexYCB 的手部输入不是同一个增量，§11.4 把三个主体增至十个也未继续改善。这里依赖每帧检测与可跟踪身份；预测别人的可见轨迹不是可控转移、因果识别或闭环安全。

### [Re3Sim](https://arxiv.org/html/2502.08645v1)

v1 §3.2–3.5 用简化恢复网格做碰撞、用真场景背景与前景模型混合渲染，再在模拟中采专家动作。§4.2–4.5 的渲染/仿真对照和 Table 2 的 20 次无重试桌面实测说明模拟数据有迁移资格；真实数据与模拟训练样本数并不相同，默认摩擦、质量及场景校准误差都未解，渲染指标和单任务模拟—真机相关性不能代替真实动作验证。

### [Utility Engineering](https://arxiv.org/html/2502.08640v1)

v1 §3.2–3.3、§4.1、Figs. 6–7 与附录 C 从重复/独立的成对问答估标量效用，再查不同表述的稳定性与三元偏好环；图中的低循环与更一致只是该问卷和解码协议的结构性质。所问选择、生成样本及估计模型共同定义测量，不能据此断言存在真实持久意图、一般效用最大化或外部行为安全；不采用干预个案。

### [Cross-Lingual Semantic Discrimination](https://arxiv.org/html/2502.08638v1)

v1 §3.1–3.3、Table 2/Limitations 独立保留真实平行句，用合成而经抽检的表面近邻诱饵测试 R@1。德法新闻切片中 LaBSE 的直接对齐优于英译桥接，M-E5-base 的桥接反而改善；部分失败来自英译泛化掉区别。可迁移的是把 lexical similarity 与语义等价分开的对照，不是按模型训练目标断言 pivot 得失；仅这两种语言、文本域、生成干扰项和翻译模型。

### [Robot Data Curation with Mutual Information Estimators](https://arxiv.org/html/2502.08623v1)

v1 §IV–V 将观测状态覆盖与条件动作熵分开，以 VAE 表征上的 kNN 估计轨迹对二者的贡献。§VI-D–E、Figs. 8–11 检查等过滤比例的 RoboMimic 对比及有限真机回合；测得更高的 BC 成功率不等于所有低频或多模态动作有害。§VII-A 提醒边缘新状态可能是离群点，贪心一次打分也不等于逐条删除后重估；新传感器改变观察集，必须重做过滤和控制回归。

### [Distillation Scaling Laws](https://arxiv.org/html/2502.08606v1)

v1 §4.1 的 143M～12.6B 稠密 MHA decoder、4096 上下文、English C4 不同 teacher/student split、全词表 soft target、温度 1 支持相同模型族内的拟合。§5.2–5.3、Table 2、Fig. 8、附录 D.4 的 Eq. 29/Fig. 17 比较同一目标学生尺寸：学生训练始终入账；生成 logits 与预训练教师分别作为可变项，与普通直接监督共五条曲线。已有教师但要算 logits，与已能复用配对软目标不同；两类均可在有限预算段胜直接训练，但若专训教师只产一学生并支付前向，作者拟合比较中直接训练通常更合算。交点依学生尺寸而变，极高预算只是拟合外延和数据重复条件下的估计。Appendix A 明示 sequence-level/hard distillation、推理任务与其他语料未得相同支持。

整合进 [TRAIN-SFT / Ch29 教师与目标](../../../../books/part-04-training-system/29-sft.md#distillation-不是teacher-越强越好)：实际书稿位于蒸馏目标定义之后、独立任务回归之前。新增三笔预算与目标可复用条件，不把多学生摊销说成实测，也不把 FLOPs 当存储 I/O、墙钟或下游能力；不适配时保留直接监督。报告作者不是该段 Books 作者，已从磁盘独立顺读前后及核查链接和实际 diff。

### [TV/SNR Disentangled Scheduling](https://arxiv.org/html/2502.08598v1)

v1 §3.1–3.3 给出以总方差和单调 SNR 分别参数化的加噪核，并构造固定 SNR 而改总方差的对照。仅采用 §4.2–4.3、附录 D.2 的生成图像对比：固定少步时部分高方差轨迹可换为方差保持轨迹，结果仍受训练权重、solver、步数与评价限制；曲率/密度支集仅解释可能原因，不是精确误差证明。科研领域实验没有进入本次审阅或结论。

### [Quality-Aware Decoding](https://arxiv.org/html/2502.08561v1)

v1 §2.2 用 MQM 的错误跨度在单向模型训练 prefix QE，让缺失的后缀不被当成翻译错误。§4.1–4.4/Table 1 对照 Tower 原解码、25 个候选的成品 rerank 和 top-5×5 的联合搜索，并检查句级与文档级。更好指标属于模型、语对、beam 设置和打分器；评分调用负担不等价，不能称同墙时的普遍 LLM 解码改进。

### [LLMs can implicitly learn from mistakes in-context](https://arxiv.org/html/2502.08550v1)

v1 §3–4、§5.1/Tables 1–2 比较仅正确例、显式纠错与错误/正确配对，CoT+ 拓展正确示范以控制提示长度，API 贪心仍多次运行。局部数学题上，配对本身可比额外纠错理由有效；上下文长度不是唯一因素，但纠错理由的质量与覆盖仍可能混杂。没有核证 agent 反馈、监督微调或一般模型应删除理由。

### [LLM Pretraining with Continuous Concepts](https://arxiv.org/html/2502.08524v1)

v1 §2.2 将预训 SAE 的高归因概念做辅助分类目标，再把预测概念加权成连续向量交错进后层；生成不需要从教师提同批标签。§3.1 的各规模同 token 对照及 §3.3 的小规模 attribution、去掉 interleave、同层 pause token 和 KD 对照限定了差别。需要付教师/SAE 制备、标签、序列扩展和训练成本；省 token/可局部 steering 不是等总算力优势或概念已可信可解释。

### [Revisiting 3D LLM Benchmarks](https://arxiv.org/html/2502.08503v1)

v1 §2–3/Tables 1–2 把点云渲染成一个或多个视角再输入 Qwen2-VL/GPT-4o，对照点云模型在 3D MM-Vet、ScanQA、SQA3D 等的表面得分；§4–5 对视野外和位置相关问题给失效例。能从受限单/多视角完成题，只说明题目可能不要求完整三维表示；视角渲染与原数据、少样本和受训 baseline 都不同，不可推 2D VLM 普遍胜 3D。

### [mmE5](https://arxiv.org/html/2502.08468v1)

v1 §3.2 先生成多任务/模态组合，再利用真实图像及生成文本的自评修正，训练多语言 embedding。§4.2–4.5/Tables 2–3 和零样本消融分开仅合成数据与加入 MMEB 监督；XTD 评价的七种语言不能代表设计的 93 种。合成机制、基础模型和过滤开销不可由榜分一同抵消，未证明每个自评步骤都提供独立因果贡献。

### [Better Embeddings with Coupled Adam](https://arxiv.org/html/2502.08441v1)

v1 §2.2–3/Alg. 1：理想整表梯度相消时，逐 token 方向不同的二阶矩缩放会破坏更新之和；共享二阶矩使该项重新抵消。§5.1–5.2 Tables 1–2 区分各向同性、语义任务和语言模型损失，较大的模型在 compute-optimal 数据量仍反退、更多训练数据后才出现改善。§6、§9 不许从几何尺度推所有 optimizer、weight tying 或 MoE 都同效。

### [Top-Theta Attention](https://arxiv.org/html/2502.08363v1)

v1 §3.1–3.2 对层、头和 query 行长校准阈值，推理选中的是预计而非最多 k 个 V；pre-softmax 仍涉及分母，SDC/VMC 近似补入遗失质量。§4.1/4.5/4.7 的 ARC/HellaSwag/HumanEval 对照检查了补偿、GQA 头组并集和部分域移位；固定截断也有质量反退。不把 V 读行减少当整份 KV 常驻更少、端到端吞吐，或硬容量约束。

### [Inference-time sparse attention with asymmetric indexing](https://arxiv.org/html/2502.08246v1)

v1 §3.2–3.5 对比分布与 RoPE 前后聚类，§4 先训 key buckets，再以每个 query 对桶的原注意力质量训练 query-router；保 attention sink、近邻和较难稀疏的层。§5.1–5.5 用延长窗 Llama 3.1 8B 与检索基线做任务比较，计时为固定上下文单头与 FlashAttention-v2，不能从减少 FLOPs 得到全模型、含索引刷新和 bucket 拥挤的净速。

### [The Danger of Overthinking](https://arxiv.org/html/2502.08235v1)

v1 §3.3、§4.1、§5.1/5.4/Table 4：在固定 SWE-bench Verified / OpenHands 框架中，将轨迹里是否根据环境反馈推进与实际 issue resolution 分开；不同 reasoning effort 的 o1 结果也反驳了把 token 数直接当过度推理。标注与运行限制使其只是测量相关；不采操作性异常案例，不据此裁剪所有 Agent 的推理预算。

### [EcoDatum](https://arxiv.org/html/2502.08211v1)

v1 的 Modality Operators Ensemble 和 Ablation Study/Table 2 在 web-crawl 图文上以弱监督融合单/跨模态质量信号，对照 no filtering、随机去重与择优去重，再比较固定下游评估协议。分数与数据量改变要分开：筛过的数据量、来源重复簇和任务分布随方法变，不能由 38 任务汇总判定所有预训练等算力省料；亦不直接确认量产成本。

### [Memory Offloading for LLM Inference with Latency SLO Guarantees](https://arxiv.org/html/2502.08182v1)

v1 §3.3–4.5 根据 shape/profile 选择每 N 层下放一层状态，另配独立 PCIe bus coordinator；找不到满足限制的区间应退回上层。§5.1–5.4、Figs. 9–11 在四 A10、特定 OPT/Qwen/Llama 和合成形状上分别对比 DeepSpeed 延时、FlexGen 容量/吞吐；并非把两个不同基线拼成同一胜出。请求队列、共租 PCIe 和 profile 漂移会改变尾延迟，题名不构成任意负载 SLO 保证。

### [Enhancing LLM Character-Level Manipulation](https://arxiv.org/html/2502.08180v1)

v1 §3–4 同字符序列换分段，包括显式原子化；单词可被线性探针读出不等模型自然应用这些字符。§5/Tables 1–2 比较原 prompt、字符拆分与编辑流程，保删除/插入/替换的受测条件；没证明独立 tokenization 唯一因果，分隔符本身改变 prompt，不能用来替代确定性字符串处理器。

### [SycEval](https://arxiv.org/html/2502.08177v1)

v1 §2 的定义和 AMPS 抽样、§3–4 的评估流程、§4.6 的限制：先判初答对错，再以标准答案检查收到反驳后是向正确修订、改错还是没有变化。仅采用合成反驳的非医疗数学条件，作者跨数据集比例不进入本文；生成的反驳和评价器不代表真实用户人群或线上概率。

### [LowRA](https://arxiv.org/html/2502.08141v1)

v1 §3–6、Appendix A 对低比特基座联合学习映射/阈值，按通道给定预算分配精度，再由支持非对齐混合位宽的 CUDA 路径解包。§7 Tables 2–3 与附录 C 比较多种 Llama 规格及均匀 QLoRA/LoftQ 界，超低位宽只是冻结基座平均权重编码，训练仍有非量化部分、适配器、梯度和 dequantization。有限任务中小模型在极低位宽更脆，未证任意 kernel 可运行或全训练净费用。

### [In-Context Learning of Linear Dynamical Systems](https://arxiv.org/html/2502.08136v1)

v1 §2.1/2.4 Thm. 1 在稳定、带高斯噪声的线性序列中构造近似最小二乘的对数深度网络，测试误差随上下文下降到近参数率；§2.5 Thm. 3 的非消失下界在一维任务与指定单层线性 Attention 参数类，§2.6–2.7 不把它外推到任意 softmax decoder 或 iid 数据。它是表示性构造，不是训练算法找到该解、必要深度或网络性能保证。

### [Selective Self-to-Supervised Fine-Tuning](https://arxiv.org/html/2502.08130v1)

v1 §2–4/附录 A 依次试基座自产的响应、参考答案的改写、原始参考；前两条都必须通过等价性判断。数学、文本等原任务与泛化任务对照展示特定模型的回归改善，但判定准确性和额外生成、评判成本不免费；无法可靠验证时保原监督，测试集相似性也不是通用防遗忘证明。

### [Cognify](https://arxiv.org/html/2502.08056v1)

v1 §2–4、Algs. 1–2 按总搜索预算拆分 workflow 架构选择、步骤选择和权重，外层多个方案共享内层试验，用 successive halving 保留有希望的配置。§5.1–5.2/Figs. 2–4、6 比较 HotpotQA、Text-to-SQL 等原流程和不同预算/消融；质量、API 美元、延迟最佳来自不同点，调优成本、测试 evaluator 与可编程 cog 限制不能省略。

### [WorldGUI](https://arxiv.org/html/2502.08047v1)

v1 §3.1–3.3/ Fig. 2 固定用户请求和目标状态，变更起点得到正确动作轨迹不同的 Meta/Aug 任务。Table 1 按同组合执行器分别报结果；Table 2 是移除 verifier/critic 的附加实验，不能替代这项初始状态对照。评判依赖任务指定脚本和环境，不是所有状态变化的随机因果效应、任意 GUI 泛化或执行安全保证。

### [Break the Checkbox](https://arxiv.org/html/2502.08045v1)

v1 §2.3、§4.1–4.2/Tables 1–3 比较选项问答、不同开放度以及 hard/soft 对齐；选项倒序也会改变测量，开放回答增加不可分类输出，Bengali 的反向结果限制普遍性。不把人口问卷或模型打分代替文化真值；实际选择应一起报告 response 分布、不可分类与顺序敏感性。

### [Franken-Adapter](https://arxiv.org/html/2502.08037v1)

v1 §2.1–2.3 等词表大小下重分配低用量 token，重叠项继承原 embedding；先冻结主干学习新语言表，再接相容的 instruction 主干，生成失配时另补 LoRA。§3.5–3.6 和 Figs. 6–7/Tables 1–2 对照原词表、embedding 调整和附加 LoRA；语料、词表覆盖和原模型影响联动，不能保证跨任意 checkpoint 安全插拔或免多语言及原能力回归。

### [Speculate, then Collaborate](https://arxiv.org/html/2502.08020v1)

v1 §3/Alg. 1 用 draft 先生成块，由 assistant 判断局部是否改用其 token；操作改变最终联合分布，不能挪用 speculative decoding 的 target 等价性。§4 和 Appendix A 的模型组合与推理题对照只说明互补强处能带来条件性收益；跨模型置信分不同标定，已很强模型再加一个弱模型不保证收益，还要付双方前向和重算。

### [Towards Training One-Step Diffusion Models Without Distillation](https://arxiv.org/html/2502.08005v1)

v1 §2/Alg. 2 以真实与学生生成样本的判别比分数差替换 teacher score 的持续计算；Table 1 的 CIFAR-10 小步结果仍保留 EDM teacher 权重作为起点。§3/Table 2/Fig. 1 随机初始化塌缩，按多噪声特征预训练的起点与只对齐初始函数表现不同；不能说无预训练或无需特征起点，也未证明任意规模、图像域或训练目标均成立。现有 [MULTIMODAL-GENERATIVE-PARADIGMS / Ch24 少步蒸馏](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#few-step-distillation-要在-student-实际访问的状态上验收) 已用独立阶段解释 teacher 权重/轨迹起点 vs 后续真实样本判别目标，这项局部对照补充证据、不重复写正文。

### [Training Sparse Mixture Of Experts Text Embedding Models](https://arxiv.org/html/2502.07972v1)

v1 §4–6/附录 Tables 7/9 先以稀疏 MoE 上采样若干双向 encoder 层，再做对比预训练；部分上采样与批次大小改变 BEIR 效果，密集大模型在对照中仍普遍更强。把负例、总参数、激活 FLOPs、路由成本和训练数据分开验，不能从固定 k 或高分单配置推 MoE encoder 普适省算。

### [ReTreever](https://arxiv.org/html/2502.07971v1)

v1 §3 让冻结 embedding 经可训练二叉树读出多粒度表示，以语义相关性训练软路由；§4.1–4.2/Tables 1–3 分开不同维度的 exact flat search 与真正树方案，后者有不同的候选库设置。可用词汇主题帮助检查树，不等可证明层次语义、近似索引永远更快或大 corpus 维护免费。

### [Intrinsic Bias in Vision-Language Encoders](https://arxiv.org/html/2502.07957v1)

v1 §3–5 与 Figs. 2–4 对 131 个 CLIP 变体的预训练属性、各模态 EAT 及 VTAB+ 关联分组；替换刺激也改变方差，有的 correlation 在 image-only 与 text-only 分组不一致。它是已有模型的回归与相关，不是去除某类数据的随机实验，不能断言减少某种社会偏差一定提高性能或固定一个全模态指标。

### [HexGen-2](https://arxiv.org/html/2502.07903v1)

v1 §3 先对 GPU 算力/链路图划分 P/D 副本，再用 max-flow 估计并行与跨池 KV 流，迭代回看瓶颈；§5、Figs. 4–11 的真实租用 GPU、两模型和已知网络/价格证实局部机制，扩规模模拟、成本与绝对性能对照要分开。当前 [INFER-PD-DISAGGREGATION / Ch55 xPyD Capacity](../../../../books/part-05-inference-system/55-pd-disaggregation.md#xpyd-capacity-不是固定比例) 已把两个阶段吞吐、传输瓶颈和 xPyD 配比联合置于 break-even；本研究的图求解是具名实现，不把静态近似最优写成在线 SLO。

### [TransMLA](https://arxiv.org/html/2502.07864v1)

v1 §3.2–3.4 在投影侧重复 head，满有效秩的低秩分解与重复操作可等价；真正再缩秩或恢复训练才改变模型和缓存状态。§4 是 Qwen2.5-7B 的等 1,024 KV 维度适配而非实际缓存压缩、推理吞吐量测；位置编码、两套投影、模型状态版本和真实运行 kernel 都需独立验收。不得回填后来版本的明显压缩或运行倍数。

### [BalanceKV](https://arxiv.org/html/2502.07861v1)

v1 §2.3、§3 Theorems 3.1–3.2 用向量平衡与流式 merge/reduce 选样，按 V 范数分组，以测试 query 范数与近似因子限定比值误差；下界适用于所声明空间模型。§4/Fig. 2/Table 1 对单头误差和 LongBench 有独立测试口径，后者压 prompt 而把生成段完整保留。不从理论空间界推 GPU I/O、尾延迟或一般序列质量。

### [Understanding Classifier-Free Guidance](https://arxiv.org/html/2502.07849v1)

v1 §3–4 在可解高维混合分布/精确 score 下说明引导多作用在选类时段，在理想极限后段回到正目标，有限维仍有均值过冲和方差收缩。§5.3/Table 1 比较 DiT 等图像模型上的有限质量与多样性点，是独立实验而非该定理对自然图像的实例验证；只取机制与失效分责，不将高维当免调 guidance 的证明。

### [SHARP](https://arxiv.org/html/2502.07832v1)

v1 §2.2 让相邻层重复使用参考权重，另以低秩恢复与 warmup/SFT 缓解质量损失。§3.1–3.5 的相同模型任务与手机对照区分 checkpoint 加载和单 forward；iPhone 16 Pro、ExecuTorch/XNNPack、int4 测试支持局部压缩运行，不是整个云端 decode、端到端延迟或所有层共享等价。需要同时支付恢复训练与重复执行。

### [Captured by Captions](https://arxiv.org/html/2502.07830v1)

v1 §3.3 用相近训练条件下有/无某图文对的模型检查跨模态对齐差，避免从单独图/文 encoder 的相似性判断训练记忆。§4.3–4.4/Table 1 测得单模态指标信号不充分，图文增强的效果还影响任务质量；仅采用观测与反事实诊断，不提供数据提取手段或隐私保证。

### [Implicit Language Models are RNNs](https://arxiv.org/html/2502.07827v1)

v1 §3.1/Fig. 2 把对角线性 SSM 放进非线性的固定点更新，理想收敛时可得到复杂递归映射；训练时并行更新整个序列并截断梯度，生成时每 token 顺序传递已迭代状态。§4 的难词形式任务和 §5/Fig. 4/Table 1 的语言模型有不同迭代–精度取舍，难状态追踪更需迭代，不从有限次近似的局部得分批准普遍收敛、恒费或替代全注意力。

以上实验为作者原件；没有重跑代码、实验或测量硬件。未引述跨模型或跨预算的性能倍率，也不从未披露的精度、并发、评价器、负载或未验证部署配置补推数字。

## 5. 缺口与下一步

- **本窗终态保留：arXiv Replacements。** [目标日采集入口](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20250212&to=20250214&output=json) 定点恢复未提供能证明该次公告的核心分类替换分段；现有 `cs/recent` 保存 New/Cross，个别 HTML 链接指向捕获时的更新版本也不能补成完整替换列表。不重建全部版本史；取得保有目标日标题和精确替换 ID/版本的官方公告、完整官方类别页或可信的这些原件的历史快照时，仅重开十二类主题内有实质贡献信号的替换事件。
- **本窗终态保留：四个机构历史目录切片。** [Moonshot](https://platform.kimi.com/blog) 缺 02-13 的模型/Agent 发布清单；[Z.ai](https://www.zhipuai.cn/zh/research) 缺当前 Research 和 GLM-4 已知节点之间该日的架构/训练/Agent 目录；[ERNIE](https://ernie.baidu.com/blog/zh/) 缺彼时技术博客的模型机制日期索引；[MiniMax](https://www.minimax.io/blog) 缺有 02-13 即时历史范围的模型、系统或 Agent 原始列表。现行主页下限、后续可验证原件与空检索不是零事件证明。取得上述来源某个保有准确日期与直接原件的历史快照、正式发布记录或团队带日期的技术原件后，只重开 §2 对应来源和 §3 归属；不据此补候选、Books 或无遗漏断言。
- **主动排除的范围不是缺源。** 用户暂停腾讯混元、可识别关联/不可隔离材料，及单一 OpenReview 家族；只在用户恢复授权后定点核，不找镜像，不对其它作者/论坛作泛排。AI for Science 继续暂缓。操作性攻防不采入。
- **本窗不纳入的相邻证据。** OpenAI [Model Spec 更新](https://openai.com/index/sharing-the-latest-model-spec/) 采用官方日期级字段 02-12；若出现可确定北京 02-13 且确为首公开的官方发布证据，只重开该事件，不把 late mirror/git commit 时间自动判首公开。[`2502.08145` AxoNN](https://arxiv.org/abs/2502.08145v1) 是早先 [SC24 正式发表](https://ieeexplore.ieee.org/abstract/document/10793182) 同核心正文的 arXiv 后归档，不进入本窗。边界规则同时不把 Google 02-12 PAR 书目摘要当成全稿发布。
- 上述本窗终态保留项不用于正面证据、Books 或无遗漏断言；只在取得对应原件后定点重开。

## 6. 复核

复核者：主会话（非本日报作者）；`feb14_author` 为 Ch29 非写入复核者

结论：通过

独立核对 14 个每日源的实际主题范围、停止点与缺口；复算 39 个唯一候选均属于 02-13 原榜 447 个 New/Cross 的准确时段，再逐项复核题摘准入、证据边界与 Books 处置。对早稿、撤回和安全线索定点核查；抽检行业应用、一般系统优化、仅扩编评测或综述等范围，不把抽检当全榜审阅。PAR 书目摘要不作早发全文、AxoNN 同核心正式稿已公开；定点收窄一步扩散的权重起点与 teacher score、跨语言对照与训练因果。Ch29 实际增量和前后论证已由非写入者顺读。V3 校验只保证结构一致，不证明实机复现或来源无遗漏。
