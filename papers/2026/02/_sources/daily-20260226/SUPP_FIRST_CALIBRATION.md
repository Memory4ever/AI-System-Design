# Feb25自然日补充：首批校准提案

原150候选/评分/日期/窗口/连续§4冻结。仅潜力和EX校准，日期未证明前不评分或正文深审。本包完整v1题摘见[10摘要](SUPPLEMENT_ABSTRACTS.md)、[WoG](V3_SEED_ABS_2602.22010.txt)、[FlowPortrait](V3_SEED_ABS_2603.00159.txt)。

## OpenAI Feb25 aggregate事件

官方RSS同事件Feb25 00:00GMT即BJT08:00，官方网页日2026-02-25，两者确认为补充窗。新PDF必要核心只pp3–4，见[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/02/_sources/daily-20260226/SUPP_OPENAI_REPORT.pdf)、[摘录与实际恢复](SUPP_OPENAI_CORE.md)。不是仅凭八case名字去重：实际对比`papers/2026/02/02/README.md`§4 L90–94：旧CyberSpecial已采用单次拒绝后续状态文本/部分OSINT匹配，不证明替代模型执行或总体阻断率；旧FishFood同批传播差异已明示分发混杂、无因果。Feb25新aggregate Summary pp3–4均为这些相同窄观察，未披露新防护机制、不同失败条件或纠错。拟同家族新aggregate事件贡献EX，不新增8候选，不重审37页无关附件，不迁原Feb1归属。不能沿用厂商句子推断已确认他模具体执行。

## 明确潜在增量（拟日期保留，不先当本日候选）

| 身份 | 原约束→实际增量→可能改变的选择 |
| --- | --- |
| 2602.22010 WoG | future observation完整表示与action细粒度条件冲突→通过action inference条件空间压缩future并共同预测条件与动作→重看显式observation预测是否必要。旧有效题摘复用；Seed目录PublishDate=Feb25但UpdateTime=Apr23，不确定发布字段何时写入，arxivSubmittedFeb25不能当公开；项目页现稿无明确首公开日。需本版本首次公开列表/公告或明确作者Feb25原文日期。 |
| 2602.20569 AIForge-Doc | 传统编辑forgery detector评估不覆盖AI inpainting→两个生成接口numeric-field perturbations与三detector读出出现退化→重看VLM judge与旧tamper评估是否能迁移。保具体局部负面贡献，不因金融场景/局部或效果负面直接EX；摘要跨数据AUC比较不先归因机制，日期缺。 |
| 2602.20826 GPU DAG scheduling | kernel依赖与竞争使GPU任务completion难界定→联合kernel-level parallelism scaling及新dependency安排并给无priority假设makespan界→可能改变runtime响应界设计。是具体系统算法/条件潜力，不按GPU词高分；需确认本版本公开日。 |

## 一次决定核心提案（尚未读正文）

| 身份 | 需要只一次核的准入事实 |
| --- | --- |
| 2602.20610 SpecMind | 摘要的implicit/explicit反馈、多turn与自主stop可能仅既有generate/test/refine组合；只核是否有新的stop/feedback成立条件或具体反侧，而不是新postcondition任务收益。v2/v3变动本身不触发重要修订。 |
| 2602.21009 HiSAC | hierarchical codebook/vote sparse activation/soft routing是否提供可迁移的state/quantization分支，或只recommendation已有模块组合；不因推荐/小模型直接EX也不靠long-context映射收。 |
| 2602.20597 InterFormer | query按contact初始化/关系CoCo loss是否新通用query/representation条件，或只hand-object parsing任务结构及已知约束；不靠embodied词收。 |

## 分层明确EX（完整题摘已读）

- 2602.20644 Scenic：LLM extraction→probabilistic DSL→renderer分层、既有语言到scene方法组合与特定CIREN/CARLA结果；摘要没有新的执行证明、安全屏障失效条件或模型更新机制，不把触发traffic violation称safe/legally grounded正确。
- 2602.20663 ICSSPulse：Modbus/OPCUA探测/控制的常规工具组合，LLM仅technical findings→报告模块；不是模型/Agent授权边界或新漏洞机制。安全题名不等纠错/新反证signal，未授系统攻击能力或安全保证。
- 2602.20995 GPL：离线LLM生成user anchor再frozen semantic space配对伪标签，目标改善pre-ranking曝光偏差，摘要未提供新伪标签有效性条件或改变foundation更新机制；不采用unbiased宣传或CTR归因。
- 2602.21019 Expregular：MSO set/yield-Hennie/Ariadne三种字符串transducer等价与regularity-reflecting/自动ω词理论，非模型表示/训练/编译kernel对象，具体形式语言理论范围EX而非理论一律EX。
- 2602.21073 LIndA：不完备inductive teacher/SAT/UNSATcore解决经典regular language separation和RMC，未建立neural/foundation训练或LLM形式约束接口桥；有学术新机制但当前范围EX。
- FlowPortrait：旧有效完整题摘已读，既有GRPO+MLLM感知/temporal composite reward用于talking head动画，摘要只任务收益，无新更新规则/模块成立条件。日期未核且不影响贡献EX，不为它另请求日期。
- Anthropic Vercept（https://www.anthropic.com/news/acquires-vercept ，官方Feb25）：实际核心是收购团队与未来computer-use方向，OSWorld数字沿用Sonnet4.6已有发布，不披露新perception/interaction训练或执行机制。收购及人才论述不增加研究候选，不将72.5%对15%跨版本数字作新可比性能保证。原件SUPP_VERCEPT.raw/.txt。

root已实际独立读10v1题摘与OpenAI pp3–4必要核心，并读02-02§4 L88–94（2026-10-08反馈）：OAI aggregate EX成立，20569/20826保潜力但日期隔离；其余明确EX理由通过。Scenic不能只以分层组合排除：与SpecMind/HiSAC/InterFormer仅一次决定核心，核是否有实际新约束或失效反侧，决定即停。WoG完整v1 AB可读段在V3_SEED_ABS_2602.22010.txt的Abstract到Comments，已复用身份和题摘，不授首公开日。wide搜索327/35/83/132列表只身份/标题查漏，不把所有327变题摘或全文队列；已旧有效IN/EX只复用。

root随后实际读取四once核心的最终纠偏：SpecMind的explore/submit分流、submit才调用checker并更新best足以保局部Agent预算机制潜力；Scenic和InterFormer具体EX通过；HiSAC改贡献前EX，frozen语义QK/trainable排序V与RQ-VAE层级兴趣vote针对推荐曝光偏差/长尾SID，foundation long-context/压缩/通用更新成立条件是我们的类比而非原文新证据。保留本页初始提案、完整AB/core和具体纠偏；没有评分所以不降分，HiSAC精确日期请求撤销而非因访问受阻缩池。最终10新AB＝3日期潜力＋7贡献EX，另WoG日期潜力；四身份首公开日终态隔离、无新确定候选/Books。准入及必要负侧校准已完成，报告六部分DAY待root。

后续关闭：root已实际审14源停止/原查询/四日期请求/§4差额与完整§5/6，六部分DAY通过。最后root一次DeepMind100-item RSS已补入有限停止及Pubs/删史隔离边界，正式README完成态；本页前述待审为当时进度记录，不是当前普通待办。
