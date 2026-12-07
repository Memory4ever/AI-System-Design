# Daily Research — 2024-08-12

**规范：** V3
**窗口：** 2024-08-11 ～ 2024-08-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T04:24:48+08:00

## 1. 结论

在已核实的北京时间周日窗口内，没有通过准入的新研究或版本事件：0 个候选，0 个证据审阅家族，Books 无修改。arXiv 的周末回放仍是周五公告；这是公告批次的结论，不代表其他发布渠道当天没有活动。

Meta 当日列出的 MuTox 正式发表并未新增长期结论：30 语种的标注范围与修订后的基线对照已写入 6 月精确 v2 PDF；同版本摘要页仍是早稿摘要。Google Gemma Scope 的两组权重在本窗有上传记录，但尚不能确定当天对外可用；单独隔离，不当成已发布产物或零命中。

## 2. 来源覆盖

逐入口、停止位置及原始证据见[当天发现记录](../_sources/daily-20240812/DISCOVERY.md)。未扫描每周来源；按需仅核对已有的 ACL 线索与 Gemma Scope 精确产物。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与[官方 RSS](https://openai.com/news/rss.xml)中的 8 月目标日；夹点为 08-08 System Card 和 08-13 SWE-bench Verified。定点核毕当日 Google Drive Cookbook。 | 已检查 | Cookbook 是既有 Actions 的接入示例，不是新的工具协议。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [News](https://www.anthropic.com/news) 已载日期字段及目标日检索；核对 08-08 研究相关原件，本窗未见同主题原始发布。 | 已检查 | 仅说明已载目录及目标日检索所见。 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/)、[Google Research Publications](https://research.google/pubs/) 的日期补线与 [Google Research 8 月归档](https://research.google/blog/2024/08/)；定点核 Gemma Scope 两组权重。 | 受阻 | 有 08-11 权重上传，但公开可取日期未确证，见 §5。 |
| SRC-META-AI | [FAIR 2024 段](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=13)核 08-11 的 MuTox 与 LM Transparency Tool；沿作者页核正式版和早期精确原稿。 | 已检查 | 两项正式发表均未见实质增量，见 §4。 |
| SRC-QWEN | [官方博客](https://qwenlm.github.io/)及[博客 RSS](https://qwenlm.github.io/blog/index.xml)日期条目；Qwen2-Math 与 Qwen2-Audio 分别落在 08-08、08-09 BJT。 | 已检查 | 无。 |
| SRC-DEEPSEEK | [官方站](https://www.deepseek.com/)及[版本记录](https://api-docs.deepseek.com/updates/)日期段，08-02 至 09-05 的相邻记录间未见窗口内材料。 | 已检查 | 无已知具名遗漏。 |
| SRC-MOONSHOT | [Kimi 平台更新](https://platform.kimi.com/blog/posts/changelog) 07-31→08-28 及 [MoonshotAI](https://github.com/MoonshotAI) 定点补线。 | 已检查 | 历史页面所载范围内未见当窗具名原件。 |
| SRC-TENCENT-HUNYUAN | 本次暂停且未授权恢复；未打开暂停入口或不可拆分的替代内容。 | 受阻 | 按用户暂停；本任务不恢复，不把未查记为无结果。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[官方发布记录](https://docs.z.ai/release-notes/new-released)及 [zai-org](https://github.com/zai-org) 目标日期、GLM/训练与推理主题定点补线。 | 已检查 | 当前目录不能证明 2024 全历史覆盖；未发现需恢复的具名当窗原件。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers) 2024 切片游标 0→20→40（末页）；[研究入口](https://seed.bytedance.com/en/research)与中英博客首段、目标日补线。 | 受阻 | 论文实际返回 47 条，目录声称 52 条；博客游标 20 无列表字段。登记不完整，见 §5。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[文心千帆历史更新 2024 年 8 月](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年8月)和 [ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases)；历史段相邻日期为 08-08 与 08-14。 | 已检查 | 无已知具名遗漏。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)与 [GitHub 组织最早可见仓库](https://api.github.com/orgs/XiaomiMiMo/repos?type=public&sort=created&direction=asc&per_page=3)均指向 2025 年技术项目。 | 不适用 | 该研究入口尚未进入 2024 年窗口。 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)、[中文技术博客](https://www.minimaxi.com/blog)（重定向至 `www.minimax.cn/blog`）、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)及 GitHub 最早可见仓库的目标日补线；可恢复技术记录锚点为 2025-01 MiniMax-01。 | 已检查 | 未见具名当窗原件；不据当前目录推断 2024 全站无材料。 |
| SRC-ARXIV | [当窗 CS New](https://web.archive.org/web/20240810161914id_/https://arxiv.org/list/cs/new) 与相邻回放同一 CDX digest，原榜为 Friday 08-09（294/43/241）；官方时代日程与当日 DataCite 登记旁证，不扩扫旧榜。 | 已检查 | 无本窗新常规 CS 公告批次；不外推为作者首发零命中。 |
| 表外：[ACL 2024](https://2024.aclweb.org/program/) | 会期开始线索触发定点核查：08-11 是教程与接待；首个主会和 Findings 论文场次从 08-12 开始。只核日程和具名 MuTox 正式稿。 | 已检查 | 会期、报告日和论文首公开日期不是同一个字段；没有逐篇倒填会期首日。 |
| 表外：[Google Gemma Scope Hugging Face](https://huggingface.co/google/gemma-scope) | 对两组具名权重核固定卡片、文件树、提交、主卡链接差异和归档卡片索引。 | 受阻 | 与 SRC-GOOGLE-AI 同一日期缺口，不重复计数。 |

## 3. 候选与判断

无。MuTox 是已有内容的正式发表；Gemma Scope 权重日期未过准入，保留在 §5。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

本窗无入选项或 Books 改动。边界核对：[Meta 的 MuTox 条目](https://ai.meta.com/research/publications/mutox-universal-multilingual-audio-based-toxicity-dataset-and-zero-shot-detector/)标注 08-11，指向 [ACL Findings 正式版](https://aclanthology.org/2024.findings-acl.340/)。[1 月 v1](https://arxiv.org/pdf/2401.05060v1)不代表 8 月前的最新证据；[6 月 v2 正文](https://arxiv.org/pdf/2401.05060v2)摘要、§4–6 和表 4–6 已给出相同的 30 语种标注范围、强文本基线对照与词表基线评估。独立指标不能互换，标注覆盖也不等于分类器架构的适用语种；其价值已在早版本形成，不因 Meta 目录更新重新计入。

[Meta 的 LM Transparency Tool 条目](https://ai.meta.com/research/publications/lm-transparency-tool-interactive-tool-for-analyzing-transformer-language-models/)也标 08-11。与 [4 月 arXiv v1](https://arxiv.org/pdf/2404.07004v1)对照，[ACL 演示稿](https://aclanthology.org/2024.acl-demos.6.pdf)延续同一 decoder 信息流与组件归因可视化；新增版式或收录没有可独立采用的新方法或对照。仅定点补核此家族，不重跑当日审阅。

## 5. 缺口与下一步

- **本窗终态保留项：Gemma Scope 两组 artifact 的首次对外可用日期**。对 [9B IT residual SAE](https://huggingface.co/google/gemma-scope-9b-it-res) 与 [2B PT MLP transcoder](https://huggingface.co/google/gemma-scope-2b-pt-transcoders) 查到 08-11 BJT 的权重上传；但上传/许可提交不证明当时外部可获取，且 2B 卡当日仍提示上传中。现有主卡新增链接与 Wayback 返回的最近卡片快照均落在 08-12，不能反推 08-11 已可访问。只有取得能锚定到 08-11 BJT 的作者公开公告、托管方公开可见性记录，或当时可匿名访问的权重/文件树存档，才在[发现记录的定点位置](../_sources/daily-20240812/DISCOVERY.md#gemma-scope-权重日期)重开。不用于候选、Books、无遗漏或机制效果断言；不改变 07-31 基础 SAE 发布、已有 PDF 升级或另窗 arXiv 公告的归属。
- **本窗终态保留项：Seed 2024 目录响应计数与实收不一致**。[2024 论文目录接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)结束时已返回 47 条、`total=52`，中英博客较早游标也未返回列表。现有载荷不能区分未公开过滤、目录统计口径与实际条目缺失；这是来源限制，不据差额宣布有五篇漏审或当天零命中。取得官方带日期的完整目标日目录、自带日期与原件的目标日发布，或能解释计数边界的官方元数据，就仅在[当日入口表](../_sources/daily-20240812/DISCOVERY.md#每日入口与停止范围)重开相关位置。
- **授权排除：Hunyuan**。按用户暂停保持不查；不为本日报启用暂停入口或替代内容，不支撑覆盖判断。

## 6. 复核

复核者：`root`（非本文作者）
结论：通过

复核者随后按 FAIR 历史分页补核另一 08-11 条目 LM Transparency Tool，取回 4 月精确 PDF 和 ACL 演示 PDF，比较工具的算法与实例，关停重复出版，不改变候选和 Books 决定。

独立检查 14 条每日路线的日期/停止点及两条定点补线；原始当窗 CS 回放直接复查为 Friday 08-09、294/43/241，DataCite 同窗登记为 0。核了 MuTox 6 月精确 PDF 与 ACL 正式摘要的 30 语种和强基线对照、ACL 场次日期及 OpenAI Cookbook 排除理由。复查了两条 Gemma Scope 固定历史树的代表状态，确认上传与匿名公开未混同，并验收 Seed 目录未闭合、MiniMax 域名重定向及暂停源的显式边界。抽检限这些具名原件、目录范围和排除理由；没有逐条验证窗外旧榜或整届会议。0 候选、无 Books 改动；通过不代表历史来源处处完整。

机器校验：V3 结构与一致性通过；Markdown 变更范围及空白检查通过。机器校验不替代语义复核。
