# 2023-07-08 Daily：首批独立准入、证据与 Books 回读

复核者：Dalton（非 [07-08 日报](../../08/README.md) 与 [发现记录](DISCOVERY.md) 作者）。

范围：仅五项首批候选、三条例外题名样本、OpenAI 与 Google 两个有原件的机构判断，以及相应 Books 差额。五项准入、当前分数和限定证据均通过；FoT 的实现分支与题名排除的两处描述须按下文同步。建议 Ch44、Ch22 各保留一个可写差额供协调人审具体拟文；未写入、未做写后复核，不签其余主题、机构全覆盖或整日。

## 窗口与题名排除

- 目标窗为北京 2023-07-07，UTC `[2023-07-06T16:00:00Z, 2023-07-07T16:00:00Z)`。独立取 [00:29:50Z](https://web.archive.org/web/20230707002950id_/https://arxiv.org/list/cs/new)、[01:10:06Z](https://web.archive.org/web/20230707011006id_/https://arxiv.org/list/cs/new)、[04:18:18Z](https://web.archive.org/web/20230707041818id_/https://arxiv.org/list/cs/new) 三份回放。第一份仍是 Thu 6 Jul，499/68/291，未见五个 ID；后两份为 Fri 7 Jul，260 New、36 Cross、188 Replace，484 个唯一 ID 且组内顺序一致。逐组 ID 以换行连接（无末尾换行）的 SHA-256 前缀为 `dbfad424c9a5d2a4 / 53d79bdfe326f313 / 8923d294c8202079`，与发现记录一致。五个精确 v1 均在 New。抓取秒是回放证据上界，不是精确切榜或作者首发秒；不把榜单总数当待逐篇深审量，未用 Catchup。
- **三条普通范围排除通过。** 实读当期榜的完整摘要，未扩到全文：New #24 [2307.02578](https://arxiv.org/abs/2307.02578) 是商品**需求预测**，把图文和时序特征用于领域冷启动，非库存决策或通用多模态模型训练证据；#209 [2307.03039](https://arxiv.org/abs/2307.03039) 是画作**真伪鉴定**，比较 Swin 与 EfficientNet 在不同对照集的结果，非通用视觉机制；#238 [2307.03119](https://arxiv.org/abs/2307.03119) 是金融**多订单执行**，非资产组合。其意图交换和动作归因确有局部 MARL 机制，但受单订单代理、成交目标和历史市场回放限定，摘要未给出可迁移到本库 LLM Agent 协调或系统边界的证据。排除理由是贡献边界，不是含有 Transformer 或多智能体就收/不收。

## 五项确版证据

### New #8 mPLUG-DocOwl v1：5 分，标准通过，维持仅报告

[v1 §§3.1–3.3、4.1–4.3](https://arxiv.org/html/2307.02499v1#S3)：源自 mPLUG-Owl，视觉 encoder 和语言底座权重皆冻结。第一阶段仅文档数据、10 epochs，训练 visual abstractor 和语言侧 LoRA；第二阶段仅 LoRA、3 epochs，并引入且上采样通用多模态与纯文本指令。所控制的是**可训练模块与数据人口**，未隔离先后阶段、训练量及数据混合的单独因果。

Figure 3 的 LLMDoc 是五类各 20、共 100 个样本；DocOwl 的 A 为 37，仍有 C/D。DUE Table 1 的 DocVQA 62.2 低于 Pix2Struct base 72.1，同表 InfoVQA 都为 38.2；OCR-free 是输入路径，不是读字可靠性保证。[作者年表](https://github.com/X-PLUG/mPLUG-DocOwl#news)把 07-07 写为报告/评测集，07-10 才列 demo，10-13 列训练数据与模型开源；不将这三类事件并称同日权重发布。模块冻结与两阶段配方保留作局部证据，不提新 Books 机制，也不将作者机构/项目等同 Qwen 发布。

### New #44 SkipDecode v1：7 分，深入通过，Ch44 有一处长期差额

[v1 §§2.1–2.4、Figure 2/3](https://arxiv.org/html/2307.02628v1#S2)：在同一序列位置统一整批的计划，随生成位置推进，让运行的**层集合**嵌套收缩。保留固定低层 warmup、跳过中间部分、保留上层后缀，不是让较晚 token 都从更浅层离开，也不借用旧 token 的别层 KV。若不补算，当前 token 要运行的每一层必须已物化所有可见历史 token 的同层 KV；只让层数变少、但重新启用先前被跳过的层，并不满足它。本方法的固定 warmup 与嵌套后缀才满足这一条件；已跳过的位置不能无代价转回全深度。

[v1 §3、Tables 2/4/5、§5](https://arxiv.org/html/2307.02628v1#S3)：实验使用完整网络处理 prompt；计划按 E2E 验证困惑度调参。CNN-DM、OPT-1.3B 的全深 24 层、ROUGE-L 29.5；目标 2× 行为平均 15.6 层、28.9，目标 3× 为 8.9 层、23.3。数字是目标、实际活跃层数与任务分，不授实测 TPOT/吞吐/SLO，也不是层数比可直接换算墙钟。Table 5 的固定截断基线支持 batching/KV，CALM-DEC 则是作者的单请求回填比较，不替原 CALM 或现代连续批做等负载实测；§5 明说加入新样本需要位置匹配。保角色、状态假设、微调/校准与质量退让。

**Books 判断：** `INFER-DECODE` [Ch44「Depth 与 Session 都可以成为 Decode State」](../../../../../books/part-05-inference-system/44-decode.md#depth-与-session-都可以成为-decode-state) 已说 early exit 会改分布、mixture-of-exits 后补上层可维持目标合同，下一段 FFN-SkipLLM 已保留各层 attention/KV；再下一段 CQIL 改变层所读状态。三者都不是以 Time/Depth 的执行层嵌套来**避免历史 KV 缺口且不补算**。建议只在 early-exit 后、FFN-only 前补一小段，写 position-tied/nested-set 是无补算的充分设计、适用同位置合批、状态回退需重放或保留全深版本；不得写成 exact speculation、任意动态合批或已证净加速。未批准尚未给出的逐字 PRE。

### New #60 Chiplet Cloud v1：6 分，标准通过，维持仅报告

[v1 §§3.2–4.2、Figure 7](https://arxiv.org/pdf/2307.02666v1#page=7)：把参数和 KV 放进片上 SRAM，换取更多低密度容量、芯粒互联与映射约束；硬件阶段以文献中的 7nm 设计等估算面积、功耗并筛热/布局，软件阶段以内核、TP/PP、通信和微批模型估算执行及 TCO，不是 Chiplet 晶片实测。[§5 Table 2、Figure 10](https://arxiv.org/pdf/2307.02666v1#page=9)：2K GPT-3 的最短延迟点 batch 1、0.81 ms、0.185 cents/1K tokens；成本点 batch 64、1.89 ms、0.018 cents/1K tokens，来自两套共同优化后的设计，并非只改 batch 的消融。Figure 10 的多头与 PaLM 多查询曲线连模型等都不同；不能独立归因到 attention 头制式。§6.1 对外价格引用租价和先前的 GPU/TPU 实现，不认作同台量测或实际成本报价。保“权重驻留之后 KV 和联通成本会移动工作点”，不改现有路线、不过度采用拟制倍率。

### New #252 Focused Transformer v1：7 分，深入通过，Ch22 有一处长期差额

[v1 §§3.1–3.3、附录 B.2–3 与 F](https://arxiv.org/html/2307.03170v1#S3)：同一文档当前合法前缀和前一块，连同来自其他文档前块的 KV，在所选 memory attention 层作**同一次归一化**。训练用可微前块表示，常规 next-token 目标仍在；不把外部数据库和离散 kNN 放在训练梯度中，也无逐 KV 人工相关标签或额外对比损失。负例只是文档采样得到的干扰，不是所有异文档内容永远无关。早期过多干扰会让模型忽略前段；[§5.6/Figures 7–10](https://arxiv.org/html/2307.03170v1#S5.SS6) 的 d=1 与 d=2→64、多文档 PPL 以及可微/MT 对照支持这个训练分支，不能由日程消融宣布同一最优 d；作者对 gate 与同归一方案的有限结果并无差异，不能转写成同一 softmax 独自提高效果。

**正文需明确分支。** 一般 FoT §3 / B.2 用 FAISS exact inner-product top-k，再与本地 KV 一起读；**§4.1 / App A.2 的 LongLLaMA 实验**改为对整个 memory 做 dense attention，并保留本地 RoPE、为远端 key 指定同一位置约定。[作者仓](https://github.com/CStanKonrad/long_llama#how-longllama-handles-long-inputs)也明确描述它用 memory cache + full attention，而非 repo 路径和 §4 实验分别采用 dense 与 kNN。§4.4 Table 2 是 3B/1B token/4K 续训对照：4K TREC 57.2→60.9、WebQS 18.7→21.0；FoT WebQS 8K 为 20.7，基线无 6K/8K 行。Figure 1 的 100K 94.5%、256K 73% 是另一个 3B/8K 微调 LongLLaMA 的合成单键，不借 §5 的小模型字典/kNN 条件，不签任意多文档、有界显存、近似检索或端到端提速。

**Books 判断：** `MODEL-LONG-CONTEXT` [Ch22「历史容量、读取竞争与任务利用」](../../../../../books/part-02-model/22-long-context.md#历史容量读取竞争与任务利用) 已有位置与背景竞争、softmax 稀释和 QK 整形；后文已有近期/远端读口共归一的实例。差额**只在训练时怎样让现有读取层经历可微的跨文档竞争**，不是再写共享分母、外置容量或 Top-k。建议紧接读取竞争/QK 整形段，在后面的 state-carried 干扰前补一小段，带无负例/过早强调负例的边界，分计训练跨批 attention、部署 dense 或检索和记忆驻留；长任务回归不合则保本地/显式检索对照。不将同 softmax 或指标外推为因果保证；等待具体拟文 PRE。

### New #254 Lost in the Middle v1：7 分，深入通过，维持已有覆盖

[v1 §§3.1–3.3、5.2、6，附录 D](https://arxiv.org/html/2307.03172v1#S3)：同一组文档改变含答案段的位置；另在 10/20/30 文档组改变干扰量，不混成严格只改长度。GPT-3.5-Turbo 20 文档第 10 位 52.9%，同版闭卷 56.1%；30 文档超普通 Turbo 的窗口，49.5% 是 16K 版本的另一配置，勿合报。问题置前后使 16K Turbo 的 300 简单键值对从最低 45.6% 到完全正确，但对真实多文档问答的总体位置趋势只小改。§6 另用实际 top-k 检索，召回增加后 reader 已近饱和；不把召回、可容纳长度和利用率当同一门槛。`AGENT-CONTEXT` [Ch75「为什么全塞进去会失败」](../../../../../books/part-07-agent/75-context.md#为什么全塞进去会失败) 直接载有原结论与固定排序反外推，且下邻多跳对照区分相对位置与证据组合；不在 Ch22 重写。

## 两个机构的关闭边界

- **SRC-OPENAI：关闭可见 RSS 及 Viable 准入判断。** 重新解析[官方 RSS](https://openai.com/news/rss.xml) 1,481 条的 `pubDate`，目标窗仅 [Viable](https://openai.com/index/viable/)（07-07 07:00:00Z＝北京时间 15:00）。正文是以 GPT-3/4 做客户反馈分析的采用案例，不披露改变模型/训练或推理设计的可核机制，不入候选。旧 `openai.com/research/` 的当窗精确 CDX 无 HTTP 200 回放；只能说已检查 RSS/具名文章，不能说 Research 历史目录有完备覆盖。取得同期精确目录或可定日的作者正文再定点重开。
- **SRC-GOOGLE-AI：关闭 July Blog 与 CodeVQA 去重，不关闭日级 Pubs。** 实取 [July Blog 月页](https://research.google/blog/2023/07/)日期夹界 07-06/07-10，07-07 [作者博文](https://research.google/blog/modular-visual-question-answering-via-code-generation/)直接指向同家族。博文的模块调用框架、GQA 空间子集约 30% 的提升与六月 [v1 §3、§4.6/Figure 3](https://arxiv.org/html/2306.05392v1#S4.SS6)相同；[Fri 9 Jun arXiv 回放](https://web.archive.org/web/20230609003346id_/https://arxiv.org/list/cs/new)已见 New #336 同 ID。不是七月新机制或另一已证技术版。[07-06 19:57:27Z 的旧壳](https://web.archive.org/web/20230706195727id_/https://research.google/pubs/)指向[07-07 01:49:27Z 数据](https://web.archive.org/web/20230707014927id_/https://research.google/static/data/publications-243d17e80d1366dfe061cf6ffd7d91f7df05ae13fae06f8f3301ba4b157ecbb0.json)，独立重计 15,017 个不同 `pk`，其中 295 个 `year=2023`，无统一公开日字段。DeepMind 旧 Publications 精确键无可读页；两份元数据都不能签“零篇”。恢复条件是可定日的同期出版档、可比较的近窗原始目录及相关确版，或具名官方技术正文。

以上为原件、现有章节与本批范围的审阅，不是代码运行、制品复现、Books 写后确认或整日签收。其余主题与 §5 继续项不在此回执范围。

## 两段窄位置逐字 PRE

非作者 Dalton 对照当前 owner 正文、实际左右邻段及 arXiv exact-v1 原件。两个落点通过；原拟文不原样签，**下列精确替换、其余原句保留、各在段末附一条家族注**的范围通过 PRE。此回执不批准改动现有邻段或扩大正文，不签 POST。

### SkipDecode：`INFER-DECODE` · Ch44

落在 [Depth 与 Session 都可以成为 Decode State](../../../../../books/part-05-inference-system/44-decode.md#depth-与-session-都可以成为-decode-state) 的 mixture-of-exits binding 之后、FFN-SkipLLM 段之前，置于原 binding 外。前者用补算满足目标输出合同；本段用执行层集合嵌套避免同层历史 KV 缺口；后者仅绕过 FFN，各层 Attention 仍写自己的 KV。三者不互证数值等价。

- 将「在完整 Prefill 后」至「并不满足条件」替换为：「完整 Prefill 后，只要仍可见的 KV 保持有效且未被丢弃，让 \(E_{t+1}\subseteq E_t\) 就能保证这一点。只保证层数减少并不够；新启用的层若缺少任何仍可见历史 token 的同层 KV，就仍须补算。」由传递性，对任何早先生成位置 \(s<t\)，\(E_t\subseteq E_s\)；只要执行时写了同层 KV，就有该项。不同的较小集合也可能是合法子集，例如 `{1,3,4}` 到 `{1,4}`；到 `{1,2}` 则在前一位置可见且没有第二层缓存时断链。嵌套是充分设计，不是滑窗或已有兼容状态下的必要条件，也不保证 KV 数值与原全深度路径相同。
- 将机制与合批两句替换为：「[SkipDecode](https://arxiv.org/html/2307.02628v1#S2)保留固定低层和一段可收缩的上层后缀，随位置推进扩大中间跳层。采用同一计划且处于同一生成位置的请求可以合批，但这不等于不同进度可以任意合批。」[v1 §§2.2–2.4、§5](https://arxiv.org/html/2307.02628v1#S2.SS2) 支持两个限定，不签现代服务里的任意连续合批。
- 将重新启用一句替换为：「若重新启用已跳过的层而缺少历史 KV，须沿目标路径重放同一前缀，或切回这个前缀已有的完整目标路径状态，不能借用别层 KV。」将末尾「输出合同变严时保全深度」替换为：「要求原全深度输出合同的请求，应从一开始保留全深度。」回退不能追溯修正已发 token；[v1 §3 / Table 4](https://arxiv.org/html/2307.02628v1#S3) 支持原稿保留的活跃层数—任务质量取舍，不授实测吞吐、时延或服务 SLO。

段末家族注：`<!-- source-family:SF-2023-ARXIV-2307-02628 -->`；正文链接锁定 v1。

### Focused Transformer：`MODEL-LONG-CONTEXT` · Ch22

落在 [历史容量、读取竞争与任务利用](../../../../../books/part-02-model/22-long-context.md#历史容量读取竞争与任务利用) 的 Sirens/LYRA 段后、「以后不再读某份历史」的 source/state 干扰段前。左邻改变读取时的打分，且微调整个末 block；本段的差额是训练时给选定读取层加入可微的跨文档竞争。右邻讨论可屏蔽的原 source 与已携带信息的状态，两者不能被这里的读取训练替代。

- 首句替换为：「除了改变推理时使用的相似度函数，也可以在训练时让读取层遇到干扰。」将「历史表示可微，仍用普通 next-token loss」替换为：「这些前块的 KV 在当前训练步编码并参与反传，仍用普通 next-token loss」。[v1 §3.2、附录 B.3 式 (2)](https://arxiv.org/html/2307.03170v1#A2.SS3) 支持当前块合法前缀与两类前块共享一次归一化；异文档干扰来自采样，不是逐条标签，训练不调用外部记忆库或离散 kNN。这里的可微只覆盖训练步内的前块，不包括部署中累计的历史。过早加入太多干扰是作者观察到的退化倾向，不签统一负例日程；长短任务回归是工程验收条件。
- 将部署及计费句替换为：「部署时，一般 FoT 对外部记忆库按内积做精确 top-k，再与本地 KV 一起读取；LongLLaMA 实验则在所选记忆层以密集 Attention 读取整个记忆库。训练跨块计算、部署检索或密集读取以及状态驻留须分别计费。」[v1 §3.1、§4.1、附录 A.2 / B.2](https://arxiv.org/html/2307.03170v1#S4.SS1) 区分这两条路径；「外部」不是 CPU、磁盘或卸载结论。保留原末句的单键与多文档推理区别，以及本地窗口和显式检索对照；不由单键、困惑度或有限下游对照推出通用收益、恒定容量或实机延迟。

段末家族注：`<!-- source-family:SF-2023-ARXIV-2307-03170 -->`；正文链接锁定 v1。Books 由主协调写入，实际正文、家族注与完整邻接留待独立 POST。

## 两段窄位置独立 POST

复核者：Dalton（非 Books 写入者）。结论：**Ch22 通过；Ch44 数学、证据、邻接和家族注通过，当前落盘段因公式分隔符未通过写后验收。** 仅复核这两段，不签整日。

两段均逐句核对 PRE、实际正文与 exact-v1；家族注均仅一处、位于本人段末。逐章从读回文本移除新增段及其后一个分隔空行，再与 PRE 前章文件做 SHA-256 比对，余下字节完全相同。以下段 SHA-256 针对落盘单行（含末尾换行），不覆盖后续改动。

- **Ch44 / `INFER-DECODE`**：[Depth 与 Session 都可以成为 Decode State](../../../../../books/part-05-inference-system/44-decode.md#depth-与-session-都可以成为-decode-state) 第 187 行，`SF-2023-ARXIV-2307-02628`，段 SHA-256 `4a34597e9196ffed48631b47455e622d59927bfc29f4b0592a432d157f137eca`。左侧 mixture-of-exits 仍以补算维持输出合同，新段在其 binding 之外；右侧 FFN-SkipLLM 仍保各层 Attention 的 KV 写入。新段准确区分完整 Prefill 后用嵌套执行层保证有效同层 KV 仍在、同位置同计划合批、缺项时沿目标路径重放或回到同前缀已有状态；从开始就要全深度的合同与运行中的状态回退没有混写。[SkipDecode v1 §§2.1–2.4](https://arxiv.org/html/2307.02628v1#S2)、[§3 Table 4、§5](https://arxiv.org/html/2307.02628v1#S3) 确认它只采用计算—质量取舍，没有把活跃层数写成实测吞吐或时延。
- **Ch44 待改仅一处排版**：对该实际落盘段运行 CommonMark 解析，4 处 `\(...\)` 的分隔符均被当作括号转义，集合式留下裸 `\subseteq`。按 [GitHub Markdown 行内公式规范](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/writing-mathematical-expressions#writing-inline-expressions)，主协调只需把四处定界符改为 `$...$`，保留公式内容、原句、家族注和邻段；改后只重核这一段的定界符和无其他差异。未在 GitHub 页面做浏览器渲染验证。
- **Ch22 / `MODEL-LONG-CONTEXT`**：[历史容量、读取竞争与任务利用](../../../../../books/part-02-model/22-long-context.md#历史容量读取竞争与任务利用) 第 199 行，`SF-2023-ARXIV-2307-03170`，段 SHA-256 `b486cfd3c63162775d27d022b0a83e69dad0e4ccc4f5e051cfd87473a679f478`。左侧 Sirens/LYRA 仍写打分整形且注明微调整个末 block；新段只增加训练时跨文档竞争，右侧仍独立说明后层屏蔽 source 也不会抹掉已传入的状态。读回与 PRE 一致：[FoT v1 §3.2、附录 B.3 式 (2)](https://arxiv.org/html/2307.03170v1#A2.SS3) 支持前块 KV 在当前训练步参与反传及普通 next-token 目标；[§3.1、§4.1 和附录 A.2](https://arxiv.org/html/2307.03170v1#S4.SS1) 区分精确内积 top-k 和 LongLLaMA 所选记忆层的密集读取。正文未推定硬件放置，分计训练、部署读取和驻留，保留单键与多文档推理的验证边界及原路径对照。

### Ch44 格式差额复核

复核者：Dalton。**通过，关闭 Ch44 的 POST 排版待改项。** 实际第 187 行的四处公式已改用 `$...$`，本地 Markdown 解析器启用行内数学后识别出四个公式，内容依次为 `E_t`、`t`、`E_t`、`E_{t+1}\subseteq E_t`。仅将这四对分隔符反向还原，所得段与整章的 SHA-256 均与上次 POST 快照一致，确认没有其他正文、家族注或邻接改动。现段 SHA-256（含换行）为 `28a9216e302bbc50190ec697506341de2f7a5e6803c7b5d93f1bb41ff30d69ef`。本次只复核 Ch44 格式差额，不重开技术 PRE、Ch22 或整日验收。

### Review notes 行政差额复核

复核者：Dalton。**通过。** 两条记录都是对应章末 `Review notes` 的首条，锁定证据确版并链接本回执的实际 POST： [Ch44](../../../../../books/part-05-inference-system/44-decode.md#review-notes) 指向格式补核闭环，只记有有效同层历史 KV 时的层集合条件，不采等价输出、任意合批或服务性能；[Ch22](../../../../../books/part-02-model/22-long-context.md#review-notes) 指向两段独立 POST，只记可微跨文档训练竞争及两种部署读法的区别，不外推单键实验。两处链接和锚点均有效；[日报 §3](../../08/README.md#3-候选与判断) 两条「整合」分别指向 `INFER-DECODE` 与 `MODEL-LONG-CONTEXT` 的实际章节锚点。移除新增 note 及其分隔空行后，两章与各自已验收版本逐字节一致。本条不重审 Books 正文，不签整日。
