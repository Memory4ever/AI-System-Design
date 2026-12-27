# 2023-09-01 Daily：来源与初筛

本窗仅北京时间 2023-08-31（UTC 2023-08-30 16:00 至 2023-08-31 16:00，左闭右开）。本对话只负责这一日的材料和日报；不写共享文件，不用 Catchup，不恢复混元。

## arXiv 公告恢复

- [同期官方日程，2023-08-03 固定版](https://github.com/arXiv/arxiv-docs/blob/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)（[原件](raw/arxiv-availability-20230803.md)）：周三 20:00 EDT 对应本窗 08:00 BJT，前一个截止为周二 14:00 EDT，本次截止为周三 14:00 EDT；2023 例外表中邻近的是美东 8 月 17 日、9 月 4 日，不含 8 月 30 日。日程给名义批次和延期边界，不给逐篇归属。
- [同期官方 cs/recent 回放](https://web.archive.org/web/20230831022159id_/https://arxiv.org/list/cs/recent)（[压缩原件](raw/arxiv-cs-recent-20230831022159.html.gz)）：抓取时间 2023-08-31 02:21:59Z，页内首批标 `Thu, 31 Aug 2023`，实际正文停在该批 313 项中的前 25 项；不是 313 项均已恢复。CDX 检索 20230830～20230901 的 `cs/new` 只返回 09-01 抓取，不能以其索引日期推定当窗。另已定位 `cs.CV/new` 20230831051206 与 `cs.DC/recent` 20230831140859，待核回放正文及覆盖。
- 主题按 ROADMAP 的语言/多模态架构、长上下文、数据和后训练、并行与推理执行、基础设施、Agent/检索/评估。宽榜只供相关标题查漏，不是 313 项的逐项待办。早于或晚于本窗的明确归属不改日期。
- [CDX 原始索引](raw/wayback-arxiv-cs-cdx.json)：`arxiv.org/list/cs*`，`from=20230830&to=20230901`，HTTP 200 过滤，实取 JSON。仅是回放清单。
- [cs.CV/new 当窗原榜](raw/arxiv-cs.CV-new-20230831051206.html.gz)（[回放](https://web.archive.org/web/20230831051206id_/https://arxiv.org/list/cs.CV/new)）：页面实际标题 `Thu, 31 Aug 23`，末项 #127，50 New / 15 Cross / 62 Replace。New/Cross 初看多模态 grounding、生成与图像编辑、视觉预测和具身；Replace 定点核有希望实际改变知识的版本，不把所有修订排成审阅队列。
- [cs.DC/recent 原件](raw/arxiv-cs.DC-recent-20230831140859.html.gz)（[回放](https://web.archive.org/web/20230831140859id_/https://arxiv.org/list/cs.DC/recent)）：本窗组读到下一个日期标题前止，一共 9 项，Hanayo 为大模型并行命中；其他涉及通用运行时、共识、GNN、资源租用、参数服务器、HPC 故障预测等，不直接构成大模型系统候选。Recent 不排除未见的 Replace。
- [次日 cs/new 原榜](raw/arxiv-cs-new-20230901120742.html)实际三段皆标 `Fri, 1 Sep 23`，是右边界对照，不纳作本窗。它有 516 项，不补齐前一天的 313 项。

## arXiv 主题补检

DataCite 仅找具名 v1/日期线索。在 `api.datacite.org/dois` 用 `client-id=arxiv.content`、`registered:[2023-08-31T00:00:00Z TO 2023-08-31T15:59:59Z] AND titles.title:(…)`、`page[size]=250&page[number]=1`；四路均只有一页、无 `next`，依次 13、12、11、15 条（合计 51 行、47 个不同 DOI，含非目标分类）。原件：[语言/训练](raw/datacite-discovery-language.json)、[系统](raw/datacite-discovery-systems.json)、[多模态](raw/datacite-discovery-multimodal.json)、[Agent/评估](raw/datacite-discovery-agent.json)。词组实际含 language model、LLM、Transformer、in-context、tokenizer、foundation model、pretraining、alignment；GPU、accelerator、kernel、inference、parallelism、collective、offload、scheduler、quantization、compression；vision-language、text-to-image、world model、video prediction、diffusion model、robot policy；tool use、retrieval、benchmark、reasoning、calibration、reward model 等。登记窗从名义发布下界起，不覆盖前一晚未预期发布，也不覆盖晚登记、无 DOI 或旧 DOI 的 Replace；四路的无结果不能作整类覆盖。LM-Infinite 当前 DOI 标题用复数，未从四路召回但已由官方榜发现。

[官方 Atom 查询原件](raw/arxiv-topic-submission.atom)用 12 类 OR、提交时段 `202308291800..202308301759`（UTC 对应名义截稿区间）及题目词组；`start=0,max_results=100`，`totalResults=31`，此页读完。原件的 feed title 保存了完整查询式。返回当前版本，不能用其 updated 或标题替换旧版；例如 [2309.00642](https://arxiv.org/abs/2309.00642v1) 虽在提交窗，最终 ID 属 9 月且 [DOI](raw/datacite-2309.00642.json) 09-06 才登记，绝不由 submittedDate 塞进本窗；其内容是领域术语抽取，也不为排除追问精确公告日。此路不包含已更早提交但延期到窗、日期后修订或无标题词的所有项目。

同期分类标题补检已读取 [PL](raw/arxiv-cs.PL-recent-20230831141002.html) 本日 8 项（AskIt 命中），以及 09-01 回放中标 08-31 的 [AR](raw/arxiv-cs.AR-recent-20230901121857.html) 3 项（CNN 加速器等）、[IR](raw/arxiv-cs.IR-recent-20230901122006.html) 9 项（以推荐和索引为主）、[MA](raw/arxiv-cs.MA-recent-20230901123241.html) 3 项（协调建模/逻辑非 LLM Agent）、[PF](raw/arxiv-cs.PF-recent-20230901123656.html) 1 项（逻辑规则基准），均停于下一个日期前。该 [OS](raw/arxiv-cs.OS-recent-20230901123539.html) 页面最晚显示 08-22，未看到 08-31 分段。[CL](raw/arxiv-cs.CL-recent-20230901120910.html)、[LG](raw/arxiv-cs.LG-recent-20230901123124.html)、[AI](raw/arxiv-cs.AI-recent-20230901120836.html) 的回放皆止于 09-01 首 25 项，08-31 的分段正文未恢复；[RO](raw/arxiv-cs.RO-recent-20230901123815.html) 重试成功，08-31 分段只有前 2/16 项（传统控制方向），以 CV Cross 与主题查询补机器人模型线索。[CS pastweek CDX](raw/wayback-arxiv-cs-pastweek-cdx.json) 在该三日无可索引 200 快照，不足以判断页从未存在。不能以这些部分入口宣称全公告覆盖。

## 首批准入校准

协调者的非作者初校回执已收到：确认下列三例精确 v1 和当窗归属、准入理由，以及两个代表性排除；要求 RAFT/TAPIR 核对真实父子版本差额及公告日期，其他后批线索不予批量准入。该回执只覆盖首批准入，不是证据与 Books、整日 §6 的通过。

以下为完整题摘到初筛判断，不是正文审阅。回放的当窗组同时提供具名直接证据；同 DOI 的 DataCite 登记方 `arxiv.content`、状态 `findable`，下界依据同期日程，精确 v1 历史与 JSON 的第一条 Submitted 一致。三例的名义公告下界均为 08-31 00:00Z；不把 DOI 登记时刻当实际公开时分。

| 条目 | 初筛及可核事实 |
| --- | --- |
| [LM-Infinite v1](https://arxiv.org/abs/2308.16137v1) | 拟准入，榜 #17；[DOI 原件](raw/datacite-2308.16137.json) `registered=2023-08-31T01:33:58.000Z`。预训练固定长度时，直接增加注意力范围会引入未见距离等分布偏移；用 Λ 形遮罩和距离上限分别约束可见集合和距离，无需更新权重。改变已有模型是否必须加长训练的选择；拟核 Ch22。摘要所述流畅度、生成、passkey 不等于任意全文回读，当前未采用效能数字。 |
| [BSDetector v1](https://arxiv.org/abs/2308.16175v1) | 拟准入，榜 #7；[DOI 原件](raw/datacite-2308.16175.json) `registered=2023-08-31T01:34:52.000Z`。黑盒 API 缺 logits，用多次回答的比较与模型自评合成逐答置信分；QA 中还试验按置信度重选回答。值得核相对于单看自评或多数采样能带来什么、付出几次调用；拟核 Ch66。 |
| [类比推理反证 v1](https://arxiv.org/abs/2308.16118v1) | 拟准入，榜 #21；[DOI 原件](raw/datacite-2308.16118.json) `registered=2023-08-31T01:33:32.000Z`。直接针对 [Webb 等的原主张](https://arxiv.org/abs/2212.09196)，提供字母串类比变体和失败观察。改变能否由原题成功外推零样本规则；不预设记忆是唯一解释，也不等于所有类比失败；拟核 Ch8。 |
| [SAM-Med2D v1](https://arxiv.org/abs/2308.16184v1) | 代表性范围排除，榜 #3。以医疗图像与掩码微调 SAM，增加医疗分割的提示和测试覆盖；原摘要的实际支持集中于医疗域适配，按 ROADMAP 科学应用暂缓，不引入具体领域操作。 |
| [CorrEmbed v1](https://arxiv.org/abs/2308.16126v1) | 代表性贡献排除，榜 #19。用服饰标签距离与 Torchvision 嵌入距离的相关度评估相似推荐；新指标在本工作中的主张和实测均围绕服饰检索，未给出主线多模态基础模型或系统评估边界。不是因为它的实验是局部实验才排除。 |

## 后续初筛（未冒充校准结果）

本表保留当时的候选假设和改判依据；当前进入报告的家族、证据深度与 Books 初判见 [EVIDENCE](EVIDENCE.md) 和[日报 §3](../../01/README.md#3-候选与判断)。

| 条目 | 题摘证据、归属与建议 |
| --- | --- |
| [Hanayo v1](https://arxiv.org/abs/2308.15762v1) | DC 当窗分段与 [DOI](raw/datacite-2308.15762.json) 双证。两份模型的双向流水线以常驻权重开销换气泡；改用不重复制模型的波形排程及执行运行时。拟核 Ch38 的气泡/峰值活跃与硬件条件，不采用摘要的最大吞吐值。 |
| [FPTQ v1](https://arxiv.org/abs/2308.15987v1) | [DOI](raw/datacite-2308.15987.json) 落窗。不更新权重训练时，W4A8 易受激活异常值影响；以按层激活处理（含对数均衡）与细粒度权重量化应对。可改变 W8A8/W4A16 选择；拟核 Ch49 的精度可行性，不从量化位宽推实际 kernel 或服务收益。 |
| [Peering Through Preferences v1](https://arxiv.org/abs/2308.15812v1) | [DOI](raw/datacite-2308.15812.json) 落窗。rating 与 pair ranking 不只是同一偏好的两个便宜编码；作者让两种反馈协议分别进入训练和评估，观察相对排序随评估协议改变。拟核 Ch31、由 owner 调整与 Ch66 的交接；不将摘要数字外推所有标注者。 |
| [Can transformers learn the GCD? v1](https://arxiv.org/abs/2308.15594v1) | [DOI](raw/datacite-2308.15594.json) 落窗。题摘明确区分输入表示进制与训练分布，并报告均匀、对数均匀和按标签平衡时可预测因子集合不同，最均匀标签还破坏确定性。拟核 Ch4/8 的学习到算法与学到分布捷径之分；不因为模型小而排除。 |
| [RoboTAP v1](https://arxiv.org/abs/2308.15975v1) | CV Cross、[Google DeepMind 同日原文](https://deepmind.google/research/publications/38759/)和 [DOI](raw/datacite-2308.15975.json) 双向身份支持。少样本模仿不必总从示范动作回归，可用可追踪视觉点表示示范中所需运动，再交给独立低层闭环。拟核 Ch26，术语不把它称作通用 VLA；v2 提交晚于 v1，尚不把它混入本窗。 |
| [MMVP v1](https://arxiv.org/abs/2308.16154v1) | CS #10、CV New、[DOI](raw/datacite-2308.16154.json)。未来帧预测时把跨帧 patch 运动预测与像素外观保真分开；拟核 Ch25 的状态与渲染分工，非世界模型可控性证明。v2 提交在 BJT 08-31，不能单凭提交把 v2 当本窗公告。 |
| [GREC v1](https://arxiv.org/abs/2308.16182v1) | CS #4、CV New、[DOI](raw/datacite-2308.16182.json)。先前 [CVPR GRES](https://openaccess.thecvf.com/content/CVPR2023/papers/Liu_GRES_Generalized_Referring_Expression_Segmentation_CVPR_2023_paper.pdf) 已有 gRefCOCO 和零至多目标，不重报数据和一般约束。这里新增框集合输出的精确匹配与 N-acc 对照，[v1 §3.2](https://arxiv.org/html/2308.16182v1#S3.SS2) 定点确认固定 top-k 与可为空输出的评估区别；拟仅保框集合语义是否改变评估选择。 |
| [AskIt v1](https://arxiv.org/abs/2308.15645v1) | PL 当日分段与 [DOI](raw/datacite-2308.15645.json)。同一类型化接口可选择调用模型或预先生成普通函数来减少持续调用，类型提示不等于硬约束或语义正确。拟核 Ch78；保编译路径的正确性与成本边界。 |
| [MerA v1](https://arxiv.org/abs/2308.15982v1) | [DOI](raw/datacite-2308.15982.json) 落窗。先核单 adapter 在少样本中反超 AdapterFusion 的报告，再看不增加运行时组合层的静态合并，以及 "same-track" 是否有独立增量。初拟准入，不将 PLM adapter 直接称为大模型 LoRA。 |
| [World Models and Curiosity v1](https://arxiv.org/abs/2308.15852v1) | [DOI](raw/datacite-2308.15852.json) 落窗。仿真探索覆盖不能外推动态真实环境，作者在大尺度或变化场景观察到重复探索。是反例候选而非新 SOTA；拟核变化类型、重复率和可归因范围。 |
| [Jais v1](https://arxiv.org/abs/2308.16149v1) | CS #12 与 [DOI](raw/datacite-2308.16149.json) 证 arXiv 当窗，但[共同作者机构 08-30 已发布模型且链接 white paper](https://mbzuai.ac.ae/news/meet-jais-the-worlds-most-advanced-arabic-large-language-model-open-sourced-by-g42s-inception/)，[原链接](https://www.inceptioniai.org/jais/docs/Whitepaper.pdf)现不可取，[08-28～09-03 精确 URL CDX](raw/wayback-jais-whitepaper-cdx.json)无 HTTP 200 项。不把新 ID 当首正文，也不因模型发布证明相同全文已经公开。需同期 white paper 回放或有可靠出处的同日正文，核训练混合与对照是否已公开；目前隔离。 |
| [READ v1](https://arxiv.org/abs/2308.15698v1)、[WeatherBench 2 v1](https://arxiv.org/abs/2308.15560v1) | 范围排除例。READ 调整卷积乘累加顺序缓解电路时序错误，但作者仅给 VGG/ResNet 的特定数据流，未给适用于大模型加速器的依赖证据；WeatherBench 2 检验天气预报，不借评估 owner 绕开暂缓。 |
| 安全信号：`2308.15727`、`2308.15692` | 分别涉及训练数据隐私与图像安全；只记身份、潜在防御评估意义与独立核查需要，不记录提取、规避或可复用操作。 |

### 重要修订与排除的确版停点

- **RAFT v3 一项。** CV Replace #120；以父子 PDF 版印和 Eq. 4–5、Fig. 3、Table 6 确认惩罚加在监督选样，已入[作者证据](EVIDENCE.md#raft-v3重要修订深入不重复评分)。不重报父版或重评分。
- **TAPIR v2 一项。** CV Replace #98；父子 PDF 确认 v2 新 §7/附录的从轨迹到像素生成，已入[作者证据](EVIDENCE.md#tapir-v2重要修订深入不重复评分)。不从样例推物理有效性。
- **BinaryViT 撤回信号。** CV Replace #92 对应 08-30 提交的 v2；[当前官方 v3 撤回](https://arxiv.org/abs/2305.14730)理由涉及计划实质修改标题和方法，不是排版。当前不采用旧版的效率/精度证据，不评分，交非作者复核排除。
- **Exposure Bias v2 仅元信息。** CV Replace #127 为 [v2](https://arxiv.org/abs/2308.15321v2)；[v1](https://arxiv.org/abs/2308.15321v1) 首公告用[同 DOI](raw/datacite-2308.15321.json)限定为 BJT 08-30。两份 PDF [v1](https://arxiv.org/pdf/2308.15321v1)/[v2](https://arxiv.org/pdf/2308.15321v2) 各 15 页，去版印后文本差异只在首页署名单位与联系字段，420×600 渲染比较也仅首页变。故不重报 v1 Epsilon Scaling，也没有窗内实质修订；这同时给 Moonshot 2023-08 的具名团队入口证据，不能记机构尚不存在。
- **Bard 视觉评估 v2。** 原榜 #102；[v1](https://arxiv.org/pdf/2307.15016v1)/[v2](https://arxiv.org/pdf/2307.15016v2) 各 7 页，去版印的提取文本差异只在第 2 页，初见示例图面板编号更换；未见新评估人口、方法或定量结论，不因它是 Bard 评估重报原版。图本身可作独立抽核。
- **SyViC v2 / DREAM v3：确认为重要修订。** CV Replace #85 / #76，对照精确父子版后，SyViC 的 Table 7 两行零样本值互换且正文未同步；DREAM 增加 Table 3 的到目标迭代分项和 Table 6 的 ImageNet-1K 小幅对照。详见[作者证据](EVIDENCE.md#syvic-v2重要修订深入不重复评分)，不重报父版已披露的核心方法或把挂链接算同日 artifact 发布。
- **CLIP 构成推理的早稿信号。** [单篇 2308.15887 v1](https://arxiv.org/abs/2308.15887v1) 当窗 CV Cross、[DOI](raw/datacite-2308.15887.json)落窗，且作者页自指 EPTCS 385 合刊。[合刊 DOI](raw/datacite-2308.14898.json) 将合刊限定到 BJT 08-30；[合刊 v1 原始 HTML](raw/eptcs-385-arxiv-v1-source.html.gz)已恢复，由 [arXiv src](https://arxiv.org/src/2308.14898v1) 直接提供，约第 116–118 行只有标题、作者、页码和单篇出版 DOI，不嵌该稿正文。[出版社目录原件](raw/eptcs-385-toc.html)显示 09-12 正式出版，[合刊 v1 PDF 路径](https://arxiv.org/pdf/2308.14898v1)返回 404。因此早于本窗的是目录，尚未证早于本窗有完整稿；需核单篇 DOI/作者稿何时实际可读，不能把目录当重复审阅凭据。

## 具名后批续核

2026-12-16（+08:00），仅核本窗留有停点或已保存 DOI 的具名线索。沿用同期日程与发号规则；下表的精确 v1 `Submitted` 与 arXiv 历史或确版一致，DataCite 原件均为 `arxiv.content` / `findable`。对纳入的三个 v1，最早公告界为 `2023-08-31T00:00:00Z`，登记给最晚界；整个区间归 BJT 2023-08-31，登记不是实际公告时刻。重要修订使用同期 CV Replace 直接归属，不用旧 DOI 登记时间给新版本定日。

| 条目 | 日期与准入／排除判断 |
| --- | --- |
| [主动提问式机器人规划 v1](https://arxiv.org/html/2308.15684v1) | [DOI](raw/datacite-2308.15684.json)：v1 提交 `2023-08-30T00:54:44Z`，登记 `2023-08-31T01:23:28.000Z`。不是因流程改写而准入：同模型的澄清对话补入一部分信息，仍有字段遗漏和擅自扩展任务，改变能否把模型自判“已明确”当作放行条件。仅审防御性阻断判断与对话证据。 |
| [ZIP v1](https://arxiv.org/abs/2308.15854v1) | [DOI](raw/datacite-2308.15854.json)：v1 提交 `2023-08-30T08:40:15Z`，登记 `2023-08-31T01:27:26.000Z`。相对于已有反演和文本方向指导，新增的是把生成的视觉参照译成冻结编辑骨干中的属性增量，并用文本监督训练该接口。这是额外条件与训练路径，不是已有反演本身，也不将零样本命名当全链免训练。 |
| [DTrOCR v1](https://arxiv.org/abs/2308.15996v1) | [DOI](raw/datacite-2308.15996.json)：v1 提交 `2023-08-30T12:37:03Z`，登记 `2023-08-31T01:30:42.000Z`。§3、§4.5 的具体增量是直接 patch 输入加语言权重初始化足以在受测 OCR 上替代独立深视觉编码器，而同 GPT-2 对照在中英文有小幅相反结果；不是仅换任务后报榜单。 |
| [WALL-E v1](https://arxiv.org/html/2308.15962v1) | 已有 [DOI](raw/datacite-2308.15962.json)。完整题摘及 §4/Table 1：语言指定、视觉定位和抓取的逐级下降可用作范围核查；论文组合现有对话与抓取部件，桌面组变化下没有隔离对话策略或连接设计的对照，不能据阶段读数导出可替代的状态／控制设计。作者初判不入池，保留真实闭环失败作为独立抽核线索；不另花成本追究不影响排除的首公开日期。 |

### 已有主题查询的定点查漏

从已取四路 DataCite 的 47 个唯一标题中筛接近主线且未有处置的机制，不去别的日期或扩大分类。以下拟入项的共同最早公告界仍为 `2023-08-31T00:00:00Z`，均在相同 `arxiv.content` / `findable` 的登记最晚界内落到 BJT 08-31；精确版本与提交见所链原件。只读临近题摘和必要正文，即停于支持该判断的机制及评价。

| 条目 | 归属与增量 |
| --- | --- |
| [PROOFREAD v1](https://arxiv.org/html/2308.15851v1) | [多模态原始 JSON](raw/datacite-discovery-multimodal.json)，DOI `10.48550/arxiv.2308.15851`，v1 提交 `2023-08-30T08:35:31Z`、登记 `2023-08-31T01:27:22Z`。新增对生成知识的使用价值门，而不是只将外部模型内容拼进视觉问答；可比较模型置信度与有监督的有害性筛选。 |
| [AnoVL v1](https://arxiv.org/abs/2308.15939v1) | [多模态原始 JSON](raw/datacite-discovery-multimodal.json)，DOI `10.48550/arxiv.2308.15939`，v1 提交 `2023-08-30T10:35:36Z`、登记 `2023-08-31T01:29:24Z`。CLIP 全局预训不提供默认的逐 patch 定位；从同一骨干重读局部表示，为重编码滑窗提供对照，TFA 和 TTA 分账。 |
| [ITERS v1](https://arxiv.org/abs/2308.15969v1) | [Agent/评估原始 JSON](raw/datacite-discovery-agent.json)，DOI `10.48550/arxiv.2308.15969`，v1 提交 `2023-08-30T11:45:40Z`、登记 `2023-08-31T01:30:05Z`。针对已奖励轨迹中不希望复现的片段做附加惩罚及解释条件增广；检验原奖励与纠正强度的关系，不能由题目把规则代理反馈当真人。 |
| [多模态翻译的视觉反事实 v1](https://arxiv.org/pdf/2308.16075v1) | [精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2308.16075)，v1 提交 `2023-08-30T14:52:14Z`、登记 `2023-08-31T01:32:33.000Z`。随机同人口图片比无图基线更接近配对图，从而限制把多模态增益当作利用视觉语义的判断；不因是翻译任务排掉这一反事实。PDF 核 v1，不拿 v2 或 ACM 稿替代。 |
| [Neural MMO v1](https://arxiv.org/abs/2308.15802v1) / [Few-shot 图像生成 v1](https://arxiv.org/abs/2308.16110) | 前者完整题摘是封闭比赛中标准 RL 与领域工程的比较，未提出模型驱动 Agent 的协作、委派或反馈契约；后者完整题摘的局部纹理注入与全局判别绑定单类别少样本生成，未提出基础模型的可比替代路径。保留为范围／预计长期增量的非入选抽样，不为已排者追精确日。 |

安全信号停在防御性判断。`2308.15727v1` 的作者题摘以实体粒度描述训练数据暴露风险，支持把聚合指标与个体隐私验收分开，未验证可采用的训练缓解措施；既有粒度区分不由该信号改写，不采用其攻击向增量。`2308.15692v1` 的作者题摘提示视觉模型的判定与人类观察可能不一致，防御上不应把单模型判定当唯一放行依据；不采用攻击构造、迁移结论或由该材料签发具体防护效果。两项均不评分、不进入 Books；这次作者只核题摘与采用边界，保留为必须独立检查的安全信号排除，不查操作性正文。

CLIP 早稿定点：核 [ICLP 接收名单](https://iclp2023.imperial.ac.uk/program/accepted-papers) 的 Short papers 段，仅标题和作者；[Crossref 原始记录](https://api.crossref.org/works/10.4204/EPTCS.385.10) 的 `created=2023-08-28T20:49:53Z`，`published=2023-09-12`，`resource.primary.URL` 指向 `http://arxiv.org/abs/2308.15887v1`，无独立正文链接字段。[出版方当前合刊正文](https://cgi.cse.unsw.edu.au/~eptcs/Published/ICLP2023/Proceedings.pdf#page=90) 确有 pp.80–86，但不能给该 PDF 的历史可读时间打戳。具体早期目录和 DOI 存在，不等于对应正文先公开；仍按日报 §5 隔离，不扩扫 ICLP 或其他日。

续核到 [EPTCS 单篇 PDF](https://cgi.cse.unsw.edu.au/~eptcs/paper.cgi?ICLP2023.10.pdf)：页首身份、pp.80–86、`10.4204/EPTCS.385.10` 相符，和合刊是同一篇，不算第二个家族。定点核 [arXiv v1 Geometric Analysis](https://arxiv.org/html/2308.15887v1#Sx4)，理论针对点积／余弦相对读出和文中定义的布尔完备性，不是对任意 CLIP 下游推理器或所有复合任务的经验结论。单篇 PDF 历史快照请求未取得有效 CDX 响应（TLS 失败），当前直链不证窗前曾可读。贡献和归属分别判断，保持日期隔离。

## 作者续核：可见余项与五对修订

先对照本窗已有 27 项、四份 [DataCite](raw/datacite-discovery-multimodal.json) 原始结果的 47 个去重标题、[提交 API](raw/arxiv-topic-submission.atom) 的 31 条线索、CS 可见 25 条与 [CV 原榜](raw/arxiv-cs.CV-new-20230831051206.html.gz) 的 127 条可见题录。提交 API 不作公告证；只将与主线有可能直接相接且未判过的材料拉确版题摘／必要正文。下表八月新项标题位于 CV 的同一 `Thu, 31 Aug 2023` New 组；修订位于同日 Replacement 组。官方同期回放取于 UTC 08-31 05:12:06，当日常规发布的名义早界为 UTC 08-31 00:00，两端均是北京时间 08-31。确版确认新项为 v1、版对比的后档即所列 vN；提交时间只用于排除版本错配，不把提交日当归属。未因后版移原日期。

| CV 位次／具名线索 | 作者裁决 |
| --- | --- |
| New #2 [Shatter and Gather v1](https://arxiv.org/html/2308.15512v1)、#20 [LGCL v1](https://arxiv.org/html/2308.15827v1) | 入池：分别有等槽数的局部读出反侧、相同冻结视觉骨干下任务与类别语言参照的零回放对照，不止任务套用。 |
| New #24 [MMC-Det v1](https://arxiv.org/html/2308.15846v1)、#30 [LAUDNet v1](https://arxiv.org/html/2308.15949v1) | 入池：前者把训练教师的区域—词对应传给独立检测读出；后者实测显示同一稀疏配方跨卡翻转，改变是否允许仅由 FLOPs 推断可用。 |
| New #39 [CA²SIS v1](https://arxiv.org/html/2308.16071v1) | §Architecture、Table 2 和限制段：跨注意力确实解耦参考风格码与语义形状码，但形状交换证据只在对齐的 CelebMask-HQ，较大错位有断裂，不能在另外两数据集成功复用此操作。现有 Ch24 的内容／外观条件分离不因这组脸部编辑改写；不入池。 |
| [2308.15791](https://arxiv.org/html/2308.15791v1)、[2308.16082](https://arxiv.org/html/2308.16082v1)、[2308.15989](https://arxiv.org/html/2308.15989v1)、[2308.15899](https://arxiv.org/html/2308.15899v1)、[2308.15807](https://arxiv.org/html/2308.15807v1) | 核完整题摘：B 帧视频编解码 lookahead 不是模型 token 推理；ASL 两阶段从骨架／手部约束重建视频未改变可迁移控制或表示选型；扩散 stereo 的更新对象是视差与既有 cost volume，不能单独推导扩散生成的采样替代；短符号图像表示提案无可用对照；固定超分 CNN/ASIC 不改变本主线执行判据。均不入池，不为域外排除扩追首次公开。 |
| Replace #66 [Efficient Adaptive Ensembling v2](https://arxiv.org/pdf/2206.07394v2) → [v3](https://arxiv.org/pdf/2206.07394v3) | 纳重要修订；旧 Tables 4–5 不变，v3 §5 新有五弱分支和传统投票对照，显著反退；分支数与每支训练子集量同时变。 |
| Replace #82 [Prom-PATE v1](https://arxiv.org/pdf/2303.12247v1) → [v2](https://arxiv.org/pdf/2303.12247v2) | 纳重要修订；§4.3/Table 4 新区分两种预算，且学生初始化和半监督算法变动。只核防御解释、预算与可比性，不采用攻击内容。 |
| Replace #95 [Fault Localization v2](https://arxiv.org/pdf/2306.06157v2) → [v3](https://arxiv.org/pdf/2306.06157v3) | 不重计；§IV 方法、Fig. 3 的逐层诊断、Table I 和权重替换测试在父版已存在，排版和引用调整没有改变诊断合同。 |
| Replace #96 [DeltaNN v2](https://arxiv.org/pdf/2306.06208v2) → [v3](https://arxiv.org/pdf/2306.06208v3) | 不重计；新组织成四个 RQ，§IV 的转换／运行／比较和 §VI 的参数与激活差、替换源参数后发散消失等主要可执行证据均已在父版。单独重命名与配对讨论不构成新采用边界。 |
| Replace #125 [Context-VQA v1](https://arxiv.org/pdf/2307.15745v1) → [v2](https://arxiv.org/pdf/2307.15745v2) | 排除为重要论文修订：v2 把“待发布”改成仓库脚注，问题分布、方法和对照没有改变。暂不视为本窗可复现实物发布：该仓库 main 的截至窗口查询未解析为有效分支（`currentOid=null`），不当作空历史；若有实质新增且可归本窗的固定数据／代码制品，才单独评估该发布事件。 |

### CL、LG、AI 原分页止点

从已保存的三个官方 recent 回放抽原有分页链接，不猜遍所有参数。CL [回放拼接](https://web.archive.org/web/20230901120910id_/https://arxiv.org/list/cs.CL/pastweek?skip=31&show=25) 的响应跳向 2023-04-12，非同期；跟随未取到可用正文，日期不合本身已排除。LG [skip=86](https://web.archive.org/web/20230901123124id_/https://arxiv.org/list/cs.LG/pastweek?skip=86&show=25) 和 AI [skip=66](https://web.archive.org/web/20230901120836id_/https://arxiv.org/list/cs.AI/pastweek?skip=66&show=25) 直接 404。三条完整 URL 的同期 CDX 查询均 HTTP 200、空数组；这没有否定当时的 Cross/Replace。四路 DOI 及提交 API 只用于挖具名条目。接受覆盖当日主线 Cross/Replace 的官方日期头回放、官方原始邮件或逐项等价的同期公告；不再重试无日期的当前目录／错期链接，也不等恢复整个 313 条宽榜。

## 当前停点

先非作者复核新增四 New、两 Replace、三 Replace 排除和原分页止点，再核已有 27 项的证据与选型（其中前九、原另九和前轮新增九的相应原件见 [EVIDENCE](EVIDENCE.md)）。SyViC 核两行数值与原文冲突，DREAM 核新表与原倍率是否同口径；两条安全题摘仅复核防御性排除。真实外部项与四处待协调的 Books 写点见日报 §5。首批独立回执不覆盖这里的新增笔记，也不转成作者代签；§6 不动。

冻结这 33 项后的作者侧续查见 [Source Family 路由](SOURCE_FAMILY_ROUTING.md)：两条当窗确版修订只交具名增量校准，另列三条不拟入池及两条窗外版本；四个 Books PRE 按实章重新划定覆盖和净差额，不代非作者验收。
