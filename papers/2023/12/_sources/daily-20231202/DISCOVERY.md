# 2023-12-02 Daily：首批准入校准

作者记录，待非作者校准。来源日 2023-12-01 BJT（UTC [2023-11-30 16:00, 2023-12-01 16:00)）；2026-12-09 22:08–22:11 +08:00 执行。未用 Catchup；混元维持暂停。

## 原始入口及停止位置

[CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231201&to=20231201&output=json&filter=statuscode:200) 实际返回索引；[05:16:11Z 原榜重放](https://web.archive.org/web/20231201051611id_/https://arxiv.org/list/cs/new) 实得正文 1394971 bytes、SHA-256 `277539a939bdd537acde17704454dabf47f6c2dbee2b96cccdf75c0e9eb42790`。三个 h3 均为 Fri, 1 Dec 23；New 385、Cross 68、Replace 243 条（栏行数，不作独立贡献数）。此为同期原榜，不把重放时间或提交时间写成实际公开时刻。[官方同期排期](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md) 周四美东 20:00 对应周五 09:00 BJT，11-30 非所列 2023 假日；只做名义时点辅证。近右界重放、摘要反向查漏、具体 version history/更早正文信号仍待核。

从三栏标题取与模型训练、推理实现、检索和 Agent、多模态表示和生成相关术语，已经读取下表全部完整榜载摘要；不能以标题术语补检代替 12 类相关主题的语义检查，不把整个榜单送进逐项审阅。Replace 只有榜载身份，不能由版本更新直接判断内容变化。

## 拟准入与命题

| 原始记录 | 原约束 → 拟审增量 → 需要重新判断的选择 |
| --- | --- |
| [2311.18677v1 Splitwise](https://arxiv.org/abs/2311.18677v1) | 统一机器部署难以独立扩展 prompt/token 阶段 → 将阶段异构布置并交接 KV → 需在相应链路、负载和 SLO 下比较拆分收益，而非把算力利用率作为唯一指标。 |
| [2311.18828v1 DMD](https://arxiv.org/abs/2311.18828v1) | 一步学生拟合单点映射会限制样本质量 → 以目标与学生分布的两套 score 构成更新并用输出配对回归 → 推理步数与训练时额外模型和稳定化成本需分开比较。 |
| [2311.18751v1 CompWoB](https://arxiv.org/abs/2311.18751v1) | 单任务通过率常被用于估计工作流能力 → 对合成网页任务比较基础、组合和重排 → 是否把组合泛化作为独立验收轴，仅研究无害基准的总量证据。 |
| [2311.18021v1 VLM ICL](https://arxiv.org/abs/2311.18021v1) | 视觉示例被默认提供有效视觉条件 → 分离视觉/文字示例贡献并比较双模态示例选择 → VLM few-shot 评价需单独证实示例图像确有作用。 |
| [2311.18246v1 COSMA](https://arxiv.org/abs/2311.18246v1) | 先排算子再分内存可能制造 spill → 对固定 scratchpad 联合排序、分配和替换 → 检查哪些图和容量下联合规划才比顺序方案更优。 |
| [2311.18257v1 DiffuSSM](https://arxiv.org/abs/2311.18257v1) | 高分辨率 attention 需要压序列 → 用 SSM 保留更细空间粒度 → 比较 backbone 与空间压缩的质量、FLOPs 取舍，不能直接当墙钟加速。 |
| [2311.18158v1 HiPA](https://arxiv.org/abs/2311.18158v1) | 一步出图丢高频，逐步蒸馏又需多个训练阶段 → 低秩适配有针对性地补高频 → 需比较步数相同时的训练预算、图质与冻结基座条件。 |
| [2311.18140v1 ROBBIE](https://arxiv.org/abs/2311.18140v1) | 单偏见或毒性指标常被当作上线代理 → 跨数据集、人口维度和缓解方法比较 → 核实哪些缓解结论随测量协议改变。仅审防御性聚合。 |
| [2311.18503v1 Anserini/Lucene](https://arxiv.org/abs/2311.18503v1) | dense/sparse 检索常分别引入服务 → 比较单 Java/CPU 引擎实现两条检索链 → 是否可按工作量简化组件而不牺牲可接受的召回与时延。 |
| [2311.18702v1 CritiqueLLM](https://arxiv.org/abs/2311.18702v1) | 单一配置裁判的接近程度不代表可替代 GPT-4 → 区分有/无参照、裁判规模和相关系数层级 → 选择裁判需绑定参照协议及样本级/系统级目标。 |
| [2311.18760v1 TaskBench](https://arxiv.org/abs/2311.18760v1) | 一次总分混淆分解、工具选择和填参错误 → Tool Graph 构题并拆分评价 → 判断结构化失误能否被定位，不把离线评估当真实任务完成。 |
| [2311.18799v1 X-InstructBLIP](https://arxiv.org/abs/2311.18799v1) | 跨模态能力常被归因于联合模态训练 → 分别训练模态投影后拼接做判别评价 → 检查独立投影能否支撑跨模态判别，而不是仅依靠单模态捷径。 |
| [2311.18822v1 ElasticDiffusion](https://arxiv.org/abs/2311.18822v1) | 局部 patch 放大容易丢全局结构 → 采样分离局部细节与全局低分辨率信号 → 检查长宽比外推质量对额外采样开销的交换。 |
| [2311.18834v1 ART·V](https://arxiv.org/abs/2311.18834v1) | 联合生成整段固定长度，逐帧生成则会漂移 → 帧级条件 diffusion 和首帧锚定 → 区分生成长度的形式可扩展性与长期一致性。 |
| [2311.17945v1 CG-VLM](https://arxiv.org/abs/2311.17945v1) | 仅 caption 生成目标可能依赖更多指令数据 → 以 patch/text-token 粒度加入对比对齐 → 核指令数据固定时改善是否来自目标，而不是比较协议。 |

## 代表性排除与边界

- [2311.17954](https://arxiv.org/abs/2311.17954v1) 完整摘要：电商商品图文向量合并及该业务的线上指标，未建立基础模型或检索系统跨场景的设计边界。
- [2311.18063](https://arxiv.org/abs/2311.18063v1) 完整摘要：土耳其推文域重新预训练既有 BERT/RoBERTa 配方；时延同时改变输入长度和对照，不据此产生通用效率主张。
- [2311.18550](https://arxiv.org/abs/2311.18550v1) 完整摘要：强调生成时代仍需搜索，但无新增检索机制、反例或可检验的取舍。
- [2311.18803](https://arxiv.org/abs/2311.18803v1) 生物分类专用基础模型，不把 AI for Science 暂缓范围通过多模态名义重新引入；不深审该领域应用。[2311.18350](https://arxiv.org/abs/2311.18350v1) 保留身份供独立复核，仅可研究防御性聚合风险，不获取或转录后门构建流程。
- [Google Translatotron 3 Blog](https://research.google/blog/unsupervised-speech-to-speech-translation-from-monolingual-data/) 官方日期 Dec 1，核心仍为 [2305.17547](https://arxiv.org/abs/2305.17547) 较早正文的解读，不以 Blog 日期重列原论文；继续查 Blog 是否有独立增量。[OpenAI Red Teaming Network](https://openai.com/index/red-teaming-network/) 12-01 编辑说明是申请截止，不是新机制或安全结果。
- DataCite [具名阳性查询](https://api.datacite.org/dois/10.48550/arxiv.2311.18556) 初步检得列表字段 `registered=2023-12-01T02:43:58Z`、`state=findable`，该题与本项目无关；列表总数 919 跨学科，不作覆盖数。须复核登记方、精确 v1 和公告下界后才能作日期实例，不能以全局列表代原榜。

其余可执行工作见日报 §5。此表是首批送审，不限定最终规模；尚无深入审阅、Books 决定或复核签字。

## 同期原榜与登记复算

- 2026-12-09 22:12–22:15 +08:00 实取 [15:10:53Z](https://web.archive.org/web/20231201151053id_/https://arxiv.org/list/cs/new)（HTTP 200，1394887 bytes，SHA-256 `40e5c886787760aabf50055fdd2693d14c87688ed7046baa621ab1d6123d8154`）、[15:29:11Z](https://web.archive.org/web/20231201152911id_/https://arxiv.org/list/cs/new)（HTTP 200，1394787 bytes，SHA-256 `53530dcd35a9dfe3793ce7879bf20689a2d04ebe6065819f7766011877214650`）。按 dt 的主 ID，和 05:16:11Z 三栏完全同序，#1–385 / #386–453 / #454–696，696 个唯一 ID。只证明同期榜的内容，不代表 696 个项目相关事件。
- DOI 日期阳性对照：范围外 [2311.18556v1](https://arxiv.org/abs/2311.18556v1) 提交 2023-11-30T13:48:03Z；[DOI](https://api.datacite.org/dois/10.48550/arxiv.2311.18556) 实得 `arxiv.content`、`findable`、`created=2023-12-01T02:43:57.000Z`、`registered=2023-12-01T02:43:58.000Z`。周四 20:00 EST 下界是 12-01T01:00Z，整个区间在 12-01 BJT；题为四阶随机偏微分方程控制，非项目候选。未将 created 当登记。
- 三个 New 样本精确 v1 与独立 DOI 也同窗，登记方/状态同上：Splitwise 提交 `11-30T16:24:42Z`，[registered](https://api.datacite.org/dois/10.48550/arxiv.2311.18677) `12-01T02:46:59.000Z`；DMD 提交 `11-30T18:59:20Z`，[registered](https://api.datacite.org/dois/10.48550/arxiv.2311.18828) `12-01T02:50:36.000Z`；CompWoB 提交 `11-30T17:50:47Z`，[registered](https://api.datacite.org/dois/10.48550/arxiv.2311.18751) `12-01T02:48:49.000Z`。三篇 2023 年、同一 12-01T01:00Z 名义下界；后续只查实际出现的更早正文/修订线索。

## 官方机构定点补查

- 对 OpenAI/Anthropic/DeepMind/Meta 分别限定官方域、研究主题及 `after:2023-11-30 before:2023-12-03` 或 11-30/12-01 原文日期关键词。Anthropic 的月级 PDF 线索回到 [12-07 放行日期](https://www.anthropic.com/news/evaluating-and-mitigating-discrimination-in-language-model-decisions)，不进窗口。OpenAI 只有已列申请截止的日期信号，尚无可靠历史目录停止点。
- [DeepMind 论文第 8 页](https://deepmind.google/research/publications/page/8/) 相邻条目为 12-02 和 11-29，未见 12-01 同主题条目；[DeepMind 新闻第 10 页](https://deepmind.google/blog/page/10/) 定点查 12 月相邻公告。[Google Research 2023 年档](https://research.google/blog/2023/) 的 12-01 Translatotron 3 链回同机制的 [早期作者稿](https://arxiv.org/abs/2305.17547) 与 [作者项目页](https://google-research.github.io/lingvo-lab/translatotron3/)：核心仍是掩码、无监督嵌入映射和回译的组合，博客加强可读性，不重列论文候选。结论限这些实际可恢复入口。
- [Meta 官方 Seamless Blog](https://ai.meta.com/blog/seamless-communication/) 与 [作者发布/权重入口](https://ai.meta.com/resources/models-and-libraries/seamless-communication-models/) 是 streaming、expressivity 的实质线索；Blog 标 11-30，后续 [arXiv](https://arxiv.org/abs/2312.05187) 是另一渠道。先核同版正文或公开制品的原始日期及发布口径；当前不把 11-30 标签自动换算为 12-01 BJT，也不写零。

## 校准后恢复

- [非作者回执](CALIBRATION.md) 校准 15/15，历史公告规则改优先引用在窗前的 [2023-08-03 版本](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)，该版本公告和发号条款相同。
- Original admin text-overlap 处理：[2311.18350](https://arxiv.org/abs/2311.18350v1) 当前只列 v1、未标撤回，admin note 明指 [2311.00144](https://arxiv.org/abs/2311.00144v1)；后者只列 v1，原始提交 10-31T20:39:54Z、同通讯作者，已有 FM 引入 FL 后的信任边界主张。重叠提示不是同稿或不当行为裁定，两项不合并身份；后者窗口不以月初提交时间代替公开日。只采治理边界：供应链输入也应当受来源验证，不能只治理参与方。两摘要均未给独立可信的新防御效果，不列正面候选，不进入 Books，不获取攻击实现或复现细节。若官方撤回或有可独审的防御证据再定点重开。

### 第二批定点：Ego-Exo4D，候审

- 跨日只定点去重：12-01 日报作者已核前窗（11-30 BJT）的 [Meta 数据集初披露](https://ai.meta.com/blog/ego-exo4d-video-learning-perception/)。官文 [11-30T20:31:04Z 存档](https://web.archive.org/web/20231130203104id_/https://ai.meta.com/blog/ego-exo4d-video-learning-perception/) 实际 HTML 已链接至 `ego-exo4d-data.org/paper/ego-exo4d.pdf`，不依赖今页的 2024 更新；该抓取时刻是 12-01 BJT，不用它自己证明前窗时钟。
- 本窗三份同期 CS 原榜 New #145 为 [2311.18259v1](https://arxiv.org/abs/2311.18259v1)，v1 提交 `11-30T05:21:07Z`；[原登记](https://api.datacite.org/dois/10.48550/arxiv.2311.18259) 为 `arxiv.content`、`findable`，`registered=12-01T02:36:43.000Z`。批次下界 `12-01T01:00:00Z`，不以提交日归属；本日是 arXiv v1 公告，非 arXiv 修订。
- 对照 [团队站 12-02T05:30:18Z 存档 PDF](https://web.archive.org/web/20231202053018id_/https://ego-exo4d-data.org/paper/ego-exo4d.pdf)（17 页，SHA-256 `8f1c6e5d77208d2a4c224ce50ce63add197ca12e0e672142aecbd8c7a3f0623c`）与 [arXiv v1 PDF](https://arxiv.org/pdf/2311.18259v1)（75 页，SHA-256 `0e3097c76b75d8517bffc05d2c7f5f9bc4fb5297d0b678e1ae4cefa98f6dd93c`）。PDFKit 逐页文本对照：前 17 页只有首页版本戳/作者排版，以及第 4 页抽取次序差异（等长、词项集合一致）；第 18 页开始为补充材料。初拟只审补充中跨视角基线、拆分和指标是否给视频评估带来可迁移增量；正文、数据发布和原有任务定义不重复列。此差分证明两个可取得制品的内容差，不证明另无在窗前发布的同版补充；若找到同期独立补充，按其首公开重判。

### 第二批 Ego-Exo4D 去重结论

- 后查同作者 [Siddhant Bansal 原帖](https://www.linkedin.com/posts/siddhant-bansal_an-amazing-new-work-from-our-ego4d-consortium-activity-7136073436207992832-FKGf)另列 Supplementary，链接解析到团队站 `ego-exo4d-supp.pdf`。实取 [12-02T07:46:39Z 回放](https://web.archive.org/web/20231202074639id_/http://ego-exo4d-data.org/paper/ego-exo4d-supp.pdf)与今取 [团队站副本](https://ego-exo4d-data.org/paper/ego-exo4d-supp.pdf)的 SHA-256 同为 `808b2bf5d62ea9e41c8030bf6201d8df7f7c759e4e4706f101c032ac49ca9a5b`，均 75 页。比 arXiv v1 的抽取正文：73/75 页完全相同；p52–53 的 §13.A.1 及 Table 8 完全同文，[独立准入](CALIBRATION.md#第二批ego-exo4d-单项非作者校准)指出的切片和对应评价并非 arXiv 制品独有。具名作者帖的派生时钟约 `11-30T19:28Z`，在本窗和该 arXiv 批次前；不同于 PDF 首次可下载实证。由同族差分重复撤回该单项拟入，不把早先只有 17 页的主稿比较当增量；本窗保留确定的新渠道公告，不增候选或 Books，只有确证其它有实质内容的独立事件才重开。官文首披露北京时间仍非确定事件，见 12-01 的独立日期回执，不倒推归属。
- [Dynamic Attention](https://arxiv.org/abs/2311.17400v2) 是本窗 Replace #679，[版史登记](https://api.datacite.org/dois/10.48550/arxiv.2311.17400)有 v2 提交 `11-30T02:08:24Z`、`Updated=12-01T01:11:11Z`。v1→v2 的章节、表和段落文本差分只有 §VII 一段删除 dropout/fusion 汇总的 `certified`，T5 等正文数据不变。采较窄称呼，无新增防御评价、认证或 Books；不重列上一公告日 v1，保留该安全措辞纠正供独立最终抽查。
