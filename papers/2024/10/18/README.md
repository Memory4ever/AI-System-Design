# Daily Research — 2024-10-18

**规范：** V3
**窗口：** 2024-10-17 ～ 2024-10-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T00:18:51+08:00

## 1. 结论

- 作业看到慢 collective 时先确认谁在传输、谁在等。FALCON 由训练中的周期记录发现候选组，再在受测拓扑短暂停机验证链路。去中心化训练两项分别改变局部优化与跨站计算分段，适用带宽条件仍需单独读。
- 降低服务精度要区分完整结构剪枝、路由活跃权重和真正执行的 tile。DISP-LLM 保留残差接口，MoE-Pruner 把路由条件放入剪枝，COMET 则将同阶段的混合激活独立装载。质量和耗时没有共享单一代理。
- 可控输入的匹配决定长上下文与裁判能否被评价。HoloBench 分信息密度和外延长度，JudgeBench 保真假配对，FLEX 修订再核执行结果相等时的同义口径。

本窗 69 个候选家族事件。57 个精确 v1 家族中有 4 个只采独立技术证据或同族改版差额，另有 12 个旧 arXiv ID 的实质修订。证据 35 项深入、34 项标准。Books 1 项整合、18 项已有覆盖、50 项仅报告。五个延后公告的家族内含六个精确 v1 工件，证据和负样本见侧记。[来源边界](../_sources/daily-20241018/SOURCE_EVIDENCE.md)、[精确日期和筛选](../_sources/daily-20241018/PAPER_NOTES.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[News RSS](https://openai.com/news/rss.xml)、API 和 SDK 文件。具名核 [o1 webinar](https://openai.com/business/solving-complex-problems-with-openai-o1-models/) 和 Windows early version。 | 受阻 | webinar 是录制日期与既有模型案例，SDK 1.52.0 属下一窗。缺同期旧研究完整切片。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[API](https://platform.claude.com/docs/en/release-notes/overview)、10-08 News 近档、PyPI。 | 受阻 | 0.36.1 在前、0.36.2 在后。可见更新与初版论文不是历史研究日表。 |
| SRC-GOOGLE-AI | [DeepMind p4](https://deepmind.google/research/publications/page/4/)、[Blog p9](https://deepmind.google/blog/page/9/)、[Research 2024](https://research.google/pubs/?category=2024)、Gemini 和 Vertex 近段。 | 受阻 | NotebookLM 作者 `datePublished` UTC 10-17 16:00 属 BJT 下一窗。Vertex 405B 近端日期在 10-18。缺完整原研究日目录。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、Blog p9–10、Llama 模型仓具体时间切片与包版本。 | 受阻 | HTML 主干切片无变更，FAIR 下一日材料角色另计，旧研究日档不可见。 |
| SRC-QWEN | [博客 p6](https://qwenlm.github.io/page/6/)、[旧 Qwen2.5 主干](https://github.com/QwenLM/Qwen2.5/commits/main/)与更名后的原 Qwen2-VL、两种 72B checkpoint。 | 已检查 | HTML 主干窗口空，已查两个模型的当期权重没有同语义新工件。整源后续版本不倒填。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[API 历史](https://api-docs.deepseek.com/updates/)、V2 主干与 V2.5 Hub 历史。 | 已检查 | 可见本窗主干 0 条，V2.5 该版本历史未见新角色。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[日志](https://platform.kimi.com/blog/posts/changelog)、2024 项目组织历史。 | 已检查 | 只采实际可见平台窗段，已知联网搜索及 cache 放量在两端。 |
| SRC-TENCENT-HUNYUAN | 用户停止整源与已识别同身份，未请求。 | 受阻 | 仅在用户解除时按身份定点重开。 |
| SRC-ZAI | 研究 p1–2／新闻 p3／发布说明及 GLM-4、CogVideo、CogView4 的 HTML 主干日期切片。 | 受阻 | GLM #563 已为前一窗，另两仓切片空。旧 Research 日档未恢复。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)、2024 两种列表过滤均至 60。 | 受阻 | 当期接口实体少于 `total`，已读实体不能代表日表。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、release 与实际默认 `release/v1.5` 日期片。 | 受阻 | 默认及 main 日期切片均无命中，缺历史技术页面。 |
| SRC-XIAOMI-MIMO | 官网、官方仓及 [首发原件](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 现注册项目为 2025 年。 |
| SRC-MINIMAX | [中文](https://www.minimaxi.com/blog)、[英文](https://www.minimax.io/blog)、Agent 技术博客/组织及 News 实页 8–10。 | 受阻 | 同期目录仍不可见。中英文现有后版不能证明当期新 API。 |
| SRC-ARXIV | [常规公告规则](https://info.arxiv.org/help/availability.html)、原目录恢复、[本窗注册](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-10-16T16%3A00%3A00Z+TO+2024-10-17T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&sort=name)、OAI 和版本字段。 | 受阻 | 949 条注册、p2 空，380 条指定分类具该日公告联合界；OAI 483、版本筛选 269 项指定类。原 New/Cross/Replacement 未恢复，不以注册替代。 |
| SRC-OPENREVIEW | 仅定点核 NeurIPS 早身份 [KG-ICL](https://openreview.net/forum?id=VQyb9LKmUH) 与 [TransAgent](https://openreview.net/forum?id=tnQbciDjVf)，出现验证即停止。 | 受阻 | 不切换入口。DPE 已见 7 月同核正文的原件摘要及会程，早版正文检索返回 403，新增证据待可读原件才比较。 |
| 补检：[DataCite](https://api.datacite.org/dois) | 严格筛登记身份与精确版本事件，后补正本从原论文和发布作者核验。 | 已检查 | 时间字段是注册或版本关联，不当官方公告精确时分／全量。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [CtrlSynth：同源图文合成里的可控信息密度](https://arxiv.org/html/2410.11963v1) | 2024-10-17 | 同源图文合成里的可控信息密度。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DDIL：补学生自访问状态的扩散蒸馏](https://arxiv.org/html/2410.11971v1) | 2024-10-17 | 补学生自访问状态的扩散蒸馏。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，现有训练和自生成历史的分工 |
| [Token 层面的稀有度差异与损失聚合](https://arxiv.org/html/2410.11985v1) | 2024-10-17 | Token 层面的稀有度差异与损失聚合。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)，现有输入人口与平均损失解释 |
| [DISP-LLM：结构裁剪时保住残差坐标](https://arxiv.org/html/2410.11988v1) | 2024-10-17 | 结构裁剪时保住残差坐标。3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [HoloBench：分报上下文长度、信息密度和查询结构](https://arxiv.org/html/2410.11996v1) | 2024-10-17 | 分报上下文长度、信息密度和查询结构。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，对照人口与输入边界的可识别性 |
| [去中心化训练：从链路异构到局部 Adam](https://arxiv.org/html/2410.11998v1) | 2024-10-17 | 从链路异构到局部 Adam。3 + 3 + 2 = 8 | 深入完成 | 已有覆盖 `TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md)，训练成员、通信拓扑与优化分别验收 |
| [Toolken+：工具提议后仍可退回词元](https://arxiv.org/html/2410.12004v1) | 2024-10-17 | 工具提议后仍可退回词元。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md)，提议与授权执行分开 |
| [偏差相似度：区分均值、行为和输出分布](https://arxiv.org/html/2410.12010v1) | 2024-10-17 | 区分均值、行为和输出分布。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Pixology：像素输入的视觉代理与语言代理不同](https://arxiv.org/html/2410.12011v1) | 2024-10-17 | 像素输入的视觉代理与语言代理不同。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MoE-Pruner：按专家的实际输入和权重系数剪枝](https://arxiv.org/html/2410.12013v1) | 2024-10-17 | 按专家的实际输入和权重系数剪枝。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md)，路由、激活率和实际专家容量不同 |
| [MLPerf Power：同一质量和系统边界量能耗](https://arxiv.org/html/2410.12032v1) | 2024-10-17 | 同一质量和系统边界量能耗。2 + 3 + 3 = 8 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，硬件、工作负载与受控性能结果同报 |
| [CR-WSC：语义反转后的同规则一致性](https://arxiv.org/html/2410.12040v1) | 2024-10-17 | 语义反转后的同规则一致性。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [公开缺陷报告怎样进入模型文档核验](https://arxiv.org/html/2410.12104v1) | 2024-10-17 | 公开缺陷报告怎样进入模型文档核验。2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [LLMFP：把自然语言计划的求解与实际约束分开](https://arxiv.org/html/2410.12112v1) | 2024-10-17 | 把自然语言计划的求解与实际约束分开。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md)，执行计划前规范和验证分离 |
| [预训练损失和 PTQ 后损失之间的有限拟合](https://arxiv.org/html/2410.12119v1) | 2024-10-17 | 预训练损失和 PTQ 后损失之间的有限拟合。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，量化质量与实际数值形状分账 |
| [表格专项模型：训练对的验证费用是否降低总成本](https://arxiv.org/html/2410.12164v1) | 2024-10-17 | 训练对的验证费用是否降低总成本。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [COMET：按阶段给 W4、激活与 KV 不同执行身份](https://arxiv.org/html/2410.12168v1) | 2024-10-17 | 按阶段给 W4、激活与 KV 不同执行身份。3 + 3 + 2 = 8 | 深入完成 | 已有覆盖 `INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，位宽、布局和实际 kernel 的协同 |
| [TempBalance：单层失衡与小数据微调](https://arxiv.org/html/2410.12178v1) | 2024-10-17 | 单层失衡与小数据微调。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DAQ：位宽相同时先查量化网格密度](https://arxiv.org/html/2410.12187v1) | 2024-10-17 | 位宽相同时先查量化网格密度。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，网格范围、中心、离群和校准分开 |
| [奖励塑形：非 Markov 内部历史先补状态口径](https://arxiv.org/html/2410.12197v1) | 2024-10-17 | 非 Markov 内部历史先补状态口径。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [DVR：自然语言复核拆成可计数的约束](https://arxiv.org/html/2410.12207v1) | 2024-10-17 | 自然语言复核拆成可计数的约束。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [OmnixR：同时可见各模态的诊断对照](https://arxiv.org/html/2410.12219v1) | 2024-10-17 | 同时可见各模态的诊断对照。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [代码 replay：识别采样出现与测试可通过性](https://arxiv.org/html/2410.12236v1) | 2024-10-17 | 识别采样出现与测试可通过性。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [离策略扩散规划：目标动力学条件独立于旧轨迹](https://arxiv.org/html/2410.12238v1) | 2024-10-17 | 目标动力学条件独立于旧轨迹。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [低资源多语言训练：重复量和语料比例分开](https://arxiv.org/html/2410.12325v1) | 2024-10-17 | 重复量和语料比例分开。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md)，语料混比、重复次数与预算分别验收 |
| [多模态分数里的语言捷径与真正视觉需求](https://arxiv.org/html/2410.12329v1) | 2024-10-17 | 多模态分数里的语言捷径与真正视觉需求。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，可见输入、语言先验和准确率分开 |
| [MC-Bench：跨图中哪一个实例承担定位](https://arxiv.org/html/2410.12332v1) | 2024-10-17 | 跨图中哪一个实例承担定位。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [自生成数据再训练：用跨代语言多样性检验退化](https://arxiv.org/html/2410.12341v1) | 2024-10-17 | 用跨代语言多样性检验退化。2 + 2 + 3 = 7 | 深入完成 | 仅报告 |
| [Proactive Agent：主动提示和打扰用户分别判定](https://arxiv.org/html/2410.12361v1) | 2024-10-17 | 主动提示和打扰用户分别判定。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [RAG 归因：曝光与作者选取偏向要分账](https://arxiv.org/html/2410.12380v1) | 2024-10-17 | 曝光与作者选取偏向要分账。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [HumanEval-V：图解信息与代码单测的分离](https://arxiv.org/html/2410.12381v1) | 2024-10-17 | 图解信息与代码单测的分离。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ProSA：prompt 变体要按样本而非平均分审](https://arxiv.org/html/2410.12405v1) | 2024-10-17 | prompt 变体要按样本而非平均分审。重要修订，不重复评分 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，同输入与外层变体的方差分别计 |
| [模型从众：多数证词与内容可信度的对照](https://arxiv.org/html/2410.12428v1) | 2024-10-17 | 多数证词与内容可信度的对照。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [沿加噪路径对齐反向 KL 的采样目标](https://arxiv.org/html/2410.12456v1) | 2024-10-17 | 沿加噪路径对齐反向 KL 的采样目标。3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [INCLINE：推理时语言 latent 映射须配对](https://arxiv.org/html/2410.12462v1) | 2024-10-17 | 推理时语言 latent 映射须配对。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MlingConf：语言变化后置信解释可能变](https://arxiv.org/html/2410.12478v1) | 2024-10-17 | 语言变化后置信解释可能变。重要修订，不重复评分 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，置信读出与校准目标分开 |
| [SAC-GLAM：语言策略的离策略数据与目标换标](https://arxiv.org/html/2410.12481v1) | 2024-10-17 | 语言策略的离策略数据与目标换标。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [语言建模：用可微桥共同更新抽象 planner](https://arxiv.org/html/2410.12492v1) | 2024-10-17 | 用可微桥共同更新抽象 planner。3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [Shortcut Models：对齐训练预算后比较一步与多步](https://arxiv.org/html/2410.12557v1) | 2024-10-17 | 对齐训练预算后比较一步与多步。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Atomic Claim：切分可验证单位先于检索](https://arxiv.org/html/2410.12558v1) | 2024-10-17 | 切分可验证单位先于检索。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FALCON：collective 等待和实际慢链路分别证](https://arxiv.org/html/2410.12588v1) | 2024-10-17 | collective 等待和实际慢链路分别证。3 + 3 + 3 = 9 | 深入完成 | 整合 `TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#failure-不再是单进程退出) |
| [CCSBench：多个总结属性同时要求时的失败](https://arxiv.org/html/2410.12601v1) | 2024-10-17 | 多个总结属性同时要求时的失败。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Prove：生成投票只用有可验证依据的候选](https://arxiv.org/html/2410.12608v1) | 2024-10-17 | 生成投票只用有可验证依据的候选。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [模型合并：来源重叠与权重距离不能混用](https://arxiv.org/html/2410.12613v1) | 2024-10-17 | 来源重叠与权重距离不能混用。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FusionLLM：跨站图执行和压缩状态同预算](https://arxiv.org/html/2410.12707v1) | 2024-10-17 | 跨站图执行和压缩状态同预算。3 + 3 + 2 = 8 | 深入完成 | 已有覆盖 `TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md)，异构设备图、跨站链路和恢复分开 |
| [CREAM：自评分的一致性只能约束训练代理](https://arxiv.org/html/2410.12735v1) | 2024-10-17 | 自评分的一致性只能约束训练代理。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖 `TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md)，偏好采样与参考损失分开 |
| [风格嵌入：保留内容不变的对比项](https://arxiv.org/html/2410.12757v1) | 2024-10-17 | 保留内容不变的对比项。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SAFREE：生成防护的触发和保真单测](https://arxiv.org/html/2410.12761v1) | 2024-10-17 | 生成防护的触发和保真单测。2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [扩散遗忘的持久性需单独验证](https://arxiv.org/html/2410.12777v1) | 2024-10-17 | 扩散遗忘的持久性需单独验证。2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [RoboPrompt：闭环前先验关键帧和动作坐标](https://arxiv.org/html/2410.12782v1) | 2024-10-17 | 闭环前先验关键帧和动作坐标。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [JudgeBench：同生成器的真假配对验证裁判](https://arxiv.org/html/2410.12784v1) | 2024-10-17 | 同生成器的真假配对验证裁判。3 + 2 + 3 = 8 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，由真值、评委和人群条件定评价适用性 |
| [CMM：跨模态干扰和单模态先验分开测](https://arxiv.org/html/2410.12787v1) | 2024-10-17 | 跨模态干扰和单模态先验分开测。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [UnDIAL：扩大忘记集合及重复请求的防御验证](https://arxiv.org/html/2402.10052v2) | 2024-10-17 | 扩大忘记集合及重复请求的防御验证。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [DyT：新增 V100 动态保留和迁移 adapter 的对照](https://arxiv.org/html/2403.11808v2) | 2024-10-17 | 补真实 V100 throughput 与任务精度的对照。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [形式化计划：约束复述与转新类任务的测试](https://arxiv.org/html/2404.11891v2) | 2024-10-17 | 约束复述与转新类任务的测试。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Mamba v2：动态稳定性与指令微调测量分开](https://arxiv.org/html/2406.00209v2) | 2024-10-17 | 动态稳定性与指令微调测量分开。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [MFC-Bench：正确标签与解释品质拆分](https://arxiv.org/html/2406.11288v2) | 2024-10-17 | 正确标签与解释品质拆分。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Hidden Calibration：新增提示敏感度和额外标注曲线](https://arxiv.org/html/2406.16535v2) | 2024-10-17 | 补提示模板、演示顺序和校准样本量比较。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [PromptIntern：把已有模板内化的训练费补齐](https://arxiv.org/html/2407.02211v2) | 2024-10-17 | 把已有模板内化的训练费补齐。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [VTA-LDM：新增开域示例并披露事件到音声的歧义](https://arxiv.org/html/2407.07464v2) | 2024-10-17 | 补开域示例和事件边界的失败证据。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [RuleBench：新增低频标签分组检验](https://arxiv.org/html/2407.08440v3) | 2024-10-17 | 在受控任务新增低频标签分组。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [DOCE：把动态测试的收益和外部真实性拆开](https://arxiv.org/html/2408.13745v4) | 2024-10-17 | 把动态测试的收益和外部真实性拆开。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [FLEX：执行恰好相等也可语义不等](https://arxiv.org/html/2409.19014v3) | 2024-10-17 | 执行恰好相等也可语义不等。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [逆强化学习：演示覆盖量和有效规划距离共同决定偏差](https://arxiv.org/pdf/2307.06541v2) | 2024-10-17 | 演示覆盖量和有效规划距离共同决定偏差。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [LSFS：自然语言检索和文件状态消费的接口](https://arxiv.org/html/2410.11843v1) | 2024-10-17 | 自然语言检索和文件状态消费的接口。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 索引同步、正常文件读写与模型辅助解释的工具原型 |
| [LLMBridge：成本验证器、上下文与缓存是独立状态](https://arxiv.org/html/2410.11857v1) | 2024-10-17 | 成本验证器、上下文与缓存是独立状态。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 给具名代理和基准，不能用作者 USD 直接估其他租户或服务时延 |
| [TinyClick 与 ClickAgent：单次定位和闭环结束状态分开](https://arxiv.org/html/2410.11871v1) | 2024-10-17 | 单次定位和闭环结束状态分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 只采普通界面定位与录制任务对照，不采用外部执行或部署权限 |
| [Rescriber：发送前提示拟披露并保留用户判断](https://arxiv.org/html/2410.11876v1) | 2024-10-17 | 发送前提示拟披露并保留用户判断。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 防御式交互原型。样本中的检测/真人选择/效用不能代匿名化证明 |
| [Agora：协商得到的消息格式与已有标准例程可并用](https://arxiv.org/html/2410.11905v1) | 2024-10-17 | 协商得到的消息格式与已有标准例程可并用。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 保受控消息组合与成本曲线，缺跨权限、崩溃及递增版本治理证据 |

## 4. 证据与知识整合

### [CtrlSynth：同源图文合成里的可控信息密度](https://arxiv.org/html/2410.11963v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§3.1–3.2 先选择语义要素，再重组文本和生成配对图像，保留真实配对对照。§4.3–4.5 对长尾测试及各组件消融分报。合成来源和检测器会共同偏置标签，局部精度提升不证明能丢弃真实长尾或扩展训练权利。

### [DDIL：补学生自访问状态的扩散蒸馏](https://arxiv.org/html/2410.11971v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§3.2–4.2/ Fig.2 将从数据加噪的 teacher-data 前向分布和学生反向访问分布联合作轨迹蒸馏目标，减少部署只见学生状态的错配。§5/Tables 2–3 固定 COCO 512 与受测步数比较，分报多样性等代理和质量；调度、CFG 和训练成本共同变化，不能定普遍少步结论。

### [Token 层面的稀有度差异与损失聚合](https://arxiv.org/html/2410.11985v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§3–4 以 token 训练频率及分组训练误差对比常用 aggregate loss，§5 给简化正则关系。词表及切块改变频率分组，weight decay 的同控结果限测试模型，不把 token 误差差异当社会公平认证或通用因果分解。

### [DISP-LLM：结构裁剪时保住残差坐标](https://arxiv.org/html/2410.11988v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§3.2–4.3/Figs.1–3 以输入／输出独立 selection matrix 解除强制共同隐藏维子集，同时保持残差接口可加。§5/Tables 1–3 比整体重构和局部选择、同压缩条件下困惑度与零样本。索引操作、物理稠密形状及 kernel 都要单验，不能称任意不规则稀疏自动省时。

### [HoloBench：分报上下文长度、信息密度和查询结构](https://arxiv.org/html/2410.11996v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§3.1–3.3/Tables 2–4 把数据库查询的结果定义与文本摆放分开。§4/Table 5 在固定信息量或固定密度的条件报告 min/max 与聚合难度，不从平均长上下文分推所有查询；文本构造、分布和参考答案有实验限制。

### [去中心化训练：从链路异构到局部 Adam](https://arxiv.org/html/2410.11998v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§2–3/Figs.1–5 将重叠窗口、组间链路与局部时差放入运行时间模型，再在 §4 为去中心 Adam 区分相邻通信和梯度累积。v1 实测至 64 GPUs 且比较固定迭代预算，通信模型、收敛假设和异构负载须分开，不保证任意 WAN 或墙钟收敛。

### [Toolken+：工具提议后仍可退回词元](https://arxiv.org/html/2410.12004v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§3 对 ToolkenGPT 提出的 top-k 用文档重排，Reject 领先时回到普通词元。§4/Tables 2–3 各测工具选择、数学和受测短任务，并验证 k 变化对结果。重排改善不等获得授权、可恢复调用或输入分布改变后仍校准。

### [偏差相似度：区分均值、行为和输出分布](https://arxiv.org/html/2410.12010v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。精确 v1 §§3–4 用十个模型和两套数据给跨模型偏差的对照口径，分报分布／行为相似性及拒答与错误类型。采用当时正文及样本，不回填当前注册页后版的 30 模型或百万规模。不同底座、语言、人群和提示条件下不能用共同分数替代独立公平验收。

### [Pixology：像素输入的视觉代理与语言代理不同](https://arxiv.org/html/2410.12011v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§3–4 用语言探针和视觉探针分开诊断 PIXEL, §5 再比微调。能跨字符脚本输入不必然保词法或句法；渲染字体、编码分辨率及数据条件分别计，不把受测模型当所有像素语言模型的上限。

### [MoE-Pruner：按专家的实际输入和权重系数剪枝](https://arxiv.org/html/2410.12013v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§3.2–3.3/T1 按逐输出 neuron 用权重、输入激活及 router weight 构造分数。§4/Tables 2–3 固定 50% 的作者比较，再单列 expert-wise 蒸馏。校准路由变了就可能改选择，不从未结构化稀疏率推 GPU 加速或压缩后质量普适。

### [MLPerf Power：同一质量和系统边界量能耗](https://arxiv.org/html/2410.12032v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§III–IV 定义受测系统与计量窗口。§V/Figs.5、7–9 分训练时间＋能耗、BERT 精度门槛和同硬件软件差异。既有 MLPerf Power 规范此前已用，本次采作者整理的跨系统实测，统计构成会变，能耗、PUE 与产业碳估算不能直接合成。

### [CR-WSC：语义反转后的同规则一致性](https://arxiv.org/html/2410.12040v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§2 设原例与概念反转、再可选抽象推理。§§3.1–3.3 并列准确率与成对响应一致性。成对标注看词面捷径和局部稳定程度，不证明内部逻辑一般成立或任意概念对等。

### [公开缺陷报告怎样进入模型文档核验](https://arxiv.org/html/2410.12104v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。只采用官方公开的披露判定流程与评估限制。Ai2 普通模型活动用厂商小组判断提交的主张是否足够具体、可验证且改变用户文档。参与者、工件访问、人审与奖惩结构影响样本分布；该材料不用于复现漏洞、执行流程或宣称安全覆盖。

### [LLMFP：把自然语言计划的求解与实际约束分开](https://arxiv.org/html/2410.12112v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§3.1–3.6 先由模型定义目标／约束，再交求解器，失败时回到表示修正。§4 按受控形式化题评估。求解器只验编码后的模型，漏规格、解析和资源碰撞不被可满足性排除，不操作外部工具或审批。

### [预训练损失和 PTQ 后损失之间的有限拟合](https://arxiv.org/html/2410.12119v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§2–4 以局部损失形体、低精度类型和方法为变量，比较不同模型与配置。保受测拟合与持出划分；函数近似与未测模型族、质量、校准数据、实际 kernel 性能分别待证。后续 v3 的数据集对照不提前写进 v1。

### [表格专项模型：训练对的验证费用是否降低总成本](https://arxiv.org/html/2410.12164v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§3–5 用模式分类和可判表格操作符生成、筛掉无法验证的合成对。§6.2–6.5 把质量、推理费用、验证敏感性放入同题协议。表模式、生成器与执行检查缺一时不能把任何表格单元自动当可信训练标签。

### [COMET：按阶段给 W4、激活与 KV 不同执行身份](https://arxiv.org/html/2410.12168v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§3/Figs.3–4 把 outlier 的较高激活精度与主体 INT4 分带，§4/Figs.5–6 用 tile 排程与 packing 避免全张量按最高位宽运行。§§5–6 单列 KV、prefill 与 decode，受测硬件与正确性一起读。不把混精 A 写成所有激活严格 4bit，或将 kernel 数据泛化到端到端 SLO。

### [TempBalance：单层失衡与小数据微调](https://arxiv.org/html/2410.12178v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§3.1–3.2 用权重谱估计分层学习率，§4.2–4.4 在目标小数据量的配置比较固定层级与自适应。重尾代理、样本规模和 optimizer 耦合，警示勿按统一学习率误判层间兼容，不给大规模语言训练统一标定。

### [DAQ：位宽相同时先查量化网格密度](https://arxiv.org/html/2410.12187v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。v1 方法段先把高密度目标围绕 FP 低位格式更密集的位置对齐，再调整范围保两侧误差。受测 weight-only、码字与分组粒度都不同于 activation；量化误差、任务质量与可用低位 kernel 分开。

### [奖励塑形：非 Markov 内部历史先补状态口径](https://arxiv.org/html/2410.12197v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。arXiv 明示与[前稿 2402.07411v1](https://arxiv.org/html/2402.07411v1)大量重合。前稿已给 episodic 势差保持、PBIM 和两小环境。仅采用本稿 §5 Theorems 5.1–5.2 增加的 generalized reward matching 类，将前置支付、非前瞻匹配和终点抵消的约束分开。§6 给 GRM 对照并报告部分设置仍有退步，不能把理论同实际探索效率或任意动态目标安全等同。

### [DVR：自然语言复核拆成可计数的约束](https://arxiv.org/html/2410.12207v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§3.1–3.3 将同回答的约束识别、分别验证和修补分开。§4 在可判输出格式、长度等条件比较按项验证与整体自检，额外调用以及抽取检错共同影响。基准通过不保证工具可靠或复杂约束完备。

### [OmnixR：同时可见各模态的诊断对照](https://arxiv.org/html/2410.12219v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§2–5 同一任务分别按合成语音图文与真实素材、输入缺失及混搭评估。是否需要某模态和输入组合后是否赢混合是不同问题。语音转写、图像分辨与候选回答条件可能造成分离，未见真实多模态部署保证。

### [代码 replay：识别采样出现与测试可通过性](https://arxiv.org/html/2410.12236v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§3.2–3.4 将候选生成概率与有限单测通过率一同排样，§4 比对不同比例的 replay 与 beam 学习。测试人口不等完整程序正确性，训练和测试资源也应分报，采用限定在良性闭答代码任务。

### [离策略扩散规划：目标动力学条件独立于旧轨迹](https://arxiv.org/html/2410.12238v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。用目标动力学和旧轨迹的条件位置不同来表述受控仿真误匹配，实验比较 off-dynamics transfer 和目标少量数据。基准条件标签、旧策略支持和规划模拟共同决定，不能按条件化将新环境当已辨识或授权实际控制。

### [低资源多语言训练：重复量和语料比例分开](https://arxiv.org/html/2410.12325v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§2–3 对不同语言量重复、辅助语言混合和二阶段分别做等实验预算，拟合结果依模型体量、词表和语料质量。训练 stage 与有效新 token 不能互换，拐点不当跨语言通用规则。

### [多模态分数里的语言捷径与真正视觉需求](https://arxiv.org/html/2410.12329v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§2 分测试去掉图像而保语言、补外部知识及固定问法。§3 对不同 benchmark 的视觉效应和语言先验作有对照排查，说明可用文本捷径影响某些结果。去图可能同时改输入分布，不能下结论称所有模型未用图。

### [MC-Bench：跨图中哪一个实例承担定位](https://arxiv.org/html/2410.12332v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§3 同图定位扩为多图中目标出现次数和所在图片的受控实例，§4 比仅靠文字和独立画框的评价。选择图和框坐标是不同失败端点，开放词汇和数据匹配有限。 不据聚合分声称一般 grounding。

### [自生成数据再训练：用跨代语言多样性检验退化](https://arxiv.org/html/2410.12341v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§3 用同一批 Wikipedia 摘要向每代模型请求新文档，再用当代所生文档微调产生下一代。§4/Figs.2–5 分报词分布熵、type–token ratio、词性及重复片段；原文没有用 surprisal 筛样，语言多样性只是退化代理。只采固定语料与模型的趋势，不用词量、重复率代事实质量或一般递归训练判定。

### [Proactive Agent：主动提示和打扰用户分别判定](https://arxiv.org/html/2410.12361v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§3–4 训练模型从良性环境文本和用户反应提出助理建议，奖励与人评将潜在帮助、打扰以及不回应分开。限无真实操作的沙箱和作者人口，不能以预测需求作为发消息、运行工具或作外部决定的授权。

### [RAG 归因：曝光与作者选取偏向要分账](https://arxiv.org/html/2410.12380v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§3–5 控制检索文档顺序、生成路径与引证策略，分别看 attribution sensitivity 与 bias 的代理。谁被引用、证据支持的正确性和退化输入不是同一观测，不将排名移动解释成真实来源的重要性。

### [HumanEval-V：图解信息与代码单测的分离](https://arxiv.org/html/2410.12381v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§2–4 比含图任务、文本替代和相同受控单测，公开覆盖的问题类型与标注样本。代码可通过、阅读图形和现实软件正确性不能混算，使用良性程序而无外部行动。

### [ProSA：prompt 变体要按样本而非平均分审](https://arxiv.org/html/2410.12405v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。早期同族 [固定 README](https://raw.githubusercontent.com/open-compass/ProSA/0914c66fb1/README.md) 已说明 PromptSensiScore、提示多样性、解码置信与 few-shot。本日在 arXiv v1 §§3–4 只采用按实例的主观评价敏感度与客观题对照，阅读不同规模和置信曲线。测得变体受任务/评委人口限定，评分变化不单证明模型内因、真实取得更好结果或适用所有写法。

### [模型从众：多数证词与内容可信度的对照](https://arxiv.org/html/2410.12428v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§3 对同一良性题改变多数响应及角色配置，§4–5 分可信/不实多数、置信代理和复核干预。互相认可不表示独立取证，在受测提示设定之外不推出人群心理或通用干预。

### [沿加噪路径对齐反向 KL 的采样目标](https://arxiv.org/html/2410.12456v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§2–4 按噪声时间混合目标与模型分布，给需要的 score 估计与未知归一常数的作用。有限多峰对照把模式覆盖、预算和目标族分开；未证任意能量函数可辨识或外推下游任务。

### [INCLINE：推理时语言 latent 映射须配对](https://arxiv.org/html/2410.12462v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§3.1–3.2 从跨语言对齐样本估计内部坐标映射并在受测层调节，§4–5 对训练代价、语言族和任务读出分开。近似线性变换不授权转移所有能力，不把内部语言探针当事实准确度。

### [MlingConf：语言变化后置信解释可能变](https://arxiv.org/html/2410.12478v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。同族 [2402.13606v2](https://arxiv.org/html/2402.13606v2) 已有多语 Mling-TriviaQA 与 AUROC。10-17 的 2410.12478v1 §§2–4/T4–5 新拆 language-agnostic 与 language-specific 人口，并列 Llama3.1、准确率、AUROC/ECE 与语言条件。翻译、答案与置信校准须各验。后续 [2410.12478v2](https://arxiv.org/abs/2410.12478v2) 官方撤回并迁回 [2402.13606v3](https://arxiv.org/html/2402.13606v3)。对读两份可用正文，仅版本戳和构建链接移位，拒绝重复记稿。

### [SAC-GLAM：语言策略的离策略数据与目标换标](https://arxiv.org/html/2410.12481v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§2.1–2.3 比固定预训练 actor 起点、随机 critic 及 hindsight 回放的分工。§3/消融的文本小环境给样本效率与有限收益；状态反馈、奖励和生成分支受控，不推出真实工具流程稳定。

### [语言建模：用可微桥共同更新抽象 planner](https://arxiv.org/html/2410.12492v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§3.1–3.3 比固定标签 planner 与端到端软桥，§§4–5 看模型、标签序列、评估人口及受测文本分支。标签离散语义、反向梯度和生成时何时可见不是一份保证，不能声称规划内容总正确。

### [Shortcut Models：对齐训练预算后比较一步与多步](https://arxiv.org/html/2410.12557v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。作者早期代码快照与当前 [项目页](https://kvfrans.com/shortcut-models/) 已有步长条件、半步自举及本方法 FID。只采用本日有界 arXiv v1 §5.1/T1 的同 DiT-B、训练架构与预算的归类比较，将重流、consistency、流匹配和本方法的少步与多步分开。采样次数不等端到端费用；不把同族核心写成本日全球首次公开，原站首公开时间仍在 §5。

### [Atomic Claim：切分可验证单位先于检索](https://arxiv.org/html/2410.12558v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§3–4 给中文长答案中并列事件、限定时间与信源定位的标注原则，实验把切分完整性和事实核验分开。标注人口、语言、拆项方法影响计分，原子条目不能认证外部真实。

### [FALCON：collective 等待和实际慢链路分别证](https://arxiv.org/html/2410.12588v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§4.2–4.3/Figs.8–9 用周期操作估 iteration、短启 CUDA events 初筛 group、暂停后以等尺寸 disjoint P2P 验证候选 ring/tree，并用 GEMM 验计算。验证轮次由已知拓扑决定，不保证总墙钟与共享网络退化都可复现。§§5–6 的缓解和实测与诊断分开，不代替 step/optimizer 一致性验收。 写在健康 iteration 预期与单 NIC 故障交接之间，解释两个不同故障判断：周期采样只定位组，需停机并按已知拓扑并行对边探测后才能缩小到慢点。状态恢复仍使用原提交合同。

### [CCSBench：多个总结属性同时要求时的失败](https://arxiv.org/html/2410.12601v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§3–5 保长度、焦点、其它属性及受测参考各自身份，比较每项通过与共同通过。同一文档的额外约束可能竞争，保语料与评委限制，不用单一整体分替代每项可见证据。

### [Prove：生成投票只用有可验证依据的候选](https://arxiv.org/html/2410.12608v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§2–3 将自然语言轨迹转成良性算术程序，先选通过相应校验的轨迹再投票。转换、测试和生成各计预算；可执行、满足有限断言与题意正确不是同一结论，本稿只采作者给的闭域对照。

### [模型合并：来源重叠与权重距离不能混用](https://arxiv.org/html/2410.12613v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§2–3 把模型相似度、合并方向及原任务收益构造分开，考察混合时的群组和族行程。相关漂移也可来自共同基础权重和训练任务，非普遍同源或安全保证；不授权合并不明训练材料。

### [FusionLLM：跨站图执行和压缩状态同预算](https://arxiv.org/html/2410.12707v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§3–5 用 OP-DAG、远端前／反向数据、算子 fence 和 AdaTopK 将调度、同步与近似流量拆开。§6 在 3 集群 48 GPU 受测环境比较，非任意网站吞吐或版本接口。折叠所有远端状态会影响正确性与成本，不能等同普通局部 Adam。

### [CREAM：自评分的一致性只能约束训练代理](https://arxiv.org/html/2410.12735v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§3.1–3.3 以不同迭代评分的偏好一致性调整进入自奖励的对；§4 读同一 base 的偏好数据与作者 benchmark，不从跨轮一致性推出 correctness，需独立参考以识别偏见持续。

### [风格嵌入：保留内容不变的对比项](https://arxiv.org/html/2410.12757v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§3–5 沿合成同主题不同风格、同风格不同主题作 triplet，分报作者风格代理和仍泄漏的内容。生成源、被覆盖写法与真作者人口决定可用，不能判身份或所有风格都独立于内容。

### [SAFREE：生成防护的触发和保真单测](https://arxiv.org/html/2410.12761v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。只采用 §3–4 的防护设计与正常生成回归。防护对生成张量的干预需要看误伤、保真及各受测模型条件；保护概念、校准集、视觉评价和未测输入都影响覆盖，不允许由本文重建绕过或攻防流程。

### [扩散遗忘的持久性需单独验证](https://arxiv.org/html/2410.12777v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§4 与受控结果区分首次抑制概念与后续再训练的防护稳定性。只采正常质量回归、有限评估边界和授权版状态管理，不复制重学、攻击或绕过流程。防护效果限作者配置，不推任意变更后均保持。

### [RoboPrompt：闭环前先验关键帧和动作坐标](https://arxiv.org/html/2410.12782v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。作者将少量台架示例中关键帧、观测描述与离散动作输出界面分开。动作能被解析、在当时台架试验完成和新的真实环境可用是不同层次，不套用到非受控机器或高风险动作。

### [JudgeBench：同生成器的真假配对验证裁判](https://arxiv.org/html/2410.12784v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§3–4 将来自同一受测生成器的正确与错误答案配对，把基准真实性、答案质量与偏好区分。Tables 1–4 对裁判、奖励模型和其独立解题行为分账，§4.4 改生成器评测变化。对可构造答案的题目有效，不认可所有开放终答或人类偏好。

### [CMM：跨模态干扰和单模态先验分开测](https://arxiv.org/html/2410.12787v1)

精确 v1，arXiv 公告联合区间见[登记收据](../_sources/daily-20241018/PAPER_NOTES.md)。§§2–4 给仅语言、带图像、带音频和组合的受控对照，区分已有先验和假相关。内容是否被传递、模型能否理解与评委识别三层不同；限制在作者受测输入和标注，非通用幻觉率。

### [UnDIAL：扩大忘记集合及重复请求的防御验证](https://arxiv.org/html/2402.10052v2)

[精确前版](https://arxiv.org/html/2402.10052v1) → 2402.10052v2。同家族精确版本元数据 `Updated 2024-10-17T00:47:39Z`。v2 §3.2 与 §5/Figs.4–7 给调整 logits 的已有方法增局部训练和 MUSE 的忘记／保持、样本量及重复应用。只采正常任务与防护评价，未验证全训练数据清除、下载工件同一或法律删除。旧核心不重领，仍仅报告。

### [DyT：新增 V100 动态保留和迁移 adapter 的对照](https://arxiv.org/html/2403.11808v2)

[精确前版](https://arxiv.org/html/2403.11808v1) → 2403.11808v2。同家族精确版本元数据 `Updated 2024-10-17T00:56:18Z`。v1 已有 MoE adapter、视频任务及跨任务 accuracy/FLOPs。v2 §4.4/T5 平行比较 DynamicViT/EViT 加不加 AdaptFormer 的配对实验，吞吐只在表注明的 Tesla V100；该表把 FLOPs、参数、图像率与 VTAB-1K 准确率一起列出，解释为何仅保较多 token 不能替迁移适配。所测组件和 batch 限制对照，不推广到视频、不同设备或真服务。仅报告。

### [形式化计划：约束复述与转新类任务的测试](https://arxiv.org/html/2404.11891v2)

[精确前版](https://arxiv.org/html/2404.11891v1) → 2404.11891v2。同家族精确版本元数据 `Updated 2024-10-17T00:17:07Z`。v1 已有自然语言→SMT 和受控修改。v2 §5.2.1–5.2.3 在改写 prompt、未见约束和其他有限任务有独立实证；§5.3 对输入约束反馈和续轮另检。仅保良性模拟计划，求解器可满足性不能证明文本需求完整或真实资源可用。仅报告。

### [Mamba v2：动态稳定性与指令微调测量分开](https://arxiv.org/html/2406.00209v2)

[精确前版](https://arxiv.org/html/2406.00209v1) → 2406.00209v2。同家族精确版本元数据 `Updated 2024-10-17T00:06:54Z`。v1 已有 Lyapunov/Jacobian 与 Mamba 的有限训练观察。v2 §§3.2、5.2–5.3/Figs.3–4 另给 Mamba-2 的结构分析和不同 base、LoRA、instruction tuning 与 ICL 对照。局部状态扰动、参数更新爆炸和特定人群的 ICL 改变是不同量尺，不能认为 SSM 普遍稳定或优于 Transformer。仅报告。

### [MFC-Bench：正确标签与解释品质拆分](https://arxiv.org/html/2406.11288v2)

[精确前版](https://arxiv.org/html/2406.11288v1) → 2406.11288v2。同家族精确版本元数据 `Updated 2024-10-17T00:42:01Z`。v1 已有多类视觉事实核验。v2 §§4.2–4.3/Fig.3、T3 补实验三组模型中带或不带 CoT 的对照及人评和模型对解释的匹配；受测提示和标注界限限制归因，不把分类 verdict、解释的人群一致性和来源真值互换。仅报告。

### [Hidden Calibration：新增提示敏感度和额外标注曲线](https://arxiv.org/html/2406.16535v2)

[精确前版](https://arxiv.org/html/2406.16535v1) → 2406.16535v2。同家族精确版本元数据 `Updated 2024-10-17T00:48:08Z`。v1 已有从演示最后 embedding 得到标签中心、同标签空间跨数据集转移（旧 T1，v2 T5）和校准费用。v2 Figs.5–6 分别给 LLaMA2/Rotten Tomatoes 的模板、标签分布、顺序敏感度，和 OPT-2.7B 的额外标注样本量曲线。演示和校准各是数据条件，有限 F1 不能授权任意标签空间直接共享或零标注。仅报告。

### [PromptIntern：把已有模板内化的训练费补齐](https://arxiv.org/html/2407.02211v2)

[精确前版](https://arxiv.org/html/2407.02211v1) → 2407.02211v2。同家族精确版本元数据 `Updated 2024-10-17T00:15:22Z`。v1 已有渐进缩短／样例入训练，以及推理成本和 Gist Tokens 对照。v2 §6.1/T5 补训练过程的时间分解，分生成例库与渐进微调的启动费用；受控 NL2Code 变体与接口变化须另验，不能把推理节省自动当总成本为零。只用良性普通代码评估。仅报告。

### [VTA-LDM：新增开域示例并披露事件到音声的歧义](https://arxiv.org/html/2407.07464v2)

[精确前版](https://arxiv.org/html/2407.07464v1) → 2407.07464v2。同家族精确版本元数据 `Updated 2024-10-17T00:26:23Z`。v1 已有视听 latent 交互及 §§5.3–5.5 的 encoder、辅助 embedding 和数据增强消融。v2 §6/Figs.4–5 增开域样片，披露场景切换漏配及可见物体并不必然发声的条件，附 C–E 细化原对照。样片和显著图仅作定性证据，不能代统一开放域同步测试。仅报告。

### [RuleBench：新增低频标签分组检验](https://arxiv.org/html/2407.08440v3)

[精确前版](https://arxiv.org/html/2407.08440v2) → 2407.08440v3。同家族精确版本元数据 `Updated 2024-10-17T00:47:33Z`。v2 已有事实/反事实和触发错误／执行错误（§§4.5–4.6/Figs.7–8），不能按新图表重计。v3 附录 D 新以 SALAD 低频、具语义的标签形成长尾切片，比较有无规则及相应短样本分布；是有限任务上的重新分组和实证，不能把榜分当一般规则学习或真实决策认证。仅报告。

### [DOCE：把动态测试的收益和外部真实性拆开](https://arxiv.org/html/2408.13745v4)

[精确前版](https://arxiv.org/html/2408.13745v3) → 2408.13745v4。同家族精确版本元数据 `Updated 2024-10-17T00:59:18Z`。v3 已有生成、测试重排、self-debug 和较少单测。v4 §4/T1 在 HumanEval+、MBPP-S+ 之外增 LiveCodeBench 原分项，T2 新底座（含 DeepSeekCoder-V2-Lite）与运行预算另列。受测是闭域善意代码任务，有限测试只约束可执行输出，不证明安全或一般实际软件成功。仅报告。

### [FLEX：执行恰好相等也可语义不等](https://arxiv.org/html/2409.19014v3)

[精确前版](https://arxiv.org/html/2409.19014v2) → 2409.19014v3。同家族精确版本元数据 `Updated 2024-10-17T00:50:40Z`。v2 已有语义核验对人评的整体提升。v3 §6.2/T4–5 对 EQ 与 NEQ 人工共识按上下文条件拆开；两侧都给执行结果时不保证提升一致。保该 BIRD 样本和评审人数，所测库与参考的对应关系不支持任意查询语义同一。仅报告。

### [逆强化学习：演示覆盖量和有效规划距离共同决定偏差](https://arxiv.org/pdf/2307.06541v2)

[精确前版](https://arxiv.org/pdf/2307.06541v1) → 2307.06541v2。同家族精确版本元数据 `Updated 2024-10-17T01:05:03Z`。前版已有有限专家覆盖与折扣范围的理论主张。v2 §5.1/Figs.1、4 按四项任务展示不同演示覆盖和折扣因子的误差曲线，并将 reward 估计误差与受限策略求解误差分开。§4 原有 MDP 及数据覆盖假设仍需满足；更短规划地平线不是任意环境最优。仅报告。

### [LSFS：自然语言检索和文件状态消费的接口](https://arxiv.org/html/2410.11843v1)

精确 v1。10-17 原生 PDF 生成批次及首次 DOI 合证见[原批次侧记](../_sources/daily-20241018/PAPER_NOTES.md#推迟公告身份的定点恢复)。v1 §§3–4 将语义索引、文件系统事件与用户层解析器分工，§§5.1–5.3/Figs.5–7 及 T2 用受控文件集测 API 参数一致性、语义查询与已保留版本。依赖索引同步和文件身份，文本相似性不授访问或修改许可，文件回滚还须真实版本与权限，未采可用于非授权访问的操作。

### [LLMBridge：成本验证器、上下文与缓存是独立状态](https://arxiv.org/html/2410.11857v1)

精确 v1。10-17 原生 PDF 生成批次及首次 DOI 合证见[原批次侧记](../_sources/daily-20241018/PAPER_NOTES.md#推迟公告身份的定点恢复)。v1 §§3–4 以模式决定请求先后经过 model adapter、context manager 或 cache，并返回选择证据；§6/Figs.7–9 单测成本验证门、历史上下文压缩及缓存工作点。低价模型之上的额外 verifier 也计账。上下文变换会影响检索/缓存身份，受测 MT-Bench 与问答 demo 只给作者设置的质量–费用样本，无生产隔离、SLO 或多租户验证。

### [TinyClick 与 ClickAgent：单次定位和闭环结束状态分开](https://arxiv.org/html/2410.11871v1)

精确 v1。10-17 原生 PDF 生成批次及首次 DOI 合证见[原批次侧记](../_sources/daily-20241018/PAPER_NOTES.md#推迟公告身份的定点恢复)。TinyClick v1 §§3–4/T1、T4 的指令条件单次 screen grounding 与 Florence-2 基线，分定位正确率、数据和速度。作者同日 [ClickAgent `.11872v1`](https://arxiv.org/html/2410.11872v1) §4.1–4.2/T1–2 将同一个 TinyClick 当 locator，另在 AITW 与有限手机台架比较任务成功和调度器失配。引用同一 locator 的独立消费按同家族；静态图点击和多步任务结果并非同一测量，无真实站点执行授权。

### [Rescriber：发送前提示拟披露并保留用户判断](https://arxiv.org/html/2410.11876v1)

精确 v1。10-17 原生 PDF 生成批次及首次 DOI 合证见[原批次侧记](../_sources/daily-20241018/PAPER_NOTES.md#推迟公告身份的定点恢复)。v1 §§3–5 的原型先把候选敏感内容变成提示，再由用户选择保留、遮蔽或抽象；T3–6 分基座、响应延迟、12 人的实验和效用。检测可漏报或误报，抽象后仍可被组合推断，云端检测若消费原文也属于数据流待验，不能把 UI 中的提醒等作实际未披露或合规结论。仅采防御交互，不保个人样本。

### [Agora：协商得到的消息格式与已有标准例程可并用](https://arxiv.org/html/2410.11905v1)

精确 v1。10-17 原生 PDF 生成批次及首次 DOI 合证见[原批次侧记](../_sources/daily-20241018/PAPER_NOTES.md#推迟公告身份的定点恢复)。v1 §§4–5 将已有例程、对少见输入的自然语言回退、可复用协商描述并列，weather demo 与 100 个虚拟 Agent 的演示分看调用数、费用和协议传播。协商得到可解析消息只成互操作提案，不授能力执行，延迟、对算力与共同目录的依赖保作者当时假设。不采用外部攻击或自动执行路径。

## 5. 缺口与下一步

- 本窗终态保留项是缺 arXiv 10-17 公告原始 New、Cross、Replacement，以及 §2 标出的历史机构目录。取得可确证目标日与精确材料身份的当期公告、官方原档或作者公开文件，才定点重开对应主题和身份。当前只允许在已定日期和版本的受测条件内使用结论。原榜缺失不支撑全量命中或无遗漏断言。最初 46 个指定类的联合区间跨日。对十个具名高信号身份做官方原 PDF 批次补核；六件恢复为五家族、三个分别按范围、旧同核和早作者条目处置、一个后移时钟仍隔离，详见[论文侧记](../_sources/daily-20241018/PAPER_NOTES.md#推迟公告身份的定点恢复)。余下题目或摘要未达需补查的门槛，不当本日新论文统计。只有能给身份/版本定位的官方原榜、首次公开原件或新日期反证才局部重开。
- Shortcut Models [作者目录](https://kvfrans.com/)以月标早日期，[代码树](https://github.com/kvfrans/shortcut-models/commits/main/)的旧 authored/committed 时间还不能确定首次公开。目前只采用登记有界的技术稿与旧 README/当前项目均无的受控比较。若找到同期网站源码、公开事件或原页面回放，只重新比较与主论文重复的证据和其独立日期。
- 早同核及验证停止的 DPE `2410.12790`、TransAgent `2410.12183` 和 KG-ICL `2410.12288` 已在[论文侧记](../_sources/daily-20241018/PAPER_NOTES.md#已知旧身份限制和抽样关闭)给身份及原入口；待准确早正文、公开日期、实质差额，或原验证入口可用且用户允许时定点重开。
- 用户停止的混元整源及已识别同身份全部隔离。核验停止的 OpenReview 身份不请求，不从镜像恢复。所有保留项不用于正面证据、Books 或无遗漏断言。下一窗的 NotebookLM、SDK 和 FAIR 角色已按其自己窗口路由。

## 6. 复核

复核者：`/root/weekly_projects`（原稿 64 项的非作者证据与整日范围复核），`/root`（本轮补入 5 家族的非作者复核及 Books 写前、写后复核）。

结论：通过

原稿各项按手稿、实验、日期、评分与 Books 处置对读。复算 949 个登记、483 项 OAI 和 52 个 v1 的原提交与首次登记界限；12 个修订用对应官方 PDF origin 时间、确切 `[vN]` 提交和 DataCite `Updated` 相互核定。抽核源目录停点、早期同核与安全、版本、训练和评测领域的排除，在缺原榜时只确认取得证据的材料和可执行的补检。修正 DyT、Hidden Calibration、VTA-LDM、RuleBench 的前版边界；更正自生成论文实际跟踪熵、词汇和重复，不把它当 surprisal 筛选。补进延后公告的六份精确正文归五个家族，`/root` 已另读六份原件、PDF 批次和登记角色并独立验收。保 18 个既有归属及 FALCON 实盘一段，无新结构。

Ch36 的 `TRAIN-DISTRIBUTED-TRAINING` 段经 /root 写前复核。作者在 `Failure 不再是单进程退出` 的健康 iteration 与单 NIC 迁移之间实际新增一段，source marker `SF-2024-ARXIV-2410-12588`。比较写前 `f2c9f7c50e9c…` 和写后 `9d2915e08738…` 实盘只新增一段及空行。原暂存对象 `76918289ed2c…` 未变。写后由 /root 实际对照写前与工作树，核原文 §§4.2–4.3 的周期采样、分组与同 payload 拓扑探测，确认相邻两段完整，限时暂停的操作边界和状态恢复条件独立。独立写后复核通过。

V3、85 条本地 Markdown 链接与锚点、173 项研究测试以及工作树、索引和本日新路径空白检查通过。
