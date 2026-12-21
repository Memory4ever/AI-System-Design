# Daily Research — 2023-10-22

**规范：** V3
**窗口：** 2023-10-21 ～ 2023-10-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T19:34:00+08:00

## 1. 结论

在本窗已能复核的入口未发现达到贡献门槛的材料。arXiv 当期无排定公告，两个历史捕获都仍显示前一天的同一份 638 条公告，不把这 638 条算成 10 月 21 日项目线索。机构结果独立判断：Anthropic 历史目录两侧同 28 个条目链接；Qwen 主支及五个模型制品历史的可核时间夹窗无本日事件；llama.cpp 有本窗文档提案，但只删过时包装库链接。没有候选进入标准审阅，无 Books 改动，来源停止与代表排除经独立复核。

## 2. 来源覆盖

正文与时钟复查入口见[来源账](../_sources/daily-20231022/DISCOVERY.md)。Qwen、DeepSeek、Moonshot、智谱、ERNIE 的 GitHub REST 同遭 403 限流，发现在公开分支历史成功恢复；只对具体历史切片作判断。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [10-23 Research 旧索引](https://web.archive.org/web/20231023110608id_/https://openai.com/research)和[官方 RSS](https://openai.com/news/rss.xml) 1,481 个日期项；本窗 0，邻项北京时间 10-19／10-25 | 已检查 | 只覆盖实际旧索引和 RSS，不外推私下材料或未保留页面 |
| SRC-ANTHROPIC | [窗前](https://web.archive.org/web/20231020121307id_/https://www.anthropic.com/research)与[窗后](https://web.archive.org/web/20231023072207id_/https://www.anthropic.com/research)旧 Research 两个原件，各有同一组 28 个主题链接；最新可见具名日期为[10-17](https://www.anthropic.com/research/collective-constitutional-ai-aligning-a-language-model-with-public-input) | 已检查 | 只覆盖实际夹窗的目录，不否定临时或未存档页面 |
| SRC-GOOGLE-AI | [Google Research 月档](https://research.google/blog/2023/10/)第 1 页跨 10-25→20→19，[DeepMind 论文 p9](https://deepmind.google/research/publications/page/9/)跨 26→20→18；两切片均无 10-21 卡 | 受阻 | 缺同期 Google Research Publications 等完整目录；定点以历史页或可定日原始技术件恢复 |
| SRC-META-AI | [同窗旧 Research 原件](https://web.archive.org/web/20231020235654id_/https://research.facebook.com/)有 LLaMA、Presto、BoTorch 等六条旧 Featured Publications；另一同窗回放超时，现代 [FAIR Research](https://ai.meta.com/research/)不是历史列表 | 受阻 | 六条精选及导航不闭合当日目录；需同期可枚举目录或具名首方原件 |
| SRC-QWEN | [Qwen main](https://github.com/QwenLM/Qwen/commits/main/?since=2023-10-20&until=2023-10-22)、[Qwen-VL main](https://github.com/QwenLM/Qwen-VL/commits/main/?since=2023-10-20&until=2023-10-22)及五个官方模型主支；#507 提案与合入分属 10-20 和 10-22 | 受阻 | 已核分支、模型制品和具名 PR；需同期官网目录或可定日官方制品补未覆盖的发布口 |
| SRC-DEEPSEEK | [当前入口](https://www.deepseek.com/)与[旧 Coder 主支限窗](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-10-20&until=2023-10-22)，分支组为空 | 受阻 | 缺同期团队 Research 目录或具名首方技术件，代码仓切片不代整站 |
| SRC-MOONSHOT | [当前平台博客](https://platform.kimi.com/blog)和[官方旧站仓主支](https://github.com/MoonshotAI/MoonshotAI.github.io/commits/main/?since=2023-10-20&until=2023-10-22)，旧仓限窗组为空 | 受阻 | 缺同期官网技术索引或可定日原件 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停，未访问 | 受阻 | 仅用户明确恢复后重开，不记零命中 |
| SRC-ZAI | [当前 Research](https://www.zhipuai.cn/zh/research)、[ChatGLM2](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-10-20&until=2023-10-22)和[ChatGLM3](https://github.com/zai-org/ChatGLM3/commits/main/?since=2023-10-20&until=2023-10-22)主支，两个限窗组均空 | 受阻 | 需同期官方目录或可定日技术制品，不用两个仓的空表否定早期团队 |
| SRC-BYTEDANCE-SEED | [US 地区 2023 论文目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=50&page_token=0&order_desc=true) 11/11 条，止于 `has_more=false`；本窗 0，邻日北京时间 10-20／11-18；同口径博客子集空 | 受阻 | 回填目录日期不等原件首次公开，须同期目录或可定日原件补历史缺口 |
| SRC-BAIDU-ERNIE | [当前技术博客](https://ernie.baidu.com/blog/zh/)与[release/v1.5](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-10-20&until=2023-10-22)限窗组为空；[百度 4.0 公告](https://www.prnewswire.com/news-releases/baidu-launches-ernie-4-0-foundation-model-leading-a-new-wave-of-ai-native-applications-301958681.html)明确 10-17 | 受阻 | 需同期技术博客目录或带可核发布日期的模型／工程正文 |
| SRC-XIAOMI-MIMO | [小米集团披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)将正式 MiMo 首款模型定在 2025 年 4 月 | 不适用 | 仅注册 MiMo 来源，不外推小米其他研发 |
| SRC-MINIMAX | 实读[英](https://www.minimax.io/blog)／[中](https://www.minimax.cn/blog)入口和[MiniMax-01 主支](https://github.com/MiniMax-AI/MiniMax-01/commits/main/?since=2023-10-20&until=2023-10-22)限窗组；现代入口未提供同期技术档，分支组为空 | 受阻 | 只在获得该团队同期入口或具名当窗技术件后重开 |
| SRC-ARXIV | [当窗 10-21 回放](https://web.archive.org/web/20231021153836id_/https://arxiv.org/list/cs/new)、[10-22 回放](https://web.archive.org/web/20231022113247id_/https://arxiv.org/list/cs/new)均为 Fri 20，三分区 334/48/256，序列相同；[10-23 回放](https://web.archive.org/web/20231023144756id_/https://arxiv.org/list/cs/new)才呈 Mon 23；核[历史规则](https://github.com/arXiv/arxiv-docs/blob/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)与北京换日 | 已检查 | 确认共用日程的公告空档及榜单未换，不把提交队列当公开，未作全学科补扫 |
| SRC-LLAMA-CPP | [主支窗边历史](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-10-21&until=2023-10-22)触发具名 PR 补检，实见当窗 [#3703](https://github.com/ggml-org/llama.cpp/pull/3703)及补丁只删旧 Node.js 项目链接；server 多路解码、CUDA 编译、特殊 token 校验均无本窗合入 | 已检查 | 不扫普通 PR；具名边界外可另判较早公开和后继合入差额 |
| SRC-TENSORRT-LLM | [主支窗边历史](https://github.com/NVIDIA/TensorRT-LLM/commits/main/?since=2023-10-21&until=2023-10-22)只有北京 10-22 Windows 文档条目，定点复核 post-cutoff | 已检查 | 本触发切片无当窗执行机制变更，不做该仓全历史检索 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无。arXiv 没有本窗公告批；机构与触发源已查范围没有达到本合同长期贡献入口的可核当窗增量。历史覆盖限制不当作空候选的正证。

## 4. 证据与知识整合

无。代表性排除包括只删除包装库链接的 PR、用户论坛问题、社区衍生模型的更新日期及窗外官方材料。按[来源账](../_sources/daily-20231022/DISCOVERY.md)保留最小判断，不调整原候选日期或书稿。

## 5. 缺口与下一步

无剩余可执行工作；外部缺口仅按以下条件定点恢复。

本窗终态保留项不用于正面证据、Books 或无遗漏断言。Google、Meta、Qwen、DeepSeek、Moonshot、Z.ai、Seed、ERNIE、MiniMax 未覆盖的历史层，各以 §2 的同期目录或具名首方制品及可核公开日定点重开；混元须用户明确恢复。厂商分支/API、精选目录或双侧档不认证这些未覆盖部分。

## 6. 复核

复核者：Codex（10-20 作者对话；受托独立复核 10-22，非 10-22 作者）

结论：通过

- 复读历史规则，按美东 EDT 独立换算窗口；解码三个回放，前两份按三个分区逐项比对，334/48/256 的 638 个唯一 ID 顺序完全相同；后一份的三标题均为 Mon 23 且序列不同。没有把旧榜的题名、提交或单一学科总数变成窗内发现。
- 重算 OpenAI RSS 1,481 条为窗内 0，并复读旧 Research 的具名条目；Anthropic 两份原件有不同文件指纹，但各 28 个 Research 链接完全相同，领先条目原页定于 10-17。另抽查 Meta 的旧精选目录、Google 的日期边界，以及 Seed 论文 11 条和博客 0 条的实际 JSON；未把邻近档、搜索空目录或现代回填当历史无遗漏。
- 复算 Qwen 五份型号主支的时间包络均夹住整窗，提交数按 7B Chat、14B Chat、VL、7B Int8、14B Int8 为 36/34/50/18/18，均无窗内提交；主支带偏移日期和 [#507 补丁](https://github.com/QwenLM/Qwen/pull/507.patch)只证窗外提案与合并，调用只打印 PEFT 参数数。回读 [llama.cpp #3703 补丁](https://github.com/ggml-org/llama.cpp/pull/3703.patch)和五个具名相邻 PR 时间线，有窗内公开的 #3703 只改 README 一行；[#3635](https://github.com/ggml-org/llama.cpp/pull/3635)仅审 GGUF 校验的公开时点和防御范围，不运行或复现失效。另核 [TensorRT-LLM #60](https://github.com/NVIDIA/TensorRT-LLM/pull/60)提案 10-22 01:23:59Z 已越界。
- 定点核了[百度官方大会录像](https://www.youtube.com/watch?v=mMfsASVj1bg)的页面时间与简介：10-21 11:52:56Z 上架的是 [10-17 已公开](https://www.prnewswire.com/news-releases/baidu-launches-ernie-4-0-foundation-model-leading-a-new-wave-of-ai-native-applications-301958681.html)同次大会 keynote，不把回放上架算模型机制首次公开。没有候选、没有 Books 写入；未扫完整学科、机构所有分支或普通 PR，未访问暂停来源，不用 Catchup。§5 保留相应恢复条件。

结构与一致性：V3 校验通过；仅为结构检查，不替代以上独立验收。
