# Daily Research — 2023-04-25

**规范：** V3
**窗口：** 2023-04-24 ～ 2023-04-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T09:38:00+08:00

## 1. 结论

本窗七个家族通过日期与贡献筛选，确版证据与整日独立复核均已通过。固定摘要向量在受限任务上可跨很长输入，但读出能力随问题改变；检索可分别控制等大候选库中的近邻与文本细节；训练时看全的教师可以帮部署时缺一路的学生，但不能用平均分代替完整、缺失各子群的回归。Ch22、Ch23、Ch66 三处 Books 实写均通过独立写后复核。DeepMind 的具名收益分配实验经复核排除；Think 的同核心早稿公开日期仍只作 §5 保留。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 原 1492 条，本窗零；旧 Research 及 overview 精确 CDX 键空。 | 已检查 | 仅支持 News 的日级切片，旧研究目录未恢复。 |
| SRC-ANTHROPIC | [04-24 00:33:23Z Research](https://web.archive.org/web/20230424003323id_/https://www.anthropic.com/research)实际恢复，近窗条目原站日期为 03-16；另查旧 index 精确键无捕获。 | 已检查 | 限该期 Research 快照和此处主题，非独立全站证明。 |
| SRC-GOOGLE-AI | [Atom 本窗](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-23T16%3A00%3A00Z&published-max=2023-04-24T16%3A00%3A00Z&max-results=50)一条 CHI 导览；定点另得 [DeepMind 04-24 对齐博客](https://deepmind.google/blog/how-can-we-build-human-values-into-ai/)及其 PNAS 原件。 | 受阻 | Atom 和具名来源有实体；旧 Google Research pubs、DeepMind 论文目录的当窗原件仍缺，见 §5。 |
| SRC-META-AI | 旧 FAIR Publications、旧 blog 精确键空；仅核 [Meta 官方当代博客页](https://ai.meta.com/blog/?page=15)近窗边界 04-17 DINOv2、04-25 条目。 | 受阻 | 不是恢复的旧 FAIR 论文目录。 |
| SRC-QWEN | [官方项目](https://qwenlm.github.io/)精确日档索引空。 | 受阻 | 当窗项目研究正文未恢复。 |
| SRC-DEEPSEEK | [官方首页](https://www.deepseek.com/)精确日档索引空。 | 受阻 | 缺有日期的历史原件。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)精确日档索引空。 | 受阻 | 不能由当前平台路径否定同期机构发布。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未查。 | 受阻 | 只在明确解除暂停后重开。 |
| SRC-ZAI | [ChatGLM-6B 主支 REST](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?sha=main&since=2023-04-23T16%3A00%3A00Z&until=2023-04-24T15%3A59%3A59Z&per_page=100)三项：反馈采集计划、下载统计范围和名称；三个确版补丁已读。 | 受阻 | 只关闭这三项；旧 Research 当窗原件未恢复。 |
| SRC-BYTEDANCE-SEED | [官方 2023 年目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)论文 US/CN 为 11/0，博客 US/CN 为 0/0，无续页；按非空原 `PublishDate` 裁到 BJT 窗后均无项。 | 已检查 | 只限现行可筛目录，不代同期发布全集。 |
| SRC-BAIDU-ERNIE | [ERNIE develop 正式仓](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-04-23T16%3A00%3A00Z&until=2023-04-24T15%3A59%3A59Z&per_page=100)定点 200/空，旧技术博客精确 CDX 空。 | 受阻 | 缺可读当窗技术博客或具名模型报告。 |
| SRC-XIAOMI-MIMO | [小米 2025 Q1 原披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)首代公开在 2025-04。 | 不适用 | 仅指 MiMo 项目。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)和[中文](https://www.minimaxi.com/blog)日级精确 CDX 无捕获。 | 受阻 | 缺当窗模型/系统原件。 |
| SRC-ARXIV | [04-24 12:03:16Z 官方榜实体](https://web.archive.org/web/20230424120316id_/https://arxiv.org/list/cs/new) New 283、Cross 39、Replacements 158，按 12 类的模型/训练/多模态/Agent/检索主题核验；同日官方 DOI 登记另查，不拿登记代公告。 | 已检查 | 480 是原始主条目数，非审阅篇数；Think 的同核心早稿另见 §5。 |
| 表外：[ACM CHI 2023](https://chi2023.acm.org/) | Google Atom 触发六项具体论文；[Mobile UI](https://api.crossref.org/works/10.1145/3544548.3580895)、[PromptInfuser](https://api.crossref.org/works/10.1145/3544549.3585628)等六个确切 ACM DOI 均记发布 04-19，非本窗首出。 | 已检查 | 仅核具名论文批次，不穷举制品或工作坊。 |

[实际 URL、范围、原始对象和代表性排除](../_sources/daily-20230425/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Scaling Transformer to 1M tokens and beyond with RMT](https://arxiv.org/abs/2304.11062v1) | 2023-04-24 | 固定摘要下分开测序列长度、训练跨度和读出任务；2+3+2=7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#固定预算查询时点与训练信用)，[POST 通过](../_sources/daily-20230425/BOOKS_POST_CH22_INDEPENDENT.md)。 |
| [DIN-SQL](https://arxiv.org/abs/2304.11015v1) | 2023-04-24 | 同基座的 schema、难度分路和提示纠错有独立反侧；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md#抽象粒度过程先验与约束分解)已把子问题难度路由、上下游依赖及原题终验分开；本窗增添只读 SQL 的有界对照。 |
| [Contrastive Language, Action, and State Pre-training](https://arxiv.org/abs/2304.10782v1) | 2023-04-24 | 分布表示对不同方向的检索并非一同改善；2+2+2=6 | 标准完成 | 仅报告：Language-Table 的检索/描述与动作先验结果，后者无等预算的点表示控制，不建立新的通用控制选择。 |
| [Rethinking Benchmarks for Cross-modal Image-text Retrieval](https://arxiv.org/abs/2304.10824v1) | 2023-04-24 | 等大随机/近邻扩库，与固定新库的参考描述改写分验；2+2+3=7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#模型比较先固定候选池适配程序再看逐题得失)，[POST 通过](../_sources/daily-20230425/BOOKS_POST_CH66_INDEPENDENT.md)。 |
| [M3L](https://arxiv.org/abs/2304.10756v1) | 2023-04-24 | 完整配对教师与缺模态学生的训练输入分责；2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#缺失条件下的共享初始化与预测支持)，[POST 通过](../_sources/daily-20230425/BOOKS_POST_CH23_INDEPENDENT.md)。 |
| [IDQL](https://arxiv.org/abs/2304.10573v1) | 2023-04-24 | 普通仿真中由行为分布提议，另以价值估计从有限候选抽取；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#online-correction-可以把-counterfactual-proxy-与真实-residual-分开)已有冻结提议/候选搜索/价值评分的分责和估值失配代价。 |
| [RoCOCO](https://arxiv.org/abs/2304.10727v1) | 2023-04-24 | 分报合成近似负例误入首位，而非只报正确召回；2+2+2=6 | 标准完成 | 仅报告：具体合成库、评分与误入率诊断；改写与分母共变，不补写为独立语义效应。 |

## 4. 证据与知识整合

### [Scaling Transformer to 1M tokens and beyond with RMT](https://arxiv.org/abs/2304.11062v1)

[原 RMT v1 §3/Fig. 5](https://arxiv.org/html/2207.06881v1#S3)已把记忆向量跨段传递并测试长度；本版 §2–4 用预训 bert-base-cased，输入 512 中实际内容 499，10 个可学习记忆向量和 3 个特殊 tokens。跨段只有摘要向量；评估末端六选一，bAbI 一至两个事实埋在不相关的 QuALITY 文字中。Fig. 5 是同一架构的不同训练段数 checkpoint，不是同总训练费用消融；训练到至少约五段后观察到在约两倍段数的任务上接近饱和，但长段训练后单段 reasoning 有反退。最大验证是 4096 段 / 2,043,904 tokens，找并记住事实比双事实组合容易。§2.1 的 OPT FLOPs 为固定段长的估算而非 BERT 端到端计时；§4 有多卡 1080Ti、长评估改用单 A100 40GB，不给生成吞吐和等硬件净速。需要任意旧细节时不能用这份测试替代显式历史/检索。书稿差额为固定状态对任务、训练跨度的条件证明，而非“首次发明 RMT”。

### [DIN-SQL](https://arxiv.org/abs/2304.11015v1)

§4 先提取 schema 及题目给出的值，再路由到单表、非嵌套或嵌套分支（后两种有不同的中间表示或子查询），最后选择轻量提示纠错；只讨论有权访问的只读数据题。Spider dev 的同 CodeX Davinci §5.6/Table 5 执行正确率 69.9，去 schema 65.9，统一 few-shot／统一展开推理分别 63.1／68.2，统一展开并不让所有难度受益。GPT-4 本配置柔和复核 74.2，通用“有 bug”提示 70.0，反低于不复核 73.3；不能把任何自审都当 verifier。Table 2 的 85.3 是不同 holdout，EX 是在评测库比执行结果而非权限/语义证明。每段模型请求和提示总 tokens 计费，原文未给配平延迟或费用。

### [Contrastive Language, Action, and State Pre-training](https://arxiv.org/abs/2304.10782v1)

§V 语言和行为编码器输出高斯参数，采样后做对比对齐；两个辅助消费者分别解码描述以及在当前状态下拟合示教动作。§VI 同一 Language-Table 留出资料的点表示→分布表示，Table I 文本检索 R@1 从 40.0 到 73.3，行为检索反从 86.7 到 66.7；Table II 描述判对 40.0→46.6。Table III 的学得行为先验／文本条件／随机探索 87.7／60.0／27.7 是特定平面积木场景的有效轨迹比例，不是等预算的点表示对照，也不签真实安全控制或分布校准。额外编码、采样和行为先验训练不能从检索表抵销。

### [Rethinking Benchmarks for Cross-modal Image-text Retrieval](https://arxiv.org/abs/2304.10824v1)

§3 用 CLIP 从 COCO unlabeled 2017 等同源池找相似图、用 VinVL/GPT-2 补粗描述并以 CLIP 评分筛选；§4 Fig. 8 的等大随机扩库比相似扩库容易，控制规模、不控制实际语义标签全部真值。Table 4 在同一新库和 X-VLM 下，MSCOCO 文搜图 R@1 38.77→44.50 是描述变化，不是模型训练改进；Fig. 10 的受控近似错误／人改文本配对仍有错误。近邻与拟补内容引入原筛选器偏好，候选还可能拥有多真匹配；生成、独立人核及复评均计费，不混旧库、新库的部署效果。书稿差额是同一固定模型上的等规模替代库与固定库的改文两轴，不重复 SugarCrepe 的无图探针对照。

### [M3L](https://arxiv.org/abs/2304.10756v1)

§3.3/Fig. 3 对同一未标注样本，RGB-D 教师生成 hard pseudo-label，共架构但不共享权重的学生可见双路或只见其一；同一个可学习 token 填整路，部署仍只消费真实可见输入和占位。Stanford Indoor 0.2%（98 labels）Table 5 同 Linear Fusion：仅监督的 MM-Robust／RGBD 为 34.96／46.60，加入朴素模态屏蔽为 40.91／45.53，屏蔽加未标注 42.70／46.81，完整教师对缺模态学生为 45.46／49.05。MM-Robust 是三种测试输入的平均，不替单路指标；不同采样/标签比例不能套一个固定增量。还要完整对齐的未标注教师输入、独立样本监督、训练期教师前向和部署期缺失回归，不把占位当作缺失事实。

### [IDQL](https://arxiv.org/abs/2304.10573v1)

§4.2/§5 把普通 IQL 的单峰执行近似换成单独拟合离线行为分布的 diffusion proposal，价值估计只对采到的动作重加权；评估时也可取最高估值。§6.3/Fig. 5 同类 D4RL 中贪心选择通常强于随机隐式选择，exponential critic 不稳定；Table 1 不普胜，例如 `hopper-med` 的已报告多调参对照 DQL-A 90.5、IDQL-A 65.4。附录设置按制度取 32/128 或 64 个候选，§F.3 所测 D4RL 五次去噪较合适，增加轮数还会拉长决策；不能从估值或训练计时推真实回报或推理净收益。限定仿真、无语言控制或实机保证。

### [RoCOCO](https://arxiv.org/abs/2304.10727v1)

§3–4 用受控图文不匹配干扰检索，明确区分原正例 R@1 与新增错误项 FR@1；I2T 是 5 千原图×5 万候选文，T2I 是 2.5 万查询文×1 万候选图，分别测量。Table 3 同一配对配置 BLIP ViT-B 的 COCO 原 R@1 81.90、Rand-voca 扩库 R@1 64.50、FR@1 23.72；Table 5 同模型另有按删除代理权重而异的反例。新旧库大小和构成共变，FR@1 只定位新错项被提到首位，不能把差额完全归于某种词面捷径或视为线上失败率。与本窗自然近邻等大扩库不同，不合并两行。

代表性排除保存在[原始筛选记录](../_sources/daily-20230425/DISCOVERY.md)。事实准确性短评的公开 demo 案例可反驳“演示无误”，无同题随机对照、证据可得性控制或新验收协议；不作服务排名。Dater v1/v2 都保留 Codex 72.6，不把删除的另一分组 ProgVGAT 误当基线修订。DeepMind [PNAS 研究](https://www.pnas.org/doi/10.1073/pnas.2213709120)五项收益分配实验共招募 2,508 人，按原文排除后为 2,101 人；比较预定义分配规则的规范偏好，不提供模型优化或生产评价协议，独立复核确认不入选。

## 5. 缺口与下一步

- 本窗无可执行待办。Books 三项[独立 PRE](../_sources/daily-20230425/BOOKS_PRE_INDEPENDENT.md)及实际 POST 均已通过：[Ch22](../_sources/daily-20230425/BOOKS_POST_CH22_INDEPENDENT.md)、[Ch23](../_sources/daily-20230425/BOOKS_POST_CH23_INDEPENDENT.md)、[Ch66](../_sources/daily-20230425/BOOKS_POST_CH66_INDEPENDENT.md)。
- **本窗终态保留项：** [Think Before You Act 官方 New v1](https://arxiv.org/abs/2304.11063v1)当窗公告可核；[较早制成的同核心匿名稿](https://openreview.net/references/pdf?id=rO6hiO4YJ)已有相同交织机制和两张关键表，PDF 元数据不定公开日。OpenReview note API 问题与精确档案空结果见原始记录。不计本日已归属候选、不用于正面证据、Books 或无遗漏断言；取得可公开核验的带日期 workshop 正文、历史快照或出版方公开事件后定点重开该家族。
- **本窗终态保留项：** §2 未恢复的是具名的历史目录/文章入口，不是证明零发布的空库；不用于正面证据、Books 或无遗漏断言。取得对应日档可读正文、带日期具名官方版本或异常发布证据后才定点重开。Hunyuan 只在用户解除暂停后重开。

## 6. 复核

复核者：主线程（非本日报作者及书稿写入者）

结论：通过

[整日回执](../_sources/daily-20230425/FINAL_INDEPENDENT.md)复核七项确版和具名排除、Seed 四切片、三处实际 Books、Think 日期及外部历史档案终态隔离。核验限约定主题和具名材料，未把整榜或全会视作审尽。V3 报告校验通过。
