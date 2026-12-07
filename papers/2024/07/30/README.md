# Daily Research — 2024-07-30

**规范：** V3
**窗口：** 2024-07-29 ～ 2024-07-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T03:30:00+08:00

## 1. 结论

两个容易混淆的分母决定了当天最值得保留的机制：**DPO 训练要明确拟合哪个时间点的偏好；LLM judge 要明确其一致率是哪部分实际放行请求上的一致率。** NS-DPO 用带时间戳 pair 的折扣保留现有训练接口，代价是降低远期、稀有比较的有效覆盖；已写入 Ch34。Trust or Escalate 的级联让小模型先判，但后级面对的是前级拒判的新总体，需要在对应人口重新核验，而不能直接承继全量准确率。证据不支持其复用校准集时的无条件级联保证；Ch66 已覆盖判分、校准和放行的分责及级联改变人口，不重复写入。

筛选以 07-29 官方原榜的主题切片、每日机构入口和实际具名证据为边界；原榜 293 New、34 Cross、210 Replacement 是未按主题过滤和家族去重的展示条数。入选 23 个唯一家族（19 个当窗研究正文/技术事件、4 个重要修订），证据逐项处置：7 项深入、16 项标准，1 项 Books 整合、1 项已有覆盖，其他仅报告；保留两项不能采用的局部结论及指定来源边界。没有将作者实验当独立复现。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 转北京时间；07-25 SearchGPT 到 08-06 Structured Outputs，本窗未出现相关新正文 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 和 [System Cards](https://www.anthropic.com/system-cards) 按 07-25～08-01 定点查模型、Agent、可靠性；相关卡 06 月与 10 月，不在本窗 | 已检查 | 研究总目录未提供可枚举的整段日级历史，只验现存索引及具名卡 |
| SRC-GOOGLE-AI | [Google Research 7 月归档](https://research.google/blog/2024/07/) 到月底首条 07-26；[Google Research Pubs](https://research.google/pubs/) 和 [DeepMind Research](https://deepmind.google/research/) 按 07-25～31 定点查相关论文和技术发布，未定位本窗事件 | 已检查 | 无 |
| SRC-META-AI | [官方论文页 14](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=14&sort_by=relevance) 的 07-24～08-01 夹住 07-29；SAM 2 换算后窗外、Emu Video 是 2023 同核心旧稿 | 已检查 | 无 |
| SRC-QWEN | [Blog RSS](https://qwenlm.github.io/blog/index.xml) 中 Qwen2 06-07 到 Qwen2-Math 08-08，无本窗架构/多模态/训练发布 | 已检查 | 无 |
| SRC-DEEPSEEK | [官方更新记录](https://api-docs.deepseek.com/updates/) 07-24/25 与 [模型报告目录](https://deepseek.com/en/transparency/) 定点核 07-29，未定位新技术事件 | 已检查 | 无 |
| SRC-MOONSHOT | [Kimi Changelog](https://platform.kimi.com/blog/posts/changelog) 07-10 → 07-31，及 [MoonshotAI](https://github.com/MoonshotAI) 日期/长上下文与 Agent 定点，无当窗新增 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 按用户暂停授权，不开展来源或不可分割材料研究，不访问、不替代 | 受阻 | 只有用户明确恢复才定点重开，见 §5 |
| SRC-ZAI | [官方 Research 首查](https://www.zhipuai.cn/zh/research) 及 [GLM-4 release 记录](https://github.com/zai-org/GLM-4#project-updates)、[CogVideo 当前目录](https://github.com/zai-org/CogVideo) 做历史期具名补查，未定位当窗原件 | 已检查 | 当前页面不能复原 2024 当日的完整 Research 索引 |
| SRC-BYTEDANCE-SEED | [2024 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=20&order_desc=true) 日期在 cursor 20 夹住本窗；同年 Blog 0→20 到末页。具名 ByteCheckpoint 目录日期不能证明更早正文，精确 v1 原榜在下一窗 | 已检查 | US 复核的论文三页共可见 47/总数字段 52，不能为余项确认日期；ByteCheckpoint 重开条件见 §5 |
| SRC-BAIDU-ERNIE | [研究目录](https://ernie.baidu.com/zh/research/) 的历史展示不完备，用[官方版本记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)及 [ERNIE repo](https://github.com/PaddlePaddle/ERNIE) 在 07-25～31 内作有界恢复，07-01 3.5 在窗外 | 已检查 | 当前 Research 未还原 2024 全索引；版本记录保留部分产品日期 |
| SRC-XIAOMI-MIMO | [MiMo-7B 工程记录](https://github.com/XiaomiMiMo/MiMo) 和 2025 年 [MiMo v1](https://arxiv.org/abs/2505.07608v1) 表明该注册项目的公开研究路线晚于窗 | 不适用 | 无 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog) 按 07-25～31 定点；[公开 2024 多模态里程碑](https://www.minimax.io/news/3-billion-interactions) 08-31，非本窗 | 已检查 | 现存三个入口不提供可枚举的 2024-07 原始索引 |
| SRC-ARXIV | [官方 CS 三段原榜回放](https://web.archive.org/web/20240729012618id_/https://arxiv.org/list/cs/new) 07-29 New/Cross/Replacement；以 [实际分类、主题及精确差分](../_sources/daily-20240730/DISCOVERY.md#arxiv-日期和查找范围) 为界，不扫整榜逐项关闭 | 已检查 | 无已知榜段缺失 |
| 表外：[AppWorld 作者 RSS](https://medium.com/feed/@harshjtrivedi94) | 因 arXiv:2407.18901 定点查作者稿 GUID 37517dd9d498；RSS 发于 `2024-07-28T20:17:12Z`，北京时间 07-29。核同家族早期 PyPI 包，文章与论文不重复计数 | 已检查 | 旧 Drive 链接无可核首次公开日，不作日期证据 |
| 表外：[RSS 2024 Proceedings](https://www.roboticsproceedings.org/rss20/p068.pdf) | 只核具名 HRP 同核心早稿，发布批为 07-15～19；未扫描整届 | 已检查 | 无 |

其余按需来源本窗没有具名新发布触发；没有把每周入口作为发现来源，也未访问暂停的 OpenReview 材料及替代路径。原始字段、检查停点和分层排除见 [DISCOVERY](../_sources/daily-20240730/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Trust or Escalate: LLM Judges with Provable Guarantees for Human Agreement](https://arxiv.org/html/2407.18370v1) | 2024-07-29 | 以放行人口的条件人类一致率选择阈值并允许拒判/级联；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) |
| [Right Now, Wrong Then: Non-Stationary Direct Preference Optimization under Preference Drift](https://arxiv.org/html/2407.18676v1) | 2024-07-29 | 固定 reference 的 DPO 对带时标 pair 作折扣，目标改为当前期偏好；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md#数据质量不仅是过滤低分回答) |
| [REAPER: Reasoning based Retrieval Planning for Complex RAG Systems](https://arxiv.org/html/2407.18553v1) | 2024-07-29 | 用专用模型一次生成异构检索计划，把路由、工具次序及依赖指代移出大模型的逐步循环；2 + 2 + 2 = 6 | 标准完成 | 仅报告：企业内固定工具域和路由负载 |
| [UOUO: Uncontextualized Uncommon Objects for Measuring Knowledge Horizons of Vision Language Models](https://arxiv.org/html/2407.18391v1) | 2024-07-29 | 在同类评估协议内变更 distractor 的相似度，区分长尾指称与随机负例下的容易匹配；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定品类与定位接口 |
| [Mixed Non-linear Quantization for Vision Transformers](https://arxiv.org/html/2407.18437v1) | 2024-07-29 | 给同类型非线性 op 按层选不同整数近似，用相对 SQNR 区分本层额外失真；2 + 1 + 2 = 5 | 标准完成 | 仅报告：ViT QAT 对照不认证量化 kernel 的部署收益 |
| [ReALFRED: An Embodied Instruction Following Benchmark in Photo-Realistic Environments](https://arxiv.org/html/2407.18550v1) | 2024-07-29 | 真实扫描多房间下地图重建反转原模拟器排序，暴露拓扑与视野约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：扫描场景、未隔离因子的基准对照 |
| [VSSD: Vision Mamba with Non-Casual State Space Duality](https://arxiv.org/html/2407.18559v1) | 2024-07-29 | 已知全图时以共享全局状态换掉逐位置因果状态，而非只增加扫描方向；2 + 1 + 2 = 5 | 标准完成 | 仅报告：图像 encoder，不是因果状态替代 |
| [Dynamic Language Group-Based MoE: Enhancing Efficiency and Flexibility for Code-Switching Speech Recognition](https://arxiv.org/html/2407.18581v1) | 2024-07-29 | 显式语言层路由与组内隐式路由分责，训练多个可选执行宽度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：中英 ASR，未证明通用 MoE 或并行部署收益 |
| [HICEScore: A Hierarchical Metric for Image Captioning Evaluation](https://arxiv.org/html/2407.18589v1) | 2024-07-29 | 在全局图文相似度之外分别评估短语正确性和图像区域覆盖；2 + 1 + 2 = 5 | 标准完成 | 仅报告：图像描述的匹配代理 |
| [Climbing the Complexity Ladder with Expressive Attention](https://arxiv.org/html/2407.18601v1) | 2024-07-29 | 平方内积改变分辨相反方向的先验，受控任务显示新增可解区域；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成有限模型/任务证据 |
| [Adaptive Contrastive Search: Uncertainty-Guided Decoding for Open-Ended Text Generation](https://arxiv.org/html/2407.18698v1) | 2024-07-29 | 先用全词表熵调候选宽度，再用候选内熵调退化惩罚；2 + 1 + 2 = 5 | 标准完成 | 仅报告：生成质量/速度的任务级比较 |
| [Cluster-norm for Unsupervised Probing of Knowledge](https://arxiv.org/html/2407.18712v1) | 2024-07-29 | 分簇归一化在受控干扰下修复部分探针失焦，却不解决目标表示被 prompt 改变；2 + 1 + 2 = 5 | 标准完成 | 仅报告：表征探针及所设干扰条件 |
| [Granularity is crucial when applying differential privacy to text: An investigation for neural machine translation](https://arxiv.org/html/2407.18789v1) | 2024-07-29 | 以相关记录的文档为 DP 相邻单位，验证句粒度不能替代文档保护；2 + 2 + 2 = 6 | 深入完成 | 仅报告：只采防御单位边界，不将该任务实证当 LLM 隐私保证 |
| [Learning a Shape-Conditioned Agent for Purely Tactile In-Hand Manipulation of Various Objects](https://arxiv.org/html/2407.18834v1) | 2024-07-29 | 把静态形状先验与随触觉估计的位姿分开，比较形状与观测分别对真实闭环的作用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定已知形状与真机任务闭环 |
| [QT-TDM: Planning with Transformer Dynamics Model and Autoregressive Q-Learning](https://arxiv.org/html/2407.18841v1) | 2024-07-29 | 将短期动力学 rollout 和远期终端价值分责，改变实时规划预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限 state-based 专用控制 |
| [Embedding And Clustering Your Data Can Improve Contrastive Pretraining](https://arxiv.org/html/2407.18887v1) | 2024-07-29 | 在同数据源内按语义分批以改变同批负例强度，而不显式为每一对额外采样；2 + 1 + 2 = 5 | 标准完成 | 仅报告：MSMARCO 及迁移反侧，不改通用采样规则 |
| [On the Pros and Cons of Active Learning for Moral Preference Elicitation](https://arxiv.org/html/2407.18889v1) | 2024-07-29 | 比较主动和随机询问，暴露一旦偏好不稳或模型类失配，主动采样可能不胜随机；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成机制反例，不采生产阈值 |
| [AppWorld: A Controllable World of Apps and People for Benchmarking Interactive Coding Agents](https://arxiv.org/pdf/2407.18901v1) | 2024-07-29 | 公开可执行评估的 protocol：显式目标状态并检查不许改变的状态，对比不同场景分割下的代理表现；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成 app 世界的已公开评价分割，不等真实生产权限 |
| [Lessons from Learning to Spin “Pens”](https://arxiv.org/html/2407.18902v1) | 2024-07-29 | 把仿真轨迹作探索和采集工具，经少量真机轨迹重训闭环，测出纯 sim replay 及纯实机小样本的限制；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定旋转任务的真机比较 |
| [MUVO: A Multimodal World Model with Spatial Representations for Autonomous Driving v3](https://arxiv.org/html/2311.11762v3) | 2024-07-29 | 重要修订，原始 [v2](https://arxiv.org/html/2311.11762v2)；新增二维 latent 对不同模态预测的分层反证，不重复评分 | 深入完成 | 仅报告：新证据仅一模拟验证切片上的表示布局选择 |
| [AIR-Bench: Benchmarking Large Audio-Language Models via Generative Comprehension v2](https://arxiv.org/html/2402.07729v2) | 2024-07-29 | 重要修订，原始 [v1](https://arxiv.org/html/2402.07729v1)；披露人评配置及按音频类型分解 judge 对照，不重复评分 | 深入完成 | 仅报告：细分类评价报告，不给通用校准 |
| [CarDreamer: Open-Source Learning Platform for World Model based Autonomous Driving v2](https://arxiv.org/html/2405.09111v2) | 2024-07-29 | 重要修订，原始 [v1](https://arxiv.org/html/2405.09111v1)；固定通信设置改变可见性之后检验策略失效，不重复评分 | 深入完成 | 仅报告：单任务模拟器中的新可见性切片 |
| [TEDi Policy: Temporally Entangled Diffusion for Robotic Control v2](https://arxiv.org/html/2406.04806v2) | 2024-07-29 | 重要修订，原始 [v1](https://arxiv.org/html/2406.04806v1)；将非整除 action chunk 的形状约束补到滚动采样算法，不重复评分 | 深入完成 | 仅报告：具体 U-Net 与 buffer 约束，不称通用控制代价 |

## 4. 证据与知识整合

以下是精确版本的作者证据，未运行 artifact。评价分数均与所述数据/模型/协议绑定；没有另行披露时，设备、精度、batch、输入输出长度、并发与生产 SLO 记为 `Not Disclosed`；纯理论、任务成功率及人评一致率不属于 serving benchmark，不套用 SLO。

### [Trust or Escalate: LLM Judges with Provable Guarantees for Human Agreement](https://arxiv.org/html/2407.18370v1)

§2.1 Eq.(2–5)、Thm.1 和 App.A：对固定判分器/分数与预定阈值序列，风险是放行后不一致的条件率；可在同目标标注人口的 i.i.d. 校准样本上对非空放行集用精确二项上界，按固定顺序只通过连续拒绝的阈值。单级推断依赖事先固定检验序列；作者 App.A.1 的末步写法不能直接把固定点上界套入任意事后选点，固定序列的控制来自触及首个真零假设才可能误放行。§2.2/Table 1 中模拟标注者的投票/示例读取是估计置信度，不替代人类标签。

§2.3、App.A.2 只在前级拒判上校准后级。各级真实放行人群互斥，风险可按份额加权；但原 Alg.2 在同一份标签数据上自适应选出上游阈值后再筛样本给下游，App.A.2 没单独证明沿用同集时每级二项前提。只采条件人口与经验结果，不能签发复用同集的级联定理；可复核的实现需先固定上游规则、在独立数据重建后级人口或给出有效的联合证明。§3.6 Table 6 中 ChatArena 子集、目标 80%、校准 500 的比较：强级联 80.2% 经验一致率、77.6% 覆盖、90.5% 的随机切分达到目标；全量 GPT-4 是 77.8% 一致率、100% 覆盖，答题人口不同，不能解读为判分器普遍更准。相对费用是作者口径的 OpenAI 调用，不包括标注、重校和全系统费用，Appendix D 的域移对照不是域移保证。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) 已写条件风险、阈值选择及覆盖；同章“多个 gate 还会相互改变测量对象”已写上游选择改变下游校准人口，故不另改稿。

### [Right Now, Wrong Then: Non-Stationary Direct Preference Optimization under Preference Drift](https://arxiv.org/html/2407.18676v1)

§3 Eq.(6–11) 对目标时点 `T` 拟合 Dynamic Bradley–Terry，历史 pair 的损失乘以 `γ^(T−t−1)`；reference 与 prompt 分布固定，不是增加在线模型、时间条件推理或自动发现真实漂移。§4 Assumptions 4.1–4.5/Thm.4.1 与 App.C 的方差/追踪项限制离线 log-linear、有界参数、目标比较支持及每时间点样本量设定；不能把 regret 界直接交给 LoRA LLM。§5/Fig.2、4–7 中对比等权 DPO/IPO、时间提示或合成滑窗：受控 log-linear 环境和 Llama-2-7b-chat LoRA；时间由作者分配，UltraFeedback 用 PairRM→ArmoRM 产生标注翻转，GlobalOpinionQA 按国家切换，考核最终期 pair 排序而非自由生成质量或真实纵向人评。无漂移条件接近等权方案。Eq.(21) 中段的权重方向与两端及文字的渐变方向不一致；不采用 Fig.8 对连续单调漂移的定量结论，需作者澄清实验实际日程。Ch34 在[数据质量开头](../../../../books/part-04-training-system/34-dpo.md#数据质量不仅是过滤低分回答)以两段落实目标时点、固定 reference、折扣极限、时标身份和长期切片回归；未把公式冲突写进教材机制。

### [REAPER: Reasoning based Retrieval Planning for Complex RAG Systems](https://arxiv.org/html/2407.18553v1)

§3–4/Figs.1–3：小型 Mistral-7B-Instruct-v0.2 从 query、页面上下文、工具说明一次生成计划，参数可指向前一步输出，答案生成仍是另一路。作者 §5.1–5.3/Table 1–2 在 Rufus 600 条平衡六类查询上，人工判定计划工具（含次序）为 96%，以双 RoBERTa 路由并由 Mistral 填参的基线为 94%；参数仅在需非原查询参数的两工具上对比 92%/88%。这些是离线样本的准确率，不是流量还原或客服总体效用。与作者模拟的逐步 Claude3-Sonnet 不是同模型同预算；API 步延迟不等端到端 SLO。§5.5 的新工具与 25 个补充样本是局部案例；看到检索结果才会知道的分支仍需动态执行和核验，不能以计划文本通过代签取回内容、真实权限与最终回答。

### [UOUO: Uncontextualized Uncommon Objects for Measuring Knowledge Horizons of Vision Language Models](https://arxiv.org/html/2407.18391v1)

§3–4/Table 1 将去背景对象拼成四选区域，同一构图流程下用 MMD 挑相似干扰项或用随机干扰项，并报告 Acc/mIoU；如 LLaVA-v1.6-Vicuna-7B 的 Acc 分别为 .4924/.7511，说明随机负例会掩盖该测试的区分难度。此操作同时影响候选相似度与混淆集分布，不是等参数或同纹理的因果控件；模型和语言标签、开放权重与 API 读出并不齐一，不能从该差额单独推出参数规模规律或所有现实长尾知识缺口。

### [Mixed Non-linear Quantization for Vision Transformers](https://arxiv.org/html/2407.18437v1)

§3.2/Eq.(9–11) 和 Table 2–5：对 GELU、Softmax、LayerNorm 实例用算子输入/输出的 SQNR 差值选近似，避免把前层噪声全部归给本层，并以独立层近似避免穷举。ViT/DeiT/Swin 用 ImageNet、timm 权重、同底座线性量化与 STE QAT，在若干 6/8-bit 及一 epoch 比较中提高 Top-1；A6000/A100 是作者敏感性分析与训练设备（不是部署测速）。全局层间误差交互未被独立假设解决，需支付筛选与 QAT，不能从精度推整数 end-to-end kernel、时延或显存收益。

### [ReALFRED: An Embodied Instruction Following Benchmark in Photo-Realistic Environments](https://arxiv.org/html/2407.18550v1)

§3、§4.1–4.3/Tables 3–4 对 3D 扫描多房间场景复用 ALFRED 任务接口、加入受交互对象约束的动作与示范。对照将需要深度监督的空间地图基线和 imitation 基线分组；原合成场景的排序在新环境反转，有限视野和障碍膨胀让狭窄门与过道失去可达。固定评估场景的视觉域转换缓解不了全部多房间失败，训练语料数量、布局与视野均变化，非光照的单因果试验；扫描世界亦非真实机器人。用途是分别测感知、地图拓扑可达和完整任务，而非否定地图。

### [VSSD: Vision Mamba with Non-Casual State Space Duality](https://arxiv.org/html/2407.18559v1)

§3.2/Eq.(4–10) 把因果 mask 与按距离变化的乘积权重，替换为 token 输入调节后的单个全局状态，全部图块得以读取同一状态；代码实现及数值稳定性未验证，论文还明确记实际使用学习的 `A` 而非推导形式的 `1/A`。§4.4/Table 5 同一 Micro 设定比较普通、双向和 NC-SSD；去 `m` 后某些较大骨干训练崩溃。ImageNet 结果和边际下游收益不支持更大视模态、实时流式或语言因果解码，非因果聚合必须先见整幅输入。

### [Dynamic Language Group-Based MoE: Enhancing Efficiency and Flexibility for Code-Switching Speech Recognition](https://arxiv.org/html/2407.18581v1)

§2、§3 Tables 1–3：显式语言路由以共享权重和语言标签约束专家分组，组内再以无监督 router 决定 expert；dynamic top-k 训练让同模型推理可选 k。在 20 秒样本的报告中同一系统 Top-1/Top-2 是 25.0G/27.8G FLOPs，代码切换 MER 9.05/8.92（另报英文 WER、中文 CER）。ASRU-CS 与其他中英语料的局部差额不能代表通用 MoE；routing 信息/监督难取及较大 k 的激活成本仍在。流式按 chunk 评价，不把理论 FLOPs 和 ASR 指标当分布式 dispatch/尾时延。

### [HICEScore: A Hierarchical Metric for Image Captioning Evaluation](https://arxiv.org/html/2407.18589v1)

§3.2、§4.2–4.6：Alpha-CLIP 全局分数外另用分割区域和语法短语建双向匹配，短语缺证对应 precision 侧，漏描述区域对应 recall 侧。Pascal-50S Table 2 局部+全局通常优于只看整体的无参照 CLIP 指标；FOIL 是被替换对象的检测，LLaVA-1.6 COCO 长字幕的五人人评显示正确性/完整性取舍，不能从相关性认定逐短语事实真值或关系可靠。分割/解析器误差、覆盖族与额外调用成本均可能扩大，未采通用事实验证器。

### [Climbing the Complexity Ladder with Expressive Attention](https://arxiv.org/html/2407.18601v1)

方法和 Figs.3–7：softmax 前改为平方内积，平行与反平行权重都高，使原来的方向符号被折叠。相同小模型/上下文参数比较 delayed symbol modular-add 任务，在若干高基数/延迟设置下 EA 更早达成无错或在较短上下文可解；简单设置两者相近，特定大空间设置仍同类训练。受控复杂度试验可提示先评估“方向正负是否是语义信号”，不证明自然语言任务必得益、复杂度更低或可无调参替换。

### [Adaptive Contrastive Search: Uncertainty-Guided Decoding for Open-Ended Text Generation](https://arxiv.org/html/2407.18698v1)

§3.1 Eq.(2–7) 把历史中位熵作为局部基线：先按全词表熵改 k，候选内熵再改隐藏态相似惩罚 `α`，因此不只是整体温度变化。作者 §4–5 比较固定 CS 和其他解码，在新闻/Wiki/Story 的多样性、MAUVE、连贯及人评中分项有取舍。Table 5 在单块 RTX 3090 的故事生成中，列出的 ACS 设置低于固定 CS 的生成速率；没有完整可比的线上工作负载、并发和 SLO，不引用速率数值，也不能宣称质量改善免费。熵不是真实事实或质量置信度。

### [Cluster-norm for Unsupervised Probing of Knowledge](https://arxiv.org/html/2407.18712v1)

§3–4 Tables 1–3：先按 contrast pair 平均激活聚类，再在组内归一化差向量，试图删掉不同组共同的干扰。在带随机词的 IMDb、Mistral-7B 上，原 CCS 接近随机，作者改后平均准确率 .77；但在 CommonClaim 换 prompt 本身改变待探测特征时，同法没有稳定恢复，TruthfulQA 辅助实验也方差很大。只能主张有可控干扰 & pair mean 不携带目标因素时试用；聚类数和激活位置需校，探针得分不证明模型掌握真值。

### [Granularity is crucial when applying differential privacy to text: An investigation for neural machine translation](https://arxiv.org/html/2407.18789v1)

§2、§4–7/Figs.2–5、App.H：单位是训练集中允许变化的一条记录；一句与一份关联文档不是同一相邻关系，同一人跨多个文档也不等文档级已经保护个人。作者用 DP-SGD、mLongT5，在 BSD 与 MAIA 比较句/文档训练、公开预训练与隐私预算。更强文档级保护条件下质量有下降，额外非敏感数据改善部分翻译效用；作者泄漏审计结果限其评价样本及判定工具，不是实际可识别个人或跨任务证明。训练策略、数据规模、长文本截断与保护预算不同，不能以同名 `ε` 直接比较两种保护对象，也不从此给未知 LLM 推出保证。只记录防御决策，不复述审计操作或实例。

### [Learning a Shape-Conditioned Agent for Purely Tactile In-Hand Manipulation of Various Objects](https://arxiv.org/html/2407.18834v1)

§II–III/Table I、Figs.7–8：固定形状用 surface 到 basis points 的向量表达，以估计姿态变换成控制条件；传感只读关节位置/力矩（非外部视角），oracle 位姿不提供给实机。sim 的 oracle/tactile × 有无 shape 对照中，非凸子集 tactile .90/.68，但球状子集的状态识别仍困难；复杂新形状的实态估计与 oracle 仍有差距。DLR-Hand II 侧七个选定对象逐个 24 目标各两次，已知初始姿态及实际接触；不能把静态 shape 提示等同实时状态估计，更不外推未知形状/无受控初始化。shape 不确定时不能绕过观测不充分。

### [QT-TDM: Planning with Transformer Dynamics Model and Autoregressive Q-Learning](https://arxiv.org/html/2407.18841v1)

§IV–V Eq.(1–2)、Table V：每步将连续动作分维离散化，短动力学预测累计 reward，末端用 Q-Transformer 估计后续回报，MPC 每次重新规划。DMC/MetaWorld state-only 单任务；作者和 Generalist TDM 的 3 对 20–100 horizon、512 对 64–128 candidates、6M 对 77M 同时变更，后者没有可比 runtime 代码，故仅结构化计算量比较；终端 Q 的稀疏奖励/外推误差仍可能接管短视搜索，训练自回归成本仍在。

### [Embedding And Clustering Your Data Can Improve Contrastive Pretraining](https://arxiv.org/html/2407.18887v1)

§3/Table 2、§4.4、§5：固定 MSMARCO query–passage 和 BERT-[CLS]，用预训练 encoder 的 query 或 passage 向量做 k-means，训练 batch 从一个子簇采；相对未聚类基线，k=10 在 MSMARCO nDCG@10 约增 2%，passage 分组总体 MTEB Retrieval 约相对增 .7%，但多项切片反退。群内总体密度不能证明每个负例都难，近似假设也在 §4.4 遇到反侧；离线 embedding 和聚类付费，规模外无法推导统一课程或替代硬负挖掘。

### [On the Pros and Cons of Active Learning for Moral Preference Elicitation](https://arxiv.org/html/2407.18889v1)

§4.1–4.3/§5 在成对道德决策模拟中改变偏好对序列的稳定性、假设类和响应噪声，始终保留随机询问对照；受控设定既有主动更高效，也有主动反退或不优于随机。诊断意义限于有偏好反馈的人群接口：采样信息增益依赖模型类和稳定性，不能只按样本量决定是否改用主动学习。人工参与/策略实现与任务分布没有真实长期试验，作者没有给生产偏好选择阈值。

### [AppWorld: A Controllable World of Apps and People for Benchmarking Interactive Coding Agents](https://arxiv.org/pdf/2407.18901v1)

§2–3/Fig.2：在共享状态可重放的虚拟 app 世界，以任务前后状态断言及未授权变化检测评估，而非要求重现预定调用顺序。§3 以场景和工具定义拆 Test-N/Test-C（后者含未见 app）；作者 §4/Table 3 的同一 few-shot ReAct + GPT-4o 分别为 48.8/30.2 Task Goal Completion，不是全部场景变体成功或生产解决率，且任务难度和新 app 同变，不能归因到单因素。§7 限于 API、模拟、单代理及测试覆盖，未对真实第三方运行、权限、外部副作用认证。已核 [作者 RSS 与旧 wheel](../_sources/daily-20240730/DISCOVERY.md#appworld-的两个事件)：不把 07-27 已发布的状态比较实现重记为新技术，也不另计 07-29 两个包版本；本行采用新公开的评价分割、协议和作者结果。

### [Lessons from Learning to Spin “Pens”](https://arxiv.org/html/2407.18902v1)

§3–4/Tables 1–3：在仿真里用特权训练的轨迹一边预训部署端的 proprioceptive policy，一边 open-loop replay 收集真机成功轨迹，最后用真机记录再训闭环。对照中未预训会在小量真机数据过拟合、仅仿真迁移失败多、oracle replay 在测试内仍不如闭环；表1/2 用手部传感器和固定初始抓型、少量训练/未见笔形物，成功率和旋转幅度不能外推任意姿态、外场或示范预算。此处保留“采集器能成功，部署策略仍需反馈”的实际差额。

### [MUVO: A Multimodal World Model with Spatial Representations for Autonomous Driving v3](https://arxiv.org/html/2311.11762v3)

当窗只采用 §V-C/Fig.7 新增 1D/2D latent 比较和对 perceptual loss、ResNet18/MobileViT-V2 的有限对照：在作者 `D_val^DS` 模拟人口，2D spatial latent 对 camera/voxel 预测有改善，lidar 未同益；预训和融合架构已在 v2，不能重计。布局、观测编码及解码均参与，贴合密集几何并不等从图像学到物理状态；作者失败记录中仍出现遗漏对象和视角错配。没有实车、跨场景或多步执行保证，故仅作为表示布局的局部证据。

### [AIR-Bench: Benchmarking Large Audio-Language Models via Generative Comprehension v2](https://arxiv.org/html/2402.07729v2)

§4.3–4.4/Fig.4 的主比较已在 v1；本次只采用 App.F/Table 7 新公开的三位英语评审、400 foundation 问题与 200 chat 组抽样协议，并对 chat 的 speech/sound/music/mixed 分层（抽样组成 42/22/16/20%）。Table 7 显示不同音频/模型对的同意率不稳定；小切片与不均人群不足以定可靠排序、代表全语种，且候选位置信息仍需控制。evaluation 应单列音型切片，不能拿 pooled 与自动 judge 的一致性替代目标域校准。

### [CarDreamer: Open-Source Learning Platform for World Model based Autonomous Driving v2](https://arxiv.org/html/2405.09111v2)

§4.2、§5.3/Tables 2–3：v1 已有全可见时 intention sharing 的对照；v2 Table 2 新固定分享策略，比较 full/FOV/SFOV 可见条件。作者在模拟右转任务报成功率分别 99.58%、12.44%、29.52%，说明“收到可见伙伴的意图”和“看到相关参与者”不是一回事。不是完全正交试验（Table 3 只在全可见测分享）；该任务、dreamer 网络和 CARLA 设定外均不能推断行驶安全、一般通信收益或实际观测可得。

### [TEDi Policy: Temporally Entangled Diffusion for Robotic Control v2](https://arxiv.org/html/2406.04806v2)

§III 与 App.A 的新结果是 buffer 的合法形状而不是速度新实证。以 `T_o=2,T_a=8`，要求预测长度可被 U-Net 下采样因子 4 整除，而原完整 chunk 约束要求 `T_p+1≡0 mod 8`，两者无共同解；允许尾部不足一个 chunk 后，在滑动时截掉未保留部分并补上相应长度的噪声，仍按最先完整可执行动作提交。Fig.5/Table 1 的 Push-T 原速度/成功率不重新归因给 v2。保留附录的假设口径，不将展示伪代码直接用作所有边界一致/零余数的实现配方，更不外推控制频率。

## 5. 缺口与下一步

- 本窗终态保留项不用于正面证据、Books 或无遗漏断言：NS-DPO [Eq.(21)](https://arxiv.org/html/2407.18676v1#S5.SS1) 的中段与端点不一致，不拿 Fig.8 证明连续单调漂移；如作者发布可复核日程/脚本，则只重开该实验。Trust or Escalate [App.A.2](https://arxiv.org/html/2407.18370v1#A1.SS2) 的同集自适应前提未证；若有独立分级留出结果或完整联合保证，只重开其级联判断。其它已核命题不由这两个保留项支持。
- 历史源边界：Anthropic、智谱、ERNIE、MiniMax 仅核可检索目录与具名官方资料，缺完整 2024 年本日历史目录；Seed 日期定界仅覆盖 API 实际可见行，不能给未显示的 5 行判日。当前没有可借缺行入选的具名候选，不使用索引限制支持无遗漏；取得带原日期的历史目录、Seed 不可见行，或明确出现已知标题的新原件时仅重开对应入口/材料。
- 腾讯混元来源/不可分割材料、指定 OpenReview 条目及替代路径由用户暂停，AI for Science 本阶段不展开；这些范围不支持候选、Books 或全域无遗漏的断言，仅在用户明确恢复后按材料定点重开。
- 窗外：SAM 2 可核 Meta 公司公告归北京时间 07-30；ByteCheckpoint 精确 v1 的原榜亦为 07-30，Seed 的日期级目录不能替代在 07-29 可读的正文。见[日期原件](../_sources/daily-20240730/DISCOVERY.md)，下一日报只按相应授权恢复。Emu Video 与 HRP 是本窗前同核心公开，不再重复评分。
- AppWorld 旧 Drive 链接没有可核发布时间；已由作者 RSS 和 arXiv v1 支持本日“技术正文/评价公开”事件，不主张首次实现。本日评价非从旧包倒推；若取得同一完整评价协议的更早具名公开稿，再只重开归属。

## 6. 复核

复核者：本次任务主代理（独立于 jul30 作者）。
结论：通过

首批与续批校准了日期归属与贡献门槛，写后核对全部 23 个入选家族在原榜、原作者时间信号或相应正文中的身份，以及逐项处置与证据边界。定点复查 Trust or Escalate 的单阶段与复用同集级联、NS-DPO 的折扣/人造时间过程、四个 Replacement 差额、AppWorld 的旧实现与新公开评价、隐私单位的防御边界。已撤掉缺完整条件的解码速度数字；校对两个作者勘误/未证命题与机构档案范围。另抽查九个排除样本（编辑性修订、领域应用、旧正文、评估/Agent 援引、综述），见发现记录；未对范围外全部原榜逐条全文复核。Ch34 已写入并另核两段实际改动、前后连贯与等权适用条件；Ch66 已有覆盖，不写入有争议的级联保证。V3 可判定结构及空白检查通过，不以此替代语义复核。
