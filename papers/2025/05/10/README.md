# Daily Research — 2025-05-10

**规范：** V3
**窗口：** 2025-05-09 ～ 2025-05-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T22:32:32+08:00

## 1. 结论

当天可核实的发布变化是 OpenAI 将 o4-mini 的强化微调从 alpha 扩到经认证组织，可让任务专用评分器参与训练。这个变化明确的是谁可调用、什么可进入训练反馈，不是新 RL 算法，也不支持跨任务效果或成本结论。这项发布不需要改 Books。

9 条本地线索已完成分流，并纠正两项首公开归属：InvICL 已在 4 月 ICLR 公开，Agent 半衰期作者正文标 05-06；不把 05-09 的 arXiv 挂载当成首发。逐篇恢复后，59 个唯一家族均完成证据审阅和独立复核：1 个正式发布、57 个按本窗 arXiv 初版归属的论文家族（未有更早原文证据）、1 次重要修订。Books 在 Ch4、Ch8、Ch24 有四处已复核写入；已有覆盖的条目不重复整合。未重试限流月列表，未访问腾讯混元来源。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 按 `pubDate` 转北京日；邻界 05-08、05-12。另核 [05-09 北京日开发者发布](https://community.openai.com/t/1255539.json) 首帖与其指向的 December alpha | 已检查 | 仅核实发行合约；不采用案例效果 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 首屏及按站点/近界日期补检；[官方 04-03 CoT 论文公告](https://www.anthropic.com/research/reasoning-models-dont-say-think) 确定同家族较早正文 | 受阻 | 当前目录首屏最早 2026-09-24；[官方早期 News 索引](https://www.anthropic.com/news?subjects=alignment) 在 05-07 与 05-14 间无公告，但不足以补齐历史 Research 全目录 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/)、[Google Research Publications](https://research.google/pubs/) 首屏；[Google Research 2025-05 Blog 归档](https://research.google/blog/2025/05/) 邻界 05-07/05-12；[Gemini 2.5 Pro I/O 预览原页](https://blog.google/products-and-platforms/products/gemini/gemini-2-5-pro-updates/) 日期标签 05-06 | 受阻 | 两研究目录的 05-09 当期切片未完整恢复；博客月归档不是论文目录 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/) 首屏；[Meta Blog 第 4 页](https://ai.meta.com/blog/?page=4) 与[官方综合搜索第 5 页](https://ai.meta.com/global_search?page=5) 分别核 05-01 至 05-14 附近记录 | 受阻 | 博客覆盖到两侧、未定位窗内事件；不充当研究论文目录完整切片 |
| SRC-QWEN | [Qwen Blog 第 2 页](https://qwenlm.github.io/blog/page/2/) 相邻条目为 04-29 Qwen3 与 06-05 Qwen3 Embedding，无窗内条目 | 已检查 | 无（此官方公告目录） |
| SRC-DEEPSEEK | [官方首页](https://www.deepseek.com/) 与[官方 API 更新目录](https://api-docs.deepseek.com/updates/) 的 03-24 / 05-28 相邻发布 | 已检查 | 公告目录无窗内条目，不将引用 DeepSeek 模型的第三方论文归入厂商发布 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog) `time[dateTime]` 05-06 与 07-11 两侧；[MoonshotAI](https://github.com/MoonshotAI) 显示的早期主线仓 Kimi-VL、Kimi-Audio 发布 API 皆返回空数组 | 已检查 | 未把 GitHub release 空数组当作论文、提交或独立制品全量证明 |
| SRC-TENCENT-HUNYUAN | 本轮按授权停止全来源；通用索引一旦识别归属便停止 | 受阻 | 不抓取、不重试、不代取、不旁路；须取得用户明确恢复授权才重开 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 首屏及[官方发布说明](https://docs.z.ai/release-notes/new-released)；`GLM` / `模型` 近界限定站点补检 | 受阻 | 当前目录/发布记录未提供 2025-05-09 可逐项核对的历史段 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers) 首屏；[模型档案](https://seed.bytedance.com/en/seed_model_portfolio) 的 05-13 Seed1.5-VL 晚于窗口 | 受阻 | 当日历史论文目录未完整恢复；模型档案没有替代论文目录 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 首屏及 [PaddlePaddle/ERNIE 发布](https://github.com/PaddlePaddle/ERNIE/releases)；见 ERNIE 4.5 06-30 版，晚于窗口 | 受阻 | 当前博客首屏最早 2026-04-15，GitHub release 不能代替 2025-05 历史技术博客 |
| SRC-XIAOMI-MIMO | [MiMo Paper/Blog](https://mimo.xiaomi.com/) 05-12 技术报告与 [MiMo 开放仓](https://github.com/XiaomiMiMo/MiMo)；官方 API 本窗主支提交及 release 均为空 | 已检查 | 仓创建日不当成模型首次公开日；未发现本窗另有技术 release |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimax.cn/blog) 与 [Agent Tech Blog](https://agent.minimax.io/docs/techblog) 首屏；[Speech 02 官方原页](https://www.minimax.io/news/minimax-speech-02) 日期标签 05-16 | 受阻 | 档案首屏未覆盖该历史日，且未把 05-16 周边命中当成本日条目 |
| SRC-ARXIV | [当期公告规则、DataCite 当日登记、官方 Atom 缓存及主题筛选](../_sources/daily-20250510/RESEARCH_20261122.md#arxiv-窗口和证据边界)；核心分类 CL/LG/DC/AI 与主题补检 CV/RO、AR/PL、OS/PF、IR/MA | 受阻 | 月题录参数错误（400）与试查限流（429）有别，未重试。已核身份的正常 exact HTML 可定点恢复正文，不证明当日公告或修订覆盖 |

未发现可证实的当窗按需触发。较晚的会议出版页只用于定点查论文身份；未扫描每周组。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [OpenAI：Reinforcement fine-tuning now available](https://community.openai.com/t/1255539) | 2025-05-09 | 从 alpha 转为认证组织可采用任务 grader 微调 o4-mini，训练反馈不再只来自目标答案样例；2 + 2 + 1 = 5 | 深入完成 | 仅报告：历史发布权限与接口 |
| [Lay-Your-Scene](https://arxiv.org/html/2505.04718v1) | 2025-05-09 | 把开放词汇对象提取与 aspect-aware 布局条件生成拆开，为闭词表布局提供受限替代；2 + 1 + 2 = 5 | 标准完成 | 仅报告：低维场景布局的条件设计对照，不是约束求解器或可泛化的时延结论 |
| [QBD-RankedDataGen](https://arxiv.org/html/2505.04732v1) | 2025-05-09 | 比较把 LLM 候选重排分数作为 BM25 拟合监督的条件，表明较强的重排不保证较好的 lexical 首段模型；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限判断池内两参数拟合的负面证据，未证真实人工降本或全库召回 |
| [When Bad Data Leads to Good Models](https://arxiv.org/html/2505.04741v1) | 2025-05-09 | 区分基础输出毒性与后训练后可控性，提出干净/有毒配比可改变表示纠缠及可控性取舍；3 + 2 + 2 = 7 | 深入完成 | 仅报告：特定训练内的对齐权衡，尚不能归因给数据质量或成为训练配方 |
| [A Proposal for Evaluating the Operational Risk for ChatBots based on Large Language Models](https://arxiv.org/html/2505.04784v1) | 2025-05-09 | 将错误严重度与用户、第三方、服务方所处情境分开计量，限制单一安全失败率作上线依据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：多方风险表述可用于提问，但原文聚合公式与校准不足，不能作上线阈值 |
| [Putting the Value Back in RL](https://arxiv.org/html/2505.04842v1) | 2025-05-09 | 在同一组 rollout 上同时学习策略与生成式 verifier，再将后者用作测试时挑选或加权；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-RLHF` [共用裁判和策略的监督边界](../../../../books/part-04-training-system/31-rlhf.md#imperfect-verifier-把监督噪声与-rollout-compute-绑在一起) |
| [Osiris](https://arxiv.org/html/2505.04844v1) | 2025-05-09 | 用有构造性扰动的多跳 QA 监督小型 RAG 忠实度检测器，检验小模型是否能替代大评委的部分职责；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-RAG` [检测信号不等于实际支持](../../../../books/part-07-agent/76-rag.md#输出一致与内部风险信号不等于实际支持) |
| [Learning from Loss Landscape](https://arxiv.org/html/2505.04877v1) | 2025-05-09 | 将混合位宽搜索与目标数据权重适配分离，检验小源数据的位宽配方能否迁移；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定模型组的视觉 QAT/搜索局部验证，无真实低比特 kernel 成本 |
| [Precise gradient descent training dynamics for finite-width multi-layer neural networks](https://arxiv.org/html/2505.04898v1) | 2025-05-09 | 给有限宽多层单指标回归推导状态演化而非以无限宽近似，并提出迭代泛化误差估计；3 + 1 + 3 = 7 | 深入完成 | 整合：`WORLDVIEW-WHY-MODELS-LEARN` [固定宽深的比例极限分支](../../../../books/part-01-worldview/04-why-models-learn.md#从表达构造到学习轨迹) |
| [SpatialPrompting](https://arxiv.org/html/2505.04911v1) | 2025-05-09 | 将深度与位姿用于关键帧选择和提示而非专门 3D 模型微调，分出几何证据与 VLM 推理；2 + 1 + 2 = 5 | 标准完成 | 仅报告：室内空间问答的受限工作点；外部位姿不代表用户朝向 |
| [GlyphMastero](https://arxiv.org/html/2505.04915v1) | 2025-05-09 | 让字级与行级 OCR 特征通过交叉注意力共同条件化扩散，针对多笔画文本编辑的结构错误；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定掩码编辑与字形/OCR 消融，不是一般的多模态编码替代 |
| [T2VTextBench](https://arxiv.org/html/2505.04946v1) | 2025-05-09 | 用要求写特定字符并跨帧操作的提示和人工文本量表，揭示只测视觉质量看不到的失配；2 + 1 + 2 = 5 | 标准完成 | 仅报告：v1 并未单独量化逐帧字符及跨帧稳定性，不能采用为完整验收协议 |
| [Chain-of-Thought Tokens are Computer Program Variables](https://arxiv.org/html/2505.04955v1) | 2025-05-09 | 在乘法与动态规划任务做中间结果保留/替换反证，区分可被下一步消费的状态与其文字表示；2 + 1 + 2 = 5 | 深入完成 | 整合：`WORLDVIEW-LLM-INTELLIGENCE` [写入不保证被后续消费](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#表示可读干预有效与原生计算是三种证据) |
| [Latent Preference Coding](https://arxiv.org/html/2505.04993v1) | 2025-05-09 | 用离散潜码表示多种偏好因子，替代将异质判断全部压进同一个标签的对齐接口；2 + 1 + 2 = 5 | 标准完成 | 仅报告：离散偏好条件化的局部实验，不证各潜码的语义和跨域稳定性 |
| [Inter-Diffusion Generation Model of Speakers and Listeners](https://arxiv.org/html/2505.04996v1) | 2025-05-09 | 让说者与听者的生成动作互作条件，替代只用音频生成说者动作的单向设定；2 + 1 + 2 = 5 | 标准完成 | 仅报告：互作扩散的合成双角色动作对照，不是实时物理或人机闭环 |
| [CLAM: Continuous Latent Action Models for Robot Learning from Unlabeled Demonstrations](https://arxiv.org/html/2505.04999v1) | 2025-05-09 | 从无动作标签观测拟合连续潜动作，同时用少量动作标注约束 latent 到可执行控制的 decoder；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [潜动作与真动作的控制边界](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#latent-action-与-test-time-adaptation-都改变-control-identity) |
| [The Pitfalls of Growing Group Complexity](https://arxiv.org/html/2505.05016v1) | 2025-05-09 | 在有可复算结果的群体汇总任务中，分别改变评分数量、排布和 ICL；揭示模型能接受长输入不等于能稳定按规则折叠多方状态；2 + 1 + 2 = 5 | 标准完成 | 仅报告：可重算聚合规则的格式和规模负例，阈值不迁移任意多 Agent |
| [Scalable Multi-Stage Influence Function for Large Language Models](https://arxiv.org/html/2505.05017v1) | 2025-05-09 | 把预训练、微调参数近邻关系接入影响估计，利用曲率近似和候选过滤缩小追溯范围；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限训练谱系上的候选查找代理，非训练数据因果溯源 |
| [CodeMixBench](https://arxiv.org/html/2505.05063v1) | 2025-05-09 | 固定代码任务，只调提示自然语言的混合程度，给出英语单语 pass@1 无法测到的条件性退化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定代码测试的语言干扰切片，不认证真实多语生产代码质量 |
| [Text2Cypher: Data Pruning using Hard Example Selection](https://arxiv.org/html/2505.05122v1) | 2025-05-09 | 同一模型上将难例筛选与等量随机及全量样本对照，并拆字符串匹配与数据库执行结果；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单域数据筛选的受限取舍，不改 `TRAIN-DATA` 的配方 |
| [CacheFL: Efficient Federated Cache Model Fine-Tuning for Vision-Language Models](https://arxiv.org/html/2505.05130v1) | 2025-05-09 | 以共享类别平衡 cache 和冻结 CLIP 为起点，只聚合视觉 cache 的权重，降低每轮训练/通信对象；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部 CLIP 分类切片与通信代理，不能作隐私或端到端成本承诺 |
| [Understanding In-context Learning of Addition via Activation Subspaces](https://arxiv.org/html/2505.05145v1) | 2025-05-09 | 在同一模型的 add-k 小任务上，区分注意力头中可读的周期信号和投影干预后仍被使用的分量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定输入范围、单模型的机制实验，不另写通用 ICL 算法 |
| [OpenworldAUC](https://arxiv.org/html/2505.05180v1) | 2025-05-09 | 显式联合已知/新类域判别与类内分类，指出域比例变化下单报 HM、accuracy 或 AUROC 的评价盲区；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定 base/new 条件分布的专用评估量尺，不是路由阈值或开放世界保证 |
| [Scalable Chain of Thoughts via Elastic Reasoning](https://arxiv.org/html/2505.05315v1) | 2025-05-09 | 给思考和最终答案分配独立预算，并在 RL rollout 暴露同样的强制结束条件，让有限输出仍有答案空间；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限模型和任务的预算质量取舍，不作部署 SLO 或任意任务保真保证 |
| [Hearing and Seeing Through CLIP](https://arxiv.org/html/2505.05343v1) | 2025-05-09 | 重要修订：在既有无文本 AV 对齐之外增加对象感知 caption 蒸馏及多声源对照；不重复评分 | 深入完成 | 仅报告：局部声音定位的分支增量，不把旧核心归到本日 |
| [DSDrive](https://arxiv.org/html/2505.05360v1) | 2025-05-09 | 以 waypoint 将解释和规划的两个 head 放进同一训练约束，待检验是否比只蒸语言推理更能对齐规划；2 + 2 + 2 = 6 | 标准完成 | 仅报告：CARLA 对照下的路线与违规 trade-off，不是道路安全证据 |
| [Crosslingual Reasoning through Test-Time Scaling](https://arxiv.org/html/2505.05408v1) | 2025-05-09 | 对照生成语言、TTS 预算与题域，显示数学上的跨语言增益不足以保证域外推理迁移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测 s1 语言与领域差异，通用验证边界不变 |
| [Hide & Seek: Transformer Symmetries Obscure Sharpness & Riemannian Geometry Finds It](https://arxiv.org/html/2505.05409v1) | 2025-05-09 | 将参数对称导致的平坦方向商去，用高阶测地尖锐度检验平坦性与泛化关系；3 + 1 + 2 = 6 | 深入完成 | 整合：`WORLDVIEW-WHY-MODELS-LEARN` [等价参数化下的诊断量尺](../../../../books/part-01-worldview/04-why-models-learn.md#同一函数类别中的参数化与学习路径) |
| [Ultra-FineWeb](https://arxiv.org/html/2505.05427v1) | 2025-05-09 | 以共享 checkpoint 后的短退火结果选正种子并训练轻量过滤分类器，把种子效用与全库过滤分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：代理的方向性对照，幅度、阈值和跨规模条件不足以改变 `TRAIN-DATA` |
| [Adaptive Markup Language Generation for Contextually-Grounded Visual Document Understanding](https://arxiv.org/html/2505.05446v1) | 2025-05-09 | 在文档视觉解析与生成间引入按布局语义选择的结构化中间表示，不把通用 text-only 答案覆盖当空间 grounding；2 + 1 + 2 = 5 | 标准完成 | 仅报告：布局序列化中间表示及数据干预并存，不能归因给格式本身 |
| [Conversational Process Model Redesign](https://arxiv.org/html/2505.05453v1) | 2025-05-09 | 把用户措辞能否定位修改模式、约束是否足以执行，以及流程产物是否符合两份期望分别计量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：流程变更的评价切片，不证明真实业务行为等价 |
| [StreamBridge: Turning Your Offline Video Large Language Model into a Proactive Streaming Assistant](https://arxiv.org/html/2505.05467v1) | 2025-05-09 | 让旧轮视觉证据压缩与逐帧主动应答触发分开，由独立激活分支决定是否调用 Video-LLM；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [流式历史与独立触发](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Flow-GRPO: Training Flow Matching Models via Online RL](https://arxiv.org/html/2505.05470v1) | 2025-05-09 | 用保连续时间单点边缘的 SDE 引入 rollout 探索，把训练采样去噪步与评估生成步解耦；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [随机探索的漂移补偿和有限步核验](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#sde-consistent-rl-必须绑定-exploration-与-finite-step-transition) |
| [DiffusionSfM](https://arxiv.org/html/2505.05473v1) | 2025-05-09 | 在统一坐标中用射线原点与端点一起表征相机与场景，给逐对推断再全局优化的静态重建流程提供替代；2 + 1 + 2 = 5 | 标准完成 | 仅报告：静态多视图几何与相机估计；不改变行动条件下的状态模型 |
| [Benchmarking LLM Faithfulness in RAG with Evolving Leaderboards](https://arxiv.org/html/2505.04847v1) | 2025-05-09 | 让评判器参照同源但不同模型的人工标注摘要，量化裁判与人工一致性而不把榜单分数视为真值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-RAG` 的同源 few-shot 裁判对照，不作一般质量或排行保证 |
| [A Reputation System for Large Language Model-based Multi-agent Systems to Avoid the Tragedy of the Commons](https://arxiv.org/html/2505.05029v1) | 2025-05-09 | 把声誉用于更新后续合作边而非只写进回答提示，分开直接观察与间接传播；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-MULTI-AGENT` [重复交互和实际执行边界](../../../../books/part-07-agent/82-multi-agent.md) |
| [WaterDrum: Watermarking for Data-centric Unlearning Metric](https://arxiv.org/html/2505.05064v1) | 2025-05-09 | 将目标遗忘与相似保留数据的信号分开，用受控保留量的参考曲线校准遗忘量尺；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [删除评估需要反事实参考](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [ItDPDM: Information-Theoretic Discrete Poisson Diffusion Model](https://arxiv.org/html/2505.05082v1) | 2025-05-09 | 在有非负离散输入的 Poisson 计数观测下，用 Bayes 去噪风险在噪声轴上的积分连到点态负对数似然；3 + 1 + 3 = 7 | 深入完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` 的专用似然估计，实验量不作精确似然或一般采样结论 |
| [Reliably Bounding False Positives: A Zero-Shot Machine-Generated Text Detection Framework via Multiscaled Conformal Prediction](https://arxiv.org/html/2505.05084v1) | 2025-05-09 | 按长度校准人工文本假阳性而非设统一分数阈值，区分交换性条件下的误报界与一般检测可靠性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` 的统计校准；不充当作者身份或自动处分证据 |
| [Stochastic Variational Propagation: Local, Scalable and Efficient Alternative to Backpropagation](https://arxiv.org/html/2505.05181v1) | 2025-05-09 | 用层内标签项和相邻表示几何的对齐代理学习；保留前向依赖但不传递完整下游梯度，呈现内存与精度取舍；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`WORLDVIEW-WHY-MODELS-LEARN` [局部学习目标与端到端误差](../../../../books/part-01-worldview/04-why-models-learn.md#局部学习目标与端到端误差) |
| [ICon: In-Context Contribution for Automatic Data Selection](https://arxiv.org/html/2505.05327v1) | 2025-05-09 | 用长度匹配对照下的 ICL 响应困惑度变化给指令样本排序，再与等量随机筛选比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-DATA` 的指令数据选择代理，不作样本因果价值或全链成本 |
| [ComPO: Preference Alignment via Comparison Oracles](https://arxiv.org/html/2505.05465v1) | 2025-05-09 | 用离线偏好对方向形成策略参数的比较 oracle，分开理论更新对象与实用 head-only 变体；3 + 1 + 3 = 7 | 深入完成 | 仅报告：`TRAIN-DPO` 的严格可比较条件及反侧，不作训练收敛或内存保证 |
| [Steerable Scene Generation with Post Training and Inference-Time Search](https://arxiv.org/html/2505.04831v1) | 2025-05-09 | 分开先验采样、固定姿态下的消穿透投影与静态模拟，将推断搜索支出与重复训练支出分账；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-EMBODIED-VLA` 的仿真可行性与搜索代价案例 |
| [D-CODA: Diffusion for Coordinated Dual-Arm Data Augmentation](https://arxiv.org/html/2505.04860v1) | 2025-05-09 | 接触阶段同时约束两路腕视图扰动与动作标签；把新视角生成和真实动作坐标可用性分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-EMBODIED-VLA` 的双臂数据制备对照，不作真实机器人安全证明 |
| [LVLM-MPC Collaboration for Autonomous Driving: A Safety-Aware and Task-Scalable Control Architecture](https://arxiv.org/html/2505.04980v1) | 2025-05-09 | 把高层语言建议与低层轨迹可行性分开，新任务切换必须经控制侧核验；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [有状态的安全提交](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#从动作建议到有状态的安全提交) |
| [FG-CLIP: Fine-Grained Visual and Textual Alignment](https://arxiv.org/html/2505.05071v1) | 2025-05-09 | 将长描述的整图对齐与区域对比监督拆开，指出难负例提升可伴全局或区域指标小幅回退；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` 的粒度目标冲突，不引入新双编码器机制 |
| [Morphologically Symmetric Reinforcement Learning for Ambidextrous Bimanual Manipulation](https://arxiv.org/html/2505.05287v1) | 2025-05-09 | 按子任务而不是固定机械臂分解，约束对称变换时角色和动作一起改变；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-EMBODIED-VLA` 运动学对称前提下的控制设计 |
| [PlaceIt3D: Language-Guided Object Placement in Real 3D Scenes](https://arxiv.org/html/2505.05288v1) | 2025-05-09 | 由唯一位置对齐评分改为分别检查约束是否满足、所有约束是否同时通过，允许多组有效输出；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-EMBODIED-VLA` 的合取验收量尺，不作通用 3D 几何可行性 |
| [SITE: towards Spatial Intelligence Thorough Evaluation](https://arxiv.org/html/2505.05456v1) | 2025-05-09 | 用同步多视点信息构建视角配对与跨视点运动排序，区分固定位姿题无法测出的参考系转换；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` 的时空证据控制，不能代替闭环验收 |
| [Bring Reason to Vision: Understanding Perception and Reasoning through Model Merging](https://arxiv.org/html/2505.05464v1) | 2025-05-09 | 保留视觉 tower/projector，只合并同基座语言头的权重差分，并用逐层干预区分一般与数学 VQA 的敏感性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` 的有限权重干预，不作感知与推理的普遍定位 |
| [Mogao: An Omni Foundation Model for Interleaved Multi-Modal Generation](https://arxiv.org/html/2505.05472v1) | 2025-05-09 | 在共享跨模态历史上分开文本 AR 与图像 flow 的状态读域，训练 mask 划清 clean 历史和 noisy 当前图；3 + 2 + 2 = 7 | 深入完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` 的不对称消费实例，不作服务成本或整合收益保证 |
| [Enhancing Text2Cypher with Schema Filtering](https://arxiv.org/html/2505.05118v1) | 2025-05-09 | 把查询可见的数据库 schema 裁剪同训练数据筛选分开，给提示费用与可执行性分账；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-RAG` 的 schema 可见性约束，不能以短提示批准数据库读写 |
| [Sparse Training from Random Initialization: Aligning Lottery Ticket Masks using Weight Symmetry](https://arxiv.org/html/2505.05143v1) | 2025-05-09 | 用功能保持的通道双向置换对齐已训练模型，再搬运掩码，检验掩码能否脱离原初始化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`WORLDVIEW-WHY-MODELS-LEARN` 的掩码迁移工作点，不作任意随机子网可训保证 |
| [Probabilistic Embeddings for Frozen Vision-Language Models: Uncertainty Quantification with Gaussian Process Latent Variable Models](https://arxiv.org/html/2505.05163v1) | 2025-05-09 | 在冻结视觉语言编码后建立联合概率表示，分出不确定性校准与原任务命中率；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` 的后验校准出口，不作跨分布拒判可靠性 |
| [Unveiling Language-Specific Features in Large Language Models via Sparse Autoencoders](https://arxiv.org/html/2505.05111v1) | 2025-05-09 | 将高单语性评分与投影移除后的跨语言损失分开检验，区分关联特征与受控干预；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE` [可读、干预与原生计算的边界](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#表示可读干预有效与原生计算是三种证据) |
| [EAM: Enhancing Anything with Diffusion Transformers for Blind Super-Resolution](https://arxiv.org/html/2505.05209v1) | 2025-05-09 | 以独立的低分辨率 latent 分支加入文本和带噪 latent，避免不同条件在输入处相加；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` 的超分条件分责，不作图像保真与训练成本保证 |
| [EcoAgent: An Efficient Edge-Cloud Collaborative Multi-Agent Framework for Mobile Automation](https://arxiv.org/html/2505.05440v1) | 2025-05-09 | 将设备端观察是否达成预期与云端重计划连接，仅在失败信号后用压缩历史补充云上下文；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-MULTI-AGENT` 的端云职责和调用代价，不作手机端上线决策 |
| [clem:todd: A Framework for the Systematic Benchmarking of LLM-Based Task-Oriented Dialogue System Realisations](https://arxiv.org/html/2505.05445v1) | 2025-05-09 | 交叉组合同一任务下的用户模拟器、被测模型和对话架构，避免把仿真用户困难度归因给目标系统；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` 的交互对照，不作真实用户或预约履约复现 |
| [PR2: Peephole Raw Pointer Rewriting with LLMs for Translating C to Safer Rust](https://arxiv.org/html/2505.04852v1) | 2025-05-09 | 把局部原始指针减少、通过编译和已给测试分开验收，不让表面转译替代内存安全验证；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`PLATFORM-SECURITY` 的防御性审计和限定行为测试 |

## 4. 证据与知识整合

### [OpenAI：Reinforcement fine-tuning now available](https://community.openai.com/t/1255539)

[首帖 API](https://community.openai.com/t/1255539.json) 的 `post_stream.posts[0].created_at` 为 `2025-05-08T17:33:28.159Z`，对应北京时间 05-09 01:33:28.159，是本窗的正式开发者公告。 [2024-12 alpha 原帖](https://community.openai.com/t/1045343) 已展示过 RFT，因此不把机制首创归到本日。本次确认经认证的组织能为 o4-mini 提供任务相关 grading 信号；同帖添加 GPT-4.1 nano 的常规 SFT 是支持面的变化，不单列研究家族。

有训练信号不等于有独立验收：若同一 grader 既当训练目标又当验收裁判，分数上涨只说明该量表上的变化。发布未披露优化算法、梯度与采样实现或可比消融；单家客户案例未给可独立复算的任务定义、原始基线与分母，也不纳入性能证据。当前 API 文档不回填 2025 首发时的合同。拟归属 `TRAIN-RLHF`；[现有 Ch31](../../../../books/part-04-training-system/31-rlhf.md) 已把可验证奖励和外部评价分开处理，厂商历史资格/型号不改变该解释，故仅报告。

以下 arXiv 审阅均使用对应 v1，并保留各自证据边界。[登记和逐项恢复位置](../_sources/daily-20250510/RESEARCH_20261122.md#精确-v1-候选与证据恢复点)和[分批读取记录](../_sources/daily-20250510/RESEARCH_20261122.md#第一批恢复精确-v1)可核。[独立稿及作者制品](../_sources/daily-20250510/RESEARCH_20261122.md#作者与出版入口定点核验的停止点)不当成 v1 实证。

### [Lay-Your-Scene](https://arxiv.org/html/2505.04718v1)

§3 先用 LLM 提名对象及计数，再让布局 DiT 直接去噪归一化框坐标；全局 prompt、局部描述、比例与噪声时间是独立条件。Table 4 在固定描述集下显示布局 FID 下降，Table 5 又表明换提取器能改变结果，这两步不能相互抵消。NSR-1K 的计数得分与空间得分并未处处领先，端到端几何控制和代价不能由 L-FID 认证；只报告本布局任务，不补一份通用生成范式。

### [QBD-RankedDataGen](https://arxiv.org/html/2505.04732v1)

v1 用 TREC 两组人工判断池，比同一候选中的 LLM 重排，以及把该排序用于 BM25 的两个参数。文档拆分无重叠，训练 query 可在测试出现；只有 15 个和 10 个独有的测试 query，未单报。Tables 2–5 中，重排改善不转成稳定拟合：ClinicalTrials 的 LLM 拟合 MAP 低于默认 0.837，CORD-19 一条单文档分支为 0.803 对 0.796 而 pairwise 不如默认，不能概括为所有指标都退步。人工金标有效性、实际人工节省与全库召回是不同命题；这只给 [Ch76](../../../../books/part-07-agent/76-rag.md) 已分责的检索与重排提供受限反例。

### [When Bad Data Leads to Good Models](https://arxiv.org/html/2505.04741v1)

v1 §3–5 的 OLMo-1B 对照固定干净数据量，却让总训练 token 从约 20.1B 变到 25.7B；不能把收益完全归给配比。线性探针显示部分头可更好区分毒性，不给表示或输出机制的普遍因果解释。Tables 1–2 中基础输出表现更差，干预与 SFT/DPO 主要是不同的毒性/能力代价曲线，强干预也会明显恶化语言模型交叉熵；不取其他攻防段。

### [A Proposal for Evaluating the Operational Risk for ChatBots based on Large Language Models](https://arxiv.org/html/2505.04784v1)

只复核 v1 的防御评价：§3.1/3.3–3.5 将机构、用户与第三方分开，§4.3 用行业与年龄权重演示敏感性。§3.5 正文说取较高子风险，但对应式印作带截断的 min，用户子项所用年龄/行业因子也不完全一致；没有独立实际损失或误报校准。该稿只能提示明确受害方和权重，不能作为可实施的风控分数或安全承诺。

### [Putting the Value Back in RL](https://arxiv.org/html/2505.04842v1)

v1 §4 Eq. 4–5 让同一 policy 用 rollout 的题目、解答和可核对错标签，再学一个提示化的生成式判断目标，不把生成式 verifier 当作策略更新中的 value network。§5 Figs. 4–8 比较 pass@1、同样本数的 BoN/加权及独立 head；提高验证 loss 权重在 GRPO 里会压低解答准确率。共享权重不免多次解答、逐条评分和权重回归，也不证训练或 serving 净速。Ch31/Ch33 已把共用模型的监督权限、共同错误、权重/rollout 与独立验证分开，本项提供额外受限例证而不搬运新的训练配方。

### [Osiris](https://arxiv.org/html/2505.04844v1)

v1 §2–3 的受控训练将 GPT-4o 核验及扰动的 MuSiQue 转为 Qwen2.5-Instruct 的微调数据。RAGTruth 的 7B 微调行相对 GPT-4o 召回 0.938 对 0.710，同时 precision 0.366 对 0.446、F1 0.527 对 0.548；因此支持高召回筛查，不支持通用替代判官。应以表内差值 0.228 为准，正文的 23.8% 不采；需要时另有 GPT-4o mini JSON 修复，同硬件/精度/SLO 的成本对照未报告。Stanford 同家族课程稿只标项目年，早期仓库提交不是论文公开日。Ch76 已把事后检测、原文支持与最终事实判决分开，保留人工复查和独立支持回读，不增加另一个阈值配方。

### [Learning from Loss Landscape](https://arxiv.org/html/2505.04877v1)

v1 §2–3 在小代理集搜索每层 W/A 位宽、以 BOPs 项约束方案，部署前在目标集用量化感知方式适配权重。Table 1 的 ResNet/ MobileNet 示范主要报告到收敛的 epoch，Table 4 对同 EdMIPS 的小 ImageNet 子集和 CIFAR-10 方案做局部对比；训练/搜索量与设备 latency 不是同一口径。没测 LLM kernel、任务/SLO 或相同质量的端到端净省，只报告视觉代理搜索工况。

### [Precise gradient descent training dynamics for finite-width multi-layer neural networks](https://arxiv.org/html/2505.04898v1)

v1 Assumption A、Thm 3.2 和 4.3 分开回答「怎样近似 GD 轨迹」及「如何估计测试风险」。独立标准化次高斯设计、正则激活/回归 link、样本和维度同比例以及有限步数/宽深给出量级受控的误差；第一层的行分布由带历史校正的状态演化描述，后层在给定初始化的理论代理下可追踪。增广算法用训练内的导数估计校正，不需要真方向，但不意味着免费测试。§6 的小网络演示部分设定下可捕获风险回升；较宽/较深及非正则切片是反侧，模拟的 t10 设计也超出严格次高斯条件。[Ch4 的学习轨迹段](../../../../books/part-01-worldview/04-why-models-learn.md#从表达构造到学习轨迹)保留已有 mean-field 分支，并列固定宽度比例极限下的另一解释，不外推真实 Transformer 或自动早停。

### [SpatialPrompting](https://arxiv.org/html/2505.04911v1)

§3 先用深度、SLAM 位姿和语义特征选帧，再把图像、相机 pose 与提示/标注提供给冻结 VLM；RGB 分支仍依赖先估深度。Table 2 移除 annotation 造成的退步比移除选帧或位姿大；在 SQA3D 上去掉位姿反略升（53.05 对 52.74），附录 B.4 还报告误把相机方向当作用户方向。不把含 few-shot annotation 的免重训协议写成无示例或无需几何；局部室内 QA 结果不代持久状态。

### [GlyphMastero](https://arxiv.org/html/2505.04915v1)

§3.3–3.4 的单字和整行均从 PaddleOCR 提取多层特征，用局部 query 读全局条件，再引导 inpainting；不是替换 OCR。Table 3 同消融设置比较 FPN、backbone/neck glyph attention 与局部/全局单独输入，表内字符与样式指标变化不同。定量 AnyText-Eval 目标等于原串，重绘未充分代表换字；长字符串和目标过短而框过宽会退化，只报告该编辑条件。

### [T2VTextBench](https://arxiv.org/html/2505.04946v1)

§3–4 以三名人评的整体有序等级检查六类提示，Table 2 同时见类别变化与缺项；动态变形和随机字母提供额外失败切片。此量尺没有独立记录逐帧字符正确率与跨帧保持分数，无从由均分反推故障归因，也没有数据成员证据证明论文推测的训练逐词记忆。它支持将文本控制列成专门检查，不支持生产成功率或后版排名。

### [Chain-of-Thought Tokens are Computer Program Variables](https://arxiv.org/html/2505.04955v1)

v1 §3.2–3.3 在特定任务上微调 Qwen2.5-1.5B，删去非结果文字后仍能作答；压成带独立读写头的 latent 数值时，部分更难的 DP 退步。§4.1 对 4×4 逐位乘法与格点 DP 单次替换一个中间值，把后续结果与独立程序模拟比对；乘 1 时模型可跳过改写的进位并复制输入，说明可记录的值不是每次都被消费。它不能证明自然 CoT 忠实或压缩必省端到端时间。[Ch8 的三类证据](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#表示可读干预有效与原生计算是三种证据)只新增可写中间状态和独立重算对照，不扩大到自然任务的隐状态。

### [Latent Preference Coding](https://arxiv.org/html/2505.04993v1)

§3.2–3.4 让 prior 从提示估计离散码、posterior 从成对偏好监督该分布，再将码接入 DPO/IPO/SimPO。§4 的 UltraFeedback 1,000 样本留出和随机翻标签对照给有限增益/失稳；码数 32–64 的局部峰值、来源聚类与单模型消融不认证码语义。额外条件模块、训练和质量回归成本，不能由偏好准确率代账。

### [Inter-Diffusion Generation Model of Speakers and Listeners](https://arxiv.org/html/2505.04996v1)

§3.3 先分支去噪，再通过角色间信息交换生成两套动作；§4.1 将 TWH 听者动作插值后与 ZeroEGG 说者数据结合，不是可观测的真人交互轨迹。Table 3 的 Inter-Diff 单项令 FGD 25.9→20.1，却令节拍对齐 0.70→0.63；完整组合较好不等这项单独全胜。没有固定次要角色且只替换真实反馈的对照，§6 也保留 DDPM 实时性限制。

### [CLAM: Continuous Latent Action Models for Robot Learning from Unlabeled Demonstrations](https://arxiv.org/html/2505.04999v1)

v1 §3 分开观测转移的未来重构、少部分标注的动作解码、在伪标专家演示上训练策略。动作 decoder 与潜动作模型联合训练而非事后拟合，不要求标签来自专家动作，但仍要求同一可执行接口和够广的动作探索。Tables 2–3 比较离散/连续、独立/联合及 WidowX 小规模任务，§8 明确跨本体、野外人类视频和全动作覆盖均未建立。Ch26 已把预测可能性、原生动作标签、执行接口和联合预训分开，不因该具名实验重复大段写入。

### [The Pitfalls of Growing Group Complexity](https://arxiv.org/html/2505.05016v1)

§3–5 在约千个随机评分矩阵上以同一明确聚合规则生成真值。Phi-4 在 200 ratings 时 item JSON 为 0.53、user JSON 为 0.24，但测试用的是包含平局的答案重叠，并非整排序严格一致；few-shot、解释和输出更多候选都可能改变指标。大矩阵不是简单上下文长度试验，更不证普遍群体偏好推断。

### [Scalable Multi-Stage Influence Function for Large Language Models](https://arxiv.org/html/2505.05017v1)

v1 §4.1–4.3 将微调参数对预训参数的近邻约束作为事后近似，再用 EK-FAC、damping 和近邻候选估测影响。§5.1/Table 1 的质量—运行量评估与 §5.3/Fig.3 的事实查找不同；后者在 BLOOM→BLOOMZ 小模型限定数据池用 MRR/Recall@10，不能解释任意训练样本的反事实移除，词嵌入和 LayerNorm 等模块也未覆盖。

### [CodeMixBench](https://arxiv.org/html/2505.05063v1)

v1 §3–5 将 BigCodeBench 的自然语言与 docstring 改写，代码执行沿用原测试，greedy 单样本 pass@1；语义主要由同类模型回译加 embedding 相似度确认，不能证逐题等义或等 token。Table 3 中 StarCoder2-3B 随 0.6/0.9 条件从 21.4 到 9.3/9.1，但也有 0.9 反升或超过英文的局部行。保留条件切片而非所有模型随混合度单调退化。

### [Text2Cypher: Data Pruning using Hard Example Selection](https://arxiv.org/html/2505.05122v1)

v1 §3–4 的难例选法依赖项目的数据库/数据源、查询长度和 Cypher 结构启发式；等量随机和难例都用 16,173 条、约 1K steps，40K 全量用约 2.5K。Table 1 难例最佳执行 exact match 为 0.2639、随机 0.2550、全量 0.2740；不因少 steps 把筛选/全费计为同质量降本，也不外推其他语言或未见库。

### [CacheFL: Efficient Federated Cache Model Fine-Tuning for Vision-Language Models](https://arxiv.org/html/2505.05130v1)

v1 §3.1–3.2 的端保持冻结 CLIP 与 cache 对应标签，学习视觉 cache 权重后聚合；类别均衡的生成数据先决定 cache 支持。§4.1–4.2/Table 1、Fig. 5 与 Table 2 比较冻结基线与若干 FL 方案，部分从零训练基线骨干/初始化不同；上传参数量与估算 FLOPs 不是端到端链路和耗时，不能由传参少推出隐私保证。

### [Understanding In-context Learning of Addition via Activation Subspaces](https://arxiv.org/html/2505.05145v1)

v1 §2–5 只在 Llama3-8B-Instruct、x∈[1,100]、k∈[1,30] 下分析。§4.3/Fig.7 保留个位子空间后个位错误低但整答仍可能错，投影到正交补时个位错误增加，这强于只给 probe 相关性；解释仅覆盖选过的头和干预路径，不能由正交补反例直接认定原生算法或所有加法样本。

### [OpenworldAUC](https://arxiv.org/html/2505.05180v1)

§3–4 的量尺从 base 和 new 各抽一个例，要求域排序正确且两边类内预测都正确；只改二者混合比例、且各自条件分布固定时，该 pair 指标不被占比直接推高。§5–6 在 VLM prompt-tuning 的训练划分和受控图像集下核 GMoP，不能由一项综合面积推线上阈值、类内漂移或真正未知标签检测。

### [Scalable Chain of Thoughts via Elastic Reasoning](https://arxiv.org/html/2505.05315v1)

v1 §3.2 把思考预算耗尽时的显式结束与预留终答预算写进训练 rollout，实验训练用 1K+1K，不等总输出上限简单截尾。§4.4/Table 2 的交叉对照支持思考/终答消费均有贡献，但 Table 3 再迭代反退，紧预算仍低准确率；token 指标不直接给墙钟，也不能推广到没有同样分隔和解析合同的输出。

### [Hearing and Seeing Through CLIP](https://arxiv.org/html/2505.05343v1)

较早 [WACV 2024](https://openaccess.thecvf.com/content/WACV2024/papers/Park_Can_CLIP_Help_Sound_Source_Localization_WACV_2024_paper.pdf) 已把音频映射为 CLIP 可读 tokens，并做图像/特征对比对齐。v1 §3.6/Eqs. 6–7 新增对象感知的 LLM 文字监督，不将标注类别交给部署。Tables 2/9 的同 144K 音画训练人口显示定位受益依数据集，旧式集有微小或没有增益，若干多声源切片更明显；生成 caption 与教师额外计算入账，标签自由不等无文本训练或部署无误定位。

### [DSDrive](https://arxiv.org/html/2505.05360v1)

§III/IV 的 waypoint 将解释和规划共同训练，Table II 的 Long 情形对同为 1B 的 LMDrive 改善路线完成率却降低违规分数；Table III 的短/微型情形亦非所有分项上升。Table IV 同 1B 两者均约 0.05 s，DSDrive 峰值显存 8,082 对 6,682 MB，不能写同规模提速。闭环只在 CARLA 实测，没有真车、其他路况或安全承诺。

### [Crosslingual Reasoning through Test-Time Scaling](https://arxiv.org/html/2505.05408v1)

§3–4 对英语后训 s1.1 将思考预算在 0.5k 到 8k 范围调整，MGSM 等数学题显示容量和语言切片的收益；§6–7 强制语言并换题域后，文化常识和部分非 STEM 不随预算增长。生成 token 推算 FLOPs 并非墙钟，跨域答案抽取另用了模型评委；翻译题、真实场景与临床能力不等同。

### [Hide & Seek: Transformer Symmetries Obscure Sharpness & Riemannian Geometry Finds It](https://arxiv.org/html/2505.05409v1)

v1 §3.2 的可逆因子换基保持注意力子块的乘积；§4–5 先商去等价方向，再取水平扰动的局部测地增损，二阶项不同于坐标中直线扰动。实现有满列秩与近似半径条件；§6 Figs. 4–5 在既有 CLIP/ImageNet 与 BERT/MNLI 微调模型上得到更强的负秩相关，不足以推出泛化的普遍排序，亦不是改变尖锐度的因果干预。求投影/测地近似比已有坐标度量多一层计算。[Ch4 的等价参数化段](../../../../books/part-01-worldview/04-why-models-learn.md#同一函数类别中的参数化与学习路径)新增该诊断量尺和适用条件，不改已有优化路径解释。

### [Ultra-FineWeb](https://arxiv.org/html/2505.05427v1)

v1 §2.2–2.5 先用 1B 模型的共享 1.1T-token checkpoint 在 10B-token 退火中以 30% 权重混入候选，再选择种子训练 fastText；110 H100 GPU 小时是单轮退火估算，不能忽略共享 checkpoint 和全库筛选。App C Table 14 的 FineWeb-edu 对 FineWeb 平均差分方向一致，但短退火为 +0.33，从零 100B 为 +2.00，幅度不可直接标定。§3.1/Tables 4–6 是 MiniCPM-1.2B 约 104B tokens 的实测，有单项退步；8B/8T 是拟合估计，不是已训练试验。阈值未扫参，不能继承污染检查或跨尺度保证；因此保留为 [Ch27 短训效用边界](../../../../books/part-04-training-system/27-data.md)的受限报告点，不另写数据配方。

### [Adaptive Markup Language Generation for Contextually-Grounded Visual Document Understanding](https://arxiv.org/html/2505.05446v1)

§3.1–3.2 让模型先生成适合布局的 Markdown、JSON、HTML 或 TikZ，再拿中间表示回答；也可保直接问答路径。§4.4 是逐步添加 DocMark-Pile/DocMark-Instruct 等监督的比较，改变了数据量/训练阶段，不是同监督量单换中间表示；不能由问答分数认证视觉绑定、审计或推理净省。

### [Conversational Process Model Redesign](https://arxiv.org/html/2505.05453v1)

v1 §2.3 与 §4.1–4.4 分别比较用户预期和预定义规则应得的模型；能说出模式不等参数齐全，两份期望也可能冲突。用户试验只考小流程与预定义变换，靠元素级相似度判定，不认证行为可达、执行副作用或生产业务正确性。可用作诊断样例，不据此改变 workflow runtime 的机制。

### [StreamBridge: Turning Your Offline Video Large Language Model into a Proactive Streaming Assistant](https://arxiv.org/html/2505.05467v1)

v1 §3.2 用轮次衰减压缩视觉缓存，同时把逐帧是否触发交独立轻模型，轮内压缩与触发条件不互相签字。§5.3 在三种可接入 Video-LLM、有限 token 上限和 A100 的局部时延测试中比较截断/平均压缩；阈值有过早/太晚和漏触发的取舍，单流时延不授用户端实时 SLO。Ch23 已区分压缩证据、独立触发以及外部 commit/cancel，不重复加写。

### [Flow-GRPO: Training Flow Matching Models via Online RL](https://arxiv.org/html/2505.05470v1)

v1 §4.2 在理想连续模型中以改漂移补偿加噪，维持各时刻边缘，不代表共享路径、有限步 solver 或输出完全等价。§4.3、Fig. 5/App B–C 的 SD3.5-M 训练用 10 步 rollout、评价仍 40 步；无 KL 的步数对照只支持当时训练成本变化。Table 2 的终局 reward 提升可伴图像质量/多样下降；KL 的收益也是所测约束，不保证其他评分器或服务延迟。Ch24 已落盘的段落只补漂移补偿、单点边缘和正当的实际采样条件，不写这些训练数字或性能主张。

### [DiffusionSfM](https://arxiv.org/html/2505.05473v1)

§3 用世界坐标的像素射线原点/端点联合预测相机及场景，齐次映射控制远点范围，训练 mask 标明缺深度并限制损失。§4 Tables 1–2/4 的相机中心经最优相似对齐，Chamfer 的前景与全体口径不同；1.91 s 是 A5000 的受限十次去噪设置，不授系统速度。05-04 作者代码先行，不等于正文首公开；多次生成的区别也不是概率校准、动作条件转移或真实控制证据。

### [Benchmarking LLM Faithfulness in RAG with Evolving Leaderboards](https://arxiv.org/html/2505.04847v1)

§5 用同一文章的其他九份带人工标签、支持位置的摘要作为裁判示例，§6.3/Table 2 的 FaithBench balanced accuracy 与 macro-F1 为 84.0%/82.1%（o3-mini-high）。限于具有同源示例的设置，且灰区人审也分歧，裁判存在少报。检验忠实度与能否产生有用答案是两件事，不把跨裁判排行当真值。

### [A Reputation System for Large Language Model-based Multi-agent Systems to Avoid the Tragedy of the Commons](https://arxiv.org/html/2505.05029v1)

§3.4 中直接交互能新建或维持边；转述只可重新评估已有关系，不能无接触建边。Table 1 末五轮五次运行，完整与去传播版本的参与率为 0.85/0.81，去声誉为 0.29；这是同构 LLM、两项模拟下的机制对照而非抗串谋或可靠路由证明。Ch82 已有「重复交互、可观察信誉与后续互惠机会」及外部执行分责。

### [WaterDrum: Watermarking for Data-centric Unlearning Metric](https://arxiv.org/html/2505.05064v1)

§5.2/Table 2 检查重训参考模型里 forget/retain 的辨别；§5.3/Table 3 另以部分保留并重训的参考组检查已知比例的校准。文中含完全重复或语义重复的辨别对照，数据标记强度在这些受测设置更能分开两组；不能把标记减弱、单一数据集校准或下游效用当完全删除。Ch66 已明确把指定训练集删除与只看拒答、输出抑制区分。

### [ItDPDM: Information-Theoretic Discrete Poisson Diffusion Model](https://arxiv.org/html/2505.05082v1)

§3.1 与 §4.1–4.2 Eq.21–23：观测是条件于输入强度的计数，不是可任取词表的 categorical 状态替换。对非负离散输入，端点退化/高强度可辨及准确后验均值使重建与先验残项趋零，理想全区间风险积分才等于点态 NLL。§5 Eq.27 的学习去噪器引入近似误差，有限 log-SNR 数值结果另有截尾/积分口径；§6.3 的受限 CIFAR / LMD 对照不能当精确似然或任意类别、量化和生成质量保证，不采用 Eq.28 的有限区间写法作无条件界。

### [Reliably Bounding False Positives: A Zero-Shot Machine-Generated Text Detection Framework via Multiscaled Conformal Prediction](https://arxiv.org/html/2505.05084v1)

只读 §3.3–3.4、§5.2 与 Table 3 的误报校准：按人工校准文本的长度区间各自估计分位，目标是交换性条件下控制假阳性。有限数据分桶与部署人群、长度变化限制可用性；实验观察的 FPR 不证明单个文本作者身份或始终保持检测召回，不提供 evasion、操作材料或执法依据。

### [Stochastic Variational Propagation: Local, Scalable and Efficient Alternative to Backpropagation](https://arxiv.org/html/2505.05181v1)

§3.2–3.3.2 的后验对前一层条件化；局部监督和固定投影不取消前向依赖，相邻批表示的余弦关系只是 KL 代理。§5.3/Table 3 的 ViT 按块汇报，其中 ImageNet 的 BP 79.4%/20.70 GB 对 SVP3+ 72.43%/6.54 GB（原表标记/设置须保留），另有更大精度损失，不能据内存代理承诺端到端训练速度。§6 的长程依赖限制与 Ch4 既有分责一致，不作全局梯度等价或替代保证。

### [ICon: In-Context Contribution for Automatic Data Selection](https://arxiv.org/html/2505.05327v1)

§3.2 比较将单一样本用作上下文与同长度随机无意义序列，对固定考察集的目标困惑度变化。§5/Table 2 等量 7,800 条、同一 LLaMA3.1-8B 下，与随机和其他筛选器比较；判定来自 GPT-4，不是每条样本实际梯度贡献的真值。单样本 ICL 与批训练机制不同，筛选成本不能从下游训练 FLOPs 抹掉。

### [ComPO: Preference Alignment via Comparison Oracles](https://arxiv.org/html/2505.05465v1)

§3.1 的保证要求存在与全部离线对的严格双向似然改善相容的光滑目标及稀疏梯度；最好迭代的驻点界不自动提供选择器，冲突或并列的对无法凭此获保证。§3.2 的实用版本只扰动输出层、另做裁剪，不是同一受证更新。Table 1 为五次择优，Mistral-Instruct 在 Arena-Hard 上由 clean DPO 的 14.2 降至 10.5，不能宣称普遍改进。

### [Steerable Scene Generation with Post Training and Inference-Time Search](https://arxiv.org/html/2505.04831v1)

§2.3 先固定方向投影平移来消穿透，再用 Drake 让不稳定物体静置；训练于可行样本并不保证输出自动可用。§3.3 训练后检查点需防对象数过优化；§3.5/Fig.7 单个 Dimsum 案例中 MCTS 313 次得 34 个可行物体，best-of-three 为 21，两者非等预算，未直接比较训练与搜索净成本。不外推动态执行、任意物理约束或普遍净速。

### [D-CODA: Diffusion for Coordinated Dual-Arm Data Augmentation](https://arxiv.org/html/2505.04860v1)

§4.2–4.3 接触期共用扰动要求并校验运动学可行，再从合成观察构造关节标签；非接触时不强制双臂共享。Appendix Table 3 的仿真 Lift Ball，完整 73.3、去约束 57.3，但 §5.3 Table 1 的腕视图对 Push Box 弱于带全局相机的 VISTA，不能把收益普遍归因给生成真实性，亦不认证实体接触的安全或有效范围。

### [LVLM-MPC Collaboration for Autonomous Driving: A Safety-Aware and Task-Scalable Control Architecture](https://arxiv.org/html/2505.04980v1)

只保 §IV-B/IV-D、§V-C 的防御性接口比较：LVLM 提议，控制器以当前问题的可行性作切换边界，并可返回二值反馈或延续原任务。30 组仿真中 133 个模型提意图有 9 个由中间问题介入或拒绝；不把单一模拟分布、组合处理或既有轨迹候选当真实道路保证。Ch26 已区分动作建议、实时状态核验与提交。

### [FG-CLIP: Fine-Grained Visual and Textual Alignment](https://arxiv.org/html/2505.05071v1)

§3.1 / §4.5 Table 6：Stage2 全局项上加区域项，COCO 框 top-1 从 46.8 到 53.7，DCI 双向检索略降；再加硬负例，FG-OVD hard 24.5 到 46.1，但框 top-1 退至 52.3。该训练和数据组合支持分指标验收，不将样本增多、长位置编码和目标贡献混成一个全局提升。

### [Morphologically Symmetric Reinforcement Learning for Ambidextrous Bimanual Manipulation](https://arxiv.org/html/2505.05287v1)

§3 同一子任务策略可随形态对称变换交换臂；§4.1 对单一联合策略、固定臂分解与仅增强作比较，异质分工中差异更明显。§6 的有效前提主要是关节位置/末端位姿的运动学对称，不包含一般动力学或力矩对称；蒸馏与真实执行误差仍需另验，不授任意机械形态或生产控制安全。

### [PlaceIt3D: Language-Guided Object Placement in Real 3D Scenes](https://arxiv.org/html/2505.05288v1)

§3.2.1–2 分开语言/空间条件逐项准确与全项通过，因而不是预定点位召回。Table 2 中加旋转头改善旋转分数（7.3→9.5）却降低整体约束准确与完整成功（52.0→50.3；27.8→26.7），不能用某个子指标替合取 gate。§6 仅认水平表面，没处理不一致指令，不把静态评测转成执行安全。

### [SITE: towards Spatial Intelligence Thorough Evaluation](https://arxiv.org/html/2505.05456v1)

§4.2 固定同一同步拍摄片段，静态题以同一步骤的难负例测 ego/exo 匹配，动态题给第一人称端点再排外部视角关键事件。§5.2/Table 3 的人机差异限该问题设计，不能从实例推单一空间能力；§5.3 少数模型的 LIBERO 关联不证泛化或执行因果。

### [Bring Reason to Vision: Understanding Perception and Reasoning through Model Merging](https://arxiv.org/html/2505.05464v1)

§2 的合并使用同一语言基座的差向量，冻结视觉塔与投影；§5/Fig.4–5 用语言基座/未合并权重回填和常数替换得到不同的层敏感性。一般/数学 VQA 只是观测代理，替换扰动并非净删除单一能力。结论限相容基座和所测模型，不能把早层、晚层等同固定能力模块。

### [Mogao: An Omni Foundation Model for Interleaved Multi-Modal Generation](https://arxiv.org/html/2505.05472v1)

§3.1：历史图同时保留 ViT 语义与 VAE latent；文字读文字/ViT、待生成图的 noisy VAE 读三者，shared attention 不等 FFN/QKV 参数同一。§3.3/Fig.5 的动态 mask 分隔 clean 历史和用于 flow 的 noisy 项；这确立训练可见性，并非等价缓存或完整时延实测。§4.2 interleave 对照主要定性，§4.5 Table 5/Fig.8 为 1.5B、256px 的开发消融，不能批准生产内存或对比分离模型的净速。

### [Enhancing Text2Cypher with Schema Filtering](https://arxiv.org/html/2505.05118v1)

§3.2 与 §4.2/Table 3/Fig.6：生成前筛选节点、边、属性，与本窗 05122 的训练样本筛选是不同阶段。精确匹配降低输入 token，但在执行结果口径下两种模型略有下降，另一个受测模型改善；估算费用依赖价格、假定吞吐以及已提供的 schema，不能作任意数据库正确性或生产成本保证。

### [Sparse Training from Random Initialization: Aligning Lottery Ticket Masks using Weight Symmetry](https://arxiv.org/html/2505.05143v1)

§3 的逐层激活匹配同时置换相邻层的输入/输出维，避免把重排当模型函数变化；这个映射用学习后的表示，不是仅看初始化。§4.1 Fig.5–6 中相对未经对齐的搬运改善，但在 k=0 两种受测方法都不好，存在 rewind 条件，不把低连通屏障当掩码可直接跨模型复用或证明唯一原因。

### [Probabilistic Embeddings for Frozen Vision-Language Models: Uncertainty Quantification with Gaussian Process Latent Variable Models](https://arxiv.org/html/2505.05163v1)

§3.2 在冻结 CLIP/BLIP 之上共享低维变量、分别重构两模态；§4.2 测从低不确定样本起的检索质量，不等于逐项风险概率。§4.5/Table 4 的 GroVE 在受测 VQA 下 ECE 从 deterministic 0.56 到 0.24±0.04，准确率却未超过 78.20（GroVE 77.48±2.15）。不能把额外拟合的指标改善等同模型更懂图像或任意新分布校准。

### [Unveiling Language-Specific Features in Large Language Models via Sparse Autoencoders](https://arxiv.org/html/2505.05111v1)

§5.1–5.2/Fig.5：在残差流投影掉目标语言高分的两个 SAE 方向，同语言的 CE 上升通常比其他语言大，并随层变化。不把这种干预、特征协同或有限语言集解释为单语能力被移除、唯一存储位置或全任务因果；Ch8 已分开可读性和介入证据。

### [EAM: Enhancing Anything with Diffusion Transformers for Blind Super-Resolution](https://arxiv.org/html/2505.05209v1)

§3.1/Fig.2 的三路 DiT 只在 attention 内交换；低分辨输入是显式条件，不与带噪状态相加作为同一份证据。§4.3/Table 2 选点分别为 30k/80k，独立分支的感知分数有改善也有退步，PSNR 19.75/20.07，不能用步数或好看的生成结果批准墙钟成本、真实恢复或同等设置的所有收益。只读 2025 v1，不引 v4。

### [EcoAgent: An Efficient Edge-Cloud Collaborative Multi-Agent Framework for Mobile Automation](https://arxiv.org/html/2505.05440v1)

§3/Fig.3 把执行、步骤验证与计划修订交给三种职责。AndroidWorld Table 2 的 OS-Atlas 组合在增加观察/重规划后 18.97%→27.57%，同时云调用和 token 上升；模型内对比不等于节省总成本。§4.4 的云调用量与云 token 不是设备能耗、网络时延或屏幕动作的安全验证。

### [clem:todd: A Framework for the Systematic Benchmarking of LLM-Based Task-Oriented Dialogue System Realisations](https://arxiv.org/html/2505.05445v1)

§3.2/§5.1 Table 2 的对话任务成功率会随模拟用户翻转架构相对顺序，例如 Llama-3.2-3B 对 Qwen2.5-32B 时 Modular-LLM 为 0.85 而 Monolithic 为 0.75，换另一模拟用户次序可反。格式失败可造成提前结束，统一脚手架有助公平比较，但不证明自博弈模拟覆盖真实用户。

### [PR2: Peephole Raw Pointer Rewriting with LLMs for Translating C to Safer Rust](https://arxiv.org/html/2505.04852v1)

仅用摘要、§III-C 与 §VI Table II 的非操作性结果：28 个项目里作者报告去除 13.22% 的局部原始指针。接受条件是编译及现有用例保持，未覆盖输入与仍存的 unsafe 区域无证书；计数减少不等静态无漏洞、行为等价或整体迁移完成。未读取漏洞触发、复现步骤或攻击流程。

## 5. 缺口与下一步

本窗已无可执行待办。具名续查的 32 条线索中，25 条收录、5 条关闭、2 条隔离；[分流与证据位置](../_sources/daily-20250510/RESEARCH_20261122.md#本批具名线索的最终分流)仅说明该队列已处理。以下终态保留项不支持正面证据、Books 写入、无遗漏断言或性能/安全保证；每项列出定点重开条件。

- arXiv 历史覆盖：不重试月列表 429。须有官方当日有界公告或修订清单（含原始版本标识）才能补齐相应目录；`06303`、`07859` 等[跨日线索](../_sources/daily-20250510/RESEARCH_20261122.md#已有机制信号但不能升格的条目)只在作者/发行方的正文日期或规则加原始登记能缩到同一北京日时按对应日重开。仅有 PDF 不能补日期。
- 机构目录：§2 标为受阻的机构，须有原机构日期可校验的本日历史索引、正文或有界发布记录；逐篇 arXiv 正文不能代替原目录，不作零命中声称。腾讯混元全来源停止，只有用户明确恢复授权才重开。
- 单件材料：`04881` 须有可独立审计、且不需要接触停止来源的原始归属证明（或用户恢复相关授权）；`04843` 须有与攻防操作分离、可独立核验的防御结果与对照。两项均未纳入候选、Books 或安全结论；不得因论文题名“防御”而重跑攻防。

窗外待办（不阻塞本窗）：[InvICL 原始会议材料](https://iclr.cc/virtual/2025/poster/28271)在 4 月 ICLR，精确全球首发日不在本窗确认；[Agent 半衰期作者正文](https://www.forethought.org/research/is-there-a-half-life-for-the-success-rates-of-ai-agents)标 2025-05-06。此次只纠正重复归属，不重跑或改写其他日期。

## 6. 复核

复核者：`/root`（非本报告作者）
结论：通过

复核覆盖 59 个入选家族：复用已审的 34 项，核读 17 项优先材料和末批 8 项的证据、限制及 Books 决定，定点回读精确 v1 的关键对照。独立重算 58 个 arXiv 公告日期登记边界，另核 1 个官方正式发布。复核者检查末批 5 个排除理由和 2 个具名保留项的重开凭据、来源停止范围以及 32 条线索无剩余普通待办。Ch4 两处、Ch8 一处、Ch24 一处通过写前判断和实际写后复核；尖锐度表述按意见收窄，其余仅报告或指向已有覆盖。

最初校准覆盖 4 个具名正例与 3 个处置反例，并定点核对 OpenAI 首帖；另有两项在本窗找到 arXiv 记录，但因更早公开正文而修正归属。848 是登记计数，不是候选数；机械复算只约束 arXiv 公告时段，不证历史全目录或全球首发。复核只读对决定有影响的必要证据，不是复现。

V3 格式、本地路径与锚点、限定文件的空白检查通过。机械结果不代替语义验收。
