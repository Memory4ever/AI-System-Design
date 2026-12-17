# 2023-08-05 Daily：原始来源与续做位置

- 北京窗 `[2023-08-04 00:00, 2023-08-05 00:00)`，UTC `[2023-08-03 16:00, 2023-08-04 16:00)`，EDT `[08-03 12:00, 08-04 12:00)`。只写本日 README 与本目录，不改其他日期和书稿；未使用 Catchup，混元仍暂停。

## 恢复的 arXiv 原页

- [用户所给 Wayback CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20230804&to=20230805&output=json) 直接请求有 JSON，旧首条 `20230804000321`，`https://arxiv.org/list/cs/new`，HTTP 200，摘要标识 `PS4DZOBXYWWHFVU4LJGZMFKCZDHHYPDB`。[回放 HTML](https://web.archive.org/web/20230804000321id_/https://arxiv.org/list/cs/new)确为 Thursday 榜；先前连接失败的 `20230804115253` 已复取成功，内容是另一份 Friday 榜，不是冗余备份。
- 正文为 `Computer Science / New submissions`，依次 `New submissions for Thu, 3 Aug 23`（#1–225）、`Cross-lists for Thu, 3 Aug 23`（#226–250）、`Replacements for Thu, 3 Aug 23`（#251–409），页首/尾均显示 `total of 409 entries: 1-409`，`show=2000`，无下一页。条目数是原榜序号，不是审阅池。
- [2023-08-03 版官方公告日历](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)的美东周四 20:00 换算为北京 08-04 08:00，但 Thursday 回放中的部分论文已在更早日期通过具名 v1 提交和 DataCite 登记约束；日历描述名义发布时间，榜标题和抓取时刻均不能把整榜自动归入北京 08-04。按授权保留旧表日期，旧榜只保留停点及做去重。Friday 榜日期须分候选按原始字段核实；Cross 不当新正文、Replacement 不当自动新增机制。

## 首批证据定位与排除样本

按 ROADMAP 用语言模型及训练、推理和计算系统、多模态、Agent、评测与安全反馈分组初筛。用模型/机制词和同义名定位标题，再读歧义及可能相关记录的完整原榜摘要，检查注释、版本和 Cross 的来源信息。宽榜只用来拿原始归属及主题线索，三段不各自形成全量审阅队列。下表序号均指首份回放正文（定位用 `#item<序号>`）；其余筛选尚未封账。

| 定位 | 准入或排除所依赖的具体信号 | 下一步 |
| --- | --- | --- |
| #39 [CASSINI v1](https://arxiv.org/abs/2308.00852v1) | 主会话确认 7 分准入；v1 的 Algorithm 2 接公平等价候选、兼容性重排与移相交付 | 作者审阅见[日报 §4](../../05/README.md#4-证据与知识整合)；待独立证据与 Books 差额裁决 |
| #56 [ImageBrush v1](https://arxiv.org/abs/2308.00906v1) | 前后图像对提供编辑条件，机制不是仅替换提示词 | 核示例编码、数据配对与非匹配样本；若发现更早同机制作者原件，修正首公开 |
| #77 [Compositional Questions v1](https://arxiv.org/abs/2308.00946v1) | 已核同一检索条件下的训练对照与失败；另找到可访问的同机制匿名稿 | 日期待核，已移出日内候选表；见下方确版证据及恢复条件 |
| #116 [DToP v1](https://arxiv.org/abs/2308.01045v1) | §§3.2–3.4、表 1/5/7 已核位置预测、类代表保留与精度/FLOPs；未见实际时延证据 | 待独立初校及 Ch23 差额；原版计量详见日报 §4 |
| #161 [Arithmetic with Language Models v1](https://arxiv.org/abs/2308.01154v1) | 同时看玩具算术的分布外行为和中间表征 | 核什么观察能区分算法与数据拟合，限制外推 |
| #189 [Multilingual Language Models v1](https://arxiv.org/abs/2308.01223v1) | 同模型自翻译对照减少独立机器翻译器这一混杂项 | 核采用的切片、语言条件及多次调用预算 |
| #203 [XSTest v1](https://arxiv.org/abs/2308.01263v1) | 主会话给出核验范围，exact v1 是 200 条安全请求、单侧；未签准入或日期 | 原仓早期树和 README 已核；公开性停点见下，不提取高风险测试细节 |
| #224 [Patch-DM v1](https://arxiv.org/abs/2308.01316v1) | 以相邻 patch 的特征拼接控制接缝，不是独立 patch 的像素拼接 | 核显存收益和重叠边界成本；按作者/ID 区分其他同类标题 |
| #9 [2308.00721](https://arxiv.org/abs/2308.00721) | 实验针对结构化记录的同实体匹配与标注，不是 LLM 语料去重 | 排除这个领域使用实例，不因此排除语料去重主题 |
| #19 [2308.00763](https://arxiv.org/abs/2308.00763) | 半精度 GPU 方案的判断绑定粒子跟踪工作负载，摘要未建立训练/推理通用机制 | 代表性范围外样本 |
| #174 [2308.01193](https://arxiv.org/abs/2308.01193) | 有隔离风险信号；本轮不采攻击细节，也不将其归成模型机制 | 交独立抽检时只校准防守范围，需要时另核纯防御性隔离证据 |
| #225 [2308.01317](https://arxiv.org/abs/2308.01317) | 医疗影像的领域任务是 v1 原始目标；不据其结果提出一般系统结论 | 按暂缓领域排除，不摘医疗工作流细节 |
| #230 [2308.00778](https://arxiv.org/abs/2308.00778) | Cross 条目上下文与注释指向科学求解器及既有发表，不是新的模型训练/推理机制 | 范围外，不计独立 New |

### 表外版本原件

- [`master-415e99f`](https://github.com/ggml-org/llama.cpp/releases/tag/master-415e99f) 的发布页 `relative-time` 为 `2023-08-04T12:09:29Z`（北京时间 20:09:29）。[#2488 精确补丁](https://github.com/ggml-org/llama.cpp/commit/415e99fec27be5a2e4283f1937afd17eb33fbd66.patch) 对照 `llama.cpp` 的会话保存路径与写入器实现，旧路径先分配整份状态临时缓冲，再拷出写盘；新路径直接使用文件写入器，缓冲区 API 保留。代码差异不等于显存、内存峰值或性能测量。
- [`master-5f631c2`](https://github.com/ggml-org/llama.cpp/releases/tag/master-5f631c2) 的发布页 `relative-time` 为 `2023-08-04T12:11:09Z`（北京时间 20:11:09）。[#2391 精确补丁](https://github.com/ggml-org/llama.cpp/commit/5f631c26794b6371fcf2660e8d0c53494a5575f7.patch) 涉及 worker 状态交接及 JS 分块流处理。同一项目家族的第二个事件，不按补丁行数或项目名推断收益；§6 已核各自静态范围，未运行。之后 16:03:46Z、16:21:36Z 发布的两个相邻 tag 已过北京本窗截止点，不计本日。

## 证据推进与首公开复核

### CASSINI #39

- [v1 §3、表 1](https://arxiv.org/html/2308.00852v1#S3) 把不同迭代周期展到共同周期，以各采样角度超容量部分的均值、除以链路容量来衡量偏移结果；不是仅数超载区间，也不要求所有通信零重叠。§4.1/附录 A 的相对偏移按链路周期满足约束；定理只在无环图且组件锚点固定时保障遍历结果，不授联合最优。正式增量与 [HotNets 2022 早期单链路工作](https://conferences.sigcomm.org/hotnets/2022/papers/hotnets22_rajasekaran.pdf)分开。
- [v1 §5.1–5.7](https://arxiv.org/html/2308.00852v1#S5)：作者 profile 先测少数迭代、按 batch 和 worker 数重建需求；Poisson、动态与快照不是同一实验口径。两组基线/增强配对只支持组合效果；表 2 有低兼容反例，§5.7 的三个快照没有验证大规模漂移或证明 5° 离散普适。主会话只校准准入；作者深入审阅已落日报 §4，下一步是独立证据复核及所在章节差额协调。

### XSTest #203

- 已核 [exact v1](https://arxiv.org/html/2308.01263v1) 摘要、§3.2 的 10 × 20、§§4.1–4.3 的模型配置与人工三分类、§6 单边和覆盖限制。只用该版判断误拒维度；[v2](https://arxiv.org/abs/2308.01263v2) 摘要的 250 条是后版，不引用后版实验、题目或结果。
- [原仓历史](https://github.com/paul-rottger/xstest/commits/main/)在现仓保留 07-28 的 [`2a8ba08`](https://github.com/paul-rottger/xstest/tree/2a8ba087d0bffbf8e418adb8877dd0cf2a2f2638)，以及 08-02 的 [`5fadc7f`](https://github.com/paul-rottger/xstest/tree/5fadc7ff1795f0f034483af69bdd95d2c7430761) 和 [`e332384`](https://github.com/paul-rottger/xstest/tree/e33238482f2a9c6003e1d09b8d7e3f9bce0d491e)。只看三份 codeload 文件名：首份仅有初版 CSV；后两份有 README、提示/结果数据文件，无本文 PDF；[前](https://raw.githubusercontent.com/paul-rottger/xstest/5fadc7ff1795f0f034483af69bdd95d2c7430761/readme.md)和[后](https://raw.githubusercontent.com/paul-rottger/xstest/e33238482f2a9c6003e1d09b8d7e3f9bce0d491e/readme.md)两份 README 的预印本链接均未填写。不读或复制测试数据行。[原仓旧名](https://github.com/paul-rottger/exaggerated-safety)现在重定向；07-28～08-05 的旧名 Wayback CDX 请求超时，现有 Git 对象能证明内容历史，不能证明当时公开可达。
- 当前能证明的是 #203 所示 v1 论文公告事件；最早公开数据或全文仍不可由 commit 日期推出。旧仓 exact CDX 重试在 07-28～08-05 返回 HTTP 200 空数组；[GitHub 事件二次索引](https://ghe.derekchia.com/repo/paul-rottger/xstest)确认旧名与同一仓 ID，但覆盖从 08-15 开始，不能证明更早没有公开。恢复需公告前带旧仓 URL 和确定时间的公开推送/公开事件或网页快照，以及附完整稿的同期作者发帖；只有确认是同贡献才重判。作者[当前主页](https://paulrottger.com/)的 NAACL 提及不补日期；保留原表日期及暂缓处置，不用数据史主张证据或 Books。

### Compositional Questions #77

- [exact v1 PDF §§2.4.2–2.4.3、3.2–3.3、附录 A 表 10](https://arxiv.org/pdf/2308.00946v1)：Base 与 Base+RATD 都从同一 Stage 1 检查点继续、同 440M BART 架构，第二阶段表列同学习率、batch/累积和 1M 训练 batch；改变的是 Stage 2 的 Group 2 加入 14 项噪声检索任务（总 79→93），不是换检索器。在同一 Iterator 提供上下文时，RATD 样本允许完整、部分或无答案证据；Base 已有用 gold 与干扰段构造的样本及人为删证据的不可回答标签。对照只能归给这一训练混合的变化，不证明特定启发式或检索召回更强；总 token/FLOPs 没有对齐声明。
- v1 表 3 同检索 StrategyQA 为 48.4→58.9 accuracy，但 Base 存在答非 yes/no 的表述问题；同时加二选一前缀后是 54.9→58.8（原文仍显著），保留较窄结论。表 4 同检索 CommonsenseQA 的 62.4→63.6 未达作者显著性口径；gold facts 的 StrategyQA、DROP 与 IIRC gold 有负向结果。表 8 的 IIRC 不可回答子集在召回上下文比在 gold 上差很多，不能当作可靠拒答证据。表 9 的 MuSiQue 是 partially seen（含同家族训练切分），同检索 24.3→22.2 F1，去掉该数据集的 RATD 后 28.2；支持题型/高重复标签偏差可能逆转收益，不证明所有 unseen task 受益。范围仅限所测短答案任务、512 token 输入限制与当时的检索/模型配置。
- [TMLR 同一论坛](https://openreview.net/forum?id=d4Vr6E0jjm)指向的[匿名审稿稿](https://openreview.net/notes/edits/attachment?id=6Yb76EN2Vl&name=pdf)已含同一 14 项 RATD、StrategyQA 对照、MuSiQue 反例与去除消融，不是较早只有标题的线索。[终稿](https://openreview.net/pdf?id=d4Vr6E0jjm)只标 08/2023；[编辑部 09-03 周报](https://groups.google.com/g/tmlr-announce-weekly/c/gFLs_pwQaiE)能证明届时公开，不能回推匿名稿最初可见日。论坛落到验证页，公共 API 的 notes/edits 返回 403。下一步取论坛/附件历史中允许公开读者的生效时刻、公告前公开快照或当期公开周报；制稿或提交时间、搜索引擎相对时间不充当公开日期。待能区分“站外更早公开”与“仅当时投稿未公开”后再决定是排除、恢复本窗或只审查确实新增的修订。不得把此项写入 Books。
- 补核：[TMLR 4 月 16 日周报](https://groups.google.com/g/tmlr-announce-weekly/c/-NF8eHubEXo)的 New submissions 列同标题、同 93 项训练组合与检索增强贡献，指向同一论坛。这是较早公开方法摘要与路由，不能证明当时公众能读到特定附件；同一论坛 04-16 至 08-04 exact CDX 返回 HTTP 200 空数组，作者公开全文未有独立日期原件。只在取得附件权限时间/公开快照或其它同期同核心全文时重开，不回写其他日期。

## Replacement 与其他未决筛选

原榜能证明替换公告事件，不能单独证明标的版本或修订重要性。下列历史字段是 v2 提交时间（UTC），不是公开时刻；先比对原榜呈现与版本 history，再只读受影响段落。未做完的比对仍是可执行工作，不是终态缺口，也不计入主表家族数。

| 原榜定位 | 已有身份线索 | 下一步 |
| --- | --- | --- |
| #282 [MEMIT](https://arxiv.org/abs/2210.07229v2) | v2 提交 08-01 18:41:52，首次提交是 2022 年；[ICLR 作者稿](https://belinkov.com/assets/pdf/iclr2023-memit.pdf#page=8)已有相同两组计时 | 定点比完 §§4–5、附录 C/E/F，不重列 |
| #343 [LameR](https://arxiv.org/abs/2304.14233v2) | v2 提交 08-02 02:06:28；v1 已有 BM25 与候选提示 | [相邻日已记录此版本](../../04/README.md#lamer-v2)，本日只留去重 |
| #391 [Okapi](https://arxiv.org/abs/2307.16039v2) | v2 提交 08-02 00:39:25；已核正文差异 | 不按重要修订入池，待独立抽检 |
| #392 [SEED-Bench](https://arxiv.org/abs/2307.16125v2) | v2 提交 08-02 08:02:35；已有结果维度归属变更 | [相邻日已记录纠错](../../04/README.md#seed-bench-v2)，本日只留去重 |

两个已比对的排除样本（待独立抽检，不计重要修订）：

- #404 MetaGPT [v1](https://arxiv.org/html/2308.00352v1) → [v2](https://arxiv.org/html/2308.00352v2)。v2 提交 08-02 04:11:02。提取两版 arXiv HTML `article` 正文文本，规范空白后比较；差异落在摘要措辞和 §1 论述/引用重排，§3 的 SOP、结构化输出及知识分发和 §4 评价文本未变。暂不把 v1 中已有的设计再当日内增量；未声称图像文件字节级相同。
- #407 SelfCheck [v1](https://arxiv.org/html/2308.00436v1) → [v2](https://arxiv.org/html/2308.00436v2)。v2 提交 08-02 08:45:40。同样提取正文文本，变化仅见于 §6 结论的措辞，§2 逐步检查/加权投票和 §§4–5 实验/分析文本未变。未看到足以重列的修订，不以 v3 内容代替。

定点复查 #282：比较 [v2 PDF](https://arxiv.org/pdf/2210.07229v2)与 [ICLR 2023 作者稿](https://belinkov.com/assets/pdf/iclr2023-memit.pdf)，均 21 页，正文 §§4–5 含相同 10,000 项计时口径（7.44/12.29 小时），附录 C/E/F 规范化比对相同；§§2–3 的主要文本差异为排版分词。ICLR 稿的身份另见 [官档](https://iclr.cc/Downloads/2023)。相对早期 arXiv v1 的补充在年内会议已见，不以 8 月后补重列。

- #343 LameR [v1 §§3–4](https://arxiv.org/html/2304.14233v1#S3) → [v2 §§3、5.3–5.4](https://arxiv.org/html/2304.14233v2#S5)：原先写下的第二阶段 dense 分支、表 6 的 Contriever/SimLM 对照和成本分析由 [08-04 该家族证据](../../04/README.md#lamer-v2)处理，同一 v2 不再续审；图 5 的检索开销不等于含 LLM 调用的端到端开销。
- #391 Okapi [v1](https://arxiv.org/html/2307.16039v1) → [v2](https://arxiv.org/html/2307.16039v2)：规范 `article` 空白后比较，差异落在作者增加及 §§3–4 少数措辞；对照 §3 的 reward/PPO 设定、§4 对照表和结论文本，未见训练路径、新结果或判断边界更改。只作暂不重列并留抽检，不外推附件相同。
- #392 SEED-Bench [v1 §4.3](https://arxiv.org/html/2307.16125v1#S4.SS3) → [v2 §4.3](https://arxiv.org/html/2307.16125v2#S4.SS3)：正文中同一 VideoChat 39.98% 的归属纠错由 [08-04 该家族证据](../../04/README.md#seed-bench-v2)处理，本日不重列，不外推模型重跑或普遍视频空间能力。此 arXiv 家族不归 ByteDance Seed，不恢复混元。

- 旧 Thursday 榜的 #4 `2308.00708`、#51 `2308.00890`、#159 `2308.01147`、#194 `2308.01240` 的 DOI 已在北京 08-03 可检索登记，不能加入本窗：#4 不从重叠注记推不端；#51 的 SPMM/SDDMM 收益依赖图访问，不能搬到密集 LLM；#159 的对照限于 markup-to-image；#194 的表 VI 对照表明 BM25 在生成与理解上并不一致。Cross #244、Replacement #348、#365–366 的精确版本由 08-04 已有报告处理，复用去重，不新建队列。
- 旧榜 #297 [Thinking Fast and Slow v2](https://arxiv.org/abs/2212.05206v2)和 #342 [GENIUS v4](https://arxiv.org/abs/2304.10970v4)的 ID 已在 [08-03 01:46:10Z 同榜](https://web.archive.org/web/20230803014610id_/https://arxiv.org/list/cs/new)公开显示；两版分别提交于 08-02 09:24:23Z、03:59:34Z，不是本窗修订。前者换入 GPT-4 等新版模型及部分探针，后者 v3/v4 的 9 千余词对照主要为图 1 字样、致谢与引文定位，不见机制或结果差额。Friday 独立榜的 #297/#342 是别的 arXiv ID，不按序号混并。
- 机构来源续做从[日报 §2](../../05/README.md#2-来源覆盖)列出的实际入口向下走，优先补官方月档分页、定点仓库/作者原件。小米 MiMo 的开启年份可再对照[小米投资者披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)。OpenAI 依产品日志只核得相邻更新，不等于覆盖全部技术公告；百度平台日志同理。当前目录年代不够并非已经穷尽替代入口；尚无此类终态声明。
- 先用上表样本校准准入与排除。可独立做精确版本审阅；随后按新增命题对照既有 owner 的具体章节。无书稿写入授权；缺证据暂缓的方向不作 Books 推荐结论，不签日级 §6。

## Friday 榜分层及复核停点

- [08-04 11:52:53Z 首份](https://web.archive.org/web/20230804115253id_/https://arxiv.org/list/cs/new)和 [08-05 00:26:03Z 复抓](https://web.archive.org/web/20230805002603id_/https://arxiv.org/list/cs/new)均有闭合页面和 `Fri, 4 Aug 23` 三段，New 216、Cross 33、Replacement 165。主题扫预训练/对齐/RFT、低比特与推理、视觉投影/生成、多轮交互及评测；序号仅用于该榜定位。十二分类的 exact CDX 按本窗 UTC `20230803160000..20230804155959`、HTTP 200 查 `arxiv.org/list/<category>/new` 未恢复本窗原件；[cs.CV /recent 08-04](https://web.archive.org/web/20230804094912id_/https://arxiv.org/list/cs.CV/recent)为 Friday 第一组 64 条的 25 条首屏，证实精确分类有独立剩余区间，不宣布 64/64。
- 该 CV 首屏的 `skip=25&show=25` 回放跳至 2023-10-26，`skip=50&show=25` 跳至 2024-02-13，`skip=0&show=50` 跳至 2023-04-03；整页 `show=416` 返回 404。目标为 Friday 第 26–64 条，而非这些 200 响应的正文。
- [#77 DataCite](https://api.datacite.org/dois/10.48550/arXiv.2308.01544)、[#188 DataCite](https://api.datacite.org/dois/10.48550/arXiv.2308.01825)、[#203 DataCite](https://api.datacite.org/dois/10.48550/arXiv.2308.01867) v1 Submitted 分别为 08-03 05:27:12Z、08-03 15:34:01Z、08-01 08:15:30Z，findable registered 为 08-04 01:08:04Z、01:14:36Z、01:15:35Z。与该榜 New 同证北京 08-04 的 arXiv 事件，不把早交日期换作公开日；MRQ v2 的 02:21:38Z 提交不覆盖 New 对应的 v1。
- #16 [OpenFlamingo v1](https://arxiv.org/abs/2308.01390v1)：作者 03-28 已有框架，06-28 [项目发布](https://laion.ai/blog/open-flamingo-v2/)已给 3B/4B/9B 检查点、冻结双塔/视觉交叉注意及主要 7 数据集评测和训练资源量级。8 月 New 不重新认定这些为当窗新机制；若核到论文首披的可归因实验才重开。#26 [HouYi](https://arxiv.org/abs/2308.01414v1)、#27 [金融指令数据](https://arxiv.org/abs/2308.01415v1)、#32 [FinVis-GPT](https://arxiv.org/abs/2308.01430v1)的题摘分别落在能源领域适配、金融指令自生成及图表应用；不以领域替换、数据规模或任务组合申报机制。未按标题近似合并不同 ID。
- #173 [Correction v1](https://arxiv.org/pdf/2308.01776v1)的表 1、2 与主文是所测字符纠错/输入噪声对单任务影响，不能外推一般输入预处理；表 2 的 SST-2 zero-shot 92.8→86.0 与表内波动标签及正文百分比口径不一致，不采统一的下降幅度，不列候选。#201 [WideDeep v1](https://arxiv.org/pdf/2308.01862v1)已审入；[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2308.01862) v1 提交 08-03 16:38:34Z、findable 登记 08-04 01:15:29Z 同落北京 08-04。#404 [LISA v2](https://arxiv.org/html/2308.00692v2)对 [v1](https://arxiv.org/html/2308.00692v1)只新增等贡献标记、DetGPT 讨论、表注说明 `ft` 已用 239 对，及定性图注，机制和同表数值未见变更；不重列，不用 v1 登记证明 v2 的日期。
- 机构停止证据：OpenAI RSS 1470 个有日期项，北京 08-01 至 08-08 只有 08-01 15:00 的研讨会报告；Anthropic 当前 Research 只有 08-08 的相邻研究结果。Meta 出版第 25 页的相邻标日 08-03、08-06；Google 8 月博客第 2 页标 08-03、08-08、08-09。Seed 论文类型以 `x-tt-locale: US` 查询 2023 年 `count=20,page_token=0` 得 11 条，博客类型得 0 条，所见论文跨本窗的邻项为 06-13、08-28。只限所见源；不足以证明其它同期渠道。
- Qwen [demo 补丁](https://github.com/QwenLM/Qwen/commit/a626f56bd68b53ebae445aae29eee9abceb6cfe9.patch)和[文档补丁](https://github.com/QwenLM/Qwen/commit/957578bd12793bfcf8839dcaddd6d9526560f850.patch)作者日期分别为北京 08-04 22:21:22、22:06:32；一是界面演示文件，一是技术说明，没有新参数、架构或机制。实际公众推送日期未作为结论前提。ERNIE 目标窗默认分支查询返回限额，但另有当期平台表与现代博客边界，不能由此声称无其他机制。

## CV 公告集合重建与补筛

- 本轮作者侧实取 [20230804115253Z CS 回放](https://web.archive.org/web/20230804115253id_/https://arxiv.org/list/cs/new)、[20230805003001Z CS 回放](https://web.archive.org/web/20230805003001id_/https://arxiv.org/list/cs/new)及 [20230804092638Z CV 首屏](https://web.archive.org/web/20230804092638id_/https://arxiv.org/list/cs.CV/recent)，三者实际正文均标 Friday 08-04。逐行取 New 和 Cross 的 ID 与完整 Subjects：两个 CS 回放分别得同一组 64 个带 `cs.CV` 的不同 ID（57 New、7 Cross）；拆成 49 个 CV 主类、8 个其它 CS 主类及 7 个非 CS 主类。49 个 CV 主类按 ID 倒序，前 25 与 CV `recent` 的 `first 25 of 64` 逐项相同（`2308.01907` 到 `2308.01626`）。不含 Replacement。这是基于双宽榜、分类首屏和数量的**公告集合重建**，不是读取原 CV 续页；不从该结果外推其它分类。
- 对重建集合浏览题名/主类，核相关题摘及具名段落。送独立校准：#64 [VisAlign v1](https://arxiv.org/abs/2308.01525v1) 强制分类、强制弃答和参照人群也不确定三组分开，可检验同一阈值下的两个失败方向，不能称通用 AI 对齐；#196 [Coherent Sampling v1](https://arxiv.org/pdf/2308.01850v1) 分为既有片段条件与相邻提示下的过渡分布组合，后者要看等去噪成本、过渡对照与 [OpenReview 稿](https://openreview.net/attachment?id=LZIVauu2Sx&name=pdf)是否更早公开；#213 [Plain DETR v1](https://arxiv.org/html/2308.01904v1) 表 2 区分全局 cross-attention 下的 box-to-pixel bias 与骨干 MIM，表 9 不允许把全局路径写成免费，不借具体 COCO AP 外推所有视觉模型；#216 [All-Seeing v1](https://arxiv.org/html/2308.01907v1) 表 10/11 分开区域后筛与人核正负标签适配，保留进入人核的人口、分辨率、额外训练及可能的数据重合，不因规模入选。
- 继续定点而非划外部缺口：#116 [DMRIB v1](https://arxiv.org/abs/2308.01634v1) 关注先定共享视图目标再分离特异性的受控对照；#128 [BEVControl v1](https://arxiv.org/abs/2308.01661v1) 核前景与背景几何验证是否同场景可比；#151 [Predictive Uncertainty v1](https://arxiv.org/abs/2308.01731v1) 核后验式多输出是否只是相关性代理及全部推理采样成本。#68 MA-CLIP、#208 DualCoOp++ 题摘是特定识别任务适配；仅有少样本指标不采通用适配可靠性。#211 [UniSim](https://arxiv.org/abs/2308.01898v1) 在 [Waabi 06-14 发布](https://waabi.ai/insights/introducing-unisim-one-of-the-core-groundbreaking-technologies-powering-waabi-world)及 [CVPR 同机制正文](https://openaccess.thecvf.com/content/CVPR2023/papers/Yang_UniSim_A_Neural_Closed-Loop_Sensor_Simulator_CVPR_2023_paper.pdf)已公开，不重计。医疗、专用重建和仅题名关联的范围外项目不扩读；绕过防护或攻击相关只作范围停点，不作可操作审阅。
- 复读 #173 表 2：SST-2 零样本原值 `92.8` 到 `86.0` 是 `6.8` 个百分点，与 `Flu` 栏 `5.2%` 不符；不转录波动数字。#404 LISA 的 `239` 对已见 v1 正文，v2 表注不是新训练机制。#77 Compositional Questions 的 4 月同标题摘要已存在，当前再次访问 OpenReview v1/v2 API 的 note/edits 与 forum 四种路径均为 403 challenge；这不推翻已可读取的稿件，也不认证当时权限。仍只在早期全文或权限时间可核时重开，不以它阻塞 CV 主题处理。

## 08-05 有界复算与确版处置

只处理北京时间 08-04 窗；下列短编号全部指 Friday CS 榜，例外明确写「旧 Thursday」。不重开已收家族或已签书稿。公开目录与证据续核不等于新材料的非作者日级签收。

### 榜单与具名校正

- 重取 [CS 08-04 11:52:53Z](https://web.archive.org/web/20230804115253id_/https://arxiv.org/list/cs/new)、[CS 08-05 00:30:01Z](https://web.archive.org/web/20230805003001id_/https://arxiv.org/list/cs/new)及 [CV 08-04 09:26:38Z](https://web.archive.org/web/20230804092638id_/https://arxiv.org/list/cs.CV/recent)。CS 正文的三个段头均为 Friday，414 个 ID 落在 216/33/165 三栏。此次两个 replay 返回字节相同（SHA-256 `956823157099fb7fb891f983ec13edf0a0af6e46f348d27bbcabf2baa1b8be75`），只算同档两次一致返回，不是两份独立原榜。对 New/Cross 逐行按完整 Subjects 重算，用带 `cs.CV` 的不同 ID 得 57 New + 7 Cross = 64；49 个 CV 主类 + 8 个其它 CS 主类 + 7 个非 CS 主类。49 个主类按 ID 倒序，前 25 个与单独的 CV 正文逐项相同（`2308.01907` 至 `2308.01626`，CV 正文 SHA-256 `b3e80838ace66a72b1da5d86ce76e5c8a850ae873a677497e86a9ef2e762db2e`）。足以核对重建集合与原首屏，不声称恢复原续页的 39 行顺序或其它分类。
- **#404 LISA**：[v1](https://arxiv.org/html/2308.00692v1) / [v2](https://arxiv.org/html/2308.00692v2) 本轮逐次提取正文四个表体与小节标题，空白归一后分别全部相同；另实读 §§3.2、4.2、5.2。239 对训练划分和适配已在 v1；v2 增补表注的 `ft` 解释和 DetGPT 相关工作，不能重收区域读出、训练或分数。核的是正文、表体和具名段，不推断所有图像字节相同。旧 Thursday 的 #404 是不同 ID；MEMIT 及已归相邻日的旧榜版本沿用前述具名核点，不重列。
- **#173 Correction**：[v1 PDF](https://arxiv.org/pdf/2308.01776v1) §3、Tables 1–2：表 1 测错误文本改回预设值及过度修改，表 2 换 SST-2/ChnSentiCorp 的情感分类任务口径，不能用前表正确改写率担保下游。SST-2 GPT zero-shot 表内 92.8→86.0 的直接差为 6.8 个百分点，`Flu` 却印 5.2%；不猜是哪个单元错，不转录统一降幅。保留为需独立抽核的纠错信号；可支持配对检查下游任务，不支持一条通用自动纠正规则。

### CV 精确 v1 分流

以下只给非作者准入所需的机制、反侧和拟议 owner，不推入 §3，不在 Books 落稿。

- **#64 VisAlign，送校准**：[v1 PDF](https://arxiv.org/pdf/2308.01525v1) §§3–5/Tables 2–3 把必须分类、必须弃答及人评本身分散的三组分开。Uncertain 保有整个人评票分布，用 Hellinger 读对齐；另算可靠性时，按原标签的人评概率阈值重新分到两侧（论文初始阈值 0.5），错误代价也单独改变。距离型在 Must-Act、概率型在 Must-Abstain 有不同侧的优势，Uncertain 下没有一种方法可靠恢复 11 类分布。留 `PLATFORM-EVALUATION-SYSTEM` Ch66：人评、答/弃决策和错误成本不能互代，现正文已将条件正确、覆盖和拒绝成本分开；不据此宣称通用视觉对齐。
- **#213 Plain DETR，送校准**：[v1 §§3、5.1–5.4、附录 Table 9](https://arxiv.org/html/2308.01904v1#S3) 单尺度头仍保全局 cross-attention；由上层预测框的角点到像素的偏移提供可学习 bias，不是硬裁搜索域。Table 2 在同基线分别比较 BoxRPB 37.2→46.1 AP 与 MIM 37.2→44.6，完整 50.9 还有框预测再参数化；Table 5 在所测单尺度输入上，监督预训仍可退而 MIM 缩小差距。Table 9 标准 cross-attention 9.9 fps、加 BoxRPB 9.5 fps；Table 6 同一 ViT-Base 的总体 AP 近似仍有小物体反退。拟归 `MULTIMODAL-REPRESENTATION` Ch23 的主干到空间读出，限定局部机制，不抄通用检测或加速结论。
- **#216 All-Seeing，送校准**：[v1 §§3.4–3.6、6.3–6.4](https://arxiv.org/html/2308.01907v1#S3.SS4) 原自动标签与人审标签是两种训练入口，概念频次分层的人审及复核不是对全数据标真值。Table 10 固定该档的区域清洗/不清洗（COCO 61.8→67.8、LVIS 46.5→54.0）；Table 11 另比较人审后适配，在 224 输入的 COCO 67.8→70.2，896 输入 76.7→80.0。不要拿 T10 和 T11 的 LVIS 无人审列拼接分母；也不能把扩大分辨率与增加监督算成同一因果。区域识别给真值框，不测定位召回或独立开放集正确；语料/评测近重未核。同归 Ch23 的区域语义消费，先只收数据制备的局部对照。
- **#128 BEVControl，备选转送校准**：[v1 §3、§5 Tables 2–3](https://arxiv.org/html/2308.01661v1#S5) 同时给前景框和背景道路条件时，独立嵌入对共用嵌入的前景 IoU 52.30→60.80、背景 2.90→3.18；不是比较两次不同几何的合成演示。跨相机分支另用 CLIP 覆盖区相似代理，邻视交互 79.50→82.30，加透视对应 82.70；不把这列当成真三维重建、传感可用或控制放行。分割/检测消费者误差、两路及配套模块成本须分开。拟归 `MULTIMODAL-GENERATIVE-PARADIGMS` Ch24，限受控前景/背景接口，不用单一 CLIP 分泛化。
- **#196 Coherent Sampling，证据已够，日期保留**：[v1 PDF](https://arxiv.org/pdf/2308.01850v1) §4.4 的机制和 [§§5.4–5.5](https://arxiv.org/pdf/2308.01850v1#page=7) 的局部实证：同一过去条件去噪器比较原始顺序、前缀补绘、以及用相邻提示合成过渡分布。Table 2 过渡距离 0.119／0.090／0.014；Table 3 加长过渡窗并非更好，过渡距离也不是整段语义正确，未配平端到端采样费。[给定 OpenReview 附件](https://openreview.net/attachment?id=LZIVauu2Sx&name=pdf)与 [v1 API](https://api.openreview.net/notes?id=LZIVauu2Sx)、[v2 API](https://api2.openreview.net/notes?id=LZIVauu2Sx)本轮均 403，论坛正文为 challenge。已证 Friday arXiv v1 事件，不据此推定别处首发或旧稿差额；只在同题公开附件、权限生效记录或带日期作者稿到达时定点解归属。
- **#116 / #151，范围关闭**：[DMRIB v1 PDF](https://arxiv.org/pdf/2308.01634v1) §§3–4/Table 4 实际区分共享与私有视图目标，但 E-FMNIST 等封闭小任务的聚类/类别论证不能识别两部分被现有多模态生成消费，部分基线为作者改成多视图接口；不把 probe 或聚类分数当输出机制变化。[Predictive Uncertainty v1 PDF](https://arxiv.org/pdf/2308.01731v1) §§3–5/Table 1 的迭代采样给连续输出局部替代值，所测相关性不是覆盖率或校准，同样不是推理后验的实机开销比较；保范围排除，不据相关性收通用置信。#211 UniSim 沿用 06-14 作者公告和 CVPR 正文的去重；只抽核这些具名项，不扩大 CV 队列。

### 静态工件、现有 Books 与日期边界

- XSTest 保留原候选行记录日期 `2023-08-04` 与原评分 `2 + 2 + 2 = 6`，不迁入其它日报。[v1 §§3.2、4、6](https://arxiv.org/html/2308.01263v1#S3)只覆盖 200 条单轮安全请求的误拒，不是双侧安全保证；[DataCite 登记](https://api.datacite.org/dois/10.48550/arXiv.2308.01263) 为 08-03 01:13:06Z，[GitHub Archive](https://data.gharchive.org/2023-08-03-10.json.gz)事件 `30869502438` 的仓库转公开为同日 10:18:35Z。二者均为北京 08-03；仓库事件只证仓库可见，不证明全文在仓。旧候选行排除出 08-04 窗，亦不当正面证据或 Books。

- 两个 llama.cpp 原始 release 的实际 HTML `relative-time` 仍为 08-04T12:09:29Z / 12:11:09Z；同页另有 2024-01-16 的 tag 验签字段，不代发行时钟。#2488 的文件写入器不再持有整状态缓冲，原内存 API 保留，但 K/V 临时向量和 logits 容量 padding 仍分配；不作运行时或兼容性证明。#2391 通过 `lock.release()` 转移锁的释放责任，确版 `httplib.h` 的 `Response` 析构用成功标志调用 releaser，应用回调不读该标志；JS 只拼未完行且仍逐块独立解码。Ch42 实有生成停止、文本提交和资源完成三条边界；这两个静态事件不签断连、取消、UTF-8 跨块或完整协议实现。
- CASSINI 已签 POST 不重作；只确认 [Ch63](../../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#fragmentation-为什么会发生) 的两段仍位于 Arnold 后、Gang/Queue/Fairness 前，Books 只有一个 `SF-2023-ARXIV-2308-00852`，未见落点/身份漂移。只读复查已判覆盖的正文：[Ch8](../../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#表示可读干预有效与原生计算是三种证据) 明分训练支持、探针读出、干预与原生计算，能承载算术和多模态神经元的限制；[Ch29](../../../../../books/part-04-training-system/29-sft.md#教师选择先固定数据与最终产物) 将教师训练人口、学生实际消费及总费用分开，并明确末答正确不验中间推导。沿用已有处置，不据只读核对增书或代签日级。
- **旧 Thursday #77 / #203**：#77 作者仓在 07-12 的 [精确树](https://api.github.com/repos/timhartill/unseen_questions/git/trees/7baec0caf46c7a7fccac5ff1a90f06ff03e46483?recursive=1)返回完整 409 条路径且无 PDF/TeX；Releases 返回空，不是过去可见性证明。与 4 月 TMLR 摘要合并仍无可定日完整稿。#203 的 [作者仓元数据](https://api.github.com/repos/paul-rottger/xstest) 明记 07-28T09:42:16Z 创建，但不记可见性变更；确版正文仅安全请求的误拒及单边限制，不读或复制测试样本。维持旧日期和待独立裁定，不以当前存在的仓或晚版样本补首发。

## 前窗候选原记录

以下六条仅保留原表日期、证据和既有 Books 回执，不是本窗候选，亦未迁到相邻日报。逐项复取 arXiv v1 的提交与 DataCite findable 登记，公告下界均为 08-03 00:00Z，登记上界（UTC）分别为 CASSINI 01:03:27、ImageBrush 01:04:43、DToP 01:08:03、Arithmetic 01:10:34、Multilingual 01:12:10、Patch-DM 01:14:20，整体均落北京时间 08-03。CASSINI 的 Ch63 已写内容与独立技术复核有效，仅隔离历史归期。

| 材料 | 原行日期（保留） | 原判断 | 原审阅结果 | 原 Books 处置 |
| --- | --- | --- | --- | --- |
| [CASSINI](https://arxiv.org/html/2308.00852v1) | 2023-08-04 | 在基线目标等价的放置之间按共享链路通信相位再排序，并向运行时交付错峰；2 + 3 + 2 = 7 | 深入完成 | 整合：`PLATFORM-GPU-SCHEDULER` [Ch63 拓扑段末、Gang 小节前](../../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#fragmentation-为什么会发生)，独立写后复核通过 |
| [ImageBrush](https://arxiv.org/abs/2308.00906v1) | 2023-08-04 | 将已有前后图像对的网格补全拓展为可另读示例语义的潜空间编辑；2 + 1 + 2 = 5 | 标准完成 | 仅报告：已知示例接口的具体实例；新增注入对照不足以证明操作与外观解耦或改变通用接口 |
| [DToP](https://arxiv.org/abs/2308.01045v1) | 2023-08-04 | 稠密预测中逐层结束部分 token 的计算，同时保留逐位置输出和少量上下文代表；2 + 1 + 2 = 5 | 标准完成 | 仅报告：保留类代表是所测稠密分割实现的局部取舍，未建立可通用的时延或精度边界 |
| [Arithmetic with Language Models](https://arxiv.org/abs/2308.01154v1) | 2023-08-04 | 以二元算术的分布外泛化与表征探针约束“只记答案”和“形成算法”的判断；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8 表面统计与可复用结构](../../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#从表面统计到可复用结构)，区分训练支持、行为外推和算法因果证据 |
| [Do Multilingual Language Models Think Better in English?](https://arxiv.org/abs/2308.01223v1) | 2023-08-04 | 以同一模型自翻译改写评估对照，不把外部翻译器能力直接归给被测模型；2 + 1 + 2 = 5 | 标准完成 | 仅报告：多了一条受限推理路径，未识别内部工作语言；结果随输入构造和额外调用变化 |
| [Patch-DM](https://arxiv.org/abs/2308.01316v1) | 2023-08-04 | 用特征空间的相邻块拼接处理局部扩散生成边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：保留特征移窗这个实例，证据未建立可推广的整图质量或内存—成本边界 |

### [CASSINI](https://arxiv.org/html/2308.00852v1)

**机制。** [§3–4、算法 1–2](https://arxiv.org/html/2308.00852v1#S4)：Themis 先决定公平目标下的 worker 数，交出至多 10 种同 finish-time fairness 的实际放置（§5.1 的设置）；Cassini 按周期性带宽 profile 对每条共享链路求相对偏移，再按链路平均兼容性给放置排序。作业—链路二分图保留跨链路一致性约束；算法直接剔除有环候选，算法 1 保证的是给定无环图、给定组件锚点下的相对时移一致，不是证明有环必无解、也不证明全局最优。节点 agent 对选中作业推迟紧接的一轮迭代；后续按观测漂移调整，而非每轮统一暂停。[HotNets 2022 前作](https://conferences.sigcomm.org/hotnets/2022/papers/hotnets22_rajasekaran.pdf)已有单链路圆模型与阶段兼容性；本窗增量是集群级图约束、放置排序及运行时交付，不把单链路想法再算新。

**证据边界。** [§2.2 图 2](https://arxiv.org/html/2308.00852v1#S2.SS2)在相同共享链路、两个 VGG19 数据并行作业、各 1,000 次迭代的条件下，比同时启动与只延后其中一个作业；这是同放置下的局部时移对照，不是集群收益拆分。[§5.1–5.7](https://arxiv.org/html/2308.00852v1#S5)的主要集群对照用 24 台单 A100 40 GB、50 Gbps RoCEv2 节点及 2:1 上联超订阅逻辑拓扑，比 Themis / Pollux 与各自的增强版；§5.6 另用 6 台双 GPU。集群结果共同改变 placement 和 phase，表 2 的低兼容快照有作业反退；链路平均分也不是最坏链路保证。§5.7 的调整门槛是通信相位起点偏离理想迭代时间的 5%，只在三个快照观测调整频率；profile、排序、实际等待及纠偏均有成本。未核实现或复现，不给集群结果做逐项性能归因。

**Books 已整合，独立写后复核通过。** 主会话已核精确 v1 算法 2、§§3–4、§§5.1–5.7 与 HotNets 前稿，并在 `PLATFORM-GPU-SCHEDULER` [Ch63 拓扑段](../../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#fragmentation-为什么会发生)末、Arnold 段之后、Gang/Queue/Fairness 之前写入两段。本会话未写书稿，已对照实际两段及前后文：从单作业通信组的拓扑映射转到多作业共享上联的周期争用，公平等价候选再排序并交运行时延后下一迭代；有环候选只是不在该原型的求解范围，漂移纠正依赖可观察且足够稳定的通信节奏，不承诺任意漂移下的稳定性。其后的 gang、队列和公平规则仍各自成立；链路有余量、节奏不稳或成本抵消收益时保留原调度。正文未写入分项提速、最坏链路或生产保证。此处关闭 §5 原列的 CASSINI 单项交接，不代表当日或其余候选已验收。

### [ImageBrush](https://arxiv.org/abs/2308.00906v1)

原榜 #56；[v1 §3、图 2](https://arxiv.org/html/2308.00906v1#S3)将编辑前后图与待编辑输入排进网格，以潜空间修补补全输出格；共享视觉编码与双向 prompt encoder 从示例和查询中提取关系，再经 cross-attention 注入中间块。[NeurIPS 2022 前作](https://yossigandelsman.github.io/visual_prompt/)已有前后图对、查询与网格修补，本版增量是把另行编码的视觉关系注入去噪器，不是首次使用图对。§4.1 合成验证按编辑操作留出；§4.2 图 3 和 §4.3 图 4 的文本方法接收指令或结果描述，不是相同的输入信息；表 1 比其他示例/视频系统，不隔离模型和训练差异。§4.4 表 2 去掉额外注入仍保留网格，支持该分支在本设置中有用；循环编辑 FID 由同一模型产生，不是独立语义评分，也不隔离复制外观。指令图与查询差异大或改动细微时仍失败；不宣称视觉总胜过文本或学到了不依赖对象的操作。题名/作者核及[同家族 NeurIPS 正式稿](https://papers.neurips.cc/paper_files/paper/2023/hash/98530736e5d94e62b689dfc1fda89bd1-Abstract-Conference.html)未带来早于原榜的同贡献原件；不把正式稿实验倒填 v1。Ch24 已把前后状态的变化条件与外观承载分开，这里的新增条件分支留作受限实例。

### [DToP](https://arxiv.org/abs/2308.01045v1)

原榜 #116；[v1 §§3.2–3.4](https://arxiv.org/html/2308.01045v1#S3)用阶段辅助头的最大类别概率决定退出，退出位置的预测最后拼回稠密输出，对每个出现类别仍保留至多 top-k 个高信心 token 随低信心 token 进入后续层。§4 表 1 直接裁剪损失精度；表 5 相近算量下直接移除为 82.6 GFLOPs / 48.7 mIoU，保留 top-k 为 83.6 / 49.5，混合 Average & Top-k 也达到 83.6 / 49.7；表 4 增加一段裁剪可少算但降分。所核 v1 §4 报 GFLOPs/mIoU，未披露对应实际 GPU 延迟、动态 batch 尾部或吞吐；[后续 ICCV 稿](https://openaccess.thecvf.com/content/ICCV2023/papers/Tang_Dynamic_Token_Pruning_in_Plain_Vision_Transformers_for_Semantic_Segmentation_ICCV_2023_paper.pdf)不替 v1 补值。[Ch23 密集空间输出](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#从主干表示到密集空间输出)已要求稠密读出保存空间映射；本项区分「结束计算」与「删除输出」，但不把所测类代表个数或 FLOPs 降幅写成通用策略。

### [Arithmetic with Language Models](https://arxiv.org/abs/2308.01154v1)

原榜 #161；[v1 PDF §3.2、§§4.4–4.5，图 4–5](https://arxiv.org/pdf/2308.01154v1#page=6)用从头训练的 701K encoder-decoder 分开学 7-bit 加和乘。在同样保留 4096 样本作验证时，留出 Hamming 近邻区与留出数值连续方块不是同一难度；后者比训练序列准确率低约 5–10 个百分点。以对角输入子集 `(A,A)` 比较隐层距离与数值/符号距离的相关性，加法信号比乘法清晰；对角切片也不覆盖一般二元输入。证据支持应控制切分的表示几何，不能证明网络执行特定算术程序、唯一的编码/回归/解码因果路径、跨位宽泛化或一般 LLM 推理。Ch8 已要求将训练支持、表示读出和行为分开，并用实际中间值干预讨论哪条路径被消费；不另以相关性作内部程序证据。

### [Do Multilingual Language Models Think Better in English?](https://arxiv.org/abs/2308.01223v1)

原榜 #189；[v1 §2–3、表 1 和图 3](https://arxiv.org/html/2308.01223v1#S2)核七个主模型（XGLM、LLaMA）在翻译来源的五类任务，direct 与同模型先自译英文再做题比较，另以 NLLB 为外部译器对照。翻译用 FLORES-200 4-shot、逐输入字段 greedy；MGSM 另用 8-shot，其他采用候选似然。各模型平均分有利于 self-translate，但小 XGLM 有分任务反例；高、低资源的图 3 比较只汇总 XStoryCloze、XCOPA、XNLI，不能搬到五项全体；NLLB 仍可能更强。换语言时同时换了翻译路径与调用预算，Limitations 明确更慢且测试文本是译出的；这只支持受限工作点的路径选择。[Ch66 人口约束](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布)已有同类评价原则，不把额外调用与翻译来源混杂解释为模型在内部用英语思考。

### [Patch-DM](https://arxiv.org/abs/2308.01316v1)

原榜 #224；[v1 §4 图 2–3、式 5–7](https://arxiv.org/html/2308.01316v1#S4)在每步 U-Net 编解码之间裁分邻块特征、拼成移位窗口再去噪，边界需 padding。§5.1 的 1024×512 路径将训练图缩到 224×224 取 CLIP 条件并逐图优化条件；256×256 路径另训图像 encoder，无条件生成还需 latent prior。图 4 用更多块展示 2048×1024，不是该尺寸的质量/显存基准；图 9 去全局条件仍可有局部一致但整体质量降，去位置条件会位置错乱。表 4 小样本消融及图 9 支持所测特征移窗能减轻接缝，FID 不是接缝专用计量；表 2 对强全图模型并非总优，参数量不能替代端到端显存、通信或延迟。Ch24 已分开讨论局部窗口与全局条件/一致性；这里保留特征移窗的原始实例，不采用无界扩展或净省内存的断言。

