# 2024-11-27 Daily：来源与初筛回执

窗口：北京时间 2024-11-26。检查／回放：2026-12-02 +08:00；不存在本日历史完成收据的继承。首批 PRE：2411.15871、2411.16102、2411.16375、MCP；代表性排除 2411.15186、2411.15203、2411.15664。结论见 [Daily §6](../../27/README.md#6-复核)，不另立验收账本。

## arXiv 归属与筛选范围

- 用 [20241126042103 原列表快照](https://web.archive.org/web/20241126042103id_/https://arxiv.org/list/cs/new)，HTTP 200；原站响应头 `x-archive-orig-date: Tue, 26 Nov 2024 04:21:03 GMT`，`memento-datetime` 同值。页内 `Showing new listings for Tuesday, 26 November 2024`，New 681/681、Cross 115/115、Replacement 536/536，底部每页上限 2000，三个区段均已展开。原响应在美东 11 月 25 日 23:21（EST），按[当期可用公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)周一 20:00 美东一批、北京时间周二 09:00；快照见证该批当天公开，不把 header/抓取时间、逐篇提交时间写成精确公开时刻。不用 Catchup 或近日报反推。
- 读取列表按标题、主题和语义定位，用 arXiv ID 归并主分类和交叉分类，定点打开有相关信号的摘要。主题切片：CL/LG/AI 的 LLM/语言/Transformer/推理、训练/优化/缩放、MoE/SSM/低秩/合成数据、judge/归因及对齐；DC/AR/PL/OS/PF 的训练和 serving GPU、collective/pipeline/通信、KV/低精度/编译器/调度；CV/RO 的多模态基础、视觉 tokenizer、视频/扩散/flow、世界模型、机器人闭环；IR/MA 的 RAG、检索、Agent 工具/搜索/多方执行。标题宽匹配只是查漏：再过系统对象、同义术语及分类中相关标题，未将传统分类/领域 AI、泛 GNN 或传统机器人纳入逐项关闭。上述大榜总数不是当天有效材料数或题摘样本数。
- 原快照的 New/Cross/Replacement 分类命中（此处包含多分类重叠，用来复查入口完整性，不是候选数）：CL 98/2/88，LG 210/38/174，DC 24/2/14，AI 197/17/140，CV 237/39/157，RO 33/3/38，AR 11/1/4，PL 8/1/9，OS 2/0/0，PF 6/0/1，IR 16/0/9，MA 9/2/9。补扫相关 CS 子类命名，仅指向同一页。Cross 是分类呈现，不单独当首次公开。
- Current abstract/comment 的撤回、纠错及版本提示，只用于定点打开当天精确版本；不把后来 v2/v3 和正式刊载结果拼进 v1。Replacement 先比明确变更、正文表图/假设与原版本，确有当日技术/评价增量者见 [候选表](../../27/README.md#3-候选与判断)；其余以影响准入的事实为限，不默认重新证明旧论文。

### 已核不首发、未到窗或无重要变化

| 身份 | 原件与处置 |
| --- | --- |
| Seed DiG ID 245 | 官方目录 [DiG](https://seed.bytedance.com/en/public_papers/dig-scalable-and-efficient-diffusion-models-with-gated-linear-attention)标 2024-11-26，对外指向同作者同题 [2405.18428v1](https://arxiv.org/abs/2405.18428v1)，2024 年 5 月已经存在同核心 GLA+DiT 的公开正文；目录非首次，未见当日改变技术判断的修订。 |
| 2411.15385 | 同核心 rank-1 low-rank dynamics 的 [ICLR 公开稿 i7yL7VJx4H](https://openreview.net/forum?id=i7yL7VJx4H) 有不同介词标题（of/for），但设置和在线 SGD 主结果同核。API 的 `readers=[everyone]`、`odate=1728008565725`（北京时间 2024-10-04）比本窗早；不把新 arXiv 登记当首发，无本窗独立重大更正证据。 |
| 2411.15558 | [ICLR 首稿 EjHtQlKEzV](https://openreview.net/forum?id=EjHtQlKEzV) 同标题，`everyone`、`odate=1728008565725`，当前 venue 标 Withdrawn Submission；只保留身份和日期线索，不采用该撤回版本，不从其撤回推断 arXiv 也撤回。arXiv 另未见本窗技术纠错归属理由。 |
| 2411.16353 | [ICLR 原公开双盲正文 HVblmL5Rws](https://openreview.net/pdf?id=HVblmL5Rws)，`odate=1728008565725`、`everyone`；同核为训练时分文档放置两条合成事实、用无 CoT 与 CoT 条件看组合失败。不挪入本窗；与当日 SOCRATES 的公共语料共现代理和桥种类评价不是同一材料家族。 |
| 2411.16525 | [ICLR 公开稿 jDpdQPMosW](https://openreview.net/forum?id=jDpdQPMosW)，`everyone`，`odate=1728008565725`；同一 prompt tuning minimal architecture、统计/计算边界。单论坛接口 challenge，但官方 title search 仍返回公开日期与 forum ID，作者 PDF 支持身份，不用 `cdate`。 |
| 2404.08509 v2、2409.07756 v2 | 官方前后版可见标题/接收资料变化，前者方法与关键结果基本相同，后者同版本大小、加 WACV 状态和代码链接，未发现本窗改变预测调度或量化约束的修订。 |
| 2404.15269 v3、2406.01775 v2 | CIPHER 主要追加说明/现有归一趋势展示（没有新成立条件）；OLoRA 未见近同体量版本有改变正交适配比较的核心信号。 |
| 2410.12822 v2、2410.15526 v2 | AVID 项目链接、SDP4Bit 会议接收说明；既有视频适配和低位通信主张未发现本窗重要变更。 |
| 2410.17196 v2、2411.09688 v2、2411.11266 v2、2411.15098 v2 | VoiceBench 增/明确数据统计不是新语音评价对照；Squeezed Attention、VersaTune 无实质可见增量；OminiControl 相邻版是项目/致谢/表述改动，未视作新控制机制。 |
| 2404.10630 v2、2410.03775 v2 | HLAT 可见变化涉及相关工作与说明，未见改 Trainium 训练结论的改版；Beyond Correlation 复核的 v2 附表、例子和仿真代码细节沿 v1 人类不确定性量尺，不把 v3 的 ICLR 接收并入当天。 |

OpenReview 查询是按具体论文短题、`term=<题名短语>&content=title&limit=4/7/8`，只对返回的身份、论文核心和 `everyone/odate` 联合核验；列表索引、`cdate` 和官方出版日期优先级不能颠倒。个别查询返回 403/挑战、解析失败或 DBLP 记录而无公开日期；不据此移动已有官方 arXiv 归属或声称检索穷尽。指定暂停条目及同核不可分的补查完全不做。

### 代表性排除（已读影响准入的题摘或变更）

| 身份 | 未进入候选的原因 |
| --- | --- |
| 2411.15146、2411.15186、2411.15404、2411.15577、2411.16020 | 求职图推荐、TTT-Linear 作为推荐 feature extractor、领域二分类、定域语法分类、运输数据压缩的迁移；没有改变基础模型训练或运行约束。 |
| 2411.15203、2411.15207、2411.15208、2411.15215、2411.15500、2411.16644 | 农业、生物/医用或分子领域；不继续相关材料，AI for Science 暂缓，不收操作细节。 |
| 2411.15664 | 是 ServerlessLLM 等冷启动手段的复述；没有新的 checkpoint、调度或迁移证据。 |
| 2411.15296、2411.15408、2411.16594、2411.16403 | 多模态评价、知识 adapter、情绪或 judge 的整理/视角，无新的、能独立改变当前设计选择的控制证据。 |
| 2411.15201、2411.15262、2411.15999、2411.16508、2411.16365 | 新数据集或任务切片展示精度差与覆盖，题摘未识别可分离的机制/运行限制；不将题量、语言数或在新题上的分数直接升级为可归因证据。 |
| 2411.15375、2411.15397、2411.15438、2411.15804 | 有优化/视觉或参数减量信号，但受测 Adam 回退、图像 token 合并、Embedding ternary/ANN 与 LoRA 参数存储示例未确立当前主线的独立可解释代价或边界，不能仅用参数/FLOP/算时数字准入。 |
| 2411.15785 | 精确 v1 已读：固定容量用滚动/位置策略更新缓存，核心折中是丢弃/压缩历史；未示足以修正既有窗口或 KV 淘汰适用边界的配对证据。不因标题命中而视为新的无损缓存方案。 |
| 2411.15367、2411.15720、2411.16642、2411.16598 | 不采用会提供攻击、绕过或未授权途径的内容；当前题摘未留下可独立复用的防御证据足以写入本窗。没有从它们建立任何安全保证。 |
| 2411.15356、2411.16189、2411.16031、2411.16077 | 角色/agent/critic 组织与场景收益不能证明引入通用执行、可靠性或评价设计；不将角色分工标签直接等于 Agent Runtime 合同。 |
| 2411.16236、2411.16002、2411.16454、2411.16305 | 特定任务的 embedding 变换、分解提示/相似例子、对话轨迹训练，当前证据不足以从模型/任务/子组件共同变动中提炼独立设计变化。 |
| 2411.15821 | TinyStories 数据重复强度与子集比例有受控信号，但抽样、重复率带来的有效独特样本和暴露量不是独立“质量”干预；不使用全文不可得作为排除理由，也不从摘要外推质量比数量重要。若有配对独立干预再重开。 |

## 固定机构／同期 release 依据

- OpenAI：官方 RSS 2024-11-21 10:30 GMT 和 12-04 10:00 GMT 相邻条目跨本窗；再以官网域、2024-11-25/26/27、模型架构／训练／推理和 research 做首屏有界查漏。Qwen RSS 保留原时区 `2024-11-15 00:00:03 +0800`、`2024-11-28 00:00:03 +0800` 边界。Anthropic 官网在 11/25 美国刊期有 MCP 具体原件，日期链见下。
- Google/DeepMind、Meta/FAIR：Research/Pubs 当前研究目录，通过站内/域内 `before:2024-11-28 after:2024-11-24` 与明确 11/25、26 日期词，约束 language/foundation model、training、multimodal、inference/evaluation；只查返回的定向结果首屏和所指机构原文，与同日 arXiv 归同家族（Google 2411.15387、2411.16679）。暂停的指定 Google 条目未追。若搜索只给后续索引，不能以索引拟造当天公开。DeepSeek 官方时间线只定位当窗前后紧邻的 R1-Lite（11-20）和 V3（12-26）新闻，不把后续报告用于本日。
- Moonshot：Kimi [发布记录](https://platform.moonshot.cn/posts/changelog) 2024-11-04／12-02、平台博客入口及 GitHub org 定向模型、长上下文与 Agent。智谱与 MiniMax：按报告 §2 的原目录和仓，November 25–27 域内查找，没有恢复到能给当期完整覆盖的官方快照，保留为外部缺口。小米 [MiMo 仓](https://github.com/XiaomiMiMo/MiMo) 2025-04 才公开首发，不适用于本窗。
- Seed：同站 `/api/get_article_list_v2` 的 `article_type=1&publish_year=2024&count=20&page_token=0`、`x-tt-locale: US`；服务器返回 19 英语条目、`has_more=true`、`next_page_token=20`，当前窗口夹在 12-02 与 11-19 之间，唯 DiG ID245 的 `PublishDate=1732550400000`（2024-11-25 16:00Z，11-26 中国）、外链 [2405.18428](https://arxiv.org/abs/2405.18428)。同 API type=2 页 0 返回两个英文 2024 项（在 12-12 与 10-11），页 20 返回空、`has_more=false`。按日期已越窗即止，不声称论文目录的 52 条读完。
- 百度：千帆 [官方日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年11月)在 11-26 只说 SDK 增加调用两个预置模型/版本详情 API；11-25 模型接口指向窗外模型版本，11-27 是另一 SDK 更动。纯管理接口覆盖，无实际架构、状态、调度或鉴权合同差异，不列候选。

### MCP：公告、规范与 SDK 是三个时间

- [Anthropic 原公告](https://www.anthropic.com/news/model-context-protocol)显示 Nov 25, 2024；现行 `2024-11-25T00:00:00.000Z` 不是实际网上可见时刻。独立补证复核了[同期新闻档](https://web.archive.org/web/20241201010440id_/https://www.anthropic.com/news)同 slug 的 `publishedOn=2024-11-25T15:50:00.000Z`，官方公告标在北京 11-25 当窗之外，现行归一化午夜不是该历史字段。公告链指向冻结规格 [2024-11-05](https://modelcontextprotocol.io/specification/2024-11-05)；规范编号与新闻字段均不是原库公开日。
- 从 [GitHub 公共事件小时原档](https://data.gharchive.org/2024-11-25-16.json.gz)按原 repo 名 `modelcontextprotocol/specification`（ID 862570523）和公开事件过滤，`WatchEvent 44173138162: 2024-11-25T16:34:31Z`（北京时间 11-26 00:34:31）、`PublicEvent 44173546396: 2024-11-25T16:45:44Z`（11-26 00:45:44）。两者是同日公开可见性见证；不硬给协议页面首次上线的精确分钟，不把一个 repo 事件代全部组成制品发布日期。
- [npm registry](https://registry.npmjs.org/@modelcontextprotocol%2fsdk) `time["1.0.0"]=2024-11-25T15:06:19.231Z` 为北京时间 11-25 23:06，不纳本窗 SDK release。以冻结规范本身说明原协议，不用当前 2025/2026 文件推演当时可互操作能力。
