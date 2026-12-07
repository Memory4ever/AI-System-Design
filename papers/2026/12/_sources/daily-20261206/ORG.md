# 2026-12-06 Daily · 每日机构发现与证据

北京时间 2026-12-05 自然日；访问日 2026-12-06。发布以原始字段或原文日期核归属，仓库 push、搜索抓取日期及转帖不替代首公开。这里只覆盖每日机构，不代替 arXiv 或报告独立复核。

## 来源覆盖与停止位置

| 来源 | 实际入口、边界和结果 |
| --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/index/) 从 11-24 至 11-20，[Deployment Safety](https://deploymentsafety.openai.com/) 上沿 12-02 Dots；[RSS](https://openai.com/news/rss.xml) 前 20 条涵盖 12-05 至 11-24。RSS 两个窗内事件：联合声明 `17:00 +08:00` 仅协调披露与治理，California `00:00 +08:00` 仅分发，均不入选。[Codex changelog](https://learn.chatgpt.com/docs/changelog) 此侧稳定版 [0.174.0](https://github.com/openai/codex/releases/tag/rust-v0.174.0) 是 12-04；[release 前两页](https://github.com/openai/codex/releases?page=2) 窗内可见 alpha 发行壳仅有版本与制品，无公开 release 行为说明，未从 tag 推断机制。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 上沿 12-04 Pacing 至 12-03；[News 全部](https://www.anthropic.com/news) 12-05 联合声明至 12-02 量子安全迁移，前者与 OpenAI 同家族。 [Claude Code 发行 API](https://api.github.com/repos/anthropics/claude-code/releases?per_page=12) 由 v2.1.337 至 v2.1.326，v2.1.337 是本窗唯一发行，候选见下。 |
| SRC-GOOGLE-AI | [DeepMind News](https://deepmind.google/blog/)、[其出版物目录](https://deepmind.google/research/publications/)、[Google Research Blog](https://research.google/blog/)（12-04 Commitment tuning 至 12-02 附近）、[Google Research Publications](https://research.google/pubs/)、[Google AI Studio](https://aistudio.google.com/docs/changelog)（12-04 至 12-03）。[Gemini Live](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/) 原文 `12-02T17:00Z`，不在本窗；12-04 的 API 事件已属前一报告。具名发布界面未见当日候选，论文目录不能独立证明当日完整枚举。 |
| SRC-META-AI | [现研究主页](https://research.meta.ai/) 最新可见 11-09 Muse Ember、11-06 Specialized Models 至 10 月，另查 [FAIR Publications](https://ai.meta.com/research/publications/)。未定位窗内具名发布；未恢复 FAIR 带可靠日界的当日论文目录。 |
| SRC-QWEN | [旧博客](https://qwenlm.github.io/) 首条是 2025-09-23，并引向动态 [Research](https://qwen.ai/research)；[模型更新](https://docs.qwencloud.com/changelog/models) 上沿 12-04，[Qwen Code release API](https://api.github.com/repos/QwenLM/qwen-code/releases?per_page=12) 稳定 v0.29.4 与最新 nightly 均是 12-04 BJT。可见更新无本窗命中，动态研究目录未能单独证明当日覆盖。 |
| SRC-DEEPSEEK | [Research & News](https://deepseek.com/en/news/) 可见 09-10 起，[API Updates](https://api-docs.deepseek.com/updates/) 可见 11-13 至 10-17。未确认本窗候选；[AI Systemic Risk Management Policy Summary](https://fe-static.deepseek.com/chat/transparency/b1175a43248a48eecf814aea5f31a97ee12a229b3f11fc782d68e3d89424752e.pdf#page=1) 官方原件只标 December 2026，仍缺带准确日期的同版发布记录，不以最近抓取落到本窗。 |
| SRC-MOONSHOT | [平台](https://platform.kimi.com/blog)、[研究博客](https://www.kimi.com/en/blog/) 从 10-24 至 07-16；[Kimi Code 发行 API](https://api.github.com/repos/MoonshotAI/kimi-code/releases?per_page=12) 邻接 12-06T03:42:27Z 与 12-04T03:47:29Z 的 Desktop canary。可见发行跨过本窗，无本窗具名事件；前日在册的 CLI/桌面 canary 不重选。 |
| SRC-TENCENT-HUNYUAN | 按[现有暂停记录](../daily-20261204/DISCOVERY.md)未查询，也未用其他入口代查。不是零命中；解除暂停后只补本窗“全部”列表与由列表触发的原件。 |
| SRC-ZAI | [研究页](https://www.zhipuai.cn/zh/research) 从 11-22 GLM-5.4 至 08-26 GLM-5.3-Flash，[官方模型更新](https://docs.z.ai/release-notes/new-released) 上沿 08-26，[ZCode 发行 API](https://api.github.com/repos/zai-org/ZCode/releases?per_page=12) 上沿 11-23 v4.0.0，无窗内具名发布。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)及[官方 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2026&page_token=0&count=20&order_desc=true)：2026 降序首批，US 论文返回 19 条（11-14 至 09-28），`article_type=2` 的 US/CN 博客 15/13 条（上沿 11-30，下沿分别 02-14/04-01）；[VeOmni](https://api.github.com/repos/ByteDance-Seed/VeOmni/releases?per_page=12) 上沿 11-26。无窗内项目主题命中。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 首部 11-11 Flash Preview、11-09 Evolve 至 11-05 Flash Base；[ERNIE 官方发行 API](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=12) 顶部为 2025-06-30 ERNIE 4.5。可见边界无当日候选。 |
| SRC-XIAOMI-MIMO | [主页](https://mimo.xiaomi.com/) 模型／论文／博客卡和[具名 Tool-call Repetition](https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition)；[MiMo-Code 发行 API](https://api.github.com/repos/XiaomiMiMo/MiMo-Code/releases?per_page=12) 从 11-27 v0.1.18 至 11-13 v0.1.17 等。未定位窗内具名发布；无日期主页卡不作当日完整论文目录。 |
| SRC-MINIMAX | [英文 Research](https://www.minimax.io/blog) 及[中文](https://www.minimax.cn/blog) 近端：英文含 12-05 Finance Last Exam，12-04 M4、Forge V2；[Agent Tech Blog](https://agent.minimax.io/docs/techblog) 的可见边界是 11-05/10-29，[MiniMax Code 发行 API](https://api.github.com/repos/MiniMax-AI/minimax-code/releases?per_page=12) 上沿 10-31 v0.7.2。FLE 入选；M4 与 Forge V2 保留前一日归属，不视为重新发布。 |

## 候选证据与 Books 建议

### Claude Code v2.1.337 · 会话分叉与恢复边界

[官方发行](https://github.com/anthropics/claude-code/releases/tag/v2.1.337)，`published_at=2026-12-04T19:25:32Z`（12-05 03:25:32 BJT）。拟评 2/2/2=6，标准审阅、官方版本事实。版本说明分别修正了两个现象：原会话仍运行时分叉不再让仅会话内的计划任务重复执行；云／自托管会话重启曾在既有工作流仍可恢复、无需重跑已完成代理时错误提示工作流丢失，本版修正此提示。发布说明不证明旧版实际重跑过代理，也不披露作业身份、持久记录格式、事务机制或通用 exactly-once。与 [Ch81 Workflow](../../../../../books/part-07-agent/81-workflow.md) 的恢复判断和副作用去重一致；没有发现须改变的长期命题，建议仅报告版本事实。

### MiniMax Finance Last Exam v1.0 · 可执行产物和不可补偿的门槛

[作者发布](https://www.minimax.io/blog/finance-last-exam) 的 `datePublished=2026-12-05T12:00:00.000Z`（12-05 20:00 BJT），[评估项目](https://financelastexam.ai/) 为同家族。拟评 2/2/2=6，标准审阅，使用作者公开评估合同，不引用厂商排名跑分。相同任务与评分表分别用简短任务和详规，两者分开报告，以显示给定指令条件的差异；每个评委先用各自检查的硬门否决，再跨评委合并，不能用高分项冲销已经判定的致命项；有些结构化产物会扰动上游驱动值并检查下游真实重算，而不从整洁表面推算活的依赖。执行原件不公开，公开文档只支持其作者合同，不证明客观可重复性、跨域普适或生产就绪。`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 已用受限发布案例解释独立硬门、评分合同与可执行检查，建议仅日报保留作评估实例，不补写金融例程。
