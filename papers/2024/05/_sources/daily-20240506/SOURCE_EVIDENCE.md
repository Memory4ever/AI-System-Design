# 2024-05-05 BJT｜源窗口与停止

## arXiv 公告与日期证据

北京时间 2024-05-05 自然日对应 UTC 2024-05-04 16:00 至 2024-05-05 16:00（右端不含），即当时的 EDT 周六 12:00 至周日 12:00。[当时适用的官方 schedule](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) 的周四晚批次之后，到周日晚 20:00 才恢复 New、Cross、Replacement 与撤回通知的常规公告。周日晚对应 2024-05-06 00:00 UTC、08:00 BJT。这个计划点与当时实际回放相互验证。

[目标 UTC 范围 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20240504160000&to=20240505155959&output=json&filter=statuscode%3A200) 有 94 个抓取记录、三个存档 digest。下载 05-04T16:04:02Z、16:18:09Z、18:59:18Z、05-05T09:34:07Z、15:48:31Z 五个身份，三个 digest 均实际取页，所有页内栏目标题都是 “Fri, 3 May 24”。

- [目标窗第一个原存档](https://web.archive.org/web/20240504160402id_/https://arxiv.org/list/cs/new) 与 [中段同字节](https://web.archive.org/web/20240505093407id_/https://arxiv.org/list/cs/new) 各 1,417,750 B，SHA256 1bb2161829737e19fc9604b3156729c87c2eade8c20162289b3579dc335df8d5。
- [18:59Z 原存档](https://web.archive.org/web/20240504185918id_/https://arxiv.org/list/cs/new) 与 [目标窗末段](https://web.archive.org/web/20240505154831id_/https://arxiv.org/list/cs/new) 各 1,417,749 B，SHA256 5261980ace70845ec576003c4876bcc1a43c2e6f0c4dd2266378ec7ecf06a2c9。末段实际 #1–710：414 New / 59 Cross / 237 Replacement，全部由原页标到周五。
- [后续原存档](https://web.archive.org/web/20240506110224id_/https://arxiv.org/list/cs/new) HTTP 200，1,138,955 B，SHA256 1e2c6e6d86e54094013760e3f77111f480291b574da7bdf1491f55885a9bdf8c，三个栏目已经切到 “Mon, 6 May 24”。只读日期标签作为区间右界。
- [DataCite 日内 arxiv.content](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-05-04T16%3A00%3A00Z+TO+2024-05-05T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000) 第一、二页 total 0。[OAI cs](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2024-05-05&until=2024-05-05&set=cs) 返回 noRecordsMatch。两个辅证不替代旧榜及规则，也不证明 arXiv 外没有独立首发。

没有当窗 arXiv 公告批次，cs.CL/LG/DC/AI 等主题集的当日公告候选因此为空。周五原榜仅校验日期和停止位置，未进入今天筛选。对官方机构当天路径另行检查。

## 机构定点事实

- OpenAI [新闻 RSS](https://openai.com/news/rss.xml) 的相邻记录为 05-01 与 05-06（后者 Stack Overflow API Partnership），与 [日期窗内的原新闻快照](https://web.archive.org/web/20240504185956id_/https://openai.com/news) 的可见角色分别记录。RSS 回填的老日期作路由。SDK [PyPI 1.25.2](https://pypi.org/project/openai/1.25.2/) first wheel 2024-05-05T20:01:05.333244Z 即 05-06 04:01:05 BJT。[精确差分](https://github.com/openai/openai-python/compare/v1.25.1...v1.25.2) 的版本 commit 21:00 +0100，同为次日 BJT，README 超时时间例子由 5 * 1000 修正为 5.0，未见客户端代码或模型变化。
- Anthropic [原 News](https://web.archive.org/web/20240501095149id_/https://www.anthropic.com/news)、[Team/iOS 原文](https://www.anthropic.com/news/team-plan-and-ios)、[API Release Notes](https://platform.claude.com/docs/en/release-notes/overview) 的 May 段和 [Python 分发](https://pypi.org/pypi/anthropic/json) 分开。Team/iOS 是前日组已复核的 BJT 05-01 身份，当前 SDK 日内遍历版本文件上传字段 0。
- Google DeepMind [Blog p9](https://deepmind.google/blog/page/9/) 实时间范围约 2024-01 至 09。May 早项 [ICLR 2024 汇总](https://deepmind.google/blog/google-deepmind-at-iclr-2024/) 公布字段为 05-03，会议活动不是此日首次论文证据。Google Research 现刊历史入口与可见 GP 分开；Vertex 04-18→05-14、Gemini API 04-09→05-10 日期未发现目标日服务行为公告。
- Meta [Blog Wayback CDX](https://web.archive.org/cdx/search/cdx?url=ai.meta.com/blog/&from=20240504&to=20240510&output=json&collapse=digest) 有 05-04 12:11:53Z、05-09 00:21:21Z 两个闭合方向。前者正文在日期角色核对时已有原件（本次同 URI 再取报 transport timeout），可见 Llama 3 与非目标日研究、OpenDAC。05-09 按原 URI 正常恢复 HTTP 200。归档原响应 32,530 B（gzip，SHA256 ef2443778cf01f803b39816f14e03939dfb7109f4e0c9f5d2effe93d90e94018）、解码 155,012 B，正式目录实际可见 05-02、05-07、05-08；与前份 05-02 可见条目夹住本窗。当前 [Engineering May 2024](https://engineering.fb.com/2024/05/) 仅核同月 visible directory，不能为只有日期的未见页面作证。Llama3 与 Recipes 的默认分支在正常配额恢复后日内均 0。
- Qwen [p7](https://qwenlm.github.io/page/7/) 列 04-25 Qwen1.5-110B、05-11 Qwen1.5-Max / Qwen-Agent 等两侧记录；[p8](https://qwenlm.github.io/page/8/) 继续下至 2024-01。Qwen1.5 与 Qwen-VL 历史 main/master 日期查询均恢复为 0。
- DeepSeek-V2 [原作者 README](https://github.com/deepseek-ai/DeepSeek-V2#2-news) 说 05-06 release。[HF 模型对象](https://huggingface.co/deepseek-ai/DeepSeek-V2) 的 createdAt=2024-04-22T07:53:46Z 只证明模型对象已建，不能据此前移权重公开。[arXiv v1](https://arxiv.org/abs/2405.04434v1) 是 05-07 15:56:43Z 提交的论文角色。三个字段分别核。
- Kimi [作者 Changelog](https://platform.kimi.com/blog/posts/changelog) 2024-04-30 Tool Calling 到 05-29 Blog 空间，两项之间无另日日条。官网当前页不能支持全早历史；Cookbook 和官网 repo 的当窗 API 经正常恢复后均 0。无具名待审技术项。
- Z.ai 的 [Research](https://www.zhipuai.cn/zh/research) 当前目录和 [官方 Release notes](https://docs.z.ai/release-notes/new-released) 早段不能覆盖本日；最近的 Research 原档索引是 2026 年。ChatGLM3/CogVideo/GLM-4 目标窗公开 GitHub 主线查询正常恢复后为 0。尚无当窗候选身份且不扩其他来源范围。
- Seed [2024 技术目录](https://seed.bytedance.com/en/public_papers) API paper token0/20/40/60 分别 19/18/10/0，blog token0/20 为 2/0。两类实际 47/自报 52 与 2/自报 31，空页不证明缺余量日期或条目不存在。五月的最近项目日期 05-02 StoryDiffusion 与 05-23 左右论文标签，两侧之间无当日目录目标。作者项目跨日已仅用于厘清已知同族，不把列表日期冒充正文。
- Baidu [文心 2024-05 原历史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 中最早可见五月日条为 05-06 Python SDK 增已知模型消费，与下一日新增 Model API 区分。ERNIE repo 的 release/v1.5 日内查询恢复为 0。
- MiMo [作者 v1](https://arxiv.org/abs/2505.07608v1) 2025-05-12，当前独立登记的模型研究源在目标期尚未成立。MiniMax 英文/中文 News API page8/9/10 6/5/0，底分别 2025-02 与 2024-10，Agent Tech Blog 是更晚的独立文档。没有把这些目录当成 2024-05 的同期完整记录。

## 外部访问边界

此前 GitHub core API HTTP 403、x-ratelimit-remaining=0 与 reset=1796245467。正常重置时刻为 2026-12-03 05:04:27 BJT，随后在相同访问路径以相同日期窗验证。下列 13 个请求实际各返回 HTTP 200、正文空数组，原正文共同 SHA256 `2ba33ca0557f1bb5b7ba88d67f9d0093c7185a36ec51fe2b7bd9372d3e001d6d`。窗口 UTC 05-04 16:00:00 到 05-05 15:59:59，结果仅指各指定仓库分支日期筛选。

| 查询渠道 | 原入口 |
| --- | --- |
| llama3 | [日期 API](https://api.github.com/repos/meta-llama/llama3/commits?since=2024-05-04T16%3A00%3A00Z&until=2024-05-05T15%3A59%3A59Z&per_page=100&sha=main) |
| qwen_actual | [日期 API](https://api.github.com/repositories/752925682/commits?since=2024-05-04T16%3A00%3A00Z&until=2024-05-05T15%3A59%3A59Z&per_page=100&sha=main) |
| meta_recipes_actual | [日期 API](https://api.github.com/repositories/667297720/commits?since=2024-05-04T16%3A00%3A00Z&until=2024-05-05T15%3A59%3A59Z&per_page=100&sha=main) |
| ds_coder | [日期 API](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder/commits?since=2024-05-04T16%3A00%3A00Z&until=2024-05-05T15%3A59%3A59Z&per_page=100&sha=main) |
| qv | [日期 API](https://api.github.com/repos/QwenLM/Qwen-VL/commits?since=2024-05-04T16%3A00%3A00Z&until=2024-05-05T15%3A59%3A59Z&per_page=100&sha=master) |
| ds_moe | [日期 API](https://api.github.com/repos/deepseek-ai/DeepSeek-MoE/commits?since=2024-05-04T16%3A00%3A00Z&until=2024-05-05T15%3A59%3A59Z&per_page=100&sha=main) |
| ds_v2_history | [日期 API](https://api.github.com/repos/deepseek-ai/DeepSeek-V2/commits?since=2024-05-04T16%3A00%3A00Z&until=2024-05-05T15%3A59%3A59Z&per_page=100&sha=main) |
| moonshot_commits | [日期 API](https://api.github.com/repos/MoonshotAI/MoonshotAI-Cookbook/commits?since=2024-05-04T16%3A00%3A00Z&until=2024-05-05T15%3A59%3A59Z&per_page=100&sha=master) |
| cog | [日期 API](https://api.github.com/repos/zai-org/CogVideo/commits?since=2024-05-04T16%3A00%3A00Z&until=2024-05-05T15%3A59%3A59Z&per_page=100&sha=main) |
| moonshot_web_commits | [日期 API](https://api.github.com/repos/MoonshotAI/moonshotai.github.io/commits?since=2024-05-04T16%3A00%3A00Z&until=2024-05-05T15%3A59%3A59Z&per_page=100&sha=master) |
| ernie | [日期 API](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2024-05-04T16%3A00%3A00Z&until=2024-05-05T15%3A59%3A59Z&per_page=100&sha=release%2Fv1.5) |
| glm | [日期 API](https://api.github.com/repos/zai-org/GLM-4/commits?since=2024-05-04T16%3A00%3A00Z&until=2024-05-05T15%3A59%3A59Z&per_page=100&sha=main) |
| zai_ch3 | [日期 API](https://api.github.com/repositories/710159073/commits?since=2024-05-04T16%3A00%3A00Z&until=2024-05-05T15%3A59%3A59Z&per_page=100&sha=main) |

Hunyuan 按用户整源停止，无请求。实际未触发会议、持久化运行时发布或其他按需来源。Seed、MiniMax、Z.ai 未复原的早档范围见主文 §5，零候选只覆盖本窗可裁定材料。
