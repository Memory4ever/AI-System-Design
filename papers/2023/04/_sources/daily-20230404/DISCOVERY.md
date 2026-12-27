# 2023-04-04 Daily：北京 04-03 首批校准交接

本日作者记录，非最终筛选或独立复核。北京时间 04-03 自 UTC 2023-04-02 16:00 至 04-03 16:00，不含右端。

## 原件与边界

- [官方 CS 日榜 UTC 04-03 03:18:59](https://web.archive.org/web/20230403031859id_/https://arxiv.org/list/cs/new)，共用缓存 `20230403.arxiv.20230403031859.html.gz` 解压 SHA-256 `c1e9555fec58c04356016d92aa1323c78ea636b53e873ad8ef3071fe4b0e69f1`，实读 dateline 和分页标记 `announced Mon, 3 Apr 23`、1–432 全在一页，New 1–241，Cross 242–277，Replace 278–432。浏览标题用于找主题，不因原榜完整而声称完整题摘或版本筛选。New #237 VC-1 的机构首次说明需定点核重（不同于把各家下一次 arXiv 公告重当第一次公开）。
- [当日 DataCite 查询](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-04-02T16%3A00%3A00Z+TO+2023-04-03T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1) 共用缓存 `20230403.datacite.json.gz` 实核 3 页、643 条跨分类 DOI，仅作为身份/版本补检；未从 bulk 推个案注册方。用实际日榜判本窗事件，不把 metadata 日期、投稿日期或月份当原文。
- [Google Research 当日 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-04-02T16%3A00%3A00Z&published-max=2023-04-03T16%3A00%3A00Z&max-results=50) 实读共用文件 `2023-04-03.google.atom.xml`，未见 entry；不包含 DeepMind 或 Google Pubs。不扫周频或混元。

## 首批已读完整题摘，待独立准入

题摘取上述官方榜，对语言模型训练/生成、模型测量、视觉扩散/表示、量化/模型执行及 Agent 协作缩小题目。作者已读下表各完整题摘，尚未据摘要采数或给出深入结论：

| 原始材料 | 暂定决定与原因 |
| --- | --- |
| New #5 [oBERTa](https://arxiv.org/abs/2303.17612v1) | 拟入选，TRAIN-PRETRAINING：剥离已有剪枝/蒸馏组合宣传，核同属 encoder 家族的 RoBERTa 为何下游才剪与预剪的代价不同，以及冻结 embedding、起始权重的分别贡献。 |
| New #31 [Test Time Re-ranking](https://arxiv.org/abs/2303.17703v1) | 拟入选，AGENT-RAG：直接 query–gallery 表示不对齐时，利用 gallery 内部相邻结构二次排序；训练用跨项交互、部署仅单图表征，需检验图库两两比较预算和无交互条件。 |
| New #42 [BOLT](https://arxiv.org/abs/2303.17727v1) | 拟入选，TRAIN-DISTRIBUTED-TRAINING：稀疏 CPU 原生训练分支有别于稠密 GPU 同应用部署；核触发的稀疏计算、模型和真实 CPU/GPU 对照是否可比，不能套 LLM 或接受 headline。 |
| New #55 [CAMEL](https://arxiv.org/abs/2303.17760v1) | 拟入选，AGENT-MULTI-AGENT：只核角色分配、原先人工驱动对话的替换，以及是否出现可观测角色/终止失败；只审普通协作，不读或采用攻击、工具入侵等例子或工作流。 |
| New #132 [FP8 versus INT8](https://arxiv.org/abs/2303.17951v1) | 拟入选，INFER-TENSORRT-LLM：相同位宽不提供同一量化误差、尺度粒度与硬件成本；只核同任务 PTQ/QAT 条件和硬件分析边界，不采用普遍 INT8 优于 FP8 的结论。 |
| New #211 [How Efficient Are Today's Continual Learning Algorithms?](https://arxiv.org/abs/2303.18171v1) | 拟入选，TRAIN-PRETRAINING：避免遗忘不等便宜地更新，比较相同数据流上全量重训与增量方法的累积计算/驻留，须保精度、回放和预算的基准。 |
| New #216 [A Closer Look at Parameter-Efficient Tuning in Diffusion Models](https://arxiv.org/abs/2303.18181v1) | 拟入选，MULTIMODAL-GENERATIVE-PARADIGMS：区别 adapter 读点/写点与参数量，验证位置控制能否保留基线行为；“少微调参数”不等显存、训练成本、速度同幅下降。 |
| New #234 [DIME-FM](https://arxiv.org/abs/2303.18232v1) | 拟入选，MULTIMODAL-REPRESENTATION：由已对齐 teacher 给无配对的公开图像和文字传递跨模态几何，改变小模型的配对数据约束；不称没有 teacher、训练数据同预算或所有分布都保持。 |
| New #238 [∞-Diff](https://arxiv.org/abs/2303.18242v1) | 拟入选，MULTIMODAL-GENERATIVE-PARADIGMS：让去噪可在连续坐标查询，训练子采样与部署分辨率支持不必同一像素网格；待核 mollification、实际分辨率、资源与细节保真，不采用“无限分辨率”。 |
| New #17 [Medium-size GPT Spanish reward model](https://arxiv.org/abs/2303.17649v1) | 代表性排除：单闭域迁移加训练奖励模型，原题摘未指出新的奖励构造、优化方式或限制成立条件，仅有可行性。 |
| New #231 [A Survey of Large Language Models](https://arxiv.org/abs/2303.18223v1) | 代表性排除：完整摘要只证汇总预训练/适配/使用/评估与资源，没有本窗新设计、约束或原始测量。 |

主协调非作者已独读上述九个完整题摘和两个排除，通过限定准入。九份 exact-v1 的必要方法、对照及不采用范围已记入[日报 §4](../../04/README.md#4-证据与知识整合)；非作者证据复核仍待进行。下一步只定点检查相关 New/Cross/Replace 和两家较早机构稿，不由公告日重列已有公开事件。

## 同期机构与智谱新增准入交接

- [Anthropic Research 精确重放](https://web.archive.org/web/20230403035605id_/https://www.anthropic.com/research)为当窗 03:56:05Z，实际读出 1 项精选、15 条带原日标签的列表，最晚 03-16、尾项 2021-12-01；本窗 0，不把捕获日冒作内容发布日期，不代机构其他未归 Research 的入口。其余 11 个精确 CDX 都在第二轮实际返回 HTTP 200 `[]`：`openai.com/research`、`research.google/pubs/`、`deepmind.google/research/`、`research.facebook.com/publications/`、`qwenlm.github.io/`、`www.deepseek.com/`、`platform.kimi.com/blog`、`www.zhipuai.cn/zh/research`、`ernie.baidu.com/blog/zh/`、`www.minimax.io/blog`、`www.minimaxi.com/blog`。查询统一以 UTC `from=20230402160000&to=20230403155959&output=json&filter=statuscode:200&limit=6`。首轮 10 个 TLS 失败没有冒作零结果。
- OpenAI [News RSS](https://openai.com/news/rss.xml)实际 1,492 item，按北京转换本窗为 0，近邻是北京 03-24/04-05。Meta [Newsroom 限定 UTC 04-02～04-04](https://about.fb.com/wp-json/wp/v2/posts?after=2023-04-02T00:00:00&before=2023-04-04T23:59:59&per_page=100&_fields=link,date_gmt,title)只有一项 Meta Spark 资讯，UTC 04-04 11:00:56，确定窗外。Seed 年档实际 US/CN 论文/博客四切片 11/0/0/0，`has_more=false`，按 `ArticleMeta.PublishDate` 本窗 0。只对这些实际出口作断言。
- Git 捕获树以 committer epoch `[1680451200,1680537600)` 对官方 ChatGLM / ERNIE legacy 逐窗查询，前者 12 条（含分支和合并），后者 0；仅用来定位具名原件。公开推送 [04-03 07Z](https://data.gharchive.org/2023-04-03-7.json.gz) 事件 `28155982273`（07:24:02Z）主支提交表明确含 `ed9631a96be154f689ed8b32870d858cd1673998`；[精确 diff](https://github.com/zai-org/ChatGLM-6B/commit/ed9631a96be154f689ed8b32870d858cd1673998)只改 `ptuning/README.md` 的已有 checkpoint 使用说明与仅第一轮条件，无运行时发布，代表性排除。#372 [PR API](https://api.github.com/repos/zai-org/ChatGLM-6B/pulls/372)于本窗合并到 `dev`，不是主支公开时间；另读 `ec06941` [精确补丁](https://github.com/zai-org/ChatGLM-6B/commit/ec069419becceac2d69a07149c07b9fc564e19db)仅增另一个 Gradio 演示脚本，显式 `share=True`，不是已存在默认值变更，15Z 没有命中同仓主支推送，不用提交戳定日或补成新模型能力。
- **拟独立准入：ChatGLM-6B P-Tuning 训练 pad label 修正**。原始 [04-03 11Z PushEvent](https://data.gharchive.org/2023-04-03-11.json.gz) `28162295057` 为 `public=true`、`THUDM/ChatGLM-6B`、`refs/heads/main`，UTC `11:36:21Z` 即北京 `19:36:21`，首父 `fd172db3324...`、head `a1fcd5218244...`、提交数组包含 [5de005540878b057be34601084a5803dcec08d01](https://github.com/zai-org/ChatGLM-6B/commit/5de005540878b057be34601084a5803dcec08d01)。实际补丁在 `preprocess_function_train` 内先填充 labels，随后**仅当** `ignore_pad_token_for_loss` 开启时把 pad 标签改成 `-100`；显式的输入 pad 和评测分支没改。[同期 HF f82b180 的实际 loss 消费](https://huggingface.co/THUDM/chatglm-6b/blob/f82b180d8df205f2f5adfe7e991f72cbeefd718f/modeling_chatglm.py#L1174)移位后执行 `CrossEntropyLoss(ignore_index=-100)`，因此有 padding 且 flag 开启时，误把 pad 作为训练目标的路径被去除；不因代码证明训练指标或历史生产结果提升，也不将未锁定的 HF 版本冒作每次部署。拟 `2 + 1 + 2 = 5`，纠错定点深审，与先前两个评测前处理/转发事件不同。实际 Ch29 `监督位置与反向计算路径也要分开` 及紧邻的 loss mask policy 已具体覆盖，拟不写书。

## 补充题摘校准队列

均为当窗原榜同 ID 完整题摘；这里不把尚未核精确版本的效果写入日报。拟保留任务外仍有可迁移机制或实验边界的条目，不因第一批准入量关闭。

| 条目 | 拟判断和独立核验问题 |
| --- | --- |
| [#21 TernaryMixOE](https://arxiv.org/abs/2303.17658v1) | 拟准入；粗 OOD 基线不能代表细粒近类拒识，核同训练/评价人口的分类层次和近类对照，不泛化检测保证。 |
| [#59 iBaML](https://arxiv.org/abs/2303.17768v1) 与 [#72 Scaling Path](https://arxiv.org/abs/2303.17805v1) | 分别拟准入；前者限贝叶斯双层优化中隐式梯度的近似与计算条件，后者限无限宽两层 ReLU 代理路径从核到 rich 的初始化刻度，不能把代理当实网训练轨迹。 |
| [#63 AceCoder](https://arxiv.org/abs/2303.17780v1) | 拟准入普通编程子集；检索与先产测试/API 计划是两条独立干预，核相同生成器和预算下是否有拆分对照。 |
| [#71 CloFormer](https://arxiv.org/abs/2303.17803v1) 与 [#98 FDT](https://arxiv.org/abs/2303.17878v1) | 分别拟准入；固定共享局部卷积与 token 条件增强的混合需核同预算和 ablation；TinyML 只有部分网络新添可用的跨算子铺块工作点，不把额外路由审计视为零费用。 |
| [#85 ProcedureVRL](https://arxiv.org/abs/2303.17839v1) 与 [#233 Paprika](https://arxiv.org/abs/2303.18230v1) | 两个独立方法待准入；前者对时序顺序与变体显式建模；后者用流程图生成伪标签。核同骨干 ablation、叙述/图可能泄露任务标签与跨域适用性，不能把二者当同一机制。 |
| [#110 单图训练多视角生成](https://arxiv.org/abs/2303.17905v1) 与 [#202 MPF](https://arxiv.org/abs/2303.18139v1) | 分别拟准入；前者把伪深度提供给条件生成训练，后者按深度融合跨视图并以渲染头聚合，不以局部新视图或存在体积表示证明真实 3D 几何。 |
| [#113 Selective KD](https://arxiv.org/abs/2303.17910v1) 与 [#192 UKP-SQuARE v3](https://arxiv.org/abs/2303.18120v1) | 分别拟准入；同一 NAT 选择 teacher 输出，分别核质量与学生可学性；QA 专家选择/早融合/晚融合需核可比的速度和效果，不采用平台发布本身。 |
| [#117 语义空间与操作 affordance](https://arxiv.org/abs/2303.17919v1) / [#134 Diffusion Action Segmentation](https://arxiv.org/abs/2303.17959v1) | 前者只保语义选择后掩码条件对操作选择的有限作用，不授实机安全；后者需隔离迭代监督本身和 diffusion 私有增量，比较实际固定视频任务的边界。 |
| [#162 Simple ODG](https://arxiv.org/abs/2303.18031v1) | 拟准入为基准纠偏：同一 open 域协议下简单特征匹配竞争复杂 meta-learning；标准审阅需核 held-out 域、未知识别与 ensemble/mixup 全费。 |
| #112 `[2303.17908]`、#156 `[2303.18013]`、#178 `[2303.18080]`、#220 `[2303.18190]` | 排除或定点补读：#112 的可用实证只是在放射图任务采用人工短语定位 proxy，不作为普遍扩散可解释性主张；#156 只给常见监督式对比适配的平均任务提升，未给机制条件；#178 扩散生成目标域数据的可迁移差别须与已有纹理转移的同语义、同样本预算对照，尚不能直接入表；#220 是风险文档组织与示例集合，不以现有摘要当部署风险验证，不读或采用示例中的利用细节。 |

复核阻塞缩到具体对象：第二批 15 项首版[准入通过](ADMISSION_SECOND_INDEPENDENT.md)，作者已按受限命题读确版方法与必要对照并入[日报 §3–4](../../04/README.md#3-候选与判断)；非作者尚未签这些证据或 Books 决定。`5de0055` 与第一组两个重要修订已获[定点独立回执](PRE_AND_PENDING_INDEPENDENT.md#5-待办定点准入)并入日报。初筛已关闭项不因原表有 432 个条目一律深读。

- #178 [DATUM exact-v1 §§4.1–4.3/Tables 1–3/Fig. 5](https://arxiv.org/html/2303.18080v1#S4)定点关闭。Table 3 在同 ResNet-101 或 MiT-B5 骨干报告 RAIN、PT+CDIR 风格基线和 DATUM，例如 MiT-B5 53.4、54.0、57.2 mIoU；原表未证明三个生成来源共用完全相同的已知内容、生成图片数或生成/下游适配预算。DATUM 以一个真实目标样本拟合，再产生 2,975 张图；Fig. 5 的等样本数只对真实目标图与 DATUM 合成图，真实同数仍更好，不是对纹理基线的同费控制。§4.3 部分消融还只用一个随机目标图。不能把整包收益归给「重组场景而非换纹理」，拟维持不准入，保留反例；若可取得固定目标图、内容与图片数/适配预算的风格移植对照，只定点重开 #178，不据已见结果给真实控制或跨域迁移许可。

## 重复与替换版本定点复查

- New #237 [VC-1 exact v1 §§4–6](https://arxiv.org/html/2303.18240v1#S6)对读已有[03-31 Meta 机构原页](https://ai.meta.com/blog/robots-learning-video-simulation-artificial-visual-cortex-vc-1/)。前者给冻结表征、少样本 MAE 适配和大数据端到端适配的逐任务控制；后者已经公开 17 项 CortexBench、匹配从零训练、任务适配后接近强基线等主张，并直接指向该论文和公开仓。表 5 包含少样本端到端反退与大样本 MAE 反退，适合限定上一份家族主张；未证明本窗有脱离 03-31 已披露论文的新实验事件。不重复列，本日不把后来版本结果倒填到 03-31 机构稿。
- **拟独立准入重要修订**：Replace #338 [SAG v5](https://arxiv.org/html/2210.00939v5) 对 [v4](https://arxiv.org/html/2210.00939v4)。核心 attention mask 与模糊分支非本窗新增。实读 v5 §6.3/Table 4 新增 50k 图像 DiT-XL/2 固定 CFG 有/无 SAG 对照，FID 2.27→2.16；v4 `Orthogonality with CG` 没有 DiT+CFG 这一控制。只采原来需额外分类器的控制之外，针对所测 classifier-free 路径有一条共存证据；不拿标题的“orthogonality”证明梯度独立、跨模型通用或等延迟。另有示例但不当等费证据，额外去噪求值单独计。同一家族不重复评分；以当窗原榜确认该更版事件，见[完整版本履历](https://arxiv.org/abs/2210.00939)。
- **拟独立准入重要修订**：Replace #351 [TAP-Vid v2 §7](https://arxiv.org/html/2211.03726v2#S7) 对 [v1](https://arxiv.org/html/2211.03726v1) 及 [NeurIPS 2022 §5.5/表 3](https://proceedings.neurips.cc/paper_files/paper/2022/file/58168e8a92994655d6da3939e7cc0918-Paper-Datasets_and_Benchmarks.pdf#page=10)。原正式稿**已经**有 PIPs 优于 TAP-Net 的 DAVIS 行，不算新。v2 实际新边界是同一 PIPs 在 1080p DAVIS 的 AJ 48.6 对常规 256×256 的 42.0，且作者声明更高分辨率不是与其他方法可直接相比的公平赛道；个别行报告值和子集标记也变化，不能把表间差拼成总体进步。拟只采用分辨率适配与同一评价人口分责，不建立公平排名或运行成本结论。同家族不重复评分；新分辨率测量依当窗版本，不回填 2022。
- 已排除的特定版本侧差：Replace #278 [1902.09037v2](https://arxiv.org/html/1902.09037v2) vs v1，正文改动是引用年份与版本注，关键五隐层实验口径无变化；#300 [VRL3 v3](https://arxiv.org/html/2202.10324v3) vs v2，新增资源链接与澄清离线数据为专家示范，早版三阶段模型和 Fig.4 对照仍同，无新机制；#392 [NeuKron v2](https://arxiv.org/html/2302.04570v2) vs v1 主正文、表和范围内实质主张一致；#397 [扩散 ELBO v3](https://arxiv.org/html/2303.00848v3) vs v2 的主正文及表一致，不导入后续 v4+；#414 [reward machine v2](https://arxiv.org/html/2303.14061v2) vs v1 的主正文及表一致，不导入后续会议版；#430 [跨文化对齐 v2](https://arxiv.org/html/2303.17466v2) vs v1 是提示表格式修整，评价主体及主要正文不变。以上定点结果不宣传所有补材逐字无差异。

### 第二组确版差额交接

本表保存校准前的判断。最终处置见[非作者裁定](REPLACE_SECOND_INDEPENDENT.md)与[日报 §§3–4](../../04/README.md#3-候选与判断)：#302 只纠正精度，#303 不新增候选（v2 Table 3 已有 v3 Table 2 的逐项数），#340 的 v1 附录 A–C 无 v2 Appendix F/Fig. 28 的 ImageNet/ResNet-50 对照，保留这一新增实证。其余四项按各自版内对照入表。

均以官方日榜的 Replace 序号定位本窗版本；以下现版原件与前版对应方法/评价都已定点对读。只提交实质差额，不重复评分或改写首公开日。

| Replace/确版 | 原判断、实际增量、采用范围与提案 |
| --- | --- |
| #302 [Dojo v3](https://arxiv.org/html/2203.00806v3) → [v4 §V-A](https://arxiv.org/html/2203.00806v4) | **拟重要修订。** v3 已有内点求解的隐式梯度、落地约束与滑动漂移；v4 新的 Fig. 7 在关闭重力、无接触、无弹簧阻尼的自由浮动多体实验分别量守恒量：Dojo 所测动量到机器精度，100 秒能量仍有随步长变小的有界振荡。它区分「有界能量误差」与「守恒量精确」，不能推广到有接触、机器人控制或更快仿真。不同积分器和参数不作单机制因果，优先仅报告该新测试。 |
| #303 [CDDP v2 §6.3](https://arxiv.org/html/2203.00936v2) → [v3](https://arxiv.org/html/2203.00936v3) | **拟仅留原始记录。** v2 Table 1 已有 VCL-BSSM 和 CDDP 的同一 AUC 结果，已有记忆读入转移模型的消融；v3 保存这两张表原数并增加同一基线按任务数的数值拆分，Sine 首任务 NMSE `0.13/0.16`、两任务 `0.97/0.88`（基线/本法），确实说明不能把累计优势说成初始优势。反证留在这里；新增拆分未引入新基线、任务协议或更新规则，不将整个家族重列。若独核认为首任务反向是一条足以改变采用的新增证据，只重开此差额。 |
| #312 [MixMIM v3 §5](https://arxiv.org/html/2205.13137v3) → [MixMAE v4 §6](https://arxiv.org/html/2205.13137v4#S6) | **拟重要修订。** 原填其他图 token、双重重建和掩码消融不是新机制。v4 Table 9 把多图交错填满输入与同样 75% 遮蔽的两图加 `[MASK]` 分开：四图为 84.8 top-1 / 49.9 mIoU，对两图加 `[MASK]` 84.4 / 49.0；两图 50% 是 84.6 / 49.9，五图 80% 回到 84.5 / 49.5。Swin-B/W14、默认 300 epoch 下才成立；同遮蔽率不等同每步解码目标数和全训练成本。拟仅报告此次新条件对照。 |
| #340 [Data Augmentations v1](https://arxiv.org/html/2210.06441v1) → [v2 §§3–5](https://arxiv.org/html/2210.06441v2) | **拟排除为非重要修订。** 两版 Fig.2 固定随机视图单/多次替换、Fig.4 跨 CINIC-10/CIFAR-10、§4.1 prediction averaging/orbit/E2CNN 和 §5 随机性–平坦度对照已同；重写图例和解释，未把实质不同的增广或评价口径带进这些主张。不能拿 v2 的新措辞冒充第一次提出数据等价量或不变性基线。 |
| #370 [MetaPrompt v1 §§4–5](https://arxiv.org/html/2212.04196v1) → [v2 §§IV–V](https://arxiv.org/html/2212.04196v2) | **拟重要修订。** 双模态、非对称对比和 episode 已有；v2 同一 base/new 测法新增 MaPLe 一列和 episodic/AC/MOS 分项，11 数据集平均 H 为 79.09 对 78.55，也有单集 96.26 对 96.58 的反例（两版自己的 Meta 行也有变化，不作跨版因果）。该对照收窄「新类一律受益」；额外支路与预算不明，不据均分证明 episodic 单独优于全部设计。拟仅报告新对照。 |
| #374 [StyleDomain v1 §4](https://arxiv.org/html/2212.10229v1) → [v2 §§4–5、Table 3](https://arxiv.org/html/2212.10229v2) | **拟重要修订。** 原已有 StyleSpace 直接方向及扩展参数空间；v2 加入将 80% 小幅坐标归零的固定版本，同 FFHQ StyleGAN2/DiFa 12 个 one-shot 域，dense StyleSpace 与 sparse 分别 6.0k/1.2k 参数、0.644/0.638 quality、0.298/0.299 diversity；完整 DiFa 0.734/0.215 是另一质量–多样性点。物化 delta 小不等压缩整个生成器或加速推理；拟仅报告方向稀疏门槛和协议。 |
| #378 [STEPs v1 §3](https://arxiv.org/html/2301.00794v1) → [v2 §§3–4](https://arxiv.org/html/2301.00794v2) | **拟重要修订。** v1 LSTM 与固定时邻域；v2 换两层 Transformer 并用预抽取原始帧特征的距离扩大正样本时间集合，把部分远处重复步骤从假负例移出。在 v2 同表的 loss 分项里，MC2→BMC2 为 F1 34.2→36.4 / IoU 16.6→18.0；不是整版 v1→v2 主表差值，不同时归因两个变化。依赖冻结特征和同视频同步，加宽也可能合错相似帧；不把简单视频分段替换真实动作世界状态。拟仅报告本次正例噪声取舍。 |

## 书稿写前提案

四处分别只认一个知识 owner。Ch23 DIME-FM 已获主协调独立 PRE 及单段写入授权，作者按下文写入 `对齐不是把向量拉近这么简单`，另由非作者[读实际正文与相邻段完成 POST](PRE_AND_PENDING_INDEPENDENT.md#books)。主协调亦已[独立读过 Ch24 两处及 Ch28 一处实际正文并签 POST](BOOKS_POST_REMAINDER_INDEPENDENT.md)，章节写权已释放。Ch28 明确样本/特征驻留及存储预算，Ch24 适配器分开 DreamBooth ANOVA 与 Flowers Fig. 7，∞-Diff 区分 Table 3 的训练采点与生成查询网格。未改 DIME、NeuralField-LDM、Adam 或 Cortical。

**Ch28 `TRAIN-PRETRAINING`：** 在 `模型压缩的 Baseline 必须绑定训练预算与可执行粒度` 的 `如果新增训练数据分批到达，架构选择的时点也会改变。`（GrowCLIP）段后插入。前段计入跨批超网与结构搜索；本段补上固定分类骨干的更新全费和最终表现不能互代。

> 数据逐批到来不等训练总量自然变少。对类增量分类，除最终表现和样本或特征的存储预算，还要计入每批新数据、被反复重放的历史样本、模型扩张与实际更新次数。[ResNet18 的有限 ImageNet-1K 对照](https://arxiv.org/html/2303.18171v1#S3.T1)中，若干逐批方法的累计单样本反传数超过离线基线；压缩中间特征并冻结早期层的分支虽减少保留特征的存储与更新，末态 top-5 仍低于离线。表含原论文转引和不完全相同的课表，更新次数不是 FLOPs 或时间，存储预算不等运行时显存峰值。更新策略须在同数据可用性、分类课表和质量要求下验算历史重放、样本与特征存储和全部训练；迁移到新顺序或生成模型前，保留固定模型续训和周期性全量重训作独立对照。<!-- source-family:SF-2023-ARXIV-2303-18171 -->

**Ch23 `MULTIMODAL-REPRESENTATION`：** 在 `对齐不是把向量拉近这么简单` 里解释 `s_ij` 和批内对比配对目标的段之后、`另一种模态不必进入学生模型` 段之前。相邻方法改变同模态正例；本段改变图文学生的监督来源，不合并两机制。

> 没有逐样本配对标签时，也可以把监督交给已有图文空间，而不是把同一批里的图和文字硬配。让对齐教师为独立抽样的图像与文字产生相似矩阵，学生按行和列匹配其归一分布；学习的是相对图文关系，教师的几何并不是新样本的人工配对真值。[DIME-FM 的有限对照](https://arxiv.org/html/2303.18232v1#S4.SS2)只蒸馏图像编码器并保留教师文字编码器；文字库缺少可视概念会退步，保像间距离的额外损失在部分评价也有反向变化。等图像推理 FLOPs 不等教师预训练、文字筛选、全部相似矩阵和学生训练总费一致。若教师覆盖、文字人口或下游读出不合，保可信成对监督或原模型，并独立验证目标任务；不由学生无配对输入推论全链无配对训练。<!-- source-family:SF-2023-ARXIV-2303-18232 -->

**Ch24 `MULTIMODAL-GENERATIVE-PARADIGMS`，扩散条件适配：** 在 `主体参考、文字字形与中间计划需要不同的条件读口` 开头说明文字条件分工的段之后、`参考人口还会改变` 段之前。区分条件原本在哪里，与适配模块从哪里读、向哪里写，避免把加入 adapter 与新增专用条件混同。

> 接入扩散适配器时，先区分从哪个激活读取、在什么位置写回，以及分支有多少可训练参数。读点决定分支能看到哪些条件；相同写回处也能消费不同信息。[Stable Diffusion 的受限位置对照](https://arxiv.org/html/2303.18181v1#S5)固定每项任务的适配器参数预算：小样本主体定制的方差分析中，读点比所测写点和函数形状更能解释差异；花卉迁移另用 FID 比较，所测读取文本条件或 cross-attention 输出的分支较强。这依赖具体 U-Net、参考人口和 CLIP 相似度或 FID，不保证保留身份、换骨干仍最优或减少总显存。应以同预算的原基线和候选读写点在目标条件上对照，计入冻结主干前向、激活、适配训练与完整采样，保留简单适配或全量微调的回退。<!-- source-family:SF-2023-ARXIV-2303-18181 -->

**Ch24 `MULTIMODAL-GENERATIVE-PARADIGMS`，扩散状态的离散化：** `Diffusion 与 Flow Matching：用迭代更新组织生成状态` 中 Flow Matching 总述段之后、`连续路径还可在不改变采样步数的情况下改变每步计算量` 之前。现有段落讨论固定 latent 网格上的粗细计算；本段先声明训练/查询网格是两份接口。

> 当前状态也可以先定义为连续空间上的场，再决定用哪些坐标表示它，而不把去噪器输入和输出绑定到训练图像的固定网格。[∞-Diff 的受限对照](https://arxiv.org/html/2303.18242v1#S3.SS2)用平滑核同时改变数据和白噪声的离散表示，再由神经算子用随机坐标子集训练，采样时换一套坐标网格。坐标可查和能恢复真实细节是不同要求：论文只演示有限分辨率，较少点会降低部分质量，超分编码也会丢信息。要分开登记原始训练分辨率、积分近似点数、平滑尺度和输出网格，再对照全网格训练、稀疏计算及完整求解器费用；分辨率或目标质量失配时保留受验网格，不能用可查询批准任意分辨率的细节保真。<!-- source-family:SF-2023-ARXIV-2303-18242 -->

### Ch23／Ch24 写前定位复查

- **DIME-FM 唯一段落**：当前 Ch23 第 2644 行只有一个 `SF-2023-ARXIV-2303-18232`，实际正文与上面的单段拟稿一致，非作者 POST 已通过。精确差额是：上文以已知同索引图文配对作对比分类；本段改为冻结、已配对训练的教师提供独立抽样图像与文字之间的行/列软标签，学生仅改图像塔、继续消费教师文字塔；下文则变的是同模态正例，三件事都不改采样状态。保持 v1 §3/§4.2 中只匹配图像侧推理 4.4 GFLOPs、不是全训练预算，以及图内关系项的反侧。**Ch24 新增 DIME 段数为零**：其 owner 是 Ch23 表示对齐，不是生成；不复制、不移动这一处已验正文。
- **Ch24 唯一拟先写的相邻段（如所指是 ∞-Diff）**：当前 Ch24 第 560 行的 Flow Matching 总述讲同一状态上的时间积分；第 562 行 FlexiDiT 是对原 latent 网格的单步粗细 patch 计算；随后 RAS 仍在同一网格复用未重算位置。上面的 ∞-Diff 段只拟插在第 560/562 行之间，解释空间场及训练坐标子集与部署查询网格的区别；不替换上下段，不碰 §2,570 附近由另一稿承载的 NeuralField-LDM。v1 Table 3 的 1→1/8 点仅该 FFHQ128 配置，FID_CLIP `3.15→6.48`、作者相对速度 `1.0→1.6×`；Fig. 2 的 64–1024 是有限查询演示，不能合成“任意分辨率细节相同”。独立 PRE 原限保留，实际写权及 POST 仍由主协调分配。Ch24 条件 adapter 是第 1228/1230 行间的另一处候选，不在这次单段写权内。
