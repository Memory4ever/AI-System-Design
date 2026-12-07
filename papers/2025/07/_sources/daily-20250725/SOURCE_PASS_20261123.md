# 07-25 Daily 后批来源与版本止点

窗口 2025-07-24 北京时间。只补当期具名线索与官方切片；原公告和专业分层起点见 [CALIBRATION](CALIBRATION.md)。739 个唯一 ID（416 New、55 Cross、268 Replacement）和两批准入已经[主会话确认](INDEPENDENT_ENTRY_20261123.md)。后批六项、定点准入 #217 及日级重开的 #193/#244/#325 的实际作者证据见[日报 §4](../../25/README.md#4-证据与知识整合)。下列阶段记录由文末送核范围、来源止点及实际处置更新；日级未签。

## 后批准入请求（已获独立准入）

| 家族 | 窗口证明与增量 | 后续边界 |
| --- | --- | --- |
| New #329 [Seed LiveInterpret 2.0 v1](https://arxiv.org/abs/2507.17527v1) | 当窗公告、[作者论文页](https://seed.bytedance.com/en/public_papers/seed-liveinterpret-2-0-end-to-end-simultaneous-speech-to-speech-translation-with-your-voice)原文题摘、[作者 Audio 列表和发布](https://seed.bytedance.com/en/blog_list/audio)同核归一。与作者所指的上一代语音转文本同传相比，2.0 提出语音理解与语音生成的双工同传路径，值得看增量读写与延迟/质量各自的分母。 | 首轮只核双工条件与延迟协议：首字/成对延迟/整体段落不互换，不能把厂商宣传的单个秒数当长程真实会话承诺。不核或记录声音模仿流程、身份转移或使用方法。拟 owner `MULTIMODAL-GENERATIVE-PARADIGMS`；待非作者准入。 |
| Replacement #643 [Demystifying NCCL v2](https://arxiv.org/html/2507.04786v2) | [v1](https://arxiv.org/html/2507.04786v1) 与当窗 v2 的精确 HTML 对照：v2 扩写 §IV / 网络代理与 RDMA 数据/完成说明，并新增 §V-D channel-to-CUDA hierarchy，将活跃 channel 映到 CUDA grid/block，原定性和 benchmark 节后移。是可入复核的技术说明差额，不是 NCCL 新 release。 | 只审新增路径、CUDA 层级与支持证据；绑定实际 NCCL 版本、算法和 transport。沿 v2 新段定点对照相关官方实现或说明，若模型假设与实现不符，隔离该部分。不把论文叙述外推为所有 NCCL 版本、拓扑、协议均如此。拟知识路由 Ch36，作为修订不重计分；先请独立准入。 |
| Replacement #512 [Language model developers should report train-test overlap v2](https://arxiv.org/html/2410.08385v2#S7) | 精确 [v1 §4.3](https://arxiv.org/html/2410.08385v1#S4.SS3)与 v2 §5.3 已对读：30 个模型、9 个有足够披露，不能当新增发现。差额是 v2 §7、附录 B–D 的共享算子/基准协议试验，以及只交分数、能分享 n-gram 与仅有旧二元版本的可比边界。 | 查协议能否复算最低可比较读数，先区别训练阶段与授权输出，不能把旧的二元读数、逐例信号或不同实现直接混算。不是推断任意私有训练集已知或抗泄漏保证。拟知识路由 Ch66，作为修订不重计分；先请独立准入。 |

## 定点排除与待核

- Replacement #667 DistFlow：[v1](https://arxiv.org/html/2507.13833v1) 与 [v2](https://arxiv.org/html/2507.13833v2)固定原件结构化比较正文段、标题和表行，所见改动只有摘要给已有方法补 [siiRL 实现链接](https://github.com/sii-research/siiRL)。公告明示是 Replacement，不重复认论文首次公开或性能改判；未核链接所指制品是否另有本窗 release，仓库首页/可访问不等版本发布。旧日期文件未读改。
- New #77 [arXiv v1](https://arxiv.org/abs/2507.17015v1) 与 [ACL Anthology](https://aclanthology.org/2025.acl-long.779/)同题，会议 PDF 的 07-27～08-01 是会期。官方 OpenReview 公开题名检索实际返回论坛 `xrgXaOV6dK`、`readers=everyone`、`cdate=2024-09-26T11:44:16.094Z`、`mdate=2025-02-05T06:08:55.372Z`，无 `pdate`；该行的 PDF URL 与已定位 [ICLR 2025 文件](https://openreview.net/pdf/f3702e98c2bdb1ab8c6fb6cf318b255b6b82d5aa.pdf)精确相同。当前可见权限加创建/修改日期不等历史公开日；官方 forum notes/edits 详情请求要求人机验证，停止、不绕。只以旧稿带公共日期的同核记录重开。不取执行程序或安全操作。#413 的 [Scale 07-23 日期级条目](https://labs.scale.com/papers/rubrics_as_rewards)只跳 [arXiv](https://arxiv.org/abs/2507.17746v1)；需要保留原时区/原始正文链接的当时回放，不能用后来 v2 的正文或数字解决先后。
- Replacement #577 **AirCache v3 隔离，不评分**。官方 [v2 撤回页](https://arxiv.org/abs/2503.23956v2)明确说明方法错误影响中心结果，固定 PDF/HTML 返回 404；这不等于 v3 撤回。[v1](https://arxiv.org/abs/2503.23956v1) 与[本档 v3](https://arxiv.org/abs/2503.23956v3) 的精确 HTML 去页眉和版本路径后文本/标记一致；两个官方 PDF 均 15 页，去 arXiv 页眉及空白后的提取文本均 59,252 字符，SHA-256 `e8539140d493313ef6ff5236b45fef553fa598a569d2503bede393e9cb5a72de`。这证明所比正文未见修正，不证明附件每个像素或测试制品同一，也不认定论文造假。论文重新可取本身不足以消解撤回理由。仅在作者/出版方给出具体错误、受影响中心结果及 v3 对应的修复版本或可核更正时，定点重开；不把 v1/v3 的速度或缓存保持率作本窗正证或 Books 证据。
- Replacement #675 [SegQuant](https://arxiv.org/abs/2507.14811v2)：比对精确 [v1](https://arxiv.org/html/2507.14811v1) 与 [v2](https://arxiv.org/html/2507.14811v2)，303 个结构化正文/标题/图注/表行只一项变化；去版本路径/水印后 HTML 差为作者栏、通讯标记和引言中 spatial/semantic 的措辞。未见方法、量化边界或评价表的实质差额，本档不重收；不据此给随后的版本定性。Replacement #694 [EarthCrafter v2](https://arxiv.org/html/2507.16535v2) 与 [v1](https://arxiv.org/html/2507.16535v1)去水印/版本路径后 HTML 一致，未见本档独立受理的正文变化。两案都不宣称引用图件二进制相同；只有具名图表反证或另一个实际制品事件才重开。
- #483 仅为综述/整理样本，未判定逐版本无差额。继续的普通主题须从实际题摘推进，不把上述强信号当整池清空。

## 日频具名切片

- **Seed**：官网自身脚本公开目录为 `/api/get_article_list_v2`。已按 `count=20&locale=en&publish_year=2025&page_token=0` 加正常网页头 `x-tt-locale: US`，分别请求 `article_type=1`（论文）、`2`（博客）。两者 HTTP 200、各实际 18 行、菜单字段 `has_more=true` / `next_page_token=20`。论文首面第 12–14 项为 07-31 Seed-Prover、07-24 LiveInterpret 2.0、07-21 GR-3；博客第 11–13 项为 07-31 Seed Diffusion、07-24 LiveInterpret 2.0、07-23 Seed Prover。到日前后边界后停，未扫剩余年份分页。LiveInterpret 目录日期有[具名公开正文](https://seed.bytedance.com/en/public_papers/seed-liveinterpret-2-0-end-to-end-simultaneous-speech-to-speech-translation-with-your-voice)及原榜独立支撑；目录字段仍不是精确发布时刻。不以邻日前后的 CMS 日期裁决别家族首发。
- **Google**：[Research Blog 2025-07 列表](https://research.google/blog/2025/07/)实际邻接 07-28、07-24、07-22。07-24 生产适配原文区分 DP 联邦先训小 LM 和用合成数据适配大模型，核心纠错论文是 [2505.18488v1](https://arxiv.org/abs/2505.18488v1)旧核；不重复收该机制或将整篇综述归为新。DeepMind Publications p2 与 Google Research Pubs 尚未获得目标日历史夹窗，不能用已完整的 Blog 切片替代。
- **Qwen**：博客原入口和 p2 的 07-22 Coder 及 06 月记录；当前作者 [Qwen-MT 原帖](https://qwenlm.github.io/blog/qwen-mt/)有 07-24 22:00 `+08:00`。集团 07-24 合集中只重复具名 Coder 的部分不纳；本日 MT 采用结构化字段示例。**Anthropic**：直接原件为 [07-24 Alignment Science Blog](https://alignment.anthropic.com/2025/automated-auditing/)；仅采用评价分母、已知参考与开放探索、独立人审，入口可达不等同期全 Research。**OpenAI**：Research Index HTTP 200；目标日连接器说明是产品能力增加，未披露本项目所需机制，不能据此关闭研究流。
- **Meta**：FAIR Research 原入口 HTTP 200；工程 AI Research p2 的 08-04 与 07-16 是工程流近邻，尚缺同步 FAIR 学术切片。**Z.ai**：当代 Research 与 release notes 均返回 200，未取得同期论文页。**DeepSeek**：主页与 API News 回应成功，完整的时序夹点仍待确认。**Moonshot**：Platform Blog 08-01 与 07-17 夹窗；仅此切片可界定。**百度**：官方 Research 的 08-14 与 06-30 夹窗。**小米**：官网 Papers 的 09-19 与 06-04 夹窗。**MiniMax**：中英 Blog 和 Agent Tech 实取 HTTP 200，Agent Tech 发生公开站点迁移，未以当前页倒推 07-24，M1 [07-23 原件](https://www.minimax.io/news/minimax-m1-now-available-on-together-ai)只作窗外身份线索。
- **代码子流**：在官方 GitHub API 对 DeepSeek R1/V3、Kimi-K2、PaddlePaddle/ERNIE、XiaomiMiMo/MiMo、MiniMax-M1 的默认分支提交查询使用 UTC `2025-07-23T16:00:00Z` 至 `2025-07-24T15:59:59Z`。六个返回 403 明示 rate limit，未改身份/绕过，不能记为空提交结果。恢复后只重做这一段，或采用具名发布与真实同窗 patch，不把代码缺口扩大到无关活动。
- **停查**：腾讯混元所有渠道均停止。未主动扫描每周源；按需 OpenReview 仅因 #77 的具体早稿信号，不绕人机验证。前阶段列出的历史切片和后批准入，以文末实际止点为准。

## 实取历史回放补查

- [OpenAI Research Index](https://web.archive.org/web/20250723205638id_/https://openai.com/research/index/) HTTP 200，回放为 07-24 04:56 BJT，实际列表前两条 07-22 Penda、07-17 Agent；只证日内早段还可见这些，缺窗末。 [Anthropic Research](https://web.archive.org/web/20250724035905id_/https://www.anthropic.com/research) HTTP 200，07-24 11:59 BJT；同期主 Research 入口未列当日条目，但另有实际对齐研究原件，两个子流不能互相代签。
- [FAIR Research](https://web.archive.org/web/20250721211030id_/https://ai.meta.com/research/) HTTP 200，邻近回放只是主题入口。 [DeepMind Publications](https://web.archive.org/web/20250725085209id_/https://deepmind.google/research/publications/)与 [Google Research Publications](https://web.archive.org/web/20250725114041id_/https://research.google/pubs/) HTTP 200，均是近日定点回放而非目标日日榜；前者可见 07-16 等机构条目，后者公开列表可定位论文但缺逐条日期。具名 [Teamwork](https://research.google/pubs/teamwork-makes-the-dream-work-framing-ai-agents-within-transactive-memory-theory/)读原摘后只把团队认知理论用于组织观察，无可验证 Agent 状态或协作设计增量，不进入当窗。具名 [SSDTrain](https://research.google/pubs/ssdtrain-faster-large-language-model-training-using-ssd-based-activation-offloading/)与旧 [TBA](https://arxiv.org/abs/2408.10013v1)具名同核线索，回放不是首发；不以近日报站认定首发。Z.ai Research、MiniMax Agent Tech 的最近回放指向 2026，未拿错年回放作 2025 覆盖。
- [OpenAI Research Index 的定界 CDX](https://web.archive.org/cdx/search/cdx?url=openai.com%2Fresearch%2Findex%2F&from=20250723&to=20250725&output=json&filter=statuscode%3A200)实际只返回三个 07-23 UTC 捕获，最近仍为 07-24 BJT 的早档；精确入口不能提供窗口尾部。已另读 OpenAI 官网 07-24 产品说明，不等 Research 扫描归零。待证限定为窗尾公开 Research 列表/可回放时序，或具体当日技术报告的作者发布与日期；无新增具名线索不再轮询该 CDX。
- [Anthropic Research 近邻后档](https://web.archive.org/web/20250725010426id_/https://www.anthropic.com/research) HTTP 200，为 07-25 09:04 BJT，只作后侧换档控制。与目标日 11:59 的前回放都可读，所查 Research 首页近邻材料仍为 07-17/18；Alignment Science 当日原件另收。对这两个公开切片的检查已完成，不假定全部内部研究或其他媒体已穷尽。
- [DeepSeek Research & News](https://www.deepseek.com/en/news/) 可见相邻研究条目 10-21 DeepSeek-OCR、05-14 DeepSeek-V3 工程报告；[API News](https://api-docs.deepseek.com/news/news250821/)可见 08-21 V3.1 与 05-28 R1 更新相邻。[官网近邻后档](https://web.archive.org/web/20250725044011id_/https://www.deepseek.com/en)仍显示 R1-0528。以上完成了两个日期流的具名切片，R1/V3 代码窗内查询 403 另保，不用新闻冒充代码。FAIR 专门 Publications 的最近有效回放是 07-15，Kimi Platform Blog 近邻回放指向 2026，英文 Z.ai Research 该查询无可用回放，两个 MiniMax 中英博客的最近回放都在 2026；未拿这些结果补完成。
- Qwen 中英原 [中文发布](https://qwenlm.github.io/zh/blog/qwen-mt/)与英文发布均给 `2025-07-24T22:00:00+08:00`，只认同一发布家族。与独立准入口径统一为 2+1+2=5，不将字段规模算跨系统机制。

## 续批有界专业样本

仅对已读的完整当期题摘补必要版本、具名正式渠道或一处关键对照。表内为初步记录；本轮仅把其中 #223/#279/#363 与上一段的 #329/#643/#512 升为日报候选，状态以后段为准。

| 原榜 | 已完成的证据动作及结论 | 最小续查 |
| --- | --- | --- |
| New #223 [R-Stitch v1](https://arxiv.org/html/2507.17307v1#S3.SS2) | v1 §§3.2/4 原件已核：小模型置信不足时同一步改由大模型生成，大模型也可交还控制；没有用目标模型逐 token 验收的契约，所以不能当作等分布 speculative decoding。v2 是 07-24 22:39 UTC 提交（BJT 已是 07-25），[ICLR 2026 稿](https://openreview.net/pdf/82bec138c969970d2265ed35a6ef36617626fa41.pdf)的 entropy 口径不能倒填 v1 的最大概率。 | **拟准入。** 保 v1 固定数学模型/greedy 上的延迟–质量对照，必要时查前缀同步、切换时上下文和硬件；不从 §3 的切换描述补出未披露 KV 实现。不用后版指标。 |
| New #279 [PTQ 组件对照 v1](https://arxiv.org/html/2507.17417v1#S3.SS4) | v1 §3.4/Table 9 原件已核：同是 GPTQ，WikiText2 PPL 从单 scaling 到优化 rotation+scaling，INT4 为 134.85→11.80，MXFP4 为 13.06→12.61。支持“变换值不值得做依赖数值格式和代价”，不照录 scaling 在 MXFP4 总是优于 rotation 的文字概括。 | **拟准入。** 还须固定模型、W/A 和 group/channel 作用域、基线及真实 kernel 账；不同粒度不是公平的格式纯消融，不以 PPL 宣布部署净收益。 |
| New #363 [WSM v1](https://arxiv.org/html/2507.17634v1#S3) | v1 §§3.1–3.3/4.3.3 原件已核：对同一训练轨迹上的 checkpoint 加权，可等价改写为给既有更新向量重加权；作者为推导简化忽略优化器状态。后续 [ICLR 正式稿](https://openreview.net/pdf?id=HhThhjKyfw)不替当窗 v1。 | **拟准入。** 因为真实训练路径会随 LR 改变，只审“保训练主干、另导出加权产物”，不认动态等价或恢复 optimizer；对照继续核 window、频率、存储/选优成本和 WSD。 |
| New #121 [BucketServe v1](https://arxiv.org/html/2507.17120v1#S4) | 已读 v1 §IV 与 §V-A/B：长度桶边界可分合、批大小由显式内存预算近似控制。4×A100 的在线混合负载达到 80% SLO 时与 DistServe 1.93×，离线和 UELLM 对比是另一分母。论文自称基于 vLLM/PagedAttention，不等按 `max length × batch` 的浪费代理就是真分页 KV。 | **按有限证据关闭。** 本窗不提名、不评分；不能把整栈差额单归桶。只在出现同引擎、同分页、同负载的去桶对照或等效可归属新证时重开；不为补候选扩读。IEEE SmartData 事件只保身份，不将会期改作本窗日期。 |
| New #217 [VLA-Touch v1](https://arxiv.org/abs/2507.17294v1) | 完整题摘与固定 v1 必要段已读。基础 VLA 在触觉阶段不重新微调，不等没做过无触觉任务适配；触觉分给高层规划与独立训练的动作修正。[作者 Publications](https://jxbi1010.github.io/publications/) 将 VLA-Touch 与另一篇 ICRA 的 Koopman 工作分别列出，不能把 ICRA 字样倒填首发表。 | 主会话独立核两条移除臂，放行 2+2+2=6。已收录，仅报告；没有延迟或安全保证。 |

## 六项作者处置与边界复验

- #329、#223、#279、#363 按独立放行的 6 分标准采用；#643、#512 是重要修订，不重复加分。#329 与同日 Seed 原件同核只入一行；#643 不算 NCCL 发版。实际主证、反证和 Books 决定在[日报 §3–4](../../25/README.md#3-候选与判断)，仍需非作者 Evidence。原 8 项未重读。
- #643 官方 `v2.19.1-1` 的 [enqueue.cc](https://github.com/NVIDIA/nccl/blob/v2.19.1-1/src/enqueue.cc#L1034)和 [device/common.h](https://github.com/NVIDIA/nccl/blob/v2.19.1-1/src/device/common.h#L122)实取：grid 使用有效 plan channel 计数，active mask 匹配 block，旧版第三个 warp 另装 work。仅保这层已闭的说明差额；§IV 新增的 flush 等属特定传输条件，不引统一 QP 配置或顺序。所加 GPU 映射不是 v1 概述过的 proxy/逻辑 channel 本身。
- #329 已定位 Ch24 音频专题的条件等待实段及相邻，其现有读写和播放边界不重复，拟增首份确定译文与后续持续滞后的计量分责；#512 拟接在 Ch66 双盲试点之后，区别第一方私有扫描与外部重算获准聚合。两处[逐项独立 PRE](BOOKS_PRE_LATE_20261123.md)已按主会话指定边界通过并获窄授权；作者已实际写入，后续[独立实际 POST](INDEPENDENT_BOOKS_POST_LATE_20261123.md)两处均通过。
- #121 按 v1 §IV 与 §V-A/B 已点核的限定证据关闭。不同整套 baseline、离线与在线分母不能独立定位同一引擎内的 bucket 效应；必要的 no-bucket 反臂在所读对照中未给出，不进候选或 Books。
- #217 在主会话独立确认摘要与 Table 2 后，作为第 15 个家族收录。作者补读[固定 v1 §§3.1–3.2、4.1、4.4/Table 2、附录 C](https://arxiv.org/html/2507.17294v1#S3)。按移除规划触觉、移除控制触觉、双路保留，Cup 5/20、6/20、9/20；Wipe 5/20、5/20、12/20；Peel 6/20、4/20、7/20。同任务、动作与传感器配置下可以比这三臂，不证明效果相加、跨任务普遍、低延迟或安全。两条消费边界在 Ch26 已有角色划分，实机对照仅留日报。

## 机构来源收尾

- **已查的日频范围**：Anthropic 的 Research 两个实际夹档及具名 Alignment Science 原件，Qwen 的博客列表与具名 MT/Coder 同核，Seed 的官方论文和博客 API 实取夹窗，按上文分别完成。Google Research Blog 月页与同日旧核复核完成；Meta 工程、DeepSeek 官网/API、Moonshot Platform、Baidu Research 与 Xiaomi Papers 的具名切片已查，不替各自缺口。
- **OpenAI**：[Research 根入口的窗内早档](https://web.archive.org/web/20250723205548id_/https://openai.com/research/)实际 HTTP 200，07-24 04:55 BJT，回放是主题入口、有 Research Index 链接，不补窗尾；`/news/research/` 无同期可用快照。结合同期 Index 实档/CDX 与产品说明，窗尾保留，要求当窗尾段 Research 目录或具名当日技术报告原件。
- **Google / Meta**：[当前 DeepMind News](https://deepmind.google/blog/)与 FAIR 当前 Publications 可达，但不替近邻 Publications 回放的逐条日期。Google 只在具名论文/报告有当日官方发布证，或恢复带日的 Research/DeepMind Publications 条目时重开；Meta 只有带日的 FAIR 论文流或具名技术原件能补工程切片之外的缺口。
- **代码及其他研究子流**：[Kimi-K2 Releases 当前](https://github.com/MoonshotAI/Kimi-K2/releases)无 release，不能抵消当窗默认分支 API 403。DeepSeek R1/V3、K2、ERNIE、MiMo、MiniMax-M1 缺的仍是上文同一 UTC 窗口；只有正常查询恢复或具名的同窗 patch/release 才替代。Z.ai 当前 Blog 索引 404、英文 Research 无同期有效回放；[GLM-4.5 作者原帖](https://z.ai/blog/glm-4.5)为 07-28，不证明 07-24 零发布。MiniMax [当前 News 列表](https://www.minimax.io/news)实际可达，但 Agent Tech 迁移和 2026 邻近回放都不能恢复当窗。两家研究子流只以带窗内日期的历史目录或可确认当时公开的具名作者原件重开。
- **不可代签**：腾讯混元不访问任何渠道，不用搜索替代；条件仅为用户解除。#77 OpenReview 要原旧稿公开日期，#413 要 Scale 日期字段背后的实际公开正文或真实带时区回放；都不是用其他仓库或当前可访问性代签。不扩大旁日或持续轮询。

## 日级送审核对范围

- **公告与类别样本**：当期原档 2,245,883 字节与 SHA-256 已由主会话复取；相邻前档只作换档控制。416/55/268 为公告行数，104/9/74 是专业题名路由，不是排除数量。至少 29 条不重复原公告题摘进入实际判读（[首批记录的 28 条](CALIBRATION.md#原公告与分层)及 #329）；New 的专业覆盖示例 #48/#131/#217/#279/#317/#363/#392/#393，普通/设计反侧 #39/#121/#162；#193/#244/#325 由日级反馈定点重开；Cross 完整题摘样本仅 #421/#460；Replacement 为 #483/#512/#577/#643/#667/#675/#694。没读其余 53 条 Cross 的完整题摘，未逐版读 #483，也不签任何栏全量。
- **普通样本和定点重开**：#39 CausalStep 有顺序问答与人类对照，摘要未建立该分数只能由因果推理取得；#421 的线上多栈结果不做单组件归因。主会话指出 #193/#244/#325 的已见强信号不应留普通无结论；三项现已按[具名重开回执](REOPEN_193_244_325_20261123.md)读固定 v1、核日期和反侧并列入日报，不沿用原普通处置，也不扩大其它样本。
- **必核强信号**：#115 正式撤回；#77/#413 日期隔离；#121 缺同栈对照；#577 因中心结论风险隔离；#667 仅实现链接、#675 文字/元数据、#694 未见文本差额，均不当新论文或版本。具名机构排除用 Google 同日 Blog 与旧核、集团 Coder 转载、OpenAI 连接器及 MiniMax 窗外原件抽核，不能代替其未恢复的子流。

## 独立日级核验请求

请求非作者据[日报现稿](../../25/README.md)核本日。复用[准入和原档复取](INDEPENDENT_ENTRY_20261123.md)、#217 主会话定点准入、[首批两处 POST](INDEPENDENT_BOOKS_POST_20261123.md)及[后批两处实际 POST](INDEPENDENT_BOOKS_POST_LATE_20261123.md)，不重做已核部分。增量优先核 [#193/#244/#325](REOPEN_193_244_325_20261123.md)的精确 v1、#325 的窗前数据与同核边界，以及三个实际 Books 处置；合计 18 个家族，余下按原要求核未签证据、强信号、日期隔离、来源和 New/Cross/Replacement 分层样本。请记录实际数量与界限；若发现尚可执行的具体漏项，只重开受影响项。目前未签 DAY，不将受阻记为没有命中。
