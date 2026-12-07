# Daily Research — 2024-09-23

**规范：** V3
**窗口：** 2024-09-22 ～ 2024-09-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T20:23:38+08:00

## 1. 结论

北京时间 09-22 没有 arXiv 常规公告。窗内 00:02Z 和 15:17Z 两份完整回放与前一次 Friday 榜逐字节一致，仍是 317 New、61 Cross 和 243 Replacement。DataCite 本窗没有注册，下一窗有注册及新榜。

唯一候选是 CogVideoX-5B-I2V 的 SAT 实现修订，已深入审阅。配置启用了可学习位置表，但旧 hook 固定返回空值，导致 SAT 跳过输入侧位置加法。修订按文本前缀与视频 patch 的长度读取位置表，保留原 RoPE。这项版本纠错只留报告，无 Books 改动。无法恢复的同期目录见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[同期 News](https://web.archive.org/web/20240922180007id_/https://openai.com/news/)、[官方 Feed](https://openai.com/news/rss.xml)至 2015 年初始条目及 [Python 工件](https://pypi.org/pypi/openai/json)日界邻档。 | 受阻 | Feed 当窗无条，Python 1.47.0 与 1.47.1 分属前后窗。同期 News 为精选入口，未恢复可穷尽的 2024 Research 日期页。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[同期 News 回放](https://web.archive.org/web/20240923001116id_/https://www.anthropic.com/news)与 [SDK 公开发行](https://pypi.org/pypi/anthropic/json)。 | 受阻 | 新闻头档是 09-19 Contextual Retrieval，其后为 09-10 Workspaces。未见本窗 SDK 发行，Research 同日完整目录未恢复。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 4 页](https://deepmind.google/research/publications/page/4/)、[Blog 第 9 页](https://deepmind.google/blog/page/9/)、[Google Research 2024 切片](https://research.google/pubs/?category=2024)与 [AI Studio 变更记录](https://aistudio.google.com/docs/changelog)。 | 受阻 | DeepMind Publications 邻项 09-19、09-21、09-26，定点核读 09-21 条目所属日期和目录角色。Google Research 年页不含同日完整版本与日期。 |
| SRC-META-AI | [同期 Research](https://web.archive.org/web/20240922111517id_/https://ai.meta.com/research/)、[Blog 第 10 页](https://ai.meta.com/blog/?page=10)的 09-18/09-24 邻条与 [Engineering 2024-09 月档](https://engineering.fb.com/2024/09/)。 | 受阻 | 工程月档两个入口不在本窗。Research 当期可见主题、精选和查询入口，缺同日完整索引。 |
| SRC-QWEN | [Blog 第 6 页](https://qwenlm.github.io/page/6/)、[Qwen2.5 原本](https://qwenlm.github.io/blog/qwen2.5/)、[Qwen2-VL](https://qwenlm.github.io/blog/qwen2-vl/)与作者具名工件历史。 | 已检查 | 九月档的 Qwen2.5、Coder、Math 均列 09-19。作者权重／文档工件按自身历史复核，所查本窗无新机制。 |
| SRC-DEEPSEEK | [V2.5](https://www.deepseek.com/en/news/deepseek-v2-5/)、[官方 API 版本表](https://api-docs.deepseek.com/updates/)、[V2 主干邻段](https://github.com/deepseek-ai/DeepSeek-V2/commits/main/?since=2024-09-21&until=2024-09-23)及 [#89](https://github.com/deepseek-ai/DeepSeek-V2/pull/89)。 | 已检查 | #89 当日提请，次日合入，补既有 SGLang 支持说明和调用示例，未改实现。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[变更记录](https://platform.kimi.com/blog/posts/changelog)的 08-28 与 09-30 间，以及 [组织页](https://github.com/MoonshotAI)。 | 受阻 | API 变更表未列此日；该段日级研究与侧分支未能覆盖。 |
| SRC-TENCENT-HUNYUAN | 整源延续停止，未访问该源与已知同身份材料。 | 受阻 | 用户明确授权恢复且原入口可正常访问后，按本日定点核验。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[变更说明](https://docs.z.ai/release-notes/new-released)、[GLM-4 主干](https://github.com/zai-org/GLM-4/commits/main/?since=2024-09-21&until=2024-09-23)与 CogVideo [#328](https://github.com/zai-org/CogVideo/pull/328)、[#329](https://github.com/zai-org/CogVideo/pull/329)的当期公开事件。 | 受阻 | 机构旧目录未恢复。CogVideo 定点查开发分支与主干独立发布，保留一个家族的重要修订。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)、[研究博客](https://seed.bytedance.com/en/research)、[组织](https://github.com/ByteDance-Seed)，2024 两类型结果均到结束游标。 | 受阻 | 论文可见 47/52、博客可见 2/31。可见项没有 09-22，差额缺完整日期与目录。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[千帆历史](https://cloud.baidu.com/doc/qianfan/s/Kmh4stnjp)的 2024-09 段及 [ERNIE 主干](https://github.com/PaddlePaddle/ERNIE/commits/main/?since=2024-09-21&until=2024-09-23)。 | 受阻 | 有当年产品及代码切片，完整技术发布目录未恢复。 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/)、[组织](https://github.com/XiaomiMiMo)及[首篇技术稿](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 当前主题的有证公开材料始于 2025。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent 技术页](https://agent.minimax.io/docs/techblog)、[组织](https://github.com/MiniMax-AI)、双语新闻末页及[近邻原站](https://web.archive.org/web/20240922211432id_/https://www.minimaxi.com/)。 | 受阻 | 双语末页早界为 2025-02-09Z、2024-10-23Z。同期原站回放为主页壳，缺本日独立视频或技术原件。 |
| SRC-ARXIV | [同期规则](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)、[窗内早回放](https://web.archive.org/web/20240922000249id_/https://arxiv.org/list/cs/new)、[晚回放](https://web.archive.org/web/20240922151731id_/https://arxiv.org/list/cs/new)与目标 DataCite 切片。 | 已检查 | 621 槽仍是 Friday 已公开记录。本窗无新常规批，注册为 0。[原件、边界与正控](../_sources/daily-20240923/SOURCE_EVIDENCE.md#arxiv-窗口复核) |
| 补检：[Hugging Face Daily Papers](https://huggingface.co/api/daily_papers?date=2024-09-22) | 抓目标日期辅助索引，并从作者工件核 Qwen 与 CogVideoX。 | 已检查 | 辅助索引返回空数组。公开时刻与技术事实由各来源证明。 |

[原始发现、停止与排除](../_sources/daily-20240923/SOURCE_EVIDENCE.md)记录了具体范围。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [CogVideoX SAT 接通 I2V 配置中已声明的可学习位置表](https://github.com/zai-org/CogVideo/pull/329) | 2024-09-22 | 修正位置表已分配时 hook 的返回，恢复 SAT 输入位置加法；原图像 Q/K 旋转路径保留。重要修订，不重复评分 | 深入完成 | 仅报告：限定为该版本的配置落地错误，已有位置注入与形状约束。 |

## 4. 证据与知识整合

### [CogVideoX SAT 接通 I2V 配置中已声明的可学习位置表](https://github.com/zai-org/CogVideo/pull/329)

[精确父子差分](https://github.com/zai-org/CogVideo/commit/cd590183f990bab630733bbf2baca8989a81baf1.patch)改变 SAT 位置 hook 的返回。此版将投影后的文本拼在视频 patch 前，并按此时视频时空大小计算 patch 数。旧的 Rotary3DPositionEmbeddingMixin 无条件返回 None；修订后在参数存在时返回配置的文本长度加当前 patch 数所需的前缀。固定的 SwissArmyTransformer 0.4.12 在 sat/model/transformer.py L599–608 仅当 hook 返回张量才把它加进 hidden_states。此版 5B-I2V 配置开启 learned absolute 表，普通 5B 的 Rotary 配置未开，2B 使用不同 mixin。RoPE 仍在图像 Q/K 路径。

前日公开的 [#323](https://github.com/zai-org/CogVideo/issues/323)提出配置与路径不对应，窗内 [GH Archive](https://data.gharchive.org/2024-09-22-6.json.gz) 确认 06:44:55Z 开发分支公开 cd590183… 已含位置修正，06:51:57Z 的 db498073… 只移除调试打印，06:52:30Z 随主干 e862a4b… 发布。同一修订只计一次。切片要求实际文本长度与配置相同且表容量覆盖当前 patch 数。补丁没有新插值、形状适配或运行对照。静态结果只证明调用已接通，无法由此确认旧权重中的表曾有效训练、任意分辨率适配或视频质量提升。[复查文件和事件](../_sources/daily-20240923/SOURCE_EVIDENCE.md#cogvideo-公开修订对读)

[Ch13](../../../../books/part-02-model/13-position-encoding.md#position-方案的设计取舍) 已分输入表示加法与 Q/K 几何旋转，明确 learned absolute 的固定表容量。现有论点可解释该修订，版本归属与反例仅保留在报告。

## 5. 缺口与下一步

**本窗终态保留项。** OpenAI Research、Anthropic Research、Google Research、FAIR、Kimi、Z.ai、Seed、ERNIE 和 MiniMax 的历史发布目录只能恢复上述切片。需要可核验身份、当天日期与完整正文的原列表或具名归档，按[原始记录](../_sources/daily-20240923/SOURCE_EVIDENCE.md#机构与官方版本停止点)逐源定点恢复。本窗保留项不用于正面证据、Books 或无遗漏断言。原件取得后仅定点重开对应范围。腾讯混元整源以及已停的 OpenReview 身份保持停止，待用户明确许可且原件可正常获取后定点恢复。

**窗外线索。** arXiv 下一轮榜面 338/48/225 与下一窗口 DataCite 注册归入 09-24。CogVideoX 后邻 #335、3e5841db… 仍须按下一窗各自公开事件与差分核验，此处仅留具名交接。

## 6. 复核

复核者：/root（非作者）

结论：通过

独立重算目标窗两份原榜和前次 Friday 原榜，三份 SHA 相同，后窗原件及注册有明确变化。重读唯一候选的实际首修和去打印补丁、开发与主支的三个 public PushEvent、SAT 0.4.12 实际加法、三份配置及 Ch13 的位置注入界限。#328 与 DeepSeek #89 的公开变化只属文档，早期 I2V 权重不重计。抽核 OpenAI、Anthropic、Google、Seed、MiniMax 的边界与缺口，其余低信号目录不作全量阴性证明。Anthropic 同期旧文件的 `publishedOn` 可用于向 09-21 Daily 校正前序正文时刻，仍属本窗外。V3、相对链接及 Git 空白检查通过。
