# Daily Research — 2024-12-08

**规范：** V3
**窗口：** 2024-12-07 ～ 2024-12-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T21:24:36+08:00

## 1. 结论

本窗入选并标准审阅 1 个家族：OpenAI 扩大 Reinforcement Fine-Tuning（RFT）研究计划，把能按参考答案评分的任务带进托管后训练。变化在于谁负责训练、谁定义正确，而不在于谁发明了新的 RL 算法。本次只记录 alpha 的输入和准入边界，不改 Books。

Meta 同日发布 Llama 3.3 70B Instruct。原版模型卡有同系模型的有限比较，不能据此还原后训练配方，或用 70B 全面替代 405B。arXiv 当窗无常规公告批次；机构来源的可恢复范围和外部保留项分别见 §2、§5。[当日原始发现记录](../_sources/daily-20241208/DISCOVERY.md)

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)与 [RSS](https://openai.com/news/rss.xml)跨窗停在 12-05 o1/Pro 到 12-09 Sora；另查 [Day 2 官方节目](https://openai.com/12-days/?day=2)、[原直播](https://www.youtube.com/watch?v=fMJMhBFa_Gc)和[同期申请页回放](https://web.archive.org/web/20241208003554id_/https://openai.com/form/rft-research-program/)，归并为 1 个 RFT alpha 扩围事件。 | 已检查 | 当前申请页已下线；以同期回放、原直播日期和官方节目互证，不以现行 API 文档回填 alpha。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[12-04 前档](https://web.archive.org/web/20241204032124id_/https://www.anthropic.com/news)、[12-11 后档](https://web.archive.org/web/20241211071359id_/https://www.anthropic.com/news)，均未见晚于 12-03 19:40Z Trainium2/蒸馏的窗内相关公告；[re:Invent 排期](https://www.anthropic.com/events/aws-reinvent-2024)不当新稿。 | 已检查 | 只约束可恢复的模型、Agent、可靠性与系统发布切片。 |
| SRC-GOOGLE-AI | [DeepMind 12-08 回放](https://web.archive.org/web/20241208065043id_/https://deepmind.google/discover/blog/)最晚研究条目停在 12-05 NeurIPS 预告；[Google Research 2024 年档第 1 页](https://research.google/blog/2024/?page=1)跨过 12-09→12-06→12-04。补查投机解码回顾、Gemini 年度回顾与 DeepMind 的 Levin Tree Search 题摘。 | 已检查 | 两篇 12-06 回顾保持原站刊日；均可按贡献关闭，无需推定北京时间。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[12-06 博客回放](https://web.archive.org/web/20241206075715id_/https://ai.meta.com/blog/)、[官方检索第 11 页](https://ai.meta.com/global_search/?page=11)跨 12-12→11-20；以[发布 PR](https://github.com/meta-llama/llama-models/pull/236)、[首版模型卡](https://github.com/meta-llama/llama-models/blob/c908f5b7bd2c2fbdd89a48f6bc252efd4ebc293f/models/llama3_3/MODEL_CARD.md)和 [Meta 原发文](https://x.com/Ahmad_Al_Dahle/status/1865071436630778109)确认 Llama 3.3 70B 发布。 | 已检查 | 版本事实保留；不把厂商比较升级为新机制或实测推理结论。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml)近窗边界为 11-28 QwQ Preview→12-25 QVQ，原时区 +0800；未见窗内相关项。 | 已检查 | 无。 |
| SRC-DEEPSEEK | [官方主页](https://www.deepseek.com/)、[11-20 R1-Lite](https://api-docs.deepseek.com/news/news1120/)→[12-10 V2.5-1210](https://api-docs.deepseek.com/news/news1210/)的 API 公告相邻导航与[项目入口](https://github.com/deepseek-ai)；未见本窗相关版本。 | 已检查 | 仅限已检官方发布和研究主题切片。 |
| SRC-MOONSHOT | [Kimi 平台日志](https://platform.kimi.com/blog/posts/changelog)近窗条目为 12-02→2025-01-13；[MoonshotAI](https://github.com/MoonshotAI)组织建仓用 12-06～08 日期切片，未见窗内技术事件。 | 已检查 | 建仓查询不代表迁移项目、历史 tag 或全部发行史。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源与不可分材料，未检查入口、原件或镜像。 | 受阻 | 仅用户明确恢复后定点重开。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)首查，补查[技术公告](https://www.zhipuai.cn/en/news?tab=2)、[发布说明](https://docs.z.ai/release-notes/new-released)、[组织](https://github.com/zai-org)日期查询与可得回放。 | 受阻 | 当日研究旧目录未回放；没有能替代它的同期首发索引，不能计零。 |
| SRC-BYTEDANCE-SEED | [英文论文目录 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)第一批窗边界 12-07 16:00Z→12-02 16:00Z；博客类型 2 查偏移 0/20 至 `has_more=false`，未见本窗相关条目。 | 已检查 | 只约束该目录的日期切片，不将条目挂载日当论文首公开。 |
| SRC-BAIDU-ERNIE | [文心技术博客](https://ernie.baidu.com/blog/zh/)、[ERNIE 项目](https://github.com/PaddlePaddle/ERNIE)及[千帆技术日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)；后者的 **2024 年 12 月**段从 12-09 直接到 12-05，未见 12-07。 | 已检查 | 同页其他年份的 12 月 7 日不是本窗；当前开源仓为后来版本。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)与[小米 2025 上半年报告](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)：品牌首个开放推理模型发布在 2025 年 4 月。 | 不适用 | 不将 2024 年其他小米研究当成 MiMo 入口。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent Tech](https://agent.minimax.io/docs/techblog)、[官方组织](https://github.com/MiniMax-AI)及回放，补以 [Video-01 原刊](https://www.minimax.io/news/video-01)核实名字与旧日期。 | 受阻 | 未恢复能夹住当窗的历史研究列表；已知旧发布和当代博客不能证明零命中。 |
| SRC-ARXIV | [近同期公告日程原件](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)与 [Dec 6](https://web.archive.org/web/20241206030640id_/https://arxiv.org/list/cs/new)、[Dec 9](https://web.archive.org/web/20241209025530id_/https://arxiv.org/list/cs/new)相邻公告页：北京时间周六无常规公告批次，不把提交时间当公告。 | 已检查 | 不把邻榜、未公开提交或论文作者站发布计入本窗 arXiv 公告。 |

本窗未见约定的按需来源产生需要打开的新会议批次、协议或重要实现事件。NeurIPS 导览不等于本窗公开会议批次；模型卡与发布 PR 的定点证据已归在各自官方发布，不重扫每周来源或恢复暂停的 OpenReview 指定项。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [OpenAI's Reinforcement Fine-Tuning Research Program](https://web.archive.org/web/20241208003554id_/https://openai.com/form/rft-research-program/) | 2024-12-07 | 原有托管微调可从示范输出学习；研究计划增加一条以参考答案给任务输出评分、由平台执行后训练的路径，选型的前置条件从「能否收集示范」扩展到「任务结果能否可靠判分」；2 + 2 + 1 = 5 | 标准完成 | 仅报告：新增为具名 alpha 服务边界，不是新奖励或优化机制 |

## 4. 证据与知识整合

### [OpenAI's Reinforcement Fine-Tuning Research Program](https://web.archive.org/web/20241208003554id_/https://openai.com/form/rft-research-program/)

**版本与归属。** Day 2 [直播原页](https://www.youtube.com/watch?v=fMJMhBFa_Gc)显示直播于 2024-12-06 17:50:16Z 开始，[原节目通知](https://community.openai.com/t/day-2-of-shipmas-announcements-for-developers-today/1045343)给正式节目排期 18:00Z；两字段均在北京时间 12-07。[官方节目汇总](https://openai.com/12-days/?day=2)、[正式录播](https://www.youtube.com/watch?v=yCIYS9fx56U)和同期申请页是同一扩围，不拆成多项。申请页的刊日字段为当地 12-06，12-08 00:35:54Z 是存档抓取而非发布时刻。

**实际变化。** 申请页 “What is Reinforcement Fine-Tuning?” 说明以有限数量的高质量任务及参考答案对模型自己的响应评分；“Who should apply?” 明示结果需要可判定，且专家应大体同意何为正确；“What does the program entail?” 只给获准组织有限席位的 API alpha，用于在自有任务测试并反馈。愿意共享数据是申请优先条件，不写作所有试用者必交数据。与 2024 年已有的[托管示范微调](https://openai.com/index/gpt-4o-fine-tuning/)相比，演示输出供策略模仿和参考答案供训练打分是两种监督接口，不能只看输入文件都有答案。这里的工程取舍是平台承担模型训练，任务方仍要定义并验证评分标准；它不等于训练期评分器可以兼任独立上线验收。

**不能推出什么。** 申请原件不提供可比的训练算力、评分器实现与费用合同、评分误差、独立留出实验或优化器实现（Not Disclosed，不能补成 PPO/GRPO）。可以把它作为对“哪些任务适合试用这类服务”的证据，不能把参考答案可靠等同于正确的推理过程，也不能把少量样本、通用提效或后续 API 可用性当成本窗结果。[2025 年 5 月的支持记录](https://developers.openai.com/api/docs/changelog#may-2025)是另一个事件，历史申请页对公开时间的预期不是 GA。

**Books 判断：仅报告。** `TRAIN-RLHF` [Ch31 的反馈来源边界](../../../../books/part-04-training-system/31-rlhf.md#rlhfrlaif-与-verifiable-reward)已区分参考结果验证、偏好模型与优化器；[Ch33 的 verifier 边界](../../../../books/part-04-training-system/33-grpo.md#verifiable-reward-的优势与边界)已说明训练目标会优化验证器可见的内容，需保留独立检查。此次增量是一个托管 alpha 的适用与访问条件，不改变上述机制或成文的证据边界，不写 Books。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- **智谱与 MiniMax 的历史来源覆盖。** 当前公开目录、近窗具名稿及可取回放不支持复原当日完整研发清单；不将这个来源切片用于零命中、无遗漏或 Books 断言。仅取得能覆盖北京时间 2024-12-07 的同机构日期目录/索引回放，或可证落窗的具名原始公告时，按 [当日记录](../_sources/daily-20241208/DISCOVERY.md#机构来源检查与停止位置)重开对应源或材料，不重扫全月。
- **用户暂停范围。** 腾讯混元整源及不可分材料和指定 OpenReview 单项保持隔离，不查替代原件、不作候选；仅用户明确恢复时定点重开。AI for Science 领域任务按 ROADMAP 暂缓。
## 6. 复核

复核者：主协调复核（非本日报作者）。

结论：通过

重开同期申请原件，核评分接口、专家一致的前提和受限 alpha，不移入后续 GA、优化器或厂商效果；和 Ch31/Ch33 原段对照确认只留版本事实、无应写入的机制差额。复核官方节目日期、Meta 公共 PR 与原发时间、周末公告两侧和 14 源的实际范围；分层抽查 Llama 有限对照、Seed 目录日期、Google 已有机制回顾及专项数据。没有把后发目录、提交日、排名或未恢复原件充作当窗贡献。V3、相对链接与差异空白检查通过。
