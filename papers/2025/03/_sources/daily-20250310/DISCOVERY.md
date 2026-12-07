# 2025-03-10 Daily：来源发现与首批准入

仅北京时间 2025-03-09，对应 UTC 半开区间 `[2025-03-08T16:00:00Z, 2025-03-09T16:00:00Z)`。执行日期 2026-12-02；非本日仅核同实体归属。未访问混元、Weekly、Catchup 或其他日报。

## arXiv：公告时钟与代表例

- [2025 年适用的 arXiv 排程原件](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)将新稿、替换、撤回与交叉分类放入同一美东日程：周五和周六无通常公告；周日晚 20:00 恢复。原件的 2025 假日表未列此周末。[USNO 年表](https://aa.usno.navy.mil/calculated/daylightsaving?submit=Get+Data&year=2025)与 [NIST 本地时钟规则](https://www.nist.gov/pml/time-and-frequency-division/local-time-faqs)核 2025-03-09 的美东夏令时转换，`America/New_York` 复算：前一常规批次 03-06 20:00 EST = 03-07 01:00Z = 北京 03-07 09:00；下一常规批次 03-09 20:00 EDT = 03-10 00:00Z = 北京 03-10 08:00。两者不在本窗；没有把「周日」本身写成没有公告。
- [DataCite 精确 UTC 登记补检](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2025-03-08T16%3A00%3A00Z%20TO%202025-03-09T15%3A59%3A59.999Z%5D&page%5Bsize%5D=100)直接请求得到 `meta.total=0, totalPages=0, page=1, data=[]`，覆盖所有 arXiv DOI 登记方，故不另遍历合同的 12 个分类。它不覆盖所有异步公告、仅修订或仓库事件；无常规批次的结论依据官方日程，不靠这一空返回单证。
- [当日官方 cs/new 页头归档](https://web.archive.org/web/20250309115020id_/https://arxiv.org/list/cs/new)捕获于 UTC 03-09 11:50:20（北京 19:50:20），正文页头仍是 Friday, 7 March 2025。客户端超时发生于收取正文途中；只采用已实取、已读的页头，未读旧榜的材料，不将部分传输写成完整原榜。
- 代表排除：[Vision-R1 作者 README](https://github.com/EIC-Lab/Vision-R1#timeline)回写 03-09 可在 arXiv 访问，但它链接的 [arXiv 2503.06749 精确 v1](https://arxiv.org/abs/2503.06749v1)的提交为 `2025-03-09T20:06:45Z`，已是北京时间 03-10 04:06。按周五至周一截稿队列，通常公告最早为纽约周一 20:00，即北京 03-11 08:00；[精确 DOI](https://api.datacite.org/dois/10.48550/arxiv.2503.06749)为 `arxiv.content` / `findable`，`registered=2025-03-11T04:05:43Z`，两界同属北京时间 03-11。README 不是本窗完整正文或独立发布；如有作者独立且带公开时间的窗内同核心正文，才定点重开。

## 首批仓库与机构边界

| 原始依据 | 时间证据与初筛判断 |
| --- | --- |
| [AIBrix v0.2.1](https://github.com/vllm-project/aibrix/releases/tag/v0.2.1) · [发布 API](https://api.github.com/repos/vllm-project/aibrix/releases/tags/v0.2.1) | `published_at=2025-03-09T13:25:02Z`（北京 21:25:02），已核是实际发布而非 commit。原件链接发行分支 cherry-pick；[PR #788](https://github.com/vllm-project/aibrix/pull/788)具名改变流式响应的 usage 与用户限额约束，不能按版本号或一般网关修复略过。拟入选为发布增量，待独立校准；要核发行物相对 v0.2.0 的实际逻辑、与配额/路由关系以及 DeepSeek-R1 全权重支持是否只是配置样例。 |
| [OpenManus-RL 发布公告](https://github.com/OpenManus/OpenManus-RL#-news) · [原始数据卡](https://huggingface.co/datasets/CharlieDreemur/OpenManus-RL) | README 声称 03-09 发布 Agent SFT 数据；所链接[平台提交记录](https://huggingface.co/api/datasets/CharlieDreemur/OpenManus-RL/commits/main)最早初始提交为 03-10 00:17:54Z，初次 13 文件上传为 03-10 01:17:58Z（均北京 03-10）。卡面为已有 AgentInstruct、Agent-FLAN、AgentTraj-L 轨迹整合及 ReAct 格式，无同预算对照证明新标注设计、泛化或 RL 有效。日期线索和贡献均不支持窗内候选，不裁定其他分发路径的全球首发。 |
| [Seed Flux 项目 News](https://github.com/bytedance/flux/blob/main/README.md#news) · [Seedream 技术公告](https://seed.bytedance.com/en/blog/doubao-text-to-image-technical-report-released-full-disclosure-of-data-processing-pre-training-and-rlhf-workflow) | COMET 仓库 release 通告标 03-10，Seedream 技术披露标 03-12；只是本窗日期边界线索，不扩审它们的机制。 |

## AIBrix 精确版本限定

- 原始 release 的 [平台字段](https://api.github.com/repos/vllm-project/aibrix/releases/tags/v0.2.1)属于窗内。团队[部署说明](https://aibrix.github.io/posts/2025-03-10-deepseek-r1/)网页标 03-09，但其公开 HTML 的时间字段为 `2025-03-09T09:30:00-08:00`，换算为北京 03-10 01:30；日期与 UTC 偏移仅按原字段解释，不按 DST 自行改博客偏移。博客是同一个 release 的技术旁证，不是独立的本窗事件。
- [官方精确比较](https://api.github.com/repos/vllm-project/aibrix/compare/v0.2.0...v0.2.1)：4 个发行分支提交，与发布正文列出的 #808/#809/#828/#833 对应；只读 `modelrouter_controller.go`、`pkg/cache/cache.go`、`podautoscaler_controller.go` 和 `pkg/plugins/gateway/{gateway,util}.go` 的实际语义差异。Fleet 纳入路由与扩缩容是实质变化，不把 DeepSeek-R1 现有权重重计为模型首发或新 kernel；流式计量条件从所有 stream 收窄至 nonzero TPM 路径，只保局部语义。无需扫 CI、样例或一般重构。
- [Ch53](../../../../../books/part-05-inference-system/53-kserve-llm.md#多节点分布式-replica)的 leader/workers、group readiness 与 4 个独立副本对 1 个四 worker 副本的例子已覆盖机制；[Ch62](../../../../../books/part-06-ai-infrastructure/62-gateway.md#llm-请求改变传统代理假设)将入口 quota/admission 与引擎资源边界分开。本版不能证明去掉 usage 后仍有独立终态计量、所有 worker 健康或任何生产性能。作者未运行环境，未改书。
- 协调者回传的独立定点复核确认四个 patch、Fleet 回调、cache 排除 worker、两处 autoscaler head 筛选、非零 TPM 的 usage 校验及 Ch53 已有覆盖。复核指出 [Cluster Configuration](https://aibrix.github.io/posts/2025-03-10-deepseek-r1/#cluster-configuration)把一般容量说明 16×80GB 与参考测试的 2×(8 张 H20-SXM5 96GB)分列。日报已同步实际规格，不把作者容量说明当实测或普适下界。

## 每日机构补查停点

| 入口 | 实际范围，不以搜索替原件 |
| --- | --- |
| OpenAI | 协调者提供、作者复取 [2025-03-16 Research Index 原页](https://web.archive.org/web/20250316130241id_/https://openai.com/research/index/)：倒序可见 [CoT 监控](https://openai.com/index/chain-of-thought-monitoring/) `2025-03-10T10:00` 后直接为 [GPT-4.5 卡](https://openai.com/index/gpt-4-5-system-card/) `2025-02-27T12:00`，为原站 datetime、无内联时区；两者足以给该研究目录夹窗。旧直分页不足已由此补齐。[临时聊天事故](https://status.openai.com/incidents/01JNXZ74JG3WG03NCY7AS2YW8Y)页 HTML 原始观察起点 03-09 17:28:35Z 已落北京 03-10，且是输入框未显示，不披露新机制。 |
| Anthropic | 实取 [03-10 19:45:39Z Research 归档](https://web.archive.org/web/20250310194539id_/https://www.anthropic.com/research)，所见最新 `publishedOn=2025-02-25T20:17:00Z` 为 Forecasting rare language model behaviors；另取 [03-11 09:52:58Z News 归档](https://web.archive.org/web/20250311095258id_/https://www.anthropic.com/news)，列表最前 Console 与 OSTP 条目原 `publishedOn` 均为 03-06 UTC。两份同近期索引已越过本窗并保留实际停止范围；不是以现目录搜索无结果代证。 |
| Google / DeepMind | [DeepMind 出版第 3 页](https://deepmind.google/research/publications/page/3/)相邻 KiVA 03-05/TIPS 03-10；[Google Research 三月博客](https://research.google/blog/2025/03/)未见 03-09；实取 [03-12 Publications 归档](https://web.archive.org/web/20250312163842id_/https://research.google/pubs/)，同样只有年/主题或发表出处，没有可复查的日级公开顺序。只认前两个已查片段，论文目录缺口等具名原件或日期索引。 |
| Meta / FAIR | [Research](https://ai.meta.com/research/)当期最近归档为 [03-05](https://web.archive.org/web/20250305020129id_/https://ai.meta.com/research/)，早于本窗；实取 [03-10 01:25:25Z Blog 归档](https://web.archive.org/web/20250310012525id_/https://ai.meta.com/blog/)，首页可见相关标题最新标 03-06 与 03-05，未见本日，限该可见博客片段。具名 ZeroSumEval 另见下；不能代证 FAIR 研究目录或全部仓库。 |
| Qwen / DeepSeek / Moonshot | 分别查 [Qwen Blog 第 3 页](https://qwenlm.github.io/blog/page/3/) 03-06/03-24 相邻、[DeepSeek 日志](https://api-docs.deepseek.com/updates/) 01-20/03-24 相邻、[Kimi Blog](https://platform.kimi.com/blog)03-03/04-07 相邻及[平台变更日志](https://platform.kimi.com/blog/posts/changelog)；按精确 UTC 建仓区间查询 QwenLM、deepseek-ai、MoonshotAI 均为 0，仅用于具名漏查，不代表没有在老仓发布。 |
| Z.ai | [Research](https://www.zhipuai.cn/zh/research)公开入口未到历史窗；实取 [03-18 旧站首页](https://web.archive.org/web/20250318135325id_/https://www.zhipuai.cn/)为启动壳，无当期技术文章日级正文。官方发布说明无该期，[里程碑](https://www.zhipuai.cn/en/about)的 AutoGLM 仅 2025-03 月级。官仓建仓查询 403，不绕过；日级需当期索引或具名原件。 |
| ByteDance Seed | 协调者提供、作者复取 [04-27 官方 Research 归档](https://web.archive.org/web/20250427134132id_/https://seed.bytedance.com/en/research)。内联主题列表的 Babel Tower `PublishDate=1740931200000`（北京时间 03-03 00:00）与 Seedream `1741536000000`（北京时间 03-10 00:00）相邻；后者卡面宣传区另渲染为 March 11，官方技术博客另为 03-12，均无窗内首发。只用此主题目录的夹窗、既有公告与具名 artifact，不把目录日期称为正文实际时刻。Flux/COMET 的独立代码公告 03-10；AIBrix 是独立治理仓发行，表外单计；官仓建仓辅助查询 403。 |
| Baidu ERNIE | [原技术 Blog URL](https://ernie.baidu.com/blog/zh/)显示新版主页，[官方 ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases)没有可复查的 03-09 切片；[百度供稿](https://www.prnewswire.com/news-releases/baidu-unveils-ernie-4-5-and-reasoning-model-ernie-x1--makes-ernie-bot-free-ahead-of-schedule-302402490.html)将 4.5/X1 界在 03-16。 |
| Xiaomi MiMo / MiniMax | [MiMo 官方季度材料](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)确证首个推理模型 2025-04，本窗不适用。MiniMax 中英研究目录不足以覆盖本窗、Agent Tech Blog 迁移到 Code；另实取 [03-07 18:53:09Z 中文 News](https://web.archive.org/web/20250307185309id_/https://www.minimaxi.com/news)，早于本窗，不能证明 03-09 无更新。[Image-01](https://www.minimax.io/news/image-01)原件 02-28 仅作日期排边。 |

**ZeroSumEval（具名日期和技术差分排除）**：[FAIR 仓库](https://github.com/facebookresearch/ZeroSumEval)标的 March 9 是对比图日期，不是 release 时间；该[仓库元数据](https://api.github.com/repos/facebookresearch/ZeroSumEval)当前记录创建时间为 04-14。两份论文最早提交均非本窗（[demo v1](https://arxiv.org/abs/2503.10673v1) 03-10 16:54:27Z / [主体 v1](https://arxiv.org/abs/2504.12562v1) 04-17）。旧作者仓 `haidark/ZeroSumEval` 现跳到 `ZeroSumEval/ZeroSumEval`，已有更早活动；本窗合入 [PR #64](https://api.github.com/repos/ZeroSumEval/ZeroSumEval/pulls/64)只新增现有模型池可视化脚本，[PR #65](https://api.github.com/repos/ZeroSumEval/ZeroSumEval/pulls/65)为目录重构和移除 leaderboard app。它们是可核的开发差分，不凭 merge 或图题确立首发/重要评估增量。若有同窗带日期的公开版基准、对照或作者发布原件再定点重开。

**独立验收清单：** 复用 [独立阶段回执](./INDEPENDENT.md)已通过的 arXiv/DST/DataCite、Vision-R1、OpenManus-RL、AIBrix 代码与 Ch53 处置。A 尚需核实际历史停点、隔离缺口和 ZeroSumEval 定点排除；B 只需确认作者已修正实际测试硬件及最终实稿，没有书稿写后验收。无具名 OpenReview 或新 Gateway API Inference Extension 事件；AIBrix 的 vLLM 依赖仅用于精确佐证。此页是作者交接，不预签整日。
