# 2023-12-28 Daily：右界实榜的作者续审

来源日仅 2023-12-27 BJT。沿[主对话右界独立准入](EVIDENCE_REVIEW_SECOND.md#仍缺的准入与来源复核边界)，不重读两批已核材料或任何机构日档。下列 11 个确版 v1 均 HTTP 200；尚不是非作者证据或日级验收。

| 新稿序号与确版 | 证据及限界 | Books 处置建议 |
| --- | --- | --- |
| #24 [SLaM](https://arxiv.org/html/2312.14972v1) | §§III–VI、T1、Figs. 11–14：面向现有应用的鼓励文本任务，用盲人评校验具体任务质量，另计自动评分、时延和成本。自托管是 AWS g4dn.2xlarge 单 T4 16 GB、Ollama；同输入的图示只有 10 次，每请求与每 token 时延因输出长度不同能给不同排序，GPT-4 的每请求结果仍最快。成本示例按 1K 输入+1K 输出、1,000 请求/日和当期 API 单价外推，不测云利用率/同服务级别支出；不能认作通用省钱或替代。 | 2+2+2=6；仅报告。Ch70 有测量任务质量与总成本的共同边界；例子不支持新账法。 |
| #51 [SparseCBM](https://arxiv.org/html/2312.15033v1) | 模型与干预节：从共同 backbone 按标注概念抽非结构化 mask，再接概念投影和分类层；解释区分输入词、子网和读出。干预实验区分 oracle 修概念和冻结权重、针对误判修改 mask；需要可识别的误概念、额外反传与重跑。概念标签是训练定义，不证明模型自然因果分解，稀疏也不证明实际部署加速。 | 2+2+2=6；仅报告。Ch66 已要求说清 probe、干预和实际评价对象；本材料不把局部监督当全域解释。 |
| #58 [GroundVLP](https://arxiv.org/html/2312.15043v1) | 方法段、Fig. 3、Tables 2–3：用 GradCAM 词—图区域图和类别条件 detector 候选联合排序。候选框缺失时热图不能补回；ALBEF/VinVL 的层与聚合在 RefCOCOg 验证上选，故不是完全零调参。RefCOCO 三家族的 predicted/ground-truth 类别分列，Flickr30k Entities 是任何一个匹配框的 Recall@K，不能并作同一指标。 | 2+2+2=6；仅报告。Ch23 已区分模态表示与外部定位消费者，保署名的有限配方。 |
| #138 [HLA](https://arxiv.org/html/2312.15224v1) | [12-04 公开 PushEvent](https://data.gharchive.org/2023-12-04-7.json.gz) `33854470159` 于 07:06:43Z 把 [确版原型](https://github.com/HosnLS/Hierarchical-Language-Agent/commit/62fb0bb008c615227694bc9174f54364567615eb)推到 main，已含慢/快模式的代码与执行器，不重计原型。该版本 README 不见论文链接或成套实验。当前[作者项目页](https://sites.google.com/view/overcooked-hla/)无同期时钟，[AAMAS 正文](https://www.ifaamas.org/Proceedings/aamas2024/pdfs/p1219.pdf)为后期。这里只考虑确版 §4–5 独立的论文评价事件：四种 Overcooked 地图、慢单路/快单路/无执行器的延时和多级命令实验有可核分母；仅游戏试验，不授物理操作、真实环境安全或通用协调。 | 2+2+2=6；仅报告该论文事件，Ch26/79 的分层边界已具；如果恢复 12-27 前有同核心**评估正文**的日期，改判而不挪本窗。 |
| #248 [GFair](https://arxiv.org/html/2312.15478v1) | §§3–7、T1–3：用 10 个维度、每维抽样的组合生成开放回答，对毒性、情绪、拒答作不同测量，并对维度差异做统计；这些是定义过的文本评估人口与判分器，不等真实群体、公平阈值或公平部署。拒答统计不能替代输出内容审计。只取防御诊断，不落人口分类/决策流程。 | 2+2+2=6；仅报告。Ch66 已要求指标和人群代理独立定义与验证。 |
| #335 [deita](https://arxiv.org/html/2312.15685v1) | §§2–4、T1/T2：在作为良好底座的 Xsota 与普通池 Xbase 区分复杂度/质量/相似度；T2 的 6K 示例比较还要区分局部 50K 池与原池。DPO 的 10K 与 6K SFT 不是同一成本，MT-Bench/AlpacaEval 也不认证同 token 训练。复核找到带同题、同论坛 ID 及评审分数的早期快照，详见[竞争版本](#deita-竞争版本)。 | 原拟仅报告，现隔离：无法证实本窗确版的实质新增，不计候选，不进 Books。 |
| #432 [CBBT](https://arxiv.org/html/2312.15901v1) | §§3–4：闭源 encoder 不能反传时，输入 prompt 调整与可训练输出 adapter 分开，后者要求特征可读且有监督标签。实验用 CLIP 族图像分类切片，不是只回文本的通用 API；比较 backbone 管道使用权、特征读权限、查询费用和评估条件。只描述适配接口，不记录可用于攻击的扰动或反推过程。 | 2+2+2=6；仅报告。Ch30 已区分参数修改和适配读写范围，无通用无梯度性能结论。 |
| #445 [SuperContext](https://arxiv.org/html/2312.15918v1) | §§2.2、3 / Fig. 2、Tables 1–2：将小判别器的预测作为 ICL 新输入，仍保原问题、示例和可选解释；没有 OOD 标签参与示例，但监督小模型本身已训练。15 个 GLUE-X 切片平均 80.05% 对 SLM 79.86%／LLM 16-shot 66.67%；QA 为另一个 held-out 协议，不合算。额外模型、特征和 token 计费，不能把 receipt 当真实证据或证明通用胜过单模型。 | 2+2+2=6；仅报告。Ch75/76 已分开证据来源与最终作答，不替小模型签真值。 |
| #465 [Semantic Guidance Tuning](https://arxiv.org/html/2312.15964v1) | §3、Fig. 3、§4：将 prompt 分为主体及余下条件，按去噪阶段对当前引导与各概念分支的偏离调节。称 training-free 不等省前向，多概念依赖解析和额外条件估计；同 seed 的图和语义对照只说明这些设置，不能据相关性指认全部漏概念根因。 | 2+2+2=6；仅报告。Ch24 已把 guidance、执行步数和条件一致性分别验收。 |
| #537 [JaColBERT](https://arxiv.org/html/2312.16144v1) | §2.1、§4–5、Tables 1–2：日语 MMARCO 近邻构造候选 hard negatives 并避开高相似的潜在漏标区间；对比模型族与 in-domain 训练身份明确。限硬件做 JSQuAD validation 的 1,145 文档、MIRACL 仅评估切片；单语索引不等原始语料/检索人口全面可比，没有独立拆出负样本策略的普适增益。 | 2+1+2=5；仅报告，Ch76 已有 hard negatives 与任务/索引版本分开。 |
| #545 [跨语重排](https://arxiv.org/html/2312.16159v1) | §§3–5、Tables 1–3：CIRAL 四种非洲语言，每语 80–100 问；英文原问配原段、改译文档、先译 query 是不同配置，BM25 首轮也随语种/tokenizer 变化。nDCG@20/MRR@100 是不同分母；只有同一级候选池才能把差距归给 listwise reranker，文档翻译与调用成本未被运行品质认证。 | 2+2+2=6；仅报告。Ch76 已有召回上界与重排评价的责任，保受测翻译方向的反侧。 |

## deita 竞争版本

- [11-10 同期快照](https://github.com/papercopilot/openreview/blob/a82764fd9b6cfb0e69150a48fbfda98ea958eaf9/venues/iclr/iclr2024/iclr2024.11102023.jsonl.zst) 用 Git 对象取 `.jsonl.zst` 解压并按 `id=="BTKAeLqLMw"` 定位，得到完全同题、`Active`、评审 `3;5;6`；11-22 和 12-20 同 ID 同题，分数变更，三次 `abstract=null`。[同期会议规则](https://iclr.cc/Conferences/2024/CallForPapers#reviewing-process) 明确 11-10 评审公开及讨论阶段可改稿；这不是把 9 月投稿截止认作正文发布日期，也不以快照分数证明早期逐字内容。
- 另从[公开评审镜像](https://github.com/wutaghost/LLMscore-ICLR-OpenReview/blob/main/data/ICLR_2024/reviews.jsonl.gz) 实取 gzip，按 `paper_id` 找到带原格式优点与问题的记录 `0f9a33dd7dd75bfb`。其谈复杂度/质量量化、diversity、DEITA-6K 与随机对照、AlpacaEval/MT-Bench，且明确引用人评 Table 4。该镜像记录不带原评论的 `pdate`，不能给具体表格逐项断定首次；它与具名快照构成同核心早稿的具体反证，不只是假设存在平行投稿。
- [早期项目 README](https://raw.githubusercontent.com/hkust-nlp/deita/2b27ecaff/README.md) 的拟引用空 eprint 与 [本窗 README](https://raw.githubusercontent.com/hkust-nlp/deita/1586f38f3/README.md) 的 arXiv 链只界定项目工件。OpenReview 两个 API 返回 403 Challenge、PDF 也是 403；修订路由 200 只有前端壳；[后来的官方会议正文](https://proceedings.iclr.cc/paper_files/paper/2024/file/6091f2bb355e960600f62566ac0e2862-Paper-Conference.pdf) 非早版。仅在恢复同论坛的 12-27 前实际公开正文、可核早期修订日志或作者带日期/逐项差分时重开，先核早版评测是否覆盖 v1 §§2–4 和 T1–2；不把页数、摘要或 12-27 新 arXiv 链当新增机制。

## HLA 项目页与论文的独立时钟

- [项目 exact CDX](https://web.archive.org/cdx/search/cdx?url=sites.google.com%2Fview%2Fovercooked-hla%2F&matchType=exact&from=20231201&to=20240115&output=json&filter=statuscode:200) 实取 200，只有 `20231227023615`、原件 `https://sites.google.com/view/overcooked-hla/`。但 [id_ 回放](https://web.archive.org/web/20231227023615id_/https://sites.google.com/view/overcooked-hla/) 实际 302 至 `20240512061039id_` 的无尾斜线页，并非 2023-12-27 可读内容，不用它证明当日 PDF 或早期评测发布；无尾斜线的 exact 查询同一 CDX 对象。
- [清华实验室同题 PDF](https://nicsefc.ee.tsinghua.edu.cn/nics_file/pdf/c60e5bfc-4d9a-433f-9851-494b4fa8c55d.pdf) 首页为 AAMAS May 2024，不能补早期正文时钟。当前判断仍是 12-04 公开原型与本窗 arXiv 评价分别核，不作全球首发断言；只在恢复 12-27 前能实际读取相同 §§4–5 关键比较的正文/附件时重开。

## 具名 Replace 停点

以下从当日替换栏确认事件，版本提交日只定位确版。抽取正文/图注与 HTML 表，非工程复现或逐页视觉等同。

| 榜位 | 真实差额及处置 |
| --- | --- |
| R744 [GQA v2](https://arxiv.org/html/2305.13245v2)→[v3](https://arxiv.org/html/2305.13245v3) | 正文只新增相关工作对既有分组头的引用定位，表不变，不重列。 |
| R935 [Moirai v2](https://arxiv.org/abs/2312.04025v2)→[v3](https://arxiv.org/html/2312.04025v3) | v2 官方明确撤回以改实验，HTML 404，不采用。恢复的 v3 与[撤回前 v1](https://arxiv.org/html/2312.04025v1)实见正文与表文本同序无差额，不能把恢复说成新算法/新实测或证明原疑问消失；仅记恢复事件与限制。 |
| R948 [Diversified Preferences v1](https://arxiv.org/html/2312.07401v1)→[v2](https://arxiv.org/html/2312.07401v2) | 重写偏好定义、为 rank/KL 推导添明确式和设置，文本与公式确有差异；v1 已有 MORE / reward drift。本窗需独立校准新增机制是否只是阐明已存在估计器，不能当新算法，也不把未查完的模型段当纯排版关闭。 |
| R958 [Agent Attention v1](https://arxiv.org/html/2312.08874v1)→[v2](https://arxiv.org/html/2312.08874v2) | 可见主要正文差异是引用置入/重编号，表修改对应模型参考号，未改变数值、计算分工或所列任务。 |
| R969 [Osprey v1](https://arxiv.org/html/2312.10032v1)→[v2](https://arxiv.org/html/2312.10032v2) | [T2](https://arxiv.org/html/2312.10032v2#S4.T2) 实加 Ferret-7B Mask，Cityscapes PQ/AP/mIoU 35.57/26.94/38.40 与 ADE20K-150 是分列人口；[T3](https://arxiv.org/html/2312.10032v2#S5.T3) 新加其 LVIS、PACO 语义度量。对照方式接近不等编码器、训练或掩码来源完全一致，不能把新 baseline 当 Osprey 本身更新；短答指令叙述也有改。拟按改变评价中的输入匹配资格送独立准入。 |
| R1009 [WaveCoder v1](https://arxiv.org/html/2312.14187v1)→[v2](https://arxiv.org/html/2312.14187v2) | 方法几处行文更正、表中 Deepseek→DeepseekCoder，主要实质性约束是实现段由「8 NVIDIA A100-80GB GPUs」改为不报卡数的「NVIDIA A100-80GB GPU」；不能读成确定 1 卡，或照带旧预算。表数不变，不重列，需独核其纠错范围。 |
| R1021 [NPHardEval v1](https://arxiv.org/html/2312.14890v1)→[v2](https://arxiv.org/html/2312.14890v2) | 正文和图注抽取同序，§5 [T1](https://arxiv.org/html/2312.14890v2#S5.T1) SAS、Fewshot (0)、Yi-34b 的加权准确率由 .104 变 .598，和 [T2](https://arxiv.org/html/2312.14890v2#S5.T2) 同格加权失败率由 .800 变 .300；EDP 同两格未变。两项是表内独立统计，不能相加、归因于算法或默认重跑。在未取得作者可绑定的固定数据/判分日志前，仅留实质更正事实，冻结量化结论。需独立准入。 |

- R948 再看 v2 §§3–5：新版单列奖励漂移的经验动机并展示新增定义与 rank/KL 公式；前版 §2 已有按源分 batch、用梯度计算权重的 MORE 及同定义的 agreement/disagreement 测试分组。Tables 1–4 的主要任务人口仍是原多偏好数据分组，不能以正文新增图注或 loss 表达认成新训练机制。可供独核的是新版是否修正对估计器的解释，而非新的实测排名。
- R1021 [v2 abs 版本注](https://arxiv.org/abs/2312.14890v2)只有页、图、表数；[作者主支 12-24～29](https://github.com/casmlab/NPHardEval/commits/main/?since=2023-12-24&until=2023-12-29) 实取 200、提交组空且无下一页，[Releases](https://github.com/casmlab/NPHardEval/releases)未恢复同期绑定表格的记录。具名原件足以认定表更正，尚不知样本、判分或重跑中的哪一环，不能把新区间写进 Books。只有作者日志、准确带时钟的数据与判分改动或正式勘误再开该因果话题。

## 同批边缘项补判

- **提独立准入，不代已有批次：** N128 [社会行为 v1](https://arxiv.org/pdf/2312.15198v1#page=10) 的 HTML 404，改读 42 页 PDF。v1 核心是 GPT-4、温度 0 与 0.3 稳健性对照；勿用当前摘要的八模型叙述回填。§§3–4 拆社会学习、分配和互惠，某些结果与人类已有实验方向不同，拟审的是「保留拟人局部行为但不得换成真人」的证据验证。区别 N263 改处理变量且模型自补背景的混杂；不是公众行为的一般结论。
- **提独立准入：** N284 [Epinet 与 DoLa](https://arxiv.org/html/2312.15576v1#S4.SS3) 的 T1/T4 有直接负面边界：同 Llama2-7B 的 DoLa reference，接在小量 C4 token 上训练的 ENN 后 TruthfulQA 选择表现退步；该论文并没有证实「降低幻觉」，但给「接小的不确定度头即改进」一个专门反例。过拟合是作者解释而非因果验证；不从选择任务推出自由生成，也不和 #344 的另一类对比分支合并。
- **提独立准入：** N240 [Agent4Ranking](https://arxiv.org/html/2312.15450v1) §§III–IV 有在固定候选文档下改写同语义 query、训练共享及独立分支并约束排序波动的具体增量；唯一可审的是合成查询稳定性和损失/额外前向成本，不把提示角色或原文代理当真实人口或个人推断。N422 [KnowledgeNavigator](https://arxiv.org/html/2312.15880v1#S3.SS2) 有按实体维持关系候选排序、有限跳数检索及格式消融；MetaQA/WebQSP 的 Hits@1 不证通用或完整证据，消融主要换生成查询数和知识表示，不单证关系加权贡献。都只送窄机制校准，不据场景名称保候选。
- **代表排除：** N12 [Python 库案例](https://arxiv.org/abs/2312.14949v1)是人类专家互动得到具体优化，未给独立的模型或运行时选择机制；N188 [嵌入式 DNN 压缩](https://arxiv.org/abs/2312.15322v1)主测 CIFAR/ImageNet 与既定硬件训练搜索，不直接改变大模型产物选择或系统执行约束；N530 [情境规划](https://arxiv.org/abs/2312.16127v1)保为安全相关排除，已见摘要只支持角色推演和所造情形的判断，不认证真实动作、安全执行或独立风险量尺，不落风险场景构造；N532 [RoleEval](https://arxiv.org/abs/2312.16132v1)的双语人物知识题有明确定义，但新题数/主题人口不是检测角色遵从或真实角色安全边界的反证；N549 [Prompt 原则](https://arxiv.org/abs/2312.16171v1)合并异质原则、模型与评价口径，仅题摘要不能把其归为可通用提示机制。
