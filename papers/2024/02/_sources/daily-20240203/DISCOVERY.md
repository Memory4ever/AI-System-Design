# 2024-02-03 Daily：来源与筛选

来源窗是北京时间 2024-02-02（UTC `[2024-02-01 16:00, 2024-02-02 16:00)`）。本文件只记录 02-03 这份历史日报；首批准入与后续证据分开，不是验收。作者 2026-12-04 执行。

## arXiv 公告原件

[arXiv CS 新公告快照](https://web.archive.org/web/20240202050737id_/https://arxiv.org/list/cs/new)；用户提供只读缓存 `/private/tmp/asd240102-boards/20240202-20240202050737.html`，实读 1,283,345 bytes、SHA-256 `c9751c347d97f9bfa7b9382e57353d100ee12ba4f74bd596360fe5bea3cd2086`。正文标 01-31～02-01 收件、`announced Fri, 2 Feb 24`，三个段标题一致；页首与页尾均为 1–643，页面容量 2,000。按 h3/dl 锚点独立机械复算 New 379（#1–379）、Cross 49（#380–428）、Replace 215（#429–643），643 个 ID 去重仍是 643。直接公告与收件区间分开，缓存文件名不作归属证据。宽表只在注册表的 12 分类和主题范围用来发现相关题名、之后读具名完整题摘，不把全部 643 篇派成待办；不使用 Catchup。

## 首批准入校准

以下 8 项均已从同页按榜号读具名题摘；安全项只作身份和边界判断。请独立核题摘、准入理由和早稿/范围约束，后续证据与 Books 不继承这里尚未取得的通过状态。

| 榜号 / 材料 | 作者初判与要核的命题 |
| --- | --- |
| #227 [EE-Tuning v1](https://arxiv.org/abs/2402.00518v1) | 拟入。全量重新预训练是支持早退出的高成本旧路线；固定预训基座再补 exit layers，借 3D 并行调整成本归属。要分别读训练可扩展性、同质量退出收益与动态 decode 成本，不以训练节省代服务加速。初始 owner `INFER-DECODE` 或 `TRAIN-PIPELINE-PARALLEL`，按最终采用命题定一处。 |
| #229 [Transformer Expressivity v1](https://arxiv.org/abs/2402.00522v1) | 拟入。用稀疏的长历史函数类区分位置编码、头数与层深能承担的逼近，可能修正“容量越大即可无条件读更远”的理解；要核假设和误差，不当训练可学性或 serving 证据。owner `MODEL-LONG-CONTEXT`。 |
| #319 [Transforming and Combining Rewards v1](https://arxiv.org/abs/2402.00742v1) | 拟入。单一奖励的单调变换保持排序却可改变优化梯度和多目标补偿；作者把部分奖励转成概率语义再组合，需核合取条件、校准和反侧，不能当真实独立监督或安全保证。owner `TRAIN-RLHF`。 |
| #344 [Formal-LLM v1](https://arxiv.org/abs/2402.00798v1) | 拟入。自动机约束生成计划并与栈接口结合；要把语法接受、工具输入前置条件与真实任务成功分开，不能从计划合法批准物理执行。owner `AGENT-PLANNING`。 |
| #374 [LLM Evaluation by Data Compression v1](https://arxiv.org/abs/2402.00861v1) | 拟入。以同来源时间切片和无损压缩代替仅凭 prompt 问答排名；同一来源跨截止日差只能作代理，需核各模型训练时间披露、tokenizer、上下文与域漂移，不断言已污染。owner `PLATFORM-EVALUATION-SYSTEM`。 |
| #115 [LVLM Hallucination Survey v1](https://arxiv.org/abs/2402.00253v1) | 排除。完整题摘是已有定义、成因、基准和缓解路线的综述，没有新对照或修正某项设计的直接证据。 |
| #14 [W4A16 SplitK 工作分解](https://arxiv.org/abs/2402.00025v1) | 相关但不能仅凭 New 当首公开；[Meta 更早的厂商页](https://ai.meta.com/research/publications/accelerating-a-triton-fused-kernel-for-w4a16-quantized-inference-with-splitk-work-decomposition/)显示 01-09 且同核心 A100/H100 结果。需比厂商所指正文与 exact v1，若不能取同期版本则只隔离日期；仅具体窗内技术或实验差额才可能重开。 |
| #262 [Vision-LLM 风险研究 v1](https://arxiv.org/abs/2402.00626v1) | 安全边界排除复核样本；只登记身份和所涉输入风险，不提取、复述或测试攻击生成方法。 |

首批之外继续恢复 Ai2 #359 OLMo、#82 Dolma 的在窗事件及此前开放物、Google Imagen/Bard 的发布级证据，继续到期机构和公告其余主题。确切入选与审阅不由首批规模决定。

**独立准入回执（用户，非作者）。** 已读原榜完整题摘 #227/#229/#319/#344/#374，同意五项各自差额准入；同意 #115 综述过滤，#14 有同源窗前公开线索、等待精确版本差而不当首发，#262 仅范围排除、不引操作。只复用该次准入，不延伸为证据、Books 或整日验收。用户另提 #449：原榜是 [2209.06458](https://arxiv.org/abs/2209.06458) 家禽加工线的离散事件仿真（FOODOPS 2022），题名和分类足以关闭范围，不作为待审论文或安全试验。

## 机构补查与来源停止点

[CS 原榜 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20240202&to=20240202&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Cdigest&output=json) 实返 `20240202050737 https://arxiv.org/list/cs/new LYY5VL6NHBVVECKEW3MVIUL3MYYQQHFN`，支持上面的本窗页面定位；分类口径依据正文而非 CDX 时间。

| 入口 | 本轮实际证据与不外推范围 |
| --- | --- |
| OpenAI | [官方 RSS](https://openai.com/news/rss.xml) 共 1,444 个 UTC 可解析字段，跨度 2015-12-11 至执行日相邻 2026-12-03。最接近本窗的是 UTC 01-31T08:00 和 02-13T00:00，本窗 0。[Research 窗前](https://web.archive.org/web/20240131194027id_/https://openai.com/research)／[窗后](https://web.archive.org/web/20240203221956id_/https://openai.com/research/)实取各 339,276 bytes，[Blog 窗内首次](https://web.archive.org/web/20240201211653id_/https://openai.com/blog)／[后一次](https://web.archive.org/web/20240202075307id_/https://openai.com/blog/)实取各 163,992 bytes，均筛出 21 条 Research/Blog 子内容路径，同入口两次路径集合差均空；仅看可见切片，不复读范围外的旧条目，不作站级零命中。 |
| Anthropic | [窗内 News](https://web.archive.org/web/20240202053334id_/https://www.anthropic.com/news) 206,007 bytes，63 个不同的 /news/ 或 /research/ 内容路径；[Research 窗前](https://web.archive.org/web/20240131175852id_/https://www.anthropic.com/research) 98,272 bytes，[窗后](https://web.archive.org/web/20240205172420id_/https://www.anthropic.com/research) 98,298 bytes，各显 32 个内容路径。检查只覆盖这两个历史入口的可见切片，不把目录视为所有子专题或短期换页的证据。现 [Newsroom](https://www.anthropic.com/news?subjects=alignment)具名列表跨 2023-12-19 API 说明与 2024-02-16 选举风险，本窗搜索未恢复相关技术原件。 |
| Google | [Imagen 2](https://blog.google/innovation-and-ai/products/google-imagen-2/)、[Bard](https://blog.google/products-and-platforms/products/gemini/google-bard-gemini-pro-image-generation/)、[ImageFX](https://blog.google/innovation-and-ai/products/google-labs-imagefx-textfx-generative-ai/)三个官方页面同样的带时区 `datePublished` 为 UTC 02-01T15:00，属北京时间 02-01 23:00，不凭现站修改时间或厂商只显示的日期移到本窗。[Pubs](https://web.archive.org/web/20240202191750id_/https://research.google/pubs/) 最近回放在右界外（UTC 02-02T19:17:50，196,312 bytes），实得 15 个 /pubs/ slug，定点如 [StreamVC](https://arxiv.org/abs/2401.03078)、[Conformal Language Modeling](https://arxiv.org/abs/2306.10193)、[Chain-of-Table](https://arxiv.org/abs/2401.04398)均是旧身份，不因快照位置给新日期。另核 [REVEAL](https://research.google/pubs/a-chain-of-thought-is-as-strong-as-its-weakest-link-a-benchmark-for-verifiers-of-reasoning-chains/)，同原榜 #240，不算第二条；日期受具体早稿线索影响。 |
| Meta | [Research 左](https://web.archive.org/web/20240129125156id_/https://ai.meta.com/research/) 239,407 bytes、[右](https://web.archive.org/web/20240205082526id_/https://ai.meta.com/research/) 242,318 bytes，均 6 个相同的精选论文指向 Research Facebook，非当日全集；UTC 01-28～02-05 的 Blog 和 Results 具名过滤 CDX 无 200。#14 的 [Meta 原页](https://ai.meta.com/research/publications/accelerating-a-triton-fused-kernel-for-w4a16-quantized-inference-with-splitk-work-decomposition/)明列 Jan 09 且同核心结果；原页所指 CDN PDF 返回 403 不绕过，同 URL 同期 CDX 未有可核旧全文。本窗公告无法给全球首公开翻案。 |
| Qwen | [团队 RSS](https://qwenlm.github.io/blog/index.xml) 44 个时间，UTC 01-25T05:33 与 02-04T05:33 跨窗，窗内 0。[Qwen1.5 团队发布](https://qwenlm.github.io/blog/qwen1.5/)标 02-04，不将后来显示的制品回填；仅关博客切片。 |
| DeepSeek | [旧 /news](https://www.deepseek.com/news/)同期 CDX 空。Coder [说明](https://github.com/deepseek-ai/DeepSeek-Coder/commit/5ca49c93b1b5b89979ff5a99c5fdb1f97ff81983)和[演示](https://github.com/deepseek-ai/DeepSeek-Coder/commit/ba9525ba144f0104f53ef3283f7843b3d3de600c)分别在 UTC 02-02 02:42:46、03:01:06 把硬编码 32021 改为 tokenizer 给的 EOS；只在代码/说明生效，不证明模型、权重或终止机制重发。Coder 09:39:07 与 [LLM 09:40:51](https://github.com/deepseek-ai/DeepSeek-LLM/commit/4745a5e5d5a803ee51996aaadd5564ee11a2c28a)只换/补原论文链接，MoE 窗查询空。逐个提交 API 限流后停止 API，公开固定 commit patch 足以核变更；不从具名仓覆盖全站。 |
| Moonshot | [官网博客](https://platform.kimi.com/blog)最旧可见 2024-05-29，原站 [changelog](https://platform.kimi.com/blog/posts/changelog)虽现可到 2024 年晚些时候，不进入本窗。旧域根、/blog 同期 CDX 空；缺早期 Kimi 长上下文技术发布正文。 |
| Z.ai | [Research](https://www.zhipuai.cn/zh/research)的“查看更多”前未到 2024，精确历史同路径 UTC 01-28～02-05 CDX 无 200。[ChatGLM3 提交](https://github.com/zai-org/ChatGLM3/commit/f5a1b8c28d267261a7dc8f77eaa534e74c457d57) UTC 02-01T16:10:38：新增 int4 使用注释、仅 Hopper/Ampère 实测的声明、transformers/embedding 库等依赖下限与 jupyter_client 条目；无模型或 kernel 新机制，不把硬件注释扩写为其他 GPU 不兼容。 |
| Seed | [官方年度 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=0)使用页面 JS 的原生接口与字段。论文的 0→20→40 到 `has_more=false`，声明 52 而实返 0；博客同至 40 终点，声明 43、实得 2 项时间 UTC 2024-12-11T16:00:00、2024-10-11T10:04:28，本窗无返回。实返与声明分母不相符；默认路由结果不代表各地区全量，且 /en/public_papers 和 /en/research 没有同期可回放目录。只待缺失实体或具名正文，不记零。 |
| 百度文心 | [窗内旧产品页](https://web.archive.org/web/20240201164954id_/https://yiyan.baidu.com/)与[窗后邻界](https://web.archive.org/web/20240203112747id_/https://yiyan.baidu.com/)各 1,812 bytes，都仅「文心一言」壳、不含研究/博客 href。[千帆产品版本历史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/2lktec9ey)的 ERNIE-Speed-8K 初版 02-05 不回填，本窗研究目录仍缺。 |
| 小米 MiMo | [发行人 2025 Q1 公告第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)明示 2025-04 首个开源大语言推理模型 MiMo；[小米技术目录](https://tech.mi.com/opensource)同年列该模型，所以指定发布线在本历史窗不适用。 |
| MiniMax | [历史 API 站](https://web.archive.org/web/20240129143742id_/https://api.minimax.chat/) UTC 01-29T14:37:42 是 2,743 bytes 开放平台壳，无文档 href；中英文 Research 旧路由无本窗快照，现站所见后续模型不补 2024 目录。仅在恢复具名 ABAB 发布正文或同期列表时重开。 |
| Ai2（表外具名） | OLMo 的 [作者技术日志](https://allenai.org/blog/olmo-open-language-model-87ccfc95f580)标当地 02-01，技术报告 #359 以 exact arXiv 首次报告为采用对象，DOI 登记和作者 1B 固定模型卡版本的正文已到本窗，早 commit 不是公开证据。Dolma [2023-08-18 旧制品公告](https://allenai.org/blog/dolma-3-trillion-tokens-open-llm-corpus-9a0ff4b8da64)实读已有 Gopher/C4 过滤、Bloom filter 和数据混合；#82 只取新报告消融。 |

**初次写前协调（当时未改书）。** #227 `TRAIN-PIPELINE-PARALLEL` Ch38「Schedule Abstraction」主张先核依赖，现文不覆盖仅训练 stage-local 出口时后向跨段依赖可消失；拟一段说明冻结主干的前提、仍有前向激活和本段成本，并保原全量训练调度，不给早退分布或 SLO。#319 `TRAIN-RLHF` Ch31「从人群差异到多目标聚合」现文区别谁决定权重和逐项约束，拟一段加参考回答条件下的 log-sigmoid、单目标 pair 排序不等同政策目标、合取例的联合条件独立；不给产品安全门或真实人类偏好。两章原有 staged 变更不接管、不覆盖；实际窄授权见下。

<a id="books-pre"></a>

## 写前逐字提议

主会话（非本日报作者）独立回执：确版核 #227 §2.2 与部署阈值、#229 构造命题、#319 §§3–4/Assumption 1、#344 Table 1 (76%→100% 合法，Task 2 退化)、#374 Table 5；确认两主论点在现稿有窄缺口。此处记录原逐字提议，随后窄授权见下；不是整日验收。

**Ch38** [排程合法性段](../../../../../books/part-04-training-system/38-pipeline-parallel.md#schedule-abstraction-要先证明依赖合法再比较-bubble)之后、ZeroPP 前，原段和邻段均保留：

> 排程也会因训练目标改变而少掉一条依赖。若已有主干完全冻结，每个提前出口只读取本 stage 的中间表示，并用自己的损失独立更新，出口的反传就不必等待下一 stage 发回输入梯度。[EE-Tuning 首版 §2.2、图 3](https://arxiv.org/html/2402.00518v1#S2.F3)在这个条件下只保留 stage 间的前向激活传输；主干前向、本地出口的激活和反传，以及其他并行组所需的同步仍要计费。它省掉的是这条训练路径的跨 stage 反向依赖，不保证通信被掩盖，也不使浅层解码等价于完整深度。解冻主干或引入需要跨 stage 传梯度的损失时，须恢复相应的反向依赖，再比较排程。

**Ch31** [多目标聚合导入段](../../../../../books/part-04-training-system/31-rlhf.md#从人群差异到多目标聚合)之后、`Pluralistic Aggregation` 小节前，原段和邻段均保留：

> 单调变换能保住同一个 prompt 内候选回答的排序，却可能改变分差；当策略优化的是期望奖励并扣去 KL 惩罚时，旧排序并不保证两种奖励得到相同的策略。[一条 Bradley–Terry 分支](https://arxiv.org/html/2402.00742v1#S4)为每个目标选定参考回答，把相对评分差转成“胜过参考”的 log 概率。只有给定同一个 prompt 和回答后，各目标的“判好”事件条件独立，逐项 log 概率相加才对应“全部判好”的 log 概率；边际分数本身不能确定联合概率。参考回答或评分器变了要重验，人类偏好和必须满足的约束仍需独立检查，不能用聚合奖励代替。

<a id="books-post"></a>

## Books 窄授权与作者写后交接

主会话已独立对读以上两段、实际 owner、直邻和相应 v1 原件，仅批准这两段。Ch38 原稿照录；Ch31 改为严格单调递增才保证保持严格排序，并明确给定同一个 prompt 和回答后，各目标比较事件须**联合**条件独立才据此作合取分解，成对独立不足。

作者已重读落盘及直邻：[Ch38 排程段](../../../../../books/part-04-training-system/38-pipeline-parallel.md#schedule-abstraction-要先证明依赖合法再比较-bubble) L448，前为 L446 schedule abstraction，后为 L450 ZeroPP；[Ch31 多目标段](../../../../../books/part-04-training-system/31-rlhf.md#从人群差异到多目标聚合) L344，前为 L342 多目标导入，后为 L346 `Pluralistic Aggregation`（正文从 L350 起）。原邻段和既有暂存内容保留；此回执只是作者写后自读，实际写后仍待非作者复核。

<a id="author-screening"></a>

## 作者筛选、版本差分与重开点

本轮用 `large language / language model / transformer / long-context / KV / inference / train / pipeline / distributed / GPU / attention / exit / adapter / quantiz / reward / preference / calibration / attribution / agent / tool / retrieval / multimodal / vision-language / state space / latent / world model / audio / diffusion / scaling / code / pruning` 加相关同义词筛题名；再读候选与需要判断的邻近题摘。New #1–379、Cross #380–428、Replace #429–643 为搜索的边界，不是逐个全文验收队列。Cross #396、#427 的精确 v1 分别 UTC 02-01 02:15:59、18:16:04 提交；旧公告规则给当日名义下界 02-02T01:00Z，官方同 DOI 登记分别 02:11:45、02:24:53（`arxiv.content`、`findable`），完整约束区间在北京时间 02-02。采用首版，不移用 Soft-MoA 后来的会稿。

**原厂补检实际停点。** DeepMind p6 在 02-06 两项后读到 02-02 两项，再到 02-01 两项：[异构搜索空间 BO](https://deepmind.google/research/publications/45020/)限一般 HPO；[Fractal](https://deepmind.google/research/publications/48253/)、[Robust Agents](https://deepmind.google/research/publications/49666/)见下表；[Exploration](https://deepmind.google/research/publications/73001/)与 #182 同一论文，卡片只标 02-01 不提供更早当时全文，保 02-02 公告。Google Research [二月 Blog](https://research.google/blog/2024/02/)实读 02-06 TF-GNN 后两则 02-02：[Early Readouts](https://research.google/blog/intervening-on-early-readouts-for-mitigating-spurious-features-and-simplicity-bias/)回顾 [2310.18590](https://arxiv.org/abs/2310.18590)与 [2301.13293](https://arxiv.org/abs/2301.13293)既有两项，没有独立新实验；[TimesFM](https://research.google/blog/a-decoder-only-foundation-model-for-time-series-forecasting/)去重到原榜 #549 的 v2，只取原始版差，不采用 05-08 更新图或制品。

| 日期与阶段留项 | 已取原件、限制和精确恢复触发 |
| --- | --- |
| #14 W4A16 SplitK | 已核 01-09 的 Meta 同源官方页与 02-02 arXiv v1 的核/方向/原摘要数值一致；旧 PDF CDN 403，并未把现行链接日期写作旧全文可见。仅恢复可定时的旧版 PDF/公开记录，或能隔离窗内新增对照时，才核该差额。 |
| #240 REVEAL | exact [v1 §3、表 4](https://arxiv.org/html/2402.00559v1#S6.T4)有独立逻辑与来源两类标签以及逐步 evaluator 的对照，潜在准入；[Google Research 卡](https://research.google/pubs/a-chain-of-thought-is-as-strong-as-its-weakest-link-a-benchmark-for-verifiers-of-reasoning-chains/)指后来 ACL。具名 [OpenReview](https://openreview.net/forum?id=V8qau7Y2jL)遇验证，CDX UTC 2023-09-01 至 2024-02-03 未取到该论坛 200；官方数据仓提交接口 401，说明页没有可复查的早版时间。只有出现该 PDF/数据档的首个有日期公开版，或确证窗内独立新评测，才判归属；不以机构作者和年份代版本日期。 |
| #264 Cocco | [作者站](https://www.zhanhongtan.com/publication/asplos24/)标 August 2023，题名、机制和主要结果范围同 [v1](https://arxiv.org/html/2402.00629v1#S5.F11)；早站无可定时全文链接，ASPLOS 后发表与 arXiv New 都不能直接化解。同单核 1MB global/1.125MB weight buffer 的图 11 可测 GPT/Transformer graph partition 分界，但不能将 CNN 的表 1 上界当 GPT。只在核出定时旧版或本窗新模型/设计比较时重开。 |
| Fractal Patterns `2402.01825` | DeepMind 卡标 02-02 但只链接 arXiv，同一 v1 UTC 02-02T17:09:33 提交已出本窗，且本窗原榜未列；缺机构有日期的独立早版正文。不追认当日或迁移别日。 |
| Robust Agents `2402.10877` | DeepMind 02-01 卡只给后续 ICLR 正文入口；[官方论文集](https://proceedings.iclr.cc/paper_files/paper/2024/hash/44a2b9f7bf9aec3f1fa333ad875b0ee0-Abstract-Conference.html)不列早版公开日，具名 [OpenReview](https://openreview.net/forum?id=pOoKI3ouv1)需验证，arXiv v1 的 02-16 提交明显在窗外。只有同期可核会议版/公开回执时，才重开日期。 |

**代表排除与限域。** #47 EvoMerge 的完整题摘与作者版本说明仅提想法、未给比较或训练证据；#55 EPSD 的剪枝/自蒸馏评价是卷积视觉任务，原证据未验证所需基础模型训练/执行边界。#129 MEIA 的虚拟咖啡场景和 #192 提示转三元组的合成试验未提供与现有记忆/规划分工相异且可归因的检查。#181 ONE-SA 的通用加速器原文含 BERT 非线性模型、Xilinx FPGA 的设计验证，汇总异类设备/口径的能效比不取为 LLM 执行工作点。#292 只核代码生成安全研究范围，不提取利用或缺陷复现；#343 的物理动态规律发现和 #449 的加工仿真不通过领域用途引入主线；#293 仅收原有通用训练布局/硬件证据，不收材料预测。#373 改编已有 context 任务、少样本与 GPTQ 指标有局部变化，未据复测确定新评价口径可区分机制失败和命题难度；现阶段不作独立设计主张。无标题/题摘证据的主题不计候选，安全项不载操作。

| Replace | 精确差分与处置 |
| --- | --- |
| #484 [v1](https://arxiv.org/html/2305.13514v1)→[v2](https://arxiv.org/html/2305.13514v2)；#492 [v2](https://arxiv.org/html/2306.01879v2)→[v3](https://arxiv.org/html/2306.01879v3) | 前者增加 WMT22 与 Pegasus 摘要同表反侧；后者新增 ImageNet1K 和跨评分器，保 v2 已有语言先验扣除，均已投影。 |
| #540 [v1](https://arxiv.org/html/2310.01796v1)→[v2](https://arxiv.org/html/2310.01796v2) | LILAC/LLMParser 主表同数，原表 IV 的 61.2→90.8 GA 等被挪到 v2 表 3 并标相对增幅，采样覆盖细表移除，平均耗时对应一致。可复查的缓存差额不是新实验，不重收。 |
| #547 [v1](https://arxiv.org/html/2310.07713v1)→[v2](https://arxiv.org/html/2310.07713v2)；#549 [v1](https://arxiv.org/html/2310.10688v1)→[v2](https://arxiv.org/html/2310.10688v2) | 前者新增 continued-pretrain GPU-hours、Faiss 速度/召回和摘要条件；后者换 200M/语料规模、增加数据组与参数规模对比，不重报 v1 的不等长 patch。 |
| #548 [v3](https://arxiv.org/html/2310.09971v3)→[v4](https://arxiv.org/html/2310.09971v4) | AMAGO 正文较大重编，但取判定命题：v3 附录 Fig22 已有 Dark-Key-To-Door 同宽/层数替换 RNN 的长时域反侧，也已有较短时域反向结果；v4 Fig21 不当新增，三组已定位附录数值序列相同。 |
| #561 [v1](https://arxiv.org/html/2311.05085v1)→[v2](https://arxiv.org/html/2311.05085v2) | 核 review-then-rationalize 两版结果表数字保持，v2 附表 12 加既有语料的 entailment 分项摘要，只是 proxy 统计，不见新受控用户/验证器对照支持改设计。 |
| #569 [v1](https://arxiv.org/html/2311.16136v1)→[v2](https://arxiv.org/html/2311.16136v2)；#575 [v1](https://arxiv.org/html/2312.04916v1)→[v2](https://arxiv.org/html/2312.04916v2)；#601 [v1](https://arxiv.org/html/2401.07324v1)→[v2](https://arxiv.org/html/2401.07324v2) | 分别新增删改请求等待分布、单次早退输出与阈值的具体反例、ToolBench 实时工具评价；正文已按独立版差投影。只取防御性的服务一致/成本证据。 |
| #612 [v3](https://arxiv.org/html/2401.11864v3#S3.T1)→[v4](https://arxiv.org/html/2401.11864v4#S3.T1) | 旧任务列原值不变，缩写 ETD→MTD，聚合 AVG 分母按可见非缺值项而可不同；新增限制和伦理段，无新受控实验，不取外围行作同题数排行。 |
| #622 [v1](https://arxiv.org/html/2401.14895v1)→[v2](https://arxiv.org/html/2401.14895v2)；#623 [v1](https://arxiv.org/html/2401.15098v1)→[v2](https://arxiv.org/html/2401.15098v2)；#627 [v1](https://arxiv.org/html/2401.15316v1)→[v2](https://arxiv.org/html/2401.15316v2)；#635 [v1](https://arxiv.org/html/2401.16736v1)→[v2](https://arxiv.org/html/2401.16736v2) | 正文归一对照分别无文本差、标题单位变化、仅新增致谢小节、正文无差；仅评价实际选用的 HTML 文本块，不声称论文制品逐字节等同。 |

独立复核可从 README §2 核完来源和缺口后接 §3/§4 新增原件；首批已核范围以上述回执为准。作者缓存只读位于 `/private/tmp/asd-20240203-author.hotDPpTp`，版本的 HTML 命名为 `IDvN.html`。页面恢复锚和差分支持均不等整日通过。
