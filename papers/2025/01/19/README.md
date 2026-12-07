# Daily Research — 2025-01-19

**规范：** V3
**窗口：** 2025-01-18 ～ 2025-01-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T11:25:00+08:00

## 1. 结论

在可核验的许可来源中，未确认 1 月 18 日（北京时间）有满足日期和贡献门槛的公开研究事件。候选 0，标准/深入审阅 0，无 Books 改动；部分历史日档与授权排除仍是覆盖限制，不算零命中或完整覆盖。

当日不含 arXiv 常规公告批次。较容易误收的线索包括：`MAPS` 的 18 日是提交日，且验证限于电路物理题；`ComplexFuncBench` 当前可见的首批 Git 提交时间早于窗口，但不能据此认定公开日，能限定的 arXiv 公告日则晚于窗口；`MiniMax-01` 和 `Kimi k1.5` 的官方日期分别是 15 日和 20 日。原始查询、停止位置和筛选依据见[本日来源记录](../_sources/daily-20250119/DISCOVERY.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/news/research/) 当前分页未下探到本窗；[ChatGPT release notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) 17 日 UI 更新无新增机制；[API Changelog](https://developers.openai.com/api/docs/changelog) 1 月下一条是 21 日，Operator 是 23 日。 | 受阻 | Research 历史日档未恢复；发布日志不是其替代。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 当前目录未覆盖目标月；[Alignment Blog](https://alignment.anthropic.com/) 一月笔记的[原件](https://alignment.anthropic.com/2025/reward-hacking-ooc/index.html) 明示 21 日。 | 受阻 | 其他 Research 栏目的当日历史切片未恢复。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/) 在 17 日和 22 日间无 18 日条目；[Google Research 一月 Blog](https://research.google/blog/2025/01/) 列 16、22、23 日；[论文目录](https://research.google/pubs/?year=2025) 仅恢复年级入口。 | 受阻 | Google Research 论文日档未恢复，且指定 Google/OpenReview 家族不在授权范围。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 与 [AI at Meta Blog 第 12 页](https://ai.meta.com/blog/?page=12)，同页一月日期从 16 日跳到 22 日；定点补查 FAIR 模型/系统公开发布。 | 已检查 | 未发现窗内候选；只覆盖所列原始入口。 |
| SRC-QWEN | [Blog 第 4 页](https://qwenlm.github.io/blog/page/4/) 目录时间从 PRM 的 14 日跳到负载均衡的 21 日（均为 `+0800`）；组织建仓日期补检首批无命中。 | 已检查 | 无。 |
| SRC-DEEPSEEK | [Change Log](https://api-docs.deepseek.com/updates/) 从 12 月 26 日 V3 到 1 月 20 日 R1；V3 项目 release 与主线 commit 窗口子段未见事件。 | 已检查 | 无。 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog) 可见档从 2024-09-02 跨到 2025-02-17；[作者研究博客](https://www.kimi.com/blog/) 标 k1.5 为 20 日，GitHub 建仓和含报告提交亦均不在窗。 | 已检查 | 无。 |
| SRC-TENCENT-HUNYUAN | 本次授权排除整源；未查询、重试或换入口。 | 受阻 | 授权不覆盖，不计零结果。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released) 与 GLM 项目；Z.ai、THUDM 定点组织查询完整首批各一条，`ComplexFuncBench`、`THUDM/T1` 都无已核窗内事件。 | 受阻 | 现行动态论文目录的当日切片未恢复。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers) 默认与 `?year=2025` 都仅返回 2026-09 至 11 的首批 19/299 条；官方 Seed Edge 是 23 日，近窗项目建仓索引首批无命中。 | 受阻 | 缺 2025-01-18 的官方论文与博客历史切片。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 及[研究目录](https://ernie.baidu.com/zh/research/)，后者最早可见 2025-06-30；[ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases) 同样未回到一月。 | 受阻 | 缺覆盖本窗的旧技术归档，不等于无当日发布。 |
| SRC-XIAOMI-MIMO | [MiMo 站](https://mimo.xiaomi.com/) 与[项目组织元数据](https://api.github.com/orgs/XiaomiMiMo)（2025-04-19 建立）、[首个模型仓库](https://api.github.com/repos/XiaomiMiMo/MiMo)（2025-04-26）。 | 不适用 | 未见窗口内已存在的公开 MiMo 研究入口；不推断内部起点。 |
| SRC-MINIMAX | [中文研究目录](https://www.minimaxi.com/blog)、[英文公告](https://www.minimax.io/news/minimax-01-series-2) 均将 MiniMax-01 归于 15 日；代码项目无窗内 release/commit；Agent 专栏现为 Code Research。 | 已检查 | Agent 专栏未提供一月旧档；没有据此宣称单独专栏的历史覆盖。 |
| SRC-ARXIV | [当年公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)、[DataCite](https://api.datacite.org/dois) 两段 UTC `registered` 为 0/0，邻批对照 737/603；检查 12 分类月入口、代表 v1/v2 与历史公告补线。见[原始查询](../_sources/daily-20250119/DISCOVERY.md#arxiv-窗口初证供准入复核)。 | 已检查 | 常规批次可排除；未恢复历史例外和替换的逐日公告档，Atom 主题查询 403，不由零登记推断无例外。 |
| 补检：[Hugging Face Papers](https://huggingface.co/api/daily_papers?date=2025-01-18) | 指定推荐日 API 为 `[]`；另循近窗索引线索核回 `MAPS` 的原始提交与 DOI 登记。 | 已检查 | 推荐、索引日期不是原始公开日。 |

按需源未触发：[ICLR 2025](https://iclr.cc/Conferences/ICLR2025/Dates) 目标批次决定在 22 日 AoE；没有其余已识别的窗内会议发布、评估轮次、重要协议或版本触发，也没有用 Weekly 来源重新扫描。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无已确认候选。排除与覆盖缺口不进入候选表、不评分。

## 4. 证据与知识整合

arXiv 当时公布的常规批次为美东周日到周四 20:00。窗口转换为当地周五 11:00 至周六 11:00，前后常规批次分别落在北京 1 月 17 日和 20 日。按官方发号规则和 DataCite 登记时间，只在最早批次及最晚登记同日时才能将某一 v1 公告限定到该日；窗内零登记本身不证明零公告，也不能识别已发 ID 的修订。`MAPS` 只验证了日期和项目范围；`ComplexFuncBench` 的 20 日组合归属仅针对 arXiv 事件，不当作其全部渠道首公开日。详见[原始字段、具名证据和停止点](../_sources/daily-20250119/DISCOVERY.md)。

没有当窗证据支撑新的长期判断，故无 Books 写入，也不把邻日事件借入以填补知识条目。

## 5. 缺口与下一步

以下为**本窗终态保留项**，不用于正面证据、Books 或无遗漏断言，亦不支持性能或安全保证。取得相应原件才定点重开：

- OpenAI、Anthropic、Google Research、Z.ai、ByteDance Seed、ERNIE：见上表各官方入口与[停止位置](../_sources/daily-20250119/DISCOVERY.md#机构入口与停止位置)。只在并入确切原始日档、当时快照或具名官方发布（带足以归属北京时间 1 月 18 日的公开日期）时重开相应来源，不以当前首页和历史索引未命中替代。对 MiniMax Agent 专栏同样只在恢复本窗专栏原档或明确具名技术发布时补查。
- arXiv 例外：若出现同窗的官方例外批次/替换清单、具体版本发布原件，或经官方发号规则与可靠登记上界可把同一精确 v1 的公告日限制在本窗，则只重开该条。现有 403、月表无法按日分段和历史快照未恢复，都不作为零公告证据。
- 授权隔离：`SRC-TENCENT-HUNYUAN` 整源及 Google/OpenReview `FDruZlKWUb` 家族未查询、重试或通过替代入口验证。只有明确新增授权才可能重开；不将用户限制当成访问故障或无命中。

窗外线索不属于本日：已确认官方公告 `MiniMax-01`（1 月 15 日）、`Kimi k1.5` 与 `DeepSeek-R1`（1 月 20 日）、`ComplexFuncBench` 的 arXiv v1 公告（1 月 20 日）、Anthropic 一月安全笔记（1 月 21 日）；分别只交真实归属窗口判断，未在本日完成审阅。

## 6. 复核

复核者：`/root`（独立于本日作者 `/root/jan19_author`）
结论：通过

独立复算北京时间自然日和 DataCite 窗内两段 0/0、邻批 737/603，对照当年官方发号及公告日程；两段零登记不证明零例外或无重要修订。核对全部 14 个每日入口的停止点，回抽机构的日期夹持、主线范围和官方版本记录；复核 `MAPS`、`MiniMax-01`、`Kimi k1.5`、`ComplexFuncBench`、`THUDM/T1` 与 `CodeSmellEval` 的排除理由，修正了 Git 的提交可见性措辞。无拟入选项或 Books 写入；未打开授权排除材料，也不宣称完整历史日档。V3 机器校验通过，仅作结构检查。
