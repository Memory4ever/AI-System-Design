# 2023-12-21 Daily：首批准入校准

窗口：2023-12-20 北京时间。以下只是首批，不能据此判整日覆盖或确定最终候选数。

- [同期 arXiv 日程和发号规则](raw/arxiv-schedule-20231219.md)：2023-12-19 官方提交 `f5ae15ba`，常规公告 20:00 ET，12 月为 EST；12-19 ET 公告对应 12-20 09:00 BJT。12-25、12-27 ET 延期不影响本日的最早界。组合以精确 v1 提交字段与 `arxiv.content` / `findable` 的 `registered` 上界为准，不用 `created` 或 ID 月份替代。
- DataCite title 发现：`client-id=arxiv.content`，`registered:[2023-12-20T01:00:00Z TO 2023-12-20T15:59:59Z]`，`page[size]=100`；[model](raw/datacite-model.json) 55、[systems](raw/datacite-systems.json) 17、[multimodal](raw/datacite-multimodal.json) 32、[agents](raw/datacite-agents.json) 27，四路均一页，有重叠且包含窗外/无关条目。用语言模型、架构/对齐、推理/训练系统、多模态生成、Agent/评测等标题同义词找线索。阳性控制 LatestEval；直接榜、分类补检及机构源未结束。登记检索漏掉延迟登记或未登记项，不代表公开日全榜。

| 精确来源 | 首批判断 | 事实依据及具体理由 |
| --- | --- | --- |
| [LatestEval v1](https://arxiv.org/abs/2312.12343v1) | 拟入选；`PLATFORM-EVALUATION-SYSTEM` | 静态 QA 评测难区分会答和记住；v1 将近期文本、去除可直接抄写的证据片段及记忆探针结合，可改变如何构造和刷新语言模型评测。读完 v1 题摘；[DOI 原件](raw/2312.12343-doi.json) 的 v1 提交为 12-19 17:16:43Z，最早公告 12-20 01:00Z，登记上界 12-20 03:24:51Z，同属 BJT 12-20。DataCite 标题为后版变体，核对同 ID，v1 证据按 v1 标题。 |
| [LLM in a flash v1](https://arxiv.org/abs/2312.11514v1) | 准入；`INFER-GPU-MEMORY` | 稀疏权重按需从闪存读取且布置为粗粒度连续读，可能改变内存受限推理下的装载策略。[DOI](raw/2312.11514-doi.json) 跨日；日期由当期直接新稿榜 #28 恢复。 |
| [vTrain v1](https://arxiv.org/abs/2312.12391v1) | 准入；`TRAIN-DISTRIBUTED-TRAINING` | 从实测算子/通信成本预测并行计划，可能改变训练拓扑探索；[DOI](raw/2312.12391-doi.json) 跨日；日期由当期直接新稿榜 #395 恢复。 |
| [Evaluating Language-Model Agents v1](https://arxiv.org/abs/2312.11671v1) | 排除首次公开事件 | v1 arXiv 界可落本窗（[DOI](raw/2312.11671-doi.json)），但 [ARC Evals 作者原稿入口](https://evals.alignment.org/language-model-pilot-report/) 已在 2023 年夏公开同题同核心实验；后续只核是否有实质修订信号，不把 arXiv 上架当首发。 |
| [LLM-empowered Agent-based Simulation Survey v1](https://arxiv.org/abs/2312.11970v1) | 排除，贡献门槛 | 读完题摘；分类整理感知、行动、评价与场景，未见新增可验证执行链或修正已知适用边界；[DOI](raw/2312.11970-doi.json) 日期组合落本窗。 |
| [arXiv:2312.11690](https://arxiv.org/abs/2312.11690v1) | 排除，范围边界 | 目标是从材料学文献建立材料数据集，属于已暂缓的 AI for Science，不因题名包含 Agent 恢复该方向。 |

## 直接榜恢复

- [CDX 原件](raw/arxiv-cs-cdx.json)：`arxiv.org/list/cs/new` exact，日期 20231220，HTTP 200 索引。实际重放三次皆 HTTP 200：[00:49:09Z](raw/arxiv-cs-20231220004909.html) 为 Tue 19；[05:03:14Z](raw/arxiv-cs-20231220050314.html) 与 [15:47:29Z](raw/arxiv-cs-20231220154729.html) 均为 Wed 20。结合既有日程，北京时间 08:49 仍旧、13:03 和 23:47 为新榜。三项具名检查在新榜的 New submissions 段：LLM in a flash #28、LatestEval #380、vTrain #395；跨日 DOI 界不再妨碍确认这两个 arXiv 公告日。正文先公开的独立线索仍需区分。
- [APP v1](https://arxiv.org/abs/2312.11819v1)：本窗新榜及 systems/model 发现。固定四角色共置虽简单，但生成和训练的瓶颈/并行度不同；角色交错以控冗余，以及阶段分离允许按瓶颈资源配比；拟入选 `TRAIN-DISTRIBUTED-TRAINING`。
- [Gemini v1](https://arxiv.org/abs/2312.11805v1)：当日 arXiv 登记不等首次公开，Google 官方 [12-06 发布](https://blog.google/technology/ai/google-gemini-ai/) 链接技术报告；保留检查版本差异，不重复列首次公开。
- 尚未闭合：直接榜按既定主题检视的剩余切片、重提/修订触发、机构原始入口。按绝不将余项视为零命中。

## 补批题摘要点

只处理 [本窗新稿榜](raw/arxiv-cs-20231220050314.html) 已定位身份及精确 v1；首批四项的 [非作者校准](CALIBRATION.md) 不重做。四路登记共 131 行、去重 112 DOI。全榜 415 New + 45 Cross + 255 Replacements；后两段不记为新增首发。

| 新稿序号与精确版本 | 拟保留的具体增量 |
| --- | --- |
| #194 [SIFT](https://arxiv.org/abs/2312.11875v1) | 稀疏坐标更新与低秩增量是不同限制；先实测预训练初始化下的梯度集中，再以梯度挑坐标；需核收益是否由相同预算和样本支持，条件好不等泛化保证。 |
| #197 [ConsistentEE](https://arxiv.org/abs/2312.11882v1) | 所有中间头都学对与实际只使用一个 exit head 的训练/部署分布差异，改用显式停止策略、按样本难度分配速度/正确性激励；需区分分类提前退出和生成路径。 |
| #213 [CUTLASS FlashAttention-2](https://arxiv.org/abs/2312.11918v1) | 旧实现利用 IO-aware 分块但不自动消费 Hopper 异步原语。研究把 TMA 搬运、两次 WGMMA 与 online softmax 的 tile/布局限制摆在一套实现，并与 Ampere 优化实现比较。 |
| #358 [ADε](https://arxiv.org/abs/2312.12275v1) | 受限任务里不必拥有真实改进的完整训练历史，可由次优示范先注噪再逐段降低，构造可用的序列顺序信号；不是任意噪声都能得到改进轨迹。 |
| #391 [MoCLE](https://arxiv.org/abs/2312.12379v1) | 视觉语言指令按簇为 LoRA 专家分派参数，另保通用专家消化新指令；需评价与固定/共享适配器的任务冲突和外推边界。 |

[DMD 作者机构条目](https://deepmind.google/research/publications/63604/) 标 12-20，但链接 [arXiv v1](https://arxiv.org/abs/2312.13252v1)；[同 DOI](https://api.datacite.org/dois/10.48550/arxiv.2312.13252) 与同期日程组合为 12-21 01:00Z 至 03:42:10Z，属 BJT 12-21。机构目录现页只给摘要和转链，无 12-20 当时已公开正文证据；该 arXiv 事件作为后窗定点检查，不能搬进本窗。

修订段专题查漏：#632 [FP8-LM v2](https://arxiv.org/html/2310.18313v2) 对照 [v1](https://arxiv.org/html/2310.18313v1) 改了摘要显存与吞吐结论，应比 §3.2.2 表格的系统/基线配置后独立审，非简单重复；#569 [H2O v3](https://arxiv.org/html/2306.14048v3) 对照 [v2](https://arxiv.org/html/2306.14048v2) 至少新增 C.1 生成多样性，需核实际实验差额。两条均不回填为本窗首发。

## VideoPoet 原始公开日期与补批准入

[同期 Google Research Blogger 200 重放](https://web.archive.org/web/20231219235708id_/https://blog.research.google/2023/12/videopoet-large-language-model-for-zero.html)的真实原题和作者区 `time datetime='2023-12-19T13:08:00-08:00'` 换算为 2023-12-20 05:08 BJT。保留原时区与快照的爬取时间区别；[现行迁站原文](https://research.google/blog/videopoet-a-large-language-model-for-zero-shot-video-generation/)的裸日期不用来筛 BJT。12-22 BJT 的 arXiv 榜是后续公告，不重计同核心首发。

拟入选一项：当时的原技术正文已明确用视频、图像、音频和文本相应 token 接入一个自回归模型，并借任务组合切换视频生成、延长、编辑和配音，而非每种场景都训练一套独立推理架构。改变 decoder 怎样消费不同模态、生成序列与任务条件的边界（Ch24）；演示不证明所有任务共用一个量化精度、编辑时钟或等质量成本。若准入，采用历史正文证明实际公开范围，再对照 arXiv 精确 v1 区分架构、任务混合与评价样本；不把不在原技术正文的后续指标反写为本窗已公开。

## 机构入口实取边界

执行时约 22:18 BJT。仅窗口与少量邻界做日期探测；不能从现行目录不返回目标年推导零。

| 入口 | 实取结果与停止位置 |
| --- | --- |
| [OpenAI News RSS](https://openai.com/news/rss.xml) | HTTP 200，解析 1,450 个 pubDate，BJT 2023-12 仅定位 12-13 与 12-14 五项，12-20 没有 RSS 记录。RSS 覆盖不等于研究目录完备；日期字段按给出的时区转换。 |
| [Anthropic](https://www.anthropic.com/research) | HTTP 200，当前 Research 首页正文，未定位 2023-12 历史切片；不作零命中。 |
| [DeepMind](https://deepmind.google/research/publications/page/8/) 与 [Google Research](https://research.google/blog/2023/12/) | 两个 200；后一入口月度 blog 可复查，前一入口另有上述 DMD 索引日期问题。仅对两个切片，不把 Blog 替代 Pubs。 |
| [Meta AI](https://ai.meta.com/research/) | curl HTTP/2 流失败，无正文；官方域数论样例不证完整目录；需可回放主题切片。 |
| [Qwen](https://qwenlm.github.io/blog/)、[DeepSeek LLM](https://github.com/deepseek-ai/DeepSeek-LLM)、[Kimi Blog](https://platform.kimi.com/blog) | 各 200，分别是现行博客首屏、项目 README、平台目录；均未在已取页面闭合 2023-12-20，需定点历史目录或原始项目新闻，未判零。 |
| [Z.ai](https://www.zhipuai.cn/zh/research)、[Seed](https://seed.bytedance.com/en/public_papers)、[ERNIE](https://ernie.baidu.com/blog/zh/) | 各 200，当前页面原始 HTML 的日期探测未给出当期条目，需历史项目目录、语言日期格式/动态内容核查。 |
| [MiMo](https://mimo.xiaomi.com/)、[MiniMax](https://www.minimax.io/blog) | 各 200，未得可用 2023 时间切片；MiMo 项目未存在需有首发原件，MiniMax 需旧官方入口；不可用当前页面当 2023 的无命中证据。 |
| 混元 | 维持既有暂停，本次未访问。 |

## 触发定点与补批准入

- [千帆官方 2023 年 12 月逐日表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)实际读到 12-20 三行：文心模型 API 的 `function` 与 `system` 输入计入 token 用量，另两行是模型调优 API/SDK 增补 ERNIE-Lite-8K-0922。拟审前者的账单边界，不等计价公式、每个 client 计数一致或全系统实测；后两行只证支持文档，不重计同模型。表中的[当期计费用量细则入口](https://cloud.baidu.com/doc/WENXINWORKSHOP/s/Wlqatm587)现在 200 跳到千帆文档首页，精确当期计算细则另缺，不据此扩大公告。平台 changelog 不替代旧 Research。
- [TensorRT-LLM v0.7.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.7.0)固定到 `59f41c0`，发行页确认 12-20 08:38 UTC（BJT 同日）。[旧 v0.6.1 根说明](https://github.com/NVIDIA/TensorRT-LLM/blob/v0.6.1/README.md#change-log)已有 GPT LoRA 的 Python preview，不能写成首次支持 LoRA；[同版 LLaMA 示例](https://github.com/NVIDIA/TensorRT-LLM/blob/v0.6.1/examples/llama/README.md)无该小节。[v0.7.0 LLaMA 确版](https://github.com/NVIDIA/TensorRT-LLM/blob/v0.7.0/examples/llama/README.md#run-llama-with-lora)有 HF LoRA build/runtime 分责及 UID 路径。[build](https://github.com/NVIDIA/TensorRT-LLM/blob/v0.7.0/examples/llama/build.py)读取 adapter 的 vocab size；[run](https://github.com/NVIDIA/TensorRT-LLM/blob/v0.7.0/examples/run.py)另传 loader 和 UID。候审重点是 UID `-1` 不用 LoRA 模块却未恢复建引擎已替换的词表/embedding/lm_head，不把关闭模块写成恢复原底座。12-26 [v0.7.1 说明](https://github.com/NVIDIA/TensorRT-LLM/discussions/749)不反推本版的其余能力。
- [Colfax CUTLASS FlashAttention-2](https://research.colfax-intl.com/nvidia-hopper-flashattention-2/)当前作者机构站显示 12-05，并给出机器字段 `2023-12-05T08:09:34+00:00` 和更新时钟 `2024-08-09T22:40:09+00:00`；与当窗 arXiv v1 是同主题原件。访问当期旧页 CDX 得 503，当前正文可能包含后续编辑，内文日期也不等公开时钟。只保 arXiv 当窗公告线索；须取得带当时正文的早期作者快照或作者对版本发布的说明才能确定首公开/修订边界，不将它当作本窗新机制。

## 机构定点续证及 Messages beta

- OpenAI 的 Research [窗前 12-19 13:48Z](https://web.archive.org/web/20231219134833id_/https://openai.com/research/) 和 [窗后 12-21 17:30Z](https://web.archive.org/web/20231221173022id_/https://openai.com/research/)均为真实 200/334,384 bytes，能读到 Weak-to-strong 具名先前条目；两侧页面不证明中间没有变动。Anthropic [12-20 12:53:29Z Research](https://web.archive.org/web/20231220125329id_/https://www.anthropic.com/research) 和 [12:53:56Z Index](https://web.archive.org/web/20231220125356id_/https://www.anthropic.com/index)均为真实 200；Research 是入口，Index 有具名的 Messages 公告。
- **追加首批候审：Anthropic Messages beta 的 Python SDK 0.8.0。** [同期 12-20 03:49:42Z 的旧公告](https://web.archive.org/web/20231220034942id_/https://www.anthropic.com/index/expanded-legal-protections-api-improvements) 200 实读两种请求示例：旧 complete 接收含角色分隔词的 prompt，新 messages 明示角色和有序消息项；公告只说 function calling 将来提供。迁站页日标 12-19，机器字段午夜无可信绝对粒度，不把它直接当 BJT 首发。独立可采用的确证日期是 [0.8.0 工件](https://pypi.org/pypi/anthropic/0.8.0/json) wheel 上传于 `2023-12-19T16:30:51.541686Z`，即 12-20 00:30 BJT。实际下载核 SHA-256 `4cd394b22d16013a8846bbea3ff6cbf83cfa6260af01b7142256204c6a8545da`，包内 `resources/beta/messages.py` 新接 `/v1/messages`、`messages`、`max_tokens` 和 `Anthropic-Beta: messages-2023-12-15` 默认 header；[0.7.8 wheel](https://pypi.org/pypi/anthropic/0.7.8/json)实取仅旧 `completions.py` 路径。header 中的日期不是公共发布时刻。拟审的差额是结构化协议/旧请求共存，只以一条 SDK 交付记家族，不从可下载包推线上权限、函数执行或客户端与服务端普遍兼容。
- Meta Research/Blog、DeepMind Research、Moonshot 旧根和 ERNIE 旧 Blog 的 UTC 12-19～21 exact CDX 当次 HTTP 200 空；Google Pubs 返回一个 12-21 13:52:57Z，已出窗。MiniMax 旧根 200 空、两种 Blog 精确查询当次 503，未见可读同期正文。无快照不作偏差或零活动证明。Qwen 72B-Chat、DeepSeek 67B-Chat、Coder 33B Instruct、CogVLM Chat 作者工件主支实取分别 12、7、27、15 条，按 `date` 无本窗行；统计只限所列工件。Seed 官方 2023 端点这次 200 返回总数 12、无对象，不能作全量。

## 右界实榜的主题近邻

以 [15:47 UTC 的 Wed 20 真回放](raw/arxiv-cs-20231220154729.html)为近右界，重看 New #1–415 和 Cross #416–460 的 12 类标题、分类和具名题摘，补训练、图文/视觉生成、评估、推理/硬件与工作流；不把 460 条作为逐项深审队列。

| New | 追加拟准入命题 |
| --- | --- |
| #10 [Correlation Grouping](https://arxiv.org/abs/2312.11488v1) / #25 [ComplexityNet](https://arxiv.org/abs/2312.11511v1) | 独立家族：前者同时摆放触发相关的模型算与依赖数据、核排队与搬运；后者预估不同模型按题成功的条件，不把 MBPP 的标签准确率或代码生成衡量当生产可路由概率。 |
| #22 [Instruction Curation](https://arxiv.org/abs/2312.11508v1) | 指令多样性和质量筛选要各自可辨，不把选择更多/更少数据和同预算监督质量混合；核体量、比较条件和反例。 |
| #33 [Complex Table Parsers](https://arxiv.org/abs/2312.11521v1) / #48 [KGLens](https://arxiv.org/abs/2312.11539v1) | 前者核重建复杂表结构与证据/答案的分责，后者以图结构组织题目抽样、核测量人口和覆盖；不是增加任意题型即证明推理/知识变强。 |
| #91 [SkillDiffuser](https://arxiv.org/abs/2312.11598v1) / #127 [Q-Score Matching](https://arxiv.org/abs/2312.11752v1) | 前者分离技能与扩散轨迹，不拿解释性标签当闭环；后者把价值梯度接入扩散 policy 的训练目标，需看 critic 偏差与离线任务支持。 |
| #125 [Heterogeneous Chiplet Transformer](https://arxiv.org/abs/2312.11750v1) / #248 [Fluctuation-based Pruning](https://arxiv.org/abs/2312.11983v1) | 前者追随 Transformer 运算/带宽形态选择异构 die 与内存，核模拟/实物和同制程基线；后者用激活波动判结构裁剪的保留组，核不复训和真 kernel 是否可消费目标维度。 |
| #137 [Pronoun Tokenization Parity](https://arxiv.org/abs/2312.11779v1) / #342 [GeomVerse](https://arxiv.org/abs/2312.12241v1) | 前者将 token 化影响与输出公平性分开、核引导及训练条件；后者用可控几何变化区分识别与多步推理，核题目生成与同题型比较，避免只增加一个结构榜。 |
| #250 [Xpert](https://arxiv.org/abs/2312.11988v1) / #258 [Active Preference Inference](https://arxiv.org/abs/2312.12009v1) | 一项核事故查询的语法、语义和观察到的执行结果不同，限只读防御诊断，不复现攻防；另一项核提问的信息增益与问询成本，不把模拟答复当真实用户偏好。 |
| #267 [Symplectic Adjoint Guidance](https://arxiv.org/abs/2312.12030v1) / #412 [Inference Stability for Diffusion](https://arxiv.org/abs/2312.12431v1) | 前者按整轨迹而非单步近似传奖励梯度，核内存/重算/任务质量；后者以相邻时步的一致性改训练以缓和累积误差，核假设、步数和采样质量反侧。 |
| #375 [pixelSplat](https://arxiv.org/abs/2312.12337v1) / #408 [Coarse-to-Fine General-purpose VLM](https://arxiv.org/abs/2312.12423v1) | 前者核从双图及深度概率到稀疏 Gaussian 的采样与重建歧义；后者核粗细视觉读口对多图/分割与易任务的适配成本。均不由输出格式推出真实几何或全任务等价。 |
| #394 [Input Compression with Positional Consistency](https://arxiv.org/abs/2312.12385v1) / #411 [Efficient Title Reranker](https://arxiv.org/abs/2312.12430v1) | 前者保留位置身份的输入压缩与丢 token 的质量边界；后者让查询特征广播到候选标题，须把标题/长正文比较的相关性信号与打分速度分开。 |

代表范围：#50 医疗问题摘要、#335 遥感 EarthVQA、Cross #428 材料预测不扩进本项目；#315 单纯评综 PEFT 不代新机制。#27/#35/#95/#371 只就防御意义和日期做定点、不采攻击或提取方法。#123 ACCL+ 的 FPGA 通信与 #337 二阶参数化有潜在训练系统边界，需看可适用工作负载及可复查反侧，再决定准入；其余明确排除项不逐项建材料请求。

### 小批送审与有证处置

本轮正向送独立校准只取两件，不将上表当候选清单。#10/#125 已有独立回执；余下题名只有可指认新增设计、反例或评价盲区时另提，不从薄弱记录给零命中。

| 项 | 作者初筛与独立检查点 |
| --- | --- |
| #22 [Instruction Curation v1](https://arxiv.org/html/2312.11508v1#S4.SS4) | 拟准入：先扩展候选，再分开多样性压缩与质量压缩；同一系列检验更小训练集是否总要牺牲结果。T3 普通代码题四阶段 20k→60k→12k→10k，HumanEval .4091→.5342→.5412→.5503；T4 另用 25k→100k→20k→15k。阶段同时改变组成与规模，不签单因素因果、总监督成本更低或泛用性；独立者定点判断相对于默认先去重再筛质量的差异。 |
| #408 [VistaLLM v1](https://arxiv.org/html/2312.12423v1#S5.SS4) | 拟准入：指令决定多图视觉 token 保留，梯度敏感采样将复杂掩码轮廓序列化；分别是输入选择与输出表示，不以任务数据增加或统一格式证明机制收益。需比对 §5.4 的同模型消融，保通用和知识问答输作者所列 GPT-4V 的反侧；不由 arXiv 日期回填项目或权重。 |

- #248 **FLAP**：[GH Archive 2023-12-19-11](https://data.gharchive.org/2023-12-19-11.json.gz)实解析公共 PushEvent `34277595601`（12-19 11:38:44Z、旧名 CASIA-IVA-Lab/FLAP main、head 8a3dc8e），早于本窗。[确版 README](https://raw.githubusercontent.com/CASIA-LMC-Lab/FLAP/8a3dc8e1388dd14eac4ab3c651939cb3cdf07679/README.md)已有 WIFV、结构裁剪、overview 与论文表引用；实看 [overview](https://raw.githubusercontent.com/CASIA-LMC-Lab/FLAP/8a3dc8e1388dd14eac4ab3c651939cb3cdf07679/overview.png) 的三个面板，波动得分、全局结构搜索和均值偏置补偿均已画出，SHA-256 `7fea4eba5ba89a1f607211efb2ea44626884a155f7b8b4dde3a3ebfc0151750d`。但[固定树](https://api.github.com/repos/CASIA-LMC-Lab/FLAP/git/trees/8a3dc8e1388dd14eac4ab3c651939cb3cdf07679?recursive=1)实际只有 README/INSTALL/LICENSE/图四个文件，而非 README 所说的运行脚本；只证窗前技术说明，不证代码或测量已交付。候看独立 [v1 T4](https://arxiv.org/html/2312.11983v1) 是否另给评价反例：正文交换 20%/50% 的 31%/66%，A100-40G 表为原 25.84、对应 33.90/42.88 tok/s；窄核同口径质量与声称速度，不用作通用墙钟或正面 Books 采用。
- #394 **ICPC**：[作者主支](https://api.github.com/repos/amrnag/ICPC/commits?until=2023-12-20T16:00:00Z&per_page=20)十条窗前提交，最后 d5a2612 的[确版 README](https://raw.githubusercontent.com/amrnag/ICPC/d5a261253bf6d5288764ebdeac5e446523d79466/README.md)已有同题、位置选择、ViT 路径，11-17 23:08:26Z 提交标题为 code release；[对应小时 GH Archive](https://data.gharchive.org/2023-11-17-23.json.gz)实过滤未见该仓公开事件，提交不替公开日。当前仓和后续会议稿不证早发时钟。只随原公开事件/确版早稿或独立论文新实验复开，先不入本窗正面候选。
- #213 **Colfax CUDA Kernel Fusion**：[第一方 WP 文章](https://research.colfax-intl.com/wp-json/wp/v2/posts?slug=nvidia-hopper-flashattention-2) id 9050，UTC 12-05 08:09:34，后改 2024-08-09；[同作者附件 API](https://research.colfax-intl.com/wp-json/wp/v2/media/9110)的发布日期和修改日期同为 2023-12-19 07:10:24Z，BJT 12-19 15:10，均早于本窗。[机构 PDF](https://research.colfax-intl.com/wp-content/uploads/2023/12/colfax-flashattention.pdf)和 [arXiv v1 PDF](https://arxiv.org/pdf/2312.11918v1)实取 200，各 13 页、同题同作者、摘要同一融合布局、TMA/WGMMA 和 Ampere 对照；SHA 不相同，不能当逐字历史回放。现有早稿证据阻止重计旧核心；只有可归因的独立新反侧才重开。

- #33 **Complex Table Parsers**：不以 EMNLP 会期定日。[ACL 公开 master 合并 #2905](https://api.github.com/repos/acl-org/acl-anthology/pulls/2905) `2023-12-08T00:31:12Z` 绑定 [b7408af 确版 XML](https://raw.githubusercontent.com/acl-org/acl-anthology/b7408afc82dddb362006332aace953a6b220cf84/data/xml/2023.emnlp.xml)论文 914 的层级元组及 HiTAB/AIT-QA；更直接，12-19 05:58:31Z 的 [ACL 全文历史 PDF](https://web.archive.org/web/20231219055831id_/https://aclanthology.org/2023.emnlp-main.914.pdf)实回 200、2,673,700 bytes、17 页、相同作者，SHA-256 `d273c2160d7aff5d3247762489004dfbbc4afa286463c87c7e00ee9154abb319`。ACL §4 与 [arXiv v1](https://arxiv.org/html/2312.11521v1)均已有固定元组、模板分支和同两个任务，不能从 arXiv 日期重计首发；不声称所有版面逐字相等。
- #25 **ComplexityNet**：[精确 v1 §VI](https://arxiv.org/html/2312.11511v1#S6)的 79% 是 180 个 MBPP 类型样本中复杂度标签分类，不是门控是否应升级的校准结果。所谓 90% 是按 API 价格赋 1/10/100 成本并假设五次额外调用可忽略的模型，不是实际资源或墙钟测量；又没有匹配质量目标下的开销反侧验证。不以降低该 headline 分数作处置，只据未独立验证的成本粗算和局部标签，作为路由代表排除。后版结果不能补入 v1。
- #48 **KGLens**：补读 [v1 §§3–4](https://arxiv.org/html/2312.11539v1#S3)。图参数与失败观测确实回到后续采样；但主要验证是在三张人为限定图上跑 60 轮×64，胜率用各次已检查的边作分母，开放问答使用 GPT-4 验证，拒答计错。T2–3 的模型比较没有用同图同预算的固定采样或禁传播对照来说明这套诊断改变了覆盖或选型；Fig. 3–4 的子群解释同样不是总体估计。作为主动诊断/总体测量分母的代表排除，不把自适应看到的错误读成覆盖或知识量；若有固定评价人口下的匹配预算对照再查。

[非作者末批确版回执](CALIBRATION_LAST_THREE.md)限定 #22/#408 的实际比较及 #248 的新增评估；作者已写入日报 §§3–4。三项不是剩余主题标题的准入授权，后者不作为逐项待办；独立日级仍抽记明确的代表排除与来源边界。

### 独立终验发现的四处定点收口

消费 [TERMINAL_REVIEW](TERMINAL_REVIEW.md#本轮发现的可执行差额)。#337 和 #123 均真实 New，已在 §§3–4 采用有限参数/搬运对照；ETH issued 不当公开时钟，不重计 ACCL 旧 TCP 核心。#337 与 #123 的 Ch28、Ch36 现有论点不改。

- **CogVLM #221，收局部兼容发布。** 实取[官方 PR](https://github.com/zai-org/CogVLM/pull/221)、[净 diff](https://github.com/zai-org/CogVLM/pull/221.diff) HTTP 200；页面含 `13901b7d74667e32394a224294d2602bcf4123bf` 和 `2023-12-20T03:43:25Z`。只改 demo 的输入分流、无图时的模板/参数和退出，不是模型或工件发布；本次 REST 回取 403，不覆盖前轮独立取得的合入事实和可读净 diff。没有运行。
- **Qwen-VL 代表排除。** [77d087b5](https://github.com/QwenLM/Qwen-VL/commit/77d087b5.patch)、[e959b055](https://github.com/QwenLM/Qwen-VL/commit/e959b055.patch)、[ec9559e6](https://github.com/QwenLM/Qwen-VL/commit/ec9559e6.patch)、[991f9247](https://github.com/QwenLM/Qwen-VL/commit/991f9247.patch) 均实取 200，只动 README 或 README_CN；分组、比较行、取整、SEEDBench 表列移去和外部 OCR 说明不带权重、原始评测或服务端实现，不收入独立技术发布。基座 Qwen 与 ChatGLM3 主支、Moonshot 三个具名仓的本窗有限阴性按独立 REST 回执，不扩大为机构覆盖。
