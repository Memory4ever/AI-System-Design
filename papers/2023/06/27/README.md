# Daily Research — 2023-06-27

**规范：** V3
**窗口：** 2023-06-26 ～ 2023-06-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-22T11:43:00+08:00

## 1. 结论

06-26 arXiv 宽榜的 360 个条目不是候选数；本窗有 14 个唯一家族，其中 3 个只收修订或同家族证据增量。14 项必要证据与日级来源边界通过独立复核，RPT 的同文档读者训练已进入 Ch22 并通过写后检查。学生轨迹和蒸馏距离可以分别选择；可靠评估要分开成对断言、输入扰动、标签人口与最终用途。历史机构目录只在 §5 的恢复条件满足后定点重开。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1,487 条带日记录转北京时间；相邻 06-13、06-28 | 受阻 | RSS 切片已检查；Research 同窗精确归档未得，不把 RSS 当同期全站 |
| SRC-ANTHROPIC | [旧 News](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)的 06-13/06-29 卡夹界；[当月 Research 末次档](https://web.archive.org/web/20230618082011id_/https://www.anthropic.com/research)首条为五月 | 受阻 | 缺可切分 06-26 的 Research 目录或具名作者发布 |
| SRC-GOOGLE-AI | [六月 Blog](https://research.google/blog/2023/06/)在 06-23/06-27 之间无 06-26；[DeepMind 旧 Publications](https://web.archive.org/web/20230628063015id_/https://www.deepmind.com/research/publications)首 25 条止于五月或更旧，GKD 的当窗原件在 arXiv | 受阻 | 缺 Google/DeepMind 当窗旧论著目录；不借博客夹界证明全覆盖 |
| SRC-META-AI | [Newsroom 窗口](https://about.fb.com/wp-json/wp/v2/posts?after=2023-06-25T16:00:00&before=2023-06-26T16:00:00&per_page=100&_fields=link,date_gmt,title) HTTP 200 返回空；FAIR 新、旧 Publications 均无同窗捕获，旧入口最近前档为 06-23 | 受阻 | 需覆盖 06-26 的研究目录或具名作者原件，前档不支持本窗无发布 |
| SRC-QWEN | 官网精确 CDX 无同窗记录；[作者模型线](https://qwenlm.github.io/blog/qwen/)首个同系列 7B 开放于 08-03；仓库日期切片为空 | 受阻 | 不能据开源日期否定通义在此前的公告；缺当窗原件 |
| SRC-DEEPSEEK | 官网精确 CDX 无当窗记录，官方 [Coder 仓](https://github.com/deepseek-ai/DeepSeek-Coder) 默认分支同窗无提交 | 受阻 | 现代仓和空截面均不证明同期无研究 |
| SRC-MOONSHOT | [Kimi 平台博客](https://platform.kimi.com/blog)旧档无；Moonshot 官网仓同窗无提交 | 受阻 | 缺当时页或有明确公开日期的模型/系统原件 |
| SRC-TENCENT-HUNYUAN | 按用户指令暂停，未访问 | 受阻 | 仅用户解除暂停后重开 |
| SRC-ZAI | 两个 GLM 仓同期记录分别为空及 17 笔，[典型确版 patch](https://github.com/zai-org/ChatGLM2-6B/commit/08ffab941faab32c6f347bf5265daa1b5dc5162e.patch)为迁移既有 GPU 层映射，不是 TP 或新的模型版 | 受阻 | Research 无同期档；提交时间不是公开时间，已核样本不再重收 |
| SRC-BYTEDANCE-SEED | [官方 2023 年筛](https://seed.bytedance.com/en/public_papers)旧响应只有 11 个实际 ID、元数据为 12 且无下一页 | 受阻 | 需第 12 项原始身份、日期或同期作者原件 |
| SRC-BAIDU-ERNIE | 仓库 UTC 等价切片为空；[百度发布的演讲全文](https://cloud.baidu.com/news/news_a0af97bc-e5c3-4503-907e-a73b3e26a4eb)证明 06-26 提及 3.5，但据[官方年内回顾](https://cloud.baidu.com/news/news_747c5551-1df7-40d8-be08-8d7910df2531)先前已升级，演讲未披露可复查的机制或评价条件 | 受阻 | 只接受 06-26 特有技术原件；不把宣传倍数和媒体页当机制证据 |
| SRC-XIAOMI-MIMO | [发行人披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首个开放 MiMo 推理模型为 2025 年 4 月 | 不适用 | 仅限 MiMo 这一模型线 |
| SRC-MINIMAX | 官方 Blog 同窗精确 CDX 未捕获，MiniMax-01 仓窗口为空；[公司披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100026_c.pdf#page=212)只有 Talkie 的月级产品进展 | 受阻 | 缺同期技术原件；产品月份不填成某日报日 |
| SRC-ARXIV | [同期官方榜及 12 类主题投影](../_sources/daily-20230627/DISCOVERY.md#arxiv-当窗公告)，当窗 180 New、45 Cross、135 Replace；旧/新榜与具名版差已对照；登记辅助补集的 157 个同类 ID 均见同期榜 | 已检查 | 仅限原榜主题投影、具名补检和登记切片，不涵盖延迟登记或全学科全文 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MME v1](https://arxiv.org/pdf/2306.13394v1) | 2023-06-26 | 以同一图像下真假配对的聚合揭示固定输出模式；2 + 1 + 2 = 5 | 标准完成 | 仅报告：保留早期 VLM 配对诊断，不把 yes/no 解析器和视觉能力合为真值 |
| [Retrieval-Pretrained Transformer v1](https://arxiv.org/pdf/2306.13421v1) | 2023-06-26 | 训练可从同一文件的历史块取回信息，而非后接固定检索器和外部语料；2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 读取竞争](../../../../books/part-02-model/22-long-context.md#历史容量读取竞争与任务利用)，独立写后通过 |
| [Generalized Knowledge Distillation v1](https://arxiv.org/pdf/2306.13649v1) | 2023-06-26 | 把选择蒸馏监督落在哪类生成轨迹与优化哪种 divergence 分开；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 OPD](../../../../books/part-04-training-system/33-grpo.md)，历史的比较条件留报告 |
| [Bring Your Own Data! v1](https://arxiv.org/pdf/2306.13651v1) | 2023-06-26 | 在业务分布用定向变换比较概率反应，并用原任务监督校验它；2 + 2 + 2 = 6 | 标准完成 | 仅报告：辅助诊断，不以无标签分数取代监督评估 |
| [IRCoT v2](https://arxiv.org/pdf/2212.10509v2) | 2023-06-26 | 重要修订：引入中间陈述人评及跨数据集演示对照；[v1](https://arxiv.org/pdf/2212.10509v1)已有交替检索和规模比较，不重复评分 | 深入完成 | 已有覆盖：`AGENT-RAG` [Ch76 多跳计划](../../../../books/part-07-agent/76-rag.md#多跳计划必须保留依赖被剪分支与原文支持)，本次证据限所测研究 |
| [NoRefER 候选重排证据 v1](https://arxiv.org/pdf/2306.13114v1) | 2023-06-26 | 重要修订式扩展：[较早同族](https://arxiv.org/pdf/2306.12577v1)已给自监督评分；本窗 Table 2 增加用分数从多引擎转写中实选及 oracle 差距，不重复评分 | 深入完成 | 仅报告：封闭候选重排，不是无参考的真实准确率 |
| [DiMSam v1](https://arxiv.org/pdf/2306.13196v1) | 2023-06-26 | 把可多解的缺失状态建议和后续规划约束分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受模拟器和特定约束族限制，不为实际设备提供执行权限 |
| [Catching Image Retrieval Generalization v1](https://arxiv.org/pdf/2306.13357v1) | 2023-06-26 | 分开检索效果与评价人口的类数差异，使泛化差距不再混入这项混杂；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受标注分类及预设分组条件约束的度量对照 |
| [Neural Algorithmic Reasoning v1](https://arxiv.org/pdf/2306.13411v1) | 2023-06-26 | 控制传播步数与辅助目标可部分替代显式轨迹标签，也可失败；2 + 1 + 2 = 5 | 标准完成 | 仅报告：已知输入规模的合成图与数组任务，不外推语言推理 |
| [KSAT v1](https://arxiv.org/pdf/2306.13501v1) | 2023-06-26 | 外部结构向量在输入表示和深层相关度有不同的注入接口，有限实验观察到后一路径的增量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：专门图构造与判别评价，未分离单个 bias 的因果贡献 |
| [Few-Shot Policy Imitation v1](https://arxiv.org/pdf/2306.13554v1) | 2023-06-26 | 示范数量改变普通微调、多任务及元学习之间的取舍；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受查询行为分布和离线损失限制的压力测试 |
| [Margin Maximization in Attention v1](https://arxiv.org/pdf/2306.13596v1) | 2023-06-26 | 在固定线性读出和特定局部初始化的模型中，方向收敛可刻画 token 的局部区分而非普遍意义；2 + 2 + 2 = 6 | 标准完成 | 仅报告：强假设下的理论反例边界，非 LLM head 发现或初始化配方 |
| [ProRes v1](https://arxiv.org/pdf/2306.13653v1) | 2023-06-26 | 图像退化可由额外条件显式表达，分离共享恢复器与任务条件的训练；2 + 1 + 2 = 5 | 标准完成 | 仅报告：已知退化类型及图像恢复对照，不外推自然语言 prompt 或开放场景 |
| [SpeedLimit v2](https://arxiv.org/pdf/2209.12127v2) | 2023-06-26 | 重要修订：在 v1 同一量化感知搜索下补全多任务的实测延迟—质量对照以及不占优的目标；不重复评分 | 深入完成 | 仅报告：同一 BERT/CPU 搜索方案的补充验证，不作为新算法或通用部署结论 |

## 4. 证据与知识整合

### [MME v1](https://arxiv.org/pdf/2306.13394v1)

New #99。§2–3 每图配两个确立了真假方向的二元指令，逐题 ACC 与两答同时正确的 ACC+ 分开。§4 的恒答 yes 可得约 50/0；Table 1 LLaVA 五项大多如此，但这不能单独归咎于感知，格式解析也将没按要求开头回答的行为判错。人工设计问题减少直接复用标注，未证明训练无污染；限原版十种模型、14 个子任务及其指令/解析口径，不把排行外推新版本。

### [Retrieval-Pretrained Transformer v1](https://arxiv.org/pdf/2306.13421v1)

New #107。§3 的下部解码表示形成查询，访问同一文档中更早的历史段，检索器的语义目标来自参考 LM 对下一目标段的有用性，而不是直接优化线上向量相似性。§3.4 将代理标签选出的邻居与模型送出的邻居逐渐混用，门控相应控制读入，与推理使用预测近邻的条件分开。Table 2 报告 PPL：Books3 RPT-Sem 13.91、固定 BM25 的 RETRO 14.60、同规模 RPT-Lex 14.32；Code 基于 2 个近邻与 RETRO 同为 2.17，PG19 Block-Recurrent 10.95 略优 RPT-Sem 10.96。Table 4 在 Books3 只用代理邻居 14.66、只用预测邻居 14.40；删除门控另为 18.68，不与两种邻居日程合并解释。参数数和检索开销不匹配，使用未来块选邻居的代理不可用于线上，参考打标、索引更新、查回和融合都计成本；不由 PPL 给下游长任务或 SLO 结论。Ch22 的 FoT 段已拥有跨文档竞争；[新段](../../../../books/part-02-model/22-long-context.md#历史容量读取竞争与任务利用)只整合同文档中参考与上线检索分布不同的读者训练，[独立 PRE 和实际写后](../_sources/daily-20230627/FOLLOWUP_AUDIT.md#rpt-实际写后复核)已完成。

### [Generalized Knowledge Distillation v1](https://arxiv.org/pdf/2306.13649v1)

New #178。§4.1/Alg.1 在固定候选和学生新采样的输出之间按比例选择，再以同一生成前缀比较 teacher/student token 分布；梯度不穿过 student sampling，不能视作带正确生成梯度的 RL。Forward KL、reverse KL 和非对称 JSD 对学生覆盖不足的反应不同，不用一种散度替全任务规则。§5/Fig.1 比较共享预训练家族的 T5-XL 教师与 77M–800M 学生；Fig.4 的数据量比较只用 T5-small。XSum 所测条件下，有限数据的 on-policy 分支可胜全量监督蒸馏，但散度和数据量共同影响结果。§5.1 另用外部蕴含反馈做 RL 组合，不能归因于纯蒸馏，也不证明事实性等价。预训练与任务初始化、学生 rollout 和教师评分均计费，固定优化步数不是等总成本。Ch33 已明确以 student 状态为主、同 prefix 查 teacher、区别 rollout 分布与分布监督；本例保 2023 的历史和测量条件，不另造 OPD 章。

### [Bring Your Own Data! v1](https://arxiv.org/pdf/2306.13651v1)

New #179。§4 的事实 probe 在原文和语义有方向的否定间比较 log-PPL，再减去中性语料中插入否定的扰动效应；100 条人工抽核只确认这批变换合语法且具反事实，不能代替生产事实标签。§6 对远处句子扰动用最后句的 token 分布 JSD，1,000 样本并举 LAMBADA 佐证；两者测量对象不同。所测接口需能读概率，跨 tokenizer 与生成设置的测量仍要校准；停在普通结构/长程依赖的正负控制，不用它作为开放事实正确性或自动上线门。

### [IRCoT v2](https://arxiv.org/pdf/2212.10509v2)

Replace #281。v1 已有根据已推导的陈述改变下一步检索及 0.2B–175B 规模对照；v2 §5/Figs.5–7 新增跨数据集演示（仍用目标语料，不含 IIRC）和GPT-3 每数据集随机 40 问题的中间事实人工标记（任一陈述有错误即标）。HotpotQA 与 2Wiki 的对 OneR 错误降幅是该小样本中的中间事实，IIRC 即便检索召回有约 21 点幅度改善仍未提高该 GPT-3 的回答 F1；并非取得真实原文就保证答案正确。多轮生成、再检索、人工核验均计费，无统一端到端预算与生产 SLO；Ch76 已要求多跳计划保留依赖和逐步回到原文，以此作证据反侧不另写机制。

### [NoRefER 候选重排证据 v1](https://arxiv.org/pdf/2306.13114v1)

New #4 是同一证据家族的新公开扩展，不调旧报告日期。[旧稿](https://arxiv.org/pdf/2306.12577v1)与本稿 §2–3/Table 1 共用按 Whisper 压缩质量形成的排序代理和相对转写差异，并不需要人工参考转写来产生该自监督标签。本次只计 Table 2 的实选：同一英文候选池的最佳单一系统 WER 7.68%，用 MiniLMv2 评分选择后 6.75%，用人工参考事后挑选的下界为 4.89%；法、西结果幅度不同。评价真值仍需人工参考，新域要单独校准，且多系统解码和内部评分全部计费。

### [DiMSam v1](https://arxiv.org/pdf/2306.13196v1)

New #28。§IV–VI 将对部分观察的多种可能解作为条件生成提议，再由后续规划和约束、碰撞检查筛选；BiRRT 运动规划仍用随机采样。Table I 的模拟规划角误差，扩散为 5.39±5.21°，回归为 7.28±12.27°；Table IV 不同障碍设置下的模拟通过率不同。模拟中的 gripper 位置跳转和部分规划等简化限制比较，采样与重复检查也增加计算。不证明新设备产生的观测满足模型条件或生成提议可直接执行。

### [Catching Image Retrieval Generalization v1](https://arxiv.org/pdf/2306.13357v1)

New #87。§3/Eq.6 对固定类数的多个评价分组分别计算 Recall@K，指标取组均值；跨组方差另反映估计波动。Table 2 的 dropout 0.5 设置下，原始混合总体的泛化差距为 8.9 点，按类数分组后为 3.6 点；两个值衡量的评价人口不同，不是模型改动的收益。等类数不保证统计独立，也不能消除任务人口变化或最近邻布局差异。

### [Neural Algorithmic Reasoning v1](https://arxiv.org/pdf/2306.13411v1)

New #102。§3–4 用随输入规模确定的传播步数保留循环计算，再以辅助对比损失帮助无中间 hint 的任务。Table 1 若干排序行共享同一结果，作者无 hint 改版的 test micro-F1 为 90.67±8.22，加对比目标为 98.74±1.12；Prim、DFS 的结果不能按同样逻辑外推。已知输入/输出标签、算法集合和迭代步数，且训练需额外目标；不能推出自然语言模型生成可靠的算法轨迹。

### [KSAT v1](https://arxiv.org/pdf/2306.13501v1)

New #135。§3 的浅层变体把图表征送入词级输入，深层变体还在 Attention 内按关系调整相关度。Table 1 所测 XLNet 的 QNLI 由 84.17 到深层方案的 92.3；不是独立地只切换一个 bias 的纯因果对照，仍需图实体配对和额外计算。正确预测类别不能证明图来源或生成答案正确，此结论不替代检索审计。

### [Few-Shot Policy Imitation v1](https://arxiv.org/pdf/2306.13554v1)

New #156。§3–4 区分在一个环境在线学得初始化和用离线专家轨迹做快速适配，也比较元学习和多任务。§4.4 仅一条 support 轨迹时 HalfCheetah 平均查询模仿损失是微调 0.12、元学习 0.01；更多示范时平均差距缩小，多任务亦常是强基线。初始化的人口、预先运行的训练及适配量都计费；行为损失不是在线回报，模拟不能认证真实过程泛化。

### [Margin Maximization in Attention v1](https://arxiv.org/pdf/2306.13596v1)

New #169。Theorem 3 在固定线性分类读头、损失正则性、足够大且方向处于指定锥内的初始化和受限学习率下，证明 Attention 权重方向趋于区分局部最优与其他 token 的 max-margin 解。Fig. 1(b) 支持存在不同局部方向的直觉，不能说明实际多头是否学成可解释分解；方向收敛不等权重向量有有限范数，亦不声称默认小随机初始化或任意数据运行都有此结论。

### [ProRes v1](https://arxiv.org/pdf/2306.13653v1)

New #180。§3 的条件是供共享 ViT 恢复器使用的退化特定视觉提示，可供组合评估；Table 5 对同为预训练条件的 detach 与继续学习对照，在 LoL 为 22.73 和 22.47 PSNR，其他任务有很小差距。任务标签、训练目标、条件构造和适配依然有成本，使用同一恢复器不保证识别未标识退化或适配任意组合。此对照不把图像条件当自然语言提示的等价实现。

### [SpeedLimit v2](https://arxiv.org/pdf/2209.12127v2)

Replace #257。[v1](https://arxiv.org/pdf/2209.12127v1)已经用 INT8 延迟预测收窄搜索、共享 Supermodel 并按微调后质量做演化搜索；§4.2 Table 2 主要报告 MNLI。v2 §4 Fig.5 增加多任务和实测延迟坐标，有两个 STS-B 目标不胜 AutoTinyBERT；两稿共有的机制不重计。§4/Fig.4 低位与浮点的 CPU 校时条件是 Xeon 8358 的 AVX-VNNI、PyTorch 动态量化、5 个 128 token 单句的平均测量，不把这个采样数移作 Fig.5 整条前沿的 workload。四轮搜索和超模型训练计预算；不外推 P99、批量 Serving 或 GPU decoder。

## 5. 缺口与下一步

- **本窗终态保留项，不支持正面证据、候选、Books 或无遗漏断言：** 机构同期研究目录只有取得对应日期的官方/作者原件或可分页旧档才定点重开；[实际查询与停止点](../_sources/daily-20230627/DISCOVERY.md#机构当窗检查)逐行记录。Seed 只等待缺失第 12 个实体的可裁日证据。腾讯在用户解除暂停前不访问。同一事件的作者摘要、演讲和更早仓公开不重收、不移动日期。

## 6. 复核

复核者：Kuhn（Codex，非日报作者与 Ch22 书稿写入者）。
结论：通过

复用[首批准入及分层排除](../_sources/daily-20230627/FIRST_BATCH_REVIEW.md)，[后批回执](../_sources/daily-20230627/FOLLOWUP_AUDIT.md)逐项读回 14 家族、四项修正、RPT 实际写入及到期来源的可证范围。未重扫宽榜、未以登记或提交时间替换公告日期、未把缺失目录写成无遗漏。结构校验通过；只佐证可判定字段。
