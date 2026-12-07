# 2025-02-26 发现记录

- 独立窗口只有北京时间 `2025-02-25`，即 UTC `[2025-02-24T16:00:00Z, 2025-02-25T16:00:00Z)`。本次收集和复查执行于 2026-12-02，北京时间约 16:04–16:20。没有以旧周报或相邻日候选反推；跨日访问只用于 Moonlight、BFS-Prover、CodeSync、olmOCR 的精确归属与家族边界。
- Scope：AI for Science 暂缓；腾讯混元整源、实际关联或不可隔离内容，及指定的 Google/OpenReview 单家族 `FDruZlKWUb` 暂停。不以其他渠道绕回这些材料。安全项只保可隔离的防护事实及评价边界，不复现或记录方法、样例、载荷或运行路线。

## arXiv 检索与停止

原件为 [cs/new 的历史原页](https://web.archive.org/web/20250226000519id_/https://arxiv.org/list/cs/new)，公告标题 `Showing new listings for Tuesday, 25 February 2025`，快照时间 `2025-02-26T00:05:19Z` 不是论文首发时间。New 927/927、Cross 89/89、Replacement 642/642，显示上限 2,000、`all` 不可点击；完整快照 SHA256 `72086bddec8f2c13422b62b0a7a69c220b79068d537fac130ec8db9671b2bb04`。这 1658 是宽榜 raw rows，不能当逐项义务或贡献分母。

按 [2025 生效的 arXiv 原公告与发号规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，该 Tuesday batch 由此前工作日 ET 晚间公告、北京时间归 02-25。归属以原榜的批次和具体条目/version 为主，不用 v1 提交日回推，也不把 Wayback 捕获时刻当公布日。样例：`2502.15955` 的 [v1](https://arxiv.org/abs/2502.15955v1) 提交早于原榜，精确 [DOI metadata](https://api.datacite.org/dois/10.48550/arXiv.2502.15955) `arxiv.content/findable/registered=2025-02-25T04:17:30Z` 同日支持公告；`2502.15840` [DOI](https://api.datacite.org/dois/10.48550/arXiv.2502.15840) 对应 `registered=2025-02-25T04:14:45Z`。不能用注册时刻证明全球首公开；已知同核心早发、CODESYNC 换事件、身份冲突单独处理。

| 源类切片 | 实际标题主题与同义补查 |
| --- | --- |
| `cs.CL/cs.LG` | LLM / foundation / Transformer 的 KV/state/embedding 及 long context、length generalization、attention / MoE / expert；预训练数据 mixing/selection、微调/adapter、preference、按预算生成/推理、distillation、optimizer |
| `cs.AI/cs.IR/cs.MA` | Agent / tool / planning / long horizon、动态 search/decomposition、RAG 与 evidence / hallucination / faithfulness、检索误导、trajectory / benchmark / calibration、协作 |
| `cs.DC/cs.AR/cs.PL/cs.OS/cs.PF` | LLM serving/inference、prefill/decode、TP/EP、模型部署/调度、quantization/mixed precision、GPU kernel/collective、RDMA/communication、checkpoint、CUDA/compiler、FPGA/offload |
| `cs.CV/cs.RO` | 多模态/vision-language、视觉 token、image generation / diffusion / flow matching、world state / embodied / humanoid、VLA、manipulation / physical feedback |

入口：仅匹配上述分类（主类或交叉类）和主题组合的相关标题，通用词须有模型/模态/Agent/系统限定。补查摘要中少量强机制词，如 expert parallel、KV cache、tree speculation、GPU checkpoint/communication、online prefill/latency、latent rollout、test-time compute；用带模糊命名但机制信号强的标题和已知真实发布补漏，不按单一正则准入。旁枝命中不能自动送入完整题摘。标题/摘要匹配的宽候选线索约 153 New / 7 Cross / 98 Replacement，未逐项送入证据审阅；这些是题目/焦点词 hit，不是独立论文或人工筛选数。对有机制语义线索和有证据风险的对象读完整题摘（危险内容边界除外），去重后对拟入选读到可支撑命题的精确方法、对照与反面条件。基于官方快照所有三段的上述切片作为停止点，没有跑 Catchup、跨年目录、cs 全类或 Weekly 组。

## 可复查的准入与关闭

非作者 PRE 分批对齐的判断是：新机制能改变的具体设计条件才准入；不是文章长、发版、书中缺某个名词或分数高就准入。Cache-Craft 与 KVLink 是两家族：前者修补旧 token，后者另训读出桥；DeepEP 与 BigMac 是执行通信和模型载荷两层；不能拼同一 speedup。书稿唯一实际变更为 KVLink，本日报作者不是该段写入者：已读回 Ch45 中因果重算和 VLCache 之间的新段，按 v1 §2.2–2.4、§3.3/§6 核对位置、读写 mask、重训成本与 fallback，POST 见日报 §4。

| 材料身份 | 关闭或隔离理由 |
| --- | --- |
| New `2502.15684 / 15685 / 15709 / 15722 / 15754 / 15954` | 金融搜索、推荐蒸馏、教学助手、本地药品检索、网络模拟与生医 RAG；主题出现不等通用运行时或训练机制，清楚范围外者在标题或题摘停止 |
| New `2502.15805 / 15815 / 16069 / 16451`，Cross `2502.15855 / 16771 / 17360` | 科学专域与医学或材料任务暂缓，不经 Agent/生成通用 owner 再引入 |
| New `2502.15723 / 15810 / 15812 / 15854 / 16915 / 17419` | 现有 SQL/RAG 模块的上下文规模配方、既定语言任务或新任务榜、文本到 3D 资产评价与 reasoning 综述；未提出本项目可采用的通用设计或可比性反证 |
| New `2502.15763` | 已有离线装箱与在线按抢占机会插 Prefill；题摘和方法/仿真使用固定 LLaMA-65B/GSM8K 请求规模，不把静态一次调度的利用率优势当请求服务的 TD/尾部证据；无独立于该模型假设的 SLO 合同 |
| New `2502.15844 / 16268 / 17163` | 变换一致性的黑盒幻觉判别、动态 OOD 生成和原语 RAG 评判的任务基准线索；其有限评价设置不直接改运行时动作或建立全局污染排除，记录作为评价对照候选以外的线索，不据排行榜泛化 |
| New `2502.15850` | 预测有保留价值，但历史回测混合任务的中心证据不能以真实已发生能力/实测指标采用；不展开危险能力评价，保留隔离理由 |
| New `2502.15806 / 16423 / 16730`；Replacement `2408.10901` | 中心是绕过或攻击自动化，没有本任务所需的独立可隔离防护支点；不审方法、不复现、不进入 Books，也不合并到防御结果 |
| New `2502.15799 / 16971` | 量化与长上下文的防御评价信号有意义，但本窗采用独立安全门与分布外回归的可隔离命题，不采用危险类评测实例或把模型/安全排名升级为通用部署处方 |
| New `2502.16982` Moonlight | 原作者 [仓](https://github.com/MoonshotAI/Moonlight) 及 02-23 北京公开事件已有同核心正文；仓库创建、arXiv 后载不等新首报。未发现本窗独立增量，不把这次 New 计作首报 |
| New `2502.17416 / 17422` | 看到 ICLR 2025 题摘/正式著录的旧稿提示；不凭主列表就推绝对首次。已知早稿必须以独立首发证据另判；具体可能关联暂停家族的材料不做内容/镜像追查 |
| QwQ-Max-Preview | [官网](https://qwenlm.github.io/blog/qwq-max-preview/) 同 [Qwen RSS](https://qwenlm.github.io/index.xml) `Tue, 25 Feb 2025 02:00:04 +0800`；确定 Qwen2.5-Max 同系、聊天版本与演示案例，没新架构、推理预算/调用合同或足以归因的对照。预告的 Apache 权重不冒充当日发布 |
| OpenAI 02-25 可用范围更新 | 原产品 02-02 博文，02-25 Plus 更新只改变接入人群。系统卡独立计一次；不引用其无关风险类别或攻击输入 |
| Gemma model cards / X-NeMo | 当日有目录，发布日期或修订差额不齐，隔离；精确重开条件见 [§5](../../26/README.md#5-缺口与下一步) |

### Replacement 停止点

- 实质修订：`2411.02355v2` 对 v1 新增两条 latency–throughput 负载曲线；`2410.17891v2` 对 v1 新增 Appendix C.3–C.4 与部分对照；`2502.04420v2` 对 v1 新增经过搜索的逐层 K/V precision 配对、例外和开销。只就差额入选，详见对应 §4。KVTuner v2 提交为 `2025-02-24T16:36:32Z`，v3 提交 `2025-02-25T03:42:15Z` 晚于本公告批次，不用今天最新 v5 代替。
- 纠错信号 `2409.02908v5/v4`：低精度类别采样偏置和修正已在 v4 §§5–6；v5 增表述、缓存/用时提示与致谢，不把旧纠错重计当天。 `2502.13176v2/v1` 差异为致谢；`2501.03035v4/v3` 所核主段落/表同；`2502.04128v2/v1` demo 与 baseline 来源说明为补述；`2502.13502v2/v1` 补小模型配置、固定样例与重建对比，不在这段有限测试中建立已训练一般 Transformer 执行替换的证据。无实质触发则止于差异。
- `2407.15240v4` 的 arXiv 管理行提示与 `2405.17814` 显著重叠，先按重叠家族挡住重复计入，未把 v4 当无范围限制的 benchmark 升级。Photo/安全修订不扩读攻击附件。

## 机构目录与版本线索

- OpenAI：以 [Research](https://openai.com/research/) 与官方域 `after:2025-02-24 before:2025-02-27` 的模型/训练/评估词题为入口，核 02-25 官方卡及 [产品原发页](https://openai.com/index/introducing-deep-research/) 的历史行。原发、访问扩大与新系统卡是三事件；本窗只采用后者。
- Anthropic：Research 加同域日期/模型名，核 3.7 公告、Extended Thinking 与 release-notes 同批本地标注 02-24；官方 `article:published_time=2025-02-24T00:00:00.000Z` 为零点型字段，只作为官方日期交叉佐证，不声称实际可用秒。未发现相对日独立发版。
- Google： [DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/) 查 02-20 到 03 月的入口，[Google Research Publications](https://research.google/pubs/) 限本窗 foundations/serving/multimodal 词题和官网域，未遍历年度列表。[Google 模型卡目录](https://deepmind.google/models/model-cards/) 同标 02-25 更新 Gemma 1/2、CodeGemma、PaliGemma 1/2、RecurrentGemma、ShieldGemma 1；[Gemma 2 现卡](https://ai.google.dev/gemma/docs/model_card_2) 已转现站，正文日期不锁旧版。2025-02-25 版本原件/变更日志缺失，不当作七个技术贡献或已检查该版本。只暂停指定家族，不屏蔽其他 Google。
- Meta： [Research](https://ai.meta.com/research/) 首查，官方域按 02-24～26 + model/training/inference/eval；[02-07 FAIR release](https://ai.meta.com/blog/machine-intelligence-research-new-models) 和 [官方 Benchmark Detection 条目](https://ai.meta.com/research/publications/detecting-benchmark-detection-through-watermarking/) 官方表记 02-24，未取得可连续查看 02-25 的主题目录，保留待回官方切片。题摘要卡不当全文首发。
- DeepSeek： [Day 2 第一方](https://www.linkedin.com/posts/deepseek-ai_opensourceweek-activity-7299978600437424128-NfRJ) 和原仓 [issue #1](https://github.com/deepseek-ai/DeepEP/issues/1) 的 HTML 机器时间 `2025-02-25T02:42:34Z` 验同窗。固定 README 和 buffer 文件在 `ebfe47e46fa86a5b41be96c326a92f62ed6721da`，Git committer `2025-02-25T09:07:53+08:00`，author `2025-02-24T21:56:14+08:00`，因此不用 author date 当公开。两次同日文档更新停于最早初版的配置与安全告示，不混 Day 3 或后来的 fast/SM-free 等版本。
- Moonshot： [Platform Blog](https://platform.kimi.com/blog) 历史停在有日期者/当日检索，现站无完整目标切片。原仓及 [Moonlight arXiv](https://arxiv.org/abs/2502.16982v1) 只作同核心去重：公开事件与外部使用证据已落北京 02-23，不以 metadata 或首提交估推更早具体时分。
- Z.ai： [智谱 Research](https://www.zhipuai.cn/zh/research) 首查， [Z.ai release notes](https://docs.z.ai/release-notes/new-released) 以及 `zhipuai.cn/docs.z.ai/github.com/THUDM` 的日期/GLM/模型词切片；当期 list/快照不可核，当前官站不能作为窗口零命中的证据。
- Seed：对 [论文页 60](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&count=20&page_token=60&order_desc=true) 和 [页 80](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&count=20&page_token=80&order_desc=true) 用 `x-tt-locale: US`，跨页 `219→202` 的 `PublishDate=1740412800000→1739721600000` 对应北京 02-25→02-17。ID219 X-NeMo 有题摘，ICLR 公开身份跨日期故定点查精确 Forum/note，现场 challenge 403。 [EN blog 页20](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&count=20&page_token=20&order_desc=true) US 的 2455 与 [CN blog 页40](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&count=20&page_token=40&order_desc=true) CN 的 2408 均 `1740412800000` 并为同一 BFS-Prover；论文 v1 on 02-06、02-07 日报已有审阅。同日权重宣布区别于早的上传（[HF 精确提交历史](https://huggingface.co/api/models/bytedance-research/BFS-Prover/commits/main) 留存到当前 V1-7B 的重定向），不使用博客中不可采的对照部分。
- ERNIE： [文心中文技术博客](https://ernie.baidu.com/blog/zh/) / [官方仓](https://github.com/PaddlePaddle/ERNIE) 与上市时段同域词题查阅，晚发 4.5 不放回 Feb；历史技术切片没有完整结果。
- 小米： [MiMo 项目](https://github.com/XiaomiMiMo/MiMo) 的历史从 2025-04 才出现（该作者 repo 创建日 04-26），不用后出官网影响 02-25。
- MiniMax：英中 Blog、MiniMax-AI 与 Agent Blog 的模型/推理/多模态词题，核 MiniMax-01 (01-15) 与 Image-01 (02-28) 官方记录；现站不足覆盖所有当日技术条目。
- Ai2：确切后续 arXiv 家族引出 [02-25 原公告](https://allenai.org/blog/olmocr)，限制在文章 Building 段与 Figures 1–2 和它指向的当时 artifact，未扫其他 Ai2 Weekly 分组。当前软件 README 不证明 2025 初版性能或部署。

独立终验补记：`2502.17424v1` 的摘要信号无可单独采用的防御对照，移出日报候选，保留 §5 的原件重开条件；没有采用配置、操作素材或有害案例。
