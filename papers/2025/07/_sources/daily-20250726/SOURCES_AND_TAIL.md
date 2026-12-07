# 07-26 Daily：机构来源补查与主题后批

仅 2025-07-25 北京时间窗。这里记录实际查过的范围和需独立校准的提议；不为缺乏整年或全网证据声称零遗漏。混元依用户指示不请求；未用 Catchup。

## 实际机构入口

| 来源 | 所见内容、当前边界 |
| --- | --- |
| OpenAI | [Research Index 回放](https://web.archive.org/web/20250723205638id_/https://openai.com/research/index/)正常返回 39,751 字节，07-24 04:56 BJT，只到窗前。实际列表最前两条 07-22 Penda 和 07-17 Agent；本窗专题定点查询未取得新增正文。需窗内可读的公开 Research 分段或具名作者稿，不能靠窗前档关掉该来源。 |
| Anthropic | [Research 近邻回放](https://web.archive.org/web/20250725182945id_/https://www.anthropic.com/research)正常返回 55,787 字节，是 07-26 02:29 BJT 窗后页，仅目录框架与初始字段，未恢复当日条目。专题站 07-24 的原文不是本日替代；需窗内有日期的研究列表或具名正文。 |
| Google | [Research Blog 七月](https://research.google/blog/2025/07/)实际日期 07-22、24、28、29；[DeepMind Publications 第二页](https://deepmind.google/research/publications/page/2/)可见 08-01 与 07-21 的相邻条目。但 [Google Research Pubs 本窗回放](https://web.archive.org/web/20250725114041id_/https://research.google/pubs/)的 32,991 字节是文章浏览页，真实可见 Teamwork、SSDTrain 等链接而非逐条首公开日。前两子流边界已查；Pubs 仍缺同日可复查的论文日期切片。 |
| Meta | [Research 近邻回放](https://web.archive.org/web/20250721211030id_/https://ai.meta.com/research/)正常返回 61,241 字节，可见主题资源与 Seamless Interaction，非本日 FAIR 日期流。需本日带字段的目录或具名当时正文；未用不相关页推空。 |
| DeepSeek | [主页窗后回放](https://web.archive.org/web/20250725164754id_/https://www.deepseek.com/)实得 20,957 字节，是 07-26 00:47 BJT，展示 R1-0528；[当年 API 正式时间流](https://api-docs.deepseek.com/updates/)夹在 05-28 和 08-21；[Research 与 News](https://www.deepseek.com/en/news/)可见 05-14 工程报告和 10-21 技术项。已核可见窗口与两条正式流，不据主页推断代码更改或私有部署。 |
| Kimi | [平台 Blog](https://platform.kimi.com/blog)原列表实际为 07-17、08-01 相邻；此前 K2 报告与本次无关，不移日期。仅可见 Blog 已核；须核具名 K2 版本/发布限窗，尚不签全部作者制品流。 |
| Seed | [作者论文目录](https://seed.bytedance.com/en/public_papers)与 [Research Blog](https://seed.bytedance.com/en/research)各自按公开网页接口 `/api/get_article_list_v2?count=20&locale=en&publish_year=2025&page_token=0&article_type=1`、`article_type=2`（`x-tt-locale: US`）实际取回。两者 `StatusCode=0`、各 18 项、下一 token 20。论文 #881（07-31）接 #300（07-24）；Blog #1956（07-31）接 #2115（07-24）；两个区间已覆盖目标日期，停首面，不声称仓库或公开发布总表无遗漏。两个 #300/#2115 是相关前窗事件，不在此读评。 |

## 具名作者制品与停点

- **Kimi：** 在 Blog 夹窗之外，[K2 官网作者默认分支的时间切片](https://api.github.com/repos/MoonshotAI/Kimi-K2/commits?since=2025-07-24T16%3A00%3A00Z&until=2025-07-25T15%3A59%3A59Z&per_page=20)实得 HTTP 200 和空数组。只签可见 Blog 与 K2 默认分支，不作为所有制品/服务的空窗。
- **Z.ai：** [官方发布目录](https://docs.z.ai/release-notes/new-released)所见带日资料晚于本窗；中文 Research 的最近存档是 2026-06-28，不作 2025 覆盖。GLM-4.5 具名仓切片仅有 [`.gitignore` 变更](https://github.com/zai-org/GLM-4.5/commit/4119c174211b7a4264dd31c7364dd19e31a71a0c)，不是当日可用权重或公开正式发布。缺本窗可复查研究目录或可定日技术原稿。
- **ERNIE：** [4.5 原技术报告](https://ernie.baidu.com/blog/publication/ERNIE_Technical_Report.pdf)与 [FastDeploy 2.0 技术稿](https://ernie.baidu.com/blog/posts/fastdeploy2.0/)是近邻正文，不作 07-25 新稿。[作者仓默认分支时间切片](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2025-07-24T16%3A00%3A00Z&until=2025-07-25T15%3A59%3A59Z&per_page=20)实际 200、5 条。定点实读 README 提交只改 Citation 作者列表；XPU [PR #1053](https://api.github.com/repos/PaddlePaddle/ERNIE/pulls/1053) 07-23T03:27:43Z 创建，07-25T08:12:01Z 合到 `develop`，不是本日技术首次披露或发版。合入差分 [ce5ec429](https://api.github.com/repos/PaddlePaddle/ERNIE/commits/ce5ec4293f5bb1755faf390961d950c0ba74ea9e) 实际是一个 313 行静态文件增量：单独 XPU 分支的前后向集体通信、接收重排和显式等待；未运行，也没有由 commit 标题推出 hang 已消失。拟作为确定的本日合入事件单列校准，比较窗前讨论/代码何处已出现，只审这一差额；旧候选与归属一律不搬移。
- **MiMo：** [官方 Research 页](https://mimo.xiaomi.com/)的 2025 具名时间流有 06-04、09-19；[MiMo-VL 默认分支限窗](https://api.github.com/repos/XiaomiMiMo/MiMo-VL/commits?since=2025-07-24T16%3A00%3A00Z&until=2025-07-25T15%3A59%3A59Z&per_page=20)实得 200 空数组。不外推全部作者渠道。
- **MiniMax：** [英文技术来源](https://www.minimax.io/blog)、[中文博客](https://www.minimaxi.com/blog)和 [Agent Tech Blog](https://agent.minimax.io/docs/techblog)各自定位当日；具名 M1 是 06-16，有关 WAIC 的[公开整理稿](https://www.minimax.io/news/minimax-ceo-keynote-at-waic-2025-everyones-ai)是 07-30，不能用会期重置原文日。M1 默认分支同一日查询 200 空数组；仍缺中文技术与 Agent 目录本窗可复核切片或具名原件。

## arXiv 主题后批准入提议

在同一官方日榜按 serving、通信/状态、量化、Agent/图、评价、回退解码与奖励等同义项补检 New/Cross/Replacement，先命中 44 个题名（27 New、1 Cross、16 Replacement），其中不少明确领域项。下列已读完整 New 题摘（#169 另读必要的评价协议）；仅拟议，不在非作者校准前进入正式候选。其余 Replacement 还须只对具体修订线索定位版本。

| 公告与原件 | 可能改变的选择 |
| --- | --- |
| #12 [PolyServe](https://arxiv.org/abs/2507.17769v1) | 拟 6。多 token-SLO 桶和跨池借用不同于 LS/BE；核拥塞可行边界、可测的 SLO 达标吞吐，以及允许松约束共享严格池的反侧。 |
| #42 [DG-PRM](https://arxiv.org/abs/2507.17849v1) | 拟 6。按过程步选多维判据并通过 Pareto 关系构造标注，改变固定单标量评分；需核可训练目标、比较样本与 held-out 变化，ACL 接收只触发有界首公开检查。 |
| #113 [CoCoServe](https://arxiv.org/abs/2507.18006v1) | 拟 7。扩缩容从整模型副本改为模块复制/迁移；必核在途请求、状态与权重身份、实际跨设备成本和对照，不把数字当 GPU 集群通用收益。 |
| #225 [ARG-Designer](https://arxiv.org/abs/2507.18224v1) | 拟 5。由任务同时提出 Agent 数、角色与有向连接，而非只改固定拓扑；核执行层权限/阶段不随推荐图自动改变、改图费用和同预算对照。 |
| #327 [Sandwich](https://arxiv.org/abs/2507.18454v1) | 拟 7。同一 CPU LLM 用 Prefill/Decode 不同 compilation plan，需核 NUMA 线程/权重布局、两阶段的切换与数据移动、架构差异及量化配置；和分池部署不是同一层。 |
| #391 [WINO](https://arxiv.org/abs/2507.18578v1) | 拟 6。双向 masked diffusion 在提议后回撤有疑问位置，而非 AR target exact verification；核重开范围、质量与计算口径、步数不能替墙钟。 |
| #406 [RLCF](https://arxiv.org/abs/2507.18624v1) | 拟 6。把每请求的条目与独立 verifier 放入奖励，不等纯硬规则或统一 reward model；核条目依赖、标准不确定、奖励作弊和任务间差异。 |
| #169 [T2VWorldBench](https://arxiv.org/html/2507.18107v1) | 拟 5，仅为评价信号。§3.3 自动与人工同报质量、真实度、相关性、一致性；自动按九帧窗口并取最低分，条件来自人工解释。维度与采样规则可检验，没把可控物理因果当独立真值；资格仅限“按参照与窗口评估”、评分失配及代价，不称建立可靠世界因果。 |
| #11 [QuaRC](https://arxiv.org/abs/2507.17768v1) | 拟 5。选样反映量化误差而非只按训练集覆盖，另对齐浮点路径的中间状态；需分别查选样与逐层校正、同小样本和边缘训练费用。不把 ResNet 对照迁移为 LLM kernel 或生产 QAT 收益。 |
| #207 [TN-AutoRCA](https://arxiv.org/html/2507.18190v1) | 拟 5。公告摘要只见首句，完整原件说明对一批失败找共因再提出程序修订，而不是逐个样本自修；必须分开修订所见的测试与验证的新案例，核同预算或不给归因。仅研究受控告警任务及评价结构，未见通用部署。 |

代表性范围/贡献：#135 有多场景剪辑与后训练，但题摘只支持增加一个训练人口和场景切换对照，未见可隔离的承接/停止执行机制；#142 的 CTDE 联合探索与分散策略确有理论主张，但目标是常规协作 MARL，没有基础模型的 rollout/Agent 接口或可用于本项目的互证，暂不扩大；#114 首批确认 Kubernetes/已知动态资源组合；#1 在同任务比多种双 Agent 交流模式，有整体准确率，但等 token、单角色、多轮机制的实际分母未过门槛，保留为下一轮定点，不当普通排除。#45 与 #387 按实际主题范围停止，不取生物实验、合成、复现或其它操作材料。#169 的初判仅针对原来保留的对照问题，不把该核验扩大到整榜。
