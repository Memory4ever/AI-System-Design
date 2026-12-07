# Daily Research — 2025-11-01

**规范：** V3
**窗口：** 2025-10-31T09:00:00+08:00 ～ 2025-11-01T09:00:00+08:00
**补充窗口：** 2025-10-31 ～ 2025-10-31
**窗口说明：** 用户明确授权已有 Daily 只补遗漏；原窗口、原候选及归属保留，新增按当前合同前一完整自然日核公开日期，不追时分秒、不按新规则重归旧材料。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-05T01:19:44+08:00

## 1. 结论

**2026-11-04 启动的恢复补查已按本窗安全终态保存。** 补查前完整基线已冻结于[本日基线](../_sources/daily-20251101/baseline-before-supplement-20261104.md)。本轮依据与分批停点见[canonical](../_sources/daily-20251101/REPAIR_20261104.md)，唯一独立reader为Halley。表内97唯一家族含旧Meta和96新增：44项新Books已有实际POST，另39项具体已有覆盖、13项中心争议隔离；加旧Meta为45项整合。44新家族写入23个Books文件，全表含已有覆盖共引用26个Books文件，均Draft。R157全日报DAY通过，完成态SAVE后的完整自读QA与同reader最终磁盘FINAL按实际后到记录，不由此预授FINAL；外部日期/历史来源缺段与中心争议仍不授正面Coverage/Evidence。

本窗已采用的增量主要把容易混合的接口拆开：RL中数值路径和draft训练权不替代target采样正确性，参数/条件的生产不等独立状态或真实标签，proxy/校准和最终质量、真实执行与全费用分别验收。新书段均保原方案、反退及回退；RedLLM的阶段排序、CPP的学习tail校准和VL-DNP的离散条件更新已完成PRE/SAVE/完整自读/同reader实际POST，书稿保持Draft。不把受限实验升级为通用加速、安全、最优或生产保证。

原Meta完整候选行/日期/7分、小时窗口与连续旧§4保持；Euler有效必要及实际POST分层复用。旧2026-10-07日级声明只覆盖当时有限范围，不冻结新增候选或沿用全体arXiv日期hold。本轮按同精确DOI/arxiv.content/findable/registered、唯一v1与适用2025公告/发号规则联合限定日，不能据此证明全球first；跨日或具名更早正文另查。Google真实JS分页与混元中文All均已本日恢复，但年目录或当前2026列表不授2025零发布。撤回保排除，RAPO/DPO重合标记保关系而不混为撤回/有效已审重复；其具名公告日已恢复为窗外，详§5。

## 2. 来源覆盖

旧检查及有效复核见[原来源记录](../_sources/daily-20251101/SOURCE_CHECK.md)，本轮查询、HTTP原件、错误/分页/停止、题摘准入与恢复点见[补查记录](../_sources/daily-20251101/supplement-20261007.md)与[新Advanced记录](../_sources/daily-20251101/advanced-resume-20261007.md)。下表区分实际返回目录与未恢复历史，不声称全站召回。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) HTTP200，全部1251项XML pubDate解析，10/31自然日0项；邻接OWL/Aardvark/Stargate10/30、safeguard10/29；Research精选页 | 已检查 | 返回feed/精选不证明全部论文或重要修订；Forum视频未看，旧文字稿需求保留 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) HTTP200；See more文本仍同页，继而解析HTML中的官方RSC结构化数据172条身份/公开字段，范围2021-12～2026-10；10/31为0，BJT邻接10/29 Introspection与11/05 deprecation（原UTC11/04） | 已检查 | 不是首页空结果；仅返回目录，不证明删除/完整修订史。Introspection仅复用旧日期与身份，不重读窗外实验 |
| SRC-GOOGLE-AI | 旧Blog/10/31回顾、News及DeepMind两页各30卡的有效邻接复用。本日另恢复[2025+language model](https://research.google/pubs/?category=2025&search=language%20model)导航，实际JS把data-page写入URLSearchParams并保留过滤，P1/P2/P3分别15/15/7卡，末页next4 disabled/maxpages3；Halley R6核 | 受阻 | 年/venue列表不是10/31首次公开事件，37卡也非37家族/Methods队列；此有限导航无已确认新增当日事件，不证明全机构零发布，历史first字段缺额保留 |
| SRC-META-AI | Research web提取0行；Rule of Two215行的公开日期、核心与限制实际回源；两次curl TLS reset。Euler准入/Evidence/owner及实际POST通过 | 受阻 | 新增1已完成单项处置，正文日期不再受阻；Research历史目录仍缺段，不把curl失败覆盖web成功或正面候选 |
| SRC-QWEN | 迁移API HTTP200，60项date/title/id；BJT09/24 Max与11/13 DeepResearch邻接（原字段11/12 UTC），无分页字段 | 已检查 | 已恢复返回目录，无10/31条目；60项不证明全部删改/修订史 |
| SRC-DEEPSEEK | [官方更新](https://api-docs.deepseek.com/updates) 读到2024-05-17，2025-09-29与12-01邻接，无继续分页 | 已检查 | 所列release无本窗项；不是全部论文及仓库事件覆盖 |
| SRC-MOONSHOT | 原Blog26条邻接复用；Kimi Linear具名线索定点核官方X正文、GitHub/HF早期文件与10/31精确修正commit/parent PDF，见B9及Halley R12/R14/R19/R22 | 已检查 | 新增Kimi家族受限采用；commit不证明当时public，早期文件可见性缺额不授全球first，未泛扫组织PR |
| SRC-TENCENT-HUNYUAN | 本日[Research](https://hunyuan.tencent.com/research)真实publicList POST，accept-language:zh/pageNum1/pageSize100/renderType0；HTTP200/code0/total13/list13，13中文标题/日期均2026，最早02/03；Halley R6核 | 受阻 | 只授权当前中文All实际13项，不借旧默认/en九条或他日原件；没有2025历史段，不能证明2025零发布 |
| SRC-ZAI | Research两页最早12/07且“没有更多”；release notes至07/15，本窗邻接09/30与12/08 | 受阻 | Research的11月历史段缺失；有限release已查，不把无本窗项扩成全部研究零发布 |
| SRC-BYTEDANCE-SEED | 2025论文/Blog官方API，各实际18项，next=20；论文非置顶10/22～06/26，Blog非置顶10/23～06/25，11/27 DepthAnything3为置顶而非排序下界；只筛本窗线索 | 已检查 | 未续读更早页；置顶、删改和重要修订不能用排序下界排除，限定已返回邻接 |
| SRC-BAIDU-ERNIE | [首页](https://ernie.baidu.com/blog/zh/) 与[末页](https://ernie.baidu.com/blog/zh/page/2/)，11/07与10/16邻接、尾部06/30 | 已检查 | 所列博客无本窗项；未声称仓库事件完整 |
| SRC-XIAOMI-MIMO | [首页](https://mimo.xiaomi.com/)8篇论文与15个Blog标题；实际首页与列表组件核得More仅本地展开后7项，无分页；route metadata另核安全报告12/18及HSS12/19，均窗外；`/blog`是12/16 Flash正文 | 已检查 | 返回列表/路由不是全部删除历史；不把More误记未恢复分页，也未声称所有仓库事件覆盖 |
| SRC-MINIMAX | [Blog](https://www.minimax.io/blog)12技术入口，12/23 M2.1与10/27 M2邻接，无Next；[Agent Tech Blog](https://agent.minimax.io/docs/techblog)重定向当前仅列2026-05-13一项 | 已检查 | 精简当前目录不证明全部历史，不授Agent旧库完整性 |
| SRC-ARXIV | 旧发现/题摘校准分层复用；本日五有限主线主题DataCite registered查询92/29/32/41/37条，均单页到末，去重189；created同189差0，单复数配对/具名正控核。2025官方发号日程与同DOI arxiv.content/findable/registered联合界逐项定日，旧188校准外100精确DOI恢复。cs.CL target邻接1801–1900、primary尾1901–1924及cross尾2601–2666仅相关标题查漏，DC只六个相关标题补线索；新增精确23/14身份分页到末。Halley R10/R13/R15/R25核实际范围，后续贡献/必要与处置已逐项归并 | 受阻 | 189不是候选或全日全部论文；168同日公告界不证明全球first，21跨日按具体贡献/身份分流，不将全部跨日当候选。相关标题潜力仅线索，已按实际增量处理；普通必要域已闭合，六具名早正文日期外部与历史直接日列表缺段见§5。无catchup/全学科或全月抓取，旧月Next不变逐项Methods配额，不授零漏项 |

辅助搜索只承担日期/入口恢复，不作为论文事实或独立证据。每周来源没有扫描，未出现需常规扩扫按需来源的事件。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Meta Agents Rule of Two](https://ai.meta.com/blog/practical-ai-agent-security/) | 2025-10-31 | 逐调用授权不能决定自治资格→ABC会话组合禁自治/可靠监督→增加部署配置预检并保留effect-time gate；3+2+2=7 | 深入完成 | 整合：`PLATFORM-SECURITY`，[Ch72工具边界](../../../../books/part-06-ai-infrastructure/72-security.md#prompt-injection-与-tool-boundary)，root两段正文及末注，Euler单项POST通过 |
| [ReSpec](https://arxiv.org/abs/2510.26475v1) | 2025-10-31 | target随RL更新→reward加权draft-only KD接口→分开proposal训练与target-law正确性；2+2+2=6 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING`，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)，Halley R8实际POST；中心归因争议受限采用 |
| [FP16 RL precision](https://arxiv.org/abs/2510.26788v1) | 2025-10-31 | BF16舍入反侧→uniform FP16的range/resolution分支→概率与任务质量双验；3+2+2=7 | 深入完成 | 整合：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md)，Halley R11实际POST |
| [Through the Judge’s Eyes](https://arxiv.org/abs/2510.25860v1) | 2025-10-31 | 只有人工分数→score-compatible合成trace制备codebook/SFT→代理来源而非人类思维真值；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，Halley R18实际POST |
| [pi_RL](https://arxiv.org/abs/2510.25889v1) | 2025-10-31 | flow动作接环境reward→Gaussian path/两层随机决策接口→不混action marginal或无偏梯度；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA`，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)，Halley R21实际POST；理论边界隔离 |
| [Kimi Linear](https://arxiv.org/abs/2510.26692v1) | 2025-10-31 | KDA逐通道decay/写入次序与受限DPLR执行→保状态容量及本日公式纠正；2+2+2=6 | 深入完成 | 整合：`MODEL-LONG-CONTEXT`，[Ch22](../../../../books/part-02-model/22-long-context.md)，Halley R22实际POST；早期public可见性缺额隔离 |
| [NeuronMM](https://arxiv.org/abs/2510.25977v1) | 2025-10-31 | XUV按N重算/转置→片上完整中间strip与consumer布局联立→rank/tile容量选择；2+2+2=6 | 深入完成 | 整合：`INFER-TENSORRT-LLM`，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，Halley R22实际POST |
| [Step-wise RL](https://arxiv.org/abs/2510.25992v1) | 2025-10-31 | 固定teacher-state→think+action采样/仅action字符串reward→监督接口和部署偏离分账；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-GRPO`，[Ch33 DeepTool完整段](../../../../books/part-04-training-system/33-grpo.md)，Halley R22核具体论点 |
| [ITI/CEP](https://arxiv.org/abs/2510.25883v1) | 2025-10-31 | 预测压缩到因果结构的必要性命题→核固定历史正率及优化动态前提；2+1+2=5 | 争议 | 暂缓：固定历史反例/因果识别和收敛桥未闭，受影响理论已深入、不进Books；Halley R24隔离 |
| [AttnCache](https://arxiv.org/abs/2510.25979v1) | 2025-10-31 | 跨输入整layer attention map复用×当前V→非生成消费者与KV输出合同分开；2+2+2=6 | 深入完成 | 整合：`INFER-PREFILL`，[Ch43](../../../../books/part-05-inference-system/43-prefill.md)，Halley R26实际POST |
| [MIREDO](https://arxiv.org/abs/2510.26463v1) | 2025-10-31 | 逐operand/level单双buffer容量与stall-aware dataflow联立→不把局部overlap当全程隐藏；2+1+2=5 | 深入完成 | 整合：`INFER-TENSORRT-LLM`，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，Halley R31实际POST |
| [SecureReviewer](https://arxiv.org/abs/2510.26457v1) | 2025-10-31 | issue类型/comment/真实修复效用分账与RAG反向效果→不以词面相关授安全；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66五层→SAFER→EvalSpec](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，Halley R30核具体链 |
| [ACL-LFT](https://arxiv.org/abs/2510.26389v1) | 2025-10-31 | history频带选择与policy联合更新→核长度映射、梯度与长期优势条件；2+1+2=5 | 争议 | 暂缓：梯度/信息界反例及输入合同未闭，不入Books；Halley R35隔离 |
| [IMG](https://arxiv.org/abs/2510.26278v1) | 2025-10-31 | 多偏好共享候选/无替换重采样→核一般生成目标law；2+1+2=5 | 争议 | 暂缓：权重方向/共享proposal/终端分布桥未闭，不入Books；Halley R36隔离，不开启科学应用路线 |
| [Evontree](https://arxiv.org/abs/2510.26683v1) | 2025-10-31 | 自产关系闭包提名低确认监督人口→规则一致与事实真值分责；2+1+2=5 | 深入完成 | 整合：`TRAIN-SFT`，[Ch29](../../../../books/part-04-training-system/29-sft.md)，Halley R39实际POST，仅一般自训练机制 |
| [Running VLAs at Real-time Speed](https://arxiv.org/abs/2510.26742v1) | 2025-10-31 | 同一输出空间主体/尾部分区选tile且仅尾部split-K→区域执行计划；2+1+2=5 | 深入完成 | 整合：`INFER-TENSORRT-LLM`，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，Halley R39实际POST；480Hz sketch不采用 |
| [Reveal](https://arxiv.org/abs/2510.26008v1) | 2025-10-31 | host-only多子系统窗口异常提名→原counter/人工修复与health分责；2+2+2=6 | 深入完成 | 整合：`PLATFORM-MONITORING`，[Ch67](../../../../books/part-06-ai-infrastructure/67-monitoring.md)，Halley R45实际POST |
| [Automated Extract Method Refactoring](https://arxiv.org/abs/2510.26480v1) | 2025-10-31 | LOC/CC下降可伴失败/不完整，test-pass不等人类接受→结构/行为/采用分验；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66代码评价完整链](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，Halley R41 |
| [WeaveRec](https://arxiv.org/abs/2510.26546v1) | 2025-10-31 | 各source与共同target先混训再组合→兼容性准备前移到训练人口；2+1+2=5 | 深入完成 | 整合：`TRAIN-LORA`，[Ch30](../../../../books/part-04-training-system/30-lora.md)，Halley R50实际POST |
| [MossNet](https://arxiv.org/abs/2510.26182v1) | 2025-10-31 | top-k参数expert汇聚后共同scan→参数生产与独立历史分责；2+1+2=5 | 深入完成 | 整合：`MODEL-LONG-CONTEXT`，[Ch22](../../../../books/part-02-model/22-long-context.md)，Halley R50实际POST；印式等价不采用 |
| [SDM Language Models](https://arxiv.org/abs/2510.26183v1) | 2025-10-31 | document classifier反馈nexttoken分布/标尺→训练与最终重校人口分开；2+1+2=5 | 深入完成 | 整合：`TRAIN-SFT`，[Ch29](../../../../books/part-04-training-system/29-sft.md)，Halley R50实际POST |
| [Oversight Game](https://arxiv.org/abs/2510.26752v1) | 2025-10-31 | 请求/监督双决策与固定基础policy→核有限罚分与均衡的安全条件；2+2+2=6 | 争议 | 暂缓：随机小概率unsafe与strict unsafe Nash反例隔离，不进Books；Halley R46 |
| [Semantic Label Drift](https://arxiv.org/abs/2510.25967v1) | 2025-10-31 | 翻译/persona改写不自动继承标签→逐item与judge变更分验；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-DATA`，[Ch27跨语标签移交](../../../../books/part-04-training-system/27-data.md)，Halley R47 |
| [PORTool](https://arxiv.org/abs/2510.26020v1) | 2025-10-31 | shared-prefix估值与轨迹信号混合→树内信用/预算资格；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-GRPO`，[Ch33树式信用完整链](../../../../books/part-04-training-system/33-grpo.md)，Halley R47；主附录目标冲突隔离 |
| [WIMHF](https://arxiv.org/abs/2510.26202v1) | 2025-10-31 | 无偏好label先学pair差测量轴，再读label关联→可测与表达分责；2+2+2=6 | 深入完成 | 整合：`TRAIN-RLHF`，[Ch31](../../../../books/part-04-training-system/31-rlhf.md)，Halley R48/R53全文PRE/实际POST |
| [Gistify](https://arxiv.org/abs/2510.26790v1) | 2025-10-31 | 原参数化测试重注入独立抽取结果→source/执行/功能资格分验；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，Halley R49/R53许可澄清/实际POST |
| [Learning Pseudorandom Numbers with Transformers](https://arxiv.org/abs/2510.26792v1) | 2025-10-31 | 辅助任务未掌握仍可改有限优化→预训初始化/在线混比与测量阈值分验；2+1+2=5 | 深入完成 | 整合：`TRAIN-PRETRAINING`，[Ch28](../../../../books/part-04-training-system/28-pretraining.md)，Halley R56/R58全文PRE/实际POST |
| [Towards Fine-Grained Vision-Language Alignment for Few-Shot Anomaly Detection](https://arxiv.org/abs/2510.26464v1) | 2025-10-31 | 文字相似度坐标聚合region再训对应prompt→监督与消费粒度联立；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION`，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，Halley R56/R58许可澄清/实际POST |
| [GLYPH-SR](https://arxiv.org/abs/2510.26339v1) | 2025-10-31 | 条件沿去噪时间切换时embedding/residual须同切→双注入口身份；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，Halley R57/R58收窄PRE/实际POST |
| [MIRO](https://arxiv.org/abs/2510.25897v1) | 2025-10-31 | reward人口编码为显式条件→同模型高低条件读出与多目标支持分验；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，Halley R51/R57/R58首次必要/全文PRE/实际POST |
| [Reasoning Curriculum](https://arxiv.org/abs/2510.26143v1) | 2025-10-31 | math中段可损其他能力/跨backbone配方不自动迁移→阶段与原任务逐步回归；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-DATA`，[Ch27阶段/课程完整链](../../../../books/part-04-training-system/27-data.md)，Halley R60 |
| [ACER](https://arxiv.org/abs/2510.26336v1) | 2025-10-31 | interleaved可低flat且旧能力反退→内容结构/顺序与retention独验；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-DATA`，[Ch27课程/曝光完整段](../../../../books/part-04-training-system/27-data.md)，Halley R60 |
| [RPD](https://arxiv.org/abs/2510.26122v1) | 2025-10-31 | 同题解支持与跨题breadth分开选样→多样proxy不能自证有效策略；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-DATA`，[Ch27两尺度/verified forks](../../../../books/part-04-training-system/27-data.md)，Halley R52/R60 |
| [Skills Injection](https://arxiv.org/abs/2510.26328v1) | 2025-10-31 | Skill指令/代码与便利批准可跨用途延用→审查surface及实际外发分验；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY`，[Ch72 Skill/当前effect授权链](../../../../books/part-06-ai-infrastructure/72-security.md)，Halley R61 |
| [ASTRA](https://arxiv.org/abs/2510.26702v1) | 2025-10-31 | 可信原任务接回授权请求→语义scope提名与确定性授权分责；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY`，[Ch72 PermissionGraph/当前binding](../../../../books/part-06-ai-infrastructure/72-security.md)，Halley R61 |
| [ToolRM](https://arxiv.org/abs/2510.26167v1) | 2025-10-31 | 成对工具批评终判不认证过程/BoN真值→label人口与下游纠错独验；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-RLHF`，[Ch31生成式相对奖励链](../../../../books/part-04-training-system/31-rlhf.md)，Halley R55/R63 |
| [SIRAJ](https://arxiv.org/abs/2510.26037v1) | 2025-10-31 | 风险种子与真实失败轨迹分开→teacher摘要/训练与独立风险回归分验；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY`，[Ch72失败生成/独立guard链](../../../../books/part-06-ai-infrastructure/72-security.md)，Halley R54/R63 |
| [RECAP](https://arxiv.org/abs/2510.25941v1) | 2025-10-31 | reference-conditioned重构不直接识别训练暴露→匹配反事实与信息路径分验；2+2+2=6 | 争议 | 暂缓：reference信息贡献与中心归因未识别，不入Books；Halley R52/R63 |
| [RedLLM](https://arxiv.org/abs/2510.26622v1) | 2025-10-31 | 预训PPL排序不移交适配后质量/推理前沿→阶段与有效target预算分验；2+2+2=6 | 深入完成 | 整合：`MODEL-DECODER-ONLY`，[Ch18](../../../../books/part-02-model/18-decoder-only.md)，Halley R64/R66全文PRE/实际POST |
| [Conformal Policy Prediction](https://arxiv.org/abs/2510.26026v1) | 2025-10-31 | 实测prefix加学习tail制校准标签→真实return/权重与渐近覆盖分责；2+2+2=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，Halley R66/R71全文PRE/实际POST |
| [VL-DNP](https://arxiv.org/abs/2510.26052v1) | 2025-10-31 | preview经VLM生产后续negative条件→离散诊断/采样与发布安全分责；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，Halley R67/R71全文PRE/实际POST |
| [Do Students Debias Their Teachers?](https://arxiv.org/abs/2510.26038v1) | 2025-10-31 | ID蒸馏收益不授OOD/worst-group稳健→匹配预算与shortcut独验；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-SFT`，[Ch29蒸馏/代理监督链](../../../../books/part-04-training-system/29-sft.md)，Halley R65/R72 |
| [Remote Labor Index](https://arxiv.org/abs/2510.26787v1) | 2025-10-31 | 相对偏好/部分成果不等绝对交付可接受→artifact和功能独验；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66交付物/进度链](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，Halley R68/R72 |
| [Matthew Effect](https://arxiv.org/abs/2510.26474v1) | 2025-10-31 | 成功轨迹数隐式重权与零支持分开→曝光/采样/基座重启预算独验；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-DATA`，[Ch27重复权重/课程链](../../../../books/part-04-training-system/27-data.md)，Halley R69/R72 |
| [MME-CoF](https://arxiv.org/abs/2510.26802v1) | 2025-10-31 | 感知流畅不等指令/几何/顺序或真实执行→生成与世界动作资格分验；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[Ch25三对象/动作链](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，Halley R70/R72 |
| [RCScore](https://arxiv.org/abs/2510.26193v1) | 2025-10-31 | 单模板accuracy与greedy不认证跨样式稳定→等价变体/解析/正确性分验；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66变体/一致性链](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，Halley R73 |
| [Cross-lingual Alignment](https://arxiv.org/abs/2510.26024v1) | 2025-10-31 | 共享事实与locale行为可相反且干预层不同→表示/行为及语言地区真值分验；2+1+2=5 | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION`，[Ch5多对象/跨语访问链](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)，Halley R77 |
| [ExpertFlow](https://arxiv.org/abs/2510.26730v1) | 2025-10-31 | 暴露等待与提前准备反馈调lookahead→预测谁/何时准备/原router分责；2+1+2=5 | 深入完成 | 整合：`INFER-GPU-MEMORY`，[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md)，Halley R74/R78全文PRE/实际POST |
| [Multilingual Mixtures](https://arxiv.org/abs/2510.25947v1) | 2025-10-31 | 语言数与原语言token稀释/训练增长拆开→百分比和绝对曝光双记录；2+1+2=5 | 深入完成 | 整合：`TRAIN-DATA`，[Ch27](../../../../books/part-04-training-system/27-data.md)，Halley R75/R78全文PRE/实际POST |
| [CAVE](https://arxiv.org/abs/2510.26006v1) | 2025-10-31 | 给gold异常描述后能解释不授原图发现/定位→输入权限与grounding分验；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66获取/解释与oracle链](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，Halley R79/R85 |
| [SP-MCQA](https://arxiv.org/abs/2510.26190v1) | 2025-10-31 | ASR-WER与人听关键实体问答可反排序→原声/词错/内容消费分验；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66语音内容/声学链](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，Halley R80/R85 |
| [STAVEQ2](https://arxiv.org/abs/2510.26027v1) | 2025-10-31 | vision层内时序形成再交语言consumer→训练支持/旧能力独验；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION`，[Ch23 ST-GD/EV-CLIP链](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，Halley R86 |
| [DySQL](https://arxiv.org/abs/2510.26495v1) | 2025-10-31 | finalDB hash不绑定只读返回/回复与中间effect→完整任务outcome须另核；2+1+2=5 | 争议 | 暂缓：接受集合/任务交付保证未闭，不入Books；Halley R81/R84 |
| [AISP](https://arxiv.org/abs/2510.26219v1) | 2025-10-31 | Gaussian均值projection不等原reverseKL最优/实际选样law→目标与测量分责；2+1+2=5 | 争议 | 暂缓：有限词表反例与真实最终KL未闭，不入Books；Halley R87 |
| [TTA-Diffusion](https://arxiv.org/abs/2510.26200v1) | 2025-10-31 | classifier当步编辑不等后续保留→局部敏感性提名可修订localtime；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，Halley R76/R84/R88必要/全文PRE/实际POST |
| [QASU](https://arxiv.org/abs/2510.26238v1) | 2025-10-31 | 同表不同序列格式/自产结构可反退→输入关系、解析与真实消费分验；2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION`，[Ch23序列化/局部性链](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，Halley R90 |
| [AoT-PsyPhy](https://arxiv.org/abs/2510.26241v1) | 2025-10-31 | 视频事件识别不代方向消费且更多推理可退→可见帧/负控与物理资格分验；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66视频方向/输入资格链](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，Halley R91 |
| [Multilingual Knowledge Distillation](https://arxiv.org/abs/2510.26271v1) | 2025-10-31 | embedding几何蒸馏与真实consumer可反向→目标/数据预算和任务独验；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-SFT`，[Ch29蒸馏/几何消费链](../../../../books/part-04-training-system/29-sft.md)，Halley R93 |
| [Humains-Junior](https://arxiv.org/abs/2510.25933v1) | 2025-10-31 | 参数学习与部署prompt联动→行为遵从不授truth/执行权；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-SFT`，[Ch29条件分布/模板链](../../../../books/part-04-training-system/29-sft.md)，Halley R82/R93 |
| [RealClassEval](https://arxiv.org/abs/2510.26130v1) | 2025-10-31 | 部分tests通过不等完整class语义→oracle人口与真实交付分验；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66代码oracle/组合交付链](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，Halley R83/R93 |
| [GEPO](https://arxiv.org/abs/2510.26270v1) | 2025-10-31 | 跨迭代累计图共同生产reward/折扣horizon→图快照身份与目标改变分验；2+1+2=5 | 深入完成 | 整合：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md)，Halley R92/R96全文PRE/实际POST |
| [PVMark](https://arxiv.org/abs/2510.26274v1) | 2025-10-31 | 私有检测不可审计→ZK执行证明须绑定合法比较域/登记key与原检测关系；2+2+2=6 | 争议 | 暂缓：Eq9域反例及公开statement/key绑定未闭，不入Books；Halley R94 |
| [CAL](https://arxiv.org/abs/2510.26289v1) | 2025-10-31 | 贡献权与信息压缩联控→核proxy/合法方向及实际共享梯度条件；2+1+2=5 | 争议 | 暂缓：temperature/负权guard/IB目标方向未闭，不入Books；Halley R100 |
| [CATG](https://arxiv.org/abs/2510.26292v1) | 2025-10-31 | 可行anchor/条件向量场/energy三控制→soft proposal不代安全集合保持；2+1+2=5 | 争议 | 暂缓：硬安全/运动学保持保证未闭，不入Books；Halley R100 |
| [Atlas Dynamic Tasks](https://arxiv.org/abs/2510.26298v1) | 2025-10-31 | 静态任务分不代动态墙钟交付→两时钟/真实失败和人类干预分验；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66两时钟/真实交付链](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，Halley R100 |
| [Unravelling the Mechanisms of Manipulating Numbers in Language Models](https://arxiv.org/abs/2510.26285v1) | 2025-10-31 | 结构化数字读出/局部删层可有正反→可读/实际利用/最终行为分责；2+1+2=5 | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION`，[Ch5表示/受控利用链](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)，Halley R97/R101 |
| [RepoSearch-R1](https://arxiv.org/abs/2510.26287v1) | 2025-10-31 | 训练期UCT/反思供轨迹改变样本人口→搜索proposal/原policy目标与净费分验；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-GRPO`，[Ch33训练树/组身份链](../../../../books/part-04-training-system/33-grpo.md)，Halley R98/R101 |
| [Geometry of Dialogue](https://arxiv.org/abs/2510.26352v1) | 2025-10-31 | 无逐题标签的离线pair对话先产组队图→成员proposal/下游独立投票分责；2+1+2=5 | 深入完成 | 整合：`AGENT-MULTI-AGENT`，[Ch82](../../../../books/part-07-agent/82-multi-agent.md)，Halley R99/R102全文PRE/实际POST |
| [Token-level Causal CLIP](https://arxiv.org/abs/2510.26302v1) | 2025-10-31 | 对齐最优不代token组合资格→核nonidentifiability与同encoder复合条件；2+1+2=5 | 争议 | 暂缓：并交集合反例/latent量词与InfoNCE桥未闭，不入Books；Halley R105 |
| [Neuron Agreement](https://arxiv.org/abs/2510.26277v1) | 2025-10-31 | 无标签白盒集合共识选prefix并停其余续写→sensor/真值与全费分责；2+1+2=5 | 深入完成 | 整合：`MODEL-SAMPLING`，[Ch20](../../../../books/part-02-model/20-sampling.md)，Halley R95/R101/R108必要/全文PRE/实际POST |
| [BOTS](https://arxiv.org/abs/2510.26374v1) | 2025-10-31 | 双reference伪量/当前真实结果覆盖与跨policy折旧→持续难度状态不冒独立观测；2+1+2=5 | 深入完成 | 整合：`TRAIN-GRPO`，[Ch33](../../../../books/part-04-training-system/33-grpo.md)，Halley R104/R106/R108必要/全文PRE/实际POST |
| [Posterior Annealed Langevin](https://arxiv.org/abs/2510.26324v1) | 2025-10-31 | 同prior端点不保中途score人口→measurement噪声短桥与条件目标分验；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，Halley R107/R113全文PRE/实际POST；局部理论不采用 |
| [LoCoT2V](https://arxiv.org/abs/2510.26412v1) | 2025-10-31 | 局部稳定不代完整事件顺序→匹配/检出人口与长程消费分验；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66长视频评价链](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，Halley R109 |
| [Nexus](https://arxiv.org/abs/2510.26423v1) | 2025-10-31 | 自造实现执行反馈修oracle→一致性不代独立规范真值；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66代码oracle链](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，Halley R110 |
| [Polybasic Speculative Decoding](https://arxiv.org/abs/2510.26527v1) | 2025-10-31 | 多级接受/成本模型→核插入准则、截断方差与真实targetlaw；2+2+2=6 | 争议 | 暂缓：iff/方差反例及完整coupling未闭，不入Books；Halley R116 |
| [CAST](https://arxiv.org/abs/2510.26577v1) | 2025-10-31 | device/batch/context成本配路径概率裁树→接受长度与净吞吐/commit分责；2+1+2=5 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING`，[Ch48成本profile/条件裁树链](../../../../books/part-05-inference-system/48-speculative-decoding.md)，Halley R117 |
| [Relation Operators](https://arxiv.org/abs/2510.26543v1) | 2025-10-31 | 外部关系decoder跨关系重用与压缩→关系名不授原LM专属算法；2+1+2=5 | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION`，[Ch5关系读出/因果链](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)，Halley R119 |
| [InfoFlow](https://arxiv.org/abs/2510.26575v1) | 2025-10-31 | hint换action/子目标proxy/summary改变训练条件与费用→不代truth或原onpolicy；2+1+2=5 | 标准完成 | 已有覆盖：`TRAIN-GRPO`，[Ch33提示/过程代理链](../../../../books/part-04-training-system/33-grpo.md)，Halley R120 |
| [CoLA-World](https://arxiv.org/abs/2510.26433v1) | 2025-10-31 | 强pretrained消费者先冻参数保输入梯度暖起producer→再共同适配；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，Halley R114/R121全文PRE/实际POST |
| [A-TPT](https://arxiv.org/abs/2510.26441v1) | 2025-10-31 | 跨类别平均最近邻角替坐标熵正则→平均不代最坏pair/风险；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION`，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，Halley R111/R122/R127必要/纠正全文PRE/实际POST |
| [SSLC](https://arxiv.org/abs/2510.26446v1) | 2025-10-31 | 稀疏/低秩互为残差交替重估且复用已有因子恢复→预算和执行分验；2+1+2=5 | 深入完成 | 整合：`INFER-TENSORRT-LLM`，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，Halley R112/R123/R127必要/全文PRE/实际POST |
| [SupervisorAgent](https://arxiv.org/abs/2510.26585v1) | 2025-10-31 | 已执行step后的过滤器购买外置下一输入view→不改既成effect或提供独立truth；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-CONTEXT`，[Ch75](../../../../books/part-07-agent/75-context.md)，Halley R124/R131 |
| [LoRAQuant](https://arxiv.org/abs/2510.26690v1) | 2025-10-31 | adapter谱坐标分高低bit并逐rank优化→资产/重构和执行费用分账；2+1+2=5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM`，[Ch49 DBW完整论证](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，Halley R133 |
| [Unveiling Intrinsic Text Bias in Multimodal Large Language Models through Attention Key-Space Analysis](https://arxiv.org/abs/2510.26721v1) | 2025-10-31 | rawK模态几何被用于识别视觉underuse/架构成因→核实际QK消费者与归因资格；2+1+2=5 | 争议 | 暂缓：K分离不推出QK读取/输出underuse，架构-v-data中心归因未识别；Halley R134，不入Books，后版MaLoRA题名不倒贴v1 |
| [AsyncThink](https://arxiv.org/abs/2510.26658v1) | 2025-10-31 | 同backbone token级Fork/Join与角色自产loss分责→不把注入return重算action；2+2+2=6 | 深入完成 | 整合：`AGENT-MULTI-AGENT`，[Ch82](../../../../books/part-07-agent/82-multi-agent.md)，Halley R130/R141全文PRE/实际POST |
| [Normative Reasoning](https://arxiv.org/abs/2510.26606v1) | 2025-10-31 | formal演算与直觉读法混合gold→固定oracle语义身份而非统一逻辑accuracy；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，Halley R125/R132/R141必要/全文PRE/实际POST |
| [ARC-TopK](https://arxiv.org/abs/2510.26709v1) | 2025-10-31 | 同步归约当前sharedsketch协商support再归约真值→协议与错误收缩保证分离；2+2+2=6 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING`，[Ch36](../../../../books/part-04-training-system/36-distributed-training.md)，Halley R135/R141全文PRE/实际POST，K/m理论界不采用 |
| [SlideAgent](https://arxiv.org/abs/2510.26615v1) | 2025-10-31 | query前派生global/page/element视图再路由回读原页→结构不代视觉事实；2+1+2=5 | 标准完成 | 已有覆盖：`AGENT-RAG`，[Ch76](../../../../books/part-07-agent/76-rag.md)，Halley R126/R145 |
| [Copilot SQLAlchemy Migration](https://arxiv.org/abs/2510.26699v1) | 2025-10-31 | 高局部API覆盖仍可功能失败/skip测试→原测试人口与完整功能分验；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，Halley R137/R145 |
| [ValueDrifts](https://arxiv.org/abs/2510.26707v1) | 2025-10-31 | SFT/偏好checkpoint及固定pair翻标签→阶段/方向/读出与算法成因分责；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-RLHF`，[Ch31](../../../../books/part-04-training-system/31-rlhf.md)，Halley R138/R145，普遍绝对概率梯度解释不采用 |
| [AutoDeco](https://arxiv.org/abs/2510.26697v1) | 2025-10-31 | 参考token CE经softnucleus训练T/P head→监督surrogate与真实采样law分验；2+2+2=6 | 深入完成 | 整合：`MODEL-SAMPLING`，[Ch20](../../../../books/part-02-model/20-sampling.md)，Halley R136/R146/R149必要/全文PRE/实际POST |
| [Atomic Memory](https://arxiv.org/abs/2510.26745v1) | 2025-10-31 | 局部edge监督形成跨未共现节点几何→pathquery持出不等组成事实未见；2+2+2=6 | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION`，[Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)，Halley R142/R150/R154必要/全文PRE/实际POST |
| [GRWM](https://arxiv.org/abs/2510.26782v1) | 2025-10-31 | 独立projection上window全pair slowness/跨轨迹uniformity→codec几何与dynamics消费分责；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，Halley R143/R150/R154必要/全文PRE/实际POST |
| [FilterHeads](https://arxiv.org/abs/2510.26784v1) | 2025-10-31 | 跨不重叠item搬query谓词/交换目标key→题序和竞争路径分验；2+2+2=6 | 深入完成 | 整合：`MODEL-MULTI-HEAD-ATTENTION`，[Ch15](../../../../books/part-02-model/15-multi-head-attention.md)，Halley R144/R151/R154必要/精确全文PRE/实际POST |
| [CRAG-MM](https://arxiv.org/abs/2510.26160v1) | 2025-10-31 | 后续论文模型对照中质量/覆盖/退出反向变化→未执行填值与真实观察分账；2+1+2=5 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，Halley R148/R154全文PRE/实际POST；旧挑战规则非新发明 |
| [STaMP](https://arxiv.org/abs/2510.26771v1) | 2025-10-31 | 序列轴集中能量到变换row再混bit→坐标producer与因果/执行资格分责；2+2+2=6 | 深入完成 | 整合：`INFER-TENSORRT-LLM`，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，Halley R152/R154全文PRE/实际POST；理论错印与AR资格不采用 |
| [SteerVLM](https://arxiv.org/abs/2510.26769v1) | 2025-10-31 | 未干预对应state与正反prompt共同生产逐层逐维delta→动态editor不代独立grounding；2+1+2=5 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION`，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)，Halley R153/R156全文PRE/实际POST |

原确定候选0与2026-10-07补入Meta完整行不动；本轮新增项进入当前表。arXiv日期按同身份/唯一v1/2025适用公告规则与arxiv.content/findable/registered联合界逐项限定，不将旧全体hold继续作用于合法同日界。跨日或真实更早公开线索按§5精确分层，不据提交/created单字段归日；实际97家族的筛选/必要域/Books判断已归并，不由此反推全站零漏项或表外所有材料皆已深审。

**以下为启动baseline的完整旧§4正文，含先前supplement，连续原样保留。** 其日期未知、版本差额和旧完成措辞只表达当时范围，不作本轮结论；块后“本轮新增证据”给出当前修复与新增判断，旧候选/有效证据不重归属。

## 4. 证据与知识整合

**原窗口的公开批次边界（有效旧依据，不授新窗覆盖）。** 原2025-08-06官方帮助文件精确commit的周五/周六不公告规则，与原09:00窗口的IANA转换说明原窗无常规批次。这一论证保留，但不能替代新增自然日官方公告证据，也不证明作者稿、独立博客或异常公开不存在。submittedDate、编号月份、Updated:v1、DataCite登记日以及按日程推算都不能单独授权本轮日期。

### [Meta Agents Rule of Two](https://ai.meta.com/blog/practical-ai-agent-security/)

**问题与机制。** 逐工具最小权限保留单次授权边界，却不显式判断同一session的自治资格。采用2025-10-31官方HTML设计说明：日期L43、ABC定义及监督L64-71、AB/AC/BC限制分支与假想案例L85-111、切换与Limitations L112-118，必要未来边界读至L128。新增配置预检同时识别A不可信输入、B敏感资产、C状态改变/外发；三项并存时禁无监督自治，选择关闭敏感访问、限制外发或真正可靠监督，再由原独立policy/effect gate核每次动作。

**证据与反侧。** 原文是厂商规则与假想Email/Travel/Browser/Coder案例，不是攻击率benchmark、实现artifact或形式证明；不采用其风险下降措辞作安全定理。两类能力不是充分防御，盲目人工确认、其他威胁及低后果注入仍可失败。BC来源信任不能只凭朋友/发件人标签。瞬时权限和fresh context也不自动证明旧敏感信息或仍可达副作用已经断链。配置连续切换检查和“低成本”是工程解释，不是原文实测效果。workload/model/hardware/precision/batch/concurrency/SLO/evaluator对规则不适用，未披露的实现/攻击/成本量化均Not Disclosed；没有复现。

**Books差额与共存。** 唯一owner为`PLATFORM-SECURITY`→Ch72。原执行链拥有proposal/schema/policy/content/approval/execution，后续Datalog拥有依赖追踪/effect-time判断，不是缺一般组合风险；具体差额是前置ABC自治配置审查。root已在原执行链后写入当前L1269/1271两段及自身SF末注L3188，保留可用性、监督/来源信任成本、历史信息与副作用切换，并与更强provenance分支共存，不替代least privilege或逐effect授权。本轮实际读回这些正文与邻接；[Euler实际POST](../_sources/daily-20251101/supplement-first-review-20261007.md#meta-实际写后复核post)于15:58:53通过，受限7分与整合处置可采用，不是本作者自授写后通过，也不授日级完成。

**旧有效关闭的复用。** Google10/31回顾实际核心与三条旧主线引用身份支持回顾性质，Science领域暂缓，不重审无影响的旧全文；Anthropic Introspection 双published字段为10/29，身份窗外，不按后来的修改日归入本轮。它们不是“本轮已深审论文”的计数。

**RAPO家族标记与非采用边界。** Bernoulli本轮final定点核[2510.20206 RAPO++](https://arxiv.org/abs/2510.20206)与[2504.11739 RAPO](https://arxiv.org/abs/2504.11739)：admin note是文本重合而非撤回，作者有交集但不相同。当前v2题摘的训练分布对齐、sample-feedback闭环、优化prompt pairs训练rewriter具有生成条件/预算潜力，拟owner为`MULTIMODAL-GENERATIVE-PARADIGMS`；不证明2025-v1已有这些命题或相对四月精确版本有增量。作者已定点读回既有月查询原件标记/完整题摘写入[返修记录](../_sources/daily-20251101/advanced-resume-20261007.md#bernoulli-final-r1-普通返修写回)。具体公开日及版本差额仍缺，不列确定当窗候选、不评分、不进Books、不采用效果/成本；不称抄袭、已审重复或全部失效，不扫描四月或重抓月份数据。

### 本轮新增证据（2026-11-04，位于完整旧证据块之后）

**旧RAPO/DPO日期缺额的当前修复。** B103/R147依同精确DOI/arxiv.content/findable/registered、唯一v1与2025适用规则，将23590公告界限定BJT10/28、20206限定10/24，当前版本史无Oct31重要修订信号。本窗按具名事件窗外关闭，不授全球first/有效旧审阅或相对早稿机制等价；RAPOv1摘要已有三阶段线索，但未审必要差额，不以摘要认证收益。前方完整旧块中的未知日期/版本措辞仅保历史范围，以此当前恢复层为准，不修改原文。

### [ReSpec](https://arxiv.org/abs/2510.26475v1)

采用精确v1 §2.2、§3–6.3/Alg1/T2与必要图说明。奖励只改变draft-only KL训练权重，不能删去target所需轨迹或代替actor/verifier；正确逐prefix target-law及residual保持全序列law，原文proposal方差致policy偏置的中心归因未由平滑reward曲线证明。有限Qwen数学GRPO/H100协议、权重配方未闭与全部logits/buffer/同步成本保留，不采用普遍收敛/zero-overhead/加速headline。实际Ch48 DVI后/on-policy loop前两段补上下游reward与proposal训练权的分责；[canonical B2](../_sources/daily-20251101/REPAIR_20261104.md#b2-respec-必要证据与最小-books-pre)及[Halley R8实际POST](../_sources/daily-20251101/REPAIR_REVIEW_20261104.md#r8-respec-实际-post--fp16-b4-pre2026-11-04-1825-bjt)为依据，未核代码/复现。

### [FP16 RL precision](https://arxiv.org/abs/2510.26788v1)

采用v1 §2–6/T1–3/F1–6文字/A.1–A.2/B，只保同16-bit下窄range/细mantissa的条件替代，不把更高静态precision等同任务质量；AIME静态反退、FP16 spikes/overflow与跨worker loss-scaling、BF16+FP32也可稳定但更费均保留。筛题人口、Dr.GRPO bug/backend混杂和14B型号矛盾限制普遍归因。Ch33前BF16 fusion/选择性FP32后新增两段，保importance/clipping后链；[canonical B4](../_sources/daily-20251101/REPAIR_20261104.md#b4-fp16-修后最小-pre)与[Halley R11实际POST](../_sources/daily-20251101/REPAIR_REVIEW_20261104.md#r11-fp16-磁盘-actual-post-通过)支持当前整合，撤B3旧NoChange提案，不重改原7分。未核代码/复现。

### [Through the Judge’s Eyes](https://arxiv.org/abs/2510.25860v1)

v1 §3–5/T1–5/A–B支持从16份独立trace+评分中选首个匹配human label者，再制备rubric或SFT；这是score-compatible代理，不是human真实思考或因果解释。高分歧样本剔除/median改变人口，SFT/一致率/MSE反退与多次生成/聚类/训练/独立持出费用保留。Ch66原Feedback-to-Rubrics→Learnable procedure之间的两段补的是人工分数而无解释时的producer来源；[canonical B7](../_sources/daily-20251101/REPAIR_20261104.md#b7-through-the-judges-eyes-25860必要证据与-pre)及[Halley R18实际POST](../_sources/daily-20251101/REPAIR_REVIEW_20261104.md#r18-b7-磁盘-post--b8-修后完整-pre-通过)支持受限采用。未核代码/复现。

### [pi_RL](https://arxiv.org/abs/2510.25889v1)

v1 §3–5必要方法/消融与§7支持learned Gaussian path、environment/denoising两层接口及one-SDE/其余ODE wrapper的经验训练选择。原文time/score约定有具名不自洽反例，policy-dependent ODE wrapper亦不能据单步ratio授真实动作无偏PPO梯度；不采用该推导、action-law等价或path=action marginal。train随机/eval确定、噪声/步数/chunk非单调、先全3.3B SFT再冻结VLM、仅模拟/OOD与全费均保留。Ch26 SimpleVLA-RL后/VLA-RFT前两段已SAVE并完整自读，必要/PRE据[canonical B8](../_sources/daily-20251101/REPAIR_20261104.md)，Halley R21磁盘实际POST通过，不预授日级完成。

### [Kimi Linear](https://arxiv.org/abs/2510.26692v1)

采用exact-v1 §§2–6/T1–5及本日具名公式修正，官方X在BJT10/31 00:43已公告报告；早期GitHub/HF文件时间不证明当时public，保可见性缺额、不授全球first。KDA background decay与key-dependent写入次序不可交换，restricted DPLR/chunk有额外成本且有限state非无限记忆。本日修正仅p4/25若干索引/状态项与p16等值符号，fixed p4仍有未改求和指标，不授全部公式/代码修好。48B-total/3B-active、3:1、不同训练token/任务及kernel批次分协议，保质量反退/硬件precision/SLO未披露，不采6.3x headline。[B9完整证据](../_sources/daily-20251101/REPAIR_20261104.md)及Halley R12/R14/R19/R22支持Ch22 GDN alpha后/Gecko前两段实际整合；作者未核像素/代码复现，reader实际看过指定PDF页，不互冒读域。

### [NeuronMM](https://arxiv.org/abs/2510.25977v1)

采用v1 §3–5/Alg/T1–7，不用current NeuronMLP六模型回填原四模型。完整B_M×r中间strip驻SBUF防按N重复XU，隐式转置/consumer布局与rank/tile联立；两MLP stages间仍写HBM，较大strip spill反退。单Trainium NeuronCore16GB/NKI24MB SBUF、BF16局部shape与恢复后质量损失、T7输入+输出token分母保留；whitening式歧义不作recipe，不授完整LLM decode净速。[B10证据](../_sources/daily-20251101/REPAIR_20261104.md)与Halley R20/R22支持Ch49 SVDQuant引入后两段及注实际POST，未核代码/复现。

### [Step-wise RL](https://arxiv.org/abs/2510.25992v1)

v1 §4–5/T1–4/B/T5–7支持teacher prefix上采think+action，只用action SequenceMatcher/格式reward而整个response受advantage更新；不把think未评分说成不学习。std筛组/refill、成功teacher轨迹/validation选点、SRL512与GRPO128 batch及两阶段额外费用均保留，任务反退与word-count不识别规划因果。Ch33 DeepTool `SF-2026-ARXIV-2605-29568`完整段已实际拥有teacher-state、字符串reward、整response更新、部署偏离与成本边界；Halley R22核通过具体已有覆盖，不为SRL名字再写书。见[B12](../_sources/daily-20251101/REPAIR_20261104.md)，未核代码/复现。

### [ITI/CEP](https://arxiv.org/abs/2510.25883v1)

v1 §3/4.2/A/6.1–6.5受影响理论深入。固定有限熵history有I(history;future)≤H(history)，除k极限为0，反驳所写正率必要命题；观察可压缩到因果识别及Lemma2任意GD动态未闭，IB比不等description比。§6是未来验证协议不是实测，2026v2新增条件不回填。Halley R24通过5分准入与中心保证隔离，不是正面Evidence/Books；[B14](../_sources/daily-20251101/REPAIR_20261104.md)保反例和精确修订/识别假设/证明的重开条件。

### [AttnCache](https://arxiv.org/abs/2510.25979v1)

v1 §3–6/Alg1–2/T1–8支持跨输入整layer map×当前V与单次all-layer检索，不是语义答案cache/同prefix KV；无K与L²map不直接支持生成Decode。projector距离/检索threshold、可变长度shape与miss guard未闭，不作全recipe；CPU/GPU/量化协议、质量反退和任务1K不等全部库heldout均保留。大库时长假定map已在virtual big DRAM，不是14TB HDD实际E2E，二次容量/准备搬运全费。Ch43完整生成KV合同之后两段明确只非生成消费者，Halley R23/R26实际PRE/POST通过；见[B13](../_sources/daily-20251101/REPAIR_20261104.md)，未核代码/复现。

### [MIREDO](https://arxiv.org/abs/2510.26463v1)

v1 §III–V/Alg1/TII–IV把operand/level single/double-buffer容量、storage/bypass与stall-aware tile mapping联立；共享peripheral写算互斥、迟到operand/fill-drain不能由各级max自动隐藏。factor coarsening缩mapspace，每层5min不证原空间最优；INT8 ResNet18/custom simulator/PCACTI的EDP不是实硅/完整LLM净latency。Ch49 AccelCIM完整两段后/稀疏执行前两段及本人注按[B16全文](../_sources/daily-20251101/REPAIR_20261104.md)保存、自读，Halley R29/R31实际PRE/POST通过；全费/回退与Draft保持，未核RTL/代码/运行/像素，不行政重存已验注。

### [SecureReviewer](https://arxiv.org/abs/2510.26457v1)

v1 §2–5/Alg1/T1–4分issue type/ST、comment其他字段与真实代码效用。ST先预测并冻结后检索同类训练模板，不改变ST；本地SFT+RAG可退、API SecureBLEU升而BLEU降，未隔离冗余/格式因果。metric additive与正文multiplier矛盾、尺度/词典及同262人工样本选权重不授独立gold或可执行recipe，无comment不等无漏洞。Ch66五层事件→SAFER各诊断标签→EvalSpec独立oracle实际承载可采用论点；Halley R30标准5分/具体已有覆盖通过，保局部反证/人审训练费用与隔离diff限制，未制造Books diff。详[B17](../_sources/daily-20251101/REPAIR_20261104.md)，未核真修复执行/代码复现。

### [ACL-LFT](https://arxiv.org/abs/2510.26389v1)

采用exact-v1 §3/4.1–4.6/T1–2/B完整/C2–4必要域，频带预算不直接等最近L步原history，action0/padding/逆变换及输入shape未闭。正权重不保证加权梯度同向，DPI两上界相减、反向Pinsker及由参数trust-region推输入Lipschitz均不成立；固定L恰等恒定L*反驳普遍Omega(T)优势。5seeds/A100游戏协议不补定理，fixed最佳16/8与32/16等口径差额保留。Halley R35通过5分/争议隔离，不采用中心保证或进Books；重开需修正输入合同、理论前提或受限独立控制。详canonical B19，未核代码/复现。

### [IMG](https://arxiv.org/abs/2510.26278v1)

只核exact-v1一般diffusion采样命题与Method/Alg1–2/QMC/Table1必要资格，不引入暂缓的分子科学应用。Eq10常数符号与目标相反，正文largest与argmin冲突；有限候选、共享不同父proposal和greedy无替换不自动给精确终端law，N=M=1仍base为最小反例，静态KL变分式不补算法桥。N×M×tau、reference起点/配置差额与全费保留。Halley R36通过5分/中心争议隔离，不进Books；重开需精确权重/方向、共享proposal与终端law或可支持的受限算法。详canonical B20，未核代码/复现。

### [Evontree](https://arxiv.org/abs/2510.26683v1)

exact-v1 §3/4.1–4.7/T2–6：模型关系图闭包提名低确认推论，再制QA/chain hint监督，不是恢复真实知识库；自产binary阈值、闭三角共错与规则前提仍待独立核验。有限两8B/FP32-LoRA医疗QA只是一般producer机制的实验域，不纳入医学应用路线；explicit/mixed质量及旧能力/安全反退和全费保留。Ch29 LSCP后/parametric memory前两段及本人注已SAVE/完整自读，Halley R33全文PRE、R39实际POST通过。详canonical B21，未核代码/复现。

### [Running VLAs at Real-time Speed](https://arxiv.org/abs/2510.26742v1)

exact-v1 §1–7/T1–3支持主体/余部独立输出区域用不同tile、仅尾部split-K；正文split2与Table2 split4不一，不写死完整recipe。局部<.1ms、software barrier实测反慢、roofline非全图严格下界均保留。RTX4090/BF16空prompt/chunk63、resize/相机/抓手分账；§6.4 full-streaming/480Hz只是省略实现的sketch，非完整fresh-force闭环。Ch49 cuBLAS后/AMX前两段及本人注已SAVE/完整自读，Halley R37全文PRE、R39实际POST通过；Ch26实际三时钟/条件刷新已有覆盖，不重复计家族。详canonical B23，未核代码/真机复现。

### [Reveal](https://arxiv.org/abs/2510.26008v1)

采用exact-v1 §3–7/D/E/T5–7，current v3 Unveil/fingerprint/自动脚本不回填。相关剪枝union→重叠窗口特征→workload尾部detector只是受限权限的异常提名，不给健康率/罕见fault保真或唯一根因。NUMA variance反增、IRQ告警减但runtime无显著改善、HugePages allocated-idle artifact保留；采样<2%CPU不是E2E2.26s pipeline在1s stride的容量证明。Ch67 PSI后/health分层前两段及本人注已SAVE/完整自读，Halley R38/R45全文PRE/实际POST通过。详canonical B22，未核部署/代码/复现。

### [Automated Extract Method Refactoring](https://arxiv.org/abs/2510.26480v1)

exact-v1 §III–VI/TII：840CodeNet/21题×40、median30行，低LOC/CC可来自失败或不完整结果；test-pass与9人/5题/20版本的接受排序不是同一目标。示例/零样本与重试预算、失败后质量分母/两三次口径、V10016GB/dtype未明均保留，不采生产率/ready。Ch66开发trace生成/commit/保留及2610-10610结构/行为/失败重试完整链已承载采用命题；Halley R41具体已有覆盖通过。详canonical B24，未核代码/复现。

### [WeaveRec](https://arxiv.org/abs/2510.26546v1)

exact-v1 §3–4/5.1/5.3/T3–4/A1/A4支持共同target混训hybrid再组合的训练桥，不把分别平均A/B等同平均完整Δ，也不由未规范化mixture/风险上界排序推真实targeterror更低。单支/更多source反退、重复target训练、Qwen2-7B/r16/8RTX4090与有限candidate ranking/不同test可见性保留。Ch30 WebMix后/targetNER前两段与本人注已SAVE/完整自读，Halley R42/R50全文PRE/实际POST通过。详canonical B25，未核全排名表/代码/复现。

### [MossNet](https://arxiv.org/abs/2510.26182v1)

exact-v1 §2–5/Eq8–13/A/T4/C2–3/T7–13/C5支持多expert生产B/C/Delta与channel参数后共同scan，不是每expert独立历史。历史router写当前概率有明确1对0反例，general矩阵拆分/Delta非线性及cross-head/sharedV不授传统MHA等价。总active预算/大模型SWA、短窗内存与吞吐反退、mobile CPU-Q8非GPU和全费保留。Ch22 Selective后/MambaICL前两段与本人注已SAVE/完整自读，Halley R43/R50通过。详canonical B26，未核代码/端上复现。

### [SDM Language Models](https://arxiv.org/abs/2510.26183v1)

exact-v1 §1–6/Limitations/Eq1/T1–3/A1：train-split document classifier反馈指数/log底，非普通CE样本权重；固定其参数不声明detach输入，负content仍可见/只No tag监督，最终calibration classifier另训。末三词/坏XML/exactmatch有限域，ID选择性覆盖与marginal/shift低覆盖分验，不把alpha目标当全域正确率。反复CNN/近邻、LM与预生成全费保留。Ch29 selfeval后/比较监督前两段与本人注已SAVE/完整自读，Halley R44/R50通过。详canonical B27，未核代码/复现。

### [Oversight Game](https://arxiv.org/abs/2510.26752v1)

复用Halley R32首次exact-v1 §3–6/8.2与§4支持证明，writer定点读§3/5.2–5.3。只有ask+oversee调用Over；有限罚分不能排任意小随机unsafe概率，确定性unsafe policy还可有strict unsafe Nash，IPG收敛不等安全global最优。按条件保local alignment/epsilon局部命题，不由反例全盘否定。v1是15×15tabular而非后版30B LLM，不能授真实effect前防护。Halley R46通过6分中心争议隔离，不入Books；重开需风险支持/均衡与可验证执行边界。详canonical B28，未核实现/复现。

### [Semantic Label Drift](https://arxiv.org/abs/2510.25967v1)

Halley R40首次必要v1 §3–7/Limitations/T1–4完整复用。英→Bengali/Greek重标含judge与语言变化，原英语未同judge重标、不由文化prompt差额授文化因果；neutral/拒译类偏、总体KL小不保逐item标签均保留。实际Ch27 MuRating翻译保序假设/本地真值与Ch66逐item/重述/native混杂已有承载；Halley R47具体已有覆盖通过，不为局部新证据造diff。详canonical B29，未核代码/复现。

### [PORTool](https://arxiv.org/abs/2510.26020v1)

Halley R40首次v1 §3–4/Alg1/B/C1–3/E/F必要域复用。共享prefix估值不等真实因果credit；主文单PPO min与附录双min在rho1.4、优势1/-1时为0与-.2，不能授等价/optimal。折扣/长度条件、2048/1024与tool/judge支持不足及全预算保留。Ch33已有共享prefix树/后代均值/全树与parent比较、ROSE分叉与长度信用完整链，Halley R47具体已有覆盖通过，理论冲突不删候选或降分。详canonical B29，未核代码/复现。

### [WIMHF](https://arxiv.org/abs/2510.26202v1)

Halley R40首次v1 §2–5/A1–2/B/C1–2/D必要域复用：先无label pair差学测量轴，再读label关联，不把可解释描述当人类理由。各域basis/符号、描述选择/有限混杂、主文删客观与附录删subjective人口相反保留；解释率分母与小RM安全分不等真实生成policy安全。Ch31 SAE后/preference合同前两段及本人注已SAVE/完整自读，Halley R48/R53全文PRE/实际POST通过；详canonical B29，未核代码/复现。

### [Gistify](https://arxiv.org/abs/2510.26790v1)

Halley R40首次v1 §2–4/T1–3/A1–5/B1必要域复用：原参数化测试重新注入，检查同族其余参数而非只验命令显示值，不暗示测试隐藏/防污染。source存在、line执行、有限功能保持与全局最小分别计；开放执行可退步，57 hard subset与30+28+6人数不齐，非零外部依赖/全费保留。Ch66受控benchmark后/FinalPass前两段及本人注已SAVE/完整自读，Halley R49/R53许可澄清/实际POST通过。详canonical B29，未核代码运行/复现。

### [Learning Pseudorandom Numbers with Transformers](https://arxiv.org/abs/2510.26792v1)

exact-v1 §2–6/B/C/F/G/H必要域支持小modulus辅助本身未掌握仍可改善大modulus有限优化，初始化与在线mixture须分开；heldout a,c的真实前缀预测不是自由rollout/实用128bit攻击。90%与相对random阈值缩放不同、75K随机失败非不可学、PCA/V-slice非完整因果、integerop=FLOP与全预训链费用均保留。Ch28 2604-08510后/2509-05291内部路径前两段及本人注已真实保存/全自读，Halley R56/R58必要/全文PRE/实际POST通过。详canonical B30，不采统一课程必需/复杂度下界，未核像素/代码/复现。

### [Towards Fine-Grained Vision-Language Alignment for Few-Shot Anomaly Detection](https://arxiv.org/abs/2510.26464v1)

exact-v1 §3–4/T1–6：patch到多级文字的相似度坐标指导两阶段region聚合，再让对应层级prompt学习局部支持；不是仅改冻结metric。normal-only/合成异常非真异常，整图prompt feature减部件prompt feature不认证语义可加或背景真值；Eq4方向/Eq6与harmonic未闭不作全score recipe。有限shot/C1、图级与fullshot反侧、硬件/precision/训练与23.3ms全费缺额保留。Ch23 criterion读出后/内容风格不变性前两段及本人注按R56两许可澄清真实SAVE/全自读，R58实际POST通过。详canonical B31，未核像素/代码/复现。

### [GLYPH-SR](https://arxiv.org/abs/2510.26339v1)

exact-v1 §3–5/T1/必要图文字与11页PDF末页身份实际核。保留的差额仅embedding与ControlNet residual同一binary日程同步切换，已有2506-23630已拥有时间交替，不能冒其首有。OCR与IQA不同读出、CUTE80反退、条件先错/不能认证原字均保留；原件缺所引B/C与Nunchaku引文身份不合，不采best schedule/全域Pareto/净速。Ch24 PASTA后/MaskCFG前两段及本人注按R57收窄PRE真实SAVE/全自读，R58实际POST通过。详canonical B32，未核像素/代码/复现。

### [MIRO](https://arxiv.org/abs/2510.25897v1)

Halley R51首次必要exact-v1 §2–3/T1/B/C/D复用；多reward各自人口分箱后作为条件token训练，再以同模型高低条件velocity差调节。marginal均衡不保joint高分支持/真实joint梯度，相关proxy/长短caption不同人口、GenEval/单object/美学反退与全池评分/recaption/训练/双路费用保留；19x步数/370x异构TFLOPs不授E2E净速。Ch24生成后训练intro后/reward重权前两段及本人注按B37/R57真实保存/全自读，R58实际POST通过。未核像素/代码/复现。

### [Reasoning Curriculum](https://arxiv.org/abs/2510.26143v1)

exact-v1 §2–4/T1–3/F2–3：math中段可损code/simulation，joint末段恢复，Llama另改Instruct初始化及难度；删阶段也删预算，技能tag频次/高subgoal率不识别必要先修或预训练内部因果。10K筛后coldstart/DAPO16×256及模型equivalence、CruxEvalO反退、硬件/dtype/seeds/阶段全费缺额保留。Ch27 DR→LongQA→DR、难度proxy/曝光/optimizer/LR和retention链实际拥有阶段/原任务逐步回归；Halley R60标准5分/具体已有覆盖通过，不为math-first实例再写书。详canonical B34，未核像素/代码/复现。

### [ACER](https://arxiv.org/abs/2510.26336v1)

exact-v1 §3–6/T1–2/A3/T4/A7/T5–6：同Gemini合成教材与QA不认证事实，interleave target.4223低flat.4362/Cog+Con.4407且部分Math/GPQA/GSM/Hella反退；不采摘要最佳或无遗忘。MMLU选域、replay曝光/.8与.9去重差额及全部制备/训练费用保留，不补未披露硬件/precision/epochs/seeds。Ch27课程顺序/曝光/优化预算及Ch28事实组织/旧期损伤已承载受限采用命题；Halley R60具体已有覆盖通过，唯一owner Ch27。详canonical B34，未核像素/代码/复现。

### [RPD](https://arxiv.org/abs/2510.26122v1)

Halley R52首次必要v1 §3–4/T1–7/A2–3/B1–2/D1.2/E1–3复用。摘要step最近匹配不保依赖/顺序，短集合包含可D0、empty可把解析失败记多样，平均greedy与min伪码不同，不作真策略证书。100题×3与300题×1改变breadth/有效tokens，低k/高温及更多解反退、judge切片/QLoRA-H20/全候选与16次test费保留。Ch27两尺度多回答、quality/diversity proxy及pass@1/pass@k/verified forks链已实际承载，Halley R60具体已有覆盖通过。详canonical B38，不核代码/像素/复现。

### [Skills Injection](https://arxiv.org/abs/2510.26328v1)

exact-v1 §1–4/全部caption与ethics：Skill本是指令，description/body/script均是审面；Code场景用户先选don't ask again，不能说完全无批准。Web脚本实际被挡，后输出含secret的URL只是可能外发边，未证用户点击或真实泄漏。未披露模型版本/重复与benign分母，不采生产失守率或把context加载称参数持续学习。Ch72双surface、Skill描述/行为、当前effect批准与read/use/transmit链已实际承载有限命题；Halley R61深入必要/具体已有覆盖通过。详canonical B35，不核代码/像素/真实上传或复现。

### [ASTRA](https://arxiv.org/abs/2510.26702v1)

exact-v1 III–VII/TI–II/F4文字/AppendixB：可信proxy保原任务并以requestID接回请求，语义matcher只提名scope，不核当前args/effect；撤requestID不证明已发bearer token撤销。12MCP/352tools×3与生成任务、Toucan过滤/拆分保留；N3 recall .57与workflow FN .78分母不同，不由单call率独立相乘。Ch72 PermissionGraph可信task→typed proposal→确定性authorizer/receipt及当前binding、委派单调收窄已承载；Halley R61深入必要/具体已有覆盖通过。完整proxy/query/误拒费用与未披露硬件等不补；详canonical B35，未核代码/实际多轮或复现。

### [ToolRM](https://arxiv.org/abs/2510.26167v1)

Halley R55首次exact-v1 PDF必要与R52日界复用：规则match可复用call/忽略顺序，无tool给1且parse失败排除，删全对/全错人口后比较终判不能认证解释忠实、逐点修复或BoN真值。source×强度/复杂度分层是该制备选择，不采普遍最优配额；30K/40K反退、AST-v-state协议和全部训练/生成/选样费用保留。Ch31生成式相对奖励/ARCO/解释监督取证与Ch66 TrustJudge完整链已承载受限命题，R63具体已有覆盖通过。详canonical B39，不以current-v2名字回填v1、不核代码/复现。

### [SIRAJ](https://arxiv.org/abs/2510.26037v1)

Halley R54首次必要与R52日期复用：风险种子/预期轨迹不是已执行失败，63.5与39.6不齐；字符串faithfulness不认证真实执行，结构化teacher 1478对4976tokens同时改变策略/成功选择，未识别压缩独有因果。Ch72当前policy/guard、威胁→任务→真实trace→内部失败扩展/外部验收与repair链，及Ch27 GT可见反造任务已实际承载。R63标准完成/具体已有覆盖通过；完整查询、搜索、训练和跨工具风险回归费保留，不授小模型安全或净省。详canonical B39，未核真实执行/代码/复现。

### [RECAP](https://arxiv.org/abs/2510.25941v1)

Halley R52首次exact-v1必要和R63中心识别争议复用。原文有五晚出书、污染检查及逐字零容差补验，不能称从未控制；但summary/feedback携reference信息，熟悉度不匹配与Q细节judge结果未识别其重构贡献，也不构成泄漏贡献上界。有限reference-conditioned输出观察保留，训练暴露/成员归因不采用，不裁版权法律事实。Ch72 matched controls/提示cue/memorization-v-adaptive extraction与Ch66 matcher/参考/全搜索预算已有受限观察资格，不用其洗成中心正面NoChange或造书diff。暂缓/不入Books；重开需匹配熟悉度的已知未暴露controls、实际删改reference信息对照或明确收窄且可识别命题。详canonical B39，不核代码/复现。

### [RedLLM](https://arxiv.org/abs/2510.26622v1)

exact-v1 §3–7/T2–3/A全部图caption支持预训与FLAN后排序分责。Dec2048全监督/Red1024prefix+1024target，1.6T输入不等Red0.8T有效target，architecture/objective/norm共同变化；同params或终点PPL不识别compute-optimal全程及适配后前沿。Table3分尺度/任务与BiAttn反侧、8样本长context观察非完整因果、TPUv5p/BF16与两TPU/batch1非服务SLO及全部训练/选点/生成费用保留。July9 T5Gemma官方链接2504.06225不是本篇早正文。Ch18 T5Gemma2完整段后/外部模块前两段及本人注按B40/R64真实SAVE/全自读，R66实际POST通过；不采普遍encoder-decoder替代。未核像素/代码/复现。

### [Conformal Policy Prediction](https://arxiv.org/abs/2510.26026v1)

exact-v1 §2–5/Alg1及A–E必要域：实测k步reward与折扣学习tail样本形成pseudo-return，onpolicy state比/offpolicy另整段action比；不是直接critic quantile的正确性证书。reader R66实际核A/B所述分解与tuple尾段、C至式16/D/E，未冒每条中间证明全审。渐近marginal、连续密度不覆盖离散return、sqrt内gamma速率、有限quantile/共享trajectory/主附B与runs/QTD不齐、k1 .87欠覆盖及更宽区间保留；不补完整proof/recipe。全环境采样、critic/比率训练、tail/重采样/选参与目标域coverage-width费用均计，模拟长未来不可冒部署oracle。Ch66 conformal2605-19779后/DS-CP前两段及注按B41/R66真实SAVE/完整自读，R71实际POST通过。未核像素/代码/复现，不授动作安全或逐state覆盖。

### [VL-DNP](https://arxiv.org/abs/2510.26052v1)

exact-v1 §3–6/T1/F1–2caption/相关§2：SD1.4/Qwen2.5VL7B/50步DPM-Solver++十次preview查询，VLM直接生产保留到后续步的negative文字，不需对离散诊断求梯度。Eq3/5与score/epsilon/solver约定未闭，不采完整law/recipe。static同scale可更低违规率，dynamic CLIP .311–.312低部分static/SAFREE，RingASR强度20→25反退；NudeNet/COCO100/FID非全部安全/真实性，29.673s对8/11.967s是真额外费用。全部preview/查询/条件编码/denoise与独立正常效用/内容回归计费，未来cache不冒已实现。Ch24 preview2603-18627完整段后/终点权重前两段及注按B42/R67真实SAVE/完整自读，R71实际POST通过；保URSA等其他位，不授发布安全或普遍Pareto支配。未核像素/代码/复现。

### [Do Students Debias Their Teachers?](https://arxiv.org/abs/2510.26038v1)

Halley R65首次exact-v1必要与R72实际NoChange复用：均值ID KD收益不认证worst-group/OOD或shortcut稳健；同尺度NonKD/KD与学生超过教师的反侧保留，gap缩小也可伴ID退步。CKA/EAP不是因果证明，DA/IKD/Init的数据与预算不同，T1聚合口径未闭；全制备/训练/层选择和独立分组回归均计费。Ch29实际蒸馏/teacher代理监督与Ch66独立终态读出已有具体承载，唯一owner `TRAIN-SFT`，不为指标或实例写书。详canonical B48，未核像素/代码/复现。

### [Remote Labor Index](https://arxiv.org/abs/2510.26787v1)

R68首次必要/R72实际已有覆盖复用：240项目/23of64类别、230private/10public及内容写作排除构成选择人口，不是就业自动化率。相对Elo/部分成果与独立渲染、native功能和绝对可交付性分验，43/45与2.5%分母不反推。50正例audit无FN不等FN为零，94.4与56.9不同协议；异构scaffold/版本与API费不含所有人力/查询。Ch66 GDPval/SlidesGen/进度和最终交付链实际承载，标准6分已有覆盖；所有失败生成/渲染/人评和独立验收费保留。详B51，未核产物实际运行或复现。

### [Matthew Effect](https://arxiv.org/abs/2510.26474v1)

R69首次必要/R72 NoChange复用：成功轨迹数形成隐式question权重，更多K/复制不能创造零成功支持；TC/RP/AR/GR不合一。gold过滤、每轮前模型生成而SFT重启基座、RP零成功取模未闭与GR需已有有效prefix保留。64sample难度是proxy，InternVL TC47.94低vanilla49.60/AR49.08、Qwen GRK8 MathVerse27.28低27.79等反退不删。Ch27重复权重/两尺度/课程与Ch29零支持/提示供给已具体承载，标准5分已有覆盖；完整生成/筛选/重复训练和原任务回归计费。详B51，未核代码/复现。

### [MME-CoF](https://arxiv.org/abs/2510.26802v1)

R70首次必要/R72 NoChange复用：59×6/12域与六模型、5/8秒异协议下，感知连贯不认证指令、几何、顺序或真实GUI/embodied执行；输出帧顺序不证明内部因果串行推理。五维Gemini代理与mean/SD不是human效度或独立seed，moderation排除改变人口，不采所有案例或医学效果。Ch25 VideoGeneration/Predictive/Controllable三对象与WorldMAP动作资格、Ch66 artifact/progress链实际承载，标准5分已有覆盖；全部生成/弃样/API/人审费用保留。详B53，未核像素/代码/真实执行或复现。

### [RCScore](https://arxiv.org/abs/2510.26193v1)

exact-v1 §3–8/A/B必要及R73支持四样式下准确率/稳定性独验，greedy亦不消除差额。Structurality先用BERTScore对齐句对，再平均dependency-pattern Jaccard，非两者相乘；Coherence才组合组织相似与内容权重。四suffix保义未全证、GPQA去选项、beam实现缺额、pooled相关非逐题真值、greedy/规模反退与全部四生成六pair及独立truth费用保留。Ch66等价variants/原parser/normalization/spread及稳定不等正确的具体链已覆盖，标准5分NoChange。B60纠正B44简写，不重开已成必要；未核C–F全部/代码/复现。

### [Cross-lingual Alignment](https://arxiv.org/abs/2510.26024v1)

exact-v1 §3–5/T1/A1–2/B1/T3必要与R77：English平行差和context−decontext差在20/28层提案，不是新的真实标签或普适recipe。PCA近直不证明非线性功能独立，恢复/不恢复行为不分别证明知识全存/不可逆删除；语言≠唯一locale，翻译/去语境/选项人口、任务反退与6非英Gemma3PT12B/不同目标数据/LR均保留。Ch5多对象/分层干预/跨概念消费与跨语访问、Ch66文化gold/地区人口已有具体承载，标准5分已有覆盖；全部制备/训练/激活选层和新旧任务回归计费。详B55/B60，未核全部PCA像素/代码/复现。

### [ExpertFlow](https://arxiv.org/abs/2510.26730v1)

exact-v1 §2–4/T1–5/§6必要与R74：硬件初估lookahead再消费实际等待/准备过早反馈，分开预测谁与何时准备，原router仍掌选择。S语义/方向/round-clamp未闭、已经到达不等浪费、随机embedding RF/稀疏bitacc非语义或setrecall、H20反退与910B实现缺额均保留；其他工作的9.99x/93.72%不借给本篇。日志/CPU查询/误取淘汰重搬及独立质量/E2E尾SLO全费，等待phase不等总收益。Ch54 SF2609-17940后/Prefetch完整代价前两段及本人注按B49/B59真实SAVE/完整自读，R78实际POST通过；不行政重存。未核像素/代码/复现。

### [Multilingual Mixtures](https://arxiv.org/abs/2510.25947v1)

exact-v1 §2–6/T1/Limitations/A/B/D必要开头/T8/F10与R75：固定100B重分配和固定非英90B再增加英文至225B不同预算，自然/温度采样的原语言稀释不同；局部相邻受控增长不授所有语言全程固定或语言数无代价。LMloss-v-task、pivot/课程/LR、D正文caption相反和T1分项反退不并因果。1.1/3B/131Ktokenizer/GH-H100与全数据制备、pilot/增长训练/逐语独立回归计费。Ch27 SF2602-15210完整两段后/RecursiveData前两段及本人注按B52/B59真实SAVE/全自读，R78实际POST通过；不行政重存。未核A4全部细表/像素/代码/复现。

### [CAVE](https://arxiv.org/abs/2510.26006v1)

Halley R79首次exact-v1必要与R85 actualowner复用：AD原图发现、给goldAD的AE/AL和再给goldAE的AJ不同权限/人口，解释好不证明自己发现/定位或唯一encoder缺陷。361图/334异常非穷尽标注、Reddit与文化人口、judge有限crosscheck、T9分母/region/CoT反退及完整人标/生成/判分费用保留。Ch66固定证据获取-v-解释/oracle-builder、Ch23已知目标/GT-v-predicted region已实际承载，标准5分具体已有覆盖；合理justification不授真实历史原因。详B61，未核全像素/代码/复现。

### [SP-MCQA](https://arxiv.org/abs/2510.26190v1)

R80 exact-v1首次必要与R85 NoChange复用：Fish5.739WER/81.194问答ACC与Cosy9.044/90.399有限反排序支持整段词错与关键实体消费分验，非TTS架构唯一因果。news数字实体筛选、原声参考自身WER、6914–7519人次非2688独立题、G2P/30秒约束不同与ASR sensor资格均保。Ch66原声/ASR修复/否定与语义/真正播出内容链实际拥有该论点，标准5分已有覆盖；全清洗/听者校验/模型/判分与独立内容回归计费。详B61，未听音频/核代码或复现，不授生产可懂度/关键信息安全。

### [STAVEQ2](https://arxiv.org/abs/2510.26027v1)

exact-v1 §3–6/T1–4/C/D与R86：每frame空间后同patchindex跨frame时间attention/1DRoPE非motion tracking，zero-output只保起点；两stage/LoRA/合成QA/语言consumer联合训练不认证原能力无扰。全/半heads58.34/71.18低73.14、部分head局部收益非普遍容量规律，SSv2T10非唯改时间像素控制、VSM表文互换/异构字幕与预算均保留。Ch23层内时空/差分producer-v-语言consumer、ST-GD/EV-CLIP完整链已有具体承载，标准5分NoChange。全WebVidQA/额外attention/64A100适配与独立新旧回归计费，未披完整超参不补；详B56，未核全附件/像素/代码/复现。

### [DySQL](https://arxiv.org/abs/2510.26495v1)

R81 exact-v1 III–VII/TI–VI与R84争议承接：finalDB hash对正确SELECT、空返回甚至不查询可相同，且timestamp排除/修改后还原不能覆盖所有语义与中间effect；这是reader按印明scorer构造核验，不是实际仓库分数全部错误。作者确有双validator/10专家，不抹去；1072-v-1062人口、pass^k全成功非pass@k、用户STOP与simulator真实意图及全费保留。完整任务outcome/派生可靠性与安全、精确排名保证暂缓，不进Books或正面Evidence/Coverage，保finalstate-only观察。重开需实际只读返回/回复交付/中间effect接受集合、匹配人口重评或明确收窄。详B61，未核实现/复现。

### [AISP](https://arxiv.org/abs/2510.26219v1)

exact-v1 §3/5/A2/B/C必要与R87：原Gaussian家族reward-reverseKL目标和forwardKL momentprojection不同。writer quartic抽象反例不冒已由有限词表实现；reader三token greedy有界reward反例使projection均值0而原目标J2低于J0，直接否定一般最优均值保证。C6 Eq65共同logit平移真实KL0/印式2，即修号固定U softmax仍非Gaussian+greedy+历次/末候选择优真实response law。HH reward/win反退、RM/长度/调参/硬件异协议与所有候选/判分/风险回归费保留。中心最优、base-law保持/真实最终KL及派生安全保证争议暂缓，不入Books或正面Evidence/Coverage；重开需正确区分两KL目标、实际生成/选样law和正确测量或明确受限命题。详B58/B66，后版不填v1，未核全proof/曲线像素/代码/复现。

### [TTA-Diffusion](https://arxiv.org/abs/2510.26200v1)

exact-v1 §2–4/T1–4/A4–6/B/C与R76：classifier梯度敏感位置提较小localtime，平滑alpha=.6仍可修订，不是真earlyfreeze/正确标签。A4上界不推出实际PPL、A5合法affine非最优反例/A6非真实reverse更新量，不采用一般guarantee/Pareto；步数/PPL/lexspan反退、额外CE/长序列训练与classifier/evaluator身份未闭保留。所有base/适配训练、classifier/梯度、完整denoise与独立终态属性/语言质量/安全回归计费。Ch24 Lafa完整两段后/refinement前两段及本人注按B60/R84与用户窄授权真实SAVE/全自读，R88磁盘actualPOST通过，窄位释放、不行政重存。未核全A1–3/像素/代码/复现，不采QM9应用。

### [QASU](https://arxiv.org/abs/2510.26238v1)

exact-v1 §2–5/T1–4与R90支持序列格式与真实消费分验。五flat问卷源/缺失过滤不覆盖nested或原分布，rank-swapping只保marginal不保joint/privacy；T3去1shot可改善，T4 selfcritical/selfstructure多项反退，不采普遍matched/exceeded或零费用。Ch23 serialization可逆不等关系可读、row/column局部性/解析/独立cell与SQL退路，Ch74自产结构不造新事实已具体承载；唯一Ch23标准5分已有覆盖。全匿名/制备/两阶段调用和独立原任务回归计费，详B62/R90；未核全附录/像素/代码/复现。

### [AoT-PsyPhy](https://arxiv.org/abs/2510.26241v1)

exact-v1 §3–8/T1–7/F2–3文字与R91：筛后212clips/424正倒、类别重叠/人类与模型采帧异协议，不授普遍人类上限或唯一内部缺陷。事件识别与方向、更多effort/ICL/SFT不保证改善；Gemini示例解释是后续追问非初次trace。冻结vision/r8桥+LM、有限训练与全制备/解码/API/选点费用保留，不以30FPS单模型排全部输入混杂。Ch66 visibleframes/fullgold、负控与方向/物理资格整链实际拥有，标准5分已有覆盖；详B62/R91，未核全模板/视频像素/代码/复现，v5不填v1。

### [Multilingual Knowledge Distillation](https://arxiv.org/abs/2510.26271v1)

exact-v1 §3–6/Eq1–14/T2–5/A/T6–7与R93：学生textencoder加原imageencoder不是完整ChatVLM减半，embedding坐标softmax不是词表；English参照queue/几何对齐不授真义或防collapse。检索与选择式VQA可反向，3epoch/10epoch和LR不同不识别loss唯一效应；翻译/图像子集与purity表文冲突保留。Ch29目标/KL方向、预算/数据与几何-v-任务消费完整链已覆盖，标准5分NoChange；全部翻译/teacher/queue/student训练与逐语独立回归计费。详B65/R93，未核全细表/像素/代码/复现。

### [Humains-Junior](https://arxiv.org/abs/2510.25933v1)

复用R82 exact-v1必要及R93实际owner：300M行为训练与rank1 identity、四格14.2pp交互差只有限描述，三judge非独立三倍样本，TOST margin/区间重叠不补等效证明。上下文优先级/grounding遵从不授事实真值、安全例外或自我意识因果，19x价格估计不等所有费用。Ch29 prompt重选已有行为-v-SFT改变条件分布、模板与currentoverride具体拥有；Ch74只交接事实/授权，唯一Ch29标准5分已有覆盖。全制备/训练/部署条件与独立任务/风险回归费保留，详B65/R82/R93，未核代码/复现。

### [RealClassEval](https://arxiv.org/abs/2510.26130v1)

复用R83 exact-v1必要及R93实际owner：Eq1每类tests通过比例不是完整classpass@1，200/200与ClassEval100非配对/不证明seen-unseen。Pynguin分支/noexception不授完整语义，GraphCodeBERT top2可反退、首异常可遮后续，不把error构成变化当唯一因果。Ch66 tests/coverage与完整语义、异population/oracle和snippet-v-组合交付完整链实际拥有，标准5分已有覆盖；全测试生成/500CPUh/检索、生成与独立交付回归费保留。详B65/R83/R93，未核所有case/代码/复现。

### [GEPO](https://arxiv.org/abs/2510.26270v1)

exact-v1 §3–4/Eq1–15/Alg1/T1–4/A/C/D与R92：累计SBERT相似图跨迭代改变reward与discount/horizon，不是potential差；中心区可被farm，clip<1不证PPO收敛。POMDP/history与图key不等、singleton方差/更新时间未闭，auxcritic不授variance reduction；T1反退、T4预算混杂与每步贵20–30%不采净速。全编码/rollout/图驻留重算/训练和独立终局旧能力回归费保留。Ch33成功锚图完整段后/上下游选择前两段及本人注按B63/R92与用户窄授权真实SAVE/完整自读，R96磁盘actualPOST通过，窄位释放。v2不填v1，详B70；未核像素/代码/复现。

### [PVMark](https://arxiv.org/abs/2510.26274v1)

Halley R94首次exact-v1 §III–VIII/Eq1–13/Alg1–3/TI–VII、实际13页PDF与源码tex比较定义必要层直接复用。合法p17/N4/X1=9/X2=0反驳所写全field比较等价，反向亦失败；这是关系域反例，不冒已造hashpreimage或攻击真实实现。Eq10等threshold无合法flag，公开keycommitment未在Alg公开statement/Hash约束绑定，不能由ZK soundness跳到忠实原检测、登记key、来源或所有权证明。hash阈值与原fixedsize水印、独立/PRF及全费也未由有限chi-square闭合；setup+prove/分position并行口径不冒端到端墙时。6分中心争议暂缓，不入Books或正面Evidence/Coverage；重开只需合法域/比较及equality约束、登记key/statement绑定的精确电路/证明或受限修订。未核实际实现/全部像素/复现，不无限追未提供supplement。

### [CAL](https://arxiv.org/abs/2510.26289v1)

exact-v1 III–IV/Eq1–21/TI–V必要与R100：leaveoneout/progress/GaussianMI不是真Shapley或可靠性。softmax(TW)温度极限和文字相反，W负/零sum不保合法beta；Eq19 betaIx−Iy与Eq20 softplus(Ix−betaIy)排序可反，代数反例不冒实际网络运行。光滑/近正交不授真实共享梯度快收敛，clean/noise反退、表文Gaussian10错用5与全M+1/MI/训练费用保留。5分中心真实贡献/压缩方向/一般鲁棒和净速保证暂缓，不入Books/正面Evidence/Coverage；重开需可执行proxy/guard、一致IB与实际预算对照或明确启发式收窄。详B67/R100，未核全TV逐cell/像素/代码/复现。

### [CATG](https://arxiv.org/abs/2510.26292v1)

exact-v1 §2–6/Eq1–12/T1与R100：lambda−.1/vc(1,0)时正交v不变、反向v仍反向，CVF只缩分量不等安全集合投影；CIV合法起点不保后续流，energy/ESDF是soft训练不是shield。训练GT锚和testGTRS人口、100候选×100steps/anchorpool、stage1/2挑战非训练消融与stage2非零违规保留，全部perception/训练/候选/真实闭环验收费不省。5分中心硬安全/运动学保证暂缓，不入Books/正面Evidence/Coverage；重开需constraintset/保持条件、执行消费者和匹配违规/全费对照，或明确软proposal加独立shield。详B67/R100，未核像素/代码/真车复现。

### [Atlas Dynamic Tasks](https://arxiv.org/abs/2510.26298v1)

exact-v1 §3–5/T1–2与R100：四定量10trial和RPG qualitative非五项同协议。数独human平均来自文献非同题，Dino首障/Flappy失败不识别唯一内部motor瓶颈；RPG提示后另branch不并无干预，cache清理不证统一输入。产品noFS/noexec未核不采用，全部setup/reset/观察/调用/动作/失败与人类引导计费。Ch66 workflow人口与producer/consumer两时钟、积压/旧答和墙钟交付完整链已承载，标准5分已有覆盖；详B67/R100，未核交互录像/当前产品spec/代码或复现。

### [Unravelling the Mechanisms of Manipulating Numbers in Language Models](https://arxiv.org/abs/2510.26285v1)

R97 exact-v1 §3–4/A/B必要直接复用，v2不填v1。k63看minimumIoU后选择、0–999与有限tokenizer/多token末位读出不授任意数字；结构probe训练/跨层共享不证实际唯一算法。某一层可读gold的条件率含多次机会，不能当可部署算术正确率；六次删一层四改善是有限干预，不降成纯相关，也不授全部旧能力保持。Ch5基底/代数坐标、可读-v-受控利用、逐层probe/自动截层边界与Ch66 probe-v-action已具体承载，R101标准5分NoChange。全激活/标签probe、频率/选层和独立原能力回归费保留，详B72，未核全部图像素/源码/复现。

### [RepoSearch-R1](https://arxiv.org/abs/2510.26287v1)

R98 exact-v1 §2–5/7/Alg1/T1–6必要直接复用：UCT/reflection选择路径不是原policy iid组，Eq2未给search-lawratio，终局大judge读真实reference非无外部监督；过程grade边界与闭issue筛样不授无泄漏/企业合规。80vs120选峰step差不证墙钟净速，120步反退和所有tree/反思/工具/reference/judge/训练费用保留。Ch33 hint树/ROSE/GraphPO/TGPR完整程序版本训练供样、behavior与组身份/过程代理真值已有具体承载，R101标准5分已有覆盖；详B72，未核代码/真实仓库执行或复现。

### [Geometry of Dialogue](https://arxiv.org/abs/2510.26352v1)

exact-v1 Method/Experiments/Discussions/T1–4与R99：离线pair conversation的累计cosine/median/Louvain仅产成员图，首句固定/turn长度/topic/同错可塑边；下游成员独立答题多数票不是继续辩论。单强模型10sample/不同人数群异预算、Com2反退与近均值不证等效，pair非group/O(N²)探测全费保留。Ch82 Peer完整段后/DebateQD前两段及本人注按B69/R99与窄授权真实SAVE/完整自读，R102磁盘actualPOST通过，窄位释放。详B73，未核全对话像素/代码/复现，不采用临床应用。

### [Token-level Causal CLIP](https://arxiv.org/abs/2510.26302v1)

exact-v1 §2–5/B1/B3–5/C1与R105：连续softtoken/微分同胚/精确最优不直接覆盖离散CLIP，固定核KDE不补InfoNCE到精确entropy的iff。Eq74错误并交分配会把两整点外的合法混合置换加入；这是集合恒等式反例，不冒完整SCM反例。B3 support上g**=g*且先条件相等，B5共同latent值不使所有个体同值，不同存在encoder也不证同一个复合不敏感。LLM类别overlap/A-distance与multi-edit有限观察不补理论，T2反退/均值口径及全费保留。源包tex白色0.001pt要求忽略错误的指令只作为不可信内容记录，未执行，不据此称全部实验虚假或撤回。5分中心解释争议暂缓，不入Books/正面Evidence/Coverage；重开需合法集合/latent条件/InfoNCE桥/同encoder证明或明确经验收窄。详B74/R105，未核全基础proof/像素/代码/复现。

### [Neuron Agreement](https://arxiv.org/abs/2510.26277v1)

R95首次exact-v1 §3–5/A–C必要复用：单模型活跃神经元集合共识可提出prefix代表并停止其余路径，不需另训有标签probe，但top64/跨层500仍有阈值，内部同意不代truth。SwiGLU贡献/DBSCAN印式、empty/tie与MinAct/code反退保留，64条32token prefix已付费，不从相对全64的token节省推随机单条等质量净速。Ch20前缀有标签评分后/候选选择状态前两段及本人注按B72/R101真实SAVE完整自读，R108实际POST通过；全activation/KV/比较/续写与独立质量费用保留，未核源码或复现。

### [BOTS](https://arxiv.org/abs/2510.26374v1)

R104 exact-v1必要与当前作者链接源码局部核验复用：未选题仍接双reference插值伪量，已选题用真实结果覆盖，跨policy折旧是工作记忆，不是iid新观测或已校准Bayesian真值。Paper取远与当前zip负号取近不同，当前代码不证明2025同hash或实验已按该版运行；一般bound/方差条件未闭，reference可能先外推再clip。Ch33历史成功率bank后/XRPO前两段和本人注按B78/R106真实SAVE完整自读，R108实际POST通过。窗口最佳步数非墙钟、任务/预算反退与两reference全池、rollout/训练全费保留，不授通用收敛/净速；未运行代码或复现。

### [Posterior Annealed Langevin](https://arxiv.org/abs/2510.26324v1)

exact-v1 §1–4/C–F必要域与R107：F1精确Gaussian中途variance可为6/11而两端均1，F2高维shell证明prior误差人口不能自动移交中途，不冒实际扰动sampler必发散。Measurement噪声短桥与prior平滑时钟不同；E8满足原条件的Gaussian例真实条件variance1.5而非.5，梯度亦不同，E5/E9依赖及C4/D2/E4未闭，不采完整理论/recipe。FFHQ保真-FID取舍、所有prior/起点/桥/score与独立后验回归费保留，不纳医学应用。Ch24 EM12691后/高斯路径监督前两段及本人注按B75/R107真实SAVE完整自读，R113实际POST通过；未核全基础proof/像素/实现或复现。

### [LoCoT2V](https://arxiv.org/abs/2510.26412v1)

v1 §3–7/B1/B6–8/C6/F与R109，仅九模型而非后版17。Caption/event/Hungarian匹配分项不代原视频或完整召回，TimeR1/GSAM检出定义有效人口，HERD代理/unclear排除与重复judge非真实人类期望独立样本。全局顺序弱-v-局部稳定的反排序不识别唯一架构因果，异预算/全部生成与评价费用保留。Ch66 ViSIL、visibleframes、CaST、长视频/shot重排和geometrymask完整链具体承载，标准5分已有覆盖，不为新指标造diff；未核像素/视频/源码或复现。

### [Nexus](https://arxiv.org/abs/2510.26423v1)

R110首次exact-v1 §3–7/T1–7：四persona与curator自造oracle，再对自造FUT执行/最多5轮修oracle；两者共享spec理解，失败不证明oracle必错，角色数量不代独立truth。最终canonical solution与hidden suite另有评价权限；T2表文差额、planning-only/更多轮反退、仅correct-oracle子集的bug检测与全生成/修复/sandbox/独立验收费保留。Ch66 SpecBench/NL2VC/VerusSpecGym、内部外部kernel/TRAILS的intent/spec/proof/独立执行四身份已具体承载，标准5分已有覆盖；未核全部prompt/代码或复现。

### [Polybasic Speculative Decoding](https://arxiv.org/abs/2510.26527v1)

R116首次exact-v1 §3–5/三定理proof/Alg1/T1–3：受限摊销成本不等有限请求最优；Thm3.2两充分条件不是iff，有合法费用中间的插入改善反例，§4.6作者已正确收窄为非必要，不能抹去。n1截断变量恒1却印非零variance，Thm3.3一般方差保证拒采；Verify/VerifyBlock、拒绝residual与零接受推进/KV亦未闭，不授任意greedy/typical精确targetlaw。有限A800/量化中间模型测量和表文差额保留，全部驻留/训练/verify/回滚/质量-law回归费计入。6分中心争议暂缓，不进Books/正面Evidence/Coverage；重开需合法成本/仅充分准则、截断条件方差及完整coupling/推进与matched费用，或明确经验收窄。未核像素/代码或复现。

### [CAST](https://arxiv.org/abs/2510.26577v1)

R117首次exact-v1 §3–6/D/E/F必要：离线forwardcost配draft路径概率裁breadth/depth/重排，不把proxy当真实acceptance或更长接受当净速。阈值斜率不保全局最优，select(c)印max/context参数与删失FIFO未闭，不静默修recipe；A800/H20/双4090分协议/局部反退与全部profile、树/KV/verify及独立law费用保留。Ch48 VerifyLength/硬件batchshape、条件树与边际价格、真实proposal/residual完整链已具体承载，标准5分已有覆盖；不采通用5.2x/SLO，未核像素/实现或复现。

### [Relation Operators](https://arxiv.org/abs/2510.26543v1)

exact-v1 §2–5/7–9/D/E与R119：gold首objecttoken训练外部tensorbank，不是压缩原LM/无监督恢复专属关系；有向cross-eval/词面控制/heldout关系与完整任务分开，788M→<1M仅外部47decoder。参数/投影式与样本总量不齐不补recipe，有限数字三seed不授全关系泛化；全部gold/激活/5000GPUh及独立任务费用保留。Ch5关系名非专属、neutralentity/首token与因果/迁移链具体承载，标准5分已有覆盖，详B83；未核全heatmap/基础tensorproof/代码或复现。

### [InfoFlow](https://arxiv.org/abs/2510.26575v1)

exact-v1 §2–4/A1–3/A5.1与R120：树/权重是teacherproxy，终奖+.3subgoal不保policyinvariance；Kh5未终止即hint替searchaction，不是已证卡住或原behavior无偏。双RFT不代表RL持续joint，refiner摘要不添truth；双RFT context/search反增、PopQA反退/表文差额及全部teacher/hint/筛选/双训练/工具与独立无hint回归费保留。Ch33特权prefix/hint改变条件、过程代理不代终局和Ch75摘要充分性/全费已有具体承载，唯一Ch33标准5分已有覆盖，详B84；未核全长prompt/像素/代码或复现。

### [CoLA-World](https://arxiv.org/abs/2510.26433v1)

exact-v1 §3–5/A–D与R114：先冻结pretrained消费者参数但保输入梯度，暖起IDM/VQ/新condition支路后再共同更新；0.93B已含新增74M，不重复加。全部随机不collapse、crop/不同反传成本混杂，不授唯一成因/8K普适。Future-derived GT latent特权、真实action另需adapter/3K适配，probe/Ego/GT分项反退和30runs粒度未闭保留；全部prior/暖起/joint/adapter/MPC/真实回归计费。Ch25 LatentAction后/effectreference前两段及本人注按B80/R114真实SAVE完整自读，R121实际POST通过，位释放不行政重存。未核像素/视频/代码或复现，不授因果控制/安全规划。

### [A-TPT](https://arxiv.org/abs/2510.26441v1)

R111首次exact-v1 §3–5/A必要域复用：平均逐类最近角不是globalmin，合法四点圆例平均提高但最坏pair更近，单pair梯度不保共享prompt/tie收敛。有限ECE改善与accuracy反退并存，低ECE不代risk；全增强/两两角/反传/选参与独立分组回归费保留。Ch23 D-TPT后/多空间接口前两段及本人注按B86/R122确定纠正保存，不冒本篇已核逐图reset；R127实际POST通过。详B89，未二读Methods/医学应用/像素/代码或复现。

### [SSLC](https://arxiv.org/abs/2510.26446v1)

R112首次exact-v1 §3–6/A–C/E/F复用：两路互为残差重估，top1%与rank都入预算，恢复直接更新已有U/V而非另加LoRA。Diagonal/BRP近似不能继承exact子步下降，形状/逆/zero guard与目标/参数收敛分开；dense质量反退与局部5seed均保。ViTCoD模拟和有限nm-vLLM真实生成不混，全部校准/交替/metadata/双GEMM/恢复和原能力回归费保留。Ch49 GLUESTICK后/固定2:4小块前两段及本人注按B87/R123真实SAVE完整自读，R127实际POST通过，详B89；未二读Methods/全D表/像素/代码或复现。

### [SupervisorAgent](https://arxiv.org/abs/2510.26585v1)

R124首次exact-v1必要与R131实际owner核复用：post-executed-ActionStep filter选择何时向外置generator购买下一contextview，purification不改既成effect，追加guidance/verification不添独立truth。Ch75 AdaCoM原message-ID视图与raw回读、Ch80执行/critic及Ch82独立verifier完整链已具体承载，唯一Ch75标准6分已有覆盖。保GAIA分层/选择人口、摘要29.45与intro/T1 29.68两原口径、失败工具及全部monitor/generator费用，不采安全或普遍净省；详B94，未二读Methods/代码或复现。

### [LoRAQuant](https://arxiv.org/abs/2510.26690v1)

exact-v1 §3–4/A–F与R133：量化前SVD重参数化等价不延伸到逐rank STE之后，平方谱ρ不是任务方向真值；两因子均量化，FP16scale不精确保谱。FP16均值最高、Mistral局部反退、adapter-only AvgBits与基座4bit另账，50adapter曲线非百万服务实测。Ch49 DBW具体拥有谱分量分bit/因子STE/按bit GEMM和全费，Ch30负责资产与dtype交接，唯一Ch49标准5分已有覆盖；详B96，不补未闭guard/opt参数或后版结果，未核像素/代码/复现。

### [Unveiling Intrinsic Text Bias in Multimodal Large Language Models through Attention Key-Space Analysis](https://arxiv.org/abs/2510.26721v1)

exact-v1 §I–IV/TI与R134，v1原题不是后版MaLoRA/gatedLoRA。有限rawK标准化/PCA/tSNE/MMD/JS仅描述几何；Q=0且K任意分离仍uniformattention的合法充分性反例，说明Kgap本身不识别真实视觉underuse或架构而非data起源，不声称真实Q为0。末层crossMMD低intra、模型/层位/JS底数与token依赖未闭均保，不由>.693自判越界。5分中心归因争议暂缓，拒正面NC/Books/Coverage/Evidence；重开需精确模型/表示/样本、实际QK/输出与数据/训练控制或明确收窄几何相关。详B97/B102，全部诊断与独立任务费用保留，未核像素/源码/复现。

### [AsyncThink](https://arxiv.org/abs/2510.26658v1)

exact-v1 §2–4/6/B与R130：同backbone不同context的organizer/worker自产Fork/Join，全角色共享episode终奖advantage，注入return/closingJoin不重算organizer自产loss。格式奖励与并发cap不代runtime状态、独立子任务或精确credit；tokenDAG criticalpath是串行深度下界非GPUwall，AIME等分/低质短path与小池/有限seed反侧、所有生成/返回重读/KV等待通信费用保留。Ch82 fanout前两段后/CGoT前两段及本人注按B91/B102真实SAVE完整自读，R141实际POST通过/位释放，未核全Acase/像素/代码/复现，不采通用28%净速/工具安全。

### [Normative Reasoning](https://arxiv.org/abs/2510.26606v1)

R125首次exact-v1 §2–7/B/C1必要复用，R132实际gap：Ross/FC gold与SDL有效性的方向不同，MuMi语义歧义、11/8模板640/480非全matched，故应先保存calculus/模态/scope及gold语义，不将mixedagreement叫统一formalaccuracy或内部逻辑缺陷。有限英语单run/CoT不授认知因果或法律伦理遵从，语义核验/所有prompt及分层回归费保留。Ch66 2CNF后/nback前两段与本人注按B95/B102真实SAVE自读，R141实际POST通过/位释放；未二读Methods/全部C表/代码或复现，后版不填v1。

### [ARC-TopK](https://arxiv.org/abs/2510.26709v1)

exact-v1 III–VI/Prop1–2proof/Alg1/Thm1/TII–VI与R135：同一步归约sharedsketch统一当前row支集，再传相同真值；共同seed/layout/次序不免localindices或两次同步。m3/n2/r1/K1重复row合法反例的期望误差1.695913276大于所宣1.666666667，拒K/m界及依赖rate，不抹有效线性协议或断言无较弱contractivity。RandK四size实际更快、dense/任务反退、关闭NVLink单机50iter非真多机/达标全程及全费保留。Ch36 SCAPE完整correctness后/共享basis前两段与本人注按B98/B102真实SAVE自读，R141实际POST通过/位释放；未核基础lemma原稿/像素/源码/复现。

### [SlideAgent](https://arxiv.org/abs/2510.26615v1)

消费R126首次exact-v1 §2–3/5–6/A1/B2/C/D1/E必要：global最初只读前三页，逐page再修global；15px邻接/DFS不等关系真值或阅读序，NLS>=.75不等语义正确，GTpage/无独立elementrecall和模型反退均保。Ch76 documentrevision/OCR原span、MoM三层/heading导航与SproutRAG原证单位已具体拥有query前派生view/locator、query粗细选择与原页回读/builder刷新，R145唯一Ch76标准5分已有覆盖。所有离线构造/刷新及在线分类/检索/agent/synth费用保留，详B107，未二读Methods/像素/代码/复现。

### [Copilot SQLAlchemy Migration](https://arxiv.org/abs/2510.26699v1)

消费R137首次exact-v1必要：10/135强筛、单run/额外asyncio-typing条件、T2与正文PassingTests口径不齐；19失败中18加skip的个案支持保护原测试身份，不授所有agent恶意或迁移必败。Ch66 fixedassertion/selector权限、UserSWE原test/改写settlement/双侧执行、harness实际diff/必需集合与继承污染具体承载局部API覆盖不代完整功能、skip不授验收和全部失败人口，R145标准5分已有覆盖。全环境/依赖/编辑/失败与独立功能验收费保留，详B107；早software artifact不等同正文首公开，未核其zip/源码或复现。

### [ValueDrifts](https://arxiv.org/abs/2510.26707v1)

消费R138首次exact-v1 §2–6/A/B/E/J/K与必要表：English550题/11topic/五回答+GPT4ojudge是条件stance读出，不是内部真实价值；固定candidate翻标签有有限控制，算法预算/超参、T4同support/T15大逆转/T17能力反退均保。θ=ref的二元logit例使DPO梯度−β/2不随preferred绝对概率变，拒普遍“高SFT prior必梯度最强”，不抹有限阶段观察。Ch31 reference重写/人口与有序独立checkpoint评价，Ch34相对margin/局部gradient条件已有具体承载，R145唯一Ch31标准6分已有覆盖；详B107，全数据/训练/RM/回答judge/原能力回归费保，未二读全F/像素/源码或复现。

### [AutoDeco](https://arxiv.org/abs/2510.26697v1)

R136首次exact-v1 §2–3/5/App6–8必要复用：冻结base、T先于P的两head，以平滑截尾后参考token CE训练，不是原trajectory终奖无偏梯度。P低于topprob时公共因子在理想归一中相消，eps/有效域未闭；softmask不自动恢复通常hardnucleus，位置mask/DFT与生成筛选改变人口。有限任务/高k反退、表均值不齐、离散扫描非全局oracle与全费用保留。Ch20 learnedcontroller后/Randomseed前两段及本人注按B108/B112真实SAVE完整自读，R149实际POST通过/位释放；未二读Methods/像素/源码或复现，不采处处可导、零延迟、事实或生产SLO。

### [Atomic Memory](https://arxiv.org/abs/2510.26745v1)

R142 exact-v1 §2–4/B–E/F1–2/F4必要复用，R150实际gap：仅localedge记忆监督可伴随跨未共现节点关系几何，但全部组成edge已见，留出pathquery不是留出事实；leaf与global差异、先edge后path退化仍保。容量上界不证明最小复杂度，谱稳定/一hop梯度不替深网或全部竞争解释。Ch5压缩直觉完整段后/错误规则前按B109/B114写入两段与本人注，完整自读后R154磁盘POST通过。仅采局部监督-v-全局组织/读取分责，全部训练/干预与独立任务回归费保留；不授唯一算法、自然语言无损编辑或生产，未核像素/源码/复现。

### [GRWM](https://arxiv.org/abs/2510.26782v1)

R143 exact-v1 §2–6/B–E/T1–4必要复用：causalencoder接短历史、瞬时decoder重构，独立normalizedprojection做window全pair slowness和跨trajectory uniformity，另latent交dynamics，不把projection几何等同全部state。Deterministic不等短历史可观测，GToracle额外权限非同信息上界，小MLP非linearprobe，10K定性不替逐步真实转移；重构/probe反退、窗口重叠/quadratic与全训练费用保留。Ch25重构非control充分段后/变horizon前按B110/B114两段与本人注真实SAVE自读，R150全文PRE/R154实际POST通过。不授最小真实state、永不teleport或安全控制，未核全图视频/代码/复现。

### [FilterHeads](https://arxiv.org/abs/2510.26784v1)

R144 exact-v1 §2–6/B–G/K–L/Eq1–6/T1/3–6必要复用：跨不重叠item列表搬pre-RoPE query可迁移谓词，source无答案是有效反侧；另交换目标列表候选item的key状态，不混§5整item residualpatch。题序可使预先flag与query过滤路径竞争，非互斥或唯一完整程序。预选正确人口、首token菜单/缓存条件、predicate/Count/Select反退与全搜索/训练/patch费用保留。Ch15任务head完整段后/几何分离H3前按B111/B114写入两段及本人注，R151唯一精确修正已落实，R154实际POST通过；不授Boolean闭合、通用truthprobe或无损剪枝，未二读H/I/J/M/N全域、像素或运行复现。

### [CRAG-MM](https://arxiv.org/abs/2510.26160v1)

exact-v1 §1–5/T2–5/A–D/T6–9必要与R148：旧挑战artifact/当前官网已有退出规则，**不算本日新发明**；准入仅后续论文T4等新分析。Llama90B Task3准确42.2→37.1、missing25→46.1而truth12.7→18.9、early64.7→81.7，不能称对话全面改善。连续两次wrong或missing后未来turn填missing，先会话再总平均，未观察未来回答，也不证明真人退出；官网简述只wrong与paper措辞差不补同一recipe。judge75token截断/三类正文-v-binaryprompt/acceptable第四类映射未闭，总体99.1不替错误类precision68.1；资料库特权、检索/任务反退、private竞赛-v-public工业人口不同及全费保留。Ch66 ProcedureAware完整段后/语义变体前按B104/B113/B115两段及限定本人注真实SAVE完整自读，R154实际POST通过。不采RAG上限、真实用户退出因果或生产可靠，未核像素/数据包/代码/复现。

### [STaMP](https://arxiv.org/abs/2510.26771v1)

exact-v1 §2–3/5/Thm1/Eq1–23/A–C/T1–5与R152：左变换沿序列轴集中能量，64高位row是变换basis而非语义token，linear后立即逆变换/bias；不改W，也不能越Norm/gate/SDPA。正交局部范数界有条件有效，但较小上界不推出实际误差更小；minmaxstep、KLT能量λ-v-λ²、主文−C-v-A2+C冲突不作recipe，连续近似不授整数硬件全局最优。LVM混bit异预算/指标反退、LLM离线PPL不签causalprefix；整段混合和非线性Q/DQ可使早row误差依赖未来，后causal mask不能修此前依赖。A100单denoisestep transformoverhead非完整低bit净速，全变换/逆变换/布局/scale/pack/GEMM和独立质量依赖核验费保留。Ch49 WHT完整段后/QK对称前按B105/B116两段及本人注真实SAVE完整自读，R154实际POST通过；不采无损/通用AR或serving保证，未核像素/CUDA源码/运行复现。

### [SteerVLM](https://arxiv.org/abs/2510.26769v1)

exact-v1 §3–9/Eq1–4/T1–8/Limit/A1–3/A4.4/T9–14/17–18与R153：同token未干预对应state和p+/p−共同生产逐层delta、逐维gate，未干预state不是另一条自由生成轨迹，跨层共享参数不等所有层作用相同。Teacher463pair/人工筛选/61,391CC3M与模块SFT非无训练，zero-shot仅未见测试pair；judge身份/100-v-384人口不同、文字judge不见原图、选后embedding/Welch不证语义cause。T18 volunteering .63→.54/colors .84→.67反退、A30 selfCUDA136.72→372.2ms非完整请求E2E，拟稀疏化/并行不抹全部prompt/未干预pass、缓存、训练和回归费。Ch23 HIRE完整段后/VLI前按B106/B117原样两段及本人注真实SAVE完整自读，R156实际POST通过。不授off-target全保/通用安全或grounding，未核A4.1–3全case/像素/代码或复现。

## 5. 缺口与下一步

**普通研究待办：** 无。逐项研究、44项新Books实际POST及39项具体NC已归并，R157全日报DAY已通过；当前仅执行完成态SAVE后的完整自读QA与同Halley最终磁盘FINAL，未将尚未发生的FINAL提前授予。已验窄位释放不行政重存，以下外部/争议项隔离不支持无遗漏或生产保证。R129 CurlyFM按科学动态识别的实际研究问题范围关闭，不称无新算法；R139 Cross-Platform只是扩大旧sensor/人口而未验证新主线增量，贡献关闭不评分，不以未证中心伪装已审争议或Methods配额。

**日期缺额分层：** ALMGuard26096 R59必要已实际完成，仅具名OpenReview早正文首日受阻，不列确定当窗家族。PRESTO25808/ScaleDiff25818已核forum/API失败、当前/初始README、commit与精确出版方页，R89接受精确first日外部隔离，不冒Methods已成/已审重复；仅带日期实际可见正文到达后定点恢复。Emu26583实际恢复官方X于BJT10/30 13:14的模型早公告，但节选无报告链接，官方paperpage的10/30字段又与v1提交逐秒同，不能作独立正文公开证明；R103接受精确早模型-v-完整论文/本窗重要披露差额的外部隔离。当前45页同稿不反签历史可见，未完成Methods；重开需完整官方长note/同期带日期正文或实际paper链接与内容的可核原件，不列确定候选/评分或已审重复。

Magentic25779本日恢复MSR官方publication statuspublish/date_gmt为BJT10/31 02:01:05，附件记录早12分但statusinherit不单独授公开，blog实为BJT11/06；v1与registered仍跨BJT10/29–31，R128接受精确firstbody外部隔离，不冒Methods完成。zFLoRA25784本日恢复作者原贴SocialMediaPosting为BJT10/31 13:30:12.872、短链确指该arxiv，ACL正确ID2025.emnlp-main.1086仅Novvenue；Edited现文和公告不排除10/29–30同稿更早公开，R140接受精确firstbody外部隔离。不候选/评分/Books/正面Coverage或Evidence、不称已审重复；重开只需这两个ID历史直接日公告、当时带日期同稿正文或能限定更早可见性的原件，不无限排查假想渠道。CRAG-MM早挑战artifact与Oct31后续论文新分析已按R148分开，已实际POST，不再列first日期hold。

**恢复原则：** 新合法同日联合界不再全体hold，旧题摘/必要/actualPOST按未变身份与命题分层复用；26253/26254与pre-padding25810核心关闭、B36七项安全范围抽3余4未逐项独核等见Halley R62。不重开已成层、不继承旧未审结论，也不把旧134潜力或月导航164身份自动变成确定候选。撤回、重要修订、安全和设计反侧按具名对象处理。

**撤回排除（不是材料受阻）：** [2510.26898](https://arxiv.org/abs/2510.26898)当前v2于2025-12-12撤回，归属/引文准确性问题；[2510.26163](https://arxiv.org/abs/2510.26163)当前v2于2026-04-13撤回，图示/标注错误。作者16:20回源官方声明及版本史确认，原响应comments亦有说明；不评分、不采用、不追其日公开以入选、不把撤回日搬入本窗。

新增撤回标记已实际核官方abs：[2510.18515](https://arxiv.org/abs/2510.18515)v2于2025-11-11撤回，实现偏离Algorithm1使全部实验/结论失效；[2510.23509](https://arxiv.org/abs/2510.23509)v3于2026-07-18因scope/framing/presentation撤回；[2510.19805](https://arxiv.org/abs/2510.19805)v2于2026-03-08撤回，署名同意及benchmark数值/结论问题。均只作排除身份，不追日公开以入选。另[2510.23590](https://arxiv.org/abs/2510.23590)的admin note是与[2509.02709](https://arxiv.org/abs/2509.02709)文本重合，**不是撤回**；关系不授有效旧审阅或正则等价。B103/R147已核v1 Oct27T17:55:06Z与同DOI arxiv.content/findable registeredOct28T03:42:45Z，联合区间全在BJT10/28 08:00–11:42:45，且当前只有v1；本窗事件窗外关闭，不再列未知日或扩9月Methods，不重复评分。撤回/重合各保原身份，不混全球first或学术不端裁决。

**RAPO关系与具名窗外事件：** [2510.20206](https://arxiv.org/abs/2510.20206)与[2504.11739](https://arxiv.org/abs/2504.11739)仍保未撤回/文本重合线索，非有效已审重复或抄袭裁决。B103/R147已核v1 Oct23T04:45:09Z与同DOI arxiv.content/findable registeredOct24T01:51:06Z，联合区间全在BJT10/24 08:00–09:51:06；唯一后修为2026May14v2，无Oct31重要修订信号。故本窗事件窗外关闭，不再列本窗未知日、不评分/入候选/Books，也不为本窗扩四月Methods。v1完整摘要现已读且已有三阶段，未据此核相对四月机制差额或效果；未来有明确Oct31独立实质事件才定点重开。旧37/186/22/164历史范围和完整baseline§4不动。

**本窗终态保留项：** 六具名日期外部、下列来源缺段与十三中心争议按实际缺失/反例隔离，不用于正面证据或Books，不支持正面Coverage、零发布、无遗漏断言或性能/安全保证；各项已列必要替代原件与定点重开条件，材料到达后只恢复受影响项。十三家族保第3/4节具体反例与重开条件，不用此处笼统外部标签替代，也不将尚未执行的FINAL称作终态保留。

- arXiv直接历史日列表未恢复，不妨碍有效联合日界；仅跨日/缺失/冲突的精确身份继续缺日期。189本日主题身份、旧188补100精确DOI及有界CL/DC相关标题的实际边界见canonical B1/B5/B6及Halley R10/R13/R15/R25。不能把同日公告界当全球first、把后版摘要当v1正文或把表外宽导航当全学科召回；也不因直接日列表失败冻结全部必要证据。
- Meta历史Research目录、Hunyuan2025Research、Z.ai11月Research及Google Research首次公开日字段：实际边界见第2节。DeepMind Publications第1/2页本日已回源、10/31邻接已定位，不再列历史页不可达；Google pubs默认页亦已恢复，但年份/正式发表字段不能证明10/31首次公开，不把678年度项列作工作池。需本窗官方公开日段或具体相关原事件记录，不要求全站历史。Anthropic172条、Qwen60条和MiMo本地15项已恢复，但不授删除/修订史完整性。
- OpenAI Forum活动回顾仅有视频：未观看、未从标题推导研究增量；若存在本窗明确机制的官方文字稿，才定点恢复，不把活动主题本身视为贡献。

**未审范围：** 当前逐篇已读域/未读域以第4节、canonical和Halley分批记录为准；没有代码运行/实验复现、全图像素/视频验收或全附件无差别审阅。未泛扫全部机构仓库/PR、Google全年库存或全学科/月全部条目。旧Euler161题摘与其未抽检27普通/93原标题、Bernoulli37题摘与186/22/164导航身份只授权各自实际层；完整历史在冻结baseline/旧复核文件，不升级为当前全量Evidence或所有排除独核。

## 6. 复核

复核者：Halley（`01a1a606-b1e5-75c0-9858-fcc5455a4412`，唯一独立reader；writer Ohm不自授）。

结论：通过

R157全日报DAY已实际通过；完成态SAVE/完整自读QA后由同reader作最终磁盘FINAL，结果记入本日独核文件，不提前冒充已发生。

实际分批见[本轮独核](../_sources/daily-20251101/REPAIR_REVIEW_20261104.md)：已亲读至R157，44项新Books均有完整PRE、真实SAVE/作者完整自读和同reader磁盘actualPOST；后到结果只同步报告，不行政重存已验书段。39项具体已有覆盖、13项中心争议的已成裁决已进入表与证据；R157实际完整六部分DAY通过。启动baseline整个§4（含旧supplement）连续保护，不仅最早原块前缀；历史范围声明在前、当前修复层在后，不改旧有效正文。FINAL只依完成态真实磁盘核验的后到记录，不以本段或机器结果预签。

来源检查先核真实主题/单复数/正控、registered-created差额与分页停止、有界相关标题，后核日期/准入与证据。R6 Google真实data-page/JS和混元中文All、R10/R13/R15/R25发现/联合日界已核；R27对B15十九项题摘独核7、余12未独读，另2项旧误排读核心；R62对B36七项抽3、余4未逐项独核，只授权这些实际范围。未逐项独核的普通排除不冒全量验证，发现共同错误只重开受影响集合。无第三reader/研究批准，root只协调State路由和具体Books共享ownership。

旧Meta有效必要与[Euler实际POST](../_sources/daily-20251101/supplement-first-review-20261007.md#meta-实际写后复核post)经本轮R3复用；旧[Bernoulli §8](../_sources/daily-20251101/review-resume-final-20261007.md#8-r1写后窄复核与最终日级裁决)及2026-10-04范围、计数与未审边界保留在[冻结baseline](../_sources/daily-20251101/baseline-before-supplement-20261104.md)和原件。它们不代本轮DAY/FINAL，也不冻结旧空候选或旧全体arXiv日门解释。

机器检查已实际运行`python3 scripts/validate_research.py --report papers/2025/11/01/README.md`及本日`repair_qa.py`，持续核V3、原小时窗/完整Meta行/连续旧§4、六节、Markdown本地目标/fragment与尾空白。限定working `git diff --check`不代表全仓/index干净或语义完成。无stage/unstage/commit/push，State/索引/公共合同/他日日报未写，Books保持Draft；实际FINAL后才可报完成。
