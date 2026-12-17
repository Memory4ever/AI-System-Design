# Daily Research — 2023-09-28

**规范：** V3
**窗口：** 2023-09-27 ～ 2023-09-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T16:46:36+08:00

## 1. 结论

22 个候选家族通过独立复核：原 12 家族的日期不动，新增 10 篇本窗 v1。视频生成的布局、去噪时钟及训练分布分别核验；Mistral 的 GQA 与滑窗不视为同一机制。两份 Meta 机构 PDF 当前原件与后发 v1 对读，限定当日可证命题；Qwen 的次窗数值开关不倒填。Ulysses 已由 Ch36 承载；Ch30 只补 QA-LoRA 在分组一致、消费端可表达新偏移时的合并条件。未恢复的原榜页和 PDF 时点各列保留。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [ChatGPT Release Notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) September 27, 2023 条，恢复可返回引用的 Browse with Bing；与 09-25 GPT-4V 分开 | 已检查 | 只证公开产品接口，未披露检索排序、信任边界或评价对照，不作新 RAG 机制 |
| SRC-ANTHROPIC | [Newsroom](https://www.anthropic.com/news?subjects=alignment)相邻 09-25 Amazon、09-28 Bedrock，无当日可核技术正文 | 已检查 | 限所核新闻条目 |
| SRC-GOOGLE-AI | [Research 9 月档](https://research.google/blog/2023/09/)实见 10 个带日卡片、近邻 09-26/09-28；[DeepMind 出版第 9 页](https://deepmind.google/research/publications/page/9/)的近邻为 09-23/10-02；[Bard Extensions 原件](https://blog.google/products-and-platforms/products/gemini/google-bard-new-features-update-sept-2023/)标 09-19 | 已检查 | 两份日期切片无当窗条目，不外推未收进两目录的当年研究 |
| SRC-META-AI | [Effective Long-Context](https://ai.meta.com/research/publications/effective-long-context-scaling-of-foundation-models/)、[Emu](https://ai.meta.com/research/publications/emu-enhancing-image-generation-models-using-photogenic-needles-in-a-haystack/)机构 PDF 均回读；另读 [Connect 助手披露](https://about.fb.com/news/2023/09/introducing-ai-powered-assistants-characters-and-creative-tools/) | 已检查 | 限具名披露、PDF 与助手 Beta；当前下载不单独证明当日每字版本或精确匿名可见时点 |
| SRC-QWEN | [作者 News](https://github.com/QwenLM/Qwen#news-and-updates)、Qwen main #350 / VL master #81 固定补丁，三套 14B Hub 各两次代码修订、VL-Chat 50 条当窗空 | 已检查 | 两主线补丁属文档；执行变化来自三套 Hub 固定制品，不从发布名推兼容或实跑 |
| SRC-DEEPSEEK | [截至 09-27 的公开仓库查询](https://api.github.com/search/repositories?q=org%3Adeepseek-ai+created%3A%3C%3D2023-09-27&per_page=20)实得 0、无截断；[组织早序](https://api.github.com/orgs/deepseek-ai/repos?sort=created&direction=asc&per_page=3)最早现存仓库 10-20；同期官网双域 CDX 有效空 | 受阻 | 仅仓库切片已核，缺同窗官网目录或具名作者正文，不计机构零发布 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)与站点仓 master 当窗有效 ref、提交分组为空 | 受阻 | 尚缺同期实际公开技术正文；仓切片不是机构阴性 |
| SRC-TENCENT-HUNYUAN | 按授权暂停，未访问 | 受阻 | 用户授权后重开 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)与 ChatGLM2 main 当窗有效 ref、提交分组为空 | 受阻 | 缺同期机构或具名分发原件 |
| SRC-BYTEDANCE-SEED | [Public Papers](https://seed.bytedance.com/en/public_papers) EN 2023 实得 11 条、无续页、无本窗日期；EN type 2 空 | 受阻 | 当前论文切片已完成；缺同期可读技术博客，不能由空接口证明无发布 |
| SRC-BAIDU-ERNIE | [千帆平台更新 2023 年 9 月](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)，09-26 与 09-28 夹住本窗 | 已检查 | 仅限已读九月平台变更条目的日期 |
| SRC-XIAOMI-MIMO | [MiMo 官方系列](https://github.com/XiaomiMiMo/MiMo#updates)首发在 2025 | 不适用 | 限该系列 |
| SRC-MINIMAX | [现行英文博客](https://www.minimax.io/blog)不见当期条目；中英文博客、早期 API 域的同期精确 CDX 均有效空；[截至 09-27 的公开仓库查询](https://api.github.com/search/repositories?q=org%3AMiniMax-AI+created%3A%3C%3D2023-09-27&per_page=20)实得 0、无截断 | 受阻 | 历史入口未恢复，不计零发布；需同窗官网、具名作者稿或官方分发时点 |
| SRC-ARXIV | [CS recent 09-27 栏](https://web.archive.org/web/20230927184230id_/https://arxiv.org/list/cs/recent)实取首 25/364；[当窗登记单页与主题补查](../_sources/daily-20230928/DISCOVERY.md#arxiv-具名补查与停止点)实取 777 个唯一 DOI，12 个范围分类去重后 269；对相关/含糊主题定点核确版、归属与版史 | 已检查 | 只主张已查切片和具名事件；未恢复历史后页及完整 Cross/Replacement，不以 777 登记补证 |
| SRC-LLAMA-CPP | [主线精确窗](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-09-26T16%3A00%3A00Z&until=2023-09-27T16%3A00%3A00Z)末页返回 6 个提交，按 UTC 复算仅 #3340/#3342/#3152 在窗；已读固定补丁 | 已检查 | 限项目主线；PPL 数据、构建告警和日志接口不作新推理算法或兼容认证 |
| 补检：[HF Daily Papers](https://huggingface.co/papers?date=2023-09-27) | [日期 API](https://huggingface.co/api/daily_papers?date=2023-09-27)实得 5 个 arXiv ID，按 [next](https://huggingface.co/api/daily_papers?date=2023-09-27&p=1)到 200 空数组且无续页 | 已检查 | 与原表及本批 LaVie 去重；聚合日不裁定首次公告，不证原榜覆盖 |
| 表外：[Mistral 7B](https://mistral.ai/news/announcing-mistral-7b/) | 只核 09-27 具名基座发布、作者首发信号及初版 Hub 配置 | 已检查 | 未扫描周频档；Instruct 工件公开可见性按独立事件区分 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Mistral 7B v0.1](https://mistral.ai/news/announcing-mistral-7b/) | 2023-09-27 | 基座将共享 KV heads 与有限局部读取组合，并区分配置上限与真实有效长度；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-MULTI-HEAD-ATTENTION` [Ch15](../../../../books/part-02-model/15-multi-head-attention.md)，`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md) |
| [Meta Effective Long-Context 机构披露](https://ai.meta.com/research/publications/effective-long-context-scaling-of-foundation-models/) | 2023-09-27 | 把位置尺度、训练上下文和续训数据组合同用，不能只放大配置；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只采用机构当日公开命题；后发确版的细节不倒入本日 |
| [Meta Emu 机构披露](https://ai.meta.com/research/publications/emu-enhancing-image-generation-models-using-photogenic-needles-in-a-haystack/) | 2023-09-27 | 将广覆盖预训练与少量筛选数据的审美调优区分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：偏好口径和被选训练人口，不授全能力改善 |
| [DeepSpeed Ulysses v1](https://arxiv.org/html/2309.14509v1) | 2023-09-27 | 在 sequence/head 归属之间用两次 All-to-All 切换，不改变指定注意力函数；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 Context Parallel](../../../../books/part-04-training-system/36-distributed-training.md) |
| [QA-LoRA v1](https://arxiv.org/html/2309.14717v1) | 2023-09-27 | 适配增量匹配量化组，再吸收到反量化偏移而非重数量化整矩阵；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-LORA` [Ch30 训练产物压缩与训练参数化](../../../../books/part-04-training-system/30-lora.md#训练产物压缩与训练参数化不能互相追认)；只补组共享增量与保 codes/scale 的偏移条件，独立写后通过 |
| [Efficient PTQ with FP8 v1](https://arxiv.org/html/2309.14592v1) | 2023-09-27 | 区分张量范围/精度瓶颈、静动态 scaling，系统比较格式覆盖率；2 + 1 + 2 = 5 | 标准完成 | 仅报告：FP32 软件仿真和任务阈值，不批准硬件吞吐 |
| [Fact-RLHF v1](https://arxiv.org/html/2309.14525v1) | 2023-09-27 | 只给 reward model 事实辅助材料，并单列有标注任务的符号奖励；2 + 2 + 2 = 6 | 标准完成 | 仅报告：标注受限的训练时评价对照，未认证生成事实 |
| [Attention Satisfies v1](https://arxiv.org/pdf/2309.15098v1) | 2023-09-27 | 将生成失误按各事实约束是否满足建模，用 attention 读数预测而非签真值；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-SELF-ATTENTION` [Ch14 路由权重](../../../../books/part-02-model/14-self-attention.md#路由权重不等于独立的知识贡献) |
| [InternLM-XComposer v1](https://arxiv.org/html/2309.15112v1) | 2023-09-27 | 用视觉池化桥压缩图 token，将理解任务和可检索图文生成分阶段验证；2 + 2 + 2 = 6 | 标准完成 | 仅报告：本次为技术稿与评测工件，不反推出初始权重首发日 |
| [RankVicuna v1](https://arxiv.org/html/2309.15088v1) | 2023-09-27 | 局部列表蒸馏配候选置换，使输出的格式合同及输入顺序敏感性可单独验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：既有 Ch76 重排问题的实验边界，不从受限 TREC 人口或滑窗推出通用检索成本 |
| [ConPET v1](https://arxiv.org/html/2309.14763v1) | 2023-09-27 | 动态 replay 加任务 adapter 预选，限制活跃数但保留分类门控和库驻留代价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 schema 路由与持续学习对照，不用历史模块数不进入前向证明总成本恒定 |
| [Qwen-14B 缓存及解填充修订](https://huggingface.co/Qwen/Qwen-14B-Chat/commits/main) | 2023-09-27 | 重要修订，不重复评分：缓存扩展改为模块实例持有，另改 FlashAttention 对齐与输出重填充时钟 | 深入完成 | 仅报告：现有 Ch42 的执行制品和回退约束不因旧版静态差分而变，设备实跑未做 |
| [Self-Recovery Prompting v1](https://arxiv.org/html/2309.14425v1) | 2023-09-27 | 区分信息不足、规划错误和技能执行失败，再分别补观察、补人类反馈或重试/改局部计划；2 + 2 + 1 = 5 | 标准完成 | 仅报告：`MULTIMODAL-EMBODIED-VLA` Ch26；小样本的分型恢复不改独立控制与接管权限。 |
| [Free-Bloom v1](https://arxiv.org/html/2309.14494v1) | 2023-09-27 | 把逐帧语义计划与共享噪声、随去噪进程切换的跨帧读取分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24；局部相干性不代运动、身份或净费用验收。 |
| [FedCompass v1](https://arxiv.org/pdf/2309.14675v1) | 2023-09-27 | 用可变本地步数对齐预计到场，组内聚合、组间异步，改变固定本地预算的选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-DISTRIBUTED-TRAINING` Ch36；保异质模拟对照，不改目标权重、陈旧度和同质量墙钟的验收。 |
| [Self-Contemplation Prompting v1](https://arxiv.org/pdf/2309.14681v1) | 2023-09-27 | 比固定人写示例和从现成题库生成理由更进一步：针对当前输入现造示例，再用其求解；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MODEL-SELF-ATTENTION` Ch14；限比较示例来源，不把自造答案当独立监督。 |
| [Knowledgeable In-Context Tuning v1](https://arxiv.org/pdf/2309.14771v1) | 2023-09-27 | 把参数内知识、按知识选示例、标签先验校准分开做对照；2 + 2 + 1 = 5 | 标准完成 | 仅报告：`MODEL-SELF-ATTENTION` Ch14；额外续训和 KB 先验不并成免费提示或在线证据。 |
| [LyCORIS v1](https://arxiv.org/pdf/2309.14859v1) | 2023-09-27 | 卷积适配支持不同结构分解，在相近参数量下分验概念保真、文本服从与基座保持；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-LORA` Ch30；图像任务的排序受层、训练时钟和指标影响，不由参数量选通用分解。 |
| [Noise-Tolerant Unsupervised Adapter v1](https://arxiv.org/pdf/2309.14928v1) | 2023-09-27 | 将无标签支持图的伪标签值和置信权重分别登记，用较大编码器纠偏再适配键；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23；有限固定类别支持的对照，不替真实标签或在线缓存验收。 |
| [Cluster-CLIP v1](https://arxiv.org/html/2309.14999v1) | 2023-09-27 | 离线将局部视觉向量聚成少数代表再检索，在单个整图向量和全密集索引之间量化预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-RAG` Ch76；原型数不是服务成本，保稀有目标反退。 |
| [VideoDirectorGPT v1](https://arxiv.org/html/2309.15091v1) | 2023-09-27 | 多场景计划显式交付实体框与一致性组，按去噪步数决定布局约束强度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24；受限布局/渲染对照，不把计划成功当执行成功。 |
| [LaVie v1](https://arxiv.org/html/2309.15103v1) | 2023-09-27 | 在图像底座上加时间层，比较仅视频适配、锁空间层及联合图像/视频训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24；保留底座能力的局部对照不当训练配比或任意长视频规则。 |

## 4. 证据与知识整合

### [Mistral 7B v0.1](https://mistral.ai/news/announcing-mistral-7b/)

基座归 09-27 的作者公开发布，而非 Hub 仓创建时点；[当日作者分发信号](https://x.com/MistralAI/status/1706877320844509405)与[确版 14:16Z 配置](https://huggingface.co/mistralai/Mistral-7B-v0.1/raw/e836d8f71b5812f9fee65618453dc537c66bd82a/config.json)配对。32 层、32 query heads、8 KV heads（每组 4 query heads 共享一对 K/V），窗口 4096、位置配置 32768；GQA 降低 K/V 状态，SWA 改可见边，这不是同一机制或 32K 有效检索保证。每层局部而多层可间接传递信息，不能把理论感受野写成实际全注意力。发布图是作者指定基线的任务结果，不是同硬件/长度下墙钟；Instruct 仓最早完整上传发生在北京时间 09-28 侧，本文不由 README 空仓或基座发布证明 Instruct 同日完整可下载。

### [Meta Effective Long-Context 机构披露](https://ai.meta.com/research/publications/effective-long-context-scaling-of-foundation-models/)

机构页日期为 09-27；其现连 PDF 实取 §3–4，Llama 2 续训以上采样长样本和更长训练序列构成，7B/13B 用 32,768，34B/70B 用 16,384；训练长序列和评价上限不能混写。Table 4 的 70B Chat 在 ZeroSCROLLS 7/10 高于 GPT-3.5-turbo-16k，部分任务反退；不是同训练预算或服务代价比较。机构 PDF 文件编译时间在本北京窗，不单独证明公开时间；与随后 [2309.16039v1](https://arxiv.org/html/2309.16039v1) 有可见文字差异，后者 §3.1 多引用 Code Llama，不反填为机构稿已包含。现有 Ch22 已分开位置可表示、训练长度与实际消费。

### [Meta Emu 机构披露](https://ai.meta.com/research/publications/emu-enhancing-image-generation-models-using-photogenic-needles-in-a-haystack/)

当日机构披露 11 亿图文预训练对及少量精选样本做监督调优；实取 PDF §3.3、§4.2–5，2,000 是精选后数据量，不含自动过滤、人工筛选或标注投入；82.9% 是 PartiPrompts 上较同一基座的人工视觉偏好，不是文本跟随。Table 2 对 SDXL 的 68.4%/71.3% 分别为 Parti/Open User Input，另一组基线。现连机构 PDF 去掉 arXiv 页眉差异后提取文本与后发 [v1](https://arxiv.org/html/2309.15807v1)一致，但文件编译元数据在本窗右界之后，故不把 2,000、分组明细或每张图当作机构 09-27 快照已验证。现有证据也不证明跨审美人群或预训练未学会对象有效。

### [DeepSpeed Ulysses v1](https://arxiv.org/html/2309.14509v1)

§3 图 2：序列分片各做投影，交换后每 rank 持负责 heads 的完整序列，局部完成注意力，再反向交换恢复序列分片，而非按段分别做 softmax 再硬拼。每链路 `4Nh/P` 是论文对 NVSwitch/胖树拓扑和消息模型的分析；N/P 固定时只说该估算不增长，不能推出计算、总 bytes、同步时间不变。§4.4 收敛检查只用 1.3B GPT、32K、8 A100 和 SP 4；百万 token 可运行与固定长度的同参吞吐独立，小模型收敛图不保普遍等价。Ch36 现有 Ulysses、GQA head 分片/复制以及临时 buffer 的论证已承载，不补重复段。

### [QA-LoRA v1](https://arxiv.org/html/2309.14717v1)

§3.3 和 Algorithm 1：按量化分组聚合输入，并使组内各输入坐标共享低秩增量，故在同一 dequant 仿射表示内可保持整数码和尺度，以每组每输出的偏移吸收增量；需要匹配组边界、尺度与偏移格式。代数等价不能推出任意整型 zero-point、序列化格式、四舍五入或 fused kernel 支持。Table 3 的 LLaMA-7B 0-shot 常识 QA，4 bit 为 61.8，事后 GPTQ 的 QLoRA 59.8，而 4+16 的运行口径是 62.0；2 bit 的 53.7 对 38.7 仅同低位对照，离 62.0 仍有差距。Ch30 已仅补组内共享约束与偏移合并，独立写后确认格式限制成立，案例级性能不入书。

### [Efficient PTQ with FP8 v1](https://arxiv.org/html/2309.14592v1)

§3–4 用权重与激活的实际分布区分有效范围不足与有效尾数不足，静态、动态及混合格式在不同层不等价。作者以 FP32 硬件模拟 200 多任务/75 架构。Table 2 在所设通过规则下，E4M3 static 92.64% 总通过率，所用 INT8 65.87%；CV 切片 E3M4 78.95% 高于 E4M3 73.68%。这些是聚合的 accuracy 通过率，不是 FP8 原生硬件性能、不代表大型自回归请求同分布，也不等所有算子硬件支持。

### [Fact-RLHF v1](https://arxiv.org/html/2309.14525v1)

§2.4 的图像描述/人工依据提供给训练和调用阶段的 reward model，策略不因此获得部署时的参考真值；另有已标答案的符号惩罚与长度项。§3.4 Table 5 对准同 7B policy/13B reward 和相同 SFT 数据，MMHal 1.8→2.1，LLaVA-B 93.4→94.1，POPE 却 82.7→81.5。不能把联合设计的变化分配给 captions 单一项，也不以局部评测宣布各类幻觉消失；部署用证据或拒答须另验。

### [Attention Satisfies v1](https://arxiv.org/pdf/2309.15098v1)

§4–5/Table 1 将一个回答拆为逐项事实约束，比较模型对不同约束的 attention 特征与实际是否满足；>40K 题分 11 数据集、Llama-2 7/13/70B，单 A100 PCIe 80GB 下 70B 用 8 bit。数据用精确匹配或 WikiData 核关系，两条判分身份不同。检测器读到相关特征不取得事实真值，且相同模型/解码次序下的信号不保跨任务和人群迁移。Ch14 现有“路由权重不等于独立贡献”不变；可以做诊断，不可代替证据或自动授执行权。

### [InternLM-XComposer v1](https://arxiv.org/html/2309.15112v1)

§3 的 EVA-CLIP 产 257 图像表示，perceiver sampler 压到 64 后再进入 InternLM；视觉理解、组合 SFT 与生成时找图是不同责任。比较稿件合成时，有图与图被准确引用不是同一指标，候选图池、检索器和评价人群改变也会影响画面相关度；不外推出通用多图绑定。作者仓把 09-27 记为 7B 评测代码公开；作者机构历程另有 09-20 开源线索。本窗可确认的是确版技术稿和评测工件，不重列基座“首次公开”，也不从主观组合分数签部署能力。

### [RankVicuna v1](https://arxiv.org/html/2309.15088v1)

§3–6 从教师重排名次训练 Vicuna-7B，并置换候选及对应标签，使初始排列不是无条件捷径。TREC DL19/20、MS MARCO v1 上，排序多个局部窗口仍受候选池、位置及边界限制。Table 3 的 DL19 SPLADE 起点，重排前 20 的 nDCG@10 为 0.7532，高过重排前 100 的 0.7459，不能由更大的候选预算直接保证更好。T4 的随机打乱削弱先验，增强版仍非置换不变；T2 单次格式 873/873 只证这些窗口输出，没有证明所有输出可解析或答复有证据。T2 图注的重复次数与 §4/§5 正文互换，不采用其跨模型不确定度作为确定比较。拒绝或重复 ID 仍需独立处理，未测服务尾延迟。

### [ConPET v1](https://arxiv.org/html/2309.14763v1)

§III 的静态分支在单 adapter 上从完整历史采样有界 replay，动态分支另维护各 schema 的模块、以 selector 预选固定数量，再合并其 logits；训练把正确模块强制加入，不等部署必能路由到它。Table VIII 同一 FewNERD 的相关/独立切分分别有 80.16%/88.91% top-1 selector 准确率，步骤 10/8，不能把分类差全部归因给拓扑或由活跃模块固定推出历史存储、selector 输出宽度和完整训练成本不变。缓存可复用的 logits 也须绑定版本与当前任务，未证明全部旧任务保持。

### [Qwen-14B 缓存及解填充修订](https://huggingface.co/Qwen/Qwen-14B-Chat/commits/main)

从前窗 `a5c7dd6` 到 [8da9235 raw](https://huggingface.co/Qwen/Qwen-14B-Chat/raw/8da92350a3d5373fc3d951c76278eb10e5a79af7/modeling_qwen.py)：缓存扩展由顶层可选 import 改为在量化和专用 kernel 同开时由 attention 实例持有；实际 import 在局部 `try` 之前，且构造阶段不再强制禁用 FlashAttention，不能保证前窗回退继续成立，也不证明两条分支可互开。[091b76e raw](https://huggingface.co/Qwen/Qwen-14B-Chat/raw/091b76e8628795aea72147700342c1a9c0c3914d/modeling_qwen.py)独立改变 FlashAttention：对齐 q 与尚未解填充的 v，并用原 query 序列长度恢复输出，而不是用最大有效长度充当原始形状。只核精确代码与条件；普通 attention 的 softmax 这两版仍无条件先转 FP32，不能把后窗改动归进本窗。

### [Self-Recovery Prompting v1](https://arxiv.org/html/2309.14425v1)

§IV-B/C、Table V 与 Fig. 6：信息缺口先探测候选位置或向操作者澄清；不满足意图的完整计划靠事后人类反馈更新；技能执行失败可局部重试或改子计划，任务级失败再重生成。七条人工挑选的命令都出现恢复，最初系统在这些命令上的困难是设计假设，不是随机对照失败率；比赛得分也混着可向人求助的规则。Ch26 [高低层分权](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#hierarchical-generative-planner-要把-subgoal-与低层轨迹分权)已把高层计划、物理执行、停止和接管分开，只保该例的失败分型，不授无人接管或物理安全。

### [Free-Bloom v1](https://arxiv.org/html/2309.14494v1)

§§4.1–4.3、Table 1/Figs. 4–5：逐帧提示规定要表现的变化；初始噪声相关性以及前期读首帧/邻帧、后期回到本帧的注意力时钟负责不同层面的连贯。移掉共享噪声和切换的主要证据是定性图，不证明各部件单独稳定增益。作者人评时序 3.267 高于同为免额外视频训练的 T2V-Zero 的 2.783，低于训练式 VideoFusion 的 3.889；0.482 的 CLIP 分改用逐帧提示，不能直接和共同原提示下的 0.477 或他法分数混比。仍需已有图像生成器、LLM 规划、独立帧去噪和插值；不把免新训练等同低时延或任意身份一致。

### [FedCompass v1](https://arxiv.org/pdf/2309.14675v1)

§§3.2、4、5.1–5.2 / Alg. 1、Table 1：服务端在最少本地步数热身后从每次回传估计客户端单步时间，给定上下界内分配下一段 local steps，按预计到达加入同一聚合组；不是让所有节点同步屏障，也不是把快慢客户的更新对象变成同一训练量。MNIST class partition、5 客户端、90% 目标，表内相对 FedCompass 时间，FedAvg 在同构为 1.35×、指数异构为 4.32×；同组同构 FedCompass+M 自身为 1.10×。这是合成设备异构分布、10 个种子、先到阈值的比较，非这里的集群实测，也非每个数据域的收敛或隐私证明。Ch36 [异步异构分账](../../../../books/part-04-training-system/36-distributed-training.md#异步异构优化必须把-runtime-heterogeneity-与-objective-heterogeneity-分账)保持按训练量、陈旧度与同质量预算分别测，不写成普适分组策略。

### [Self-Contemplation Prompting v1](https://arxiv.org/pdf/2309.14681v1)

§2.2、§3.3、Tables 2/4、§5：相邻 Auto-CoT 用已有题库作示范骨架，SEC 按测试输入现场生成题答（CoT 版还生成理由）后再作答，需要额外调用，不是没有预训练数据。作者同用 gpt-3.5-turbo 的 CoT 对照中，MATH 31.2→33.5，GSM8K 77.4→77.0；不能推普遍替代人工示例。GSM8K 事后人工抽各 20 个最终对/错样例，五个示例全对为 13/20 与 2/20，说明错误共现，不识别因果或认证示例真值。Ch14 仍以训练支持、预算匹配及独立答案验 ICL，保留这条示例来源对照。

### [Knowledgeable In-Context Tuning v1](https://arxiv.org/pdf/2309.14771v1)

§§3.1–3.3、4.3 / Table 3：知识续训（KPT）、按实体/知识相关性抽示例（KER）、用知识任务语料估计 verbalizer 先验再校准输出（KCP）是参数、上下文、读出三处改动；KCP 不是为当前回答提供可引用证据。GPT-2 large 的 8-shot，SST-2 的 ICL/全套为 76.18/91.21，但 ComQA 的全套 36.17 低于 KPT+KCP 的 36.38；按表中方差不当显著反退。续训数据、KB、检索和校准都计费，不把合成结果归给某一路或推跨模型、开域事实可靠。Ch14 不改现有 ICL 边界。

### [LyCORIS v1](https://arxiv.org/pdf/2309.14859v1)

§3/Fig. 1 与 pp. 7–10/Fig. 2：LoHa 以 Hadamard 组合、LoKr 以 Kronecker 分解表示适配残差并覆盖卷积；这是不同结构约束，不是同参数数等容量。作者比较 LoRA/LoHa/LoKr 和全量微调，26 配置、三种子，小范围变动层、步数及学习率；在近似参数量下 LoKr 的图像相似倾向占优而其他指标常反向，延长训练也可牺牲多样性与底座保持。不能把 SHAP 或相关图当单一因素的因果消融；不证明匹配时间/硬件的推理成本，历史代码实现也不按论文日期重发。Ch30 保留训练容量、产物和真实消费者分别审阅，不选通用分解。

### [Noise-Tolerant Unsupervised Adapter v1](https://arxiv.org/pdf/2309.14928v1)

§3.2、§4/Table 3：较小 CLIP 对无标签目标支持图写视觉键与伪标签；更大 CLIP 纠正伪标签值与权重，后续再微调缓存键，不是把伪标签写作人标。CLIP-RN50、11 个分类集的均值，普通 cache 60.96，仅加权 61.17，加纠偏而不加加权 65.27，两者一起 66.02；仅加权的部分单集也下降，置信本身不是正确率。目标支持/类别词表、额外教师编码、缓存占用和适配训练都计费，不能签完全免监督或跨域实时。Ch23 的[历史缓存与读出](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#标签参考历史缓存与当前读出)已分标签来源与在线消费，不添默认阈值。

### [Cluster-CLIP v1](https://arxiv.org/html/2309.14999v1)

§§3.2–3.4、§4/Table 2/Fig. 5：取 CLIP 的局部 V/O 读出，以图内聚类均值为代表离线编入 ANN；图像级返回不等知道目标框。nuImages 同 RN50x64、768 分辨率，从 576 个密集向量到 10 个受邻接约束的聚类代表，普通 mAP@50 从 34.08 到 40.55，但稀有子集从 10.11 降到 7.35；不能只看普通榜就选更紧索引。120K COCO 的 FAISS 原型说明可建索引，未给线上尾时延或部署总字节；特征生产、聚类、索引重建和召回质量分别计费。保 Ch76 的索引/候选分责，本项只给单位预算反例。

### [VideoDirectorGPT v1](https://arxiv.org/html/2309.15091v1)

§3.1–3.2、§5.3–5.4/Tables 4、8：规划输出场景文字、实体布局和跨场景分组，冻结视频底座接收布局控制，使用文本及图像表示绑定实体。布局仅作用于指定去噪步段；Table 4 在总步数 50 下，5→10 布局步使 ActionBench-Direction 准确率 46.5→59.8%，另一个 MSR-VTT 切片 FVD 550→588（越低越好）。不能合成一条单人口收益曲线。HiREST 人评表 8 的规划布局评分为 4.69，最终视频评分为 3.61，是不同对象的两列，不是同一指标的前后变化；正文另称规划侧最高 4.51，并写 4.51→3.61，与表 8 不一致，不采用该差值。多场景状态不等硬物理一致，图像标注适配也不意味着基础模型无视频训练。Ch24 不把可读计划或多次扩散串接批准为稳定渲染。

### [LaVie v1](https://arxiv.org/html/2309.15103v1)

§§3–4、5.5/Fig. 9、§6：基座视频扩散加入时间 self-attention + RoPE，另有插值和超分级联。对比在视频上调全 U-Net、只调时间层和图像/视频联合微调；Fig. 9 的概念混合保存主要是定性对照，不能用不同底座的 FVD 表反推联合训练单独贡献，也不是 RoPE 和数据配比的完全因果隔离。作者明确多主体和手部仍失败；级联、训练数据和每阶段生成成本均计费。Ch24 保既有的时间模块、训练分布和时空消费分责，不补默认混合比。

## 5. 缺口与下一步

- 本窗终态保留项：arXiv 的 25/364 之外缺原续页及完整 Cross/Replacement；以同期原榜、邮件或具名带版本公告定点重开。各机构缺档只在取得 §2 相应同期目录、具名作者正文或等价发布记录时重开；不扩大 Mistral 周频范围，不用于正面证据、不进入 Books、不支持无遗漏断言。
- 本窗终态保留项：两份 Meta PDF 当前可读，但缺 09-27 当日线上文档快照，不能支持当日逐表披露；Instruct 的早期 README 与较晚上传不能证明本窗权重匿名可取。遇同期 PDF、匿名分发实证或带时区作者公告时重开相应 §4 项。暂停来源只由用户授权重开。
- 本窗终态保留项：[LLMCarbon v1](https://arxiv.org/abs/2309.14393v1) 的公告最早界与 DOI 可发现最晚界跨北京日，不计候选、不进入 Books。只有同期公告原榜或能确定首次匿名公开的原件才重开该条；时间链见 [DISCOVERY](../_sources/daily-20230928/DISCOVERY.md#arxiv-具名补查与停止点)。

## 6. 复核

复核者：Codex（原 12 项报告证据与来源），Euler（新增 10 项及 Ch30 实际写后）；不复签各自执笔的段落。

结论：通过

- 原 12 项复核分开 Mistral 首方基座公告、配置和 Instruct 权重公开；Meta 页支持机构日期与摘要，当前 PDF 的字节或编译时钟不能代历史版本。Ulysses 核两次交换及 1.3B 收敛切片；FP8 通过率属软件模拟，Fact-RLHF 的同规模对照落在三个不同指标，Attention 只给诊断；核 InternLM 池化接口、RankVicuna top-20/top-100 与有限格式率、ConPET 路由反侧，以及三套 Qwen 修订的静态消费条件。QA-LoRA 只采用可表达偏移的代数边界，不签通过整数打包或核函数。
- 新十项的确版日期与受限证据均核；VideoDirectorGPT 评分先按规划布局和最终视频分列，再标作者正文数值冲突，不计算虚假的同指标落差。Ch30 实际段落及前后文由 Euler 独立通过，标记唯一。
- 来源分层抽核首 25 行与具名 DOI、HF 末页、llama.cpp 主线日期及代表排除。综述、任务专属控制、视口预测和设备设想不攀升为模型机制；对生成检测只核固定人口的评价边界。未恢复的历史档不签覆盖。V3 结构校验通过。
