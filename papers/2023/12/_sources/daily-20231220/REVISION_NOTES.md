# 2023-12-20｜作者后续定点修订

BJT 2023-12-19，官方 Tue Replace 栏。仅列实得父子原件、是否影响旧结论和下步校准问题，不因页数变化就重跑家族。

| 榜位 | 实得差额与处置 |
| --- | --- |
| R878 FISEdit [v1](https://arxiv.org/pdf/2305.17423v1) → [v2](https://arxiv.org/pdf/2305.17423v2) | 12→11 页；[v1 §1/§3](https://arxiv.org/html/2305.17423v1#S3)已明确跨生成复用 U-Net 未修改区域特征、差异 mask、稀疏算子和存储；[v2 Fig.2](https://arxiv.org/html/2305.17423v2#S3)把原生成与编辑路画得更明确，但未建立新生命周期或新精确性保证。旧 operator profiling 表被移除，不能引用为 v2 数据；两版摘要速度数相同，v1 引言还对调了两设备倍率，不能从引言传播设备倍率。只记录修订/引用口径，不重计。 |
| R1011 [Open X-Embodiment v3](https://arxiv.org/html/2310.08864v3) → [v4](https://arxiv.org/html/2310.08864v4) | 当窗实榜第 1,011 条；[v3 PDF](https://arxiv.org/pdf/2310.08864v3)与[v4 PDF](https://arxiv.org/pdf/2310.08864v4)均 12 页，文本存在双栏重排。两个 exact HTML 各实取 200，从 §I 起的 299 个归一文本块逐块相同；页首作者条目实见加入署名。抽核 9 种训练 embodiment 与 22 种总目录、RT-2-X 状态/任务对照未见新规则。仅代表排除本修订，不是全 PDF 或工件逐字节相同；若有指向数据快照、图像或表项变化的证据再定点查。 |
| R1013 [ReMax v2](https://arxiv.org/html/2310.10505v2) → [v3](https://arxiv.org/html/2310.10505v3) | 20→23 页；v2 已有 greedy baseline、无偏命题与算力论证，v3 的 App B 明列单步二动作方差命题和优化 baseline 的带 score-norm 权重形式。拟送纠错实审：无偏不自动降方差，二动作证明带 `p<=0.5` 等前提，不外推大 vocab 或多步。无新评分，不先声称作者证明任意贪心基线都最优。 |
| R1035 [Data Contamination Report v1](https://arxiv.org/pdf/2310.17589v1) → [v2](https://arxiv.org/html/2310.17589v2) | 11→13 页，v2 §6/表 2 加跨模型/任务的混合污染切片和反向例。主表 `Dirty i.` 包括只有输入及输入+标签污染，附录 B 表 4 的 `Dirty i` 是 input-only，不能合并或减出因果增益。Common Crawl 匹配不证明特定模型真实训练暴露。拟送重要评价修订，不重评分；核同 benchmark/模型/提示和匹配口径，不由 clean 字符串匹配宣称零污染。 |
| R1037 [ControlLLM v2](https://arxiv.org/pdf/2310.17796v2) → [v3](https://arxiv.org/html/2310.17796v3) | 22→24 页，v3 细分变体和说明的信号已按[独立父子差分](CALIBRATION_REVISIONS.md)处置：v2 已有执行、三变体、工具选择/参数/解答分项及搜索对照，旧 T3 与新 T2 的 Mix 行同值。按重排和说明澄清作代表排除，不重计旧机制或实证；只核正常工具执行，不采用攻防操作。 |
| R1089 [Structured KFAC v1](https://arxiv.org/pdf/2312.05705v1) → [v2](https://arxiv.org/html/2312.05705v2) | 21→20 页。[v1 §4/Table 1](https://arxiv.org/html/2312.05705v1#S4)已把相乘闭合、局部正交化、三角加权提取（非对角乘 2）及可行 Toeplitz 结构写入；v2 对应 §4 与 Table 1 的同一投影及范围实检未见变化。记为代表排除，不因解释/符号重排重复机制；若原件可定位受影响的优化更新或受控设置再局部重开。 |

另见 [第三批新稿与题摘](ADMISSION_HANDOFF.md#三次补批限定主题和新稿)。R1122/R1125 与 ChatGLM3 的证据已在日报 §4，R1152 经独立校准与表值比对仅是标题/说明修订；不重复写。

## 日期限定的 OpenAI 原目录

12-18 至 12-19 UTC exact CDX 可回放 [Research 的前壁 12-18 15:06:03Z](https://web.archive.org/web/20231218150603id_/https://openai.com/research)与[窗内 12-19 13:48:33Z](https://web.archive.org/web/20231219134833id_/https://openai.com/research)，两份实得 HTTP 200、334,384 bytes，研究链接集合相同（21 个去重路径加一个栏目 payload）。Blog 的[前壁 15:05:55Z](https://web.archive.org/web/20231218150555id_/https://openai.com/blog)、[窗内 01:09:28Z](https://web.archive.org/web/20231219010928id_/https://openai.com/blog)、[09:30:41Z](https://web.archive.org/web/20231219093041id_/https://openai.com/blog/)和[13:48:49Z](https://web.archive.org/web/20231219134849id_/https://openai.com/blog)四份均为 200、166,295 bytes，可见 Blog 路径集合一致。快照已包含 Weak-to-Strong 等旧内容；相关 [12-14 UTC 的作者原页](https://web.archive.org/web/20231214180754id_/https://openai.com/research/weak-to-strong-generalization)可见技术内容，非本窗新增。真原件已确认的 Preparedness Framework Beta 不见于这些首页栏目，反证栏目没有穷尽同期发布；只关闭现有快照切片，不用栏目重复结果证明机构没有其他研究。

## 机构历史入口定点复查

- 窗口严格是 UTC `[2023-12-18T16:00Z, 2023-12-19T16:00Z)`。以 CDX `matchType=exact`、`filter=statuscode:200` 查询 12-18～20 UTC 的完整返回再切此窗，不把 CDX 命中当原正文。Google 旧 [Pubs](https://web.archive.org/cdx/search/cdx?url=research.google%2Fpubs%2F&matchType=exact&from=20231218&to=20231220&output=json&filter=statuscode%3A200) 此次 200、21 条，均早于左界；[最晚 12-18 11:41:57Z](https://web.archive.org/web/20231218114157id_/https://research.google/pubs/) 重放 429，不作可枚举目录。DeepMind `/research/publications/` exact 200 空。现行 [Equivariant MuZero 目录](https://deepmind.google/research/publications/26234/)有 12-19 日期及原主题，[2 月确版正文](https://arxiv.org/abs/2302.04798v1)已含相同对称假设及 MiniPacman/Chaser 评价。目录所连 [OpenReview PDF](https://openreview.net/pdf?id=ExbGarTbLE)本次遇验证，未用同名目录声称该刊版全文或附加实证全同；已知旧核心不重计，只有可读的刊版与可归窗的实质差分才重开。
- Anthropic `/research` 与 `/index` 的 exact CDX 200，仅见次窗 `12-20 12:53:29Z` / `12:53:56Z`；本次两帧 `id_` 都 429。具名 Messages beta 的 [官方旧正文](https://web.archive.org/web/20231220034942id_/https://www.anthropic.com/index/expanded-legal-protections-api-improvements)已于相邻日证实为真回放，对应 [Python 0.8.0](https://pypi.org/pypi/anthropic/0.8.0/json) 上传 `12-19 16:30:51.541686Z`，在本窗右界之外；当前站点日标及 header 不能把此工件搬回本窗，也不能排除未恢复的 API 公告原始时钟。只有本窗可定时旧公告或同核心公开工件才重开该协议的历史归属；不以次窗条目代同期全目录。
- Meta `/research/`、智谱 `/zh/research`、Moonshot 根及 `platform.kimi.com/blog`、`ernie.baidu.com/blog/zh/`、MiniMax 两域 `/blog` 的 exact 请求此次均实得 HTTP 200 空。这只证明给定旧 URL 与捕获范围未给出载荷；已取的官方仓和发版只关闭其明确的工件范围。各行按同期可枚举的研究目录或能定日的具名技术正文局部恢复，不重复检索无关产品，不将发布缺档报为零。
