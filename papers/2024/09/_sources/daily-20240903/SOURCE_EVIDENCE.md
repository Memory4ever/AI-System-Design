# 2024-09-03 Daily 原始筛选记录

窗口为北京时间 2024-09-02。报告证据与采用判断见 [Daily 正本](../../03/README.md)。

## 公告日与筛选范围

- [arXiv 本期原榜](https://web.archive.org/web/20240902072750id_/https://arxiv.org/list/cs/new)，原 HTML 1,555,556 bytes，SHA-256 `7d519791b1db1de0e9ea72fa400a4821bc5a231a1c424d44734e9a0fb152a0f5`。[第二次同期回放](https://web.archive.org/web/20240902074817id_/https://arxiv.org/list/cs/new)同一原始内容。内页新稿 288、跨投 40、替换 205。编号贯穿三段，从 New #1 到 Replacement #533。这是公告事件数，不是候选数。星期日 20:00 EDT 为 09-02 08:00 北京时间；[当时的 arXiv 官方规则](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)配合[当年劳动节公告](https://blog.arxiv.org/2024/08/29/attention-authors-temporary-changes-to-announcement-schedule-due-to-labor-day-holiday/)确认周一 EDT 停轮影响北京时间 09-03。榜内日为 Monday, 2 September 2024。
- [DataCite UTC 日期切片](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-09-01T16%3A00%3A00Z%20TO%202024-09-02T16%3A00%3A00Z%7D&page%5Bsize%5D=5)仅作正控，按 `arxiv.content` 和 `registered`，原查询报告 681 条所有大类结果，只读第一页五条。它不能替代原榜、论文当日公告或跨投去重。
- 按报告合同限定的语言/多模态模型、训练与并行、推理数值和缓存、具身策略、评估及 Agent 主题查原榜。标题检索产生 122 条可能相关线索，另外定点检索语义不直接匹配的检索示范、迁移 Scaling、长上下文、视觉序列、二阶稀疏和软目标监督。用原题摘、版本报告和正文解决近选项及跨投。本日未把 533 个宽榜事件作为全文队列，保留表下的分层排除和逐稿关键命中。New/Cross 统一 arXiv ID，修订独立比较原稿。
- 下表章节正文所用下载均为精确原稿。原榜位置是该次事件，不把原 `Submitted` 改成 `Published`。一项 Cross 的 v1 星期五提交，其最早可能公告为北京时间 09-02，本期原榜又证明当日已公开；其余入选 New 同原榜。正式出版、回放、机构月级时间不取代实际公开证据。

## 原榜候选与精确版本

| 原榜位置 | 精确稿 | 证据处置 |
| --- | --- | --- |
| New #40 | [Multimodal VAE with Diffusion Decoders](https://arxiv.org/html/2408.16883v1) | 标准审阅，已有覆盖。 |
| New #65 | [FlowRetrieval](https://arxiv.org/html/2408.16944v1) | 标准审阅，已有覆盖。 |
| New #68 | [An Empirical Study of Scaling Laws for Transfer](https://arxiv.org/html/2408.16947v1) | 深入审阅，已有覆盖。 |
| New #79 | [MemLong](https://arxiv.org/html/2408.16967v1) | 深入审阅，已有覆盖。 |
| New #82 | [Fully Pipelined Distributed Transformer](https://arxiv.org/html/2408.16978v1) | 深入审阅，整合。 |
| New #104 | [Reasoning-Aware Self-Consistency](https://arxiv.org/html/2408.17017v1) | 深入审阅，已有覆盖。 |
| New #130 | [Vote&Mix](https://arxiv.org/html/2408.17062v1) | 标准审阅，已有覆盖。 |
| New #136 | [MaFeRw](https://arxiv.org/html/2408.17072v1) | 标准审阅，已有覆盖。 |
| New #139 | [ShuffleMamba](https://arxiv.org/html/2408.17081v1) | 标准审阅，已有覆盖。 |
| New #143 | [RISSOLE](https://arxiv.org/html/2408.17095v1) | 标准审阅，已有覆盖。 |
| New #160 | [VQ4DiT](https://arxiv.org/html/2408.17131v1) | 深入审阅，已有覆盖。 |
| New #171 | [Multi-View Multi-Path Reasoning](https://arxiv.org/html/2408.17150v1) | 标准审阅，已有覆盖。 |
| New #177 | [Iterative Optimal Brain Surgeon](https://arxiv.org/html/2408.17163v1) | 深入审阅，已有覆盖。 |
| New #199 | [Geometry of Lightning Self-Attention](https://arxiv.org/html/2408.17221v1) | 深入审阅，已有覆盖。 |
| New #220 | [Mixing Language Models into Domain Experts](https://arxiv.org/html/2408.17280v1) | 深入审阅，已有覆盖。 |
| New #253 | [Bidirectional Decoding for Action Chunking](https://arxiv.org/html/2408.17355v1) | 深入审阅，已有覆盖。 |
| New #264 | [Next Distribution Prediction](https://arxiv.org/html/2408.17377v1) | 深入审阅，已有覆盖。 |
| Cross #309 | [X-Codec](https://arxiv.org/html/2408.17175v1) | 深入审阅，已有覆盖。 |
| Replacement #401 | [CFMM v3](https://arxiv.org/html/2404.12966v3) | 深入审阅，已有覆盖。 |
| Replacement #418 | [Atomic Question Retrieval v2](https://arxiv.org/html/2405.12363v2) | 深入审阅，已有覆盖。 |
| Replacement #449 | [ConCodeEval v2](https://arxiv.org/html/2407.03387v2) | 深入审阅，已有覆盖。 |
| Replacement #465 | [TaSL v2](https://arxiv.org/html/2408.05200v2) | 深入审阅，已有覆盖。 |

FPDT 的[作者机构页](https://www.microsoft.com/en-us/research/publication/fully-pipelined-distributed-transformer-training-with-1-million-sequence-length/)仅给 2024 年 8 月，且没有可用的具日更早正文事件。该迹象与同期 arXiv 榜证分开，不能单凭摘要页月份移动归属。RISSOLE 的 [BMVC 2024 原件](https://bmvc2024.org/proceedings/218/)在 11 月；VQ4DiT 的早于 09-02 的个别聚合页显示提交日期，无具名早同核公开。X-Codec 为 Cross #309，仅采纳语音 token 的表示与正常识别评价。

## 具名替换与更早同家族

以下逐项比对版本正文和当前元数据。作者署名、版本标签或页面改写本身不构成新机制。

| 家族 | 对照原件 | 处置理由 |
| --- | --- | --- |
| TDPO | [v4](https://arxiv.org/html/2404.11999v4)、[v5](https://arxiv.org/html/2404.11999v5) | token 级策略偏好目标与主要推导旧稿已有，编辑和文献差分不改变采用范围。 |
| CFMM | [v2](https://arxiv.org/html/2404.12966v2)、[v3](https://arxiv.org/html/2404.12966v3) | 保留同 1,200 图像上的每图题数和题型变化，影响旧口径。 |
| Atomic Question Retrieval | [v1](https://arxiv.org/html/2405.12363v1)、[v2](https://arxiv.org/html/2405.12363v2) | 新分布、embedding 对照与替换强基线；采用本窗差额。 |
| Expert-Token / LocMoE | [v1](https://arxiv.org/html/2406.00023v1)、[v2](https://arxiv.org/html/2406.00023v2) | v2 改写路由说明及系统背景，已有 token/expert 选择和负载布局与特定吞吐比较。分开检查解释变化和跨配置结果，未采用新基线来无条件修正一般工作负载。 |
| 2406.10034 | [v2](https://arxiv.org/html/2406.10034v2)、[v3](https://arxiv.org/html/2406.10034v3) | 同一评估规模、结果和基本模型；现版的小改未增加可独立采用的设计证据。 |
| ConCodeEval | [v1](https://arxiv.org/html/2407.03387v1)、[v2](https://arxiv.org/html/2407.03387v2) | 两版已有 602 案例和两个评估方向；本窗增加精确 70B 证据，已入正本。 |
| Etalon | [v1](https://arxiv.org/html/2407.07000v1)、[v2](https://arxiv.org/html/2407.07000v2) | 两稿已有 token 流动性和 deadline 指标、同类负载图，措辞重排不把旧实验重新算入本窗。 |
| C3 | [v1](https://arxiv.org/html/2407.14058v1)、[v2](https://arxiv.org/html/2407.14058v2) | 条件和限制重排，保留原选择压力和已有的比较，当前没有独立可采用的新系统阈值。 |
| TaSL | [v1](https://arxiv.org/html/2408.05200v1)、[v2](https://arxiv.org/html/2408.05200v2) | 已有 2% replay 与技能定位，采用 v2 新增 replay memory-size 对照。 |
| APO | [v2](https://arxiv.org/html/2408.06266v2)、[v3](https://arxiv.org/html/2408.06266v3) | 扩写比较方法和评阅措辞，较早正文已含 length-controlled AlpacaEval 和 MixEval、controlled 既有选择，未发现改变偏好优化条件的本窗差额。 |
| GeoMeter | [v2](https://arxiv.org/html/2408.11748v2)、[v3](https://arxiv.org/html/2408.11748v3) | 几何评测设计和主要结果相同，附加代码/文档表述未提供新资格。 |
| LLaVA-SG | [v1](https://arxiv.org/html/2408.16224v1)、[v2](https://arxiv.org/html/2408.16224v2) | 既有场景图结构与原对照，措辞更新不重新计分。 |
| Mini-Omni | [v1](https://arxiv.org/html/2408.16725v1)、[v2](https://arxiv.org/html/2408.16725v2) | 新版的感谢与相关论述不替代较早的 v1 语音生成机制和试验。 |
| MoRe | [当日 arXiv](https://arxiv.org/abs/2408.17383v1)、[会议原稿](https://openreview.net/pdf?id=ua9ndTCxme#page=1)、[作者同题代码](https://github.com/SprocketLab/sparse_matrix_fine_tuning)、[ICML workshop 日程](https://fm-wild-community.github.io/index_2024.html) | New #269。ICML workshop 先于本窗，作者和公开的早稿同题、同 Monarch 矩形矩阵适配器及参数效率主张。这次 arXiv 独立成稿没有足以作为本窗新机制的证据。 |
| CogVideoX #224 | [官方主干合并](https://github.com/zai-org/CogVideo/pull/224#event-14096655544)、[补丁](https://github.com/zai-org/CogVideo/pull/224.patch) | GitHub 时间线给 2024-09-02T02:21:17Z、主干 SHA `dcb82ae30b454ab898aeced0633172d75dbd55b8`。原 PR HTML 239,789 bytes，SHA-256 `505f13dc3dca0a37c250873639adb3374d725d2a39fdb4116af2dc348c887f53`；补丁 5,942 bytes，SHA-256 `801dd1cce14af29adfb857b47dde71b62f27f01ada83b10f400b3b43ac35eab1`。实际涉及示例、文档和量化演示卸载；公共 `CogVideoX_dev` push 2024-09-01T10:29:01Z 具名包含同一 24ea 子提交，对应北京时间 09-01，见 [09-02 日报](../../02/README.md)。作者时间独立于该公开推送。主干合并保留为后到工件角色，无另行采用的差分，不计候选。 |

## 代表性排除

这些是定点关闭及近期安全或负面信号记录，不能由此断言原宽榜没有其他项目。题摘或单一结果不足以支持长期采用时，停在所列范围。

| 原榜定位 | 理由 |
| --- | --- |
| New #23 [Diffusion Local Editing](https://arxiv.org/abs/2408.16845v1) | 正文在受控编辑示例构造局部方向。分块雅可比在相同模型上的相对收益不足以建立准确性或编辑与生成一般论点，未发现能独立改变现有表示及可控性判断的对照。 |
| New #57 VLM-KD | 主指标为具体长尾视觉分类；迁移到现主线的独立蒸馏代价/边界未证。只限其基准任务。 |
| New #62 [Multi-Task and Replay Theory](https://arxiv.org/abs/2408.16939v1) | 受限线性任务设定有曲率/保留推导，但当前未用独立模型控制验证对现有 Continual/PEFT 所需的外推假设，不记为一般可适配性。 |
| New #75 The Future of Open Human Feedback、#86 Beyond Preferences | 项目治理与立场本身不新增可复查的标注/学习或系统验证结果。 |
| New #87 AdaptVision | 对相机和图像分别做动态尺寸输入的受测指标，未将高/低尺寸预算、底座和训练规模分离到能修正当前视觉 token 约束的程度。 |
| New #90 Tool-Assisted Agent on SQL | 局部说明执行通过与查询语义不同。用工具复检是原有路线，观测限专用案例，不能从结果代证合规验证或真实权限边界。 |
| New #108 ConDense | 2D/3D 密集预训练和多视图几何投影有任务增量；监督组合依赖受控多视图数据和台架，未见跨主线表示选择的独立对照。 |
| New #135 Novel-WD | 合成前缀任务和新知识可访问性受数据构造限定，不能由个别正确回答推出长期权重吸收。 |
| New #181 SafeTail | 通用边缘服务按负载冗余副本，不含生成服务的 prefill、decode 或 KV 状态可比性。 |
| New #214 UrBench | 特定场景和视角评测能用于自身的数据选择，额外卷入城市图像分布，未建立一般视觉推理架构切换条件。 |
| New #238 Modularity in Transformers | 结果只支持原模型和任务的分组相关性；初始化重叠不单独识别通用功能模块或真实因果机理，不采用更宽负面结论。 |
| New #247 rerankers | 封装已有排序器入口，未改变排序证据、输入预算或召回契约。 |
| New #287 SYNTHEVAL | 合成案例与人审组合，未让评估代表性、任务准确性与被测系统机制建立独立控制。 |
| New #288 Bridging Episodes and Semantics | 受测长视频问答把事件和语言表示合用，仅能判断给定抽样、提问和模型的结果；无稳定时序记忆预算/独立策略差额可采用。 |
| 安全限定身份 | `2408.16807`、`2408.16913`、`2408.16958`、`2408.17003`、`2408.17151`、`2408.17356`、`2310.15991`、`2408.04295`。这些线索可能涉及可复制的攻击、漏洞或绕过。只留身份与公开题摘边界；未取得可独立安全采用的防护/可靠性结果，不处理其攻击细节。 |
| Replacement #477 `2408.10571` | 官方原榜备注实验不足。现有撤回信号只作排除，不打开或采用操作内容。 |
| 生物/医疗与范围外 | `2408.16924`、`2408.16975`、`2408.17384`、`2408.17433` 等按范围排除，保持暂缓方向和生物安全停点，不进入实验或协议。 |
| 中文机构重复/用途示例 | [Kimi Unreal](https://platform.kimi.com/blog/posts/enpower-your-own-ai-agent-inside-unreal5-with-kimi)沿已有 C++ chat 调用实现 NPC 对话；[MiniMax 旧场的 09-02 recap](https://www.minimax.cn/news/minimax%E5%A4%A7%E6%A8%A1%E5%9E%8B%E6%AF%8F%E6%97%A5%E4%B8%8E%E4%B8%96%E7%95%8C%E7%9A%8430%E4%BA%BF%E6%AC%A1%E4%BA%A4%E4%BA%92-3)仅范围叙述；原千帆获奖是 08-31，均不计新机制。 |

## 机构目录限制和定点复查

- 对 Seed 用官网 UI 同接口 [2024 论文列表](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)，依 UI 请求头 `x-tt-locale: US` 查页标 0 / 20 / 40，共 47 个实际条目，响应称 52。07-29 ByteCheckpoint、09-03 的范围外条目与 09-13 Seed-Music 提供定点界。相同筛选的 [2024 机构博客](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true) CN/US 只返回 10-11、12-12，后页空。保留目标窗口目录不可验证的缺项，不说全量清空。
- 针对 Google 用 [2024 官方结果集](https://research.google/pubs/?category=2024)和 DeepMind 的相邻页交叉，年度结果集 730 条 49 页；采用原目录显示主题和已定位条目，无可靠日级翻页顺序或全量日期。Meta 历史原件只返回机构精选，旧完整论文目录错误。不得用现代默认网页短列表覆盖历史范围。
- DeepSeek 与 GLM 的补充 GitHub 历史代码查询当次 403 限流，不属站外服务的授权例外。对已经取得的具名官方原发布、PR 和补丁按真实边界关闭。
- MiniMax 双语新闻第 9 页后第 10 页为空，现行站点的历史挂件和旧 API 文档回放只见应用壳。中文回顾的同一主题在不同索引存在迁移日期，保留文章正文 09-02 作为回顾日期，不推成 API 工件历史。对 [当前 Video API 原页](https://www.minimax.io/news/video-generation-api)需同期或可验签的发行物方能重开。
