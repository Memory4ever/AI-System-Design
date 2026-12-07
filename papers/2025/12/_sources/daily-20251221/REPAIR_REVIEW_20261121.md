# 2025-12-21 Daily 增量补查独立复核

复核者：本日唯一独核 `01a1fd49-dfaa-7453-8c9e-d7a03f5d8194`；作者 `01a1fd49-e038-7f13-8ca1-93810f85a9d6`。以下先记研究差额，不预签日级或保存后终稿。

## 1. 本窗与复用边界

已读当前 AGENTS、Research/Report 合同、Sources 使用/每日/arXiv/触发项、研究 Prompt、ROADMAP、State 单日路由、本日原报告六节、冻结原档及具名 source/admission/current、Newton DAY/FINAL 与 root 接纳。增量只属于 **2025-12-20 BJT**，UTC 半开区间 `[2025-12-19T16:00Z, 2025-12-20T16:00Z)`；保留原 `2025-12-20T09:00:00+08:00 ～ 2025-12-21T09:00:00+08:00`、零旧候选行及连续原 §4。旧冻结档现有 SHA-256 `749cc6224d0d3c71422059645de133356750c9923e1b572b1fab9a966f83df3c`，其 blob 等于 Newton 记录的原始依据 `e7205609bb340e64bc1f9b9c80a8c50682745db9`，不要求等于后来已经补查过的当前 HEAD 报告。

按身份、版本、论点复用 [Newton 实际独核](./SUP_INDEPENDENT_20261015.md)、[原负侧与安全层](./INDEPENDENT_REVIEW.md)和[旧 root 接纳](./ROOT_REVIEW_20261015.md)。旧四组 156/13/33/50、各一页无 Next，去重 198 是 submitted 发现缓冲；另有相关标题补检和局部升级，216 导航、作者 191 AB/25 原标题、跨两角色 192 AB/24 仅标题不得计作本窗事件。旧独核 84+8 份唯一 AB、关联安全反证与 17474v2 必要域有效，不重全池、全部 Methods 或全版本。OpenReview 的 UPMRI 论坛 challenge 保持原停止，不请求该论坛/变更路径。只复用 14 每日来源和该触发源的已实际入口/停止，不扩每周、别日或整个 2025 年。

## 2. 实际联合界与异常反侧

读取 [2025 固定 availability 原件](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)、[官方现行规则](https://info.arxiv.org/help/availability.html)、[DataCite 字段定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)及[同月历史延期依据](../ARXIV_DATE_RECOVERY.md)具名段。相邻常规公告 Thu 12-18 和 Sun 12-21 的 20:00 EST 对应 **BJT 12-19、12-22 09:00**；已知年底调整不涉及本窗。日程不是某稿实际公开证据。

独立查询 DataCite `GET /dois?client-id=arxiv.content`，`query=registered:[2025-12-19T16:00:00Z TO 2025-12-20T15:59:59.999Z]`、`page[size]=5` 返回 total=0、totalPages=0。等路由 UTC 12-19 和 12-22 整日正控（`page[size]=3`）：1208/403 页、985/329 页，均取首 3 条元字段后停止；UTC 12-20 整日也为 0/0。固定正控 [2512.15967](https://api.datacite.org/dois/10.48550/arXiv.2512.15967) 给 `Submitted v1=2025-12-17T20:52:42Z`，包络 `12-19T01:00:00Z .. 02:47:29Z` 全在 12-19 BJT。12-22 精确正控 17452 如下。空查只说明该用户端注册索引切片无登记；不排迟登记、修订、其他渠道或非索引项，不能单独证明无公告。

以下为从精确 DOI 原件独立读取 `id/doi` 与 arXiv publisher、`arxiv.content` client、`findable`、唯一 v1 Submitted 和原 `registered` 后的复算；`created` 未作界。表中日期和时间均 UTC，`.000Z` 是原登记精度，结果是北京时间公告日，不是全球首公开或实际时刻。

| DataCite 原件 | v1 Submitted | 最早常规公告下界 | registered 上界 | BJT arXiv v1 |
| --- | --- | --- | --- | --- |
| [2512.17250](https://api.datacite.org/dois/10.48550/arXiv.2512.17250) | 12-19 05:34:52Z | 12-22 01:00:00Z | 12-22 02:40:21.000Z | 12-22 |
| [2512.17452](https://api.datacite.org/dois/10.48550/arXiv.2512.17452) | 12-19 11:08:58Z | 12-22 01:00:00Z | 12-22 02:45:02.000Z | 12-22 |
| [2512.17493 UPMRI](https://api.datacite.org/dois/10.48550/arXiv.2512.17493) | 12-19 12:04:58Z | 12-22 01:00:00Z | 12-22 02:45:59.000Z | 12-22 |
| [2512.17436 Miloco](https://api.datacite.org/dois/10.48550/arXiv.2512.17436) | 12-19 10:43:37Z | 12-22 01:00:00Z | 12-22 02:44:40.000Z | 12-22 |
| [2512.17474 语音评价](https://api.datacite.org/dois/10.48550/arXiv.2512.17474) | 12-19 11:40:49Z | 12-22 01:00:00Z | 12-22 02:45:33.000Z | 12-22 |
| [2512.17344 overlap](https://api.datacite.org/dois/10.48550/arXiv.2512.17344) | 12-19 08:35:51Z | 12-22 01:00:00Z | 12-22 02:42:33.000Z | 12-22 |
| [2512.17435 overlap](https://api.datacite.org/dois/10.48550/arXiv.2512.17435) | 12-19 10:40:16Z | 12-22 01:00:00Z | 12-22 02:44:38.000Z | 12-22 |
| [2512.18099 SAM Audio](https://api.datacite.org/dois/10.48550/arXiv.2512.18099) | 12-19 22:14:23Z | 12-23 01:00:00Z | 12-23 03:32:59.000Z | 12-23 |
| [2512.18215 Single-Rollout RL](https://api.datacite.org/dois/10.48550/arXiv.2512.18215) | 12-20 05:07:53Z | 12-23 01:00:00Z | 12-23 03:35:42.000Z | 12-23 |
| [2512.18477 STORM](https://api.datacite.org/dois/10.48550/arXiv.2512.18477) | 12-20 19:40:25Z | 12-23 01:00:00Z | 12-23 03:41:54.000Z | 12-23 |
| [2512.15926 DSO](https://api.datacite.org/dois/10.48550/arXiv.2512.15926) | 12-17 19:43:46Z | 12-19 01:00:00Z | 12-19 02:46:32.000Z | 12-19 |

UPMRI 另有 [2025 IPMI 正式日程](https://ipmi2025.org/scientific-program.html)确认同三位作者的旧题，不能由旧题或 OpenReview 名称推 parallel 扩展首次公开。两 overlap 只关闭当前这两个 arXiv v1 日门，不消除旧稿与实质差异责任。语音当前 v2 作者与旧 Newton 已定点核表内反侧，不将 2026 结果倒填。另对读 DSO 精确 [v1](https://arxiv.org/abs/2512.15926v1)/[v2](https://arxiv.org/abs/2512.15926v2) 题摘/作者字段和 Submission history：v2 原字段为 `2025-12-20T01:38:32Z`，作者列增加，核心题摘不变。周五 20:38 EST 的提交不是当天公开；最早常规队列是 BJT 12-23，不能拿 v1 的 DOI registered 给 v2 上界，也不从相同题摘断言逐字无更改。[作者机构发布页](https://machinelearning.apple.com/research/direct-steering-optimization)的 2026 年 4 月发表不是本窗。

## 3. 具名机构原件

- **SAM Audio**：[Meta 12-16 公告](https://ai.meta.com/blog/sam-audio/)明确说当日分享相应研究论文，直链的[同题同作者 Research 页](https://ai.meta.com/research/publications/sam-audio-segment-anything-in-audio/)也标 12-16 并提供论文下载。该机构已正面报告窗前披露；当前 CDN 下载 cache miss，未证明机构 PDF 与较后 arXiv v1 逐字相等。
- **MiMo-VL-Miloco**：[官方仓 News](https://github.com/XiaoMi/xiaomi-mimo-vl-miloco#-news)区分 11-14 两个权重和 12-22 技术报告，后者与独立 arXiv v1 界一致。不是用权重发布日期替技术报告日。
- **Seed1.8**：[Seed blog](https://seed.bytedance.com/en/blog/official-release-of-seed1-8-a-generalized-agentic-model)的 12-18 与 [Portfolio](https://seed.bytedance.com/en/seed_model_portfolio)的 12-17 都早于本窗。Portfolio 原链实际恢复 [48 页卡](https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/research/Seed-1.8-Modelcard.pdf)，核首页与下一页提要，只复核身份、日期与证据类型；首页 `arXiv:submit/7089487 17 Dec 2025` 不是公开时间。这次不再称 PDF 正文失效，独立卡片的精确首公开仍未证。
- **GLM-4.7**：不重旧核心与 footnotes。定点线索 [vLLM recipe](https://github.com/vllm-project/recipes/blob/main/models/zai-org/GLM-4.7.yaml)当前文件显示 `date_added=2025-12-20` 与 `date_updated=2026-09-18`，是维护字段；仓内精确相对路径 `models/zai-org/GLM-4.7.yaml` 的 REST 历史首批 8 项，最早为 2026-04-20 YAML 重构、另有 2026-09-18 parser 更新，未追旧路径；不授 2025 发布或否定旧 recipe 曾存在。不能替代已核的官方 12-21 目录/12-22 release，也不能倒填后来的 MTP、parser、兼容性等属性。不扩扫 vLLM 周源。

## 4. 有界题名补检与独立准入

独立追加三组按明确日期的主题搜索，检索 `LLM inference/KV cache/quantization/MoE`、`foundation model training/reinforcement/reasoning/agent/multimodal`、`diffusion/multimodal/world model/parallel/GPU/compiler` 及相关正式网站与具名标题，读取返回的相关项后停止；仅对下列原件、上文两份提交日易冒充公告日的题名和具名同源版本追索。搜索摘要、推荐清单和模型库提交不承担日期或机制证据。不全扫临床、会议、按需系统或宽分类。

| 表外身份 | 实际原件、差额与校准 |
| --- | --- |
| [Nunchaku Z-Image-Turbo 4-bit](https://github.com/nunchux-ai/nunchaku#news) | 当日官方公告；[固定 HF 树](https://huggingface.co/nunchaku-ai/nunchaku-z-image-turbo/tree/b43333ed384349909ecb7f9cd90785344694c2c8)证明 r256 INT4 权重存在，上传提交为 12-20T03:09:56Z、4,546,148,632 bytes，其他 rank 有早先提交但不由此授早公开。当前卡的 rank 和 GPU 建议不含同条件质量、端到端延迟/显存/可用性对照，Performance 空；不把 2026 v1.2.0 的收益归给当日。是同一 SVDQuant 的新规格产物，不是新的设计或可证资源质量边界。关闭。 |
| [AEPO / ARPO 32B](https://github.com/RUC-NLPIR/ARPO#news) | 当日公告实际为 QwQ-32B 的一对 [AEPO](https://huggingface.co/dongguanting/QwQ-32B-AEPO-DeepSearch)/[ARPO](https://huggingface.co/dongguanting/QwQ-32B-ARPO-DeepSearch) 权重；两卡当日更新，权重上传提交分别 12-18、12-17，并不决定何时公开。新增同尺度可用产物是实情，GAIA/HLE 四数及同基座不足以确定训练数据、预算、评测的可比性，不能把差值当算法或扩尺度反证；7 月/10 月论文的新法不重入。关闭。 |
| [Entropy Mechanism Survey, TechRxiv v1](https://d197for5662m48.cloudfront.net/documents/publicationstatus/297228/preprint_pdf/c38832192dcc5ec696672e7bef51b456.pdf) | 官方 PDF 页脚 Posted on 20 Dec 2025，DOI `10.36227/techrxiv.176620808.83852304/v1`。实际完整摘要及 §2 Fig.3/4、§3 分支/早停/一致性例与附录 A、限制。五旋钮把旧 PPO/GRPO 的样本、优势量、clipping、KL、目标改写分开，有解释价值；附录按基模/配置整理七项数学任务，明确不做异质条件下的 head-to-head，未提出新的机制、选择条件或可归因反证。关闭理由不是综述体裁。 |
| [eLLM v0.0.1 公告](https://github.com/lucienhuangfu/eLLM#-progress-and-updates) | 现 README 写明 12-20 开源，和 [2025-07 作者预印](https://www.researchgate.net/publication/393416965_eLLM_Achieving_Lossless_Million-Token_LLM_Inference_on_CPUs_Faster_Than_GPUs)的 elastic graph、固定容量连续 KV 机制分开。发布 tag REST 返回 404、现 tags 无同名；[历史近邻 7a5200b](https://github.com/lucienhuangfu/eLLM/tree/7a5200b752ed1c7abdf482a130e2b72f3e379c1b)只作可检查源快照，不冒正式 release SHA。实际读 README、Cargo、lib/compiler、attention run 声明和主体：Cargo 自报 0.1.0，runtime/serving 等 mod 声明及该 run 主体注释，支持原型而非当时稳定全栈。精确 v0.0.1 产物未锁，不能把现 main 的 benchmark/功能回填；无可核的独立机制增量，采用关闭，精确发布快照保留为边界。 |
| [SparseWorld release](https://github.com/MSunDYY/SparseWorld/blob/7430df5612d9ca27143ad66b4d2bc07c7b2c2214/README.md) | 精确 7430df 12-20 公告、[固定 HF 上传树](https://huggingface.co/MSunDYY2001/SparseWorld/tree/8a9a8f16223d64c520e57646211e6523ca51ed90)含 epoch_56.pth；[旧论文](https://arxiv.org/abs/2510.17482v1)的 arXiv v1 联合界 10-21，稀疏动态 query、ego/state-conditioned 预测和训练日程原已披露。定点核父 67f262d、发布 diff 和实际 R50 配置：旧检测器已存在；当日目录重命名、清理 pretrain/loss、测试入口等有真实实现整理，不是新机制；配置的 720 queries 和具体训练参数可复查，不能把 2026-01-14 上传的日志或现 README 的 17 GB 声称视作 12-20 对照。无新增适用边界或已复现；关闭。 |
| [Generative Recommendation Survey, TechRxiv v2](https://d197for5662m48.cloudfront.net/documents/publicationstatus/297244/preprint_pdf/4638ef45e74dc2df533af81aff97a7d3.pdf) | 原 PDF 页脚 12-20，完整题摘与贡献段为既有推荐系统按架构、功能、表征、训练/对齐四维分类及已发表规模法则汇总，未提供主线模型的新训练/推理机制或可迁移反证。不用领域词机械排除，未扩版本调查。关闭。 |

另独立读取 [Entropy v1 Crossref](https://api.crossref.org/works/10.36227/techrxiv.176620808.83852304/v1) 和 [Generative Recommendation v2 Crossref](https://api.crossref.org/works/10.36227/techrxiv.176523089.94266134/v2)：精确题名/版本对应且 `posted`、`published` 均为原日期级 `[[2025,12,20]]`，与 PDF 页脚一致，不征用 DOI `created`。上述是同窗发布事实、日期反侧与分层负侧，不是“周末无事件”或“当窗不存在有价值研究”。四项作者首批及两项独核补检的处置已直接告知配对作者；候选、评分、Books 和普通待办仍以六节实际稿为验收对象。

## 5. 实际进行中稿 DAY：六部分通过

已从磁盘完整通读 16:57:44 [进行中稿](../../21/README.md)的六部分和[作者实际过程 §1–4](./REPAIR_20261121.md)。初读 SHA-256 `90bcef1c1c585ee17a20a24473c312d7724c52bf4c2b17d8aa2a3387f0cad7c7`；读回修正的 eLLM 来源行，`7a5200b…` 的 12-19T10:28:07Z 是 BJT 12-19 18:28:07，正式改成“窗前近邻 commit”。实际修正稿 SHA-256 `984fa5a042b5d4cb0371d589cb6c39d816ecaf9a9c28a7e14b3671d09f85694d`。RoboGuard 的 [IEEE 日期说明](https://rasevents.org/uploads/documents/pdfviewer/5e/29/233870-0174.pdf)与 [arXiv 版本字段](https://arxiv.org/abs/2503.07885)独立回核：12-20 为期刊修订收件，不是当日公开纠错/安全变化；不展开操作内容。CodeGEMM/LOCK-LLM 仅复核作者已经保存的身份、批次与停止责任，未另进或绕开被拒的虚拟会场。

| 报告部分 | 实际复核结果 |
| --- | --- |
| §1 结论 | 只补 12-20 BJT，遇旧公告层不重审；候选/证据审阅/Books 写入均 0，真实六项新线索为五关闭和 eLLM 精确产物外部保留。旧 191 题摘处置是发现层，不是新候选数；不声称当天零研究。 |
| §2 来源 | 14 每日 ID、实触发 OpenReview、7 条表外/辅助来源共 22 行。旧入口与实际停止精确复用，新联合界和 0 结果有邻近正控；专题搜索仅有界首屏、相关官方题名及具名回核，不把宽清单转作 Methods 队列。修正后的 eLLM 时间不再与作者包冲突。没有将历史限制造成已验证全覆盖。 |
| §3 候选 | 新事件公开凭据与准入独立：权重与代码确有交付，未披露足以改变设计/评价的新证据；两篇综述按实际机制与评价关闭，不按文类一刀切。eLLM 已识别公告但没有经过日门和贡献门的精确新技术命题。旧空候选行保留，未压减候选或重定其日期。 |
| §4 证据和 Books | 冻结原两段连续且逐字保留，新增段只注明日期与采用限制。旧功能/安全/设计反证和 17474v2 条件、两条 overlap、17276 后版撤回均按原角色复用。无新分数或必要 Books 整合/写入，也不冒已有覆盖或整合完成。 |
| §5 缺口 | 组内目录、UPMRI 外部同名增量/平台停止、eLLM 快照、Seed 独立卡日、会议个体日期保留相应补件与定点条件，不用于正面证据；常规日门路径已消费，不把在手原件留作 hold。没有待作者研究或待书稿复核。 |
| §6 独核 | 作者与 sole 独核身份不同；上轮实际 Newton/Feynman 只复用有效层，本轮新增六项均实际核准入；日期正控、相关标题/负侧及具名安全/修订边界分层明确，不外推全池/全文。这里签当前 DAY，不签尚未保存的完成态。 |

实际机械交叉核：进行中稿 V3 通过；冻结档 SHA、原小时窗、补充自然日、六节顺序、旧空候选行、连续原 §4 和当前本地引用检查通过；未把作者包末尾空白当语义缺口，已告作者在实际自读记录写入后用限定检查消除。**DAY 通过。** 待作者真实保存完成态、磁盘全文自读及当前 V3/引用/限定 diff，再由同一独核核实际终稿。

## 6. 实际完成态 FINAL：通过

2026-11-21T17:05:23+08:00，实际核 [完成态日报](../../21/README.md)（检查时间 `2026-11-21T17:03:08+08:00`），SHA-256 `2d1e6b95bfd6b4522715a98e01d698a0159b94f37efec243c2774e06a963e458`。已读保存态抬头及六部分，含最终 §5 显式终态标志和重开条件、§6 对本次实际 DAY 的引用。按节与 DAY 稿复算，§1–4 完全一致，实际差额为完成抬头、§5 的已验状态/终态标志、§6 的当前复核及验证说明；没有新增采用、消失保留项或 Book 命题。已读 [作者实际保存及磁盘全文自读 §5](./REPAIR_20261121.md#5-实际保存磁盘全文自读与验收交接)，时间与 SHA 同一文件，不把转述或旧完成态作为本轮证据。

当前 V3（1 份）、原小时窗/补充自然日/基线 SHA/空候选行/逐字连续原 §4、六部分顺序、15 唯一来源 ID/22 来源行、日报及作者/独核记录的本地引用、限定 working/cached diff-check 和本轮新文件 whitespace 检查均通过。两个新文件实际有内容，`git diff --no-index --check` 无诊断；未将空索引 diff 用作语义证据。此轮无通过准入且落窗的候选、无 Books 写入或普通待办；五个发布/综述线索按具名理由关闭，eLLM 精确快照及其余外部缺段隔离，不是零公开、无遗漏或安全/性能保证。

**同一 sole 独核的实际 FINAL 通过，2025-12-21 可交 root 机械验收与 State。** 不要求作者为回执再次保存，不改 Books、State、索引、公共规则或其他日期，不替 root 更新总数。
