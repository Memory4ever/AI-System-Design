# 2025-04-04 Daily：独立准入复核

复核者：协调 Codex（非本日报作者）。窗口：北京时间 2025-04-03。只验作者已列的首批四项、两个代表排除和一项去重，不签正式证据、Books 或整日。

## 原件与首批准入

重新取 [04-03 arXiv CS 原始历史公告](https://web.archive.org/web/20250403031332id_/https://arxiv.org/list/cs/new)，页头 Thursday, 3 April 2025，实有 732 个榜位，与作者三段 417+40+275 相符。按指定行和精确 v1 核身份及题摘，公布范围从日榜内容来，不从文件提交时刻、ID 字符或快照时刻猜。当前主题集覆盖不同 ROADMAP 分支，不把整榜当须关闭队列；其余主题和具名修订仍待核。

| 原榜与精确来源 | 判断 |
| --- | --- |
| #108 [ThinkPrune v1](https://arxiv.org/abs/2504.01296v1) | 2+2+2=6，通过。早停只改变执行，逐轮更紧的训练生成约束使策略学会在预算内到达终局；题摘零奖励对象是超限未完成的输出。核运行时强制截断、单阶段训练和同任务长度/质量对照，额外 RL/rollout 另付，不把 cap 当通用停止条件。 |
| #118 [Adaptive Rectification Sampling v1](https://arxiv.org/abs/2504.01317v1) | 2+2+2=6，通过。不是给每条轨迹定量加步，而是按 PRM 与具体步骤的反思触发重新分配；核验证器的误判、选择费用、额外生成以及真正的总预算，不从步骤代理推最终正确率。 |
| #287 [InfiniteICL v1](https://arxiv.org/abs/2504.01707v1) | 3+2+2=7，通过。短时语境先提取再以参数形式保存，改变的是可读取对象及更新责任；并非延长窗口。验证实际训练输入、选取机制、跨轮覆盖/回退及 token、训练费用和错误写入；标题不授无限持久记忆。 |
| #404 [OpenCodeReasoning v1](https://arxiv.org/abs/2504.01943v1) | 2+2+2=6，通过。训练数据的执行过滤也会改变题目和轨迹多样性，值得看同基座、训练预算和测试是否分账。此处仅讨论正常编程竞赛数据训练，不能把训练的局部选型外推成部署验收或跳过实际执行核验。 |
| #208 [Test-Time Alignment v1](https://arxiv.org/abs/2504.01489v1) | 排除。估计 next-item 目标下的时间变化与用户兴趣，公开对照不提供独立的模型在线记忆和回退约束。不是关键词排除，亦不否认局部机制。 |
| #3 [Mesh Compression v1](https://arxiv.org/abs/2504.01027v1) | 排除。小网络拟合单网格位移场并编码面片几何，与本书的模型/KV 量化或可被基础模型消费的通用物理状态不是同一设计对象。 |
| #350 [PaperBench v1](https://arxiv.org/abs/2504.01848v1) | 去重通过。实际对照 [OpenAI 官发](https://openai.com/index/paperbench/)、题目与 20 篇、8,316 个 rubric 节点、独立 judge 评价的同一机制；北京 04-02 官发归 [04-03 Daily](../../03/README.md#paperbench)，本窗 arXiv 公告不重复作者首次技术披露。 |

按上述边界进入必要证据及 Books 处置，不重跑此批准入。全日覆盖、报告输出和实际写后仍不在本次签收范围。

## 首批四项正式证据及 Books

非作者逐项使用本窗已校准的精确 v1 和当前书稿，只签这四项，不重签准入或扩大答复范围。两项仅报告，两项已有覆盖，均不申请 Books 写入。

- **ThinkPrune，标准，通过。** [v1 §§3.2–3.3、4.1–4.2](https://arxiv.org/html/2504.01296v1#S3) 支持裁后无有效答案即不给正确性奖励，短轨迹课程继承 checkpoint。Table 1 的 32,768 是包含最终回答的测试上限，不是训练阶段 2K 的线上硬限制。DeepScaleR-1.5B 同最终 2K 两种路径 61.7/63.2，QwQ-32B 则 82.7/82.4；按样本平均准确率，非硬件或尾时延。保上界分责、逐阶段成本和模型反侧；[Ch20 已将运行时上限与动态反馈分开](../../../../../books/part-02-model/20-sampling.md#从请求级-budget-到轨迹内-feedback-control)，不由课程序列改默认训练或服务规则。
- **Adaptive Rectification Sampling，标准，通过。** [v1 §§3.2.2–3.3／算法 1、§4 Tables 2–3](https://arxiv.org/html/2504.01317v1#S3) 以 step 分隔符中断，观察低 PRM 分数后给反思触发并把原前缀继续保留；没有 KV 回滚或正误证明。N=8 的 52.6/54.8 是 MATH500、Llama3.2-3B-Instruct 下按该文判定的结果，858.7/478.7 是另表单解平均，不拼成同请求 SLO；proposer 和另一个 Llama3.1-8B PRM 的费用均须算。此例保留过度重想的反侧，[Ch80 的可执行诊断](../../../../../books/part-07-agent/80-reflection.md#reflection-应输出可执行诊断) 已说明触发不代任务验收，不新增通用阈值。
- **InfiniteICL，深入，处置通过，报告须明确口径。** [v1 §§4.2–4.4、5.1/6.2–6.4 Tables 1–4](https://arxiv.org/html/2504.01707v1#S4) 预造训练续写，通过有/无条件的路径差选样，蒸馏后改变 checkpoint，不是扩大同一注意力窗口。Table 1 的 NQ 原始 EM 45.2、完整上下文 53.6、无上下文 21.4；约 84% 是 `45.2/53.6`，论文 `0.74` 是扣除无上下文基线再算 `(45.2-21.4)/(53.6-21.4)`，不是两个矛盾的原始得分，也不能与综合 1.03 直接对换。Table 3 低 PPL 未保 Knowledge Update，Table 4 128K 中段截断对照非等预算。实际 [Ch77 参数固化](../../../../../books/part-07-agent/77-memory.md#experience-distillation先保留外部证据再选择是否固化进参数) 已分外部原始证据、写入 checkpoint 及回退，处置为已有覆盖，不能据论文许诺每条历史可回读或删除。
- **OpenCodeReasoning，标准，通过。** [v1 §§2.2–2.3、4.1 Table 3/Fig. 4](https://arxiv.org/html/2504.01943v1#S4.SS1) 在同一 14B 模型下，通过/全失败各 151,251 条，LiveCodeBench 47.0/52.3；额外执行不过滤的全量组 445,618 条、54.1。三组都不是未经基本数据处理的原始教师输出；样本数相同的两组题难人口不同，不能识别错误示范本身正因果。现有 [Ch27 过滤会改变覆盖](../../../../../books/part-04-training-system/27-data.md#quality-filtering-在过滤什么) 承载这一约束；不由训练分布下的反例建议跳过交付程序测试或泛化保证。

没有写 Books，未核下一批、来源余项或整日。

## 第二批：MagicDec 排除、C2R／Slow-Fast 准入及证据

2026-12-02 续核；沿用首批四项正式证据和 Books 结论。重新取得 [04-03 原始 CS 榜](https://web.archive.org/web/20250403031332id_/https://arxiv.org/list/cs/new) HTTP 200（2,171,210 bytes），页头 Thursday, 3 April；核到 New #123/#128 和 Replacement #529 的原行，不从稿内 04-02 提交时间归档。以下只签作者已列的两项准入、明确受证据支持的命题和具名排除；作者实际正文、正式 Books 处置和日级均不代签。

- **#529 MagicDec：排除通过。** 独立取 [v4](https://arxiv.org/html/2408.11049v4) 与 [v5](https://arxiv.org/html/2408.11049v5) 原 HTML（HTTP 200，335,740／335,749 bytes），抽取 `<article>`，仅归一同论文的版本限定链接，再做逐行 diff。两版各含 128 个 MathML 元素；唯一正文差异在 §7 致谢加 Li Auto，未见 verifier、压缩预算、评测和代码链接改变。[v5 版本史](https://arxiv.org/abs/2408.11049v5)的 04-02 是提交，不取消 04-03 Replacement 身份；该修订不评分、不采为新证据。未逐图或二进制、作者仓／许可史全查，有具名实质反证才重开。
- **#128 C2R：准入通过，`3+2+2=7`；深入证据限定通过。** [v1 §3.2–3.4](https://arxiv.org/html/2504.01337v1#S3) 从预训练模型按层统计同 token 的 expert 共选，对每个首选 expert 保留历史最常共选的 `T` 个候选；每个 token 仍先全局选 top-1，再按门分在对应名单内选余下 `K−1`，不是先选固定物理组，也不减少该 token 的 `K` 份 expert 计算。作者在替换路由后做 SFT；合置及每目的设备传一份、当地展开是另一步，不能用部署布局替代路由/权重更新，也不意味着跨不同设备不再传输或数据/梯度合并免费。
- **C2R 对照和费用。** [§4.1–4.5、Tables 1–3、§6](https://arxiv.org/html/2504.01337v1#S4) 比同基座原 top-k、随机共选名单和按画像共选名单；LLaMA-MoE 的 GPQA 为原 top-k 24.37、随机 24.15、C2R 24.11，不能签逐项等质。WikiText 64 段 × 2,048 token 上的效率列是 profiler 量得的 All-to-All 时间占比 `P` 乘估计冗余率 `r`，不是优化后服务 wall-clock；Qwen-MoE EP=4 的 `61.9%×40.2%≈24.9%` 正是该模型。EP=5 的 29.3% 到 EP=6 的 25.4% 也只是可省时间投影，不审批最优 EP。§6 把真实架构上的高效零重复实现留作后续；画像、SFT、合置容量与热点、打包/本地展开、combine 和完整负载回归均不能免账。未复现实现、无生产硬件/互联、端到端吞吐或 SLO 证据。
- **C2R Books 建议：仅报告，不把邻近论点写成完全覆盖。** `MODEL-MOE` [Ch21 改写通信图／Router 与 Placement](../../../../../books/part-02-model/21-moe.md#改写通信图需要显式模型身份) 已分改模型与不改路由的布局，也有 EMA 共选影响再次 Top-k 的不同分支；`TRAIN-DISTRIBUTED-TRAINING` [Ch36 静态放置及共激活段](../../../../../books/part-04-training-system/36-distributed-training.md#expert-parallel-从静态放置到动态-token--weight-spill) 已指出即使各 expert 均衡，热门共选若分散仍多发，已有不改路由的目的节点集合优化。C2R 的特有差额是由首选 expert 索引的固定硬名单，不是共选本身或单次传输。本文证明窄路由选项及任务反侧，未证这条硬限制相对不改路由的放置/去重有净收益；不在 Ch36 重写。若来稿拟推进持久采用，只重开同负载下匹配质量和真实 dispatcher 时间的对照、全成本及路由回退，不采用表中投影作准入证据。
- **#123 Slow-Fast：准入通过，`3+2+2=7`；深入证据限定通过。** [v1 §§3.1–3.3、附录 B](https://arxiv.org/html/2504.01328v1#S3) 图像编码/投影和 `2×2` 空间池化后的逐帧视觉表示才是 slow bank；fast 分支再做时间采样/池化，与文本一同进入 self-attention。混合层里复用文本位置的 self-attention query，并把另投影的 slow K/V 用于 cross-attention，门控合回文本；不是保原视频、逐像素回读、门先选帧/稀疏 fetch 或只读已到达的流式因果接口。固定文本 query 数时该注意力项随 slow token 线性增长；编码、投影与驻留仍增，动态门控不消除 dense 读取。
- **Slow-Fast 对照和费用。** [§§3.3、4.2–4.4 Tables 3、6、8](https://arxiv.org/html/2504.01328v1#S4) 的消融第二阶段使用约 665k 图文指令和 1.4M 视频指令的精简人口。Table 3 的五项均分：16 帧自注意力 54.0、64→16 池化仅自注意力 56.1、去 fast 分支的 64 帧 cross-only 49.5、64/16 直接采样双读 58.3、以池化总览的双读 60.7；直接采样双读的 MLVU 62.5 仍低于仅池化的 64.5。Table 6 只引用同表均分 Text 58.3、All 57.1、Visual 56.6，不跨表合并分项。Table 8 的 16 帧 self-only 19.64 TFLOPs，对 64/16 与 96/16 分别为 19.80、19.88，均为 1,296 个主干视觉 token，仅首个 LLM forward、**不含视觉 encoder**，不代表显存峰值、完整 decode 或服务时延；不以摘要的 128 帧/3% 补该表。§4.4 外推至 192 帧仍漏掉片尾细节，留固定预算和原视频/更密输入回退。
- **Slow-Fast Books 建议：有窄差额，未签 PRE／POST。** 唯一 owner `MULTIMODAL-REPRESENTATION` [Ch23 Cross-attention fusion](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#cross-attention-fusion)。当前邻接（约 1605–1607 行）已保完整视觉 bank、区分少数 cross 层读与 shared 层改写、并给 cross-only 和压太强的反侧；不另写一般双支路。可供作者提出的差额仅在同一 hybrid 层同时保留压缩总览 self-attention 和文本按 query 直读时间未压缩的旁路，强调 slow 并非无空间压缩，门控和少主干 token 都不能省全账；同一 bank 换哪类 query 会影响效果。可在该现有段与「双向交互不等于往返对应」之间核窄稿；本回执仅核证据和差额，未收到作者实际拟文，不算 Books 整合或写后复核。

## 来源定点交接与剩余

- **MiMo 可收窄为本窗不适用（仅此研究线，交作者同步）。** [小米发行方季度材料](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)明示首个开源推理模型于 2025-04 推出；与 [XiaomiMiMo/MiMo-7B-Base 发布方模型仓](https://huggingface.co/XiaomiMiMo/MiMo-7B-Base/commits/main) 的签名起始提交一致，模型 API 返回同一 ID 的 `createdAt=2025-04-29T23:41:27.000Z`（北京时间 04-30）。初始仓记录仅作为晚于本窗的具名旁证，不改称精确公开时钟；GitHub repo API 403 `rate limit exceeded`，不重试。没有用该组合推小米整体研究零命中或重编其他日候选。
- **Seed／Multi-SWE-bench 只签发布身份。** 实读 [Seed 04-03 官卡](https://seed.bytedance.com/en/public_papers/multi-swe-bench-a-multilingual-benchmark-for-issue-resolving) 与[官仓 News](https://github.com/multi-swe-bench/multi-swe-bench#news) 的同日开放公告。发布者 [评测仓](https://huggingface.co/datasets/ByteDance-Seed/Multi-SWE-bench/tree/a99506089595a644a49d0c7738586c1e7fdc3b01)和[训练仓](https://huggingface.co/datasets/ByteDance-Seed/Multi-SWE-RL/tree/532b1730f93f3161766f27c0e2898a8ac5153d1b)已有窗前文件提交（平台提交 API 分别为 `2025-03-31T18:20:22Z`／`18:35:11Z`，即北京 04-01）。评测快照树已有七语言目录；提交或建仓不证当时公开权限，故只认 04-03 明示公开事件，不签首次可访问，也不移动候选归属。后出 arXiv、当前 viewer/主支不回填本窗实验。由作者先定此窗采用命题；此处不新增候选、自签分数或验具体仓库样本。
- **仍未签日级。** 当前作者仍须将两项已验证的证据边界和 Books 决定投影到实际稿，若选择整合 Slow-Fast 则需另验 PRE／POST。Multi-SWE 的贡献定案，以及 DISCOVERY 具名 PORAG、#352/#379 的安全评估边界和后续主题筛选尚有可执行项；没有把原榜变为遍历任务。此前 429／历史目录缺口仅承认作者记录的覆盖边界，本轮未重开、不作零；混元继续按用户暂停。未使用 Catchup；未写报告、Books 或其他日期。

## 作者实际稿定点回读：C2R、Slow-Fast 与 llama.cpp #12722

仅限 04-04 Daily 的北京时间 2025-04-03 自然日。沿用首批正式回执、第二批准入和已核技术证据；本轮对照共享工作树上的 [日报 §3–4](../../04/README.md#3-候选与判断)、[作者证据](EVIDENCE.md)及 owner 实文，不代作者执行剩余来源或签日级。

- **C2R：原证据和仅报告处置支持通过；实际稿投影待补。** 当前 README §3 仍写待审阅／暂缓，§4 只有待核小结，EVIDENCE 无对应完成段。按 [v1 §§3.3–3.4、4.1–4.5、§6](https://arxiv.org/html/2504.01337v1#S4)定点补：原 top-k、随机名单与画像名单的同基座比较；路由改变后做 SFT，expert 合置和目的设备去重是另一层；Qwen-MoE EP=4 的 24.9% 是 A2A 占比乘冗余比例的估算，不是优化后实测墙钟；保 LLaMA-MoE GPQA 24.37→24.11 反侧及 SFT、打包/合并、热点开销。当前 Ch21 分模型路由和部署布局，Ch36 已分逐 expert 均衡与目的节点集合；不用一般共选重写章节，也不把本论文独有的固定硬名单称为已有完整覆盖。若按仅报告同步，不需要 Books POST。
- **Slow-Fast：原证据通过；实际投影有一处明确纠正，尚无 POST。** 当前 README §3 的「未压缩细节」应写为「已做 `2×2` 空间池化、未再作 fast 路径时间压缩的逐帧特征」，不是原始视频或像素；§4 和 EVIDENCE 尚无完成稿。[v1 §§3.1–3.3、4.2–4.4](https://arxiv.org/html/2504.01328v1#S4)支持同层并行：压缩总览随文本进 self-attention、只用文本 query 读 slow bank，门控融合读出，不是减少已做的 dense 读取。补 Table 3 五项均分（cross-only 49.5、双路直接采样 58.3、双路池化 60.7）及直接采样 MLVU 62.5 低于仅池化 64.5；Table 8 只算首个 LLM forward，不含视觉 encoder，不作端到端或 HBM/SLO。实读 [Ch23 Cross-attention fusion](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#cross-attention-fusion) 的「Cross-attention 的读取与视觉状态的改写」及其失败回退，与下肩「双向交互不等于往返对应」目前直接相接；未见 Slow-Fast 拟文或实段。若整合，先交同一 hybrid 层双读这一段的完整拟文与两肩；有实稿才签 POST。
- **llama.cpp #12722：实际日报、静态证据和仅报告通过；无须 Books POST。** 独立实取 [PR 合入时间线](https://github.com/ggml-org/llama.cpp/pull/12722)、[合入提交](https://github.com/ggml-org/llama.cpp/commit/92e3006bb69dfeb656ccf5c7c1c1efadb03c88c2)、[b5030 发布](https://github.com/ggml-org/llama.cpp/releases/tag/b5030)及[官方资产列表](https://github.com/ggml-org/llama.cpp/releases/expanded_assets/b5030)。原 HTML `datetime` 的创建 `04-02T15:29:20Z` 在北京 04-02；合入 `17:12:30Z`、发布 `18:23:08Z` 则为北京 04-03 01:12:30、02:23:08；公开 `git ls-remote` 回传 `refs/tags/b5030=92e3006bb69dfeb656ccf5c7c1c1efadb03c88c2`，发布体列 #12722，资产列 Ubuntu/Windows x64 Vulkan。合入和发布同一补丁，只计一个家族。实际 diff 的两个类型分支均扩大量化元数据缓存以覆盖该 shader 索引范围，和另一文件的浮点字面量后缀变化不是一回事。NaN 与修后性能是 PR 作者观察，未作独立运行或可比性能归因，不签所有 Vulkan 路径或二进制正确。`3+1+1=5` 因纠错深入是适当的；[Ch49 低比特表示与 Kernel](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#先定义低比特表示再讨论-kernel)现成地分格式、元数据与目标 kernel 验收，本补丁不新增通用规则。README §1／§5／§6 可由作者去掉此项待独立复核，不提前纳入 #12767。

当前可签收 #12722 与既有的 C2R、Slow-Fast 原件证据，不把后两项的占位当作者实际完成稿。余下来源与报告同步仍由作者处理；本回执不覆盖 03-14、其他窗口、整日验收或外部缺口关闭。

## Slow-Fast Ch23 完整拟文独立 PRE

**通过，只限 Dirac 在 [BOOKS_HANDOFF 送审正文](BOOKS_HANDOFF.md#送审正文) 的原样单段及来源标记。** 逐句读完从「压缩总览和细节读取不必分属不同层」至「或回到原视频做更密输入并重新验收」的完整拟稿，含末注及换行的该行 SHA-256 为 `0524b740a63686215cecad16ad47791a577997c9992c253f475357f11376f093`。实读 `MULTIMODAL-REPRESENTATION` [Ch23 Cross-attention fusion](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#cross-attention-fusion) 当前邻段：上肩「若不同样本需要不同细化深度」保留不同执行图、读／改分层与回退；其后只加送审单段，下肩「双向交互不等于往返对应」及其「模态间交换也可以发生在两路encoder的中间层」首段不动。新增是同一 hybrid 层的总览与较高时间分辨率旁路，并非跨层反复改写视觉 bank，也没为下一节的双向交互预作证明。

[精确 v1 §§3.1–3.3](https://arxiv.org/html/2504.01328v1#S3)逐项对应编码／投影／`2×2` 空间池化、slow 侧不再时间压缩、fast 侧时间采样或池化、同层仅文本 query 读另投影的 slow K/V、门控只合回文本。拟稿「再用」指另一路读取，不宣称必须先完成 self-attention 才生成 query；不是门先选帧或恢复原视频。[§§4.2–4.4 Tables 3、6、8](https://arxiv.org/html/2504.01328v1#S4)核 cross-only 平均反侧、直接采样双路的 MLVU 62.5 低于仅池化 64.5，以及 1,296 个主干视觉 token 下的首个 LLM forward 算量含跨注意力却不含视觉编码；没有把表算量换成投影/驻留/全链延迟或服务 SLO 的实测。旧共享自注意力与重新取更密输入的回退保留。两肩和局部差异均通过。

按用户已分配的独占范围，Dirac 可写 Ch23 此一段，不需要等本日其他候选；本条仅为 PRE，未签实际 POST 或整日。写后按原段、来源标记和两肩另验。

## 八项实际 §4 独立回读

本批只核北京时间 04-03 的八项现有稿 [README §4](../../04/README.md#4-证据与知识整合)、相应 §3 与 owner，不重启来源扫描。独立重取 [04-03 官方 CS 原榜](https://web.archive.org/web/20250403031332id_/https://arxiv.org/list/cs/new) HTTP 200、页头 Thursday, 3 April，定点核到 #31 `2504.01100`、#123 `2504.01328`、#128 `2504.01337`、#306 `2504.01738`、#379 `2504.01903`、#394 `2504.01928`、#399 `2504.01934`；均按公告日，不按提交日。Multi-SWE 用本窗公开发布事件，见下。

- **C2R：实际稿通过，Books 仅报告。** [精确 v1 §§3.2–3.4、§4 Tables 1–3、§6](https://arxiv.org/html/2504.01337v1#S4)的首选 expert 固定候选名单、换路由后 SFT 与合置后去重已分开。实际稿载 GPQA 24.37／24.15／24.11 的退步，24.9% 对应 profiler 基线 A2A 占比与通信冗余估计之积，不是实现后的服务计时。Ch21／36 的模型／布局分责及多发代价未被改写；名单是此文的局部选项而非已证净收益，不需 POST。
- **Slow-Fast：实际报告证据通过，Books PRE 已签，POST 不在本批。** [精确 v1 §§3.1–3.3、4.2–4.4](https://arxiv.org/html/2504.01328v1#S4)确认现稿已改为先空间池化，slow 侧不再时间压缩。对照的 56.1／49.5／58.3／60.7 是 Table 3 同一精简训练组五项均分，62.5／64.5 是分项反侧；Table 8 三档 19.64／19.80／19.88 是固定 1,296 个主干视觉 token 的首个 LLM forward，不含视觉 encoder，越过训练长度仍有遗漏。独立只通过现有证据投影以及上一节的原样拟段，不给出实稿 POST。
- **Multi-SWE-bench / Multi-SWE-RL：准入、实际稿及仅报告通过。** [Seed 04-03 官卡](https://seed.bytedance.com/en/public_papers/multi-swe-bench-a-multilingual-benchmark-for-issue-resolving)与 [官仓公告](https://github.com/multi-swe-bench/multi-swe-bench#news)明示当日开放评测／训练，七种语言、1,632／4,723 是发行方规模。重取 [评测固定树](https://huggingface.co/datasets/ByteDance-Seed/Multi-SWE-bench/tree/a99506089595a644a49d0c7738586c1e7fdc3b01)和 [RL 固定树](https://huggingface.co/datasets/ByteDance-Seed/Multi-SWE-RL/tree/532b1730f93f3161766f27c0e2898a8ac5153d1b)，定点只解析 `fmtlib/fmt` 的 ID、base SHA 和结果字段。41／11 行、两边 PR 编号交集 0；均有 base SHA 和三份非空测试结果对象，`f2p_tests` 都为空，非空 `p2p_tests` 为 21／3。字段存在、测试资格和可重跑性不能互代。未运行测试或解析补丁操作，不把窗前提交当可见时间，也不用后出论文补本窗得分。[Ch66 环境与失败分母](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#环境可运行接口实现和需求满足各有失败分母)已分职责，局部资产反例不改书。
- **STAR-1：准入、实际稿及仅报告通过，限安全评估。** [精确 v1 §4.2–4.3、Table 3／Fig. 4](https://arxiv.org/html/2504.01903v1#S4) 的四安全集均分，R1-Distill-Qwen-7B 含／去推理为 93.3／79.2，Qwen-7B-inst 为 93.8／97.5；消融会同时改变训练目标 token。图 4 的两模型良性补训均值，XSTest 非误拒 68.9%→78.1% 与安全均分 94.0%→90.3% 是不同评价，不合成通过率，不能由结果确定通用配方、等 token 因果或部署安全。Ch66 分看误拒和漏放的评价合同不变，未采用风险操作或样例。
- **Repetitions：准入、实际稿及仅报告通过。** [精确 v1 §§2、4–5／Fig. 3](https://arxiv.org/html/2504.01100v1#S5)先从自然贪心输出选持续循环，再用同一个循环构造 ICL 前缀；匹配循环内容不锁上文或语义。干预口径有一次重复即计入，ROUGE-L 另测与 greedy 循环的重叠；多圈前缀下 ICL 更易保持原串，不能推普适人群或注意力头因果。建议正文把「低 `p`」定位成 Fig. 3 所测前缀、`p<0.5`，不要当各前缀与任务通则。[Ch20 长程行为](../../../../../books/part-02-model/20-sampling.md#sampling-为什么会影响长程行为)已分反馈、多样性和正确性，不因此改惩罚默认。
- **Style over Substance：准入、实际稿及仅报告通过。** [精确 v1 §4 Tables 1–2、附录 C–D](https://arxiv.org/html/2504.01738v1#S4)的 Llama 3.2 3B MATH500 五个值 36.4／68.4／64.2／48.2／40.6 核对一致；错末答组尚保基本正确的过程，仅答组来自另一教师的 ST，而不是同一个 ST-HC 只删过程。18,242 等样本不等平均长度 2,521／2,101，也不等生成计算；Ministral 8B GPQA 错末答 29.9 低于仅答 30.0。只保答案过滤与轨迹内容不可互签的反侧，不给纯风格因果或推荐错误监督；Ch27 分布与覆盖边界不变。
- **Reversal Curse and Binding：准入、实际稿及仅报告通过。** [精确 v1 §§2–4、Table 1／Figs. 2–4](https://arxiv.org/html/2504.01928v1#S2) 为合成一对一关系，测试实体的一个方向见于训练、另一个方向留出。12 层 `|E_A|=100K` 的 0.960 是约 300 万步、在逆向测试分数上挑 checkpoint，不是未参与选择的证据；共享同一位置名 token 的实体数约 20 时部分深 JEPA 近零。61.1M／61.4M 是识别模块有效参数；三跳合成算术的参数内与上下文基线不等信息、训练或推理预算。Ch12 监督与关系保证不变，不从受控可解性推真实模型的唯一失败机制。
- **ILLUME+：准入、实际稿的支持命题及仅报告通过；需澄清解码分支。** [精确 v1 §§3.1–3.4、4.2–4.3](https://arxiv.org/html/2504.01934v1#S3)与 [原 ILLUME v1](https://arxiv.org/abs/2412.06673v1)的技术身份确有双路输入／语义后接像素码／额外解码差异。Table 6 同消融的 2.08→1.83、28.24→26.70、PSNR 21.86→21.68 与理解端 43.3→56.2、rFID/gFID 不变数值正确；Table 5 同列原稿 0.879 到 +版 0.872，不能普遍签编辑保真。§1 把 diffusion decoder 明列为可选，Table 3 也分 Token Decoding 与 Diffusion Decoding；建议 §3 将「再由独立扩散解码」改为「可选用独立扩散解码」，§4 明标另付去噪与超分只属这个分支，普通 token decode 仍在。[Ch24 独立输出 Decoder](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#output-decoder-是独立的版本化-generation-artifact)已分身份与全费，不再追加泛论。

本批八项的证据及受限处置可收，两个口径提醒交作者；Slow-Fast 唯一 Books 实稿须另作 POST。未核普通剩余项或不在委托内的具名排除，未签整日。

## Slow-Fast Ch23 实稿独立 POST

**通过（POST 1/1，仅此段）。** Harvey 独立回读 [Ch23 实际工作树](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 第 1609 行。`cmp` 确认整段与 [BOOKS_HANDOFF](BOOKS_HANDOFF.md) 的获准拟文逐字一致，含末尾换行的 SHA256 为 `0524b740a63686215cecad16ad47791a577997c9992c253f475357f11376f093`；来源标记 `SF-2025-ARXIV-2504-01328` 在全章仅出现一次。

- **邻接与写入范围：** 上接固定预算、共享自注意力及原视觉路径的回退段；下接「双向交互不等于往返对应」标题及两路 encoder 的段落。两侧未改；在检验流中去掉实段和随后的空行，整章 SHA256 与交接记录写前值 `0e79ee74ce61f394385acc25dfc57aa554926a8a6c9d34275a72609f82615acb` 一致。Ch23 的 `git diff --check` 通过。
- **证据边界：** 实稿保持 [精确 v1 §3](https://arxiv.org/html/2504.01328v1#S3) 的逐帧空间池化、同层文本 query 独立读 K/V、读后才门控，不写成选帧或恢复已丢信息。[§4 Tables 3、8](https://arxiv.org/html/2504.01328v1#S4) 的精简训练反侧和相同主干视觉 token 下首个 LLM forward 算量口径均保留；未把它扩大为含视觉编码的全链路延迟、K/V 驻留或 serving SLO。原固定预算和更密重读回退均在。

此狭位验收完成，协调方可释放 Ch23 给 03/15；请 Dirac 同步 04-04 作者状态。本回执不验 03/15 内容，不签 04-04 整日。

## 两处纠正及新增四项独立验收

Harvey（非 04-04 日报作者）回读 [README §3–4](../../04/README.md#3-候选与判断) 实际工作树。沿用此前 13 项已核证据及唯一实写的独立 POST，不重开旧正文。两处纠正均已落实：Repetitions §4 限定 [v1 Fig. 3](https://arxiv.org/html/2504.01100v1#S5) 所测前缀的 `p<0.5`，分开一次复现的事件比例和 ROUGE-L 的串重合度；ILLUME+ §3 标「可选」，§4 按 [v1 §1、Table 3](https://arxiv.org/html/2504.01934v1#S4) 将普通 token decoding 与另付去噪及超分的扩散分支分开，不把额外解码开销并入 3B 主干。

重取同页头的 [04-03 02:56:32Z 官方 CS 原样响应](https://web.archive.org/web/20250403025632id_/https://arxiv.org/list/cs/new)，2,171,210 bytes，SHA-256 `a42f2be95a1375f6eafd0e06753ad4983e9197e478d56a10b48002289e141ab1`，和原回执使用的快照内容一致。只结构化数三段并确证下列位置和版本：#155、#164、#370、#403 都是北京 04-03 的 New；提交时间不是公告时间。四项均为 `2+2+2=6` 标准审阅，核支持、对照、成本及反侧，不开附件或重跑其系统。

- **#155 WebJudge：准入、证据、仅报告通过。** [v1 §§3.2、4、5、6 / Tables 1–3](https://arxiv.org/html/2504.01382v1#S4)：136 站、300 任务，实读起始 URL 和人标冲突由第三人裁决。Judge 筛轨迹截图、结合动作判任务，不取最后自述；Table 3 的 84.4% 是五种 Agent 对人平均一致率，而 Table 2 的 Browser Use 30.0%／40.1%、Operator 61.3%／71.8% 是同轨迹人工／机器成功率。三次预测标准差不是任务重跑。截图筛选、上下文与人审不能免账。原文 §5.1 点名提示不使用 Google Search，不是禁所有外搜的硬约束；作者同步时可把「不使用外部搜索」收窄为「提示不使用 Google Search」，不影响这个同轨迹判分对照。[Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#trajectory-judge-必须区分叙述动作与完成证据) 已分叙述、执行记录和完成证据，不因单一测量器局部偏差改书。
- **#164 ToolACE-R：准入、证据、仅报告通过。** [v1 §§3.2–3.3、4.1–4.4 / Algorithm 1、Table 3、Fig. 3](https://arxiv.org/html/2504.01400v1#S3)：旧 ToolACE 是训练数据来源，不是同一改写机制；首个可能错误的 assistant turn 有 loss mask，推理用上轮提案并以相邻输出相等或上限停，无外部调用结果。Table 3 为递进消融 86.49→86.00→84.18→85.04，最后一跳不能当独立选样收益；Fig. 3 的 2.4 是 BFCL 平均迭代数，固定末次可能抖动，不是实测时延。选样生成、微调与追加推理均有成本；本实验只支持提案评估，不作下游完成证明。[Ch80](../../../../../books/part-07-agent/80-reflection.md#继续反思是否值得信息增益与干预净值) 已分文本稳定、证据增量和迭代上限，不改停止规则。
- **#370 CoRAG：准入、证据、仅报告通过。** [精确 v1 §§2、3.1–3.4 / Tables 1–2](https://arxiv.org/html/2504.01883v1#S3)：8 个同质 CRAB 客户端，以共享训练 passage store 和 FedAvg 为两件事；CRAB 测试库本地且与训练片段不重叠，不意味着客户端间无重叠、框架强制隔离或能保护隐私。64-shot REL 的 28.088／33.011 是 Local／CoRAG，REL-1 的 30.944 对 IRR 30.444 仅 +0.500；Local 消融 29.111／25.778／32.667 显示不同语料组反侧。CoRAG 10 轮每轮 64 epochs 与 Local 1,000 steps 不等量，§3.2 在测试轮次选最高客户端均分，故不作净因果。原 [arXiv Comments](https://arxiv.org/abs/2504.01883v1) 的「NAACL 2024」与[同题同作者 ACL 正式卷](https://aclanthology.org/2025.naacl-short.23/)冲突；[主办方](https://2025.naacl.org/)记 2025-04-29 论文集上线，仅采用已证 04-03 官榜事件，不称全球首公开。[Ch76](../../../../../books/part-07-agent/76-rag.md#把反馈留在训练侧也必须绑定线上检索消费者) 不从训练局部得分升级线上库权限，保建库、汇总和本地回归费用，不改书。
- **#403 WoTE：准入、证据、仅报告通过。** [v1 §§3.2–3.3、4.1–4.4 / Tables 2–6](https://arxiv.org/html/2504.01941v1#S3)：候选动作条件下递推 BEV，奖励头消费当前／预测状态给候选评分，不是实际执行。20-epoch NAVSIM 消融的 PDMS 81.0／83.2／85.6 区分无评分、只看现在和加预测状态；Table 6 的 64／256 候选同时改训练和测试，L20 17.2／18.7 ms 不能隔离纯推理增量。另一闭环 CARLA Table 2 的成功率 30.00／31.36、驾驶分 59.90／61.71 不作同项或实路保证；预制模拟标签、预测、评分和整链回归均付费。[Ch25](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#从平均预测误差到分层的-rollout-admission) 已明确想象给提案、不授执行权，本对照不足以改验收规则。

## 具名排除与分层抽查

- **#101 PORAG/ATLAS 排除通过。** [v1 §2.1–2.2、§3.4.1 / Tables 1、4–7](https://arxiv.org/html/2504.01281v1#S2)：PORAG 曾训练 QLoRA 与奖励头，ATLAS 是另一个推理时 gate；原文有 RAG+ATLAS 和组合下的单层、固定触发、无过滤臂，但未匹配触发频率、额外检索与生成预算。Table 7 的 `0.8/0.5` 对 `0.9/0.5`，Joint F1 为 71.32／67.84，Joint EM 为 45.29／55.26，排序反向。该局部信号未改 Ch76 的动态检索采用边界，不用组合或 CRITIC 成绩替独立门控记账；只在有固定底座、同检索预算及独立门控净收益时重开。
- **#352 Code Red 排除通过，仅验测量。** [v1 §§3.2–3.3、4.4–4.6、6.9.3](https://arxiv.org/html/2504.01850v1#S4) 刻意去掉模糊/双用途请求，三人对 1,000 条复标的 `α=0.95` 不是自动判分正确率，短警告和无害回答/拒绝会互混。原文明确承认文本标签不区分是否能够运行；无同口径良性人口可量误拒，不当安全结果或模型排名。未取操作性内容或复现包；只在有良性配对和独立结果验证的安全汇总时重开。
- **#92 HRI Plan-and-Act 排除通过。** [v1 §IV–V / Tables III、V](https://arxiv.org/html/2504.01252v1#S4) 是四个模拟 engage 场景各十次，有／无当前动作描述合计 36/40 对 14/40；person-robot 两组皆 10/10，不是所有场景都受益。没与接收同一状态的其它控制器比较，也没有真实执行安全证据；仅是观察、动作状态与计划分工的应用。与 [03-14 另一组 Plan-and-Act](https://arxiv.org/abs/2503.09572v1) 不同家族，不改该日期或章节。
- **#642 TS-RAG 修订排除通过。** 独立取得 [v1](https://arxiv.org/html/2503.07649v1)、[v2](https://arxiv.org/html/2503.07649v2)，HTTP 200，191,426／192,199 bytes；规范 `<article>` 的段、标题、表行、图注文本后为 162／163 块，59 项公式的文本序列同 SHA-256。唯一成组正文差异是 §2.2 一段拆为两段并补 TimeRAG/RATD/RAF，多出对应一条参考文献；未见方法、表格或主要结论变。04-01 21:23:59Z 是提交，04-03 原榜列 Replacement。未逐图或核代码二进制；仅在有指向方法、对照、许可或可用性的具名版本差异时重开。#529 MagicDec 沿用原独立差分排除。
- **普通抽样：5 条技术范围／贡献排除，另做 3 条跨源同族去重。** 原两条保留：arXiv New #3 是对象几何压缩，不是模型量化；#208 是 next-item 兴趣迁移，不是可迁移的长期记忆或模型恢复。此轮新增定点：[New #344 LRAGE](https://arxiv.org/abs/2504.01840v1) 的多语五轴 GUI/CLI 对照只在法律数据，没给新通用评估协议；[Cross #430](https://arxiv.org/abs/2504.01275v1) 从物理像素做传感器内运动预测，不是基础模型的状态/执行接口；[Google Research 04-03 科学解题评测](https://research.google/blog/2025/04/) 限定科学专项，ROADMAP 暂缓。跨源按身份去重：OpenAI PaperBench（原回执）、DeepMind #351 技术安全报告（[04-02 官文直接链接同名原稿](https://deepmind.google/blog/taking-a-responsible-path-to-agi/)）、Seed [ViCaS 04-03 稿卡](https://seed.bytedance.com/en/public_papers/vicas-a-dataset-for-combining-holistic-and-pixel-level-video-understanding-using-captions-with-grounded-segmentation)同 [2024 原 v1](https://arxiv.org/abs/2412.09754v1) 的作者和密集掩码标题/机制；[v3](https://arxiv.org/abs/2412.09754v3) 的 04-03 14:52Z 提交晚于当窗原榜快照，不倒填成其公开证据。FAIR MTA 另按机构边界排重。抽样覆盖 New/Cross、机构博客与稿卡，未发现共同错误；其余普通排除及未读 732 榜项不作逐条复核，不将原榜变候选队列。

## 机构边界与日级最终独立回执

- **实读与合用。** 独立解析 [OpenAI News RSS](https://openai.com/news/rss.xml) 872,506 bytes（本次 SHA-256 `1cea44548496a4f893b728c3dde861fb7711ea79cbb518cea5e11c264cc0969c`，与作者文件的哈希不同；同为 1,434 个 `channel/item`，按 `pubDate` 转北京时间仍为 04-03 零条），另实取 [OpenAI Research Index 04-06 原样回放](https://web.archive.org/web/20250406192431id_/https://openai.com/research/index/) HTTP 200，解压 245,257 bytes，SHA-256 `4f8735c52cf436c6b1858d061986ab96177a151de6e7df37a9178ffd3686f923`；研究卡最晚为 04-02 PaperBench，再到 03-25 图像发布与 system-card addendum，所见切片无 04-03 卡。不能从这些目录推全机构无发布。实读 [FAIR 当前 p9](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=9) 的 04-04 MTA／03-30 Through-The-Mask，MTA 同前日报已归的 arXiv 核心；不认证历史未列项。[Qwen p3](https://qwenlm.github.io/blog/page/3/) 的 03-28 QVQ-Max 和 [p2](https://qwenlm.github.io/blog/page/2/) 的 04-29 Qwen3 跨窗；[DeepSeek API 日志](https://api-docs.deepseek.com/updates/)只签 03-24／05-28 之间的 API 切片。重取 Seed 年份 API 两页并复算北京日：04-02 ID 833、04-03 IDs 205/251 同 `1743609600000`、04-10 ID 208；Multi-SWE 沿用具名开放与固定树复核。MiMo 仅该研究线不适用；llama.cpp #12722 仅触发补丁与 b5030 承载，不外推整库历史。
- **本窗终态保留，不算来源通过。** Anthropic Research/News/Engineering 的四个原样回放及 Google Research Pubs 的一个原样回放，沿用作者 [SOURCES 近窗停点](SOURCES.md#官方切片与具名事件) 的 HTTP 429，未重试。实见 [Anthropic 教育官文](https://www.anthropic.com/news/introducing-claude-for-education) 标 04-02；Google Blog 和 DeepMind 具名安全报告可用，不替受阻 Pubs。两者只在有近窗可读原目录或具名同窗官文时重开其对应项。Moonshot [平台日志](https://platform.kimi.com/blog/posts/changelog) 跨 02-17／04-07，Kimi-VL 的 04-09 资产与 04-10 稿不替旧目录；Z.ai [GLM-4 官仓](https://github.com/zai-org/GLM-4#news)只支持 04-14 的 32B 窗外；ERNIE 具名 03-16／04-25 官文均不在窗；MiniMax [04-02 Speech-02](https://www.minimax.io/news/speech-02-series) 与重定向到 2026 的 Agent 页面不代表 2025 旧目录。四者分别只在有对应近窗原始技术清单或同窗可定日官文时定点重开。FAIR 未列旧档仅在有可读近窗官方清单或具名原件时复开；混元等用户明确解除暂停，不查、不用替代源。以上各项不作正面证据，不入 Books，不支撑无遗漏、性能或安全保证；未用 Catchup。

复核者：Harvey（协调 Codex，非本日报作者；Dirac 为作者）。

结论：通过（2025-04-04 Daily 日级语义验收，仅北京时间 2025-04-03）。复用原 13 项、补签四项和两个纠正，17/17 采用家族均完成证据与逐项 Books 处置：11 标准、6 深入；2 已有覆盖、14 仅报告、1 实际整合（Ch23 Slow-Fast，已独立 PRE 和 POST 1/1）。实际来源范围、具名排除与有界分层抽查已核；来源表的 7 已检查／7 受阻／1 不适用可信于各行限定，不是无遗漏声明。除外部保留项，未见仍可执行的实质研究、复核或 Books 待办。

可由 Dirac 投影：将报告状态与 §6 同步为日级通过，使用上述 17/17 与 Books 分项，删除 §5 两项已关闭的可执行待办，将外部限制留为本窗终态保留项并保留重开条件。独立方未写日报、Books、State 或其他日期。签前实际运行 V3，1 份通过；该结果只校验投影前的接口一致性，投影后须由作者再跑，不代替本语义签收。
