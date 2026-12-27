# 2026-08-03 Daily 来源补查

2026-11-21（北京时间；本次保存时间见日报）。新增材料仅查北京时间 2026-08-02；[冻结原稿](baseline-before-supplement-20261121.md)的 18 个旧候选、日期、评分、URL、审阅及书写结论均不重跑。旧记录的 Monday 批次不是增量窗的公告。

## 日常来源和有限补检

仅借用相邻报告的原始目录快照中横跨 08-02 的条目；没有借用相邻日报的候选处置。按本日对照日期，目录上下界如下。当前站点已翻更时用写明日期桥的原快照定位，不把当前首页当全历史。

| 来源 | 实际入口与停止点 | 本日结果 |
| --- | --- | --- |
| SRC-OPENAI | 复读 [官方 RSS 快照](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/08/_sources/daily-20260802/openai-rss.xml) 1,387 项中相邻项。Aug 01 00:00Z 的 [Ten advances in mathematics](https://openai.com/index/ten-advances-in-mathematics/) 后是 Aug 03 00:00Z 的 Circles（应用），再到 07:00Z 的实时语音系统。 | 该日期桥内无 08-02 条目；数学文章报告内部 Astra 在具体问题上的结果，非本窗，且不是新增模型或训练机制。 |
| SRC-ANTHROPIC | 官方研究目录 `/listing/research/default/2` [快照](../daily-20260802/anthropic-page2.json)，24 项 Sep 17→Jun 03，中间 Jul 28 与 Aug 10 夹窗；[08-14 Claude watermark](https://www.anthropic.com/news/claude-text-watermark) 定点恢复。 | 08-02 是规则适用日，不是该技术说明或某一模型工件的发布日期；不把两个事件归为一项。 |
| SRC-GOOGLE-AI | [DeepMind publications](../daily-20260802/deepmind.html) 的 [Jul 28 Visual prompt engineering](https://deepmind.google/research/publications/264392/) 与 [Aug 05 moral Turing test](https://deepmind.google/research/publications/118955/) 夹窗；[Google Research Pubs](../daily-20260802/google-pubs.html) 外加本日精确日和模型/训练/推理主题的定点补搜。 | DeepMind 可见段无当窗条目。Google Pubs 只露年份等粗粒度目录；补搜无可确认新线索，日级历史切片仍外部未恢复。 |
| SRC-META-AI | [Research 原目录](../daily-20260802/meta.html)、[原 publications 响应](../daily-20260802/meta-pubs.html)、[可见 Blog](../daily-20260802/meta-blog.html)；一手 [CV 结果页](https://ai.meta.com/results/?content_types%5B0%5D=publication&research_areas%5B0%5D=computer-vision)定位 [WaiT](https://ai.meta.com/research/publications/wait-for-the-signal-simple-frequency-aware-flow-matching/) Aug 04 与 S-EMBER Jul 13。 | WaiT v1 提交 07-30；[DOI](https://api.datacite.org/dois/10.48550/arxiv.2607.28760) 登记 08-03T01:43:45Z，最早常规公告 08-03 08:00 BJT，用于排除 08-02 而不改旧处置。Meta Research 动态总目录的当窗完整切片未恢复，CV 单主题结果不补全其他主题。 |
| SRC-QWEN | [新目录40篇](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/08/_sources/daily-20260802/qwen-v2.json)与[旧研究目录60条](../daily-20260802/qwen-old-research.json)按日期复用；新目录的技术稿时间在 Qwen-Image-3.0 07-21 和 Qwen3.8-Max 08-03 10:00 +08:00 间无 08-02 条目。对冲突线索另读[官方 Model Studio 更新表](https://help.aliyun.com/zh/model-studio/newly-released-models)、[Qwen 正文](https://qwen.ai/blog?id=qwen3.8)、[阿里云杭州首发](https://www.alibabacloud.com/zh/press-room/alibaba-unveils-qwen3-8-max)。 | 08-02 的 Model Studio 上架行单独判断为产品入口与摘要，未披露有别于正式技术稿的机制。08-03 技术发布另归档。 |
| SRC-DEEPSEEK | [News 目录](../daily-20260802/deepseek-news.html)本窗附近无列示研究；[API Change Log](https://api-docs.deepseek.com/updates/) 和 [官方 card](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731)定点遇到 V4-Flash-0731。 | API 原始更新明确 07-31，card 的官方模型 API `createdAt=2026-07-31T07:30:24Z`，当前 revision `7872f0…` 的 `lastModified=2026-08-01T03:07:41Z`；不拿第三方格式导出日期替代模型发布，llama.cpp 实现事件单独归档。 |
| SRC-MOONSHOT | [研究目录快照](../daily-20260802/kimi.html)，K3、PerceptionBench 07-16 至下一公开目录项 10-24；本日定点 `site:kimi.com "2026-08-02" language model research`。 | 该目录片未列当窗新稿。SGLang issue 另作本日配置观察。 |
| SRC-TENCENT-HUNYUAN | Research 既有平台停止条件有效。本日不打开受限会话，不换访问路径，不委派绕行；原报告只保留既有 Jul 21→Aug 11 的历史记录。 | 该目录的当窗原始条目无法重新核验；不以旧结论、其他目录或搜索片段替代。 |
| SRC-ZAI | [Research All 快照](../daily-20260802/zai.html)前 15 条 06-16→08-14 的日期桥；[官方 Release 索引](https://docs.z.ai/release-notes/new-released)只作为日期线索，不扩大到全部历史产品修订。 | Research 该日期桥无当窗新条目；无可证实的在窗发布另外触发研究。 |
| SRC-BYTEDANCE-SEED | [Blog 快照](../../../../2025/07/_sources/daily-20250707/seed-research.html) 07-31 Seedance 2.5→08-05 SeedRealtime；[论文目录快照](../../../../2025/08/_sources/daily-20250803/seed-papers.html)当时第 1 页 20/247，07-23→08-06 的日期桥。在当前目录的 Aug 06 页尾停，不追全站。 | 由旧的完整跨窗页而非今日只到 08-06 的首屏关闭此段；无 08-02 列示条目。 |
| SRC-BAIDU-ERNIE | 旧 [blog](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/08/_sources/daily-20260802/ernie.html)迁到[Research 目录](../../../../2025/07/05/_sources/source-ernie.html)，18 条，05-09→11-05 夹窗。 | 实际有列表与日期桥；没有当窗列示新技术稿。 |
| SRC-XIAOMI-MIMO | [目录](../daily-20260802/mimo.html) 8 papers/15 blogs；[路由](../daily-20260802/mimo-routes.js)及[不可见日期条目的原页指针](../daily-20260802/SUPPLEMENT_20261115.md#收窄查询与真实源尾)。论文最近 06-29；目录技术 Blog 的已恢复日期夹窗为 06-10 Code 到 09-21 V2.6 材料/09-22 V2.6。只沿已有无日期项原页，不另作全文审阅。 | 已恢复日期的论文/博客无 08-02 列示。 |
| SRC-MINIMAX | [官方 Blog](https://www.minimax.io/blog)和[原始列表](../daily-20260802/minimax.html)：H3 07-31 08:00 BJT→Music 3.0 08-13 21:33:59 BJT；旧 [Agent Tech 入口](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2026/08/_sources/daily-20260802/minimax-agent.html)迁站后从 09-19 起。 | 主 Blog 的日期桥可核；旧 Agent Tech Blog 08-02 的历史列表未恢复，不宣称完整。 |

## arXiv 公告边界

北京时间 Aug 02 完整日等于 Aug 01 16:00Z→Aug 02 16:00Z（不含右端），即纽约夏令时周六 12:00→周日 12:00。[arXiv 公告规则](https://info.arxiv.org/help/availability.html#announcement-schedule)表中首个后续常规公告为纽约周日 20:00＝北京周一 Aug 03 08:00；生效范围也包括 replacement/withdrawal notice。浏览官方 [cs.CL](https://arxiv.org/list/cs.CL/2026-08) 与 [cs.LG](https://arxiv.org/list/cs.LG/2026-08) 月导航只定位入口，不把近月宽列表当日队列，不复扫旧 430 个 identity。没有特定早公布信号便不为其他主题/分类重复验证同一全站日程。

额外查 DataCite client `arxiv.content` 的 [registered](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2026-08-01T16%3A00%3A00Z+TO+2026-08-02T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1) 和 [created](https://api.datacite.org/dois?client-id=arxiv.content&query=created%3A%5B2026-08-01T16%3A00%3A00Z+TO+2026-08-02T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1) 首个响应均 `total=0; totalPages=0; page=1`；[下一北京自然日正控](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2026-08-02T16%3A00%3A00Z+TO+2026-08-03T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1) `total=1059`、首记录 `10.48550/arxiv.2607.28919` 登记 Aug 03 01:47:21Z。登记数是指定查询的命中，不是论文筛选分母或公开时刻；没有常规公告不等于其他平台也未发布。

## 具名补检与分流

按 `"August 2, 2026"` / `"2026-08-02"` 在 08-01→08-04 邻域定点查官方机构和 GitHub/Hugging Face：model/research、agent/evaluation、training/distributed、LLM inference/GPU/kernel。搜索只读返回的可见结果、沿具名原始入口恢复日期和核心，不以没有下一页作穷尽证明；不针对每周来源遍历版本列表，也未触发新一届 ICML 正式论文批次。

- Qwen3.8-Max：产品上架日志只标 Aug 02，未给时区或公开时刻；既不以无时区的营销视频替代技术发布，也不转移 Hangzhou 08-03 首发。即便上架确在北京 08-02，行内也只是服务可用性和能力描述，没有可独立进入知识树的机制。主技术稿交 08-04；其开源权重又是独立事件。
- [D2ANN-RL](https://journal.futuristech.co.id/index.php/sjcs/article/view/506)（原刊 DOI 10.64539/sjcs.v2i2.2026.506）：题摘定位防御侧，将已有过滤、上下文隔离、sandbox 与学习型检测组成方案；[原 PDF](https://journal.futuristech.co.id/index.php/sjcs/article/download/506/113) §5.3 与 Table 2 的分类对照不含同一检测器固定决策 vs 自适应决策，Fig 8 的混淆矩阵合计 10,354 与 §5.3 所列 test 5,178 不能直接视为同一人口。汇总分类分数不证明自适应或执行权限边界改变，不纳入候选，不复述攻击细节。
- [SGLang #33223](https://github.com/sgl-project/sglang/issues/33223)：Aug 01 23:36:28Z＝Aug 02 BJT。报告在 B300、单一 banking_knowledge 切片（97 项），两次测量，高层称使用 latest image；没有版本固定的同协议基线或归因，本次读取公开评论 API 为空。可保留作局部配置观察，不能判新版本 regression、可迁移安全争议或系统机制。
- [llama.cpp #26399](https://github.com/ggml-org/llama.cpp/issues/26399) HIP 回退报告首次 Aug 01 11:24:51Z、[SGLang #33194](https://github.com/sgl-project/sglang/issues/33194) SM80 首次 Aug 01 09:35:57Z、[vLLM #50576](https://github.com/vllm-project/vllm/issues/50576) SM8x 首次 Jul 31 14:42:04Z、[SGLang #32968](https://github.com/sgl-project/sglang/issues/32968) 长上下文故障首帖 Jul 30 21:46:44Z。聚合器 08-02 的再推荐不是首次公开，也没有在窗独立合入证据；不复制操作载荷和运行参数。
- llama.cpp 官方 tracking [#26369](https://github.com/ggml-org/llama.cpp/issues/26369) 只读具名部署差额：[#26459](https://github.com/ggml-org/llama.cpp/pull/26459) Metal HC、[#26465](https://github.com/ggml-org/llama.cpp/pull/26465) Metal F16 合入分别 Aug 02 18:06:02Z、19:28:17Z，均为次日 BJT；[#25917](https://github.com/ggml-org/llama.cpp/pull/25917) 7 月提出，未在本窗合入；同窗的 #25784、#26452 见 P1。
- [TinyStories-15M](https://huggingface.co/commonsense-ai/tinystories-15m) 是小模型志愿算力训练的可行性线索。当前卡显示 `Training complete (August 2, 2026)`，但官方 [commit history](https://huggingface.co/api/models/commonsense-ai/tinystories-15m/commits/main)中 final step 195 `5c39e2c…` 对应 Aug 03 02:51:45Z、完成公告 `9b637d0…` 为 02:52:14Z；两者不可能早于其创建日，都是 Aug 03 BJT。运行中旧 checkpoint 不构成本日新的训练机制。该线索已交次日报。
- [ICML-2026 Agent Repro](https://huggingface.co/ICML-2026-agent-repro) 的 Aug 02 是挑战活动标称结束日，非最终复核批次的公开日；[冻结 verdict commit](https://huggingface.co/datasets/ICML-2026-agent-repro/verdicts/commit/f0c5a8b369d6d618ecc9fa060aa2e2f27f9e2602) 元数据为 Aug 03 19:50:15Z＝Aug 04 BJT，不能将后来原报告的反例当 08-02 已公开，未逐项扫描投稿及 logbooks。归属窗外只留此两条原始入口，不保证那天首公开。
- [cpubrrr B-phase](https://github.com/arizqi/cpubrrr/blob/main/docs/RESEARCH_LOG_V2.md)内部日记写 08-02，[对应正文增量](https://github.com/arizqi/cpubrrr/commit/8f533d636ec3c0bc4e0e9fe559c53b524d03d)的 git committer Aug 02 18:29:33Z，下一个 baseline 修正 Aug 02 18:52:54Z，至少是 Aug 03 BJT，不用内部试验日期当公开。只核该段。
- [distil labs llama.cpp 教程](https://www.distillabs.ai/learn/run-a-fine-tuned-slm-with-llama-cpp/)：标准 GGUF 转换/量化/加载示例，没有新的执行语义或资源取舍证据；[文学密码题测试](https://discuss.huggingface.co/t/a-case-study-evaluating-frontier-llms-on-an-unseen-multi-channel-literary-cryptography-benchmark/178401/1) 的作者题摘聚焦单一书本工件和作者观测，未给可用于修改通用 evaluator 或模型机制判断的对照设计。不以滚动搜索结果扩展领域。

## P1 — llama.cpp DeepSeek V4 speculative 与 DSpark GGUF

- 一家族两合入事件：[运行时 #25784](https://github.com/ggml-org/llama.cpp/pull/25784)创建于 07-16，合入时间 `2026-08-02T12:55:35Z`，固定实现 [596a5795](https://github.com/ggml-org/llama.cpp/commit/596a5795bdd6da317ea103fc06c0a71c296e3669)；[转换 #26452](https://github.com/ggml-org/llama.cpp/pull/26452) 当日 13:39:06Z 创建、15:16:32Z 合入，固定实现 [3581ba0c](https://github.com/ggml-org/llama.cpp/commit/3581ba0cf591b3f772fbb002de0f70e294bc0396)。二者换算均为 08-02 BJT。属于运行时兼容性与构建工件改变，触发 SRC-LLAMA-CPP；不重计模型 0731 的 release。
- #25784 原 PR core 标明旧 MTP 与 0731 DSpark 不可互换，后者没有同一 MTP head。精确变更涉及 `src/models/deepseek4.cpp`、`src/models/dflash.cpp`、`src/llama-kv-cache-dsv4.cpp`，含回滚测试代码；只以声明和 diff 确认分支实现、按相应 draft 结构加载与执行，不把测试存在等同实跑或全目标精度。PR 中 DGX Spark 的速度示例明确用 MTP，不能移给 0731 DSpark。
- #26452 的 `conversion/deepseek.py: DeepseekV4DSparkModel.filter_tensors/set_vocab` 将 `mtp.*` 命名空间（这里可能装 DSpark 结构，不是自动证明算法为 MTP）单独导出，重映射 DSpark 所需投影/头部张量并显式继承 target tokenizer。 `convert_hf_to_gguf.py: parse_args/main` 将 `--dspark` 与 `--mtp` / `--no-nextn`（兼容旧 `--no-mtp`）互斥，限制 DeepseekV4 架构；可另起转换产出不带 NextN 的 target。分离针对工件控制，不推出任意 target/draft 配对、独立 token identity、输出不变、接受率或绝对性能。
- 2 + 2 + 1 = 5，标准。把已有拆分设计具体延伸到该 runtime 和 checkpoint（2），跨转换、词表身份和 draft runtime（2），主要是特定版本的兼容性（1）。仅报告；Ch48 的通用 target/draft、验证与 fallback 判断不被这一版本分支改写。未做转换、硬件测试、质量验证、稳定版发布验证。没有可比 DSpark workload/hardware/precision、batch/concurrency、输入输出长度和 SLO 数据，均不作数字采用。

## P2 — Expectation-Driven Development v1.0

- 日期从[作者原始 PDF](https://expectationdrivendevelopment.com/expectation-driven-development-v1.0.pdf) p.35 的 Publication information（明确标 Publication date: August 2, 2026）与[同一版本的原始存档元数据](https://zenodo.org/api/records/21761800/files/PUBLICATION-METADATA.md/content)取得；[Zenodo 21761800](https://zenodo.org/api/records/21761800) 为 published，`metadata.publication_date=2026-08-02`、`created=2026-08-03T12:42:23.820793+00:00`；[DataCite](https://api.datacite.org/dois/10.5281/zenodo.21761800) 的版本为 1.0，`Issued=2026-08-02`、`registered=2026-08-03T12:42:26Z`。取作者对该版本的正式公开日期；后两者记录的是数据库创建/DOI 注册，不宣称独立的 08-02 公开时刻、不作 arXiv 登记推断。技术 note 与 companion field report 共同存档同一 DOI，不重复计数。
- §2.3、§3、§4：当 Agent 改写有状态应用时，UI 测试通过不必然说明写入状态正确。独立管理的版本化参考状态同时导出刺激与被比较的结果投影，测试存储须从另一个已声明基线启动，不用预期状态预填。Proof 在真实 UI 上覆盖选出的命令变体并建立持久状态证据；Validate 仅通过正式命令入口复用这些变体检查范围内更广的人口，证据绑定 build/runtime/oracle 及逐案例实际结果。成本来自覆盖语料维护、UI 跑动、参考状态比较与失败诊断；改接口/命令变体或比较范围须重新证实，不把快路径回放替代全部 UI 行为。
- §9 及[同档 field report](https://zenodo.org/api/records/21761800/files/expectation-driven-development-field-report-v1.0-2026-08-02.md/content) Record IV、Scope and limitations：作者在同一私有实现故意放置七个同类型的单字段写映射差错；上层检查均未检出，完整持久行比较均区分。Record III 是另一故障类别且包括由同类代码排查提前找到的差错，不并入 parity gate 的七项。证据是同一批植入差错对照不同检查层，并非自然缺陷、独立复现、代表性召回率或同预算经济性比较；私有参考实现、工具版本及基础设施未公开，原件对耗时做了脱敏，不采用比较速度、成本或迁移结论。
- 2 + 2 + 2 = 6，标准。新增的设计差额是将可定位的持久结果证据分为真实 UI 与受约束命令回放两条路径；跨测试、应用执行与修复停止点，独立 oracle 和证据身份可复用。仅报告：当前可采用边界是这个有状态写路径的狭窄判别性例子，不能将该组织方案提升为 Agent 完成或评测的通用规则。不证只读、并发、对外投递、授权或未覆盖行为，也不因缺少实现而否定论文内已明确的有限观察。

## 独立终审

独立复核者 root，原补查与报告作者 `aug03_author`。复核 08-02 北京时间窗口与 arXiv 官方周末日程，复跑登记方当窗 `registered` 查询得到 0；后一日期正控、created 查询及覆盖回执按作者原记录，不外推其他平台。核 14 个每日来源和本窗触发实际有据、四个外部切片分别隔离；查跨窗的 Qwen 日期冲突、SGLang 只作观察以及未证明自适应增量的 D2ANN-RL，未重读前窗 18 项或遍历周级源。

- P1：GitHub 原合入事件与转换 patch 分别复核；MTP 观测不能迁移为 DSpark。终稿明确 PR 确有独立 DSpark 样例，但其配置依赖、非部署 SLO；维护者还明确基座 FP8 转换的反例。只认兼容性差额，Ch48 已覆盖绑定词表的原则，不改书。
- P2：正式出版文字与两件同 DOI 关系、Record IV 的七例同类窄故障已直接核对。作者公开日与次日归档不冲突；oracle 与测试存储逻辑独立，不代表研究有外部复现。Ch66 已要求持久结果回读，本稿不改变通用判断。

两项及原证据保护通过；没有应写未写的 Books 差额。不将 Google、Meta、Hunyuan 或 MiniMax 历史缺口改为零命中。整日按隔离边界验收，不保证绝无遗漏。
