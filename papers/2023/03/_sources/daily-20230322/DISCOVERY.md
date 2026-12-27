# 2023-03-22 Daily：来源核查与首批准入停点

作者：主线程；本日日报窗口是北京时间 2023-03-21，UTC `[2023-03-20T16:00:00Z, 2023-03-21T16:00:00Z)`。原件暂存 `/tmp/asd-march22-writer`。不用 Catchup，不把 arXiv 提交日写成公告日。

## 公告及有界筛选

- [UTC 03-21 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230321&to=20230321&output=json&filter=statuscode:200)实有多次捕获。实际[01:10:40Z 原件](https://web.archive.org/web/20230321011040id_/https://arxiv.org/list/cs/new)已独立重取，SHA-256 `10107efe9d997d8af532086a9c78a404d337f4aef83ad48766a9fc14e0b2f4b3`，与交接的三份同字节。首部为 `announced Tue, 21 Mar 23`、New 1–522、Cross 523–592、Replace 593–952；同实际日有 952 个不同 ID，展示完整页，抓取不是首公开时钟。前一榜实际另标上一公告，不借用。
- 只查本项目语言/多模态训练、评估/检索、架构、推理资源、Agent 与范围内生成机制，利用原榜标题、交叉主题/修订身份和相关完整题摘。首批按下表，不把 952 转逐项证据任务。对确版使用 arXiv 原始命名，当前合并版不进入证据。
- [DataCite 有界日期窗](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-03-20T16%3A00%3A00Z+TO+2023-03-21T15%3A59%3A59.999Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1&fields%5Bdois%5D=doi%2Cregistered%2Cstate%2Ctitles%2Csubjects&sort=registered)实取 300/300/300/259，合并按 DOI 去重仍为 1,159；第四页无下一页。先前 100 和 450 的局部响应不参与总数。主题关键词补到 #103 的模型能力对照和 #151 AdaLoRA 的同稿日期线索，见下。登记不是公开事件，也不用于确定 Replace。

| 本窗确版 | 拟核的项目增量及边界 |
| --- | --- |
| New #78 [PLM for KGQA](https://arxiv.org/abs/2303.10368v1) | 窄：任务固定后放大图规模，分别核实体检索、流水线和问答质量；如果扩数据只是换已有榜单，不入。 |
| New #110 [DeAR](https://arxiv.org/abs/2303.10431v1) | 只核防御性公平性聚合与任务质量、参照人口，使用加性残差并另建立含场景的测量；不取人像等原素材。 |
| New #129 [CoMAC](https://arxiv.org/abs/2303.10457v1) | 两段可靠模态读出与跨时段保留历史统计分开；只核一般多模态适配的训练/评估机制及聚合，不研究实体导航。 |
| New #132 [SPDF](https://arxiv.org/abs/2303.10464v1) | 预训练稀疏、微调恢复稠密，与部署权重裁剪不是同一机制；核相同 token、算力估计与实测吞吐、不同稀疏度工作点。 |
| New #179 [CLIP4MC](https://arxiv.org/abs/2303.10571v1) | 只用普通 Minecraft 模拟的静态物体和动作时间段拆分，核语言视觉相似度作为训练奖励是否代真目标；不获取视频或真实行动实现。 |
| New #250 [Cheap Talk](https://arxiv.org/abs/2303.10733v1) | 发现通信通道和已知通道使用是两个训练条件；核普通协作模拟、发现信号/时间开销，不用于真实自主网络或攻击。 |
| New #256 [MAST](https://arxiv.org/abs/2303.10757v1) | 池化时频轴与 FLOPs/质量分账，核缺超过 20% 源音频的统计条件和同预算对照；只读原表，不获取音频或视频。 |
| New #262 [Multimodal Reward](https://arxiv.org/abs/2303.10766v1) | 检查场景关系输入和多模态奖励是否确有独立控制，而不是换社区任务名；不把描述偏好当图像事实。 |
| New #295 [PanGu-Sigma](https://arxiv.org/abs/2303.10845v1) | 继承稠密参数、固定稀疏专家责任、冷热存储分工是不同层，核 Ascend、MindSpore 计量及激活/总参数，不能由厂家倍率推任意 GPU。 |
| New #301 [RAFFLE](https://arxiv.org/abs/2303.10859v1) | 仅非密码、普通 low-rank MDP 内讨论先探索后定 reward、估计转移模型与策略保证的不同消费者；限制在实际 rank/离散动作和样本量条件。 |
| New #318 [MigBERT](https://arxiv.org/abs/2303.10893v1) | 字、词表示及各自 loss 分开，区别整词 mask 与实际模型字词输入；复核中日任务差异、词器 schema 与预算。 |
| New #394 [Diffusion h-space](https://arxiv.org/abs/2303.11073v1) | 与 02-28 相关但并非同家族，核全局经验主方向和单图 Jacobian 方向的识别差别和主要反例；只消费普通机制，不取图像/人物特征。 |
| New #400 [Knowledge Base Completion](https://arxiv.org/abs/2303.11082v1) | 随机采已知事实验证与人工问未知事实的分母分离；可作为热实体过度代表的评估反证，不把预测做知识库事实或采个人数据。 |
| New #485 [MeBT](https://arxiv.org/abs/2303.11251v1) | 固定 latent 支持缩短观测与生成窗口的比较，明确 O(N) 依赖 latent 数不随输入增长；核论文中等长度和全流程生成成本，不用影音样本。 |
| New #507 [Localized Shape Variation](https://arxiv.org/abs/2303.11306v1) | 去噪阶段切换条件与专门空间保持是两个可测控制，限普通形状语义，未经证据不推任意风格或三维真值，不取图片。 |
| New #512 [Context-faithful Prompting](https://arxiv.org/abs/2303.11315v1) | 证据与参数记忆冲突、证据不足时拒答彼此不同；核合成冲突/普通 QA 的任务控制，不用对上下文更忠实证明事实可靠。 |

原榜分层暂排：#200 是专用孟加拉语 T5 GEC 后处理，题摘未使方法替换成为通用机制；#283 ViPT 暂作具体冻结 backbone 适配，不纳入个体或实体跟踪；Cross #532 的临床合成以领域边界停止，未开确版正文。上述无保证其他广榜条目均可排。

## 源端有限实物和事件

- OpenAI 1,492 条 RSS 严格裁窗无条，不能代历史 Research 全目录。[Anthropic 03-20 18:27:50Z Research](https://web.archive.org/web/20230320182750id_/https://www.anthropic.com/research)为本窗 gzip 可读首页，非可判整日发表的题录；需要有原始日期的条目或分页。
- [Google Atom 严格 UTC 窗](https://blog.research.google/feeds/posts/default?published-min=2023-03-20T16%3A00%3A00Z&published-max=2023-03-21T16%3A00%3A00Z&max-results=50)实际空；[Research Pubs 壳](https://web.archive.org/web/20230321082017id_/https://research.google/pubs/)虽在窗内，其命名 JSON 实际跳到 03-22 06:28:50Z，15,090 行中 128 行只有 2023 年粒度，不能替当前日期。DeepMind 最近为 03-27，非本窗。[Bard 首次试用开放](https://blog.google/innovation-and-ai/products/try-bard/)现有第一方元数据 `datePublished=2023-03-21T14:00:00Z`，是本窗；初筛认为可报告接入/反馈闸口，但文中只有开放地区、交互控制、生成示例，未公布能改变系统设计判断的质量评估或新技术机制。请复核是否仅来源事件，不计论文。
- Meta Newsroom 原请求返回一项 WhatsApp 组功能，`date_gmt=2023-03-21T16:00:28` 已越右端，且明确不合技术范围；FAIR 同期精确回放索引空，仍需日期目录。
- [Bing Image Creator](https://blogs.microsoft.com/blog/2023/03/21/create-images-with-your-words-bing-image-creator-comes-to-the-new-bing/)原声明 13:00:12Z、明确把现成图像生成接入对话。首批准入只建议保应用发布线索，未见对照或系统接口的新证据，不能算模型训练机制。只有相关原文，不取媒体。
- [NVIDIA 四平台发布正文](https://investor.nvidia.com/news/press-release-details/2023/NVIDIA-Launches-Inference-Platforms-for-Large-Language-Models-and-Generative-AI-Workloads/default.aspx)与[NVIDIA 发行原稿](https://www.globenewswire.com/news-release/2023/03/21/2631624/0/en/NVIDIA-Launches-Inference-Platforms-for-Large-Language-Models-and-Generative-AI-Workloads.html)同稿，后者刊发标 11:52 EDT = 15:52Z（北京时间 23:52），本窗成立。拟只收面向不同流量的硬件档、TensorRT/Triton 和试用/交付分工，不收缺 workload 的 12× 等端到端说法；不扫 NVIDIA 全站。[AWS 合作](https://press.aboutamazon.com/2023/3/aws-and-nvidia-collaborate-on-next-generation-infrastructure-for-training-large-machine-learning-models-and-building-generative-ai-applications)官方文同一当地自然日，不具足够可核窗口时钟便不得进候选；且宣布容量并非已交付或实测性能，待定点。
- Seed 现公开的 2023 四类索引各 0/false，仍只是可见回填。Z.ai ChatGLM 与 ERNIE 官方仓严格窗为 403，绝不以 API 限额作为无命中；Qwen、Moonshot、MiMo 的具名计划未至本窗；DeepSeek、MiniMax 缺同期具名日期题录。用户暂停的 Hunyuan 未查。

后续确认 AWS 同稿 [BusinessWire 分发件](https://www.businesswire.com/news/home/20230321005750/en/)返回 403；标时的[同稿转载](https://www.nasdaq.com/press-release/aws-and-nvidia-collaborate-on-next-generation-infrastructure-for-training-large)明列 12:14 EDT，已在北京时间 03-22，不能用作本窗证据。AWS 和 NVIDIA [发行人正文](https://nvidianews.nvidia.com/news/aws-and-nvidia-collaborate-on-next-generation-infrastructure-for-training-large-machine-learning-models-and-building-generative-ai-applications)只有当地日期，未核得更早的同稿发行时间；不为此启动别的日报。所宣布的容量也不作为实测或本窗交付。

## 定点更版与登记补检

| 原榜 | 父版 → 本窗确版的实读差额 |
| --- | --- |
| #670 [Distrust](https://arxiv.org/html/2204.07682v4) | v3 Appendix A 的超参选择移动不算增量；独立核发现 v4 确新增 Real-sim 和 Gisette 的分箱 FPR，限该受测相关性。 |
| #692 [Merak](https://arxiv.org/html/2206.04959v3#S4.T2) | v2 §5.2 已写缓存子图序列；v3 §IV-B/Table II 才把 checkpoint 重启或配置搜索的准备工作单独量化。只候选新增三行模型规模与有无缓存时间，非新增训练并行机制、未提升训练墙时主张。旧阶段内存表主体不变；下一个 v4 不能拿来补本窗。 |
| #725 [EcoFormer](https://arxiv.org/html/2209.09004v3)、#738 [Plug-and-Play VQA](https://arxiv.org/html/2210.08773v3)、#740 [Imagic](https://arxiv.org/html/2210.09276v3) | v3 EcoFormer 删除 v2 的 attention-only 估算/吞吐附表，不用 v3 支撑旧读数，也不凭删除推撤回。VQA v3 正文、结果表近似，但 Eq. 2 的 MathML 确把非正梯度改为非负，属于影响 selector 的口径纠错。Imagic v2/v3 §4.2/4.3、Fig. 6/8 的比较方法、种子选择和旧人评已存在，版差不足重报。只用文本及表，不提取图像。 |
| #784 [Style Transfer](https://arxiv.org/html/2211.13203v3)、#897 [Grounding DINO](https://arxiv.org/html/2303.05499v4) | Style v2 已在 03-11 核过，v3 重写结论，不再计转移。Grounding v3/v4 编辑模式追加说明，受测操作和基准原表已在直接父版，不跨 v1 误判。 |
| #785 [LVDM](https://arxiv.org/pdf/2211.13221v2#page=8) | v1 已有长视频分层 latent、条件扰动和普通无条件对照；v2 §5 新增 Stable Diffusion 空间初始化及恒等时序块以支持文本，但该扩展只给定性示例、不同训练规模，没有受控的新量化比较；拟仅保线索。 |
| #807 [Query-as-context](https://arxiv.org/pdf/2212.09598v2#page=6) | v1 已完成 query 预训练和数量控制；v2 新增 BEIR 域外切片（Table 2）、迭代训练速度和驻留内存（Table 3）、混合监督（Table 5）。可以审阅受控的新反侧；检索器训练速度不代表在线延迟，先生成训练 query 的成本仍在。 |
| #852 [T2I-Adapter](https://arxiv.org/pdf/2302.08453v2#page=8) | 02-18 已登记 v1，不能重报冻结主干和可组合控制。v2 新 COCO Table 1 和 Table 2 的注入位置/尺度组，可核性能反侧；不因添加定性适配示例增加候选。 |
| #904 [AdaDFQ](https://arxiv.org/html/2303.06869v3#S3.T3) | v2→v3 Table 3 五行组件结果改了，全组件 38.10/70.29 及主体同规工作点不变；原件未披露足以建立同配方可归因新实验的版差，不能把更正的桥接值当新机制，保更正提醒。无训练数据的普通量化质量不等隐私保证。 |
| #933 [Conversational Search](https://arxiv.org/pdf/2303.09258v2) | v1/v2 的同一方法、局部参与人群及十个编号表仍在，表内读数未变；v2 增会议/DOI，另有更早发表线索，不作新评价。 |

登记主题补查：New #103 [GPT-3/3.5 对照](https://arxiv.org/abs/2303.10420v1)有确版 PDF，限制在有固定输入配置的普通 NLU；确版 §3.2 的部分模型各取 100 或 1000 项，其他使用完整数据，不能从版本差归因 RLHF。#151 [AdaLoRA arXiv v1](https://arxiv.org/abs/2303.10512v1)不得当首发：实际 [OpenReview 01-28 原页](https://web.archive.org/web/20230128050104id_/https://openreview.net/forum?id=lq62uWRJjiY)显示匿名 MARVEL、PDF 链接及 `readers=["everyone"]`；题名与重要度分配、SVD 式参数化和剪低重要奇异值已公开；[实际 03-14 原页](https://web.archive.org/web/20230314215230id_/http://openreview.net/forum?id=lq62uWRJjiY)仍同论坛 ID，已具名用 AdaLoRA 标题正文并链接作者实现。用该技术内容而非仅 CDX 日期、现代挑战页或仓库时戳判重复；找不到具名的本窗新技术差额前不进候选、不改旧日报。

机构取不到的本窗材料不进入候选或 Books，不把暂停、邻窗或空页变成完整无漏证明。
