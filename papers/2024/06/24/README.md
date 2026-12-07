# Daily Research — 2024-06-24

**规范：** V3
**窗口：** 2024-06-23 ～ 2024-06-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T11:54:25+08:00

## 1. 结论

按本窗可证来源筛选后没有候选。三份同期 arXiv 原榜是 06-21 的同一 Friday 公告，后一公告属新窗。Qwen 可见差异只改 issue 自动关闭的标签例外，未改变模型或系统接口。Apple 与 OpenAI 合作、Anthropic Sonnet 3.5、Meta RAFT 等可见记录都只有先前公开角色，本窗未取得实际技术差额。本窗没有触发 Books 写入的候选，已通过独立复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [窗内 News](https://web.archive.org/web/20240622215159id_/https://openai.com/news/)、[Research 前档](https://web.archive.org/web/20240622041632id_/https://openai.com/research/)与[后档](https://web.archive.org/web/20240623164748id_/https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml)、API 历史及 Python 文件。 | 受阻 | 回放保公告可见视窗，当前博客归档未恢复同期全日 Research。包无本窗新版本首文件。 |
| SRC-ANTHROPIC | [News 前档](https://web.archive.org/web/20240622134810id_/https://www.anthropic.com/news)与[后档](https://web.archive.org/web/20240624230441id_/https://www.anthropic.com/news)、[Research](https://www.anthropic.com/research)、官方 API 日历及 Python 首文件。 | 受阻 | Sonnet 3.5 为在前的独立技术发布，本窗没有包首发。未取同期完整研究目录。 |
| SRC-GOOGLE-AI | [六月博客](https://research.google/blog/2024/06/)、[DeepMind 论文 p4](https://deepmind.google/research/publications/page/4/)与博客 p9–11、Gemini/Vertex 日历和现有仓库版本。 | 受阻 | 已查可读日期夹窗，旧整日目录及其可绑定发布时间的增量没恢复。已停止的具名 Google OpenReview 身份未访问。 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/)、[六月 Engineering](https://engineering.fb.com/2024/06/)、Llama3/Cookbook main、公开 [RAFT PR](https://github.com/meta-llama/llama-cookbook/pull/569)。 | 受阻 | Cookbook main 对象只有后一日，RAFT 公共改动在前日。旧 raft 分支页没有可复查完整列表，FAIR 历史目录无整日。 |
| SRC-QWEN | [p7 近界](https://qwenlm.github.io/page/7/)、Qwen2 历史 main 和 Qwen-VL master 日界，[3ce19eefbe 补丁](https://github.com/QwenLM/Qwen3/commit/3ce19eefbe.patch)。 | 已检查 | 唯一到窗对象的差分是 inactive issue 例外，不构成技术候选。 |
| SRC-DEEPSEEK | [机构页](https://www.deepseek.com/)、[API](https://api-docs.deepseek.com/updates/)、V2/LLM/Coder V2 可读 main 及 V2 模型公开历史。 | 受阻 | 三分支查询未见本窗工件，API 日志由 06-14 到 06-28。旧全日研究索引缺。 |
| SRC-MOONSHOT | [可见变更日志](https://platform.kimi.com/blog/posts/changelog)与[旧技术博客](https://platform.kimi.com/blog)、Cookbook master 日期页。 | 受阻 | 日志从 05-29 到 06-28，本日无具名产品变更。未获目标研究原切片。 |
| SRC-TENCENT-HUNYUAN | 用户停止全源及已知同身份。 | 受阻 | 未访问。仅在用户明确恢复相关范围或给获准原件时重开。 |
| SRC-ZAI | [研究](https://www.zhipuai.cn/zh/research)、[消息](https://www.zhipuai.cn/zh/news?page=4)、[发布日志](https://docs.z.ai/release-notes/new-released)及 GLM-4、ChatGLM3、CogVLM2、CogVideo 对应分支。 | 受阻 | 未见本窗具名机制更新。GLM-4 下个对象属于下一北京时间日；旧机构研究日切片缺。 |
| SRC-BYTEDANCE-SEED | [论文](https://seed.bytedance.com/en/public_papers)和[Research](https://seed.bytedance.com/en/research)、2024 年两组实际分页及[火山 2024](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)。 | 受阻 | 实得论文 47/52、博客 2/31，已收条目均无本日目录发布日期。残页隔离。 |
| SRC-BAIDU-ERNIE | [2024 六月日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年6月)、[文心](https://ernie.baidu.com/blog/zh/)、ERNIE develop/release/v1.5 与 qianfan、erniebot 首文件。 | 受阻 | 06-20→06-24 日志无本日项，固定分支和包均无本窗首件。缺完整同期技术目录。 |
| SRC-XIAOMI-MIMO | [作者站](https://mimo.xiaomi.com/)和[初代论文](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 该具名研究组的可确定材料始于 2025 年。 |
| SRC-MINIMAX | [中文末页](https://www.minimax.io/api/news?page=9&locale=zh)、[英文末页](https://www.minimax.io/api/news?page=9&locale=en)、p10 和[技术博客](https://www.minimax.io/blog)。 | 受阻 | 两路最早为 2024-10-23 和 2025-02-09，未恢复目标窗技术原件。 |
| SRC-ARXIV | [06-22T16:04:07Z](https://web.archive.org/web/20240622160407id_/https://arxiv.org/list/cs/new)、[06-23T04:02:59Z](https://web.archive.org/web/20240623040259id_/https://arxiv.org/list/cs/new)、[15:44:17Z](https://web.archive.org/web/20240623154417id_/https://arxiv.org/list/cs/new)和[后一份 Monday](https://web.archive.org/web/20240624040027id_/https://arxiv.org/list/cs/new)，以及注册和日元数据。 | 已检查 | 窗内三个完整正文同一 Friday 794/113/505；Monday 359/52/238 为另一窗。OAI 一份旧题 metadata；当窗 arXiv DOI 注册 0。 |

[原始来源、实际查询和停点](../_sources/daily-20240624/SOURCE_EVIDENCE.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无。窗内原榜没有新批，独立机构和具名差分依 §2 与 §4 判断。

## 4. 证据与知识整合

- [Qwen 的固定版本差分](https://github.com/QwenLM/Qwen3/commit/3ce19eefbe.patch)只在 `.github/workflows/inactive.yml` 中为部分 issue 标签增加例外。虽是可定位的目标日 Git 对象，阅读精确变更已可定为仓库维护，日期本身不产生新训练或推理证据。其余目标分支无可确认的本窗新工件。
- [RAFT 原 PR](https://github.com/meta-llama/llama-cookbook/pull/569)沿用[前一日报](../23/README.md)核过的有效证据和最终主线合入界。当前可证的新日期分组没有新的分支内容，旧公开事件不再入选。
- [OAI 日档](https://oaipmh.arxiv.org/oai?verb=ListRecords&set=cs&metadataPrefix=arXiv&from=2024-06-23&until=2024-06-23)实际返回一个已存在的 `2311.02485` 不确定性综述身份，当前日期只用于元数据更新。旧原榜材料由对应日期独立处理。本窗无据此补写 Books 的独立命题。

## 5. 缺口与下一步

- 本窗终态保留项。现可用的历史专题页、Seed 分页差额、MiniMax 迁移后日期下界和各馆旧研究索引不足见 §2。缺失项不用于正面证据、Books 或无遗漏断言。若取得原日期日切、带确切日期的具名首发原件或作者发布证明，仅重开相关范围。
- 腾讯混元整源及已停止的具名 OpenReview 身份维持原授权。后窗的 Monday 公告是独立日期，按实际原榜处理。

## 6. 复核

复核者：/root/weekly_projects（独立于日报作者）
结论：通过

- 核对 61 个 CDX 同摘要记录以及窗口首、中、末的三份完整 HTML。实际三份同 SHA、三栏同 Friday 794/113/505；后一 Monday 359/52/238 与发布日程一致，归下一窗口。独立复算 DataCite 零项，OAI 只有 `2311.02485` 旧综述的一次元数据更新。前日广榜没有在本窗逐项重评。
- 逐项核登记日源的可证边界，按源码、历史目录、包及原榜更新抽查九项：Qwen `3ce19eefbe` 仅增加两个 issue 标签例外，RAFT #569 的前日公开与七月主线合入，OpenAI News 的旧 Apple 主题，以及五个 PyPI 的当窗首文件和上述 OAI 旧题。Anthropic Sonnet 3.5 按既有原公告日归档。原 OpenAI 研究档按真实前后时钟处理，未取得的旧目录和用户停止项在 §5 隔离。无采用项或 Books 写入。V3、Markdown、本地链接与工作树、暂存区空白检查通过。
