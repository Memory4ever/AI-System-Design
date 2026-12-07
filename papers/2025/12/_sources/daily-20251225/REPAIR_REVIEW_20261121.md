# 2025-12-25 Daily：增量补查独立复核

复核者：本日唯一独立复核会话 `01a1fdbf-b4a4-7a41-86d4-aa239122367c`，非本轮作者，已直接与作者会话 `01a1fdb6-74af-78c1-8222-cbeb18c9dca4` 对接。补充窗口：北京时间 2025-12-24。分批准入、证据及 Books 写后记录见 §1–7；实际终稿结论见 §8。

## 1. 原稿、来源和日期校准

- 启动时实际通读 [原日报六部分](../../25/README.md)，SHA-256 为 `9a1dc6b290fc7ae0385fda40a423b544329b052a5a4bf76997b4f31fa892fdb3`，与作者启动记录一致。保留 09:00→09:00 原窗、Kimi CLI 0.68 原候选整行和原 §4。已独立核对 [已有原件审阅与 Ch83 POST](ROOT_ADMISSION_REVIEW.md#非写入者-postkimi-cli-068--ch83) 的身份、论点及限制，复用这个有效层；没有重跑 Kimi/ACP，也不在本轮再采购实现证据。冻结档须在作者保存新增报告前基于真正原稿建立，不能从改稿回推。
- 读 [作者有界查询、正控和停止点](REPAIR_20261121.md#1-时间证据与有界来源)：固定每日来源沿用有效的实际目录切片；arXiv 从覆盖主线的主题和同义词起步，另查十二分类相关标题及交叉项，CV 明注续页；ID 邻接只定位题名，不用 ID 排序、宽页总数或没有可见记录来断日。未全量重复主题抓取，未再扫每周来源。当前日报源表尚需映射所有实际新增触发，以及保留未恢复历史分页的范围。
- 独立读取 [2025-08 固定版公告/发号规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/95c71658adbaa987dc2ba1105ef9c5201ecde4ce/source/help/availability.md)、[2025 当期延期公告](https://blog.arxiv.org/2025/11/21/temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays-2025/) 和 [DataCite 字段含义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)。本日下界为周二 20:00 EST 即北京时间 12-24 09:00；圣诞第一次延期区间从 12-24 14:00 ET 才开始，不能倒推 12-24 北京时间停更。按固定规则、同 DOI 的官方登记主体和可查找状态组合，不用 Submitted 或 created 当实际公开时刻。
- 实查 [DataCite DOI API](https://api.datacite.org/dois) 以 `client-id=arxiv.content` 和九个精确 DOI 查询，9/9 匹配，均为 `arxiv.content/findable`，并读九个官方 v1 提交记录。19849/19905/20184/20188/20276/20573 的上界依次为 12-24 UTC 02:30:48/02:32:06/02:38:34/02:38:40/02:40:42/02:47:41，均在本日北京时间上午。19769 跨 12-23/24，20687 跨 12-24/25，不能截取；20920 提交原字段虽是 12-24 UTC，联合界落在 BJT 12-25。这是公告日推断，不是全球首次公开、历史逐字版本或实际公告时刻。

## 2. 分批正侧准入

独立读取以下精确 v1 的完整题摘或正式 release 核心。放行仅指具体贡献允许打分并审阅；实验主张、Books 及报告尚不通过。

| 批次 | 允许推进的材料 | 受限命题及检查 |
| --- | --- | --- |
| 1 | 19849 UCCL-EP | [10-27 preview](https://uccl-project.github.io/posts/uccl-ep/)已披露 CPU proxy 与 immediate completion，[10-24 AMD port](https://github.com/uccl-project/uccl/pull/457)已经合入初期 intra-node 和 internode LL dispatch；仅核 v1 新的 AMD+Broadcom 整机训练评价和受影响排序语义，不把原理或 AMD 支持重新计作首发。 |
| 1 | 19905 Judge；20184 Aegean | 误设奖励下有限采样最优，不将理论结论外推成真实 LLM 普遍律；增量 quorum 使运行时可提前终止，但协议定义下的 agreement/liveness 不保证答案正确。 |
| 1 | 20188 DuoCore-FS；20276 ActionFlow | 前者是联合训练但异步运行的快慢策略与语义 latent 状态，核 stale state；后者是同模型 prefill/decode 跨循环交叠，核动作新鲜度与延迟，不拿 FPS 代理闭环质量。 |
| 1 | 20573 FailFast；vLLM-Kunlun v0.10.1.1 | 前者的动态 diffusion draft 长度必须与固定策略及目标验证分开核；后者 [release](https://github.com/baidu/vLLM-Kunlun/releases/tag/v0.10.1.1) 可见 `2025-12-24T04:09:53Z`，V1 和分段 graph 并不带来所有 XPU 算子/解码能力。只追此次采样、布局纠错和 xgrammar 等实际受影响路径，不借营销性能倍数。 |
| 2 | 19920、19941、20061、20080、20083、20092、20111 | 依次为行为校准与精度脱钩、同算量少量不同块的训练拟合、RL/SFT 预算与标注边界、流水气泡回馈给光网资源的仿真方案、成功但非最优的规划评价、时间范围对 evidence selection 的监督，以及 belief 压缩的更新错误。CBA 精确 [PDF §2.1–2.2](https://arxiv.org/pdf/2512.20080v1) 有实际机制，不把仿真当跨中心实测。 |
| 2 | 20159、20169、20210、20237、20362、20458、20612 | 依次为修复努力量表与 judge 排序/绝对分歧、正确答案条件采样解释、LoRA 需求预取而非重发分页观念、显式证据缺口驱动检索循环、生成中按依赖定点修正、可解析操作域与有限 register、生成/检索的 attention/MLP 压缩差异。AXIOM 用 [精确 HTML 完整摘要](https://arxiv.org/html/2512.20159v1#abstract)，不采用截断的 abs。 |
| 3 | 19918、19995、20120、20136、20291、20308、20557、20561、20578、20604、20606、20615、20617、20618、20619、20014 | 完整题摘通过潜在贡献筛选。WidgetDSL 只核受约束中间表示、生成后端及其对照；20606 区分预训练表征与 LoRA/ResNet 融合；20615 只在合成环境核生成结果纠正内部状态，不叫一般环境 dynamics；20618 分开分工、预算与 RL；20014 核具体实例身份而非领域提示替换。20308 后有具体早稿正证，只重新判断新差额，见 §3。 |
| 补检 | 20491 Step-DeepResearch；20296 TAVID | Step 见 §4；TAVID 精确 [v1](https://arxiv.org/abs/2512.20296v1)与 [KAIST 项目](https://mm.kaist.ac.kr/projects/TAVID/)均读完整题摘，DataCite 登记 `2025-12-24T02:41:10.000Z`。可核音→脸/脸→语音两套 mapper 的条件消费与单侧关闭反侧，不以输出同步等同真实人际互动。 |

第二/三批、早稿与边界对照另做四组各十条官方 DataCite 精确 DOI 查询，逐组 `meta.total=10`、无 next、全为同一 arXiv 登记方和 findable。所列组的合窗登记值与作者表一致；19297/19215/19238 与 19206/19179 的登记均为北京时间 12-23，不能凭记录晚被检索就加入本窗。共同下界要结合实际 v1 Submitted；登记上界单独可能只足以排除窗内，不保证各身份的真实归属。20688 是跨窗对照，未用登记当公告日。

## 3. 公告、早稿和代表性反侧

- **Seed Prover 1.5**：独立读 [12-24 官方博客](https://seed.bytedance.com/en/blog/seed-prover-1-5-advanced-mathematical-reasoning-through-a-novel-agentic-architecture)三节、[12-19 公开作者与读者按页讨论](https://leanprover-community.github.io/archive/stream/219941-Machine-Learning-for-Theorem-Proving/topic/Seed.20Prover.201.2E5.20proves.2011.20.2F.2012.20Putnam.202025.20in.209.20hours.html)、[原 v1](https://arxiv.org/html/2512.17260v1)递归分解、Table 1 与 Tables 3/4。支持本日有博客但无新机制交付：已核 lemma、sketch 与分工早有；约 0.4 GPU-day/题的孤立声明只有 pass@8×8 框定，不能跨 Table 1 的 prover-only、完整 workflow 或不匹配的算力口径。P2 为 Seed-Geometry 与博客“五题均 Lean”不一致；继续留局部争议，不引用其为新效果，若独立的 P2 Lean 制品和验证出现，只重开该命题。API 计划不当可用接口。
- **NextStep-1.1**：读 [官方仓库日期](https://github.com/stepfun-ai/NextStep-1/blob/main/README.md)、[pretrain](https://huggingface.co/stepfun-ai/NextStep-1.1-Pretrain) 与 [post-train](https://huggingface.co/stepfun-ai/NextStep-1.1) 两卡核心。12-24 权重制品是真实事件；同一稳定性修复主张无具体机制、同预算对照或分离延训/RL 的支撑。当日不立知识候选；仓库另标技术博客为 2026-02-16，不能倒灌。发现记录保留刷新日期和何种披露能改变处置。
- **llama.cpp b7525**：实读 [正式 release](https://github.com/ggml-org/llama.cpp/releases/tag/b7525) 原页面的 `2025-12-24T06:50:29Z` 与变更，只为已有张量覆盖选项补环境变量，不改 placement 语义。代表性版本负侧通过。
- **19879 Fine-Tuned In-Context Learners**：精确 v1 题摘与已恢复的 OpenReview 原稿支持相同任务微调与 prequential 选择；本次独立直访 forum/PDF 提示验证即停止。已读 [OpenReview 官方字段说明](https://docs.openreview.net/reference/api-v2/entities/note/fields)，指出 `odate` 可设定，不能称它是不可修改的访问历史；用作者已保存的当期公开会话/可核早稿或旧有效证据补足具体归属，不另绕验证。结论只涉及同家族差额，不宣称 v1 逐字相同。
- **20168 Odysseus**：[12-08 原学院公告](https://cyber.seu.edu.cn/2025/1208/c18222a547982/page.htm)具名披露端到端风险及相关评价范围，[NDSS 接收目录](https://www.ndss-symposium.org/ndss2026/accepted-papers/)只作身份旁证。12-24 v1 的安全限定复核只看防御侧问题与证据边界：正文 §V-D 确有额外分层防御评价，本轮不重列旧核心机制；App.G 所述良性跨模态偏离误报/变换损伤正常视觉效用是适用性限制，不能冒充受控效用数据或生产防护保证。未获取方法流程、载荷、复现、绕过或比较细节供采用。19297/19215/19238 的旧有效独核层复用，官方登记上界在 BJT 12-23，确定不加入本日；ZDI 继续按原 12-01 披露，而非后来索引日期。
- **普通负侧抽检**：实读五件精确 v1 题摘。其中 [20278](https://arxiv.org/html/2512.20278v1)另读 §§3.2、4.3、5.2–5.3，单 Outlook→OneDrive 的取样验证、todo 锚定和异常处理不提供受控 search 对照或已实施的持久化恢复（用户明确未采用该提案）；[19950](https://arxiv.org/html/2512.19950v1)另核实际弱标签设计，分类结果不能当对真实用户/独立人类音调认定的复证；19934 车类先验、20417 监控任务分类、20501 多篇成果编成学位论文，题摘所述都不足以支撑本窗具体通用差额。分别按原型、测量、领域模型/应用、合集排除，不按是否热门或是否已有 Books。不是全量重读所有排除。
- **RetroPrompt 20145**：独立定位 [NeurIPS 2022 同核心](https://proceedings.neurips.cc/paper_files/paper/2022/hash/97011c648eda678424f9292dadeae72e-Abstract-Conference.html)与 2025 [发行登记](https://api.crossref.org/works/10.1109/TASLPRO.2025.3608936)。旧文已披露 input/training/inference 三阶段检索，2025 v1 的视觉/跨模态证据差额应与 2025 同题期刊正文对比。正确 IEEE 文号 11193717，原出版页要求验证后停止，Crossref 年字段与 created 无法独自证明同题正文何时上线。
- **SpidR 20308**：实读 [2025-07-06 期刊公开邮件](https://groups.google.com/g/tmlr-announce-weekly/c/RJZU7Vrdrpo)同题同 ID，已披露中间层教师、稳定聚类、训练成本。旧审稿原件的 Appendix Figs.12–14 由作者实际读到 ABX 相关与跨模型不稳；本独核访问该 PDF 遇验证停止，复用其定位不绕行。另实读 [官方 GitHub release](https://github.com/facebookresearch/spidr/releases) 2025-11-04 的 0.1.0 和下一次 12-30，[PyPI 精确首版](https://pypi.org/project/spidr/0.1.0/) 已列两个权重的官方链接。没有证据 12-24 首次交付 artifact，且未下载或运行旧权重；摘要显性化不重复计入。

## 4. 本窗官方公告定点补检

- 用 `AI model research release December 24 2025 ... 推理 12月24日`、`"2025-12-24" release model inference training GitHub official ...` 等日期、主题及已出正反控名短查询，定点回原机构页面。19769 查题名/作者/PayPal，回读精确 arXiv 与公开索引（其日历只为线索）；20687 查题名/作者及原 [作者作品页](https://www.ichikawa-laboratory.com/)，仅有当前身份，另有 12-25 作者贴的引用，不能由较晚提示反推此前未公开。这两条具体路径都不足以截取跨日区间，不把这些查询称全源扫描或所有缺口已关。
- **Step-DeepResearch 20491** 是遗漏的准入正控。独立读 [官方仓库 News](https://github.com/stepfun-ai/StepDeepResearch/blob/main/README.md)（12-24 报告可得，12-25 才列 beta 资讯）及 [v1 完整题摘与版本历史](https://arxiv.org/abs/2512.20491v1)（`2025-12-23T16:32:27Z`）。实际 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2512.20491)同 DOI 登记 `2025-12-24T02:45:40Z`，落本窗；v2 的 12-24 15:52 UTC 是提交，下界已至 BJT 12-25。准入只核复杂研究的原子能力数据、阶段化训练、checklist 过程/终点奖励与有限的人/成本对照；不把今时 API/参考 harness 或未披露竞品计算倒灌。已直接通知作者补入审阅。
- 同一组反控：Nemotron 3 [v1](https://arxiv.org/abs/2512.20856v1) 原提交 `2025-12-24T00:24:05Z`，同 DOI 登记 `2025-12-25T02:16:52Z`，下上界均为 BJT 12-25；[NVIDIA 12-15 公告](https://blogs.nvidia.com/blog/rtx-ai-garage-fine-tuning-unsloth-dgx-spark/)已描述家族与主架构，封面 12-24 不是首公开日期。Baichuan M2-32B [机构模型集合](https://huggingface.co/collections/baichuan-inc/baichuan-m2)只是 Updated 12-24，[已有原模型卡](https://huggingface.co/baichuan-inc/Baichuan-M2-32B)不是新机制；直接历史入口返回 429，不把工具限制解释成新制品，也不扩医疗域。
- 19179 [同身份 v1](https://arxiv.org/abs/2512.19179v1)实读唯一提交 `2025-12-22T09:13:40Z`，官方登记 `2025-12-23T03:58:30Z`，共同落 BJT 12-23；不能继续当本日待恢复 arXiv 公告。不由当前 L4 题名否定同一 ID 的旧 CascadeInfer 身份。
- 20674 [HyDRA v1](https://arxiv.org/abs/2512.20674v1)虽仍跨公告日，实查精确三作者同题的 [IJCNN 当期节目](https://confcats-siteplex.s3.us-east-1.amazonaws.com/ijcnn25/IJCNN_2025_Program_77b2d8aef4.pdf) 7 月 4 日和 [IEEE 原件](https://doi.org/10.1109/IJCNN64981.2025.11227736) 11 月 14 日加入 Xplore；两原题摘同样报告分层/动态秩与对照，不把 arXiv 跨日当未知新贡献。MiMo、OpenReview 验证等原缺口未借这次查询抹掉。另按题名点查了 19765、20626/29/36/38/47/75、22226/34；其中 20636/38 仅有 ICLR 同题审稿原件索引线索，未核当期公共权限，不将索引的月份或检索时间变为首公开。

## 5. 首批必要证据、当前 Books 论点与拟位

读作者 §6，独立打开受支持命题的必要原件及反侧；未重跑论文或更改判分以配工作量。已读 Books 三背景及实际 owner 的关键前后段，限定查询工作树/index；已有并行修改保留。以下是证据及 owner 意见，不是对未到稿的逐字 PRE，也不是实际写后通过。

| 项 | 必要证据复核与决定 |
| --- | --- |
| UCCL-EP（7） | [v1 §3.3/Fig.7、§5.3.2–5.4](https://arxiv.org/html/2512.19849v1#S3.SS3)区分 LL 每专家写满足后更新（到达不要求全序）与 HT 每通道有序推进（需要重排缓冲）；端到端比较为 16 台 MI300X 128 卡、32 层 379B 下调模型对 RCCL，不单归因于 ordering，1→4 CPU线程和 sender extra RTT 是实有成本。Ch36 当前 2511.15076 段已有 issuer/progress/local-remote signal，未讲每种消费者只需要多强的顺序。可拟在该段落组标记后、2609.36954 完成语义块前补具体差额。 |
| Judge（7） | [v1 Remark 3、Fig.7–8](https://arxiv.org/html/2512.19905v1#S3.SS4)为受高温近似/系数条件的有限最优；GSM8K 提示原文是 **8** 条 CoT 示例而非 88，已回报作者修正。实验是公开模型与分数/独立对错的定性复现，不是通用最优停止公式。Ch20「选择目标与选择后分布」已明确覆盖 N 增大既改善 coverage 又加大误选尾部、独立选强度和 verifier，无需把本文公式写入 Books。 |
| Aegean（6） | [v1 §4.2/§6.2/§7.2](https://arxiv.org/html/2512.20184v1#S6.SS2)见可运行的组准入/共调度、跨轮稳定早停、抢占后仍需足够成员，结论以 fail-stop/部分同步和推理不降级假设为限，不能默许偶数池的半数规则或将受测 P99 当 worst-case 界。1 q/s AIME P99 772s 对 1595/2782/8749s 的不同最大轮数，需与质量反退和未同预算并列。Ch82 2607.01077 已讲证据谓词触发取消，但未把 quorum 约束贯穿整个资源生命周期；拟在该段和 FirmHive 之间只补此点。 |
| DuoCore-FS（6） | [v1 §§3.3、4.1–4.2](https://arxiv.org/html/2512.20188v1#S3.SS3)核到 uniform temporal offset、单 RTX4090、不同执行栈、主要 18/20 与 32.3 Hz；是生成频率，不是动作时限。Ch26 快慢段已具体覆盖部署陈旧性训练、刷新身份、动作消费者责任；联合梯度桥与另读原始指令仅在能改变实际设计选择时另写，不能用实验延伸复制已有宏观论点。 |
| ActionFlow（6） | [v1 §§3–4/表1–2](https://arxiv.org/html/2512.20276v1#S3.SS1)直接核跨帧打包、逻辑计时和设备内物理 KV 移位。FPS 为稳态输出，表1 Time 栏单位至少与倒数关系不自洽，不能作为单请求耗时；同 RTX5090 的 Object 73.8→71.2% 保留。Ch26 已有观测年龄/等待区分，但没有这条在同一模型上分离流水发出间隔和每帧阶段链的设计。拟在 latency 小节现有 committed-prefix 之后、「Action Chunk」标题之前，不碰正在并行修改的另一个 TD-MPC2 段。 |
| FailFast（6） | [v1 §4/Alg.1、§5 表1、App.E](https://arxiv.org/html/2512.20573v1#S4)支持当前草稿词表概率门控扩展；未达阈值停止扩展，已出草稿仍全部交给 target 验证；上一轮接受率不是可靠领先指标。Qwen2.5 7/14/32B、两 A6000、greedy、prefix cache，不授随机验证分布自动保持；EAGLE-3 仅受限比较。Ch48 已讲 parallel refinement 和 correctness owner，拟只补前视置信度改变 draft budget 的窄命题，在现有 draft 成本段后、self-speculation 前。 |
| vLLM-Kunlun（5，发布触发） | [tag 入口](https://github.com/baidu/vLLM-Kunlun/blob/v0.10.1.1/vllm_kunlun/__init__.py)、[sampler](https://github.com/baidu/vLLM-Kunlun/blob/v0.10.1.1/vllm_kunlun/v1/sample/ops/topk_topp_sampler.py)、[platform](https://github.com/baidu/vLLM-Kunlun/blob/v0.10.1.1/vllm_kunlun/platforms/kunlun.py)静态三处已核：无 k/p 直接 random_sample，存在 k/p 且指定 generators 才回 native，DP+DeepEP HT+图触发 eager；xgrammar 缺算子仅 release 所示。Ch50 已用 compiler/runtime、真实 dispatch、feature gap 和 fallback 论证为何能力要按实际路径验收；若具体版本分支不改变该设计，保报告事实和现有覆盖，不写兼容列表。 |

### 首批四处实际 PRE 与 POST

实际逐字核四份拟稿和当时原位，Ch36、Ch82、Ch26、Ch48 各准一段与自己的 marker。PRE 两点修正：UCCL 明示传输可靠但不能保证顺序且低延迟分支只要求达到所声明写入数；ActionFlow §3.1 Alg.1 是最早入流水的请求走完全链才输出，并非随便哪个动作先算完。Aegean 和 FailFast 按原拟稿。已读实际相邻章节的交接，四处限定 unstaged diff 未发现同插位其他作者的改动；没有取得整章所有权，也不触碰已暂存/其他并行段。

作者 [§8 保存与全文自读](REPAIR_20261121.md#8-首批四处-books-实际写入与作者自读) 后，本独核从磁盘读取 [Ch36](../../../../../books/part-04-training-system/36-distributed-training.md#从-collective-call-到-kernel-内-remote-memory)、[Ch82](../../../../../books/part-07-agent/82-multi-agent.md)、[Ch26](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#action-chunk-是控制闭环的时间契约)、[Ch48](../../../../../books/part-05-inference-system/48-speculative-decoding.md) 的整段和直接上下文。现场新段依次在 605、487、2987、352，以各自 `SF-2025-ARXIV-2512-19849/20184/20276/20573` 对应标记为准。前两处接通信完成/组合谓词，后两处接延迟与控制契约/草稿与验证分责；PRE 两个改词均存在、相邻既有论述未随本日改写，限定 `git diff --check` 通过。实际四处 POST 通过。三件不改书的处置按作者自读记录与现场论点复核：19905 Ch20、20188 Ch26、Kunlun Ch50 都有具体论点覆盖。冻结档和此时仍未编辑的日报实测 SHA-256 同为 §1 所录原稿值。

## 6. 第二批必要证据

独立对读作者 §7 采用的精确 v1，不重做无关附件。14 项在以下限定内通过必要证据层，尚未验收这批最终 Books 处置：

| 组 | 原文核实和必须保留的边界 |
| --- | --- |
| 19920 / 19941 / 20061 | [行为校准](https://arxiv.org/html/2512.19920v1#S3)的 uniform/Brier 与 Beta/critic 路径目标不同，风险拒答须分母一致，不以 SimpleQA 校准代替事实精度。[Raptor](https://arxiv.org/html/2512.19941v1#S3)同计算预算中 83.0% 是三块的 ImageNet 绝对 top-1，约等于原 DINOv2 ViT-B 的 98%；两块 96% 是相对量。受训替身不是原网络精确分解。[Moderation RL](https://arxiv.org/html/2512.20061v1#S4)的标签例数、训练 rollouts 和 test-time pass/maj 分开，不能换算成通用百倍性能。 |
| 20080 / 20083 / 20092 | [CBA PDF §2–3](https://arxiv.org/pdf/2512.20080v1)核到前次反馈、blocking 回退、NSFNET 模拟 GPipe/1F1B；9.83/11.96 的气泡说法不合，不用单值。[NoD-DGMT](https://arxiv.org/html/2512.20083v1#S5.SS1)探测特定变换下的次优，SigLIP-Det 有 simulator 真值协助，不能把未触发当安全。[Memory-T1](https://arxiv.org/html/2512.20092v1#S4.SS4)表2 复核 66.9→63.5 及移除 R_s 的简单/复杂反向，要求改成“session 时间接近奖励”，并和 utterance 事件时间、话语发生时间分开。 |
| 20111 / 20159 / 20169 | [ABBEL](https://arxiv.org/html/2512.20111v1#S4.SS3)的前态→后态→行动及 MEM1 相反“把整个推理文本传下去”，分开峰值上下文和全轨迹总耗费，也保全历史质量反侧。[AXIOM](https://arxiv.org/html/2512.20159v1#S5.SS3)表5 的 80.6/38.3 是同一模型在 Python 五轮评分逐一相同的比例，不是正确率；不同 judge 流程不隔离步骤数。[EM rationale](https://arxiv.org/html/2512.20169v1#S4.SS2)确为训练时按真值回采、五轮每轮一 epoch，STaR 接受较多材料且不等总算力匹配，也不验证解释的因果真实性。 |
| 20210 / 20237 / 20362 | [P-LoRA](https://arxiv.org/html/2512.20210v1#S5.SS6)的 14/21/15 是相对 vLLM 型基线逐步加组件，3.5ms/58MB 是实际表列代价，负载是函数 trace 映射且多为单 A100；不把普通分页当首创。[MemR³](https://arxiv.org/html/2512.20237v1#S4.SS4)核到反侧 81.55→68.54 或 76.65，原始 snippet 只给 vanilla 路径；App.C 类目索引映射是实质纠错，不能直接拼分。[CRAFT](https://arxiv.org/html/2512.20362v1#S9) Eq.10/表4 指明 0.0024 只是 reasoning，完整成本还有两次生成；作者 FLUX-Schnell 总成本约 0.029/为基线 2.2 倍，不声称独立测到端到端收益。 |
| 20458 / 20612 | [Laser](https://arxiv.org/html/2512.20458v1#S3.SS2)的当前/历史计划和可解析行为只承诺上下文更新，不能当持久化、工具授权或实测 cache 命中；前缀比例是定义代理，移除 register 反退支持局部选择。[EffiR](https://arxiv.org/html/2512.20612v1#S4.SS3)先剪再恢复与已训后直接剪得不同，BEIR 16MLP 55.3 对 56.1，混合 54.3/约 48% 参数；query 1.97×（doc encoder 1.82× 是另一个口径）非索引和检索端到端墙钟。 |

### 第二批两处实际 PRE 与 POST

- [Ch38](../../../../../books/part-04-training-system/38-pipeline-parallel.md#跨地域-pipeline-需要同时调度路径优先级与成本) 的 20080：独核原稿并要求把“关键路径”收窄到确实推迟依赖下计算的暴露通信，用前次标签调下一轮频隙。实读 273 新段及左右 271/275，模拟、冲突数值不采用和回退条件都保留；接在原 BACE-Pipe 的 pathfinding 与随后更多在途 micro-batch 取舍之间，不把以前的调度路线替掉。
- [Ch76](../../../../../books/part-07-agent/76-rag.md#编码容量与读出路径改变后索引也要重新验收) 的 20612：PRE 要求明确同微调设置的 MLP 55.3、Attention 53.7、全模型 56.1 的 BEIR 平均分，对照直接剪已训模型的另一套协议。磁盘读 688 新段及左右 SB-MoE/LLM2Comp，索引重验、先剪再训和反侧未被新段覆盖。两处作者保存后已实读新段全文及直接两侧，本人再读磁盘与限定 diff，通过空白检查；两处实际 POST 通过，共六处通过写后。MemR³ 不另写：现场 Ch77「关联回忆还可把」已把 subgoal 支持、共享 visited/evidence、缺口驱动取证和最终证据判定分开，v1 遮罩数值与类目改正留报告。

## 7. 第三批与具名补查证据

对读作者 §9 所列的十六个证据审阅项和一个争议项（含 Step-DeepResearch、TAVID）。下面是实际采用范围而非新 Books 编排：

| 组 | 必要证据、限制与修正 |
| --- | --- |
| 19918、19995、20014、20120、20136、20291 | Widget2Code §4/5 的 DSL 编译、执行成功和视觉相似度非交互等价；ThinkARM §4.2/Table5 的 Verify/Analyze 比例变动非因果、gold 和自动标记权限分开。VAP §3.3 是框候选→reference embedding 投票→分割/跟踪→每相机视图罩染与配套指令重写，**不是几何投影**；实物子集和错实体反侧保留。HEART-ViT 曲率决定两个裁剪粒度，Orin 的 23→13–14 ms 不免校准与微调。M³KG-RAG 的 VALOR 表4 固定 base，召回模态控制与 GRASP 要分开；judge 不当真值。CDSP-MoE 的 32k 参数、半盲对照与 task-dropout 混杂只证明小规模特定条件。 |
| 20296、20491、20557、20561、20578 | TAVID 表5/6 的指标与 20 位受试者的偏好测试衡量不同对象，视觉输入只作为声线条件。Step v1 §3–4 的原子数据、32K 文本→128K 工具条件和 SFT/RL 阶段，须与 §6 ADR-Bench 一般域 70 个和法/财各 20 专家题分开；§7.5 checklist 高分仍可堆叠信息，需保独立人审深度反侧。DSR 的 20K 选择/直接加法消融不等 50K 主训练；FlashVLM 的 A100/b1/FP16 分预算抄写，不从保留背景 token 推任意查询。Gnosis §4.4/Fig.2 在约 40% 时是**接近峰值**且正 BSS，按实际完成长度事后切片不作在线阈值或已实测节省。 |
| 20604、20606、20615、20617、20618、20619 | 20604 v1 普通高斯式与离散软吸收 prose 缺可辨识转移，表5只变 attention/steps/window，支持保留原分与中心争议而不采用 Books，重开需精确机制、独立消融或可核作者澄清。DiTracker 零样本匹配、LoRA 和 cost fusion 是三层，ResNet 细阈值反例保留。ORCA 的 92 合成/8 真实只指起始图，rollout 仍在生成环境；分开判断错与生成失败。SpatialTree 41 任务、70.7% 选择型与适应性奖励，正反侧是不同能力层，不等通用空间智能尺度。LongVideoAgent 表4 1→2 clip 的两种指标上升不能归因全套角色分工或只算模型费用。SemanticGen Fig.9 在同框架下换语义/压缩 VAE，均从零训练 10K 步；表3 压缩实验还含 VAE 分支 10K/语义 50K，是另一协议。 |

Books 的最后两项具体对读：[Ch25 的层级段](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#从单尺度预测到-abstraction--timescale-hierarchy) 已明确低频抽象轨迹/高频条件细节的不同职责、跨层错位和短 horizon 退回单层，20619 仅按这个被承载的设计记已有覆盖，不能把生成 VAE 当成动作因果。[Ch80](../../../../../books/part-07-agent/80-reflection.md) 现场 314–316 已分开 rubric、提案、条件结果和真实 observation，且实际已有未经训练 rubric 反退；Step 的训练阶段配方及异质评测留报告，不把 §7.5 的 checklist 局限写成新通用验收协议。

## 8. 实际日报与终稿验收

**结论：通过。** 本独核从磁盘完整读完 [日报](../../25/README.md) 的开头和六部分，确认当时实际稿的语义范围，直回作者。作者收到回执后只对状态、§5 普通待办和 §6 复核做终态保存，随后按[作者 §11](REPAIR_20261121.md#11-实际报告保存自读与校验)从磁盘全文自读及复验。本人读回实际终稿的改动，并将三处逐字逆替换后重新得到已完整读过的实际稿 SHA-256 `37f53db626054b0fc09d19097d1e5c0921f1929ee2f4df6a5b7b7fd801f26fc4`，确认其他正文（含全部终态保留项）无变化。通过的实际终稿 SHA-256 为 `44540d5a4bb202cd3491e39d006bbdc327d3f5cbd6aea4948b2e9511fd6cef99`，实际状态为 `完成`、§6 `结论：通过`。

- **开头、§1：** 真实冻结档与启动原稿 SHA-256 一致，原小时窗、Kimi 原候选整行（含日期、评分和链接）、原 §4 的 2355 bytes 逐字保留；补充只归前一完整 BJT 自然日。39 个唯一家族含 38 新增（37 个 arXiv 公告、1 个正式 release），不把题摘命中、重复及历史原件计作新增。
- **§2：** 14 个日源齐，实查触发单列。已核实际主题/同义组、相关标题、正控和停止点，不全读分类或周源。跨界仅用同身份原件恢复；2025 专门延期不抹掉 BJT 12-24 的常规批次，不用公告安排、提交或创建字段独立证明出版。另对读作者定点检查的 19 个跨日身份和具名停处；本独核的实际点查见 §1–4，不称逐项重做所有查询。
- **§3–4：** 39 行候选与原始证据标题、链接一一相合。依实际新增命题核分批准入、必要域、强触发和反侧；VAP 不称几何投影，Gnosis 事后约 40% 接近峰值不签运行阈值，Step 保三组不同评测协议及 checklist 反侧。普通排除做分层抽查，纠错/安全/重要日期与修订信号定点实核；Odysseus 不采操作性内容。处置为 7 整合（含原 Kimi）、5 已有覆盖、26 仅报告、1 争议暂缓。六处新 Books 的实际段落与直接两侧已逐处 POST 通过，本次复验六个对应标记各出现一次；有效原 Kimi POST 独立核后复用。已有覆盖确指 Ch20、Ch25、Ch26、Ch50、Ch77 的现有命题，非按章节同主题代签。
- **§5–6：** 19179 实证在 BJT 12-23，HyDRA 有更早同家族出版原件；仍跨日、旧刊公开日期、历史目录未恢复和 MoE-DiffuSeq 机制争议继续隔离，具名写明定点重开所需原件。平台验证停止未绕行。无未处理的普通可执行工作；本窗完成不构成无遗漏、效能或安全保证。检查了实际作者自读、当前 V3、引用路径与标题片段、限定差异和空白；机械校验不代替本次语义复核。
