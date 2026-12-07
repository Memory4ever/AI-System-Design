# Discovery — Daily 2025-03-20

## Hyper-Connections 精确修订

本日官方 CS 历史公告的 Replacement #679 明列 `2409.19606` 并直接链接 [v3 HTML](https://arxiv.org/html/2409.19606v3)，本次取到公告 SHA-256 `f2453de9130fdafc95faf6134496309f0137ae1530d0808bf12328fd35236ad8`。v3 的 03-18 是版本提交；本窗取官方 03-19 公告日。不以 Seed 03-18 旧家族目录卡或提交日期改归属。定点比较精确 [v2](https://arxiv.org/html/2409.19606v2) / [v3](https://arxiv.org/html/2409.19606v3) 的 §2、附录 B 与 L，§2 主机制延续；附录 B 首次加入 8 GPU 的实测显存 Table 9，附录 L 新增并行块对照图。前者提供固定每卡 token 的状态代价反证，有证据价值而非新机制；不重复计算家族分数。所读 HTML SHA-256 分别 `158abdec4bb5e5ade88da1c9529996f9cc68d89dcec19bff6920c041d34ae89b` 与 `8a95714759aceb4b393ba269099405c6a33f186172ccabe4f2767c01d7f43194`。

仅处理北京时间 2025-03-19，自 03-18 16:00Z 至 03-19 16:00Z 前；检索日 2026-12-02。不以提交时间、后来的索引时间或相邻日报的候选表归档，未使用 Catchup。混元仍暂停，未访问。

## NeMo Curator 具名候选与差额

- [NVIDIA 当期技术文章原样回放](https://web.archive.org/web/20250319170127id_/https://developer.nvidia.com/blog/petabyte-scale-video-processing-with-nvidia-nemo-curator-on-nvidia-dgx-cloud/)解包 221,675 B，SHA-256 `23c91609423d0f6132af2507d9170675b611fe8d39c6c42befc943fe9bd42c41`。原样页 `article:published_time`、`article:modified_time` 均 `2025-03-18T19:22+00:00`；[官方现页](https://developer.nvidia.com/blog/?p=97031)保较高精度 `datePublished=2025-03-18T19:22:51+00:00`，即北京 03-19。只用原样页中的实质内容，不拿现行官文更晚编辑倒填。
- [01-07 作者原文](https://developer.nvidia.com/blog/accelerate-custom-video-foundation-model-pipelines-with-new-nvidia-nemo-framework-capabilities)已公开 Ray 流式管线、各阶段 worker 资源平衡和相对未优化 CPU 路径的整栈对照。当前不以此作为新机制、也不重报 89×；**拟 2+2+2=6 的增量是 Fig. 5 同一作者口径的阶段串行 batch／跨视频重叠对照**，每 GPU 处理一小时输入约 352→195 s。主线是不同视频的下载、分镜、裁切、转码占不同资源，可按阶段解耦同步；不是某项单独内核减少计算。Figs. 1–2 的存储中转与内存流转、Figs. 4–5 的阶段与重叠一起变化，不能独自归因；确切媒体结构、独立重复、逐 GPU 机型/并发和等费用并未随 Fig. 5 全披露，不把 Fig. 6–7 的另一配置代入。Fig. 7 的 worker 活跃率不是 GPU SM 利用率。具名归属与本文同队早发、指标读取与 `TRAIN-DATA` 已有资源/供数开销分账，交非作者准入／正式校准；暂不记候选完成。

## Frontier Red Team 既有归属的定点矛盾

[相邻日期按同一身份定点查重](../../21/README.md#2-来源覆盖)取到 [03-19 18:10Z 的原正文](https://web.archive.org/web/20250319181000id_/https://www.anthropic.com/news/strategic-warning-for-ai-risk-progress-and-insights-from-our-frontier-red-team)及 [原 News 目录 03-21 01:09Z](https://web.archive.org/web/20250321010933id_/https://www.anthropic.com/news)，同 slug 都明确 `publishedOn=2025-03-19T17:00:00.000Z`（北京 03-20），不是后来的编辑字段；原正文同时保其可回读上界 18:10Z。[现行同正文](https://www.anthropic.com/research/strategic-warning-for-ai-risk-progress-and-insights-from-our-frontier-red-team)元字段午夜是日期级标签，不能以其分秒否定历史钟。既有候选日期不移动或重复录入；暂不据这项为本窗做正面证据或 Books。若需要重开，以同 slug 的北京时间 03-19 实质原文可读证据、可解释历史 `publishedOn` 的原作者记录或用户授权归属调整为条件。原已核防御性内容不扩写。

## 原榜和首批准入

[2025-03-19 09:45:30Z 官方 CS 原榜回放](https://web.archive.org/web/20250319094530id_/https://arxiv.org/list/cs/new)返回 HTTP 200，传输 776,736 字节、解包 2,791,116 字节。原榜头明示 Wednesday, 19 March 2025；New #1–471、Cross #472–553、Replacement #554–930。以 [2025 公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)核北京时间日期。可用性接口 TLS 连接失败两次；直接查询同一官方 URL 的历史回放实际取得日期，不保留已解决的宽泛阻塞。

读过以下原榜完整题摘，首批拟入和代表排除，非独立回执。标题按 model/训练、GPU/内存/调度、视觉生成、Agent/评测的关键词仅起浏览作用，其他命中不是自动待审阅。

| 榜位 / 精确材料 | 准入增量与证据上限 |
| --- | --- |
| #65 [ML-SpecQD v1](https://arxiv.org/abs/2503.13565v1) | 拟 2+2+2=6。直接低比特 cast 的同权重 draft 可避额外蒸馏；再用更小 draft 减少这一层的出词延迟，需核每层验证是否保持目标分布及 acceptance、硬件与 e2e 成本。不是把摘要 speedup 搬到任意定长 batch。 |
| #95 [Why Do Multi-Agent LLM Systems Fail? v1](https://arxiv.org/abs/2503.13657v1) | 拟 2+2+3=7。实际轨迹的失效按任务规范、通信、结束验证分层，而且更精细角色/编排的两项干预并不直接解决；能校准“加 agent 就更强”的判断。核 v1 摘要 5 frameworks、150+ tasks、6 experts 的实际分母和一致性定义；不借后版规模。 |
| #123 [AccelGen v1](https://arxiv.org/abs/2503.13737v1) | 拟 2+2+2=6。把异质 iteration deadline 明确放进 chunk 控制及计算/KV 联合 batching，而非一套 chunk 服务所有请求；核 “guarantee” 是模型和假设下的执行预算还是可测线上 SLO，以及 oracle/对照有没有同约束。 |
| #141 [CacheOPT v1](https://arxiv.org/abs/2503.13773v1) | 拟 2+2+2=6。将出词长度风险估计、KV 预扩张和抢占/恢复合为跨请求 resource 选择；与 #123 主要分配 iteration 算力不同。查尾部 SLO、预留借用、swap/recompute 的环境与长尾反例；不是页内布局改造。 |
| #382 [TOPR v1](https://arxiv.org/abs/2503.14286v1) | 拟 2+2+3=7。以正负收益不对称的 tapered importance weights 处理离线生成轨迹；基线可改变使用哪些负样本，不等价普通低方差 baseline。核 off-policy 偏差/方差、数据量、verifier 与 generator 分别复用边界，不把等效 70B 写成普遍。 |
| #438 [Play2Prompt v1](https://arxiv.org/abs/2503.14432v1) | 拟 2+2+2=6。无标注时借工具的输入/输出样本生成和验证文档，可把试运行结果转成接口证据。要核已隔离实验中的具体反例、无标签的定义和安全/副作用边界，不把“可调用”当系统批准实际执行。 |
| #450 [DAPO v1](https://arxiv.org/abs/2503.14476v1) | 四种选择不同地改 ratio clipping、采样分组、token 梯度聚合、超长 credit；改变 LLM RL 吞吐与可诊断性，不按广告数字或材料数打分。03-19 是本 v1 公告，项目 PDF 是否更早全文公开仍须查，不能在完成早公开判断前作为本窗首发计入。 |
| #24 [Ensemble Learning survey](https://arxiv.org/abs/2503.13505v1) | 代表排除：题摘整理七类方法及已有工作步骤，未提出可证的新组合约束、反证性评价或机制；不排 ensemble 本身。 |
| #33 [CURIE](https://arxiv.org/abs/2503.13517v1) | 代表范围排除：题摘的长上下文误差来自暂缓的科学、材料和蛋白任务；未呈现脱离领域的独立长程机制，不整合此内容。 |

Replacement #848 AdaLLaVA [v2](https://arxiv.org/abs/2503.10905)只核原榜修订，不把 [03-18 日报](../../18/README.md)尚待复核的 v1 移窗或继承成完成结论。待看实际改变的预算和模型方法，不从版本号判断为实质修订。其余范围待展开。

## 首批机构来源

- [OpenAI 官方 RSS](https://openai.com/news/rss.xml)原 XML 1,434 条，在北京时间 03-19 同窗为零，两处紧邻时间是 03-18 10:00Z EliseAI 产品案例与 [03-20 11:00Z 音频 API 发布](https://openai.com/index/introducing-our-next-generation-audio-models/)。另实读 [03-18 01:25:46Z Research 目录](https://web.archive.org/web/20250318012546id_/https://openai.com/research/index/)（241,025 字节，9 日期卡）和 [03-20 21:52:42Z Research 目录](https://web.archive.org/web/20250320215242id_/https://openai.com/research/index/)（239,901 字节，9 日期卡），头部为 03-10 与 03-20→03-10，搜原 `time` 及 Research 卡；在此可见夹窗无当天技术新增，不声称 RSS 或两档枚举了全部外部公开。
- Anthropic [Frontier Red Team 原文](https://www.anthropic.com/research/strategic-warning-for-ai-risk-progress-and-insights-from-our-frontier-red-team)与 [News 工作组回应](https://www.anthropic.com/news/anthropic-s-response-to-governor-newsom-s-ai-working-group-draft-report)各自页面标 Mar 19，均有原始 `article:published_time=2025-03-19T00:00:00.000Z` 字段，只采 03-19 日期，不将午夜规范化当实际时刻。Research 从过去四次模型发布的观察说明场景、工具权限和闭环任务级能力不能互推，并明确预先定阈值和独立审计，拟按防御评估/发布门槛 (2+2+2=6) 作准入；不描述或链接工具、攻击复现、实验流程或风险能力实现。News 是评价和透明度立场，未发布可执行的新门槛或新试验；[Seoul Builder Summit](https://www.anthropic.com/events/seoul-builder-summit)是活动说明，无同窗技术正文，均不拟入。[03-19 16:19:04Z Research 原档](https://web.archive.org/web/20250319161904id_/https://www.anthropic.com/research)实取 342,784 字节，只作目录范围辅助，不代具名正文发布时间字段。
- [Google 2025 03 月 Research Blog](https://research.google/blog/2025/03/)读到近窗 03-18 差分隐私旧稿与本月其他条目；[DeepMind News 第 8 页](https://deepmind.google/blog/page/8/)有 03-12 Gemini Robotics 与 03-25 Gemini 2.5。此为两条目录而非当窗全部原件，待独立 Publications 段。
- Seed 的 [当前作者项目](https://dapo-sia.github.io/)、[作者仓](https://github.com/BytedTsinghua-SIA/DAPO)提供 PDF、代码、数据和 checkpoint，但目前页面只给 2025/03 的早训练记录和 2025/05 的后续 50% checkpoint；[Seed 当前目录的 DAPO 卡](https://seed.bytedance.com/en/public_papers/dapo-an-open-source-llm-reinforcement-learning-system-at-scale)标 05-20，非首次证据。早稿的定点材料如下，不把单项处置外推到完整机构源。

## DAPO 在先作者正文

[03-17 18:16:05Z 项目原页](https://web.archive.org/web/20250317181605id_/https://dapo-sia.github.io/)实际读取到作者 PDF 链；[03-17 16:30:56Z 项目近档](https://archive.org/wayback/available?url=https%3A%2F%2Fdapo-sia.github.io%2F&timestamp=20250317155959)是该目录可用性接口结果，未把它当已读正文。[03-17 17:06:15Z PDF 回放](https://web.archive.org/web/20250317170615id_/https://dapo-sia.github.io/static/pdf/dapo_paper.pdf)首取字节超时后已完整实取 761,168 bytes、15 页、SHA-256 `6a105a0576a41a73e31eb050434ef07562e1c99b6a12be8e0cd0129174532cee`，读 §3.1–3.4 和 §4。Clip-Higher、组采样、token-level policy loss、长回复 reward、17K 数据和 AIME2024 对照与 [精确 arXiv v1](https://arxiv.org/html/2503.14476v1)的中心命题相同。PDF 元数据的 03-17 14:10:28Z 是生成字段、封面的 March 17 是稿面日期；两者不提供公开时刻。可证公开不晚于北京时间 **03-18**（PDF 回放时刻），确定早于北京 03-19 原榜；[arXiv DOI](https://api.datacite.org/dois/10.48550/arXiv.2503.14476)的 `registered=2025-03-19T02:30:41Z` 只佐证本窗 arXiv 事件。现查未找到早于北京时间 03-18 的确定原件，不凭最早现存回放写成全局首日。两条 GitHub REST 历史提交通道 403，未再重试。拟不作为本窗同核心新候选，交非作者校准和 [03-19 报告的日期定点处置](../../19/README.md)，不改已有候选日期。

## 机构目录与具名 Releases 停点

- [Qwen 原 Blog p3](https://qwenlm.github.io/blog/page/3/)实取 HTTP 200、解包 13,438 bytes；查看含日期的全部卡，`2025-03-24 00:00:04 +0800` Qwen2.5-VL-32B 与 `2025-03-06 00:00:04 +0800` QwQ-32B 之间无当窗条目。[QwQ Releases](https://github.com/QwenLM/QwQ/releases)当前页面无打包发布，不能由此排除其他分支、提交或未在该处记录的 artifact；限两处页面。
- [DeepSeek 官方 API Change Log](https://api-docs.deepseek.com/updates/)解包 57,661 bytes；相邻 `date-2025-03-24`、`date-2025-01-20` 中间无 03-19 日志。[DeepEP Releases](https://github.com/deepseek-ai/DeepEP/releases)可见带发布时间的 v1.2.1 为 09-16T01:48:40Z；[DeepSeek-VL2 Releases](https://github.com/deepseek-ai/DeepSeek-VL2/releases)当前无独立 tag release。不把当前名录当三月全部代码公开史；后续仍须核 Research 历史面及具名原件。
- [Kimi 官方 Blog](https://platform.kimi.com/blog)解包 13,388 bytes；旧端 04-07 调价与 03-03 Muon 技术报告夹住 03-19。[产品日志](https://platform.kimi.com/blog/posts/changelog)原页 04-07 和 02-17 间无 03-19。[MoBA](https://github.com/MoonshotAI/MoBA/releases)和 [Moonlight](https://github.com/MoonshotAI/Moonlight/releases)公开 Releases 页无条目；只签已读目录和正式发布切片，不当所有提交的归属证明。
- Seed 的 [DAPO 机构论文卡](https://seed.bytedance.com/en/public_papers/dapo-an-open-source-llm-reinforcement-learning-system-at-scale)标 05-20，是后目录收录，不推翻当窗之前完整作者正文；[Seedream 2.0 技术报告博客](https://seed.bytedance.com/en/blog/doubao-text-to-image-technical-report-released-full-disclosure-of-data-processing-pre-training-and-rlhf-workflow)官方日期 03-12，[项目页](https://seed.bytedance.com/en/seedream2_0)标 03-11，皆不入本窗。没有仅因搜索返回这些结果便宣布三月 19 日 Seed 来源全部补齐。

## vLLM 具名发布

[v0.8.0 官方 release](https://github.com/vllm-project/vllm/releases/tag/v0.8.0)原 HTML `datetime=2025-03-18T17:52:20Z`，落北京 03-19；页面 18 Mar 17:52 的展示时间不可作北京日期。tag 展示 `966f933`。这是单独的按需技术发布候选，不重新扫项目其他版本。

拟 3+2+2=7：先前 [V1 Alpha](https://blog.vllm.ai/2025/01/27/v1-alpha-release.html) 已介绍架构，v0.8.0 的变化是**可支持情形的 V1 默认**与因默认变动需验的语义、接入边界，不是 V1 首创。[同 tag 的启动选择](https://github.com/vllm-project/vllm/blob/v0.8.0/vllm/engine/arg_utils.py#L1196-L1229)证未设置时检查 oracle、支持用 V1，不支持自动选 V0；显式启用不支持选项不是同样的静默回落。发布摘要写 prompt logprobs 与 prefix caching 兼容，而[同版用户指南相应段](https://docs.vllm.ai/en/v0.8.0/getting_started/v1_user_guide.html#prompt-logprobs-with-prefix-caching)写组合不支持；[PR #13949](https://github.com/vllm-project/vllm/pull/13949)和 [tag 下 Cache Manager](https://github.com/vllm-project/vllm/blob/v0.8.0/vllm/v1/core/kv_cache_manager.py#L91-L139)实证带此选项的请求跳过已有块命中并从零已算 token 进入调度。**引擎可以同时开放两功能，同一带 prompt logprobs 的请求不从 cache hit 恢复完整分数**。缓存是否能为后续普通请求写入、打分精度与各版本 public API 行为需另验；不替 Guide 或 PR 标题修正文档，尚未运行 GPU 回归。发布者的性能预期不等对应工作负载实测。

## 第二轮主题与 Cross 补检

同一原榜按 930 个相邻 `dt/dd` 解析，组合主题词和源分类，计数/末位均只描述 title 发现范围，跨主题重叠不相加：

| 主线与分类覆盖 | New／Cross／Replacement 粗线索 | 初检末位 New／Cross／Replacement |
| --- | --- | --- |
| 模型、表示和训练：cs.AI/CL/LG，LLM、Transformer、attention、MoE、post/pretraining、distillation、scaling、RL 等 | 77／6／56 | #464／#549／#924 |
| 推理执行和加速：cs.DC/AR/PL/OS/PF/LG/AI，GPU、dataflow、kernel、KV、编译、profiling、speculation、并行等 | 7／2／11 | #415／#513／#915 |
| 多模态和 World Model：cs.AI/CV/RO/LG，diffusion、生成、视觉表示、视频理解、embodied/VLA 等 | 44／1／36 | #471／#480／#921 |
| Agent 与评估：cs.AI/CL/IR/MA/LG，tool use、RAG、verification、reward、preference 等 | 25／0／14 | #438／—／#884 |

另读完 Cross #472–553 的 82 个标题，读 #477/#512/#514/#524/#533/#534/#544/#545/#550 的完整题摘。粗筛错过下列四项的专用术语，不能把同一天某分组的 0 粗线索解释成 0 个相关材料。

| 榜位与精确材料 | 具体增量与停止范围 |
| --- | --- |
| Cross #512 [Metagradient Descent](https://arxiv.org/html/2503.13751v1) | 拟 2+2+3=7。训练过程对采样/学习率的梯度不等于权重梯度；对 Replay 的存算和 meta-smooth 替代算法归因、替代目标与原目标的迁移另验。只读 §2–3、数据选择、LR 任务和限制，不重述或操作其他攻击实验。 |
| Cross #524 [Distributed Nonconvex Learning with Error Feedback](https://arxiv.org/html/2503.14055v1) | 拟 2+1+2=5。把压缩误差反馈作为 ADMM 梯度追踪的快慢时钟部件，而非训练完独立编码；可证结论是指定优化条件下几乎必然精确至驻点集，不能作为 Transformer 集群的收敛、吞吐或可靠性证明。核 §II–IV 假设与小规模模拟。 |
| Cross #533 [Matrix Sensing](https://arxiv.org/html/2503.14121v1) | 拟 2+2+3=7。从低秩扩至秩可随维数的结构先验，在指定线性观测和高维比例极限下分出 Bayes 样本边界；§2.5 才有双线性 token regression 和二次激活两层网的有限映射。核比例、观测和先验是否真正支持可迁移命题，不从大维极限推训练普通 LLM 的最优头数。 |
| Cross #544 [MoonCast](https://arxiv.org/html/2503.14345v1) | 拟 2+2+2=6。长语义对话串与分块 AR detokenizer 分责，短块需要保时间和两说话者条件；分开脚本的口语性与合成的声音连续性。核 §3.2/§4 的对照和错误，不做声音模仿教程，与 Moonshot 官线仅一材料。 |
| Cross #477 [Metacognitive Architectures Review](https://arxiv.org/abs/2503.13467v1) | 排除建议：统一 35 个旧系统的表示与评价，未提出同协议下能改变当前 LLM 记忆、工具策略或验证选择的对照；没有把全部反思主题排掉。 |
| Cross #534 [Stable Stochastic State-Space Models](https://arxiv.org/abs/2503.14177v1) | 排除建议：证的是连续时间随机系统的外部稳定性与采样先验；未建立与 SSM token 递推、离散状态预算和有效上下文的同一观测/动作假设。#514 的实体控制问题是暂缓领域；#545 强凸无向假设下动力学/偏差分析和 #550 线性求解端云上界保为边界线索，不作通用大模型结论。 |

New 已读完整题摘的可执行下一组：#57 [HRM](https://arxiv.org/abs/2503.13551v1) 检验错误先前步骤下的多粒度评分与同 tag 样本归因；#79 [UniFuture](https://arxiv.org/abs/2503.13587v1) 检验 RGB/depth 共预测能否维持跨模态一致性，但没有 action 反事实；#92 [EgoTempo](https://arxiv.org/abs/2503.13646v1) 独立 text/one frame 负对照验证持续时间真正被用；#96 [INPROVF](https://arxiv.org/abs/2503.13660v1) 比较 LLM 提案与 formal verifier 分责，下游物理执行不能由12个仿真修复背书；#235 [F-16](https://arxiv.org/abs/2503.13956v1) 以增加采样率而非直接增加 LLM 输入长度提高时间辨识，验是否同 token/时长预算；#274 [LLM Output Signatures](https://arxiv.org/abs/2503.14043v1) 需区分全词表概率轨迹与普通 API top-k 的数据权限；#422 [Likra](https://arxiv.org/abs/2503.14391v1) 比较 plausible near miss 和普通 negatives 对学习曲线与输出分布的差别；#464 [Temporal Consistency](https://arxiv.org/abs/2503.14495v1) 核一个迭代 verifier 是否比同预算重复独立判断更有效。其余题摘和重要 Replacement 待分流，不把宽结果作为审阅清单。暂不复制候选入正式表。

## GR00T N1 具名技术发布

对 [NVIDIA 原始技术文章](https://developer.nvidia.com/blog/accelerate-generalist-humanoid-robot-development-with-nvidia-isaac-gr00t-n1/)实取 HTML，`article:published_time` 与 JSON-LD `datePublished` 一致：`2025-03-18T17:40:00+00:00`，北京 **03-19 01:40**，归本窗；[NVIDIA 同期 Newsroom](https://nvidianews.nvidia.com/news/nvidia-isaac-gr00t-n1-open-humanoid-robot-foundation-model-simulation-frameworks)明确模型及同核 VLM/动作路线，不复计两篇。Blog `dateModified` 是 03-31，现页指向 arXiv id 不证明初冒头时即出现相同 PDF。[arXiv v1](https://arxiv.org/abs/2503.14734v1)提交字段 03-18 21:06:21Z，后一天才见 New 原榜；不拿提交字段证明正文可读日，不用 v2 反填。此处只记录有原始字段约束的技术发布，后续论文只有实际技术差额才另立事件。研读停于原文系统架构、数据适配和两组成功率表，不展开具体机器人控制部署步骤。
