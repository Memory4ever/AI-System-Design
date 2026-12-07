# Daily Research — 2025-06-09

**规范：** V3
**窗口：** 2025-06-08 ～ 2025-06-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T21:24:00+08:00

## 1. 结论

本窗确认有作者发布：BIRD-CRITIC 放出 530 题的 PostgreSQL 预览集。它扩展了同一 SQL 方言下的测试人口，但此前的 Flash 与 Open 版本已经使用状态重放、按题执行判分与清理；当天的卡片没有提供能够把变化归因于新判分协议或新设计边界的对照。另一条针对 Apple 推理评测的评论补充了一个删节轨迹，但不足以区分“没按所要求的路径执行”和“不能执行”。两条都保留在筛选记录，不作为正面证据。

通过贡献筛选且确认归属本窗的家族 0，证据审阅完成 0，Books 修改 0。arXiv 正常公告没有落在本窗，并不意味着其他渠道没有作者发布。腾讯混元未访问；智谱旧 Research 目录存在独立的覆盖限制。

## 2. 来源覆盖

[当日查询、日期依据及具名筛选](../_sources/daily-20250609/RESEARCH_20261122.md)记录每个入口的停止点。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research → Index 定向核 06-07～09；[官方更新日志](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)回查 06-04、06-07 高级语音、06-10 o3-pro 相邻段。没有适合本窗的模型或系统研究事件。 | 已检查 | 无 |
| SRC-ANTHROPIC | Research / Newsroom 及对齐、可解释性站内定向；核 06-06 公告和 06-20 研究，未识别本窗主线发布。 | 已检查 | 无 |
| SRC-GOOGLE-AI | DeepMind News 第 7 页的 2025 年 6 月区段、[Google Research 2025-06](https://research.google/blog/2025/06/)和 Publications 定向；06-06 trip planning 为窗外，未识别 06-08 主线事件。 | 已检查 | 无 |
| SRC-META-AI | Research / 机构 Publication 索引定向查语言、开放模型与 world model；定点查到 [V-JEPA 2 主发布](https://ai.meta.com/blog/v-jepa-2-world-model-benchmarks/) 06-11，未见 06-08 增量。 | 已检查 | 无 |
| SRC-QWEN | [Blog 历史第 2 页](https://qwenlm.github.io/page/2/)读到 Qwen3 Embedding 06-05 与 VLo 06-26 相邻段；未见本窗发布。 | 已检查 | 无 |
| SRC-DEEPSEEK | Research / News 及[官方 API 变更链](https://api-docs.deepseek.com/news/news250528/)；R1-0528 为 05-28，下一模型事件 V3.1 在 08 月；未识别本窗机制变更。 | 已检查 | 无 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)读 05-06～07-11 相邻段，官方仓定向查 Kimi Researcher 06-20、Kimi-VL 06-21；未识别本窗发布。 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 按用户要求停止，无请求、搜索或替代入口访问。 | 受阻 | 未验证本窗官方发布。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)历史索引请求未返回可读目录；检查官方模型更新页、GLM-V 发布链和 06-07～09 新仓，未识别本窗事件。 | 受阻 | 替代官方入口不保证旧 Research 目录历史覆盖。 |
| SRC-BYTEDANCE-SEED | Research / Publications 以 06-07～09、语言/视觉生成/Agent/Infra 定向；[SeedEdit 3.0](https://seed.bytedance.com/en/seededit) 06-06，[Seedance 1.0](https://seed.bytedance.com/en/public_papers/seedance-1-0-exploring-the-boundaries-of-video-generation-models) 06-11。检查相关日期后停止，不遍历现行目录。 | 已检查 | 无 |
| SRC-BAIDU-ERNIE | 技术博客及官方仓公告定点；ERNIEKit v1.0 的月级条目已由 [06-30 同组件发布公告](https://github.com/PaddlePaddle/ERNIE/discussions/936)定界，未确认本窗其他机制发布。 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | 官方 Paper/Blog 的 MiMo、MiMo-VL 技术报告段和 MiMo-VL 官方仓发布说明；对应报告为 05-12、06-04。 | 已检查 | 无 |
| SRC-MINIMAX | 中英文博客、Agent Tech Blog 和官方仓定向核 06-07～09；相邻线索为 06-05 产品案例、[M1](https://www.minimax.io/news/minimaxm1) 06-16，无本窗主线事件。 | 已检查 | 无 |
| SRC-ARXIV | 历史公告规则与具名 v1/DataCite 联合核对前后批次，06-08 BJT 无常规公开批次。见[日期边界与补检](../_sources/daily-20250609/RESEARCH_20261122.md#arxiv-日期边界与补检)。 | 已检查 | 无 |
| 补检：[arXiv API](https://export.arxiv.org/api/query) | 三组主题提交查询返回 400；缩小到 cs.CL + transformer 后超时。 | 检索受限 | 无可用 API 提交样本，不用于零命中判断；正常公告日判断另有原件。 |
| 表外：[BIRD-CRITIC](https://bird-critic.github.io/) | 06-08 预览集上传、同日数据卡、Flash/Open 旧卡定点比对；确认新 artifact 事件，贡献筛选不入。 | 已检查 | 无 |
| 表外：[Apple ML Research](https://machinelearning.apple.com/research/illusion-of-thinking) | 原文与同期 PDF 直链定位可见时间的上界，未迁入本窗。 | 已检查 | 无 |
| 表外：[Sean Goedecke 的原始评论](https://www.seangoedecke.com/illusion-of-thinking/) | 定点读原始测试片段、阈值论点与补记反例；未取得可独立验证阈值的对照。 | 已检查 | 无 |
| 补检：[HF Daily Papers](https://huggingface.co/papers) | 日期 API 单页：06-07、06-08 各返回空数组，06-09 返回 24 项；后者仅按主题检查日期邻近线索，键值不作公开日。 | 已检查 | 无 |

未发现按需清单内的当日触发；BIRD 的发布按表外作者源处理，未将后续会议发表回填到本窗。未扫描每周来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

无当窗候选，无 Books 写入。日期核验、同家族早期版本对照和设计反证关闭见[筛选依据](../_sources/daily-20250609/RESEARCH_20261122.md#具名筛选与设计反证)，不把这些排除项计成候选或全文审阅。

## 5. 缺口与下一步

无未处理的本窗可执行事项。arXiv API 的 400 与缩小查询后的超时只限制补充检索；HF 空数组也不用于认定 arXiv 当日没有公开批次。

本窗终态保留项不用于正面证据、Books 或无遗漏断言：

- **SRC-TENCENT-HUNYUAN**：遵守用户停止指令，没有执行任何入口或替代访问；不据此作零发布判断。重开条件：用户主动提供准许采用的对应日期原始材料，或明确撤销该限制；届时只核 06-08 本窗。
- **SRC-ZAI**：[官方 Research 目录](https://www.zhipuai.cn/zh/research)此次未返回可读历史结果；官方发布页与作者仓只能核已知发布，不能补出研究目录 06-08 收录项。重开条件：取得该日完整官方索引切片、带独立日期的研究原件或等价官方归档，定点核此来源。

窗外归属：Apple *The Illusion of Thinking* 同期直链证实在本窗前已可见，不凭第三方链接反推首发自然日；正文确切历史首发日继续留在已有跨界停点。PartCrafter、STARFlow、3DFlowAction 和 MORSE-500 的 arXiv 公告约束落在 06-09 BJT；没有据此证明全球首发。仅作为相邻日期的定点恢复线索，不扩日报窗口。

## 6. 复核

复核者：Codex 主协调代理 `/root`（非本日报作者）

结论：通过

独立 PRE 与 DAY 回读了实际来源记录和报告。复核覆盖主要拟入选后关闭的 BIRD-PG：确认 06-08 BJT 发布，比较 05 月与当日数据卡的评测和清理定义，未见可归因的新评测机制。设计反证项另核 Goedecke 原始删节轨迹、Apple 原文在本窗前可见的上界，以及 v1 不能按提交日归属。分层抽检了 arXiv 公告边界、Google/OpenAI 相邻来源和 ERNIEKit 月级信息对应的官方发布，未把范围外目录或未访问的源算作全量通过。无候选、无 Books 写入；源查询 400/超时和历史目录缺口已分开记录。

V3 结构、两份文件的 Markdown 引用与空白检查通过；机器结果不代替语义复核。
