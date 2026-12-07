# 2024-03-12 Daily：发现与日期依据

窗口仅为北京时间 2024-03-11，检查于 2026-12-03 07:43–07:57 +08:00。未用 Catchup、Weekly 或其他日报反推候选。

## arXiv 原榜与停止点

[官方 Computer Science 新公告历史快照](https://web.archive.org/web/20240311041739id_/https://arxiv.org/list/cs/new)，榜头 **Mon, 11 Mar 2024**；原页 New [1–368]、Cross-list [369–404]、Replacement [405–636]，SHA-256 `e4f9d04be135df0a04389c03d0f8e8ed676bb21114c8ed3b9af1358c166770ab`。公告日期不同于 Abs 提交日；快照 UTC 04:17:39 也不是发布日期，按榜头及纽约公告批次确认本次归属北京时间 03-11。三段都检至各自末项；总数只说明宽榜对象，范围外未建队列。按 arXiv ID 合并机构页与项目页；独立判断 release、论文和 replacement。

- `cs.CL/LG/AI`：LLM/LM、Transformer、预训练/续训、长上下文/位置/稀疏注意力、偏好/指令、评价与污染、量化、推理及执行；主题初选后读直接相关或含糊条目的完整题摘。
- `cs.DC/AR/PL/OS/PF`：GPU/并行/缓存/系统吞吐、加速器/数值格式、编译/执行计划，补看标题中的处理器、混合精度、编解码、模型服务和 resource/cost；`cs.IR/MA` 加检检索、任务代理、多智能体与非全知评估。
- `cs.CV/RO`：视觉语言/多模态、稠密/离散表示、图像与视频生成/扩散、世界模型、预训练机器人策略、数据采集、控制/迁移；补看生成、合成、coarse-to-fine/视图和动作标题。独立补看 Cross-list 和 Replacement 的相关标题以防止只用一类或一个术语漏检。非主线的生物医学、分子、普通检测/推荐、一般机器人控制或分布式算法，不因跨类出现而全量读证。
- 判定通过的材料以正文 §3–4 为准；同窗原榜 ID 对应精确 v1、修订取该批具体版本。所有本日测量结论为作者实验，除特别说明无独立复现、实现检查或上线验证。

### 筛选与定点日期核验

| 身份 | 初筛处置 |
| --- | --- |
| `2403.04780` MuseGraph | 图挖掘以图描述、任务指令生成和混调适配图任务，题摘给下游指标，未分离图压缩/任务数据/持续生成能力的可转移边界；不列候选。 |
| `2403.04790` Online Training while chatting；`2403.04964` Tell me the truth | 前者题摘描述交互式持久学习概念，未建立隔离、更新或回退的机制证据；后者领域知识图与人工校准流程没有明确可迁移的实验判断；不列候选。 |
| `2403.04872` Code-Mixed Probes；`2403.05045` Human Conversations | 前者小范围的语码转换语料与 probe 未改变既有多语建模选择；后者 attention 距离/熵/投影的域差异描述不能推出新训练机制或足以区分数据来源和输入长度的结论。 |
| `2403.04882` KronTime | 对固定长时序输入作多级 Kronecker 注意力，四个专用分类基准控制性能的内部有效性，但该形状/任务不足以判断因果语言建模的历史读取或训练/部署切换，不纳入。 |
| `2403.04789/05063/05065/05132/05265/05268/05326/05338/05346` | 情感/推荐/语篇分析/结构抽取/检测等应用，或任务语料和特定任务的迁移配方；不把生成模型出现或单域领先作为准入。 |
| `2403.04785/04890/04945/05075/05141/05245/05408` | 医疗/科学应用；不进入项目主线，Cross-list 不能改变范围。 |
| `2403.04931/05131`；替换段 `2402.13116` | 人机协作、新视频生成与蒸馏综述；没有作者独立的新机制/测量，不以重新归纳主题准入。 |
| `2403.05029/05046/05211/05472/05478` | 交通预测数据、狭窄动作目标估计、专用抓取检测、康复或特定控制任务；未给基础模型感知—决策—闭环可转移条件。 |
| `2403.05049/05056/05094/05139/05154/05239/05327` | 专用图像复原、深度估计、个性化、试穿、3D 编辑、人像生成或 scene-flow；候选不保留这些任务中的局部领先，因为题摘不足以建立对生成主干/评价协议的可迁移变化。 |
| `2403.05217` LLMQA | 真实检索和模型自产文档在任务合成路径中共同进入 rerank；角色拆分和任务表现并未建立自产文档可以作为事实证据、或核验独立性的增量。RAT 的准入点是后继 query 的条件信息实际不同。 |
| `2403.04784/04786/04801/04957/05286`；replacement `2312.14197` | 不采纳可迁移的攻击、提取、入侵或可执行复现内容；仅保留安全边界筛除。SecGPT、AutoDefense 只可独立审查防护部分，非攻击复现；后者的分类器组装没有外部权限/状态隔离语义，不把有限测试当系统安全保证。 |
| `2403.05365` 量化与文本分类鲁棒性 | BERT/DistilBERT 的小型分类与作者的特定评测报告是局部观测；量化不能当作安全机制，不引入复现路径。 |
| [Gemini 1.5 Pro arXiv v1](https://arxiv.org/pdf/2403.05530v1) | 谷歌 [2024-02-15 发布页](https://blog.google/innovation-and-ai/products/google-gemini-next-generation-model-february-2024/)已给同版 Pro 的长上下文实验证据并链接技术报告；3/11 arXiv 收录不重新赋予公开日。可见的 1M preview、10M 实验、needle、Kalamang 不是本日新披露，5 月 Flash/修订也不回灌。 |
| [Chain-of-Table](https://research.google/blog/chain-of-table-evolving-tables-in-the-reasoning-chain-for-table-understanding/) | 博客 3/11 再述 [2401.04398](https://arxiv.org/abs/2401.04398) 已公开的中间表状态、operation 与 WikiTQ/TabFact/FeTaQA；没有新的方法或证据协议，不重复收录。 |
| [DriveDreamer-2 项目](https://drivedreamer2.github.io/) | [作者一代仓](https://github.com/JeffWang987/DriveDreamer)报 3/11 项目公开。CDX 指定根页 03-11～03-13 返回三条同 digest；最早 [03-12 03:13:09Z](https://web.archive.org/web/20240312031309id_/https://drivedreamer2.github.io/)确有摘要与方法示意，同时已链接 [2403.06845](https://arxiv.org/abs/2403.06845)，该 DOI 登记 03-12 03:08:48Z。不能用 03-12 页面反推 03-11 页面当时有全文、实际基线或同样指标。 |
| DeepSeek-VL | 榜 New 直接证 03-11。[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2403.05525) `state=findable`、`created=2024-03-11T01:48:10Z`、`registered=2024-03-11T01:48:11Z`，不把登记改写为公告时刻。作者[仓库新闻](https://github.com/deepseek-ai/DeepSeek-VL#2-release-news)记 03-11 四种工件；HF 模型 API 的 03-07 对象创建不能单独证明其当时公开。合并为 1 家族、论文及 checkpoint 两个事件；工件可取不等内容/许可证/推理质量实测。 |
| CogView3 | New 公告与[智谱作者仓](https://github.com/zai-org/CogView4)的回链为一族；当前仓也含 Plus/4，不以仓名或后发 demo/权重推定 3 月工件。 |

### Replacement 定点

从历史榜 replacement 对应精确提交记录，不使用当前 latest 混入后续修订。正文 §3–4 保留补充 decoder/增长速度对照的 `2305.02869v2`、主动恢复并新增视觉基线的 `2310.08825v3`，以及跨语言评价扩展的 `2401.14280v2`。

- `2309.12307v3` 查 §3–4 与 v2：shifted sparse 是训练机制，推理可回 dense、embedding/norm 更新条件已在 v2；未见新机制或验收差异。 `2312.09979v4` 与 v3 的 §3–4 同为冻结主干、世界知识/任务 LoRA 局部平衡；未见实质差额。 `2403.00835v3` 同 v2 的一致性训练、固定点迭代、实测口径，新增代码指针不自动变为算法/性能修订。
- `2310.09499v3`、`2312.00849v2`、`2402.14809v2`、`2402.14891v3`、`2403.04115v2`、`2403.04634v2`、`2403.04650v2` 查精确版本标题、评论和受影响的已见方法/评价切片：未发现足以用作本日正面证据的更正、撤回或设计切换。 `2311.04235v3` 查 v2/v3 防守评分协议与固定场景，未采用攻击材料。

## 机构入口和限制

- [OpenAI 官方 RSS](https://openai.com/news/rss.xml) 二次抽取 1437 个 `item`，`pubDate` 转北京时间后，3/8 两个治理公告和 3/13 两个相邻消息之间没有条目；实际可见 RSS 已检查，不以它覆盖所有可能的原站历史。
- [Qwen 官方 Blog 第 8 页](https://qwenlm.github.io/blog/page/8/) 直接给出按日期连续显示的 03-28 MoE 和 02-04 Qwen1.5，两条紧邻，未见 03-11 发布；只及博客与当日中英文检索切片。

采用官方目录的日期附近条目、日期过滤式（窗口附近 `after:2024-03-10 before:2024-03-13` 加产品/研究关键词）和中英文精确日期；停止在可见日期段末或命名原文。辅助检索无同日命中不等首页覆盖历史。OpenAI/Anthropic：模型、训练、推理、technical report，Anthropic [03-04 Claude 3](https://www.anthropic.com/news/claude-3-family)与 [03-13 Haiku](https://www.anthropic.com/news/claude-3-haiku)窗外；Google 查 [Research blog](https://research.google/blog/) 与 [DeepMind](https://deepmind.google/research/)，Chain-of-Table/早期 Gemini 按上节归并，另 Google/Verily 同一 arXiv v1 为本窗。Meta FAIR 定界 CL/生成/训练，不将 [03-14 PerCo 发布页](https://ai.meta.com/research/publications/towards-image-compression-with-perfect-realism-at-ultra-low-bitrates/)当作 03-11。Qwen [英文 1.5](https://qwenlm.github.io/blog/qwen1.5/)、[中文 MoE](https://qwenlm.github.io/zh/blog/qwen-moe/)定界 02-04 与 03-28；其他相邻目录未出现具名同日线索。

- Moonshot 官方 Blog 可见末段到 05-29；结合 MoonshotAI 仓与 `Kimi/月之暗面 长上下文 模型` 的指定日搜索，尚无 03-11 的具名新机制。百度从 [官方技术博客](https://ernie.baidu.com/blog/zh/)和 [ERNIE 仓](https://github.com/PaddlePaddle/ERNIE)试同日、日期变体与文心/模型/Release；索引没有覆盖到该窗的可见历史。MiMo [首个系列官方仓](https://github.com/XiaomiMiMo/MiMo)报道始于 2025 年，不适用于本日。MiniMax 中英文研究博客、组织仓及技术博客用 `abab & 2024-03-11/3月11日/March 11`，仅检索到窗外/目录近年结果。
- Z.ai [官方 Research](https://www.zhipuai.cn/zh/research)直接 HTML 可恢复但同日历史条目不是静态首屏；查 Z.ai/THUDM 作者仓、发布说明及日期/GLM/CogView 名称，回链 CogView3；没有把当前列表或后来 CogView3-Plus 工件当历史归档。
- Seed [论文目录](https://seed.bytedance.com/en/public_papers)首屏仅现代 1–20。请求 [2024 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)，Header `x-tt-locale: US`，`count=20&order_desc=true`：type=1 tokens 0/20/40 实际 19/18/10（外层 total 52），40 `has_more=false`，试 60 同样已空；type=2 0/20 实际 2/0，20 `has_more=false`（外层 total 31）。按 `ArticleMeta.PublishDate` ms UTC 转北京时间，实际 paper 日期 01-19～12-19；blog 两条 10-11、12-12。目标附近仅目录 ID 220 标 03-10，原件 [2503.07906](https://arxiv.org/abs/2503.07906)是 2025 年，不当作 2024 首公开。可见 47/52、2/31 的差额不能归零；补以官方域按日和模型/训练/生成/Agent 的查询，未取证另一个当窗事件。没有扩大到科学论文。
- 用户暂停源保留明确未检查；按需入口本窗未因技术材料触发额外可用会议/RFC/Release 扫描，未检查每周源。DriveDreamer-2 只沿点名项目与论文原链接恢复。
