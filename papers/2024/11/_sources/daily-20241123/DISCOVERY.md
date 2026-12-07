# 2024-11-23 Daily：来源与筛选

窗口：北京时间 2024-11-22 自然日（UTC 区间 11/21 16:00 至 11/22 16:00，右端不含）。检查于 2026-12-02（Asia/Shanghai）执行。从当日历史原件独立重建，不读相邻日报和 Weekly，不用 Catchup。

## arXiv：原件与边界

- [当期官方 cs/new 原件](https://web.archive.org/web/20241122025103id_/https://arxiv.org/list/cs/new)：HTTP 200，原始日期响应头与 Memento 都是 `Fri, 22 Nov 2024 02:51:03 GMT`，正文 `Showing new listings for Friday, 22 November 2024`。恢复快照 SHA-256：`05ab26a92981935addfc13bf8a92fca8a2d46621a05b0940855a7d930e18356a`。依据 [arXiv 公告日程](https://info.arxiv.org/help/availability.html) 及[近当期历史规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，这是纽约周四晚 20:00 EST 即北京时间周五 09:00 的官方榜；个别 v1 提交可早于该时点数日，提交时间不是公告日期。核当期三段足量：New 362/362（`item1–362`）、Cross 60/60（`item363–422`）、Replacement 247/247（`item423–669`）；每页 2,000 位置，本页完整，无第二页。669 是 **CS 宽榜原始行**，非本项目逐条候选数量。
- 从 `list-subjects` 抽分类，按 arXiv ID＋明确版号归并（交叉项与同家族仅核一次）；在 cs.CL/LG/DC/AI 取主题子集，并在 CV/RO、AR/PL、OS/PF、IR/MA 补。主题词辅助定位：模型结构/表示/缩放、low rank/MoE/attention、训练/目标/偏好/优化、缓存/量化/剪枝/驻留、GPU/kernel/调度/并行、RAG/工具/Agent/评估、视频/扩散/视觉 token/世界模型/VLA；再浏览相邻标题和非关键词明显相关名词，补 `Improved GUI Grounding`、`Bimanual Dexterity`、`InstCache` 等实例。相关或含糊才读完整当期题摘；对转运、分类、控制和专业领域应用不批量展开。无适用独立按需源触发；OpenReview 只作具体早稿归属恢复。
- 标题和摘要不是证据审阅。首批拟入选 `item16/45/81` 与排除 `item1/83` 交非作者独立校准。反馈通过 DiT、任务歧义的有限方向，Hymba 先核同核早稿，排除样本理由成立；后续按该口径，没有把全榜预设成评审分母。核入选项的现行 arXiv 事件页与精确版本后，未见撤回标记；只对有具体证据的早稿或可能改理论/实验的修订定点恢复。

## 代表性题摘筛选

| 原件位置／身份 | 结论和具体依据 |
| --- | --- |
| #1 `2411.13560`，#102 `2411.13802`，#304 `2411.14299` | 各自的电路拓扑/半导体问答/网表识别是领域数据和流程。不能从领域指标推出一个 RAG、数据治理或训练系统的新增机制。 |
| #18 `2411.13591`，#151 `2411.13909`，#250 `2411.14164`，#271 `2411.14228` | 视觉窗口迭代/指令导向视觉提示、按注意力裁剪或分两段压缩，是被定点读取的其他 token/grounding 线索；摘要支持各自屏幕/视觉 QA 设置的局部做法，但没有额外明示通用选择阈值、质量拐点或真实控制闭环的共同证据。保留 LITE 的随机基线、标签可得性和换 backbone 的反侧；不据此宣称其他方案无价值。 |
| #25 `2411.13609` | 视频评价的 VAMP 将外观和运动指标拆分，原摘要检查的是设计过的损坏强度和限定人类比较，不给真实物理或通用系统评价的区分证据；不以多一个 metric 入选。 |
| #46 `2411.13677` | 一个具体遥操作硬件/采集系统的对比；摘要无与控制器/策略训练预算匹配的泛化证据，不把更快采集本身改成通用 VLA 学习机制。 |
| #64 `2411.13717`，#83 `2411.13768`，#206 `2411.14033` | 硬件导论、评价驱动 Agent 流程综述、多 Agent 技术/业务综述。均未由综述本身提供新的可验证系统接口、争议反证或运行对照。 |
| #87 `2411.13773`，#96 `2411.13787` | FastRAG 的 schema/script 支持特定网络管理输入与图检索；RouteT2I 用多维图文代理作边云路由。共同缺少将局部代理与可迁移承诺配平的证据；前者应用收益不推出一般半结构语料，后者代理指标与路由资源约束不能代替真实服务评价。 |
| #104 `2411.13807`，#355 `2411.14423` | 街景高分辨率视频与物理场景合成作为相关线索，完整题摘是面向特定输入/街景或材料模拟的流水；未把开环渲染/光流读数当物理控制／通用世界模型证据。后一科学模拟亦不扩大当前任务。 |
| #108 `2411.13814`，#156 `2411.13918` | 预算内混合位宽搜索、量化后闭式线性修补都有机制提示；摘要只给联合配置的局部质量结果，未给在这些材料中改变已知选择的匹配压缩/校准证据；不把单数据集结果写成调量化率的普遍法则。 |
| #147 `2411.13904`，#162 `2411.13932`，#163 `2411.13934` | 旅行领域合成评价、规则多 Agent 编排、Overcooked 合作训练。分别不授角色边界、独立多代理运行可靠性和开放环境合作的证据。第三项有真实队友，但数据/队友多样性结论限特定游戏，不作为 LLM Agent 平台机制。 |
| #215 `2411.14054`，#233 `2411.14103` | 韩语工具调用四类编纂与既有 NLI 量尺的重比较；观察单回合局部成绩不能作为多轮成功，常见 NLI 量尺能区分受测模型，但此处未把已有设计判断改为新的接口或有效性边界。 |
| #238 `2411.14121`，#318 `2411.14343`，#362 `2411.14432` | 特定 SFT 原料、Common Crawl 扩量/QLoRA、长视觉 CoT 数据＋摘要代理：保留题摘线索，不从单套生成/训练 recipe 和有限 benchmark 推出跨任务的收益、成本或长链推理要求。 |
| #258 `2411.14199` 与 #402；安全相关 #15/37/80/133/181/242 | 前两属暂缓范围，不借通用 RAG 重新纳入科学应用。安全线索只分可分防御与不可分操作，一般防御边界是实机需独立隔离、失效保护和验收；不把有针对性的攻击证据、配置、流程或步骤作为日报内容、可信保证或 Books 输入。暂停源和不可分交叉线索未列名、不补查。 |

## 具体日期与重复关系

定点用 [OpenReview 公开检索 API](https://api2.openreview.net/notes/search) 的 `term=<精确题名>&content=title&limit=5/10`，只取同题／同作者同机制根稿；使用明确 `readers=everyone` 的 `odate`，不用 `cdate` 或导入 arXiv 的占位元数据。对已更新 PDF，只用可确认同核的部分，不用现有正式版倒证明当日所有字句。

| 当前发现 | 归属核查与处置 |
| --- | --- |
| #45 [Hymba v1](https://arxiv.org/abs/2411.13676v1) | 同核 ICLR [A1ztozypga](https://openreview.net/forum?id=A1ztozypga) 的公开根 `odate=1728008565725`（北京 10/04），早公开稿已写并行 attention/SSM heads 及 meta tokens。arXiv v1 的主要设计不计 11/22 首发；未见当天官方明确新增并足以重写主结论的部分。NVIDIA [技术博客](https://developer.nvidia.com/blog/hymba-hybrid-head-architecture-boosts-small-language-model-performance/) 的源 `article:published_time=2024-11-22T17:31:14Z`，换算为北京时间 11/23；模型和博客均不据当前日报宣布旧日关闭。 |
| #49 [Extending Video Masked Autoencoders v1](https://arxiv.org/abs/2411.13683v1) | 同核 NeurIPS 2024 [bFrNPlWchg](https://openreview.net/forum?id=bFrNPlWchg)，`odate=1730873950441`（北京 11/06），自适应 decoder masking/量化重建/128 帧为已有内容；[作者博客](https://research.google/blog/extending-video-masked-autoencoders-to-128-frames/) 标 12/04。不把此页重新发版认作首机制。 |
| #266 [Analogical Reasoning v1](https://arxiv.org/abs/2411.14215v1) | [t5cy5v9wph](https://openreview.net/forum?id=t5cy5v9wph)，`odate=1731633564872`（北京 11/15）；按原类比结构改写/顺序比较是同核。后来正式出版不改已有公开条件。 |
| #282 [Do I Know This Entity? v1](https://arxiv.org/abs/2411.14257v1) | [WCRQFlji2q](https://openreview.net/forum?id=WCRQFlji2q)，`odate=1728008565725`（北京 10/04），同 SAE 实体识别方向和因果干预，不重复归首发。 |
| #27 [DSTC v1](https://arxiv.org/abs/2411.13611v1) | 当日 arXiv 论文公告可证；[作者 Seed 技术条目](https://seed.bytedance.com/en/public_papers/dstc-direct-preference-learning-with-only-self-generated-tests-and-code-to-improve-code-lms) 原日期字段 `1732032000000`（UTC 11/19 16:00，北京 11/20），正文摘要已披露同一自生成测试/代码的 minimax、拼接与直接偏好训练提案，不能作当天首发机制。v1 §§3–4 的代码 benchmark 与组件消融支持该已有的有限构造，不改变对误判测试、数据来源或部署边界的设计判断；记为同家族论文分发。当前 Download 仅指同一期 arXiv，未称 11/20 全文已可获得。 |
| [Google 回归条目](https://deepmind.google/research/publications/135718/) | 官方目录只标 `November 22, 2024` 并链接 [2411.14708](https://arxiv.org/abs/2411.14708v1)，正文提交字段为 `Fri, 22 Nov 2024 03:33:51 UTC`；[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2411.14708) 对应 `registered=2024-11-25T02:39:28.000Z`。目录日期不是正文已可访问，且题摘的有限高维回归加 feature encoder 关系未单独作为 foundation model 设计；不扩窗、不请求其余正文。 |
| #81 `2411.13760`，#72 `2411.13733` | 任务不确定性存在 workshop 同标题线索，能核的 [活动页](https://evalevalai.com/2024workshop/) 日期为 12/15，当前公开 PDF 无早首公开时间，OpenReview 同核是 arXiv 索引；无在窗前的正面证据。低秩界同核 OpenReview 有 `TAvypH5yl5` 与 `BoT0ecevAT`，可查公开日期分别为 12/18 与翌年 03，未回填早稿。 |

## 修订筛选

先看当前条目元数据和可能的修订/纠错提示，继而针对影响判断的正文、图表或条件对比旧版。短文本提取和表格差异仅定位，未把格式差异本身当成新结论。

- #505 `2405.13337v2`、#515 `2406.04165v2`、#541 `2408.00754v2`、#579 `2410.14729v2`、#594 `2411.00774v3`：分别有新的 connector 可比测试、跨家族 compute-fit、训练与运行位置拆分、在线 reservoir 机制和输出 CER 消融，进入正文相应证据段。
- #528 `2406.12907v3`：直接比较 v2/v3 的 preliminaries 与关键系数/对照；v3 显式拆 setup/assumption，但 embedding 计入与小规模模拟导致的系数变化及 offset 结论已在 v2。保留历史假设，不重算一个贡献。#584 `2410.21271v2`、#629 `2411.13211v2`、#556 `2409.08435v4`、#619 `2411.11053v3` 的机制段和核心表格未观察到足以改变原判断的差异。
- #471 `2402.05033v2`、#483 `2403.09055v3`、#542 `2408.02555v2`：对照前一版已有算法、主表及反侧，分别仍是过参数化折叠训练、区域扩散的稳定化/并流、邻接 mesh token 化及其消融；整理和改名不等贡献首发。#476 `2402.17304v3` 中间层全局/局部探针结论仍旧，未作为新表示定论。
- #570 `2410.02884v2` 有独立限制段，确认高推理搜索成本和数学任务/小模型边界；非新增等预算相对优势。#580 `2410.16162v2` 调整对照表表达，三种空间基本能力到组合推理链已存在。#573 `2410.08109v2` 保留 unlearning 目标与反侧，未新增关键模型、数据或成功保证。
- #597 `2411.02306v2` 是安全/评价信号，核 v1/v2 核心对照、日志研究定位和总体限制；范围仍是合成反馈代理的受限行为研究，命名从 scheming 收窄不证明实体部署或新攻击。#613 `2411.10003v2` 的 optimizer state 文案明确通信上下文，原搜索、重叠调度与性能表不变。#627 `2411.13009v2` 改解释不改基线/关键表。#621 `2411.11581v2` 与 #632 `2411.13504v2` 未见足以重新采用的设计或评价差异。

## 固定源恢复边界

- OpenAI RSS：`pubDate` 原值从 `Thu, 21 Nov 2024 10:30:00 GMT` 到下一条的 `Wed, 04 Dec 2024 10:00:00 GMT`，均不在本窗；Qwen RSS 为 `Fri, 15 Nov 2024 00:00:03 +0800` 到 `Thu, 28 Nov 2024 00:00:03 +0800`。
- Anthropic 查 Research 快照直达 2024-11-19，News 目标快照含 11/22 AWS，夹住 11/14 和当期。AWS 原件虽说和 Annapurna 开发 Trainium/低阶 kernel、贡献 Neuron，但技术细则、实验/模型都是未披露或未来方向，不能从商业发布推断已实现的新机制。Meta 第 11 页同窗一条 SPDL；作者文章是技术证据，开源代码是另一事件。旧 README 固定至 commit `e215941784896b096d2dd99352823e93141475f6`；GitHub API 按窗截止查默认分支，`bebb00a36b2b1ea9fe88f2ef66d5ba1d870b735f` 是 `2024-11-21T16:19:08Z` MergeIterator 补改，不是线程体系首次公开；正式 Releases API 的首个公开版本列于 2025 年，不能回填 11/22 软件发布。
- Google 查 [2024 Blog](https://research.google/blog/2024/) 的当期 11/21、11/25 日期夹点和 [DeepMind 2024 年末站内段](https://deepmind.google/blog/page/8/)；按日＋语言／训练／推理／多模态找可能的 publication，摘要决策。发现独立回归索引，未追与暂停单项有关的题名、作者、相近替代材料。
- DeepSeek 英文 Research/News 的存量日期含 R1-Lite 11/20、V3 12/26；GitHub API `/repos/<repo>/commits?since=2024-11-21T16:00:00Z&until=2024-11-22T16:00:00Z&per_page=20` 及 Releases 前 30 条日期切片查 DeepSeek-V2、DeepSeek-Coder-V2、MoonshotAI/Kimi-k1.5、zai-org/GLM-4、PaddlePaddle/ERNIE、MiniMax-AI/MiniMax-01，不把默认分支提交时间当公开日期。Kimi 开放平台的目标历史段实际从 2024-09-30 跳到 2025-01-13；Kimi-k1.5 的仓库创建于 2025-01-19，也不反推开源前无产品。
- Seed [年段接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)，请求头 `x-tt-locale: US`，类型 1 token0 实际 19 英文条，11/26 `1732550400000` 与 11/20 `1732032000000` 相邻夹窗，token20 首条已 10/02；类型 2 token0 实际 2 英文条（12/12、10/11），token20 为空且 `has_more=false`。后台 total 含未在英文载荷返回的目录项，不作已阅读样本数；原榜中的 DSTC 只按具体日期冲突恢复，不拿 API 列表外推论文归属。
- 百度文心站当期快照不可用，回到[百度千帆历史产品记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年11月)的 2024-11 至 2024-10 二级标题区间。目标行原字段为 `11月22日 | API相关 | 新增模型管理相关API`，链接“获取预置模型详情”和“获取预置模型版本详情”，是预置模型元数据读取，非模型实现。临近 11/21 新模型/API 不能移日。研究与模型仓仍查本窗；当期未据此推断训练推理改进。
- 智谱 Research 先查，最近同入口快照在 2026-06-28；旧 aboutus [2025-01-20](https://web.archive.org/web/20250120164531id_/https://www.zhipuai.cn/aboutus) 不是同期研究列表，国内文档版本路由也没恢复目标历史，保留缺口。MiniMax 英中站和站点索引恢复到的 [中文新闻 12/07 快照](https://web.archive.org/web/20241207232637id_/https://www.minimaxi.com/news) 只含动态壳，英文 [2025-05-14](https://web.archive.org/web/20250514214446id_/https://www.minimax.io/news) 不可替代当期技术目录；MiniMax-01 公开仓在 2025-01 才建立。MiMo 据官方 2025 首发和 2025-04-26 仓创建不适用，不泛指小米当时无 AI 研究。
