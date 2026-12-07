# Daily Research — 2024-09-25

**规范：** V3
**窗口：** 2024-09-24 ～ 2024-09-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T20:52:24+08:00

## 1. 结论

跨层共享 KV 时，全局状态的生产层深度仍会改变长文表现。MixAttention 的固定拓扑对照支持这一区分，Ch45 已补生产层、复用范围和可验证回退。Nemotron-51B 与 Gemini 新生产版本均保具体系统和可见渠道；可用 API、兼容的模型工件和所测硬件成本分别计证。另有模型配置及精确修订需按历史角色使用。

恢复 09-24 arXiv 原榜 810 New、89 Cross、449 Replacement，按登记主线做初筛和必要相邻差分。正本共有 38 个家族，10 项深入、28 项标准，均已独立通过。来源保留项在 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)和 [API 日志](https://developers.openai.com/api/docs/changelog) 09-12→09-26 旧窗之间。 | 受阻 | 旧日的 Research 出版清单未恢复，现首屏不能证明日级完整。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、[API 日志](https://docs.anthropic.com/en/release-notes/api)和 Contextual Retrieval 具名旧事件。 | 受阻 | 原技术文章和 Cookbook 已按前日定点，但目前缺该日期的完整一方研究目录。 |
| SRC-GOOGLE-AI | [DeepMind p4](https://deepmind.google/research/publications/page/4/)、[Research 2024](https://research.google/pubs/?category=2024)、[Gemini API 09-24](https://ai.google.dev/gemini-api/docs/changelog#09-24-24)，当日 [Vertex](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)与开发者原文。 | 受阻 | 当日精确版本与服务条件已核，旧研究总册未恢复。已停止的 OpenReview 不触发。 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/)、[AI Blog p9](https://ai.meta.com/blog/?page=9)、[当月工程档](https://engineering.fb.com/2024/09/)和相邻具名发布。 | 受阻 | 同一方研究日窗口无可证完整切片。 |
| SRC-QWEN | [Blog p6](https://qwenlm.github.io/page/6/)Qwen2.5/衍生体 09-19 发布和 [72B AWQ 主分支历史](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct-AWQ/commits/main)。 | 已检查 | 只覆盖已定点工件与可见博客。 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/)、[API 日志](https://api-docs.deepseek.com/updates/) 09-05→12-10。 | 已检查 | 版本日志夹窗内无新成员，官网精选不代替其他旧日目录。 |
| SRC-MOONSHOT | [Blog](https://platform.kimi.com/blog)当期 09-02 后至 2025 年初，[GitHub](https://github.com/MoonshotAI)、[平台历史](https://platform.moonshot.cn/docs/changelog)的 2024 年 9 月段。 | 受阻 | 联网搜索只有月标，无该项目准确公开日及原说明。 |
| SRC-TENCENT-HUNYUAN | 按用户要求整源和同身份均停止。 | 受阻 | 未请求，明确恢复后再定点。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[News p3](https://www.zhipuai.cn/zh/news?page=3)09-12→10-28、[组织](https://github.com/zai-org)、[CogVideo #336](https://github.com/zai-org/CogVideo/pull/336)定点区分 09-23 PR 与 09-24 原实现合并。 | 受阻 | 现行研究目录不能恢复本日旧索引；仅具名精确角色。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)与 2024 两组官方分页，分别 0/20/40。 | 受阻 | 条目与分页 total 矛盾，不能证明日窗完整。 |
| SRC-BAIDU-ERNIE | [博客](https://ernie.baidu.com/blog/zh/)、[Release](https://github.com/PaddlePaddle/ERNIE/releases)、[sitemap](https://ernie.baidu.com/sitemap-0.xml)有界。 | 受阻 | 无本窗旧研究日志的原始条目支撑。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)官方项目及[首期预印本](https://arxiv.org/abs/2505.07608)。 | 不适用 | 2025 才公开。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)、[GitHub](https://github.com/MiniMax-AI)及中英 news p9–10。 | 受阻 | 当前导航与新闻不含可恢复的历史技术总册。 |
| SRC-ARXIV | [09-24 03:34Z 完整原榜](https://web.archive.org/web/20240924033445id_/https://arxiv.org/list/cs/new)与[15:32Z 回放](https://web.archive.org/web/20240924153225id_/https://arxiv.org/list/cs/new)同字节；DataCite 当日补证。 | 已检查 | 只核约定主题和具名差分；宽榜与 DOI 不算入选数。 |
| SRC-OPENREVIEW | 精确 arXiv 版本及可读作者正文支持评述；已停身份保持原停点。 | 未触发 | 没有申请进入已停止的原刊或受挑战入口。 |
| 表外：[NVIDIA](https://developer.nvidia.com/blog/advancing-the-accuracy-efficiency-frontier-with-llama-3-1-nemotron-51b/) | 按相邻日交接的 Nemotron-51B 精确身份去重，HTML 发布 UTC 09-23T16:41:34Z，对应北京时间 09-24。 | 已检查 | 作者技术和 NIM 服务公告当日可证；HF 对象时间、下载公开和后续 Puzzle 论文另有证据角色。 |

[来源、时间与原始入口](../_sources/daily-20240925/SOURCE_NOTES.md) · [arXiv 候选、差分与排除](../_sources/daily-20240925/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Gemini 1.5 -002：固定版本、别名与 Vertex 上线边界](https://developers.googleblog.com/en/updated-gemini-models-reduced-15-pro-pricing-increased-rate-limits-and-more/) | 2024-09-24 | 两项具名生产版与 latest 别名更新，并分开共享配额、长窗及结构化输出的 GA／预览。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [YOURA：用模型读出的反应给长文片段排序](https://arxiv.org/html/2409.13695v1) | 2024-09-24 | 用解码模型的末段 attention 估计句子的取证作用，与切分和下游解码分账。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [移除 LayerNorm：按层关闭再续训](https://arxiv.org/html/2409.13710v1) | 2024-09-24 | 区分逐层关闭、位置次序和可恢复训练预算。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [WebQuest：单屏、多屏相关证据与完整轨迹](https://arxiv.org/html/2409.13711v1) | 2024-09-24 | 将视觉屏内读数、跨屏组合和导航干扰分别验。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [规则外推：匹配训练数据后对照不同模型](https://arxiv.org/html/2409.13728v1) | 2024-09-24 | 用长度与重复变化的特殊语法，将测试 loss 与规则外推准确率分开。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [端侧协作语言模型：共享基座专家与本地专家](https://arxiv.org/html/2409.13931v1) | 2024-09-24 | 把服务端聚合对象与本地任务路由分开，验证用户异构对效果的边界。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SMART-RAG：用相关、冗余与冲突选择证据集](https://arxiv.org/html/2409.13992v1) | 2024-09-24 | 让文档集合的覆盖与矛盾参与选择，而非只逐个评相似。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [SURf：视觉检索同时学习拒用无关证据](https://arxiv.org/html/2409.14083v1) | 2024-09-24 | 同一模型遇外部图文时对有用和无用示例有不同训练监督。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [One-shot World Model：先验训练与任务上下文分开](https://arxiv.org/html/2409.14084v1) | 2024-09-24 | 以先验动力学训练单模型，再从少量目标域轨迹条件化。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [稀疏门路由：上下文改变 token 的专家分布](https://arxiv.org/html/2409.14107v1) | 2024-09-24 | 用编码器和解码器分开的上下文词义诊断门输出。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DilateQuant：扩散量化把权重与时序激活分开](https://arxiv.org/html/2409.14307v1) | 2024-09-24 | 保代数等价的通道伸缩，同时按时间适配激活分布和块蒸馏。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [CXL 内存：按重叠、读写和带宽拆开瓶颈](https://arxiv.org/html/2409.14317v1) | 2024-09-24 | 把多个 CXL 设备的访问路径、局部延时与整机工作负载变化拆开。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Video-XL：片段总结 token 如何消费旧画面](https://arxiv.org/html/2409.14485v1) | 2024-09-24 | 将原视频局部 token 转为按间隔训练的摘要表示，再测压缩与时间依赖。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [EchoAtt：复用注意力矩阵再逐层调整](https://arxiv.org/html/2409.14595v1) | 2024-09-24 | 为若干层共用已形成的注意力关系，并对其值输出另作轻量适配。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [多向量检索 pooling：向量数、量化和索引的配对](https://arxiv.org/html/2409.14683v1) | 2024-09-24 | 比较连续池化和分层聚类，随索引形式分别核质量与空间。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [RoPO：将正交参数化用在偏好更新](https://arxiv.org/html/2409.14836v1) | 2024-09-24 | 偏好训练只沿受限旋转，核指令指标与知识回归是否同时保持。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [UELLM：先分部署拓扑，再分批请求](https://arxiv.org/html/2409.14961v1) | 2024-09-24 | 对模型静态放置和随请求变化的批处理分别核质量服务成本。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MixAttention：跨层 KV 的生产位置与只读复用](https://arxiv.org/html/2409.15012v1) | 2024-09-24 | 固定总层深，比较仅首层全局 KV、更深生产层和滑窗共享的不同质量边界。 3 + 2 + 2 = 7 | 深入完成 | 整合 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从统一跨层共享到-token--depth-自适应残差) |
| [FlashAttention 块派发：全遮挡、无遮挡、混合块](https://arxiv.org/html/2409.15097v1) | 2024-09-24 | 预处理使 kernel 只对混合块加载元素 mask，全块状态各走适当计算。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CSPS：长输入的 prefill 通信和 decode 状态分别分片](https://arxiv.org/html/2409.15104v1) | 2024-09-24 | 用跨 GPU 分工和选择性通信支持长 prompt，区分两阶段成本。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MemBench：回忆、识别和用记忆生成分别验](https://arxiv.org/html/2409.15240v1) | 2024-09-24 | 在同一对话区分找得出记忆、判断该不该用，以及实际回答是否好。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Domino：独立切分张量让 TP 传输和 GEMM 重叠](https://arxiv.org/html/2409.15241v1) | 2024-09-24 | 沿输入行或权重列拆过大依赖块，在后继计算与在途通信之间安排可重叠区域。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Style over Substance：语言评委的评分受表达风格影响](https://arxiv.org/html/2409.15268v1) | 2024-09-24 | 把带可测任务维度的评分与对语气、字数的隐性偏好分开。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [OmniBench：图像和音频均必要时怎样评测](https://arxiv.org/html/2409.15272v1) | 2024-09-24 | 显式保输入模态依赖与文本代理条件，避免只按图文或音文单侧评。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Nemotron-51B：用目标硬件约束搜索非均匀块](https://developer.nvidia.com/blog/advancing-the-accuracy-efficiency-frontier-with-llama-3-1-nemotron-51b/) | 2024-09-24 | 先单独蒸馏候选块，再按部署预算组合并整体蒸馏复核。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Knowing When to Ask：区分统计定位与查表](https://arxiv.org/pdf/2409.13741v1) | 2024-09-24 | 在标量数据访问和更长的表读取间对照事实错误来源。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [端云解码：按 token 分流不等节省端到端](https://arxiv.org/pdf/2409.13757v1) | 2024-09-24 | 把 reward 门阈值、云激活率和可否摊薄端到端调用成本分开。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FastServe v2：给抢占与同栈排队加可比服务配置](https://arxiv.org/html/2305.05920v2) | 2024-09-24 | 补 vLLM、FCFS 与原抢占路径的不同接入特性和 SLO 评价。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [多语指令微调 v2：按相同规模配比复查评委](https://arxiv.org/html/2402.13703v2) | 2024-09-24 | 把多语题意并行性、数据量以及合成／人工源的影响分开。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Representation bias v3：线性反事实不能确证唯一实现](https://arxiv.org/html/2405.05847v3) | 2024-09-24 | 在旧复杂度和可视化实验证据上补充分性与实际路径的区别。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [KV 范数裁剪 v2：新长文任务复核与分层消融](https://arxiv.org/html/2406.11430v2) | 2024-09-24 | 把保留小 key 范数的启发式从旧困惑度对照扩展到长文取证与失败分母。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [格式限制 v2：人工解析对照拆掉量尺歧义](https://arxiv.org/html/2408.02442v2) | 2024-09-24 | 分别核实际 JSON 等格式、答案解析器和人读的正确性。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [SORSA v3：正交罚的凸性和步长声明需收窄](https://arxiv.org/html/2409.00055v3) | 2024-09-24 | 用一维反例检出理论推导的适用域错误，保已独立的微调实验。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [压缩 token：位置坐标与独立重构监督](https://arxiv.org/html/2409.14364v1) | 2024-09-24 | 为前缀压缩表示分开显式坐标和段内监督，比较同预算的重构与下游问答。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [A-VL：图像状态留存与每步读取分离](https://arxiv.org/html/2409.14846v1) | 2024-09-24 | 把层间关注差异与单层跨步漂移分开，为下步留候选但每步只算核心。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Qwen2-VL-72B AWQ：FFN 补齐与 TP8 兼容性](https://huggingface.co/Qwen/Qwen2-VL-72B-Instruct-AWQ/commit/688e28d5b7b74ee3124892519a44f20512017d61) | 2024-09-24 | 同模型量化工件修改后新增 vLLM TP8 的形状兼容目标。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [LINKAGE：参考列表构成会改变长答案裁判](https://arxiv.org/html/2409.14744v1) | 2024-09-24 | 以候选插入分级参考列表取代绝对分数，固定候选查参考数量和质量分布。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ParvaGPU：补六种 SLO 下的空间共享对照](https://arxiv.org/html/2409.14447v1) | 2024-09-24 | 同家族已公开配置器和调度器，本日额外提供外部基线的部署及服务维度比较。 重要修订，不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [Gemini 1.5 -002：固定版本、别名与 Vertex 上线边界](https://developers.googleblog.com/en/updated-gemini-models-reduced-15-pro-pricing-increased-rate-limits-and-more/)

[开发者日志 09-24](https://ai.google.dev/gemini-api/docs/changelog#09-24-24)区分 pro/flash-002、latest 实际重指、Flash‑8B 实验版替代；[Vertex 09-24](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)给两固定 ID GA、2M 只 Pro 的本服务 GA、受控生成 GA，动态共享配额属于 on-demand 调配。多模态工具输入及所列 logprob 仍为预览；[同日官方 Cloud 综述](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/gemini-at-work-ai-agents/)元日期 11:00Z。文章明确这两版可配置的外部 filters 默认不施加，模型自身安全行为仍须另验；SLO、价格另验，作者性能倍数不作生产保证；此前同家族的 Flash Controlled Generation 不重复评分。

### [YOURA：用模型读出的反应给长文片段排序](https://arxiv.org/html/2409.13695v1)

N3 v1 §§3.1–3.3/4.1 T2–4。EASY 句切分后把 query 引起的注意变化读作截取信号；据长文 QA 摘检和上下文比例比较。Mistral 与截断对照可小幅退步。vLLM 表把检索／截断当离线步骤，排除所用模型打分费用，不能作在线端到端加速或模型忠实性。

### [移除 LayerNorm：按层关闭再续训](https://arxiv.org/html/2409.13710v1)

N17 v1 §§2–4/T1–2。用已有 GPT‑2 checkpoint 阶段化关闭归一化并续训，五配置切换次序和学习率不同，部分任务保持、部分退步，据此只能说明小模型的条件可恢复。没有得到代数等价、通用模型可迁移或更快训练的证明。

### [WebQuest：单屏、多屏相关证据与完整轨迹](https://arxiv.org/html/2409.13711v1)

N18 v1 §§3.1–3.3/4.3 T1，分别给截图或相关屏集合，trace 还保留无关中间屏。多屏和轨迹变难，长度、是否已知相关与干扰同时改变。仅固定离线页面任务，不用来推实际 Agent 操作可用性。

### [规则外推：匹配训练数据后对照不同模型](https://arxiv.org/html/2409.13728v1)

N31 v1 §§3–5/T2–4，比较 LSTM、xLSTM、Mamba、Transformer 在规则内拟合与 OOD continuation。LSTM 在一些正则语言更高，配平类上下文无关语言另一结论。有限字母表、规模和模型参量不给自然语言组合泛化保序。

### [端侧协作语言模型：共享基座专家与本地专家](https://arxiv.org/html/2409.13931v1)

N135 §3.2–3.3 Alg.1、§4 T1–2。只聚合通用专家，本地专家和 router 在端上更新；router 用本地验证集、expert 用训练集交替优化。测试困惑度按同构、算力异构与用户语料切片，分流互补有限，不由局部参数保留推隐私防护或产线实时预算。

### [SMART-RAG：用相关、冗余与冲突选择证据集](https://arxiv.org/html/2409.13992v1)

N173 v1 §2–4/T3–4。在指定检索输出上用行列式型集合选择，按相关性和冲突信号消融。事实核验与问答分报，参数按数据调，候选、冲突构造与下游答案评判皆消费成本。冲突分低不等源真值。

### [SURf：视觉检索同时学习拒用无关证据](https://arxiv.org/html/2409.14083v1)

N224 v1 §§2.2–2.4/3.4–3.5 T1、T3–4。以能否改正原有错误来筛正样本，纳入错配和无关图文；在 VQA、caption、分类和随机换序条件比较。受检索器、人群和标注影响，不保证开放数据真实支持或自动审核全部假证据。

### [One-shot World Model：先验训练与任务上下文分开](https://arxiv.org/html/2409.14084v1)

N225 v1 §3及§4/T1–2。普通 GridWorld/CartPole/SimpleEnv 里将不同行为采样上下文与先验类型分开；下游 PPO 在预测模型学习、在原模拟器评价。T1 有早停设置，Fig.2 无早停；不同种子的反退与窄环境不支持真实平台稳定。

### [稀疏门路由：上下文改变 token 的专家分布](https://arxiv.org/html/2409.14107v1)

N241 v1 §3–4 T1–2/Fig.1。比较固定词或相似词对在无上下文和有上下文的路由分布。编码器变化不等解码器统一变化，少专家与较多专家有不同表现；相关性/双峰分布不授通用归因或专家真实任务。

### [DilateQuant：扩散量化把权重与时序激活分开](https://arxiv.org/html/2409.14307v1)

N334 v1 §§3–5/T1–4。调整权重向量幅值再逆补输入通道，分时段校准与额外 BKD。低 bit 时基线 FID 反退，组合恢复作者部分指标。量化前等价不等整步噪声数值相同，耗时/激活、校准和跨采样器质量分核。

### [CXL 内存：按重叠、读写和带宽拆开瓶颈](https://arxiv.org/html/2409.14317v1)

N339 §3–6、T1–4。测异构 CXL/DRAM 以及 ISA/应用依赖的 offcore 等待，按载入、缓存、store 和带宽敏感区估计 slowdown。交错与分层在不同人口、设备和迁移计费下会反转。Ch54 原有层级与有效吞吐原则已承载，这里是具体设备和优化的局部报告。

### [Video-XL：片段总结 token 如何消费旧画面](https://arxiv.org/html/2409.14485v1)

N411 v1 §§2.1–2.2、4/T1–3、Fig.1。每段保摘要 token，后续读口可从压缩的视觉状态取证；长视频任务和单卡 needle 干扰不同。80GB、1024 帧的条件不等任意时长细节无失；权重与代码由[作者仓](https://github.com/VectorSpaceLab/Video-XL#news)列在 10 月，不前移。

### [EchoAtt：复用注意力矩阵再逐层调整](https://arxiv.org/html/2409.14595v1)

N475 v1 §3.1–3.2/Figs.2–3、§4 T1–3。相邻层注意力相似促成计算复用，额外适配和持续训练分别计。TinyLlama 和小模型蒸馏、零样本学习与吞吐配置限制范围，层间余弦相似不能认证功能或长文信息同值。

### [多向量检索 pooling：向量数、量化和索引的配对](https://arxiv.org/html/2409.14683v1)

N525 v1 §2–4/T1–4。将多个文档 token 向量压成较少代表，分别实验全精度 HNSW 和低比特 PLAID；特定语料和 token 截断下比较盘体积与 MRR/nDCG 相对变化。英语与双日文切片限论文人口，检索分与实际答案及 P99 交付分开。

### [RoPO：将正交参数化用在偏好更新](https://arxiv.org/html/2409.14836v1)

N600 v1 方法和 Tables 1–3。双向 Givens 结构使更新受约束，比较普通 DPO 与同等参数消融；普通知识切片的不同结论保留。基础权重、偏好数据、评委与训练成本影响分数，不把正交直接当避免遗忘证明。

### [UELLM：先分部署拓扑，再分批请求](https://arxiv.org/html/2409.14961v1)

N661 §4.1–4.3/§5.3/Fig.4–5 的 profiling、部署与动态批处理两类 ablation。有限异构 GPU、不同连接拓扑与给定任务生产不同 TTF/预算，SLO 未违反比例与吞吐需并读。配置、流量与当时基线决定增益，不推所有服务。

### [MixAttention：跨层 KV 的生产位置与只读复用](https://arxiv.org/html/2409.15012v1)

N684 v1 §§3,5.1–5.4 Figs.3–8，24 层 1.64B active MoE。MA/MA-EndSlide 只复用首层 global KV，MA-Offset/MA-Pairs 含更深生产层并在 RULER 和训练第 3 阶段改善，注意力安排本身随配置改变。滑窗 KV 共用更多跨层时反退，Gauntlet 阅读理解也较弱。H100 SGLang 300 prompts、31K/1K，且当时 sliding-window 内存未优化。Ch45 新写生产层和消费者边界、保经过验证的回退和 compatible checkpoint。

### [FlashAttention 块派发：全遮挡、无遮挡、混合块](https://arxiv.org/html/2409.15097v1)

N723 §4–6、T1 与附录；MEDUSA 树、ALPACA 打包和 LongFormer 三种 mask 比较。无 mask Triton 对这些任务不能算正确基线，计时另外保预处理和前后向；局部密度、复用次数决定跳块收益，设备精度配置改变上限。

### [CSPS：长输入的 prefill 通信和 decode 状态分别分片](https://arxiv.org/html/2409.15104v1)

N726 §3.2–4.2/§5/T3–4。prefill 对照仅序列并行与叠加 TP、可见 KV 稀疏通信以及流水；decode 独立统计 Q/KV 传输和本地合并。固定稀疏量、拓扑和到达流量下的受测吞吐不能代表多租户保质；请求量超容量时队列积累仍导致响应陡增。

### [MemBench：回忆、识别和用记忆生成分别验](https://arxiv.org/html/2409.15240v1)

N790 v1 §§3–5/T4 与生成结果、人工一致性附录。查询与阈值条件，给定金记忆与自动检索分别评价；两语的总体召回不足，高分 embedding 也无法代替生成端具体验证。受合成素材、人物与评委一致性约束，不推线上长期隐私或个性化质量。

### [Domino：独立切分张量让 TP 传输和 GEMM 重叠](https://arxiv.org/html/2409.15241v1)

N791 v1 §3.2–4.3、§5/T1/Fig.9。代数上等价于受测 TP，统计通信能否被遮蔽，字节与实际同步仍存在；只报网格搜索最佳点且 GPT‑3 最小 microbatch 2 被排除，不能把作者峰值带到任意负载或数值条件。Ch36 专有通信预算已覆盖通则。

### [Style over Substance：语言评委的评分受表达风格影响](https://arxiv.org/html/2409.15268v1)

N805 v1 §§3–5/T1–3 的受控良性文本比较。不同 judge 在格式和核心任务质量上的惩罚次序不同，受数据、顺序、reference 和明示目标影响。安全和真实用户质量另需适用证据，本报告只采风格／内容分离的有效性结论。

### [OmniBench：图像和音频均必要时怎样评测](https://arxiv.org/html/2409.15272v1)

N807 v1 §3.1–3.2/§5 T2–4。比较同时看图听声、将某模态替成文字、以及两个都改文字；部分基线在真多模态近随机，代理条件改善。人工描述、问题生成与选项均会改变信息分母，不能把纯文本可做当作原模态感知。

### [Nemotron-51B：用目标硬件约束搜索非均匀块](https://developer.nvidia.com/blog/advancing-the-accuracy-efficiency-frontier-with-llama-3-1-nemotron-51b/)

作者公告 `2024-09-23T16:41:34Z`，本窗 09-24。正文 Figs.2–3 将 teacher 中间态输入候选块比较输出，Puzzle 搜索让替代 attention/FFN 满足内存与吞吐约束；最终整体更新仍付成本。作者 Table2/3 比指定质量分与 Inference/NIM 配置，H100 单卡对应 FP8，当前同一方模型卡列 BF16 可用双卡，不能将两精度当同负载。HF 对象历史不能定当日权重公开，11 月 `2411.19146v1` 另属后到机制稿。

### [Knowing When to Ask：区分统计定位与查表](https://arxiv.org/pdf/2409.13741v1)

N42 exact PDF，§Approaches 与 Evaluation/T2+。RIG 从模型文本定位统计并查询结构化库，另一 RAG 向模型交可读表及原问题；分别检测查错变量、条件和读表错误。多数评验由团队做，官方来源、统计口径与样本选择决定能否核验，不授任意查询正确。

### [端云解码：按 token 分流不等节省端到端](https://arxiv.org/pdf/2409.13757v1)

N56 exact PDF §§2–4。当小模型候选低于门阈值时由云模型处理，在 GSM8K、MBPP 普通任务 sweep 固定 reward threshold。升阈提高部分质量但使用云更频繁，所有 token 拒收时还先做端与评估；缓存或路由/网络成本的进一步改造另列，结果不等严格目标分布等价。

### [FastServe v2：给抢占与同栈排队加可比服务配置](https://arxiv.org/html/2305.05920v2)

R932 [v1](https://arxiv.org/html/2305.05920v1)已给跳级 MLFQ、迭代抢占和 KV 放置方案。v2 §6 T2 与延时/goodput Figs.8–13 新加入 vLLM、FastServe-FCFS 与多 Trace 条件；PagedAttention、PP、kernel 和策略在系统间共变，仅同 FastServe FCFS 的局部对照能提供调度方向证据，不用巨大情景差额给普适速度。

### [多语指令微调 v2：按相同规模配比复查评委](https://arxiv.org/html/2402.13703v2)

R1025 [v1](https://arxiv.org/html/2402.13703v1)已评多语混合和 GPT‑4/IPD 人工部分。v2 §§5.2–5.4、T2、Figs.1/3 对齐 Bactrian-X-small 和 LIMA-X 数量并分别读 24EU‑7B 与 Mixtral，不同机译／合成方式、题、标注和语言都可能共变。特定 MT-Bench-X 的第一轮优势不能给任意低资源语言外推。

### [Representation bias v3：线性反事实不能确证唯一实现](https://arxiv.org/html/2405.05847v3)

R1104 [v2](https://arxiv.org/html/2405.05847v2)已含 PCA、t-SNE 和下游偏置。v3 §6.1/Fig.13 与 §8.1 新明确，能改某个受控 label 的线性干预不排除被覆盖的非线性机制。合成 MLP、预测特征输入和局部分类器范围。09-22 Daily 的 09-21 DeepMind 期刊摘要不作该版正式全文输入。

### [KV 范数裁剪 v2：新长文任务复核与分层消融](https://arxiv.org/html/2406.11430v2)

R1153 [v1](https://arxiv.org/html/2406.11430v1)已给小范数具有高 attention 的局部相关性。v2 §Experimental Evaluation/Figs.4–6 与 App.A/B 独立分语言建模、needle、passkey 与真实长文子任务，Llama 3.1 8B 与 Llama2 80K 的行为分别查看，50% 的近保持与 90% passkey 不能混用。保低范数，丢高范数；随机或反向对照反退，不证明范数替代 q·k，也不授普适驱逐比例。

### [格式限制 v2：人工解析对照拆掉量尺歧义](https://arxiv.org/html/2408.02442v2)

R1186 [v1](https://arxiv.org/html/2408.02442v1)已有格式对比、正则及 Haiku parser、附录两模型。v2 T5 新从 Last Letter、Shuffle Object、GSM8K 各抽 100 个输出，将 GPT‑4-turbo 解析与人工解析比较；该一致性限抽样人口、规则和模式，未保证全语种全结构或哪种格式总劣。

### [SORSA v3：正交罚的凸性和步长声明需收窄](https://arxiv.org/html/2409.00055v3)

R1208，[09-05 Daily](../05/README.md)已有 v1 算法实验，[v2](https://arxiv.org/html/2409.00055v2)已有略式正交罚分析。v3 Eq.8 与 Thm5.1–5.3/App.B 固定 V=1 后只剩绝对值函数 abs(u²−1)（见[理论侧记](../_sources/daily-20240925/PAPER_NOTES.md#重要修订判定)），在 −1、1 取零、0 取一，故非凸，±1 处非可微。B.2 只界函数差且依赖因子范数。B.3 Eq.21 假设 Lreg=kηd 得 γ<2/(kηd)−Ltrain/k，v3 Eq22 漏了 /k。B.4 的 Weyl 加法界若转换相对界需明确每个奇异值的下界。理论结论不采用，也不推翻小样本定性训练对照。

### [压缩 token：位置坐标与独立重构监督](https://arxiv.org/html/2409.14364v1)

N360 v1 §2、§3.1–3.3 T1–3、§4。基于 ICAE，给各压缩 token 分配其原段中部位置并用训练头直接恢复各段，与 AE 的因果前缀捷径分开。固定 15× 时分别消融，T2 的下游 BLEU 随位置处理变化，LoRA rank 变更亦有影响。继续预训练重构、PwC 问答和 GPT-4o 局部偏好分开，15× BLEU 不能换成 KV 峰值或服务吞吐，未复查其他位置方案。

### [A-VL：图像状态留存与每步读取分离](https://arxiv.org/html/2409.14846v1)

N606 v1 §3–4 Figs.4–6。按各层末文本读数定核心与辅助，弱者淘汰，每 K 步重读保留辅助集合刷新核心。Fig.5 的 30% 集合在 OCRVQA/LLaVA1.5-7B 中数步后会漂移。§5 T2 对照明确改为带 KV 的 FastV 方案，都是 50% KV，非原 FastV 的无缓存目标，且不支持等价；Fig.7 仅 PyTorch/A40/LLaVA1.6-7B，峰值读与持久容量各算。

### [Qwen2-VL-72B AWQ：FFN 补齐与 TP8 兼容性](https://huggingface.co/Qwen/Qwen2-VL-72B-Instruct-AWQ/commit/688e28d5b7b74ee3124892519a44f20512017d61)

原 HF 主分支历史 09-24T06:06:32Z；diff 对父 0cb5bb4 把 config 中 intermediate_size 29568→29696，同时替换 11 个 safetensors LFS 指针与权重索引，作者说明补零面向 TP8。两维度都可整除 8，但分片维 3696→3712，原补丁未说明具体失败检查，需精确 loader 或运行日志才能确认其他对齐约束。跨版本链接不证明实际 GPU 上线，次日另有 corrupted-checkpoint 修复，不能回填当日工件；同族 09-20 已记 72B 发布。

### [LINKAGE：参考列表构成会改变长答案裁判](https://arxiv.org/html/2409.14744v1)

N555 v1 §§3.2–3.3、5.1–5.3 T2–6。多级人工参考、单级参考扩写和无参考时的 GPT-4 代标签分开；T6 固定候选，增加参考在 ANTIQUE 与 TREC-DL-NF 上方向可异，点式有参考本身也提高。相关性依赖人口、裁判和参考构造，不能推出标签真值或任意长答案收益。[ACL 正式刊载](https://aclanthology.org/2024.findings-emnlp.410/)为 2024-11，原榜 comments 的刊载字样不是早于本窗的公开日期。

### [ParvaGPU：补六种 SLO 下的空间共享对照](https://arxiv.org/html/2409.14447v1)

New #394 是 arXiv 首列。[08-16 Zenodo 工件](https://zenodo.org/records/13329588)内 32d4890 已有 MIG+MPS 配置、分配器、11 个模型 A100 profile 与 6 组 SLO 和本方法部署结果。v1 §IV-A–C TIV、Figs.5–9 另以 gpulet、iGniter、MIG-serving 比设备数、分区内闲置、外部碎片、批级 SLO 与调度耗时。各基线能力和时钟不同（MIG-serving 采用快算法），把 §IV-D predictor 的扩模另计。只支持该 11 DNN 服务、A100 80GB／六组参数，不推出各类模型、请求尾延迟或热重配置无中断。

## 5. 缺口与下一步

**本窗终态保留项。** 当天可核的公告正文、服务版本和正式原榜可用。§2 标为受阻的历史研究目录，需要接收相应日期的原档分页或带作者发布日期的文档后才定点重开。Seed 的分页字段无可用日级全档，Kimi 的首次联网搜索仍缺日级原件，腾讯混元继续用户整源停止。保留项不用于正面证据、Books 或无遗漏断言，原件到达后只定点重开对应行。

**具名复判。** [TracrBench](https://arxiv.org/abs/2409.13714v1) 的七月 ICML Workshop 原稿实含相同编译验证和困难度对照，按同核心关闭。[ParvaGPU](https://arxiv.org/html/2409.14447v1) 的 08-16 ZIP 已核，保新论文给出的同比较证据，不重计核心算法。

**窗外。** NVIDIA Puzzle arXiv `2411.19146v1` 为 11 月同家族后到论文，不能代签本日 NAS 细节或原始模型卡公开下载日。Video-XL 权重与代码在 10 月另有原作者仓工件。Google DeepMind `2405.05847` 在 09-21 只有日标和摘要，同家族本日期刊／arXiv 角色按 precise edition 分验。

## 6. 复核

复核者：/root（非作者）

结论：通过

独立核 09-24 两份完整回放和 810/89/449 的三角色边界、历史机构目录停止点和全部 38 家族的原稿与可复查量尺。逐项核重要修订及局部数学反例，区分更新论文与已有实验。重点复判 TracrBench 七月活动方原稿的同方法与同数量，及 ParvaGPU 08-16 发行 ZIP 中实际的两个调度器、11 模型 profile、六个 SLO 配置和本方法输出。后者 §IV Figs.5–9 的外部对照是独立新证据，SLO 图为批级，原代码未重算新机制。核 Gemini 命名/渠道、Nemotron 精度设备和 Qwen 兼容补丁，抽查普通题域、产品重复及无实质版本变化的排除，未将抽样作全量证明。

Ch45 §从统一跨层共享到 Token × Depth 自适应残差的固定共享与训练期随机深度之间只新增一段及空行，绑定 `SF-2024-ARXIV-2409-15012`。写前 `132e7b32b9e43…`，写后 `0e4dd596013ea…`，index `bc8b61d6cc2aa49b42e8bc162303fe19cd09c763` 保持，原文 §5.1–5.4、单 H100 测量及原书两侧已分别读取。V3、仓库内链接与 Git 空白检查通过。
