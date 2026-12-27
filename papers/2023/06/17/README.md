# Daily Research — 2023-06-17

**规范：** V3
**窗口：** 2023-06-16 ～ 2023-06-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-21T21:00:30+08:00

## 1. 结论

已入选 24 个唯一家族：15 项标准审阅完成，9 项重要修订证据深入完成。首批三项已独立校准；续批核到图文粗排/局部重排、工具描述的跨模型反例、个体软前缀的质量取舍、指令微调的分项回归。23 项留日报；DeAR 整合至 Ch36，独立 POST 已通过，仅限这一个段落。同期 CS 原榜 1,089 个唯一榜号按各 `<dt>` 的主 ID 计，不含说明中的链接；这是原始记录量，不是候选数，也不是全日主题或机构覆盖。版本、日期、排除和交接见[当日来源](../_sources/daily-20230617/SOURCES.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)与[官方 RSS](https://openai.com/news/rss.xml)；解析 1,481 条，夹窗相邻时间 06-13 07:00Z / 06-28 07:00Z，窗内 0 条 | 已检查 | 结论限官方可见 RSS 与入口，不推断未列档案 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)和[站点地图](https://www.anthropic.com/sitemap.xml)；News 只交付有限 2023 日期，`?page=34` 内容相同；归档最近回放 2024-01 且未取回 | 受阻 | 需覆盖目标窗的官方 `publishedOn` 目录或同期页面；不报零 |
| SRC-GOOGLE-AI | [Google Research 六月目录](https://research.google/blog/2023/06/)第一页日期已跨目标窗，官方标签 06-18 / 06-15 相邻；[DeepMind 新闻第 11 页](https://deepmind.google/blog/page/11/)五篇六月文章逐条对日期，只有 [06-16 项](https://deepmind.google/blog/youtube-enhancing-the-user-experience/)落窗，为已有技术的产品应用汇总；AVIS 等作者稿按 arXiv 去重 | 已检查 | 日期使用官方原标；零点序列化不作实际发布时分，现存日期与主题切片不保证互联网全量 |
| SRC-META-AI | [官方 UTC 窗口查询](https://about.fb.com/wp-json/wp/v2/posts?after=2023-06-15T16:00:00&before=2023-06-16T16:00:00&per_page=100&_fields=link,date_gmt,title)仅 1 条元数据；[FAIR 博客第 6 页](https://ai.meta.com/blog/?page=6)同题录和同日期 | 已检查 | 仅覆盖上述目录及日期元数据；隔离该条，不进入候选或证据 |
| SRC-QWEN | [Qwen Blog](https://qwenlm.github.io/blog/)、[作者发布表](https://github.com/QwenLM/Qwen#readme)和阿里云官方公告；可证 04-11 已公布通义千问、08-03 才有此表第一项开源权重；后续机构回顾只给产品接入月份/季度 | 受阻 | 只在有 06-16 的同期官方技术发布日期与内容时重开，产品接入季度/月份和早晚版本不代日证据 |
| SRC-DEEPSEEK | [官方 News](https://www.deepseek.com/en/news)与 [Coder 作者许可](https://github.com/deepseek-ai/deepseek-coder/blob/main/LICENSE-MODEL)；许可日期 2023-10-23 仅证该版许可，目标日未见官方目录项 | 受阻 | 现页和公开模型后续材料未覆盖六月；待历史官方作者发布或带日期的原始目录 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)当前 SPA 壳及作者官网；[早期官网存档索引](https://archive.org/wayback/available?url=moonshot.cn&timestamp=20230616)最近为 2023-12-10，旧回放未取回 | 受阻 | 需官方研究发布史或同期可定日材料；不把当前壳或后续报道当零命中 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 按本次指令保留暂停，非待执行项；不得推断零命中 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)与[机构发布回顾](https://www.zhipuai.cn/en/about)无日级材料；[ChatGLM-6B main 日期查询](https://github.com/THUDM/ChatGLM-6B/commits/main/?since=2023-06-15&until=2023-06-17)为空，旧 ChatGLM 网站存档索引无近窗记录 | 受阻 | 指定分支无记录不等研究零命中；需带目标日的官方公告或作者版本 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)及[页面同源官方列表](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=10)：2023 英文论文两页始终到末页共 11 条、窗口 0；其余语言/类型及正控见当日来源 | 已检查 | 仅指现有官方可筛历史目录，不推广到所有字节旧研究 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)与 [ERNIE develop 窗口](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-06-15&until=2023-06-17)无日记录；[官方回顾](https://agents.baidu.com/docs/develop/model/ERNIE_bot_introduce/)定位 3.5 内测在五月，而[千帆平台日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023年6月)的新 API 只标“6月” | 受阻 | 仅对六月 API 分支保留：待带日的原始公告、对应 SDK 标签或同期网页快照确认归属 |
| SRC-XIAOMI-MIMO | [小米官方季度材料第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)明确初代开源 MiMo 于 2025-04 推出，[作者项目](https://github.com/XiaomiMiMo/MiMo)身份相符 | 不适用 | 仅对 MiMo 家族，不推断小米其他旧研究 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)/[英](https://www.minimax.io/blog)博客及[发行人材料第 26 页](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0109/11985589/sehk25122100319.pdf#page=26)：只证历史产品月，找不到目标日的公开技术材料；旧站索引最近为 2024-01、回放未取回 | 受阻 | 月度产品沿革不算候选；待同期具备日日期的模型、训练、运行时官方原件 |
| SRC-ARXIV | [同期 CS 原榜](https://web.archive.org/web/20230616153725id_/https://arxiv.org/list/cs/new)三段 612/83/394；三版 ID 顺序一致。十二分类官方六月索引实取，LG 第二页为末；按头尾 ID 做旁证，目标版外 34 条回绑旧版，1 条仅元数据隔离；[专题及确版筛选](../_sources/daily-20230617/SOURCES.md#当前主题检查边界)完成 | 已检查 | 月索引不认证公告日，也不补 Replace；独立复核须查实际语义边界，非 1,089 全读或宣称无漏 |

初批未见适用的按需来源事件；不预判后续筛选，也未扫描每周组。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [AVIS: Autonomous Visual Information Seeking with Large Language Models](https://arxiv.org/html/2306.08129v1) | 2023-06-16 | 人工轨迹既限制各状态的可提议工具，也给规划/推理检索示例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：窄任务联合对照，不改变已有状态机边界 |
| [INT2.1: Towards Fine-Tunable Quantized Large Language Models with Error Correction through Low-Rank Adaptation](https://arxiv.org/html/2306.08162v1) | 2023-06-16 | 冻结极低比特基座后增加单独的分布修正参数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：极低比特 PPL 修正有证据，不改变精度选择或执行路径 |
| [When to Use Efficient Self Attention? Profiling Text, Speech and Image Transformer Variants](https://arxiv.org/html/2306.08667v1) | 2023-06-16 | 同时报编码器不同成本口径的交叉点与质量反退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留受限历史测点，不引入通用替换阈值 |
| [Knowledge Distillation of Large Language Models](https://arxiv.org/html/2306.08543v1) | 2023-06-16 | 生成蒸馏以学生侧轨迹上的 reverse KL 为目标，并用混采与长度归一处理优化失效；2 + 2 + 2 = 6 | 标准完成 | 仅报告：配方及局部消融不足以改动 Ch31 的蒸馏选择规则 |
| [DeAR: Accelerating Distributed Deep Learning with Fine-Grained All-Reduce Pipelining](https://arxiv.org/pdf/2302.12445v2) | 2023-06-16 | 重要修订 v1→v2：新增理想重叠条件下的零收益区与节省上界；不重复评分 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36「Data Parallel 获得与付出的东西」](../../../../books/part-04-training-system/36-distributed-training.md#data-parallel-获得与付出的东西)，[独立 POST 通过](../_sources/daily-20230617/INDEPENDENT_FIRST_BATCH.md#写后复核通过) |
| [Recipes for Sequential Pre-training of Multilingual Encoder and Seq2Seq Models](https://arxiv.org/html/2306.08756v1) | 2023-06-16 | 双制品预训练的可行复用方向与何时解冻的条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定任务、预算模型下的对照，不作通用初始化策略 |
| [A2CiD2: Accelerating Asynchronous Communication in Decentralized Deep Learning](https://arxiv.org/pdf/2306.08289v1) | 2023-06-16 | 同一异步 p2p 频率下以额外本地状态改善部分拓扑的混合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不将局部事件频率对照改写为墙钟、互连或通用收敛规则 |
| [Training-free Diffusion Model Adaptation for Variable-Sized Text-to-Image Synthesis](https://arxiv.org/html/2306.08645v1) | 2023-06-16 | 冻结文生图模型，用空间 token 数相关的重标定面对分辨率迁移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留限定模型与尺寸的实证，不改 Ch14 温度选择约束 |
| [InfoDiffusion: Representation Learning Using Information Maximizing Diffusion Models](https://arxiv.org/html/2306.08757v1) | 2023-06-16 | 以额外潜变量和信息项改变扩散 decoder 对显式表征的消费条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有用 latent 与生成质量的条件实证，不作通用 codec 设计 |
| [COSA: Concatenated Sample Pretrained Vision-Language Foundation Model](https://arxiv.org/html/2306.09085v1) | 2023-06-16 | 把静态图文对拼接成有对齐监督的伪序列，检验长上下文输入是否足够；2 + 2 + 2 = 6 | 标准完成 | 仅报告：样本对齐对照不等真实时间连续性 |
| [Can Language Models Teach Weaker Agents? Teacher Explanations Improve Students via Theory of Mind](https://arxiv.org/html/2306.09299v1) | 2023-06-16 | 以学生响应差估计有限预算下的解释介入价值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：任务特定置信差与介入次数，不是通用线上路由收益 |
| [Distilling Internet-Scale Vision-Language Models into Embodied Agents](https://arxiv.org/pdf/2301.12507v2) | 2023-06-16 | 重要修订 v1→v2：增同一模拟任务的标签器比较和颜色变化反侧；不重复评分 | 深入完成 | 仅报告：保模拟观察与标签比较，不改变真实动作交付 |
| [LLaMA-Adapter: Efficient Fine-tuning of Language Models with Zero-init Attention](https://arxiv.org/html/2303.16199v2) | 2023-06-16 | 重要修订 v1→v2：给已有门控补 ViT、RoBERTa 等迁移对照；不重复评分 | 深入完成 | 仅报告：新增任务证据，不是新门控或统一最优初始化 |
| [LLM-Pruner: On the Structural Pruning of Large Language Models](https://arxiv.org/html/2305.11627v2) | 2023-06-16 | 重要修订 v1→v2：结构剪枝的局部/全局排序新对照并显式展示指标反侧；不重复评分 | 深入完成 | 仅报告：单模型和剪枝率的排序敏感性，不优先批准某种部署剪法 |
| [Cheap and Quick: Efficient Vision-Language Instruction Tuning for Large Language Models](https://arxiv.org/pdf/2305.15023v2) | 2023-06-16 | 重要修订 v1→v2：修复视觉 adapter 投影顺序与 shape 不相容；不重复评分 | 深入完成 | 仅报告：勘误不是新架构、重训或实现改变 |
| [Scaling Data-Constrained Language Models](https://arxiv.org/pdf/2305.16264v3) | 2023-06-16 | 重要修订 v2→v3：增补数据策略的分布内外验证 loss 对照，明确曲线更正；不重复评分 | 深入完成 | 仅报告：局部数据分布证据不改变清洗与扩数据目标 |
| [Language to Rewards for Robotic Skill Synthesis](https://arxiv.org/html/2306.08647v1) | 2023-06-16 | 高层任务建议与控制动作间使用奖励规格，另测多次候选与跨设备的限制；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限模拟任务和实机演示，不作控制安全保证 |
| [World-to-Words: Grounded Open Vocabulary Acquisition through Fast Mapping in Vision-Language Models](https://arxiv.org/html/2306.08685v1) | 2023-06-16 | 用显式区域词对齐分验“定位正确”和“预测词正确”；2 + 2 + 2 = 6 | 标准完成 | 仅报告：少样本识词实证不等开放世界接地或通用效率 |
| [Evaluation and Optimization of Gradient Compression for Distributed Deep Learning](https://arxiv.org/pdf/2306.08881v1) | 2023-06-16 | 跨相邻步交替更新低秩梯度因子，换取单次归约可流水；2 + 2 + 2 = 6 | 标准完成 | 仅报告：明确近似、资源开销与不同规模的计时和收敛边界 |
| [FP8 versus INT8 for efficient deep learning inference](https://arxiv.org/pdf/2303.17951v2) | 2023-06-16 | 重要修订 v1→v2：删去跨设备需要 FP32 accumulator 的推断，保留未知位宽与门数模型；不重复评分 | 深入完成 | 仅报告：收窄端侧硬件推断，不改现代 GPU 的数值合同 |
| [Efficient Token-Guided Image-Text Retrieval with Consistent Multimodal Contrastive Training](https://arxiv.org/html/2306.08789v1) | 2023-06-16 | 同一图文表示下比较纯全局打分、纯局部打分与有界重排的质量取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：配对基准佐证已有两级路径，不改检索决策规则 |
| [OpenAGI: When LLM Meets Domain Experts](https://arxiv.org/pdf/2304.04370v3) | 2023-06-16 | 重要修订 v2→v3：普通任务增加工具名字与带用途/签名说明的提示对照及无收益反例；不重复评分 | 深入完成 | 仅报告：提示不代替执行期类型/权限检查 |
| [PersonaPKT: Building Personalized Dialogue Agents via Parameter-efficient Knowledge Transfer](https://arxiv.org/pdf/2306.08126v1) | 2023-06-16 | 冻结同一模型，用多来源软前缀给个体适配做初始化，分验回复质量与一致性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定 GPT-2、对话与指标的取舍，不证明通用适配或隐私 |
| [INSTRUCTEVAL: Towards Holistic Evaluation of Instruction-Tuned Large Language Models](https://arxiv.org/pdf/2306.04757v3) | 2023-06-16 | 重要修订 v2→v3：相同报告表从仅均值差改到逐项相对基座差，揭示正均值下的退步；不重复评分 | 深入完成 | 仅报告：历史分项反侧，不是新评价协议或因果证据 |

## 4. 证据与知识整合

### [AVIS: Autonomous Visual Information Seeking with Large Language Models](https://arxiv.org/html/2306.08129v1)

#61 New。§3.1–3.3 将观察及工具结果交给 reasoner 判断是否回答、继续或舍弃；从人类视觉问答轨迹得到状态转移图，缩小 planner 在当前状态的选项，同一批轨迹另作为检索示例。Appendix B 表 3 的无图对照在每步可提议全部预设工具，Infoseek Wikidata unseen-entity / OKVQA 准确率为 38.2 / 47.3，完整组 50.7 / 60.2。按作者描述保留为图与人类示例的联合对照，不从表标签拆出图的独立因果效应；Appendix A 一部分工具结果预先计算，不能将问答分数改写成在线系统延迟、成本或权限保证。唯一书稿对照为 `AGENT-PLANNING` [Ch79「从目标到状态图」](../../../../books/part-07-agent/79-planning.md#从目标到状态图)：已有状态与合法转移，本文新增的是特定问答设置下的联合实证，留日报。

### [INT2.1: Towards Fine-Tunable Quantized Large Language Models with Error Correction through Low-Rank Adaptation](https://arxiv.org/html/2306.08162v1)

#74 New。§3、§4.2 表 2、§4.3–4.4：固定量化主干，以 FP 权重模型为教师拟合额外的全精度低秩修正；任务适配是在该修正之外的阶段，不将修正参数和任务 LoRA 混为同一职责。LLaMA-7B 的 WikiText2 PPL：FP16 5.083，GPTQ INT2 7792，加入 LREC 8.742；相对 FP16 的压缩比由 6.17× 降至 5.87×。“2.1”是文中按压缩比归一的有效参数精度，不是 kernel 或激活数据类型。对照支持所测设置中大幅挽回而非恢复 FP16；§4.4 的实现并无相对 FP16 的推理净加速。没有把 INT4 EMEF 的开销表移到 INT2 结论，也未运行实现。`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md) 已将冻结基座存储、adapter、计算精度和量化误差分账；本次只保留极低比特的校准点，不因单组 PPL 建议更低位宽或改共享正文。

### [When to Use Efficient Self Attention? Profiling Text, Speech and Image Transformer Variants](https://arxiv.org/html/2306.08667v1)

#290 New。§2–5、Appendix C/D：对比文本、语音和图像编码器的实现，区分 batch=1 时间/峰值显存与按单设备（Appendix C，Quadro RTX 8000）可容纳 batch 得到的吞吐。语音和文本的推理延迟与峰值显存交叉约 1,750–2,000 token；训练显存及吞吐并非同一交叉点，Longformer / Swin 的 padding 和非 Attention 算子均计入，不是同模型的 kernel 单因素试验。§3 表 1 从预训 HuBERT 适配局部 Attention 并全量微调，局部窗口 32/100 的 WER 为 8.52/7.39，原全 Attention 3.4；故不采作同质量、因果 decoder 或线上 SLO 的普遍阈值。`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md) 已区分短输入固定成本与可装 batch，不把最高吞吐当同质量 SLO；这些测点及反例只留日报。

### [Knowledge Distillation of Large Language Models](https://arxiv.org/html/2306.08543v1)

#239 New。§2.1–2.3 / Algorithm 1：reverse KL 目标沿学生生成分布比较师生，但实现不是纯学生采样：混入教师、以当前 token 比率近似整前缀 importance weight，加长度归一、单步词表项、clipping 和预训练 loss；因此不能把实作称为无偏求解原目标。§3.1–3.4：同族 GPT-2/OPT/LLaMA 教师和不同学生、以 Dolly 指令训练；GPT-2-125M ← 1.5B 的 DollyEval 消融表（PDF 图表交叉编号有歧义，以该表标题/行名为准），完整组 ROUGE-L 24.6，去长度归一 14.7，去教师混采 20.4；论文还观察到 KL 下降但生成重复、过短或无意义。表 1 的 LLaMA-7B MiniLLM 在 DollyEval 的 GPT-4 评分 76.4，仍低于 13B 教师 79.0，不能由其它列的局部优势宣称总体超越教师。教师访问、混采和词表求和均付费，未核部署 SLO。`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md) 已明确分别验轨迹来源与 divergence；这组配方联合作用与小模型消融支持保留报告历史证据，不建议把固定混采或 KL 方向当长期默认。

### [DeAR: Accelerating Distributed Deep Learning with Fine-Grained All-Reduce Pipelining](https://arxiv.org/pdf/2302.12445v2)

#892 Replace；06-16 公告，v2 提交为 06-15 06:19:25 UTC。对读 [v1](https://arxiv.org/pdf/2302.12445v1) 和 v2：v1 已有反向 ReduceScatter、后续前向 AllGather、10GbE 小批量图与较大集群讨论。v2 §VI-I 新增 Eq. (7)–(9)：理想重叠、`t_ar=2*t_rs=2*t_ag`、`t_bp=2*t_ff` 同时成立时，理论节省为 0（`t_ag<=t_ff`）、`t_ag-t_ff`（`t_ff<t_ag<=2*t_ff`）或 `t_ff`（其余）。§III-B 在 BackPipe 结束同步全部 ReduceScatter 后才开始 FeedPipe；当前层读权重前须等其 AllGather 与参数更新。§V-B 的示例是 SGD，展示验证前同步与更新；保存前还应排空并使参数和优化器状态属于同一逻辑步。作者侧推断：层就绪不是全局梯度裁剪或任意跨层优化器的就绪信号；同一归约的数学语义也不等位级一致。§VI-H 图 11 为 v1 已有的 64×GTX 2080Ti、10GbE、ResNet-50/BERT-Base 局部 batch 实验，不是 v2 新验证，也不能替代实际步时或目标质量。Ch36 backward bucket 后的实际单段经[独立 POST](../_sources/daily-20230617/INDEPENDENT_FIRST_BATCH.md#写后复核通过)对照 v2 §III-B/§V-B/§VI-I 及相邻正文通过；未核实现或复现。

### [Recipes for Sequential Pre-training of Multilingual Encoder and Seq2Seq Models](https://arxiv.org/html/2306.08756v1)

#330 New。§2.1.3–2.1.6 / App. D：保留 MLM encoder 独立制品，另以它初始化 seq2seq，200k 步冻结后再共同训练 150k 步；与反向抽取 seq2seq encoder 不等价。§3 表 2：mATIS++ 跨语言零样本 slot-label F1 从独立 MLM 的 61.6 降到抽取 encoder 44.3；表 3：从头 BART / 始终冻结 / 先冻后解在 mTOP 跨语言准确率为 45.7 / 46.8 / 48.2，英语为 83.4 / 82.0 / 83.3；策略同时改变步数，不把差值解释成纯解冻单因素。15→11 TU 是同时产出两份制品的作者估算（把冻结 encoder 前向计为训练前反传约一半），不是墙钟/能耗；三种微调 seed 不是预训练重跑。对照 `TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)中 warm-start、阶段开放梯度与全链成本，本项只添特定 encoder/BART 修正与任务切片，不将比率或日程写成通用默认。

### [A2CiD2: Accelerating Asynchronous Communication in Decentralized Deep Learning](https://arxiv.org/pdf/2306.08289v1)

#138 New；`/abs/...v1` 访问失败，已由官方确版 PDF 恢复。§3.1–3.3 / Algorithm 1 把本地梯度事件和成对混合事件分开，两份参数态在事件间按经过时间耦合更新；分析依赖无时延的对称连接、独立 Poisson 事件、同初始化及相应光滑性/噪声条件。§4 原型用共享随机种子安排无冲突的配对，且首尾做 AllReduce，实验不是任意异步丢包网络的重现。表 4 中 64×A100 的 ImageNet ring、表列 batch 128：一通信事件/梯度事件，普通 64.1、A2CiD2 68.0；普通两事件 68.2、同步 AR-SGD 74.5。同样的一事件在 16 worker 反有 74.8→74.7；事件比不同于字节计量，不能从单一近似测点推出等质量、普遍翻倍或更短总时间。`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) 已分离 gossip 频率、拓扑、额外状态和端到端费用；本项保留局部工作点，不据所测视觉模型写成大模型或真实网络的选择规则。

### [Training-free Diffusion Model Adaptation for Variable-Sized Text-to-Image Synthesis](https://arxiv.org/html/2306.08645v1)

#278 New。§3.2 Eq. (7) / 补充材料 Algorithm 1：改变的是冻结扩散模型内 self-attention 的 logit 乘数，从 `1/sqrt(d)` 换为 `sqrt(log_T(N)/d)`；`T` 是训练时 token 数，`N` 是测试时 token 数，相同 token 数时回原尺度。作者熵直觉依 Gaussian 近似和较大 `N`，不是固定熵、文本对齐或正确语义保证。§4 表 1 的 Stable Diffusion-512 同尺寸 FID 对照：224² 74.5742→41.8925，768² 29.5974→28.1372；不可把 224² 的下降移到高分辨率。§6.2.2 的两模型样本分母分别为 30k、50k，不并表；§5 不支持高保真及任务域泛化，未用 FID 代实测延迟和细节保真。`MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md) 已明确平方根对数只是有条件的长度缩放候选，本文保留早期固定模型的实证而不改通用规则。

### [InfoDiffusion: Representation Learning Using Information Maximizing Diffusion Models](https://arxiv.org/html/2306.08757v1)

#331 New。§4–5：附加 `z` 由观测编码而来、喂给反向去噪，与扩散噪声状态区分；目标同时鼓励 `z` 保留输入信息并约束聚合后验匹配采样先验，不能拿后者代替逐样本保真。§6 表 2 FashionMNIST 中，DiffAE 的线性读出准确率/FID 为 0.835/8.2，直接先验采样的 InfoDiffusion 为 0.839/8.5，另学 latent 采样器后才为 FID 7.4；三行各有成本，不能以 7.4 宣称简单先验也更好。Appendix D 表 10 在同一 `λ=0.1` 将 `ζ` 从 1 改为 0.9，读出准确率降到 0.579，说明报告的配方敏感，不能把信息项直接当坐标解耦、语义真值或任意域可解释保证。`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 已区分潜变量被忽略与实际消费者是否获益；这些局部 FID、读出及权重对照不够改 codec 的消费者合同。

### [COSA: Concatenated Sample Pretrained Vision-Language Foundation Model](https://arxiv.org/html/2306.09085v1)

#484 New，v1 §3/§4.3：同 batch 取独立图文对，把视觉侧与文本侧按同样顺序拼接并加位置，生成片段到描述的对应监督；各帧之间并非真连续事件。表 6 DiDeMo R@1：SST 49.2、COSA 54.8、仅重复同图同句 43.5、打乱文本顺序 50.9；但 MSRVTT 上打乱 44.7 反高于未打乱 43.5。表 7 同时区分组合目标和拼接方案，不将总收益全归给顺序。增加更长序列的训练成本，不签真实运动理解、直接替代视频或端到端净成本；`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 只保留既有位置与时序支持要求，不为局部代理结果改表示接口。

### [Can Language Models Teach Weaker Agents? Teacher Explanations Improve Students via Theory of Mind](https://arxiv.org/html/2306.09299v1)

#576 New，v1 §3/§4.1–4.3：训练外用少量带干预前后观察的示例模拟学生，以目标答案的置信差为介入排序；无真标签时用教师答案作代理，不是独立正确性证据。StrategyQA 图 5 的 Flan-T5-Large 教 XL：有真标签设置下估计效用在 20% 介入比例测得 68%→70%，而随机介入越多准确率越降；不能把带真标签的结果移到上线，也不能把 20% 样本介入说成只付 20% token、模拟和通信成本。`AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md) 仍按路由成本和终验分开；该配方限受测问答与师生对照，不写通用路由规则。

### [Distilling Internet-Scale Vision-Language Models into Embodied Agents](https://arxiv.org/pdf/2301.12507v2)

#859 Replace。父 v1 已有 VLM 回标模拟轨迹，子 v2 新 Appendix B/C 加替代标签器与颜色变化检查。B 的 300 条模拟轨迹中，固定十类列表/取最高置信的 OWL-ViT 识别所持物体 7.2%，Flamingo 零样本 54.8%，但书本类 30% 对 11% 反向；比较的是两个具体标签器及不同接口，并非检测对生成的公平全量比较。C 保持少样本提示、变换颜色，只验证所测模拟对象的重标质量。`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 的动作验收仍独立，标签差额不授真实控制、部署安全或全量稳定性；只留报告。

### [LLaMA-Adapter: Efficient Fine-tuning of Language Models with Zero-init Attention](https://arxiv.org/html/2303.16199v2)

#916 Replace。父 v1 §3.2 和零初始化消融已有将提示的归一化支路独立门控、起点贡献为零的机制；新增 §4.4 / 表 7–8 / App. B 试迁 ViT、RoBERTa 等。表 8 SQuAD 2.0 dev 的复跑 PT2/零初始化分支/Full F1 为 84.7/87.2/89.4；表 10 CoNLL03 为 91.8/92.4/92.6，外部 PT2 行仍有 92.8。局部正结果不能证明所有 baseline、更全面微调或所有旧任务无退步。`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md)已有起点、训练轨迹和最终行为分开的论点，本次只加迁移实证，不重处置旧门控。

### [LLM-Pruner: On the Structural Pruning of Large Language Models](https://arxiv.org/html/2305.11627v2)

#984 Replace。父 v1 §3.1 已有耦合依赖组，§4 的恢复曲线已有过训反退。子 v2 App. A/B 补依赖与目标比例说明，App. C.1/Table 9 新增 LLaMA-7B、目标剪 20% 的模块内排序与全模型排序：一阶分数的 local/global 均分 56.69/56.49，WikiText2 PPL 19.09/20.84，PTB 34.21/32.86 反向；尺度不可比是解释，不由小差值证成因果。App. C.2 加逐任务恢复反侧，而非首次发现过训。`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 已分开结构合法化、形状资产及部署质量；不把 PPL/平均准确率当吞吐或让此配方批准全模型选择，留日报。

### [Cheap and Quick: Efficient Vision-Language Instruction Tuning for Large Language Models](https://arxiv.org/pdf/2305.15023v2)

#994 Replace。父 [v1 §3.2 Eq. (6)](https://arxiv.org/pdf/2305.15023v1#page=5) 先写 `XWu`，但同文给 `X:n×d`、`Wd:d×dh`、`Wu:dh×c`，一般 `d≠dh` 时不合维度；v2 改为下投影 `XWd`、激活后上投影 `Wu`，输出 `n×c` 与同节拼接接口相容。两版式旁的偏置定义行都把式中的 `bd` 误写为重复的 `Wd`，是未修正的符号笔误，不是版间运行变化。两版对照只确认投影表达和有关训练目标写法被更正，不从维度判断推断作者实现变更、实验重跑或加速。`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 保持 projector/读入维度合同，无新增 Books 机制。

### [Scaling Data-Constrained Language Models](https://arxiv.org/pdf/2305.16264v3)

#999 Replace。v3 Appendix W 标出修正 App. I 的 OSCAR 验证图与说明平滑，新增 App. P 图 19–20；§7 主策略不是 v3 新提出。图 19 高 Python 配比（90%，搭配 10% C4）在该组最低 Python 验证 loss，却有最高 C4 验证 loss；图 20 的 held-out 未做相同过滤，不能由数值排序单独比较去重/过滤的通用效用，图中训练 loss 另经 EMA。只采版本差额与分开目标分布的直接反证，不从图签普适配方或借验证偏差证成归因。`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md) 保持按目标分布与独立任务核数据去重/过滤，本组曲线只留报告。

### [Language to Rewards for Robotic Skill Synthesis](https://arxiv.org/html/2306.08647v1)

#279 New，v1 §3、§4.3–4.6 / Figure 4。语言侧提出奖励规格，由模型预测控制器独立消费，不是语言模型直接输出或批准低层动作。两类模拟设备、17 个桌面操作或姿态任务；按任务和方法生成 10 个候选，各运行 50 次，11/17 个类别报告更高成功率。Figure 4 的 pass 比较允许从多候选择优，不能当单次成功、真实控制时延或安全率。实机展示另依赖观察估计和稳定运动约束，不用它替模拟统计。`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 已划清任务提议、低层控制与真实反馈，本次只留评估证据。[v2 提交](https://arxiv.org/abs/2306.08647v2)为 06-16 23:02 UTC，晚于该日北京窗，不能替 v1。

### [World-to-Words: Grounded Open Vocabulary Acquisition through Fast Mapping in Vision-Language Models](https://arxiv.org/html/2306.08685v1)

#294 New，v1 §2–4。预训练在掩码预测与物体定位之外增加词/区域对齐；定位未见词所指区域与拼出该词是两次验收，不是同一任务的全能输出。§4.1 的未见词 Any-IoU 为 56.3%，而恢复这些词的 HR@1 为 4.2（已见 66.9）；§4.2 表 4 “pizza”在 8 个配对例时，log G-PPL 1.47 对无接地版本 2.21，但 0 例时本法 10.70 高于对照 9.59。表 3 按训练步数展示的是有特定框标注预训练、有对照评估协议的结果，不能写成任意域 10 倍数据效率。`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 已要求显式词义、区域引用与几何各自验收，局部反侧留报告。

### [Evaluation and Optimization of Gradient Compression for Distributed Deep Learning](https://arxiv.org/pdf/2306.08881v1)

#391 New，v1 §III–V / Algorithm 1 / Table III / Fig. 6–7。ACP-SGD 在相邻步分别更新 P、Q，复用前一步另一因子，同时记录局部误差反馈。这让当前步只需归约一个因子，能与反向和合桶组合；代价是因子陈旧和误差状态，不能认为同一梯度上完整 PowerSGD 的等价执行。表 III 在 32×RTX 2080Ti、跨节点 10GbE，BERT-Large step time 2307/392/516/245 ms（同步/Power-SGD/加系统重叠的 Power-SGD/ACP-SGD）；ResNet-50 的两个 Power-SGD 对照又都慢于同步基线。Fig. 6–7 的收敛和移除误差反馈/复用的反侧来自不同的 4 卡 CIFAR-10 小模型；不把 BERT 迭代时间当同质量的总训练时间，也不用摘要跨配置倍率取代 Table III 的分母。`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) 已分别核误差反馈、可重叠窗口和到目标质量的成本；本次采用局部对照，不改共享段或把机制写成同步归约默认。

### [FP8 versus INT8 for efficient deep learning inference](https://arxiv.org/pdf/2303.17951v2)

#920 Replace；[父 v1](https://arxiv.org/pdf/2303.17951v1) §3.2 曾在必要位宽未知后推断大型模型跨设备需 FP32 累加；子 v2 §3.3 改为必要浮点位宽仍未确定，并区分芯片提供哪些 accumulator 与实际就该选哪一种。两版均以 Fig. 3 图注为准：在 App. B 假设下，FP8-E4/FP16 累加的单 MAC 相对作者的 INT8 基线估算多 53% 的二输入门；v2 正文误指 Fig. 1，两版的 Fig. 1 都是加速器示意。门数不是 v2 新实测、芯片电耗或全模型时延。v2 修订不能倒推 INT8 永远适用，也不将初稿的 FP32 跨设备推断当已证必要；`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 仍分格式、累加数值与实际执行验证，限日报记录本次澄清。

### [Efficient Token-Guided Image-Text Retrieval with Consistent Multimodal Contrastive Training](https://arxiv.org/html/2306.08789v1)

#344 New，v1 §III-B–D / §IV，Tables III/VI、Fig. 7。两路独立编码器共训图文全局与局部表示；部署评估先全局找前 100，再用图像区域/词项最大相似度与全局分合并重排。COCO 5K 的文本→图像 R@1 为全局 38.2、局部 43.3、二段合并 45.1，图像→文本为 50.1/57.5/59.3；同表 DCPG 为 46.2/68.7。表 VI 是 Flickr30K 的共训及一致性目标消融，不能当作 COCO 重排增益的归因。Fig. 7 为 Tesla P100 的整测试集双向总时间，不能据此核算单请求、动态索引、上传/区域提取或生产并发的成本；粗排未召回也不能被重排找回。`AGENT-RAG` [Ch76「在线检索」](../../../../books/part-07-agent/76-rag.md#online-retrieval-pipeline)已有候选生成与重排分工；窄图文实验不另改共享选择规则。

### [OpenAGI: When LLM Meets Domain Experts](https://arxiv.org/pdf/2304.04370v3)

#931 Replace，[父 v2](https://arxiv.org/pdf/2304.04370v2)已含任务反馈强化训练及非线性组合；只采用子 v3 §5.5 表 2 的普通图文/文本任务提示对照。工具仅给名字、改成带用途及输入/输出类型文字说明时，Overall 在 GPT-3.5-turbo 为 0.0702→0.1907、Vicuna-7B 为 0.0201→0.0884、Flan-T5-Large 为 0→0；Vicuna 的单列 BERTScore 反从 0.0603 降至 0.0267。这里比较说明包，不分离类型字段的单因素效果，不能代实际 schema 校验或广义执行可靠性。`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md)已有工具提案与执行校验分责，局部对照只留日报；不采用开放任务执行能力主张。

### [PersonaPKT: Building Personalized Dialogue Agents via Parameter-efficient Knowledge Transfer](https://arxiv.org/pdf/2306.08126v1)

#59 New，§3.1/§4.1–4.3 / Table 2。冻结 GPT-2，先用多角色对话训练共享连续前缀，再初始化仅从目标角色数据学习的独立前缀；部署消费的是训练工件，不要求显式自然语言角色说明。少样本 Part C 的无描述随机 prefix 与 PersonaPKT-base 的 1-gram F1 为 8.12/14.91，C Score 却为 0.26/0.11，不能由生成代理更好推出人格一致性也更好；显式资料与全量训练的预算不同。每角色参数比例小不等消息、数据或服务成本低；不输显式文本不证明训练数据或工件保密。`AGENT-PROMPT` [Ch74](../../../../books/part-07-agent/74-prompt.md) 已要求软提示绑定底模及消费者，本项只留这个指标分叉，不新增隐私或跨模型部署承诺。

### [INSTRUCTEVAL: Towards Holistic Evaluation of Instruction-Tuned Large Language Models](https://arxiv.org/pdf/2306.04757v3)

#1039 Replace；对读[父 v2](https://arxiv.org/pdf/2306.04757v2)及子 v3 的 Table 5。父版已有绝对分与平均差；子版明确列每个 benchmark 相对对应基础模型的差，绝对分与示例行平均差不当新跑。普通切片：Flan-Alpaca 11B 平均 +24.0，BBH −7.0；Mosaic-Chat 7B 平均 +3.3，DROP −7.4。不能用这些差值给训练数据质量作单因素归因，也不采用其它评价主题的泛化。`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已有分项保留及按验收人口决策，故只报告该版修订和两个反侧。

## 5. 缺口与下一步

- **本窗无尚可执行待办。** 独立复核完成 24 个候选、具名版本差异、分层排除及来源止点；#892 [Ch36 正文写后](../_sources/daily-20230617/INDEPENDENT_FIRST_BATCH.md#写后复核通过)已通过。
- **本窗终态保留项，不支持正面证据、候选、Books 或无遗漏断言：** Anthropic、Qwen、DeepSeek、Moonshot、Z.ai、百度、MiniMax 的当日官方历史证据仍有缺口，逐源的失败范围、可替代材料及定点重开见 [§2](#2-来源覆盖) 和[来源记录](../_sources/daily-20230617/SOURCES.md#首轮机构证据与恢复)；暂停腾讯只在用户解除后重开。
- **外部保留，#860 BLIP-2 Table 4**：VQAv2 的 ViT-g + OPT 6.7B 一行在 [arXiv v2](https://arxiv.org/pdf/2301.12597v2#page=7)、[arXiv v3](https://arxiv.org/pdf/2301.12597v3#page=7) 和 [PMLR 版](https://proceedings.mlr.press/v202/li23q/li23q.pdf#page=7)均为 `82.19 / 82.30`，但 v2 与 PMLR 列头为 `val / test-dev`，v3 为 `test-dev / test-std`。这是评估集归属冲突与可能的结果勘误信号，不能定为纯排版，也不能确认是哪个评估集或有新实验。不入候选、正面证据或 Books，不用于全覆盖断言。仅在得到能将同一模型行和两个分数绑定到实际 split 的作者评估产物（如评测日志或提交回执），或作者/出版方明确勘误时，重开 Table 4 与依赖判断；§3 方法、Table 2 和 §5 限制无须重读。
- **范围隔离**：Meta 窗内旧题录一条与分类索引中的 #`2306.08135` 仅保必要身份，不读受限原件；不计候选、证据、Books 或覆盖。其余明确越界线索同样不入册。

## 6. 复核

复核者：本轮主协调（非本日作者）；复用其他非作者分批回执。

结论：通过

[首批五项及写后](../_sources/daily-20230617/INDEPENDENT_FIRST_BATCH.md)、[八项续批](../_sources/daily-20230617/INDEPENDENT_EVIDENCE_SPLIT.md)、[十一项续批与来源、换版复核](../_sources/daily-20230617/INDEPENDENT_CLOSURE.md)覆盖 24 个候选及 Books 分流，其中 23 项留日报，1 项实际整合。已实际读回 #138/#344 的措辞、#920 图号及分母、#994 维度勘误边界和 #860 的评价人口冲突。来源按 14 行和实际主题停止范围验收，外部保留非完整覆盖，不据原榜总数声称逐篇重审。

机器校验：本日 V3 结构/一致性校验与 42 项报告窗测试通过，不替代独立语义复核。
