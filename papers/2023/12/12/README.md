# Daily Research — 2023-12-12

**规范：** V3
**窗口：** 2023-12-11 ～ 2023-12-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-10T02:19:23+08:00

## 1. 结论

正文 26 个家族，其中四个是本窗的重要修订，不重评父版。长程示教和分支推理有资源边界，max-margin 全局方向保证只在单样本成立；扩散代理、模型来源度量和防御开销不能替各自的真实验收。四处 Books 已过独立写后，TENPLEX 为已有覆盖。日级独立复核通过，外部留项见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)实返 1450 条，BJT 12-11 所见无记录；[12-12 近档](https://web.archive.org/web/20231212122630id_/https://openai.com/research)200、有旧研究精选，非逐日目录 | 受阻 | 缺可按日期枚举的同期 Research 或具名原件，RSS 不等全源零 |
| SRC-ANTHROPIC | [Research 近档](https://web.archive.org/web/20231220125329id_/https://www.anthropic.com/research)约 16 KB；当窗 exact CDX 无条目，现行 p1/p7 同尺寸；[Collective Constitutional AI](https://www.anthropic.com/research/collective-constitutional-ai-aligning-a-language-model-with-public-input)为十月原发 | 受阻 | 同期可枚举历史列表或具名原稿；不以择选入口充全文 |
| SRC-GOOGLE-AI | 同期 [Research Pubs](https://web.archive.org/web/20231211050537id_/https://research.google/pubs/) 是门户；[DeepMind p7](https://deepmind.google/research/publications/page/7/) 与 [Blog 月档](https://research.google/blog/2023/12/) 已跨越 12-11 标签，Expo 看具名原件 | 受阻 | 旧 Research Pubs 完整相关目录尚无并非“无发布” |
| SRC-META-AI | [N59 同族及安全信号](../_sources/daily-20231212/DISCOVERY.md#同族与安全信号补核)已核早稿；[Audiobox 独立定日](../_sources/daily-20231212/AUDIOBOX_TIME_REVIEW.md)确认官号帖与一则具备结构化时间的报道均在右界之后 | 受阻 | 其余 FAIR 同期技术目录未恢复；Audiobox 原文仍未定日，不由帖文时间推全站 |
| SRC-QWEN | [官方双仓默认分支日切、旧博客末页前后界](../_sources/daily-20231212/DISCOVERY.md#当窗机构复取与隔离边界)均已定点检查 | 已检查 | 仅限所查双仓与旧博客，不代其它项目 |
| SRC-DEEPSEEK | [DeepSeek-LLM/Coder 两仓与官网历史入口](../_sources/daily-20231212/DISCOVERY.md#当窗机构复取与隔离边界)实际复取两个默认分支均无窗内记录，官网 exact CDX 为空 | 受阻 | 两仓有限结果，不等整机构；只有同期可枚举目录或具名原件才重开 |
| SRC-MOONSHOT | [现行博客与同期三仓](../_sources/daily-20231212/DISCOVERY.md#当窗机构复取与隔离边界)：博客最早见 2025-02 段/目标 exact CDX 空，三个仓日切均为 200 `[]` | 受阻 | 需同期目录或具名原件；不报机构零 |
| SRC-TENCENT-HUNYUAN | 按用户指令暂停，未访问 | 受阻 | 仅经用户授权恢复 |
| SRC-ZAI | [CogVLM 与 ChatGLM3 官方程序化日切](../_sources/daily-20231212/DISCOVERY.md#当窗机构复取与隔离边界)分别无提交及两条文档差分；后者为现有 runtime 的接法和拼写，不作执行机制 | 受阻 | 只待同期 Research 可读目录或具名机制原件 |
| SRC-BYTEDANCE-SEED | [2023 US/CN 论文和博客 API 实查](../_sources/daily-20231212/DISCOVERY.md#机构日期定点补核)，US 论文实返 11/12，CN 未返实体 | 受阻 | 缺一条 US 论文实体、CN 实体与可定日的技术原件；不把缺口写零 |
| SRC-BAIDU-ERNIE | [千帆日表、ERNIE 技术博客历史入口与官方仓](../_sources/daily-20231212/DISCOVERY.md#当窗机构复取与隔离边界)已实查，未识别可归窗发布 | 受阻 | 产品时间线和默认仓不代同期研究目录；以具名技术原件定点重开 |
| SRC-XIAOMI-MIMO | [发行人披露](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)首个 MiMo 开源推理模型为 2025-04 | 不适用 | 只限 MiMo 项目 |
| SRC-MINIMAX | [英档](https://www.minimax.io/blog)与[中档](https://www.minimaxi.com/blog)实见 2025 起点，目标 exact CDX 空 | 受阻 | 需同期目录或具名技术原件；不报全源零 |
| SRC-ARXIV | [原榜](../_sources/daily-20231212/DISCOVERY.md)：早晚同榜 289 New / 34 Cross / 188 Replace；[主题与安全定点](../_sources/daily-20231212/EVIDENCE_REVIEW_TERMINAL_BOUNDARIES.md)、[Cross 代表收口](../_sources/daily-20231212/TERMINAL_ADMISSION.md#cross-定点终处置)均已记录 | 已检查 | 限 12 类约定主题、具名原件和代表抽核，不等全榜逐项深入或全站无遗漏 |
| SRC-OPENREVIEW | [具名 Expo、09:45–10:00 CST 教程](../_sources/daily-20231212/DISCOVERY.md#出版时钟及会议子段复取)分段；World Models 和 Latent Diffusion 的已知主机制有早稿，Personal Voice 会场不等较晚技术稿 | 受阻 | Expo 尚无可枚举的定时技术原件；需开场定时原件才能证明教学增量，不全扫历史审稿 |
| SRC-LLAMA-CPP | [唯一当窗主线项](https://github.com/ggml-org/llama.cpp/commit/8a7b2fa528f130631a5f43648481596ab320ed5a)只改 README 拼写 | 已检查 | 只限目标主线时段 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ECLIPSE v1](https://arxiv.org/html/2312.04655v1) | 2023-12-11 | 固定 decoder 下对比借用预训练图文对齐的小 prior 与扩散 prior 的组合质量与 FID 取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限 prior 接口和对照，不推广至整个生成模型 |
| [UDiffText v1](https://arxiv.org/html/2312.04884v1) | 2023-12-11 | 短文本绘制的字符级 condition、空间监督和推理 refine；2 + 1 + 2 = 5 | 标准完成 | 仅报告：文字图像局部工作点、缺额外计算的完整对照 |
| [KwaiAgents v1](https://arxiv.org/html/2312.04889v1) | 2023-12-11 | 用参考 agent 输出筛选合成模板，再混合一般与 agent 示教；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch29 的有限模板筛选工作点，未隔离相似度阈值效果 |
| [EE-LLM v1](https://arxiv.org/html/2312.04916v1) | 2023-12-11 | 早退目标保留原 PP 梯度边界，生成早交 token 与后段补齐 KV 重叠；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 完整补算与重叠](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#改变执行深度也必须补齐未来可读状态)，写后通过 |
| [Zoology v1](https://arxiv.org/html/2312.04927v1) | 2023-12-11 | 从单点合成召回扩到多查询暴露 gated-convolution 缺口；3 + 2 + 3 = 8 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 有效利用](../../../../books/part-02-model/22-long-context.md#effective-utilization-为什么不能由长度推出)，写后通过 |
| [R-VLM v1](https://arxiv.org/html/2312.04931v1) | 2023-12-11 | 视频问答按问题取块，在相同送入 tokens 下限制选择；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测任务的检索消融，不确立一般解释性 |
| [SparQ Attention v1](https://arxiv.org/html/2312.04985v1) | 2023-12-11 | query 驱动通道探测和行读取，减少 KV 搬运而非减少保留位置；2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 稀疏读](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#读取保留与淘汰先问决策时知道什么)，写后通过 |
| [TENPLEX v1](https://arxiv.org/html/2312.05181v1) | 2023-12-11 | 并行规格双映射重分片、定位直接传输及存活副本条件；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35 直接迁移与恢复](../../../../books/part-04-training-system/35-checkpoint.md#resharding-为什么比-load-更难)，不写 |
| [DeltaZip v1](https://arxiv.org/html/2312.05215v1) | 2023-12-11 | 压缩全参微调差值，并用同底座合批与每模型增量分开执行；2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-CONTINUOUS-BATCHING` [Ch46 异权重合批](../../../../books/part-05-inference-system/46-continuous-batching.md#只读权重也可能有合批限制)，写后通过 |
| [SwiftBrush v1](https://arxiv.org/html/2312.05239v1) | 2023-12-11 | 用文本条件和双 teacher 的 VSD 训练一步学生，不准备真实/教师画像数据集；2 + 2 + 3 = 7 | 深入完成 | 仅报告：该配方的成本/质量对照不改变 Ch24 已有少步取舍，[独立证据](../_sources/daily-20231212/EVIDENCE_REVIEW_FIRST_BATCH.md)已核 |
| [Mixtral 技术披露](https://mistral.ai/news/mixtral-of-experts/) | 2023-12-11 | 开放 checkpoint 披露每层 top-2 与活跃参数/总参数不同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：历史工作点，非新增 SMoE 原理或可比 serving benchmark |
| [Path Crawlers v1](https://arxiv.org/html/2312.04657v1) | 2023-12-11 | 用环境奖励切段、浅搜索获取可复用示教路径；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch81 的可恢复文本环境，不泛化开放世界 |
| [Latent Skill Discovery v1](https://arxiv.org/html/2312.04684v1) | 2023-12-11 | 训练时消费理由而在线只以问题召回示例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch74，受限示例选择及模型反侧 |
| [LODS v1](https://arxiv.org/html/2312.04820v1) | 2023-12-11 | 将 2D 去噪先验适配当前 3D 样本，额外求值仍需计费；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 的有限代理评价，不改共享正文 |
| [Apollo's Oracle v1](https://arxiv.org/html/2312.04854v1) | 2023-12-11 | 检索获取候选、辩手自选、共识判定和回答交付分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch82，不把共识认证为真实答案 |
| [BiDiff v1](https://arxiv.org/html/2312.04963v1) | 2023-12-11 | 三维先验与多视图先验联合，从采样中分开后优化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，手选提示与样本质量的有限比较 |
| [PathFinder v1](https://arxiv.org/html/2312.05180v1) | 2023-12-11 | 逐候选扩枝、去冗余并筛下步轨迹；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch79，分支数与验收算力绑定 |
| [Max-Margin Token Selection v4](https://arxiv.org/pdf/2306.13596v4) | 2023-12-11 | 重要修订：全局方向的理论保证限单样本，不变更范数发散；不重复评分 | 深入完成 | 仅报告：Ch4，有限理论纠错，不推一般多头训练 |
| [SmartPlay v3](https://arxiv.org/html/2310.01557v3) | 2023-12-11 | 重要修订：显式展开级别边界和特权观察如何构造；不重复评分 | 深入完成 | 仅报告：Ch66 的评测输入可审计性，不重计既有分级 |
| [Julia CMM v3](https://arxiv.org/pdf/2205.07421v3) | 2023-12-11 | 重要修订：通信 profiler 影响 master/worker 资源选择；不重复评分 | 深入完成 | 仅报告：受测 CPU 集群的实现取舍，不作 GPU 集体通信结论 |
| [RL Dreams v1](https://arxiv.org/html/2312.04806v1) | 2023-12-11 | 冻结二维路径，额外评分梯度只反馈三维表示；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch24，代理美学与几何验收分开 |
| [MVDD v1](https://arxiv.org/html/2312.04875v1) | 2023-12-11 | 局部跨视图深度读边与后段融合分验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，固定视角/物体分布的对照 |
| [Customizing Motion v1](https://arxiv.org/html/2312.04966v1) | 2023-12-11 | 以时空适配和视频正则平衡动作读出与复制；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，受限手势协议，不保证动作泛化 |
| [KBFormer v1](https://arxiv.org/html/2312.05253v1) | 2023-12-11 | 经层级提示识别遮罩字段，按类型读出；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限一般表格的有界对照，不采科学应用 |
| [HuRef v1](https://arxiv.org/abs/2312.04828v1) | 2023-12-11 | 在受测模型集合区分底座一致性与行为相似；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限防御来源评估，不作来源链或授权证明 |
| [Robustly Aligned LLM v2 防御计时](https://arxiv.org/pdf/2309.14348v2) | 2023-12-11 | 重要修订：给出防御评估中两种额外预算的实际计时；不重复评分 | 深入完成 | 仅报告：单卡、有限受测输入的防御费用，不重收旧机制 |

[首批具体材料及排除理由](../_sources/daily-20231212/DISCOVERY.md)记录在过程稿；首批并非整日完整候选表。

## 4. 证据与知识整合

### [ECLIPSE v1](https://arxiv.org/html/2312.04655v1)

§3.3 把 CLIP 空间中的文本到视觉 prior 改为一步非扩散投影并用对比项维持跨模态对齐。蒸馏借用预训练视觉语言表示与对齐，不是让多步扩散 prior 产生教师目标；图像 decoder 仍走扩散。[表 2](https://arxiv.org/html/2312.04655v1#S4.T2)在同数据/decoder 的配对组中比较约 33M prior：MSCOCO + Karlo 的颜色得分 0.5965 对等大小扩散 prior 的 0.4678；CC3M 的颜色项反而略低（0.5421 对 0.5493）。[表 1](https://arxiv.org/html/2312.04655v1#S3.T1)的完整原 Karlo 有更好的 zero-shot FID；5M 高分辨率训练子集 + Kandinsky v2.2 是另一个条件。prior 变小，不是约 33M 的整模型，且质量、数据域与端到端成本不能合并成一个数字。本次没有运行复现；仅保留独立 prior 的局部设计证据。

### [UDiffText v1](https://arxiv.org/html/2312.04884v1)

§3.1–3.3 将被渲染的字串拆成字符 embedding，再用字符分割 supervision 约束局部 cross-attention；推理在多个初始噪声中做短迭代筛选，后续再优化 latent。[表 2](https://arxiv.org/html/2312.04884v1#S4.T2)在合成图像重建上的 sequence accuracy 按累积设置为 8、40、54、65、76%，不是各项独立边际收益。§4 结果只适用短字串、受测场景文本及识别器；[§5](https://arxiv.org/html/2312.04884v1#S5)明确当前实现适用至约 12 字符，简单背景也可能失败。不能用字符正确率替通用感知质量，refine 还增加多次去噪/优化成本，未用等延迟对照上提结论。

### [KwaiAgents v1](https://arxiv.org/html/2312.04889v1)

[§3.2 式 1 和 §3.3](https://arxiv.org/html/2312.04889v1#S3.SS2)把生成模板和已有模板在同一小组查询上运行，用 GPT-4 比较其输出接近程度，每题取最接近参考，再跨题平均设阈值。通过的模板与其它模板用于制备 agent 示教，再和一般指令数据混合 SFT。它是候选数据的过滤代理，参考模板和评分器并不独立，最接近一个参考也不是任务成功或安全。 [§4.4](https://arxiv.org/html/2312.04889v1#S4.SS4)排除开源模板后 Baichuan2-MAT 在 KAgentBench 综合分 38.49→35.27；不是拆除筛选阈值或配平等量数据的实验。[表 4](https://arxiv.org/html/2312.04889v1#S4.T4)是另一个人评任务分母，不能相减归因给模板验证；简化系统同时替换记忆与工具，也不能归单模块。只保 Ch29 的局部筛选和证据限制，旧卡已述 MAT 家族、工件与概要不重复。

### [EE-LLM v1](https://arxiv.org/html/2312.04916v1)

[§4.1 式 3、图 2](https://arxiv.org/html/2312.04916v1#S4.SS1)把 stage 本地出口 loss 加上接收梯度与 stage 输出的内积，接收梯度视为常量。这样只沿已有边界传回同形梯度，而不是把每个出口的梯度分别发过各 stage；不声称本地算力为零。[图 4 / 表 1](https://arxiv.org/html/2312.04916v1#S4.T1)的 7B、PP4/TP1/DP1、microbatch 2/global batch 128、长度 2048，在作者 A100 80GB 训练环境中，标准 / 直接加入两个出口 / 推迟出口计算且重分配出口为 17.75 / 17.93 / 17.79 s 每轮，peak 62.27 / 67.42 / 62.27 GB。不能由这个配置推出任意出口与训练阶段开销不变。

[§5.2 / §6.3](https://arxiv.org/html/2312.04916v1#S5.SS2)把浅层生成的 token 尽早送回首 stage，当前 token 仍继续跑完整后段补齐 KV；收益来自与随后 token 的浅层计算重叠，不是少算深层。[§7.2 图 9/12](https://arxiv.org/html/2312.04916v1#S7.SS2)在 4×A100-40GB、未做微调/对齐的 1.3B/7B 与 greedy 阈值设置下对比摘要等任务。在同一 7B 的 XSum/CNN-DailyMail，PP4 早退流水快于 TP1 的 KV 重算，但慢于 TP4 重算。没有所需互联、额外请求重叠或质量阈值不合适时保留固定深度；不声称生产吞吐、并发、tail SLO（未披露可复建的线上设置），也不把浅层实际输出当成经深层验证的同分布输出。

### [Zoology v1](https://arxiv.org/html/2312.04927v1)

[§3](https://arxiv.org/html/2312.04927v1#S3)显示，模型能解合成末端单次查询，未必能同时在序列各位置读回不同键值；MQAR 增加查询数和位置变化。作者用同版 Pile 子集按历史关联命中分别计算，不把子集等同所有 token。§4 的渐近结论受 BaseConv 模型假设、任务和复杂度定义限制，不推广到任意 recurrent 模型。[表 2](https://arxiv.org/html/2312.04927v1#S5.T2)在约 2.44–2.46 TFLOPs 的一组下，注意力 / BaseConv / learned-selection hybrid 的 overall PPL 是 11.01 / 12.90 / 11.06，AR 子集为 2.16 / 8.68 / 3.20。随机选择的 overall PPL 为 12.13；较大组的随机选择还劣于 BaseConv。有限位置选择可以减少缺口，亦不等每个回读等价；算术量或 PPL 不代 wall-clock。Books 见 §5。

### [R-VLM v1](https://arxiv.org/html/2312.04931v1)

§3.2 的提议是用编码问题在已保留的 chunk 表示里选择 5 份完整视觉 token，而非一开始把全视频池化成交付给 LLM 的单一摘要。以冻结 CLIP、7B Vicuna 和同样指令数据，[表 3](https://arxiv.org/html/2312.04931v1#S4.T3)的学习检索与均匀取块各用 340 视觉 tokens，WildQA 64.82% 对 61.23%，QaEgo4D 32.51% 对 31.57%；支持这些设置下的局部检索收益，不等任意时间跨度可回读。[附录 C](https://arxiv.org/html/2312.04931v1#A3)测单 A100 上 120 个约 60 秒 Social-IQ 2.0 视频，视觉特征提取约 0.14 s，检索 5 块再送入 LLM 的合计阶段约 2.42 s；后者不是 LLM 单独耗时。固定送入 LLM 预算不能抹掉更长视频的前级编码、索引和低召回代价；附录 D 的正确取块仍答错样例也不支持检索的因果忠实性保证。

### [SparQ Attention v1](https://arxiv.org/html/2312.04985v1)

[§3](https://arxiv.org/html/2312.04985v1#S3)先按当前 query 幅度挑通道，在整条历史上读 K 的窄列粗打分；再读取高分和保底近邻的完整 K/V，以精确子集 attention 与全局 V 均值按近似剩余质量组合。压缩的是本步读流量而非历史保留大小；[附录 E](https://arxiv.org/html/2312.04985v1#A5)提出同一份 K 按两个方向存储以避免非连续读取，基准 K/V 同宽情形多 50% KV 容量，且有额外 K 写入。[§4 表 1](https://arxiv.org/html/2312.04985v1#S4.T1)讨论 Llama 2 7B/Pythia、约 1,000–2,000 token 作者任务；不能说无损，例如 Llama 2 7B 的 SQuAD 从 dense 76.9 到 1/8 下 70.2。读流量比并非 kernel 或端到端速度，实际带宽/吞吐还依赖设备、数据布局、batch、检索和尾部质量。Books 见 §5。

### [TENPLEX v1](https://arxiv.org/html/2312.05181v1)

[§4.3 算法 1](https://arxiv.org/html/2312.05181v1#S4.SS3)对比旧/新并行规格的切片、分组和设备映射：只切合并变化的片段，新增分组，发生 owner 变化时再移动。从 tensor store 取本地或远端片段，写出新 GPU 各自能恢复的 checkpoint；模型/优化器状态与数据分区、进度都要纳入恢复边界，不等于仅重读权重，也不是不停机迁移。[§6.2–6.4](https://arxiv.org/html/2312.05181v1#S6.SS2)在最多四节点 × 四 RTX A6000、节点间 100Gb/s IB 的本地环境中，GPT-3 XL 的模拟 16/8/4 卡配额下，有 PP/MP/DP 可重配版本 409 分钟达到 DP-only 538 分钟的同 loss；后者因固定并行规格在 4 卡停训。另一个同规格 8→8 的中心存储对照，比照有无单 worker 瓶颈，不能与上述同 loss 耗时混报。故障模拟中的幸存完整同一步副本能避开过期 checkpoint 的重放；无完整副本时仍回退，且实验假定平均丢 50 步。有限配置的 loss 走势不是逐步或位级轨迹等价；不同 batch、RNG、进度失配必须重新验收。

### [DeltaZip v1](https://arxiv.org/html/2312.05215v1)

[§4.2–4.3](https://arxiv.org/html/2312.05215v1#S4.SS3)对同一底座的全参微调差值做低比特量化及可选稀疏化，推理让同底座共享一个 matmul，分开执行随模型切换的低精度差值，再合并激活；差值不是训练得到的低秩 adapter。替代做法是先展开并把差值加回权重后再服务，少维护低比特 kernel，却增加展开/驻留成本。[表 2](https://arxiv.org/html/2312.05215v1#S6.T2)在 OpenLlama-3B 和 Pythia-2.8B、相同校准样本下对比完整模型、直接压缩、差值压缩与特定 q/v LoRA。含真实下降，例如 Pythia NI-372 的 94.23 到 78.29（2bit/75% 稀疏）；同设置不能用正文概述的最大下降替代逐任务表，不证明对任意任务无损或胜过所有 LoRA 设置。

[§6.2](https://arxiv.org/html/2312.05215v1#S6.SS2)原型是 3B、单 RTX 3090、外置于 GPU 的 NVMe 读取约 2.1GB/s；40 秒合成 Poisson 轨迹，按作者 0.75/3/6 到达率、生成 64/256/512 tokens，输入长度方式来自 Chatbot Arena，模型分配用 trace 名称轮转。主 SLO 对手为按需加载完整模型的普通 HF 方案，不能宣称对现行调度引擎的比分；[图 10](https://arxiv.org/html/2312.05215v1#S6.F10)同原型比较显示混合 matmul 的合批收益集中在较短输出，长输出时注意力主导而两路吞吐趋近。容量目标需算上共同底座、delta 读/解包与独立 KV；模型或差值身份不可混，评级不替代质量与延迟回归。

### [SwiftBrush v1](https://arxiv.org/html/2312.05239v1)

§3.2 用文本 prompt、固定扩散 teacher 和额外 LoRA teacher 定向训练一阶段 student，不需要输入真实图像训练集，仍有双 teacher 计算和文本样本预算。[表 1](https://arxiv.org/html/2312.05239v1#S4.T1)的 COCO-2014 30K：一步 FID / CLIP 为 16.67 / 0.29，25 步 SD 2.1 为 13.45 / 0.23，InstaFlow 的 13.10 为另稿来源，不能按逐点同协议归因。[§6](https://arxiv.org/html/2312.05239v1#S6)作者在 A100 40GB、batch 1 的样例把 25 ms UNet 与 10 ms 文本编码、5 ms VAE 分账；另以 65k 更新估约 4.11 A100 GPU 日，不含 teacher 的原预训练。保留作者 [§5](https://arxiv.org/html/2312.05239v1#S5)的一步不支持质量由更多采样步数买回的约束，不从少一步推出整个服务质量无损或同比加速。仅报告局部配方与代价。

### [Mixtral 技术披露](https://mistral.ai/news/mixtral-of-experts/)

原作者披露每层选择两个专家、约 46.7B 总参数/12.9B 活跃参数；[官方链接的同期公开记录](https://hacker-news.firebaseio.com/v0/item/38598559.json)把正文可见钉在 12-11 08:01:29Z 之前。[Base 的同窗版本](https://huggingface.co/mistralai/Mixtral-8x7B-v0.1/commit/5802963a855a4bbe1c7c0bad462759cc4c0cb1d5)与 Instruct 的具名发布同属该家族，不能重计更早的磁力链权重开放。活跃参数是近似每 token 计算量口径，不能直接用作权重驻留、跨设备通信或端到端服务成本。作者所称速度比较未披露足以重建的硬件、精度、序列、batch、并发与服务 SLO 匹配条件（Not Disclosed），不采用该倍数。此处只留官方披露的受限工作点，不改既有 MoE 路由论证。

### [Path Crawlers v1](https://arxiv.org/html/2312.04657v1)

§§2–4 将文本 simulator 中已有奖励切成阶段，按动作组浅搜索，开发组选择可迁移示教路径，另以 100 个不同变体评测；不是在最终测试任务反复试路线。T1 自监督/专家总体 .64/.72，TWC .89/.90 但平均步数 15/6；约 500 个有效动作/步时枚举未能越过三步。必须付环境回放、奖励可见性与候选宽度，保人工示教和更小动作空间作为退路，不外推到真实系统执行。

### [Latent Skill Discovery v1](https://arxiv.org/html/2312.04684v1)

§§3、5–6 训练时借题与理由形成表示，上线以只见问题的映射召回示例；Retrieval-R 见题目真理由，仅是 oracle。T1 Spider 的 GPT-3.5 Turbo 49.9→53.0，而 text-davinci-003 50.2→48.6，不授普遍提升。200 条人标 t-SNE 不证明因果技能；嵌入、潜空间训练和 prompt 预算仍付费。只用跨模型反侧来限定本次选择策略。

### [LODS v1](https://arxiv.org/html/2312.04820v1)

§§3.3–3.7 以可更新嵌入或 LoRA 适配二维去噪先验，再给三维表示监督；相对 SDS 多一次 U-Net 前/反向，合并前向有退步。§4 T3Bench 单物体综合评分，嵌入/LoRA 52.3/51.3，ProlificDreamer 49.4；非等求值预算、真实几何或对所有渲染后端的结论。先计每实例适配和渲染，预算不合时保原 SDS 等基线。

### [Apollo's Oracle v1](https://arxiv.org/html/2312.04854v1)

§3 让检索只提供候选，辩手各自选证，judge 判断达成一致，summarizer 提交答案；后一阶段没有独立真值。§5.2 Fig.4 追加 Wikipedia 在 NQ 反降 2.0 点；Fig.5 保入口、开关各自自选证据是另一消融；最终 QA、GPT-4 判分与分类各自分母不同。检索源噪声、各角色轮次与调用收费不配平，不据此说多代理总优。

### [BiDiff v1](https://arxiv.org/html/2312.04963v1)

§§3–4 把三维几何先验和二维多视图条件双向约束，ShapeNet-Chair 去先验/随机初态图例不能充当三维真值。T1 的 50 个手选提示，作者的 CLIP R-Precision/计时分别是纯采样 .79/40 秒、后优化 .85/20 分钟，ProlificDreamer .83/3.4 小时；不要拼接纯采样的时间与后优化的质量。未验其他对象分布、renderer 和端到端延迟。

### [PathFinder v1](https://arxiv.org/html/2312.05180v1)

§§2–4 给候选下一步扩枝，用约束去冗余，再按受测 scorer 剪枝，不是简单从完整答案中择优。作者所测 LLaMA-7B 至少分叉 8 才优于端到端；GSM8K T2 batch 16、buffer 8 下 0.8→5.3 GPU 小时，不是同资源或单请求时延。判断依赖节点选择和评分器；预算或可靠性不足时保直接解答及已验搜索。

### [Max-Margin Token Selection v4](https://arxiv.org/pdf/2306.13596v4)

[v3 §2.1](https://arxiv.org/pdf/2306.13596v3#page=5)与 v4 同节相比，A/B 和步长等约束仍在；范数发散结论不变，但从任意初始化趋向全局 max-margin **方向**只保 `n=1`（样本数，不是头或 token 数）。App. E/Fig. 8 的固定线性头 logistic ERM 以 `n=T=d=2` 分出全局、局部方向，不能由其推任意初始化的多头网络结论，也不把方向更正说成范数定理被撤回。

### [SmartPlay v3](https://arxiv.org/html/2310.01557v3)

[v2 附录 A/B](https://arxiv.org/html/2310.01557v2#A1)已经按游戏列能力和等级。v3 §2 更明确说明等级及规则数边界，附录 B 说明 Minecraft 的文本化方向观察来自特权环境结构，不是模型从像素自己定位。只收评价输入权限与等级定义的可审计差异，不证明首次实现、重新运行结果或真实环境可比性。

### [Julia CMM v3](https://arxiv.org/pdf/2205.07421v3)

[v2](https://arxiv.org/pdf/2205.07421v2)已有 tiling/调度。v3 §§3.6–4 的通信 profiler 用于选择 master/worker 资源，Fig.3 六节点 Markov 的 3.4→2.2 秒同时改了 master 实例；T4 分实际与预测，不能把变化归一开关。保通信占比、规模拐点、配置与 CPU 集群边界，不外推到 LLM 或 GPU collective。

### [RL Dreams v1](https://arxiv.org/html/2312.04806v1)

§3/式(4–7) 在原 SDS 路径外，对渲染一阶段去噪后的美学反馈计算额外梯度。冻结二维扩散模型，更新 renderer 对应三维表示，不是用 RL 直接微调二维基模型。T2 三个提示，每对象取二十个渲染角度；仅 AES→DDPO+AES 的 cactus 美学/CLIP 为 4.98→5.14、27.25→31.29，tulip 反退 5.21→5.07、32.61→31.58。角度不是独立对象，代理非人评、网格或几何真值。仍须计渲染、去噪、额外评分和梯度成本，Ch24 仅保当期对照。

### [MVDD v1](https://arxiv.org/html/2312.04875v1)

§3 用当前带噪深度约束相邻视图的极线片段读边，再以深度差筛不相容位置；去噪后的深度融合是另一项，§3.3 只在最后 20 步启用。附录 E/T6 的 ShapeNet chair、八视图 128² 下，自回归/同时生成的 1-NNA CD 为 70.23/57.90，EMD 68.13/54.51；不是几何误差百分比，也不是融合开关的孤立实验。反投影、可选网格与局部遮挡另验，不用点密度、相机条件或样本分布推真实几何或世界状态。仅报告。

### [Customizing Motion v1](https://arxiv.org/html/2312.04966v1)

§§3–4 用样例视频与文本标识配对运动，调空间 K/V、时间层和粗噪声训练采样，并以真实相关视频正则。ZeroScope/A100、batch 1、最多 3,000 步，Jester 五类各十条训练视频；T2(c) 训练或冻结指定 token 的动作分类代理为 75.5/70.6，复制代理 22.7/8.7，采用后者。T2(e) 无正则复制更少同时动作代理大跌，不把两组最佳值拼成一次试验。样例、适配、求值与采样均计，不从手势分数推出普遍动作或真实控制效果。

### [KBFormer v1](https://arxiv.org/html/2312.05253v1)

路径编码保字段身份，可见字段给注意力上下文，逐轮只让类型解码器恢复遮罩字段。一般表格 T3 以合成数据训练 GBDT、真实留出评价，每法五份合成集、各十次训练；对 TabDDPM，Adult F1 .800/.795，Churn .742/.755，FB-Comments 的 R² .687/.713。该比较同时变模型与噪声，不单归因层级编码；下游指标也不认证隐私或每字段值正确。付 schema 转换、生成、重复训练费用，不采用论文的科学任务。

### [HuRef v1](https://arxiv.org/abs/2312.04828v1)

只采用来源审计边界。受测等规模模型中分别评价共同底座与独立预训练模型的权重来源一致性；比较的是一项特定度量，不是交互行为是否相似。这个评价依可访问模型工件和已知对照，不是未见模型的认证阈值，不证明拥有权、授权、完整来源链或恶意。根据[独立回执](../_sources/daily-20231212/EVIDENCE_REVIEW_TERMINAL_BOUNDARIES.md)不纳任何可操作的构造或规避做法，仅报告。

### [Robustly Aligned LLM v2 防御计时](https://arxiv.org/pdf/2309.14348v2)

[父版 v1](https://arxiv.org/pdf/2309.14348v1) §4.5 已讨论费用。v2 Appendix H 新报单 RTX A6000、150 条受控样本（普通推理最大生成 1,000 token）的额外防御计时。Vicuna-7B-chat-HF 普通平均 20.97 秒/条，两种额外预算分别为 +3.93、+9.26 秒；Guanaco-7B-HF 分别为 30.36、+3.76、+12.84 秒。两个增量均相对普通基线、不能相加；不代吞吐、生产尾延迟或防御有效性证明。只采用[确版费用回执](../_sources/daily-20231212/EVIDENCE_REVIEW_TERMINAL_BOUNDARIES.md)，不采测试输入、操作或复现，不写 Books。

## 5. 缺口与下一步

- 本窗终态保留项：§2 的历史目录缺件只凭可枚举同期目录、可定日具名技术原件或 Seed 缺失实体按源重开；Expo/教程只凭具时标的可采技术增量重开；混元仅经明确授权恢复。外部保留均不用于正面证据、Books 或无遗漏断言。
- [末轮四项证据](../_sources/daily-20231212/EVIDENCE_TERMINAL_VISION.md)与[防御边界和终筛回执](../_sources/daily-20231212/EVIDENCE_REVIEW_TERMINAL_BOUNDARIES.md)已消费；N119/R435 只保防御度量，N125 不重计。[Cross 定点终处置](../_sources/daily-20231212/TERMINAL_ADMISSION.md#cross-定点终处置)中 X291 同会正文无可另收差额，[X300 独立回核](../_sources/daily-20231212/CROSS_POST_X300.md)只保非同构投影仍未解决的理论边界，两者均代表排除。
- KwaiAgents 已[独立证据通过](../_sources/daily-20231212/EVIDENCE_REVIEW_TERMINAL_BOUNDARIES.md)，仅报告模板过滤，若恢复 12-08 同核心全文只重开这一家族。N59 早公开去重、N64/R433 代表排除已独立抽核，不扩写攻击材料。
- 外部定日保留：[Audiobox 独立回执](../_sources/daily-20231212/AUDIOBOX_TIME_REVIEW.md)的官号帖对象是 `2023-12-11 17:03:35.553Z`，另一报道为 `18:50Z`，均晚于 `16:00Z` 右界；两者不排除原文更早公开，无时区片段和后来 arXiv 不填补此缺口。不入候选或 Books；只凭本窗可访问的同核心原件/制品快照，或带时区且明确原文或制品已公开的作者记录定点重开，不再检索同两条证据。
- 定点完成：Mixtral 官文区分同窗制品包装与更早权重；LLM360 [合作新闻稿时刻](../_sources/daily-20231212/DISCOVERY.md#出版时钟及会议子段复取)实为 BJT 12-12 00:00，恰出窗，作者博客若有窗内公开原件才重开。[六篇新稿、三项重要修订的独立准入和证据](../_sources/daily-20231212/CALIBRATION_LATE_PAPERS.md)已核入 §3/4，分母及确版链接保持，均仅报告。
- 本轮 Books 已闭：[采用范围](../_sources/daily-20231212/BOOKS_ADOPTION.md)与[独立实际写后](../_sources/daily-20231212/BOOKS_POST.md)确认四处写入及 TENPLEX 不写。Ch35 已有直接迁移的可读性条件、完整状态缺失时的 checkpoint 退路；既有邻段不是 TENPLEX 实现。此回执不替后续候选或整日复核。

## 6. 复核

复核者：Goodall（非本日报作者，非本轮 Books 写者）

结论：通过

- 实核报告路径与 BJT 来源窗 12-11、14 条每日来源及 OpenReview/llama.cpp 两条触发。两份真实 arXiv 榜 289/34/188；这是栏位数，不是通读。对照早晚榜、26 个唯一家族同 URL 对应 §3/4（含四个重要修订）、同期引用的 Mixtral 官文与更早制品、LLM360 右界及 Audiobox 外部时间隔离；不以元数据替可见范围。
- 合并[首批准入](../_sources/daily-20231212/CALIBRATION.md)、[首批证据](../_sources/daily-20231212/EVIDENCE_REVIEW_FIRST_BATCH.md)、[六新三修订](../_sources/daily-20231212/CALIBRATION_LATE_PAPERS.md)、[末轮四篇](../_sources/daily-20231212/EVIDENCE_TERMINAL_VISION.md)及[末轮防御边界](../_sources/daily-20231212/EVIDENCE_REVIEW_TERMINAL_BOUNDARIES.md)。回核 R-VLM 的实现环境、ECLIPSE 的 prior 口径、Kwai 的独立验证边界、N119/R435 仅防御范围。代表抽核新榜 N46/59/64/104/125/168/217、Cross X291/297/300/301/302/305/308/319、Replace R433/435/481，并复用其余纠错/安全/重要修订分批回执。X291 arXiv v1 的 T1/T2 与作者所取同会正文的统计条件、agnews 对照相合，不从 IBM 12-10 标签推精确时刻；X300 的非同构条件没有写成已解决。未逐项重看主题外论文或不可读目录。
- [Books 实际写后](../_sources/daily-20231212/BOOKS_POST.md)确认 Zoology、EE-LLM、SparQ、DeltaZip 四处落盘，TENPLEX 为已有覆盖，无新增写入；终稿四处采用和版本一致。§5 已隔离外部证据的精确恢复条件，无普通未完成项。机器 V3 仅核结构与一致性，不代上述语义判断。
