# Daily Research — 2024-07-15

**规范：** V3
**窗口：** 2024-07-14 ～ 2024-07-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T01:32:36+08:00

## 1. 结论

可核来源中没有达到贡献门槛的当窗候选家族，证据审阅 0 项，Books 无改动。arXiv 当日原榜仍显示上一批公告；SmolLM 仓库与权重上传记录的时间戳落在窗外。CodeArena 确有当窗 PyPI 工件，但三个 wheel 都没有 SDK 实现，原说明也不足以判断评测如何执行或为何可比。CodeGeeX4 提交者时间落在当日的三笔提交只改 Candle 示例的 CUDA 构建配置。部分机构的历史研究档仍未恢复，不能把本日零候选读成零发布或无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)依 `pubDate` 转北京时间，在紧邻的 07-10 → 07-17 两条间无当窗项。 | 已检查 | 仅限公开订阅面。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)同窗模型、训练、Agent 和评估窄查；[官方 Newsroom](https://www.anthropic.com/news?subjects=alignment)的 2024 切片，最邻近产品行 07-11 → 07-16，无 07-14 行。 | 受阻 | Newsroom 边界不代替 Research 07-14 原目录。 |
| SRC-GOOGLE-AI | [Google Research 7 月 Blog](https://research.google/blog/2024/07/)夹窗 07-09 → 07-16；[DeepMind Publications 第 4 页](https://deepmind.google/research/publications/page/4/)相邻日期 06-17 → 07-16。限定模型、训练、推理和多模态，没有可确认的当日条目。 | 受阻 | 所取月 Blog 和精选论文页不是两机构论文首公开全集。 |
| SRC-META-AI | [Research Publications](https://ai.meta.com/research/publications/)显示目录不可用；[官方 Blog 第 9 页](https://ai.meta.com/blog/?page=9)跨 06-20 → 07-23，补查官网日期和 FAIR、模型、系统主题。 | 受阻 | Blog 与具名补查不能代替 FAIR 当日论文目录。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml)的原 `+0800` 日期夹在 06-07 Qwen2 → 08-08 Qwen2-Math，无当窗条目。 | 已检查 | 仅限官方订阅面。 |
| SRC-DEEPSEEK | [官方版本日志](https://api-docs.deepseek.com/updates/) 06-28 V2-0628 → 07-24 Coder-V2-0724，无当窗记录；两具名项目日期夹窗的主支结果为空。 | 已检查 | 限版本公告和具名项目主支。 |
| SRC-MOONSHOT | [官方平台日志](https://platform.kimi.com/blog/posts/changelog) 07-10 → 07-31，无当窗条目；[Mooncake 主支](https://github.com/kvcache-ai/Mooncake/commits/main?since=2024-07-13&until=2024-07-15)夹窗结果为空。 | 已检查 | 限平台日志和具名项目主支。 |
| SRC-TENCENT-HUNYUAN | 依用户指示暂停整源和不可分材料，未用其他入口替代。 | 受阻 | 仅在用户明确恢复后重开；不计零。 |
| SRC-ZAI | 首查[官方 Research](https://www.zhipuai.cn/zh/research)和[发行说明](https://docs.z.ai/release-notes/new-released)，未回溯到本窗；[GLM-4 主支](https://github.com/zai-org/GLM-4/commits/main?since=2024-07-13&until=2024-07-15)夹窗为空；[CodeGeeX4 主支](https://github.com/zai-org/CodeGeeX4/commits/main?since=2024-07-13&until=2024-07-15)的当日提交时间三条均为同一 Candle 示例构建配置，不是新模型或执行机制。 | 受阻 | 未找回 07-14 的官方 Research 日期切片；提交时间不证明事件首次公开。 |
| SRC-BYTEDANCE-SEED | 读 [2024 年 Paper](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)和 [Blog](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true)两语种 cursor 至 `has_more=false`。Paper 英文可见 07-10 → 07-29，Blog 两语种可见 10-11、12-12；返回项无本窗日。 | 受阻 | 可见条目数小于服务声明的 `total`，不能由零返回推断零发布。 |
| SRC-BAIDU-ERNIE | [技术 Blog](https://ernie.baidu.com/blog/zh/)当前页面不是历史档；[千帆 2024 年 7 月日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)最邻近 07-12 Turbo SDK → 07-15 Java SDK / TPM 配额更新，无 07-14 行；[ERNIE 主支](https://github.com/PaddlePaddle/ERNIE/commits/main?since=2024-07-13&until=2024-07-15)夹窗结果为空。 | 已检查 | 限可查平台日志、具名主支与官方域补查；不是全部论文目录。 |
| SRC-XIAOMI-MIMO | [官方披露第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)明确首个 MiMo 开放推理模型发布于 2025-04。 | 不适用 | 限 MiMo 源，不泛指小米研究。 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)、[英](https://www.minimax.io/blog)技术目录与 [Agent Tech](https://agent.minimax.io/docs/techblog)可见范围只到 2025 年或更晚；中文官方域补查 07-14，仅定位窗外的 04-17 abab 6.5 与 07-03 WAIC 展台预告。 | 受阻 | 07-14 模型和技术目录未恢复。 |
| SRC-ARXIV | [当年官方排程](https://raw.githubusercontent.com/arXiv/arxiv-docs/b9ecc5e9cce6a2e1c4ad0044dc0384422b284ef5/source/help/availability.md)下，本窗在美东周六中午到周日中午之间；[当日原站回放](https://web.archive.org/web/20240714073201id_/https://arxiv.org/list/cs/new)三段均仍为 07-12，下一批[回放](https://web.archive.org/web/20240715013713id_/https://arxiv.org/list/cs/new)为 07-15。合并 CS 的约定 12 类主题无当窗常规公告批次。 | 已检查 | 不覆盖作者站等独立发布。 |
| 补检：[DataCite](https://api.datacite.org/dois) | [当窗 `arxiv.content` 登记](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-07-13T16%3A00%3A00Z+TO+2024-07-14T16%3A00%3A00Z%7D&page%5Bsize%5D=1) 为 0；下一北京时间自然日对照为 740。 | 已检查 | 是 v1 登记旁证，不是 CS 论文数，也不证明无修订。 |
| 表外：[CodeArena](https://pypi.org/project/codearena/) | 具名追到 [PyPI 发布原始记录](https://pypi.org/pypi/codearena/json)、0.0.1–0.0.3 两种包格式和 [Mercury 作者卡片历史](https://huggingface.co/datasets/Elfsong/Mercury/raw/853b0f86fd87b81a30fbd170ddcfcb552e59947e/README.md)，确认是真实当窗工件上传；未达到新评测机制的准入门槛。 | 已检查 | 现站不能还原同日服务；没有版本对应的站点协议或服务端工件。 |
| 补检：[公开检索](https://www.google.com/search?q=%222024-07-14%22+LLM+release+benchmark) | 仅查当天模型、语料、评测、推理/训练与具名发行，沿线索核 Mercury/CodeArena 和 SmolLM，后者权重仓创建、初次上传的 UTC 日期看似 07-14，换算均已是北京时间 07-15。 | 检索受限 | 搜索只作线索，不证明没有其他当窗发布。 |

[原始字段、实际停止点与筛选样本](../_sources/daily-20240715/DISCOVERY.md)。未发生需要扩扫的按需触发；没有扫描每周来源。

## 3. 候选与判断

无。在已查来源内，没有兼具已核当窗公开日期与具体长期设计增量的材料。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

本窗没有候选需要标准审阅、深入审阅或 Books 写入。只有发布记录、客户端调用说明或构建配置时，分别按其能支持的事实保存，不从中倒推出评测可靠性、产品能力或性能变化。排除依据见[筛选记录](../_sources/daily-20240715/DISCOVERY.md#3-具名线索与排除)。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；取得相应材料或恢复授权时只重开该来源或家族：

- Anthropic Research、Google Research / DeepMind 论文、Meta / FAIR、Z.ai、Seed Paper / Blog、MiniMax 的当日相关技术记录：§2 列出已查范围；需要覆盖 07-14 的带原始日期的官方目录/归档，或能直接定日的具名官方首发。Seed 须补目录实际未返回部分，不能重复用相同不完整响应声明已覆盖。
- [CodeArena](https://codearena.online/)首批工件只确认上传和客户端说明。若取得有版本及公开日期的首版站点说明、评测协议或服务端工件，可核 07-14 是否另有题目版本、评分或执行隔离等实质变化，届时只重开此发行事件；不把 2025 年论文当作 2024 年服务说明。
- 腾讯混元及不可分材料、指定 OpenReview `FDruZlKWUb` 保持暂停；AI for Science 继续按 ROADMAP 暂缓。不走替代入口，不计零。

窗外且不阻塞本窗：SmolLM 仓库创建及权重上传为北京时间 07-15，仍欠当时公网可见性证据；[带训练机制和评测的作者发布](https://huggingface.co/blog/smollm)页面明确标 07-16，只交对应窗口核贡献、归日与去重，未在本日报评分。

## 6. 复核

复核者：主审（非 `jul15` 作者）

结论：通过

独立核对 14 个每日源、精确窗口与前后榜。窗内旧榜摘要与下一批原件的不同不是修订证据；登记为 0 只用作旁证。具名检查 SmolLM 的 UTC/BJT 日界及首发权限、CodeArena 的工件/当时说明与后发技术报告分离、CodeGeeX4 的三笔构建 diff，并按来源抽检目录邻界和返回缺口。没有证据把当窗上传或构建文件变更提升为新评测/执行机制，无本日 Books 写入；历史缺口隔离。V3、相对引用和 diff 空白检查通过。
