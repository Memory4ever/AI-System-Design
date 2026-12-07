# Daily Research — 2025-06-10

**规范：** V3
**窗口：** 2025-06-09 ～ 2025-06-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T10:37:16+08:00

## 1. 结论

本窗 50 个候选家族均已完成作者标准审阅，其中 3 项来自补查 arXiv 交叉分类。多草稿推测解码的目标序列分布、条件草稿不变性、接纳率与 token 产出率不能互换；分离推理只有在流量、阶段容量、交接开销及服务时限匹配时才有收益。补查的 PuzzleWorld 也给出一个评估边界：在作者的多模态谜题协议下，监督中间轨迹提升了步骤评分，却没有提高最终答案正确率。50 项中 5 项判断为已有覆盖、45 项仅报告，没有改动 Books。已通过独立日级复核；外部保留项不等于零遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research Newsroom 首批为 2026-11；改用[官方 RSS](https://openai.com/news/rss.xml) 校验 1,421 条带日期记录，本窗仅[协调披露政策](https://openai.com/index/scaling-coordinated-vulnerability-disclosure/)；公开元说明是向第三方通报的流程，不改变本项目关心的模型或平台安全机制 | 已检查 | 限公开 RSS 所列事件；不纳入该政策，不展开具体安全测试 |
| SRC-ANTHROPIC | [Research 默认历史第 6 页](https://www.anthropic.com/listing/research/default/6) 24 条，09-17 至 04-18；Engineering、Alignment、Interpretability 过滤页对照夹住本窗，最近的多 Agent 研究为 06-13 | 已检查 | 限官方历史列表的相关主题，未见 06-09；不核窗外攻防实施 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 2 页](https://deepmind.google/research/publications/page/2/) 中 06-20 紧接 06-01；[DeepMind Blog 第 7 页](https://deepmind.google/blog/page/7/) 六月主题条目及 [Google Research 六月 Blog](https://research.google/blog/2025/06/) 已查，没有目标日发布落入这些切片 | 受阻 | Google Research 完整论文目录未提供可复核的目标日切片；具名表征几何初稿依 §5 访问限制隔离，不据此断言无遗漏 |
| SRC-META-AI | [Meta Publications 2025](https://ai.meta.com/results/?content_types%5B0%5D=publication&years%5B0%5D=2025&research_areas%5B0%5D=robotics) 实取语言、对话、视觉、机器人、机器学习、系统、音频、强化学习八个主题；出版日期邻近有 V-JEPA 2／Shortcut-aware Video-QA（06-10）、CausalVQA／IntPhys 2（06-11），没有 06-09 卡 | 已检查 | [各筛选实际页与停止点](../_sources/daily-20250610/RESEARCH_20261122.md#机构历史切片续跑2026-11-23)仅约束 Meta 当前可见已选目录，不替代原始作者稿日期 |
| SRC-QWEN | [官方有序归档第 2 页](https://qwenlm.github.io/page/2/) 连续列 06-05 Qwen3 Embedding 与 06-26 Qwen VLo，中文博客第二页同边界 | 已检查 | 该有序博客段无 06-09 条目；作者论文另按 arXiv 检索，不声称无其他首次公开 |
| SRC-DEEPSEEK | [Research & News](https://www.deepseek.com/en/news/) 的正式模型新闻与 [API 变更记录](https://api-docs.deepseek.com/updates/) 都显示 R1-0528 / V3.1 的 05-28 / 08-21 断点；可见近期论文已查，V3 硬件反思为 05-14 | 已检查 | 官方公开新闻/日志与当前研究条目范围内无当窗命中，不推断未列举的研究 |
| SRC-MOONSHOT | [Kimi Research Blog](https://www.kimi.com/en/blog/) 日期链 04-26 Kimi-Audio → 06-17 Kimi-Dev → 06-20 Kimi-Researcher；[平台变更记录](https://platform.kimi.com/blog/posts/changelog) 05-20 → 07-11，另核[官方组织](https://github.com/MoonshotAI) 公开入口 | 已检查 | 已核博客/日志相邻记录，当窗无标题，不主张穷尽历史仓库每一次提交 |
| SRC-TENCENT-HUNYUAN | 按当前访问限制，未查询、访问或改走其他路径 | 受阻 | 恢复须明确解除访问限制并允许核验当日原始入口；不推断零命中 |
| SRC-ZAI | [官方 Research 第 2 页](https://www.zhipuai.cn/zh/research?page=2) 返回 HTTP 200；页面内序列化目录最早可见 2025-12-07，`hasMore=false`；发布说明是 Models 链接集合 | 受阻 | 当前目录已到末页，未恢复 06-09 的历史切片；仅有带日期的官方旧档才定点重开 |
| SRC-BYTEDANCE-SEED | [论文页](https://seed.bytedance.com/en/public_papers) 官方 2025 查询第 2 片（token 20）返回 20 条、日期 06-20 至 05-20；06-11 Seedance 和 06-06 BRiTE/Astra 夹住目标日。视觉／基础模型技术博客及 2025 发布目录相邻页也无 06-09 | 已检查 | BRiTE 作者稿早于目录日期；Astra 的目录日期和 arXiv 公告分开记录，见 §4 |
| SRC-BAIDU-ERNIE | [千帆官方 2025 六月模型动态](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u) 百度近邻是 06-05 应用分类、06-25 Turbo 128K、06-29 ERNIE 4.5；[ERNIE 仓库 Releases](https://github.com/PaddlePaddle/ERNIE/releases) 最早可见 06-30，无下一页 | 受阻 | 已查模型/API/仓发布切片；[技术博客](https://ernie.baidu.com/blog/zh/)旧档只返回当前站壳，目标日独立技术公告仍须带日期的官方旧档，不以 API 记录补证 |
| SRC-XIAOMI-MIMO | [官方 Paper 目录](https://mimo.xiaomi.com/) 的相邻记录为 05-12 MiMo、06-04 MiMo-VL、09-19 MiMo-Audio；[组织](https://github.com/XiaomiMiMo)中截至 06-10 可检出的 4 个公开仓均无 GitHub Release。作者侧模型提交记录中的 MiMo-VL RL/SFT 和两份 GGUF 都未命中本窗；两份 GGUF 最后一笔原上传分别在 06-08 14:22:41Z、14:24:04Z，早于本窗起点。见 [MiMo 续跑原件](../_sources/daily-20250610/RESEARCH_20261122.md#mimo-历史来源复核2026-11-23)。 | 已检查 | 限当前可恢复的公开目录、发布与具名 artifact；不以仓库创建或提交时间证明曾有公告，不声称历史删除条目无遗漏。 |
| SRC-MINIMAX | [MiniMax-M1](https://www.minimax.io/news/minimaxm1) 06-16、[Hailuo 02](https://www.minimax.io/news/minimax-hailuo-02) 06-18、[MiniMax Agent](https://www.minimax.io/news/minimax-agent) 06-19；06-05 VideoTutor 是应用。公开博客、Agent Tech Blog 跳转与当前 sitemap 不提供完整旧目录 | 受阻 | 具名近邻已核；旧 Agent 技术博客须当期档案或带日期作者技术原件，不由后来的产品名倒推 |
| SRC-ARXIV | 五组题名登记检索各 1 页；12 类官方六月目录限定 05335–06290，补查四大类后续片中的交叉分类，新增 3 个 v1 完成标准审阅；[查询、停止点及排除样本](../_sources/daily-20250610/RESEARCH_20261122.md#arxiv-分页边界与具名补检2026-11-23) | 已检查 | 日级归属仅由具名原件或日期联合约束支持，11 条跨日线索隔离；不主张对未知命名、晚登记、旧版本或全学科召回完备 |
| 补检：[Hugging Face Daily Papers](https://huggingface.co/papers/date/2025-06-09) | 06-09 推荐列表 24 条；定点回作者题摘；推荐日不提供公开日期 | 已检查 | 仅作发现，不代表首发全量 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [List-Level Distribution Coupling](https://arxiv.org/abs/2506.05632v1) | 2025-06-09 | 将共享随机性下的耦合推广到多草稿列表，区分条件草稿不变性、接纳下界与实际吞吐；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#lossless-verification-是分布契约) 已区分同分布、共享时钟下条件不变与真实成本 |
| [PartCrafter](https://arxiv.org/abs/2506.05573v1) | 2025-06-09 | 由整体 mesh 或先分割后生成改为部件 latent 联合去噪，显式比较部件身份及局部/全局信息流；2 + 1 + 2 = 5 | 标准完成 | 仅报告：3D mesh 专项对照，不能直接推广到其他表示、生成拓扑或成本 |
| [STARFlow](https://arxiv.org/abs/2506.06276v1) | 2025-06-09 | 连续 latent 联合密度在训练可直接求值，采样却仍受自回归同步点约束；深浅块移动后段串行代价；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#三角条件变换与连续时间-flow-需要区分构造方式) 已拆开连续可逆 prior、编码/解码边界与自回归代价 |
| [3DFlowAction](https://arxiv.org/abs/2506.06199v1) | 2025-06-09 | 对象中心轨迹取代本体相关动作作为跨本体学习目标，动作交给末端姿态优化；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#感知与本体接口先取得证据再交给动作消费者) 已分开预测/几何约束、本体动作接口和真机重观察 |
| [MORSE-500](https://arxiv.org/abs/2506.05523v1) | 2025-06-09 | 在视频题面控制可见性、干扰和推理深度，避免仅用一组固定题及固定抽帧揭示失败模式；2 + 1 + 2 = 5 | 标准完成 | 仅报告：已实际展示局部操纵，不证明六类难度轴可独立校准或可无限扩展 |
| [How Well Do Vision-Language Models Understand Movies?](https://arxiv.org/abs/2506.06275v1) | 2025-06-09 | 以同一影片的真陈述与可信错陈述成对验收，针对全长叙事而非单点检索；2 + 1 + 2 = 5 | 标准完成 | 仅报告：长篇叙事专项的评价协议，不推断通用长上下文能力 |
| [When to use Graphs in RAG](https://arxiv.org/abs/2506.05690v1) | 2025-06-09 | 将是否建立图索引的判断按任务与检索阶段拆开，拟核图构建/召回/生成何时优于普通 RAG；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不同图构建和生成器的协议对照，没有独立图结构因果效果 |
| [Route-and-Reason](https://arxiv.org/abs/2506.05901v1) | 2025-06-09 | 将单个问题内的子任务而不是整请求分配到可选模型，拟核路由开销与预算下准确性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者 API 计价和模型池条件，不是本地端到端成本 |
| [Projectable Models](https://arxiv.org/abs/2506.05641v1) | 2025-06-09 | 生成任务专用小 Transformer 参数而非始终运行通用大模型，拟核 specialize 与运行成本的边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限视觉任务的权重投影实验，不足以推广到通用预训练模型 |
| [AgentSwift](https://arxiv.org/abs/2506.06017v1) | 2025-06-09 | Agent 工作流与可组合模块一起搜，预测价值模型替代部分完整基准成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：代理评价只在搜索内节省部分调用，尚非生产执行保证 |
| [Token Signature](https://arxiv.org/abs/2506.06008v1) | 2025-06-09 | 以 token 概率特征筛选哪些实例付出 CoT 推理预算，拟核阈值和跨模型迁移；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小样本任务内校准及统计相关，不解释通用推理机制 |
| [Pts3D-LLM](https://arxiv.org/abs/2506.05689v1) | 2025-06-09 | 在主干与参数量控制下比较视频和点云 token 结构，拟核点采样/排序及显式 3D 特征各自作用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控点/视图采样和 token 排列实例，无通用几何编码结论 |
| [Bridging the Modality Gap](https://arxiv.org/abs/2506.05706v1) | 2025-06-09 | 音频连续表示经 LLM embedding 码本作软离散化，拟核对跨域和不同桥接方式；2 + 1 + 2 = 5 | 标准完成 | 仅报告：仅英语 ASR 的软码本对照，尚未跨任务 |
| [LLIA](https://arxiv.org/abs/2506.05806v1) | 2025-06-09 | 可变首块时长、少步生成和长程稳定机制联合处理互动视频启动延迟，拟核局部贡献与代价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：互动头像的首块/持续段边界，不能换算生产端到端时限 |
| [FocusDiff](https://arxiv.org/abs/2506.05501v1) | 2025-06-09 | 近义结构的成对 prompt 暴露细粒度图文差异，拟核配对监督和常规质量之间的取舍；2 + 1 + 2 = 5 | 标准完成 | 仅报告：成对条件改变局部语义对比，证据局限在作者数据与奖励 |
| [Do LLMs Really Forget?](https://arxiv.org/abs/2506.05735v1) | 2025-06-09 | 从单事实回问改为相关事实的间接恢复，拟核单点验证何时高估 unlearning；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部关系性失败检测，不是验证彻底删除的证明 |
| [Deployability-Centric Infrastructure-as-Code Generation](https://arxiv.org/abs/2506.05623v1) | 2025-06-09 | 区分语法、可部署、符合用户意图及安全合规，拟核用多轮反馈优化部署是否代理错位；2 + 2 + 2 = 6 | 标准完成 | 仅报告：隔离环境的防御性验收协议，不作为部署许可或漏洞演示 |
| [Entity-Event Retrieval-Augmented Generation](https://arxiv.org/abs/2506.05939v1) | 2025-06-09 | 把发生时间、事件与参与者拆开，而非将同一实体的所有观测折叠成一个节点；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定时序叙事语料的索引反例 |
| [Dynamic Mixture of Progressive Parameter-Efficient Expert Library](https://arxiv.org/abs/2506.05985v1) | 2025-06-09 | 以专家路由系数回放代替完整演示回放，拟核不依赖任务 ID 的持续适配与存储取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟持续学习的系数保存边界，没有真实机器人安全/迁移评估 |
| [When Models Know More Than They Can Explain](https://arxiv.org/abs/2506.05579v1) | 2025-06-09 | 先与模型讨论再由人独立完成任务，把模型解题分数与知识迁移效果拆开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同题人机交接协议，不推断长期学习迁移 |
| [CodeContests+](https://arxiv.org/abs/2506.05817v1) | 2025-06-09 | 用独立通过/失败的提交复核测试，直接评估同一测试生成缺陷对判分与 RL 反馈的影响；2 + 2 + 2 = 6 | 标准完成 | 仅报告：编程题测试协议与训练反馈的局部证据 |
| [When Semantics Mislead Vision](https://arxiv.org/abs/2506.05551v1) | 2025-06-09 | 对低语义文字与可读文字分开评价，拟核视觉分层纠正是否真的分离识别信号与语义先验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：场景文字的语义覆盖反例，不推广至所有视觉任务 |
| [PersonaAgent](https://arxiv.org/abs/2506.06254v1) | 2025-06-09 | 用历史已标偏好回放调整控制 persona，而非只把记忆条目当提示上下文；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线历史回放的有限个性化验证，不是动作授权 |
| [DSSP-RAG](https://arxiv.org/abs/2506.06240v1) | 2025-06-09 | 面对模型与检索事实相冲突，不只改文档选择，也把内外信息进入 attention 的共享与私有部分分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：需训练并读取内部态的有限变体，不推广为可靠裁决事实 |
| [Low-Resource Domain Adaptation for Speech LLMs](https://arxiv.org/abs/2506.05671v1) | 2025-06-09 | 目标域只给文本时对独立语音验证切片监控对齐，揭示文本 loss 和声学正确性可分离；2 + 1 + 2 = 5 | 标准完成 | 仅报告：英语语料和固定编码器/LoRA 协议限定，不普遍替换配对适配 |
| [SynthesizeMe!](https://arxiv.org/abs/2506.05598v1) | 2025-06-09 | 以留出的同用户偏好过滤 persona 假说，结果显示 token 上下文条件化与已监督 reward model 收益不等；2 + 1 + 2 = 5 | 标准完成 | 仅报告：少样本的偏好判分，不把合成 persona 当身份 |
| [Audio-Aware Large Language Models as Judges for Speaking Styles](https://arxiv.org/abs/2506.05984v1) | 2025-06-09 | 用人际一致性作边界，核对音频评审的测试范围以及评审者自评分偏差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定两类说话风格任务，不代表所有音频能力可代理评估 |
| [On the Merits of LLM-Based Corpus Enrichment](https://arxiv.org/abs/2506.06015v1) | 2025-06-09 | 改语料而非 query 可提升相关项被索引命中的机会，另用归因检查检索增益是否冲淡来源证据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已知查询和相关语料受控示例，不交换原档可靠性 |
| [Alignment via Refinement](https://arxiv.org/abs/2506.06009v1) | 2025-06-09 | 教模型复现评语—修订轨迹，比较外部反复验分与内化的迭代能力；2 + 1 + 2 = 5 | 标准完成 | 仅报告：偏好评审受限，不推普遍推理能力或总推理费用 |
| [DCP-Bench-Open](https://arxiv.org/abs/2506.06052v1) | 2025-06-09 | 将多解约束建模按实例行为验收，比较求解接口高级/低级对模型生成正确性的影响；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定求解器/测试实例对照，不证任意需求正确 |
| [SoK: Are Watermarks in LLMs Ready for Deployment?](https://arxiv.org/abs/2506.05594v1) | 2025-06-09 | 分开来源判别、生成效用和下游任务保真，避免用能判出来源推断可部署；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只采用合规防御性的效用对照，不复现去除或规避 |
| [Efficient Online RFT with Plug-and-Play LLM Judges](https://arxiv.org/abs/2506.05748v1) | 2025-06-09 | 区分轻量评审器静态基准与进入 PPO 闭环后的信号，并对比 prompt/示例/adapter；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单数学任务的受限 PPO 对照，无法认领总体计算节省 |
| [Beyond the Buzz: A Pragmatic Take on Inference Disaggregation](https://arxiv.org/abs/2506.05508v1) | 2025-06-09 | 协调流量、阶段并行形态和容量以找吞吐—交互 Pareto 前沿，给出小模型或生成密集不一定值得分池的对照；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-PD-DISAGGREGATION` [Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md) 已建立负载干扰、容量匹配、KV 交接与 SLO 条件 |
| [SPRINT](https://arxiv.org/abs/2506.05745v1) | 2025-06-09 | 将连续推理轨迹标成依赖阶段，训练模型反复规划、并行执行再合并，而不是靠更大并行候选盲算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对照只支持串行 token 路径缩短，不证明物理并行或真实工具调用净收益 |
| [Constrained Sampling for Language Models Should Be Easy](https://arxiv.org/abs/2506.05754v1) | 2025-06-09 | 区分有效输出与按原模型全局条件分布抽样，以合法空间内的 MCMC 修正偏差并给出合成任务的收敛对照；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md#stateful-exact-conditioning-是有限状态约束的条件分支) 已区分合法、全局条件分布与计算成本 |
| [BAQ](https://arxiv.org/abs/2506.05664v1) | 2025-06-09 | 将均匀位宽改为按二阶敏感度分配总 bit 预算，检验同预算下层内与层间量化损失；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只报告权重 PTQ 及格式前置成本，不能认作已部署 2-bit 速度 |
| [Corrector Sampling in Language Models](https://arxiv.org/abs/2506.06215v1) | 2025-06-09 | 允许近端未提交 token 暂缓并按后来上下文重采，比较与传统只进不退 NTP 的分支；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限修订窗口，不是任意字词回改或固定墙钟收益 |
| [Mixture-of-Adapters](https://arxiv.org/abs/2506.05928v1) | 2025-06-09 | 把同构 LoRA 专家改为异构 PEFT 入口，并分别比较软融合与稀疏激活；2 + 1 + 2 = 5 | 标准完成 | 仅报告：选择及阈值是受限 PEFT 对照，不证明通用负载均衡 |
| [ROLL](https://arxiv.org/abs/2506.06122v1) | 2025-06-09 | 把 RL rollout 的生命周期拆成 sample 级添加/中止与环境执行，部署策略和快慢阶段资源可独立映射；2 + 2 + 2 = 6 | 标准完成 | 仅报告：此处是框架架构证据，不签异构集群净收益或容错保证 |
| [A Theoretical Study of (Hyper) Self-Attention](https://arxiv.org/abs/2506.06179v1) | 2025-06-09 | 给出线性 attention 表示聚合两体相互作用的宽度与学习条件，分开经验表现与分布外长度保证；2 + 2 + 2 = 6 | 标准完成 | 仅报告：定理以离散类型和可实现性为条件，不推广普通 Transformer 或相关领域应用 |
| [Astra](https://arxiv.org/abs/2506.06205v1) | 2025-06-09 | 将全局定位的慢语言语义链与快局部避障/里程计分开，报告重复场景自定位失败；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限实机与平台、地图前置的合作证据，不作为开放物理安全许可 |
| [CLaMR](https://arxiv.org/abs/2506.06144v1) | 2025-06-09 | 按查询选择视、字幕、OCR 或元数据证据而非恒平均，以 token 级 late interaction 连接表示与检索；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只报告视频检索/长视频 QA 限定，模态合训不能直接保证全量索引收益 |
| [AQUATIC-Diff](https://arxiv.org/abs/2506.05960v1) | 2025-06-09 | 用加性向量码本保留卷积核结构并检验极低位扩散模型的质量/计算边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：给定扩散架构与 FLOPs 的局部结果，不签不同设备的壁钟/显存 |
| [POCL](https://arxiv.org/abs/2506.05695v1) | 2025-06-09 | 把训练样本顺序与 KD 温度/目标分布一起度量，比较排序与温度各自失效边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小模型蒸馏边界，不推广所有课程顺序 |
| [FEEDER](https://arxiv.org/abs/2506.06033v1) | 2025-06-09 | 将昂贵的示例选择迁到模型相关预选阶段，再按请求从小池检索，分开离线和在线费用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只支持所测模型、任务和离线空间，不免计算预选/漂移成本 |
| [DynamicMind](https://arxiv.org/abs/2506.05936v1) | 2025-06-09 | 以正常推理档作为快答/长推之间的对照，直接检验路由跨模型及不同档位的代价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：报告模型绑定路由与 token 代理，不推通用自适应服务时限 |
| [Prefix Grouper](https://arxiv.org/abs/2506.05433v1) | 2025-06-09 | 已有实现的本日技术报告给出共享 prompt 前后向同等的精确条件，说明组内共算与 RL 目标变化不同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：理论保持求导路径，报告实验不证明整条 RL 任务的墙钟或训练结果完全一致 |
| [Large Language Models are Good Relational Learners](https://arxiv.org/abs/2506.05725v1) | 2025-06-09 | 在扁平文字丢失主外键关系的情形，以时序局部子图构造结构化 prompt 并投影图表示，比较纯文本序列化和关系模型；2 + 2 + 2 = 6 | 标准完成 | 仅报告：RelBench 的关系实体预测，不把组合收益归因于图 embedding 单因素，不外推通用 RAG |
| [Zero-Shot Detection of LLM-Generated Code via Approximated Task Conditioning](https://arxiv.org/abs/2506.06069v1) | 2025-06-09 | 代码 token 的边际分布不一定能区分来源，作者比较加入任务条件后识别质量与误报边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：防御性归因评价，AUROC 不能替代实际误报约束，不单独判定个人来源 |
| [PuzzleWorld](https://arxiv.org/abs/2506.06211v1) | 2025-06-09 | 同一批多模态谜题分开考查最终答案和参考步骤进度，并比较轨迹监督与只监督答案的效果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定题型、评分器和小规模微调对照，不外推通用推理或科学发现能力 |

## 4. 证据与知识整合

### [List-Level Distribution Coupling](https://arxiv.org/abs/2506.05632v1)

§3 Proposition 1 与 Theorem 1 分别约束草稿/目标的边缘分布与列表命中下界；§4.1–4.2 另证明序列分布与逐 token target sampling 一致。在给定草稿 token 的前提下，条件 drafter 不变性与「同一随机种子下必逐字重放」不是同一个合同。§4.3 表 1 的 Qwen2.5-7B/0.5B、单 RTX 6000 Ada 48 GB 与 GSM8K/HumanEval/NaturalReasoning 中，同分布草稿的生成 token rate 与 SpecInfer/SpecTr 在所报标准误范围内相近；表 2 的优势仅对应作者构造的错配温度对照。不从该段补造 precision、输入输出长度、batch、并发或 SLO；此处仅为论文给定工作负载内的比较，不作端到端服务保证。每步候选列表与共享随机性仍有开销，不由接纳概率推一般吞吐。Ch48 已将 target law、条件随机性与推进/验证成本分开，本次不增书稿。

### [PartCrafter](https://arxiv.org/abs/2506.05573v1)

§3.2 将每个部件表示为有身份嵌入的 token 集，局部注意力维持部件形态，全局注意力协调跨部件布局，并在两级注入图像条件。表 1 在 Objaverse、ShapeNet、ABO 对照 HoloPart，也用 token 数对齐的 TripoSG 检查容量混杂；后者没有可直接比较的部件重叠指标。表 3 在最多 8 部件、每部件 512 token、5K 步的 Objaverse 消融中显示：去局部层或部件身份时生成崩溃，去全局层仍可出 mesh 却失去良好部件分解。说明这条具体联合方案要求分别管理部件身份与协调；不证明任意部件粒度、遮挡、场景数据或成本。保留专项实例，不将同一生成族另写成独立机制章节。

### [STARFlow](https://arxiv.org/abs/2506.06276v1)

§3.2–3.4：在冻结编码器产生的连续带噪 latent 上，以三角可逆变换直接计算 prior 密度；像素端还经过适配的有损解码器，不能将 latent 的精确似然写成像素似然。深主块处理高层依赖，浅块做后续细化，只有深块承担文中条件与 guidance；后段成本降低并未消除每个 flow 的串行采样。§4.2/ImageNet 表 1–2 与 App. C.2 比较近似参数规模的像素及 latent 变体、另外报告单 H100 上的批量吞吐；不同训练来源、批量和指标不能互换，§6 明示未针对推理时延优化，也未验证视频/3D。Ch24 已承担连续 latent prior、重建边界和串行采样代价的区分。

### [3DFlowAction](https://arxiv.org/abs/2506.06199v1)

§3.1–3.2 用带深度与前景指示的点运动学习可跨本体的对象轨迹；§4.1–4.3 先变换对象点云渲染预计终态，GPT-4o 只判断是否要重提案，实际末端 SE(3) 动作由本体约束优化。§5.1、5.3 和表 5：Franka/XTrainer 的四个有限操作任务，每设定随机初态 10 次；同表完整法 70%，去渲染校验 50%，并列出预训练去除对照，不能把小样本平均值读成任务外泛化或安全。§6 的遮挡与非刚体变形可能直接破坏规划；预测渲染未取得真实动作成功权。Ch26 已解释端到端策略与显式中间表示可共存，以及预测、可达动作、真实反馈的不同权限。

### [MORSE-500](https://arxiv.org/abs/2506.05523v1)

§2.1–2.3 将实体复杂度、推理深度、可见性及干扰变成生成题面的参数；§3.4 的迷宫缩小邻域可视范围，使路径任务必须消费随时间出现的局部信息，是实际用到的题面干预。不把脚本编排的 curated/生成视频都当成纯过程确定性。表 4 同时改变 Gemini 2.5 Flash 的 fps 和帧上限，2 fps/32 帧的总体评分 19.2，8 fps/128 帧为 19.0；仅表明在该协议下加帧不保证增益，不是两个因素分别独立的效应。§6 未覆盖声音与自然环境分布，论文不证明每类难度的单调响应或未来永久不饱和。

### [How Well Do Vision-Language Models Understand Movies?](https://arxiv.org/abs/2506.06275v1)

§2–4 用 53 部长片的 868 对人工真假陈述，同时判对两条才通过；字幕、影片摘要和只给标题/年份的对照检验是否只能靠影视常识或字幕。作者记录人评仍优于对照 VLM，同时高低取决于类别和取帧协议；§7 指出人工可能记住同对另一条而模型单条独立。可以否定把短针检索率当长程叙事理解的替代指标，但不能据此给模型或人与模型无条件排序。

### [When to use Graphs in RAG](https://arxiv.org/abs/2506.05690v1)

§3–4 对普通向量 RAG 和多种 GraphRAG 按事实检索、多跳、摘要、生成分开，再读索引结构、检索证据与生成质量。简单检索不要求为图额外付费；复杂任务上部分图法更好，但小说生成是相关性、覆盖和忠实度的折衷，单个最优系统不同时占优。图提取和生成配置不完全共享，不能把提升唯一归因于拓扑，也不因某任务分数授权全量改索引。

### [Route-and-Reason](https://arxiv.org/abs/2506.05901v1)

§4 的分解器控制粒度和依赖，分配器在 Qwen2.5 多档与云端模型间按子任务选择；SFT 后交替做 GRPO。§5 表 1 与两个子模块比较覆盖 P3、SCAN、MATH、CSQA，每任务设置 200 条测试；作者对本地模型不计 API 费，因此改善主要说明价格表下的调用折衷。本地模型耗时、样本与分解错误仍应另算，不用 API 账单称服务总成本。

### [Projectable Models](https://arxiv.org/abs/2506.05641v1)

§2 将任务向量生成的矩阵作用到源模型权重，形成窄模型再运行；源权重也要为投影联合调整，不是任意已有 FM 的零成本压缩。§3 比较同尺寸有/无任务条件的自回归图像生成模型，任务来自 SynthMNIST 和 ImageNet 设定；优势随模型压缩档位变化。§4 不声称将同机制迁移到 LLM，也未把一次投影的部署/存储开销纳入通用延迟保证。

### [AgentSwift](https://arxiv.org/abs/2506.06017v1)

§3–4 把组件和 workflow 联合编码，训练 7B 级价值代理，再以不确定性引导 MCTS 选择真实评估对象；这减少的是搜索阶段反复执行同类 agent 的开销。§5 在七项基准、各法最多 60 个真实评估的预算下比较搜索进展，AlfWorld 消融取消 MCTS/不确定性后减慢；迁移 M3ToolEval 仍使用 30 条带标签新样本。代理训练/样本建设不是免费，也不能让预测分数代替最终真实评测。

### [Token Signature](https://arxiv.org/abs/2506.06008v1)

§3 用输出概率轨迹预测直接回答或 CoT 值得运行，实例分类器每基准用 50 样本校准；闭源实验通过开源模型投票转移判定而非取相同 logits。§5–6 分别报告实例预测与聚合预测，聚合 89.2% 不当作逐请求命中；抽样温度、Top-K 改变适用性，按论文协议少生成 token 不等墙钟或任务外精准路由。

### [Pts3D-LLM](https://arxiv.org/abs/2506.05689v1)

§3 同时保留图像、三维位置和显式点云编码，FPS6D 以观察视点和点位置分配有限 token；内容的 3D 位置编码与输入序列顺序分开。§4 表 2–5 用同主干对照 Sonata 投影、点云/视频、采样与排序，基准模型比较报十个种子；相对随机序列，稳定对象分组在 3D captioning 较有益，较少 token 时额外视角收益饱和。依赖点云、相机和对象 proposal，不推广为所有空间 token 的固定顺序或普遍省时。

### [Bridging the Modality Gap](https://arxiv.org/abs/2506.05706v1)

§III 先按固定 LLM embedding 码本硬对齐，再允许码本更新并按相似度合成软表示，试图保留硬量化丢失的声学信息。§IV–V 表 I 在 LibriSpeech 960h 训练并对比英语 CommonVoice 17.0，软版本较硬对照更稳，但对全部码词求和不保证更好，域内收益也不一。这里的软表示仍可连续消费，不是语音编码的无损离散化或全模态结论。

### [LLIA](https://arxiv.org/abs/2506.05806v1)

§3.2 与 §4 表 2 把互动启动的首块和稳定播放段分开：首段使用更短的新片段（4 帧），持续段用较长片段（12 帧）换连贯性，并保留前 4 帧上下文；少步一致性训练、量化与推理并行也改变成本。论文速度是所给图像分辨率与 GPU 下的生成侧口径，不是收音、网络、编码和端到端交互 SLO；多项同时变化，不把峰值 FPS 归给一项机制。

### [FocusDiff](https://arxiv.org/abs/2506.05501v1)

§2–3 将近似 prompt 的局部语义差作为成对比较，共享奖励参照，避免只对单张图总体打分。§4 表 3 比较单 prompt 分组、去真值图和 vanilla GRPO，作者的 Janus 模型对这些条件有差异；正文仍列 counting、文本生成覆盖不足。同一语料、奖励 VLM 和基准设计形成测试边界，不证明通常的配对 RL 都提升图像质量。

### [Do LLMs Really Forget?](https://arxiv.org/abs/2506.05735v1)

§3–6 从单事实问答改为以局部相关知识衡量是否仍可推知原事实；YAGO3-10 每目标模型抽 200 个事实，作者用人工评价校核 LLM 评审并比较消融。结论只在保留事实和评估者范围内发现单点问答可能高估效果；未观察到恢复不证明模型内部没有该信息，也不授版权、隐私或合规删除保证。不复现任何攻击流程。

### [Deployability-Centric Infrastructure-as-Code Generation](https://arxiv.org/abs/2506.05623v1)

§III 与 §VI 比较独立的语法、CloudFormation 测试部署、意图及规则合规口径；更多反馈轮可改善测试环境部署通过率，但报告表 V 的整模板规则符合率仍远低于逐规则平均。测试环境的部署通过不能代替意图、整模板防御性验收或生产变更审批。这里仅保留代理指标错位，不转述漏洞、利用或可操作攻防细节。

### [Entity-Event Retrieval-Augmented Generation](https://arxiv.org/abs/2506.05939v1)

§4 保留实体每次提及的实例，并把其映射至发生的事件，避免合并节点后覆盖人物状态变化。§5 对照 LightRAG、GraphRAG 及普通 RAG，ChronoQA 用九部叙事文献、三种 LLM judges；表 4–5 显示额外抽取、建边和线上扩展付费。有效性限明确存在时间和事件因果的叙事，不把 judge 分数或名称边推为真实因果识别。

### [Dynamic Mixture of Progressive Parameter-Efficient Expert Library](https://arxiv.org/abs/2506.05985v1)

§4 保存轻路由器的上下文向量和混合专家系数，用于后来训练时回放，而不是保存全套机器人演示并重新跑整个策略；任务到达阶段仍需管理示例和专家版本。§5 在 LIBERO 四个顺序学习套件，每套十个桌面任务，和全模型 replay、LoRA 等对照，报告成功率、遗忘与转移。节省的是路由训练缓冲与局部算力，不能从模拟得出真机安全、任意新任务适配或专家库停止增长。

### [When Models Know More Than They Can Explain](https://arxiv.org/abs/2506.05579v1)

§4–6 在 118 人实验中先讨论，再关闭模型界面和历史，让人独立交付同题代码/数学答案，同时按人、模型和题目能力分层。模型独立通过率、用户偏好与人最终得分不是一项指标；有些层际/领域的关系不一致。它验证一次协作交接而非同人长期学习迁移；未见新任务保留期，不能把可表达性判成既有的内部能力上限。

### [CodeContests+](https://arxiv.org/abs/2506.05817v1)

§4.3–4.5 把题目测试集当作判别器，用 172 万有参赛通过/失败标签的提交分开核 TPR/TNR，区分误杀正确程序与漏过错误程序；同一测试改动还影响代码 RL 的奖励边界。覆盖受具备足够正负提交的题目、测试数、参照答案和 checker 正确性限制；结果不能取代新题裁判、通用安全沙箱或真实工程验收。

### [When Semantics Mislead Vision](https://arxiv.org/abs/2506.05551v1)

§3–5 把难读字符与有语义字符串分开，检验注意层能否让视觉证据压住语言先验。随机改用某些中间层的消融会使本来正确的有语义文本退化；在同一 1,730 条 TextHalu-Bench 上，不同模型收益也明显不一。这限定了改写条件，不证明注意力图就是可靠解释，也不从免训练得出无额外推理代价。

### [PersonaAgent](https://arxiv.org/abs/2506.06254v1)

v1 §2.2 用带目标回复的历史交互模拟近期任务，以文本反馈更新 persona 控制内容，但工具集合固定。§3 表 2–3 与 ICL、RAG、MemBank 及去更新、去 persona 分开比较，四个 LaMP 决策任务上移除组件有损失；收益的成立条件是能观察标注反馈，旧偏好变化、真实业务权限与文本更新开销不能由该对照代签。§5 进一步承认历史数据依赖；不改 Agent 书稿的记忆/动作边界。

### [DSSP-RAG](https://arxiv.org/abs/2506.06240v1)

v1 §3 的内部不确定性用于决定是否检索，差分关注用于过滤候选，混合注意力最终约束模型与外部材料的融合。表 1–3 在 Llama/Qwen 和多跳 QA 对照静态/动态 RAG 并消融融合模块，单跳 NQ 收益较小，文档增至 20 时作者报告略退。该法依赖内部态与训练数据，并不判断外部证据真实，也不用无标签的触发器宣传整个系统免训练。

### [Low-Resource Domain Adaptation for Speech LLMs](https://arxiv.org/abs/2506.05671v1)

v1 §III-B / §V-C–D 将目标域文本训练与源语音验证切片分开，文本目标进步时语音性能可在后程反转。表 II 在 SlideSpeech 的全配对对照中纯文本 WER 16.22%，语音微调 12.99%，但文本方案在源测试片段退化较小。说明纯文本节省目标域配对不等于零语音对齐证据，把这个局部负例保留在报告。

### [SynthesizeMe!](https://arxiv.org/abs/2506.05598v1)

v1 §3 用少量同用户成对偏好给推断的 persona 作留出验证，再用于筛选上下文；不是从模型的解释内容直接认出用户身份。§5 表 3 在 ChatbotArena / PRISM 显示对普通 LLM judge 的局部增益，但叠到强分布内 reward model 的改善落在区间内，§6 跨家族中闭源结果有单次运行。说明反馈验证不能被 persona 单独替代，且不保证长期个人偏好一致。

### [Audio-Aware Large Language Models as Judges for Speaking Styles](https://arxiv.org/abs/2506.05984v1)

v1 §4 用人际一致性做参照，比对两种音频 judge 和同四个语音生成模型。表中指令风格的 Pearson 人—人 0.596、人—Gemini 0.640，但轮流角色扮演的人际相关仅 0.253，均不是自动审批阈值。§4.2 也指出模型评自身可能偏向，限制节明确只测轮流说话及逐样本评分，没验证全双工、配对判断或其他音频属性。

### [On the Merits of LLM-Based Corpus Enrichment](https://arxiv.org/abs/2506.06015v1)

v1 §3–5 用同查询及已知相关材料构造合成文档，再在 DL21/DL22 对照原语料的稀疏、密集检索结果和 RAG；§4.2 另测文本是否被原语料蕴涵。命中和答对可受合成文档对已知查询的先验偏置，NLI 也只能代理归因。适合把合成条目看成有 provenance 的索引辅助，而不是将其升级为源事实或一般线上检索收益。

### [Alignment via Refinement](https://arxiv.org/abs/2506.06009v1)

v1 §4 先从评语—修订树取轨迹做 SFT/DPO，再把多轮反馈组织成长推理样本。§5 用 AlpacaEval 2、Arena-Hard 与迭代次数消融核对，迭代停止仍与 Bradley–Terry verifier 耦合，强 verifier 同时影响合成数据，长度校正不排除评审偏差。局部对照支持能学习修订轨迹，不足以实现无误自校验或证明固定预算更快。

### [DCP-Bench-Open](https://arxiv.org/abs/2506.06052v1)

v1 §5.2 目标实例可能有多个最优解，按实例解行为而不是变量命名或文本匹配判断；§6 图 4–5 比较自然描述下的 MiniZinc、CPMpy、OR-Tools CP-SAT 与不同级文档提示。高层 Python 接口在该组合出现较高正确率，但作者也指出预训练代码分布混杂，更多文档相对指南不都提升。只能用于该接口比较，不用单次解的通过证明全模型约束等价。

### [SoK: Are Watermarks in LLMs Ready for Deployment?](https://arxiv.org/abs/2506.05594v1)

v1 §IV-E 表 II–III 仅采用不涉及攻击操作的对照：水印前后对照生成困惑度和 MMLU，若干方案平均影响轻微，另有方案退化更大；文本效用、可判别性与真实部署目标应同时测量。该实验不代表生产质量、归属或合规保证，不在此转述任何移除、绕过与攻击复现。

### [Efficient Online RFT with Plug-and-Play LLM Judges](https://arxiv.org/abs/2506.05748v1)

精确 [v1 PDF](https://arxiv.org/pdf/2506.05748v1) 表 4–7 将同一 Qwen 级 judge 的结构化提示、few-shot、LoRA 与上线 PPO 分开；静态 RewardBench 的切片优势与训练后 GSM8K 准确率是不同证据。论文的 70B DPO 外部基线改动演员、训练方法和资源，不能由该比较认领总训练节省。LoRA judge 需要前置适配，actor 无额外离线步骤不等于整条反馈链无需离线训练；生成的理由相似也不证明真实裁决过程。

### [Beyond the Buzz: A Pragmatic Take on Inference Disaggregation](https://arxiv.org/abs/2506.05508v1)

v1 §3–5 同时比较 co-located（含 context 分块并入 decode）的基线、各阶段可选的模型切分、pool 比例和链路约束，不能只拿固定布局的较慢基线证明拆分。作者用自有 GPU 性能模拟器评 FP4 Blackwell 条件；DeepSeek-R1 的 ISL 16K、OSL 2K 对照显示较紧单 token 时限会迫使更低 batch/改变 attention 并行，较小模型或 decode-heavy 工作负载的拆分收益有限。缺少实机 SLO 复现，模拟输出和单次 KV 传输带宽模型不能替代突发、排队和尾延迟实测；Ch55 已承载这条取舍。

### [SPRINT](https://arxiv.org/abs/2506.05745v1)

v1 §3 由 6,000 条 MATH 轨迹取约 1,700 条可并行轨迹作 SFT，planner 每轮挑独立执行分支，在同步点消费结果。§4 与同 1,700 个样本的串行监督微调（Reasoning Fine-Tuned，不是强化微调）、原 DeepSeek-R1-Distill-Qwen-7B 比，MATH500 长题的串行 token 路径可缩短。§5 明说 wall-clock 依赖高带宽、KV 重用和算力调度，没有把最慢分支路径当实测时延、也未验证外部工具并发。

### [Constrained Sampling for Language Models Should Be Easy](https://arxiv.org/abs/2506.05754v1)

v1 §2–3 把一步合法筛选和完整合法事件的条件概率分开，理论上用接受/拒绝修正，使可遍历合法空间中的目标条件分布成为平稳分布；有限样本不是已经精确到达，提议可达性和运行次数仍要检验。§4.1 采用同一 Llama-3.1-8B 与 GCD、ASAp 的合成语法任务，图 2 的 KL 在有限观测支持集上用原模型估算条件概率，是收敛代理而非相对于未知完整条件分布的精确距离；步数增加时整体趋势改善，并非每次无波动。这里只保留一般概率及合成合规样例的证据，不采用程序 fuzzing 或攻击复现内容；Ch20 已拥有条件分布语义与可行性开销。

### [BAQ](https://arxiv.org/abs/2506.05664v1)

v1 §3–4 以校准激活构造代理 Hessian，先求连续位宽的局部损失最优解，再舍入并消化每层预算；连续最优并不证明混合整数格式全局最优。§5 在单 A100 80GB、128 段 C4 × 2048 token 的 OPT 125M–30B 和 GPTQ 同位宽对照中只核 PPL/ARC 等质量；没有把同平均位宽变成任意内核或端到端性能。

### [Corrector Sampling in Language Models](https://arxiv.org/abs/2506.06215v1)

v1 §2–3 为现有 AR 模型训练在局部窗口可消费右侧 token 的条件分布，仍保留零窗口即普通 NTP。§5 表 1 对比经继续训练的 8B AR-F、初始 AR-C 及同模型不用重采，窗口 2 有有限增益；附录 B.1 扩为 3 更贵但未带来实用收益。理论/经验 TV 各有估计条件，额外训练、buffer 和提交时刻的变化都不能免计。

### [Mixture-of-Adapters](https://arxiv.org/abs/2506.05928v1)

v1 §3 同层异构选择 LoRA、并联 adapter 与提示位点；§5 表 3 对照单 LoRA、朴素组合及 softmax router，表 4 对照稀疏阈值，显示同构假设并非唯一有效分支。§6 的训练参数与激活 sparsity 不能直接预测跨卡通信或线上 tail latency；没有证明结构改变是一般消除 expert collapse 的必要条件。

### [ROLL](https://arxiv.org/abs/2506.06122v1)

v1 §4 区分按样本的 rollout 生命周期、并行 worker、生成/actor/环境和 reward 的设备映射。§5 分开 RLVR 与 Agentic 例子；模块允许负载变化时增减正在生成的样本而非强制整批结束，但这些应用结果不足以把吞吐或故障恢复收益唯一归因于 scheduler。可复用的是运行边界和代价，不以库集合或特性标签当作新的训练算法。

### [A Theoretical Study of (Hyper) Self-Attention](https://arxiv.org/abs/2506.06179v1)

v1 §3 定理 3.1 对有限集合上的理想聚合两体作用给出单层线性 attention 表示宽度条件；§4 的零误差和长度外推要求数据多样、可实现性/初始化等假设，不是典型深层 softmax 模型的性质。§7.1 是符合理想假设的模型与模拟检验；不展开论文的其他领域应用。

### [Astra](https://arxiv.org/abs/2506.06205v1)

v1 §3 用离线拓扑语义地图给目标和低频全局定位，局部网络用相机/惯性等做高频相对状态与控制规划。§4 计划对照共享 encoder，仓库重复货架使初始自定位失效，是全局证据问题而非局部 planner 单独可修；§5 可解释地图压缩损失，但不因此确认开放环境泛化、无碰撞或部署 SLO。

公开时间指该 v1 的 arXiv 公告。[Seed 作者目录](https://seed.bytedance.com/en/public_papers/astra-toward-general-purpose-mobile-robots-via-hierarchical-multimodal-learning)标 06-06 但只链同一个 arXiv，没有独立正文或带日发布声明；[论文具名项目的主分支](https://github.com/astra-mobility/astra-mobility.github.io/commits/main/)四笔提交同在北京 06-09，不当作部署时间。现有证据不支持改归 06-06，也不声称 06-09 是全球首发。

### [CLaMR](https://arxiv.org/abs/2506.06144v1)

v1 §3 先联合编码各模态保上下文，再按查询与各模态 token 匹配；§4 用模态可归属的合成 query 建训练集。§6 表 1–2 在 MultiVENT 原公共评估和 MSR-VTT 比较单模态/平均融合与去上下文相关消融；受标签构造、编码器、索引存储干扰，不把检索提升当所有任务因果收益。

### [AQUATIC-Diff](https://arxiv.org/abs/2506.05960v1)

v1 §3 用卷积权重分组与码本和进行逐层校准、再蒸馏，不能把从 LLM 继承的量化方案当零成本通用。§4 在 ImageNet 256 上 LDM-4 的 20 去噪步对照中以 FID/sFID/IS 与码本运算代价区分各位宽，不将配合 W2A8 的算术下降替代硬件执行；§5 限定模型和工作负载。

### [POCL](https://arxiv.org/abs/2506.05695v1)

v1 §3 按模型难度逐段引入数据并调整蒸馏温度，§4–5 的 GPT-2/OPT、Dolly 对照包含升降序和去温度/比率消融；有序而非随机可有益，但两种方向都可能改善，不能由标题推断总是先易后难。复杂 rollout、跨模型和额外训练预算未获通用证明。

### [FEEDER](https://arxiv.org/abs/2506.06033v1)

v1 §2/4 用 sufficiency 与 necessity 近似整库示例的必要子集；§5 让同一请求级选择器作用于原库与预选池，比较 300M 量级至 8B 的 ICL/微调条件。小池可保持局部质量，但预选需要教师多次评价和经域变换后重建；样本缩减比例不是墙钟或端到端总费用。

### [DynamicMind](https://arxiv.org/abs/2506.05936v1)

v1 §3–4 在 Llama/Qwen 使用不同提示档及轻量路由，固定档与去正常档的表 3/5 显示准确率和 token 数取舍随模型而变。表 4 跨模型路由迁移时常降低准确率，明确反对把题难度当统一阈值；提示解释长度、额外路由成本和尾时延不能由平均 token 计数取代。

### [Prefix Grouper](https://arxiv.org/abs/2506.05433v1)

[作者发布记录](https://github.com/CASIA-IVA-Lab/PrefixGrouper) 区分 06-03 代码上线、06-07 rc2 和 06-09 首次宣布该精确技术报告。v1 §2.1–2.2/App. A 在相同条件前缀与注意力计算下共享前缀、让各 suffix 对前缀的梯度汇入同一计算图；理论上的相同梯度不是 KV cache 推理式截断求导、也不承诺有限精度位级重放。§5 图 2–3 的组宽 2/4/8/16 与长度 4,096/8,192/16,384 只支撑报告的 FLOPs 和 GPU 显存边界；不能从分项推采样、设备通信、优化器更新或整任务墙钟。06-03 实现事件不重列评分。

### [Large Language Models are Good Relational Learners](https://arxiv.org/abs/2506.05725v1)

[v1 §3](https://arxiv.org/html/2506.05725v1#S3) 按预测时点筛局部关系，异构图编码器保留关系，去规范化的嵌套结构组织投影后的节点表示，图 soft prompt 与任务文本嵌入一起送入冻结的 LLM。§4 表 1–2 比较 Llama 3.2-1B 的 Rel-LLM、传统关系深度学习和 ICL／ICL+MLP：作者的 RELBENCH 实体分类平均 AUROC（百分制）为 77.82，RDL 为 75.83、ICL+MLP 为 76.83，且另用 MAE 评估实体回归。§4.4 还区分无微调和已微调，故只采用「在该实体预测任务下，结构化关系输入与任务适配可替代扁平文本序列化」；采样、图预训练、prompt 表示与任务适配同时变化，未独立量化图表示收益、延迟和生产负担。

### [Zero-Shot Detection of LLM-Generated Code via Approximated Task Conditioning](https://arxiv.org/abs/2506.06069v1)

[v1 §4](https://arxiv.org/html/2506.06069v1#S4) 在 MBPP、APPS 的可知任务代码中比较边际 token 评分与任务条件评分（表 1–2），表 4 将用原任务与估计任务的结果区分，说明任务条件本身是评价变量；跨语种补检用 CodeContest 的 C++／Java 子集。表 6 另查固定误报率时的召回：AUROC 排名不能直接转换为真实审查阈值，估计任务也有额外推理成本，不能由评分差推部署净收益。限作者的生成器与检测器、任务分布；不将此作为个人代码来源的证据、取证保证或规避流程。

### [PuzzleWorld](https://arxiv.org/abs/2506.06211v1)

[v1 §4–5](https://arxiv.org/html/2506.06211v1#S5) 的 667 道谜题配有参考步骤和可选中间图；步骤分取模型能正确做到的最后参考步骤，终答另评分。§5 表 2 中多个模型终答率接近 1%–2%，步骤分仍有区分；§5 的 80/20 拆分对同一个 InternVL3-8B 微调，轨迹监督把步骤分 4.78% 提到 11.00%，终答仍 0.76%，只用终答监督则两项降低。GPT-4o 自动评分只做了有限人工抽核，参考解覆盖不同解法的能力和熟题污染范围仍有限；保留的是步骤与终答指标不可互换，不是一般推理能力增益。

## 5. 缺口与下一步

本窗没有尚可执行的待办。以下为本窗终态保留项：仅按所列条件定点重开；缺失部分不支持正面证据、Books 或无遗漏断言。

- 日期保留项：原始记录中 [11 条具名 v1](../_sources/daily-20250610/RESEARCH_20261122.md#日期和跨日去重) 的可能公告区间跨日，已核已有作者入口，仍缺能定到日的对应公告或带公开日期的同核心原稿；仅收到该原件时逐项重开。Astra §4 的早发线索只在取得同核心早期公开原件时重开日期。未证日期不转成正面首发结论、Books 或完整覆盖。
- 访问限制：腾讯混元不尝试替代入口；Google 表征几何精确初稿按[具名原件与重开条件](../_sources/daily-20250610/RESEARCH_20261122.md#机构入口断点)隔离。没有新增权限，不开这两个停点。
- 历史档案缺口：Google Research 论文日级切片、[智谱已到末页的研究目录](https://www.zhipuai.cn/zh/research?page=2)、[百度 ERNIE 旧研究博客](https://ernie.baidu.com/blog/zh/)、[MiniMax 旧 Agent 技术博客](https://agent.minimax.io/docs/techblog) 均缺覆盖 06-09 的可读官方历史快照。已查到的可用原件、公布近邻和各入口限制见 §2；只在取得对应官方档案或具名带日期的原始技术报告时定点处理。不用当前首页、后来的目录日期或窗外报告证明当日没有发布。
- 窗外接续：[DeepVideo-R1 v1](https://arxiv.org/abs/2506.07464v1) 的 arXiv 公告限定为北京 06-10，不是本窗；Apple WWDC 的模型/框架公开演讲按[官方北京时间日程](https://www.apple.com.cn/newsroom/2025/05/apples-worldwide-developers-conference-kicks-off-june-9/)同为 06-10。已把两个原始线索转交对应日期。dots.llm1 同核心的 06-06 作者首发及 06-09 arXiv 归档需保留同家族关系，不把后者重列首发。

## 6. 复核

复核者：`june10_day_final`（独立日级复核）；父 agent（分批准入与证据复核）。

结论：通过

沿用未变化的 47 项分批证据与日期复核（包括五项首批、17 项补检、PersonaAgent 等 10 项、后来分类补检、`06095` v1 撤回及 Prefix Grouper 作者公告）。本次直接回读新增 `05725/06069/06211` 的 v1 正文、DOI 登记角色和限定日期；50 项各有对应证据段，均为标准审阅，45 项仅报告、5 项已有覆盖，无 Books 写入。分层抽核 `05896/05673/05393/05853` 的排除理由，机构日期样本包括 Astra、BRiTE、VideoTutor；另核 Anthropic 历史分页、DeepMind/Meta、Seed、Z.ai 末页、Baidu 与 MiniMax 的实际目录边界，以及 arXiv CL/LG/CV/AI 的窗口专项分页。不把抽检称为全库查完。

复核反馈已修正旧停点措辞、排除样本 `05896` 的表号、代码来源估计的额外推理代价，以及 Astra 目录日期和公开时间的区别。实际保存稿的 V3 结构、项目内链接和空白检查通过。
