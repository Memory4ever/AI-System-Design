# 2024-01-26 Daily：发现与首批准入校准

报告日期 2024-01-26，来源窗仅北京时间 2024-01-25（UTC 2024-01-24 16:00 至 2024-01-25 16:00，右开）。本轮为作者发现记录，不是独立复核。

## arXiv 原件与停止点

- [当窗官方 CS 页面存档](https://web.archive.org/web/20240125121822id_/https://arxiv.org/list/cs/new)：HTTP 200，1,017,566 bytes，SHA-256 `07e18582c93e1a039c17e86253516d5eecf1e776a2a72f96fda76e7d8de7a2a2`；[CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew%2A&from=20240124160000&to=20240125155959&output=json&filter=statuscode:200&fl=timestamp,original,digest) 该抓取的 digest 为 `UUKY3L63IXSHEI66CE4WGLJOW5CRGGKZ`。
- Dateline 明示 01-23 至 01-24 收稿、`announced Thu, 25 Jan 24`；三段标题均为同一公告日。单页声明 1–516，结构化解析为 516 对条目，New #1–285、Cross #286–316、Replacement #317–516。按[同期规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)，名义 Wednesday 20:00 EST 为当窗 Thursday 09:00 BJT，01-25 不命中延期清单；实际公告日以该页为证，不把名义时钟或回放时钟写成单篇发布时间。
- 先从相关分类和主题限定切片：语言模型/基础模型、训练和推理、GPU 执行、语言视觉/生成/世界模型、检索和多轮 Agent。首轮在第 295 行因 locale 中断，改用 Perl HTML::TreeBuilder + `LC_ALL=C` 成功重新解析到 #516；在注册表 12 类中对标题及页内摘要以 `language model / llm / foundation model / prompting / multimodal / mixture of experts / world model / vision-language / fine-tuning / GPU / Transformer / text-to-image / diffusion model / tensor parallel / retrieval augmentation / speculative decoding / quantization / collective communication` 等短语粗筛，得 New 76、Cross 6、Replacement 32（原始位置命中；未声称已全部题摘结案）。标题补检和贡献判断依语义，516 是宽列表条目数，不是待逐篇审阅数。拟入 New 项须另查具体首公开线索；Cross/Replacement 不等于新事件。

## 首批校准材料

| 身份与公告位置 | 作者初判 | 具体门槛 |
| --- | --- | --- |
| [MambaByte v1](https://arxiv.org/abs/2401.13660v1)，New #282 | 拟入，Ch11 / Ch22；核查早稿后再定公开归属 | Byte 提高序列长度；原文把 byte AR 训练改到 selective SSM 上，并与 byte 和 subword 基线比较，可能改变取消分词时架构与成本预算的选择。 |
| [AgentBoard v1](https://arxiv.org/abs/2401.13178v1)，New #75 | 拟入，Ch66；核查早稿 | 二值终态无法区分部分完成与没进展；以任务进展度和分解评测补足，可能改变多轮 Agent 验收量测。 |
| [VisualWebArena v1](https://arxiv.org/abs/2401.13649v1)，New #277 | 拟入，Ch66；只评合法环境、观测可得性和聚合结果 | 文本-only 任务不能度量不可从文字取得的状态；研究引入视觉必需任务，可能改变基准任务和观察模态的选择。 |
| [GPU API Remoting v1](https://arxiv.org/abs/2401.13354v1)，New #152 | 拟入，待核作者/会议早稿；按原证据区分 API remoting 与 serving PD | 直接搬运 GPU 调用会引入网络等待；作者试图推导按 workload 与 remoting 设计变化的延迟/带宽界，而不是只给单一加速数字。 |
| [Mechanics education](https://arxiv.org/abs/2401.12983v1)，New #4 | 排除，已读摘要 | 用手工领域测验对比既有模型、人与提示设置；证据落在力学教育，不建立大模型系统机制或新的通用评价因子，不因同有模型对照就入选。 |
| [DeepSeek-Coder 论文 v1](https://arxiv.org/abs/2401.14196v1) | 不纳入本窗候选，归属另核，不当重复 | 搜索返回的 `25 Jan 14:17:53 UTC` 是提交时间，晚于本页对应的收稿区间；不把同名历史发布、论文提交或次日公告移进本窗。 |

## 机构入口先行线索

- SRC-OPENAI：[官方产品发布](https://openai.com/index/new-embedding-models-and-api-updates/)页标 Jan 25。对共享抓取的 [OpenAI News RSS](https://openai.com/news/rss.xml) 解析出 1,441 个 item，01-24～01-26 GMT 唯一匹配标题为本稿，原字段 `Thu, 25 Jan 2024 08:00:00 GMT`，在 01-25 BJT；RSS 字段不是独立测得的上线时刻。可变前缀维数构成具体候选，价格不单列；同页 moderation、UTF-8 修复和 API 权限能力已定位，不凭标签签安全或兼容性结论。
- SRC-QWEN：[Introducing Qwen-VL](https://qwenlm.github.io/blog/qwen-vl/) 01-25 给出 Plus/Max 高分辨率和任意比例输入能力、作者 benchmark 表与 demo。先作产品披露，不把榜差、样例或“unified multimodal pretraining”文字当成公开的 Plus/Max 分辨率/视觉成本机制。
- SRC-TENCENT-HUNYUAN：用户暂停，不恢复、不发起查询。

## 首批后的日期与版本差额

- AgentBoard 的[作者仓库 What's New](https://github.com/hkust-nlp/AgentBoard#whats-new)明示项目于 01-15 release，论文 v1 仍见 01-25 New。先挂起首次公开归属：查当时 release 是否已有进展度定义、实验与同核心正文；若已有，不在此日再算首次研究事件；若只发布 code/data，则分别记录论文新披露及 release，不改项目日期。
- MambaByte 的 [v1](https://arxiv.org/html/2401.13660v1)不是后续 [v3](https://arxiv.org/abs/2401.13660v3)。前者 Table 4 生成对照不是后版带 tokenized draft 的 speculative decoding 结果；后版不得支持首日结论。
- 安全或纠错抽检信号先保留：New #59 多语言安全评测以及 Replacement #452、#478 只允许作合法、防御的聚合评价与日期/版本判断；不保存可执行攻击材料。Replacement #378（OWQ）和 #404（偏好收集）要区分正式发表、改写与重要修订；不得把整段视作新论文。

## 续跑

- 本次复读共享 [20240125050116](https://web.archive.org/web/20240125050116id_/https://arxiv.org/list/cs/new) 本地原件：顶部及末尾 1–516/516，三个段标题均为 Thu 25 Jan；#75/#152/#277/#282 与原有 ID 一致。定点以[相邻日真实公告](https://web.archive.org/web/20240126050233id_/https://arxiv.org/list/cs/new#item215)复查，DeepSeek-Coder 确为 01-26 公告，不改本日候选日期。
- AgentBoard：按 [GitHub 提交窗](https://api.github.com/repos/hkust-nlp/AgentBoard/commits?until=2024-01-24T16:00:00Z&per_page=6) 返回的 [release v0.1 固定 README](https://github.com/hkust-nlp/AgentBoard/blob/842e95fd92404a872aaeac0505843f3d467e155d/README.md) 读证，commit 字段 2024-01-18T19:02:36Z（01-19 BJT）；已有九环境、按阶段 reward、`subgoals` 字段和榜单链接，但当时 Paper 链接及 BibTeX 块为空。作者现 README 自报 01-15 release，GitHub Releases 查询返回空数组，不用它否定自报或推断上传日。关闭“指标是否第一次公开”的疑问；还剩论文与早期榜单的实验差额，不重复计同设计。只接收可复核的早期项目页/榜单内容。
- Qwen 原公告的贡献止于 VL-Plus/Max 服务、支持分辨率一类能力和作者汇总评价，并无足够的等预算对照或 cap/表示路径说明。对照不同厂商模型的榜分和 demo 不是发布了可复用的视觉机制，排除为该技术主线的候选。
- OpenAI 同页明确区分 01-25 的 GPT-4 Turbo preview/别名、日后 GPT-3.5 模型上线、moderation 固定版本和别名切换、端点权限与需开启的 key 追踪。见 §4；安全只保留聚合证据边界，未公开实现及回归不能由版本号补作。
- ICLR 线索只开具名 LRR 的[出版方题摘](https://proceedings.iclr.cc/paper_files/paper/2024/file/4cd1d0d9892e4136fe86c97b89f77c6b-Paper-Conference.pdf#page=1)。是已有视觉模型在特定目标跟踪防护的使用，不支持通用基础模型或系统约束变更；不采用实验细节，不追无关论文日期。不得据此声称已遍历 ICLR 全部提交。仍核本窗是否另有真正相关的批次触发。
- 标题查漏在注册表 12 类内把既有词扩到 `attention / agent / compression / acceleration / alignment / reasoning`，停止 #516；具体待核的新稿/交叉位置 #27（状态表示）、#54（扩散过程）、#60（Agent 评估可观测性）、#98（时效检索）、#108/#113（训练与检索接口）、#130/#134（多语迁移/视觉文字评测）、#170/#196/#197（统一生成、鲁棒性切片、闭环探索）、#250/#255（训练监督与检索去噪）。这些是标题补检恢复点，不能直接入选或作为已读全文。
- Replacement 检查边界：已有 #378/#404 和安全复核队列外，定点核 #373/#382/#383/#426/#428/#429/#439/#446/#453/#456/#464/#494/#505 的本次版本差额。只读安全相关候选的日期、修订和聚合防护结果，不重现攻击或利用。跨分类先按家族去重，不能把列表末尾等同语义初筛完成。

停点：四项原候选完成作者版证据与 Books 现文比较，Ch63 拟增加远端执行资格的 RTT/依赖边界，待独立 PRE 及共享写入 owner；其余机构与标题补检继续，候选池未封闭。

## AgentBoard 证据差额

- 作者 [W&B 面板文章](https://wandb.ai/agentboard/llm-agent-eval-gpt-35-turbo-all/reports/Using-Wandb-to-Launch-AgentBoard--Vmlldzo2MTg1Njc4)显示 `Last updated: January 8, 2024`，且 01-19 BJT 的固定 README 已链接它：不仅有旧分目标机制，还有有效动作/终态/进展分别报告、长交互曲线、按子目标数分难易，以及开源族约第 6 步后停滞的既有观察。不能将 v1 §§5.2–5.3 同类论点整体算新。固定 [Hugging Face 6f69719](https://huggingface.co/datasets/hkust-nlp/agentboard/commit/6f69719765bf7755a0ed71b60465500259977bc0)的 01-16 `data.tar.gz` 上传及其[当时可独立读取的数据树](https://huggingface.co/api/datasets/hkust-nlp/agentboard/tree/6f69719765bf7755a0ed71b60465500259977bc0/data?recursive=true)只证早期数据包、各任务数据文件；不代签早期完整结果。固定 GitHub `data/baseline_results` 页 404，[榜单早期 CDX](https://web.archive.org/cdx/search/cdx?url=hkust-nlp.github.io%2Fagentboard%2Fstatic%2Fleaderboard.html&from=20240115&to=20240125&output=json&filter=statuscode:200&fl=timestamp,original,digest)返回空数组；现榜单不得回填 01-25 前的数值。只有同期定版同模型、任务版本和评分配置的榜单或运行导出才重开结果增量判断。
- [v1 §3.3](https://arxiv.org/html/2401.13178v1#S3.SS3)的 progress 是运行历史峰值，不保证当前状态仍满足已达过的条件；不可替代独立终态。与已公开的模型读数分开，[§4.5/App. E Table 10](https://arxiv.org/html/2401.13178v1#A5)给出计分标注本身的第二轮抽检证据：两名作者方参与者按任务抽选子任务样本检查，Jericho 初次抽检项里发现 25% 标注问题、AlfWorld 为 10%，多项为 0%，发现后再修；不能当总体错误率、修后错误率或模型失败概率，也不证明进展度一定更可靠。此项足以让评估方考虑另验标注与等价轨迹；只将这一具体证据差额送独立准入，不替换原发布日、不把总榜名次送入 Books。若有早期同一质检协议及分任务错标表，只重开此项。

## 01-25 机构停点

- Anthropic 用 [01-28 原页回放](https://web.archive.org/web/20240128223818id_/https://www.anthropic.com/research)实际读 `PostList` 日期标签，最晚可读文章标签为 Jan 14；回放 UI 日期不算来源。01-25 BJT 未见在该 Research 目录发布，不替代其他栏目。
- Seed 对[官方 2024 入口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=0)用 `x-tt-locale: US/CN` 和 `article_type=1/2` 分查，自 `page_token=0` 按返回 token 到 `has_more=false`。US 论文 19/18/10，端点 `total=52` 但仅 47 个实体，近邻目录日期 01-19/02-23；CN 论文 0/0/0。US/CN 技术博客各只见 2 条且不在 01-25，将实体字段 `ArticleMeta.PublishDate`（Unix 毫秒）转北京时间。0 命中只覆盖返回行；不能用空页填声明数差额。
- Moonshot [平台官方回顾](https://platform.kimi.com/blog/posts/kimi-latest)明确 2024-01-31 是 `moonshot-v1` 开放平台公测，非 01-25；可见 [Research 年代范围](https://www.kimi.com/en/blog/)近端不含当窗历史列表。小米 MiMo 首推出月见[公司 2025 中期报告第 11 个 PDF 页](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)；MiniMax [公司大事记 PDF p.2](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0109/11985589/sehk25122100318.pdf#page=2)只能证明 abab6 为 2024 年 1 月产品发布。仅按 §5 缺档条件恢复，不引入窗外候选。

## 追加语义筛选

- 已从本页找到 #27 `2401.13034`、#54 `2401.13115`、#60 `2401.13138`、#98 `2401.13222`、#108 `2401.13246`、#113 `2401.13256`、#130 `2401.13303`、#134 `2401.13311`、#170 `2401.13388`、#196 `2401.13460`、#197 `2401.13462`、#250 `2401.13586`、#255 `2401.13598` 并读页内摘要。代表排除 #60（明确提出部署责任和隐私取舍，未给新可检验运行时支持或控制面语义）、#196（Google Research Football 的预训练多策略聚合诊断，未改变本项目 LLM Agent 的可采评估边界）、#255（具体关系抽取上把已有检索/一致性去噪接入合成标签，未显示通用新消融或系统机制）。#27/#54 的稳定性与误差条件、#108/#113 的结构训练和检索状态控制、#134/#170/#197 的范围与实际对照仍需定点取证，不用主题相近代准入。
- 送校准：[#98 TempRALM v1](https://arxiv.org/html/2401.13222v1) 重新组合语义分、时间分与未来文档硬过滤；§5.2 Table 2 选近均值运行，而不是全部运行平均检索收益，测试限指定年份的体育时间问答；不外推任意历史有效性。 [#130 MaLA-500 v1](https://arxiv.org/html/2401.13303v1) §2.3 的词表并集使序列长度与 output head 成本方向相反（词表到 260,164 且原 7B 扩至 8.6B，SIB-200 不能单独归因）。 [#250 Prompt Weight v1](https://arxiv.org/html/2401.13586v1) Table 1/3 的短答组回归 `p=0.045`，只固定一个 seed，三个数据集不仅长度不同；两个长答组未拒绝零假设，不证明可永久关掉 prompt 权重。保留可采的筛选命题与潜在反证，不代首批定版。
- 本页日期加版本历史限定 Replacement：#373 `2305.08891v4`、#378 `2306.02272v4`、#382 `2306.08877v3`、#383 `2306.09205v2`、#404 `2308.15812v2`、#426 `2309.17249v2`、#428 `2310.01403v2`、#429 `2310.01749v2`、#439 `2310.08535v3`、#446 `2310.14037v3`、#452 `2311.13361v2`、#453 `2311.13541v2`、#456 `2311.16093v2`、#464 `2312.09084v3`、#478 `2401.06373v2`、#494 `2401.10727v2`、#505 `2401.12143v2`。这是当日公告与当前版本史的组合，不把提交时刻或后续更高版本作为首公开日。
- #373、#378、#439、#505 按上述版与各自紧前版比较 `article` 正文、公式替代文字、图题和表行：各有 140、253、137、163 段一致，没发现当窗可采修订；未声明图片逐文件同一。#404 v1 与 v2 新增 App. M–O 的 RSFT、另一奖励模型与同架构/目标的控制，保留为重要修订，见报告。#426 v1 Fig. 2 已有 SST-2/QNLI 决策边界，v2 目录移动或图题重排不等于新实验；继续对实际数值和阈值差分。#452/#478 仍只需安全的聚合防御结论变化与原件日期，不复现方法。

## 作者扫描收束

- 延续最多到 #516 的 12 类题摘和主题查漏，按 #1–285 / #286–316 / #317–516 分别确认新稿、交叉、修订，再按家族归并。前述待核的 #27/#54/#98/#108/#113/#130/#134/#170/#197/#250 已在报告 §4 分别记录原证；#60/#196/#255 保留原排除。#23 [CCA v1 §4.2.3](https://arxiv.org/html/2401.13011v1#S4.SS2.SSS3) 不是单个例子：在 20 个图像编辑需求上，使用早停把平均生成工具调用从 20 降至 12；没有独立质量等价或同预算的跨任务控制，维持排除。#42 [精确 v1 PDF](https://arxiv.org/pdf/2401.13086v1) 的三个信息质量维度为形式化建议，§9 和 scaling 章节复述已有规律，没有检验组合指标能否改善评价选择。#117 的 VLSI 规范生成、#239 的既有模型马来语延训、#258 的手机端物流不建立通用模型系统机制。#127 只做任务内有害内容分类聚合，不授通用评审能力。
- 重要修订 #383/#404/#426/#428/#429 已逐项收束至报告 §4 的旧版与新增证据；新筛出 #391 VELMA v1→v2（Table 2 固定视觉主干的新增对照）、#402 CALM v1→v2（75%/50%/25% 抽样）；两项仍保留旧版归属。#414 `2309.07254v3/v4`、#497 `2401.11115v2/v3` 的 92、166 条规范化正文/公式替代文字/图题/表行分别相同，非图片逐字节核验。#446 的 276 条相同；#382 图表 DVMP 标识校正而无量测改变；#453 的注意力谱与熵结论改述，未见新证据；#456 标题和叙述收窄，所核 Figs. 2–5 未提供新性能对照；#464 的 Table III 增加每批归一化口径，所涉为手势负载，不能当语言模型增量；#494 名称及措辞变更，所核 Tables 5–6 行不变。
- 安全边界：#59 只采聚合防御审计。#452 比对精确两版，没找到可以对照、足以改变处置的明确防御评价；不采其余内容。#478 只比精确两版的防御聚合、配置说明和结论，对应文本与读数无变化，非逐段同一声明。发现可定版且真正改变现有防御判断的作者勘误或独立聚合防御评价才重开对应项，未声称风险消失。
- 历史机构补检：Google Research [2024-01 博客月份](https://research.google/blog/2024/01/)与近窗公开目录首屏不足以代替同日论文目录；DeepMind 可见精选相邻条标 01-20、01-26。对 01-22～28 的官方目录进行 CDX 定点查找，DeepSeek 首页、智谱 Research、百度 ERNIE Blog、Meta publication 列表未返回 200 快照；Google pubs 返回 20240124020413。Meta 邻期实际回放是精选；智谱[官方活动](https://www.zhipuai.cn/zh/news/8)为 01-16，[GLM #202](https://github.com/THUDM/GLM-4/issues/202)为社区线索而非技术发布。DeepSeek 当窗仓库历史切片 HTTP 403。百度作者 UNIMO-G、Google 作者 Batch Calibration 为本窗可判断的定点正证，均不担保机构目录无遗漏。其余缺档与定点重开要求列在报告 §2、§5。

作者交接：报告 §4 的 GPU Remoting 送 Ch63 写前独立复核；§6 仍须由非作者处理，作者未写共享章节。
