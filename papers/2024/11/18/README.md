# Daily Research — 2024-11-18

**规范：** V3
**窗口：** 2024-11-17 ～ 2024-11-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T19:21+08:00

## 1. 结论

在已核查的来源切片中，未确认北京时间 11 月 17 日落窗且有项目贡献的材料：0 个候选家族、0 项证据审阅、0 项 Books 改动。arXiv 历史日程在这个北京时间周日没有例行公告；机构来源是另行检查的，未恢复到日级的档案不能据此算作零发布。

## 2. 来源覆盖

以 [发现记录](../_sources/daily-20241118/DISCOVERY.md) 中的入口、日期夹点与停止条件为依据。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)，按 `pubDate` 转北京时间；11-15 OpenAI en France 与 11-19 Rox 夹住窗口。 | 已检查 | 无；只覆盖公开 feed。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [Newsroom](https://www.anthropic.com/news?subjects=alignment) 的 2024-11 定向线索，旧索引显示 11-14 控制台更新、11-22 AWS 合作；[Models](https://www.anthropic.com/news/models) 未见本窗事件。 | 受阻 | 当前 Research 前页未到本窗，无独立逐日快照。 |
| SRC-GOOGLE-AI | [DeepMind News p8](https://deepmind.google/blog/page/8/) 中 11 月两条属暂缓科学方向；[Google Research Blog 11 月页](https://research.google/blog/2024/11/) p1 从 11-19 跨到 11-14；对两个出版目录做本窗主线定向补查。 | 受阻 | Blog 有界，论文目录未还原为日级快照；用户暂停的具名材料未检查。 |
| SRC-META-AI | [FAIR Publications p12](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=12) 跨 11-19 至 11-14；[Meta AI Blog p13](https://ai.meta.com/blog/?page=13) 跨 12-06 至 11-13。两个目录切片均无本窗条目。 | 已检查 | 无。 |
| SRC-QWEN | [Blog RSS](https://qwenlm.github.io/blog/index.xml) 按 `pubDate` 转北京，11-15 长上下文与 11-28 QwQ 夹住窗口。 | 已检查 | 无；只覆盖公开 feed。 |
| SRC-DEEPSEEK | [News](https://www.deepseek.com/en/news/) 2024 段从 R1-Lite-Preview 11-20 到 V2.5 09-05；[API Change Log](https://api-docs.deepseek.com/updates/) 的相邻日期为 12-10、09-05。 | 已检查 | 无；只覆盖公开 News 与 API 记录。 |
| SRC-MOONSHOT | [开放平台发布史](https://platform.kimi.com/blog/posts/changelog) 11-04 到 12-02；[MoonshotAI](https://github.com/MoonshotAI) 可见仓按创建日期从 2024-07-30 跨到 2025-01-19。 | 受阻 | 发布史与新仓切片均无本窗事件，不代替当时 Blog 完整快照或已有仓的事件史。 |
| SRC-TENCENT-HUNYUAN | 依当前暂停授权，不打开研究入口、原件或镜像。 | 受阻 | 整源及不可分材料待用户恢复授权。 |
| SRC-ZAI | [研究目录](https://www.zhipuai.cn/zh/research) 当前前页、[官方沿革](https://www.zhipuai.cn/zh/about) 2024-10 到 12、[发布说明](https://docs.z.ai/release-notes/new-released) 和 GLM 主题定向检索；未定位到本窗原件。 | 受阻 | 无日级 Research 归档，不能由月级沿革推断逐日零发布。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers/) 英文 2024 p0 从 DSTC 11-20 跨到 LSH-MoE 11-13；[技术博客](https://seed.bytedance.com/en/blog/) 英文年切片 p0 两条夹住、p20 空且结束；结论只及英语可见目录，不把目录日当首次公开日。 | 已检查 | 无。 |
| SRC-BAIDU-ERNIE | [文心技术博客](https://ernie.baidu.com/blog/zh/) 当前条目未达 2024；改以官方[千帆平台更新记录](https://bce.bdstatic.com/p3m/ai-doc/online/WENXINWORKSHOP/ai-doc/WENXINWORKSHOP/page-data/Dlfmc9dxj/page-data.json) 2024-11 段与 [ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases) 补查，千帆记录日期从 11-20 跨到 11-14。 | 受阻 | 平台日志不能代替历史技术博客日级档案。 |
| SRC-XIAOMI-MIMO | [XiaomiMiMo 官方组织仓](https://api.github.com/orgs/XiaomiMiMo/repos?sort=created&direction=asc&per_page=100) 最早可见项目 MiMo 创建于 2025-04-26，与 [MiMo 模型档案](https://huggingface.co/XiaomiMiMo/MiMo-7B-RL) 相互印证，目标时期尚无这个公开研究源；不推断小米其他研究线。 | 不适用 | 无。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent 技术博客](https://agent.minimax.io/docs/techblog) 当前页与模型/生成/Agent 当期定向补查；可核 [Video-01 2024-08-31](https://www.minimax.io/news/Video-01)、[MiniMax-01 2025-01-15](https://www.minimax.io/news/minimax-01-series-2)，未定位本窗原件。 | 受阻 | 未取得可回放的 2024-11 日级技术目录。 |
| SRC-ARXIV | [2024 官方公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md) 与前后官方列表存档；本窗无例行公告批次，以 DataCite 登记前后正对照作旁证；不支持全球首公开结论。 | 已检查 | 无。 |

未触发按需来源的额外扫描；不扫描每周组，不使用 arXiv Catchup。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无。窗外锚点不入候选表、不评分；也不以目录不全为零命中。

## 4. 证据与知识整合

本窗无候选进入证据审阅，故无可采用的机制或反证，也无 Books 修改。arXiv 公告日证据见[发现记录](../_sources/daily-20241118/DISCOVERY.md#arxiv-公告边界)，只用于覆盖与日期归属。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在各项所列条件实际变化时定点重开。

- 本窗终态保留项（历史目录）：§2 各机构的历史档案缺口及已尝试入口分别列出，现有原始入口及定向补查未带回本日主线事件。仅在取得对应来源的 11-17 带日期原始目录/公开正文（含可验证存档），或具体发布身份及可靠日期时，重开该来源的 §2、§3；当前不作正面证据、不进 Books，也不作无遗漏断言。
- 本窗终态保留项（授权）：腾讯混元整源及不可分材料、指定 Google/OpenReview 条目 `FDruZlKWUb` 按用户决定未处理。仅当用户恢复授权且有落窗原证时定点重开；不屏蔽其余可分的 Google 来源。

## 6. 复核

复核者：主任务独立日级复核（非报告作者）。

结论：通过

核对美东公告日程、前后两个原始榜页及北京自然日换算；检查本窗 DataCite 登记为零且相邻公告的控制值为正，此字段不等于公告。回读 OpenAI、Qwen、Seed、Google Research 和百度原始日期切片，抽查窗外发布与保留项。校准时纠正纽约本地窗口为 11-16 11:00～11-17 11:00；固定来源的历史分片缺口明确记受阻。可核范围内无候选和 Books 修改，不把缺失目录当零发布。V3 结构与空白另行检查。
