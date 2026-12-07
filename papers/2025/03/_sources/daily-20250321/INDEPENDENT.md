# 03-21 Daily：独立首批准入校准

复核者：独立 Codex，非本日作者。**结论：首批通过，限下列准入、分层和两项排除；不是整日签收。** 北京时间窗口为 2025-03-20（UTC `[2025-03-19T16:00Z, 2025-03-20T16:00Z)`）。

## arXiv 原榜与七项准入

独立解析 [20250320090927 官方 CS 列表回放](https://web.archive.org/web/20250320090927id_/https://arxiv.org/list/cs/new)的可读缓存 `/private/tmp/aisd-author-20250321-cs.html`（2,336,821 bytes，SHA-256 `ad2224b72b6a166e0e5cde8ea4b1e2a42056e69caab8a0c6413c7ae7432adf03`）。页头为 Thursday, 20 March 2025，New #1–409、Cross #410–472、Replacement #473–778。对 [DISCOVERY](DISCOVERY.md) 指定的九个 New 榜位，逐条读完整榜题摘、核 ID 与榜内 v1 HTML 链接并对回 arXiv 版本页。九项的 **arXiv 公开公告日均为 2025-03-20**；下表 UTC 值只是官方提交历史，不是公告时间，回放时间也不作精确发布时刻。未按类别重复计，没有把宽榜当逐篇审阅队列。

| New / 精确 v1 | v1 提交（UTC，2025） | 独立准入、评分及正式审阅边界 |
| --- | --- | --- |
| #52 [Stored KV Cache Economics](https://arxiv.org/abs/2503.14647v1) | 03-18 18:52:03 | **2+2+2=6，标准。** 不以省 prefill 推出省钱；将复用频率、生成长度和模型规模放进算力、存储与网络三账，支持选择何时保留而不重算。后续核计费用的负载、价格、放置及比较基线，不认通用阈值。主类 cs.NI 是具名服务成本线索，不扩大到全类。 |
| #89 [Uncertainty Distillation](https://arxiv.org/abs/2503.14749v1) | 03-18 21:29:29 | **2+1+2=5，标准。** 用 held-out 校准映射为 SFT 生成答案层概率监督，而非要求模型凭提示报概率或只估量某一字符串。核校准数据和评估是否分开、等义/正确性标签及短回答中两类不确定性本可相关；不当成分布外风险保证。 |
| #149 [Visual AR Cache Limits](https://arxiv.org/abs/2503.14881v1) | 03-19 04:18:57 | **2+1+2=5，具名设计反证定点加深。** 通过准入的是分尺度 VAR 的流式状态下界问题，不是摘要字面的「按 token 数平方」。已对照 [v1 §4.5–4.6](https://arxiv.org/html/2503.14881v1#S4.SS5)：定理的 `n` 是最末尺度边长，末层有 `n²` 个位置，`Ω(n²d)` 的单位是 bits；不能由此推出普通 KV 超线性。正式证据只再核 Q/K/V 流及允许的访问/输入、归约和近似定义；不把构造外推到所有学习到的视觉状态，不借 2026 v2 填补。 |
| #208 [Right Answer, Wrong Score](https://arxiv.org/abs/2503.14996v1) | 03-19 08:45:03 | **3+2+2=7，深入。** 用人判审计提取器，另看格式提示如何改动生成；同一 reported score 可能因测量错误或行为真实变化而变。分别核固定输出的抽取误差、生成约束对照及排序实例，不写成 LLM 提取普遍优劣。 |
| #392 [SkyLadder](https://arxiv.org/abs/2503.15450v1) | 03-19 17:31:15 | **2+2+2=6，标准。** 固定训练 token 时改变各阶段实际可见窗口，要求分别验收常规能力、长程能力与训练成本，不能只比最大标称长度。核固定长窗对照、pack/窗口实现和数据、模型、token 预算；日期归属限下文核实的 arXiv 事件。 |
| #399 [FP4DiT](https://arxiv.org/abs/2503.15465v1) | 03-19 17:44:21 | **2+1+2=5，标准。** DiT 的权重分布与 patch 依赖激活对应不同量化决策：浮点权重自适应舍入及在线激活量化，对比同位宽 INT 的图像质量。W4A6 与代理质量不能证明实际 kernel 加速；正式审阅分开表示、运行开销和实现的证据。未访问暂停机构的来源。 |
| #405 [SWEET-RL](https://arxiv.org/abs/2503.15478v1) | 03-19 17:55:08 | **2+2+2=6，标准。** 多轮协作的稀疏终点信号可由训练时拥有额外信息的 critic 转为步骤反馈，执行 policy 的输入并不因此扩大。核额外信息身份、训练与执行可见性、对照和多轮预算；保结论限 ColBench 测试。 |

**#392 在先定点。** v1 的 workshop 录用注记与[共同作者目录](https://www.comp.nus.edu.sg/~kanmy/pubs.html)一致。[SCI-FM 主办方](https://open-foundation-model.github.io/)列 03-05 通知、04-05 camera-ready、04-28 举办；这些都不证明该稿公开于 03-20 以前。主办方页面未定位该题名，OpenReview workshop API 指定查询返回 403。[作者仓 03-19 14:01:40Z 的 README 提交](https://github.com/sail-sg/SkyLadder/blob/f6424cb12e945e5735b80e6bbc7ed70dd2c18627/README.md)已含同题技术摘要及代码说明，但没有论文链接，commit 时间不证明其当时已公开；[03-20 09:08:03Z README](https://github.com/sail-sg/SkyLadder/blob/9da7772cb5264242ef98eced491fa343d077f4d1/README.md)已连至同一 arXiv 家族。Wayback 针对仓库首页、以 03-19 查询得到最近回放为 03-22，不能证此前公开或未公开。未确认更早公开的同核正文，保 03-20 arXiv v1 准入，不宣称全球首公开，不用晚版补早稿；仅在找到带日期的 workshop 公开全文时重开去重。

## 两项分层代表排除

- **#281 [World Models in Artificial Intelligence v1](https://arxiv.org/abs/2503.15168v1)**，v1 提交 03-19 12:50:40 UTC。**主线内、无具体设计增量。** 题摘给六条研究方向和发展心理学视角，未给新增的可核状态模型、干预、训练或评价条件。不是按 World Model 主题一律排除；不评分。
- **#387 [VenusFactory v1](https://arxiv.org/abs/2503.15438)**，唯一 v1 提交 03-19 17:19:07 UTC。**范围外，AI for Science 暂缓。** 完整题摘及主对象均为蛋白质工程领域工具链；cs.CL 归类不改变 ROADMAP 边界。不评分，止于题摘和日期身份，未打开正文、附件或实现。

## OpenAI 具名发布

[官方原文](https://openai.com/index/introducing-our-next-generation-audio-models/)与 [API Changelog](https://developers.openai.com/api/docs/changelog)均标 2025-03-20；用[官方 RSS](https://openai.com/news/rss.xml)按原文链接匹配，`pubDate` 为 `Thu, 20 Mar 2025 11:00:00 GMT`，换算北京时间 **2025-03-20 19:00**（RSS 时间，不另断言每个 API 启用的精确时刻）。同一发布只计一个家族：`gpt-4o-transcribe`、`gpt-4o-mini-transcribe` 与 `gpt-4o-mini-tts`。8 月 28 日 Realtime API GA 是页面后来另记的事件，不回填。

**2+2+1=5，准入；按具名发布定点核接口变化。** 把转录与可通过自然语言指定表达风格、但受预设合成音色限制的 TTS 分作 API 组件验收。厂商 FLEURS/Whisper 对照是 STT 的 WER，不是 TTS 可控性或整条语音链路的证据；文本提到的音频数据、中训练、蒸馏和 RL 不支持各环节独立因果、未公开实现或端到端优势。没有把识别、合成和八月更新拆成多个候选，没有验收 OpenAI 正式目录或 RSS 覆盖，只匹配这一原文事件。

本次止于 arXiv 九个 New（七项准入、两个排除层样本）和一个具名机构事件。未处理其余 New、Cross、Replacement 或其他来源，不预签正式证据、Books 或整日；未用 Catchup、未访问混元、未读取其它日期日报。

## 03-21 首五项正式证据与投影

复核者：独立 Codex，非本日作者。**结论：#52、#89、#208 和 OpenAI 语音原发布的限定证据通过；#149 的 v1 正文模型与尺寸辨析通过，但下界证明的肯定投影未通过，待作者修正后回读。** 对 [README §3/§4](../../21/README.md#3-候选与判断) 的此五行及相应段落逐项核对原件；复用已签日期和准入，不验收其余三项、机构目录或整日。

### #149 Visual AR Cache Limits：原文声称不等独立核证

- [v1 定义 3.7、§4.5–4.6](https://arxiv.org/html/2503.14881v1#S3.SS3) 支持正文的尺寸边界：输入是分尺度追加的 Q/K/V 流；归约允许早期 V 携带任意比特、末尺度 Q 针对任意索引，不能自动当作固定权重及上采样下实际可实现的轨迹。`n` 是末尺度边长，累计位置 `Θ(n²)`，`Ω(n²d)` 用 bits，因此没有按 token 数平方的结论。§4.6 是指定乘性输出误差，不是图像质量、平均近似误差或任意压缩的下界。
- [v1 §4.4](https://arxiv.org/html/2503.14881v1#S4.SS4) 的 Lemma 4.4 写的是对**输入比特串长度**的 `Ω(m)`（本回执用 `m` 免与边长混用）；§4.5 代入 `m=Ld`、`L=(n²-1)/3`，不是对查询数 `n²` 再乘一个维度。§4.4 引用文内未定位的 Lemma A.2；写出的论证只点到 `k=1` 与“显然”的 `k≥2`，没有明示固定 `k=n²` 时如何扩展单索引。此处不给作者代补论证。
- [v1 §4.5](https://arxiv.org/html/2503.14881v1#S4.SS5) 末尾共享同一 JL 投影，却用 `(1-1/(4n²))^(n²)` 合并恢复概率，未说明独立性，也未在该行显式合并算法自身的 `9/10` 成功事件。给定 `ε=0.1` 时文中选择的 `C` 足以拉开精确读出的阈值，不能把成功概率的书写缺口误报成这个 `C` 不够。共同好事件可怎样合并属于另外的论证，不作为 v1 已写证明签收。§4.6 只陈述分离条件并省略类似证明；其显示式的 `Z_N`/`Z_n` 索引也不一致，不替作者无声改写。
- 为查明这一反侧，仅定点对照 [2026-01-23 v2 题摘和身份](https://arxiv.org/abs/2503.14881v2)、[v2 §4.4–4.6](https://arxiv.org/html/2503.14881v2#S4.SS4)：标题和首位署名改了，摘要仍将 `n` 写成生成 token 数、定理仍用末尺度边长；§4.4 引用、§4.5 概率乘积、§4.6 的记号也仍在。没有用 v2 回填。**作者修正点：** §3 改为“报告 v1 所声称的流式下界，证明细节留疑”，§4 将“最坏下界为”改为作者主张并留上述证明/版本限制。可保已做深入审阅，不将它投影为已独立证实的理论结果；下界不作 Books 采用证据。

### 其余四项：限定通过

- **#52 Stored KV Cache Economics。** [v1 §2–3 / Fig. 2](https://arxiv.org/html/2503.14647v1#S2)支持一次 context 预生成、逐请求 suffix prefill/decode、GB×留存期和满足 TTFT 的读取/传输三账；实验确为 4×V100、Llama-7B、200 个 TriviaQA 上下文、假定五次复用，输入 1K–10K、输出 1–100 是两条 sweep。低输入仍有读费不等该档观察到负净收益；io2 价格、固定复用或稀释方向不批准通用阈值。现稿未越界。§3 已列预生成，§4 可把一次性 context prefill 直接点明，避免被读作免费初始状态。
- **#89 Uncertainty Distillation。** [v1 §3.1–3.3](https://arxiv.org/html/2503.14749v1#S3)是采样加短文本规范化、isotonic 校准、五个等宽 verbal bins，再蒸馏；校准集相对初始模型持出，却参与蒸馏监督，不等于第二模型的独立评估集。[§4–6 / Tables 1–3](https://arxiv.org/html/2503.14749v1#S4)支持 T5-base 的 AUROC 上升而准确率 0.811→0.711，也支持 FLAN-T5 的 AUROC 去校准后 0.873→0.883；原文 §6.1 实际确认 FLAN-T5 见过部分校准样本，建议把“重合风险且去掉反而收益”明确为已有重合、去掉的是后验校准、提高的是 AUROC。若补 Instruct-T5 的 AUROC，保留 Table 1 的 0.751 与 §5 文句 0.771 不一致；现稿未引该数。[§6.4 / Table 4](https://arxiv.org/html/2503.14749v1#S6.SS4)进一步区分加入错答样本导致的排序/正确率取舍，不将它归因于 isotonic 一步。
- **#208 Right Answer, Wrong Score。** [v1 §3.2–3.3、App. A.2](https://arxiv.org/html/2503.14996v1#A1.SS2)支持三条不同路径：固定同一生成文本，用人判校验 RegEx/xFinder；单独改变生成 prompt（如 ZS-Const，是格式指令，不是解码硬约束）；Logprobs 另在 assistant 后缀 `Answer:` 后对候选标签取首 token argmax，不生成 CoT、不解析原回答。[§5 Table 1、Figs. 2/4、Table 2](https://arxiv.org/html/2503.14996v1#S5)支持 50 题×5 模型×4 prompt 的 1,000 生成应答；200 条由四人复标，另外 800 条单标，Table 1 为 Cohen’s κ，Logprobs 没有 ZS-CoT 单元。Fig. 2/4 的跨 prompt 结果和这一同输出人判审计分开，不能把分差全归因于解析，也不能据此量出独立的内部推理效应。Table 2 是冲突示例，RQ4 的定向样本不是自然发生率。现稿核心通过；建议把三条路径明列，尤其不要把 ZS-Const 和首 token 限选合写为同一种强约束。
- **OpenAI 语音发布。** [官方原发布](https://openai.com/index/introducing-our-next-generation-audio-models/)支持同一事件的 STT/TTS 接口：FLEURS/Whisper 是转录 WER 的厂商证据；自然语言风格控制限预设合成音色，不能用 WER 为之验收或推出端到端时延。音频数据/中训练、蒸馏、STT 的 RL 披露不是分项消融。复用 RSS 已签时间，后来的 Realtime GA 不纳入。§3/§4 限定通过；Books 可仅报告本次 API 行为。

### 投影与只读 Books 比差

- **§3 Markdown 待修：** 表头分隔线与第一条数据行之间有空行；去掉空行，令条目实际进入同一张表。`validate_research.py` 本次 V3 通过，并不能检测此渲染问题。除 #149 的肯定语气外，所核五项身份、日期、评分与证据层级一致；仅当前批回执通过的四项可投影为已独立副读。
- **`PLATFORM-COST`（Ch70）/ #52：** [现有工作量与账单分责](../../../../../books/part-06-ai-infrastructure/70-cost.md#agent-trajectory-的-token-数必须折算为-state-dependent-work)已明确重做 prefill、保留、读写、网络、wall-clock 和 SLO 分账。它不明说同一个持久 prefix 在预计复用寿命内以读取/传输换重做的 break-even；只有准备采用这一窄决策时才值得再比，不能把本文初步 AWS 算例批准为普遍阈值。未签新段。
- **`PLATFORM-EVALUATION-SYSTEM`（Ch66）/ #208 和 OpenAI：** [现有评估对象身份](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)已绑定 prompt/decoding，[构念与可解析人口](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从目标到证据而不是从指标到目标)已区分可解析率与全请求正确交付。#208 仍有可比较的窄差额：同一存档输出换抽取器，相对于加 assistant 后缀并首 token 限选，这不是换一个评分器；若考虑整合，只比这一差额并保 invalid 标签，未做 PRE。[现有音频测量资格](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#音频任务要从原声到代理逐层保存测量资格)已明确从原声、转录到声学代理的分项权限；本次 OpenAI 版本未增足以改长期机制的证据，支持仅报告。

仅追加本日独立记录，未改 README、Books、STATE 或索引；未复核其余候选，不签书稿或整日。

## 03-21 Anthropic 具名准入与代表排除

复核者：独立 Codex，非本日作者。仅对 [DISCOVERY 本次两条具名处理](DISCOVERY.md#机构夹窗补查)签准入/排除，不签机构目录或本日覆盖。

- **[Think Tool](https://www.anthropic.com/research/claude-think-tool)：准入，`2+2+2=6`；具名性能冲突须定点复审。** 官方页面 `Published Mar 20, 2025`；独立直取原 HTML 见 `publishedOn=2025-03-20` 和 `article:published_time=2025-03-20T00:00:00.000Z`，只用日级归属。原件区分开始生成前的 extended thinking 与已开始生成、获得工具结果后经工具接口留出复核机会。这个工具不读取新业务信息、不改外部业务状态，但会追加日志，不是字面“无副作用”，也不是外部 verifier、权限判断器或强制业务门禁。跨模型生成、工具反馈与执行边界的差额成立，不用厂商声望或效果量定分。2025-12-15 推荐多数场景改用 extended thinking 是后来注记，不回填为 3 月结论。
- **同页性能冲突实际核证。** airline `pass^1` 的 `Think + optimized prompt / baseline`：叙述 `0.570 / 0.370`，表格 `0.584 / 0.332`。表格其余两臂 `Think only=0.404`、`extended thinking=0.412`；在 `pass^5` 下单加 Think 是 `0.100`，与 baseline 相同。最强 arm 同时改了提示，未给 prompt-only 对照，不能给 Think 单独归因或把 `54%` 当统一结果。retail 的 `0.812 / 0.783` 在叙述和表内一致，是另一域的 Think-only 对比，不能代修 airline。`pass^k` 是同任务 k 次全成功，不是至少一次成功；不能由平均表现替代失败边界。正式审阅可止于多步场景、额外 token 成本及这些反侧，不读全站或复述无关工具配置。
- **[Web Search 初始预览](https://claude.com/resources/articles/web-search)：同日代表排除，不评分。** 原页标 March 20, 2025；当时的 Getting started 是美国付费用户 feature preview，页面 May 27 的全球、全计划更新不回填。原段能确认检索与引用进入 Claude 界面，但只有启用和用例，没有新的检索、排序、引用正确性或评估方法证据；排除是缺少设计增量，不是仅凭产品标签。

## 03-21 三篇 v1 正式证据复核

**结论：FP4DiT、SWEET-RL 的限定证据通过；SkyLadder 核心证据成立，须修正 §4 的掩码措辞后再投影为正式通过。** 独立核本日实际 §3/§4 与下列原件，复用准入和日期，不比较新版本。此批不签 Books。

- **#392 SkyLadder。** [v1 §4.1–4.3 / Fig. 5、Tables 1–3](https://arxiv.org/html/2503.15450v1#S4.SS1)确为长度不变的 packed sequence、逐步增大块内因果窗口，8K、100B token、同一比较固定学习率和 batch，另看 MDQA 与 RULER。**需修正：** 到最终窗时是调度附加的块界消失；Random 恢复全因果，IntraDoc 仍保文档边界。§4 现稿无条件“转为全因果注意力”会抹去 IntraDoc，须限定。Table 1 的 1B/CC Random+SkyLadder 标准均值 46.3→50.0，长项均值 15.3→14.3（RULER 12.8→10.3）；这个主对照的反退独立于 [§4.5–4.6](https://arxiv.org/html/2503.15450v1#S4.SS5) 的 120M 慢扩张消融。Table 8 的相对用时是 1B 对 Random 的对应 8K/32K 组，不拼成通用时延或训练配方。
- **#399 FP4DiT。** [v1 §3.2–3.3](https://arxiv.org/html/2503.15465v1#S3.SS2)支持 scale-aware AdaRound 的权重舍入选择，和按 image token 在线取激活尺度。Table 1 在 §3.3，是 PixArt-α 同 A6/A8 的在线/时间感知激活对照；[§4 Table 2](https://arxiv.org/html/2503.15465v1#S4)才是三种 DiT 的综合 HPSv2/CLIP 对照。Q-Diffusion 和 TFMQ-DM 改成相同在线路径，ViDiT-Q 的“W4”仍是混合精度标签，不可写成全部层同位宽。例：W4A6 PixArt-α 的 HPSv2 只从对照最优 23.29 到 23.55，仍低于全精度 31.01。[§4.4 Tables 5–6](https://arxiv.org/html/2503.15465v1#S4.SS4) 和 [App. B.4](https://arxiv.org/html/2503.15465v1#S2.SS4)支持稿中硬件边界：Table 5 列为 MB 和 TBOPS（文称 bit operation 代理，非计时），Table 6 为各卡格式峰值，实验服务器 A100/V100、成本计数用 `ptflops`；没有 Blackwell 的同配端到端延迟或吞吐证据。核心通过，建议只校正 Table 1 节号并注明混合精度这个反侧。
- **#405 SWEET-RL。** [v1 §4.2–4.3](https://arxiv.org/html/2503.15478v1#S4.SS2)核实同任务整轨累计回报决定 chosen/rejected，critic 按整轨逐轮分数之和做 BT；训练 policy 时每轮采 16 个动作，从排名上下半区各随机取一项做 DPO，不是固定取最优/最差。参考代码或参考网页属于训练侧 critic 信息，交互中的模拟协作者也可读参考，policy 只见交互历史；前端 critic 实为 Qwen2-VL 加回归头，不宜把后端的 token 均值 log-ratio 参数化写成两任务相同。[§3.2–3.3](https://arxiv.org/html/2503.15478v1#S3.SS2)与 [§5 Tables 2–3/Fig. 3](https://arxiv.org/html/2503.15478v1#S5)是最多 10 轮的模拟协作、离线历史、同基模型 RFT/多轮 DPO。后端完整单测成功与前端对参考页的 CLIP 代理胜率分开；3k 微调样本时可落后。训练侧 Best-of-N 使用参考解，只诊断逐轮 credit，不是线上扩搜索曲线，也未与在线 PPO 实配比较。现稿通过；“回放式训练”若展开应表述为固定历史前缀内重新采动作，而非只重放历史选动作。

只动本日独立回执，未改主稿、DISCOVERY、Books、STATE 或索引。未复核其它日期、未用 Catchup、未访问混元，没有整日或来源覆盖签收。

## 03-21 指定修订实际回读

复核者：独立 Codex，非本日作者。**六处实际修订通过。** 只定点回读 [README §3/§4](../../21/README.md#3-候选与判断) 受影响的文字和投影，复用前两批已签证据。§3 的表头空行已移除，候选行紧接分隔线。

- **#149 VAR：** §3 明列作者所声称的流式下界、证明细节留疑及“仅报告”。§4 保任意 Q/K/V 流、末尺度边长与 bits，写明 §4.4 固定查询数的归约缺口、§4.5 共享投影与算法自身成功事件未闭合、§4.6 证明简写；不借 v2、也不外推固定权重或实际压缩。通过的是风险披露和有限投影，不是下界证明。
- **#392 SkyLadder：** §4 已精确区分调度块界与原文档界，Random 到末窗全因果、IntraDoc 仍有文档边界；保 1B/CC Random 主对照的常规上升与长项退步，并把小模型慢扩张消融和 1B 用时分开。先前正式回读的保留已关闭。
- **#399 FP4DiT：** §3.2–3.3 Table 1 与 §4 Table 2 分开；ViDiT-Q 名义 W4 的混合精度、W4A6 未恢复全精度、Tables 5–6 非实际计时及 B.4 A100/V100 均留在正文。建议项已关闭，不新增执行结论。
- **#89 Uncertainty Distillation：** 只相对初始模型持出的校准集参与蒸馏，不等蒸馏后独立测试；FLAN-T5 确实见过部分校准样本，去掉的是后验校准，提高的是 AUROC。未引 Table 1 与 §5 不一致的 Instruct-T5 数字。
- **#208 Right Answer：** §4 已分同输出的 RegEx/xFinder、改变生成提示的软格式指令、以及另加 assistant 后缀后限选标签的首 token Logprobs；保 200 条复标、invalid 和定向矛盾结果不能作自然发生率。通过限定投影，不把不同生成条件的分差当抽取器误差。
- **Anthropic Think Tool：** [原发布](https://www.anthropic.com/research/claude-think-tool)与实际新正文一致，通过该候选的限定正式证据复核。工具只追加日志，复核由同一模型在工具反馈后进行，不授外部 verifier、业务状态修改或授权；airline 叙述/表格冲突不汇总，无 prompt-only 对照，单工具 `pass^5` 与基线持平；retail 不替 airline，12 月建议不回填。正文“独立复核节点”在此只指独立步骤，不是独立主体；未签 Agent Books 处置或机构覆盖。

## 03-21 #208 Ch66 单段实际 PRE

复核者：独立 Codex，非作者、非书稿写入者。**PRE 通过原拟文，不要求替换句。** 已逐字读完 [BOOKS_PRE.md](BOOKS_PRE.md) 唯一拟段（快照 SHA-256 `709d6d74b286ab028cb35577fe0e55a790bad3c38288e7f0a24a339c3bc2fffd`）、实际 Ch66 两肩和 [精确 v1 §3.2–3.3](https://arxiv.org/html/2503.14996v1#S3.SS2)、[§5](https://arxiv.org/html/2503.14996v1#S5)、[App. A.2](https://arxiv.org/html/2503.14996v1#A1.SS2)。

- **唯一 owner 与两肩：** `PLATFORM-EVALUATION-SYSTEM`，[Ch66「合法完成、输出合规与授权边界不能相互代签」](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#合法完成输出合规与授权边界不能相互代签)。仅在左肩「自动 prompt 优化还会把评分器与实际消费者的差异放大」（`SF-2026-ARXIV-2610-13287`）之后、右肩「视觉分类的评价还可把看图推断与类别读出分成两次」（`SF-2025-ARXIV-2510-14885`，标记在该段后）之前插一段，保持两肩及标记不改。左侧区分评分与交付、截断与内容；右侧的二阶段读出确实消费首阶段文本，不能与不生成原答的首 token 限选合并。
- **实际增量及反侧：** 固定输出换抽取器加人判能审计抽取错误；改变 prompt 或使用带后缀的首 token 标签限选，要作为另一个被测协议。§5.1/Table 1 是 κ 一致性（只有 200/1,000 条复标），不是 `抽取准确率` 的数值来源；拟段的分项报告是工程建议，不宣称原表度量等价。§5.4/Table 2 支持 xFinder 会把无唯一有效标签的矛盾文本判成标签，但定向样本不报线上频率。保“未抽到”和“原答无有效标签”分开，严格消费者的格式合同、人审与全部新增调用另计；不能从两种协议的总分差推出内部推理因果。另读同章 Answer Regeneration 及「抽取答案、语义匹配与再次求解是不同协议」：既有覆盖的是已生成原答的保真、再生成与匹配，这一段只补原文这组固定输出／首 token 诊断及 invalid 反侧，不另重复写入 Sampling。

回执只批准所读原段与 `SF-2025-ARXIV-2503-14996` 标记在上述两肩之间的 PRE；未在实际书稿找到该标记，未写书、不验收 POST。独立席位本轮已释放，实际写入由协调方安排，保存后须另核实际段及两肩。只动本日 INDEPENDENT，未打开新一轮 14 条，不签整日。

## 03-21 #208 Ch66 单段实际 POST

复核者：独立 Codex，非作者、非书稿写入者。**实际 POST 通过，可释放本次 Ch66 单段写入位置。** 已实读 [Ch66 目标小节](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#合法完成输出合规与授权边界不能相互代签) 的落盘段及两侧完整自然段。新段与已获批 [BOOKS_PRE.md](BOOKS_PRE.md) 原拟文逐字一致，`SF-2025-ARXIV-2503-14996` 在本章恰有一处；左接 `SF-2026-ARXIV-2610-13287` 的宽松 parser / 严格消费者和输出上限，右接 `SF-2025-ARXIV-2510-14885` 的真实消费首阶段文本的二阶段读出，两肩与标记均未改动。新段仍区分同输出审计、改生成提示和首 token 限选，未把抽取失败、原答无有效标签或消费者合规互相替代。

按字节从实际书稿内存副本中只移除新增段及**其后一个空行**（共 857 bytes），余下整章 SHA-256 为 `4fe0755b404cd30d50023629ee2269e240a9668dcb36a54bdcdee25311eb17d1`，与指定写前基线完全一致；实稿 SHA-256 为 `bd5b47db84f14fc52d83fe5c032dddca27ec4d90cfaef35b0c7d3c68bbe94b3b`。Ch66 定向 `git diff --check HEAD` 通过。只追加本日独立回执，未改书稿、日报主文或索引，不签整日。

## 03-21 第二轮 New / Cross 有界准入

复核者：独立 Codex，非本日作者。**结论：指定 14 项中，10 项候选通过准入，#87 与 #150 只允许同家族实质差额，#321 与 #472 排除。** 仅复核 [DISCOVERY 指定表](DISCOVERY.md#new-与-cross-的主线补检)，实读历史 CS 原榜缓存中 12 个 New、2 个 Cross 的完整题摘，逐一对回榜位、ID、v1 和 arXiv 版本页。回放 `20250320090927`、页头 Thursday, 20 March 2025，缓存 SHA-256 与首批一致（`ad2224b72b6a166e0e5cde8ea4b1e2a42056e69caab8a0c6413c7ae7432adf03`）。**14 个 arXiv 榜项的公开公告日均为北京时间 2025-03-20**，不是下表 v1 提交日、也不等模型／论文全球首发。

| 榜位 / 精确版本 | v1 提交（UTC，2025） | 准入闸、评分和作者后续核点 |
| --- | --- | --- |
| New #22 [同步／异步真机 RL](https://arxiv.org/abs/2503.14554v1) | 03-17 22:24:39 | **2+2+2=6，标准。** Franka 对照里动作响应与更新次数可反向，故应分控制时基与梯度预算；核动作等待、交互预算及具体算法，不外推所有异步训练。v1 的 RISE 展示注记有更早活动线索；[校方 2024 活动页](https://www.ualberta.ca/en/events/engineering/alberta-robotics-intelligent-systems-expo-rise2024event.html)只给活动日，未据此确认同核正文先公开；按 arXiv 公告计，不写全球首日。 |
| New #40 [Unique Hard Attention](https://arxiv.org/abs/2503.14615v1) | 03-18 18:12:09 | **2+1+3=6，标准。** 有限精度下并列最大值的决胜方向会改变可识别语言类，不能视作无关实现细节。保仅 leftmost 对应较弱 LTL 片段、与该形式模型的 soft attention 等价的限定；后续核位置、精度和模拟条件，不外推实用 LLM。 |
| New #67 [HaploVL](https://arxiv.org/abs/2503.14694v1) | 03-12 06:01:05 | **2+2+2=6，标准。** 早融合单栈以预训练知识补从头学习的资源压力，值得对照分离视觉与语言组件的路线；核初始化、视觉 token、训练预算。03-12 只是 v1 提交，实际 New 原榜和 [DataCite 03-20 登记](https://api.datacite.org/dois/10.48550/arXiv.2503.14694)不据提交回拨日期。不另开暂停机构目录。 |
| New #87 [GR00T N1](https://arxiv.org/abs/2503.14734v1) | 03-18 21:06:21 | **同家族差额通过，不作独立首发、不重评分。** 先发与 v1 的唯一建议差额见下；不重复双系统、异质数据金字塔及同套模型结果。 |
| New #144 [Quantized Diffusion Personalization](https://arxiv.org/abs/2503.14868v1) | 03-19 03:45:37 | **2+2+2=6，标准。** 冻结低位扩散模型，只对个性化 token 用多次前向估计；历史子空间压噪和有效 timestep 选取是可检验的省内存条件。核前向次数、质量、量化路径及峰值预算；无反传不等零训练费或移动端实测。 |
| New #150 [Wireless TP inference](https://arxiv.org/abs/2503.14882v1) | 03-19 04:21:27 | **同家族扩展差额通过，不把 AirComp 或联合分配重作首发、不重评分。** 已对回作者相同的 2 月前稿及官方 overlap 注记，实际差额与反侧见下。 |
| New #165 [MASS](https://arxiv.org/abs/2503.14917v1) | 03-19 05:50:21 | **2+2+2=6，标准。** 用参考集构造数学技能及关联，再评分预训练样本；应分同 token 提质与同质量少 token 两种对照，核参考及训练重叠、选择成本和分布外。不能把结果直接归于图结构。 |
| New #184 [Driving Next-Scene Prediction](https://arxiv.org/abs/2503.14945v1) | 03-19 07:20:16 | **2+2+2=6，标准。** 将跨帧动态、帧内分模态次序和随 ego-action 的地图坐标变换分开，问一致性是否来自对齐而非仅增加模态；核受控生成、地图／动作指标及适用条件，不作为闭环驾驶或安全证据。 |
| New #260 [Reasoning Effort](https://arxiv.org/abs/2503.15113v1) | 03-19 11:13:51 | **2+2+2=6，标准，复杂度与反证定点加深。** 在给定生成器的 Tents 实例族，网格面积增加后观测 token 不继续增、可能回落；核计数、输出上限、正确率及停止。面积是规模代理，不是任意 Tents 求解的复杂度证明；勿把摘要的线性说法外推到[一般 Tents 判定问题](https://www.nearly42.org/vdisk/cstheory/tentsnpc2.pdf)。[ICLR 目录](https://iclr.cc/virtual/2025/32710)与 [ETH 记录](https://www.research-collection.ethz.ch/entities/publication/83dd8d46-9266-4ca1-9599-f27e35e12b81)确认同题 workshop，OpenReview 论坛为验证页、定点 API 403；未证早于本窗的正文，保 arXiv 归属，不宣全球首日。 |
| New #321 [多 GPU 任务分配](https://arxiv.org/abs/2503.15252) | 03-19 14:26:09 | **项目相关但增量不足，排除，不评分。** 完整摘要后只定位 [v1 §4.4/Fig. 4](https://arxiv.org/html/2503.15252v1#S4.SS4)：H100/TorchTune 的 Llama-3-8B LoRA 单步均值对比，GPU 数同时改变每步处理行数；四数据集任务、模板亦不同。pin-memory／通信 profiler 观察可作本地诊断，但无等工作量的调度/分片反证或新的机制、适用边界，不把图像 DDP 结果挪作 LLM 结论。 |
| New #345 [aiXcoder-7B-v2 / CoLT](https://arxiv.org/abs/2503.15301v1) | 03-19 15:22:58 | **2+2+2=6，标准，仅论文技术证据。** 长上下文提供了远端候选却未必被用，CoLT 试图用训练信号区分近端捷径与使用远端证据；核预训练数据暴露、偏好样本、控制近端条件及预算，不把 exact match 直接当证据消费。[CoLT-132K 数据](https://zenodo.org/records/15019938)与 [模型记录](https://zenodo.org/api/records/15021246)均标 03-13；同名 DataCite 03-15 已登记。更早 artifact 明确，不能写成模型/数据同窗首发；记录是数据、模型和简述，未见同核论文正文，保 03-20 arXiv 论文贡献。 |
| New #361 [EfficientLLaVA](https://arxiv.org/abs/2503.15369) | 03-19 16:07:04 | **2+1+2=5，标准。** 区别少样本剪枝分配与 projector 更新后改变搜索空间，核搜索样本、修补成本、稀疏实现、真实设备与速率；不是 64 样本即支持所有模型或工作负载。v1 历史和 CVPR 接收注明身份，不以接收日改 arXiv 日期。 |
| Cross #460 [Solla](https://arxiv.org/abs/2503.15338v1) | 03-19 15:34:21 | **2+2+2=6，标准。** 主类 eess.AS、跨 cs.CL；混合输入的 spoken instruction 与环境声分别由 ASR 辅助和 audio tagging 提供，须核易／难与各任务、分别消融和额外费用；不能用转录准确代替环境声理解，亦不和 OpenAI 发布合并。 |
| Cross #472 [Natural Quantization](https://arxiv.org/abs/2503.15482v1) | 03-19 17:57:11 | **范围外，排除，不评分。** 主类 quant-ph、跨 cs.LG；量子门/测量构造神经元并做小 MNIST 检验，不是低位权重、激活、KV 或 LLM 执行证据，不因 quantization 的同词入池。 |

**Cross 日期独立交叉验证。** #460、#472 的公开号分别由 [Solla DataCite](https://api.datacite.org/dois/10.48550/arXiv.2503.15338) 和 [Natural Quantization DataCite](https://api.datacite.org/dois/10.48550/arXiv.2503.15482)核到 `arxiv.content`、`findable`，`registered` 为 03-20 02:13:26Z、02:16:56Z。两篇唯一 v1 提交均在当期 [arXiv 日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)的 03-19 14:00 EDT 截点之前且在上一截点之后，最早界为 03-20 00:00Z；各自完整界限落同一北京日，和 Cross 原榜一致。登记不是公开时钟，不重复算主类与 Cross。

### #87 GR00T N1：只保论文的标签选择差额

- 复用先发归属并独立直取 [NVIDIA Blog](https://developer.nvidia.com/blog/accelerate-generalist-humanoid-robot-development-with-nvidia-isaac-gr00t-n1/)，当前 `datePublished=2025-03-18T17:40:00+00:00`，即北京 03-19 01:40；当前 HTML 的 `dateModified` 为 03-31。[同期 Newsroom](https://nvidianews.nvidia.com/news/nvidia-isaac-gr00t-n1-open-humanoid-robot-foundation-model-simulation-frameworks)已说明模型可用和同一 VLM／动作双系统，依用户指示不打开或更改 03/20 日报。[Blog 实际 03-19 22:15:39Z 回放](https://web.archive.org/web/20250319221539id_/https://developer.nvidia.com/blog/accelerate-generalist-humanoid-robot-development-with-nvidia-isaac-gr00t-n1/)已含同组 GR-1 均值及 latent-action 方向；其 `datePublished` 字段为 03-18 19:09Z（仍同一北京 03-19），本次读取未见链接到 `2503.14734` 或独立白皮书。回放比 arXiv 登记早，不证明全球不存在其他早稿；当前加上的论文链接也不证明 03-19 可下载全文。
- [精确 v1 §2.2／§4.4 Fig. 9](https://arxiv.org/html/2503.14734v1#S4.SS4)给出可改变标签选择的新增对照：同为 RoboCasa 仿真神经轨迹后训练，小示范组 LAPA 略优、较大示范组 IDM 更有利；真机低数据对照只用了 IDM，不是两种标签真机对比。这个有方向的边界不同于先发的“加合成有益”和复述 GR-1 主表，可按 **03-20 arXiv 同家族证据增量**交作者核图、标签方法/预算和条件变化，[DOI `registered`](https://api.datacite.org/dois/10.48550/arXiv.2503.14734)为 03-20 01:58:02Z，与 New 原榜一致。不重报首发或架构，不将先发日挪走，不推出普遍标签优先级、真实控制保证或更早全文首日。

### #150 Wireless TP：有重叠标记的窄扩展

[2 月精确前稿](https://arxiv.org/abs/2502.12559v1)已给同作者的 TP/AirComp、模拟叠加 all-reduce、按信道与设备做两时标联合优化及模拟结果；本窗 v1 的 arXiv overlap 是同核线索，不等撤回，也不等完全相同。[本窗 v1 §III-D/Theorem 1、§V-D](https://arxiv.org/html/2503.14882v1#S3.SS4)对照前稿目录及方法，增加了 Slater 等条件下极限点的驻点结论和集中式 vs 分布式的每 token 计算/通信分账；可以按这两个已有明确位置的增量交作者核证，不重报无线聚合机制或宣称实机。多天线设定的具体增量不从节名直接判为前稿完全未有，只有采用时才定点比较；不采用 5× 摘要数、不外推生产 NCCL。

完成边界：只签这 14 项的名单、时间与准入／排除，不签正式必要证据、Books 或整日。除两个同家族差额和 #321 的必要定点外不展开正文；其余 New/Cross、Replacement 与后段来源仍须处理。未用 Catchup、未访问混元、未读其他日报或改其日期；仅追加此独立文件。

## 03-21 第三批准入与代表边界

复核者：本日非作者 Codex。本节只核 [第三批八项与八个代表](DISCOVERY.md#第三批准入及边界)，未重开此前已独立通过的 21 项。重算[官方 CS 原榜](https://web.archive.org/web/20250320090927id_/https://arxiv.org/list/cs/new)历史 HTML 2,336,821 bytes，SHA-256 `ad2224b72b6a166e0e5cde8ea4b1e2a42056e69caab8a0c6413c7ae7432adf03`，榜头 Thursday, 20 March 2025。实际逐读指定 16 个 New 的完整原榜摘要，对回精确 v1 与历史/withdrawal 字段，仅加读影响裁决的方法或反例；当次 arXiv 公告日是北京 03-20，不以提交时钟、会后收录或榜外主站重新定日。

**批次结论：原八项七项准入、SAUCE 不采用；八个代表中五个有具体差额可窄审，两个维持不准入、一个 MMDT 当窗不重报。** 未签正式审阅、Books 或日级结论。

| 原八项 / 精确版 | 可交作者的准入及界限 |
| --- | --- |
| New #10 [SAUCE v1](https://arxiv.org/abs/2503.14530v1) | **不通过，不评分。** v1 虽可读但明示较新版本撤回；[官方 v2](https://arxiv.org/abs/2503.14530v2) `2025-03-20 05:47:10Z` 为 1 KB 撤回版本，Comments 写需要更多比较实验，直接触及作者提案拟采用的抑制/保留比较。按未获足够证据的家族排除，不将 v1 说成同一份正式撤回版本，也不以它绕过已明确的比较缺口。10 月 [ICCV 同题原件](https://openaccess.thecvf.com/content/ICCV2025/html/Geng_SAUCE_Selective_Concept_Unlearning_in_Vision-Language_Models_with_Sparse_Autoencoders_ICCV_2025_paper.html)作者列变更，属于后到的独立版本线索，不能回填本窗。 |
| New #152 [PromptPRF v1](https://arxiv.org/html/2503.14887v1#S2) | **2+2+2=6。** PromptReps 首检后从候选文取摘要、词等不同信号，把首检排名与选定特征作为重写输入再检索；不声称对同一查询融合所有特征。§2 权重未 sweep，也未研究不同特征混配；正式比较需保 PRF 深度、检索器规格、选参/效果和两轮检索＋生成费用。 |
| New #181 [UPME v1](https://arxiv.org/html/2503.14941v1#S3) | **2+2+2=6。** §3 同池随机两候选与另一模型，第三者同时出题和判分；不直接自评不等无同源共偏。评分含准确、视觉推理与图文相关，动态权重是自洽估计非真值。§5 和人评附录分盲选与得知结论后表态；正式证据须区别两个实验、样本和相关指标，不把对自动 benchmark 名次的相关当独立人类一致。CVPR 接收不提前公告日期。 |
| New #194 [CMCL v1](https://arxiv.org/html/2503.14963v1#S3) | **3+2+2=7。** §3 目标是保上一批旧模态对的跨模态 Gram/相似性；更新的一侧或两侧按特征统计投影，双侧来源不应简称为两份旧梯度储存。需核线性/局部近似、累积未中心化协方差、实际 SVD 截断和不同模态对不共享处可省更新的条件；理论稳定性不等任意下游保持或无存算开销。 |
| New #311 [API Documentation RAG v1](https://arxiv.org/html/2503.15231v1#S4) | **2+2+2=6。** 同一 API 任务区分无文档、BM25 top-5 和真目标文档，再删说明/参数/示例及加噪分责；精确目标是 oracle 检索条件，不是在线系统成功率。作者还发现示例不匹配会误导；四个 Python 库、各模型相对收益与 API 各版本，不能移作通用 RAG。 |
| New #316 [BigO(Bench) v1](https://arxiv.org/html/2503.15242v1#S3) | **3+2+2=7。** §3–5 程序先过功能门，再按可增长的输入参数采样时间/内存并拟合经验曲线；句柄、dataclass 可表示性、合法/边界输入、解释器和固定测量范围都能改标签。实验搜索不能证 worst-case 或渐近阶。v2 提交次窗，不并入；[作者项目](https://facebookresearch.github.io/BigOBench/)的当前榜不作 datum，独立 artifact 上传不混作论文首发。 |
| New #329 [MAMM-Refine v1](https://arxiv.org/html/2503.15272v1#S2) | **2+2+2=6。** critique/refine 两阶段把开放生成改成候选索引决策，允许投票/相同索引停止；多模型候选构造和同池选择是不同消费者，不能用候选未覆盖时的投票作校验保证。正式分内在阶段量尺、长文事实代理和额外模型调用费；[NAACL 正式收录](https://aclanthology.org/2025.naacl-long.498/)为后者，不改变原榜归属。 |
| New #343 [Inside-Out v1](https://arxiv.org/html/2503.15299v1#S4) | **3+2+2=7。** §3–4 通过正负候选对排名测可读信号，再比较 1,000 次采样与 oracle 回填金答案；要用同一候选支持对照探针、外部 `P(True)` 与回答似然，并区分金答案未生成与生成了未被选。只支持条件下读出差距，不能由统计探针推出存储位置、可在线取回或因果知识。 |

**代表分层：** 以下改变的是窄命题；不把八个样本的裁决外推到全榜。

| 代表 / 精确版 | 独立裁决 |
| --- | --- |
| #177 [Programmer Attention v1](https://arxiv.org/html/2503.14936v1#S5) | **由普通排除改限域准入，1+2+2=5。** §5/Tables 1–3：取自代码摘要的人眼监督，对摘要有效但对补全和 Java→C# 的 CodeBLEU/dataflow 不明显，具体约束是先检查监督采集任务与部署消费者。不同任务数据/指标不直接做因果；辅助 Transformer 的 fixation 预测分数不等代码行为，不扩到通用编程理解。 |
| #233 [Conversational Repair v1](https://arxiv.org/html/2503.15050v1#S3) | **改准入，1+2+2=5，仅普通修复评估。** §III RQ2 给出真实对照：最多同样 24 次 API 预算，独立重复的 OneIter-M 修复 23 vs 迭代 ChatRepair 18；修补的重复率提示多次调用不等独立探索。是固定上限，不保证真实花费、上下文或跨项目条件一致；只核正常修复和评测，不看漏洞实例/复现。 |
| #268 [Crowd-sourced Feedback v1](https://arxiv.org/html/2503.15129v1#S3) | **维持排除。** §§III–IV/Table I 是 10 名学生标 15 道问题后对原模型做整套标注聚合与 RL；跨模型报告幅度有限且未隔离反馈可靠度建模相对简单聚合/同训练预算的贡献。不是把小收益自动排除，而是这张表不能验证作者要迁移的采集/加权选择。 |
| #279 [Hyperbolic Alignment Calibration v1](https://arxiv.org/html/2503.15166v1#S5) | **改准入，2+1+2=5；遗忘证据限域。** §§4–5/Table 3–4 的同 MERU 消融比直接 CLIP 对 MERU 更能决定取舍：关闭旧 alignment-calibration 组件，只加几何 entailment 会令 forget accuracy 升高；正则过强也反退。不是单纯把旧法换几何或只有主表指标。正式区分保留/目标分类、探针、各模型几何/训练混因；接近零的目标分类不是删除数据影响或隐私证据。 |
| #298 [Robotics Failure Handling v1](https://arxiv.org/html/2503.15202v1#S4) | **改限域准入，2+2+2=6。** [作者旧稿](https://arxiv.org/abs/2411.01568v1)的执行前验证不重报；§IV–V 新的是运行时根据 scene graph 和当前技能的事前/事后条件判是否推进或触发反应式重规划。论文含只用 pre-check、只用 reactive 的比较，也承认去执行历史差异有限；ABB YuMi 与模拟设置分别验，VLM 建议不等获执行授权、100% 子集任务不等真机安全。 |
| #352 [Perfect Multimodal Alignment v1](https://arxiv.org/html/2503.15352v1#S2) | **维持排除。** §§2–3 的成对线性投影求共享表示及 Gaussian mixture 标签转移，较弱条件/有噪试验仍是合成生成总体；没给出可用于实际基础模型数据的可验证前提或可归因转移边界。不是仅因为理论或合成而排除；当前仅在内设生成模型验证恢复，不证明真实模态的可消费约束。 |
| #123 [MMDT v1](https://arxiv.org/abs/2503.14827v1) | **不重报本窗，限防守结论。** [Microsoft 作者机构原页](https://www.microsoft.com/en-us/research/publication/mmdt-decoding-the-trustworthiness-and-safety-of-multimodal-foundation-models/)明确列同题和六维评估为 2025-02；[ICLR 原件](https://proceedings.iclr.cc/paper_files/paper/2025/hash/0bcfb525c8f8f07ae10a93d0b2a40e00-Abstract-Conference.html)与[项目](https://mmdecodingtrust.github.io/)同核，对照本窗摘要与防守评价口径未发现可独立报道的新增机制。OpenReview 论坛为验证页，未绕过；不独断更早完整稿首公开日，若有定日且实质改变防守评价的原件才重开。 |
| #295 [Detect-and-Guide v1](https://arxiv.org/html/2503.15197v1#S4) | **改仅防守准入，2+2+2=6，安全边界定点深入。** 当窗论文给出了冻结生成器时局部防护与无害输出保留的约束；只核 §4 Tables 2–3、无害对照、判器与限制，不核规避/攻击做法。自动探测计数和相对 erase rate 不是独立真值的 FPR/FNR，COCO-1K 是无害 utility 对照而不是安全阴性混淆矩阵；方法描述与结果段总量写 9,480 vs 9,840，未核清分母不得引用总量或重算概率。后置 [CVPR](https://openaccess.thecvf.com/content/CVPR2025/html/Li_Detect-and-Guide_Self-regulation_of_Diffusion_Models_for_Safe_Text-to-Image_Generation_via_CVPR_2025_paper.html)不替 v1 或本窗日期；无普遍安全保证。 |

仅追加本日 INDEPENDENT。没有复现实验、跑实现、调查规避、遍历整榜、访问混元或改作者文件；准入结果留 root 投影。

## 03-21 第三批十二项正式证据与 Books 窄判断

复核者：本日非作者 Codex。对读 [EVIDENCE_3](EVIDENCE_3.md)、[日报 §3–4](../../21/README.md#3-候选与判断)、下列精确 v1 必要小节和具体现文，继承上节日期/准入，不重开前 21 项或八个代表的既定准入边界。**十二项均读到必要证据；八项通过，四项需下列措辞或实验口径补正（BigO、Inside-Out、Programmer Attention、Robotics），不改分和归属。** CMCL 的具体 optimizer 配方另有作者内文不一，以下只签局部机制。不是日级通过、完整写前审批或 POST。

| 候选与回读位置 | 独立结论和作者动作 |
| --- | --- |
| [PromptPRF v1 §§2–5](https://arxiv.org/html/2503.14887v1#S4.SS3) | **通过，保仅报告。** DL19 的 3B+70B extractor/Entities-CoT depth 5 为 .5013，3B 无反馈 .3695，8B 无反馈 .5062（Table 1）；Fig. 2 固定的是 70B 特征生成器，较深并非单调、长特征有输入限额。Table 3 是 query encoding，不含两次检索、重编码、候选取数、离线特征建库或总费用。Ch76 已有首级定位与读原文分责，本文局部提示反馈之最优配置不宜写成通用规则。 |
| [UPME v1 §§3、5、9](https://arxiv.org/html/2503.14941v1#S5) | **通过，保仅报告。** 随机的三个角色不同，但 reviewer 同时出题、判正确性和视觉维度，图文相关另有量尺；权重更新和模型排序仍共享该池。§5 两类人标分盲选/看过评价再表态，系不同人执行的任务；benchmark score/rank correlation、pair 级人审一致和权重拟合不是合并后的正确率。Ch66 现文已分判定一致性、独立效度与真实标签；不从 §9.1 估算费用签发达标同成本。 |
| [CMCL / DNS v1 §§3.2–3.3、4.1–4.3、App. A/B](https://arxiv.org/html/2503.14963v1#S3.SS2) | **机制及现有受限投影通过，Ch23 有窄差额。** 双侧保护涉及本模态的原 encoder 输入特征和另一侧已有生成特征，不是两份旧样本梯度；Theorem 5/Eq. 9 是在理想投影条件下的单步旧 pair 稳定性差额，界还有特征及更新量范数。实证为 7 数据集拆 11 个模态对训练阶段；§4.1 的阈值 .01（ImageBind/UniBind）、.0001（LanguageBind）是截断工作点，App. A 的通用调参范围与 §4.1 并不完全齐，且正文称 AdamW、App. A 称 Adam，不能发布可复现统一配方。保无 replay 不等无状态、SVD 代价与塑性退步。 |
| [API Documentation RAG v1 §§3.5、4.1–4.3、4.5](https://arxiv.org/html/2503.15231v1#S4.SS5) | **通过，Ch76 已有覆盖。** Fig. 5 删例影响实用 top-5 生成，Fig. 8 的 Recall@5 又量检索；Table 4 只在 133 个多示例 Ivy APIs 上看不匹配实例，DSCoder 在真文档内删例 .6917→.7970，Qwen7B .6617→.7820，而同栏的 R1-Qwen32B .8496→.8346。对照不是“示例普遍有害/有益”。[Ch76 实际四条件](../../../../../books/part-07-agent/76-rag.md#L1777)已把无外部证据、检索与 oracle 等固定模型拆验。 |
| [BigO(Bench) v1 §§3–5](https://arxiv.org/html/2503.15242v1#S3) | **需改 EVIDENCE 与 §3 的前置范围，Ch66 有窄差额。** §3 的动态分析可直接 profile 已给代码/输入；§4 数据筛选对的是公/私测过的 Python 参考解，§5.2 的 Complexity Generation 才联合要求功能通过与推断复杂度，别写成所有 profiling 前必过功能门。§3 允许生成可执行而超出原自然语言约束的输入，明确这不是已证明合法输入覆盖；固定输入维及联合扩展、CPython/sandbox、曲线拟合与 timeout 才是可复查结果。50/50 是两个过滤后的人核小样本（92% 时间、84% 空间），不是全覆盖。 |
| [MAMM-Refine v1 §2、§4.4–4.6、限制](https://arxiv.org/html/2503.15272v1#S4.SS4) | **通过，保仅报告。** 2xG 在 2xC critiques 条件的 MiniCheck 相对强单路差额原文仅报 0.3%，不能替整链收益；ELI5 有上下文只随机抽 100，不混无上下文对照。闭集编号便于投票/收敛，若备选池不含忠实编辑则不能兑现。Ch82 已有候选池、强单模型独立采样和聚合器固定的分责，且指出弱异构候选可能拉低质量；本稿为长文任务例证。 |
| [Inside-Out v1 §§2–3、4.2–4.4、7/App. A](https://arxiv.org/html/2503.15299v1#S4.SS2) | **需改 EVIDENCE 的评分角色，Ch5 有窄差额。** `P(True)` 是被测同一模型对可见候选的 verification token 概率，external 仅指读 logits/输出，不是独立模型裁判；候选的对错标签另由论文的外部 judge 产生并抽核。Fig. 3 的 sampled-only vs sampled+gold 对比的是探针和原答案似然，不能说该图也对了 `P(True)`。同模型同题下补 gold 只排查候选支持，再谈哪条评分能区别；1,000 次漏采不等数学零概率。保标签误差、候选人口、独立 probe 拟合成本及不可部署 oracle。 |
| [Programmer Attention v1 §§3–5、7](https://arxiv.org/html/2503.14936v1#S5) | **需小改 EVIDENCE：**“人看代码摘要时”应为“程序员为摘要任务阅读源代码时”，采集的是阅读源代码的眼动，不是读成品摘要。Tables 2–3 的摘要 vs 补全/Java→C# 反侧保留；代码代理不是理解真值。Ch29 现有部署任务与监督输入支持匹配，保局部比较，仅报告。 |
| [Conversational Repair v1 §III RQ2、§V](https://arxiv.org/html/2503.15050v1#S3.SS2) | **通过，保仅报告。** 23 vs 18 来自 OneIter-M 独立重复与 ChatRepair 迭代的 24 次调用上限；同预算上限不等 token/费用及提前停止相同，不能据重复候选宣布迭代必败。只核普通软件修复的聚合结果，不查实例、攻击、漏洞细节或运行复现；Ch82 已有相同候选/聚合/预算的独立采样对照。 |
| [Hyperbolic Alignment Calibration v1 §§3–5、§7、线性探针](https://arxiv.org/html/2503.15166v1#S5) | **通过，保仅报告。** Table 3 在 MERU 去原 AC、只加 entailment 并不能压低目标分类；Table 4 的过强正则使 forget accuracy 回升。跨 CLIP 和 MERU 不作纯几何因果，零样本低分和另训探针也不是同一判断，均不推出数据删除。 |
| [Robotics Failure Handling v1 §§IV–VI](https://arxiv.org/html/2503.15202v1#S4) | **需将采用原则与实稿机制分开，仍仅报告。** §IV-B 的 Verifier 标记已定义前提未满足后，reactive planner 会自动扩展 BT；Suggestor 的补前提/新增技能建议也进入更新链。应避免“自动建议没有真实提交权限”被读成该原型已经有独立授权门；写成“更新经 planner，但本文没有独立授权或物理安全保证；采用时需另设”。§V 去执行历史差异有限，模拟与 ABB 真机是不同对照。Ch26 已有当前前提验证、失败恢复与旧策略回退的分工。 |
| [Detect-and-Guide v1 §4 Tables 2–3](https://arxiv.org/html/2503.15197v1#S4) | **通过，仅防守/仅报告。** 实读冻结生成骨干的对照、无害 VQA/FID 及定阈自动判器的读数。方法段 9,480 与结果段 9,840 的冲突真实；不据其重算、不过度解释 Erase Rate，更不能把无害 utility 当负类标注去算误杀率。原文的防护限定与日报投影一致；未核攻击方法、提示或规避实现。 |

### 三处 Books 差额与精确建议

1. **CMCL → `MULTIMODAL-REPRESENTATION` [Ch23 共享容量小节](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#共享表示的收益来自可控的容量交换而不是越早融合越好)，可准备一段。** 本地早/晚融合、专用容量以及随 warmup 控写已经覆盖“谁能更新”；尚缺“要保护哪份旧表示关系”。候选肩为前一组屏蔽生成梯度的收益与反侧段之后、下一标题“统一 Pixel-space 仍要拆开表示与生成责任”之前。只补：比较到来前后**同一旧配对的跨模态相似性**；冻结 prior 下本侧输入与旧对侧输出的统计约束局部更新，不是锁死所有向量；理想投影界不授截断/实际优化器无遗忘。计各对统计与分解、旧新分别回归；支撑或塑性不足，保冻结旧映射、窄适配或受控 replay。不要照搬超参或复述前文容量路由。
2. **BigO(Bench) → `PLATFORM-EVALUATION-SYSTEM` [Ch66 先确认量尺](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先确认量尺的含义再读取分数)，可准备一段，非结构候选。** 现文先冻仓库并验证目标/原行为，未规定功能通过后怎样观察随输入增长的时间与额外空间。候选肩为代码修复 EvalSpec 段之后、转入“当任务从代码扩展到图像……”之前。只补：冻结输入构造、各轴/联合、范围、解释器/资源与 timeout，分别报实际语义成功、有限曲线拟合和未覆盖；计生成/合法性复核、重复执行和分类失败，不把排序或 50+50 抽验作大 O/真实最坏证明。超出测量域保独立算法分析/更宽的压力回归与 Unknown。等待上述证据措辞纠正后再走 PRE。
3. **Inside-Out → `WORLDVIEW-REPRESENTATION` [Ch5 记忆与泛化](../../../../../books/part-01-worldview/05-what-neural-networks-learn.md#记忆与泛化不是简单对立)，可准备一段。** 现文已分数据曝光/压缩与同事实换别名后的访问失败，未固定题与候选来把“没生成”同“生成却没选”隔开。候选肩为名字对照的次段费用与回退之后、“访问路径也可按语法框架与词汇分别配对”之前。只补同一候选集读多种 score、另把缺失真答案加进去做**离线诊断**；金答案、正确性标签、probe 与重复采样皆有成本/权限，不能定位存储或认证内部因果、永远漏采、任何线上救回策略。金答案或标签不可信时保行为测试、可核检索和拒答。等待评分角色纠正后再走 PRE。

三处均仅签 owner/差额和建议落点；共享文件有在途修改，未授权占位、未改实稿。最终采用仍需 root 对具体段落、两肩和 source-family 做 PRE，写后由非作者 POST。其余本批 Books 处置不扩域；此回执不代整日来源验收。

## 四项证据纠正与三处 Books 精确 PRE

复核者：本日非作者 Codex。只补签上轮四处纠正及 [BOOKS_PRE.md](BOOKS_PRE.md) 的三段逐字稿，不重做其余候选、日期或来源；不签 DAY 或实际 POST。

| 原待纠正项 | 实际回读结果 |
| --- | --- |
| BigO(Bench) | **通过。** [证据](EVIDENCE_3.md#bigobench)和[日报 §3/4](../../21/README.md#bigobench)已分开通用 profiling、经功能测试的参考集和生成任务联合指标；[精确 v1 §3/§5.2](https://arxiv.org/html/2503.15242v1#S3)允许能运行但不符合原题约束的构造输入。现稿没有把有限曲线认证成最坏复杂度。 |
| Inside-Out | **通过。** [证据](EVIDENCE_3.md#inside-out)与[日报](../../21/README.md#inside-out)不再把被测模型的 verification 概率当成外部 judge 标签；对照 [v1 §4.2 与 App. A.8](https://arxiv.org/html/2503.15299v1#S4.SS2)，Fig. 3 的采样集/补金答案对照只看探针和原答案似然。补标准候选是离线诊断，不推断部署可救回或内部因果。 |
| Programmer Attention | **通过。** [证据](EVIDENCE_3.md#programmer-attention)已明说摘要任务期间阅读的是源代码，和 [v1 §3.1](https://arxiv.org/html/2503.14936v1#S3.SS1) 一致；[日报](../../21/README.md#programmer-attention)仍分摘要、补全、翻译和眼动代理，不把阅读摘要当作实验。 |
| Robotics Failure Handling | **通过。** [证据](EVIDENCE_3.md#robotics-failure-handling)和[日报](../../21/README.md#robotics-failure-handling)均已写明 [v1 §IV-B](https://arxiv.org/html/2503.15202v1#S4.SS2) 的 planner 可自动扩展 BT，独立授权和物理安全门是采用要求，不是原型披露的保证。 |

**三个窄 PRE 均通过，限实际所核逐字稿及下列插位。** 拟稿 SHA-256 `ff2b7ecf1e40af4b46fd92453e050d9f5a59ba85db260dcd0635cd2afc8ae411`。实读两肩及周围论证；两肩间仅空行，三条 source-family marker 在当前 Books 中均为零命中。工作树有别处改动，所见变更未占这三处插位。下面两肩哈希为原行含换行的 SHA-256。

| 稿与 owner | 实际插位、marker 与接受边界 |
| --- | --- |
| [Ch23 逐字稿](BOOKS_PRE.md#ch23旧配对关系的保留边界)，`MULTIMODAL-REPRESENTATION` | [Ch23 当前左肩 L294](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L294) 是 shielding 的代价与统一更新/adapter 回退，右肩 L296 为“统一 Pixel-space 仍要拆开表示与生成责任”。左 `a26be66778f522f68e07adddc27e0a3ef6a4ffbb5b8f8c777fc1aadc31732e76`，右 `07fbb141e15304e1f26c2f7db51e37bf4e1a37fcbba85c295fc2c85c4f184cd8`。仅 `SF-2025-ARXIV-2503-14963` 一段；承接写权限后补旧配对关系的保护对象，[DNS §3.2–3.3](https://arxiv.org/html/2503.14963v1#S3.SS2) 两侧统计与理想单步边界正确，不采用实装超参或保证多步无遗忘。 |
| [Ch66 逐字稿](BOOKS_PRE.md#ch66代码功能与规模曲线分责)，`PLATFORM-EVALUATION-SYSTEM` | [Ch66 当前左肩 L173](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L173) 是代码修复 EvalSpec，右肩 L175 从代码转到图像等输出。左 `4a8a0fa0b52293eae8ef34616b5d36d878cbd945948aaaa987171b964c8a7e7e`，右 `4a6edc81ae456b695285be92fb6333a82f7912efa05719e85f4d0c27c8340d69`。仅 `SF-2025-ARXIV-2503-15242` 一段；功能通过只是引出资源验收，不声称 profiler 自带功能门，保合法性、独立/联合轴、有限域、费用与 Unknown。 |
| [Ch5 逐字稿](BOOKS_PRE.md#ch5同题区分没提出与没选中)，`WORLDVIEW-REPRESENTATION` | [Ch5 当前左肩 L553](../../../../../books/part-01-worldview/05-what-neural-networks-learn.md#L553) 是别名行为证据、成本及回退，右肩 L555 是语法框架与词汇的交叉配对。左 `2e57f5e2f38bc4aff09b66335146df2cad541bd4609d4a2fc4dddf1544a306a1`，右 `53993cb25f120261d6ee1cc5f51753a192709d214e249031451b9051d18eafe1`。仅 `SF-2025-ARXIV-2503-15299` 一段；固定题和实际候选后比较量尺，补金答案仅用于离线诊断，不证明权重内存储、机制调用或数学零概率。 |

本回执不授共享写权。协调者确认唯一 writer 后才可在上述各空白插位各增一段并保原肩；落盘后仍需独立 POST 核逐字、唯一 marker、两肩以及实际 diff。未改作者证据、日报或 Books。

## Ch23、Ch66、Ch5 三处实际 POST

复核者：本日及书稿非作者 Codex。**三处写后均通过。** 独立打开磁盘完整新增段落及两侧原论证，逐字比较 `BOOKS_PRE.md` 三段（拟稿 SHA-256 仍为 `ff2b7ecf1e40af4b46fd92453e050d9f5a59ba85db260dcd0635cd2afc8ae411`）。三条 marker 各自在 Books 全树恰出现 1 次；两肩 SHA-256 与上节 PRE 完全一致。定点回读相对 HEAD 的三个 diff hunk，均只增一段及空行，没有删改邻接；在内存中去掉本次新增后，各整文件 SHA-256 回到本 reviewer 的 PRE 快照，故未把同期已有 hunk 算入本次改动。对应三书稿路径的 `git diff --check HEAD` 无输出。

| 实际段落 | 两肩、marker 与写后结果 |
| --- | --- |
| [Ch23 L296](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L296) | L294 shielding 代价与退路 / L298 Pixel-space 标题不变；`SF-2025-ARXIV-2503-14963` 唯一。顺读从写共享容量过渡到保护旧配对，保住单步理想分析与实际遗忘、分解成本和回退边界。写后整文件 SHA-256 `2df2b308f2585707bfcf1c20e75b2d245a5861b0bf3194eede67bd6114326345`。 |
| [Ch66 L175](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L175) | L173 代码修复 EvalSpec / L177 转向不同输出的两肩不变；`SF-2025-ARXIV-2503-15242` 唯一。规模曲线补在功能门之后的论证里，并未给通用 profiler 增必过门；输入合法性、测量域与 Unknown 保留。写后 `a8b80a2dac91e830611396f0d8b6fe3c6da1307a783911d98d15098b49297b84`。 |
| [Ch5 L555](../../../../../books/part-01-worldview/05-what-neural-networks-learn.md#L555) | L553 别名行为证据及回退 / L557 语法与词汇配对的两肩不变；`SF-2025-ARXIV-2503-15299` 唯一。先区分候选覆盖和选择，再展开访问路径配对；补金答案保持离线，不冒充部署机制或存储证书。写后 `560556b689dabbb52f6c8c7798e6e279b3895c247f61d3c5c2e2a5765a62bf1a`。 |

三处可由作者投影实际整合，不代报告 DAY；本复核未写 Books 或作者正文。

续跑后一并复验：Ch23 后段 L433 新出现另一主题的 `SF-2024-ARXIV-2408-06072` hunk；在内存仅去掉该段和空行即回到上表 POST 整文件哈希。03-21 的 Ch23 L294/296/298 两肩与正文哈希仍相同，当前整文件哈希为 `08a30578d6b366b0865284c3435f4f8230cc2aee9c322a93f0e575c5cf819b17`；该后段不属本 POST，未评审或改动。

## 七项修订与两个停点的独立校准

复核者：本日非作者 Codex。只核 [REPLACEMENTS.md](REPLACEMENTS.md) 的七项拟收和两个开放具名停点。对已保存的 [2025-03-20 CS 官榜原件](https://web.archive.org/web/20250320090927id_/https://arxiv.org/list/cs/new) 独立复算 SHA-256 `ad2224b72b6a166e0e5cde8ea4b1e2a42056e69caab8a0c6413c7ae7432adf03`，按 ID 定位下面九条 Replacement，再对官方版本史、指定相邻版本的可见正文、表格单元和图注；不重筛 778 或扫无关版本。版本史的提交不是公开时刻：#500 的后续 v3 和 #678 的后续 v3 都不属于原榜这批活动。**原七项中五项通过限域准入、两项不重复入选；两个停点中 SemHiTok 转入重要修订、TokenSim 关闭论文重复并仅隔离制品首发。** 所有重要修订均不重复评分，以下不代作者正式投影、Books 决定或 DAY。

| 官榜位置与精确原件 | 独立决定及下一步 |
| --- | --- |
| #500 Active Exploration [v1](https://arxiv.org/html/2312.00267v1) → [v2 §5 / 附 E/H](https://arxiv.org/html/2312.00267v2#A5) | **通过，新增离线分支。** v1 已有主动采样和 QLoRA 的记载，不能把 QLoRA 算新机制。v2 把已有 context、候选 pair、偏好标签当成固定池，附 E 新用奖励区间对候选数据排序，附 H 用实际离线训练对照检验。无需训练期重新问 oracle，不等无需历史标注或评价费用：在线 Borda 训练 oracle 是 GPT-4o-mini，附 H 的 HH/SHP 对照仍有 GPT-3.5 评价且作者承认种子少、波动。保离线固定池内的基线与反侧，不横拼在线/离线效率。 |
| #508 Chat LLM Calibration [v2](https://arxiv.org/html/2402.13213v2) → [v3 附 B/C](https://arxiv.org/html/2402.13213v3#A2) | **通过，新增适用边界。** 附 B 新做 5-shot 对照：MSP AUROC 与 QA 准确率仍正相关、Max Logit 在横跨模型的相关检验不显著（r=.43、p=.14），不表示其单模型 AUROC 等于随机。MSP 的 r 以正文 .69 与 [Fig. 11 图注](https://arxiv.org/html/2402.13213v3#A1.F11) .62 冲突保留，只采用方向和显著性结论；附 C 的多 token MSP 连乘是另一口径。小选择集的排序、概率校准、拒答 policy 不混用。 |
| #522 SC-VLA [v1](https://arxiv.org/html/2405.17418v1) → [v2 §4](https://arxiv.org/html/2405.17418v2#S4) | **通过，新增两组实证，非新快慢切换或新回写机制。** v1 §4/附 E 已有成功纠正样本回写和 Test B。v2 [Table 2](https://arxiv.org/html/2405.17418v2#S4.T2) 是 FR3 真机四任务，各收 30 teleop demos、每方法每任务测 10 次，Fast+Slow / DP3 / ManipLLM 为 .58/.43/.23，未给同一 FR3 fast-only 或回写单独消融。另 [Table 7](https://arxiv.org/html/2405.17418v2#A5.T7) 是 RLBench 五项仿真闭环，Fast .63 / Fast+Slow .91，不能拼为真机回写收益或物理安全。 |
| #542 ReAttention [v2](https://arxiv.org/html/2407.15176v2) → [v3 §3 / 附 C](https://arxiv.org/html/2407.15176v3#A3) | **通过，但改写增量。** v2 §3.1–3.3 已有九模型、32K 中间截断、LLaMA3-8B-8K 的 Dynamic NTK、局部 Triton 对照及 NIAH；不能称它们为 v3 新增。v3 新明确的是新增基线列/表、伪码和分开的 TTFT/吞吐表。附 C 的单 A800、batch=1、32K TTFT 为 3984.66 vs 3592.32 ms（ReAttention 较慢）；32K 吞吐 43.380 vs 40.595 token/s 使用 batch 8 vs 2，是同可用显存下不同 batch 的容量工作点，不是同批加速；256K 的 TTFT 基线 OOM。保按列比较，不能用 §3.4 operator 微基准代服务吞吐。 |
| #640 Agent-R [v1](https://arxiv.org/html/2501.11425v1#S4) → [v2](https://arxiv.org/html/2501.11425v2#S4) | **不重复入选。** v1 已有 WebShop/SciWorld/TextCraft 三环境、Table 2 三环境 Agent-R 63.91/70.23/78.00、Table 3 随机截断失败轨迹的恢复、Figs. 3–6 的仅优轨迹、重复动作和长度对照。v2 的相应读数、用 300/200/200 仿真、每次估计 8 rollouts 及搜索深度 20 的条件沿用；不是新增任务、成本反证或循环消融。重排/文字及标签差异不改变本窗设计判断。 |
| #705 AVQA RL [v2 §4.1](https://arxiv.org/html/2503.11197v2#S4.SS1) → [v3](https://arxiv.org/html/2503.11197v3#S4.SS1) | **通过，限可复现样本口径纠错。** 同一约 38k 不是新实验，v3 脚注给出原约 40k、源失效导致实际使用约 38k 的区别；MMAU Test-mini 1k 原有，9k 无答案部分不入两版实测。不重新归因 RL/SFT，亦不能由数量得到逐样本重建。 |
| #717 EXAONE Deep [v1 §§3.3–3.4](https://arxiv.org/html/2503.12524v1#S3.SS3) → [v2](https://arxiv.org/html/2503.12524v2#S3.SS3) | **不重复入选。** v1 §3.3 已定义 `cons@k` 为 k 次回答众数，Fig. 1 已标 AIME 2024/25 众数，Table 2 两版均报 `cons@64` 且对比行相同。v2 真增 Fig. 6 是 LiveCodeBench 代码生成提示披露，不是众数或新实验；Table 3 的代码采样数 6 和相同读数未变，不在本窗再开共识解码候选。 |
| 停点 #678 SemHiTok [v1](https://arxiv.org/html/2503.06764v1#S4) → [v2](https://arxiv.org/html/2503.06764v2#S4) | **转入重要评测修订，不继续等待判断是否只有引文。** [Table 1](https://arxiv.org/html/2503.06764v2#S3.T1) 真增两个 FQGAN 外部基线：256 分辨率、256 codes、多码本 PQ，rFID .94/.76；作者自己 1.10/1.24 的两行不变，不能借外部对照推同预算总体胜负。[Table 3](https://arxiv.org/html/2503.06764v2#S4.T3) 把 GenEval Overall 换成 GenAI-Bench Basic/Advanced，且同名 MJHQ30K 的作者 gFID 从 11.0 改到 9.4；生成评测不是只变引文，未披露足以归因这次改数的等配置控制。Tables 4–5 码本消融读数保持。请只投影新证据及条件，不重报 tokenizer 主机制。 |
| 停点 #684 TokenSim [v1](https://arxiv.org/html/2503.08415v1) → [v2](https://arxiv.org/html/2503.08415v2) | **关闭论文修订重复；制品首发不作为候选。** 可见论文仅新增作者摘要向官方仓宣告代码可用，主文不变；[官方 GitHub Releases](https://github.com/pku-lemonade/TokenSim/releases) 无 release，[main 历史](https://github.com/pku-lemonade/TokenSim/commits/main/) 可读 03-19 的 `init`（`3a0da97`），提交日期不能证明 repo 转公开时间或链接当时所指冻结树。官方 repo REST 一次 HTTP 403、剩余 0，未续试；已确认当窗存在作者公开可用性说明，但不把现树或提交元数据冒充当窗制品实证。若以后找到能钉住公开窗口和文件树的当时 release、归档仓页或 GitHub 服务公开事件，只定点重开 artifact，不重算论文日期。 |

剩余可执行：作者把上表六项窄差额写入其正式证据和日报、判 Books 与移除原两项误报，再对实际投影做独立回读；其他来源/代表排除仍按本日总验收边界处理。不是报告 DAY；本段仅写本独立回执。

## 日级回读：证据和书稿通过，当前稿待终态同步

复核者：独立 Codex（非本日作者）。当前 [README](../../21/README.md) 实读 SHA-256 `eda8b83e732a738f5e2c925d5a9952f87e5bfade3190052a191e1cb517ea69ba`。**当前稿尚不签 DAY：§2/§5 仍有下列可执行投影，正式证据和书稿不重审。** 本回执不改日期、状态、Books 或索引，不重试限流/验证渠道。

### 实际证据与书稿

- §3 的 39 个唯一材料与 §4 的 39 个证据段逐项一一匹配，日期均仍为 03-20。继承前 33 项正式回执：原有两项家族差额与新增六项合共八项“不重复评分”。四段整合（Ch66 评分口径、Ch23 旧配对、Ch66 测量域、Ch5 候选诊断）与四条唯一 marker、实际 POST 和 §3 链接一致；另有 1 项已有覆盖、34 项仅报告，无待写 Books。
- **新六项的 §3/4 投影及仅报告判定通过。** Active Exploration 仅固定池选择、历史标签与代理评价，现 [Ch34](../../../../../books/part-04-training-system/34-dpo.md#L262) 已分配对资格、来源和总成本；Chat Calibration 的 5-shot 反侧不改 [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) 的排序/校准/放行分责。SC-VLA 的 FR3 和 RLBench 未隔离实机回写，不能改 [Ch26](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#L14) 控制权或安全验收；ReAttention 的同批 TTFT 与不同 batch 容量吞吐不改 [Ch43](../../../../../books/part-05-inference-system/43-prefill.md#ttft-不等于-prefill-kernel-time) 实测净收益要求。AVQA RL 是名义/实用样本数纠错，现 [Ch27](../../../../../books/part-04-training-system/27-data.md#collection-protocol-为什么先于-filtering-定义数据) 已分采集协议与实际人口；SemHiTok 新基线及生成评测变更不能归因码本，不改 [Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#按消费者分配信息与容量) 分开重建/生成/理解的验收。Agent-R/EXAONE Deep 已正确不重列。
- 本次 V3 报告格式检查通过；不代状态同步后的作者再跑或本日语义验收。

### 来源与停止范围

- **arXiv。** 继承实页 SHA、409 New／63 Cross／306 Replacement；核语言/训练、加速/并行、多模态/控制及 Agent/RAG/评价四路实际筛选、三批具名裁决和 13 个具名 Replacement，未把 778 项变成逐篇队列。代表排除承接 #281 观点、#387 与 #472 范围、#321 增量不足，及 #10 撤回信号、#123 同族、#268/#352 具体证据不足的回执。补核其余四个修订排除：Speculative MoE 只降格 CPU SKU 与高速链路文字，表仍列同 GPU/链路预算，不推实际设备变更；Predictable Scale 相关工作修改，不改六表与核心公式；Pruning Redundant Retrievals、Tapered Off-Policy REINFORCE 的可见正文分别 60/106 段与表 7/2 个，两版投影一致，未比较图像位元。不为这些代表重查全榜。
- **实际机构切片。** OpenAI 历史九卡的头两项为当窗音频与 03-10，和官方原发/已有 RSS 记录相配；Anthropic 实读 Research、后置 Engineering（242,274 B，含 03-20 Think Tool）与 News 原档原字段，Web Search 16:24Z 在窗外；同 slug Frontier Red Team 与既有归属的冲突只留去重和日期判据，不重收、不触及攻防细节。Google 月 Blog 精确两条由 03-21/18 相夹：Load Balancing 是旧 SPAA 通用随机到达结果，Pixel Watch 是特定医疗检测，均不采；DeepMind News/Publication 切片保原停止。Qwen Blog p3 的 03-24/06 成立；Kimi 原日志/两具名仓只签所列切片。MiMo 从小米季度原件 p3 定位 4 月首支，时间不适用。
- **Meta 有具体新增停点。** 实读 [官方 Publications 同一筛选器 p9](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=9)：日期排序中 03-24 与 03-17 reWordBench 相邻、无 03-20 卡，和之前全局搜索及 03-20 Research 实档交叉。该官方论文切片可标已检查，不外推未载渠道。Google Research Publications 的 15 个展示卡不是历史逐日列表；DeepSeek 03-30 官网实际 gzip 19,103 B 及 API/具名 release 只覆盖已知部分。Z.ai、ERNIE、MiniMax 维持已查现入口/具名片段和无当窗历史目录的边界。Hunyuan 用户暂停。均不作零遗漏。
- **Seed ID 216 只隔离实质差额的日期，不重新报道旧工作。** 复算实际论文数组 15 项、技术数组 17 项；03-20 唯一 [官方 Multi-Reward 卡](https://seed.bytedance.com/en/public_papers/multi-reward-as-condition-for-instruction-based-image-editing) 下载指向无版本 `/abs/2411.04713`，没有把附录固定到该日。精确 [v1 §6](https://arxiv.org/html/2411.04713v1#S6) 已有人评 Table 3 与旧消融，读数与 v2 相同；但 [v2 附 C.2/Table 8](https://arxiv.org/html/2411.04713v2#A3.SS2) 真增相同 0.32M 数据下比较有/无多奖励条件，不能写成“没有实质版差”。v2 提交 03-20 00:04:47Z 晚于本榜批次截点，目标榜无该 ID；引用元字段与提交日期相同，不能替公告。同期带日期精确版未取得，[正式会议原页](https://proceedings.iclr.cc/paper_files/paper/2025/hash/cc82fe357440ce3f43e1939f4f795478-Abstract-Conference.html) 给作品身份无这一附录的首公开日，具名 OpenReview 论坛返回验证，历史下一官方榜可用性请求 TLS 未取回。不要复试验证/限流；只有官方榜、同期官方定版正文或有公开日期的会议修订记录把该消融绑定窗口时才重开。本窗不采用这个差额、不增候选、不改原日期。

### 作者可执行的终态同步

1. §2 把 arXiv 由“待核”改为已检查（有界 New/Cross 与 13 个具名修订），Meta 补官方 p9。增加实触发的 `SRC-OPENREVIEW` 一行：此前 SkyLadder / MMDT 的具名范围和已存在的验证限制、本次 Seed 同族及历史定版未得；不要写整个会议均查或新一轮任务。
2. §5 将 Google Research Publications、Z.ai、ERNIE、MiniMax 的历史目录及 Seed ID 216 精确版首次公开放入真正外部保留，沿用 TokenSim、DeepSeek 与混元授权边界；可直接指向本回执的具体恢复条件。保留 Anthropic 同族日界冲突，不改变既有归属。去掉“继续第二轮具名”与“六项投影待回读”等已经完成的工作。
3. [EVIDENCE_3](EVIDENCE_3.md) 中 CMCL、BigO、Inside-Out 三段末尾仍写“尚需/待写前与写后”；将这三句同步到已经通过的实际 POST 与位置，正文 §4 链到当前事实，不改论证或历史 PRE/POST 回执。

除这三类作者终态同步，未发现需要新增主题扫描、重试渠道或重审已通过候选的确定动作。同步后只看实际改动与 V3，再签 DAY。

## 03-21 独立 DAY 验收

复核者：独立 Codex（非本日作者）。

结论：通过

验收窗口为北京时间 2025-03-20。对读上节只剩的三组实际改动；本次核到的 [日报稿](../../21/README.md) SHA-256 为 `815e00947df8745bebb34ea16ea4e98a7676ace561e361771f72454eb217793c`，是作者同步完成状态前的版本。其余独立证据、代表排除、来源实读和四处写后结论继承既有回执，不重做。

- **来源与终态：** §2 的 arXiv 已限定为四路 New/Cross 与 13 个具名修订，Meta 已落官方 Publications p9 的相邻日期卡，OpenReview 已落实际具名触发及受阻边界。§5 只留具体外部保留及重开条件，Seed 的实质版差与未证归属分开，TokenSim/DeepSeek 等未补成正证，Anthropic 同族日期未移动，混元仍暂停。这些限制不是覆盖通过或零遗漏保证。
- **证据与 Books：** CMCL、BigO(Bench)、Inside-Out 在 §4 和 [EVIDENCE_3](EVIDENCE_3.md) 已同步到已签 POST 的 Ch23 L296、Ch66 L175、Ch5 L555；证据层保留近似、经验测量域和离线诊断边界。复算 §3/4 仍为 39 项一一配对、均为 03-20，八项同族证据差额不重复评分；四处实际整合、1 项已有覆盖、34 项仅报告。
- **验证：** 独立运行 `python3 scripts/validate_research.py --report papers/2025/03/21/README.md`，1 份 V3 通过；本地引用目标检查通过。无剩余可执行的来源、证据或 Books 工作；不重开无具名扫描、不重试限流或验证。

作者可同步日报状态“完成”及 §6 的独立通过结论，并在状态同步后复跑 V3。此回执只写本日 `INDEPENDENT.md`。
