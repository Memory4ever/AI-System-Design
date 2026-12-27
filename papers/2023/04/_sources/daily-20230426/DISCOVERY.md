# 2023-04-26：04-25 BJT 首批发现

检查始于 2026-12-25T09:41+08:00；北京 04-25，UTC [2023-04-24T16:00Z, 2023-04-25T16:00Z)。

- [CS exact CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20230425000000&to=20230425155959&filter=statuscode%3A200&output=json)60 条；首五个 `id_` 重放 TLS 失败，改[普通 09:48:18Z 回放](https://web.archive.org/web/20230425094818/https://arxiv.org/list/cs/new)实际 200、2,019,159 bytes，三栏 Tue, 25 Apr 23、1–909 结束（New 506／Cross 73／Replacements 330）。不把 909 作为项目审核量；前提是 12 类模型、训练并行、端侧推理系统、检索与规划、生成和动作的主题切片。
- [DataCite 定日检索](https://api.datacite.org/dois?query=client.id%3Aarxiv.content%20AND%20registered%3A%5B2023-04-24T16%3A00%3A00Z%20TO%202023-04-25T16%3A00%3A00Z%5D&page%5Bsize%5D=300)共享原件 1158 个跨领域记录。下列 arXiv 项均逐个精确 DOI 单独核 `client=arxiv.content`/`findable` 并复算 BJT 日期，最早界为 04-25T00:00Z（[同期公告规范](https://raw.githubusercontent.com/arXiv/arxiv-docs/5bf2461bdc0a40e007fff29302c1ff39d52e36d5/source/help/availability.md)周一 EDT 20:00），不把原始提交或登记时刻叫实际发布时间。

## 第一批准入交接

完整题摘从同日 New、对应 v1 原件获取；下表是拟议，不混用现代测量或当前政策。

| 材料及本日登记 | 现有约束 → 待核增量 | 拟分、owner |
| --- | --- | --- |
| [PyTorch FSDP](https://arxiv.org/abs/2304.11277v1) 01:13:28Z | 已有 ZeRO 与 PyTorch FSDP 产品；论文给出的张量视图、dispatcher、缓存分配器及 all-gather 时机如何承载同一抽象，需区分早已发布软件与本日工程证据，核实验模型、实际吞吐和配置。 | 2+3+3=8；`TRAIN-ZERO` |
| [Pipeline MoE](https://arxiv.org/abs/2304.11414v1) 01:16:53Z | all-to-all 不总是必须的唯一流；用张量并行布局、索引切片和节点内 all-reduce 改专家通信和跨节点 PP 组合；必须比较内存/副本、同 token 路由与相同项目预算。 | 2+3+2=7；`TRAIN-DISTRIBUTED-TRAINING` |
| [On-device GPU-aware Diffusion](https://arxiv.org/abs/2304.11267v1) 01:13:13Z | 模型固定后由 kernel/GPU 布局改变端侧可行性；必要比较固定步数、设备、精度、分辨率、真实端到端与孤立优化，不借后来的 Google Blog 数字校准本版。 | 2+3+2=7；`INFER-GPU-MEMORY` |
| [WizardLM](https://arxiv.org/abs/2304.12244v1) 01:37:17Z | 统一人工指令的复杂度覆盖受限；逐步改写指令并混训实验有潜力因果，但需核作者仓提前公开与确版、区分复杂度、数据量和评审模型效果。 | 2+2+2=6；`TRAIN-SFT` |
| [LLM+P](https://arxiv.org/abs/2304.11477v1) 01:18:24Z | 开放文本计划没有正式可达／最优保证；将自然语言实例转作 PDDL 后交已知域求解器，分问题解析、domain 实体与 solver；仅良性任务，不把已知 domain 的最优授予任意输入或自动行动。 | 2+2+2=6；`AGENT-PLANNING` |
| [OpenAI 历史与训练选择](https://openai.com/index/new-ways-to-manage-your-data-in-chatgpt/) RSS 原 `25 Apr 2023 07:00:00 GMT` → 15:00 BJT | 关闭历史可使新对话不进入训练/改进，但当时仍会暂留供滥用检查，展示、训练允许及暂留期限是不同合同；不推出技术实现、当前政策或其时尚计划的 ChatGPT Business 能力。 | 2+2+2=6；`PLATFORM-SECURITY` 或数据治理，待独核定位 |

代表排除/限定：资质类指标（如 2304.12198 行业考试）不作通用模型/系统边界；Google [后续端侧博客](https://research.google/blog/speed-is-all-you-need-on-device-acceleration-of-large-diffusion-models-via-gpu-aware-optimizations/)为后续证据入口而非当窗官方 Blog（本窗 Atom 0），其关于 SD1.5 的样本不与 v1 题摘 SD1.4 合并。其他完整题摘已读：GACER 2304.11745（待区分时间与空间共享粒度是否有实际 QoS 取舍）、LaMP 2304.11406（待核 profile 检索的人口、时间分割与已有评测规则）、AutoNeRF 2304.11241 与 2304.11193（分别是主动采集和触觉辅助动作条件，不合并计同一家族；留第二批）。

机构定日首查：OpenAI News RSS 1492 条当窗一项如上；[Google 原站 Atom 定日](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-24T16%3A00%3A00Z&published-max=2023-04-25T16%3A00%3A00Z&max-results=50) 0。CDX 初查 TLS、GitHub REST 首次 403，后续复尝实得见下，不视故障为无命中。等待首批校准期间可继续非受影响来源。

## 第二批实际题摘与影响判断

下列 exact v1 全题摘及所引段落已读，均在本窗 CS New；各单 DOI 均复算 `arxiv.content`/`findable`，日程下界 `2023-04-25T00:00:00Z`、BJT 落 04-25，登记时刻为登记非实际公告。评分和取舍待独核。

- [LayerNAS v1](https://arxiv.org/html/2304.11517v1#S4) [登记](https://api.datacite.org/dois/10.48550/arxiv.2304.11517) `01:19:21Z`。拟 2+2+2=6，供 `MODEL-TRANSFORMER-LAYER` 的架构搜索边界对照，不把 CNN 结果升级为 Transformer 测量。对多个目标先按资源代价分桶、在桶内比分数，再按层扩展、裁剪。`O(H·|S|·L)` 以候选桶预算和可保留最优前缀的逐层结构为条件，不证明带任意耦合的图拓扑、每候选训练或真实设备测量费为多项式；实验是指定 NASBench / ImageNet CNN 搜索。本站 [Google 博文](https://research.google/blog/layernas-neural-architecture-search-in-polynomial-complexity/)虽标 Apr 25，Atom 原 `2023-04-25T10:20:00.002-07:00` 实属 BJT 04-26，是同族后续介绍，不给本日 Google Blog 增加命中。
- [GACER v1](https://arxiv.org/html/2304.11745v1#S4) [登记](https://api.datacite.org/dois/10.48550/arxiv.2304.11745) `01:24:49Z`。拟 2+2+2=6，`INFER-SCHEDULING`。静态整批或仅并行 stream 不处理粒度失配；将算子合法 batch 分片与多个模型的数据流图段的时序并行分开，组合配置按 profiling 消化空余。在 §5/Fig. 7 比 spatial-only、temporal-only、组合和 CuDNN-Seq 等，工作负载包括视觉、分类 LSTM 和推荐模型的 batch job；SM occupancy 不等在线服务吞吐/SLO，不推 LLM token 流或任意 MIG 迁移。
- [LaMP v1](https://arxiv.org/html/2304.11406v1#S2) [登记](https://api.datacite.org/dois/10.48550/arxiv.2304.11406) `01:16:41Z`。拟 2+2+2=6，`PLATFORM-EVALUATION-SYSTEM`。把输入、目标与可用用户参考历史拆开，评估同模型有无个人资料/检索项；不能因全局 QA 分数高而代签个人条件。§§2–4 是七任务、历史条目与基准固定协议，首版未核出新版时序拆分，不能承诺杜绝身份或时间泄漏、未见用户泛化或部署读取授权。
- [AutoNeRF v1](https://arxiv.org/html/2304.11241v1#S5.SS3) [登记](https://api.datacite.org/dois/10.48550/arxiv.2304.11241) `01:12:34Z`。拟 2+1+2=5，`MULTIMODAL-WORLD-MODELS`。采集轨迹覆盖房间平面不等覆盖用于三维重建的好视点；在 Gibson 模拟场景对比 frontier 和不同 reward 训练的模块化探索，消费端区分新视图、地图、路径、位姿。只拟保采集代理与下游重建接口的错位；不把静态 NeRF 当动作条件的动态模型或真实闭环。
- [触觉与视频预测 v1](https://arxiv.org/html/2304.11193v1#S6.SS3) [登记](https://api.datacite.org/dois/10.48550/arxiv.2304.11193) `01:11:23Z`。拟 2+2+2=6，`MULTIMODAL-WORLD-MODELS`。在良性桌面推物中仅视觉不能充分区分相貌相同但物理性质不同的物体；增设触觉输入与预测不同于动作和视觉条件。§VI-C/Table III 用无接触读数替代触觉时结果接近无触觉模型，支持信息通道差异但替代同时改变分布；仅预测指标，未证更稳控制、可迁任务或新的接触安全保证。

## 当日 Replacements 的实质修订线索

- [A Latent Space Theory v1](https://arxiv.org/html/2304.09960v1#Thmprop3) → [v2](https://arxiv.org/html/2304.09960v2#Thmprop3)；[原作者版本列表](https://arxiv.org/abs/2304.09960) v2 提交 `2023-04-24T16:59:50Z`、实列本窗 Replacements。直接核命题 3 的式 (8) 由 prompt 与示例乘积添加待答输入 `eps(i_{m+1})`，末项从 `eps_0^(m+1)` 改为 `eps_0^(m+2)`；[v2 Appendix E](https://arxiv.org/html/2304.09960v2#A5)显式加入待答输入的潜变量和归一项。注意命题文字仍只说 `eps_0` 是 prompt 与示例最大歧义；要用后一幂式还需核它是否也上界待答输入，不能将短说明当已证，也不能从全同意图模拟推出真实 LLM 机制。§8 同类模拟未提供独立验证这个精确指数。拟重要修订，不重新评分，不把两版界混用；4 月 22 日 v1 的原日期不移动。
- GPU 训练共置 [v2](https://arxiv.org/html/2209.06018v2#S4.SS4) → [v3](https://arxiv.org/html/2209.06018v3#S4.SS5)，v3 从当日 Replacements 定界（原提交 04-24 08:46:16Z）。v2 已含不同大小视觉模型与 Figs. 11–12 的固定分区观察；初稿“老版只在同类训练组合”经非作者校准撤回。v3 实增 §4.5/Table 3 的推荐模型和 ResNet152 在一张 A100 上共置（MIG 对照是共享显存的 compute instances），以及 §5.2 的框架/驱动复测范围。MPS 下两任务各比独跑慢约 4%，但同时推进；`SMACT` 没增加。推荐模型按 102400 iterations 加 validation 的块、ResNet 按 epoch，不能把两种单位当同一吞吐。保 CUDA 11.6/PyTorch 1.13 与 CUDA 11.7/PyTorch 2.0 的软件敏感性，不给隔离保证或在线 P99。重要修订，不重评分。
- Graph-ToolFormer [v1](https://arxiv.org/html/2304.11116v1#S4) → [v2](https://arxiv.org/html/2304.11116v2#S4)，v2 从当窗 Replacements 定界（04-24 17:51:15Z 提交）。对照 §§4–6 的修改：主要是说明重述及调用示例改为显式的节点、边集合，未见同一变更附有新 parser 实现、工具协议版本或新评价对照。保留“示例格式应符合原有参数”的文档变化，不把形式整理当图访问新机制或执行权限；代表排除待独核。

## 机构补检第三次结果

同 UTC 半开窗，`matchType=exact`／`statuscode:200` 过滤、`limit=5`。11 个机构键均实际得到 200/空（含 Z.ai 一次超时后重试），没有当日归档实体，不代读过该机构当日正文或无遗漏。样例 [OpenAI Research CDX](https://web.archive.org/cdx/search/cdx?url=openai.com%2Fresearch&matchType=exact&from=20230424160000&to=20230425155959&filter=statuscode%3A200&fl=timestamp%2Coriginal&limit=5&output=json)；[OpenAI News 新条目当时正文](https://openai.com/index/new-ways-to-manage-your-data-in-chatgpt/)已读，隐去历史栏、不用于训练与 30 天临时留存是不同条件；不是当前政策或当日 Business 已上线。ERNIE develop 精确窗 REST 200/空，不代全来源。

ChatGLM 主支成功返回 [6 条](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-04-24T16%3A00%3A00Z&until=2023-04-25T15%3A59%3A59Z&per_page=100)，已读 [#811](https://github.com/zai-org/ChatGLM-6B/pull/811.patch)、[#739](https://github.com/zai-org/ChatGLM-6B/pull/739.patch)、[#780](https://github.com/zai-org/ChatGLM-6B/pull/780.patch)、[#802](https://github.com/zai-org/ChatGLM-6B/pull/802.patch)及 #811/#802 各自重复出现在列表的源提交补丁。实际只有 README/PROJECT 社区目录，指向教程、问答项目、微调项目或 API 格式适配；没有核心代码新增或当日相应第三方制品首发的证明，需后者原始项目的定日记录才重新评估。用户暂停 Hunyuan 未查。

- Meta 官方作者近窗定点：[The Self-Supervised Learning Cookbook](https://ai.meta.com/blog/self-supervised-learning-practical-guide/)文章标明 04-25，读了核心说明；同家族 [确版 v1](https://arxiv.org/abs/2304.12210v1) 篇名/完整题摘和 04-25 官方 New #461 匹配。文章归纳 SSL 训练目标、模型选择、超参数和评估实践，不凭实践指南当日另计新的已独立验证机制；不把本条日期声称为全 FAIR 旧目录的覆盖。Meta 官方现有列表也邻近其他文章，实际打开 [Meta Lattice 正文](https://ai.meta.com/blog/ai-ads-performance-efficiency-meta-lattice/)明确原日为 05-11，非本窗，不以列表邻接移动归属。
- Seed 只重查本窗：共享 [US 2023 论文原始目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)11/11、无下页，换算原 PublishDate 无 04-25；US 官方博客年档无项。MiMo [小米 2025 Q1 官方原披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)首代公开在 2025-04，不把小米其他研究替代本窗。

## 首批材料的早发边界

- [WizardLM 作者仓同期实体](https://web.archive.org/web/20230425145811id_/https://github.com/nlpxucan/WizardLM)在 BJT 04-25 22:58:11 真实重放 200；同窗 README 已链接 `2304.12244`，列 Evol-Instruct 与开发用的 70K 指令及演示，页面的提交列表亦落 04-25。精确 CDX 从 04-01 至本窗结束只有这条 200；这是仓页公开的上界，不按原投稿日期前移，也不把随论文提的成果都宣为此前不存在。另核 [Microsoft Research](https://www.microsoft.com/en-us/research/publication/wizardlm-empowering-large-language-models-to-follow-complex-instructions/)只标 2023-04，不能替代本窗原件。
- [PyTorch 2022-03-14 FSDP 介绍](https://pytorch.org/blog/introducing-pytorch-fully-sharded-data-parallel-api/)真实已载 1.11 prototype、FairScale 来源、参数/梯度/optimizer 的分片及早期 1T/175B 训练数据，2023 当窗不是机制或产品首发。若接纳 [2304.11277v1](https://arxiv.org/html/2304.11277v1)，只审 exact v1 相对旧公告新增的共享参数视图、内存分配器/并行重叠条件、公开新测量，不拿两版绝对 TFLOPS 冒充同环境的增益。
- LLM+P v1 指向 [原作者仓](https://github.com/Cranial-XIX/llm-pddl)；本窗及此前两月的精确归档键为 200/空，API 403 无早出记录可核。以实际 arXiv New 与确版登记证明本日 arXiv 事件；不作无更早制品、任意任务可达或部署工具权限断言，证据限良性规划问题。

原榜定位供非作者核验：本地 `/tmp/asd-20230425-cs-main.html`，SHA-256 `db56a1c22ddaeb1d5ae8f7b56e34610cb3d78e983ae9115ea4e8aadea91d5988`。首批 FSDP 49、Pipeline MoE 118、端侧扩散 43、WizardLM 475、LLM+P 147；OpenAI 项来自 News。第二批 LayerNAS 164、GACER 276、LaMP 112、AutoNeRF 31、触觉视频预测 12。Replacements 中 GPU 训练共置 695、潜在意图理论 885、Graph-ToolFormer 908。编号是原公告位置，非逐条审核统计。

**续跑：**[非作者准入](ADMISSION_INDEPENDENT.md)已通过 11 项和两个重要修订；确版 HTML 原件在 `/tmp/asd-0426v1/`（stem 含版本号），公开正文与正式判断见日报。FSDP 的窄 Books 预案另存，未写书，后续交 PRE 和整日独立复核。
