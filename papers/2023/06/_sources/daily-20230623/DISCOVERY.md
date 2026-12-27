# 2023-06-23 Daily：来源发现与准入校准

单日作者范围：只写本目录和 [当日文档](../../23/README.md)。北京时间窗 2023-06-22，UTC `[2023-06-21T16:00:00Z, 2023-06-22T16:00:00Z)`。启动只有同期原榜，无日报、无既有筛选文档；不接其他日期、不使用 Catchup、不访问用户已暂停的腾讯混元及其替代入口。

## 同期 arXiv 实扫

复查 [Wayback CDX 窗口](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230621160000&to=20230622155959&filter=statuscode%3A200&fl=timestamp%2Coriginal&output=json)，33 条 HTTP 200 捕获索引，首 06-21 16:31:38Z、末 06-22 01:46:21Z。解析已在本日目录的 [末次同期回放原件](ARXIV_CS_NEW_20230622014621.html.gz)（[回放入口](https://web.archive.org/web/20230622014621id_/https://arxiv.org/list/cs/new)，gzip SHA-256 `01fb00302be40290d34efa457a55cdcfaebbeed420b131f4c6a55a5534309f1d`）：三段标题均为 Thu, 22 Jun 23；只取各 `dt` 的主 Abstract 链接，New #1–252、Cross #253–303、Replace #304–493，共 493 个唯一 ID。捕获时间不是公开时刻。结合[历史公告日程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)限定该榜批次，不从投稿时间反推已公开，不把 Cross/Replace 标签等同新论文。

在原榜这三段停止；分类条件为 cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 的主或交叉标记。按语言/基础模型、生成与推理、权重/梯度/状态压缩、预训练与适配、图文/语音/扩散、策略预训练和 latent dynamics、GPU/编译/并行、检索/事实与 Agent 语义查找。候选触发词含 LLM、Transformer、prompt、instruction、pre-train、fine-tune、attention、quantization、checkpoint、vision-language、multimodal、reinforcement learning、diffusion、scaling、inference、GPU、kernel、retrieval 等；从相关标题和摘要中的同义词查漏，宽列表不自动变为逐篇审阅队列。

## 首批准入，待独立校准

下列 New 题摘已读，公开日据榜，不用 PDF 页脚提交日。拟入选不等于证据成立。

| 榜位与精确版本 | 原有判断 → 增量 → 要重考虑的设计 |
| --- | --- |
| #19 [DynaQuant v1](https://arxiv.org/pdf/2306.11800v1) | save pause 和存储量不能混同；用训练时敏感度决定保护/剪除与非均匀存储，再按量化结果重排差分；要在恢复保真和吞吐一起验的前提下选 codec。核 §§4–7、Tables 2–6。 |
| #21 [RLGF v1](https://arxiv.org/pdf/2306.11816v1) | 静态示范或结果奖励没有 prefix 级指导；黑盒 teacher 可在学生当前生成轨迹提供指导信号；重考虑在线 teacher 的查询费及其相对 SFT/PPO 的条件。 |
| #27 [NADO++ v1](https://arxiv.org/pdf/2306.11825v1) | 冻结 LM 的多约束解码受 oracle 组合和一致性限制；改写向前一致性及受限组合条件；重考虑是否需要重训 base 或联合控制器。 |
| #53 [SPRINT v1](https://arxiv.org/pdf/2306.11886v1) | 预训练机器人依赖人工动作指令；标签重写与离线跨轨迹组合分工；重考虑如何利用未配长程标注的轨迹，同时不把文字可组合当物理可执行。 |
| #95 [Training Transformers with 4-bit Integers v1](https://arxiv.org/pdf/2306.11987v1) | 仅降前向位宽不解决反传误差/吞吐；前向正交扩散异常值，反传拆位和抽样；重考虑训练 GEMM 精度须逐路径选、分别核算。核 §§3–5 和 App. Table 3。 |
| #125 [Task-Robust Pre-Training v1](https://arxiv.org/pdf/2306.12070v1) | 平均上游损失可掩盖弱下游；按代表性分组作 minimax 预训练；重考虑用平均分还是最差组录用，明确凸性证明与深网实验的边界。 |
| #139 [MultiMon v1](https://arxiv.org/pdf/2306.12105v1) | §5.1 支持诊断命中依赖所选样本，不能外推线上故障率；只使用防御性结果和选择偏差，不保留方法流程。 |
| #182 [Limits for Learning with Language Models v1](https://arxiv.org/pdf/2306.12213v1) | 经验高分不是形式保证；按无限观测和可辨识性建模证明语义类的边界；重考虑可估分布与保证严格语义之间的落差。 |
| #186 [Fantastic Weights v1](https://arxiv.org/pdf/2306.12230v1) | 不凭复杂剪枝指标自动胜幅度排序；在动态稀疏训练中拆开 prune/grow，比较密度边界；重考虑低密度时的默认准则。 |
| #212 [Beyond Deep Ensembles v1](https://arxiv.org/pdf/2306.12306v1) | 把深度集成作默认 OOD 校准不保证迁移到预训练模型微调；在 WILDS 中并行比较误差方向、精度、推断方法；重考虑集成和单模式后验的可比选择。 |
| #250 [DreamTime v1](https://arxiv.org/pdf/2306.12422v1) | 固定均匀时间步给整个 3D 优化同分布纠偏；训练步相关的噪声日程绑定粗到细，改变选择哪层扩散信号。 |
| #252 [VisoGender v1](https://arxiv.org/pdf/2306.12424v1) | 单一整体准确率隐藏任务和选择偏差；拆开配对代词消解和检索比例；重考虑用分任务、分组验收多模态模型。 |

首批代表性排除：#56 `2306.11892` 的食品 NLP 是领域机会与案例，不建立新运行机制；#88 `2306.11976` 标题已明确为分子发现（暂缓的 AI for Science）；#35 `2306.11843` 完整题摘的表结构遮挡重建及密集检索服务表格增补，未给通用 RAG 切换边界；#37 `2306.11846` 完整题摘为传统 MARL 团队奖赏 credit，不是语言 Agent 的执行、接口或状态治理；#249 `2306.12420` 有在窗论文，但项目已在三月放工具、四月放 RAFT，[维护者时间线](https://github.com/OptimalScale/LMFlow#news)支持不把旧发布计为新模型，论文有无独立机制由正文再判。

## 日期复核、第二批与版本差额

- 实取 [00:45:27Z 回放](https://web.archive.org/web/20230622004527id_/https://arxiv.org/list/cs/new)（200，955,459 bytes），三段同名，同一 252/51/190。两次快照各按顺序主 ID 以 LF 连接（无尾 LF）的 SHA-256 都为 `c319827fa538576e5a7459228ad95befde8186ed6d11c28c9ff96ff7ad04f95f`。查阅 [06-21 02:42:36Z 前批](https://web.archive.org/web/20230621024236id_/https://arxiv.org/list/cs/new)于截断点的旧 ID；只有具体较早作者稿信号才另作点查，不跨日生成报告。
- Cross #255 的 [06-22 01:18:25Z eess 原主榜](https://web.archive.org/web/20230622011825id_/https://arxiv.org/list/eess/new)为 New #2，[06-21 15:48:49Z 上一主榜](https://web.archive.org/web/20230621154849id_/https://arxiv.org/list/eess/new)不含同 ID；[arXiv](https://arxiv.org/abs/2306.11764v1)只有 v1，[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2306.11764)为 `arxiv.content`/`findable`，登记 `2023-06-22T01:03:10.000Z`。直接榜是日期依据，登记为交叉检查；不以可能横跨两个北京时间日的提交日组合单独裁定。本窗收入 [v1 诊断](https://arxiv.org/pdf/2306.11764v1)，后来的 EUSIPCO 版不回填。
- New 二批的编号/版本在[§4](../../23/README.md#4-证据与知识整合)逐篇绑定：#8 2306.11754、#60 2306.11903、#75 2306.11943、#128 2306.12077、#169 2306.12181、#171 2306.12185、#177 2306.12198、#179 2306.12205、#192 2306.12243、#198 2306.12255、#217 2306.12317，均 v1。#60 是 Google Research 作者稿，只数一次；#177/#179 分别处置层诊断与预训迁移初始化，不把相似作者/模型当同事件。#217 已看局部对照后按 4 分关闭，未用降分绕过待审证据。
- Replace #358 [2211.13224v2](https://export.arxiv.org/pdf/2211.13224v2)：普通 PDF 下载截断后从 export 取完整 PDF；v1 §6 / v2 §4 / 两版 Tables 1–2 明确改测试人口，增加深度及比较对照，按重要修订审，而非报告更早的 v1。#397 [2303.07345v3](https://arxiv.org/pdf/2303.07345v3)：v2 已有 §5.3/Table 2/Fig. 8；本次只采用 v3 §5.4 新增的强度与非目标退步对照，重要修订；证据判读仅保留选择性与安全边界。
- Replace #329 [2206.01288v4](https://arxiv.org/abs/2206.01288v4) 对 v3 的 PDF 规范化词序同 10,646 词，无机制或实证增量。#457 [2306.08013v2](https://arxiv.org/abs/2306.08013v2) 对 v1 所取 PDF 文本归一后相同（14,935 词）；不把格式变化当报告成果。#471 [2306.10376v2](https://arxiv.org/abs/2306.10376v2) 对 v1 的正文文本差异为署名/重排及页脚，不把同日提交的 v3 自动当这次榜上修订；其 v2 目前无新设计结论。
- Replace #388 [2302.08703v2](https://arxiv.org/pdf/2302.08703v2)：对 v1 检查 §4 的有效 AST 假设与限制、§5 的 Spider/APPS 指标、补充求解器约束及超参。新增无效 AST <0.1% 仅为测试人口说明，重新取样若改变分布仍要重校准；不加强原有保证、没有新任务或目标，留校准备注而不重复计分。
- Replace #465 [2306.09633v3](https://arxiv.org/pdf/2306.09633v3)：v2/v3 对照，统一把引用的 TPU block 个数 5 改为 4（指向原 Fig. 3）；这是修正样本口径，非重跑对照、也非改训练/服务设计的反证。原应用是普通芯片宏块布局，超出大模型算子/加速器边界。保留纠错例供独立审，无 Books 推断。
- Replace #480 [2306.10968v2](https://arxiv.org/pdf/2306.10968v2)：v1 §4.4.2 的 English 总分 34.49 改 35.31；v1 表自身已为 35.31，正文变得一致，实验结果和对齐机制没改。保留纠错例供独立审。#212 的 [2306.12306v2 历史](https://arxiv.org/abs/2306.12306)为 06-22 10:26:21Z **提交**，不在同期 Replace；v1 证据不拿 v2 图文引入。
- Cross #274 [2306.12020v1](https://arxiv.org/pdf/2306.12020v1)亦见 eess New #12，但同作者同题的[出版方 DOI](https://doi.org/10.1109/ICASSP49357.2023.10095084)由 [Crossref](https://api.crossref.org/works/10.1109/ICASSP49357.2023.10095084)记录 `published=2023-06-04`、`created=2023-05-05T17:28:30Z`。首次技术公开不重列；created 不当公开时刻。

## 后续筛选：明确排除及复核样本

| 身份 | 已读位置与具体处置 |
| --- | --- |
| #7 `2306.11748` | 完整题摘为行业/政策威胁辨识，未提出可比较的防护评估或执行控制设计；不据风险举例推安全能力。独立复核时作为安全信号样本。 |
| #52 `2306.11885` | 完整题摘是通用 MDP 的扩散/热力学解释，不是生成模型采样、LLM 后训练或 language agent 奖励对照。 |
| #63 `2306.11913` | 完整题摘的 RQM 是联邦低通信、隐私预算问题；未落在当前大模型训练切分或数据隐私会计的适用条件，不因 quantization 名称把它和 #95 混收。 |
| #70 `2306.11932` | 题摘及作者 §2–3：Polis/Claude 的有限试用提示上下文截断与漏主题；不具备同人口、等预算的评估或机制隔离，当前适用为领域 pilot，不作可复用汇总策略。 |
| #117 `2306.12049` / #131 `2306.12085` | 分别为字形 ambigram 条件生成与高光谱超分，题摘未提供跨任务训练/生成因子变化；不因 diffusion 词入选。 |
| #151 `2306.12141` | 完整题摘：压缩码流保存中间状态以适应解码器并行，贡献真实但评测对象是一般熵解码，未发现与大模型压缩产物或 checkpoint 路径采用的直接连接。 |
| #191 `2306.12241` | 完整题摘的日志重建、统一驾驶场景 schema 和数字孪生面向自动驾驶闭环 benchmark，不等新 learned world-model 转移；保作范围边界样本。 |
| #239 `2306.12387` | 完整题摘的 Minecraft grounding 工作使用额外 mask 训练，但未阐明选择何种条件、反馈或运行接口带来持久选择差；不是新的 VLA 执行契约。 |
| #249 `2306.12420` | 继续核 v1 §§2–5：接口统一已有训练方法，案例和排名没有单独隔离接口机制；RAFT 是四月已有技术，不因六月论文重复。 |
| #292 `2306.12286` | 完整题摘：给定房间脉冲响应的去混响是特定信号反问题；未提出基础模型生成/承载机制的可迁移边界。 |
| #372/#409/#473/#493 | 分别检查参数化排版扩散、LiDAR 地图、多核图重排、移植 CPU 代码到 GPU 的题名/主题。当前没有可核通用生成/大模型训练或服务路径贡献；未把宽列表尾部变成全量逐项队列。 |

## 机构/按需检查原件

- OpenAI [RSS](https://openai.com/news/rss.xml)当次实取 1,487 个 `item`，按原 `pubDate` 解析，不用 sitemap `lastmod` 算初发。六月可见项为 06-01、06-13、06-28、06-29（各 07:00Z）；[Research Index](https://openai.com/research/index/)首屏仍是当前内容。Anthropic 的 [Research](https://www.anthropic.com/research)和 [sitemap](https://www.anthropic.com/sitemap.xml)不能枚举既往发文日；官方叶页 [06-13](https://www.anthropic.com/news/charting-a-path-to-ai-accountability)与 [07-11](https://www.anthropic.com/news/claude-2)是界边样本，非表示两点之间所有研究。 [Raman 的来源复核](REMAINING_EVIDENCE_AND_SOURCE_REVIEW.md#排除和来源核验)另核同期 New #70 有 Anthropic 合作者，Polis/Claude 小试结论只适用所测场景，已排除；不是官网发文或覆盖证据。
- [Google Research June](https://www.research.google/blog/2023/06/)第 1 页从 06-29 排至 06-09，窗前后均已有日期；窗内 [SoundStorm 博文](https://www.research.google/blog/soundstorm-efficient-parallel-audio-generation/)的 codec token 并行解码、长音频和对话均见 [五月唯一 v1](https://arxiv.org/abs/2305.09636v1)；[其 DataCite](https://api.datacite.org/dois/10.48550/arXiv.2305.09636)为 `arxiv.content`/`findable`，`registered=2023-05-17T01:08:42.000Z`。这是解说而非新实验或新机制。DeepMind 现页和 `?page=11` 未给当窗目录（实际回同一当前版内容）；不能用这一重定向作历史零命中。
- Meta 现 Research 为当前产品专题；定点开 [Voicebox 作者叶页](https://ai.meta.com/research/publications/voicebox-text-guided-multilingual-universal-speech-generation-at-scale)标 06-16、[I-JEPA](https://ai.meta.com/research/publications/self-supervised-learning-from-images-with-a-joint-embedding-predictive-architecture/)标 06-18，均在窗前且不重收。不是其 2023 年研究目录穷尽。 独核的 FAIR 当前窗 CDX 8 条，首/中/末回放同序六张策展卡；出版目录精确键空，缺可裁日原目录，不作零发布断言。
- Z.ai / 百度：[ChatGLM 默认分支](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-06-21T16:00:00Z&until=2023-06-22T15:59:59Z&per_page=100)及 [ERNIE 默认分支](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-06-21T16:00:00Z&until=2023-06-22T15:59:59Z&per_page=100)各实得空数组；官方 Research/Blog 当前页仍缺 2023-06 切片。MiniMax 当前 EN/CN 技术目录未提供本窗切片。不把空仓库切片或晚成立的目录混作整个机构零命中。
- Seed 独核：英文 API 以 `x-tt-locale: US`、年筛 2023，0/10 两页 10+1 且尾 token 空，06-13 ID 15、08-28 ID 29 夹窗；同年英文博客为空。同窗 CDX 未恢复原目录，旧快照报 12 却只返回同一 11 个 ID。按 [§5](../../23/README.md#5-缺口与下一步) 留第 12 项身份及日期，取得可裁日作者书目/原件才重开。
- Inflection：当前旧链接转 [新版 404](https://inflection.ai/blog/inflection-1)，定点 CDX 恢复 06-22 17:30:45Z [作者页](https://web.archive.org/web/20230622173045id_/https://inflection.ai/inflection-1)和 17:31:07Z [作者 memo](https://web.archive.org/web/20230622173107id_/https://inflection.ai/assets/Inflection-1.pdf)，已读 p.1–7。封面只标 June 22；两个捕获已在下一北京时间日，不能倒推当天首发钟。p.2 将未公布训练 FLOPs 的对手按估算归组，模型、数据和训练配方未披露；Table 3 TriviaQA 原基准与 PaLM 2-L 切分不同，且评估对象是未指令微调/RLHF 的基座而非 Pi。Memo 可确认发布说明与作者量尺，不提供新的工程对照或机制选择，明确排除贡献，日期保原口径。
- OpenReview 只定点查 INT4、Beyond Deep Ensembles 的较早原稿；搜索命中的 [INT4 正式版](https://proceedings.neurips.cc/paper_files/paper/2023/file/99fc8bc48b917c301a80cb74d91c0c06-Paper-Conference.pdf)及 [Beyond 正式版](https://papers.neurips.cc/paper_files/paper/2023/file/5d97b7e62022c859347397f6c1e8d0f9-Paper-Conference.pdf)只作身份核对，未用于改写历史 v1。未发现常规系统 release/RFC 的具体触发，不启别的来源组。

## 独立复核交接

通知所给来源线程返回 `thread not found`，未记录为已投递。请独立审阅者从原榜两份回放、eess 两天主榜与 §4 的 26 家族入手；额外全核 #7/#154、#388/#465/#480 的安全/反证/纠错标记，分层抽检主题外、晚公开、已有覆盖与普通重复。确认作者处置或扩查受影响集合后签名；四处潜在 Books 差异仅是 PRE 输入，未经协调不写，未写不做 POST。

[后批独立证据及来源回执](REMAINING_EVIDENCE_AND_SOURCE_REVIEW.md)已记录 #95 修正通过、#255/#358 证据通过，以及 #179/#397 待定点重核。三处 Books 按 [独立 PRE](BOOKS_PRE_INDEPENDENT.md)已写，待独立 POST；MultiMon 仅报告。未扩大候选集，不代签。

[#154 定点回执](TARGETED_INDEPENDENT_FOLLOWUP.md)纠正原筛选：没有组件净收益对照，不能采通用自动评估主张，但不妨碍收入同/异标签近邻对照、难度信号与真值复标分离的局部反例。保留原排除依据的权限限制，候选新增一项，5 分标准、仅报告，待独立读回作者证据段。
