# Daily Research — 2024-07-01

**规范：** V3
**窗口：** 2024-06-30 ～ 2024-06-30
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T23:34:34+08:00

## 1. 结论

可核来源未发现当窗新增、符合准入的材料家族。同期 arXiv 日程和相邻原榜共同排除北京时间 6 月 30 日的常规公告；这不排除机构、作者或工件独立发布。厂商记录中，DeepSeek-V2-0628 早于本窗，Kimi Context Caching 公测与 ERNIE-3.5-8K-0701 晚于本窗。候选 0、证据审阅 0、Books 改动 0；不把未恢复的历史档案算作零命中。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与[官方 RSS](https://openai.com/news/rss.xml)；连续段从 06-27 CriticGPT 的 `10:00Z` 到 07-10 下一条 `06:30Z`，停止于两侧相邻项。 | 已检查 | 仅限该期公开目录与订阅切片。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[同期 News 回放](https://web.archive.org/web/20240701032547id_/https://www.anthropic.com/news)；News 回放最新记录为 06-26 `17:20Z`，模型解释性专题见 06-28 的 Circuits 更新，第三方评测资助计划原公告为 07-01。 | 已检查 | 仅限已恢复 News 切片与当窗模型、Agent、训练和可靠性定点查询。 |
| SRC-GOOGLE-AI | [DeepMind Publications p4](https://deepmind.google/research/publications/page/4/)的 07-16 到 06-17 可见段；[Blog p9](https://deepmind.google/blog/page/9/) 06–07 月相关原文与 [Gemma 2 06-27 发布](https://blog.google/innovation-and-ai/technology/developers-tools/google-gemma-2/)；[Google Research 2024 年筛](https://research.google/pubs/?category=2024)前两页 1–30/730，检查日级字段后停止宽页。 | 受阻 | DeepMind 选集和具名发布已核；Google Research 年份结果不是按日公开档，欠当窗的有日期研究记录。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[Blog p9](https://ai.meta.com/blog/?page=9) 06-20→07-23、[官方检索 p15](https://ai.meta.com/global_search/?page=15)中 06-27 LLM Compiler→07-01 Behaviour Distillation。后者核同内容的早期论文及发布身份。 | 受阻 | [完整发表入口](https://ai.meta.com/research/publications/)返回内容不可用，选载页和混合检索不能证目录之外无当日发布。 |
| SRC-QWEN | [官方 Blog RSS](https://qwenlm.github.io/blog/index.xml)按原 `+0800`：06-07 `00:00` Hello Qwen2→08-08 `00:00` Qwen2-Math 相邻。 | 已检查 | 可见官方订阅段无当日条目。 |
| SRC-DEEPSEEK | [官方 API 日志](https://api-docs.deepseek.com/updates/#date-2024-06-28) 06-28 DeepSeek-V2-0628→07-24 DeepSeek-Coder-V2-0724；[V2](https://github.com/deepseek-ai/DeepSeek-V2/commits/main/?since=2024-06-29&until=2024-07-01) 与 [Coder-V2](https://github.com/deepseek-ai/DeepSeek-Coder-V2/commits/main/?since=2024-06-29&until=2024-07-01)主分支日期查询均无条目。 | 已检查 | 日志和对应公开项目主分支切片，未将其扩成所有分支结论。 |
| SRC-MOONSHOT | [官方 Blog](https://platform.kimi.com/blog) 06-26 Context Caching 教程与 07-01 公测、费用示例相邻；[MoonshotAI](https://github.com/MoonshotAI)及具名 [Mooncake 历史](https://github.com/kvcache-ai/Mooncake/commits/main/?since=2024-06-29&until=2024-07-01)定点看长文本工件。 | 已检查 | 仓库日期只是变更线索；唯一可见 Mooncake 提交的日期、内容均不支撑本窗首次公开。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源及不可分材料；未访问，不用替代路径恢复。 | 受阻 | 仅在用户明确恢复并取得对应原件后重开。 |
| SRC-ZAI | [官方 Research p2](https://www.zhipuai.cn/zh/research?page=2) 与 p3 未返回本窗；查[中文发布说明](https://docs.bigmodel.cn/cn/update/new-releases)、[英文发布说明](https://docs.z.ai/release-notes/new-released)、[GLM-4 官方项目](https://github.com/zai-org/GLM-4)。项目记录 06-05 开源、06-18 报告；具名 [GLM-4 主分支](https://github.com/zai-org/GLM-4/commits/main/?since=2024-06-29&until=2024-07-01)可见两项提交原字段转为北京日期为 07-01 与 07-02。 | 受阻 | 当前目录与公告日志未恢复 2024-06-30 原段；具名主分支不是历史全源。 |
| SRC-BYTEDANCE-SEED | [官方论文](https://seed.bytedance.com/en/public_papers)和[2024 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)英文页 0、20、40，06-18 SD-Eval→07-09 可见记录夹窗；[技术 Blog](https://seed.bytedance.com/en/research)和中英文同站类型 2 分页。 | 受阻 | 论文返回 47/52，Blog 英中各只返回 2 个 2024 条目，与接口总数不符，均未证明可见列表完备。 |
| SRC-BAIDU-ERNIE | [文心技术入口](https://ernie.baidu.com/blog/zh/)、[ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases)及[千帆官方日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)的 2024 年 6、7 月正文：6 月最后为 06-28，7 月首批为 07-01，包括 ERNIE-3.5-8K-0701。 | 已检查 | 仅指可用的官方技术记录切片，不把当前博客首页当成历史全档。 |
| SRC-XIAOMI-MIMO | [MiMo 官方仓库](https://github.com/XiaomiMiMo/MiMo)及[小米官方披露 p3](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)定位首个开源 MiMo 推理模型在 2025 年 4 月。 | 不适用 | 指 MiMo 来源，不代表小米其他研究。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文研究](https://www.minimaxi.com/blog)、[Agent Tech](https://agent.minimax.io/docs/techblog)及[官方项目](https://github.com/MiniMax-AI)定点。官方 News [中文](https://www.minimax.cn/api/news?page=9&locale=zh)和[英文](https://www.minimax.io/api/news?page=9&locale=en)末页元数据都晚于本窗；具名 WAIC 预告原文标 07-03，是活动行程而非研究发布。 | 受阻 | 旧研究/技术发布目录未恢复至 06-30；新闻重挂字段不能代替原文日期。 |
| SRC-ARXIV | [2024 年 5 月固定官方日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/b9ecc5e9cce6a2e1c4ad0044dc0384422b284ef5/source/help/availability.md)、原榜 06-28 与 07-01 及当窗登记交叉对照，见[原始证据](../_sources/daily-20240701/DISCOVERY.md#arxiv)。 | 已检查 | 无当窗常规 New、Cross、Replacement，不以提交日替代公开日。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

可核材料中没有在本窗达到准入的事件，不评分、不写入 Books。窗前报道、窗后正式发布、机构晚出的目录条目和 Git 提交元数据按不同事件处理；排除样本和日期依据见[来源记录](../_sources/daily-20240701/DISCOVERY.md#代表性排除)。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- Google Research 与 Meta：需带当窗公开日期的原机构研究目录、正式公告或同身份可定日的原文；只恢复相应来源和具名事件，不把年度出版项、入库日或聚合日期当首公开日。
- 智谱：需 2024-06-30 官方研究／发布档案，或具名同窗技术原件及其可核发布记录。当前论文目录不及目标日，主分支提交日期亦不能填补。
- Seed：需 2024 论文剩余记录和相应历史技术 Blog 可读片段，或具体项目带可核日期的作者公告或工件；对账缺失不是可计的候选，恢复后仅核目标日。
- MiniMax：需当期 Research／技术 Blog 原件、带实际发布日的官方目录或可确认身份的正式版本记录，以识别当窗研究新增，不依赖更新过的现代 News 时间。
- 腾讯混元整源及不可分材料、指定 OpenReview `FDruZlKWUb` 按用户要求暂停，不打开或经镜像恢复。只有明确解除暂停并取得对应原件才重开；AI for Science 仍按 ROADMAP 暂缓。

## 6. 复核

复核者：主智能体（非本日报作者）

结论：通过

核对前一完整北京时间自然日、14 个每日源行及访问限制；原始榜的 06-28、07-01 页眉与 2024 年排程一致，DataCite 零登记不外推至其他发布渠道。候选 0/0；在原始记录的 7 组代表性排除中，抽核 OpenAI RSS 相邻日期、Anthropic 评测原公告、Meta Behaviour Distillation 目录与原稿、Kimi 公测原文，并核 Seed 两语言页标及报告中已隔离的档案缺口；其余排除原文未逐件重读。没有将提交、收录或窗外发布当作本窗新增，没有依赖受阻来源下结论。无须写入 Books。V3 结构及变更范围检查通过，不能替代上述证据判断。
