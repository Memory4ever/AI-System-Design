# Daily Research — 2024-07-02

**规范：** V3
**窗口：** 2024-07-01 ～ 2024-07-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T23:30:21+08:00

## 1. 结论

本窗重建了 arXiv 原始公告。最值得继续的是三条不同的证据链：InfiniGen 将 KV 的筛选放到跨 CPU/GPU 传输之前，但选择正确性仍是近似；ScaleBiO 让验证任务反过来决定训练数据权重，但验证人口会决定被放大的数据；ToolBeHonest 把「没有足够能力」和「有工具却不会规划」分开，不把后者当作真实工具执行评测。Kimi Context Caching 开始公测是单独的可用性事件，不是其机制首次披露。

保留 39 个家族：34 个 arXiv v1、4 个重要修订、1 个平台接口公测；均有对应精确版本证据。另隔离 1 个首公开待查家族。独立复核还查到同一 Ansor/Droplet 设计及对照早于本窗公开，未把 arXiv 首版另计新材料。Books 已在 Ch45 写入并复查 InfiniGen 的非训练预演分支，2 项已有覆盖，其余为有限报告。恢复公告不代表所有机构或下游工件均已恢复。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 的相邻原始条目：6 月 27 日 10:00 UTC [CriticGPT](https://openai.com/index/finding-gpt4s-mistakes-with-gpt-4) → 7 月 10 日 06:30 UTC 官方记录；核项目主题与日期边界 | 已检查 | 此官方 feed 切片未见窗内技术事件，不泛指所有未索引发布。 |
| SRC-ANTHROPIC | [官方 Newsroom 历史位置](https://www.anthropic.com/news?subjects=alignment) 核对 Jun 26 → Jul 1 → Jul 9；读 [7 月 1 日资助公告](https://www.anthropic.com/news/a-new-initiative-for-developing-third-party-model-evaluations) 核心目标与申请机制 | 已检查 | 资助外部研究不等本窗已有评测工件、新结果或已验证部署机制；不录候选。 |
| SRC-GOOGLE-AI | [Research 2024 年 7 月归档](https://research.google/blog/2024/07/) 的 7 条日期为 9、16、18（2 条）、22、25、26 日；[DeepMind Publications 第 4 页](https://deepmind.google/research/publications/page/4/) 日期跨 6 月 17 日至 7 月 16 日；[Gemma 2](https://blog.google/innovation-and-ai/technology/developers-tools/google-gemma-2/) 在窗外 | 受阻 | 恢复的 Blog 和 DeepMind 切片未见窗内披露，Google Research 当日论文档未完整恢复；相关论文按 arXiv 原件。 |
| SRC-META-AI | [官方 Research 论文入口](https://ai.meta.com/research/publications/) 输出受动态页面限制；核 [上下边界](https://about.fb.com/news/2024/06/releasing-new-ai-research-models-to-accelerate-innovation-at-scale/)及 [7 月 23 日 Llama 3 技术报告页](https://ai.meta.com/research/publications/the-llama-3-herd-of-models/)，清单相关原始论文回到 arXiv | 受阻 | 未取得逐日官方集合，不据定点窗外项断言无发布。 |
| SRC-QWEN | [官方 Blog RSS](https://qwenlm.github.io/blog/index.xml) 所见相邻发布为 [6 月 7 日 Qwen2](https://qwenlm.github.io/blog/qwen2/) → [8 月 8 日 Qwen2-Math](https://qwenlm.github.io/blog/qwen2-math/)，原字段 +0800 | 已检查 | 该官方 Blog 日历未见窗内条目，不推未索引的发布渠道。 |
| SRC-DEEPSEEK | [官方更新记录](https://api-docs.deepseek.com/updates/) 定位 2024 年段，`DeepSeek-V2-0628` 属 6 月 28 日 | 已检查 | 仅有日期更新记录的能力边界，不推及未公布内部工作。 |
| SRC-MOONSHOT | [Kimi 变更记录](https://platform.kimi.com/docs/changelog#2024年7月1日) 核 6 月 28 日、7 月 1 日及后续分阶段开放；读 [公测原文](https://platform.kimi.com/blog/posts/context-caching) 的创建、调用及资格；[MoonshotAI](https://github.com/MoonshotAI) 当日主题补检 | 已检查 | 分开早期机制说明、公测接口事件和后来放开范围；不把当前接口反投至本窗。 |
| SRC-TENCENT-HUNYUAN | 整组及不可分路线按用户要求暂停 | 受阻 | 授权边界，不是访问故障；不追查或绕路、不计有效命中或候选。 |
| SRC-ZAI | [官方 Research 目录](https://www.zhipuai.cn/zh/research) 首查；核当时团队的 [GLM-4 仓库](https://github.com/THUDM/GLM-4) 和当日模型查询 | 受阻 | Research 页仅可见后期切片，未恢复当日完整目录。 |
| SRC-BYTEDANCE-SEED | [论文](https://seed.bytedance.com/en/public_papers) 美区 cursor `0→20→40` 返回 19/18/10（`count=52`），中区同 cursor 0/0/0（`count=52`）；Research Blog 美区 `0→20` 为 2/0（`count=31`），中区 `0→20→40` 为 2/0/0（`count=43`） | 受阻 | 返回条数与 count 不一致，已取切片未见当日事件，不表示全部目录已处理。 |
| SRC-BAIDU-ERNIE | [官方千帆变更记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 和 [ERNIE 仓库](https://github.com/PaddlePaddle/ERNIE) 定位 2024 年 7 月；7 月 25 日「模型管理」追述 ERNIE-3.5-8K-0701 于 7 月 1 日发布 | 已检查 | 本窗版本已确认；进模型广场、共享量包及 SDK 属后续事件。原件未披露可归因的技术变化，不入候选。 |
| SRC-XIAOMI-MIMO | [官方 MiMo 仓库](https://github.com/XiaomiMiMo/MiMo) 的项目初次模型发布在 2025 年 | 不适用 | MiMo 这条注册来源尚未上线；不把小米其他业务混入。 |
| SRC-MINIMAX | [官方 News](https://www.minimax.io/news)、[中文技术入口](https://www.minimaxi.com/blog) 和 [MiniMax-AI](https://github.com/MiniMax-AI) 限定当日模型与系统主题；后期 Text-01 / Hailuo 02 不属于当日 | 受阻 | 未取得 2024-07-01 公开目录足迹。 |
| SRC-ARXIV | [官方日公告存档](https://web.archive.org/web/20240701103513/https://arxiv.org/list/cs/new) New 291/291、Cross 45/45、Replacement 215/215，按 12 个合同分类的授权主题筛选，重要 revision 定点对照；[查询、日期和筛选](../_sources/daily-20240702/DISCOVERY.md) | 已检查 | 1 个 ICLR workshop poster 有早期证据冲突，单列 §5。宽列表总数不是候选数。 |
| 补检：[DataCite](https://api.datacite.org/dois) | 只给该 BJT 日的 arXiv 发号上界及身份辅助；[原字段、边界和停止点](../_sources/daily-20240702/DISCOVERY.md) | 已检查 | 只限定公告日，不代正文、一般首公开或跨平台去重。 |
| 补检：[会议出版方](https://www.usenix.org/conference/osdi24/presentation/lee) | 按需仅核 InfiniGen 的 OSDI 出版日期，区分现有本窗候选和会议后来版本 | 已检查 | 不常规扫描大会；出版方页面 `2024-07-09T22:00:00-07:00` 在窗外。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [An Analysis of Multilingual FActScore](https://arxiv.org/html/2406.19415v1) | 2024-07-01 | 事实抽取、标注来源、知识库覆盖与检索分开诊断，说明跨语言事实分不只来自生成器；2 + 2 + 2 = 6 | 标准完成 | 仅报告：源语言传递误差和知识覆盖的实证切片。 |
| [“Glue pizza and eat rocks” — Exploiting Vulnerabilities in Retrieval-Augmented Generative Models](https://arxiv.org/html/2406.19417v1) | 2024-07-01 | RAG 防护评估需区分来源可信、检索阶段与模型回答阶段，相关性/重复过滤不是授权；2 + 2 + 2 = 6 | 深入完成 | 仅报告：有限防御评价，不采用攻击复现或具体操作。 |
| [ManiWAV](https://arxiv.org/html/2406.19464v1) | 2024-07-01 | 将接触声音与视觉共时采集并进入动作策略，有辨别何时视觉不充分的对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：项目受限的声音感知分支。 |
| [Changing Answer Order Can Decrease MMLU Accuracy](https://arxiv.org/html/2406.19470v1) | 2024-07-01 | 同题仅改变答案内容位置，另测答对集合是否稳定，揭示单次聚合分的测量依赖；2 + 1 + 2 = 5 | 标准完成 | 仅报告：MMLU 有限排列对照。 |
| [LoPT](https://arxiv.org/html/2406.19486v1) | 2024-07-01 | 低秩约束软提示不是低秩改模型权重，给 prompt rank/length/性能的工程边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定分类/生成实验的软提示参数对照。 |
| [Monitoring Latent World States in Language Models with Propositional Probes](https://arxiv.org/html/2406.19501v1) | 2024-07-01 | 把激活内的 token 绑定和表面答复分开，测试错误输出是否必然对应错误表示；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限谓词空间，非通用/物理 World Model。 |
| [Investigating How Large Language Models Leverage Internal Knowledge to Perform Complex Reasoning](https://arxiv.org/html/2406.19502v1) | 2024-07-01 | 同一道题拆背景知识图，区分掌握子知识但不会求解，与答对终题但子知识错误；2 + 1 + 2 = 5 | 标准完成 | 仅报告：任务构造和提示的有限诊断。 |
| [SK-VQA](https://arxiv.org/html/2406.19593v1) | 2024-07-01 | 把生成上下文是否直接指代输入图、上下文是否显含答案分成两个过滤门，改变多模态 RAG 监督验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成外部知识和筛选阈值仍需校准。 |
| [Mixture of In-Context Experts Enhance LLMs' Long Context Awareness](https://arxiv.org/html/2406.19598v1) | 2024-07-01 | 冻结骨干、每个 head 路由少数 RoPE 基值，分离位置偏好和 FFN 参数容量选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限上下文使用与额外 attention 开销。 |
| [PopAlign](https://arxiv.org/html/2406.19668v1) | 2024-07-01 | 人口分布是要被偏好的对象而非单图，使用下界训练单样本保留可实现性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 T2I 人群偏差/质量，非公平保证。 |
| [MMRo](https://arxiv.org/html/2406.19693v1) | 2024-07-01 | 静态任务的 grounding、规划与风险识别可出现强弱反转，不以统一 VLM 分数签实际动作；2 + 2 + 2 = 6 | 标准完成 | 仅报告：题级测量边界，未验证控制回路。 |
| [InfiniGen](https://arxiv.org/html/2406.19707v1) | 2024-07-01 | 用非训练的跨层局部 attention rehearsal 决定 CPU KV 选读；把搬运和选集质量分开核对；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 原位](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从主动-offload-到按需分页的-context-residency)。 |
| [MM-Instruct](https://arxiv.org/html/2406.19736v1) | 2024-07-01 | 先扩充任务表达，再用 caption 对图令配对和回答做约束；以数据规模/新指令/过滤消融区分信号；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定视觉指令监督分支，未证独立配对效果。 |
| [ROS-LLM](https://arxiv.org/html/2406.19741v1) | 2024-07-01 | 将计划表现形式、原子技能注册和环境/人纠正分开，并展示选用与新增技能的边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限 ROS 框架，真实动作仍须强约束。 |
| [Belief Revision](https://arxiv.org/html/2406.19764v1) | 2024-07-01 | 对同题配对测试应改与不应改，捕获敏感性和过度更新之间的反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：文本前提诊断不等生产状态迁移。 |
| [Direct Preference Knowledge Distillation for Large Language Models](https://arxiv.org/html/2406.19774v1) | 2024-07-01 | 将师生输出偏好纳入已有分布匹配并分开检查，提供蒸馏目标与保留边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：初版有限规模和指标。 |
| [NLPerturbator](https://arxiv.org/html/2406.19783v1) | 2024-07-01 | 按真实开发场景的语言等义改写分层、在同题上测可运行性，不把随机乱码鲁棒性当同一构念；2 + 1 + 2 = 5 | 标准完成 | 仅报告：问卷支持类别现实性但不证明逐实例等义。 |
| [High-Density Visual Particle Dynamics](https://arxiv.org/html/2406.19800v1) | 2024-07-01 | 将粒子全局线性 attention 和局部几何邻接交替，使 action-conditioned dynamics 的颗粒度/计算成为可测设计轴；2 + 2 + 2 = 6 | 标准完成 | 仅报告：双臂相机/模拟任务切片，不是通用物理预测。 |
| [BeamAggR](https://arxiv.org/html/2406.19820v1) | 2024-07-01 | 把检索/多源不确定性传到后续推理节点，而非每跳贪心定案；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定问答与模型，不保证真实证据支持。 |
| [Solving Token Gradient Conflict in Mixture-of-Experts for Large Vision-Language Model](https://arxiv.org/html/2406.19905v1) | 2024-07-01 | 用 expert 内 token 梯度冲突监督 router，不只以输入相似性或计数平衡作分配依据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：LVLM 注入式训练，不宣告普适专家分化。 |
| [BESTOW](https://arxiv.org/html/2406.19954v1) | 2024-07-01 | 在语言模型输入侧以文本 query 读语音 K/V，搭配 read/write 统一流式和离线；2 + 2 + 2 = 6 | 标准完成 | 仅报告：任务与非计算感知延迟的有限证据。 |
| [HumanVLA](https://arxiv.org/html/2406.19972v1) | 2024-07-01 | 从 privileged-state 教师蒸馏到只有视觉语言条件的动作学生，分出训练可见性和部署可见性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟人形和机器人观测边界。 |
| [ScaleBiO](https://arxiv.org/html/2406.19976v1) | 2024-07-01 | 一阶罚项将模型适应与验证集选权重接到单循环，避免二阶显式开销而不取消内层计算；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [验证集驱动重加权](../../../../books/part-04-training-system/27-data.md#data-mixture-可以随模型状态更新但-proposal-不能冒充最优配方)。 |
| [The SIFo Benchmark](https://arxiv.org/html/2406.19999v1) | 2024-07-01 | 串行指令需要继承前一步产物而非独立满足每条约束，能测错误传播；2 + 1 + 2 = 5 | 标准完成 | 仅报告：任务顺序合约的有限证据。 |
| [ToolBeHonest](https://arxiv.org/html/2406.20015v1) | 2024-07-01 | 用缺关键工具、貌似可用、能力不全区分可解性、解决计划和缺失能力三层故障；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Runtime Coverage 与可解性证据](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#agent-评估必须声明-runtime-coverage)。 |
| [LEMoE](https://arxiv.org/html/2406.20030v1) | 2024-07-01 | 持续编辑分开测旧编辑保留、训练/推理路由一致、编辑顺序敏感性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部知识编辑泛化，非更新事务保障。 |
| [Understanding and Mitigating Language Confusion in LLMs](https://arxiv.org/html/2406.20052v1) | 2024-07-01 | 把请求语言和输出语言错误从「答得好」拆开，并区分整篇、行和词的混淆；2 + 1 + 2 = 5 | 标准完成 | 仅报告：测试时采样与训练条件相关的失败诊断。 |
| [Covert Malicious Finetuning: Challenges in Safeguarding LLM Adaptation](https://arxiv.org/html/2406.20053v1) | 2024-07-01 | 分开测训练材料防护、post-tune 安全与良性能力，后者不认证前两者；2 + 2 + 2 = 6 | 深入完成 | 仅报告：有限训练安全反例，不采重现或规避。 |
| [EVF-SAM](https://arxiv.org/html/2406.20076v1) | 2024-07-01 | 把图文早融合作为 SAM prompt encoder 的替代选择，固定分割任务比较输入模态与融合深度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：指代表达分割条件，不推广为全 VLM 架构律。 |
| [PoliFormer](https://arxiv.org/html/2406.20083v1) | 2024-07-01 | 将环境交互量、历史状态及在线策略训练结合，分别测试模拟基准与现实零适配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测具身导航与探索条件。 |
| [Token Erasure as a Footprint of Implicit Vocabulary Items in LLMs](https://arxiv.org/html/2406.20086v1) | 2024-07-01 | 通过跨层 token 可解码性下降检测多 token 词的组合表征，区分外部词表和内部隐式表示；2 + 1 + 2 = 5 | 标准完成 | 仅报告：probe 特征不证明普遍因果机制。 |
| [LLaVolta](https://arxiv.org/html/2406.20092v1) | 2024-07-01 | 训练从强视觉 token 压缩走向无压缩，节省训练费与推理用全长是独立决策；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限视觉训练预算，不是推理压缩框架。 |
| [LLaRA](https://arxiv.org/html/2406.20095v1) | 2024-07-01 | 从行为克隆轨迹构建动作对话及互补监督，以模拟与实机区分语言条件和控制产物；2 + 2 + 2 = 6 | 标准完成 | 仅报告：专用机器人及辅助任务质量。 |
| [Web2Code](https://arxiv.org/html/2406.20098v1) | 2024-07-01 | 区分从截图提取网页理解和复原可执行表示，结构/视觉不互作替代；2 + 1 + 2 = 5 | 标准完成 | 仅报告：静态网页，不是开放浏览器 Agent。 |
| [Context Caching 正式公测](https://platform.kimi.com/blog/posts/context-caching) | 2024-07-01 | 公开发布显式引用、过期及未生效回退的接口合同；2 + 2 + 1 = 5 | 标准完成 | 仅报告：历史公测约束，不承诺后端机制、服务性能或当前接口。 |
| [Distributed Speculative Inference v2](https://arxiv.org/html/2405.14105v2) | 2024-07-01 | 重要修订：补充相同 lookahead 的执行时间分析与耦合依据；不重复评分 | 深入完成 | 仅报告：新增的是证明边界，不是 preemption 的首发或生产加速。 |
| [AutoMix v4](https://arxiv.org/html/2310.12963v4) | 2024-07-01 | 重要修订：加入低质量中间模型、弱 verifier 反例及 HybridLLM 对照；不重复评分 | 深入完成 | 仅报告：情境问答的质量—费用路由条件。 |
| [Humans or LLMs as the Judge? v4](https://arxiv.org/html/2402.10669v4) | 2024-07-01 | 重要修订：把 v3 仅定义的性别偏见落实为独立干预、与事实错误的不同评价边界；不重复评分 | 深入完成 | 仅报告：特定裁判样本与成对测量，不将偏见推至全部人口。 |
| [Are LLM-based Evaluators Confusing NLG Quality Criteria? v2](https://arxiv.org/html/2402.12055v2) | 2024-07-01 | 重要修订：扩展六个非 LLM 指标的方向检验，明确参照指标不能代检验 criterion 特异性；不重复评分 | 深入完成 | 仅报告：同一任务的指标盲点对照。 |

## 4. 证据与知识整合

### [An Analysis of Multilingual FActScore](https://arxiv.org/html/2406.19415v1)

v1 §3–6、表 1–2 与错误分析：原生与翻译标注不是同一参照，原生 Wikipedia 覆盖、抽取及判分均可改变结果。扩检索、外部搜索、以模型补知识三路改变的不是同一环节；后两者也不自动产生事实权威。只采用小语种传记与所测管线的诊断，不声称跨体裁可比。

### [“Glue pizza and eat rocks” — Exploiting Vulnerabilities in Retrieval-Augmented Generative Models](https://arxiv.org/html/2406.19417v1)

v1 §3、§6、限制及附录防护对照：对模型答案前的检索与答复两阶段分别观察；其所测两个语料的过滤对照显示风险降低但未消失。只采用防御侧解释：对检索结果保留来源和不受信任标识，分别验输入决策与生成结果，不拿召回、相关性、单一过滤分当权限或真实性。所选系统与语料不能证明所有 RAG 生产场景；不复现、描述攻击构造或提供操作。

### [ManiWAV](https://arxiv.org/html/2406.19464v1)

v1 §3.1–3.2、§4、App. A/B：腕部接触麦克风与相机共时，用音频/视觉观测训练策略；翻转、擦拭等实验对照无声音的策略，并测试历史长度和环境变化。可听的接触差别能补足部分视觉盲区，也可能被马达噪声遮蔽；无明显接触音、软材料或另一个硬件平台不继承收益。

### [Changing Answer Order Can Decrease MMLU Accuracy](https://arxiv.org/html/2406.19470v1)

v1 §2–3、图 1、表 1：同一问题在原序和重新排列后同时答对才记入作者另定义的稳定指标，不能把这一交集降幅泛称所有排列的原始 accuracy 降幅。两组重排下多模型均出现稳定答对损失，但不能分离所有选项语义、提示和记忆影响，也不等“真实能力”基准。

### [LoPT](https://arxiv.org/html/2406.19486v1)

v1 §2.2、§3、表 1–3：分解冻结语言模型前的可训练软 prompt 矩阵；GPT-2 Large 的 SST-2/AGNews 比较同骨干的常规软提示，作者一组从 12.8k 降到 2.58k 可训练参数，准确度接近；另有 T5-Base 分类对照。Rank 与 prompt length 是独立变量，省可训练参数不等推理 token 或显存按比例下降。这就是准入的可对照决策，不扩成所有模型的 PEFT 建议。

### [Monitoring Latent World States in Language Models with Propositional Probes](https://arxiv.org/html/2406.19501v1)

v1 §4–6、图 2–4、App. B：用分开的内容分类器、绑定子空间和交换干预组合 token 级信息；Tulu-2-13B、Llama-2-13B-chat 在所造封闭语义空间可出现「probe 读到输入事实、自由回答却不忠实」的分歧。模板改写和翻译不是不受限泛化。这里只能说输出不忠实不必然证明内部没编码；不能把 probe 当事实权威、通用隐状态读取器，或物理环境模型。

### [Investigating How Large Language Models Leverage Internal Knowledge to Perform Complex Reasoning](https://arxiv.org/html/2406.19502v1)

v1 §3–4、表 3/图 2：题目按概念、程序、策略知识层分解，正/反方向分别统计正确性差距；小模型两个方向都可能偏，逐步提问可改善某些模型的成绩。深度拆解与提示本身改变任务、模型可见观测和计算，Min-k 概率不是训练污染真值，不能从回答分歧反推某个内部演算链。

### [SK-VQA](https://arxiv.org/html/2406.19593v1)

v1 §3.1–3.3、§5.4–5.5、表 6：ImRef 去除正文直指输入图的类 caption 上下文，CAP 再要求至少一条答案候选在上下文出现。原件固定部分图源比较过滤版本和域外 KB-VQA；筛选同时改变进入训练的数据量/人口。关键词与答案字串并不认证外部文档真实性、检索可达或多模态必要性；作者明确无法逐例验证合成知识。

### [Mixture of In-Context Experts Enhance LLMs' Long Context Awareness](https://arxiv.org/html/2406.19598v1)

v1 §3–5、图 2–3/表 1：不同 RoPE base 改变 head 相对位置偏好，router 以 token/head 选择少数专家或角度并合并结果，骨干冻结；L-Eval 与检索增强生成、所选专家数的消融提供使用条件。位置更敏感不等序列真实容量增加；多次分支 attention 和新路由参数仍付费，不能以小量训练证明任意长度或吞吐。

### [PopAlign](https://arxiv.org/html/2406.19668v1)

v1 §4、§5–6、图 2–4：比较的不是单张候选谁更优，而是两组相同提示产生的样本分布；以对数似然下界将组级目标近似为可训练样本。合成三峰例和扩散图像端说明保留分布外模式与降低受测偏移的条件，不能把所选人口属性、表征和样本生成方式当成通用公平规范。

### [MMRo](https://arxiv.org/html/2406.19693v1)

v1 §3–5、表 1、图 3：用真实场景数据中的图像构造感知、规划、视觉推理、风险识别任务，但不实际闭环控制机器人。报告中部分开源模型的 grounding mIoU 高于部分商业模型，而 GPT-4V 在列出的三类风险识别上更高；构念和指标不同，不应合成单一可上机器人结论，亦不能替代真实动作约束。

### [InfiniGen](https://arxiv.org/html/2406.19707v1)

v1 §4.2–4.4、Eq. 2、图 8–10：同层完整 Q/K 的同一正交变换在相应代数条件下保持点积；离线用样本校准后取局部 Q 权重和 K 通道，decode 用当前层 attention 输入近似下一层输入，只传阈值选中且受上限约束的 host K/V 行。当前读集之外不会按真实 query 补读，尺度选择本身有误选风险；可选 CPU pool 参数还可能触发真正驱逐，与当步不读取是两件事。

v1 §5–6、图 14/18：单 RTX A6000/48 GB、PCIe 3.0 ×16；OPT-13B 的该延迟切片是 1,920 输入、128 输出、batch 20，作者比较 UVM、显式搬运 FlexGen、低比特 KV 和 fixed-budget H₂O；质量另看 OPT/Llama-2 的任务对照及困惑度。p=0.3 时，GPU 驻留的部分 Q 权重/Key 分别约占完整模型参数 2.5% 与全 KV 15%；配置扫描、部分载荷驻留和近似质量都要计费。表图没有在线并发和服务 SLO 保证，也未复现。OSDI 出版公开晚于本窗。书稿在 [INFER-KV-CACHE（Ch45）](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从主动-offload-到按需分页的-context-residency) 纳入的是「非训练预演 vs 补读较准的选择与学习预测」分支，不采用最大倍率。

### [MM-Instruct](https://arxiv.org/html/2406.19736v1)

v1 §2.1–2.3、§3.1–3.5、图 2/9：从 caption 生成并归并指令类型，以 caption 给图令匹配和文本回答提供约束；LLaVA-1.5 在原训练集加合成数据，不改基本 decoder loss。图 9 分别比较增加同源数据量、只用种子指令和去过滤；不单独核“图令匹配”反事实，也不能将自动匹配/自动 judge 当图像真值。合成方法不是 234k 数量本身才构成可核验贡献。

### [ROS-LLM](https://arxiv.org/html/2406.19741v1)

v1 §3.1、§3.5–3.6、§4.2–4.5、§5：分清已登记原子动作、从输出选择并顺序执行的动作，以及用示教加入技能。用长流程与人纠正演示定位哪里能补救；树接口虽已出现，本稿实验证据主要是顺序方式，不为行为树或状态机签稳定性。明白了任务不保证动作成功，信号误判、环境漂移和权限仍归独立控制路径。

### [Belief Revision](https://arxiv.org/html/2406.19764v1)

v1 §3–6：在同一原始推论增加条件，分别标定该改与不该改，约 30 个模型与多种提示的正确性相对相应配对。原文观察到两类任务的有效性之间可能反转；仍是受控文本和给定 ground truth，不能把简单敏感或保持当通用认知能力，也不推到环境动作为真。

### [Direct Preference Knowledge Distillation for Large Language Models](https://arxiv.org/html/2406.19774v1)

v1 §2–4、算法 1/表 1：在分布匹配外提高 teacher 生成相对 student 生成的偏好，分析隐式奖励写法；GPT-2/OPT 的 1.5B/13B 教师和 120M–1.3B 学生在所测 DollyEval/SelfInst/S-NI 使用输出指标对照。教师样本偏好是算法信号、非正确标签；ROUGE-L 和 GPT-4 评判也不能证明任意任务保持或训练总成本降低。

### [NLPerturbator](https://arxiv.org/html/2406.19783v1)

v1 §III–V、图 3/表 IV：52 份有效从业者问卷用于筛「现实性」类别，HumanEval/MBPP 使用原提示与改写提示的配对、同一代码测试与每题 15 次采样估计 pass@k。部分结果为相对降幅，不能当百分点；问卷不逐一证明每次生成改写语义等价，测试集合也不证明全程序等价。足以暴露现实改写条件下的测试敏感性，不作开放编码任务保证。

### [High-Density Visual Particle Dynamics](https://arxiv.org/html/2406.19800v1)

v1 §2–4、§7、图 2–3：多视角 RGB-D 投影成带局部潜在特征的粒子，动作条件 dynamics 交替用 Performer 全局层与邻居注意力，输出下一帧粒子并可重渲染；作者在具有模型状态/相机条件的双臂和下游动作判断对照同质量时速度或同成本时粒子密度。数据采集、遮挡、传感器和 action 分布限制外推；离线计划打分不是实机控制成功。

### [BeamAggR](https://arxiv.org/html/2406.19820v1)

v1 §3–5、图 2–3/表 1：原子问句分别用内外部知识提出候选，再按树底向上合并多条 beam，区别于每步只保单个候选；四个 open-domain 任务均用 GPT-3.5-Turbo 作方法对照。增加 beam 也增加搜索、模型和检索；得分不认证来源独立、跨域方法普胜或证据真实。

### [Solving Token Gradient Conflict in Mixture-of-Experts for Large Vision-Language Model](https://arxiv.org/html/2406.19905v1)

v1 §3.2–3.4、§4、图 2/表 1：把某 token 梯度同已分配 expert 的平均方向比较，降低识别冲突 token 在该 expert 的路由得分；这是训练期分配约束，不是推理时测梯度。报告有不同 LVLM/视觉理解对照，但梯度近似、路由重排和训练开销没有变成通用负载均衡或 All-to-All 吞吐保证。

### [BESTOW](https://arxiv.org/html/2406.19954v1)

v1 §3–5、图 2/表 1：少量输入侧 cross-attention 用文本 query 读取语音 K/V，read/write policy 限制当前可见音频；不同于把所有音频拼进 decoder self-attention 或每层新增跨模态参数。ASR/AST 主表给 WER/ BLEU 与非计算感知 LAAL，声学编码和真实调度另计；不拿算法阶数或协议延迟当在线 RTF、TTFT 或任意语音任务已经流式。

### [HumanVLA](https://arxiv.org/html/2406.19972v1)

v1 §3.1–3.2、§5.3–5.5、表 3：状态教师用目标和动作先验训练，学生按可获得的第一视角和语言仿学；主动渲染与观察消费、teacher 改善与学生行为须分开验收。未知物体/布置测试及箱体/训练 split 的消融给可迁移性条件，主要在仿真，未证明真实人形在传感器、摩擦和接触偏差下成立。准入的是信息可见性切换与独立比较，不是新室内任务数量。

### [ScaleBiO](https://arxiv.org/html/2406.19976v1)

v1 §3–4、算法 1、表 2–4：罚项 plus 一阶块更新适配长参数内部状态和外层数据权重；理论需 inner strongly convex 等条件，不外推非凸 LLM；大规模重加权演示到 Yi-34B，70B 则用从 8B 学得的权重作 fine-tuning，并不在 70B 上求权重。参考集是 GPT-4 按 MT-Bench 八类构造的两轮数据，基线还加入该参考数据，最终 MT-Bench 分不能给无分布、同训练全费的因果保证。Ch27 “Validation也可跨一次受权重控制的proxy训练影响数据排序”及“bilevel 选择”已承载决策：内层适应和外层参照分开、成本及人口随估计绑定；此处只加具体实例与限制，不再改书。

### [The SIFo Benchmark](https://arxiv.org/html/2406.19999v1)

v1 §3–5、图 1–2：先验长约束位置的实验与后续真正串行任务分开，后者包括逐步文本改写/问答等，前一步错误可传播到后续，不能只算边际约束满足率。人工/规则的数据构造和有限模型没有保证任意工作流正确；独立验收应保中间物、次序和执行结果。

### [ToolBeHonest](https://arxiv.org/html/2406.20015v1)

v1 §3.2–3.5、§4.1–4.3、表 1–2：700 个样本、14 模型，在 MNT/PT/LFT 工具集下分别用可解性 exact match、解决计划 progress rate、缺工具分析的进度与功能匹配，故高工具可解性分和低缺能力诊断分可同时存在。诊断对象是描述和模型生成计划，不是工具参数合规、现实任务完成或权限；评审/工具目录变化都可影响分数。Ch66 的 Agent Runtime Coverage 和“零通过尤其不能直接解释成前沿难题”已经明确可解性、能力缺失与运行记录不能混作一分。

### [LEMoE](https://arxiv.org/html/2406.20030v1)

v1 §3–5、图 2：即时编辑达标和全部编辑后保持达标可以分离；按编辑 batch 插入/冻结模块，利用 anchor 提升训练与推理路由一致、重排相似编辑顺序。作者在有限知识编辑基准检查可靠性、局部性、泛化，仍需为持续容量、未修改行为和新旧请求路由回归计费；不是可靠原子知识迁移。

### [Understanding and Mitigating Language Confusion in LLMs](https://arxiv.org/html/2406.20052v1)

v1 §2–5、表 1–2：15 种语言中将输入/输出同语与跨语布局分离，由语言检测测句/词等混淆；温度、混合提示、量化和 post-training 在实验中分开看。命中指定语言不代帮助性或事实性，语言分类和允许借词/术语比例独立影响估计，须以目标语言与任务人口另验。[后续 v3 元数据](https://arxiv.org/abs/2406.20052v3) 特别注明 Okapi 的单语 Hindi/Russian 没跑，本结论不将 15 种语言误称每个模型逐格完测。

### [Covert Malicious Finetuning: Challenges in Safeguarding LLM Adaptation](https://arxiv.org/html/2406.20053v1)

v1 §2、§4–5、结论与限制所支撑的防御命题是：良性能力维持、材料初筛或单一路径拒答，不能替代受控模型适配后的独立安全验收。作者在有限微调条件中将良性能力与安全结果分开，未证明任何通用上线检查完备；不能把局部对照数量外推为生产风险率。此处不记录如何构造训练材料、绕过或重现。

### [EVF-SAM](https://arxiv.org/html/2406.20076v1)

v1 Tables III–IV：固定 SAM 的图像编码路径，分层比较图文提示融合位置与可训练模块；相对于单文本/晚融合变体，BEIT-3 等早融合在 RefCOCO/+/g 上改善该任务，且单一数据上的模块对照不排除编码器预训练差异。准入的是有 ablation 的融合/训练冻结决策；报告不把较小参数量当低硬件延迟，也不推广到所有图文任务。

### [PoliFormer](https://arxiv.org/html/2406.20083v1)

v1 §3.1–3.3、§4.1–4.3、图 2/表 1：RGB ViT 与记忆型 transformer policy 训练使用大规模仿真同步环境交互，独立量化环境交互量和架构；导航实机实验与四个模拟基准各有任务/具身限制。不能把仿真交互增长、有限实机零适配与开放场景泛化拼成连续保证。

### [Token Erasure as a Footprint of Implicit Vocabulary Items in LLMs](https://arxiv.org/html/2406.20086v1)

v1 §3–4、图 2–3/表 1：比较跨层 probe 能否恢复当前/前一 token，利用有些多 token span 末端的可恢复性快速下降，从文本样本提出隐式词单元；Llama-2-7B/Llama-3-8B 与词法/实体标签的对照有覆盖不足。线性读出失败不能证信息删除，更不是“可解析实体的完整词表”；与 tokenizer 规则分开。

### [LLaVolta](https://arxiv.org/html/2406.20092v1)

v1 §3.2–3.3、§4.2–4.5、表 1/3/6：逐阶段先强后弱压缩视觉 context，最后正常训练/推理可读全 token。早期测试删 token 的敏感度是动机，不是最终协议；作者给不同 compressor、任务和时间对照，VideoLLaVA 的运行栈又不支持所用 LLaVA ZeRO-3 路径。不能外推为同计算预算普胜、推理节省或绝不损失。

### [LLaRA](https://arxiv.org/html/2406.20095v1)

v1 §4–6、图 1/3：同一专家轨迹拆成动作监督和辅助的场景/时序/目标文字标签，原作者分别检验模拟和实体任务，并非让任意语言输出直接承担控制器。任务、动作表示、检测/标签质量和轨迹来源共同影响收益；不能以答得合理或有限实机成功推出开放环境安全。

### [Web2Code](https://arxiv.org/html/2406.20098v1)

v1 §3–5、表格与视觉定性图：用截图—HTML + 文字问答分别训原型，§4.1 插入网页结构/可视化测量而非只有文本字符串相似；与其他页面训练数据比较也看非网页模态表现。准入的是可量化的「能答网页」与「能忠实复原表示」合同差异，而非一般网页任务胜率；渲染观测、HTML 相似不保证动态交互、可访问性或网站权限。

### [Context Caching 正式公测](https://platform.kimi.com/blog/posts/context-caching)

公测原件「快速开始」「创建 Cache」「使用 Cache」「公测时间和资格」：客户端创建带身份和 TTL 的对象，再引用已创建的对象。公测说明里，不处于 active 时普通调用可成功却不触发优化，因此请求成功不等命中；开测仅面向声明的 Tier5，不前移后续放量。原件含场景计费估算与厂商测量口径，缺少可独立复现的运行配置和流量；这里不采用费用/延迟倍数，不声明服务端缓存物理格式或当前接口。6 月 28 日实践原已披露，这一条只归公开可用性及精确 public-beta 合同。

### [Distributed Speculative Inference v2](https://arxiv.org/html/2405.14105v2)

直接 replacement 列表与 [版本历史](https://arxiv.org/abs/2405.14105) 确认本次为 v2；[v1](https://arxiv.org/html/2405.14105v1) 已有 preemption，不把增加说明误作新机制。v2 §3.2 和 App. A 新增运行时间命题/相同 lookahead 下与 SI 的耦合论证，依赖作者的固定计算时间、模型快慢及 token 正确率/可用进程假设；无集群链路抖动、资源竞争或生产吞吐证明。本次只记录形式条件，不把旧表 1 性能结果当修订新增。

### [AutoMix v4](https://arxiv.org/html/2310.12963v4)

直接 replacement 及 [版本历史](https://arxiv.org/abs/2310.12963) 将修订定到 v4，勿读成 v2；[v3](https://arxiv.org/html/2310.12963v3) 已有三模型。v4 §5.4–5.5、App. 图 8–11 增加 HybridLLM 及弱中间模型的有界对照：中间模型不是因为更大就应必经，有限已校准路由可跳过干扰模型或仅选它有优势的题；自验信号较差也能消除路由优势。真实 verifier 请求、训练人口、模型成本及与主任务同分布都需计费核实，不外推成本倍率；该负例不证明任意混合可支配单模型。

### [Humans or LLMs as the Judge? v4](https://arxiv.org/html/2402.10669v4)

直接 replacement 对应 [v4 历史](https://arxiv.org/abs/2402.10669)；该版提交在 6 月 16 日，不能以提交错置 7 月 1 日公开。相较 [v3](https://arxiv.org/html/2402.10669v3)，v4 §4–5、表 1 加入独立的性别语义干预，不只报告事实错误与表面信号；部分高能力模型较能辨认事实问题，其性别相关判断却未表现为相同优势。成对排序、参考无须绝对分、人工裁判样本和否决线定义均限制外推，所测表现不授客观、普遍的无偏保证。防御上仅采用评审应分干预类型做回归，不留可复用诱导细节。

### [Are LLM-based Evaluators Confusing NLG Quality Criteria? v2](https://arxiv.org/html/2402.12055v2)

直接 replacement 与 [历史](https://arxiv.org/abs/2402.12055) 确认 v2；[v1](https://arxiv.org/html/2402.12055v1) 已有扰动特异性测试。v2 App. 表 21 增列六种非 LLM 指标在相同扰动下的方向对照；固定单指标无法自由输入 criterion，作者不对它们使用同一 invariance 测试。这是“可测不同构念”和“所有基线有相同失败率”之间的边界，不能把指标非同权比较当排名。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。
- 独立的首公开保留项：[2406.19552](https://arxiv.org/abs/2406.19552) 的 7 月 1 日 arXiv 首版本可证，但官方注为 ICLR 2024 AGI Workshop Poster，提示更早公共材料。未确认会议所公开是标题、海报还是含同一证据的稿件，且现有资料未能识别安全的精确公开链；需非暂停的会议/作者公开原件及版本对照，才恢复本窗归属，不把前置证据或其中安全研究用于 Books。
- 需要额外史料且不计无命中：Google Research 论文、Meta、智谱、Seed、MiniMax 的当日历史列表不完整；分别需要可验日期的机构目录/归档、2024 GLM 发现入口、可复算且条数闭合的 Seed 重放、MiniMax 2024 官方归档。直接材料抵达时仅定点重开当日，不回投当前发布；详见 [DISCOVERY](../_sources/daily-20240702/DISCOVERY.md)。
- Scope：腾讯混元整组、不可分路线和精确 OpenReview `FDruZlKWUb` 按授权暂停，不重开；AI for Science 未进入候选与 Books。

## 6. 复核

复核者：主智能体（非本日报作者）

结论：通过

核对 14 个每日源、主题和停止点、候选表与证据段的逐项一致性：39 项最终处置中有 38 个 arXiv 家族可回指原始 07-01 榜（34 New、4 Replacement），另有 1 个 Kimi 公测。定点回检 InfiniGen、ScaleBiO、ToolBeHonest、LoPT、EVF-SAM、FActScore、重要修订原件和安全/早稿信号；标准项未要求无差别重读全文。抽核专利应用、金融 Agent、普通量化封装、通用视觉改造和无独立机制的工作流排除，不把分层样本称为全量覆盖。独立复核发现同机制及对照曾在窗外 TVM RFC 公开，保留原证据但取消本窗行与评分；前置海报无法核实的独立样本不参加结论。Ch45 写后由非写作者日报作者核对原文、写入和相邻路径，修正 K/V 完整维度与部分 Q/K 驻留两处措辞；最终 Books 1 项落实、2 项已有覆盖。V3 结构、链接及变更范围检查通过，外部保留项仍按 §5 定点处理。
