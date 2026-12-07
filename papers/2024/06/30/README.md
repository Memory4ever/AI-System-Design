# Daily Research — 2024-06-30

**规范：** V3
**窗口：** 2024-06-29 ～ 2024-06-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T12:18:21+08:00

## 1. 结论

- 本日没有新 arXiv CS 常规公告。窗口内三次原榜分别覆盖开窗、白天和关窗前，仍是同一份 Friday 06-28 公告的 365 New、56 Cross、249 Replacement。三个栏位共 670 个独立身份，均属原公告日。本日窗口的 DataCite 登记为 0，UTC 06-29 的 CS OAI 同样没有当日记录。
- Meta Cookbook 和 GLM-4 在本窗有可核的合入与维护。两项有实际兼容差额的 PR 分别在北京时间 06-28 和 06-26 已公开，06-29 是同差额入主线。目录调整、样例迁移和链接修正另行关闭。固定来源及具名补检内没有准入家族，Books 按合同判断后无写入。历史来源限制和重开条件见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[News RSS](https://openai.com/news/rss.xml)、[API 日志](https://developers.openai.com/api/docs/changelog)、[Python 分发](https://pypi.org/pypi/openai/json)按本窗 | 受阻 | RSS 解析 1,440 条带日期记录，本窗 0。Python SDK 首包 0。缺本日 2024 Research 完整原目录。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、[API 日志](https://platform.claude.com/docs/en/release-notes/overview)、[Python 分发](https://pypi.org/pypi/anthropic/json)及同期回放定位 | 受阻 | SDK 首包 0。可见日志无本窗技术条，[06-28 左侧 News 原档](https://web.archive.org/web/20240628002042id_/https://www.anthropic.com/news) 已可见 Sonnet 3.5 与 06-25 的 Projects。目标日完整历史研究列表未取到。 |
| SRC-GOOGLE-AI | [DeepMind Publications p4](https://deepmind.google/research/publications/page/4/)、[Blog p9](https://deepmind.google/blog/page/9/)、[Google Research 2024 目录](https://research.google/pubs/?category=2024)与[六月博客](https://research.google/blog/2024/06/)、[Gemini](https://ai.google.dev/gemini-api/docs/changelog)、[Vertex](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes#June_28_2024) | 受阻 | Hex-LLM 的正式服务日期标签为 06-28。详细原稿在 07-26，可见发布入口未证 06-29 新技术角色。Google Research 年度入口未恢复目标日完整发表清单。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[六月 Engineering](https://engineering.fb.com/2024/06/)、[Llama 3](https://github.com/meta-llama/llama3/commits/?since=2024-06-28T16%3A00%3A00Z&until=2024-06-29T15%3A59%3A59Z)、[Cookbook](https://github.com/meta-llama/llama-cookbook/commits/?since=2024-06-28T16%3A00%3A00Z&until=2024-06-29T15%3A59%3A59Z) | 受阻 | Llama 3 主线 0，Cookbook 21 个目标窗对象归入 6 条具名 PR 和其关联维护对象。较早 benchmark 差额与后到主线同族，未找回 06-29 的完整研究目录。 |
| SRC-QWEN | [作者博客 p7](https://qwenlm.github.io/page/7/)、[Qwen1.5 主线](https://github.com/QwenLM/Qwen1.5/commits/?since=2024-06-28T16%3A00%3A00Z&until=2024-06-29T15%3A59%3A59Z)与[视觉仓](https://github.com/QwenLM/Qwen2-VL/commits/?since=2024-06-28T16%3A00%3A00Z&until=2024-06-29T15%3A59%3A59Z) | 已检查 | 两个 Git 日窗 0。Qwen2 技术发布属较早的 06-06，视觉仓目前重定向到后继仓，限可见主线。 |
| SRC-DEEPSEEK | [官方更新](https://api-docs.deepseek.com/zh-cn/updates/#时间2024-06-28)、[V2](https://github.com/deepseek-ai/DeepSeek-V2)、[Coder](https://github.com/deepseek-ai/DeepSeek-Coder)及 [0628 checkpoint 历史](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2-Chat-0628/commits/main) | 受阻 | 两主线精确过滤 0。托管变更标 06-28，具名 HF 仓实际为 07-18，未采用本日新权重。历史 Research 目录不可完整恢复。 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)、[历史变更日志](https://platform.kimi.com/blog/posts/changelog)、[Cookbook](https://github.com/MoonshotAI/MoonshotAI-Cookbook)按窗与回放定位 | 受阻 | 主线 0。相邻 06-28 日志的客服入口、API Key 和早文登记，无新的模型协议。07-01 正式缓存公测在后。本日 2024 技术原目录缺失。 |
| SRC-TENCENT-HUNYUAN | 用户要求整源停止，本轮未访问 | 受阻 | 整源及同身份停止，授权恢复或提供有权处理的原件后才定点核验。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[News p3](https://www.zhipuai.cn/zh/news?page=3)、[官方版本](https://docs.z.ai/release-notes/new-released)、GLM-4／ChatGLM3／CogVLM／CogVLM2 主线 | 受阻 | GLM-4 本窗合入 #242，原差额已在 06-26 公开。同页另见开窗前的 OpenVINO 对象。其余三个主线 0，缺 2024 研究原目录。 |
| SRC-BYTEDANCE-SEED | [研究](https://seed.bytedance.com/en/research)、[2024 论文](https://seed.bytedance.com/en/public_papers)、[火山日志](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)及 2024 年度 API 论文/博客各到空页 | 受阻 | 返回可见论文 47/52、博客 2/31，本窗可见项目 0。缺 5 篇论文和 29 篇博客的目录内容与日期。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[千帆 2024](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)、[ERNIE 主线](https://github.com/PaddlePaddle/ERNIE)、[Bot](https://pypi.org/pypi/erniebot/json)、[Qianfan](https://pypi.org/pypi/qianfan/json) | 受阻 | 千帆 06-28 的 SDK 目录与模型服务属邻日，主线与两份包的本窗首发均 0。研究博客历史入口未恢复。 |
| SRC-XIAOMI-MIMO | [任务组首页](https://mimo.xiaomi.com/)与[首代技术报告](https://arxiv.org/abs/2505.07608v1) | 不适用 | MiMo 家族首见于 2025-05，本窗没有已存在的该源。 |
| SRC-MINIMAX | [英文旧分页](https://www.minimax.io/api/news?page=9&locale=en)、[中文旧分页](https://www.minimaxi.com/api/news?page=9&locale=zh)、[组织](https://github.com/MiniMax-AI)、[Agent 技术博客](https://agent.minimax.io/docs/techblog) | 受阻 | 双语 p8 各 6 条、p9 各 5 条且报告结束、p10 都空，早期日期并不连续。缺 06-29 当期可读技术目录。 |
| SRC-ARXIV | [16:02Z 开窗](https://web.archive.org/web/20240628160243id_/https://arxiv.org/list/cs/new)、[10:01Z 窗中](https://web.archive.org/web/20240629100114id_/https://arxiv.org/list/cs/new)、[15:33Z 窗尾](https://web.archive.org/web/20240629153350id_/https://arxiv.org/list/cs/new)及前后控制、DataCite/OAI | 已检查 | 三份原件全部是 Friday 06-28 的 365/56/249。73 条本窗索引同摘要。常规新公告 0，独立登记/OAI 控制支持。 |
| 表外：[BAAI](https://github.com/FlagOpen/FlagEmbedding) | [BGE-Multilingual-Gemma2 工件](https://huggingface.co/api/models/BAAI/bge-multilingual-gemma2)、官方日期日志及确切工件历史 | 已检查 | 07-26 北京日期，非 06-29 当窗。 |
| 表外：[ISCA](https://www.iscaconf.org/isca2024/program/) | 06-29 与 06-30 原活动计划、已知相关推理论文的日程角色 | 已检查 | 当地 06-29 为 tutorial 和 workshop 日。计划页只证会议角色，未找到可定到本窗的同一技术原件或新增结果。 |

[同一日原始查询、版本差分与边界证据](../_sources/daily-20240630/SOURCE_EVIDENCE.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无本日准入材料。

## 4. 证据与知识整合

无。本日观察到的 benchmark 与 GLM 兼容行为已由较早公开的差分定义，本日新增的是同一补丁进入主线。具体文件、同族判断和后到工件见来源附录。示例移动、依赖文件整理与目录调整未改变本书所覆盖的推理、训练或评测机制。

## 5. 缺口与下一步

- 本窗终态保留项。OpenAI、Anthropic、Google Research、Meta、DeepSeek、Moonshot、Z.ai、Baidu 和 MiniMax 已处理可见入口，目标日的完整原技术列表仍不可得。恢复当期有可读正文的原始目录、原始公开稿或确切有日期的官方通告后，重开相关身份及来源行。Seed 年度 API 缺 5 篇论文、29 篇博客，须补有条目身份及公开日期的原分页，才可判断与 06-29 的关联。
- 腾讯混元整源及同身份仍停。已明确要求验证或授权的同身份入口保持停止。以上限制均不用于正面证据、Books 或无遗漏断言。
- 窗外角色按实际归属记录。Cookbook #577 初开归北京时间 06-28，GLM-4 #242 初开归 06-26。本日是同差额合入，未重新入选。DeepSeek 0628 是 06-28 的托管版本名，当前确证的 checkpoint 对象最早 07-18。Hex-LLM 的 07-26 技术材料不作为本日新证据。

## 6. 复核

复核者：/root（独立于本日报作者）

结论：通过

- 独立回读三份窗内原榜与两个边界控制，复算 1,977,186 B 和同一完整 SHA，原公告日为 Friday 06-28，三栏 365/56/249，670 个唯一身份。与目标窗 73 条 CDX 及 DataCite/OAI 前后边界对读。目标窗内旧材料的持续可见性与新的公告分开。
- 逐行核 14 个到期来源与 2 个具名表外补检，核相邻发布日期、实际可得范围和停止授权。对 Meta #577 与 GLM #242 从原 patch、公开服务器时间和早一窗口到本窗 main 时钟重新比对，原有兼容差额只保首次角色，本日合入已记。抽查 Meta #575/#576/#582 与例依赖修订，差额限文件、示例或环境维护。DeepSeek V2-0628 和 BAAI 的实际工件在七月，ISCA 当天日程不提供独立新正文。
- 空候选和无 Books 写入与可证范围一致。已确认 §5 全部隔离，现有覆盖不替代缺失的历史目录。V3、Markdown 内链及工作树与暂存区空白检查通过。
