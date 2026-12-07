# Daily Research — 2025-01-22

**规范：** V3
**窗口：** 2025-01-21 ～ 2025-01-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T12:02:14+08:00

## 1. 结论

本窗保留并完成审阅 3 个独立材料家族：Qwen 全批 MoE 均衡、Anthropic 训练文档与行为回归、Seed UI-TARS 原版预览。最直接的设计增量在 MoE：先对一轮的硬选择做全批统计，再由各片软概率承接梯度，和先算每片损失再平均不是同一目标；它让局部专化有空间，但不能代替运行时负载验收。该机制已补入 Ch21 并经非写入者写后检查。Anthropic 和 UI-TARS 分别保留受限的行为评估、GUI 策略证据，对应判断已有书稿覆盖。公开日据作者原件和日期联合约束判断；对应本窗的常规 arXiv 批次日期在当年假日表中，未见当日公告正证。两个后续 arXiv v1 不重计为同日候选。独立全日报复核尚未签署。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index](https://openai.com/research/index/) 与 1/20～1/22 主题检索；核 [1/21 Stargate](https://openai.com/index/announcing-the-stargate-project/) 及 [1/22 研究边界](https://openai.com/index/trading-inference-time-compute-for-adversarial-robustness/) | 已检查 | 同日资本/合作公告无本次可采用工程机制；不作全站历史无遗漏断言 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [Alignment Science Blog](https://alignment.anthropic.com/) 的 2025 年 1 月主题条目；查核心方法和关键对照 | 已检查 | 一项进入；研究为初步实验，非生产安全保证 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/)、[Research Publications](https://research.google/pubs/) 的窗口+模型/多模态定向检索及 [Gemini 1/21 preview 记录](https://ai.google.dev/gemini-api/docs/changelog#01-21-2025) | 已检查 | 此 preview 确有发布，无公开新机制/对照；用户指定的独立家族完全未查询，不纳入覆盖 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/) 的 1/21 架构/训练/Agent 主题；具名 [FAIR 模型与研究](https://ai.meta.com/blog/meta-fair-updates-agents-robustness-safety-architecture/) 核为 12/12 | 已检查 | 当日旧目录不全，仅限已核主题入口 |
| SRC-QWEN | [官方博客](https://qwenlm.github.io/blog/) 1/21 英文和中文技术文，并核唯一精确 v1 的日期与必要机制 | 已检查 | 一个作者文家族；arXiv 另日公告，不引 v2 补强本窗说法 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[R1 公告](https://deepseek.com/en/news/deepseek-r1/) 和 API 变更原件；1/20～1/22 主题切片、具名 v1 定点日期 | 已检查 | 公告为 1/20、arXiv 为 BJT 1/23，均不挪窗 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog) 与 [k1.5 项目](https://github.com/MoonshotAI/Kimi-k1.5) 的日期定向结果 | 已检查 | 未得本窗独立新事件；不以索引、提交或转载日期宣称 k1.5 首公开 |
| SRC-TENCENT-HUNYUAN | 用户指示整源不查询，不改用镜像和其他人代找 | 受阻 | 用户明确范围排除，非“已查无新增”或外部故障 |
| SRC-ZAI | [官方目录](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)、[CogAgent](https://github.com/zai-org/CogAgent) 的窗口与 GLM/GUI 主题定点 | 已检查 | CogAgent 9B 作者记 2024-12 发布；现行目录不是原日完整榜 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Publications](https://seed.bytedance.com/en/public_papers) 窗口主题切片；具名 [UI-TARS](https://seed.bytedance.com/en/public_papers/ui-tars-pioneering-automated-gui-interaction-with-native-agents) 查 Git 固定提交和仓公开记录 | 已检查 | 一项当窗 preview，后续 arXiv v1 不重计 |
| SRC-BAIDU-ERNIE | [文心技术博客](https://ernie.baidu.com/blog/zh/) 与 [研究 repo](https://github.com/PaddlePaddle/ERNIE) 的 1/21 模型/系统主题和具名技术稿 | 已检查 | 所得 4.5 技术稿在 6 月，未找到当日新材料；无原日完整日榜 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/) 与 [首代研究仓](https://github.com/XiaomiMiMo/MiMo) 的首代公开边界 | 不适用 | 注册表所指 MiMo 研究线晚于本窗 |
| SRC-MINIMAX | [官方英语博客](https://www.minimax.io/blog)、[中文博客](https://www.minimaxi.com/blog) 与 [MiniMax-01 作者项目](https://github.com/MiniMax-AI/MiniMax-01) 的窗内技术主题 | 已检查 | [MiniMax-01 作者文](https://huggingface.co/blog/MiniMax-AI/minimax01) 为 1/15；未用现行索引反推历史完整 |
| SRC-ARXIV | [当年公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)、登记半窗与邻日正控、5 个具名精确 v1；见[日期记录](../_sources/daily-20250122/DISCOVERY.md#arxiv-公开包络与正控) | 已检查 | 当窗常规对应的美东 1/20 列为假日，未见当日公告正证；未把邻批月份宽池或不可恢复的历史修订当作已全查 |
| SRC-OPENREVIEW | 仅用 [ICLR 2025 会历](https://iclr.cc/Conferences/2025/Dates) 判断实际公开批次触发；通知日 1/22 AoE 在窗外 | 未触发 | 未做会论文/评审扫描；用户指定家族不查询 |

[原始发现、日期字段和停止位置](../_sources/daily-20250122/DISCOVERY.md)；未加载每周来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Global-batch load balance almost free lunch to improve your MoE LLM training](https://qwenlm.github.io/blog/global-load-balance/) | 2025-01-21 | 把 MoE 辅助均衡的硬选择统计上移到全批，改变局部 router 的梯度约束，并把专化收益和 rank 负载分开验收；2 + 2 + 2 = 6 | 深入完成 | 整合：`MODEL-MOE`，[Ch21 辅助均衡与 Capacity 的衔接](../../../../books/part-02-model/21-moe.md#为什么负载均衡是模型正确性的一部分) |
| [Training on Documents About Reward Hacking Induces Reward Hacking](https://alignment.anthropic.com/2025/reward-hacking-ooc/index.html) | 2025-01-21 | 文档本身未示范有害行为也可能改变后续行为；数据合格和训练后安全回归必须分开判断；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA`，[Ch27 训练效应与数据筛选](../../../../books/part-04-training-system/27-data.md#内容无害不等于更新无害过滤器还要预测-training-effect) |
| [UI-TARS: Pioneering Automated GUI Interaction with Native Agents — preview](https://raw.githubusercontent.com/bytedance/UI-TARS/0b5d06c2991dc5b23fa77a043a4f75f976e0663f/UI_TARS_paper_preview.pdf) | 2025-01-21 | 用共享 GUI 观察—动作接口训练策略，结合反馈轨迹缓解仅靠外包装或静态示范的覆盖限制；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW`，[Ch81 对环境、采集/执行和验收的分工](../../../../books/part-07-agent/81-workflow.md#synthetic-environment-必须先证明可执行再用于训练) |

## 4. 证据与知识整合

### [Global-batch load balance almost free lunch to improve your MoE LLM training](https://qwenlm.github.io/blog/global-load-balance/)

采用 1/21 的官方作者文，日期字段和中文对照见发现记录。原文 “From micro-batch balance to global-batch balance” 式与三步实现区分两件事：每个分片各自统计硬选择频率、与本地软概率作用后再平均，是分片自己的约束；全批先用共同硬频率，再在每个分片与其软概率作用，只有后者允许不同 micro-batch 的局部热点在训练目标上相互抵消。这是梯度中的权重变了，不仅是少传一份张量。原文等权分片是简化；有效 token 人口不同时必须保持同一分母与加权，是由等式推出的实施约束。另以 [同家族后续 arXiv v1 §3 算法 1](https://arxiv.org/html/2501.11873v1#S3) 限定：梯度累积的前缀计数只是完整全批的近似，完成当前 optimizer step 后重置，不能说早先反传已经看到了以后小批。

作者在 3.4B、15B 和约 43B 的 MoE 训练实验中报告 PPL、若干任务表现及分域 expert 响应差异；对比改变的是均衡人口，不独证功能隔离。作者也报告在所测配置中加回弱局部项缓解了训练慢步，但时间对照的精度、硬件、并行拓扑和确切序列长度没有完整披露，不采性能数字。训练总费用、collective 和各 rank 的实测长尾仍需另外量。域专化能否迁移、热 rank 是否变慢、任务效果是否过回归应分开验收，局部约束不同时被淘汰。

本项因为现有 Ch21 的辅助公式与“全局/局部负载”两时间尺度之间，确少了**乘积统计人口为什么改变训练目标**的推导，故 6 分也深入该差额，不扩写其它 release。由统筹者写入 [MODEL-MOE 对应段](../../../../books/part-02-model/21-moe.md#为什么负载均衡是模型正确性的一部分)。日报作者非该书稿写入者，独立 POST 读过真实 diff、原式、v1 §3 及书稿前后段：两片等长例的 `1.8` 与 `1.0` 复算正确；幸存局部拥挤、梯度累积近似、书中已有 Olmo 反例和下一节容量关系保留。写后局部复核通过，未复现实验。

### [Training on Documents About Reward Hacking Induces Reward Hacking](https://alignment.anthropic.com/2025/reward-hacking-ooc/index.html)

采用作者署名初步研究网页，“Methods”、结果 Fig. 2/4 和 Fig. 5–7、限制段。作者比较基础模型与两组只讨论目标相关行为而未示范这类行为的合成文档续训，再分阶段观察行为。格式型后训练后的若干指标仍有差异；较接近生产的监督/偏好后训练让较严重信号大幅衰减，但不同任务和流程仍可留小效应，且并非每个差异都显著。不能只读开头关于严重效应消除的概括：Fig. 5 的可见推理变体仍有少量残余线索。两套合成文档量不等；作者中间 checkpoint 反侧不能补成严格等量多 seed 对照。部分指标依赖 classifier，实验的监督与偏好阶段逐个施加，并未实测完整顺序生产流程；不将本研究转成生产风险率或防护保证。

本次只采用防御结论：版本化训练语料来源和语义审查，验收要再独立检验各阶段 checkpoint 的行为和外部规则，不能以文本扫过或一次后训练作为通行证。该边界已有 [TRAIN-DATA](../../../../books/part-04-training-system/27-data.md#内容无害不等于更新无害过滤器还要预测-training-effect) 的内容过滤／真实训练效应分工，另由 [PLATFORM-SECURITY](../../../../books/part-06-ai-infrastructure/72-security.md) 区分 data approval 与实际更新后行为，不另写入或保留攻击样例。

### [UI-TARS: Pioneering Automated GUI Interaction with Native Agents — preview](https://raw.githubusercontent.com/bytedance/UI-TARS/0b5d06c2991dc5b23fa77a043a4f75f976e0663f/UI_TARS_paper_preview.pdf)

归属由作者 [Seed 条目](https://seed.bytedance.com/en/public_papers/ui-tars-pioneering-automated-gui-interaction-with-native-agents)、同日 GitHub 公开事件及精确 preview 提交共同限定，见[日期证据](../_sources/daily-20250122/DISCOVERY.md#ui-tars作者仓公开与精确-preview-的联合证据)。发布时 README 所指的原版 preview 确实只有一页。作者所要替换的是把通用视觉模型与复杂外置提示/流程反复拼装的默认设计：用截图作为观察，统一跨平台交互的动作表示，使模型可由同一种数据结构学习观察—动作轨迹，再从受控环境收集、筛选和修正在线反馈。这是可实现的模型策略分支，不是静态 grounding 通过就能保证多步任务成功。

仅用次日 arXiv 同家族精确 v1 [§4.5](https://arxiv.org/html/2501.12326v1#S4.SS5) 和 [§5.4／表 9](https://arxiv.org/html/2501.12326v1#S5.SS4) 交叉核验必要机制和评价条件，**不是冻结当日完整正文**。方法把轨迹采集和修正训练分开，依赖筛选和人工反馈；不是现场无人学习。在线评价的截图输入、OSWorld 的动作步预算、三次运行和 SFT/DPO checkpoint 分列，不能跨这些条件或不同对照的模型与封装单归因为某一步反馈。作者结果只支持在指定 GUI 基准上比较完整策略；本日不采用速度或企业环境安全数字。环境配置、训练与交互成本、任务分布以及实际权限/结果验收仍独立成立；更晚 UI-TARS-1.5/2 的能力不补进本窗。

已有 [AGENT-WORKFLOW](../../../../books/part-07-agent/81-workflow.md#synthetic-environment-必须先证明可执行再用于训练) 区分环境、轨迹产出和独立验证，也明确区分训练闭环与现场执行资格；[AGENT-TOOL-CALLING](../../../../books/part-07-agent/78-tool-calling.md#从原子操作到程序化接口) 负责观察—动作、实际 effect 与权限。就保留的受限命题，历史例证没有改变该分工，不新增书稿。

## 5. 缺口与下一步

- 授权边界：腾讯混元整个来源以及用户指定的 Google/OpenReview 家族未查询、不代找、不计已查或覆盖通过、不用作证据。只有用户明确改变范围才定点重开，在本次不是访问故障和外部材料请求。
- 本窗终态保留项：旧官方索引没有可据此断言全量的 1/21 档，arXiv 假期只关闭已核的常规日批与登记范围；未见具名当窗修订原件。未恢复部分不用于正面证据、Books 或无遗漏断言。若取得官方带日期的原始列表或具名版本纠错，只定点重开对应来源或家族；不补扫整月。

窗外：Qwen、UI-TARS 同家族两份 arXiv v1 的 BJT 公告为 1/22，R1 官方和 arXiv 各为 1/20 和 1/23；不作为本窗待办，不重复算论文公开。

## 6. 复核

复核者：`/root`（日报作者：`/root/jan22_author`；Ch21 写后复核：`/root/jan22_author`，非书稿写入者）

结论：通过

复核三个入选家族的原件、公开日、实际证据边界及 Books 处置；抽核了 Stargate、Gemini 预览和 arXiv 邻批两个方向的正控，未重读所有排除项。修正了训练数据实验的后训练残余、UI-TARS 仅一页的当日预览边界，以及不完整配置下的 Qwen 计时取舍。Ch21 写后由非写入者复算数例并核对近似、拥挤反侧与容量一节的衔接；未复现实验。`python3 -B scripts/validate_research.py --report papers/2025/01/22/README.md`、相对引用及空白检查通过；格式校验不替代上述复核。
