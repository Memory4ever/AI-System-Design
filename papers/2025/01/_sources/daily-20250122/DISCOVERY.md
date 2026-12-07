# 2025-01-22 Daily：发现与日期证据

目标日为北京时间 2025-01-21（UTC 半开窗口 [2025-01-20 16:00, 2025-01-21 16:00)）；复查执行于 2026-12-02 11:48～12:02 +08:00。独立从官方目录、同日主题检索和具名原件重建，不从其它 Daily/Weekly 继承收录或评语。

## 日源发现边界

| 来源 | 实际查询切片及停止处 | 判断依据 |
| --- | --- | --- |
| SRC-OPENAI | [Research Index](https://openai.com/research/index/) + `site:openai.com/index after:2025-01-20 before:2025-01-23 research model training inference Jan 21 operator o3 January 2025`；核到 1/21 同日公告、1/22 研究博客和 1/23 产品发布边界即止 | [Stargate](https://openai.com/index/announcing-the-stargate-project/) 原文是新公司、数据中心资本投入与合作分工，不披露模型/运行时机制、调度接口或工程对照；不以金额代替可采用的系统设计。[Trading Inference-Time Compute for Adversarial Robustness](https://openai.com/index/trading-inference-time-compute-for-adversarial-robustness/) 官方 1/22 页，不将其混入本窗。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[Alignment Science Blog](https://alignment.anthropic.com/) 的 January 2025 小节及 `site:anthropic.com January 21 2025 Anthropic research alignment January 20 22 2025`；仅核与评估/后训练相干的具名原页 | [Nathan Hu 等作者文](https://alignment.anthropic.com/2025/reward-hacking-ooc/index.html) 原 HTML `data-published="January 21, 2025"`；首批确定一项，正文证据仅用于防御性数据及评估判断。 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/)、[Research Publications](https://research.google/pubs/)；1/20～1/22、Gemini/训练/视觉/推理主题搜索，命中后定点查 [1/21 Gemini API 更新](https://ai.google.dev/gemini-api/docs/changelog#01-21-2025) 与 [2 月开发者说明](https://developers.googleblog.com/gemini-2-family-expands/) 的回指 | 1/21 确认发布 `gemini-2.0-flash-thinking-exp-01-21` experimental preview 标识；当日官方短讯只有版本事实与现有 Thinking 说明链接，不披露新机制、部署接口或可归因对照。不能因型号后缀或产品能力猜机制。按用户要求完全未触碰其指定 Google/OpenReview 家族；不把该家族计作已查。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)；`site:ai.meta.com OR site:research.facebook.com January 21 2025 FAIR models ... inference multimodal` 加 FAIR architecture/agents 变体；以定向搜索首批结果为边界，不遍翻全年 | [FAIR 模型/代理发布](https://ai.meta.com/blog/meta-fair-updates-agents-robustness-safety-architecture/) 实为 2024-12-12；没有找到具名同日本窗事件。 |
| SRC-QWEN | [Qwen Blog](https://qwenlm.github.io/blog/) 及 `site:qwenlm.github.io January 21 2025 global batch load balancing Qwen MoE`；检查同日官方双语技术文和其唯一相关精确稿，不扩其它日期 | [英文作者文](https://qwenlm.github.io/blog/global-load-balance/) 原 HTML `datePublished: 2025-01-21T00:00:03+08:00`，[中文](https://qwenlm.github.io/zh/blog/global-load-balance/) 为同发布。论文 arXiv v1 公告另见下，不把日期级作者文与后续登记相混。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/) 及 1/20～1/22 的 R1/研究/模型主题查询；定点看 [R1 官方公告](https://deepseek.com/en/news/deepseek-r1/)、[API 更新记录](https://api-docs.deepseek.com/updates/) 和 exact-v1 | 官方 R1 release/API 同为 1/20，`2501.12948v1` 是 1/23 北京时间 arXiv 公告，不作 1/21 新证据；未见窗内技术事件，不翻后期版本。 |
| SRC-MOONSHOT | [Kimi 平台博客](https://platform.kimi.com/blog) 与 [MoonshotAI](https://github.com/MoonshotAI) 的 Kimi/长上下文/推理 1/21 定向结果；定点核 [Kimi k1.5 项目](https://github.com/MoonshotAI/Kimi-k1.5) | 本窗未发现带独立公开日期、具名的新技术事件；k1.5 项目本身不是 1/21 发布证明，不用第三方文章把整个家族移入当窗。 |
| SRC-TENCENT-HUNYUAN | 用户要求整源不查 | 不访问、不补检、不计已检查。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 及 [官方发布说明](https://docs.z.ai/release-notes/new-released)；`site:zhipuai.cn OR site:github.com/THUDM OR site:github.com/zai-org GLM January 21 2025 research model CogAgent` 的具名结果 | [CogAgent](https://github.com/zai-org/CogAgent) 的 9B-20241220 版官仓明列“December 2024”开源；不是 UI-TARS 的同一材料，也不是本窗技术发布。现行目录不提供可断言完整的日榜。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Publications](https://seed.bytedance.com/en/public_papers)、1/21 LLM/多模态/Agent 主题和 [UI-TARS 具名发布项目](https://github.com/bytedance/UI-TARS)；具体停在 1/20～1/22 的主分支历史、同日公开事件和精确 preview | [Seed 日期目录](https://seed.bytedance.com/en/public_papers/ui-tars-pioneering-automated-gui-interaction-with-native-agents) 显示 2025-01-21，但下载指向 arXiv，不能独证正文发布；与下方 Git/公共事件链联合，归 1/21 preview。 |
| SRC-BAIDU-ERNIE | [文心技术博客](https://ernie.baidu.com/blog/zh/) 与 `site:ernie.baidu.com OR site:github.com/PaddlePaddle/ERNIE January 21 2025 ERNIE architecture training inference`；回到 [PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 及具名技术报告 | 能核的 [ERNIE 4.5 报告](https://ernie.baidu.com/blog/publication/ERNIE_Technical_Report.pdf) 为 2025-06-29，不是 1/21；未找到本窗具名技术发布。不以当前网站内容覆盖历史。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/) 和 [首代官方 repo](https://github.com/XiaomiMiMo/MiMo)；查首代 open reasoning 模型发布，不遍历后继版本 | 注册表所指 MiMo 公开研究线首代在 2025 年春季，本窗尚不适用；不推断同期全部小米 AI 工作均不存在。 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)、[中文博客](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog) 与 `site:minimax.io OR site:minimaxi.com OR site:github.com/MiniMax-AI January 21 2025 MiniMax model research text 01`；定点核 [MiniMax-01 官方项目](https://github.com/MiniMax-AI/MiniMax-01) | [MiniMax-AI 署名发布文](https://huggingface.co/blog/MiniMax-AI/minimax01) 日期为 2025-01-15；同窗搜索所见为既有材料或后续版，无可确认的本窗增量，不据近期索引宣称机构完整历史。 |
| SRC-ARXIV | 适用当年公告、登记双半窗及邻批正控，见下；按架构/训练、推理/kernel/调度、GUI/Agent/RAG、多模态/World Model/VLA 的具名正线索补检 | 常规对应的美东 1/20 列为假日，未见 1/21 BJT 的 arXiv 正文公告正证；不把 Sunday/Tuesday 计入、不把外部预览误标为 arXiv。 |
| SRC-OPENREVIEW | 仅用 [ICLR 当年会历](https://iclr.cc/Conferences/2025/Dates) 判定实际触发；Decision Notification 为 1/22 AoE，非本窗 | 不启动会论文/评审扫描，不处理用户指定家族。不加载每周来源。 |

## arXiv 公开包络与正控

- 原件：[2025-01-06 官方公告规则快照](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) 的 Announcement Schedule、ID assignment、2025 Holidays。历史原始文件可读取，明确 `Mon 20 January`。冬令时 Sunday 01-19 20:00 ET 是 01-20 09:00 BJT；Monday 01-20 20:00 ET 通常对应 01-21 09:00 BJT，但该日列为美国假期；Tuesday 01-21 20:00 ET 对应 01-22 09:00 BJT。日程仅给可行下界；不凭假日推断单篇实际发布时间。
- DataCite [REST](https://api.datacite.org/dois)：`client-id=arxiv.content` 作独立参数，`page[size]=1` 只取总数和正控首条。作者用 `query=created:[START TO END] AND doi:10.48550/arxiv.2501.*`，目标两段 UTC 01-20 16:00～01-21 03:59:59、01-21 04:00～15:59:59 均 0，前、后 BJT 完整日对照 603、2033。独立复核者用 `query=registered:[START TO END]`，目标两段 UTC 01-20 16:00:00.000～23:59:59.999、01-21 00:00:00.000～15:59:59.999 仍 0/0，UTC 01-20 00:00～15:59:59.999 及 01-22 00:00～15:59:59.999 分别 603、2033（只报告查询计数，不是筛选分母）；前版把 client 错拼入检索文本、连后邻也返回 0 的结果废弃。创建空检索本身不是 DATE 证据；有效登记分段有正控但不覆盖未登记的修订或其他渠道。
- 无本窗通常日榜可恢复时，到节日规则、邻批正控和以下具名日期核查即止；未将日历邻批宽榜、当月 ID 或国别条目转为逐篇待办。

| 精确 v1 与 DataCite DOI 原件 | Submitted UTC | registered UTC（非公告时刻） | 公告下界 UTC → BJT 日期 |
| --- | --- | --- | --- |
| [2501.10088v1](https://arxiv.org/abs/2501.10088v1) · [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2501.10088) | 2025-01-17 10:15:03 | 2025-01-20 02:33:31.000 | 01-20 01:00:00 → 01-20；Sunday 批次正控，土力学非主线 |
| [2501.12022v1](https://arxiv.org/abs/2501.12022v1) · [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2501.12022) | 2025-01-21 10:25:09 | 2025-01-22 05:13:19.000 | 01-22 01:00:00 → 01-22；Tuesday 批次正控，医学图像应用不入池 |
| [2501.11873v1](https://arxiv.org/abs/2501.11873v1) · [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2501.11873) | 2025-01-21 04:04:39 | 2025-01-22 05:09:38.000 | 01-22 01:00:00 → 01-22；与 Qwen 01-21 作者文同家族、不同公告事件 |
| [2501.12326v1](https://arxiv.org/abs/2501.12326v1) · [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2501.12326) | 2025-01-21 17:48:10 | 2025-01-22 05:20:56.000 | 01-22 01:00:00 → 01-22；与 Seed 01-21 preview 同家族，非 arXiv 窗内命中 |
| [2501.12948v1](https://arxiv.org/abs/2501.12948v1) · [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2501.12948) | 2025-01-22 15:19:35 | 2025-01-23 02:43:51.000 | 01-23 01:00:00 → 01-23；与 01-20 官方 release 不同事件 |

五条精确记录的 DOI identity/Publisher 符合、client 均 `arxiv.content`，`state=findable`，原件 `dateType=Submitted/dateInformation=v1` 与版本页面相符。规则的最低时刻与 DOI 登记上界同北京时间日，仅证各自 arXiv 公告日。Qwen v2 为 2 月后续版本，不充作本窗证据；UI-TARS 以历史 preview 为主，不用现在的 v1.5/2 README 代替。未发现上述本窗具名原件的撤回/勘误改变所采用命题。

## UI-TARS：作者仓公开与精确 preview 的联合证据

1. [主分支 1/20～1/22 历史](https://github.com/bytedance/UI-TARS/commits/main/?since=2025-01-20&until=2025-01-22) 的分页状态为终页，根提交在 1/20；**根提交日期不等于仓公开**。[精确提交 `0b5d06c`](https://github.com/bytedance/UI-TARS/commit/0b5d06c2991dc5b23fa77a043a4f75f976e0663f) 的 authored/committed 同为 1/21 14:19:32 +08:00，变更新增 `UI_TARS_paper_preview.pdf`。 [固定原 PDF](https://raw.githubusercontent.com/bytedance/UI-TARS/0b5d06c2991dc5b23fa77a043a4f75f976e0663f/UI_TARS_paper_preview.pdf) 已取回，SHA-256 `266e5953669f2013c102ee1f92a9c9dacba58d308d2d05c9b23aa4d8f96a0469`。
2. [ClickHouse GitHub 公共事件库](https://play.clickhouse.com/) 对唯一本仓日期过滤返回 `PublicEvent` 于 1/21 05:51:05 UTC，随后 `PushEvent refs/heads/main` 于 06:21:29 UTC，`push_size=1`、`push_distinct_size=1`；Git 历史对应 06:19:32 UTC 单提交 preview，前后邻接为 05:03:57 UTC（此前已在 05:04:10 UTC 有主分支 push）与 06:21:23 UTC 的 README 提交。公共事件镜像的 push 行不保留可用的 head SHA，故不用镜像重命名 SHA；与官方目录、实际 Git 链和字节原件共同限制为同日发布，不把 Git 私有写入时刻冒充对外第一秒。官方 [GitHub issue #1](https://github.com/bytedance/UI-TARS/issues/1) 创建已是 BJT 01-22，不参与同日日期证明。原始 hourly 归档的 HTTP 尝试因流超时未完整返回；镜像已能复查限定事实，不重下 87～95 MB 的时段包。
3. 06:21:23 UTC [README 提交 `d3a5b34`](https://github.com/bytedance/UI-TARS/commit/d3a5b34b99138628c0dba8e1b6fbfa3c986981bc) 的唯一 parent 是 `0b5d06c`，其[固定 README](https://raw.githubusercontent.com/bytedance/UI-TARS/d3a5b34b99138628c0dba8e1b6fbfa3c986981bc/README.md) 所示 “Paper” 指向 `UI_TARS_paper_preview.pdf`。取回并抽取字节原件为 1 页，含作者、摘要与项目指针，不含方法小节或评估表。另一个同分支同日 [`UI_TARS_paper.pdf` 较大对象](https://raw.githubusercontent.com/bytedance/UI-TARS/d3a5b34b99138628c0dba8e1b6fbfa3c986981bc/UI_TARS_paper.pdf) 未完整取回，不宣称核对过其文本或用现行链接代替。由于精确次日 v1 含同核心摘要和必要的对照，足够完成受限命题的标准审阅，不把新内容倒签本日。

可复查镜像查询（UTC，使用 ClickHouse `play` 查询用户）：

```sql
SELECT file_time, created_at, event_type, ref, commit_id, head_sha,
       push_size, push_distinct_size
FROM github_events
WHERE repo_name = 'bytedance/UI-TARS'
  AND created_at >= '2025-01-20 16:00:00'
  AND created_at < '2025-01-21 16:00:00'
  AND event_type IN ('PublicEvent', 'PushEvent')
ORDER BY created_at LIMIT 30;
```
