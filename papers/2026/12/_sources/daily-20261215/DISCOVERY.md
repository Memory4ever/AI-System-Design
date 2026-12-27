# 北京 2026-12-14：来源恢复与首批准入

日报日期 2026-12-15；只检查北京 12-14。时间戳换算区间 UTC `[2026-12-13T16:00:00Z, 2026-12-14T16:00:00Z)`。2026-12-25 21:05–21:10 +08:00 启动补跑，无既有同日报或单日停点。没有扫周频来源；不使用 arXiv Catchup，也不查询已暂停的混元及替代入口。

## 尚存原始档与当前复取

- [同期缺窗取证](../../../weekly/_sources/weekly-2026-W51/DEC14.md)：原按 12 类 `recent?show=2000` 读到 12-14 段实际末项，并以 OAI 对照。复用这一日已经保存的来源取证，不以周报候选、摘要或分数代替日报准入；同一个已有效审阅的精确版本可定点去重。
- 2026-12-25 再取 [OAI-PMH](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&set=cs%3Acs%3ADC&from=2026-12-14&until=2026-12-14)，`set=cs:cs:<分类>`，from=until=2026-12-14，12 类各一页，无有效续页 token。当前 CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 记录数为 137/348/48/352/258/133/23/8/3/10/32/29；较同期档少的记录不能用这次结果覆盖，datestamp 是可变元数据修改日，不是确版公告。查询 API 的 [cs.CL 一条边界测试](https://export.arxiv.org/api/query?search_query=cat%3Acs.CL%20AND%20submittedDate%3A%5B202612101900%20TO%20202612111859%5D&max_results=1)可读但按提交字段，不用它替代同期公告段；月列表同样只作定位。
- 以项目主题做标题定位与查漏：模型架构、上下文、token/量化、训练及能力回归；并行、缓存、GPU 运行时、调度与资源；Agent 工具、记忆及检索；多模态证据、生成、VLA 和世界状态。宽榜不逐项入审核。OAI 先限 2612 及 12-10/11 UTC 提交切片定位拟与日报窗相交的候选，再读具名完整题摘；该筛只用于补检，不能排除更早提交后的延迟首发或其他重要替换。
- [arXiv 官方公告和发号](https://info.arxiv.org/help/availability.html#announcement-schedule)：周四 14:00 至周五 14:00 EST 提交最早在周日 20:00 EST 公告，12-13 的这一时点为 12-14 01:00Z，即北京 09:00。最终 arXiv ID/DOI 在公告时才分配；对确版 v1 用 `registered` 作最晚界，核 DataCite `arxiv.content`、`findable` 与精确 DOI，[created 不代替 registered](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)。这只界定 arXiv 实际公开的日期范围，不证明全球首公开。当前检索未发现 12-13 周日公告延期线索。

## 首批（完整题摘）与校准

| 精确原件 | 原样提交时戳（UTC） | 该 DOI 原样 registered（UTC） | 初步设计问题及校准后去向 |
| --- | --- | --- | --- |
| [Manifold Recrystallization](https://arxiv.org/abs/2612.17909v1)／[登记](https://api.datacite.org/dois/10.48550/arXiv.2612.17909) | Fri, 11 Dec 2026 03:05:17 | 2026-12-14T05:15:32.000Z | SFT 的 held-out NLL 与旧能力退步可能脱钩 → 应用能力配对和固定模型轨迹单测，不从几何阈值外推。入选。 |
| [DartMoQP](https://arxiv.org/abs/2612.18252v1)／[登记](https://api.datacite.org/dois/10.48550/arXiv.2612.18252) | Fri, 11 Dec 2026 09:54:20 | 2026-12-14T05:23:17.000Z | 最初拟以无新增在线状态排除，独立校准指出离线权重压缩并不需要改变 runtime：按量化器对应的误差代理，让结构剪枝与低位编码在同预算竞争。转入确版审阅；单测分配问题，不外推通用加速。 |
| [LiveSpace](https://arxiv.org/abs/2612.18693v1)／[登记](https://api.datacite.org/dois/10.48550/arXiv.2612.18693) | Fri, 11 Dec 2026 15:32:14 | 2026-12-14T05:33:12.000Z | 最初拟作两路检索组合排除；校准要求固定回答输入预算，查持久空间实体与时间索引各自带来的差额，以及是否只是更昂贵预处理的替代解释。转入定点判断。 |

三项均只有 v1（当前版历史），最早界皆为 12-14 01:00Z；三个上界也均在北京时间 12-14。未用 Created、索引日期或提交日直接定公开日。独立首批校准者 `/root`：读三项确版完整摘要；改正把无在线状态当离线压缩排除、把有预算对照的空间记忆直接当模块堆叠的初判。其余共同受影响的权重表示与持久记忆采用同一比较标准，未扩大为全分类深读。

## 新增候选日期凭据

使用官方摘要/版本历史或 [OAI Raw GetRecord](https://oaipmh.arxiv.org/oai?verb=GetRecord&metadataPrefix=arXivRaw&identifier=oai%3AarXiv.org%3A2612.17562) 同一确版的提交原字段。以下全部在周四 14:00–周五 14:00 EST 内提交且只有 v1；发号最早界为 12-14 01:00Z。注册原件 `data.relationships.client.data.id` 为 `arxiv.content`、`data.attributes.state` 为 `findable`，原样 `registered` 是最晚界。这些区间完整落在同一个北京 12-14，`scripts/arxiv_publication_date.py` 按原始 JSON 重算全部 25 项通过；另有同日但非新贡献的 18701（见下）。不将数字排序或 DOI Created 当成公开事件。标题、确版 DOI 为同一材料身份；针对有具名早稿线索的项另做比较。

| arXiv 确版 | v1 提交，UTC/GMT | 精确 DOI：registered |
| --- | --- | --- |
| [2612.17909v1](https://arxiv.org/abs/2612.17909v1) | Fri, 11 Dec 2026 03:05:17 | [2026-12-14T05:15:32.000Z](https://api.datacite.org/dois/10.48550/arXiv.2612.17909) |
| [2612.18252v1](https://arxiv.org/abs/2612.18252v1) | Fri, 11 Dec 2026 09:54:20 | [2026-12-14T05:23:17.000Z](https://api.datacite.org/dois/10.48550/arXiv.2612.18252) |
| [2612.18693v1](https://arxiv.org/abs/2612.18693v1) | Fri, 11 Dec 2026 15:32:14 | [2026-12-14T05:33:12.000Z](https://api.datacite.org/dois/10.48550/arXiv.2612.18693) |
| [2612.17562v1](https://arxiv.org/abs/2612.17562v1) | Thu, 10 Dec 2026 19:07:16 | [2026-12-14T05:07:47.000Z](https://api.datacite.org/dois/10.48550/arXiv.2612.17562) |
| [2612.17704v1](https://arxiv.org/abs/2612.17704v1) | Thu, 10 Dec 2026 21:46:06 | [2026-12-14T05:10:54.000Z](https://api.datacite.org/dois/10.48550/arXiv.2612.17704) |
| [2612.17637v1](https://arxiv.org/abs/2612.17637v1) | Thu, 10 Dec 2026 20:34:10 | [2026-12-14T05:09:25.000Z](https://api.datacite.org/dois/10.48550/arXiv.2612.17637) |
| [2612.18054v1](https://arxiv.org/abs/2612.18054v1) | Fri, 11 Dec 2026 06:54:00 | [2026-12-14T05:18:48.000Z](https://api.datacite.org/dois/10.48550/arXiv.2612.18054) |
| [2612.18371v1](https://arxiv.org/abs/2612.18371v1) | Fri, 11 Dec 2026 11:37:43 | [2026-12-14T05:25:57.000Z](https://api.datacite.org/dois/10.48550/arXiv.2612.18371) |
| [2612.18487v1](https://arxiv.org/abs/2612.18487v1) | Fri, 11 Dec 2026 13:26:13 | [2026-12-14T05:28:34.000Z](https://api.datacite.org/dois/10.48550/arXiv.2612.18487) |
| [2612.18841v1](https://arxiv.org/abs/2612.18841v1) | Fri, 11 Dec 2026 17:07:16 | [2026-12-14T05:36:33.000Z](https://api.datacite.org/dois/10.48550/arXiv.2612.18841) |
| [2612.18975v1](https://arxiv.org/abs/2612.18975v1) | Fri, 11 Dec 2026 18:33:13 | [2026-12-14T05:39:31.000Z](https://api.datacite.org/dois/10.48550/arXiv.2612.18975) |
| [2612.18117v1](https://arxiv.org/abs/2612.18117v1) | Fri, 11 Dec 2026 07:56:48 | [2026-12-14T05:20:14.000Z](https://api.datacite.org/dois/10.48550/arXiv.2612.18117) |
| [2612.18560v1](https://arxiv.org/abs/2612.18560v1) | Fri, 11 Dec 2026 14:17:51 | [2026-12-14T05:30:13.000Z](https://api.datacite.org/dois/10.48550/arXiv.2612.18560) |
| [2612.18839v1](https://arxiv.org/abs/2612.18839v1) | Fri, 11 Dec 2026 17:06:21 | [2026-12-14T05:36:30.000Z](https://api.datacite.org/dois/10.48550/arXiv.2612.18839) |
| [2612.18973v1](https://arxiv.org/abs/2612.18973v1) | Fri, 11 Dec 2026 18:32:52 | [2026-12-14T05:39:28.000Z](https://api.datacite.org/dois/10.48550/arXiv.2612.18973) |
| [2612.17911v1](https://arxiv.org/abs/2612.17911v1) | Fri, 11 Dec 2026 03:07:58 | [2026-12-14T05:15:35.000Z](https://api.datacite.org/dois/10.48550/arXiv.2612.17911) |
| [2612.18631v1](https://arxiv.org/abs/2612.18631v1) | Fri, 11 Dec 2026 14:59:58 | [2026-12-14T05:31:50.000Z](https://api.datacite.org/dois/10.48550/arXiv.2612.18631) |
| [2612.18304v1](https://arxiv.org/abs/2612.18304v1) | Fri, 11 Dec 2026 10:34:56 | [2026-12-14T05:24:26.000Z](https://api.datacite.org/dois/10.48550/arXiv.2612.18304) |
| [2612.17625v1](https://arxiv.org/abs/2612.17625v1) | Thu, 10 Dec 2026 20:14:49 | [2026-12-14T05:09:09.000Z](https://api.datacite.org/dois/10.48550/arXiv.2612.17625) |
| [2612.18323v1](https://arxiv.org/abs/2612.18323v1) | Fri, 11 Dec 2026 10:50:41 | [2026-12-14T05:24:52.000Z](https://api.datacite.org/dois/10.48550/arXiv.2612.18323) |
| [2612.19018v1](https://arxiv.org/abs/2612.19018v1) | Fri, 11 Dec 2026 18:56:09 | [2026-12-14T05:40:29.000Z](https://api.datacite.org/dois/10.48550/arXiv.2612.19018) |
| [2612.17664v1](https://arxiv.org/abs/2612.17664v1) | Thu, 10 Dec 2026 21:02:10 | [2026-12-14T05:10:01.000Z](https://api.datacite.org/dois/10.48550/arXiv.2612.17664) |
| [2612.18774v1](https://arxiv.org/abs/2612.18774v1) | Fri, 11 Dec 2026 16:22:05 | [2026-12-14T05:35:00.000Z](https://api.datacite.org/dois/10.48550/arXiv.2612.18774) |
| [2612.18209v1](https://arxiv.org/abs/2612.18209v1) | Fri, 11 Dec 2026 09:22:13 | [2026-12-14T05:22:18.000Z](https://api.datacite.org/dois/10.48550/arXiv.2612.18209) |
| [2612.17862v1](https://arxiv.org/abs/2612.17862v1) | Fri, 11 Dec 2026 02:07:46 | [2026-12-14T05:14:26.000Z](https://api.datacite.org/dois/10.48550/arXiv.2612.17862) |

## 早公开与新增证据分界

- [DartMoQP GitHub 公共事件](https://api.github.com/repos/zzningxp/DartMoQ/events?per_page=30) 的 `PushEvent public:true` 在 12-10 07:45:02Z 指向 [91d0f49 公共 README](https://github.com/zzningxp/DartMoQ/blob/91d0f499b8014b1b571fb37cbfb44c9f501d9321/README.md)，已公布 0-bit 作为候选、GPTQ/TurboQuant 损失、DP、关闭剪枝对照和近端部署。12-14 论文只收实测置零与拟合定价的具体选择证据，不重新采用上述机制、不把旧实验补作新贡献。
- [LiveSpace GitHub 公共事件](https://api.github.com/repos/YoungbeomYoo/LiveSpace/events?per_page=30) 的 `PushEvent public:true` 在 12-11 15:32:28Z 指向 [854aa23 公共网页](https://github.com/YoungbeomYoo/LiveSpace/blob/854aa23a19a984006fbd3d48ba8ec9015f45e167/index.html)，含方法、12k 输入限定、相同 Qwen 多模态底座与具体配对消融。当日 arXiv 的新增证据只取 D.5 的防半秒未来泄漏、回放与端到端的读时间分界和帧/结构化内存分账。
- [DUET GitHub 公共事件](https://api.github.com/repos/HYU-VAIL/DUET/events?per_page=30) 的 `PushEvent public:true` 在 12-04 16:35:06Z（北京 12-05）指向 [c761b8c 页](https://github.com/HYU-VAIL/DUET/blob/c761b8c5e0671339006f53bd658e4c1515f0c1c6/index.html)，已公布跳变规则、MSE、QAT 与模型规模对照。12-14 论文只收 §3.3/C.7–C.8 证明及 MSE 和局部损失所需不同假设，不能用重报数字或同结论 Blog 日期另算新机制。
- [OpenAssembler 2612.18701v1](https://arxiv.org/html/2612.18701v1) 虽可按 DataCite 界定当日 v1 公告，[v0.4 官方 release](https://github.com/lucialuka/OpenAssembler/releases/tag/v0.4) 12-03 06:05:45Z 已披露 A100 的端到端路径、零 fallback、同源 42 项 GEMM 中 ptxas 均更快以及不支持的主要范围；按确版 §§5–6 对照，论文总结与更详细统计不改变相关设计或验收取舍，关闭本日报准入。另行 [v1.0 release](https://github.com/lucialuka/OpenAssembler/releases/tag/v1.0) 12-17，后窗增加新接口与精度，不回填。

## 同事件去重和补检排除

- 同日机构原件与其原有日频切片定点去重：Meta [Code Proof 官方说明](https://research.meta.ai/blog/code-proof-for-everybody)／[后窗论文](https://arxiv.org/html/2612.19763v1)分别是 12-14 发布说明和 12-15 arXiv，后者不回填；[Qwen Code .30.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.0) 12-13 18:52:48Z（北京 12-14），多端是同事件；[DeepSeek V4.1-Flash-1214](https://api-docs.deepseek.com/news/news261214/)路由别名对应确版，变更非 scheduler 披露；[Seed3D 3.0](https://seed.bytedance.com/en/blog/introducing-seed3d-3-0-finer-detail-more-control)官方目录日序 12-14，不把其他语言稿另计。相同事件已由[同日原件审阅](../../../weekly/2026-W51/README.md#4-证据与知识整合)完成，这些引用只为唯一身份、事件与有效证据去重，不从旧周报逆推日报候选池。
- arXiv 高相关同事件定点对照：[InferGen 首版](https://arxiv.org/html/2612.18018v1) 的编译前缀、[Premix 首版](https://arxiv.org/html/2612.17776v1) 状态依赖、[预算化验证](https://arxiv.org/html/2612.17739v1)、[Starved by Attention](https://arxiv.org/html/2612.17604v1)早层功能消融、[PromptCrash](https://arxiv.org/html/2612.18011v1)回放与文件一致性、[WorldTriage](https://arxiv.org/html/2612.18338v1)有界世界状态修复皆命中同期已证据审阅的同确版，不另计。既有审阅与现时新增事件分开，不复算旧评分或改旧归属。[Qwen-Image-2.1](https://arxiv.org/html/2612.18943v1)是 09-20 已发布模型的同家族技术报告差额，确版 v1 的编码器可替换性和透明锚教师证据已获同期审阅，不重评或搬移初版日期。
- [PersistentMem](https://arxiv.org/abs/2612.16990v1)复取公开链与查重：v1 12-10 16:02:38Z，v2 12-11 05:44:25Z，[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2612.16990)的 v1 DOI registered 12-11 05:44:41Z，对应北京时间 12-11 最早批次；v1 已有 [12-12 日报](../../12/README.md#4-证据与知识整合)。v2 OAI 命中不证明新版本在北京 12-14 公告，也不把这一重复身份加入本日。
- 明确范围外代表项：题为 [MatScout](https://arxiv.org/abs/2612.16907) 的材料属性抽取及 [Physics First Exam](https://arxiv.org/abs/2612.17605) 的科学实验题集为暂缓 AI for Science 的应用侧；[Mamba/Transformer 气象动力学](https://arxiv.org/abs/2612.17825) 只见具体天气预测问题，[英语固定句式](https://arxiv.org/abs/2612.17869) 属传统语言学，[工业控制异常检测](https://arxiv.org/abs/2612.18867)没有本项目基础机制信号，不追日期也不进入全文队列。安全/纠错信号从主题词独立查，量化后回归反例 17862 单独保留。
- 同期排除代表项据[保存的筛选和原件](../../../weekly/_sources/weekly-2026-W51/DEC14.md#准入与查重的代表反例)定点恢复：17637 独立于已涵盖的工具恢复案例，本日报新审；18252 与 18693 是本次经过独立校准修改初判的两个样本，而非盲目沿用。已早审的提议生命周期、动作用真实未来作参考以及被动流程组合不因本日恢复自动重启。
- 补检搜索在官方域及具名早稿中使用 `after:2026-12-13 before:2026-12-16` 与模型、Agent、系统术语，初批结果只回原件验证。OpenAI [理解研究议程](https://openai.com/index/preserving-human-understanding/) 不宣称已取得机制或实证差额。ADMIT 的官方海报经直接 HTTPS 恢复（200）：12-09 日程、与 arXiv 同核心机制和结果的公开题摘可见；原 OpenReview 论坛进入验证屏，确版 PDF、api2 与 api notes 均 403，未取到完整早版。Qwen4/H100 的早版 GitHub 路径未能由 Web 工具直接获取；GitHub API 证实曾创建并有 12-10 17:39Z 推送戳，但公共 Events 给空阵列，当前 public 与旧推送不合成当时可见性证明。原 12-10 推送/整篇早稿从同窗证据保留；等待同期公开快照或确版差额。

## 当前停点

日频及 arXiv 12 类主题切片、25 家族证据与两处 Books 写入已处理；独立复核与终态保留条件见[日报 §5–6](../../15/README.md#5-缺口与下一步)。TAME 与多语言 GPU 能耗使用官方 PDF 的实验段和关键表格，不用 HTML 填空。
