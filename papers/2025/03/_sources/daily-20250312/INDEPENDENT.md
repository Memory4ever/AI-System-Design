# 2025-03-12 Daily：独立首批准入校准

复核者：非作者 Codex，执行时间 2026-12-02T14:04:21+08:00。只核北京时间 2025-03-11 的六项拟入选、两项代表排除及 Seedream 线索状态。**六项通过准入，eMoE 调整为 6 分；两项维持排除。** 不签正式证据、Books、来源覆盖或整日验收。

## 日期与版本

- 独立重取[官方 CS 榜 20250311043309 原回放](https://web.archive.org/web/20250311043309id_/https://arxiv.org/list/cs/new)，流式计算 SHA-256 与只读缓存完全一致：`21a3495271c4d124dcfbef82b2a089fed67c738c0a3ed97e7758b0b05ecb8982`。缓存 5,645,825 字节；实际解析页头 Tuesday, 11 March 2025 与完整三段：New #1–1062、Cross #1063–1153、Replacement #1154–1883。只逐条读以下七个 New 榜位的完整题摘，并逐一打开官方精确 v1 核身份和提交记录；余下榜位不是已筛或待深审分母。
- 依据[目标时段的官方公告日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md#announcement-schedule)，周一晚公告、周二榜对应 New York 03-10 20:00 EDT（北京时间 03-11 08:00 的排程界）。同日官方榜佐证公告日；排程和回放时刻均不是逐篇实际公开时刻。精确 v1 页显示的 03-03、03-09、03-10 是提交日，不代替当窗公告。#915 与 #818 后有更新，不用后稿回填。
- 独立取 [OpenAI 官方 RSS](https://openai.com/news/rss.xml) HTTP 200，解析 1,434 个 item 后换算北京时间，仅一个条目落在 03-11；该[发布原页](https://openai.com/index/new-tools-for-building-agents/)标 March 11。RSS 原值 `Tue, 11 Mar 2025 10:00:00 GMT`，换算 `2025-03-11T18:00:00+08:00`；不把当前 RSS 查询结果当 OpenAI 历史 Research 目录覆盖。

## 首批准入

| 材料 | 独立评分与理由 | 正式审阅只需先钉住 |
| --- | --- | --- |
| [OpenAI：New tools for building agents](https://openai.com/index/new-tools-for-building-agents/) | **2 + 2 + 2 = 6，通过。** 原页把多轮模型调用、内置工具、统一 item 和流式事件纳入 Responses API；Agents SDK 另承担编排、handoff、guardrails 和 tracing。增量是交付接口与编排分工，不是当日发明工具调用或所有 agent 原语。 | 核首版状态、保留和事件责任，区分托管工具和应用自行执行的动作；guardrail、trace 或模型工具可达不自动授予业务授权。不用现行产品文档回填首版。 |
| New #427 [Seesaw v1](https://arxiv.org/abs/2503.06433v1) | **3 + 2 + 2 = 7，通过。** 固定 PP/TP 同时服务两阶段，会把排布绑在同一选择；同一池内跨阶段重分片，加分层 KV 和减少切换的调度，改变吞吐导向部署何时应打破固定布局的判断。 | 只深入阶段重排、权重/KV 实际搬运、成组和净收益；绑基线版本、硬件、负载和排队，不把离线吞吐倍率改名为交互 SLO。 |
| New #517 [Agent models / AutoCoA v1](https://arxiv.org/abs/2503.06580v1) | **2 + 2 + 2 = 6，通过。** 把步骤触发与轨迹级行动决策迁入 SFT/RL，内部环境模型用来减少训练交互；不是仅列 prompt 工作流。 | 核开放 QA 的 ReAct 对照是否同底座、同工具/执行器及预算；将模拟反馈、动作提案和真实执行分开，不从答题完成率推环境真实性或授权。 |
| New #642 [eMoE v1](https://arxiv.org/abs/2503.06823v1) | **2 + 2 + 2 = 6，通过；原 Durability 3 调为 2。** 因专家访问重复而按任务/近期提示预测工作集，结合输出长度、加载成本和 SLO 调度，连接路由、驻留和质量。可复用的约束是预测失配的代价，但具体复用/跳过资格依赖路由分布和任务敏感度，题摘不足以支持 3 分的长期基础判断。 | 标准审阅须定点核：miss 是回原 router 并加载缺页、还是改变参与计算的专家集合；分别记质量代理（如 PPL）、权重传输和端到端时间。不能写成透明缓存或 PPL 证明等价。 |
| New #667 [ResMoE v1](https://arxiv.org/abs/2503.06881v1) | **2 + 2 + 2 = 6，通过。** 用 Wasserstein barycenter 的共同专家加逐专家残差近似既有 MoE，无须重新训练；与 eMoE 的在线工作集选择不是同一贡献。 | 核 residual rank、实际驻留/计算与保持路由的条件；区分单专家参数比例、整模型占用和端到端执行，保各模型的质量反侧。 |
| New #915 [T³Former v1](https://arxiv.org/abs/2503.07338v1) | **2 + 2 + 2 = 6，通过。** 有可迁移的世界状态机制：语义占据三平面压缩、历史多尺度读出及自回归差量回写，输出未来占据与 ego-motion；不是仅因驾驶场景入选。 | 核差量累积与两个输出的分母，以及 ego 轨迹是条件、共同预测还是后续消费；预测和数据集开环误差不证明行动后的真实状态、闭环控制或道路安全。 |

## 代表排除与停止范围

- **New #92 [How Do Consumers Really Choose v1](https://arxiv.org/abs/2503.05800v1)，维持排除。** 完整题摘给门控/专家建模零售偏好及相对传统选择模型的预测改善；增量属于领域估计，不改变基础模型的路由、训练或执行，也不把消费者偏好和模型偏好训练混为一类。并非因样本规模小排除。
- **New #818 [Comprehensive MoE Survey v1](https://arxiv.org/abs/2503.07137v1)，维持排除。** 完整题摘给设计、学习范式、理论和应用的归纳与展望，未定位同口径比较、新失效条件或明确反证。可作线索，但不作一项主线设计增量；若作者后续发现具体统一对照，仅重开那一处。
- **Seedream 2.0 仍非候选。** [项目短页](https://seed.bytedance.com/en/seedream2_0)本次未见确定公开日，[精确 v1](https://arxiv.org/abs/2503.07703v1)只证 `2025-03-10 17:58:33 UTC submitted`；三个原榜分段均无该 ID。保留给作者定点核独立发布或相邻官方榜，不据本榜无条目断言全网该日无公开。
- 本样本未见将宽榜变全量队列、把综述或领域成绩当新系统设计、或因局部实验而排除机制的共性问题。首批可转正式审阅：五项标准，一项 7 分深入；不重复跑首批准入。机构余源、其他题摘/替换和全部 Books 处置未核；未访问腾讯混元，未使用 Catchup。

## 第七项增量校准与一个来源复核

补核于 2026-12-02T14:09:21+08:00。只更新上一轮对 Seedream 线索的判断，不改首批六项、两项排除或整日状态。

- **[Seedream 2.0 项目技术页](https://seed.bytedance.com/en/seedream2_0)：2 + 2 + 2 = 6，通过窄准入。** 从官方 URL 重取的原始响应与本地缓存 SHA-256 一致（`0c3b2a29252ced732b4d138c8ae5c0053b1fd0bf17da858acc05854ea7ba7928`）；直接解析 `window._ROUTER_DATA`，同页 `Blog_Header2.props.date` 是 ` March 11, 2025`。采用页面自标日期，不补造时刻或宣称恢复了当时网页的完整历史版本。技术增量限定在项目页的接口细节：`Blog_Text6/7` 分出图文数据微调的双语语义编码与 ByT5 字符级字形特征，并披露拼接后进入 DiT；`Blog_Text5` 区分文本位置嵌入与图像侧二维 Scaling RoPE。这是双语语义、局部字形和分辨率的设计分工，不等模块因果或实际质量保证。标准审阅先核项目本身给出的对照和边界；不将作者展示、阶段名单或偏好结果读成单模块消融。
- **早晚事件分开。** [官方论文目录](https://seed.bytedance.com/en/public_papers/seedream-2-0-a-native-chinese-english-bilingual-image-generation-foundation-model)标 03-10，当前摘要已经点名双语编码、Glyph-Aligned ByT5 和 Scaled RoPE；不能把这些名称写成 03-11 才首次披露。03-11 只取上述比目录摘要更具体的项目页说明，不重新计模型首次公开。链接的 [arXiv v1](https://arxiv.org/abs/2503.07703v1)该批不在榜，提交日不是正文公开证据；[03-12 正式技术博客](https://seed.bytedance.com/en/blog/doubao-text-to-image-technical-report-released-full-disclosure-of-data-processing-pre-training-and-rlhf-workflow)的 MLP 投影与更完整数据、预训练、后训练说明不回填。四个入口是同一家族，不按入口重复入选；本次也不写另一日报。
- **OpenAI Research 窄来源处置可维持「已检查」。** 独立重取 [03-16 Research Index](https://web.archive.org/web/20250316130241id_/https://openai.com/research/index/)，原响应 SHA-256 与缓存一致（`04adce922a3f3cc8c8b7685c5d9869732321b2dec3623be2d9f96bca084cd88d`）。可见首屏九条 dated cards 按日期降序，新端为 [03-10 Detecting misbehavior](https://openai.com/index/chain-of-thought-monitoring/)，紧接 [02-27 GPT-4.5 System Card](https://openai.com/index/gpt-4-5-system-card/)；原文日期一致，首屏无 03-11 卡。03-16 是窗后抓取日，03-10 与 02-27 是相邻卡，不是两个公开日分处窗口两侧。旧条目分页不扩；03-11 的 Agents 发布仍由官方 RSS 和发布原页证明。此处只核两入口的实际切片，不授所有渠道无遗漏。

## 七项正式证据与 Books 独立复核

复核时间 2026-12-02T14:23:35+08:00。只核当日稿 §3–4 的这七项；不重复准入。**六项证据通过；ResMoE 的采用措辞需改后确认。七项 Books 处置均相容，不需写书。** 未运行实现、不作来源覆盖或日级签收。

- **OpenAI Agents 发布：证据通过，已有覆盖。** [原页 Responses API 与 Agents SDK](https://openai.com/index/new-tools-for-building-agents/)支持多轮与内置工具的统一 item/事件，以及 SDK handoff、输入/输出 guardrail 和 trace；可存储或可跟踪不等完整持久执行。Assistants 尚未对齐，computer use 为限开发者的研究预览。实际 [Ch84 三个平面](../../../../../books/part-07-agent/84-agent-platform.md#三个平面)把批准、执行和取证分开，[Ch78 两种 Gate](../../../../../books/part-07-agent/78-tool-calling.md#安全执行需要-preventive-gate-与-evidential-gate)要求真实工具回执；覆盖的是工程责任，不是已有首版 API schema，不新增产品手册。
- **Seesaw：深入证据通过，仅报告。** [v1 §4.1、§5.1–5.2、Figs. 5–7](https://arxiv.org/html/2503.06433v1#S4)是同一池改变 TP/PP、不改 DP；权重 shard 从 CPU 重载，旧布局 KV 经共享 CPU 存储组齐再按新布局取；交换通过 pinned staging 和计算重叠，不是零拷贝。CPU KV 满进入 Decode，待 CPU 中 KV 都换入才切回，不能读成等待所有 GPU 请求完成。[§6](https://arxiv.org/html/2503.06433v1#S6)的 2,000 ShareGPT / 500 arxiv-summarization 请求与调过 chunk 的 vLLM 0.5.4 是离线总体吞吐；Fig. 13 的 70B/八 A10/输入 3,000、输出 1 时 PP8 接近成立，Fig. 14 则是 34B/八 A10 上修改 AllReduce trace 的投影。实际 [Ch56 Exclusive Batching](../../../../../books/part-05-inference-system/56-inference-scheduling.md#exclusive-batching-的-phase-switch-是-workload-dependent-state)已分时、气泡和 live-layout/KV 共同交接，但不等同 Seesaw 的 CPU 满/空策略；该离线特化留日报。
- **AutoCoA：证据通过，仅报告。** [v1 §§3.2–3.3、4.2–4.3 与 Table 1](https://arxiv.org/html/2503.06580v1#S4)支持动作触发对照、observation mask、先模拟后本地 wiki 检索。1/6 是训练阶段步数份额，不是外部调用数或费用测量；混合 RL 与全真实 RL 起始 SFT 不同，Table 1 平均 EM/LLM 判分方向也不完全相同（33.4/38.9 对 33.9/38.5）。将「少花外部查询」读作作者的训练交互取舍，不读作已测查询数或通用节省率；建议正文直接写「真实检索训练步较少，未给调用总数」。Ch79 现文已把候选模拟与真实提交、重新观察分开，局部 QA 结果不改此责任。
- **eMoE：证据通过，仅报告。** [v1 §3.2.2–3.4](https://arxiv.org/html/2503.06823v1#S3.SS3)明确非预测请求直接用 GPU 已加载专家；预测周期按容量装入所选项、移出其余，任务感知装载只让敏感任务/层的预测计入装载选择。这是可缩小或改变实际专家支持集的有损路径，未核到每个原 router miss 都回装的合同；不补造具体逐 token 替代或重归一规则。[§5.2–5.4、5.7](https://arxiv.org/html/2503.06823v1#S5)的 Fig. 13 是相对全专家输出的 BERT 相似度，eMoE-E 每请求预测对应略高相似度，另付开销；§5.3 的 80%/30% 不自洽，不推独立切分。实际 [Ch54 按需物化](../../../../../books/part-05-inference-system/54-gpu-memory.md#expert-是另一种按需物化单位)已区分原路由按需加载与受驻留影响的 TopK/替代，不改通用边界。
- **ResMoE：核心证据成立，采用措辞修后确认；仅报告维持。** [v1 §4.2–4.3、Table 3](https://arxiv.org/html/2503.06881v1#S4)支持等大小均匀支撑的置换对齐、共同专家加选中残差，且 Mixtral WikiText PPL 原模型 3.87、ResMoE(UP) 5.38、ResMoE(SVD) 7.26；SVD 这里是残差分支，不与 vanilla SVD 行混用。须将 §3 的「每 token 重建」改为「按选中的专家恢复」：[App A.9 Algorithm 2](https://arxiv.org/html/2503.06881v1#A1.SS9)接收选中专家集合，不能据此认定实现每 token 单独物化或不复用。建议把「缺同预算运行成本证据」明写为「App A.7/8 有副作用和有限计时，未验稀疏常驻与服务收益同设定」：COO int64 索引可使单 MLP 剪枝后反占更多；Table 11 是 WinoGrande/batch 64/两张 A100，UP 矩阵按普通矩阵存储，不能把该时间与稀疏容量估算拼成 Pareto 点。Ch21 的共享/私有权重差额已在现文，ResMoE 是事后近似，不等 Ch21 双路由的训练架构；不据此加通用压缩写作。
- **T³Former：证据通过，仅报告。** [v1 §§3.2–3.3、4.1–4.2](https://arxiv.org/html/2503.07338v1#S3.SS2)支持分平面多尺度历史读出、差量与上一状态合成；规划是后级消费者，读差量、相邻潜状态和历史动作，不是环境执行反馈。Table 1 为语义占据（还区分 -O 真值输入和 -F 预测输入），Table 2 为同数据集协议上的轨迹 L2/碰撞框代理；保当前不采数字的写法，原摘要 30% 字样不可替 Table 2 的 0.30 列值或写成实车概率。Ch25 的潜状态、rollout 校准与控制权限分责实际存在，当前开环分支不改变采用门槛。
- **Seedream 2.0：证据通过，仅报告。** 仅复用已核 [03-11 项目原页](https://seed.bytedance.com/en/seedream2_0)的 raw props：`Blog_Text5–7` 支持双语语义、ByT5 字形拼接进 DiT 和文本/图像位置分工，`Blog_Image9` 的 Fig. 3 是架构总览，不是单因素对照。正文未混入 [03-12 正式博客](https://seed.bytedance.com/en/blog/doubao-text-to-image-technical-report-released-full-disclosure-of-data-processing-pre-training-and-rlhf-workflow)的 MLP 投影和完整训练/数据推导，也未把项目链接后的报告当当窗证据。实际 [Ch24 条件读口](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#主体参考文字字形与中间计划需要不同的条件读口)已分语义与像素字形；项目展示不隔离变量，不加 Books。

## QwQ-32B tokenizer 重要修订独立复核

复核时间 2026-12-02T14:25:31+08:00。**本次版本影响证据通过，维持仅报告。** [官方历史 API](https://huggingface.co/api/models/Qwen/QwQ-32B/commits/main)给两笔 timestamp：`11e5ea0` 为 03-11 06:53:30Z（北京 14:53:30），`976055f` 为 03-11 12:15:48Z（北京 20:15:48）。两笔对应并列的 tokenizer 文件，但提交链实际是 `2d67d9d → 11e5ea0 → 976055f`，不是同父提交。合为一次版本事件；[03-07 日报](../../07/README.md#3-候选与判断)已记北京时间 03-06 的原发布，不重评分、不回写。

- **[第一笔：tokenizer.json](https://huggingface.co/Qwen/QwQ-32B/commit/11e5ea096f1ddfdeda760a858bb5a40fab2ead09)。** 官方精确 raw 与四个本地缓存逐个重取哈希一致。解析 JSON 后，第一笔只变 `added_tokens`，22→26，无旧项删除或改值，BPE `model` 相同。新增依次为 151665 `<tool_response>`、151666 `</tool_response>`、151667 `<think>`、151668 `</think>`。四个相同 ID 与属性在旧 `tokenizer_config.json.added_tokens_decoder` 中已存在，`special` 均为 `false`；这两笔没有权重文件变化，不是新加 special tokens、扩大 BPE 词表或训练权重。
- **[第二笔：tokenizer_config.json](https://huggingface.co/Qwen/QwQ-32B/commit/976055f8c83f394f35dbd3ab09a285a984907bd0)。** 唯一变键为 `chat_template`，模板单行把 `lstrip('\n    ')` 改为 `lstrip('\n')`；`split('</think>')[-1]` 不变。只在 `message.role == "assistant" and not message.tool_calls` 且 `not loop.last` 的分支执行；末条 message、带工具调用的 assistant 分支及 tool 回执分支均未改。若正文去掉前导换行后仍有缩进，旧版会吃掉前导空格，新版保留；无闭合标记时该分支仍裁剪，不能描述成只有出现 `</think>` 才会裁剪。这是精确模板语义，不保证任意加载器、历史缓存或任务效果。
- **Books 差额。** Ch11 已绑定 tokenizer、checkpoint 和角色边界，Ch29 已明示空白、角色和模板可造成训练与服务不一致。保这次静态版本对照，不加章节；输入发生变化才重新核对应 tokenizer、模板及缓存身份。未加载模型、未运行推理或做日级验收。

## ResMoE 修后复核

2026-12-02T14:36:35+08:00 回读日报实际 §3/§4，**证据与仅报告通过**。§3 已将「每 token 重建」改为「按选中的专家恢复」；§4 与 [v1 App A.9 Algorithm 2](https://arxiv.org/html/2503.06881v1#A1.SS9) 一致，以选中专家集合为输入，未承诺逐 token 单独物化。实际正文保留原 Mixtral 与 UP/SVD 残差的 PPL 反侧，并将 A.7 的 COO 索引可使占用反增与 A.8 Table 11 的 WinoGrande、batch 64、两张 A100、普通矩阵存储区分开，未拼容量与计时。Ch21 的「仅报告」不变。至此原七项与 QwQ 修订合计八项均有证据/Books 处置；本次只补第八个独立确认，不签整日。

## 两个机构来源的独立定点核查

复核于 2026-12-02T14:40:46+08:00；窗口仅北京时间 2025-03-11（03-10 16:00Z 至 03-11 16:00Z，右端不含）。以下是实际入口及停点，供主作者同步 §2；不更改本日主稿，不替代整日验收。

- **Anthropic Research：已核近窗切片。** 独立重取[窗内 03-10 19:45Z](https://web.archive.org/web/20250310194539id_/https://www.anthropic.com/research)和[窗后 03-11 17:21Z](https://web.archive.org/web/20250311172133id_/https://www.anthropic.com/research)的原始页面，解析嵌入总 `posts` 的 `publishedOn`、slug、title。两份均 60 条且相同，新端同止于 `2025-02-25T20:17:00Z` 的 Forecasting rare language model behaviors；不是按页面更新日筛。另实际复查当前官方 [Research 第 7 批](https://www.anthropic.com/listing/research/default/7)、[Alignment 第 2 批](https://www.anthropic.com/listing/team-alignment/default/2)，均 24 条且日期相邻为 [03-13 Hidden Objectives](https://www.anthropic.com/research/auditing-hidden-objectives) 接 02-25；无 03-11 卡。
- **Anthropic News：已核近窗切片。** 实取[窗内 03-11 09:52Z](https://web.archive.org/web/20250311095258id_/https://www.anthropic.com/news)与[窗后 03-12 10:58Z](https://web.archive.org/web/20250312105835id_/https://www.anthropic.com/news)；两份嵌入 `posts` 均 100 条，日期、slug 和标题逐项一致，转北京时间无当窗事件。最新为 [Upgraded Console](https://www.anthropic.com/news/upgraded-anthropic-console)，原索引字段为 `03-06T17:02Z`（北京时间 03-07）；随后 OSTP 建议也不在窗内。只查近端、不扩历史旧页。
- **Anthropic 旧 Engineering：已核，作者先前留缺可收口。** 实取[窗内 03-11 09:52Z](https://web.archive.org/web/20250311095247id_/https://www.anthropic.com/engineering)及[窗后 03-15 01:10Z](https://web.archive.org/web/20250315011023id_/https://www.anthropic.com/engineering)的旧 Engineering 原页面；两份嵌入 `articles` 都是同三项，日期新端 01-06 SWE-bench Verified，随后 12-19 Building effective agents、09-19 Contextual Retrieval。现官网 [Engineering 团队第 2 批](https://www.anthropic.com/listing/team-engineering/default/2)也实取六条、无下一页，首个将 01-06 新端向后推进的条目为 [03-20 “think” tool](https://www.anthropic.com/research/claude-think-tool)，不回填。上述三路支持 Anthropic 行在约定入口内改「已检查」；不是全渠道无遗漏。
- **Meta Blog：已核其发布切片；FAIR 出版目录仍缺当窗可用内容。** 实取[窗内 03-11 09:03Z](https://web.archive.org/web/20250311090315id_/https://ai.meta.com/blog/)和[窗后 03-14 03:23Z](https://web.archive.org/web/20250314032353id_/https://ai.meta.com/blog/)两份原页的 dated cards。窗内最新是 03-06 DINOv2 病理用途；窗后新增 [03-12 Smartly](https://ai.meta.com/blog/smartly-improving-customer-service-llama/)，原文是现有 Llama 3、少样本提示和既有 K8s 的客户应用，未给新系统机制，无需以模糊时间追入。可见两首屏无 03-11 卡。[新版 Research 03-14](https://web.archive.org/web/20250314032350id_/https://ai.meta.com/research/)可解析 15 个不同论文专题链接，无对应发布日期序列；[旧 Publications 03-13](https://web.archive.org/web/20250313003408id_/https://research.facebook.com/publications/)返回实际网格非登录页，但首屏十条全为 2023-06/08，不能证明 2025-03 无出版。按旧页实际链接查 2025 年和 AI 分类入口，并查新版 publications 变体的 03-08 至 03-18 CDX，均无原档；现行旧年筛选路径 404、新出版根返回 unavailable、新版年路径 404。不绕任何验证、不扩旧分页。建议将 Blog/专题页记为实际检查，把 FAIR 2025 目录按外部缺口隔离：仅有近窗带日期的官方 FAIR 出版切片或可信原档才定点重开，不以此写 Meta 零命中。

## 续批三项证据与 Books 独立复核

北京时间 03-11，原榜 New #291/#463/#598 与下列精确 v1 身份相符。独立结论：**三项标准证据及现有 Books 处置通过**；只核此三项，不复跑早批、来源或整日验收，不作实现复现。

- **#291 [Object-Centric World Model v1](https://arxiv.org/html/2503.06170v1#S3)：已有覆盖。** §§3–4 是 SAVi slots 上做语言条件的未来预测，再让行为克隆头消费当前及未来 slot，不是按候选动作干预环境或证明对象身份稳定。Table 1 的 50.0% 及 T1–T3 的 24.5/16.0/26.5% 均对应 0.05；另列未见积木，不能与 T1–T3 混。Table 4 的 10→20 步从 50.0 到 49.0，零步还改动作头直接读取指令，不是单变量对照。实际 Ch25 已分可推进 latent、规划读出与控制资格；该四积木局部对照不增书、不采通用跨域或实机安全。
- **#463 [MoFE v1](https://arxiv.org/html/2503.06491v1#S4)：仅报告。** §§3–4、Tables 1–2 的冻结是 FFN 的更新边界，非消除 Top-2 前向、驻留或共享主干更新。Medium 四专家三张 A100 80GB 对照 3.38B→0.34B、19h→6h，MedMCQA 0.3648→0.3297、MMLU 0.3231→0.3255，不能只报正向。Table 2 的 2.3M LoRA 与 MoFE 小表各同具体尺寸，时间不是按可训练参数单调。Ch21/30 已分执行、驻留、反向/optimizer 状态，冻结后的实验现象不作在线收益或普适配方。
- **#598 [Beyond Black-Box Benchmarking v1](https://arxiv.org/html/2503.06745v1#S5)：已有覆盖。** §§4–5 同一 30 个计算器运行中 21 个答对、7 条无标注问题；约 60% 指 TAMAS summary 与人工参考匹配，不是 recall、因果归因准确率或最终成功率；Table 2 只举五例。Validator 误拒和起始语法错误的输出缺失另保。Ch84 的取证/执行边界成立，Ch69 现文也已有将 trace occurrence、分类命中与可处置 issue 分开；不把该诊断器另写入书。

## 四项 Replacement 与两项排除的独立复核

独立非作者只核 [2025-03-11 原榜切片](https://web.archive.org/web/20250311043309id_/https://arxiv.org/list/cs/new)的六个具名 Replacement：北京时间当窗，非首次公开，不以提交日替代公告日，原家族不挪日、不重评分。核对相邻指定版本的受影响段、图表、反侧与当前 Books；不复跑其他版本、来源、实现或整日验收。

### 四项重要差额与 Books

- **#1803 LING v2：证据通过，仅报告。** [v1 §3.4.2/Fig. 14](https://arxiv.org/html/2503.05139v1#S3.SS4.SSS2)把 64K needle 结果直接接在 16K、150B tokens 的长上下文预训练之后；v2 §3.4.2 保留训练配置，图移至[后训练 §4.3.1/Fig. 16](https://arxiv.org/html/2503.05139v2#S4.SS3.SSS1)，两份官方 `needle.png` 逐字节哈希相同。移动引用位置不是新增实验，也未隔离后训练的因果贡献。另见 v2 §3.4.4 的后续 batch 随机重注入，和 §6.1 的保存数据后重试该步，不能据文字把二者合为同一时序。现有 [Ch28 阶段身份与匹配预算](../../../../../books/part-04-training-system/28-pretraining.md#mid-training能力生产链中的独立阶段)及 [Ch22 生效长度评价](../../../../../books/part-02-model/22-long-context.md#effective-utilization-为什么不能由长度推出)已分训练阶段与检索/组合任务，无需写书。
- **#1306 SCLS v2：证据通过，仅报告。** [v1 §5.5/§7](https://arxiv.org/html/2406.13511v1#S5.SS5)已给切片过短的 re-prefill/re-padding 与过长的等待、无效 token 反侧，continuous batching 当时是拟接入。[v2 §V-A/V-G](https://arxiv.org/html/2406.13511v2#S5.SS7)新增的是长于 512 输出 token 占 60%、到达率 8 的负载：LLaMA2-13B、8×A100 80GB、DeepSpeed-Inference，对其 ILS 基线报告请求吞吐 +117%；15.7% 是 SCLS 切片 128→256 的平均响应时间降幅，不是相对 ILS 的延迟收益。[§VII](https://arxiv.org/html/2406.13511v2#S7)区分同实例 prefix reuse/KV swap 与跨实例 chunked prefill 摊薄重算，未验收 SCLS 与 continuous batching 的集成。现有 [Ch56 抢占与状态恢复](../../../../../books/part-05-inference-system/56-inference-scheduling.md#抢占先定义状态恢复再选择控制边界)已按状态、恢复费和负载选粒度；此增量留作反侧实测，不写默认值或线上 SLO。
- **#1332 CoLM v3：核心差额与仅报告处置通过；候选表有一处须收窄。** [v2 §5](https://arxiv.org/html/2407.19580v2#S5)已有包含筛样开销的 Phi-2/LoRA 墙钟；[v3 §5 Figs. 2(c)、3(a)、Table 5 和 Appendix E](https://arxiv.org/html/2407.19580v3#S5)补总显存随 batch 的对照及梯度代理：末层 LoRA V 投影的稀疏 MeZO 用于选样，不替代其后的监督更新；低秩 MeZO 采用 SVD rank 8、子空间更新间隔 200，均分 54.6，稀疏 MeZO 为 56.6。Fig. 2(c) 只有 FT 与半 batch CoLM 的总 Memory 曲线，Fig. 3(a) 也只给总显存、墙钟、任务准确率；显存分量是正文解释，Appendix E 另估选择开销，并非逐项测得 activation、权重与 optimizer。请把日报候选表「显存分量实测」改为「总显存随 batch 变化的实测」，保留 §4 已有措辞。Fig. 3(a) 图中区分 bs128 的 1K/2K，图注与正文比较口径不同；不拼倍率，不把同迭代数当同训练样本数。现有 [Ch27 选择与下游费用](../../../../../books/part-04-training-system/27-data.md#data-selection-要从单点评分演进为-recipe-search)和 [Ch29 实际监督梯度与 token 分母](../../../../../books/part-04-training-system/29-sft.md#sft-的数学仍是条件最大似然)已有分责；该次消融不改书。
- **#1576 Othello causal model v2：干预证据通过，已有覆盖；建议明确短前缀反例。** [v1 §4](https://arxiv.org/html/2412.07446v1#S4)有结构置信度与合法走棋相关性；[v2 §4/Fig. 5](https://arxiv.org/html/2412.07446v2#S4.SSx4)确实向前运行时跳过 head，而非只排序。末层 8 heads×1,000 条合法随机序列，按汇总的 8,000 个分数取分位阈值，再对每条序列低分优先或高分优先剪除；每序列删数可变，不能称等数量随机对照。Fig. 5 的读数是归一化合法走棋准确率：低分优先曲线整体较好，并非每一剪除点都严格更好。日报「近期前缀」应明确为「10 步短前缀的结构置信度与合法率关系不明显」，这是 §4 的相关性反例，不否定 Fig. 5 的受限干预。实际 [Ch5 证据阶梯](../../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从可读出到机制证据应逐级变强)已分相关、受控干预、行为改变及跨情境复现；不将此升级为真实环境因果发现或通用剪枝规则。

### 两项排除

- **#1674 LOOP v3：排除通过。** 对 [v2](https://arxiv.org/html/2502.01600v2#S2) 与 [v3](https://arxiv.org/html/2502.01600v3#S2) 的 §2、§4、§5 做定点比差。§2 新增 Gupta 等在文本到图像扩散微调独立发现的归功；§4 leave-one-out/per-token clipping 与 §5 AppWorld 评价表的相关机制和读数未变。不作重要修订入候选，不触发 Books。
- **#1791 StepLaw v2：排除通过，保留数值订正记录。** [v1](https://arxiv.org/html/2503.04715v1#S1) 对 [v2](https://arxiv.org/html/2503.04715v2#S1)：摘要从 0.07% 改 0.09%，Table 1 仍是 0.94‰，两版拟合式和 Fig. 1 / §4.2.4 的 1B 参数、100B tokens 留出对照未改。Fig. 8 右图改注为中等稀疏度、D=8B，官方 `moe_8.png` 两版哈希相同；不是新试验。只定点回读了[已采用的 v1 结论](../../08/README.md#predictable-scale-part-i)，它没有采用 0.07%，也未称网格结果是全局证明。[Ch28 多尺度 pilot 与超参迁移](../../../../../books/part-04-training-system/28-pretraining.md#scaling-law-pilot-也是有预算的实验调度)实际已要求留出、误差与失配回退，本次没有受影响的书稿命题。

本回执仅供同步六项，不代签全天或此前待项；未改日报、发现记录或 Books。

## 三项 New 候选的独立复核

本次只核 #761、#782、#1059 三个精确 v1。**窗口均通过。** 回读 [03-11 原榜](https://web.archive.org/web/20250311043309id_/https://arxiv.org/list/cs/new) 的原始响应缓存，三项均在 New 段且精确 HTML 链接为 v1。原摘要页记录的提交按上述顺序为 2025-03-10 08:07:17Z、08:51:32Z、17:59:03Z（纽约 04:07:17、04:51:32、13:59:03 EDT）；最后一项也在周一 14:00 截止之前。按[历史公告与发号规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，最早界为北京时间 03-11 08:00；实取 [#761](https://api.datacite.org/dois/10.48550/arXiv.2503.07027)、[#782](https://api.datacite.org/dois/10.48550/arXiv.2503.07067)、[#1059](https://api.datacite.org/dois/10.48550/arXiv.2503.07605) 三个同题 DOI 均为 `arxiv.content` / `findable`，`registered` 分别是 03-11 04:12:29Z、04:13:28Z、04:26:40Z，对应北京时间 12:12:29、12:13:28、12:26:40 的上界。各区间均落本窗，不把提交、登记或快照时刻写成实际公告时刻，也不借社区索引定日。

- **#761 EasyControl：必要证据窄通过，Ch24 已有覆盖。** [v1 §§3.1–3.4、Appendix D / Alg. 1](https://arxiv.org/html/2503.07027v1#S3)给条件支路加 LoRA，§3.2.1 式(8)阻止条件 query 读动态文字与 noisy image，Alg. 1 则首步按条件建 K/V，之后当前步动态 query 仍读取缓存并更新 latent；不等旧双向图无损加 cache。§3.2.2 式(10)按印式 `or` 又放行条件 query 读去噪 token，与式(8)及 Alg. 1 的 no-feedback 依赖不一致；可记阻止条件组直接互读的设计意图，不从该式补写可执行多条件掩码或保证其精确性。Table 1 的双条件 29.9s/18.3s 抄对，表注和 §4.1 的 25 步与 §4.3.2 单 A100 的 20 步冲突；主稿已保留，不认定哪套步数或据此报外推倍率。§H 的冲突条件重叠及高分辨率控制退化仍在。[Ch24 Cache、rollback 与 exactness](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cacherollback-与-exactness)实文已有首步物化静态条件、动态逐步读取，也明确切断条件反馈可能误伤必要交互、需适配和回归；这两个论点都不是因主题相似才判已有覆盖。
- **#782 DistiLLM-2：核心差额与「仅报告」通过；主稿刷新时点须订正。** [v1 §§2.2、3.1–3.3 / Alg. 1、§5、Appendix D.1/Table 9](https://arxiv.org/html/2503.07067v1#S3)将 teacher 轨迹给 SKL、student 轨迹给 SRKL，比较各自已访问前缀上的 token 条件分布，调整 skew 及 SRKL 权重，不把 student 序列固定为 DPO 式负例。§3.2 的混合轨迹没胜过 forward 支路的纯 teacher 条件。Table 9 的 GPT-2 / Dolly ROUGE-L 为逐更新采样 26.37、batched on-policy 26.20、离线 26.13；**「批中刷新」改为「每个 epoch 开始前，以此前 student checkpoint 批量采样，本轮复用」**（Alg. 1 第 3–9 行），不等每个 mini-batch 刷新。三数不证等算力或普遍等效。[Ch28 Prefix Provenance 与 KL Direction](../../../../../books/part-04-training-system/28-pretraining.md#distillation-要分开-prefix-provenance-与-kl-direction)和 [Ch29 Teacher/Student 混合 Occupancy](../../../../../books/part-04-training-system/29-sft.md#teacherstudent-混合-occupancy-是离线与纯-on-policy-之间的分支)已分轨迹来源、KL 方向及评分/采样开销，不把特定 α/β 配方写成默认。
- **#1059 SEAP：必要证据通过，仅报告。** [v1 §§2.2–2.6、Tables 1–3、Appendices A.1/B.2](https://arxiv.org/html/2503.07605v1#S2)先按任务校准统计和权重范数定分，再对 dense MLP 通道或 attention head 结构化裁剪；按任务选 mask 与在多任务间聚合评分的统一 mask 是两种路径，不是逐 token 选 MoE experts。Llama-2-7B、50% 裁剪、FLAP 打分下，任务特定 / SEAP-gen / FLAP 均分 55.73 / 54.71 / 46.82；不是对原 dense 的提升。A.1 的校准来自任务训练数据，包含正确答案；B.2 的单层任务分类器另需训练，不能由分类实验声称端到端 Serving 已验。Table 2 实测的是 SEAP-gen，且 20% 和 50% 都慢于 FLAP，不转成任务 mask 运行时收益。[Ch21 Router](../../../../../books/part-02-model/21-moe.md#router-的-tensor-shape)实文是逐 token 选已有 expert，[Ch54 逻辑表示与驻留](../../../../../books/part-05-inference-system/54-gpu-memory.md#先分清逻辑表示与真正驻留的对象)按真实物化/消费者记账；已知任务的剪枝证据不改这两处，也不提供未知任务或变体切换的部署规则。

只复核以上三项，无 Books 写入或实现复现；未重开早批、扫描其他来源或签整日。

## EB-Cache 与 RePO 的独立标准复核

**两项窗口与范围通过。** 在 [03-11 原榜](https://web.archive.org/web/20250311043309id_/https://arxiv.org/list/cs/new) 原始响应缓存只定位 New #810/#961，均直链精确 v1。[EB-Cache](https://arxiv.org/abs/2503.07120v1)和 [RePO](https://arxiv.org/abs/2503.07426v1)的 v1 提交分别为 03-10 09:49:18Z、15:11:07Z，均在周一 14:00 EDT 截止前，按当时时程最早为北京时间 03-11 08:00。实取 [EB-Cache DOI](https://api.datacite.org/dois/10.48550/arXiv.2503.07120)与 [RePO DOI](https://api.datacite.org/dois/10.48550/arXiv.2503.07426)：基础 ID 相符，均为 `arxiv.content` / `findable`，`registered` 是 03-11 04:14:52Z 与 04:22:20Z（北京时间 12:14:52 与 12:22:20），只作上界；DOI 当前标题已更新，不用来验证 v1 正文。两个区间都在 2025-03-11 当窗，不填造公告时刻或回填后续版本。标准层分别核近似去噪缓存与离线偏好目标，两项 2+2+2 的范围成立。

- **#810 EB-Cache v1：必要证据通过，仅报告。** [§§3–4、Alg. 1](https://arxiv.org/html/2503.07120v1#S4.SS1)用预测噪声缩放与近似复用共同改变轨迹，从 1,000 条样本预计算逐步表，在 attention+MLP、仅 attention 与全算间选；复用的是常规计算步保存的模块输出，不是条件 K/V，也不是每请求在线测误差。式(7)和 Alg. 1 比的是全算预测 L2 范数与缩放后缓存候选预测 L2 范数的差，不是 L2 向量误差；例如 `u=-v` 且非零时两范数相同、向量误差仍为 `2||u||`。§4.2 的余弦观察支持为何先试复用 attention，不把这个范数门变成轨迹误差保证。[Table 1](https://arxiv.org/html/2503.07120v1#S4.T1)的 DiT-XL/2、ImageNet 256²、DDPM、CFG=1.5 匹配 NFE 对照：50 NFE 的 FID 3.69→3.06、IS 220.05→216.89；250 NFE 的 FID 均为 2.27，sFID 4.62→4.91。§5.2 有仅缩放的局部 FID 3.39，不能据此给两因素各分独立收益；§5.3 的阈值/缩放扫描也不是通用默认。预计算、缓存驻留、全算刷新及换配置回归仍计费，不把 50,000 图的摊销当线上。实读 [Ch24 的轨迹误差段](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cache-误差是沿生成轨迹演化的状态)已有校准身份、状态随轨迹改变及全重算回退；这份范数启发式不新增书稿采用规则。
- **#961 RePO v1：必要证据通过，仅报告。** [§§3.1–3.4 式(7)–(12)、Fig. 4](https://arxiv.org/html/2503.07426v1#S3)按各自长度平均 chosen/rejected log-prob 后做相减，`max(0, gamma - M)` 令 `M > gamma` 的 pair 不再贡献该项损失梯度；仍要前向得分，不是提前静态删样或保证省训练算力。对固定 `M` 与 `gamma`，[Appendix B.1](https://arxiv.org/html/2503.07426v1#A2.SS1)支持 `s=sigmoid(beta*(gamma-M))` 离阈值趋于硬权重；在 `M=gamma` 恒为 `1/2`，hinge 在此本就只有次梯度。未除 `beta` 时式(11)的系数 `beta*s` 在 `M<gamma` 发散，单 pair 的非零 `grad M` 一般不收敛到式(12)，也不能靠 Adam 的尺度解释得到原梯度式(23)或优化轨迹等价。§4 的凸包是标量有界区间，不是网络参数最优性。[Table 1](https://arxiv.org/html/2503.07426v1#S5.T1)核 Mistral-7B 的 AE2 长度控制胜率 SimPO 30.2→RePO 30.4，Gemma2-9B 的 AE2 raw 66.6 低于 DPO 66.9；实际回读 Fig. 4，两模型训练 margin 增大时长度控制胜率可反降。实读 [Ch34 相对 Margin 与两侧更新](../../../../../books/part-04-training-system/34-dpo.md#相对-margin输出锚与两侧更新不是同一件事)已区分目标间隔、梯度作用与真实回归；只保留离线 hinge 分支的选参、pair 得分和评价成本，不采用未归一极限或把此目标定为默认。

本节只复核这两项，不涉及其他候选/来源、Books 写入、实现复现或整日验收。

## 来源末项与 arXiv 主题抽核交接

独立非作者，2026-12-02T15:30+08:00；只对北京时间 2025-03-11 窗口。上节 EB-Cache/RePO 的独立证据与「仅报告」已经落盘，§3/4 的采用命题无变化，直接复用；日报 §1/6 的「前 18 项／末两项待签」是待作者同步的旧文字，不是证据缺口。本文不代作者填 §2–6。

### 来源可结与外部边界

- **Seed 论文目录和博客已读过窗，不再是普通待查。** 原站 [论文页](https://seed.bytedance.com/en/public_papers) 仅给首屏，但其公开页面脚本调用 `/api/get_article_list_v2`，按 `publish_year=2025&order_desc=false` 用返回的 `next_page_token` 继续。实取论文 [offset 0](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&order_desc=false&page_token=0&count=20) 和 [offset 20](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&order_desc=false&page_token=20&count=20)，使用前端同样的公开 `x-tt-locale: US`；返回 19、15 条，后者日期单调至 04-02，原毫秒字段转北京时间后近窗是 03-10 Seedream 2.0 → 03-14 ClassDiffusion 等，停止于 offset 20，不取下一页 40。[博客接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&order_desc=false&page_token=0&count=20)用同样参数取首批，带/不带该地域头都实返 17 条，日期分别至 05-19/05-13；近窗同为 [03-10 COMET 公告](https://seed.bytedance.com/en/blog/comet-has-been-deployed-in-large-scale-clusters-saving-millions-of-gpu-hours-moe-communication-optimization-technology-comet-is-now-open-source) → [03-12 Seedream 2.0 正式博客](https://seed.bytedance.com/en/blog/doubao-text-to-image-technical-report-released-full-disclosure-of-data-processing-pre-training-and-rlhf-workflow)。这些目录无标 03-11 的新增卡；不冲销已经独立确认的 [03-11 项目技术页](https://seed.bytedance.com/en/seedream2_0)，也不把目录标签当正文公告。[03-05 至 03-18 旧路径 CDX](https://web.archive.org/cdx/search/cdx?url=seed.bytedance.com%2Fen%2F%2A&from=20250305&to=20250318&filter=statuscode%3A200&collapse=urlkey&fl=timestamp%2Coriginal&output=json) 的实际响应为 `[]`，故为现有可查目录切片，不称存档或全渠道无遗漏。
- **Seed GitHub 是不同切片。** [组织建仓查询 03-05 至 03-18](https://api.github.com/search/repositories?q=org%3AByteDance-Seed+created%3A2025-03-05..2025-03-18&per_page=100)返回 `0`、非不完整；[03-12 之前查询](https://api.github.com/search/repositories?q=org%3AByteDance-Seed+created%3A%3C2025-03-12&per_page=100)返回 6 仓。逐打开其公开 Releases：VideoWorld、ShadowKV、Agent-R、FlexPrefill、decoupleQ、SDP4Bit 均明确无 release。停止于这六仓，不扫普通 commits。另查 03-10 博客的具名外部 [bytedance/flux](https://github.com/bytedance/flux)，公共 API 的 Releases 和北京时间 03-11 commits 请求均返回 403 rate limit；已核的博客公告日期在窗外，不把该失败写成 Flux 零事件，也不因此把论文和博客切片仍挂「待查」。如该仓子切片必须保留，只以带日期的原始 Flux release 或可用的同一历史切片重开。
- **Google Pubs 与 DeepSeek：复算已有记录，不扩源。** 重新解包 [Google 窗前](https://web.archive.org/web/20250305195617id_/https://research.google/pubs/)／[窗后](https://web.archive.org/web/20250312163842id_/https://research.google/pubs/)缓存，唯一目录链接确为 15/15，交集 2、后差集 13，不等 13 篇新发；其中 SSDTrain/YETI/Sufficient Context 沿原有定点。另核易误入的 Beyond the Phone（手机与 VR 交互 UI）、PreFix（通用堆对象布局，不是大模型状态）和 SMaCk（通用处理器安全，当前目录不支持 LLM 系统特定纠错；不下钻利用细节），不新增候选。重新解析 DeepSeek 七份作者 Releases 原响应，5 仓空、DeepEP 1 条、DeepGEMM 10 条，已返回的 `published_at` 转北京时间无 03-11；该结论仅验证落盘响应，不能代替七仓所有历史或组织级范围。
- **剩余外部保留。** 复用上文 Meta Blog 已核、FAIR 近窗出版目录未恢复；Z.ai、百度 ERNIE、MiniMax 按 DISCOVERY 的同期目录缺失和公共 API 限制分别隔离，只以同期官方目录/具名一手技术事件重开，不重复查询同一限流入口。混元维持用户停查，不访问、不计零。未改变 OpenAI、Anthropic、Qwen、Moonshot、MiMo 等既有边界。

### arXiv 具名准入复核与作者接续

从当窗 [CS 原榜](https://web.archive.org/web/20250311043309id_/https://arxiv.org/list/cs/new) 的 DISCOVERY 九条具名停点读完整题摘，并按能改变处置的段/表定点验证；仅再对 `cs.AR/DC/OS/PF/PL/IR/MA` 中公开题名作 GPU/调度及 RAG/多 Agent 两组有界补检，回读下述确切榜位。不是按关键词入选，不把 1,883 榜位变成待审队列。下列是**非作者的正向准入意见和必要定位**，不代写候选表、完整作者审阅或 Books 处置；New 是原榜的 arXiv 公告，Replacement 只留着受影响版本差额。

| 榜位 | 可保留的机制或反证，及作者下一步 |
| --- | --- |
| #496 [QuantCache v1](https://arxiv.org/html/2503.06545v1#S3)；#700 [HTG v1](https://arxiv.org/html/2503.06930v1#S4) | 都建议推进，非同一家族。QuantCache §4.3/Table 3 是 Open-Sora 1.2 的 HLC→加 AIGQ→加 SRAP 累加消融，6.72× 只属完整组合，成像/背景指标有损；核分支决策与真实计时，不当单项或可加速率。HTG §§4.1–4.3/Table 5 是相邻步共用 shift、跨组聚合 scale 后折入 AdaLN/偏置，核组切换状态与 FP32 反侧，不是复用 latent 或以 W4A8 元数据自证内核速度。 |
| #265 [X2I v1](https://arxiv.org/html/2503.06134v1#S3)；#995 [V2Flow v1](https://arxiv.org/html/2503.07493v1#S2) | 均建议推进。X2I §§3.3–3.4/Table 3 的增量是融合多层 MLLM hidden 与对齐 DiT attention **输出**的读口，核层/损失消融及受限训练数据，不把综合保持率当每模态无损。V2Flow §§2.2–2.4/Tables 1、3 把软分布投影到冻结文本词表空间，再量化为另一个视觉 codebook；LLM 仍实际增添视觉 token，答题/生成与重建也不是同一验收。 |
| #955 [AR-Diffusion v1](https://arxiv.org/html/2503.07418v1#S3)；#1007 [PointVLA v1](https://arxiv.org/html/2503.07511v1#S3) | 均建议推进。前者 §§3.2–3.4/Table 3 需保按帧单调噪声、FoPP 条件采样与推理异步调度的分工；去 FoPP 后 FID 反而降低、FVD 变差，不由训练条件抽样推出全组合无条件均匀。后者 §§3.3/4.1/4.4 的实物/照片反侧与 skip-block 定点注入有差额：原 action expert 冻结，但注入块和 VLM 仍有训练，单件实物/照片不能替安全验收。 |
| #337 [CAREVL v1](https://arxiv.org/pdf/2503.06260v1)；#752 [ProjectEval v1](https://arxiv.org/html/2503.07010v1#S3) | 均建议推进。CAREVL 精确 PDF §§3/4.5/6：caption 辅助票只先筛高信心，低信心再生成与成对选择；Table 3 为累加移除且 tie/推理反侧保留，不当人工真值。ProjectEval §§3.3/4.2/5.2 的实际增量是同一项目中结构/相似度改善不等执行通过，GPT-4o 的直接 vs 级联有反例。模型自己填入其代码所需参数、链式测试阻塞改变分母，不授独立因果诊断，不运行生成代码。 |
| #453 [HuixiangDou2 v1](https://arxiv.org/html/2503.06474v1#S6)；#966 [Eva v1](https://arxiv.org/html/2503.07437v1#S6) | 两条补检建议加入作者队列。#453 §§6.2–6.3/Tables 6–7 对向量/图双层检索 vs 逻辑检索、检查输入证据 vs 检查结果给了可影响验证位置的同域反侧；单领域 Qwen 实验、不采因果 mask 保证答案正确；作者仓已迁名，不拿现页回填 v1。#966 §§2.3/4.5/6.2/6.5 直接混合 ML batch jobs，完全/局部重排根据迁移费和实例成本择优；EC2 120-job 物理约省 15%，不能借 42% 模拟值替代或保证 LLM serving。 |
| #1271 [UniRAG v3](https://arxiv.org/html/2405.10311v3#S5.SS4)；#1447 [SmartRAG v2](https://arxiv.org/html/2410.18141v2#S4.SS5) | 两条具名 Replacement 有实质差额。#1271 v2 没有 v3 Table 8 的 retrieved vs ground-truth FID 分账，Fashion200k 子条件方向并不一致，不作复制率或版权证明。#1447 v1 附录 B.3 已有 TriviaQA 迁移；v2 §4.5/Table 6 增 2WikiMultiHopQA、MuSiQue 及按可回答性拆检索率，不能重报 v1 策略或把检索率当校准/整链成本；按受影响证据审，不重评分。 |

- **#1786 ToolFuzz v2 排除为非实质修订。** [原历史](https://arxiv.org/abs/2503.04479v2)的 v2 提交是周一 03-10 13:01:58Z，与当窗 Replacement 一致；v3 是周二提交，不用作本次证据。对精确 v1/v2 的 HTML 实际比较，摘要、§§1–6 正文（含评价和表）、参考文献及图对象文件名/alt 一致，所比较的防御性工具文档验收结论无差额。不重报旧家族，不做测试生成、漏洞复现或攻击相关细节。
- **其他分层代表排除，非全量。** 全题摘核 #129 [地学 Agent](https://arxiv.org/abs/2503.05854v1) 是 PANGAEA 专用工作流，属暂停的科学应用；#289 [资源优化](https://arxiv.org/abs/2503.06167v1) 有一般分布式收敛/可行性结果，但所述对象不是 ML 工作负载、GPU/模型状态或相关执行约束；#426 [G-CRS](https://arxiv.org/abs/2503.06430v1) 的 GNN+PageRank 是用户/商品图推荐与任务指标，不是可迁移的检索控制新证据；#624 [AutoMisty](https://arxiv.org/abs/2503.06791v1) 是特定机器人 API 的任务分派/反思/人工反馈封装，未见模型动作表示或新执行可靠性机制；#1346 [GPU 用量稿](https://arxiv.org/abs/2408.10143v2) 当前精确题摘的指标和优化用于科学代理负载，没有所需大模型执行证据或具名纠错，不为排除额外遍历历史。分层样本还复用首批两条及旧 Replacement 排除，不推断全分类无漏项。

**主线程待办。** 同步 Seed 可查切片与仍须隔离的来源，更新旧「前 18 项/EB、RePO 待签」；作者对上表 10 个 New 与 2 个 Replacement 出必要证据、分数和实际 Books 判断，再交独立复核。其余四主题只需作者提供实际查询边界/停止和最后有歧义项或抽检分层，不另外逐篇扫宽榜。本次校验器 V3 通过仅为格式。仍有可执行作者工作，不签整日。

## 四项 New 的正式证据与 Books 副读

独立非作者只核 §3/4 本批落稿，复用上节已核北京时间 2025-03-11 原榜 New #496/#700/#265/#995、精确 v1 身份与准入，不做第二遍来源筛选。四项 2+2+2 的标准证据与「仅报告」均通过；以下仅限具体采用命题，不复现实现或签整日。

- **#496 QuantCache。** [v1 §§3.2–3.3、4.1/4.3、Table 3](https://arxiv.org/html/2503.06545v1#S3.SS2)区分跨步 HLC 刷新、离线层敏感度分配权重精度/逐步激活精度与 SRAP 步内绕过。式(5–6)的大差量走较短刷新间隔；式(8)把较大「冗余」分到低激活位宽，统一优化段又在短、长间隔两侧都印成更低位宽，不能把它们当同方向的可执行策略；候选评分若要当前特征也不能据文字推断全算成本一定省掉。Open-Sora 1.2、100 步、单 A800-80GB/CUDA 12.1 的 4.12×→6.33×→6.72× 是累加消融，成像 59.37→55.64、背景一致性 98.10→96.19，均与日报相符。[Ch24 轨迹误差](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cache-误差是沿生成轨迹演化的状态)现文已把一个近似的输出作为另一个复用的输入，要求刷新/回退；不引入该 v1 阈值，也不外推联合时间为单项收益或服务 SLO。
- **#700 HTG。** [v1 §§4.1–4.3 式(5)、(7–11)、Alg. 2](https://arxiv.org/html/2503.06930v1#S4)按连续时步分组共用 shift，各层跨全程聚合 scale 后只存一份重标定权重；式(8)的浮点等价依赖补回 `z_g W`，不等离散量化无损。AdaLN/linear 偏置及 attention 反量化位置的折叠不免组界状态。§4.2 的措辞不能盖过 §4.3/Alg. 2 的校准输入；不称每个线上样本重新估计权重 scale。[§5.4/Table 5](https://arxiv.org/html/2503.06930v1#S5.SS4)的 DiT-XL/2、W4A8、256²、100 步 DDPM：基线/shift/scale/联合 FID 29.65/18.90/7.52/6.73，FP 为 5.02。[Ch49 跨步校准](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准深度必须覆盖共享权重实际被调用的次数)已有共享静态权重与时步状态分责、实际低位执行另验；不加固定组数或通用性能规则。
- **#265 X2I。** [v1 §§3.3–3.5、4.1/4.6、Table 3](https://arxiv.org/html/2503.06134v1#S3.SS3)对齐的是内部 attention 输出 `x_A/c_A`，不是 attention 权重或最终去噪输出；纯文字输入学基础对齐，LightControl 加参考图是另一路。Qwen2.5-VL 的 Multilingual-General 对照中 A1 95.40%、A29-CNN 99.11% 同时变抽层和聚合，PR 是几个生成指标对 teacher 的汇总，不是像素保真或旧理解能力保留率；整 block 的 45.65% 也只约束该蒸馏位置对照。§4.1 的 8 A100/24K 步/global batch 6 成立，§17 仍有精细编辑反侧。实际 [Ch23 表示责任](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#统一-visual-tokenizer-也可以拆分表示责任)已有语义 encoder、生成消费者和像素读出分别验收；现有实验不支持新增通用对齐点。
- **#995 V2Flow。** [v1 §§2.2–2.4、Tables 1/3](https://arxiv.org/html/2503.07493v1#S2.SS2)的软权重先混合冻结文本 embedding，再最近邻量化到另行训练的视觉码本；新增视觉 ID 及码本初始化属于生成模型适配，推理用已扩词表 AR 出码，另由 masked rectified-flow decoder 分组重建。建议把主稿「生成时……另增加视觉 ID」收清为「训练时先扩表，推理时自回归出码」，不影响当前处置。512² 的 PSNR 23.28 < IBQ 23.33、LPIPS 0.22 < 0.23 是不同方向的反侧；256² Rectified Flow 加/不加 CFG 的 22.37/21.44 属重建消融，不隔离文本几何本身，更不等同生成或理解验收。实际 [Ch23 表示责任](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#统一-visual-tokenizer-也可以拆分表示责任)和前部码本段已分连续表示、视觉 ID 与解码器，不用重建局部得分新增通用词表方案。

仅本批四项；主稿和 Books 未改，余八项、来源与日级验收不由此节签收。

## 第 25～28 项正式证据与 Books 副读

独立非作者复用上面的 New #955/#1007/#337/#752 日期与准入，只核日报 §3/4 的标准证据和实际书章。四项 2+2+2 的采用命题与 Books 处置通过；ProjectEval 有一处节点名订正。

- **#955 AR-Diffusion，Ch24 仅报告。** [v1 §§3.2–3.4、§4.4/Table 3](https://arxiv.org/html/2503.07418v1#S3.SS2)区分帧序噪声非降、FoPP 固定一个抽中的帧时刻再条件采样，以及 AD 推进推理时钟。§3.4 的两端是 `s=0` 同步去噪、`s=T` 自回归，中间调节邻帧噪声时间差；Alg. 1 的印式不当作可运行配方。Sky-Timelapse、8 A800、无微调的表中，去 FoPP 使 FID `12.2→11.0`、FVD `62.8→101.0`，画质代理和时间端点反向。Ch24 现文已分活跃窗的位置噪声、可更新区域和 clean 提交；不因这项单域消融新增固定间隔、均匀联合分布或跨任务规则。
- **#1007 PointVLA，Ch26 仅报告。** [v1 §§3.3、4.1、4.4/Fig. 7](https://arxiv.org/html/2503.07511v1#S3.SS3)先在特定 DexVLA 折衣任务探测跳块敏感性，再加入五个可训练的 3D 注入块；原 action expert 冻结但最终 embodiment 输出层例外，§4.1 的 VLM 也可训练，采用 DexVLA stage-1 初始化和 stage-2 微调。摘要的免重训不能写成零训练。双臂 UR5e 传送带将一件洗涤剂换为屏幕照片，RGB 基线尝试抓取，PointVLA 在此例未尝试；未隔离全部因素，也未证明未知场景安全。[Ch26 感知与本体接口](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#感知与本体接口先取得证据再交给动作消费者)已分观测、动作消费者与独立闭环验收，不追加部署配方。
- **#337 CaReVL，Ch32/34 仅报告。** [v1 PDF §§3.2–3.6、4.4–4.5/Tables 2–3](https://arxiv.org/pdf/2503.06260v1#page=3)的 caption 辅助 LLM 票须达到阈值且与强 LVLM 一致才保留原判断/解释作 SFT；低信心用 SFT 模型重采样，低票仍取原 LVLM 标签，达到阈值但与其冲突才改用多数票，另一评估器的多维分和重标后的正确性共同构造 DPO 对。Qwen2-VL-7B 的 Overall Accuracy `67.8→54.9→54.3→49.8` 为逐项累加删除，推理改善有限、含 tie 的设置表现下降；不批准人类真值或净省。Ch32/34 的代理标签、分组覆盖、选对与独立任务回归不变；正文宜把「caption 辅助 reward 模型投票」写清为「看 caption 的辅助 LLM 投票」，避免与训练产出的 reward model 混同。
- **#752 ProjectEval，Ch66 已有覆盖。** [v1 §§3.3、4.2、5.2/Tables 4–5](https://arxiv.org/html/2503.07010v1#S5.SS2)的 GPT-4o Level 1 级联/直接代码相似分别 `36.37/35.18`，标为 Pass@5 的执行指标却是 `8.52/16.06`。284 项含启动检查，链式失败阻断后续测试，同模型还填写它所生成代码的测试参数；不能转译为 20 个项目整体通过率或独立验收。[Ch66 可执行证据](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从答案评分到可执行证据)已区分代理得分、产物行为与 verifier 的适用范围。§3 的 stable ID 请按 ROADMAP 写 `PLATFORM-EVALUATION-SYSTEM`，不是 `PLATFORM-EVALUATION`，无需改书。

## 第 29～32 项正式证据与 Books 副读

独立非作者复用 New #453/#966 和 Replacement #1271/#1447 的原榜准入；前两项标准证据与 2+2+2 通过，后两项只验受影响差额、不重评分。四项均仅报告，不改 Books。

- **#453 HuixiangDou2。** [v1 §§6.2–7/Tables 6–7](https://arxiv.org/html/2503.06474v1#S6.SS2)的双层模糊检索与 Logic Form 是两路；Query decomposition 或验证失败有 fuzzy fallback。固定 Logic Form，SeedBench QA-1 准确率是 pre-check `0.75`、post-check `0.72`，二者观察不同：能否回答的上下文 vs 问题、上下文和生成答复；`0.77` 是两路完美验证器反事实，不是部署实测。不能据因果遮罩或输入充分性宣布输出正确。[Ch76 检索状态](../../../../../books/part-07-agent/76-rag.md#evidence-access-rightcost-与-sufficiency-是联合检索状态)已有 evidence sufficiency 与拒答/升级，终局验收仍保留。
- **#966 Eva。** [v1 §4.5 Eq. 1、§§6.1–6.5/Table 10](https://arxiv.org/html/2503.07437v1#S4.SS5)是比较全量 vs 局部重配置在估计存续期内的增量节省与增量迁移费，未来存续时间不是可观测量；用到达/完成事件以及触发率近似。120 个合成批任务的实际 EC2 运行，Eva/No-Packing/Stratus 费用为 `$452.40/$536.07/$533.62`，迁移 `1.23/0/0.02` 次每 task；与 42% 仿真不合并，高迁移延迟下只做全量重配置反而更贵。Ch63 已明确重新放置要分别计 checkpoint、传输、warmup 和停止时间；不将该批任务估计器提升为通用规则或 Serving SLO 证据。
- **#1271 UniRAG v3。** [v2](https://arxiv.org/html/2405.10311v2#S5.SS2)已给检索作为生成条件和 retrieval-only 基线；[v3 §5.4/Table 8](https://arxiv.org/html/2405.10311v3#S5.SS4)新增对同批生成的两种 FID 参照。LaVIT 单检索示例下 MSCOCO 两组均向 retrieved 参照增大，Fashion200k 的 CLIP-SF `36.80→37.13`，BLIP-FF 却 `36.68→36.34`，不采正文统一方向或显著性断言。Ch24 已分整体质量与逐样本复制、来源风险；距离表不改其边界，非不复制、许可或隐私证明。
- **#1447 SmartRAG v2。** [v1 附录 B.3](https://arxiv.org/html/2410.18141v1#A2.SS3)已有 TriviaQA 三类可回答性比较的方向和旧 EM/F1，并未在 Table 8 给三组数值。[v2 §4.5/Table 6](https://arxiv.org/html/2410.18141v2#S4.SS5)新给阈值 0.5 下 `10.59%/42.59%/29.04%`，并新增 Flan-T5-large 在 2WikiMultiHopQA、MuSiQue 的 SFT RAG→SmartRAG EM `23.08→23.55`、`3.27→4.84`。按检索前后答题结果分层不等运行时已知可回答性，比例不替校准、取证资格或完整成本。[Ch76 路由](../../../../../books/part-07-agent/76-rag.md#retrieval-router-选择的是检索系统而不只是文档)已有动作集合、目的数据、权限、代价与回退，不引入生产阈值。

## 日级复核：候选已齐，待核实际筛选停点

- **候选与 Books 已收齐。** 逐批复用前 20 项的正式回执、其后 4 项以及上面 8 项，不把准入意见当证据。实核日报 §3/4 各 32 个唯一身份，集合一致：23 个原榜 New、6 个 Replacement、3 个机构事件（OpenAI 发布、Seedream 项目页、QwQ tokenizer 修订）。其中原榜 #1576 无版本化 HTML 链接，只以同题 Replacement 和上节精确 v2 历史绑定。6 项「已有覆盖」的实际章与 stable ID 对上 ROADMAP，其余 26 项「仅报告」；未发现需写 Books 或要补 POST 的采用项。回读确认 ProjectEval 的节点名已修，ResMoE 的专家集合、CoLM 的总显存、Othello 的 10 步短前缀、DistiLLM-2 的 epoch 前采样均已在主稿收窄。CaReVL 辅助 LLM 的命名和 V2Flow 训练扩表／推理出码的区分可同步文字，不重开证据。V3 校验通过，只证明格式一致性。
- **机构范围可收口，外部缺口分开保留。** 复用上面的实际入口与停止范围：OpenAI RSS/Research、Anthropic 三目录、Google/DeepMind 具名和目录差集、Qwen 官博和版本、DeepSeek 具名仓、Moonshot 博客和仓、Seed 三类切片已分别有处置；MiMo 由首条研究线的日期判不适用。FAIR 缺近窗出版目录；Z.ai、ERNIE、MiniMax 缺同期目录及可用提交切片，Flux 只缺具名仓窗口回执；按带日一手原件或该源历史切片分别重开，不充当零命中、采纳证据或无遗漏保证。混元停查，不以缺口触发访问；未用 Catchup。
- **尚不签整日。** 已核常用原榜、分层排除与具名队列的实际结果；[发现记录](DISCOVERY.md#下一批具名线索)尚把其余四组标题、含糊摘要与抽检写成未完成。作者需落实际四组查询的分类/同义表达、New/Cross/Replacement 切片与末端、最后歧义/代表排除及停止依据，并同步日报 §2/5。收到后仅定点对该停点和边界例，不重新跑日期窗、32 项证据或宽榜。主稿 §6 的旧批次统计也由作者同步，当前不能写日级通过。

## 四组主题补检的七个席位：独立准入

只核作者补检交来的 #22/#151/#351/#583 和 #231/#571/#509。由已核哈希的 [北京时间 2025-03-11 官方 CS 原榜回放](https://web.archive.org/web/20250311043309id_/https://arxiv.org/list/cs/new)按席位重取七个完整题摘；均在 New #1–1062，精确链接为 v1。前 32 项是上一停点，不是收口上限。本轮未复跑四个查询组、未累加交叉切片，也未验其余席位。

### 四项拟入选

| 席位 | 独立准入与最低后续证据 |
| --- | --- |
| #22 [What Are They Filtering Out? v1](https://arxiv.org/html/2503.05721v1#S4.SS2) | **2+2+2=6，通过；数据安全副作用仅定点核。** 不因标题叫 Survey 排除：§4 在同一英语 Common Crawl 取样上实际比较七种过滤策略，把被移除的链接人物提及按组统计；规则和毒性分类过滤的女性提及移除率相对更高，质量筛选又留下大量其他策略所标记的内容。Ch27 的选择不能只看总体留存或质量分。后续只核样本、实体链接与分组代理、句/文档及过滤分母；不把提及差额当人群真实分布或模型输出公平。§4.2 正文对 Wikipedia 质量筛说残留 93.5%，Table 4 印 90.5%，不选一个当精确收益。[v1 历史](https://arxiv.org/abs/2503.05721v1)的 02-17 是提交；[arXiv DataCite](https://api.datacite.org/dois/10.48550/arXiv.2503.05721)的 `findable` 登记为 03-11 03:40:57Z，与本窗 New 回放一致，不把登记当公告时刻。 |
| #151 [IDEA Prune v1](https://arxiv.org/html/2503.05920v1#S3.SS1) | **2+3+2=7，通过；深入仅限预训练、裁剪、恢复的交接。** 以一个余弦时钟跨三阶段，逐步结构化缩 FFN 宽度，而非每相位重启 warm-up。[§5.1/Table 2](https://arxiv.org/html/2503.05920v1#S5.SS1)把中间/末端 checkpoint 与继续/重启 schedule 交叉比较；应成对保留 LR 历史和检查点，不把较好来源 checkpoint 当必然更好的剪后模型。§4.2 同总 token 的直接训练对照及扩模段多付的算力须保留；不签通用总成本收益，也不将 2.8B→1.3B 当结构比例默认。定位 Ch28。 |
| #351 [Localization Heads v1](https://arxiv.org/html/2503.06287v1#S4.SS2) | **2+1+2=5，通过，标准。** 先用视觉注意总量门和空间熵，在 1,000 个 RefCOCO 训练样本上按频率定少数固定 head，再把冻结 LVLM 的注意图汇合为框/掩码；§6.3/Tables 4–5 有单一条件、逐样本 greedy 与多加 head 的反侧。支持短读出替代专训定位头的受限选择，不是三头独立前向、可以删除其余 head、或已干预模型证明生成因果。无参数微调不等无数据选择或验证。定位 Ch23，因果证据边界对照 Ch5。 |
| #583 [Alignment for Efficient Tool Calling v1](https://arxiv.org/html/2503.06708v1#S4.SS2) | **2+2+2=6，通过，标准。** 将多次采样的一致性与按真值统计的正确率分为两种边界代理；隐式 SFT 把触发偏好写进动作标签、换偏好要另训，显式 SFT 学输出分数、推理调阈值但另有生成开销。应核 §5/Tables 1、Figs. 3–4 在计算器、TriviaQA 和 MATH 三路的正确率/调用率/效用和计时，而非取一个固定惩罚或把自信当概率校准、工具许可或真实账单。定位 Ch78。 |

### 三个原拟排除席位

- **#231 [A Survey on Post-training v1](https://arxiv.org/abs/2503.06072v1)：维持排除。** 题摘的新增是五范式、数据/方法分类和研究议程；未定位 #22 那样的独立同口径实验、失效条件或可修正具体工程判断的证据。留综述线索，不入候选。
- **#571 [UniGenX v1](https://arxiv.org/abs/2503.06687v1)：维持排除。** 完整题摘的验证只在材料与小分子科学任务，尚无本范围的通用多模态、语言基础模型或系统执行证据；不否定其学科内贡献，不延伸其他应用。
- **#509 [CogGRAG v1](https://arxiv.org/html/2503.06567v1#S4.SS2)：改判窄准入，2+1+2=5，标准。** 不以拆解、检索、自验证三段本身准入；§4.2 还把跨子问题关系组成子图，与局部实体/三元组线索一起用于已有 KG 邻居三元组的相似度过滤，最终保留的三元组实际供推理消费。已看原 [Fig. 4](https://arxiv.org/html/2503.06567v1/ablation.png)：§5.5 只去全局线索的 `-ng`（保留局部检索）在 HotpotQA、CWQ、WebQSP 的 Rouge-L 均低于完整组，差额有限。支持 Ch76 比较逐题线索与跨题关系过滤，不等匹配检索预算/通过独立终检。§5.6/Table 5 的正文指 HotpotQA、表题却指 GRBENCH，CogGRAG 三类数字合计 119.9%；不可据此报告降幻觉或正确拒答。正式阅读只核 §4.2、§5.5/Fig. 4 及这处反侧，不遍历版本。

本批共五项可交作者做必要审阅，两项维持排除。未完成任何新增项的正式证据或 Books 复核；不签整日、不改主稿或其他日期。

## 第 33～37 项正式证据与 Books 副读

独立非作者复用原榜 New #22/#151/#351/#583/#509 和精确 v1 的准入，回读日报 §3/4 及下列原件与实书。#22 的 v1 为 02-17 提交，03-11 当日原榜 New 直链与登记支持该日公开归属，不用提交日或常规排程反推其实际公开日。其余四项也不把提交当日榜日期。本批采用命题及 Books 处置通过；#509 有一处成本措辞建议。

- **#22 Filtering：仅报告。** [v1 §§4.1–4.2/Tables 2、4](https://arxiv.org/html/2503.05721v1#S4)的五份英语 CC 样本、七种策略与人物实体链接属实际数据实验。Table 2 的 Western men/women 提及移除 `2.3%/4.2%`，quality_wiki `15.1%/12.7%`，方向不能推广到所有策略；以 §4.2 的分组提及为读数，不把句/文档或整组人口作为同一分母。Table 4 从其他过滤器取得毒性标记，Wikipedia 残留的正文 `93.5%` 与表 `90.5%` 不拼用；未训练下游模型或测输出公平。[Ch27 过滤](../../../../../books/part-04-training-system/27-data.md#quality-filtering-在过滤什么)现文明确分质量、保留分布与支持，局部实体代理不新增通用阈值。
- **#151 IDEA Prune：仅报告。** [v1 §§2.2–3.2、Alg. 1、§§4.2/5.1 Tables 1–2](https://arxiv.org/html/2503.05920v1#S3)核到 FFN 三投影共享通道 mask，梯度/权重敏感度按滑动统计汇总，三相都读同一 LR 日程；mask 说明不等实际缩小训练矩阵、部署或吞吐验收。DCLM 下 2.8B 先 1T、裁剪与恢复共 1T，和 1.3B 直接 2T 并非等训练 FLOPs；Table 1 的 PPL/MMLU 与 ARC-C 正反方向均相符。Table 2 同中间 checkpoint 的 MMLU `46.4/37.0` 是续/重启，同续程但末端 checkpoint 为 `38.2`；Appendix Table 6 的第二行起点标签与 §5.1/Table 2 不齐，按明确对照而非补配方。[Ch28 Warmstart](../../../../../books/part-04-training-system/28-pretraining.md#warmstart-是否节省训练取决于迁移后的-optimization-gap)已有结构、优化状态、历史费用及从头训练质量对照；不升为普适 LR 方案。
- **#351 Localization Heads：已有覆盖。** [v1 §§4–5、6.1、6.3–6.4/Table 5/Fig. 9](https://arxiv.org/html/2503.06287v1#S4)的视觉注意总量门、基于连通区域的熵、1,000 个训练 split 样本频次及固定头支持这份外部读出。attention 平滑汇合、二值化与 box 是一条路径，分割消费者还包括 box 提示的 SAM；REC/RES 是 Acc@0.5/cIoU，不同端点。固定/greedy `87.2/67.4`、`76.1/63.8` 与表一致；序数失败例混入相邻目标，无生成干预、剪其余头或三头前向。[Ch23 层与 head 读出](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#层与-head-选择改变的是读出而非原证据)确实已说是内部 sensor、不是因果重要性，Ch5 已分可读出和干预，不改书。
- **#583 Efficient Tool Calling：仅报告。** [v1 §§4.2–4.3、§§5.2–5.4/Table 1](https://arxiv.org/html/2503.06708v1#S4.SS2)的训练标签有采样一致性、参考答案正确频率两类；隐式用分立 SFT 预置调用偏好，显式多一步生成/门控以保推理可调。Qwen2.5-7B 算术 Absolute 组的隐式/显式 `97.6/97.3` 准确率和 `37.9/28.8` 调用率给 `90.1/91.5` 效用，Llama-3.1-8B 同项 `87.7/86.5` 反向，不从一次成本系数证明线上校准。现有 [Ch78 Necessity / Admission](../../../../../books/part-07-agent/78-tool-calling.md#tool-necessity-与-execution-admission-是两个-gate)分别处理必要性与具体调用授权，单工具取舍不改默认。
- **#509 CogGRAG：仅报告。** [v1 §§4.2–4.3/Eq. 3、§5.5/Fig. 4、§5.6/Table 5](https://arxiv.org/html/2503.06567v1#S4.SS2)先从实体展开 KG 候选，任一局部三元组或跨子问题子图相似度过门才保留；模型生成的匹配键不是 KG 事实。`-ng` 的三个 ROUGE-L 负向对照成立，未配平提示、证据量和预算；Table 5 的数据集冲突及 `119.9%` 已明确隔离。建议把「两次模型消费」改为「分层推理、核验及必要重生成」：§4.3 两个模型角色不等每题固定两次调用。[Ch76 关系导航](../../../../../books/part-07-agent/76-rag.md#关系导航要分开实体身份边语义与查询约束)及后部答案验收已绑定原文、关系身份与终局支持，局部消融不改变采用门槛。

本批回执只覆盖五项正式证据与 Books，未签日级筛选或剩余席位。

## 十个具名 New 席位：独立准入交接

仅核 #4/#115/#495/#948/#1041/#507/#728/#953/#480/#658。由同一 [2025-03-11 CS 原榜回放](https://web.archive.org/web/20250311043309id_/https://arxiv.org/list/cs/new)抽这十条完整题摘，全部在 New 段；#728 原榜未挂版本化 HTML，以同题 [官方 v1 历史](https://arxiv.org/abs/2503.06982v1)与 v1 PDF 定点核，其他原榜均直挂 v1。按当日名单核公开归属，而非提交时刻；没有读取后版或重扫宽榜。以下是局部准入，不是正式副读或 Books 结论。

| 榜位 | 实际增量、准入与必要后续 |
| --- | --- |
| #4 [Execution Tuning v1](https://arxiv.org/html/2503.05703v1#S3) | **2+2+2=6，标准。** 把执行轨迹监督的历史累积、只保增量和每步覆写自足状态分开。短 CruxEval 的 compact scratchpad `79.7%` 高于 Line-1 `73.3%`；三种长程序的 Table 4 中，Collatz/Binary Counter 的 Line-1 各 `8/9`，compact 各 `5/9`，但 Binary Counter 的 Line-n 只有 `1/9`。保真实 trace 作监督与模型预测 trace 的身份差，有真值的路径搜索不当生产结果；不由状态覆写批准删除运行审计历史或将 14K 当通用长度。 |
| #115 [Refined Policy Distillation v1](https://arxiv.org/html/2503.05833v1) | **2+2+2=6，标准。** §III-A 的 PPO 环境动作来自学生；教师 VLA 在学生访问的状态给在线 BC/MSE 目标，间接改变后续探索，不是教师动作直接接管执行、也不是固定离线示教。核 §§IV-C–E 的稀疏奖励、相机变化与无相关示教的 dense holdout 反退，并计 teacher 请求和环境步；ManiSkill2 不作实机、安全或免适配保证。Ch26。 |
| #495 [ARMOR v0.1](https://arxiv.org/html/2503.06542v1#S3.SS2) | **2+2+2=6，标准。** §3.2/Fig.4/Table 1 的 `imgbos/imgend` 分别落在文本/视觉输出头上，显式切换下一 token 的候选类别；VQGAN decoder 接图像码，区别于 V2Flow 仅扩大可自回归词表的采用命题。后续核互斥输出支持、分阶段训练/新增参数、生成与原理解分别验收，不将局部输入输出支持写成全局语义合法、无遗忘或实测端到端降耗。Ch23。 |
| #948 [Towards Safe Robot Foundation Models v1](https://arxiv.org/html/2503.07404v1) | **2+2+2=6，安全约束定点深入。** §§II–III/Fig.2 将已做任务微调的 Octo 提案交给独立运行时约束层；同类 checkpoint 对有/无约束的任务成功与约束违例分开测，安全示教本身未消除违例。条件包括真实状态可得、适用的动力学与可写约束；只对披露的物理 air-hockey 约束和失配时应退化的边界，不外推无碰撞/跨场景保证，不复做危险动作。Ch26；与训练型安全证据分账。 |
| #1041 [Denoising Score Distillation v1](https://arxiv.org/html/2503.07578v1#S5) | **3+2+2=7，深入限 §§3–5。** 受扰数据训 teacher，将 score 蒸成一步学生；Tables 1–2 同噪声下 D-SiD 可好过 teacher，但 D-SDS 失败，部分其他基线更好，需分真实 clean FID 和用再加匹配噪声的 Proximal FID 选点。Theorem 1 假设低秩线性 Gaussian、各向同性噪声、精确 noisy score，以及受限全局最优；恢复的是干净子空间，子空间内方差仍含噪，不是还原真实干净分布或一般逆问题。Ch24；全部预训练、蒸馏、选点计费。 |
| #507 [TR-DQ v1](https://arxiv.org/html/2503.06564v1) | **2+2+2=6，标准，不并入 #700 HTG。** Eq.9–10 对激活和权重用配对的旋转/置换基，基随扩散时步选择，另有在线激活量化；HTG 则共享组 shift 和跨时聚合 scale、保一份重标定权重。核 Table 4 的 W4A8 有/无 Time-Rotation 和 Table 5 的实际对照，纯 TR-DQ W8A8 并未快过 ViDiTQ，不借附加 AS 的倍率。查各时段变换/权重实际常驻与切换费用，源未明确的组数和物化策略不补。Ch49。 |
| #728 [LoRA Learning Dynamics v1](https://arxiv.org/pdf/2503.06982v1) | **2+1+2=5，标准、只入受限理论。** §§2–4 的两因子矩阵分解在连续 gradient flow、预训练可精确分解且差矩阵奇异基相容等条件下，给小随机初始化的误差邻域和谱初始化的任意精度结果；小尺度还可能延长对齐期。核 Thms.3.1/4.1 的条件及谱方向如何取得，§5 数值/图像分类不能升级为 LLM、任意方向或任意离散优化器的定律。Ch30。 |
| #953 [TimeStep Master v1](https://arxiv.org/html/2503.07416v1#S3) | **2+2+2=6，标准。** 分时段训 LoRA，然后按噪声时步选细区间核心支（无门）与较粗区间上下文支；Eq.6 的后者还读当前 latent，不是只靠时标、也不是单 LoRA 热切换或稀疏 token MoE。核 Tables 8、11 中训练步/参数的各自对照、组合反退和多路推理代价；不因多模型族实验设全局区间数。Ch24/30。 |
| #480 [Layer-sensitive Quantization v1](https://arxiv.org/html/2503.06518v1#S3) | **2+1+2=5，标准。** §3 的局部输出误差或权重峰度决定额外位预算放哪层；§3.6 还有同 boost 配置与层数但避开敏感集的随机对照，不止比总体多给位宽，并非无约束随机或保证实际物化字节严格等同。核 Fig.6/9 的三个 Llama 配置、较大模型/较高基准位宽退化，及 bit/group-size/metadata 的预算来源；不批所有 checkpoint 可免校准或推出服务加速。Ch49。 |
| #658 [FIGLUT v1](https://arxiv.org/html/2503.06862v1#S3) | **2+2+2=6，标准。** §III/Table III 将每批浮点激活的局部求和复用为共享 LUT，用权重模式索引；符号对称使半表加解码成为可测的面积/功耗取舍，查表生成与读并发也有代价，不是通用查表口号。§IV 的设计综合是 28 nm/100 MHz、DRAM 用 CACTI；随权重位数升高收益收窄。只核固定量化质量和同吞吐/位宽的对应对照，不把 PPL 变化全给 LUT，也不称实板实测、通用 GPU 或服务收益。Ch49。 |

十个席位均有各自的受限增量，可交作者按表处理；不复核 #378/#260/#619、Replacement 或来源停点。不改日报、Books、日期或其他文件，不签整日。

## 八个具名 Replacement 的独立差额校准

只复核 [DISCOVERY 具名版本](DISCOVERY.md#具名版本定点对照)的八席。按 [北京时间 2025-03-11 原榜](https://web.archive.org/web/20250311043309id_/https://arxiv.org/list/cs/new)同题 Replacement 与原始历史联合确版；七席直接挂精确 HTML，#1273 未挂 HTML，须由历史补版本。下表所列日期时间是官方提交记录（UTC），不是公告时刻。五项重要修订不重复评分；只点出可交作者的差额，还不签正式证据或 Books。

### 重要修订

| 榜位与本窗版本 | 复核结论与限定 |
| --- | --- |
| #1273 DynMoE [v4](https://arxiv.org/abs/2405.14297v4)，03-10 09:17:56 | **重要，纠正 `v1→v2` 为 `v3→v4`。** v2/v3 分别提交于 2024-10-08/10；旧 Table 4 已有 Qwen `18→23 output token/s`、`34.27→34.61 TFLOPs/step` 和同 `6.37 GB`。v4 Table 24 保留旧 FLOP/MAC/显存读数并删旧吞吐列，不能把这组数当新测。真正新增是 [v4 §4.4/Table 4](https://arxiv.org/html/2405.14297v4#S4.SS4) StableLM 系列单 A100 80 GB/16 CPU，DeepSpeed top-2 基线与 DynMoE 的 `27→30 token/s`、首 token `137→124 ms`、路由开销 `0.04→0.52 ms/(sample × layer)`，显存均 `5.98 GB`；同表 dense 仍为 `32 token/s`。旧表曾共享 dispatch，新表基线身分已变，不拼同比或据此净隔离 gating 本身；后续只核实际路径分账及反侧。 |
| #1366 Perplexity Correlations [v2](https://arxiv.org/abs/2409.05816v2)，03-10 17:56:18 | **重要。** [v1 §6](https://arxiv.org/html/2409.05816v1#S6)预注册，但未跑该批；[v2 §5.2/Fig.3、App. N](https://arxiv.org/html/2409.05816v2#A14)报告 raw pool 有益、强预筛后未见额外收益的实测反侧。最大公开轨是 1.4B/28.8B tokens，每法都先从 1.64T 样本抽 10%；实际改用作者 Pythia 训练与 Eleuther harness，不是按预注册原样跑 DCLM 代码，不能直接和 DCLM 原榜数字比。预筛池只有英语，没有 Non-EN LAMBADA 对照；不称多语或进一步扩规模已验。 |
| #1552 IBQ [v2](https://arxiv.org/abs/2412.02692v2)，03-10 09:01:48 | **重要，但 App. B 不新。** [v1 App. B](https://arxiv.org/html/2412.02692v1#A2)与 v2 Table 9 四行一致，软训硬推 `16.17→233.17 rFID` 和低利用率已披露。仅采新增 [App. C/Table 10、App. D/Table 11](https://arxiv.org/html/2412.02692v2#A3)：8 A6000 同尺寸码本 `16,384`，VQGAN/IBQ `19.8/20 GB`、`3h21/3h40` 每 epoch、`5.3%/96%`；`262,144` 时变成 `21.2/30.5 GB`、`4/9 h`、约 `0%/84%`，不能外推小码本的边际开销。App. D 扩规模后是 ImageNet/MS-COCO 零样本重建，最大 IBQ 码本在 COCO rFID `6.79` 略高于对应 Open-MAGVIT2 `6.76`，也不等下游理解。 |
| #1589 AsymRnR [v2](https://arxiv.org/abs/2412.11706v2)，03-09 16:14:51 | **重要。** v1 已有非对称缩减/恢复、匹配缓存及 Euclidean/cosine 对照，CogVideoX-5B 也已测；[v2 §3.1/Cor.3.1、App. A](https://arxiv.org/html/2412.11706v2#S3.SS1)新增 kNN-KL 解释。Appendix 从独立样本估计转到协方差平稳；仅平稳不保证依赖衰减，匹配后子集也不默认独立，不能把一致性或 Q/KV 减法当下游无损保证。新增 [Table 2](https://arxiv.org/html/2412.11706v2#S4.T2) 多模型中 Mochi-1 fast VBench `0.7911→0.7996`，FastVideo fast `0.8225→0.8140`（`158.66→128.39 s`），保不同采样设置与评价范围，非普遍无损。 |
| #1392 Visual BPE [v3](https://arxiv.org/abs/2410.02155v3)，03-09 15:36:53 | **原拟排除改为重要，仅核 App. C。** [v2/v3 Table 5.1](https://arxiv.org/html/2410.02155v3#S5.T1)确是同训练行/数值改名，Eq. (3) 的熵漏负号也未修。但 [v3 App. C.1/Table C.1](https://arxiv.org/html/2410.02155v3#A3.SS1)新加 Llama2 与固定视觉 embedding 的 SFT 对照；Llama3.1+VQ+BPE 同 `PT(freeze text)`，常规 SFT 对比冻结视觉 embedding 的 VQAv2 `57.1→22.5`。App. C.2/Table C.2 的 OCR `87.50` 低于 VQ `95.00`，直接限制主表的普遍改善印象。只采训练冻结边界与分项反侧，不重报 tokenizer 原设计或真实图像最优性。 |

### 不单列或维持排除

- **#1260 QAT [v3](https://arxiv.org/abs/2404.19248v3)，03-09 02:29:37：本次成本差额留档，不单列重要修订。** [v2 §5.1](https://arxiv.org/html/2404.19248v2#S5.SS1)已有约 `2%`、同机额外训练时间，DeiT/RetinaNet 质量对照也已有；[v3 §S2.5/Table S7](https://arxiv.org/html/2404.19248v3#S2.SS5)确实新报 ImageNet/4 A5000 下 `174→176`、`175→178`、`477→492 GPU-hours`，按列约 `+1.15%/+1.71%/+3.14%`。前两列 ResNet-18、末列 AdamW 是 DeiT-T；实测不支持统一 2% 上界，也未将 backbone 与 optimizer 的成本影响隔离。明确的成本细化，但此次所核资料仍为同方向小开销，未见改变采用选择的额外机制、质量反转或匹配配置下的新瓶颈；不重报旧 TR。
- **#1687 Sparse MoE Embeddings [v3](https://arxiv.org/abs/2502.07972v3)，03-09 19:39:00：排除。** v2/v3 的 [§7.3](https://arxiv.org/html/2502.07972v3#S7.SS3)所在历史 HTML 用同 selector 逐段和表比较：72 个段落只有一个引用文本改变，12 个 HTML tabular（含子表）一致，核到的标题和图注一致；hard-negative 的 teacher、阈值与评价端点未见新差额。不声称图片相同。
- **#1755 WeGen [v2](https://arxiv.org/abs/2503.01115v2)，03-10 02:12:53：排除。** v1/v2 的历史 HTML 这次同 selector 解析出 59 段、9 个 tabular（含子表）、17 个二/三级标题与 19 处图注，顺序和文本均一致；不将转换后的文字同一当图件或外部制品同一，没有已见新贡献须入。

本批止于这些具名表、附录、日期与代表差额。#1331 未重开；未访问混元机构源，未改日报或 Books，未签整日。

## 第 38～42 项重要修订正式证据与 Books 副读

独立非作者只核日报 §3/4 的 #1273/#1366/#1552/#1589/#1392，复用上节日期、精确版本和准入，不读前 37 项或尚在作者手上的十项。**五项必要证据与「仅报告」处置通过；#1366 有一处不影响结论的抽样措辞建议。** 不重复评分，不签整日。

- **#1273 DynMoE v4，`MODEL-MOE` / Ch21。** 正文正确限为 `v3→v4`。[v4 §4.4/Table 4](https://arxiv.org/html/2405.14297v4#S4.SS4)的单 A100 80 GB/16 CPU、5 次试验、首样本不计，以及 StableLM MoE-LLaVA→DynMoE 的 `27→30 token/s`、首 token `137→124 ms`、router `0.04→0.52 ms/(样本×层)`、均 `5.98 GB` 均相符。Dense 同表 `32 token/s`；gate/expert 分项下降不能抹掉 router 增量或宣称整体取代 dense。v3 的 Qwen `18→23` 沿旧共享 dispatch，v4 改为 DeepSpeed top-2 对照，主稿未混成新增或隔离收益。[Ch21 执行约束](../../../../../books/part-02-model/21-moe.md#执行约束把已选路径变成可部署的工作集)实文已分选路、执行形状与权重驻留，保局部测量，不改默认。
- **#1366 Perplexity Correlations v2，`TRAIN-DATA` / Ch27。** [v2 Fig. 3/App. N](https://arxiv.org/html/2409.05816v2#A14)是 v1 预注册后的实际运行。raw 替整条流水线、预筛只替末级；DCLM Core 的前者有增益、后者无明确额外收益，预筛只有英语，未给 Non-EN 对照。最大公开设置 `1.4B/28.8B tokens`，实际是作者 Pythia 与 Eleuther evaluation harness，不与原 DCLM 代码结果直接拼。App. N 只明确每法均从 `1.64T` 样本的 `10%` 随机子样本开始；建议将「相同 10% 抽样」写成「各法均按 10% 随机子样本起步」，不加可逐文档匹配的断言。[Ch27 Recipe Search](../../../../../books/part-04-training-system/27-data.md#data-selection-要从单点评分演进为-recipe-search)有池、算子顺序、真实子集与下游核验的明确分责；这条反例不设通用筛选规则。
- **#1552 IBQ v2，`MULTIMODAL-REPRESENTATION` / Ch23。** 已确认 v1 App. B 的软训硬推失配仍只作旧背景。[v2 App. C/D、Tables 10–11](https://arxiv.org/html/2412.02692v2#A3)确为新增：8 A6000、`16,384` 时显存 `19.8→20 GB`、`3h21→3h40/epoch`、利用率 `5.3%→96%`；`262,144` 时 `21.2→30.5 GB`、`4→9 h/epoch`、约 `0%→84%`。这是整体训练配置读数，不是纯 all-code 更新组件计时；COCO 大码本 IBQ/Open-MAGVIT2 rFID `6.79/6.76` 只是零样本重建反侧，未控所有预训练差别或认证理解。[Ch23 码本利用率](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#码本利用率参数化与索引变更)已有利用率、重建、生成和实际消费者分开验收，有限成本反侧不需重写。
- **#1589 AsymRnR v2，`MULTIMODAL-GENERATIVE-PARADIGMS` / Ch24。** [§3.1/Cor. 3.1、App. A](https://arxiv.org/html/2412.11706v2#S3.SS1)只支持用 kNN-KL 作匹配压缩的条件化解释；协方差平稳不保证依赖消失，KL 估计也不是注意力输出或视频无损界。正文未重报旧匹配缓存/非对称缩减。[Table 2](https://arxiv.org/html/2412.11706v2#S4.T2)的 Mochi-1 fast `0.7911→0.7996`、FastVideo fast `0.8225→0.8140` 与 `158.66→128.39 s` 均相符，保各自采样条件和反侧。[Ch24 一次求值与整条轨迹](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#一次求值内部的压缩不等于压短采样轨迹)已经要求分局部计算与整轨迹评价，不把该估计器写成采用保证。
- **#1392 Visual BPE v3，`MULTIMODAL-REPRESENTATION` / Ch23。** [v3 App. C.1/Table C.1](https://arxiv.org/html/2410.02155v3#A3.SS1)的 `57.1→22.5` 确为 Llama3.1+VQ+BPE、同 `PT(freeze text)`、SFT 冻结视觉 embedding 的新消融；没有把另一组 PT 或 Llama2 行混入。C.2/Table C.2 的 MME OCR `87.50 < 95.00` 是 BPE 与 VQ 的分项对照，不是冻结消融的 OCR 值。未当旧主表改名或仍未修复的式(3)为新证据。[Ch23 消费者适配](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#消费者适配冻结权重之外还会变化什么)已分冻结生产者、可训练接口与消费结果，[文字载荷](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#光学文字载荷重建读取与原文回指)有 OCR 等实际任务单验；不扩大到所有 token 或默认适配策略。

本批只追加独立回执；没有改日报、Books、STATE 或来源记录。

## 第 43～47 项 New 正式证据与 Books 副读

只核已校准的 #4/#115/#495/#948/#1041 在日报 §3/4 的正式证据与实际章节。**五项通过；#948 为 Ch26 已有覆盖，其他四项仅报告。** 不重跑日期、准入或来源。

- **#4 Execution Tuning，`TRAIN-SFT` / Ch29。** [v1 §§2–3/Tables 2、4](https://arxiv.org/html/2503.05703v1#S3)中 compact 只保变量变化但累积文本；Line-1 每步让同模型消费自足预测状态，reference trace 来自真实程序运行，不能把学生输出当运行记录。短 CruxEval outcome `79.7%/73.3%` 与长例 Collatz/Binary Counter 的 Line-1 各 `8/9` 对 compact 各 `5/9` 同时保留；Binary Counter 的 Line-n `1/9`、最长成功项单例、搜索可见真值均未夸大。现有 [Ch29 恢复监督与条件历史](../../../../../books/part-04-training-system/29-sft.md#恢复训练可看见失败历史但不模仿失败动作)和紧邻真实执行反馈段已分历史输入、监督目标及独立核验；不写成删审计历史或把模型前向当执行器。
- **#115 Refined Policy Distillation，`MULTIMODAL-EMBODIED-VLA` / Ch26。** [v1 §III-A、§§IV-B–E/Figs. 4–5](https://arxiv.org/html/2503.05833v1#S4)的环境动作来自 PPO 学生，当前访问状态上的 Octo 动作只为 BC/MSE 目标，环境奖励仍单独进入 PPO。六个 in-distribution 任务的稀疏对照为五个不同 seed；作者对稀疏设置调整 `gamma`，不跨 dense 比回报。dense holdout 要实际用工具时教师指导不足，RPD 未学会；稀疏成功只核位置、不核是否使用工具，主稿「任务简化」宜理解为验收条件放宽，不是原技能已迁移。实读 [Ch26 Sim-to-real](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#sim-to-real-不只是视觉-domain-gap)与动作提交段已分 teacher/仿真标签、实机回归和权限；不据仿真个案改书。
- **#495 ARMOR，`MULTIMODAL-REPRESENTATION` / Ch23。** [v1 §3.2/Fig. 4/Table 1 与 §6.3/Table 4](https://arxiv.org/html/2503.06542v1#S3.SS2)的 `imgbos` 属文本头、`imgend` 属视觉头，并切换下一标记的候选域；VQGAN 是图像码的后部消费者，不是所有代码共享意义或语义校验。约 `0.7B` 为新增可训练参数；同 20 epoch 的单阶段冻结/训练 Emb. `0.64/0.48` 是作者的理解保持指标，非最终三阶段结果或门控单因子。现有 [Ch23 理解到生成的接口](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#把理解表示交给生成消费者)已分表示身份、训练和下游读出；单模型开关与退步留报告，不报 E2E 节省。
- **#948 Safe Robot，`MULTIMODAL-EMBODIED-VLA` / Ch26 已有覆盖。** [v1 §§II–III/Fig. 2](https://arxiv.org/html/2503.07404v1#S3)仅作防御性实机验证：独立层位于策略提案与执行之间，比较桌面受控任务的最大约束违例及任务成功，未筛路径面对已示教的检查点仍会越界；不能由场景结果批准任意约束或外推安全。Octo 为任务表现已做 BC，免的是另给该层做安全专项微调，不是没有任务微调或线上零代价。实际状态、可用物理约束、截止时限与失效回退仍须各验；主稿把退化当工程必要条件而非论文已测。[Ch26 有状态安全提交](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#从动作建议到有状态的安全提交)已有独立 admission、超时/状态失配 fail closed 与保守控制器。
- **#1041 DSD，`MULTIMODAL-GENERATIVE-PARADIGMS` / Ch24。** [v1 §§3–5/Table 1/Theorem 1](https://arxiv.org/html/2503.07578v1#S5)的受扰数据教师 score、噪声适配的一步学生，与 CIFAR-10 `σ=0.1` 的 D-SiD/Ambient-Full/Truncated/Consistency FID `3.98/25.55/7.55/3.63` 和 D-SDS `>200` 相符；没有将全部同类蒸馏或基线一概置于后。Proximal FID 是按匹配噪声构造的选点代理。理论在精确 noisy score、低秩线性 Gaussian、各向同性噪声与受限全局最优下对齐子空间，仍保留子空间内 `1+σ²` 的方差，不测一般噪声、非线性场或精确分布恢复。实读 [Ch24 少步蒸馏](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#few-step-distillation-要在-student-实际访问的状态上验收)已分 teacher/学生状态、代理、真实质量及全费；不改书。

本批不签日级复核；未改日报、Books、STATE、来源或其他日期。

## 第 48～52 项 New 正式证据与 Books 副读

仅看此前已校准的 #507/#728/#953/#480/#658 的 §3/4 采用命题、反侧和实际书章。**五项「仅报告」处置成立，四项必要证据通过；#728 的机制和实验成立，定理适用条件须按下条补清后才签该项正式证据。** 未重新准入、筛源或签整日。

- **#507 TR-DQ，`INFER-TENSORRT-LLM` / Ch49，通过。** [v1 §3/Eqs. 9–10 与 §4/Tables 1、4–5](https://arxiv.org/html/2503.06564v1#S4)确实按时步用相配的激活/权重变换；其浮点代数保持不证明量化误差或权重物化方式。Table 4 仅加 Time-Rotation 的 W4A8 对照中 VQA-Aesthetic `54.94→59.86`；A100 W8A8 的纯 TR-DQ/ViDiTQ `1.69×/1.74×` 均对 16/16 归一，`1.91×` 是另加 AS，Table 1 W8A8 的 Imaging Quality `61.82→60.38` 保反侧。未把 HTG 的跨步共享 scale 当同一机制或捏造运行时全组驻留。[Ch49 分布诊断](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化前先诊断分布保持代数等价不等于保持量化结果)已分代数、闭环误差、实际 kernel 与校准成本。
- **#728 LoRA Learning Dynamics，`TRAIN-LORA` / Ch30，定理措辞待改。** [v1 PDF §§2–5](https://arxiv.org/pdf/2503.06982v1#page=4)的 §5.1 `10×10`、差矩阵 rank 1、LoRA rank 4、小步 GD 和 ResNet/CIFAR-10 读数范围正确。**须将 §4 理论句拆成：「Thm. 3.1 在 `rank(ΔY)=1`、`δ_w≠1` 的小随机初始化下给定时刻的训练损失上界；§4 的谱初始化结果针对 `r≥rank(ΔY)>1` 的相容目标谱，Thm. 4.1 的分阶段速率在 `δ_w^(i)≠1` 分支陈述。」** 两者共同依赖相容奇异基与连续梯度流；谱方向实际用到基座和目标差，可信代理可做工程试验但不继承定理。不可让 rank-one 只出现在实验句，或把上界读成已证明的固定误差地板。[Ch30 起点与因子几何](../../../../../books/part-04-training-system/30-lora.md#初始化缩放与因子优化的几何)已区分起点、训练轨迹和行为，维持仅报告。
- **#953 TimeStep Master，Ch24 噪声时钟、Ch30 adapter 身份，通过。** [v1 Eq. 5–6、Tables 8/11](https://arxiv.org/html/2503.07416v1#S3)的细时段 core 无门，粗时段 context 门消费当前 latent 与时标，非每请求单一 adapter；Table 8 的比较含 rank、步数与不同等价预算口径。SD1.5 core-4→core-4/context-1 的 Shape `46.45→46.92`、Texture `58.06→57.95` 与 Table 11 一致，不把更多 context 当全列改善。[Ch24 采样时钟](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#先对齐预测参数化再对齐离散事件与采样时钟)与 [Ch30 动态 adapter 资产](../../../../../books/part-04-training-system/30-lora.md#merge-与动态-adapter-是两种资产策略)已分时钟、资产和执行费用，不据此固定区间数量或组合策略。
- **#480 Layer-sensitive Quantization，`INFER-TENSORRT-LLM` / Ch49，通过。** [v1 §§3.1–3.8/Figs. 6/9](https://arxiv.org/html/2503.06518v1#S3)用 FP 与量化层输出差或权重峰度选层。§3.6 消融的 boost 设定及层数匹配、随机池排除两法可选敏感层；不是无遮挡随机，也未证明整模型 bytes 匹配。约 3-bit 的小模型收益与 13B/较高基准位宽的弱收益仅限所测配置，模型大小本身不是隔离变量；PPL、位预算与服务吞吐不混。[Ch49 量化验收](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速)已有表示、实际低位执行和不同工作负载分账，局部选择器不改默认。
- **#658 FIGLUT，`INFER-TENSORRT-LLM` / Ch49，通过。** [v1 §§III–IV/Table III](https://arxiv.org/html/2503.06862v1#S3)是当前浮点激活构表、整数权重模式索引，半表用符号对称换解码。综合表 `LUT 1.000→0.494`、`MUX+Decoder 0.003→0.005` 是同一归一部件口径，不是整芯片能耗。28 nm/100 MHz 逻辑综合与 CACTI 的 DRAM 是模型化评估，评估计传输费用、不含 DRAM 面积；位宽升高的位串行/表开销反侧有效。实际 Ch49 的表示、算子、运行布局和净成本分账不变，无实板、GPU 或端到端收益采用。

本批只追加独立回执，不改日报、Books、STATE、来源或其他日期。

## #1331 Temporal Feature Matters v3 正式副读

**重要修订成立，不重复评分；必要证据与 Ch49「仅报告」通过，有一个正文引用锚点须订正。** 只复核本条的榜位、同家族前稿及已采用的受影响段，未重开前述批次或整日。

- **版本与独立性。** [当窗 CS 原榜](https://web.archive.org/web/20250311043309id_/https://arxiv.org/list/cs/new) Replacement #1331 直链 `2407.19547v3`，[官方历史](https://arxiv.org/abs/2407.19547v3)的提交是 03-09 `17:43:28Z`，与北京时间 03-11 公告不是同一字段。[TFMQ-DM v1](https://arxiv.org/html/2311.16503v1)已公开 TIB/TIAR/FSC，[Temporal Feature Matters v2](https://arxiv.org/abs/2407.19547v2)已给缓存、扰动选择和同一文字重叠标记。主稿没有将标记读成撤回、新纠错或两份独立证据，只认本窗实验差额。
- **App. C/Table II。** [OpenSora 原表](https://arxiv.org/html/2407.19547v3#S3.T2)与 [App. C](https://arxiv.org/html/2407.19547v3#S3a)确认 100-step DDIM、CFG 4、8 个校准提示／10 个评价例。上半 W8A8 的 PTQ4DiT→DS 为 `0.440→0.298 ΔFlow`，但 DS 美学 `58.94` 低于全精度的 `63.40`，也低于同上半 W8A8 Q-DiT 的 `61.03`；不能沿正文宣传所有指标都改善。表下半仍将 Q-DiT/PTQ4DiT 印为 W8A8，自家行 W4A8，且其打印 PTQ4DiT ΔFlow `0.108` 与 DS `0.261` 不是可采的改进对照，不替作者纠正表格。**日报 §4 的 `#A3` 不存在，须改成 `#S3a`（App. C），并可另链 `#S4a`（App. D）；「表后另一组」更准确写「同表下半」。**
- **App. D 与 Books。** [App. D](https://arxiv.org/html/2407.19547v3#S4a)新给 LSUN-Churches、W4A8 LDM-8 的 `1–1000` 动态时标可用范围，缓存时间特征相对 `140.9 MB` 量化 UNet 另付 `20.7 MB`，非请求必跑 1000 个去噪步，也非完整服务显存。[v2](https://arxiv.org/html/2407.19547v2)不只已有 Stable Diffusion 相对 TM 省 `26.65 MB`，也已有 500 步 LDM-Bedrooms 多 `10.4 MB/281.8 MB`；v3 新的是另一模型和时间集合的较大成本量级，不是首次发现成本可反向或同模型的尺度曲线。实际 [Ch49 跨时校准](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准深度必须覆盖共享权重实际被调用的次数)已分别绑定共享权重、时步覆盖、物化与量化轨迹/运行费用；该窄对照不足以改现有采用门槛。

本条不签整日。只改此独立记录，未动日报、Books、STATE 或来源。

## 正式副读订正回执：#728、#1331、#1366

独立非作者回读[日报 §4 实际修稿](../../12/README.md#4-证据与知识整合)，仅关闭以下三处，不重新验收前批或整日。

- **#728：必要证据通过，Ch30 维持「仅报告」。** 主稿已把 [v1 Thm. 3.1](https://arxiv.org/pdf/2503.06982v1#page=4) 的 `rank(ΔY)=1`、`δ_w≠1`、小随机起点和给定时刻损失上界，与 [§4/Thm. 4.1](https://arxiv.org/pdf/2503.06982v1#page=7) 的 `r≥rank(ΔY)>1`、相容目标谱和逐方向 `δ_w^(i)≠1` 分阶段速率分开。保留精确预训练分解、连续梯度流和谱方向可获得性；不再有固定误差地板或真实 LLM 配方的外推。上一批待改项关闭。
- **#1331：引用订正通过，重要修订与 Ch49「仅报告」结论不变。** 主稿实链 [App. C](https://arxiv.org/html/2407.19547v3#S3a) 和 [App. D](https://arxiv.org/html/2407.19547v3#S4a)，两处 ID 与原件标题一致；正文明确不采同表下半位宽不一致的组，仍保留上半指标反侧和 App. D 的额外显存。上一条待改引用关闭。
- **#1366：措辞建议已落实，原通过结论不变。** 主稿现写各法均从 `1.64T` 池的 `10%` 随机子样本起步、未确认逐文档相同，符合 [v2 App. N](https://arxiv.org/html/2409.05816v2#A14) 的可证范围；保留 raw 与预筛池不同的替换范围，Ch27 仍「仅报告」。

## 末批三项与 DSGBench 排除复核

只补末批 [§3/4 实际采用](../../12/README.md#3-候选与判断)及[末批排除](DISCOVERY.md#末批具名歧义的实际停止点)。[03-11 CS 原榜](https://web.archive.org/web/20250311043309id_/https://arxiv.org/list/cs/new)四个都是 New；#378/#260/#619 的榜示 HTML 直达 v1，#214 以当日 New 和[精确历史](https://arxiv.org/abs/2503.06047v1)绑定 v1，不采后版。分别核到 #378 `03-08 21:21:23Z`、#260 `03-08 08:16:16Z`、#619 `03-09 21:23:52Z`、#214 `03-08 04:17:23Z` 为提交，不是公开时间。**三项标准审阅和「仅报告」通过；#214 维持排除。**

- **#378 Bit-weight TPE，2+1+2=5，`INFER-TENSORRT-LLM` / Ch49。** [v1 §§IV-C/D、V-A/D，Figs. 8/11/14](https://arxiv.org/html/2503.06342v1#S5)确有零部分积跳过和阵列外共享编码；应把日报「前取编码」同步为「按被乘数 A 的非零编码索引前取乘数 B」，不批准编码本身是前取对象。SMIC 28 nm RTL、INT8 MUL/INT32 ACC：单一 OPT4C 的一／四部分积约为常规并行 MAC 的 `2×/0.5×`，不能并用三 OPT4C/同面积 OPT4E 吞吐；Fig. 11 的 GPT-2 层与 MobileNetV3 是单 tile 受限激励，DW 短归约的利用率反侧成立，不外推整模型、流片或 GPU。实读 [Ch49 算术消费者](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#低位码必须交给匹配的算术消费者)已要求给部分积搬运、归约和目标 shape 分账；此 ASIC 例不改默认。
- **#260 MoMug，2+2+2=6，`MULTIMODAL-GENERATIVE-PARADIGMS` / Ch24。** [v1 §4/Algorithms 1–2，§5/Tables 4/5](https://arxiv.org/html/2503.06119v1#S4)支持干净动作条件下的 AR 描述与连续帧全段去噪，冻结的是基座而非整个系统；不以讨论措辞补造动作码本或 mask。1B/3B/8B 的文生动作 FID 为 `0.118/0.263/0.299`；Table 4 标题称 `0.005` 最优，但 `0.01` 行 FID 更低，不能合并投票。6:4 只照所报组合，不裁定 App. B 文字/表头的比例方向；App. D 给单 H100、batch 32 离线批计时，不是生产 SLO。实读 [Ch24 预测参数化与采样时钟](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#先对齐预测参数化再对齐离散事件与采样时钟)及[生成窗口与提交](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#生成窗口与外部提交粒度可以分离)，两种循环的共存及分责已有位置；离线动作实验不批准闭环控制。
- **#619 Dr Genré，2+1+2=5，`TRAIN-RLHF` / Ch31。** [v1 §§4–5、Tables 3/6、App. A](https://arxiv.org/html/2503.06781v1#A1)的 PPO 为 PaLM 2-S、64 TPU v4，SFT/RM 与之不是同阶段硬件。指令、连贯、简洁三路在 PPO 标量化；所谓动态是经验性的按数据集配权，不在线学权重。ChatRewrite 连贯性 `0.8548→0.8669`；LongFact 250 条 Table 3 F1@13 为 `0.8261→0.8091`（§5.2 正文约写 `0.82→0.81`）。两个端点均留，不把自动裁判偏好作事实核验或可迁移规则。实际 [Ch31 聚合段](../../../../../books/part-04-training-system/31-rlhf.md#pluralistic-aggregation-不能把-group-state-压成一个平均-reward)已有信号身份、目标与聚合决策分责，本试验不改该接口。
- **#214 DSGBench：通过代表排除。** [v1 §§4.3–4.4、5.2–5.4](https://arxiv.org/html/2503.06047v1#S4)的五维评分使用领域代理指标，追踪把动作、上下文和结果相联，Fig. 2/Table 7 有同游戏轨迹诊断，但未用同局同预算配对证实该评分/跟踪修正哪种原有模型选择或失败判断。不是因仅有游戏就一律排除；缺的是可迁移诊断反证。不引战术、不进入正文候选与 Books。

## 日级独立签收

复核者：非作者 Codex，分批实证与本轮收口。

结论：通过。范围为历史 Daily **2025-03-12**、北京时间 **2025-03-11** `[00:00,24:00)` 和当日到期来源的已核切片；外部保留见下，不表示全渠道无遗漏、结果复现或任何未取材料获得通过。

- **日期、候选、Books。** 重新核对 §3/4 各 56 个唯一身份，日期列均为 03-11，与原榜及分批日期复核一致：41 New、0 Cross、12 Replacement、3 个机构家族（OpenAI、Seedream、QwQ）。原榜未直连精确版本的 #667/#728/#1273/#1576 复用既有官方历史校准；不取提交日作公告日。重解析 OpenAI RSS 的 1,434 条、同窗仅 Agents；Seedream 限 03-11 项目事件、QwQ 两提交合一，Gemini Embedding 正文不回填。复用前 53 项的正式接收，并回读确认 #728 两条定理条件、#1331 App. C/D 正确锚点与同表反侧、#1366 `10%` 未确认同文档三处仍在主稿。末批加入后为 8 项「已有覆盖」、48 项「仅报告」，无整合、暂缓或需 POST 的 Books 写入。
- **筛选停止点。** 实际重新解析 [CS 原榜](https://web.archive.org/web/20250311043309id_/https://arxiv.org/list/cs/new)完整 `1062/91/730` 三段，按 [四主题记录](DISCOVERY.md#四主题补查实载边界)核切片及停点：架构/训练 `12/0/9` 至 #1803，Serving `1/0/2` 至 #1456，多模态 `10/0/8` 至 #1755，Agent `8/0/6` 至 #1874；另有 11 条系统分类辅助及 29 条跨主题表达补检、相关 Cross 标题。重抽四组末位、Cross #1113/#1153 和范围边界标题，复用八组版本定点与同家族 #1331。独立分层正式抽检合计 16 个未纳入 arXiv 席位：#92/#818、#129/#289/#426/#624/#1346、#231/#571、#1674/#1791/#1786/#1260/#1687/#1755、#214，覆盖应用/综述/科研、系统或评测贡献边界及具名修订/纠错；#509、#1392 已据原件从原拟排除改入并完成副读。无未处置的具名筛选事项；未逐读其余榜位、未重跑宽榜或 Catchup，查询计数不相加、不代表全学科召回。
- **来源与 V3。** §2 的 14 个每日 ID 与注册表完整同序。复用已实核的 OpenAI、Anthropic 三路、Google 两路、Qwen、DeepSeek、Moonshot 和 Seed 的窗口邻界、具体归属或准确停止点；DeepEP/DeepGEMM 已含在 DeepSeek 七仓 Releases 切片，未见当窗新增触发，不另扩扫描。复用 Google Pubs 窗前/后实际目录和三项定点，Meta 只认 Blog 切片，MiMo 当窗不适用。此次再核同期 CDX 空结果及公共 API 的限流响应，不拿失败作零命中。`python3 scripts/validate_research.py --report papers/2025/03/12/README.md` 通过 1 份 V3；格式校验不代替独立判断。
- **外部终态保留。** Meta FAIR 缺近窗带日期的官方出版目录；获同期目录切片或可信原档只重开 FAIR，不重查 Blog。Z.ai Research、ERNIE 旧技术博客、MiniMax 旧中英技术目录各缺同期原档，具名项目/财报不足以替代；只凭可用同期官方目录或带日期的具名一手技术原件重开相应源，公共 API 限流不当无事件。混元未访问亦未找替代，只有用户恢复范围才重开。Seed 仅保留 `bytedance/flux` 3 月 11 日的发布/提交 API 子切片；有同窗可读取原始切片或具名原始 release 才重开，03-10 COMET 公告不回填。以上均不供候选、Books 或完整覆盖断言，不把可查源和已完证据一同挂起。
- **作者同步。** 未发现仍可执行的来源、筛选或证据漏项。日报 §1/2/5/6 的旧「进行中／arXiv 未完成／末批和修后待核」由作者据本回执同步，#378 前取对象按上节订正；本次只改独立文件，不代改日报、DISCOVERY、Books、STATE 或索引，不 stage、commit、push。
