# 2024-11-03 Daily：原始来源与初筛

- 报告窗口：北京时间 `2024-11-02`，等价于 UTC `[2024-11-01T16:00:00Z, 2024-11-02T16:00:00Z)`。
- 实查：`2026-12-02T17:26:13+08:00` 至 `2026-12-02T17:31:53+08:00`。日期级条目保留官方口径；精确字段只在来源确有披露时换算。
- 范围：注册表日源和具体线索，不扫描每周组、不用旧 Weekly 或 Catchup、不扫描相邻 arXiv 公告内的文章、不请求暂停材料或镜像。AI for Science 不纳入。

## arXiv 公告边界

目标日期适用的是 [2024 年 8 月 28 日官方提交](https://github.com/arXiv/arxiv-docs/commit/20e652c581c6248077c25b80bcc54fadbb30c09b)中的[原始帮助正文](https://raw.githubusercontent.com/arXiv/arxiv-docs/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)，不是由今天的日程倒推。正文列出美东周日到周四的常规公告、周五和周六无常规公告，且当年 holiday 表没有 11 月 1～3 日。用 `America/New_York` 转 `Asia/Shanghai`：

| 美东常规公告节点 | 北京时间 | 意义 |
| --- | --- | --- |
| 2024-10-31 20:00 EDT（UTC−04） | 2024-11-01 08:00 | 前一常规批次 |
| 2024-11-01 周五，无 20:00 常规公告 | 2024-11-02 08:00 为假设时刻 | 无常规批次 |
| 2024-11-03 20:00 EST（UTC−05） | 2024-11-04 09:00 | 夏令时结束后的下一常规批次 |

[11-01 15:48:04 UTC 重放](https://web.archive.org/web/20241101154804id_/https://arxiv.org/list/cs/new)与 [11-02 16:03:39 UTC 重放](https://web.archive.org/web/20241102160339id_/https://arxiv.org/list/cs/new)均返回 HTTP 200，`h3` 都是 `Showing new listings for Friday, 1 November 2024`。后者已是北京 11-03 00:03:39，是本窗结束后的仍在显示的前一批次，不是当窗新列表。只取标题；一次抓取正文尾部超时，不影响该标题证据。不据此认定全部分类无任何特殊事件；没有具名异常批次线索。日程约束同样适用于本项目约定的 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA`，不遍历邻批题摘或用提交日冒充公共公告日。

## 日报来源

历史目录先以 `archive.org/wayback/available?timestamp=20241102&url=…` 定位；需要后缘时改用 `20241105`，再请求实页核对实际 URL、标题、日期与停止位置。快照的捕获时间不是内容首公开时点；已恢复的首页切片也不是全站。

| ID | 停止位置与原始证据 |
| --- | --- |
| SRC-OPENAI | [10-26 Research 实页](https://web.archive.org/web/20241026125031id_/https://openai.com/research/)最新显示至 10-24；补核 [News RSS](https://openai.com/news/rss.xml) 窗口两侧：10-30 SimpleQA、10-31 ChatGPT Search、11-13 Data-driven beauty。RSS 查 `<item>` 的 `pubDate`；Search 是 `Thu, 31 Oct 2024 10:00:00 GMT`，北京 10-31 18:00；SimpleQA 是 10-30 10:00 GMT。产品合作 10-31 另有两条，均窗外。 |
| SRC-ANTHROPIC | [11-02 22:41:51 UTC News 实页](https://web.archive.org/web/20241102224151id_/https://www.anthropic.com/news)最新记录为 10-31 targeted regulation，另见 10-30 SWE-bench、10-29 Copilot；[11-06 Research 实页](https://web.archive.org/web/20241106134958/https://www.anthropic.com/research)带 Wayback 外框，内容原日期字段最新至 10-30，`Nov 06, 2024` 为重放外框。 [Platform 发布日志](https://platform.claude.com/docs/en/release-notes/overview#november-1-2024)将 PDF support、token counting 均列在官历 11-01，未披露时区及时分；[11-04 同表项](https://platform.claude.com/docs/en/release-notes/overview#november-4-2024)是 Claude 3.5 Haiku 可用，不并为同事件。未以“11 月初”或日期级记录推造落窗时刻。 |
| SRC-GOOGLE-AI | Google Research [10 月档](https://research.google/blog/2024/10/)最晚 10-28，[11 月档](https://research.google/blog/2024/11/)最早 11-11。DeepMind [11-01 17:08:55 UTC Blog 实页](https://web.archive.org/web/20241101170855id_/https://deepmind.google/discover/blog/)与[11-09 12:16:02 UTC Blog 实页](https://web.archive.org/web/20241109121602id_/https://deepmind.google/discover/blog/)首屏最新卡都是 `Pushing the frontiers of audio generation`，`datetime="2024-10-30"`；只核实际月档与可见 Blog 卡，不用长年论文库当日级覆盖。用户指定材料未触碰。 |
| SRC-META-AI | [11-02 02:25:57 UTC](https://web.archive.org/web/20241102022557id_/https://ai.meta.com/blog/)与[11-04 10:49:09 UTC](https://web.archive.org/web/20241104104909id_/https://ai.meta.com/blog/)AI at Meta Blog 实页均以 10-31 `Advancing embodied AI…` 为最近可见技术卡；[Meta Newsroom 2024-11 档](https://about.fb.com/news/2024/11/)最早的公开卡片为 11-04。证据止于上述公开目录与原日期。 |
| SRC-QWEN | [Blog p5](https://qwenlm.github.io/blog/page/5/) 五卡日期依次为 12-25、11-28、11-15、11-12、09-19。临窗较近的是 [11-12 Coder family](https://qwenlm.github.io/blog/qwen2.5-coder-family/) 与 [09-19 Qwen2.5](https://qwenlm.github.io/blog/qwen2.5/)；不扩查 p4/6 的无关条目。 |
| SRC-DEEPSEEK | [官方 API Change Log](https://api-docs.deepseek.com/updates/)发布日期锚点按倒序相邻 `date-2024-12-10`、`date-2024-09-05`；仅该 API 日志。 |
| SRC-MOONSHOT | [当前 Kimi Blog](https://platform.kimi.com/blog)包括 2024 年条目，窗前最近为 09-02 Unreal5 应用，窗后最近为 2025-02-17 Kimi Latest；[旧域 09-27 重放](https://web.archive.org/web/20240927073655id_/https://platform.moonshot.cn/blog)实际可读至 09-20。具名 [Kimi k1.5 官方仓元数据](https://api.github.com/repos/MoonshotAI/Kimi-k1.5) `created_at=2025-01-19T15:42:57Z`，不能把创建字段当首发。[11-08 公司首页重放](https://web.archive.org/web/20241108161550id_/https://www.moonshot.cn/)仅页面壳，未纳入历史覆盖。 |
| SRC-XIAOMI-MIMO | [首代 MiMo 官方仓](https://github.com/XiaomiMiMo/MiMo)的 News 明示 2025-04-29 发布首批七十亿级权重；[GitHub 仓元数据](https://api.github.com/repos/XiaomiMiMo/MiMo) `created_at=2025-04-26T09:31:17Z` 为建档，不当首发。目标窗口早于该注册来源。 |

## 当窗代表排除：SmolLM2 模型卡

- 身份：`HuggingFaceTB/SmolLM2-1.7B-Instruct` 的 [PR #6](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct/discussions/6) / [讨论原始字段](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-1.7B-Instruct/discussions/6)。创建 `2024-11-01T09:09:05.000Z` 在窗外；`status-change` 合并 `2024-11-01T18:54:38.000Z` 在北京 11-02 02:54:38。 [main 提交原始字段](https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-1.7B-Instruct/commits/main)给出该合并 commit `7eb5a4069bde2ddf31c4303463d32e445d3e7d45` 和 `2024-11-01T18:54:37.000Z`，与讨论时钟相差一秒，占同一自然日。
- 证据：[合并前 README](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct/raw/84e8f3e31df252d9cdd9a1da5aa0adefe4dac0ea/README.md)与[合并后 README](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct/raw/7eb5a4069bde2ddf31c4303463d32e445d3e7d45/README.md) `diff -u` 仅在 rewrite 示例内去掉字符串末尾多余的 `}`，PR 也标 `+1 −1` 和 typo。没有任何模型参数、训练步骤、默认模板或接口合同变化，不满足准入，不评分。旧 ONNX 权重提交 `84e8f3e…` 在 `2024-10-31T19:04:58.000Z`（北京 11-01 03:04:58），不是本窗模型发布。
- 查漏边界：用同一 HF 官方提交接口，以 UTC 窗口过滤 `SmolLM2-{135M,360M,1.7B}` 的 Base/Instruct 六个仓 main 提交记录；同窗只得到上述合并。只用 API 来核具名 artifact，不把 Hugging Face 当固定扫描源。11-04 的后续 function-calling 文档不是这个事件。

## 历史档案缺口

| ID | 已查入口及停止原因 | 精确重开依据 |
| --- | --- | --- |
| SRC-ZAI | [Research 现页](https://www.zhipuai.cn/zh/research) 200，无当期条目；最近可用快照线索是 2026-06-28，不是历史当期；[11-07 官网](https://web.archive.org/web/20241107023110id_/https://www.zhipuai.cn/)为 HTML 壳。[官方发布说明](https://docs.z.ai/release-notes/new-released)不含 2024 切片；[GLM-4](https://github.com/zai-org/GLM-4#readme)历史标 06-05/06-18，[CogVideo](https://github.com/zai-org/CogVideo#readme)相邻为 10-13 优化微调框架和 11-08 CogVideoX1.5，均非本窗。 | 可读的当期 Research 论文目录边界或具名同窗技术原件。 |
| SRC-BYTEDANCE-SEED（复核补证，已关闭） | 现页和 2025-04-27 历史 Research 重放没有目标切片。另独立检查 [论文 type1 p0](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)、[技术 Blog type2 p0](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true)，带 `x-tt-locale: US`。type1 北京日期 ID126 11-04 紧邻 ID138 10-27，type2 英文记录 ID2450 12-12 与 ID2456 10-11 夹窗。按倒序停止，不用后期壳代替当窗。 | 可见编年切片无 11-02 目录事件，不外推到所有语言或外部渠道。 |
| SRC-BAIDU-ERNIE | [中文 Blog](https://ernie.baidu.com/blog/zh/)与[最近 2025-06-30 重放](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/)没有 2024 实际卡片；[08-22 官方精调说明](https://cloud.baidu.com/news/news_0ede03b0-731a-4dd6-a892-c2846ab16e5b)、[Baidu 具名 11-12 自发新闻稿](https://www.prnewswire.com/news-releases/baidu-unveils-irag-and-no-code-tool-miaoda-to-drive-ai-application-boom-302303079.html)是两条窗外原件，不能补目录。 | 可读的当期 ERNIE 技术发布目录，或同窗明确技术增量的官方原件。 |
| SRC-MINIMAX | [英文 Research](https://www.minimax.io/blog)、[中文 Research](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)（重定向 Code Research）未出现当期目录。[11-13 官网](https://web.archive.org/web/20241113001529id_/https://www.minimaxi.com/)和[12-07 News](https://web.archive.org/web/20241207232637id_/https://www.minimaxi.com/news)实页只有现代目录之前的首页/栏目外壳，未抽出当期发布卡。[Video-01 API](https://www.minimax.io/news/video-generation-api) 08-31 与 [MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) 2025-01-15 是具名窗外一手条目。 | 可读当期模型技术目录及相邻边界，或同窗正式模型/系统原件。 |

## 补检与停止点

- 以 `November 1/2, 2024`、`2024-11-02`、`2024 年 11 月 2 日` 配合机构官方域限定，检查模型发布、架构、训练、推理、评测、工具/Agent 与多模态研究；中文检索使用“模型 / 技术报告 / 发布 / API 更新”等。搜索只看工具返回首组命中，不能证明源覆盖；相关具名命中回到上列官方入口。未找到需要隔离的具名日期未定候选。
- 会议及版本触发检查使用同窗发布线索，查 NeurIPS/ICLR/CoRL 的公开论文批次和 llama.cpp / TensorRT-LLM 等工程更新，仅作发现补检。返回结果没有可确认的当窗会议论文公开或改变本项目机制、协议或兼容性判断的具名版本事件；不转成每周源扫描，不打开暂停的论文或其旁证。
- 首批独立校准抽样：arXiv 常规日程与非同窗重放、OpenAI RSS 边缘、Anthropic 日期级 API 事件、HF PR #6 落窗但无贡献。此处不是日级最终回执。
