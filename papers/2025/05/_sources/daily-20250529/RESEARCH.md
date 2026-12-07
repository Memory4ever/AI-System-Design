# 2025-05-29 Daily — 2025-05-28 北京时间来源记录

只覆盖北京时间 2025-05-28（UTC 2025-05-27 16:00 至 2025-05-28 16:00 左闭右开）；检查开始于 2026-11-23 下午（UTC+08:00）。未从旧 Weekly 反推。来源、题摘、必要正文、Books 及独立验收分开。

## arXiv 公告原件

[Internet Archive availability](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20250528100000) 返回 200，精确取回的[官方 cs/new 原 HTML](https://web.archive.org/web/20250528100311id_/https://arxiv.org/list/cs/new) 页头为 `Showing new listings for Wednesday, 28 May 2025`。抓取时间为 10:03:11 UTC，不是论文发布时间；原响应 SHA-256 `9f3e3ab2a082a175758b74e8d5664a3c934c2484d15dcfd21c93e03bc647515e`。单页 New 675、Cross 69、Replacement 498，共 1,242 个**列表条目**，非研究候选或全面题摘审阅分母。依[当时官方日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，周二 20:00 EDT 批次进入北京时间周三；用日榜分区、位置和事件身份归属，不用 arXiv abs 的提交字段替代公告。

检索停止点为该日榜唯一页面：针对 attention/KV、speculation/verification、low precision/kernel/training、long context/latent reasoning、LoRA/PEFT、MoE/routing、video DiT、world/VLA、agent evaluation 和 tool/memory 取标题线索，人工结合明确机制、上下文与分区选取原始题摘；title 表达式是一层发现工具，并不构成准入条件。New/Cross 去重；Replacement 仅核有题摘、重要信号或同一具名事件，不因整份宽列表可访问就逐条审 498 个版本。补线索为 [Hugging Face 05-28 日榜](https://huggingface.co/papers/date/2025-05-28) 的头部相关标题（止于 GraLoRA 区域）和具名/日期主题搜索；不以社区日期、推荐或排序立项。

## 第一批与代表性排除

- 正项：[#107 FOG v1](https://arxiv.org/abs/2505.20524v1)（block 内 FP8 GEMM 和网络拓扑边界）、[#40 GraLoRA v1](https://arxiv.org/abs/2505.20355v1)（矩阵网格本地化低秩更新；核参数预算）、[DeepSeek-R1-0528](https://www.deepseek.com/zh/news/r1-0528/)（正式 API 能力与权重/训练披露分开）。独立准入校准：本次主复核者 `/root` 已读原始入口并通过首批；明确 FOG 不是全算子 FP8，GraLoRA 的 entanglement 属作者解释，DeepSeek 不能从能力公告推断所有先前服务或模型不支持此能力。
- 范围外：[#1 FMEnets](https://arxiv.org/abs/2505.20300v1) 为反应器设计的物理建模，不对应大模型系统问题；[ScienceBoard](https://arxiv.org/abs/2505.19897v1) 为暂停范围内的科学工作流 Agent 评估；不恢复其具体任务。后者 arXiv v1 提交 05-26 12:27:27 UTC，[登记](https://api.datacite.org/dois/10.48550/arXiv.2505.19897) 为 05-27 03:53:19Z，也非本窗首次公告。
- 理由不足：[#5 Making Sense of the Unsensible](https://arxiv.org/abs/2505.20305v1) 说明 XAI 治理维度与研究规划，题摘未给能另验的机制、反证或实施约束；[#15 Reinforcement Speculative Decoding for Fast Ranking](https://arxiv.org/abs/2505.20316v1) 对象是预算约束下 IR/推荐的排序列表修改，独立于通用 token verifier 设计，不据相同名称加入模型解码条目。
- 日期去重：[SynLogic v1](https://arxiv.org/abs/2505.19641v1) 提交 05-26 07:59:36Z，最早规则 05-27 00:00Z；[arXiv DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2505.19641) 2025-05-27T03:47:07.000Z（arxiv.content、findable）同为北京时间 05-27。作者在 Hugging Face 的 05-28 社区提交不能重置首正文日。窗内 #1160 为 [v2](https://arxiv.org/html/2505.19641v2)，定点比对 v1/v2 摘要、方法/实验与末尾：观察到删除会议 checklist，而非本窗换机制；当窗作者仓[加引用](https://github.com/MiniMax-AI/SynLogic/commit/ac6f6c28ba05b8b2f29b6d3d2699d196ac222d7a)与[删占位 README](https://github.com/MiniMax-AI/SynLogic/commit/a75325a21be61648aadd578c4c51bcf0942bcb8a)没有新增数据或训练接口，不重列。
- 日期去重：[05-28 Seed BAGEL 博文](https://seed.bytedance.com/en/blog/seed-research-bagel-the-open-source-unified-multimodal-model-an-all-in-one-model) 不是首发。[官方仓库 News](https://github.com/ByteDance-Seed/Bagel#-news) 区分 05-20 网站/demo/checkpoint/报告发布、05-23 训练指南及 05-24 Gradio；[论文 v1](https://arxiv.org/abs/2505.14683v1) 已披露统一理解生成、交错数据和世界建模示例。当前只将 05-28 博文作解释入口，不移日期。

## 其他原始入口和停止边界

- Google [Research Blog 2025-05](https://research.google/blog/2025/05/) 完整月页在 05-23 即结束；另查 [DeepMind blog](https://deepmind.google/blog/) 与限定官方域的模型/训练/推理主题发现。未恢复历史 publication 目录切片，不能从 blog 月页证明无论文。按用户授权停止具名 OpenReview 原件及同一材料替代路线，不查询其标题或以本窗正面证据使用。
- [OpenAI Research](https://openai.com/research/)、[Anthropic Research](https://www.anthropic.com/research)、[Meta FAIR](https://ai.meta.com/research/) 均返回内容；各做一次限定官方域、日期邻界和 LLM/reasoning/agents/model/evaluation 技术主题搜索。当前首页不能覆盖目标日历史目录，仅记录具名落窗结果与限制。
- [Qwen blog](https://qwenlm.github.io/blog/)、[Z.ai Research](https://www.zhipuai.cn/zh/research)＋[release notes](https://docs.z.ai/release-notes/new-released)、[ERNIE blog](https://ernie.baidu.com/blog/zh/)、[MiMo](https://mimo.xiaomi.com/)、[MiniMax](https://www.minimax.io/blog)／[中文目录](https://www.minimaxi.com/blog) 取实际入口并定点查目标日期/model/training/agent release；首页或索引的历史范围不完整，不据无命中断言全天无新材料。MiMo 当前官方入口有 05-12 发布线索，非本窗；Z.ai 搜索遇 05-28 用户下载 issue，不是维护方发布或机制修订。
- [Kimi Platform Blog](https://platform.kimi.com/blog) 和 [MoonshotAI Kimi-Audio PR 103](https://github.com/MoonshotAI/Kimi-Audio/pull/103)：实际合并 2025-05-28T15:48:28Z（北京时间 23:48:28），merge `66b406ec3d5443ed0b322ebfac449f633a65aed2`。原始 [files](https://api.github.com/repos/MoonshotAI/Kimi-Audio/pulls/103/files?per_page=16) 共 12 文件，读取 README、infer、API、prompt manager 的相关差异；不是只是改文档，也不是模型权重发布。历史 Kimi Blog 完整日目录未恢复。
- [DeepSeek 公告](https://www.deepseek.com/zh/news/r1-0528/) 和 [API 说明](https://api-docs.deepseek.com/news/news250528/) 同署 05-28。[作者权重仓历史](https://huggingface.co/api/models/deepseek-ai/DeepSeek-R1-0528/commits/main) 初始空壳 05-28 09:46:42Z；观察到上传大文件较早批为 05-28 17:42:59Z（已是北京时间 05-29），`Release DeepSeek-R1-0528` 模型卡提交为 05-29 11:37:44Z。不能据公告链接反推北京时间 05-28 权重齐全或卡正文已可读。
- [Seed 月内前沿目录](https://seed.bytedance.com/en/blog_list/frontier-research) 止于 BAGEL 及相邻公示条目；未恢复全部当日技术发布历史。腾讯混元相关入口及替代渠道遵用户指令完全停查。

## 后批审阅索引及抽样排除

独立日级抽查：重放同一原件，SHA 与上文一致；原 22 个 New 和 1 个 Replacement 的身份、顺位全部对上，未发现相邻窗口重计。对本地恢复的 24 份精确 HTML，仅核所引方法、实验表和受影响的 v1→v2 附录，不扩大到当期所有版本。按可替换的系统机制再抽查同页其他题目，定位以下实质疑似漏项，不能以原冻结通过替代补核：

- #44 [VSCBench v1](https://arxiv.org/html/2505.20362v1) §§3.1、4.2–4.3、5.3：匹配语义外观、分别计算误放与误拒，核查模态转换使文本侧通过率失去代理资格。指标由模型判 warning/refusal，≠现实安全/危害或毒性，无需复述攻击内容。Ch66 本有“安全题集还应交叉改变表层敏感线索与任务后果”的双向测试。
- #342 [CogCalib v1](https://arxiv.org/html/2505.20903v1) §§3–5、F.6：依 NLL 代理把已知与未学样本分开使用校准项，而不是一刀切收窄置信度；等大小比例控制、单项或随机校准的反退有价值。NLL/早期正确不能证明真实内部知识，包含任务式样式适配，ECE 与事实判断不同。仅采用非医疗通用 QA 的方法与证据边界，不采用整体百分比。
- #442 [Why Distillation can Outperform Zero-RL v1](https://arxiv.org/html/2505.21067v1) §§2–4、对应方法与比较表：同一类 Qwen2.5-32B 底座下的小量教师示例与既有 zero-RL checkpoint 局部比较，可质疑“没有大量 RL 就不能获得可见的替代解法”；筛样、预训练和反馈预算不严格匹配，词频/自动标注是迹象而非中间认知机制。
- #445 [DualParal v1](https://arxiv.org/html/2505.21070v1) §§3–4、Fig.3/T1：分帧块且分层，使相邻块在不同噪声阶段推进；前块特征缓存只减少该份发送，仍有 P2P、启动/排空与长程连续性义务。Wan2.1-1.3B/14B、480p/720p 的各具体点不能合并外推；峰值显存是卡间最大值非合计，“无限”不证无限连贯、逐帧等价或生产时延。
- #655 [CAAC v1](https://arxiv.org/html/2505.21472v1) §§3.4、4、T1–2：视觉区域统计标定后的重加权与低置信时另做生成期 readout 干预是两条不同控制；匹配 LLaVA、InstructBLIP、CHAIR/AMBER 后仍需看 recall 与输出长度。低置信是代理，不是事实判定；不能把幻觉项下降作同等信息量、端到端速度或通用安全保证。

上述五项由初稿复核者对照当日精确 v1 补入正文；待另一未写稿的复核者核新增证据、书稿处置和日级状态，不互相代签。其余候选原始证据保持有效。

下表数字是可回查原公告行的 `#item`，不是新建评级。每件候选的证据位置与限缩集中在[报告 §4](../../29/README.md#4-证据与知识整合)。

| 主题 | New 具名行 | 处理 |
| --- | --- | --- |
| KV、speculation、推理量化与执行 | #27 20334、#71 20438、#263 20776、#299 20839、#364 20932 | 当窗候选 |
| 可学习参数、训练/后训练 | #28 20335、#36 20347、#40 20355、#107 20524、#162 20633、#200 20686 | 当窗候选 |
| 生成、VLA、world、MoE | #38 20353、#356 20922、#426 21036、#511 21200、#620 21411 | 当窗候选 |
| 预算、Agent/评价、latent reasoning | #22 20325、#55 20411、#105 20522、#156 20625、#193 20674、#669 21497 | 当窗候选 |
| 具名重要修订 | #1064 13697v2 | 有新增长度切片及 held-out 结果；不重复计分 |

- 对比例子：[RAG 临床建模 #17](https://arxiv.org/abs/2505.20320v1) 以临床 NLP 任务验证具体流水线，不将领域工作负载的 token 节省纳为普适机制；[ChatGPT 教学 #24](https://arxiv.org/abs/2505.20329v1) 是教育应用；未用该结论推断模型训练或系统行为。
- 同核心修订代表：#1079 [DeepCEE v2](https://arxiv.org/html/2505.15536v2) 与 [SpanTrain v1](https://arxiv.org/html/2505.15536v1) 原题摘与图文骨架的变化主要是改名；拓扑/设备 profiler、并行计划和动态适配同核，不以版本号另收。#1109 [QwenLong-L1](https://arxiv.org/abs/2505.17667) 同家族的当期摘要未提示重要变更；未把替换当首发。#1156 TailorKV、#1159 Latency-Aware Test-Time Scaling、#1045 SoftCoT++ 的固定 v1/v2 题摘与具名方法/评价图表标题未提供足以重开的信号；只查这些证据面，不声称逐字无变化。
- 窗外：具名[MemOS 短稿](https://arxiv.org/abs/2505.22101v1) 提交 05-28 08:27:12 UTC；最早公告 05-29 00:00Z，[登记](https://api.datacite.org/dois/10.48550/arXiv.2505.22101) 05-29T02:08:38.000Z（arxiv.content、findable）。两界为 05-29 BJT；较后作者材料口径中的“May 28”不能证明另有本窗可核全文。只作 05-30 日报定点路由。
- 独立 Ch28 POST 已核正文、前后文与源：写后实际章节 SHA-256 `b9eb42950e55363a0216f8f09d616f74d069ed6292f8131d1540aa355361cd65`，锚定正文家族注 `SF-2025-ARXIV-2505-20524`。作者与独立复核者已区分；不代签整日报核验。
