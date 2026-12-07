# Daily Research — 2024-05-13

**规范：** V3
**窗口：** 2024-05-12 ～ 2024-05-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T05:33:12+08:00

## 1. 结论

ChatGLM3 的 API demo 本日接入请求自带的工具声明，将本地示例工具调度移到进程配置。可向模型传入的定义、模型提出的调用和服务真正执行的操作需要分别验收。此处的标准分支缺本地执行实现，证据限于接口变更。

本窗确定 1 个局部兼容候选并完成受影响代码的深入判断，Books 仅报告。arXiv 同期周末页面保留 Friday 10 May 的 528 个去重身份，本窗正常公告没有新增。历史来源与暂停边界见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml)可见日期，旧页回放索引查 05-10～14，实得 [05-13 22:15Z Research 邻接](https://web.archive.org/web/20240513221539id_/https://openai.com/research/)，另核 [GPT-4o 技术发布](https://openai.com/index/hello-gpt-4o/)、[Spring Update](https://openai.com/index/spring-update/)、[SDK](https://pypi.org/pypi/openai/json)UTC 窗。 | 受阻 | Model Spec 为前窗已读，GPT-4o 明列美国 05-13，已在本窗之后。SDK 无当日文件。历史 Research 日档缺页，见 §5。 |
| SRC-ANTHROPIC | [05-13 News 最近回放](https://web.archive.org/web/20240513032545id_/https://www.anthropic.com/news)实见 05-10 与 05-01 原邻接栏目，[Research](https://www.anthropic.com/research) 与 [SDK](https://pypi.org/pypi/anthropic/json)查同名技术目录和当日文件。 | 受阻 | SDK 无当日文件，News 留原邻接；Research 目标日分页未恢复。 |
| SRC-GOOGLE-AI | [DeepMind 研究 p4](https://deepmind.google/research/publications/page/4/)与[p5](https://deepmind.google/research/publications/page/5/)，[Blog p9](https://deepmind.google/blog/page/9/)，[Google Research 2024](https://research.google/pubs/?category=2024)按模型/系统主题查 2024 入口，另核 [Gemini](https://ai.google.dev/gemini-api/docs/changelog) 和 [Vertex](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)日期。 | 受阻 | API 日志可见 05-10 和后到 I/O 阶段，已区分原公告。目录出版字段无法独自弥补研究历史日级材料。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)及[05-11 旧精选](https://web.archive.org/web/20240511133612id_/https://ai.meta.com/research/)、[旧 Blog](https://web.archive.org/web/20240511125703id_/https://ai.meta.com/blog/)、[5 月工程索引](https://engineering.fb.com/2024/05/)、Llama3/Cookbook 目标时段分支及 [#502](https://github.com/meta-llama/llama-cookbook/pull/502)实际日期/差异。 | 受阻 | #502 是本窗 LlamaIndex 笔记本示例，已有机制组合。Android 指南 Git clock 已跨入 05-13。完整 05-12 FAIR 研究目录缺失。 |
| SRC-QWEN | [Blog p7](https://qwenlm.github.io/page/7/) 于 05-11 Qwen-Max-0428 和 06-06 间夹住本日。[Qwen1.5 历史仓](https://github.com/QwenLM/Qwen1.5)现转 Qwen3，按目标时段解读源码、Quickstart 和 [#394](https://github.com/QwenLM/Qwen3/pull/394)。 | 已检查 | Qwen-Max 博客时钟为 05-11 18:10+08。#394 的精确公开与合并都早于本窗，日报不再计。 |
| SRC-DEEPSEEK | [产品日志](https://api-docs.deepseek.com/updates/)最早可见 05-17 及 [V2](https://github.com/deepseek-ai/DeepSeek-V2)/[Coder](https://github.com/deepseek-ai/DeepSeek-Coder)窗口提交、原周末榜相互核对。 | 已检查 | 两仓目标切片无可见提交，本窗无独立模型或论文增量。 |
| SRC-MOONSHOT | [平台日志](https://platform.kimi.com/blog/posts/changelog)、[Moonshot AI](https://github.com/MoonshotAI)、目标周末官方回放索引，核研究主题与 API 原日期。 | 受阻 | 现行变更日志日期最早 06-28，组织与当时普通快照索引不能恢复 05-12 历史日档。 |
| SRC-TENCENT-HUNYUAN | 依据用户整源及已识别同身份暂停，保固定来源行。 | 受阻 | 未访问。需授权恢复或获准处理的具体原件。 |
| SRC-ZAI | [官方 Research 首屏](https://www.zhipuai.cn/zh/research)、[版本更新](https://docs.z.ai/release-notes/new-released)、[CogVLM](https://github.com/zai-org/CogVLM)/[ChatGLM3](https://github.com/zai-org/ChatGLM3)日志与公开事件档，原 ChatGLM3 #1209～#1212 对照由 3 个整点复核。 | 受阻 | 当窗可确认的是 demo 工具接口变更。Research 分页无当日完整档，技术采用只限精确 PR。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文](https://seed.bytedance.com/en/public_papers)、2024 官方数据接口的论文/博客分页 0/20/40/60。 | 受阻 | 实返论文 19/18/10/0，已见 47/52，博客 2/0/0/0，已见 2/31。返回范围无当日正文，不能填补剩余目录。 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)、[千帆 2024 年 5 月变更](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年5月)、[ERNIE 代码](https://github.com/PaddlePaddle/ERNIE)及 [SDK 文件](https://pypi.org/pypi/erniebot/json)。 | 受阻 | 具日的模型记录是后到 05-16。目标窗 repo/SDK 无文件，技术博客日档未恢复。 |
| SRC-XIAOMI-MIMO | [项目门户](https://mimo.xiaomi.com/)及[首代项目树](https://github.com/XiaomiMiMo/MiMo)核初始代际。 | 不适用 | MiMo 项目初始处于 2025-04，本窗在其覆盖起点之前。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent 技术博客](https://agent.minimax.io/docs/techblog)、[组织](https://github.com/MiniMax-AI)及目标日中文新闻回放索引，核历史段和日期。 | 受阻 | 现代列表未翻到 2024-05-12，旧索引无当日可读正文。留同日旧目录或作者稿恢复。 |
| SRC-ARXIV | [05-12 00:03Z](https://web.archive.org/web/20240512000350id_/https://arxiv.org/list/cs/new)和[04:29Z](https://web.archive.org/web/20240512042922id_/https://arxiv.org/list/cs/new)及[15:47Z](https://web.archive.org/web/20240512154755id_/https://arxiv.org/list/cs/new)回放，分别比对 Friday 10 May 原榜三栏 300/35/193。DataCite 0 条、OAI 10 条旧身份及 [05-13 下一常规原榜](https://web.archive.org/web/20240513042759id_/https://arxiv.org/list/cs/new)。 | 已检查 | 周末榜内仍为 Friday 的 528 个唯一 ID，近邻标题标点有差异，无新公告。OAI 日期变更与公告日期分开。 |

[同期来源、日期和筛选依据](../_sources/daily-20240513/SOURCE_EVIDENCE.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ChatGLM3 API demo：请求工具声明与本地分流](https://github.com/zai-org/ChatGLM3/pull/1209) | 2024-05-12 | 请求声明的工具与进程控制的自定义示例调度分流，改变客户端可依赖的接口。1+2+1=4 | 深入完成 | 仅报告 · 公开 demo 的局部兼容与校验责任 |

## 4. 证据与知识整合

### [ChatGLM3 API demo：请求工具声明与本地分流](https://github.com/zai-org/ChatGLM3/pull/1209)

原 fork 的公开 `bd653d26` 在 UTC 05-12 01:43:10，原上游 #1209 在 01:46:08 开启，随后的 `35253562`/ `62323833` 在同窗迭代并于 03:56:33 合入。精确 patch 的 `openai_api_demo/api_server.py` 改动覆盖请求参数建成、工具声明选择和带调用提案的返回路径。此前由请求的 `agent` 标志选择默认工具列表。现在先用请求附带的定义，未附带时由开启本地示例的进程选用自定义表。请求明确提供工具时，非流式可返回结构化调用提议，流式在解析成功的路径加入空的 function observation 后继续生成。#1210 同窗把 `AGENT_CONTROLLER` 变成默认关闭的进程环境配置。精确 `0885e8b` 的流式路径只在有请求工具的情况下为 `function_call` 赋解析值，后面计划给自定义表的分支又要求没有请求工具。这个静态分支在同次请求不可达，开启进程配置不建立本地执行。#1212 本窗新增仅是配置字符串的说明。三层职责沿用[Ch78 的模型提案和可信执行](../../../../books/part-07-agent/78-tool-calling.md#模型输出只是-proposal)。

## 5. 缺口与下一步

**本窗终态保留项。** 以下历史可见性和用户暂停范围不用于正面证据、Books 或无遗漏断言。

- OpenAI [Research](https://openai.com/research/)及 Anthropic [Research](https://www.anthropic.com/research) 的日级历史页不完整，近邻新闻与有效原发布只覆盖具名项目。如取得 05-12 的可翻页同期目录、时间确切的官宣或正文，定点回到各自 §2，不重读现行发布。
- [Google Research](https://research.google/pubs/?category=2024)及 [Meta FAIR](https://ai.meta.com/research/) 的可见条目只代表查到的年度或精选目录。缺目标日的完整正文入口与原发布时间，接受同期目录、具名作者原稿或可核进一步出版轻量原件，只开相关公式/版本。
- [Moonshot](https://platform.kimi.com/blog)、[智谱研究](https://www.zhipuai.cn/zh/research)、[Seed](https://seed.bytedance.com/en/public_papers)、[百度文心](https://ernie.baidu.com/blog/zh/)、[MiniMax](https://www.minimaxi.com/blog)缺 05-12 可核原始研究档或有效翻页。已查仓库、changelog、样例和残缺接口只支持可见片段。可接受当日报道原件、带完整分页与日期字段的首方数据、或明确指明可查技术稿。
- 腾讯混元整源和已识别同身份保持暂停。具名 OpenReview 已知停止范围保持。按用户授权和官方正常可达条件定点重开。

窗外：Qwen-Max-0428 技术说明为 05-11；[Qwen #394](https://github.com/QwenLM/Qwen3/pull/394) 的初始公开为北京时间 05-10，主分支合并为 05-11。GPT-4o Spring Update 美国日历 05-13 属本窗之后；各方后到模型或工件时间交给对应报告。

## 6. 复核

复核者：/root（非本报告作者）

结论：通过

独立复核 14 个每日源的本日范围、arXiv 窗口原榜三栏与周一正控、目标零注册及 OAI 元数据的限度。复核唯一候选的原始公开事件、合入版本和最终代码路径：请求工具非空是流式提案完成解析的前置条件，而本地示例调用分支要求无请求工具。本日证据支持局部接口及静态边界。复核 Meta #502 和 Qwen #394 的代表性排除以及日期，未将旧日原榜当本日逐项队列。Books 无改动，V3、两份 Markdown 的相对链接及 Git 空白检查通过。
