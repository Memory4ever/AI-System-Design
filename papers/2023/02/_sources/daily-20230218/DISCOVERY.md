# 2023-02-18 Daily：来源恢复与首批拟入选

窗口：北京 2023-02-17，UTC `[2023-02-16T16:00:00Z, 2023-02-17T16:00:00Z)`；不使用 Catchup。本文是作者检查记录，非独立审核。

## arXiv 原件、补检和日期限制

- [CS/new 同窗 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230216160000&to=20230217155959&output=json&filter=statuscode%3A200)及 export、cs.CL/new、cs.LG/new 精确 CDX 实返空。尝试前后界和 [Availability](https://archive.org/wayback/available?url=arxiv.org%2Flist%2Fcs%2Fnew&timestamp=20230217120000)，最近捕获是 02-20 21:38:01Z；实际后邻页头 Mon 20 Feb，绝非本日替换榜。再查 02-18/19 的近邻，最接近完整 CS 仍是该快照，export 到 05-19，cs.CL 为 02-13，cs.LG 分别为 01-23 和 03-17，均未获得页头标明目标批次的回放。目录缺口保留，不据 CDX 空响应得零，DataCite 不代替 Cross/Replace。
- [DataCite 联合集](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-02-16T16%3A00%3A00Z+TO+2023-02-17T15%3A59%3A59.999Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)取三页 300/300/40，640 个唯一 DOI。先用分布式编译/张量并行、适配与语言目标、对齐损失、扩散先验与复合条件、视觉语言读出、RAG / Agent、评估稳健性主题及同义表达定位，后对有明确范围意义的对象取确版题摘。宽登记现行标题不代旧版身份，未将 640 项转为审阅队列。
- 以下每项 DOI 的实际 `client=arxiv.content`、`state=findable`。名义最早界按 [同期公告及发号规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)，收件在 02-15 14:00 至 02-16 14:00 EST，对应纽约周四 20:00，即 02-17 09:00 +08:00。各项 `registered` 给出最晚界，两端均属北京 02-17；不称登记即实际公告或全球首发。有具名早稿、撤回或重要修订另外核对。

| v1 / DOI 尾号 | 02-17 登记 UTC | 拟入选的具体增量 |
| --- | --- | --- |
| [2302.07912](https://arxiv.org/abs/2302.07912v1) | 01:48:49 | 未参与预训练的低资源语言，在少量域内适配前后和传统词对齐可交叉胜负；分别验真实词对齐与下游迁移。 |
| [2302.07920](https://arxiv.org/abs/2302.07920v1) | 01:49:01 | 有限负例下的聚类保留需要增强集合与受限函数类关系，不是仅优化 InfoNCE 就自动发现标签。 |
| [2302.07958](https://arxiv.org/abs/2302.07958v1) | 01:49:55 | 异质元任务额外一次为识别 task cluster 的探索，区别于用同一策略既学习回报又隐式假定同质任务。 |
| [2302.07979](https://arxiv.org/abs/2302.07979v1) | 01:50:25 | 概念修改在扩散 CLIP embedding prior、结构保持在图像解码器，承担不同对象身份和成本。后版不同事件不从这里重报。 |
| [2302.08055](https://arxiv.org/abs/2302.08055v1) | 01:52:16 | 将 CXL load/store 扩展到跨机架路由，须核转换和访问相对于本地内存/RDMA 的代价，不预判可用于真实 GPU KV。 |
| [2302.08063](https://arxiv.org/abs/2302.08063v1) | 01:52:27 | 同一视频定位接口接图像、文本和活动查询，却保任务特定的输出/对照，核联合训练负迁移。 |
| [2302.08081](https://arxiv.org/abs/2302.08081v1) | 01:52:53 | 通用摘要好不能保证问句限定范围；固定任务下比较人评/文本指标和错误类型，判断是否应按 query 另验。 |
| [2302.08113](https://arxiv.org/abs/2302.08113v1) | 01:53:40 | 原去噪器在每步预测重叠局部，聚合到统一全局状态，不在多幅已经生成的图上拼缝。 |
| [2302.08141](https://arxiv.org/abs/2302.08141v1) | 01:54:20 | 单设备 HLO 分层搜索 SPMD 和流水布局，按实际任务图预排每卡工作；搜索/规划时间与运行开销分账。 |
| [2302.08143](https://arxiv.org/abs/2302.08143v1) | 01:54:23 | 从源任务学习可适配的软提示初始化；对照显示分类和问答受益不同，不把共享初始化当所有任务的收益。 |
| [2302.08215](https://arxiv.org/abs/2302.08215v1) | 01:56:06 | 把目标分布定义与逼近的散度分开，保同一 target 比较覆盖/集中取舍，不把奖励与 KL 系数视作算法同义词。 |
| [2302.08268](https://arxiv.org/abs/2302.08268v1) | 01:57:24 | 给同一视觉条件增加外部 caption 检索，检查检索池可换性与错误 caption 对生成的影响。 |
| [2302.08357](https://arxiv.org/abs/2302.08357v1) | 01:59:34 | 冻结去噪器，选择轨迹一步调整语义而非重训；需要次序对照和编辑失真限制。 |
| [2302.08387](https://arxiv.org/abs/2302.08387v1) | 02:00:19 | 独立拆 sentence 向量宽、encoder 宽深、师生目标，不把检索计算降幅视为跨语言质量不损。 |
| [2302.08399](https://arxiv.org/abs/2302.08399v1) | 02:00:38 | 维持心理状态推断规则但改变谁能看见信息，用配对反例审计早期 LLM 的稳健性，不凭结果反推内部心理模块。 |
| [2302.08453](https://arxiv.org/abs/2302.08453v1) | 02:01:59 | 在冻结 T2I 模型的多层输入增加外部空间条件 adapter，限定多 adapter 组合与基础输出漂移。仅查 arXiv 具名论文，不访问用户暂停的 Hunyuan 来源。 |
| [2302.08469](https://arxiv.org/abs/2302.08469v1) | 02:02:22 | 把模拟存内计算的非理想纳入训练并做分层敏感度，成本在误差模型、校准以及需要保高精度的层。 |
| [2302.08500](https://arxiv.org/abs/2302.08500v1) | 02:03:07 | 治理、模型和应用三套审计分开；通过模型评估不等具体部署通过。先核 SSRN 同家族日期与作者支持，若只是治理建议不作更强声称。 |
| [2302.08510](https://arxiv.org/abs/2302.08510v1) | 02:03:21 | 优化 latent diffusion 对下游的多层特征损失/先验；核特征不是硬几何约束、是否仅是任务组合。 |

首批覆盖源与范围的负样本：`2302.08234` 当前 DOI 题名为 LLM 服务，但当窗 [v1](https://arxiv.org/abs/2302.08234v1)只有一般随机广义分配，已读完整题摘，无 LLM 执行对照或机制，不倒灌后题名。`2302.08251` v1 是 LLAMA C++ 内存抽象任意映射更新，不提供真实训练/Serving 执行收益或新增本项目接口；`2302.08374` 为 ViT 效率综述，题摘在列维度，未见可改变评价或执行设计的控制反证；`2302.08224` 有一般图优化求解器，但原任务 TSP/MIS，题摘不提供模型系统的部署或训练决定。`2302.08284` 只记范围外，不采用专门生物序列筛选。`2302.07944` v1 收件早至 02-07 20:42:28Z，名义下界 02-09 09:00 +08，登记上界 02-17 09:49:35 +08；跨度跨日，当前没有本窗直接公告，不先录该项。需有带日期的当时 arXiv 原榜、或作者同版公开原件（不是现行项目年表）才能重开。

## 主题补检与可变题录的确版边界

二次查漏改用实际分类题名看非字面同义项，例如 schedule language、microexponent、normalization-only、reranking、embedding transfer、elicitation。下列 10 条新增拟入均核 v1 页及 `arxiv.content/findable` 登记，最早界仍为北京时间 02-17 09:00；登记 UTC 在 01:49:25–02:03:17，同北京窗口。不以新题名认旧机制，近邻列作分层排除。

| 精确 v1 | 本次拟独立核准的增量 |
| --- | --- |
| [Norm-only 表达力](https://arxiv.org/abs/2302.07937v1) | 冻结随机模型并调归一化仿射参数能有条件表示较小模型，不推出 SGD 学会或 LayerNorm/Transformer 同定理。 |
| [Kohonen VQ](https://arxiv.org/abs/2302.07950v1) | 将单一最近 Token 的 EMA 更新换为格上邻近码的加权更新，核码本利用和误差的不同指标。 |
| [APT](https://arxiv.org/abs/2302.07994v1) | 冻结共享模型并以输入限制各源 prompt 信息流，比较部署时组合新数据源；不称隐私、可验证删除。 |
| [Shared Microexponents](https://arxiv.org/abs/2302.08007v1) | 粗组缩放配细组移位与硬件累加路径的共同设计，比较面积估算和模型质量，不倒填现代 MX 标准或实卡。 |
| [DocFlat](https://arxiv.org/abs/2302.08079v1) | 显式跨句批内注意力和软 gate 区分有用远语境与代价，不是普通大 batch 加速。 |
| [Latent-variable Distillation](https://arxiv.org/abs/2302.08086v1) | 区分教师的变分下界、学生的可精确边缘概率和潜码设计，不能以超过下界称超过教师未知真似然。 |
| [RepAdapter](https://arxiv.org/abs/2302.08106v1) | 训练阶段结构化线性适配，只有版本化的兼容部署路径可并入邻接线性层；不把任意非线性/动态 adapter 当可合并。 |
| [符号推理策略消融](https://arxiv.org/abs/2302.08148v1) | 小合成受控任务把输出分步粒度与推理路径策略分离，直接看超出训练范围的长度反例。 |
| [LEVER](https://arxiv.org/abs/2302.08468v1) | 将普通程序的实际执行输出输入候选排序器；执行成功和正确语义分开，不向越权执行或攻击用途扩展。 |
| [FOSI](https://arxiv.org/abs/2302.08484v1) | 只在少量极端曲率方向估二阶步，其他子空间保一阶更新，曲率收益与 Hessian-vector 扫描摊销分账。 |

- [Slapo v1](https://arxiv.org/abs/2302.08005v1) 的真实历史题名是 *Decoupled Model Schedule for Deep Learning Training*。[官方 PyPI 0.0.1 JSON](https://pypi.org/pypi/slapo/0.0.1/json)列的实际 wheel `2023-01-25T19:50:17.394936Z` 已公开。读该轮实际包内 `slapo/schedule.py` 与 `METADATA`：保模型层级的 progressive schedule，静态追踪/动态原语分层，sharding、pipeline 和 checkpoint 等关键接口已描述，不能当本窗首次公开。v1 §3.5 的约束检查与 §5 的可比证据如果确为新发布，需要独立判断是否值得作为补充事件而非重报机制；无本窗 PyPI release（下一版 0.0.2 在 02-20 20:36Z）。
- 其余有代表性的模型和通用评估线索：`07985` 当窗题摘的 TRPO 代理/连续 MDP 目标非项目的后训练机制时，仍要核其收敛保证是否会改变 RL 章节结论；`08084` 是普通两物体合成博弈的通信变化，不把玩具 symbol 当然等同 LLM Agent；`08155` 需真标签 top-k 可靠性条件，不能主张无真值筛教师；`08160` 的心智模型取舍限普通解释界、无需用于攻击；`08242` 只核基础视觉模型分解 per-example 奖励与任务级指标，任务应用不自动收；`08287` 的 meta-regressor 需要带真值的初始校准，不是真无标签性能测量；`08464` 与 `08507` 分别是任务绑定共指和条件多校准理论，需核与现有评估决定的增量；`08509` 的 3D 对象生成不自动成可操作世界模型。已读这些确版题摘，其中可能改变设计的有精确正文，待独立准入增量校准而不自动收或删。

## 机构来源

- OpenAI 当窗 [官方 RSS](https://openai.com/news/rss.xml)实际 1,492 项可读切片为 0。Anthropic Research 精确 CDX 空，近邻 03-09 不代表该日；具名 [Moral Self-Correction](https://www.anthropic.com/research/the-capacity-for-moral-self-correction-in-large-language-models) 02-15 排出。
- Google [旧 Blog Atom](https://blog.research.google/feeds/posts/default?published-min=2023-02-16T16%3A00%3A00Z&published-max=2023-02-17T16%3A00%3A00Z&max-results=50) `totalResults=0`。Pubs 当天精确 CDX 空，02-22 为窗外；旧 DeepMind Blog 与 Research 最近各在 02-16 14:53Z，早于窗起，不能代替当天目录。[FRMT 原博客](https://research.google/blog/frmt-a-benchmark-for-few-shot-region-aware-machine-translation/)的原 Atom 在 02-17 18:20Z，即北京 02-18；不在本窗。
- Meta Newsroom [官方窗口查询](https://about.fb.com/wp-json/wp/v2/posts?after=2023-02-16T16%3A00%3A00Z&before=2023-02-17T15%3A59%3A59Z&per_page=100&_fields=link,date_gmt,title)实返 `[]`。FAIR 目标精确 CDX 空；[最近原目录](https://web.archive.org/web/20230218085150/https://research.facebook.com/publications/)是 BJT 02-18，不代替 BJT 02-17 的研究目录。
- Seed 官方英语 `2023` papers 可见回填 11 条、最低标签 02-20；仅限这个接口数据，不当完整历史。Z.ai GLM-130B、ERNIE develop 本窗实际/API 均 403 限额，不改成空。通义千问/MiMo 确认具名路线明显晚于窗口，Kimi 公开项目现组织较晚；DeepSeek 和 MiniMax 只拿当前入口与晚期公开存档线索，保同期目录缺口。Hunyuan 用户暂停，未访问。
