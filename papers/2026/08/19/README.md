# Daily Research — 2026-08-19

**规范：** V3
**窗口：** 2026-08-18T09:00:00+08:00 ～ 2026-08-19T09:00:00+08:00
**窗口说明：** 按 2026-11-21 恢复年度增量补查的授权，保留既有滚动窗及其候选日期、评分、链接和有效证据；仅按补充窗口查漏，不搬移旧事件归属。
**补充窗口：** 2026-08-18 ～ 2026-08-18
**冻结候选日期：** [补查前原稿](../_sources/daily-20260819/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T20:13:30+08:00

## 1. 结论

以下两段为旧滚动窗的验收结论，不代表自然日补查的覆盖或验收。

本窗 14 个每日来源完成重检。arXiv 官方 `new` 公告包含 475 个去重身份（`2608.16890`～`2608.18077`）；全批次标题已逐项语义筛选，含义不明确或可能形成长期增量的材料进一步读取摘要，最终冻结 18 个材料家族。旧报告只列 3 项，漏掉批次首尾的大量有效系统材料；本版已纠正。候选 exact-v1 均可取得，未发现 withdrawn。

本窗的长期主线是：Agent 的安全、恢复与审计从“相信生成文本”转向 action boundary、authorized context、durable receipt 与 versioned workspace；Training/Inference 的优化从单个算子推进到 harness ownership、状态表示与 runtime contract。8 项长期机制已经写入 Books，10 项已有实质覆盖。

补窗新审 **47 个材料家族**：43 篇精确 v1 论文、3 个同日厂商发布／政策家族（OpenAI、Kimi、Qwen）和 1 个 oMLX 原始报告；不是原始命中数。同一事件在 08-18 原稿已有审阅的 24 项只去重。补窗的主要增量是：用逐例翻转和预置界核压缩等效；用实际外部状态与多次运行核 Agent 结果；把缓存命中、状态重取和真实执行成本分别验收。Ch68 已接入一段关于“空查询的可证范围”的长期知识及原件，独立写后复核已通过；其他项已有覆盖或只保留受限报告证据。外部目录与日期缺口见 §5，不用它们支撑完整性；日报本次补查已通过独立终审。

## 2. 来源覆盖

下表只反映 08-18 自然日补查；[旧滚动窗表](../_sources/daily-20260819/baseline-before-supplement-20261121.md#2-来源覆盖)仍可查。日期字段、补检页、排除依据见[补查底稿](../_sources/daily-20260819/SUPPLEMENT_20261121.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 共 1,421 项，按字段换算 5 条落窗；1 项防护政策，Teens 与精确 Spec 对读，排平台合作及客户案例 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) Publications 日期列表在 08-13／26 附近检索，专指 08-18 的领域科学线索不属于本项目阶段 | 已检查 | 无 |
| SRC-GOOGLE-AI | [Research RSS](https://research.google/blog/rss/) 100 条覆盖 08-17／21；[DeepMind RSS](https://deepmind.google/blog/rss.xml) 100 条及[研究列表](https://deepmind.google/research/)，再查 [Google Publications](https://research.google/pubs/) 的 LLM 系统主题 | 受阻 | 可见官方 RSS 无落窗主线发布，但出版目录不是逐日且未取得当日历史论文目录 |
| SRC-META-AI | [FAIR 研究](https://ai.meta.com/research/)、[出版列表](https://ai.meta.com/results/?content_types%5B0%5D=publication) 主线主题及 [Newsroom 八月页](https://about.fb.com/news/2026/08/) 的目标日；技能教育发布及旧文更新时间不算新机制 | 受阻 | 出版列表与以前年份结果交错，未恢复 08-18 逐日目录 |
| SRC-QWEN | [官方 Blog](https://qwenlm.github.io/blog/) 与 npm 时间；核相邻 08-17 nightly／稳定版至 08-18 nightly，两条官方差异都包含指定 commit；只审 live-state 契约 | 已检查 | 无 |
| SRC-DEEPSEEK | [Research & News](https://deepseek.com/en/news/) 与[官方 API Updates](https://api-docs.deepseek.com/updates/) 查模型/架构/系统，08-13 GA 与 08-21 视觉切窗；定价实际北京时间 08-17 已生效 | 已检查 | 无 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 与官方 [CLI 日期记录](https://moonshotai.github.io/kimi-code/en/release-notes/changelog.html#_0-37-0-2026-08-18)、npm tag；核该日 0.37.0/0.37.1，0.37.2 越窗 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | [官方动态 Research](https://hunyuan.tencent.com/research) 的“全部”历史条目；遵照明确停止，不尝试替代入口绕过 | 受阻 | 8 月 18 日完整条目与日期未取得，不计零 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 目录 08-14／26 与 [API 更新 08-18](https://docs.z.ai/release-notes/new-released#2026-08-18) 原文；同 GLM-5.3 已 08-14 公开，未另披实质新接口 | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | [Research Blog](https://seed.bytedance.com/en/research) 与[论文目录](https://seed.bytedance.com/en/public_papers) 首屏 1–20/278 夹住 08-18；CoE 精确 v1 提交境外时区换算已在次日，触发 OpenReview 定点查旧稿 | 已检查 | CoE 首次公开与目录收录需拆分，见 SRC-OPENREVIEW |
| SRC-BAIDU-ERNIE | [官方技术博客/Research](https://ernie.baidu.com/research/) 可恢复稿件日期，08 月无条；[ERNIE 正式 release](https://github.com/PaddlePaddle/ERNIE/releases) 可见 4.5 开源条；不把滚动 `updated` 当发布 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [MiMo Paper / Blog](https://mimo.xiaomi.com/) 可见研究项；[MiMo-Code 官方制品 feed](https://github.com/XiaomiMiMo/MiMo-Code/releases.atom) 中 08-13 与 08-19 制品夹窗，无目标日制品 | 已检查 | 无 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[News](https://www.minimax.io/news) 核 08-13 Music／08-26 公司业绩，Agent 技术博客与 repo release feed 查同日制品线索 | 已检查 | 无 |
| SRC-ARXIV | [7 组主题查询至末页](../_sources/daily-20260819/DISCOVERY_20261121.md#arxiv-的实际发现范围)、[19 页分类定点补检及联合日期字段](../_sources/daily-20260819/SUPPLEMENT_20261121.md#arxiv入口停点和日期)；43 篇新候选入审，08-18 原稿 24 项只查重 | 受阻 | 个别迟登记而 v1 早提交的原件无可验证直接公告日，已隔离，不借 DOI 月份推定 |
| SRC-OPENREVIEW | 只查 Seed CoE 的[同题根记录](https://openreview.net/forum?id=X2WCbYA1ah)及对应 PDF／Notes 日期，公开页与官方 API 触发验证 | 受阻 | 需要该同题正文首次公开版本与公开时间，不将创建/上传或机构目录挂载当首发 |
| 表外：[oMLX](https://github.com/jundot/omlx/issues/2775) | 定点查 #2775 原报及当日维护者回复，未展开 repo | 已检查 | 私有测试 prompt 不可复现；只采用有范围的用户/维护者报告 |

其余注册表按需来源没有触发；没有扫描周级来源。

## 3. 候选与判断

旧条目的时间表示原稿所用的官方 `new` 公告时段，不是作者提交时间；增量条目只记补充自然日的已核日期，日期证据见[补查底稿](../_sources/daily-20260819/SUPPLEMENT_20261121.md)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Runtime Governance for Agentic AI](https://arxiv.org/html/2608.16891v1) | 2026-08-19T08:00:00+08:00 ～ 2026-08-19T09:00:00+08:00 | model output 只是 proposal，trusted runtime 才拥有执行权；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Dynamic MoE Serving](https://arxiv.org/html/2608.16947v1) | 2026-08-19T08:00:00+08:00 ～ 2026-08-19T09:00:00+08:00 | 在未知未来 workload 下联合支付服务瓶颈与 replica movement；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：INFER-SCHEDULING，[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [The Price of Thinking](https://arxiv.org/html/2608.16956v1) | 2026-08-19T08:00:00+08:00 ～ 2026-08-19T09:00:00+08:00 | reasoning effort 是与模型、输出 rail、价格表共同冻结的 API contract；2 + 2 + 3 = 7 | 深入完成 | 整合：INFER-REQUEST-LIFECYCLE，[Ch42](../../../../books/part-05-inference-system/42-what-happens-during-inference.md) |
| [SkillEffect](https://arxiv.org/html/2608.17007v1) | 2026-08-19T08:00:00+08:00 ～ 2026-08-19T09:00:00+08:00 | tool program 先 lower 到 bounded IR，经容量与后置条件检查再发布；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：AGENT-TOOL-CALLING，[Ch78](../../../../books/part-07-agent/78-tool-calling.md) |
| [Cross-Model Memory Transfer](https://arxiv.org/html/2608.17050v1) | 2026-08-19T08:00:00+08:00 ～ 2026-08-19T09:00:00+08:00 | frozen external memory 的可迁移性取决于 target-side reader adaptation；2 + 2 + 3 = 7 | 深入完成 | 整合：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md) |
| [Authorization Before Context](https://arxiv.org/html/2608.17148v1) | 2026-08-19T08:00:00+08:00 ～ 2026-08-19T09:00:00+08:00 | audience authorization 必须先于 memory-to-context assembly；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [The Acknowledgment Point Is the System](https://arxiv.org/html/2608.17176v1) | 2026-08-19T08:00:00+08:00 ～ 2026-08-19T09:00:00+08:00 | signed receipt 必须声明 durable sync boundary 是否完成；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-LOGGING，[Ch68](../../../../books/part-06-ai-infrastructure/68-logging.md) |
| [PlanPO](https://arxiv.org/html/2608.17289v1) | 2026-08-19T08:00:00+08:00 ～ 2026-08-19T09:00:00+08:00 | 成功轨迹仍按 planning efficiency 产生 coarse-to-fine advantage；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：TRAIN-GRPO，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [TileMix](https://arxiv.org/html/2608.17336v1) | 2026-08-19T08:00:00+08:00 ～ 2026-08-19T09:00:00+08:00 | fused attention 内以 score-tile group 路由 FP16/INT8；3 + 2 + 2 = 7 | 深入完成 | 整合：INFER-TENSORRT-LLM，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [LEGO-RL](https://arxiv.org/html/2608.17393v1) | 2026-08-19T08:00:00+08:00 ～ 2026-08-19T09:00:00+08:00 | 以 in-process proxy 保留原 harness 控制流并捕获训练轨迹；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：TRAIN-GRPO，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [FESC](https://arxiv.org/html/2608.17442v1) | 2026-08-19T08:00:00+08:00 ～ 2026-08-19T09:00:00+08:00 | encrypted scan-contract 将私有长上下文从二次 attention 改为可组合 recurrent state；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [KeyPooling](https://arxiv.org/html/2608.17485v1) | 2026-08-19T08:00:00+08:00 ～ 2026-08-19T09:00:00+08:00 | relay 客户隔离失效可由 upstream credential/cache identity 实测定位；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-MULTI-TENANT，[Ch71](../../../../books/part-06-ai-infrastructure/71-multi-tenant.md) |
| [Agent Lightning v1.0](https://arxiv.org/html/2608.17528v1) | 2026-08-19T08:00:00+08:00 ～ 2026-08-19T09:00:00+08:00 | deploy-time harness 拥有交互环，trainer 只观察 endpoint pairs；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：TRAIN-GRPO，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [MoNe](https://arxiv.org/html/2608.17616v1) | 2026-08-19T08:00:00+08:00 ～ 2026-08-19T09:00:00+08:00 | frozen Transformer 外挂 layer-local fast-weight memory；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：MODEL-LONG-CONTEXT，[Ch22](../../../../books/part-02-model/22-long-context.md) |
| [rl-triton](https://arxiv.org/html/2608.17641v1) | 2026-08-19T08:00:00+08:00 ～ 2026-08-19T09:00:00+08:00 | 七种 credit estimator 归一为 associative scan 并融合 kernel；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：TRAIN-GRPO，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [D²ACCI](https://arxiv.org/html/2608.17756v1) | 2026-08-19T08:00:00+08:00 ～ 2026-08-19T09:00:00+08:00 | memory failure 先 stage-local diagnosis，再进入外层 release gate；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：AGENT-MEMORY / PLATFORM-EVALUATION-SYSTEM，[Ch77](../../../../books/part-07-agent/77-memory.md)、[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [StagedWorkspace](https://arxiv.org/html/2608.18050v1) | 2026-08-19T08:00:00+08:00 ～ 2026-08-19T09:00:00+08:00 | parsed view、native file、diff 与 submission 必须绑定同一 workspace version；3 + 3 + 3 = 9 | 深入完成 | 整合：AGENT-WORKFLOW，[Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [Hydra-0](https://arxiv.org/html/2608.18077v1) | 2026-08-19T08:00:00+08:00 ～ 2026-08-19T09:00:00+08:00 | action flow 作为跨 embodiment 的视觉 action/state interface；2 + 3 + 2 = 7 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [CoRe](https://arxiv.org/html/2608.14822v1) | 2026-08-18 | 冻结 VLA 先合成可行续行再决定最小物理回位；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限恢复实证 |
| [JarvisBench](https://arxiv.org/html/2608.14870v1) | 2026-08-18 | 区分用户主动查询与 agent 请求判断，重放可见状态固定介入起点；2 + 2 + 2 = 6 | 标准完成 | 仅报告：当前的人机协调基准 |
| [Skill Blocks](https://arxiv.org/html/2608.14943v1) | 2026-08-18 | 内容等可用时比较 schema、按需加载与 cache-correct 成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：成本规则需按目标端点校准 |
| [ICSD](https://arxiv.org/html/2608.14945v1) | 2026-08-18 | 区分 teacher trust 和 token 对政策代理目标的方向，turn 内保持辅损失质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖 rollout 与 teacher 的局部方法 |
| [DA-RAC](https://arxiv.org/html/2608.14950v1) | 2026-08-18 | judge reference 用邻近已标注锚点而非固定样例，露出 near-neighbor 校准差异；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小样本的校准探针 |
| [Certifying Compressed Language Models](https://arxiv.org/html/2608.15046v1) | 2026-08-18 | 纠正净准确率接近即等效的判断，等效界和样本数要绑定配对翻转；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)；样本表仅作报告证据 |
| [Anatomy of a Quantized Agent](https://arxiv.org/html/2608.15117v1) | 2026-08-18 | 在权重占主导的受控 VRAM 预测里，高复杂度回归未胜常数对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单卡及权重量化族反例 |
| [AgentSysBench](https://arxiv.org/html/2608.15127v1) | 2026-08-18 | 跨组件 trace 分离非模型瓶颈、暂停状态和活跃工作集；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [The Distributional View of Knowledge Distillation](https://arxiv.org/html/2608.15215v1) | 2026-08-18 | 同 logits 的几何多温池坍缩为单温，区分真正的分布聚合与温度重参数化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限蒸馏机制与小模型证据 |
| [AgentRelBench](https://arxiv.org/html/2608.15286v1) | 2026-08-18 | 重复运行后的外部状态差分暴露单次无损与表面拒绝的漏判；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [When Do Concepts Become Functionally Sufficient?](https://arxiv.org/html/2608.15323v1) | 2026-08-18 | 固定概念基后以网络真实余层测试功能充分性，区别重建与线性读出；2 + 1 + 2 = 5 | 标准完成 | 仅报告：分解与操作点限定 |
| [Position-Confounded Optimization](https://arxiv.org/html/2608.15445v1) | 2026-08-18 | 正确却混杂的训练奖励可令推导正确与选项执行分离；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控 reward 误读反例 |
| [Curse of Ambiguity](https://arxiv.org/html/2608.15448v1) | 2026-08-18 | 在明确 support 与输出层假设下连接歧义、可表示性与估计难度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：理论假设及实测适用面不等同 |
| [SchurQuant](https://arxiv.org/html/2608.15567v1) | 2026-08-18 | PTQ 的组决策显式吸收连续剩余量的最佳补偿，再联合优化离散编码与网格；2 + 2 + 2 = 6 | 标准完成 | 仅报告：低比特校准的局部替代 |
| [Routing Divergence Is Not Evidence of Behavioral Influence](https://arxiv.org/html/2608.15787v1) | 2026-08-18 | 固定 expert 内容拆出 gate 变化，并以残差暴露和匹配噪声作反证；2 + 2 + 2 = 6 | 标准完成 | 仅报告：冻结单步，不外推到训练轨迹 |
| [Governance at the Boundary](https://arxiv.org/html/2608.16055v1) | 2026-08-18 | 测量不同拓扑下已发现的 policy fact 到决策点是否衰减；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限治理对照，不是现实合规证明 |
| [Agent-Native Telemetry](https://arxiv.org/html/2608.16178v1) | 2026-08-18 | 在声明的观测映射内显式验证事件查询覆盖，把空结果与覆盖未知分开；2 + 2 + 2 = 6 | 深入完成 | 整合：PLATFORM-LOGGING，[Ch68](../../../../books/part-06-ai-infrastructure/68-logging.md#可靠传输与背压) |
| [LACE](https://arxiv.org/html/2608.16210v1) | 2026-08-18 | 局部中心化把廉价 judge 读数限作控制变量，目标仍由 gold 抽样确定；2 + 2 + 2 = 6 | 标准完成 | 仅报告：采样与估计先决条件明确的方法 |
| [Step-Level On-Policy Distillation](https://arxiv.org/html/2608.16333v1) | 2026-08-18 | 保留 student 实际走过的状态，从 teacher 补完整下一步并按步平衡；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 teacher/step 定义下的替代 |
| [MELD](https://arxiv.org/html/2608.16357v1) | 2026-08-18 | append-only patch 只让声明状态收敛，不把逻辑冲突静默合并为事实；2 + 2 + 2 = 6 | 标准完成 | 仅报告：良性故障假设下的原型 |
| [What Does Context Compression Cost an Agent?](https://arxiv.org/html/2608.16370v1) | 2026-08-18 | 同预算、恢复干预和环境反侧把状态重取成本从完成率中拆出；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体状态重取证据，非压缩通则 |
| [SQuad](https://arxiv.org/html/2608.16585v1) | 2026-08-18 | 局部后全局 attention 与少步 sampler 分开测试，避免混算两级速度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单视频 DiT 的受控取舍 |
| [Le Critique](https://arxiv.org/html/2608.16739v1) | 2026-08-18 | privileged baseline 只改变方差，另以 TETHER 在 critic 与同组 baseline 之间调节；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限 critic 与小组大小的比较 |
| [When Agents Coordinate](https://arxiv.org/html/2608.16801v1) | 2026-08-18 | 用时序通信图隔离工作耦合、共享文件与名义协调者的影响；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定任务与 runtime 的对照 |
| [OpenAI 训练防护变更](https://openai.com/index/pacing-model-development-cyber-capabilities/) | 2026-08-18 | 将逐工作负载恢复与训练阶段验收变为实质闸门，分开授权和模型行为；2 + 2 + 2 = 6 | 深入完成 | 仅报告：公开防护政策，非有效性或能力证明 |
| [Kimi Code CLI 0.37.0／0.37.1](https://moonshotai.github.io/kimi-code/en/release-notes/changelog.html#_0-37-0-2026-08-18) | 2026-08-18 | 本地 MCP 运行归属收紧；Gemini 后续轮需保 provider 协议字段；2 + 2 + 1 = 5 | 深入完成 | 仅报告：版本兼容边界，非跨主机保证 |
| [oMLX #2775](https://github.com/jundot/omlx/issues/2775) | 2026-08-18 | 缓存命中与开关各可改变使用确定性解码的输出，须分开验收；2 + 2 + 2 = 6 | 深入完成 | 仅报告：受限用户/维护者证据，非本日修复声明 |
| [What to Forget in Unlearning?](https://arxiv.org/html/2608.14855v1) | 2026-08-18 | 同一 unlearner 下将检索 curator 不足与目标可被局部抑制分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：未认证现实删除与隐私 |
| [Training Leaves Traces](https://arxiv.org/html/2608.14929v1) | 2026-08-18 | 共享残差形状不能定谱系，先消去共同分量再和独立训练对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：白盒同构 checkpoint 的受限核验 |
| [Harness the Memory](https://arxiv.org/html/2608.15008v1) | 2026-08-18 | 固定 harness 分离 substrate、检索宽度与上下文长度对任务的作用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：基准与任务匹配的证据 |
| [Do Visual Grounding Decoders Need FFNs?](https://arxiv.org/html/2608.15061v1) | 2026-08-18 | 冻结特征、固定深度与参数对照分离 decoder FFN 的局部作用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不外推视觉 backbone 与其他融合路径 |
| [Dynamic Multi-Byte Prediction](https://arxiv.org/html/2608.15454v1) | 2026-08-18 | 分层 byte LM 把变长草案与接受契约分开，可选近似或保留 next-byte 输出；2 + 2 + 2 = 6 | 标准完成 | 仅报告：一尺度与受测 decoding 配置 |
| [EcoVLA](https://arxiv.org/html/2608.15502v1) | 2026-08-18 | 将 action chunk 时限变成端云阶段放置约束，按通信与队列变化调度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：设备对与在线请求的受控试验 |
| [HyMem](https://arxiv.org/html/2608.15703v1) | 2026-08-18 | 将执行原始 trace 隔离于规划，并用可重写结构状态而非平铺历史交接；2 + 2 + 2 = 6 | 标准完成 | 仅报告：冻结模型上的有限 ablation |
| [TaoLive Harness-Aware Training](https://arxiv.org/html/2608.15763v1) | 2026-08-18 | 在 harness edit 维度扩增轨迹与环境，将新规则服从和旧任务增益分别验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单运行现场系统和编辑族 |
| [RUPA](https://arxiv.org/html/2608.16002v1) | 2026-08-18 | 用交互路径依赖传播不确定性，不把相邻步骤当唯一风险来源；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测评价传感器，非阻断规则 |
| [HyperSkill](https://arxiv.org/html/2608.16114v1) | 2026-08-18 | 检索到的组合经验按观测效用剪并，展示宽检索与噪声取舍；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限在线记忆策略 |
| [TRCA](https://arxiv.org/html/2608.16156v1) | 2026-08-18 | 用转移局部 rubric 加首次满足的势差，避免重复步骤淹没有效信用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：环境规则和训练预算有限 |
| [Executable Code Knowledge](https://arxiv.org/html/2608.16295v1) | 2026-08-18 | 在原生代码单元上绑定 executable evidence 和 freshness，不把摘要命中当可验证；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同源标签限制下的代码原型 |
| [Cross-Model Activation Transfer](https://arxiv.org/html/2608.16347v1) | 2026-08-18 | 把可检索的投影对应与在目标模型造成受控因果改变分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：四组模型的 benign 小样本证据 |
| [DriveCache](https://arxiv.org/html/2608.16354v1) | 2026-08-18 | 动作条件先约束视频 denoise 缓存计划，运行时 drift 准入决定是否重算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：目标轨迹和制造场景有限，不认证实车 |
| [AstronOS](https://arxiv.org/html/2608.16381v1) | 2026-08-18 | 步骤校验通过不授提交，必须重新验证 work item 版本和逐步结果身份；2 + 2 + 2 = 6 | 标准完成 | 仅报告：状态协议原型，不承诺外部副作用原子 |
| [Palmyra x6 technical report](https://arxiv.org/html/2608.16620v1) | 2026-08-18 | 既有模型新增可审的锚定 SFT 数据与选择矩阵，不重算产品首次发布；2 + 2 + 1 = 5 | 标准完成 | 仅报告：非全因子产品配方 |
| [On the Dual Nature of Generalization in OPD](https://arxiv.org/html/2608.16647v1) | 2026-08-18 | 区分同领域 shift 与跨任务泛化，teacher 兼容与采样权重可改变两个方向；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限 reasoning 模型族 |
| [MAE I Trust Myself?](https://arxiv.org/html/2608.16697v1) | 2026-08-18 | 从动作生成已有 attention 取局部可靠性排序，用真实 rollout 成败而非难度标签判分；2 + 1 + 2 = 5 | 标准完成 | 仅报告：模拟器可见评分，不作安全控制 |
| [CaliBench](https://arxiv.org/html/2608.16829v1) | 2026-08-18 | 将可评分视频和条件分布校准分账，同一物理随机任务给出解析参照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控随机场景，不代表开放物理世界 |
| [Qwen Code 0.21.11-nightly.20260818](https://github.com/QwenLM/qwen-code/releases/tag/v0.21.11-nightly.20260818.259951c53e) | 2026-08-18 | live snapshot 与持久会话目录需分别发现能力、译码与刷新；2 + 2 + 1 = 5 | 深入完成 | 仅报告：预发布接口与版本兼容事实 |

## 4. 证据与知识整合

### [Runtime Governance for Agentic AI](https://arxiv.org/html/2608.16891v1)

Aegis 在 tool 前由 trusted runtime 解析 server-side provenance、读取 active policy、uncertain 时 fail closed，并可进入 quorum settlement。原型不证明所有工具真实执行同一策略；Ch72 已将 model proposal 与 executor authority 分离，已有覆盖。

### [Dynamic MoE Serving](https://arxiv.org/html/2608.16947v1)

理论模型在不知道未来 workload 时同时支付 bottleneck service cost 与 replica movement，证明 deterministic constant-competitive allocation 存在。抽象成本函数不等于真实 GPU kernel/网络性能。Ch56 已覆盖 placement churn 与 service tail 的联合目标。

### [The Price of Thinking](https://arxiv.org/html/2608.16956v1)

注册配对实验显示显式 high effort 与 omitted effort 在成本和准确率上都不是模型名可替代的属性，且区间很宽。**已整合：** Ch42 将 requested/served model、reasoning effort、output rail、service product、prompt 与 dated price schedule 一并纳入 request artifact；不把单一 AIME 结果外推。

### [SkillEffect](https://arxiv.org/html/2608.17007v1)

checker 从 immutable input 重建 bounded IR、容量 lease 和 postcondition，runtime 仅 staged publish；未知 relation 与不可逆远程 effect 不在保证内。Ch78 已完整承载 checked lowering。

### [Cross-Model Memory Transfer](https://arxiv.org/html/2608.17050v1)

论文冻结 hashed memory，只适配目标 backbone 的 reader，区分 knowledge artifact 与消费接口。**已整合：** Ch77 将 external memory identity 与 reader compatibility 分开；迁移后必须重新校准读取，不把表可复制误当成语义可迁移。

### [Authorization Before Context](https://arxiv.org/html/2608.17148v1)

memory item 记录写入时 audience，context assembly 读取当前 viewer set；通道含糊时回退 public，且 admission 对 audience anti-monotone。**已整合：** Ch72 在 retrieval 后、prompt 前增加 authorization boundary；相关性不能覆盖受众权限。

### [The Acknowledgment Point Is the System](https://arxiv.org/html/2608.17176v1)

决策绑定 policy source，在 caller-selected sync boundary 持久化后返回签名 receipt；重启校验 framing、manifest、sequence 与 replay identity。**已整合：** Ch68 区分 decision made、durably recorded、receipt acknowledged 三个时刻；低延迟异步写不能声称 crash-durable。

### [PlanPO](https://arxiv.org/html/2608.17289v1)

PlanPO 对成功 trajectory 继续按 interaction efficiency 排序，缓解只有 outcome reward 时的 advantage collapse；收益限于受测 multi-turn tasks。Ch33 已把 outcome、process、cost 与 group support 分开，已有覆盖。

### [TileMix](https://arxiv.org/html/2608.17336v1)

同一 fused attention 内，compact bitmask 决定 score-tile group 使用 FP16 还是 INT8，并共享后续 online softmax state。**已整合：** Ch49 将 precision routing 视为 execution-plan 状态；必须绑定 tile policy、scale、shape、hardware 与误差验证。

### [LEGO-RL](https://arxiv.org/html/2608.17393v1)

in-process proxy 捕获 raw generation，保持 harness 原控制流，并将 crash/reward hacking/train-inference mismatch 显式化。Ch33 已有 opaque harness boundary、trajectory reconstruction 与 verifier ownership，已有覆盖。

### [FESC](https://arxiv.org/html/2608.17442v1)

FESC 以 factorized scan-contract 跨 FHE/MPC 边界组合 selective SSM transition，避免 encrypted attention 的二次 pairwise work；结论受 threat model 和算子集合限制。Ch72 已承载 private inference 的 state/cryptographic contract。

### [KeyPooling](https://arxiv.org/html/2608.17485v1)

方法逐一改变 credential、pool、adapter 与 nested hop，追踪最终 cache lookup/write identity；五种 gateway 的结果不代表所有 relay。**已整合：** Ch71 把 tenant identity 传播到 upstream principal/cache namespace，并要求 relay 验证而非只认证入口。

### [Agent Lightning v1.0](https://arxiv.org/html/2608.17528v1)

harness 拥有 interaction loop，trainer 经 endpoint proxy 观察 request-response pairs；因此 credit assignment 和 replay 都不能假设 trainer 掌控环境。Ch33 已完整写出这条 ownership 边界。

### [MoNe](https://arxiv.org/html/2608.17616v1)

固定分段更新 layer-local fast weights，query 只由 memory 生成 K/V；128K 的结果受模型与任务限制。Ch22 已覆盖 external fast-weight memory、冻结 backbone 与 approximation boundary。

### [rl-triton](https://arxiv.org/html/2608.17641v1)

GAE、V-trace 等七种 estimator 表达为同一一阶 recurrence 的 associative scan，并明确 terminated/truncated mask。它是实现收敛而非新训练目标；Ch33 的 credit semantics 已完整，kernel 留作受限实现证据。

### [D²ACCI](https://arxiv.org/html/2608.17756v1)

outer gate 以 paired evidence 决定 promote/reject，inner loop 保留 ingestion/retrieval/filter/generation stage trace。Ch77/Ch66 已分别拥有 memory state 与 evaluation release gate，已有覆盖。

### [StagedWorkspace](https://arxiv.org/html/2608.18050v1)

paper 把 parsed view、native file、review diff、submitted artifact 的版本错位定义为 workspace-state contract。**已整合：** Ch81 增加 version-pinned view/read/edit/review/submit；发布必须验证 base version，冲突时 rebase/review 而非静默覆盖。

### [Hydra-0](https://arxiv.org/html/2608.18077v1)

action flow 用 pixel motion 表达 action consequences，支持跨 embodiment/world-model backbone；RoboLab correlation 不证明真实世界 causal sufficiency。**已整合：** Ch25 将 action representation 视为 transition interface，视觉共享换来精确控制语义和 calibration 损失。

以下证据只对应补充自然日。论文均取链接所示 exact v1；作者实验未复现，未公开运行条件不补猜。

### [CoRe](https://arxiv.org/html/2608.14822v1)

方法和消融沿同一冻结策略比较：检测 action-expert suffix 异常后，选已达进度内的 anchor，以生成观测闭环续行，再用物理执行器恢复必要对象。LangSwitch 和 perturbation 分开评价，并检验合成 rollout 与从同起点重放的差距；不把需要复位的真实状态交给想象直接代写。收益受合成保真、检测和实际可达性制约，不能把作者有限实机实验写成安全保证。仅保留恢复设计的受限对照。

### [JarvisBench](https://arxiv.org/html/2608.14870v1)

§2–5 分别用 worker 工作质量和有限预注册 attention budget 核是否适时征询、是否遵循用户决策；反向在历史 trace 的不同截点冻结可见前缀，核实时提问的回答，避免看见未来。对照一组固定 Jarvis 变 worker、一组固定 Opus 4.8 变 Jarvis；主要测预设工作项和用户交互，音频界面并不证明人类注意力或人工接管普遍改善。只保这个评价接口和两向区分。

### [Skill Blocks](https://arxiv.org/html/2608.14943v1)

§3.1–3.2 让各臂可加载同一技能内容，依赖去重；节省必须抵过 schema、额外调用和读取代价。§5 表格中 SearchQA 的纯按需 Skill Block 比全量高 48.4% raw input，而 hybrid 低 27.4%；SynthProc 的 Reference 在 raw 与 cache 加权有效 token 下反向，证明不能用 raw 代替端点口径。主要端点只披露其配置，部分真实 served model 不可确认；McNemar 不显著不等于质量等效，实际费用和延迟仍须重新计量。

### [ICSD](https://arxiv.org/html/2608.14945v1)

§3–4、表1与 ablation 用 frozen rollout 的 ratio/advantage 和 teacher 方向形成一阶局部信号，权重 detach 且按 action turn 保持总质量；不是完整参数空间 influence，也不额外执行模型。配对中模型、任务、RL 算法、privileged teacher 和原 trust allocation 固定，Qwen2.5-7B GiGPO 的 ALFWorld 成功率 94.5→96.1，WebShop 评分 88.4→93.1。部分 baseline 沿用旧论文结果，不能把全部差异当同批种子复验或将局部 surrogate 兼容性等同长期收敛。

### [DA-RAC](https://arxiv.org/html/2608.14950v1)

§3–5 在 LLMEval2 先切已标注 precedent 与 test，再按语义和结构检索权重化；固定 reference/no-reference 是同任务控制，Table 1 的重复运行分析只用了 50 个评价例。以 Brier 和过度放行风险对照，但结构标签来源、anchor 密度与校准误差决定适用性。相似参考不是 gold 或授权，不采用跨域可信保证。

### [Certifying Compressed Language Models](https://arxiv.org/html/2608.15046v1)

§3.1–3.6、§4.2–4.3、§5.4–5.6：差异检验不拒绝零不能认证等效。配对 TOST 要预注册界，把同题 `错→对`、`对→错` 分开；假定配对单位独立等条件下，样本规划取决于 discordance 而非只看准确率或题难度。作者汇总 1,707 个已有 model×task cell；145 个净准确率完全相等，其中 128 个有正确性翻转。16 项合格声明无一提供对应任务的逐例结果，审计评价可检证性，不判定这些声明均为假；表格有薄证据族与插补敏感性。Ch66 的预注册等效判据和逐例 harmed/helped 账已覆盖长期规则，样本数及经验比例不移入书稿当常数。

### [Anatomy of a Quantized Agent](https://arxiv.org/html/2608.15117v1)

§III–V 把峰值拆成已加载权重、KV 和激活，比较 held-out 的常数均值、GPU 实测校准的闭式和 prompt-feature learned 预测。1,920 条 AgentK 轨迹、同一 H100、四个 backbone 的 Q4_K_M 设置下，高复杂度方法未显著胜常数；闭式所用真实 trajectory 参数属于 oracle-aided，不能算在线事前预报已就绪。不能把低方差推广到长上下文、并发或权重不主导的部署。

### [AgentSysBench](https://arxiv.org/html/2608.15127v1)

§3.3/3.5、§4.1/4.3 区分各操作耗时、cached performance state、persistent correctness state 和短期 sandbox working set；十个作者工作负载的五个以非 LLM 组件为主要耗时。默认对照顺序执行，含 SGLang 自部署与服务 API，且 §8.3 的沙箱 offload 是受控 Mini-SWE 规划间隔，不是生产暂停复现实验。Ch66 以 model/runtime/tool/environment 及 typed trace 承载该范围，并已有同源语义记录；本次未在 08-16 原日报找到有效 exact-v1 条目，不以该条章尾旧日期搬移。

### [The Distributional View of Knowledge Distillation](https://arxiv.org/html/2608.15215v1)

§4–5 在同 teacher logits 下做 log-linear pool，重复相加逆温度并归一化，恰等价单温；arithmetic 和带 embedding 地面代价的传输目标没有这一坍缩。§7–8 以两组 Pythia、五 seeds 比较：teacher ceiling 小时，最佳 KD 也未超 SFT，大 gap 联动目标排名变化。Top-support 近似、ground cost 及小模型条件不能证明最佳蒸馏目标通用。

### [AgentRelBench](https://arxiv.org/html/2608.15286v1)

§3–5 在固定容器、fresh database 上以提交后权威状态差分及预设损害判据记结果，和模型对话自述分开。2,128 次含开发、注册 held-out 和探索组；开发组单跑漏判估计 0.80 只针对观测到损害的 13 对，held-out 的 5 对低于预定 power floor，不能拿来确认精确概率。Ch66 已要求真实服务状态、分层重复与不能用单次运行代验收。本条仅采用防御性评价，不记录有害动作路径。

### [When Do Concepts Become Functionally Sufficient?](https://arxiv.org/html/2608.15323v1)

§3–6 固定分解候选，将表示拟合、mask 校准与 held-out 注入分开，再分别评分重建、固定读头可用性和真实余层预测。固定 penalty 上多个 Pythia/OLMo 等 checkpoint 的 downstream mask 可更小；这不是常数质量预算下所有模型的统一最小充分集。可解码不代替真实余层干预，mask、稀疏度和中间表示仍受分解选择约束。

### [Position-Confounded Optimization](https://arxiv.org/html/2608.15445v1)

§3–4 固定选择题语义与 GRPO 回报，改变训练中正确选项位置，用未见且不偏的位置、答案分布和理由中的数字读出区别训练表面成功。规模较小的变体在未偏数据上跌近 chance，大模型也会出现正确推导与错选项；恢复实验与域外倾向不能混成能力恢复，LLM judge 只是补充读出，不证明模型内部意图。

### [Curse of Ambiguity](https://arxiv.org/html/2608.15448v1)

§2–4 区分 support 大小、给定输出嵌入可表示性及采样估计；关键论证按 ideal backbone、线性头和预设输出分布简化，合成对照控制 ground truth。真实数据中的签名只提供外部一致性：歧义不只是平均 entropy，也不推出所有低置信输出都要等比例扩模型或加训练步数。

### [SchurQuant](https://arxiv.org/html/2608.15567v1)

§3 先在局部二次重建目标下解析消去连续后缀的最优修正，令组级损失考虑剩余权重可吸收的误差，再交替 refit scale/zero-point、搜索整数码。固定 GPTQ 目标的 2-bit 试验隔离求解器变化；完整 SchurQuant 同时改变 teacher/prefix reconstruction 目标，高 bit 更低重建误差未必更高下游准确率。仅采用“求解器与目标误差分别归因”，不当作部署 kernel 性能。

### [Routing Divergence Is Not Evidence of Behavioral Influence](https://arxiv.org/html/2608.15787v1)

§2–3 按固定内容的 gate 变化与其余 content 路径作精确差分；七个 checkpoint 的层间量比较残差暴露，匹配幅度的对照检验真实输出方向，而不是从 expert ID 翻转推因果。单步固定权重和选择的层、题目人群只支持此条件，不预测训练后轨迹、跨任务干预或医疗用途。

### [Governance at the Boundary](https://arxiv.org/html/2608.16055v1)

§3.4/4/5 固定任务与 policy packs，对比单环、固定 pipeline、orchestrator/subagent；只在 upstream 已发现的事实中查 downstream 决策点是否可见。32B 的二跳衰减在两个分解臂更大，另一闭源模型近 3–6%；漏掉风险或免责信息分别诱发漏报或误报。原论文绝对合规成功率很差，角色脚手架与架构组成了处理条件；只支持将事实传递和政策行为分别验收，不认现实监管合规或通用架构因果。

### [Agent-Native Telemetry](https://arxiv.org/html/2608.16178v1)

§2.3–2.5、§3.1、§4.2/4.5 有明确 trust/observation boundary：signed batches、无洞序列、schema 与独立链头齐备时，精确 predicate 的空集只证明受声明观测映射下已接受记录无匹配；不能认证传感器看不到、collector 未收或误差窗口内的物理事件。针对旧正文单记录 durability/去重不能回答范围完整性，已在 Ch68『可靠传输与背压』增补核范围、代价与 `Unknown`，不采用作者模型化成本或防护性能。

### [LACE](https://arxiv.org/html/2608.16210v1)

§3–5 在目标 profile 内中心化廉价信号，用 full-pool 均值配合有标签随机子样本的残差；已知总体廉价特征不等已观测 gold，局部系数需拟合并控制复用。比较在同一随机 gold split、同 target grid 的重复抽样下进行，预测型对照在有标签项用 out-of-fold；理论区分群组精确式与连续 profile 平滑。收益由局部 (R^2) 和有效样本支持控制，不能把缺 gold、偏采样或 shift 下的 judge 当真值。

### [Step-Level On-Policy Distillation](https://arxiv.org/html/2608.16333v1)

§4–5 固定 student rollout 已访问前缀，teacher 每次独立写下一完整自然步而不改变后续输入；先步内 token 平均、再步间平均。一步整序列退化 SFT，一 token 且按 teacher 样本的极限才近 forward-KL OPD。ALFWorld 对 Vanilla OPD 的提升伴随分组难度差异，前缀可见性、teacher 查询开销与 step 划法要另计，不能因统一损失形式即认为任意收集预算可比。

### [MELD](https://arxiv.org/html/2608.16357v1)

§4–5 先核 claim scope/freshness，再按身份、相似度与蕴含决定有类型的 patch；冲突保留为证据。§7 的受控 partition-heal 和 last-writer-wins 对照只说明 benign-fault 条件下状态标记收敛，邻接图/真假判断不在定理内。小规模常见 QA、校准阈值、组签名身份和可纠正错误是约束，不能把 shared-key 确认夸成恶意节点或事实真实性保证。

### [What Does Context Compression Cost an Agent?](https://arxiv.org/html/2608.16370v1)

§3.3–3.5、§4.2–4.6 固定任务、种子和 24-turn budget，比较 drop 与 fact-preserving，再把丢失的确切状态注入以检验因果。受测情况完成率不显著变化时，GPT-5.5 的均值 retrieval 21.0→63.9，执行调用几乎不解释增量；换 ALFWorld 未出现相同效应。只支持特定环境状态需重取，不把总体成本、语义保真或质量等效由完成率推出来。

### [SQuad](https://arxiv.org/html/2608.16585v1)

§3–4 先做窗内 softmax 再跨窗全局 softmax，未融合两个 pass；先 flow-matching 重贴合单步模型，再单独 DMD2 减少 NFE。受测 Wan2.2 5B 把 FLOPs、单块 latency、一次 DiT forward 与全流程 NFE 分开，计时有 warmup/编译边界；VBench 近似不能认证视觉质量等效或任意分辨率硬件同速。

### [Le Critique](https://arxiv.org/html/2608.16739v1)

§3–4/5–6 区分只给 critic 的参考信息和 actor 输入；leave-one-out 避免借本轨迹未来回报给自身基线，TETHER 依解释方差在 learned value 和同组回报间混合。用 Monte Carlo 回报、匹配 value 配置与 group-mean 比较，任务收益不同；受测组较小，critic 成本、响应长度与吞吐未能跨环境泛化，不宣布 GRPO 应被替换。

### [When Agents Coordinate](https://arxiv.org/html/2608.16801v1)

§2–3/§5–8 固定任务和判分，交叉调整团队大小、协调角色和文件权限，从时序图分开早期握手与持续通信。同一消息密集任务的 8 agent 条件，共享文件可节约输出 tokens；在自然用文件传递的流水线反而增加协调负担，指定角色不必然形成通信枢纽。只保受控拓扑结果，不采与隐藏评分资源有关的行为细节。

### [OpenAI 训练防护变更](https://openai.com/index/pacing-model-development-cyber-capabilities/)

官方 08-18 说明明确区分临时暂停、较窄权限的恢复与按 workload 重新启用；训练阶段继续推进还要验证较小规模的 safeguards，并提高监测覆盖。只把 workload/网络隔离、按权限恢复和分阶段验证当厂商公布政策；没有可复查的独立隔离对照、完整接入矩阵或运行证据，不能当作安全保证或未发布模型能力结论，不记测试的进攻操作。

### [Kimi Code CLI 0.37.0／0.37.1](https://moonshotai.github.io/kimi-code/en/release-notes/changelog.html#_0-37-0-2026-08-18)

0.37.0 tag 的 ACP `convert.ts` 拒绝无 runtime identity 的本地 stdio 描述，而 session MCP overlay 明确启用 `requireStdioRuntimeId`；配置来源和执行位置不是同一权限。另核 [#2914](https://github.com/MoonshotAI/kimi-code/pull/2914) 的 adapter 变更及 fixture：后续轮保留 `thought_signature` 和消息顺序，不能靠重新生成通用 tool schema 代替 provider 状态。0.37.1 的粘贴图片/视频修复只有发生与版本范围，不归因未核的机制；后续 #3167 指出兼容问题，不倒写成当天已修。Ch83 已分开 transport 和真实执行者，版本差异留报告。

### [oMLX #2775](https://github.com/jundot/omlx/issues/2775)

08-17 19:27:20 UTC 的原报告（北京时间 08-18）在同 M5 Max、串行、temperature=0、8-bit 模型、三次/条件比较 0.5.7 与 0.6.0：MoE 的冷结果相同但命中后不同；dense 的冷路径也可随 cache 开关不同。受测 prompt 不公开，dense 缺旧版 cache-off 配对；当日维护者确认了一个 MoE codec 相关案例，密集模型还受 prefill chunk 形状混杂。仅支持把“命中、开关、恢复 codec、chunk shape、是否逐位相等”分别验收，不能认全面根因、当前已修复或跨平台确定性。无运行复现。

### [What to Forget in Unlearning?](https://arxiv.org/html/2608.14855v1)

§4–6 用不同训练语料时点的检索候选构造 forget set，再在同一 unlearner 下测目标、邻近 retain 与通用质量；评价已知目标的诊断臂与自然检索臂分开。局部抑制在直接给定目标信息时可达，但检索在小模型较弱且选择性不稳定，不把 corpus 命中或基准变化当可认证删除。只采用防御审计的 curator/unlearner 分责，不记录提升提取的操作。

### [Training Leaves Traces](https://arxiv.org/html/2608.14929v1)

§3–4 将 residual branch product 的共同 identity-aligned 分量中心化，再用同架构独立训练 checkpoint 拟定比较 null；未中心化 trace 只能表明有残差结构，作者一个基准的 trace-only AUROC 仅约 0.417。训练谱系评分是对称的，宽深异构、形状配准、重度后训练与实际 provenance 边界不可由白盒相似度填补；后续版不替代 v1 结论。

### [Harness the Memory](https://arxiv.org/html/2608.15008v1)

§3–4 共用 runner、prompt 和空 retrieved-block 对照，把 substrate 与 retrieval top-k、窗口长度分开。检索增强可帮助 coding exact evidence，却未必帮助具身规划；在固定问题池和 judge 下的窗口 stress 仍受两种 backbone 与所选 LoCoMo/MAB 等任务限制，不能从平均名次签全局默认 memory。

### [Do Visual Grounding Decoders Need FFNs?](https://arxiv.org/html/2608.15061v1)

§3–5 同缓存 frozen features、训练预算、输出形状比较四层 attention-only 与含 FFN，另有八层 attention-only 参数控制。RefCOCOg 直接表达的配对差约 +0.26pp，90% 区间 -0.33～+0.84pp 对照预定 -5pp margin；困难 FineCops-Ref 有局部退化。结论只限所测视觉 grounding decoder，不证明 FFN 可从通用多模态模型删去。

### [Dynamic Multi-Byte Prediction](https://arxiv.org/html/2608.15454v1)

§3–6 将 next-byte 头和一次预测数个 byte 的头分开；左到右置信截断可换吞吐但会改输出，另用 next-byte 验证分支在论文解码约束内保输出。同 373M、同 FineWeb-edu 训练及翻译/摘要对照做 threshold sweep；并未验证更大尺度、任意语言、随机分布或生产 latency。

### [EcoVLA](https://arxiv.org/html/2608.15502v1)

§4–7 拆视觉编码/语言骨干/动作阶段，结合端侧功耗、带宽和运行队列选 placement；保 action chunk 与允许输出节奏。Jetson AGX Orin 32GB ↔ RTX 4090 实物试验在 stage 预载、同权重、同格式下对比只在端、只在边缘与固定切分。20 Hz 是动作输出约束（每次推理 SLA 随 chunk），不是闭环稳定性；不将供电计量或合成请求当真实轨迹任务的精度和安全证明。

### [HyMem](https://arxiv.org/html/2608.15703v1)

§3.2–3.3 保留 episode/working/tool 三个可重写状态，policy 调用与长原始工具轨迹分开，只把结构化结果和精炼 procedural summary 送 planner。§4.3 删除隔离的消融分别伤及 BrowseComp-plus、LongBench v2 等任务；fold 仍消耗模型调用，也可能丢掉未显式保存的事实，不能从少 token 推得上下文永不漏失。

### [TaoLive Harness-Aware Training](https://arxiv.org/html/2608.15763v1)

§3/§5.3/§5.5 将 skills、hooks、prompt、tools 当会变化的环境，在变体上扩增 SFT 及训练模拟，并采用开发 500／独立 1,000 的受限 harness-edit replay。表4 的单轮逐级增量不含重训方差，加入 augmented 环境对各子项效果并不一致。证据只支持此类编辑和业务状态变动需单独验收，不证明跨应用泛化或生产治理。

### [RUPA](https://arxiv.org/html/2608.16002v1)

§4/5 按依赖图汇聚步骤、工具观察与分支风险，与 entropy、序列置信和 w/o graph 配对；去图和移除传播在受测模型中降低检测指标。优势依成图、任务标签和阈值；AUROC 与风险拒绝的人工代价不同，不能用模型估计不确定性代替安全或恢复策略。

### [HyperSkill](https://arxiv.org/html/2608.16114v1)

§3.4–3.5 分别索引技能和组合 hyperedge，按多次检索历史上的结果/步骤统计修剪、合并；§4.3 的 top-k 和维护比率 sweep 显示较宽检索可引入干扰。两种 backbone 和三个任务基准只说明这个更新策略的局部取舍，不证明网络组合泛化或低使用频率等于无价值。

### [TRCA](https://arxiv.org/html/2608.16156v1)

§3.2–3.3 对每个 transition 检查局部规则，再以累计 rubric 潜势的差值只奖励首次新覆盖，避免重复正例稀释关键步；无效性保在局部负项。§4 两项拆除均退化于受测 ALFWorld/WebShop 的固定训练配置；规则构造、验证覆盖和这份 shaped reward 与真实任务之间的代理偏差须独立检查，不证明一般无偏 credit 或跨任务不改最优策略。

### [Executable Code Knowledge](https://arxiv.org/html/2608.16295v1)

§4/6 把 source、contract、可执行 evidence 与 freshness 作为代码知识单元；两种本地模型和 26 个计划任务比较 BM25、rules 和隐藏 evidence 的对照。部分 gold 与 impact report 同由生成器派生，因此只支持验证命令传递及更新侦测的能力，不证明修复成功或覆盖全依赖图；跨单元 composition 在 v1 仍未实现。

### [Cross-Model Activation Transfer](https://arxiv.org/html/2608.16347v1)

§3–4 分开 representation 相似性、projection top-1 和目标模型的生成干预；held-out retrieval 只有 20 题，decoder 对齐的检索成功也非跨架构自由传输。取 benign 任务的匹配对照及转移失败反侧，只支持所测约 0.5B–7B 体系，不证明生产可控、语义完整或探测机制通用。

### [DriveCache](https://arxiv.org/html/2608.16354v1)

Method 和 Experiments 用计划 ego motion 在第一步之前提名复用频率，再按去噪过程中已有状态的 drift 收紧，不偷看未来 frame。在 Wan 5B/A14B 的 222 场景及十 seeds、另 150 个 Epona validation scenes，用冻结运行点对照 cache baseline；相近速度下的画面和轨迹代理改进不证明闭环驾驶安全。离开受支持的运动或 drift 边界仍须重算。

### [AstronOS](https://arxiv.org/html/2608.16381v1)

§3/§5–6 明确 Prepare–Execute–Check–Commit；通过 check 还须在提交时验证同一逻辑 work item 基版本与无重复提交，原子边界只到协议内状态。同期 A–C 三臂 30 次/臂，较晚 D/E 不当成同期对照；差额集中在多阶段 GAR，单阶段 S 构造各臂相近。工作项状态收益不等审计所有工具、外端写入或业务发布原子性。

### [Palmyra x6 technical report](https://arxiv.org/html/2608.16620v1)

[08-13 厂商首发](https://writer.com/blog/palmyra-x6-major-harness-release/)不重计。这里是 exact-v1 §5.1/5.5 第一次可核的独立技术报告事件：对冻结基座做 KL anchor、按 token 权重微调，约 626 条 verified 轨迹单 epoch，比较 12 项设置而非只报旗舰性能。部分 KL 选择同时变学习率、数据等，不能单独归因某一设计，也不把 Muon/Adam 的已知机理当该报告创新。

### [On the Dual Nature of Generalization in OPD](https://arxiv.org/html/2608.16647v1)

§3–5 编制同领域语言/推理长度 shift 与跨任务 split；同源 teacher 较能迁移受测推理策略，强而不同源者的收益可较小。固定总量的双 teacher prompt ratio sweep 显示两项表现随比重变化，但 lineage 同时携带 tokenizer、训练谱系和架构混杂；本文不认所有跨任务 OPD 因果或科学能力结论。

### [MAE I Trust Myself?](https://arxiv.org/html/2608.16697v1)

§3–5 从已进行的 VLA 生成提取 Markov attention entropy，按模拟器实际 rollout 成败，不把 nominal challenging 当真值；匹配常规/困难场景以及不同 white-box/black-box 读出。AUROC、AUPR、FPR@95 是排序或门限读数，不证明在线概率已校准；不同 backbone、控制循环及实机风险需独立验证。

### [CaliBench](https://arxiv.org/html/2608.16829v1)

§3.2–3.4/§4–5 在同解析物理随机场景下多次生成，先报可读出结果的比例，再在可评分子集比较类别频率与解析分布，以有限样本/MCAR 模拟作为读数解释。高多样性或画面合理不能替代概率质量；TV 是归一化的条件分布差异，并非单轨迹的 proper score。若不可评分与潜在结果有关，校准不能外推到全体，有限九场景不认证物理模型通用。

### [Qwen Code 0.21.11-nightly.20260818](https://github.com/QwenLM/qwen-code/releases/tag/v0.21.11-nightly.20260818.259951c53e)

官方 npm 于 08-18 01:11:22.575 UTC 发布。只采用进到 [f16975e](https://github.com/QwenLM/qwen-code/commit/f16975ee561fb99351983ecab401944d75a7d614) 的具体契约：独立 `workspace_session_live_state` capability；只返回已信任工作区的 daemon 内存级快照，目录版本也是 daemon-local，持久目录写入与心跳、等待、attach 不是同一类变更。旧 daemon 即使有更广 workspace REST 也不保证这个接口；要保旧目录刷新路径，不能据 live 状态批准持久提交。核官方协议文本和 route/unit fixture，未运行或验证稳定发布。

## 5. 缺口与下一步

补窗以下为外部终态保留项，不用于正面证据、Books 或无遗漏断言。定点重开条件如下：

- [腾讯混元 Research](https://hunyuan.tencent.com/research)：缺“全部”列表中 08-18 的实际历史范围与原件；已明确停止。只有用户重新允许且能取得本日官方目录/快照，才重开此项。
- [Google Publications](https://research.google/pubs/)／[Meta FAIR 出版列表](https://ai.meta.com/results/?content_types%5B0%5D=publication)：已读官方原生列表、目标日官方 RSS/新闻及限定搜索，缺逐日的历史科研目录。只在取得可验证的当日目录或有具名首次公开线索时定点恢复；不把整个机构记零。
- [Seed CoE](https://seed.bytedance.com/en/public_papers)／[OpenReview 根记录](https://openreview.net/forum?id=X2WCbYA1ah)：机构写 08-18，arXiv v1 提交 08-18 17:22:54Z 已越窗；同题 OpenReview PDF 是具体较早线索。验证页面阻止核对首次公开字段，尚缺公开版本与 date 可证的原件；不使用目录日期或提交日期冒充首发。可恢复材料为 OpenReview 的公开日期/版本修订记录或带日期的同时期作者公开正文。
- [arXiv 官方列表](https://arxiv.org/list/cs.AI/2026-08)：`2608.14604`、`2608.14632`、`2608.14644`、`2608.14647`、`2608.14712` 的早提交＋当日注册不能把整个可能区间限定在本日；公开月列表只给标题/月份，逐日参数不支持。只在具名论文对应的当日正式公告段或等效同版本日期证据到达时恢复，不扩到其余晚登记条目。

旧窗 8 项 Books 写入结果不变。补窗仅新增 Ch68 一处，已通过独立写后核验；当前无尚可执行的补窗待办。

## 6. 复核

复核者：`/root`（补窗独立复核，非作者）

结论：通过

确认原 18 条候选及有效证据逐字保留，前一日报已审的 24 个 exact-v1 未重计。复算补窗 43 个 arXiv 日期联合界，核四个非论文事件、适用审阅深度、代表性排除及现有章节。Ch68 实际正文及相邻交接已过写后核验。详见[独立终审记录](../_sources/daily-20260819/SUPPLEMENT_20261121.md#独立终审)。

以下为原滚动窗的历史复核，不代替此次补窗终审。

复核者：`/root/aug09_16`
结论：通过

独立复核检查了 475 个 official-announcement 身份的首尾覆盖、18 项准入与漏项、exact-v1/withdrawn、§3/§4 一致性及 Books 实际落点。8 项新增机制均进入对应 owner 的机制正文并保留证据边界；TileMix 的长期命题位于 Ch49 正文，章末 trace 仅作来源映射。机器校验与 diff 检查通过。
