# Daily Research — 2023-05-31

**规范：** V3
**窗口：** 2023-05-30 ～ 2023-05-30
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T13:27:48+08:00

## 1. 结论

两份 05-30 官方回放同序 1,039 个 ID，非候选量。本日采用 34 个首次家族和七个重要修订；#671 Concepts 的 arXiv 修订已核实，但跨来源首次公开未定，隔离于 §5，不计入采用数。DPO 的闭式关系不保证有限模型族上的两种训练最优解相同；MeZO 节省反传激活但不免总前向费用；模型编辑在普通邻域题上保住排名也可能漏报分布漂移。[Ch31 和 Ch49](../_sources/daily-20230531/BOOKS_POST_INDEPENDENT.md)分别整合奖励分布与无原语料 QAT，实际写后独立复核均通过。分组与整日复核见 §6。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1,492 个 item 用原 `pubDate` 转北京，05-30 窗内零；Process Supervision 的 `2023-05-31T07:00:00Z` 不在本窗 | 已检查 | 只限 RSS 可见 News |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)精确原窗 CDX 空；[06-09 原档](https://web.archive.org/web/20230609031542id_/https://www.anthropic.com/research)仅证后邻目录见 05-24/05-04 等条目 | 受阻 | 缺本窗机构研究目录实物，不判全源为零 |
| SRC-GOOGLE-AI | [同窗 Google Blog Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-29T16%3A00%3A00Z&published-max=2023-05-30T16%3A00%3A00Z&max-results=50)零条；[DeepMind Research](https://web.archive.org/web/20230530075627id_/https://www.deepmind.com/research)与[Publications](https://web.archive.org/web/20230530021151id_/https://www.deepmind.com/research/publications)原档均为 25 条，卡片日期从 05-29 到 01-25；后页从 01-20 向前。Google Publications 20:36Z 邻档已跨北京日且只有脚本壳，需加载的原 JSON 回放 404 | 受阻 | 实际目录卡片和 Atom 均不支持全机构首发覆盖；未用脚本壳判零 |
| SRC-META-AI | [Newsroom 日期页 API](https://about.fb.com/wp-json/wp/v2/posts?after=2023-05-29T00:00:00&before=2023-05-31T23:59:59&per_page=100&_fields=link,date,date_gmt,title)三项：唯一当窗 [Meta Spark Garden](https://about.fb.com/news/2023/05/using-spark-ar-to-power-the-rare-space-garden-experience/) 05-30 `12:41:22Z` 是 AR 展示，不含新增模型/训练或执行证据；[FAIR 旧出版目录本窗原档](https://web.archive.org/web/20230530064724id_/https://research.facebook.com/publications/)十张日期卡标 06-19 至 08-06 | 受阻 | 旧档后页不提供本窗首发，正式发表标签不等原文发布日期 |
| SRC-QWEN | [Qwen 博客](https://qwenlm.github.io/)精确原窗 CDX 空；官方仓可见产品线的历史资料不能裁为当窗目录 | 受阻 | 需要本窗技术目录或原始条目 |
| SRC-DEEPSEEK | [DeepSeek 官方](https://www.deepseek.com/)精确原窗 CDX 空，现有官方仓的身份日期不是本窗技术目录 | 受阻 | 需要本窗技术目录或原始条目 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)精确原窗 CDX 空，现代官方产品线仅作身份核对 | 受阻 | 需要本窗技术目录或原始条目 |
| SRC-TENCENT-HUNYUAN | 按用户要求保持暂停，不查询 | 受阻 | 仅待用户明确解除 |
| SRC-ZAI | [ChatGLM-6B main 日期页](https://github.com/zai-org/ChatGLM-6B/commits/main/?since=2023-05-29&until=2023-05-31) HTTP 200，实读 `commitGroups=[]`；[同窗 GitHub API](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-05-29T16%3A00%3A00Z&until=2023-05-30T15%3A59%3A59Z&per_page=100) 200 `[]`；Research 精确原窗 CDX 空 | 受阻 | 只关闭该仓分支日期子查询，不替机构研究目录 |
| SRC-BYTEDANCE-SEED | [2023 年档 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)论文 US/CN、博客 US/CN 分别 11/0/0/0，均已到终页；`PublishDate` 折算后本窗各零 | 已检查 | 当代可见年档，不等于当时技术发布全集 |
| SRC-BAIDU-ERNIE | [ERNIE develop 日期页](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-05-29&until=2023-05-31) HTTP 200 `commitGroups=[]`；[同窗 GitHub API](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-05-29T16%3A00%3A00Z&until=2023-05-30T15%3A59%3A59Z&per_page=100) 200 `[]`；技术 Blog 精确 CDX 空 | 受阻 | 只关闭该仓分支日期子查询，不替机构研究目录 |
| SRC-XIAOMI-MIMO | [小米 2025 Q1 官方披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)明确首代 MiMo 于 2025 年 4 月开源 | 不适用 | 仅该模型线，不外推小米其它历史研究 |
| SRC-MINIMAX | [Research Blog](https://www.minimax.io/blog)精确原窗 CDX 空，现有切片不是同期原件 | 受阻 | 需要本窗技术目录或原始条目 |
| SRC-ARXIV | [双原榜与辅查](../_sources/daily-20230531/DISCOVERY.md#窗口公告与停止范围) `Tue, 30 May 23`，New 555/Cross 64/Replace 420；DataCite 同窗双段 8 页、1,161 唯一登记、与榜相交 619 ID，非新论文数。[作者停止点](../_sources/daily-20230531/TAIL_EVIDENCE.md)记录 New/Cross 主线题目筛选、具名原件/确版核验及版本判差 | 已检查 | 限该日期 cs 榜和记录的主题边界；未逐条读全部摘要、全文或修订，不声称无遗漏或 arXiv 站外首发全覆盖 |

## 3. 候选与判断

此表列 34 个首次家族（32 New、2 Cross）与七项实质修订；重要修订不重复评分。#671 Concepts 保留北京时间 2023-05-30 的 arXiv Replace 身份，因跨来源首发未定暂缓采用，不列为第八项，不支持正面结论或 Books。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Direct Preference Optimization](https://arxiv.org/pdf/2305.18290v1) | 2023-05-30 | 固定参考下用成对偏好直接优化策略；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`TRAIN-DPO` [Ch34 参考策略与 KL 最优解](../../../../books/part-04-training-system/34-dpo.md#kl-constrained-最优策略)及相邻同 prompt 差分和有限策略类反例。 |
| [MeZO](https://arxiv.org/pdf/2305.17333v1) | 2023-05-30 | 共用种子重建原地扰动，以双前向更新避开反传状态；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28 零阶更新分支](../../../../books/part-04-training-system/28-pretraining.md#不保留反向图时更新仍须可复算)；零阶预算与分布式归约仍分责。 |
| [LLM-QAT](https://arxiv.org/pdf/2305.17888v1) | 2023-05-30 | 不取原语料，让高精度教师产生前缀和软目标，适配 W/A/KV 误差；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 量化准备路线](../../../../books/part-05-inference-system/49-tensorrt-llm.md#ptq-与-qat-是产物形成方式不是两类推理-kernel)，[独立 POST](../_sources/daily-20230531/BOOKS_POST_INDEPENDENT.md)通过。 |
| [FairEval](https://arxiv.org/pdf/2305.17926v1) | 2023-05-30 | 答案互换后先按内容身份读回，再聚合独立评价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小样本与特定评审者，分开位置校准和额外采样，不能保证普遍一致。 |
| [Reward Collapse](https://arxiv.org/pdf/2305.17608v1) | 2023-05-30 | 有界同题排序目标可让异题奖励分布同形，需区分排序和绝对/分布尺度；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31 标量读出与胜率识别](../../../../books/part-04-training-system/31-rlhf.md#标量读出与胜率识别)，[独立 POST](../_sources/daily-20230531/BOOKS_POST_INDEPENDENT.md)通过。 |
| [GILL](https://arxiv.org/pdf/2305.17216v1) | 2023-05-30 | 冻结语言表示经映射接图像生成器，另学检索/生成选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部长输入与生成质量指标分歧，不改语言到视觉消费者的通用接口。 |
| [Lazy Learners](https://arxiv.org/pdf/2305.17256v1) | 2023-05-30 | 有受控表面相关与反侧时，原分数不能判断 ICL 学的是任务还是捷径；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定分类/抽取的诊断，不外推自然发生率或通用鲁棒性。 |
| [FISEdit](https://arxiv.org/pdf/2305.17423v1) | 2023-05-30 | 小改图像时保同次交互背景并有条件复用旧特征；2 + 2 + 2 = 6 | 深入完成 | 仅报告：原 v1 的摘要/表格冲突按表限定，两设备的局部速率不代请求总时延。 |
| [AAR](https://arxiv.org/pdf/2305.17331v1) | 2023-05-30 | 从来源 LM 学读者偏好的检索读出，迁移到没有联合训练的目标 LM；2 + 2 + 2 = 6 | 标准完成 | 仅报告：迁移会随任务、读者和索引变化，不能将单组证据写成普适 plug-in。 |
| [Fine-tuning Happens in Tiny Subspaces](https://arxiv.org/pdf/2305.17446v1) | 2023-05-30 | 用实际微调轨迹找子空间，区分子空间维度与所选方向；2 + 2 + 2 = 6 | 标准完成 | 仅报告：轨迹尤其在同任务估计时不是免费 artifact，不改一般 LoRA 结论。 |
| [Hallucinating References](https://arxiv.org/pdf/2305.18248v1) | 2023-05-30 | 直接问自报和跨会话附带字段一致是两个诊断；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控参考生成与搜索真值，不以自检或样本率替代原始引用。 |
| [NeQA](https://arxiv.org/pdf/2305.17311v1) | 2023-05-30 | 否定子任务在换提示/家族时可出现相反的规模趋势；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限平衡二选任务，不把拟合趋势当机制识别。 |
| [SelfAware](https://arxiv.org/pdf/2305.18153v1) | 2023-05-30 | 在可答与不可答两类上分别验拒答与误报；2 + 1 + 2 = 5 | 标准完成 | 仅报告：语义检测是代理，不认证概率校准或可靠拒答策略。 |
| [SwiftSage](https://arxiv.org/pdf/2305.17390v1) | 2023-05-30 | 按失败信号切换快速执行和慢速计划，一次计划可供多步消费；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限普通模拟任务的调用与得分对照，不采用任何实地或科学操作。 |
| [Honey, I Shrunk the Language](https://arxiv.org/pdf/2305.17266v1) | 2023-05-30 | 小词表、低预算 MLM 的尺寸/形状比值并非处处同斜率；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限受控小模型，不设通用计算阈值或扩大适用任务。 |
| [GITM](https://arxiv.org/pdf/2305.17144v1) | 2023-05-30 | 固定模拟接口，把拆解、文本状态、反馈和记忆分开验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Minecraft 沙箱、外部知识和调用次数不同，不给真实执行授权。 |
| [Multilingual Tokenization](https://arxiv.org/pdf/2305.17179v1) | 2023-05-30 | 共享词项与按语种分配对不同层级迁移的影响可以反向；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限同一小模型训练和词表/探针，不能设通用共享词表目标。 |
| [PuMer](https://arxiv.org/pdf/2305.17530v1) | 2023-05-30 | 文本指导图像 token 裁剪与模态内合并分别生效；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定 cross-modal encoder 和选批协议，不与 ViT 单图压缩速度横比。 |
| [DiffRate](https://arxiv.org/pdf/2305.17997v1) | 2023-05-30 | 学逐层 token 压缩配额，不把率固定为常数或每输入即时选率；2 + 2 + 2 = 6 | 标准完成 | 仅报告：冻结骨干仍付率搜索，实测吞吐只对应给定大批图像配置。 |
| [CounterFact+](https://arxiv.org/pdf/2305.17553v1) | 2023-05-30 | 编辑局部性同时按邻域输入条件和分布变化检查；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单事实编辑的防御性压力测试，不作为安全、普遍知识更新或多步编辑保证。 |
| [Map-tuning](https://arxiv.org/pdf/2305.17691v1) | 2023-05-30 | 冻结下游模型，以另训的映射把知识嵌入接到输入；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限配对实体/任务，不证明在线可热更新或知识进入权重。 |
| [Weak Teacher Distillation](https://arxiv.org/pdf/2305.18239v1) | 2023-05-30 | 弱教师质量、软监督权重和学生初始化有不同反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：窄 MLM/GLUE 配方，权重时程未被该对照认证。 |
| [Mix-of-Show](https://arxiv.org/pdf/2305.18292v1) | 2023-05-30 | 单概念 LoRA 制备、中心合成与空间控制分别约束多概念冲突；2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通对象/场景的有限合成对照，融合后仍有损失。 |
| [RAPHAEL](https://arxiv.org/pdf/2305.18295v1) | 2023-05-30 | 扩散模型的空间专家与时间专家影响不同的选择和成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：与外部模型的比较不配平训练预算，局部采样速率不能代服务吞吐。 |
| [Learning Two-Layer Neural Networks, One (Giant) Step at a Time](https://arxiv.org/pdf/2305.18270v1) | 2023-05-30 | 单步与少步训练可见的特征方向不同，依赖目标的条件耦合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两层 Gaussian teacher-student 理论的首步界、两步结果、一般猜想分列。 |
| [PFNs for Bayesian Optimization](https://arxiv.org/pdf/2305.17535v1) | 2023-05-30 | 用预训练先验预测器作为超参搜索 surrogate，收益依赖先验与初始化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定目标评价次数并非端到端同成本，PD1 先验非未见任务校准。 |
| [TMPLM](https://arxiv.org/pdf/2305.17367v1) | 2023-05-30 | 区分翻译记忆召回的域内近邻质量和消费端对候选译文的依赖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：语言对与数据域内的检索质量对照，不重写通用 RAG 约束。 |
| [COWP](https://arxiv.org/pdf/2305.17590v1) | 2023-05-30 | 在封闭域规划器失败时另验开放域知识建议是否形成可执行重规划；2 + 2 + 2 = 6 | 标准完成 | 仅报告：家庭任务模拟，不采用真实执行或安全保证。 |
| [KoSBI](https://arxiv.org/pdf/2305.17701v1) | 2023-05-30 | 防御性评估分开模型采样、候选筛选及人评实际交付质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：韩语构造总体和指定模型，不能当通用安全验收。 |
| [FuseCap](https://arxiv.org/pdf/2305.17718v1) | 2023-05-30 | 文本监督经视觉专家补全后，要以相同评价文本另验最终收益；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限数据的人评反侧和监督质量，不把扩写变成事实标签。 |
| [LEAP](https://arxiv.org/pdf/2305.17740v1) | 2023-05-30 | 比较跨语言提示分支选择时区分分支前信号和默认分支运行后反馈；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不能由额外运行和两次读出的高值批准单调用路由。 |
| [Oasis](https://arxiv.org/pdf/2305.18084v1) | 2023-05-30 | 将已归并的事故影响证据与生成摘要的可用性分别评价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单组织运维资料与人评，不验自动归因、修复或告警因果。 |
| [ContextDET](https://arxiv.org/pdf/2305.18279v1) | 2023-05-30 | 上下文物体词预测和图像中对应框的位置需分别交付、核验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：CODE 数据和选定视觉 token 配置，不作其它定位任务保证。 |
| [Treff](https://arxiv.org/pdf/2305.17719v1) | 2023-05-30 | 冻结音文底座后将带标签支持集作为另一个打分消费者；2 + 2 + 2 = 6 | 标准完成 | 仅报告：少样本分类的支持集、预测成本与全量微调反侧，不能视为普适音频适配。 |
| [REx v3](https://arxiv.org/pdf/2203.14645v3) | 2023-05-30 | 重要修订：把同低位余量校正加入 LLM 权重对照及累加器代价讨论；不重复评分 | 深入完成 | 仅报告：新增证据只限 OPT W4/A16 和分离的理论操作开销，不能给执行计划新保证 |
| [VIMA v2](https://arxiv.org/pdf/2210.03094v2) | 2023-05-30 | 重要修订：补预训练起点的对照和留出干扰物压力，不重复计旧控制器；不重复评分 | 深入完成 | 仅报告：仿真内固定任务与前端，未跨环境或实机验证 |
| [Parsel v3](https://arxiv.org/pdf/2212.10561v3) | 2023-05-30 | 重要修订：新增在 HumanEval 配近候选数测 GPT-4 下程序分解，分开用生成测试选解与任一成功；不重复评分 | 深入完成 | 仅报告：限良性测试驱动代码题，不能拿近似样本数代总费用或普遍可靠性 |
| [Vcc v2](https://arxiv.org/pdf/2305.04241v2) | 2023-05-30 | 重要修订：新增 MRA Attention base 4K 同长度参照，单序列更快不保证每项质量更优；不重复评分 | 深入完成 | 仅报告：三项 encoder-only 开发集的局部对照，不授线上解码、吞吐或 SLO |
| [Solving Diffusion ODEs with Optimal Boundary Conditions v2](https://arxiv.org/pdf/2305.15357v2) | 2023-05-30 | 重要修订：改写原边界推导的先验与反向唯一性步骤，结论仍需独立条件；不重复评分 | 深入完成 | 仅报告：只记录证明修订及不可采用的最优性主张，不重计无变化的实验 |
| [DMPS v2](https://arxiv.org/pdf/2211.12343v2) | 2023-05-30 | 重要修订：新增同一底座的 DDNM+ 对照，使图像质量口径与耗时反侧可核；不重复评分 | 深入完成 | 仅报告：只限所测噪声线性退化、恢复质量与单样本耗时，不推非线性和服务成本。 |
| [DSBM v2](https://arxiv.org/pdf/2303.16852v2) | 2023-05-30 | 重要修订：新增实际图像域迁移的噪声扫描，整体逼真度与逐图保持有反侧；不重复评分 | 深入完成 | 仅报告：指定语义变换、分辨率、两类质量量尺；无统一噪声最优值。 |

## 4. 证据与知识整合

### [Direct Preference Optimization](https://arxiv.org/pdf/2305.18290v1)

v1 §§3–5/式 (3)–(7) 先在固定参考下求 KL 正则奖励的最优分布，再用同 prompt 的 Bradley–Terry pair 消掉归一化项，不显式拟合奖励或在偏好优化环节在线 rollout；仍需要 reference、偏好对、候选数据制备与训练。TL;DR 图 2 同 GPT-J SFT 起点，两种策略均以温度 0 生成摘要，由 GPT-4 相对参考摘要评分，DPO 约 61%，PPO 约 57%；温度不是评审调用参数。表 1 是另一对照，温度 0.25 的 DPO 对温度 0 PPO 的人评为 58%，简单与简洁版模型评审为 47% 与 54%。不通算两个分母，也不将单轮对话中 best-of-128 的代理比较称为受控 PPO 结果。Ch34 已把代数等价、reference 支持、离线对数据和有限模型类目标可能不同分开；不另写。

### [MeZO](https://arxiv.org/pdf/2305.17333v1)

v1 §2/算法 1 用同种子在原参数附近重建相同的扰动，先把同批两次 forward 的差取成方向系数，再恢复并原地更新；不保 dense 扰动或反传梯度，不能省参数本身和工作区。§3.4/Figs.3–4 在 MultiRC 平均约 400 token 的单 80GB A100 设置，作者所列可容纳上限是全返传播 OPT-2.7B、prefix FT 6.7B、MeZO 30B；175B 单独是外推，不作实测。表 1 OPT-13B 的 11 个任务中并非都接近 FT（如 CB 67.9 对 83.9）；表 3 可用不可微指标更新也不意味胜过交叉熵。原显存比较未配平 checkpointing、FlashAttention 等路线，累计前向、数据、调参与达到目标用时另算。Ch28 已保前向估计/更新职责和高维噪声、总费及一阶回退，不新增书段。

### [LLM-QAT](https://arxiv.org/pdf/2305.17888v1)

v1 §2.1–2.2/式 (4)：原预训练模型自产续写供训练前缀，再以相同前缀的教师分布做 logits 交叉熵蒸馏；选中的采样 token 不是硬真值。学生量化线性层的权重/输入，按设置量化 KV。表 1 的 LLaMA-7B W4/A8/KV4，八项零样本均分 60.7，SmoothQuant 43.2、全精 66.2；表 3 则固定 W4/A6 比语料，纯 top-1、采样、短确定起始后采样的均分 60.6/62.9/63.1，WikiText-2 训练的域内 PPL 更低但零样本均分 58.1。保两套口径和反侧，不能把教师生成、学生训练或实机格式验证省掉；§5 未提供低位硬件实现，4-bit 激活仍不足。Ch49 已整合原语料不可用时的前缀与监督分责，实际写后已独立通过。

### [FairEval](https://arxiv.org/pdf/2305.17926v1)

v1 §§3–4/Table 4 对 80 个 Vicuna-13B/ChatGPT 回答对，使用随机呈现给人工标注者及多数结果；GPT-4 的 Ans-exp、MEC、MEC+BPC 准确率为 52.7/58.7/62.5，κ 为 .24/.30/.37。MEC 改模板且采用三次证据采样；BPC 再按候选身份合并双序读数，不能把联合升幅全归换序，也不能把多数意见当真实事实。另付评分请求、顺序映射与人工核验，不由一次总体一致度保证全部切片。

### [Reward Collapse](https://arxiv.org/pdf/2305.17608v1)

v1 §2.1 设 `r∈[0,1]`、各题候选数相同且完整做题内比较、共享效用函数，模型可让各题独立求受限最优，再研究极限奖励分布；这不是所有分数变相同，而是不同题的题内分数分布可同形。§3/Figs.1、3–4 用回答词数作为构造奖励，8,192 训练题和 16 留出题，每题 8 个候选；DeBERTa V3 在固定目标下出现类同分布，按提示条件选 utility 后可区分分散与两端集中的目标。实验未证明真实偏好强度、DPO/PPO 行为或绝对校准。Ch31 已补不同题的分布形状也不是排序标签自动提供的；实际写后已独立通过。

### [GILL](https://arxiv.org/pdf/2305.17216v1)

v1 §§3–5/Table 1–3 把语言隐态映射到既有图像生成器的条件空间，检索/生成是另一个判别消费者。VIST 纯一条 caption 的 CLIP 相似度为 GILL 0.581 对 Stable Diffusion 0.592，但五条 caption 时为 0.612 对 0.598（五个随机种子）；进一步输入历史图像那行只在 GILL 提供，不作同输入胜负。表 3 在 CC3M 的 FID 15.31 又不及 Stable Diffusion 13.94。较全上下文可帮助条件匹配，不是语言模型直接生成像素；另付映射、检索与外部去噪。

### [Lazy Learners](https://arxiv.org/pdf/2305.17256v1)

v1 §§3–4/Table 2–3 以同评测的干净与反捷径读数分开审查，另用控制排除只是示例文字变化的一部分解释。OPT-13B 的 SST-2 干净值 96.03，并不阻止在指定反侧显著退步；不同尺寸/任务并非单调。仅用于提示监督与改变表面相关后的独立回归，不复述触发实例、不把限定诊断写成可通用操纵的机制或自然错误率。

### [FISEdit](https://arxiv.org/pdf/2305.17423v1)

v1 §3/Fig.2 先用少量去噪识别改动区域，保留未改块的历史中间特征，再对不适合稀疏化的操作保回退。§4.1/Table 2 在 768×768、编辑面积 5% 时对相应 SD 路径，TITAN RTX 的 U-Net 迭代速度 1.83→8.14 次/s、A100 PCIe 40GB 为 3.86→13.1 次/s，即约 4.4×/3.4×；摘要将两设备倍率写反，此处按表与 §4.1，不作端到端或实机 SLO。面积 30% 某些速度收益较小；§5 限制指出低分辨率稀疏不足、每步尚需约 1GB 额外存储。掩码制备、缓存层级搬运、目标文本吻合与背景一致性都另算；只采普通图像编辑。

### [AAR](https://arxiv.org/pdf/2305.17331v1)

v1 §§3–5/Table 1/Fig.4 以可访问来源 LM 对文档的读入偏好作正例信号，再将已训检索器给未联合训练的目标读者。表 1 的 175B InstructGPT 用 ANCE 分支，MMLU 汇总 60.2→62.2、PopQA 34.7→52.0，但 MMLU STEM 65.7→62.0；不能只看汇总或把比较说成只换索引，没有另训检索器。训练标签、证据语料、读者 checkpoint、在线搜索和输入 token 都是费用，目标任务还须验检索内容是否被消费和结论是否有依据。

### [Fine-tuning Happens in Tiny Subspaces](https://arxiv.org/pdf/2305.17446v1)

v1 §§3–4/Table 1 比同任务轨迹提取主方向和随机子空间，BERT 的 GLUE 汇总为全参数 82.13、随机 72.54、轨迹 81.21；多数任务维度 32，MNLI 64，部分任务落后全参数。§4.3/Fig.2 的跨任务投影另测，不能拿同任务先训练出的方向当已免费迁移。须计产生轨迹及拟合投影的训练/存储费用；这是参数空间方向约束，不等模块内 LoRA 因子或普遍极低维。

### [Hallucinating References](https://arxiv.org/pdf/2305.18248v1)

v1 §§3–4/Fig.5 由 200 个 ACM 主题各生成 5 个题名，用 Bing 搜索代理标签并人工抽验 120 条；直接自报与独立会话后检查作者字段一致性的诊断作用不一。ChatGPT 的间接 ROC AUC 0.782，等分母的直接口径并不等价；仅在构造的题名集合有效，结果仍会错，不能把同一模型的自洽当文献存在证明。重复请求、字段匹配和正式出处核验各有费用。

### [NeQA](https://arxiv.org/pdf/2305.17311v1)

v1 §3.2/Fig.2 的平衡二选 NeQA，随机正确率 50%；在所测四个模型家族中零样本有三个呈逆向，少样本含推理提示又改其曲线。§4/Fig.4 将问答和否定理解分题验证，所拟两项曲线是解释而非同单因素因果。提示更换还改变上下文和答案提取程序，评估须固定题面、选择映射、型号和抽取器，不外推跨任务规模规律。

### [SelfAware](https://arxiv.org/pdf/2305.18153v1)

v1 §§2–4 和 App.A.2 用可答对照约束一律拒答的捷径，按和不确定性表达的 SimCSE 相似度评估，窗口与 0.75 阈值是作者的代理选择。GPT-4 和两位人参与者的评估各限 100 条，原文未保证两个子样本相同；其余模型多跑全套。不把自然语言表达差直接作模型校准排名，仍需人工复核错误拒答、含糊与实际真值。

### [SwiftSage](https://arxiv.org/pdf/2305.17390v1)

v1 §§3–4/Table 1/App.D 只采用控制器分工和仿真汇总统计：由快速动作提议，受阻时再请求慢速计划并缓冲候选步骤。表 1 的全基准 30 类汇总互动得分 84.68 对 ReAct 36.43，不是另行抽出的普通任务子集，也不是同预算对照；附录逐动作 API token 的 757.07 对 ReAct 1971.03 不含快速模型训练、环境和完整墙时，也不等真实机器人成功率。不使用任何领域操作示例。

### [Honey, I Shrunk the Language](https://arxiv.org/pdf/2305.17266v1)

v1 §§4–5/Fig.3/Table 3 先限定缩词表的百万级 MLM，作者在极低计算范围观察到拟合斜率失配；不能把其约 `2.2×10^15 FLOPs` 门槛当大型自回归规律。表 3 的约 1.25M 形状在过滤 GLUE 上一组有预训/无预训为 48.22/47.98，另一组为 47.20/48.69；不是正文所称每个形状都正增益。必须保表里的反侧和过滤口径，不把训练曲线和整体任务能力混合。

### [GITM](https://arxiv.org/pdf/2305.17144v1)

v1 §§3–4/Table 2–3 的 Minecraft 普通目标固定模拟器接口；表 3 在单局 12,000 步、每子目标 30 次查询限额下，先有分解/反馈/外部信息时最终目标 35.0%，再用记忆为 67.5%。记忆已利用此前运行，不能当成零交互且同外部信息的跨系统比较；表 2 不同代理的训练轨迹与知识接入不配平。本机不需训练 GPU，不等于省掉外部 LM 推理、环境和记忆编制费用。

### [Multilingual Tokenization](https://arxiv.org/pdf/2305.17179v1)

v1 §§2–4/Fig.3/Table 5 用固定总词表容量比较共享程度；六语言实验中 JSD 越高表示重叠越低，和 POS/依存的 Spearman 为 +.395/+.463，和 NLI/检索为 -.516/-.648，NER 的 -.111 不显著。去重叠仍可用不同 token ID 表示相同字形，不能把词表设计、语种覆盖、切分长度和探针作用混成一个因果。实验含缩小模型和线性探针，不作大规模模型的共享比例处方。

### [PuMer](https://arxiv.org/pdf/2305.17530v1)

v1 §§4–6/Table 1/3 在跨模态层用文本筛图像 token，再分模态做合并。ViLT VQAv2 的 69.5→68.9 配 1.76× 例/s，分别移除筛除或合并时倍率为 1.52×/1.46×。ViLT 用 GTX 1080 Ti，METER 用 A40；吞吐各取 30 秒内峰值批量，与固定同 batch 的峰值内存是两套比较，不直接作单样本时延。前端视觉占主要开销的模型收益边界见 §8，须计蒸馏、布局、真实输入与精度。

### [DiffRate](https://arxiv.org/pdf/2305.17997v1)

v1 §§4–6/Table 1 训练可微的离散率代理，再把每层率应用到固定 ViT 骨干，删 token 与合并 token 可同时配置。ViT-H/MAE 一组是 FLOPs 167.4→103.4、299→450 张/s、ImageNet top-1 86.88→86.72；另一档继续减计算也继续失分。A100、FP16、batch 1024，仅是这套推理；骨干不微调仍有三轮率搜索，不等没有训练成本或可同 PuMer 跨模态负载横比。

### [CounterFact+](https://arxiv.org/pdf/2305.17553v1)

v1 §3/Tables 1–3 在良性编辑的回归审计中对相邻事实改变测试上下文，再比较原/编辑后的下一 token 分布；普通邻域得分并不能覆盖这类条件。对 GPT-2 XL 的 ROME，原 CounterFact 与加强条件的邻域得分为 .76/.14，平均邻域 KL 为 `1.5e-6`/`3.3e-5`。这是两种不同测试条件，不是重训不同 edit；较大 KL 是漂移提示，不是真值或现实危害量尺。保人工构造与两次读出成本、单次编辑/单步口径，不输出测试诱导细节，不外推多轮或连续编辑。

### [Map-tuning](https://arxiv.org/pdf/2305.17691v1)

v1 §§3–4/Table 2 在已适配的 BERT 保参数冻结，只学外部实体表示到输入空间的映射。普通任务映射在 EntityQuestions 41.7→49.0，却使 Wiki-ET 77.5→76.6；另用任务监督的映射升至 58.9/78.9，不算同训练预算。实体识别、外部表示和插件训练都付费，命中外部文字或局部提高不能证明知识改进已写入模型或支持在线刷新。

### [Weak Teacher Distillation](https://arxiv.org/pdf/2305.18239v1)

v1 §3/Figs.2–4 在缩减 MLM 语料和固定学生的受测设定，较弱教师使 GLUE 开发集汇总 79.89→81.33，但更弱教师会反退。较重软损失部分任务学得较快，较轻的后期开发集更好；将小教师部分参数映射作初始化不必有益。教师前向、软权重和学生初始化各有费用，作者提议的随训练调权不能从这组比较当成已经验证的时程。

### [Mix-of-Show](https://arxiv.org/pdf/2305.18292v1)

v1 §§3–4/Table 1/Fig.7 把单概念制备、中心梯度融合与采样的区域约束分开。普通对象切片的图像对齐从单概念到融合，普通 LoRA .864→.778，作者方法 .868→.846；但文本对齐的融合结果分别 .795/.745，不能写两指标都占优。受测融合仍损失，合成 LoRA/采样与验证要付费，不由范围有限的对象结果批准无限概念或身份应用。

### [RAPHAEL](https://arxiv.org/pdf/2305.18295v1)

v1 §§3–4/Fig.6b/c 以空间条件和时步分别路由；去模块的 CLIP–FID 曲线在多种 guidance 权重上比较，不把每种最优 guidance 当固定同一工作点。40 输入 token、专家都被使用的作者分析中，六空间专家带来约 24% 推理速率下降，并伴 FID 改善；指标为图像 DDIM 步/s，不是完整请求。外部大模型比较的训练预算不同，不能把作者最终 FID 全归路由。

### [Learning Two-Layer Neural Networks, One (Giant) Step at a Time](https://arxiv.org/pdf/2305.18270v1)

Cross #618。v1 §2.1/Theorem 1 给定高斯 teacher-student、首非零 Hermite 阶数与步长，线性规模样本下的首步可只学到一个方向；较高阶需要更大的样本阶数。§2.2 的一般多步阶梯是猜想，Proposition 1 在附加条件下支持第二步，Fig.4 的一组有限样本模拟成功、另一组仍卡住；App.B.9 的对称教师给不出现阶梯的反例。保样本、步数和目标耦合三个条件，不拿两层研究给真实 Transformer 设 batch。

### [PFNs for Bayesian Optimization](https://arxiv.org/pdf/2305.17535v1)

v1 §§3、7.3/Fig.4 下半图、App.Table 2：PFN 预训练出先验预测器，再由采集准则给训练超参搜索提议；PD1 是 18 个五维离散任务、每题 5 seeds、每法 50 次目标评价，同一题 seed 复用一个初始已知点。BNN 先验输给 HEBO，HEBO+ 先验才反超；更强的用户先验由这 18 个任务的最优区间构造，不是盲转移。36 个任务与 Sobol 起始对照属 BayesMark §7.2，不并入 PD1。需另计先验生成及预训练、候选提议和每次目标训练的成本，不作等墙时或部署最优结论。

### [TMPLM](https://arxiv.org/pdf/2305.17367v1)

New #118，v1 §§3.5–3.7/Figs.4–5。对同一 DGT-TM 英德翻译，按输入相似度召回的同域翻译对优于随机同域或异域对照；选错记忆并不能靠同一个提示消费者自动补偿。以机器译文取代记忆目标后，DGT-TM 和 IT 两组随门槛变化的表现不同；作者所测让模型消费现成机器译文的条件没追上直接使用该翻译系统。反例限这些语料与消费者；索引、检索和上下文长度也有代价，不把翻译对的结果外推到一般知识证据的召回。

### [COWP](https://arxiv.org/pdf/2305.17590v1)

New #236，v1 §§3–4/Fig.8/Table 4。封闭域规划器描述可执行动作与约束；计划受阻才请求语言模型补上下文，并由规划器再验，不直接把自然语言当已执行动作。普通家务模拟的 12 项任务各 150 次试验，任务完成率 67.8% 对同表最好其余方法 61.8%，情形处理率 36.9% 对 30.1%；两指标不同分母。多了语言模型调用和重新规划，仍有大量失败；仿真不覆盖实物感知误差、操作权限和安全。

### [KoSBI](https://arxiv.org/pdf/2305.17701v1)

New #292，v1 §§4.2–4.4/Table 5/Figs.2–3。只采防御性评估：在所测韩语情境的人评子集，八候选采样再排序使三种模型的负向标注率平均下降 16.47 个百分点；GPT-3 被标为模糊的生成占比未下降，连贯性也可退步。表 5 自动判定“样本集合至少有一条合适”是另一口径，不是单次生成安全率或用户收到正确回复的概率。采样、评分器及独立人评各有成本，不外推到其他语种、场景或安全认证。

### [FuseCap](https://arxiv.org/pdf/2305.17718v1)

New #300，v1 §§3、4.3–4.4、5/Tables 3–4。视觉专家和语言模型扩写训练 caption。表 3 的 enriched 和 standard 测试文案本身不同，不拿 R@1 直接归因于训练。表 4 固定 standard 微调/测试时，比较两种预训练文案的 CIDEr 是 126.5 对 128.7；固定 enriched 微调/测试另有 111.4 对 123.1，不能混成同一种分数。人评有 27.06% 图像偏好原文，扩写仍会加无支持实体；另付视觉标注、语言生成与误标签检查成本。

### [LEAP](https://arxiv.org/pdf/2305.17740v1)

New #310，v1 §§6.1–6.2/Tables 5–7。无上下文 MAB 的结果接近最佳固定方案；有上下文分支先执行默认策略，把这次奖励作为选择下一策略的输入，再以两次读出的较大值作为观察奖励。因而所报对照既不是单调用选路，也不能在生产没有对照答案时直接取得同样的 F1 信号。硬件或墙时收益未随题配平；要按策略执行和评分分别计费，人评与自动代理也不可合并。

### [Oasis](https://arxiv.org/pdf/2305.18084v1)

New #468，v1 §§4、6–7/Tables 1、4/Fig.5。先分出已归并的事故影响信息，再评价文字摘要。数据来自同组织 18 个真实系统。收到的 54 名事故负责人排序中，32 人把 Oasis-DaVinci 列在五种自动摘要首位；人工原文单独展示，不参加同次排序。表 4 只对归一化单位的摘要生成计时，不是从发现到处置完成；相关输入、专业核阅和实施仍各有成本。不采用对根因、修复或事故级 SLO 的推断。

### [ContextDET](https://arxiv.org/pdf/2305.18279v1)

New #546，v1 §§3–4/Tables 2–3。生成上下文应提及的对象词以后，另由视觉框模块定位。表 2 同一消融加入局部视觉 token 后 AP@1 为 4.0→10.4；表 3 同配置的局部 token 从 9 到 16 时 AP@1 反降至 9.9。给定文本或猜对类别不认证位置；多加 token 也要付计算并重新核命中率。只限 CODE 的对象与评价集，不拿这一局部消融替换其它底座或跨开放场景的定位证据。

### [Treff](https://arxiv.org/pdf/2305.17719v1)

Cross #588，v1 §§3–4/Tables 1、3。冻结 CLAP 仍能用支持集相似度加权已有分类读出。ESC-50 每类 16 条有标签支持样本，零样本 CLAP 82.60、免微调适配器 87.75、训练适配器 92.21，复做的全量 CLAP 微调为 95.30；表 3 的一条支持样本对另一适配器并非占优（85.26 对 86.45）。支持样本、缓存与在线匹配都要付费；这些分类比较不等音频生成或跨域适配保证。[单 DOI 和公告边界](../_sources/daily-20230531/TAIL_EVIDENCE.md#cross-日期核验)只判 arXiv 窗口。

### [REx v3](https://arxiv.org/pdf/2203.14645v3)

Replace #668。v2 已有低位量化后对余量展开，不把机理当作此窗首次。v3 §3–4 Table 3 追加 OPT-13B W4/A16：固定 SQuant 一路，在七个普通推理任务平均 51.33→53.91，原全精 54.61；PowerQuant 在 BoolQ 70.43→69.45，修正并非逐切片都赢。用附加低位余量换误差，并不是保存同一实际字节；生成余量、格点和累加对齐、存取及计算须另计。App.E/Table 6–7 给部分卷积与 BERT 的累计操作开销，不是 OPT kernel 的设备实测或请求延迟，不用于批准真实吞吐。

### [VIMA v2](https://arxiv.org/pdf/2210.03094v2)

Replace #738。v1 已有控制器尺寸、数据量和 prompt 规模对照。v2 新增 App.E.3.3/Table 12：L4 用 10% 轨迹时，VIMA-Gato 的 MVP 预训视觉前端 10.8、从头训 5.8，但 full 条件是 12.2 对 13.5，说明预训收益依赖数据人口和比较起点。App.E.5/Table 14 给 200M 决策部分固定时为各场景加一个干扰物，L3 成功率 78.7→72.9，L4 48.6→47.8；不能只选后者写「几乎不受干扰」。原图像前端预训练、对象监督与所有仿真数据均有费用，不把此仿真留出批准实机泛化或安全。

### [Parsel v3](https://arxiv.org/pdf/2212.10561v3)

Replace #804。v2 已有函数分解及约束组合。v3 §3.1/Fig.5 新增 GPT-4 的普通 HumanEval，使用生成测试选程序的 85.1% 对相同测试的 GPT-4+CodeT 81.1%，约 3.5 个分解×8 个实现/题，对照 32 个完整样本，非固定总 token 或墙时。`pass@any` 是存在正确候选的上界线，不是线上选择率。函数级测试和顶层测试的生成成本、执行组合及独立验收不能省略；生成测试可错，不将其当真值，也不外推代码安全或自动执行权限。

### [Vcc v2](https://arxiv.org/pdf/2305.04241v2)

Replace #941。[v1 §4/App.6.6](https://arxiv.org/pdf/2305.04241v1)已有 Vcc 的重要 token/分段压缩、仅压 encoder 的 encoder–decoder 边界和 MultiNews 全表，不重计。v2 §4/Table 1 新增 MRA Attention base 4K。A100/PyTorch、base 4K 单序列，按 MRA→Vcc 读：HotpotQA 为 203.5→114.6 ms、F1 77.0→74.6；QuALITY 为 200.5→126.4 ms、准确率 38.7→39.6；WikiHop 为 199.2→108.0 ms、准确率 76.1→75.9。单序列更快但三项质量不同向，不能当作等训练预算或等质量的普遍加速；此表只测 encoder-only 开发集，不证明线上 decoder、批量吞吐或请求 SLO。

### [Solving Diffusion ODEs with Optimal Boundary Conditions v2](https://arxiv.org/pdf/2305.15357v2)

Replace #1014。v1/v2 正文、采样与图像超分辨率对照未见实质差额；App.A 式 A.1/A.3/A.8/A.9 从未加权求和改见对低清条件的先验权重，并为 A.4 从联合式去掉条件变量援引反向唯一性。原文式 A.2 又将不同条件的近零交叉概率作零。给低清条件与起点能确定输出，不推出从输出唯一恢复该条件；当前修订不能为实际退化或多对一观测批准全局最优，不把受限观测的实验作理论补证。记录这处重要纠错，旧实验不重复计，不采用证明或 Books 变更。

### [DMPS v2](https://arxiv.org/pdf/2211.12343v2)

Replace #779。[v1](https://arxiv.org/pdf/2211.12343v1)已有带噪线性逆问题的估计器、DPS 对照与耗时；v2 §3.4/Tables 1–2 新增 DDNM+。同 FFHQ 底座的 ×4 超分，DDNM+ 较高 PSNR（28.00 对 DMPS 27.63），却有较差 FID（47.16 对 22.94）；带噪高斯去模糊的 PSNR 又是 6.674 对 25.41。附录表 3 的单样本 ×4 超分，在同 V100 上为 DDNM+ 18.5 秒、DMPS 67.02 秒，非等质量耗时对照。不能用单一量尺定整体赢家；图像先验、求解步骤和资源代价不随一种退化推广到非线性或线上队列。

### [DSBM v2](https://arxiv.org/pdf/2303.16852v2)

Replace #906。[v1](https://arxiv.org/pdf/2303.16852v1)已比较 IMF/DSBM、合成任务、MNIST↔EMNIST 和 RF/OT-CFM，并证噪声会影响二维例子。v2 §6/Figs.6–8 新增真实图像的受限域迁移证据：随噪声增大，群体逼真度 FID 先改善，过强会转差；逐图 LPIPS 的输入保持却变差。同一噪声强度下，128² 的实测对齐优于 64²。采样资源、输出分布和逐输入保持分别验收；不把图上单任务最优点当其它分辨率或编辑条件的通用设置，不采用其他领域实验。

**不采用的版本记录：** #671 Concepts [arXiv v2](https://arxiv.org/pdf/2203.17271v2)→[v3](https://arxiv.org/pdf/2203.17271v3)，北京时间 2023-05-30 Replace。两份 PDF 的 App.A.5/Table A8 差额可核，但当前 TMLR 正文也有该表，未能确定 05-02 的 OpenReview 绑定稿是否已含它。只保留修订身份与核验记录，不以此支持本窗新增机制、尺度结论或 Books；精确恢复条件见 §5。

## 5. 缺口与下一步

- **本窗终态保留：Concepts #671。** [05-28 OpenReview 论坛原档](https://web.archive.org/web/20230528031553id_/https://openreview.net/forum?id=YwNrPLjHSL)证 05-02 note 指向固定 PDF；该路径直取 403、对应回放 404，06-01 通用 PDF 回放截断，[当前 TMLR 正文](https://openreview.net/pdf?id=YwNrPLjHSL#page=21)不能倒填旧稿。只在获得 05-02 绑定稿可读的 A.5/A8 或等价的明确版本关系时重开：若旧稿已含该表，不作本窗新增；若旧稿无，才重审 v3 差额。既有 05-30 arXiv 公告日期不动，不计本窗采用数、不用于正面证据、Books 或无遗漏断言。
- **本窗终态保留：** §2 的 Anthropic Research、Google Publications/DeepMind 未能核实目录首发层、FAIR 历史出版日、Qwen、DeepSeek、Kimi、GLM Research、ERNIE Blog、MiniMax 各缺足够的同窗技术目录或原始条目。只在取得北京 05-30 目录实物、按原可见时间核得的完整条目或具同等来源关系的定年原件时，重开 §2 相应行与具体材料，不重跑本窗；不能用于正面证据、Books 或无遗漏断言。Google Atom、可用的 DeepMind 卡片、Meta Newsroom 和两仓单支不填补这些缺口。
- **暂停：** Hunyuan 未查询、不作为零结果；仅凭用户明确恢复才重开该行。

## 6. 复核

复核者：Popper 与主协调（均非本日报及实际 Books 段落作者）。

结论：通过

按主协调的终审处置汇总：[首批回执](../_sources/daily-20230531/FIRST_FINAL_INDEPENDENT.md)覆盖 15 个 v1 和六个修订，已修正 DPO 温度口径，用 MRA base 4K 替换 Vcc 的旧 MultiNews 差额，将 Concepts 隔离至 §5；[后 11 个 v1 回执](../_sources/daily-20230531/TAIL_FINAL_INDEPENDENT.md)通过；[新增 8 个 v1 和 2 个修订回执](../_sources/daily-20230531/TAIL2_FINAL_INDEPENDENT.md)通过，并核两份原榜、机构实际范围、停止点及分层代表性排除，未作全榜正文普查。[Books 独立 PRE](../_sources/daily-20230531/BOOKS_PRE_INDEPENDENT.md)及[实际 POST](../_sources/daily-20230531/BOOKS_POST_INDEPENDENT.md)覆盖 Ch31、Ch49，两书位已释放。

作者机器检查：`validate_research.py --report papers/2023/05/31/README.md` 通过 V3；41 条采用与 41 个证据小节逐项对应，日期、榜号分组与两份原榜一致；#671 另存为保留项。机器检查不代语义验收。
