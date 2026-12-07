# 2025-04-11 独立复核

## 04-11 整日非作者签收

复核者：主线程 Codex（非日报作者）。

结论：通过

- 时窗北京 04-10，取 arXiv 实际公告，不取版提交。复算同一原榜 2,005,945 字节、SHA `fa689b13…`，367 New / 47 Cross / 265 Replacement；从实际关键词和 Subjects 分层、及具名三项版本差额到停点，未将宽榜变为每项证据队列。复用五项排除样本及两次首批表文修正；普通摘要不许外推质量、模型能力或现框架。
- 读 [04-07 23:10:33Z](https://web.archive.org/web/20250407231033id_/https://www.anthropic.com/engineering) 与 [04-25 15:15:10Z](https://web.archive.org/web/20250425151510id_/https://www.anthropic.com/engineering) 的名为 Engineering 的实际 HTML（250,792 B／247,933 B），正文工程列表及 `publishedOn` 从 Think Tool（03-20）跨到 Claude Code Best Practices（04-18），无 04-10 工程主列表卡；不以这两个有限目录推没有被下架或未列文章。Research 与 News 用另两份实档，后者 Max Plan 只证订阅款。独立核 Google Research 2025 年字段不是逐稿日、Meta DIGIT 是旧实件、Seed ID 208 及 Kimi 公开模型正文在窗内，OpenAI BrowseComp 限当日原件，A2A 当日集成不是新协议。其它确有历史目录不足的机构只在有日期原件到达时定点开；混元仍停。
- 实际候选 14 条、逐项相同标题链接，重要修订 #482 不重复评分；三项真整合、十项已有覆盖、一项仅报告。独立实读三处写后正文与两肩，通过 Ch54／Ch36／Ch25；没有因本日报再写其他章节。未复现实验，不采用未经支持的性能或安全结论。外部保留不支持证据、Books 或覆盖无遗漏。

## Ch25 实际写后复核

复核者：主线程 Codex（非作者）。**通过**。实际 Ch25 第 2305 行 family 标记唯一，增段与下列核准引文逐字相同（SHA-256 `c5334a406278749cff4f548388e497b1dfeb9f0995530c13d49f60b49841b1fd`）。移除该段和新增空行后全文 SHA 精确恢复 `4a1b883268c8e44ad7b16a3035c9e392ce0f199517a4d3bd3f1ffc5150e94307`，现行 SHA `866015939324b05e54d1d6b4113afc1aab62071cbdfe816fe113e87da06a2d0b`。顺读两肩：抽样转移不代实际任务，继而分别测任务需求窗和模型可用窗，下一段定位窗口内的事件误差；没有由模拟上一窗批准真实执行或把 TQC 范围写成全局下界。可投影整合，释放窄位；尚不代整日。

## 补检五项正式证据和 Ch25 写前复核

复核者：主线程 Codex（非作者）。独立校准后的五项实际精确 v1 和相应 Books 现文通过，限以下结论：

- #79 [§§3–4](https://arxiv.org/html/2504.06438v1#S3) 的双阶段逻辑形式处理并不改变基础三元组证据；Table 1 原问加 RAG 与逻辑重写方向不同，且 F1/accuracy 可反向；Table 2 只核 Yes/No，对照自身不总胜。现 Ch76 已将查询前提、相关性和事实验收分开，已有覆盖。
- #130 [§3/Tables 1–3](https://arxiv.org/html/2504.06560v1#S3) 给语义题/坐标题两分母；普通与 1M 最大输入版本排序反转不把长度标签当能力。对训练比较保公开裁切/合成与题型分组，近似同数未经解释不推统一效果。Ch66 已有结构/格式验收，已有覆盖。
- #190 [§4/Tables 1–2](https://arxiv.org/html/2504.06672v1#S4)：RagInit 改采样初态、RagMe 再学参考的 residual 条件；共同 50-step DDIM, CFG 7.5 的局部对比，参考筛选和模型训练仍付费。动态程度 .367→.692 同主体一致度 .962→.911 共存；不外推动力学。Ch24 两种注入路径已有覆盖。
- #360 [§6/App. E](https://arxiv.org/html/2504.07087v1#S6) 的同 edge-list 伪名在 Claude .460→.504、Gemini .406→.358，不能由匿名化必然提高能力；token 表依赖具体格式和提示，目标是给定图的消费，不评召回。Ch66 已有分层，已有覆盖。
- #365 [§§3.4–3.6/Table 7/Appendices B–D](https://arxiv.org/html/2504.07095v1#S3) 独立确认参考环境改变 time limit 保固定 TQC 工作点，单算法需求是作者估计上界，绝非跨算法最短时间；`Achieved` 和预测误差阈值另一套 appendix 读数不能拼一值，表中 30/30 与 60/500、60/800 仅报告。物理积分步、control-step、访问分布和真实策略回报分开；有限阶段 few-shot 和在线重训均不证明真机可靠。

**Ch25 写前核准。** 当前 owner `MULTIMODAL-WORLD-MODELS`。已比实际「转移准确率不等于规划可用性」的前后段、「Repair Metric」及「Imagined Rollout」相邻段：现有分别谈真实回报、固定 horizon 修复、误差失真与反馈回退，未将参考任务的需求窗与模型可达窗作为两轴独立诊断。准许只在「穷举证书不会扩展」段之后、事件邻域诊断段之前，用以下确定一段（含追踪标记），不移动左右段。写前 SHA `4a1b883268c8e44ad7b16a3035c9e392ce0f199517a4d3bd3f1ffc5150e94307`；若其他应用改书，只判授权局部，需实写和 POST 后才能标整合。

> 低预测误差还不能回答「能稳定预测的范围，是否足以完成这项任务」。有可信参考环境时，可以固定任务、优化器和回报验收标准，只改变 episode 时限，找出该优化器在哪个窗口能达到参考目标；再用可比较的动作时钟和重置条件，单独测学习模型在声明误差内可以推进多远。[受限 dm_control 实验](https://arxiv.org/html/2504.07095v1#S3)表明两条窗口会失配，且换优化器可改变需求，换策略访问分布可改变模型有效范围。窗口重叠也不证明训练能成功，误差诊断用的参考阈值不能偷换成控制验收。参考扫描和两侧回归都有成本；时间单位、分布或模型质量不能对齐时，仍保更短的想象窗口和真实反馈。<!-- source-family:SF-2025-ARXIV-2504-07095 -->

未签整日，也不采速度、真机效果或普适算法最小窗。

## 补检五项准入与三项代表排除

复核者：主线程 Codex（非作者）。实际复算 04-10 公告的原榜题名、精确 v1、New 367/Cross 47/Replacement 265；本批仅准入，后续作者仍须交正式证据和 Books 比较。

| 线索 | 独立判断 |
| --- | --- |
| #79 Premise Verification | 1+2+2=5，标准。Table 1 的直接原问 F1 59.70、原问加 RAG 48.78；另有逻辑式改写和输入组合。可核点是用独立前提判断消除检索信号反侧，不是结构化 RAG 保证真实。 |
| #130 NeedleInATable | 2+2+2=6，标准。Table 1 保按位置/语义找答案、三种表拓扑与 Markdown/HTML；须绑定任务组和格式，测试长度不等输入质量或部署。 |
| #190 RAGME | 2+2+2=6，标准。Table 2 动态程度可升但主体一致性约 .962→.911（ZeroScope→RAGME），核对视频检索和模型相互改变，不外推完全相同的运动复现。 |
| #360 KG-LLM-Bench | 1+2+2=5，标准。App A5 同 edge list 的 Claude pseudo 行总体提升而 Gemini pseudo 行退；匿名化、格式与不同 tokenizer 的 token 账不可混合为单一格式规律。 |
| #365 Neural Motion Simulator | 2+2+2=6，标准。Table 7 Reacher 30 达，Cheetah 60 未及 500、Acrobot 60 未及 800；隔离预测窗口与优化任务，不外推现实控制或整体世界状态。 |

排除样本：#250 是 ARM 读取微架构计时，不把 throughput 词当作已证 LLM workload；#438 FuseMoE 两版同节/表/图，§4.2 新链接未给当窗固定机制差额；#478 Survey 检查系统段和两张横表，加入 OLMoE、DeepSeek-V3 记录不变成新对照。API 限流不换路，不由排除推出全源覆盖。

## 首批准入

复核人：主线程 Codex，未撰写本日报；窗口仅北京 2025-04-10。阶段通过仅适用下列项目，未签证据、Books、来源覆盖或整日。

独立实取 [03:51:22Z 官榜重放](https://web.archive.org/web/20250410035122id_/https://arxiv.org/list/cs/new)：HTTP 200、2,005,945 bytes、SHA-256 `fa689b13331b5967fce7cb891768e35144f54061c8123382b874df14c173623b`。以正文日头 Thursday, 10 April 2025 和 New #1/#28/#65/#68/#153/#330/#359 的 arXiv 身份校验范围；不是逐项扫 679 个原榜条目。对以下 5 项精确 v1、2 项作者发布、2 项代表排除实核题摘和决定准入的结构。

| 项目 | 独立准入及正式审阅要问的问题 |
| --- | --- |
| New #28 [Async KV prefetch v1](https://arxiv.org/html/2504.06319v1) | 通过，3+2+2=7。Algorithm 1 的例子在当前 K block 已进入寄存器后、其 QK 计算期间取下一块进 L2，不是 GPU 加容量。§Prefetch Benefit 明示超过 L2 可相互逐出；Table 3 是 H20、batch 64、output 4K、XFormers kernel 对照，不是 FA3 E2E。正式审阅分别核各基线、batch 和输入长度，以及用户级 SLO 未被测的边界。 |
| New #65 [AR/Diffusion v1](https://arxiv.org/html/2504.06416v1) | 通过，3+2+2=7。§3 的位置级 noising 把 AR 和离散扩散作为特定日程；§3.3 与附录 B.4 将 active 状态和可缓存 settled 状态分开。支持修改的部分不能无条件继承旧 KV；区分混合噪声、mask 约束和自适应采样三种设计的实际贡献与各自对照。 |
| New #68 [SPIRe v1](https://arxiv.org/html/2504.06419v1) | 通过，3+2+2=7。§2/§4 确实用生成 token 数与估计的 draft/verify 时间比较；§4.1 还显示比 MagicDec 接受长度更低但 proxy 更快，正是接受率不能单独定案的对照。§4.2 对稀疏 KV 消融沿用接受长度，§4.3 对 70B 外推也沿用，均不是实测部署；拆清模型假设、实际测量以及 target 切换/训练费用。 |
| New #153 [SVIP v1](https://arxiv.org/html/2504.06606v1#S3) | 通过，2+2+2=6。§3.2–3.4 将可执行中间状态变成 relevance、logic 和 attribute 分轴标签，后者由另一个感知模型交叉校验，并非都由程序严格证明；还需 MLLM 语言转换。正式审阅核同候选预算、错误标签与步骤切分，以及工具不可表达的任务。 |
| New #359 [Sober Look v1](https://arxiv.org/html/2504.07086v1) | 通过，3+2+2=7。§3.2/4.3 对固定 checkpoint 的解码种子变化和标准化重评并非同一实验；30/40 题的一个错误就影响约 3.33/2.5 点，不能从一组参数固定推出所有研究的方差。Table 3 的配对仍有起点、模板、长度等限定，且 Qwen base 组有 RL 获益的反例；不可采“RL 无效”的全称表述。 |
| [OpenAI BrowseComp 当日原页](https://openai.com/index/browsecomp/) | 通过，2+2+2=6。原页标 04-10，正文另有原作者 PDF 和 1,266 单短答口径，与报告记入同一天。用于区分找证据和判简答所需工作，正式审阅核人审切片、样本 selection 与搜索预算，且原页说明 Deep Research 训练有同型数据，不把结果当模型架构或工具单变量。 |
| [Seed-Thinking 当日官卡](https://seed.bytedance.com/en/public_papers/seed-thinking-v1-5-advancing-superb-reasoning-models-with-reinforcement-learning) | 通过进入深审，3+2+2=7 为待核技术命题，不以榜分代替实质训练差额。官卡明确标 2025-04-10，独立实取 [`a3f31f2` 初稿](https://raw.githubusercontent.com/ByteDance-Seed/Seed-Thinking-v1.5/a3f31f233fce2db3ee3aa43c20fd455264c17ad7/seed-thinking-v1.5.pdf) HTTP 200、1,831,245 B、SHA-256 `b57986e3aca9e5759d731fbacd2a0ccedc7a743acd18321347969b53676d9080`。日期取官卡，不将 Git 时戳当首公开时钟，不从 04-14 Blog 或后改稿倒填设计。按初稿核长输出后处理、MoE active 参数与对照同条件程度。 |

代表排除两项：New #1 [FAIR 数据框架](https://arxiv.org/abs/2504.06268v1)全题摘比较 13 个开放科学数据规范实现，不是 Meta FAIR，也未增加本项目的 AI data pipeline 机制；New #330 [运输法规 RAG](https://arxiv.org/abs/2504.07022v1)全题摘为 40 份左右领域文件、100 个定制问题上的系统应用对照，没有区分通用检索机制或实证新失效边界。后者不据领域标签排除其他 RAG 项。此前 Kimi-VL 仍是归属待核，不作窗口判断。

**流程纠偏：** 本次用户要求按标准流程补日报，未授权只报告。正文开头及候选 Books 字段须纳入 Books，在独立证据后才能判处置；不以开稿字段缩小授权。

## Kimi-VL 追加准入

复核人：主线程 Codex（非作者）；只签准入。独立取实际[技术稿仓页面重放](https://web.archive.org/web/20250409182406id_/https://github.com/MoonshotAI/Kimi-VL/blob/main/Kimi-VL.pdf)及[仓根同期记录](SOURCES.md#kimi-vl-公开日期与固定首稿)，实页 `currentOid=e4df4e7cff586fe7a4eccdecff477f950fb3b3e0`。两个返回原件的 SHA-256 分别为 `cf359e33aa733fc239cf78ce08b347a90f6517d618f215c06fd965af16d305fe`（207,096 B）和 `30da14647a2fb7bbddf204abf45f2852ab3302f129b367ec1b54a554d7453115`（293,612 B）。此为北京时间 04-10 在可访问仓内已公开的依据，不视为准确发布时间；不以翌日 arXiv 上榜或 Git 提交倒填。

实读[同一提交的 23 页 PDF](https://raw.githubusercontent.com/MoonshotAI/Kimi-VL/e4df4e7cff586fe7a4eccdecff477f950fb3b3e0/Kimi-VL.pdf)完整题摘及 pp. 3–4 §2.1、Figs. 3–4；文件 SHA-256 `bfdb8098c43f4d90dcd02d318743d3a4d9d057857f6f09fd2358df1ae11a1c69`。通过 2+2+2=6。原图分辨率在视觉端保留到编码阶段：SigLIP 原位置向量插值并加二维 RoPE，继承 NaViT 的变长 patch packing；之后 2×2 空间降采样、通道扩张，再经两层 MLP 投入 MoE decoder。保留原图几何与降低语言端 token 开支是不同位置的选择，不称其首创 packing，也不把 2.8B active 语言参数视作全 VLM 参数、算力或延迟。正式审阅仍须确认编码成本、视觉与语言 token 分账、作者实际分辨率与非同配置对照，勿将 128K 上限当相同任务的有效上下文。

## 首批七项正式证据与 Books 决定

复核人：主线程 Codex（非作者）。读实际日报 §4、作者长证据与下列精确原件；通过七项正式证据，以下单列实际 Books 剩余动作。本回执不签还未写入的 Books、不签整日。

| 原件、证据边界与校正 | Books 非作者判断 |
| --- | --- |
| [Async KV prefetch v1 §§3–4、Table 3、Fig. 3](https://arxiv.org/html/2504.06319v1#Sx4.T3)：核 H20/FP16/K 块时间，Qwen2.5-7B 表中 XFormers 对照 232.03→107.71 µs 与 load hit 55.90→82.66%；原文紧随段落列模型顺序与表的 Qwen 7B/14B 顺序不一致，按具名表列，不拼段落。Fig. 3 对 FA3 的反退属模型吞吐，不并入单内核。L2 被其他块逐出、没有可重叠读取时不保证收益；非服务尾延迟。 | Ch54 目前明确了共享 L2、通用容量/字节/争用，但「当前块计算期间预取下一块、预取到消费之间可能逐出」在该段未找到直接交易。保单段窄整合方向，作者提交具体插入位/原段哈希/最小正文后才做 PRE。 |
| [AR/Diffusion v1 §§3.3–3.4、B.4、Tables 1/11](https://arxiv.org/html/2504.06416v1#S3.SS3)：核独立位置时钟与采样改写不是同一变量，settled 要 token 固定且 mask 不读 active；ACS 所谓 unmasked 的可改性不能套给 settled。8 样本/A100 80GB/同去噪步的 79 s 无 cache 对 38 s 有 cache 不等 AR 性能或同质量。 | `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 Cache、rollback 与 exactness](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cacherollback-与-exactness) 现段写 timestep/mask/版本，加邻段 Bifocal 明示前缀固定且限制右侧可见性，后文又明示「已填 token 不等于其 K/V 永久不变」；逐位置噪声同章已有。**已有覆盖**；本离散 schedule 与 79/38 s 留日报，不再用两句话重复。 |
| [SPIRe v1 §§2–5、Table 1、Figs. 4–6](https://arxiv.org/html/2504.06419v1#S4.T1)：512 上 3.401/3.891 是每轮推进含 target token；2.78×/2.05× 来自相对 AR 的 modeled throughput，非服务实测。70B 推广固定该推进重新估时间，cache 稀疏收益亦有固定推进假设。不同 draft 训练和位置编码条件不得配平为硬件一致。 | **已有覆盖**：Ch48 同节明确区分 target 只读条件、每轮推进与 draft/verify 总价、回退；实验预算反例不另写。 |
| [SVIP v1 §§3.2–3.4、5.4–5.5 Tables 4–5](https://arxiv.org/html/2504.06606v1#S5.SS4)：代码执行成功是 relevance 代理，逻辑测试与独立感知模型检查属性不是等强证据，事件还有转写噪声。70.7 对 61.8 的去程序配置同时改变分解/标签；MathVista 67.7→70.5 比两种 RM 消费方式，不是直接回答或相同总费用。 | **仅报告**：Ch31 已分开步骤反馈、偏好代理与独立核验，本案例的具体合成接口及替换项不能提升外部验证资格。 |
| [Sober Look v1 §§3.2–3.4、4.3 Table 3](https://arxiv.org/html/2504.07086v1#S4.SS3)：硬件集群五组不是孤立变量；两评测框架对照才约束同硬件、seed 等。Table 3 不同数学基底与方法分别配置，不称同生成预算；Oat-Zero Math500 51.7±5.5→73.5±1.7 是实际反例，不能接受「RL 无效」的全称读法。 | **已有覆盖**：Ch66 的 evaluator 合同、冻结/重生成、按配对与 seed 记录已有；保条件反例、不制定通用种子数。 |
| [BrowseComp 初稿 §§2–4、Tables 2–3](https://cdn.openai.com/pdf/5e10f4ab-d6f7-442e-9508-59515c65e35d/browsecomp.pdf)：1,266 题、1,255 有人工尝试，367 找到，317/367 和参考吻合；0.6/1.9/9.9/51.5 的模型、浏览与训练状态不齐。64 次搜索、置信选择与单次加算力是不同试验，不同分数不能替搜索成本。 | **已有覆盖**：Ch66 短可核 gold、搜索证据与筛题后人口的分责已明确，并非开放任务覆盖。 |
| [Seed-Thinking 固定初稿 §§5.2–6](https://raw.githubusercontent.com/ByteDance-Seed/Seed-Thinking-v1.5/a3f31f233fce2db3ee3aa43c20fd455264c17ad7/seed-thinking-v1.5.pdf)：核原文字 `α` 明定为最新版本 on-policy 完成份额、旧快照轨迹可由独立资源继续。未披露足够细节确认每段概率追踪、版本之间无缝 KV 或 off-policy 校正，也不足以把迭代加速归 α；20B active 不是同 compute，SimpleQA 12.9/30.1 是明确反侧。 | Ch32 已有 GAE 差额；Ch36 现分池、长度尾部搬迁和 policy identity，没将「最新策略完成份额」本身用作过同步点的控制量。仅对此保窄整合方向；作者先协调权属、交实际插入文/双肩与旧 hash 后再 PRE。严禁补成每步严格准时、旧样本自动合规或必然提高 SLO。 |
## Ch54 和 Ch36 两处窄写前复核

复核者：主线程 Codex（非作者）。只批准以下受限书稿落点，不签实际写后、来源或整日。在所在范围现无已知位置冲突；不得改变旧两肩或替换已有浅层/训练原路线。

- **Ch54，PRE 通过。** 读[实际容量／带宽小节](../../../../../books/part-05-inference-system/54-gpu-memory.md#装得下之后还要检查搬得动)：旧文有流量下界及争用，后肩才进入减少 bytes、改善分配与扩展层级；新段正好补到一个 attention 工作点何时能把访存藏在计算中。以[精确拟文](EVIDENCE.md#ch54下一块到达不等于留到消费)单段及唯一来源标记落盘。全文件 `afeb0beab4a309dea0a12e0801d72c6b8a0ec80c1ea4eb3663dfb9674939a2bd`，两肩分别 `83fcb1c3944980203961980cfb7496f71427bc8ab064225f51bde652026403e8`、`9a67f7fca4f84ca8c7505139923db3481bf830d143aad3768e1090b0a3e30a86`，核实际段与下一节。具体预取已经到 L2 仍面临消费前被逐出和跟当前流竞争，保持读 HBM 的回退；不是新的 KV 语义或部署加速保证。
- **Ch36，按要求收窄一句后 PRE 通过。** 实际[异步 Rollout 小节](../../../../../books/part-04-training-system/36-distributed-training.md#rollout-与-update-pool-的边界可以移动但-policy-identity-不能漂移)在两肩分资源和样本身份，后面固定池内加速改变每个实例推进速度，另有 CadenceRL fresh admission quota，不是本轮已完成样本的同步控制量。当前文件 `fc8ad62a1338e5280c6499169f1bf094ac3040469dbe727de68329aeba4a840d`，两肩 `ec240b3d55eb5f45b40b06c0893cefbdc3af570275d33e5959f6ebbd2a27455b`、`6bd9d0f57a28fd4fb6495250a5e8411cf54ac9b0576a2679cdfc71718ca8f36d`，均与拟文相同。固定[初稿 §5.2](https://raw.githubusercontent.com/ByteDance-Seed/Seed-Thinking-v1.5/a3f31f233fce2db3ee3aa43c20fd455264c17ad7/seed-thinking-v1.5.pdf#page=8)只披露最新策略完成份额与版本化快照的异步续跑，未披露固定退出事件或每段精确策略。将[拟文](EVIDENCE.md#ch36最新策略完成份额作为同步退出控件)「达到这道门槛后，未完轨迹可用对应的旧策略快照在独立资源续跑」改为「在这种调度设计中，其余未完轨迹可交独立资源，借助有明确版本的策略快照续跑」。其余原文保留；正文以「可以」陈述工程选项，不能宣传作者已验证所有具体切换/校正实现。
## Kimi-VL 与 MoC-System 正式证据

复核者：主线程 Codex（非作者）。仅签这两项和对应 Books 处置，不签整日。

- **Kimi-VL，标准完成，已有覆盖。** 保前述 04-10 日期回执。独立读[固定初稿 §§2.1、2.3、4.1/Table 2–3](https://raw.githubusercontent.com/MoonshotAI/Kimi-VL/e4df4e7cff586fe7a4eccdecff477f950fb3b3e0/Kimi-VL.pdf)和 [Instruct 固定处理配置](https://huggingface.co/moonshotai/Kimi-VL-A3B-Instruct/blob/704b5c8dd92ce59334c94107efcbd8cf00b46832/preprocessor_config.json)对应源码。14-pixel patch、预缩放前估数上界 4,096、`pad_input=true` 再补到 28 的倍数可使实际 patch 超名义估计。每图 (h×w) 的累计长度明确切变长 attention；patch merger 先完成 2×2 的通道重排，再投影给语言分支，不能把“语言端位置减少四倍”改说视觉 encoder 少做四倍。16B/2.8B 只描述语言 MoE。原 Table 2 最长桶 NIAH 是文本/视频 87.0/91.7，不是任务覆盖；LongVideoBench-val 64.5 对 GPT-4o 66.7 是对照反侧。表/叙述 35.1/34.7 不合，应保原差异。Ch23 的统一表示及延后读取细节已分通道投影、位置压缩和前置视觉费用；单模型画像和冻结实现留报告，不新增书稿或实测承诺。
- **#482 MoC-System v3，重要修订深入完成、不重复评分，已有覆盖。** [v2 §§3–6](https://arxiv.org/html/2408.04307v2#S6) 已给分级专家 checkpoint、缓冲和 staging；[v3 §§6.2.4–6.2.5、6.3.4/Table 4](https://arxiv.org/html/2408.04307v3#S6.T4)用 ASTRA-SIM 以明确利用率和搬运预算改变规模与长度，与 OLMoE/Alpaca 单次注入中断的微调实测分开。实测 FT-Full 与保存 1/8 专家 FT-PEC 七题均值 64.09/64.06，RTE 66.06/65.58；冻结专家是另一训练，不混作因果消融，也没有完整恢复身份、逐步等价、跨种子或故障持久性证明。实际 Ch35 的异步 pause/IO 及显式有界近似恢复已有；缺勿补为精确 checkpoint 的算术本身。此版的新实验留报告，不迁入 Books。
## Ch54 和 Ch36 实际写后复核

复核者：主线程 Codex（非作者），实读两处书稿正文及前后完整段；两处通过并释放窄写权。不签同章其他改动或本日报。

- [Ch54 容量与带宽](../../../../../books/part-05-inference-system/54-gpu-memory.md#装得下之后还要检查搬得动)第 259 行唯一 `SF-2025-ARXIV-2504-06319` 与批准段一致；前是理想可重叠的下界，后面重新落在容量、搬运与关键路径；实文保预取指令、其他流的逐出和按需加载退路。实际 SHA-256 `637f9a92d88aa90b44123e309dbb18ea2a83ab13f6c71b77e9e8dd7513de0656`，去新增段与空行回到 `afeb0beab4a309dea0a12e0801d72c6b8a0ec80c1ea4eb3663dfb9674939a2bd`。
- [Ch36 Rollout](../../../../../books/part-04-training-system/36-distributed-training.md#rollout-与-update-pool-的边界可以移动但-policy-identity-不能漂移)第 2382 行唯一 `SF-2025-BYTEDANCE-SEED-THINKING-V1-5` 正文包含写前要求收窄句。前段调度/政策身份和后段固定 pool 的 draft 预算原样；新增只把 fresh 完成份额当作一种可选边界，独立保版本接纳、状态费用与同步回退。实际 SHA-256 `636b8438b9131d89b942dc9c6f6ccb590e33f3fc7b2673b32eaa65c1f84b2bd7`，去新增段与空行回到 `fc8ad62a1338e5280c6499169f1bf094ac3040469dbe727de68329aeba4a840d`。未添加作者未披露的生产切换、off-policy 校正或 KV 参数。
