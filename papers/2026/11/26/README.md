# Daily Research — 2026-11-26

**规范：** V3
**窗口：** 2026-11-25 ～ 2026-11-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-26T09:17:46+08:00

## 1. 结论

本窗保留 78 个材料家族：52 个标准审阅，26 个因 7–9 分、实际发布约束变化或重要修订而对相关命题深入。其中 7 个较早家族的本窗重要修订不重复评分，FlashQLA 的发布和论文按一家族合并。官方目录原始行数不代表有效候选数。

三个对系统设计有用的判断已经写入书稿：API 适配迁移可用同一次模型调用作回放参照；无损编码只有进入实际分配合同才形成容量；缓存提交前后的测量不等于证明未来不再需要某页。其余 75 个家族中，1 个防御机制已有覆盖，74 个仅报告。日期疑点、停查来源和局部目录缺口在 §5 单列。今天是周四，无到期 Weekly。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/index/) 首屏由 11-24 到 11-20、11-18；科学应用不在当前范围。 | 已检查 | 无发现当窗的范围内事件。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 11-25 Rust 文章后接 11-23；核对文章日期与实现。 | 已检查 | 作者生产迁移观察，不是独立复现。 |
| SRC-GOOGLE-AI | [DeepMind Publications](https://deepmind.google/research/publications/) 上沿 10-27；[DeepMind Blog](https://deepmind.google/blog/) 11 月定点；[Google Research Publications](https://research.google/pubs/) 年度入口并补[11 月官博](https://research.google/blog/2026/11/) 11-25 至 11-23；Fuse 同核心前稿。 | 受阻 | 不访问用户指定停查的独立条目；年度论文索引不证明完整日覆盖。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 与[研究站时间流](https://research.meta.ai/)首屏日期 11-09 至 11-06；无当窗命中。 | 已检查 | 无。 |
| SRC-QWEN | [原博客入口](https://qwenlm.github.io/) 动态重定向；以官方索引定点搜索和[FlashQLA 发布页](https://github.com/QwenLM/FlashQLA/releases)核到 v0.1.4、并核查 Qwen Code 和 Qwen-Image-HD 的作者 v1。 | 受阻 | 新站完整带日期的动态列表未取得；仅认可已核官方事件。 |
| SRC-DEEPSEEK | [新闻/研究](https://deepseek.com/en/news/) 研究上沿 06-24、新闻上沿 09-10；状态记录当窗服务短暂降级，无技术报告。 | 已检查 | 不把状态通报当新增机制。 |
| SRC-MOONSHOT | [Platform](https://platform.kimi.com/blog)、[新博客](https://www.kimi.com/en/blog/) K3.1 至 K3；[官方代码组织](https://github.com/MoonshotAI) 定点检 Kimi Code 发布。 | 已检查 | CLI 与桌面发行同一 release 家族；Walle 可选字段兼容未入选。 |
| SRC-TENCENT-HUNYUAN | 按用户停查边界，未向研究页、镜像、仓库、模型或其他替代入口发请求。 | 受阻 | 用户未恢复授权；不计零命中。 |
| SRC-ZAI | [研究页“全部”](https://www.zhipuai.cn/zh/research) 上沿 11-22，及[发布说明](https://docs.z.ai/release-notes/new-released)、[官方组织](https://github.com/zai-org) 上沿 11-24。 | 已检查 | 无。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers) 页 1/14 上沿 10-25；[研究主页](https://seed.bytedance.com/en/research) 领先卡片 11-09；另核 [VeOmni](https://github.com/ByteDance-Seed/VeOmni) 主分支 11-25 merge。 | 已检查 | 工程合并不计首公开论文或 release。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 11-11 接 11-09/05；[仓库](https://github.com/PaddlePaddle/ERNIE) tagged release 与主分支无当窗项。 | 已检查 | 无。 |
| SRC-XIAOMI-MIMO | [主页](https://mimo.xiaomi.com/) Paper 上沿 06-29，工具重复文章回核为 09-27；[MiMo Code](https://github.com/XiaomiMiMo/MiMo-Code/releases) 最晚 11-13。 | 已检查 | 无。 |
| SRC-MINIMAX | [英站](https://www.minimax.io/blog) 11-20/11；[中文](https://www.minimax.cn/blog) 至 11-10，[Agent 技术博客](https://code.minimax.io/docs/techblog) 至 11-05；MiniApps 当天改动是产品提交和 UI。 | 已检查 | 无当窗系统候选。 |
| SRC-ARXIV | [11-25 分类归档与补检](../_sources/daily-20261126/DISCOVERY.md)：四个主入口及八个主题补检分类；核对 New/Cross/Replacement，OS/PF 用完整查询补齐。 | 已检查 | 候选中的特定更早版本疑点单列 §5，不把目录计数等同完整召回。 |
| SRC-OPENREVIEW | 仅为 Lost on Campus 核查具名公开根记录和 PDF，未扫投稿流；RECAP 已用作者仓库公开事件完结较早归属判断。 | 受阻 | Lost on Campus 原始会议条目要求验证；不访问用户要求停止的其他条目与替代路径。 |
| SRC-DEEPGEMM | VeOmni FP8 合并触发核查[上游 Releases](https://github.com/deepseek-ai/DeepGEMM/releases)，所见最新项远早于窗口；本窗增量属于 VeOmni 的接线和精度约束。 | 已检查 | 不据下游 merge 声称上游正式版本变化。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Anthropic：Messages API 迁移](https://www.anthropic.com/research/migrating-api-to-rust) | 2026-11-25 | 把单次模型执行与双 API 路径的比较分开，控制随机输出这个混杂变量。 3 + 2 + 2 = 7 | 深入完成 | 整合：`PLATFORM-PRODUCTION` [Ch73 渐进发布](../../../../books/part-06-ai-infrastructure/73-production-best-practice.md#progressive-delivery)，分层比较真实调用前后的适配变化。 |
| [Kimi Code CLI 2.8.0 / Desktop 1.5.0](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai%2Fkimi-code%402.8.0) | 2026-11-25 | 试验性完整上下文继承撤下；桌面发布同步变更只读审批默认判定。 2 + 2 + 2 = 6 | 深入完成 | 仅报告：本产品版本变更；无依据修改通用代理隔离。 |
| [FlashQLA v0.1.4 / 同窗论文](https://github.com/QwenLM/FlashQLA/releases/tag/v0.1.4) | 2026-11-25 | 双层 context parallel 已有；本次打通布局到校正索引的接口并补上共享摘要对照。 2 + 2 + 2 = 6 | 深入完成 | 仅报告：已公开核心不计新稿；新增的架构支持和对照仅按该版本采用。 |
| [VeOmni 主分支 embedding 分片合并](https://github.com/ByteDance-Seed/VeOmni/pull/1450) | 2026-11-25 | 计算分片表不因外围 FSDP2 被全量 gather，逐行转换与 Shard(0) 的交换性决定是否可迟合并。 3 + 2 + 2 = 7 | 深入完成 | 仅报告：保留合并态与行局部前提，未证一般 embedding/任意布局可交换。 |
| [DAGGER](https://arxiv.org/html/2611.31252v1) | 2026-11-25 | 工作流优化不能只估计节点准确率：有条件的边影响可改变路由选择。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：应用编排诊断参照，不以局部矩阵假设修改平台合同。 |
| [System Date](https://arxiv.org/html/2611.31254v1) | 2026-11-25 | 同一题集的运行日期若被渲染进 system prompt，分数无法只归因模型。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留实际渲染模板与逐题输出的复现提醒，不迁移其敏感部分。 |
| [FReDraft](https://arxiv.org/html/2611.31256v1) | 2026-11-25 | 草稿训练可直接对齐连续接受概率，而不是逐位置独立追准确率。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：目标函数的一个实现分支，不据局部接受率承诺服务收益。 |
| [Persona and instruction trade-offs](https://arxiv.org/html/2611.31264v1) | 2026-11-25 | 相同任务在不同角色表述下，交互合规与内容正确性不一定一起变化。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体评测人群的受限对照。 |
| [SD-Cache](https://arxiv.org/html/2611.31265v1) | 2026-11-25 | 把缓存的压缩载体与当前层状态补偿分开，不必知道未来查询。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：未验证跨 checkpoint、长生成或服务成本。 |
| [Enterprise Agentic RAG repeatability](https://arxiv.org/html/2611.31266v1) | 2026-11-25 | 重复运行的第一个重要分歧位置与最终不一致可分别测量。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：用于指导诊断，不替代开放栈的复现实验。 |
| [Learning What vs. Learning How](https://arxiv.org/html/2611.31427v1) | 2026-11-25 | 训练策略学会任务，不等于学会在另一套 harness 正确执行。 3 + 2 + 2 = 7 | 深入完成 | 仅报告：增强接口与任务分开评估的案例，未证任意工具或运行时恢复边界。 |
| [SwiftLoop](https://arxiv.org/html/2611.31481v1) | 2026-11-25 | 循环解码可让已收敛条目保留旧状态，减少后续迭代槽位。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：冻结控制属于作者测试的循环模型分支。 |
| [End-to-end context distillation](https://arxiv.org/pdf/2611.31621v1) | 2026-11-25 | 用冻结求解器比较上下文充分性，使摘要训练不依赖每步都有任务判分器。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练 surrogate 与真实任务可用性仍须分别验收。 |
| [Wavefront](https://arxiv.org/html/2611.31638v1) | 2026-11-25 | 草稿的宽词表依赖能否走固定图，要同时看低秩近似和后续迭代修正。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：有额外校正与模型依赖，不改变验证权。 |
| [Multilingual context compaction](https://arxiv.org/html/2611.31668v1) | 2026-11-25 | 摘要可能把源语言尚未确定的属性误写成目标语言的既成事实。 3 + 2 + 2 = 7 | 深入完成 | 仅报告：是压缩合同的反例，不把专用语法编码写成统一实现。 |
| [State sufficiency by recursive updates](https://arxiv.org/html/2611.31800v1) | 2026-11-25 | 持续可用的压缩状态，应靠后续决策结果而非复述原轨迹验收。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：不据少数环境断言有通用充分状态。 |
| [Integral DeltaNet](https://arxiv.org/html/2611.32063v1) | 2026-11-25 | 分别保存相互耦合、时间常数不同的快慢状态，再门控混合读出。 3 + 2 + 2 = 7 | 深入完成 | 仅报告：受限双状态候选，不从论文实例推出现有长上下文书稿结论错误。 |
| [MemPath / BiDE](https://arxiv.org/html/2611.32088v1) | 2026-11-25 | 把检索到了、字段齐全、关系与时间正确、实际被消费分开诊断。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：用于设计故障探针，不以比例代替平台归因。 |
| [Multi-teacher reasoning effort](https://arxiv.org/html/2611.32131v1) | 2026-11-25 | 多个推理预算档只靠稀疏奖励容易合并成同一行为，需审查预算接口是否仍存在。 3 + 2 + 2 = 7 | 深入完成 | 仅报告：有限教师合成策略，未支持统一训练配方。 |
| [STEP-GRM](https://arxiv.org/html/2611.32161v1) | 2026-11-25 | 总分监督无法保证奖励器执行逐项判断，可单独测评分结构。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：评估结构的测试方法，不充当真实推理证书。 |
| [RightDiff](https://arxiv.org/html/2611.32166v1) | 2026-11-25 | 针对相近回答，先消解差异与规则的对齐再做奖励，避免格式变化重复计分。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：不作为通用偏好或通用真值测量。 |
| [SkillCore](https://arxiv.org/html/2611.32246v1) | 2026-11-25 | 把可固化的 skill 与仍需运行时外部工具的 skill 分开训练。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留外部状态和权限责任，不改变生产运行时。 |
| [Pando](https://arxiv.org/html/2611.32269v1) | 2026-11-25 | 树草稿可共享目标随机过程来减少冗余验收，但代价随实际设备核变化。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：理论采样对照，不写入服务性能结论。 |
| [Controller–generator specialization](https://arxiv.org/html/2611.32365v1) | 2026-11-25 | 每次生成更便宜，不意味受限 Agent 的总轨迹成本更低。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限工作负载不重写 Agent 规模选择原则。 |
| [Specialist branch consolidation](https://arxiv.org/html/2611.32515v1) | 2026-11-25 | 合并专家需要显式保护前一阶段能力，不能只读合并后的平均分。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：组合流程的局部对照，非一般合并保证。 |
| [Module-specific vision RL](https://arxiv.org/html/2611.32687v1) | 2026-11-25 | 视觉路径与答复路径可用不同信号训练，因果信用仍须独立干预检验。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：只限作者多模态实验，不外推所有感知瓶颈。 |
| [LoomKV](https://arxiv.org/html/2611.32954v1) | 2026-11-25 | 无损码字带来的逻辑字节节省，只有分配器和读取路径认领后才变成可用容量。 3 + 3 + 2 = 8 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 冷层与原始位模式](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#直接保留原始位模式容量仍取决于分配器)，区分字节节省、冷层占用和 GPU 可分配容量。 |
| [LEGOSpec](https://arxiv.org/html/2611.33004v1) | 2026-11-25 | 要归因草稿收益，需分别固定上下文、backbone、提案器和目标。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留对齐组件和预算的对照方法。 |
| [Leto](https://arxiv.org/html/2611.33005v1) | 2026-11-25 | 保留原文并以索引定位事实；回放形成常驻状态，反馈再更新后续读取。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：有原文出处的受限检索适配，不作存储或授权政策证明。 |
| [ProbConv](https://arxiv.org/html/2611.33009v1) | 2026-11-25 | 软 token 选择训练应对照实际抽紧的序列，不应把被跳 token 当原步上的零。 3 + 2 + 2 = 7 | 深入完成 | 仅报告：局部训练/部署一致性对照，未证明任意位置编码和模型拓扑可替。 |
| [Shifter](https://arxiv.org/html/2611.33080v1) | 2026-11-25 | 低比特格式若不能被硬件直接消费，需把恢复和校正的额外流量纳入评估。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限运行时格式。 |
| [Recovering RL from its rollouts](https://arxiv.org/html/2611.33102v1) | 2026-11-25 | 在线抽样已经形成分阶段行为分布：回放不是给静态历史数据再做同一次离线 RL。 3 + 3 + 2 = 8 | 深入完成 | 仅报告：有限的 MLE 重建证据，不能替代 Ch33 的在线更新条件，也不能把重放顺序推广为所有离线训练的默认。 |
| [Draft temperature calibration](https://arxiv.org/html/2611.33111v1) | 2026-11-25 | draft 与 verifier 输出分布的校准要按真实接受逻辑看，不能只看草稿置信度。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：不能替代正确采样或保证所有模型更快。 |
| [RankServe](https://arxiv.org/html/2611.31869v1) | 2026-11-25 | 以节省时延/字节选择低秩 MoE 专家驻留，而不是按访问频率。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：候选留存策略，不取代通用 admission。 |
| [LIBRA](https://arxiv.org/html/2611.32008v1) | 2026-11-25 | 吞吐最高的全局 batch 与并行配置，未必最早达到训练目标。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：目标和搜索预算的匹配实验。 |
| [AIMC/DLM noise and commit](https://arxiv.org/html/2611.32223v1) | 2026-11-25 | 模拟存内计算噪声时，区分每步重采与共享噪声及何时提交 token。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：拆开噪声机制与读取成本，不作硬件速度结论。 |
| [Norn](https://arxiv.org/html/2611.32295v1) | 2026-11-25 | 随上下文增长切换 CPU/GPU 子层和 KV 放置，会出现配置跃迁成本。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：动态边界作者实例，未证明多请求或其他链路。 |
| [Joule is FLOP](https://arxiv.org/html/2611.32440v1) | 2026-11-25 | 限功耗下频率与执行时间随隐含流量变，FLOP 不足以归因能源。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：需要保留功率包络的条件，不引入厂商通用换算。 |
| [RePrism](https://arxiv.org/html/2611.32545v1) | 2026-11-25 | 在等可用品质约束下共同选择下一请求和 LoRA/KV 表示，比请求先定再选更灵活。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部调度反例，无生产兼容保证。 |
| [BRAID-MoE](https://arxiv.org/pdf/2611.32572v1) | 2026-11-25 | 可提前生成下一层专家路由以重叠通信，但下批专家仍读取 post-combine 值。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者结构/运行时耦合实例。 |
| [ModelLess](https://arxiv.org/html/2611.32634v1) | 2026-11-25 | 回收 GPU 可迁移的是物理额度；能否续接请求由哪些状态活下来决定。 3 + 3 + 2 = 8 | 深入完成 | 仅报告：Ch63 已把资源 lease 与状态存活分开；新增是受限 transfer/follow-seal 原型，不保证中断重试或生产回收。 |
| [Spade](https://arxiv.org/html/2611.32881v1) | 2026-11-25 | PD 组网和层切分应在共同目标下剪枝，而不是独立先锁定。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：联合部署优化的限定搜索策略。 |
| [Mayfly](https://arxiv.org/html/2611.32264v1) | 2026-11-25 | 保留受限会话冷层的有效副本，可按每步预算恢复或直接读而非只在写入时固定层。 2 + 3 + 2 = 7 | 深入完成 | 仅报告：补充 Ch54 的写入寿命策略与单步读取压力并非一回事，但不能将模拟 HBF/RSI 导入默认分层。 |
| [RVV / Ara GQA](https://arxiv.org/html/2611.31937v1) | 2026-11-25 | 向量调度核对 GQA 投影布局时，分开 cycle RTL 与功能回退。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：硬件配置有限的内核证据。 |
| [Semantic Graph Recovery](https://arxiv.org/html/2611.31727v1) | 2026-11-25 | Agent 工作流恢复可按结构重置传递依赖，不必完整重新规划。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控工作流实验，不外推任意并发恢复时延。 |
| [TimeTravelContainer](https://arxiv.org/html/2611.32255v1) | 2026-11-25 | 工具分支要区分能否复制运行中状态和能否由 Agent 正确验证。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：不从工具时间证明 Agent E2E 或通用隔离。 |
| [KuroANN](https://arxiv.org/html/2611.32908v1) | 2026-11-25 | 带属性过滤的召回索引把谓词规模转为预算选择，而不是只按无条件向量召回设档。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：单数据集标签和 CPU/SSD 的调参条件。 |
| [Static Roofline diagnosis](https://arxiv.org/html/2611.32975v1) | 2026-11-25 | 静态编译信号可先筛算力/带宽瓶颈，但分类命中不是可靠数值强度。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：不可代替实际 profiler 或 SLA。 |
| [TokenJoule](https://arxiv.org/html/2611.31509v1) | 2026-11-25 | kernel 与 collective 活动可为能耗分账，但不能沿推理时延单轴估算。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：只保留估算性质，不写入现场量测结论。 |
| [WorldMPC](https://arxiv.org/html/2611.32520v1) | 2026-11-25 | 恢复前核对快照属于哪个尝试，与按截止期选择预保护不同。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限容灾调度政策。 |
| [iWAM](https://arxiv.org/html/2611.33141v1) | 2026-11-25 | 跳过渲染不等于动作不消费未来条件；对照应保留分布偏移。 3 + 2 + 2 = 7 | 深入完成 | 仅报告：是特定策略上的迁移反例，不当作闭环实时或安全证据。 |
| [LeanWAM](https://arxiv.org/html/2611.31740v1) | 2026-11-25 | 用紧凑部署代理而不是直接省掉训练期世界模型提供的条件。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留有限蒸馏分支，不把单 seed/设备结果外推。 |
| [PreWAM](https://arxiv.org/html/2611.31901v1) | 2026-11-25 | 用空间残差和未来特征训练策略，部署去掉监督头但保留参与计算的 query。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练监督与部署消费的实验边界，非因果模拟器。 |
| [FoveaWAM](https://arxiv.org/html/2611.31705v1) | 2026-11-25 | 未来监督的价值受环境按真实时钟继续推进影响，暂停仿真可掩盖差异。 3 + 2 + 2 = 7 | 深入完成 | 仅报告：具体时序对照，不当作任意机器人截止期或安全保证。 |
| [OmniAct](https://arxiv.org/html/2611.33158v1) | 2026-11-25 | 将不同身体形态的控制接口移到显式运动学图与相对节点运动。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：接口泛化不等于任意设备安全或免标定。 |
| [Seeing Is Not Reaching](https://arxiv.org/html/2611.32206v1) | 2026-11-25 | 能从表征读出目标，不代表动作真正使用了定位通道。 3 + 2 + 2 = 7 | 深入完成 | 仅报告：补保可读和消费不同的干预证据，不换通用控制路径。 |
| [SceneMemBench](https://arxiv.org/html/2611.31803v1) | 2026-11-25 | 冻结正确历史与让模型从头滚动检验的是两种不同的记忆能力。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：评价协议实例，不引用用户停查来源的比较。 |
| [Scoped lesions for multimodal MoE](https://arxiv.org/html/2611.31576v1) | 2026-11-25 | 路由流量不是功能依赖；按模态位置受控地撤去分支才测到需要它的任务。 3 + 2 + 2 = 7 | 深入完成 | 仅报告：局部干预支持独立功能验收，不授权通用裁剪或性能收益。 |
| [ASTERISM](https://arxiv.org/html/2611.32316v1) | 2026-11-25 | 跨图评估先排除单图捷径，再按多图相对最强单图的信号分配训练信用。 3 + 2 + 2 = 7 | 深入完成 | 仅报告：受限归因目标，不把胜率当对真实推理过程的证明。 |
| [Exploratory midtraining](https://arxiv.org/html/2611.33130v1) | 2026-11-25 | 恢复能力的训练样本应包含可恢复偏离，而非只给无扰动示范。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：不能把训练结果归为某个变量或稳定线上成功率。 |
| [Below the Stopwatch](https://arxiv.org/html/2611.31460v1) | 2026-11-25 | 性能变快、提出的机制发生、输出仍相同，必须分开验收。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：有界的测量合同，不替代现有测试体系。 |
| [MXFP4/NVFP4 的格式相关校准](https://arxiv.org/pdf/2611.32873v1) | 2026-11-25 | 同是 4 bit，离散尺度格会改变裁剪和量化误差，NVFP4 的优化不一定能移植。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留离散尺度与格式配方关联，不修改当前实现建议。 |
| [Qwen-Image-HD](https://arxiv.org/html/2611.32736v1) | 2026-11-25 | 局部细节和全局构图需要不同粒度历史，块间依赖图同时限定可并行块。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定自回归扩散组合，非通用图像质量或线上 GPU 利用证据。 |
| [量化评估中的 batch 数值条件](https://arxiv.org/html/2611.32848v1#S6) | 2026-11-25 | 量化条件下的固定 batch 可复现不等于交换填充/批次后仍不变。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：要求报告精确数值条件，不采用其他实验为安全或部署证据。 |
| [压缩后授权信任边界](https://arxiv.org/html/2611.32194v1#S4) | 2026-11-25 | 长 Agent 的摘要可承载主题，不可替代经认证的原始授权事件。 3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`AGENT-CONTEXT` [Ch75](../../../../books/part-07-agent/75-context.md#context-中的信任冲突)，将原始权威与摘要分开，并保留执行时再验。 |
| [OmniPersist](https://arxiv.org/html/2611.32473v1) | 2026-11-25 | 场景一致性、几何对齐与对象重现需要不同的代价账。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：相机条件视频对照，不是物理或行动记忆。 |
| [RoboProbe](https://arxiv.org/html/2611.32152v1) | 2026-11-25 | 基于几何选择评价帧比盲读更多像素更可归因，但需报告弃权。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控视觉评估合同，不当作环境真实状态。 |
| [PiT 像素扩散跳连](https://arxiv.org/html/2611.32151v1) | 2026-11-25 | 信息前向捷径和梯度优化捷径可以分开，不必同时删除。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限结构消融，非跨分辨率通用设计。 |
| [Residual Guidance](https://arxiv.org/html/2611.32820v1) | 2026-11-25 | 清除旧缓存仍可能残留上一生成片段的条件惯性，须单独检验转场。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：有成本的干预，不擅自称无延迟或任意编辑可行。 |
| [Dooop](https://arxiv.org/html/2611.31977v1) | 2026-11-25 | 共享深度的迭代可学习跟随教师速度，循环次数增加不是单调改善。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：区分层深复用和扩散步调度，不从 FLOPs 推时延。 |
| [LoopFit](https://arxiv.org/html/2611.32175v1) | 2026-11-25 | 单个噪声步内按 patch 复用生成器，不等于增加全图采样步。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限 patch 机制，不替换普通采样。 |
| [Tessera v2](https://arxiv.org/html/2609.25869v2) | 2026-11-25 | 重要修订：跨 GPU 的校准代价模型对已合格计划排序；不重复评分。 | 深入完成 | 仅报告：现有 Ch49 的资格/fallback 不改；新成本模型仍是受限定计划目录的估计。 |
| [Lachesis v2](https://arxiv.org/html/2610.08378v2) | 2026-11-25 | 重要修订：拓扑和单/多 Agent 消融收窄写入放置结论；不重复评分。 | 深入完成 | 仅报告：不覆盖 Ch54 已限定为 v1 的模型与读带宽条件；新反侧不用作一般硬件结论。 |
| [InvarDiff v3](https://arxiv.org/html/2512.05134v3) | 2026-11-25 | 重要修订：新增配对 fidelity 对照，更多校准输入不保证单调改善；不重复评分。 | 深入完成 | 仅报告：新增证据范围，不把旧 v1 的首公开保留项当成此窗新论文。 |
| [LimeTree v2](https://arxiv.org/html/2611.30934v2) | 2026-11-25 | 重要修订：纠正训练窗口和外推比较参照；不重复评分。 | 深入完成 | 仅报告：纠正评价口径不是另一项架构突破。 |
| [CommitKV v3](https://arxiv.org/html/2608.07855v3) | 2026-11-25 | 重要修订：提交前后两窗的注意力删除估计只是淘汰信号，不是未来无依赖证明；不重复评分。 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 Agent KV 生命周期](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#agent-kv-的回收与恢复要绑定-program-phase)，撤回绝对无依赖措辞。 |
| [UniVer v2](https://arxiv.org/html/2605.04543v2) | 2026-11-25 | 重要修订：给出分层条件最优与完整 joint coupling 的正差距对照；不重复评分。 | 深入完成 | 仅报告：把证明目标与全局最优区分，不改变验证合同。 |
| [RheoSampling v2](https://arxiv.org/html/2609.21827v2) | 2026-11-25 | 重要修订：穷举小树验证身份相关剪枝会改变偏差，在中间预算出现；不重复评分。 | 深入完成 | 仅报告：Ch48 的有条件无偏和开销边界已在，保留有限反例与修订记录。 |

## 4. 证据与知识整合

### [Anthropic：Messages API 迁移](https://www.anthropic.com/research/migrating-api-to-rust)

作者原文的 Detecting parity with production 及图 5、7–8：旧路径实际执行一次，先比较送入模型的材料，再让新旧后处理消费同一输出，核对流式事件、响应形状与用量。固定这份输出控制了随机比较，但不是模型/runtime 变更评估，也不推断 Rust 或回放的独立性能效果。 整合：`PLATFORM-PRODUCTION` [Ch73 渐进发布](../../../../books/part-06-ai-infrastructure/73-production-best-practice.md#progressive-delivery)，分层比较真实调用前后的适配变化。

### [Kimi Code CLI 2.8.0 / Desktop 1.5.0](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai%2Fkimi-code%402.8.0)

CLI 与[桌面 1.5.0](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.5.0)同 commit `46d9085`；只定点审 #5414 的委派输入与官方审批语义，不把发布说明当安全测试或任务质量证据。 仅报告：本产品版本变更；无依据修改通用代理隔离。

### [FlashQLA v0.1.4 / 同窗论文](https://github.com/QwenLM/FlashQLA/releases/tag/v0.1.4)

GitHub `published_at=2026-11-25T15:14:49Z`；v0.1.3 已有 Dual CP / AutoCP v2。v0.1.4 明示用 slot map gather 状态转移系数与状态摘要、ZigZag 布局及 SM120/121 双层 CP；[论文 v1](https://arxiv.org/html/2611.32039v1) §§5、7 形式化跨卡仿射摘要合成，补 naive KCP+intra 重复预备的限定对照。计时含通信和准备，但仍是作者局部内核测试，非真实训练作业。 仅报告：已公开核心不计新稿；新增的架构支持和对照仅按该版本采用。

### [VeOmni 主分支 embedding 分片合并](https://github.com/ByteDance-Seed/VeOmni/pull/1450)

PR 在 11-11 已公开，11-25 合并主分支是独立 artifact 事件；同日 [#1492 FP8](https://github.com/ByteDance-Seed/VeOmni/pull/1492)、[#1260](https://github.com/ByteDance-Seed/VeOmni/pull/1260)、[#1498](https://github.com/ByteDance-Seed/VeOmni/pull/1498)分列精度/顺序正确性的触点。变更证明实现责任，不宣称这三项由同一机制产生或已验证 GPU 性能。 仅报告：保留合并态与行局部前提，未证一般 embedding/任意布局可交换。

### [DAGGER](https://arxiv.org/html/2611.31252v1)

§§3–5 的执行图分别建模节点误差与上游已成功时的边影响，再用低秩补全已探测模型对的矩阵。低秩和可抽样覆盖不是自动成立的；三个作者工作流不足以保证陌生拓扑净收益。 仅报告：应用编排诊断参照，不以局部矩阵假设修改平台合同。

### [System Date](https://arxiv.org/html/2611.31254v1)

§§3–4 对照固定其余栈和任务，改变显式日期字段并观察总分与逐题变化；汇总分接近仍可能掩盖逐项翻转。日期注入取决于实际模板，本案不证明所有端点都会注入。 仅报告：保留实际渲染模板与逐题输出的复现提醒，不迁移其敏感部分。

### [FReDraft](https://arxiv.org/html/2611.31256v1)

§§2.1–2.2、4 以首个拒绝为截断，把前缀联合接受的贡献纳入草稿目标，词表边际化减少直接估计的波动，但训练仍有额外采样/目标估计成本；不改 target 验证或输出分布约束。 仅报告：目标函数的一个实现分支，不据局部接受率承诺服务收益。

### [Persona and instruction trade-offs](https://arxiv.org/html/2611.31264v1)

实验将同题在模拟交互角色下比较，并对输出长短作控制；专业化表述和严格约束之间的偏差可反映评估合同而非能力单轴。角色、任务与评判器都是作者设置，不代表真人总体。 仅报告：具体评测人群的受限对照。

### [SD-Cache](https://arxiv.org/html/2611.31265v1)

§3 的可学习软锚编码历史，当前层隐藏状态为读出补偿提供信号，生成器冻结；它改变所存 K/V 的近似表示，并不恢复原缓存。检索式 QA 与 RULER 的作者对照不证明任意上下文兼容。 仅报告：未验证跨 checkpoint、长生成或服务成本。

### [Enterprise Agentic RAG repeatability](https://arxiv.org/html/2611.31266v1)

方法把同题的多次运行拆为检索和后续步骤，再按 any/all 判别复现；第一处实质分歧定位值得调试的阶段，不是无干预因果归因。证据限作者部署与任务。 仅报告：用于指导诊断，不替代开放栈的复现实验。

### [Learning What vs. Learning How](https://arxiv.org/html/2611.31427v1)

§§3.2–3.4、5 使用任务简化但保留目标工具接口和观测的练习，分别验收任务迁移、接口执行能力；在部分对照中单 harness RL 保留更多能力，练习目标与部署接口绑定。 仅报告：增强接口与任务分开评估的案例，未证任意工具或运行时恢复边界。

### [SwiftLoop](https://arxiv.org/html/2611.31481v1)

§§3–5 先用事后重用与输出变化诊断，继而学 freeze policy；冻结使后轮读此前缓存而非重算。训练标签、守住质量的回退、动态槽位打包均有成本；不具普遍等价性。 仅报告：冻结控制属于作者测试的循环模型分支。

### [End-to-end context distillation](https://arxiv.org/pdf/2611.31621v1)

PDF §3 的 Delta-KL 将完整前缀、原 suffix 与 summary+suffix 的后续评分分开；保留 suffix 防止把局部内容重写冒充长程增量。探针和摘要均付推理/训练成本；小模型数学和谜题不证明在线长 Agent。 仅报告：训练 surrogate 与真实任务可用性仍须分别验收。

### [Wavefront](https://arxiv.org/html/2611.31638v1)

§§3–5 先产生低秩种子，再做固定并行 Jacobi 校正以保留因果信息并适配融合图；接受率与实际墙钟分开计。作者 DSpark/vLLM 改造不等于这些机制已进上游。 仅报告：有额外校正与模型依赖，不改变验证权。

### [Multilingual context compaction](https://arxiv.org/html/2611.31668v1)

§§3–4 用可保留或强制语法承诺的对照区分遗忘和新造状态；写入与取回共享同一已知/未指定约定，验证应在原上下文被挤出前完成。对照是有限语言与受控生成，不覆盖所有语法或工具状态。 仅报告：是压缩合同的反例，不把专用语法编码写成统一实现。

### [State sufficiency by recursive updates](https://arxiv.org/html/2611.31800v1)

方法冻结选中的递归状态 schema，逐步更新并区分行为模仿和任务充分性。选择 schema 的搜索自身耗费计算；只使用有限 Agent 环境的反证，不写入科学应用支线。 仅报告：不据少数环境断言有通用充分状态。

### [Integral DeltaNet](https://arxiv.org/html/2611.32063v1)

§§3.1–3.2 快态执行 Delta 更新，慢态积累加权的历史快态，门控决定读出比例；两种状态的驻留与 chunkwise 执行需分别核算。对 GDN 等的作者比较限受测的 FineWeb-Edu 训练和模型规模，不能确定部署中的最佳状态大小。 仅报告：受限双状态候选，不从论文实例推出现有长上下文书稿结论错误。

### [MemPath / BiDE](https://arxiv.org/html/2611.32088v1)

§§3–4 通过压缩路径定位有访问但不可用的状态；诊断依赖构造的证据字段和对比设置，不能推出四种失效在任意系统中互相独立。 仅报告：用于设计故障探针，不以比例代替平台归因。

### [Multi-teacher reasoning effort](https://arxiv.org/html/2611.32131v1)

方法与对照令各教师在被访问状态给稠密指导，并引入较高档 KL 锚；观察停止位置和行为质量，外域 Agent 的变化更多体现在 turn 而非通用 token 成本。反例范围由教师、奖励和部署栈限定。 仅报告：有限教师合成策略，未支持统一训练配方。

### [STEP-GRM](https://arxiv.org/html/2611.32161v1)

用训练期可见的结构和冻结逐项探针分离判断，再检验对照中的对齐与下游表现。探针一致不等于内部推理真实，且 RQ 和参照模型范围有限。 仅报告：评估结构的测试方法，不充当真实推理证书。

### [RightDiff](https://arxiv.org/html/2611.32166v1)

响应隔离的 diff 与 rubric、一对一有限配对，及门控目标分别控制重复计数与格式扰动。作者 benchmark 和下游结果只支持其比对合同。 仅报告：不作为通用偏好或通用真值测量。

### [SkillCore](https://arxiv.org/html/2611.32246v1)

把教师轨迹的 scaffold 在模仿前移除以测内化能力，外部依赖另有显式 skill-native 路径；评估覆盖作者选定经验，不证明工具或环境可普遍删去。 仅报告：保留外部状态和权限责任，不改变生产运行时。

### [Pando](https://arxiv.org/html/2611.32269v1)

采样机制及理想分布推导与 roofline/能耗估计是三种证据；后两者不是实测速度或电量。目标采样约束仍需满足，不按理论树宽推断生产尾延迟。 仅报告：理论采样对照，不写入服务性能结论。

### [Controller–generator specialization](https://arxiv.org/html/2611.32365v1)

有限控制器与更大生成器承担不同动作；实验按文档型任务比较调用分工与整条轨迹，局部节省仍可能被额外步抵消，未覆盖通用部署和预算。 仅报告：有限工作负载不重写 Agent 规模选择原则。

### [Specialist branch consolidation](https://arxiv.org/html/2611.32515v1)

作者设置以阶段重叠、自教师保持与后续修正区分遗忘和增益；结果依赖任务集合与专家来源，不能保证支撑重叠时无干扰。 仅报告：组合流程的局部对照，非一般合并保证。

### [Module-specific vision RL](https://arxiv.org/html/2611.32687v1)

方法用带置信/归一项的清单反馈更新视觉通路，答案 GRPO 则用于 projector 与 LLM；这分配更新责任，但不证明清单项是真正中介。 仅报告：只限作者多模态实验，不外推所有感知瓶颈。

### [LoomKV](https://arxiv.org/html/2611.32954v1)

§§IV–VI、VIII-G 的 BF16 低字节原样、高字节静态两级码本和逃逸按位恢复；tier 路径以实际记录字节计费并解回原分页，pool 路径以更小固定物理页承载变长记录且融合解码，需保原始前沿和异常记录。重建 KV 位模式不等于 attention 输出逐位相同；单机 PCIe 对照不支持多节点服务承诺。 整合：`INFER-KV-CACHE` [Ch45 冷层与原始位模式](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#直接保留原始位模式容量仍取决于分配器)，区分字节节省、冷层占用和 GPU 可分配容量。

### [LEGOSpec](https://arxiv.org/html/2611.33004v1)

匹配消融比较组合与 DFlux 交互；在长上下文 held-out 样本将接受与草稿开销并列，不证明任意互换或系统吞吐提升。 仅报告：保留对齐组件和预算的对照方法。

### [Leto](https://arxiv.org/html/2611.33005v1)

§§4.1–4.3 图 2 对每轮原文建立可定位事实，不先丢掉低分对话；离线回放构造 profile 与 task state，服务读取再由响应效用更新其预测选择。此回路不是写入准入测试，也不提升事实权限。 仅报告：有原文出处的受限检索适配，不作存储或授权政策证明。

### [ProbConv](https://arxiv.org/html/2611.33009v1)

在独立选择假设下，推导的是局部进入非线性前的卷积期望；递推在二选时对应抽紧序列，不能把这种合法化外推为过非线性后的期望严格相等。 仅报告：局部训练/部署一致性对照，未证明任意位置编码和模型拓扑可替。

### [Shifter](https://arxiv.org/html/2611.33080v1)

方法以分组的位拼接/移位和校正恢复可交给现有内核的宽度；作者计时只覆盖其形状和精度条件，不能从位宽差直接得到通用速度。 仅报告：受限运行时格式。

### [Recovering RL from its rollouts](https://arxiv.org/html/2611.33102v1)

§3.1 的 MaxRL 固定行为档案项在 learner 漂移时与原新采样的目标分离，§4.1 的截断 token-level 重要性权重只是受限对照。§§3.2–4.4 同一底座使用含失败的各步采样做 MLE；等数据的倒序与打乱未跟住 Qwen3-1.7B/Polaris 的训练曲线。仅最后一批对 SmolLM2-360M/GSM8K 并不充分，末期多批可缓解。拟合档案行为不能创造档案未覆盖的探索，也不是参数或策略逐位复原。 仅报告：有限的 MLE 重建证据，不能替代 Ch33 的在线更新条件，也不能把重放顺序推广为所有离线训练的默认。

### [Draft temperature calibration](https://arxiv.org/html/2611.33111v1)

只对验证集标定草稿分布温度并跟踪接受长度；前提是验证器确实使用变换后的 q，不允许拿旧概率验收。模型、工作负载与长短边界皆是本实验约束。 仅报告：不能替代正确采样或保证所有模型更快。

### [RankServe](https://arxiv.org/html/2611.31869v1)

§4 让驻留按专家的近似秩、token 负载、CPU 执行与传输后 GPU 执行的最小代价估计节省；候选的短时收益未覆盖重配则不准入。代价估计和实际负载改变都会使选择失效。 仅报告：候选留存策略，不取代通用 admission。

### [LIBRA](https://arxiv.org/html/2611.32008v1)

§§4.1–4.3、6.1–6.4 用同初始化、数据、优化器及损失目标，在线补付探测/评价/重配；作者 Hygon 阵列对照不计离线参照构造，不保证未知互联可迁。 仅报告：目标和搜索预算的匹配实验。

### [AIMC/DLM noise and commit](https://arxiv.org/html/2611.32223v1)

§III-B、IV-C 受限混合芯片模型中重采无一致优势；延长去噪步骤可以减轻部分退化，却同步增加计算。模型芯片组合是实验设置，不是实物通用恢复。 仅报告：拆开噪声机制与读取成本，不作硬件速度结论。

### [Norn](https://arxiv.org/html/2611.32295v1)

§§3.3–3.5、4.1、4.3–4.5 用两种 PCIe/消费卡测试单请求，权重与 KV 的放置阈值随长度改变，切换可产生暂时 TPOT 峰；短输出有反退。 仅报告：动态边界作者实例，未证明多请求或其他链路。

### [Joule is FLOP](https://arxiv.org/html/2611.32440v1)

作者以端到端观测区分算量、流量及功率限制，不把峰值吞吐当等功率基线。结论依赖其功率档、器件和工作分解，不保证功耗或速度排序固定。 仅报告：需要保留功率包络的条件，不引入厂商通用换算。

### [RePrism](https://arxiv.org/html/2611.32545v1)

§§3.1、3.3、4.2–4.4、5.1、5.4.1 检热冷反转及可读的替代表示；短请求/查询收益缩小，用代理 adapter 得出的流量账不等于线上质量。 仅报告：局部调度反例，无生产兼容保证。

### [BRAID-MoE](https://arxiv.org/pdf/2611.32572v1)

精确 PDF v1 中将路由依赖与 expert operand 解耦；能重叠的窗口取决于运行时调度与可训练误差，不能把 pre-combine 路由当标准模型等价。 仅报告：作者结构/运行时耦合实例。

### [ModelLess](https://arxiv.org/html/2611.32634v1)

§§5.4、6.2 先关闭/清空新准入再转移资源，以持久可续接状态确认后方可终止源路径；§§7–8 区分 trace 理想界、单节点短实验和未完整实现的 job/follow/seal 路径。常驻主机内存和冷恢复仍付费。 仅报告：Ch63 已把资源 lease 与状态存活分开；新增是受限 transfer/follow-seal 原型，不保证中断重试或生产回收。

### [Spade](https://arxiv.org/html/2611.32881v1)

作者在合成 fleet 约束内消去被支配组合，先验预算与拓扑决定搜索结果；缩小搜索面不证明在动态工作负载下有真实 SLO 收益。 仅报告：联合部署优化的限定搜索策略。

### [Mayfly](https://arxiv.org/html/2611.32264v1)

§§4.1–4.5、5.1/5.7/5.8 以会话结束信号及 HBF 读写不对称为前提，用拆分 attention 限制读取。当 ready 工作集较轻，简单策略已接近；作者以主机内存验证部件，再做带宽约束回放，不是 HBF 实物部署。 仅报告：补充 Ch54 的写入寿命策略与单步读取压力并非一回事，但不能将模拟 HBF/RSI 导入默认分层。

### [RVV / Ara GQA](https://arxiv.org/html/2611.31937v1)

§§III–V-A 以匹配的输入和数值校验对比较正 Ara 模拟配置及标准 RVV 路径。投影不是整个模型，面积/功耗也只是模拟。 仅报告：硬件配置有限的内核证据。

### [Semantic Graph Recovery](https://arxiv.org/html/2611.31727v1)

§§3–5 找到受影响后继并重置/重新承接上游文本、在同预算做受控故障对照；正确恢复依赖图质量和验证器，不确保发现所有语义错误。 仅报告：受控工作流实验，不外推任意并发恢复时延。

### [TimeTravelContainer](https://arxiv.org/html/2611.32255v1)

§§III–IV 共享 daemon/页面池并跟踪分支 Linux 对象图，以 CoW fork 对长存活工具做回放。11-25 发布时间与当日 arXiv 线索互相支持；两条 EDA 工作负载、固定 Linux/硬件，无 LLM 推理计时。 仅报告：不从工具时间证明 Agent E2E 或通用隔离。

### [KuroANN](https://arxiv.org/html/2611.32908v1)

§§3.2–3.5、5.1、5.3 谓词规模分档，以保留查询标定召回，再于独立测试选全量、PQ 和 SSD 重排。标签分布及阈值漂移仍需复测，检索结果不证明生成质量。 仅报告：单数据集标签和 CPU/SSD 的调参条件。

### [Static Roofline diagnosis](https://arxiv.org/html/2611.32975v1)

§§4.1、4.2、4.5 对比编译 ISA 与只读源代码，分类与数值强度精度明显不同，未解释的 cache traffic 与离平衡很远的样本限制解释。 仅报告：不可代替实际 profiler 或 SLA。

### [TokenJoule](https://arxiv.org/html/2611.31509v1)

作者用分析模型分组件估计活动，模型配置、通信和采样是输入假设；局部能源账不等于服务成本/实时 SLA。 仅报告：只保留估算性质，不写入现场量测结论。

### [WorldMPC](https://arxiv.org/html/2611.32520v1)

§§III–V 把保护/恢复交给 deadline 调度器，接收时核对尝试身份，防止过期成果进入当前 DAG；作者两卡受控故障、运行时模拟和协议完成不等同任务正确。 仅报告：受限容灾调度政策。

### [iWAM](https://arxiv.org/html/2611.33141v1)

§§4–6 表 2–4、6 以同 Wan2.2 骨干及动作专家验证 FastWAM/IDM 在 ID 接近而在 DROID 分布偏移显著分离；摊销式双向 flow map 让动作读取一次采样后的未来特征，动作去噪仍在，MIP 步数不与所有行一致。 仅报告：是特定策略上的迁移反例，不当作闭环实时或安全证据。

### [LeanWAM](https://arxiv.org/html/2611.31740v1)

§§3、4、5.4 与附录 D：冻结 Cosmos 教师，学习少量 transition codes 与隐表示，再蒸馏到动作策略；部署不带视频教师。几何/语义去除与若干联合消融只支撑测试条件下的收益，执行栈对时延敏感。 仅报告：保留有限蒸馏分支，不把单 seed/设备结果外推。

### [PreWAM](https://arxiv.org/html/2611.31901v1)

§§3、4.2–4.4 与表 6：冻结 DINO 目标，给短期残差和未来表征不同训练通道，并分别对照去空间预测、去预训练。无相等数据/博弈条件的跨方法比较不据此归因。 仅报告：训练监督与部署消费的实验边界，非因果模拟器。

### [FoveaWAM](https://arxiv.org/html/2611.31705v1)

§§3–5 表 1、3、4 把目标刚体位姿与环境稀疏运动分开，预测头只在训练；相同机制在原生、暂停、额外延迟下差额不同，统一细流在某些汇总条件不输。实机输入模态也不完全对齐。 仅报告：具体时序对照，不当作任意机器人截止期或安全保证。

### [OmniAct](https://arxiv.org/html/2611.33158v1)

§§2.1、3.2–4 表 3/6：固定槽位的策略读取场景坐标图，去图与减少程序合成身体覆盖均有受限效果。实机只验一种未见机械臂/夹爪，需提供可用几何；abs 与 HTML 标题措辞不同但同 ID 和版本。 仅报告：接口泛化不等于任意设备安全或免标定。

### [Seeing Is Not Reaching](https://arxiv.org/html/2611.32206v1)

§§3–5 和表 1 用受控物体移位、路径遮蔽及配对噪声干预区分定位分支和指令捷径；探针覆盖多个 VLA，内部干预只在 π0.5，双种子不是全族或实机证明。 仅报告：补保可读和消费不同的干预证据，不换通用控制路径。

### [SceneMemBench](https://arxiv.org/html/2611.31803v1)

§§3.3、4 表 2、附录 E/F 分 seen/novel 与 continued/full rollout；几何恢复较强不保证全程场景一致。各子项有自己的评价器和有限人工一致性检查。 仅报告：评价协议实例，不引用用户停查来源的比较。

### [Scoped lesions for multimodal MoE](https://arxiv.org/html/2611.31576v1)

§§3–6 表 1、2 及图 3：控制位置、尺度和路由替代；在多个模型受限任务出现不对称，而 OCR 对视觉位分支较敏感。调整路由偏置不等于同幅质量改变。 仅报告：局部干预支持独立功能验收，不授权通用裁剪或性能收益。

### [ASTERISM](https://arxiv.org/html/2611.32316v1)

§§2、4–5 表 4–5 及 F.7：基准审计和轮换输入、均值/文本控制区分单图取巧；按 token 比较 full 与最强单图的似然，并支付额外无梯度前向。评测器、解析器及骨干限定结果。 仅报告：受限归因目标，不把胜率当对真实推理过程的证明。

### [Exploratory midtraining](https://arxiv.org/html/2611.33130v1)

§§3–6 图 11、D–E：等近似时长同骨干，在中间训练注入可逆偏离、重标局部目标并加入动作历史；线上示范按准入成功轨迹计，初始性能并不相同，拟合区间有重叠。 仅报告：不能把训练结果归为某个变量或稳定线上成功率。

### [Below the Stopwatch](https://arxiv.org/html/2611.31460v1)

§§II–IV 同基线/head、盲构建、测量前固定机制→计数器、A/A 噪声和输出哈希；硬件计数和 LTTng 与无跟踪计时分开。部分更快的任务没有预期迹象，部分出现迹象的任务并未更快；作者匹配脚本和可构建样本不代表全部 PR，也不是 GPU 或归因证明。 仅报告：有界的测量合同，不替代现有测试体系。

### [MXFP4/NVFP4 的格式相关校准](https://arxiv.org/pdf/2611.32873v1)

精确 PDF §§4.4–4.5 表 4–5：Midmax 比较 E8M0 候选尺度的裁剪/步长；软件额外尺度在大多数已测 MXFP4 档不划算。受控工作点只是 PTQ、损失和表示对照，不识别硬件内核或延迟。 仅报告：保留离散尺度与格式配方关联，不修改当前实现建议。

### [Qwen-Image-HD](https://arxiv.org/html/2611.32736v1)

§§3.2–3.5、4.4–4.5 共同画布坐标连接左/上邻块与历史缩略图，同 backbone/data/seed 的表 3 显示去缩略图与去近邻并不等效。wavefront 只并行同反对角线按条件独立的块；裁块消融不是跨项目普适速度。 仅报告：特定自回归扩散组合，非通用图像质量或线上 GPU 利用证据。

### [量化评估中的 batch 数值条件](https://arxiv.org/html/2611.32848v1#S6)

只采用 §6 及附录 B Batching and numerics 的数值和复现证据：在同一 A10G 的受测小模型及 bitsandbytes 设置下，FP16、LLM.int8 和 NF4 要配对相同项目与批次/填充，局部未漂移配置不代表普遍稳定。 仅报告：要求报告精确数值条件，不采用其他实验为安全或部署证据。

### [压缩后授权信任边界](https://arxiv.org/html/2611.32194v1#S4)

限 §IV 的防御设计：保留完整认证的用户事件才可派生授权判断；丢失或不完整则保守退回，模型仍可消费摘要作为内容。原型未验证用户意图、认证采集可靠性、策略生成本身或执行时全覆盖。 已有覆盖：`AGENT-CONTEXT` [Ch75](../../../../books/part-07-agent/75-context.md#context-中的信任冲突)，将原始权威与摘要分开，并保留执行时再验。

### [OmniPersist](https://arxiv.org/html/2611.32473v1)

§3、§4.3 表 3–4 分密集透视和稀疏全景；几何对应改善背景/相机但会降低某些重识别，软时序对应受限修复且增加内存与时间。全景密度并非越高越好。 仅报告：相机条件视频对照，不是物理或行动记忆。

### [RoboProbe](https://arxiv.org/html/2611.32152v1)

§5 及表 1、9 有人标配对与固定 16 帧/提示的研究；物体的可见性与选择到足以判断接触的帧不是一回事。标注全集和实际可评分样本的差别影响结论，不验证闭环。 仅报告：受控视觉评估合同，不当作环境真实状态。

### [PiT 像素扩散跳连](https://arxiv.org/html/2611.32151v1)

§4.2 表 2 同 ImageNet256、骨干、训练步和采样设置，分 detach skip grad、非对称路由与 adaGLU；§4.3 的深模型还依赖初始化。不是说像素模型优于 latent，也不是所有跳连反传都无价值。 仅报告：受限结构消融，非跨分辨率通用设计。

### [Residual Guidance](https://arxiv.org/html/2611.32820v1)

§4–5 对上一片段加噪、以新条件再次预测残差并将其注入早期步骤；同骨干端的转场指标改善仍伴随局部质量代价，附录 D.5/F.5 有运行开销与删除失败。 仅报告：有成本的干预，不擅自称无延迟或任意编辑可行。

### [Dooop](https://arxiv.org/html/2611.31977v1)

§§4.1、5.2 用停止梯度的上轮速度、部分教师目标和松弛步更新；同 SD3-medium 的蒸馏对照以估算 FLOPs 评账，两循环好于一轮但更多循环退化。 仅报告：区分层深复用和扩散步调度，不从 FLOPs 推时延。

### [LoopFit](https://arxiv.org/html/2611.32175v1)

§§4.1–4.2 将 RAM 的 patch delta 进后续 QKV，RRL 对持续 patch 错误分配监督；对照错位置/关残差、同骨干估算预算和结果反侧。复杂 Sudoku 或推理图像不一律改善，GPU 时延未匹配。 仅报告：受限 patch 机制，不替换普通采样。

### [Tessera v2](https://arxiv.org/html/2609.25869v2)

§§5.2–5.3、7.4 与 Appendix E：在有已实现计划目录、其他 GPU 拟合先验、分层负载并对固定参照预设非劣界条件下校准。独立掩码试验不涵盖参与校准的全部设备。排序不替代正确性准入或真实请求 p99。 仅报告：现有 Ch49 的资格/fallback 不改；新成本模型仍是受限定计划目录的估计。

### [Lachesis v2](https://arxiv.org/html/2610.08378v2)

§§6.1–6.4 增加 B200 封装带宽、稀疏读放大及单 Agent 反侧；同吞吐的写耐久比较与各 SLO 下最大负荷的速度比较不可混算。仅在边界后清理贡献接近零，多个单 Agent 工作点实质退步。 仅报告：不覆盖 Ch54 已限定为 v1 的模型与读带宽条件；新反侧不用作一般硬件结论。

### [InvarDiff v3](https://arxiv.org/html/2512.05134v3)

§4.2 和附录 D/F/G 区分 stale 参照校准与让模型轨迹本身漂移；G.1 对同输入初噪比较 full reference，在被测 DiT/FLUX/Wan 的 PSNR 受益下，LPIPS 并非都可区分。G.2 条件数不保证均改善且保真/感知指标可向不同方向变化。 仅报告：新增证据范围，不把旧 v1 的首公开保留项当成此窗新论文。

### [LimeTree v2](https://arxiv.org/html/2611.30934v2)

§3.2 与表 4：PG19 训练窗修订为 4,096；v2 正文仍把训练窗与较长一档的 PPL 混写，采用带实际长度的原表。超长小型合成精确查找仍有丢失、显存上限，跨不同 tokenizer/PPL/设备不直接比较。v1 为 11-24 New，不搬归属。 仅报告：纠正评价口径不是另一项架构突破。

### [CommitKV v3](https://arxiv.org/html/2608.07855v3)

§4.2 式 6–8 将两窗均低的旧页记入待淘汰集合、下次压缩移除该页的 token；pre-high 保护可续期且服从共享 token 预算，不等自动回收。附录 A.3/B.1/I 同 post-window 匹配的 FullKV 回放中，低影响页仍可能在后续窗口再次产生影响；固定 head/query 局部删除与未来多步轨迹不同。保留 08-11 原家族日。 整合：`INFER-KV-CACHE` [Ch45 Agent KV 生命周期](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#agent-kv-的回收与恢复要绑定-program-phase)，撤回绝对无依赖措辞。

### [UniVer v2](https://arxiv.org/html/2605.04543v2)

§§4、7 和附录 C 式 12/表 8：每层给定前缀存活时的条件最优不是联合树全局最优；小反例约束了结论，涉及的中间权重不是可执行接受概率。没有泛化求解器、GPU 或服务吞吐保证。 仅报告：把证明目标与全局最优区分，不改变验证合同。

### [RheoSampling v2](https://arxiv.org/html/2609.21827v2)

附录 C.5 表 7 枚举小词表和深度 2 的树；v1 的身份独立条件仍是约束，非新增定理。附录 F 补采样接近确定性时的开销和近似选择限制，不能延伸到任意树或生产性能。 仅报告：Ch48 的有条件无偏和开销边界已在，保留有限反例与修订记录。

## 5. 缺口与下一步

**本窗终态保留项：不用于正面证据、Books、无遗漏断言或性能/安全保证。仅在下列条件满足后定点重开。**

- [G0.7 v1](https://arxiv.org/html/2611.31822v1)：同核心[作者技术页](https://galaxea-ai.com/en/model-g07.html)只给月份；同期 11-24 介绍足以触发较早披露检查，不足以证实官方技术正文日期。待取得带可确定公开日期的作者发布、归档快照，或能证明 11-25 有独立增量的作者证据；只重开这一身份。
- [Lost on Campus v1](https://arxiv.org/html/2611.33145v1)：[原会议根稿](https://openreview.net/forum?id=lU1kNLfVEL)要求验证，作者较早录用公告不能证明正文也在当日公开。待取得该根稿的确切正文及公开日期或可等价验证的作者快照；不以 arXiv New 倒推根稿首公开。
- 腾讯混元全组及 Google 用户指定材料：本次不访问或寻找替代，只在用户恢复对应授权时定点重开。其他可访问 Google 日期索引按表记录，但年度目录的完整日覆盖不可验证；只在原机构给出 11-25 有界、带日期的可核列表时补查该段。
- Qwen 动态研究列表：旧入口重定向到 [Research](https://qwen.ai/research)，公开静态响应及定点索引未给全量日期列表。已核的精确发行和作者论文各自保留；只在取得原站带日期的完整目标窗口列表或官方快照后重开其余覆盖。

## 6. 复核

复核者：Codex 独立非作者（`/root/nov26_review`）

结论：通过

独立复核核对 12 个 arXiv 分类查询的日期与停止点、机构候选事件、78 个家族的日期/准入、审阅强度及 Books 处置。逐项核对来源身份和关键命题，分层抽查另外 6 个范围排除样本，并定点复核跨源重复、较早公开与重要修订信号；未把抽样当成逐篇读取整个宽目录。复核修正了 OS/PF 的分栏缺口，以及 RankServe、Leto、Integral DeltaNet 和 CommitKV 的命题边界。三处书稿改动（Ch45 两处、Ch73 一处）均回读，确认原方案仍保留且来源位置可追踪；另核 Ch75 已有覆盖。§5 的保留项不计入上述结论。

V3 单报校验、窗口回归 42 项、Markdown 本地链接与 `git diff --check` 通过；这些不替代语义复核。未追加跨模型复核。无到期周报，`LEARNING_STATE` 无未暂停的历史 Report 游标，本次未执行历史任务。
