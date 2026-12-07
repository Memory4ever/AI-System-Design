# W18 首批 arXiv 独立准入校准

复核者 `/root/weekly_org`，2026-12-02 09:40～09:43 北京时间。复核范围为 [首批 arXiv 缺段记录](ARXIV_DELTA.md)，仅覆盖首批查询、准入、代表性排除与下列 SwiftMoE 证据，不覆盖全部发现批次或整周验收。

## 范围与归属

从[原始证据](ARXIV_PRIMARY_01.json.gz)解包实际成功的四组 Advanced 请求和首屏返回。四组请求在 CS 含 cross-list 中限首提交日 04-24～04-28 及相关题名短语。3/3、20/20、1/1、67/67 是四组对应检索的第一页和末页。尤其 Infra 3 与多模态 1 的命中只证这些题名切片；窄短语会错过新命名和摘要命中。后续按约定实际做日期切片和主题补检。

逐项从 arXiv exact-v1 版本史复核 DataCite 两个 arxiv.content 响应中 17 个 DOI 的唯一 v1 Submitted。17/17 的 UTC 字段与 exact-v1 页相符。依[目标年份公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)复算美东截止与公告下界，再以等身份 arXiv findable registered 约束上界。11 条限于 04-29、5 条限于 04-30、Spark 跨 04-29～30。11 条含 10 个原拟入选项和一件排除综述。Meta Policy Optimization 的首提交 04-28 18:02:35Z 晚于 EDT 14:00 截止，故下界为北京时间 04-30 08:00。联合判断支持 arXiv 公告日，仍须追踪已知更早同源正文与重要版次。

## 本批贡献判断

逐篇打开 10 件原拟入选 exact-v1 官方页和两件代表性排除原页，回读完整摘要及版本史。

| exact-v1 | 结论 | 支持及待验范围 |
| --- | --- | --- |
| [UQLM](https://arxiv.org/abs/2504.19254v1) | 通过，挂版本核对 | 观察面不同的黑盒、白盒和 Judge 输出可以标准化和组合。统一值域不证校准或事实性。v2 于 04-30 提交，须另核公告和实际差额，TMLR 接收不能倒填 v1。 |
| [Mem0](https://arxiv.org/abs/2504.19413v1) | 通过 | 多会话记忆抽取、整理与动态检索，图分支引入关系表达，需核更新负担与对照的可比性。产品存在和论文公开分账。 |
| [Triton-distributed](https://arxiv.org/abs/2504.19442v1) | 通过 | Python 编译路径引入 OpenSHMEM 兼容原语表达计算和跨卡通信依赖，性能与开发工时须绑定对照。v2/v3 窗外。 |
| [Bullet](https://arxiv.org/abs/2504.19516v1) | 通过 | 同卡两阶段通过在线估计协调空间和时间配额，需核共享资源干扰与公平性。9 月后版改题，后版证据不回填。 |
| [FlashOverlap](https://arxiv.org/abs/2504.19519v1) | 通过 | tile 完成信号与连续排布约束可供 NCCL 消费的边界，后续须核拷贝成本及拓扑争用。作者 interference-free 为待限定主张。 |
| [FineQ](https://arxiv.org/abs/2504.19746v1) | 技术达门槛，首正文待恢复 | 聚类、异常值保护、对齐编码与专用 temporal coding 形成软硬件联合假设。04-29 只证本 v1 的 arXiv 公告，另有窗前同作信号。 |
| [NORA](https://arxiv.org/abs/2504.19854v1) | 通过待证的边界问题 | 小视觉语言底座和 FAST+ 动作表示提供任务完成/资源的可检验取舍。还改示范数据，整体对照无法拆出单因素作用。 |
| [semi-PD](https://arxiv.org/abs/2504.19867v1) | 通过 | SM 级分计算和统一内存避免重复权重及跨池缓存传递的部分成本，仍须对账统一状态管理及 HBM 干扰。和 Bullet 分别核各自主张。 |
| [SwiftMoE](https://arxiv.org/abs/2504.19925v1) | 通过 | 固定 optimizer state 分片与动态权重复用常规更新分发边界，改变需迁移的状态。SYMI 为 10 月后版。 |
| [TD-EVAL](https://arxiv.org/abs/2504.19982v1) | 通过 | 逐轮一致性/合规与整段 pairwise preference 分验中间失败和总体满意度，需核 evaluator 与人类一致性条件。7 月 v2 窗外。 |

两件排除分别覆盖二手综述和阶段范围。[Taming the Titans](https://arxiv.org/abs/2504.19720v1) 列举实例/集群/场景分类和方向，无独立机制或新对照信号，虽已定界仍应排除贡献。[Spark](https://arxiv.org/abs/2504.20090v1) 的检索生成与评审训练针对科学创意，且原摘要无要单独迁入通用 runtime 的机制；无须为了不变的处置追精确日。已记各后版信号，后版正文对照不在这批范围内。

FineQ 的 [DATE 2025 Programme](https://date25.date-conference.com/programme) TS10.9 列完全同题同七位作者和同机制摘要，报告环节为 04-01 11:40 CEST。官方 [953.pdf 原链接](https://date25.date-conference.com/proceedings-archive/2025/DATA/953.pdf) web cache miss，[Past Proceedings](https://past.date-conference.com/proceedings-archive/2025/DATA/953.pdf) 下载连接超时，[IEEE 版本](https://ieeexplore.ieee.org/document/10993129) 为正常入口上的浏览器验证提示，停止于该响应。[Crossref 原记录](https://api.crossref.org/works/10.23919/DATE64628.2025.10993129) HTTP 200，精确同题，published-print/published/issued 为 2025-03-31，活动 03-31～04-02，created 为 05-21T17:36:35Z，无 published-online。印刷角色和会议报告线索均早于本窗，需能区分正文公开与活动日期的正式 PDF 发布档案、同期带日作者稿或可核的会议下载记录。暂停 W18 的新贡献采用，只重开首正文及该版差额。

## SwiftMoE 定点证据与书稿核对

回读 [SwiftMoE exact-v1](https://arxiv.org/html/2504.19925v1) §§3.1–4.4、Fig. 4–5、§5.1/5.3 和 §6。每轮用当前 replica map 路由及归约，逻辑 expert 的已归约梯度按 shard identity 交给固定 optimizer 所有者，更新后按下一轮 placement 把权重分发给执行 slot。§4.3 每个 expert/destination shard 选择单一梯度源，§4.4 用 batched P2P 发新权重。逻辑 expert、轮次和映射版本须一致是执行约束推论。原文未独立验证原子版本切换、恢复或弹性成员变化。§3.3 等总通信量绑定固定总 slot 数与既有分发，拓扑局部性变化可提高通信时间。§5.3 的 popularity all-reduce、规划及元数据更新有实测开销。§5.1 是 16 张 A100 上 125M GPT 到达指定 loss 的受限作者对照，FlexMoE 是作者移植，TP=PP=1。

[TRAIN-ZERO Ch39 的复制域分片段](../../../../../books/part-04-training-system/39-zero.md#参数复制域决定哪些rank共享owner) 原例按稳定参数复制域选择 optimizer shard 组，[TRAIN-DISTRIBUTED-TRAINING Ch36](../../../../../books/part-04-training-system/36-distributed-training.md) 的动态 spill 保持 native authoritative weight 与 optimizer owner。SwiftMoE 支持在 Ch39 补充独立选择 optimizer shard 组和下一轮执行权重位置、当前梯度和下轮权重分别使用哪份映射的边界。

## W18 正文定点独立复核

复核者 `/root/weekly_org`，2026-12-02 09:42～09:46 北京时间。以下逐项比较报告正文、精确原件和所列 owner 段落，分别评价依据和局部采用权限。未复核整周的全部候选、来源和排除项。

- [Meta Private Processing](https://engineering.fb.com/2025/04/29/security/whatsapp-private-processing-ai-tools/) 的 04-29 工程预览将合法请求认证、第三方 relay 下的 OHTTP 身份暴露、客户端验证 CVM/TEE 量测与第三方账本、临时密钥明文边界和会话数据保留拆开。文中 non-targetability、fail-closed 与可验证透明属于有威胁假设的设计目标。未独立观察 CVM 二进制、日志、第三方安全约束或已上线行为。Ch72 §Hardware Attestation 与 §从资产与信任边界开始已有受信组件和威胁/量测局限；本项可按公开架构预览保留。
- [Meta LlamaFirewall](https://ai.meta.com/research/publications/llamafirewall-an-open-source-guardrail-system-for-building-secure-ai-agents/) 的 04-29 作者摘要、[工具发布](https://ai.meta.com/blog/ai-defenders-program-llama-protection-tools/)支持输入分类、实验性轨迹审计与代码静态检查三种职责。其中 CodeShield 是纳入编排的既有模块。按本次发布的有限防御角色标准审阅通过，Ch72 §Pre-execution Guardrail 与 §Always-on Guardrail 已覆盖 sensor 只提告警、独立授权与误报漏报。当前作者页 PDF 原链接 web cache miss，常规 HTTP 200 取得 1,221,866 字节，SHA256 e263c86a55102840f0056eac7f942f74e68923cdbd204fcb4220d4e673f1cbd6。其 PDF CreationDate/ModDate 均为 2025-05-05T22:14:30Z，文件不得作为 04-29 当期正文或当时评测的字节证据。保留评测限制至取得同期作者 PDF 或等价原件；不据本次架构说明宣称通用攻防结果。
- [Llama Guard 4](https://huggingface.co/meta-llama/Llama-Guard-4-12B) 的 04-29 [发布合作方原文](https://huggingface.co/blog/llama-guard-4) §Model Details 当时已说明移除 Scout 十六 routed experts 及 router，保留共享专家初始化 dense，无额外 pretraining。当前模型卡补足 hazard policy、分类器对照等限定；多语 recall 有反退，多图 baseline 只能消费末图，模型特性和输入协议一起变化，不能归因于剪枝。未取得仓库门控历史；当期发布文足以支持发布和设计，不证明当期字节与后续 model card 完全一致。Ch72 有多模态输入/输出审查与外部授权，保留本版权重复用验证实例。
- [The Leaderboard Illusion](https://arxiv.org/html/2504.20879v1) §§3–5/7 核对选择性披露、采样份额、匿名识别、缺原始全量票和 §5.1 的两阶段四模型仿真。退榜与任务分布漂移的交互可改变同一 Bradley–Terry 估计相对排序。 [Arena 原回应](https://arena.ai/blog/our-response)为 05-09、页面注明 06-13 更新的后到反侧，确实争论置信区间、数据覆盖和评测代理，并提出新增新鲜投票稀释选择偏差；它不抹去条件性机制。Ch66 §Anchor 已要求固定 pool/graph 与不确定性。若入书，只补预筛选预算、新旧样本分账、在漂移时持续退榜导致的覆盖差，不授具体平台因果指控或绝对估计。
- [UniversalRAG](https://arxiv.org/html/2504.20734v1) §2 路由在不检索、文本 paragraph/document、图像、视频 clip/full 之间选择，专用 encoder/索引搭配。§4.2/Table 2 的 DistilBERT/T5 在域外分类下降；训练外的 GPT-4o router 在指定域外任务本次更稳，ensemble 的域外任务均值并非超过最佳单分支。附录标签按数据集任务指定，故分类准确率和生成质量应分别验。Ch76 的外置 controller 与多模态 evidence 合同能承载既有取舍，本文作为闭集选择、OOD 再校准的有限例证。
- [Meta Policy Optimization](https://arxiv.org/html/2504.20157v1) §2.2 refinement 是观察分区逐轮细化的假设，§2.3 提示词增标准、改分段和合并规则的程序未证明保持旧分区。§3 的 Qwen2-1.5B 与 32B/72B RM/MRM 组合，Fig.4/Table 1 的训练分值与固定评估口径、各组合排序须分开，不能从 score 尺度变化签发策略改善。Ch31 §评价 prompt 作为奖励资产及 §版本化 Reward DAG 已有独立量尺和 promotion 边界，无需书稿重复写入。
- [Softpick](https://arxiv.org/html/2504.20966v1) §§3.1–3.3、§4、§6 与 §7.7/Table 4 支持精确阈值、非正分子、负分进入分母、移位可改变读取资格。整行严格负时输出和局部 Jacobian 为零，混合行的负分可经其他正输出的分母产生梯度；fully masked 行分开。两套同训练预算的约 340M 作者模型不证规模或生产性能，长 passkey 无稳定受益。Ch14 §归一化增补仅采用该原理和反例，检查已写入段落和前后顺序，既有第 94 行附近 MXFP8/mask 变更单独可见。
- [VideoHallu](https://huggingface.co/datasets/IntelligenceLab/VideoHallu/tree/e41764e8681f58d95a6bcb98f70cb5be45e3c0df) 的[作者日志](https://wuxiyang1996.github.io/)明确 05-02 benchmark 发布。独立读取 HF commits/main API 与本库 [原件](VIDEOHALLU_DATASET_COMMITS.json) 内容相同，最早 init 为 `00:49Z`，本冻结上传为 `00:54:32Z`。公开精确树递归返回 862 个 MP4 和 `data.csv` 条目。CSV 精确内容请求超时，本次未按字段验标签，不能将后到[论文 v1 §§3.4/4](https://arxiv.org/html/2505.01481v1) 的合成问答分母、训练规则等悉数倒填进该快照。保留资料发布身份及后来设计解释，按 Ch66 的多模态 grounding 证据边界，不采用训练效果。

## 工程首批准入及书稿写后

独立读取 [vLLM v0.8.5](https://github.com/vllm-project/vllm/releases/tag/v0.8.5)、[#15960](https://github.com/vllm-project/vllm/pull/15960) 和 [post1](https://github.com/vllm-project/vllm/releases/tag/v0.8.5.post1) 两具名修正。版本分别为北京时间 04-29、05-03，connector 调度侧识别 token/block 加载与 worker 层执行及外部 orchestrator 分工来自窗前原 PR，报告只采用本窗发布事件。FA3 AOT 的 sliding-window 回归和 `_cached_reqs_data` 泄漏是不同受影响域，均不以局部修复认证全后端。

[Ray 2.45.0](https://github.com/ray-project/ray/releases/tag/ray-2.45.0) 发布字段为 2025-04-29T21:21:07Z（北京时间 04-30）。[#51122](https://github.com/ray-project/ray/pull/51122) 的机制经 [exact tag autoscaler](https://raw.githubusercontent.com/ray-project/ray/ray-2.45.0/python/ray/autoscaler/_private/autoscaler.py) 和 [exact tag 两 worker CPU 回归](https://raw.githubusercontent.com/ray-project/ray/ray-2.45.0/python/ray/tests/test_autoscaler.py) 中 `_get_nodes_needed_for_request_resources`、`testDontScaleDownIdleTimeOutForPlacementGroups` 对照。确有 pending PG 转普通资源及 strict-spread 列表，再根据静态资源预计哪些 idle 节点不应释放。回归只证暂缓回收，不证 gang 已启动。已核 [Ch63 §Gang, Queue 与 Fairness](../../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#gangqueue-与-fairness) 新段限制在保留集合、停止缩容与调度验收的分责、GPU/公平性外推。原 [#52202](https://github.com/ray-project/ray/pull/52202) 的 CREATED 重排与 in-flight prepare/commit 交错属于报告上下文，不写成 Ch63 的普遍恢复保证。

[Ch39 SwiftMoE](../../../../../books/part-04-training-system/39-zero.md#参数复制域决定哪些rank共享owner) 的实际新段写后通过。旧副本映射承载梯度，新映射接收更新权重，路由齐备和 backward 映射一致性的两个失效例已拆开；前后保留原复制域说明和 HSDP 段。书稿未授断点恢复、通用迁移和净加速。

[Ch66 Anchor 段](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#anchor-先固定比较坐标再验证目标人口上的效度) 的写后核对通过。Git 索引对象仍为 `bb7182b5e83dcb002377ca47dc4de6175721fa2c`。本次 source-family 段紧随既有固定 anchors，和三处其他工作树改动分别成块。[Leaderboard exact-v1](https://arxiv.org/html/2504.20879v1) §5.1 支持退榜时点与任务分布对四模型两阶段模拟排序的共同影响，§3.2 与附录 C 支持报告 best-of 选择预算并独立刷新比较。活跃区间、匹配人口和配对重评是本书明确提出的评估措施。该段未认证真实平台的匿名身份、采样份额或排序偏差大小。

## 第二批时间校准与定点原件校准

独立从 [第二批原件](ARXIV_PRIMARY_02.json.gz) 对 26 个 DataCite Registered 时间与 exact-v1 UTC 提交时刻逐一提取并重算北京公告包络，全部与 [作者批次](ARXIV_DELTA.md) 一致，10 个界于 04-28，14 个界于 04-29，PARD 与 BadMoE 各有相邻两天的包络，其非采用决定不靠单日收敛。另读 [检索原件](ARXIV_DISCOVERY_02.json.gz) 确认月列表页码和归档日列表来自原入口；月列表补证首版指针，不能当同日所有语义候选的独立分母。以下是六件内容复核。

| exact-v1 | 复核依据与限制 |
| --- | --- |
| [EcoServe](https://arxiv.org/html/2504.18154v1) | §§3.2–3.5、4.1 支持同实例共用权重与 KV 的长分时、多个实例滚动激活、阶段与内存持续上报。§3.4 预估累计 prefill，使用当前 decode 的平均 saved TPOT，仍需逐请求及尾部验证；§3.3 所报 TTFT 计入切换等待。§3.5 只转 actor handle 的控制归属，已有 worker 继续运行。Ch55 的共驻、分时与分离已有择型，跨实例轮转若采用应由 Ch56 审配置、实际首 token 和 decode 尾部，避免两章重复展开。 |
| [Streaming, Fast and Slow](https://arxiv.org/html/2504.17999v1) | §§3.2、4.2、5–6 支持交付速率与后端让时分开。§3.2 初始招募 100 人，保留 79 对，排除项包含对较复杂文本偏好更快的回答，比较受选择条件约束。§5 独立招募 200 名英语母语参与者，以 10 个生成短文及每篇 80–100 个合格观测验证估计分数和舒适速率的相关性；WPS 是计算预算代理。已有段落先生成再获估分，减速交付本身不能归还已消耗资源。Ch56 reasoning/answer 节奏段已有基本职责划分。 |
| [The Big Send-off / PCCL](https://arxiv.org/html/2504.18658v1) | §§4.1–4.3、5.1–5.2 支持同索引 GPU 分组、按近端 NIC 平行节点间通信、节点间 all-gather 后节点内聚合并本地转置。ReduceScatter 先节点内再节点间，原文这句没有说明逆序转置。Frontier 与 Perlmutter 支持特定 Cray-MPICH 和供应商库组合、消息 16MB–1GB 的测试。7B/13B GPT ZeRO-3 固定全局批量的 batch time 支持强扩展，未走完整训练收敛。Ch36 已拥有分层路由。 |
| [Adaptra](https://arxiv.org/html/2504.19232v1) | §§5、7.1–7.5 支持暂存和 CPU 委派解除 GPU 通信头阻塞、另改 warm-up schedule 给依赖留余量。作者的 128 H800/400Gbps IB 压测包括一次 RNIC 故障，委派依赖仍能使用的 host 侧通路。60B 无失速条件全 CPU 委派仍报告额外 17% iteration time。Ch38 的运行时失速调度与 Ch36 的通信进度分责可分别承载，保留内存和可用路径条件。 |
| [Learning to Drive from a World Model](https://arxiv.org/html/2504.19077v1) | §§3–5 确认几何重投影较远姿态失真以及 artifact 可泄露无意的捷径，训练在部分历史 latent 注噪减缓自产误差，future clip 保持干净且是离线模拟条件。帧级 causal mask 服务 KV reuse，未来帧前置令它不能成为物理因果证明。有限实地段由所训练策略控制横向且经典 ACC 负责纵向，Ch25 的 imagined rollout 和外部物理验收分责合适。 |
| [GVPO](https://arxiv.org/html/2504.19599v1) | §§3.2–3.5 的理想总体最优要求覆盖 reference 的响应支持，归一化消去 prompt 内常量，不能推出参数空间无局部极值或有限训练收敛。Theorem 3.3 的 `1/(k−1)` 样本方差论证依赖组内独立同分布、有限二阶矩及 `k>1`，对目标估计无偏不同于模型正确性。v1 无实验。Ch31 已有 KL 约束和经验结果的边界，报告保理论特例。 |

## 主作者四件论文独立复核

以下日期取第二批已交叉核定的 exact-v1 北京公告。原件和现有章节支持四个有条件的正文及 Books 处置，细节修正已交主作者落实。

- [MINDcraft / MineCollab](https://arxiv.org/html/2504.17950v1)，04-28。§§3–5 分状态可见、消息和工具。Fig. 3(c,d) 是移除直接计划可见性的对照，Table 4 的 full-plan `n=14` 和 partial-plan `n=11` 为不同 crafting 子集，部分模型方向相反，两份证据各自绑定条件。建设 edit-distance 及烹饪、合成成功率的分开记录有依据。Ch82 的规划与协作状态可见性可承载，无需采用 Minecraft 数字。
- [Random-Set LLM](https://arxiv.org/html/2504.18085v1)，04-28。§§4.2、4.4 输出全套单点 `T` 加预算 focal sets `K`，选中 token 的宽度是满足 belief function 的概率上下限差。Fig. 5(d,e) 的普通和 pignistic entropy 在 OBQA 无明显分离，Fig. 5(f) 的宽度分离限作者的 RS-Llama2 对照，均未校准成事实正确率。§5.3 实际替换 CoQA 的问题及 OBQA 的选项，用随机配对伪造冲突条件，竞争 UQ 对照缺失。仅报告。
- [Comparative UQ](https://arxiv.org/html/2504.18346v1)，04-28。§V Table V 比较 Qwen2.5-7B-Instruct 的 few-shot 与 CoT few-shot，TriviaQA AUROC 0.547→0.631 同时 ECE 0.310→0.413，TruthfulQA 一侧 ECE 0.187→0.180。BLEU 有输出长度敏感性，作者另从训练及测试排除部分 API 按政策报错题。综述部分之外存在具名自有对照，Ch66 已有排序和校准分责。
- [BrowseComp-ZH](https://arxiv.org/html/2504.19314v1)，04-29。§§3.1–3.3 的 Baidu、Bing、Google 预检、人工 10 分钟纯搜索闸门和 AI 提备选／人审唯一性成立；§4.2 的正则抽取加 GPT-4o 与 GUI 人工提取判分是不同管线。精确 v1 未把公众号作为已核来源，采用具名索引与中文环境访问边界。[v2](https://arxiv.org/abs/2504.19314v2) 的 05-01 是修订提交日，尚无本窗口的独立公告证明。Ch66 的评估分布与证据身份适用。
