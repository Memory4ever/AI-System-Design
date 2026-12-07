# Daily Research — 2024-07-21

**规范：** V3
**窗口：** 2024-07-20 ～ 2024-07-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T02:53:41+08:00

## 1. 结论

本窗定点补入 JumpReLU SAE：1 个候选家族、1 项深入审阅，关联 1 处已写入 Books 的整合。它让每个特征学习自己的激活阈值，直接惩罚非零项数；与 TopK 的逐 token 固定选择相比，活跃项数可随输入变化。作者在 Gemma 2 9B 上报告相同平均稀疏度下相近或更好的重构保真度，但不证明通用语义、因果干预或部署性能优势。

首公开证据来自 07-20 北京时间的作者帖子；同家族 arXiv 后发版本不另计。arXiv 当窗仍显示上一个公告批次；Falcon2 的 07-20 提交不是当日公开。百度 VectorDB 的计费和 SLA 确实在 07-20 生效，但不能作为索引机制、RAG 质量或实际可用性的新证据。

Athene-70B 的原作者技术说明已恢复，但不能确认首公开的北京时间。Z.ai、Seed、ERNIE 和 MiniMax 各有一处未恢复或未闭合的历史目录，均不算零命中。混元及不可分材料、指定 OpenReview 条目和 AI for Science 按用户范围暂停。本次只处理 Daily。

## 2. 来源覆盖

下表只覆盖约定主题。原文、查询及停止位置见[当日来源与筛选依据](../_sources/daily-20240721/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml)的模型、训练和系统条目，止于 07-18 GPT-4o mini 与 07-24 Rule-Based Rewards 之间；无窗内新条。 | 已检查 | 无 |
| SRC-ANTHROPIC | [07-21 Research 回放](https://web.archive.org/web/20240721121012/https://www.anthropic.com/research)的源内 `publishedOn` 可见研究条目至 06-28；对照 [News](https://www.anthropic.com/news) 07-17 投资新闻与 [07-31 Circuits Updates](https://www.anthropic.com/research/circuits-updates-july-2024)的技术边界，未见 07-20 模型、对齐、Agent 或系统新增。 | 已检查 | 无 |
| SRC-GOOGLE-AI | [DeepMind 论文第 4 页](https://deepmind.google/research/publications/page/4/)检查 07-16 至 07-21；[Google Research Publications](https://research.google/pubs/)年份入口以[博客 7 月归档](https://research.google/blog/2024/07/) 07-18 至 07-22 及当窗主题补检收口。ICML 帖是会议导航；定点补 [DeepMind 合著者的 JumpReLU 原帖](https://www.lesswrong.com/posts/wZqqQysfLrt2CFx4T/jumprelu-saes-early-access-to-gemma-2-saes)，收录 1 个家族，不扩扫社区站。 | 已检查 | 无 |
| SRC-META-AI | [Publications 第 14 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=14)查 07-17 至 07-23 的目标切片，核[历史 Research 策展](https://web.archive.org/web/20240720221749id_/https://ai.meta.com/research/)及 [Llama 3.1 发布](https://ai.meta.com/blog/meta-llama-3-1/)；未见窗内相关记录。目录与发布原件各保留自己的日期。 | 已检查 | 无 |
| SRC-QWEN | [Blog RSS](https://qwenlm.github.io/blog/index.xml)原始时区 `+0800`，相邻技术条为 06-07 Qwen2、08-08 Qwen2-Math，夹段无命中。 | 已检查 | 无 |
| SRC-DEEPSEEK | [官方变更](https://api-docs.deepseek.com/updates/#date-2024-07-24)查 06-28 V2 到 07-24 Coder-V2／07-25 API；定点补 [V2 作者仓](https://github.com/deepseek-ai/DeepSeek-V2) News 和 Releases，未见当窗机制。 | 已检查 | 无 |
| SRC-MOONSHOT | [Kimi changelog](https://platform.kimi.com/blog/posts/changelog)在 07-10 与 07-31 之间无条目；[官方仓库](https://github.com/MoonshotAI?tab=repositories)仅按长上下文、工具和 Agent 家族补原件。 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 按用户指示暂停该来源及不可分材料，未访问或替代重扫，不视为外部失败。 | 受阻 | 用户暂停；仅明确恢复后执行，不计作零命中。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)及[发布目录](https://docs.z.ai/release-notes/new-released)无法还原当年目录；用 [07-09 GLM-4 说明](https://www.zhipuai.cn/en/news/86)和[原仓 07-19～22 变更](https://github.com/zai-org/GLM-4/commits/main/?since=2024-07-19&until=2024-07-22)局部恢复；邻近训练脚本和流输出更新不在窗内。 | 受阻 | 已核原仓不能替代 Z.ai 的同期 Research 目录，见 §5。 |
| SRC-BYTEDANCE-SEED | [2024 论文目录 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)及技术博客 `count=20`，按 US/CN 翻到 `has_more=false`；论文 US 页 20 夹住 07-10 与 07-29，再核具名仓 [decoupleQ Releases](https://github.com/ByteDance-Seed/decoupleQ/releases)。 | 受阻 | US 论文实际返回 47、声明 52；CN 论文空壳，US/CN 技术博客没有可核的 7 月记录，见 §5。 |
| SRC-BAIDU-ERNIE | [ERNIE 博客](https://ernie.baidu.com/blog/zh/)及仓库以[千帆 July 变更](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024%E5%B9%B47%E6%9C%88)补 07-18 至 07-23。原证 [VectorDB 生效公告](https://cloud.baidu.com/doc/VDB/s/ulycx17r4)和 [SLA](https://cloud.baidu.com/doc/VDB/s/ylxbg24yq)只支持运营与承诺事实。 | 受阻 | 平台记录不替代 2024 年 ERNIE 技术博客，见 §5。 |
| SRC-XIAOMI-MIMO | [MiMo 专题](https://mimo.xiaomi.com/)的首个[官方模型仓](https://github.com/XiaomiMiMo/MiMo)创建于 2025-04-26，首代发布系列为 2025 年；2024 年当窗 MiMo 来源尚不适用。 | 不适用 | 无 |
| SRC-MINIMAX | 中英文 Blog、Agent Tech Blog 和官方仓的现行技术材料查到 [MiniMax-01（2025-01-15）](https://www.minimax.io/news/minimax-01-series-2)；另查[公司旧模型里程碑](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=246)，但 2024 年当窗没有可审核的历史研发目录。 | 受阻 | 缺带有日期的 2024-07-20 技术目录/稿件，见 §5。 |
| SRC-ARXIV | [窗内 `cs/new` 原榜回放](https://web.archive.org/web/20240719161521id_/https://arxiv.org/list/cs/new)与 CDX、官方排程、当窗 DataCite 互证。12 个约定分类无新的常规批次，不重扫 07-19 旧榜。[JumpReLU arXiv v1](https://arxiv.org/html/2407.14435v1)在 [07-22 原榜](https://web.archive.org/web/20240722013504id_/https://arxiv.org/list/cs/new)首列，仅用作同家族的后续精确证据。 | 已检查 | 无 |
| SRC-OPENREVIEW | 定点核 [ICML 2024](https://icml.cc/Conferences/2024/Dates)与 [PMLR 235 卷](https://proceedings.mlr.press/v235/)：会议 07-21 起，PMLR 批次公开标为 07-08。没有已确认当窗批次需要展开；指定条目按授权不处理。 | 未触发 | 无 |
| 表外：[DataComp-LM](https://www.datacomp.ai/dclm/) | 核 6 月论文、[07-18 作者发布](https://x.com/Vaishaal/status/1813956553042711006)的[官方嵌入](https://publish.twitter.com/oembed?url=https%3A%2F%2Ftwitter.com%2FVaishaal%2Fstatus%2F1813956553042711006&omit_script=true)及有窗内活动的两项卡片差异；不把报道日或比较表增补当新贡献。 | 已检查 | 无 |
| 表外：[Nexusflow / Athene-70B](https://huggingface.co/Nexusflow/Athene-70B-Preview) | 原作者技术博客回放、初版及当前仓历史、具名发布帖与第三方制品时间。博客有实质内容，但作者日期字段与可核公开使用不能固定首公开北京日。 | 受阻 | 精确公开日的原始证据缺失，见 §5。 |
| 表外：[Vienna Alignment Workshop](https://www.far.ai/events/vienna-aw-24) | 只检查三条具名录制线索与主办方原视频；会期与会后卡片日期分开，不用未来论文倒投本窗。 | 已检查 | 无 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [JumpReLU SAEs + Early Access to Gemma 2 SAEs](https://www.lesswrong.com/posts/wZqqQysfLrt2CFx4T/jumprelu-saes-early-access-to-gemma-2-saes) | 2024-07-20 | 用逐特征阈值、直接 `L0` 和 STE 将特征选择与活跃幅值分开，给固定 TopK 预算提供可变活跃数的替代；2 + 2 + 3 = 7 | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION`，[Ch5：从重构字典到读写接口](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从重构字典到读写接口) |

## 4. 证据与知识整合

### [JumpReLU SAEs + Early Access to Gemma 2 SAEs](https://www.lesswrong.com/posts/wZqqQysfLrt2CFx4T/jumprelu-saes-early-access-to-gemma-2-saes)

**首公开与版本。** 合著者原帖的 `postedAt` 和页面 `dateTime` 都是 `2024-07-19T16:10:54.664Z`，对应北京 07-20 `00:10:54.664`。帖中已公开不连续激活、直接 `L0`、STE 及 Gemma 2 9B 比较主张，有全文链接和同期读者参照 §4 的讨论，不是仅预告开放权重。现时链接的 PDF 对象是较晚快照，不能当作 7 月首发副本；[后续 arXiv 精确 v1](https://arxiv.org/html/2407.14435v1)仅用于核对同家族的技术细节，不据之倒填日期或纳入后续修订。

**机制。** [v1 §3–4](https://arxiv.org/html/2407.14435v1#S3)：每个特征学习独立正阈值，预激活越过阈值保留原幅值，否则归零；训练目标是平方重构误差加 `L0` 非零项惩罚。调阈值时，样本损失在区间内不变，但跨阈值样本的比例随阈值变化，故期望损失梯度可非零。反向用核密度估计（KDE）形式的 STE 从阈值附近样本估计梯度；带宽过窄易噪、过宽易偏。共享权重的 Gated SAE 已有等价的前向门控，新增的是这套阈值训练和直接 `L0` 路径，不是第一次提出门控。TopK 固定每 token 的选择数，仍适合需要这一约束的场合。

**对照和限制。** [v1 §5.1 / Fig. 2](https://arxiv.org/html/2407.14435v1#S5.SS1)以同一 Gemma 2 9B Base 的第 9/20/31 层和 131K 字典宽度进行对照；作者为各 SAE 训练 80 亿 token，按平均非零数比较 JumpReLU、Gated、TopK，使用重构替换原激活后的交叉熵增量和 FVU。图 2 及补充测点支持该实验条件下相近或更好的重构保真度，不隔离激活形状、目标或其他训练选择各自的收益。[v1 §5.2–5.3、§7](https://arxiv.org/html/2407.14435v1#S5.SS2)还显示与 Gated 相比更常出现极高频特征；人工评分和 Gemini Flash 激活预测是解释性代理，不能证明行为控制或因果可靠性。平均 `L0` 不是逐 token 算量上限，论文未用本项对比建立端到端吞吐结论。

**Books。** `WORLDVIEW-REPRESENTATION` 的 [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从重构字典到读写接口)此前区分了稀疏、重构和真实概念。这次已补上逐特征阈值、`L0` 与 TopK 的设计分支，在同段保留测试范围、固定预算和因果限制；书稿由原负责方写入并已独立写后复核，本次只绑定到实际段落。

其他处置沿用原验收：DCLM 的 [数据卡 diff](https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0/discussions/10/files)补两条外部模型成绩，但训练数据与预算没有受控，不改变原研究对数据筛选的判断；[模型卡 diff](https://huggingface.co/apple/DCLM-7B/discussions/1/files)改的是文档代码围栏。VectorDB SLA 是服务承诺，不等于实测可用性或检索质量。

## 5. 缺口与下一步

- **终态保留项：Athene-70B 首版公开日。** [作者 Blog 原文回放](https://web.archive.org/web/20240809120610/https://nexusflow.ai/blogs/athene)提出按行为评测筛选偏好数据并做针对性 RLHF，但只写 `Jul 19, 2024`，无可复核时区。[作者仓历史](https://huggingface.co/api/models/Nexusflow/Athene-70B/commits/main)早期提交在上一北京日；[原发布帖](https://x.com/NexusflowX/status/1814333956646715567)现不可取，原 ID 及同期引用不足以证明博客或权重从何时起可用；[第三方 GGUF 制作者的同期记录](https://huggingface.co/Nexusflow/Athene-70B/discussions/1)证明 07-20 北京日已可用，不能排除更早公开。不用于正面证据、Books 或无遗漏断言。定点重开条件：取得带时区/同日界限的发布原件，或能证实初版公开可访问日期并绑定确切权重或博客正文的原始快照。
- **终态保留项：Z.ai 历史 Research 目录。** [当前 Research](https://www.zhipuai.cn/zh/research)未恢复本窗档案；具名的 GLM-4 仓变更不能代替其他当期作者技术稿。不用于正面证据、Books 或无遗漏断言。定点重开条件：取得覆盖该北京日的官方历史 Research 快照，或能核实该日为首公开的确切 GLM 研究原稿。
- **终态保留项：Seed 目录可见性。** [2024 论文和博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)实际返回与声明数不一致，两个语言博客均没有本窗附近的可核记录；不能推出差额条目日期，也不把差额变成逐项待办。不用于正面证据、Books 或无遗漏断言。定点重开条件：取得覆盖本窗的原站论文/博客目录快照、可复现的同日期范围查询，或带有效首公开日期的 Seed 原作者稿。
- **终态保留项：ERNIE 技术博客覆盖。** [现行文心博客](https://ernie.baidu.com/blog/zh/)没有恢复本窗历史目录；千帆变更与 VectorDB 公告不能证明文心研究切片完整。不用于正面证据、Books 或无遗漏断言。定点重开条件：取得当日的 ERNIE 技术博客目录快照或可验证日期的确切作者稿，限预训练、架构、后训练及训练推理工程。
- **终态保留项：MiniMax 历史来源覆盖。** 现行博客最早可见技术发布为 2025-01-15，上市文件的里程碑不是逐日研发档案。缺 2024-07-20 的作者技术目录或相应稿件，不用于正面证据、Books 或无遗漏断言。定点重开条件：取得能覆盖该北京日的旧技术目录或带有效日期的相关作者稿，届时只处理已知缺口。
- **按授权暂停：** 腾讯混元及不可分材料、指定 OpenReview 条目及 AI for Science 不在本次可执行范围。该边界不用于无遗漏断言；只在用户明确恢复后重开暂停部分。

窗外去重线索（不阻塞本窗）：[Falcon2-11B v1](https://arxiv.org/abs/2407.14885v1)在 07-20 提交，[arXiv DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2407.14885)与 [07-23 官方榜回放](https://web.archive.org/web/20240723034057id_/https://arxiv.org/list/cs/new)均指向北京 07-23，归 07-24 Daily 独立处理。

## 6. 复核

复核者：Codex 主代理（非本日报作者）

结论：通过

**原流程结论：** 通过。首批准入与终稿独立复核共核 arXiv 旧批及 Falcon2 日期、VectorDB 的 SLA 边界、DCLM 作者发布与两项卡片差异、Athene 日期保留和原批次 Books 无写入。复核要求把 Z.ai、Seed、ERNIE 的已查切片与未恢复目录分开，已在 §2 和 §5 更正；核明 Athene 两仓引用的历史边界。未把具名样本扩称对全站、旧 arXiv 宽榜或暂停部分的全量验收。

**JumpReLU 定点重开：** 独立首批准入、Ch5 写后复核与本日报定点终稿复核均通过。复核确认作者原帖时间落入本窗、07-22 arXiv 批次是同家族后发、当前 GCS 对象不能替代首发逐字稿、7 分的技术增量及 Ch5 唯一整合位置；重构结论按复核意见限为“相近或更好的重构保真度”。原五项外部保留不变，不重跑原验收切片。V3 结构校验、42 项日期窗口回归、`git diff --check` 与两份文件空白检查通过。
