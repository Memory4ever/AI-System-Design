# Daily Research — 2023-10-06

**规范：** V3
**窗口：** 2023-10-05 ～ 2023-10-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T17:06:58+08:00

## 1. 结论

本窗 36 个拟入选家族均已完成作者侧必要正文阅读，九项已有[独立分批回执](../_sources/daily-20231006/CALIBRATION.md)，本轮追加八项只报告。三项要点：稀疏特征可替代单神经元作为候选分析单位，但不是语义真值；检索决定把什么放进窗口，扩窗决定能消费多少，两者需要联合对照；奖励模型的逐回答聚合会改变 BoN 或 PPO 所用目标，却不能替代外部效用验收。Ch31 和 Ch22 各写入一段，两段均已通过[独立写后复核](../_sources/daily-20231006/CALIBRATION.md#两处-books-独立写后)；整日仍进行中。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1,481 个日期项无当窗命中；[同期 Research 载荷](https://web.archive.org/web/20231005165149id_/https://openai.com/research/_payload.js)预渲染在北京 10-05 07:53:46，实读降序第 1 页（20/166，末页 9，首条 10-03）。真实 API 当窗仅有一条专题快照并实际取回（4/32，末页 8），无当窗条目。 | 受阻 | 只闭已枚举的切片；缺本窗后段目录/分页或带日独立官方技术正文，详见[恢复账](../_sources/daily-20231006/DISCOVERY.md#作者补查机构实际恢复与-books-交接)。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)现主题页；[字典学习官页](https://www.anthropic.com/research/towards-monosemanticity-decomposing-language-models-with-dictionary-learning)与作者正文同一家族，历史最近快照为窗前 10-01 | 受阻 | 具名发布可审，缺覆盖本窗的历史 Research 切片 |
| SRC-GOOGLE-AI | [Pubs](https://research.google/pubs/)、[DeepMind](https://deepmind.google/research/)及十月 Blog [第 2 页](https://research.google/blog/2023/10/?page=2)跨过目标日；点读 [Climate Information](https://deepmind.google/research/publications/43202/) 和 [Game Dynamics](https://deepmind.google/research/publications/29062/) | 受阻 | Blog 切片已查，缺 Pubs/DeepMind 同日完整题录；题录和 arXiv 不重计 |
| SRC-META-AI | [FAIR 旧域首页](https://web.archive.org/web/20231005133513id_/https://research.facebook.com/)实取当窗 200，六个旧精选论文、三条旧新闻；[旧域论文首屏](https://web.archive.org/web/20231006184530id_/http://research.facebook.com/publications/)北京 10-07 捕获，10 张卡片的标示日期均在 06–08 月，下一页最近存档在 11-28。 | 受阻 | 首页不是论文全档；仅凭可定日的同期 FAIR 目录切片或具名官方正文重开，不拿近邻快照证明空窗。 |
| SRC-QWEN | [官方 Blog 末页](https://qwenlm.github.io/blog/page/9/)、[题录](https://qwenlm.github.io/publication/)与[旧仓库](https://github.com/QwenLM/Qwen)；具名邻近发布 09-25 与 10-17 | 已检查 | 无：以官方 Blog、题录和发布版本边界为限，不称全 GitHub 提交历史 |
| SRC-DEEPSEEK | [官网 11-07 快照](https://web.archive.org/web/20231107151928id_/https://www.deepseek.com/)回放 429；[Coder 具名仓](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder)重试 200，10-20 才创建。 | 受阻 | 只证明该仓创建晚于本窗；仅同期官网或可定日具名官方制品重开，不推其他渠道。 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)实取现入口，历史锚无最近快照；组织 API 限流 | 受阻 | 只重开 Kimi 早期官网目录或能绑定当时的研究材料 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 只有用户恢复后重开，不作零命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)和沿革；ChatGLM2-6B 具名仓当窗提交重试 200 空数组，[ChatGLM3](https://api.github.com/repos/zai-org/ChatGLM3) 10-26 才创建。 | 受阻 | 只闭此两仓已查切片；同期 Research 或带日官方原件才重开，不由年表及提交推公开。 |
| SRC-BYTEDANCE-SEED | [现行 2023 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)实取 11 条、无下一页；北京近邻 09-09 和 10-20。 | 受阻 | 缺当时研究入口；只闭现行清单，待同期目录或带日官方论文，不把同名论文当 Seed 团队发布。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、季度公告与旧项目；PaddlePaddle/ERNIE 默认分支的当窗提交重试 200 空数组。 | 受阻 | 只闭这个提交查询；须 10-05 可定日博客、正式项目发布或相关原件，月份不作日级依据。 |
| SRC-XIAOMI-MIMO | [小米官方 Q1 披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)确认首代开放的 MiMo 推理模型于 2025-04 推出，[首代项目创建](https://api.github.com/repos/XiaomiMiMo/MiMo)亦在 2025-04。 | 不适用 | 只判 MiMo 研究线不在本窗，不覆盖小米其他研究。 |
| SRC-MINIMAX | [Blog](https://www.minimax.io/blog)实取现页，历史锚回到 2026-06；早期具名官方新闻无当日记录 | 受阻 | 只重开有目标日定位的官方档或早期模型技术原公告 |
| SRC-ARXIV | [发现记录](../_sources/daily-20231006/DISCOVERY.md#arxiv-入口与实际边界)：DataCite 单页 761 条跨学科登记，小类 AR/DC/IR/MA/OS/PL/PF 有 10-05 可见 New/Cross 段，20 个具名版本史样本有边界复核；[补查](../_sources/daily-20231006/DISCOVERY.md#作者补查八组确版具名排除与分类停点)关闭已查主题的新证据与代表排除，并查 AI/CV/LG/RO 实际目标偏移及 CL 的 `pastweek`。 | 受阻 | 仍缺五大类目标日主榜分片与可定日 Replacement；真实偏移只返回无/窗外快照，登记和具名版史都不代公告。仅在同期官方可枚举分片或具体版本日期原件到达时重开。 |
| SRC-OPENREVIEW | [官方题名 API](https://api2.openreview.net/notes/search?term=Reward%20Model%20Ensembles%20Help%20Mitigate%20Overoptimization&content=title&limit=10)定点核已触发的同题关系；CITING、MoPs、xVal、CTM、INSTINCT 的具名公共论坛晚于本窗；Linguistic Priors 另有 7 月同题 SCIS 记录。 | 受阻 | 无 `odate` 的不当发布时钟。只对 Linguistic Priors 已隔离的 §§4–5 局部差额，在可绑定日期的早期附件或本窗独有版本到达时重开。 |
| 表外：[LLaVA 作者项目](https://github.com/haotian-liu/LLaVA) | 仅核具名 1.5 发布、最早 Release README 记录、7B/13B 模型仓和论文确版 | 已检查 | 作者日期并无 BJT 载荷回执；已找到的两个模型仓均不可能在本窗上传，保留具名恢复条件 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Towards Monosemanticity](https://transformer-circuits.pub/2023/monosemantic-features/index.html) | 2023-10-05 | 从神经元坐标转到过完备稀疏字典，区分触发和下游作用；3 + 1 + 3 = 7 | 深入完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从重构字典到读写接口) |
| [Retrieval meets Long Context v1](https://arxiv.org/html/2310.03025v1) | 2023-10-05 | 比较工作集选择与容量的联合设计；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#外部工作集先选择材料再决定怎样与-context-交互) |
| [Reward Model Ensembles v1](https://arxiv.org/html/2310.02743v1) | 2023-10-05 | 同一合成 gold 尺子下拆成员集成、逐回答保守聚合和 PPO 的 KL；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md#reward-model-也有-policy-relative-state) 已写，独立写后通过 |
| [Dodo v1](https://arxiv.org/html/2310.02409v1) | 2023-10-05 | 远史学得代表位置，近期保原 token，按状态预算比较；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#将原文改为压缩表示先完成信息交接) |
| [MoQE v1](https://arxiv.org/html/2310.02410v1) | 2023-10-05 | 专家与非专家设不同位宽，并分验 PTQ/QAT 与实际 kernel；2 + 2 + 2 = 6 | 标准完成 | 仅报告：该机器翻译和解包实现不足以推广通用专家位宽规则 |
| [NOLA v1](https://arxiv.org/html/2310.02556v1) | 2023-10-05 | LoRA 因子的自由标量数与矩阵秩/形状分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：seed 再生及因子投影成本不能从窄任务质量对照外推 |
| [ReForm-Eval v1](https://arxiv.org/pdf/2310.02569v1#page=6) | 2023-10-05 | 生成选项标记与白盒候选分数、改模板与调选项次序分开验；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#评测结果属于完整-runtime-identity) |
| [AdaMerging v1](https://arxiv.org/html/2310.02575v1) | 2023-10-05 | 无原训练集时分任务/层拟合合并系数，测试分布参与优化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：测试输入参与拟合、图像分类熵代理，不能支持通用合并发布规则 |
| [Foundation Actor-Critic v1](https://arxiv.org/html/2310.02635v1) | 2023-10-05 | 独立作用的 policy/value/success priors 可逐一消融；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只支持受测模拟任务中的先验分责与样本量，不证明实机泛化 |
| [MAD Max v1](https://arxiv.org/html/2310.02784v1) | 2023-10-05 | 按依赖组装 compute 与 collective trace，区分重叠与暴露；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练/推理提速是以分布式仿真选型，各候选未实机验证 |
| [Assessing LLMs on Climate Information v1](https://arxiv.org/html/2310.02932v1) | 2023-10-05 | 一般评测方法增量是同域有/无 AI 辅助的人工问题发现对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不移植领域 rubric 或把辅助建议当真值 |
| [Never Train from Scratch v1](https://arxiv.org/html/2310.02980v1) | 2023-10-05 | 同任务自监督初始化改变 LRA 中 Transformer/S4 的可比结论；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#长上下文能力是联合架构属性) 已写，独立写后通过 |
| [Kosmos-G v1](https://arxiv.org/html/2310.02992v1) | 2023-10-05 | 保持扩散消费者冻结，学习图文 interleaving 到其条件接口的适配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：架构可连接不保证不同 decoder 与任务可替换 |
| [From Words to Watts v1](https://arxiv.org/html/2310.03003v1) | 2023-10-05 | 把 GPU watts、每 token 能量以及分片和 batch 的配置分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-COST` [Ch70](../../../../books/part-06-ai-infrastructure/70-cost.md#generation-energy-不是-token-数的线性函数) |
| [Learning to Learn Discrete Functions v1](https://arxiv.org/html/2310.03016v1) | 2023-10-05 | 区分架构依赖、示例可识别性与学习策略，改变对 ICL 机制的归因；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定布尔任务不支持一般 LLM 算法身份 |
| [OneAdapt v1](https://arxiv.org/html/2310.02422v1) | 2023-10-05 | 用局部任务灵敏度指导流媒体过滤，从统一画质转为带验收的资源调节；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限视频/传感任务与伪真值，未测多模态 LLM Serving |
| [Can LLMs Provide Security & Privacy Advice? v1](https://arxiv.org/html/2310.02431v1) | 2023-10-05 | 将单次正确性、改写稳定性与引用可用性分开验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：用作防御回归背景，未给模型提供可信安全建议的普遍能力 |
| [LAVE v1](https://arxiv.org/html/2310.02567v1) | 2023-10-05 | 用人工对照检验 exact match 对开放 VQA 的错误拒绝；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#抽取答案语义匹配与再次求解是不同协议) |
| [DOMINO v1](https://arxiv.org/html/2310.02804v1) | 2023-10-05 | 让推理步骤按需触发图表证据读取，避免一次性摘要固定证据集；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仅在有相应图表监督和有限读操作范围内验证 |
| [Inductive Biases of Multi-task Learning and Finetuning v1](https://arxiv.org/html/2310.02396v1) | 2023-10-05 | 相同辅助任务经联合或先后训练时，特征复用的隐式约束并不相同；2 + 1 + 3 = 6 | 标准完成 | 仅报告：对角线性证明不外推为实际多阶段 LLM 收益 |
| [Benign Overfitting and Grokking v1](https://arxiv.org/html/2310.02541v1) | 2023-10-05 | 同一训练正确率可对应从随机外推到可泛化的两阶段；2 + 1 + 3 = 6 | 标准完成 | 仅报告：限定 XOR 分布、两层网络和有限步数反例 |
| [Geometry-adaptive Denoising v1](https://arxiv.org/html/2310.02557v1) | 2023-10-05 | 用不相交训练子集与同噪声生成对照检验去噪归纳偏置；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测图像域的分布趋近不是单样本隐私保障 |
| [MagicDrive v1](https://arxiv.org/html/2310.02601v1) | 2023-10-05 | 几何条件分责与跨视角读边，补 BEV 投影丢失的立体信息；2 + 2 + 2 = 6 | 标准完成 | 仅报告：静态视角生成不是可行动世界模型 |
| [On Memorization in Diffusion Models v1](https://arxiv.org/html/2310.02664v1) | 2023-10-05 | 把复制率与数据/模型参数及条件身份绑定，而不是用生成质量推无记忆；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 near-duplicate 诊断，不作合规证明 |
| [JsonTuning v1](https://arxiv.org/html/2310.02953v1) | 2023-10-05 | 让 label space 和控制字段成为监督输入，不只把答案包成 JSON；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控数据结果不提供严格 schema/执行保证 |
| [DQ-LoRe v1](https://arxiv.org/html/2310.02954v1) | 2023-10-05 | 先产生中间推理文本，再重取并在局部投影重排示例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：两轮成本及首轮偏差未获得通用保证 |
| [ECoFLaP v1](https://arxiv.org/html/2310.02998v1) | 2023-10-05 | 全局分配各层稀疏比例，层内仍独立筛权重；2 + 2 + 2 = 6 | 标准完成 | 仅报告：非结构化剪枝质量不等设备级加速 |
| [Soft Convex Quantization v1](https://arxiv.org/html/2310.03004v1) | 2023-10-05 | 用软凸组合替单原子选择，码本使用与离散接口分账；2 + 1 + 2 = 5 | 标准完成 | 仅报告：重构证据不授离散 tokenizer 等价 |
| [ResidualTransformer v1](https://arxiv.org/html/2310.02489v1#S4) | 2023-10-05 | 相邻层共享稠密权重，以逐层低秩和对角残差补回自由度，比较同尺寸附近的独立层与共享组过宽的反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：语音编码器参数与质量对照，无运行时或生成 LLM 证据 |
| [CITING v1](https://arxiv.org/html/2310.02527v1#S4.SS5) | 2023-10-05 | 教师按 rubric 修订上一轮学生的尝试；相邻轮比较保留多轮停止的反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：共享模型家族评审、重复训练和推理轮数共变，不能推出一般停点或独立效用 |
| [Smart MoPs v1](https://arxiv.org/pdf/2310.02842v1#page=7) | 2023-10-05 | 用问题与上下文的中层表示软加权深层提示，对照同档剪枝的无门控提示训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：PPL 和任务混合有限，提示重权不等跳过模型计算 |
| [xVal v1](https://arxiv.org/html/2310.02989v1#S2) | 2023-10-05 | 将数值载荷与词表 token 解耦，输入走缩放通道，输出走条件标量头；3 + 1 + 2 = 6 | 标准完成 | 仅报告：限短式掩码算术及编码边界，不把科学应用列入主线，也不替换文本可逆接口 |
| [Consistent-1-to-3 v1](https://arxiv.org/html/2310.03020v1#S4.SS4) | 2023-10-05 | 将可见区域的几何条件和未知区域的生成先验分开，消融重投影一致性对单图像素误差的反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：静态新视角与局部一致性，不是完整几何真值或动态世界模型 |
| [Novice Learner and Expert Tutor v1](https://arxiv.org/html/2310.02439v1#S2) | 2023-10-05 | 分离答对、按指定错误假设作答、从错误识别假设三种验收；2 + 1 + 2 = 5 | 标准完成 | 仅报告：封闭候选集的条件诊断，不证真实学习者的心智状态 |
| [LanguageMPC v1](https://arxiv.org/html/2310.03026v1#S4) | 2023-10-05 | 在固定低层求解器的仿真中分开模型的观测筛选与目标调节，保留两类场景的异向对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只采用代理评估，不采执行配方或实车安全结论 |
| [Secure and Effective Data Appraisal v1](https://arxiv.org/html/2310.02373v1#S5) | 2023-10-05 | 把已有私密计算下的选数近似与所选数据的下游训练分账，留固定购买预算的全量选择对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只采防御性应用的预算和效用，不为协议安全或现实交易授权 |

## 4. 证据与知识整合

### [Towards Monosemanticity](https://transformer-circuits.pub/2023/monosemantic-features/index.html)

读作者原报告的 Sparse Autoencoder Setup、Global Analysis 的人工/自动比较、随机权重模型反照与 Feature Splitting。固定单层 Transformer，在 512 维 MLP activation 上训练过完备字典；详细 A/1 是 4,096 个候选 feature，不是 4,096 个穷尽且互斥概念。对照单位宽字典、原 neuron 与随机打乱权重后的字典；后者也出现可描述的单 token 关联，因此强触发文本或重构分数本身不够。脚本特征个案分别读触发特异性、未必触发的同类样本和输出影响；不同字典宽度出现 feature splitting，保留低激活多义和单层限制。不延伸到安全控制。Ch5 已把 encoder 自然触发、decoder 改写方向、原模型回归分账，不另加同一规则。

### [Retrieval meets Long Context v1](https://arxiv.org/html/2310.03025v1)

v1 §3–4、表 2/4/5：用 43B GPT 和 LLaMA2-70B 比较位置插值后的不同窗口与段检索，受测七个长上下文任务中，不检索的 4K 容量截断是解释收益的基线之一；长窗仍可吃到检索增量。表 5 的 top-5/10/20 不保证随更多段单调改善。质量对照依赖分段、retriever、窗口、数据和 evaluator；不以 best retriever 选择证明任意 retriever 更好，也不从缩短 prompt 推带索引、预处理、并发和 SLO 的净延迟。Ch22 正文已有选择与消费容量的分责，Ch76 的 packing 邻段已有排名、证据预算与位置失败。

### [Reward Model Ensembles v1](https://arxiv.org/html/2310.02743v1)

§3 式 3–5、§4–5 图 3–7：相同 prompt/response 上比较成员均值、最小值及均值减成员**方差**，不是最小化某一个固定成员对整条策略的期望，也不是自动校准的人类偏好。1.4B Pythia policy；proxy 的数据及超参相同，常规五个模型换 seed；AlpacaFarm 7B RM 同时用于产偏好标签和外部评分，只是相对 proxy 独立的一把合成尺，不是独立人标。在 44M proxy 受测条件，25% 人工翻标的纯均值 BoN 有反退；PPO 不加 KL 时保守目标仍未完全消除反退，图 4 的方法间“最佳”KL 也不是同一 β 的完全公平对照，需看图 7 的各 β 对比。不引摘要的百分比作部署收益；生成和多 RM 评分均付费，成员也可共同漏判。

已在 [Ch31](../../../../books/part-04-training-system/31-rlhf.md#reward-model-也有-policy-relative-state)“相对 reference 的最坏 RM 回报”之后、SHF-CAS 之前写入一段：逐回答聚合与先求策略期望不交换，分歧与 policy KL 分开，均不能代替外部效用验收。[独立写后复核](../_sources/daily-20231006/CALIBRATION.md#两处-books-独立写后)确认了实际落稿及前后衔接，并核对合成 gold 双用、标签噪声和无 KL 的反例仍保留。

### [Dodo v1](https://arxiv.org/html/2310.02409v1)

§2–6、表 1/3/4：学习远史 token 的选取打分，近窗保留未压缩上下文；表 1 在比较总 state 数时让压缩方案读更长原始跨度，不能解读为同输入 token、同训练成本的无损对照。表 3 零样本 SQuAD 准确率为 Full 64.5、Nugget2D 5x 59.1、10x 49.8；压得更紧可能漏问答细节，自编码 BLEU 不能替代这项验收。Ch22 压缩交接段已区分远端表示、近期细粒度和无法回读时的损失；不重复为旧模型添一份实现说明。

### [MoQE v1](https://arxiv.org/html/2310.02410v1)

§3–4 的多语翻译、位宽结果和运行表：只量化专家权重，共享层不强制匹配其位宽；文本明确 3 bit 可无需额外训练而 2 bit 的主质量恢复涉及 QAT，不能从摘要推出所有 2 bit PTQ 无损。附带执行加速依赖单 A100、CUDA 11.6、解包实现和吞吐配置，不等通用 MoE 服务 SLO。候选只保受测的精度分配与质量/执行分账，不重写 Ch49 的通用表示和执行路径。

### [NOLA v1](https://arxiv.org/html/2310.02556v1)

§2–3、表 1–3：固定基座，在 A/B 两因子各自用随机矩阵的线性组合，仅训练系数；seed/生成器用于重建、不是把冻结基座也随机化。GPT-2 E2E 与 ViT 实验证明可测的参数与秩独立设定，不证明任意 adapter 质量或少参数必然更快；共享随机基、训练再生成和离线物化是不同成本。Ch30 的 rank 容量段是 owner；当前只保具体替代分支和对照，不用该有限设置修改 rank 默认。

### [ReForm-Eval v1](https://arxiv.org/pdf/2310.02569v1#page=6)

§3.3 式 1、§4 表 1：同一任务可生成选项标记，也可按白盒候选分数排序。确版式 1 逐 token 相加，不是自回归联合序列概率。部分模型在白盒候选协议下相对表现较强，不应把格式遵从混为视觉能力。多模板与选项打乱要分别检查，选项顺序稳定不等于模板稳定；不能由白盒分数推 API 实际可用。Ch66 已将 verbalizer、接口、模型输入与 runtime 一同冻结，足以覆盖。

### [AdaMerging v1](https://arxiv.org/html/2310.02575v1)

§3.2、§4 表 1–2：固定底座差分，针对任务或层，以多任务无标签测试样本最小化输出熵，比较固定系数与传统多任务训练。ViT-B/32 表 1 八任务均值中，Task-wise AdaMerging 为 71.1，低于 Ties-Merging 72.4；Layer-wise AdaMerging 的 80.1 不能代替前一粒度的反例。部署时无代表性无标签数据、低熵但错或模型置信尺度不兼容时不应采用。额外前反向和系数选择也计费。只保报告，不宣称 LLM adapter 合并或严格独立测试泛化。

### [Foundation Actor-Critic v1](https://arxiv.org/html/2310.02635v1)

§4–5、图 2–4：组合先验 policy、值及成功奖励，在 8 个 Meta-World 模拟任务中与 DrQ-v2 等比较；去成功奖励、去 policy 等消融不是等价劣化，个案中相同成功标记还掩盖了动作方式差异。先验数据和训练不随交互帧数消失，三个 seed 下的试验不证明跨本体实机或安全闭环。不改变 Ch26 已有先验与执行责任，报告保留局部消融。

### [MAD Max v1](https://arxiv.org/html/2310.02784v1)

§3–6 图 5–6、表 1：用单层 trace 和策略所需 collective 搭成有依赖的 compute/communication stream，区分可遮蔽与暴露通信。线上训练统计是现象证据，选策略的收益来自校准模型，假定依赖满足即可发射，不能代替新硬件的争用、队列等实测。Ch36 已把 collective 的 critical path、重叠与目标系统校准分开；本项只保该建模受限经验。

### [Assessing LLMs on Climate Information v1](https://arxiv.org/html/2310.02932v1)

§2–4、图 3、附录 G：分开呈现与证据充分性；让有领域背景的人看有/无模型辅助并计问题，把已有辅助经验单列；人工植入问题给局部阳性核验，但真实回答没有全量 gold，更多问题不能等作 recall 或事实保证。这里只采用辅助提示不替代有权人工判据的评价边界，不开展领域应用，也不改 Ch66 的正式人机评测。

### [Never Train from Scratch v1](https://arxiv.org/html/2310.02980v1)

§3.1–3.5、表 1–2、图 4：用下游任务自己的无标签输入做自监督初始化再监督微调；在 LRA 六任务均分中 rotary Transformer 为 74.28→86.21，S4 原论文从零基线与掩码自监督初始化为 86.09→86.75。PathX-256 不入均分且两种架构记录不齐，Pile Pythia 换 tokenization 的对照也不能说明通用预训练必然更强。已在 [Ch22「长上下文能力是联合架构属性」](../../../../books/part-02-model/22-long-context.md#长上下文能力是联合架构属性)原段之后补架构对照的初始化与预算边界，Ch28 保留训练目标方法。[独立写后复核](../_sources/daily-20231006/CALIBRATION.md#两处-books-独立写后)确认了实际落稿、旧 S4 基线身份、PathX-256 缺项及预算边界。

### [Kosmos-G v1](https://arxiv.org/html/2310.02992v1)

§2–4 图 2、表 1–2：对齐阶段把多模态输出学成冻结扩散 decoder 所读的条件，再允许从其 score 回传到语言端；不更新 decoder 不等无训练或无采样成本。直接联合调的失败对照支持专门对齐，DreamBench 和 COCO 对照不能证任意可换 U-Net 或多主体现实保真。Ch23 的表示接口与 Ch24 的去噪责任不互相替代；仅报告本配置。

### [From Words to Watts v1](https://arxiv.org/html/2310.03003v1)

§III–IV 表 II、图 2–7：LLaMA 7/13/65B 在 V100/A100、Alpaca/GSM8K 下分读 throughput、watts 和每个输出 token 的焦耳；例如扩 65B 分片在受测 sweep 可提高总 watts，不能据此推出等质量与容量下的服务最优点。多节点以 rank-0 DCGM 能量乘节点数，是估算，不含 host/设施；固定 batch 与生成上限的离线测量不授请求并发 SLO。Ch70 已保存分母、硬件、运行条件和测量边界。

### [Learning to Learn Discrete Functions v1](https://arxiv.org/html/2310.03016v1)

§2–5、表 1、图 2–5：教学序列以给定函数族中唯一相容为定义，训练分布与其匹配才有短样本收益，图 3 的错分布对照显示出现信息充足序列并不自动触发对应算法。无注意力 LSTM/DSS/Hyena 在部分布尔任务匹配 Transformer，不是所有任务、预算或模型都等同；自然 LLM 的低维任务与最近邻的表现对照不能识别内部算法。Ch8 已把示例可辨识性与参数先验分开，不将这一有限任务的函数解读写成通用 ICL 定理。

### [OneAdapt v1](https://arxiv.org/html/2310.02422v1)

§2–5、图 2 与过滤参数表：组合配置对输入的有限差分、模型对输入的局部梯度，筛选分辨率、帧率等配置，不必每次重新完整运行所有候选。其准确性参照为无限资源下模型输出，并非独立人工真值；带宽和 GPU 收益还要支付管理与探测，不能迁移到生成 VLM 的事实质量和 TPOT。仅保报告的测量约束。

### [Can LLMs Provide Security & Privacy Advice? v1](https://arxiv.org/html/2310.02431v1)

只审防御用途：读评测设计、立场标签与引用结果（不带原样例）。两款当时在线产品、既定误解人口下，单次反驳、跨次/改写一致性与引用可访问、相关是不同事件；既不能用回答流畅判正确，也不能由可打开的链接判证据吻合。不是所有安全问题和所有版本的估计。Ch66 和 Ch72 不需要因此新增泛化结论，保留该局部回归证据。

### [LAVE v1](https://arxiv.org/html/2310.02567v1)

方法、表 1 的误差类别及人类相关性评测分别支撑两件事：旧 VQA exact-match 会拒绝语义可接受的开放答案；输入题目与限定参考的 LLM 评分与所测人评更接近。它没有独立查看图像来重答，参考错误、稀疏或歧义时仍可能同错，不能推出所有任务通用。Ch66 已把语义匹配与二次求解作为不同测量协议，保留人工复核边界。

### [DOMINO v1](https://arxiv.org/html/2310.02804v1)

方法图 1、ChartQA/PlotQA 配置及训练样本附录：文本 planner 可先问图表有哪些字段，然后按问题读取点与组；它替代的是一次把整份视觉输入转成固定摘要，而不是替代抽取监督。视觉读模块经现有标注生成的模板数据适配；人写题的效果、另有微调的 LLaMA-2 planner 和多次读调用未证明对任意图像或同 SLA 更稳。仅报告这套证据接口的受限对照，不把字段读取升级为完整可验证推理。

### [Inductive Biases of Multi-task Learning and Finetuning v1](https://arxiv.org/html/2310.02396v1)

读对角线性 MTL/PT+FT 的正则项与图 2–3。目标落在辅助任务已用坐标时，联合训练偏好共享坐标；顺序更新可在固定预训练起点抽取既有子集，也可对空间中不同但相关的特征更有利。后者的非线性/视觉证据是定性对照而非对角线性定理的范围；不能据此无条件在多任务和顺序微调之间选择。

### [Benign Overfitting and Grokking v1](https://arxiv.org/html/2310.02541v1)

定理 3.1 / Fig. 2：模拟 XOR 聚簇和随机标签噪声的规定参数域内，两层 ReLU 在首步完全拟合训练标签却接近随机测试，后续进入较低测试误差；作者证明只覆盖有限迭代区间，并有宽度、初始化、步长及分布条件。不是“继续训练总能恢复”或训练终点的泛化保证，报告保留训练/持出轨迹需分别观测的反例。

### [Geometry-adaptive Denoising v1](https://arxiv.org/html/2310.02557v1)

§2.2–3.3 图 1–4：同数据分布、不重叠子集、同初始噪声下，两模型样本随数据充足而趋同；相同合成图像在正/错归纳偏置下的例子说明适配轮廓的基有适用条件。去噪 Jacobian 的局部分析不是全任务质量或任意扩散模型的无记忆证明，留作受控生成比较。

### [MagicDrive v1](https://arxiv.org/html/2310.02601v1)

§4–6、图 3：道路栅格与物体三维框/相机位姿不是同一条件，前者经加性分支、序列条件经 attention，邻相机读边建立输出耦合。nuScenes 的视图、FID 和下游感知对照不足以证明图像逐点重投影严谨、跨时间状态持久或实机政策有效；不把固定观测生成推进 Ch25 的动态转移。

### [On Memorization in Diffusion Models v1](https://arxiv.org/html/2310.02664v1)

§2、§4–6 图 2–5：EMM 以受测采样器和近重复判定下的复制率阈值表示容量，不是模型参数数目的通用函数。比较同数据规模的架构、skip connection 和真实/随机 class 条件，说明数据多样性、模型和训练条件都会改变诊断。未验证真实大生成模型、特定人群风险或零泄露。

### [JsonTuning v1](https://arxiv.org/html/2310.02953v1)

§2、§3–4 与表 2–4：结构化输入把 label space 和控制字段提供给 SFT，输出结构另训；去字段的消融在已见和未见任务效果不同，不支持“JSON 字符串本身使模型更会推理”。作者用受控 label 数据及个案展示结构服从；严格 parser、约束解码和语义验收仍须各做，Ch29 的结构读出主线不改。

### [DQ-LoRe v1](https://arxiv.org/html/2310.02954v1)

§3–4 的跨域与消融：分开首轮初始示例产生的推理文本、训练检索器、对局部候选嵌入低秩重排。AQUA/GSM8K/SVAMP 的所谓跨域有另一份数据充当候选库，不是空目标域，无证据说明首轮推理可靠或低秩在任意检索任务稳定。Ch76 已保留原 query 和把生成文本视作查询提案而不是证据的原则。

### [ECoFLaP v1](https://arxiv.org/html/2310.02998v1)

§3–4、表 1：先以零阶估计给视觉/语言及中间模块分配不同稀疏预算，再层内采用权重选择；在受测 BLIP-2 等对照中统一全局幅值会过剪视觉模块。校准样本、额外前向与恢复都计费，非结构化零值和速度/显存必须独立验收；不写成 Ch49 运行时稀疏格式或服务提速。

### [Soft Convex Quantization v1](https://arxiv.org/html/2310.03004v1)

方法式 8、表 1–2：求多个码字的凸组合并从优化层回传，在匹配 AE/VQGAN 底座的重构实验中比较码本使用和图像质量。它输出的表示不天然是一个可压缩的离散 ID，系数表示、求解与下游消费另付成本，不能由图像重构批准同码率或无损替换 VLM tokenizer。

### [ResidualTransformer v1](https://arxiv.org/html/2310.02489v1#S4)

§3、§4.4–4.5：在 18 层语音编码器中，每组相邻层共享可训练的稠密部分，层专属权重为低秩加对角残差，不是冻结基座的 LoRA。表 3 同三层共享下，纯共享为 18.9M/13.81% WER，补残差为 21.6M/13.52%；作者另将末层改为独立权重，22.0M/13.73%，仍弱于所测残差做法，但两者容量放置不同。完全独立的 56.7M/13.28% 仍较好；全 18 层共享并补残差仍为 16.09% WER，对角项也非每档有益。结论限参数驻留与语音质量的权衡，不由权重少推 fewer layers、加载墙钟或等算力。与 [Ch30 的参数共享取舍](../../../../books/part-04-training-system/30-lora.md#低秩以外的结构约束与参数共享)比较后仅报告该编码器实例。

### [CITING v1](https://arxiv.org/html/2310.02527v1#S4.SS5)

§3.2–3.4、§4.1/4.5、表 2：教师按指令类型制 rubric，再以学生当前尝试为条件生成修订目标，后轮继续用新尝试构造监督；不等于仅训练评分器或以正确答案为第三方真值。World Knowledge 的 Articulate 胜率首轮对 SFT 为 78%，第四轮对第三轮为 44%（平 22%、负 34%）；两行的对手不同，不能解读成绝对能力下跌 34 点。Reading Comprehension 的 Comprehensive 同为第四轮对第三轮时胜 45%、负 50%。GPT-4 既参与准则制备又承担比较，不是独立人评；额外生成、重复训练和推理修订都有开销，表 2 不隔离 rubric 本身或证明遗忘的唯一原因。[Ch29](../../../../books/part-04-training-system/29-sft.md#context-distillation把可逆-prompt-行为迁移进权重)已有教师条件与学生监督接口分责，局部停止信号只作报告。

### [Smart MoPs v1](https://arxiv.org/pdf/2310.02842v1#page=7)

§3、算法 1、§4 表 2–3：冻结剪枝 LLaMA-7B 主干，对 question/context 的中层激活池化；按输入给提示组软权重，在注意力中重标定 prompt 列，既不是选择一个 FFN expert，也不省其余深层执行。集中式 Dolly-15K 的 90% 非结构化剪枝，固定对应基座档，无门控提示训练 / MoPs 的 PPL 为 52.65 / 40.34；表 3 的 2:4 为 3.67 / 3.54，收益依条件。比较中无门控基线也在中层加提示；仍不能由 PPL 推任务正确率、路由辨认了真实技能、端到端收益或真实联邦隐私。对照 [Ch30 输入侧提示](../../../../books/part-04-training-system/30-lora.md#prompt像素输入与虚拟-kv)的输入状态与权重适配分责后，仅报告这组压缩模型上的条件对照。

### [xVal v1](https://arxiv.org/html/2310.02989v1#S2)

§2.1–2.2、§3.1、表 1–3：数值被解析成伴随张量，用值缩放 `[NUM]` 的共享嵌入；先判输出 token 是否是 `[NUM]`，再取以 MSE 训练的标量头。因此连续性只限已选数值通道，不含词表选择、文本格式或逐字符可逆性。表 3 四操作数掩码补全的 R² 为 xVal 0.99998、P10 0.992、FP15 0.935；表 2 五位乘法却是 B1999 0.9997、xVal 0.9958。表 1 的 FP15 也可每数一 token，但占更大词表；数值解析、伴随张量、标量头和训练仍付费。位置与归一化限制动态范围，实验先缩放至 [-5,5]，不能外推任意尺度或数值推理。比较 [Ch11 的数值编码边界](../../../../books/part-02-model/11-tokenizer.md#数值编码还要保存单位与精度)后，仅报告这组条件区分。

### [Consistent-1-to-3 v1](https://arxiv.org/html/2310.03020v1#S4.SS4)

§3–4、Objaverse 表 4：场景表示阶段用摄像机几何组织已观察信息，第二阶段按视角生成细节和不可见区域。开完整层级生成 / 关该分支，重投影误差为 0.37 / 0.88，但 PSNR 为 20.72 / 21.03、LPIPS 为 0.112 / 0.107；关极线注意力时则为 19.34 PSNR 和 0.43 重投影误差。这些是同一表中的不同量尺：更一致不等单视角更接近，也不能把生成的后视图作为已观察证据。额外参考视角、生成层级和可选的逐对象重建分别计费；[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)已分开条件生成和输出的实际可用性，不把静态新视图写入动态状态链。

### [Novice Learner and Expert Tutor v1](https://arxiv.org/html/2310.02439v1#S2)

表 1–2 和 Fig. 2：在小学选择题上，GPT-4 带解释直接答题为 94.8%，带解释按指定错误假设选择对应错误答案为 61.7%；标签不同，不是同指标回归。给错答和候选错误假设后，GPT-4 在四选时为 91.9%，增至 100 个候选为 39.8%。候选混入随机负项并调整选择空间，不是同猜测基线，也不证现实学生只有一个错误原因。根据 [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 中被测行为、提示协议和目标人口的分责，仅保留为狭窄的评估反例。

### [LanguageMPC v1](https://arxiv.org/html/2310.03026v1#S4)

只核 §4.1/表 2 的仿真评价。模型提议来自上层，底层执行仍由既有 MPC 控制器承担；两类上层改动分别改变观测选择和代价偏好。所测路口组合的总成本是 67.0，未加上层两支时 87.2；环岛的目标支单独为 50.2，加入另一支变为 50.8（仅基线为 50.6）。反例否定任意叠加更好，但不是现实碰撞率或部署安全对照；不复述控制指令、参数或实车实现。模型调用等待、仿真测试和真实执行时钟须另核；[Ch26 分层验收](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#evaluation-ladder)已有提议、控制和安全验收的责任分界。

### [Secure and Effective Data Appraisal v1](https://arxiv.org/html/2310.02373v1#S5)

只读隐私保护应用的 §4.1、§5.2/5.4 与附录预算表。现有 MPC 环境不变，简化模型和逐阶段筛选改变的是私下选哪些训练数据；比较的是用选出的数据训练原目标模型后得到的质量，并非代理模型可以替换线上模型。20% 购买预算下 DistilBERT/SST2 的方案与随机选择为 82.34% / 79.08%；表 7 的 30% 预算在 QQP 上为 72.10% / 74.04%（全模型选择）/ 69.46%（随机），不会总与该参照接近。模型准备、通信、筛选和后续训练另付成本，近似的任务效用不认证密码协议或生产隐私；[Ch27](../../../../books/part-04-training-system/27-data.md) 的数据选择、预算与训练效果分账仍成立，受限应用只报告。

## 5. 缺口与下一步

- **本窗终态保留项，不用于候选、正面证据、Books 或无遗漏断言。** arXiv 五大类 New/Cross/Replacement 的快照或分页仍缺，定点补试见 §2；只以能绑定当日的官方榜、邮件、带版本原始缓存或可定位的当日分片重开。CTM `2310.02279v1`、剪枝 `2310.02277v1` 与 INSTINCT `2310.02905v1` 日期仍跨窗；虽有 CTM/INSTINCT 同期第三方镜像，仍须各自取得官方标目或等价可定日原件。Linguistic Priors `2310.02777v1` 的 7 月同题会务和文本-only 主线不作本窗首发，只按[发现账](../_sources/daily-20231006/DISCOVERY.md#作者补查八组确版具名排除与分类停点)重开可定日的分桶对照。机构只按 §2 的具名切片重开，暂停源只在用户恢复后重开。安全材料仅限防御汇总和边界抽检，不追查构造、规避或复现。
- **窗外与 artifact 分界：** LLaVA-1.5 作者日级公告不代模型/代码载荷，具名模型仓最早创建已是北京 10-06，论文公告明确属 10-06（下一日报窗口）。只有取得绑定具体配置或可用载荷的同期公开证据才重开本窗 artifact；不移动既有候选日期，不用其后论文数字作为本窗发布性能。

## 6. 复核

复核者：主对话（非日报与两处书稿作者）

分批核对了[首九项](../_sources/daily-20231006/CALIBRATION.md)和[余 27 项实际稿](../_sources/daily-20231006/CALIBRATION.md#余-27-项独立实稿复核与日级结论)的公开日期、确版证据及 Books 处置。ReForm-Eval、Dodo、AdaMerging 的三处表述收窄已核。另核对 [Ch31 奖励集成与 Ch22 架构对照](../_sources/daily-20231006/CALIBRATION.md#两处-books-独立写后)的实际写入和相邻机制，两处写后均通过。

核对 arXiv 有界记录、未恢复的五类分片、代表排除与机构入口的覆盖边界；LLaVA-1.5 的作者预告没有替代窗内模型载荷，缺页、缺确版和缺日期仅按 §5 隔离，不支撑 Books 或无遗漏断言。路径、标题、北京时间窗口、14 个 Daily 来源及 36 项候选和证据对应均经机械校验，不能代替上述语义判断。

结论：通过
