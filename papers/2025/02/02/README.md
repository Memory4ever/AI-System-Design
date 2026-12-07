# Daily Research — 2025-02-02

**规范：** V3
**窗口：** 2025-02-01 ～ 2025-02-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T13:18:13+08:00

## 1. 结论

1 个本窗家族通过准入并完成证据审阅：OpenAI o3-mini 的公开 API 启用公告。小型推理模型同时提供请求级推理强度与结构化集成接口，选型因而不仅是选模型，也要选并独立验证 effort、工具与评估配置。它不是精确算力上限、在线动态调度实现披露或生产 SLO 保证。Books 1 项已有覆盖、无整合修改。该家族的独立 system card 公开日期仍有外部保留，不计作已确认的本窗事件。

## 2. 来源覆盖

见[来源与筛选记录](../_sources/daily-20250202/screening.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)的模型与系统发布切片；[公开 API 公告](https://community.openai.com/t/launching-o3-mini-in-the-api/1109387/1)、[首贴时间原件](https://community.openai.com/t/1109387.json)与[发布正文](https://openai.com/index/openai-o3-mini/)核成一件 API 发布 | 受阻 | 仅同一家族 system card 的独立首次公开日受阻；API 发布已证，见 §5 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)及[官方发布记录](https://platform.claude.com/docs/en/release-notes/overview#january-31-2025)的 Jan 23–Feb 10 相邻段；Jan 31 Java SDK beta 由[官方仓库 release](https://api.github.com/repos/anthropics/anthropic-sdk-java/releases/tags/v0.1.0)确证北京 02-01，定点核响应所有权修复与测试 | 已检查 | 本窗的 SDK 变更未改变模型或服务端契约，不入选；[完整排除依据](../_sources/daily-20250202/screening.md#anthropic-java-sdk-的正确性信号已定点排除) |
| SRC-GOOGLE-AI | [DeepMind 新闻档第 8 页](https://deepmind.google/blog/page/8/)与 [Google Research](https://research.google/pubs/)定点日期和方向；Gemini App 2.0 Flash 北京 01-31、Gemini 2.0 多模型更新 02-05；未确认其它本窗候选 | 已检查 | 用户所指 `FDruZlKWUb` 单一家族不取原件、镜像或重试；不扩及其他 Google 材料。年度目录不能证明逐日无遗漏 |
| SRC-META-AI | [Meta Research](https://ai.meta.com/research/)及官网 Llama/FAIR/Agent 定点检索；[Frontier AI](https://about.fb.com/news/2025/02/meta-approach-frontier-ai/)首发 02-03，范围内未定位本窗技术事件 | 已检查 | 现站不是历史逐日档 |
| SRC-QWEN | [Qwen Blog](https://qwenlm.github.io/blog/)的 Qwen2.5-VL 01-26、Qwen2.5-Max 01-28；[Model Studio 历史表](https://docs.modelstudio.console.alibabacloud.com/en/model-studio/newly-released-models)临近 Jan 30、Feb 3 按区核版本，不采用聚合目录所标的日期 | 已检查 | 未定位本窗独立技术首发；型号后缀不是发布日期 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)与[官方 API 变更档](https://api-docs.deepseek.com/updates/) R1 01-20 到下一模型版 03-24；另核[作者 Janus 仓库](https://github.com/deepseek-ai/Janus#news)的 Janus-Pro 01-27 | 已检查 | 两个已知模型事件均窗外，未定位本窗新技术差分 |
| SRC-MOONSHOT | [开放平台博客](https://platform.kimi.com/blog)与变更档到 Kimi Latest 02-17，另核 [k1.5 作者仓库](https://github.com/MoonshotAI/Kimi-k1.5) 01-20～01-23 的早期报告；不把同型号面向 App/Web 的渠道线索作模型首发 | 已检查 | 渠道线索无可见技术差分，不入选；未确认本窗合格事件 |
| SRC-TENCENT-HUNYUAN | 按用户授权排除整源，未打开、重试或访问镜像 | 不适用 | 用户排除，不代表无事件 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)、[里程碑](https://www.zhipuai.cn/en/about)与 GLM-4 一页 Releases API；GLM、AutoGLM/GLM-PC 定点到本窗，未定位本窗技术事件 | 已检查 | 当前档缺逐日快照，未作完整无命中断言 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)、[官方模型表](https://seed.bytedance.com/en/seed_model_portfolio)和代码入口；前后相关边界 Doubao-1.5-pro 01-22、Seed1.5-VL 05-13，未定位本窗技术事件 | 已检查 | 仅训练、推理、模型、多模态与 Agent 切片，不扫描暂缓的 AI for Science；目录非旧日快照 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[一页代码发布](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=100)与[百度一季报](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2025-results)；ERNIE 4.5/X1 首发为三月、开源为六月，未定位本窗技术事件 | 已检查 | 官方现站不是历史逐日档 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)和[首个公开作者仓库](https://api.github.com/repos/XiaomiMiMo/MiMo)的 04-26 创建边界 | 不适用 | 目标期尚无此公开 MiMo 研究来源，不推断其他小米业务 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)/[英](https://www.minimax.io/blog)研究博客、[Agent 技术博客](https://agent.minimax.io/docs/techblog)、作者仓库；MiniMax-01 01-15、Image-01 02-28 两个具名边界，未定位本窗技术事件 | 已检查 | 现站不是历史逐日档 |
| SRC-ARXIV | [2025 当时公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)覆盖所有约定分类的普通公告；[cs 原榜 01-31 22:59Z](https://web.archive.org/web/20250131225931id_/https://arxiv.org/list/cs/new)和[cs.CL 原榜 02-01 10:28Z](https://web.archive.org/web/20250201102801id_/https://arxiv.org/list/cs.CL/new)仍为上一次 Friday 榜，本窗无常规公告事件 | 已检查 | 证明日程和已恢复观察点，不是全天连续快照，也不等于 arXiv 以外无论文首发；不使用 Catchup，不扫描被排除家族 |

未发生需要另起扫描的按需来源触发；未加载每周来源。初筛记录区分官方前后界、局部查询停止位置与搜索不足，未以宽榜或年度条目充当本窗材料。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Launching o3-mini in the API](https://community.openai.com/t/launching-o3-mini-in-the-api/1109387/1) | 2025-02-01 | 相对 o1-mini，小型推理模型将 effort 选档、函数调用和结构化输出放入开发者接口，使工程可以在同一模型上校准质量与服务成本；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-REQUEST-LIFECYCLE`，[Ch42 三层观察模型](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#三层观察模型) |

## 4. 证据与知识整合

### [Launching o3-mini in the API](https://community.openai.com/t/launching-o3-mini-in-the-api/1109387/1)

- **事件与版本。** 精确对象是历史 API 发布 `o3-mini-2025-01-31`。[首贴 JSON](https://community.openai.com/t/1109387.json) 的 OpenAI Staff 原公告 `post_id=1497229`、`post_number=1` 的 `created_at` 为 `2025-01-31T19:38:51.575Z`，即北京时间 `2025-02-01T03:38:51.575+08:00`；同帖 `updated_at` 仍在窗内，与原发事件不重复计数。[发布正文](https://openai.com/index/openai-o3-mini/)标示 `January 31, 2025`，与时间转换不冲突；2024 年 12 月是预览，非这次 API 启用。该时刻是公开公告的时刻，不是第一笔流量实际到达的时间。
- **实际改变。** 三档 `reasoning_effort`（`low`、`medium`、`high`），以及 function calling、Structured Outputs、developer messages 与 streaming。实际公开的 API 合同变化触发局部深入审阅。公告列 Chat Completions、Assistants 与 Batch API 的初始 rollout，发布正文限定选定 usage tier 3–5 开发者，并说明不支持视觉；不能由此推断各 endpoint 支持相同的功能矩阵、所有符合 tier 的账号同时开通、工具选对或副作用被正确执行。[现行型号页](https://developers.openai.com/api/docs/models/o3-mini)用于确认快照身份及文本模态，不回投现行参数或供应政策。`reasoning_effort` 是请求级选档，不是可据此换算的 reasoning token 数、算力保留量或 deadline；请求上限和可观测的延迟须另行设置和测量。
- **评价与限制。** 厂商发布的 AIME 2024 等图按 effort 比较，因此支持“按任务校准 effort”这一测试方向，不证明任何工作负载的单调质量提升。图中 64 次多数投票与单次求解不同；SWE-bench Verified 使用内部基础设施验证的固定 477 题子集并注明 scaffold 差异，不能与无工具或其他 harness 的分数直接合并。厂商报告相对 o1-mini 的平均响应时间与平均 TTFT 改善；所用生产等价 workload、硬件、精度、输入输出长度分布、batch、并发、尾延迟与 SLO 未披露（Not Disclosed），不将结果归因为单一机制或迁移为 p95 SLO。未披露内部推理预算映射、调度器或可复现实现，不作推断。
- **Books。** `INFER-REQUEST-LIFECYCLE` [Ch42 三层观察模型](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#三层观察模型)已有 `reasoning_effort`、最大思考 token、Gateway/admission/runtime 已批准上限与固定/动态预算回退的区分；这里提供历史接口实例，没有改变长期机制。[Ch56 的追加计算决策](../../../../books/part-05-inference-system/56-inference-scheduling.md#追加计算选择谁来算算多久何时停止)进一步把 effort 与模型、搜索、验证分开，但本次不由该产品案例为这些策略背书。不改书。

## 5. 缺口与下一步

当前无剩余可执行工作。本窗终态保留项不用于正面证据、Books 或无遗漏断言；取得指定原件才定点重开。

- 本窗终态保留项：[OpenAI o3-mini System Card](https://openai.com/index/o3-mini-system-card/)。机构页面只给 `January 31, 2025`，没有时区；[档存官方 PDF](https://web.archive.org/web/20250131182131id_/https://cdn.openai.com/o3-mini-system-card.pdf)的原服务 `Last-Modified=2025-01-31 05:31:31Z` 只证明对象修改，首个已确认公开捕获 `2025-01-31 18:21:31Z` 只给最迟观察；两者之间跨过本窗的 UTC 16:00 边界。需带时区、明确宣告该卡发布的作者记录，或可将同版本首次公开限定在单一北京时间自然日的原始发布记载。避免把 API 公告时间借给卡片；本次不采用该卡为本窗安全、性能或机制证据，不入 Books，也不能用来支持无遗漏；获证后只重开卡事件。
- 用户授权排除的腾讯混元整源与 `FDruZlKWUb` 单家族，不计作外部故障、不发恢复请求。
## 6. 复核

复核者：`/root`（独立于日报作者 `/root/feb02_author`）。
结论：通过

独立核对 Staff 首帖 JSON、发布时间与官方历史接口，确认一项 API 合同变化；不从厂商对比采纳未披露条件的延迟数字，也不重复写 Ch42 已有推理预算边界。审过 Anthropic Java SDK 的精确同步和异步补丁、测试源码以及 release 日期：只纠正重试前的本地对象释放，不采用为新的推理机制，未执行作者测试。另复核两份原站存档的 Friday 页头与 2025 年日程、发布和原始卡片的跨日区别，以及 Qwen、DeepSeek、Meta 的具名边界样本。来源查找不扩为全站或每周扫描；部分历史目录不证明全球无遗漏。

机器校验：V3、相对链接与变更空白通过，不能替代以上语义复核。
