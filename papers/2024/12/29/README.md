# Daily Research — 2024-12-29

**规范：** V3
**窗口：** 2024-12-28 ～ 2024-12-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T23:03+08:00

## 1. 结论

本窗 1 个家族、1 个重要兼容性修订：CogAgent 的 CLI 示例先把原有显式精度路径切到默认 INT4，不到两分钟后撤回强制选项，量化改为显式选择。只记录这条实际默认行为，不把它充作后来技术报告的发布日期，也不改 Books。北京周六无常规 arXiv 批次；DeepSeek-V3 同期变更只是拼写订正。[原件与查询边界](../_sources/daily-20241229/DISCOVERY.md)

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [研究 RSS](https://openai.com/news/rss.xml)中 12-27 公司结构公告后到次年 01-14，核目标日模型与系统研究夹段。 | 已检查 | 公司结构公告归上一自然日且不改变系统机制。 |
| SRC-ANTHROPIC | [12-27 原研究目录](https://web.archive.org/web/20241227050711id_/https://www.anthropic.com/research)与[12-29 原研究目录](https://web.archive.org/web/20241229124040id_/https://www.anthropic.com/research)夹窗，比对模型、Agent 与可靠性条目。 | 已检查 | 只覆盖重放可见的条目。 |
| SRC-GOOGLE-AI | [Google Research 12 月档](https://research.google/blog/2024/12/)可见最后 12-20；[DeepMind 新闻目录](https://deepmind.google/blog/page/8/)年末模型/系统段，定点核 [12-26 出版条目](https://deepmind.google/research/publications/126226/)和[12-31 CompWoB 出版编目](https://deepmind.google/research/publications/46840/)。 | 已检查 | 公开目录不覆盖未编入条目；编目日期不等于首次全文公开。 |
| SRC-META-AI | [FAIR 出版页 p10](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=10)、[博客 p13](https://ai.meta.com/blog/?page=13)相邻年末模型/架构切片。 | 已检查 | 未发现本窗具名新正文；限可见档。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml)读北京 12-25 QVQ 至 01-14 PRM 夹段。 | 已检查 | 两端均不在本日。 |
| SRC-DEEPSEEK | [官方更新](https://api-docs.deepseek.com/updates/)、[V3 主分支日期切片](https://github.com/deepseek-ai/DeepSeek-V3/commits/main/?since=2024-12-27&until=2024-12-29)与[作者模型卡历史](https://huggingface.co/deepseek-ai/DeepSeek-V3/commits/main)，比对当日 README 差异。 | 已检查 | 本窗只见格式/拼写变化，不代表所有代码分支。 |
| SRC-MOONSHOT | [Kimi 公开发布记录](https://platform.kimi.com/blog/posts/changelog)自 12-02 至次年 01-13，配[机构仓库入口](https://github.com/MoonshotAI)限定长上下文与 Agent 检索。 | 已检查 | 仅可见记录。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源及不可分材料，不访问或换入口。 | 受阻 | 仅获恢复授权后重开。 |
| SRC-ZAI | [官方研究](https://www.zhipuai.cn/zh/research)、[发布档](https://docs.z.ai/release-notes/new-released)及[CogAgent 主分支实际推送](https://github.com/zai-org/CogAgent/activity?time_period=all&activity_type=direct_push)；同日两份 demo patch 均已验证。 | 受阻 | 已核具名脚本事件；未恢复本日完整研究目录，12-30 技术公告不前移。 |
| SRC-BYTEDANCE-SEED | 官方 2024 [论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)与[博客接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true)，官网 `x-tt-locale: US`，第 0 页首项分别为 12-19、12-12。 | 已检查 | 日期递减，后页不是本窗；不把无请求头的总数当列表。 |
| SRC-BAIDU-ERNIE | [文心博客](https://ernie.baidu.com/blog/zh/)与[千帆原更新史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)12-26 后紧邻 12-30。 | 已检查 | 未见本窗可验证的训练/服务接口变化。 |
| SRC-XIAOMI-MIMO | [小米半年报](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)列首个 MiMo 为 2025 年 4 月。 | 不适用 | 本来源尚未公开。 |
| SRC-MINIMAX | [官方技术目录](https://www.minimax.io/blog)、[中文目录](https://www.minimaxi.com/blog)、[官方组织](https://github.com/MiniMax-AI)，限制到日期和模型/Agent/生成主题。 | 受阻 | 现存目录未恢复 12-28 原始条目序列。 |
| SRC-ARXIV | [本年公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)和[圣诞停表](https://blog.arxiv.org/2024/11/21/attention-authors-temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays/)：12-27 美东无例行公告，周日美东晚才进入下一批。 | 已检查 | 不把提交队列、随后公告或其他平台的事件写入此窗。 |
| SRC-OPENREVIEW | [NeurIPS 官方会期](https://neurips.cc/Conferences/2024/Dates)结束在本窗之前，未发现具名论文或正式批次触发。 | 未触发 | 指定暂停单项不搜索。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [CogAgent CLI 精度默认值修订](https://github.com/zai-org/CogAgent/commit/2e7237b14f95cc1c9f0f7043d05529943e77bc2f.patch) | 2024-12-28 | 重要修订（兼容性）：先启用、再撤回默认量化，基础 dtype 与可选配置须分开验收；不重复评分 | 深入完成 | 仅报告：特定 demo 的默认行为变化，不是新量化机制或全硬件保证。 |

## 4. 证据与知识整合

### [CogAgent CLI 精度默认值修订](https://github.com/zai-org/CogAgent/commit/2e7237b14f95cc1c9f0f7043d05529943e77bc2f.patch)

[先一步原 patch](https://github.com/zai-org/CogAgent/commit/234994113bb7b0125b986310b9ed75d24ffc5688.patch)虽用 INT8 字样，加载配置实际开启 INT4。相隔不足两分钟的回修保留显式 `torch_dtype=bfloat16` 与自动设备映射，把 INT8/INT4 收为可选例子，没有继续默认量化。两次均有[原仓主分支推送时间](https://github.com/zai-org/CogAgent/activity?time_period=all&activity_type=direct_push)落本窗，合为一次兼容性更正、不重计架构分。静态代码能证明默认与可选路径不同，不能证明任意设备依赖齐全、所有算子同精度或可维持 GUI 表现；也不证明特定权重版本更早可公开下载。Ch49 已区分模型/量化产物、执行和实测，未改 Books。

DeepSeek-V3 的 [README 差异](https://github.com/deepseek-ai/DeepSeek-V3/commit/710c8b8b6e7141d3b8102df1372a1db87752a05e.patch)只把品牌拼写统一为 Hugging Face；目标 URL、文件、转换流程和限制说明都未改。不重新审阅首发或此前修复，不新增 Books。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- 智谱、MiniMax 缺北京时间 12-28 的同期官方研究目录。接受可定位日窗的原目录回放，或当日具名首发正文/版本公告；只重开对应源与材料。
- 用户暂停范围：腾讯混元整源及不可分材料、指定 OpenReview 单项，仅在对应授权恢复之后重开。AI for Science 不纳入。

## 6. 复核

复核者：`audit20241229`（独立、非作者）。

结论：通过

首稿漏记 CogAgent 具名公开修订，独立发现后补入；复核精确 patch、主分支两次直推、同期公开 issue 与最终实际代码默认值，复看修订稿后通过。按主题和淘汰原因复核 arXiv 备忘、DeepSeek 原补丁与仓记录、Anthropic、OpenAI、Qwen、Kimi、Meta、Seed 原入口及 NeurIPS 触发记录。未重扫每个机构的所有历史，也未访问暂停项。V3 和空白检查通过。
