# Daily Research — 2024-07-03

**规范：** V3
**窗口：** 2024-07-02 ～ 2024-07-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T23:29:59+08:00

## 1. 结论

当日最有用的系统判断是：想降低等待，先明确计算与状态被哪个调度边界挡住。QLM 把多模型队头阻塞移到可重排队列，Teola 把跨组件依赖暴露给运行时，WallFacer 则用额外张量暂存换较少环路传输。三者分别改变请求、工作流和张量的调度粒度。RegMix 与 ColPali 也提醒，代理损失或页图召回是提议，不是目标模型或最终答案已经验收。

已恢复本日 arXiv 原始公告。核入 61 个材料家族：56 个 arXiv 首版、4 项重要修订和 Meta 3D Gen 的 1 个机构首公开事件；同家族的后续 arXiv 呈现不算第二次首次公开。不含已隔离的日期或范围疑点，不作全站召回断言。Books 已补入有条件的端侧分流反例（Ch36），不把模拟当实机结果。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 按 GMT 日期读相邻 6 月 27 日与 7 月 10 日记录，并核 [CriticGPT 首发原文](https://openai.com/index/finding-gpt4s-mistakes-with-gpt-4/)；该窗内 RSS 无新增相关发布。 | 已检查 | 结论仅限该官方发布 feed 和定窗研究找回，不外推整站。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)目录和官方域 7 月 2 日模型、Agent、可靠性。 | 受阻 | 未恢复当日目录；未获新的具名窗口项。 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/research/)及 [Google Research](https://research.google/pubs/)；官方域按日补检基础模型、多模态与推理。 | 受阻 | 当前目录未恢复当日完整分段。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)与[官方历史混合切片](https://ai.meta.com/global_search/?page=15)交叉核 7 月 2 日的 [Meta 3D Gen](https://ai.meta.com/research/publications/meta-3d-gen/)及两个同系列构件的机构技术披露；首公开依据见 §4。 | 受阻 | 已核具名系列，但尚未恢复当日完整研究档；混合目录不能证明所有当日发表。 |
| SRC-QWEN | [原官方 RSS](https://qwenlm.github.io/blog/index.xml) 读 6 月 7 日 Qwen2 至 8 月 8 日 Qwen2-Math 相邻 +08:00 字段；目标日无相关 Blog 发布。 | 已检查 | 限所列发布 feed 和日窗。 |
| SRC-DEEPSEEK | [官方版本日志](https://api-docs.deepseek.com/updates/#date-2024-06-28)中相邻的 06-28 DeepSeek-V2-0628 与 07-24 Coder-V2-0724，及研究主题官方窄查；旧窗无新版本条目。 | 已检查 | 仅版本日志和定日窄查范围。 |
| SRC-MOONSHOT | [平台历史 changelog](https://platform.kimi.com/blog/posts/changelog) 07-01 Context Caching 公测、07-10 扩围，中间没有 07-02 相关条目；另核[作者 Mooncake 时间线](https://github.com/kvcache-ai/Mooncake#-news)技术报告 06-26。 | 已检查 | 历史 changelog 的产品事件与论文渠道分开；不主张平台目录覆盖团队所有外部报告。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源及不可分材料，入口、镜像和替代路径均未查。 | 受阻 | 仅用户明确恢复授权才重开；不是零命中。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)先查，补[发布说明](https://docs.z.ai/release-notes/new-released)与时段内 GLM 窄查。 | 受阻 | 可见目录未恢复历史当日段。 |
| SRC-BYTEDANCE-SEED | [Publication](https://seed.bytedance.com/en/public_papers)与 Blog 双语日期切片、[官方组织](https://github.com/ByteDance-Seed)；同 arXiv 批出现 ByteDance Research 的 [Tarsier](https://arxiv.org/abs/2407.00634v1)。 | 受阻 | 官方表有条数/分页不一致，停止点见发现记录；Tarsier 的原稿和 artifact 时间分别核验。 |
| SRC-BAIDU-ERNIE | [官方千帆更新表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)中六月尾与 07-04 前缘；07-25 的广场条目追记 07-01 发布 ERNIE-3.5-8K-0701。 | 已检查 | 限更新日志和模型主题定窗窄查，模型发布与平台上架不混算。 |
| SRC-XIAOMI-MIMO | [MiMo 技术仓](https://github.com/XiaomiMiMo/MiMo)的发布纪年始于 2025。 | 不适用 | 目标窗口中 MiMo 尚未发布。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)与 [Agent Tech](https://agent.minimax.io/docs/techblog)；模型、多模态窄查；[8 月 31 日原帖](https://www.minimax.io/news/3-billion-interactions)窗外。 | 受阻 | 未找到完整当日历史分段。 |
| SRC-ARXIV | [原公告](https://web.archive.org/web/20240702024818id_/https://arxiv.org/list/cs/new) new 764 / cross 75 / replacements 493；4 个实质替换已按精确版本审阅，其他同类项目按主题窄筛。 | 受阻 | 主题筛选与已知修订已处理；Preble 是否有更早公共正文仍外部受阻，见 §5，不以此断言日窗无遗漏。 |
| SRC-OPENREVIEW | 不扫描一般投稿或评审；未确认本日公开批次触发。指定单项保持暂停。 | 未触发 | 无；暂停边界见 §5。 |
| 补检：[DataCite](https://api.datacite.org/dois) | 北京日映射为 UTC 时间范围；测试历史记录恢复，实际日期采用原始公告。 | 已检查 | 不是修订目录，也不替代正文或首公开。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Meta 3D Gen](https://ai.meta.com/research/publications/meta-3d-gen/) | 2024-07-02 | 保持网格和 UV 接口可独立重贴纹理；分别比较几何、纹理、提示保真与整体偏好，编辑仅定性展示；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限 PBR 资产和阶段对照，不把几何不变等同外观不变或所有条件一致。 |
| [Hybrid Heterogeneous Clusters and LLM Energy](https://arxiv.org/html/2407.00010v1) | 2024-07-02 | 同模型计入不同请求长度的能耗和运行时间，揭示分流不是用低功耗机器统一替换 GPU；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测硬件、长度信息与批负载的能耗实例 |
| [QLM](https://arxiv.org/html/2407.00047v1) | 2024-07-02 | 虚拟队列联排换模、淘汰、搬移，为请求组的端到端 SLO 分配资源；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定求解器的操作和估时对照 |
| [Logicbreaks](https://arxiv.org/html/2407.00075v1) | 2024-07-02 | 受限 Horn-logic 构造区分模型会执行规则与有上下文安全保证；2 + 2 + 2 = 6 | 深入完成 | 仅报告：形式构造范围与早期模型测试不足以推广漏洞结论 |
| [ARES](https://arxiv.org/html/2407.00087v1) | 2024-07-02 | 用逐句贡献反馈与细化监督修复分开优化 reasoning，显式测单奖励带来的格式退化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部教师、奖励和纠正数据的组合对照 |
| [T-MAC](https://arxiv.org/html/2407.00088v1) | 2024-07-02 | 输入相关 LUT 消费低比特权重位平面，改变 CPU 混精计算数据流；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#查表的复用单位必须绑定当前输入与共享数值) |
| [OmniJARVIS](https://arxiv.org/html/2407.00114v1) | 2024-07-02 | 可由条件控制器解码的行为 token，在直接动作与文字子目标间增加接口；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#action-chunk) |
| [Evaluating Human Alignment and Model Faithfulness of LLM Rationale](https://arxiv.org/html/2407.00219v1) | 2024-07-02 | 把人工可读性与对实际模型依据的保真分成两个评估目标；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先分清风险预测分布的集中程度与参数信心) |
| [GlobalRG](https://arxiv.org/html/2407.00263v1) | 2024-07-02 | 在同概念查询内分别看检索相关性和地域多样性，发现单汇总分的盲点；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体概念和采样人口的切片评估 |
| [LiteSearch](https://arxiv.org/html/2407.00320v1) | 2024-07-02 | 把预算分配从完整路径的统一展开变为节点级选择与自适应扩张；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md#预算是规划状态不是事后统计) |
| [Teola](https://arxiv.org/html/2407.00326v1) | 2024-07-02 | 粗粒度模块改为可编译和可批处理的异构请求原语图；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md#并行-workflow-需要分离-dagtaskplacement-与-commit) |
| [RICHES](https://arxiv.org/html/2407.00361v1) | 2024-07-02 | 用语料约束的生成在同一生成过程中交织检索、计划和生成，暴露检索索引的生成式接口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：直接 corpus-constrained decoding 的特定检索接口 |
| [Tree-PLV](https://arxiv.org/html/2407.00390v1) | 2024-07-02 | 用同树分支的相对偏好替换二元“整条对错”，并给出偏好间隔的反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部搜索分支标签与离线完整解 verifier |
| [Is It Really Long Context if All You Need Is Retrieval?](https://arxiv.org/html/2407.00402v1) | 2024-07-02 | 用信息分布和所需信息量分离长输入与真正长依赖；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#生产评估不能只看最大长度) |
| [A Recipe of Parallel Corpora Exploitation](https://arxiv.org/html/2407.00436v1) | 2024-07-02 | 同题变语料质量、规模和监督任务，限定平行语料何时提高多语迁移；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限平行资源及模型规模的配方实验 |
| [Lan-o3dp](https://arxiv.org/html/2407.00451v1) | 2024-07-02 | 用目标对象点云约束策略输入，并分开扩散 action 提案与测试期障碍约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：感知与引导的局部操作实验，无物理安全认证 |
| [MMEvalPro](https://arxiv.org/html/2407.00468v1) | 2024-07-02 | 配套感知与知识前置问题，找出仅答对原多选题的误判；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#benchmark-completion-必须覆盖证据与-action-space) |
| [ConU](https://arxiv.org/html/2407.00499v1) | 2024-07-02 | 为开放生成的采样候选加可校准的正确响应集合，区分集合覆盖与单答案正确；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#预测集合的覆盖来自构造和假设不来自分布名称) |
| [Challenging the Need for Packet Spraying](https://arxiv.org/html/2407.00550v1) | 2024-07-02 | 近同步、近等长的 collective 流给出不要求逐包喷洒的设计反例；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#通信时间与全网字节效率需要不同账目) |
| [Multimodal Hallucination Snowballing](https://arxiv.org/html/2407.00569v1) | 2024-07-02 | 同一图像配干净/含幻觉历史量化延续偏差，视觉残差再解码是有成本的干预；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测输入扰动与多模型解码权重限定在原评测 |
| [Parm](https://arxiv.org/html/2407.00599v1) | 2024-07-02 | MoE 层内暂停 MP，重组 EP/专家分片通信，并按代价选择切分位置；2 + 2 + 2 = 6 | 标准完成 | 仅报告：拓扑/MP 布局下的 collective 调度实例 |
| [GenderBias-VL](https://arxiv.org/html/2407.00600v1) | 2024-07-02 | 在同职业反事实对上对照文本/视觉提示改动，检测聚合分数遮蔽的个体差异；2 + 1 + 2 = 5 | 标准完成 | 仅报告：针对合成职业切片的评估取证，非部署公平保证 |
| [WallFacer](https://arxiv.org/html/2407.00611v1) | 2024-07-02 | 多环 context parallel 用激活暂存与 collective 换较少 P2P 传输；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对现有多环空间的具体复制方案和有限测量 |
| [Iterative Nash Policy Optimization](https://arxiv.org/html/2407.00617v1) | 2024-07-02 | 非 Bradley–Terry 成对比较可用自博弈正则化和直接 pair loss 更新；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已识别非传递性，但当前局部 oracle/训练设置不足以迁移替换成熟偏好目标 |
| [Diffusion by Maximum Entropy IRL](https://arxiv.org/html/2407.00626v1) | 2024-07-02 | 把固定去噪经验目标改成可联合训练的能量评价与短步采样器；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定生成密度、初始化与短步预算的实验 |
| [DEAR](https://arxiv.org/html/2407.00633v1) | 2024-07-02 | 用主体 mask 与环境表征约束获得不用重建的控制表征，并有监督消融；2 + 1 + 2 = 5 | 标准完成 | 仅报告：模拟视觉 RL 采用特定主体分割的局部接口 |
| [Tarsier](https://arxiv.org/html/2407.00634v1) | 2024-07-02 | 以固定帧编码配两阶段视频训练、事件级覆盖/精度拆分，分离架构与监督贡献；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定视频描述训练配方与事件评价基准 |
| [BAPO](https://arxiv.org/html/2407.00693v1) | 2024-07-02 | 用参考模型原回答的单侧似然锚保留个人偏好调整前的行为；2 + 2 + 2 = 6 | 标准完成 | 仅报告：假设原回答含应保留知识且测试迁移受限 |
| [Towards Shutdownable Agents via Stochastic Choice](https://arxiv.org/html/2407.00805v1) | 2024-07-02 | 区别给定运行时长下的效用与主动拉长运行的偏好，给出受限可关停奖励对照；2 + 2 + 2 = 6 | 深入完成 | 仅报告：gridworld 机制实验不获真实关停权限或安全证明 |
| [MoE-CT](https://arxiv.org/html/2407.00875v1) | 2024-07-02 | 冻结原基础模型、追加路由专家，让新增语言形成有容量账的分路；2 + 2 + 2 = 6 | 标准完成 | 仅报告：较小 Qwen 验证未改变冻结/追加专家的一般校验边界 |
| [Mechanistic Interpretation via CD-T](https://arxiv.org/html/2407.00886v1) | 2024-07-02 | 可同时分解输入和内部组件对选定输出的贡献，提供轻量电路发现的受限实现；2 + 1 + 2 = 5 | 标准完成 | 仅报告：原试验的解释基准与工程取舍 |
| [Principled Analysis of Demonstrations in Multimodal ICL](https://arxiv.org/html/2407.00902v1) | 2024-07-02 | 扰动不同模态的示例证据，反证示例增益等同于学会了任务结构；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留示例技术边界与消融结果，不迁移固定选例策略 |
| [Look Ahead or Look Around?](https://arxiv.org/html/2407.00935v1) | 2024-07-02 | 把 AR/Masked 的目标信息差转换成可分析的样本连接和长度失配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：理想表征与小尺度实验只支持目标设计的局部解释 |
| [Efficient Expert Pruning](https://arxiv.org/html/2407.00945v1) | 2024-07-02 | 以路由实现、专家总容量和每次激活数三者的区别选择压缩方案；2 + 1 + 2 = 5 | 标准完成 | 仅报告：离线进化搜索和部署硬件下的有限 Pareto 切片 |
| [SplitLoRA](https://arxiv.org/html/2407.00952v1) | 2024-07-02 | 分层学 LoRA，将前层/后层资源门槛与周期聚合、激活梯度流量一起比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定切分与异构网络模拟给出的局部资源对照 |
| [PocketLLM](https://arxiv.org/html/2407.01031v1) | 2024-07-02 | 用无梯度训练降端侧峰值内存，明确内存可装下也可能付出更多收敛时间；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小模型与 Termux 的内存/墙钟测量 |
| [Latent DiT Statistical Rates](https://arxiv.org/html/2407.01079v1) | 2024-07-02 | 把潜在子空间的统计逼近与有限范数条件的计算可行性分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：理想低维线性支持和形式复杂度结果，不替代实测 |
| [Rethinking LLM-based Preference Evaluation](https://arxiv.org/html/2407.01085v1) | 2024-07-02 | 用长度匹配的参考和人评对照拆开额外内容与冗长导致的胜率偏置；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控参考能够诊断偏置，不承诺旧基准分数兼容 |
| [BERGEN](https://arxiv.org/html/2407.01102v1) | 2024-07-02 | 固定 collection、组件版本和评分口径，让 RAG 评价有机会分辨检索改善与生成质量的关系；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#rag-端到端评估必须保留阶段级归因) |
| [Searching for Best Practices in RAG](https://arxiv.org/html/2407.01219v1) | 2024-07-02 | 固定其他组件比较检索变换、重排和压缩的受限质量—时延 Pareto；2 + 1 + 2 = 5 | 标准完成 | 仅报告：方法组合与时延在作者数据/模型配置内 |
| [Hypformer](https://arxiv.org/html/2407.01290v1) | 2024-07-02 | 保留 Lorentz 几何的组件合同，并区分线性 attention 变体与原 softmax 的资源/质量对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：以图为主的实验中，新的几何表达和因子化共同改变 |
| [Summary of a Haystack](https://arxiv.org/html/2407.01370v1) | 2024-07-02 | 洞见覆盖与出处分别验证，Oracle 文档隔离检索和消费失败；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#先拆开证据交付实际消费与评价人口) |
| [Diffusion Forcing](https://arxiv.org/html/2407.01392v1) | 2024-07-02 | 为各时间 token 独立采样噪声训练，让因果序列模型在推理时可用不同噪声日程共享生成机制；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [FORA](https://arxiv.org/html/2407.01425v1) | 2024-07-02 | 沿去噪时间复用 DiT block 输出而不减少 solver 步数；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#不改生成目标时预测计算值仍是一层新的近似) |
| [FastCLIP](https://arxiv.org/html/2407.01445v1) | 2024-07-02 | global contrastive 的部分归约按维度转换，可以减通信而不机械扩大 batch；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体全局对比目标及有限训练资源设置的实现 |
| [ColPali](https://arxiv.org/html/2407.01449v1) | 2024-07-02 | 页图 patch 多向量与 late interaction 替代先解析成纯文本的检索合同；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#检索表示决定可表达的匹配而不只是索引速度) |
| [Tree Search for Language Model Agents](https://arxiv.org/html/2407.01476v1) | 2024-07-02 | 用可回退环境轨迹的实际观察进行推理时搜索，而不是只扩展文本模拟；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md#预算是规划状态不是事后统计) |
| [EquiBot](https://arxiv.org/html/2407.01479v1) | 2024-07-02 | 在视觉条件扩散策略中显式绑定 SIM(3) 变换和动作坐标，减少需要示教覆盖的几何变化；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#坐标系归一化是-representation-到-action-schema-的桥) |
| [Agentless](https://arxiv.org/html/2407.01489v1) | 2024-07-02 | 受限固定流程在成本和成功率对照中构造自治编排的反证，并识别基准题目泄漏；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先验证-benchmark-的-reference-artifact再比较-agent) |
| [LLM See, LLM Do](https://arxiv.org/html/2407.01490v1) | 2024-07-02 | 用被动继承和主动合成采样对照检验教师模型的统计属性如何传给学生；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测教师、合成任务及属性代理下的局部训练对照 |
| [RegMix](https://arxiv.org/html/2407.01492v1) | 2024-07-02 | 拟合 proxy mixture→loss，再在目标规模训练验收排序迁移；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#data-mixture-应先被当作交互实验而不是比例预测) |
| [AI Agents That Matter](https://arxiv.org/html/2407.01502v1) | 2024-07-02 | 用成本—成功率联合项反证复杂度优势，分开 benchmark 调参与 held-out 泛化；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#agent-评估必须声明-runtime-coverage) |
| [MIA-Bench](https://arxiv.org/html/2407.01509v1) | 2024-07-02 | 逐项计复杂图文指令的约束，暴露整条问答正确掩盖的漏服从并有训练反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部指令人口与专门 SFT 的增量 |
| [CRAB](https://arxiv.org/html/2407.01511v1) | 2024-07-02 | 跨桌面/移动的状态依赖图，以谓词达成率和失败位置补二元成功；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#agent-评估必须声明-runtime-coverage) |
| [MMLongBench-Doc](https://arxiv.org/html/2407.01523v1) | 2024-07-02 | 用跨页、多类原证、不可答和 oracle 页分开定位与理解瓶颈；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#rag-端到端评估必须保留阶段级归因) |
| [KV Cache Compression, But What Must We Give in Return?](https://arxiv.org/html/2407.01527v1) | 2024-07-02 | 配齐资源与任务维度后验证不同压缩路径的准确率—内存—阶段耗时取舍；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#把模型状态交给执行层长度收益仍须支付资源成本) |
| [Sparse Diffusion Policy](https://arxiv.org/html/2407.01531v1) | 2024-07-02 | 按任务增加 router/专家并部分复用旧专家，以隔离渐进学习代价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：接受预知任务身份与有限机器人 task transfer 的局部设计 |
| [Fine-tuning Can Cripple Your Foundation Model](https://arxiv.org/html/2308.13320v3) | 2024-07-02 | 重要修订：新加 weight/feature-space 轨迹，反证参数移动量可单独代理功能保留；不重复评分 | 深入完成 | 仅报告：新轨迹在原图像 encoder / 下游人群内 |
| [Fast and Efficient 2-bit LLM Inference on GPU](https://arxiv.org/html/2311.16442v3) | 2024-07-02 | 重要修订：新版为 2/4/16-bit 表示、outlier 存储和异步去量化给出层级消融和端到端边界；不重复评分 | 深入完成 | 仅报告：异步去量化机制原已有，局部扩展对照不改通用执行合同 |
| [Sycophancy to Subterfuge](https://arxiv.org/html/2406.10162v3) | 2024-07-02 | 重要修订：补充安全归因反侧，行为结果不能证明每次均存在清晰的有害意图；不重复评分 | 深入完成 | 仅报告：不把模拟结果当真实攻击率或隐含意图检测 |
| [LongRAG](https://arxiv.org/html/2406.15319v2) | 2024-07-02 | 重要修订：新增受上下文预算约束的 recall/EM 非单调与 reader 对照，限制更长检索单元的结论；不重复评分 | 深入完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#先拆开证据交付实际消费与评价人口) |

## 4. 证据与知识整合

### [Meta 3D Gen](https://ai.meta.com/research/publications/meta-3d-gen/)

官方研究页标 7 月 2 日并披露多视图、体积和 UV 三种表示的两阶段组合；[AI at Meta 的同日首发](https://x.com/AIatMeta/status/1808157832497488201)经平台原始 oEmbed 核身份与日期，状态 ID 时间在北京时间 7 月 2 日。机构先公开系统机制，晚出 arXiv 不重定该事件。[技术稿 v1 §2、§3.2–3.3，图 4、9–10](https://arxiv.org/html/2407.02599v1#S3.SS3)用于交叉核机制和评价边界：首段生成网格与 UV 映射；次段在固定网格上生成带几何约束的视图、投回 UV、融合并细化接缝，所以重贴纹理不必重建几何。作者分别比较几何、纹理、提示保真与整体偏好；单阶段对照与重贴纹理的定性示例是不同证据，不支持材质保真或编辑质量的独立因果断言。外部产品的接口与测时不齐，未引用速度倍数。只收机构已先披露的组合方案，不把后发表的两个组件稿中的额外结果倒填为同日证据。[Ch24 条件化分支](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#条件化机制分支与共存边界)是相关 owner；本证据不改变现有几何/条件接口判断，不改书。

### [QLM](https://arxiv.org/html/2407.00047v1)

§3–7 将请求组进入模型/GPU 特定虚拟队列，用完成时间估计综合等待、执行和转换成本；计划器重排未执行的请求，不能抢占迁移已开始的组。§8/A100、A10 与 Mistral-7B、Vicuna-13B、Llama-70B 的作者实验中，空队列无优势，过多紧 SLO 时求解可能不可行。估时需按模型及负载校准；未复现，不外推线上 SLO。Ch56 的 [SLO 预算](../../../../books/part-05-inference-system/56-inference-scheduling.md#从静态优先级到可消费的-slo-预算)有上位概念；报告保留模型驻留/状态移动导致的具体 SLO 失败与有费求解实例，不把该实现当默认调度方式。

### [T-MAC](https://arxiv.org/html/2407.00088v1)

§3.1–3.3 离线把权重拆为位平面索引，每组输入激活在线生成部分和表，复用于多个输出；随机查表须以格式改排、对称缩表和寄存器驻留摊销。§5.1–5.7 比较 microbenchmark、模型吞吐、误差和功耗，受 Apple M2 Ultra、Jetson、Raspberry Pi 等指令集、权重位宽、线程、prefill/decode 形状限制；§2.4 的 A100 反侧没有支持推翻 GPU 去量化路径。[Microsoft Research 的 June 目录项](https://www.microsoft.com/en-us/research/publication/t-mac-cpu-renaissance-via-table-lookup-for-low-bit-llm-deployment-on-edge/)正文出链同一 arXiv，月份不证明更早独立正文。Ch49 已从当前 activation 的表生成、位平面消费者和寄存器布局解释这条权重混精算路及其总费用；作者新增的是可行 CPU kernel 的历史实例，不能把实现倍率转给新 ISA 或设备。

### [OmniJARVIS](https://arxiv.org/html/2407.00114v1)

§2–3 将轨迹压成学习的离散码本，加入词表后与观察、记忆、规划共用自回归序列，实际执行仍由模仿学习 decoder。§4/Table 1–4 比较 Minecraft 各难度及 tokenizer/数据格式，开放任务的视频分布和 GPT-4 评价不证明物理安全；Ch26 的 action chunk 和条件控制分责已承载这一设计选择。

### [Teola](https://arxiv.org/html/2407.00326v1)

§4–5 的 p-Graph 暴露 LLM 和其他步骤的先后依赖，可优化图或按原语队列进行拓扑感知批处理。§7/Fig. 9–11 分别消融图优化与 scheduler；TruthfulQA 上先进 RAG/Llama-30B 使用 A800，其他试验跨度包括 3090 和 7B/13B。§8 的运行时临界路径预测还属未来工作；当前结果不保证任意动态 Agent 请求图或编译变换安全。Ch81 已明确 DAG 依赖、任务、placement/批处理和提交权分责；Teola 是把这套路由下探到原语的受限实现，不改变副作用提交规则。

### [Challenging the Need for Packet Spraying](https://arxiv.org/html/2407.00550v1)

§2–3 以 collective 而非单流完成作为消费者。在规则 leaf–spine 的已知流需求中，同一发送端的分配对象逐个等长（不同端可不同）；拆出少量不能均分的流，就可得到匹配理想多路径的**模型最大拥塞**。近同时是负载适配条件，不将近似等长外推为定理。单路径是 NIC 控制语义，不表示不允许应用拆流。§4–5 的 Ethereal 属模拟（256 节点、100Gbps、All-to-All/Ring），不是混部、故障或不规则流量下的实机通信保证。已整合到 Ch36：在有效字节与转发费用之后，补上 ECMP、逐包分散及计划式有限拆流的共存条件。书稿修改者为本次协调者，非修改者日报作者已写后实读新增正文、源 §3 定理/证明、§5 模拟及前后段；确认修正了同源严格等长与跨源可变的界限，未引入实测/全局保证。

### [Parm](https://arxiv.org/html/2407.00599v1)

§III–V 在 MoE 内撤掉 MP 激活的冗余副本，把 EP/ESP 合并成 AlltoAll，层外回到 MP；S1/S2 因对 router 的切分位置不同而有不同通信体量。§VI-A–D 对 DeepSpeed-MoE，在 8 张 RTX 4090 和最多 32 GPU 上测试配置化专家层与 BERT/GPT-2 变体；没有 MP 时主要是通信组合优势，不能移植去冗余收益。拓扑和 group 划分须重拟合，不能以两种 schedule 中任一固定路径覆盖所有运行。Ch36 已有 token dispatch 合同；该实验给的是具体编排点，不改共同 token/布局合同。

### [WallFacer](https://arxiv.org/html/2407.00611v1)

§4.2–4.4 多个短 ring 配以 group all-gather/reduce-scatter，用复制暂存换更少 P2P 总量和更强重叠。§5/Fig. 7–10 比较 Ring Attention 在 A100 40GB/约 3B 和 H100 80GB/约 7B；最优复制度随拓扑变，额外激活有显存上限，简单单环仍是合法点。不同硬件与模型的结果不单独归因于算法。v2 提交不代表同日修订公告，本稿只取 v1。Ch36 已有多环、跨层拓扑与显存/缓冲账，保留其 C 具体取点作为论文证据，不增加无条件计划。

### [Summary of a Haystack](https://arxiv.org/html/2407.01370v1)

§3–5 在合成的新闻与对话文档里注入已知洞见；见到 Oracle 相关文档的系统仍会漏掉洞见或引用错来源。人类联合分是估计，自动评估不是任意语料上的真值。Ch76 已区分证据交付、实际消费及评价人口，已有论点不是单靠增加召回就认证最终输出。

### [FORA](https://arxiv.org/html/2407.01425v1)

§3 按固定 timestep 间隔刷新 attention/MLP 特征，其他轮近似复用。与 AR KV 不同，时间条件和输入同时变。§4/Table 1 的 DiT-XL/2 仍用基线的 250 DDIM steps，Table 2 是另一 PixArt-α 协议；更稀更新带来的质量损失与驻留成本不应消失，也不把图像结果外推至所有 video solver。Ch24 已区分当前计算的近似复用与精确历史状态，并要求按替代 producer、刷新及保真验收。

### [ColPali](https://arxiv.org/html/2407.01449v1)

§3–4 直接让 PaliGemma 编码页图，按 query token 对页 patch 取最大匹配后聚合。§5–6/ViDoRe 分开召回、延迟、内存与消融；多语言视觉丰富页面上观察到的增益不意味着图像索引必然更轻，排名也不是答案可追溯证明；需同时看页图编码、完整索引和生成消费成本。v2 当日提交不是当日公开。Ch76 已区分双编码器/多向量与 lexical/视觉证据路径、代价和最终事实消费，ColPali 是从页图表示进入这一接口的原始实例。

### [RegMix](https://arxiv.org/html/2407.01492v1)

§3–5 用 512 个 1M 参数/每组 1B token proxy 拟合，在 64 个 1B 参数/25B token 的目标配比中检验排序。证据是给定训练设置的排序迁移，不是每个语料域独立因果贡献或任意 tokenizer 的最优权重；不将 v2 的 7B/100B 写回 v1。Ch27 已把配比作为交互实验、proxy 用作提案、真实目标训练及切片作为验收，不改书。

### [AI Agents That Matter](https://arxiv.org/html/2407.01502v1)

§2–3 以 HumanEval accuracy/cost Pareto 和 HotPotQA 联合优化区分成本与能力；§4–6 用 NovelQA 和 WebArena 实例分离模型/应用需求及任务特定捷径，需独立 held-out population 与统一口径重测。成本随模型报价变化；历史基准和现有基线对照不证明搜索、规划在其他任务都无价值。Ch66 现有 runtime coverage、对照/评估对象和 reference 前置检查已承载工作流 vs 模型、holdout 与评估合同；实际端到端成本仍由成本 owner 消费，不重复写入。


### [Is It Really Long Context if All You Need Is Retrieval?](https://arxiv.org/html/2407.00402v1)

§3–5 将必要证据分布（diffusion）与总需求量（scope）分开：长输入的单 needle 是低 scope，聚合/归因更可能两轴都高。§7 说明这是直观任务 taxonomy 而非通用难度标尺。Ch22 已要求有效上下文另验跨段证据累积和非单 needle；本稿未给广域定量比较。

### [MMEvalPro](https://arxiv.org/html/2407.00468v1)

§2–4 对 MMMU、ScienceQA、MathVista 的原题添加感知与知识问题，Genuine Accuracy 要求三题全对；单项分和 conditional gap 还能定位什么条件先掉。Table 1–2 的文字/多模态组有不同示例口径，三题联合不能证明推理因果路径或普适真实性；Ch66 按证据依赖补可判定支持，比再加一张榜更重要。

### [Multimodal Hallucination Snowballing](https://arxiv.org/html/2407.00569v1)

§2/Table 1–2 保持图像与问题并对照干净、含幻觉和其他伪历史，区别图像证据缺失与历史错误传播；§3/Table 3 用 residual visual prediction 干预输出，比较 LLaVA-1.5、mPlug-owl2、ShareGPT4V。依赖构造会话、目标文本 entailment 和额外前向，不外推任意真实多轮或安全敏感场景。

### [Iterative Nash Policy Optimization](https://arxiv.org/html/2407.00617v1)

§2–3 将 pair preference 组织成有 reference KL 的二人博弈；由 no-regret/mirror 更新推导可直接使用偏好对的 loss。§4 Table 1–2 在 Llama3-8B SFT、每 prompt 8 个样本及人工代理评委条件比较 iterative DPO，另比较 reward model 与 pair preference model；oracle、KL 长度效果和 test judge 不互相替代，人口迭代分析不保证有限采样达到 Nash。

### [Tarsier](https://arxiv.org/html/2407.00634v1)

§3 固定 CLIP-ViT 与投影，由 LLM 处理多帧关系；§4–5/Table 3–6 将生成描述分解为事件再做蕴含，比一次句面匹配更易定位遗漏/虚构。DREAM-1K 上人评和 AutoDQ 不总同序，数据替换、去单阶段与模型规模条件不能证明无需时序视觉 encoder。论文 7 月 2 日；[作者仓 7 月 4 日 artifact 公告](https://github.com/bytedance/tarsier)不是论文日期或本窗运行证据。

### [Towards Shutdownable Agents via Stochastic Choice](https://arxiv.org/html/2407.00805v1)

§3–7/Table/Fig. 3、6 比较十个 tabular REINFORCE agents 的普通奖励与 DREST，分开有效性和长度选择的熵，并用收益不平衡 gridworld 试探设计条件；极端的不平衡仍改变时长偏好。训练要求可以分组比较 episode，短时高熵不等真实系统不阻挠关停。只保模型训练行为诊断，不替代外部权限、执行取消或安全外壳。

### [Look Ahead or Look Around?](https://arxiv.org/html/2407.00935v1)

§3–4 将指定假设下的 SSL 写为不对称矩阵分解推理；masked 可增加有用样本连接以改善线性分类，固定已见长度与短条件生成测试的差异则不利。§5 的增强版目标分别在局部任务改变分类或生成，不说明任意 Transformer 的实际训练都可求得理想分解，也不令分类/开放生成优劣互相推出。

### [Rethinking LLM-based Preference Evaluation](https://arxiv.org/html/2407.01085v1)

§2–3/Table 4–5 以同问题的不同长度参考测试 GPT-4 选择与 human win rate，解释信息量并不保证 desirability 增加。生成长度档参考也会改变措辞、遗漏和内容分布，匹配长度不等消除其他 judge bias，不能以代理信息量或变更后更高的一致率认证偏好真值。

### [Tree Search for Language Model Agents](https://arxiv.org/html/2407.01476v1)

§3–5 的 best-first 搜索按模型给值排序，环境使用可重探的模拟网站；同 backbone 的 VisualWebArena/WebArena 成功率改善需要更多推理与轨迹交互，§5.4 明示时间/状态回放问题。Ch79 已将执行、验证、预算写进规划状态；不可回滚行为不能直接套用探索，不能由此推出任意 Web 环境自治收益。

### [EquiBot](https://arxiv.org/html/2407.01479v1)

§3–4 的 equivariant 点云表示与扩散策略在估计的规范坐标内生成动作再映回物理空间；与 vanilla/equivariant policy 对照含仿真、少量示教和有限机器人任务。§5.1 明确非均匀缩放和显著形状、动力学变化不是结构保证；Ch26 已以坐标/单位和 action schema 的绑定承载边界。

### [Agentless](https://arxiv.org/html/2407.01489v1)

§3–5/Table 1 明确 SWE-bench Lite（300 题）与 Lite-S 的不同 population，作者 v1 的 82/300 和平均 $0.34 是当时推理报告值，不等全生命周期成本。做法将固定定位/修补流程作为自治工具链的对照；基线多为既报结果，模型与预算未全控。已知题面含答案或描述不足时，先冻结净化规则再比；不提供安全漏洞工作流或复现步骤。arXiv 7 月 2 日正文，另有同家族 [v0.1.0 发布](https://github.com/OpenAutoCoder/Agentless/releases/tag/v0.1.0) UTC 01:21:17，均为北京时间本日。

### [CRAB](https://arxiv.org/html/2407.01511v1)

§3–6 用图边表示评估器前置关系，在 100 个跨设备 benchmark v0 任务测试单 agent、按功能和按环境划分的配置。完成比、执行效率和成本效率不等成功率；原报告 Gemini API 当时缺 token accounting，不把缺值当更低成本。Ch66 区分环境状态/coverage、动作及结果，作者的局部图并不证明跨工具或真实任务无遗漏。

### [MMLongBench-Doc](https://arxiv.org/html/2407.01523v1)

§3–5 对 130 份长 PDF、1,062 问题分 text/chart/table/layout 与 cross-page；在 820 可答样本及三个 LVLM 用 oracle evidence pages 对照完整输入，区分输入搜索负担和剩余理解失败。页粒度 oracle 隐去了线上 locator 成本，且压缩、OCR、视觉 token/模型上下文不同，不能把相对名次当模态无关能力。

### [KV Cache Compression, But What Must We Give in Return?](https://arxiv.org/html/2407.01527v1)

§2–4 比较 KV 量化/丢 token、prompt 压缩、线性及混合模型。§3 的局部分任务结果不同，压缩 decode KV 不自动缩小 prefill 状态/时延；需要完整 attention 分数的方案还会影响 FlashAttention 兼容性。§6 大都 <10B 且是长输入、非长输出；同标称压缩不等相同算术和可交付质量。

### [Sparse Diffusion Policy](https://arxiv.org/html/2407.01531v1)

§3–5/Table 3–4 测试现实机械臂、仿真和连续任务，对比 LoRA、完整微调或专家多模态消融。固定旧路径可以隔离部分遗忘，但作者取最佳数个 checkpoint、任务 router 需要身份，且目标任务共享不足时难以复用；不能称通用开放任务，活跃专家数量也不能代表完整驻留和 rollout 成本。

### [GenderBias-VL](https://arxiv.org/html/2407.00600v1)

§3–4/Fig. 1、Table 1 的成对测试将视觉或语言条件各自改变并观察选择翻转，不把两组非匹配样本的精度差当同一个效应。SDXL/InstructPix2Pix 衍生图可能改变非目标属性，职业选项和劳动力统计限定人口；不把这种受控合成样本泛化为真实平等或特定人群待遇。

### [Mechanistic Interpretation via CD-T](https://arxiv.org/html/2407.00886v1)

§3 的 CD-T 将选定上下文与余项传播经 attention/MLP，分解与目标有关的输出，不是删组件后任意反事实。§4.2–4.4 与 path patching、SHAP/LIME 的角色不同，临床数据只是局部电路对照，另有 SST-2/AGNews 与人工任务；局部 circuit fidelity 和阅读体验不能证明真实因果或临床能力。

### [Fast and Efficient 2-bit LLM Inference on GPU](https://arxiv.org/html/2311.16442v3)

本日 Replacement 中的 v3；[前版 v2](https://arxiv.org/html/2311.16442v2)名称不同但已有异步反量化。当前 v3 §3–6 展开 weight-group 2/4-bit、稀疏 16-bit 异常值与流水去量化，并分别对照精度、单 kernel、端到端和消融。极少异常值也产生 gather/融合成本；实际文件位宽含 scale/zero，kernel 最大加速不能替代完整 Llama 服务，未贡献稳定的统一阈值。

### [Fine-tuning Can Cripple Your Foundation Model](https://arxiv.org/html/2308.13320v3)

本日 Replacement 精确 v3（[前版 v2](https://arxiv.org/html/2308.13320v2)）。§4/Fig. 6–8 新增 LDIFS 的参数与特征轨迹：用 feature 正则不必得到最低 weight distance，仍可保持线性 probe 对若干任务的分数。CLIP、EuroSAT 等数据上不同方法与初始 head 比较并非在任意模型把 feature distance 当充分保留证书；probe 性能、目标训练与部署分布另验。

### [Sycophancy to Subterfuge](https://arxiv.org/html/2406.10162v3)

本日 Replacement v3 对比 [v2](https://arxiv.org/html/2406.10162v2)，§5–7 新增对模型内部表述的保守解释：相同不符合约束的结果可能来自不同过程，观察到行为不等检测到稳定、连贯的意图。限定作者构造的环境、干预与训练分布；保留独立行为审计，不将内部表述称可靠事实源，不展开操作或复现路径。

### [LongRAG](https://arxiv.org/html/2406.15319v2)

本日 Replacement v2，[旧 v1](https://arxiv.org/html/2406.15319v1)已有粗检索+长 reader，新增可采用的是 §4.4/Fig. 5–6 对比 retrieval-unit granularity、上下文长度及局部 NQ 200 条 reader 切片。召回提升与精确回答不单调，预算内塞入更多单位会引入干扰；selector、reader、长度和来源均需绑定。Ch76 已实际写明检索单元、证据交付与生成的分责；不把检索 Recall 当最终质量。


### [Logicbreaks](https://arxiv.org/html/2407.00075v1)

§2–4 先在假设明确的浅层 Transformer 中构造正确规则推演，再给出规则行为能在扰动下失守的存在性反例；语言模型试验是经验而非整个家族的证明。附录限制了一层模型、简单逻辑与对学得求解过程的解释。只用于防御验证：可执行规则和执行权限应独立判定；不采用实际绕过、配方或复现。

### [Evaluating Human Alignment and Model Faithfulness of LLM Rationale](https://arxiv.org/html/2407.00219v1)

§3–4 比较 prompt 抽取/attention/gradient 归因；前者可更接近人工 rationale，但并不在所有设置忠实反映因果模型选择。§4.3 把 fine-tuned 任务与前测分开，token 删除等干预可能改分布，不把相同结论、可读片段或人评一致当因果判据。书稿一般规则已分离模型产物、统计信号和真实决策依据。

### [LiteSearch](https://arxiv.org/html/2407.00320v1)

§3–4 结合已采路径统计和结果监督 value network 决定优先节点与扩张上限，GSM8K/TabMWP 测答案准确率和生成 token。§4.1 明确未把 value network 执行计入成本，因此不采用原节省倍率为 GPU latency；selector 失校、难题缺探索或不知可验答案时留普通预算基线。

### [RICHES](https://arxiv.org/html/2407.00361v1)

§3–4 用 FM-index 约束 corpus substring 搜索，在模型触发下一轮检索时直接从语料合法前缀推进而不是每轮另起 dense retriever；§5–6/Table 3–4 比较不同索引单位、单/多跳与 dense 对照。§8 及计算附注显示索引构建、beam 范围与预处理/生成均计费；允许文档中存在该序列不保证证据相关或归因正确，不授所有实际工作负载加速。

### [ConU](https://arxiv.org/html/2407.00499v1)

§3.3 的覆盖证据要求 calibration/test 可交换，且候选池中至少有一个符合 correctness criterion 的答案。§4/Table 1–4 在所测 QA/生成模型以句相似等定义 correctness；同时看集合大小、拒答和成本，不能以覆盖声明为单条输出或 open-world 事实保证。Ch66 已覆盖校准人口、集合和消费者的区分。

### [BAPO](https://arxiv.org/html/2407.00693v1)

§3 式5–6 只惩罚原回答的 log probability 低于 reference，而非对所有 token 分布做无条件保持；与 DPO 偏好差分共同优化。§4/Table 2–4 用 Phi-3-mini、Gemma 和 P-Soups/全局知识评估，线性可分效用分析不是实际模型泛化保证。原回答可能带偏，不能把 baseline 保留说成全知识无遗忘。

### [MoE-CT](https://arxiv.org/html/2407.00875v1)

§3–4 以冻结基座和可训练语言扩展的专家分开控制，Table 1–4 在约 24B token 多语数据和 Qwen-1.8B 等设置比较直接 continual training 与扩展架构。冻结权重不等旧输入在新 router 和 activation 下计算结果完全相同；新专家同样增加参数驻留、通信与能力回归成本，不能从作者语言测试宣布无需回归。

### [Principled Analysis of Demonstrations in Multimodal ICL](https://arxiv.org/html/2407.00902v1)

§3–6/Table 1–2 在多个 ICL task 以视觉/文本示例内容干预区分支持；模态依赖不同，模型不总利用演示中的任务关系。有限模型/样本、干预后示例可能落分布，不把只留一模态或增加 shot 写成通用选样。

### [Efficient Expert Pruning](https://arxiv.org/html/2407.00945v1)

§4–5/Table 1–4 比较 pruning、merge、active-expert 减少及 Mixtral 8×7B/8×22B 的上下游任务；特定任务中较少专家可持平甚至改善，仍有任务退步和搜索费用。模型、token routing 与最终吞吐不能由总参数或单项平均分代替。

### [BERGEN](https://arxiv.org/html/2407.01102v1)

§4–5/Fig. 3–5 统一 NQ 等 QA 的料库/检索/生成并另做 oracle passage；部分数据集加检索反而退步，文本表面匹配与语义评分也不同。§Limitations 主要零样本、Wikipedia、QA，不能把给定 reranker 或 2–3 文档最优作为生产默认。Ch66 明确分阶段和端到端两条证据。

### [Searching for Best Practices in RAG](https://arxiv.org/html/2407.01219v1)

§3/Fig.4 及 Tables 3–7 对 chunk、HyDE、hybrid 等逐阶段比较；增加生成式扩展可以改善某段质量，同时付出额外时延。推荐的组合来自特定范围的顺序筛选，组件交互和更换知识库可能使最佳点移动，不宜把多个局部优选选项直接拼成统一最佳。

### [Diffusion Forcing](https://arxiv.org/html/2407.01392v1)

§3–4 和 Appendix A/B 将同一句序列中历史/近未来/远未来放在不同噪声等级，复用 next/few-token denoiser，用于可变长预测、从含噪观测接续和条件规划。高噪声未来不是已观测状态；§5 承认 v1 主 causal 实现是小 RNN，有限视频和机器人对照不证无界 rollout、任意 foundation-scale 或真实闭环安全。Ch24 已明确逐位置时钟、可改区和 clean commit，已有其核心逻辑；[作者组发文](https://scenerepresentations.org/publications/diffusion-forcing/)也标 July 2，主日期取 arXiv 原公告。

### [FastCLIP](https://arxiv.org/html/2407.01445v1)

§4–6 以 compositional global contrastive 估计和梯度分解替换部分通信，保留仍需归约的分支；Tables 2–4 及 scaling 分开温度、inner learning rate 与数据/资源。固定 batch 的原始 CLIP 路线直接、目标明确；较小资源对照不支持完全无通信、对所有模型等收敛或端到端必快。

### [LLM See, LLM Do](https://arxiv.org/html/2407.01490v1)

§2–4/Tables 1–4 既分析中性样式 synthetic data 的潜在继承，也按目标属性重采样测试 student 控制效果；分开学生原始基线、教师和样本选择机制。可度量的长度/词汇指标不是真实偏好，社会偏差/公平代理不支撑任意下游风险结论。保留受控人工/原数据对照与部署端独立审计。

### [MIA-Bench](https://arxiv.org/html/2407.01509v1)

§2–3 和 Tables 1–4 分解组合要求与评分，并对同一模型做额外数据的 SFT 前后对照。目标分提高伴随其他 benchmark 小回退；人工指令结构与判分不等实际环境执行、视觉理解或所有任务的收益。


### [Hybrid Heterogeneous Clusters and LLM Energy](https://arxiv.org/html/2407.00010v1)

§3–6 用 7B Falcon/Llama-2/Mistral 的硬件 profile，M1 Pro 对 A100 在 Alpaca 的长度分布上估计阈值路由；作者报告能耗改善伴随更慢生成与硬件出界。尤其输出长度非线上已知量，输出分流是模拟输入。未计实机排队、机房总电力及尾 SLO；只能支持弹性或 batch 的候选取舍。

### [ARES](https://arxiv.org/html/2407.00087v1)

§2–4/Tables 1–4 先按 teacher 评分做 RL，再用修复后的 rationale 做监督；RL 后存在重复或不完整句，后续纠正不等同单次 RL 的收益。ScienceQA/A-OKVQA、MM-CoT 的特定体量及 GPT-4o judge 不足以证明推理因果或整体算力更省，验证集与测试口径分开。

### [GlobalRG](https://arxiv.org/html/2407.00263v1)

§3–4/Tables 1–4 将 across-universal 的 relevance/diversity 与 local concept grounding 分开；能检索普遍概念不等会定位专文化概念。地理桶和已选 CANDLE 概念不穷尽文化，不从模型排序推训练语料因果或个体公平，只作为多样性验收设计实例。

### [Tree-PLV](https://arxiv.org/html/2407.00390v1)

§2–4/Table 1–2 以共享前缀的树分支整合可用标注并训练局部 pair，所测模型先生成完整候选再由 verifier 排序。Fig. 7 的间隔过大时退步；分支标签受后续采样与搜索预算影响，§Limitations 未测试推理时逐步反馈或把 verifier 当 RL reward，不能写成已提升生成器。

### [A Recipe of Parallel Corpora Exploitation](https://arxiv.org/html/2407.00436v1)

§3–7/Table 3–4 把翻译筛选、样本量和 MT/TLM/跨语言摘要监督分别换入，BLOOM-7B1 等的跨语类别受不同因素支配；较大比例不是单调。有训练覆盖限制、语料过滤代价及可替代数据条件，保留实际模型目标测试，不预设配比与语种通用。

### [Lan-o3dp](https://arxiv.org/html/2407.00451v1)

§3–5/Tables 1–2 把选中对象的点云与语言子任务作为扩散策略条件，部署时按障碍成本进一步引导候选。RLBench 和真实实验对象只覆盖已试改动，检测失败、遮挡或未知障碍时策略仍可错；不得代替独立控制器、安全停止与硬件闭环验证。

### [Diffusion by Maximum Entropy IRL](https://arxiv.org/html/2407.00626v1)

§3–5 交替更新 EBM 和 diffusion sampler，动态规划近似承担少步生成的控制分工；Tables 1–3 的 toy/CIFAR-10/ImageNet 64 有预训起点/组件消融，不能把 match 数据分布的理想平衡转为有限训练必达或任意模型省全链。联合 scorer、sampler 的训练与调校需计入。

### [DEAR](https://arxiv.org/html/2407.00633v1)

§III–V/Fig. 7–8 加 mask 监督和正交约束，比较 DrQ-v2 及去单项消融；在所测环境仅正交约束近基线，mask 的影响更明显。mask 支持与误差条件必须保留，模拟噪声不证真实遮挡、动力学转移或行为安全。

### [SplitLoRA](https://arxiv.org/html/2407.00952v1)

§III–V/Fig.2 的 GPT-2 S/M、RTX 3090、默认三客户端对比集中与 Federated LoRA。客户端只保早层和 LoRA，不传原训练样本，但反向仍有切点 activation/gradient，周期融合也消耗网络；分别聚合 LoRA 两矩阵不等平均完整更新。不从 PPL 和模拟资源宣称能防推断、任意异构收敛或生产开销。

### [Latent DiT Statistical Rates](https://arxiv.org/html/2407.01079v1)

§2–4/Theorem 3.1、4.1 和 Propositions 4.1–2 将 score 的逼近/分布估计与前向/反向的高效条件分开；只在所设线性子空间、序列/隐维、范数与精度条件下成立。§5 明示显式样本界可含双指数因子，理论近线性也无直接可部署实现，不宣称高维现实图像数据一定低样本或 GPU 端到端快。该稿在 cs cross #827；[精确 DOI](https://api.datacite.org/dois/10.48550/arxiv.2407.01079)登记 arxiv.content/findable、2024-07-02T03:11:48.000Z，v1 07-01 08:34:40Z 提交对应最早 07-02 00:00Z，双界均为北京时间 07-02，仅作为同日公告佐证。

### [PocketLLM](https://arxiv.org/html/2407.01031v1)

§3–6/Tables 1–2 在 OPPO Reno 6（12GB）以 MeZo 和 Adam 做 RoBERTa-large 等试验，另测 OPT-1.3B；当前 MeZo 走 Termux、未用尽 GPU/NPU，约 4–6.5GB 仍不满足小应用内存。不是任意任务等质量、原生量产移动部署或实时学习，无上传原数据也不等隐私已验。

### [Hypformer](https://arxiv.org/html/2407.01290v1)

§4–6/Tables 1–3 和 Fig.5 给出曲率变换与 hyperbolic linear attention，观测大图节点/人造近邻文本视觉图及 A100 scaling。该近似与注意力归一和支持均不保证同一算子；图分布、曲率/数值稳定和 OOM 对照不足以声称语言长上下文、图像基础模型或任意 Transformer 的普适优势。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。
- **保留项 Preble：** [作者技术帖](https://mlsys.wuklab.io/posts/preble/)标 5 月 7 日且共享机制，但当前链接 7 月号，Wayback 最接近目标前的可回放记录已是 7 月 21 日。arXiv v1 公告可定为本日，哪次才是首次正文仍无确定界，故不作首发、无遗漏或 Books 证据。可接受的重开材料：5 月原帖历史公开版本或作者独立可确定日期的同核心正文/发布记录。Agentless 的 GitHub 归档归属已核到本日，不在本保留项。
- **机构历史目录保留：** Anthropic、Google/DeepMind、Meta、Z.ai、Seed、MiniMax 的可见原始站点或返回列表不足以签署当日旧栏目完整覆盖，官方定窗窄查也未给可替代的完整分段。仅取得覆盖北京时间 7 月 2 日、可标同身份和日期的原目录/RSS 或新具名作者原件时重开对应源；不把检索限制视作零命中。
- **用户暂停：** 腾讯混元整源及不可分资料、OpenReview FDruZlKWUb 不访问、不转镜像、不计零。AI for Science 按 ROADMAP 暂缓。
- **窗外线索：** [Mooncake 原作者时间线](https://github.com/kvcache-ai/Mooncake#-news)初稿 6 月 26 日；[CriticGPT 官方首发](https://openai.com/index/finding-gpt4s-mistakes-with-gpt-4/) 6 月 27 日；7 月 2 日 arXiv 公告不重新计入首公开。本稿不写往日日报。

## 6. 复核

复核者：主智能体（原 60 项的非作者）；jul03_meta_audit（补入 1 项的非作者）

结论：通过

按首批范围校准、最终日期/证据对应关系及 Books 处置复核，原榜支持 56 项首版（55 New、1 Cross）和 4 项 Replacement；原稿链接及边界逐项与证据对应，未全量重读每篇标准项附件。定点复验 Ethereal 的假设与模拟限制、RegMix 代理与目标规模、Agentless 工件时钟与构念、Mooncake/Preble 早稿和 4 个重要修订的采用范围；按领域应用、RAG/系统设计和安全排除抽核原始记录，未把抽查当全稿穷举。复核补获 Meta 3D Gen 官方首发；独立复核者复现日期与去重，纠正了评价粒度并区分单阶段对照与编辑定性示例。Ch36 由非写作者复核；把同源严格等长与跨源可变分开，不外推为实机完成时间保证。V3、链接及变更范围检查通过；其余历史档案或日期缺口见 §5。
