# 第76章 RAG

**Knowledge Tree:** Part VII Agent：从回答问题到执行任务
**Stable Knowledge Node ID:** `AGENT-RAG`
**Legacy Chapter:** Ch72
**Status:** 本版定稿

**Roadmap Intent:** 用检索把外部知识动态注入上下文。

## 本章要回答的问题

为什么参数中的知识不足以支撑可更新、可引用的系统？RAG 是向量数据库加 Prompt，还是 retrieval 与 generation 的联合信息系统？为什么检索到正确文档仍可能回答错误？

本章的核心判断是：**RAG 用运行时检索把非参数化 evidence 注入 Context，使知识可更新和可追溯；可靠性取决于 ingestion、retrieval、packing、generation 与 evaluation 的整条链，而非某一个 embedding model。**

[上一章](./75-context.md)已经把 Context 定义为一次调用实际可见的工作集，本章接着问：其中的外部证据从哪里来，经过哪些选择才有资格进入这个工作集？先沿一条最小证据路径区分原文、候选与实际输入，再分别展开入库、匹配表示、重排与证据充分性，最后处理多轮检索和索引生命周期。文档缓存、参数载荷与 Agentic Retrieval 都是这条主线上的条件分支，不是必须依次升级的产品版本。

首次顺读可从[单条证据](#先沿一条证据走完检索与生成)进入，随后用[入库](#offline-ingestion-不是预处理细节)、[在线链](#online-retrieval-pipeline)、[证据充分性](#relevance-不等于-sufficient-context)和[更新与撤销](#freshnessdeletion-与-consistency)逐段定位问题。遇到具体的召回或成本瓶颈，再回看表示、索引和重排分支。

## 参数化知识的边界

在领域稳定、问题通用且不要求逐条引用时，把知识学进参数是合理起点：调用不必等待外部检索，也不需要维护每份文档的在线索引。但当回答必须服从今天发布的修订、某个用户的读取范围或可回查的原文时，参数中的“可能知道”就不足以说明本次回答的证据资格。

模型参数中的知识：

- 更新需要训练或后训练；
- provenance 难以直接定位；
- 对私有、时效性和长尾数据覆盖有限；
- 不能天然执行 per-user authorization。

RAG 引入外部 corpus：

```text
query x
→ retrieve documents z
→ generate y conditioned on x, z
```

原始 RAG 工作把 parametric generator 与 non-parametric dense index 结合。工程系统进一步拆成 ingestion、index、query、rerank 和 context assembly。

### 先沿一条证据走完检索与生成

沿用前两章的工单 T-42。假设它涉及服务 A，处置说明需要引用现行的请求超时：内部资料保留旧版的 10 秒、现行版的 30 秒，以及别的服务中措辞相似的配置。这里的“最新”是当前生效且适用于服务 A 的版本，不是更新时间最大；即使某份草案更新，未生效或无读取权限也不能充作依据。关键词或向量匹配解决“先找哪些候选”，不能单独裁决归属、有效期和权限。即使现行版被召回，重排也可能把旧版放前，packing 可能截掉适用条件，reader 还可能沿用参数中的旧值。

因此要保留三份不同对象。令 `D_K(x)` 是 query `x` 的初检候选，`E(x)` 是经权限、来源与适用条件检查后选出的证据，`C(x)` 是序列化、去重及预算裁剪后真正送给 reader 的内容；答案生成读取的是 `p_theta(y | x, C(x))`，而不是尚未进入窗口的整个 corpus。`D_K` 中包含正确文档，只证明它仍有机会被采用；`E` 足够也不证明 `C` 保住了必要 span，更不证明 reader 的每个 claim 都受这些 span 支持。

即使只剩两篇文档，怎样让生成器读它们也有区别。拼接是把两篇一起放进 `C(x)`，直接求一次联合输入下的回答概率。[原始 RAG §2.1–2.2](https://arxiv.org/pdf/2005.11401)用双塔检索器 DPR 取候选，让生成器分别读每篇文档，再对“依据哪篇文档生成”这个未观测的变量求和，称为边缘化。求和放在整句还是每个位置，结果会一样吗？

固定两篇文档，各占一半检索权重。假设要给“30 秒”这段输出打分，示意中只计两个目标 token。第一篇文档下，生成第一个 token 的概率是 0.9，给定正确的第一个 token 后生成第二个的概率是 0.1；第二篇下分别为 0.1 和 0.9。两条分支读到的是同一个目标前缀。先让同一篇文档解释整段，再试每步都按原权重混合：

```text
RAG-Sequence：先乘后加   0.5 × (0.9 × 0.1) + 0.5 × (0.1 × 0.9) = 0.09
RAG-Token：  先加后乘  (0.5 × 0.9 + 0.5 × 0.1) × (0.5 × 0.1 + 0.5 × 0.9) = 0.25
```

只计第一个 token，两式在相同候选、权重和生成器下都给 0.5。差别出在第二步：前一种要求两步共用一个文档变量，后一种允许两步依赖不同文档，却不需要再检索一次。若把前一种也拆成逐步计算，看到第一个 token 后，两篇文档的后验权重已从各半变为 `(0.9, 0.1)`，于是第二步给 `0.9 × 0.1 + 0.1 × 0.9 = 0.18`，乘回 0.5 仍是 0.09。这种[按前缀更新权重](#文档也可以成为独立生成分支而不只是拼接片段)和 RAG-Token 每步用固定检索权重不是一回事。分数更高也不能证明“30 秒”适用：若正文给默认值、另一篇列例外，仍须核实两处原文和服务 A 是否落在例外内。

即使送入 reader 的 `C(x)` 不变，生成时间也取决于解码各层实际读取多少证据。对已编码的 passages，[FiD 的受限对照](https://arxiv.org/pdf/2310.13682v1)用解码中的 cross-attention 选出后续层继续读取的 encoder tokens；这既不改变索引、检索和输入 packing，也不等于驱逐 decoder 自注意力的 KV。每题已检索 100 个 passages、单加速器、batch 1、beam 4 时，MS MARCO 上 FiD-Base 在作者 2% 质量下降界内的 62.2% 时延降幅来自过滤和 CALM 层早退的组合，不是过滤单项或全请求收益。另一个按质量选参的 ELI5 测试对照中，仅过滤虽提高 ROUGE-L，却让 F1 从 31.46 降至 30.32。应结算检索、编码、token 选择与 gather、解码及支持证据和终答的独立回归；关键证据易丢、质量或净收益不稳时，保留同一 `C(x)` 的完整读取。<!-- source-family:SF-2023-ARXIV-2310-13682 -->

这个区分直接决定排查顺序：原文是否被正确入库、初检是否找到、准入是否排错、packing 是否保全、生成是否忠实。对示例，拟议说明中的“30 秒”应回指当前适用的原文版本与位置，并能说明旧版为何不适用。版本不明时按可用授权回读原文，缺读取权限就保留未确认状态，而不是以更高相似度代替核验。即使证据完整，也只回答了“该写什么”，尚未回答“谁能写”和“是否已写”。下面先讨论库的规模与表示为何也受这条证据路径约束。

### 扩库与缩库都必须回到指定 Reader 的净收益

生成器变大不是补知识缺口的唯一预算轴：若瓶颈在证据可得性，可以保持交给reader的文档数与格式不变，先扩大被搜索的corpus，再与更大generator在同一问题人口上比较。[受限模块化RAG对照](https://arxiv.org/html/2510.02657v1)中，小模型配较大库可在部分质量指标追平更大模型的小库条件，但这不等扩大每次context，也不是任意语料或模型的单调替代律。库内容/分片顺序、retriever/reranker、实际支持与generator须分账；答案词串出现不证明充分证据，closed-book错题的成功率也不能直接除全题覆盖率当利用效率。更多索引带来编码、存储、更新和跨shard查询费用，小模型不自动等于更低完整成本。证据仍缺、噪声增多或质量/总预算不合时，保留较小可信库、原generator或更强检索/独立支持核验，不由一个追平阈值批准普遍扩库及无幻觉。<!-- source-family:SF-2025-ARXIV-2510-02657 -->

即使返回文档数固定，检索净收益也须按 reader 与原回答状态重验：分别统计无检索原已答对的保留率、原答错的纠正率，不能只报告救回样本或总体均值。[M4-RAG 的受限多语多模态对照](https://arxiv.org/html/2512.05959v1#S3)中，部分较大 reader 在相同 top-5 检索条件反而低于无检索，另一些 reasoning 模型仍获益；这不是“更大必不需要 RAG”的规模定律，也不由相关性切片识别内部知识惯性。模型族、语言、retriever、索引与提示共同定义这个工作点。

对照的权限还应分开：库构建使用答案扩展 query、线上使用原问题/图像、以答案作检索 query、以及直接给参考 context，是不同信息条件；生成 caption 充当的参考更不是真实事实 oracle。应保存这些来源与推理配置，另核最终答案和引用支持，不能把参考分数叫理论上界。全部建库/翻译、人校、caption teacher、检索编码、生成与 judge 都付费；检索噪声、语言支持或净质量不足时，保经核无检索分支、较可信检索及原文核验，不让原模型记忆或新增 context 自授事实权威。

<!-- source-family:SF-2025-ARXIV-2512-05959 -->

固定可见 token 也不能把返回文档数当成已控制的噪声预算。[一个受限的 MuSiQue 对照](https://arxiv.org/html/2503.04388v1)始终保留支持文档，用原检索结果里的非支持文档做干扰，逐档减少文档数，再用余下文档的同源原文补齐 token 总量，并尽量对齐支持信息的位置。等长多档对照中，Llama-3.1 和 Gemma 2 的答案词面 F1 通常随文档增加而下降，Qwen2 各档差距小；换成随机 Wikipedia 段落，受试大模型的趋势反转。另两组只给未扩展的支持文档或不给文档，检验的是不同信息条件，不能混入等长曲线。评估应分开记录可见 token、支持文档、返回文档数与干扰来源，在同一 reader 下分别核验支持覆盖和终答。补入文本与分段边界仍共同变化，顺序和 prompt 未系统比较，不能把分差只归于文档数，也不能用词面 F1 证明事实支持。构造配对、标注支持、重排与终答回归均计费；匹配失败时保较小的已核支持集并回读原文。<!-- source-family:SF-2025-ARXIV-2503-04388 -->

外部库也可按指定reader的行为作条件化缩减，而不只不断扩库：先从原句生成可由该句回答的QA，用当前模型无检索时的答题表现训练句级读出，再提出可从这份索引省掉的候选；线上另用query router决定是否检索，并让reader学习有相关、干扰与无文档三种输入。[Zero-RAG的受限分支](https://arxiv.org/html/2511.00505v1)把离线corpus选择与在线调用选择接起来，但QA上的高分只说明该模型/模板/人口下能答，不证明永久掌握、全部问法不再需要原文，或原句没有新版本与引用价值。原始证据仍须保留可恢复路径，pruned index要绑定reader/checkpoint、QA producer/筛选、score方向、阈值及源库revision；更换模型、任务或原文后须重新验收，不能把consumer条件分数当全局内容删除权限。<!-- source-family:SF-2025-ARXIV-2511-00505 -->

这条路径以制备QA、评分与训练selector的离线费换取较小索引及少部分检索，还可能永久漏掉被误判为已知的证据；后继reranker不能恢复已删句。有限Wiki实验的剪库仍伴质量反退，router与抗噪训练同时变化也不证明收益都来自删库；原评分方向/阈值叙述不一致时，更不能直接照录成生产recipe。应分别比较完整库/缩库、检索/跳检索及原/适配reader，并计入全部QA、全库预测、重建、路由、训练和独立支持核验，不将检索阶段平均提速当同质量全请求净省。长尾、时效、引用或净收益不足时，保留完整可信库、普通检索与原文回读和Unknown；当前无检索答对不批准证据缺席，也不让模型记忆覆盖来源authority。

如果当前问题是否调用检索也是可训练接口，可以先让答题策略学会在有、无检索两种权限下工作，再按这个冻结策略的多次无检索回答生成问题级路由标签。这样训练标签对应一个明确 reader、解码和判分，不是永久掌握某条知识的声明。[AdaSearch 的受限分支](https://arxiv.org/html/2512.16883v1#S3)把决定和答题分作两次调用，后者不读取前次决定的生成历史；同一个请求的两个调用、检索、全部训练 rollout、判分及来源核验仍须一起结算。标签来自字符串匹配和阈值，检索也可能伤害本来答对的题。若同一人群中总是决定不检索，正类比例为 p，则按正类精确率和召回率定义的 F1 为 2p/(1+p)，不能把表中等于 p 的例直接认作同一定义的实测。只比较明确工作点的回答正确与总查数，少查不等逐次都没有必要。标签、时效或引用资格不足时保常规检索、原文回读与独立支持测量，不以低调用或未核量尺批准更会判断未知。<!-- source-family:SF-2025-ARXIV-2512-16883 -->

### 外部知识放在哪里是 Workload-dependent Branch

上面的例子显式取回原文，最容易展示适用条件与引用；当相同材料被反复消费时，也可以把部分计算移到离线。这里改变的是证据的交付载荷，不能因此取消原文身份、更新和撤销责任。

同一文档可以每次放入 context、预计算成 KV representation，或通过 parameter adaptation 吸收。三条路径分别交换 retrieval latency、memory/compression、更新成本和 forgetting：context 最易更新但消耗窗口，KV 加速重复前缀却绑定模型/layout，参数化可以减少在线提示的原文长度，却把成本移到训练、权重资产和更难的撤销与来源核验。<!-- source-family:SF-2026-ARXIV-2609-17346 -->

选择应绑定访问频率、更新率、provenance/删除义务、质量和 serving budget，而不是追求单一 winner。文档频繁变化或需要逐条引用时回退显式 retrieval；稳定高频内容才值得 KV/参数分支，且必须保留原始 evidence 与重建路径。

同样使用权重载荷，也可以把更新留在本次请求。近邻文本到达后，先用它更新临时模型，再用这份模型评分，处理下一个实例前恢复基座。这省去了事先为每份文档构建权重资产，代价是在线梯度、状态隔离与权重恢复。评估时如果查询已经读到了要预测的文本，检索结果可能带入目标信息。作者用每个测试序列的前半检索、后半评估做了额外对照，支持特定 Pile 似然评估下的收益。若要换成线上问答，应固定可见输入检查答案和引用，并把检索、更新及恢复费用一起计入延迟。[TTT-NN v1 §3–4](https://arxiv.org/pdf/2305.18466v1)。

预计算的文档 KV 也可先经过另一模型富化：离线让较大 sharer 和在线 receiver 读取固定前缀及文档，再把融合结果存入 receiver 坐标；查询时只加载该资产并由 receiver 继续生成，不再调用 sharer。[CacheGraft 的受限构造](https://arxiv.org/html/2611.07393v1#S4)以因果 mask 与逐位置 fuser 支持固定 preamble、top-1 条件，不授权把多个独立文档任意拼接；资产须绑定原文 revision、两模型/fuser、模板与位置，并保留重建路径。其单模型对的局部 QA 收益不等净加速，更长输出甚至使在线耗时高于 text-RAG；离线 prefill/fusion、每文档大 KV 存储与刷新仍付费。多文交互、更新或净预算失配时，保留原文 RAG 与完整重算，不由离线资产取得事实 authority。<!-- source-family:SF-2026-ARXIV-2611-07393 -->

逐文参数化也不必把外部知识永久写入共享底模。[Parametric RAG 的受限机制](https://arxiv.org/html/2501.15915v1#S3)离线用每篇文档的改写与问答训练自己的低秩 FFN 增量；在线仍先检索文档，再针对本次调用把命中的完整增量矩阵求和，临时加给同一底模。它不是合并两个 LoRA 因子后再相乘，也不保证叠加后仍等于一个原 rank 的适配器。所省的原文 prefill 要与逐文训练、每篇参数的存储和请求装载一起算；读者看到的只有加载后的权重行为，答对并不证明某一原文被正确引用。工程上应把每个增量绑定原文 revision、底模及实际选择，文档变更时让旧增量停止被选中，而不是假定论文已证明隔离、删除和回滚。<!-- source-family:SF-2025-ARXIV-2501-15915 -->

参数载荷与原文还可在同次回答共同存在，而不一定在二者中择一：按文档制备改写/QA扩增并训练小adapter，检索后同时选择该参数分支与对应原文context。[受限双载荷对照](https://arxiv.org/html/2510.12668v1#S4)要求分别比较原文、文档adapter与组合，不能由组合更高分证明参数已完整吸收文档，或省掉原文prompt费用。Adapter的相似度、层间读出变化只是诊断，反事实context下更忠实也可能偏离现实真值；随机噪声检索更不覆盖有针对性的伪证据。文档revision、扩增/teacher、base/adapter与原文指针、retriever/返回预算须共同绑定，单文更新或删除需同时失效两种载荷；这是一项维护要求，不声称原实现已完成事务撤销。全扩增/逐文训练、adapter与原文驻留/加载、组合前向及独立事实/支持回归均付费，局部任务仍有退步；新文档、冲突或净质量失配时，保原文RAG、关闭相应adapter或明确Unknown，不由参数/文本互相一致批准知识正确、无限容量与安全吸收。
<!-- source-family:SF-2025-ARXIV-2510-12668 -->

参数化文档也可以共享一小组adapter，而不为每篇保存独立权重：离线联合训练expert池和按文档ID寻址的routing表，检索后用相应权重组合参数，再交给同一reader。[Poly-PRAG的受限分支](https://arxiv.org/html/2511.17044v1#S4)分别组合LoRA两因子，不等于各完整更新矩阵的简单加权；池小也不免随文档增长的routing状态。它减少逐文资产，却把更新和删除耦合到共享池，首版加入新文档须重训，不能当无限库的zero-shot编码。Expert/topic不能自动解释成事实来源，应保原文revision、ID映射、池/路由/base与可回读证据；全部扩增/联合训练、routing表、参数组合和独立答案/更新回归均付费。更多experts可退步，有限在线计时不含全生命周期；高更新率、引用或净质量不合时，保原文RAG、逐文可失效资产与Unknown，不由少adapter批准知识无损或来源可撤销。

<!-- source-family:SF-2025-ARXIV-2511-17044 -->

共享池之外，还可以在检索到新文档后生成它的临时参数，而不必先为每篇新文档训练并持久保存 adapter。[DyPRAG 的受限分支](https://arxiv.org/html/2503.23895v1#S3.SS2)先用一批文档各自训练的 LoRA 作教师，再让共享生成器把新检索文档的表示映为本次请求的低秩更新。省下的是为新文档单独制备并常驻一份 adapter 的成本；离线教师和在线检索、文档编码、因子生成、装载仍须计费。联合分支仍读取原文，不能免算原文 prefill，也不能把组合收益全归给临时参数。文档版本、底模、生成器和临时更新应共同绑定；来源追溯、旧更新撤销及净服务收益要独立验收，论文没有证明这些条件已满足。条件不合时保原文 RAG 或已验证的逐文资产。<!-- source-family:SF-2025-ARXIV-2503-23895 -->

预计算 KV 还面临一个特殊边界：独立 chunk 的表示没有见过查询，也没有见过本次一起检索的其他 chunks，直接拼接不等于重新编码同一上下文。一条质量—重算分支离线先让 chunk 读取相似邻域形成 reconditioned cache，在线再用查询的末层注意列和选择少量位置重算，以部分恢复 query-specific 交互。[FusionRAG 的受限对照](https://arxiv.org/html/2601.12904v1#S3)支持这条近似路径，但相似关系没有传递保证，attention 权重也不是事实权威或引用正确性的判据。

跨请求复用因此提出两条设计要求：共享 cache 应保持 immutable，查询相关重算应使用 private overlay；cache 身份还应绑定 source revision、邻域、model/layout 与重算策略，而非只认 chunk 名字。这是由复用边界推出的要求，不声称论文已证明具体复制实现。预交互、存储、分层加载和语料更新都增加成本，低复用或只读一次时难以摊销；更多相似邻居也可能引入噪声。论文的有限质量/重算对照及更新限制不能推出普遍 exactness 或全 pipeline 公平加速；文档频繁变化、质量不稳或前处理不划算时，仍保留显式 context 与完整重算。<!-- source-family:SF-2026-ARXIV-2601-12904 -->

<!-- semantic-body-binding:SF-2025-ARXIV-2511-06446:start -->
外部知识也可由专门encoder和逐层adapter形成key/value，而不先把原文作为该LLM的prefix编码。对结构化事实，分别编码主体与关系、以及对象，让文本query通过独立投影读取这些KB表示，再与原文本attention共同归一；一条[受限监督检索分支](https://arxiv.org/html/2511.06446v1#S3)用正确KB标签训练attention，并通过层条件干预定位检索层，此层选出的索引由后层继续消费。这里固定的是候选支持，不是证明该层是模型天然唯一检索器，正确KB在训练中补回也不成为部署oracle。入选条目少不等总KV/扫描/执行等比例缩小，前层全库打分、encoder/每层投影、驻留与更新失效仍付费；检索排名、生成内容与reference ID三者也须分验，随机ID答对不认证来源或事实真值。编码器、KB/ID映射、层/选择预算与reader版本应共同绑定，监督/层搜索、全部扫描与训练、动态更新及独立支持/拒答回归都计费。大库、pool或模型变化可损害召回与缺证拒答；支持、更新或净收益不足时，保留原文RAG、完整候选/原KB路径与明确Unknown，不由监督attention、更少条目或可输出ID批准无损知识压缩、天然可追溯和实时服务。<!-- source-family:SF-2025-ARXIV-2511-06446 -->
<!-- semantic-body-binding:SF-2025-ARXIV-2511-06446:end -->

检索到的带标签示例还可以独立编码成集合，再以当前query为条件聚合为固定数量softprompt位置，而不把所有示例原文按次序串接。[MHA-RAG的受限分支](https://arxiv.org/abs/2510.05363v1)让各head从同组样例K/V产生一份base维度向量，H既是输入长度也是适配容量；冻结base不免encoder/LoRA与投影训练。成对置换同一组K/V可保持这种聚合的数学输出，但检索集合、tie、位置依赖或回插原文改变后须另验，不能签全链顺序不变或逐bit相同；只有一个示例时权重恒1，也不再由query/key选择它。全部标签/检索、编码与训练、H/K和回插搜索及完整生成回归均付费，局部token/FLOPs减少不等无损知识或净服务倍率。示例支持、软表示或费用失配时，保原text exemplars、原文引用/回读与独立结果核验，不由排列稳定批准事实支持或通用任务能力。

<!-- source-family:SF-2025-ARXIV-2510-05363 -->

## Chunking 是信息边界设计

Chunk 太小：

- 缺上下文；
- 同一事实跨 chunk；
- 候选数量和 index overhead 增加。

Chunk 太大：

- embedding 表示混合多个主题；
- 无关 token 占 context；
- 精确 citation 困难；
- Prefill 成本增加。

更合理的策略结合 document structure、semantic boundaries、overlap 与 parent-child retrieval。没有对所有语料通用的 chunk size。

代码的片段边界还可由语言服务的符号定义/引用关系给出，而不是只靠embedding相似：先在明确workspace内定位符号，用最小包围语法单元扩展上下文，再按定义/引用补足依赖；语言服务诊断可驱动后续修订。[LSPRAG的受限三语言对照](https://arxiv.org/html/2510.22210v1)让边界producer与semantic retriever分责，仍受静态分析、动态语言和索引版本限制，找到definition不证明测试意图或代码行为正确。Source revision、workspace、LSP/AST、符号位置与返回原文应共同绑定，文中mutation score只支持有限故障发现，诊断无错、覆盖率与需求/测试oracle正确性另验；启动索引、查询、repair/编译与全部生成都计费。符号不可解、跨revision或净质量失配时保lexical/普通结构chunk、原文回读与独立运行测试，不让语言服务接口替最终正确性签字。
<!-- source-family:SF-2025-ARXIV-2510-22210 -->

切分还决定知识更新时的重算放大，而不只是一次查询的证据范围：即使encoder冻结，文档前部的小段插入也会移动固定长度边界，使未改文字落入不同payload而必须重编码。可在新旧revision间只复用严格相同的chunk输入，并将source/segment身份、chunker参数与encoder版本共同保存；评价同时测重编码输入token比例和相同检索预算下的质量，而不从原文编辑比例推算embedding费用。[相邻修订的受限对照](https://arxiv.org/html/2610.31019v1)支持这种边界漂移压力，不证明内容感知切分普遍最优：recursive与content-defined边界的成本排序随长度/语言翻转，失败项不能从分母静默删除，小recall差额的区间触零也不是等价证明。边界检测、比对、重编码、索引发布及质量回归全要付费，输入token重算率不等金钱或服务延迟；更新少时简单固定切分仍合理，复用身份或质量不稳时保留完整重编码和原始证据检查，不以少重算批准支持完备。<!-- source-family:SF-2026-ARXIV-2610-31019 -->

固定小块适合局部问题，却可能把同一问题所需的多条证据拆散。文档内层级可靠时，可以先用小叶子匹配，再根据已命中的兄弟覆盖和剩余token预算，决定是否改向reader交付完整父段；这改变的是最终消费的原文范围，而不是让树节点获得事实权威。[HiChunk的受限分支](https://arxiv.org/html/2509.11552v1#S4)支持把检索粒度与交付粒度分开，但过粗的父层也会降低召回，末尾截断仍可能切掉合并后所需的证据，不能从层级完整或预算检查推导支持完备。评价应同时保留少量句子即可回答的问题与需要分散证据的问题，在相同context预算下分别看证据召回和最终答案；合成问题的长度、来源和模型筛选也在改变，不能把差额唯一归于证据密度。结构标注、边界模型训练、索引、原文展开与reader生成都付费，较低分块耗时不等全链更快。层级、证据支持或净预算不稳时，保留原文小块/hybrid与独立支持核验，不靠更大的父段补造缺失事实。
<!-- source-family:SF-2025-ARXIV-2509-11552 -->

不想整段展开时，也可只检查命中块的有限相邻块：邻块对 query 的相关性决定它是否可能有用，与命中块的连续性只作为附加罚项，再将门槛相对当前命中块的 query score 设置。[受限扩展对照](https://arxiv.org/html/2606.16661v1#S4)以此在固定窗口和不扩展之间提供可调分支，而不是让“相邻”自动获得交付权。非零连续性罚不会随相关性刻度同步缩放，跨 encoder 仍须验门槛；主块弱相关时降低门槛，也不证明其邻居更可信。该分支用较少上下文换取了可测的召回损失，表格续行等独立相关性弱的片段尤其可能被误删，非相邻或主检索未覆盖区域也不会自动补回。应绑定 chunk/encoder revision、邻域半径和去重规则，分别测证据召回、最终支持与完整编码、评分、生成费用；连续性或门槛失配时，保留静态窗口、父段展开或重新检索，不从更高每块效率批准答案完备。

<!-- source-family:SF-2026-ARXIV-2606-16661 -->

跨文档语料还可把原始chunks作为叶节点，按pair相似度从高到低连接，将深度不齐的分支折叠到共同层，再自底向上生成摘要或关键词；查询时先用上层表示缩小候选，缺细节再结合原chunk的稀疏检索与有限次改写。这个分支改变的是跨文组织与读取路径，不让生成的abstract取得原文事实权威。[必要索引对照](https://arxiv.org/html/2605.00529v1#A4.SS2)只支持受测语料上相对GMM树的局部差额；整个系统的收益不能全归树结构，等距简化树的cost推导也不保证真实偏态语料的长尾召回。全pair矩阵/排序、更多abstract制备、稀疏索引和每轮reader都付费；压平过多分支或过长摘要都会损失检索，改写仍可反复命中同一错误主题。语料变动、稀有事实或预算不稳时，回读原文、保持flat/hybrid或较简单parent-child分支，不由树构建更快推断总建库更快或答案受支持。<!-- source-family:SF-2026-ARXIV-2605-00529 -->

派生摘要还可以作为检索条件，而不必全部进入最终回答 Context：先从原 chunk 命中的高层摘要形成紧凑的全局线索，再让后续检索同时消费原问题与这份线索；迭代时分别更新搜索意图、已取证事实和全局线索，不把三者混成同一事实状态。这样的线索可能帮助找对语义区域，却仍可能干扰已经足够直接的答案路径。[MiA-Signature 的受限对照](https://arxiv.org/html/2605.06416v1)中，检索侧改善并不保证向 generator 追加 signature 或累积 evidence 也改善，任务和 reader 应分别验收“用它选材料”与“让它参与回答”。摘要离线构建、额外编码和每轮更新均有成本；文学语料、有限迭代与存在口径差异的初始化实验不授全局选集保证或开放域效果。线索漂移、摘要丢失前提或回答反退时，保留原问题、原 chunk/hybrid 检索与只交付必要证据的 reader，不让压缩 prior 替代支持。 <!-- source-family:SF-2026-ARXIV-2605-06416 -->

检索单元与交给reader的内容也不必完全相同。数学知识的一条有限分支将材料抽成条件、证明与结论三段，只用条件编码检索key，命中后再交付完整triplet；这样可避免证明和结论中的词主导问题匹配，却把抽取、去重与token预算变成新的信息边界。Proof字段可以为空或优先被截断，tag与规则合法也不证明推导被原文支持，近似相同条件下的结论更不能未经核验合并。[Tri-RAG的有限对照](https://arxiv.org/html/2604.12610v1)中，condition-only并非每种检索指标都更好，完整recall亦弱于一个基线；弱标签/同源judge不提供独立proof真值。抽取器训练、原文映射、索引、payload重建与reader调用都付费，应共同保存source revision、key到完整内容的locator与截断规则；条件抽取或支持丢失时，回读原文、保留完整/hybrid检索，不让更短检索key替代实际证据。<!-- source-family:SF-2026-ARXIV-2604-12610 -->

对于图表、表格和解释文字互相依赖的文档，按 parser 原始元素逐个建索引虽然简单，却可能只召回标题而漏掉数据本体。另一条条件性路径是先把不同 parser 的元素类型归一为稳定的语义角色，再将图表、caption、单位和解释段组成同一个可检索 evidence unit；unit 保留 source revision、page/region locator 与构建它的 parser 版本。这样换 parser 时可以检验同一证据单元的内容和区域是否稳定，而不把元素级 bbox 或 label 当成不变身份。小 chunk 仍适合精确文本查询，unit 不能因“语义完整”就自动取得答案权威，reader 仍要回到原页核验。

组合单元会拉长 embedding 输入、增加构建和权限过滤成本，并可能让短 query 的相似度被无关内容稀释；跨页引用和 parser 误识别也不会因单页分组自动消失。原始实验只覆盖两种 parser、1,340 页和自动构造的 1,551 个问答；其中图决策层的部分恢复/验证规则尚未在 runtime 执行。因此这里吸收的是**先规范证据角色、再比较 parser 变化后的可检索单元**这一设计分支，不是对任意语料的 parser independence 或生产 RAG 质量保证。<!-- source-family:SF-2026-ARXIV-2604-00500 -->

证据单元还可以把**选择身份**与**当前展示视图**分开。固定 chunk 在结构弱、精确文本查询中简单可靠；HTML 的一个句子若依赖远处标题、列表层级或表格行列头，单纯扩大 chunk 又会让无关内容参与匹配。另一条分支将原文树上的 path-set 保存为选择对象：embedding 时补入使它可解释的 global context，命中后才按预算展开附近的 local view，再由 reader 选择、合并并映回原路径。同文结果共享的结构 scaffolding 可以合并，而不是每次重复附带一份；检索匹配粒度、展示粒度和 citation identity 因而不必相同。<!-- source-family:SF-2026-ARXIV-2604-20849 -->

该分离增加 tree/parser 维护、展开和生成式过滤成本。Path 只在绑定的 document revision 与解析规则内可重建，不是跨修订稳定身份，更不是 support 真值。标题缺失、布局错误或结构规则不适用时仍应回退原始 evidence unit 或固定 chunk，并由 Context budget 与最终答案验收限制展开。[受限 HTML 实验](https://arxiv.org/pdf/2604.20849v1)用两数据集各400题与1000-token citation budget测 helpful citation 比例，不测答案准确或支持完备；Hotpot 上纯 embedding 的比例略低 block，关闭 global context 又容纳更多 helpful 总数。加入 filter、换 encoder 和改变 citation 粒度也会影响比较，不能把更高比例外推为所有语料、等成本或生产SLO优势。<!-- source-family:SF-2026-ARXIV-2604-20849 -->

## Offline Ingestion 不是预处理细节

无论在线消费原文还是派生载荷，系统都得先回答：哪些 source 已被发现，哪些内容被正确解析，哪些版本已获准发布？所以先建立可对账的入库路径，再讨论向量或图怎样让查询更快。

```text
source
→ authorize/collect
→ parse
→ segment/chunk
→ enrich metadata
→ embed/index
→ publish index version
```

每一步都影响可检索事实。错误 parser 会丢表格结构；固定 chunk 可能切断定义与条件；缺少 ACL metadata 会让 retrieval 无法执行权限过滤；增量更新若非原子发布，会让同一 query 看到不一致版本。

Parser保住原句，也不表示保住作者用呈现方式区分的优先级。政策文档中，同一句义务被加colour或highlight与未标记，可以是不同的检索目标；转成plain text后，schema、token数和原句retention都可能正常，reader却只能猜哪些被特意标出。[一条受限DOCX研究](https://arxiv.org/html/2610.30026v1)把run级raw cue与block级role hint分开，再在相同文字下逐类删除cue，并把仅保存标记与增加typed hint作配对比较，定位了这个ingestion盲区。Red或highlight的语义仍是可错hint，不是法律义务、普遍作者意图或authority；typing也只在部分合格模型显著有效。OOXML标记oracle和词面matcher未有人标全核，text-only classifier分数不构成所有盲转换的理论上限，PDF结论亦不覆盖扫描OCR。原始版式/位置、raw cue、派生hint与parser版本应共同保留，抽取、原页审校和更多context tokens都付费；cue含义或转换不可信时回读原页/人工核验，保原文与Unknown，不把结构完整或较高marked-set F1签成事实正确和可执行许可。<!-- source-family:SF-2026-ARXIV-2610-30026 -->

文本完整也不表示单独索引的段落保留了指代对象。可在入库时把代词改成其antecedent，分别比较embedding检索与给定文档后的回答，再保留原句、解析映射和改写版本，以便消费者回到未改证据。[受限coreference对照](https://arxiv.org/html/2507.07847v1#S3)提示某些模型/任务能受益，但检索分项也可不变或退步，给定document的QA不等端到端RAG，mean-pooling差异亦未排除长度与GPT改写混杂。消解错误会把含糊指向固化成伪事实，改写、重建索引、更多token与原文核验都付费；实体、跨段支持或净质量不合时，保原文/相邻上下文、普通检索与人工澄清，不由更显式文本或局部QA改善批准事实保真及通用小模型替代。
<!-- source-family:SF-2025-ARXIV-2507-07847 -->

Index 应记录 source URI、content digest、version/time、tenant/ACL、parser/chunker 和 embedding model。Embedding vector 不是 source of truth。

### 检索键可以更小，但必须仍能回到完整 Source

检索键也不必复制全部权威正文。正文频繁修订而目录层级和条目标题相对稳定时，可以只嵌入后者，让模型重排带原标识的候选，最终程序仍在原权威阅读器中消费；[一个受限检索分支](https://arxiv.org/html/2511.15383v1#S3)采用这种旁路，而非让模型改写程序。索引、结构化预览和权威正文是三份不同载荷：每次修订仍需解析与核对，标题稳定不证明原标识永久指向同一有效内容，预览也不能代替当前原文。重排格式失败回退原dense顺序，只恢复可用路径，不证明候选身份或选择正确。该设计会失去正文中的区分信息，同名条目若只在步骤或适用阶段上不同，仍可能错检；遇到这种情况应回读当前程序、补充可核上下文或人工确认，不能靠合法JSON宣布无幻觉或合规。原文有限合成查询与小型人评没有验证跨修订不变量，传统查找时间又来自自报，不据此承诺净提速；全部解析、更新核对、embedding、重排、原文访问与人工回归都要计费。目录不足以区分任务或维护收益不合时，保留正文检索、普通关键词/层级导航和原阅读器，不把旁路当作替换权威系统的许可。

<!-- source-family:SF-2025-ARXIV-2511-15383 -->

面向一份新网页的查询抽取也可让模型只产生地址，而不自回归重写全部证据：先把清理后的HTML分成带numericindex的块，由小模型输出闭区间或NA，程序再从同一快照取回内容并重建文本。[IndexLM的受限分支](https://arxiv.org/html/2512.06641v1#S3)节省的是地址串相对正文的生成工作，不免输入HTML、分chunk前向、回取载荷和最终reader tokens。地址必须绑定source快照、clean/segment/index版本及parser，重新抓页后同数字可能已指别处；script搬移、anchortext保留和丢弃无caption图也改变可见支持，不能把重建称无损DOM。合法interval不保证选全证据，NA不证原页没有答案，chunk独立读取还可漏跨块依赖。全部抓取/清理、teacher投票/金标补页、SFT、寻址/合并、rerank与答案生成/原页核验均付费，提取均时不等网络到答案p99，有限任务也有更差F1。快照、边界或支持不足时，保原HTML/页、较完整正文抽取和原文回读/Unknown，不由短输出、合法地址或较快extractor批准全召回、事实正确和全服务净速。
<!-- source-family:SF-2025-ARXIV-2512-06641 -->

检索资源时，候选自己的说明与别人怎样使用它，也可以是两份不同来源的表示输入：先保留resource description，再从其他论文的实验引用语境提炼使用profile，将二者组合后训练retriever。[受限资源推荐分支](https://arxiv.org/html/2511.04921v1#S5)借这种差别表达任务适用情境，而不是只靠标题或共同被引用次数；但摘要提炼和co-use仍是派生证据，热门链不认证真实适用、共识或完整覆盖。原说明、引用span/论文身份、profile生成器与筛选、训练checkpoint及库revision须可分别回查；以已发表论文synopsis和已用资源作query/gold，不证明未知未来研究想法的推荐质量。全部解析/alias、profile teacher、检索训练与刷新、候选重排及独立适用性回归均计费，来源、时间隔离或净质量不足时，保原说明/引用原文、普通检索和人工核验，不让较高局部排名或生成理由取代证据。<!-- source-family:SF-2025-ARXIV-2511-04921 -->

若检索对象是供模型参考的标注示范，有限人工预算还会约束共享corpus的制备，而不只约束每次请求取几个近邻。已知一批待处理query时，可以先在未标注候选中保留分散的起点，再按这些query对候选的检索rank累计覆盖来选择需标注样本，并针对当前池匹配较弱的query区域补样；标注后的池由多个请求复用，不更新模型参数，也不使示范成为问题的事实证据。[ALLabel的受限对照](https://arxiv.org/html/2509.07512v1)支持这条共享池选择分支，但使用可见的全query人口、评价时排除自身，不证明未知未来请求或通用最少标注量；rank弱覆盖不是校准uncertainty，更多池仍可能损害部分实体类型，作者匹配/汇总指标也不能直接视为标准span-F1。应共同保存query人口、候选与排自身规则、retriever/rank、标注来源和pool revision，再独立验收标签、覆盖与下游输出；全对检索/排序、人工质检、索引、额外示范tokens和生成均计费，少选样本不等全链省费。人口漂移、标签或净收益不稳时，保留经核验的固定示范池、普通逐请求检索与人工复核，不由覆盖分或近全池平均分批准完整支持。
<!-- source-family:SF-2025-ARXIV-2509-07512 -->

### 先保依赖与边界，再为 Chunk 选择编码顺序

缩小检索键解决的是读取费用，不保证取回片段能独立解释。代码可能依赖更早的执行状态，普通文档也可能把定义与条件分散在邻段；边界首先决定保住哪些关系，随后才轮到向量如何表示这些关系。前面的 Chunking 节已说明粒度取舍，这里进一步检查依赖和编码顺序。

代码语料还需要改变检索单位：独立 cell 在前置变量与状态已知时轻便，但 notebook 中一次绘图往往依赖更早的数据派生和 mutation，语义相似并不意味着可直接重用。一条受限分支沿 AST 追踪 data-variable 的创建、修改与使用，把目标 cell 所需语句按原执行顺序组成 dependency closure，再在当前数据上重跑、修复并保留原 notebook 链接。[同840对 cell/component 的标注对照](https://arxiv.org/html/2602.17215v1#S4.SS2.SSS1)支持依赖上下文改善 used-column 识别，不证明完整静态语义、执行成功即分析正确或 sandbox 本身安全；非线性执行需要完整 execution log，未知库 mutation 也可能漏依赖。重跑、代码调试与后续 VLM 解读增加费用，作者离线设置约300个 components 的检索处理约3分钟，完整12子任务 notebook 约10分钟，不是生产延迟保证；固定提示和未为该任务定制的 RAG baseline 也限制总体比较。依赖闭包或新数据运行无法核验时，回读完整 notebook、补执行日志或人工确认，简单自足的代码片段仍可直接检索，派生输出不能取代原数据事实。<!-- source-family:SF-2026-ARXIV-2602-17215 -->

Chunk 边界还可以先从原作者的 section 组织学习，而不固定只看 embedding cosine：以同文档内相邻/同 section 的句对和跨 section 负例训练投影或组合距离的 scorer，再由阈值决定是否继续并入当前 chunk。作者结构是可复查的监督 proxy，不是所有 query 的语义边界真值；训练 pair 的实际定义、负例、scorer 与阈值应随 index revision 保存，边界分数也不能未经校准便叫概率。<!-- source-family:SF-2025-ARXIV-2512-00367 -->

[有限领域边界对照](https://arxiv.org/html/2512.00367v1#S3)中，固定 Top-K 却改变平均 chunk 长度，并未匹配 reader 的总输入 token；检索与生成指标也有口径冲突和更简单 baseline 胜出的点，不采用跨域全胜、显著性和净提速的强结论。语料恢复/删表等清洗、句对与 embedding、训练/阈值、索引重建和完整 reader 回归都计费，离线构建不是一次免费。结构、评价分母或质量预算不合时，保原段落、固定/递归切分与独立证据覆盖测试，不由较好边界分、MRR 或少量 TTFT 批准信息充分和生产 SLO。

切分与编码的顺序也属于索引身份：先 chunk 再独立 encode 保持局部差异且构建简单，先让文档在较长窗口中 contextual encode、再按 span pool 成 chunk 则把邻域信息带入每个向量，却可能让同一文档的 chunks 更难区分。[前后切分的有限对照](https://arxiv.org/html/2602.16974v1)显示，在跨文档以 MaxP 选文档时较有利的方案，平均上可能在同文档 chunk 竞争中反向；这不是所有 encoder/configuration 的定律，E5 与 Jina 的若干同文档设置仍有正例。文档级相关性与答案重叠 chunk 的评价单位、512 与8192的编码窗口也不同，不能把平均反转解释为已控制长度的唯一因果。选择因此应交叉验收编码前后边界与检索竞争人口，保存原始 span、context window 和 pool/chunker版本；这些是工程要求，不是向量自动取得证据权威。长窗编码、重新索引和评估均增加成本，跨 chunk 上下文不足时可走该分支，局部精确引用、长窗不可得或同文档辨别退步时，独立 chunk encoding 与原始 paragraph 检索仍合理。<!-- source-family:SF-2026-ARXIV-2602-16974 -->

Chunk表示的监督还可来自同一文档内的分级token相关性，而不只标一块gold。[受限contextual-embedding分支](https://arxiv.org/html/2610.38854v1#S2)让query-aware compressor先给graded token scores，取各chunk top-k均值，在positive-document内softmax、其他doc置零后做batch-wide KL，再加max-chunk InfoNCE；前者同时含文档mass与文档内分配，不能把后者误说成对全部support chunks施负梯度。标签消费也有两种对象：answer groups测各aspect可答，verification evidence另在剔除answer chunks的人口排名；document条件与corpus检索、按最难group及tokens的full coverage不能由nDCG互代。LLM双标/仲裁不是真值，date-disjoint不单独排污染，Q2D来源与语言有限；687/1600steps同recipe消融支持graded signal，不授跨模型唯一因果，9B并非全部evidence指标最优，0.6B仍有反退。Teacher/57M标签、适配/soup/MRL/int8、长文编码与重索引/各consumer回归全费；改变chunker、encoder或evidence资格时重验，不以1024-MRL prefix或同维向量批准新旧索引兼容、任意切分无代价与答案充分。<!-- source-family:SF-2026-ARXIV-2610-38854 -->

Contextual encoding也可以沿文档或会话顺序递推，而不每次重读完整长窗：按顺序用旧latent memory条件化当前segment并产生向量，再更新memory；最终query消费较新的memory，检索仍返回原始segment给reader。[受限双adapter分支](https://arxiv.org/html/2606.21649v1#S3)因而使顺序、memory版本与segment编码时点成为index identity，不是把latent升级为事实库。FIFO只限制显式entry数，新entry已经读过旧memory，不能由队长推出祖先信息最多循环几次或无反馈塌缩。冻结base与零额外生成token仍支付memory/segment编码，context/query时间可高于静态检索，部分时间/偏好任务也退步。双适配训练、顺序重编码、驻留与独立reader回归均计费，版本、顺序或检索支持失配时，保独立静态chunk、较短已验context和原文回读，不由固定容量批准无限记忆或无损增量索引。<!-- source-family:SF-2026-ARXIV-2606-21649 -->

### 解析结果只有经过发布，才成为可消费的索引版本

保住局部边界还不够；source 变化之后，哪些派生片段需要失效，查询何时能看到新状态，是另一份必须明确的合同。

在 retrieval 前，ingestion 本身已经是一段编译过程：解析文档、切分、提取结构、生成 embedding/metadata，再提交 index revision。若把它当成一次离线导入，就无法解释写放大、迟到更新、删除传播和 freshness。Index owner 应保存 source revision、compiler pipeline、segment lineage 与 commit point；查询只读取已提交快照。更丰富的结构索引提高可检索性，却增加构建成本和 stale window，文档小且更新少时直接扫描仍合理。<!-- semantic-body-binding:SF-2026-ARXIV-2608-20845 -->

若任务经常只访问文件系统的窄切片，持续镜像全部向量也不是唯一索引寿命：可长期维护文件metadata与层级tag，先将query约束编成候选文件集合，再仅为本workspace规范化、编码和物化临时ANN，供多query/thread重用；跨workspace另复用已制备表示。[SPAR的受限分支](https://arxiv.org/html/2512.12938v1#S3)因此把全局scope目录、可重用制备cache与短命搜索库分开，不是消除全部全局状态。ancestor展开/组内OR与组间AND决定真实支持，漏tag或误抽metadata会在向量检索前删掉证据；条件可展示/放宽只是恢复入口，不是无歧义意图或召回保证，语义tag也不替可信ACL。归档可删除workspace向量而保文件列表、filter与history以待重建，但若源文件/encoder已变，重建不等恢复同一历史snapshot；清理此库更不证明跨workspace cache和原件都已删除。应分别绑定source/content revision、tag/metadata与predicate版本、normalizer/encoder、workspace manifest/cache身份和失效/归档状态，不能从原文“自动invalidate”补成已实现原子刷新。窄scope及多次重用才可能摊薄冷建库，taxonomy/全文件赋tag、失效和重复驻留均须计费；W·p小的近似或局部检索均时不代全查询召回、答案支持及完整费用。全部标注/制备/建库、过滤/维护、cache与reader和独立更新删除回归均费；scope、版本或净收益不合时，保较宽候选/直接原文扫描、持久共享索引与显式重建，不由较小临时库批准无遗漏、历史复现或企业数据一致。<!-- source-family:SF-2025-ARXIV-2512-12938 -->

若索引还保存跨时间的派生摘要，更新成本就不能只按新增文档数估计：先把事实和时间保为可并列的边，再将它们组织成时间树，叶节点变化时重算受影响祖先，才能定义这条结构内的摘要失效域；查询另外提取时间范围并过滤/遍历，不能让最新摘要静默覆盖互斥旧值。[Temporal GraphRAG的受限增量对照](https://arxiv.org/html/2510.13590v1)将384份旧文档与96份新文档及新旧query分开验收，支持局部派生更新这个分工，不证明所有GraphRAG原本都须全重建，或更新后全部历史回答保持。时间抽取、并列边和summary仍可能错，LLM自评也不是真值；叶/祖先依赖、source与builder revision须可回溯，删除、更正及跨树关系不能凭append实验取得完整失效或原子发布保证。构图、祖先重摘要、时间解析、图检索和reader均付费，索引token费不等在线时延；目标段计数1,105与656+349不符亦不能自行修齐。依赖/日期缺失、旧query反退或总费不合时，保留旧快照、回读原文、显式validity与全量重建/简单检索，不让局部刷新代替事实支持与发布检查。

<!-- source-family:SF-2025-ARXIV-2510-13590 -->

时间图也可以把关系pattern的语义标签组织成统计规则，再以temporal MDL选图、由coverage/rank提出seed并作PPR重排，而不只沿时间树过滤。[受限规则图分支](https://arxiv.org/html/2510.16715v1)增加的是索引与soft相关性消费者，不能替query要求的before/after或有效区间硬检查；相似的time rule也不证明因果或精确时序。标签producer、时间精度/端点、规则选择与graph revision应连到原事实，排序之后仍回读来源；未闭的log-binom、MDL差额或零span约定不能补成通用solver。标签/规则抽取、完整构图、重排及reader求证都付费，局部QA增益不证明全部时间query被支持。日期、规则或预算失配时，保原事实/显式时间过滤、较简单检索和Unknown，不让压缩图或soft传播替代事实有效性与最终答案验收。
<!-- source-family:SF-2025-ARXIV-2510-16715 -->

时间query还可以先分解为多个scene，各scene按所需证据选择不同producer：动作描述可走视觉embedding，画面里的具体词可走OCR，位置/对象条件走metadata，再让时间消费者比较这些候选的组合，而不先把所有条件压成同一向量。[一项有限视频检索原型](https://arxiv.org/html/2512.06334v1#S3.SS2)以第一scene为pivot，对三池tuple的rank贡献加窗口条件，改变的是模态候选与时序评分的交接，不证明query expansion必保原意或排名已严格满足整组事件。它的印式未完整闭合全部差值正向/上界及同video身份，窗口也未定义为真实秒；工程上仍须绑定video/source、原timestamp、各scene与完整before/after谓词，并在输出前回读原frame，这不是宣称该原型已实现硬过滤。任一scene被top-k漏掉，后续fusion不能恢复它；全部编码/OCR/object、扩query远端调用、多池搜索/tuple重排和独立支持核验都有费，个案截图不代受控召回或净时延。时间、模态或预算失配时，保单scene检索、显式metadata过滤与人工澄清，不由更高fusion分批准完整事件链及答案正确。

<!-- source-family:SF-2025-ARXIV-2512-06334 -->

多个事件需要按叙述顺序共同命中时，还可以在每个video内直接选择一条严格递增的frame链，而不先各取top-1再检查次序：将各eventquery对完整keyframe集合的相似度组成矩阵，以当前匹配分加前一event的最佳前驱分、减去索引间距罚作动态规划。[DANTE的受限分支](https://arxiv.org/html/2512.13169v1#S4.SS3)用前驱分加λ倍前驱索引的runningmax，将给定矩阵上的搜索从二次前驱枚举降为O(NT)，再回溯各event对应frame；这不是完整检索的恒定费用。罚项累计主要是首末frame的总span，不是各事件gap独立阈值，四frame/shot的稀疏索引也不能代真实秒差。应共同绑定video区间、frameID/原timestamp、embedding与metadata版本、完整score支持/缺分规则、λ与backpointer；若只取Milvus top-k，不能继承全矩阵最优，事件多于可选帧要保不可行。即使全score为负仍可被迫选链，没有absent/null与语义校准就不认证事件真实或同一对象连续发生。有限个案/比赛等级和按GT间距调λ不代独立召回、时延或泛化证据；全部shot检测/编码OCR与多索引、query改写/外部示例、完整矩阵/DP回溯、参数选择与原frame/时间核验都付费。索引、时间或预算失配时，保单scene/较宽原候选、显式真实时间过滤与人工澄清，不由顺序合法或更高链分批准完整叙事支持和答案正确。<!-- source-family:SF-2025-ARXIV-2512-13169 -->

### 构建与刷新优化不能替代查询质量验收

先前明确了要发布什么，接着才有意义优化如何发布和查询。下列分支分别调整阶段并行、搜索预算、分区布局或局部刷新；它们不会自动继承彼此的召回、更新与费用保证。

容量更紧时，索引可以先决定哪些已计算的向量值得**长期物化**，再决定怎样读它们。全物化 IVF 须为每个文档向量付存储和发布成本，但查询无需等编码。[EdgeRAG 的受限分支](https://arxiv.org/html/2412.21023v1#S5)建库时仍编码所有块来拟合中心并分簇；之后保留中心、原文与重算过慢的簇向量，其余向量丢弃，查询命中时再从原文重算，并按重算成本与实际复用缓存。这不会省掉初次编码和聚类，也不同于把已有向量从盘预取；重算使用的文档版本及何时可供排名，仍由索引路径管理。

容量换到在线编码后，冷启动、热点改变、慢簇与文档更新都要重新结算；同一 recall 口径也不能替代生成答案的独立验收。作者在有限的边缘设备和 BEIR 集合上验证这条取舍，能完全驻留内存的小库可能反而更慢。缓存不够稳定或查询时限不容许重算时，保留全物化或预计算更多高代价簇，再分别比较建库、冷查询与热查询。
<!-- source-family:SF-2024-ARXIV-2412-21023 -->

索引身份固定后，资源配置还应按导入、建索引与查询分别决定，而非沿用一个“增加worker”的旋钮：异步RPC可与CPU对象制备重叠，却不能消除单线程制备瓶颈；延后构建HNSW时，一个worker已可能占满节点CPU，同机再加worker反而争用；查询向各分片广播再汇聚，又会在小库上先支付通信。[有限HPC向量库对照](https://arxiv.org/html/2509.12384v1)支持这些阶段差异，不给通用库大小阈值或统一扩缩处方；多节点导入的加速同时增加node、client与worker，不能算同费收益。由此提出的工程要求是分别记录producer/并发请求、index builder与query fan-out配置，并在相同召回/质量目标下结算编码、序列化、网络、建索引和在线查询；原实验未闭合ANN质量匹配、运行波动或p99，不能由吞吐签检索正确性及生产SLO。配置迁移或总费收益不足时，保留较少worker、单节点/较简单索引与逐阶段profile，不将某阶段利用率当整条RAG已饱和或已优化的证明。

<!-- source-family:SF-2025-ARXIV-2509-12384 -->

分布式向量库里，分区还必须在同一召回目标下比较两个成本：分区太粗，中心代表性不足而多读向量；分得太细，搜索需要更多跨节点寻路。可以在各层选受校准的粒度、把分区中心递归建成下一层，直到根能由单机内存服务，再逐层批量下降、只从存储节点拿局部排名结果。这限制了顺序依赖的网络轮次，却不限制每轮的 fan-out 或热点；上层错剪的近邻无法靠最终精排找回。[SPIRE 的分区对照](https://arxiv.org/html/2512.17264v1#S3.SS3)支持所测库的经验折点，不给固定密度、任意更新或下游回答质量保证。向量版本、度量、构建/发布快照和各层候选预算应共同验收；小库、频繁更新或折点漂移时，保单机图、保守宽检索或已验证的分片路径。

同一库有多份查询配置时，还可预先校准“在哪类query漏多少近邻”，按workload级miss预算选择便宜plan。离线以exact KNN作reference，为query cells与各configuration建立fidelity分布和支持，在线只消费synopsis，不为每题运行exactsearch。[Fidelity Synopses的受限分支](https://arxiv.org/html/2610.41407v1#S3)把统一配置变为有条件plan选择；fidelity仍是相对既定向量的recall，不是语义相关或答案真值，平均miss约束也不保证每query。<!-- source-family:SF-2026-ARXIV-2610-41407 -->

校准点满足预算不等置信上界满足，cell不足/新域须保global fallback和覆盖惩罚；更强静态catalog、额外索引与lookup也可抹去节省。离线exact标签、全catalog驻留、cross-fit与路由均付费，按已测query成本合成的结果不是线上排队/P99收据。支持、内存或净收益不合时，保统一配置、保守预算与真实召回回归，不由便宜预测plan批准全query质量、完整RAG效用或生产SLO。

图检索的搜索宽度也可由当前query的早期距离提出，而不始终用同一ef：先保entrypoint附近prefix，结合库的均值/协方差估计距离分布并分桶成score，再从离线proxyqueries的经验表取达到组平均recall的ef。[Ada-ef的受限分支](https://arxiv.org/html/2512.06636v1#S5)让前缀、矩统计和预算消费者分责；200个proxy与score组均值不提供每query真近邻证书，Gaussian尾分位也不是由二阶矩自动成立。即使各坐标独立，query由单一坐标主导时其内积可仍只有两点，不随维数变高斯，故须把尾部与新query另作经验校准。库/度量、score与ef表/上限、prefix费用和增删后的刷新须共同版本化；改mean/cov不等旧表永远有效，rebuild-delete也不证明原位删除已实现。全部exactGT、proxy/ef搜索与刷新、矩阵统计、在线prefix/图遍历和独立召回尾部回归都付费，高recall或较大k时亦可更慢。分组支持、库变化或净收益不足时，保固定保守ef、较宽搜索/可信扫描与真实recall核验，不由平均达标、CLT名称或有限加速批准任意query保证与完整RAG正确。
<!-- source-family:SF-2025-ARXIV-2512-06636 -->

搜索预算还可在每个分区内部继续选择，而不只为整个query挑一份固定plan：先用查询与centroid、分区统计或早期候选的特征调probe和精排规模，再让较近或候选密集的分区走块扫描，其他分区先走局部近邻图。[KScaNN的受限内存索引分支](https://arxiv.org/html/2511.03298v1#S4)把这种选择与PQ块布局共同考虑，图访问减少距离次数，却会增加邻接驻留和随机访存；预测“不贡献”的分区也不是有上界证明的空候选，最终精排不能补回已被错剪的近邻。尤其距离kernel足够便宜后，逐点Hamming、投影或几何界的判断开销可超过省下的距离计算，少算不自动提高完整QPS。应将向量/度量、IVF/PQ与局部图、特征和预测器、候选阈值及CPU/ISA布局共同绑定，并在匹配召回下比较controller、导航、块扫和精排全费；这些是采用接口所需的核验，不是已证每query正确或通用自动切换。原跨整机吞吐和低召回局部图对照不能拼成同一因果工作点，离线训练/重排、所有候选与独立召回和尾延迟回归仍付费。查询支持、cache局部性或净收益失配时，保守probe/精排预算、普通IVF-PQ块扫描与已验固定图仍是透明分支，不由硬件品牌、较少计算或平均召回批准完整RAG效用与生产SLO。

<!-- source-family:SF-2025-ARXIV-2511-03298 -->

查询路由的负担还可在建库时重分配，而不只在固定分区上调probe预算：当已有代表性查询及其exact近邻时，可把每题近邻落入各cluster的比例作为监督，训练query到cluster的probing函数，同时把每个database向量的硬归属保为另一份离散变量。固定归属时训练probing，固定probing时再求满足cluster容量quota的归属，交替优化同一cross-entropy目标；[一条受限容量分区分支](https://arxiv.org/html/2607.13728v1#S4)因此把查询需求、database partition与容量上限连在一起，而不要求query与database服从同一分布。若每cluster确已满足上限Q，访问m个cluster的候选量至多mQ；它不包含神经probing、导航或精排费用，也不保证每query召回、尾延迟或语义证据充分。这不同于对单文档代表向量作soft平衡后readout，硬归属与容量必须在发布的index里实际验收。有限auction与预先限制可选clusters不保证全局最优或稀疏assignment总可行，原文cost/benefit符号衔接未闭，不采用其精确solver或loss单调保证。收益只在所用查询分布与目标recall下成立，未来查询漂移或动态增删仍可能要求重新校准/分区；exact近邻标签、前置聚类、神经训练、auction、索引重建与完整查询回归都计费，大库的标签构建可远贵于训练本身。查询支持不足、更新频繁或构建费难摊销时，保普通K-Means/IVF与已验probe计划，不由较均匀cluster或较高批量QPS批准无代价索引和RAG净收益。
<!-- source-family:SF-2026-ARXIV-2607-13728 -->

向量压缩后，ANN graph 的邻接ID与offset可能反而成为索引驻留的主要部分；只继续降低vector bits，不会消除这份容量。若保持logical graph不变，可先离线重排node IDs以缩短同一邻接表内的ID gaps，再按邻接表边界独立编码，在线只解码当前展开的邻居。byte-aligned SIMD codec以略多bits换更快随机访问，offset另用支持随机访问的单调编码；vectors与graph共同重排，最后输出结果时才经inverse map返回原ID，不能只换edge编号。<!-- source-family:SF-2026-ARXIV-2610-37176 -->

[低degree HNSW的受限对照](https://arxiv.org/html/2610.37176v1#S3)中，较小的逐bit codec仍可明显拖慢query，短邻接表也难摊销reference-chain元数据与追链。lossless只相对既有邻接与ID映射，不把ANN变exact或认证答案相关性；更少edge bytes也不等整库、P99或全RAG同比获益。离线permutation、inverse map/offset、解码buffer和重新发布索引均计费，原文未验证动态增删/持续重排一致性；图更新频繁、布局难共迁或解码不能摊销时，保留原邻接、vector量化与已发布索引，不由一次CPU局部容量—均延迟结果批准生产SLO。

阶段并行还会改变索引的算法状态，而不只改变worker利用率：稀疏近邻图在CPU上按距离顺序逐点剪枝与重定向，后一点可以消费此前的传播；把全部点同时按同一顺序更新，可能反复回插或过早局部收敛。[受限GPU构图分支](https://arxiv.org/html/2510.02774v1)改为随机候选对的相对距离比较/重定向，以固定容量读写双buffer分开本轮邻居与下一轮候选，再由warp合作距离计算、查重与插入，并只为部分靠前邻居补反边。这里改变的是构图路径，不是新表示或语义相关性；容量与有限随机迭代也不保证真实近邻最终全部保留。Warp局部协作和双buffer不自动消除多个source写同一目标的冲突，仍须明确slot/去重/替换的并发责任与轮间完成边界，不能由原伪码签确定性或无锁正确。应在相同表示、目标Recall与search消费者下比较构建、驻留和查询；较近优先更快却可伤质量，反边与轮数增大亦有收益饱和/冗余，两个GPU上的百万向量局部对照不授任意维度、在线增删或端到端RAG净速。全部向量搬运、双候选池、距离/协调、重复迭代/反边、选参与质量回归均付费；质量、并发身份或总预算失配时，保留串行/已验builder、较小配置与已发布索引快照，不用更短build时间替检索证据与生产SLO签字。<!-- source-family:SF-2025-ARXIV-2510-02774 -->

检索编码器在训练中持续更新时，整库重编码能维持统一表示，却可能成为每轮反馈的成本瓶颈。一条[受限局部刷新分支](https://arxiv.org/html/2510.07048v1#S5)只在当前正例与难负例附近寻找近邻、扩展两跳后批量重编码并更新局部图；这改变的是训练环境的刷新集合，不是已经得到同版本全索引。未选中的文档仍可能保留旧表示，因此应共同记录模型步、各文档刷新代与图更新集合，另用统一重编码的检查集验排名和反馈偏差。这是由近似消费边界推出的工程要求，非原文已证明的协议；必要原方法没有给出局部与全量刷新的可比质量/时间消融或陈旧误差界。局部编码、邻域查找、图更新和query生成均付费，漂移或预算失配时，保留冻结编码器、周期全量重建与原检索分支，不用更高reward给混代表示或最终答案签字。<!-- source-family:SF-2025-SEARCHR3-20251009 -->

编码器权重不变，也不意味着文档表示永远不需刷新：若query和passage都在原hidden之外读取一份外部实体表，换实体向量或链接字典就可能改变两端输入。可以先把带上下文的mention编码成独立实体向量，再由文本CLS通过专用attention选择这些向量，避免每次加知识都重训整份retriever；[KPR的受限接口](https://arxiv.org/html/2507.03922v1#S2)展示了这条路径。工程上仍应绑定entity/alias映射、表的producer与版本、位置/no-op规则、attention adapter及文档索引代，并明确更新只作用query还是也重编码受影响passages；这些是维护消费一致性的要求，不是原论文已验证的在线更新协议。保留所有歧义候选有利召回，却增加误链和lookup/驻留费用，attention分数也不是事实核验。实体表制备、全pool编码、更新传播与独立检索/答案回归都计费；英语Wikipedia的有限top-k收益不认证任意新知识能被找到，更不由免重训授免重建、无遗忘或生产时限。实体支持、版本或总预算不合时，保原冻结索引与表快照、显式刷新，或普通文本/BM25检索与原证回读，不让同一encoder checkpoint替所有外部资产签身份。

### 派生结构必须保留独立的 Source 分母

无论索引怎样压缩和刷新，结构中不存在的节点都可能在检索前造成不可见遗漏。图中的身份关联、抽取成功集合与原始语料覆盖必须分别记录，不能用“建出了多少结构”替代“保住了多少来源”。

视频索引还可以同时保留时间层级与派生的人物连接，而不只把各片段当互不相关的文本chunk：先按局部视觉变化分段、组织每个视频的时间树，再以ReID提出的同人ID连接不同视频的节点，让查询沿时间和人物两种边找候选。这里的桥是识别器对观察的派生关联，不是真实个人身份或事件因果；错连会把无关片段一起送入reader，漏连则让跨视频证据不可达。

[VideoForest的受限多视频对照](https://arxiv.org/html/2508.03039v1#S3)支持这种联合索引分支，不让语义条目重复次数自动变成独立证据confidence；跨时空分项仍可弱于旧法。应同时保原视频/时间戳、分段树、ReID模型与关联revision、检索路径和实际读到的片段，分别验关联、召回和最终回答。全部编码/跟踪、建树/更新、遍历模型调用与原片独立回归均计费；关联或细节支持不合时，保较宽原片/单视频时间检索与不确定身份，不由跨树路径和多次提及批准真实同人或完整记忆。<!-- source-family:SF-2025-ARXIV-2508-03039 -->

结构化抽取还可能改变被索引的**语料分母**。若只有成功生成 class/entity map 的文件才能继续 embedding，截断、schema failure 或路径/名称冲突就会同时缩小 graph 与 vector corpus；较低 DB 构建时间可能只是少处理了 source，不能直接归为更高效率。应在抽取之外保存独立 source manifest，分别对账已发现、成功解析、产生 embedding 与进入图的身份，不能由最终 node/edge 数自证完整。[受限 Java codebase 对照](https://arxiv.org/html/2601.08773v1)显示这类 coverage—费用混杂及结构邻域检索的局部收益，但没有把遗漏唯一归因于 LLM，也不证明 AST 包含所有 runtime semantics；reflection、动态生成和 dispatch 仍可能缺失。静态结构可作确定性骨架，LLM 补语义边则保留各自 provenance/校验权限，不让缺图静默删去原语料。Manifest 对账、重试、解析与补边均付费；身份或语义不可信时回读 source、采用普通 retrieval 或必要 runtime evidence，保留局部问题下较简单的向量检索。<!-- source-family:SF-2026-ARXIV-2601-08773 -->

昂贵结构抽取不一定要覆盖每个chunk，前提是未抽取的原文仍有独立可达路径。先为全库关键词及其所在句的平均embedding建立concept图，以共现和相似度限制连边，再按PageRank提出core chunks，只对这部分运行较重KG构建；查询同时走全concept图与core-KG，映回原文、重排并在共同context预算下合并。[受限双路分支](https://arxiv.org/html/2510.24120v1#S3)将抽取资格与原文可检索性分开，不是删除非core语料后凭空补全。词、句/文档映射、concept/昂贵KG版本、core成员和双路合并/重复规则须一同保存，中心性与句均值都只是选择代理，不赋事实权威。

全量轻图仍要付embedding、共现/相似边、排序/驻留与刷新费用，双路BFS和重排也未消失；core比例不等实际费用削减比例。默认80%core的构建节省约29%，所谓80%省费来自另一20%core设置，其Hotpot F1还低于全库，不能拼成一个无损工作点。500个validation题的support/distractor构成小corpus，不认证企业规模、全部长尾或独立最终选择人口，若干召回/语义指标仍输旧法。全部抽取/索引、双路查询/reader、比例搜索及独立支持/长尾回归均计费；graph更新、core支持或净质量失配时扩大昂贵抽取、保flat/hybrid原文检索和独立support核验，不由图连通或较少LLM调用批准证据完整与端到端服务SLO。

<!-- source-family:SF-2025-ARXIV-2510-24120 -->

构图还可以先选择便宜但不完备的语言依赖，而不让每个chunk都调用LLM抽完整关系：从dependency triples建立轻图，query用noun phrases与近邻节点作seeds，只展开有界一hop，再将相关chunk/关系与dense或RRF结果共同交reader。[受限轻量分支](https://arxiv.org/pdf/2507.03226v1)以可见语法支持换建图费用，不把语法边认证为事实关系；隐含关系、跨句实体与误解析都可能在召回前丢失。应共同保存parser/实体规范、chunk规则、图快照、seed/邻居预算和混合排序，分别验关系支持、原文召回与答案，不把RAGAS或代码judge当执行正确。原文chunk口径不齐、未给同硬件配对建图/查询墙钟，faithfulness也弱于dense工作点，故这里只保替代路径而非净速或enterprise-ready保证。全部解析/构图、embedding/索引、邻居与rerank/reader和独立回归都付费；语法支持、实体映射或净质量失配时，保dense/lexical、较宽原文候选与必要人工/LLM抽取，不由更多关系或估算token费批准完整知识图和真实答案。
<!-- source-family:SF-2025-ARXIV-2507-03226 -->

语料身份明确后，已有ontology还可以先决定抽取器获准读取哪些字段，而不让模型每次从全文重新发明schema。一条[受限知识入库分支](https://arxiv.org/html/2509.04696v1)按实体类型从既有ontology生成有界snippet，将predicate、domain/range、qualifier与单位要求供给LLM抽取，并与后端规范化配置衔接；供给与排序改变的是可提出哪些事实候选，不使schema合规成为原文支持。Extractor提出的最短surface、归一答案或单位仍需回指原页，第二模型对context与triple给出True也只是grounding代理，不替代实体、时间及冲突核验。工程上应共同保存source、ontology、snippet与normalizer版本，条件外字段或未知单位回到原文和schema维护者，不能由模型自行扩权；这是从接口推出的约束，不冒原系统已实现全部权限协议。抓取、条件制备、抽取/grounder、链接与单位归一、人审和索引刷新均付费，不同筛选人口的precision与coverage也不能合成全网页保证。Schema、来源支持或单位映射失配时，保留原文检索、可信规则/人工映射及待定状态，不由更多入库triples或另一模型同意批准事实。
<!-- source-family:SF-2025-ARXIV-2509-04696 -->

若ontology本身尚未确定，也可以让模型先查询现有表、字段与相关值，按现schema重述对话状态，再提出为用户目标服务的建表/添列/更新；SQL既是读取接口，也是候选ontology的状态变更接口。[TeQoDO的受限分支](https://arxiv.org/html/2507.23358v1#S3)减少直接逐dialogue建表的重复，却不使执行合法或相似词合并成为真实知识、严格同一性和写权限。对话顺序、原source、schema/值revision、匹配阈值、DST中间产物与实际更新须共同保存，模型提议应可审计撤销，不能让自生成schema替原证据扩权。先查再改的局部收益仍依prompt/节点评价，DSTonly未显著、下游hotel缺slot退步，五顺序seed不是五独立训练。原数据、全部LLM/查询与更新、匹配维护和独立事实/下游回归均费，串行构建也限制并行；命名、层级或source支持失配时，保可信固定ontology、人工schema维护与原文检索，不由较少表或较低SQLerror批准无污染、完整事实与自主写库。<!-- source-family:SF-2025-ARXIV-2507-23358 -->

时间材料也可以先转换为关系型事实载荷，再交给 SQL 消费者，而不只让 reader 在原段落中临时推算：分别构造 entity、attribute、snapshot 与 bridge，保留字段命名和时间 anchor，并检查清洗后的行如何回指原来源。符合外键或声称 3NF 不证明实体已正确合并；快照出现时间也不自动是现实任职/事件开始，截断数值、空值和异常回取规则都可能改变可查询事实。<!-- source-family:SF-2025-ARXIV-2512-00329 -->

[有限时间表格对照](https://arxiv.org/html/2512.00329v1#S2)把 schema producer 与 query-model 交叉比较，但有些组合退步，不能将较好点唯一归结构优于模型容量。用 expected answer 反复修 few-shot SQL 的制备人口，应与最终测试隔离；可执行查询和另一模型认可都不替事实/时序验收。原文制备、人工映射/校正、populate、全部 SQL 生成执行和独立事实回归全计费。时间或映射支持不足时，保原文、可信表/显式范围过滤与 Unknown，不由更规范 schema 批准全部时间推理和完整知识正确。

派生关系的核验还可先改变核验器获准读取的证据，而不让它仅复述抽取依据：保留原句与概念关系的两层索引，提出候选边后，先移除直接表达这条关系的句子，再让模型在剩余句中给出valid、invalid或unknown。[LGM的受限分支](https://arxiv.org/html/2511.03214v1#S3.SS2.SSS3)采用这条输入隔离，并暂时接收unknown；后者只是待定关系的准入策略，不能算验证通过，更不能让已入图的边自行取得事实权威。删句可能删除唯一正确证据，也可能留下同源释义，因此应保原抽取句、被移除集合、剩余支持与暂收状态，回到原文独立核验；这些是由接口推出的工程要求，不冒原实现已有完整生命周期协议。公共QA比较实际关闭reflection，不能用其整体F1证明这条核验有效；作者所谓Recall也只是非Unsupported比例，不是gold文档召回。双图制备、全部关系抽取与核验、分块读取/迭代压缩和独立事实回归均付费，迭代上限后的ROUGE截句仍会丢证据，不能由any-length名称批准完整支持。证据、暂收或预算失配时，保原句检索、人工/可信规则与Unknown，不让另一轮模型同意代替关系真值。

<!-- source-family:SF-2025-ARXIV-2511-03214 -->

入库候选也可能从模型自身递归生成，而不是从已有文档抽取：对一个seed询问triples，再让同模型识别object中的新实体、逐层继续展开。这时有三份不同的验收对象：队列是否停止、重复运行是否产生相近集合，以及这些claim是否有独立事实支持。[受限miniGPTKB对照](https://arxiv.org/html/2510.06780v1#S4)只测前两者；同义改名、错误实体和重复后缀能持续制造新节点，96小时截断不是自然终止，有限topic已停也不证明开放域或较早BFS层已经完备。相近yield、Jaccard或embedding nearest-match各自保留不同信息，多对一匹配尤其不认证实体/关系真值；重复交集还能靠缩小保留人口提高稳定性，同时删掉真实长尾或留下稳定错误。应绑定topic门、seed、语言、模型/NER、终止/截断理由与原claim，区分真正独立证据和模型自产库存；换语言又换encoder/翻译时不作单因果归因。全部遍历、失败重试、翻译/embedding、交集与事实/下游检验均付费。命名、停止或事实支持不合时，保有界预算、Unknown及可引用原文检索，不让“知识已物化”或更稳定的图取得外部来源权限。<!-- source-family:SF-2025-ARXIV-2510-06780 -->

当语料由已知 producer 为具体组件和服务生成时，组织结构还可落在 artifact 层，而不先从内容抽取一套实体 ontology。同名 eligibility 规则可能属于不同服务；保留 producer/run、service/domain/feature、类型、源版本与 lineage，把查询先解析为候选 artifact IDs，再在该集合内做 hybrid 检索，能让错服务的近似文本不参加排名，而非期待更高相似度将它压下去。[一项单企业实现](https://arxiv.org/html/2610.32851v1)采用这条分支，并以 artifact 节点及共享 workflow 的多方关系导航；命名结构只保留上游已作的分类，不证明分类或规则本身正确，也不是 ACL。Intent、alias 或 placement 错误会系统性排除证据，LLM 判 scoped 结果不足后扩到全库是恢复候选路径，却可能再次引入碰撞，不能由 confidence gate 自签充分性或权限。Context graph 可回指被消费的规则和源位置，仍须独立检查；usage write-back 也不是新事实的自动授权。Catalog/图同步、元数据维护、扩池及人核都有费用，作者部署的缺陷案例没有给出受控精度增益，widening rate 与 adjudicated retrieval accuracy 尚在评估。缺可靠 producer 元数据或版本/placement 支持时，保留人工分类、较窄已验范围及原文检索，不把这种 artifact 索引提升为通用实体图替代或生产保证。
<!-- source-family:SF-2026-ARXIV-2610-32851 -->

### OCR 之后仍需要 Document-level State Owner

逐页 OCR 保留页内坐标且易于并行，但跨页段落、表格和标题会被切断，RAG 随后面对互相矛盾的 chunk 与结构索引。ingestion 应在 page artifact 之上维护 document revision，跨页合并结构并同步 chunk、locator 与 enrichment；原页和 region provenance 仍是可回溯 source of truth。收益是检索消费同一文档状态，代价是合并错误会跨页放大且更新粒度变大；结构不可靠时回退 page-level evidence。现有结果绑定披露 OCR/VLM、H200 与文档集，不证明跨页摘要可替代原始证据。

<!-- source-family:SF-2026-ARXIV-2605-24973 -->

多模态文档还可为同一原页建立多种派生文字视图：由VLM分别提出summary、sections、facts和hotspots，在各文字索引中检索/融合，最后让答案consumer读取命中的原页图，而不把派生文本直接当全部证据。[受限多视图分支](https://arxiv.org/html/2511.21121v1#S3)将便宜索引与较完整视觉读取分开，却没有消除VLM漏读、数字/版式误解或更新失效；没有单独OCR组件也不等没有OCR式错误。原文档/页、每种视图的producer/位置引用、query扩写、融合与最终reader应共同版本化，分别验候选召回和原页支持。向量bytes不包括图像/HNSW/派生文本，毫秒检索也不包括扩写/生成；全库VLM、embedding/索引、重排/原页编码与独立答案核验均计费。视图陈旧、原页不支持或净预算失配时保原页/可信OCR与较简单单索引，不能用局部召回、混模型QA分或小向量批准事实正确、统一端到端倍率和全费优势。<!-- source-family:SF-2025-ARXIV-2511-21121 -->

文档级状态还可为不同抽取路径提供同一个中间接口：先用稀疏版式和层级信号选择规则、语义切分或视觉解析，再把结果汇到保留标题路径、不可切原子单元标志与容量计数的树。容量检查决定哪些文本需要继续切分，不能擅自解除表格或图像的完整性约束；再沿祖先或前邻取回定义，补成可检索的局部上下文。树指针和句子边界ID合法，不证明提取正确或补入文本具有事实支持；原始span、抽取路径与派生title/补写应分别留身份。这个接口与直接chunk、heading导航可共存，而非总要新建外部图数据库。[有限两语料对照](https://arxiv.org/html/2603.18409v1#S4)支持比较结构与局部补全分支，但粒度、额外文本和处理预算也共同改变，不能把收益唯一归于正确层级。复杂文件的token支出可高于统一语义处理，串行探测/审核也更慢；parser、树驻留、补写、编码和索引刷新均计费。原子单元超容量、OCR/层级不可信或定义无法回溯时，回读原页、采用经核验的page/flat chunk与人工切片，而不以扩写或较高召回代替source支持。<!-- source-family:SF-2026-ARXIV-2603-18409 -->

目录本身还可以成为正文结构的外部先验，而不只是一份检索键：先将目录项与正文标题作精确匹配，再以近似或包含匹配扩充锚点；未匹配的目录项只在相邻锚点限定的正文窗口内，由模型判断是否缺少概览标题并提出插入位置。[一个受限解析分支](https://arxiv.org/html/2511.16417v1#Sx3.SSx2)由此把目录抽取、匹配与结构补入分开。插入的是目录提供的标题，不是已在该正文位置观测到的文字；目录版本、匹配方式、原span/页与派生位置应分别保留，近名错配、重复标题、目录缺项或锚点错序时不能靠更通顺的树自证保真。该分支可在已核阅读序上独立使用，本次不采用原继任边阈值加topological sort即保证无环或唯一阅读序的主张，也不从全流水线分数认证每处插入正确。有限累加消融支持继续比较这一步，但没有独立heldout模板、标题保真与等预算归因的完整证据；全部目录/版式解析、匹配、窗口推理、人工结构标签与独立原文回归都计费。锚点或正文次序不可靠时保留原页、未匹配目录项和较窄人工核验，不将补入标题当作原文事实或授权下游财务判断。<!-- source-family:SF-2025-ARXIV-2511-16417 -->

多语言文档比较还有一个容易被隐藏的输入层：视觉 page、普通 OCR 文本与包含图示语义描述的转录，并不是同一份检索材料。保持 retriever 与评价协议不变、只改变 OCR 和预处理后，text-only 路径的表现仍可明显变化；因此“视觉检索优于文本检索”不能只归因于 encoder 模态。评价要共同保存 page 到检索表示的转换器、语言设置、图示描述 prompt、chunk 与索引版本，先做固定 retriever 的输入表示对照，再讨论换 encoder 的增量。

更强转录会增加处理成本，也不能可靠还原空间关系和非文字图形；按同一评价集逐语言选择最佳 OCR 配置还可能乐观地偏向该集合。[2603.04238v1 §3、Appendix C Tables 3–4](https://arxiv.org/html/2603.04238v1)支持检查这种归因混杂，而其中引用的多模态基线并非全部在同一环境重跑，不能推成 lexical 方法普遍胜出。普通文字与稳定语言的简单 OCR/lexical 路径继续合理；图形或布局是关键证据时，保留视觉表示与独立切片验收。<!-- source-family:SF-2026-ARXIV-2603-04238 -->

### 文档结构、查询改写与答案核验必须分层消融

单一 chunk index 在问题局部、文档结构弱时简单、低延迟，也容易维护统一 freshness；但标题、表格解释和结论跨页分布时，继续增加 query rewrite 或 answer checker 未必能补回 ingestion 已经切断的 document structure。RAG 的三类改进应先作为不同责任层分别验证：document-side 负责可导航结构，query-side 负责表达信息需求，answer-side 负责提交前核验证据是否足够。

跨页证据还可分别通过两种载荷交给reader：细粒度chunk先定位原parent page，取回同页表格、图像和版式；另从跨页语义聚合树取摘要，提示远距离关联，而不让摘要替代原页。[MMRAG-DocQA的受限分支](https://arxiv.org/html/2508.00579v1)同时保视觉描述的检索键与原视觉读口，聚类/摘要仍可能合错事实、丢限定条件，重排分数也不是真实支持度。更多页与摘要可引入干扰，拒答人口还可能变差；解析、视觉描述、索引/摘要维护、重排与全部reader输入都计费。源页、跨页支持或净质量不合时，保原页/locator、较窄flat检索与独立证据核验，不由更高总体QA批准摘要权威、完整召回或任意长文档推理。

当consumer要交付逐字证据时，还须在语义相关之外检查span是否合法：人工直接选source子串与模型自由生成JSON文字不是同一接口，输出应回核document revision/offset及实际原文，再另验论点支持。[受限证据span对照](https://arxiv.org/html/2511.21401v1#S3)中，高无效率可来自复制/格式失败，不证明source无证据；只在valid交集匹配token F1，又可能忽略未匹配span/遗漏，不能由选中人口成绩超过人类均值批准事实检查超人。Source/comment权限、文档版本、合法/无效与遗漏分母、两人标注和matching规则须共同保存。全部检索、生成/回查、人审、匹配及独立事实核验都付费，约束解码只是可选工程退路，不是原实验已证能修复支持度。引用、覆盖或source不可靠时保原文直接选择/可信人工摘录、Unknown与独立支持检查，不由相似文字、合法JSON或更大模型批准可引用真证据和完整事实正确。<!-- source-family:SF-2025-ARXIV-2511-21401 -->

责任分层还要落实为可检查的中间产物：保留原文chunks、初检集合、rerank次序与最终输入，才能区分根本未召回、重排丢失和证据已给却答错。一个[受限自动归因器](https://arxiv.org/html/2510.13975v1#S5)用recall比较与阶段化LLM判断提出最早错误位置，人工一致却仅57.8%，重复自洽不等根因正确；上游错误也可能遮住后继缺陷。应将该结果当排查提案，用冻结输入的局部干预和人工核验再决定修哪层，不能把同时改chunking与检索量后的提升唯一归于某一层。日志、重复judge、人工标注和回归均付费；gold定位、阶段阈值或归因不稳时保留原trace与Unknown，回到独立召回/支持/答案检查，不由“多数次都怪生成器”批准重训模型。

<!-- source-family:SF-2025-ARXIV-2510-13975 -->

检索值也可能作为迭代 solver 的暖启动，而非一段可引用文本；此时要分别验 key 是否找到条件相关项、value 提供什么先验，以及加噪/后续 refinement 怎样消费它。可固定 consumer，比较 aligned gold、保 value 分布的 shuffle、所测 constant 与随机控制，再另测真正可部署的预测值。[RW-EBR 的小型 graph-EBM 诊断](https://arxiv.org/html/2606.26476v1)中，gold oracle 暖启动的改善并未转成 cold-prediction 暖启动收益，后者反而未过预设退化闸；aligned 对 shuffle 的 swing 也不是可相加的因果贡献或所有 prior 的上界。Oracle、有限 key screen、warm 实验和真实部署须分账，cold 多 seed 不替暖臂配对不确定性，选过 constant/阈值还需独立评估数据。Key/库制备、检索、噪声/refinement、选参与完整质量回归均付费，forward 次数不当实际时延；值支持、consumer 相容性或净质量不合时，保原 cold solver、可信条件/较窄检索及不调用暖启动，不从近邻质量或 oracle 成功批准真实 reader 必然受益。<!-- source-family:SF-2026-ARXIV-2606-26476 -->

消费阶段诊断之前，还要验收日志是否真的表达了这一条流水线。异构 API 可先按 call identity 配对 request/response，再将字段和顺序映到共同的 query、embedding input、retrieved/reranked chunks、generator context 与 answer schema；已知格式用规则，陌生格式再由模型提出可审查的映射。[RAGLog 的受限日志归一化](https://arxiv.org/html/2611.03725v1#S3.SS3)复用每条 pipeline 的 mapping，并在下游输入确实保留原检索集合时重建无 API 的 retrieval 输出；这不是恢复所有内部状态。应保原日志、run 边界、映射版本及字段来源，区分 stage 本来不存在、调用未捕获、映射失败与检查未发现故障，不能把规范化后的缺字段或未知调用自动解释为健康；API/排序表示变化后也要重新核验，而非只沿用旧路径。

在这些可观察产物上，可分别检查约束是否被改写、证据是否到达、是否被重排排除，以及答案是否使用了已给证据，再用带标签开发运行训练的分类器合并信号；在线不看 reference answer，并不等于不需要离线标签或新的适用性验证。自然故障、注入操作、注入后确实显化的故障和最终答错须分别计数，答对仍可能掩盖阶段缺陷，注入也可能被后继吸收；预测概率或最早 flag 只能提出排查位置，不代冻结输入的根因干预。映射成功不保证新 pipeline 的检测仍准，共用 schema 的 judge 与 detector 还可能一起漏错，阶段误报阈值也不保证整 run 的误报上界。原日志授权/采集、映射审校、全部离线标注训练与在线 checks、误报排查和独立回归均计费，短分析秒数/单次 API 费用不代生产 TCO 或 SLO。可见性、标签或归因不可靠时保原 trace、Unknown、独立召回/支持/答案检查与人工局部核验，不由一个较高 F1 自动批准修改流水线或宣称根因已经证实。<!-- source-family:SF-2026-ARXIV-2611-03725 -->

同在ingestion层的改动也未必可独立相加：对矩阵式CSV，抽取schema规定的实体/关系需要输入serialization提供对应的row/column锚点。一个[受限factorial对照](https://arxiv.org/html/2605.21974v1)分别改变格式与schema，观察到不匹配时数字被升为实体或抽取拒绝，普通下游检索QA又可能掩盖graph中的value-binding差错。因此应保原单元格/行身份，分别检查建图事实、图依赖查询和最终回答，而不由schema合规或edge/node比例认证保真。该证据偏矩阵表，其他布局、host与模型存在反向或部分激活；比例fallback也可能漏掉结构正常的错值，不能称worst-case保证。序列化/抽取、gold整理、图索引与分层回归全部付费；锚点、schema或绑定质量不稳时，保原表、可信确定性parser/行级路径与独立value核验，不以更复杂schema替代source事实。<!-- source-family:SF-2026-ARXIV-2605-21974 -->

### 代码语料必须同时保住依赖单位与历史案例身份

对代码而言，切出文本并不等于切出可执行的证据单位。同名函数在不同文件、编译配置和调用路径下可以有不同含义；只按相似度取旧修复，又可能把另一版本的症状当成本次根因。因此先保存当前仓库的定义、引用与环境身份，再把历史案例作为另一路可撤销的检索载荷。下列分支分别改变根因假设、复现骨架和意图定位，不能把其中任一项检索成功直接交接成“修复已完成”。

代码修复检索还可把“当前仓库有哪些依赖”与“历史上哪些修复可能相似”分成两份证据。先由静态代码图取变量、方法、类和文件的定义/使用供模型提出根因，再把当前bug与这份根因假设共同编码，检索由历史bug-fix及其生成解释组成的索引，最后才提出patch。[一条受限修复分支](https://arxiv.org/html/2506.23100v1)支持这项阶段分工，但静态图不保证完整运行依赖，LLM解释与相似fix也不自动认证根因；错误假设还会改变检索人口并强化同错。应保存仓库/定位证据、根因proposal、索引及解释producer、检索/生成预算，分别检验取证、patch通过测试与独立语义正确。历史标签制作、embedding/索引、分析工具、候选生成、测试和人审全计费，已知bug位置与有限去重不能继承到开放定位或无污染保证；根因不稳、无合格历史支持或预算失配时，保留原bug查询、直接依赖取证与独立修复验收，不让检索结果自签正确patch或执行许可。
<!-- source-family:SF-2025-ARXIV-2506-23100 -->

为复现一个深度学习bug，检索载荷还可先选择模块，再补齐该模块的训练loop和依赖：先按最相关snippet给module排序，每个context只组织相应执行骨架，生成失败或不相关时有界换context重试。[RepGen的受限分支](https://arxiv.org/html/2512.14990v1)因此改变的是复现候选的证据包，不使最高相关模块等于真实根因；循环中由LLM估计的运行状态仍是proposal，静态检查和症状相似也不是实际训练回执。独立实验另做真实执行验收，应与这条推测反馈分开，保原错误类别、metric容差和环境/数据身份，不能由相似症状认证同一root cause。经人工先筛可复现bug后的成功率不代表全部仓库，复杂环境和缺数据仍会失败；全库索引/重排、loop与依赖制备、全部生成失败、真正运行与独立根因回归均付费。模块支持、环境或oracle不足时，保原issue、较宽依赖取证及显式人工/隔离执行，不由模拟runtime文字批准故障已复现、已修或净缩短排障时间。<!-- source-family:SF-2025-ARXIV-2512-14990 -->

当前仓库也可以先按功能意图缩小范围，再按程序结构精确寻址，而不只检索相似旧fix：将一个feature关联到参与它的文件、类和函数集合，issue的自然语言查询先取这份候选，再在其中查定义、继承、重载与调用关系，才把定位上下文交给patch生成器。[受限C++修补分支](https://arxiv.org/html/2511.16005v1#S3)把意图索引与AST结构索引分开；前者提范围，后者消除部分名称歧义，都不是缺陷真值。宏/编译配置、template实例、动态dispatch及解析失败仍影响结构支持，未披露的完整intent生成/更新配方不能由一张映射式补出。

定位还须接回可执行行为：同snapshot复现的failing PoC只给部分spec，附加测试/回归和LLM选择也不证明任意输入已修；原Prune/selector文字与算法的消费者未完全绑定，不采用语义等价剪枝或完整端到端配方。有限消融支持两索引的局部作用，却不将换底座/十候选的headline差额独归检索；复现和定位仍会失败，各阶段百分比也非同分母转移概率。预解析/intent与embedding索引、Docker/build、全部候选/turn/测试及独立行为回归均计费，少patch轮次不等全流程净速。定位、环境或质量失配时，保原代码/较宽词法与结构候选、显式复现和人工核验，不让精准名称或测试pass批准通用C++语义正确与生产安全。<!-- source-family:SF-2025-ARXIV-2511-16005 -->

同一代码安全语料还可以派生成两种不同载荷：按漏洞类别归纳抽象指南，同时沿修复处的程序依赖提取聚焦代码片段；查询端从草稿与诊断提出原因、接口等多个facet，逐层检索并融合指南与例子交给生成器。[RESCUE的受限实现](https://arxiv.org/html/2510.18204v1)把规范性提示与可参照代码分开，不使归纳指南成为权威规范，也不保证slice保全所有必要上下文；多facet还会增加相关但不适用的噪声。须保原漏洞/修复、切片与总结版本、各查询来源和回读关系，生成后仍分别验功能与安全。原SecurePass只是同sample通过unit test与CodeQL的交集，Semgrep反馈也不是独立真值或未知CWE证明。语料制备、依赖分析、草稿/诊断、检索融合与最终生成全计费；指南冲突、切片缺依赖或质量失配时，回读完整可信修复、保普通hybrid/原代码上下文与独立安全检查，不由更多检索层批准安全代码。

<!-- source-family:SF-2025-ARXIV-2510-18204 -->

规则检索也可以按函数构造query，并把原模式库留成可更新的派生产物：提取函数、pragma、state/event及有限深度callee，按相似度召回已有pattern，再让多轮模型判定提出结构化bad-practice结果及新增或改写的模式。[SCALM的受限分支](https://arxiv.org/html/2512.15179v1)把代码支持、案例检索与模式更新分开，不把相似pattern或可解析JSON视为漏洞证明，普通bad practice也不等可利用安全缺陷。Regex/括号切分与有界callee会漏动态依赖，重复模型判断可共同错误，反馈还可能污染后续检索；原代码版本、函数/调用支持、pattern来源与revision、实际召回及更新前后结果须可回读。全部切片/embedding、候选与模型调用、模式维护和独立功能/安全回归均计费，合成mutant上的高recall不授真实未知漏洞覆盖。支持、pattern或净质量失配时，保完整源码、可信静态规则与人工/独立测试，不由更高局部分数、反馈闭环或少量主机计时批准安全代码和自改规则永久有效。
<!-- source-family:SF-2025-ARXIV-2512-15179 -->

### 层级导航扩大的是可读范围，不是单个命中的证据权威

Flat chunk 的优点是每个命中都对应一份明确原文；层级结构则多了一步间接寻址：先命中标题或摘要，再按 locator 打开真实片段。前者适合局部精确问题，后者适合证据跨段、标题有稳定语义的文档。两层不能只按“返回几个节点”比较：一个摘要节点可能展开一整章，真正消耗的原文、权限与 token 才是共同预算；还应保存展开前后集合，才能知道遗漏发生在入口检索还是页面读取。

对书籍、报告和规范等有可靠标题层级的 corpus，可以在 chunk index 旁维护一个 heading index。查询命中标题后，retrieval controller 再按 token/权限预算展开对应 page 或 section，并与普通 chunk candidates 去重、重排；heading 只拥有 navigation proposal，完整页也不因被展开而自动获得 support authority。索引身份必须同时绑定 document revision、heading extractor 与 section locator，避免文档更新后结构入口仍指向旧页。

该分层能恢复跨段关系，却增加双索引 freshness、布局解析误差、整页噪声和 Context 成本；标题抽取错误还会让一次命中扩散成更大的错误上下文。扫描件、无格式网页或 OCR 质量不足时，应回退经过核验的 LLM heading extraction 或普通 chunk/hybrid retrieval；简单精确查询继续直接走 chunk baseline。Exact-v1 的 factorial 实验只覆盖一个企业 RAG、8 份结构化文档、40 个查询和两个生成模型，证明三个层在该 workload 中具有互补性，不证明 heading index 普遍优于 Agentic Search，也不支持把作者的参数设置外推到其他 corpus。

<!-- source-family:SF-2026-ARXIV-2607-24781 -->

层级入口也可以由模型生成，而不只是读取现成标题：从同一文档产出outline、core摘要及原子chunks，多路径采样后按边界清晰度和条件重建分数选样，再蒸馏给较小reader。[MoM的受限分支](https://arxiv.org/html/2510.14252v1#S3)把摘要key与原段组织成可检索的派生对象，却不让较低perplexity或教师偏好认证事实完整；反向生成的思路也是训练标签而非真实阅读过程。多层向量优于融合向量的结论依查询分布与表示估计假设，不能由均值推出所有查询的概率保证。教师生成/选样、训练、三层索引和回读均付费；结构、原段对应或独立答案失准时保原文chunk/可信heading与人工核验，不把“document memory”变成事实源或Agent已记住的保证。

<!-- source-family:SF-2025-ARXIV-2510-14252 -->

派生索引也可以分成主题与实体两种粒度，让第一阶段的答案成为第二次检索的条件，而不只把多层候选直接拼接。一个受限分支逐 chunk 抽主题超边及关键实体，另建细实体与多元关系超边；查询先按主题词匹配超边、取邻接实体及原文 context，生成暂时的主题答案，再用这份答案和实体关键词调整实体检索，取邻接关系和原文回填终答。[Cog-RAG 的受限接口](https://arxiv.org/html/2511.13201v1#Sx4)由此形成“双结构索引—主题答案—实体补检”的消费链；所述扩散是有限阶段的邻接获取，不是无界图推理。主题答案、模型抽出的高阶关系和共现边都只是派生状态，不因图可连通就成为因果或事实来源。

错误主题可能同时偏转后续召回并进入最终回答，形成自我强化；应保原 query、chunk/source 与索引版本、各阶段关键词/候选和 context 回填身份，必要时并行直接实体或 dense 检索，独立检查原文支持。作者有限语料的 LLM 质量偏好和组件消融支持这一接口的局部取舍，不证明真实检索 recall、逐事实 grounding 或所有维度优胜；默认抽取/回答/评审使用同类模型，交换答案顺序也不能消除共同错误。仅主题检索较差与“加入主题必然伤害”不是同一干预，双阶段比较还须计中间生成和预算变化。离线多轮抽取、embedding/双图维护、query 分析、主题答案与二级召回/终答、评审和独立证据回归均付费；主题或实体身份不稳、原文缺支持或净预算失配时，保原文 chunk/hybrid、直接召回和 Unknown，不让更完整的组织或更高说服力分批准消幻觉、临床/科学结论与端到端服务净速。
<!-- source-family:SF-2025-ARXIV-2511-13201 -->

层级索引还可由受训练的句间关系生成，而不是依赖原文标题或生成摘要：先聚合多head/layer的attention并对称化，逐次合并关系最强的两组，保存原句叶节点与递归聚合表示；查询沿固定树做beam search，同时收集不同层的候选。这样的内部节点可能连起非相邻句子，不是原文连续section，递归两子均值也不等所有叶子等权。应保原span、叶集合与树/encoder版本，不能把attention强、树连通或父向量当完整语义证据。

[SproutRAG的受限消融](https://arxiv.org/html/2606.18381v1#S4.SS4)支持检索表示、关系监督和跨层搜索分别比较；原固定树不能随query重新组织，beam也可能早剪掉相关分支。比较预算须把内部节点展开为同一底层证据单位，不能用相同node数换取更多原文；其在线token口径排除离线训练/建库和输出，质量也未全面超过更重系统。训练、attention提取、树构建/刷新、rerank与生成全付费，关系、召回或预算失配时保flat/hybrid、可信heading与原文回读，不由较高综合分或较少在线token批准完整召回和净服务收益。

<!-- source-family:SF-2026-ARXIV-2606-18381 -->

标题前缀改善排名，还可能只是额外文本改变了 embedding，不能仅拿无前缀 baseline 归因于正确结构。可在同 chunks、encoder 和检索算法下，将与 chunk 对应的 heading path 与跨文档置换的路径分别编码，匹配格式和深度分布、核对残留同文赋值，再按原文 content-only offsets 计相关性；前缀自身也须计入 token budget。[两语料受限对照](https://arxiv.org/html/2610.10170v1)支持这条归因控制，却只有小幅检索效果，没有答案级效用验证。若再用 section router 剪候选，应另测第一阶段保留 gold-bearing section 的概率，不能由后续排序较好掩盖证据已被剪掉；有限 centroid/top-5 退步不否定所有层级检索。结构诱导、修复、置换回归、重编码与额外 prefix 均付费，归因、召回或预算失配时保留 flat/hybrid 和原文 chunk，不由组织形式批准替换完整证据。<!-- source-family:SF-2026-ARXIV-2610-10170 -->

### Structured Retrieval 是可撤销的中间表示，不是新的事实源

<!-- semantic-body-binding:SF-2026-ARXIV-2605-24366:start -->
原文 chunk 在噪声有限、版式简单时保留信息最完整，仍是合理 baseline；当 corpus 中 metadata 不一致、表格关系散落
且 query 依赖结构约束时，只做 embedding search 会把格式噪声和事实关系一起交给 reader。一条受限演进路径先对
metadata 做 quality-aware normalization，再通过 semantic/structural consistency Gate 生成表格化 intermediate
retrieval object。检索可以利用 row、column 与实体关系，但每个 cell 必须保留回到原文 span 的 provenance。

结构化接口提高了可过滤性，也会引入表格化信息损失、metadata drift、离线构建成本和错误 schema 的系统性放大。
exact-v1 的收益只绑定作者披露的数据、生成流程与 ablation，不能证明任意 noisy corpus 都适合表格化。若 table
quality、原文可追溯性或 query-side sufficiency 失败，应回退原文 chunk 或 hybrid retrieval，并把结构化结果降级为
候选索引，而不是让它取得 evidence authority。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-24366:end -->
<!-- source-family:SF-2026-ARXIV-2605-24366 -->

#### 结构化表先解决字段与人口，再交给查询执行

把原文转成 records 后，系统至少有三项不同的正确性义务：某条记录是否忠实于来源、需要的记录是否全部进入表、查询是否对这份表执行了正确运算。设问题要统计三家公司的收入，抽取值都正确但漏掉一家公司，SQL 的 SUM 仍能完全正确执行而给出不完整答案。因此 schema、单位、缺失值和实际输入记录集合必须先可回读；SQL 执行只能接手已经显式交付的这份人口，不能替抽取器补齐语料。

当问题要求跨多份文档求和、比较或分组时，还可以先把原文制备成共享字段的record，再让SQL承担声明的聚合，而不是把若干相似chunk交给reader临时汇总。共同schema规定每份文档要提出哪些值，逐文抽取与类型检查形成派生表，query则选择、过滤或聚合这些记录；这改变了回答可见的证据单位，也把一部分在线阅读移成离线制备。字段缺失、单位不统一或预筛漏文档时，SQL即使执行正确也只聚合了错误或不完整的人口，后置文字检索不能自动恢复被schema排除的事实。

[StructuredRAG的受限对照](https://arxiv.org/html/2511.08505v1)中，人工gold schema与自动schema的差额说明应先验收可问字段和抽取支持，不能由结构化名称推自动方案普遍优于原文检索。每个值须保原文span、单位/时间、缺失状态与schema/抽取revision，聚合也要保实际输入record集合；类型合法不认证1M与1B的数值意义相同。Schema设计和人工修订、全库抽取、SQL生成/执行、更新重建与独立答案核验都付费。稀有字段、单位或语料覆盖失配时，保留原文/可信原生表、较宽候选与Unknown，重新制备受影响record，不让可执行查询或oracle schema成绩签发完整事实与净降本。

<!-- source-family:SF-2025-ARXIV-2511-08505 -->

对原生关系表，查询相关性和表间可组合性还应分成两份召回信号：一张表没有直接复述问题，仍可能提供连接已召回表所需的字段。可先按query取base tables，再用带原表身份的列表示提出兼容候选、按query重排补入，最后在上下文预算内联合选择。[一条受限多表检索分支](https://arxiv.org/html/2511.00805v1#S2)把列编码与索引前置，在线不靠大模型逐表搜索；但列名和值接近只提出join候选，不证明外键、类型/单位、键唯一性或实际值域匹配，单个高分列对也不保证整组表连通或足以完成多跳连接。应保database/table/column身份、schema与数据版本、编码和候选来源，将“检索得到哪些表”与“真实关系是否允许组合”分别核验。

扩展提高候选覆盖，却会把噪声和额外列对评分交给下游；再压回固定k也可能删掉必要桥接表，完整gold-table召回仍不等正确SQL或执行安全。原研究主文与附录的refinement公式并不一致，不能据结果表补出唯一部署配方；局部生成器还会在扩展或过滤后退步，须分测召回、候选压缩与实际执行结果。免在线大模型检索不免离线模型生成的table description、列编码/索引刷新、cross-encoder评分与最终SQL生成，所有建库、查询、重排和质量回归均计费。Schema漂移、兼容性或净预算不合时，保可信显式schema/键关系、较宽候选与原表回读，或退回普通lexical/dense和独立SQL校验，不让embedding相似、较少生成token或“可连接”分数替真实数据库约束签字。

<!-- source-family:SF-2025-ARXIV-2511-00805 -->

当 SQL schema 召回已经承认桥接关系，还可以在显式键图上补连接列；若图同时消费数据库声明和模型推测，就必须先把真键与推测边分开。[GRAST-SQL 的受限结果](https://arxiv.org/html/2512.16083v1#S3)的连接图既有真 schema 信息又有推测边，两者不是同一证据；一条较短的连通路线也可能漏掉用户实际需要的另一条语义路径。应登记真键、推测边、选中与丢失的路径、输入长度，并分别核键资格、正确语义与执行结果。连通补齐可增加召回并损精确，较短提示也可能伴较长回复或质量反退。构图、核键、关键词/图选择、生成及独立业务语义都付费；推测边或实际约束不齐时保可信原 schema、多个可回溯候选与受限执行验证，不由连接图自动批准权限、正确查询或全费下降。<!-- source-family:SF-2025-ARXIV-2512-16083 -->

大schema也可以先按语义类型拆召回，再恢复完整的消费单位：把table/column的名称、描述、别名和值格式分别索引，以原问题和生成关键词并行查询各类型，从列等细粒度命中汇集有限table候选，再由语言模型选表、回装其完整schema给SQL生成器。[RASL的受限分支](https://arxiv.org/html/2507.23104v1#S4)将实体相关、表选择与SQL执行分开；可选类型权重使用训练标签校准，不是所有配置均免监督。Schema层级/回指、类型索引与encoder、关键词/权重、table cap及生成/纠错模型须共同保存，分别验召回、预测表与执行结果。五十table上限不是token cap，关键词和类型权重在部分切片也退步，较少表或完整gold库schema不保证正确SQL。建库/描述、全部查询与表预测、完整schema prefill/纠错及独立执行回归均计费；有限输入token费用不能代全链成本或普遍净省。Schema、选择或预算失配时，保可信显式schema、普通lexical/dense/较宽候选与独立SQL校验，不由高召回批准完整关系、无幻觉或执行安全。<!-- source-family:SF-2025-ARXIV-2507-23104 -->

原生数据库的schema候选还可在任务中修订，而不只做一次静态列召回：先给全部table names和有限ANN columns，再按问题探查真实schema/少量sample rows、试验SQL，并把新发现的必要列显式加入当前状态。[AutoLink的有限分支](https://arxiv.org/html/2511.17190v1#S3)把列发现与生成器消费分开；SQL能执行只证明当前库接受它，不认证问题含义、schema充分或访问许可，sample也可能漏长尾值。Database/schema revision、已见与新增列、探查结果和调用预算须共同保存，更多返回列会提高全gold召回也会增加上下文。ANN建库、所有模型/数据库探查、候选SQL纠错/投票与独立语义验收都付费，多数执行结果也能共同错；库权限、覆盖或净预算不合时，保可信显式schema、较宽静态候选/原库核查与有界只读工具，不由可执行或较高SRR批准业务正确和生产安全。

<!-- source-family:SF-2025-ARXIV-2511-17190 -->

从黑盒模型抽取规范化字段时，还可以把“字段值”“模型复制的context”和“原文中的支持位置”分开：先让每项同时给type、payload与候选context，再以字符级局部对齐定位原文span，最后由独立NLI或grader检查该span是否支持`Type: Value`。[SafePassage的受限对照](https://arxiv.org/html/2510.00276v1#S3)支持这条抽取后审查分工，不让schema合法或字符串相似直接批准事实。局部对齐分数不证明整段覆盖、唯一位置或否定/日期条件完整，语义scorer也可能错；应保存原文revision、原/对齐context、字段归一规则与scorer/阈值，含糊时扩大原文并保留Unknown/人工核验。过滤只处理已提出的字段，不能恢复漏抽项；法律实体上的检测recall、silver加少量人工训练及组件吞吐也不等通用faithfulness或全链省费。抽取、对齐、teacher/人工与scorer适配、全部核验和误拒/漏检回归均付费；定位、支持或净预算不足时，保留原span、简单精确匹配/既有抽取与人工复核，不把一个support分数授予现实真值或执行权限。<!-- source-family:SF-2025-ARXIV-2510-00276 -->

表格没有可用概念schema时，也可以先从每张表的少量样本提出一条从通用根到具体类型的完整路径，再跨表归并节点与边、按频次处理冲突，并用模型复核父子关系、归纳属性及关系候选。[SI-LLM的受限分支](https://arxiv.org/html/2509.04632v1)把局部路径生产与全局派生结构分开，不让多数边或同伴模型同意取得ontology真值；删除自环和逆边也没有穷尽长环、多继承或同名异义。示例路径、外部类型支持、采样行列、深度与归并阈值须和派生schema共同保存，较高Purity或更多类型不证明全部属性、关系和层级正确。样本读取、全部生成/重试、剪枝复核与索引维护都计费；类型颗粒度、结构一致性或来源资格失配时，保留原表/字段与人工schema、较窄映射及独立关系核验，不由一张可画出的概念图批准事实、完整数据库约束或后续答案。
<!-- source-family:SF-2025-ARXIV-2509-04632 -->

#### 关系导航要分开实体身份、边语义与查询约束

表格提供共享字段，图结构提供可遍历关系，两者是可组合的索引接口而非先后替代。图的一次命中至少要回答：节点是不是原来的对象，边是否确实由来源支持，整条路径是否实现原问题的条件。比如“A 公司在 2024 年收购 B”与“B 的创始人是 C”可以支持一条特定关系链；把另一家同名 B 合并进来，或把方向走反，路径依然连通却不再证明该结论。因而下面的结构过滤、路径计划与层数选择都必须保留 entity binding、边方向和原文回指；连通性不是这些条件的替身。

结构图的连通性也取决于实体身份，而不只取决于抽出了多少边：名称稍异的同一实体会被拆开，按相似度过度合并又会把不同对象压成一个。可先blocking缩候选，再匹配、选canonical并重接关系，或保留别名链接；[DEG-RAG的受限分支](https://arxiv.org/html/2510.14271v1#S4)还用LLM分数删可疑triple，但共享邻居、embedding接近和judge同意均不证明同一实体或关系为真。原描述、被合并身份与源span应可回读，图更小或问答偏好胜率更高不认证无损；重摘要、重接边、索引刷新、judge与回归都付费。误合/事实支持无法核实时保原图、synonym-only或原文检索，不用紧凑图替来源身份签字。

<!-- source-family:SF-2025-ARXIV-2510-14271 -->

删除后的增量修复和从剩余文档完整重建可以得到同一张图，却仍可能**一致地认错实体**。[Lightfoot v3 的受限对照](https://arxiv.org/html/2611.11010v3#S5.SS0.SSS0.Px8)展示了两个账号或订单因名称接近而被归到同一身份；拒绝连接明确编号冲突的名称，只挡住直接错配，不能保证途中没有一个无编号别名把两边接起来。因而重建对照验的是变更是否传播，权威标识和人工标注的难对验的是身份是否准确。区分不清时应保留可回读原名和独立节点，而不是让两个运行途径相互证明同一套合并规则正确。<!-- source-family:SF-2026-ARXIV-2611-11010 -->

图内的语义接近还可以只增加一条关系，而不触发实体合并：对document、dataset与task分别建类型，用ANN提同一实体的候选，再经规范别名或显式身份判定决定是否merge；另将不同任务之间的语义相似保成边，让传播与rerank消费。[KATS的受限分支](https://arxiv.org/html/2512.15363v1)由此分开身份等价与检索相关，不能用同一cosine阈值替两者签字。Query选task seeds后传播到dataset的分数仍是排序代理，模型认定同名、同系列或相近规模也不等严格同一资源。应保存类型/alias与合并谱系、相似边及来源、query seed/传播和rerank版本，再按实际任务验资源可用性。按文本hash增量追加不解决旧版本修订、删除传播与误合撤销；抽取/LLM判同、索引重连、传播重排与独立资源核验全费。身份、更新或目标支持不足时，保独立节点/别名链接、原描述与flat/hybrid检索，不由图连通、宽松Hit@k或增量曲线批准完整同一性和全生命周期更新可靠。<!-- source-family:SF-2025-ARXIV-2512-15363 -->

同一文档还可以同时保存章节树与跨章节实体图，并以实体到原block的映射连接两种粒度：query按问题类型选择子树、实体邻域或跨文档聚合，再把实际原文交给reader。[受限多索引分支](https://arxiv.org/html/2512.03413v1#S4)由此分开层级定位、关系导航与答案消费，不让树节点或更密图取得事实权威；所谓global也只相对当前导入的snapshot与operator支持，不认证全世界穷尽。离线实体解析须另验new/merge资格，降序相似分数的局部阈值不能自行证明身份相同，原打印ER判据未闭时不照搬完整构图recipe。应共同保存树/图/映射revision、原block、解析器、query路由和实际打开的支持，分别验召回、误合并与最终答案；有限联合消融不隔离每个operator贡献。构建/解析、embedding、全部检索与聚合、reader及更新回归都计费；实体或结构支持失配时，保原chunk/hybrid检索与source-linked readback，不由结构完整、少实体或更高QA均分批准真实知识图、无幻觉和净降本。<!-- source-family:SF-2025-ARXIV-2512-03413 -->

结构还可以先限定候选集合，而不只作为 relevance 的加分项：给定 anchor 与有向图，先按声明的方向/深度取得可达子图，再只在其中进行向量或 BM25 混合排序。[受限 PCR 对照](https://arxiv.org/html/2511.18313v1#S3)把结构合规与语义排名分开，过滤后的可达率高是定义结果，不证明图正确、候选相关或有访问权限；有限合成图中，严格过滤还降低总体 relevance。Anchor/图 revision、边方向、深度、原文映射与空集策略必须一起保存；空可达时退回全局检索会取消原结构约束，不能仍报同一合规保证。建图/embedding、BFS/索引、全部排序与 reader 支持核验均付费，本机小图毫秒数不授大图 SLO。图、anchor 或召回支持不合时，返回 Unknown/明确请求放宽条件，或采用已授权的原文/hybrid 路径，不由连通、固定 top-k 或显著性标签批准事实正确与全面优胜。<!-- source-family:SF-2025-ARXIV-2511-18313 -->

原生知识图谱还可让语言模型只提出关系序列，再由确定性遍历执行：给定实体起点、hop与relation菜单，一次生成计划后沿原KG作BFS；若把在线生成换成小模型，可蒸馏完整计划，或训练只看当前问题、节点/边与hopcontext的局部scorer，再以有限宽度剪路径。[受限多跳分支](https://arxiv.org/html/2511.19648v1#S3)因此分开计划语义与边存在，后者可核不使前者正确，也不修复实体链接、缺边或KG本身错误。应绑定原图/别名、方向与hop支持、teacher计划/学生、边表示、relation聚合与剪枝，以及真正返回的答案集合；高分路径乘积不是校准真概率，剪掉的必要支路不能由后续BFS补回。完整计划蒸馏与greedy局部选择可有很不同的深度质量/时间，不能把最快变体和最高F1拼为同质量加速；命中一真也不代表全答案precision/recall。全部图/文本embedding、teacher造数、LoRA或边模型训练、query向量、遍历/驻留与图更新及独立答案核验均计费，LLM-free不等无外API、免费或事实完整。图、链接、深度或净质量失配时，保较宽显式遍历、已核完整关系计划、原文/可信KG回读与Unknown，不由单call、JSON合法或所有边在图中批准无幻觉、现实真值和通用毫秒SLO。<!-- source-family:SF-2025-ARXIV-2511-19648 -->

图推理的输出深度还可以由关系激活历史选择，而不是只让语言模型事先给一个hop数：先在给定子图传播到预算T，累计query相关的relation mask，再据此选择H层的实体分数，给高分候选各取一条路径，序列化成固定示例交语言reader。[RFKG-CoT的受限分支](https://arxiv.org/html/2512.15219v1)先算了T层才选H，因此H较小不等前面的GNN计算已经省掉；一条高均分path也不证明满足自然语言的全部关系或KG本身完整。Graph/实体ID/方向、relation编码与训练标签、T/H选择和候选路径/示例格式须一起保存，answerable子人口的分数不能代全test。图训练、候选/路径枚举、示例prefill与最终支持核验均付费，更多示例或路径还可退步；缺边、实体链接或净质量费用不合时，保原三元组、较宽显式检索与Unknown，不由可读path、命中答案或自适应depth批准真实因果解释与通用低延迟。
<!-- source-family:SF-2025-ARXIV-2512-15219 -->

结构还可以只改变检索key，而让被交付的value保持原passage：先缓存带来源的局部关系tuple，再把共享bridge的多条关系组成候选hyperedge，用key侧扩散和权重提出passage顺序。这里共享顶点和extractor confidence都不证明真实多跳推理，原文仍拥有证据；应固定tuple、候选passage、reader与返回预算再比较pairwise和高阶key。[受限对照](https://arxiv.org/html/2606.07218v1)中，支持覆盖增加也可能没有答案收益，dense-aware ranker的改进又不能全归高阶结构proxy；它不是全库召回或部署吞吐证明。抽取、cache更新、controller训练和reader均付费，关系漏错、密集key挤掉有用原文或域移时保原passage、lexical/dense或已验简单融合，不让hyperedge存在替claim签字。<!-- source-family:SF-2026-ARXIV-2606-07218 -->

#### 连续媒体必须回到原始时间窗口验收

文字图中的一个节点可以被直接序列化；音视频里的节点通常只是原始连续信号的索引键。Caption、字幕和共享实体有助于找到窗口，却可能丢掉语气、动作次序或第几次发生的条件。因此检索阶段要保留原始时间坐标，回答阶段再核对实际播放的窗口与覆盖范围；少送最终片段，并不意味着前面没有扫描完整媒体。

长视频的检索单位还要保留clip身份与顺序：可先以视觉和字幕抽取的共享实体连图，按query关键词取回候选，再用yes/no或计数子问题筛片并聚合给最终模型。[Vgent的受限分支](https://arxiv.org/html/2510.14032v1#S3)减少了独立clip检索的上下文断裂，但共享实体边不是时间或因果关系，文本描述也丢失画面细节；相同LVLM构图和验证可能稳定地产生同一错误。应保原clip/时间位置、字幕来源、实体合并与筛除记录，分别验召回、子问和最终回答；构图、转录、多次验证与生成全计费。错实体、漏片或跨片顺序不可信时回原视频与较宽clip/普通检索，不让结构化“验证通过”取代观测证据或完整成本比较。

<!-- source-family:SF-2025-ARXIV-2510-14032 -->

即使找到了相关场景，最终 reader 的帧预算也不该默认被一个最高分场景占满。可用每个帧组中最匹配的场景描述给帧组打分，按组间分差保留一组或多组，再用剩余预算从原视频窗口前后补帧，把扩展帧组及问题交给 reader。[SLFG 的有限比较](https://arxiv.org/html/2508.03009v1#S3)改变的是场景命中后的预算分配，不是把场景描述当视觉证据。单片多问的扫描与制备能摊销，单问仍可能要付全片抽帧、描述和切场景的开销；最终 32/64 帧不表示前面只处理了这些帧。相对直接取 Top-N 的小幅改进和局部感知反退都应保留；定位不可靠时回到较宽原始窗口，不让较短输入批准答案正确。<!-- source-family:SF-2025-ARXIV-2508-03009 -->

对原声里的音色、语气或非语音事件，检索也可不先生成整份transcript：让同一冻结audio reader对短waveform窗口回答“这段是否有助于当前问题”，只读首个yes/no概率作排序，再选互不重叠的片段、恢复原时间顺序交给reader回答。[ReListen的受限分支](https://arxiv.org/html/2611.04480v1)用20秒窗/10秒hop扫描，再给三个窗口组成的60秒证据；它改变的是由谁、按什么信息选择reader所听内容，不把声学cue强行压成文字。问题、原录音时间、窗口/score与最终crop身份须一起保留，partial evidence hit不等全部支持或答案正确。

这并没有只处理一分钟音频：每个问题仍扫描全录音，省的是最后一次回答的上下文，扫描/音频编码、选窗与再次回答都付费。内容题中transcript仍可更强，分散在全录音的证据需要扩预算，较粗事件区间也会输高IoU边界；第k次出现还要求保前面所有事件，不能用最高相关片段替计数，论文相应扩展另用了监督检测/校准。应分别验检索、声音与内容题、局部/全局问题和完整单问/多问摊销；短录音或大量共享问答时，直接全听、预转录/普通检索仍可能更省。声学支持、边界或净费用不合时，保原声回读、较宽窗口/完整录音及专用检测器，不由training-free或较少最终输入签发任意长录音理解与服务SLO。<!-- source-family:SF-2026-ARXIV-2611-04480 -->

#### 结构的编码读口与逐跳 Binding 各有消费者

图既可作为显式边返回，也可变成 soft prompt 或输入特征，但后两种方式依赖能够接收 embedding 的模型接口。即使接口可用，后续多跳查询仍需保存每步变量绑定，而不是将一个相似向量当成执行过的关系谓词。以下先区分结构如何进入模型，再比较在固定候选池、时间条件与高连接邻域下怎样展开路径。

图的结构表示也应按接收者能力交接，而不把同一个hidden向量送给任意模型。一个受限KG路径先按query提取邻域，用GNN与投影形成softprompt，交给能够接收输入embedding的小selector读出entity/relation，再把自然语言载荷交给黑盒answer model决定回答或继续检索。前一层拥有结构适配接口，后一层仍只读文本；softprompt本身不补出图中缺边，也不把selector选中的关系变成事实。[GraSP的有限对照](https://arxiv.org/html/2604.12503v1)支持这种分责，但严重稀疏/噪声与较长hop仍失败，部分任务弱于基线，缺边随机删边实验不覆盖所有真实缺失模式。效率表若只在所有方法共同成功的交集计数，也不能给全部请求签发净加速；GNN/FFN训练、全部小/大模型调用、图查询与索引维护都计费。embedding接口不可得、图支持不足或完整费用失配时，保留原triplet/文本/hybrid检索与独立support检查，不把小模型桥接当作任意closed API原生读取图向量的保证。<!-- source-family:SF-2026-ARXIV-2604-12503 -->

图结构也可以先生成输入特征的调制条件，而不总把GNN输出追加成softprompt：在局部邻域编码关系描述与拓扑，从条件向量分别产生逐特征缩放与偏置，再作用于语言模型原输入embedding。[SCT的有限对照](https://arxiv.org/html/2510.08966v1)把“提供额外位置”改成“改变已有位置的读取表示”，因此需要可控制embedding的消费者，不能移植为黑盒文字API参数，也不让相似关系或graph邻域成为事实。关系描述、encoder/GNN、邻域选择、调制与语言适配须共同版本化；更多邻居并非单调更好，有限prefix对照也未控制全部预训练与容量。原稿邻域用head/tail还是仅head、GNN是否冻结及预训练打分器存在差额，本处不拼完整可执行配方。描述生成/编码、图预训练、语言适配、候选查找与独立答案回归均计费，局部知识补全收益不签全实体排名或任意域泛化；结构、输入权限或净质量失配时，保原triplet/文字、已验softprompt与独立support核验，不由特征调制批准真实关系。

<!-- source-family:SF-2025-ARXIV-2510-08966 -->

多跳查询还可把这种中间表示限制在本次已检索的候选池内：将问题拆成带 latent variable 的有序 triple，用 head/tail 类型兼容与角色分开的语义相似共同重排，当前回答暂存为 binding，下一 hop 替换变量再选择证据。这能减少实体混淆，却不把类型匹配变成关系证明；错误抽取或早期绑定仍会沿后续步骤传播，固定池也不能找回最初漏掉的文档。[有限 QA 对照](https://arxiv.org/html/2603.09341v1)中的类型细化有反退，主表与部分消融数字不在已解释的同一协议下，不据此宣布统一增益或端到端低延迟。Triple/类型生成、逐 hop 回答与重排都付费，binding 应保留原证据与可撤销身份，而非取得事实 authority；池召回、类型或绑定不足时，回退原文/hybrid 检索、重新取证或保留 Unknown，由独立答案核验接手，不让顺序执行自证整条结论。<!-- source-family:SF-2026-ARXIV-2603-09341 -->

若问题含“当时”或“后来”，实体绑定还需携带候选事实的时间与上下文，而不总把相似度最高的当前值当答案。持久层可以并列保留互斥属性的候选与支持，对可共存关系附上有效区间；查询端另提出时间锚点、检索局部关系并转成文字，允许多个推理路线再聚合。[EvoKG/EvoReasoner的有限对照](https://arxiv.org/html/2509.15464v1)支持这个写入与消费的分工，却不使模型抽出的区间、时间锚点或加权投票成为已执行的时间谓词与事实真值；空时间也不能自动解释为所有时间有效。原elapsed-time confidence印式在正gamma、非负混合权重下不呈所称衰减，不能按“衰减”照录成可靠更新recipe，路线权重也不是独立证据或校准概率。原文、实体/属性身份、冲突候选与时间支持、查询锚点/路线及版本须可回读，抽取/更新、索引、全部路线调用和独立事实核验均付费；局部多跳收益仍伴单跳反退，较小回答器获得额外大模型制备的KG也不是同信息预算。时间支持、冲突或费用不合时，保留原事实、显式时间过滤与并列Unknown/人工裁定，不由最新摘要或多数路线覆盖证据。

<!-- source-family:SF-2025-ARXIV-2509-15464 -->

高连接节点的读取还可把“有哪些关系”与“这些关系连到什么值”拆成两次调用，而不一开始返回整个一跳邻域：先按实体和incoming/outgoing方向取可用关系，超过阈值时仅呈关系ID/label，再由模型选择property并取对应value。[SoG的有限对照](https://arxiv.org/html/2510.08825v1)中，这多付一轮交互，却能减少无关序列化tokens；只换成Markdown也可能损准确率，不能把格式更短或更多turn独自当推理更好。已返回的关系是当前图切片，不证明图完整、问题可答或所选关系有真实支持；first-p截断还可能漏值，没有分页/排序证据时不能据此宣告穷尽。图与实体链接、方向、关系过滤/截断、示例及模型版本须共同保存，全部SPARQL读取、LLM/reasoning与索引维护/独立答案核验均计费；原严格tool schema尚有required字段差额，不按展示样例补成已可执行接口。邻域、schema或净预算失配时，保显式查询/分页、较窄已验路径、原图与Unknown，不让一次局部导航替closed-world或全答案完备签字。

<!-- source-family:SF-2025-ARXIV-2510-08825 -->

多链检索还可以把最终交付的粒度从“只读走到底的链”改成“完整链与各中间prefix共同候选”：先沿声明的实体/关系条件形成路径，再保留每一步已有来源的prefix，按原问题重排交给末端reader，使较早出现的答案或另一条件的线索不因继续扩展而消失。[受限递进检索分支](https://arxiv.org/html/2511.10240v1)改变的是候选path与证据packing，不是向持久KG写入新事实；两条分别相关的链也未必满足共同变量或全部约束。关系/实体召回、分解与路径深度、每个prefix的原边/来源、去重和末端预算须一起保存，重排无法恢复从未进入邻域的证据。首答案token的logit或不确定度只可提出补检，未经正值映射与独立校准不当可靠性概率，黑盒缺该接口时不得默称使用同一完整分支。更多prefix会重复实体和token，全部建图/检索器训练、逐链评分/剪枝/失败回收、候选枚举与最终回答/独立支持核验都计费；中间候选局部有益也可能挤掉更强证据。图支持、变量约束或净质量预算不合时，保原三元组/较宽原文、有限深度普通检索与Unknown，不由可解释路径、命中答案节点或较少末端context认证逻辑完备、事实更新和全链低延迟。

<!-- source-family:SF-2025-ARXIV-2511-10240 -->

关系问题也可以先提出共享placeholder的assertion graph，再用这份schema结构调节候选KG上的搜索，而不只按有序triple逐hop替换变量。一个受限分支将triple语义汇聚给GNN作softguidance，再分别选择较窄的匹配路径或面向多答案的覆盖搜索；结构提案、图搜索与最终回答仍是不同消费者。[STEM的有限Freebase对照](https://arxiv.org/html/2604.22282v1)已提供topicentities和queryspecific subgraph，不能把这个入口继承成任意全库发现能力。无向incident matching、重复triple检查和预测answer-count也不证明有向关系语义、全局bijection或真实答案完整；schema错/图缺边可同时污染两条路径。Assertion生成、GNN/语言模块训练、各分支调用和图查询均付费，原文调用计数与部分错误矩阵分母未闭合，不照录完整recipe、因果错误率或普遍低延迟。结构、实体支持或预算不可信时保留原triple/text检索、较保守搜索与独立事实/答案检查，不让可画出的解释图替evidence签发truth或faithfulness。<!-- source-family:SF-2026-ARXIV-2604-22282 -->

当问题要求多个关系同时成立时，还可以把 query graph 拆成路径，先以标签与 learned dominance 表示筛候选，再检查路径能否组装为无冲突子图，而不只把相似的段落交给 reader。这分开了便宜过滤、实体 binding 与完整结构核对；learned embedding 的支配关系本身不是图包含或事实真值。[受限结构检索分支](https://arxiv.org/html/2604.22843v1)的 dominance loss 符号与所需不等式方向未闭合，不能照录剪枝 soundness 或 exact-retrieval 保证。Query/graph 抽取和节点归一仍可能改错条件，无匹配时的1-hop fallback只作松弛候选，不能继承原条件均已满足。图制备、GNN/路径索引、组合搜索与回读全计费，合成图派生题和省略的强证据联合 baseline 限制归因；支持或成本不足时，保留原文/hybrid、显式约束检查与 Unknown，不由结构匹配代签答案。<!-- source-family:SF-2026-ARXIV-2604-22843 -->

#### 训练支持路径时，答案节点命中不等于关系证明

关系约束还应进入retriever的监督标签，而不只在推理后检查：连接seed与已知答案的最短路可能绕过题目要求的中间对象，多条同长路径也不都构成支持。若能取得与问题对应的逻辑query，可在固定KG快照执行SELECT取得答案、用CONSTRUCT枚举实现该query的支持边，再分别训练/评价边召回与最终回答；[受限合成KGQA对照](https://arxiv.org/html/2511.04473v1#S6)表明这种目标可优于用最短路近似监督。这个支持集合只相对给定query与图：执行成功不证明query忠实于自然语言，生成的实体/关系和改写仍须核验；某些shortcut或逆关系本来可提供等义证明，也不能把未落入单一标注图的路径一概判错。应区分一份生成witness、全部query匹配与实际可见候选图，并在图更新后重算；用gold补回被裁边、再加同metapath干扰形成的候选，是带答案构造的评价工作点，不是无oracle的全库检索。按拓扑或relation留出也不保证隔离所有实体/语言模板，固定reader和其双次通过筛选还会限定问题人口。Query生成/验证、全图枚举、裁图与重标、retriever训练及reader/独立支持回归全计费，有限三次训练的收益仍有precision反退；标注、图覆盖或净质量不可信时，保原路径/较宽证据和独立答案核验，不由命中答案节点、更多gold边或新benchmark批准事实完备、全域泛化与净速。

<!-- source-family:SF-2025-ARXIV-2511-04473 -->

结构key也可服务于建模示例的检索，而不把所有关系展开成证据图：先将自然语言问题映射到预定义constraint类型集合，以集合重叠选择含正确模型的示例；修复时还可先按错误文字取shortlist，再按constraint profile重排错误—修正路径。[ConstraintLLM的受限分支](https://arxiv.org/html/2510.05774v1#S2)改变的是类比检索key，不让AllDifferent等类型出现就证明变量绑定、数量、系数或原意均相同，空集合与抽取漏项也须明示。Solver验证译出模型与有限tests，不独占自然语言忠实或未见输入正确性；用来选搜索分支的tests又不能兼任独立验收。Ontology/抽取、制库/训练、全部候选与solver/修复调用均付费，局部rerank时间不代表这些费用消失；profile、语义或测试义务失配时，保原问题、文字/hybrid示例和人工建模/独立检查，不由结构相似或更高通过数批准通用可靠排程。

<!-- source-family:SF-2025-ARXIV-2510-05774 -->

### Ingestion 与 Query-time Workspace 是两条条件分支

预先解析、切分并构建向量或图索引，在语料稳定、查询复用率高时是合理旧路径：一次 ingestion 成本可以被许多查询摊薄，索引版本也容易统一审计。但在一次性 corpus、模式未知或更新快于索引发布时，预构建结构可能先支付大量无用成本，甚至在 query 到来前就冻结了错误的关系假设。

另一条路径是在查询时创建隔离的 document/value workspace。Retriever 直接读取原文，把中间选择、集合运算与派生值写入只属于本次 run 的工作区，再由 reader 消费已通过授权和 evidence gate 的结果。Workspace 只拥有查询期计算状态，不能改写 corpus truth、绕过 ACL，或把临时派生值升格为长期事实。若重复查询增加，可把经过验证的热点表示或少量模式发现结果提升为 limited-ingestion artifact，但必须绑定 corpus revision、builder 与失效条件。

这种分支省去前置图构建，却把扫描、工具调用和中间状态管理移到 query critical path；大 corpus、高并发或严格尾延迟下可能比成熟索引更贵。权限、workspace 隔离、派生值污染或扫描预算无法闭合时，应回退已版本化的 lexical/vector index；稳定高复用语料继续优先 offline ingestion。exact-v1 的六个 corpus 结果只支持这种条件分支，不证明“零 ingestion”普遍优于索引，也不覆盖生产并发、频繁查询或多租户隔离。

<!-- source-family:SF-2026-ARXIV-2607-25135 -->

证据已经保留，也可能因为缺少操作而无法在在线预算内读取：例如图像中有文字，但既有接口只能逐帧找，增加top-k不一定补上OCR或跨时间合并。一条[受限能力扩展分支](https://arxiv.org/html/2610.33487v1#S3.SS4)让原观察与初始字段保持分层，由预算更宽的离线coding路径读取执行/探索trace，产出可复用builder重处理原观察、生成派生字段与索引，再把配套query tools和使用skill注册给原executor。这里共同升级表示与可调用操作，而不只换retrieval分数或扩大在线推理budget。

新字段的source frame/time/pose、builder及tool/skill版本须一起维护；读取原evidence不使提取文字、事件或几何自动正确，下载模型与执行代码也不继承线上访问权限。评估应冻结executor与线上budget，把已见query/探索memory和未参与构建的episode另列，并检查何时需要重新builder或卸载扩展；不用参考答案不等没有见过任务问题。原观测存储/预处理、离线探索/模型准备/调试、每次builder、挂载接口及全部线上调用与独立证据回归全付费，少online calls不代表全生命周期便宜。源权限、派生正确性或净支持失配时保原registeredtools、可信索引/原图回读和Unknown，不由可扩展harness、固定callcap或局部机器人问答批准自动安全部署与所有未来问题可答。<!-- source-family:SF-2026-ARXIV-2610-33487 -->

### Persistent Corpus Structure 把在线搜索变成有限预算导航

每次查询临时重建工作区，会把大量预算花在重复组织同一语料；持久的多视图 corpus map 则让 Agent 在共享结构上逐步导航。真正的评价单位应是证据从可达、被发现、被打开到决定性片段被实现的阶段性概率，而不是“系统可访问完整语料”。持久结构会增加预处理、更新一致性和权限维护成本，但能把在线预算留给证据验证。
<!-- source-family: arxiv:2608.24764v1; semantic-body-binding: persistent-corpus-navigation-evidence-realization -->

持久索引还可面向静态空间观察：离线把预测对象框/语义关系与camera views分层，query筛候选，reasoner读取已探索拼图与新候选，维护对象池并在有限深度后回退global views。[VoG的受限分支](https://arxiv.org/html/2512.09215v1#S3)改变的是外部空间索引到视觉consumer的读口，不是机器人新观察、真实scene state或内部推理忠实性。应保存pointcloud/camera、预测框、可见性/邻接、view选择与对象池身份，评价GT框不得回流成在线构图权限。给定ScanNet资料、16views和最多D+2调用限制适用支持；候选池或更多views仍可反退，按八GPU吞吐折算与每GPU时间也不等单请求延迟。全部检测/构图、图驻留、每轮视觉token与history、强制回退和独立3D grounding回归计费；对称对象、图缺失或预算失配时，保原图像/较宽views、普通空间检索与Unknown，不让可画出的图或自报reasoning批准真实物理状态和行动安全。<!-- source-family:SF-2025-ARXIV-2512-09215 -->

检索结果也可物化为本次任务的可重探工作区，而不只返回即用片段：search将有限候选导入外置集合，后续shell和范围read只探索当前已导入的原文，新的search再追加；preview不是完整集合，集合也不等模型已经看见。索引期目录/行号可降低子文档定位成本，但原正文仍保留，未导入不表示语料不存在证据。这把检索边界与context容量分开，也新增集合增长、文件/索引版本与预处理费用。[有限封闭语料的对照](https://arxiv.org/html/2606.06880v1)未完全隔离prefilter、workspace与TOC，低API费还可能来自超时少调用；应同时验召回、实际读取、最终支持和完整停止成本，失败时回原文检索/受预算局部搜索，不把工作区边界当ACL或无遗漏保证。<!-- source-family:SF-2026-ARXIV-2606-06880 -->

语料结构的名义开销还须和Agent真正采用的访问路径分开。可冻结page正文，只改变目录、摘要和检索入口，再分别比较受协议限制、自由自路由与强制预载目录三种条件；[一项受限wiki对照](https://arxiv.org/html/2607.04576v1#S4)中，自路由模型本来就会绕过大索引，因而不能把避免该索引的标称费用当作部署中已经省下的支出。其他费用差异仍可能来自所开页面、工具轮次或cache状态，需要实际read遥测和完整账单，引用页面较少不等读取更少，较短访问也不等质量无损。[当前质量说明](https://arxiv.org/html/2607.04576v2#S5.SS5)明确评委可靠性门槛未过，强制预载与较严质量切片亦未闭，不能由复合均值支持所有访问条件的非劣。摘要/目录维护、检索、cache写读与全部回答和独立判分均计费；广召回、证据完整性或总成本收益不合适时，完整目录、原文导航与较宽工作区仍应保留。 <!-- source-family:SF-2026-ARXIV-2607-04576 -->

持久语料结构的设计还可以与工具和使用说明一起优化：冻结语料与搜索模型，让提案者读取开发query的执行轨迹与reward，同时修改预计算artifact、可执行操作和调用说明，再冻结候选交独立query检验。这样改变的不只prompt，而是哪些工作提前完成、哪些交给工具、哪些仍由Agent判断。[SearchWeaver的受限对照](https://arxiv.org/html/2610.29250v1)中，联合接口在平均上有益，但部分子域prompt-only更好，联删多个组件也不隔离单项因果；工具耗时不含模型推理和离线优化。全部候选/准备、调用、更新与独立支持核验均付费；语料变动、gold泄漏或净收益不稳时，保留原文路径、固定检索/人工接口并重做持出验证，不由一次开发高分授长期freshness、事实或工具权限。<!-- source-family:SF-2026-ARXIV-2610-29250 -->

## Retrieval 的基本度量

Retrieval metric 必须与 Agent 实际 query distribution 对齐。面向自然问题训练的 dense retriever，未必适合 deep-research Agent 生成的短 entity、keyword 或逐步 subquery；更强 encoder 在接口分布错位时也可能输给 lexical baseline。评估应联合版本化 query generator、corpus/index、retriever/reranker、packing policy 与 context use，并分开报告 source recall、duplicate evidence、search/tool cost 和 final outcome。

对于 query `q`，候选集合 `D`，relevance score：

```text
top_k(q) = arg top-k_d score(q, d)
```

先用词面找 T-42。若分词保留完整工单号，这个稀有词能把许多措辞相似的其他工单排到后面。但一份长日志反复打印同一编号，值得让它压过处置说明吗？固定语料统计，只比较这个词对排序的贡献。记 `tf` 为它在文档中出现的次数，`L`、`L_avg` 为文档长度和库内平均长度。[BM25 作者综述 §3.4，式 (3.15)](https://www.staff.city.ac.uk/~sbrp622/papers/foundations_bm25_review.pdf)中，略去该词共同的正权重，剩下的词频因子为：

```text
tf / (tf + K),   K = k₁ × (1 − b + b × L/L_avg)
```

取 `k₁=1`、`b=0.5`。在平均长度的文档里，编号出现 1、2、3 次，贡献依次为 1/2、2/3、3/4，第二次多得 1/6，第三次只多得 1/12。固定出现两次，文长若是平均值的三倍，`K` 变为 2，贡献降回 1/2。前一个参数调节词频饱和，后一个控制长度修正；设 `b=0` 就不再因文长而降分。

换成“最多等多久”，原文只写“请求超时”，若分词后没有共同词项，也没做扩词，调这两个参数都找不回这层语义。此时可并行用[双塔表示](#检索表示决定可表达的匹配而不只是索引速度)召回改写，再与保留精确编号的词法结果融合；增加一次编码和融合，是否值得要分别看两类查询的召回。

Embedding 系统常用 cosine similarity：

```text
cos(q, d) = (q · d) / (||q|| ||d||)
```

高维空间还会让 cosine/距离的对比度收缩：nearest 与 typical neighbor 的 margin 变小后，微小数值误差、hubness 或索引近似都可能重排 top-k。Vector dimension 因而不是“越大表示越强”的孤立参数；evaluation 要同时保存 score distribution、neighbor margin、stability under perturbation 与下游 evidence use，index owner 再据此选择降维、hybrid lexical signal 或拒绝低对比 query。

这些诊断用额外 calibration 与可能的表示损失换可预测检索；它们不能从 synthetic concentration 直接推出某个生产 embedding 已失效。低维、margin 充足或 lexical exact-match 主导时，普通 top-k 仍成立。`arXiv:2606.28330v1` 的 PDF §II–§V 只支持其 concentration analysis、synthetic 与 simplified RAG experiments，§VI–§VII 明确没有生产 embedding validation。

<!-- source-family:SF-2026-ARXIV-2606-28330 -->

单个margin还可扩展为带采样身份的空间signature：在归一化embeddings上分别计算密度、维度、各向同性、聚类与拓扑等descriptor，再以固定归一/投影比较多个空间。[UTS的受限分支](https://arxiv.org/html/2511.22150v1)让这些测量进入性能或检索曝光预测，却没有把geometry变成充分的质量证书。每项descriptor可消费不同数量样本，三次采样不等三套独立模型；训练fold内的normalize/PCA与全局展示也不能混用。其held-out单位是dataset而非新model，曝光标签又只取既定query集top100出现频数最高和最低各一百文档，因此约.77分类不是全库召回、真实相关性或公平性，更不是免query评价。全部query检索、重嵌入、重复抽样、近邻/拓扑计算与预测训练均计费；signature与真实任务不一致、新模型或语料漂移时，保直接held-out检索/答案评价、原完整表示和lexical/hybrid，不由几何聚类或局部相关批准未知模型选型及线上覆盖。

<!-- source-family:SF-2025-ARXIV-2511-22150 -->

对冻结LLM的sentence readout，也可从其unembedding矩阵而非任务样本协方差选择投影：保留中段右奇异子空间，去掉两端谱方向，再在所保留坐标中建向量索引。正交基只保证压缩坐标与“已经投影后”的向量保持相同距离，不恢复原向量被删除的信息，也不证明被删方向都无语义。高频token代理与logit变化提供诊断，有限模型/提示/检索子集支持局部选择，不能把启发式代理最优候选叫理论上界，或把谱相关当唯一因果。投影、谱窗口、encoder与索引须共同版本化，SVD、重嵌入、重建索引及真实召回/答案验证均付费；任务、prompt或模型改变后不稳时保完整向量、独立校准投影或lexical/hybrid，不由更少维度和理论算术量批准语义无损或线上提速。<!-- source-family:SF-2026-ARXIV-2606-07502 -->

相似不等于有用或真实。Evaluation 至少区分：

- recall@k：需要的 evidence 是否被召回；
- precision/context relevance：注入内容有多少相关；
- ranking quality；
- citation correctness；
- answer faithfulness 与 task success；
- latency、token 和 storage cost。

最终答案错可能来自 retrieval miss，也可能是正确 evidence 被生成器忽略。必须逐层归因。

即使检索指标稳定，也要确认排序是否真的响应了**相关性条件的变化**。如果查询主题不变，但用户把“某主题的文章”收紧为“该主题中有某类证据的文章”，只报两次总体分数，会混掉该降序的文档和仍需留住的文档。[FollowIR 的配对评估](https://arxiv.org/html/2403.15246v1#S3)固定查询，对同一批已标注文档比较原条件和收紧后的排名：原来相关而现在不合格的应下降，仍相关的应尽量留在前面，两组分开汇报。这个对照能发现模型把限制文字当检索词，却没按它改变相关性；不能代表整个语料的召回，也不覆盖放宽条件或未标注文档。在相关性不会随指令改变的接口上，普通召回和排序指标已够；对硬性要求，仍由独立的过滤或证据校验负责，不把排位变化当成正确答案或后端合规证书。<!-- source-family:SF-2024-ARXIV-2403-15246 -->

回答与引用评价还要声明“什么可以被引用”：title、abstract 和结构标记可以帮助定位，却未必属于当前 gold 协议的合格证据；应同时保存可见视图、原始 locator 与 citation eligibility，避免把更易引用的 scaffolding 或排除规则变化误判为证据利用改善。不可答问题还应与可答问题分开报告拒答：检索 miss 造成的过拒可能恰好命中一部分 Unanswerable 标签，使总分掩盖证据不足。多事实任务区分任一支持与全部必要支持；只有 gold 完备且每事实都必要时，all-required coverage 才构成对应 faithful completion 上界。[受限 EBG 对照](https://arxiv.org/html/2610.26951v1)还要求区分 long context 与 RAG 的 candidate pool、预算和支持权限；oracle 含金标文章的长输入不认证开放检索被普遍替代。更多标注、逐层核查、索引重建和长输入均付费；资格或覆盖不清时回读原文、保留 Unknown 及已验 hybrid/受限长 context，不由答案分或 line 命中自签 grounded truth。<!-- source-family:SF-2026-ARXIV-2610-26951 -->

这些是 RAG 的局部 failure taxonomy；第 66 章负责把 model、prompt、index、retriever、dataset、scorer 与 execution trace 绑定成可比较的 Evaluation Run。

<!-- june29-owner:AGENT-RAG:start -->
### 度量选择先诊断几何，再验收任务收益

Cosine 归一化长度，适合按该目标训练且几何较均匀的表示；当少数坐标承载过多方差时，角度可能主要反映共同方向，而非任务需要区分的语义。可以先测方差集中程度，再在同一 encoder、数据与评价协议下比较 cosine、rank 或 L1 类度量。这里改变的是检索比较规则，不是获得新的事实来源；候选度量仍需经过真实 query/corpus 的质量与索引成本验证，并写入 index identity。

这一诊断有计算与校准成本，而且坐标级集中度依赖基底，离线相似度收益不自动迁移为 ANN 或在线 RAG 收益。19 个 encoder、19 个 parameter-free metric 与七个静态数据集的对照支持条件化选择，不证明 0.01 的分组阈值是通用上线门槛；去主方向也同时删去其他信息，不能当作干净的因果干预。未覆盖 learned metric 或在线 corpus 漂移。收益不稳时保留已校准的 cosine/hybrid；后文 logical/physical plan 则负责把这种选择纳入可提交的检索配置，而非宣称跨 operator 联合最优。
<!-- source-family:SF-2026-ARXIV-2606-29571 -->
<!-- june29-owner:AGENT-RAG:end -->

检索分数还可以通过候选人口校正，而不改encoder或逐向量几何：对query–target相似矩阵取正的温度核，交替缩放行列，使声明的边际趋于均匀，再把所得target侧偏移用于排序。行偏移对同一query的候选次序抵消，列偏移则会压低对许多query都高分的hub。这里均匀的是归一化目标，不是现实中文档相关率或公平性；若在线query尚不可得，以历史query bank估offset与直接看完整test query是不同信息权限。

[SN/DBSN的受限跨模态对照](https://arxiv.org/html/2508.02538v1)进一步在目标侧拼入训练target bank，再估用于真实target的偏移；这可能缓解某些bank失配，不保证必缩小任何query–target分布距离。原证明从三角不等式推出严格缩差不成立，原query与target已经相同时，加远处bank就可使距离增大；部分R@5/R@10与单SN亦反退。Bank来源/大小、encoder、温度/迭代与目标集合须共同版本化，索引更新可能改变整份offset。全部bank编码/驻留、相似矩阵与缩放刷新、检索和独立相关性回归都计费；新query人口、候选覆盖或净质量不合时，保原cosine/IS、较窄已验bank或lexical/hybrid，不由更均匀概率或低hubness批准真相关、无损和线上SLO。

<!-- source-family:SF-2025-ARXIV-2508-02538 -->

另一种改变检索几何的办法是在encoder之后处理共同mean，而不重新训练表示：直接减去背景语料的估计均值再归一，与仅删除该均值方向上的投影再归一，是两个不同算子。[受限的renormalization对照](https://arxiv.org/html/2511.11041v1#S2)中，后者对估计mean的非零幅度缩放不变，前者仍受减去位移的大小影响；这说明一种估计敏感性，不说明共同方向必无任务信息。方向误差、signal近正交与小误差条件仍重要，投影也可能比直接减均值带来更大角误差；mean或剩余向量为零时不能照用归一式。

背景语料/语言/encoder、mean与估计方式、query/corpus两侧的变换及normalize必须作为同一索引表示版本保存。英文背景mean不自动适配全部语言，模型平均改善也不能抹单任务反退；应在独立目标query与原候选人口上同时验排名、长尾召回与后续证据使用，而不由各向同性或一个显著性汇总直接批准切换。背景编码、两侧后处理、库向量回填/索引重建与全部任务回归均付费，training-free不等迁移免费；估计方向、退化或净收益失配时保原embedding/cosine、较窄校准或双索引/hybrid，不让一种去mean操作获得语义无损、普遍检索增益与线上SLO保证。
<!-- source-family:SF-2025-ARXIV-2511-11041 -->

度量还要分清 query 与 document 的幅度，以及训练与推理两种角色。对固定非零 query，乘一个正 norm 只缩放其全部 dot-product scores，不改变当次候选排名；document norm 则逐候选变化，可以改写排名。可是在 InfoNCE 训练中，query norm 仍会改变 softmax 的有效温度与梯度，因此“推理排序不变”不能推出“训练时可以任意归一”。分别保留或移除两侧 norm 的匹配对照，才可判断当前 encoder 的幅度是否适合目标任务；这不是由任务名字自动选择 dot 或 cosine。<!-- source-family:SF-2026-ARXIV-2602-09229 -->

[幅度分责的受限研究](https://arxiv.org/html/2602.09229v1)在同训练人口下观察到 scratch 与 fine-tuning 的不同趋势，部分检索项保留幅度仍退步；dot 对称也不意味着幅度必然无用。它不提供通用 symmetry 规律或安全默认 norm gate，学习门控还新增训练与校准成本。encoder、两侧 normalization、训练温度、索引向量和评分规则应一起版本化；表示迁移、排名或 held-out 质量不稳时，保留已验证的 cosine/dot 与 hybrid，不能只凭 score scale 或一组聚合指标批准全索引重建。

固定encoder与cosine后，也不应由高维unit向量直接指定所有query的分数分布：同一query对一份语料的scores可偏斜，不同topic混合又会改变人口。可以把shifted gamma或其mixture作为经验拟合候选，而非更换相关性真值；[受限的分布研究](https://arxiv.org/html/2510.05309v1#S3)只检验少量query/corpus，不能把component叫真实topic或把均值方向的投影结论套到任意query。有限区间支持、截断归一、初始化与局部solver须和encoder/query/corpus共同验收，图形贴合不授校准tail概率或稀有错误率。全量embedding、选人口、拟合/模型数搜索和独立检索回归均付费，warmstart少迭代不等请求更快；尾部、支持或真实召回失配时，保经验分位、较简单分布与原cosine/hybrid，不由一个漂亮density批准阈值或索引迁移。

<!-- source-family:SF-2025-ARXIV-2510-05309 -->

## 检索表示决定可表达的匹配，而不只是索引速度

先从双塔检索的最小接口出发：query 编码为 q=f(x)，文档离线编码为 v=g(d)，以点积或归一化后的 cosine 提出候选。文档向量可跨 query 复用，是因为它不读取当前 query；若把当前候选或用户状态也送入文档 encoder，这个可复用条件就改变了。假设两向量都已归一化，q=(1,0)，两篇文档为 v₁=(0.8,0.6)、v₂=(0,1)，相似度分别是 0.8 与 0；这只解释为何先取 d₁，不证明它的内容真实、满足时间条件或足够回答。

对比训练让已标相关文档相对候选负例靠前。以单个正例的简化目标为例，L=-log[exp(s₊/τ)/Σⱼ exp(sⱼ/τ)]，求和包含正例与当前负例，τ>0 控制分差的尺度。将两者的 s/τ 分别设为 1 和 0，正例概率约为 0.731，loss 约为 0.313；提高正例分数或降低负例分数都能减小损失。因此真正相关的文档若被误放进负例，目标也会主动把它推远；扩大负例池并不自动提高证据召回。训练配对、query/document 输入协议与索引 revision 因而属于同一份表示身份。

例如 [DPR §3.2 的批内负例](https://aclanthology.org/2020.emnlp-main.550.pdf)复用同批其他问题的正例文档，省去逐题另做负例编码。若两个问题只是“请求超时”和“最多等多久”两种问法，另一题的正例可能同样适用。此时把它当负例，恰好会惩罚本来希望检索器学会的匹配。

单向量、token 多向量和生成式中间文本分别改变信息被压缩、匹配和计算的位置。下面保留它们的共存边界：先看表示监督由谁提供，再看消费者条件与编码容量，最后回到多向量匹配的数据移动；任何训练分数都还要交给真实召回和原文支持验收。

把一段内容压成单一向量很便于建立 ANN 索引，却会把多个局部语义关系折叠为一个相似度。token 级多向量匹配扩大了可表达的相关性类别，但代价是向量数量、候选生成、精排和跨设备数据移动同时上升。因而“召回质量更高”不能脱离表示与执行成本单独讨论：表示层先决定哪些证据关系能够被区分，系统层再决定这些关系能否在延迟和内存预算内被实现。

假设第二段只写“它必须先获批”，第一段才说明“它”是退款。独立编码第二段会丢指代，整篇只留一个向量又可能淹没局部条件。[多前缀嵌入](https://arxiv.org/html/2606.23642v1#S3)在段间插入 EOS，一次因果前向读出各边界的前缀向量，查询取其中最高相似度作为文档分。若三段得分是 0.2、0.8、0.6，文档得 0.8；命中第二个边界只能把核查引向前两段，不能证明条件单独来自第二段。比整篇一向量多存了两份，也没有让第一段看见后文。

作者在 MLDR-en 上微调 Qwen3-Embedding-0.6B，一种训练方案固定块长，另一种随机改变边界以减少对单一粒度的依赖。按表 2 的 nDCG@10，固定 64 在 MLDR-en 更好，随机长度在 BrowseComp-Plus 更好；还有 LongEmbed 各子任务的差异。选择粒度应连同目标语料和索引预算复测，不能由一种英语模型推到所有检索器。<!-- body-source:SF-2026-ARXIV-2606-23642 -->
<!-- source-family: arxiv:2608.21494v1; semantic-body-binding: multivector-retrieval-expressivity-cost -->

### 表示目标可以来自生成，但生成文本不成为检索事实

输入相似、答案用途相似和文档支持同一结论是三种不同关系。生成辅助目标可把“可能怎样回答”带入表示学习，但需区分离线生成 teacher、线上自产文本和 reader 反馈：它们分别改变数据资产、每次查询成本与训练消费者。以下分支分别检查这条输入可见性，保留每种方法实际读取了什么，而不因都有 rationale 或重建目标就视为同一算法。

输入的语义相近，并不总意味着它们需要相同答案；在线先生成假想答案再编码可以缩小这条差异，却使每次查询支付完整生成。另一个[训练侧分支](https://arxiv.org/html/2603.10913v1#S3)把固定LLM对无标签query自产的响应留在离线阶段，以外部encoder对响应的表示为目标，只训练新增后缀token和小投影；后缀状态还经第二次冻结LLM前向重建该响应，以保留局部可解码性。上线则把query或文档指令与后缀一起前向，直接产出潜在响应的检索向量，不先逐token生成答案。这改变的是表示目标，不能让模型想象变成原文事实；response generator、teacher encoder、指令、后缀/投影revision与索引必须共同保存，原始文档和权限仍拥有证据身份。<!-- source-family:SF-2026-ARXIV-2603-10913 -->

这条分支把在线生成转成响应合成、teacher编码、后缀训练和重建索引的离线费用，一次前向仍支付完整backbone。[受限对照](https://arxiv.org/html/2603.10913v1#S4)的总体embedding均值提高，却有retrieval和summary切片退步；更强或跨family生产者也不必更兼容，只有alignment仍可检索良好而不能可靠解码。少取回有害段落不是下游安全证书，少数可读解码或答案词相关性也不证明真实推理、完整语义或可审计的来源链。生产者/语料变化、拒绝人口错配或完整费用不合算时，保留原query、lexical/hybrid、普通input-oriented embedding或显式假想文本分支，并继续独立验收召回、原文支持与安全门，而不是由新向量代替它们。<!-- source-family:SF-2026-ARXIV-2603-10913 -->

检索表示也可以让显式改写与直接编码作为同一模型的两种消费mode：联合训练各自检索目标，再对两种mode产生的query/document表示作交叉配对，使离线生成的corpus向量可以被在线直接编码的query检索。两种输入协议和索引仍须共同版本化，同模型给改写打出更大正负样本gap，不是独立真值或语义不漂移证明。[RIME的受限多模态对照](https://arxiv.org/html/2604.22280v1)显示这种混合mode可少生成在线querytokens，却仍弱于部分双侧生成配置，不能叫质量等价或零推理费用。联合训练、离线rewrite/重建索引、在线encode/search和全部质量回归均计费；模式迁移、语料更新、召回或完整费用不合格时，保留普通direct embedding、显式rewrite与lexical/hybrid路径，原始文档和独立support核验仍拥有证据权威。<!-- source-family:SF-2026-ARXIV-2604-22280 -->

昂贵的pair推理还可以不压成一份隐向量，而先物化为共享的typed factors：从历史正配对生成需求、用途与对象特征，按类型聚类/摘要并筛边，再让query和对象分别映到同一factor库。[E-CARE的受限分支](https://arxiv.org/html/2511.04087v1#S3)共享一次query embedding、用各类型小映射取factor；下游可将其文字交给原重排器，也可按共同factor检索对象。这把在线逐pair生成转成离线资产、映射训练与候选消费，不是把历史点击或模型推测变成真实意图/来源事实；未连边也不能自动当语义真负。工程上须共同保留历史数据切片、生成/聚类与筛边、factor身份、两侧adapter和下游索引版本，更新或冷启后另验支持；这是从接口推出的维护要求，不冒原实现已有完整协议。少量query factors不界定posting长度，一个factor仍可连接全库，重排也仍支付全部入选pair费用；原有限任务有质量反退，未披完整端到端摊销。图制备、全部训练/驻留/刷新、query映射与候选/独立回归都计费；factor漂移、长posting或净质量不足时，保普通direct/hybrid、显式原文与独立支持核验，不由一次embedding或较少边批准池大小无关、常识完备与服务SLO。

<!-- source-family:SF-2025-ARXIV-2511-04087 -->

共享载荷还可以以对象本身为检索unit，而不先把历史配对抽成typed factors。[一条受限item-RAG分支](https://arxiv.org/html/2511.15141v1#S3)对历史和候选中的每个item，先按描述embedding取语义邻居，再把本item与这些邻居各自的共购集合并成池；用原共购次数加邻居共购次数均值形成采样权重，将抽到的item材料交LLM总结，最后把摘要追加到该item描述供用户条件排序。语义近邻在这里扩展的是行为候选支持，不是将相似item直接当事实；对象级摘要可跨请求复用，却仍依赖行为数据切片、描述encoder、邻域/计数、采样和summary模型，不能从用户无关推得跨租户授权或永久新鲜。

这条接口可借邻居行为补稀疏item，但相似性不保证同一用途，共购频率也不是用户真实偏好。人工删去测试目标全部交互的cold-start、固定十候选中的排序与自然新对象/全库召回须分验，去语义邻居的切片还能反胜；空邻域/零权重未闭时，不补一个通用采样recipe或把摘要合理当支持充分。描述编码/索引、计数维护、全部候选扩池与采样、每item摘要制备刷新和最终排序及独立用户/原文回归都付费，少重复query摘要不证明全链净省。行为支持、时效、权限或质量预算不合时，保原描述、可信行为与简单检索/排序，并将生成摘要标为可撤销派生载荷，不由冷启均分批准偏好真值或一般推荐优势。
<!-- source-family:SF-2025-ARXIV-2511-15141 -->

显式生成也可以留在每次编码路径中，再让表示质量反过来训练文本producer：同一decoder先为输入生成rationale，对输入与生成部分的末层hidden作masked mean读出，再以query、正负配对及多份positive rollout的相似度构造policy reward。[这一受限反馈分支](https://arxiv.org/html/2510.04506v1#S3)没有独立冻结的语义critic，单轮只采一次的query/negative也不等跨更新不变的anchor；checkpoint、配对标签、生成law/长度、pooling mask与重评分时钟共同决定向量和奖励身份。可读解释不认证忠实推理，较好句向量也不保原生成能力，须分别验真实检索、语义切片与原生成回归。奖励通道还要检查减组均值后是否仍随rollout变化：对组内恒定的负例/hard项，全有效长度分支会精确抵消，截断gate引出的相对权重不能代签有效正例内的语义归因，不将未闭打印目标补成完整recipe。全部anchor与多候选生成、重编码/相似度、训练和索引迁移均付费；反馈目标、旧能力或净预算失配时，保留直接编码、已验对比训练/固定teacher与lexical/hybrid，不由更长rationale或更高平均embedding分数批准证据支持与无损生成。<!-- source-family:SF-2025-ARXIV-2510-04506 -->

生成后的表示还须区分“用什么文字教会生成”与“对比损失实际消费什么文字”。一条[受限多模态检索分支](https://arxiv.org/html/2511.16150v1#S3)让强teacher读query与gold target产生oracle rationale，只作语言监督；对比路径则让当前模型仅据query现场生成自己的rationale，直到专用`<emb>` token，再复用KV额外前向一次读取该位置末层hidden。Candidate预填`<emb>`直接编码，不必逐项生成推理；两侧协议、teacher/配对来源、coldstart、生成law、readout和索引须共同保存。这不是相邻masked-mean/reward路线的同一消费者，也不让离散生成的梯度或印式权重自动成为完整可执行recipe。

把oracle文字直接交对比读口，会允许表示借目标信息绕过query；wrong-query/right-rationale的受限诊断支持这一shortcut，而改用self-generation只移除这份直接输入，不证明所有数据泄漏、幻觉或错误检索消失。Qwen2.5-VL-3B/MMEB对照共用coldstart，关掉测试时reasoning仍有训练侧收益，不能把全部提升归因在线思考；候选侧也生成可能更差，rationale正确也可能检索错。Teacher见gold的离线生成、完整双目标训练、每query生成/KV与额外前向、gallery编码/索引迁移和独立任务回归全部计费；缺hardware、precision、完整延迟/并发与总费用，不签净服务收益。权限、生成或召回退步时，保可信配对、直接编码与lexical/hybrid及独立原文支持核验，不用可读理由认证语义真值。
<!-- source-family:SF-2025-ARXIV-2511-16150 -->

若要让序列末状态用于检索，还可以在对比学习前显式改变它的训练消费者：以真实query–document配对为监督，先将query的EOS表示作为prefix重建document，再反向由document表示重建query，随后另用正负配对训练向量相似度。[Anchor的受限分支](https://arxiv.org/html/2509.03020v1)用两向生成目标塑形检索表示，不是在线先生成答案，也不由teacher-forced重建好证明单向量包含全部事实或部署时可读目标。此处首阶段更新完整模型、次阶段才用LoRA，配对监督、编码/解码反传与索引重建均付费；相同训练step不等相同计算预算，局部MTEB均值上升仍有任务反退。模型、EOS/pooling、配对来源、目标/温度与索引应共同保存，独立验召回、细分任务和原文支持；语料、长度或净费用失配时，保留原直接编码/普通对比训练、lexical或hybrid检索，不让生成可解码性替来源、权限和答案正确签字。
<!-- source-family:SF-2025-ARXIV-2509-03020 -->

生成损失也可以借冻结语言消费者回传给独立retriever，而不把retriever向量本身解码成文档，或在部署时持续改reader。训练时将候选文档、query和目标文本送入冻结LM，在选定heads的query读取行内，先对每个文档原有attention条件归一，再按retriever给出的文档mass重新分配、与原attention混合，让目标next-token损失穿过这份读口更新retriever。[DREAM的受限分支](https://arxiv.org/html/2606.24667v1#S3)部署时撤去LM读口，只保向量检索；冻结权重不等停止梯度或免去整LM计算，gate与temperature也有训练身份。这里合成query来自目标chunk，候选包含目标本身，选head还用已知相关chunk，因此不是无正例监督，也不由更易重建target认证真实QA证据。应保存候选/target来源、head与query行、文档边界/归一、gate/temperature和LM版本，分别验standalone召回与实际reader支持；随机或更多heads可退，不能把任意attention接入当通用反馈。合成query、head探测、冻结LM完整前向/穿过反传、retriever训练/索引重建与独立任务回归全部计费；读口、监督或净质量失配时，保可信配对对比训练、原直接编码与lexical/hybrid路径，不由低NTP或少可训练参数批准事实truth、训练免费与全域检索优势。

<!-- source-family:SF-2026-ARXIV-2606-24667 -->

从语言生成转成检索encoder，还可以同时安排训练目标与可见域的过渡，而不只更换末端pooling：先建立因果语言路径，再在配对向量训练阶段逐渐放开未来位置的读取，最终由双向上下文生产query/document表示。[受限从头训练分支](https://arxiv.org/html/2509.12892v1)将这种soft-mask过渡与对比/相似度目标相接，支持把可见域schedule、可训练参数化和实际索引分别验收，不证明全量训练普遍collapse或LoRA总更优。全可见mask本身rank为1，不意味着softmax后的attention算子rank也为1；mask的结构秩不能替代表示或优化因果。实际mask进入logits与归一的规则、索引边界和schedule须可重放，未闭印式不在此补成recipe。当前相似度提议的动态难负例也仍须保存原正负标签、候选与刷新身份，缓存score或较低相似不认证真实不相关。全部语言/向量训练、teacher筛选与翻译、负例池、两侧编码和索引重建及各任务回归均计费，小backbone的离线编码时间不签完整检索SLO；可见域、负例或迁移质量失配时，保原因果/直接双向的受控基线、可信配对和独立检索验收，不由新榜均值批准旧索引兼容或答案支持。

<!-- source-family:SF-2025-ARXIV-2509-12892 -->

对比训练的负例人口还应显式选择，而不把batch里的其它项默认当作可靠负例：可仅让mined hard negatives进入InfoNCE分母，分别比较加入in-batch或同tower候选的分支。一份[受限检索报告](https://arxiv.org/html/2511.07025v1#S6)以对应小encoder消融支持这项选择，但较高embedding相似度过滤不保证假负例已全除，局部hard-only均值较好也不证明额外负例本质有害。合成query的来源亦须与样本数和真实域内监督分开：等规模多teacher混合与更多合成样本是不同对照，较少域内标签仍可能更好；新生成之外的语料也不自动全属人工gold。应绑定正负例/过滤器、teacher与mix、目标/温度、编码器和索引版本，保留各任务反退及独立reader支持。全部合成/翻译、mining与编码、候选训练/选点和重建索引都付费；同架构checkpoint平均不增最终参数，却不免源训练与合并后回归。负例、人口或净质量预算失配时，保可信配对、已验候选分母、单一encoder与lexical/hybrid，不由新榜排名或少一类负例批准普遍最优、旧索引兼容和答案真值。<!-- source-family:SF-2025-ARXIV-2511-07025 -->

筛掉假负例解决的是标签问题，校正剩余负例被抽到的概率则是另一层。单正例的检索任务若保证正例出现、只随机采负例，就不应把两者当成同一抽样过程。[一项 sampled-softmax 纠错](https://arxiv.org/html/2507.09331v1#S3.SS3)把正例梯度单列、让重要性校正只作用于采样负例，再以停止梯度的模型错分概率为整个样本加权；该概率用同批负例估计，不是已知真值，也没有消除有限样本误差。要一起记录正负例身份、负例提议分布和实际去重/屏蔽规则，并在时间切分与同一候选集合下和均匀采样、常规校正比较：论文中 Steam 的时间切分上，改进的混采仍不及均匀负采样。这个对照支持分清采样与标签，不保证多正例目标、现有索引兼容或最终回答质量。<!-- source-family:SF-2025-ARXIV-2507-09331 -->

检索预训的正例还可跨同一文档的远段选择，但“来自同一文档”不是充分相关性标签。一个[受限cross-passage分支](https://arxiv.org/html/2610.40122v1#S2)先由冻结E5/TFIDF/RRF筛on-topic anchor与相关远sibling，再用curated pairs做InfoNCE；随机同文配对可输基线，因此数据分组、筛选器与正负例身份必须随目标保存。重decoder的masked-content预测和self-distillation是另外的复合目标，去cross-prediction影响小于去contrastive，不能把收益全归生成辅助head，TFIDF-only筛选亦可更好。E5续训与BERT从零的epochs/retention不同，baseline同retention不等全pipeline FLOPs匹配；每group五encoder与十decoder、离线分组和最后丢弃的head都付费。English/FineWeb/128tokens及有限selected seeds不授全域representation因果，也未用理想subject保留理论批准真实embedding必然充分。正例关系、迁移质量或总预算失配时，保原短span/可信配对encoder与hybrid，重编码/索引及真实reader支持另验，不由新预训均分批准旧索引兼容或答案真值。<!-- source-family:SF-2026-ARXIV-2610-40122 -->

只让 retriever 读取当前 query，在短问答和稳定输入分布下最简单；但 Agent 可能已在当前推理中形成未写进 query 的实体关系、排除条件或搜索意图。一个条件分支把当前 reasoning trace 与 query 联合编码，再用成功研究轨迹中的支持文档及难负例适配检索训练；它改变的是检索输入与训练分布，而不是让推理文本取得事实权威。Context owner 决定哪些 trace 可见，RAG owner 才负责表示、候选与证据召回。

更多历史不必更好：完整 trajectory 会带入过时假设和无关工具结果，受控消融中甚至弱于当前 reasoning。联合编码新增 trace 可得性、训练数据构造、输入 token 与检索成本，也可能继承 planner 的错误；trace 不可用、噪声大或分布迁移时保留 query-only、lexical 与显式 rerank。[AgentIR v1 §3.2–5](https://arxiv.org/html/2603.04384v1) 的同 backbone 消融支持当前 trace 与检索适配的互补收益，只覆盖其 BrowseComp-Plus 与三种 Agent 配置，不保证任意私有 CoT 可访问或所有任务更快。<!-- source-family:SF-2026-ARXIV-2603-04384 -->

检索的目标也可以从文档变成可回读的操作经验，但必须先声明返回对象：当前界面状态、整条轨迹与局部子轨迹并不共享同一种相似性。一个受限训练分支把 query、截图和结构化动作编码为带类型的输入，在时间相邻检索任务中用时间相邻的状态与动作作正例，在意图匹配任务中则用任务语义关联轨迹；前者匹配历史中的前后续关系，后者学习什么经验可能相关，两者都不证明返回动作适合当前界面或获得执行授权。[Universal Retrieval 的 v1 对照](https://arxiv.org/html/2506.22056v1)因此只支持类型化的轨迹检索分支，不把银标签、假想网页或相似操作当环境真值。检索结果应保留源任务、状态和动作的 operation/target/value 身份，由当前观察与工具 contract 重新核验；只在小型相关候选池上的检索成绩不认证全库召回，训练与零样本基线的差额也不能唯一归因某个损失或筛选器。截图编码、轨迹制备、训练、索引更新、检索与后续执行检查均计入成本；目标类型、界面状态或相似性失配时，应回到原始历史、文档检索、当前观察与独立行动验收，不把取回的经验直接提交为计划。<!-- source-family:SF-2025-ARXIV-2506-22056 -->

若 Agent 本来就会 autoregressive 生成检索 query，还可保留各非特殊 token 的末层 hidden states，用带位置与 mask 的小型 Transformer mapper 聚合、投影并归一化到冻结 teacher 的 query embedding space，再检索同一 teacher document index。这替换在线 query encoder，不取消 query 生成、teacher 文档编码或索引；训练用 teacher 向量对齐、batch 内对比和候选文档 score 蒸馏，也不使 hidden trace 或 teacher 相似度取得事实支持权。[原生检索投影的受限对照](https://arxiv.org/html/2603.08429v1)只覆盖同家族模型与 QReCC，实际 retrieval 指标仍退步，不能以 mapper 单段 latency 推导全 RAG 加速或质量等价。Context/query text、token 与 tensor 位置、generator/tokenizer/mapper 和 document space revision 应共同绑定；意图或域变化后，旧 index 兼容与长尾质量须重验。Teacher 双模型数据与文档构建、trace 缓存、调参训练、hidden 驻留、真实 query decode、mapper、search 与 reader 全部计费；失配或关键检索退步时保留 generate-then-encode、lexical/hybrid、重新训练或双索引迁移，最终回答仍由独立 support gate 验收。<!-- source-family:SF-2026-ARXIV-2603-08429 -->

另一条分支不把在线hidden投影到冻结teacher空间，而让检索模型自己先为query逐token生成一段受预算约束的中间文本，再取结束embedding token的hidden state作查询向量；同一模型对带instruction的原始document只做一次forward，得到可离线建索引的文档向量。这把生成预算放到每次query、把doc端生成留在索引外，不是消除线上生成，也不保证训练模型更新后旧索引兼容。Query原文、中间假说、特殊token终止、模型/指令与document-space revision应共同绑定，未结束或超预算须回到原query路径，不能让更长文本自行获得更高证据权限。<!-- source-family:SF-2026-ARXIV-2603-17387 -->

训练可先用对比式表示损失对齐这两侧，再用同题多条生成路径的文档排序与格式反馈适配query侧；这些信号奖励找到标注文档及可读取的结束位置，不直接证明中间推导真实。[有限检索对照](https://arxiv.org/html/2603.17387v1)的教师提示还生成假想理想文档，某些域允许编造细节，因此应把自产文本当检索提案而非原文事实。受限平均排名提升仍有代码/数学与阶段切片反退，不能授所有contrastive方案失效、无需rerank或全链低成本。教师合成、训练、query decode、doc重编码/索引、搜索与reader均计费；长尾召回、原文支持或预算失配时，保留普通query-only、lexical/hybrid、显式改写/rerank与独立support gate，不由embedding质量替回答签字。<!-- source-family:SF-2026-ARXIV-2603-17387 -->

### 条件表示随消费者变化，旧对象向量不自动兼容

检索与重排还可共享逐步形成表示的范式，但必须保留各自的候选消费边界。一条[受限级联表示分支](https://arxiv.org/html/2509.18091v1#S3)把历史、请求与统计线索放入base状态，再让后续latent blocks读取base及先前blocks，并在不同深度分别监督曝光、点击或购买；latent是受训的连续状态，不等自然语言推理或忠实原因。用于召回时，候选不进入主干，由全局user/query表示与独立item向量检索；用于排序时，候选组才进入条件blocks，组大小和特征预算因此改变，不能由共同范式认两者使用同一份线上权重或已替换所有route。base双向、后block因果的可见图也限定了KV复用，权重、输入或候选改变时不能沿旧状态继续；多深度loss仍通过共享参数和旧状态耦合，不自动消除任务梯度冲突。应绑定统计线索的as-of来源、候选人口、mask与各深度读出，分别验召回、排序和最终目标；业务logit或离线AUC也不是已校准概率和事实支持。日志/标签与统计制备、完整多任务训练、item编码/索引刷新、base和全部blocks、候选评分/融合及线上回归都付费，较大候选组的质量不能拼给资源受限单候选路径的成本。支持、回归或净预算不合时，保留独立双塔/pointwise重排、较短block和原检索route，不让共享表示签发统一推理和免费收益。

<!-- source-family:SF-2025-ARXIV-2509-18091 -->

同一历史对象也未必需要一份固定向量：把多源行为与当前任务指令共同编码，令末尾专用状态读出条件表示，再用答案生成与用户—文本对比目标共同训练，能把“表示什么”交给当前消费者。若自然语言指令仍与业务标签错位，可只优化指令token，使同类对象向各自表示中心靠近，而不是重训全部encoder。[InstructUE的有限对照](https://arxiv.org/html/2510.11016v1#S3)中，手写指令会在部分任务退步，后一步又实际使用下游标签，不能称无监督去噪或任意零样本泛化；末token也非逐场景必优于pooling。指令、标签/时间切片、输入编码与读出revision共同决定表示身份，旧固定向量和索引不能仅凭对象ID继续复用。这是由条件表示边界提出的工程要求，不是原文已实现的迁移协议。合成数据、多源编码、生成/对比预训、指令优化与重编码回归均付费；消费者定义、标签资格或净质量失配时，保留无指令通用表示、普通对比encoder与原检索分支，不由分群图或离线probe分数批准真实偏好、事实支持和线上收益。

<!-- source-family:SF-2025-ARXIV-2510-11016 -->

若变化只来自查询侧，例如拼写噪声增加，可以保留文档编码器和已有索引，只适配查询编码器。[CAPOT 的受限对照](https://arxiv.org/pdf/2304.03401v1#page=5)让带噪查询靠近其干净版本，再以原查询编码器的表示作锚，限制适配时偏离原有相关性空间。这不是任意更换查询塔，也不产生新旧混合的文档向量。作者在 NQ 的部分深度减轻了相对干净查询的召回损失，但仍可能输给重训并重建索引的数据增强；MS MARCO 全噪声、深度 20 下甚至比未适配模型损失更大。应将查询适配器、噪声样本、锚点版本、文档编码器和索引度量绑定，在同一索引上分测干净查询、有噪查询与迁移长尾，并独立查验最终证据支持。若质量退步，回退旧查询塔，或重新评估匹配重训和重建索引；免去本轮文档重编码，不等于免验索引兼容或服务更快。<!-- source-family:SF-2023-ARXIV-2304-03401 -->

也可能是线上查询塔本身过慢，而不是查询语义变了。若离线文档塔和索引已经验收，可以先冻结它们，只剪短查询塔，再让新查询表示在旧空间跟随原查询表示。[KALE 的受限对照](https://arxiv.org/html/2304.01016v1#S4)表明该步骤比直接剪枝能救回一部分召回，浅塔及小候选集应单独检验；不同语料的压缩余量不同，直接联合训练同尺寸双塔仍可能更好。应将原索引、文档编码器、查询学生与对照查询人口一起版本化，分开验目标 top-k 和尾部，以及查询编码、索引访问、校准训练和重新建库全费。不满足质量时回退旧查询塔或重新联合训练，不把能查询同一向量空间当成相同排序或已测服务加速。<!-- source-family:SF-2023-ARXIV-2304-01016 -->

旧文档不能立即全量重编码时，可以把混合代检索当成一个需要训练和验收的迁移方案。[L²R 的受限对照](https://arxiv.org/html/2308.11512v1#S4.SS3)固定同一个当前查询和同一组训练候选，令两种打分分布靠近：一边让存量文档沿用旧向量、新文档用当前编码器，另一边用当前编码器重算全部候选。这是在对齐一组文档的相对排名，不是逐点复制旧向量，也不保证训练候选之外的近邻关系。上线前要用同一批查询和文档比较混合代与全量重编码的召回、排序和长尾退步，并分别计回放训练、建索引与查询费用。混合代不能守住质量门槛时，保留双索引迁移或回到全量重编码，不能用训练时的分布接近替代上线回归。<!-- source-family:SF-2023-ARXIV-2308-11512 -->

### 表示内的可控分量仍需与真实治理目标分验

排序治理既可在候选名单上施加人口级约束，也可在 scorer 内调整表示贡献；两者是不同控制入口。这里先看表示内的系数控制，名单分配的代理目标则放在后面的效用重排中讨论。系数可调只说明存在工程旋钮，不证明它只改变目标属性而不伤相关性。

控制排名还可以进入scorer的表示聚合，而不只在最终列表上分配group。若每个词先拥有多份非上下文sense向量，再由输入条件权重组合，可用辅助属性词对在同一sense index的几何统计提出敏感分量，对选中分量施加统一系数，其余保持原贡献，再让已训练的rankinghead评分。[受限Backpack检索分支](https://arxiv.org/html/2511.00875v1#S3)由此允许训练后调系数而不为每个工作点重训，但原backbone/head已有ranking训练，亦不是任意denseencoder的免费开关。词对cosine与sense名称只定义控制proxy，不能证明该方向独立承载有害偏见，缩放也可能同时损伤相关性；sense库、contextualizer、辅助词对/选中index、系数与head应共同保存身份。

干预是否合格仍要回到同一query人口的相关性与原文支持，并另验实际治理目标：词表出现频率的female-minus-male均值只测这份字典的曝光代理，跨query有符号抵消可以得到接近零，却不保证单题或真实人群公平。原受限表中较强抑制伴MRR/NDCG下降，因此系数是需校准的取舍，不是公平证书或语义删除权限。辅助校准、全部预训/排序适配、sense聚合和候选评分、缓存资格重验及独立任务/偏差回归均付费；属性支持、相关性或净预算不合时，恢复原系数/已验ranker、lexical-hybrid及明确的外部治理核验，不由少量词、可读sense或更低signed均值批准无偏、无损和部署安全。
<!-- source-family:SF-2025-ARXIV-2511-00875 -->

单向量退化也不能只归咎于维度不够。即使表示维度足以编码某些 top-k 关系，训练域变化、余弦相似度与任务所需
relevance 不一致，以及语料扩大后噪声近邻累积，都可能让真正证据被“相似但无用”的文档淹没。
因此在决定增加维度、换多向量或追加 reranker 之前，应按领域迁移和 corpus size 分层测 recall，分别检查
正例、难负例与最终 answer support。微调可以修复目标域排序，却可能损害原域；多向量扩大表达能力又增加
索引与数据搬运成本。稳定单域、吞吐优先或高召回不是硬要求时，单向量仍是合理基线。
[单向量检索的受控研究](https://arxiv.org/html/2603.29519v1)只支持其 LIMIT/MSMARCO 与模型对照，
玩具推导和作者观察都不证明所有 RAG 语料必然出现同等退化。<!-- source-family:SF-2026-ARXIV-2603-29519 -->

不过，上述测量还隐含一个前提：目标相关集合能由这套表示表达。若每条 query 和每篇文档都只有一个 `d` 维向量，点积得分表的秩最多是 `d`。要求每条 query 的所有相关项严格排在无关项之前，等价于在该行找一道阈值，把两类得分隔开。逐行扣除阈值最多再增加一阶秩；如果能实现该正负表的最小秩（sign rank）是 `s`，那么精确分离至少需要 `s-1` 维。[这个维数下界](https://arxiv.org/html/2508.21038v1#S3)约束的是有限查询和语料上的精确点积排序，不是某个 Recall@k 下界。短问题也可能要求大量不同的相关组合；同时，仅凭召回下降、索引最优或一次自由向量拟合失败，都不能断定已经碰到此界。先用精确打分排除近似索引损失，再按相关组合分层看召回，才有依据在提高维度、补词法候选或引入多向量之间选择。后置重排不能找回未召回的证据，而更大的向量或更多候选也会增加索引和查询成本。

<!-- source-family:SF-2025-ARXIV-2508-21038 -->

单向量接口还可保留，同时把压缩推迟到局部编码之后：冻结同一个encoder，将文档按token边界分块、在各块重置位置，再以不读query的聚合产生唯一文档向量；query编码、索引条数与cosine消费者均不变。它不同于在线挑选chunk或late interaction，也没有恢复跨块交互；局部上下文被分断后，最终仍会把多处证据压到一个向量，不能称无损或逐query充分。

[DICE的受限对照](https://arxiv.org/html/2606.18781v1#S4)支持在增加多向量前检查这条文档侧接口，但过小chunk、选择性pooling和部分任务会退步，较长可输入窗口也不等局部证据已被保住。其EDI分析有筛人口与表文方向不一致，不据此授稀释的普遍因果诊断。离线多次编码约增加数倍费用，overlap还重复读文；重编码、索引迁移、参数选择与最终答案回归均付费。跨块关系、细节或总预算失配时保原whole-document表示、passage/hybrid或完整多向量，不由索引仍单条和较高局部召回批准免费替换与完整证据保持。

<!-- source-family:SF-2026-ARXIV-2606-18781 -->

对隐含作者风格或潜在属性，能在给定文档后验证关系，不表示能先从大库找出它。可保持同一 query 和 reasoning reranker，分别测真实检索池与注入已标 gold 的诊断池，再观察扩大 pool 或改写能否缩小差额；这把候选发现与给定候选后的验证分开，而不是让 reranker 为缺失文档负责。[OBLIQ 的受限评价](https://arxiv.org/html/2605.06235v1)显示部分改写还会抹去风格线索，多轮更深并非必然恢复；gold 注入只是离线反事实，不是线上可得检索、完备真值或全局可达上界。属性抽取、pool 标注、各路搜索与重排都付费，LLM 标注和 verifier 可共同犯错；因此按关系类型、真实候选覆盖与最终支持分别验收，漏证或改写失真时，保留原 query、lexical/hybrid、显式属性索引或重新取证，不据局部 gap 宣布 dense 无用。 <!-- source-family:SF-2026-ARXIV-2605-06235 -->

难负例还需按“为什么相似却不是支持”构造。把推理关系与外部知识需求分别标记，可检查retriever究竟区分了语义近邻、关系条件还是知识证据，而不是用一个总体相似度成绩替三者验收。[ARK的受限双轴评价](https://arxiv.org/html/2602.09839v1)用定向hard negatives暴露这种混杂，但人工种子和筛选人口不是完全析因实验；caption、query改写又改变可见输入并增加调用，不能把其收益唯一归因推理能力。应按子类型同时保留query/候选语料/相关性标签和不同输入路径，分账召回、排序与reader支持；各query候选库规模也不同，不由macro均值授相同大库延迟或普遍优越。静态单域和简单匹配继续保留原dense/lexical基线。 <!-- source-family:SF-2026-ARXIV-2602-09839 -->

代码检索的总体分数还应与两种评价轴分账：algorithm tags/跨语言功能检索和跨任务作者归属检索分别代理功能与作者相关实现特征；controlled rewrites只作function-preserving的实现变化，不是对称的“保实现、改功能”干预。[受限code-embedding诊断](https://arxiv.org/html/2610.39519v1#S4)中，相似retrieval分数仍伴不同functional-abstraction/implementation-fidelity敏感性，因而不能凭单榜分替所有代码consumer选表示。Codeforces/GCJ/HE-X的problem或author标签不是形式语义等价，GPT重写、blackbox tests、judge与20%人校也不构成完整保真oracle；cosine变化只反映所定义扰动，不证明内部唯一因果或所有编码器必然不可兼得。应绑定语言/问题切片、原始代码/变换及验证身份、split与检索consumer，五seed probe和潜在污染边界保留；重写、验证、训练/编码、索引与真正下游执行都计费。标签或变换语义不稳时，保原代码/可信tests、既有encoder及独立执行核验，不以更不变或更敏感的向量签发程序等价、功能正确或通用质量。<!-- source-family:SF-2026-ARXIV-2610-39519 -->

在增加表示容量前，还可先问检索管线的多个补偿模块是否在修同一种失真。固定请求、候选库与 encoder，既测每个模块独加的收益，也测其在完整组合中最后加入仍剩多少，才能区分互补与重复补偿。[SkillRep的有限对照](https://arxiv.org/html/2610.32336v1)显示，对比微调削弱共享背景后，背景投影的收益减小，而 query 扩展又开始修复请求侧背景，因而原来互补的模块会重叠；旧 encoder 上的模块排名不能直接继承。其诊断将竞争者共享背景、请求未说出的目标词汇，以及整篇单向量稀释局部信息分开：扩展补词、投影去背景与 lexical 通道保留词匹配，可能覆盖不同残差，但不是普适一一映射。需要 gold 的删词和填充实验只是离线机制探针，不能变成线上可用的真值或选模块 oracle；几何量与相关性本身也不证明充分相关。微调、离线扩展/重索引、在线 LLM 扩展及双路搜索都有费，移除在线扩展仍可能保留较好排序，却不代表所有基准等质量或净成本更低。组合与权重应随 encoder、语料和评分接口共同验收；迁移不稳或预算不足时，保留原表示与已验的小组合，继续以原文支持而非模块名批准下游回答。
<!-- source-family:SF-2026-ARXIV-2610-32336 -->

### 编码容量与读出路径改变后，索引也要重新验收

检索encoder增加expert容量时，还须分开训练时的路由与建库、查询时实际运行的模式。先由共同Transformer产生表示，训练时以带噪top-1选择post-transformer expert，推理却可以继续TOP1或运行ALL再聚合；[SB-MoE的受限分支](https://arxiv.org/html/2510.15683v1)中，这两种variant不是同一份质量/费用合同。稀疏训练不证明ALL推理少算，ALL的收益也不能回签TOP1；改变expert/聚合模式后，document向量、query编码和索引须联合验收，不能未经重验就只换查询端。更多expert与更大base仍可反退，单seed及不同训练日程不授容量普效。全部训练、文档重编码/刷新、expert驻留与在线检索回归均付费；表示、模式一致性或净预算不合时，保原dense encoder、匹配索引与原文核验，不由稀疏标签或局部排名签发全链加速和事实支持。

<!-- source-family:SF-2025-ARXIV-2510-15683 -->

重验不必从重建索引开始：若查询与建库能分别配置 token 的 top-k，可以冻结同一 checkpoint 与原 document 向量，只为查询选用另一个固定的 k，配对比较同索引上的检索质量和在线编码代价。[有限 MoE 检索对照](https://arxiv.org/html/2609.13486v1)中，适度减少 expert 后总体 BEIR-13 nDCG@10 接近原设置，进一步减少会退步；活跃参数相近的 dense 对照仍可能编码更快。作者计时只测单 H100/BF16 上的 NQ 批量编码，不计索引查询、模型驻留、排队或 reader。把原 query 配置保留为回退，按语料和请求类型重验；平均排名近似不代表每个请求无损，也不签发全链加速。<!-- source-family:SF-2026-ARXIV-2609-13486 -->

缩小检索编码器时，不能把生成模型按整层或统一比例裁剪的阈值直接借用：排序依赖 token 间上下文匹配与输出向量几何，Attention 和 MLP 可以分别裁后再按检索目标重训。[EffiR 的 E5-Mistral 对照](https://arxiv.org/html/2512.20612v1#S4.SS3)中，已训模型直接删去 16 个 Attention 子层会严重退化；而先剪再按同一设置微调，剪 16 个 MLP 的 BEIR 平均 nDCG@10 为 55.3，剪 16 个 Attention 为 53.7，原设置 56.1；更深裁剪仍退步。这里裁剪部位与训练时机都要纳入对照，不能推出 MLP 对所有表示不重要。查询端加速、文档重编码与索引迁移分别验收；重新适配、重建或同语料排序回归未达标时，保留原编码器及匹配索引。<!-- source-family:SF-2025-ARXIV-2512-20612 -->

Sentence encoder的训练目标也可以通过压缩接口形成，而不只在末层换pooling：先让双向encoder输出少量memory tokens，由冻结decoder消费它们预测后续文本，并用原完整context下的teacher分布提出蒸馏目标，再对memory的聚合向量作对比适配。[LLM2Comp的有限对照](https://arxiv.org/html/2511.17129v1#S3)中，重建原文与预测continuation的表示效果不同；少量memory与更高有效维度都不自证检索语义充分，更多memory或更长对比训练仍可能损检索。应把encoder/新增token、decoder与目标版本、pooling、正负样本和query/doc索引共同验收，原式未闭的完整KL不补成唯一recipe。Frozen teacher前向、全部压缩/对比训练和索引重建均付费，样本少不等生命周期免费；质量、长文本或兼容性不合时，保原token-level预任务、专用检索encoder与完整原文，不由较好重建或维度读数批准证据无损。

<!-- source-family:SF-2025-ARXIV-2511-17129 -->

已有多向量也可以先保持不动，只调整查询侧怎样聚合局部匹配，而非立即重训encoder：对每个query token取最近document token的距离，再按词表token的权重求和。[Weighted Chamfer的受限分支](https://arxiv.org/html/2511.16106v1#Sx4)分别以语料IDF给权重，或固定ColBERTv2两侧表示、用少量相关性配对只学习这些权重；未见词再接回IDF。这里改变的是相关性评分，不是新事实证据或文档编码；未平方欧氏距离跨token求和不与原MaxSim排序等价，不能把更换聚合口径当作完全相同的基线。固定表示可保留已存向量，却不能保证原候选检索仍覆盖新权重下的Top-K，权重、语料统计、special-token规则与候选协议须一起验收；查询归一常数不等跨query分数可比，文中只约束权重和为1也不能自行补成非负概率。

原实验主要对BM25 Top1000穷举重排，另报ColBERT端到端检索；两表不能拼成同一延迟或全库exact保证。固定正负集合时的凸loss，不使每轮依当前权重重选hard negatives的过程自动收敛到同一全局解；IDF/learned、special-token权重与超参又经过validation选择，不能把全部收益说成完全无标签或无需选模。局部Recall改善仍伴DBpedia的MRR/nDCG下降，且小监督集合对超参敏感。语料统计、负例挖掘/训练选模、向量存储、候选生成、完整token匹配及独立原文支持回归都计费，少可训练参数与静态权重不认证近零端到端延迟。词权重、候选支持或净质量不足时，保留等权late interaction、较宽候选与lexical/hybrid，不由局部排名提升批准答案事实或线上SLO。<!-- source-family:SF-2025-ARXIV-2511-16106 -->

不改causal mask也可以让decoder消费全文条件，但这时双向性来自另一个producer：先用双向小encoder读取完整文档，把mean-pooled表示投影为前置contextual token，再由decoder处理该token、原文与EOS，拼接contextual和EOS的末层状态作检索向量。[Causal2Vec的受限分支](https://arxiv.org/html/2507.23386v1#S3)改变的是全文编码接口，不是原在线AR前缀已能看到未来。双向encoder、projection、拼接维度、对比训练与query/document索引须共同版本化；额外producer的前向和更宽向量存取均计费。局部MTEB平均改善不能替所有分类/相似任务或完整RAG尾时延验收。全文不可一次取得、细粒度匹配或预算退步时，保原causal读出、专用双向retriever与lexical/hybrid，不由mask未改或单一均分批准无损语义和前缀兼容。<!-- source-family:SF-2025-ARXIV-2507-23386 -->

在增加输出向量之前，还可先区分编码器的可见路径与最终读出：causal decoder的末token能读全文，却把信息汇到一个位置；改成mean pooling分散读出，但早位置仍看不到后文。另一条受限分支按句块增加局部summary槽与最前的全局summary块，在相邻层之间把块末hidden state复制到局部槽，再复制到全局块，使后层token能通过前置槽读取先前层的后文摘要，最后形成单向量。[HTP的有限对照](https://arxiv.org/html/2511.14868v1#S4)改变的是层间状态路径，不是把causal attention免费变成同层双向计算，也不是完整输入再跑一次；摘要仍可能丢失细节。句块划分、额外槽、重接层位、early-exit/readout、checkpoint与query/document索引应共同绑定，不能只换查询端便默认旧文档向量兼容。这是由表示身份提出的维护要求，不声称原文已实现热迁移。

这条路径的条件敏感度分析把attention权重冻结，并依赖normalization/MLP的Lipschitz界；mean与last的两个Jacobian上界不证明真实信息或检索质量必然更好。长文检索的局部收益与STS明显退步并存，句块过细增加全局槽、过粗又会漏掉局部差异；早退/重接层由validation选择，已经双向且有专门aggregation的微调模型也不能套用相同归因。分句、额外token与状态复制、全部编码和层/粒度选择、可选适配及索引重建都付费，所报相对编码时间/显存不等完整RAG尾时延，表文不齐的倍率不采用。短文本、细粒度关系、表示兼容或净预算失配时，保留原mean/last、已验专用encoder、较粗分块或lexical/hybrid与原文核验，不由更长可见路径批准语义无损、证据充分和生产SLO。
<!-- source-family:SF-2025-ARXIV-2511-14868 -->

单向量的编码成本也可以在上下文计算前降低，而不是只把最终输出向量截短：在token embedding后增加可训练MLP，对有效token序列作平均池化压缩，再交原Transformer，最后按有效位置mean-pool、投影并归一成检索向量。[受限入口压缩分支](https://arxiv.org/html/2511.14405v1)用双teacher表示及关系蒸馏、多个压缩率和检索对比训练适配这条路径；它不是按内容挑重要token，也不是学得卷积kernel。目标长度中的固定基数只定义总长度，并不逐字保留原前缀。当前绑定实现逐sample按原mask取有效表示、取整目标长度，再重pad/重建mask供encoder消费，不沿用原position IDs；因此压缩率、padding、MLP/encoder与pooling须共同属于向量产物身份，不能承诺保留原token坐标或让不同rate的query/doc自动兼容。

该分支改变的是编码前的表示与计算取舍，不消除原token的MLP、全部encoder计算或2048维输出的索引费用。双teacher目标不是语义真值，四阶段数据、batch与目标共同变化，不能把总榜差额唯一归压缩；更强压缩及部分retrieval/分类任务仍退步，短样本即使不pool也经过MLP。固定长度文本、batch32的平均编码时间不是完整检索尾时延，未闭计时硬件/precision/长度口径不授普遍倍率；当前函数存在也不证明旧实验运行同一sha。全部teacher/蒸馏数据、四阶段训练、多rate选择、编码与重建索引和真实query-doc回归均计费。精确实体/长尾、表示兼容或净质量预算失配时，保原无压缩encoder、较高rate和匹配索引、lexical/hybrid与原文回读，不由少tokens或接近大模型均分批准无损语义、证据充分与生产SLO。<!-- source-family:SF-2025-ARXIV-2511-14405 -->

Hybrid 信号也不一定需要两次独立索引查询：一种表示侧分支把 sentence 向量投影成少量 slots，与 token 向量装进同一 multi-vector 列表，再用 tag 坐标和尺度区分匹配类型，由原 MaxSim 消费。但兼容性要逐层限定：投影/分片归一后只近似原 dense 相似度，跨类型不胜出及 slot 对应关系成立时，去掉 query 常量的 MaxSim 才是该表示下的 weighted dense+token score。[经验上未见跨类匹配](https://arxiv.org/html/2610.27195v1)不授任意 input 或压缩索引 exactness，任意归一、量化和 candidate 剪枝也须重验 tag 与分数。额外 head/训练和重编码仍付费，一个 index 可以少于双路存储却搜索更慢；条件、质量或净预算失配时，保留原 token 检索、明确分账的双路 fusion 和原文核验，不以单 pass 认证证据或普遍低延迟。<!-- source-family:SF-2026-ARXIV-2610-27195 -->

在为多向量支付更多索引成本前，还应检查当前 producer 的多行输出是否实际保留不同方向，而不是只数 token 数。一条由有限 rank-collapse 诊断引出的分支，共享 query/document encoder，用单个 latent token 读取早、中、晚三组 backbone activations，再注入两模态的 global features，以单向量 dot product 消费融合结果；三次融合读取不等把 backbone 砍成三层，学得的模态 gate 也不是可靠性真值。[ReT-2 的有限对照](https://arxiv.org/html/2509.08897v1#S5)支持这个容量与消费 score 一起选择的接口，但多项改动共变、单项召回与最终 reader 仍可退步，不能从一份 rank 摘要批准所有局部关系可压缩。缺图处理、文档图像/分块、encoder 与 index revision 须共同绑定；训练、全库重编码、索引、检索与 reader 验收都收费，局部 forward 加检索时间不等端到端 SLO。召回、缺模态质量或答案支持失配时，保留完整 late interaction、原单向量/hybrid 与原文核验，不由表示更紧凑批准答案或净收益。

<!-- source-family:SF-2025-ARXIV-2509-08897 -->

单向量也可以先由显式关系图生成，而不只汇聚一条token序列：把依存关系与主题/实体分别编码，再让局部节点读取另一图、pool成检索表示；训练时的node对齐与完整文本match分别约束局部和全局。一个[受限双图encoder](https://arxiv.org/html/2509.02033v1)采用这种分工，但parser/NER与string或entity配对只是标签producer，图边和attention不因显式可见就成为语义真值，局部相似也不保证两段完整等价。Pooling仍会折叠关系，不应把它称为保留了所有多向量能力或已经取得可追溯证据图；空图、缺少可对齐节点或false negative还需明示处理。有限文本匹配与扰动对照不授开放RAG正确性，消融的表/文字冲突也不支持组件重要性排序；解析、双图/跨图计算、标签与hard-negative制备、训练和索引重编码均付费。关系提取、迁移或总预算失配时，保留原文本encoder、lexical/hybrid与完整原文核验，不由较高cosine或图结构签发答案支持。

<!-- source-family:SF-2025-ARXIV-2509-02033 -->

固定encoder也不等只能执行一次cosine：先取原query的近邻，将其预计算向量按相似度加权成centroid，再与query插值、归一并重新检索，是一条不更新权重的PRF分支；坏近邻也会把query带偏。程序搜索还可组合粒度与score操作，但搜索所用labels、frontier选择与部署时固定程序必须分账。[原有限机制](https://arxiv.org/html/2605.11374v1#S4.SS1)不能继承为所有任务或family普胜，[具名重要修订](https://arxiv.org/html/2605.11374v5#S4)已改用多程序及独立transfer，仍有大量退步，事后oracle不等可用selector。额外ANN、centroid、可能的重编码、搜索与索引更新均付费，encoder-call比也非总延迟；候选污染、迁移或净质量不合适时，保留原cosine/lexical-hybrid、较小反馈强度与独立相关性验证，不由几何自洽认证答案支持。<!-- source-family:SF-2026-ARXIV-2605-11374 -->

检索表示的producer也可以复用双向生成模型：在query或passage后接多个mask，让同一次forward的各mask hidden states成为多向量，再将mask位置的词表logits聚合为稀疏权重；dense的MaxSim与sparse索引可以分别消费同一编码结果。这避免为每个扩展逐token自回归生成，却不使多个mask成为独立语义真值，也不消除K份表示、索引和query搜索的费用。[有限扩散检索对照](https://arxiv.org/html/2605.07210v1)支持这个共享producer接口；diffusion额外训练、AR输出cap和zero-shot/微调配置同时变化，不能把所有收益只归因同pass，更不能把使用test label的逐query oracle当上线混合器。模型、mask数、pooling、索引revision与检索预算须共同验收；训练、重编码、K路搜索和hybrid调参全付费，迁移或净预算失配时保留专用encoder、单向量/完整late interaction和已验lexical/hybrid，不由更高检索均值授答案事实或生产延迟。<!-- source-family:SF-2026-ARXIV-2605-07210 -->

稀疏表示还可把视觉页投到词表，使在线 query 只需分词和已学 token 权重查表，而不再调用 neural query encoder；这没有取消离线文档的神经编码。一条[受限视觉词汇分支](https://arxiv.org/html/2605.30917v1)在训练时用 page 与 caption 的 stop-gradient 稀疏激活交集产生词位权重，再直接监督 page 的词表 logits，并分别保留检索 ranking 与稀疏约束；部署移除 caption 路径，只用倒排索引消费 page 权重。交集是训练信号，不是 OCR 真值或完整语义证明，空支持与 caption 偏差仍需显式处理；直接 cosine 对齐或换回 ReLU 查表还可能训练 collapse。有限英语/小 backbone 的收益不授多语言与任意模态，稀疏首阶段剪枝也会降低 recall，融合仍需独立校准。Caption 制备、训练、全库编码与重建、索引及搜索均付费；词汇覆盖、召回或总预算失配时，保留 OCR/BM25、原 dense/late-interaction 与已验 hybrid，不能由“无 neural query encoding”签发零推理费、答案支持或服务 SLO。<!-- source-family:SF-2026-ARXIV-2605-30917 -->

语料需要先可查，而完整文档编码尚未完成时，可以把词表后的权重留在 query 侧。[SVDR v1 §4](https://arxiv.org/html/2405.01924v1#S4)用同一词表表示训练得到的稀疏权重和词项是否出现的二元向量，并同时训练神经与混合配对。文档的二元倒排表只依赖文档快照和 tokenizer，可在检索器参数更新期间保持可用。作者先用 BM25 负例，再用当前模型的加权 query 在这份表中选取训练负例。上线可先用同样的查询找候选，再只编码这批文档以重排，因此首阶段召回决定第二阶段还能纠正什么。语料或分词规则变化仍须维护倒排表，查询前向及候选重编码也要计入。原结果限 Wikipedia 上的开放问答检索，编码时间和资源分别绑定所测的 CPU/GPU 条件。词表覆盖或召回不足时可保全部文档向量和既有混合检索。<!-- source-family:SF-2024-ARXIV-2405-01924 -->

同词表时能复用的倒排表，换词表后就要和扩词规则一起验收。语料定制词表可以拆开原先混在同一子词下的匹配，减少部分倒排条目的访问；文档扩词却会把更多词项写进索引，两者的延迟效应可能抵消。[语料定制词表的有限对照](https://arxiv.org/html/2401.06703v1#S4)在固定扩词上限时，较大的语料词表在所测稀疏检索上更快；固定该词表再放开扩词，反而比原较小词表、受限扩词的配置更慢。先固定扩词上限比较词表，再固定词表比较扩词，绑定 tokenizer、文档扩词规则、编码 checkpoint 和倒排版本；分开验实际 posting 访问、相关性与在线尾延迟，计全库重编码和索引重建。若相关性或延迟预算不合，保留旧版匹配索引或较紧的扩词上限；单线程平均检索时间不代表整条 RAG 路径。 <!-- source-family:SF-2024-ARXIV-2401-06703 -->

保留词法维度时，多语言匹配也不必只在“分别存原词”与“全部翻成英语”间二选一：可让多语encoder经训练投影到共同English词法头，再为输入的原语言token保留另一份加权词法视图，前者连接共享概念，后者减少稀有名字在pivot中消失。[MILCO的有限对照](https://arxiv.org/html/2510.00671v1#S3)支持这个表示分支，不意味着原拼写能自动匹配另一种语言的别名，或可读English维度就有事实/语义忠实性。Encoder、两份词表/namespace、权重聚合与pruning规则、teacher和索引须共同版本化；平行语料对齐与有限候选蒸馏也不提供全corpus相关概率。各语言、跨语与域外切片仍可能反退，非零率不直接等于posting访问、内存或CPU时延。平行数据/teacher、两阶段训练、文档重编码/重索引和全部查询/质量回归均付费；别名支持、语言质量或净预算不合时，保留原语言lexical、翻译/多语dense与已核hybrid，不用共享pivot抹去源文与精确标识符。<!-- source-family:SF-2025-ARXIV-2510-00671 -->

倒排检索也不必让每一维永久对应 tokenizer 的词。词法维度便于精确标识符匹配和直接解释，语料变化快时尤其容易维护；另一条条件分支先从冻结编码器的上下文状态训练稀疏自编码字典，再用检索目标联合适配编码器与字典，使查询和文档的非零 learned latent 权重进入倒排索引。它改变的是检索输出空间与训练责任，而不是宣称每个 latent 都是跨语言稳定的语义真值。逐 token 取 Top-K 仍可能在跨 token 聚合后形成稠密文档表示，所以重建质量、相关性与最终 posting 预算必须分开验收。<!-- source-family:SF-2026-ARXIV-2604-21511 -->

字典预训练、检索适配与索引重建会增加生命周期成本；编码器、字典和 postings 按同一 revision 迁移，是依据索引可比性提出的工程要求，不是作者已验证的全量热升级协议。[受限 SAE–SPLADE 对照](https://arxiv.org/html/2604.21511v1)只覆盖披露的 DistilBERT/MS MARCO 与多语切片，存在域内或语言退步；启发式共现名称不证明 concept 正确，预期 posting 访问量也不等于真实延迟。精确词查询、预算紧或语料频繁更新时，保留词法/SPLADE 与已验证 hybrid，不能用新的“概念”标签遮蔽匹配错误。下节再处理多向量表示真正产生的物理搬运成本。

稀疏表示省下的乘加，也要有适合设备的 posting 消费布局：按 term 连续存 document ID 与权重，记录真实长度并作 warp padding，让 query×term 的并行工作把匹配项累加到该 query 的文档分数，再做 Top-k。将逐 term 的小算子融合可减少 launch 与零散读取；改成按文档 CSR gather 虽免 atomic，却可能扫描大量不匹配项。少做工作与高带宽利用率不是同一个目标，应按选择性、posting 长尾和实际 batch 比较，而不宣布 GPU 或 CPU 的一条路径永远占优。

[GPUSparse 的受限对照](https://arxiv.org/html/2606.26441v1)不改变 learned sparse score 的理想求和，却不证明有限精度下逐 ID 排名相同；padding 地址、真实长度、分数清零与并发累加须由实现另验，三位评价指标相同不代这些不变量。全库 `[B,N]` 分数 buffer、Top-k、encoder 与索引驻留都计费，batch 总完成时间除 B 是吞吐摊销，不是单请求延迟，较大语料的估算也不作实测。索引制备/重建、全部查询与共驻留回归均付费；低 batch、显存不足、数值或净延迟不合时，保 CPU WAND、原完整打分或另行验收的近似检索，更新仍走完整 revision 切换，不由少量 posting 签发免费驻留、热更新或服务 SLO。<!-- source-family:SF-2026-ARXIV-2606-26441 -->

文档的检索支持还可以扩展到related entities的额外图像：让图像patch读取文本，并对known entity对应text tokens再加权，随后以多向量MaxSim匹配。[RETINA的受限分支](https://arxiv.org/html/2511.22843v1)改变的是文档证据制备与读口，不是late interaction本身的新发明。query相关实体不必是目标文档主实体，实体/关系/qualifier、各图来源与索引版本须共同保存；互反问答、BM25 top5排除和phash只去具名shortcut，不能排全部KB多解或其它检索捷径，训练仍含歧义。多图还能抬高max统计而非增加独立真证，多图单加已有反退，局部实体增强收益不能替全部阶段无损；带gold doc的oracle reader亦不等世界答案真值。全部图像/LLM制备、双侧编码与索引、平均4.3图而非硬cap、MaxSim和top5生成及独立实体关系/答案回归均费，原检索延迟也更高。来源、歧义或净质量预算失配时，保原文本/图像证据、较少可核实体与独立答案核验，不由更多图和较高命中批准全KB消歧、净轻量或正确生成。
<!-- source-family:SF-2025-ARXIV-2511-22843 -->

文档图像的表示还要区分“怎样训练局部匹配”与“上线怎样消费分数”。一个文字可能跨多个patch，一个patch也可含多个文字；可按OCR word box池化对应视觉位置、直接监督文字读出，再在检索训练时对每个query token的若干最高document相似度取均值，部署仍回到MaxSim。[ColMate的受限分支](https://arxiv.org/html/2511.00903v1)提供这种训练score与消费score分开的选择，不证明MaxSim原来要求一对一assignment，也不把更宽训练匹配当成真实word—patch对应。OCR/box、图像渲染与encoder、训练K、部署score和索引revision须共同保存；只换训练目标后，旧文档向量或旧阈值不能默认继续兼容。<!-- source-family:SF-2025-ARXIV-2511-00903 -->

缺少人工query时，还可把同一PDF的部分文字当伪query、把遮盖部分文字区域的图像当positive，再用其他文档作竞争项；这省的是一类query标注，不是OCR、配对或真实相关性验证。遮盖可能去掉共同证据，同源文字匹配也未必代表用户需要读取的图表关系；有充足真实query后，额外自监督仍可能无益或使部分域退步。OCR与渲染、伪query/掩码制备、各阶段训练、全库重编码/索引及真实query和最终原文支持回归都计费，局部image encoding时间不代表全检索或RAG请求费用。标签、patch匹配或净质量预算不合时，保可信query-page监督、原MaxSim/已验encoder与lexical-hybrid，不因无人工query、均分更高或训练top-K就批准原证充分和全域无损。

多向量的预算也可来自固定图像的多粒度层级，而不只截短同一组向量：先在粗区域匹配各subquery，再只为幸存图像细化局部区域，并用相邻层Top-K排序的稳定程度决定是否继续。[受限HiMIR分支](https://arxiv.org/html/2510.08976v1)将离线粒度选择、候选剪枝与Kendall稳定度早停组合，省去部分细粒度匹配；但最高相似度在候选集合扩大时不降，不代表乘积聚合、真实相关性或召回也不降，稳定错误榜单同样可以早停。应把encoder、query拆分、粒度库、剪枝阈值和校准人口一起版本化，分别验收被删候选与最终原文支持。A100上的局部QPS比较排除了LLM拆query，完整层级本身可能更慢，累加优化也有NDCG反退，不能当无损或所有请求同倍率加速。图像编码、拆query、离线搜索、索引驻留及在线排序全部计费；分布变化、召回或净费用不合时，恢复已验固定粒度/完整late interaction或原hybrid检索，不让排名稳定度批准答案事实或服务SLO。
<!-- source-family:SF-2025-ARXIV-2510-08976 -->

多模态候选也可以先由便宜的全图相似召回，再把每个候选展开成带box的局部描述与视觉feature，用局部文字、局部图像和问题—文档相关度共同提出重排代价。[受限两级检索分支](https://arxiv.org/html/2506.22900v1)用transport式匹配这些局部支持，再只把靠前文档交给reader；它改变候选如何被比较，不让生成caption、box或最小cost成为真实对应和答案依据。问题相关度若对同一候选全部局部对都是常数，影响的是该候选总分，而非其内部对应；marginals、空对象、归一化与实际迭代仍须明示，未闭的更新式不当作已验证Sinkhorn配方。应分别验召回、局部对应、重排与最终原文支持，并绑定图文encoder、caption/boxproducer、cost权重、候选与返回预算。全部库特征/派生caption、局部矩阵与迭代、调参和reader/人审均计费；局部标签错、候选已漏证或总预算失配时，保留原图文/单路重排、直接原件核验与保守拒答，不由相似性或有限judge一致签发领域正确与部署安全。
<!-- source-family:SF-2025-ARXIV-2506-22900 -->

同一段视频还可同时保留帧、连续片段及各自的文字描述，先用多份索引提出候选，再在已召回的表示中为每个 chunk 选一个交给 reader。这里去重不能过早只保 chunk ID：应连同召回它的 representation tag、分数与原视频区间保存，重排选中哪一份，生成器就消费哪一份；否则检索时评估的是帧，回答时却可能悄悄换成丢失动作的 caption。[受限视频分支](https://arxiv.org/html/2606.13141v1#S5)用逐 chunk 的选择而非全请求统一视图，改变的是检索到生成的交接对象，不让最大重排分数认证充分证据或四种表示空间中的全局最优。

多索引增加离线 caption/编码、驻留与刷新费用，在线仍须支付各路搜索、实际候选重排和 reader；平均在线时延不包含这些离线资产。同片段的多视图也不是多条独立事实，较多配置或联合输入未必改善召回和回答。应分别验收原区间支持、被选表示丢失的信息及最终答案；单证据、去重复事件的受限评价不能直接外推重复事件、多跳或持续个人记忆。表示失配、互补信息不能由选一保留或净预算不足时，回退已验单视图、受预算的多视图取证与原视频核验，不由 config tag 或更高排名替原始证据签字。
<!-- source-family:SF-2026-ARXIV-2606-13141 -->

视频检索的监督还须区分“哪部视频相关”与“其中哪些时段相似”：若同片各查询一律作为正例、异片一律负例，视频 ID 会掩盖同片不同事件及跨片相近内容。一个训练侧分支用冻结文本 encoder 的 batch 内成对距离与三元角度作 teacher，以 Huber 约束检索表示的关系；同时保留帧与 clip 两条分支，以时间归属构造双向 frame–clip 对比，而非把视频级标签直接广播到每个片段。[MSC-PRVR 的受限对照](https://arxiv.org/html/2510.27432v1#S3)还仅合并相邻 token、按代表帧数加权，保顺序而不保证全部细节或精确32 clips。Teacher 几何不是真实事件标签，时间相同也不等语义相同；跨段事件、重复画面及 teacher 的共同错误仍需独立核验，不由相关性接近证明消除全部 false negatives 或 InfoNCE 必然塌缩。其自适应层数的打印条件在进入 else 后最小 k 恒为2，与任意多级选择的解释未闭，完整 adaptive recipe 不采用，不自行修不等号。应绑定 encoder/teacher、frame区间、merge来源与大小、正负例人口、两分支分数及索引 revision，分别验视频召回、片段语义和下游证据；四个 PRVR 数据的有限 ID 排名不是精准时域定位或开放RAG支持。QV的 adaptive R@1 23.9低于仅合并24.2，teacher错误亦有救回和新错，不能只保改善人口。预训练特征、pair/triplet 蒸馏、两分支/合并训练、选参、全库重编码/驻留、检索与原视频回读全部计费；所列训练62641对17223 ms/epoch约3.64倍，缓存特征后的查询2.32对2.31 ms不授全链零费用。标签粒度、局部辨别或净预算失配时，保原视频级基线、完整帧/固定分段和独立原区间核验，不由保序或更高SumR批准语义保真与净服务加速。
<!-- source-family:SF-2025-ARXIV-2510-27432 -->

结构化行检索还要把“文本看起来相似”与“满足哪些条件”分开。可以从行构造带数值或类别条件的query，用符号检查确认正例，并选择明确违反条件的行作hard negative，再训练query-to-row表示；这改变的是候选排序的监督，不把cosine分数变成精确数据库谓词。数值精度、列名/目标列遮蔽、序列化与截断规则共同决定训练和检索身份；两位小数或宽表截断都可能改变条件本身。受限表格对照中，数值与多条件仍较难，单独训练的分类readout也不是零训练分类能力；缺少组件拆分不能唯一归因各模块。样本校验、领域训练、重编码与索引均计费；条件必须严格成立时继续符号过滤/原表执行与独立验证，域迁移或预算不足则保留通用retriever和原索引。<!-- source-family:SF-2026-ARXIV-2605-04962 -->

完整 late interaction 为每个 query token 寻找文档内匹配再求和，适合需要保留多种意图且可承担精排的负载；预算不允许消费全部 query views 时，另一分支用这些 token 表示训练一个 router，硬选单个 view 进入检索，而不是把它们平均或宣称仍计算完整 SumMaxSim。[受限路由原证](https://arxiv.org/html/2601.06389v1#S3)支持这条近似目标选择，不认证选中 view 对任意 query 都充分；其 STE 前后说明相反，不据此补完整训练 recipe。MS MARCO MRR@10 为 .372、完整 sum-max 为 .384；query30/document200、768维、10万文档/T4 的 112.04→14.48秒约8倍测量，不能写成30倍端到端加速或服务SLO。文档view存储的§3.2与§5口径未闭合，也不能凭单query view声称每文档常数单向量存储；router训练、encoder/索引构建与回归均付费。多意图、迁移或质量退化时保留完整多向量精排及单向量/hybrid基线，而不是让路由分数拥有答案支持权。<!-- source-family:SF-2026-ARXIV-2601-06389 -->

late interaction 还可以把“文档排得多高”与“其中哪些token对query相关”分开输出。保留原retrieval ranking，另让document token经过residual FFN后，对query tokens寻找最高匹配，再以sigmoid与span监督学习逐token relevance。这反转的是局部读出的消费方向，不是将原query-to-document求和分数当作每个span的证据；只用positive documents训练又偏向总找一个相关区域，不能由该head认证文档完全没有证据或所得片段充分支持最终claim。<!-- source-family:SF-2026-ARXIV-2604-00242 -->

[有限span对照](https://arxiv.org/html/2604.00242v1)中140个query/document pairs经三位human标注，局部F1较一个LLM抽取器略高但未证统计优势，retrieval recall仍可低于原ColBERT。选择在线计算新表示可不扩大既有index，却增加候选转换与读出；预计算则约需两倍index，不能同时领取零存储和零计算。单RTX3090/top100的组件时间不授完整RAG或生产SLO，参数计数冲突也不作为精确省费依据。span错位、negative-document支持缺失或完整预算不合算时，保留原retrieval score、原文回读及独立evidence admission/抽取，不将relevance或较小片段当事实、faithfulness或来源授权。<!-- source-family:SF-2026-ARXIV-2604-00242 -->

局部读出也可直接决定视觉reader收到哪一块原页，而不只返回token分数：先用全页向量召回父文档，再对query-patch分数设阈值、按空间邻接分组，将各连通组的最小矩形裁片交给生成器。[RegionRAG的受限分支](https://arxiv.org/html/2510.27261v1#S3)分开父页召回与区域消费，仍支付全页编码，且矩形包络可能带回未被选中的patch；较小裁片既改变噪声又改变缩放，不能只归因注意力更集中。训练框与同模型产生的伪区域须保不同监督身份，局部分数、连通性或矩形都不证明证据充分；页revision、patch/grid坐标、阈值/邻域、框回映与reader缩放必须共同保存，原坐标印式口径未闭不照补完整像素recipe。分别验页级召回、区域遗漏与最终答案，整页缩图oracle不是所有分辨率的最优上界，长文和部分任务仍反退。全部标注/伪标签与训练、页patch编码/索引、匹配/分组/crop、生成及独立原页回归都付费，裁片检索本身可更慢，少visualtokens不代全链节省或SLO；细节、坐标、召回或净质量费用不合时，回读父页、扩大区域并保原整页/文本hybrid与Unknown，不让saliency或更短输入代签真实grounding与完整证据。
<!-- source-family:SF-2025-ARXIV-2510-27261 -->

页级发现也可以先走高覆盖而非固定top-k：让navigator共同读取各页截图和OCR，多次提出相关页集合后取union，再从这些页保留原图、文字与局部视觉元素供reader消费。Union可找回单次漏掉的页，也可能增加无关页；页被找回不等问题的全部支持已齐，更细的crop仍须回绑原页与文档revision。这个分层把发现人口与最终回答的可见材料拆开，不能以reader页数变少抹掉上游全页读取。

[DocLens的受限分支](https://arxiv.org/html/2511.11552v1#S3)在较小证据集上再生成多份回答并adjudicate，仍不是投票形成事实。页召回、区域定位、可答/拒答与最终claim支持分别验收，减半图像、丢OCR或分块后的真实输入与重试要保留；部分answerable切片去掉reasoning模块反而更高，不批准模块普遍叠加。全部OCR/layout/crop、重复全页导航、各段/候选回答、裁决与原页核验均付费，某API的多candidate input计费说法或便宜导航单价不等完整时延/金额。导航、细节或预算支持不足时，保整页/较宽候选、原文本/向量hybrid和可信跨页核验，不由高页召回、少reader页数或“超过human”均分批准完整证据、零幻觉和免费长文。<!-- source-family:SF-2025-ARXIV-2511-11552 -->

表示偏好也可能来自监督人口，而不只是 query 方言或 encoder 的固有能力。正例与难负例若在流畅度、词频或写作风格上系统不同，对比训练便可能利用这些非语义线索；当它们又与 LLM/人类文本来源相关时，source preference 可以是标签与采样方式共同产生的 shortcut。应在相近主题、相同候选池和冻结 encoder 下分别测 relevant ranking 与来源偏好，再定点干预负例采样或表征方向，不能由“更偏好LLM文本”直接证明模型固有缺陷或决定来源白名单。<!-- source-family:SF-2026-ARXIV-2604-06163 -->

[监督artifact的受限对照](https://arxiv.org/html/2604.06163v1#S5)支持这条诊断路径，理论还要求条件分布中的artifact确有变化，局部线性近似不授全局纯风格轴。同主题配对仍可能包含false negatives；去掉hard negatives减轻source bias却降低平均NDCG，删除bias投影也有切片退步，因此降低偏好不等于保持相关性、公平或答案truth。配对标注、训练/投影、重编码与索引回归都付费；条件证据或retrieval质量不稳时，保留原sampler/encoder与lexical/hybrid，source provenance继续拥有事实权限，不让几何方向替evidence签字。<!-- source-family:SF-2026-ARXIV-2604-06163 -->

固定分数接口后，多个 positive passages 的训练目标仍会重新分配更新责任：等权联合目标推动正例概率靠近均分，sum-marginal 更偏向当前高分正例，pairwise log-sum-exp 则给低分正例更强补偿。它们改变的是已标正例间的梯度权重，不证明标签同质、score 就是真实相关性，或增加正例总能提高排序。[多正例训练的有限对照](https://arxiv.org/html/2602.12727v1)中 recall 与 MRR 的最佳目标不同，更多正例也会退步；随机抽一个正例的预期 Single-LH 梯度并不等于一般 LSE-pair 目标，不能用 stochastic approximation 一词签无偏。标签来源/质量、负例池、温度、batch 和搜索/epoch 预算须一并保存，额外标注与训练另计；弱正例噪声、预算或排名回归时，保留质量筛过的 single-positive、原目标与 hybrid retrieval，答案支持另验。 <!-- source-family:SF-2026-ARXIV-2602-12727 -->

负例支持还取决于当前query的训练任务，而不只由同一次gather收到了哪些passages决定：混合检索、分类与聚类时，可让每个GPU的microbatch保持来源同质，同时只为检索query启用跨GPU的in-batch竞争，其他任务仍保留其显式hard-negative目标。[受限混任务训练分支](https://arxiv.org/html/2510.02294v1#S3.SS2)因此分开了本地组批与loss读取的全局候选人口；各GPU独立抽来源，不保证整个minibatch同source/task，更不保证每个异query文档都是真负例。应共同保存query任务/来源、正负关系、gather集合和逐query分母启用规则，不能因一项非检索任务出现就关闭全部训练目标，也不能把分类同类项直接当互斥的检索负例。有限综合成绩没有隔离这份gate的唯一因果，较高均值仍伴随retrieval切片反退，不证明复杂预训或合成数据普遍可省。负例检索评分、跨卡通信、完整embedding训练和各任务/索引回归均计费；任务标签、候选关系或质量预算失配时，保留显式可信负例、较窄任务池与已验encoder，不由来源同质或更大batch批准负例真值和通用检索收益。

<!-- source-family:SF-2025-ARXIV-2510-02294 -->

同一query的候选进入分母之后，还可先分开“可能不该被排斥”与“值得加大排斥”两种关系：先按positive与negative的当前相似度剔除疑似false negatives，再按query与剩余negative的相似度增加其权重。[RzenEmbed的受限分支](https://arxiv.org/html/2510.27350v1#S3)将资格筛选与hardness重权串接，阈值只是提名而非真实同义判定，也可能删掉真hard例；保留下来亦不证明语义不同。筛选所用encoder/positive、原候选及逐query排除集合、权重和task温度须共同绑定，指数重权与温度都改变梯度尺度，不把数学正温度当有限精度稳定或相关性概率校准。同类classification合池与同视频切片会改变竞争人口，不能靠更大batch或合并数据集自证负例正确。应独立比较筛选、重权与任务切片；原消融未隔离二者，整体平均改善仍伴部分模态退步，少量总榜领先不授普遍支配。全部清洗/recaption、两阶段及多mixture训练/soup、双侧编码/索引重建和独立旧域回归都付费；负例资格、尺度或净质量失配时，保可信显式负例、普通InfoNCE/较窄任务池和原encoder/index，不让几何筛选批准语义真值、旧索引兼容或最终答案支持。
<!-- source-family:SF-2025-ARXIV-2510-27350 -->

混合多种检索任务时，负例规则之外还可另设任务曝光controller：先用外部prober读取各任务的一小组正pair，随后改用上一epoch的encoder，按任务平均cosine经带温度softmax提出下一epoch采样比例，再由原对比目标训练。[GVE的受限调度分支](https://arxiv.org/html/2510.27571v1#S3.SS3)把表示生产者、对齐读数与数据分配分开；平均正相似度高不等正负margin、任务已掌握或前置技能成立，全部向量相近也能抬高它。提高温度只在同一组分数下使权重趋平，不保证变化中的每个难任务逐epoch得到更多曝光，也没有自动恢复依赖DAG。Prober/checkpoint、正pair来源与采样、任务集合、归一化、每epoch实际分数/温度/曝光和hard-negative制备须共同保存，不能只恢复encoder便续跑同一课程。评价应另核真实正负排序与每任务旧边界，诊断suite参与设计后也不自行成为独立泛化证明；有限平均改善仍有组合/视觉/长context反退。全部视频筛选/teacher描述、正pair重评、hardnegative检索、混合训练与跨卡、双侧编码/索引和留出回归均付费，小合成集不代表全部训练预算。对齐proxy、跨模态支持或净质量不稳时，保均匀/静态mixture、独立任务验收与原encoder/index，不由pyramid命名、较高正cos或一个macro均分批准顺序掌握、普遍zero-shot与兼容迁移。
<!-- source-family:SF-2025-ARXIV-2510-27571 -->

监督还应匹配目标概念的组合方式，而不只增加synonym、definition或hard negatives。[一个受限sentence-encoder对照](https://arxiv.org/html/2606.06994v1)中，同样的外延式监督改善部分intersective/subsective组合，却使relational组合下降，modal/privative未明显获益；更难负例也可改善pair discrimination而未改善检索R@K。这里ROC-AUC不是概率calibration，单backbone/seed主消融和合成/规则修饰词人口不授所有encoder的必要充分定理。应冻结监督来源、组合类型切片与ranking/discrimination两套目标，另核真实query与索引质量；负例制备、搜索、适配和回归都付费。目标结构、标签或排名不合时保留原encoder、较窄监督与已验收检索，不由几何变化或较高AUC批准全量重建。<!-- source-family:SF-2026-ARXIV-2606-06994 -->

当 relevance 有完全相关、部分相关与无关三个等级时，同一部分相关文档不必永远被标为 positive 或 negative：它相对无关项可提供正向关系，相对完全相关项又可承担负向关系。因此应把 grade、当前比较对与训练 stage 一起保存，而不让随机 in-batch 文档自动获得“无关”真值。[分级检索的受限训练](https://arxiv.org/html/2602.17654v1)先学习原始多正例关系，再用当前 encoder 的 ANN 候选经标注器重判，挖掘排名过低的相关项与过高的无关项；第二阶段保留原负样本，避免只追新 hard pairs 丢失旧边界。该角色变化不要求把等级间距当 cardinal utility，也不证明 cosine score 已校准。标注和离线评价共用 finetuned LLM、只有约30%评价 query 未在训练出现，部分增广虽改善平均指标却损伤分离度，故有限相同 backbone/dimension 对照和整套线上检索收益不能单授 grade/mining 因果。重标、ANN、两阶段训练与重建索引均计费；训练硬件、precision、batch 和完整服务 SLO 未披露。弱标签失配、旧支持遗忘或收益不足时，保留可独立核验的 binary/single-positive 标签、原负样本与 hybrid 检索，答案证据另验。<!-- source-family:SF-2026-ARXIV-2602-17654 -->

表示训练的负例也须检查信息来源捷径：自由生成的“难负例”可能只带有可辨认文风，使优化在区分generated/corpus而非相关性。可先分解query需求、针对一项作counterfactual，再以辅助entropy和来源概率质量平衡约束generated表示，query与mined路径从该辅助项detach。[受限检索对照](https://arxiv.org/html/2606.01304v1#S3)支持分开数据构造与优化纠偏，却不让LLM声明的需求违反变成真值，也不由高entropy认证来源互信息归零。生成、训练与重编码均付费；负例资格、域迁移或质量失配时保留可信mined negatives、原encoder/索引和独立检索验收，不让合成数据的流畅度代签有效监督。<!-- source-family:SF-2026-ARXIV-2606-01304 -->

从 dense encoder 转向 late-interaction，还要决定在哪个训练阶段让表示适配新的匹配目标，而非只换输出头再做一次 KD。[受限阶段与接口对照](https://arxiv.org/html/2602.16609v1)比较 dense 预训练后做多向量监督/KD，以及从更早阶段就训练多向量目标；完整多向量预训练有额外成本，局部残余收益又与训练规模混杂，不能据此宣称唯一必要路线。继承的 query/document prompt 与训练长度也属于接口：弱微调时保持原 prompt 有助局部结果，但更强、更长微调可适配新的 prompt，所谓隐式 query expansion 仍是猜想。选择应同时保存起点、各阶段目标/数据/预算、prompt 与长度；复用已训 dense 的成本不等于总生命周期免费，encoder 变化后的索引重建与回归也须付费。资源有限或旧检索已稳定时，保留 dense 起点加多向量监督/KD、原单向量/hybrid，而不是只为更高 BEIR 均值重做全部预训练。<!-- source-family:SF-2026-ARXIV-2602-16609 -->

小编码器也可不先取得query–document配对或teacher内部，而在raw text上直接拟合teacher的输出向量，再用投影进入同一坐标系；训练所得对齐才使teacher编码的文档可与student编码的query组成非对称检索，不是维数相同便可混用。[受限输出蒸馏对照](https://arxiv.org/html/2509.12539v1#S3)支持这种读侧选择，却不由平均向量误差保证所有近邻次序、新域或量化后无损。Teacher/prompt、student/pooling/投影、归一化与文档索引须联合版本化，分别验teacher–teacher、student–student和student–teacher的实际召回及分项退步；teacher预计算、蒸馏、索引驻留与全部查询费用仍计入预算。坐标、模型/语料变更或净质量失配时，保留原teacher双侧编码、重编码/双索引与已核迁移回退，不由小模型参数或局部CPU计时批准整个RAG更快。
<!-- source-family:SF-2025-ARXIV-2509-12539 -->

轻query与固定重gallery的兼容监督还可来自带身份的分组统计，而不为每份向量重建kNN关系：以地理位置将gallery向量分组，保同一图的重encoder输出为positive，用其它地点的均值centroids作负类bank，再以该地点内协方差提出额外正则。[一条受限非对称地点检索分支](https://arxiv.org/html/2512.13055v1#Sx3)把gallery/index冻结、group统计和query适配分责；GPS/位置group是额外监督，均值会丢模式，错误分组也会制造假正负。其Gaussian augmentation经Jensen得到的是可优化上界，不是原无限采样目标恒等；实际对角方差丢跨维相关，高方差更不天然等于无关光照/视点，不由惩罚该方向批准恢复了完整gallery语义。应共同保存fg/fq与aggregator、gallery向量/归一版本、地点分组/均值方差人口、温度/权重及索引，分验大模型双侧、轻query-固定gallery与各新地点切片。局部Recall@k提升仍有R5反退和距大query差额，阈值地点命中不等真实pose/导航安全；query编码的数倍时延差也不含完整检索、网络或边端执行。全部原fg预训/全gallery首次编码、GPS清理/统计bank与负类消费、fq训练/选参、版本刷新和独立检索回归均费；group支持、旧库兼容或净预算不合时，保原重query、逐样本teacher匹配、较窄已验bank与双索引/重编码，不由不改gallery、小query或短预处理时间批准终身零回填、任意异构兼容与全链净速。<!-- source-family:SF-2025-ARXIV-2512-13055 -->

训练小型检索表示时，teacher 还可以提供向量空间中的监督对象，而不只提供某个 query–document pair 的相关性分数。一条受限分支在已有对比目标旁，对 query、positive passage 与 hard-negative passage 分别加入 teacher embedding matching；hard negative 是可选输入，三对象监督只用于含难负例的高质量 fine-tuning 阶段，不反投到没有难负例的 noisy 预微调样本。难负例不仅决定对比排斥方向，它自身的表示也进入教师监督。这里改变的是训练信号的对象，不意味着 teacher 的空间已是任务真值，更不能让相近向量取得原文事实权威。工程上要共同保存任务前缀、正负例资格、teacher/student encoder、投影与索引 revision，教师变更后重新验收表示及检索消费。<!-- source-family:SF-2025-ARXIV-2509-20354 -->

这条分支还支付 teacher 编码、额外初始化训练、mixture 搜索与 checkpoint 选择费用；spread-out、维度截断和量化不能被合成一份无损保证。[有限配方与消融](https://arxiv.org/html/2509.20354v1)同时显示总体均值和子任务可能分离：较好的初始化仍有类别切片退步，简单 mean pooling 的均值较高，attention pooling 却能在 retrieval 切片更好；单独配方消融没有隔离三对象 matching 的全部收益。因此只采用这个监督接口，不把整套结果唯一归因它，也不外推跨teacher或生产SLO。教师几何、负例资格或任务消费不兼容时，保留普通对比训练、已验encoder/index与lexical/hybrid检索，用独立任务评价和原文支持核验决定是否替换。

教师若是 cross-encoder，上面的“分别匹配”就多了一条前提：它必须给出可用于监督两端的信号。直接拿学生查询和文档表示的联合变换去匹配教师的单个 CLS 向量，在 [EmbedDistill](https://arxiv.org/html/2301.12005v1#S4) 的一组对照中不如只蒸馏相关性分数。作者另训教师，分别从 query 与 document 的位置池化，并加上 token 重建辅助目标。这样得到的两个向量仍读取过整对输入，只是学生训练时的监督，不能拆成两个可独立调用的教师编码器，更不能直接拿文档侧去建可跨查询复用的索引。没有经过配对验证的两端监督时，可先保留分数蒸馏；索引是否能复用，则用部署时真正独立编码的路径单独验收。

混合不同任务预适配检索编码器时，参考目标也可以先按来源构造，而不直接复制原encoder的每份输出。一条受限分支将anchor与positive向量拼成关系表示，用冻结reference估计共同坐标及各source均值；只对主要变化方向中跨source偏移较大的部分生成软变换target，再以当前关系到该target的方向距离约束对比训练。这改变的是训练目标的构造与梯度入口，部署仍使用适配后的encoder；source标签、参考checkpoint、统计人口、坐标变换和正则权重共同属于训练产物，不由“任务不变”名称认证真实语义或噪声。<!-- source-family:SF-2026-ARXIV-2604-17257 -->

[REZE的必要方法与有限对照](https://arxiv.org/html/2604.17257v1#S3)支持这种source条件的固定target正则，不证明任意统计偏移都应消除，也不采用未明确clipping的精确收缩保证。直接target微调在部分切片仍较好，表示图和各向同性读数不能替代目标任务及原域回归；离线reference编码、统计分解、额外loss、调参和受影响索引的重建都计费，无部署模块不等训练免费。来源混合、表示目标或净质量失配时，保留原encoder、普通对比/teacher matching及独立索引验收，不把固定reference的几何当事实支持。<!-- source-family:SF-2026-ARXIV-2604-17257 -->

保留冻结 embedding 之后再训练小残差，也不等于保住所有未见样本的几何。一个受限分支从零残差初始化，在归一化表示上只对未满足 margin 的局部 triplets 继续施压，避免已经分开的样本持续扩大距离；容量与停止条件共同限制适配方向，却不让局部训练变成只影响这些样本。[EGA 的有限对照](https://arxiv.org/html/2605.05674v1)中，参数 Jacobian 的路径积分说明累计漂移仍依赖整条更新路径；它不是 input Lipschitz 或实际 AdamW 的无条件 OOD 保证，方向安全仍是作者 conjecture。ANN 相对当前向量的几何 recall 与语义分类/检索也须分开，部分 Food/CIFAR 切片弱于 frozen，四集最小值不认证任意新域。triplet、margin/容量搜索、训练及索引重编码全计费；原域、未见域或总预算回归时，保留冻结向量、普通适配或较小残差，不由零初始化和训练后少梯度宣称无遗忘。 <!-- source-family:SF-2026-ARXIV-2605-05674 -->

Teacher 的监督对象之外，负例采样还决定学生看见了 teacher 分数的哪一段。只取最高分 hard negatives，在资源有限且边界局部可靠时合理，却可能把蒸馏标签压到很窄的范围；一条[受限采样分支](https://arxiv.org/html/2604.04734v1#S3)在固定 retrieved+random pool 上统一取得并归一 teacher scores，按 quantile anchors 选择不同 negatives，再用 KL 或 MarginMSE 蒸馏。它扩大的是该 pool 的 teacher-score 覆盖，不是语义多样性、证据完备或答案真值；候选遗漏与 false negatives 仍须另核。有限 student 对照有 hard-top collapse，但 random 在部分预算/域同样或更好，不据此否定所有 hard mining。Pool构造、teacher标注、两阶段训练、索引重建与reader均计费；标签、预算或检索质量失配时，保留hard/random混合、原encoder/index与独立evidence gate，不由分数熵较高批准事实支持。<!-- source-family:SF-2026-ARXIV-2604-04734 -->

表示适配也不必直接在向量 similarity 上训练。另一条分支用 NLI 的 entailment/contradiction 构造改写偏好，在生成 policy 上做 reference-relative DPO，再读取固定 PromptEOL 模板末输入 token 的 hidden state 作为句向量；部署时不必真正生成解释。单向 entailment 不是双向同义，DPO 与 contrastive 共享 softmax 排名形式也不意味着梯度或几何等价。[SemPA 的受限 STS 对照](https://arxiv.org/html/2601.05075v1)支持候选 encoder 分支，但没有实际 RAG recall/answer-support 验收，部分生成能力退步，过强对齐也损表示质量。须共同保存训练人口、模板、checkpoint 与 readout，分别验句向量、真实检索和原生成切片，并计入索引重编码；证据或成本不合算时保留原 PromptEOL、专用 contrastive encoder 与 lexical/hybrid。<!-- source-family:SF-2026-ARXIV-2601-05075 -->

生成式训练得到的hidden state，也可以被另一个有监督的检索消费者读取，而不在部署时继续生成文字：对训练history取输入末位置的表示，按其真实next-item标签汇成候选原型，再以新history的表示做闭集排序。[一条受限解码替代分支](https://arxiv.org/html/2509.11524v1)可全局平均每个标签的全部表示，也可先取当前query的近邻，再在该局部支持内按标签平均；前者能预建，后者的候选与原型随请求变化。这不是原AR概率或beam排序的无损实现，没有训练支持的标签、空bucket和距离平票须另定规则，不能用几何相近补造新item。Checkpoint、输入模板、readout位置、标签分桶、距离与索引revision应共同保存，模型或训练人口变化后重编码并验收；不额外微调不等没有原训练与标签。稀疏/稠密切片和候选预算会反转优劣，少生成步骤也不抹建库、驻留、近邻搜索与逐query聚合成本。支持、质量或总预算不足时，保留有明确候选的全局读出、原文本生成及独立映射/排序，不把闭集命中率授予开放生成、冷启动或事实支持。

<!-- source-family:SF-2025-ARXIV-2509-11524 -->

对比训练句向量时，正对也不必由两次完整decoder编码取得：两次forward容易保留各自模板或扰动，却重复执行主体网络；另一条受限分支把文本及第一readout放在prefix，再接第二readout suffix，在同一causal序列中以第一向量为positive、第二向量为anchor训练InfoNCE，部署只取第二向量。第一位置看不到后缀，第二位置却能读取前缀与第一位置，因此这是不同可见支持的共享路径，不是两个统计独立视图，也不需要真的生成总结文字。[有限对照](https://arxiv.org/html/2505.00389v1)支持这个训练/读出接口，但模板、位置与attention范围同时改变，不能把收益唯一归给少一次forward；STS/IR局部反退，alignment/uniformity或谱读数也不签语义正确。应共同保存模板、mask、checkpoint、读出位置与正负对人口，另验false negatives、真实检索/原文支持及迁移切片，表示变化时重编码受影响索引；所报四4090训练时间/汇总显存不等每卡峰值、半数FLOPs或查询SLO。额外suffix、对比训练、选择/评价与索引迁移均付费，支持、质量或净预算失配时保留原双forward、已验encoder/index与lexical/hybrid，不由句向量分数批准答案事实。<!-- source-family:SF-2025-ARXIV-2505-00389 -->

缩短检索向量还会改变哪些约束被保留下来。普通 Matryoshka 训练让多个前缀都能做语义匹配，但带时间的问题可能同时需要“内容相关”与“在指定时期成立”；若时间信号被截在后部，短向量可能先丢掉时间条件。一个受限分支把每个可用前缀的前 $t$ 维留给 temporal representation，其余维度承载 semantic representation，并用语义投影目标与时间监督共同训练；这不是把时间简单加进文本，也不是声称所有前缀都具备同等信息。检索表示 owner 需要同时验收时间条件召回与一般语义召回，而不能把低维索引的体积优势直接当成质量优势。<!-- source-family:SF-2026-ARXIV-2601-05549 -->

时间监督的权重增加了新的取舍：过强会损害一般语义表现，过弱则不足以区分时间上错误的近邻。[时间优先前缀与受限评价](https://arxiv.org/html/2601.05549v1#S3)只支持其 LoRA 编码器、六类 temporal embedding models、所测时间问答与 NQ 对照，部分低维配置并不优于基线；它不认证文档时间戳、事件真实性或所有语料的时间推理能力。时间字段不可靠、工作负载不需要时间约束或语义质量退步时，保留普通语义/词法检索并显式过滤时间仍合理。表示训练、监督数据和索引重建也要计入生命周期成本，下节再处理表示实际引起的数据搬运。

时间偏好也可写入检索器的参数，而不在embedding里直接插一条时间轴：在共享base上按时期训练encoder，结合semantic目标、momentum reference与相对时间偏好，再把各period参数delta按给定系数组合。[受限TPOUR分支](https://arxiv.org/html/2606.17664v1#S3)插值的是模型权重，不是文档有效期或新事实；encoder/queue、period语料、系数与对应索引都须同版验收。隐含日期query实验按已知test-period选系数，并不证明系统会自动恢复目标时期；test评分选best-alpha也不是线上无oracle配置。答案包含于检索top10的gold和文档新增/修改时间只支持限定检索人口，不能认证断言有效期；多个时期仍有普通retriever更好，未来知识也需真实新语料。全period训练、各索引/多模型驻留、queue与系数校准及新旧日期回归均付费；时间、支持或语义质量失配时，保已验encoder、显式日期过滤与原文，不由delta平滑或timestamp准确率批准跨期无损和未来事实。<!-- source-family:SF-2026-ARXIV-2606-17664 -->

表示失配也可以在建索引之前作有限探测，而不只在最终检索失败后更换 encoder。一个条件分支为每个 retriever 构造固定知识图谱竞争池，以实体相关查询是否进入 top-k 的经验比例训练风险读出；再在文档中定位低分实体，补入外部知识的多个检索视图或单个合成视图。它把 **retriever-specific probe → entity selection → index augmentation** 接成可审计的写路径：竞争池、读出、实体映射、外部来源与新增视图都需共同保存身份，而原文仍保留为回读依据。这个比例只是给定探针人口下的可检索性，不能当真实 corpus/query 的失败概率，更不能认证外部知识真值。<!-- source-family:SF-2026-ARXIV-2602-09616 -->

[Argus 的必要对照](https://arxiv.org/html/2602.09616v1)限于固定 Wikipedia/Wikidata 探针及受测八个 retriever；合成视图在 Jina 的 ImpliRet 切片反而退步，多视图和合成单视图不等价。原实验没有控制相同索引膨胀下的随机或全实体增强，不能将全部收益归因于风险选择。探针训练、外部检索、生成、索引扩容与更新失效都增加成本；域迁移、实体误连或增强收益不稳时，保留原索引、lexical/hybrid 与显式 rerank，不让风险读出拥有证据 admission 权。

另一条分支不改 index，而选择值得加入 retriever 训练的合成 query。固定 encoder `φ` 后，用 inverse model 将 `φ(x)` 还原成 query `x̂`，再按相对往返误差 `1−||φ(x̂)−φ(x)||²/||φ(x)||²` 排序，筛选与 encoder 当前表示较一致的增强样本；这是训练数据 selector，不是文档真值、query 可回答性或“容易学会”的充分条件，零范数的实现 guard 也未披露。[RPDR v1 Eq8/9、§4.2–4.3 与 Appendix B](https://arxiv.org/html/2602.17366v1)用相同增强数量和训练设置的 Random 对照，在 PopQA 长尾上为74.5对66.8，但 frequent slice 为81.3对82.7，选择收益并不均匀；可重建问答与错误增强的反侧也不能组成完备的因果 factorial。证据限于 Contriever、T5-base inverse 与短形式单事实检索；复杂 multi-hop/long-form 未验证。生成增强、训练 inverse、重新编码与 retriever fine-tuning 都有成本，部署硬件、并发与 tail SLO 未由这些质量数字说明。域迁移或 frequent slice 退步时保留原训练人口、matched random/不增强基线及现有 lexical/hybrid 路线，不让 roundtrip score 获得 evidence admission 权。<!-- source-family:SF-2026-ARXIV-2602-17366 -->

无法取得私有大模型、或源文档不宜交给外部生成服务时，domain retriever的合成监督也可选择可自托管的小query producer：用少量任务相关的query–document示例规定search intent，再从源document生成query供encoder对比训练，而不是把这些query当作事实或直接交给reader的证据。[有限开放生成器对照](https://arxiv.org/html/2510.02241v1#S3)中3B级producer已能形成可用的局部检索工作点，说明不能把私有大生成器当必需条件；但更大producer、更多样采样和较高judge分数都未呈统一收益，encoder起点与筛选规则仍共同决定结果。部分test示例经过生成prompt影响训练数据，移除示例doc不认证全流程独立；无roundtripfilter的跨文结果也不授权删过滤或所有任务无损。生成器、fewshot/qrel来源、采样与每doc重复、检索encoder/负例及选模人口须分别绑定，全部生成、训练、筛选/评估和索引更新都付费；自托管不自动证明隐私、许可或全链更便宜。支持、权限或域内外质量失配时，保可信人工pair、原encoder/lexical-hybrid与独立原文核验，不由小模型参数量或局部均值批准通用替代。

<!-- source-family:SF-2025-ARXIV-2510-02241 -->

跨语言表示训练还要区分“以英语为 pivot”与“每种语言都可作为 anchor”。同一 translation group 的多语言正例可以共同约束表示，并用原 encoder 特征作漂移参照；但 translation equivalence 只是训练 proxy，不授文本事实或证据权限。[有限 multi-way 对照](https://arxiv.org/html/2602.21543v1)中，同 pair count 的多语行和双语行拥有不同 semantic instances/训练步数，部分语言与未训练语言退步，不能由几项收益宣布全部语言更好。原loss的denominator排除positive，也不能照称标准normalized contrastive likelihood。翻译、温度/正则搜索、encoder适配与全索引重编码都付费；需冻结translation group、anchor population与revision，在语言切片/迁移失配时保留旧双语训练、原encoder或lexical/hybrid路线。<!-- source-family:SF-2026-ARXIV-2602-21543 -->

混语库的改进还应沿翻译、encoder适配、first-stage召回与重排逐层验收，而不把一个后级分数当整条检索成功。可以将文档翻到pivot语言、用不同粒度的相关pair训练encoder，再让cross-encoder读候选；[受限CLIR对照](https://arxiv.org/html/2511.19324v1#S3)在重排前却将漏召gold强插入候选，因此这一结果只衡量oracle池中的排序，不能证明修复前级遗漏。训练按label拆分也不自动隔离同query/翻译组，短query、问答和真实混语文档须分别保人口；翻译与细粒度训练都有明显反退，不授全语种单调收益。小库exact搜索可以是合理基线，但归一完成timestamp不是同请求秒数，不能据此给出ANN普遍更慢的阈值。全部翻译/标注、训练/negative、重编码/索引、全部候选重排与原文支持核验都计费；组隔离、候选或净质量不合时，保原multilingual encoder、lexical/hybrid与分阶段实际召回，不让oracle排名、语言映射或局部时标签发端到端证据和SLO。<!-- source-family:SF-2025-ARXIV-2511-19324 -->

Late-interaction retrieval 又引入独立的 index budget。文档可以保存多个 token/patch vectors，以更细粒度匹配
query；直接保存全部向量提高表达容量，却扩大 storage、memory traffic 和 rerank cost。把一组 vectors 压成固定
预算的代表向量，改变的是 persisted index state，不会让 encoder 无需读取原始 document，也不会让 query-time
reader cost 自动同比下降：

```text
raw multimodal document
→ encoder produces token / patch vectors
→ budgeted compression builds index artifact
→ query late-interaction against compressed state
→ optional source dereference and reader verification
```

压缩率、encoder revision、vector budget、distance rule 与 reconstruction/selection policy 必须进入 index identity。
更小 index 用 recall、rare evidence 和 rebuild cost换容量；single-vector embedding 在吞吐与治理优先时仍合理，
full multi-vector index 在高召回和容量允许时继续成立。Multi-Vector Index Compression 的实验只支持特定模型、
数据集和 budget 下的 frontier，不证明 indexing path 或端到端 latency 等比下降。

多向量的条数也可以成为受训练的预算接口，而不只缩短每个向量的维度：在query与文档各自输入后追加learned tokens，以它们的表示做late interaction，再让若干嵌套条数前缀分别接受对比监督，才能在部署时选择较小的query/document向量集合。[一条受限前缀分支](https://arxiv.org/html/2509.18095v1#S3)支持这种表示与消费预算的交接，不表示任意旧多向量可直接截断，或更多向量对每个query都更好。两侧预算改变MaxSim的支持与求和尺度，分数阈值和融合也须重新验收；已存完整文档向量时可选较短前缀，若索引只保留短前缀，日后加长仍需额外副本或重编码、迁移索引，不能把无需重训写成无需重建。应共同保存encoder/adapter、读出token顺序、两侧条数与索引revision，并分别验收检索与最终原文支持。多预算训练、全部编码、向量驻留/换入、索引刷新和打分都计费，局部scoring延迟不代表全请求便宜；质量、索引支持或净预算不合时，保留已验单向量、固定预算的完整late interaction与lexical/hybrid，不由预算旋钮批准答案事实或生产SLO。

<!-- source-family:SF-2025-ARXIV-2509-18095 -->

索引里的视觉多向量还可在projector之后合并，而不改变encoder或MaxSim的消费接口：按feature与空间位置软分派到较少centroids，训练时用instance框约束跨对象混合，并只适配共享projector；部署去掉框，仍重新计算无标注分派。[受限检索压缩分支](https://arxiv.org/html/2607.04605v1#S4)因此把对象先验用于塑造将被压缩的表示，不是承诺平均后的向量保留所有未来query所需证据。框边界与background标签只是监督，软组也不是真实对象；OCR/稀疏文字可因预算下降而受损，较好局部定位不代原文支持。Projector变更后须重建相应图像向量与索引，框/训练、编码、合并及全部候选评分都付费，缓存向量和MaxSim微计时不等完整检索或RAG净速。查询域、细字或总质量预算失配时，保完整多向量、较高预算或原hybrid，并独立验真实检索与答案证据。 <!-- source-family:SF-2026-ARXIV-2607-04605 -->

检索码也可以由成对视图直接学出，而不只压缩已有向量或按语料分区：encoder后接逐bit logits，让一支阈值成硬码并stop-gradient，另一支保soft probabilities作BCE student，再交换角色；视图可来自同图增强、受监督class代表或配对模态。[CroVCA的受限分支](https://arxiv.org/html/2510.27584v1#S3)用这种方式绕过对硬阈值反传，但soft输出包含硬码舍弃的信息，不能把依赖soft变量的BCE直接叫两份离散码条件熵的上界。连续logit二阶矩的coding-rate正则与BN也不认证阈后码的真实entropy、bit独立/平衡或绝不collapse，应另验硬码占用、重复与真实检索质量。Encoder/hashhead、view/label关系、阈值与归一化、正则和BN状态，以及查询/库侧读出须共同保存；query保连续logits、database存硬码的asymmetric消费不同于两端XOR/popcount，若改对称BCE还可能要保全库logits，不能同时宣称只有b bits驻留。短码质量有backbone/bit/domain反退，维数压缩比例不代实际bytes或端到端速度。全部预训/embedding、跨view hash或LoRA训练、库重编码/packing/索引、连续query评分与独立回归均付费。标签、码占用、排名或净预算不稳时，保原连续向量、较长码/原量化与精排，不由较高coding rate、有限mAP或可视化批准语义无损、精确MI与普遍加速。
<!-- source-family:SF-2025-ARXIV-2510-27584 -->

训练短码时，噪声还可能先进入样本标签，再污染pair关系。可以比较一个样本的原标签与邻居标签聚合，提出样本重权，同时用标签集合的部分重叠程度，在同一pair上分配吸引与排斥的压力，而不把所有pair硬切成纯正或纯负。[一条受限跨模态哈希研究](https://arxiv.org/html/2511.07780v1)据此把样本可靠度代理、pair监督与最终二值consumer分开；邻域仍由模型表示和原噪声标签共同决定，局部一致可能来自共同错误，不能把权重视作已经校准的干净标签概率。

标签、邻居集合/刷新时点、重叠定义、连续训练状态与阈后码须共同保存；零范数、空集合和归一化失败要有明确处理，不能由相似性名称补默认。原印式中的分类标签/预测角色与量化惩罚方向并未闭合，不在这里发布精确训练配方；较高MAP也不反向证明每个loss按声称方式起作用。全部原特征、邻居查找、pair矩阵、训练/选epoch、库侧编码和独立相关性回归全付费，人工对称噪声不覆盖真实实例相关错标，码更长也可能退步。标签、邻域或净质量失配时，保可信人工pair、较简单加权/原连续表示与精排，不由邻居共识、少量bit和更好均值批准真实语义、所有噪声识别与端到端净速。

<!-- source-family:SF-2025-ARXIV-2511-07780 -->

若 dense 向量的存储和比较成本成为瓶颈，还有不同于 encoder 权重量化的表示分支：从语料向量建立多组随机空间划分，把文档表示为各树的 leaf index，query 仍经原 encoder 后映射到同一组叶子，以碰撞次数排序。压缩的对象变成由语料导出的 partition code，同时改变检索 score；它不是保持 cosine 的无损短码。采用这种表示时，encoder、corpus snapshot、划分树、query mapping 与 ANN index 必须绑定同一身份，语料或 encoder 变化后重新验证或重建；即便不做梯度训练，base encoder 和在线映射也没有消失。<!-- source-family:SF-2026-ARXIV-2601-09159 -->

更多树或更细划分增加码长、构建、全语料映射与查询成本，不能只报告压缩后向量大小。有限 CPU、两个高维文本 encoder 和静态语料实验支持这一可行分支，却在部分检索任务出现 nDCG 退步；索引搜索时间也不等于包含 query encoding 的端到端服务成本。应配对保存 dense 与碰撞度量的召回、排序质量和完整资源账，另验动态语料与 ANN 路径；不从随机划分直接推导叶子均匀、bit 独立或相关性层级保证。质量或身份不稳时保留已验收的 dense/cosine、hybrid 或其他压缩方案，不以较短 code 取代相关性门槛。

同一 compressed code 的 nearest-neighbor fidelity，还不足认证远尺度 group、theme 或 deletion 消费者。[LAQ 的受限证据](https://arxiv.org/html/2611.08341v1#S3)要求按实际消费者分别测近/远 rank 与原始支持；只对近邻 rescore 不能修复 stored code 的全局几何。无监督 rank-hinge 是一种有损替代，局部 Lipschitz 诊断也可退步，52 runs 不等52独立 memory populations；训练/索引、各尺度查询与原始支持回归均计费。消费者或支持失配时保原 dense 表示/回读，不由局部近邻保真授权删除真值或全记忆无损。
<!-- source-family:SF-2026-ARXIV-2611-08341 -->

压缩预算也可以进入 encoder 的训练消费者，而不只在固定表示上选代表向量：先按当前 document 向量分组或聚类，在原向量上取组均值，再用压缩后的 MaxSim 分数消费 teacher 排名目标。聚类 assignment 可以由 detach 的表示计算，但均值仍从原计算图读取，因此梯度能塑造 encoder 的可聚合性，并不等于对硬聚类本身求导。[受限 pooling-aware 对照](https://arxiv.org/html/2607.06036v1#S3)还在 batch 间抽取不同 pool factor，让一份表示服务多个建库预算；这不免每个预算的 index identity 和重编码。继续训练却不施 pooling 可破坏原有压缩兼容性，而多 factor 训练也不保证未压缩、所有域或每种 pooling 都更好；小模型、选 checkpoint 与有限单次训练不授普遍无损。Teacher/负例制作、训练内聚类、所有 factor 与方法回归、建库刷新及原文/reader 核验全计费，向量数减少不是实际 bytes 或端到端 QPS 等比收益；质量、可重建性或净费用不合时，保较大预算、原固定 encoder/static pooling 或完整多向量分支。<!-- source-family:SF-2026-ARXIV-2607-06036 -->

当在线只允许一个 dense document vector 时，还可固定原 encoder，训练另一个 policy 为各 token/patch vector 作 binary keep/drop，再对保留向量取 mean；训练时以文档表示反向检索它的合成 query 集合，将对应 query 的 NDCG 作为选择 policy 的相对 reward。[这一 ranking-trained pooling 分支](https://arxiv.org/html/2601.07125v1#S3)改变的是最终单向量 artifact 的支持选择，不是给 encoder 的全部能力或任意 query 作保证；它也不同于按原 MaxSim 的胜出频率分配多个代表槽位。合成 query、policy/GRPO 训练和索引构建都需计费，vector count×dimension 的减少不是实际 bytes、QPS 或端到端 RAG 加速。三视觉 document encoder、四 ViDoReV2 域的局部结果不能覆盖 rare intent 或分布迁移；原表的相对/绝对百分比和部分 Max-pooling 均值存在口径冲突，不用于普胜结论，empty mask 与 query pooling 的完整接口也未披露，不能补成部署 recipe。质量、预算或边界不满足时保留 static pooling、完整 multi-vector 与 source dereference，不能由训练 rank 更高授最终答案支持。<!-- source-family:SF-2026-ARXIV-2601-07125 -->

固定向量预算还可以按**查询实际需要哪一个 patch**分配，而不只按文档向量的几何密度重建。先用离线 query tokens 估计原始 MaxSim 的胜出频率，将它作为 source marginal；再以 target-balanced 的熵正则 transport 把重要源向量软分配给有限代表槽位，随后用 Lloyd readout 生成压缩向量。在线仍执行固定 compressed MaxSim，不逐次查询重建索引。这把需求校准与在线评分分开：使用 1,000 个 query tokens 可能只对应几十个查询，其分布、backbone 与 encoder revision 必须进入校准及 index identity。<!-- source-family:SF-2026-ARXIV-2609-21018 -->

需求加权增加 query-token 校准、源×槽位 transport 与 readout 成本；软计划的平衡也不保证最后硬 cluster 等大。[MAGIC 的 Proposition 1](https://arxiv.org/html/2609.21018v1)只在 unit document vectors、query norm 不超过 1 且使用真实 population 胜出概率时，约束期望的正向 score decrease，不约束绝对评分误差、分数虚增、排名或召回。估计需求可能漏掉 rare intents，换 backbone 要重建；受限 ColQwen2.5、2,000 页、单 H20 的穷举实验在较宽保留向量预算下仍有切片反退，per-page 构建成本也不能冒充全局字典或端到端 RAG/QPS 成本。验收失败时仍应恢复更大预算、完整多向量索引或 source dereference，而不从这一上界推导任意 query 的证据保全。

Index budget 之外，late interaction 的聚合器也决定训练信号流向哪里。Hard MaxSim 对每个 query token 只把直接梯度送给得分最高的 document patch；短且目标明确的文档中，这种稀疏选择有利于区分，但更多 patch 或定向 hard-negative spike 会增加偶然极值占据最大值的机会。Top-k 平均可分散梯度，却仍可能让整个 top-k 被 spike 占满；更平滑的 softmax 也可能稀释有效关系。因此 pooling 必须连同训练目标、长度切片与定向/随机干扰对照验收，不能单独按梯度均匀程度选优。

[Spike Hijacking](https://arxiv.org/html/2604.05253v1)在受控合成训练中观察到最平滑版本质量反而最低；真实 ColQwen2.5 的 160-query 对照仅在推理时替换聚合器，没有分别重训，也没有测生产攻击频率。它支持这一稀疏性与鲁棒性的条件取舍，不要求所有多向量索引弃用 MaxSim。<!-- source-family:SF-2026-ARXIV-2604-05253 -->

Late interaction还应把“哪条证据胜出”与“胜出后贡献什么符号”分开。普通MaxSim可有负分，却不等于能在任意固定稀疏编码预算下精确复现全部有符号内积；[受限Signed MaxSim构造](https://arxiv.org/html/2607.05803v1#S3)先按未乘符号的匹配分选择document向量，再把query与该winner携带的符号乘回贡献，不能将符号先乘进每个候选再取最大。其精确恢复依赖特制坐标、零项和不受固定bit预算约束的实数构造，不是语义否定或三维压缩保证；实际学习的连续权重又是另一参数化，匹配并列时的winner/sign规则也须明确。Scorer、符号/权重producer、归一与tie规则应进入index identity，改变聚合后重新验证候选覆盖、排除条件及ANN/压缩兼容性，不能沿用旧MaxSim的加速承诺。额外权重网络、重训/重建、穷举或新索引与最终原文/答案核验均付费；负条件、召回或预算不稳时，保已验MaxSim/hybrid、显式字段过滤与原文复核，不由更好的合成排序批准真实逻辑满足、证据反驳或服务净速。<!-- source-family:SF-2026-ARXIV-2607-05803 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2609-24322:start -->
这个 margin 合同也要延伸到**检索 encoder 的权重量化验收**。分类准确率接近原模型、权重重建误差很小，仍不能保证检索排序稳定：分类训练往往把正确类与其他类拉开，检索的第一名和第二名却可能很接近；量化使 score 小幅移动，就足以让不同文档占据 top-1。若每个候选 score 的误差不超过 `ε`，原第一名与第二名的差距严格大于 `2ε` 时，原唯一 top-1 对该误差预算稳定；恰等于 `2ε` 时最坏可变成平票，返回身份还取决于 tie-break。差距更小只说明**可能**翻转，不等于必然检索错误。

因此上线同一 retriever 的低精度版本时，应固定 query 与 corpus，并分别版本化全精度/量化 encoder、document embedding 和 index artifact，再配对比较两条路径的 top-1 身份、相关文档留存、gap 分布及聚合 nDCG。身份翻转不是质量损失的同义词，但均值 nDCG 接近也可能掩盖部分 query 丢失原本相关的首位证据。若风险集中在大量小 gap query，按逐层 gap 敏感度分配 bit 可以作为统一低比特之外的分支；代价是全精度参照、校准样本、逐层试量化和更复杂的执行计划。把小 gap 请求一律送回全精度也会损失量化收益，且校准阈值依赖查询与语料分布。这里讨论的是 **encoder weight-only PTQ**，不是索引中已存 embedding 的压缩；现有作者实验未证明 ANN、动态 corpus、不同硬件或生产 SLO 下的普遍收益，简单且 margin 充足的检索仍可保持统一精度和常规 top-k。<!-- source-family:SF-2026-ARXIV-2609-24322 -->
<!-- semantic-body-binding:SF-2026-ARXIV-2609-24322:end -->

Encoder 的执行精度与索引向量的存储精度还可同时训练，却不能合成一个“低 bit”指标：前者约束权重和中间计算，后者决定 query 与文档最终如何比较。[受限 embedding 分支](https://arxiv.org/html/2606.25674v1#S3.SS5)在同一 checkpoint 上，把多种输出码各自重建后参与对比与相似度蒸馏，让模型提前接触不同存储噪声，而不只在部署时压一次向量。码字、每向量 scale、归一化与实际 similarity/index 读口应共同版本化；三值权重不意味着两 bit 输出也用同一字母表，名义位数也不包含全部元数据或 ANN 成本。更高压缩仍会损伤细粒度检索，平均任务分接近原模型不能代逐 query 相关证据留存。Teacher、继续预训、多精度训练、重嵌入/建库和在线编码均计费；码协议、召回或净预算不合时，保原向量、较高输出精度与已验 encoder/hybrid，不由 CPU 编码吞吐或小文件批准全检索净速与语义无损。<!-- source-family:SF-2026-ARXIV-2606-25674 -->

### Embedding PTQ 必须绑定 Model Family 与 Retrieval Task

相同 bit width 或 reconstruction error 不会跨 embedding family 保持相同 retrieval quality。量化 policy 必须绑定 checkpoint、module、group size、precision、corpus/task 与目标 Kernel；重构误差只能在同一设置内筛选，不能直接充当跨模型 allocator。<!-- source-family:SF-2026-ARXIV-2609-16391 -->

作者的五个 checkpoint、四个 family 和三个 corpus 未覆盖完整 MTEB、整数 Kernel latency，也没有实现 mixed-precision allocator。因此分层混合精度是待验证的设计选项，不能据此声称已获得部署加速；错误策略可能造成 retrieval collapse。失败时回到已验证的 INT4/FP 或更高精度基线，in-domain distilled student 也须另验 OOD 质量。量化表示与执行成本的通用机制见 [Ch49](../part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速)。

### 多向量检索的数据面要避免搬运高精度向量

多向量匹配需要细粒度表示，却容易让 CPU 驻留的高精度向量在每次查询时跨总线搬到 GPU，计算加速最终被数据移动抵消。异构执行可以让 GPU 常驻低精度 codes 做 candidate generation 与过滤，再由 CPU 上的高精度数据完成 refinement，并重叠两侧计算。它以额外副本、量化误差和一致性管理换取低延迟；验收必须在相同 recall 下报告 host/device memory、传输量、QPS 与尾延迟，不能只比较 kernel 时间。
<!-- source-family: arxiv:2608.23553v1; semantic-body-binding: heterogeneous-multivector-retrieval-data-plane -->

如果不想为每篇候选回读全部 token 向量，也可以把首阶段取回的匹配直接交给评分器。[XTR v1](https://arxiv.org/html/2304.01982v1#S3)让训练就适应这一步 token 检索。线上对某个查询 token，若候选文档没有匹配 token 被取回，就用该查询 token 在全库检索返回的第 `k'` 名得分估补；这不是该文档的精确 MaxSim，也救不回完全没入围的文档。MS MARCO dev 的[同表对照](https://arxiv.org/html/2304.01982v1#S5.SS2)中，采用此阈值的 T5-ColBERT 与 XTR 的 MRR@10 为 27.7 和 37.4，XTR 不做估补为 22.6。应把编码器、索引、候选预算和补分规则一起验证；阶段 FLOPs 不含全部编码、索引搜索、搬运和读取成本，不是墙钟。召回或净收益不合时，仍可保留完整向量精排。<!-- source-family:SF-2023-ARXIV-2304-01982 -->

为什么补第 `k'` 名的分？设查询有两个 token，文档甲因第一个 token 得到 0.9 分而入围，第二个 token 在全库的精确前两名都是别篇文档中的词，分数为 0.8、0.6。于是甲在第二个 token 上的最高分至多为 0.6。[XTR 图 3、式 (6)](https://arxiv.org/html/2304.01982v1#S3)用这个边界估补，两项取平均得到 0.75；若回读甲才发现其第二项实际上只有 0.1，完整均分便是 0.5。省去回读的代价是可能抬高弱匹配。若前两名本身来自会漏项的近似搜索，0.6 甚至不再保证是全库意义下的上界。

当 late interaction 的候选已经确定，评分本身仍可避免物化 query-token×document-token 的完整相似度矩阵：将多个 query token 与文档 tile 放进 SRAM，沿 feature 维分块时先累计完整 dot，再对文档 token 取 max，最后对 query token 求和。三种归约不能交换；对各维局部 max 再相加，会拼出一个不存在的最佳 token。若索引存 PQ codes，还可先为 query 与各子码本建查表，再在评分中融合 lookup、子空间求和与 MaxSim，而不是把全部向量恢复到 HBM。

把点积拆成两块就能看出为什么。固定一个查询 token，两个文档 token 的分块贡献分别为 `(4,0)` 和 `(0,3)`。先按 token 求完整点积，再取较大者，结果是 `max(4,3)=4`。先在每块取最大值再相加却得到 `4+3=7`，因为第一块选了前一个词，第二块选了后一个词。可以跨文档 token 分批更新最大值，但参加比较的必须是同一个词已累加完的分数。

[TileMaxSim 的受限评分对照](https://arxiv.org/html/2606.26439v1)支持上述布局与消费接口；PQ 分支精确消费的是重建后的向量，不保证原向量排序，FP32 累计也不是逐 bit 重放。理想 I/O 计数不证明不同 program 的 query/codes 真只从 HBM 读一次，小候选已有基线更快，候选人口不同或大型 pipeline 估算不能拼成普遍端到端倍率。LUT 构建/驻留、encoder、候选生成、Top-k、传输、码本/索引更新与完整质量回归都付费；应绑定原长/mask、量化和 scoring revision，容量、召回或净请求收益不合时，保完整向量评分、成熟小候选 kernel 与原检索路径，不由融合批准无损压缩、零索引费或服务 SLO。<!-- source-family:SF-2026-ARXIV-2606-26439 -->

如果多token文档仍装不进内存，还可保留完整token vectors在磁盘，先由受训的sparse lexical encoder用倒排表筛出少量页面，再做late interaction。布局不必只跟随几何近邻图：按同一sparse表示将页面聚成较均衡的块，尝试把经常一起入选的候选放近；查询时比较整块顺序读与指定页面零散读的估计时间，按实测顺序/随机吞吐选择粒度。[受限文档检索对照](https://arxiv.org/html/2606.19960v1#S6)支持这条filter—layout—load耦合，而不是证明任意候选分布下整块或逐页永远更好。

这把全token驻留换成sparse索引、离线双表示/聚类与在线I/O；first-stage漏掉的页面不会由后续MaxSim找回，融合分数也可能降低某些recall切片。Block命中率、页面token长度与真实storage改变后要重新校准，平均bytes/rate模型不覆盖seek、cache、并发及最坏memory。筛选encoder、token encoder、块映射与索引应共同绑定版本，完整query编码、模型驻留、缓存、构建/重排与最终reader费用另计；作者检索段的memory/latency未清齐这些边界时，不写成整机或完整请求倍数。小语料可驻内存、更新频繁、召回或净费用不合时，保留内存多向量、较简单过滤与完整token精排，而不以少读磁盘批准证据充分性。

<!-- source-family:SF-2026-ARXIV-2606-19960 -->

压缩码的恢复也可把“控制后续码本的状态”与“累计重建的数值”分开：让同一index同时选base码字与expert向量，先对已知indices做lookup和前缀累加，再并行构造各步动态码字。[受限embedding量化分支](https://arxiv.org/html/2605.14359v1)只消除这条decode依赖，编码仍串行，码字、expert网络和临时状态也不在每向量的字节数里。它未验证完整多向量RAG；重建MSE、近邻recall与最终答案须分验，主质量配置与最快计时配置也不能混成一个工作点。批量decode提速不保证单query或总请求更快，数据漂移、质量或完整费用不合时保留普通PQ/RQ、原向量精排和原索引，不由共享index或MoE名称签发无损压缩、免费routing与生产SLO。<!-- source-family:SF-2026-ARXIV-2605-14359 -->

保留原始 token identity 的 ColBERT 一类多向量表示，还为索引构建提供了比通用向量更细的结构。全局 k-means 在分布较均衡时简单直接，却可能让高频 token 主导重建误差，使稀有匹配词分到过少 centroid。一条受限分支先为极低频 token 保留小额容量，再按频次平方根与组内语义方差分配剩余预算，施加上下界、协调总额后分别聚类；它改变的是码本预算的分配目标，不是证明稀有 token 一定更相关。更多细粒度 centroid 可由图索引寻找，并通过倒排文档列表近似累积各 query token 的 MaxSim，只让截取后的候选读取 residual；refine 时将同一 PQ code 对所有 query tokens 的查表值连续排列，以减少零散读取。<!-- source-family:SF-2026-ARXIV-2604-28142 -->

这种联合设计将一部分在线 token 计算转为离线分组、更多 centroid 与图状态，也引入 tail 阈值、预算分配及候选截取误差。聚类更快不等于总索引更小，centroid-only gather 也不等于精确完整 MaxSim；编码器、tokenizer、码本、residual norm 与图须保持一致，并在相同检索质量下合计构建、驻留、查询与后续 reader 成本。[受限聚类与检索对照](https://arxiv.org/html/2604.28142v1#S3)仅覆盖 ColBERTv2、MS MARCO/LoTTE、64线程聚类与单CPU核检索，不授 GPU、并发尾延迟或更大语料保证。分布迁移、长尾召回或存储预算失配时，保留全局聚类、较小码本或更完整的token-level refinement；相关性仍不能替代答案证据支持。

## Online Retrieval Pipeline

```text
user/task state
→ query construction or decomposition
→ authorized candidate retrieval
→ hybrid fusion / filters
→ rerank
→ dedup/diversify
→ context packing
→ generation with citations
```

Dense retrieval 擅长语义相似，lexical retrieval 对 rare identifiers、code symbols 和精确词更稳。Hybrid retrieval 常更鲁棒，但增加融合和调参复杂度。

检索和生成各有独立后端时，单轮请求按阶段串行最容易保证输入完整。多轮 RAG 如交替生成查询和查库，两个后端的最佳批次往往不同：长索引扫描会堵住后到的短查询，而生成可以在每个 Decode iteration 接收已经就绪的其它请求。可把一个检索阶段拆成按预计耗时分组的索引簇扫描，让 CPU 批量处理一组 ready 扫描，同时 GPU 推进没有依赖这些结果的生成子阶段。这里复用的是异构排程，不是让生成跳过依赖：同一轮检索仍要按原约定聚合结果；若提前用局部结果试算，只有最终检索结果与该生成实际使用的结果一致时才允许提交，失配就丢弃试算并重新生成。

[HedraRAG 的受限对照](https://arxiv.org/html/2507.09138v1#S4.SS2)使用 EPYC 与 H100 上的 IVF 扫描和有限检索工作流；单独检索阶段的计时不是端到端收益。分片会增加调度、合并与中间状态，试算还可能占掉其它请求的 GPU 容量；原文式 (1) 的开销符号也与将其视为代价的文字不一致，不作为生产选参公式。应将检索覆盖、生成使用的证据、完整请求耗时与失配重做一起检查；检索阶段短、搜索不能可靠恢复或净收益不足时，保留序贯阶段和原检索路径。<!-- source-family:SF-2025-ARXIV-2507-09138 -->

### 先确定检索域与信息需求，再改变查询表达

沿开篇的服务超时例子，原问题可能同时包含服务名、环境、时间和“排除客户端重试”的约束。Query construction 应保留这份原始需求：scope 决定在哪些获准语料中找，rewrite 改变怎样找，filter 执行能被验证的条件。若先在错误环境的文档上扩大同义词，可能提高主题召回却降低适用性；若把软相似度当硬排除，又会在排序开始前删掉真正证据。固定原 query 与语料的直接检索仍是最清楚的基线，只有明确看见哪种遗漏后，才增加对应控制。

检索域本身也是一个独立旋钮：在错误的语种或区域语料里反复改写query，仍可能只得到主题相关却不适用的证据。一条[受限多语检索分支](https://arxiv.org/pdf/2604.25676v1)让planner分别提出corpus scope与查询表达，再用证据critique决定是否重选语料、改写或停止；同一英文问题可以指向不同地区，因此语言匹配不是culture真值。Corpus选择仍受原权限与来源身份约束，critic给出的相关、适用与充分性分数也不能代替原文支持。作者在13语言Wikipedia与两个文化MCQ任务上给出分步对照，但额外大模型critique/多轮检索未与固定路线严格同预算，最终同为top-5不代表中间成本相等，也未验证开放问答。它支付多索引、scope选择、critique与全部重检索，语料缺证时再改query也无法补出事实；scope含糊、critic共错或收益不足时，保留固定已授权语料、原query/有限多改写及独立原文核验，不让地域标签或自动停止签发正确答案。<!-- source-family:SF-2026-ARXIV-2604-25676 -->

Scope 不能只从问题出现的地名集合推得，还应解析哪个地点承担当前服务的控制角色；居住地、车辆注册地和服务发生地可同时出现而指向不同规则。应将 action/scope 选择、过滤后证据存活与子集内排序分别验收：正确 metadata 的 oracle-filter 收益，不是实际 router 的收益，空候选也不能因没有返回错域文档而算安全命中。[GovTrust的受限诊断](https://arxiv.org/html/2610.32608v1)中，原模板下正确路由掩盖了这一差别，已知规则的否定、纠正及无关地点/日期扰动却可先抑制检索或误删目标，后继 reranker 无从恢复。另一条独立失效面是零词重叠的 sparse 候选仍以 ID 破 tie 后参与融合，即使 scope 正确也会污染跨语排名；修正该分支不修复 router。两类检查均须保留无回答、错域和正确路由后仍排错的分母，而不是只报条件内 rank。该小型共编目录和事后具名扰动不是持出用户流量，也未独立验法律或阿语标签；路由、索引、复核与重检索皆有费。控制角色含糊时应澄清、保留多 scope 的获准取证或回到已验路线，不让完美模板分数批准硬过滤全部新问法。
<!-- source-family:SF-2026-ARXIV-2610-32608 -->

#### 反馈改写要保存被复用的判断，而不只保存最新文字

在固定语料内，改写还可由一个累积的相关性反馈池驱动：每轮只给当前Top-k中新出现的文档按原问题评分，保留已评文档及等级，再据此生成下一轮扩词；检索消费原问题与本轮扩词，不把已过时的历轮文本一直叠上去。已评标签复用节省调用，却把judge错误留在后续条件里，原问题不变并不证明评分正确或永远无需重验。[受限反馈对照](https://arxiv.org/html/2606.13905v1#S3)以满分、少新文档或轮次上限停止，但饱和只是停止这次探索，不是语料已完备、答案已支持或最后一轮最好；若干数据集后续轮次反退。直接基线的生成配置相近，不代表额外改写、评审与串行检索已经等总预算，也不足将收益唯一归给反馈设计。应共同保存原query、corpus/retriever、已评池、judge、当前expansion及停止原因，另验真实相关性与答案支持；评分漂移、质量或全费失准时，保留原query、预算化多改写/固定融合与独立原文核验，不让反馈自评签发充分性或净加速。<!-- source-family:SF-2026-ARXIV-2606-13905 -->

多模态反馈还要声明它来自真实用户、当前候选还是离线生成资产：可以先为全库图像生成短caption供query更新，再以patch-word cross-attention的局部表示提出正负方向，而不只按完整候选embedding扩词。[A Little More Like This的有限对照](https://arxiv.org/html/2511.17255v1#S3)将这些代理与含gold图像其余caption的显式反馈上界分开；低attention不等真实无关，生成caption也可能漏掉目标、使后续query漂移。原query、候选图/区域、caption与encoder/反馈版本应共同保存，冻结主encoder不保证新反馈模块不会退化。全库caption/编码、反馈模块训练、每轮检索与独立原图回归均付费，含gold的模拟收益不代真实交互；相关性、用户意图或净预算不合时，回原query/原图、较少轮次与真实反馈，不由更像候选的向量批准新证据或全部语义保持。

<!-- source-family:SF-2025-ARXIV-2511-17255 -->

改写的候选单位还可以是从当前语料提取的策略，而不只多写几句同一query。先按retriever表示探索文档类型，将代表性片段交给proposer/judge，形成有限的表达策略集，再由原query选择策略，结合初次检索作一次扩写。[受限corpus-grounded分支](https://arxiv.org/html/2610.33768v1)由此让“求解这道题”与“表达目标语料中的定理/语法等内容”成为不同目标；judge说覆盖某cluster，只表示生成风格匹配提案，不认证相关文档齐全或推理轨迹真实。策略、语料/embedding、router和PRF来源须一起版本化，原query仍保留；更多策略也可能使检索退步，离线bestskill与全候选gold反馈不是线上能力。挖掘、聚类/编码、route/改写及后续取证均付费，局部rewrite时间与未显著差异不证明净收益或等效；语料变化、路由失准时保原query、generic改写或有限多路融合，继续独立核原文支持。<!-- source-family:SF-2026-ARXIV-2610-33768 -->

跨语言改写还要把翻译与扩写当成两次有顺序的变换：先翻译再生成pseudo文档，与先在源语言扩写再翻译，会改变词汇和主题；把pseudo单独检索，与保原query一起检索也不等价。[受限稀疏CLIR对照](https://arxiv.org/html/2511.19325v1#S3)中，pseudo-only可低于原query，Hit与MRR最优配置又不同，少量本域SFT改善还伴另一域全面退步，因此应逐语言/题型/顺序保存原query、两步产物、prompt与BM25消费规则。Pseudo是候选表达，不是真实source；缺翻译-only与源语扩写中间对照时，整体增益也不能唯一归因扩写。全部生成/微调、额外tokens/索引和跨语faithfulness/召回回归均计费，较小producer不自动使全费更低。语言漂移、保真或净质量不合时，保原query、已验单步翻译和有限多路融合，回原文核支持，不由更长文本、CoT或单域较高Hit批准事实真值、dense检索收益和通用正迁移。<!-- source-family:SF-2025-ARXIV-2511-19325 -->

跨语失败还应把查询语言与支持文档语言作为两个独立轴：即使多语encoder能编码两者，正确文档也可能在跨语排名阶段丢失，后继reader无从恢复。[英阿合成QA的受限对照](https://arxiv.org/html/2507.07543v1#S3)分别检查retrieval、rerank与generation，在两语均匀人口试每语固定配额；这不是任意语言分布下的最优分配，知道正确文档语言的oracle也只能诊断。条件Hit不等全请求正确率，基线、两语索引/配额、reranker和reader须共同保存。造数据/判分、两路检索与完整重排生成均付费；语言比例、来源或净质量失配时，保原query、可信翻译/有限融合和独立原文核验，不由语言平衡或局部分数批准完整跨语grounding与净速。
<!-- source-family:SF-2025-ARXIV-2507-07543 -->

Query-side 也有一个容易错位的选择：同一 information need 可以写成多个 query variant，但服务端往往只能按预算先选一个执行。离线检索分数更高的改写不必给出更有用的答案；因此选择器要冻结原问题、候选改写集合、目标 retriever/index 与后续 reader，在真实执行前用受限 query 特征提出 variant，再分别验收排名／召回和答案支持／效用。它只拥有查询表达的 proposal，不因预测分数高就替检索结果赋予事实权威，也不能把 oracle 最优改写当成线上可得输入。<!-- source-family:SF-2026-ARXIV-2604-22661 -->

这条分支可能省去并行执行全部改写，却增加 predictor、训练标签和错误选一的机会成本；若选择器本身比多路检索更贵，或答案需要互补证据，就应回退固定 query、受预算约束的多改写融合或直接取证。受控 TREC-RAG 2024 的 BM25／dense、top-5 reader 与 nugget 评价显示，nDCG-optimal 的 variant 与答案效用可错位，甚至不保证优于某些简单 pre-retrieval predictor；但它没有给出匹配完整生成成本的生产比较，也不证明某一种 QPP 策略普遍最优。Document-side 结构修复与 answer-side 证据核验仍由各自 owner 承担。

当改写器要持续训练并接入固定排名系统时，reward不仅要写“相关”，还须绑定实际消费者的打分器、模态覆盖与融合规则。一条[受限生产改写分支](https://arxiv.org/html/2606.14127v1#S4)用部署ranker为全部候选评分，再只选小pair子集作梯度更新；phase内重用减少同步与梯度人口，却不减少全部reward调用，也把旧策略与旧评分来源留在训练身份里。同打分器或相似融合代数仍不等用户意图真值，长度cap还可让评分看不到超长生成，因此reward、实际终止/长度及独立效果须分验；换ranker后应重建可比评分，不由成对均分自动认证无漂移。近线cache miss回原query路径只保护可用性，hit后新增召回或乘性因子仍可改坏原排序，保留旧signal不等质量无损。候选生成、全池评分、pair训练、cache刷新与各排名阶段/真实效用回归均付费；评分身份、上下文或质量失配时，保留原query/已验ranker、冻结更新或撤销新增信号，不让自动promotion与高proxy reward自行批准上线。
<!-- source-family:SF-2026-ARXIV-2606-14127 -->

若预算足以执行多条改写、却不足以昂贵重排全部结果，还可先合并原query与改写的检索池，用少量已评分文档拟合轻量surrogate，再逐批选取高预测候选交给固定teacher；teacher始终按原问题评分，避免直接把改写意图当相关性标签。这是有限候选池中的调用分配，不等开放式探索或答案事实核验。[ReformIR的受限对照](https://arxiv.org/html/2605.00560v1)实际采用greedy预测选择，没有UCB便不能继承一般bandit保证，池外遗漏与teacher盲点仍在。改写、各路检索、feature/RM3更新与全部teacher调用均计费，更少reranker调用不必有更低全链时延；池支持、surrogate或净预算不稳时，保留原query、固定融合及已验reranker，并独立核对原文支持，不让预测相关性签发正确答案。<!-- source-family:SF-2026-ARXIV-2605-00560 -->

固定池之外还有一条替代分支：先以文档间的表示相似构建近邻图，再用当前reranker给出的相关性次序选择下一待展开节点，把其邻居加入候选并重新排序；昂贵读出因而参与发现下一批文档，而不只给初始top-k排次序。[受限图搜索对照](https://arxiv.org/html/2509.07163v1)支持这种导航与语义读出的交接，但文档相似不保证相关文档沿可达的单调路径分布，扩大seen人口也可能只是看见后仍选错。应绑定原query、语料/图与embedding版本、起点、frontier和listwise窗口/截断预算，分别验收已见、已选与最终答案支持；所见文档数不等API调用或tokens，同一文档可被反复滑窗读取。较大预算仍有任务反退，有限子集的起点/encoder结果不签全召回；建图更新、初始搜索、全部重排与reader/证据核验均计费，反馈依赖的串行扩展还可能妨碍并行。图结构、reranker偏好或净预算不稳时，保留固定召回池、普通hybrid/重排和独立原文核验，不由更高平均排名分批准充分证据或生产SLO。
<!-- source-family:SF-2025-ARXIV-2509-07163 -->

查询改写还可以围绕需要区分的答案，而不只追求主题相近。一个受限分支先从原问题和备选项提出暂时假设，再分别查找支持它的条件、区分竞争答案的依据和核对题目线索的材料；各路结果去重后进入有限 context。默认只把原问题、备选项和取回材料交给回答者，不直接交那份暂时答案。这将假设的职责限定为检索规划，仍不能消除它通过候选选择造成的间接锚定；支持假设的 query 也不等于已经找到支持证据。<!-- source-family:SF-2026-ARXIV-2603-19008 -->

[固定语料与选择题的有限对照](https://arxiv.org/html/2603.19008v1)支持这个输入边界：主题检索可能比不检索更差，支持、竞争区别与线索三路在所测配置中互补，但并不证明开放问题都应采用同一配方。相同最终文档上限不控制中间检索与模型调用预算；按正确答案评判的离线 utility 标签也不是线上真值，“有帮助”仍可能缺少关键推理桥。假设生成、改写、多路检索、融合和提交前核验均计费。错误假设、线索不完整或语料缺证时，应保留原 query、预算化多改写或直接取证，并独立检查答案支持；不能因筛到更多看似有用的材料就批准原假设。<!-- source-family:SF-2026-ARXIV-2603-19008 -->

#### 词面扩展要说明发生在文档侧、查询侧还是用户建议侧

同义词、生成问题和未选 token 都可能补足词面匹配，但进入文档倒排表、进入当前 query 或成为用户点击的建议，是三种不同消费者。文档侧工作可以跨请求摊销，却扩大索引与刷新人口；查询侧工作绑定当前信息需求，不能借扩词生成事实；建议侧还会改变真实 query 的分布。下面按这三个接口保留生成载荷与原文的回映，不将某一侧的点击或覆盖收益直接搬给另一侧。

Lexical 路径也可以在不重训 encoder 的情况下扩展匹配词面：离线为文档生成扩词并建立新索引，在线只提出当前 query 缺失的证据词，再按语料 document frequency 过滤常见词，并排除在线扩词中库内根本不存在的词，与原 query 加权后执行一次 BM25。两侧规则不同，离线新词不能一概要求原库已有；DF 只说明词面存在与稀有，不证明相关或事实正确。[SIRA 的有限对照](https://arxiv.org/html/2605.06647v1)支持这条语料统计约束的提案接口，但未独立拆出各组件因果；一次在线检索也不等无离线生成、索引增长/重建或语言模型调用成本。应保留原 query、扩词及索引版本，分别验召回、答案支持与总预算，不能把 gold answer-string coverage 与他文生成准确率合并。扩词漂移、语料远离模型先验或净费用不合算时，保留原 BM25、dense/hybrid 与独立原文核验。 <!-- source-family:SF-2026-ARXIV-2605-06647 -->

也可以让同一份文档侧派生文本同时进入词面和向量两条索引。先在完整文档内为每个 chunk 生成短说明，补足它单独出现时缺失的实体或时间，再把说明前置到原 chunk，分别构建 BM25 和向量索引；回答引用仍回到原 chunk 及源文档版本。[Anthropic 的受限检索对照](https://www.anthropic.com/research/contextual-retrieval)在所选 Gemini Text 004 与四类来源上，top-20 的 1−recall 从 5.7% 降到仅 dense 加前缀的 3.7%，再到联合上下文化 BM25 的 2.9%；150→20 重排另付运行时计算。共享说明补足语义与词面关系，也会让同一错误同时进入两路，不能把两路命中当独立事实支持。应分别计说明生成、双索引构建与刷新、重排以及答案支持核验的开销；派生文本漂移时，回读源文档并保留仅原 chunk 的索引分支。 <!-- source-family:SF-2024-ANTHROPIC-CONTEXTUAL-RETRIEVAL -->

词面query的生产者也可由实际检索反馈训练，而不只用固定提示扩词：让policy为同一问题生成多个关键词载荷，交既定BM25索引执行，再用当前候选池的ranking分数更新producer。[受限QueStER分支](https://arxiv.org/html/2511.05301v1#S3)由此把参数中的查询改写与外部文档索引分开，索引可更新不代表policy在新语料仍校准。交叉encoder的gradedlabels只覆盖所评候选，未评文档当负例仍可能错；平滑排序奖励不认证事实支持或真实概率，解析/去重与重复词权重也属于执行身份。全部多query生成、检索/teacher评分、RL训练和最终单query/答案核验都计费，排除生成后的毫秒数不等全链时延，局部OOD均分亦非每域胜出。Reward、词面支持或质量费用失配时，保原query/BM25、较简单扩词或dense/hybrid与独立原文回读，不由一次短载荷批准低总费、完整召回和答案正确。<!-- source-family:SF-2025-ARXIV-2511-05301 -->

合成查询还可同时进入两个不同消费者：一份作为用户输入前缀下的query completion候选，另一份加入对应文档的词面索引。[AudioBoost的受限搜索分支](https://arxiv.org/html/2509.06452v1)因此不只修复固定信息需求的表达，也可能改变用户实际发出的query人口；先生成建议而检索端不能满足它，或只扩索引而用户不发相应查询，效果都可能受限。两条接口应分别保留query到源文档/metadata的关系、候选排名及索引版本；流行度与关联文档数只提供探索排序proxy，不是相关性或内容真值，metadata生成的描述更不能替代原文支持。离线把合成query加入评价集合会同时改分母，假设建议被点击的可检索份额不是实际用户获益；联合A/B的曝光与点击也不能独立归因两模块或认证满意/答案正确。生成与审核、去重关联、两个索引的刷新/驻留、候选重排和独立相关性回归全部计费，离线batch不等更新免费或线上SLO已验。建议漂移、源支持不足或净收益不稳时，保原query日志/标题候选与原索引，分开关闭任一消费分支，再以真实查询和独立证据核验，不用更多可见目标项替检索质量签字。
<!-- source-family:SF-2025-ARXIV-2509-06452 -->

合成问题还可作为离线检索图的节点，而不只补充词面或建议用户怎样提问：从每个原chunk生成问题—答案对，按其与来源的语义匹配筛选，以相近问题对连边，并另保存各节点到原chunk的membership。在线先匹配用户问题、再有限扩展相邻节点，最后按这些入口的相关性回读原chunk；[QCG-RAG的受限分支](https://arxiv.org/html/2509.21237v1)由此把“可能怎样问”与“证据写在哪里”分开。但生成答案只是索引特征，cosine筛选不是faithfulness验证，问题邻接也不证明多跳逻辑成立；初始节点上限更不约束扩展后的总候选。应共同绑定原文revision、QA生成/筛选、embedding与邻接预算，并分别核入口覆盖、回映的原文支持和最终答案。更多节点、邻居或更强生成器可能添噪，固定top-k也不等同token/调用预算；QA制备、筛选、建图更新、全部扩展与生成/独立核验均计费。提案失真、支持或净费用不合时，缩小扩展、保留原chunk/lexical-hybrid检索与Unknown，不让可解释的图路径自授事实真值。

<!-- source-family:SF-2025-ARXIV-2509-21237 -->

扩词也可以读取生成时没有被选中的候选，而不为每个替代词再做完整续写。一条[受限candidate-token分支](https://arxiv.org/html/2509.02377v1)在keyword生成的首位收集top候选、去重并过滤，再让lexical的subword索引或各自的dense/sparse编码器消费；这些token仍受同一已选prefix影响，不是独立采样的完整语义假设，短subword也不自动成为有效检索词。Decoder/tokenizer、可读logit范围、keyword边界、过滤与融合权重须和原query/索引共同保存；未经筛选的候选可能添噪，重复原query或忽略某些高权词亦是消费者规则，不因来自模型内部就免于相关性验收。少生成token不等没有logit传输、额外编码、subword索引和检索费用，同长度关键词对照也可能更快；全部PRF、输出、解析、融合/调参与原文支持核验均计价。接口不可得、候选漂移或净质量/预算不足时，保留原query、普通关键词/伪文档与已验lexical/hybrid，不由更大词表支持或更高检索均值批准答案正确及生产延迟。
<!-- source-family:SF-2025-ARXIV-2509-02377 -->

#### 把反馈留在训练侧，也必须绑定线上检索消费者

Query侧的训练目标还须绑定实际检索消费者：在目标文档已知时，可直接用该retriever的排名指标奖励rewriter，而不先要求它生成一条看起来更清楚的问题。[RL-QR首版的受限对照](https://arxiv.org/html/2507.23242v1)在内部文档与合成问题上改善lexical和多模态检索，却使semantic、hybrid或跨retriever迁移退步；因此学到的是给定index/排序器的人口偏好，不是通用查询质量，更不是答案正确率。原问题、合成teacher、目标doc、retriever/index、排名reward与rewriter checkpoint须共同保存，改消费者后重新验收。合成、训练、在线长改写和再次检索都付费；原reward式中未闭的penalty定义不补成完整配方。迁移或最终支持不足时，保原query、无改写/可信固定改写与独立reader核验，不让更高NDCG自动批准跨库部署。<!-- source-family:SF-2025-ARXIV-2507-23242 -->

<a id="让反馈留在训练侧也必须绑定线上检索消费者"></a>

#### 否定约束需要分别验语义理解与候选排除

文本改写、query 向量位移和独立 compatibility scorer 都可以调整排序，但它们对“不包含某条件”的承诺不同。可验证的 metadata 谓词能逐项执行，向量距离只能提供排序代理；负向移动还可能同时远离满足其它条件的文档。于是应保留过滤前后的候选、相关证据存活和违例数量，而不能只看第一条错误出现得更晚。下面先讨论固定向量空间内的控制，再看标签分类与双路表示怎样改变可表达的约束。

查询侧的控制也可以发生在向量而非文本改写上。编码器与文档索引不变时，先把同一信息需求拆成“希望包含”与“希望排除”的子查询，再仅优化当前 query 向量，使它靠近前者、远离后者，同时保留原向量的一致性项。这是在固定表示空间内改变排序提案，不是训练新 encoder，也不等硬过滤满足所有排除条件；子查询仍可能误解否定范围，文档与最终答案还须按原问题验收。[必要方法](https://arxiv.org/html/2603.09185v1#S3)所用正距离减负距离的平方损失，还应检查吸引项与原 query 一致性项的总权重是否大于排斥项；无额外可行域约束时，反向条件可使目标无下界，更多优化步不能直接解释为语义更准确。<!-- source-family:SF-2026-ARXIV-2603-09185 -->

这种 query-only 分支省去模型重训与重新索引，却增加分解调用、子查询编码、梯度步骤和选择预算。[有限否定检索对照](https://arxiv.org/html/2603.09185v1#S4)中它优于直接扩写的 AVG/RRF 变体，过多步骤仍会退化，否定 pairwise 得分也远非可靠排除；参数优化的毫秒计时不含分解、编码与完整检索/回答成本。应把原 query、子查询、权重和有限步预算绑定为同一次查询身份，分别验收相关性、排除条件与真实总费用。分解不可信、目标越界或排序退步时，保留原 query、已核多路融合与可验证字段过滤，不把较远的负向 embedding 当作证据反驳、访问授权或答案真值。<!-- source-family:SF-2026-ARXIV-2603-09185 -->

检索器对“否定”的失败还应按语义支持拆分，而不是只检查有没有not：句子operator、词缀或词义内含的拒绝，可以在单句提出标签；量词关系与反义词的相容性则可能只有比较query–document两侧才显现。[有限否定taxonomy研究](https://arxiv.org/html/2507.22337v1#S4)据此生成与分层评价paired样本，暴露原benchmark集中在少数类型的盲区。LLM给出的逻辑分解仍是标签提案，生成时指定某类型不保证实例真属于它，typed公式或NLTK命中也不是语义证明。

这种分层可以指导补样本，却不能让均衡合成训练取代真实检索回归：原对照在否定pairwise任务改善的同时，部分encoder在MSMarco明显退步；两候选都排对的pairwise accuracy也不同于大库召回、排除条件与最终答案。应保存原query/doc、类型/关系与人工标签、生成/过滤谱系，并分别验各类型和正常语料，全部生成、逻辑分类与训练付费。标签不稳或普通检索受损时，保原encoder、较窄补样本与可验证字段过滤，不从否定均分或形式化标签批准通用逻辑理解。<!-- source-family:SF-2025-ARXIV-2507-22337 -->

当一个相似度同时承担主题覆盖与否定条件时，也可以把两项监督交给独立的表示：第一路保留“可能谈到所需内容”的候选，第二路学习它与当前排除条件是否相容，再决定只在第一池内重排，还是把第二路候选一并加入。[受限双编码分支](https://arxiv.org/html/2606.13204v1#S3)把覆盖与相容性拆成两个 proposal；池内过滤不能找回第一路从未召回的证据，合池则扩大候选与评分费用，两个分数都不能代替精确谓词、来源支持或权限检查。

因而要同时记录原候选、各路来源、过滤前后返回数、相关证据留存与违例暴露，不能把更晚遇到第一条错误当成无损召回或更正确的答案。Compatibility 的训练标签与阈值仍会误判；空结果回退若只放宽 cutoff，并没有回到原始主题次序。两套训练/编码/索引、合池重排、阈值校准和下游独立核验全部付费；否定范围、支持覆盖或净预算失配时，保留已验单路/hybrid、可验证字段过滤与原文取证，不由更低违例率或一次 fallback 签发零错误和服务安全。
<!-- source-family:SF-2026-ARXIV-2606-13204 -->

多份反馈也未必都指定完整的目标 query：在归一向量的局部切空间，可把每项只写成沿其支持方向的投影约束，再与原 query 的正则先验联合求修正；拟合整个目标点还会惩罚它未表达的正交方向，因而可能压低其他反馈提出的互补变化。正则化小系统与有界球面更新控制的是几何位移，不认证反馈相关或正确；相对 affinity 和方向一致性也可能一致地错，退化方向/归一统计须显式处理。受限多 retriever 对照支持这条固定 encoder/index 分支，但反馈来源与角度预算会改变取舍，局部消融并未唯一隔离全部改动。反馈生成/检索、编码、求解、调参与原文支持核验都付费；方向、数值或实际质量失配时，保留原 query、简单平均/多路融合和独立取证，不由 posterior 名称或较少额外 retrieval 批准答案真值与净服务收益。 [受限机制与证据](https://arxiv.org/html/2610.29464v1)。<!-- source-family:SF-2026-ARXIV-2610-29464 -->

#### 示例检索的目标是条件适配，不是事实支持

当检索对象是供生成器参考的风格示例，而不是回答问题的事实证据，语义最近邻也未必提供合适条件。已有合格的源/目标语风格标注与参考人口时，可以分别估计目标语原生文本和翻译文本的表示中心，用其条件差异调整当前检索向量，再从目标语示例库提出少量近邻，交给翻译器作参考；这是示例选择提案，不是更新翻译器，也不让邻居内容成为待译文本的事实来源。原文、目标风格、标注/读出方式、encoder与bank版本须共同保留，未披露的逐请求风格判断或向量基点不能由公式补成已实现的无监督接口。[受限跨语对照](https://arxiv.org/html/2507.00216v1)中，风格相关提高仍可伴保义/质量退步，Pearson相关为一也不保证逐句风格值或方差相同；不能把几何平移称为消除文化差异。标注、参考翻译、风格读出与示例编码、额外输入和独立保义校核均计费，五个近邻不等五个独立证据；条件人口不匹配、语义漂移或净费用不成立时，保留原文本、普通翻译/显式风格提示与人工审校，不由较高相关或局部偏好分批准新内容。<!-- source-family:SF-2025-ARXIV-2507-00216 -->

#### 多查询的价值取决于互补覆盖，而非返回条数

若答案同时需要配置默认值与适用版本，两路查询返回十份同一配置说明，未必比各取一份互补材料更充分。要分别保存各路命中、去重后的集合和重复调用费用，再问组合能否回答、每份是否必要；“全部一起能答”与“删去任一份就不能答”是不同量词。训练 query fan-out 时沿用这份分账，才能避免把重复证据数量当作新支持。

生成多证据query时，还须分别检查整组能答与每份证据必要：把all-context评分同各single比较，只能发现单份不足的候选，不能证明这组没有冗余；两份已足、第三份多余也能过这样的门。[KoBankIR的受限筛选](https://arxiv.org/html/2511.05000v1#S3)暴露这条量词边界，LLM分差又不是真实answerability的因果证明。应保query/原span、组合来源、实际可见上下文、subset与scorer/人审身份；若要声称每份必要，须按相应删项/子集条件另验，而非用文档数或较高总分代替。全部造问、subset调用、人审、索引/检索与独立答案支持核验均计费，筛后难题与低错接均值不能当真实流量FPR或服务效用。标签、支持或预算失配时，保原单证据题、已核支持集合与固定人工/确定答案基线，不由合成多跳标签批准最小充分证据、完整召回或真实用户正确率。<!-- source-family:SF-2025-ARXIV-2511-05000 -->

证据需要互补时，也可在黑盒 backend 上执行一组 query，再用独立 verifier过滤返回集合；优化对象因而不只是某条query排名。Reward须分开每路检索precision、相对其余query的独占贡献、去重后候选precision及重复费用：先去重再算precision，与把全部原始返回条数放进分母，会对重复检索给予不同信用。这里GR是去重池precision而非recall，全相关集合未知时不能改名成召回；verifier只是局部相关性仪器，不拥有事实真值。<!-- source-family:SF-2026-ARXIV-2601-05513 -->

[受限电商检索对照](https://arxiv.org/html/2601.05513v1)中HR结合单路precision/独占贡献，ER用post-verifier相关项对pre-dedup返回总数；Eq4空分母未定义，不采用完整可执行reward式。1Kquery与同源metric优化、14B verifier整体F1约85.19及作者A/B不认证全backend迁移或SLO，去重/重叠仍可能被策略利用。Current equal-quota不冒充未来RL预算controller；query、分页、verifier及训练费用都计入，保留hybrid与OCR路径。相关性、预算或结果回退时，用固定query/已验多路融合和独立证据核验，不因reward更高宣布找到全部证据。

#### 视觉改写必须同时保留实例身份与编辑要求

视觉 query 的修复还应保持信息需求本身：crop、deblur、caption 等工具可能让图更容易检索，也可能删除关键对象、补造细节或改掉问题语义。保留原图与扰动/修复 identity，用配对样本分别核对真实工具执行、oracle 修复、retriever recall 与 reader 答案；[VQPP 的受限对照](https://arxiv.org/html/2602.13179v1)揭示这些层不能由最终 answer gain 合并归因。单一合成 corruption 不覆盖组合噪声，watermark 也可能直接污染回答而非检索；Nomic 的文本/独立视觉配对与预处理未完整锁定时，对应数值不授确定复现，不据此否定其他 encoder 分支。工具调用、重编码、多轮搜索和语义核验都有费用，oracle crop 不当线上可得输入；repair 丢语义或索引失配时，保留原图直检、受预算的多路检索与独立答案核验，而不是用去噪分数给证据签字。 <!-- source-family:SF-2026-ARXIV-2602-13179 -->

视觉检索的“相关”还应声明要找同一类对象，还是参考图中的同一实例并满足文字约束。类别相似图可能拥有正确颜色/场景，却不是指定对象；只追实例相似，又可能忽略新要求。可将图像身份与文本属性作为两份匹配信号，经固定的表示变换与归一化后再融合，并分别测身份、属性及两者同时满足，而不由单模态最高分替组合需求签字。

[i-CIR/basic的受限对照](https://arxiv.org/html/2510.25387v1#S3)依赖每个instance自己的候选库，CLIP采样/人标与未标负不能代表开放全网；外部均值、投影、caption扩增和乘性融合也不是逻辑AND或校准概率。更多query描述会在部分切片反退，关系/指令需求尤其不能只靠相似度补齐。原图/instance定义、属性文本、候选库/标注和两路scorer版本须共同绑定，全部语料制备、表示/统计、扩query、编码排序与独立身份核查均计费。身份、约束或支持不可靠时，保原图直检、较简单latefusion/单路排名和人工确认，不由类别rank或有限组合recall批准实例已找到、条件已满足和通用净速。<!-- source-family:SF-2025-ARXIV-2510-25387 -->

组合图像检索还需要表达“修改什么、保留什么、排除什么”。把 reference caption 与 edit 合成一句话便宜，却可能丢掉否定与不变属性；一个受限分支把 query 拆成带正、负、开放 anchor 的属性字典，并把 gallery 字典离线编码到同一 text space。按正项与 anchor 加分、负项减分后再做可控 diversity rerank，改变的是检索约束接口，不把 VLM 抽出的属性认证为像素事实，也不把相似度负项当作硬过滤。[固定字典接口的局部消融](https://arxiv.org/html/2602.22510v1)中，显式负项与仅正项的控制支持 negation 的增量；另一些行同时改变 anchors 和 MMR，不能拆成 anchor 独有因果。MMR 能降低近重复，却并非在所有 caption 基线维持 recall；默认归一化、属性抽取和候选池也属于执行身份。可选自监督训练另付费，不因无需 CIR triplets 而免费；主文未给完整硬件、预算、独立 seed 与附录指标定义，不能签通用增益。抽取漏属性、edit 冲突或净收益不足时，回读原图、保留 caption/原视觉检索与独立 intent 核验。<!-- source-family:SF-2026-ARXIV-2602-22510 -->

组合检索还可以先让optional text与参考图融合，再以同batch各维variance提出残差放大mask，而不显式删去表示维度。[FIGROTD的受限分支](https://arxiv.org/html/2511.22247v1)以U'=U+sigmoid(U)·M·U再归一化；M为零仍保U，高variance也可能只是batch的nuisance，融合权重未有范围不能补成凸组合。batch同伴因此成为表示支持的一部分，B=1/并列阈值、训练与在线统计及gallery路径未唯一时，不批准固定部署mask或省索引recipe。训练另把空text的原reference作为triplet negative，也只有真实修改需要排除原图时才有资格；无修改或原图仍满足请求时不能把它强制标错。应绑定原图/实际修改、融合与统计人口、负例资格和encoder/index版本，分验空text、真实修改与跨batch稳定性；triplet在若干任务直接反退，不是普遍增益。全部caption/filter/人工与BLIP/CLIP/LLava制备、统计训练、建库和独立检索回归均费。统计支持、负例或净质量失配时，保原融合/显式属性和合格negative，不由放大高variance或少文字批准不变部署和全任务更优。
<!-- source-family:SF-2025-ARXIV-2511-22247 -->

属性接口之外，也可同时用编辑后文本与编辑后图像提出候选，再让同一个 candidate verifier 检查 reference、edit 与候选图。固定 similarity 加权在 [CIRCO 的受限同组件对照](https://arxiv.org/html/2602.23029v1)甚至差于单文本路径，因此双路覆盖与排序应分开验收；verifier 的 yes/no 分数可用于排序和触发低分 refinement，却不是校准后的真值概率。尤其同一个候选的 verifier 输入没有 branch 特有证据，把两路分数相加不能冒充两个独立 likelihood。Threshold 过高会多做无益修订，追加轮次收益递减，32B verifier 也不必优于7B；双路都漏目标或共用 caption 误读时，反馈仍会放大共同错误。BAGEL、Qwen2.5-VL、GPT-4o 与 CLIP 的单H20设置只支持该人口的经验选择，额外生成、50候选验证和外部调用必须计价，不以 GPU-hour/指标点代生产 SLO。未校准或预算不足时，保留单路、固定已验证 fusion 与原图核验；refinement 只修 proposal，不创造缺失的证据。<!-- source-family:SF-2026-ARXIV-2602-23029 -->

### 来源反馈选择先查谁，不能签发本题事实

多个独立来源还可以保留两种不同的反馈状态，而不把“可信”压成一份万能分数：来源过去是否实际进入回答的支持，决定下一次先向哪些source检索；来源参与的回答是否获正确性反馈，则另影响候选文档的重排。这样能避免把一份内容通常可靠、却对本题没有覆盖的库总排在前面，但历史使用也会改变未来曝光，低曝光来源难以积累新反馈。使用、正确性、来源身份与当前query支持须分别记录，反馈人口与冷启动规则变化后重新验收，不能让既有高分永久代替本次取证。

[dRAG的受限来源反馈分支](https://arxiv.org/html/2511.07577v1)用自身完整答案的相似贡献或有标签的entropy代理更新这些状态；两者都不是独立事实真值，前者尤其可能奖励共同错误。累计分数、负值/归一与采样资格必须明确，签名和公开记录也只能保护声明的更新载荷，不能认证反馈诚实、来源许可或无串谋。全部本地检索/通信、重要性重采样、监督评估器训练、warmup反馈、记录和最终答案核验都付费，较低每条记录gas不等全链更省。覆盖失配、反馈漂移、更新资格或净质量费用不合时，保留固定可信来源、原相关性排序与独立claim支持/Unknown，不让历史权重或链上同意签发答案正确。

<!-- source-family:SF-2025-ARXIV-2511-07577 -->

### Hybrid Fusion 先定义分数接口，再检查逐 Query 伤害

BM25 与 dense 分数来自不同尺度，直接相加会让某一路因数值范围更大而主导；归一化融合需绑定校准人口，按排名融合则放弃部分分差信息。例如 RRF 以 Σⱼ 1/(c+rankⱼ(d)) 合并各路名次，其中 c>0 调节对前列的偏重，缺席项按声明规则不给贡献。它可能把两路都中等靠前的文档推过一路首位、另一路很后的文档；这解释了鲁棒性来源，也解释了某些单路强项为什么会被挤掉。融合后的候选集合必须重新验收，而不是继承两路各自的召回结论。

Hybrid的平均收益不构成逐query的质量下限：融合改变相对排名，即使两路各自保留了相关文档，也可能把当前query较强一路的结果挤出前列；少量相关文档若已离开交付候选池，后续reranker更无法凭空恢复。应在相同输出k下分别报告融合相对各单路的收益/伤害、排名变化与coverage损失，再按目标语料和风险约束选权重，而不只比较全体均值。[受限多语料对照](https://arxiv.org/html/2610.30612v1)支持这一区分，逐query事后取较强单路只是诊断oracle，并非线上可用router；廉价特征路由跨语料未稳定胜过静态插值，cross-encoder也会修复部分同时新伤害另一些query。双路执行、融合调参、router/重排及独立答案支持核验均计费，较高平均检索分不批准每次回答。目标语料留出验证、相关性标注或路由净收益不足时，保留已验的固定融合或适合该workload的单路，不由平均增益强制所有query融合，也不由局部tax否定hybrid。<!-- source-family:SF-2026-ARXIV-2610-30612 -->

### 事实编辑检索要区分命中、采用与旧新冲突

外部 edit 改变的是应被消费的证据，而不是参数中旧知识已消失。原问题若先按旧知识分解，可能连目标 edit 都问不到；提前取 edit 引导分解又可能把错误编辑扩散到后续 query。因此每个阶段要记录原问题、取回编辑、分解和实际支持，分别检查“找到了”“被采用了”与“采用后正确了”，不能用最终答对一次反推中间都对。

当外部库保存的是模型应消费的事实编辑时，先按参数知识把问题拆细，可能已经绕过了编辑对应的提问粒度。另一条受限路径先用原问题或后续改写粗召回编辑候选，让模型选择可用于引导的atomic question，再据此分解并做细粒度检索；事实级引导使用对应问题而非编辑答案，成功案例库则另提供完整解题记录作为分解参照。[IRAKE的受限对照](https://arxiv.org/html/2509.07555v1)支持这条检索先影响query producer的顺序分支，不等于改写参数或证明编辑必被正确使用：案例成功、检到编辑乃至清除回溯stack都只是控制信号，后续改写仍会传播前答错误。应保留原问题、编辑及案例来源/版本、引导选择、分解与实际使用支持，分别验收召回、答案正确及编辑消费；更多候选可能同时损害引导判断与最终答案，counterfactual集合的任一问成功率也不是开放知识真值。案例制备/索引、额外预检索、判断/重写/分解、精检索、回溯与独立回归全部计费，少输出token不保证净省费或完备终止。引导失配、来源不可信或预算不合时，保留原query、非引导分解与普通检索及独立答案核验，不由命中过编辑批准事实正确。
<!-- source-family:SF-2025-ARXIV-2509-07555 -->

多模态事实编辑还可以保留 base 参数，而把旧/新事实放入外部图：先用视觉实体候选改写子问题，再消费关系检索与邻接背景，让 reader 选择答案。[受限 Hybrid-DMKG 分支](https://arxiv.org/html/2512.00881v1#Sx2)改变的是编辑资产和逐 hop 读口，不证明参数知识已被改写；视觉 top-1 错会进入后续问题，新旧事实共存也仍需冲突、版本和优先级资格。<!-- source-family:SF-2025-ARXIV-2512-00881 -->

应分别验最终答案、每个显式子问题与实际编辑消费，终答正确可与中间错误同时出现，全部可见 hop 答对也不证明隐藏推理忠实。Alias 和合取指标改变评价人口/难度，不与别的分母混排；移除最终 Decision 还有局部更好点。图制备更新、关系训练、分解/视觉匹配、全部检索和背景判断及旧事实/逐 hop 回归都计费；实体、冲突或支持失配时保原编辑/来源、较完整检索与 Unknown，不由 base 冻结、图中有边或更高终答分批准事实正确与实时适配。

外部事实编辑也可以先做query相对的层级选择，而不先把所有edit交给reader或以固定相似阈值筛全库：离线以编辑表示训练簇内聚合/跨簇区分，给每条edit生成并筛选合成问题；在线对query到所有centroid的cosine作本query的z-score，保z≥1且至多三簇，再在其中以原edit cosine和最大合成问cosine等权评分，选择一条原edit供reader消费。[一条受限两级检索分支](https://arxiv.org/html/2511.14018v1#S3)把“当前query相对偏向哪个簇”与“编辑可能怎样被问到”分成两级支持；问法只是检索特征，不认证编辑事实、完整多跳路径或模型真的采用它。兼容的query/编辑/centroid坐标、非零score方差、存活簇与合格问是此条件构造的前提，原hybrid features与投影绑定、空集/零方差分支未闭，不补epsilon、全库fallback或精确可运行recipe；最高分总取一条也不是独立no-match/拒取机制。

聚类与合成问cache应共同绑定edit revision、embedding/训练产物和筛选规则，重簇不自动完成缓存一致更新；长度、实体与n-gram过滤亦非保义证明。有限评价有最终答案反退，原HA称为更严格的整条path精确匹配，却有HA高于MA的表值；若同人口path包含终答，两者不兼容。在实际绑定未闭前不据此授路径更可靠，也不替作者改成平均单hop率。候选数368对2764不是端到端提速，平均簇大小C=N/K时N/C=K亦不足以证明一般在线复杂度；簇大小/选择数、全centroid评分、逐edit多问max与reader均须实算。所有训练/合成与过滤、索引和cache重建、两级读取及独立事实回归都付费，训练与全调用预算/精度、CI和全墙时未披部分保未核。坐标、支持、更新或净质量费用失配时，保原edit/版本与普通flat或hybrid检索、独立claim核验及Unknown，不由相对z分或合成问高分批准无损检索、事实覆盖和生产净速。<!-- source-family:SF-2025-ARXIV-2511-14018 -->

### 多跳计划必须保留依赖、被剪分支与原文支持

一次 top-k 无法覆盖的条件，可以通过分解与迭代扩大取证范围；代价是前一跳的暂时答案会变成下一跳的检索条件。若“B 的创始人是谁”以前一跳错误认出的 B 为输入，后面的检索可以完全忠实却持续回答错问题。因此计划节点需分开保存 subquestion、自答与外部证据，边则说明哪项绑定被消费；成功终答的训练奖励只是整条后续策略的反馈，不是每个中间绑定的证明。简单题继续以单轮查询为基线，只有确实存在未覆盖的依赖时才支付路径搜索预算。

多步检索还可把“是否继续/是否检索”和“这一步问什么/用什么query检索”拆成两个producer，再把共享prefix后多次续答的EM/F1均值用于离线搜索、剪枝及偏好制样。[DecEx-RAG的受限分支](https://arxiv.org/html/2510.05691v1#S2)将决策与执行交给不同消费者，但终答分数只是特定后续policy/retriever/gold下的Monte Carlo代理，中间错误也可能获高分，不是逐步正确性或因果credit。Gold判分用于训练，部署的多数停止/固定深度和跳检索阈值不能继承这份真值权限；局部best剪枝也不证明保全最优链。须保存原问题、subquestion、self-answer与原文分开来源、实际query/检索版本、rollout人口和被剪分支。全树/失败续答、强teacher、gold判分、SFT/DPO与线上检索/逐claim支持核验均费，离线expansion变快不等线上答题净速。代理、支持或预算不合时，保普通RAG/有限搜索、原文核验与Unknown，不由高终答F1认证整个过程或自动提交事实。

<!-- source-family:SF-2025-ARXIV-2510-05691 -->

多跳搜索还可把局部知识结构当作plan的边界，而不直接把图内路径当答案：先检索有限KH sketch，再提出带依赖的动态子问题，保存已回答节点与answer-path，最后回读原chunks组合结论。[受限规划检索分支](https://arxiv.org/html/2510.12434v1#S4)将结构提案、搜索状态与最终原文支持分开；相似节点或模型认定同义不证明同一实体，有限frontier/深度停止也不是全证据完备。Sketch/源版本、节点依赖、query/答案来源、被剪分支和预算须共同保存，新的信息推翻早答时只作为重新取证触发，不把旧路径缓存认证为事实。原排序式与文字命名未闭不补精确搜索recipe，更深可退步，法律切片tokens增加亦不被平均节费抹掉。图制备、全部子问/失败搜索、原文回读、组合和独立答案核验均付费；实体、依赖或净预算失配时，保直接原文/普通hybrid、浅层有界搜索和Unknown，不由可解释DAG、少量路径或平均分提升批准无遗漏和通用低延迟。
<!-- source-family:SF-2025-ARXIV-2510-12434 -->

检索计划还可以先显式选择子问如何合并，而不只沿既有知识图扩展：将问题拆成atomic query，缓存两两关系分类，再按context提出合并方式，以子树大小、依赖边、深度和平衡等手工cost作动态规划；执行时由child answer改写父查询，按依赖底向上检索/生成，同层有限并行。[受限逻辑查询树分支](https://arxiv.org/html/2607.00508v1#S4)让logical plan与实际retrieval/generation分工，但语义合并依赖context，不能不经证明就继承数据库固定代价的最优子结构；所报cost不是物理时延，exponential DP和关系判断也不免费。相同树形还可能因早答错误污染父query，故原atomic问法、关系/merge版本、child answer与原文支持、实际调用与失败都须保留；更少串行层数不等更少calls/token。局部3A800条件下100-query planning8.4s、execution7.3s不是完整生产realtime。分解/评分缓存、DP、所有child/parent检索生成、并行驻留与终答逐claim核验均付费；简单题、语义依赖或净预算失配时，保普通hybrid/RAG、较浅已验分解和原文回读，不由可解释树或更低heuristic cost批准全局最优、充分证据和正确答案。<!-- source-family:SF-2026-ARXIV-2607-00508 -->

长文档的候选单位若是整页，还可以把“这页是否含当前子问所需证据”作为独立训练目标，而不让最终答案分数包办检索判断。[受限逐页分支](https://arxiv.org/html/2607.04625v1#S3)要求对输入页按原顺序一对一输出二元标签，并把格式、证据F1与答案奖励分开；label对齐只保证输出可对应页，不认证阳性页真实支持答案。子问只保留相对该子问判阳的页；根问题则对自己的候选列表独立核验，把相对根问判负的页排后保留作召回后备。两类标签不能复用成全问题无用判决，错误筛除仍会失去跨页证据。中间记忆须把子问、自产trace/answer与原页来源分开，模型给出答案或NOTANSWERABLE只控制窗口继续，不证明取证充分。去验证同时改变顺序和记忆输入，去迭代又改变可读页数，不能把组合收益唯一归给一个模块；标签/GRPO训练、各子问检索、全部验证与串行生成均付费。扫描质量、筛选或记忆不可信时，保较宽原页、普通检索和逐claim回读，不以证据F1或自评停机替最终支持核验。
<!-- source-family:SF-2026-ARXIV-2607-04625 -->

路径导航还可以保留“下一跳还需要什么”的显式扩展要求，而不只按原问题或图邻接继续扩展：先以该要求和当前路径为语义预剪输入，再让模型选择保留、丢弃或继续的路径，最后以原问题、末轮推理与扩展要求另检原文文档。[NeuroPath 的受限对照](https://arxiv.org/html/2511.14096v1#S3)把定向导航和末端补召回分开；后者能找到图路径以外的候选，却不保证补回所有被剪证据，模型的停止或“有效路径”判断也不证明充分性与事实正确。种子实体失配、共指关联错误或不连贯的扩展要求会污染后续两阶段，须保源图/文档版本、保留与被剪分支及实际补检输入。有限多跳实验仍有召回/答案反退，较少token还伴检索更慢，不能把不同hop/迭代预算的均分当严格归因或端到端净速；建图、embedding筛选、所有模型调用与末端检索/答案核验都付费。短简单查询、种子支持不足或净质量/费用失配时，保原问题的普通lexical/dense或hybrid检索、较宽原文与Unknown，不让路径连通或自评停止批准无幻觉。<!-- source-family:SF-2025-ARXIV-2511-14096 -->

路径预算也可以交给有监督的实体priority，而不要求模型每轮重写扩展要求：从已链接topic entity取局部子图，由GNN聚合query到当前实体的路径表示d，再用读取d与query的FFN提出未来目标表示f，以两者组合的sigmoid分数排序；训练把已知answer实体当正类、其余当负类，在线只继续少量高分分支。[一条受限PathMind分支](https://arxiv.org/html/2511.14256v1#S4)将这些路径作为q+path→answer的SFT输入，另以q→path的任务模板对检索器偏好的路径及其余候选作DPO，两阶段不是同一个response事件。正例由同一检索器产生，不独立认证路径真实支持答案；d/f的past/future命名也不是非负真实成本、可采纳A*启发或全图最短/完备搜索证书。

应共同保存topic链接、图快照/子图与路径来源、priority训练标签、frontier/轮数/候选预算和两份prompt-response身份，分验检索支持与最终回答；原聚合维度、循环/重复访问与完整frontier实现未核，不补精确搜索recipe或已归一全路径概率。有限三hop/逐轮top3及WebQSP两轮、CWQ四轮只是受测预算，更多候选仍可使F1下降，主要baseline跨论文/训练与路径曝光未全配平；少最终tokens/一次call不抹掉GNN与两阶段训练，所报2.23秒亦慢于另一GNN路径的1.52秒。全KG/子图制备、BERT/GNN训练与路径评分遍历/序列化、SFT/DPO全部正负候选、最终生成和独立事实回归均付费，完整DPO预算、precision/并发/独立CI与全墙时未披保未核。实体支持、路径或净预算不合时，保较宽原文/hybrid、简单有界topK/shortest-path候选与原回答器/Unknown，不由高priority、可读path或偏好loss批准逻辑蕴涵、完整证据和通用低延迟。<!-- source-family:SF-2025-ARXIV-2511-14256 -->

多跳检索的路径训练也可以不逐步指定唯一gold选择，而为中间状态及转移学习正的flow，用成功轨迹的局部balance关系将终点信号分配到检索动作。[一条受限GraphFlow分支](https://arxiv.org/html/2510.16582v1#S3)让policy读取这些flow提出下一步，但正flow、局部匹配或较高命中率都不是文档事实和全局路径分布的证书：多个顺序可到同一文档集，禁止回溯不使状态天然只有一个parent，终止/self-loop也须按真实图定义。训练的终点reward、状态身份与在线检索/引用支持应分别保存，不能从一个局部loss继承一般GFlowNet定理。轨迹采样、flow head训练、全部检索/重排与最终原文核验都付费，特定知识图任务的收益及局部反退不能外推所有文本库。状态图、reward或独立答案支持不稳时，保留普通多跳搜索、可靠过程监督与原文回读，不让学得的路径质量自授事实提交权。
<!-- source-family:SF-2025-ARXIV-2510-16582 -->

Agentic research 还会改变 ranking 的**输入方言**。训练在自然问题或 document query 上的 ranker，面对由 Agent
生成的 entity fragment、keyword conjunction 和逐步 subquery 时可能发生接口漂移。比较 ranker 必须固定：

```text
query generator / dialect
+ retrieval unit and candidate construction
+ ranker training distribution
+ reader/context budget
+ final task and citation verifier
```

让 ranker 直接适配 Agent query 可以提高局部排序，却也可能过拟合当前 planner 的措辞；扩大 reader budget
能掩盖 ranking miss，却增加 token/latency 并改变最终指标。传统 lexical/dense baseline 在 rare identifiers、
稳定 corpus 或低预算下继续成立。Deep Research ranking 的作者实验支持这种 interface-contract 解释，不构成
任意 Agent 或 ranker 的通用排序。

### 同一语义附近也可能存在不同检索关系

单任务候选池中，相似度高常足以得到好排名，却不能证明编码器遵守了“找答案”而不是“找同义问题”的指令。共享索引面对多种关系时，应在候选池加入语义相近但不满足当前任务的 query-side distractor，并保留等量随机扩池控制；若要训练这条分支，可让同一改写文本在 STS 指令下作正例、在答案或翻译检索下作负例，联合保存 instruction、关系标签与候选身份。[受限对照](https://arxiv.org/html/2610.10508v1)支持这种负例资格和验收人口，不证明所有原训练的唯一缺陷或完全服从；正常检索仍会小幅退步，强干扰下也未恢复可靠首位命中。合成、全参数训练、checkpoint选择与共享池评价均付费，backbone变化后的passage重编码/双索引兼容还须另验；负例资格含糊、旧任务退步或迁移预算不足时，保留专用任务检索、lexical/hybrid与已核索引，不把prompt措辞或几何位移当作任务完成证明。<!-- source-family:SF-2026-ARXIV-2610-10508 -->

### 共享 Backbone 不等于共享同一份检索状态

检索与回答也可以共享冻结的 decoder backbone，而不强制使用专门 retriever。离线取 chunk 的中间状态并分组池化；在线将 learned retrieval tokens 接在 query 与 BM25 初始 context 之后，混合各层 residual states，以 MaxSim 选 chunk，再把原文重新编码用于普通生成。只训练 retrieval tokens 与层混合权重，并不消除独立索引、初始 lexical 检索或两次前向。

[UNREAL v1](https://arxiv.org/html/2610.08463v1)将这一接口同时用于语料检索与长 prompt 的稀疏证据选择，但主要证据来自 Wikipedia QA；dense-evidence 任务不能默认缩成少量 chunks。多向量构建/存储、搜索、重新编码及模型更新后的重建都有成本，FLOPs 估算不认证服务时延。共享 backbone 不保证引用、权限或事实正确；异质领域迁移、质量或预算未过时，专用 retriever、lexical/hybrid 与需要完整证据的长 context 路径仍成立。<!-- source-family:SF-2026-ARXIV-2610-08463 -->

检索单位还可以是上下文中的实体mention，而不只把长文编码后池化成chunk：先检测span，在mention末位置抽取选定内部层的V，经投影与自由类型描述对齐，再把匹配mention归并到其文档，供类型条件查询消费。[一条受限实体检索分支](https://arxiv.org/html/2509.04011v1)改变了索引人口和读出单位，不保证检测器已找全实体、相似类型就成立关系，或文档包含所有目标事实。Gold spans与已知相关总数R的R-Precision是oracle条件，不能作为普通部署召回；层/超参数使用的类型区分人口亦非独立泛化保证。零样本测试不免两百万triplets/四百类型监督、完整LLM前向与projection训练，少mention向量也不等全链省费；局部数据上原embedding或BM25仍更好，消融表文冲突不拼recipe。Span、上下文、层/位置、投影和类型query版本须共同保存，标签/负例、检测/编码、驻留、归并和更新重索引及独立support回归全部计价；漏检、类型迁移或净预算失配时，保留sentence/chunk与lexical/hybrid、回读原文，不让模型内部读出取得实体真值或答案授权。
<!-- source-family:SF-2025-ARXIV-2509-04011 -->

查询构造也可读取生成器的局部敏感度，但这只是一条补检 proposal：提取 query 中的 candidate phrases，逐个只对该 phrase 的输入 embedding 加 Gaussian noise，保持其他输入不变；将生成输出的 probability distributions 沿时间池化，再比较原始与扰动输出的 cosine similarity。最高相似度意味着该扰动下输出变化最小，可据此把原 query 与该 phrase 组合后补检，而不是宣布它必然被错误忽略、与答案无关或缺失知识已定位。ActiShade 的受限三模型/三组多跳 QA 实验支持这条 sensor→query 分支；noise scale、phrase extractor、生成长度与域变化都会改变信号，gold answer string 被覆盖的 ACC 也不是完整语义正确性。逐 phrase 前向/生成、补检与 reader 调用以及作者微调均要计费，Table3 的 R@1 还存在 FCL 低于另一 contrastive baseline 的切片；不能由最终答案提升认证 sensor 的因果含义或普遍最优。信号不稳或预算不足时，保留原 query、lexical/hybrid 与普通 decomposition，证据充分性和 claim support 仍独立检查。

<!-- source-family:SF-2026-ARXIV-2601-07260 -->

混合 text/graph RAG 不应只拼接两路结果。Graph-to-text 通道可用已访问节点为文本证据投票降噪；text-to-graph 通道则把 search history 中被 beam pruning 的 orphan nodes 保存为带 provenance 的 deferred search state，并在文本线索支持时重开。该机制用历史状态与双向校验换 recall/precision，代价是 stale graph、错误 resurrection 与额外融合控制；identity/provenance 不完整时回退独立 text/graph 检索与显式 rerank。

作者仅报告多个 multi-hop benchmark 的相对结果，摘要未披露完整模型、硬件、并发或生产 freshness 条件；不证明通用最优融合。 PLATFORM-SECURITY 只接收 poisoning/authorization handoff；RAG 章节拥有检索状态与证据 admission。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-05643 -->

跨模态长历史不只需要把相关片段排序，还要保持同一实体在不同时间和观察中的可回读关系。一个条件分支先将视觉、音频的实体与关系写入带时间和原片段指针的结构化索引，再由查询明确组合实体、时间、关键词与关系条件；只有严格查询为空时，才按预设顺序逐步放松条件。这把“没有满足原条件的证据”与“条件放宽后的候选”分成两种状态，不能让松弛结果静默继承原 query 的 support authority。图、SQLite 查询、源片段与跨模态工作区应保留共同身份，最终判断仍回读原观察。<!-- source-family:SF-2026-ARXIV-2601-18157 -->

放松条件提高候选可达性，却会引入错时、错实体和上游抽取/diarization 错误；派生关系也不是独立事实。[有限视觉历史对照](https://arxiv.org/html/2601.18157v1)中，GPT4.1 的 LLM-search 提高一组问答分数，同时增加 latency 和 tokens，不能由 reader 上下文缩短推导全链更便宜；subhour 的原生 Gemini 路径仍可能更好。应分别验收严格/松弛命中、回读支持和总费用，记录哪个约束被放宽。时间身份不可信、松弛后仍空或成本不合算时，保留原 BM25/完整模态读取、显式过滤和 Unknown，而非无限放松直到得到答案。

检索条件还可以约束事件出现的次序，而不只过滤索引中的时间字段：先从问题提出原子事件与时序规格，再由逐帧检测构成带来源指针的标签轨迹，在这份模型上筛出满足规格的区间，按问题补读前后文后才交给回答器。[受限神经符号视频检索](https://arxiv.org/html/2509.18041v1)支持把规格生产、观测标签、模型检查与最终问答分开，但形式检查只认证给定规格和轨迹；印示例公式并不等于其文字顺序，不能靠可解析语法或checker名称给自然问题与真实视频授正确性。静态图文错配集上最大化accuracy选阈值，也不保证指定FPR或长视频动作的概率校准。应绑定问题/规格、检测器与校准人口、原帧时间、状态转移和扩窗规则，分别验时序语义、片段支持及回答；短暂或遮挡事件漏检时，未满足不能直接证明原视频没有该事件。全片段与各命题检测、规格/校准、建图检查、扩窗和回答均付费，少量送入回答器的帧不等总计算更少。规格、观测或预算不可靠时，保留原视频、已验固定采样或人工片段及Unknown，不通过放松条件或更高MCQ分数自行签发grounding。

<!-- source-family:SF-2025-ARXIV-2509-18041 -->

### 第二跳的关系信息可能来自问题，也可能来自 Bridge

多跳检索还要决定**第二跳到底由哪个对象承担关系信息**。问题已包含决定答案关系的描述时，继续以原 query 为锚能避免第一跳噪声扩散；若原问题缺少关键实体或关系、必须由第一跳文档提供，question-only embedding 又可能忽略真正的桥接信息。一条条件分支先从第一跳文档挑选 relation-bearing sentence，再由 query 与 bridge 的表面特征二元选择 question-only 或 question/bridge union；选中 union 后使用冻结的混合系数，而不是让路由概率直接控制连续权重。路由器决定第二跳的评分方式，不赋予桥接文档事实权威；第一跳正确性、候选池和后续 sufficiency 仍需独立验收。

该分支用更细的信息角色换取 sentence selector、路由标注与迁移误差。[两跳实验](https://arxiv.org/html/2604.09019v1)只评价第一跳正确的子集，分析中的 Gaussian-score AUC 也依赖分布假设。主配置在三个数据集都冻结混合系数 α=0.25，受测迁移结果为正，但一项不显著；另用路由概率连续调权的消融虽提高域内结果，却降低迁移收益并出现负增益。它支持保守固定权重与自适应权重须分别验收，不证明开放检索的 no-regret 保证。关系角色不清、第一跳不可靠或校准样本不足时，保留 question-only、query/bridge union fusion 与固定 hybrid 基线；不要用更复杂路由掩盖错误的 bridge evidence。<!-- source-family:SF-2026-ARXIV-2604-09019 -->

对于事实密集、反复查询的语料，桥接关系还可以在写入时预组织：保留指向原文的 entity/event 与 QA 对，查询只分解一次，以实体 lexical 与 QA dense 双索引召回并重排，再用当前 QA 的答案实体实例化下一跳，按有界 beam 选择链，最后只把链上的 QA 送入 reader。这样把每跳 LLM 生成的部分工作移到前置抽取与索引，不必让读取控制器每次重新组织相同事实；派生 QA、关联和链分数仍不是独立事实来源，最终回答应可回指原始证据。原 chunk 与逐跳查询在写入预算低、叙事自由或未来问题难以预知时仍然合理。

这条分支用昂贵写入、实体消歧、双索引与更新维护换取更窄的查询上下文，而不是保证全生命周期更便宜。[受限 QA-chain 实验](https://arxiv.org/html/2602.15156v1)中，MuSiQue 11656 passages 的写入为100.1分钟、读取3.3秒/query，对照 dense index 为1.9分钟、1.3秒/query；减少 answer-context tokens 不代表抽取、分解、重排与回答总成本下降。开放模型抽取缺失 verb/QA 边、错误实体或旧关联都可能截断真正证据，叙事与多模态范围亦未验。应保存 source span、索引/抽取版本和删除传播；缺桥接信息或 provenance 失效时回读原 chunks、扩大检索或回退普通 hybrid，不让较短的证据链自认证充分性。<!-- source-family:SF-2026-ARXIV-2602-15156 -->

预组织的关系也可以成为跨端共享的解码上下文，而不随每条消息重新发送完整文字：发送端把当前输入链接到同一静态知识图中的实体，仅传节点标识，接收端按本地图恢复关系和描述，再交给语言模型生成。[KGRAG-SC的受限分支](https://arxiv.org/html/2509.04801v1)因此把载荷压缩与共享先验分开；节点集合不唯一指定原句的关系、否定或数量，丢弃无效标识也无法发现映到另一合法节点的错误，流畅生成不能认证源内容已经恢复。所谓最小连通子图实际采用一跳扩展且可能断连，只保最大分量还会删去合法信息；结构中心性保护只是资源分配代理，不是语义重要性的真值。图版本、标识映射、接收成员和生成器须共同绑定，完整建图与同步、检索、双侧生成和传输保护均计费；有噪对照的未编码文本基线不提供同保护预算下的普遍优势，高质量信道也可由原文路径胜出。共享图不同步、关系不充分或独立保真/全费验收失败时，保留显式文字或triple、原始证据和可靠传输，而不让更短标识或更高embedding相似度自签无损通信。
<!-- source-family:SF-2025-ARXIV-2509-04801 -->

### 生成 Document Identifier 把排序压力移到编码与解码

显式检索先把 query 映到查询表示，再在外部索引中比较对象；生成式检索则学习 p(id|x)，生成一串标识，再由目录解析为对象。后者没有取消目录责任：码本定义区分单位，trie 可约束合法 prefix，resolver 决定最终对象，授权与原文回读仍另行执行。固定目录、可训练配对和较稳定对象适合承担这种参数化映射；精确新词、频繁更新或删除义务强时，显式倒排/向量索引依然容易维护。

目录变大时，要分开算训练覆盖和读出成本。[MS MARCO 的规模对照](https://arxiv.org/pdf/2305.11841v1#page=9)把语料从 10 万扩到 100 万、880 万 passages，但有标注训练查询覆盖的文档比例也从 92.9% 降到 51.6%、5.8%；为文档合成查询能补训练覆盖，大库上的受测生成式方案仍落后同一评测协议的 GTR 双塔，不能把差距只归给库大小。原子 ID 一次投影和 softmax 就能给所有 ID 打分，但输出词表随目录增长；顺序 ID 的输出词表较小，却多付 ID 长度和 beam 宽度带来的解码成本。比较时分别计合成查询、建库训练和在线解码，在同一语料与评测协议下保留显式索引作对照及回退。合成查询不是新文档的热更新机制，也不验证真实相关性；离线排名和 FLOPs 不证明服务 SLO。<!-- source-family:SF-2023-ARXIV-2305-11841 -->

如果消费者要的是原文证据，也可让模型在回答前直接生成语料中存在的连续片段，而不先生成文档 ID。[RetroLLM 的受限实现](https://arxiv.org/html/2412.11919v1#S3)用 FM-index 限制证据前缀可延伸到哪些原文，先以线索缩小文档集合，再用对应原文窗口的相关性为后续 token 调分。这个约束只能保证索引里的字符串资格，不能保证相关性；全库朴素约束的问答结果甚至劣于不加约束，因为早期选错一个合法前缀就可能淘汰正确证据。索引身份、原文回读、访问控制与答案依据仍须独立验证；额外的建索引、线索、窗口重排和逐 token 解码都计费。线索遗漏或数据频繁变化时可保留显式检索再读原文，不把证据确实存在当答案正确的证明。<!-- source-family:SF-2024-ARXIV-2412-11919 -->

回到生成 ID 的路径，即使每条 ID 都合法，局部 prefix 最优也不等于最终对象最优。设完整 ID 为 A1、A2、B1，模型概率分别是 0.3、0.3、0.4；第一步的 A 总质量为 0.6，greedy 会先选 A，却丢掉概率最高的 B1。Beam 可以保留更多 prefix，但付出额外状态与解码费用；前缀共享、标识长度和排序训练还会改变这项取舍。下面先比较标识如何填入、怎样区分对象和给排序信用，再讨论特征读取、长度与目录更新；所有代理最后仍要回到真实对象覆盖。

还有一条替代分支：不把 query 与 document 都压成一个向量，而让模型生成 document identifier，再由标识解析对应文档。它绕开单向量匹配的部分表达限制，却把区分压力移到 identifier、解码和评分链：相关与不相关文档若共享同一 ngram，生成出它不等于选中了相关文档；beam search 即使恢复部分 recall，也可能持续剪掉真正能区分两者的标识。因此要分别测标识覆盖、难负例区分及最终排序，并版本化标识到文档的映射、corpus 与解码规则。

生成document identifier也不必始终按左到右prefix提交：可从全mask标识开始，一轮共同预测尚未填入的位置，再按confidence、margin或entropy选一部分位置固定，下一轮只继续处理剩余mask。[一条受限离散去噪检索分支](https://arxiv.org/html/2511.08150v1)因而改变了标识内部的填入顺序，而不是生成连续检索向量后作最近邻；已unmask位置在该分支中保留，早期填错并不自动得到任意重写。预测排序只是提交提案，不认证token、对象或相关性正确，固定长度/padding、码本或文字标识与对象映射仍共同定义索引身份。

训练时对标识的去噪似然也不等于直接优化完整检索排序；多条query改写和中间去噪候选，仍须去重、检查有效映射并独立评价相关性。输出未被目录约束时尤其不能由一串看似合理的ID跳过合法性检查，合法ID亦不保证召回所需证据。更多步骤、候选或更大模型各自改变质量和费用，有限小库及不同预训练/造数条件不支持范式普胜。全部原模型与配对数据、embedding/量化码本、训练、多步forward、改写/filter/映射与目录更新及最终reader回归均付费；碰撞、非法输出、冻结错误位或净质量预算失配时，保留原AR标识、显式dense/lexical-hybrid检索及原文核验，不由无外部dense index或局部检索均分批准免维护、答案正确和服务加速。

<!-- source-family:SF-2025-ARXIV-2511-08150 -->

#### 码的可区分性、生成覆盖与对象曝光是三份分母

标识的训练还须同时处理“哪些视图应共用粗码”和“哪些对象必须在细码分开”，不能仅用量化后近邻质量验收生成retriever。一条[受限视觉SID分支](https://arxiv.org/html/2510.05759v1#S3)在浅层以多view对比约束对齐残差码，深层再编码视觉residual与对象统计；前者鼓励共享、后者补区分，两者不自动保证唯一标识。其离线对照中，量化ANN很强的编码仍可难以被生成器正确解码，故码覆盖/碰撞、ANN邻域与AR解码排序应分别验收，不能让任一代理代签全链。业务统计与目录改变还会改变标识支持，合法trie输出不认证对象唯一、相关或真实偏好。全部日志/标签、视觉与类别编码、码本/残差量化、生成器训练、beam与映射维护均付费；原在线实验受作者撤回说明影响，不采用其增益或部署性能。目录、冷尾或净质量失配时，保dense ANN/lexical-hybrid、原映射与独立相关性检查，不由end-to-end标签批准省掉索引责任、在线净速或真实业务效果。

<!-- source-family:SF-2025-ARXIV-2510-05759 -->

标识也可以随文档重构和检索目标一起训练，而不先给每份文档指定固定名字。[GenRet v1 §3.3.1、§5.4–5.5](https://arxiv.org/html/2304.04171v1#S3.SS3.SSS1)逐阶段加一位离散码，训练新一位时固定已学前缀，用重构、承诺及查询到 ID 的损失约束它。这是在训练中保护前缀，不是提前提交推理解码位置，也不保证换码本、目录或 checkpoint 时兼容。未见文档可以先编码，但还要入合法目录；论文撞码时返回全部匹配文档并任意打乱，部署不能把这个顺序当排序，须保留一对多映射并在对象层验首位和长尾。表中索引耗时不含神经训练，在线时延还随 Top-K 改变；码本训练、索引与合法前缀维护、解码及回归须分账。覆盖、排序或更新不合时，保原映射和显式候选检索，不由可生成 ID 推出无索引、无损兼容或更快服务。<!-- source-family:SF-2023-ARXIV-2304-04171 -->

检查生成标识的覆盖时，还要区分每层码的边际频率、完整prefix路径与最终对象曝光：各层都用了很多码，不证明联合组合、长尾对象或相关答案被覆盖；类别熵上升也可与item coverage下降或曝光更集中同时发生。[受限闭环模拟](https://arxiv.org/html/2606.17707v1#S3)逐轮消费LLM模拟用户的选择重训推荐器，再按曝光对象回查SID/CID各层码，所得分布不是模型activation或真实用户belief。相同码本架构仍可能使用不同文字/协同预训信号，尺度与架构差额不唯一归因tokenization；单配置一条轨迹、局部反向结果及未校准模拟用户，不授自然人信息茧房或普遍消偏结论。应联合保存目录/码本、完整ID到对象映射、曝光/反馈历史和各项分母，分验层边际、路径/对象支持及独立相关性。模拟交互、reflection、每轮重训、全目录统计和独立用户回归均付费；反馈或覆盖代理失配时，保原映射、显式候选与lexical/hybrid、独立对象验收，不由更高code熵批准真实偏好多样性或检索安全。<!-- source-family:SF-2026-ARXIV-2606-17707 -->

#### 排序监督与合法 Prefix 不保证正确对象排在首位

生成标识的监督也不一定只是 next-token likelihood：检索消费者需要相对排序，均匀拟合 teacher 的每个标识未必保持靠前对象的优先级。一个排序分支按 item rank 重权，并在每个 trie prefix 上聚合其下所有有效 document ID 的未来概率质量，再用该边际概率决定 token 权重，减少共享 prefix 对排序信号的混淆。条件表达力分析说明，单向量 Euclidean 检索有完整排序容量边界，而足够强的 AR hidden function 配合满秩输出表示可表达更广排序；这不是有限模型必然学得、检索真值或生产优越性证明。<!-- source-family:SF-2026-ARXIV-2601-05588 -->

[受限 WordNet/ESCI 对照](https://arxiv.org/html/2601.05588v1)以embedding排序作teacher，trie边际目标可提高nDCG却降低R@1；因此排序平均收益不能替代首位结果验收。teacher forcing 的prefix与实际生成prefix仍可能错配，trie、corpus映射和排名监督增加构建/更新成本，greedy likelihood proxy也不是全库beam吞吐证据。teacher不可信、语料变化快或预算不足时，普通likelihood、DE/CE及lexical/hybrid仍合理，标识覆盖、排序与端到端成本继续分验。

#### 解码时的特征、长度与混合输出改变执行预算

生成标识时，外部feature不必在第一步全部注入：可让当前SID prefix与请求共同决定是否取feature，再将真实返回编码为后续解码的observation；触发tool的token与回灌的feature值属于不同接口。[受限prefix-aware检索分支](https://arxiv.org/html/2610.26831v1#S4)用目标item的feature相容性和prefix内区分度构造监督，线上则由模型在各beam前缀提出调用，不能把训练时gold选择权带入部署。该设计提供when/where分工，不保证每次调用有益；相同骨干、码本和数据下的动态/固定注入对照仍须结合参数、预算与局部反退解释，选择后tool beam更常命中也不是唯一因果证明。码本/trie、feature服务、observation编码、训练曝光、各beam额外调用和全部解码都计费，省长历史token也可比no-feature更贵。feature漂移、来源不明或预算/召回退化时，保留静态已验feature、普通ID解码与lexical/hybrid检索，并继续检查对象映射、权限与答案原文支持。<!-- source-family:SF-2026-ARXIV-2610-26831 -->

标识长度也可以成为单独的预算变量。固定长度离散码便于统一解码和映射；若热门对象更容易压缩，一条受限分支可让 AR content code 共享词表，同时另学不使用 EOS 的 stopping hazard，以截断几何长度先验、期望长度惩罚和 prefix 加权重建权衡表达与长度。长度选择不等于内容正确，同一符号共享语义只是结构假设，短码仍可能碰撞；下游追加 unique ID 的处理又带回标识和解析成本，因此 code、stop、decoder 与映射应共同版本化，这属于工程要求。[推荐式生成标识实验](https://arxiv.org/html/2602.16375v1)按交互频率加权重建，不能替代均匀 catalog 覆盖；固定512-token历史下较短码能容纳更多事件，也不能读成相同事件预算的纯质量改进。冷尾对象可能更长，部分数据集重建仍逊于固定码基线；更强长度惩罚可伤重建，扩大最大长度或词表也会增加训练和输出头成本。该有限评价没有测开放 RAG 部署延迟、beam或生产 SLO，较短码不自动等于加速；碰撞、冷尾或更新成本越界时，保留固定标识、lexical/hybrid 与显式映射回退。<!-- source-family:SF-2026-ARXIV-2602-16375 -->

目录标识还可以与自然语言在同一输出序列中混排。先从内容表示构建按对象类型区分的离散码，扩展输入 embedding 和输出头；冻结原 backbone，仅对齐新标识参数，再进入共同的指令训练。生成时只在标识 span 内用目录 prefix trie 限制后续 token，普通文本继续按语言模型生成。它把外部候选检索的一部分工作移入模型，却仍依赖目录、码本与解析映射；多个对象共用同一码时还要选择 canonical 对象，生成合法标识既不保证对象唯一，也不保证推荐相关或解释真实。

[受限混合标识实验](https://arxiv.org/html/2603.17533v1)支持这一接口，不证明开放 RAG 可以省掉证据检索或权限检查。冷启动评价有反退，直接拿学得的标识 token embedding 做 kNN 也失败；自然语言解释主要由 LLM judge 评分，混合输出没有对应 baseline。冻结对齐阶段的语言保持不能外推到后续全参数训练；内容编码、量化、蒸馏、训练、trie/碰撞映射维护与 beam 都付费，代码较短不等于服务更快。目录漂移、碰撞或质量预算越界时，保留显式检索、lexical/hybrid 与独立支持性检查，不让 catalog-valid 输出自认证正确。<!-- source-family:SF-2026-ARXIV-2603-17533 -->

#### 目录迁移必须同时保住 Namespace 与对象映射

目录更新还会把标识的语义与模型的 token namespace 分开。保留旧离散码易于复用 checkpoint，却可能把新交互下的关系冻结在旧编码；重建全部码又会让同一个 token ID 指向另一组对象。一个可选迁移分支先在新旧共有对象上统计各 codebook 位置的 token 对应，再求一对一映射，把新码重命名到旧词表内，随后从旧 checkpoint 做有限微调。未被共有对象覆盖的 token 仍要补配，因此映射的重叠人口、codebook 位置、目录版本和 consumer checkpoint 应一并保存；复用了词表编号不等于每个对象的语义、排名或模型行为被原样保留。<!-- source-family:SF-2026-ARXIV-2604-13273 -->

这条分支用重建表示、量化、匹配与微调成本，换取不必重新训练整个生成 retriever 的局部质量—预算取舍。它不能从一对一重命名推出无需适配，更不适用于所有冷启动对象与任意 drift；有限时序实验中，从头重训仍在部分数据和检索 cutoff 上更好，最优匹配与较轻 greedy 也各有反側。少训练 FLOPs 主要来自 warm-start，CPU 匹配、目录/trie更新、原表示训练和实际解码都仍付费。共有对象不足、语义漂移大或新旧 consumer 回归失败时，保留旧映射、重训或显式检索路径，分别验目录有效性、对象覆盖与目标排序，不让标识迁移自己批准事实或兼容性。

更新目录时，不一定每次都重建码并适配生成模型；还可预先留出尚未绑定具体词义的标识位，在训练中让模型练习把输入中的这些位路由到输出，再在部署时把新词确定地映到某个预留位，并同步更新标识到目标对象的查找表。[受限可编辑标识分支](https://arxiv.org/html/2606.13533v1#S3.SS4.SSS4)把“符号可被生成”“路由行为已学会”与“这次绑定哪组对象”分成三个接口，最后一项可以走外部资源刷新而不改模型权重；这不是模型无需训练，也不让一次词典命中保证模型必然保留该位或召回全部对象。

这种更新受预留容量、属性分组和代表选择限制，同一码还可能解析多个对象；旧位复用、更换绑定或资源刷新不一致都会影响已有请求，词典、码本、consumer checkpoint 与对象映射须共同留版本。受限注入词实验的激活率仍低于倒排检索，生成候选被激活也不等最终相关、授权或业务效果；数小时刷新不是即时一致性。词典/标签制备、路由监督、预留输出头、全部解码/查表与独立新旧目录回归都付费；容量、质量或刷新资格不合时，保留显式倒排/hybrid、原绑定与经核验的重训/迁移，不由“参数不更新”签发免费维护、必达召回或完整分支可替代。
<!-- source-family:SF-2026-ARXIV-2606-13533 -->

固定 document identifier 仍不能保证内部访问路径不变。一个参数化检索分支在共同初训后，先适配 backbone，再冻结 query、keys、输出 embedding 与 backbone，只按当前访问频率乘逆历史频率筛选少量 value 行更新，并保护历史高使用行；通过 trie-valid 标识分数作 residual 修正。[受限增量检索对照](https://arxiv.org/html/2604.23388v1#S4)支持把路由适配与记忆内容写入分开，却不能让第二阶段修复第一阶段已经改变的 hidden→routing，也不保证旧文档映射或排名保持。保护比例与更新行数是保留和新检索质量的工作点，更多行更新收益可能很小；外部索引仍更稳定。历史计数、保护集合、两阶段训练、trie 与映射维护都付费，未提供完整 wall-time 或服务吞吐。持续漂移、删除/引用义务或旧查询回归无法验收时，保留显式外部检索与原 checkpoint，不由合法标识或冻结第二阶段签发知识正确和无遗忘保证。<!-- source-family:SF-2026-ARXIV-2604-23388 -->

也可以固定共同的生成索引base，不覆盖旧参数，而为每批新增表分别训练FFN LoRA，保留稳定tabid；查询时各分支独立beam生成候选，再与训练阶段为候选表生成的synthetic-query pool匹配，只选择一个分支的结果。这个[受限增量表检索分支](https://arxiv.org/html/2504.21282v1#S3)把参数遗忘压力转成分支容量和选择错误，不是把全部候选统一重排，也不是把LoRA权重混成一次推断；候选来自哪个batch、adapter、trie与映射，以及供选择的生成query都应有共同版本身份。原串行执行的延迟随分支数增加，并行执行实际复制完整base、显存也随批数增加，单base多LoRA的encoder-decoder共享只是未来优化，不能用隔离参数量推定已实现该运行时。三个静态表集的有限增量模拟不授动态删除或多表答案保证，长表检索有退步，文中P@K实际是每题唯一真表的top-K命中比例而非通常precision。新增训练、query制备、各分支beam/选择与映射维护均付费；路由、旧查询回归或容量不合适时，保留显式外部索引、固定checkpoint和lexical/hybrid回退，生成合法表ID不认证答案有据。
<!-- source-family:SF-2025-ARXIV-2504-21282 -->

这种分支增加标识维护、beam 和更新成本；精确符号查询、快速变更语料仍可优先 lexical 或 hybrid 检索。[生成式检索的受控反例](https://arxiv.org/html/2604.05764v1)来自 SEAL/MINDER 与 LIMIT-H/HS，oracle pseudo-query 只是诊断上界，不是部署输入，也不证明所有生成式检索必然失败。<!-- source-family:SF-2026-ARXIV-2604-05764 -->

### 异构检索统一计划与身份，不强求统一表示

当知识库同时包含 text、table、graph、image 或 executable corpus 时，“统一检索”不应意味着把所有对象强行
压成同一种 vector。更稳定的抽象是统一 query plan 与 evidence identity，同时保留 modality-native operators：

```text
typed query and authorization
→ route to lexical / dense / table / graph / media operator
→ operator-native candidate construction
→ normalize provenance and confidence
→ cross-source rerank / pack / verify
```

这保留了各类索引的 inductive bias，也让 operator failure 可归因；代价是 routing error、score calibration、
materialization cost 与跨源去重。Corpus 小且同质时单一 index 更简单。OmniRetrieval 只在其受限 heterogeneous KB
合同下证明统一 orchestration 的可行性；GrepSeek 则提醒 code/frozen corpus 可把 `rg/grep` pipeline 本身作为 typed
retrieval program，并只并行 shard-independent transformations。它们都不证明 semantic retrieval 或 lexical search
可以普遍取代另一方。

对程序化检索，分片并行必须按完整算子链授资格，而不只看各shard可独立读取。固定logical corpus、全局行序和locale后，局部filter的有序concat、HEAD的剩余额度与COUNT求和可分别验等价；无法证明可分解的flags或组合保全局串行。[GrepSeek Mayv1的受限引擎说明](https://arxiv.org/html/2605.29307v1#A2)不支持任意sort/uniq都byte-exact：K=2时shards(a,a,b)/(a,c,d)，每片先sort/head再全局uniq/head得到(a,c)，而完整sort/uniq/head应为(a,b)。本地先uniq的另一实现可以避开该例，所以这是描述与算子顺序的资格缺口，不宣未核代码必错；截断、去重、parse与fallback版本应进入query-program identity。Answer-aware teacher制备与盲Planner也不证明无未来泄漏，F1重叠不认证证据真实。全部corpus staging/副本/缓存、命令分类、工具输出、fallback与训练/回归计费，局部shell加速不抵消端到端可慢dense；等价或预算不合时，保原串行程序、普通lexical/dense/hybrid与可回读原文，不让并行结果自行取得support authority。<!-- source-family:SF-2026-ARXIV-2605-29307 -->

检索结果的消费也可以进入 native speech 的内部条件分支，而不先等待完整文字回答再串接 TTS。一个受限分支为异步检索预留有界 reference 输入，把取回文本编码为隐藏表示，并经可学习的加性分支交给当前 speech consumer；检索、reference 的有效期与 consumer 的接纳是三个接口，语音持续生成不表示新证据已被读到或回答已正确。[MoshiRAG 的有限对照](https://arxiv.org/html/2604.12928v1#S3)支持这一消费路径，但 reference-slot 的时间／帧单位须明定，不能按未统一的字面索引拼成实现；GT reference 与特权插入人口也不是部署检索收益。检索、编码、reference branch、语音 codec 与全部生成费用分别结算，两 H100 和假定的检索时延不授整链实时 SLO；deadline、来源支持或质量失配时，回退原 speech 路径、延后回答／明确未取得证据或较可控的文字检索链，而不让较早出声代替有效的 evidence adoption。<!-- source-family:SF-2026-ARXIV-2604-12928 -->

### 返回前执行授权，返回后分别验交接与采用

Authorization 必须在返回内容前执行。先全局检索再让模型“忽略无权内容”，已经发生数据泄露。

检索入口若已解析一个对象，交接时还需区分“这个对象是否被正确选中”和“它是否被送到 reader”。只有任务合同明确要求保留该对象且授权有效时，才应按稳定 identity 直接解析并预留 Context 位置，让语义 ranking 补充其他证据，而不是把已选对象重新交给相似度竞争。验证也要分开检查 selection、handoff 和最终回答：对象成功送达不证明选对了，更不等于召回了数据集标注的全部证据。预留位置会挤占预算，也可能保留错误选择；没有 selected-return 要求的开放检索仍可完全由 ranking 决定返回集合。

对固定source集合，可先分别声明retention与omission使用的输出predicate：前者检查包含所选source组的全部supersets是否都满足其判据，后者检查与该组不相交、即补集的全部subsets是否都满足另一份已声明判据。[受限rule provenance](https://arxiv.org/html/2510.22689v1#S3)中的两个O都要求为一；例子可分别选incorrect与correct，不允许默将同一个O取反。省略一组source后仍满足某判据，不等于这组source对相反判据必不可删。合同固定模型、解码、原顺序、context和判据，不是source内容真实或模型内部唯一因果证明；单调剪枝与mask缓存减少重复调用，却不消除power-set最坏的指数查询和存储，所谓100%仅指这份有限穷举合同。规则搜索、全部输出、缓存和独立事实复核均计费。集合或模型变化、随机性/判据不稳时，保原检索证据、较小局部干预和Unknown，不把一条可解释规则迁为任意新文档的来源保证。
<!-- source-family:SF-2025-ARXIV-2510-22689 -->

### Retrieval Format 也是输入身份

只按语义相关性选择文档，在来源都是自然语言、序列化近似一致时足够；当知识图谱 triple、表格或重复 slot 与正文共同进入 context，delimiter 和结构重复会独立争夺 attention，即使内容语义等价也可能改变答案。RAG pipeline 因此应把 serialization format 与 content provenance 一起版本化，并在 Evaluation 中将 source relevance 与 format-induced attention capture 分开消融。

Flattening 或改变分隔符可以作为低成本 mitigation，却可能丢失结构关系，局部 attention 变化也不等于答案正确。结构化检索确实需要 schema 时继续保留原格式；干预收益不稳定或下游任务依赖结构时，回退原 serialization 并由答案级 verifier 判断。现有证据只支持作者任务中的格式效应和部分缓解，不证明统一扁平化对所有 RAG 都更优。
<!-- source-family:SF-2026-ARXIV-2606-11198 -->

输入格式的收益还可能来自答案模板，而不是更可靠的证据恢复。若规则抽取器在受控数据上接近满分，可在经语义核对的子集移除显式答案措辞，并让一条特权 oracle 直接提供已知支持的候选，分别比较模型抽取、候选归一化与后置组装。[受限模板诊断](https://arxiv.org/html/2606.12903v1)中，模板消失后方法次序反转、oracle 仍好，提示先检查 candidate recovery，而不把结构化输出或确定性组装本身当成正确性的来源。

原集合与改写子集人口不同，均值差额不能全归给单一模板；privileged candidate 也不能移作线上已得到的证据。词面匹配、未输出 unsupported 内容与完整正确回答是不同观察对象，少答甚至可能使前两项更好。应保存来源 records、可见字段、抽取 candidates、修复前后与实际支持跨度，计入全部抽取/repair/组装调用和独立语义回归；候选缺失、改写变义或评价失准时，保留原文直读、较窄抽取与 Unknown，不由零违规词或 schema 合法批准无幻觉和开放检索泛化。
<!-- source-family:SF-2026-ARXIV-2606-12903 -->

内容相关也不代表可按当前procedure使用。固定任务、已选skill和答案空间，只改变检索内容与skill的支持/冲突关系，可以把reader的procedure遵循与一般事实问答分开验收。[受限matched-source诊断](https://arxiv.org/html/2610.25827v1#S4)在生成初期选定位置替换residual或attention贡献，发现value替换比只换attentionweight修复更多答案偏好；信号还可传播到原检索span之外，因此只看该span的attention不够定位影响。位置按完整trace的margin选、替换又需要supportive反事实，不能直接当线上可见检测器或已验通用修复。Synthetic语义字段匹配和字面答案atoms不保证开放事实真值，局部margin恢复也不等全回答安全。配对制备、内态双run、方向拟合/干预和最终答案核验都计费；skill资格、冲突边界或干预副作用不明时，保留原source、显式procedure检查与较窄可信context，不由相关性、attentionweight或修复margin自动批准采用。<!-- source-family:SF-2026-ARXIV-2610-25827 -->

在 reader 之前，format 也会改变同一表格的检索 embedding。一条训练侧分支让同表的多个 serialization 形成 centroid 目标，只训练 table adapter、冻结 query encoder；线上仍编码一个选定 view，而非每次展开全部格式。它试图使表格表示减少对 format 的敏感度，和后续 reader 的 attention capture 是两个不同 owner 接口；所谓消除 format shift 依赖表示偏移假设，不是已证明任意格式不变。<!-- source-family:SF-2026-ARXIV-2604-24040 -->

多格式训练增加 adapter、样本构造与 corpus re-encoding 成本，必须把 format set、adapter revision 和索引版本绑定。作者对照中 SPLADE 及部分强格式会退步，说明 centroid 并非统一优胜目标；线上 format 已稳定、强 baseline 更好或重编码预算不足时，继续原单 view 索引，并分别检查召回和最终答案，不用 embedding 接近代替答案质量。

来源差异还会在 reader 之前进入 retriever 的训练分布。即使 human 文档与改写文档按假设表达相同事实，训练 stage、配对 query 和正负样本来源也可能改变二者的排名倾向；不能只凭 source 名称、文本流畅度或语言模型 perplexity 推断召回公平。升级 encoder 或微调语料时，应在固定 query 人口、语义配对文档和索引协议下比较两类来源的 ranking/recall，再把 reader 的格式效应另行测量。这里审计的是检索选择，而非判断哪种来源为真。<!-- source-family:SF-2026-ARXIV-2602-10833 -->

配对构造、重新编码与分来源回归有成本，改写也可能悄悄改变实体和事实。[受限训练阶段对照](https://arxiv.org/html/2602.10833v1)呈现随模型和数据变化的方向，合成微调后仍存在偏 human 的配置；重新接回 LM head 的概率代理也未解释全部偏置，不能推普遍 pro-LLM 或无任何流畅度影响。来源质量或配对假设不可靠时，保留原 encoder/索引、独立相关性标注和人工事实审计；不能用更低 perplexity 或更高某来源排名批准替换。

持续加入合成文档时，来源评价还应把四个人口分开：全 corpus 的合成份额、实际 top-k 的曝光份额、答案显式引用的来源份额，以及答案对独立 reference 的质量。它们是不同测量接口：来源 origin 不是真值，显式 citation 也不揭示模型所有隐藏使用；曝光上升而答案分数暂时稳定，不能证明语料生态无损。[受限注入模拟](https://arxiv.org/html/2602.16136v1)分别运行 SEO 式重写与实体替换 abuse，未证明二者构成真实网络的时序循环；生成、排序、回答同模型家族的相关盲点和有限 judge/reference 又限制外推。逐轮检索/回答、来源标记与独立事实审计增加成本；provenance graph 或 ingest filter 是待验证防御，不是原实验已测得的修复。来源身份不清或质量退化时，保留原可信 corpus、检索/回答对照与人工事实核验，不以单一 aggregate 分数批准继续注入。<!-- source-family:SF-2026-ARXIV-2602-16136 -->

### Speculative Retrieval Draft 必须经过 Accept / Fallback


每次查询都执行完整检索，在 corpus 大、检索链深时可靠但把全部延迟暴露给 TTFT。若历史缓存中存在与当前 query 同源或高度同构的查询，可以先从窄 cache/fuzzy channel 产生 candidate documents，形成 retrieval draft；关键是 draft 不能因为“看起来相似”就直接进入 Context。

Speculative retriever 只拥有 draft proposal 和 reference-query identity。Validator 必须检查 cached query、其已知相关文档与当前 query 的关系，在代理条件满足时 accept；否则回退完整 retrieval。Context packer 只接收已经通过授权、freshness 和 accept gate 的 documents。这样把省略全库检索的决定变成显式状态，而不是 cache hit 的隐式副作用。

代理验证比调用强 evaluator 便宜，却会引入 homology false positive、过期 cache、错误 golden-document identity 和分布漂移；接受错误会直接牺牲 recall。高风险 claim、query 关系不足、corpus revision 不一致或 validator 未校准时必须执行完整检索。作者的 latency/accuracy 结果只证明所披露数据集与 pipeline，不证明开放域或生产尾延迟。

<!-- source-family:SF-2026-ARXIV-2604-20452 -->

### 廉价语义过滤只缩小候选，不认证事实

当检索扩为两表的语义pair判定时，可先让模型提出逐行feature extractor与廉价distance，用CNF筛掉大部分pair，再让同一昂贵predicate复核全部阳性。[FDJ](https://arxiv.org/html/2512.05399v1#S3)将scaffold构造和阈值校准分开：固定scaffold/判定器后，另取独立、均匀不放回的阳性样本；其recall界还依赖样本数、目标及原式条件，CNF扩展在clause内共用归一阈值，不能任意逐项调阈值后照用。所谓precision1只相对该predicate，不授真实entity matching真值。六数据集的调用以GT模拟并按token价格估费，尚非真实LLM错误或wallclock验证，Police还几无收益；构造、抽样、feature和全阳性复核都付费。应绑定表/pair人口、predicate、scaffold、两份样本与误差预算，域、支持或净费用不合时保直接predicate、可信blocking与独立标签核验，不由廉价过滤或形式recall界批准全域语义正确和净加速。
<!-- source-family:SF-2025-ARXIV-2512-05399 -->

### Tenant Filter 必须在检索内核中前置执行

这里开始改变的是候选搜索的物理执行，而不是文档事实本身。全库扫描会为每个向量计算距离，简单且可精确比较，但计算与读取随库规模增长；图 ANN 只沿有限前沿探索，以候选遗漏换较小查询预算。Filter 又引入两种不同集合：允许搜索经过的节点，以及最终有资格返回的对象。若通往合格邻居的路径经过不满足 metadata 的节点，遍历时立即剪掉它可能破坏候选覆盖；放宽导航并不放宽最终返回条件，更不能因此允许读取或向无权消费者暴露受保护内容。索引布局、搜索近似与证据授权必须各自验收。

在多租户向量检索中，先取全局 top-k 再按 ACL 丢弃结果，只在授权集合不稀疏时尚可接受；当 tenant 只拥有很小的 candidate partition，未授权向量会同时占用 score budget 与 top-k slot，over-fetch 也无法稳定恢复 recall。Tenant / ACL policy 应由可信控制面决定，并在 ANN kernel 的 candidate admission 之前执行；index 只消费不可伪造的 allowlist，不能自行解释用户身份。

Kernel pre-filter 用执行耦合与可能的数据倾斜换回安全和 recall；per-tenant index 隔离更强，却增加内存、build 与 freshness 成本。Codebook-oblivious quantization 只能消除一种 corpus-trained codebook channel，不是 embedding privacy 证明；query、access pattern、compressed vector 与 calibration statistics 仍需第 71、72 章的隔离和 threat model。

不同 agent 反复访问重叠语料时，独立索引最易隔离，却会为宽 scope 查询重复 coarse 导航。一个性能分支让每个 scope 保留自己的 coarse graph，再以 inter-graph portals 连到 static graph；fine vectors 仍只存一份，每个 static cluster 另存 agent-specific 的近期 local vector IDs，优先访问该 profile，而不是复制 embeddings。这里的 scope/profile 只决定搜索路径，可信 allowlist 与最终 admission 仍决定权限，跨图可达不等于有权读取。[受限共享索引对照](https://arxiv.org/html/2602.21477v1)支持这层导航/访问次序分工，不采用其有歧义的连接概率公式；近期平均距离的 early-return 也不是 recall 证书，后台完整搜索仍计费。GPU 热 cluster 与 CPU 插入 buffer 可共同提供候选，新副本完成后再切换会增加双驻留、metadata、split 尖峰及读者/失效管理成本，不能由 async copy 授完整 publication 或 crash 一致性。有限 H100、MSMARCO/agent trace 的 ANN recall/latency不等端到端生产倍数或固定显存上界；共驻 weight/KV、scope churn、quality或freshness失配时保留独立索引、普通完整检索与已发布 snapshot，而不让 profile 命中率自认证证据充分。<!-- source-family:SF-2026-ARXIV-2602-21477 -->

<!-- semantic-body-binding:SF-2025-ARXIV-250501538-HONEYBEE:start -->
当租户权限由重叠 role graph 表达时，“一个 tenant 一个索引”会复制大量公共向量，而单一全局索引又让每次 query 承担复杂过滤。中间分支可以把稳定的 RBAC role/permission cut 编译成 ANN physical partitions，并对跨 partition 的热点向量做受控 replication。Policy owner 仍拥有 role graph 与 revision；index builder 只消费已签署的 partition plan，runtime 只在授权 partition 中搜索。它用更低查询过滤成本换 memory、update fan-out、role churn rebuild 和 policy/index 双版本一致性。角色稳定、重叠结构显著时值得考虑；权限频繁变化、小 corpus 或强隔离优先时，kernel pre-filter/per-tenant index 更透明。HONEYBEE 的 13.5×/90.4% 只属于作者 RBAC benchmark、HNSW 参数和 workload，不能成为通用向量数据库承诺。
<!-- semantic-body-binding:SF-2025-ARXIV-250501538-HONEYBEE:end -->

当过滤谓词是临时组合而非稳定 role cut 时，为每种谓词建物理分区会迅速耗尽索引与更新预算；但仅在稀疏近邻图上强制过滤，又可能把允许访问的诱导子图切成互不相通的片段。另一条条件分支不把谓词编进拓扑：先用向量几何构造较密的邻接，并以 clique cover 压缩重复边；查询时由可信 policy/filter owner 提供谓词结果，检索器只在合格节点中导航，并以多个起点缓解过滤后的断连。这里改变的是**候选可达性与索引表示**，不是把授权判断交给向量图，也不是省去最终 allowlist 验证。

这种 predicate-agnostic 路径把逐谓词索引成本换成更复杂的构建、邻接展开与多起点搜索；为取得有效起点，还要支付谓词位图预计算，或在低选择率时支付拒绝采样成本。目标 recall 接近 1 时，遍历成本仍可能急升。稳定 RBAC 可继续用受控分区，极小的授权集合可直接前筛/扫描，较低 recall 工作点也可能更适合普通 HNSW/ACORN。现有 [受限证据](https://arxiv.org/html/2604.22171v1)只比较作者的 CPU filtered-ANN 数据集、合成 Zipf 标签、Recall@k/QPS 与索引大小；没有证明真实 ACL churn、索引在线更新、RAG 答案质量或租户隔离正确性。若谓词身份、权限版本或索引 revision 无法绑定，先回退可信前筛与最终验证，不能用检索吞吐替代安全验收。

<!-- source-family:SF-2026-ARXIV-2604-22171 -->

内存图过滤还可以在邻接展开时保留有限失败节点作为通路，而不立即把它们丢掉：候选队列可暂存不满足性能predicate的bridge，结果heap仍只收合格节点；另用有界两跳stride补候选，并按运行中通过率决定是否回退完整扫描。[受限前沿扩展分支](https://arxiv.org/html/2607.00768v1#S4)要求visited、bridge预算、result容量与最终过滤分别维护，不是让不合格向量取得结果身份；若predicate代表访问权限，失败节点是否允许被读取还须可信授权，不能借性能路径跨越ACL。满heap时的skip gate会抑制bridge补入，局部期望候选数也不保证填满实际缺额，所以不采用忽略该gate的统一前沿下界、无stall或无recall损失保证；两跳stride亦非BR为0就自动消失。Exact fallback还要检查全部N条predicate，再对合格集计算距离，局部passrate与相关性会移动扫描交叉点。桥节点距离、过滤/visited、索引驻留与全扫描均付费；受测多线程per-query均时不等单请求P95或RAG答案收益。候选稀疏、相关结构或净费用失配时，保可信前筛/完整扫描、原HNSW/专用filtered索引与最终admission，而不以填前沿或平均加速批准通用召回和权限安全。<!-- source-family:SF-2026-ARXIV-2607-00768 -->

过滤还可由两种现有索引共同补候选，而不为每个谓词重建拓扑：全向量graph作主导航，按vector cluster为各数值属性建关系索引，让二者向同一个distance-ranked候选队列写入，并共享本query的visited状态。[Compass的受限协同接口](https://arxiv.org/html/2510.27141v1#S4)在局部邻域通过率低时从较近centroid的关系索引补合格点，逐步增大搜索宽度时保留候选/recycle状态，避免每档ef完全重启。局部passrate只是路径启发，不证明图已断开或覆盖已足；centroid近也不保证整cluster近，finiteef不是exact-k证书。Query向量/距离、完整predicate、corpus/index snapshot与两路状态须绑定，共享visited不提供跨query隔离、动态更新原子性或ACL授权。多属性当前仍可能只用一条属性B-tree再扫描其余条件，不把合取/析取等于任意SQL/UDF语义；空队列/不足合格点等未闭guard不拼完整终止recipe。全部graph/IVF/centroidgraph/各属性索引建设与驻留、bitmap/距离/谓词、候选循环与真实更新/召回回归均付费，单线程合成uniform属性QPS不代相关真实属性或服务P99。小维度/部分recall点和内存有反侧，OR通过率也不能一般直接相加。谓词/快照、召回或净费用不稳时，保可信前筛/直接扫描、已有HNSW/专用filtered索引与最终admission，不由共享队列或平均更快批准通用DBMS兼容、无遗漏与权限安全。
<!-- source-family:SF-2025-ARXIV-2510-27141 -->

检索数据面还可进入同一个模型快照，而不只在多个服务间统一计划：publish时用同一模型与item pool构建embedding、IVF clusters和属性signature，将这些索引保存为模型tensor，由同一runtime先算query、再过滤和搜索。[一条受限GPU分支](https://arxiv.org/html/2511.14881v1#S4)把每item的Bloom signature转置为按bit的行，合并query所需行得到紧凑item mask；IVF只对已probe的clusters计算过滤，融合的索引读取与dot-product直接消费item embeddings，避免先物化大中间tensor。它减少的是相同候选集合内的过滤、scratch和服务往返，不恢复未probe的近邻，也不因包装成一个snapshot就自动具备跨shard发布、在线增删或故障一致性。

这种融合以预制索引、GPU驻留和近似语义换在线工作量。Bloom positive membership仍有hash误报，直接取反还可能误删；后续ranking不是精确predicate verifier，因此任意NOT、ACL和其他硬约束必须保留可信精确检查，不能由吞吐替代授权。Int8搜索也有高recall工作点无法达到的反侧，新增神经重排的质量收益不能归给索引本身。原推荐流量的均值/回放和估算TCO不证明RAG答案、P99或全系统净收益；embedding/量化与聚类、全部index和scratch、更新/双snapshot、shard gather及完整质量回归均计费。候选/谓词身份、精度或净预算失配时，保留独立成熟索引、原精度与可信前筛/最终验证，而不由统一tensor接口批准任意布尔等价或无损检索。

<!-- source-family:SF-2025-ARXIV-2511-14881 -->

#### 过滤计划先比较可达性，再比较估计误差的代价

前筛先缩小合格集，适合集合很小时直接扫描，却可能损失图导航通路；后筛保留导航，却可能让不合格项挤占有限候选；遍历内过滤尝试平衡两者，又引入谓词检查与路径耦合。因此选择率只描述合格对象占多少，并不独自决定哪个计划更便宜：合格点的几何位置、所需 recall 与读取介质也会改变代价。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-16341:start -->
filtered ANN planner 应把 selectivity error 到 plan regret 的 phase boundary 作为切换条件，而不是用单一 pre/post/in-filter 规则。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-16341:end -->

估计选择率错了一点，可能只多算少量距离，也可能使计划越过扫描与图搜索的成本交叉点。Planner 应比较这项错误实际造成的额外代价，而不是把统计误差直接当作计划损失；缺少可靠 profile 或分布已变时，保留保守的已验计划、明确扫描预算和最终精确谓词核验。

#### 双端点谓词要共同参与索引，而非只在结果处求交

若资格同时由区间的两个端点决定，分别用两个标量索引召回再求交，可能先物化很大的中间集合。联合表示把两项限制放入同一候选构造，但必须保持原谓词语义：搜索可达性、路由边的有效性与最终资格仍是三个需要分别检查的条件。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-24204:start -->
把 interval predicate 的双端点约束映射为统一 2D dominance space；每个 predicate 拥有独立 UDG instance，patch edge 只在 validity 保持时补路由，避免两个 scalar index 的交集爆炸。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-24204:end -->

### Retrieval 可以预测未来需求，但必须允许取消与过期

同步检索只在问题明确后发起，语义可靠且控制简单，却把 retrieval latency 完整暴露给生成路径。predictive prefetch 根据当前 trajectory 预测后续 information demand，并让检索与生成重叠；prefetch controller 因而必须拥有 query revision、freshness deadline、cancellation 和最终 evidence admission，而不是把预取结果自动塞进 context。

收益是隐藏部分 IO 延迟；代价是误预测流量、过期证据和更大的 cache/context 压力。预测置信不足、数据快速变化或高风险 claim 出现时，回退同步检索与重新验证。exact-v1 只覆盖其披露任务、预测器、retriever 和延迟/有用性指标，不证明开放对话、不同知识库或生产尾延迟中的普遍收益。

<!-- source-family:SF-2026-ARXIV-2605-17989 -->

当检索被嵌在逐块生成中，完全等待最新一块结束会让检索器和生成器轮流空转。若任务容许检索近似，[PipeRAG](https://arxiv.org/html/2403.05676v1#S3)用落后若干 token 的窗口提前查库，并将返回文本左移，使其对齐即将生成的块。这不是预取后再用新 query 确认命中：滞后窗口实际决定本块能读到的证据。缩短检索间隔可以减少滞后，但会增加请求次数；按预计生成窗口调节 IVF 探测量也要在召回与等待间取舍，并不能保证并发下准时返回。作者在受限 Retro 变体上比较的是困惑度和延迟，不能由此签发跨任务事实正确或尾时延收益。主题突变、证据必须与最新条件精确对齐或重叠不足时，仍保留同步检索和最新 query 的结果。<!-- source-family:SF-2024-ARXIV-2403-05676 -->

如果必须保留这次检索最终选出的材料，仍可提前执行，但不能提前交付。[RAGCache](https://arxiv.org/html/2404.12457v1#S5.SS3)不换 query：把同一次检索途中暂居前列的文档交给生成器，在最终有序文档序列一致时才返回已做的结果；候选改变就取消该分支，最终不符则按真实结果重做。这样重叠的是本可并行的计算，不是把阶段性 top-k 当成确认的证据。错猜会浪费模型计算，成批执行时还未必能立刻抢占；检索结果常变、生成已排队或返工会影响尾延迟时，等待检索完成更稳。最终一致也只保持这次检索的条件，不保证索引全库最优或回答正确。<!-- source-family:SF-2024-ARXIV-2404-12457 -->

若连错猜的生成计算都不想支付，还可以只预测数据应提前搬到哪里，而不预测最终应该返回哪些文档。以 IVF 为例，改写前的 query 可在改写生成期间把一部分候选簇从 CPU 预取到 GPU；改写完成后，仍由新 query 在同一索引快照和探测配置下选择要查的簇。最终探测集合中，GPU 搜索预取覆盖的簇，CPU 搜索其余簇，再按同一距离口径合并。这样预测错误主要增加搬运和 CPU 回补，不主动删掉最终探测集合；这只保持本次近似索引的搜索计划，不等于全库精确召回。

[TeleRAG 的受限实现](https://arxiv.org/html/2502.20969v1#S4)按字节而非簇数控制预算，因为簇大小不同；预取超过改写窗口会暴露在关键路径，短改写时还可能争用带宽，过少又会留下 CPU 慢尾。保持相同索引版本、探测预算、距离与合并规则，再测命中、错搬字节和端到端等待。改写与原 query 相关性弱、带宽不足或 GPU 预算紧时，保留等改写完成后同步检索的路径。
<!-- source-family:SF-2025-ARXIV-2502-20969 -->

### SSD Filtered ANN 要把 Superset Traversal 与最终验证分开

为每种 metadata filter 建独立索引，查询简单但组合爆炸、更新昂贵；直接在图遍历中强过滤又可能过早剪掉通往有效邻居的路径。SSD 路径可以遍历一个受控 superset，以 pipeline 隐藏随机 IO，再在候选进入 top-k 前由 filter verifier 做最终 admission。

这里的“过滤”有两道不同的边界。假设在同一获准检索域内，从入口到一条今年的记录必须经过一条去年的记录。若“只看今年”是返回条件，允许读取旧节点的导航信息、但不让它占用结果名额，就能沿边找到新记录。若旧节点属于不允许访问的另一个租户，连导航信息也不得读取，就必须改用隔离索引或获准的替代路径，接受可能的召回损失。前面要求租户准入前置，这里允许延后的只是获准域内的结果筛选。

这种分层改善索引复用与 IO overlap，却增加无效读取、候选缓冲和 filter selectivity 估计；高选择性、频繁更新或工作集可驻内存时，专用/内存索引仍可能更合适。exact-v1 只支持其披露数据集、SSD、索引参数、filter 分布和 recall/latency 合同，不证明任意检索库或在线更新条件的优势。

<!-- source-family:SF-2026-ARXIV-2605-17992 -->

当向量range predicate与关系join共同决定计划时，planning还可先执行固定ANN探针、缓存其候选给真正execution，再按候选内满足阈值的数估selectivity；无index时另以采样和事后Q-error反馈调预算。[Exqutor的有限分支](https://arxiv.org/html/2512.09695v1#S4)把候选生成与计划重用耦合，却不由deterministic ANN认证全库range cardinality或召回。应绑定query/距离阈值、index/config/snapshot与缓存/失效权限，候选内exact数不能冒exhaustive真值；采样绝对误差也不保稀有predicate的相对精度，零分母/更新guard未披不补recipe。有限SQL改写与embedding设置可避免坏join plan，但线程/engine不等、未配平full recall及全scan主导时收益受限限制倍率；全部建更/驻留、planning probe/cache、采样反馈、真实执行和独立答案回归计费。更新、支持或质量—总费不合时，保普通统计/原planner、较宽检索与明确Unknown，不让较低Q-error或局部毫秒批准语义完整、普遍最优和服务SLO。<!-- source-family:SF-2025-ARXIV-2512-09695 -->

逻辑上重复归属两条 IVF list，并不一定要求物理上重复每个 PQ block。对同时属于 list i、j 的向量，可按共有 cell 打包完整的32-item块，物理存于一侧、另一侧保存对方listID/block count/pointer；不足一块的尾部仍在misc区重复。这保留PQ Fast Scan的SIMD布局：先逐ID拆包去重会破坏批量距离计算，listVisited则只在部分reference路径跳过已访问list对应块，不是任意访问顺序下每向量exact-once的保证。[受限物理布局对照](https://arxiv.org/html/2601.07183v1#S5)将这层选择与list归属分开；不能把共有PQ codes存一份升级为完整向量存一份或无更新成本。Xeon/Faiss的精化层仍驻留全向量，空间表排除该层；SIFT1M插入/删除吞吐分别低12.2%/4.4%，双归属、尾部复制和references维护也付费。cell很小、更新频繁或recall/总内存取舍不合算时，普通单归属与原PQ布局仍合理，后续SSD图导航分离是不同介质压力的另一路线。<!-- source-family:SF-2026-ARXIV-2601-07183 -->

### SSD 检索可以先分开图导航与向量读取

把邻接表和完整向量放在同一磁盘记录中，导航一步即可取得两者，访问合同简单；当许多探索节点最终不会进入重排，而4KiB对齐又产生碎片时，这种共址会把不必要的向量读取放进图遍历的critical path。一个条件分支将图邻接和向量数据分开压缩、存储与缓存：导航优先读取邻接，以内存PQ分数维护候选，待候选趋于稳定后再批量预取完整向量重排。邻接的排序/编码不改变待比较的邻居集合，向量的无损编码也不改变原值，但候选稳定性和early-stop仍是近似搜索策略，不能因此宣称exact nearest-neighbor。<!-- source-family:SF-2026-ARXIV-2604-09173 -->

分离还改变维护路径：图可以批量merge/repair，向量append后由ID-location映射定位，后台GC再压实并切换映射；它没有免除query snapshot、删除和freshness责任。收益是减少碎片和导航I/O，代价是独立metadata、解压、prefetch缓冲、GC与映射一致性；原向量已经8bit量化、候选很少或内存工作集足够时，编码和额外向量I/O可能不划算。[受限实证](https://arxiv.org/html/2604.09173v1)在双Xeon/单NVMe、64搜索线程、100M至1.4B向量中观察到这些取舍：低搜索预算以及部分billion-scale低recall工作点可比PipeANN更慢。于是验收要把storage、相同recall下的QPS/P99、update成本一起比较，而不是仅用压缩率批准替换；未经验证的高freshness或强尾延迟负载仍可保留共址布局与独立维护窗口。

在内存倒排索引里，也可以在**同一查询**的候选尚未确定时就发读盘请求。[ESPN 的受限对照](https://arxiv.org/html/2312.05417v1#S4)先探测最近的少量簇，用临时领先的文档 ID 预取 SSD 上的重排向量；剩余的召回计算提供重叠时间，数据先到时还可先算 MaxSim。最终仍按完整的召回候选补取遗漏，只有实际入选文档的早算分数才可复用。预取不决定谁入选，也不同于只重排一部分候选。MS-MARCO v1 的受限内存测试中，这条路径降低了平均检索时间；重排表能驻内存时，缓存对照略快，而大批量曲线来自模型估算。应把未用的预取、SSD 带宽、GPU 争用和候选质量一起计入；前沿不稳或设备饱和时，保留召回后批读、降低预取量，或将重排表留在内存。<!-- source-family:SF-2023-ARXIV-2312-05417 -->

如果占不起上述用于导航的全库 PQ 驻留，瓶颈就不是先取不取完整向量，而是每跳从哪里拿近似码。[AiSAQ](https://arxiv.org/html/2404.06004v1#S3.SS1)将出邻居的 PQ 码复制到当前节点的磁盘记录里，与邻接 ID 一起读出打分；入口 PQ 及查询工作区仍用内存，末端仍可按完整向量重排。只有复制品仍放得进原有读块时，才不增加该跳所需的块数；否则要付费读更多块，或调整度数并重验召回。把常驻内存换成重复磁盘空间不能宣称零内存或零开销；内存能容纳 PQ、动态更新或同召回下时延不合时，保留常驻 PQ 与原维护路径。<!-- source-family:SF-2024-ARXIV-2404-06004 -->

图索引跨server分片后，还可迁移当前query的搜索状态，而不每一步都向远端取向量或向所有shards各跑一份独立搜索：先在global graph的beam前沿优先扩本地候选，没有本地可扩项才把beam、explored、累积结果和预算交给下一server，末端统一重排返回。[BatANN的有限实现](https://arxiv.org/html/2512.09331v1#S4)保全局图却改变局部优先的遍历顺序，不由W1路径相同推出任意beam宽度等价，更非exact NN。Query/距离、index snapshot、前沿/visited/结果与handoff身份须共同保存；全PQ/head在各node复制，构图/partition的高内存制备不能藏进小节点在线账。Ack缓存与异步消息也不签故障回收，原实现明确不容node故障，动态更新/多租户仍未来。高负载固定recall吞吐改善同时伴低载scatter-gather更快与更宽尾，不能用批量全发QPS代arrival SLO；全部构图、复制驻留、disk/TCP/队列、状态序列化和独立质量/故障回归计费。更新、故障或尾目标失配时保成熟scatter-gather/单节点与已发布snapshot，不由少remote读取或线性吞吐代理批准无遗漏、生产恢复与RAG答案质量。<!-- source-family:SF-2025-ARXIV-2512-09331 -->

当检索计算移到浏览器内，瓶颈不只在距离算子，还可能是计算环境如何等到存储完成。一条[受限浏览器分支](https://arxiv.org/html/2507.00521v1)让Wasm负责图搜索，在其缓存之外用JavaScript承接额外驻留和IndexedDB访问；遇到缺失向量时，搜索必须让出执行并在真实加载完成后恢复，不能让阻塞等待占住完成回调所需的执行路径。延迟读取可先累积当前层尚缺的向量，到阶段边界或候选预算触发时批量加载，再继续比较，而不是把未读邻居永久删去。应共同保存索引/向量与ID映射、缓存代、加载请求/完成状态和搜索frontier，独立检查recall与完整费用；这是项目验收要求，不是该论文已证任意调度与原HNSW等价。三层复制、异步桥、初始化profile、回滚与重建仍付费，有限查询P99或少驻留不批准最坏时限、完整RAG加速或隐私。可用内存、浏览器调度或质量/费用失配时，保留较小常驻索引、普通fetch/原搜索与经授权的服务端检索，不由本地运行绕过source和权限验收。
<!-- source-family:SF-2025-ARXIV-2507-00521 -->

完整向量重排还有一条中间分支：coarse PQ 已常驻快内存，而原向量仍在 SSD 时，可以重用 coarse distance，把精化残差和缩放标量另放到 far memory。距离分解让残差 inner product 修正已有分数；将残差方向编码为 {-1,0,1}、五维压入一个 byte 后，精化主要消费紧凑 codes，而不是重建和搬运每条完整向量。再用邻近样本上的局部线性校准改善 top-k 边界排序，先裁短候选队列，最后只为保留项读取原向量。这改变的是精化 I/O 的层级，不改变原始 evidence 或授权；残差近似各向同性且与 query 不相关才支持所用零期望近似，校准后的裁剪也不是带未读贡献上界的 exact early-stop。<!-- source-family:SF-2026-ARXIV-2601-09985 -->

中间层增加 residual codes、calibration 与 index revision 的绑定、far-memory 容量和重排成本。应在相同 recall 下比较完整查询、SSD/far-memory 流量与构建开销，而不是用距离 MSE 或压缩比批准替换。[受限 ANNS 证据](https://arxiv.org/html/2601.09985v1)基于 Wiki/LAION、A10 coarse search 与 CPU/SSD 精化，CXL 路径用 Ramulator 模拟、逻辑面积功耗用 ASAP7 综合，不证明真实设备或生产 P99/SLO。更高 recall 时前级遍历会重新主导；残差/query 分布偏移、校准失配、候选很少或向量可驻内存时，完整向量精化与既有 CPU/GPU 路径仍合理。检索答案质量、在线更新和多租户 policy 继续独立验收。

物理 page locality 与搜索怎样消费一页也需联合验收。把图近邻排到同一 SSD page，只有被读取的其他记录真正参与候选距离/扩展时才可能充分利用这次 I/O；后者又增加距离工作，因此 page shuffling 或 page-level search 各自并不必然更快。[同库有限组合对照](https://arxiv.org/html/2602.21514v1)显示二者在部分 matched-recall 工作点互补；48 workers 下 speculative pipeline 却因 SSD 已饱和而多读未确认候选，低于部分无 pipeline 配置，高维 dynamic width 也有 recall 反退。Layout 重排、离线峰值内存、候选计算和查询全路径必须一起计价，uniform expected-page 近似不签最坏界，禁用 io_uring 的控制也不代表所有引擎。低并发、布局收益不稳或额外扫描不合算时，保留原节点消费与既有异步 I/O，不凭 overlap 名称批准替换。<!-- source-family:SF-2026-ARXIV-2602-21514 -->

多个query形成batch时，还可共享一次读出后的距离工作，而不只共享page cache。[CoWalk的受限分支](https://arxiv.org/html/2610.38404v1#S3)保每query独立的candidate/PQ扩展，却让每个已取vector给batch全部query算exact distance，存共同表；不广播该点的邻居，walk已停止的query仍可消费后到精确分数。先发I/O后计算只隐藏等待，不独自改变walk，合作ranking使同recall可用更短探索才是另一收益。固定Vamana/PQ/index、四I/O每query和同recall消融支持这项分工，但batch1回PipeANN，空闲cores的parallel PipeANN可更快，随机不相关query使单thread反慢；大B也增加exact表算存。三个负载/单EPYC与SSD、三run中位QPS或平均batch延迟不授tail SLO、并发更新或全部Agent流量收益。Batch形成等待、每query候选、表/距离与全部I/O和更新回归均付费；相关性、负载或净预算失配时保普通异步搜索、page cache与独立query，不由去重读取或均吞吐批准任意实时收益。<!-- source-family:SF-2026-ARXIV-2610-38404 -->

共享已经取出的向量并不是组批的唯一目的。若倒排索引在读盘前已为每个查询选出待探测簇，还可以按这些簇的重叠重排一批已到请求，让簇读入后优先服务真正需要它的查询；组末再择机预取下一组首个查询的簇。候选集合仍由各查询原有的探测配置决定，不用整组簇的并集替代检索。这里优化的是**先读什么以及怎样复用**，不是把取出的每个向量交给整批查询重新计算距离。分组与等待、无效预取和驱逐都要计费。[CaGR-RAG v1 §3.2、§4](https://arxiv.org/html/2505.01164v1#S3.SS2)用每批 20～100 条的合成到达负载，检索延迟只计从编码到 top-k，未验证真实到达下的重排等待和生成端到端成本。重叠弱、工作集能驻内存或响应时限紧时，保留原到达顺序仍合理。<!-- source-family:SF-2025-ARXIV-2505-01164 -->

同一页怎样进入 cache，还取决于访问偏斜发生在哪个粒度。Page cache 管理简单，但热门 vertex 与冷门 vertex 混排时，整页统计会抹平 record 的热度；只缓存被请求的 record 又可能沿 `P1→P2→P1` 重读同页。因此可把 metric-affine records 共址并共同装入，丢弃同页的其他记录；metric 近邻不等于导航图邻接，group 也可能因页容量被拆开。[受限缓存对照](https://arxiv.org/html/2602.22805v1)在 Sift 中观察到 47.3% vertices 未访问、却只有 0.1% pages 未访问，并在固定布局、10% buffer 的渐进实验中发现：异步 coroutine 提高 QPS，却先恶化平均单查询时延；record cache 再改变这个取舍。Affinity 阈值、batch 与 beam 过大仍会污染缓存或浪费预取，不能把更多 overlap 当作单查询必然更快。<!-- source-family:SF-2026-ARXIV-2602-22805 -->

这条分支支付构建期 affinity、slot/映射状态和预取费用；各系统以自身 disk size 的比例分配 buffer、4KiB/8KiB page 又不同，整体排名不等于同绝对 RAM 下的单因素归因。原文 visited-set 伪码与文字不一致，cache-hit 随 beam 成倍的说法也没有一般概率条件，均不作为终止或正确性保证；这里只采用布局、缓存粒度与披露 Recall@10/mean-latency 的局部取舍。分布不稳、较小工作集能驻内存或质量/时延退化时，保留 page cache、直接搜索或原 beam；在线更新、并发安全与生产 tail 仍须另证。

把热 record 放对位置，仍不保证每页计算便宜。高维 PQ 的逐邻居 LUT 访问可以成为瓶颈；另一条布局分支把 PCA principal 的邻居 codes 按 subcode 跨邻居交错存入 node，让 SIMD 同时算多条距离，并保留 principal 与 residual 供最终精排。这用 disk 复制邻居码换掉全体 PQ 常驻内存；它不是上段 record cache 的替代，也不改变 evidence identity。[同 GIST、Recall@10=.90、R64/BW8 的布局对照](https://arxiv.org/html/2602.23342v1)将计算由约1847降到221μs，却把平均 I/O 次数由77升到131、I/O 时间由1254升到1775μs：计算提速会重新暴露 I/O，而不是消除它。<!-- source-family:SF-2026-ARXIV-2602-23342 -->

同步 beam 等待最慢请求时，还可在部分节点完成后提前发下一 hop，让迟到节点随后更新候选；这是有 recall 代价待验的近似执行分支，不是任意完成顺序等价的证明。PCA、cache、graph/layout revision、磁盘放大与重建共同付费；OOD query 会退化，DPR 构建并不比所有基线快，部分 BigCode 低 recall 工作点也更慢。披露 Xeon/NVMe 的 QPS 与单线程均值不能签生产 P99；分布变化、页放大不合算或 late-arrival 语义无法核验时，保留普通 PQ、同步 beam 与完整向量精排。

PCA坐标还可以用于分配量化预算，而不只裁掉低方差维度：先按有序坐标选择连续段与各段bit数，再在段内作随机正交变换以平衡坐标；全域先打散，会失去用于这次分配的方差差异。一个[受限向量量化分支](https://arxiv.org/html/2509.12086v1#S4)还从均匀码起步，有限轮调整坐标以改善方向，再用保留的范数与factor估计距离；方向码可用不代表有限搜索已达全局最优，较短bit前缀复用factor也会增加误差。分段计划优化的是所设分布下的误差代理，段因子、对齐与额外计算必须计入真实预算；高方差段优先及概率剪枝不拥有exact停止权，须另验完整查询recall与原向量重排。低维、近均匀谱或分布漂移时，额外分段可更慢；PCA学习、计划、编码、驻留、查询变换与精排全部付费，局部编码倍率不抵完整RAG时延或答案质量。代理、预算或质量不合时，保留uniform量化、原PQ与更完整的向量精排，不由压缩码较小批准无损或生产SLO。
<!-- source-family:SF-2025-ARXIV-2509-12086 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-25522:start -->
把 graph-based ANN 进一步迁移到 Processing-in-Memory 时，旧路线仍不能简化为“把距离计算下沉”。十亿级索引还受 index footprint、跨 processing unit 的 graph traversal、host dispatch、候选回传与 rerank 共同约束。一个可行分支是先压缩索引以减少分区和远程跳转，再用异步 mini-batch pipeline 重叠 host 调度、PIM 搜索和 rerank；但控制权仍应留在端到端 retrieval planner，而不是交给单个 PIM kernel。

这条路线以 PIM residency 和内部带宽换取索引副本、分区、overfetch 与专用 kernel 的复杂度，并可能把新瓶颈推到 host rerank 或传输。是否采用它必须在相同 recall 下同时比较 overfetch、QPS、energy 与尾延迟；跨 PU 通信、负载不均或 host 阶段吞掉收益时，应回退已验证的 CPU/GPU ANN 或普通 hybrid refinement。现有 exact-v1 证据只覆盖作者披露的三套 billion-scale 数据、dual-Xeon/A100/UPMEM 环境和 recall@10；multi-node 与新一代 PIM 的部分结果仍含模拟或投影，不能外推为任意硬件与生产并发下的优势。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-25522:end -->

### 远端对象存储要分别预算往返、请求与字节

SSD上有效的细粒度布局，不一定适合把对象存储作为索引主存：远端请求的等待较长，cluster索引可并行读取多条posting list，graph索引却要等当前轮候选返回才能决定下一轮；但较大的列表也会在高recall与并发下占满带宽。应分别计算依赖往返轮数、GET数量和读取字节，而不把它们都称为I/O次数。[受限云存储对照](https://arxiv.org/pdf/2511.14748v1)在同一GIST1M负载中观察到随recall/并发改变的graph与cluster排序倒转，说明不能由远端延迟就认定cluster始终更优；这不是所有数据规模、维度或云平台的因果定律。

缓存也要对应实际等待者：一个graph beam轮中，只有本轮仍需远端读取的候选全部命中，才可省掉该轮往返；部分node命中仍能减少GET与字节，尤其有助于请求数受限的并发负载，却未必缩短依赖链。更大的beam可少走几轮，同时降低全轮命中机会并更早触及GET上限；不能只最大化aggregate hit-rate。对cluster索引，减少复制可缩小列表、提高中等容量cache的收益，却可能为同recall增加nprobe；无cache、太小或已足够大的cache又可偏向原复制数。索引、搜索参数、cache容量与冷暖状态须联合验收，并计入BKT/PQ常驻metadata、建库上传/副本、cache读写和调参回归全费。原稿的延迟、数据身份与PQ配置字段仍有冲突，因此不采用统一数值模型、跨dataset归因或普遍增益；局部QPS也不证明完整RAG质量、tail SLO或TCO。工作集可驻内存、质量或净费用失配时，保留原SSD/常驻索引与较小beam或原复制配置，更新一致性仍须另行维护。

<!-- source-family:SF-2025-ARXIV-2511-14748 -->

### Index Update 可以借用 Search I/O Stall，但不能借走 Freshness Authority

把 index update 与 search 完全串行，状态简单、容易证明 snapshot 一致；disk ANN 在等待随机 I/O 时存在空窗，后台 updater 可以把可分解的更新工作放入这些 stall windows，并由 feedback controller 限制单次 overrun。Search owner 仍固定 query snapshot，update owner 只构建下一 revision，publisher 在完成性和 freshness gate 通过后原子切换，不能让半成品进入候选集。

这提高设备利用率，却会增加 stall prediction、update starvation、tail-latency interference 与双 revision 容量；I/O pattern 变化或 freshness deadline 临近时，应回退独立 update window。`arXiv:2605.19335v1` 的 §4 与 §6 只支持其 LIOS decomposition、bounded budgeting 和 FreshDiskANN/OdinANN experiments，§8 不证明其他 ANN、设备或 production concurrency 同样受益。

<!-- source-family:SF-2026-ARXIV-2605-19335 -->

### Adaptive Fusion 的停止必须有未读贡献上界

停止证明的核心是比较“已经完整计分的第 K 名”与“每个尚未完整计分对象的最高可能分”。对可加评分 s(d)=Σⱼsⱼ(d)，若第 j 路未读贡献有上界 uⱼ，则对象的上界是已知部分加上各未知项的上界，而不是直接把未知贡献置零。譬如第 K 名为 0.11，全未见对象两路至多贡献 0.06+0.04=0.10，仍不能立刻停：某个已在一路出现的对象若已有 0.08、另一路尚可贡献 0.04，它仍可能到 0.12。只有所有未完成对象都排除这种可能，才可保持同一 Top-K；相等边界还需遵循声明的 tie 顺序。这说明完整 posting、候选状态和各路游标为什么是正确性状态，而不只是性能计数。

固定读取 dense 与 lexical 各自 Top-L 最容易复现，却会在两路高度重合时浪费预算，在排序互补时又过早截断。Exact adaptive fusion 可以先冻结完整列表融合后的 ordered Top-K 作为 correctness contract，再用每路未读条目的最大可能贡献决定是否继续读取；只有剩余项不可能改变 Top-K 时才停止，否则安全耗尽列表。节省来自可证停止，而不是把未读项当作零；反相关排序可能读完整表并更慢，低成本近似或固定 Top-L 在允许有损、严格尾延迟时仍是合理分支。

<!-- source-family: arxiv:2608.07152v1; daily-trace: papers/2026/08/10/README.md; semantic-body-binding: exact-adaptive-fusion-unread-contribution-bound -->

可加分块表示还能把停止所需的覆盖不变量交给倒排消费：先为每个query计算各split的codeword分数，处理一个sub-id时，必须取齐它关联的posting，并按全部分块计算这些item的完整score，再合并当前top-K。[RecJPQPrune的受限分支](https://arxiv.org/html/2505.00560v1)由此保证任何尚未评分item的每一sub-id仍在对应未处理集合，其score才不超过各split剩余最大分之和；高分常集中只是先处理谁的启发，不拥有停止权。这里的exact只相对于同一固定压缩表示和评分，非原未压缩模型或真实相关性；界等于第K分时可无更高分漏项，却不能认证指定tie全序的逐ID恒等，数值误差、空集、未满K与split末端仍须明确guard。批量取同split可摊薄循环和merge，却会多算，跨split同item也可重复评分，结果去重不是exact-once计算；困难query的P95可比完整PQTopK更慢。Encoder、codebook/倒排构建、subscore与排序、全部重复评分/合并及回归都付费，局部scoring倍率不等完整请求提速。Posting/表示版本、上界或tail预算失配时，保留完整PQTopK/矩阵评分；允许有损才另验ANN或预算剪枝，不通过提前限步继续宣称同一exact保证。<!-- source-family:SF-2025-ARXIV-2505-00560 -->

## Reranking 与 Context Packing

初检已经定义了候选池，现在要在有限 reader 预算中决定先读谁、一起读谁。双塔把 query 与 document 分别编码以便离线建库；cross-encoder 在同一次前向中让两端内容交互，通常要为每个候选支付评分费用。Pointwise 分数可写成 `s_i = f(x, d_i)`；listwise 分数则允许 `s_i = f(x, d_i, D_K)`，因此候选池或排列变化也可能改变同一文档的得分。这里的 `s_i` 是排序信号，不是“该文档真实且足够”的概率。

对于只需一份完整片段的问题，独立分数与固定 top-k 是透明基线；需要互补证据时才进一步考虑集合效用。为了降低交互费用，可以压缩输入、缓存不变一端或改变评分读出，但每种办法都必须说明保留了哪些交互。以下先分清排序目标，再讨论可复用表示与连续读出，最后把选出的证据装入 Context。

同一段落要和多个查询配对时，可以在重排模型里推迟跨段交互。前几层让各段只读自己的 token，保存这一层边界上每个 token 的表示。缓存命中时直接读取该段表示，剩余层再拼接查询与段落的 token，做联合注意力并评分。这样复用边界由训练时的 attention mask 保证，要求模型版本、分段和位置约定一致。推迟交互降低了前几层的注意力计算，后段仍须为每对输入执行。LAIT 在有限的句对分类和推断任务上发现，能推迟多少层取决于任务，几乎全程分段时质量会明显回落。采用前应同时核候选重排与下游证据质量，并计入未命中编码、逐 token 缓存驻留和加载。候选很少复用或需要早期交互时，完整 cross-encoder 仍是合理基线。[LAIT v1 §3 与 §5 的机制和对照](https://arxiv.org/html/2305.19585v1#S3)。
<!-- source-family:SF-2023-ARXIV-2305-19585 -->

推迟交互不只适用于重排。[LUMEN v2 §3.1](https://arxiv.org/pdf/2301.10448v2)的主实验冻结 memory encoder，离线预编码语料的逐 token passage 表示。检索命中后取这些 reader 表示，而非把检索 key embedding 送给 decoder；先把问题编码，再将问题表示分别拼在每个 passage 的表示之前，通过剩余活层后才供生成 decoder 读取。活层少会减少现场编码，但不会同时删除驻留、装载或 decoder cross-attention。比较 FiD 与完全预编码时，应固定语料与检索，分账离线重建、存储传输、现场编码和 decoder；附录的新 MQA 计时与主实验的 FLOPs 不是同一配置。强问题条件化、频繁更新或装载成瓶颈时，保留现场编码基线。<!-- source-family:SF-2023-ARXIV-2301-10448 -->

Retriever 优化高 recall，cross-encoder/LLM reranker 可用更强交互提高 precision，但增加 latency/cost。

初检多取一些，并不保证重排后更好。固定同一个初检器、扩大它的候选深度 `K` 时，池中可供选取的相关证据不会减少；但输出配额可能仍然不变。即使 pointwise 评分器给旧文档的分数完全不变，新进来的高分误判也会挤走已有真相关项。[固定输出为前 10 条的受限比较](https://arxiv.org/html/2411.11767v1#S4.SS1)在若干语料上观察到这种反转，证据限固定截断、语料切片和受测重排器，不给出通用 `K`。应在同一初检排序下扫描候选深度，分别量池内召回、重排后召回、重排成本及 reader 预算；更多候选只增加成本或使证据反退时，保已有较小池，不以池内上限替代实际端到端验收。<!-- source-family:SF-2024-ARXIV-2411-11767 -->

多跳问题还可能需要先改变重排对象：各篇都与query相关，不表示它们合起来覆盖同一条推理链；逐步“下一篇”得分也不自动评价完整组合。可用gold证据集合的增添、删减和替换构造不同兼容等级，直接训练query–set分数，再以轻量网络在缓存passage表示上探索候选集合，把少量组合交给更强cross-encoder重排。[受限set-level分支](https://arxiv.org/html/2607.05712v1#S3)将离线表示、在线组合搜索和最终reader分开；缓存K/V不缓存query相关交互，beam与已评分候选中的best也不是全局最优。gold标注与召回优先的排序目标只定义受测任务的监督，初池漏项、证据噪声或更长文档仍可失效；局部质量反退时，独立passage排序与混合取证仍合理。须同时保候选池、集合身份/大小、评分器与reader输入，分别验兼容排名、实际答案支持及全链预算；全部标注/训练、编码刷新、组合评分和reader均计费，不把排除初检的单卡重排时间当服务SLO。支持或净收益不足时，保原top-k、完整原文与明确Unknown，而不由集合高分批准充分证据或答案正确。<!-- source-family:SF-2026-ARXIV-2607-05712 -->

### 排名次序与分数校准是两种目标

选择概率式重排器时，还要把“候选次序是否好”与“分数能否按绝对阈值消费”分开。相同backbone与候选池可隔离部分容量差异，却不消除训练数据、目标和prompt的差别；通用decision模型的校准能力不能直接继承为相关性排序优势。[受限同骨干对照](https://arxiv.org/html/2610.32318v1)中，较小模型的reranker训练保留了更好的排名与固定cutoff集合，即使decision分数在匹配问题措辞下更校准；较大模型排名近似时，校准则可改善保留集，不能把二者规定为统一赢家。应绑定relevance定义、question、候选/已判标签人口与base rate，分别验nDCG、calibration、截断后的precision/recall及reader支持；换一句问题或跨base-rate迁移校准可能改变绝对分数而几乎不改排序。事后最优threshold只是诊断参照，未标注当负例也限制截断结论。训练/全部候选评分、阈值校准和下游阅读均付费；目标、标签或迁移不合时，保留已验reranker、固定预算top-k与重新校准，不由概率接口或低ECE批准更好证据与更低全链成本。
<!-- source-family:SF-2026-ARXIV-2610-32318 -->

多域重排还可先为适配目标减弱实体表面线索，再在原域训练独立expert：把已标相关对中的实体替成类型一致占位符，先学习这份抽象人口，再恢复原实体专门化；部署由query-only的冻结hidden提出域，激活相应LoRA后才对query与document联合评分。[R²R的受限分支](https://arxiv.org/html/2511.19987v1#S4)将域选择与相关性分开，实体替换却不一定保住原任务标签，LLM从检索候选选正例也不证明未选者全负。应绑定抽象映射/标签来源、两阶段checkpoint与选择人口、router/专家和模板；已知域分类准确率不认证未知域拒识，yes/no二元归一分也不是充分证据概率。额外阶段与直接适配不是同费因果，打印的负例构造/差额未闭时不补唯一recipe或普胜。全部检索造标、两阶段训练、query额外编码/路由、专家评分和reader支持回归均计费，较少参数不当实测零时延。实体、域支持或净收益不合时，保原query/文档、单一通用reranker、可信域路由与独立引用核验，不由高routing分批准全部相关、无遗忘和免费跨域重排。<!-- source-family:SF-2025-ARXIV-2511-19987 -->

便宜的重排器可以把强 cross-encoder 的监督蒸馏到较小网络，结合 dense 与 lexical 特征保留一个成本—质量工作点；但沿候选排名移动的窗口并不等于沿真实时间移动。候选的语义邻近可能与近期事件相关，也可能只是较好的词法匹配或额外模型容量。应把这几种解释分开，不能从名为 temporal 的模块或总体消融显著就认定它学会时间关系。<!-- source-family:SF-2026-ARXIV-2605-28062 -->

一个[受限记忆重排负归因结果](https://arxiv.org/html/2605.28062v1)在相同 LoCoMo 人口上重训多个 seed，并对 temporal 与 hard non-temporal 切片做 paired bootstrap：移除排名邻域窗口确有总体损失，最大差额却出现在非时间对照，多跳时间切片未显著。它只收窄该模块的机制解释，不证明所有时间模块无用，也不取消其便宜蒸馏的工程价值。Teacher、lexical 特征、重训与切片评价均计费；单 run/seed 的测速、各切片挑出的最佳 editor 和 retrieval-stage 收益不能代替一个固定模型的最终 QA 与端到端省费验收。时间机制不可归因、候选域迁移或质量回退时，保留普通 cross-encoder、词法/语义候选和明确的时间字段，而不让窗口标签取得时间事实权威。

强模型也可以不逐候选重排，而只为当前query提出结构化解释、属性和品牌等hint，再由轻量pointwise模型在训练与推断时联合读取query、hint和候选。[受限商品搜索对照](https://arxiv.org/html/2511.13994v1)把这份query侧载荷与初检分工：十个改写各自进行BM25检索再均分，是稀疏扩展路径；dense召回后的轻ranker消费解释/特征，是另一条路径，不能合成同一个新排序算法。Hint是意图提案，不是商品质量、用户真实偏好或来源事实，初池漏掉的候选也不会由重排恢复。

相同dense候选上小模型加hint有局部质量收益，但合成query、同系列teacher/judge、过滤人口及固定top50限制比较；大模型listwise还先分块删到少量候选，差额不能只归模型容量。人评括号与计数、部分表文数字及offline-v-online hint计时仍有冲突，不采用统一全局排名、标签真值或冷请求端到端倍率。应绑定query/hint生成协议、候选/标签人口和轻模型训练读出，分别验重排质量、真实用户/原文支持与全链预算。Hint生成能与检索重叠不等免费，全部query/标签制备、teacher与轻模型训练、额外输入和多路检索、预cache生成刷新/驻留及独立回归都计费；品牌幻觉、意图漂移、冷请求或净费用失配时，保原query、普通ranker和可信属性核验，不由局部P@1或并行名称批准通用用户效用和服务SLO。<!-- source-family:SF-2025-ARXIV-2511-13994 -->

交互式reranker的压缩位置不能直接照搬独立embedding encoder：可以先让query与document在较完整序列上交互，再在选定中间层平均池化相邻token，缩短后续层的工作集；listwise仍需保留指令、query和各文档边界，禁止一次池化跨文档混合，并同步调整mask与位置。一个[有限重排对照](https://arxiv.org/html/2605.20683v1)比较层位、压缩率与训练：较晚的轻压缩可以只在推理启用，激进的早压缩却明显损害未适配模型，不能把bi-encoder的入口压缩条件平移到cross-reranker，也不宣称所有配置必须重训或存在通用最佳层。池化、adapter/位置处理、训练和完整候选重排都计费，部分语料甚至由原BM25更好；排序质量、输入身份或净时延失配时，保留较晚/较轻压缩、原完整reranker与初检路径，另验最终证据支持，不以少tokens或局部QPS认证端到端SLO。<!-- source-family:SF-2026-ARXIV-2605-20683 -->

重排还可以直接比较query与候选的原始模态，而不先分别生成长描述再比较文字。一条[受限图像对分支](https://arxiv.org/html/2509.02129v1)用任务rubric输出数值score与简短JSON，再对同一pair多次采样，以均值和分散度提出保守排序；它改变读出路径与生成预算，不使score成为概率、静态物体真值或校准风险。重复输出的方差同时受模型、prompt与采样条件影响，不能直接叫纯数据噪声；应保留全部尝试、有效解析数与失败，空集或单有效样本不能照搬样本标准差。更一致的错误也可能得高分，初检未取回的真正match不会由重排恢复，某些K和质量切片仍会退步。原图编码、全部候选与重复采样、解析和独立任务验收都计费，较短输出或均时不批准端到端SLO；标签、预算或迁移不可靠时，保留原retriever、单次已验reranker或受限描述路径，分别验收候选召回、排序和最终证据支持。
<!-- source-family:SF-2025-ARXIV-2509-02129 -->

重排预算也可以由query-specific参照提出，而不固定每次取前N篇：先生成一份指定中等相关等级的reference文档，用同一retriever给它和真实候选评分，仅把参照以上的候选送入pointwise/pairwise重排。此时参照控制工作集，不是来自corpus的新证据；生成本身及另一个judge对参照等级的有限验证都只是代理，不能认证所有被跳过的文档都无用。若使用独立calibration人口的平均参照阈值，则与当前query的动态参照分别保存，不把两者称同一个控制合同。<!-- source-family:SF-2026-ARXIV-2604-09492 -->

Listwise路径另可不先截断全部候选，而把同一参照加入各非重叠window，按相对次序分组后再作一次末窗口重排；另一分支按每窗高于参照的数量改变stride。这用共享参照减轻顺序overlap，却不证明跨窗次序正确或relevance是真值。[Generated Pivot的有限对照](https://arxiv.org/html/2604.09492v1)有BM25动态早截质量损失、非重叠window并非处处胜，预算依赖第一阶段召回与生成参照质量。生成/判断参照、全部window与末轮调用均计费，受测SU含生成时间却不授生产SLO，equal分数与尾部处理未闭不发布唯一recipe。漏证风险、参照漂移或净收益不合算时，扩大候选/overlap或保留原固定深度、原reranker与独立support核验，不以较少IPQ批准答案。

只有文本generation接口时，同一重排目标仍可选择不同物理路径：逐项生成可排序的值、让模型比较候选，或先排小块再逐轮merge；这几条路径的调用量、局部可比性与错误传播不同，不能只按LLM大小选择。一条[受限ordering对照](https://arxiv.org/html/2509.00303v1)先比较分开与合并batch的输出agreement来提议batch大小，但一致可能是共同错误，也不保证未探测块同质；对不同peers投票还依赖原分区和比较关系，不能继承普通sort的传递性与exactness。小模型的majority与较大batch均有退步，局部token–quality曲线不授通用成本律；所印伪码的状态/返回与末端边界未闭，此处不作为可执行排序recipe。probe、cache、全部比较/merge、解析失败和最终relevance/support核验均付费；候选身份、可比性或净收益失配时，保留普通cross-encoder、较小固定窗口或可靠显式评分，不让更少调用或更高agreement替真实顺序与证据验收。
<!-- source-family:SF-2025-ARXIV-2509-00303 -->

同一候选池的排序还可能受输入排列和临时 ID 影响，不能把第一位置或某个 ID 的高分当内容更相关。长列表适配可将每篇候选定义为 block，保留块内读取，让少量 special tokens 提供跨候选通路；再把每篇到共享 query 的位置按局部坐标重置，并从更大 ID 集随机分配训练标识。这样改变交互支持与位置、ID 曝光合同，允许用首输出 ID 概率作连续读出而非生成完整排名文本；它需要对应训练，不能对任意 checkpoint 换 mask/位置后继承原质量。<!-- source-family:SF-2026-ARXIV-2604-02200 -->

[L3TR 的有限长列表对照](https://arxiv.org/html/2604.02200v1)只支持所列两模型/语料、训练四候选而测试十五候选的适配分支，不授通用检索或全排列不变。ID 随机化与位置扰动应分开验收，局部 RoPE 坐标也不保证任意内容的 attention 随距离缩短而增强；special-token 全候选读取只适用于该可见支持集，不授 causal 生成。额外 tokens、LoRA、结构 mask 与候选前向均付费，无排名文本仅消除部分 decode/解析费用。候选语义不适配、交互/位置修复退步或净成本不合算时，保留原 cross-encoder、普通 listwise 或显式生成排序，继续独立核 relevance 与最终 evidence support。

若排序目标允许每篇候选只依赖同一query/history与自身内容，也可选择更强隔离，而不保留跨候选special-token通路：mask同时阻断候选互读与共享context读取候选，再让各候选使用相同的局部位置坐标；训练loss仍可按候选间偏好联合优化。信息可见性与RoPE坐标要一起约束，重排列表后还应核同一候选的读出、边界token与平分处理，不能从结构描述直接签全实现不变。[受限推荐重排对照](https://arxiv.org/html/2604.27599v1#S3)以较低部分排名质量换取更稳定排列，但没有验证RAG最终答案；去掉交互也会失去有用的比较信息。结构mask适配、训练和候选前向均付费，强互补任务仍可用原cross-encoder、保受控互读的L3TR或显式比较，并把排列稳定、relevance和证据支持分别验收。<!-- source-family:SF-2026-ARXIV-2604-27599 -->

Corpus graph 还可以直接进入重排表示，而不只作为候选过滤：先取冻结 cross-encoder 在 scoring head 之前的 query–node latent，在已取子图中按邻接聚合，再交给原 head；随后只对未取邻居按 query similarity 与当前排名/桥接分数扩展，直到节点预算停止。图、encoder/head、聚合系数与扩展策略共同定义检索版本，结构邻近不能认证事实或决定性证据。[受限 FastInsight 实验](https://arxiv.org/html/2601.18579v1)不支持把一般非对称 random-walk 算子解释为已证明的 denoising gradient，孤立节点与断连也须另定失败路径。聚合、图建设/更新与候选前向另付费，retrieval 平均时间不等生成端到端 SLO；结构噪声会把错误邻居传播进排名。图不可信、预算触顶或质量回退时，保留普通 cross-encoder、语义/词法候选与原文 support 核验，不从较高拓扑代理签“真正理解”。<!-- source-family:SF-2026-ARXIV-2601-18579 -->

图检索还可以把“选哪些实体”“回读哪些原文”和“怎样展示关系”分成三步：冻结已有 graph representation，由 query-conditioned selector 结合相关性、选集大小与邻接平滑约束提出子图；再用 entity-to-chunk 映射排序原文，并将有界 hop 的关系路径与原文共同交给 reader。结构化路径只是阅读脚手架，不是新事实来源，soft selection 或紧凑子图也不证明完整证据已经覆盖。[Gfm-Retriever 的受限方案](https://arxiv.org/html/2603.07179v1)仍用有监督检索目标，所谓 label-free 只限定结构正则；其对比项与信息界推导不认证 minimal sufficiency，选择、映射和序列化应分别验收。图构建/实体解析、预训练与适配、selector、path traversal、增加的 reader tokens 都计费，retrieval-only计时不能代替全链费用。图不完整、知识刷新或路径预算失配时，保留原文/flat或hybrid retrieval、扩大证据回读和独立support gate，不让图的自洽性拥有答案真值。<!-- source-family:SF-2026-ARXIV-2603-07179 -->

同一query内的排序还不约束不同query之间的分数尺度：在score函数上给该query的全部候选加同一偏移g(q)，top-k与row-softmax都不变，跨query共用阈值却可能改变。[MW的有限训练分支](https://arxiv.org/html/2510.00137v1#S3)把正pair与其他query的负pair分数作margin比较，以约束跨行关系；这不是说任意归一化encoder都能实现所有偏移，也不是将分数校准成相关概率。Query/负例人口、重复计重、温度、batch与损失归一化须一同保存，有限候选训练不代表全corpus的null；降低平均surrogate亦不保证AUC或每query排序单调提高。额外跨行比较、hard-negative制备、完整训练与重新校准回归都付费，复用similarity矩阵不免pair loss工作。跨域尺度、质量或预算不合时，保留普通query内对比训练、独立post-hoc工作点校准与逐query排序，不用较高pooled AUC替答案支持或上线阈值签字。<!-- source-family:SF-2025-ARXIV-2510-00137 -->

### 预计算能复用哪一端，由信息可见性决定

前面的候选比较仍需在线读取内容。若费用来自每次重复计算同一文档，可以先找出不依赖当前 query 的状态；但“文档不再更新”与“query 不再读取文档”是不同的计算约束。

交互的成本还可以沿信息流拆开，而不必在双塔与全量 cross-encoder 之间二选一：早层分别编码 query/document，后层固定 document 表示，由 query 读取它的 K/V，同时保留 query self-attention，再由 CLS 读取 query 得分。冻结的是 document 的更新，不是删除 query→document 的读取；这种受限结构需要按相应 mask 重训，不能对现成模型任意删交互后继承原质量。[MICE 的有限对照](https://arxiv.org/html/2602.16299v1)发现去掉 query self-attention 会使排序崩溃，部分跨域配置也低于原 cross-encoder；速度比较还共同减少层/参数，不能全部归于单向交互。预计算文档需存储、刷新与版本绑定，原研究没有实现完整索引/第一阶段召回；候选召回和最终答案支持仍另验。文档常变、分布迁移或质量回退时，保留普通 cross-encoder、late interaction 与独立 retriever，不把预计算可行性当成完整在线服务收益。<!-- source-family:SF-2026-ARXIV-2602-16299 -->

后续实现可以补上这段预计算路径，而不抹掉原研究的边界：先把文档上下文化表示投影到低维并归一化，离线以residual格式存储，查询时只解压首阶段返回的候选、升回交互层宽度。[MICE-P的受限实现](https://arxiv.org/html/2610.31932v1#S2)借用PLAID存储格式，却没有直接使用其倒排召回；独立SPLADE取top候选后才做attention-based interaction，因而不能把“存得进去”说成已获得MaxSim的首阶段检索。已有cross-encoder先适配新的信息流、再训练瓶颈并保护上下文化层，也说明模型迁移和索引构建需要共同验收，不是任意删除交互即可继承质量。

这条分支将文档计算转为预计算与版本化存储，也要同时支付两个索引、刷新、解压/升维和后续交互费用。所测attention consumer需要比MaxSim路径更高的residual精度，压缩仍有质量损；相同128维或相同格式不保证相同索引大小、召回与误差敏感性。作者的有限完整检索计时不含最终RAG生成，不能与另一语料的存储图拼成同一生产工作点，pointwise训练模型的首阶段退化也只是受限反侧而非唯一loss因果。应共同绑定encoder、瓶颈/交互层、量化器、首阶段与候选数，核完整质量/容量/检索费用；语料常变、召回不足或总成本不合时保留原rerank-only、普通cross-encoder/MaxSim和独立source支持核验，不由模型FLOPs或离线可缓存性批准服务SLO。
<!-- source-family:SF-2026-ARXIV-2610-31932 -->

重排阶段还应先决定哪一端能成为不变prefix：text-query读visual-document时，visual-first可让文档KV跨query复用；visual-query读多个text候选时，可复用的却只是本请求内的queryprefix，不能承诺同样的离线文档摊销。[受限多模态重排分支](https://arxiv.org/html/2606.10759v1#S3)还保留窄层带来融合两段：最终读出少直读首段不等可以删掉全部跨段交互，显式mask适配及中间融合仍是前提。应绑定model、instruction/template、模态顺序、位置与交互带，保留原文档及重建路径；改变序列或mask会改变模型，不是任意旧checkpoint的免费cache开关。排序质量在部分任务/稀疏配置会下降，预cache后的online时间不含编码、训练、KV驻留/刷新与reader核验全费；复用率、交互质量或净预算不合时，保留完整cross-encoder、较宽交互带或普通重排，不由末位attention稀疏或局部快照签发端到端同质量加速。<!-- source-family:SF-2026-ARXIV-2606-10759 -->

不变的文档端还可以只缓存压缩后的模态表示，而不预存完整joint模型的KV：冻结视觉encoder，以learned queries先将视觉tokens压缩，在线再由较小语言网络联合读取它们和当前文字。[EDJE的受限分支](https://arxiv.org/html/2510.06820v1#S3)把离线压缩资产与实时相关性消费分开；冻结视觉不等只训练adapter，固定表示维度也不保证任意分辨率都不增token或保持证据。缓存须绑定encoder、adapter、预处理与来源版本，top-k之外的漏项仍不能由重排恢复。压缩有局部排名反退，蒸馏/不同训练数据量亦非同预算因果；cached-vision下仅joint部分的计时不含视觉编码、建库、I/O与初检，不能移作完整pipeline倍率。全部teacher/压缩和语言网络训练、缓存构建刷新、在线候选评分及reader支持回归都付费；复用率、细节支持或净预算不足时，保更完整视觉tokens、原cross-encoder和原图核验，不由小joint网络与较快在线快照批准无损相关性、充分证据和服务SLO。<!-- source-family:SF-2025-ARXIV-2510-06820 -->

生成器本身也可承担重排，但是否能继续原KV，取决于adapter改变了哪些token的计算。一个[受限shared-prefill分支](https://arxiv.org/html/2610.40454v1#S3)在同backbone上用adapter/pointer probes评分：main路线让adapter作用全token，选top-n后关闭adapter、重新prefill；activated路线只在probe token启用adapter，可续未改动的base cache，却仍驻留全部k候选。Hybrid backbone还必须复制完整KV及DeltaNet conv/recurrent state，不能拼独立passage状态。它用已有shared-prefix能力，不将旧原语计新；0.8B bitwise check也不授9B或不同runtime逐bit，100QA/single seed、五个已查prefix与chat-marker反侧、vLLM概率/翻转差均限制人口。Singlepass仍含完整prefill与batched probes，k增大仍增memory，zero-shot200候选collapse/跨query batch反退，crossencoder单query可更快，不把共享GPU倍率当公平SLO。训练、全部prefill/probe、state复制与生成质量回归全费；cache构建、adapter作用域、候选或净质量失配时保独立reranker/重prefill与原文支持核验，不从同模型/同维cache批准任意状态续用或免费重排。<!-- source-family:SF-2026-ARXIV-2610-40454 -->

### 效用监督必须绑定指定 Reader 与反馈人口

缓存改变评分的计算位置，监督则改变评分所代表的目标。文档相关、能改善某个 reader 的回答和事实足够，是三个不同责任；后两者不能由更短的线上评分路径自行认证。

当 reader 不能微调、但能提供词表概率时，仍可让它为检索训练提供信号。[RePlug](https://arxiv.org/html/2301.12652v1#S3.SS2)把每篇文档分别同当前输入交给同一个冻结 reader，再按归一化的检索分数混合下一 token 概率，不是平均 logits 或拼接所有文档。离线训练用真实续写在各篇文档条件下的似然构造教师分布，更新检索器而不穿过 reader 反传；原方案随训练定期重编码并刷新索引。上线时不再需要真实续写，却要支付多次前向，且只给文本或截断概率的接口不能等价替代。受测随机文档的混合不及相关文档；即使语言模型分数提高，也不能据此批准文档事实或多篇证据已足够。

Document-side 也可把固定 retriever 的相关性排序改为下游 reader 条件下的效用排序：离线让每个候选单独作为 context，用生成答案的下游任务分数造标签，再把这些次序蒸馏进 listwise reranker。这样不必在线为每个文档调用 LLM，也不必刷新 retriever/index；但 label 绑定 generator、prompt、评分协议和目标任务，答案分数更高不等于文档具有事实支持。<!-- source-family:SF-2026-ARXIV-2601-19535 -->

[LURE-RAG 的有限 QA 对照](https://arxiv.org/html/2601.19535v1)把该 label 交给 lexical/topic 特征的 LambdaMART，并以 dense ranking 变体对照 KL 训练的改造 baseline；它支持局部质量—ranker 容量分支，不证明原始 RePlug 或完整 RAG 成本被普遍改进。单文档训练效用没有建模多文档互补与冲突，标签生成、特征/topic 建模、ranker 训练与在线重排都付费，跨 model 结果仍限受测 reader。证据组合重要、标签迁移失配或净收益不足时，保留 relevance/hybrid、原 reranker 及独立 support 核验，不让 utility 次序取代证据充分性。

效用标签的producer还可能看过比线上predictor更多的条件：先让teacher在完整候选与带引用reasoning中给段落分级，再把标签交给只读query与单篇passage的小classifier。[受限context-utility分支](https://arxiv.org/html/2512.06464v1)用这条蒸馏路径减少在线teacher调用，却不让predictor自动拥有先前已选集合或剩余信息缺口；contextual标签的名字不能把query–passage打分变成逐步条件互补性。标签格式、teacher可见人口、predictor输入与最终reader须分开绑定，训练标签和验证费用也不能从推理预算消失。固定10/20候选、小型QA与部分EM反退只支持局部排序取舍；来源支持、组合需求或迁移失配时，保原relevance/utility reranker与独立sufficiency核验，不由高等级分类或更少文档批准证据集完整及普遍净收益。
<!-- source-family:SF-2025-ARXIV-2512-06464 -->

下游效用也可以用来更新retriever，而不只蒸馏固定候选的reranker：先在有gold答案的离线候选池中，用固定consumer生成答案的概率建立正负参照，再对当前检索到的新候选重新评估，形成contrastive训练对。[受限反馈分支](https://arxiv.org/html/2510.24652v1#S4)改变的是候选到达后谁给标签；所谓on-policy在这里描述当前retriever调用，不等于无偏policy-gradient保证，也不是部署时不再需要答案或独立监督。consumer、prompt、gold、候选池及评分缓存须共同绑定，consumer或任务改变后重新确认标签；单文档答案概率不代事实支持，也不表达全部多文档互补性。

固定bag-token索引再用当前encoder重排，可以减少整库随参数更新重编码的需要，但这份已有SiDR接口不保证第一阶段候选覆盖当前全库top-k。在线正负阈值还可能重叠：以离线负例最大值为正门、正例最小值为负门时，中间概率可同时满足两种身份，未明优先级或互斥规则前不补成唯一recipe。局部consumer训练升而迁移或传统IR退，说明效用标签并非通用相关性；换encoder/index的对照也不唯一识别staleness。离线候选全部生成/判分、在线检索/重排、缓存、训练及各consumer独立回归均计费。支持、标签资格或迁移失配时，保冻结retriever、已有离线utility reranker与relevance/hybrid及原文核验，不由少次整库重编批准免费、普遍相关或无幻觉。

<!-- source-family:SF-2025-ARXIV-2510-24652 -->

单文档效用不够时，也可以在离线训练中无放回采样有序文档prefix，每加一篇就让固定reader回答，以答案任务分数训练reranker。固定reference从同一初始候选池greedy选出对应长度prefix，其答案分可作为时间相关基线，省去独立critic；但这不是当前采样路径的条件价值。训练反馈覆盖多文档并不表示scorer已经读取组合：若query–document分数只算一次、后续仅mask并重归一，它仍没有每步重估文档互补性。<!-- source-family:SF-2026-ARXIV-2604-02091 -->

[RRPO的有限QA对照](https://arxiv.org/html/2604.02091v1)支持固定候选与reader下的局部排序收益，不证明RL优于同反馈监督训练，也不让reference比值取得通用PPO保证。Gold答案任务分数不是证据support，换reader、候选池、prefix预算或参考策略需重验；rollout、各prefix reader调用、训练与replay缓存都付费，局部调用节约不能代替端到端成本。召回不足、组合依赖无法由单次scorer表达或收益不合算时，保留relevance/hybrid、已有utility reranker与外置support核验。

#### 人口级排序约束不能由单题效用或位置代理代签

重排目标还可能属于一批查询，而不只是每题答案效用：在二元且两侧答案均可接受的受限任务中，先扰动各 rank 的文档 group 配置，用实际生成结果拟合位置级偏差 proxy，再以总体预测偏差和 relevance 提出各 query 的 assignment；固定乘子时分别求解，枚举后只从已生成的候选配置选择。[受限总体约束分支](https://arxiv.org/html/2605.15790v1)把人口级目标与单题排序接口连接起来，不等于解出原离散问题的全局最优、单人公平或事实正确。预测 constraint 必须与实际生成验收分开：原实测仍有超过阈值及较 vanilla 更差的模型/切片，位置回归也不是内部 attention 的因果权重。候选缺 group、无配置达标、模型或 k 改变时须保留不可行结果并重校准，不能靠舍入或更高 cosine relevance 签发公平。标签、全配置生成、拟合/assignment、检索与独立 held-out 生成全部计费，优化器更快不代净服务预算。真实输出、支持或费用不合格时，保原 relevance/hybrid 与已验 reranker、独立任务核验和明确治理规则，不由代理分数替实际输出承担保证。<!-- source-family:SF-2026-ARXIV-2605-15790 -->

#### 效用监督落到 Retriever 以后，第一阶段召回仍要独立检查

若检索器只学语义相似，读者真正需要的答案信息可能排在后面；把强 LLM 放在每次检索的重排路径上虽能评估下游效用，却使在线成本随候选数增长。一个条件分支把指定 reader 对参考答案的偏好留在**离线训练**：先对候选文档估计生成效用，以成对排序训练较稳定的 utility proxy，再把候选间的软效用分布蒸馏进双塔 embedding；线上仍用 ANN 取回，不逐候选运行 teacher。这改变的是第一阶段检索目标，而不是让 embedding 相似度成为答案正确或文档支持的概率。Teacher、参考答案集合、候选池与索引版本共同决定该目标；换 reader 或答案空间时必须重验，不能只复用旧向量。<!-- source-family:SF-2026-ARXIV-2604-22722 -->

离线 LLM 标注、proxy 学习、hard-negative 选择和重建索引是新增成本，teacher 的措辞/长度偏好还可能把有用文档误标为负例。UAE 的 QASPER、NewsQA 受限实验并非各项都优于效用重排对照，报告的检索阶段速度也不含离线训练与最终生成；因此只有固定 reader、稳定语料和足够可校验答案对时才值得采用。reader 常变、需要跨文档组合或人工 provenance 高于代理效用时，普通语义/词法候选加独立 reranker 与 evidence gate 仍是清晰的基线。<!-- source-family:SF-2026-ARXIV-2604-22722 -->

如果团队只有目标域的相关性标签，也可以用更强的 reranker 教双塔排序，而不把标签改称 reader 效用。先在冻结检索器的候选集上检查教师是否真的改善目标域重排，再比较原检索器、硬负例训练和列表蒸馏的第一阶段召回；教师看不到的相关文档不应被默认为负例。[一组受限对照](https://arxiv.org/html/2502.19712v1)里，专域继续训练在某些设定反而降低 Recall@100，列表型监督能挽回部分而非所有损失。重排分数、首阶段覆盖和最终答案是三项验收；教师不可靠或重建、标注和质量回归不合预算时，保留原检索器和独立重排，不要用“在目标域训练过”替代实测回归。

离线 teacher 固定时，效用标签容易版本化；若 reader 也在更新，还可以将被选文档的历史回答成功率平滑成排序标签，交替训练 reranker 与 generator。这里历史值拥有的是指定 query、consumer 和曝光人口下的成功代理，不是文档独立因果效用：答案可能来自模型原有知识，旧 reader 的失败也可能因消费能力而非证据不足。更新 consumer、候选池或曝光策略后，统计须分版本重验，不能把累积标签当作永久文档质量。<!-- source-family:SF-2026-ARXIV-2602-18734 -->

[历史反馈排序的受限实验](https://arxiv.org/html/2602.18734v1)在训练时只选 K=1 文档，部署却选 K=3 或 7；单文档反馈不能自动认证组合证据、文档顺序鲁棒性或单个模块可迁移。初期 Llama 文档标签、generator rollout、历史存储和两个模块的 LoRA 更新均付费，pairwise 排序代理也不是严格 GRPO 等价。仅 PopQA 训练及其他任务的局部反侧不授通用共同优化优势；consumer 漂移、标签失准或净收益不合算时，保留固定 reader 的离线效用、普通 reranker 与独立 evidence gate，而不由最终答案一次成功替代文档支持核验。

运行反馈也可更新检索侧而不重训generator，但须先区分信号落在哪层：snippet是否有用、整份list怎样覆盖以及某个回答更受偏好，不能直接当成同一种逐doc相关标签。[受限近线分支](https://arxiv.org/html/2511.04880v1#S4)分别训练pointwise与listwise读出、从回答对训练list reward，再更新候选排列policy，最后把teacher信号蒸馏为在线item scorer。固定生成器与配对解码只减少部分混杂，位置启发式分摊不自动无偏；偏好也不认证事实支持，蒸馏后的排序和概率须另验。线上用模型判分并筛confidence的“非不满意”不等所有真人满意，局部QA仍有反退，单list中位评分时间不代全链尾延迟。全部反馈/标注、teacher/RM更新、蒸馏与索引刷新和独立答案/旧能力回归均计费；曝光、偏好或净质量失配时，保原静态reranker、可核相关标签与原文支持检查，不让更受欢迎的list自授事实与发布资格。<!-- source-family:SF-2025-ARXIV-2511-04880 -->

知识效用也可以在当前问题上先作有界试读，而不只复用离线teacher或历史成功标签：为每类已取知识各生成一个临时回答probe，再让判别器同时读问题、该类原知识和probe，决定保留哪些知识类型；最终reader读取的是所留原知识，不是把probe答案直接当证据。[DK2R的受限接口](https://arxiv.org/html/2509.07817v1)允许保留两类、一类或均不保，与固定quota、逐文档离线排序和最终答案选择不同。生成与判别来自同一模型时，共同错误仍可能通过，自评有用不等事实支持；type级决定也不能识别同类内部的错误条目。候选实体、知识版本、caption/clue与selector/reader身份须分别保留，额外知识与LoRA的共同变化不能由词面平均改善拆成单机制收益，局部指标亦会退步。实体/图编码、caption、每类probe和judge、clue、最终生成/训练及独立原文核验全部计费；类型不稳定、支持不足或净预算不合时，回到固定已验类型、普通reranker和直接source核验，而不让试读一致替代证据gate。

<!-- source-family:SF-2025-ARXIV-2509-07817 -->

### 候选交互、监督蒸馏与预筛是三种不同改动

集合条件可以进入当前 scorer 的前向，也可以只存在于离线 teacher 的监督中；几何预筛则改变送入 scorer 的候选集合。三者不能因最终都输出一串分数而合并解释：第一种要冻结候选池验交互，第二种要核 student 实际可见条件，第三种先看相关证据是否在过滤中丢失。保留原始候选与最终 reader 输入，才能识别更好的排名来自哪一层，而非仅比较最终均值。

在线重排也不必把整组候选写成一条待生成的ID序列：可以独立编码每个query–passage pair，在相同位置读取多个view表示，再让每个view的单步decoder读取全组对应表示，形成集合条件anchor，按anchor与各候选表示的点积聚合直接评分。[MVP的受限分支](https://arxiv.org/html/2509.07485v1)把pair编码与集合读出拆开；在候选K/V不带额外序号位置、并一起置换的条件下，anchor对这份顺序不变，候选分数随之等变，不等消除内容/选择偏差。表示仍依赖query、anchor也随候选池改变，不能作为query无关文档cache；正交正则只约束方向，不能证明独立语义。应绑定query、候选池、view/模型、输入截断与评分协议，独立验收排名和原文支持；局部任务及消融仍有反退，关vLLM加速后的倍率不授优化服务或完整RAG的SLO。教师次序/训练、所有pair编码、集合状态、排序和reader核验均计费；候选支持、质量或净预算不稳时，保留普通pointwise/listwise重排、受预算的窗口与独立取证，不由一次decoder读出签发充分证据。
<!-- source-family:SF-2025-ARXIV-2509-07485 -->

直接给候选打分的 student，也可以接收依当前排序变化的 listwise teacher 反馈，而不在部署时生成整条排序序列。先按 student 的一组固定首位 scores 排出候选次序，再让 teacher 强制消费这条标识 prefix，从不同位置取得对剩余候选的条件分布；student 则在同一剩余集合上重归一原 scores，逐位置匹配反馈。[DecisionRank 的受限分支](https://arxiv.org/html/2610.42128v1)由此把学生的静态评分接口与教师的动态条件监督接起来，比较坐标是候选 item，不是两模型词表的同名 token；离散排列作为本轮条件，也不能当作已获得可微排序或无偏在线策略梯度。

这让 teacher 的一次 teacher-forced 前向提供多个决策位置的监督，但标签仍依候选池、排序、标识编码、teacher 和 prefix，不能直接等同真实相关性、事实支持或多文档互补。蒸馏还联合离线排序目标，教师质量与训练/文档预算的差异须分开验；原 B200 单 worker 测时排除了 student 排序，不签完整在线倍率。候选构造、teacher 反馈、排序/归一、全部训练与 reader 核验都付费；候选支持、teacher 偏好或净质量费用失配时，保留普通 pointwise/listwise reranker、可信监督与原文支持检查，不由更少生成步骤批准免费重排。<!-- source-family:SF-2026-ARXIV-2610-42128 -->

候选集合也可以先变成一张局部几何图，再把保留子集交给原reranker，而不训练新的集合评分器。由query与初检chunks的embedding关系定义拓扑、给现有边统一初始长度，再按邻域输运差异迭代调整并归一边长，最后用query边的相对阈值过滤，是一条[受限的几何预筛分支](https://arxiv.org/html/2606.15482v1#S3)。拓扑、初始长度和最终门槛是三份状态，边存在不等内容相似，短边或社区也不自动拥有原文支持；理想对称图的分离不能授任意语料相关性。过滤可能丢掉多跳所需的桥接证据，较差embedding亦会使几何误导，故最终排名和reader答案仍须独立回读。全pair成图、最短路/transport、多轮更新、剩余重排与生成都付费，少送候选和免LLM判门不保证净更快；召回、互补证据或预算不合时，保未过滤初池、普通crossencoder与原文核验，不由几何收缩批准噪声已清除或答案可靠。

<!-- source-family:SF-2026-ARXIV-2606-15482 -->

### 共享表示以后，候选集合本身也成为评分条件

两阶段不一定要训练两套完全独立的表示。若同一个 passage encoder 既负责第一阶段召回，又把每篇文档压成一个向量供 listwise reranker 读取，训练目标就承担了两种不同责任：候选集之外的相关文档必须能被 encoder 取回，候选集之内的文档还要经交互后排对次序。只用重排损失更新共享 encoder，固定候选池上的排序可以维持，独立检索能力却可能退化；因此 retrieval 对比目标不能被看似正常的 rerank nDCG 静默删除。一个条件性分支让 encoder 与 reranker 联训，分别保存两项目标及文档向量、索引版本，再用固定候选池测重排、用重新构建的真实候选池测召回与最终答案。把每篇候选压成单向量、以 contextualized passage state 和 query 汇总 state 一次打分，可以避开输出排序文本的 decode，但不会恢复压缩时丢掉的证据。<!-- source-family:SF-2026-ARXIV-2604-22180 -->

这条分支用双模型全参数训练、离线编码、索引重建与表示耦合，换取更短的重排输入；“每篇一个 token、零生成 token”只描述重排器的部分执行，不能代替端到端时延或训练/更新成本。受限实验中，去掉 encoder 检索损失后重排均值未下降，作者报告第一阶段能力退化；dense-only 的跨域候选池也不总胜 BM25，融合反而可能更稳。因此上线要同时验收 lexical 与 dense 候选覆盖、编码/索引刷新、listwise 排序和最终 evidence use。检索域转移、embedding 维度不匹配、重编码预算过高或简单 BM25 已足够时，保留独立 retriever 加普通 reranker，比强行合并更容易维护。该论文只在 Qwen3 4B、TREC DL 与八个 BEIR 数据集的披露设置下支持这项取舍，不能证明任意语料的生产并发收益。<!-- source-family:SF-2026-ARXIV-2604-22180 -->

候选交互还可以进入query向量，而非逐篇重写passage表示：将query与top-20文档列表作为listwise prompt编码成一份向量，再与预计算top-100文档向量评分。[E2Rank的受限接口](https://arxiv.org/html/2510.22733v1#S3)让query依赖候选池、次序与prompt，不能继续当独立query缓存或同原encoder零训练；contrastive加RankNet的训练标签/来源也是身份。PRF超过20的反退提示更多context不必更好，不同训练源与A100上50query局部计时不授全链5倍或生产SLO。建库、候选检索、完整list编码、训练/调参和最终reader都付费；候选支持、顺序敏感或净质量/成本失配时，保原独立query、较简单reranker与实际答案核验，不由向量形式或较少在线pair调用批准事实可靠和免费重排。
<!-- source-family:SF-2025-ARXIV-2510-22733 -->

候选条件query也可以是一段由producer生成、再交独立scorer读取的token载荷，而不是一份固定问题或单向量。让所选retrieval heads从这段载荷向各候选汇聚attention mass，排序损失便可反向约束query该如何形成；[Re³Rank的受限路径](https://arxiv.org/html/2611.02550v1#S3)在前向仍送真实离散trace，反向以scorer固定embedding上的soft分布作straight-through近似，同时更新producer与scorer。它是有偏训练接口，不证明trace正确、可读或忠实；联合训练相对只训scorer的局部差额，也不能替全部增益签因果。头选择与相关标签、候选次序、两model版本及trace长度共同定义评分，初池无相关文档时不能靠重排补回；条件于有gold池的排名分不可冒全链召回。生成/重放、全候选读出、soft词表投影及label/reader回归都付费，batch摊销时间不等请求SLO；载荷、支持或净质量失配时保固定question-query、已验reranker和原文核验，不由更高attention相关分批准充分证据。<!-- source-family:SF-2026-ARXIV-2611-02550 -->

离线文档资产与在线候选交互也可分成两份表示：先固定passage embeddings，在线为本次候选分配局部ID，用global与masked-local交互产生contextualized passage，再让原query向量评分。[EBCAR的受限分支](https://arxiv.org/html/2510.13329v1)保留了离线编码接口，却不使在线文档state独立于候选集合；同一query换Top-k或加入干扰项，原文档得分仍可能改变，不能把“query未更新”当作ranking invariance。应保存离线encoder/语料/索引、候选集合/顺序与local-ID范围、mask和评分器，训练强制把gold补进Top20的条件不能搬成test时已有正确召回。候选数超过训练支持还可触及ID范围，Top50缓解一项问题也不保证永不退；多positive评价与one-positive训练须分人口。全部建库/刷新、候选检索、joint网络训练/评分与reader原文核验计费，单卡batch1 QPS不是完整服务SLO。ID、候选支持或净质量失配时，保原独立向量排序、完整cross-encoder与原文回读，不由缓存embedding或同维接口批准无损重排、事实支持和全链加速。

<!-- source-family:SF-2025-ARXIV-2510-13329 -->

### 扩大评分能力与改变 Attention 读出仍需独立验收

扩大 reranker 还应先声明拟合的目标。候选集上的 Contrastive Entropy 用正例相对负例的 softmax 概率衡量 score/margin，是连续诊断；NDCG 则衡量相关性等级的相对顺序。连续 proxy 不一定拥有更平滑、可外推的 scaling：受限对照中，NDCG 随模型规模与训练曝光较稳定，而 pairwise 模型的 CE 仍有波动，即使已经归一 scores。因而应直接在最终 ordering metric 上做 held-out checkpoint 预测，并把 CE 留作校准/间隔诊断，而不是互相代签。<!-- source-family:arxiv:2603.04816v1 -->

这里的 data exposure 是同一固定数据集在训练中已消费的样本，不等于新增独立数据或领域多样性；first-stage 候选、negative sampling、score normalization、模型家族和 held-out 范围都属于拟合身份。[Ettin 的受限研究](https://arxiv.org/html/2603.04816v1)只覆盖 17M～1B、MS MARCO/BM25 top-100 与 TREC 切片，不能把局部幂律扩成跨语料或任意规模预算保证。多配置训练与诊断增加成本；分布改变、外推误差大或预算不足时，继续用实际下游评价、checkpoint sweep 和固定已验证模型，而非仅凭平滑 surrogate 批准更大训练。

重排也可以保持语言模型权重不变，直接选择内部attention的读出通路，而不生成排序ID或先训练新scoring head：在带gold与hard negatives的离线查询上，按gold文档相对负例的attention softmax份额为各head打分，再固定少数高分head用于query到文档的相关性聚合。[受限对比head分支](https://arxiv.org/html/2510.02219v1#S4)区分了“对gold看得多”与“能排开不相关候选”；copy/NIAH任务选出的head不自动取得relevance排序资格。权重无需追加训练不等无需标签或校准，线上还以真实query与content-free query的差作token读出。head集合、温度、gold/负例与位置人口、prompt和首阶段候选池因而共同定义重排资产，不由attention较大认证文档支持最终答案。

少head描述的是读出集合，不是底层只执行同比例模型：低层状态、其它attention与FFN仍生产所需表示，attention提取和双query校准也付费。若所有所需读出已算完，才可另验不执行后续层的分支；截过被选head会改变评分，不能用平均中层集中批准任意后半模型无损删除。原Granite保留晚层head时，剪后层已有小幅nDCG下降；统一prompt下的重复问题/反证检索也可低于初检，换任务prompt改善仍未补齐全部差额。1000个检测query的五种gold位置不是5000份独立任务，首检、负例制备、head/温度搜索、完整前向与attention驻留、校准/排序和任务回归均计费；局部平均latency/显存节省不等端到端SLO。head迁移、候选或读出质量不稳时，保留完整层、原ICR/QR或普通cross-encoder与独立support核验，不由少于1%的head数签发全链1%计算、通用无损或事实可靠性。

<!-- source-family:SF-2025-ARXIV-2510-02219 -->

当排序输出只是文档相对次序时，逐 token 生成排序文本并非唯一接口。可以把 query 放在候选文档之后，选取特定 attention heads 的 query→document 权重作为连续读出，用相关性等级构造偏好对训练该读出；最终前向可在最深被选层截断，因为该层已经提供需要的排序信号。这条分支把排序责任从文本生成迁移到受监督的 head/weight/readout 联合 artifact，避免的是排序文本 decode，而不是全部 attention 计算。截断仅保留所选排序读出，不意味着与完整模型答案等价，更不把 attention 当因果解释。<!-- source-family:SF-2026-ARXIV-2604-17237 -->

head 选择、训练权重、候选位置与长度、连续得分汇总和截断层必须共同验收；训练后重新选 head 也会改变部署 artifact。原文 211 个训练 query 派生多个偏好对，不是只有 211 次免费计算，显式 attention materialization 与训练仍有成本；有限 Qwen3、top-40 与特定执行配置中部分质量切片退步，生成基线的候选窗口也不完全相同。格式总能解析只消除了输出格式失败，不证明 relevance、evidence support 或最终答案正确。标注与执行条件不成立时，cross-encoder、完整前向或生成式 reranker 仍是有效基线，应比较总成本与独立质量，而不是只比较有无 decode。<!-- source-family:SF-2026-ARXIV-2604-17237 -->

重排若已经用query到文档的attention mass评分，还可以让训练直接监督同一份candidate分数，而不先学生成ID再改读另一种内部量。独立document blocks与共享局部位置使文档state不依赖本次query/候选次序，最终query侧另选少量token参与评分，再在输入候选空间内训练pointer目标并直接排序。独立编码、消费支集与评分目标各有身份；不生成ID只排除了该输出格式错误，不认证相关性或事实支持。

[CompRank的有限对照](https://arxiv.org/html/2606.11700v1)中，均匀片段覆盖可优于文档自身saliency，却有压缩质量损失，更多token亦非单调；长候选表的ID失败反侧限受测训练/解码协议。当前实验仍重算document blocks，预编码query-only时间只是模拟，不含cache存取/驻留/刷新，不能当已交付加速。语料/模型与mask版本、训练、完整编码/检索/评分和reader取证都计费；局部证据稀疏、cache复用或净质量预算不合时，保完整tokens、普通重排与原文核验，不由无ID错误或短online快照签RAG可靠性。
<!-- source-family:SF-2026-ARXIV-2606-11700 -->

Head readout 还可以从训练后静态集合变成 query-conditioned 集合：离线为每个 query 标记合适的 head subset，再训练 query router 在线选择读出组合。Router 拥有读出 proposal，不能把选择 head 写成底层不计算那些 heads，也不能把 attention weight 当作 relevance truth；静态 subset 仍是更简单的 baseline。<!-- source-family:SF-2026-ARXIV-2604-24608 -->

逐 query 标注、router 训练与在线选择增加成本，domain shift 会让旧 subset 标签失效；数学、代码和跨域切片的反向结果说明动态路由并非稳定优胜。应比较包含 label/router 成本的完整前向和最终排序质量；标签预算不足、路由漂移或收益不稳时，回退静态 head、普通 reranker 或完整 reader。

排序标注不足时，还可在开发 query 上逐层测读出，固定 peak 附近的 layer interval，在新数据上只聚合该区间；null query 校准和候选反序用于减轻位置/内容偏差，前向在最深选层后终止。这与受监督 head 或在线 query router 是不同分支：它省去任务排序训练，却仍付开发集层搜索、额外校准前向和 attention materialization；截断只服务排序，不保完整模型答案。[有限跨域对照](https://arxiv.org/html/2602.22591v1)中 Qwen3-0.6B 固定区间在 BEIR 略低于全层；Llama 单次 listwise 变快却稍降排序，反复 heapsort 调用又能吞掉 layer-only 的省算。BRIGHT 按测试子集选择最好层是 oracle 上界，不是部署 zero-shot 策略；两组 A100/300words 与 L40/128tokens 协议不可合并计价。因此不存在由这些实验认证的“所有模型中层最优”，更不把 attention 当 relevance truth；域偏移、校准开销或多次调用不合算时，保留全层、普通 reranker 与完整前向。<!-- source-family:SF-2026-ARXIV-2602-22591 -->

当同一文档在不同同批候选和位置中得到不同判定时，reranking还可先重复抽取小批，保存每篇文档被判相关/不相关的次数，再按这些统计的不确定性分配后续判分预算，而不立即把一次setwise输出定为全局名次。[受限自适应抽批](https://arxiv.org/html/2511.01208v1#S2)先均匀探索，再用逐文档Beta采样提出下一批，最后按后验均值排序；这里的“相关”是该ranker在声明上下文分布下的判断，不是事实可靠或证据充分。候选池、批大小/组成与排列、ranker/prompt及反馈可见顺序共同定义这份统计，原检索未召回的支持仍无法由后验补回。<!-- source-family:SF-2025-ARXIV-2511-01208 -->

自适应选批又会改变文档与谁共同出现，因此不能无条件把更新后的均值仍叫均匀上下文的无偏相关性：固定Bernoulli arm的独立稳定均值假设，须与实际context依赖分别核验；有限探索也不保证校准、完整排序或nDCG最优。应保留固定抽批对照，分别验judged-label稳定性、最终检索质量与答案支持，延迟更新的并行分支还要核phase交接和反馈陈旧性。全部重写query/检索、ranker训练、每批长文本与reasoning、posterior采样/同步及原证回读均费，少LLM调用不等更少tokens或更低端到端时延。上下文依赖、统计支持或完整预算不合时，保均匀重复、固定批/位置、普通reranker与独立support核验，不让Beta置信或线性surrogate的条件regret批准通用最优证据集。

### Packing 提交的是有预算的实际证据，而非完整排名

到这里得到的是分数、次序或候选集合。Reader 真正读取的仍是开篇定义的 `C(x)`；它必须保住证据的身份和必要条件，而不能假设更高排名自然等于更充分输入。

无论排序分支如何，Packing 还要处理：

- evidence authority 与 freshness；
- redundancy/diversity；
- source conflicts；
- position bias；
- per-source/token budget；
- citation mapping。

把 top-k 简单按 score 拼接，会让重复内容占满窗口并掩盖少数反例。

即使候选集合相同，也不必让文档在 Prefill 时互相读取。[Superposition Prompting](https://arxiv.org/html/2404.06910v1#S3.SS2)在共享前言之后为每份文档和问题副本建独立路径；问题副本看本路径而不看兄弟路径，先按模型给路径的相关分数剪枝，最后才让生成读取保留路径。这改变了 attention 可见关系，不是把普通拼接 KV 任意切开重用。前言、文档 KV 可提前算，但缓存应绑定模型、祖先内容、位置和 mask；存取、重复问题及实际并行资源仍要计价。若两篇文档必须合读才能显出相关性，独立打分可能误剪桥接证据；保留更多路径或回退联合拼接，再验引用与回答。作者的计算估算与有限硬件实测都不能单独证明含检索和缓存 I/O 的端到端加速。<!-- source-family:SF-2024-ARXIV-2404-06910 -->

即使已经选好同一批段落，检索排名也不必成为阅读次序。相似度用来在预算内选出候选；若单篇长文的论证或叙事依赖先后关系，Packing 可以按原文位置交付这批段落，不改变它们是否入选。[受限长文问答对照](https://arxiv.org/html/2506.03989v1#S2.SS3)固定检索器、段落集合、预算和 reader 后比较两种次序；恢复原序在不少受测设置中有益，但极小预算的一组测试仍反退，短文能完整交付时全读也可能更好。应保留原文位置、选中集合与最终输入，换 reader 或多文档时重新验证；排列不补漏召回，也不能弥合删掉的中间段落。与多阶段检索比较还要单独计入索引、摘要、回读和额外调用，不由相同输入预算推出同样总成本。

<!-- source-family:SF-2025-ARXIV-2506-03989 -->

候选都能被原文支持，也不证明证据组成没有被操纵。在有多种证据支持立场的争议问题上，可以注入事实正确却单向选择论据的文档，使回答偏移；[受限con-side注入对照](https://arxiv.org/html/2610.34294v1)中，MMR选入更少poison仍比立场配额产生更大的单侧偏差，故去重、多样性和清除poison不能替代组成检查。显式按问题标注支持/反对/中性并重选是一条候选分支，不是要求所有问题机械平分立场；缺中性证据时配额不能兑现，分类器把反对替代方案误当反对目标时，标签配额也会装入同向论据。应保留原rank、实际source与target、缺额fallback及扩检预算，再验答案支持和coverage；该方法可延至rank50，基线仅top20，不把全差额归于配额。分类器制备、额外检索和全部生成/审校计费，真实立场或证据支持不足时保留原文、明确争议和人工核验，不由均衡标签、平均接近零或少量质量评审批准无偏与无损。<!-- source-family:SF-2026-ARXIV-2610-34294 -->

对代码补全，进入模型的工作集还取决于粒度与最后一次截断：同一retrieval结果按file、chunk或method序列化，连同本地prefix填进固定FIM窗口后，左截断会删去不同片段；改变顺序也可能同时改变存活内容，因此不能把次序收益直接归因于recency。[有限代码对照](https://arxiv.org/html/2510.06606v1)中语言和语料的最佳粒度/排序不同，method并非总胜chunk，chrF也不是编译或执行正确性。应保存源span、语言/边界、排序前后及截断后实际token清单，固定K不冒固定token预算；解析/召回/packing、完整prefill/生成与独立代码测试均付费。关键依赖被切掉或质量回退时，保留较窄完整片段、本地真实prefix、原排序与实际执行核验，不用更高文件recall或较长context替消费完整性签字。<!-- source-family:SF-2025-ARXIV-2510-06606 -->

对一篇顺序有意义的文档，位置还可以在检索前参与度量，而不只在最后删掉相邻chunk：给每个chunk向量附加由相对位置生成的两维编码，先以零位置query检索，再从首批命中估计位置中心，构造第二次query，最后另按最小chunk间距选择。[这一待验证设计分支](https://arxiv.org/pdf/2606.01542v1)保持HNSW算法不变，却改变索引表示与搜索邻域，不能假定旧图可无条件复用或把第二次搜索当免费。位置中心可能压低远处的互补证据，间距规则也可能删掉必要相邻段；文档revision、位置参数和两次候选预算须共同保存。原文没有受控检索消融，工业评审亦不证明该策略提高质量，所以这里只保留可检验的接口，不授优于semantic/MMR的结论。重建、两次ANN、重排与独立证据核验均计费；多区域问题、质量或净预算不稳时，保留semantic/hybrid、普通多样性选择与原文回读，不由更分散的index位置批准支持完备。<!-- source-family:SF-2026-ARXIV-2606-01542 -->

在交错的 search–reasoning history 中，Packing 还决定外部材料在因果序列里能看见什么。若新文档只追加在已有推理后面，它的编码便能读取旧推理；一个替代分支保留原交错 history，同时把检索文档另按新到旧复制到 question 与旧 reasoning 之前，让这一副本文档在 causal mask 下不读取那些推理。双视图分别保留操作历史和较少受旧推理影响的证据编码，并不是删除旧 history，也不等于在原 slot 重复一遍 token。[受限文档位置实验](https://arxiv.org/html/2602.09517v1)固定 gold 文档并改变 pre-search reasoning 长度，及 repeat/stack-only 对照，支持这个消费接口的局部边界；语义匹配仍只是检索证据，不获得 truth 或 authority。<!-- source-family:SF-2026-ARXIV-2602-09517 -->

双视图支付文档副本的 context/token 成本；每轮重插 prefix 还可能影响已有 KV 的复用，这是缓存布局上的系统推断，不是该实验已经测出的 runtime 收益。作者任务中也有退步，位置控制不能证明唯一 attention 因果，更不能保证旧推理偏差、错误文档或 prompt injection 全部消失。Reader revision、两个视图的 document identity/citation mapping、预算与 history layout 应一起验收；收益或 cache 成本不合适时仍可保留普通交错 history、独立 evidence gate 与原 packing，而不把复制当作全负载必要步骤。

Packing 决定哪些材料进入 reader；质量 proxy 还可以跨过这个边界，成为 reader 内部可训练消费的条件。[一项受限实验](https://arxiv.org/html/2601.09028v1)把 retriever 相似度、reranker 与 query-performance predictor 的文档分数转换为 token-level indicators，再调节 attention 并以答案监督训练 decoder。这不是只把文档按分数排好，也不把 relevance 认证为 truth 或 authority；indicator 来源、文档/token 映射、归一化、训练数据与 reader revision 必须一同保存。原文矩阵与附录维度、负值缩放语义有未清之处，不能照抄为精确 recipe，更不能声称低分文档的 attention 必然单调减少。<!-- source-family:SF-2026-ARXIV-2601-09028 -->

该分支增加在线 ranker/QPP、indicator 维护和 decoder 训练成本；只比较 attention 附加计算，不能代表完整检索与生成开销。显式 guidance 与 noisy-context training 共同影响结果，局部聚合多个指标反而会退步，噪声训练单独也可能更强；应分别验收质量特征、归一化和训练干预，而不是把综合收益全归给内部 attention。域转移、proxy 漂移、分数接口不稳定或额外成本不值得时，普通 packing、独立 reranker 与原有 SFT reader 仍是清晰退路，最终答案继续经独立 evidence gate 验收。

在固定候选pool内，检索层还可先测“拿到的集合包含多少高价值证据”，而不让一个排序分承担全部诊断：按grade在pool中的稀有度重权、以同pool oracle归一，再分开候选覆盖上界和当前排序的余量。[受限set/headroom分支](https://arxiv.org/html/2511.09545v1#S2)不发现pool外遗漏，也不自动表达证据互补、冗余或位置效应；多个中grade相加仍可能补一个最高grade，不能把cap宣传为绝不可替代。无最高grade时的fallback/NA须保分母，较高set分更不是reader已回答正确。相关judge反复排序的稳定性不等事实或有效置信区间，未闭suffix更新不补完整收敛recipe。标注/检索、索引精度、全部重排judge/选参与最终生成均计费，局部int8或候选深度仍可伤质量；pool、grade或下游支持不合时，保原recall/ranking、原文核验和独立答案评价，不由headroom或rerank-only延迟批准完整RAG最优和SLO。
<!-- source-family:SF-2025-ARXIV-2511-09545 -->

同一passage对检索器相关，不等它对当前reader有正效用：它可能提供答案，也可能以冲突或冗余信息干扰生成。一个[reader-specific context分支](https://arxiv.org/html/2510.21440v1#S4)分别估计正向帮助与负向干扰，再选择context，而不是把IR标签直接当生成收益。其从logit/非拒答估效用依赖“相关context只会答对或abstain”等强假设；非拒答实际可能答错，单段有用也不保证组合后仍有用。Reader版本、问题人口、context顺序/组合及拒答口径须一起绑定，先检索再评分/过滤和最终生成、独立正确性标注均计费。效用代理或组合稳定性未验时，保可信相关性排序、受控context预算、原文回读与独立答案核验，不由更高效用分批准事实正确或检索已无遗漏。

<!-- source-family:SF-2025-ARXIV-2510-21440 -->

### 从逐篇相关转向证据集合的互补与冲突

Pointwise relevance 仍把文档看成彼此独立；真正进入 Context 的却是一个 evidence set。多个高分文档可能重复
同一主张，也可能互相冲突，却没有覆盖 rubric 的关键维度。Setwise selection 应把目标从分数求和改为受预算
约束的联合效用：

```text
authorized candidate documents
→ declared rubric / claim obligations
→ evaluate coverage, redundancy, conflict and complementarity
→ select a bounded evidence set
→ preserve per-document provenance and rejected alternatives
→ answer / abstain / escalate
```

Rubric 本身可能遗漏真实问题，LLM judge 也可能同时影响 selection 与 generation，因此 set utility 不是 ground
truth。Pointwise/listwise rank 在问题单一、文档同质或低延迟优先时继续合理；setwise policy 只在 coverage/conflict
确实主导 failure 时值得额外成本。Rubric-Oriented Document Set Selection 的作者实验支持这一受限分支，不证明
其九维 rubric 或 judge 可跨领域直接迁移。

从简单算例看，若 d₁ 与 d₂ 都复述默认超时，d₃ 单独分数略低但补充版本覆盖，直接累加逐篇分数会偏爱 {d₁,d₂}。集合选择要识别的是加入 d₃ 对当前集合的新增贡献，而不只是它本身相关。可显式列需求，也可用几何多样性作代理；前者可能漏列义务，后者只保证表示方向不同，二者都必须回核实际原文支持。

当候选池已给定，而单篇分数不能表示多跳证据的互补时，也可以让选择器同时读取问题与整组候选，先列信息需求，再将需求映射到passages，输出可变大小的未排序子集，而不是固定top-k次序。[受限集合选择分支](https://arxiv.org/html/2507.06838v1#S3)可把teacher产生的需求/选择序列蒸馏给小模型，改变的是交给reader的集合对象，不让CoT、需求清单或较少文档成为充分支持的证明。应保原candidatepool、需求与来源映射、选中/遗漏集合及reader身份；池中缺失的证据不能由重选补出，集合coverage、答案质量与顺序指标也须分账。Teacher标注、selector全输入与理由输出、训练和后续reader都付费，少传context不能抵销全部选择成本；所测消融不支持需求推理每格必胜。需求漏项、证据冲突或净费用失配时，保原ranking/固定预算context与独立support核验，不由一个集合或token均值批准完整召回和生产SLO。
<!-- source-family:SF-2025-ARXIV-2507-06838 -->

若目标是让固定预算里的证据互补，逐文档相关性与最后的集合选择可以消费不同表示。一条[受限集合分支](https://arxiv.org/html/2604.03240v1#S2)保留原 encoder 的初检次序，只在候选子集阶段启用小 adapter，以归一化向量的 Gram determinant 衡量集合张成的体积，再乘正的 relevance 权重；训练则让标注互补集的 determinant 超过同大小的负集，而非只提高各篇独立分数。这不是语义独立或证据完备的证明，greedy MAP 也不是全局最优，初候选缺失的桥梁不能靠重排恢复。Adapter、负集构造、kernel/选择和下游生成都计费；有限多跳对照有逐 hop 和答案指标反退，determinant-space 的凸性更不认证 adapter 参数全域凸。候选、表示或质量失配时，保留普通 relevance/reranker、已验 MMR 与直接补证，独立核答案支持，不由更大几何体积批准事实。<!-- source-family:SF-2026-ARXIV-2604-03240 -->

当证据有不同义务时，联合选择还可先保留每种角色的最小份额，而不让单一相关性排行把另一类挤出：用同一问题分别查询知识库与安全/约束库，先为两类候选预留slot，再用去重后的共同候选填剩余位置。[一项受限双索引实验](https://arxiv.org/html/2509.03768v1)把这种quota与余量消费接入检索，但slot只在有足量合格独立候选时可满足，overfetch大于最终K并不证明稀少或重复人口总能填满。应把每类实际候选、缺额和来源保留到reader；至少取到一条所需片段、召回全部适用条款与最终回答遵守约束是三项不同验收，不因安全库标签或硬保留slot授合规/内容安全。原同100问择quota再报告不足以证明独立泛化，passage数除以token容量也不是真实利用率。双库制备、两路检索/去重、packing、全部reader与独立义务检查都计费；候选不足、适用性或预算不合格时，保留明确固定预算、直接义务清单核验、人工或拒答，不用填满窗口替代证据充分。
<!-- source-family:SF-2025-ARXIV-2509-03768 -->

联合效用若不能拆成每篇文档的独立分数，部署也不一定要逐次运行一个大型语言模型来生成多条搜索 query。一条条件分支先固定 retriever、库与奖励，用语言模型学习能共同覆盖目标的 fan-out，再把它产生的整组文档向量或搜索方向作为联合训练目标，蒸馏到 query-conditioned diffusion retriever。训练时打乱目标行以适应无序集合，部署时联合生成多个向量，再映射到固定库中的最近邻对象。这里改变的是从逐条 query 生成到联合向量集合提议的接口；最近邻只确认库对象身份，奖励仍可能偏置，不能认证这些文档事实可靠或足以支持答案。<!-- source-family:SF-2026-ARXIV-2603-06397 -->

这条分支把语言模型的部分在线工作移到离线，却增加 RL rollout、合成目标、diffusion 训练与迭代采样成本；联合生成不等于一次 denoiser 前向，更不等于完整 RAG 只有一次计算。[受限集合检索实验](https://arxiv.org/html/2603.06397v1)中，蒸馏后的 coverage 指标仍可低于原 fan-out 模型，局部生成计时也没有认证索引查询、最终 reader、并发或端到端 SLO。Embedding、库或奖励变动会使旧目标失配，换 reader 也需重新验收证据消费；目标难以可靠表达、更新过频或训练成本不合算时，普通 query expansion、reranker 和上述 setwise selection 继续成立，最终答案仍经过独立 support 核验。

证据集覆盖更多立场，不保证生成器在同一 query 的多次回答中表达不同而有效的观点。开放多答案目标需分别保存输入证据的互补性与输出 claim 的差异，并共同验收相关性、事实支持和相同预算下的质量；新观点 reflection 和多轮 MMR 只提出搜索/生成方向，不能把 embedding 距离升级为 truth。Claim 抽取、相似度阈值与 judge 共同定义多样性分数，模板变化或无关长答案也会抬高它。多轮搜索/记忆增加成本，输出 diversity 无增量或 quality 退步时保留单轮检索或普通多样解码，不为观点数量追逐偏题。<!-- source-family:SF-2026-ARXIV-2602-00238 -->

同一组证据已经覆盖答案，也还要检验 reader 怎样消费它们，不能只看 recall@k。固定每题的候选与 distractor 顺序、只改变 gold passage 的 slot，可以把检索到与真正读对分开；再改变 distractor 的 rank—slot 对应，才区分相似度偏好与提示位置偏好。[受限多模态问答反证](https://arxiv.org/html/2606.16494v1#S4)中，首位优势没有被所测 training-free MMR 或重排稳定消除，但这不证明所有 reranker 无用，也未识别 instruction tuning 或模态本身的唯一因果；文本/多模态对照还共同改变了语料。Gold 注入、固定小模型与短上下文的诊断不能代替真实召回人口，字符串错误 bucket 也不是真实 attention 轨迹。候选制备、位置与重排干预、全部 reader 和原文支持核验都计费；排序或 reader 换版时重新验收同证据的消费行为，保留原检索、较窄 context、受控重排或独立分支，而不从“gold 已在窗口”批准答案正确，也不从有限负结果批准停止改进检索。
<!-- source-family:SF-2026-ARXIV-2606-16494 -->

### 文档也可以成为独立生成分支，而不只是拼接片段

把 top-k 文档拼成一个 Context，适合证据需要跨文档交叉组合、单次生成和共享 query prefill 的场景；但文档顺序、长上下文稀释与逐文档归因会纠缠在同一次前向中。另一条条件分支让每篇文档分别条件化同一生成 prefix，训练一个文档先验，并用各分支对已生成 token 的似然逐步更新文档后验，再按后验混合下一 token 分布。这样可保持文档分支身份，并在后验集中时剪去低权重分支；它改变的是**生成状态的组织方式**，不是把检索相关性直接升级为事实支持。后验衡量哪个条件分支更能解释当前输出，不能替代上文的 evidence-set coverage、跨文档关系或独立 sufficiency gate。<!-- source-family:SF-2026-ARXIV-2604-22678 -->

分支化要重复 query 编码并保存多份 KV；不剪枝时，分支数增加会使解码比拼接更慢。剪枝又可能过早丢掉少数关键文档，而单文档边际化并不能显式表示必须联合阅读两篇材料的证据组合；训练阶段还需让模型学会分支混合。BERAG 的受限视觉问答实验显示其特定后验剪枝可改善所测 decode 时间，但无剪枝版本在 K=50 时更慢，且论文未证明端到端 prefill、吞吐、并发或生产 SLO 优势。证据需要互补文档、训练与多份 KV 预算不足，或简单拼接已满足质量和成本时，保留拼接及其独立证据核验更合理。<!-- source-family:SF-2026-ARXIV-2604-22678 -->

每个chunk也可以先独立生成答案，再在答案候选上选择，而不在每个token合并分支后验。一条[受限长文档分支](https://arxiv.org/html/2509.02241v1)从已标注语料学习答案在文档相对位置上的先验，并按候选embedding簇大小的倒数调权；前者只在结构可迁移时提供位置偏好，后者依赖正确答案比重复错答更少的假设，singleton幻觉并不会因此变真。相邻半块的冗余读取可补局部切口，却不能补任意远程依赖，还会改变候选数量/簇密度；增加冗余在不同prompt下也可能反向。应把chunk位置、重复来源、候选原文支持、聚类/权重与选择器版本分别保存，位置先验与稀有性不替代答案验收；短答案相似度与人审不一致时，也不能用外域阈值批准正确性。全部prompt搜索、追加chunk、生成、聚类/先验校准及独立原文核验均付费；结构、标签或预算漂移时，保留原文回读、普通候选/受控聚合与可信人审，不由最少见或最高加权项自动发布答案。
<!-- source-family:SF-2025-ARXIV-2509-02241 -->

若比较每组证据都要先生成完整回答，候选越多，输出预算就越重。另一条分支先把同一检索池重组为多份证据组合，让每组只生成一段短输出，以这些输出的两两相似度和选择较一致的一组，再用其原证据完成回答。[ET2RAG的受限对照](https://arxiv.org/html/2511.01059v1)把短输出用作证据组选择的probe，而不是已经可提交的最终答案；这不同于逐token混合文档后验或给完整候选答案排序。共享top文档与相同模型会让候选相关，词面/语义一致也可只是共同错误，不能由medoid式选择认证多数独立支持或原文充分。<!-- source-family:SF-2025-ARXIV-2511-01059 -->

Probe长度与证据组合数须连同retriever、组内原文、生成/相似度规则及最终生成模式共同保存：短答案可能早已暴露关键信息，长文任务却可能要读到后段才可比较，截短并非无损规则。选中后续写已存prefix与按所选证据重新生成是不同执行路径，不能默认共用KV或相同费用；最终整答仍须独立核原文支持。所有组的prefill/短生成、检索重组、两两比较、缓存驻留、完整回答及预算搜索均计费，额外输出token较少不等端到端更快。晚出现证据、共同错误或净质量/预算失配时，延长probe、保留完整候选/固定context RAG与Unknown，不由训练免除、短前缀一致或经验Pareto工作点签发事实与生产SLO。

### Recall 还要服从固定 Context 的可用工作集

提高 gold-file recall 在 Context 充足、证据独立时通常有利；固定 slot/token budget 下，加入更多文件会降低单文件深度、证据多样性或关键依赖的完整度，最终 resolve rate 反而可能下降。Retrieval policy 因而要同时报告 recall、每项读取深度、跨源 diversity 与下游任务成功，并允许在边际证据不再提高 sufficiency 时停止。这个结论不是“recall 有害”，而是 capacity 约束改变了目标。`arXiv:2608.14838v1` 的结果绑定 12-slot coding context 与作者任务，不能外推任意 RAG 或 corpus。

<!-- source-family:SF-2026-ARXIV-2608-14838 -->

## Relevance 不等于 Sufficient Context

一个 chunk 可以与问题高度相关，却没有包含回答所需的 decisive fact。因而 RAG failure 不能
只分成“检索到/没检索到”，至少要拆成：

```text
retrieval relevance
  candidate 是否谈论同一主题

context sufficiency
  当前 evidence 是否包含形成确定答案所需的信息

generation faithfulness
  输出是否只使用并正确组合这些 evidence
```

Sufficient Context 工作把 context 定义为：包含给出 definitive answer 所需的全部信息；若
关键事实缺失、证据不完整/不确定或互相冲突，则属于 insufficient。这个概念把 retrieval metric
推进为 control signal：

```text
retrieve and pack
→ evaluate sufficiency
→ sufficient: generate + claim/evidence check
→ insufficient: re-query / decompose / broaden source
→ still insufficient: abstain or escalate
```

它解决的是“相关文档诱导模型凭参数记忆补全”的问题，但也新增一个 evaluator。LLM-based
sufficiency rater 可能受领域、prompt、position 和自身知识影响，不能被当成 ground truth；
应使用人工标注切片校准，并记录 rater/version、false-sufficient rate、额外 latency 和
abstention cost。论文在若干 QA datasets 上报告 selective generation 改善，只能支持这个
机制方向，不能外推成固定阈值或所有 corpus 的通用收益。

旧的 relevance/reranking 仍然成立：它们负责高效找到候选，sufficiency gate 负责判断候选
集合是否已足够。前者不能被后者替代，后者也无法从未召回的 corpus 中创造 evidence。

### 先拆开证据交付、实际消费与评价人口

沿超时例子，候选里有新配置、模型输入里保留完整的适用条件、回答正确采用“30 秒”，是三个先后相依但不能互相代证的事件。诊断应先固定 reader、候选和实际输入，再改变其中一层；否则更好的最终分数无法说明修好了哪处缺口。

在检查充分性之前，还要知道 reader 实际看见了什么：搜索菜单中有正确页面，不等于页面已被打开；一次 open 成功，也不等于返回内容被用于答案。应分别保存菜单、工具实际返回的片段、open/find 轨迹与 claim 的支持跨度。[固定搜索菜单的受限对照](https://arxiv.org/html/2610.21731v1)还用同页直接入上下文、读后重申问题等干预检查使用失败；但小样本特定域的恢复不授普遍策略，内部 lens 关联也不证明因果使用。摘要已经充分时不必强制读全文；读取增加预算、噪声和陈旧证据风险，额外打开仍无效时，应回到证据支持、回答资格或拒答，而不是仅增加检索数量。
<!-- source-family:SF-2026-ARXIV-2610-21731 -->

过滤还可为“随机相关snippet被保留”单独校准，而不把相关分数直接当概率：固定score及正例标签，在校准正例上选有限样本顺序统计阈值，测试只保低nonconformity片段。[受限conformal context分支](https://arxiv.org/html/2511.17908v1#S3)在正例人口exchangeable的前提下控制边际保留概率，不保证每题保固定比例、更不保证所有decisive facts或答案正确。重叠片段/同query相关、标签由谁生成、retriever/score/model与topic shift都属于校准身份，query隔离不自动建立全部交换性；极小alpha的边界实现未披露时不补唯一recipe。同模型给标签又回答，会形成共同盲点，少量人审一致也不能替真实支持签字。有限质量表含低于原baseline及非单调压缩项，未显著差异不证明无损；全部标注/编码、逐片评分、校准和生成/独立支持回归均计费。人口、标签或净质量不稳时，保原较完整context、经核snippet与明确Unknown，重校准后再验，不由统计名义coverage或更短prompt批准事实和全链净省。<!-- source-family:SF-2025-ARXIV-2511-17908 -->

诊断reader之前还可固定同一模型、题目、prompt、decoding与score field，分别跑无证据、完整context、检索子集和隔离的oracle支持，避免把本来就会答、检索链漏失与长context利用失败混成一个总分。[四条件协议](https://arxiv.org/html/2606.06758v1)以oracle相对无证据的增益归一化时，仅正分母组有“收回多少支持收益”的含义；其余组保留原始答案/证据指标，raw负值或大于一也不裁成正确率。这个reference不是数学上限，四条件对照也不证明内部因果；有限任务中full与retrieved的次序会不同，retriever变强不能自动补齐reader。四路生成、支持标注与长度/位置回归均付费，模型、语料或oracle资格改变时重新校准，不把比值直接作跨模型榜单或线上sufficiency授权。<!-- source-family:SF-2026-ARXIV-2606-06758 -->

在 oracle 条件下，还可固定同一题目、reader 和金标支持，分别加入相关但不支持答案的文档、随机无关占位，比对只给金标支持的基线，并单独改变支持位置。[The Power of Noise 的受限对照](https://arxiv.org/html/2401.14887v1#S5)显示，不同 reader 在同一随机填充条件下可有相反表现。工程验收应尽量配平总 token 数和位置、核对截断后实际可见的证据，并分报答案、引用支持与拒答。等长是诊断建议；原实验排除会截断的格子，按篇数比较，不等于按 token 配平，也不支持线上填随机文档。<!-- source-family:SF-2024-ARXIV-2401-14887 -->

在固定generator、任务人口与证据格式下，还可把一次诊断拆成‘模型怎样响应证据状态’与‘某retriever多常交付这种状态’：用受控证据先测相对无检索的增益，再按各候选retriever的状态频率加权，复用同一份响应校准，而不为每套排名重跑完整回答。[EviCast的受限分支](https://arxiv.org/html/2611.02387v1#S3)要求同一分层和状态内，真实检索与受控构造的平均响应相容；桥接文档与含最终答案的文档即使都算一条support，也可能不满足这份同质性，需细化状态，不能只按相关篇数线性插值。校准与retriever频率应共同重采样，保留独立测试和不确定区间；未检出状态内差异不是等价证明，未知格式、排序或新reader也不继承旧响应。该估计只提出整套配置是否值得实际验证，不授单题充分性、事实真值或线上权限，任务分数增益也没有自动扣除时延和费用。角色标注/受控证据制备、全部校准生成、检索计数与独立回归均付费；状态支持、响应迁移或净预算不合时，保直接配对实测、原无检索/固定RAG与独立原文核验，不由较少诊断调用或一个正下界批准生产收益。
<!-- source-family:SF-2026-ARXIV-2611-02387 -->

检索评价本身还须分离gold document ID与内容充分性：同一候选池中，未命中原qrel文档的片段仍可能含足够信息，命中ID也不证明reader能得到答案。[RECOR的受限重标注](https://arxiv.org/html/2610.40966v1)用内容条件的支持判断重评同一批retriever，原qrel与内容标签可导致排序逆转；因此比较retriever时应保存相同pool、标签依据与下游consumer，不由ID缺失直接判定insufficient，也不由新排序宣布普遍最优retriever。

其858/211题切片、top-5与reference-visible judge只支持当前协议；中等人工一致性及两Claude的高自一致性不授独立真值。13%–23%的缺状态项被排除，重采样出的多个比较也不是独立显著性证据。重标注、judge与下游回答均付费；支持人口、标签或reader改变时须重验，不能把更宽相关性当充分性，更不让单个judge标签直接批准线上回答。<!-- source-family:SF-2026-ARXIV-2610-40966 -->

### 从缺口诊断进入 Reader 与补检训练

发现输入不足后，最透明的处理是定点补证；只有当同一类错误重复出现，才考虑把边界学进 reader 或 retriever。缺口提案、支持标签、参数适配和最终提交仍是不同接口：训练可降低重复错误，不能让模型自己的“已经足够”取代可回查的来源。

判断缺口还可拆成“提出可能缺什么”与“原证据是否已含它”：从问题和context采样若干missing-information假设，以语义聚类提出代表，再让独立一次check只回到原context检查是否具备。[一项受限充分性对照](https://arxiv.org/html/2512.06476v1)说明这种候选生成与证据核对的分责，但生成者可能漏掉真正缺口，找到一个缺失项不等列尽所有必要信息；聚类代表也不自动保每个假设。strict提示改变拒答/可答判据，不能把不同prompt的最佳分拼成统一收益，文中逻辑例也未建立sound判定器。五次假设、编码聚类、额外checker与后续回答均计费；缺口或checker失配时保Unknown、人工/原文核验与保守补检，不由候选一致或一次“已包含”自签全部context充分。
<!-- source-family:SF-2025-ARXIV-2512-06476 -->

原页已经取到而两个读法仍有分歧时，核验对象也可从“再答原问题”收窄为决定答案的一条可读事实。先比较候选及各自的来源记录，提出关于页上数值、标题或关系的定点问题；图像核验调用只读原问题、该问题和去重后的原页，不直接看到候选答案及记录，再把问题与观察成对交回最终推理者。一项[同页、同调用数的受限对照](https://arxiv.org/html/2611.17853v1#S4.SS3.SSS2)支持这种读取载荷的选择，不把盲去候选等同于独立真值：定点问题仍可能传递错误前提，选错事实也会漏掉真正缺口。候选一致时可核共同前提，却不能据一致跳过检查；两个候选都对也仍可能被后续改错。双读、记录/问题制备、重复图像编码、核验与最终回答均付费，同调用数不等同token和时延。页面缺失、定位/读数或净质量不可靠时，保留原文补检、明确Unknown与可信人工/专用核验，不从更高总准确率批准每类问题、全部完成调用或生产无误。<!-- source-family:SF-2026-ARXIV-2611-17853 -->

要让生成器学会这条边界，训练人口不能只比较“干净 gold evidence”与“完全无关文档”。可先由异构 retriever 产生含难负例的候选，再替换或移除 support passages，尽量保留其他顺序和相关干扰；标签表示当前 context 是否支持答案，而不是世界上是否存在答案。训练奖励随后按 format、所选 reasoning path 和 content 分阶段开放，避免格式或拒答模板代替证据条件。<!-- source-family:SF-2026-ARXIV-2601-04525 -->

[GRACE 的干预与奖励对照](https://arxiv.org/html/2601.04525v1)支持这一受限训练分支，但 ROUGE-L 和引用重叠不是 entailment，best-effort 路径的格式得分不取得事实权；连续 reward 也不保证组内有方差。换 retriever 会改变支持人口并出现局部退步，baseline 预算不完全匹配，数据生成与验证均增加成本。支持标签不可靠或跨域回归失败时，保留原 reader、外置 sufficiency/claim gate 和保守 abstention，而不是用训练得分认证线上 groundedness。

支持人口确定后，还可以选择训练时改动哪些reader参数，而不只把所有参数交给同一拒答/抽取目标。一个实验分支先用相关与无关context相对query-only的activation attribution提出FFN neuron集合，拆开重叠成员，再以无支持输入的EOT目标和有支持输入的证据摘要目标分阶段训练；group gradient mask与被选整层更新共同定义新reader artifact。Attribution在这里负责提出适配位置，EOT负责学习终止行为，两者都不是在线强制拒答或neuron功能独占证明。<!-- source-family:SF-2026-ARXIV-2604-02194 -->

[有限两模型QA对照](https://arxiv.org/html/2604.02194v1)的消融显示整层更新贡献大于额外neuron mask差额，部分context refinement组合还会退步；不能把全部收益或参数效率归给局部neuron。归因样本、相关标签、teacher摘要、mask、被选层与reader版本均需重新验收，IG与数据生成/适配成本不能从推理路径消失。原文归因标签示例尚有未解一致性问题，故不照录精确定位配方或因果解耦结论；标签不可靠、域转移或更新不合算时，保持原reader、普通检索重排与外置sufficiency/claim gate，而不让训练EOT替代它们。

改变reader对context的服从，也可以先调节冻结FFN的输出强度，而不定位并重训一组神经元：每个token由当前hidden产生一个小标量gate，乘在整份FFN输出上，再通过原残差路径继续计算；2sigmoid(w·h+b)在w=b=0时从1起步。[受限Shift分支](https://arxiv.org/html/2606.27786v1#S3)只训练这些gate，并用有gold的parametric-target与context-target两类问题训练选择倾向，目标不是永远相信检索。重复无context回答形成的belief稳定性、去掉主答案的context和gate读出AUC都不认证真实先验、外部source权威或FFN独占知识因果；最终支持仍需独立来源检查。冻结权重也不保能力不变，有限MMLU均值反退、部分RAG项弱于vanilla或SFT；小参数仍支付完整backbone前反向、多rollout、belief查询与检索回归。Gate、gold/冲突构造、模型及reader版本共同定义新产物，不能把不同backbone各自训练的gate叫零样本迁移。支持标签、质量或净预算失配时，保原reader、可展示的来源冲突及外置claim/sufficiency检查，不让计算强度调节自授事实或安全权。<!-- source-family:SF-2026-ARXIV-2606-27786 -->

原文已入窗后，还可先对候选句的hidden state训练冲突probe，再以其选出的句子监督reader的attention，而不将“检到编辑”视作一定消费。[受限冲突适配分支](https://arxiv.org/html/2510.12460v1#S3)先由模型分解原句、过滤候选，再拟合probe/适配reader；被设定的事实编辑不等已取得参数真实知识，probe标签和attention也都不是现实truth。分解器、句子人口、base/层位、probe、attention目标与adapter应共同保存，分别验冲突定位、context-faithfulness和外部事实/旧任务。移除probe同时取消辅助loss的消融不隔离唯一认知因果，更大attention权重也可降低答案质量；分解器身份与配置叙述不齐时，不补成单一确定recipe。全部分解/多句前向、probe标注训练、SFT与独立支持核验都付费，不以一次hidden读出称整管线单次forward。Probe、句支持或净质量失配时，保原reader、普通重排与外置claim/sufficiency核验，不由更聚焦或counterfactual回答一致批准事实正确、完整冲突识别和安全发布。
<!-- source-family:SF-2025-ARXIV-2510-12460 -->

补查也可以改变 retriever 的训练接口，而不只扩大同一 query 的 top-k：让后续 retriever 同时读取原 query 与已被 relevance verifier 选中的有限文档 context，训练时以已有 gold context 之外的 gold 文档作正例，专门提议尚未覆盖的证据。[原版本的双检索机制](https://arxiv.org/html/2602.18425v1#S3)使 query-only 召回与条件补缺承担不同责任；这里的 verified 只是相关性选择，不是事实真值、完整性或答案支持证书，最终输出还会补入未全部验证的检索文档。Verifier 错误与冗余 context 会反馈到下一次检索，LLM 多轮增益可提前停滞，gold-string oracle 也不能被当作线上语义真值。双模型训练、双索引、context 编码与 verification 均付费，少验证预算或跨域可退步；须分别验收补缺 recall、最终 evidence sufficiency 和 claim support。回读不稳、预算不足或证据仍缺时，保留 query-only/lexical retrieval、原 reranker 与独立 sufficiency gate，不以多轮或新文档数宣布证据集完整。<!-- source-family:SF-2026-ARXIV-2602-18425 -->

### 继续补证、澄清与拒答不能共用一个判断

同一表面缺口可能来自未取回的事实、尚未明确的任务，或多轮试读中的错误早停。控制器先分清状态，才能选择补检、澄清或拒答，而不是只提高统一阈值。

还应区分“证据尚未找到”与“当前问题没有可确定的答案”。对确实可答的题，继续检索可能补足支持；对知识未知、用户意图未定或互相矛盾而无法裁定的问题，更多搜索也可能增加貌似相关的材料，让模型从应拒答转为无依据回答。尤其 intent 含糊时，需要先澄清任务，而不是把 query expansion 当作消除意图不确定性的办法。[受限双人口对照](https://arxiv.org/html/2601.05503v1)显示搜索轮数在可答与应 abstain 人口上有不同取舍，few-shot 更早拒答也会牺牲可答题；固定 token-price 系数与模型 judge 不等于真实账单或独立 gold。额外检索、澄清与审核都要计入成本；没有可信可答性标签时保留原始结果、请求澄清或保守 abstain，不把轮数或一个统一阈值当 sufficiency 证明。
<!-- source-family:SF-2026-ARXIV-2601-05503 -->

把同一 query 的候选按顺序分成窗口、遇到答案即停，是节省 reader 输入的合理分支，却改变了 gate 的暴露人口：单个无支持窗口上的拒答表现，不等于连续经过多个阴性窗口后仍能等到真正支持答案的窗口。排序既改变 first-positive 之前的窗口数，也改变窗口内容；只统计这些负窗口的误答，不能当成全部无答案问题或所有模型的幻觉率，也不能假设各次错误独立。应同时记录 candidate 顺序、已访问窗口及其支持标注、首次错误早停、调用与 token 预算，并在独立阴性人口上检查拒答边界；少样本提示不能自行保证消除重复暴露风险。每次拟提交答案仍须通过独立的 claim/support gate，支持不足时继续拓宽 Context、回到完整证据路径或保守拒答，而不是把 reader 的早停当作检索已经成功。<!-- source-family:SF-2026-ARXIV-2512-23836 -->

### 答案覆盖、引用支持与来源信用分别验收

确定证据足够，只给出了生成的前提；输出之后还要检查说了哪些 claim、各由什么支持，以及没有说出的必要信息。下面的拆分、归因与引用模型服务于这些不同问题，不互相充当真值。

信息覆盖与引用支持还应使用不同分母：可把回答拆成子 claim，分别核它们是否获原始证据支持、参考所列信息是否被回答覆盖；再核每个 claim 所在句的引用是否真正支持它，以及已覆盖的信息是否归到了合适来源。一句含多项事实时，要求每个来源各自支持整句，可能错误惩罚分工提供证据的引用；只数引用数或句子相似，又会掩盖其中未支持的事实。分解和 claim–source 映射因此也属于评价身份，不是免费真值。

即使引用确实支持某个 claim，也不能由此推知生成过程用了它。一个[受限的归因敏感性实验](https://arxiv.org/html/2412.18004v1#S5)用选定的上下文文档或额外随机文档承载与原答案局部表面匹配、却不提供所需事实背景的文本，再重生成；只在原 claim 仍出现的样本中检查引用是否被吸引到该文档。这能暴露引用受表面匹配影响的条件，不能直接看到模型内部依赖，也不估计未扰动输入上此类错误的比例。生成与输入长度等条件会影响比较；需要判断引用理由时另设配对干预，不取代逐 claim 回原件验支持。这样，支持、生成对来源的依赖与后文的固定答案来源信用各有不同的证据。<!-- source-family:SF-2024-ARXIV-2412-18004 -->

[MiRAGE 的受限多模态评价](https://arxiv.org/html/2510.24870v1#S4)还区分直接读原视频与用参考文本做代理：参考未写不等事实错误，参考写了也不证明指定视频确有支持。有限主题上的人审一致性不能传给自动 VLM，单视频验证也可能漏掉跨来源推断；F1 汇总须保 precision/recall、支持人口与校准误差。全部生成、claim 分解/映射、原片读取和验证都计费，快速参考诊断与昂贵来源核验可以并存；分解、来源权限或 judge 未校准时，回读原件、可信人审与Unknown，不由一个高分批准 grounded truth。<!-- source-family:SF-2025-ARXIV-2510-24870 -->

来源信用还可在答案固定后计算，而不为每个来源子集重新生成：把答案拆成去重keypoints，为每个source-keypoint取得非负支持分，再定义逐keypoint取最大、跨keypoint加权求和的utility。[MaxShapley](https://arxiv.org/html/2512.05958v1#S3)可精确计算这份固定可分max-game的Shapley，却改变了原重生成game，也不能表示同一要点需要两来源共同支持的互补。公平相对所选game，judge支持分和高信用均非真实因果/授权或现实报酬公平。前30题/每题六source的有限人评、不同gold权限与有位置偏差的Jaccard比较仅给该工作点；8–10倍input tokens不含全部拆解/原答/输出与时间，也非同utility算法倍率。应保固定答案、keypoints/权重、source人口、judge矩阵和utility定义，计全部生成/去重/判分与独立支持核验；互补、支持或净费不合时保原始引用、可信人工归因/较贵子集比较与未决，不由封闭公式或排序相关批准事实来源真值和生产支付。

<!-- source-family:SF-2025-ARXIV-2512-05958 -->

来源支持核验之外，reader还可以把“先如何解释文档”与“再如何回答问题”分成两次调用：检索仍由当前问题驱动，但对每篇已取文档先独立提取内容，不把用户问题及输入图像交给这一步解释器，再让最终reader消费这些派生内容并回答。[MAVIS的受限多模态对照](https://arxiv.org/html/2511.12142v1#S5.SS2)提供这条分支；其引用支持仍回到原文档核验，不让提取器自己为自己的改写签字。它减少问题措辞对一次文档解释的直接耦合，却不证明内容完整、无偏或真实；图像中的细节也可能在转成文字时丢失，派生事实必须保持原document/区域身份和不确定性。

这份输入隔离应在相同retrieved集合与回答预算下独立比较，而不是只因答案更丰富或文档利用率更高就启用。原受限结果中，直接推理提示可让信息覆盖提高而citation支持下降，加入独立提取虽改善部分覆盖/支持，流畅proxy仍会在一些配置退步；文本与图像来源的支持和被引用人口也不同，显式引用份额不揭示内部attention或全部隐藏使用。数据筛选、人核和共享judge的口径仍限制结论，不能把相关一致当作无误视觉oracle。逐文档前向/内容驻留、提取与最终生成、原件验证及独立分模态回归全部计费；内容损失、来源映射或净质量费用不合时，保直接读取原多模态文档、较短可信支持集和独立核验，不由一次KE增益签发三维普胜、事实真值和免费grounding。<!-- source-family:SF-2025-ARXIV-2511-12142 -->

引用支持还可以在答案已经写定后单独训练，而不要求重新生成答案：给定原回答与候选context，先将回答拆成较小的信息单元，再为各单元提出来源locator。它把内容生成与事后证据标注分开，使标注模型不必拥有改写原答的权限；但没有被候选库覆盖的信息仍须保留缺证，不能靠更细拆分补出来源。训练时只看gold来源的匹配器又拥有部署时不存在的支持，须分别保存回答、分解、候选库与gold可见性。

[DecompTune的受限训练对照](https://arxiv.org/html/2510.25766v1#S3)以分解/格式和模糊引用匹配监督这条路径，不使substring、编辑距离或exact引用集合等于逐单元语义蕴含。一个来源支持任一单元、多个来源合起来支持回答，以及每个locator准确属于自己的单元，是不同验收；去掉非法输出或改分句会改变分母，precision/recall的局部取舍仍须保留。合成扩展、gold标注/匹配、SFT/RL、候选裁剪、全部分解与独立来源核验都计费；拆分、支持或映射失配时，保留原答/原件、可信人工标注与Unknown，不由整齐引用批准回答正确或解释其真实生成原因。<!-- source-family:SF-2025-ARXIV-2510-25766 -->

### 多语言证据要分开候选覆盖与语言偏向

单语语料中，用相关性重排再验答案支持，是成本清楚的基线；当同一问题的证据散落在不同语言中，检索器即使已把异语关键文档放入候选池，重排器仍可能偏好查询语言或高资源语言，将其挤出有限的 Context。此时只看总体 top-k 相关性或最终答案均值，分不清是候选缺失、重排偏向，还是 reader 无法利用已选证据。多语言 RAG 应在同一 query、corpus 与候选池下，按**证据语言**分别验收候选覆盖、重排后留存、证据充分性和最终答案支持；query language 与 document language 是不同字段，不能用前者代替后者。重排器只拥有排序 proposal，原始文档继续拥有事实来源，answer gate 独立判断是否足以提交。<!-- source-family:SF-2026-ARXIV-2604-20199 -->

这种切片增加语言识别、跨语标注与候选池构造成本，也可能把语料原本不均衡误判成模型偏向。离线按各语言分别生成答案、再用**已知答案得分**挑最佳语言，可以诊断候选池中的可用证据上界，却不能变成上线时可调用的选择器。受限的 13 语言 MKQA 实验只测试 BGE-M3 候选池后的 reranking；其 character 3-gram recall 改善小且部分语言退步，不证明每种语言均受益，更不证明事实支持或生产公平。语料和用户任务确为单语、普通重排已满足支持检查时，旧路径仍更简单；跨语言切片出现缺口时，先定位 retrieval、reranking 或 reader 的责任，再决定是否值得引入效用监督和额外成本。[受限机制与实验](https://arxiv.org/html/2604.20199v1)

即使 query、evidence 与 output 都固定为同一种语言，reasoning language 仍是另一条控制轴：它可能影响证据整合，但不应默认强制与其他三项一致。保持检索内容、预算和模型不变，再分别比较无约束与指定推理语言，才能定位语言对齐的净值；人工反侧与多语执行增加费用，未校准时保留模型原生推理路径。[German 单语 RAG 的受限对照](https://arxiv.org/html/2610.03136v1)中，强制 German 优于 French，却未超过无约束 English；单一虚构领域的 585 单段与 30 人工 multi-hop 问题、同 family judge 不支持所有语言统一采用同语推理。<!-- source-family:SF-2026-ARXIV-2610-03136 -->

另一条受限分支把问题的原语言与英语翻译先独立拆成子问题，再让配对后的两种查询分别检索并产生答案候选，而不只在同一候选池里改语言排序。子问题配对只能提出合并建议，须保留各自的问题、依赖、检索文档与语言身份；两路答案一致只是一项核对信号，不能替代原文支持或把英语路径升级为事实来源。[双语子问题对照](https://arxiv.org/html/2603.19097v1)支持这一替代接口，但相似度重定向两图的边不保证融合图仍无环，紧邻前一步的答案也不等于保存全部父依赖；因此不能由成功拓扑排序或judge通过认证完整多跳推理。原题翻译/抽样人口、top-k与额外检索、拆问、生成和重试预算须分账，平均EM改善仍有F1及语言切片反退；配对不稳、依赖冲突、支持不足或预算触顶时，保留两份未合并路径、固定单语/跨语检索与独立support gate，或明确拒答，不以反复生成直到通过自签可靠性。<!-- source-family:SF-2026-ARXIV-2603-19097 -->

递归拆问还可以在每个非叶保留两个答案producer，而不让child汇总成为唯一上行输入：一路按子问题的依赖顺序回填并汇总，一路直接按该节点原问题检索时序事实并作答，再把两路结果交给原问题条件下的选择器。[受限时序QA分支](https://arxiv.org/html/2509.03995v1)改变的是错误传播的候选支持，不让两路同源KG/模型变成独立证据；它既可能救回错child，也可能替换正确child，选择仍须回原事实支持。依赖替换前后问题、child/direct来源和时间粒度应分别保留，year/month格式化不能补成未知具体日或抹去before/last语义。原式两候选与末文三来源、图中gold字段的实际prompt路径未核齐，不补第三票或宣完全无特权/可执行recipe。简单题/时间答案切片仍有反退，更多事实亦可降accuracy；拆问、每节点双路检索/生成、summary/选择和独立原文核验全计费。分解、时间支持或净预算失配时，保留直接取证、较浅递归与可信时间过滤，不由多数、自评或递归次数批准事实答案。
<!-- source-family:SF-2025-ARXIV-2509-03995 -->

时序多跳还可以先收紧路径支持，再做语义排序，而不只在每个子问题取最相关邻居：按声明时间方向保留单调路径、跨实体连接候选segments，先过滤时间条件，再按semantic score/top-W展开，并读取相应类型的派生memory。[MemoTime的受限构造](https://arxiv.org/html/2510.13614v1)把时间约束、搜索预算与复用先验联在一起，但它依赖实体/时间事实和问题链接可得，单调路径也可能排除需要回溯或非单调关系的合法证据。LLM自判verified只提出接受建议，memory回写不使答案成为原事实；应保存原图/来源、路径时间、筛前候选、宽深预算与记忆版本，再独立验答案支持，不能让被过滤内容悄悄退出完整性义务。更深搜索可增加幻觉与调用，原去tree反侧的文字方向/数字冲突不擅修，主表与附录不同模型/外部baseline不当同harness因果。建图/索引、全部路径扩展/验证、memory写回与后续查询均计费，8.75calls/43.11s不签低延迟；时间/实体或支持不足时，保原文回读、较浅普通检索/显式时间过滤与不写回，不由单调路径、Hits@1或自验批准全时间推理、持续正确和全链净省。

<!-- source-family:SF-2025-ARXIV-2510-13614 -->

### Query 本身也要经过 Robustness Gate


传统 top-k 默认 query 的实体、时间、范围与前提可信；在这个前提下，按 relevance 召回再判断 sufficiency 是最短路径。可当用户问题带有错误前提或确认偏误时，高相关文档可能只是更擅长迎合错误方向。一个受限分支可以对 query 做保持任务意图的 counterfactual perturbation，比较候选证据能否在前提变化后继续支持同一决策，再把稳定性作为 relevance 与 sufficiency 之间的独立风险信号。Critic 只拥有 evidence-risk proposal；原始来源和 answer gate 仍拥有事实与提交权。<!-- semantic-body-binding:SF-2026-ARXIV-2605-01302 -->

这一步用额外扰动、critic 校准和更多 abstention 换取对迎合性检索的抵抗，也可能因偏误模板覆盖不足、critic 漂移或真实问题本就不稳定而误杀证据。普通 query、低风险检索或无可靠扰动集时，仍应沿用 relevance → sufficiency 主线；高风险结论则回退多源原文核验或人工判断。作者证据只覆盖其 decision benchmarks、扰动合同与 critic，不能把 robustness score 当作事实概率或生产固定阈值。

保持同一信息需求的改写还应分三层检查：先比较各query取得的document集合，再固定同一份检索证据检查reader，最后才让各改写各自检索并比较端到端输出。集合Jaccard、固定证据下的回答相似与完整系统的稳定性不是同一个量，也都不等事实正确。一条[跨改写训练分支](https://arxiv.org/html/2510.04392v1#S2)以其他改写的rollout相似度奖励当前回答，再在同一改写的rollouts内归一；词面BLEU可能奖励共同错误或空泛答案，独立正确性与原文支持仍须另验。其有限对照中，固定证据可提高一致性却降低准确率，部分任务又落后普通SFT，故不能把更稳定直接批准为更可靠；长答案不加accuracy reward，也不等已证明整条管线无监督；正文与附录对改写teacher输入的说明不一致，实际是否获得标准答案尚未核实。改写来源/语义等价、corpus/retriever、reader、reward与评价人口共同版本化，teacher、多rollout、相似度、训练和独立核验全计费；改写变义、同质错误或净质量反退时，保原query、固定reader/普通SFT与独立support gate，不由一致性自奖签发truth或安全保证。<!-- source-family:SF-2025-ARXIV-2510-04392 -->

检索表示的鲁棒性还须把query与corpus的修改权限联合冻结：若两端同时含同类非语义标记，向量接近可能来自共享表面扰动，而不是原问题与文档真的相关。[EmoRAG的受限反侧](https://arxiv.org/html/2512.01335v1#S3)不支持只改库就影响任意正常query，符号错配与位置变化仍会失效；PCA聚簇或某架构公式也不证明所有encoder的同一因果。以污染文本为正类的检索F1与clean不取污染，不等真实相关召回或答案质量；改写/检测防护还须验原语义、未知扰动和良性效用，局部零ASR不授完整安全。两端原文/写权限、encoder/tokenizer、索引/截断、正类与最终reader/judge须共同保存，全部候选搜索、建库、检索生成、多路改写/检测及独立clean支持回归均计费；语义或权限不明时保可信原文、多来源回读、较窄已验检索与Unknown，不由特殊标记相似度或高攻击分批准事实支持、通用规模定律与免费防护。<!-- source-family:SF-2025-ARXIV-2512-01335 -->

### Evidence Access Right、Cost 与 Sufficiency 是联合检索状态

<!-- semantic-body-binding:SF-2026-ARXIV-2606-02245:start -->
传统 top-k 把候选文档视为已授权且免费，在公共 corpus、单次查询和成本可忽略时合理；受许可、付费 API 或组织预算约束后，相关性最高的 evidence 可能无法访问，也可能消耗后续查询需要的共享预算。检索控制器应先由 authorization owner 判定 access right，再把 source authority、cost tier、per-query budget、shared budget、已购 evidence、当前 sufficiency 与停止条件写成同一 versioned state。Selector 只能提出购买/读取 proposal，budget owner 原子扣减并生成 purchase receipt，answer gate 根据实际获得的证据决定提交、继续检索或 abstain。

联合控制可在预算内优先取得高价值证据，却会引入价格模型、共享预算竞争、错误 sufficiency 判断与廉价低质来源偏置；cost tier 绝不能替代来源权威。价格、授权或预算 ledger 不可靠时，应回退仅使用已授权免费 corpus，或升级人工；预算不足且关键 claim 无证据时拒答，而不是用参数记忆补齐。论文使用模拟价格和简化检索环境，支持 cost-aware selection 的机制方向，不证明真实许可、paywall、组织结算或生产尾延迟。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-02245:end -->

### 真实 Evidence 也必须匹配当前 Query 约束

来源可信、陈述为真且主题相关，仍不等于它对当前问题拥有 support authority。同一实体的上一年度、相邻子集、
兄弟对象或不同 answer slot 都可能形成高度可检索的真实 evidence；若 reader 把其中答案直接迁移到当前问题，
factuality 与 relevance gate 都会通过，但结论依然错误。因而 query controller 应冻结原问题 identity 与关键约束，
包括 entity、time、scope、unit、negation 和 requested answer slot；evidence admission 再记录每个 span 实际支持的
约束范围、当前 query/rewrite revision 与 accept/reject 理由。只支持相邻问题的材料可以作为 re-query、decompose
或定位原始来源的 clue，不能直接进入最终 claim commit。

这种约束对齐增加结构抽取、比较与审计成本，抽取器本身也可能漏掉隐含条件；低风险简单查询可继续依赖普通
rerank，关键约束无法可靠抽取时则回退精确过滤、再次检索或人工核验。构造的 nearby-evidence 实验在 12 个
model–benchmark pair 中证明这类失败可发生，并显示 later、answer-shaped evidence 更易被采用；但实验隔离了
真实 indexing、ranking、freshness 与 source reputation，constraint-checking prompt 也只部分缓解。因此它支持
增加 query–evidence alignment gate，不支持真实网络攻击发生率或“一个 prompt 已完成防御”的结论。

<!-- source-family:SF-2026-ARXIV-2608-30303 -->

检索过滤与生成器如何消费证据还可以分别训练：全图和subject crop双路取回document并合并，再由独立learned critic逐passage按Yes概率留段，生成器另外学习trace并接受终值/格式奖励。[ReAG的受限分支](https://arxiv.org/html/2511.22715v1)减少生成上下文，不使Yes阈值成为support真值或保证保全；subject检测/crop与过滤都可能丢关键证据。Teacher已看gold answer/relevance label造trace，不是自主发现或独立解释，RL又不核trace因果；原例可宣无段有用却最终答对，答对加格式不能认证grounded理由。当前与rollout旧策略ratio数值1不等零梯度，但旧copy/detach/std0未闭不补运行recipe。应绑定两路来源/索引、subject/critic、标签与teacher、trace和奖励支持，分验召回、过滤漏项、最终答案/理由及旧能力。KB/模型不同不拼排行，单SFT/trace已有反退；全部检测/检索、每段critic、teacher、八路rollout/训练和独立grounding回归均费。来源、支持或预算失配时，保较完整原段、原生成器与逐claim核验，不由少context、高Yes或终值正确批准证据完备、faithful和净省。
<!-- source-family:SF-2025-ARXIV-2511-22715 -->

即使新增句与原source一致，也不能只核这句话便批准最终推断：一条真实局部限定可把注意力引向某个充分性关系，使reader忽略问题仍需检查的另一条链。[ORA的受限漏洞检测控制](https://arxiv.org/html/2610.24873v1#A13)保原function，只增加analyst note；定向关系比随机关系更易改判，但相对同位置中性复述的差额在该域仍未明确。Source-support audit允许合理解释、又用同一模型，不能升级成严格entailment或独立truth；best-of多候选更非单次真实发生率。关系重建、所有候选/判分与独立原文核验计费。应分别核句子断言、对原问题的适用/充分性及最终claim；关系含糊或audit共错时保完整source、逐链核验与Unknown，不由“句子有出处”或未检出注入批准结论。
<!-- source-family:SF-2026-ARXIV-2610-24873 -->

### Web Evidence 可以一路追踪到 Pixel Grounding

普通图像检索返回相似页面，却没有证明页面中的哪个实体对应目标像素。search-to-pixel workflow 先取得 web evidence，
解析实体身份，再把证据绑定到 box/mask grounding；搜索器拥有候选来源，identity resolver 提交实体映射，grounder 只提交
空间位置，最终答案保留整条 provenance。它增加网络 freshness、工具失败与身份同名风险；任一阶段证据不足时应返回未知、
请求人工或只给页面级结果。现有证据限 120 images、645 QA pairs 与作者工具链，不证明开放网络上普遍可靠。

<!-- source-family:SF-2026-ARXIV-2605-12497 -->

### 多模态 Evidence 还要检查模态间的覆盖与支配关系

文本与图像都来自可信来源时，把两者一起交给 reader 看似只会增加信息；但文本如果直接给出一个可复制的答案，
可能压过图像中的相反证据，使“增加 context”反而重新引入错误。因而多模态 admission 不能只逐模态检查真实性，
还应记录每条 claim 由哪种模态支持、不同模态是否冲突，以及答案变化究竟来自新证据还是某一模态的注意力支配。
可先用受限的 reference pass 比较 image-only、text-only 与 joint-input 输出，再把 attention mass 或 sharpness 作为
诊断信号；这些信号只帮助定位支配关系，不能单独充当真实性分数。

这条检查增加额外推理、模态对齐和阈值校准，且受测模型的 attention 不一定可访问或可比较。低风险、单模态材料
可继续走普通 sufficiency gate；当模态冲突无法消解时，应回退单模态反事实、重新检索或人工判断，而不是让更流畅的
文本自动取得 authority。现有证据只覆盖六个模型、三个数据集和单张 RTX A5000，支持“跨模态支配会破坏 grounded
answer”这一 failure mode，不证明 attention 指标是通用 verifier。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-05594 -->

把不同模态并入 GraphRAG，可保存跨页关系，但一个 fact 若同时由图、表和正文支持，按 edge 是否存在筛选还可能把被屏蔽模态的 chunks 带回 reader。更可诊断的 admission 为 edge 保存 supporting chunks 及各自 modality，按当前允许 subset 保留仍有支持的 fact，只传递该 subset 内的 evidence；来源身份不因高 contribution 改写。再在同一题目、图和 ranking 配置下比较单模态与 joint subset，把“新增信息贡献”同“组合后的冗余/干扰”分开，而不是默认模态越多越好。

这增加 provenance、重复检索/生成和切片样本成本，edge 提取错误与输入预算仍会混杂结果。[有限两模态 DocVQA 分析](https://arxiv.org/html/2609.35304v1)的交互量还使用各组最频繁 gold answer 作零模态基线，不是实际空context运行；负交互不单独证明 interference，分组 CI 和模型/intent 变化也不支持固定模态淘汰规则。部署 router 仍须独立验证实际质量/成本与 source sufficiency；支持身份不全、切片太小或结构不可信时，回退原页/flat retrieval、单模态反事实和独立 answer gate，不让诊断分数取得事实 authority。

<!-- source-family:SF-2026-ARXIV-2609-35304 -->

### Escalation 与 Abstention Threshold 必须联合校准

级联 RAG 常分别设置“是否再检索/升级”和“是否拒答”的阈值，单独调参在 distribution 稳定时简单；两者共享同一 evidence uncertainty 时，独立阈值会形成空洞或重叠区域。更完整的 calibration object 把 threshold pair、target risk、calibration distribution 与 fallback cost 一起冻结：retrieval controller 决定升级，answer gate 决定提交或 abstain，二者都不能修改 source truth。

即使两道门按顺序执行、没有规则冲突，改变前一道门也会改变后一道门看到的题。假设先把 20 道最难的题送去补检，按固定答案阈值有 10 道获准作答，其中 2 道错，条件错误率是 20%。若再把 30 道较易的题送去，新增 30 道都答对，补检支路的条件错误率就降到 5%。原有难题一道都没修好，补检调用却从 20 次增到 50 次。要比较两组阈值，必须在同一批起始请求上重放两条路径，把直接回答、补检回答、拒答和各自费用一起算入；这个推演只说明分母怎样变化。

联合校准可以明确风险预算，却新增样本需求、distribution-shift sensitivity 与更多 abstention；认证只对声明分布和 risk level 成立。低风险、单阶段或缺少 calibration set 时，保守规则与人工升级仍更稳。`arXiv:2605.20084v1` 的 §3–§5 只支持其 BalanceRAG threshold certification 与受测 cascades，文中 Limitations 不允许把阈值外推到新 corpus、retriever 或模型。

<!-- source-family:SF-2026-ARXIV-2605-20084 -->

联合 threshold 之外，还可先问当前 retrieval 是否提供完整证据，而不是直接预测答案正确。一个受限 multi-hop 分支将 top-5 是否包含完整 gold support 作为训练 target，用九项 ANN score-distribution features 和 query length 建立较便宜的 confidence gate；再按 retrieval regime 检查 feature 的有效性。它只决定继续检索、交给 answerer 或 abstain 的 proposal，不让 support label 取得 answer correctness 或 source truth 的权限，换 corpus、retriever 与 hop 结构须重验。

Logistic 输出并不天然 calibrated，有限 MuSiQue 上的 MLP、tie 与 ECE 对照也不是所有 query 的风险证书。不能采用‘经验 CWAR 必随 threshold 单调’、空选择集合默认风险零，或将 Bayes 最佳规则的结论直接授予训练得到的 scorer；这些断言不由局部 feature 效果补齐。标注完整 support、校准 gate 与维护 regime 增加成本，需并报 coverage、support completeness、answer quality 与实际 retrieval/生成预算。目标或校准不可信、域移或 evidence 不全时，回退扩大检索、独立 verifier、已有联合校准/abstention，而不由廉价分数签发安全回答。 [必要机制与反证](https://arxiv.org/html/2609.22056v1)。<!-- source-family:SF-2026-ARXIV-2609-22056 -->

## Agentic Retrieval：Relevance 也可以是执行先验

传统 retrieval 常把 relevance 用作一次性 gate：选出 top-k，再把内容交给模型。但复杂问题
需要反复定位、组合和验证 evidence，Agent 可能在 corpus 中执行 grep、局部 read 与追踪
中间实体。此时 relevance 还有第二种用途：

```text
relevance as content filter
→ decide what enters the candidate set

relevance as execution prior
→ decide where interaction starts
→ decide which documents are traversed first
→ decide which local matches survive observation truncation
```

这一区分避免两个极端：纯 top-k retrieval 可能过早截断 decisive span；完全
relevance-agnostic 的直接搜索又会把有限 tool calls 和 observation budget 浪费在低价值区域。
更稳健的组合是让 retrieval 提供 coarse-to-fine priority，同时保留 Agent 对原始 evidence
的局部交互能力。Relevance 是“更可能有用”的 prior，不是充分性、真实性或授权证明。

RARG 预印本在固定 corpus 的 BrowseComp-Plus 与 BRIGHT 设置中报告了更好的
accuracy/interaction-cost frontier，并通过 document order、entry-point paragraphs 与
match-level reranking 实现这种 prior。该结果仍是单篇作者实验，依赖具体 embedding、
corpus、模型、tool budget 与 truncation policy；因此本章只吸收机制，不把其 benchmark
外推为所有 RAG 或 Agentic Search 的默认实现。

### Retrieval Control 应成为 Reader 外部的 Typed State

让 reader 在 prompt 中隐式决定是否检索、查哪里，在 corpus 小且单轮任务中最简单；多源、权限与预算约束出现后，决策无法审计或恢复。RAG controller 应外置 retrieval state，记录 query tree、已访问 source、预算、权限、证据覆盖与下一 routing action，再把受控证据交给 reader。收益是可重放、可恢复和最小权限，代价是 state schema 与 router 错误；state stale、错误剪枝或跨租户泄漏时应回退静态检索/人工批准。exact-v1 只支持 StateRAG 披露的 MARS/SMP 等机制和实验，不证明任意 corpus 或 reader 上的收益。<!-- source-family:SF-2026-ARXIV-2605-25379 -->

检索控制也可成为训练对象，而不只在推理时编排固定工具：把语义与词法搜索各自返回的句子及parent ID保留为候选，再由显式Read动作展开父段，最后生成答案。[GRASP的受限分支](https://arxiv.org/html/2607.10463v1#S3)据此联合训练搜索、读取与停止，但选择过某个标题、读取过它和答案真正受到其中证据支持仍是三件事；同一gold标题同时给两个搜索工具计credit，不能证明两者互补或各自必要，gold-title读取奖励也不认证支持句已被消费。动作schema、句到parent的映射/corpus revision、两个索引、gold标签与各reward条件须一起保存，source内容和独立答案支持核验仍拥有事实权威。移除工具同时改变奖励、返回粒度或prompt的对照不能独占归因单一动作；辅助reward有界亦不保证答案目标始终主导。索引/标签制备、联合训练、全部搜索/展开/生成与独立评价均付费，较少步骤不等完整请求更便宜；标签、来源映射或净质量不稳时保固定hybrid search、受预算约束的父段回读与独立claim gate，不由更高训练分批准开放域事实或自动最优停止。

<!-- source-family:SF-2026-ARXIV-2607-10463 -->

### Query Policy 与 Evidence Graph 分开拥有控制与证明

<!-- semantic-body-binding:SF-2026-ARXIV-2609-11065:start -->
固定 top-k、固定深度的 GraphRAG 在查询形态稳定时便于复算；复杂 query 却可能需要不同 seed、traversal、depth、beam、anchor/connector、stop 条件与 evidence budget。演进后的 query policy 不是自由生成一段检索提示，而是在 allowlist、范围 clamp 和默认值约束下，为本次请求提交一份有界 control vector。它拥有“准备怎样搜”的 proposal，不能创建 corpus fact、改写 ACL 或自行宣告答案证据充分。

按 query 调参能减少无关路径，也会把 analyzer latency、参数耦合和域外迁移失败带入关键路径。已有受控结果只覆盖共享 graph/generator 下的有限 benchmark：某些设置减少路径却增加端到端时延，跨数据集迁移也可能显著退化。因此 analyzer 过度扩张、控制向量越界、profiling 失效或尾延迟不闭合时，应回退固定 retriever、固定预算和已校准的 traversal，而不是把自适应本身当作收益。
<!-- semantic-body-binding:SF-2026-ARXIV-2609-11065:end -->

<!-- semantic-body-binding:SF-2026-ARXIV-2609-10901:start -->
执行结束后还需要另一种状态：把实际 search trace 转成 evidence-propagation DAG，节点保存 query、result、answer 与 prior sentinel，边记录问题约束怎样被使用、证据怎样流向 claim，以及哪里注入了无来源先验。最小 supporting-query set 和 unsupported-prior edge 回答的是“这次 run 实际依赖了什么”，不能反向证明检索策略因果最优，也不能把结构完整的错误答案提升为事实。

图解析器与 attribution model 本身会漏边、错连或受 trajectory 格式影响；graph score 与正确率的相关性不是 truth oracle。其 identity 至少要绑定 trace schema、parser/attributor 版本、并行或串行路由语义、corpus revision 与无法解析比例。图不完整或高风险 claim 无法回到原始 locator 时，应降级为 unsupported，转人工、直接 citation/entailment、矛盾与约束检查或可执行 verifier。
<!-- semantic-body-binding:SF-2026-ARXIV-2609-10901:end -->

两者组成同一条可恢复链，而不是两个互相自证的模型：`typed query policy -> bounded retrieval run -> evidence-propagation DAG -> claim-level answer gate`。前置 policy 负责预算与动作，后置 graph 负责记录已发生的证据流，最终 authority 仍来自原始证据与独立 gate；小语料、低风险或 schema 不稳定时，静态检索加逐 claim 引用仍是更可靠的 fallback。

### 从固定 Retriever 演进到可提交的 Logical / Physical Plan

外置 retrieval state 后，复杂查询不必直接绑定一个固定 backend。Controller 可以先把自然语言需求编译为带类型的
semantic operators 和 logical DAG，再由 physical planner 为每个 operator 选择检索后端、模型、阈值与执行顺序；
最终提交的是一份绑定 corpus/index revision、backend profile 和成本预算的 physical plan。Logical rewrite 只拥有
等价变换 proposal，physical planner 只拥有计划 proposal，RAG owner 才能在质量、延迟和成本约束下提交执行。

这条路径能让异构搜索、过滤与聚合共享一个可审计计划，却会引入语义编译错误、代价模型漂移和组合搜索开销。
Teacher label、backend profile 或 operator contract 变化时，应使旧计划失效并回退已校准的固定检索路径；单一 corpus、
查询形态稳定或延迟预算很紧时，固定 retriever 仍是更小且更可靠的系统。受限实验可以证明这类规划在其 benchmark
上改善 quality/latency/cost 选择，不能证明跨 operator 全局最优或跨 provider 可移植。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-29151 -->

具体到自然语言定义的文档过滤，physical plan还可以把共享制备与当前谓词学习分开：文档先由固定encoder离线编码，每个新谓词再用少量强模型标签训练轻量query-specific encoder，把较有把握的正负区交给proxy、模糊区交回强模型。[受限的表示摊销分支](https://arxiv.org/html/2509.12610v1#S3)改变的是逐文档判别的执行路径，不是把相似度排序或强模型标签变成事实真值；共享底层向量不等每个谓词已免费学会，训练期投影头也不必进入部署。系统应共同保存corpus/encoder、谓词、标签来源、proxy与阈值版本，分别验收对oracle的一致性、稀有正例召回和真实语义正确性；受测质量目标仍有未达标试次，分桶拟合与线性frontier不能签成硬保证，也不照未闭合的阈值步进发布recipe。全库编码及更新、标签/每query训练校准、全部proxy与复判均付费，少调用强模型不等完整请求同比省时。语料复用低、谓词漂移、缺少正负支持或质量/总费不合时，保留逐文档强模型、已验规则/检索与独立原文核验，而不让廉价过滤器取得访问授权或答案提交权。

<!-- source-family:SF-2025-ARXIV-2509-12610 -->

### Video Retrieval 需要显式的 Physical Plan

<!-- semantic-body-binding:SF-2026-ARXIV-2605-23826:start -->
单一 scorer 在视频规模小、问题类型固定时最简单；复杂查询可以先生成 typed tool calls，由不同视觉/文本 scorer 产出 ranking，再用显式 boolean merge 形成 physical plan。Planner 只拥有计划 proposal，工具 coverage 与最终证据 Gate 才决定结果是否可用。

多工具计划提高可组合性，却会引入调用延迟、schema 漂移、排序不可比和 merge 错误。作者 benchmark 只支持披露工具与数据，不证明开放视频检索可靠；planner 越界、工具缺失或 provenance 不完整时，应回退固定 schema、单一已校准 scorer 或人工检索。arXiv:2605.23826v1
<!-- semantic-body-binding:SF-2026-ARXIV-2605-23826:end -->

### 多跳 RAG 可以把推理计划变成可执行程序

自由文本 chain-of-thought 足以表达短推理，但多跳检索需要反复产生子问题、保存中间值并根据失败修改下一步；仅保留叙述文本时，系统很难区分检索失败、变量引用错误和答案合成错误。一条更可审计的分支把 query decomposition 与 planning 分开：planner 生成受限的可执行程序，runtime 逐步执行 retrieval/QA operator，把中间结果写入 typed workspace，编译或运行错误再作为修复证据返回。程序拥有控制流，原始文档仍拥有事实权威，answer gate 只接纳能回到 source locator 的结果。

可执行表示换来显式状态、确定性错误反馈和局部重试，却增加生成无效代码、sandbox、资源限制与程序正确但证据错误的 failure mode。简单单跳查询仍以固定 retrieval-and-read 为更小基线；高风险场景还需独立 entailment、citation 与权限检查。exact-v1 的五个 QA benchmark 只证明这一接口在披露设置中的任务收益，不证明生成的程序语义正确、生产隔离完备或开放域事实可靠。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-12975 -->

可执行检索程序还提供一种局部训练接口：保留模型自己的querystrings，只变异最后检索步骤的query组合、模态、breadth与retention，实际执行候选并用有标签的retrieval verifier筛选；替换结果后丢弃旧续答，由当前模型重采。[RPL的有限流程](https://arxiv.org/html/2610.24854v1#S3.SS3)让检索通过但回答错误的样本仍训练program、屏蔽该answer loss，避免把动作学习绑死在一次续答成败。Gold coverage或答案字符串出现却不证明证据充分，程序可执行也不授代码安全；全检索ID的coverage不等实际打印证据。候选执行/标签、额外SFT、全部RL/生成及独立rerank服务都收费，少turn不保证净时延/费用改善。支持、预算或语义不合时保固定hybrid检索、受限程序与独立answer/citation gate，不从训练reward或更宽检索批准开放域事实。
<!-- source-family:SF-2026-ARXIV-2610-24854 -->

多步检索还可以把“已读到哪些证据”编码为state，训练下一chunk的后续价值，而不只给每篇文档一次静态相关分：state向量与候选chunk向量的内积提出Q值，按剩余候选逐步选择，再用含原query和已选原文的state继续读取。[Q-RAG的受限分支](https://arxiv.org/html/2511.07328v1#S3)用已标注supportfacts提供终局监督，冻结回答LLM不使这份检索训练无监督，也不让support全含自动认证最终回答或最少必要调用。若候选的位置编码依赖本轮已选chunk，内容向量可缓存，位置消费却须随state更新；query、chunk原序/ID、候选排除、Stop/步预算、在线与target encoder版本须共同保存。内积可省逐候选联合Transformer，不省全库编码、每state/beam前向或索引刷新，有限维打分也不能由通用逼近名称保证任意Q可精确表达或训练必收敛。全部support标注、双encoder/target、索引、训练与多步/beam搜索、冻结reader和独立答案回归均付费；证据支持、数值或净预算失配时，保静态检索/原文回读、较短检索链和Unknown，不由高retrievalF1、长输入或单卡训练批准无损上下文、事实正确与全链净速。

<!-- source-family:SF-2025-ARXIV-2511-07328 -->

评估检索训练前，先给未训练policy同样有力的ReAct提示，避免把弱prompt当作训练增量；训练还可分开覆盖support documents的exploration与何时finish的预算学习，让最终reader消费所取证据。[FrugalRAG首版](https://arxiv.org/html/2507.07634v1#S3)用训练期support监督、SFT后GRPO探索这条分支，但support不能成为线上oracle，若干任务也未优于基线。其latency指搜索次数，不能直接当墙钟减半；奖励印式的负域/条件未闭，不在此拼成可执行配方。提示搜索、造轨迹、训练/rollout、全检索与最终回答均计费；证据覆盖、停止或净质量失配时，保强固定prompt、有限搜索与原文核验，不由少调用批准充分证据或全面训练优势。
<!-- source-family:SF-2025-ARXIV-2507-07634 -->

显式 Agentic RAG 逐 token 生成 thought/subquery，透明但延迟高；LatentRAG 把 reasoning 与 subquery 变成一次前向产生的 latent tokens，并与 dense retriever 联合对齐。系统因此必须把 latent query、retriever revision、parallel natural-language decoder 与 evidence admission 作为同一 run identity；并行解码只能提供可观察视图，不能证明真实 latent control。对齐或审计失败时回退显式 subquery、单步 RAG 或人工可读 trace。

作者在七个 benchmark 报告约 90% latency reduction 与 comparable performance，但摘要未绑定硬件、backend、batch/concurrency/SLO；不证明生产尾延迟、可解释性或开放 web retrieval。 INFER-SCHEDULING 可消费 latent path 的成本模型；AGENT-RAG 拥有 query/evidence state。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-06285 -->

逐层归因还可进入配置搜索，而不让诊断者直接掌握控制权。冻结 exam、gold span、corpus 与 judge，每 trial 保存配置、召回证据及答案；Diagnoser 读取本轮整体/已召回 gold 的子人口准确率、失败样本与历史分数走势，不读取过去配置、成本及 frontier。另一 Proposer 才读取合法未试空间、完整配置史、诊断和剩余 trial 预算，提出下一配置；成本模式维护已观察的 accuracy–API-cost 非支配集合。Gold 缺失或已到而答错仅是当前标注/判题协议的诊断，不是唯一因果。

[Agentic AutoRAG v1](https://arxiv.org/html/2610.08452v1)优化固定 exam，必须另用 holdout 验收；probe 筛选的合成 exam 不是自然请求人口。单轮搜索无法越过条件化多跳的架构上限，diagnosis/价目知识联合消融不能分别授因果收益；API-cost 还未计本地 embedding/rerank、全部搜索与索引构建。价格、judge、诊断和优化调用都需维护，局部 frontier 不授全局最优或总降本。预算少、人口漂移或诊断失准时，固定 hybrid、人工配置/简单搜索仍合理，失败分层不能自行签发部署正确性。<!-- source-family:SF-2026-ARXIV-2610-08452 -->

### Retrieval Router 选择的是检索系统，而不只是文档

固定 BM25、dense 或 multimodal pipeline 在语料稳定、延迟预算明确时最容易校准；异质 document workload 中，query 可能需要不同 modality 与 reranking depth。Router 可以只看 query，在预认证 action 集合中选择检索架构：

```text
query + tenant / corpus identity
→ eligible retrieval actions
→ effectiveness-latency policy
→ selected index / reranker
→ evidence sufficiency and answer gate
```

Soft reward target 比 noisy hard argmax 更能保留 action 间差异，但 query-only router 看不到目标文档 layout，
也可能记住 domain lexical cue。多套 index 会增加显存、更新、删除与 authorization 一致性成本；oracle gap、
P95 latency、index footprint 与 downstream answer quality 必须一起记录。语料单一、成本敏感或路由样本不足时，
固定 hybrid retrieval 仍更可维护。

只看 query 的路由也需要定义谁提供训练标签。[SKR](https://arxiv.org/pdf/2310.05002v1)对同一问题和 reader 分别跑直接回答与检索后回答：直接答对标作不必检索，直接错而检索后对才标作需要检索，两路都错的题不用于这套监督。因此标签表示特定配置下观测到的任务结果，不是模型真正知道什么的证明；换 reader、索引、检索策略或答案验收器后应重做对照。线上验收须保留训练中被丢掉的双错样本，并比较固定检索、固定直答和有预算的路由；覆盖或收益不稳时回到已验固定策略，而不是让模型自信地跳过证据。<!-- source-family:SF-2023-ARXIV-2310-05002 -->

只改变读取数量时，也不能把问题hop数直接当所需文档数：一个hop可能跨多个chunk，同一文档也可能提供多步支持，Top-k前缀还受retriever排序与reader位置偏好影响。[Dynamic RAG的受限反侧](https://arxiv.org/html/2512.14313v1#S4)中，即使用真实hop标签决定k，也可弱于固定五份context；这首先说明预算proxy失配，不只是classifier还不准。另用LLM重排固定候选并把相关项置末，是增加费用和改变consumer的另一分支，不由少最终context推出净延迟降低。应共同保存query/hop来源、原召回与截取集合、排序/位置、reader与完整答案，分验召回、充分性和最终质量；GT retriever/reranker仍是oracle。分类训练、全部检索/重排、生成与独立支持回归均计费；题型、分块或净质量预算失配时，保固定较完整context、已验排序与充分性检查，不由更准难度标签批准证据齐全、事实正确或免费动态检索。<!-- source-family:SF-2025-ARXIV-2512-14313 -->

Router 使用 retrieval-state feature 时，必须与 query-only control 做 matched attribution。一个 feature 能预测后续 step 是否有益，不等于它改变了最终 RUN/SKIP 决策；开发集上的小增益若在 held-out 消失，就不能升级为长期机制。只有 final action、latency 与 failure slice 同时产生可复现增量时，retrieval state 才获得 routing authority，否则保留更简单的 query-only 或固定 pipeline。

<!-- source-family:SF-2026-ARXIV-2609-12437 -->
多步检索还可把“现在推理、检索或结束”和“这次检索读passage、graph还是两者”作为联合动作学习，而不在每轮固定同一backend。先以答案反馈训练可用策略，再仅在正确轨迹内按相对检索耗时重分配奖励，可以避免错误但便宜的轨迹直接因省费获奖；正确性筛选却不认证每次检索或中间理由真实，也会改变训练人口。[RouteRAG的受限对照](https://arxiv.org/html/2512.09487v1#S3)用DPR/PPR与混合排序提供异构候选，但graph-only及部分单跳任务仍可更好，不把少平均回合解释为全链净速。Corpus/graph与两套索引、动作可见字段、正确轨迹过滤和耗时分母应共同版本化，并计入建图、全部rollout/retrieval与生成tokens、调参和独立答案回归。图质量、选择或净预算失配时，保固定hybrid/单backend与明确停止规则，不从更高均分或更少调用批准事实穷尽、正确理由及生产SLO。<!-- source-family:SF-2025-ARXIV-2512-09487 -->

固定 reference retrieval 在错误形态稳定时便于复算；程序修复的反馈还可以改变下一轮“找哪种修改”的 proposal，而不只把失败结果追加到生成 prompt。一条受限分支先在同一 programming problem 的历史错误—通过提交对中表示 edit 方向，再让失败生成 patch 的 edit 向量参与下一轮 reference 排序；retriever identity 因而必须绑定 problem/corpus revision、错误—修复配对规则及 code embedding，不能把失败向量当作真实 bug 原因。测试失败只提供当前 fixture 下的搜索信号，通过同一 fixture 也不授完整程序语义正确；[必要方法与反侧](https://arxiv.org/html/2601.08545v1)的迭代结果还增加生成、检索与执行调用，未做总预算 matched 对照，解释指标又以 repaired code 通过为前提。因此应把 repair outcome、说明质量与完整调用成本分开；edit proposal 不稳定、同题 reference 不足或预算耗尽时，回退静态 retrieval，并把最终 patch 交给独立的 full-project 验收，而不是让搜索与自身测试互相认证。<!-- source-family:SF-2026-ARXIV-2601-08545 -->

### Query、Compression 与 Stopping 是联合 Policy

当 retrieval 变成多步过程，Agent 的决策变量不再只有“下一条 query 是什么”：

```text
query / search breadth
+ evidence retain / discard
+ Context compression / dereference
+ verify / cross-check
+ stop / answer / abstain
```

这些动作共同决定最终 outcome、Context pressure 和 tool cost。只训练 query policy、再用固定 compressor 与
固定最大步数，状态最清楚且便于审计，在短任务和高风险 evidence retention 中仍很合理。Joint policy 可以
根据当前 progress 移动预算：证据重复时压缩，关键 nugget 尚缺时继续 search，sufficiency 已成立时停止；但
它也把 terminal reward 粗粒度地传播到每次 query、summary 和 stop decision，产生新的 credit ambiguity。

检索次数也可以先作探索激励、再作质量条件下的成本，而不在整段训练始终使用同一个reward：冷启动先学习格式，随后用累加正奖励鼓励多跳调用，最后转向按调用次数折扣答案F1。[GraphRAG-R1的受限分支](https://arxiv.org/html/2507.23581v1#S3)沿用R1-Searcher的返回span loss mask，将外部文字与模型采样action分开；其新增分支是阶段化目标，而非该mask本身。提出的衰减形式在首版实现k=1时实际退化为按次数累加，不能据此称已限制频率。正奖励与soft次数惩罚都不执行硬预算；三阶段与graph/text混合改变了多项训练条件，不能由消融或少calls证明充分证据、无rewardhacking或净时延最优。应绑定返回边界、index/graph、阶段目标与checkpoint，计入teacher/SFT/RL、建图、全部读写和答案验证；支持或净预算失配时，保固定检索、可信outcome监督与确定性调用上限。<!-- source-family:SF-2025-ARXIV-2507-23581 -->

多步检索不必先训练一个同时生成所有动作的语言policy，也可以把可执行语法与操作价值分开：先按当前证据、gap、实体及剩余额度构造合法动作集，再让轻量模型只在其中排名。[DynaKRAG首版的受限分支](https://arxiv.org/html/2607.06507v1)用训练期gold support的新增召回监督检索操作，用支持齐全与当前召回分别监督充分性检查和停止；线上只读可观察state，检查产生的缺项再启用gap query。合法只保证操作有定义，不保证新证据真实、齐全或终答正确，不同动作的回归target也不是共同标定的因果utility。独立continuation门可抑制stop，主配置成本权重为零且常接近步数上限，因此不以少调用宣称已学到最优停点或显式降本。终态压缩另用一次模型调用，可能增加总tokens，须和获取策略分开验。应保存动作前提/state、support标注、控制器与generator版本、实际停止原因和压缩前后证据；全轨迹制备/训练、索引检索、充分性检查、压缩与答案生成都计费。有限跨模型迁移仍有目标侧校准与任务反侧，fixed-K和迭代法token口径也不统一；支持、停止或预算失配时保固定检索、确定性cap、原证据与独立答案核验，不由动作合法或较高support recall批准充分性与净SLO。<!-- source-family:SF-2026-ARXIV-2607-06507 -->

训练多步检索策略时，监督也应保留每个阶段真正可见的证据，而不把最终完整passages提前交给所有步骤：按初始化、扩展和聚合制备样本，中间样本只读取截至当步的检索结果，学习对应的累计rationale前缀，末步才整合为答案。[一条受限分步蒸馏分支](https://arxiv.org/html/2510.07923v1#S4)用共享学生消费这些不同信息人口，再学习各组loss的相对权重；权重和teacher的最终答对都不认证每个前缀正确，更不能把gold引导的终步或解释judge当隐藏过程真值。应保存每步query、实际可见passages、teacher前缀与停止规则，分别验中间支持、最终答案和部署时真实检索；补中间目标还会增加样本与训练预算，不能只按相同epoch宣称公平。Teacher制轨迹、过滤/训练、所有再检索和上下文生成及独立回归均付费，局部任务仍不及较强替代；证据、前缀或净质量失配时，保原单步/完整轨迹监督、较简单RAG和回原文核验，不由较小学生或可答的rationale批准通用推理、全部能力保持与净速。
<!-- source-family:SF-2025-ARXIV-2510-07923 -->

过程监督还可把“当前state已有多可靠”与“新增检索改善多少”分开。先在固定history采多份local conclusion，用有答案的校准人口把一致性proxy映到局部正确率；再保原history/query，比较加入或不加入本次证据后的结论，给search与no-search不同过程信号。[Metacognitive search的必要机制](https://arxiv.org/html/2610.41738v1#S3)不把终答reward均匀归给每次search，也不把一致性当事实；旧证据仍在，差额只属于当前state新增evidence条件，不是整段搜索的全局因果价值。<!-- source-family:SF-2026-ARXIV-2610-41738 -->

Mapping随policy、领域和结论采样协议漂移，组内归一与局部reward也可给终答错误的轨迹正过程分。校准标签、多份有无证据结论、额外训练与独立答案支持均付费；少calls不等低推理时延，部分多跳任务仍增调用或质量退步。信号、支持量或净质量失配时，保outcome训练、固定检索/保守停止与独立verifier，不由高自洽或过程分批准答案真值和免费搜索。

“更短 trajectory”尤其不是单向收益。它可能表示移除了得到答案后的冗余搜索，也可能表示 numerical
reasoning 困难、retriever miss 或 compressor 丢证后 premature give-up。因此 evaluation 至少应把：

```text
retrieval coverage / decisive evidence found
compression fidelity / provenance retained
verification performed / contradiction handled
stop correctness / premature-stop rate
task outcome + token/tool/latency cost
```

分开报告，而不是以 step count 或单一 terminal score定义 efficiency。对 compression segment 复用 episode
reward 能降低标注成本，却不能证明某次 summary 对成功有因果贡献；counterfactual replay、不同 compressor/
retriever cross-swap、oracle sufficiency 或人工 evidence audit 只能分别提供受限诊断。

若用 synthetic task generation、off-policy rollout reuse 和线上同一 harness 训练该 policy，train/eval/serve
还必须绑定 corpus/index、chunking/embedding、tool schema、compression transition、step/token budget、reward/
judge 与 policy revisions。共享 harness 可以减少 distribution shift，也可能让 policy 过拟合某个 tool、summary
格式和 evaluator。Static top-k、外部 deterministic compressor、single-task expert 与 snapshot RAG 因而继续
成立；联合 policy 只在多任务、长 horizon 且其额外 state/bias 可观测时值得采用。

联合策略还须把 search-call 与 completion-token 两种预算分开执行：运行时可在调用额度耗尽时移除 search 工具，让模型读取剩余额度并转向回答或 abstain；但按 provider 返回后才累计 tokens，只是事后计量与停止，不等于调用前的硬上限。[有限静态 QA 对照](https://arxiv.org/html/2603.08877v1)显示 search、retriever 与生成预算的收益依任务和模型而变，更多搜索并非处处更好，planning/reflection 也可能退步，不能把“三次搜索”设为通用默认。预算状态、工具 schema 与 usage 口径应进入同一 run identity，内部 reasoning 不可见时单列而不拼统一成本；retrieval pool、reranking、生成和评价全部付费。达到预算或证据不足时保留单步/hybrid baseline、确定性停点与独立 verifier，硬成本契约还需调用前预留和明确超额处理，不能让模型自述剩余额度成为计费或答案正确性的 authority。<!-- source-family:SF-2026-ARXIV-2603-08877 -->

在资源受限设备上，compression 还必须把自身开销计入决策，而不是只比较压缩后的 generation tokens。固定压缩率
最容易复现，但同一比例在短证据、长噪声文档和不同模型上会产生不同的 fidelity 与 energy 结果。一个可部署的
controller 至少需要显式状态：

```text
query + retrieved evidence + source provenance
+ model / precision / device / power mode
→ estimate compression cost and saved generation work
→ choose retain / compress / bypass under a quality floor
→ record realized latency, energy, fidelity and answer outcome
```

压缩器只能拥有 evidence transformation，不能拥有事实 authority；被删 span 的 provenance、可回取指针与
compression revision 仍要保留。单设备、FP16、小模型与 single-query 实验能够说明“压缩本身可能吃掉收益”，却不
足以训练通用 online controller，也不能外推量化模型、并发负载或不同 RAG corpus。输入很短、evidence 不可丢、
压缩 overhead 大于预期 decode 节省时 bypass 仍是正确动作；因此 adaptive compression 的目标是 constrained
net benefit，而不是把压缩率单向推高。

固定总 memory-token 预算还需要决定“给哪篇 passage”，而不只是是否压缩。[AdaMem](https://arxiv.org/html/2609.22100v1)在同一次 query-conditioned passage forward 中生成固定候选 memory bank 和 relevance score，pool 标准化后以 B·softmax(score/τ) 分配连续份额，再用 largest remainder 保持整数总量 B；份额为零的 passage 省略，其余取前 mᵢ 个 memory state 投影给 decoder。它把 uniform 分配改为 query-dependent 分配，却不是直接优化真实 answer utility：score detach 切断离散 allocator 的 answer-loss 梯度，训练另有 teacher ranking MSE 与 generation loss；连续最优仅对假定 log utility 成立，整数 rounding 也不继承真实答案最优性。

候选 bank 在分配前已编码，因此较少送入 decoder 不意味着 compressor 成本随 mᵢ 成比例下降。工程验收还必须检查 mᵢ 不超过实际 bank 容量且总预算 B 可行；per-passage cap 不在该连续证明中，不能说作者已证明受 cap 约束的最优分配。Llama3.2-1B compressor/Mistral-7B decoder LoRA rank 64、25 passages、query/passage 各截到 128 tokens 的 matched OSCAR 对照隔离了 allocation，但单 A100 80GB、BF16/FA2、同 16× 压缩下 AdaMem 为 192.4 ms/56.4 GB，对照为 156.1 ms/39.6 GB，明确付出 latency/peak-memory 代价。Substring-match、模型 judge 和 bootstrap SD 不等于事实真值或多次训练不确定性；不同 compression ratio 的结果也不能拼成通用“同质量四倍”保证。Uniform budget、raw retrieval/bypass 仍是有效回退，原始 source pointer 应可回取，这是工程要求而非 compressed state 自带证据权限。<!-- source-family:SF-2026-ARXIV-2609-22100 -->

固定召回池内还可以先压缩阅读，再按需展开某个候选，而不一次把全部原特征送进大模型。[受限多模态检索分支](https://arxiv.org/html/2510.02745v1)为每个候选制备content与query-conditioned relation两份短表示，让模型输出候选index触发host补入对应完整feature序列，再继续选择；这是原池中的细读，不会补回第一阶段漏召回的对象，也不使摘要或原特征成为事实真值。关系表示依赖本次query，不能当全库永久cache；pool/index映射、压缩与原特征revision、合法/重复index及插入完成后的mask、位置和KV状态须共同验收，特殊token不提供完整执行协议。教师可读GT生成理由，不证明理由忠实；按inspection次数扣reward也不等硬token或费用上限，重复展开、原序列长短与全部候选编码仍收费。有限对照中取消压缩可更准却更慢，取消细读可更快却伤质，课程只提供局部取舍而非无损/统一净速。全部首检/编码、双摘要、原特征保留与再prefill、教师制备/适配和独立支持回归均付费；映射、压缩质量或净预算不合时，保完整候选/普通重排、受限回原文与独立核验，不让触发成功或更少展开批准充分证据。<!-- source-family:SF-2025-ARXIV-2510-02745 -->

### Checker Reward 不能同时充当训练信号和独立证据

用 NLI/grounding checker 给 RAG policy 奖励，checker 与真实质量高度一致时能减少人工标注；policy 适应 checker 后，可能通过迎合判别边界获得高分而不改善证据支持。Training owner 与 evaluation owner 必须分离：checker 可生成 proposal reward，但 release gate 需独立 judge、held-out evidence 与多 seed regression。收益是保留可扩展反馈，代价是双评估链和更高成本；独立性不足或 reward collapse 时应冻结 policy、回退基线并审查错误 cascade。exact-v1 只支持论文的医疗 RAG、checker、模型和实验设置，不证明临床正确性或跨域稳定性。<!-- source-family:SF-2026-ARXIV-2605-25988 -->

检查器本身也可以成为训练对象，而不是只给回答policy打分：分别标注检索、schema选择与内部推理错误，制备正确subtable及工具支持的验证rationale，经监督和强化目标训练PRM，再用它为固定actor的候选链选择或搜索。[TaTToo的受限分支](https://arxiv.org/html/2510.06217v1#S3)把评分器学习与回答器更新分开；训练时人工替换正确表是额外权限，部署不能默认获得gold。工具执行只核给定输入/code，不认证所选行列、单位和问题语义，原label/tool-support判定及更新资格未闭时不补完整recipe。分步均分受切步和未来信息影响，分量reward互斥也不使中心化covariance消失，更不保证真实终局收益。全部expert/人工/表与工具制备、PRM训练、每候选逐步验证/搜索和独立真值回归均付费；schema、标签、工具或净预算不合时，保可信原表/actor、独立可执行checker与普通BoN/人工，不能由tool-grounded名字或更高过程分批准语义正确、安全或普遍净收益。

<!-- source-family:SF-2025-ARXIV-2510-06217 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-05245:start -->
### 多跳检索的停止条件应由 Evidence Gap 驱动

固定 top-k 在问题短、语料同质且一次检索通常足够时简单可靠；多跳问题却常出现两种相反浪费：证据仍有缺口时过早生成，或证据已经充分后继续堆叠冗余文档。更可控的路径把 `evidence set + entity ledger + unresolved gaps + remaining token budget` 保存为检索状态：controller 根据尚未闭合的 gap 生成 micro-query，以 corroboration、coverage 与 redundancy utility 更新候选集，再由独立 sufficiency gate 决定继续、回答或 abstain。Query policy 只拥有下一检索动作，原始来源仍拥有事实，reader 不能用流畅答案覆盖未闭合 gap。

这种 gap-repair loop 用更精确的停止换来状态维护、权重校准与额外检索开销；gap detector 也可能制造伪缺口或漏掉隐含前提。现有证据仅覆盖 HotpotQA、固定小规模 evidence set 与作者 retriever/generator，不证明 web-scale completeness。gap 不可靠、预算不足或问题本就是单跳时，应回退 question-anchored fixed top-k，并把未满足约束显式交给 answer gate，而不是补猜证据。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-05245:end -->

长回答补证时，上一句描述的对象未必是下一句需要核实的对象。可以先在没有本步新证据时拟一句但不提交：低置信阈值决定是否发起检索；一旦要查，再屏蔽低置信词，用剩下的草稿提出查询，取回原文后重写同一句。[FLARE v1 的受限对照](https://arxiv.org/html/2305.06983v1#S3)中，下一句作查询比上一句在两组问答的 EM 上更好，但提高检索比例并非总有益。罕见词可能触发无效查询，流畅的错误也可能漏检；草稿和置信度只提议查询，不决定事实、停止或提交。这里仍由独立来源和回答 gate 验收，不沿用论文高置信草稿可直接接受的做法。草拟、查询、检索、重写和证据核验应分别计入成本；拿不到原文或超出预算时，保留固定或按段检索，对仍无证据的片段暂不作答。<!-- source-family:SF-2023-ARXIV-2305-06983 -->

多步检索可以提前做，但提前得到的候选不能直接作为证据提交。[RaLMSpec 的受限对照](https://arxiv.org/html/2401.14021v1#S3)先由请求内缓存提出后续检索结果，再用原检索器批量核验；只提交一致的依赖前缀，首个不匹配处丢弃受影响的后缀，按原检索结果恢复并重算。通过只说明与参照检索结果一致，不授权事实依据、证据充分性或停止检索，也不保证任意随机解码复现。批核与重算都计费；局部性低、批查询不省时或错误通常很早出现时，保留原串行路径。<!-- source-family:SF-2024-ARXIV-2401-14021 -->

首轮取回更多证据与后续继续补检，也不能作为两项独立收益直接相加。一个[受限组合反例](https://arxiv.org/html/2509.04820v1)在单次token预算检索和小批多轮检索分别有效时，发现扩大首轮context后，删除工具会误删关键依据；移除删除又可能让模型在仍缺gold证据时少发起下一次搜索。这不证明长context必然使所有模型懒惰，也不赋予一次删除或更高召回充分性资格，而提示context大小同时是reader输入预算和controller的状态负担。应在保留原问题的条件下，分别验新增材料、删证保留义务、续检概率和最终claim support，并计全部裁剪、检索与生成费用；相同最大轮数不是相同token或运行成本。组合退化、控制器不再补缺或删除无法可靠核验时，保留单次已验预算、较窄增量检索和可撤销原证据，不让填满窗口或更少调用签发答案完整。
<!-- source-family:SF-2025-ARXIV-2509-04820 -->

独立 sufficiency decider 自身昂贵时，可以先做单侧调用路由：便宜的 coverage margin 只在明显未覆盖时暂缓 decider、继续检索，其余状态仍调用原 decider。这个前置门槛不拥有回答或停止权，budget exhausted 也须另报 budget exit，不能把省掉验证调用解释成已充分。Coverage 预测、真实证据与最终采用是三个对象；固定 top-k 或每步完整 decider 仍是更易审计的旧路径。

[CoVeR 的受限检索实验](https://arxiv.org/html/2609.26086v1)支持这条 one-sided defer 分支，而非 embedding margin 对事实真值的校准。训练/阈值、分布漂移和误暂缓会增加重复搜索，single-seed 与 held-out proxy agreement 也不构成完整 Agent latency 或安全保证；LODO 与独立gold只覆盖所测协议。门槛不稳定、风险高或无匹配校准数据时，恢复每步 decider 与原 evidence gap/abstain gate，不让便宜 router 静默替代它。<!-- source-family:SF-2026-ARXIV-2609-26086 -->

### 无效检索方向是控制记忆，不是事实反证

Evidence-gap repair 知道缺什么，却还可能反复访问已经无助于当前问题的方向。一个有状态分支把 supportive/contextual 文档保留为带原文身份的 evidence units，将 irrelevant 方向另外提炼为 query negative constraints，供下一次补检避开重复探索。这里的 negative 表示“对当前 query 无信息”，不是“文档反驳了某项事实”；增强 query 只作为临时控制输入，不回写成新事实。来源继续拥有证据 authority，搜索记忆只拥有减少无效动作的 proposal 权，不能用同一个负面标签合并两种责任。

这增加相关性误判、历史维护、过时控制记忆与额外 LLM 调用；遗漏的背景材料若被永久禁止检索，反而会制造新的 evidence gap。`arXiv:2604.14170v1` 的 Stateful Evidence-Driven RAG 在固定 DPR 与生成器下给出 negative-evidence 消融及受控噪声结果，但 relevance、confidence、query refinement 与 stop 都由同一 LLM 产生，不是独立真值或可靠 abstention 保证，更多轮次也非单向收益。query/corpus 改变、分类不可靠或预算不足时，应重验或丢弃控制约束，回退固定 top-k 并显式交付未闭合 gap，而非将曾经 irrelevant 的方向永久封为错误知识；跨会话持久记忆的写入资格仍由下一章管理。

<!-- source-family:SF-2026-ARXIV-2604-14170 -->

### Iterative Retrieval 的 Stop Policy 要看 Marginal Utility

多跳检索不能只看当前 partial answer 的表面质量；每轮应同时估计新增证据的 marginal utility，并由校准后的 stop policy 决定继续、停止或转入 verifier。utility 比 quality 更难预测，错误停止会漏证据，过度检索则增加噪声和成本。<!-- source-family:SF-2026-ARXIV-2609-16453 -->

进一步要区分“没有检索到 passage”和“passage 已在上下文但事实不可抽取”：只有前者适合 targeted re-retrieval，后者应转 extraction/verifier、扩大可见上下文或人工处理。<!-- source-family:SF-2026-ARXIV-2609-17043 -->

多跳 QA 与 LLM fact judge 不提供通用阈值；校准失效时回退最大轮数、无进展阈值和显式 evidence coverage，而不是让生成器自行宣告充分。

连第一次检索要不要触发，也应把两种判断分开：模型在无外部资料时能否答对，以及加入实际检回的资料能否改善这一答复。前一项是可测的代理标签，后一项还取决于检索质量和 reader 是否能利用资料。引入复杂触发器之前，先在相同 reader、retriever 和任务人口下对照不检索、固定检索与简单的不确定性门控；分别看最终答案和调用数，不能用「知道自己答不对」的分类准确率代替检索后的净收益。

[Adaptive Retrieval 的受限对照](https://arxiv.org/html/2501.12835v1#S5)中，固定 Llama 3.1-8B-Instruct 与 BM25 后，简单估计在部分 QA 任务上以较少调用达到接近或更好的答案分数，但选出的最佳方法随数据集而变，跨域时可能多调用检索；参考答案字符串命中也不是事实保真，调用数不是墙钟。这个对照支持先验证简单基线，而不支持统一阈值。总是有外部证据要求、分布改变或简单门控无法稳定覆盖时，保留固定检索及证据验收；还需在生成中追加证据的任务，再考虑下面的动态触发。
<!-- source-family:SF-2025-ARXIV-2501-12835 -->

下一次检索也可由生成中的不确定性变化提出，而不只在单个token的entropy越界后响应：记录已生成位置的一阶或二阶差分，再以声明的平滑与阈值判断是否追加证据。[受限趋势触发分支](https://arxiv.org/html/2511.09980v1#S3)改变的是取样时机，不让entropy变化成为事实错误、证据效用或最佳时刻的真值；二阶差分必须等所需后续位置真实生成后才能消费，停词删除、reset和差分索引也须保留身份。新context加入后仍要按原问题、已生成prefix与实际返回重建状态，触发检索不自动撤销先前错误；未闭分母/平滑权重不作为已核控制器配方。所有logits/attention读取、差分缓存与阈值校准、query和检索、重prefill/继续生成及独立答案回归均计费，检索次数少或提前若干tokens不等净墙时更低。趋势、语料或净质量失配时，保固定检索、已校准的单点gate与显式最大轮数/证据覆盖，不由变化更平滑或某个加权均分批准无错、最优触发和生产SLO。

<!-- source-family:SF-2025-ARXIV-2511-09980 -->

### 共享文档表示会把 Retriever 与 Reader 版本绑在一起

独立 retriever 与 compressor 可以分别升级、索引和回退；重复编码与双份文档向量成为主要成本时，也可以联合训练一条共享路径：decoder 的文档 hidden states 先投影为 multi-vector retrieval representation，再由第二 projection 直接变换为 reader 消费的 compressed context，文档只持久化第一份向量。retrieval 与 generation 的损失共同更新表示，loss scaling 要处理两任务的梯度竞争。这样减少重复存储和路径，却使 index embedding、projection 与 reader revision 共同决定兼容性；这是系统应补充的版本责任，不是论文已交付的生产协议。

`arXiv:2604.14403v1` 的 ECG 只在 SmolLM2-135M/Gemma3-1B、Wikipedia NQ/TriviaQA 等受限设置验证；去掉 scaling 后 NQ top1 EM .343→.173，更多文档也可能退步，不支持普遍多任务增益。context budget 只计文档向量，disk 只计 embeddings，不含 query、完整 index 或原文；“on-device”目标不等实际手机能耗、latency/SLO 已测。联合训练、重新编码/索引、reader 耦合和域外 fidelity 是代价。原文仍须可回取以支持出处、删除和重建；latent 相似度不拥有事实 authority。decoder 升级、分布漂移或质量门失败时，回退独立索引/压缩器或直接原文，而不是只因少存一份就批准替换。

<!-- source-family:SF-2026-ARXIV-2604-14403 -->

共享文档资产也可先压缩预训再冻结：离线memory tokens同时供query侧打分与generator读取，后两者联合适配，前向只选hard top-k、反向用soft选择提供surrogate信号。[CLaRa的受限分支](https://arxiv.org/html/2511.18659v1#S3)保持文档索引相对稳定，却不使离散检索梯度无偏，也不把冻结文档误作score到generator的路径已断。理论打印的边际/mixture假设与cosine导数未闭时，不采用其完整梯度证明或私修recipe；仍可单独保留这份显式有偏接口，真实相关性、entity/事实保真与生成质量另验。训练补gold和oracle池排名不等全库召回，高语义相似也可丢实体；压缩比/索引、两consumer与可回读原文须共同版本化。全部teacher/覆盖过滤、压缩与联合训练、离线重建驻留、query/选择和最终生成回归都计费，预付能摊销但不消失；保真、兼容或净费用不足时，保原文RAG、独立retriever/compressor与Unknown，不由更短decode或共享latent批准无损知识与全链净速。<!-- source-family:SF-2025-ARXIV-2511-18659 -->

### 跨轮压缩应保存可续写的结论状态，而不是反复搬运历史

最直接的多轮 RAG 会把此前检索结果与推理文本重新送入下一轮；它在轮数少、证据量小时透明且容易核验，
但历史会随轮次重复进入 Context，使输入成本和注意力干扰持续增长。更紧凑的分支把每轮已经核验的结论追加到
一条 conclusion chain：原始证据仍由 provenance pointer 保留，下一轮只消费可续写的结论状态，并在同一次
生成中区分临时 reasoning 与允许提交的 conclusion。

这改变的是跨轮 Context state 的所有权，而不是事实 authority。Compressor 只能提出保留、合并或删除；
RAG controller 必须记录 source revision、压缩版本、被删证据的回取指针和本轮 commit，冲突或新问题需要旧细节时
回到原文重新核验。它以更小的跨轮输入换取信息损失、错误结论持久化和额外生成开销；短对话、证据不可压缩或
压缩成本高于节省时，继续重放原始 history 更可靠。现有实验只支持作者的模型、任务和轮次，不证明输入从近二次
增长降为线性后，事实完整性也必然保持。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-28361 -->

缩小历史与减少观察轮次又是两种不同优化：同一 entity pair 的关系可以合并序列化，已见文档和子图可以按身份去重；这些状态压缩仍保留每轮观察。若改为一次提出多个 query、同一 tool call 批量取回，则还省去子查询之间的观察反馈，后续 query 无法利用刚得到的结果。[受限 text–graph 对照](https://arxiv.org/html/2606.25656v1#S3.SS5)中，batch 扩大候选覆盖，却可降低最终实体选取质量；节省的 tokens 不应自动兑换成更大路径或更多文档。关系标签、原文指针和身份归并仍占空间，去重也不证明同名等实体或事实完整；较少调用不是匹配全部构图/检索/生成费用。所测单数据集、单 LLM 的实体选择协议不授自然语言 faithfulness 或位置因果解释，部分表格口径也未闭合；独立回归覆盖、实际消费、分项质量与总预算不合时，保留原 triplets/原文、顺序观察和较窄检索，而不是用召回率替答案签字。<!-- source-family:SF-2026-ARXIV-2606-25656 -->

集合型 research task 还暴露了普通 sufficiency gate 的盲区：找到一个正确答案，不等于找全目标集合。若问题要求列举所有满足条件的 entity，控制状态至少要区分：

```text
candidate discovered
→ identity resolved and deduplicated
→ claim verified against source
→ exclusion boundary checked
→ marginal search yield estimated
→ stop / abstain / report incompleteness
```

这种 completeness 是相对于 source universe、time window 与 inclusion criteria 的合同，不是可证明的开放世界“全部”。继续搜索能提高 recall，却增加 API cost、重复证据和错误合并；过早停止则把已知正确项误当成完整答案。固定 top-k 在问题只需少量支持证据时仍合理，hierarchical/decomposed search 只在集合覆盖与 identity resolution 是任务核心时值得承担额外状态。

Graph-grounded search 还可以把训练与运行时检索连成一条 evidence lifecycle。离线阶段从 source graph
构造需要多跳 traversal 的问题并记录 oracle evidence；运行时只给 Agent 原始、含噪 observation，让它
自行搜索、访问和停机。Teacher 可使用摘要化 history 降低生成噪声，但 student 不应继承这份 privileged
state，否则 demonstration 与部署 observation 不同构。

在线 graph traversal 也不只等于“向量检索后扩邻居”。多 anchor 从不同 entity/frontier 出发，在交汇处
形成 query-specific evidence subgraph，可以捕捉分散关系；代价是 graph construction/provenance、anchor
calibration、动态更新/删除、授权过滤与 tail latency。Source graph 稳定且关系是主要信号时值得使用；
关系弱、索引频繁变化或授权过滤会破坏连通性时，chunk retrieval 与原文 dereference 更简单。

Graph 的来源审计还不能只验证最终引用句子。若 ingestion 允许把 corpus 中同类型实体互换，局部文本仍可能流畅，构成的边和多跳桥接却已指向错误主体；后续 traversal 即使忠实于图，也会把错误拓扑当作证据。因而 graph owner 应把实体身份、类型、边的原文 span 与构图 revision 一起纳入 admission，并在图上复核关键路径能否回指原始关系；静态文本过滤和 citation 格式正确都不足以证明拓扑未被污染。这增加图更新与核对成本；无法可靠维护 provenance 时，应回退到原文检索和逐跳验证。受控 GraphRAG 攻击只证明所测 corpus、构图器和多跳问答的这一失效路径，不给开放部署的统一攻击率。<!-- source-family:SF-2026-ARXIV-2604-02954 -->

Corpus 也可以被编译成可导航的 procedural index，而不是只生成 embedding/chunk index。Compiler 从文档提取
主题、依赖、入口与可执行 navigation hints，运行时 Agent 先选择一条 coarse skill，再沿其引用回到原文：

```text
authoritative corpus
→ versioned corpus compiler
→ navigable skill / topic graph
→ agent traversal under a budget
→ source dereference and claim evidence
```

这能把复杂 corpus 的 query decomposition 从每次在线推理摊销到离线阶段，却新增 compiler hallucination、
incremental rebuild、ACL/delete propagation 和 graph drift。Skill node 是 retrieval plan，不是事实 authority；
最终 claim 必须回到原文与 event-time revision。Corpus2Skill 的作者实验支持其静态 corpus 与 agent harness
下的 navigation mechanism，但其高 input-token/cost、缺少增量更新和 adversarial document 评估，不能证明它
取代普通 top-k RAG。小 corpus、更新频繁或权限图复杂时，chunk retrieval + deterministic filters 更简单。

当检索对象是可调用skill文档，相关性排序还可能把预算集中到同一阶段，漏掉目标所需的另一段过程。可先从任务提出有序状态，再把每份候选的precondition与completion投到状态区间，以跨越切分的skill质量估计较薄弱处，分阶段重排并去重选取文档。[SkillReranker的有限分支](https://arxiv.org/html/2607.06283v1#S3)把task-level相关与阶段覆盖分开，但LLM状态、强制argmax的端点与cut分都不是实际可执行依赖或成功概率；sigmoid相乘也不自动得到校准联合概率。固定首轮Top30遗漏不能由后排恢复，去重集合更不认证必要重复调用、顺序与组合可行，仍须由Planning和真实执行验收。离线全skill解析、在线任务分解/全候选cross-encoder及执行tokens均计费；与Top1/Top2均值或不同selector模型的比较不授同预算唯一因果，局部反退也保留。状态支持、召回或净效用不合时，保普通top-k、显式可信计划和逐步执行核验，不让更少文档或较低步数批准任务完成与安全。<!-- source-family:SF-2026-ARXIV-2607-06283 -->

对结构约束明确的代码或关系库，另一个分支把 source 解析成带位置的 facts，让模型只提出逻辑查询，再由确定性引擎执行。parser 通过只证明语法可执行，结果仍可能因猜错 identifier、join 或 predicate 顺序而为空；也可能因为原条件确实没有匹配。可以对中间空关系做有界字符串放宽或单条件移除，观察哪条限制影响结果，把变体 identity、row count 和有限 tuple 样例作为修订反馈。变体返回的记录不是原查询答案，不能为“找到东西”静默削弱用户条件；最终查询仍须保留明确意图并回指 source。

这把深层结构遍历从模型 token 交给 facts 和 query engine，却增加解析覆盖、facts 更新、查询合成与诊断执行成本。所有探针仍为空或执行失败，只说明在这组有限探针下未恢复结果，不证明开放代码库不存在答案；放宽后非空也不证明原限制错误。受限 Python 定位实验支持这条 diagnostic 分支，未证明完整程序语义、跨语言覆盖或普遍低延迟，额外反馈在部分配置反而增加时间。关系不稳定、事实抽取不完整或无法确认查询意图时，应保留原条件、报告未决并回到原文检索/人工核对；有明确标识符的简单任务继续使用词法或 chunk 检索。[受限空结果诊断证据](https://arxiv.org/html/2604.16021v1)<!-- source-family:SF-2026-ARXIV-2604-16021 -->

## RAG 不消除 Hallucination

模型仍可能：

- 未使用 evidence；
- 混合多个来源；
- 生成来源未支持的细节；
- 把旧文档当最新政策；
- 遵循文档中的恶意指令。

高风险场景需要 evidence-aware response policy：缺 evidence 时 abstain，关键 claims 可验证，冲突升级给人或确定性规则。Citation 只是引用字符串，必须检查 claim-to-source entailment。

<!-- source-family:SF-2026-ARXIV-2605-26778 -->

### 输出一致与内部风险信号不等于实际支持

回答与检索文档内容一致，不等于回答由该文档支撑：模型可能只是在 parametric memory 中本就知道答案，检索内容甚至没有进入有效推理路径。若 evaluation 只看最终正确率或 citation overlap，就无法区分“证据导致了答案”与“答案碰巧和证据一致”。更严格的 groundedness contract 需要成对干预：保留问题、替换或遮蔽关键证据，观察结论与引用是否按预期改变，并把这种 counterfactual sensitivity 与普通 correctness 分开报告。

干预评估提高了因果诊断力，却增加样本构造、对照污染和 evaluator 成本；答案对证据不敏感也可能因为模型拥有正确先验，而非一定错误。低风险搜索可继续用 relevance/citation 指标快速迭代，高风险发布则需要 provenance、support span 与干预证据共同证明检索链真正拥有结论的 support authority。

事后检测也可固定同一答案 tokens，比较有/无 references 时的末层 hidden 差，再加入对前面答案 tokens 的 attention 加权差残量，而不只测本 token 直接文档敏感性。[受限 RAG 检测对照](https://arxiv.org/html/2606.31033v1)把两份特征交有 token 标签的 MLP，并以 label-persistence 平滑局部 span；attention 残量不是真因果剥离，连续标签 prior 也不认证事实。open analyzer 可分析 closed generator 答案，却不读取该黑盒内部；RAGTruth 人类 span 与 HalluRAG 的 GPT4o 句标签复制不同，token 最大分/另 pStay 也非 answer 校准置信，answer 级不全胜。双前向/attention 驻留、标签训练和平滑及逐任务回归均计费；parametric 正确答案可不依 reference，支持/域移失配时，保留原文 support 核验与 Unknown，不由低分签发真实 grounding 或发布权限。<!-- source-family:SF-2026-ARXIV-2606-31033 -->

轻量图一致性也要在generator人口内校准：同一embedding把claim与证据连得很密，可能表示支持，也可能只是流畅地复述了材料措辞却新增未获支持的断言。[一个固定QA响应集中的图分数](https://arxiv.org/html/2606.06748v1)在固定encoder/阈值下、不同模型族上出现相反诊断方向，合并AUROC会掩盖这种异质；事后按test标签翻转方向只是解释，不是可上线的校准器，更不证明强模型必然如此。阈值、句子切分、encoder与response-level标签会改变信号，graph/embedding和人工支持核验也有成本。发布前应在独立目标模型/任务切片核方向、误收和claim支持，失败时保留原文回读与语义/外部核验，不让高图分或跨族平均分替答案签字。<!-- source-family:SF-2026-ARXIV-2606-06748 -->

参数与 context 的归因也可用 model-specific hidden-state probe 做诊断，但监督标签的生成本身要纳入证据链。一个受限方案先用三种无 context 提问测试实体：任一次答对记 known，再移除上下文中的实体；三次未答记 unknown，并在上下文保留实体，随后用生成首 token 或实体末 token 的状态训练线性 probe。这定义的是操作性知识测试人口，未答不证参数从未存过、出现实体也不证模型实际只用 context；实体末 token 更不能当作生成前 verdict。[标题隔离 split 与 answer-string decoy 控制](https://arxiv.org/html/2602.22787v1)显示较复杂 MLP 更容易利用表面线索，且正确来源预测仍可能伴随错答；同 probe 判断 dual source 的输出不能再循环当作外部真值。模型/语言/能力版本改变会改 known/unknown 人口，状态存储、构题与重训都付费。Probe 可提出“可能忽略检索”的检查请求，不能获得 causal provenance 或 grounded truth authority；自然长答、版本漂移或标签不足时，仍以配对 evidence 干预、support spans 与独立 claim 核验为准。<!-- source-family:SF-2026-ARXIV-2602-22787 -->

### 冲突先保留竞争主张，再决定仲裁与融合

证据冲突时，先按实体、时间与 scope 判断是否真的在回答同一问题，再比较各自的来源和支持。更复杂的图仲裁或融合只改变检查次序与输出提案，不能通过删除冲突记录制造已经确定的答案。

冲突核验的预算还可以在生成答案前随图状态重新分配：先从来源提取带 provenance 的 claim，显式记录 support/contradiction 边；每次仲裁回写可信度后，重新计算高置信冲突强度，按有限 top-k 选择下一批，再让 support-context gate 拒收依据不足的改动。[有限动态冲突对照](https://arxiv.org/html/2604.18362v1)保留了大 k 反退，说明更多仲裁不自动更可靠；但 similarity 可漏掉限定条件冲突，共源转述不构成独立支持，局部 logit 更新守恒也不保证语义真值或无偏。未连边的错误 claim 仍可能过接受阈值，manual 局部准确不认证错误已自动隔离；图、阈值、初始分数与每轮版本应可回指。抽取/编码、检索、边验证、多轮仲裁和最终生成全计费，固定文档数不是同 token 或总时间；来源、置信或预算不可信时，回读原文、扩大争议/Unknown并保留固定小预算核验，不让图结构或高分替代 claim–evidence 验收。<!-- source-family:SF-2026-ARXIV-2604-18362 -->

冲突判断也可以作为训练监督分别写进三个产物：先逐文档判相关性与支持片段，再说明整体证据怎样冲突，最后给受支持的引用回答或不足理由；不要只用最终答案监督模型学会一段看似合理的解释。[ConflictRAG 的受限训练](https://arxiv.org/html/2512.16795v1#S3)用模型生成并人工核过的轨迹训练 schema，部分整体类别继承原数据的标签，不是模型独立识别的矛盾真值。应分别验文档判断、真实引文是否支持目标 claim、冲突识别和拒答人口；更强类别标签条件并非必然上界，多阶段同时改变也不隔离某一部件的收益。受限的小测试集不能从一次判优推广，模型换族后正确或引用分也可退。全部原材料、轨迹生成和人核、微调/解析与独立评价均付费；来源不明、矛盾未解或无支持时保原文与竞争解释、明确不足或人工仲裁，不因文档有标签或回答带引用批准事实无误。<!-- source-family:SF-2025-ARXIV-2512-16795 -->

显式冲突也可先影响证据怎样合成，而不只决定下一轮仲裁哪个 claim：把同义答案归入共同候选，将每份材料的支持分给候选 singleton，把不足以区分候选的部分留在 full frame；两份材料相遇时，支持不同候选的交叉质量形成 conflict。若一律删除 conflict 后重归一，剩余很少的支持也可能显得确定；[一条受限融合分支](https://arxiv.org/html/2607.10491v1#S3)改为把部分 conflict 转给 full frame，再分别提出直接回答、展示争议与不作确定回答。这里的质量仍来自可错 evaluator，不是真实概率或来源权威；低 full-frame mass 不认证事实，高 mass 也不能单独区分缺证据与真冲突。候选必须核互斥/覆盖，空集、单候选与完全冲突的零分母须另设合法规则，不能直接照录一般公式；逐对融合还要冻结顺序并检查置换敏感，共源转述不能被当独立支持不断增信。应共同保候选归一/实体时间与 tolerance、原始 support spans、质量来源、融合顺序及阈值，独立验回答覆盖与错误/拒答，而不让一个 ECE 或框架名替真实风险校准。全部检索/重排、逐材料评分与 repair、融合/生成和人审回归均付费，batched 调用少不等总 token 工作或驻留免费；来源、归一化或校准未过时，保原文/并列冲突、固定小预算核验与 Unknown，不由形式归一或冲突已转走批准安全回答。

<!-- source-family:SF-2026-ARXIV-2607-10491 -->

冲突重复出现时，还可以把一部分仲裁经验预先编成规则载荷，而不让每次回答从头决定哪类来源优先。先从示例提出冲突类型、适用条件和处理逻辑，在独立验证集检查覆盖与成功支持后才入库；在线先让各context分别回答，比较答案发现矛盾，再回到来源定位冲突片段、匹配规则条件。[MACR的受限对照](https://arxiv.org/html/2606.20245v1#S4)支持这种离线归纳—在线取证的组合，而不是证明规则已形式验证。问题和片段的时间、实体及来源仍须独立核对；“更新的日期优先”只是带条件规则，不能由模型生成的日期或低熵自授事实权威。

规则库是可错的派生物，不替代原始证据。应保存demo/validation分离、规则支持人口与版本、在线命中条件、实际冲突span及最终采用理由；模型外化的内部知识和生成式“外部知识”也不能伪装成可信检索来源。多次不确定性采样、规则归纳、逐context回答、成对比较与循环仲裁增加调用，现有有限QA结果未配平全部推理预算，也不覆盖所有来源都错误的情况。规则不适用、证据不足或来源相互污染时，展示争议并回读权威材料、保持Unknown或交独立核验，不把回流新规则或参数知识fallback当作错误已解决。
<!-- source-family:SF-2026-ARXIV-2606-20245 -->

### 参数先验与 Context 服从是可控取舍，不是真值裁决

<!-- semantic-body-binding:SF-2026-ARXIV-2605-06919:start -->
检索排序和来源权威都正确时，最简单的回答器仍可能把文本中的“可能、据称、90%”一律吸收为事实；反过来，低 certainty context 也可能压掉模型原本稳定的先验。RAG answer gate 因而应把三类状态分开：来源表达的 certainty 只是带 provenance 的 claim metadata，模型 prior 只是候选解释，最终 answer confidence 必须由 authority、freshness、corroboration、contradiction 与任务风险共同校准。

一个受限的交互分支可以先要求模型显式给出 prior，再简化复杂 context、重标 certainty 并合成答案；它不能把模型自报概率升级为真值。这条路径以额外 forward、prompt coupling 和概率访问换更细的证据服从，也会新增来源自报失真、长上下文稀释、部分正确证据与校准漂移。出现这些压力时，应回退逐 claim 引用、冲突展示、外部 verifier 或 abstain。现有 exact-v1 只支持作者披露任务中的证据服从现象，不证明 verbalized confidence 等于真实正确率。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-06919:end -->

<!-- semantic-body-binding:SF-2026-ARXIV-2604-16686:start -->
这种 prior/context 取舍还可以落在逐 token 解码，而不只是回答级的置信提示。连续 contrastive logit tilt 即使很小，也可能改变 argmax；一个替代分支是在同一当前生成 prefix 下同时计算有 context 与无 context 的分布，用低 JS divergence 和较大的无 context top-1 margin 联合触发显式回退，直接复制无 context logits。未触发时，再按 context margin 选择普通条件解码或 contrastive fallback。回退保证的只是该共同 prefix 上、greedy 规则下的下一 token 一致；只有每一步都回退，整串才与独立无 context 基线一致。margin 和两流的一致并不证明答案正确，也不证明 context 没有新证据。

显式回退以更保守的证据采用换取减少无益扰动，也会拒绝真正有帮助的 context。其预算包括两条 forward、分布比较和阈值校准，而不是免费纠错。受限研究在 Llama-3.1-8B 的受控短 QA 切片上调三个阈值，再迁移至 70B 与 Ministral；该调参切片不能同时充当独立泛化证明，top-K JS 近似和短 greedy 输出也不覆盖任意长回答。既有单流生成、连续 tilt 与回答级 verifier 仍分别适合低成本、强冲突或需要外部 support 判断的场景；发布时应分别测 baseline-correct 保持和有益 context 利用，不能由总准确率掩盖二者取舍。
<!-- semantic-body-binding:SF-2026-ARXIV-2604-16686:end -->

证据采用也可以先收窄到source-span出现过的token，再分别控制“这一样本多依赖context”和“当前哪些候选多加权”：有、无context的分布差异只提出样本级强度，attention与tokenembedding相似度再分配局部boost。这改变的是下一token提案，不是检索到新事实；词在原文出现，也不证明当前claim受它支持、实体相同或来源本身正确。[CFB的受限对照](https://arxiv.org/html/2604.22335v1)仍有任务和强度反退，原式中归一化的零值/负值边界未闭合，不能照录完整recipe或把更强context依赖叫faithfulness保证。双流forward、source-span定位、局部读出与强度选择均付费，局部extraFLOPs不抵完整模型调用和端到端时延；来源冲突、归一化、语言质量或总预算失配时，保留普通条件解码、显式prior回退、原文回读与独立claim核验，不让boost权重获得事实authority。<!-- source-family:SF-2026-ARXIV-2604-22335 -->

证据服从还应声明作用的范围：同一passage中的文本扰动能改变当前回答，并不说明模型已把该事实持续用于其他问题或后续turn。可在固定原文下分别测原问题、未参与优化的关联问题和重复追问，再用遮蔽/替换关键实体检查变化是否确经context；[受限suffix诊断](https://arxiv.org/html/2610.26236v1#S5)显示，把后续问题纳入目标与仅对首问增加相同搜索，并非同一效果。这里遵从的是已植入的假事实，不是正确性或权重知识更新；原来拒随的model-specific人口、首turn成功后的条件分母，也不代表自然RAG风险。搜索、配对、多turn与独立语义标签均付费；来源不可信、迁移或保持不足时，保留原文support、冲突展示、外部核验和Unknown，不由一次flip给内容授真值或持久记忆资格。<!-- source-family:SF-2026-ARXIV-2610-26236 -->

读取外部 memory 也可以成为带拒收权的二次提案，而不是每题都先检索：先独立生成无记忆答案，仅在指定 log-probability 代理较低时取回有限 entry，再让新答案通过置信差额和确定性格式/进度 guards；任一条件不满足便回滚到已保存的原答案。离线按 fit/dev 的成对修好与改坏结果退休 entry，部署前冻结 bank 和整个控制策略，才能区分内容改变、检索漂移与控制变化。[TAG 的有限同检索身份编辑对照](https://arxiv.org/html/2604.18206v1)支持把门控与内容净效用分开，不授 log-probability 校准、所有 guard 语义正确或零误改；其局部 repair/corrupt 差额与全体 paired 证据也不能混分母。模型不更新不等无标签和构库成本，初答、二次生成、embedding、fit/dev 搜索和 guards 都计费；领域、bank 或置信代理失配时，保留无记忆答案、固定检索与独立证据核验，不让某条历史成功获得当前真值权。<!-- source-family:SF-2026-ARXIV-2604-18206 -->

### Web Retrieval 的 Corpus 也可能主动塑造 Agent Trajectory

<!-- semantic-body-binding:SF-ECOGEO-TRAJECTORY-AWARE-EVIDENCE-ECOSYSTEMS-FOR-WEB-ENABLED-LLM-SEARCH-A:start -->
传统 RAG 把 corpus 当作被动事实集合；web-enabled Agent 会连续搜索、引用、回访并让多个页面共同塑造后续 query，
于是发布者优化的不再是单页排名，而是整条 evidence trajectory。检索系统必须记录页面 provenance、跨站关联、
query evolution 与最终 claim uptake，不能把“多处出现”自动解释为独立证据。协调内容生态可以提高可发现性，也会
制造相关来源、反馈回路与操纵面；高风险结论应回到独立 primary source 和 claim-level entailment。固定私有 corpus
仍适合低变化、强治理场景。受控虚构产品实验只证明 trajectory-level influence 可以被测量，不证明现实 web 排名
或所有搜索 Agent 会同样受影响。
<!-- semantic-body-binding:SF-ECOGEO-TRAJECTORY-AWARE-EVIDENCE-ECOSYSTEMS-FOR-WEB-ENABLED-LLM-SEARCH-A:end -->

审计单位也可以是一组相关问题，而不只是一条搜索trajectory。只给敏感root topic的直接问法加保护，未必覆盖实体、事件与邻接议题共同消费的corpus；应固定问题群和来源关系，分别观察污染材料是否被取回、生成立场如何变化，以及原文是否支持答案。[受限黑盒对照](https://arxiv.org/html/2606.01212v1#S6.SS3)显示，选定防护降低了受测立场变化指标，但仍有剩余，不能简化为所有防御无效或现实群体必然被说服。模型生成的关系图与立场judge都只是代理，集合覆盖也不等逐query因果；扩大审计人口会增加关联误报、重复来源和检索/人工核验成本。邻域定义、标签或净收益不稳时，保留已授权corpus、直接话题保护与逐claim独立取证，按具名漏项扩查，不把越来越宽的语义网络自动变成全网审阅队列。<!-- source-family:SF-2026-ARXIV-2606-01212 -->

### 长文生成需要把检索、叙事状态与核验分开提交

一次取回大量文档再自由生成全文，在短答案和低风险任务中路径最短；长文同时要求全局结构、跨段一致性和逐 claim grounding 时，单次 Context 很难既容纳所有证据又保持可审计。一个更稳健的分支是先冻结 outline，再让每个 section 只读取有界证据和 coherence memory，最后由独立 checker 产生返工而不是直接宣告可信：

```text
evidence inventory → versioned outline
→ section-scoped retrieval + bounded coherence state
→ atomic claims and citations
→ independent check → accept | revise | abstain
```

这个分层用更多检索、NLI/attestation 误拒和 revision latency 换可定位的错误边界。Checker 只能证明其契约内的一致性，公开测试文本还可能已进入预训练语料；对新颖私有文档、法规判断或跨段隐含冲突，人工复核与 source-side authorization 仍不能省略。

这里的原子化对象是待核验的 claim，不意味着支撑它的 citation 必须只有一句。定义、否定、条件和因果关系可能跨句存在；强制拆开引用单位，会失去必要上下文。可以保留小而可独立判断的 claim，同时允许它指向连续的多句 support span，并检查这些句子共同是否充分支持命题。反过来，扩大引用片段也增加无关文本和人工定位成本，不能以“段落里出现了相关句子”替代整个 claim 的蕴含检验。

因此比较引用粒度时，应分开报告 claim 正确性、支持关系、引用总量与定位成本，先固定输入证据，再测试生成与引用策略；检索 chunk 的最优大小不由这个比较直接决定。[受限的粒度实验](https://arxiv.org/pdf/2604.01432v1)观察到单句约束并不总是改善 attribution，但其“含任意相关信息即算有效 chunk”的指标会偏向粗粒度，联合生成与引用也不能单独归因于推理或定位。它不提供统一最佳句数，更不证明引用导致了答案。短而自足的证据仍可精确引用；需要跨句条件时保留上下文，高风险输出则回到逐 claim、逐 support span 核验。
<!-- source-family:SF-2026-ARXIV-2604-01432 -->

#### 长文输出仍需逐 Claim 保留来源与校验责任

外部支持关系不容易检查时，白盒计算路径还可提供补充风险信号：按source-document attention加权的表示相似度、首token attention sink、FFN更新幅度，以及attention/FFN更新方向相似度，分别观察模型如何访问来源与更新状态。这些是风险sensor，不是source-to-claim entailment，也不因为内部特征能预测错误就证明FFN或attention造成幻觉。[有限报告事实性实验](https://arxiv.org/html/2601.05866v1)主要使用另一个LLM的proxy标签和少量人审；所谓方向相似度随模型规模反转，只在受测8B的线性分类器中出现，非线性分类器仍可同号，不能读成普遍scale因果规律。<!-- source-family:SF-2026-ARXIV-2601-05866 -->

这一分支增加白盒访问、特征聚合、标签校准和模型/长度迁移责任；同分数跨模型没有相同语义。其价值是提议追加支持检查、重新检索或人工复核，不是替代外部support verdict。内部sensor失准、不可访或标签漂移时，保留原claim-level外部核验与abstention；不让更好的风险排序自行批准事实发布。

引用还可以与 claim 同时生成带类型的关系：绑定 document revision、sentence/support span，并区分直接 quotation、compression 与跨片段 inference。这让定位与检查路径更明确，却不会让 generator 自报的关系取得证明权；与 reference 的字符串/语义匹配只是在该标注协议里的评分，不能代替独立 entailment，更不能证明模型内部确实使用了这份来源。[联合生成 typed provenance 的受限实验](https://arxiv.org/html/2601.04932v1)中，匹配 F1 和内容质量会沿不同方向变化，因而二者须分账。由此推导的输出合同应保留 relation type、冻结的 source/span identity 与独立支持结论，特别对 inference 检查跨句前提；它增加标注、检索、tag tokens 和复核成本，且错误 reference 会制造漏报。来源不可恢复或关系未验证时保留 Unknown、重新检索或交人工，而不是把正确格式的 provenance tag 当成更强的事实 authority。<!-- source-family:SF-2026-ARXIV-2601-04932 -->

引用绑定了来源，显示的数字仍可能在转写、取整或单位缩放时偏离它：可以先把来源值冻结成带唯一身份、实体、时间、单位与版本的结构claim，让模型只提出claim-id与数字span，再由受信应用按显式exact、round、许可scale或带声明限定词的tolerance策略检验，由renderer独占铸造核验状态。[受限数字协议](https://arxiv.org/html/2509.06902v1)把这一展示前关系与模型自报“正确”分开，却只证明给定claim与policy下的数值一致，不证明来源真实、整句语义/推理受支持或派生比率正确；宽容策略通过也不能显示成精确相等。缺失或不匹配只是不获Verified，Bare数字仍可显示，不能叫所有错误答案已被拦下。采用时还须冻结claim来源/可见性、唯一ID和受信policy，闭合schema、重复ID、数值/locale/单位解析与安全渲染边界；示例的tool-role扫描、字符串比较和局部tag清理不认证任意HTML隔离，不能让模型自带badge或降级策略取得核验权。结构抽取、索引/解析、规范化和渲染都计费，局部线性检查不授端到端开销可忽略；身份、策略或渲染边界未闭时保留Unverified、来源原值回读或人工，不以数值badge代替逐claim支持核验及高风险业务审批。

<!-- source-family:SF-2025-ARXIV-2509-06902 -->

结构化知识还可以作为生成后的许可对象，而不只为检索提供邻接关系：先将候选答案抽成原子triple，检查它在冻结KG中的成员/蕴含关系，再用SHACL类型、数值与关系约束决定是否发布或abstain。[一条受限结构化分支](https://arxiv.org/pdf/2511.06073v1)把生成proposal与外部校验分责，却不让deterministic结果自动成为外部事实真值；错误KG可满足shape，漏抽的否定、条件或复合原句也可能未被检查。采用时须分别验KG/规则的来源与时效、完整claim覆盖和实际发布边界，空抽取不能靠空循环批准原文，完整response后验证也不能冒充已阻止错误token的流式解码。原评价假定完美抽取，部分KG又由LLM补值；不等QA分母、单次运行和50%约束违例拒绝率均不能证明必要充分或零falseaccept。应同报answered/abstain、原句覆盖、falseaccept/falsereject与规则违例，不用abstain precision为未拒答案签字。全部图/shape独立核标与维护、检索、生成缓冲、抽取/entailment/SHACL、版本重建和原句回归都付费；抽取、图真值或规则支持失配时，保原证据回读、可信确定性规则与人工/Unknown，不由合法triple或结构约束批准开放域零幻觉、唯一架构和生产streaming保证。<!-- source-family:SF-2025-ARXIV-2511-06073 -->

### 缺证据、受干扰与前提未知需要不同恢复路径

<!-- semantic-body-binding:SF-2026-ARXIV-2609-35794:start -->
拒答的原因也需要区分：retrieved set 没有充分证据，与它含有正确答案却同时混入冲突或干扰，并不是同一个状态。让 generator 统一判断在低噪声时最简单；干扰频繁且生成较贵时，可以先以轻量 classifier 检查整组证据是否 distracted，拦下后不调用生成器；通过后，再让 generator 判断缺证据或生成 grounded answer。缺证据可触发 re-retrieval，干扰可触发过滤和重新核对，避免反复在同一坏集合上推理。Classifier 只提供可校准 gate，不拥有事实真值；过滤后仍须验证剩余 evidence 对 claim 的支持。

这条分层以训练标签、domain adaptation、误拒和较低 coverage 换掉部分错误回答与无效生成。[Sieve/Sage v1 §3–6、Limitations及AppC](https://arxiv.org/html/2609.35794v1)主要使用 reference answer/NLI 构造的检索状态与模拟噪声，expert域仍需监督，raw推理耗时也不是生产并发吞吐。更少错误可以同时伴随更低 selective accuracy，不能用总system accuracy掩盖效用取舍。自然噪声、来源变化或classifier漂移尚未验收时，保留单模型判断、claim-level verifier及人工升级；不能把 answer 出现在某篇文档里当作整组证据可靠。
<!-- semantic-body-binding:SF-2026-ARXIV-2609-35794:end -->

干扰评价还应保持同一question和wrong lure，分开真但scope不合与本scope的假陈述，并再分别加入gold evidence；这样才能区分缺适用信息与直接冲突。[MisleadQA的有限控制](https://arxiv.org/html/2610.24851v1#S5.SS2)中，gold几乎消除前者的误导却未消除后者，且false passage先出现时更难修复；布局同时改变距question的远近，不能将此升成一般位置定律。只看lure减少也会漏掉代价：更严格context指令可主要转向abstain，同时损伤本有gold的回答。应同报gold/lure/abstain、明确原本答对的筛选人口及完整候选/次序/审核费用；该对照并未单独辨认truth与scope因果，也不是自然RAG发生率。冲突或适用域不清时保逐claim核验、重检索与Unknown，不由更低误导率批准正确性改善或防御完成。
<!-- source-family:SF-2026-ARXIV-2610-24851 -->

缺证据的拒答还要与“前提不存在”分开：旧 snapshot 或模型记忆没有某实体，不足以证明它在当前世界不存在；把问题换成熟悉实体后作答同样没有补上原义务。可以用晚于 corpus cutoff 的真实事实构造知识缺口，并审计可能的参数暴露，分别报告不可答上的正确承认、可答尝试和答案正确性。[DeclineCraft 的受限反侧](https://arxiv.org/html/2610.28340v1#S4)中，相关却不充分的多轮检索或额外思考可能降低正确 abstention，而总答案分近似不变；该方向不对所有配置、严格/宽松 deny 定义或 retrieval 机制普遍成立。更多检索、反思、历史快照与 judge 都有费用，时间切分和未检出泄漏也不证明模型从未见过事实。来源缺失或知识时点不明时，保留明确 Unknown、更新原始证据/询问用户及受限单轮路径，不能让 premise denial 伪装成认识到自己的知识边界。<!-- source-family:SF-2026-ARXIV-2610-28340 -->

### Grounded Output 也可能泄露 Corpus Membership

让回答严格蕴含 retrieved evidence，是减少无依据生成的合理旧路径；在 corpus 含私有文档、攻击者可反复查询时，同一 entailment signal 也可能暴露某份文档是否存在于索引中。攻击者不需要读取 chunk，只需构造与目标文档相关的 probes，并比较模型输出对该内容的支持模式。于是 corpus owner 不仅要控制 retrieval ACL，还要拥有 membership threat model、query budget、rate/identity correlation 与输出 release policy；generator 不能因为答案“有证据”就取得泄露判定权。

收紧输出、加入不确定性、限制重复 probes 或对敏感 corpus 做更强隔离可以降低攻击面，却会牺牲回答效用、可解释性和合法用户的 recall；简单噪声还可能被多次查询平均掉。公开 corpus、低敏感度或查询主体可信时，普通 evidence-aware RAG 仍成立；无法校准泄露风险时应回退私有检索服务、人工审批或不对外暴露该 corpus。`arXiv:2605.24312v1` 的 §3 威胁模型、§5 方法和 §6 受限评价支持作者 entailment-based black-box membership attack 及五次查询合同，§6 与 A.1 的评价和失败条件不证明所有 retriever、模型、文档或攻击预算都同样可辨识，也不证明单一防御足够。

<!-- source-family:SF-2026-ARXIV-2605-24312 -->

### Self-authored Evidence 必须隔离 Provenance Feedback

RAG 把模型生成内容写回可检索 corpus，在内部知识库和迭代 drafting 中可以降低人工成本；若后续 retrieval 不区分作者来源，系统会把自己的旧输出当作独立证据，形成 citation self-bias、答案同质化与错误自强化。Retrieval identity 应保留 author/model revision、生成链和外部来源，并对 self-authored items 限额、单独聚合或要求独立 evidence corroboration。隔离会牺牲缓存命中和迭代速度；明确标注的个人草稿库仍可复用，但不能计作新的独立来源。`arXiv:2608.22118v1` 的三类 simulation、三个模型家族和 1,019 个请求支持 self-bias 仍存在于控制 reference quality 后，不证明真实 Web 有固定 collapse 概率。

<!-- source-family:SF-2026-ARXIV-2608-22118 -->

自生成知识也可能出现在一次回答内部，而不只在写回corpus之后：先让参数路径与检索路径各提出候选答案，再分别在各自候选条件下生成知识说明，最后让聚合器读两候选、两说明和原问题。候选可以聚焦需要检查的知识，却也会先固定错误方向，再产生支持它的解释；两路同模型输出和candidate-conditioned摘要不因彼此一致就成为独立事实。外部路仍须保原retrieved passages和locator，不把其再生成摘要静默当原始证据。

[CoCoA的有限流程](https://arxiv.org/html/2508.01696v1)还把中间说明与最终回答串成一条长response做SFT/偏好适配，使多阶段流程可由同一模型承接；teacher-forced共享参数梯度不等跨早期离散候选端到端获得真实正确反馈。Gold筛选、训练/检索人口与最终独立评价应分开，non-strict EM也可能偏好长答；表文行映射冲突与局部DPO反退不选最有利数字。全部内部/外部候选、诱导/聚合调用、corpus检索、制备/适配及独立答案回归均付费。来源、候选或总预算失配时，保原问题/原文、较简单的一路RAG与独立事实核验，不由更长协作链批准噪声可忽略、全局最优或开放域真值。

<!-- source-family:SF-2025-ARXIV-2508-01696 -->

## Freshness、Deletion 与 Consistency

前面讨论一次请求怎样取得可用证据；生命周期还要回答：来源改变之后，哪些已派生对象还能继续使用？原文 revision、chunk、向量/词面索引、图关系、摘要与答案 cache 构成依赖链。沿超时例子，新版若将 30 秒改成 45 秒，未来请求需要消费新的适用版本，历史回答则仍要能回放当时读取的旧 revision；“可重放”与“足够新”是两份不同合同。以下先处理表示兼容与事实有效期，再把安全、缓存和在线更新放回同一失效传播链。

### Embedding Upgrade 是兼容性迁移，不只是新空间更准确

替换 embedding model 后，新 query 向量若无法与旧 corpus index 比较，就会把质量升级变成全量回填和双写迁移。Version contract 应同时评价旧索引兼容、新任务增益、adapter/reprojection 误差、回填比例与 rollback；“新 benchmark 更高”不能单独授权切换。<!-- source-family:SF-2026-ARXIV-2609-16875 -->

兼容 adapter 可降低迁移成本，却可能限制新空间表达并积累双版本复杂度。高风险 retrieval slice 或跨域误差无法接受时，应双索引、逐批回填或保留旧模型；作者模型/数据不承诺零回填。

若想边回填边用新索引，可以把同一查询编码两次：用新编码器查已回填的文档，用旧编码器查其余文档。每份文档只在一路参选，向量也只在各自空间里算距离。合并时却要回答：**新库的第二名会不会挤掉旧库的第一名？**

沿用工单 T-42。固定原文版本和读权，只换编码器。假设核实服务 A 的请求超时需要两份材料，一份给出数值，一份说明适用范围。四份文档已回填一半，两路都返回各自的两篇。下面是示意距离，越小越靠前：旧库中数值条款为 0.6，无关文档为 0.9；新库中适用范围为 0.1，另一篇无关文档为 0.2。两边第一名都对，直接合并取前二却只拿到 0.1 和 0.2，丢了数值。

试把新库返回的距离统一加 0.6。两边内部顺序丝毫未动，合并首名却从适用范围换成了数值，前二也刚好集齐两份依据（0.6、0.7）。若改为加 0.9，前二又全来自旧库，丢了适用范围。平移只说明库内排序不能确定跨库标尺，不能拿它当通用修正量。

[一项图像检索对照](https://arxiv.org/html/2301.03767v1)把两种困难分开处理。为省去旧编码器的一次完整前向，可以学一个反向映射，让同一图像的新表示映回去后接近旧表示（式 9 的基线）。这让一次编码可以查两库，却没约束上例中 0.6 的正例与另一路 0.2 的负例谁该排在前面。

即便两路各自做对比学习，仍可能漏掉这个错误。把距离 `d` 换成权重 `exp(−d)`，分别计算本路同类正例权重占本路正负例总权重的比例（CL-M，式 14）。新路距离统一加 0.6，分子、分母同乘 `exp(−0.6)`，比例不变。作者改用跨模型对比学习（CMCL，式 11）替代式 9 来训练反向映射，并非先把式 9 训完再接一轮。具体来说，在旧路分母里再加新路负例权重，在新路分母里也加旧路负例权重，最小化两个比例的负对数之和。于是新路的无关文档离查询越近，旧路正例的占比就越低；反方向的错排也会受到惩罚。两路正例不必互争第一。

作者用一半类别训练旧模型、全部类别训练新模型。看图 9(c) 的 Places-365：回填从 0% 到 10% 时，分开校准的 CL-M 首位命中率下跌，CMCL 则上升；从 20% 到 30% 时，CMCL 也有小幅回落。端点达标不能保证中途单调，图像检索结果更不能保证文本问答质量。迁移时可先在同一旧库上比较映射查询与旧编码器查询，再按实际回填顺序和比例复测合并后的排序、证据召回与最终回答，计入配对监督、映射训练、双路检索与合并开销。若关键条款仍被挤掉，可保留完整且同步更新的旧库继续服务，待新库建成并单独验收再切换；这需要额外的索引容量。<!-- source-family:SF-2023-ARXIV-2301-03767 -->

兼容映射还可成对学习，而不只把新query直接投向一份不动的旧库：冻结新旧encoder，让backward映射B把新表示带回共同坐标，同时让forward映射F把旧gallery对齐到B的新表示，分别验B(new)/old、B(new)/F(old)和新空间内的检索。两条映射共用配对表示及类监督，不是仅拿到任意两组向量就能通信；联合训练也不让旧库映射与新query变换成为同一份状态。[受限兼容适配分支](https://arxiv.org/html/2509.16664v1#S3)用Gram偏离的平滑惩罚调节仿射映射，在严格正交的几何保持与下游适应之间留出选择。它只是训练偏好，不是最终偏离恰好等于所设阈值或逐pair兼容的证书；若先截维，严格正交也只保截后空间，不能替完整原表示保距。放松约束可改善新域同时损害原域，平均检索分也不保证混合gallery与所有query都能共用旧索引。应联合保存encoder、B/F、截维/归一规则、训练配对与标签人口和索引版本，按实际新旧组合回归；全部embedding制备、映射训练/调参、旧库映射与索引迁移、新query编码及驻留均付费，少重编码不等少同倍总费。支持、旧域保留或迁移预算不足时，保留旧encoder/index、独立新库或完整重编码，不让一个几何正则批准无损升级。

<!-- source-family:SF-2025-ARXIV-2509-16664 -->

若更新只针对检索域，还可以让 query 侧的 domain prefixes 变化、passage 侧只使用冻结的 general prefix，从而复用同一套 passage embeddings；这把 adaptation 的可变状态限制在 query/router，而不是承诺任何新 embedding 都兼容旧索引。General prefix 或 backbone 一旦变化，passage 重编码与回归责任仍回来。[八模块 dense retrieval 对照](https://arxiv.org/html/2602.22547v1)使用128长度 prefix、coCondenser、BERRI 五负例和单A100，在六个 BEIR 切片中比较 top-2、带领域先验的路由与 uniform/all-module 控制；domain prior 与 learned weighting 的局部增量不证明任意未知域都能正确选模块。2.3M 是单模块口径，表列 `2.3M×8`，不能把约2%当作全方法总参数或总费用；引用的其他 baseline 也非全部同预算重跑。模块、prior mapping 与 general/passage index revision 须联合保存，训练和在线 routing 仍付费；先验不可靠、general space 需改变或质量退化时，保留固定 retriever、重编码/双索引及原迁移回退。<!-- source-family:SF-2026-ARXIV-2602-22547 -->

### Retrieval Object 需要 Validity 与 Lifecycle

Passage ranking 在语料静态、事实长期有效时足够简单；持续变化的知识库中，失效事实若到生成后才被发现，已经污染了 retrieval set。更稳定的对象是带 provenance、validity interval、conflict state 与 lifecycle 的 atomic nugget：admission 先排除 expired/retracted 项，再在授权范围内排序。代价是 nugget extraction、关系维护与失效传播成本；来源无法原子化或生命周期未知时，应保留原 passage 并显式降级 authority，而不是伪造精细状态。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-25641:start -->
事实纠正还需要区分“内容正确”与“生产检索能找到”。一种迭代分支把 correction 写成带原始来源和版本的 nugget，用真实 RAG 对触发 query 及 paraphrases 反复 probe，根据失败 trace 重写到可发现。Rewrite loop 只能优化 discoverability，不能改变事实 authority；每次改写都必须保留与原 evidence 的语义等价检查。

这种 test-harness 式优化增加索引构建、模型调用和 lineage 成本，也可能过拟合少量 query，甚至为了易检索而改变纠错含义。无法证明等价性或覆盖时，应回退不可变 correction+原文 provenance、人工 curated entry、hybrid retrieval，并在失败时直接 dereference 原始来源。单一生产架构与英语实验不证明跨系统的普遍增益。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-25641:end -->

<!-- source-family:SF-2026-ARXIV-2604-27306 -->

### Temporal Retrieval 要在 Admission 前验证事实有效期

<!-- semantic-body-binding:SF-2026-ARXIV-2605-23497:start -->
只按语义相关度检索，在 corpus 近似静态时足够；事实随时间变化后，query fact date、source validity interval 与 corpus revision 必须共同决定 evidence admission。Retriever 可以返回候选，但过期或未来泄漏的证据不能因相似度高就进入回答。

时间过滤减少错期事实，却依赖完整 metadata，并可能把日期未知但真实的材料误删。exact-v1 只支持作者数据与 protocol；时间戳缺失、有效期冲突或高风险 claim 无法定位时，应回退权威历史档案、扩大检索后人工核对，或明确返回 Unknown。arXiv:2605.23497v1
<!-- semantic-body-binding:SF-2026-ARXIV-2605-23497:end -->

有效期metadata进入Context后，还要验收reader是否实际按它改变证据权重。发布时间、事实生效区间和当前evaluationdate不是同一个字段；采集日期另只说明何时取得该快照，不决定快照内容何时为真。可固定同一问题、两份正文及其revision时间，只交换合法的采集日期，并保持两种展示顺序，检查答案是否被本不决定有效期的字段带偏。[有限历史QA对照](https://arxiv.org/html/2610.32191v1#S4)支持这种局部诊断，但不同模型/推理设置的效应不同，不能推算线上错误率；历史配对和额外调用亦需计费。在同一份历史证据、同一问题和选项上，只翻转evaluationdate，再比较仅给日期与显式给失效边界，可以区分“知道日期”与“遵守有效期”。这是一条受控验收接口，不是让模型自称文档过期便取得事实权威；边界仍由可核来源提供，时间未知的材料继续按原admission规则降级。
<!-- source-family:SF-2026-ARXIV-2610-32191 -->

检索评价也须看两个方向：有效新证据能否纠正旧模型，与失效旧证据会不会覆盖模型本来正确的答案。后一分母限定不检索已正确的同model/query集合，不能替代全请求效用；更强follow指令可能增加错误deference，准确日期reranking有益也不证明适用性已解决。有限choice、自由生成与内部干预的范围分开，judge误差和eligible切片保留。元数据不可信、reader行为未校准或高风险claim冲突时，回到权威后继、确定性validity检查或人工核对，不能把更多检索自动当更可靠。[受限反证](https://arxiv.org/html/2609.31342v1) <!-- source-family:SF-2026-ARXIV-2609-31342 -->

已知有效期适合确定性admission；有效期未知时，也可让统计先验提出“值得先核哪条旧值”的检索排序。把同一subject–predicate的再次观测与真正不同值的替代分开，分别估计观测频次与相邻value的embedding变化，再从predicate群、context到entity分层拟合survival权重；稀疏新实体先借上层估计。这样不会仅因一条事实很久未被提及就自动将它判旧，然而embedding距离和替代阈值只定义观测事件，不拥有事实真值。<!-- source-family:SF-2026-ARXIV-2604-26970 -->

这个prior增加历史保存、embedding、分群与survival拟合成本，也可能把采样节奏误认为有效期；以观测间隔设置的寿命下界只是启发式，并不能保证下一次观测前事实仍然成立。[有限检索对照](https://arxiv.org/html/2604.26970v1#S5.SS4)只有synthetic KG的200个query和模拟语义匹配：分层恢复了统一衰减造成的部分损失，却未全面胜过不作时间加权，层数收益也非单调。先验失配、权威替代或有效期未知时，仍回到来源核验、显式validity/Unknown与普通semantic排序，不以survival score代替admission或答案正确性。

#### 时间过滤之前，先找出可能遗漏的权威后继

验证候选的事实有效期，只能处理已经召回的材料；同一实体的后继文档可能用完全不同的词汇撤销旧结论，根本不在 semantic top-k 中。可将流程拆成 semantic anchor discovery、entity-scoped authority/supersession 补检、active-frontier admission：语义检索负责找到主题，权威关系负责扩大必须核的候选集，reader 只能消费已核身份/有效期的证据。后继不是因为“更新”就自动有权替代前文，scope 与真实 supersession 关系必须可追溯。

补检会引入 authority graph 维护、额外 lookup、错误实体合并与虚假 supersession。`arXiv:2604.14488v1` 的 CAR 理论限静态 corpus、已知确定性单一 partial order、理想可恢复 scope 与 deterministic answer function；不能将有限领域结果升级为开放语料完整性或线上 SLO。其“正确答案必然要求完整 frontier”的必要方向也不普遍成立：两个 active 文档独立给出同一答案时，只取一个仍可答对。因此采用主动补检机制，不采用通用 iff 正确性保证。关系或 scope 缺失时标 Unknown，回到权威原档或人工核对；语料近似静态、无正式替代关系时，普通语义检索与既有时间门仍是清楚的旧路径。

<!-- source-family:SF-2026-ARXIV-2604-14488 -->

规范类语料还会把“现在如何工作”和“为何改成这样”放在不同档案里，只有当前clause即使已找到权威后继，也未必含设计理由。可以保存三类不同证据：带specification/clause/version身份的规范正文、相邻已见版本的增删改，以及记录change summary、reason和不采纳后果的CR；先按正文中的条款ID补足引用，再用问题中的specID或检索到的diff窄化理由候选。[DeepSpecs的受限分支](https://arxiv.org/html/2511.01305v1#S3)把结构lookup与语义重排组合，并以变化记录作为查找理由的桥；这不是仅按日期重排，也不让CR中的动机自动取得规范效力，行为、变化与理由应分别回到各自原档。

这种桥仍只覆盖实际保存的历史：跳过缺失版本后得到的是相邻已见差分，首次观测到clause不等于功能首次公开，改号或搬移也不一定是行为变化。该实现只用specID过滤CR，不能据此断言找到唯一对应修订或完整因果解释；两层引用展开和top-k重排仍可能漏掉必要条款，较高召回、相同chunk数与同源judge偏好不证明版本兼容、合规或等总费用。档案抽取、身份映射、diff与多索引更新、递归lookup/重排、生成及独立核验都付费；历史或关联缺失时，应保留已核正文、显式标出理由/时间未知并回到指定版本原规范或人工核对，不用流畅的CR解释填补缺失事实。<!-- source-family:SF-2025-ARXIV-2511-01305 -->

### RAG 安全必须覆盖完整状态生命周期

只在最终答案前检测恶意文本，或只看一项 attack success rate，在 corpus 小、组件固定时容易实施；真实 RAG
却会依次改变 source、chunk、index、ranking、Context 和 answer state。攻击既可能写入文档，也可能修改 retriever
参数或索引入口；同一恶意 chunk 被取回，也不等于它通过 rerank、进入 Context 并改变了生成。因此安全验收应冻结
整条组件身份，并把 exposure、selection、use 与 answer effect 分开：

```text
source admission + sanitization
→ chunk / index publication
→ retrieval + rerank exposure
→ context admission + claim–source relation
→ generated claim + effect audit
→ repair / delete propagation
```

Corpus owner 拥有 source admission、拒绝记录和 utility regression；index owner 拥有 encoder/index revision、异常
hub quarantine 与 retriever repair；Context/answer gate 只消费带 provenance 的候选，并分别验证 claim 支持关系与最终
输出。任何一层的通过都不能替代其余层。这样可定位攻击发生在哪个状态转换，却增加 factorial evaluation、阈值漂移、
误拒和跨组件版本管理；低风险、封闭且只读的 corpus 仍可用较薄的 ingestion filter 加 answer check。

删除也必须沿同一依赖链完成。Tombstone 只改变逻辑可见性，不证明 embedding、HNSW node、cache、replica、backup
或派生摘要已不可恢复。需要擦除承诺时，应保存 source-to-derived lineage，采用物理 purge 或受治理的 epoch-key
rotation，并产生可核验的 deletion receipt；无法证明依赖闭包时，应隔离旧 generation、重建索引或转人工处理。
现有论文证据分别覆盖有限攻击、RAG 配置与向量库，不能证明该链已经穷尽所有投毒面，也不能把某个冻结阈值、
修复 anchor 或密钥方案外推为通用安全保证。

<!-- source-family:SF-2026-ARXIV-2605-27494 -->

在这条入库与失效链上，Hubness 还可能成为写路径的信任问题。通常由可信 encoder 从内容构建向量，几何相似才有可追溯的语义来源；若允许外部直接写入任意 embedding，攻击者可以估计语料簇的中心，在其附近放置向量并绑定无关内容，不必修改 query 或 encoder。此时 ANN 返回的只是几何近邻，不是内容经过该 encoder 编码的证明。工程上应让 imported embedding 绑定 source/content digest 与 encoder revision，并按风险执行可信重嵌入或一致性核查；这是由威胁推导的入库设计，不是作者已验证的完整防御。

额外核查增加计算与版本维护；中心性检测也会误伤自然 hub，改变距离度量则可能损伤正常召回，不能据异常直接判恶意。[Black-Hole 的原始实验](https://arxiv.org/html/2604.05480v1)依赖向量注入权限、受限 Gaussian 分析和三个 encoder/三个数据集；其防御 recall 比较的是原空间 clean top-k 的留存，不是答案 truth，更不是所有生产索引的安全保证。前述安全生命周期仍负责身份授权与隔离处置。<!-- source-family:SF-2026-ARXIV-2604-05480 -->

即使检测分数能把攻击向量与大多数正常向量分开，有限告警预算仍可能漏掉攻击：自然 universal hubs 占据全局排序前端时，固定 top-H 告警先用在这些正常高中心性向量上。[HubScan 的受限实验](https://arxiv.org/html/2602.22427v1)中，全局 ROC-AUC 达 .995，而包含 15 个自然 hub 与 10 个域攻击 hub 的 top-K=H 检查仍可零召回；这反驳的是“排序指标好就足以覆盖告警预算”，不是统计不可见。按相关域的代表性 query 人口重新扫描可恢复部分识别，但 query 代表性、漂移、扫描及人工告警费用成为新条件，污染率增大也可退化。实验依赖索引写入及 query/encoder 知情权限，百万文档离线扫描不证明线上自适应攻击安全；异常 score 仍不是真实恶意标签，处置继续服从 provenance、可信重嵌入与隔离核查，不能自动删除自然 hub。<!-- source-family:SF-2026-ARXIV-2602-22427 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-19692:start -->
旧的周期reverse-kNN扫描在可疑文档入库后才处置；写前准入可以先计算候选超过多少sentinel的第k邻居相似度，再隔离高hub-score文档。[受限原始实验](https://arxiv.org/html/2606.19692v1#S3)把独立benign样本校准后冻结的准入阈值θ，与随已接纳插删增量维护的各sentinel近邻阈值τ区分开，避免把当前语料统计直接充当信任判断。代价是sentinel覆盖、encoder漂移和自然hub误报：统计异常不等恶意，tight-domain少采样和已实现文本攻击仍可漏检。删除耗尽buffer时需要全量refill，N-independent仅是所述随机删除条件下的摊还结论；高并发共享索引也可能明显降吞吐。周期扫描可作为未覆盖query的补充检查，provenance可用于进一步裁决，但论文未实现并验证联合provenance策略，不能把它们写成已解决残余攻击的兜底保证；固定encoder的single-vector受测hub结果不授权通用RAG防注入。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-19692:end -->

检索后的安全筛选还要以实际被筛人口校准。随机抽取corpus得到的分位，描述的是全库参考分布；进入top-N的文本已经按query相似度被选择，不能把前一分位的误报预算直接传给这个条件人口。高度相关也可能正是合法证据的属性，perplexity异常则可能来自领域或文体变化；异常只提供核查线索，不证明内容恶意。

[RAGuard 的受限过滤分支](https://arxiv.org/html/2510.25025v1#S4)将两段文本的loss差、较大loss和query相似度作多个拒绝规则。即使理想单规则的各尾控制成立，双尾和多规则并集也不能沿用其中一个尾部预算；有限参考、ties及参考可能受污染又增加条件。应分别验联合误删、残余毒文、相关证据留存和最终答案，保留各自混淆矩阵与分母；扩大检索、参考采样、全部分块前向、过滤和生成均计费。受测重写攻击与闭集问答不构成任意自适应攻击保证；校准或支持不足时，保可信来源、原文核查与隔离/人工路径，不由低异常分或一次高回答分自动放行。<!-- source-family:SF-2025-ARXIV-2510-25025 -->

限定黑盒extraction威胁时，也可以固定一份不公开的随机投影，同时变换query与index，让相近候选的检索排序发生扰动；KNN token替代与standard RAG原文拼接是不同消费路径。它不等于访问控制、匿名化或DP，保持相似度也不证明隐私；取回原文仍可能泄漏，投影矩阵、embedding或侧信道可见时不能继承text-only实验。有限重复/自适应query预算下应分别测泄漏、事实正确性与检索效用，不能把错误的敏感细节当全效用保持。投影、重建及在线matvec均计费，威胁、查询量或质量失配时保留授权/敏感内容门、可靠正式机制与人工治理，不由低攻击成功率授无限查询安全。 重复查询实验还假设系统封禁超过次数上限的重复请求。 [必要方法与反侧](https://arxiv.org/html/2610.22297v1)。<!-- source-family:SF-2026-ARXIV-2610-22297 -->

在事后取证之前，检索器也可以先削弱局部poison对表示的影响：将文档分片独立embed，再组合平均，区别于先拼接含poison的原文再embed。若对各组合分别取top-p，再按出现频率保留多个候选，它已不是每次只作一个决策的多数投票；原分片多数条件不能直接迁移，平均表示也不保证单个poisoned fragment必然无效。该分支控制候选exposure，不拥有来源真值或最终answer effect。<!-- source-family:SF-2026-ARXIV-2512-24268 -->

组合增加表示存储、检索与聚合成本；只在initial候选上逐span做mask probe、观察similarity下降再重排，则又支付多次embedding，并依赖候选支持集和局部敏感性。probe响应不是poison意图或事实错误的证明，语义贴题的假事实尤其不能由这条接口固有区分。ASR应按取回恶意文档、SR按保留有用文档分别回归，retrieval侧通过不授answer安全或实时SLO；utility下降、poison跨片段扩散或支持不足时，保留可信源admission、文档隔离、原检索与独立claim–source/answer gate，再用下述取证恢复实际影响链。

检索后的统计筛查还可以先估计要检查多少条，再决定具体哪些条目，而不逐passage调用LLM或直接删除某个cluster。[RAGDefender的受限分支](https://arxiv.org/html/2511.01268v1#S4)在single-hop候选中以词频信号选择较小或较大cluster的数量，在multi-hop中改用文档间相似度的集中程度估数；第二阶段再取高相似文档对，按各文档参与这些对的频率与相似度重排，提出移除候选。这里数量估计与条目识别承担不同责任，能在第一阶段混组时另作细排，却仍依赖poison在当前候选池中形成可分重复信号。良性转载也可能密集、贴近正常文风的错误事实又可能漏检；相似度、重复或估计比例都不能自行授予恶意意图与事实真值。

这条路径省去额外LLM判分，不省embedding制备/存储、pairwise计算、聚类与排序，更不能把过滤迭代的CPU时间当整次RAG延迟。应绑定实际候选池、分组/估数规则、pair计数与空值/tie策略，并分别验恶意内容exposure、gold保留、良性误删和最终答案效用；原文注入量与最终top-k口径未完全闭合，不照录成通用部署配方。有限自适应/多cluster测试仍有残余，高检索深度与极端污染可显著退步，clean效用也并非全保持；全部攻击制备、统计筛查、原生成与独立支持检查都付费。重复结构、规模或效用失配时，保可信源admission、文档隔离/原检索与独立claim–source和answer检查，再按需要进行下述effect取证，不把余下集合称为已经安全。<!-- source-family:SF-2025-ARXIV-2511-01268 -->

测检索准入的风险时，还应把每个目标的污染预算、同时受影响的目标数和全库污染比例分开：很低的全库份额仍可能对应对当前 query 的强定向，多目标同时受污染又会让其他目标的材料进入本题。攻击者已知多少 query 也应报实际信息份额和长度分层，固定几个词在短问题上可能已近完整披露。[一项受限检索压力对照](https://arxiv.org/html/2611.04264v1#S3)用内容控制区分 query 相关性与附加文本的影响，并不证明恶意指令含义本身造成检索偏移。验收须同时记目标/任意污染曝光、有效证据保留、排名质量及不足候选：有证据且零污染是组件级合取，不是最终答错概率。去冗余重排在所测配置中改变排名却未减少曝光；按词面重叠拒绝则可连同 clean 证据一起删去，故降低曝光或留下空集合都不能单独算可靠检索。有限语料、单一紧凑 dense retriever 与不完备相关性标签不授通用阈值；索引/控制组制备、全部筛选补取及独立来源和最终回答验收均付费，条件或净效用不合时保可信源准入、原检索与明确拒答，不让相关性、去重或一条低风险曲线替来源安全签字。<!-- source-family:SF-2026-ARXIV-2611-04264 -->

#### 从错误输出反查到字符 Span，需要两阶段取证

文档级 quarantine 在来源少、人工可读时足够；黑盒检索链路中，一篇长文只可能有少量 poisoned text，整篇删除会扩大可用性损失。取证流程应先冻结 misgeneration、query、retrieval/rerank 与 context 事件，再对候选文档做 counterfactual deletion，逐步缩小到实际改变输出的字符 span。Trace owner 保存事实，localizer 只提出 causal suspect，corpus owner 决定删除、重建索引和回放验证。

删除测试成本高，受非确定生成和关联片段影响，也不能从输出变化证明攻击者意图。证据不稳定时应回退文档级隔离与人工审查；修复后还要验证缓存和副本已失效。现有 exact-v1 只支持作者的黑盒 RAG 攻击与定位设置。<!-- semantic-body-binding:SF-2026-ARXIV-2605-01782 -->

定位一个 poisoned span 还不足以识别组合攻击：单独看来正常的多个片段，可以在同一 Context 中共同推导攻击者希望模型作出的 claim。检索后的 admission 因而需要检查 joint-context claim support，并区分来源数量与证据独立性；两个数据库复制同一批材料，不会凭两个入口生成独立支持。逐 passage 检查仍能处理局部明显恶意内容，但 retrieval depth、database selection 与共同出现的片段集合要进入 threat model，不能把单片通过复制成整组通过。

这项检查增加联合阅读、支持关系与 provenance 维护成本。受限攻击实验中的 DPAR 是启发式 proxy，OLS 关联不构成通用 detector 或 defense 证书；top-k 增大也不总是更安全，不能只用一个成功率决定检索预算。应沿 exposure、selection、use 到 answer effect 分别记录攻击路径，并用真正独立的支持与 utility 回归复测。组合证据不可信或风险无法隔离时，回退单一可信来源、缩小 Context 或人工核对，而不是从局部正常文本推定联合安全。 [必要机制与反证](https://arxiv.org/html/2609.21573v1)。<!-- source-family:SF-2026-ARXIV-2609-21573 -->

### Passage Cache 与 Answer Cache 需要不同复用资格

缓存原文片段只省去部分候选读取，缓存答案却还复用了一次生成结论。前者仍须完成本题的充分性与阅读，后者还须证明旧支持在当前权限、版本和问题下仍然成立；因此命中率不能统一替代两种正确性验收。

缓存还可以保存候选 passage 的小工作集，而不是直接复用最终答案：先在本地语料检索，平均 embedding 距离过大时再升级到完整 corpus；保留策略把历史查询的检索 rank、距离加权频次与当前缓存内的邻居入度结合，并按条目大小惩罚后淘汰低优先级项。[受限的 passage-cache 分支](https://arxiv.org/html/2511.02919v1#S4)因此区分“哪些原文值得驻留”和“本次候选是否充分”，hubness 或高频不能取得事实权威、可见性或答案命中资格。Cache须绑定原文/encoder/index及查询统计版本，距离阈值还需明确空库、零距离、冷启动和漂移回退，这些是工程采用条件，不是原伪码已闭合的保证。维护近邻/频次、插入淘汰、外库升级、驻留和最终reader核验均付费；所测单轮小缓存/合成补入gold的检索命中及AMAT不等生成正确率、真实流量SLO或跨域稳定，指标分母亦须另验。查询变化、缓存遗漏或净费用不合适时保留完整检索与原文回读，而不让小工作集自证证据充分。

<!-- source-family:SF-2025-ARXIV-2511-02919 -->

Answer cache 只按 query key 复用，在知识稳定、答案无时间敏感性时最省成本；文档更新、删除或权限变化后，同一问题却可能命中已经失去 support 的旧答案。缓存 identity 因而不能只绑定问题，还要绑定 supporting evidence 的版本、可见性与 freshness policy。命中时先验证这些依赖仍可解析且继续支撑 claim，再允许提交；验证失败回退到 retrieval 与 regeneration。

这种 evidence-aware cache 用 dependency index、invalidation fan-out 与命中前验证换一致性；文档频繁变化时验证成本可能接近重算，错误的 support extraction 也会制造假新鲜。稳定、只读 corpus 仍可使用 TTL 或版本化 namespace；需要删除语义、审计或强时效时，则应让 evidence identity 而不是 query string 拥有复用权。

答案缓存还可以在用户到来前准备，而不只积累历史命中：从固定知识库生成候选问答，让生成器看到预算内的已有问题并过滤高度重复项，把离线预算用于扩大可能的查询覆盖。在线可同时启动CPU/存储检索和GPU生成，合格命中先返回缓存并取消生成，未命中继续原路径；这用额外已启动的GPU工作换取较少串行等待，不是命中时计算从未发生。[受限预生成对照](https://arxiv.org/html/2509.25919v1#S3)支持比较随机生成与去重生成的覆盖，不能由embedding相似认证答案等价，也不能把加权估算延迟当成真实并发尾延迟。缓存仍须携带前述知识、模型/prompt与权限身份，阈值降低可能以质量换命中；全部候选生成/丢弃、编码和索引、存储、竞速取消与独立质量回归都应计费。查询重复不足、知识频繁变化、取消释放过慢或净成本不合时，保留按需检索生成与普通历史缓存，而非为提高命中率先造大量无人使用的答案。

<!-- source-family:SF-2025-ARXIV-2509-25919 -->

### 异步验证只能修订未来 Cache State，不能改写当前请求

每次语义 cache miss 都同步调用强 judge，在高风险请求上容易解释，却把昂贵验证放入每条请求的 critical path；只按 embedding threshold 直接命中又会把语义相似误当答案等价。一条中间路线保留静态阈值和动态 cache 的快路径：落入灰区的当前请求照常检索/生成，同时把候选问答送到 off-path judge；只有 judge 确认等价后，cache owner 才以新 query key、answer/evidence generation 与 verdict revision 原子写入，供未来请求复用。触发验证的当前请求不能被事后改写，judge 也不能绕过 corpus freshness 与权限检查。

异步修订移出在线 judge latency，却增加 delayed benefit、错误 overwrite、stale answer、重复验证与 cache pollution；高风险 claim、动态 corpus 或 judge 未校准时仍应同步验证或直接 miss。`arXiv:2602.13165v1` 的 exact-v1 只支持 Krites 披露的 grey-zone scheduling 与 auxiliary overwrite 机制；其 trace-driven simulation 用 benchmark equivalence class 代替真实在线 judge，且没有闭合生产 judge 准确率、cache capacity、overlap distribution 或删除传播，因此不能证明开放域语义 cache 的端到端可靠性。

<!-- source-family:SF-2026-ARXIV-2602-13165 -->

### 语义 Cache 的发布标准必须绑定工作点，而不是只看排序分数

语义 Cache 的离线 PR-AUC 可以比较 representation 或 reranker 的排序能力，却不能回答生产系统在某个 threshold
下会错误复用多少答案、实际命中多少请求。Cache owner 应冻结 query distribution、正例先验、score/threshold、
命中预算和错误代价，再以 threshold-aware precision、coverage/hit-rate 与可校准残差选择工作点；evaluation owner
只能提出 release evidence，不能自行改写在线阈值。

按假设数值算一遍。每个请求先选一个候选，真正可复用的候选有 90% 过阈值，不可复用的也有 1% 误过。在一万次请求中，若只有 100 次选到了可复用候选，就有 90 次正确命中、99 次错误命中。按全部请求算错误复用率只有 0.99%，按实际送出的 189 份缓存答案算却有过半错误。提高阈值可能同时减少两类命中；若正确候选根本没入选，调阈值最多把错误复用变成回源，无法把它变成正确命中。

这使上线决策对应真实 false-hit 风险与节省量，却会随流量 mix、corpus revision 和模型变化而失效。Post-hoc
calibration 可以修复 score 到概率/决策阈值的映射，不能消除表示本身无法分离的结构性错误；低重复率、证据频繁
变化或错误复用代价高时，直接 miss、同步检索或强 judge 仍是合理路径。公开实验只覆盖其固定英文 pair、模型与
正例比例，不证明生产流量中存在相同最优 threshold。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-19719:start -->
语义缓存的离线pair排序与实际触发复用，验收的不是同一事件：前者可给ground-truth候选打分，后者先从当前候选池选top1，再要求该候选身份与可复用标签同时正确。[受限缓存诊断](https://arxiv.org/html/2606.19719v1#S3)因此支持分别保存候选池、source身份、score、阈值、正例人口与错误复用/未触发结果，而不能由PR-AUC较高批准上线。完整阈值曲线在严格单调score变换下只被重新参数化；固定数值grid上的面积改变不足以证明真实校准改善，本文的可校准差距分解与恢复比例不作为发布依据。选错候选、漏召回、标签失真或生产分布改变时，应回到候选构造、独立等价性/权限校验与重新估计阈值，必要时禁用缓存并执行原请求；另计检索、rerank和验收成本，不由较高命中率替代正确与安全。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-19719:end -->

### 视觉证据也必须有可追踪的 Claim–Evidence 生命周期

文档包含截图、图表或扫描页时，文本 chunk ID 不足以复现证据。ingestion 应保存 source 与 page revision、截图或渲染身份、region/bounding-box locator，再把区域证据逐 hop 绑定到 atomic claim。region locator 解决的是“回到哪里”，不能替代来源权威、entailment、sufficiency 或独立 verifier；页面重排、OCR 版本变化和图像裁剪都会使旧 locator 失效，因此必须随 corpus revision 一起版本化。

绑定到 atomic claim 后，还须核验拆分粒度与证据粒度是否匹配。把 parent claim 分为 subclaims，却为每项重复同一段 parent evidence，并不等于分别获得支持；一条受限对照在 oracle decomposition 下分别提供 aligned subclaim evidence、重复 parent evidence 与缺少标签的输入，发现分解增益依赖 granularity 与 label signal。因而要冻结拆分、证据内容和标签身份，再比较支持关系，不能由更细的 claim graph 自动批准答案。<!-- source-family:SF-2026-ARXIV-2602-10380 -->

[必要对照](https://arxiv.org/html/2602.10380v1)中，去掉 label 时 finer evidence 甚至不如重复 parent evidence，更多拆分还支付额外 evidence tokens 与调用成本。oracle、有限 parent/subclaim 人口和未核 sibling 切分不认证部署无泄漏；abstention 与 refuter 的相关也不证明政策因果。缺少可信拆分或标签、预算不足时，保留完整 parent context 与逐 claim verifier，而不是为追求细粒度丢掉成立条件。

更根本的限制是，自回归生成后的 token-level attribution 不会自动组合成可靠的 claim-level provenance。若生成时没有保存 evidence admission 与 claim mapping，事后仅靠 black-box query 重建 credit assignment 可能需要组合搜索，成本随长文本迅速增长。于是 provenance 不能被视为生成结束后的装饰：检索接纳、context packing 与 generation commit 必须共同携带证据身份；做不到时应明确标记 unsupported claim，而不是用一个模糊引用覆盖整段答案。

<!-- source-family:SF-PIXEL-LEVEL-RAG-EVIDENCE-CHAIN -->
<!-- source-family:SF-AUTOREGRESSIVE-CREDIT-ATTRIBUTION-BARRIER -->

### GraphRAG 的 Citation 必须绑定实际 Traversal

在扁平文档检索中，citation 通常绑定被送入 Context 的 chunk；图检索还会经由实体、关系和多跳邻域选择证据。若最终只列出几条可见文档，系统就无法区分“被访问但未采用”“作为中间桥接”“真正支持 claim”的节点。可审计路径应同时冻结 graph revision、遍历邻域、访问集合、支持边和最终 citation：

```text
query + graph revision
→ bounded traversal
→ visited and supporting subgraph
→ claim-level citation
→ independent entailment check
```

这提高了可追踪性和删除传播能力，却增加图快照、路径基数与隐私成本。可见或被访问不等于对结论有因果贡献，路径存在也不证明关系正确；低跳数、单文档即可回答的任务仍应回退到普通 retrieval + claim citation，避免为了图结构制造虚假的解释感。

当预构图因抽取遗漏而缺边时，不必把所有潜在关系都提前升级为全局 fact。一条替代支路离线保留明确图，并从原文中共现的实体对建立 sentence-backed 潜在关系池；查询时让显式边与潜在 pair 共同参加 rank/beam exploration，只对被选中的 pair 结合 query 与其 source sentence 实例化关系，形成 query-scoped evidence graph。这样推迟了部分抽取成本，也保留按不同问题选择读取关系的空间；但共现、rank 胜出和 source link 都不证明 entailment，派生边不能静默回写为全局事实。显式图/潜在池构建、训练 ranker、逐步排序与 LLM re-rank/实例化、来源更新失效传播均有额外费用。Relink exact-v1 的五组各 500 道 QA 与有限组件消融支持该检索分支，不认证全图正确、噪声已清除或生产 SLO；边的证据不充分、更新频繁或单文档足够时，仍回退静态图或普通 chunk retrieval，并保留独立 citation/entailment Gate。

<!-- source-family:SF-2026-ARXIV-2601-07192 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-21994:start -->
图上的 attribution 还存在第二种混淆：一个节点对 answer representation 的语义贡献可能很低，却是连接两段证据的必要 bridge。把 post-hoc score 直接当作裁剪依据，会把“对表示贡献小”误写成“对路径不重要”。一种受限分支是约束 graph encoder，使输出能够精确分解为各节点的加性贡献；routing controller 因而可以分别保存 semantic support 与 structural bridge role，而不是用一个分数覆盖两种责任。Graph revision、真实 traversal、claim citation 与最终 entailment 仍由外部证据 Gate 持有，模型归因不能取得事实 authority。

加性分解换来了精确的节点账目和更简单的 routing diagnosis，也限制了节点交互表达能力，并可能降低任务性能；保留低贡献 bridge 还会增加 traversal 和 Context 成本。现有证据只覆盖 STaRK-Prime 与少量详细案例，没有证明 answer faithfulness、graph correctness 或跨图泛化。若加性模型的准确率、图质量或 bridge 判定不足，应回退更强的常规 GNN/retriever，保留显式 traversal 与 claim citation，并把 attribution 标为诊断信号，而不是据此删除证据。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-21994:end -->

<!-- source-family:SF-2026-ARXIV-2605-15109 -->

更新 corpus 时要同步处理 vector、lexical index、cache 与 derived summaries。删除请求必须传播到全部 derived state，不能只删 source。

Query trace 应记录 index version 和 retrieved document digests，使线上答案可复现。Mutable “latest index” 不足以事后审计。

### Multimodal Memory Graph 必须分离 Evidence Identity 与 Structural Credit

把所有页面切成独立 chunk，在查询局部且文档关系弱时最简单；超长视觉文档中的同一事实却可能分散在图、表、正文与跨页引用里，单次向量排序既丢失关系，也无法说明一条推理路径为何保留某个视觉区域。更强的检索对象可以把文本或视觉单元、关系边和来源 locator 组成版本化 memory graph：graph builder 拥有结构 proposal，retrieval controller 记录实际 traversal、分辨率分配与 pruning frontier，reader 只消费已经接纳的 evidence subgraph。训练得到的 structural credit 可以影响下一次搜索，却不能改写节点来源或把高 reward 升格为事实。

图结构换来跨页组合与稀疏检索，也引入 graph construction error、过期 edge、错误剪枝和更昂贵的 provenance 维护；压缩后的视觉 memory 还可能删除后来问题所需的细节。因此 corpus 小、页面独立或关系提取不可靠时，保留 flat retrieval 与原页 fallback 更稳妥；高风险回答必须能从 traversal 回到原始 page/region，而不能只引用派生图节点。

<!-- SF-2026-ARXIV-2602-12735 -->

图构建器也可以消费下游效用反馈，而不只优化抽取的局部精度。先冻结retriever与answer generator，再区分图是直接提供事实的knowledge carrier，还是指向原文的knowledge index：前者可按gold answer能否由检索子图推得给奖励，后者按gold supporting passages的检索覆盖给奖励。[AutoGraph-R1的受限分支](https://arxiv.org/html/2510.15339v1#S4)据此训练constructor，而非只训练图上搜索；consumer、gold/干扰文档人口、judge和reward必须绑定构图版本，换retriever不能沿用原效用资格。Judge可推得不等事实真实，召回提高也不等生成正确，局部对照仍有QA与抽取精度反退。标注/奖励调用、RL、重建索引和独立证据回归都计费；来源支持、质量或总预算失配时，保留原抽取器/索引、flat retrieval与原文核验，不让高reward自动授予图节点事实权威。

<!-- source-family:SF-2025-ARXIV-2510-15339 -->

训练结构化产物还可以直接检验“删掉原context后，这份结构是否足以支持当前问题”：先生成思考、结构与答案，再仅把结构块交给第二次回答，用答案匹配信号训练第一次结构生成。[Structure-R1的受限分支](https://arxiv.org/html/2510.15191v1#S3)把结构的消费资格变成反馈，而不只奖励可解析格式；但同模型的二次回答不是独立事实来源，当前问答可恢复也不证明结构忠实保留原文或支持所有未来查询。更高结构reward权重会使部分任务退步，额外reinference、gold QA与训练均须付费。原context/结构schema、两个consumer条件、reward与checkpoint应共同保存；充分性、事实支持或净预算失配时，保原文回读、普通检索与独立checker，不让自我答对替代来源证据或把派生结构升格为事实。

<!-- source-family:SF-2025-ARXIV-2510-15191 -->

### Concurrent Update 让 SSD Index 同时拥有 Search 与 Maintenance State

<!-- semantic-body-binding:SF-NAVIS-CONCURRENT-SEARCH-AND-UPDATE-WITH-LOW-POSITION-SEEKING-OVERHEAD-IN:start -->
内存足够、语料批量刷新时，离线重建 index 再原子切换最容易保持一致；当向量图落在 SSD、写入持续发生且查询
不能停机时，packed page locality 会与 selective vector read 冲突，entrance graph 也会在更新中变旧。可维护的
路径是让 storage layout 支持只读必要向量，复用更新遍历形成轻量 entrance state，并让 cache 显式感知 entrance
identity。Index owner 负责 graph revision、并发可见性和 crash recovery；retriever 只消费已发布 snapshot，不能
把搜索过程中看到的半更新边升级为 evidence。

这条分支用更低 position-seeking overhead 和在线 freshness 换取写放大、cache invalidation、并发控制和更复杂的
恢复语义。写流量低、corpus 可停机重建或内存索引可容纳时，immutable generation 加原子切换仍更简单可靠。
作者结果只覆盖其 SSD、图布局与 workload；未披露或未复现的 durability、tenant isolation 和尾延迟不能外推为
通用 RAG 性能结论。
<!-- semantic-body-binding:SF-NAVIS-CONCURRENT-SEARCH-AND-UPDATE-WITH-LOW-POSITION-SEEKING-OVERHEAD-IN:end -->

### 连续媒体先变成可修订事件状态，再进入检索

短视频可以直接作为一次 VLM 输入，路径短、状态少，在片段能够完整装入 Context 时仍是合理基线。长视频或持续感知流改变了约束：原始 frame 数量随时间增长，同一事件跨片段延续，后续观察还可能修正早期描述。此时直接把 frame caption 当作独立 chunk，会同时丢失时间关系、实体连续性与 revision provenance。

<!-- semantic-body-binding:SF-2025-AVA:start -->
更可维护的分支先按固定 observation window 产生带来源的描述，再合并为 event/entity/time graph；检索器从不同视图提出候选，最后仍回到原始时间段核验。Graph owner 负责 event identity、timestamp、merge history 与 stale-edge invalidation，retrieval policy 只拥有 search plan，不能把推断边当作 source fact。它以额外的视频解析、图更新和多步搜索成本换取跨时间证据；描述误差会沿图传播，实时更新还会制造旧边与新观察冲突。语义连续性弱、视频很短或低延迟优先时，直接 VLM/segment retrieval 仍更合适。AVA 的受限实验覆盖 8 段长视频和 120 个问题，只证明这条状态化检索路径在该合同下可执行，不证明通用实时视频理解或图搜索质量。
<!-- semantic-body-binding:SF-2025-AVA:end -->

### Corpus Ownership 可以留在 Peer，但信任问题不会消失

中央索引把 corpus、权限和 freshness 收敛到一个控制面，最容易审计，也会形成集中收集、单点容量与跨域治理压力。当文档必须由各 peer 保管时，检索可以演进为 topic-aware discovery：query 在候选 peer 间路由，每个 peer 只对本地授权 corpus 执行 retrieval，再汇总带 provenance 的结果。

<!-- semantic-body-binding:SF-2025-DISTRIBUTED-RAG:start -->
这个分支改变的是 corpus 与 index 的 state ownership，不是自动获得隐私。Peer discovery、query forwarding、result merge 和 timeout policy 都要版本化；恶意 peer、内容撤销、重复证据、访问模式和跨 peer 一致性仍需独立治理。仿真中的 topic-aware random walk 只说明在作者网络与 workload 下可用较少消息接近其中央 baseline，不覆盖对抗 peer、真实故障、query privacy 或生产尾延迟。稳定、可集中授权的 corpus 继续使用中央或分区索引；只有数据主权约束高于协调成本时，peer-owned retrieval 才值得进入主路径。
<!-- semantic-body-binding:SF-2025-DISTRIBUTED-RAG:end -->

若 compact index 已在 serving 侧、文档 payload 仍地域分置，还可在候选评分后、跨区抓取前加入 location-aware 选择。[GRaSP 的受限模型](https://arxiv.org/html/2610.26938v1#S3)逐文档预先固定相关性、latency 与 egress 惩罚，再施加最多 k 与各 region 数量上限时，基础问题可按正 utility 贪心精确解；加入硬总 egress 预算或会破坏该结构的文档依赖后，不能继承这个最优性。可加 latency 惩罚只是 parallel fetch 最大延迟的代理，也不授 ACL 或地域合规。近处有同质替代时能少牺牲质量；高相关证据集中远处时仍须付跨区成本或接受质量损失，不能用重打分创造本地证据。复制可改变可行集合，却新增存储、更新一致性与失效处理；emulated-WAN 的 frontier 和忽略这些费用的复制上界不证明生产 SLO。质量/来源不可替代或收益不足时，保留 relevance-first 抓取、已授权固定 placement 与同步证据核验。<!-- source-family:SF-2026-ARXIV-2610-26938 -->

### 分布式证据汇聚应按 Sufficiency 收敛，而不是等待所有节点

等待所有 device 或 peer 返回、再统一生成，在文档少且网络稳定时最容易解释；节点变多后，慢设备会把同步 barrier
变成主要 critical path，一次性上传全文又会扩大通信和数据主权风险。协调器可以为每个候选文档维护 waiting debt、
证据缺口与可核验的 sufficiency certificate：先消费已经到达且授权有效的局部证据，只向最可能缩小缺口的节点请求
最小补充，并在新证据到达时重新判断继续等待、回答、降级或 abstain。

Certificate 只证明其定义下“当前证据足够”，不拥有事实真值；document owner 仍保留原文，协调器只拥有请求与停止
决策，最终 claim gate 必须回到实际到达的 source span。该路线用更少等待和传输换 certificate 误差、遗漏慢节点、
异步版本冲突与更复杂的恢复。关键文档不可替代、需要全局一致快照或 certificate 未校准时，应回退同步 barrier、
上传完整授权材料或人工确认。现有证据只支持受测 device-cloud 文档隔离 workload，不给出通用网络或生产 SLO。

## RAG Benchmark 的 Corpus 本身也是实验状态

直接从开放语料抽问答最接近真实分布，却难以确认答案、证据与污染边界；合成问答又容易只测生成器偏好。一个更可审计的分支是对冻结 corpus 做受控 transformation，生成可验证 answer/evidence pair，同时保存 source span、变换规则、generator/verifier revision 与污染检查。这样 retrieval failure、generation failure 与 evidence mismatch 可以分别归因。

代价是构造成本、变换偏差和任务自然度下降；高分只在 corpus、transformation、retriever、verifier 与 leakage policy 冻结时可解释。开放域线上评估仍需要真实流量与人工核验，受控 benchmark 不能替代它。[受限证据：arXiv:2605.08838v1]

开发期要频繁比较向量维度和量化方案，不妨先问缩小哪部分会改变排名。[HAKARI-Bench](https://arxiv.org/html/2606.22778v1)重建部分小集时，先选至多 200 条有正例的去重查询，纳入它们的正例，优先补难负例，把语料控制在约一万篇。另给重排器固定候选，才不会把召回变化记到重排头上。代价是全库里与正确文档仅差一点的竞争者可能不见了，量化即使扰动分数也不再触发同样的换位。小集适合排除明显退化；即使整体排名与原评测相关，接近的方案仍须回全库核对难例和实际开销。<!-- body-source:SF-2026-ARXIV-2606-22778 -->

<!-- source-family:SF-2026-ARXIV-2605-08838 -->

代码检索的评价人口还要从孤立snippet转到请求发生时的仓库。保存query对应的pre-change commit、chunk路径/行span与可见性过滤，分别标记“需要编辑的位置”和“理解改动所需的支持上下文”；两者不是同一相关性。合并多份快照只为节约索引制备时，评分仍须按每个请求的状态过滤，不能让后来的修复或未来文件成为当时可检索答案。

[有限repository检索对照](https://arxiv.org/html/2606.11864v1)显示snippet排名不足以替这两种任务，本地相似distractors与query改写也会改变结果；但跨级长度、语料和标签密度同时变化，不证明某一因素的唯一因果。Agent浏览与模型投票只提议支持标签，allowlist重跑也不证明context完整或真实任务已解决。Checkout、切分/索引、逐query过滤、标注/重跑与独立任务检查全付费；状态、标签或支持覆盖不齐时，保留原仓库回读、lexical/hybrid与Unknown，不由检索均值批准patch正确和生产收益。
<!-- source-family:SF-2026-ARXIV-2606-11864 -->

即使 corpus 已冻结，相关性标注也可能只是旧 retriever 的候选池，而不是所有相关证据的完整集合。新 retriever 找到未标注的有效 chunk 时，按旧 qrel 将它直接记为 irrelevant，会把标注覆盖不足误归为检索失败；生成器答对而旧 gold 未命中，也不能据此断言答案只来自参数知识。评价身份因此还要保存 judged pool 的构造来源、qrel revision 与 unjudged/unknown 状态；在作这些归因之前，定点审查未标注的 top-k，补齐有依据的标签，并在同一标注版本下重新比较系统。

[有限检索池的补标与重评价](https://arxiv.org/html/2602.06526v1)支持这条测量边界，不证明扩池后的 gold 对未来所有 retriever 无偏。归一化指标的理想分母也会随标签改变，应同时报告覆盖变化和重新计算的排名，不能把得分变化当作系统本身改善。模型预过滤、模型间同意与人工升级仍有残余偏差，增加候选、人审和复验成本；未核的负样本继续保留 Unknown。小语料能完整标注时，固定 qrel 和简单 top-k 仍更直接；开放池或预算不足时则限定评价覆盖，而不是让未标注自动拥有否定证据的资格。<!-- source-family:SF-2026-ARXIV-2602-06526 -->

若还要量化“候选集外可能漏了多少”，只把已返回的结果审得更细仍不够：两套相关性标签可以在候选集内完全相同，却在集外一套全不相关、另一套全相关。一个有界分支先冻结 query–passage 评价人口、corpus/index 和候选生成器，再独立抽查没有被选中的 pairs，由能判定真实相关性的 oracle 给标签；这审的是未进入 Context 的证据质量，不是 reader 是否忠实使用已取回证据。审计标签不能同时用于调生成器；发现漏项后可以据此改设计，但再认证须用新审计样本，或事先成立的序贯有效规则。

对一个预先固定的生成器，令 `p0` 为评价人口被排除的比例，`r` 为全人口中“相关且被排除”的绝对质量。从 excluded pool 独立同分布抽 `n≥1` 项且零项相关时，以至少 `1−δ` 的置信度有 `r ≤ p0·(1−δ^(1/n))`；这不是 `r=0`。有限等权 corpus 的均匀不放回抽样应反演 hypergeometric；零发现时上面的 binomial 式仍可保守使用。多个生成器须事先固定族并分配总体误差预算，不能看到审计结果后任意扩族、调阈值而沿用原证书。[有限样本候选覆盖分析](https://arxiv.org/html/2607.21480v1#S4)给出的就是这类条件保证，不是检索系统已经取得真实零遗漏。

绝对漏失质量很小仍可能漏掉大部分稀有相关证据；要换成 recall 下界，还须已知或另行下界总相关质量。证书也依赖正确标签：未经校准的模型同意不是 oracle，原文的有限噪声扩展另需已知逐项敏感度下界，不能直接转给 recall。抽样定位、独立原文标注、多配置误差分配与改版后的新审计都付费；query 分布、索引、生成器或标注资格改变时重新验收。人口或可靠标签不可得时，保留有限 qrel、定点补标和 Unknown，不能由零次观察到漏项签发全库召回或答案 faithfulness。<!-- source-family:SF-2026-ARXIV-2607-21480 -->

## 本章在知识树中的位置

RAG 交付了这次工单判断所需的外部证据。下次再处理工单时，可以沿有来源的引用重新查证，但不能把今天读到的“30 秒”和读取资格当作长期默认。[下一章](./77-memory.md)接手跨交互的接纳、读回、压缩和遗忘：本轮读过的东西，为什么不能顺手变成下一轮默认可信的状态？

## 从机制演进到系统设计

RAG 从 top-k 相似度检索演进到 evidence admission 和闭环预算控制。Query、candidate generation、rerank、dedup、context allocation、answer attribution 与 abstention 是不同阶段；高相关不等于足够证据，shared index 的 population density 和跨租户 crowding 也会改变召回行为。

更多检索可以提高 recall，却增加噪声、token 成本、污染传播和错误置信。系统应冻结 corpus/index/embedding revision，记录候选为何被选、模型是否实际使用证据，并在 coverage 不足或来源冲突时拒答。小语料、稳定查询或 exact lookup 场景中，简单 top-k 仍可能是更透明的 baseline。

## 自检问题

1. RAG 相比参数化知识提供了什么能力？
2. 为什么 embedding vector 不是 source of truth？
3. Authorization 为什么必须发生在 retrieval data path？
4. Dense 与 lexical retrieval 的偏好有何不同？
5. 为什么正确 retrieval 仍可能产生错误回答？
6. Index version 为什么要进入 trace？
7. Relevance、context sufficiency 与 answer faithfulness 分别归属哪一层？
8. 为什么多步 Agentic Retrieval 中 query、compression、verification 与 stop 必须作为联合 policy 评估？
9. “平均搜索步数更少”为什么既可能是效率提升，也可能是 premature failure？

## 小结

RAG 将外部 evidence 动态送入 Context，换来更新性与 provenance，同时引入 ingestion、ranking、security 和 consistency 的新系统边界。预测性检索可以隐藏部分 IO，SSD filtered ANN 可以扩大索引复用，但二者都必须把错误预测、过期、最终过滤和 evidence admission 留给明确 owner。下一章进入可跨会话演化的 Memory。

## Review notes

- `SF-2025-ARXIV-2501-15915` — [Daily 2025-01-29](../../papers/2025/01/29/README.md)，[精确 v1](https://arxiv.org/html/2501.15915v1) §3、式 3–7、§4。采用逐文权重增量与按请求的临时合并，不将离线成本、可追溯性或生产并发交给局部 QA 指标证明。未复现。

- `SF-2025-ARXIV-2501-12835` — [Daily 2025-01-24](../../papers/2025/01/24/README.md)，[精确 v1](https://arxiv.org/html/2501.12835v1#S4) §4–6、表 1–2。只采用简单门控的基线价值、无检索自知指标与最终 QA 分账；不采用跨域阈值、事实保证或线上降延迟；未复现。

- [Listwise Distillation v1](https://arxiv.org/html/2502.19712v1) §3–4/Tables 1–3，仅采用目标域教师正控、首阶段召回反退和相关性/reader 效用分责，不声称普遍域迁移或最终答案改善。见 [2025-03-01 Daily](../../papers/2025/03/01/README.md)，未复现。

- `SF-2025-ARXIV-2511-07780` — Daily2025-11-13补Nov12；sole R112 exact-v1 Method/Eq1–9/全部实验与PDFp3–4首次必要有效复用，2+1+2=5，原label-neighbor可靠度proxy/partial pair与二值consumer gap深入。保Eq2原y非预测z、PDF式3 zlogy/式8偏0而非±1及数值guard未闭、20/50/80%人工noise/选epoch而非独立validation、局部ties/码长反退及全费。不采精确recipe/校准真值、无损或净速；未核全部像素/代码或复现，完整PRE/root精确碰撞/真实SAVE/fullselfread/同sole实际POST仅后到层，不预I/DAY。

- `SF-2026-ARXIV-2609-13486` — Daily 2026-09-16 补 09-15；[exact-v1](https://arxiv.org/html/2609.13486v1) §6–7/Table 2–3/Fig. 2/A.4–5。仅采用固定 checkpoint 和文档索引下 query-only experts 的质量—编码成本重验；保最低 expert count 反退、活跃参数相近的 dense 反侧、全模型驻留与 ANN 成本未测，未复现。

- `SF-2025-ARXIV-2508-03039` — Daily2025-08-07；exact-v1 §3.2～3.5/4 T1/T2，2+1+2=5，仅ReID连接跨video时间树的索引消费者gap深入；保confidence计数非真值、cross-time反退/RTX4090及全部编码/遍历费，未核代码/复现。

- `SF-2025-ARXIV-2507-07543` — Daily2025-07-12；exact-v1 §3–5/soleR17必要层，3+1+2=6。writer完整消费首必要层与实际owner局部，仅canonical§10具体gap深入；保原评价人口/反侧及全部费，未核实现复现。R29完整PRE通过，SAVE/selfread/actualPOST以后到真实记录，不预DAY。

- `SF-2025-ARXIV-2507-07634` — Daily2025-07-12；exact-v1 §3–5/soleR17必要层，3+1+2=6。writer完整消费首必要层与实际owner局部，仅canonical§10具体gap深入；保原评价人口/反侧及全部费，未核实现复现。R29完整PRE通过，SAVE/selfread/actualPOST以后到真实记录，不预DAY。

- `SF-2025-ARXIV-2507-07847` — Daily2025-07-12；exact-v1 §3–5/Limit与sole R20必要层，2+1+2=5。仅canonical§8所列具体gap深入；保该正文的关键反侧、原评价人口和全部费用，不授更强普遍命题，未核代码/复现。R23完整PRE通过；SAVE/全差额自读/实际POST以后到事实。

- `SF-2025-ARXIV-2507-03226` — Tesla，Daily2025-07-09窗July8；本人§18 exact-v1PDF§3～5/T1～4首次必要与same sole R44复用，2+1+2=5，仅dependency图→noun/top5seed/有界1hop→hybrid reader差额深入。保550PDF/39k节点、chunk2048/200-v3000/500未齐、faithfulness72.76低77.18与800k×7s为估算/全费；不采关系真值/净墙钟/企业资格，未核代码复现。PRE/真实SAVE/全差额自读/同sole实际POST只后到事实。

- `SF-2025-ARXIV-2507-03922` — Tesla，Daily2025-07-09窗July8；exact-v1§2/3/T1～3/C必要，2+1+2=5，仅frozenencoder+mutableentitytable/linker→索引消费与刷新gap深入。保7.2M实体/含表5.6B与21Mpassage、8V100/40ep及bge12trial、12.6pp非相对和BM25/e5反侧；未有动态更新实测/完整wall，不采零更新代价/全局事实或通用净速，未核代码复现。完整PRE/SAVE/全自读/same sole POST以后到事实。

- `SF-2025-ARXIV-2507-22337` — Daily2025-08-01，2+1+2=5；exact-v1 §4–6/Limitations必要标准与sole R27复用，仅sentence-v-pair否定标签支持/类型补样本gap深入。保生成relevance71–77%、类别错分、pairwise随机25%与MSMarco反退/全费，不授逻辑证明或大库正确，未核实现复现；PRE/SAVE/selfread/solePOST据本日实际。

- `SF-2025-ARXIV-2512-15363`；Daily2025-12-19补Dec18；2+1+2=5，exact-v1§3.2/5–7/9.2必要，writer§36；仅typed identity-v-semantic edge消费者gap深入。保top2/PPR.85/max+LLMrerank、47/204问题的同系列宽标签非严格EM、GPT4omini/embedding3small/A5000、5.2h/8.4s/21Mtokens另费、M EM低Raptor与precisionCI/全生命周期ND，不授完全deletion/revision支持，未核代码复现；PRE/SAVE/自读/actualPOST按本日。

- `SF-2025-ARXIV-2512-14990`；Daily2025-12-19补Dec18；2+1+2=5，exact-v1§3–5必要，writer§25；仅module→trainingloop/dependency context消费者gap深入。保16repo/106人工筛bug/190personhours/最多五context与attempt、Qwen2.5-7B/Coder/3050-8G、五执行seed另于推测loop、27人14/13两题依赖与2–7min口径未闭、全费/precisionND，未核artifact运行复现；PRE/SAVE/自读/POST据实际。

- `SF-2026-ARXIV-2607-21480` — Daily2026-07-25补Jul24；exact-v1 §1.1/2.3–2.5/4.1–4.2/4.7/8/9，2+1+2=5，仅池外有限样本证书相对旧qrel/阳性audit的差额深入。保冻结人口/生成器、真值oracle、iid-v有限不放回、n≥1零发现仍有上界、多族误差/新认证、绝对质量非recall/faithfulness及全费；不采其余learning/下界理论，不授真实RAG零漏/效益，未核实现或复现。完整PRE、root精确冲突协调、真实SAVE/fullselfread与same sole实际POST以本日后到记录为准。

- `SF-2025-ARXIV-2512-15179` — Daily2025-12-19补Dec18；exact-v1函数/callee≤3、SWC知识库/ada0021536/cos.9、三Stepback与feedback、DAppSCAN/SmartBugs/SolQuality必要R17复用，2+1+2=5，仅query与pattern更新gap深入；保Eq6均值非动态权重、50Kmutant不授新漏洞recall、4070Ti主机非70B本地部署、阈值费用反侧，未核实现/复现，PRE/SAVE/POST据实际。

- `SF-2025-ARXIV-2512-15219` — Daily2025-12-19补Dec18；exact-v1 GraphReasoning Eq1–12/Alg1、PathGeneration Alg2、四dataset/T1–4/参数反侧，2+1+2=5，仅relation历史选择深度与path示例消费者gap深入；goldentity监督、RAdam60epoch/BERT、API默认revision未锁、先T后H/answerable分母与E>3反退保；hardware/precision/总walltime ND，未核实现/运行，PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-09695` — Daily2025-12-12补Dec11；2+2+2=6/R22，R101 exact-v1 IV/V-A–B式1–6/VI设置/A–B/D–E标准必要。唯一Ch76ANN候选内cardinality/复用-v全query质量gap局部深化；保TPC-H8/TPC-DS7/三vector集、XeonGold6530/PG8-vDuck128、HNSW固定参数非同完整recall、planning额外费/收益受限与全费，不补并发失效/SLO。未核系统复现，完整PRE/SAVE/selfread/sole POST据本日。

- `SF-2025-ARXIV-2512-09215` — Daily2025-12-12补Dec11；2+2+2=6/R20，R70 exact-v1 Methodology/ExperimentalSettings/T1–3/ablation/limits/AppA构图标准必要。唯一Ch76分层3Dobject/view索引-v有界visual导航/pool读口gap局部深化；保Qwen2VL2B/72B、KMeans16/D4/8H200、预测框-vGT评价、pool反退与两计时分母/全费，不授主动机器人观测/faithful或SLO。未核代码复现，PRE/SAVE/完整自读/sole actualPOST据本日。

- `SF-2025-ARXIV-2512-09331` — Daily2025-12-12补Dec11；2+2+2=6/R20，R85 exact-v1 §4.1–4.4/Alg2/5/6.1–6.6/T1/F8–14/8标准必要。唯一Ch76global graph/beam前沿跨server迁移-vscatter独立搜索gap局部深化；保1%head/全PQ32B及partitionmap各node复制、10node25GbE/1.25TB构图峰、W8非精确与低载/尾反退、明确不容node故障/全费，不授exactly-once/动态更新/线上SLO。未核实现复现，完整PRE/SAVE/自读/sole POST据本日。

- `SF-2025-ARXIV-2512-09487` — Daily2025-12-12补Dec11；exact-v1 §3.1–3.2/Alg1/4.1–4.4/T2–4/limits，2+2+2=6，R5准入/R18标准必要。唯一Ch76reason/search/answer与passage/graph/hybrid联合路由及正确轨迹内cost奖；保3B/7B与10kHotpot、170k异预算SearchR1、graph-only/单跳反侧、建图/rollout/全检索费，不授净速/真实理由，未核代码或复现。完整PRE/SAVE/自读/sole POST依实际本日记录。

- SF-2025-ARXIV-2511-17190 — Daily2025-11-25补Nov24；2+2+2=6，R27 exact-v1必要复用，仅liveDB证据驱动补schema差额深入。保全部表名/initial30或100/top3/10turn、DeepSeekV3/R1/Bird1543-Spider547、SRR全gold-v-EX/列数混杂/五SQL投票与全费；readonly未披不冒实现，未核代码/复现，不授语义正确或权限。完整PRE/POST仅本日实际层。
- SF-2025-ARXIV-2511-17255 — Daily2025-11-25补Nov24；2+1+2=5，R27 exact-v1必要复用，仅离线caption/patchword反馈与gold上界权限差额深入。保Flickr/COCO模拟feedback、LLaVA1.5-8bit/H100/AFS最多100epoch/25.2M反under20M、querydrift与完整制备费；不采Rocchio负权重完整recipe，未核像素/实现/复现，不授真实用户/无collapse。完整PRE/POST仅本日实际层。

- SF-2025-ARXIV-2511-17044 — Daily2025-11-25补Nov24；2+2+2=6，exact-v1 §3–7/A1–3必要，仅共享adapter池/文档ID路由与更新耦合差额深入。保四QA300/task、1B/1.5B单A100与8B四H100、因子混合交叉项/路由容量、expert反退/新文档重训/全费，不采m|T|完整bytes或通用6–14%服务收益。未核代码/复现，完整PRE/POST仅本日实际层。
- SF-2025-ARXIV-2511-17129 — Daily2025-11-25补Nov24；2+1+2=5，exact-v1 §3–5/Appendix2.1必要，仅continuation压缩teacher→sentence encoder目标差额深入；按Ch12实际owner边界转Ch76。保8memory/LoRA16/bf16/32K与128K/1.024M阶段分账、代表seed/跨family不可比、reconstruction/16token/更长SCL反退与印KL未闭/全费；未核实现/复现，不授无损/更少样本即省费。完整PRE/POST仅本日实际层。

- `SF-2026-ARXIV-2607-04605` — Daily2026-07-08补Jul07，[exact-v1](https://arxiv.org/html/2607.04605v1)相称必要root已独核，2+1+2=5；仅本段具体接口差额深入，保正文采用域/直接反侧与全费用，未核实现/复现。完整PRE经核并授权后实际SAVE，实际POST仅以后到本日REVIEW为准。

- `SF-2026-ARXIV-2607-04576` — Daily2026-07-08补Jul07；2+2+2=6，相称必要经root独核后仅本段具体差额深入；采用域与反证/费用见正文及本日SUP，不授普遍保证，未核实现/复现。root已核唯一owner、完整PRE并授此窄位，实际POST仅本日REVIEW后到事实。

- `SF-2026-ARXIV-2611-08341` — Daily2026-11-07/Nov06；exact-v1，消费 SYSTEM 必要及 nov07_arxiv_training 独立核准的完整最小 PRE，仅本差额深入。正文保假设、直接反侧、全费用与回退；未核代码/复现或通用保证。作者真实 SAVE/完整两肩与本人注自读后交该非 Source 作者 actual POST。

- `SF-2025-ARXIV-2511-15141` — Socrates，Daily2025-11-21补Nov20；§184事前2+1+2=5后exact-v1 S3/4/式1–2/T1–2与captions标准必要，§188/189保真实窄纠；仅item语义邻居扩共购池→计数加权采样→item摘要→候选排序gap深入。保人为cold-start/十候选人口、w/o-sim反胜/无匹配全调用预算、空池与采样guard未闭、权限/版本及全部索引摘要排序费；T1传统非LLM均低于full，不重复旧误读。不采偏好truth、全库普胜/净省；未看图像素、核实现/数据或复现，PRE/SAVE/fullselfread/same sole实际POST仅后到层，不预I/DAY。

- `SF-2025-ARXIV-2511-16106` — Avicenna，Daily2025-11-22补Nov21BJT；§160事前2+1+2=5后实际exact-v1 Sx3–6/Eq1–5/T1–3标准六要素，确认fixedencoder/index-v-query词权重评分gap后仅相应机制/边界深入。A3完整条件proof亦实际可见，未采其真实hidden-score/满秩/iid与MaxSim-v-距离口径为当前训练保证，不遍其余证明。保dynamic negatives非固定凸全局、sum1非非负概率、special-token/IDF选择与heldout/小样本敏感、DBpedia反退及全费，HWprecision/fullwall/seedCI未披，未核代码/复现。完整PRE/实际SAVE/fullselfread/sole实际POST以后到记录为准。

- `SF-2025-ARXIV-2511-16417` — Avicenna，Daily2025-11-22补Nov21BJT；2+1+2=5，§158/R143事前路线后same sole R144实际读Sx3.SSx1–3及parse/ToC评价的完整标准必要/关键反侧，writer依§159复用；本次仅ToC exact/fuzzy anchors→窗口内未匹配目录项插入的独立机制gap深入复核Sx3.SSx2及T2。原RAT阈值不保证DAG/唯一序与图排序consumer保留，不以泛provenance代整个中心，也不采用全流水线性能/金融classifier。保70expert报告与24k语料不同、不同模型人口/上下文及split/训练配方/全费未齐、HK退步，未核全图像/原报告/代码或复现。完整PRE/实际SAVE/fullselfread/same sole磁盘POST仅后到事实，不预整日完成。

- `SF-2025-ARXIV-2511-16005` — Avicenna，Daily2025-11-22补Nov21BJT；2+1+2=5，§137事前路线后writer实际exact-v1 §3.3–3.6/4.1–4.5/4.7–4.9/T1–4/6，same sole R126/129独核，R126 Alg1-v-selector差异完整采用。Ch76 feature意图→当前多artifact/限定AST寻址真gap深入已读直接域；保index/parser/Prune完整配方未闭、PoC与test/voter权限、129issues/换model/十候选/阶段分母与全部费用，不采通用语义正确或净SLO。未核全图/仓库/源码或运行复现；完整PRE/真实SAVE/fullselfread/same sole实际POST只本日canonical后到层，不预签。

- `SF-2025-ARXIV-2511-16150` — Daily2025-11-22补Nov21；exact-v1 §3/§4.1–3/T1–6、§6/7，2+2+2=6，gold-oracle监督与self-rationale contrast/`<emb>`消费gap深入。保wrong-query shortcut、coldstart与运行生成分账、候选reasoning/错误检索反侧及全费；不授无泄漏、忠实推理、精确recipe或复现。同sole完整PRE后方可SAVE/actualPOST，未预日级完成。

- `SF-2025-ARXIV-2511-14868` — Daily2025-11-21补Nov20；exact-v1 S3–6/Limitations/AppA与B.1/B.2.1/B.3，2+1+2=5，仅层间句末hidden→局部/全局前置槽→检索readout接口gap深入。保冻结attention等理论域/上界非质量保证、STS/逐任务反退、层选择/版本与计时表文不齐及全部额外token/编码/迁移费，不授无损、全模型普胜或完整mask实现配方。未核其余全部附件/图像素/源码或复现；完整PRE/真实SAVE/fullselfread/same sole actualPOST只计本日canonical后到实际层。

- `SF-2026-ARXIV-2606-31033` — Daily2026-07-02补Jul01；exact-v1 §3/4.1–4.4/Limitations，2+2+2=6；仅same-token reference双view/前token传播feature与label persistence。保非干净因果、open analyzer非原closed内部、句pseudo-v-span、answer max/pStay不全胜/parametric真事实与全费，不授grounding真值/发布gate。writer必要/root R28及完整PRE已核；真实SAVE/selfread/POST以后到canonical，未跑检测器。

- `SF-2026-ARXIV-2606-27786` — Daily2026-06-30补Jun29；exact-v1 §3–5/limits与必要C/D/E，2+1+2=5；sole R33首次必要/作者采用，仅frozenFFN token-scalar强度/双目标GRPO gap深入。保belief5call非真值、c-minus非证反事实、AUC gold构造、MMLU与QA反退/ACC非EM/不同subset及全forwardbackward/四rollout等全费；不授FFN因果/来源authority/安全，未核实现复现，PRE/actualPOST依本日REVIEW。

- `SF-2025-ARXIV-2511-14881` — Daily2025-11-21补Nov20，exact-v1 §2.2/3–7及T1–3必要，2+2+2=6，index-as-model/转置signature/selected-cluster ANN消费gap深入。保Bloom误报-v-NOT误删/非ACL、Eq4与memory分母未闭不补recipe、Int8高recall上限、shard/CPU依赖与原质量反退/全费；mean/replay/近似TCO不授P99/LLM答案或任意布尔/在线发布一致性。未看曲线像素/核代码或复现；完整PRE/真实SAVE/fullselfread/sole actualPOST以后到真实层，不预DAY。

- `SF-2025-ARXIV-2511-15383` — Daily2025-11-21补Nov20；exact-v1 §3–5/T1–5，2+2+2=6。仅稳定目录键/派生preview与原权威viewer的独立消费gap深入，保每revision仍解析、同title不同procedure失效、JSONfallback非正确性、合成/人评人口与self-report时间/全部费用。未闭跨revision绑定与全合规保证不采用，不以source-of-truth已有覆盖代签原强claim；未核代码/全manual或复现。完整PRE/真实SAVE/fullselfread/sole actualPOST只本日canonical后到真实层，不预DAY。

- SF-2026-ARXIV-2606-26476 — Daily2026-06-27补Jun26；[RW-EBR exact-v1](https://arxiv.org/html/2606.26476v1)R90 §2–5/T1–3/相关captions/§7，原拟6校准2+1+2=5，非受保护旧候选改分。R99实际owner/采用范围通过，已保存retrieved value→warm consumer、五臂控制与gold-v-deployable失败边界；保非可加swing、有限constant/random、cold seed非warm CI、选参泄漏、Sudoku只K及forward count非time和全费。未核代码/附件或复现；实际写后复核以本日独立记录为准。

- `SF-2025-ARXIV-2511-11041` — Maxwell，Daily2025-11-18补Nov17；[MeanBias exact-v1](https://arxiv.org/html/2511.11041v1)§1–4/6/式3–11/T1–4必要，2+1+2=5，仅R1位移-vR2方向/检索postprocess状态gap深入。保小误差/正交条件、带符号parallel中间式不照录、unit输入直接角误差反侧/零向量、English100k背景/filteredtasks与单task反退、σ作者报告及完整回填费；不采v2九方法/PCA回填、普遍总优/语义bias因果或线上SLO。未核全A/B/C/像素/源码/重算MMTEB，完整PRE/原稿SAVE/fullselfread/sole实际POST只以后到真实层计，不预I/DAY。

- `SF-2025-ARXIV-2511-13994` — Cicero，Daily2025-11-20补Nov19BJT；[exact-v1](https://arxiv.org/html/2511.13994v1) writer§75首次标准必要§3/4.1–4.4/T1–3/Limitations/A.1/D.1–D.2/E中T13–14，sole R101独核，2+1+2=5，仅query结构hint→轻pointwise训练/推断与初检分工gap深入。保sparse十改写与dense候选消费者分开、teacher标签非事实/偏好oracle、过滤/top50/listwise删池混杂，人评51/27/75与48/78、表文和offline/cold-query计时冲突不采用；matched小模型局部对照不授14倍全链/线上效用。L40/FP16与A100 listwise条件分开、seedCI/并发tail未披部分ND，全部生成/标签/训练/检索/输入/缓存/回归费保。未核Fig2像素/代码/复现，AACL较后发表不改arXiv事件；PRE/SAVE/fullselfread/same sole POST以后到真实层，不预签。

- `SF-2025-ARXIV-2511-14748` — Cicero，Daily2025-11-20补Nov19BJT；[Cloud-Native exact-v1 PDF](https://arxiv.org/pdf/2511.14748v1) §2–5.4/p2–12必要及Fig7–9/20–25，sole另核p9 Fig17/表4反侧，2+2+2=6；仅remote round/GET/bytes与graph-cluster/cache参数联合决策gap深入。保whole-round-v-node命中、部分命中IOPS收益、非单调beam/复制与全部常驻/构建/上传/cache/调参费；9000-v-31000µs、BIGANN规模/dtype/低维方向、PQ112-v-120等冲突未因v2闭合，数值校准/跨dataset因果不采，Fig17 .78否定普遍增益，v2 SSD420K不倒填v1。未核实现/复现或全参考文献，不授完整RAG/SLO/TCO；完整PRE/真实SAVE/fullselfread/same sole POST只本日后到实际层，不预签。

- `SF-2025-ARXIV-2511-14018` — Cicero，Daily2025-11-20补Nov19BJT；ALEX R39/40题摘/最小准入与R43日界有效复用，sole R408正式必要前2+2+2=6，R409 S3.2/3.3/3.4及分调用S4–6、R410仅A1/A2/A3.SS2/A5/A6/主式8–9由writer完整消费，仅query-relative z筛簇→原edit/合成问max双路读取完整接口gap深入。保λ.4/SMP训练、MPNet+长度词数坐标未绑、σ0/空簇/无问与no-reject未补recipe；persistent cache/重簇不授同revision事务。A6称更严格整path匹配，若整path含终答且同人口，HA应为MA子集却表有HA>MA，实际绑定/评分人口未闭不改定义/签路径可靠；MA反退、368-v2764非净wall、C=N/K代数非一般复杂度保。i9-13900K/128GB/两4090/Python3.9/PyTorch2、Vicuna13B造训练/MPNet/AdamW2e−5 WD.01 warmup10%，epoch-B/heldout早停度量/完整K搜索/DeepSeekvariant/precision/seq-并发/CI与全费ND。全部训练/合成问筛选/索引cache更新/两级评分与reader/独立事实回归费保，未读全部prompt/A7证明/图像素/代码或复现。完整PRE/SAVE/fullselfread/sole实际POST以后到真实层为准，不预签。

- `SF-2025-ARXIV-2511-14096` — Cicero，Daily2025-11-20补Nov19BJT；[NeuroPath exact-v1](https://arxiv.org/html/2511.14096v1) sole R7首次必要§3.1–3.4/式1–6、§4.1–4.5/T1–7/E–G由writer消费，2+1+2=5。先读后评分历史保本日canonical§0.1，不追写事前分；实际owner确认后仅定向扩展要求/末端补检接口gap深入，既读必要足够未扩附件。保种子/共指失配、剪枝不可逆/补检非完备、质量与时延反退、非同预算归因及全费；不授faithfulness/无幻觉/生产净速，未核代码/像素/复现。PRE/SAVE/fullselfread/solePOST只据本日后到实际层。

- `SF-2025-ARXIV-2511-14256` — Cicero，Daily2025-11-20补Nov19BJT；PathMind有效AB/窄P复用，sole R382正式必要前2+1+2=5，R384 v1 S3/4/分调用S5.1–4/S6、R385只A1输入输出行/A3 priority短段-T6、R387仅A1.fig2角色完整短模板由writer完整消费，仅learned d/f priority→有限path与q+path回答SFT/另q→path偏好DPO gap深入。保answer标签训练-vtest无gold、同retriever造偏好非truth、非非负g/h或可采纳最短/完备、全path概率/aggregation维度/frontier循环未补recipe。WebQSP/CWQ/Llama3.1-8B/3hop/top3/T2或4、SFT3ep/B2/LR2e−5/warmup.03/DPO5e−6/β.1/maxinput2048/两A800，DPOepoch/样本预算/GNN完整配置/precision-evalbatch并发/seedCI/全time ND。T1 .895-v.888为.7pp，CWQ3.4pp/F12.3pp-v作者relative5.1/3.9不混，T6两项组合消融/多K退步/2.23s慢1.52s及跨论文不等全预算保。全图/索引/模型训练路径评分遍历/两stage与正负候选/生成和独立事实回归全费；未核全部prompt/图/代码/current v2或复现，不授faithful/最优/净速。完整PRE/SAVE/fullselfread/sole实际POST只后到真实层，不预签。

- `SF-2025-ARXIV-2511-14405` — Cicero，Daily2025-11-20补Nov19BJT；[Jasper Token Compression exact-v1](https://arxiv.org/html/2511.14405v1) sole R195事前2+1+2=5、R196首次§2–4/Limitations/式1–7/Alg1–2/T1–4、R197 v2对应定义及HF fixedSHA e1373068c35fba2a37568da4eb4105377e17eae9必要TokenCompressor/JasperV2Encoder与modules接口由writer消费。仅MLP+AdaptiveAvgPool入口压缩→新mask/位置→encoder/meanpool投影归一consumer gap深入，非learnedconv/原前80保留。保双teacher/四stage与全费、retrieval/分类退步、ρ与batch/phase共变、当前函数非旧运行证明、2048输出非更小index；计时HWprecision/2028-v2048/globalbatch关系等未闭不补recipe/净速。未执行trust_remote_code/下载权重/复现或全MTEB附录，完整PRE/真实SAVE/fullselfread/same sole实际POST以后到本日事实，不预签。

- `SF-2025-ARXIV-2511-11552` — Daily2025-11-18补Nov17；DocLens exact-v1 §3–5全部必要/T1–4、AppC.1–4/Alg1全行/评价与AppD.1/Limitations，2+2+2=6，只全页导航union→页/元素reader与两阶段预算gap深入。保原文/缩图丢OCR/chunk路由、页框非claim支持、双metric/作者修标/非匹配human、ANS反退/消融表文冲突与全部费用；不采现provider统一input计费、普遍超人/零幻觉或净SLO，未核像素/代码/复现。全文PRE/现场位核/SAVE/fullselfread/同sole实际POST以后到canonical为准。

- `SF-2025-ARXIV-2511-09980` — Daily2025-11-15补Nov14；sole R48首次exact-v1 §3–5/直接配置与13B反侧必要由writer消费，2+2+2=6，仅生成entropy差分的时机proposal/真实观测消费gap深入。保索引与reset/零分母/非convex权重未闭、四QA七指标聚合/局部反退、检索数与tokens非墙时及全费，不采完整recipe/最优时机/无错或通用SLO；未核图像素/代码或复现。实际PRE/SAVE/POST只本日canonical/same sole实际层。

- `SF-2025-ARXIV-2511-08150` — Daily2025-11-13补Nov12；sole R100 exact-v1 §3–6/式1–9/T2–8/A1–2首次必要完整消费，2+2+2=6，离散DocID位置unmask/已提交位与对象映射gap深入。仅生成接口/commit顺序与合法性-v-相关性/全费，不写独立retrieval ranking loss；保已unmask不任意重写、invalidID/collision与score未闭、抽样MS/NQ/预训造数混杂、百分点和表中反侧。不授全范式更优、任意错误修复/无索引维护、实现或SLO；未核全部曲线像素/源码或复现。完整PRE、root精确碰撞、真实SAVE/fullselfread及同sole实际POST只据本日后到事实，未发生不预I/DAY。

- `SF-2025-ARXIV-2511-08505` — Daily2025-11-13补Nov12；writer §28与sole R74 exact-v1 §2–6/三表/§8、AppA/B/D/E必要有效复用，2+1+2=5，持久schema/record→SQL跨文聚合gap深入。只抽取/类型、字段单位/人口与聚合consumer分责；保1M/1B同值、漏字段/Hybrid预筛不可由后置vector恢复、gold全query oracle/自动反退、不同answer模型/预算/截断、题数差额与同源judge及全费。不采全数据胜/SQL即truth、全库完整或生产净效；未核实现/像素或复现。完整PRE/root精确碰撞/真实SAVE/fullselfread/同sole实际POST只据本日后到真实层，不预I/DAY。

- `SF-2025-ARXIV-2511-07577` — Daily2025-11-13补Nov12；writer首次必要exact-v1 §3–6/式1–4/Alg1–2/三主表，2+2+2=6，来源使用/正确反馈两接口gap深入。只U采样-v-R重排与当前支持分责；保self-answer相似非truth、有标签RORA、负值/归一/采样未闭、签名载荷及nonce提案身份、重叠/分库与warmup人口、α/N反退及全费。不采抗串谋/事实保证或全链gas倍率，未核合约/实际交易/代码、图像素或复现；同sole必要/完整PRE、root精确碰撞、实际SAVE/fullselfread与同sole磁盘POST只据本日后到真实层，不预I/DAY。

- `SF-2025-ARXIV-2511-09545` — Daily2025-11-14补Nov13；exact-v1§2–6/Alg1/主表/limitations，2+2+2=6，R25首次必要消费，RA-nWG/PROC的pool set-v-rank headroom差额深入。保grade4cap1/有限midgrade可补5、无5fallback/NA、Hit/AccHit未报告、相关judge/Alg1suffix未闭、50production/20human-v-诊断100×15、HNSW表反退与全费；不采oracle真值/普遍无position或端到端SLO，未核代码/复现。PRE/窄位/SAVE/fullselfread/solePOST仅后到真实层。

- `SF-2025-ARXIV-2511-05000` — Daily2025-11-11补Nov10；[exact-v1](https://arxiv.org/html/2511.05000v1)sole R63首次必要由writer完整消费，2+1+2=5，仅整组支持/单份不足/每份必要分责。保Eq8量词反例、scorer非truth/人审与筛后人口/非FPR、检索反退与全费；未核私有库/代码/图像素/复现。完整PRE/SAVE/fullselfread/same solePOST只本日canonical，不预日级。

- `SF-2025-ARXIV-2511-05301` — Daily2025-11-11补Nov10；[QueStER exact-v1](https://arxiv.org/html/2511.05301v1)§3–4/Limitations必要，2+1+2=5，仅检索reward训练lexicalqueryproducer/外部索引分责。保Gaussian-v-sigmoid/量尺未齐、CE候选误负例/关键词权重、异baseline/域反退/排除生成计时与全费；未核图像素/代码/复现。完整PRE/SAVE/fullselfread/solePOST仅本日canonical，不预日级。

- `SF-2025-ARXIV-2511-04880` — Daily2025-11-11补Nov10；[DMA exact-v1](https://arxiv.org/html/2511.04880v1)§3–6必要，2+2+2=6，仅反馈粒度→retrievalteacher/policy→student近线更新链。保IPS/位置归因未齐、偏好非支持/蒸馏非序概率保证、judge筛后非真人满意、QA反退/P50非全SLO及全费；未核日志、实现或复现。完整PRE/SAVE/fullselfread/same solePOST只本日canonical后到，不预日级。

- `SF-2025-ARXIV-2511-04921` — Daily2025-11-11补Nov10；[AgentExpt exact-v1](https://arxiv.org/html/2511.04921v1)sole R25首次必要由writer完整消费，2+1+2=5。R40拒泛NC后仅自身description/第三方usageprofile双producer差额；保派生非适用truth、synopsis/gold/timecutoff未齐、固定池/全费。未核代码/复现；完整PRE/真实SAVE/fullselfread/same solePOST只本日canonical后到事实，不预日级。

- `SF-2025-ARXIV-2511-02919` — Daily2025-11-07补Nov06；exact-v1 §3–5/Algorithm1/Tables1–2/§7必要，2+2+2=6，passage工作集策略具体gap加深。仅rank-distance频次/cache内hubness/size priority及平均距离外库升级；保空库/零距离/漂移未闭、补入gold/容量与超参、两种has-answer分母/14M与30M冲突和全费用。不采生成正确率/80%全链速度/跨域或生产保证，硬件并发未披，未核代码或复现。实际PRE/SAVE/fullselfread/sole POST只按本日canonical后到事实，不预DAY。

- `SF-2025-ARXIV-2510-27350` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27350v1) §3–5/Eq1–5/T1–4实际必要，R71反侧复用，2+1+2=5，positive-relative筛资格/query-relative重权差额深入。保.95非真实FN、温度/尺度/人口与soup资产、无双算子独立消融/分项反退及全费，不授语义真值/普遍检索收益或净SLO。未核weights/像素/代码/复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实层，不预签。

- `SF-2025-ARXIV-2510-27261` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27261v1) §3.1–3.5实际页/patch/连通矩形接口，R52 §3–5/A/B/C/D2–4/D6必要反侧复用，2+2+2=6，父页召回-v-区域reader支持变换差额深入。保GT/pseudo分责、矩形带回未选区/坐标未闭、缩图oracle非最优、检索更慢/反退及全费，不授完整召回/像素recipe/attention单因果或服务SLO。未核像素/代码/复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实层，不预签。

- SF-2026-ARXIV-2610-41738 / SF-2026-ARXIV-2610-41407 — Nov03 author，Daily2026-11-03/BJTNov2；exact-v1必要Source R22–24有效，R45 actualowner核具体gap、root七原双锚lease后仅两段与本人note真实SAVE；保canonical采用限定/直接反侧与全费，不采无损/全局最优/生产SLO。作者SAVE后完整自读新增与双侧，待sole-reader唯一actualPOST，不预完成或重复PRE。

- `SF-2026-ARXIV-2610-40454` — Daily2026-10-31/Oct30，2+2+2=6；root R53实际读exact-v1采用核心/评价/直接反侧，当窗v1/currentnotice/公开组核；作者复用有效必要，仅actualowner具体差额深入。人口/信息权限、全费与旧分支近正文，不授质量/安全/SLO或领域操作；未核源码/复现。root窄授后真实SAVE，作者完整新增/直接双侧/本人note自读后一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-38854` — Daily2026-10-31/Oct30，2+2+2=6；root R55实际读exact-v1核心/评价及直接反侧、本日currentabs/notice/Fri30已核；作者复用必要，仅所报actualowner差额深入。正文保标签/评价人口/完整费用和原路径，不授普遍质量、安全或SLO，未核源码/复现。root窄授真实SAVE后，作者完整新增/直接双侧/本人note自读后交一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-38404` — Daily2026-10-31/Oct30，2+2+2=6；root R55实际读exact-v1核心/评价及直接反侧、本日currentabs/notice/Fri30已核；作者复用必要，仅所报actualowner差额深入。正文保标签/评价人口/完整费用和原路径，不授普遍质量、安全或SLO，未核源码/复现。root窄授真实SAVE后，作者完整新增/直接双侧/本人note自读后交一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-39519` — Daily2026-10-31/Oct30，2+1+2=5；root R55实际读exact-v1核心/评价及直接反侧、本日currentabs/notice/Fri30已核；作者复用必要，仅所报actualowner差额深入。正文保标签/评价人口/完整费用和原路径，不授普遍质量、安全或SLO，未核源码/复现。root窄授真实SAVE后，作者完整新增/直接双侧/本人note自读后交一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-40122` — Daily2026-10-31/Oct30，2+1+2=5；root R53实际读exact-v1 §2/3 mainsetting/4.3–4.4支持/直接反侧、uniquev1/currentnotice/Fri30核，作者复用必要。仅curated同文远段正例/contrastive信号差额深入，随机同doc反退、复合目标非单因果/五encoder十decoder与全费近正文；未采用AppendixA理想定理、未核实现/复现。依root窄授SAVE，完整新增/直接双侧/本人note自读后一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-40966` — Daily2026-11-03窗Nov2；[exact-v1](https://arxiv.org/html/2610.40966v1)必要核心/评价/直接反侧，3+2+3=8，具体差额加深。sole reader R11 Source/R17 actualowner通过，root仅授指定双锚两段及本注。只采gold ID与内容支持分验、同pool排名逆转；judge非真值/排除人口与全费；未核代码或复现，实际POST另据本日REVIEW，不预DAY。

- `SF-2026-ARXIV-2610-42128` — Daily2026-11-03，exact-v1必要来源经sole reader通过；原NC只覆盖集合readout/预算反侧，actual owner复核发现核心动态item坐标监督未承载，撤NC后root授MVP07485后/15482前窄位。只补固定学生scores与teacherforce剩余候选反馈接口，未复现/不签完整倍率；SAVE自读→唯一actual POST见本日canonical，不预签。

- `SF-2025-ARXIV-2510-24120`，Daily2025-10-30补Oct29，2+1+2=5；exact-v1 §3/4/AppA必要R149；限全库concept-v-core昂贵KG构建/双路回原文和共同预算，保centrality非truth、默认80%core省29%与20%core省80%不可拼、HotpotF1反侧/其他指标输旧法、小验证corpus/五run无CI与全费用。未核全图像素/源码/复现，不授企业规模/无损完整/总SLO；完整PRE/SAVE/自读/唯一POST据实际后到层。

- `SF-2025-ARXIV-2510-24652`，Daily2025-10-30补Oct29，2+1+2=5；exact-v1 §3–6/AppA/B/D–I必要，R75；仅当前候选重评contrastive标签/consumer身份与固定索引消费边界，旧SiDR不重算首创，保阈值重叠未闭/迁移反退/索引对照混杂及全费用，不采完整recipe/无偏或跨任务无监督保证；未核全J/K/图像素/代码/复现，currentv2不倒填。PRE/SAVE/完整自读/唯一POST只本日实际后到层。

- `SF-2026-ARXIV-2610-37176` — Daily2026-10-29；[exact-v1](https://arxiv.org/html/2610.37176v1) §3.1–3.2/4–5，2+2+2=6，采用接口深入。采用adjacency-list-aligned lossless codec与ID/vector共同重排；保offline费、codec负面、index/ANN/semantic分责与生产观察边界；root必要层/actualowner与完整PRE通过，R14实际完整新增/双侧/本人注POST通过。未核代码/复现。

- `SF-2026-ARXIV-2606-25656`：Daily 2026-06-26 补 Jun25；v1 §3–5/Algorithm1/T1–3/B/T4–5/C关键反侧/D，2+1+2=5。仅去重 state 与 inner-batch 观察反馈分责，保同 cap 反退、非等全费、T2–T5 口径未闭、实体选择非 faithfulness、单模型单集；未核代码或复现。root R12 首次 Source/actual owner/逐字 PRE 通过，实际 POST 待核。

- `SF-2026-ARXIV-2606-21649`：Daily2026-06-24补Jun23；作者§21直接复用同日唯一必要Source与root R47实际owner/逐字PRE，2+1+2=5。仅本段具体接口，关键反侧、评价人口与完整费用均近文；未核代码或复现。实际SAVE和完整邻接自读后交sole reader actualPOST，不预签DAY。

- `SF-2026-ARXIV-2606-19960` — Jun20补Jun19；A2 Stellar exact-v1 III–VII/式3–11/Alg1/TII–V必要复用，2+2+2=6。仅sparse候选共现→多token磁盘布局→cost-aware full/specific加载；保top100漏召回、BCA最后reassign非严格capacity、fusion/小集QColPali反侧、94query/400k人工清理人口及双encoder/离线全费。988MB/110ms未清query编码/model/cache/disk/dtype及并发边界，不授全请求150×或SLO；未核artifact/复现。root§142实际独核完整稿/两侧并授本窄位后，作者按批准稿真实保存；独立POST仅以后到实际记录生效。

- `SF-2026-ARXIV-2606-19692` — Jun20恢复；exact-v1 §2–11/Alg1–2/T2–8与§13必要安全域已读，复用原准入/分值/日期层。仅纠正本家族正文与trace中θ/τ、删除refill及未实现provenance联合策略归因；保自然hub FP、HotFlip五seed残余、e5/tight-domain反侧、ANN翻转与单机/并发代价，不授一般RAG安全。未取得upon-request代码数据、未复现；root§134独立PRE及窄授，实际SAVE/完整自读/非writer POST仅据本日canonical后到事实，不由本注预签。

- `SF-2025-ARXIV-2510-22210` - Daily2025-10-29补Oct28；[exact-v1](https://arxiv.org/html/2510.22210v1)，必要方法/支持/直接反侧见本日EVIDENCE或sole reader记录。新增LSP定义/引用作为chunk边界producer，不把已有结构切分泛称足够；最终测试正确性保持独立。 未核实现或复现；PRE/真实SAVE/自读/actualPOST仅本日canonical后到记录，不由本注预签。

本人注：`SF-2025-ARXIV-2510-18204` — Locke，Daily2025-10-23补Oct22；writer exact-v1 §2.1–2.2支持，reader R12 §3.1/3.5/B.3关键反侧，2+1+2=5，抽象指南/依赖slice双载荷与多facet消费者差额深入。保总结漏信息、SecurePass同sample交集/非全输入安全、反馈工具非truth及多draft/调用全费；未核实现/复现。PRE/SAVE/全自读/sole actualPOST仅本日实际层。

- `SF-2026-ARXIV-2606-19719` — Jun20补Jun19；消费sole§17唯一必要§2–5/AppD/F及中心反侧，作者actual Ch76受影响semantic-body/trace和完整两肩已读。3+2+2=7；仅纠正实际正文，保GT-pair与selected-top1 valid-fire的对象分责，撤去未闭calibration decomposition/CRR正面采用；严格单调不变与finite-grid解释待unique-threshold核，中心H不进入Books。原旧日期/身份保留，未核artifact/复现；完整PRE按sole§19实际层，SAVE后selfread与actualPOST据本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-15683` — Daily2025-10-21补Oct20；writer首次exact-v1 III/IV setup/T1/V–VII，Lorentz R16 key，2+1+2=5，retrieval expert训练/推理模式与索引资格差额深入。明确TOP1/ALL两variant、ALL收益与费用不回签TOP1；保大Contriever反退、单seed42与不同epoch预算、100k docs非per-query计算。未核实现/复现，不授同预算普胜或生产SLO。

- `SF-2025-ARXIV-2510-15191` — Daily2025-10-21补Oct20；Lorentz首次exact-v1§3.1.2–3.2.4/4.1.1/4.2/4.3，writer核§3.2.3/4.3，2+1+2=5，仅结构再消费的训练接口深入。保同模型EM非独立事实、7K+7K与局部1000采样、lambda .3反退和reinference全费；不采用§3.3因果理论或通用充分性，未核实现/复现。

- `SF-2025-ARXIV-2510-13329` — Banach，Daily2025-10-17补Oct16；writer exact-v1 §3–4/A3–4与Hegel R28必要复用，2+2+2=6，仅离线passage资产/候选contextualization与原query consumer差额深入。保trainTop20强补gold/test无oracle、localID超20与Top50仍退、MSMARCO多positive对onepositive、126M16layer/A100batch1/29.33qps非全服务及建库训练全费；未核实现/复现，不授candidateinvariant/充分检索，完整PRE/SAVE/自读/solePOST据canonical。

- `SF-2025-ARXIV-2510-13614` — Banach，Daily2025-10-17补Oct16；writer exact-v1 §3–5/B.2–3及Hegel R35含D完整设置一次采用，2+2+2=6，仅time-monotonic segments/temporal-first-topW/typed-memory消费支持差额深入。保非单调任务排除风险、LLMverified非truth、去tree64.2→58.3文字方向冲突、Turbo与主4omini分人口/外部baseline非同harness、Hits@1非recall及全建图/更新费；D长case截段未采，不授全局充分性/全链低延迟/持续自改或实现复现，完整PRE/SAVE/自读/solePOST按canonical。

- `SF-2025-ARXIV-2510-13590` — Daily2025-10-17补Oct16；R3唯一必要exact-v1 S3–6，2+2+2=6，仅时间事实/派生summary失效域与新旧query分验差额深入。保ECT-QA480文档/24公司/384+96、1,105与1,005计数冲突、GPT4omini制备/评价非独立truth、generic关闭时间过滤及全费；不授完整原子/删除传播、所有GraphRAG重建或SLO，未核代码/复现，PRE/SAVE/完整自读/solePOST只据canonical。

本人注：`SF-2025-ARXIV-2510-13975` — Schrodinger采用；Galileo首次必要R5，exact-v1 §4–5/Limitations，2+2+2=6，仅中间态→阶段归因提案/独立干预差额。保406/377人工与57.8%stage/40.3%type、self-consistency非正确、两数据集/组合干预及全费；未核实现/复现，实际层见本日canonical。

本人注：`SF-2025-ARXIV-2510-14252` — Schrodinger采用；Galileo首次必要R5，exact-v1 §3–4，2+2+2=6，仅派生层级memory的多路径选样/蒸馏与索引合同差额。保teacher/probability代理、Gaussian/无偏/归一假设、OmniEval域差和全费，不采普遍概率优越/事实完整；未核实现/复现，实际层见本日canonical。

本人注：`SF-2025-ARXIV-2510-14271` — Schrodinger采用；Galileo首次必要R5，exact-v1 §4–5，2+2+2=6，仅entity merge/link与triple过滤身份差额。保随机canonical/描述摘要、LLMpairwise非truth、HippoRAG反侧及全费，不采所有GraphRAG增益必来自ER；未核实现/复现，实际层见本日canonical。

本人注：`SF-2025-ARXIV-2510-14032` — Schrodinger采用；Galileo首次必要R7，exact-v1 §3–4/AppendixD，2+2+2=6，仅clip identity/实体图与结构子问验证差额。保字幕/描述有损、1fps/64frame/top20→5、共同LVLM反侧和离线/在线全费，不采时序因果/完整召回/通用净速；未核实现/复现，实际层见本日canonical。

- `SF-2026-ARXIV-2606-15482` — Daily2026-06-17补Jun16；exact-v1 §2.2/3/Alg1/3.1/Thm3.1与Prop3.2条件/4/T1–3/5/H/T6有限必要，原2+1+2=5，仅candidategraph迭代length预过滤→原reranker差额深入。保dissimilarity incidence/单位length/相对cutoff分责、理想图非任意语义、multihope/阈值/encoder反退、10query慢于baseline与全费，不授收敛soundness/无噪或净SLO；未核C/D证明/全E–F/图像素/实现或复现。root§114有限必要/actualowner/完整三件PRE通过，作者已真实SAVE并完整自读，root§116唯一实际完整POST通过，窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2606-16661` — Daily2026-06-17补Jun16；exact-v1 §4/5/6.1–6.7/T2–4/7必要，原2+1+2=5，仅相对主块门槛/邻块相关与连续性资格差额深入。保非零罚非普遍scaleinvariance、召回反退/续行与非相邻缺口、合成/有限人工人口和单域生成/allfee，不授zero-regret/生产SLO。未核repo/图像素/复现；root§89完整必要/actualowner/原三件PRE通过；作者已真实SAVE并完整自读，root§91唯一实际完整POST通过，窄位生效释放，不预DAY。

- `SF-2025-ARXIV-2510-06780` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.06780v1)，2+1+2=5，作者A91唯一必要S3–5/T1–4/S7/A1–2/A5，Jason R113限定采用通过。仅递归elicitation停止/集合稳定/事实支持分责，不冒consolidation或内部知识完备。保三topic各10/语言7/10自然停、96h人工截断、terminated-only model人口、encoder/翻译改变、nearest多对一/交集换分母与n−20强桥不采。API约$80含trial非HPC/人核总费，local1–8 H100/A100配置分开/precision batch SLO ND；全部遍历/嵌入/事实及RAG回归费。不采稳定即真或开放域终止，未核代码/像素/复现；actual落实仅本日canonical后到层。

- `SF-2026-ARXIV-2610-33768` — Daily2026-10-28；SkillQR exact-v1 §3/4.1–4.3/5.1–5.2/Limits/B/C1–2必要，1+2+2=5。只corpus-derived表达策略/route+top5PRF+原query差额；保同14B proposer/judge、≤3round/5skill/cluster coverage非事实、722 skill-sensitive筛人口/全候选gold oracle与离线calibration非live、noPRF控制及局部退/10cap退。H100 mining排embedding/clustering/init、240query rewrite时间非E2E/非等效；不采R2MED域迁移或净全费，未核代码/运行。唯一necessary/actual owner/PRE通过，SAVE/POST见本日原记录。

- `SF-2026-ARXIV-2610-34294` — Daily2026-10-28；exact-v1 §3/4.1–4.3/4.5–4.8/5/D–F必要，2+2+2=6，安全采用域深入。只采fact-support/poison数量不等stance组成及target/neutral可用边界；con-side反序有限，保rank20/50预算、42topics210q/588合成/252供给sources人审、6fold classifier、CleanA历史backend/无等效界与judge有限人审。分类/GPU延迟与另跑remote生成只scale比，未披露硬件型号/全费不外推SLO；未运行。唯一必要/actual owner/PRE通过，SAVE/POST见本日原记录。

- `SF-2026-ARXIV-2610-32851` — `live1027_china`，Daily2026-10-27补Oct26；[exact-v1](https://arxiv.org/html/2610.32851v1)Design/Deployment/Boundaryconditions采用所需必要，R102评分2+1+2=5。仅producer已知artifact namespace→ID约束候选分支；保placement未独测/intent错失、LLM扩大仅候选恢复且非ACL、单estate/实践者乐观、accuracy+wideningrate未完成/无latency测量，codingagent/完整serving未来设计不冒部署。未核私有实现/全图像素或运行复现；原三件PRE/SAVE/selfread/solePOST按实际后到，不预签。

- `SF-2026-ARXIV-2610-32608` — `live1027_china`，Daily2026-10-27补Oct26；[exact-v1](https://arxiv.org/html/2610.32608v1)§3–5路由/过滤/排名与稀疏零分直接反侧必要，R102评分2+1+2=5。仅controlling-role/estimatedscope与oraclefilter分责，保22card共编/无untouchedsplit、168post-audit定向依赖例非总体率、6card只excerpt/法律阿语未独核、warm单host/无生成SLO；回退为项目推导非已验防线。未核附件code或运行复现；原三件PRE/SAVE/selfread/solePOST按实际后到，不预签。

- `SF-2026-ARXIV-2610-32336` — `live1027_china`，Daily2026-10-27补Oct26；[exact-v1](https://arxiv.org/html/2610.32336v1)§3–4/§5.2/§6–7及A训练隔离、B融合反侧的必要，Methods前2+1+2=5。仅同encoder/pool的alone-last与三类残差诊断；保fine-tuned排序反转、gold删词/填充仅离线、dilution量有分数自耦、UniPool调权重/训练见nongold库非inductive、检索非execution与全费用未证，不采普适模块映射/生产SLO。未核全部附录/实现/运行复现；原三件PRE/SAVE/selfread/solePOST按实际后到，不预签。

- `SF-2026-ARXIV-2610-32318` — `live1027_china`，Daily2026-10-27补Oct26；[exact-v1](https://arxiv.org/html/2610.32318v1)§3–4及§5/6/7关键对照必要，R81前评分2+1+2=5。仅ranking/absolute calibration/cutoff消费资格分验，保同骨干非同data/objective/总费、一次自训/27B tie且calibration有用、question与base-rate迁移、unjudged作负例/有限TREC，不采RLCD无效或全系统排行。未核全表/外部实现/训练复现；原三件PRE/SAVE/selfread/solePOST按本日实际后到，不预签。

- `SF-2025-ARXIV-2510-05691` — Cicero，Daily2025-10-09补Oct08BJT；[DecEx-RAG exact-v1](https://arxiv.org/html/2510.05691v1)R281唯一首次必要§2–4/T1–2/限制/A1–2及DPO式一次采用，2+2+2=6，仅decision/execution双producer与离线终答MC过程偏好深入。保中间错可高奖/局部剪枝、复杂度文字与印式冲突、teacher/人口与5.51x仅expansion、反退及全费，不采逐步truth/最优链或部署6x。未核全prompt/像素/代码或训练检索复现；PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-06606` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.06606v1)，2+1+2=5，Jason R23唯一必要直接复用，仅FIM粒度/本地prefix/左截断的实际消费集合差额。保Python/Kotlin排序非统一、public chunk .56>method .54/私公人口不同、未固定fitcontext不授recency因果、chrF非执行/K非tokens与全费。未核实现复现；PRE/SAVE/自读/solePOST据实际后到，不预签。 Jason R39整体PRE、A30真实SAVE/完整自读/QA与R40唯一actualPOST已通过，本窄位释放；仅同步既成行政态。

- `SF-2025-ARXIV-2510-06820` — Daily2025-10-10补Oct09BJT；[exact-v1](https://arxiv.org/html/2510.06820v1)，2+2+2=6，Jason R57唯一必要3–6/A/B直接采用，不二Methods。仅离线query-independent视觉压缩/在线jointconsumer；保LM亦训练、top10漏项、Flickr局部反退、12/14M与negative/loss recipe未闭、A6000 batch64 joint计时vs评估32及全cache/teacher/检索费，不采任意分辨率无损或完整RAG净速。precision/SLO未披，未核图像素/源码或复现；完整PRE/SAVE/selfread/solePOST仅实际后到，不预签。

- `SF-2025-ARXIV-2510-05759` — Cicero，Daily2025-10-09补Oct08BJT；[OneVision exact-v1](https://arxiv.org/html/2510.05759v1)A136首次必要§3全/Eq1–12/§4.1–4.3决定域/T1/3/4、4.4/5撤回依赖隔离，2+2+2=6，仅offline浅层对齐/深层区分与ANN-v-ARconsumer深入。保原v2撤回说明影响全部online结论/后版不回修、code碰撞/统计漂移/筛选人口、局部recall反退与全费，不采在线收益/通用净速或完整recipe。未核图像素/代码/原生产日志或复现，v1不冒整版撤回；PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。
- `SF-2025-ARXIV-2510-06217` — Cicero，Daily2025-10-09补Oct08BJT；[TaTToo exact-v1](https://arxiv.org/html/2510.06217v1)R192唯一首次必要§3–5/T1–3/AppB–E/D完整proof/F1–2/T4–5/G一次采用，2+2+2=6，仅三错误标签/toolrationale训PRM→固定actor选择消费深入。保训练gold权限/工具非schema语义、更新与score人口未闭、方差/covariance零终局反例、理论号翻与表均值/λtool反侧和全费，不采正收益下界/全部加益或真实安全。未核全部case/图prompt像素/外部实现或工具训练复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-05363` — Cicero，Daily2025-10-09补Oct08BJT；[MHA-RAG exact-v1](https://arxiv.org/abs/2510.05363v1)R116唯一首必要恢复PDF pp3–8/10/14–17必要一次复用，2+1+2=5，只通用exemplar set→H softtokens consumer差额深入，不引科学/医疗应用。保固定同组K/V置换条件、K1退化/原文回插另接口、小数学人口/Qwen反退、F4含特定encoder非全E2E及全部训练检索费，不采知识无损/10倍净速或普遍顺序不变。未核全图像素/代码/训练复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-05774` — Cicero，Daily2025-10-09补Oct08BJT；[ConstraintLLM exact-v1](https://arxiv.org/html/2510.05774v1)A34有效最小决定/A70作者必要补足，2+1+2=5，constraint-set key与修复shortlist/rerank差额深入。保set非完整语义、emptyunion/test选择资格、SFTCoT反退/引用baseline、713vs731与全抽取制库调用费，不采solver即原意、完整recipe或工业SLO。未核全图像素/代码/训练与求解复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-05309` — Cicero，Daily2025-10-09补Oct08BJT；[GammaMixtures exact-v1](https://arxiv.org/html/2510.05309v1)A22有效决定层与R102唯一必要补层一次复用，2+1+2=5，固定query/corpus score-law及tail consumer差额深入。保q非必μ、各firstquery/100K人口、截断normalizer与ECM边界/符号未闭及全费，不采普遍gamma/真实topic、完整solver或检索净速。未核图像素/代码/拟合复现，PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-04506` — Arendt，Daily2025-10-08补Oct07；原2+2+2=6，作者A92/root R94 exact-v1 S3–5/AppA/真Alg1必要足。只rationale生成→masked mean表示→相似度reward→producer更新与检索/生成双目标身份；保全有效分支common负例/hard抵消、混合截断gate分责/Alg1冲突、仅positive显式policy credit、cosine/log概率桥与收敛未闭、STS/生成反退及全部生成/重编码/训练/索引费。不采完整hard归因/稳定或净速，未核代码/像素/复现；root R97整体PRE、作者A98真实SAVE/fullselfread、R100唯一actualPOST通过，具体窄位释放，非DAY。

- `SF-2025-ARXIV-2510-02745` — Meitner，Daily2025-10-07补Oct06；[Retrv-R1 exact-v1](https://arxiv.org/html/2510.02745v1)§3–4/T1–8/A1/B/D必要由Boole R145唯一首次必要，作者只actualowner；2+2+2=6，两短表示/idx触发原feature consumer差额深入。保pool漏项/query依赖、GT教师/host与ranking未闭、质量/inspection非硬token预算反侧及全费，不授无损/完整recipe/统一净速或事实安全；未核像素/code/复现。PRE/SAVE/POST仅本日canonical实际层。

- `SF-2025-ARXIV-2510-02774` — Meitner，Daily2025-10-07补Oct06；[GRNND exact-v1](https://arxiv.org/html/2510.02774v1)§2–4/Alg1–6/Fig5–9直接caption与反侧必要，2+1+2=5，传播顺序/固定候选buffer与并发consumer差额深入。保跨warp写入未闭、top反边非均匀采样、质量匹配/维度口径及全费，不采确定性无锁正确、普适倍速/在线一致性或SLO；未核像素/外部代码/复现。PRE/SAVE/POST仅本日canonical实际层。

- `SF-2025-ARXIV-2510-04392` — Arendt，Daily2025-10-08补Oct07；原2+2+2=6，exact-v1 §2–3/A.2–3/T6–10必要深入。只三层改写一致性与跨改写reward/独立truth分责；保BLEU非语义真值/未自动对称、均值不偏非归一policy-gradient证明、ELI5改写输入正文/附录张力未闭、固定检索与SFT反侧及全费。不授安全可靠/全pipeline无GT；未核全prompt/图像素/代码或复现，root R21修正整体PRE/窄授通过，作者真实SAVE/fullselfread后root R26唯一actualPOST通过，指定窄位释放；仅同步既成状态，不预DAY。

- `SF-2025-ARXIV-2510-02657` — Meitner，Daily2025-10-07补Oct06；[Less LLM, More Documents exact-v1](https://arxiv.org/html/2510.02657v1)§3–6/T1–2/反序阈值表必要，2+2+2=6，固定reader预算下corpus×generator选择差额深入。保局部random shard/逆序内容混杂、n*取任一指标而F1阈值另有口径、CB/coverage不同人口、词串非EM上界和全索引/生成费；不采utilization因果、size-invariant单调或普遍净省费。未核曲线像素/代码/复现；PRE/SAVE/POST仅本日canonical实际层，不预签。

- `SF-2025-ARXIV-2510-00276`：Daily2025-10-03补Oct02；[SafePassage exact-v1](https://arxiv.org/html/2510.00276v1#S3)，2+1+2=5/规范化字段-context-原span-语义支持具体gap深入。只采局部字符定位与独立支持分责；保M/L非整段覆盖/唯一位置、过滤非召回、标注/评价人口与silver适配、P/R反侧及全部抽取/对齐/训练/核验费，不授现实truth、通用85%减幻觉或精确倍速。未核图曲线像素/prompts/代码或复现。R25原分/日门复用；root R89必要/actualowner/整体PRE与窄授通过，真实SAVE/fullselfread后root R91唯一actualPOST通过、指定窄位释放；仅行政同步既成，不授DAY。

- `SF-2025-ARXIV-2510-00671`：Daily2025-10-03补Oct02；[MILCO exact-v1](https://arxiv.org/html/2510.00671v1#S3)，2+1+3=6/双词法视图匹配具体gap深入。仅English公共坐标与原语言加权拼写分责；保SAP bitext监督/有限组KD、alias/稀疏权重与namespace未闭、MIRACL/MLDR/MTEB/NeuCLIR反侧、A8正则冲突及全teacher/训练/重索引/查询费，不授全语言胜、可读即truth或非零率即SLO。未核全部pruning/BEIR/语言附件、图像素、代码或复现。R25原分/日门复用；root R82必要/actualowner/整体PRE与本次窄授通过，真实SAVE/fullselfread后root R87唯一actualPOST通过，指定窄位释放；本尾仅行政同步，不预DAY。

- `SF-2025-ARXIV-2510-00137`：Daily2025-10-03补Oct02；[MW exact-v1](https://arxiv.org/html/2510.00137v1#S3)，2+1+2=5/跨query训练与阈值具体gap深入。直接采用root R74首次必要，只排序行偏移/跨行margin与校准资格分责；保single-query Lemma1反例、BCE/AUC非单调、batch负例/gradient尺度、T1平均错列与任务反侧/额外训练费，不授全称AoC界/全任务胜/生产阈值或truth。未核代码/训练索引或复现，作者不第二Methods。R25原分/日门复用；root R74必要与R81 actualowner/整体PRE及本次窄授通过，真实SAVE/fullselfread后root R84唯一actualPOST通过，指定窄位释放；本尾仅行政同步，不预DAY。

- `SF-2026-ARXIV-2606-14127` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.14127v1)§3–7/式1–4/T1–4与A–D/Alg1必要，3+2+3=8，reward消费者/phasepair与cap/近线发布边界差额深入。保同ranker非intent真值、严格gate/flatdelta未闭、nextweek与source升级、有限AB人口和全部reward/cache费，不授neverworse/完整私有recipe或CTR保证；未核代码/复现。作者唯一首备，jun16_review§76必要/actualowner/原完整段PRE通过并窄授，作者已真实SAVE，jun16_review§77已实际读回完整新增/两肩/本人trueH2注并soleactualPOST通过，窄位释放；本注仅行政同步既成结果，不预DAY。

- `SF-2026-ARXIV-2606-13533` — Daily2026-06-13补Jun12；2+2+2=6；exact-v1§3/4.1–4.6/T3–8/5必要实际读；仅预留namespace-训练routing-部署dictionary/item绑定分责，保代表选择/beam一对多与容量、syntheticIHRvsIAR/BM25反侧、数小时刷新与全费，不采hardrouting/所有query或全部业务等效、零维护SLO，未核pixels/code/复现。root§104必要/actualowner/原两段PRE通过，按13273第二完整段后/23388前窄授真实保存；§106唯一实际POST通过，窄位生效释放，非日级验收。

- `SF-2026-ARXIV-2606-13204` — Daily2026-06-13补Jun12；2+2+2=6；root§90 exact-v1§3–6/Limits/B/G/H唯一必要复用；仅coverage/compatibility独立编码与Seq池内/Union候选分责，保过滤人口/recall反退、非谓词/授权、20queryprobe/费用不作全RAG保证，不采zeroerror或SLO，未核pixels/code/复现。root§104必要对应/actualowner/原两段PRE通过，按09185第二完整段后/29464前窄授真实保存；§106唯一实际POST通过，窄位生效释放，非日级验收。

- `SF-2026-ARXIV-2606-13141` — Daily2026-06-13补Jun12；2+2+2=6；exact-v1§3–5/6.1–6.2/T1–5/A1/D开篇+D1/D3/D4必要实际读；仅chunk/configtag的召回-重排-生成交接，保仅已召回view、max分非校准/全局最优、单证据筛选/人审人口与在线排离线全费，不授通用唯一证据/生产SLO，未核pixels/code/复现。root§101必要/actualowner/原两段PRE通过；按调整窄位2506.22900完整段marker后/2605.04962首段前真实保存，§103唯一实际POST通过，窄位生效释放，非日级验收。

- `SF-2026-ARXIV-2606-12903` — Daily2026-06-13补Jun12；2+2+2=6；root§67 exact-v1§3–7唯一必要首备，作者直接采用；仅template线索/extraction候选与assembly分验，保naturalized100vs300人口、privilegedoracle/lexical非truth、同源记录和全部费，不采通用防幻觉/真实检索泛化或硬件净费，未核pixels/code/复现。root§76必要/actualowner/逐字两段PRE通过，按窄授真实保存；root§77唯一真实POST通过，指定窄位释放；仅行政同步既成，不预日级。

- `SF-2026-ARXIV-2606-11700` — Daily2026-06-12补Jun11，supp_jun12；[exact-v1](https://arxiv.org/html/2606.11700v1)，2+2+2=6。B4本项限定必要/直接反侧/actualowner，按原唯一两段及全部成本/退路，不授普遍因果、无损、生产SLO或安全；未核代码/复现。唯一非writer jun12_review_finish §75必要/实际owner/原稿PRE通过并窄授，作者真实SAVE及新增/完整两侧/本人注自读完成，唯一非writer jun12_review_finish §76已实际完整新增/两侧/本人注POST通过，精确窄位释放；仅行政同步既成结果，非DAY授权。

- `SF-2026-ARXIV-2606-11864` — supp_jun12，Daily2026-06-12补Jun11；exact-v1§3/4/Limitations必要，2+1+2=5，pre-change repo-state与edit/support qrels差额深入。合并索引仍逐query commit过滤，不采跨级唯一因果、标签完备、end-to-end patch正确或生产收益；agent投票/allowlist不代真值，全部造库/过滤/标注与回归计费。root§23必要/actualowner/原两段PRE通过授唯一窄位；作者真实保存并完整自读后，root唯一§25实际POST通过/窄位释放；本注仅同步事实，不授DAY。未核实现/复现。

- `SF-2026-ARXIV-2606-10759` — Daily2026-06-11补Jun10；[exact-v1](https://arxiv.org/html/2606.10759v1)§2/3.1–3.2/4/5/Limit/C2/D3–4/F1由reader§48首备，作者实际采用并实读Ch76，2+1+2=5。只跨querydoc与请求内querycache资格/窄交互带，保遮挡反侧、显式适配/质量退步和全部cache费，不采预cachedonline为全链或任意免训。未核实现/复现；reader§57必要/actualowner/唯一PRE通过并依root委托窄授后已真实保存，reader§60唯一实际完整新增/两侧/本人注POST通过，指定窄位生效释放，不预DAY。

- `SF-2025-ARXIV-2509-25919` — Daily2025-10-02补Oct01；[StorInfer exact-v1](https://arxiv.org/html/2509.25919v1)§3–4/T1–2，2+1+2=5。root A3首次必要→Helmholtz R4实际采用。仅corpus问答预生成/去重覆盖与lookup-generation竞速取消；保质量/阈值反退、weighted latency非真实并发E2E、离线弃样与已启动GPU/取消/索引存储全费，不授严格无损、生产SLO或相似即授权。未核实现/复现；R22原稿通过后真实保存，Helmholtz R27实际写后通过，指定段与本人注已生效释放。本尾只同步既成结果，不第三审阅或授整日完成。

- `SF-2026-ARXIV-2606-07502` — Daily2026-06-09补Jun08；[exact-v1](https://arxiv.org/html/2606.07502v1) §3–5必要与A/B；2+1+2=5，只unembedding中谱sentence读出与投影后等距，拒B错把VVᵀ当I/原距离无损，保proxy/检索子集/谱窗、非理论上界及索引全费，不授语义因果或真实提速。 root §32必要/actualowner/唯一稿实际通过授窄位；作者真实SAVE待唯一非writer POST，未核实现或复现，不授DAY。

- `SF-2026-ARXIV-2606-07218` — Daily2026-06-09补Jun08；[exact-v1](https://arxiv.org/html/2606.07218v1) §IV–VI及VII/VIII固定substrate/Hotpot/feature直接反侧，只共享bridge高阶key映回passage value；保extractor confidence非事实、top候选dev非全库召回/部署、controller不全归结构proxy。2+1+2=5、具体gap深入；未核实现/复现，全费与回退近正文。root SUP_REVIEW §19实际必要/date/actual owner/完整两侧及literal通过并授本单段+注；作者真实SAVE，待完整自读及唯一实际POST，不授DAY。

- `SF-2026-ARXIV-2606-06880` — Daily2026-06-09补Jun08；[exact-v1](https://arxiv.org/html/2606.06880v1) §3–5及§8，只retrieval物化可重探外置集合/TOC原文接口；保monotonic union非总≤K、100queries/单域/不等budget/缺第四角、1M无TOC与低API费可能超时，不授ACL/无遗漏。2+1+2=5、具体gap深入；未核实现/复现，全费与回退近正文。root SUP_REVIEW §19实际必要/date/actual owner/完整两侧及literal通过并授本单段+注；作者真实SAVE，待完整自读及唯一实际POST，不授DAY。

- `SF-2026-ARXIV-2606-06994` — Daily2026-06-09补Jun08；[exact-v1](https://arxiv.org/html/2606.06994v1) §4/5.4–5.6必要由root首次首备，作者实际另一角色采用SUP_REVIEW §11，不重复Methods。2+1+2=5，只监督与composition-type匹配及ranking/pair-discrimination分验，ROC-AUC非概率calibration；保单backbone/seed/NP规则人口及全费，不授only-if定理。Table5 relational下降、modal/privative未明显获益，不混作全部损伤。作者已真实保存并完整自读新增、直接完整两侧及自身H2注；root SUP_REVIEW §15唯一非writer实际POST已通过，指定窄位已释放，不预DAY。

- `SF-2026-ARXIV-2606-06758` — Daily2026-06-09补Jun08；[exact-v1](https://arxiv.org/html/2606.06758v1) §3.3/4.3–4.9/6.1–6.3/8核心与8.15/10，2+2+2=6，四条件与有效分母具体gap深入。保同模型/题/score/协议、正分母有效组与无分母全体指标、raw越界、oracle非上限/ONCU非内部因果及全部制备/生成/标注成本；未核实现/复现。root SUP_REVIEW §9/10实际准入/date/必要/owner与literal通过，授本单段+注；作者已真实保存并完整自读新增、直接完整两侧及自身H2注；root SUP_REVIEW §12唯一非writer实际POST已通过，指定窄位已释放，不预DAY。

- `SF-2026-ARXIV-2606-06748` — Daily2026-06-09补Jun08；[exact-v1](https://arxiv.org/html/2606.06748v1) §III–VI/TablesII–IV及tau sweep，2+1+2=5，model-conditioned诊断反侧深入。只固定encoder/阈值/QA人口方向异质，事后test方向校正与同数据tau选择不授独立detector，保response二值化、少错误人口/单域/成本；未核实现/复现。root SUP_REVIEW §9/10实际准入/date/必要/owner与literal通过，授本单段+注；作者已真实保存并完整自读新增、直接完整两侧及自身H2注；root SUP_REVIEW §12唯一非writer实际POST已通过，指定窄位已释放，不预DAY。

- `SF-2025-ARXIV-2509-21237` — Socrates，Daily2025-09-27补Sep26；[QCG-RAG exact-v1](https://arxiv.org/html/2509.21237v1) S3–4/T1/直接caption、Limitations/A/B配置/C3judge必要，2+1+2=5。作者62→Helmholtz R59一次实际必要采用；仅syntheticQA节点/语义邻接与source membership、回原chunk消费分责，不授faithfulness/真实逻辑路径。保首500人口/同源judge、deterministic-vs-temp.7与7B/3B、k/n释义冲突、null/切片反退和全部制备/索引/在线费用，不拼运行recipe/生产SLO。未核长case/全prompt/图像素/代码或复现。本原三项已Helmholtz R64整体纯PRE通过，root本轮fresh明确独立新窄授；已按原技术稿真实保存，writer已完整自读新增/完整直接两侧及本人注，Helmholtz R68唯一actualPOST已通过，I13生效且指定窄位释放；本尾仅行政同步，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-16664` — Socrates，Daily2025-09-24补Sep23；exact-v1 §3–5/T1–4与E/F必要直接对照、H/I限制费用，作者174→Helmholtz R191一次实际采用，原2+2+2=6/日期R189有效。只B(new)/F(old)共同坐标与软Gram偏好、截维和检索组合分验；保λ0非Eq3恒等/阈值方向印式冲突不修recipe、最终s超λ、CMC/mAP及新旧域反退、配对/label与全部编码训练迁移费，不授逐pair兼容/精确保距/免费升级或SLO。未核A–D/G全附件、像素/代码或复现。作者176原三项/Helmholtz R193整体纯PRE通过，root本轮fresh明确正文/本人注独立新窄授后已真实保存，完整自读记录见本日日志；Helmholtz R196唯一actualPOST已实际通过，I28生效且指定正文/本人注窄位释放；本尾仅同步既成行政事实，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-18091` — Socrates，Daily2025-09-24补Sep23；exact-v1 S2–5/E1–21/T2–10与S7/A1/A2有限必要R88首备→作者81唯一actual采用，原2+2+2=6。只候选不入主干的召回与候选进入latentblock排序的表示/监督/消费分责；保loss共享耦合、base/block可见图未闭索引不补recipe、未曝光非负偏好truth、PA/SD统计as-of未披露、M1生产与M12离线数据预算不同、badquery/显存/latency反退及全部训练/索引/运行费。不采faithfulCoT、统一权重替所有route、GMV简单相加或安全/生产SLO；未核全attention像素/代码或复现。作者133原三项/Helmholtz R153整体纯PRE通过，root本轮fresh明确新窄授后已真实保存，完整自读记录见本日日志；Helmholtz R188唯一actualPOST已实际通过，I27生效且指定正文/本人注窄位释放；本尾仅同步既成行政事实，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-18095` — Socrates，Daily2025-09-24补Sep23；exact-v1 S3–5/A1必要，原2+2+2=6；R89首备→作者80唯一另一角色采用→R93角色闭合。仅learned多向量条数前缀/两侧预算与已存索引支持的接口；保分项反退、batch2048/1536冲突、编码/建索引排除及全部训练/迁移费用，不授逐query单调、无重编码升级或生产SLO。未核全36task附件/像素/代码或复现；作者83原三项/Helmholtz R97整体纯PRE通过，root本轮fresh明确新窄授后已真实保存，完整自读记录见本日日志；Helmholtz R176唯一actualPOST已实际通过，I15生效且指定正文/本人注窄位释放；本尾仅同步既成行政事实，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-18041` — Socrates，Daily2025-09-24补Sep23BJT；[NeuS-QA exact-v1](https://arxiv.org/html/2509.18041v1)§3–7/Alg1/Eq1–3/T1–5与A1–3必要域，作者32→Helmholtz R38一次实际采用，原2+1+2=5。仅query条件→标签trace→受限筛片→回答分责；保印时序公式/文字不等、maxaccuracy非FPR控制的两有限反例、静态caption校准迁移/短事件漏检、T4净8.77非caption9.77、筛类/扩窗/调用预算及全费，不采精确通用formalrecipe或grounding/安全保证。未核A4/5未采用人口、像素/代码/STORM或复现；作者37原三项/Helmholtz R44整体纯PRE通过，root本轮fresh明确新窄授后已真实保存，完整自读记录见本日日志；Helmholtz R167唯一actualPOST已实际通过，I6生效且指定正文/本人注窄位释放；本尾仅同步既成行政事实，不第三Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-15464` — Singer，Daily2025-09-23补Sep22；exact-v1 §3–5/T1–3/§7/A–D有限必要A242→Sartre R164通过，原2+2+2=6，仅时间限定事实到query锚点/路线consumer差额深入，写入事实归Ch77。保confidence印式非衰减/区间非真值、投票非校准、单跳反退、KG制备信息预算与全费；不授时间谓词执行/完整更新recipe或API小模型独立胜大模型。未核图像素、代码或复现。A266修后原三项经Sartre R185 purePRE/root本轮独立fresh新窄授，原技术段/standalone/本人注已按本次窄位真实保存；A280完整自读/限定检查已实成，Sartre R198本项soleactualPOST通过，I33生效/本指定位释放；本尾仅同步既成行政态，不第三Source/PRE/POST或授DAY。

- `SF-2026-ARXIV-2606-01304`：2+2+2=6；exact-v1 §2–4/Alg1必要；generated-source shortcut与entropy/aggregate balance分责、辅助detach不代真值或MI归零。 未核代码或复现。独立必要Source/owner/逐字PRE通过，root实际保存；非writer `jun03_next_reader` 已真实读取完整新增、完整直接两侧与本人注，唯一actualPOST通过（本日SUP_NEXT_REVIEW_20261024，末项R20）；本句只同步既成结果，不授完整DAY。

- `SF-2026-ARXIV-2610-31019`（Experimental）：[精确v1](https://arxiv.org/html/2610.31019v1)；必要方法、对照与反侧见[Oct24证据](../../papers/2026/10/_sources/daily-20261024/AUTHOR_C.md)。独立Source及精确PRE通过，root已实际保存，非writer实际完整写后复核通过（Oct24 REVIEW R11/R15）；未复现实验。
- `SF-2026-ARXIV-2610-30612`（Experimental）：[精确v1](https://arxiv.org/html/2610.30612v1)；必要方法、对照与反侧见[Oct24证据](../../papers/2026/10/_sources/daily-20261024/AUTHOR_C.md)。独立Source及精确PRE通过，root已实际保存，非writer实际完整写后复核通过（Oct24 REVIEW R11/R15）；未复现实验。

- `SF-2025-ARXIV-2509-12384`：精确v1必要§2/3.1–3.4/4，原2+2+2=6；198首备/reader172一次必要采用。仅CPU制备/建索引饱和/广播查询的分阶段scale差额，不采产品feature为实测、统一30GB阈值、同费加速或GPU future已成。保Polaris/固定约80GB负载、节点/worker/client联变、ANN质量/版本及波动未闭和全费；未核全产品表/图像素/实现或复现。Helmholtz184纯PRE/root新授后原三项真存完整自读，Helmholtz188唯一actual完整新增/两侧/本人注POST通过，I29生效且窄位释放；本尾仅同步既成事实，不第三正文/Source或授DAY。

- `SF-2025-ARXIV-2509-12892` — Socrates，Daily2025-09-18补Sep17；author123新技术正文必要包/Helmholtz121 exact-v1采用，原2+1+2=5，唯一Ch76可见域/目标过渡差额加深。更早card/artifact去重有效，不第三Methods/GET或复现。只采渐变可见域的受限分支，保maskrank非attentionrank、未闭执行式/人口和主附表冲突、DHNM仅本稿差额、false-negative及全部训练/翻译/两侧重编码费用，不授全量普遍collapse或旧索引兼容。原三项按root独立fresh窄授真实保存并完整自读，Helmholtz155唯一actual完整新增/完整两侧及binding/本人注POST已通过，I25生效且指定位已释放；本尾仅同步既成行政事实，不第三正文/Source/PRE/POST或授DAY。

- `SF-2025-ARXIV-2509-12610` — root，Daily2025-09-18补Sep17；author40/47首包由root一次必要采用，2+2+2=6，author51已纠正训练三层E而非仅projector。author61让出首次owner，实际Ch76 logical/physical与rerank/threshold链比较，只补共享文档表示/当前谓词proxy/模糊区复判消费分层；保oracle非truth、Alg2方向/可行性未闭、目标试次失约与全部制备费，不授精确recipe/生产SLO。未核图像素/代码或复现；reader73纯PRE后root fresh指定窄位，原三项已真实保存并完整自读，Helmholtz77唯一nonwriter实际完整新增/全部直接两侧/本人注POST通过，I13生效且窄位释放；仅同步既成结果，不第三Source或书段，不授DAY。

- `SF-2025-ARXIV-2509-12539` — author18，Daily2025-09-18补Sep17；[LEAF exact-v1](https://arxiv.org/html/2509.12539v1)§2/3.1/3.3/A/G必要，2+2+2=6，输出坐标蒸馏/两侧encoder消费差额深入。保L2非平方、teacher/data全费、BEIR分项/量化反退与误差均值非排序保证；robustness margin仅删点外推假说，CPU batch时间/size量纲及最短latency不授全链吞吐/p99，未核§3.2全附件/图全部点/实现或复现。

- `SF-2026-ARXIV-2610-29464` — Daily2026-10-23，Oct22公开；SOURCE_SYSTEM2.md V8必要exact-v1/actual owner及逐字PRE经独立oct23_live_org通过，沿原5分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立oct23_live_org已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- SF-2025-ARXIV-2509-07555 — Darwin，Daily2025-09-11补Sep10；exact-v1 §3–5/T1–2/Limitations及A/B/D/E–K必要域/T3–12，Bacon197首包→Darwin126一次必要采用，正式2+1+2=5。仅编辑atomic question粗检索→引导分解→精检索的query生产接口；保counterfactual/任一问分母、recall与答案反退、案例/回溯非truth与全部费用。不冒提示图片像素、代码或复现。唯一AGENT-RAG Ch76窄gap；Bacon202/209纯PRE及root本次fresh窄授已过，Darwin按127修后原稿真实保存；Bacon212唯一actual完整POST已通过，本轮I7生效且窄位释放；仅同步既成状态，不预DAY。

- `SF-2026-ARXIV-2610-29250` — Daily2026-10-23，Oct22公开；MODEL_SOURCE M11必要精确v1原域/反侧及actual owner和原单段PRE由独立reader具名通过，2+2+2=6。root只按此位实际保存，保原论点、全部费用与适用边界；未核完整artifact或复现。独立reader已完整核新增、直接两侧与本人源注，实际写后通过，不授DAY。

- `SF-2025-ARXIV-2509-12086` — Bernoulli，Daily2025-09-17补Sep16；Lovelace28首必要包→本人23一次非准备者实际§2–5/式1–21/Algo1–2/T1–6、PDFp7/v2对应Algo2/精确current DP103–227，2+1+2=5/唯一AGENT-RAG Ch76。只PCA连续段bit→段内balance/有限方向码接口，保概率非exact、DP印式与current实现/目标预算不同、DEEP吞吐反退/PCA排计/总驻留及全部费用。不照录全局最优/原伪码、不授80×全RAG/无损或SLO；未核全图/编译运行或复现。Lovelace31实际必要评分/owner/逐字PRE通过，root fresh仅授原一段/独立marker/本人注后Bernoulli按稿实际保存；Lovelace35唯一actual完整新增/全部直接两侧/自身注POST通过，第8实际整合生效/指定窄位释放；本注仅同步既成事实，不第三Source/书段或预DAY。

- `SF-2026-ARXIV-2610-30026` — Daily2026-10-23；[exact-v1](https://arxiv.org/html/2610.30026v1) §3–5/直接cueLOO/typing反侧必要，3+2+2=7。文字retention非salience保留，rawcue/typedhint分责，不采classifier理论ceiling/人标κ或扫描OCR保证；未核实现或复现。独立reader必要Source/actualowner/精确PRE通过；root已保存单段，独立reader实际POST已通过。

- `SF-2026-ARXIV-2610-24851` — Daily2026-10-21/Oct20；C9必要exact-v1 Source/actual owner/完整PRE由root ROOT-C9-PRE具名通过，按root既授精确窄位保存原单段/唯一marker。保原稿受限人口、直接反侧及全部费用，未核实现/复现；作者完整新增/直接完整两侧及本注自读后待唯一非writer actualPOST，不预生效/DAY。 截至本轮，唯一非writer ROOT-C8/9/10/11-POST actualPOST已实际通过并生效；上述待POST只保历史过程，不再表示当前未完。仅行政同步，不第三核正文/Source。

- `SF-2026-ARXIV-2610-24854` — Daily2026-10-21/Oct20；C8必要exact-v1 Source/actual owner/完整PRE由root ROOT-C8-PRE具名通过，按root既授精确窄位保存原单段/唯一marker。保原稿受限人口、直接反侧及全部费用，未核实现/复现；作者完整新增/直接完整两侧及本注自读后待唯一非writer actualPOST，不预生效/DAY。 截至本轮，唯一非writer ROOT-C8/9/10/11-POST actualPOST已实际通过并生效；上述待POST只保历史过程，不再表示当前未完。仅行政同步，不第三核正文/Source。

- `SF-2026-ARXIV-2610-24873` — Daily2026-10-21/Oct20；C6 exact-v1必要Source/actual owner/完整PRE由root ROOT-C6-PRE具名通过，按root既授精确窄位保存核准单段；保原稿反侧、人口及全部费用限定，不授实现/复现。作者完整新增/直接完整两侧与本注自读后，待唯一非writer actualPOST；未预生效/DAY。 截至本轮，唯一非writer ROOT-C3/4/5/6-POST actualPOST已实际通过并生效；上述待POST只保历史过程，不再表示当前未完。仅行政同步，不第三核正文/Source。

- `SF-2026-ARXIV-2610-26236` — Daily2026-10-21；exact-v1 §3–5/Limitations必要域，2+1+2=5。只context uptake的跨问题/跨turn范围校准，不采suffix攻击串；保假context/正确prior、model-specific与turn1条件分母、Gemma反侧及全部搜索/核验费，不授真实RAG风险/权重更新；未核artifact/复现。root R-A30与独立R158必要Source/actualowner/完整PRE通过，root原样保存并完整自读直接两侧/本人注，待一次非writer actualPOST，不预日级。

- `SF-2026-ARXIV-2610-25827` — Daily2026-10-21窗Oct20；[SourceClash exact-v1](https://arxiv.org/html/2610.25827v1#S4) §2–4.6/§6必要，2+1+2=5。仅固定skill的sourceconflict/valuepath诊断；保tstar完整trace后见、supportive反事实/字面atoms、局部margin非开放truth及全部费用，未核代码/复现。oct21_resume_reader R132必要Source/实际owner/完整PRE原样通过，root精确条件授权本单段/本人注；作者已实际保存并自读完整两侧，唯一reader R134 actualPOST通过并生效释放；只同步既成事实，不第三核、不授DAY。

- `SF-2026-ARXIV-2610-26831` — Daily2026-10-21窗Oct20；[AGR exact-v1](https://arxiv.org/html/2610.26831v1#S4) §2–4/§5.1–5.4，2+1+2=5。仅prefix-conditioned feature acquisition/injection接口；保训练gold/beam/trigger与observation分责、CARE相关非因果/局部反退、seed及全费用，不采用商业指标或开放RAG外推，未核代码/复现。oct21_resume_reader R60必要Source/日证/实际owner/完整PRE原样通过，root条件授本单段与本人注窄位；作者实际保存并顺读完整两侧，非writer R63 actual POST通过，窄位生效释放，不授DAY。

- `SF-2026-ARXIV-2610-28340` — Daily2026-10-22，[DeclineCraft exact-v1](https://arxiv.org/html/2610.28340v1)必要时间人口、CAR/AAR/AA、paired retrieval/thinking 与 strict/lenient 反侧，3+1+2=6，设计反证域深入。只采用 premise denial 非知识缺口认识、不同指标可异向；保参数暴露/标签/截断分母、同族/额外调用混杂与全费，不授更多检索/思考普遍有害。作者 S9/reader R112 Source/实际 owner/PRE 通过；实际写后核验见当日 REVIEW，未核实现或复现。

- `SF-2026-ARXIV-2610-26951` — Daily2026-10-22，[Evidence-based Generation exact-v1](https://arxiv.org/html/2610.26951v1)§3–5及必要 eligibility/拒答/检索干预反侧，2+2+2=6。只采用可见视图与引用资格分离、answerable/unanswerable 拒答分层及条件 all-required 上界；保 pool/预算/联合变更混杂，不授 citation 因果 faithfulness 或唯一 reader 残差归因。作者 I3/reader R87 Source/实际 owner/PRE 通过；实际写后核验见当日 REVIEW，未核实现或复现。

- `SF-2026-ARXIV-2610-27195` — Daily2026-10-22，[UIBK exact-v1](https://arxiv.org/html/2610.27195v1)§3–7/A/C必要域，2+1+2=5。只dense-slot/token单列表兼容接口，保原768 cosine近似、token/slot及同slot条件、ANN/量化另验、7.8ms慢于4.4ms和全训练/编码费，不授任意input exactness或单pass普遍提速。作者H1/reader R71必要Source/具体owner/PRE通过，actualPOST另见本日REVIEW；未核实现或复现。

- `SF-2026-ARXIV-2610-26938` — Daily2026-10-22，[GRaSP exact-v1](https://arxiv.org/html/2610.26938v1)§3–7/正式问题及WAN对照必要域，2+2+2=6，复杂度纠正受影响深入。仅预评分/抓payload前选择、partition结构与placement条件frontier；保topical质量下降、P99反侧、模拟WAN与复制乐观上界，不授合规或生产SLO。SIGIR-AP accepted/相关DOI不单独证明早公开，采用官方本窗arxiv-v1事件，不声称全球首次。作者F1/reader R53条件Source/具体owner/PRE通过，实际POST另见本日REVIEW；未核实现或复现。

- `SF-2026-ARXIV-2605-28062` — Daily2026-05-29补May28；[exact-v1](https://arxiv.org/html/2605.28062v1) §3–6/§10与AppendixA必要域，3+2+3=8。只采ranking邻域不等chronology、重训seed与temporal/non-temporal切片限定的负归因，保lexical/容量替代解释与teacher全费；不采所有时间模块无效、各slice择优editor等于单模型、retrieval即最终QA或通用速度。root必要Source/实际owner及指定开头两段窄位通过，作者已保存及本注，root已实际完整新增、完整直接两侧与本人注POST通过，指定窄位释放，未核实现或复现，不预DAY。

- `SF-2026-ARXIV-2605-21974` — Daily2026-05-23补May22；[exact-v1](https://arxiv.org/html/2605.21974v1) §3–4.6/Limit必要原证，2+2+2=6，具体长期差额加深。采用与限制、完整费用和旧路线退路均在相邻正文；未核实现或复现。独立reader R15实际Source/owner/逐字PRE通过，root授本指定一段＋本人注窄锁，作者实际保存；非writer实际POST已通过（R16），该指定窄位生效释放，不预授日级验收。

- `SF-2026-ARXIV-2605-20683`：Daily2026-05-22补查，LTC exact-v1 §3/4/Figs1–4/Table1及结论，2+1+2=5，具体query-doc先交互再中层邻token池化差额深入。保listwise文档边界、position/mask、late-light inference-only可行与激进early压缩退步，训练后的层位/比率结果不授通用最优或全部需重训；L40S/Qwen3-.6B/Mistral7B/MSMARCO/DL/BEIR有限，ArguAna BM25反侧与全费保留。root R10必要Source/date/owner及A16逐字PRE通过，本单段保存待一次真实非writer POST，未核artifact或复现。 保存态完整新增、完整直接两侧与本人注已由root真实非writer POST通过（本日SUP_REVIEW R15），指定窄位释放；前述待POST仅历史过程时态。本次仅同步既成事实，不重开Source/正文或预授DAY。

- `SF-2025-ARXIV-2509-04820` — Carson，Daily2025-09-09补Sep8；exact-v1 §3–4/T1–6/AppendixA–C必要域，2+1+2=5，组合设计反侧深入。只初始context→delete/续检消费分责，保knapsack非greedy证明、无显著性/人类认知因果、think延迟反退/拒绝分母及全费，不授普遍懒惰或法规/SLO。未核代码/复现；作者40/Zeno55必要Source/正式评分/具体owner/原逐字PRE通过，root本次新授完整05245 end-binding后/独立sufficiency decider段前唯一单段/独立marker/本人注，已按原稿实际保存，Zeno73一次实际完整新增/完整直接两侧/本人注/限定差额非writer POST通过，指定窄位即时生效释放，不等root第三核。本注仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2509-04632` — Carson，Daily2025-09-09补Sep8；Zeno50实际exact-v1 III–VI/Alg1–2/T1–3必要原域直接复用，2+1+2=5，schema producer差额深入。保3shot/GT深/外部本体、cycle与peerproxy、属性/关系反退及全费，不授无监督/全schema正确。未第三Source/核实现或复现；作者49/Zeno61正式评分/具体owner/原逐字PRE通过，root本次新授完整24366 end及独立family marker后/GraSP段前唯一单段/独立marker/本人注，已按原稿实际保存，Zeno73一次实际完整新增/完整直接两侧/本人注/限定差额非writer POST通过，指定窄位即时生效释放，不等root第三核。本注仅同步既成事实，不授DAY。

- `SF-2026-ARXIV-2605-14359` — Daily2026-05-16补May15；[exactv1](https://arxiv.org/html/2605.14359v1)§3–5/Eq3–14/T2–4/B4/C2–4，2+2+2=6。仅index复用/控制prefixsum与重建分离；保串行encoding、全expert非稀疏/主N1、timing/quality不同点、A800/3090口径与质量反侧、码本/网络/训练/ANN全费。必要Source、日期、具体owner及本文段经独立复核；作者另核A1/A2不采用泛特例/信息充分证明，未冒独核者通读全部证明。未核实现/复现。

- `SF-2026-ARXIV-2605-07210` — [DiffRetriever exact-v1](https://arxiv.org/html/2605.07210v1)，Daily2026-05-12补充。2+2+2=6；双方必要§3/4、§5.1–5.4/T2–3、§6.3–4/7与Limitations，作者另6.1–6.2。只采K-mask共享producer→dense/sparse消费，保同pass非同FLOPs、K路索引/搜索、AR cap/额外diffusion训练混杂、oracle不可部署、synthetic H100和BEIR7边界及全费，未核代码/复现。reader实际Source/owner/逐字PRE有效、root窄授权后保存，reader实际完整新增/两侧/本人注非writer POST通过，root已接纳并释放指定窄位；仅行政同步既成状态。

- `SF-2026-ARXIV-2605-04962` — Daily2026-05-08补May07；[exact-v1](https://arxiv.org/html/2605.04962v1)必要§2–5/Limitations/AppB；6分。仅query-to-row/positive-aware负例与符号资格分责，保两位小数/宽表截断、每dataset readout及无组件唯一归因；未核artifact/复现。

- `SF-2026-ARXIV-2610-22297` — [Daily2026-10-17](../../papers/2026/10/17/README.md)，必要exact-v1 Source/actual owner/最小PRE见本日REVIEW R11对应节；root已实际独核并授具名窄段与本人注。仅采用正文所述有限接口，原文冲突、直接反侧、全部费用与旧路线保留；作者已保存、自读，root实际正文/完整直接邻接/本人注POST通过。未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2610-21731` — [Daily 2026-10-17](../../papers/2026/10/17/README.md)，exact-v1 §3–6；ORG_A同名Source。采用菜单可达/open/use/claim分层，不采open因果保证或全任务恢复率；未复现，实际非作者写后复核已通过（本日REVIEW/ORG_A及root接纳）。

- `SF-2026-ARXIV-2605-00560` — Daily2026-05-05补May04；[exact-v1](https://arxiv.org/html/2605.00560v1)§3.1–3.5/Algorithm1/5.1–5.3必要反侧，2+2+2=6。仅固定池/原query teacher锚下surrogate greedy预算分配，不授UCB/regret或池外召回、答案支持与全链速度；保teacher盲点、feature/RM3/全部检索费。may05_source_tail实际必要Source/date/owner/PRE，root C22实际完整局部核并授此单段/本人注；已保存、自读完整局部，root C23实际正文/完整局部/本人注POST通过且窄lease释放，未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2605-00529` — Daily2026-05-05补May04；[exact-v1](https://arxiv.org/html/2605.00529v1)，2+2+2=6，具体owner差额深入。必要Source/date/直接反侧见唯一SUP A15；root C17实际owner完整邻接/逐字PRE通过，授单段及本人注。费用、反侧和旧分支近正文，不授普遍性能/安全/完整理论；作者已保存，root C19非writer实际正文/完整局部邻接及本人注POST通过、窄lease释放，不预签DAY；未核实现/复现。

- `SF-2026-ARXIV-2604-27599` — Daily2026-05-02补May1；v1§3–7/T1/T2，2+1+2=5，完全候选隔离/位置与loss分责差额深入。保readout首token/tie未闭、鲁棒性非1、futurepositive候选/非交互标签和nDCG反退；不采RAG已验/常数全费/严格实现保证，未核代码/复现。reader R52必要Source/owner/逐字PRE通过；root保存本段及本人注，reader R53实际保存正文/完整邻接/本人注POST通过；root行政同步并读回，不授DAY。

- `SF-2026-ARXIV-2604-26970` — 原路由为Daily2026-05-02补May01（保留历史字段，非已核公开日）；reader R79/R80发现早提交至registered跨日且有限原始日组未恢复，实际May1归属未确认，隔离于本窗候选/覆盖/整合计数；技术审阅与有效正文保留，取得该ID官方首公告日或同日有效组合后仅恢复日期层；v1 §3/5.4–5.5/7.8，2+1+2=5，survival-ranking与确定性validity具体差额深入。只采supersession≠re-observation与分层prior，200syntheticquery/模拟semantic、无时间加权反侧与非单调收益近文；不采Lindy普遍律、cadence事实保证或真实patient检索改善。reader必要Source及actual owner/逐字PRE R18通过，root授指定窄lease；作者已保存并顺读完整邻接，非writer reader actual POST R21通过，root接纳并释放该窄lease；仅行政同步本注，未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2604-28142` — Daily2026-05-02补May01；[exact-v1](https://arxiv.org/html/2604.28142v1) §2.1–2.2/§3.1–3.2，2+2+2=6，具体知识差额深入。仅token-aware centroid allocation、graph gather/PQ layout共同计划；不采理想化运算下界为实测保证或headline倍数。CPU单核与离线64线程分开，residual 32B等不等总index存储；未核artifact/复现。reader actual Source/owner/逐字PRE及保存后新正文、完整局部邻接和本人末注的实际非writer POST已通过；root确认窄lease释放，不预授日级完成。

- `SF-2026-ARXIV-2604-22843` — Daily2026-04-29补Apr28，supp_apr29_author_fresh；[exact-v1](https://arxiv.org/html/2604.22843v1)§4/5.2/AppC Eq14–15，2+1+2=5，query-path过滤与assembly接口必要深入。Eq3与C14–15方向冲突隔离，不采exact/可终止/约束满足保证；1-hop fallback、上游图归一、合成集/缺强union baseline及全费近正文。root必要Source/actual owner/A21逐字PRE通过；Apr28 22282实际POST释放后获本单段+本人注窄lease，作者实际保存并顺读完整邻接/本人注，root非writer实际新正文、完整前后邻接与本人注POST通过，窄lease释放，作者仅行政同步并读回；未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2604-22335` — Daily2026-04-28补Apr27；2+1+2=5，R28.18实际v1§3～5/Limit/T2～7/AppA/B与date有效；source-spantokenboost及sample/local强度分责，spanresolver/零负归一化guard与单位费用冲突、局部反退保留。reader actual owner/逐字PRE提案、作者实际整肩与拟文通过，root授指定单段+本人注窄lease；作者已保存并顺读完整邻接，reader实际非writer正文/完整两侧/本人注POST已通过，root接纳释放指定窄lease；作者仅行政同步本注并实际读回。未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2604-22280` — Daily2026-04-28补Apr27；2+1+2=5，v1§3～5/T1～6；Gen/Disc crossmode兼容与offlineGen corpus/onlineDiscquery差额，0generatedtokens非零费用、DiscGen弱于GenGen与全部训练/index费保留，不授等价/语义真值。reader必要Source/date/实际owner与修后逐字PRE通过，root授指定单段+本人注窄lease；作者已保存并顺读完整邻接，reader实际非writer正文/完整两侧/本人注POST已通过，root接纳释放指定窄lease；作者仅行政同步本注并实际读回。未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2604-23388` — Daily2026-04-29补Apr28自然日；[exact-v1](https://arxiv.org/html/2604.23388v1)§4–7必要机制/对照与直接反侧，2+2+2=6，具体owner缺口深入。仅路由适配与AF×逆历史频率筛value写入分工，不授无遗忘；root必要Source/actual owner/逐字PRE通过；root非writer实际新增正文、完整前后邻接与本人注POST通过，指定窄lease释放，作者仅同步已发生行政状态。完整费用/失败退路近文，未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2604-04734` — Daily2026-04-08补Apr07自然日；[exact-v1](https://arxiv.org/html/2604.04734v1) §3–4/T1–3，2+1+2=5，teacher-score负例监督人口差额深化。固定pool/归一/quantile、hardtop局部collapse与random反侧、非semantic/answertruth/全部hardmining有害及全teacher/两stage/索引/reader费近文。supp_apr08_reader实际Source/date/owner/完整局部与逐字PRE通过/root授窄锁，actual新body/完整旧邻接POST通过，本注同步后待非writer实际读回；非DAY、实现或复现。

- 2026-04-08补充 / `SF-2026-ARXIV-2604-03240` / [exact-v1](https://arxiv.org/html/2604.03240v1)：5分，具体集合选择差额按必要§2–3与D深入采用；subset-only P-adapter、determinant margin与greedy/候选缺证边界，几何独立不授语义完备。 Source/日门/逐字PRE/实际正文及完整局部邻接已由非writer `supp_apr08_reader` 读核；本条仅同步采用边界，不宣布整日报完成或实验复现。

- `SF-2026-ARXIV-2604-02200` — Daily `2026-04-04`补Apr3自然日，2+2+2=6；作者/supp_apr04_reader实际v1 §4.1–4.4/6.1/6.3–6.4/B必要Source及rerank开篇/邻接/75–77交接PRE通过，root两body/本人注窄锁。只candidateblock/special通路、localquerycoords、randomID与ID/positionbias分账；不采B包络→任意dotproduct单调、全perm-invariance、causalNTP或一般快。作者实际写后邻接/本人注读回，supp_apr04_reader实际非writer完整局部及本人注POST通过，作者同步状态实读，窄锁释放；未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2604-02091` — Daily `2026-04-04`补Apr3自然日；2+2+2=6。root实际v1 §3–4/Tables1–5/Limitations/B/H/I必要Source，作者actual owner/邻接与Ch75/77交接，supp_apr04_reader采用层/逐字PRE通过，root授LURE后两body及本人注窄锁。只prefix reader反馈、pointwise scorer与fixedreference-time baseline分责；不采通用PPO等价/RL胜同反馈SFT/reader-agnostic或调用量代总成本。作者写后实际邻接/本人注读回，supp_apr04_reader实际非writer完整局部及本人注POST通过，作者同步状态实读，窄锁释放；未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2604-02194` — Daily `2026-04-04`补Apr3自然日；2+2+2=6。root实际v1 §3–4/Tables1–4/A必要Source，作者actual owner/邻接与Ch75/77交接，supp_apr04_reader采用层/逐字PRE通过，root授GRACE后两body及本人注窄锁。只attribution提出适配位置、neuronmask/整层更新/EOT训练分责；小mask差额/组合反退/标签示例未解一致性近文，不采精确定位配方、功能独占/因果解耦或runtime硬拒答。作者写后实际邻接/本人注读回，supp_apr04_reader实际非writer完整局部及本人注POST通过，作者同步状态实读，窄锁释放；未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2610-10508` — Daily `2026-10-09`；[exact-v1](https://arxiv.org/html/2610.10508v1) §3–6/Tables2–6、F/H/J必要范围，2+1+2=5，具体共享池任务服从差额深入。仅采用wrong-task同语义负例资格与任务条件化训练/验收；局部正常任务退步、强干扰仍不可靠、几何非因果与全训练/迁移费用近正文。review_mar11_continue非作者实际必要Source、owner及逐字PRE通过；作者窄写后完整邻接已顺读，root非writer实际127–147完整分支及本人末注POST通过，窄锁释放。未核实现或复现，不授DAY。

- `SF-2026-ARXIV-2610-10170` — Daily `2026-10-09`；[exact-v1](https://arxiv.org/html/2610.10170v1) §3–8/Tables1–2及A.2/A.4/E.3必要控制，2+1+2=5，具体结构归因差额深入。仅采用与chunk对应的路径置换控制、prefix计费及stage1召回分验；A3 induced身份、局部小效应、非答案效用和费用/flat退路保留，不授严格零残留、完全匹配或所有层级无效。review_mar11_continue非作者实际必要Source、owner及逐字PRE通过；作者窄写后完整邻接已顺读，root非writer实际91–117完整分支及本人末注POST通过，窄锁释放。未核实现或复现，不授DAY。

- `SF-2026-ARXIV-2603-07179` — Daily `2026-03-11` 补遗漏；[Gfm-Retriever exact-v1](https://arxiv.org/html/2603.07179v1) §3–4、C.3–4及必要部署/费用/反侧。2+2+2=6，selector/原文回读/path展示分责具体gap深入；label-free只限结构正则，信息界与对比目标不授最小充分/完整证据证书，retrieval-only计时非全链费用，graph刷新及原文/hybrid回退近文。review_mar11_continue actual necessary Source、Ch76逐字PRE和root窄锁通过；supplement_20260311 窄写一段，review_mar11_continue 非写入者实际新502段、495–519完整邻接/自身1344注回对必要v1，POST通过，不授DAY；未核artifact或复现。

- `SF-2026-ARXIV-2603-06397` — Daily `2026-03-10`补遗漏；[R4T exact-v1](https://arxiv.org/html/2603.06397v1) §2.3–2.5、§3.1/3.4及Appendix A。采用非可分集合效用的离线fan-out→joint retrieval tensor→固定库映射这一部署替代；不采用single-forward、事实支持或完整RAG加速保证。Root已核必要方法/关键反侧及本章setwise与离线效用完整局部；非写入者 supplement_20260310 实际顺读新增两段、完整局部邻接与末注，并回对上述必要原证，写后复核通过。未核实现/复现，不授日级完成。

- `SF-2026-ARXIV-2601-19535` — Daily `2026-01-29` 增量；[LURE-RAG exact-v1](https://arxiv.org/html/2601.19535v1) §3.1–3.5/§4.1–4.3/Tables2–3/§5。2+1+2=5，固定 retriever 下单 context utility 次序蒸馏及多文档依赖差额深入；采用 §3.2 task-specific metric 定义，不把 Fig1 posterior 标签写成已核实现。改造 KL baseline、dense ranking 反侧、标签/特征/训练与重排成本近正文，不授通用质量或净加速。root 必要 Source/actual owner PRE 通过并授两段/自身末注窄锁；作者已实际顺读正文与完整邻接，root 非作者 actual POST 已通过（实际顺读上述两段、完整邻接及自身末注）。未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2601-18157` — Daily `2026-01-28` 增量；[exact-v1](https://arxiv.org/html/2601.18157v1) §3.3/4.1–4.5，empty-trigger strict-to-relaxed timed/entity 查询与可回读身份，2+2+2=6；派生抽取、GPT质量/费用和 native subhour 反侧近文。jan28_review 实际必要原源/owner/PRE通过，root先授窄锁；jan28_review 实际完整局部邻接、新两段与自身末注POST通过，不授DAY；未核artifact或复现实验。

- `SF-2026-ARXIV-2601-06389` — Daily `2026-01-14` 增量；[FastLane exact-v1](https://arxiv.org/html/2601.06389v1) §3.1–3.2/§4/5。2+1+2=5，最小owner差额必要深入，root非作者必要原源/actual owner PRE通过并授窄锁，作者实际限定原证/拟句与完整邻接顺读，root非writer actual完整局部邻接/新正文与自身末注POST PASS。query hard-route非完整sumMaxSim、质量/近似与T4局部时间、STE/文档存储口径隔离及全训练/索引费用近文。 未核artifact/复现，非DAY。

- `SF-2026-ARXIV-2601-07183` — Daily `2026-01-14` 增量；[RAIRS exact-v1](https://arxiv.org/html/2601.07183v1) §5.1–5.3/6.1–6.4必要物理布局、对照/空间/更新。2+1+2=5，最小owner差额必要深入，root非作者必要原源/actual owner PRE通过并授窄锁，作者实际限定原证/拟句与完整邻接顺读，root非writer actual完整局部邻接/新正文与自身末注POST PASS。逻辑双归属与physical共享块、misc尾部、local listVisited权限和resident refine费用近文；不采用AIR理论最优或任意访问exact-once。 未核artifact/复现，非DAY。

- `SF-2026-ARXIV-2601-07260` — Daily `2026-01-14` 增量；[ActiShade exact-v1](https://arxiv.org/html/2601.07260v1) Framework/Experimental Setup/Results Tables2–4，2+1+2=5，phrase-embedding noise→时间池化probability cosine→原query+phrase补检的sensor差额深入。变化最小非必错/grounding因果、noise/OOD/phrase身份、gold-string ACC/局部R@1反侧与逐phrase/检索/训练全费用近文；不采用完整FCL recipe或三层排序普遍保证。root必要原源/actual owner PRE通过并授一短段窄锁；作者正文/完整局部邻接及本末注已顺读，root非writer actual新正文、完整局部邻接与自身末注POST PASS。未核artifact/复现，非DAY。

- `SF-2026-ARXIV-2601-07192` — Daily `2026-01-14` 增量；[Relink exact-v1](https://arxiv.org/html/2601.07192v1) Proposed Framework 的 Path Exploration/Dynamic Instantiation/Answer Generation、Experiments Setup/Table2。2+1+2=5，显式图与sentence-backed潜在pair共同rank、只对query选中pair实例化边的具体差额深入；source link非entailment、query-scoped非全局fact、训练/图池/多调用/更新费用与旧静态/chunk路径近文。root非作者必要原源/actual owner PRE通过并授单段窄锁；作者已顺读正文/完整邻接与本末注，root非writer actual新正文、完整局部邻接与自身末注POST PASS。未核artifact/复现，非DAY。

- `SF-2026-ARXIV-2601-05513` — Daily `2026-01-13` 增量；[exact-v1](https://arxiv.org/html/2601.05513v1) §3.2.2–3.3/Eq4–6/4–5；set reward精度/独占/重复分账；GR非recall/空分母隔离/费用近文；2+2+2=6，具体差额深入。jan10_books_audit必要原证/actual owner PRE通过、root授窄锁；作者完整邻接已顺读，root非Books写入者已实际读正文/完整邻接/自身末注，POST PASS；窄锁释放。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2601-05075`（Experimental）：Daily `2026-01-10`补查；[exact-v1](https://arxiv.org/html/2601.05075v1) §3–6/Eq1–6/Table2–6/AppA。采用semantic-preference policy→固定末hidden readout，不授PL目标/梯度等价、RAG验收或无生成退步；四RTX5090/LoRA/STS与能力切片保持受限，完整精度/总预算 Not Disclosed。独立必要证据/owner PRE完成，root窄写，jan10_books_audit 非写入者实际正文/完整局部邻接/自身末注 POST通过（本日 post-audit-20261007.md §5）；未核实现/复现，不授日级 Gate。
- `SF-2026-ARXIV-2601-04525`（Experimental）：Daily `2026-01-10`补查；[exact-v1](https://arxiv.org/html/2601.04525v1) §3–4/Eq1–5、AppA/Alg1、C1–3。采用support swap/remove人口及分阶段reward gate，不授ROUGE事实权、组方差保证或生产groundedness；4B/8B/400steps/G8/4A800×8h和retriever变化反側保持受限。独立必要证据/owner PRE完成，root窄写，jan10_books_audit 非写入者实际正文/完整局部邻接/自身末注 POST通过（本日 post-audit-20261007.md §5）；未核实现/复现，不授日级 Gate。

- `SF-2026-ARXIV-2602-22591` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22591v1) §2–4/blocks21–57、60–79、83–97，2+1+3=6。固定层区间/null校准/多次调用费用与BEIR反侧，BRIGHT test-oracle不采用为部署证据。fresh非原packet作者必要原证与actual owner复核后窄写，作者正文/完整邻接/自身末注已顺读，root 非写入者已实际核正文、完整邻接与自身末注，POST通过；未核代码/复现。
- `SF-2026-ARXIV-2602-22787` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22787v1) §3–6/blocks30–58、67–76、89–100、118–124，2+1+3=6。knowledge-testing操作label、title-disjoint split、decoy慢侧；不授causal来源、truth或RAG修复闭环。fresh非原packet作者必要原证/actual owner复核与窄写，作者实际邻接已读，root 非写入者已实际核正文、完整邻接与自身末注，POST通过；未核实现/复现。
- `SF-2026-ARXIV-2602-22805` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22805v1) §3–5/blocks46–59、66–74、80/83、90–95、103/105、110–118，2+2+2=6。record/page skew与metric共址、QPS/meanlatency分账；不采B倍hit-rate、所写visited termination配方或生产安全保证。fresh非原packet作者必要原证/actual owner复核与窄写，作者实际邻接已读，root 非写入者已实际核正文、完整邻接与自身末注，POST通过；未核代码/复现。
- `SF-2026-ARXIV-2602-23342` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.23342v1) §3.2/4.3/5、blocks48–57、65–75、78–90、104–118，2+2+2=6。Table2布局控制保compute降/I/O升、Table4 DPR慢侧，earlydispatch不授exact顺序等价。原准备在packet24非23。fresh非原packet作者必要原证/actual owner复核与窄写，root 非写入者已实际核正文、完整邻接与自身末注，POST通过；未核实现/复现。
- `SF-2026-ARXIV-2602-22510` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22510v1) §2.1–2.5/§3，blocks26–60、101–109、120–126，2+1+2=5，具体owner差额深入。只采用signed dictionary/可控MMR接口及有限neg对照，不授anchor单因素、可选AE增益或附录指标定义；缺完整budget不支持一般性能。作者必要证据/owner与实际正文邻接已核，root 非写入者已实际核正文、完整邻接与自身末注，POST通过；未核实现/复现。
- `SF-2026-ARXIV-2602-22547` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22547v1) §3–5、blocks19–66，2+1+2=5，具体owner差额深入。固定general/passage与query-only domainprefix，Table2/3保2.3M×8及prior人口；不授总2%/任意热升级。作者必要证据/owner与实际正文邻接已核，root 非写入者已实际核正文、完整邻接与自身末注，POST通过；未核实现/复现。
- `SF-2026-ARXIV-2602-23029` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.23029v1) §3.2–4.3/§7.4、blocks32–53、58–61、67–76、96–101，2+1+2=5，具体owner差额深入。双路proposal/shared verifier/threshold与iteration局部慢侧，不授分支独立likelihood或calibrated confidence；额外50候选/编辑/外部调用近文。作者实际正文邻接已核，root 非写入者已实际核正文、完整邻接与自身末注，POST通过；未核代码/复现。

- `SF-2026-ARXIV-2602-21514`：exact-v1 I/O/layout/search机制与同库组合实验；PS×PSe互补、饱和SSD下speculative多读与高维recall反侧分别保留。仅披露Xeon/NVMe/libaio/48workers/5runs，不授全引擎或最坏I/O保证；未复现。 非原 packet 作者必要原证/actual owner PRE 与窄写完成；root 已实际顺读正文、完整邻接与自身末注，POST 通过。
- `SF-2026-ARXIV-2602-21543`：exact-v1 §3–4与训练说明；all-language anchors与translation groups分责，same pair count非same实例/步数，保各语言反退、loss归一差异与重编码费用。未核生成任务、代码或复现。 非原 packet 作者必要原证/actual owner PRE 与窄写完成；root 已实际顺读正文、完整邻接与自身末注，POST 通过。

- `SF-2026-ARXIV-2602-10833` — Daily `2026-02-13`；[Training-Induced Source Bias exact-v1](https://arxiv.org/html/2602.10833v1) §3–5、Tables3–6及训练配置。2+1+2=5，paired-source训练阶段排名评价反证深入；不授普遍pro-LLM、PPL因果或语义改写等价保证。配对/重新编码成本与模型/数据反侧近正文。root必要原源/current owner/邻接PRE通过；root实际核正文143–170、邻接与末注，非作者POST通过、窄锁释放，不授日级。未核代码或复现。

- `SF-2026-ARXIV-2601-09985`（Experimental）— Daily `2026-01-17`；[FaTRQ exact-v1](https://arxiv.org/html/2601.09985v1) III-A–E/IV/V-A–E，2+2+3=7。只采用 coarse-distance reuse、ternary residual far-memory、local-boundary OLS 与裁短后完整向量精化，不采无条件 unbiased 或可证无损 early-stop。88M Wiki/100M LAION、10k L2 top10 queries，A10/40-thread Xeon 基线；CXL Ramulator 与 ASAP7 综合非真实设备吞吐。未验证生产并发、P99、更新或答案质量，未复现；root必要原源与当前owner写前通过，root实际正文/邻接及末注非作者写后复核通过，非日级验收。

- `SF-2026-ARXIV-2601-05549` — Daily `2026-01-13`；[TMRL exact-v1](https://arxiv.org/html/2601.05549v1) §3–4及时间权重/维度反侧。只采用 temporal prefix 与 semantic tail 的条件表示取舍，不认证时间真值或普遍低维优势。未复现；root 必要源/当前owner写前通过，root实际新增正文/前后衔接及末注写后复核通过。

- `SF-2026-ARXIV-2601-04932` — Daily `2026-01-10`；[GenProve exact-v1](https://arxiv.org/html/2601.04932v1) §3 typed relations、§4 Eq3–10 reference matching/F1、§5 setup/消融及限制。原2+2+2=6，具体claim/provenance接口缺口深入；关系taxonomy借TROVE不计原创。只采用联合生成关系与reference-match/entailment/实际用证分账，不授内部因果、item-level人类一致、全质量提升或生产开销保证；硬件Not Disclosed，未复现。root必要原源及具体owner写前通过，jan02_v3实际正文798–831及本注非作者写后复核通过，未重复原源审阅，日级Gate待验。

- Daily 2026-03-07：[Reranking scaling exact-v1](https://arxiv.org/html/2603.04816v1) §4.2/5/6.2/7–8。CE是Contrastive Entropy而非training cross-entropy，BM25 top100/64negatives/normalized scores；NDCG本来primary，未指控作者以loss代质量。Ettin17M～1B、100k MS MARCO queries、一epoch、不同训练paradigm batch与heldout exposure边界保留，摘要/正文MRR不一致不采用。root必要定义/趋势及窄锁通过，作者已写两段，root实际原文/正文及邻接POST通过；未复现。

- `SF-2026-ARXIV-2603-04238`：[exact-v1](https://arxiv.org/html/2603.04238v1) §3、Appendix C Tables 3–4；Daily 2026-03-06。只采用 OCR/转录变化的检索归因校验；配置选择与非重跑基线、空间语义损失均保留。作者源/owner/邻接与实际写后检查完成；root 必要源、实际正文及邻接独立写后复核通过，未复现实验。

- `SF-2026-ARXIV-2609-16875`：[exact-v1](https://arxiv.org/html/2609.16875v1) 的 backward-compatible adapter；正文 owner 为检索索引升级，不是 token embedding。迁移策略为系统设计推断，不把作者受限多模态评价写成零回填保证。
- `SF-2026-ARXIV-2609-16391`：[exact-v1](https://arxiv.org/html/2609.16391v1) 的受控 PTQ 与 Limitations；只支持 family/task 绑定和代理误差边界，不证明混合精度 allocator 或整数 Kernel 的加速。
- `SF-2026-ARXIV-2606-29151`：SemBench 上的 intent-specific DAG 与异构 backend 支持受限计划选择；teacher-label noise、operator 组合和 Azure/API 与本地模型之间的可移植性仍有限，正文不作全局最优承诺。

- `SF-2026-ARXIV-2604-22171`（Experimental）：[MCI exact-v1](https://arxiv.org/html/2604.22171v1) §3.1–3.2、§4.1–4.2、§5 与 Appendix A；Daily 2026-04-27。只采用谓词无关的 clique-cover 邻接表示、查询期过滤与多起点遍历作为过滤组合多变时的条件分支；可信 policy owner 仍决定授权，索引与检索器不持有 ACL 真值。作者在 CPU/L2 filtered-ANN 数据集、合成 Zipf 标签下报告 Recall@10、QPS、索引大小和构建成本；高 recall 的 beam/吞吐代价明显，部分较低 recall 点 ACORN 更快。昂贵谓词可能要求全量布尔位图或付出拒绝采样成本，Appendix A 只把动态增删列作未来工作。未验证真实 ACL churn、在线索引更新、生产 RAG 答案质量或租户隔离正确性；未复现实验。本轮按具名漏收重开，正文与相邻 RBAC/SSD 路径的[写后独立复核已通过](../../papers/2026/04/_sources/daily-20260427/V3_APR01_22171_CH76_WRITE_AFTER.md)，不代表日级 Gate。

- `SF-2026-ARXIV-2604-20199`（Experimental）：[All Languages Matter exact-v1](https://arxiv.org/html/2604.20199v1) §2.1–2.3、§3.1–3.4/Table 5、Limitations 与 Appendix C；Daily 2026-04-23。只采用多语言候选池内按**证据语言**拆分召回、重排留存与答案支持的评价边界；作者按各语言生成后用已知答案分数择优的是离线 estimated oracle，非上线 selector。13 语言 MKQA/BGE-M3 top-50→top-5 rerank，实验只改 reranker，character 3-gram recall 并非事实支持；总体小幅改善掩盖个别语言退步，未证明跨语料/reader/生产成本。root 已读必要 exact-v1 并据非作者 source→owner 反查实际落笔；apr20_resume 对正文两侧及本条注记的[非作者写后复核](../../papers/2026/04/_sources/daily-20260423/V3_APR20_20199_CH76_WRITE_AFTER_INDEPENDENT.md)通过，未复现实验，不代表日级 Gate。

- `SF-2026-ARXIV-2604-22722`（Experimental）：[UAE exact-v1](https://arxiv.org/html/2604.22722v1) §2.1–2.2、§3/Table 1、§4；Daily 2026-04-27。仅采用指定 reader/答案集合的离线 perplexity 效用→pairwise proxy→soft-target 双塔训练、线上 ANN 这一条件分支；teacher 偏好不是 support 真值。QASPER、NewsQA 并非所有指标优于强对照，检索阶段延迟不包含 teacher 标注、建索引与读者生成。root 必要源→实际 owner 并实写，apr02 对 exact-v1、真实正文和邻接独立写后 PASS；未复现实验，不代表日级 Gate。

- `SF-2026-ARXIV-2604-22678`（Experimental）：[BERAG exact-v1](https://arxiv.org/html/2604.22678v1) §3 Eqs.2–6、§4.6–4.8/Tables 5–6、Limitations；Daily 2026-04-27。只采用每文档生成分支、逐 token 后验混合及可剪枝状态；后验不是真值或充分性，单文档 mixture 不显式覆盖多文档组合。K=50 naive 470.2 vs 拼接 203.0、Top-P 44.4 ms/token 仅作者 E-VQA decode 协议，重复 query prefill、KV、BEFT 训练与部署吞吐未证明；Qwen2-VL-Instruct/PreFLMR-L 为主要条件。root 必要源→实际 owner 并实写，apr02 对真实正文及相邻独立写后 PASS；未复现实验，不代表日级 Gate。

- `SF-2026-ARXIV-2604-22180`（Experimental）：[exact-v1](https://arxiv.org/html/2604.22180v1) §III-B–E、§IV-C–E；Daily 2026-04-27。仅采用同一 encoder 兼任 first-stage retrieval 与 compressed-passage listwise rerank 输入时的双目标/双候选池验收；Table V 删除 retrieval loss 后重排 BEIR 均值 .5440→.5462 未降，standalone 检索退化是作者另述而非该表直接量化，Table III dense-only BEIR .5317 低于 BM25 .5440。成本含双模型训练、离线编码和 index revision，Table IV 的 one-token/zero-decode 不是端到端 latency。root 已核必要来源→实际 owner；实际正文和相邻衔接待非作者写后复核，未复现实验。

- `SF-2026-ARXIV-2604-22661`（Experimental）：[exact-v1](https://arxiv.org/html/2604.22661v1) §3.4–3.5、§4.1–4.4；Daily 2026-04-27。采用同一 information need 的多个 query variant 在执行前选一，与 ranking／recall 和答案 nugget 效用分账；TREC-RAG 2024、固定检索器与 top-5 reader、未匹配的端到端成本限制外推。root 已核必要来源→实际 owner，并顺读实际正文与 document-side、answer-side 相邻交接，写后复核通过；未复现实验。

- `SF-2026-ARXIV-2604-21511`：[exact-v1](https://arxiv.org/html/2604.21511v1) §3–7；Daily 2026-04-24。仅吸收重建预训→检索联训的 learned sparse latent 词表与倒排 posting 身份；Top-K token 不保证文档聚合稀疏，解释名称非 concept 真值。编码器/字典/index 同 revision 发布属于工程判断，受限域内/多语反例与未测真实延迟保留。root 已完成必要源→当前 owner 写前复核，且实际正文与相邻衔接写后非作者复核通过；未复现实验。

- `SF-2026-ARXIV-2604-16021` — [LogicLoc exact-v1](https://arxiv.org/html/2604.16021v1)，Daily `2026-04-20`。采用 §3.1–3.4.3 的 source facts/query proposal/确定执行和空关系有限探针分权，probe 不是最终答案，stable-empty 包括失败，不证明无解，fragile-empty 不证明原条件错误。§4/Tables2–4/§5 的225非空synthetic/9Pythonrepos与单repo负例、SWE274范围、Qwen VAL→Full 104→136秒且ExecSucc相同、Claude比例分母歧义均保留，不采完备否定、跨语言能力、泄漏排除或生产SLO。root source→actual owner有限采用及真实两段与相邻内容的非作者写后均通过，未复现实验，不代表日级验收。

- `SF-2026-ARXIV-2604-17237`：[exact-v1](https://arxiv.org/html/2604.17237v1)，Daily 2026-04-21；§2.1–2.5/Eq5、§3.1/Table1–3、§3.5/Limitations 与 E/F。采用监督 attention readout/head/weights/layout/截断执行的共同身份，不采用 attention 因果解释、完整生成等价或格式成功即 relevance 正确。211-query 衍生训练、8-head 重选、显式 attention 与有限配置/质量反例保留。source→实际 owner 的必要非作者审阅通过（apr02）；本轮实际正文及相邻衔接写后非作者复核通过（root），未复现实验。

- `SF-2026-ARXIV-2604-16686` — [NWCAD exact-v1](https://arxiv.org/html/2604.16686v1)，Daily `2026-04-21`。必要证据 §3.1–3.3、§4.1–4.5、§6/Table3、AppB/C；采用共同 prefix 下条件 token 回退，不采用全 context 无退化或开放正确性保证。受控阈值选择、双 forward 与近似分布比较成本保留。有限非作者 source→owner 采用核验及 root 对实际正文、两侧 prior/context 交接的写后独立复核通过，实验未复现。

- `SF-2026-ARXIV-2604-14170` — [Stateful Evidence-Driven RAG v1](https://arxiv.org/pdf/2604.14170v1)，Daily `2026-04-17`。采用 §3.3–3.4 / §5.2–5.4 的 evidence unit 与 transient negative query constraints 分权；同LLM relevance/stop非独立真值，固定DPR/受控噪声及轮次限制保留。复用既有 apr01 与日期/准入审计中的窄采用 PASS，root已实际顺读正文及两侧、复用有效必要证据后写后独立PASS；真实整合，Ch76锁释放。
- `SF-2026-ARXIV-2604-14403` — [ECG v1](https://arxiv.org/pdf/2604.14403v1)，Daily `2026-04-17`。采用 §3–5/Tables1–4 的 Eret→Ecomp 一份持久化表示，保留 scaling 消融、top1/向量预算与非手机SLO边界；复用 `V3_ORIGINAL_GAP_INDEPENDENT_AUDIT.md` 必要原文/真实owner PASS，root已实际顺读正文及两侧、复用有效必要证据后写后独立PASS；真实整合，Ch76锁释放。
- `SF-2026-ARXIV-2604-14488` — [CAR v1](https://arxiv.org/html/2604.14488v1)，Daily `2026-04-17`。采用 §2.1/Definitions6–7/§3.2 的 anchor→entity-scoped authority补检→admission；隔离Theorem4必要方向过述，静态确定性scope假设不升级通用保证。复用 `V3_ORDINARY_TEN_FOUR_INDEPENDENT_AUDIT.md` §1前置 PASS，root已实际顺读正文及两侧、复用有效必要证据后写后独立PASS；真实整合，Ch76锁释放。

- `SF-2026-ARXIV-2604-09173`，Experimental：[exact-v1](https://arxiv.org/html/2604.09173v1) §3.1–3.5、§4.1–4.2、§5.1–5.2.2。DecoupleVS向量/index分离；dual32-core Xeon8336C、512GB DDR4、SamsungPM9A3 NVMe、64threads，109M proprietary/100M–1.4B公开数据、recall@10配QPS/P99。8bit向量delta不改善，Ls50与部分billion低recall吞吐反收益（较PipeANN最高低11.9%）；不采用生产freshness/SLO保证，未复现实验；本次必要来源、实际正文及相邻论证的非作者独立复核通过（root）。

- `SF-2026-ARXIV-2604-09019`，Experimental：[exact-v1](https://arxiv.org/html/2604.09019v1) §3–6/Alg1：Logistic Regression 二元选择 Q/Union，主配置冻结 α=0.25；881 development questions/五折、100 sentence annotations，MuSiQue303/Hotpot570，NV-Embed-v2/BGE/e5-mistral 与固定候选池，只评价 hop-1-correct。Table2 主配置迁移 MuSiQue+5.3pp（p=.002）、Hotpot+1.1pp（p=.143）；§6.5 P-weighted α 消融为+2.6pp不显著/−0.2pp，不可混作主配置。不能承诺开放检索、第一跳正确性、最终 LLM 答案或生产 SLO；§5.3作者成本/延迟不等于完整 serving 合同。Gaussian-score 假设不证明所有语料的 q/bridge 分界。root 已独立重开必要原文并核修正后实际正文，采用通过；本地实验未复现。

- `SF-2026-ARXIV-2604-00500`，Status: Experimental：[exact-v1 §3–6](https://arxiv.org/html/2604.00500v1) 只支持两种 parser、单页 Evidence Unit 与作者的 1,340 页/1,551 自动 QA 协议；D2/D3 graph schema 尚未 runtime 执行，parser 质量和 chunk 长度是未消除的变量。[当前 artifact](https://github.com/hanyeonjee/evidence-units) 只开放 evaluation code/QA，不含完整 EU 构建管线，且 README 的页数/指标不同于论文 v1；不能把现时 README 当作当窗复现或改写 v1 结果。

- [The Cost of Context](https://arxiv.org/html/2605.05594v1)（Status: Experimental）：仅支持受测六个模型、三个数据集与 RTX A5000 上的 multimodal textual-bias failure 和 BAIR 诊断/重平衡，不支持通用 attention verifier。

- [Selected-object identity handoff v1](https://arxiv.org/html/2609.04579v1)：采用§2–4、§6及limitations的接口区分，不采用直接lookup普遍提高正确率的推论。实际选中身份与标注身份不等价；64条高反差删除样本及59条sham仅支持该子集，日志hash不证明预声明时间或来源真实性。书稿只增加有明确selected-return合同的条件分支。

- `SF-2026-ARXIV-2602-13165`（Status: Experimental）：exact-v1 支持 Krites 的 static/dynamic threshold fast path、grey-zone off-path verification 与 future-only auxiliary overwrite；evaluation 以 benchmark ground-truth equivalence classes 模拟 judge，未证明真实在线 judge、动态 corpus、capacity/invalidation 或生产 tail latency。https://arxiv.org/html/2602.13165v1

- `SF-2026-ARXIV-2602-12735`（Status: Experimental）：exact-v1 的 §3.1～3.3 描述 multimodal memory graph、graph-modulated visual memory 与 graph-guided policy optimization，§4.1～4.3 给出作者 benchmark、结果与分析，§6/Impact Statement 不构成开放域可靠性证明；证据不覆盖 graph provenance 的生产维护、动态 corpus 或高风险事实核验。https://arxiv.org/html/2602.12735v1

- **HaS（arXiv:2604.20452v1；Status: Experimental）**：支持基于历史 homologous query 的 speculative retrieval draft、surrogate validation 与 full-retrieval fallback。证据限于作者数据集、cache/fuzzy channels 和实验设置，不证明代理条件在开放域、高风险或动态 corpus 中可靠。https://arxiv.org/abs/2604.20452v1

- RetrievalRouter（per-query modality/architecture selection；Status: Experimental）：
  https://arxiv.org/abs/2608.25625v1

- RH-RAG（隐私约束长文的 outline/section/check 分层；Status: Experimental）: https://arxiv.org/abs/2608.01311

- AVA（长视频的事件图与多视图检索；Status: Experimental）：https://arxiv.org/html/2505.00254v1
  - 证据边界：3 秒片段描述、语义合并、事件/实体/时间图与多视图搜索只在 AVA-100 的 8 段视频、120 个问题上评估；不证明实时流、开放域或图陈旧条件下仍成立。
- Distributed RAG（peer-owned corpus 的 topic-aware discovery；Status: Experimental）：https://arxiv.org/html/2505.00443v1
  - 证据边界：结果来自仿真网络；不覆盖对抗 peer、真实网络故障、隐私证明或生产 tail latency。
- HONEYBEE（RBAC role graph 驱动 ANN physical partition；Status: Experimental）：https://arxiv.org/html/2505.01538v1
  - 证据边界：headline 只绑定作者 RBAC benchmark、HNSW 参数与 workload；不证明动态 policy、任意数据分布或生产 tail latency。

- OmniRetrieval（heterogeneous source-native operators；Status: Experimental）: https://arxiv.org/abs/2605.29250
- GrepSeek（programmable lexical retrieval；Status: Experimental）: https://arxiv.org/abs/2605.29307

本章止于 external knowledge retrieval，不把 vector database 当作模型 Embedding，也不把 RAG 等同于 Agent Memory。所有性能结论保持 workload/corpus 条件。

Primary-source 入口：

- Retrieval-Augmented Generation: https://arxiv.org/abs/2005.11401
- Dense Passage Retrieval: https://arxiv.org/abs/2004.04906
- BIPIA / indirect prompt injection: https://arxiv.org/abs/2312.14197
- Sufficient Context: https://arxiv.org/abs/2411.06037
- RARG / relevance-aware corpus interaction（Status: Experimental）:
  https://arxiv.org/abs/2607.24223
- KARL（Status: Experimental；joint retrieval/compression/stopping policy；公开训练 artifact 不完整）:
  https://arxiv.org/abs/2603.05218
- DeepSearchQA（set completeness、entity resolution 与 stopping；Status: Experimental）:
  https://arxiv.org/abs/2601.20975
- Sage（agent-conditioned retriever interface；Status: Experimental）: https://arxiv.org/abs/2602.05975
- Revisiting Text Ranking in Deep Research（query-dialect/ranker contract；Status: Experimental）:
  https://arxiv.org/abs/2602.21456
- Multi-Vector Index Compression in Any Modality（index-budget contract；Status: Experimental）:
  https://arxiv.org/abs/2602.21202
- Rubric-Oriented Document Set Selection（set-level evidence utility；Status: Experimental）:
  https://arxiv.org/abs/2607.19747
- OpenSeeker（graph-grounded search training；Status: Experimental）: https://arxiv.org/abs/2603.15594
- BubbleRAG（multi-anchor evidence subgraph；Status: Experimental）: https://arxiv.org/abs/2603.20309
- Adaptive Compression for Edge-based RAG（net energy / fidelity contract；Status: Experimental）:
  https://arxiv.org/abs/2608.19535
- TurboVec（ANN kernel tenant pre-filter 与 codebook-oblivious quantization；Status: Experimental；不构成完整 embedding privacy 证明）:
  https://arxiv.org/abs/2607.16973v1

### Daily integration evidence trace

<!-- daily-books-trace:SF-2026-ARXIV-2607-24781:start -->
- `SF-2026-ARXIV-2607-24781` — Daily [2026-07-29](../../papers/2026/07/29/README.md)；primary `arXiv:2607.24781v1`；正文锚点“文档结构、查询改写与答案核验必须分层消融”。本章吸收 document/query/answer 三层责任、并行 heading index 与预算化 page/section 展开；作者的小规模企业文档实验不证明该分支普遍优于普通 chunk 或 Agentic Search。
<!-- daily-books-trace:SF-2026-ARXIV-2607-24781:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-25135:start -->
- `SF-2026-ARXIV-2607-25135` — Daily `2026-07-29`；primary `arXiv:2607.25135v1`；正文锚点“Ingestion 与 Query-time Workspace 是两条条件分支”。
  本章吸收 query-time document/value workspace 与 limited-ingestion 的选择边界；六个 corpus 的作者结果不证明零 ingestion 在高复用、多租户或严格尾延迟条件下更优。
<!-- daily-books-trace:SF-2026-ARXIV-2607-25135:end -->

#### Source-specific exact-v1 Review notes

- `SF-2026-ARXIV-2606-22778` — primary `arXiv:2606.22778v1`; Method=`arXiv:2606.22778v1 — §Lightweight evaluation and Nano-set construction; §Design of HAKARI-Bench; §Appendix A Nano-set construction and dataset list`; Evaluation=`arXiv:2606.22778v1 — §5 Results, §5.6 rank correlation`; non-proof=`arXiv:2606.22778v1 — §Discussion; §Scope of evaluated models; §Conclusion`; 小集可加速筛选，不能替代原库排名和成本验证。
- `SF-2026-ARXIV-2606-23642` — primary `arXiv:2606.23642v1`; Method=`arXiv:2606.23642v1 — §3 Method; §3.1 Scoring, Training, and Retrieval; §3.2 Random Prefix-Length Augmentation`; Evaluation=`arXiv:2606.23642v1 — §4 Experiments; §4.1 Setup; §4.2 Main Results`; non-proof=`arXiv:2606.23642v1 — §Storage overhead.; §Source attribution.; §5 Conclusion`; 表 2 分任务比较，前缀命中仅提供原文定位线索。

#### Source-specific Review notes

- SF-2026-ARXIV-2606-24204: `arXiv:2606.24204v1`; exact-v1 URL=`https://arxiv.org/html/2606.24204v1`; Method=`https://arxiv.org/html/2606.24204v1 — §III Unified Dominance Abstraction; IV/V Unified Dominance Graph`; Evaluation=`https://arxiv.org/html/2606.24204v1 — §VI Experiment; Search Performance and Index Construction`; Non-proof=`闭合 two-bound conjunctive predicate 与论文数据集不覆盖任意布尔 filter、动态高 churn 或 distributed index consistency；过滤结构不匹配时回退普通 filtered ANN。`; Artifact=`Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`
- SF-2026-ARXIV-2606-25191: `arXiv:2606.25191v1`; exact-v1 URL=`https://arxiv.org/html/2606.25191v1`; Method=`https://arxiv.org/html/2606.25191v1 — §3 Reasoning-Score Coupling; 4 Candidate Treatments; MADARA`; Evaluation=`https://arxiv.org/html/2606.25191v1 — §5 Experimental Setup; 6 Results; K Cost-Accuracy`; Non-proof=`7B–9B、给定 QA benchmark 与 pilot-derived threshold 不证明高 stakes、长多跳或 retrieval drift；diagnostic 不稳时回退 isolation 或普通 single-pass RAG。`; Artifact=`Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`
- SF-2026-ARXIV-2606-28387: `arXiv:2606.28387v1`; exact-v1 URL=`https://arxiv.org/html/2606.28387v1`; Method=`https://arxiv.org/html/2606.28387v1 — §3 Schema-First Retrieval; Catalog Objects; Retrieval and Access Control`; Evaluation=`https://arxiv.org/html/2606.28387v1 — §4 Experimental Setup; 5 Results; D Analyses`; Non-proof=`CRUSH4SQL/SEDE/BIRD 与 warehouse catalog quality 不证明跨 dialect、动态权限或低元数据环境；metadata noise/ACL 不确定时回退受限 catalog browse 或人工 schema selection。`; Artifact=`Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`

#### 2026-06-25 source-specific Review notes

- **SF-2026-ARXIV-2606-25656**：Primary `arXiv:2606.25656v1`；Method `https://arxiv.org/html/2606.25656v1 — §3 Methods; 3.2 Regular RAG; 3.3 GraphRAG; 3.4 Modular and Agentic RAG; 3.5 Context Optimization`；Evaluation `https://arxiv.org/html/2606.25656v1 — §4 Experimental setup; 5 Experimental results`；未证明边界 `https://arxiv.org/html/2606.25656v1 — §6 Conclusions and future work; C Retrieval-Generation Gap`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。
- **SF-2026-ARXIV-2606-25674**：Primary `arXiv:2606.25674v1`；Method `https://arxiv.org/html/2606.25674v1 — §3 Method; 3.2 Low-bit Embedding Backbone; 3.5 Multi-precision Embedding Quantization`；Evaluation `https://arxiv.org/html/2606.25674v1 — §4 Experiments; 4.1 Experimental Setup; B Evaluation Details`；未证明边界 `https://arxiv.org/html/2606.25674v1 — §4.4 Analysis; task-type sensitivity to quantization`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。
- **SF-2026-ARXIV-2606-26439**：Primary `arXiv:2606.26439v1`；Method `https://arxiv.org/html/2606.26439v1 — §TileMaxSim IO-aware GPU MaxSim scoring; dimension tiling and fused product quantization`；Evaluation `https://arxiv.org/html/2606.26439v1 — §GPU retrieval throughput, latency and quality evaluation`；未证明边界 `https://arxiv.org/html/2606.26439v1 — §Evaluated MaxSim layouts and GPUs only; index update and distributed consistency are not proved`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。
- **SF-2026-ARXIV-2606-26441**：Primary `arXiv:2606.26441v1`；Method `https://arxiv.org/html/2606.26441v1 — §GPUSparse learned sparse retrieval with parallel inverted indices`；Evaluation `https://arxiv.org/html/2606.26441v1 — §Retrieval quality, latency and GPU scaling experiments`；未证明边界 `https://arxiv.org/html/2606.26441v1 — §Static benchmark indexes do not prove high-churn update cost, multi-tenant isolation or cross-node scaling`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。

#### 2026-06-29 source-specific Review notes

Review note：`SF-2026-ARXIV-2606-29151`；Method `https://arxiv.org/html/2606.29151v1 — §2.2 System Architecture; 4 Logical Planner; 5 Physical Planner`；Evaluation `https://arxiv.org/html/2606.29151v1 — §7 Experiments; 7.1 Experimental Setup`；未证明边界 `https://arxiv.org/html/2606.29151v1 — §6.3 Robustness; G Validation Set Noise`。

Review note：`SF-2026-ARXIV-2606-29571`；Method `https://arxiv.org/html/2606.29571v1 — §3.4 Geometry measures; 4.3 The cause: a few crowded directions; 4.4 Mechanism and consequences`；Evaluation `https://arxiv.org/html/2606.29571v1 — §3.1 Encoders; 3.3 Datasets; 3.5 Scoring`；未证明边界 `https://arxiv.org/html/2606.29571v1 — §6 Limitations`。

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-CROWDED-EMBEDDING-EXTERNALITY:start -->
- `SF-CROWDED-EMBEDDING-EXTERNALITY` — Daily `2026-06-02`；primary `arXiv:2606.28343v1`；Books review `books-review:SF-CROWDED-EMBEDDING-EXTERNALITY`。

  **已吸收的语义增量：** 把 corpus population density 与 cross-tenant crowding 作为共享 index failure mode 和 release monitor。
<!-- daily-books-trace:SF-CROWDED-EMBEDDING-EXTERNALITY:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-08950:start -->
- `SF-2026-ARXIV-2606-08950` — Daily `2026-06-09`；primary `arXiv:2606.08950v1`；Books review `books-review:SF-2026-ARXIV-2606-08950`。

  **已吸收的语义增量：** 向量数据库的 insertion、indexing、query 与 mixed read/write 生命周期必须同 storage hierarchy、broadcast-gather 与 partitioning 一起评估；增加 core/node 可因协调瓶颈反向降低吞吐。
<!-- daily-books-trace:SF-2026-ARXIV-2606-08950:end -->


<!-- daily-books-trace:SF-2026-ARXIV-2606-15179:start -->
- `SF-2026-ARXIV-2606-15179` — Daily `2026-06-14`；primary `arXiv:2606.15179v1`；Books review `books-review:SF-2026-ARXIV-2606-15179`。

  **已吸收的语义增量：** document-isolated device-cloud RAG 应用 waiting debt 与 certificate-guided minimal supplement 异步聚合证据，而不是等待所有设备或一次性上传全文。
<!-- daily-books-trace:SF-2026-ARXIV-2606-15179:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-28361:start -->
- `SF-2026-ARXIV-2606-28361` — Daily `2026-06-14`；primary `arXiv:2606.28361v1`；Books review `books-review:SF-2026-ARXIV-2606-28361`。

  **已吸收的语义增量：** 多轮 RAG 服务可把历史文档/推理改成 append-only conclusion chain，并在一次调用中联合生成 reasoning 与 conclusion，使跨轮输入从近 O(N²) 降为 O(N)。
<!-- daily-books-trace:SF-2026-ARXIV-2606-28361:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-28365:start -->
- `SF-2026-ARXIV-2606-28365` — Daily `2026-06-15`；primary `arXiv:2606.28365v1`；Books review `books-review:SF-2026-ARXIV-2606-28365`。

  **已吸收的语义增量：** RAG ingestion enrichment应作为budgeted multi-index portfolio，分开agentic template proposal、atomic view-model evaluation与confidence-aware promotion
<!-- daily-books-trace:SF-2026-ARXIV-2606-28365:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-28367:start -->
- `SF-2026-ARXIV-2606-28367` — Daily `2026-06-15`；primary `arXiv:2606.28367v1`；Books review `books-review:SF-2026-ARXIV-2606-28367`。

  **已吸收的语义增量：** retrieval enhancement必须在固定strong reranker后做incremental ablation，并按heterogeneous source分别校准acceptance threshold
<!-- daily-books-trace:SF-2026-ARXIV-2606-28367:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-16341:start -->
- `SF-2026-ARXIV-2606-16341` — Daily `2026-06-16`；primary `arXiv:2606.16341v1`；Books review `books-review:SF-2026-ARXIV-2606-16341`。

  **已吸收的语义增量：** filtered ANN planner 应把 selectivity error 到 plan regret 的 phase boundary 作为切换条件，而不是用单一 pre/post/in-filter 规则
<!-- daily-books-trace:SF-2026-ARXIV-2606-16341:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-16494:start -->
- `SF-2026-ARXIV-2606-16494` — Daily `2026-06-16`；primary `arXiv:2606.16494v1`；Books review `books-review:SF-2026-ARXIV-2606-16494`。

  **已吸收的语义增量：** 多模态 RAG 的 primacy bias 会让后到 evidence 被系统性忽略；evaluation 与 assembly 必须扰动 evidence order 并保留位置归因
<!-- daily-books-trace:SF-2026-ARXIV-2606-16494:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-17467:start -->
- `SF-2026-ARXIV-2606-17467` — Daily `2026-06-17`；primary `arXiv:2606.17467v1`；Books review `books-review:SF-2026-ARXIV-2606-17467`。

  **已吸收的语义增量：** 专业文档 RAG 的 ingestion 需保留 provenance-aware sanitization、可追溯 rejection 与 utility check，不能把 paraphrase 或通用文本过滤当作 indirect-instruction 清除证明。
<!-- daily-books-trace:SF-2026-ARXIV-2606-17467:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-18037:start -->
- `SF-2026-ARXIV-2606-18037` — Daily `2026-06-17`；primary `arXiv:2606.18037v1`；Books review `books-review:SF-2026-ARXIV-2606-18037`。

  **已吸收的语义增量：** MCP factuality verifier 必须把 source block identity、claim-to-source relation 与 final answer 分开评分；高 block F1 不能证明 provenance relation正确。
<!-- daily-books-trace:SF-2026-ARXIV-2606-18037:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-18310:start -->
- `SF-2026-ARXIV-2606-18310` — Daily `2026-06-17`；primary `arXiv:2606.18310v1`；Books review `books-review:SF-2026-ARXIV-2606-18310`。

  **已吸收的语义增量：** RAG threat model 需覆盖 retriever parameter editing：攻击者可改变 ranking 而不改 corpus；index/model revision、anchor repair 与 retrieval regression 必须同 lifecycle 验证。
<!-- daily-books-trace:SF-2026-ARXIV-2606-18310:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-18497:start -->
- `SF-2026-ARXIV-2606-18497` — Daily `2026-06-17`；primary `arXiv:2606.18497v1`；Books review `books-review:SF-2026-ARXIV-2606-18497`。

  **已吸收的语义增量：** Vector DB deletion 必须追踪 source→embedding→HNSW node→backup/replica 的物理生命周期；soft-delete tombstone 不是擦除，需 epoch key rotation与 signed deletion proof。
<!-- daily-books-trace:SF-2026-ARXIV-2606-18497:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-19692:start -->
- `SF-2026-ARXIV-2606-19692` — Daily `2026-06-19`；primary `arXiv:2606.19692v1`；Books review `books-review:SF-2026-ARXIV-2606-19692`。

  **本日已核采用边界：** `When Global Gating Is Enough`归属`AGENT-RAG`；写前sentinel hub-score与quarantine，冻结准入θ、增量维护近邻τ分责；自然hub误报/文本攻击残余/tight-domain漏检保留。删除最坏路径为buffer refill，随机删除仅摊还N-independent；provenance联合策略尚未实现，周期扫描仅补充未覆盖query，不采安全兜底。保留原trace Daily/primary字段，不改历史日期与分数。
<!-- daily-books-trace:SF-2026-ARXIV-2606-19692:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-19719:start -->
- `SF-2026-ARXIV-2606-19719` — Daily `2026-06-19`；primary `arXiv:2606.19719v1`；Books review `books-review:SF-2026-ARXIV-2606-19719`。

  **本日已核采用边界：** `Closing the Calibration Gap in Semantic Caching`归属`AGENT-RAG`；仅GT-pair排序不能代selected-top1 valid-fire，须固定候选身份/阈值/正例人口验收；此前calibration decomposition与CRR正面采用撤回，中心争议及重开见本日A12/sole§17。旧Daily字段仅历史追溯，不证明正确或本窗日期。
<!-- daily-books-trace:SF-2026-ARXIV-2606-19719:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-21777:start -->
- `SF-2026-ARXIV-2606-21777` — Daily `2026-06-20`；primary `arXiv:2606.21777v1`；Books review `books-review:SF-2026-ARXIV-2606-21777`。

  **已吸收的语义增量：** retrieval verifier telemetry 应保存 evidence coverage、置信校准与 abstention，verifier 分数不能直接改写知识库
<!-- daily-books-trace:SF-2026-ARXIV-2606-21777:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-16973:start -->
- `SF-2026-ARXIV-2607-16973` — Daily `2026-07-19`；primary `arXiv:2607.16973v1`；Books review `books-review:SF-2026-ARXIV-2607-16973`。

  **已吸收的语义增量：** 新增证据边界：Tenant allowlists are applied inside the retrieval kernel before scoring/admission, avoiding post-filter over-fetch; a separate codebook-oblivious scalar-quantization branch removes corpus-trained codebooks but does not eliminate vector leakage. 该 delta 已进入 `books/part-07-agent/76-rag.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-16973:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2608-01311:start -->
- `SF-2026-ARXIV-2608-01311` — Daily `2026-08-03`；primary `arXiv:2608.01311v1`；Books review `books-review:SF-2026-ARXIV-2608-01311`。

  **已吸收的语义增量：** RH-RAG 把隐私约束下的长文生成拆为全局 outline、带 bounded coherence memory 的分段写作，以及由 NLI/attestation 驱动的事实检查与返工。文学、金融与法律实验说明该 pipeline 在作者的 7B–8B 本地模型设置中可改善 grounding/coherence；公开文本可能已进入预训练语料，通用 NLI checker 会增加误拒与 revision 成本，因此不等于对新颖私密文档的独立保证。
<!-- daily-books-trace:SF-2026-ARXIV-2608-01311:end -->

- `SF-2026-ARXIV-2604-20849` — [SPIRE v1 PDF](https://arxiv.org/pdf/2604.20849v1)，§2.1–2.3/§3.1–3.2、§4.1–4.3/Table1：path-set身份与global/local view分开，延迟展开和同文结构合并；helpful比例非答案准确，encoder/filter及粒度成本分开。source→owner及实际正文与相邻衔接写后非作者root复核通过；未复现实验，不采用HTML后发日期口径或跨修订稳定保证。[同作者 Zenodo 先行公开](https://zenodo.org/records/19441410)已反驳原04/24 Daily first-public 归属，故不沿用该日6分与本窗整合计数；真实日报 owner 待精确时间/版本核定，见 `papers/2026/04/_sources/daily-20260424/V3_ROOT_SPIRE_FIRST_PUBLIC_CORRECTION.md`。

<!-- daily-books-trace:SF-2026-RETRIEVALROUTER:start -->
- `SF-2026-RETRIEVALROUTER` — Daily `2026-08-27`；primary `arXiv:2608.25625v1`；Books review `books-review:SF-2026-RETRIEVALROUTER`。

  **已吸收的语义增量：** 当前书稿 diff 已把以下长期机制写入该 owner：冻结 Qwen3-0.6B 主体并以 LoRA query encoder 和 soft reward target，在五类 pipeline 间按 nDCG/latency 权衡逐 query 路由；并保留边界：需同时维护约 40GB 多索引；query-only 看不到 document layout，未验证跨域 routing，oracle gap 仍大。 相邻章节对读：books/part-07-agent/75-context.md#L72;books/part-07-agent/77-memory.md#L113。Context 拥有 assembly，Memory 拥有长期 read/write；逐 query retrieval pipeline selection 属于 RAG。
<!-- daily-books-trace:SF-2026-RETRIEVALROUTER:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2605-01302:start -->
- `SF-2026-ARXIV-2605-01302` — Daily `2026-05-05`；primary `arXiv:2605.01302v1`；Books review `books-review:SF-2026-ARXIV-2605-01302`。

  **写回边界：** 在 relevance 与 sufficiency 之间加入 query-robustness sensor；critic 只能暴露迎合错误前提的风险，不能替代原始 evidence、事实判断或 answer gate。作者结果不提供跨 corpus 的事实概率或固定阈值。
<!-- daily-books-trace:SF-2026-ARXIV-2605-01302:end -->

- `SF-2026-ARXIV-2603-04384`：[AgentIR exact-v1](https://arxiv.org/html/2603.04384v1) §3.2–3.3、§4、§5 Tables 2–3；采用当前 reasoning+query 与检索适配的互补输入机制，保留完整历史反例、trace 可得性和局部评价边界；未复现实验。Daily 2026-03-06，实际写后非作者 root 复核通过。

- `SF-2026-ARXIV-2602-00238` — Daily `2026-02-04`；[DIVERGE exact-v1](https://arxiv.org/html/2602.00238v1) §3–7及B/C。6分设计反证深入，只采用输入检索与同query输出多样性分权；claim抽取/embedding阈值、质量judge与额外搜索预算均有限。主文100query与C.1的200subset不合并，GPT5-mini质量4.342低于baseline4.578，不照录全部配置仅微降约.04；未有matched额外call对照，不授单组件因果、真实观点数或效率保证。未复现实验；root必要原源/当前owner写前通过，root实际正文及前后交接写后通过，日级Gate通过。

- `SF-2026-ARXIV-2512-24268` — Daily `2026-01-02`；[RAGPart & RAGMask: Retrieval-Stage Defenses Against Corpus Poisoning in Retrieval-Augmented Generation exact-v1](https://arxiv.org/html/2512.24268v1) §3.1–3.2、§4 ASR/SR、§6 single-poison mix假设与§7。6分保证边界/gap深入，仅采用embed-before-mix、top-p多候选非决策多数保证、mask probe支持集与成本；retrieval非answer安全，贴题假事实非truth detector，不授所有攻击免疫或实时SLO。未运行代码；root必要原源/owner通过，实际正文/前后邻接及末注写后经root非作者复核通过。

- `SF-2026-ARXIV-2512-23836` — Daily `2026-01-02`；[Large Language Models Are Poor at Signaling Their Ignorance When Given Irrelevant Context exact-v1](https://arxiv.org/html/2512.23836v1) §2、§3、Figures 5–7。6分具体gap深入，仅采用顺序负窗口暴露与 first-positive 条件人口的分账：BM25/Wikipedia、KILT 三个 QA 数据集及单 Gemini 1.5 Pro 的有限证据，不授全模型幻觉率、独立错误假设或提示必然修复。原文 token 口径不合并为普遍成本优势；未复现实验。root 必要原源/owner 写前通过，实际正文/前后邻接及末注写后经root非作者复核通过。

- `SF-2026-ARXIV-2601-05503` — Daily `2026-01-13`；[Over-Searching exact-v1](https://arxiv.org/html/2601.05503v1) §3–5.4。原评分保持，具体owner差额深入；采用可答/应abstain双人口及intent未定先clarify；fixed TPC/judge与few-shot过拒绝反侧。未运行代码或复现实验；root实际必要源/现owner写前核通过并授窄锁；root已实际核正文/前后邻接及末注，非作者POST通过。

- `SF-2026-ARXIV-2601-09028` — Daily `2026-01-16`；[exact-v1](https://arxiv.org/html/2601.09028v1) §3.2–3.4/4.2/4.4、Table2、5.3–5.5与AppD。6分quality-proxy进入decoder的具体gap深入，只采用显式指标的内部消费接口/lineage；Eq2/3与AppD维度/负值monotonic问题不采精确recipe，proxy非truth，在线ranker/QPP与训练成本、聚合/noisytraining未孤立和普通packing退路邻近。root必要原源/owner写前通过，root实际两段、邻接与末注POST通过，锁释放；未运行artifact或复现。

- `SF-2026-ARXIV-2601-09159` — Daily `2026-01-16`；[exact-v1](https://arxiv.org/html/2601.09159v1) §3.1–3.3/4、Table1–2、ANN/CSR 与必要配置。6分partition leafcode/collision metric具体gap深入；不采附录entropy/bit independence/correlation证明，保留base encoder、建树/映射成本和质量反侧。root必要原源/owner写前通过，root实际两段/邻接及末注非作者POST通过，锁释放；未运行artifact或复现。

- `SF-2026-ARXIV-2602-06526` — Daily `2026-02-10`；[DREAM/BRIDGE exact-v1](https://arxiv.org/html/2602.06526v1) §3.2/4.1–4.3/5.2、AppI及必要B/E/F/H/J/K。6分评价反证差额深入，仅采用 judged pool/qrel/Unknown 的评价身份与未标 top-k 补核后复验排名/归一分母，不授自动标签准确、未来检索池无偏或参数知识因果归因。25检索池、三LLM预过滤、人审残余偏差及成本邻近；标签变化不是系统性能改善。未运行代码或复现实验；root必要原源/具体owner写前通过，root实际两段、前后邻接与末注非作者POST通过，锁释放；不授日级Gate。

- `SF-2026-ARXIV-2602-09517` — Daily `2026-02-12`；[SAKE exact-v1](https://arxiv.org/html/2602.09517v1) §3–6、Tables1–3与局部位置/repeat/stack-only反侧。2+2+2=6，具体reader双视图差额深入；保留交错history，副本在旧reasoning前编码，非retriever metric、删历史或truth认证。GAIA/Hotpot退步、token成本与KV复用仅系统推断近正文；hardware/precision/总E2E cost未披露，未核实现或复现。独立reviewer必要source、root具体owner写前通过，实际正文/邻接与末注经root实际非作者POST通过、窄锁释放；不授日级Gate。

- `SF-2026-ARXIV-2602-09616` — Daily `2026-02-12`；[Argus exact-v1](https://arxiv.org/html/2602.09616v1) §3.2/4/5/7、Tables1–2与D.2–3。2+2+2=6，具体索引前风险探针接口差额深入，只采用固定retriever/KG竞争人口→entity选择→额外view，RPS非校准失败概率/外证真值。Jina合成退步、等膨胀选择未控与新增成本近正文；未核实现/复现。root必要source/owner写前通过；实际正文、邻接与末注经root非作者POST通过，窄锁释放；非日级Gate。

- `SF-2026-ARXIV-2602-09229` — Daily `2026-02-12`；[Embedding Magnitude exact-v1](https://arxiv.org/html/2602.09229v1) §3/4.1/5/6与B。2+1+3=6，具体训练/推理norm分责差额深入，fixed query正scale不改rank但训练温度/梯度不同、docnorm可改rank；scratch/FT及Dot仍对称反侧近正文。不授普适task-symmetry律/免费quality，未复现。root必要source/owner写前通过；实际正文、邻接与末注经root非作者POST通过，窄锁释放；非日级Gate。

- `SF-2026-ARXIV-2602-10380` — Daily `2026-02-13`；[exact-v1](https://arxiv.org/html/2602.10380v1) §3–5 aligned/repeated/no-label对照及预算反侧；只采oracle granularity×label条件，不采冲突delta、无泄漏或abstention因果。root必要源与实际owner PRE通过，具体差额受影响深入；实际正文/完整邻接与末注已经root非作者实际POST通过，窄锁释放，不授日级。未核代码或复现。

- `SF-2026-ARXIV-2602-15156` — Daily `2026-02-19`；[Panini exact-v1](https://arxiv.org/html/2602.15156v1) §2–4/6、AppendixG/Table19。2+2+2=6，RICR QA/答案实体驱动的读写接口差额受影响深入；GSW表示不当本篇首创，减少answer-context不授总成本下降，100.1min/3.3s对dense1.9min/1.3s反侧近正文。派生QA/链score不授truth或证据充分；开放模型边缺失、叙事/多模态、更新删除成本保留。root必要原源/实际76及75/77邻接PRE通过并授窄锁；root已实际顺读正文L110–133及末注，非作者POST通过，窄锁释放；未核代码或复现，未授日级Gate。

- `SF-2026-ARXIV-2602-12727` — Daily `2026-02-17`；[exact-v1](https://arxiv.org/html/2602.12727v1) 必要方法/关键控制/直接限制；2+1+2=5，具体owner差额定点深入。仅采用正文条件机制；相关理论/效果强保证隔离，成本与回退近正文。root必要原源/actualowner PRE通过并授窄锁；作者正文/完整邻接已顺读，root非作者实际正文/完整邻接/末注POST通过，窄锁释放，未核实现或复现，非日级Gate。

- `SF-2026-ARXIV-2602-13179` — Daily `2026-02-17`；[exact-v1](https://arxiv.org/html/2602.13179v1) 必要方法、关键对照与直接限制；2+1+2=5，实际 owner 差额深入。视觉query repair identity/语义与真实tool-v-oracle、retriever-v-reader分账；Nomic pair数值隔离。root 必要原源/owner PRE通过并授窄锁，作者完整邻接已顺读，root非作者实际正文/完整邻接/末注POST通过，窄锁释放；未运行artifact或复现，非日级Gate。

- `SF-2026-ARXIV-2602-16299` — Daily `2026-02-20`；[MICE exact-v1](https://arxiv.org/html/2602.16299v1) §3/4.1/4.3/4.4/5。2+1+2=5，单向 query 读 frozen document 与 query self-attention 差额深入；mask需重训、跨域负侧、减少层/参数共因、未full indexing、缓存刷新成本保留。不授完整服务SLO。root必要原源/actual owner PRE通过；作者及root实际正文/完整邻接/自身末注顺读，非作者POST通过，窄锁释放；未核代码或复现，非日级验收。

- `SF-2026-ARXIV-2602-16974` — Daily `2026-02-21`；[exact-v1](https://arxiv.org/html/2602.16974v1) §3–4.5、Table4必要人口及正例；2+2+2=6，pre/post编码chunk边界与竞争人口差额深入，仅平均/指定配置反转，不授全部chunk退步或窗口/评价单位同一；反侧、额外成本与原方案回退近正文。root必要原源/actual owner PRE通过；作者正文/完整邻接及末注已顺读，root非作者实际正文/完整邻接及末注POST通过，窄锁释放；未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-16609` — Daily `2026-02-20`；[exact-v1](https://arxiv.org/html/2602.16609v1) §2/3.1/3.2 Table3/4。2+1+2=5，dense→late-interaction训练阶段与prompt×微调强度接口差额深入；额外scale/训练预算混杂，不采多向量预训练唯一必要、99.4%生命周期或隐式query expansion因果；阶段/长度/索引与旧路线成本近正文。root必要原源/actual owner PRE通过；作者及root非作者实际正文/完整邻接/自身末注已顺读，POST通过，锁释放，未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-18425` — Daily `2026-02-24`；[RVR exact-v1](https://arxiv.org/html/2602.18425v1) §3/Algorithm1、§5.2/6.1–6.6。2+2+2=6，query+relevance-selected context→missing-evidence retriever训练接口具体差额深入；最终集补未全部verify文档、goldsubstring非语义oracle、错误冗余plateau、budget/domain与双训练/index/verification成本近正文，不授完整证据或free迭代。root必要source/actual owner PRE通过并授窄锁；作者实际正文/完整邻接及末注顺读、root非作者实际正文/完整邻接/自身末注POST通过，锁释放。未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-16136` — Daily `2026-02-20`；[Retrieval Collapse exact-v1](https://arxiv.org/html/2602.16136v1) §3.2–3.3、§4–5 与直接限制。2+2+2=6，corpus/exposure/citation/answer 四人口评价接口差额深入，非理论突破；origin 非 truth、CCR 非隐藏 use，two scenarios 非真实时序证明，同 family/独立 judge 权限与额外审计费用近正文。不授已实现防御或真实生态定律。root 必要源/实际 owner PRE 通过；root非作者实际正文/完整邻接/自身末注 POST通过，窄锁释放；未运行 artifact 或复现。

- `SF-2026-ARXIV-2602-16375` — Daily `2026-02-20`；[exact-v1](https://arxiv.org/html/2602.16375v1) §3、§4/Tables2/5、REINFORCE/scale必要反侧。2+1+2=5，content/独立停止长度与生成标识预算接口差额深入；频率weighted非catalog平均，固定token更多event非同event因果，collision唯一ID/冷尾/训练成本及旧标识回退近正文。root必要原源/actual owner PRE通过并授窄锁；作者正文/完整邻接实际顺读，root非作者实际正文/完整邻接/自身末注POST通过，窄锁释放。未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-17215` — Daily `2026-02-21`；[NotebookRAG exact-v1](https://arxiv.org/html/2602.17215v1) §4.2.1–4.2.4/Table1、§4.3–4.4、§6.5/7。2+1+2=5，executable dependency-closure 检索单位的具体owner缺口深入；非线性log/未知mutation、同840对used-column标注与重跑/调试费用近文，不授完整静态语义、安全沙箱、运行正确即数据真值或公平总体收益。root必要原源/actual owner PRE通过并授自身窄锁；实际正文及邻接已由作者顺读，root非作者实际正文/完整邻接/自身末注POST通过，窄锁释放。未运行代码或复现，非日级验收。

- `SF-2026-ARXIV-2602-17366` — Daily `2026-02-21`；[RPDR exact-v1](https://arxiv.org/html/2602.17366v1) Eq8/9、§4.2–4.3、Appendix B/§8。2+1+2=5，具体owner差额深入；训练query往返selector区分index增强；matched random/频繁切片反退、singlefact与inverse/finetune费用近正文。root必要原源/actual owner PRE通过并授窄锁；作者实际正文/完整邻接已顺读，root非作者实际正文/完整邻接/自身末注POST通过，锁释放。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2602-18734` — Daily `2026-02-25`；[exact-v1](https://arxiv.org/html/2602.18734v1) §3.3/4.1/4.3–4.4、Algorithm1。2+1+2=5；自更新 reader 的历史成功标签与 K1→K3/7 消费差额深入，consumer/exposure 人口、初始标签和双模块成本近文，不授因果效用或严格 GRPO。root实际必要原源/owner PRE通过授两段窄锁；作者实际正文/完整邻接/自身末注顺读及限定diff-check通过，root 非作者实际正文、完整邻接与自身末注 POST通过，窄锁释放。未核实现/复现，非日级验收。

- `SF-2026-ARXIV-2602-17654` — Daily `2026-02-21`；[exact-v1](https://arxiv.org/html/2602.17654v1) §3/4.3–4.4、同backbone对照及分级标注/反侧。2+1+2=5，partial grade在不同pair正/负角色与保原negative缺口深入，不授cardinal utility/score校准；同judge/未见query人口、增广反退和训练/索引成本近文。root必要原源/actual owner PRE通过并授窄锁；作者实际正文/完整邻接已顺读，root非作者实际正文/完整邻接/自身末注POST通过，窄锁释放。未核实现或复现，非日级Gate。

- `SF-2026-ARXIV-2602-21477` — Daily `2026-02-27`；[Pancake exact-v1](https://arxiv.org/html/2602.21477v1) §4.3–4.4/§5，blocks83–101/104–141。2+2+3=7，各scope coarse图的portal联结与staticcluster agent-specific fine IDs/单payload差额深入；scope非ACL、heuristic earlyexit非recall、双驻留/split成本及独立索引回退近文，不用Eq88概率或26×生产倍数。root必要源/actual owner PRE通过授一段窄锁；作者正文/完整邻接/自身末注已实际顺读，root非作者已实际独读正文/完整邻接/自身末注，POST通过，窄锁释放，未核代码或复现，非日级Gate。

- `SF-2026-ARXIV-2602-22427` — Daily `2026-02-28`；[HubScan exact-v1](https://arxiv.org/html/2602.22427v1) §3–5/blocks49–90、112–123、141–186。2+1+2=5，alert-budget crowding实际差额深入；AUC与有限top-H、自然hub与恶意truth分开，域代表性/污染与扫描费用近文。root必要原源/actual owner PRE通过并授单段及自身末注窄锁；作者实际正文及完整邻接顺读，root非作者实际正文/完整邻接/自身末注POST通过，窄锁释放。未核实现/复现，非日级Gate。

- `SF-2026-ARXIV-2601-05588` — Daily `2026-01-13` 增量；[ARR exact-v1](https://arxiv.org/html/2601.05588v1) §3条件表达力、§4 item/trie marginal、§5/Table2。2+2+2=6，actual owner排序目标差额深入；rank teacher非human/greedy非全库beam/nDCG与R@1反侧近文。独立原证/owner PRE通过、root授Ch76窄锁；作者完整局部邻接顺读，root非写入者实际123–149完整邻接及本末注POST PASS，窄锁释放。未核artifact/复现，非日级Gate。

- `SF-2026-ARXIV-2601-05866` — Daily `2026-01-13` 增量；[FACTUM exact-v1](https://arxiv.org/html/2601.05866v1) §3、§4.3–4.6/Table2–3。2+2+2=6，internal telemetry与外部groundedness分责具体差额深入；ARGUE proxy/少量人审、PAS仅LR反转和模型/长度混杂近文，不授truth/因果。独立原证/actual owner PRE通过，root授groundedness邻接窄锁；作者完整局部邻接顺读，root非写入者实际914–940完整邻接及本末注POST PASS，窄锁释放。未核artifact/复现，非日级Gate。

- `SF-2026-ARXIV-2601-08773` — Daily `2026-01-15`补充；[exact-v1](https://arxiv.org/html/2601.08773v1) §5–6/Alg1、§7–11/14。3+1+2=6，extract成功门限导致vector corpus shrinkage/费用混杂的具体gap深入。独立source manifest不由graph数量自证完整；三Java repo/45题、人验/统计proxy与reflection/dynamicdispatch反侧保留，不归因单LLM机制，不授AST完整静态语义。root必要原源/actual owner PRE通过授窄锁；作者实际新段/完整邻接/自身末注顺读，root实际57–78完整邻接与自身末注POST通过，窄锁释放。原项目exactSHA42paths无更早完整本稿信号，早artifact不等paperfirst-public。未运行artifact/复现，非日级。

- `SF-2026-ARXIV-2601-07125` — Daily `2026-01-14`增量；[ReinPool exact-v1](https://arxiv.org/html/2601.07125v1) §3–4/Table1，2+1+2=5，ranking-trained binary mask→mean单向量具体差额必要深入；synthetic query人口/训练与构建费用、empty-mask/query-pool未闭合、vector dimensionality非bytes/QPS与rare/OOD回退近正文。Table1相对/绝对及Max平均冲突隔离，不自修、不授全部76–81%或NDCG即grounding。root必要原证/actual owner完整邻接PRE通过并授Ch76单段窄锁；作者实际正文/完整局部邻接与本末注已顺读，root非作者实际435–475完整邻接、新正文456及自身note1629 POST通过，窄锁释放。未核artifact执行或复现实验，非DAY。

- `SF-2026-ARXIV-2601-08545` — Daily `2026-01-15`补充；[exact-v1](https://arxiv.org/html/2601.08545v1) method Eq1–14、Tables2–4、迭代及Appendix指标。2+1+2=5，failed-patch edit成为下一轮reference retrieval proposal的具体差额深入；same-problem corpus/embedding identity、fixture非完整语义、B-F1通过门条件化及迭代额外调用/未matched预算保留。review_jan15_delta必要原源/actual owner PRE通过，root授单段+自身末注锁；作者实际正文/完整邻接及本末注已顺读，review_jan15_delta非作者actual正文/完整邻接及本末注POST通过，锁释放。Eq10符号不统一不作solver recipe，未运行代码/复现，非DAY。
<!-- supplement-20260122-review-note -->

- `SF-2026-ARXIV-2601-12904` — Daily `2026-01-22`增量；[FusionRAG exact-v1](https://arxiv.org/html/2601.12904v1) §3.1–3.2/4/5.3.3/7。3+2+3=8；只采用邻域预交互→查询相关选择重算的质量/成本分支；immutable共享/private overlay与cache身份是设计推断而非已核实现。相似非传递、注意非事实权威、offline更新与低复用成本近正文，不采用headline倍数或exactness。root实际必要原源/owner PRE通过并授窄锁；作者实际正文与完整邻接顺读，root非作者actual POST通过，窄锁释放。未核实现或复现，不授日级验收。

- 2026-01-28 来源遗漏补查，arXiv:2601.18579v1：必要 Source 复用本日具名独核，root 实际正文邻接与逐字 PRE 通过后授本段及自身末注窄锁；已写入，resume_20260128_audit 非作者实际正文、完整局部邻接及自身末注 POST 通过（Ch31 段分隔亦已独核），窄锁释放。采用范围、直接反侧与回退近正文保留；未核 artifact/复现。<!-- source-family:SF-2026-ARXIV-2601-18579 -->

- `SF-2026-ARXIV-2602-09839` — Daily `2026-02-12`补遗漏；[exact-v1](https://arxiv.org/html/2602.09839v1)。本日必要方法、关键评价与直接反侧经root独立Source限定通过，actual owner/完整局部及逐字拟文PRE通过后授本段/本人末注窄锁；作者已落实最小差额，review_20260214非作者实际新正文、完整局部邻接与本人末注POST通过，root已实际读独立具体记录，窄锁释放，不授DAY。原件、配置与隔离保证见本日具名review；未核实现/复现，保留旧基线、费用及失败回退。

- `SF-2026-ARXIV-2603-09185` — Daily `2026-03-12`补查；[DEO exact-v1](https://arxiv.org/html/2603.09185v1) §3–5/7、Eq4/Tables1–6，2+1+2=5。query-only 向量优化差额深入；吸引与一致性权重对排斥权重的有界条件为直接代数分析，c=0可平坦或无下界，不授作者全配置收敛或整篇中心Disputed。分解judge/有限ranking与端到端费用分开，negative子查询不等事实反证、授权或硬过滤；root实际必要原源/原日期/actual owner逐字PRE通过并授两段与本人末注窄锁，作者实际写后顺读，待root非writer actualPOST。未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2603-08429` — Daily `2026-03-11`补查；[One Model Is Enough exact-v1](https://arxiv.org/html/2603.08429v1) SUP_CORE_08429.txt95–281/463–476必要§3–6/T1–4/Limitations/B，2+2+2=6；原生AR hidden mapper与在线query encoder具体差额深入，teacher建库与全链费用/质量退路近文，T1数值/统计人口细节保本日证据。review_mar11_continue实际必要Source、Ch76 owner/逐字PRE及root实际原源/邻接通过，root授AgentIR完整两段后单段与自身注；作者实际335–375旧邻接与Ch75/77交接读。作者实际写入/顺读新正文完整邻接，review_mar11_continue非writer实际335–379完整邻接/新351及本人1708注POST通过，root已释放本项锁，不授DAY、实现或复现。

- `SF-2026-ARXIV-2603-09341` — Daily `2026-03-12`补遗漏；[TaSR-RAG exact-v1](https://arxiv.org/html/2603.09341v1) §3.1–3.6/Eq1–27、Tables1–4/§4必要反侧与E，2+1+2=5。池内有序类型/变量 binding 差额深入；head/tail 匹配不授关系证明，错误传播、固定池漏召回及表/消融协议冲突近文保留。mar12_independent_continue 非作者实际 Source/date/owner/逐字 PRE 通过，root 窄写单段及本人末注，非写入者另读实际完整邻接与本人末注并回对原证的 POST 通过，窄锁释放；未核全部附录/图像/代码或复现，不授 DAY。

- `SF-2026-ARXIV-2603-08877` — Daily `2026-03-12`补遗漏；[BCAS exact-v1](https://arxiv.org/html/2603.08877v1) §3–7、Tables1–2。2+1+2=5，call禁用与事后completion计量差额深入；不采全域单调、三次默认、硬预算或Agent相对单步增益，池大小混杂/模型和任务反侧、完整成本口径近文。mar12_independent_continue 非作者必要 Source/date/actual owner/逐字 PRE 通过，root 窄写单段与本人末注；非写入者实际顺读完整局部及末注、回对原证与逐字 PRE 的 POST 通过，窄锁释放。未核代码、全图像或复现，不授 DAY。

- `SF-2026-ARXIV-2603-10913` — Daily `2026-03-13`补遗漏；[LLM2Vec-Gen exact-v1](https://arxiv.org/html/2603.10913v1) §3–6、Tables1–4、AppA必要配置。2+1+2=5，离线自产响应/外部teacher目标与冻结base后缀双目标、线上response-oriented编码接口差额深入；均值与负切片、检索/中间解码/事实来源/安全分责和完整费用近文。mar13_admission_review实际必要Source、owner与两段PRE通过，root只在query-only分支后窄写两段；非写入者实际顺读新增、完整局部与本人末注并回源的POST通过，窄锁释放，不授DAY、实现或复现。

- `SF-2026-ARXIV-2603-17533` — [NEO exact-v1](https://arxiv.org/html/2603.17533v1)：必要v1§3–4、B1–3及C/D稳定性/F失败边界；采用typed SID与text混排的有限目录约束接口，不授唯一对象、语义/解释正确、最终语言保持或开放RAG替代；未核代码、未复现。

- `SF-2026-ARXIV-2603-17387` — [CRE-T1 exact-v1](https://arxiv.org/html/2603.17387v1)必要§3–4/Eqs1–7/Tables1–3及同v1 PDF A1–3用户页11–13；只采用query生成后特殊token向量/doc单forward索引的非对称分支与ranking-proxy边界。保假想教师细节/grounding未验、任务反退、索引与完整费用责任；不采最优推理、contrastive普遍失效、全pipeline替代或低开销保证，未核代码/复现。

- `SF-2026-ARXIV-2603-18409`：[TopoChunker exact-v1](https://arxiv.org/html/2603.18409v1)，必要§3.1–3.3、§4.1–4.4/Tables1–2、Limitations与Ethics人口；仅抽取路由→共享SIR/atomic与容量→局部上下文接口。保OCR传播、ID/树合法非语义真值、粒度/文本混杂、复杂文件token反侧、作者盲评与全費/串行延迟；不授普遍最优、语义完整/生产保证，未核全部prompt/图、代码或复现。

- `SF-2026-ARXIV-2603-19008` — [HCQR exact-v1](https://arxiv.org/html/2603.19008v1)必要§3–6/Eq1/Tables1–6及Limitations；仅假设控制三角色检索而默认不直接交generator的接口。保间接锚定、有限医疗选择题/语料、角色消融预算及judge/gold依赖、Useful不等充分支持与全费；不采普遍三路最优、唯一因果、线上真值或临床安全，未核代码/附录全prompt/复现。

- `SF-2026-ARXIV-2603-19097` — [DaPT exact-v1](https://arxiv.org/html/2603.19097v1)，必要§2.1–2.3/Eqs1–4、§3.1–3.3/T1–2。仅原语言/英语独立子问题与双检索候选接口；相似融合无环、完整父依赖/重试终止、judge真值与全费用不获认证，译题人口/top-k混杂及EM/F1、语言反退近文。未核代码/复现。

- `SF-2026-ARXIV-2604-00242` — Daily2026-04-03；[exact-v1](https://arxiv.org/html/2604.00242v1)§2–4/Tables1–2及必要0.A，2+1+2=5，仅document-to-query span readout与index/inline费用分责；不自补Eq4索引，保positive-only/no-evidence资格、recall/有限人评、110/140M冲突与全部费用，不授faithfulness/truth/服务SLO，未核实现/复现。

- `SF-2025-ARXIV-2509-20354` — Daily2025-09-25补Sep24机构研究披露；[EmbeddingGemma exact-v1](https://arxiv.org/html/2509.20354v1) §2.1–2.3/Eqs1–5、§3/Tables2–4及量化Table1，2+2+2=6。仅采用Q/P+/可选P-的teacher-vector监督对象差额，hardnegative限定高质量fine-tuning阶段；成熟GOR/MRL/QAT、未隔离matching收益、子任务反侧与全费用保留，不补造matching实现或无损/因果保证。Feynman独核§12必要Source/具体owner/两段PRE通过，root授唯一锚点两段及本人note窄锁；Carson实际写入并顺读正文/完整局部邻接及本note，Feynman非writer实际POST§15通过，root已实际回读正文/完整邻接/本note与限定diff并接纳，窄锁已释放。未核代码/权重/复现，不授DAY或计数。

- `SF-2025-SEARCHR3-20251009` — Daily2025-10-10补Oct09原作者preprint/model发布事件；[Search-R3 exact-v1](https://arxiv.org/html/2510.07048v1) §5/Algorithm1及必要§3/4.1/6.1–6.4，2+2+2=6。仅采用训练encoder变化下正/难负邻域选择性刷新造成混代表示的状态分支与验收责任；模型步/刷新代/统一检查集是工程要求，未授全索引同版本、staleness界、exact reward或生产效率。原Eq5方向、S/Sk与后v2修正、Small-only/逐metric反侧和缺匹配消融均保留，不补可执行loss或追认旧实现。root本日独核§6实际Source/唯一owner/一段PRE通过并授窄锁；作者按锁写入一段及本人末注，实际顺读完整局部邻接；root非writer实际§8顺读正文/完整邻接及本人末注、回原证，POST通过，本次只同步已发生结论，root已最终读回确认，窄锁已释放。未核代码/模型加载/实验复现，不授本轮DAY或计数。

- `SF-2026-ARXIV-2604-06163` — Daily2026-04-09补Apr08自然日；[Data, Not Model exact-v1](https://arxiv.org/html/2604.06163v1)必要§3–5/Tables3–4与E2/E3/I1，2+2+2=6。只采监督artifact→source preference诊断与采样/投影的受限分支；保条件非退化与局部近似、false negatives/相关性反退、provenance权限及全费用，不授encoder必然偏好、公平或truth。root独立Source/日期/actual owner及逐字PRE通过后授两段与本人末注窄锁；作者实际写入并顺读完整局部邻接与本人注，root非writer实际完整局部邻接及本人注POST通过；作者同步注后最终实际读回，窄锁释放。未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2604-09492` — Apr14补Apr13，exact-v1§3/3.1–3.2/4.3–4.5/T2–4/F5，2+1+2=5具体在线参照预算gap深入；仅generated τ2 reference与Dyn/Avg、listwise共pivot window/stride分责。不采relevance真值/普适parallel排名或Eq> <未闭完整recipe；保200–512token/UMBRELAproxy/BM25早截反退/firstretriever依赖/F5四seed非全表、SU含generation但hardware/precision/concurrency/SLO未披露及全部费。reader必要Source/date有效，reader finalPRE实际通过；supp_apr14_reader实际正文/完整上下邻及本人末注POST通过，作者已实读回；未核实现/复现。

- `SF-2026-ARXIV-2604-12928` — Daily2026-04-16补Apr15，supp_apr16_author；[exact-v1](https://arxiv.org/html/2604.12928v1)必要reference-slot/Arc与评价反侧见R60，2+2+2=6，native hidden reference消费具体owner差额受影响深入。保d/fr单位未统一、GTreference／插入特权和TTFAT不含codec、全部fees，不授literal recipe/事实或实时SLO，未核实现/复现。R60Source/R84date有效，reader R60必要Source/R84 date/R88逐字PRE/R89实际单段、完整邻接及本人注POST通过；作者仅同步本人注并实际读回，不授DAY。

- `SF-2026-ARXIV-2604-13273` — Daily2026-04-17补Apr16，supp_apr17_author；[exact-v1](https://arxiv.org/html/2604.13273v1)§3/Eq1–4/§4.1–4.4/T1–3/F2，2+2+2=6，SID语义/namespace/旧consumer迁移差额深入。保未匹配补配/shareditem受限/BeautyFull与lowcutoff/greedy-Hungarian反側/10seeds/CPUexclude/全部rebuildfees，不采语义无损/零adapt/全费8.41×或generalRAGauthority，未核artifact或复现。root R48必要Source/date/R49当前owner/A32逐字PRE通过授两段＋本人注窄锁；作者真实保存并顺读完整邻接/本人注，root R51非writer实际正文/完整邻接/本人注POST通过，作者仅同步本注并实际读回，待root终读释放，不授DAY。

- `SF-2026-ARXIV-2604-12610` — Daily2026-04-16补Apr15；[exact-v1](https://arxiv.org/html/2604.12610v1) III-A–D/Eqs1–16/Algs1–2、IV-A–E/TI–V/F3/VI，2+1+2=5。只conditionkey/完整tripletpayload分责，不授prooffaithfulness；弱标签/截proof/near-key去重、recall反側与全费近文。R114Source/R86date与resume_apr16_review实际A51逐字PRE通过/root授本窄位置，resume_apr16_review实际真实正文/完整邻接/本人注POST通过；作者仅同步此注并实际读回，不授实现/immutableproof或DAY。

- `SF-2026-ARXIV-2604-12503` — Daily2026-04-16补Apr15；[exact-v1](https://arxiv.org/html/2604.12503v1) §4.1–4.4/Eqs1–9、§5.1–5.8/T1–5/Limitations/AppA，2+1+2=5。只GNNsoftprompt→embedding-accessible smallselector→自然载荷closedconsumer；随机删边/噪声/共同成功交集费用限制近文。R111Source/R86date与resume_apr16_review实际A51逐字PRE通过/root授本窄位置，resume_apr16_review实际真实正文/完整邻接/本人注POST通过；作者仅同步此注并实际读回，不授补边truth/全请求净加速/实现或DAY。

- `SF-2026-ARXIV-2604-17257` — Daily2026-04-22补Apr21，supp_apr22_author_fresh；[exact-v1](https://arxiv.org/html/2604.17257v1) §3/Eqs1–10、§4.1/4.2/T1–2、§5.1–5.4/T3、Limit/AppB，2+1+2=5，固定reference按source构造target的具体差额受影响深入比较。只采用source条件target与训练/部署接口，不采精确clipping/向median保证、任务统计即语义噪声或通用性能；QwenCode反退、加性正则/统计/reference与受影响索引费用近文。root必要Source/实际owner/A11逐字PRE通过；作者真实保存两段及本人注，root非writer实际完整teacher前两段→新两段→后接负采样及本人注POST通过，窄lease释放，作者仅同步此注，不重复Source/POST。日期资格另核，不授实现/复现或日级。

- `SF-2026-ARXIV-2604-18206` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.18206v1)必要Source与本日SUP有效，原分5，具体接口差额必要深入。仅采用上述条件机制，支持/直接反侧与全费用近正文，不授一般无偏、真值、无损、安全或SLO。root实际owner/逐字PRE及保存正文、完整两侧与本人注POST均通过，窄lease释放；作者行政同步并实际读回；未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2604-18362` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.18362v1)必要Source与本日SUP有效，2+1+2=5，具体接口差额必要深入。采用上述受限机制，不授完整概率路径等价、语义真值、全任务质量或服务SLO；支持、反侧与全费近正文。root实际owner/逐字PRE、保存正文完整两侧及本人注POST均通过，窄lease释放；作者仅行政同步并实际读回。未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2604-22282` — Daily2026-04-28补Apr27；2+1+2=5，R28.27 actual§3～4/Limit/AppB/C/D8/E/H/date；Precision/Breadth预测选择非onlineGToracle，BCE/全局mapping/调用数与E分母未闭合，BF16/4H100训练和全费保留；作者actual拟文/完整肩部校准，未核实现复现，不授DAY。 reader actual owner/逐字PRE通过，root授指定单段+本人注窄lease；作者已保存并顺读完整邻接；reader R28.46实际非writer POST通过，root接纳并释放指定窄lease，仅行政同步本人注。

- `SF-2026-ARXIV-2604-25676` — Daily2026-04-30补Apr29自然日；[exact-v1](https://arxiv.org/pdf/2604.25676v1)必要Source、actual owner和逐字PRE见本日唯一SUP A11–14/R30-7–8。作者实际完整局部及相邻章节交接已读，非作者reader必要源/PRE通过，root授此单段+本人注窄lease；作者已保存；非writer supp_apr30_review_fresh实际新正文/完整两侧/本人注POST通过，root已接纳，空行修复有限读回通过，指定窄lease已释放。费用、反侧及旧路线近正文，不授强保证、实现验证或复现，不授DAY。

- `SF-2025-ARXIV-2504-21282` — Daily2025-05-02补May1；[exact-v1](https://arxiv.org/html/2504.21282v1)§2–3/4.1/5.2/6.1/6.4/T6，2+1+2=5，具体参数索引选择差额必要深入。Boyle仅采固定base/逐批FFN LoRA与候选分支选择，保实际串行/复制base并行费用、未来共享优化与命中分母/退步，不授端到端QA或无遗忘。root§8受限Source/评分、作者包§22当前owner/PRE及指定单段/marker/本人注许可已通过；作者已实际保存，root§11实际完整正文/两侧/本人及前注非writer POST通过并释放窄位；仅同步既成事实，不授DAY或复现。

- `SF-2025-ARXIV-2506-22056` — Daily `2025-07-01`补Jun30；[Universal Retrieval exact-v1](https://arxiv.org/html/2506.22056v1) §3.1–3.2/4.1–4.2/5.1–5.3/6及必要AppA。2+1+2=5，query/state/full/subtrajectory类型与temporal/semantic正例消费者的具体差额局部深入；保silver/假想HTML非真值、mini pool非全库、训练预算/全部费用及当前状态/工具验收，不授任意轨迹可执行或任务成功。原件HTTP200/curl28尾部未全传，已到必要域实际读，未重试/未核实现或复现。root本日ROOT_REPAIR_REVIEW§22必要Source/评分/具体gap与逐字PRE通过并授此窄位后，Boyle实际保存本段/本人注并完整读回；root§26实际新增/完整两侧/本人注及限定两层检查POST通过，接纳整合并释放窄位。外部cached全章29新增保护，本项自身4新增，不stage/unstage；不授本日DAY。

- `SF-2025-ARXIV-2505-00389` — Daily2025-05-03补May2自然日；[exact-v1](https://arxiv.org/html/2505.00389v1)§2.2/3–6及Tables2–7必要层，2+2+2=6，共享causal双readout/非对称支持与部署Rep2的具体差额深入。Ohm§49受限Source/6分通过，§50/52依据当前真实承载将唯一owner由初拟Ch12纠正为AGENT-RAG/Ch76，不重Source。保任务反退、非独立view、模板混杂/诊断非真值、索引迁移与全费，不采半FLOPs/普遍提速或未闭合recipe；未看曲线像素、核实现或复现。Ohm§55新Ch76逐字PRE通过，root实际完整读稿/当前邻接并授SemPA后指定单段/marker/本人注窄位；作者已实际保存/self-read，Ohm§58非writer完整新增/完整两侧/本人注POST通过，root已实际完整消费并接纳整合、释放该精确窄位；本注仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2505-00560` — Noether，Daily2025-05-03补May2；[exact-v1](https://arxiv.org/html/2505.00560v1)§3–8/Algorithm1/表1–3/A必要，Ohm129日证/current、154/156必要Source/2+1+2=5/唯一Ch76具体gap通过。仅固定可加score下posting完整消费与未读sum-max界、batch/重复计算取舍；保tie/空集/末端/数值guard未闭、S存储口径、scoring不含encoder/重建、Gowalla gBERT P95反退及全费。不采原未压缩模型无损/端到端64倍或所有ANN有损；未看图像素、核训练/索引/TensorFlow代码或复现。root已实读逐字稿/完整邻接并授本精确一段/本人注，作者已按稿保存并完整self-read；Ohm159已实际完整新增/两侧/本人注非writer POST通过，按root一次POST即生效授权，本指定窄位生效释放。本注仅同步既成事实，不授DAY。

- `SF-2025-ARXIV-2506-23100` — Godel，Daily2025-07-02补Jul1；[exact-v1](https://arxiv.org/html/2506.23100v1)§3–6/Eq1–4/Alg1/Tables2–6必要，2+1+2=5。只内部依赖→根因proposal→历史bug-fix检索的consumer分工；保模型标注/索引污染、perfectFL、预算与正确/可通过分母，原return/stop/topn口径不转执行recipe；不授CPG全依赖/根因真值/无污染或净降本。未看图/核代码/复现，绑定和退路为项目推断。root已协调指定单段/本人注；Newton§94真实非writer新增/完整两侧/本人注POST通过，已生效并释放指定窄位。

- Daily2026-05-09补May08：2605.06416v1§3、4.2–4.4/Tables1–2、A.5/G；5分，具体接口差额深入。仅采用检索条件状态与回答Context分门验收，保文学/三步/离线摘要与更新全费及任务反退；FirstK/submodular口径差异、全目标保证/精确配方不采。未核实现/复现；唯一AGENT-RAG。

- Daily2026-05-09补May08：2605.06235v1§3–5，5分Source R10通过；只采retrieval–verification的普通/gold-injected pool反事实诊断与style改写反退，保pool构造/LLM相关标注/不完备gold及全部费用；未核实现或复现。唯一AGENT-RAG。
- Daily2026-05-09补May08：2605.06647v1§3–4，5分Source R10通过；只采两侧扩词/DF上界与online非零接口，DF非truth，保离线预算/缺组件消融/answer-string非generated accuracy与局部反退；未核实现或复现。唯一AGENT-RAG。

- Daily2026-05-09补May08：2605.05674v1§3–5/A.3–A.4，5分Source R11通过；为局部hinge停止/残差累计漂移差额深入，只采参数路径条件，保ANN-v-semantic、Food/CIFAR反退与conjecture/gradient-flow非AdamW保证。未核实现或复现；唯一AGENT-RAG。
- `SF-2025-ARXIV-2506-22900` — Godel，Daily2025-07-02补Jul1；[exact-v1](https://arxiv.org/html/2506.22900v1)§2–5/Eq1–4/Alg1/Table1必要，2+1+2=5。仅全局召回/局部图文cost/reader两级接口；保marginals/scaling未闭、caption与judge人口/调参和全费，不采临床/最优transport/零memory保证。未看图像素/核实现/复现；绑定/原件回读与退路为项目推断，root已协调指定单段/本人注；已实际保存并作者完整自读；Newton§105真实非writer完整新增/两侧/本人注POST通过，已生效释放指定窄位。

- `SF-2025-ARXIV-2507-00216` — Boyle，Daily2025-07-03补Jul2；[exact-v1](https://arxiv.org/html/2507.00216v1)§2–5/8–9、A/B/D/F必要域与T1–3/A1–3/A5–6；2+1+2=5，条件参照→示例检索提案/生成consumer差额深入。保style标签/向量基点未闭、r=1非逐值等同、A6质量反退/低人审一致与完整费用，不授纯style方向/文化或语义保证；未核全热图/实现/复现。root本日§31必要Source/唯一owner/PRE通过并授此窄位后，已实际保存批准段与本人注；已完整self-read；root§32真实新增全文/完整两侧/本人注非writer POST通过，整合生效并释放此位，不授DAY。

- `SF-2025-ARXIV-2507-06838` — Godel，Daily2025-07-11补Jul10；[exact-v1](https://arxiv.org/html/2507.06838v1)§3–6/Limitations/Tables1–5/A.3实际必要，2+2+2=6。只采需求驱动jointsubset/reader交接，保第一阶段缺证、CoT与集合非truth、直接selection反侧/不同reader与全费；不授最优/100passage未来实现、token即延迟或安全。未读全模板/像素/代码或复现，mapping/独立验收与回退为项目推导；Newton81必要Source/6分与需求映射/variable-subset蒸馏有限逐字PRE通过；root已协调本指定单段/独立marker/本人注，已按稿真实保存，Newton86一次实际完整新增/完整直接两侧/本人注非writer POST通过，已生效并释放指定窄位；不代整日DAY。

- `SF-2025-ARXIV-2507-00521` — Boyle，Daily2025-07-03补Jul2；[exact-v1](https://arxiv.org/html/2507.00521v1)§2–4/Alg1–2/Eq1–4/T1–3必要实际读，2+2+2=6，Ch76浏览器计算/异步存储桥小gap深入。只采三层/真实完成与阶段延迟读取分责，保未闭wait/清L/启发式guard、无matchedrecall/100querytail、T2subsecond反侧及全费，不采743倍普遍加速/隐私证书。Crossref同题六作者Jul13仅出版角色；未核代码/trace或复现；root101已实际必要Source/当前owner/98.1逐字PRE与本人注通过并授指定单段，作者按批准稿真实保存；作者已实际完整自读新增/完整直接两侧与本人注，root103真实非writer完整新增/两侧/本人注POST及限定两层diff检查通过，第29实际整合生效释放；仅同步既成事实，不授DAY。
- `SF-2026-ARXIV-2605-11374` — Daily05-14补May13，2+1+2=5，作者v1§3–4/5.1–2/5.4–5/6/7/H及具名v5§3–4/结论/limits必要差额；不全版本重审。只采fixedencoder反馈query/搜索部署分责，保v1数字/means矛盾与v5多frontier/heldoutlosses、oracle/label/总费；未核实现/复现，root必要Source、actual owner与逐字PRE通过；独核实际域见本日SUP_REVIEW，不冒称作者全部域，root R20实际保存正文、完整直接两侧与本人注POST通过，窄位释放；非整日DAY。

- `SF-2025-ARXIV-2509-02033` — Noether，Daily2025-09-04补Sep3；[exact-v1](https://arxiv.org/html/2509.02033v1)§3–4.5/T5–6必要，2+1+2=5。仅双图producer与local/global标签分责，保空支持/heuristic/消融排序冲突/局部反退及全部费用，不采图truth/GLUE通用因果或生产保证，未核全表/代码或复现。Ohm§30真实必要Source/评分/具体owner/PRE通过，root仅协调完整multivector独立marker后/固定encoder PRF首段前本单段/独立marker/本人注，保11374整段与inline；已实际保存并经Ohm§36一次真实完整新增/直接两侧/本人注POST通过，本指定窄位即时生效释放；不预整日DAY。

- `SF-2025-ARXIV-2509-00303` — Noether，Daily2025-09-04补Sep3；[exact-v1](https://arxiv.org/html/2509.00303v1) exact-v1 §2–5/Alg1–4/Table1–2/图注必要，2+1+2=5。仅generation-only物理ordering路径/agreement预算，保伪码状态/末端未闭、peer相关/小模型反退、局部拟合与全费；不采准确sort recipe、普遍log-linear或生产SLO，未看图像/核代码/复现。Ohm§47–48实际必要Source/评分/具体owner/逐字PRE通过，root协调本完整Generated Pivot第二段后/集合互补首段前单段位；已按批准稿真实保存，作者已完整self-read；Ohm§68一次真实非writer完整新增/完整直接两侧/本人注POST通过，依root已协调本指定窄位即时生效释放。仅同步既成事实，不授整日DAY。

- `SF-2025-ARXIV-2509-02129` — Noether，Daily2025-09-04补Sep3；[exact-v1](https://arxiv.org/html/2509.02129v1)§3–5/T1–3/完整System/User prompt必要，2+1+2=5。仅直接pair读出/重复score分散惩罚接口，保采样variance非纯aleatoric、0/1有效guard未闭、top20召回/质量反退和全费，不采210倍普遍加速、地理真值或风险校准，未看图像/原输出/实现/复现。Ohm§60/64必要Source/评分/具体gap/逐字PRE通过，root已协调reranker完整引导后/Generated Pivot首段前本单段/独立marker/本人注；已按批准稿真实保存，Ohm§78一次真实非writer完整新增/完整直接两侧/本人注POST通过，按root既协调本指定窄位即时生效释放；不预整日DAY。

- `SF-2025-ARXIV-2509-02241` — Noether，Daily2025-09-04补Sep3；[exact-v1](https://arxiv.org/html/2509.02241v1)§3必要/3.4–3.5/4/T4/图注/5，2+1+2=5。仅chunk答案posthoc位置先验/稀有候选权重，保singleton幻觉/重复正确被罚、augmentation方向交互/短答案metric与全费，不采准确DBLguard/泛化法律或SOTA保证；未看全prompt/图像/人审原件/代码/复现。Ohm§66/69必要Source/评分/具体gap/逐字PRE通过，root已协调完整BERAG第二段及22678 inline后/Recall固定Context标题前本单段/独立marker/本人注；已按批准稿真实保存，Ohm§78一次真实非writer完整新增/完整直接两侧/本人注POST通过，按root既协调本指定窄位即时生效释放；不预整日DAY。

- `SF-2025-ARXIV-2509-02377` — Noether，Daily2025-09-04补Sep3；[exact-v1](https://arxiv.org/html/2509.02377v1) §2.1–2.2/3/4/Table1–2/5，2+1+2=5，仅未选首位token到不同query消费者的有限交接。保共同prefix、token/boundary/API可得性、filter反侧、本法较Q2K慢的对照/质量工作点和所有编码索引费用，不采free、通用token效率/SLO；未核图像/源码/复现。Ohm§81必要Source/评分/具体gap/逐字PRE通过，root已协调本指定一自然段/独立marker/本人末注；已按批准稿真实保存，Ohm§99一次真实非writer完整新增/完整直接两侧/本人注POST通过，按root既协调本指定窄位即时生效释放；不预整日DAY。

- `SF-2025-ARXIV-2509-03768` — Godel，Daily2025-09-06补Sep5；[exact-v1](https://arxiv.org/html/2509.03768v1)原Cicero§3–6有效层、Newton15实际3.3/3.4/4.3必要补域直接复用，2+1+2=5，双角色quota/余量packing具体差额深入。保足量候选前提、至少一条/全部条款/输出安全分账、100问同集调参及CPU检索/上下文单位与全费，不采合规/安全或E2E保证。未核代码/数据、像素或复现；作者实际读当前完整owner/两侧，Newton23逐字PRE与root本精确位已协调；本一自然段/独立marker/本人注已真实保存；Newton29一次实际非writer完整新增/两侧/本人注POST通过，按root已协调本指定窄位即时生效释放，不预整日DAY。

- `SF-2026-ARXIV-2605-15790` — Daily2026-05-19补May18；exact-v1 §3–7/Eq1–18/Al1–2/T1–4，A61.1/R139，2+2+2=6。只cohort位置proxy/固定μ分解/实际生成gate分责，保minimax不交换、T3/4实测超τ、拒答/parse/可行候选及所有grid与验证费；不授最优/公平/净服务SLO、代码或复现。

- `SF-2025-ARXIV-2509-04011` — Godel，Daily2025-09-06补Sep5；[exact-v1](https://arxiv.org/html/2509.04011v1)Newton77实际§2–8/10/Limitations/A.1完整检测协议及表图注直接复用，2+1+2=5；作者未第三Source。仅mention末内部V→类型条件projection→doc索引消费；保CascadeNER/goldspan/R oracle、5%英语人口、层/超参支持、NV/BM25反侧、消融表文差与全费，不授全召回/真实实体或端到端省费。未核像素/实现/原数据或复现；作者当前完整owner/两侧已读，Newton83逐字PRE通过，root已协调本指定精确位；本批准一自然段/独立marker/本人注已真实保存，Newton89一次实际非writer完整新增/直接完整两侧/本人注POST通过，本指定窄位已生效释放，不预整日DAY。

- `SF-2025-ARXIV-2509-03995` — Godel，Daily2025-09-06补Sep5；[exact-v1](https://arxiv.org/html/2509.03995v1)Newton92实际§3/4.1–4.4/式1–15、5.1–5.5/T1–6/图注、6/Limitations、A数据/B所见例/C.1–C.3文字直接复用，2+1+2=5；作者未第三Source。仅非叶child汇总/direct取证双producer→原问题条件选择；保同源、原时间精度/gold路径/两vs三来源未闭、简单题/多事实反退及全费，不授无泄漏/可靠递归/完整recipe。未读图内完整prompt/像素、核代码/KG原数据或复现；作者当前完整两侧已读，Newton99逐字PRE通过，root已协调19097完整段后/Query Robustness前本精确位；批准一自然段/独立marker/本人注已真实保存，Newton104一次实际非writer完整新增/直接完整两侧/本人注POST通过，本指定窄位已生效释放，不预整日DAY。

- `SF-2025-ARXIV-2509-03020` — Boyle，Daily2025-09-05补Sep4；[exact-v1](https://arxiv.org/html/2509.03020v1)S3–S5/Limitations/Alg1/Eq1–7/T1–12与A/E必要域，2+1+2=5。只真实pair双向EOS重建→另行对比的训练consumer；保teacherforcing非全事实、full/LoRA预算不同、任务反退和索引/全费用，不采全部SOTA/压缩充分保证。未核像素/code/复现；root58必要Source/具体owner/80.1原逐字PRE及本精确位通过，本一段/独立marker/本人注已真实保存并自读完整两侧，root62一次实际完整新增/完整两侧/本人注非writer POST通过，精确位即时生效释放；本注仅同步既成事实，不预DAY。

- `SF-2025-ARXIV-2509-04801` — Carson，Daily2025-09-09补Sep8；exact-v1 III-A–D/Alg1、IV-A–C/V必要域，2+2+2=6。仅共享静态图/ID载荷/远端检索与生成消费；保one-hop非全局MCSG、valid-ID错误/最大分量删除、编码基线不匹配/highSNR反退、cosine非语义真值与全费，不授无损/动态一致性/隐私。未核实现或复现；Zeno36必要Source/正式采用/具体owner/逐字PRE通过，root本次授本单段/独立marker/本人注，已真实保存；Zeno43一次实际完整新增/完整两侧/本人注非writer POST通过，本指定窄位生效释放，仅同步既成事实，不预DAY。

- `SF-2025-ARXIV-2509-06902` — Darwin继任Godel，Daily2025-09-10补Sep9；Bacon§37独立[PCN exact-v1](https://arxiv.org/html/2509.06902v1)§3–7/A.1全部说明与六listing安全必要域深入，作者直接复用有效原证、实际Ch76及Ch78/84交接/完整两侧对读，2+2+2=6。仅结构claim→数字span显式policy→renderer独占status；保Bare可显示、给定C/R一致性非现实真值/整句支持、可信来源/唯一ID/解析与渲染条件及全费。不采示例端到端安全/密码扩展或negligible开销保证，未运行代码/攻击/复现，未核界面像素。Source/评分/唯一Ch76小gap已过，逐字PRE已过，root新授本原一段/独立marker/本人note精确位后已实际保存；Bacon§42一次真实非writer完整新增/完整直接两侧/本人注/限定差额POST通过，本指定窄位即时生效释放。本注仅行政同步既成事实，不重Source/正文或等root第三核，不预日级。
- `SF-2025-ARXIV-2509-07163` — Bernoulli，Daily2025-09-11补Sep10；[RGS exact-v1](https://arxiv.org/html/2509.07163v1)S3–6/Alg1/T1–3/A必要域，2+1+2=5。作者33首读与root53一次实际非请求者必要核/当前Ch76具体gap通过；仅采reranker反馈扩graph候选，不混固定pool调用分配或物理PQ导航。保seen非calls/tokens、listwise重复、串行/建图全费、任务反退与最终support未证；未核图曲线像素/代码或复现。root54实际33.1全文/独立marker/本人注/完整两侧逐字PRE通过，新授ReformIR inline后/假设query前原一段与独立marker/本人注，已按稿真实保存；root55一次实际非writer完整新增/完整直接两侧与绑定/本人注及限定差额POST通过，第7新增实际整合生效、指定窄位释放。仅同步既成事实，不第三Source/书段，不授DAY。

- `SF-2025-ARXIV-2509-07512` — Bernoulli，Daily2025-09-11补Sep10；exact-v1 S3/4/5/6与B–D必要采用域按38/43、root61/65两人有效层复用，2+1+2=5。只共享runtime示范corpus的rank覆盖/弱区补样；保transductive人口/排自身、非uncertainty、指标口径/实体反退与全费用，未核全prompt/像素/代码或复现。唯一AGENT-RAG Ch76 gap及44.1原一段/独立marker/本人注已root67完整逐字PRE通过并新授Index身份段后/代码closure前窄位，现按批准稿真实保存，root68一次实际非writer完整新增/完整直接两侧/本人注及限定差额POST通过，第8新增实际整合生效、指定窄位释放；只同步既成事实，不第三Source/书段，不授DAY。

- `SF-2025-ARXIV-2509-07485` — Bernoulli，Daily2025-09-11补Sep10；exact-v1 S3–4/Eq1–12/T2–4/S6/A–D/T5–12必要域，2+1+2=5。root63首读与作者45一次实际非请求者核；只pair多view编码→同view集合anchor→非生成score，保有条件置换、query依赖/池身份、正交非语义、任务反退及vLLM关闭/全费用，不授100×普遍服务加速。未核曲线像素/代码或复现。唯一AGENT-RAG Ch76窄gap及45.1原一段/独立marker/本人注已root67完整逐字PRE通过并授03020独立marker后/Document-side前窄位，仅按批准精化改条件下anchor不变/分数等变，现真实保存，root69一次实际非writer完整新增/完整直接两侧/本人注及限定差额POST通过，第9新增实际整合生效、指定窄位释放；只同步既成事实，不第三Source/书段，不授DAY。

- `SF-2025-ARXIV-2509-08897` — Carson，Daily2025-09-13补Sep12；[exact-v1](https://arxiv.org/html/2509.08897v1) III–VI/T1–7/A必要域，Zeno44首次Source/Carson R25一次非准备者采用，2+2+2=6，唯一AGENT-RAG Ch76。只前作ReT上的rank诊断→shared单latent/三层fusion/global注入增量，不将成熟recurrent重计；保三cell非砍backbone、局部/reader反退、数据/输入/计时差与全训练/重编码/检索费，不采通用压缩无损/答案faithfulness/净SLO。未核全像素/实现或复现；Zeno49及root实际逐字PRE通过，root本次新授本原一段/独立marker/本人注后实际保存，Zeno51一次实际完整nonwriter POST通过，第7整合生效释放；仅同步既成状态，不第三核或预DAY。

- `SF-2026-ARXIV-2605-29307` — Daily2026-05-30补May29；精确Mayv1必要Source由唯一reader R97完成，作者A66实际消费，2+2+3=7；当前AGENT-RAG最小operator-chain差额与原PRE经R110通过，root仅协调授native末段后/MoshiRAG前原一段+本人注。保SORTHEAD描述反例/不指未核repo必错、qualified串行fallback、teacher与F1权限及全费，未核实现/复现；作者已真实保存，唯一reader R115已实际读完整新增/直接两侧/本人注POST通过并释放，不预DAY。

- `SF-2025-ARXIV-2509-04696` — Bernoulli，Daily2025-09-09补Sep8；exact-v1当前版本2.1/表1、3–5/表2与A/B必要，70/root96有效层复用、92/root118一次新域/owner通过，正式2+1+2=5，唯一Ch76。只既有ontology→entity-scoped字段/qualifier/单位条件供给extractor与normalize差额，不重计旧pattern/streaming；保grounder代理非真值、不同人口/预算与全部费用。版本/条件外权限退路是项目推导，非已核实现；未核代码/私有部署或复现。root118必要差额/owner及119逐字PRE/fresh窄位已通过；原三项已真实保存；root121唯一actual完整新增/全部直接两侧/本人注与限定diff POST通过，I24生效、指定窄位释放；仅同步既成事实，不第三Source/书段或授DAY。

- `SF-2025-ARXIV-2509-06452` — Darwin，Daily2025-09-10补Sep9；exact-v1 §2.1–2.3/Eq1、§3.1–3.2/T1及§4–5必要域，2+1+2=5；仅同合成query库到QAC/文档扩词两个consumer与query人口/检索分账，保metadata非原文truth、模拟点击/组成份额、联合线上非分项因果和全费，不授满意/净效率/线上SLO；未核图像像素/生成器或线上实现、真实日志或复现。

- `SF-2026-ARXIV-2605-30917` — Daily2026-06-02补Jun01，jun02_supp_author_a；[V-SPLADE exact-v1](https://arxiv.org/html/2605.30917v1)§3–5.5/Limit必要域，2+2+2=6，具体gap深入。只caption/page overlap的训练词位监督与query lookup/离线神经page编码分责；保空overlap未闭、ReLU/cosine collapse、双loss operatingpoint、剪枝recall损失、英语compact及训练/索引/重建全费，不采headline倍率、答案支持或SLO。root R63必要Source/actualowner/完整PRE通过新授本原单段/唯一marker/本人注，作者已保存、完整局部自读，root R64唯一非writer POST已通过生效释放；仅行政同步，不第三Source/写后。未核artifact/复现，不预DAY。

- SF-2025-ARXIV-2509-07817 — Darwin，Daily2025-09-11补Sep10；Bacon220首准备/本人149一次必要采用，exact-v1 §3/式1–5/Algorithm1、§4/T1–5必要设置/消融/人审与失败文字、§5类型粒度限制，正式原2+1+2=5。只当前知识type的probe-conditioned过滤与原知识交最终consumer，保同源自评/有限人口/反退和全费；未核精确prompt/图像素、全案例、代码或复现。唯一AGENT-RAG Ch76小gap，Bacon230纯PRE通过/root本次fresh仅授原三项，Darwin已真实保存，Bacon232唯一实际完整POST已通过，本轮I11生效/窄位释放；仅同步既成事实，不第三核，不授DAY。

- `SF-2025-ARXIV-2509-11524` — Bernoulli，Daily2025-09-17补Sep16；[exact-v1](https://arxiv.org/html/2509.11524v1)完整必要S2–4/6/Limit/E1–6/T1–5/A1–7，作者123首包/Lovelace167一次必要采用，正式2+1+2=5/唯一AGENT-RAG Ch76小gap。只generative history hidden按训练目标标签汇全局/局部原型→闭集检索消费，不授AR概率等价、冷启动或新增事实；保emptybucket、混合表列/各任务反退与建库/驻留/查询/更新全费，5/10倍精量未采用。未曲线像素/代码/运行或复现；Lovelace170原三项纯PRE通过，root本轮fresh仅授本精确位后Bernoulli按原三项真实保存并完整自读新增/完整直接侧组/本人注；Lovelace175唯一actual完整非writer POST通过，I29即时生效且指定窄位释放；只同步既成事实，未DAY。

- `SF-2025-ARXIV-2509-11552` — Bernoulli，Daily2025-09-17补Sep16；[exact-v1](https://arxiv.org/html/2509.11552v1) S3–5/Alg1–2/T2–5/A1–3必要域，2+1+2=5/唯一AGENT-RAG Ch76。只叶子匹配→按兄弟覆盖/剩余预算提出原文父段交付及两类证据人口分验；保过粗层级/局部反退、合成筛选/问题长度混杂、tk_cur时点/ctx[:T]不授hardcap或完整性及全部造数/训练/索引/reader费用。未曲线像素/代码/复现，不授通用最优或SLO。L182必要Source/原5/具体gap通过；L186原三项纯PRE与root本轮fresh指定窄位已通过，Bernoulli按原三项真实保存并完整自读；L192唯一actual完整POST通过，I30生效/指定窄位释放，仅同步既成事实，不授DAY。

- `SF-2026-ARXIV-2606-01542` — root，Daily2026-06-03补Jun02；exact-v1 PDF§2–3/6/8与HTML必要核心有限核一致，HTML封面Aug24/PDFJun2差异不搬公告日，不授历史字节证明。2+1+2=5，R144首次必要/actualCh76/原单PRE两措辞收窄通过；只位置进入索引度量与首检条件第二query的待验证设计，未有受控retrieval消融，770/318与OCR共享工业审计非效果验证。正文保多区域/相邻互补反侧、重建/双ANN/核验全费和semantic/MMR共存，未核代码/复现，不授性能或生产。root真实保存/完整局部自读，jun03_next_reader R145唯一非writer actualPOST通过，本窄位生效释放；不预日级DAY。

- `SF-2026-ARXIV-2606-01212` — root，Daily2026-06-03补Jun02；exact-v1§3–6/A4必要，2+2+2=6，R146首次必要/actual Ch76/原单PRE唯一指标措辞修正通过。只固定相关query群与直接topic guard的审计人口，非eco trajectory同一实验；保暴露/立场/用户与truth分账、COV>RASR未闭逐query因果、有限防护确降指标、81学生两topic及全费，未读全部payload或执行/核代码/复现，不授泛人群操纵或所有防御无效。root真实保存/完整新增与eco上下/本人注自读，jun03_next_reader R147唯一非writer实际POST通过，本窄位生效释放；不预日级DAY。

- `SF-2026-ARXIV-2606-13905` — Daily2026-06-16补Jun15；[exact-v1](https://arxiv.org/html/2606.13905v1)§3–7/T1–5/附录T7必要，2+1+2=5。只feedback新doc人口/当轮expansion替换/停止接口，保缓存judge误差、round反退、tau未闭/不同预算与完整费用；不采普遍最优、全召回/answer真值或生产SLO。作者唯一首备，唯一reader§22必要/actualowner/逐字PRE通过并窄授，作者真实SAVE/两完整肩自读后，唯一reader§23soleactualPOST已过、指定窄位释放；本注仅行政同步既成状态，未核实现/复现，不预DAY。

- `SF-2026-ARXIV-2606-16494` — Daily2026-06-16旧retained链恢复（Jun17补查发现），原June15/3+3+3=9保留；exact-v1 §3–4/Limits/A–F/N–Q/S–T必要域，仅固定goldslot/排名分离与有限retrieval反证，保fallback/小人口/语料模态混杂、k20例外、CI非零效与全费，不授所有ranker无用/机制唯一或SLO；未核像素/代码/复现。root§34已唯一实际完整POST通过，本指定窄位生效释放；本句仅同步既成事实，不重Source/正文或预DAY。

- `SF-2025-ARXIV-2510-02219` — Hilbert，Daily2025-10-04补Oct03BJT；[CoRe-R exact-v1](https://arxiv.org/html/2510.02219v1)A380唯一首次必要§3–5/E1–7/T1–3/AppendixA/B/C含T5，原2+1+2=5，仅gold-v-negative headselector/校准relevance读出与suffixcut依赖差额深入。保NQ1000×5placement非独立5000/非无监督、top8非1%全compute、Granite晚head/剪层掉分、Quora/反证及prompt反侧与全费，不采attention因果真值、全模型无损/所有任务净速或SLO。未核F1–11像素/代码/后v2或复现；关键独核/整体PRE/真实SAVE/fullselfread/solePOST只本日canonical实际后到层，本注不预签。

- `SF-2025-ARXIV-2510-02241` — Hilbert，Daily2025-10-04补Oct03BJT；[Promptodile exact-v1](https://arxiv.org/html/2510.02241v1)A403唯一首次必要S2–6/T1–4/归一公式与完整设置/footnotes，原2+1+2=5，仅小型可访问doc-to-query producer的有限可行性与encoder训练消费差额深入。保testfewshot间接人口、跨文/两task十分一数据与无filter非消融、逐任务/采样/encoder反侧、judge与verbosity代理及36GPUh/全部费用，不采通用3B替代/可删过滤/隐私或净省费。未核图像素/外部生成集/源码/敏感部署或复现；必要关键/整体PRE/真实SAVE/fullselfread/solePOST仅本日canonical实际后到层，本注不预签。

- `SF-2026-ARXIV-2610-32191` — Daily2026-10-27，exact-v1§2–6/Limitations，2+2+2=6，采集时间不替事实有效期的字段资格/配对诊断差额深入。保三cohort/嵌套样本、referenceEM非真值、assigned非线上分布、推理/API反侧和程序预选会删更正；不采唯一内算法、普遍失败或净速。未核全部附录/实现/复现，PRE/实际POST以本日REVIEW为准，未DAY。

- `SF-2026-ARXIV-2610-31932` — Daily2026-10-27，exact-v1§2–5必要，2+2+2=6，MICE预计算→低维实物store+独立SPLADE召回的实际路径差额深入。保原MICE未索引边界/格式兼容非召回、两index与量化损/训练阶段、不同计时存储corpus及全费，不采图像素速度/bytes或FLOPs代SLO。硬件/precision/batch/concurrency未披露，不补；未核repo/实现或复现，实际独核/POST见本日REVIEW。

- `SF-2025-ARXIV-2510-02294` — Hilbert，Daily2025-10-04补Oct03BJT；F2LLM原2+2+2=6，旧SUP_SIXTH完整§3/4与旧独核有效复用，A461只补S5/R487唯一指定key采用。仅query-task条件下crossGPU inbatch分母与本地source微批分责；保全局非同源/独立size采样非严格epoch、negative关系不自证、retrieval59.63低68.46与缺分责消融/全数据未核、完整训练通信回归费用，不借6M/排行/成熟contrastive加分或授普遍省pretrain。未核全A数据/代码/训练复现；整体PRE/真实SAVE/fullselfread/solePOST仅本日canonical后到真实层，不预签。

- `SF-2025-ARXIV-2510-07923` — Aquinas，Daily2025-10-11补Oct10；exact-v1 §3–7/T1–5/Limitations/A1/B3必要，HTTP200/339508B。2+2+2=6，仅当步P<=s与累计rationale prefix的阶段监督consumer gap深入；保gold终步/最终match不验路径、sigma非校准难度、训练人口/valtest未闭、MuSiQue/teacher反侧、RI条件与全teacher/训练/检索费，不采通用faithfulness、所有域超师或净速。未核全prompt/曲线像素/外部代码/运行复现；PRE/SAVE/完整自读/solePOST只本日canonical真实层。

- `SF-2025-ARXIV-2510-11016`：Popper，Daily2025-10-15补Oct14；exact-v1 §3.1–3.3/§4.1–4.4、Tables2/3及AppA相关配置，2+1+2=5。仅任务指令条件化表示与label-prototype指令优化消费者；保手写指令/AvgPooling反侧、标签额外信息和完整费用，不采通用去噪/零样本、隐私或线上收益。未核代码/复现；PRE/SAVE/fullselfread/唯一actualPOST只据本日canonical后到层，不由本注预签。

- `SF-2025-ARXIV-2510-08976` — Fermat，Daily2025-10-14补Oct13；exact-v1§III–VI/Alg1–2/TableI必要，2+1+2=5，层级粒度与TopK早停gap深入，Planck R34关键支持反侧通过。保product非单调/稳定非召回、Vanilla更快、累加对照/NDCG反退、拆query排除与全费；未核实现或复现，不采无损/普遍3.5x。实际PRE/SAVE/fullselfread/POST按本日canonical真实层。

- `SF-2025-ARXIV-2510-08966` — Daily2025-10-14补Oct13；writer exact-v1§3/4.1–4.4/T1–7首次必要，Planck R48关键核，2+1+2=5，关系graph条件→输入逐特征调制gap深入。保h/t-v-h、frozen-v-endtoend、打分器身份不闭及K/任务反退、全部制备训练费；不采完整recipe/语义真值或全排名。未核代码/复现，整体PRE/SAVE/fullselfread/solePOST仅本日canonical实际层。

- `SF-2025-ARXIV-2510-08825` — Daily2025-10-14补Oct13；writer exact-v1§4–7/T1–2/AppA1必要，Planck R53关键核，2+1+2=5，property发现→value读取的有界返回接口gap深入。保k50/p1000、firstp遗漏/requiredquestion差额、SimpleQA20%局部turn-token对照与异model预算；全部检索/生成费，不授普遍净省/图完备。未核代码/复现，整体PRE/SAVE/fullselfread/solePOST仅本日canonical实际层。

- `SF-2025-ARXIV-2510-12668` — Herschel，Daily2025-10-16补Oct15；旧RAW_COUNTER_H机制与本轮exact-v1 §4–7必要，Cicero R54 key，2+1+2=5，逐文LoRA/原文双载荷共同消费差额深入。保QA扩增/原文全部费、counterfactual faithfulness非worldtruth、随机噪声非对抗伪证、cos/LogitLens非容量因果与反退，不授完整吸收；联合失效为工程推断非已实现。未核代码/复现；整体PRE/SAVE/fullselfread/solePOST仅本日canonical实际层。

- `SF-2025-ARXIV-2510-12434` — Herschel，Daily2025-10-16补Oct15；消费Cicero R34 exact-v1 §4.1–4.6/5.2–5.3/B首必要，2+2+2=6，仅KH sketch→动态subquestion DAG/answer-path→原chunks消费差额深入。保实体同义非真值、EWO式/文字未闭、depth3后退/法律token+30.54%、转引基线与全费，不授完整性或普遍净省费。未第二Methods/代码/复现；整体PRE/SAVE/fullselfread/solePOST仅本日canonical实际层。

- `SF-2025-ARXIV-2510-12460` — Herschel，Daily2025-10-16补Oct15；消费Cicero R34 exact-v1 §3.2–3.4/4.3–4.4/A.2/B.2/D与配置补层首必要，2+1+2=5，仅sentence hidden conflict-probe→attention辅助SFT消费差额深入。保GPT4o/gpt3.5分解身份冲突、编辑标签非参数真知识、probe/auxloss联删、权重与FaithEval反退及全费，不采唯一电路/整管线一次forward。未第二Methods/代码/复现；整体PRE/SAVE/fullselfread/solePOST仅本日canonical实际层。

- `SF-2025-ARXIV-2510-15339` — Daily2025-10-21补Oct20；exact-v1§3–5/6–7，2+1+2=5。采用冻结consumer下carrier/index目标分流训练constructor；保两种训练人口不同、Llama1B-ToG NQ和Llama3B-HippoRAG2 Musique反退、DeepseekV3评估非独立真值。twoH100/Qwen与Llama作者实验，不采全局事实无损/普效或SLO；HTML289939/454380 bytes partial，必要主体完整，不冒全附录。未核实现/复现。
- `SF-2026-ARXIV-2606-18381` — exact-v1 §3–4/Eq1–12/Alg1/T1–3/Limitations，2+1+2=5深入；仅learnedattention固定二叉层级/跨层beam与底层unit预算分责，保非连续/非等叶权、G/δ训练未闭、recall/质量反侧和全费，未核实现复现，不授全局最优或净速。 sole必要/完整PRE及实际SAVE/fullselfread/独立POST均已通过（本日SUP_REVIEW R42–R64实际层）；仅同步既成状态，不另授DAY。
- `SF-2026-ARXIV-2606-18781` — exact-v1 §2–4/T1–4/Limitations/A.2/C.2必要，2+1+2=5深入；仅localencode→queryindependent单vector接口，保位置/跨块损失、task反退、3–4×offline/overlap费及EDI表文争议，不授普遍因果/无损或净速，未核代码复现。 sole必要/完整PRE及实际SAVE/fullselfread/独立POST均已通过（本日SUP_REVIEW R42–R64实际层）；仅同步既成状态，不另授DAY。

- `SF-2026-ARXIV-2606-17664` — Daily06-18补Jun17，5分，消费root§80首次必要3–4，仅samebase period参数delta/reference-relative偏好/alpha-targetperiod身份。保implicit已知period/测试bestalpha、事实validtime非goldtop10、多个periodbaseline更好、三seed/wikiQA范围/多模型驻留全费；不扩BEIR科学应用、未核code/全附件或复现；sole整体PRE§87通过，作者已窄SAVE，实际POST待后到记录。

- `SF-2026-ARXIV-2606-17707` — Daily2026-06-18补Jun17；精确17707v1，消费sole§89必要§2–5核心/限制。只采用生成ID支持的不同统计轴与闭环输入lineage；LLM用户Qwen3-8B/温度0、15cycle、每配置单轨迹，不授真实用户总体、SID总优或scale定律。A80080GB为作者配置，precision/净SLO未披，不把code lookup当activation；全费/局部CID反向保Report。sole§94完整PRE通过，实际SAVE/自读与solePOST只按canonical真实层记录，原5不变，未核代码或复现。

- SF-2025-ARXIV-2510-16582 — Socrates，Daily2025-10-22补Oct21；exact-v1 §3/4及相关H必要，2+1+2=5，positive flow/local balance→多跳选择的具体gap深入。保state多parent/终止/全局桥未闭、flow非事实证书、Amazon/PRIME局部反退和全部采样/训练/retrieval费，不采一般理论或普遍命中提升；未核实现/复现。整体PRE/SAVE/完整自读/唯一POST见同日canonical实际层。

- SF-2025-ARXIV-2510-16715 — Socrates，Daily2025-10-22补Oct21；Tesla R40 exact-v1必要/R54差额复用；relation-pattern标签/temporal MDL→seed/PPR重排深入。保soft非before-after硬过滤、时间/graph与source身份、log-binom/MDL/零span未闭及全部构图/query费，不采因果/全时序覆盖；未核实现/复现。完整PRE/SAVE/全自读/solePOST按同日实际层。

- `SF-2025-ARXIV-2510-21440`：Daily2025-10-28补Oct27；exact-v1必要层、2+2+2=6，R20通过。仅reader效用/干扰与IR相关性分责，保非拒答强假设、组合交互和全费；未核实现/复现，PRE/SAVE/全自读/solePOST据本日实际层。

- `SF-2025-ARXIV-2510-22733`：Daily2025-10-29补窗；复用sole精确v1必要及R47实际owner差额，未核实现或复现。候选list作为query编码上下文，区别原query不变的contextualized passage。

- `SF-2025-ARXIV-2510-22689`：Daily2025-10-29补窗；复用sole精确v1必要及R42/R49实际定义校准，未核实现或复现。固定context内包含source组的superset retention与不相交subset omission分别使用已声明O=1，不误称必要性或将同一predicate取反。

- `SF-2026-ARXIV-2606-20245` — Jun20补Jun19；准入core与B2 exact-v1 III-C–E/IV-A–D T1–3/V必要复用，2+2+2=6。仅held-out筛规则载荷与在线答案→snippet/type仲裁分责；保GPT生成知识非权威检索、8sample ROUGE-L proxy、规则能力/循环费用及上下文数量口径冲突。未核代码/复现，不采普遍真值或省费保证；root§140已独核完整稿并授本窄位，作者按批准稿真实保存，独立POST以后到实际记录生效。

- `SF-2026-ARXIV-2606-24667` — Daily2026-06-25补Jun24；[exact-v1](https://arxiv.org/html/2606.24667v1)§3–6/Eq1–10/T1必要Source R73，2+2+2=6，仅冻结LM selected-query docmass读口/NTP→独立retriever差额深入。保合成target在候选/非无正例、head/gate/temperature/8B反侧与全费，不授真实QA证据/零训练费；未核实现/复现。sole reader R77完整逐字PRE与root精确位后真实保存，作者完整自读后R78实际正文/完整直接两侧/本人注POST通过，指定窄位释放。

- `SF-2025-ARXIV-2510-24870`：Daily2025-10-31补Oct30，exact-v1§4–6/T1–3/AppH T10，2+2+2=6；只claim信息/引用分母与reference代理/source验证分责，保10topics/3systems、posthoc citation/人审-v-automatic与ZS校准、singlevideo限制和全费。当前v3只状态，不回填；未核代码/复现。R30必要/日期及全文PRE有效，root授本窄位后实际SAVE；自读与POST据本日canonical真实记录，不预签。

- `SF-2025-ARXIV-2510-25025`：Daily2025-10-31补Oct30，exact-v1III–VII/Alg1/TI–VIII，2+2+2=6，安全反证深入；只随机参考/检索条件人口与OR联合误报分责，保双尾/有限样本/ties/污染及残毒/最终答案分验。DACC/OACC分母冲突不照数，不授统一2.5%FPR、近100%安全、任意adaptive或全链省费；未核实现/复现。R41必要、R43全文PRE有效，root授窄位后实际SAVE，自读与POST据本日canonical真实记录。

- `SF-2025-ARXIV-2510-25766`：Daily2025-10-31补Oct30，exact-v1§3–9/T1–2、judge prompt及训练/whitebox设置，2+2+2=6；R45必要复用，仅固定答案→分解/事后locator的consumer差额。保gold训练特权、fuzzy非entailment、IS/CS不同支持/invalid人口、alpha.75 precision反退及全费用；不授因果attribution/逐单元真值或普遍省费，未核实现/复现。R53全文PRE/root窄位后实际SAVE，自读/POST据本日canonical真实层。

- SF-2025-ARXIV-2510-25387，5分，Daily2025-10-31补Oct30；exactv1§3–6/D5–9、R58必要复用，仅category/instance+属性relevance分测与两路consumer。保202实例/各独立库、CLIP采集bias/private开发、投影/min范围/Harris非概率/AND、iCIR扩query反退、旧CIR可败、70ms排重生成基线/全费用，不授开放全网或净SLO；未核像素/实现/复现。全文PRE/root/SAVE/全自读/actualPOST按本日真实层，Draft。

- `SF-2026-ARXIV-2610-33487` — Daily2026-10-28补Oct27；[ReSight exact-v1](https://arxiv.org/html/2610.33487v1)§3/A1–4/B1–3/4.1/4.3–4.4/C3–4/D必要，2+2+2=6，仅缺操作trace→builder重处理不变O→registeredqueryop/skill与derivedfield共同materialize、冻结executor/onlinebudget后复用，非只原热点limitedingestion/registry同义。Source/frame/time/pose及builder/tool/skill版本、ACL和失效回归是项目要求，不冒原已完整sandbox/自动失效。Explore一memory全queries同session/Opus5独立预算，无GTanswer不等没见问题；main FD91–100 596题diagnose/eval同pool，真heldout81–90 597题4016frames冻结tools/skill无更新、sameSol15round/每req≤30image37.5→65.8只finite支持。WithoutExplore46.4还禁原images/annotations及program/notes/answer/disagreementflags，非单因；round含多toolcall不等原子调用/panel像素/token/总费。OC210/3973frames/base相机pose与EDM物体坐标意义不同，binary86.6→82.1（67题2纠对5新错p.45）/Qwen时间反退；D OC60subset线上calls/tokens可增。Robot motion disabled，6task×5run30为12→30仅historyQA，3explore+3new(同floor1/新floor2)非30独立task/导航安全；newpatrol/photo token14.5→15.1/11.7→14.3可贵。Floor648/501frames、offline400round对online10，OCR/model下载/全memorybuilder/原资产全费；offlinewall/HW/总搜索复现ND。Uniquev1Sat24 06:32:18UTC/NoComments，DOI title/findable/arxiv.content registered27 04:04:52Z联合BJT27。未核实现/真实运动或复现；sole必要/date/actualowner差额通过，root授25135marker后/程序RAG前两段与本人注，author真实SAVE全新增/双侧/note自读，待sole一次actualPOST不预I。

- `SF-2025-ARXIV-2511-00505` — Daily2025-11-05补Nov04BJT；[Zero-RAG exact-v1](https://arxiv.org/html/2511.00505v1)§2–4/T2–5/Limitations/A1–2/B必要，2+1+2=5，仅reader-conditioned corpus与query双时点选择差额深入。保score/threshold方向冲突、QA/训练人口未闭、70B/8B反退、检索计时非全费与Wiki限制，不采无损剪库/永久mastery或精确生产recipe。未核全T1/Ccell、图像素/代码/复现；完整PRE/实际SAVE/fullselfread/sole实际POST仅本日canonical后到事实，本注不预签。

- `SF-2025-ARXIV-2511-00903` — Daily2025-11-05补Nov04BJT；[ColMate exact-v1](https://arxiv.org/html/2511.00903v1)§3–6/T3–4/Limitations必要，2+2+2=6，仅documentpatch训练TopK/部署MaxSim及OCR/伪query监督权限差额深入。保MaxSim非一对一、MOLM未明遮图/MaskCL同源非用户gold、真query后反退/强backbone切片退步、76/86ms与完整费用分层；未核全T1/2/像素/权重/代码或复现，不采普遍3.61/全自监督/服务SLO。完整PRE/SAVE/fullselfread/sole实际POST仅本日canonical后到事实，本注不预签。

- `SF-2025-ARXIV-2511-01059` — Daily2025-11-05补Nov04BJT；[ET2RAG exact-v1](https://arxiv.org/html/2511.01059v1)§3–5/T1–5必要，2+1+2=5，仅短生成→证据组选择probe→完整回答consumer的预算接口差额深入。保sharedtop1相关、similarity非truth、抽象C/续写或重生未闭、不同任务L/V与substring/文本指标权限、全prefill/比较/输出费用；精确PDF15页未附所称supplement，未核图像素/附件/代码或复现，不采无损/无幻觉、全局Pareto或净服务提速。完整PRE/SAVE/fullselfread/sole实际POST仅依本日canonical真实后到事实，本注不预签。

- `SF-2025-ARXIV-2510-27571` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27571v1) §3.3完整prober/正pair均值/退火采样/InfoNCE实际读，R128其余必要/直接反侧复用，2+1+3=6，epoch对齐读数→任务曝光consumer差额深入。保高cos非掌握/塌缩、升温非逐任务单调/无DAG、16相关人口/partwhole相关与zero-shot范围、1.55M非全训、CMP/VIS/LC反退及全费；未核代码/像素/复现，不授通用泛化或净速。完整PRE/SAVE/fullselfread/solePOST仅本日canonical后到实际层，不预签。

- `SF-2025-ARXIV-2510-27584` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27584v1) §3全部硬/软对称BCE/HashCoder/rate与§4读出实际读，R129其余标准必要/直接反侧复用，2+1+2=5，硬teacher-v-softstudent训练/两侧检索消费差额深入。保BCE非离散条件熵界/logdet非硬码熵与BN非精确平衡、AH非纯bit/symBCE全库logits、IN1K/Flickr退步与全部费，不采MI保证/无损或净速。未核代码/像素/复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实层，不预签。

- `SF-2025-ARXIV-2510-27141` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27141v1) IV-A/B完整clusteredBtree/sharedqueue/Alg1和IV-C状态/progressive说明实际读，R151其余标准必要/直接反侧复用，2+2+2=6，共享候选/visited与逐宽度连续搜索consumer差额深入。保passrate启发非certificate、空队列等guard未闭、OR非直接相加、静态uniform/singlethread与1D内存反退和全费；不采exact/任意SQL或ACL/生产SLO。未核代码/像素/复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实层，不预签。

- `SF-2025-ARXIV-2510-27432` — Laplace，Daily2025-11-04补Nov03；[exact-v1](https://arxiv.org/html/2510.27432v1) §3.1–3.4全部监督/关系与合并机制实际读，R161其余必要/主表/AppA–C直接反侧复用，2+1+3=6，关系teacher及双粒度监督接口差额深入。保teacher/时间非事件真值、Alg3固定2窄recipe隔离、顺序非细节保真、反退/3.64倍训练与全费；未核代码/像素/复现，不授全部collapse因果/精准定位/生产。PRE/SAVE/fullselfread/solePOST仅本日canonical实际层，不预签。

- `SF-2025-ARXIV-2511-01208` — Daily2025-11-05补Nov04BJT；[TS-SetRank exact-v1](https://arxiv.org/html/2511.01208v1) §2–3/5、Alg1–2、T1–4/A–C必要，2+2+2=6，仅contextjudgment统计→自适应抽批与估计对象分责差额。保三doc partner反例、fixedarm/linearreward非nDCG、RQ1 goldrecall人口/variance非独立分解、queryrewrite/九BEIR切片、局部反退及全部训练/批tokens/同步费；C phaseI反馈延后不补flush、不授parallel实测。未核图像素/全部原数据/代码或复现，不采无偏后验/普遍regret、最终答案/净SLO；完整PRE/实际SAVE/fullselfread/sole磁盘POST仅本日canonical后到事实，本注不预签。

- `SF-2025-ARXIV-2511-01268` — Sagan，Daily2025-11-05补Nov04；[exact-v1](https://arxiv.org/html/2511.01268v1) III–VII/Eq1–7、TII–IV/VI–VIII/A/C必要，2+2+2=6，仅先估数量→高相似pair参与频率重排的统计筛查差额。保top-k/注入池、ordered/unordered/tie/zero recipe未闭、良性重复/FN与clean反退、强自适应/高k/极端污染局限及全费；成本表periteration/100次API/GPU能耗不拼TCO。不采过滤后安全、无embedding/全GPU费、全域最优或净E2E倍率；未核图像素/代码/原全样本/复现。全文PRE/实际SAVE/fullselfread/solePOST只据本日canonical后到真实层。

- `SF-2025-ARXIV-2511-01305` — Sagan，Daily2025-11-05补Nov04；[DeepSpecs exact-v1](https://arxiv.org/html/2511.01305v1) §3–6/T1–4、A1–4/D1–3必要，B2/T5/C T6–7定点，2+2+2=6，仅规范/已见diff/CR理由三路权限与diff路由桥差额。保skip missing/首次观测非首公开、当前specID-only CR过滤、两层/top-k遗漏、低precision/同源QA与judge/主附表差异、chunk非token或费用及全费。未核原档全库/图像素/代码或复现，不采唯一理由、完整依赖/合规或生产净速；全文PRE/实际SAVE/fullselfread/sole磁盘POST只按本日canonical真实后到层。

- `SF-2026-ARXIV-2611-02550` — Daily2026-11-04（Nov03BJT）；[Re³Rank exact-v1](https://arxiv.org/html/2611.02550v1)，原件`papers/2026/11/_sources/daily-20261104/slice22-2611.02550-v1.raw`。`nov04_source_slice`首次必要读§2.3读出/§3完整/§4头选择与设置/直接query及joint消融/费用和限制、AppB条件人口与统计/C1训练/C3 silver/C4硬件软件，2+1+2=5。只离散query载荷hard-forward/biased-soft-backward与ranking双consumer；保scorer-only比较的小残差、QR/RR异头、初池有gold条件人口、NarrativeQA answer-assisted silver标签与删空、两model/生成重放/词表投影及head/标签/reader全费。不授trace正确忠实、全链召回或batch摊销为请求SLO；未全附件、代码/运行复现。root实际owner/完整稿PRE并授E2Rank marker后/EBCAR前一段及本人注；本人实际SAVE并完整新增/直接两肩/本人注自读，实际POST待root，不预I/DAY。

- `SF-2026-ARXIV-2611-02387` — Daily2026-11-04（Nov03BJT）；[EviCast exact-v1](https://arxiv.org/html/2611.02387v1)，2+2+2=6。作者首次必要与actualowner完整域见本日RESEARCH E59：III全采用主定义/Ass1/细化主式、IV设置/主要reuse/预算/transfer/直接控制与V；HTML与exactPDF13页均不含所引A–I，定点PDFp10–11/13核定位，未授缺附proof/seed/完整实现/复现。只采用Ass1同状态响应相容下配置级G×p与role细化、局部frozen实测；p≥.26非equivalence，80%只诊断calls、falsemiss/高预算QualT5反侧、50同pool置换非训练CI及全费保留。root实际四条件前肩与RECOR完整后肩授原稿，作者实际SAVE并完整新增/双肩/本人注自读，actualPOST待root，不预I/DAY。

- SF-2025-ARXIV-2511-03298 — Faraday，Daily2025-11-07补Nov06；exact-v1 II–VII/Alg1–3/T1–7及VIII-A–D必要，2+2+2=6，AGENT-RAG具体gap加深。仅per-query预算/簇内graph与块扫/快SIMD下剪枝净费分责；保预测错剪不可由rerank恢复、selector未全闭、几何/维度条件、跨硬件/recall工作点与SKU/ISA边界及全费。不授ISA实现已核、通用倍率/每query召回、动态更新或SLO；未核图像素/源码/机器码/复现。sole全文PRE/root精确位/实际SAVE/fullselfread/同sole实际POST仅后到canonical事实，不预签。

- `SF-2026-ARXIV-2606-25674` — Daily2026-06-26补Jun25；[exact-v1](https://arxiv.org/html/2606.25674v1)§3–4/T1–3/B/C3必要，原2+1+2=5/encoder-v-storage共同训练消费gap深入。只多b QDQ各contrastive/scoreloss与码/scale/queryindex身份，保weightalphabet-v-outputlevels、16bitstudent/lowbitretr反侧、MRL局部优/metadata费、异CPT/teacher预算与CPU8thread不完备及全费；Eq8逐t维度未闭不补ADrecipe，不采无损/全precision胜或ANN/SLO。未核实现/完整C逐表或复现；root R82完整稿/actualowner PRE后窄SAVE，source_b唯一actualPOST以后到记录为准。

- `SF-2025-ARXIV-2511-00805` — Sagan，Daily2025-11-05补Nov04BJT；[REaR exact-v1](https://arxiv.org/html/2511.00805v1)§2–5/Limitations/T1–5、A1–4/T6–7必要，2+2+2=6。仅queryrelevance/列兼容候选/最终执行分责及离在线资产差额，保主附refine配方不一、gold召回非SQL保证、局部反退/有限合库与全费，不采唯一score或净速/安全。A5仅说明非T8全组数字，图只caption，未核代码/index/SQL或复现；完整PRE/root精确位/实际SAVE/fullselfread/sole磁盘POST只本日canonical真实层，不预签。

- `SF-2026-ARXIV-2606-26441` — Daily2026-06-27补Jun26；[GPUSparse exact-v1](https://arxiv.org/html/2606.26441v1)§3–5/6.1–4/6.8–10/6.12/7必要由SOURCE_ROOT首备/sole reader实际独读，2+2+2=6。只posting消费布局/fusedscatter与work-utilization/分数buffer-batch延迟分责，保FP32非bitwise/T10反侧、padding-clearing实现未核、44GB峰值/E2E实测估算/CPU资源不同及全费，不授普适235×或动态更新；未核代码/复现。独立PRE与实际SAVE/POST以后到真实层为准。

- `SF-2026-ARXIV-2606-26439` — Daily2026-06-27补Jun26；[TileMaxSim exact-v1](https://arxiv.org/html/2606.26439v1)首次必要§2–4/Alg1–3/IOproof/6.1/6.4–5/6.8–11/7由sole reader R43完成，2+2+2=6。只维度tile归约顺序/PQ LUT融合消费；保量化rank反例、overlap非全rank恒等/小候选反退、理想IO与实际HBM不同、候选及pipeline估算边界/全费，未核代码/复现。不倒灌v2，独立PRE/SAVE/POST以后到真实层为准。

- `SF-2025-ARXIV-2511-03214` — Faraday，Daily2025-11-07补Nov06；Language Graph Model exact-v1 §3全部双图/3.2.3/3.3/Alg1/式2–4、§4全部/T1–3与§5、Appendix9必要域，2+1+2=5。只采移除直接自证句后的关系核验输入及unknown暂收分责；保剩余同源/唯一证据丢失、公共QA关闭reflection、非Unsupported比例非gold召回、局部反退/截句与全部费用，不采全正确/完备/无偏judge或净SLO。未核全附录prompt/原数据/图像素、代码或复现；完整PRE/真实SAVE/fullselfread/sole实际POST以后到本日canonical为准，本注不预签。

- `SF-2025-ARXIV-2511-00875` — Sagan，Daily2025-11-05补Nov04BJT；[Backpack ranking exact-v1](https://arxiv.org/html/2511.00875v1)§1–5/Eq1–6/T1–2必要，2+1+2=5，仅非上下文sense/属性统计/聚合系数到scorer接口差额深入。保原ranking训练、MLP非线性/头描述口径、相关性损失、TF单次0与signed跨query抵消/字典人口及全费，不采真实公平、无训练或完整可执行recipe；图仅caption，未核代码/排名或复现。全文PRE/root精确位/实际SAVE/fullselfread/同sole磁盘POST只本日canonical真实后到层，不预签。

- `SF-2025-ARXIV-2511-04087` — Turing，Daily2025-11-08补Nov07；[E-CARE exact-v1](https://arxiv.org/html/2511.04087v1)§3–5/式1与adapter/相似式、T1–5/A1–5/T6–13必要，2+2+2=6，具体typed-factor摊销接口差额深入。仅历史pair推理物化、两侧映射与下游消费分责；保打印相似归一受度数混杂、posting不由factor数界定、生成/未连边非真值、split/指标角色/质量反退及全部离线/在线费，不采pool无关、无人工或完整一次forward/生产SLO。未核图像素、源码或复现；PRE/真实SAVE/fullselfread/sole实际POST仅以后到canonical真实层为准。

- `SF-2025-ARXIV-2511-04473` — Turing，Daily2025-11-08补Nov07；[GTSQA/SynthKGQA exact-v1](https://arxiv.org/html/2511.04473v1)§3–7/T1–3、A1–4直接生成/逻辑/冗余例、B/TB2、C1–3配置与captions必要，2+2+2=6/具体监督支持接口差额深入。只query-conditioned CONSTRUCT标签相对最短路与witness/完整匹配/候选图分责；保NL忠实、合法替代证明、gold补边oracle、reader筛选/留出身份、SRprecision反退及全枚举/训练/回归费，不采全自动无错、最小充分证书/所有task或净SLO。Alg1停止与A4示例QID打印未闭不补代码recipe；未逐核全A1拓扑表/D案例/E比较、图像素、数据/源码或复现，current TMLR/新transfer不倒填；PRE/SAVE/fullselfread/sole实际POST仅后到canonical真实层为准。

- `SF-2026-ARXIV-2611-04480` — Daily2026-11-05窗Nov04，2+2+2=6；消费nov05_source_slice S49/S50唯一必要/actualowner/完整两段PRE，[exact-v1](https://arxiv.org/html/2611.04480v1)。作者实际读Vgent/SI-LLM完整双肩接受；只query-conditioned原声reader取证与chronological交付，保native/supervised occurrence分域、ASR内容题/全局证据/高IoU反侧、question-dependent全scan/多问未摊销/A100BF16batchshape/fullcap/ND全费。未核实现或复现；窄SAVE/fullselfread后sole actualPOST按后到真实记录，不预I/DAY。

- `SF-2025-ARXIV-2511-06446` — Daily2025-11-12补Nov11；SR-KI exact-v1 §3–6/A.1–3/B.1–3必要由same sole R74首次准备、writer消费，2+2+2=6，仅专门KB表示/监督检索层与跨层索引consumer gap深入。保非nativeprefixKV/唯一层、训练补gold-v-部署、40K含fact/ID双载荷、pool/拒答反退和encoder/全库扫描/驻留/全部训练更新回归费；不采99.75%总算力节省、天然source/事实正确或实时保证。未核图像素/全附表/外部代码或复现；完整PRE/真实SAVE/fullselfread/同sole磁盘POST仅本日canonical后到真实层，不预签。

- `SF-2026-ARXIV-2611-04264` — Daily2026-11-05窗Nov04；3+2+2=7；sole S117 exactv1 III–VIII通用retrieval必要/安全和actual压力分母gap深入、S118完整单段PRE。作者实际读RAGDefender两完整前肩/字符span取证两完整后肩与Ch75/77接口接受。仅per-target预算/多target/全库份额和query真实披露、曝光/证据/utility分责；保contentcontrol非恶意语义因果、Qrels/MMR及误删反侧/全费，非下游ASR/通用阈值；不引生医应用、不存或执行recipe。未核实现复现，窄SAVE/fullselfread后sole actualPOST按本日后到真实记录，不预I/DAY。

- `SF-2026-ARXIV-2611-03725` — Daily2026-11-05窗Nov04；2+2+2=6；root仅download/题摘后转授，slice S153唯一exactv1 §3–9必要与trace映射/定位评价actualgap深入，S154完整两段PRE。保referencefree仅runtime/offline监督、observable与reconstructed来源/natural-injectedmanifestation/label共schema、LOPO退步/run误报与全费，不授唯一根因/生产SLO。作者亲读归因完整前段/SF与CSV-schema完整后段/相邻交接接受后窄SAVE/fullselfread；未核代码/部署或复现，原sole actualPOST按后到真实记录，不预I/DAY。

- `SF-2025-ARXIV-2511-07025` — Daily2025-11-12补Nov11；Nemotron exact-v1 §2–6.4/T1/3–7/A/B必要由same sole R88首次实际备、writer消费，2+2+2=6，仅报告新增HN分母/合成源-v-域内监督和reader资格gap深入。Oct21模型旧card最低core不重收，报告16.1M与旧16.4M不拼；保1B消融域、同规模teacher非全费公平、任务反退/参数平均非ensemble与全部制备训练索引费，不采所有语种/普遍最优或净服务保证。未核权重/代码或复现；完整PRE/真实SAVE/fullselfread/sole实际POST仅本日后到事实，不预签。

- `SF-2025-ARXIV-2511-06073` — Daily2025-11-12补Nov11；Licensing Oracle exact-v1官方PDF23页，SHA256 `8e97c720f1a6898131628d500536c02a854b071639c57a13f51816660b36b081`。同sole R125首次差额§3–5/6.1及末资源/伪码/七SHACL，旧同v1 §6.2–6.3有效必要直接复用，2+2+2=6且中心强保证深入。仅KG成员/蕴含与shape的输出许可-v-外部truth/抽取覆盖/发布边界gap；保完美抽取假设、空循环未闭、LLM补KG循环性、不等分母/n1、CVRR50%/AP与LA人口及全费。不采必要充分/零hallucination/完整token流阻断/Science应用保证，未核代码/图像素或复现。PRE/真实SAVE/fullselfread/同sole实际磁盘POST以后到canonical实际层为准。

- `SF-2025-ARXIV-2511-10240` — Daily2025-11-15补Nov14；sole R80首次exact-v1机制/主表/ablation/费用与currentv2 UQ差额必要由writer消费，2+2+2=6，仅全链及各prefix进入末端候选的granularity差额深入。保path非事实写回、候选漏召/多链非约束证明、Dirichlet rawlogit正值/shift/首token未闭与v2删式非修正、黑盒无UQ、composition/去prefix反侧及全费；UQ强可靠性在本日canonical具体隔离，不采消幻觉/逻辑完备/净SLO。未核图像素/代码/实现或复现；实际PRE/SAVE/fullselfread/same sole actualPOST仅按本日后到事实，不预签。

- `SF-2025-ARXIV-2511-07328` — Daily2025-11-12补Nov11；Q-RAG exact-v1 S3–5/Alg1/Eq1–7/T1–3/A1全部Th1–2/Lemma证明/A2–3必要writer首次，2+1+2=5，仅support终奖训双encoder value/state与原文reader/位置消费gap深入。保GTfacts非answerreward、Eqnstepbootstrap缺γ^n-v-Alg递归、A/A_t/terminal/α0未闭；固定r/freq非代数，r2/freq1/T[0,2π]端点同F不能uniform拟合t/2π<.5反例，增维增频/PSD/eigenfunction和rate桥不采。Hotpot低Beam/MusiqueEM低SearchR1、plan分项退、RULER1M非全100和全嵌入/索引训练搜索生成费保；单A10080G≤12h仅该scope。未核曲线像素/code/实跑，不采完整recipe/普遍逼近收敛或任意长度净速；必要独核/全文PRE/SAVE/fullselfread/solePOST仅本日真实后到层。

- `SF-2026-ARXIV-2607-00508` — Daily2026-07-03补Jul02；exact-v1 §4/5.5/5.7/6必要，2+2+2=6，sole R21 Source。仅atomic查询合并/手工cost逻辑树与底向上执行差额深入；保context-dependent DP非全局最优、planning/execution局部计时和全teacher/失败费。未核代码/复现，不授realtime。same sole完整PRE已通过、root已授本窄位，作者真实保存并读回；same sole实际POST R29已通过、指定窄位已释放，不预日级。

- `SF-2025-ARXIV-2511-12142` — Popper，Daily2025-11-19补Nov18；exact-v1 S3–6/S4四式/T4–6、A1.5/A2.2/A3.1，事前2+2+2=6/R339，Mill R342完整受限中心/标准。只query驱动检索后独立doc读取排Q/I、派生内容合成但回原doc核验的producer-reader差额深入，不重复已有claim/citation量尺。保157Kpool-v1000test、gold/comment筛选与judge共享偏差/人核评次未闭、sentence等权-v-fact分母、KE有MAUVE反退/T4T5 Qwenflu冲突/GPTCoTKE实际3.8pp；APIid/8A6000/precisionCI全费ND。未原Reddit/图像/全模板/代码或运行，不授去bias/视觉真值/内部使用或普遍省费。完整PRE/真实SAVE/fullselfread/同sole实际POST依后到事实，不预签。

- `SF-2026-ARXIV-2607-00768` — Daily2026-07-03补Jul02；exact-v1§3–8/Algo2/T1短proof必要，2+2+2=6，same sole R36 Source。仅memory-HNSW失败bridge候选-v-result、stride/scan crossover差额深入；保W满skip反例/期望不等保证、BR0仍stride、全部N谓词费与合成相关人口/mean非P95。未核代码/复现；same sole R42完整PRE通过、root指定窄位许可后作者实际SAVE/完整受影响段自读，actualPOST待same sole。

- `SF-2026-ARXIV-2611-07393` — Daily2026-11-07；exact-v1 §3–6/Tables1–4，2+1+2=5，标准必要后仅离线跨模型fusedKV资产的具体gap深入。Qwen3-4B-Base→0.6B、A10040GB、greedy/top-1固定preamble，含QASPER judge分歧、长输出在线反慢与每文档KV大存储；不授top-k组合、净加速或实现复现。root实际必要/当前owner/完整PRE通过；实际SAVE/selfread与非writer POST按本日后到记录，不预签日级。

- `SF-2025-ARXIV-2511-13201` — Popper，Daily2025-11-19补Nov18BJT；Cog-RAG exact-v1 S4/Eq4–15/S5/T1–2/S6–7/A/C/E/F3必要，事前2+1+2=5、Mill R545准入日/R551与R553完整标准；R551实际F4评价prompt独立源层复用，不冒writer额外自读。仅theme/entity双结构→A_theme条件实体补检→原context回填的唯一AGENT-RAG gap深入；保主题错传/LLM edge非truth、同模型/有文无文judge分责、T1反退与T2消融解释、全部建图/两级调用费，不采召回/因果grounding/各域应用或净速保证。未全图像素/其它prompt/代码/真实运行，v2会议身份不自动重要修订；完整PRE/真实SAVE/fullselfread/同sole实际POST只本日canonical后到层，不预签。

- `SF-2026-ARXIV-2607-05712` — Daily2026-07-09补Jul08；2+2+2=6，exact-v1 S3–5/T1–4及必要A2/B/G2，query–set监督/轻explore重rerank差额定点深入。保lexicographicgold、同架构额外目标训练、20-v50/union大小、局部反退、cache-vonline与单3090排初检计时/全费；不采全局最优/通用F5/净速，未核全附表/代码/复现。PRE/root窄位/SAVE/actualPOST以后到真实层为准。

- `SF-2026-ARXIV-2607-04625`，[exact-v1](https://arxiv.org/html/2607.04625v1#S3)§3–5及Limitations，2+2+2=6；只ordered-page labels/分奖励与child丢弃-v-root负页后备，保组合消融、born-digital/自产记忆错误和全调用费。root必要/owner及完整PRE实际通过并授局部位；作者实际SAVE/fullselfread，root实际POST待核，未复现。

- `SF-2026-ARXIV-2607-05803` — Daily2026-07-09补Jul08；2+2+2=6，exact-v1 Def1.1/S3.1–3.3.2含相关证明/S6–8；仅operator胜出-v符号及索引兼容差额深入。保exact/contextual稀疏/F/M/精度限定、learned连续权重/额外容量及有限合成/穷举无ANN全费；不采普通MaxSim无负分、语义否定不可能、固定bit三维或净速，未核代码/复现。PRE/root窄位/SAVE/actualPOST以后到真实层为准。

- `SF-2026-ARXIV-2607-06036` — Daily2026-07-09补Jul08；2+2+2=6，exact-v1 §3–6必要，pooling在encoder训练forward/MaxSim loss内与detached assignment差额深入。保teacher/negative筛选、同数据无pooling反侧、PF1反退/跨域方法退、single-run及SciFact两run、NanoBEIR exact-vBEIR PLAID与全费；不采83%字节/QPS或普遍无损/最佳算法。未读A全部数表/代码或复现，PRE/root位/实际SAVE/selfread与same sole实际POST以后到为准。

- `SF-2025-ARXIV-2511-18313` — Daily2025-11-26补Nov25；exact-v1§3–7/Eq1–2/T1–6/A2–3必要、2+1+2=5，仅directed reachability硬过滤-v语义排序gap深入。保六30node/60edge合成图/Apple16GB、查询人口冲突、T3 relevance−.10真实反退、42.3ms总-v2.1msBFS及空集fallback取消约束/全费用；不采原显著outperform或授权/事实保证，未核实现/复现。PRE/SAVE/POST依后到事实。

- `SF-2026-ARXIV-2607-06283` — Daily2026-07-09补Jul08；[exact-v1](https://arxiv.org/html/2607.06283v1) §3–7必要，2+2+2=6。仅skill召回后task/stage覆盖选择差额深入；保forcedargmax无abstain/端点非真实前置、cut非成功概率、Top30固定召回、dedup非顺序/重复执行、不同selector及Top1/Top2均值非同预算与全部离线/在线费用。未核全部prompt/源码或执行复现，不引ScienceWorld科学应用结论；PRE/SAVE/solePOST据本日canonical实际层。
- `SF-2025-ARXIV-2511-19324` — Daily2025-11-26补Nov25；消费R116 exact-v1§3–5/T3–4/7–8/C/D/E必要、2+1+2=5，仅translation/粒度/firststage-v强插gold重排同链gap深入。保7k–26k库/512tokens、相关query翻译组/labelsplit未闭、translation和contrastive反退、timestamp非真实秒数/全费；不采用oracle为端到端改善/40–80%实测延迟或通用exact阈值，未核全曲线/实现/复现。PRE/SAVE/POST依实际后到。
- `SF-2025-ARXIV-2511-19325` — Daily2025-11-26补Nov25；消费R117 exact-v1§3–5/T4/A全部prompt及sole实际核原PNG T5/6，2+1+2=5，仅translation/expansion顺序与originalquery/跨域consumer gap深入。保BM25异质qrel、doc-only反退/Hit-vMRR、SFT跨域全负、缺中间control/完整训练预算与全费；writer不冒本人看图，复用same sole有效像素证据，不授翻译/扩写唯一因果、dense效果或普遍公平，未核实现/复现。PRE/SAVE/POST依实际后到。
- `SF-2025-ARXIV-2511-18659` — Daily2025-11-26补Nov25；消费R127 exact-v1§2–5/A/B/F4/G及相关表必要、2+2+2=6，仅冻结文档资产/两consumer与hard-forward soft-backward gap深入。保2M Wiki/teacher/训练gold、ST有偏/原A14/A16理论反例、entity丢失/质量反退及coldcompression/全费；不采完整Jacobian recipe/无label/高压缩无损或全SLO，未核实现/全部像素/复现。PRE/SAVE/POST依实际后到。
- `SF-2025-ARXIV-2511-17908` — Daily2025-11-26补Nov25；writer按事前P/2+1+3=6读exact-v1§3–5/校准式/T1，仅positive-calibration保留界-v答案支持gap深入。保两集snippet/同Llama标签generator/10%人审限定、exchangeability/overlap/k>n约定未闭、LLM .680†低.690与ConRed方向冲突、无heuristic对照和全部评分费；不采用每题/真实支持或普遍F1提升/等效/净速保证，未核图点/实现/复现。完整PRE/SAVE/POST依实际后到。

- `SF-2026-ARXIV-2607-06507` — Daily2026-07-09补Jul08；[exact-v1](https://arxiv.org/html/2607.06507v1) 核心/关键对照/直接限制及相关实现必要，2+2+2=6，仅原子操作合法集与轻量价值ranking具体差额深入；保正文限定、反侧/完整人口与全费，不授通用正确性、安全或净速度。未执行源码/复现实验；真实PRE/SAVE/sole实际POST见本日canonical。

- `SF-2025-ARXIV-2511-21121` — Daily2025-11-28补Nov27，2+1+2=5；R45 exact-v1 §3–4/App必要，仅four derived-text视图→原页VLM消费gap深入。保query expansion/RRF、42KB非全索引、10–14ms不含生成、3K84-v85KB以及FinanceBench148-v150/模型与metric不齐反侧；全建库/更新/读取费，未核实现复现，不授无OCR错误/普胜。
- `SF-2025-ARXIV-2511-19648` — Daily2025-11-27补Nov26，消费sole R102 exact-v1III–V/A/B/Alg1–2/TI–IV必要，2+2+2=6，仅全关系plan/BFS执行-v蒸馏计划/局部scorer剪枝gap深入。保给定hop/菜单与单MetaQA支持、假grounded答案/深度质量交换、14MB与时间口径未闭/queryembed计时ND和全费；不采全无幻觉/同质量100倍或零API，未核曲线/code/训练图运行；PRE/实际POST依后到。
- `SF-2025-ARXIV-2511-19987` — Daily2025-11-27补Nov26，exact-v1§3–5/Alg1–3/T1–2/Pt0.A1–3必要，2+2+2=6，仅实体抽象→原域expert/query-only域路由→pairrerank gap深入。保label语义/负例印式/择点/同预算缺层、表差额/tie/已知域-v未知域与HWprecisionND及全费；不采zerooverhead/原prob正确或全域无忘，未核像素/code/复现；PRE/实际POST依后到。

- `SF-2025-ARXIV-2511-21401` — Daily2025-11-28补Nov27，2+1+2=5；R103 exact-v1 §3–4/结论必要/反侧深入，仅source合法span-v语义支持-v完整覆盖gap。保186CZ/SK/两人非唯一gold、116invalid/valid选择、Hungarian遗漏、不同interface及全费；未核逐题真值/实现复现，不授约束decode全修复。

- `SF-2025-ARXIV-2512-00329` — Daily2025-12-03补Dec02；exact-v1 §2–4/Limit/A3–5，2+1+2=5/sole R45；schema/data映射-vSQL消费gap深入。本项TransientTables单domain/不同schema-model/50失败选后人口、Pro表文未齐/fewshot给gold与全费ND；未核实现复现，不授3NF或capacity因果，PRE/SAVE/POST以后到实际记录。

- `SF-2025-ARXIV-2512-00367` — Daily2025-12-03补Dec02；exact-v1 §3–6/T1–3，2+2+2=6/sole R125；仅sectionpair→boundaryartifact→readerbudget gap深入。保U/A及pair定义不齐、115匹配文档/93Mpair/72GPUh、MRR-H5界条件/表文冲突、T2p<.3不授90%及全部费；未核实现复现，不授全域净速，PRE/SAVE/POST以后到实际记录。

- `SF-2025-ARXIV-2512-00881` — Daily2025-12-03补Dec02；exact-v1 Methodology/Experiments/A–E/Table2，2+2+2=6/sole R115；仅externaledit-vhopconsumer gap深入。保1278edit/11773subquestion/alias9.49、视觉top1/冲突未闭、HAcc合取与去Decision反退、外部API/5L40及全费；未核实现复现，不授内部改写，实际POST以后到记录。

- `SF-2025-ARXIV-2512-03413` — Daily2025-12-05补Dec04；exact-v1 §4–6/T7/A2，2+1+2=5，sole R47。仅tree/graph/sourceblock粒度路由差额深入；保g=.6与next>previous/g对平坦正分即merge反例、完整ER recipe不采用、snapshotglobal、去graph联禁skyline/substring指标/筛选人口与全构建/查询费。未核实现复现，不采实体真值/开放穷尽；PRE/SAVE/POST以后到canonical。

- SF-2025-ARXIV-2511-22150 — Daily2025-12-02补Dec1；2+1+2=5，R29必要标准，R165/§126仅多descriptor signature/采样fold身份→曝光两极预测消费者gap深入。保datasetheldout非新model、.77非全库/relevance、query与全部计算费，不采无标签自动选型/公平修复；未核全成熟数学附件/代码复现。PRE/SAVE/POST据实际。

- `SF-2025-ARXIV-2512-01335` — Daily2025-12-03补Dec02；exact-v1 §3/4/6/A1–3/A5/B/E及浮置表，2+2+2=6/sole R186；仅query/corpus联合权限-v表示相近/真实相关差额深入。保五污染文档/两端同符号、clean F1非效用、理论未证/4000GPUh与五路防护全费；未核payload/代码或复现，实际POST以后到记录。

- SF-2025-ARXIV-2511-22247 — Daily2025-12-02补Dec1；2+1+2=5，R159标准/R202实际gap，§150仅batch维variance残差放大支持与空text原图negative资格深入。保M0非删维/ω非已知凸、batch在线路径未闭/多任务triplet反退与全部费，不补固定mask/部署recipe；未核代码复现。PRE/SAVE/POST据实际。

- SF-2025-ARXIV-2511-22843 — Daily2025-12-02补Dec1；2+2+2=6，R112标准/R203实际gap，§150仅relatedentity图像文档支持→patch读text/entitytoken加权→MaxSim消费深入。保实体/qualifier歧义、去捷径局限/max统计、多图反退/oracle权限与更高延迟全部费；不重计成熟lateinteraction，未核代码复现。PRE/SAVE/POST据实际。

- SF-2025-ARXIV-2511-22715 — Daily2025-12-02补Dec1；2+1+2=5，R103必要标准/R207实际gap，§152仅全图/subjectcrop→逐段critic-v-trace监督/终值RL消费深入。保goldteacher支持/Yes非truth/trace无用仍答对反侧、ratio1非零梯度/旧copy等未闭与全费，不采保全/faithful或净省；未核代码复现。PRE/SAVE/POST据实际。

- `SF-2025-ARXIV-2512-05959` — Daily2025-12-09补Dec08，exact-v1 §2–4/§8–11/T3–4必要，2+1+2=5；仅两向正确性transition/reader条件净收益与oracle权限gap深入。保answer构库/生成caption参照、F3caption-v表冲突、Qwen3/32B正反例、judge有限人评、解码混杂与全生命周期费；不采单调规模因果/理论上界/净SLO，未核全图像素/代码复现。PRE已通过，SAVE/自读/POST以后到实际层。

- `SF-2026-ARXIV-2607-10491` — Daily2026-07-15补Jul14；2+2+2=6，exact-v1 §3–4/5.1–4/5.8–9/6.4/A–B标准必要，仅conflict→fullframe-v强制重归一接口差额深入。保M0/1/dogmatic总质量edge、顺序/互斥覆盖与共源代理，P/R/F1具名口径不齐/offset人审误差、普通CRAG反退及70Bplacement/全費ND；不授无条件validity、概率校准/拒答性能或净SLO，未核源码复现。PRE/SAVE/fullselfread/solePOST只后到本日真实层。
- 2026-11-14：2607.10463v1（GRASP）经本日作者与sole reader核§2–6/Limit及A2/A3，仅采用两search候选与显式parent Read的联合动作/credit资格分责；保gold-title不等support、joint消融/辅助reward边界及完整费用，不采普遍互补、answer主导或生产SLO。Owner AGENT-RAG；旧StateRAG与QueryPolicy完整肩部不改。

- `SF-2025-ARXIV-2512-06464` — Daily2025-12-10补Dec09；R37 exact-v1必要定义/评价标准层，2+1+2=5；仅teacher完整context-v-singlepassage运行consumer差额深入。保5k/10-20候选/A10040FP16、标签不等groundtruth/EM反退与全费，ACL目录月份非首公开日；未核全prompt/实现复现，PRE/SAVE/fullselfread/solePOST以后到事实。

- `SF-2025-ARXIV-2512-06476` — Daily2025-12-10补Dec09；R37 exact-v1标准必要，2+1+2=5；仅missing-hypothesis producer/cluster代表与original-context checker差额深入。保5×Llama3.1-8B/temp.5/MiniLM/GPT4o、strict/default分协议与反退，非逻辑完备/临床真值；未核全API/代码复现，PRE/实际SAVE/fullselfread/solePOST以后到事实。

- `SF-2025-ARXIV-2512-05399` — Daily2025-12-09补Dec08；2+2+2=6，消费soleR65 exact-v1 §3–8及CNF必要D条件充分标准层；仅cheap scaffold/独立阳性校准→同predicate复核差额深入。保固定人口/样本条件、模拟GT成本非真实LLM/墙钟、Police反侧和全费；未全proof/实现复现，PRE/SAVE/POST依实际。
- `SF-2025-ARXIV-2512-05958` — Daily2025-12-09补Dec08；2+1+2=5，消费soleR80 exact-v1 §2–5/A1/A3标准充分层；仅固定可分max-game/来源信用换计算差额深入。保utility改变/互补不可表、gold和位置权限、全部输出费，不采现实归因/商业支付保证；未全baseline/复现，PRE/SAVE/POST依实际。
- `SF-2025-ARXIV-2512-06334` — Daily2025-12-10补Dec09；原C经R33具体时间消费者纠正为2+1+2=5，writer§66 exact-v1 3.1–3.2/Alg1–2/4.2/5标准必要；仅异scene异模态候选→pivot时间rank消费者gap深入。保indicator未全闭/同video和单位、Gemini quota/latency、有限案例非系统因果及全费，不采严格时序solver/净速/全面召回；未核GUI全部像素/代码或复现，PRE/SAVE/selfread/same sole actualPOST按实际。

- `SF-2026-ARXIV-2607-13728` — Daily2026-07-17补Jul16；[target-v1](https://arxiv.org/html/2607.13728v1)§4/5、D1–2与F1–3必要，2+2+2=6，仅确认owner缺口后的query-NN cluster CE、独立database硬quota assignment及构建/候选消费者深入。保Eq7成本-v-maxauction符号未闭/有限填充/稀疏可行性、不采exactsolver或单调保证；已知query-database shift非未来任意drift，mQ不含probing、Deep100M标签7h3m/总8h9m与全费，不核全F4–5/G或实现复现。

- `SF-2025-ARXIV-2512-06641` — Daily2025-12-10补Dec09；原2+2+2=6，soleR176 exact-v1 §3.1–3.3.2/式1/SFT、§4.1–4.4.3/T1–3/caption标准充分复用。仅HTML地址-v同快照回取/AR输出consumer gap深入；保teacher五次/三票/gold补页与过滤人口、ME100取62高agreement/Firecrawl10%非同总体、Musique反退、A800提取时延非全RAG/SLO及全费。未核全A/B/全部prompt/实现或web复现，不采无损DOM/任意长全支持，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-06636` — Daily2025-12-10补Dec09；原2+2+2=6，soleR175 exact-v1 §3/4/5.1–4/式1–3/§6.1–3/式4–6/Alg1/§7实际必要文字标准充分复用。仅HNSWprefix/矩score-v经验ef表和动态校准gap深入；保单dominantquery的±1非Gaussian反侧、cosine/M16/k100或1000/ef上限5000、200proxy-v10kbaseline准备费、DeepImage高k/r更慢/变库rebuild与全费。sole实际短CLTproof附带读史保，未冒全部7.3/全图表/全A–C/实现复现，不采每query保证/无参数零费，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-14313` — Daily2025-12-18补Dec17；2+1+2=5，same sole R39标准必要，writer实际当前owner，仅hop→k proxy/即使GT失配的预算consumer gap深入。保MuSiQue/2Wiki不同候选权限、pooledsplit非域外、Mistral重排/位置另费与fixed5反侧；不采较少context=净速或oracle可部署，未核实现/复现。完整PRE/SAVE/selfread/actualPOST依本日事实。

- `SF-2025-ARXIV-2512-12938` — Daily2025-12-17补Dec16，2+2+2=6；§41/R58/R282标准六要素与§175 exact-v1§3.1–3.3.2/T1完整接口层复用，仅metadata/tag scope→session ANN物化→跨workspace制备cache→归档控制信息/重建寿命gap深入。保ancestor扩scope/误滤漏证据、ACL分权、invalidate/内容版本原子性未披、重建非历史快照/删库非全删除、p/W/Q摊销假设/造题同源及全费；只一般RAG机制不采医学科研应用/真实企业效果，未核全图/代码/运行复现，PRE/SAVE/fullselfread/solePOST依实际。

- `SF-2025-ARXIV-2512-13055` — Daily2025-12-17补Dec16，2+1+2=5；§43/R63/R306标准与§192 exact-v1 Method/E1–9/Prop1必要完整机制复用，仅固定fg/gallery向量、GPS地点均值negativebank与diagcov上界正则→轻fq兼容consumer gap深入。保同d非兼容/GPS额外监督/均值丢模式、Jensen上界非目标等价/高方差非真nuisance、分项R5反退/未追平大fg/编码非端边全链速度、.26min非完整fg制库与全费；不采无监督/完整capacitygap关闭/导航安全或终身免回填，未核图像素/代码/运行复现，PRE/SAVE/fullselfread/solePOST依实际。
- SF-2025-ARXIV-2512-13169（Experimental）：[exact-v1](https://arxiv.org/html/2512.13169v1) §3.1–3.4/4.1–4.3/E1–5/Alg1/5.1–5.4及6，R327标准层复用，仅同video严格frame链/索引span罚与完整score→jointDP/runningmax consumer gap深入。保四frame/shot非秒差、top-k未必全S/无absent/λ按GT调、无总体recall/timing与全索引/矩阵/DP/原frame回归费，不采SOTA/真实事件全满足/O(NT)全服务实时，未核截图像素/QUEST实现/代码或运行。

- `SF-2025-ARXIV-2507-23386` — Fermat，Daily2025-08-02窗Aug01；exact-v1 §3/4.1–4.4/T1/A4、soleR12必要/R23 PRE，2+2+2=6，仅双向producer→前置token→causalconsumer/拼接索引gap局部深入。不采85/82摘要效率上界、全部任务优或AR前缀等价；保数据/LoRA/额外encoder和索引费，未核全附件/实现复现。PRE/SAVE/自读/POST依实际。

- `SF-2025-ARXIV-2507-23242` — Fermat，Daily2025-08-02窗Aug01；exact-v1 Method/Experiment T3–6/Conclusion与soleR12必要/R23 PRE，2+2+2=6，仅retriever-specific reward/跨consumer反退gap深入。保2145内部文档/合成queries、semantic/hybrid反侧、Eq7–9未闭及全训练/在线改写费；不采current版benchmark/答案正确性或一般迁移，未核Table7数字/全附件/实现复现。PRE/SAVE/自读/POST依实际。

- `SF-2025-ARXIV-2507-23581` — Fermat，Daily2025-08-02窗Aug01；exact-v1 §3/4.1–4.3/T1–4/A3与soleR24精确PRE，2+2+2=6，仅PRA→CAF阶段目标消费gap深入。保§4.1.4 k=1退化累加、mask继承R1-Searcher、Qwen2.5/LoRA/HippoRAG2、metric反侧和全部制备/训练/推理费；不采已执行衰减/硬cap、普遍充分性/最优净速或exactreward实现，未核全附件/源码复现。PRE/SAVE/自读/POST依实际。

- `SF-2025-ARXIV-2507-23104` — Fermat，Daily2025-08-02窗Aug01；exact-v1 §4/5.7–5.9/6.2及soleR46必要，2+2+2=6；仅query×keyword×typedentity→tableprediction→fullschema差额深入。保50table非tokencap、可选train200权重/关键词反退、CRUSH换模型与reported baseline、输入费非总费，不采全量纯retrieval增益或通用净省，未核实现复现。PRE/SAVE/自读/POST依实际。

- `SF-2025-ARXIV-2507-23358` — Fermat，Daily2025-08-02窗Aug01；exact-v1 §3/4.1–4.5/4.8必要/T2–4，2+1+2=5；仅query→DST→ontologyupdate状态producer差额深入。保顺序seed/SQLerror非truth、DSTonly不显著/阈值误merge/hotel反退与全费，不采无污染/全域最优，未核代码或复现。PRE/SAVE/自读/POST依实际。

- `SF-2025-ARXIV-2508-00579` — Daily2025-08-05，MMRAG-DocQA exact-v1 HierarchicalIndex/Multigranularity/Experiments/T1–5；5分标准必要，仅parentpage原多模态与跨页summary双载荷gap深入。保v1名非MHier、T2/T4模型口径、UNA反退/超过10干扰及全部解析维护/reader费；未核代码/复现，不授完整召回/摘要真值或净速，实际PRE/SAVE/POST见本日REVIEW。

- SF-2025-ARXIV-2508-02538 — Maxwell，Daily2025-08-06补Aug05；exact-v1§3/4/A1.2必要，2+1+2=5，仅query×target边际缩放→targetoffset/双bank消费者gap深入。保testquery-v历史bank权限、uniform非相关真值、三角不等式不能授必缩差/表6局部退与全部费；HWprecision/fullwallND，未核代码复现，不授全库或普遍收益，PRE/SAVE/POST依实际。

- SF-2025-ARXIV-2508-01696 — Maxwell，Daily2025-08-06补Aug05；exact-v1§2.2–2.4/3/C/G必要，2+1+2=5，仅candidate-first induction两路→聚合与单response适配gap深入。保6.8k/1151DPO/goldfilter、LoRAr16/五epoch/A100/21MWikiK5、teacherforcing非跨离散反馈、short行映射/Hotpot反退与全部fee；不授独立知识或全局最优，未核代码复现，PRE/SAVE/POST依实际。

- `SF-2026-ARXIV-2611-17853` — Daily2026-11-17窗Nov16，exactv1III–V/Alg1/TI–IV必要，2+2+2=6；仅candidate比较→factquery→candidate-withheld imagecheck载荷分责差额深入。保same8calls非等token/wall、NT/NV反侧、completed条件/None人口及自动judge，无代码/图像素/复现；不授完全blind或无误。PRE/SAVE/fullselfread/same soleactualPOST以后到实际层。
- `SF-2025-ARXIV-2512-16795` — Daily2025-12-20补Dec19；2+2+2=6，R89 exact-v1§3–5 必要；只监督中逐文档 verdict/span→冲突阶段→回答/拒答及逐项验收。保 539 题/54 测试、Qwen/Mistral7B rank64/RTX6000Ada、部分 Mistral correctness/citation 反退、gold type 非上界和人工/全部费用；不采形式因果链、可靠拒答或开放 RAG 保证。
- `SF-2025-ARXIV-2512-16883` — Daily2025-12-20补Dec19；2+2+2=6，§67 exact-v1 §2.1/3–4/B2–3/C3，只两阶段问题级决策与分开的求解消费者。保全调用降34–38%非逐次必要性、Qwen/Llama EM局部反侧、F1 定义和 Direct NQ 实例不合、A100/H100与预算不同及全费；不采精确F1或完整净成本结论。
- `SF-2025-ARXIV-2512-16083` — Daily2025-12-20补Dec19；2+1+2=5，R109 exact-v1 §3/5/表4。仅显式桥接列拓扑、来源资格与真实语义分责；保 k2加桥召回增/prec.8337→.7010、BIRD EX59.8→59.7、离线补边与全部生成成本；不采连通即正确或权限。
- `SF-2025-ARXIV-2503-04388` — Weekly 2025-W10；[exact-v1](https://arxiv.org/html/2503.04388v1) §§2–3、Figs. 2–3、Table 1，3+2+2=7。只整合固定 token 下的文档数与干扰来源对照；保 Qwen2 各档差距小、随机 Wikipedia 只反转受试大模型趋势、Table 1 非等长与原文补齐混杂。不采纯文档数归因、事实支持或部署规则；未复现。主协调 PRE 通过，作者窄写及实际回读；独立 POST 待核。
