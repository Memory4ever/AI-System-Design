# Daily Research — 2026-12-02

**规范：** V3
**窗口：** 2026-12-01 ～ 2026-12-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T09:09:40+08:00

## 1. 结论

本窗使用实际标明 12 月 1 日的 arXiv 公告，不把日期归档页的空响应当零。窄主题和跨切片归并后，共审阅 **46 个唯一家族**：arXiv 33 个新家族、10 项实质修订或早稿扩展，另有 3 项厂商发布。28 项标准审阅、18 项深入审阅；旧家族不重复评分。星期三无到期 Weekly。

书稿只采用三条有原件和写后复核的更正：Ch49 不再让空缓存突发代表稳态容量；Ch66 先用不动作负控单测风险判据，再固定轨迹换评分器；Ch84 要在执行者交还时同时撤销队列里的旧请求权。其他量化、调度或训练对照只在其测量口径内成立。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/index/)卡片上沿 11-24 至 11-20；点查[变更](https://developers.openai.com/api/docs/changelog)、[12-01 公司公告](https://openai.com/index/openai-aws-reinvent-2026/)和[退役日期](https://developers.openai.com/api/docs/deprecations)。 | 已检查 | 云接入合作的公告不是可验证的新 Agent runtime 设计；旧模型预告退役不是本日新论文或新设计证据。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)上沿 11-30；核 [News](https://www.anthropic.com/news)邻接和 Skills 具名原文。 | 已检查 | 置顶 Skills 源文是 10-22；页面日期不能覆盖各原文日期。 |
| SRC-GOOGLE-AI | [Google Research 博客](https://research.google/blog/)、[公开论文目录](https://research.google/pubs/)与 [DeepMind News](https://deepmind.google/blog/) 12 月近端。 | 受阻 | 可见当日报道属暂停学科；目录无完整日级论文清单，指定家族继续停查。 |
| SRC-META-AI | [Meta Research](https://research.meta.ai/)可核近端模型卡和 [旧 FAIR 论文入口](https://ai.meta.com/research/publications/)。 | 受阻 | 可见卡片到 11-09/11-06 一段；旧入口返回不可用，缺 12-01 官方完整切片。 |
| SRC-QWEN | [Research](https://qwen.ai/research)与[可见首页](https://qwen.ai/home)，[云模型更新](https://docs.qwencloud.com/changelog/models)上沿 11-25；[Code 公告](https://github.com/QwenLM/qwen-code/releases.atom)核 1948bd1f 及后续 tag 的北京时间边界。 | 受阻 | 研究原页未给可核日目录；Code 原件可审。 |
| SRC-DEEPSEEK | [官方新闻/研究切片](https://deepseek.com/en/news/)至 09-10 新闻、06-24 研究，[API 更新](https://api-docs.deepseek.com/updates/)近端。 | 受阻 | 直取限流，官方可见列表不能证明当天整个研究组没有新增。 |
| SRC-MOONSHOT | [研究博客](https://www.kimi.com/en/blog/)10-24→07-16，[平台博客](https://platform.kimi.com/blog)及 [Code Atom](https://github.com/MoonshotAI/kimi-code/releases.atom)至 fae5dad、dae55c9 和两枚 Desktop tag。 | 已检查 | Desktop 预发行渠道与稳定分发分开。 |
| SRC-TENCENT-HUNYUAN | 维持既有停查，不访问该组或替代路径。 | 受阻 | 不记零命中。 |
| SRC-ZAI | [官方研究目录](https://www.zhipuai.cn/zh/research)近端 GLM5.4 11-22，点查[正式发布](https://docs.z.ai/release-notes/new-released)。 | 已检查 | 不把页面编辑算作模型公布。 |
| SRC-BYTEDANCE-SEED | [Paper](https://seed.bytedance.com/en/public_papers)上沿 11-14→11-08，[Research](https://seed.bytedance.com/en/research)及[VeOmni](https://github.com/ByteDance-Seed/VeOmni/releases.atom) 0.1.14（11-26），另核音频两条具名线索。 | 已检查 | Seed Audio 研究宣布与 API 上线不同；TTS 目录没有清楚的 12-01 机制增量原稿。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)11-11→11-09；[发行列表](https://github.com/PaddlePaddle/ERNIE/releases.atom)可见 4.5 为旧事件。 | 已检查 | 未见当窗新系统研究。 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/)公开卡、[MiMo-Code](https://github.com/XiaomiMiMo/MiMo-Code/releases.atom)上沿 v0.1.18（11-27）。 | 已检查 | 无日期卡不能支持全站完整判断。 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)11-26→11-11，[中文博客](https://www.minimaxi.com/blog)11-28→11-24，[Agent 技术博客](https://code.minimax.io/docs/techblog)近端 11-17。 | 已检查 | 当日页面渲染字段不是新发布。 |
| SRC-ARXIV | [批次、主题和停止依据](../_sources/daily-20261202/DISCOVERY.md)；12 类实际 Tuesday 1 December 公告按主题切片、交叉归并和修订检查。 | 已检查 | 日期 catchup 不作为覆盖凭据，也不宣称宽列表全部入选。 |
| 表外：[StepFun](https://www.stepfun.com/step-5) | 具名线索，点查该厂商发布、产品原件与相邻渠道。 | 已检查 | 不以产品页的 “today” 推全球首发日期或权重已开。 |
| 补检：[日期主题检索](https://www.google.com/search?q=%222026-12-01%22+LLM+training+inference+agent+research) | [两种日期表述和具体回查](../_sources/daily-20261202/DISCOVERY.md)，仅看首批结果。 | 已检查 | 日期索引和第三方模型条目仅作发现。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Qwen Code nightly 1948bd1f](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.1-nightly.20261201.1948bd1f) | 2026-12-01 | 重要修订：释放旧请求的事务边界，以及授权前处理的并行与顺序消费分离，不重复评分。 | 深入完成 | 整合：`AGENT-PLATFORM` [Ch84 恢复与执行权](../../../../books/part-07-agent/84-agent-platform.md#长任务恢复依赖-event-log而不是-transcript)。 |
| [Kimi Code canary fae5dad](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai%2Fkimi-code%402.9.0-canary.20261201075753-fae5dad) | 2026-12-01 | 重要修订：模型请求视图不消费未配对的调用，只读恢复视图不据此接管执行，不重复评分。 | 深入完成 | 仅报告：现有生命周期、原始证据和请求投影分责，记录该版本的行为边界。 |
| [Step 5：厂商技术介绍](https://www.stepfun.com/step-5) | 2026-12-01 | 对齐同一 harness 改变 DeepSWE 的 Preview 比较分母；作者报告新版成功率提高且输出用量降低；1+2+2=5。 | 标准完成 | 仅报告：厂商的发布与受限评估案例，无新版内部机制可吸收。 |
| [EnvOpt](https://arxiv.org/html/2611.41901v1) | 2026-12-01 | 将失败轨迹显式映射到可执行训练环境、验收信号和下一轮训练；2+2+2=6。 | 标准完成 | 仅报告：Ch27 的数据和任务验收合同不变，留存闭环实例。 |
| [MExAS](https://arxiv.org/html/2611.41869v1) | 2026-12-01 | 穷举集合的已见、已识别和自称完整须分别衡量；2+2+2=6。 | 标准完成 | 仅报告：Ch76 的检索与消费分责不变，采用固定语料的评估反例。 |
| [Seen Is Set in Stone](https://arxiv.org/html/2611.41883v1) | 2026-12-01 | 有些看似读取的操作会改变之后允许的写入；2+1+2=5。 | 标准完成 | 仅报告：Ch78 维持效果授权原则，受限规则作为反例。 |
| [SuffiCE](https://arxiv.org/html/2611.41420v1) | 2026-12-01 | 延迟应用摘要，同后缀重放把压缩的局部责任与任务总奖励拆开；2+2+2=6。 | 标准完成 | 仅报告：保留受限训练案例，Ch75 不改。 |
| [Where Self-Evolving Memory Systems Lose Their Gains](https://arxiv.org/html/2611.39847v1) | 2026-12-01 | 记忆改版需分无改动重评波动与同题净回归；2+2+3=7。 | 深入完成 | 仅报告：Ch77 已区分派生记忆与回归；受测对照未证明通用变更策略。 |
| [Muon-LoGo](https://arxiv.org/html/2611.39929v1) | 2026-12-01 | 矩阵分片近似的在线监控不能替代跨分片几何；2+2+2=6。 | 标准完成 | 仅报告：Ch37 衡量并行代价的约束不变，留局部/全局混合策略。 |
| [When Local Guarantees Do Not Compose](https://arxiv.org/pdf/2611.39149v1) | 2026-12-01 | 共享预算绑定时局部保证不组合，重新选择后要新认证样本；2+2+3=7。 | 深入完成 | 仅报告：Ch81 的全链约束与独立验收原则有效；保留依赖闭包/重新认证的受限形式。 |
| [Rotation Is Not Enough](https://arxiv.org/html/2611.40896v1) | 2026-12-01 | 平衡选项槽位不打散环状先后；用同一置换族审计会漏掉保留结构；2+2+3=7。 | 深入完成 | 仅报告：Ch66 已要求独立打乱/配对口径；留非覆盖维度的反例，不定通用审计集合。 |
| [Sampler Replay](https://arxiv.org/pdf/2611.41862v1) | 2026-12-01 | 训练前向可采用已部署 sampler 值，反向仍是可微代理；2+2+3=7。 | 深入完成 | 仅报告：与 Ch31 同算术对齐互补，未证真实异步或梯度正确。 |
| [Derivation-Certificate Memory under Silent Environment Drift](https://arxiv.org/html/2611.40585v1) | 2026-12-01 | 没有变更事件，派生记忆也可用读取前重新验证来源前提；2+2+2=6。 | 标准完成 | 仅报告：Ch77 的派生事实有效性不变，保留无通知漂移案例。 |
| [PrefixChain](https://arxiv.org/html/2611.40264v1) | 2026-12-01 | 循环状态覆盖旧前缀，增量 checkpoint 需要锚与依赖回收；2+2+2=6。 | 标准完成 | 仅报告：Ch45 的状态身份不变，留存受限 checkpoint 编码分支。 |
| [KVSeal](https://arxiv.org/html/2611.40469v1) | 2026-12-01 | 常见 BF16 指数用短码，page 可保原值而改变驻留格式；2+2+2=6。 | 标准完成 | 仅报告：Ch47 的逻辑页原语不变；保留对存储与算术分责的实证。 |
| [SplitVerify](https://arxiv.org/html/2611.39543v1) | 2026-12-01 | 多 query 复用使 host KV 可在 CPU 与 GPU 分摊同一次完整验证；2+2+2=6。 | 标准完成 | 仅报告：Ch48 不变更目标分布合同，将分层带宽视为受限实现。 |
| [IndexServe](https://arxiv.org/html/2611.41127v1) | 2026-12-01 | 索引状态可独立于模型权重池化，但选择器仍在逐层关键路径；2+2+2=6。 | 标准完成 | 仅报告：对应 Ch55 的状态与执行权分离，不采用发布倍率。 |
| [Reducing Memory Traffic in FP4 LLM Training](https://arxiv.org/html/2611.39032v1) | 2026-12-01 | 生产者本地量化与微批累加驻留分别减少两类 HBM 流量；2+2+2=6。 | 标准完成 | 仅报告：Ch36 的数值、数据移动与累加合同不变。 |
| [Teal](https://arxiv.org/html/2611.41077v1) | 2026-12-01 | 共享编译规则不等于复用硬件专用 schedule；2+2+2=6。 | 标准完成 | 仅报告：Ch49 执行边界保留，未形成需新章的机制。 |
| [Millie 2](https://arxiv.org/html/2611.41874v1) | 2026-12-01 | 先做专家/状态驻留候选，再用实际驻留改变选择，区别透明预取；2+2+2=6。 | 标准完成 | 仅报告：Ch54 的容量分账不变，不把需要读盘的装载写成全驻留。 |
| [InfiX-V1：InfiEPFlow](https://arxiv.org/html/2611.41324v1) | 2026-12-01 | 精确专家负载均衡时按瓶颈链路布置，不只看全局 byte；2+2+2=6。 | 标准完成 | 仅报告：Ch36 的拓扑与放置原则不变，新增受限 MoE 放置实例。 |
| [Success Rates Are Not Model Properties](https://arxiv.org/html/2611.38676v1) | 2026-12-01 | 初态人口、提示与执行 horizon 可以各自反转仿真策略排名；2+2+2=6。 | 标准完成 | 仅报告：Ch66 与 Ch26 已分实验人口、策略/执行时序；这是受控反例。 |
| [Rethinking Planning Recovery in Quantized Latent World Models](https://arxiv.org/html/2611.40265v1) | 2026-12-01 | 低比特误差的生成位置与 planner 的敏感性应分账；2+2+2=6。 | 标准完成 | 仅报告：Ch25 状态与 planner 原则不改，记录误差传播反例。 |
| [Measuring the Planner in Latent World Model Evaluation](https://arxiv.org/html/2611.41001v1) | 2026-12-01 | 动作采样若偏离训练的 block 支持，冻结模型也会被错误归责；2+2+2=6。 | 标准完成 | 仅报告：Ch25 的动作条件与规划责任不变；不将一套采样普遍化。 |
| [Act on the Low Frequencies](https://arxiv.org/html/2611.41170v1) | 2026-12-01 | 按低频系数交付完整 horizon，不等执行短 chunk 后再请求；2+2+2=6。 | 标准完成 | 仅报告：Ch26 已分传输编码、动作频率和真实控制。 |
| [MOSAIC-VLA](https://arxiv.org/html/2611.40787v1) | 2026-12-01 | 视觉 token 合并同时改变 softmax 分母，修正需覆盖 action 读取；2+2+2=6。 | 标准完成 | 仅报告：Ch14/26 已分组代表误差与实际下游读取；保留配对反例。 |
| [Rewarding Success as Risk](https://arxiv.org/html/2611.39445v1) | 2026-12-01 | 成功条件可放大错误风险计分；用不动作负控与同轨迹换尺定位；3+2+2=7。 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 计分政策与实现错误](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先区分合法合同变化与-scorer-实现错误)。 |
| [AdaptShift](https://arxiv.org/html/2611.41045v1) | 2026-12-01 | 比较降频生效时间与负载能持续多久，而不是调频命令已发即省能；2+2+2=6。 | 标准完成 | 仅报告：Ch70 已把实际频率切换和时延回归作为独立成本。 |
| [No Decision Without a Record](https://arxiv.org/html/2611.40782v1) | 2026-12-01 | 可验证的链不证明末尾决策齐全；决策提交与回复建立先后门；3+2+2=7。 | 深入完成 | 仅报告：Ch72/84 的决策与执行证据分工不变；记录防御负载比较。 |
| [Undercurrent](https://arxiv.org/html/2611.37983v1) | 2026-12-01 | 动态物理行要绑定 request/token 身份，在线观测与拦截不能混用；2+2+2=6。 | 标准完成 | 仅报告：Ch84 的现场与归属分责不变。 |
| [SparseRepairer](https://arxiv.org/html/2611.38285v1) | 2026-12-01 | 缓存复用可局部重算关键位置，而不是假设所有复用状态都正确；2+2+2=6。 | 标准完成 | 仅报告：Ch45 的条件性缓存身份边界不变。 |
| [TesseraKV](https://arxiv.org/html/2611.38220v1) | 2026-12-01 | 按查询协方差规划共访问 key 的页，读端校正页内变化而非只看中心；2+2+2=6。 | 标准完成 | 仅报告：Ch47 继续区分逻辑页和物理布局。 |
| [Joint KV-Cache and Recurrent-State Quantization](https://arxiv.org/html/2611.38968v1) | 2026-12-01 | 混合模型两个状态通路应分别决定精度及误差预算；2+2+2=6。 | 标准完成 | 仅报告：Ch45 的显式历史与递推状态分责保留。 |
| [ZenMargin](https://arxiv.org/html/2611.39144v1) | 2026-12-01 | 接近最大值的块再读 NVFP4 残差，分离存储布局、读裁剪与分数误差；2+2+2=6。 | 标准完成 | 仅报告：Ch49 的误差与原生加速条件不变。 |
| [FAS-KV](https://arxiv.org/html/2611.40486v1) | 2026-12-01 | 离线拟合的未来注意力方向可排序，不能当得知实际未来 query；2+2+2=6。 | 标准完成 | 仅报告：Ch45 已分可服务缓存与推断保留价值；这是受限预测。 |
| [NestMSQ](https://arxiv.org/html/2611.39201v1) | 2026-12-01 | 共享 4/8 bit 存储码不强迫共享各精度的校准轨迹；2+2+2=6。 | 标准完成 | 仅报告：Ch49 已分产物、校准和执行；不设适用全模型的量化策略。 |
| [When and Why Muon Wins](https://arxiv.org/html/2611.41906v1) | 2026-12-01 | 重要修订：由较早的向量/无动量结果扩展到矩阵 SGD/SGDM 的分离，本家族不重复评分。 | 深入完成 | 仅报告：Ch28 的谱与最适几何边界仍有效，不用 oracle 结果替换实测。 |
| [Black-Box Reliability Certification v2](https://arxiv.org/html/2602.21368v2) | 2026-12-01 | 重要修订：将固定水平的覆盖与明确升旗分开；见[原有争议](../../02/27/README.md)，不重复评分。 | 深入完成 | 仅报告：Ch66 不采用黑盒无条件部署认证。 |
| [Scoring Explanations Without Reading Them v2](https://arxiv.org/html/2610.37676v2) | 2026-12-01 | 重要修订：新留出评估与固定 scorer 检验无解释捷径，不重复评分。 | 深入完成 | 仅报告：Ch66 不把高分解释为解释内容正确；不作所有排名反转。 |
| [What Does Skill Lift Actually Measure? v2](https://arxiv.org/html/2611.33943v2) | 2026-12-01 | 重要修订：统一显著任务分母和第三类 grader 结论，不重复评分。 | 深入完成 | 仅报告：既有对照原则保持，不能按聚合分给自动装载策略。 |
| [Coverage Is Not Redundancy v2](https://arxiv.org/html/2608.16043v2) | 2026-12-01 | 重要修订：一般下界改为固定流程、固定见证条件下的计数式，不重复评分。 | 深入完成 | 仅报告：以独立回放验证 ANN 与真实交付，不采用一般化下界。 |
| [Fast 4-bit KV-Cache Decoding on Hopper v2](https://arxiv.org/html/2611.30027v2) | 2026-12-01 | 重要修订：澄清空缓存短测误作持续容量；见[旧记录](../../11/25/README.md)，不重复评分。 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 归一与执行](../../../../books/part-05-inference-system/49-tensorrt-llm.md#attention-的缩放须与归一状态共同编排)。 |
| [SmartIntent：新版部署实验](https://arxiv.org/html/2611.38743v1) | 2026-12-01 | 重要修订：由[早期会议稿](https://doi.org/10.1109/CloudCom67567.2025.11331321)扩展固定接口的思考开关对照，不重复评分。 | 深入完成 | 仅报告：单槽、单负载的资源/有效性反例，不作为并发配置。 |
| [DORA v3](https://arxiv.org/html/2604.26256v3) | 2026-12-01 | 重要修订：新增外部 Slime 双 rollout 基线；见[原记录](../../04/30/README.md)，不重复评分。 | 深入完成 | 仅报告：保留对照的可比较性变化，不改异步训练原理。 |
| [ReaLB v4](https://arxiv.org/html/2604.19503v4) | 2026-12-01 | 重要修订：新 MoE 层评价与质量基准不等旧端到端测量；见[早期记录](../../04/23/README.md)，不重复评分。 | 深入完成 | 仅报告：Ch49 继续分 kernel、层和服务分母。 |
| [The Model Parking Tax v2](https://arxiv.org/html/2605.23918v2) | 2026-12-01 | 重要修订：驻留却允许降频，成本可转到下一个请求；[v1 日期线索](../../05/26/README.md)当时未入选，不重复评分。 | 深入完成 | 仅报告：Ch70 能耗/时延预算原则不变，不指定生产 driver 开关。 |

## 4. 证据与知识整合

### [Qwen Code nightly 1948bd1f](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.1-nightly.20261201.1948bd1f)

发行 API `published_at=2026-12-01T05:49:48Z`，预发行；沿[前日同家族](../01/README.md#qwen-code-v0291)核变化，不把此前具名 PR 独立计作 12-01 首发。[#18720](https://github.com/QwenLM/qwen-code/pull/18720)让标记 placement 已释放和把该代未结请求设过期共用事务，涵盖已投递尚未回答与待投递，撤销不等待新控制者接管。已结回执与已经执行的外部动作不因此回滚。作者在本机使用两个 Java 副本、真实 Harness 和 MySQL/H2 的针对性对照，不证明跨主机生产环境或外部副作用不会重复。托管服务器的合入记录与其独立部署也不同。

[#18727](https://github.com/QwenLM/qwen-code/pull/18727)只为已解析身份、按现有规则不依赖参数即可并行的连续调用并行准备 hook；每次调用仍按输入顺序处理自己的结果，再进行后续校验和授权，未解析工具和有副作用的调用留在串行边界。不把并发运行 hook 当并发授权、hook 副作用严格串行，或所有工具自动获得并行资格。作者用本地可控等待、模拟模型服务与若干控制对照；这说明准备等待可叠加，不是端到端生产延迟证据。

同一预发行还包含 [#18728](https://github.com/QwenLM/qwen-code/pull/18728) 在关闭途中按原始身份完成尚未收尾的 provision、[#18751](https://github.com/QwenLM/qwen-code/pull/18751) 冷副本重取持久 Runtime Session、[#18783](https://github.com/QwenLM/qwen-code/pull/18783) 将协商和 create 归到正确 Session 队列。这些具名检查仅说明变更作用点，不累加候选，不当作部署、端到端控制面故障或兼容性完测。

### [Kimi Code canary fae5dad](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai%2Fkimi-code%402.9.0-canary.20261201075753-fae5dad)

CLI canary 精确 `fae5dadf4b96790eb189f1f90de1f9a79bbf0305`，GitHub `published_at=2026-12-01T08:13:41Z`；与[上一日报告](../01/README.md)同家族，[比较](https://github.com/MoonshotAI/kimi-code/compare/1bf92ea...fae5dad) 32 个前进提交。[#5673](https://github.com/MoonshotAI/kimi-code/pull/5673)在普通模型请求和压缩请求的构造阶段剪去无返回的工具调用，不改原 journal；带结果的同批调用保留，孤立返回也不由该过滤器虚造配对或结果。[#5745](https://github.com/MoonshotAI/kimi-code/pull/5745)最终实现不缓存通知供稍后重放：拿不到写租约时不恢复待投递结算，尝试写入时需先重新装入，展示也可能暂时不能准确反映活跃任务。[#5730](https://github.com/MoonshotAI/kimi-code/pull/5730)压缩后从工具目录锚合并一次净变化，未增加独立授权。这些都不是任意失败恢复、跨端强实时或无锁执行的证据。

### [Step 5：厂商技术介绍](https://www.stepfun.com/step-5)

[厂商 12-01 公开条目原件](https://publish.twitter.com/oembed?url=https%3A%2F%2Fx.com%2FStepFun_ai%2Fstatus%2F2127593712020799889)支持本次声明；[Vercel 渠道页](https://vercel.com/changelog/step-5-now-available-on-ai-gateway)的 11-30 为另一事件，不由此推首次可调用日期。作者在 DeepSWE 将 Step 5/Preview 改用同一 mini-swe-agent，明确旧 Preview 数字是另一个 harness，不可直接作分母。作者将成功率和每任务输出用量并列，但应用混合、底层硬件、精度、服务 SLO 不足以外推吞吐或总拥有成本。API 入口与公开权重的可复现自托管不是一件事；不套用 Preview 权重的 license 或部署手册，不采用暂停领域与非防御性内容。

以下按 arXiv 家族记录证据。[系统原件摘要](../_sources/daily-20261202/ARXIV_SYSTEMS.md)和[模型原件摘要](../_sources/daily-20261202/ARXIV_ML.md)保留更细的对照条件、测量分母和早停依据。

### [EnvOpt](https://arxiv.org/html/2611.41901v1)

§§3–5：用公开集迭代环境与奖励，另一部分测最终 checkpoint；任务奖励非常数只说明在受测采样可区分，不证标签真值。训练与评价重跑、环境构造成本不等同，也不推出真实授权或全任务自改良。

### [MExAS](https://arxiv.org/html/2611.41869v1)

§§2–4/T2：闭集用文档 ID 对齐目标，穷举逐文件读取仍会漏识别并产生假命中；标明证据可见不等用过，也不等回答完整。最佳 F1 不是 recall；有限标注完整性不支持开放网的完备证书。

### [Seen Is Set in Stone](https://arxiv.org/html/2611.41883v1)

§§3–5：构造环境中读取会使记录锁定，保留无锁和必须读对照，排除全因盲目少读的解释。把提示靠近动作可缓解部分模型错误，但不是授权、状态提交或真实 API 证明。

### [SuffiCE](https://arxiv.org/html/2611.41420v1)

§§3–5：完整上下文先走几步，压缩视图对同后缀打动作 logprob，另有预算奖励及额外评分前向。局部动作继承原策略缺点，实验不保证长期事实保真、可恢复或推理部署净省。

### [Where Self-Evolving Memory Systems Lose Their Gains](https://arxiv.org/html/2611.39847v1)

§§2–6/T4：分开无改版重跑、单阶段干预、独立标签及父子配对。主实验的平均 held-out 增益相对旧循环未显著，某配置缩小跨运行波动。同一 judge 重评非独立真值，新增修复和标签成本保留。

### [Muon-LoGo](https://arxiv.org/html/2611.39929v1)

§§4–7：根据各 shard 谱范数差和矩阵历史触发全局正交化；最大奇异值不检出所有方向失配。0.4B 家族 BF16 的逻辑传输与单步时间不是同一度量，不保证联训收敛或一套阈值。

### [When Local Guarantees Do Not Compose](https://arxiv.org/pdf/2611.39149v1)

PDF §§2–5、7：预算绑定时联合求解依赖闭包，独立模拟样本只认证预先固定的计划；从失败样本自适应选替代必须用独立新样本。Clopper–Pearson 不修复错误的联合成本模型；旅行仿真不是现实成本或线上时延。

### [Rotation Is Not Enough](https://arxiv.org/html/2611.40896v1)

§§2–4：偶数选项的 Williams 设计加入反向和邻接平衡，在相同评分次数降低相对穷举平均的偏差；穷举平均不是金标，多个预先声明的检验未过，不推出正确率或所有任务去偏。

### [Sampler Replay](https://arxiv.org/pdf/2611.41862v1)

PDF §4–5/8：回放采样端 logits、激活或路由，在训练端用代理梯度；不恢复 sampler 的真实导数。W4A8/INT4 KV 与 W8A8 观察会反转，信任调权和回放成本另验。不同于 [Unimatch](../01/README.md#unimatchrl-训练与生成的逐位对齐) 的算术边界；不支持生产异步。

### [Derivation-Certificate Memory under Silent Environment Drift](https://arxiv.org/html/2611.40585v1)

§§3–6：对同任务造 stable/drift 两臂与噪声控制，回读已声明前提决定是否仍可消费。只拦到覆盖条件，不证明未建前提也检测到或读写间无变化；维护/回读付费，派生状态不取得写权。

### [PrefixChain](https://arxiv.org/html/2611.40264v1)

§§5–6、8：以已重建的父状态编码低秩残差，定期锚定并限链深；引用计数保护还被借用的锚，卷积状态另处理。SGLang 的不同 Qwen/Kimi 路径有重建成本和 32K 内质量限制，不是 Attention KV 或无损复制。

### [KVSeal](https://arxiv.org/html/2611.40469v1)

§§3、5：页内有界 escape，超限或池满保 RAW，活动尾页仍可原样写，消费混合页时就地解码。4090/L40S 上的 kernel 与四卡整轮是不同分母；只支持 BF16 存值可按位恢复，不保证更换 kernel 后整模型输出逐位相等。

### [SplitVerify](https://arxiv.org/html/2611.39543v1)

§§4–5、7、9：CPU 读一段本地状态、GPU 处理另一段，再合并局部 softmax 统计；不剪历史。受配对 BF16 Llama-3.1-8B 长上下文和 CPU 核数份额约束；浮点重排可能翻转近似并列，不是逐位等价或所有总线有利。

### [IndexServe](https://arxiv.org/html/2611.41127v1)

§§3–5：分页远端 key 索引承载 scan/top-k，query 构造及被选状态的后续消费不一起远端化。Ascend/INT8 或 INT4 吞吐随容量瓶颈与基线变化，移植和重实现不可替代其它硬件的端到端 SLO。

### [Reducing Memory Traffic in FP4 LLM Training](https://arxiv.org/html/2611.39032v1)

§§III–VI：大尺度量用先前统计预估、块 scale 当场产生；另一处合并连续微批 Wgrad 并保原累加顺序。用更长 operand 生命周期交换寄存器驻留；FP32 逐位只对同序参考。Blackwell 短训练与 MI210 软件模拟不是同硬件比较或长程收敛。

### [Teal](https://arxiv.org/html/2611.41077v1)

§§2–5：机器 dialect 声明 operand 的位置、scope、completion；用户定 schedule，lowering 验 token 顺序和位置。结论取决于机器描述真实、输入满足符号条件，不能证明通用指针、终止性或任意硬件无误。

### [Millie 2](https://arxiv.org/html/2611.41874v1)

§§3–4：上游预测和本地 resident-only routing 耦合；稀疏索引会给已在内存的块附权。手机较长数字是已有长前缀恢复后的 decode，不含初次 prefill；问答对照含模拟 residency 而非全实机，散热和长输入质量要另测。

### [InfiX-V1：InfiEPFlow](https://arxiv.org/html/2611.41324v1)

§3.1.1、F7：将通信域各自配置完整专家集，分开 token 分配、复制和梯度归约。估计的最慢端点时间和作者整体训练差额不是同一分母，后者不能单归因于划域、不等真实通用 SLO。

### [Success Rates Are Not Model Properties](https://arxiv.org/html/2611.38676v1)

§§3–4、6：改变初态、无关文本和发送动作的节奏分别测；人口由另一政策可完成条件构造，不能称一般 OOD。填充可部分解释提示差异；预测长度与实际执行 horizon 不同，不可用仿真成功率签实机安全。

### [Rethinking Planning Recovery in Quantized Latent World Models](https://arxiv.org/html/2611.40265v1)

§§3–5：同 Push-T 的观测和 planner 保持，比较局部重建、多步全模型监督，并用 residual swap 分离扰动与消费者。交换扰动不是同操作精度对比，局部保真不等控制鲁棒、包体小不等 kernel 增益。

### [Measuring the Planner in Latent World Model Evaluation](https://arxiv.org/html/2611.41001v1)

§§2–6：固定模型、代价和 rollout 预算，比较逐小步自由扰动与按块的采样接口。多组仿真显示更换 planner 能解释部分失败，剩余不能全部归模型，不证明固定块适配任何场景。

### [Act on the Low Frequencies](https://arxiv.org/html/2611.41170v1)

§§3–5：压缩前缀系数后端可重建长段，配对 LIBERO 与共同初态下检验。理论闭环界需要局部稳定条件，非劣依 suite 或 seed，码流节省不是实机时延或接触安全。

### [MOSAIC-VLA](https://arxiv.org/html/2611.40787v1)

§§3–5：在合并表示上补 log member count，质量不等于恢复原组内 logits；仅修 prefix 不足，action expert 各步也须对照。受限 replay 速度与少量实机任务不是全闭环延迟或安全。

### [Rewarding Success as Risk](https://arxiv.org/html/2611.39445v1)

§§3–7：旧 Fall 判据用失配参考，且只在成功后计费，静止策略也可能被算跌落。相同 rollout 仅换评分器可反转部分排序，删单分项主差异消失。新版在此负控不报不等底层修复；版本指纹仅相容，不能认证真实安全。

### [AdaptShift](https://arxiv.org/html/2611.41045v1)

§§II–IV：测生效时间分布，按预计负载存续选择降频并优先处理升频的延迟风险。SGLang 用两份 trace、三类 GPU 复测，估计式不能代传感，GPU 能量不是整机，也不保证负载切换时的 SLO。

### [No Decision Without a Record](https://arxiv.org/html/2611.40782v1)

§§4–7：记录持久提交后才回复决策，未得到持久确认则拒绝或等待；由外侧对收到的回复核记录，不拿链自检当完整性证明。有限故障下注记晚提交、误以为没执行与重试开销；一机合成实验只对决策记录，不证明后续工具执行或外部效果。

### [Undercurrent](https://arxiv.org/html/2611.37983v1)

§§VI–VII、IX–XI：把探针读到的物理行按 scheduler 元数据还原请求与 token；inline 路径可阻断并支付预算，async 在有界队列观察，可丢弃或回压。L4 张量定位和本机小 CPU 测时是两种证据，异步结果不提供旧动作的拦截授权或生产 SLO。

### [SparseRepairer](https://arxiv.org/html/2611.38285v1)

§§3–5：恢复 dense 注意力仍可能读取此前近似生成的旧 KV；选定触发后用完整因果注意重放最近段，已输出 token 不回滚，只对当前既定前缀恢复局部条件。RTX PRO 6000/Qwen3-8B 的长轨迹子集不是所有长度和并发。

### [TesseraKV](https://arxiv.org/html/2611.38220v1)

§§3–4：近似未来 query 的协方差使分页围绕共同可访问性，页分数额外校正内部散布。理论主要 NoPE，B200 外存对照中的等任务质量和选中预算不是等 kernel 速度；不能与 KVSeal 的无损编码混记。

### [Joint KV-Cache and Recurrent-State Quantization](https://arxiv.org/html/2611.38968v1)

§§3–7：以 store-time fake quant 比 KV 与递推状态损伤，GDN 可因舍入丢小更新，误差反馈挽回部分聚合质量仍换了答对的具体题。没有打包低位物理资产或吞吐实测，区别于 PrefixChain 的已完成 checkpoint 压缩。

### [ZenMargin](https://arxiv.org/html/2611.39144v1)

§§3–5：静态因果 scale 生成主/残差码，按在线 logit margin 仅为部分块读残差；保 BF16 活动尾部。受测 RTX 5090 对不同 FP8/BF16 参照和 batch 的收益不同，gate 定理不等输出逐位或全服务吞吐。

### [FAS-KV](https://arxiv.org/html/2611.40486v1)

§§3–5、8：单 query 的投影可精确刻画该定义下的中心化 log-attention，多 query 聚合是拟合；按模型/层/head 校准并处理 RoPE 位置。主速度还含 span 传播与工作集变化，非只归因方向或跨 checkpoint 可用。

### [NestMSQ](https://arxiv.org/html/2611.39201v1)

§§4–7：每一位宽用自己的输入、曲率代理与补偿，联合落到兼容码。单请求在两种受测模型可改变分阶段效率，但连续批的结果不同；不证明任意任务、零调度费或无损。

### [When and Why Muon Wins](https://arxiv.org/html/2611.41906v1)

§1.3、§§3–6：欧氏范数下的原有结果不变；算子范数光滑、核范数平稳度及结构噪声下比较指定算法族的最坏查询数。实验测矩阵谱统计并训练至 1.34B，6.9B 是 checkpoint 探测。查询不含正交化、通信或步时间，不评 AdamW 一般优劣。

### [Black-Box Reliability Certification v2](https://arxiv.org/html/2602.21368v2)

§§4–7、Thm.7.4：交换性及预定 α 下覆盖或升旗，不等每题和后选 α 的无条件覆盖。候选内不可接受也要另测；修订早停在常见预算并未省调用。相关性、judge 假批准和最差下界仍待独立验。

### [Scoring Explanations Without Reading Them v2](https://arxiv.org/html/2610.37676v2)

§§4–7 在未见特征固定标记基线并复核已存执行顺序，构造无解释的 cue 仍会有高分。自然对照中真实解释优于乱序仍成立，不能由捷径可得分推出解释无用或所有旧排行无效。

### [What Does Skill Lift Actually Measure? v2](https://arxiv.org/html/2611.33943v2)

§§III–V：同一个有噪基线参与 loader 决策又回填分数，置换和独立留出分开；10% FDR 下正显著任务数以新 30/83 口径，第三类 grader 仅定义缺口。少量重复不足以否定所有实际收益。

### [Coverage Is Not Redundancy v2](https://arxiv.org/html/2608.16043v2)

§§2–5/Prop.3.1：只在固定潜在返回、监控和命中是新 witness 等条件得到计数，不能共享到任意运营策略。回放示例显示总体保留率很高仍可能少交付相关结果；不证明安全保证或实服务成本。

### [Fast 4-bit KV-Cache Decoding on Hopper v2](https://arxiv.org/html/2611.30027v2)

§8/Table 7/App C：先预热、固定到达率同时验 TTFT/TPOT，三个受测模型未确证持续收益；不是证明两路等价。保留寄存器解包的算子收益边界；额外可选 FP8 tensor core 走四位持久存储是新增实验分支，不是质量/稳态默认。

### [SmartIntent：新版部署实验](https://arxiv.org/html/2611.38743v1)

§1/§§5.6–5.8：同 50 请求的配对部署测 JSON/状态有效性、时间和能量；受测 LoRA 有效性小幅提高但付出更高资源，另一配置会退步。缺最初设计新证据，接口有效也非正确意图或真实控制安全。

### [DORA v3](https://arxiv.org/html/2604.26256v3)

§4.6/T2 对同列配置加入 sync/partial Slime，显示可测吞吐不同，比较同时变化实现和算法，不隔离迁移/重预填，也不能证明同收敛或同资源成本。

### [ReaLB v4](https://arxiv.org/html/2604.19503v4)

§5 用 RTX PRO 6000/vLLM 增加 LPLB/UltraEP 等对照，不用计算快幅替换整服务吞吐；理想均衡的账仍以 BF16 估计，方法改变运行精度，质量也有反向切片。

### [The Model Parking Tax v2](https://arxiv.org/html/2605.23918v2)

§§3.4、4.5–4.6、6：保持 CUDA context/权重驻留同时改变空闲时钟。特定 driver/GPU 对照降低 idle 能耗，但闲置后首个请求延迟增加；稳态回放、同机 TP/DP 与合成调度不推跨节点。

## 5. 缺口与下一步

**本窗终态保留项：不用于正面证据、Books、无遗漏断言或性能、安全保证。仅在下列条件满足后定点重开。**

- Google/DeepMind、Meta/FAIR：取得 12-01 明确的正式论文列表或具名原始正文及公开日期，只在相应来源行重开；不是零命中，不查指定停查家族。
- Qwen、DeepSeek：需要能完整核日期的当日机构研究列表或具名原稿。Code 发行、云变更与可见新闻检查分别保留，不以重新跑已核入口代替恢复。
- 腾讯混元：仅按用户解除停查后恢复核官网「全部」；不得用镜像替代。

窗外：Qwen v0.29.2 预览和稳定版归 12-02，目前不作本窗正式交付。

## 6. 复核

复核者：`/root/dec02_audit`

结论：通过

独立核对 12 个官方公告分组、每个 arXiv 根 ID 的当窗首发或变更身份、三个厂商原件及 46 对候选/证据与 Books 处置。把日期归档空响应改用实际公告，归并七项跨切片线索，SmartIntent 根据早稿明确为扩展而非全球首发。分层抽查范围外模拟、非模型架构、已审框架、光学上下文的附带纠正、录用/排版和两条撤回；不将这些抽检表述为整档逐篇审阅。

独立读回 Ch49、Ch66、Ch84 三处实改和邻接，保持既有改动。V3、42 项窗口回归、Markdown/本地引用与 `git diff --check` 通过。未运行上游对照或复现性能；定时运行未加跨模型复核。无到期 Weekly，且无未暂停的历史 Report 游标。
