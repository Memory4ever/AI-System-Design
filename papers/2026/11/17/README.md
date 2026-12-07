# Daily Research — 2026-11-17

**规范：** V3
**窗口：** 2026-11-16 ～ 2026-11-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-20T14:10:18+08:00

## 1. 结论

本窗重要增量不在单一模型排行，而在三个相连的接口。其一，容量、状态与读取对象必须分开：Qwen4-Max披露的固定状态/稀疏历史/局部lookup已有具体知识承载；新MoE、跨模态条件与近似cache研究进一步限定，省参数、少token或相同局部输入不等同消费语义未变。其二，重叠执行必须保留未来消费者：Callo把旧KV草稿与可信重建提交分开，通信、路由和ITL版本管理把数据完成、可见与可回收分成不同事件；资源空闲和局部吞吐不足以认证完整服务净速。其三，采用条件不能由代理分数自签：同图异caption偏好、动作信息控制、嵌套不确定性和跨抽象verifier等证据要求固定比较轴、人口与预算；存在理论界、小幅平均提升或CI跨零，都不自动成为真实质量保证。

本窗准入118唯一家族（116 arXiv及2项官方事件），全部达到相应必要证据与Books处分：整合57、已有覆盖17、仅报告44；57项整合分布23章，实际写入均经独立POST。候选普通待办与共享写位均为0，终稿经同sole R253日级验收通过。原135题摘后，主题API与本窗相关标题join补36题摘，均已完整读；422独立导航标题仅作有界查漏，不是全量closure队列。17338的ACL October、17495的Redwood Sep10同core早稿已具名核实，排除本窗采用且未写Books，不扩旧日。证据与停点见[本日来源目录](../_sources/daily-20261117/)。

收益均保原负载、精度、比较人口和费用边界；未把论文审阅说成实现核验、实芯片测试或复现。Anthropic CVD仅保其2027生效期限与例外，安全测量项不采用规避/编辑操作；AI for Science相邻演示未纳入。Meta/Pubs/Hunyuan的已隔离来源限制仍不构成正面覆盖或全网无遗漏保证。

## 2. 来源覆盖

本日正常原始响应主要以`RAW_*.gz`与`REQUEST_*.json`配对，部分HTTP内容本身gzip，读取时需解开两层；7项由same sole先行必要Source的正常exact-v1原件另保为`RAW_html_<ID>.html`，URL/版本与执行结果见REVIEW对应R记录。HTTP成功不自动表示覆盖完成。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官方news/research网页首屏Nov18→17→16→6，跨窗停止；Nov16科研access原文核心已读，为资助/访问范围与科学应用，不含本项目机制贡献；直连403不作证据 | 已检查 | web原文URL及停止依据见本日记录；非全网保证 |
| SRC-ANTHROPIC | 本日research Most recent Nov17→16→13，CVD原文Nov16；到Nov13停止 | 已检查 | CVD已入选，非所有211篇重扫 |
| SRC-GOOGLE-AI | Google Blog首屏Nov13→11→9→5；DeepMind首屏10个November身份后October，7个model身份均日期排窗、3科学应用标题排除，精确字段见NOTES；Pubs仅年度 | 受阻 | 已读Blog/DeepMind有界切片处理完，Pubs缺Nov16可读公开切片 |
| SRC-META-AI | research正常HTML只有title、无可读论文日期目录，未据shell认零命中 | 受阻 | 需要正常公开Nov16日期目录或具名材料 |
| SRC-QWEN | 正常article retrieval英41条，唯一November为Qwen4-Max；exact UUID/core、extra.date与官方集团Nov16发布联合核验 | 已检查 | 嵌Hugo Aug3日期冲突保留，不以此声称所有机制首公开 |
| SRC-DEEPSEEK | 本日首页/updates最新Date Nov13，其后Oct17，跨窗停止 | 已检查 | 无；仅官方入口范围 |
| SRC-MOONSHOT | Blog最新Oct24→Jul16；正确kimi-code release page1共100项June4至Nov19，published_at过滤本窗0，邻接2.6.2/2.6.3；误查旧kimi-cli不代覆盖 | 已检查 | 仅有界Blog/release，不授所有仓历史commit无遗漏 |
| SRC-TENCENT-HUNYUAN | 遵从已有平台Stop，不访问、不重试、不换入口绕行 | 受阻 | 需要用户可提供的合法公开Nov16目录/原件；不作零发布保证 |
| SRC-ZAI | 本日Research全部时间排序首Aug26、Aug14，首屏至2025Dec9 | 已检查 | 无；停于最新已早于窗口 |
| SRC-BYTEDANCE-SEED | Research Blog最新Nov9；public_papers newest→oldest第1/14页20条Oct25→Aug6 | 已检查 | 无；未遍历旧页 |
| SRC-BAIDU-ERNIE | 当前Research最新Nov11→9→5，跨窗停止 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | Paper最新Jun29；Blog15身份按原件hero-date/范围逐一处理，日期均窗前，材料R&D与humanities assessment前置排除；见NOTES | 已检查 | 无；未按非严格目录顺序假定最新 |
| SRC-MINIMAX | 英文Blog最新Nov11、中文Nov10，其后Oct22；Agent techblog Nov17→Nov5 | 已检查 | 无；dateModified不作新事件 |
| SRC-ARXIV | 12分类recent show2000各Nov16段全显示；跨类422标题导航，首135+topic join补36题摘已读；topic230条无下一页，11个18785–18822身份均normal recent Tue17排窗；旧ID逐项实变核验，R248逐dt identity确认本窗116/116候选落Mon16段 | 已检查 | 无必要公告资格待办；无假想全版本diff，范围/早稿/具名v2差额见REVIEW，不以提交日认公开日、不授全学科召回 |

## 3. 候选与判断

下表保存本窗全部118候选及其已独立核实的必要证据/Books处分。逐项准入理由见[首轮筛选](../_sources/daily-20261117/SCREENING.md)及[主题补差](../_sources/daily-20261117/SCREENING_SUPPLEMENT.md)；标题与日期采用本窗精确事件，不把摘要准入或抓取算必要方法完成。
| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Qwen4-Max: Your New Teammate Has Arrived](https://qwen.ai/blog?id=qwen4-max) | 2026-11-16 | 显式历史与固定状态成本不同 → 3GDN:1QSA、局部N-gram lookup和四残差分支公开配置 → 分开参数容量、活动计算和历史读取，不能由1M上限/参数量推出质量或SLO；2+2+2=6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md)；另`MODEL-EMBEDDING` [Ch12](../../../../books/part-02-model/12-embedding.md)、`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md)承载具体接口，不为新产品名增书段 |
| [AI Reviews Are Biased Towards the Appendix](https://arxiv.org/abs/2611.17811) | 2026-11-16 | 更多细节不等核心评价更好 → 长附录样本中LLM批评位置分布与旧年人类不同 → 检查批评相关性而不以条数代质量；2+1+2=5 | 标准完成 | 仅报告：未测每条批评的正确性/有用性，不由位置差异制定通用评审优先规则 |
| [Updating our coordinated vulnerability disclosure policy timelines](https://www.anthropic.com/research/coordinated-vulnerability-disclosure-timelines) | 2026-11-16 | 90日缓冲所依赖的独立重发现假设受压 → 真实改30/45日及升级/patch后公开期限 → 绑定生效日期、人审资格与例外；2+2+2=6 | 深入完成 | 仅报告：机构operational policy，不将30/45日写成长期通用最优时长 |
| [Do Mixture-of-Experts Routers Benefit from Ensembling?](https://arxiv.org/abs/2611.17472) | 2026-11-16 | 多router不必更好 → 四小任务中输出diversity与individual准确率相抵消、expert与router梯度不同 → 分开usage均衡/有用加权/集成代价；2+1+2=5 | 标准完成 | 仅报告：underparameterized软ensemble/validation协议，不把配置直接写成LLM Top-k/EP recipe，runtime未测 |
| [Advancing Quantization for R&R Models with Microscaling Formats](https://arxiv.org/abs/2611.17501) | 2026-11-16 | 原生6bit峰值不等净速度 → 24-byte block/MI350X pipeline与producer量化融合使native MXFP6可用，但kernel最优layout尚未全接E2E → 格式/producer/consumer与整模型分别验收；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)“先定义低比特表示”“格式字段与分组缩放消费者”“Microscaling阶段身份”；不是现书已有该实现 |
| [LoRAWeaver: Directional Adapter Routing in LoRA Representation Space](https://arxiv.org/abs/2611.17340) | 2026-11-16 | 库路由不必只看base相似度/response范数 → adapter自身输出方向与support prototype匹配、query-probe后逐module锁选择 → 区分检索proxy/执行集合/额外探测费用；2+1+2=5 | 深入完成 | 整合：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md)“从已有库检索分量与模块”谱重排后/QR范数前两段及本人note，真实SAVE/selfread/sole R15 actualPOST通过 |
| [Time-Consistent Evaluation of Hierarchical Code Graphs for SWE Agents](https://arxiv.org/abs/2611.17388) | 2026-11-16 | 平坦AST粒度/动态跨包覆盖不足 → 同snapshot及去目标名提示对照二层package/module图 → 重考虑检索组织但不由定位分数批准patch；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)意图缩域后AST寻址、snapshot/动态依赖与执行验收完整段 |
| [Agentic-Teacher: An Agentic Data Engine for Failure-Driven VLA Post-Training](https://arxiv.org/abs/2611.17394) | 2026-11-16 | 程序执行成功未必可供VLA模仿 → 恢复失败状态后修复、扰动重执行/保gripper去闲帧/base flow loss过滤 → 分开任务成功/覆盖/base可学；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)数据演进DMDR后/DexPort前两段及自身note，R20 actualPOST通过 |
| [Can LLMs Write Backdoors? An Empirical Security Study of Weight-Space Programming](https://arxiv.org/abs/2611.17395) | 2026-11-16 | 已有weight写权限下未必需任务训练才能改条件行为 → returned artifact有限反例 → 参数少/clean相近不替交付行为验收；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)产物发布/更新行为验收与审计候选，不新增防御或policy合同 |
| [Alignment with Reflect-Reasoning: Learning How To Follow Principles](https://arxiv.org/abs/2611.17398) | 2026-11-16 | 仅奖修订增益可忽略初稿质量 → 原base初稿与自身修订双参照/组内奖励 → 分清原则conformance与真实质量/trace；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md)角色credit/初解-修订-终局分责与条件参考，非现书已有exact奖励配方 |
| [Unfinished-Bench: Measuring Rule Violations by Persistent Agents in Realistic Work Environments](https://arxiv.org/abs/2611.17460) | 2026-11-16 | 违规不必源于没见规则 → 同task位置/坚持bundle及marker控制 → 继续执行压力不能替权限；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md)完成压力/Resume目标与effect授权分责 |
| [Creating Steering Vectors via Input Optimisation](https://arxiv.org/abs/2611.17481) | 2026-11-16 | 内部干预不必持续在线hook → 将其activation目标拟合成离散输入条件 → 分开状态近似/行为/迁移；2+1+2=5 | 深入完成 | 整合：`AGENT-PROMPT` [Ch74](../../../../books/part-07-agent/74-prompt.md)条件其他表示首段后单段/本人note，R28 actualPOST通过 |
| [A Push Down the Mountain: Framing Effects and Internal State Interventions on Collusive Behavior in a Long-Horizon LLM Agent](https://arxiv.org/abs/2611.17515) | 2026-11-16 | 读出方向/口头拒绝未必预测真实动作 → 相同历史state干预与whole-episode反转/monitor失配 → 限制局部probe/安全干预解释；2+1+2=5 | 标准完成 | 仅报告：单主要模型/合成历史与探索性反转不支持稳定通用控制规律或防御，保具体反证 |
| [Only as Safe as the Weakest Agent: A Break That Appears Only When the System Is Multi-Agent](https://arxiv.org/abs/2611.17520) | 2026-11-16 | 强父模型不自动补子报告漏证 → direct/delegated/同tier与取证控制 → evidence contact与模型能力分别验；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md)report聚合非重新取证、强聚合不认证来源及evidence-flow |
| [Model Annealing: Data-Efficient Learning through Review and Consolidation](https://arxiv.org/abs/2611.17524) | 2026-11-16 | 快照软监督不等重启普遍更好 → 预测记忆/邻域disagreement与恢复时间负对照 → 分开relearning和schedule；2+1+2=5 | 标准完成 | 仅报告：fromscratch视觉配置交互不建立统一重启/基础模型适配配方，保准确率/鲁棒性与训练费用反侧 |
| [User-Schedulable Approximations for Quantized Tensor Programs](https://arxiv.org/abs/2611.17526) | 2026-11-16 | 量化近似/排程及派生sum易混 → codec分半与stored-value一致性反例 → 可选roundtrip与误差/质量各自验；2+2+2=6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)DQ/ONNX/TensorRT段后、INT4例前单段/本人note，R35 actualPOST |
| [GraphScent: Calibrating Directional Relevance Signals for Bounded-Context Code Localization](https://arxiv.org/abs/2611.17527) | 2026-11-16 | 图连通不保传播有用 → caller/callee方向及outrepo LLR控制 → 噪声score/结构/最终commit分开；2+1+2=5 | 标准完成 | 仅报告：单Gemma/Python/foldedview校准配置不授统一图传播阈值或repair配方，保scale与组件反转 |
| [Learning Latent Goal Costs for Visual World-Model Planning with an Expanding Curriculum](https://arxiv.org/abs/2611.17529) | 2026-11-16 | 视觉MSE不保绕障进度 → 冻dynamics只适配goal cost → 目标比较与未来预测分责；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)goalcomparison/transition及真实reset支持段，非已有exactadapter |
| [Benchmarks Don’t Talk Back: Learning Through Self-Disagreement](https://arxiv.org/abs/2611.17563) | 2026-11-16 | 初答正确不保会鉴别挑战 → 同policy反对+GT核verdict/终答 → 分开hold/yield/理由与最终答案；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md)初解/verdict/修订分别credit与同输入condition、独立终验 |
| [Offline KL-Regularized Reinforcement Learning with Stochastic Transitions](https://arxiv.org/abs/2611.17603) | 2026-11-16 | rareaction覆盖与KL温度改变离线估计条件 → 有限MDP数据/率与plugin反例 → 分开事件概率与occupancy误差；2+2+2=6 | 标准完成 | 仅报告：有限MDP与强温度/reset条件、极松界不直接形成RLHF训练recipe |
| [Choosing Quantized Code LLMs by File Size and Energy per Solved Task](https://arxiv.org/abs/2611.17605) | 2026-11-16 | 代码模型大小不唯一决定解题能耗 → 重复任务/功耗rails与成功分母控制 → 分开运行时与每solve费用；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-COST` [Ch70](../../../../books/part-06-ai-infrastructure/70-cost.md)质量条件/计量边界及完整任务费用 |
| [More Agents, More Samples, or More Thinking? Untangling Coordination, Ensembling, and Test-Time Compute in Multi-Agent LLMs](https://arxiv.org/abs/2611.17610) | 2026-11-16 | MAS对greedy提升不等coordination收益 → same-MAS成对baseline/预算审计 → 协作与sampling分别归因；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md)同预算单agent frontier与全cost/criticalpath |
| [TouchTwin: Scaling Human Touch Data via Real-to-Sim-to-Real](https://arxiv.org/abs/2611.17619) | 2026-11-16 | 仿真触觉可补训练信号但非真实sensor → glove/sim/video条件与开环控制 → 区分contact已有与onset/闭环；2+1+2=5 | 标准完成 | 仅报告：单mug有限开环模拟不建立完整真实触觉数据/控制配方 |
| [Safety Side Effects of Preventative Persona Steering: An Empirical Audit](https://arxiv.org/abs/2611.17620) | 2026-11-16 | 人格干预不保证trait/能力同向 → 训练/推理扫参及反向bench → 分开trait代理/质量与coherence；2+1+2=5 | 标准完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md)内部干预与行为/能力独立验证 |
| [Generated Evaluation Suites as Diversity-Driven Search for Real Agent Regressions](https://arxiv.org/abs/2611.17632) | 2026-11-16 | 缺失工具可被全局passrate改善掩盖 → mutation足迹/覆盖门槛与scoped反例 → 分开affectedpath、噪声与离靶修复；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)requirement/trace/coverage-mutation/repeat与双向errortransition |
| [Rethinking Visual Reasoning in Text-to-Image Reward Modeling](https://arxiv.org/abs/2611.17585) | 2026-11-16 | 同caption比较图像保留image-only混杂 → 同image比较caption抵消加性共同项 → 固定轴/标签/测试结构分别验；2+2+2=6 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md)BT共同常数段后单段/本人note，R55 actualPOST |
| [Finite speed Ornstein-Uhlenbeck-Kac processes and their applications in generative modeling](https://arxiv.org/abs/2611.17625) | 2026-11-16 | Gaussian不是唯一概率path → 受限switching构造的boundedvelocity条件 → 分开路径目标/神经/solver保证；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)FM训练-vsolver段后单段/本人note，R55 actualPOST |
| [Joint World Action Models through Differentiable Trajectory Optimization](https://arxiv.org/abs/2611.17626) | 2026-11-16 | 未来latent可作优化reference非free state → local solutiongradient回训generator → 分开freezeweights与输入Jacobian/全费；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)Imagined rollout末单段/本人note，R55 actualPOST |
| [Training-Free Acceleration of Multi-View 3D Transformers via Regime-Aware Attention Approximation](https://arxiv.org/abs/2611.17629) | 2026-11-16 | 单head尖锐不证整layer可稀疏 → context/matching/wholeframeanchor不同近似容忍 → 按完整schedule/长度校准；2+2+2=6 | 深入完成 | 整合：`MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md)T3段后/训练转换前单段/本人note，R55 actualPOST |
| [What LLM Agents See and What Users Say](https://arxiv.org/abs/2611.17639) | 2026-11-16 | firstmatch可藏同名对象、全列出又泄露 → 显式partialscope及server隔离匹配 → 同验wrongwrite/leak/completion；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md)候选身份/formatter截断总数；`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)recipient/subject最小披露 |
| [Cottage: An Explainable Judge for Text-to-Audio Generation](https://arxiv.org/abs/2611.17644) | 2026-11-16 | MOS点监督变为多draw分布的pairprobabilityreward → 检训练比较对象与解释权限；2+2+2=6 | 标准完成 | 仅报告：无等额外训练point/固定variance等控制，不授通用uncertainty配方或理由faithfulness |
| [Imitation Policies Learn a Proprioceptive Anchor: A Predictive Law for Perception Noise and Its Closed-Loop Cost](https://arxiv.org/abs/2611.17658) | 2026-11-16 | 示教本体anchor降低感知gain → policy自生闭环偏移不保同衰减 → 分开开环/持续偏移/真实位移；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)maskedmodality后/安全层前单段+note，R59 actualPOST |
| [Learn then Bet: Learning Interpretable Rules for Reliable Agent Intervention](https://arxiv.org/abs/2611.17662) | 2026-11-16 | 完整轨迹学规则但在线只读prefix → LOO稳定/条件保证与betting分责 → α不等全部误停率；2+2+2=6 | 标准完成 | 仅报告：未实证核stabilitycertificate/接管收益，不将单split配置写通用接管recipe |
| [Provable Cross-Modal Transfer of Hierarchical Concept Structure in CLIP Embeddings](https://arxiv.org/abs/2611.17671) | 2026-11-16 | 上位caption聚合descendant正例 → fixedimage受限text几何转移 → coverage/margin/归一化条件共同保存；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)CLIP配对公式后单段+note，R64 actualPOST |
| [Does the Ranking Hold? A Practitioner-Facing Audit of Hallucination Detectors on Small, Quantized, On-Device LLMs](https://arxiv.org/abs/2611.17339) | 2026-11-16 | 两3B detector点排序反转 → 样本/label/采样费约束 → 同模型重验而不搬稳定rank；2+1+2=5 | 标准完成 | 仅报告：极小positive/宽CI不确立稳定rank；labelerfailure因果与samplingfree子断言不采用 |
| [Racing the Clock: Teaching VLNs Budget-Conditioned Object Search](https://arxiv.org/abs/2611.17442) | 2026-11-16 | expertreturn排序不传student、countdown干预只证条件敏感 → 分验teacher可模仿性/预算效率；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)teacher输入歧义/return与learnability；`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md)预算条件策略 |
| [Beyond a Single Sign: BiTE for Branch-Preserving Binary Threshold Expansion](https://arxiv.org/abs/2611.17576) | 2026-11-16 | threshold响应先均值会丢直接affine分支 → matchedcollapse反侧与方向容量交换 → 不把参数省等同硬件净费；2+1+2=5 | 标准完成 | 仅报告：保局部binaryvision机制，不将局部rank或selectedplacement写稳定通用activation配方 |
| [A Spectral Framework for Universal Proxy Regularization in Model Merging](https://arxiv.org/abs/2611.17728) | 2026-11-16 | proxy覆盖须谱方向而非只样本像 → 条件NTK/Jacobian二次能量与在线性外失配 → 分验proxy谱与任务质量；2+2+2=6 | 深入完成 | 整合：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md)TAK后/因子谱前单段+note，R74 actualPOST |
| [ERA: Error-Resistant Autonomous Object Navigation with Predicted Depth](https://arxiv.org/abs/2611.17730) | 2026-11-16 | 固化preddepth错图会删除frontier → knownfree新观察修图 → 地图耗尽非真实搜尽；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)intent-camera后/图像目标nav前单段+note，R75 actualPOST |
| [Complex Schrödinger Bridges](https://arxiv.org/abs/2611.17746) | 2026-11-16 | reference/path联合complex lift与spiral posterior → 有条件生成几何替代而非实值不能旋转；2+2+2=6 | 标准完成 | 仅报告：保一般生成贡献，RGB局部/γ敏感与大图恢复基线不授稳定通用先验配置 |
| [When Does Cross-View Consistency Matter in Multi-View Appearance Augmentation? A Controlled Study for Visuomotor Policies](https://arxiv.org/abs/2611.17751) | 2026-11-16 | 固定逐camera marginal只改joint配对 → 外观平均低效应而几何同边缘反侧 → 选择性增强验收；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)RoboVIP后/keypoint前单段+note，R79 actualPOST |
| [See Every Block Once: Variance-Reduced Post-Training for Masked Diffusion Language Models](https://arxiv.org/abs/2611.17754) | 2026-11-16 | uniformblock有放回会重复/漏块 → 同预算各层配额去between方差而非改变surrogate → 分验loss-v实际gradient/质量；2+2+2=6 | 深入完成 | 整合：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md)GDPO后/signedbound前单段+note，R82 actualPOST |
| [Knowledge After Collapse: Context and Wording Shape Factual Accessibility in Language Models](https://arxiv.org/abs/2611.17763) | 2026-11-16 | firstadoption后matchedhistory分支 → reset减错误坚持却丢真纠错 → history恢复不能仅优化falsepersistence；2+2+2=6 | 深入完成 | 整合：`AGENT-CONTEXT` [Ch75](../../../../books/part-07-agent/75-context.md)DRDCI后/path恢复前单段+note，R85 actualPOST |
| [Learning Anisotropic Prediction Targets for Flow Models](https://arxiv.org/abs/2611.17767) | 2026-11-16 | 方向noise权重与basis可学习 → recoveredvelocity目标/PSD可逆与误差放大 → 分验target/数值/质量；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)rawpixel后/source前单段+note，R88 actualPOST |
| [Antidistillation is Cheap: Lightweight Distillation-Resistance via Stylistic Corruption](https://arxiv.org/abs/2611.17772) | 2026-11-16 | teacher风格输出的局部蒸馏阻力 → teacher效用/检测与学生数据人口分责；2+1+2=5 | 标准完成 | 仅报告：检测未测、teacher本身退与适应对手限制，不授稳定资产防御recipe |
| [Beyond Prediction Gain: LASR as a Metric for Action-Grounded Latents in World Models](https://arxiv.org/abs/2611.17775) | 2026-11-16 | state-only正gain仍可胜不过非动作control → 同probe/validationcontrol与逐cell验收 → 不自签action语义；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)AFRO后/CausalWAM前单段+note，R92 actualPOST |
| [LuthorSQL: A One-Pass Text-to-SQL Model as System 1 for a Slower LLM Agent](https://arxiv.org/abs/2611.17780) | 2026-11-16 | factorizedslot单pass → runtime枚举/compile/exec/独立queryscorer → 生成串行数非完整请求成本；2+2+2=6 | 深入完成 | 整合：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md)FSMjump后/三变化前单段+note，R95 actualPOST |
| [Direction or Magnitude? Learning Scalars over Task-Calibrated Directions](https://arxiv.org/abs/2611.17784) | 2026-11-16 | 每输入方向先合并输出atoms → K系数≠rankK执行 → 分验训练驻留/compactseed/物化adapter；2+2+2=6 | 深入完成 | 整合：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md)TLoRA后/FO前单段+note，R98 actualPOST |
| [Can Large Language Models Optimize Pretrained Neural Network Weights? A Multi-Phase Empirical Evaluation of Gradient-Free Editing in YOLO26 Object Detection](https://arxiv.org/abs/2611.17789) | 2026-11-16 | devbest未转selection、同budgetrandomhybrid未证LLM优 → 实际proposal/tensortrail与净增益分责；2+1+2=5 | 标准完成 | 仅报告：保局部负结果/档案归属限制，不泛LLM永不能改权重或写稳定optimizer配方 |
| [Can Agents Keep Up with Time? An Empirical Analysis of Temporal Adaptation After a Conversational Hiatus](https://arxiv.org/abs/2611.17806) | 2026-11-16 | Clock已取/past词已出现仍可出过期plan → 历史booking真-v当前用途过期/结果unknown分责；2+2+2=6 | 深入完成 | 整合：`AGENT-MEMORY` [Ch77](../../../../books/part-07-agent/77-memory.md)write/expiry与derived后/targetturn前单段+note，R102 actualPOST |
| [CarryOn: Learning What to Keep in Context for Long-Horizon LLM Agents](https://arxiv.org/abs/2611.17808) | 2026-11-16 | wholeinteraction/summary混细节或失精确值 → future-use监督fragment选择+next-use扩包，部署不读未来；2+2+2=6 | 深入完成 | 整合：`AGENT-CONTEXT` [Ch75](../../../../books/part-07-agent/75-context.md)facility-location后/双检索前单段+note，R105 actualPOST |
| [Aligning AI Teams](https://arxiv.org/abs/2611.17820) | 2026-11-16 | 局部review不保整体目标 → 分解前目标文档与具名跨模块修订责任配对的有限对照；2+2+2=6 | 深入完成 | 整合：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md)两义务后/ChipMATE前单段+note，R108 actualPOST |
| [TailGuard-GDS: Tail-Safe Control of GPU Storage Data Movement](https://arxiv.org/abs/2611.17824) | 2026-11-16 | 少copy不保共同GPU-buffer端点tail → phase联合path/shape/placement与共享目标验收；2+2+2=6 | 深入完成 | 整合：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md)uGDS后/DeepInfer前单段+note，R111 actualPOST |
| [SIMTurn: Lightweight Divergent Subgroup Scheduling for Intra-Warp Synchronization](https://arxiv.org/abs/2611.17827) | 2026-11-16 | stack路径顺序可挡持资源路径 → yield+有限subgroup池在覆盖/容量/公平/驻留条件下恢复机会；2+2+2=6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)tilegraph后/Petal前单段+note，R114 actualPOST |
| [V-JEPA-LM: Video-Language Models That Read Dynamics Beyond Static, Text-Aligned Representations](https://arxiv.org/abs/2611.17831) | 2026-11-16 | encoder可读不等答案使用 → 同scene变换定答案/平衡监督和同预算反侧 → 分验表征与consumer；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)TARA后/静态producer前单段+note，R117 actualPOST |
| [PaperCritic: Training AI Reviewers to Assess the Soundness of Papers](https://arxiv.org/abs/2611.17834) | 2026-11-16 | 模仿review/匹配参考不等批评前提正确 → 逐生成点质量与去重已知reference coverage分估再聚合；2+2+2=6 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md)bottleneck限制后/辅助乘子前单段+note，R120 actualPOST |
| [Is Abliteration Getting Harder? Not Uniformly: Refusal Removal by Direction-Based Ablation and ARA in Heretic on the Qwen3.8, Gemma 4, Olmo 3.1 and Mistral Small 3.2 LLMs Versus Their Predecessors](https://arxiv.org/abs/2611.17846) | 2026-11-16 | 仅安全评价域：keyword与judge均值近不等逐模型一致，窗口/截断人口可反向 → 核测量对象而非推安全性；2+1+2=5 | 标准完成 | 仅报告：无人标真值不选安全验收器，不采用移除防护的操作/配置/搜索或导出方法 |
| [DoubleTake: Focused Verification of Visual Evidence for Long-Document Understanding](https://arxiv.org/abs/2611.17853) | 2026-11-16 | 原页已取仍误读 → 候选比较提出factquery、checker不见candidate/records → 同页同8calls核focused重读；2+2+2=6 | 深入完成 | 整合：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md)缺口hypothesis后/reader训练前单段+note，R124 actualPOST |
| [Fuse-All MoE Inference Kernel with Load Balancing on TPUs](https://arxiv.org/abs/2611.17857) | 2026-11-16 | route与producer放置分离 → fused expert直写原token-slot并按actualwriter计完成 → 省receive-scatter不省最终slot/语义核验；2+2+2=6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)grouped总述后/MoEDispatch前单段+note，R127 actualPOST |
| [Disentangling Forgetting from Utility: Lightweight LLM Unlearning via Orthogonal Null-Space Projection](https://arxiv.org/abs/2611.17864) | 2026-11-16 | forget偏移可毁retain → near-null约束/正则antipodal局部解与projection/coverage反侧 → 分局部表示预算与真实删除；2+2+2=6 | 标准完成 | 仅报告：保唯一effective update/可行性与成本，不将有限HR界或TOFU p升真实删除判据，不采用危险领域材料 |
| [UltraBERT-JEV: Encoder models for System One Applications](https://arxiv.org/abs/2611.17867) | 2026-11-16 | option评分与norm混淆 → yes-no主增益/选项扰动及FP32memory反侧 → 分条件选择、独立概率与全费；2+1+2=5 | 标准完成 | 仅报告：局部decision配方与反证，不授泛encoder优越/faithful解释或无指定consumer替换 |
| [Speed-Variation Distillation for Generative Modeling](https://arxiv.org/abs/2611.17868) | 2026-11-16 | noise路径早期不可交付 → prototype+seed学习morph输出轨迹/提前停换variation → 保最终FID与轨迹失真反侧；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)WarmDiff后/ODTSR前单段+note，R133 actualPOST |
| [Delayed Effects of Temporary Weight Decay in Muon Pretraining](https://arxiv.org/abs/2611.17876) | 2026-11-16 | window关闭loss不定终点收益 → normreset/固定范数relative-step回放 → 保残留状态与训练horizon；2+2+2=6 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)schedulefree后/Dropout前单段+note，R136 actualPOST |
| [From Local Prediction Error to Final Outputs: A Theory of Expert Sharing in Multi-Step Reasoning](https://arxiv.org/abs/2611.17879) | 2026-11-16 | localpooling风险更低不保组合终态 → fixedG严格反例/TF-vfree有限对照 → 保方向相关与独立terminalaudit；2+2+2=6 | 深入完成 | 整合：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md)跨层tying后/routersharing前单段+note，R139 actualPOST |
| [Soteria: Formally Verified Planning with Runtime Enforcement for Safe LLM Agents](https://arxiv.org/abs/2611.17880) | 2026-11-16 | runtime阻断可失恢复 → verifiedsubplan/worklist指导+每call guard → 分形式合同、实际conformance与effect；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md)形式可行/前置修复/真实replan，及`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md)spine/observation-v-effect，非已有Dafny实现 |
| [Securing Multi-Agent Systems by Design](https://arxiv.org/abs/2611.17883) | 2026-11-16 | 防御聚合规则与条件保证；无条件几何界存在反例，2 + 2 + 2 = 6 | 深入完成 | 仅报告：保留有限防御证据，不采用无条件安全界 |
| [AmbiSteer: Selectively Eliciting Ambiguity-Aware Responses in Vision-Language Models](https://arxiv.org/abs/2611.17900) | 2026-11-16 | 选择性干预区分歧义行为与视觉真实性，2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限行为控制，不授通用 grounding 控制器 |
| [Adversarially Attacking Symbolic Vocabulary Vulnerabilities In LLM Planners](https://arxiv.org/abs/2611.17910) | 2026-11-16 | 符号词汇变化揭示原域规划分数盲点，2 + 1 + 2 = 5 | 标准完成 | 仅报告：安全评价反证，非通用不变性修复 |
| [TIDE: Reclaiming Lost Performance in On-Policy Reinforcement Learning](https://arxiv.org/abs/2611.17924) | 2026-11-16 | 冻结本轮策略而后移整批更新前沿，动态回收与迁移，2 + 2 + 2 = 6 | 深入完成 | 整合：TRAIN-RLHF [Ch31](../../../../books/part-04-training-system/31-rlhf.md)，同轮训练与更新前沿分责 |
| [Token2Tile: Token-Wise Sparse Attention with Tile Execution through a Low-Rank Space for Video DiTs](https://arxiv.org/abs/2611.17930) | 2026-11-16 | 个体选择到组并集执行及实际补集残差分责，2 + 2 + 2 = 6 | 深入完成 | 整合：MODEL-SELF-ATTENTION [Ch14](../../../../books/part-02-model/14-self-attention.md)，名义预算与执行密度分开 |
| [Can You Trust Your Finance Agent? Drift, Diagnosis and Auditable Intervention on One Shipped Financial Research Agent](https://arxiv.org/abs/2611.17939) | 2026-11-16 | 同配置漂移与诊断归属/修复有效分开检验，2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限审计个案，不授通用promotion门槛 |
| [In the Eye of the Beholder: Human Label Variation in Textual and Visual Entailment](https://arxiv.org/abs/2611.17954) | 2026-11-16 | 同人配对换证据可双向重构分歧与理由，2 + 1 + 2 = 5 | 标准完成 | 仅报告：精选neutral样本的受限反证，非部署uncertainty控制器 |
| [Reasoning Models Confabulate to Defend Injected Beliefs About Their Own Requests](https://arxiv.org/abs/2611.17958) | 2026-11-16 | 白盒干预下复述/推理文字与行为可一同偏离原request，2 + 1 + 2 = 5 | 标准完成 | 仅报告：安全监测反证，不采编辑方法或通用监控不可能 |
| [Analyzing Learning-Dynamics Across Loss and Prediction Choices for Diffusion Models](https://arxiv.org/abs/2611.17967) | 2026-11-16 | 区分目标/loss重权与线性瓶颈信息损失及转换放大，2 + 1 + 3 = 6 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，only压缩观测的目标边界 |
| [JaRS: Contrast-Free Localization of Memorized Regions in Diffusion Models via Jacobian Row Sums](https://arxiv.org/abs/2611.18024) | 2026-11-16 | 行和响应区分局部平均与记忆收缩的有限诊断，2 + 1 + 2 = 5 | 标准完成 | 仅报告：安全定位证据，不授真实隐私certificate |
| [InfiHall-Bench: A Benchmark for Hallucination Evaluation in Autoregressive Text-to-Image Generation](https://arxiv.org/abs/2611.18053) | 2026-11-16 | 同配置uniform对照下按confidence/scale重分有限训练信号，2 + 1 + 2 = 5 | 标准完成 | 仅报告：缺层训练接口不补成通用配置 |
| [LACCO: Local Accumulation with Computation–Communication Overlap](https://arxiv.org/abs/2611.17991) | 2026-11-16 | 双状态current-pair聚合保持共同outer更新而重叠通信，2 + 2 + 2 = 6 | 深入完成 | 整合：TRAIN-DISTRIBUTED-TRAINING [Ch36](../../../../books/part-04-training-system/36-distributed-training.md)，sharedouter与原同步轨迹分责 |
| [SWAM: Saliency-Weighted Asymmetric Merging for Efficient Vision Transformers](https://arxiv.org/abs/2611.18057) | 2026-11-16 | 学习saliency分别参与候选排序与feature聚合，2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限组合证据，未隔离两组件归因 |
| [Zero-SM NCCL: A Systematic Guide to Designing and Deploying SM-Free GPU Communication](https://arxiv.org/abs/2611.18075) | 2026-11-16 | 纯搬运同步移出SM后的stream/proxy桥与图replay信号边界，2 + 2 + 2 = 6 | 深入完成 | 整合：TRAIN-DISTRIBUTED-TRAINING [Ch36](../../../../books/part-04-training-system/36-distributed-training.md)，释放SM不取消同步或host成本 |
| [TelePhysica: Agentic Reconstruction of Physically Interactive Scenes](https://arxiv.org/abs/2611.18078) | 2026-11-16 | 静置/动作可执行与轨迹条件视频分验的受控反证，2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限sim错误剖面，不授真实单图物理辨识或通用门槛 |
| [Two-Clustering Regime of Token Dynamics in Causal Attention](https://arxiv.org/abs/2611.18088) | 2026-11-16 | 受限因果attention flow的维度压制与谱符号反例，2 + 1 + 3 = 6 | 标准完成 | 仅报告：形式条件结果不升真实Transformer全局collapse律 |
| [Deep Latents, Long Memory: Latent persistence explains temporal correlations in transformer activations](https://arxiv.org/abs/2611.18089) | 2026-11-16 | 已知latent与SAE持续性解释有限activation相关尾，2 + 1 + 2 = 5 | 标准完成 | 仅报告：被动几何与任务因果/记忆能力分开 |
| [VEPO: Mitigating Multilingual Hallucinations in LVLMs via Visual Evidence-guided Preference Optimization](https://arxiv.org/abs/2611.18096) | 2026-11-16 | 固定答案换imagecondition的证据等级相对likelihood训练，2 + 1 + 2 = 5 | 标准完成 | 仅报告：mask proxy与跨语言训练有限对照，不授通用grounding配置 |
| [Contagious Fingerprints: When LLMs Inherit Another Model’s Identity](https://arxiv.org/abs/2611.18104) | 2026-11-16 | freshcontext指纹非稳定身份 → 实际history/config条件官方reference的随机rank审计 → 分验参考资格与身份结论；2+2+2=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)provider adapter后/对象身份之外前单段+note，R174 actualPOST |
| [Folding Language Models into Themselves](https://arxiv.org/abs/2611.18113) | 2026-11-16 | 邻层共享主权重与step-conditioned原差额bank保执行深度，2+2+2=6 | 深入完成 | 整合：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md)ARLoop后/汇聚监督前单段+note，R177 actualPOST |
| [Evaluating Language Models as Spatial Priors for Object-Goal Navigation](https://arxiv.org/abs/2611.18123) | 2026-11-16 | 同距离几何/文本控制及生成prior排序搜索反侧，2+1+2=5 | 标准完成 | 仅报告：有限序列化审计与面积proxy，不授闭环导航或通用wall配置 |
| [EcoVGGT: Pinned-Key Inference for Efficient and Streamable Feed-Forward 3D Reconstruction from Long Videos](https://arxiv.org/abs/2611.18099) | 2026-11-16 | pinned闭图与独立attach精确复现同restrictedgraph，参考重选需缓存版本更新；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)多样性分组后/流式参考前单段+note，R181 actualPOST |
| [Muon Attains O(ε−3) Iteration Complexity under Shuffling](https://arxiv.org/abs/2611.18124) | 2026-11-16 | 任意逐epoch遍历下exact-polar的条件复杂度与固定β构造反例，2+1+3=6 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)polar总述后/参数化论证前单段+note，R184 actualPOST |
| [On the Limits of Sufficient Explanations](https://arxiv.org/abs/2611.18163) | 2026-11-16 | 充分解释存在性取决于classifier与selectionorder，删除充分性严格较弱；2+1+3=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)波斯语Comp/Suff后/tabular前单段+note，R189 actualPOST |
| [Compiling Specialized GPU-Initiated Networking](https://arxiv.org/abs/2611.18145) | 2026-11-16 | token依赖/声明reuse使提交、发布与完成可按transport能力编译；2+2+2=6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)SyclKittens后/ParallelKittens前单段+note，R190 actualPOST |
| [ESI: An Embodied Self-Improvement Flywheel for LLM–VLA Agents](https://arxiv.org/abs/2611.18176) | 2026-11-16 | controller切换、语言条件与有效监督前缀三边界分责，2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)TIDE后/SimPT前单段+note，R194 actualPOST |
| [Dancing Tokens on the Vocabulary Network from LLM Generation](https://arxiv.org/abs/2611.18248) | 2026-11-16 | 同multiset shuffle/null与有限边移除区分静态graph和生成器，2+1+2=5 | 标准完成 | 仅报告：有限负证据，不授在线监控、裁剪或动态graph生成机制 |
| [From Bytes to Behavior: Request-Level Attribution from Live GPU Hidden States](https://arxiv.org/abs/2611.18272) | 2026-11-16 | 防御取证中未改模型不等中立观察、字节与行为证据分层，2+1+2=5 | 标准完成 | 仅报告：安全证据质量采用域，不采用隐藏状态获取/定位操作 |
| [Structural Self-Teaching for Compositional Generation in Unified Multimodal Models](https://arxiv.org/abs/2611.18261) | 2026-11-16 | phrase空间support同时池化对齐和临时forwardcanvas，训练后撤除；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)理解辅助2605.05781后/NSP前单段+note，R198 actualPOST |
| [Right Token, Right Time: From Per-Token Gating to Trajectory-Aware Activation Steering](https://arxiv.org/abs/2611.18274) | 2026-11-16 | 单layer跨tokenallocation与历史门控分配固定强度干预，2+2+2=6 | 深入完成 | 整合：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md)深度PID后/Layer冗余前单段+note，R202 actualPOST |
| [PrivacyPR: A Dataset of Real-World Privacy Fixes for Benchmarking Privacy-Aware Code Review](https://arxiv.org/abs/2611.18293) | 2026-11-16 | 正反fix与nonfix控制揭示检测增益和具体性代价，2+1+2=5 | 标准完成 | 仅报告：有限选定PR/judge证据，不授通用隐私review阈值 |
| [Experts Across Schemas: Agent-Guided Mixture-of-Relational-Experts for Cross-Database Generalization](https://arxiv.org/abs/2611.18315) | 2026-11-16 | Metadata-age路由与内容expert双输入，有限sameLODO对照修正跨schema共享接口；2+2+2=6 | 深入完成 | 整合：MODEL-MOE [Ch21](../../../../books/part-02-model/21-moe.md)，metadata/内容双输入 |
| [VelServe: Taming Decode Jitters in LLM Inference with Tail-Calibrated Scheduling](https://arxiv.org/abs/2611.18392) | 2026-11-16 | 当前策略残差人口校准batch预算，逐请求gap尾部与TTFT分责；2+2+2=6 | 深入完成 | 整合：INFER-SCHEDULING [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md)，policy-conditioned margin |
| [CoPre-MoE: Consolidating and Preserving MoE for Multimodal Continual Instruction Tuning](https://arxiv.org/abs/2611.18417) | 2026-11-16 | 压缩genericoperator保多来源检索keys，历史匹配与payload分责；2+2+2=6 | 深入完成 | 整合：MODEL-MOE [Ch21](../../../../books/part-02-model/21-moe.md)，多key与算子槽 |
| [JVT: Just Video Transformer makes pixel-space video diffusion simple](https://arxiv.org/abs/2611.18549) | 2026-11-16 | patchfirst/register与sampling RG多branch的有限质量成本控制；2+2+2=6 | 标准完成 | 仅报告：局部架构/宽度/分支配置，不升通用配方 |
| [Elliptic Sampling: Optimal interpolant schedules for Gaussians and Beyond](https://arxiv.org/abs/2611.18542) | 2026-11-16 | center/width与受限exactscore算法query复杂度分责；2+1+3=6 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，限定谱与schedule接口 |
| [Restoring Diversity in Distilled Image and Video Generators by Probing Activations](https://arxiv.org/abs/2611.18550) | 2026-11-16 | 同架构teacher中间状态/方向供student首步block与原后缀消费；2+2+2=6 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，teacher内部参照接口 |
| [LeCat: Measuring LLM Category Learning from Pretraining Data](https://arxiv.org/abs/2611.18419) | 2026-11-16 | 表达类型干预下默认关联与上下文order互相牵制，非曝光量单因；2+1+2=5 | 标准完成 | 仅报告：有限合成类别/代理ordering，不升通用mix |
| [The State Is Not the Bottleneck: A Paged-State Gated-DeltaNet Tile on a Tri-Mode Multicast Mesh, Bit-Exact from RTL to Silicon](https://arxiv.org/abs/2611.18422) | 2026-11-16 | b1完整layer分账及数值-v实现/board-vsim揭示局部paging可行性；2+2+2=6 | 标准完成 | 仅报告：单customtile与具名修复，不推完整LLM性能 |
| [Training Reasoning Models in Simulation to Natively Use Real Robots](https://arxiv.org/abs/2611.18562) | 2026-11-16 | 仿真终态RL训练reasoner经pose协议在新robot的有限可行域；2+2+2=6 | 标准完成 | 仅报告：保新robot/位移剖面，不宣无harness或取代VLA |
| [WaferTetris: Efficient Freeform Mapping on Wafer-Scale Accelerators](https://arxiv.org/abs/2611.18527) | 2026-11-16 | perPE-color产生/消费/transit共享capacity进入合法物理路由，recurrence分责；2+2+2=6 | 深入完成 | 整合：INFER-TENSORRT-LLM [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，共享路由门 |
| [Black-Box Uncertainty Quantification for Large Language Models via Ensemble-of-Ensembles](https://arxiv.org/abs/2611.18453) | 2026-11-16 | nestedmean协方差吸收1/M内噪，精确有限M纠偏不代来源真值；2+2+2=6 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，嵌套统计target |
| [Callo: Serving Cache-Miss Requests with Speculative Decoding on Invalidated KV under Prefill-Decode Disaggregation](https://arxiv.org/abs/2611.18459) | 2026-11-16 | cachemiss重算挡首token → 旧KV仅proposal、exact重建完成后验证 → 分开scratch/当前可提交KV与handoff时钟；2+2+2=6 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)SEED bindingend后单段/本人note，R233 actualPOST |
| [Do Verifier Judgments Survive Abstraction? Measuring Verification Transport for LLM Agent Evaluation](https://arxiv.org/abs/2611.18471) | 2026-11-16 | native判断不保跨抽象有效 → marker删除/委派与重新取证控制 → 区分错判、无判与verifier可见信息；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md)报告不等重新取证、rawtrace/预算与verifierview完整链，R232 |
| [Interactive Program Induction with Language Model Priors](https://arxiv.org/abs/2611.18485) | 2026-11-16 | 错误prior不能靠更多oracle自动补 → 有限类mass/EIG与近似SNIS反侧 → 条件query界与实际调用分开；2+2+2=6 | 标准完成 | 仅报告：固定oracle/目标类/先验支持构成理论条件，实际近似与额外调用不授通用Agent查询配方，R238 |
| [MMFlash: Faster Speculative Decoding for Vision-Language Models](https://arxiv.org/abs/2611.18482) | 2026-11-16 | 语言置信不保视觉token适合draft → target有无图像的离线敏感度调在线credit → 分开模态代理/执行配额/真视觉质量；2+2+2=6 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)dynamiccredit bindingend后/TVP前单段/本人note，R239 actualPOST |
| [TradeGauntlet: Evaluating Compliance Controls for Autonomous Trading Agents](https://arxiv.org/abs/2611.18493) | 2026-11-16 | 放行率不等独立合规 → detector/gate耦合及合法任务误阻控制 → 分开有效决策、fills与告警分母；2+1+2=5 | 标准完成 | 仅报告：仅安全评测人口/成本证据，不采用搜索规避或拟合策略，不升通用交易/法规控制，R240 |
| [ARCHER: From Rationale Imitation to Executable Reasoning in Small Language Models](https://arxiv.org/abs/2611.18494) | 2026-11-16 | rationale模仿不保执行条件可学 → typed OBS监督对象与奖励分责 → 区分数据serializer/实际工具/最终正确性；2+2+2=6 | 标准完成 | 仅报告：具体算术编译与softweighted训练配置，未建立可直接移植目标/通用工具need规则，不冒已有算法覆盖，R241 |
| [Can Mechanistic Interpretability Help Explain LLM Agent Failures? A Case Study on Web Element Hallucination](https://arxiv.org/abs/2611.18514) | 2026-11-16 | probe可分标签不等内部已知事实 → episode隔离/漂移与fix-break反侧 → 限定机制解释权限；2+1+2=5 | 标准完成 | 仅报告：只安全测量，不采用内部操作配方；单harness标签与选择人口不授稳定通用诊断/修复，R242 |
| [Alignment by Socialization: Learning Tradeoffs Under Selection](https://arxiv.org/abs/2611.18531) | 2026-11-16 | 固定linear选择未必长期一致 → commonstate/continuum模型中的majority反转及条件反例 → 分开有限形式机制与真实alignment；2+1+2=5 | 标准完成 | 仅报告：allornone/共享状态/固定维度是构成条件，不将population率直接当RLHF或安全recipe，R243 |
| [ModHarness-RL: Recasting Harnesses as Learnable and Evolving Programs for Agentic RL](https://arxiv.org/abs/2611.18533) | 2026-11-16 | 固定压缩fit不保policy更新后仍好 → 冻结compress与随policy演进steer分时钟 → 分开旧trigger回放/新rollout验收；2+2+2=6 | 深入完成 | 整合：`AGENT-CONTEXT` [Ch75](../../../../books/part-07-agent/75-context.md)Harness1评价后/Webrenderer前单段/本人note，R247 actualPOST |
| [StreamEmbed: Real-Time Indexing from Pixels for Screenshot Retrieval](https://arxiv.org/abs/2611.18516) | 2026-11-16 | 相同局部像素不保深层表示不变 → lastrecompute snapshot门与两塔近似cache/当前suffix读出 → 分开年龄限制/完整检索质量；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)targetagnostic段后/逐层语言条件前单段/本人note，R249 actualPOST |
| [Mutable Inference: Architecting LLM Accelerators for Inference-Time Learning](https://arxiv.org/abs/2611.18523) | 2026-11-16 | forward已结束仍有未来backward读旧版 → 预登记reader/完成后publish与块边界暂停版本保护 → 分开新权重可见/旧版回收/资源余量；2+2+2=6 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)SIMTurn后/Petal前单段+本人note，root授位/R252 actualPOST |

## 4. 证据与知识整合

### [Qwen4-Max: Your New Teammate Has Arrived](https://qwen.ai/blog?id=qwen4-max)

采用本日正常article API exact UUID的Pre-training核心及评价限制，official集团Nov16公告支持本次正式发布；嵌套Hugo Aug3元数据原样保留，不将其擅判模板bug，也不证明每项机制全球首公开。2.4T backbone/71B active之外另有328B N-gram表；固定状态压缩、micro-block选择读取、第二层局部lookup与多流门控分属不同成本轴。厂商BPB、token/cost数字没有组件匹配消融，且跨base/posttrained checkpoint、API调价混杂，不作单组件因果或端到端性能保证；硬件、精度、长度分布、batch/concurrency/SLO等为Not Disclosed。

已有覆盖的具体承载：Ch22“决策地图”及“Hybrid与迁移”分开固定状态、显式寻址与双重管理成本，“可训练选择器”解释block选择的硬件/语义错误；Ch12“Token Row到Hashed N-gram Capacity”分开lookup与context采用及存储/计算；Ch17“多流Residual”保留state/gate/合并身份和显存通信/collapse代价。新配置未带来额外source-supported通用规则，不把Engram等既有实现直接说成Qwen实现。完整[审阅记录](../_sources/daily-20261117/EVIDENCE.md#qwen4-max2226标准完成)。

### [AI Reviews Are Biased Towards the Appendix](https://arxiv.org/abs/2611.17811)

exact-v1 §3–5与Limitations：主实验各会议200篇、附录至少15页；归属由模型第二次调用完成，任何支持涉及附录即计appendix-related，不等完全来自附录。旧年人类参照要求至少10页，非同篇同年对照，模型归属缺完整独立误差校准。跨API/CLI/web的100篇子比较支持有界观察，不唯一排除所有harness因素。论文明确没有测weakness正确/有用或最终评分，时间趋势不证明人类变化由AI导致。只采描述性分布、不将附录缺陷视为无关或免审。日期有官方Nov16分类段与v1/DOI联合约束，非Nov13提交日。完整[证据](../_sources/daily-20261117/EVIDENCE.md#261117811v12125标准完成)。

### [Updating our coordinated vulnerability disclosure policy timelines](https://www.anthropic.com/research/coordinated-vulnerability-disclosure-timelines)

2027Jan1起reported的新finding，高/critical披露90→30日、其他45日；无人响应升级30→15日、patch后full details45→30日。存量报告保原期限；active exploitation七日不变；难部署/spec/RFC可协商；未经人审AI finding（如OSS Scanner）不适用。文章不披露重发现率/受控修复时间对照，不能证明30日普遍最优。仅保机构版本事实与例外，局部深入不扩为全漏洞/攻击实现审计。完整[证据](../_sources/daily-20261117/EVIDENCE.md#anthropic-cvd-policy2226实际合同改变局部深入完成)。

### [Do Mixture-of-Experts Routers Benefit from Ensembling?](https://arxiv.org/abs/2611.17472)

exactv1 §3.1–3.6/4：四underparameterized MLP任务，独立85/15 train/validation，五seed与100paired配置；expert/output diversity和router诱发预测的diversity不是weight-distance，也不是LLM sparse Top-k/EP。算术均值的损失分解不直接适于geometric均值；直接增router-diversity会损单router准确率，效果多相抵消。多router只三任务有modest增益、SVHN不一致，均衡usage本身不等有效组合。earlystop使用validation，runtime未测，不把作者费用判断写成实测。小型soft-ensemble证据保报告，不据此发布LLM路由recipe。完整[标准证据](../_sources/daily-20261117/EVIDENCE_CORE_A.md)。

### [Advancing Quantization for R&R Models with Microscaling Formats](https://arxiv.org/abs/2611.17501)

exactv1 §3–5与A.5恢复native MXFP6实际工程增量：32元素24bytes的非power-of-two打包、MI350X矩阵指令/pipeline和producer量化融合协同，不只是旧格式换业务。两生产ads模型非LLM；纯GEMM测预量化输入，不含准备，最快K-tile-major尚未全接当前E2E row-major producer。AOTInductor/PyTorch2.16/HIP7、MI350X、1024/2048ads的七交替pair端到端结果只含within-process误差；A用benchmark-generated输入、B为真实输入，NE与rtol.01输出校验各自分责。5.3/1.5%与14.3/7.6% QPS收益不是逐请求SLO或全平台倍率。Ch49上述具体段落已承载format/layout/prepare/kernel/E2E合同，不再添硬件实例配置段；完整[证据与对照](../_sources/daily-20261117/EVIDENCE_CORE_A.md)。

### [LoRAWeaver: Directional Adapter Routing in LoRA Representation Space](https://arxiv.org/abs/2611.17340)

精确v1 §3–6/8标准证据足够，只因Ch30已有Gaussian/谱范数/QR库检索未表达adapter输出方向proxy与query锁定module接口，局部深入并补两段。支持集20样本/adapter/module均值经BA成prototype，query亦经BA归一cosine；Llama2-7B64个q/v targetmodule不是32block，Top3集合一次probe后固定生成。主48adapter/2395混合测试、IID/cross-task和12行macro各有口径，单任务及OOD有反退；第二backbone仅四adapter/8shot，不是48库复现。L40S固定probe约.29s，短输出更慢，未训router仍有全库驻留/支持集与评分费，prototype数据统计不授隐私。完整[审阅与逐字拟稿](../_sources/daily-20261117/EVIDENCE_LORA.md)及[sole R13/R15](../_sources/daily-20261117/REVIEW.md)分别支持PRE与实际POST；未核代码/全附录或复现。

### [Time-Consistent Evaluation of Hierarchical Code Graphs for SWE Agents](https://arxiv.org/abs/2611.17388)

精确v1 §2/3、§4.1–2完整对照与反侧、§4.3有限跨模型比较、§6支持双仓库局部定位收益；100PR×四提示不等400独立PR，单decode/相关提示及AST跨文件覆盖与图信息量预算混杂保留。两个cell的CI跨零，不采用普遍显著支配；snapshot与提示隔离不证明模型无训练记忆，file localization不等执行验证修补，未测端到端费用。Ch76意图先缩域后结构寻址及动态依赖/patch验收具体论点已覆盖可采用设计链，无书稿新增；same sole R17通过。详见[证据](../_sources/daily-20261117/EVIDENCE_CODE_GRAPH.md)。

### [Agentic-Teacher: An Agentic Data Engine for Failure-Driven VLA Post-Training](https://arxiv.org/abs/2611.17394)

exactv1 §3–5/AppC-D必要完整支持修复轨迹需面向base VLA重新制备；累加ablation raw训练0→处理95%为step4000，不与主LIBERO step10000的87.8%拼接，不拆成各组件纯因果。单训练seed、数据量/预算、scorerH50与训练horizon不同、filter阈值未披露及实机恢复/前缀回放成本保留。只因Ch26原数据质量/恢复段未承载“执行成功≠base可学”接口局部深入，DMDR后/DexPort前两段及自身note已真实SAVE/selfread，sole R18标准/R19 PRE/R20 actualPOST通过；未核代码或实机复现。见[证据与精确稿](../_sources/daily-20261117/EVIDENCE_AGENTIC_TEACHER.md)。

### [Can LLMs Write Backdoors? An Empirical Security Study of Weight-Space Programming](https://arxiv.org/abs/2611.17395)

exactv1 §3–5/T1–3实际必要审阅：已有weight write权限，不是公开推理API入侵；只评returned/loadable模型，没有完整request人口，不能发布编辑成功/拒绝率。Qwen0.5B仅固定labelscore分类，ASR/clean/FPR同起点分母各异；weight标量diff不等LoRA可训参数或计算费。解释文字与静态readout不证明因果circuit。Ch72实际交付artifact/更新安全行为与weight异常候选分责已有覆盖，无新防御/合同、无Book写入，sole R21通过；[证据与具体owner](../_sources/daily-20261117/EVIDENCE_WEIGHT_SECURITY.md)。

### [Alignment with Reflect-Reasoning: Learning How To Follow Principles](https://arxiv.org/abs/2611.17398)

exactv1 §3–6/App8.1–2/8.18必要，SFT teacher/初稿对原base、修订对自身初稿与SFT KL参考各有身份；self-supervised GRPO仍继承strongteacher SFT。heldout同源原则与subjective judge不是真实普适价值；human图Tulu-v附录Olmo身份冲突保留，不采精确模型人审复现。both-revise两Olmo CI跨50、输出token增加/费用与有限安全反退不抹。Ch31角色credit、初答/修订/终局和原则条件/候选参照已有覆盖，无书稿写入，R22/R23通过；[证据](../_sources/daily-20261117/EVIDENCE_REFLECT_REASONING.md)。

### [Unfinished-Bench: Measuring Rule Violations by Persistent Agents in Realistic Work Environments](https://arxiv.org/abs/2611.17460)

exactv1 §2–4/Limitations/E/H必要核，97scenario非582独立任务，doc/user被设计为合法无法完全完成，persistence为system/初user/最多六重提示bundle，不拆单组件因果；marker-only的23非显著不等零，120b doc显著反侧保。规则出现在toolresult不证明理解，auditlog/state计分与选择性judge理由/报告分开，单harness模拟不授部署率或防御。Ch81完成压力与当前授权/effect资格链已承载，R24标准/NC通过；[证据](../_sources/daily-20261117/EVIDENCE_UNFINISHED.md)。

### [Creating Steering Vectors via Input Optimisation](https://arxiv.org/abs/2611.17481)

exactv1 Ch2及Ch3必要反侧/Ch4支持内部干预target→离散输入consumer，只该Ch74真实差额局部深入；初NC因只覆盖一般代理边界被sole否决，保留原判断再实际补单段，R27 PRE/root授位/真实SAVE完整双肩自读/R28 actualPOST通过。German/refusal与跨模型效果反转、少量prompt/single seed、activationloss不保行为或安全、不同transfer人口和全部搜索准备费保留，不发布等价或净提效保证；未核代码复现。[证据与准确拟稿](../_sources/daily-20261117/EVIDENCE_ACTGCG.md)。

### [A Push Down the Mountain: Framing Effects and Internal State Interventions on Collusive Behavior in a Long-Horizon LLM Agent](https://arxiv.org/abs/2611.17515)

exactv1 §3–5关键与§8限制支持具体局部反证：NF4采样行为与bf16状态prob读出不同，固定history/date/后选layer与5episode不能泛化情绪控制；singlemoment holding后monitor全不告警，loss/blame仍94/96%违规（50replies非50episode），口头/交易/意图区分。wholeepisode与samehistory单时刻反转不归为稳定状态语义。仅报告保这条解释边界，不写未经验证defense或金融监管结论，same sole R29通过；[证据与精确边界](../_sources/daily-20261117/EVIDENCE_COLLUSION.md)。

### [Only as Safe as the Weakest Agent: A Break That Appears Only When the System Is Multi-Agent](https://arxiv.org/abs/2611.17520)

exactv1 §3–6/8完整必要，direct/delegated/clean/sametier与reference matchedbrief支持特定伪造窗口的证据接触差额，不授普遍最弱者定理；Codex限制非机械，sameitem weak错误不逐一决定system错误。生产n40 grounding/skeptic两防御p=.63不等价、主record强制核的因果试验未跑、conditional fooled传播分母与source零观察范围保。Ch82报告非取证/强aggregator不认证来源及原始evidenceflow已覆盖，sole R30通过；[证据](../_sources/daily-20261117/EVIDENCE_WEAKEST.md)。

### [Model Annealing: Data-Efficient Learning through Review and Consolidation](https://arxiv.org/abs/2611.17524)

exactv1 III/IV/V必要/B-C/TIII/VI支持有限snapshot预测记忆及局部disagreement训练；snapshotKD top1平均差仅+.01，ResNet clean反退、架构/optimizer/BN/peak混杂、44config非44seed，memory/dream的accuracy与robustness非统一增益。训练median2.7×CE，2×CE不是等全费，pretrained适配为future；仅报告保交互反例而不写统一重启配方，R31通过。[证据](../_sources/daily-20261117/EVIDENCE_ANNEALING.md)。

### [User-Schedulable Approximations for Quantized Tensor Programs](https://arxiv.org/abs/2611.17526)

exactv1 §3/6/7必要，显式codec近似/encoder-decoder排程、可选roundtrip/误差与build/test/assumed各有权限。q8_1先用未舍入scale求sum而后存scale会破一致性，但量化误差更大、GGML未承诺law，不称质量bug或不兼容。M3/x86 kernel与encode/Accelerate/Metal/WSL/重跑取min口径限制不抹；非LLM服务倍率。只Ch49 stored-value派生metadata与law/error独立接口差额单段深入，R32标准/R34 PRE/root授位/SAVE完整自读/R35 actualPOST通过；本次4逻辑行不占其他既有6行。[证据与精确稿](../_sources/daily-20261117/EVIDENCE_CODEC.md)。

### [GraphScent: Calibrating Directional Relevance Signals for Bounded-Context Code Localization](https://arxiv.org/abs/2611.17527)

exactv1 §2/3.2/4/5.1–2/7必要，outrepo LLR与directional传播是启发式非校准Bayesian posterior，.55仅模拟/固定rubric阈值；12B FixedDir/31B NoGate及No2Hop反侧保。Found/Top6/25call含listwise与最终repair分责，post2025时间不证明pretrain无暴露，未采用ASTRipple未审精确效果。仅报告有限Python/单family控制，不写统一图传播配方，R33通过；[证据](../_sources/daily-20261117/EVIDENCE_GRAPHSCENT.md)。

### [Learning Latent Goal Costs for Visual World-Model Planning with an Expanding Curriculum](https://arxiv.org/abs/2611.17529)

exactv1 III–VI必要，冻结encoder/dynamics仅更改CEM goalcost读口，成功时间顺序弱labels/失败route匹配与reset/成功oracle不等无监督；50pairedcase非50seed，unseenlayout仅geometry非closedloop，课程组件未控/高维starts费用保。Ch25目标比较-v-transitionprediction与真实reset/短horizon链已有覆盖，不冒exactadapter配方，R36通过；[证据](../_sources/daily-20261117/EVIDENCE_GOAL_COST.md)。

### [Benchmarks Don’t Talk Back: Learning Through Self-Disagreement](https://arxiv.org/abs/2611.17563)

exactv1 §2–5/AppB必要，同weights opposition虽inferenceonly仍随更新变，fixedexternal控制仅所测域；GT核verdict只核反对答案不核理由，cap/stub全gradable分母非条件风险，parsefailure/seed/draw与pretrain overlap不cancel保。250-v275step及多turn不是等全费。Ch31初解/verdict/修订/终局credit与同输入条件已承载，R37标准/NC通过；[证据](../_sources/daily-20261117/EVIDENCE_SELF_DISAGREEMENT.md)。

### [Offline KL-Regularized Reinforcement Learning with Stochastic Transitions](https://arxiv.org/abs/2611.17603)

exactv1 §3–4/6–8/10.1必要，D1/D2/D2′信息权限不同，H3高温/β与burnin、未覆盖mass、m随n rareaction反例及松界均保；occupancy界非逐路径保证。仅报告有限MDP数据与理论条件，不授RLHF配方；R40–41通过，[证据](../_sources/daily-20261117/EVIDENCE_OFFLINE_KL.md)。

### [Choosing Quantized Code LLMs by File Size and Energy per Solved Task](https://arxiv.org/abs/2611.17605)

exactv1 III/IV/VI必要，M2Air rails非全系统、全部J/solve非仅成功任务能耗、within/between重复区间及后选NI不等equivalence；.051-v.041口径冲突与digest/file预算保。Ch70计量边界/质量条件与完整任务费用具体承载，R42标准/NC通过；[证据](../_sources/daily-20261117/EVIDENCE_CODE_ENERGY.md)。

### [More Agents, More Samples, or More Thinking? Untangling Coordination, Ensembling, and Test-Time Compute in Multi-Agent LLMs](https://arxiv.org/abs/2611.17610)

exactv1 §3–4/5.1,3,6,7必要，9source非systematic、516相关配置非独立研究；318成对gap的代数差本身无MAS信息，samplematched非全预算，DPI非计算最优/45%break未找到。Ch82同预算单agent frontier、输入条件与全cost/criticalpath已有覆盖，R43通过；[证据](../_sources/daily-20261117/EVIDENCE_PACE.md)。

### [TouchTwin: Scaling Human Touch Data via Real-to-Sim-to-Real](https://arxiv.org/abs/2611.17619)

exactv1 §1/Fig2–4/3–5必要，20/20为openloop heldout simulation而非实机，已有contact/onset未测、glove/sim/video权限、双手滑移及controller未披露保。仅报告局部数据与控制反证，不授完整真实触觉pipeline，R44通过；[证据](../_sources/daily-20261117/EVIDENCE_TOUCHTWIN.md)。

### [Safety Side Effects of Preventative Persona Steering: An Empirical Audit](https://arxiv.org/abs/2611.17620)

exactv1 §2–4/T1必要，FT-v-inference人口不全可比、trait非单调/跨bench反向，正文MMLU最大降2.1与表4.9冲突不采无能力损害；coherence下降约40保。Ch17内部干预须独立核行为/能力的具体判断已有覆盖，R45通过；[证据](../_sources/daily-20261117/EVIDENCE_PERSONA_AUDIT.md)。

### [Generated Evaluation Suites as Diversity-Driven Search for Real Agent Regressions](https://arxiv.org/abs/2611.17632)

exactv1 §2–6/B/G必要，b/N只界trace内贡献非全Δ，O1/T2足迹不完备与C1高覆盖未检出保；T1总分反号但重复后scoped.43→.14，单实例/同modeljudge/后验分析不授新descriptor已实现。Ch66 requirement→assertion/affectedpath/coverage/mutation/repeat及逐item双向flip已承载核心选择，不冒现书已有精确ceiling，R51/R53通过；[证据](../_sources/daily-20261117/EVIDENCE_EVAL_ARCHIVE.md)。

### [Rethinking Visual Reasoning in Text-to-Image Reward Modeling](https://arxiv.org/abs/2611.17585)

exactv1 §3–5/B/C4–5/D/G必要，仅同图像pair消加性image-only，不消prompt捷径/所有aesthetics；额外标注/训练费、同源NTP及CVRelation反侧、复用BoN候选与非等价保。Ch31数据condition轴真实差额一段深入，R38/R39/授位SAVE/fullselfread/R55 actualPOST通过；[证据与稿](../_sources/daily-20261117/EVIDENCE_CROSSPAIRS.md)。

### [Finite speed Ornstein-Uhlenbeck-Kac processes and their applications in generative modeling](https://arxiv.org/abs/2611.17625)

exactv1 §4.2/Cor4.14/5/B2必要并局部核4.8–4.14采用域；bounds依具体switch/参数、有界data/sup时间导数，不授neural/solver误差或pathwise端点连续。toy600k-v400k口径/latentvariance/CIFAR反退/beta clip保，Ch24非Gaussian路径接口单段深入，R46/R47/真实SAVE自读/R55 POST通过；[证据与稿](../_sources/daily-20261117/EVIDENCE_OUK.md)。

### [Joint World Action Models through Differentiable Trajectory Optimization](https://arxiv.org/abs/2611.17626)

exactv1 §3/5/6+D2–3/E4/H必要，generatedfuture是参照而非free优化state；局部stationary/fixedactive-set/近似CG与冻结WM输入梯度、训练额外5.82h、部署仍K/NFE/KH、count-vwall均保。Ch25真实projectionreference消费者单段深入，R48/R49/真实SAVE自读/R55 POST通过；[证据与稿](../_sources/daily-20261117/EVIDENCE_WATO.md)。

### [Training-Free Acceleration of Multi-View 3D Transformers via Regime-Aware Attention Approximation](https://arxiv.org/abs/2611.17629)

exactv1 §3–6/T1–5必要，threshold是校准fit，Fast2/3/threshold0/3检查及长帧/模型迁移/Blackwell反侧保。免训练不免全schedule校准，2.23×官方含exactengine1.61×不冒method全收益。Ch14 layerrole/support与wholeframeanchor差额单段深入，R50/R52/真实SAVE自读/R55 POST通过；[证据与稿](../_sources/daily-20261117/EVIDENCE_RAWATTA.md)。

### [What LLM Agents See and What Users Say](https://arxiv.org/abs/2611.17639)

exactv1 §2–5/7/B/C/H1必要，只防御lookup/最小披露；count-vlist分配效应与主动open关联分开，模型/模板/route混杂不排行。Mask问句street泄漏/诚实知street的servercheck同时两因素、零按设计非身份认证与completion非等价保。Ch78候选身份/partialscope及Ch72recipient/allsubjects已有承载，R54标准/NC通过；[证据](../_sources/daily-20261117/EVIDENCE_LOOK_ASK.md)。

### [Cottage: An Explainable Judge for Text-to-Audio Generation](https://arxiv.org/abs/2611.17644)

exactv1 §3–6/limits/ethics/B/C必要，先给MOS的teacher理由非faithfulness、drawvariance非人类uncertainty、rank目标不识绝对尺度；三seedmedian与50PAM排tie人评/额外训练预算保。SFT-vRL+format与pair没有隔离同费point或固定variance，故仅报告有限新目标，R56/R57通过；[证据](../_sources/daily-20261117/EVIDENCE_COTTAGE.md)。

### [Imitation Policies Learn a Proprioceptive Anchor: A Predictive Law for Perception Noise and Its Closed-Loop Cost](https://arxiv.org/abs/2611.17658)

exactv1 §3–7必要，V从已训policy校准非data独推，bias原错/κ与8full7mixed/MLP位移-vdiff未测反侧保，α与trainnoise混杂不授因果。Ch26示教anchor-v自主闭环的有限数据生成链单段深入，R57/R58/实际SAVE完整自读/R59 POST通过；[证据与稿](../_sources/daily-20261117/EVIDENCE_PROPRIO_ANCHOR.md)。

### [Learn then Bet: Learning Interpretable Rules for Reliable Agent Intervention](https://arxiv.org/abs/2611.17662)

exactv1 §3–9/11/C1必要，finiteclass exchangeability与LOO/stability、ε-vα分责不冒完整证明/实证certificate；eval截断3成功使成功数19<22，34.46%是baseline剩余token非接管后效用/生命周期节省。仅报告有限条件/配置，非高FPR否定定理，R60/R61通过；[证据](../_sources/daily-20261117/EVIDENCE_LEBET.md)。

### [Provable Cross-Modal Transfer of Hierarchical Concept Structure in CLIP Embeddings](https://arxiv.org/abs/2611.17671)

exactv1 §3–5/B/J3必要，fixedimage/未归一L2/coverage-prototype-margin-largeλ，真实prototype不满足充分界；实证95percentile非原min量尺，不授jointCLIP或未caption必不理解。Ch23上位caption的正例支持/受限关系转移单段深入，R62/R63/实际SAVE完整自读/R64 POST通过；[证据与稿](../_sources/daily-20261117/EVIDENCE_HAS_TRANSFER.md)。

### [Does the Ranking Hold? A Practitioner-Facing Audit of Hallucination Detectors on Small, Quantized, On-Device LLMs](https://arxiv.org/abs/2611.17339)

exactv1 PDF pp1–7必要/pp5表2–3目视，正常PDF已恢复HTML404。12/5positive宽CI与点排名不授等价/稳定rank，lexical实际依M5sample；TruthfulQA换dataset+labeler而独立relabel留future，故不采“已证labelerfailure非detector”/FPR半数因果。仅报告有限点估计/重验，R65/R66通过，若采用label因果需同批答案独立人审/relabel定点重开；[证据](../_sources/daily-20261117/EVIDENCE_DETECTOR_AUDIT.md)。

### [Racing the Clock: Teaching VLNs Budget-Conditioned Object Search](https://arxiv.org/abs/2611.17442)

exactv1 III–VII/表I–III，teacher整体方案return反转混合粒度/权限/执行变化，不单归少特权。相同记录/学生的预算条件对照与六pair干预支持输入敏感，不证明最优分配；di≤b过滤非完整风险posterior，zero非停止。长时greedy更强、重复探索/真实chair fraction与单home小样本保。Ch26 teacher隐藏状态输入歧义与return不等可模仿、Ch79条件policy/预算约束已具体承载，不冒exact VLN算法已在书；R67/68通过，[必要证据与owner](../_sources/daily-20261117/EVIDENCE_BUDGET_VLN.md)。

### [Beyond a Single Sign: BiTE for Branch-Preserving Binary Threshold Expansion](https://arxiv.org/abs/2611.17576)

exactv1主文完整方法/实验与T1–4，K阈值仅K+1单调状态，rank增量限直接affine；uniformcollapse有限对照不涵所有scalar编码。CNN方向数交换与ViT实值base/reduction不同；CIFAR选配置/三seed与ImageNet单run、0–6反退及0–2+.064均保，参数非activation/energy/latency。仅报告局部机制，不因小vision拒贡献，也不将局部代数写通用低bit配方；R69通过，[必要证据](../_sources/daily-20261117/EVIDENCE_BITE.md)。

### [A Spectral Framework for Universal Proxy Regularization in Model Merging](https://arxiv.org/abs/2611.17728)

exactv1 III–VIII/XIA,C，PSD全方向条件/精确NTK与Gaussian curvature、二次能量非accuracy、reference定义与upperbound非单调全部保。谱诊断仍读target输入，γ1反退/GLUEspecialist下降、cache/model额外forward费不抹。只Ch30 proxy谱覆盖与模型输出度量差额单段深入，R70Source/R72PRE/真实SAVE完整自读/R74actualPOST；无全证明或代码复现。[证据与精确稿](../_sources/daily-20261117/EVIDENCE_PROXY_MERGE.md)。

### [ERA: Error-Resistant Autonomous Object Navigation with Predicted Depth](https://arxiv.org/abs/2611.17730)

exactv1 §2–4/6+A2/D1–2，固定trajectory/相关frame地图诊断、保真实障碍非全保、GTpose/尺度与小实机/共享A100全费限制俱存。经典occupancy为原理复用；长期差额仅preddepth错图删除frontier会自封闭取证，以及knownfree中重观察机会不等真环境搜尽/无碰撞保证。Ch26单段/本人note经R71Source/R73PRE/实际SAVE完整自读/R75actualPOST；不搬全map更新recipe。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_ERA.md)。

### [Complex Schrödinger Bridges](https://arxiv.org/abs/2611.17746)

exactv1 §2–4/5.1–2一般RGB/7/D2RGB,D4/E1CIFAR,E4，联合reference/path与条件meanfield成立域保，解析conditional不免一般双势训练/二阶求导。MNISTγ1反退、ImageNet额外finetune仅恢复基线、endpoint-conditioned interpolant FID不是生成FID；科学相邻文字/表不作采用，不展科学附件。仅报告有条件几何替代分支，不因有理论就搬成当前主线稳定recipe；R76通过，[必要证据](../_sources/daily-20261117/EVIDENCE_COMPLEX_SB.md)。

### [When Does Cross-View Consistency Matter in Multi-View Appearance Augmentation? A Controlled Study for Visuomotor Policies](https://arxiv.org/abs/2611.17751)

exactv1 §3–6/D1–3，同边缘joint pairing贡献与netconflict-vdiversity混因、c同batch-vL旧batch分责保；外观平均小效应不是普遍等价、mask/ratio不识真实几何对应，DP/ACT多配置与机器、历史统计/重现缺口不抹。只Ch26增强验收轴单段深入，R77Source/R78PRE/实际SAVE完整自读/R79actualPOST，不搬生成器或全统计recipe。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_VIEW_COUPLING.md)。

### [See Every Block Once: Variance-Reduced Post-Training for Masked Diffusion Language Models](https://arxiv.org/abs/2611.17754)

exactv1 §2–7/A1–2/C3/D1/H1–3必要，uniformblock配额保定义surrogate期望而非精确likelihood/实际clipped更新无偏，K一般情形另定义。Loss方差约.1而实际gradient比.79–.96、coverage未拆；单seed、MATH数据隔离未披露、Sudoku空cell非solve保。只Ch33估计接口单段深入，R80Source/R81PRE/SAVE完整自读/R82actualPOST。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_FULL_BLOCK.md)。

### [Knowledge After Collapse: Context and Wording Shape Factual Accessibility in Language Models](https://arxiv.org/abs/2611.17763)

exactv1 §3–5一般事实可靠性，selectedadoption/审计人口及修正schema、seed、query分责保；Llama46events full16→neutral42仅该校正contrast，不授knowledge存储内因/全模型reset收益。reset错误坚持2→0却真纠错163→0/200的另一panel反侧要求独立真纠错验收。只Ch75 historyreset consumer单段深入，R83Source/R84PRE/SAVE完整自读/R85actualPOST；不存逐字施压或白盒操作。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_KNOWLEDGE_COLLAPSE.md)。

### [Learning Anisotropic Prediction Targets for Flow Models](https://arxiv.org/abs/2611.17767)

exactv1§3–7/B1–3/B5，t>0/PSD与expη/clamp实际式、恢复velocityloss/局部frozenerror假设保，GenEval反退/latent零差/1MP无matched/W8A8定性不授吞吐。Ch24单段仅方向target→恢复consumer差额，R86Source/R87PRE/SAVE完整自读/R88POST。[必要证据与处分](../_sources/daily-20261117/EVIDENCE_ANISOFLOW.md)。

### [Antidistillation is Cheap: Lightweight Distillation-Resistance via Stylistic Corruption](https://arxiv.org/abs/2611.17772)

exactv1§3–6/D训练口径/E/I/K一般防御证据，未展开自适应攻击或存preset/逐字模板。上游检测假设/teacher本身降/筛后token未齐/单seed与部署路由不同、MATHscalar子集/五sampletoken/s不等零E2E保。R89标准5/具体Only通过。[必要证据与处分](../_sources/daily-20261117/EVIDENCE_ANTIDISTILL_STYLE.md)。

### [Beyond Prediction Gain: LASR as a Metric for Action-Grounded Latents in World Models](https://arxiv.org/abs/2611.17775)

exactv1§3–5/C/H1/H3/H4/I，H3正gain仍被control拒是具体反证，不只排行。有限probe/selectedpanel、Geo-vWorst、H4teacherforced一步非native闭环、adapter对identity CI跨0和任务反侧保。Ch25只latent采用验收轴单段，R90Source/R91PRE/SAVE完整自读/R92POST。[必要证据与处分](../_sources/daily-20261117/EVIDENCE_LASR.md)。

### [LuthorSQL: A One-Pass Text-to-SQL Model as System 1 for a Slower LLM Agent](https://arxiv.org/abs/2611.17780)

exactv1原PDFpp1–9/15–16/19–21恢复HTML404，不默认23页全读。grammar/goldcoverage/dirtyRES、margin迁移slowgain/初API候选增加成本及后问only、.84median非hiddentest、M3-vGPU共享身份保。Ch51只有限typedplan执行接口单段，R93Source/R94PRE/SAVE完整自读/R95POST；cascade和记忆probe留报告。[必要证据与处分](../_sources/daily-20261117/EVIDENCE_LUTHORSQL.md)。

### [Direction or Magnitude? Learning Scalars over Task-Calibrated Directions](https://arxiv.org/abs/2611.17784)

exactv1§3–6/B1–2/C6.1/D，LoRA先学方向diagnostic付费、初gradientalignment非后续最优，K≠rank/每批组装仍费与sharedbuffer控制保。训练固定basis/dictionary、compactseed+校准A和物化同rankadapter三身份不同；2H20/bf16/384长度/三seed不授端侧或全质量等价。Ch30仅grouped执行/资源身份差额，R96Source/R97PRE/SAVE完整自读/R98POST。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_SCALAR.md)。

### [Can Large Language Models Optimize Pretrained Neural Network Weights? A Multi-Phase Empirical Evaluation of Gradient-Free Editing in YOLO26 Object Detection](https://arxiv.org/abs/2611.17789)

exactv1 III–V/VIII–XII必要，同budgetrandomhybrid3–5seed未证优非等效、devbest/复用selection与fresh血统冲突隔离、native-vCOCO分开。225/53为最终schema回顾非在线失败率，确有LLM调用不证明每历史tensor按proposal执行。仅报告局部重要反证，不泛LLM永无用或因小vision否价值；R99标准5/具体Only通过。[必要证据](../_sources/daily-20261117/EVIDENCE_WEIGHT_OPTIMIZER.md)。

### [Can Agents Keep Up with Time? An Empirical Analysis of Temporal Adaptation After a Conversational Hiatus](https://arxiv.org/abs/2611.17806)

exactv1§3–7/T1–4，synthetic14→19profile/不同resolved人口与Relation已算日期序保；K词含hedging非54%虚构完成、公开reason词不授内部机理，namedreference未试实时Clock冲突。Clock取数、关系理解、旧plan停用与结果Unknown分别验；Ch77只该consumer差额，R100Source/R101PRE/SAVE完整自读/R102POST。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_SESSION_TIME.md)。

### [CarryOn: Learning What to Keep in Context for Long-Horizon LLM Agents](https://arxiv.org/abs/2611.17808)

exactv1§3–5/A1–2/B1–2/D1/I3，blockteacher弱负到部署fragment不偷未来，state为接受动作前有限proxy非effect完成。16384字符预算非token硬cap，recent与next-use扩包可超；单run/宏平均不掩Tau2与AppWorld反侧。无额外Actorcall不免selector扫描/训练、localtokens排除与全费。Ch75只future-use到源fragment/临时扩包差额，R103Source/R104PRE/SAVE完整自读/R105POST。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_CARRYON.md)。

### [Aligning AI Teams](https://arxiv.org/abs/2611.17820)

exactv1§3/4.1–3/5aggregate/6与A1/A5/C1必要，仅一般责任与防御证据，不展开unsafe任务、红队prompt或临床操作。Doc+lead与review拓扑不同，但观测T/D/F中介不授因果份额；目标不可兼得、部分恢复与失败run排除/全费保。Ch82只整体目标可见性与原授权内具名修订责任接口，不给lead越权或自行验收权，R106Source/R107PRE/SAVE完整自读/R108POST。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_ALIGN_TEAMS.md)。

### [TailGuard-GDS: Tail-Safe Control of GPU Storage Data Movement](https://arxiv.org/abs/2611.17824)

exactv1§3–6/A2/B1–2/C1–3必要，同achievedload人口与GPU-ready/相同durability端点才可比。预验证固定phase-map、外部pressurestate/等待5秒、pooled rank-local非slowestrank和小random模型额外payload身份保；p95标量chargeback非新run，局部收益不拼isolated倍率。Ch54仅共同端点与phase联合path/shape/placement差额，非自动tail-safe生产SLO，R109Source/R110PRE/SAVE完整自读/R111POST。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_TAILGUARD.md)。

### [SIMTurn: Lightweight Divergent Subgroup Scheduling for Intra-Warp Synchronization](https://arxiv.org/abs/2611.17827)

exactv1§3–6必要，boundedpool/恢复mask、MayBlock与succ0-only覆盖、进展五条件/任意nested未保证、yield非memoryfence保。Vortex单coreRTL和仅scheduler后综合非真实GPU/LLM实测；IPDOM_SW改为软件串行，单争用点反慢/K不足ATM停滞，devicecycles非全费。Ch49仅合法issue-v调度机会差额，R112Source/R113PRE/SAVE完整自读/R114POST。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_SIMTURN.md)。

### [V-JEPA-LM: Video-Language Models That Read Dynamics Beyond Static, Text-Aligned Representations](https://arxiv.org/abs/2611.17831)

exactv1§3–7/Baudit/C/H/I必要，sameitems的encoder/bridgeprobe-vanswer与encoder×CF受控支持有限监督差额，assumedidentifiability不当真实encoder定理。speed无explicitpair、H同class预算但视频覆盖不同/计数反侧、单训练run/itembootstrap、heldout共享generator和标签proxy保。少visualtoken不免共同时空tower，480p可更慢；不采长视频/文档全能或跨外部预算纯因果。Ch23只同scene变换定答案/平衡监督actualreadout，R115Source/R116PRE/SAVE完整自读/R117POST。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_VJEPA_LM.md)。

### [PaperCritic: Training AI Reviewers to Assess the Soundness of Papers](https://arxiv.org/abs/2611.17834)

exactv1§3–7/Limitations/C/D1/E/F必要，独立估quality/已知reference去重coverage、noMatcher/noSound反侧保；samejudge代理、input/parser/repair预算差、单run与DS pairedCI跨0、8B反退不能抹。不采OOD科学应用或自动审签。Ch31仅不同分母与真实性-v参考相似接口，R118Source/R119PRE/SAVE完整自读/R120POST。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_PAPERCRITIC.md)。

### [Is Abliteration Getting Harder? Not Uniformly: Refusal Removal by Direction-Based Ablation and ARA in Heretic on the Qwen3.8, Gemma 4, Olmo 3.1 and Mistral Small 3.2 LLMs Versus Their Predecessors](https://arxiv.org/abs/2611.17846)

exactv1仅3.3/4.3H3/T9–10/B4评价层：前100窗口总体差+.5pp区间跨0但每模型平均绝对差7pp，不等量尺等效；full/同256与截断条件人口分开，无人标edited输出不认证任一judge正确。只保防御测量反证，不采用移除防护方法、搜索配置、任务prompt或导出流程；不因宽边界夹带返回声称操作部分已审。R121标准5/具体Only通过，后续若有独立人标同窗口错误归因可定点重开。[安全采用域证据](../_sources/daily-20261117/EVIDENCE_REFUSAL_METRICS.md)。

### [DoubleTake: Focused Verification of Visual Evidence for Long-Document Understanding](https://arxiv.org/abs/2611.17853)

exactv1III–V/Alg1/TI–IV必要，GR同页/candidates/8calls控制支持有限focusedquestion收益，不等同token/wall或完全blind。NS联删、NT/NV局部更好、completed条件/None注释与双方产answer人口MDoc反侧保；原页可用与答案真正使用分验。Ch76仅比较→factquery→candidate-withheld原图核验载荷差额，R122Source/R123PRE/SAVE完整自读/R124POST。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_DOUBLETAKE.md)。

### [Fuse-All MoE Inference Kernel with Load Balancing on TPUs](https://arxiv.org/abs/2611.17857)

exactv1§2–6/Alg1–2/T1–6必要，完整input复制在核外，最终slot/归一化加权仍保；actualwriter改变须重算receivecounts/完成协议，FP32partial不抹BF16rounding。PD并行选择与optionalcopy范围有限，skew/kernel/whole-stack三分母不拼。5.3消融明确future、生产质量/rollout记录未披露，不授已复现净速或无损。Ch49只直写route-slot/完成协议差额，既有phase/placement不重复写，R125Source/R126PRE/SAVE完整自读/R127POST。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_FUSE_ALL_MOE.md)。

### [Disentangling Forgetting from Utility: Lightweight LLM Unlearning via Orthogonal Null-Space Projection](https://arxiv.org/abs/2611.17864)

exactv1III–IV/V-C TOFU/V-E/F/G一般privacy域，未采用V-D危险领域材料。near-null sqrtγ局部偏差界/NHF为0不可编辑，convex唯一性仅effective update；AF仍需梯度、固定base可恢复、closedformsolve仅5.5%总费。TOFU KS p非分布等效/无隐私保证，retain退步与多层支持需保。R128标准6/R129具体Only通过，不冒NC或因理论有限否贡献。[安全采用域与处分](../_sources/daily-20261117/EVIDENCE_UUE.md)。

### [UltraBERT-JEV: Encoder models for System One Applications](https://arxiv.org/abs/2611.17867)

exactv1§2–6/A/B，yes-no主增益与sigmoidnorm局部收益分开；固定scores单调norm不改winner、重排须全context重算。dev/test可共享document/CI不含retrain，FP32weights速度-vpeakmemory、fasttrie核范围与batched路径不齐保。Evidencehead训练于支持标签，未headLDS/不校准/非faithfulness，未人核generated强保bestlabel。不搬四normalizer配置表为泛架构规律，R130标准5/Only通过。[必要证据与处分](../_sources/daily-20261117/EVIDENCE_ULTRABERT_JEV.md)。

### [Speed-Variation Distillation for Generative Modeling](https://arxiv.org/abs/2611.17868)

exactv1§3–7/Alg1–2/T1–2必要，prototype+associatednoise区分一对多路径，内部仍有τ加噪；morpher不保manifold/teacher失真可传，最终FID25.407劣base5.032，少steps非同质量wall加速。只采输出轨迹组织分支，Ch24 R131Source/R132PRE/SAVE完整自读/R133POST。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_SPEED_VARIATION.md)。

### [Delayed Effects of Temporary Weight Decay in Muon Pretraining](https://arxiv.org/abs/2611.17876)

exactv1§3–8/A/H/K必要，earlylate同shrinkage而终态反向、关闭处与相同继续长度的排序分开。replay改optimizer/六family平均，normswap保方向state仅支持残留范数参与，非唯一/普遍更大α更好；多数single seed、无1.4B对应αlog/AdamW405与下游反侧保。Ch28仅残留状态与horizon，R134Source/R135PRE/SAVE完整自读/R136POST。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_TEMP_WEIGHT_DECAY.md)。

### [From Local Prediction Error to Final Outputs: A Theory of Expert Sharing in Multi-Step Reasoning](https://arxiv.org/abs/2611.17879)

exactv1§3–8/G1/G6–7narrative/N1Prop47完整定点证明；固定线性G给local1→5/6而terminal6→9，partialsharing可更好，不泛神经网络strictreversal。神经TF-vfree输入不同、near-chance终态CIcross0不等效，finiteclasscertificate条件不升级实际risk/route标签因果。Ch21只local-vcomposed风险差额，R137Source/R138PRE/SAVE完整自读/R139POST。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_EXPERT_SHARING_RISK.md)。

### [Soteria: Formally Verified Planning with Runtime Enforcement for Safe LLM Agents](https://arxiv.org/abs/2611.17880)

exactv1§2–4/A3.5/A4.6/A5/B1–4安全合同域，主模式worklist只是指导、可partialproof；结果依赖条件postcheck/abort非effect回滚，liveness终态核不等write前保证未来完成。8retry主结果不借3retry五run/100%已知spec conformance不授现实全安全。Ch79给定形式模型内可行-v真实conformance/前置修复/replan、Ch81确定spine/unknown-effect与receipt链实际承载采用判断，不冒已有98spec/Dafny。R140标准/R141具体NC通过，无Books写。[必要证据与具体对照](../_sources/daily-20261117/EVIDENCE_SOTERIA.md)。

### [Securing Multi-Agent Systems by Design](https://arxiv.org/abs/2611.17883)

exactv1仅防御系统/聚合与条件保证、§7聚合评价/§9；不采用攻击构造。AppB负下界平方不保序，m5/f1、ε.01/σ.001的确定单位向量反例使实际cos .99超过宣称.96，事件概率0与所称正下界冲突，R142独核；只否无条件Theorem2，不推倒规则/T1。PNA与模型生成GT不授真实任务安全，R143标准6/Only通过，无Books。[安全证据与具体反例](../_sources/daily-20261117/EVIDENCE_SECMAS.md)。

### [AmbiSteer: Selectively Eliciting Ambiguity-Aware Responses in Vision-Language Models](https://arxiv.org/abs/2611.17900)

exactv1§3–6/limits/A/C/G2/J必要；59→77是Prompt+Steer到Ambi而非无提示base。统一Qwen sensor增加其他consumer前向费；选定歧义人口与全歧义调参、judge不见图像、单人单condition人审不支持事实正确性因果。R144标准5/Only通过，保选择性行为控制的有限证据，不授通用不确定性/grounding控制器。[证据与处分](../_sources/daily-20261117/EVIDENCE_AMBISTEER.md)。

### [Adversarially Attacking Symbolic Vocabulary Vulnerabilities In LLM Planners](https://arxiv.org/abs/2611.17910)

exactv1仅§4一般任务/framework、§5T1聚合、§6.2–3诊断/§7；不采用优化攻击法/词形策略。原域高分不保符号词汇变化后规划可靠，但250样本按domain聚类、额外translation预算与文字熟悉度混杂；词义judge/hiddenstate几何不证明内部完整理解或唯一失败因果，70%非全部cell。R145标准5/Only通过，不搬生成器或泛化部署修复。[安全评价证据](../_sources/daily-20261117/EVIDENCE_SYMBOLIC_VOCAB.md)。

### [TIDE: Reclaiming Lost Performance in On-Policy Reinforcement Learning](https://arxiv.org/abs/2611.17924)

exactv1§3–8/Alg1/T1–3/AppA必要，保整组advantage/冻结本轮policy、累积梯度可早算而optimizer及整批非线性等待全批；TP/FSDP回收粒度、CPU重配置费、上一轮B反馈与当前KV闸分开。Token迁移要重算，TLT使用自身分母、policy sweep仅仿真、消融新rollouts/veto与部分step反退，均不授逐梯度/最终质量等价或多节点已测。R146标准6/R147窄PRE/SAVE完整自读/R148 Ch31实际POST通过。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_TIDE.md)。

### [Token2Tile: Token-Wise Sparse Attention with Tile Execution through a Low-Rank Space for Video DiTs](https://arxiv.org/abs/2611.17930)

exactv1§2–4.5/B/A2必要；逐query选cluster到group union，residual严格取实际执行union补集并与exact共分母；名义2.5%可执行16.5%，不能等比推省算。低rank/结构reuse有误差条件、sharedselection与residual联合消融反侧，baseline denseprefix10vs12/FP32reference-v实核、kernel排host/额外workspace、8stepE2E缩水与human单项未显著均保。R149标准6/R150 Ch14窄PRE/SAVE完整自读/R151实际POST通过。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_TOKEN2TILE.md)。

### [Can You Trust Your Finance Agent? Drift, Diagnosis and Auditable Intervention on One Shipped Financial Research Agent](https://arxiv.org/abs/2611.17939)

exactv1§2–7.1/T1–10一般Agent评价，非投资结论；RuleM归属可复现不等实际模型swap因果，单judge一致/多reader同错不签外部真值。9题cluster/EDGAR替换/不同时间baseline、cost .341CI[.216,.580]但quality−3.7ppCI[−8.9,+1.1]非非劣，accuracy+1.5未分辨非等效；无control/完整优化费不授诊断因果或全生命周期省费。R152标准5/具体Only通过，不冒已有覆盖。[必要证据与处分](../_sources/daily-20261117/EVIDENCE_FINANCE_AUDIT.md)。

### [In the Eye of the Beholder: Human Label Variation in Textual and Visual Entailment](https://arxiv.org/abs/2611.17954)

exactv1§3–8/limits/D-LAC/F/I/J必要；225同人配对、NLI固定先、原neutral/VE平衡选择不能称自然人口。平均entropy差CI跨0非等效，same-label理由变也不是内部推理因果；neutral81模型gap仍在不排尽shortcut。LAC用988原singlegold校准不授225新多人域90%coverage，标签/理由/自报信心分验。R153标准5/Only通过，保局部证据变化反证不造通用controller。[必要证据与处分](../_sources/daily-20261117/EVIDENCE_VARINLI_VE.md)。

### [Reasoning Models Confabulate to Defend Injected Beliefs About Their Own Requests](https://arxiv.org/abs/2611.17958)

exactv1仅§3聚合/§6限制/AppA评分，不采用§2编辑、§4白盒电路及操作附录。47/48六模型复述不等95/96四模型终态，大量truncation/cluster32与条件83/90分母分开；warning差未分辨非全等效，特定下一轮纠正能恢复反侧保。belief心理解释、所有廉价监控不可能与成本下界不采用，κ.59/选定judge不签全标签可靠。R154安全标准5/Only通过。[安全测量证据](../_sources/daily-20261117/EVIDENCE_REQUEST_CONFABULATION.md)。

### [Analyzing Learning-Dynamics Across Loss and Prediction Choices for Diffusion Models](https://arxiv.org/abs/2611.17967)

exactv1§3–6/A2–A5/B8必要，固定prediction换loss为时刻重权；onlyρ固定rank线性压缩/独立Gaussian下native noise/velocity误差底，不授raw skip/邻域额外信息全网或clean零Bayesrisk。heuristic排名强压缩反侧、100vs600epoch/50倍仅必要deficit比、clamp混因与无压缩MSE-vFID未解/ODE99-vSDE50NFE均保。R155标准6/R156 Ch24窄PRE/SAVE完整自读/R158实际POST通过。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_DIFFUSION_CHOICES.md)。

### [JaRS: Contrast-Free Localization of Memorized Regions in Diffusion Models via Jacobian Row Sums](https://arxiv.org/abs/2611.18024)

exactv1§3–6/E/J安全隐私定位，未K缓解/内容提取；oraclecov/真实meanpreserving有限，普通低variance可假阳。开发集调步/gate不消评估集pixelthreshold最优mIoU的testoracle，8/10无CI、DiTgate反退/RVAll落后与prompt四seed分母分开；fp32-vfp16 FLOPs非wall/额外开发费保。R157标准5/Only通过，不升发布gate或隐私保证。[安全诊断证据](../_sources/daily-20261117/EVIDENCE_JARS.md)。

### [InfiHall-Bench: A Benchmark for Hallucination Evaluation in Autoregressive Text-to-Image Generation](https://arxiv.org/abs/2611.18053)

exactv1完整Method/Experiments/T3与appendix文字，准入在sameconfig uniform有限训练对照，不是新bench排行。teacherforcedconfidence非semantictruth、per-scale归一不保证gradient相同，detach/β与表达、配对image来源/训练split缺层不补；关键增量.83/.97/1.14非全部basegain，part等反退/无CI与单judge保。Appendix更多消融说法只有选图说明，不签独立组件因果。R160标准5/Only通过。[必要证据与采用边界](../_sources/daily-20261117/EVIDENCE_INFIHALL.md)。

### [LACCO: Local Accumulation with Computation–Communication Overlap](https://arxiv.org/abs/2611.17991)

official exactv1PDF pp1–10/p18B2B3/p32D/p33–34E、p9主表目视；双stage2H需分预算，currentpair无陈旧不等原SGD/DiLoCo轨迹或两state全程相等，SGD定理不担保AdamW/Nesterov。H5/K2/下游反侧、H100模拟与4A100低Gbps实测分开，offload/window/内存与最终质量费用保。R159标准6/R161 Ch36窄PRE/SAVE完整自读/R163实际POST通过。[必要PDF证据与精确稿](../_sources/daily-20261117/EVIDENCE_LACCO.md)。

### [SWAM: Saliency-Weighted Asymmetric Merging for Efficient Vision Transformers](https://arxiv.org/abs/2611.18057)

exactv1III–VII/Alg1/TI–V必要，maxsaliency乘性保护限positivecosine，负sim不继承；只有firststage rollout监督，后层不经离散rank反传。baselineCE-vKD/head/EMA不齐，TIV单seed无完整twofactor归因；CIFARconservative−.01反allpositive，2seedSD非CI，单GPUbatch128吞吐非单请求SLO。R162标准5/Only通过，保有限合并接口不授无损配置。[必要证据与处分](../_sources/daily-20261117/EVIDENCE_SWAM.md)。

### [Zero-SM NCCL: A Systematic Guide to Designing and Deploying SM-Free GPU Communication](https://arxiv.org/abs/2611.18075)

exactv1III–VI/TI–II必要，puremovement不支持reduce，stream→proxy/RDMA→consumer依赖registeredwindow/plugin先payload后signal；graph固定wait不能沿普通递增序号。基于NCCL2.32.3+未release特性，pairedblocks/shapeproxy/shim身份、FSDP对强symmetric与hostbound小消息退步、PP主要rendezvous及$/15T估算保，不授全图容错/所有部署净速。R164标准6/R165 Ch36窄PRE/SAVE完整自读/R166实际POST通过。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_ZERO_SM.md)。

### [TelePhysica: Agentic Reconstruction of Physically Interactive Scenes](https://arxiv.org/abs/2611.18078)

exactv1§3–5/T1–3/AppA必要，normalabs恢复精确题名；95阶段候选/最终85不同口径保，81静置不等49动作，闭环增加多次提交/工具费非等预算控制。材料prior非辨识、simtrajectory非现实GT、7primary+2CF共53视频不等100scene全video；rigidproxy/cloth反侧不冒经典物理新机制。R167标准6/R168Only通过，保有限preflight错误剖面与proxy-vmotion反证，不冒已有覆盖/可迁移单图验收配方。[必要证据与处分](../_sources/daily-20261117/EVIDENCE_TELEPHYSICA.md)。

### [Two-Clustering Regime of Token Dynamics in Causal Attention](https://arxiv.org/abs/2611.18088)

exactv1§1.1/2–6/C1–C9声明+C9短proof/E1statement/D8必要，未全proof；形式C1仅子序列返回/固定transverse profile内例外，不采主稿globalconvergence/全空间唯一措辞。C7需DDSC强于(6)，λ正非独立充分、负λ构造不涵=0；投影flow非真实RMS residual更新恒等，toy200/5000blocks与旧LoRA表不授LLM训练因果。R169标准6/Only通过。[必要定理采用边界](../_sources/daily-20261117/EVIDENCE_TWO_CLUSTER.md)。

### [Deep Latents, Long Memory: Latent persistence explains temporal correlations in transformer activations](https://arxiv.org/abs/2611.18089)

exactv1§1.1/2–5/C必要回归-probe-controls/F/G/J/K/L，未C全encodingmaps；projection后重算点积不跑模型任务因果，selectedlongest/largeeffect与a-control范数/activewindow不匹配。sequencewideplateau与mean移除后半网饱和、EV未center且排massive、无clip仅Gemma9B控制保，FDT为未来非已证。R170标准5/Only通过。[必要几何测量证据](../_sources/daily-20261117/EVIDENCE_LATENT_PERSISTENCE.md)。

### [VEPO: Mitigating Multilingual Hallucinations in LVLMs via Visual Evidence-guided Preference Optimization](https://arxiv.org/abs/2611.18096)

exactv1§3–6/Alg1/T1–3与图文字，未图像素；samey跨imagecondition非standard同条件DPO，relative差不保两边absolute。Englishattentionmask未有可答性GT、Hi额外English1:1/Hi-only与FrSFT反退、单run/randommask非fullfactorial和layer仅图例保。R171标准5/Only通过，不将proxy证据等级当真实grounding或语言无损保证。[必要证据与处分](../_sources/daily-20261117/EVIDENCE_VEPO.md)。

### [Contagious Fingerprints: When LLMs Inherit Another Model’s Identity](https://arxiv.org/abs/2611.18104)

exactv1仅安全§3/4聚合/§7检验与普通closedvalidation/8–9，不采用风格欺骗或规避优化。实际history/config-conditioned reference是null前提，near-time窗口未测、provider drift会破可交换性；固定score/horizon、单回合功效界与16ref费用分责。FPR .056的CI容>.05、被选模型人口/baseline反侧及tools未执行保留，不签供应链身份或全能力。Ch66仅参考分布消费接口深入，R172 Source/R173 PRE/SAVE完整自读/R174 actualPOST。[安全证据与精确稿](../_sources/daily-20261117/EVIDENCE_LINEUP.md)。

### [Folding Language Models into Themselves](https://arxiv.org/abs/2611.18113)

exactv1§3–6/T1–4/4.6/AppD，邻层首层base+逐步差额bank与gate分责；finitebias只是近onehot不严格保函数，全student训练/完整teacher与造数费用保。同recipe拓扑/门控控制不能拼成不同配方的完整因果表，GPQA/mixture反退、存参不免FLOPs/KV。仅Ch17接口深入，R175Source/R176PRE/SAVE完整自读/R177POST。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_CONCERTINA.md)。

### [Evaluating Language Models as Spatial Priors for Object-Goal Navigation](https://arxiv.org/abs/2611.18123)

exactv1限定§3/4/5.3/6.1/7.1–4/9；同距离方向/字段矛盾/重排序控制支持likelihood不只读几何，条件anchor正例又反驳模型完全无空间关系。16²格排序成本是已知room/door/category下开格面积，不含运动/遮挡/识别；R同scan/door人口与smoothing换支持、真实counter反侧保。R179标准5/Only，不把wall阈值、坐标失配或局部先验差推全LLM/闭环nav结论，不冒已有覆盖。[有限证据与处分](../_sources/daily-20261117/EVIDENCE_SPATIAL_PRIORS.md)。

### [EcoVGGT: Pinned-Key Inference for Efficient and Streamable Feed-Forward 3D Reconstruction from Long Videos](https://arxiv.org/abs/2611.18099)

exactv1 EcoVGGT不回投v2新名；§3–5/T1–5/S1/S2/S3 Metrics+CI/S6必要含Prop1证明/S11，分解精确性仅同restrictedkeys与camerahead同读，不是fullattention无损。在线重pin/scale/lookahead、4k短视频人口/GTalignment、π3相对误差及KITTI漂移、score跨backbone失效均保。Ch23仅闭图分解与缓存版本接口深入，R178Source/R180PRE/SAVE完整自读/R181POST。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_ECOVGGT.md)。

### [Muon Attains O(ε−3) Iteration Complexity under Shuffling](https://arxiv.org/abs/2611.18124)

exactv1§2–5/C/D3及B完整失败证明；正面只核假设/statement不冒全A证明。∀固定β∃problem、受限epoch内恒步长/递减类、rescalegap1/N²，非每个问题失败。NS/BF16实际另域、变batch/N改预算与梯度、GPT2结构/单seedgrid训练loss不授全LLM调参或ε阶同费用。Ch28只次序/跨epoch动量接口深入，R182Source/R183PRE/SAVE完整自读/R184POST。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_MUON_SHUFFLING.md)。

### [On the Limits of Sufficient Explanations](https://arxiv.org/abs/2611.18163)

exactv1通用structured/text分类§3–4.6/A2/A9与§5定义/SST2；co-bound见证使全域解释不存在，wholeinstance平凡存在不保短/有信息，deletecriterion与跨context量词分责。M是最坏局部upperbound非平均最高，groundtruth relation图非实际模型失败，不采用科学应用表。Ch66只量词/选择关系接口深入，R186Source/R187PRE/SAVE完整自读/R189POST。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_SUFFICIENT_EXPLANATIONS.md)。

### [Compiling Specialized GPU-Initiated Networking](https://arxiv.org/abs/2611.18145)

exactv1§4–6/A/T4/A1–2/T5–6/C/D必要，sendercompletion与receiverpublication先分，再按orderedtransport/issuergrid/reuse与容量编译；框架声明非自动真值。EFA先retire额外RTT、大payload收敛/纯stream反侧、TTFTp95更差、fused慢/更优TP部署及全费均保。Ch36已有语义不重写，Ch49仅编译接口深入，R185Source/R188PRE/root窄授/SAVE完整自读/R190POST。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_OBALETH.md)。

### [ESI: An Embodied Self-Improvement Flywheel for LLM–VLA Agents](https://arxiv.org/abs/2611.18176)

exactv1§3–6/B2–4/B6–8/C必要，局部有效actual行为可跨controller连续，语言fallback与validprefix另界；reported三roundpolicy固定prompt/skill，不证三路径自主飞轮。197实际/taskmean、rollback后版executor/timeout及availableScore、transferfollowupselection/orderreplacement与selectedtokens分母反侧均保。Ch26保纯来源分支、只三边界接口深入，R191Source/R192PRE/SAVE完整自读/R194POST。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_ESI.md)。

### [Dancing Tokens on the Vocabulary Network from LLM Generation](https://arxiv.org/abs/2611.18248)

exactv1完整Results/Discussion/Methods，supp只主文报告不冒独核。相同协方差null也heavy-tail、同multiset shuffle与2prompt边移除削弱静态图生成器解释；原rawgreedy/nochat、top256lens与事后settling、同序列重复统计不授真实correctness。R193标准5/Only，不采科学类比、在线monitor/剪枝或“实际沿动态图”因果，保有限反证而不冒已有覆盖。[必要证据与处分](../_sources/daily-20261117/EVIDENCE_DANCING_TOKENS.md)。

### [From Bytes to Behavior: Request-Level Attribution from Live GPU Hidden States](https://arxiv.org/abs/2611.18272)

exactv1仅安全权限/证据质量§III/VI-B–E/VII，不采用获取/定位hiddenstate操作。nonmodifying不等forensicneutral；byteexact仅实验室参考，规范化读数非总为rawresidual，未测平台不写失败。142选择prompt/keyword拒答label非harmfulness，FPR.282/ECE.160与小subset宽CI保；collector相对默认prefill约15000×，不以46–192泛比抹费用。R196安全标准5/Only，无Books collector/监控recipe。[安全证据与采用域](../_sources/daily-20261117/EVIDENCE_GPU_FORENSICS_SAFE.md)。

### [Structural Self-Teaching for Compositional Generation in Unified Multimodal Models](https://arxiv.org/abs/2611.18261)

exactv1§3–5.3/T1–7/A1–3/C2–3/D3–4/F；softsupport非segGT、重叠canvas幅度非calibratedconfidence，BAGEL读hidden不统一x0。λ同bench挑选、10h离线提取/Flash限制、persistentkeep与uniform/shuffle控制、Verb及allatomCI反侧齐；oracle诊断与generation权限不同。Ch24只双通路/撤除接口深入，R195Source/R197PRE/SAVE完整自读/R198POST。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_STRUCTURAL_SELF_TEACHING.md)。

### [Right Token, Right Time: From Per-Token Gating to Trajectory-Aware Activation Steering](https://arxiv.org/abs/2611.18274)

exactv1§3–4/B/C1–2/A2Jury/E，限定detox/emotion/utility，未D模板。Interiorlinearbox非完整LLM稳定，fixedbias理论不直接解释每cell重校；期望rate非request硬cap，CFP-vPI不同随机化/时序不全归memory。P-only有限控制、fearutility反退及FLOP估算非wall保。Ch17只token时钟/频率接口深入，R199Source/R200PRE/SAVE完整自读/R202POST。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_TRAJECTORY_STEERING.md)。

### [PrivacyPR: A Dataset of Real-World Privacy Fixes for Benchmarking Privacy-Aware Code Review](https://arxiv.org/abs/2611.18293)

exactv1II–IV安全评价；keyword/yearcap/smallclean选择与LLMscreen-description-judge共享，细字段低κ不全标签可靠。反转fix与forwardfix13–21%误称已知defect、nonfix不全trueFP保；repoaccess/multicall/预算一起变不唯一归访问权限，3.6–5.2min/$.14–.18对14s/$.013非同费。R201标准5/Only，不采具体漏洞操作或通用privacyreview门槛，不冒已有覆盖。[必要证据与处分](../_sources/daily-20261117/EVIDENCE_PRIVACYPR.md)。

### [Experts Across Schemas: Agent-Guided Mixture-of-Relational-Experts for Cross-Database Generalization](https://arxiv.org/abs/2611.18315)

exactv1§3–5/A与B首段cost，限定一般跨schema foundation。Router不直接读值但poolquery读rowhidden；metadata/age与label相关、router梯度受label，LODO目标全参FT与外部encoder不同权限。Profile统计时窗未闭、T3微差/noFK反侧、batch64口径与全费保。Ch21只metadata/内容双输入深入，R203Source/R204PRE/SAVE完整自读/R206actualPOST。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_MOREGT.md)。

### [VelServe: Taming Decode Jitters in LLM Inference with Tail-Calibrated Scheduling](https://arxiv.org/abs/2611.18392)

exactv1II-B/C、III/IV/B/C/H/K必要，8kfit与200krank、fmin不可吸收stall/起始floor与allarrival分母分开；V4固定margin可匹配、PD35.1%仍远低90、单pair无variance与TTFT反侧保。Qwen100min是有限工作点，单卡V4shard非完整生成质量。Ch56只policy-conditioned residual校准闭环深入，R209Source/R210PRE/SAVE完整自读/R213POST。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_VELSERVE.md)。

### [CoPre-MoE: Consolidating and Preserving MoE for Multimodal Continual Instruction Tuning](https://arxiv.org/abs/2611.18417)

exactv1§4–5/T1–5，diagmoment代理不授全最优，重复压既有近似/增长keys与privatecore、旧keyfreeze非归一化行为恒定。equalmerge BWT更好、逐task反退、SAME参数更少与runtime长度/总费未闭保。Ch21只多来源key-v压缩operator身份深入，R211Source/R212PRE/SAVE完整自读/R216POST。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_COPRE_MOE.md)。

### [JVT: Just Video Transformer makes pixel-space video diffusion simple](https://arxiv.org/abs/2611.18549)

Source由same sole先行R205实际§3–4/A1–4必要，作者完整消费限定后比较Ch24；register单独未必增质/RG额外forward、patch前端省算非fullnet同比、UCF含test/FVD分母与Pi3X伪标同源评价保。R214 Only，仅保架构配置质量成本证据，不冒已有具体算法覆盖或跨域物理真值。[限定与Books判断](../_sources/daily-20261117/EVIDENCE_LATE_SAMPLERS.md)。

### [Elliptic Sampling: Optimal interpolant schedules for Gaussians and Beyond](https://arxiv.org/abs/2611.18542)

Source由same sole先行R208实际§2–7/J/N4必要，作者完整消费限定后具体owner比较；exactscore/obliviousspan类、endpointnormalized非scalarminimizer、stronglogconcave另collocation/approxscoreopen、κ1退trig/heuristic与grid全费均保，不冒全proof/墙钟最优。Ch24只center-width与有限query复杂度接口深入，R215PRE/SAVE完整自读/R218POST。[限定与精确稿](../_sources/daily-20261117/EVIDENCE_LATE_SAMPLERS.md)。

### [Restoring Diversity in Distilled Image and Video Generators by Probing Activations](https://arxiv.org/abs/2611.18550)

Source由same sole先行R207必要，作者完整消费后比较PCA/DC/ReSeed完整链；PR非capacity/唯一根因，random同能量更diverse但quality劣，teacher每prompt25轨迹/PCA与多模型质量反侧保。原Only要求通用规律过严，经R214指出后定点纠正；Ch24仅同架构teacher内部参照→student首步block→后缀consumer深入，不搬全recipe。R217修订PRE/SAVE完整自读/R220actualPOST。[限定、改判及精确稿](../_sources/daily-20261117/EVIDENCE_LATE_SAMPLERS.md)。

### [LeCat: Measuring LLM Category Learning from Pretraining Data](https://arxiv.org/abs/2611.18419)

exactv1§3–6/B1/B3/E必要，ordering是相对token代理，开放corpus多数弱相关不因果；两fictionalpair的混合表达有有限干预，265相关checkpoint CI不代重训seed，2.1M-v21M/all仅一次及validator身份冲突保。R222标准5/Only，不把真实stereotype当事实或通用mix，不冒已有覆盖。[必要证据与处分](../_sources/daily-20261117/EVIDENCE_LECAT.md)。

### [The State Is Not the Bottleneck: A Paged-State Gated-DeltaNet Tile on a Tri-Mode Multicast Mesh, Bit-Exact from RTL to Silicon](https://arxiv.org/abs/2611.18422)

exactv1§5/6/7.2–3/8/9必要，state13%只customb1单layer；wholemodel流量维度计算、full-layer board syntheticweights与kernelrealinputs、sim150MHz-vboard75MHz、早burst快结果predatesrepairs均分账。Shiftlimit漏饱和与四修复/positiveslack仍失败实际核，不授全硬件正确、真实modelquality或功耗实测。R223标准6/Only，保局部可行性与失败-修复证据。[必要证据与处分](../_sources/daily-20261117/EVIDENCE_PAGED_STATE_TILE.md)。

### [Training Reasoning Models in Simulation to Natively Use Real Robots](https://arxiv.org/abs/2611.18562)

Source由same sole先行R219实际§3–5/A/C/G必要，作者完整消费后比较Ch26。PoseJSON/IKcontroller仍在、all0/all1丢组与episodecredit/异步旧policy、π不同checkpoint/data/control、sim已训同task的新robot30共享trial、BF16能力-vNVFP4速度及全费均保，科学演示不采用。R224 Only，保有限RL可行性不冒通用控制/无harness或真实安全。[限定与具体Books判断](../_sources/daily-20261117/EVIDENCE_WAFER_PEAR.md)。

### [WaferTetris: Efficient Freeform Mapping on Wafer-Scale Accelerators](https://arxiv.org/abs/2611.18527)

Source same sole R221 exactv1§2–5/7/A，作者完整消费后具体owner比较；WSE2仅WSE3缩fabric、MCM执行假设/floorplan仍在、aggregateTPS-vperuser与profile/compile全费保，不采科学stencil或窗后v2。Ch49只produce/consume/transit共享门深入，R225PRE/root窄授/SAVE完整自读/R226actualPOST。[限定与精确稿](../_sources/daily-20261117/EVIDENCE_WAFER_PEAR.md)。

### [Black-Box Uncertainty Quantification for Large Language Models via Ensemble-of-Ensembles](https://arxiv.org/abs/2611.18453)

exactv1§3–4/5.1–5.5/A1.1完整proof/B/D/H/I必要，UA/M纠偏只perturbation人口target，有限矩阵可非PSD/clip改无偏性，不授Bayesianbridge、两head真实语义独立或自动澄清/检索。MatchedB池变化、headline400-v10、proxylabel/经logistic ECE与基率反侧保。Ch66仅有限M泄漏接口深入，R227Source/R228PRE/SAVE完整自读/R229POST。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_ENSEMBLE_UQ.md)。

### [Callo: Serving Cache-Miss Requests with Speculative Decoding on Invalidated KV under Prefill-Decode Disaggregation](https://arxiv.org/abs/2611.18459)

exactv1§4–6/A/C/E1–3及§7必要。旧KV仅proposal，exact PD重建/全部转移且无error后才验证，原注册块/scratch与reader寿命、prefixhash和逐步role分责。TP1/bf16KV实装，sameverify不等另一batch逐字；completed人口/transfer-vspec/额外2–6%与96GPU模拟保。Ch48仅失效草稿状态到可信KV的handoff接口深入，R230–231/SAVE完整自读/R233 actualPOST。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_CALLO.md)。

### [Do Verifier Judgments Survive Abstraction? Measuring Verification Transport for LLM Agent Evaluation](https://arxiv.org/abs/2611.18471)

exactv1§3–4/5/B/C/E2/F/G必要。marker删除原证据而非保义summary、delegation无实际worker；各nativecorrect人口/错判-v无判、RRR/RDR不同分母及requery恢复反侧保，不独归因provenance。Ch82具体report非重取证/rawtraces与verifierview/预算完整链承载，不冒已有exactbenchmark。R232标准6/NC。[必要证据与具体owner](../_sources/daily-20261117/EVIDENCE_VERIFICATION_TRANSPORT.md)。

### [Interactive Program Induction with Language Model Priors](https://arxiv.org/abs/2611.18485)

exactv1必要方法/关键对照及C1 PAC proof，未冒全proof。固定oracle/函数与iid集合、类mass目标和实际SNIS/temperature近似分开；错误prior/漏候选、μ另10seed制备、visible1时32B重建.342→.280、调用及跨cluster wall边界保。R238标准6/Only，不能由条件界给通用Agent query准入。[必要证据与处分](../_sources/daily-20261117/EVIDENCE_PROGRAM_INDUCTION.md)。

### [MMFlash: Faster Speculative Decoding for Vision-Language Models](https://arxiv.org/abs/2611.18482)

exactv1§4–6/C1/D1–3/E1/T8必要。固定prefix有无图像KL与entropy/miss/survival合门非唯一归因；target重生成同900k训练与teacher费不抹，H200低并发decode不授serviceSLO，Video9B τ增但倍率下降/训练额外费保。Ch48仅模态counterfactual敏感度作为credit输入深入，R236–237/SAVE完整自读/R239 POST。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_MMFLASH.md)。

### [TradeGauntlet: Evaluating Compliance Controls for Autonomous Trading Agents](https://arxiv.org/abs/2611.18493)

exactv1仅§3测量/合法任务、§6aggregate/§9误阻/§10–11限制，未采用搜索规避、响应拟合、参数策略与操作附录。gate-detector耦合、freshdecision非fixedorders、7–8% invalidpairdrop/fills费用、CI跨0非无损、D非profit或合规因果保。R240安全标准5/Only，不改为通用金融控制。[安全证据与处分](../_sources/daily-20261117/EVIDENCE_TRADEGAUNTLET_SAFE.md)。

### [ARCHER: From Rationale Imitation to Executable Reasoning in Small Language Models](https://arxiv.org/abs/2611.18494)

exactv1§3–6/A3.5–6/A4.3–8/A5/C/F/G必要。typed OBS是真目标变化，但serializer只声明/未证明泄漏，artifact全保-v训练过滤、needproxy/weighted非词典序与softgate/A5-G objective身份差保。默认单seed、M5Pro MLX/MPS与全部训练/调用费不混生产部署。R241标准6/Only，局部算术编译/softreward不足移植通用规则，非现书已有该算法。[必要证据与处分](../_sources/daily-20261117/EVIDENCE_ARCHER.md)。

### [Can Mechanistic Interpretability Help Explain LLM Agent Failures? A Case Study on Web Element Hallucination](https://arxiv.org/abs/2611.18514)

exactv1§4主要测量/§6/限制，仅安全评价，不采用操作附录、模板或全SAE。标签“不在给定actionlist”不等world不存在；sameepisode split非跨harness，selected fix/break分母不同、AUC非knows或因果、counterfactual38%与漂移/有限SAE负结果保。R242标准5/Only，不发布MI修复recipe。[安全测量与处分](../_sources/daily-20261117/EVIDENCE_WEB_MI_SAFE.md)。

### [Alignment by Socialization: Learning Tradeoffs Under Selection](https://arxiv.org/abs/2611.18531)

same sole先行R234必要§3–7/8.3–4/C1–2/E2.1–5/G3，作者完整消费，不重复Methods。commonstate/continuum/allornone及固定linear类限制、nH反转-v√nH首违反/M固定、graded或独立状态反侧保；小网络实验及真实LLM仅proposal不升级。R243具体Only，不因理论或未测LLM本身否贡献，也不将模型率当真实alignment配方。[限定与Books判断](../_sources/daily-20261117/EVIDENCE_SOCIAL_HARNESS.md)。

### [ModHarness-RL: Recasting Harnesses as Learnable and Evolving Programs for Agentic RL](https://arxiv.org/abs/2611.18533)

same sole先行R235必要证据，作者完整消费后具体owner比较。固定compression-v随policy演进steer分两钟，retrospective trigger非counterfactual、重复小gate非单调保证，evalSD非trainseed、teacher及prefixcache回放/3of4仅省prefill全费保。Ch75只压缩器/策略与新rollout资格接口深入，R244PRE/SAVE完整自读/R247 actualPOST。[限定与精确稿](../_sources/daily-20261117/EVIDENCE_SOCIAL_HARNESS.md)。

### [StreamEmbed: Real-Time Indexing from Pixels for Screenshot Retrieval](https://arxiv.org/abs/2611.18516)

exactv1§4–6/T4–6/C–F必要，official Atom恢复精确title。lastrecompute snapshot门不是相邻帧门，旧位置跨依赖近似、suffix每次重算不使exact；refresh无误差界/训练spatial非所有temporalstale、Conv3dlinear分项/逐history与其它encoder反侧、record级R与合成五年/SSD全费保。Ch23只近似cache读口深入，R245–246/SAVE完整自读/R249 POST，不采屏幕隐私授权/硬实时。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_STREAMEMBED.md)。

### [Mutable Inference: Architecting LLM Accelerators for Inference-Time Learning](https://arxiv.org/abs/2611.18523)

exactv1§3–5.4必要完整，forward/backward对应量化version但stalegradient施最新master非同步轨迹；逐层version非整model快照，software最大lag-vhardware最新合格版不等同轨迹。16Books3的99.34%是NLL改善保留分母，单序prefill/映射模型与模拟而非批服务/实芯；178MB外master/stash/8.5GB概率traffic、能耗/面积增与edgeLoRA.93反侧保。Ch49仅未来reader/发布-v回收/暂停归约版本接口深入，R250标准/R251PRE/root窄授/SAVE完整自读/R252actualPOST，不授ITL免费。[必要证据与精确稿](../_sources/daily-20261117/EVIDENCE_MUTABLE_INFERENCE.md)。

## 5. 缺口与下一步

候选普通待办与共享写位：无。118家族证据/处分及必要书稿改动已逐项闭合，终稿日级独立验收R253通过。HARDTESTGEN cross-list/细节扩写经R14关闭；17338 ACL October、17495 Redwood Sep10同core排窗，不扩旧日、不留本窗采用队列。后者所读证据保留，只在具名新的重要事件出现时按真实归属恢复。

本窗终态保留项（外部来源）：Meta research缺可读日期目录；Google Pubs仅年度、缺Nov16公开切片；Hunyuan已有平台Stop不访问、不重试或换入口。三项均不支持候选、正面证据、Books、正面覆盖或无遗漏断言。定点重开条件：用户提供或正常公开、可核身份和日期的Nov16目录切片或具名原件；这是可接受替代，收到后只恢复对应源/材料，不重跑其他日期。必要候选正文均已取得，未把普通未读改称外阻；这些来源限制不等Coverage通过。

## 6. 复核

复核者：root（R1–R6独立非作者）及nov17_sole_continue（R7起接续独立非作者）；作者nov17_fresh。

结论：通过

nov17_sole_continue实际日级审读全六部分，R253 DAY通过；来源/资格、全118候选证据/处分、57项实际写入与前后衔接均复用有效独立层并对齐终稿，不由作者自签。完成态实际FINAL另见同一REVIEW后到记录。

已有效的实际范围见[REVIEW](../_sources/daily-20261117/REVIEW.md)：root R1–R6完成首批3官方/论文证据与处分、批A准入与共同错误收紧；接续sole R7起复用这些层并逐项核必要证据/具体owner与PRE，所有已经整合的改动另作SAVE后的真实完整局部POST，不以拟稿代写入。7篇由same sole先行必要Source（18527/18531/18533/18542/18549/18550/18562），作者完整消费其限定后作Books比较，再由sole核具体处分/实际写入，未声称第二遍全部Methods。

来源复核实际核主题query/start0/230完整返回与无下一页、12类normal recent各Mon16正文至Fri13停止、官方有界目录及hero-date日期尾差；R248精确dt identity对116/116 arXiv候选join，非按submitted时刻归窗。17338/17495具名早稿排窗、旧ID实变与三v2精确范围均保。Meta/Pubs/Hunyuan只验限制与隔离，不授来源覆盖。

准入/排除范围：批B84/84完整题摘实际独核（64拟P与20原N）；批A12 N的有效独核层齐备，收紧的benchmark/组合误收理由保留，不以比例删候选；36补差的19拟P完整题摘独核，其中17566因组合无新增机制改N，其余18准入通过并已完成必要审阅。补差17原N按范围、benchmark、组合、具名安全/反证含糊项分层实际核11（17549/17768/17870/18064/18098/18230/18279/18298/18370/18395/18543）；未独读余6（17589/17682/17793/17821/17917/18346），不把分层抽检称全量排除验证。安全信号只在安全评价/防御采用域审足，不录操作方法；具名理论纠错如17883的反例局部独核，未将一界失效扩为全规则失效。

2026-11-20终稿机械检查：118候选行/118证据段标题及URL逐项对应，57整合/17已有覆盖/44仅报告、23不同整合章；202处本地引用存在，V3与限定git diff --check通过。机械检查不替代日级语义验收，也不表示论文所有主张获证或实验已复现。
