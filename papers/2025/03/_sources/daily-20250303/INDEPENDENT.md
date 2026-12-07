# 2025-03-03 Daily 独立复核工作记录

- **窗口：** 北京时间 2025-03-02
- **角色：** 独立复核者，非报告作者
- **状态：** 2026-12-02 整日独立复核通过，已签收；以末尾最终签收为准。

## 公告窗与归属

- **arXiv 常规批次无窗内公告。** 核对 [2025-01-06 官方规则原件](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)：新提交、replacement、withdrawal 和 cross-list 走公告流程，周五、周六无常规公告。北京时间 03-02 对应美东 03-01 11:00 至 03-02 11:00（不含终点，当时为 EST）；周日 20:00 ET 批次是北京时间 03-03 09:00。这个结论只限公告渠道，不排除独立作者、厂商或会议在周日公开。
- **月界样本 DeepRetrieval，不入本窗。** [arXiv v1](https://arxiv.org/abs/2503.00223v1) 与 [精确 DOI 原件](https://api.datacite.org/dois/10.48550/arXiv.2503.00223) 同一实体。v1 `Submitted` 为 `2025-02-28T22:16:42Z`，在周五 14:00 ET 截止之后，最早公告是北京时间 03-04 09:00；`arxiv.content` 的 `findable` 记录 `registered=2025-03-04T04:50:00.000Z`，合并限定 arXiv 公告为北京时间 03-04，不是全球首公开断言。`2503` 前缀、月榜和提交日均未用于定日。对 [Search-R1](https://github.com/PeterGriffinJin/Search-R1) 只核具名近窗线索：[作者教程第 15 页](https://peterjin.me/tutorials/sdm25/Part2.pdf#page=15)保留 02-28 对外展示截图；后来的 [arXiv v1](https://arxiv.org/abs/2503.09516v1) 03-12 才提交。后续转发不构成本窗发文或实质修订。
- **DeepSeek Day 6 已归前窗。** [官方索引与全文](https://github.com/deepseek-ai/open-infra-index/blob/3122a25220273cb0806f591e52c4171bd869d8ad/202502OpenSourceWeek/day_6_one_more_thing_deepseekV3R1_inference_system_overview.md)对应[作者公告 #51](https://t.me/s/deepseek_ai/51)；亲核后者 HTML 的 `datetime=2025-03-01T04:30:48+00:00`，[同期公开链接记录](https://hacker-news.firebaseio.com/v0/item/43215769.json)也于北京时间 03-01 12:09 指向该正式文件。只对同一实体定点核了[前窗日报](../../02/README.md)，已归北京时间 03-01，不把 03-02 的传播或盈利数字重收。Telegram 帖有 edited 标记但未显示实质变更，未见本窗独立发布的更正；X 和知乎原页返回 403，未绕过。未因这个窗外事件触发本窗 DeepEP / DeepGEMM 扫描。

## 代表样本与待校准线索

| 原件 | 初核判断 |
| --- | --- |
| [Wan2.1GP v1 官方 changelog](https://github.com/deepbeepmeep/WanGP/blob/main/docs/CHANGELOG.md#march-2-2025-wan21gp-by-deepbeepmeep-v1)；[项目 issue #1](https://github.com/deepbeepmeep/WanGP/issues/1) | 表外具名部署线索，非官方 Wan2.1 模型首次发布。changelog 标 03-02，无时区；[后建 Space 所保留的作者 README 历史](https://huggingface.co/spaces/jbilcke-hf/Wan2GP_you_must_clone_this_space_to_use_it/commit/fcdee7d93655de23995114264b4ec7d68b7a4a61) 曾标 03-03，提交不能证明公开。Issue #1 页面 `createdAt=2025-03-02T19:59:57Z`，对应北京时间 03-03 03:59，只证明当时已有外部使用。该帖运行日志显示 MMGP 3.2.1 固定主机内存和分层异步加载，并有具体 attention 兼容性报错；这是检查显存预算与可运行条件的信号，不是 v1 新创机制或“显存减半／质量无损”的对照证据。官方 GitHub API 请求 403；如决定可准入，须先找能将 v1 首次公开限定到北京时间日期的原始发布或有界公开记录，并以 v1 实现与上游对照区分既有 offload、REFLEx 和本次增量。目前不计确定候选，不将该线索写成零命中。 |
| [Distill Any Depth 作者发布说明](https://github.com/Westlake-AGI-Lab/Distill-Any-Depth#news) | 日期标为 03-02 的条目是既有 demo 切到 GPU 并提供 Gradio 运行代码；原论文、权重与 demo 已在 02-26 公告。未披露新蒸馏方法、运行机制或可比部署约束；按演示变更排除，不为该决定追查时区。 |
| [TaxaBind arXiv v1](https://arxiv.org/abs/2411.00683v1)、[精确 DOI 原件](https://api.datacite.org/dois/10.48550/arXiv.2411.00683)；[作者院系活动说明](https://engineering.washu.edu/news/2025/Multimodal-AI-tool-supports-ecological-applications.html) | 题摘有具体跨模态 patching，不因是生态任务就忽略机制；但 `arxiv.content` 的 `findable` 记录于 2024-11-04T02:57:16Z 已登记，官方 arXiv 公告落在北京时间 2024-11-04。WACV 展示日期不能将同一正文挪入本窗；未见本窗重大修订信号。 |
| [ToM4AI 海报](https://www.stonybrook.edu/commcms/bias-nrt/_pdf/AAAI%20Poster.pdf#page=1) 与 [AAAI 正式议程](https://aaai.org/conference/aaai/aaai-25/workshop-program/) | 海报写 03-02 Philadelphia，但正式议程排 W2 在当地 03-03，[编辑者论文集](https://arxiv.org/abs/2505.03770)亦如此。会期或海报落款不是版本公开时间；未将其当作本窗会议批次，也未扩扫 AAAI。 |

独立检查止于官方公告规则、上述定点实体、按本窗日期约束的有限技术主题／官方域名补查；不把搜索结果、空页或宽榜称为已处理来源覆盖。混元继承用户停查，未访问；未扫每周来源、当前 Daily、Weekly 或 Catchup。待交接后按本日实际查询和停止位置，复核全部拟入选、具名实质信号与分层排除，并检查最终报告、Books 决定及确有写入时的写后差异。

## 第一版交接复核（2026-12-02）

复核者：Arendt（非作者）。当前日报、SOURCES_A/B 已读。结论：**未通过，Wan2.1GP v1 有已恢复的窗内实质事件，现稿零候选不能签。** 下列核验不替代主作者的候选证据段或 Books 处置。

### 必须重开的 Wan2.1GP v1

1. **公开事件绑到精确正文，推翻初核的日期保留。** 先在 [ClickHouse 公共 GitHub 事件数据](https://clickhouse.com/demos/explore-github-with-clickhouse-powered-real-time-analytics)按原仓名 `deepbeepmeep/Wan2GP` 和窗界缩小查询，仅以它定位时段。再读 [GH Archive 原始 03Z 小时文件](https://data.gharchive.org/2025-03-02-3.json.gz)的事件 `47103587508`：`type=PushEvent`、`public=true`、`refs/heads/main`、`created_at=2025-03-02T03:06:00Z`（北京时间 03-02 11:06）。`before=6797c48002e977f2bc98ec4da1930f4cd46181a6`，`head=18940291d4cc9f295d5abbb983d0e62329925624`。这是存档中的**公开主分支事件加同 SHA 正文**，不是按 commit 时间推发表。该 head 的 [Gradio 原件](https://raw.githubusercontent.com/deepbeepmeep/WanGP/18940291d4cc9f295d5abbb983d0e62329925624/gradio_server.py#L947)自标 v1/首次发布；父版本 [README](https://raw.githubusercontent.com/deepbeepmeep/WanGP/6797c48002e977f2bc98ec4da1930f4cd46181a6/README.md#L132)仍是上游 Wan 及整模型 offload 说明，无该 Gradio 入口。这里只定该渠道公开事件和当窗最早取得的精确包，不以此宣称全球首公开时刻。README 的 Mar 03 是文内标签；issue #1 只是后续外部使用，不能覆盖原始 push。
2. **能进入贡献审阅，不足以采用宣传数字。** 上游 [I2V 父版](https://raw.githubusercontent.com/deepbeepmeep/WanGP/6797c48002e977f2bc98ec4da1930f4cd46181a6/wan/image2video.py#L295)在 denoise 循环整模型搬入 GPU；精确 v1 的 [加载路径](https://raw.githubusercontent.com/deepbeepmeep/WanGP/18940291d4cc9f295d5abbb983d0e62329925624/gradio_server.py#L424)对 I2V/T2V 组件按主机内存/显存 profile 调用 MMGP 3.2.1，可给 Transformer 与其他组件不同预算，并绕开 [I2V 的整模型迁移](https://raw.githubusercontent.com/deepbeepmeep/WanGP/18940291d4cc9f295d5abbb983d0e62329925624/wan/image2video.py#L305)。[VAE 峰值说明](https://raw.githubusercontent.com/deepbeepmeep/WanGP/18940291d4cc9f295d5abbb983d0e62329925624/gradio_server.py#L952)区分 denoise 权重驻留与 VAE 阶段的瞬时需求：后者仍可决定单卡能不能运行。可核的增量是给已有 Wan 推理增加按组件管理驻留的部署路径，不是新发明 MMGP、RIFLEx 或证明某容量普遍可行。初判 Design Delta 2 + System Reach 1 + Durability 2 = 5，走标准审阅；按版本、精度/量化、分辨率/帧数、主机 RAM、GPU 与全部阶段峰值区分条件，不能从作者示例和 issue 推导 2×、无损或吞吐。适合与 `INFER-GPU-MEMORY` 的权重驻留/阶段峰值比较；不提前签 Books 结论。
3. **实际停止点。** 同一 03Z 原档有 `47103622697`、`47103627670`（北京时间 11:10、11:11，两次 README 更新）。[15Z 原档](https://data.gharchive.org/2025-03-02-15.json.gz)完整过滤得到 `47111236178`，`public=true`、`refs/heads/main`、`2025-03-02T15:47:00Z`（北京时间 23:47），`before=4203fd37326746c838ad8b319a0418b67ccbf2d2`、`head=3731ab70e1d258b926b7a6fb823ae3af8391f212`。[精确补丁](https://github.com/deepbeepmeep/WanGP/commit/3731ab70e1d258b926b7a6fb823ae3af8391f212.patch)加入 I2V/T2V 向模型传入按 latent 帧数求得的 RIFLEx 时间 RoPE 频率，不只是开关文案；已检查实际变更，属同一家族的实质接入，不重复计候选，也不表述为新发明或归因于 offload。公开事件索引的下一次主支推送 16:49:22Z 已过北京时间右界；issue #1 和 18:00:47Z 调节亦在窗外。止于这条版本边界，不对后续版本展开审阅。

主作者请更新 SOURCES_A/README 的旧日期与版本阻塞，并纳入有界标准审阅及 Books 处置；如判不准入，需针对上述相对上游的实现增量给出具体反证，而不是复用旧的可达性理由。交接后重开本家族、覆盖表和最终状态，不重跑已核的无关来源。

### 覆盖与分层排除核验

- **覆盖范围：** README 具备当日 14 个每日来源、实际触发的 OpenReview 三稿及表外 WanGP；无 Weekly 等其他组。独立重抓 arXiv 五份原榜，只读日期及 New/Cross/Replacement 页头，前四份是 02-28（476/55/339），后一份是 03-03（434/42/361）。与历史规则一致，未把任何边界宽榜当本日入池。核 OpenAI RSS 1434 条以及 Anthropic Research 第 7 批、Meta publication p9、Qwen p3 等官方边界；取 DeepSeek #51 与同实体前窗证据，未见本窗修订。未逐页重走作者的所有辅助查询，也未把代表样本当全面召回。
- **Google 独立验收：** [2025 年 Publications](https://research.google/pubs/?category=2025)经父页和公开前端参数核实使用 `category=2025&search=…&page=…`，年筛选 699 条/47 页；`language model` 三页 38 条、`agent` 三页 40 条、`foundation model` 12、`multimodal` 14、`inference` 11，日期字符串搜索为 0，但只搜文本而非公开日期。核 DeepMind p3 上 KiVA/HCI for AGI 边界、Research 的 2/3 月 Blog 和 PlanGEN 的 arXiv/DataCite（`registered=2025-02-25T04:21:16Z`）；不能把全年目录逐条扫成当日报，也不能用文本搜索 0 宣称全覆盖。Google Research 的日级原档保留是恰当的，等待可按实际公开日定位的官方日档或具名原件。
- **机构 B 日期/版本层：** Moonshot 博客的 Muon 03-03、MoBA 02-19 与 [Moonlight DOI](https://api.datacite.org/dois/10.48550/arXiv.2502.16982)和作者 HF 历史相互核对；03-03 的缓存 hotfix 不入窗。Z.ai Research p2 原始状态 `hasMore=false`；CogView4 作者权重的首可见提交确为 UTC 03-03 12:20，03-04 官仓公告另记，未从任何一个字段倒推本窗首发。Baidu 当前 Research 档与 03-16 作者公告不能代替 03-02 旧档。MiMo 的首代作者权重历史从 UTC 04-29 23:41:27 起，不适用于已注册的 MiMo 公共研究线。MiniMax Director 原页 `2025-03-03T00:00:00.000Z` 是该公告日期，文案的“近期”不具体证明 I2V 实际开放时刻，也未披露内部机制；其旧目录与 Z.ai、Baidu 缺口接受明确隔离，未算覆盖通过。混元未访问。
- **Seed 目录、会议与纠错层：** 独立实取论文 token 60（15 条，下一 token 80）和 80（13 条，终页）、英文博客 20/40 与中文 40；Babel Tower（ID 217）的 `PublishDate` 是 UTC 03-02 16:00，等于不包含的右界，TC-MoE（ID 218）在 UTC 02-28 16:00。公开 OpenReview 搜索按精确 ID 核了 TC-MoE、FlexPrefill、Babel Tower 三条，未把 `mdate` 当公开；FlexPrefill 和 Comet 的 v1 两界分别落北京时间 03-03 和 02-28。定点比较 Comet v1/v2、SuperGPQA v1/v2 的 HTML 标题、段落、表格文本及图注，前者无文本差异，后者差异只落贡献者/机构名单；未将这一对比外推到未检查的二进制附件。HF 的 SuperGPQA 下一窗边提交为 UTC 03-03 19:52:38，未见本窗指标或题库纠错。普通排除另按过窗重复（TaxaBind、DeepSeek）、会期不等于公开（ToM4AI）、非实质 demo 变更（Distill Any Depth）分层抽查。
- **Books 与格式：** 当前草稿无待签的 Books 写入，现有 Books 工作树差异没有作为本日成果；WanGP 处置前不作 POST 签收。该版 `python3 -B scripts/validate_research.py --report papers/2025/03/03/README.md` 通过 V3 格式检查，不能弥补候选遗漏。

## 修订稿终验（2026-12-02）

复核者：Arendt（非作者）。登记为一个 WanGP 家族、两次北京时间 03-02 公开事件，与前次所核的两个 `public=true` 归档事件一致；新 README 和 SOURCES_A 已撤销旧版本阻塞，保持 14 个每日来源、具名 OpenReview 触发及表外 WanGP，既有分层抽检和历史目录保留不变。候选数、日期、停止点、`2+1+2=5`、首版本标准审阅通过。

重新实取 v1 Gradio L424–437、L947–963、父版 I2V L295–337、v1 I2V L307–315 与 requirements L19：父版在去噪前搬入整个 denoiser，offload 模式下去噪后搬出；v1 调 MMGP 3.2.1 的组件 profile，2/4 分给 Transformer 与默认组件不同预算。VAE 另有阶段峰值，作者数字仍无受控配置、端到端时延与配对质量，不采用 2× 或无损。算分不借用上述未证数字。

**唯一待补：23:47 接入的关闭分支缺保护。** 精确 head `3731ab70e1d258b926b7a6fb823ae3af8391f212` 的 [I2V L292](https://github.com/deepbeepmeep/WanGP/blob/3731ab70e1d258b926b7a6fb823ae3af8391f212/wan/image2video.py#L292) 与 [T2V L243](https://github.com/deepbeepmeep/WanGP/blob/3731ab70e1d258b926b7a6fb823ae3af8391f212/wan/text2video.py#L243) 无条件调用 `get_rope_freqs`，未启用时显式给 `RIFLEx_k=None`；[model.py L650–661](https://github.com/deepbeepmeep/WanGP/blob/3731ab70e1d258b926b7a6fb823ae3af8391f212/wan/modules/model.py#L650)仍把它传给 `rope_params_riflex`，后者在 [L62–69](https://github.com/deepbeepmeep/WanGP/blob/3731ab70e1d258b926b7a6fb823ae3af8391f212/wan/modules/model.py#L62)直接求 `k-1`。按这条代码路径，未启用分支会抛 `TypeError`，不是已验证的普通时间 RoPE 回退。已启用时传 `k=4`，作者正文对接入机制的描述仍成立；未运行整套历史环境，不外推到后续版本。请主作者在 §4 的 RIFLEx 段补这条精确版本限制，不改候选数、评分或本窗边界。

**Books 已有覆盖通过。** 实读 [Ch54「固定、动态与瞬时占用」](../../../../../books/part-05-inference-system/54-gpu-memory.md#固定动态与瞬时占用) 的 LightCache 段：它明确区分权重与缓存 CPU 迁移、去噪与 VAE 阶段峰值、阶段重叠时的同时活跃预算，以及 host 驻留、传输/同步和质量回归。是同一容量判断，不是仅同主题；WanGP 不另提供可采的新容量规律，RIFLEx 兼容性是这个版本的证据边界，不改变 Books 决定。核对工作树和暂存区，LightCache 段无本日改动；不把 Ch54 其他既有修改算入。

本版 V3 格式校验通过。整日结论：**未通过，仍待补齐上述一条精确补丁限制。** 修正后只需定点复核本候选证据段及状态，不重跑来源或改写 Books。

## 最终独立签收（2026-12-02）

- 复核者：Arendt（非作者）。
- 结论：通过

定点复核[修正后的日报 §4](../../03/README.md#4-证据与知识整合)：精确版本 `3731ab70` 的关闭态仍将 `RIFLEx_k=None` 从 `get_rope_freqs` 传入 `rope_params_riflex`，L658 的传参和 L67 的 `k-1` 与新增说明一致。正文正确区分了静态路径的 `TypeError` 与运行验证，未假定普通 RoPE 回退，也未外推后续版本。上轮唯一待补项关闭。

复用前述覆盖、日期和分层排除验收：本窗 1 个候选家族、2 个已核公开事件，v1 保持 5 分标准审阅，仅对同日实质接入作定点深入，不重复评分。Ch54 已有覆盖，无本日 Books 写入。Google Research、智谱、百度和 MiniMax 的历史目录保留项仍隔离，混元仍按用户要求停查，不作为无遗漏或整源覆盖的证据。V3 格式校验通过；除由主作者同步 README 状态、复核栏和移除已关闭待办，无剩余实质可执行工作。
