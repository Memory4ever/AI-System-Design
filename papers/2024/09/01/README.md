# Daily Research — 2024-09-01

**规范：** V3
**窗口：** 2024-08-31 ～ 2024-08-31
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T17:32:04+08:00

## 1. 结论

按 2024 年当时有效的规则，本窗没有 arXiv 常规公告。Gemini 1.5 Flash 新增 schema 配置入口，纳入 1 项报告记录。MiniMax 在上海伙伴日发布视频和音乐产品，并更新语音产品。百度当日发布数据安全方案的获奖说明。Books 整合 0 项。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 读取 [Research](https://openai.com/research/) 与同期 [08-26 Research](https://web.archive.org/web/20240826110517id_/https://openai.com/research/)、[09-04 News](https://web.archive.org/web/20240904070807id_/https://openai.com/news/) 的精选页。[API Changelog](https://developers.openai.com/api/docs/changelog)的 08-29 Assistants 条目与 09-12 o1 条目夹窗。[openai-python 1.43.0](https://github.com/openai/openai-python/releases/tag/v1.43.0) 的 #1681 发布于 08-29T18:00:39Z，即 08-30 BJT。 | 已检查 | 结果观测和排序配置是窗前事件，只签所见官方精选及 API 段。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)配合[原 News 日期段](https://www.anthropic.com/news?subjects=alignment)和[09-05 同期新闻回放](https://web.archive.org/web/20240905025012id_/https://www.anthropic.com/news)，08-27 Artifacts 与 09-03 Salesforce、09-04 Enterprise 夹窗。 | 已检查 | 限官方可见历史段。 |
| SRC-GOOGLE-AI | [DeepMind 发表目录第 4 页](https://deepmind.google/research/publications/page/4/) 08-21 Vizier 到 09-07 Causal Multibaker；[官方 Blog 第 9 页](https://deepmind.google/blog/page/9/) 有邻接历史技术条目。[Google Research 原站 2024 年筛](https://research.google/pubs/?category=2024)勾选有效，共 730 项、49 页。抽读第 1～5 页的 75 张卡及语言模型定点检索，卡片给刊会年份而不提供一方日级公开日期。核实 [Gemini API 发布日志](https://aistudio.google.com/docs/changelog#08-30-24)及产品负责人当窗公告。 | 受阻 | Gemini API 单项已核实并关闭；独立的 Google Research 目录仍停在日级日期缺口。 |
| SRC-META-AI | [Meta Research](https://ai.meta.com/research/)及[09-01 同期回放](https://web.archive.org/web/20240901044154id_/https://ai.meta.com/research/)是科研精选。[官方 Blog 第 10 页](https://ai.meta.com/blog/?page=10)可见 08-28 Infosys、08-29 下载统计到 09-18 Together。同期精选所链[完整发表目录](https://ai.meta.com/research/publications/)本次返回内容不可用。 | 受阻 | 博客夹窗，独立科研目录仍缺当日原段。 |
| SRC-QWEN | [官方目录第 6 页](https://qwenlm.github.io/page/6/) 的 08-09 Qwen2-Audio、08-29 Qwen2-VL 与 09-19 Qwen2.5 条目夹窗。[Qwen2-VL 原正文](https://qwenlm.github.io/blog/qwen2-vl/)的机器日期为 08-29 +08:00。 | 已检查 | 本窗原目录未列相关事件，不扩至全年。 |
| SRC-DEEPSEEK | [官方 API 变更记录](https://api-docs.deepseek.com/updates/) 可见 08-02 Context Cache 与 09-05 V2.5 的邻接；定点查询 V2、Coder V2 默认分支的窗口记录。 | 已检查 | 仅该官方时间段和指定分支，不覆盖后来不可见的全部历史。 |
| SRC-MOONSHOT | [原发布日志](https://platform.kimi.com/blog/posts/changelog)从 08-28 到 09-30，[官方 Blog](https://platform.kimi.com/blog) 的技术条目在 08-07 与 09-02 之间夹本窗。 | 已检查 | 仅实际可恢复的入口。 |
| SRC-TENCENT-HUNYUAN | 沿用户已设的全源停止，仅记录来源状态。 | 受阻 | 仅用户明确恢复后的正常入口可以定点重开。 |
| SRC-ZAI | [研究入口](https://www.zhipuai.cn/zh/research)的[第 2 页](https://www.zhipuai.cn/zh/research?page=2)到实际终点，最早仅 2025-12-07。原 [08-29 KDD 活动](https://bigmodel.ai/aigc-kdd24/)和 [CogVideo 原仓](https://github.com/THUDM/CogVideo)的 08-27 5B、09-19 I2V 均为窗外，CogVideo 与 GLM-4 的目标日代码提交定点查询未见新项。 | 受阻 | 旧官网回放只有应用壳，2024 历史研究目录尚缺当窗原段。 |
| SRC-BYTEDANCE-SEED | [官方 Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)及[2024 年原接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)。按官网客户端 `x-tt-locale: US` 读页标 0、20、40，实际条目 19、18、10，最近可见 07-29 到 09-03。中英文 Blog 2024 只列 10-11、12-12，下一页无条目。 | 受阻 | 论文数组实有 47 与总数 52，不能将 5 条差额记为已查；Blog 计数差亦保留。 |
| SRC-BAIDU-ERNIE | [ERNIE 博客](https://ernie.baidu.com/blog/zh/)仅当前 7 条，[官方 Releases](https://github.com/PaddlePaddle/ERNIE/releases)无可用目标清单；[千帆数据安全获奖原公告](https://lipin.baidu.com/article/1887)显示 08-31 01:54:58，未披露本日新版本或可归因的评测。 | 受阻 | 2024 ERNIE 原始历史目录缺段，当日奖项原文可分开使用。 |
| SRC-XIAOMI-MIMO | [MiMo 官方组织](https://github.com/XiaomiMiMo)登记于 2025-04-19，首个 MiMo 仓库和技术报告均晚于本窗。 | 不适用 | 2024-08-31 没有这一研究入口。 |
| SRC-MINIMAX | News 读到[英文](https://www.minimax.io/api/news?page=9&locale=en)、[中文](https://www.minimax.cn/api/news?page=9&locale=zh)第 9 页终点，英文尾为 2025-02-10 BJT，中文尾为 2024-10-23 BJT，第 10 页均无记录。对 2024 保留子段定点核[伙伴日](https://www.minimax.io/news/3-billion-interactions)、[Video-01](https://www.minimax.io/news/video-01)、[Music-01](https://www.minimax.io/news/music-01)、[Speech-01](https://www.minimax.io/news/speech-01)和[视频 API](https://www.minimax.io/news/video-generation-api)。 | 受阻 | 当天发布角色已核，旧新闻目录及带后到功能的 API 正文无法绑定当日。详见 §5。 |
| SRC-ARXIV | 核[历史日程、同期三栏和 DataCite 正控](../_sources/daily-20240901/ARXIV_SOURCE.md)。本窗没有常规 New、Cross、Replacement 公告。 | 已检查 | DOI 登记不涵盖非 arXiv 发布或异步管理事件。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Gemini 1.5 Flash 支持按配置传入 JSON schema](https://aistudio.google.com/docs/changelog#08-30-24) | 2024-08-31 | 原来依赖提示词或仅要求 JSON 格式的 Flash 调用，新增 model configuration 的 schema 输入，客户端可以按字段形状声明输出契约。1 + 2 + 1 = 4 | 已关闭 | 仅报告 |

## 4. 证据与知识整合

### [Gemini 1.5 Flash 支持按配置传入 JSON schema](https://aistudio.google.com/docs/changelog#08-30-24)

API 日志原列 08-30。发布负责人[原帖](https://x.com/OfficialLoganK/status/1829678117054792160)称 API 与 AI Studio 已开放，原页 `article:published_time` 为 2024-08-31T00:30:31Z，对应北京时间 08-31、美国太平洋夏令时 08-30。[平台原 oEmbed](https://publish.x.com/oembed?url=https%3A%2F%2Ftwitter.com%2FOfficialLoganK%2Fstatus%2F1829678117054792160)同样标 08-31。该时间是公告时间，实际功能启用时刻未披露。原 oEmbed 为 HTTP 200、958 字节，SHA-256 为 `93f48405b1cf6279833816ae64c8afb5e4000d1d4b352d9508f5918e45472100`。

[09-03 官方详解](https://developers.googleblog.com/en/mastering-controlled-generation-with-gemini-15-schema-adherence/)说明此前 1.5 Pro 已提供受控生成。Flash 的当窗增量是把响应 schema 带入这个型号的接口。09-03 另述的 enum、函数调用 `ANY` 和 Vertex 范围保留原日期。API 公告没有给出 Flash 内部实现、完整 schema 覆盖、内容正确率或可独立归因的性能测量。仅报告型号与接口变化。现有 [`AGENT-PROMPT` Ch74](../../../../books/part-07-agent/74-prompt.md#instructionexample-与-schema)已论证 Schema 约束与业务验收的边界，[`MODEL-SAMPLING` Ch20](../../../../books/part-02-model/20-sampling.md#约束输出合法前缀完整序列与内容正确)已比较提示格式、解码约束和内容正确。这次接口发布未增加需要写入的设计机制。

- **MiniMax 伙伴日。** [08-31 发布](https://www.minimax.io/news/3-billion-interactions)与 [09-02 中文活动纪要](https://www.minimax.cn/news/minimax%E5%A4%A7%E6%A8%A1%E5%9E%8B%E6%AF%8F%E6%97%A5%E4%B8%8E%E4%B8%96%E7%95%8C%E7%9A%8430%E4%BA%BF%E6%AC%A1%E4%BA%A4%E4%BA%92-3)共同支持当日 Video-01 的产品发布、Music-01 的发布和 Speech-01 更新。模型稿不披露可独立归因的训练或推理机制。音乐产品的参考音、歌词与联合输出以及语音的训练术语与降时延宣传均未给完整配置和对照，`abab7` 在活动上是预告。没达到研究候选准入条件。
- **千帆数据安全方案。** [08-31 厂方原公告](https://lipin.baidu.com/article/1887)列出按环境、数据、程序清单限定使用权限及透明加密的部署描述。公告是既有方案获奖，未给可信身份绑定、故障条件或隔离成本的独立比较，也未见当日新版本依据。不能从方案叙述批准防护结论，Ch72 不以此改写。
- **窗外机构变更。** OpenAI File Search 的结果观测和排序配置在 08-29 官方日志已有披露，v1.43.0 的 `include` 工件发于 08-30 BJT。Qwen2-VL 的作者正文是 08-29。两项只作邻接对照，未进入本日报。
- **Vertex 评测服务。** [Vertex 正式发布说明](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)标 08-30 GA，条目只确认已存在服务的发布阶段变化。本次未发现新度量协议或技术差分，按贡献关闭。

## 5. 缺口与下一步

本窗的终态保留项如下。受限内容不用于正面证据、Books、无遗漏断言或性能与安全保证。

- **MiniMax Video-01 API。** 08-31 伙伴日与 09-02 活动纪要支持产品发布和开放平台通道。现在可读的 [API 正文](https://www.minimax.io/news/video-generation-api)同时含任务 ID、文件 ID 和有效期从 URL 生成起计时的下载链接，还列有图生视频。[10-10 厂方复述](https://www.minimax.cn/news/%E9%81%8D%E5%B8%83180%E4%B8%AA%E5%9C%B0%E5%8C%BA%E7%9A%84%E6%B5%B7%E8%9E%BAai%E5%88%9B%E4%BD%9C%E8%80%85%E7%8E%A9%E8%BD%ACminimax%E8%A7%86%E9%A2%91%E6%A8%A1%E5%9E%8B)明确把图生视频列作后续新增。[旧开发文档 10-07 回放](https://web.archive.org/web/20241007095226id_/https://platform.minimaxi.com/document/video_generation?key=66d1439376e52fcee2853049)为 HTTP 200，但正文数据为空。[09-10 旧新闻回放](https://web.archive.org/web/20240910161904id_/https://www.minimaxi.com/news)同样只存应用壳。只有具明确日期且对应同版的官方正文、开放平台变更说明或当时可核的开发文档出现时，才重开该 API 事件。
- **历史目录。** Google Research、Meta 与智谱的当窗原研究记录未恢复，年级引文、精选或后到的年份段不足以确定首公开日。Seed 2024 论文页数组与总数差 5，博客两种语言仅见 10-11 和 12-12，分页不再给正文。ERNIE 当前博客和 Releases 未提供当窗存档，MiniMax 新闻分页在到达 2024-08-31 前终止。只在可核的当日官方目录、同一身份的具日原文或正式发布记录到达时定点重开对应范围。
- **用户停止。** 腾讯混元全源及已识别同身份保留中止，仅在用户明确恢复且原入口正常可读时定点重开。

## 6. 复核

复核者：`/root/week_acceptance`（非作者）

结论：通过

核对 14 个固定每日来源的实际入口和停点。6 个已检查，7 个受阻，1 个不适用。复算 2024 年 arXiv 日程、四份回放内页日期和 DOI 正控。审阅唯一候选的公告元数据、原响应哈希、4 分关闭及仅报告判断。核实 Ch74、Ch20 现有论点和本次 Books 整合为 0。

分层复查 12 个排除或邻接样本，涵盖 MiniMax 三项产品与 `abab7` 预告、千帆安全奖、Vertex Eval GA、OpenAI File Search、Qwen2-VL、CogVideoX 的 5B 与 I2V 两次发布、Anthropic Artifacts 与 Meta 下载回顾。复核收窄了 MiniMax API 的当窗证据范围和 Flash 对应的产品渠道，并核对了 Google Research 的年级索引与 Seed 的计数差。未遍历 Google 年度剩余页、周级来源或已停来源。§5 保留项有明确重开条件，本窗无剩余可执行工作。

V3 报告校验、42 项窗口测试、Markdown 内链及工作区与暂存区的 `git diff --check` 通过。
