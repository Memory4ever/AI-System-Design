# Daily Research — 2024-12-25

**规范：** V3
**窗口：** 2024-12-24 ～ 2024-12-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T22:55:06+08:00

## 1. 结论

缓存并不只有一种可改变的属性：Symphony 改变**已有会话状态何时、在哪里恢复**；HashEvict 改变**哪些历史仍在**；DeepMind 的 latent coprocessor 改变**冻结解码器实际消费什么条件**。第一种不应改变模型条件，后两种改变输出分布，不能借用无损复用的保证。多模态测量同样要拆开：单帧／短时外观稳定不能替代多事件完成，单模态检索命中也不能外推到图文联合查询。

在本窗有界主题查询中保留 15 个唯一材料家族（14 个首次公开、1 个重要修订），逐项审阅。书中已有承载的服务调度与近似淘汰原则不改写；其余受限对照保留在报告。厂商目录、公开日期及暂停边界见 §5；原榜段落原始计数不是逐项审阅数或无遗漏保证。[发现账本](../_sources/daily-20241225/DISCOVERY.md)

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 12-20 → 12-27，[Deliberative Alignment](https://openai.com/index/deliberative-alignment/)与 arXiv 新入库定点去重。 | 已检查 | 12-24 的 arXiv 行不重复收录已经公开的作者正文。 |
| SRC-ANTHROPIC | [研究目录](https://www.anthropic.com/research)、[12-21](https://web.archive.org/web/20241221164515/https://www.anthropic.com/news)和[12-26](https://web.archive.org/web/20241226114908/https://www.anthropic.com/news)新闻窗口边界、[Alignment Faking 作者页](https://www.anthropic.com/research/alignment-faking)。 | 已检查 | 只核现有研究与工程切片；原案例不是本窗新增。 |
| SRC-GOOGLE-AI | [Research 十二月博客](https://research.google/blog/2024/12/)与 [DeepMind 论文页 p3](https://deepmind.google/research/publications/page/3/)的 12-10→12-23→12-26 切片，定点核 latent coprocessor 的正文链接和原榜。 | 已检查 | DeepMind 条目日期不等于早于原榜的同核心独立正文。 |
| SRC-META-AI | [官方博客 p13](https://ai.meta.com/blog/?page=13)相邻模型发布切片；[研究搜索 p9](https://ai.meta.com/global_search/?page=9)、[p10](https://ai.meta.com/global_search/?page=10)作限域定位。 | 已检查 | 博客仅覆可见发布；研究搜索动态页不能证明全部历史研究收录。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml) QwQ 11-28 → QVQ 12-25；作者在原榜的 GME 按同一家族纳入。 | 已检查 | QVQ 的 `+0800` 日期明确窗外，不用 GME 代替其发布。 |
| SRC-DEEPSEEK | [官方更新史](https://api-docs.deepseek.com/updates/) V2.5-1210 → V3 12-26 的模型和系统切片。 | 已检查 | 不前置 V3 技术报告。 |
| SRC-MOONSHOT | [Kimi 更新史](https://platform.kimi.com/blog/posts/changelog) 12-02 → 翌年 01-13；[MoonshotAI 当日组织切片](https://api.github.com/search/repositories?q=org%3AMoonshotAI+created%3A2024-12-23..2024-12-25&per_page=20)。 | 已检查 | 创建查询返回 0，不能代替历史 release 或技术目录。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源及不可分材料，未开入口或替代路径。 | 受阻 | 只在获恢复授权时重开。 |
| SRC-ZAI | 首查[官方 Research](https://www.zhipuai.cn/zh/research)、[发布目录](https://docs.z.ai/release-notes/new-released)，比对 [CogAgent-9B 权重历史](https://huggingface.co/zai-org/cogagent-9b-20241220/commits/main)和[作者正式公告](https://www.zhipuai.cn/zh/news/76)。 | 受阻 | 现行目录不夹住历史窗，仓库提交标题不能证明当时公开。 |
| SRC-BYTEDANCE-SEED | [2024 论文](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)与[英文博客](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true)降序第 0 页。 | 已检查 | 目录页首早于该日；未把栏目日期当 arXiv 首公开。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)与[千帆更新档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)留存的 12-19 → 12-26 模型／运行时切片。 | 已检查 | 仅限可复核的现存档。 |
| SRC-XIAOMI-MIMO | [小米 2025 半年报](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)：MiMo 开源推理模型于 2025 年 4 月首次发布。 | 不适用 | 仅指清单定义的 MiMo 来源。 |
| SRC-MINIMAX | [英](https://www.minimax.io/blog)、[中](https://www.minimaxi.com/blog)、[Agent Tech](https://agent.minimax.io/docs/techblog)及[官方组织邻日切片](https://api.github.com/search/repositories?q=org%3AMiniMax-AI+created%3A2024-12-23..2024-12-25&per_page=20)。 | 受阻 | 找不到日期夹窗的机构历史原目录；StoryEval 的第三方横向分数不是 MiniMax 自身首发。 |
| SRC-ARXIV | [12-24 官方原榜回放](https://web.archive.org/web/20241224040341id_/https://arxiv.org/list/cs/new)，按主线主题、标题及相关摘要去重，并核具名替换。 | 已检查 | 803 New／85 Cross／466 Replacement 是原始段计数；未逐项关闭宽页。 |
| SRC-OPENREVIEW | 仅判断会议或候选的具名触发；本窗未定位相关会议新正文批次。 | 未触发 | 后来的发表不改变首公开；指定暂停单项不查任何路径。 |

## 3. 候选与判断

评分依次为 Design Delta + System Reach + Durability。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Symphony](https://arxiv.org/html/2412.16434v1) | 2024-12-24 | 将无顺序保证的会话预告与正式入站分开，使状态恢复可提前跨实例排程；3 + 2 + 2 = 7。 | 深入完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#infrastructure-aware-multi-agent-orchestration-必须消费同一状态)。 |
| [HashEvict](https://arxiv.org/html/2412.16187v1) | 2024-12-24 | 把低相关性判定前移到 attention，用可计费的 LSH 近似决定实际驱逐；2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#eviction-还要选择何时提交而不只是选择删谁)。 |
| [MemServe v3](https://arxiv.org/html/2406.17565v3) | 2024-12-24 | 重要修订：从局部拟合的复用决策扩展至实例路由和跨实例搬运，再以算子模型估算 Prefill；不重复评分。 | 深入完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#全局-routing-需要延迟模型不是只广播-queue-length)。 |
| [Deliberation in Latent Space](https://arxiv.org/html/2412.17747v1) | 2024-12-24 | 冻结解码器，用输入相关 soft tokens 学到可选的追加条件，而非先生成离散解释；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：小规模条件增强对照，不证明独立推理过程或异步服务净收益。 |
| [Inference Scaling vs Reasoning](https://arxiv.org/html/2412.16260v1) | 2024-12-24 | 在同模型及任务的局部实验中，推理增强与搜索预算的单项收益未能合成；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：不作组合方法普遍无效的结论。 |
| [Attention Entropy and Parallel Context Encoding](https://arxiv.org/html/2412.16545v1) | 2024-12-24 | 把分段独立编码后的读出失配定位到 hidden scale／attention 分布，并对照补救；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：固定边界与选块设计的有限证据。 |
| [Revisiting In-Context Learning](https://arxiv.org/html/2412.16926v1) | 2024-12-24 | 在 many-shot 下把复杂选择与随机选择分开验证，前者并非稳定优势；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：不覆盖检索打分、prefix 命中和 serving 成本的联合验收。 |
| [StoryEval](https://arxiv.org/html/2412.16211v1) | 2024-12-24 | 展示外观／时间一致性指标与多事件完成可给出不同排序；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：局部评价盲点，不代替下游因果状态验证。 |
| [Power- and Fragmentation-aware Online Scheduling](https://arxiv.org/html/2412.17484v1) | 2024-12-24 | 在异构共享 GPU 放置中，把估算增量功率与后续任务切片碎片显式分成双目标；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：回放式模拟不作真实功耗或排队保证。 |
| [YuLan-Mini](https://arxiv.org/html/2412.17743v1) | 2024-12-24 | 公开约 2.4B 训练的分阶段数据配方，分别对比 MHA scale、残差尺度与 LR 缩放；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：单项目预训练证据，不归因所有收益。 |
| [ToST](https://arxiv.org/html/2412.17810v1) | 2024-12-24 | 用可前缀累加的统计量代替 token pair score，在成本减少时显示相近规模质量损失；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：未证明可从现成 softmax checkpoint 无损替换。 |
| [GME](https://arxiv.org/html/2412.16855v1) | 2024-12-24 | 用固定数量的混合训练样本验证单模态最佳与多模态覆盖不是同一选项；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：检索级效果，不代表联合问答证据闭环。 |
| [CaP](https://arxiv.org/html/2412.16871v1) | 2024-12-24 | 显式对照跨 CoT／程序表示的纠错过程与同表示续答，把偏好阶段和搜索分开；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：数学任务中的局部纠错。 |
| [Tree Search-based Orchestrated Agents](https://arxiv.org/html/2412.17061v1) | 2024-12-24 | 把下一模型选择与回答重用绑定为逐题搜索，而非固定多模型流水线；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：离线样本合成，不证明 Agent 运行可靠性。 |
| [SAE-Track](https://arxiv.org/html/2412.17626v1) | 2024-12-24 | 用相邻 checkpoint 继承稀疏字典，显式区分 feature 跟踪与静态可解释性；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：字典继承不认证普遍的特征身份。 |

## 4. 证据与知识整合

### [Symphony](https://arxiv.org/html/2412.16434v1)

v1 §3.1–3.4、Fig. 9–11 把 `advisory` 与实际推理请求分开：打字可提示会话可能恢复，不给到达时刻和顺序；上游 Agent 可提供粗略最早到达提示。顶层选拟承载节点，节点管理器迁移既有 KV；HBM 有限且到达次序未知时，优先为多个会话恢复较低层，后续层再和计算重叠。此处的重点是保留可迁移状态并改变恢复时序，不以提示代替真正到达、容量或 readiness。

v1 §4、Fig. 12–13、17：两节点、A100 与 100GbE 的 ShareGPT 对话负载中，阅读／打字与到达时间为模拟，vLLM 重算和 InferCept 黏节点是不同基线。所报横向 TPOT 对照并非同负载同尾延迟；Fig. 17 的两个原表值与正文给出的变化百分比也不相符，故不采用速度数值作为部署证据。短预告、错误预取、网络／HBM 拥塞或不同引擎基线时需重测。Ch56 已就跨层 hint、正式执行授权、实际 prefix 审核和无提示反应式回退给出明确边界，不新增书稿。

### [HashEvict](https://arxiv.org/html/2412.16187v1)

v1 §3、§4.1–4.6 与附录 E：把 Q、K 随机投影为短 sign codes，对当前 Q 与候选 K 的 Hamming 距离估计角度；它不是带范数的原 dot-product score，更不能测 V 对结果的贡献。预算满时会替换 KV 行，和在完整可恢复历史上选择读集不同。MultiNews 表 1 的低预算对照中，相对 L2 的质量/解码方向不同；GSM8K 表 2 的哈希结构占用需要计入，被测结构和 KV 又不是全进程显存。输入／输出长度随数据变化，未实测真实并发服务，不引用局部吞吐为 SLO 证据。§1 把持久 KV 本身写成二次存储，与每 token 每层储 K/V 的 shape 不符；固定其它维度，持久 KV 随历史长度线性，完整顺序生成累积的 attention 工作才可近二次。[Ch19](../../../../books/part-02-model/19-kv-cache.md#每层-cache-的-shape)已有这一纠正，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#eviction-不能只看-attention-mass)也已区分近似打分与实际不可逆删除。

### [MemServe v3](https://arxiv.org/html/2406.17565v3)

[v2 §5.3](https://arxiv.org/html/2406.17565v2#S5.SS3)已把缓存比例、位置和 batch 纳入局部重算决策；v3 §5.3.1–2、§8.4／Fig. 14 的新增内容，是全局先按**实例队列代价 + 该实例已缓存比例下的预测 Prefill**放置，再在已选实例上看额外远端 KV 的传输费用是否小于节省的 Prefill。把单一架构拟合拆成算子画像，让 TP 变化下的估算不必直接按倍数缩放；Fig. 14 的误差比较是局部模型预测证据，非跨 TP／PP 免校准保证。传输时间按最大带宽估算，没把竞用、接收端 readiness、队列估计误差和缓存失效自然消去。本窗不把旧的 MemPool、prefix tree 或分离机制算作新发布。Ch56 的[全局路由延迟模型](../../../../books/part-05-inference-system/56-inference-scheduling.md#全局-routing-需要延迟模型不是只广播-queue-length)已承载不同实例的预计负载／缓存收益及观测不等于承诺，另有真实缓存搬运、重算、拓扑和预算联合讨论。

### [Deliberation in Latent Space](https://arxiv.org/html/2412.17747v1)

v1 §2–3、Fig. 2、表 1、3–6：冻结 Gemma-2 2B 的原 K/V 作为另一可训练 coprocessor 的条件，让它一次前传生成输入相关 latent embeddings；再经原解码器转成 K/V，追加为后续注意力条件。梯度来自后继 token 的语言模型损失，只更改 coprocessor。相同训练数据与设置的 32 embedding 对照，GSM8K 8-shot 为原 Gemma 21.38%、固定 Pause Token 22.37%、动态 26.76%；裸模型和增加一轮计算并非等 FLOPs 对照。32 latent 对第 1／32 token 的相对 PPL 改善为 3.28%／0.88%；质量信号随距离减弱，初始化、训练 lookahead 和 latent 数均影响结果。独立执行只是架构可选性，未验证硬件／精度／并发／SLO、可解释性或和等成本 CoT 的端到端优劣；不是 eviction、压缩或 context turnover。

### [Inference Scaling vs Reasoning](https://arxiv.org/html/2412.16260v1)

v1 §III–V、表 I：Mistral-7B、GSM8K 的子集、单张 A100 80GB，分别测 base、内部 rationale、不同搜索宽度及具体组合。Base 10.16%，Quiet-STaR 32.03%，REBASE-3 10.94%，组合 9.38%；相应整次运行分别 52.47、554.66、8.47、143.66 秒。该比较没有配平训练、前向数、生成分支或 FLOPs，也未证明对组合进行了充分调优；只支持本实现的反例，不能从准确率差推断两方法本质相斥或唯一失效原因。

### [Attention Entropy and Parallel Context Encoding](https://arxiv.org/html/2412.16545v1)

v1 §2–4、Fig. 5–6、表 2：让 context 片段各自编码，但 query 读取其合并 K/V；交换 hidden state scale、用 shared sink 或对片段保留 top-K，部分缓解预训练时缺失的片段可见性导致的异常熵和掉点。Llama-3.1-8B、8K、并行度 64 的消融显示 recall、ICL、RAG 要求的 K／聚合维度不同；只替换来自全上下文的 oracle key 也不总胜过处理原并行状态，value 不能视为无关。熵是诊断量而非成功证明；原方法先得 attention 权重再对片段聚合，不以更低熵推断实现跳过完整 score 成本或恢复全量输出。

### [Revisiting In-Context Learning](https://arxiv.org/html/2412.16926v1)

v1 §2.2–2.3／表 1–2 与 §3：18 数据集、四类任务，在 Gemini 1.5 Pro、Flash 和 Llama 3.1 的各设置下逐倍增加 shot，直到数据或窗口上限。按原作者阈值，相关性／多样性在跨模型 54 个实例中仅 5／7 个显著优于随机；分类比翻译／摘要更常受益，增加示例到极长也非单调。§3 的生成辅助示例是另一个数据质量与费用干预，不能倒推随机和复杂策略等价。无针对实际流量的负载、检索、prefix 驻留与尾延迟对照；合理的是把简单随机保留为本地基线，不是放弃检索。

### [StoryEval](https://arxiv.org/html/2412.16211v1)

v1 §2.2–3.1、表 1–4：将叙事拆多事件，以 GPT-4o 独立判断的一致投票给每事件二值完成；11 个被测生成模型中该协议平均分最高 40.1%，没有达到 50%。时间一致性对照中 Open-Sora-Plan 1.3.0 的 VBench 分数 97.28%、StoryEval 9.4%；不同 metric 不能相互替代。人工子集每提示随机抽两个生成模型，样本不覆盖各模型所有相同提示；替换 LLaVA verifier 会系统性给更高分，排名相关不代表绝对校准。部分 VBench 比较还借了早版模型的分数，不是逐项校正的纯单因子实验。只说明在测试的短片和提示中需要把事件验收独立列出，不代表动作可干预、持久状态正确或公开排行榜的精确排名。

### [Power- and Fragmentation-aware Online Scheduling](https://arxiv.org/html/2412.17484v1)

v1 §IV–VI，Fig. 5、9–10：PWR 依据所放设备预估增量功率，FGD 依据候选剩余资源块能否适配历史请求分布；先分开度量，再组合打分。作者用 2023 Alibaba GPU trace 的 8,152 个基础任务分型与有放回抽样、异构设备功率模型模拟到饱和；不同混合权重在估算功率和 GRAR 上移动折衷。指定 GPU 型号的任务提高时，接近系统总容量前多种策略已出现放置失败。功率来自模型，不是生产电表；负载被重采样，两种 GPU 型号是按节点规格推定，未核实际训练吞吐、作业优先级、打分开销和排队 SLO。

### [YuLan-Mini](https://arxiv.org/html/2412.17743v1)

v1 §2.3、§3.1–3.2（表 3）、§4–5（表 4–5、Fig. 9）：2.42B，主语料约 1.08T，给出 warmup／稳定／anneal 的混合、稳定阶段观测与局部缩放对照。表 3 把 MHA 缩放、残差归一尺度、QKV 学习率联动列为不同选项；降学习率阶段同时有数据选择、较长文本和 RoPE 底数改变，4K→28K 不能单归因一项。原组织 repo 将权重与预训练资源发布标作 12-23，此处只收 12-24 原榜可核的论文证据，不把权重上线当作论文再发布。跨厂模型训练数据量比较非等 tokenization、质量和训练流程，不能作“用这些改动节省固定倍数”的因果结论。

### [ToST](https://arxiv.org/html/2412.17810v1)

v1 §3.1–3.3、§4.3、附录 B：从 rate-reduction 目标的变分形式 unroll 得到投影特征二阶统计而非成对 token 相似度；因果形式只汇聚当前位置前缀，减少长度维度的配对成本但改变算子。表 4 的 110M ToST vs 124M GPT2-Base，平均测试 cross-entropy 为 4.84 vs 4.26；大 ToST 655M 为 4.02 但不等参数。8K ToST-Base 报告相对耗时 0.46×、相对内存 0.24×，不表示等质量或同后端的服务 SLO，也不能替代原模型中的全注意力数值路径。

### [GME](https://arxiv.org/html/2412.16855v1)

v1 §4.1–4.2、§5.3、Fig. 3 与表 4–5：将纯文字、纯图像与图文融合放在同一 embedding 检索空间，但按不同 query／target 模态对配平训练。100k 单类分别与五类各 20k 的混合进行比较，单类训练在同类检索可能更好，混合则拓宽覆盖；同样 100k 的原 EVQA 与两种合成融合数据对照显示合成输入可作缺口来源，但不保证每项指标一致或 t-SNE 近邻即语义无偏。骨干用 Qwen2-VL；采用的指标是模型检索命中，不包含线上索引大小、负载、时延或生成答案正确率。

### [CaP](https://arxiv.org/html/2412.16871v1)

v1 §2–3、表 3：训练 CoT／PoT 跨表示 refinement；SFT 学到变换与继续答，偏好优化比较正确和错误的后续回应，另比较不同 rollout 和候选排序。同为自模型 CoT 1 次 + 程序解答 1 次，SFT 与 DPO 的作者中文数学测试平均准确率 87.8%／89.5%；无历史 CoT 的 SiAM-DPO 单次 PoT 为 88.7%，调用预算不同不能用此项单独归因跨表示。critic 仍是按单答、带／不带参考训练的模型，不拥有原问题正确性的硬保证；执行和搜索调用仍付费，不推断通用工具行动成功率。

### [Tree Search-based Orchestrated Agents](https://arxiv.org/html/2412.17061v1)

v1 §2–4、Fig. 2–5：树在模型与已有回答之间交替，比较固定多模型组织、单模型重复采样与逐题找模型／父回答。作者用奖励模型引导搜索与选择合成数据，使用模型规模组与 FLOPs 曲线；翻译实验的搜索奖励随算量上升，但另一 evaluator 的得分在较高预算反而下降，不能让搜索的内部奖励替代外部验收。模型组合、搜索线数与评估开销均是依赖，不支持真实长程工具系统的自治、可重入或并发收益。

### [SAE-Track](https://arxiv.org/html/2412.17626v1)

v1 §3–5 与附录 C.3：按时间顺序让当前 SAE 继承前一 checkpoint 字典，在残差流上分析激活例、解码器余弦相似度和 feature drift；正文 Pythia-410M-deduped 第 4 层，附录扩到 Pythia 160M／1.4B 的指定层。区别在于比较同一追踪坐标，而不是把随机独立训练的 SAE 索引当同一 feature。例证存在特征从噪声到分组和后续漂移；继承本身也会偏向稳定匹配，小范围同系列模型不证明字典唯一或干预后有同一因果角色。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- [智谱研究](https://www.zhipuai.cn/zh/research)和 [MiniMax](https://www.minimax.io/blog) 缺可夹住窗口的原始研究目录；仅在有带可核北京日期的具名作者正文或历史目录回放时重开。CogAgent-9B-20241220 的 [HF `publish` 提交](https://huggingface.co/api/models/zai-org/cogagent-9b-20241220/commits/main?limit=40)标 `2024-12-24T10:14:14Z`，后续权重／仓库有 12-25 更新，[作者正文](https://www.zhipuai.cn/zh/news/76)标 12-30。须有 12-24 目标版本已确实可公开访问的带日期发布或同期完整 artifact 访问记录；提交命名／模型版本名都不够。
- 腾讯混元整源及不可分材料与用户指定的 OpenReview 项按暂停处理；不检查也不寻找替代。AI for Science 阶段仍暂停。

窗外线索，不阻塞本窗：ArXiv 次日报告页可核 [HashEvict v2](https://arxiv.org/abs/2412.16187v2) 在 [12-25 Replacements](https://web.archive.org/web/20241225023302id_/https://arxiv.org/list/cs/new)，只在正确窗口判定是否有技术变化；[Qwen QVQ](https://qwenlm.github.io/blog/qvq-72b-preview/)的 RSS 日期对应 12-26 日报。

## 6. 复核

复核者：`root`（独立、非作者）。

结论：通过

核 14 首稿与 1 替换均在 12-24 原榜相应区；逐项看报告的准入、精确证据和处置。定点核 Symphony 的预告与入站权、HashEvict 的 KV 形状纠错、MemServe 新旧路由边界、DeepMind 著录与 arXiv 正文归属。对范围排除、无新评价的修订和同期机构夹段抽检，不将原榜宽页换作逐项全文。去掉条件不充分的速度数字，保留具体反侧和源位置；Ch56/45/19 已覆盖核心结论，没有虚称写入。V3、相对链接与空白检查通过；遗留项仍按 §5 隔离。
