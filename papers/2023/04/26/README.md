# Daily Research — 2023-04-26

**规范：** V3
**窗口：** 2023-04-25 ～ 2023-04-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T09:41:00+08:00

## 1. 结论

当窗 11 项首次证据或官方发布、两项同家族重要修订均已核确版并通过整日独立复核。FSDP 预取可能挤占可复用缓冲；Pipeline MoE 替代 all-to-all 仍需组内完整输入和归约；端侧扩散的卷积变换省算量却可能增加权重内存。两项修订分别厘清 ICL 理想模型的待答输入假设与 GPU 共置的新负载对照，不改原版归属。FSDP 的在途分配诊断已整合进 Ch39 并通过独立写后复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 原 1492 条，本窗一项 [ChatGPT 数据设置原文](https://openai.com/index/new-ways-to-manage-your-data-in-chatgpt/)；旧 Research 精确 CDX 空。 | 已检查 | 明示 News 切片与具名正文，不代旧 Research 全档。 |
| SRC-ANTHROPIC | [旧 Research](https://www.anthropic.com/research)精确 200/CDX 无原件。 | 受阻 | 缺当窗可读页面或具名相关技术发布。 |
| SRC-GOOGLE-AI | [定日 Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-24T16%3A00%3A00Z&published-max=2023-04-25T16%3A00%3A00Z&max-results=50)为空；LayerNAS 博文原 PDT 时刻转 BJT 落次日，技术正文按本窗 arXiv New；端侧 Blog 亦窗外。 | 受阻 | 旧 DeepMind／Google Research 论文档未恢复，Atom 不代它们。 |
| SRC-META-AI | 旧 FAIR 论文目录精确 CDX 空，定点恢复 [SSL Cookbook 官方说明](https://ai.meta.com/blog/self-supervised-learning-practical-guide/)及[确版题摘](https://arxiv.org/abs/2304.12210v1)。 | 受阻 | 具名实践综述已筛，不代旧目录。 |
| SRC-QWEN | [官方项目](https://qwenlm.github.io/)精确日档索引空。 | 受阻 | 缺当窗具名原件。 |
| SRC-DEEPSEEK | [官方首页](https://www.deepseek.com/)精确日档索引空。 | 受阻 | 缺可读历史原件。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)精确日档索引空。 | 受阻 | 非机构零发布证明。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未查。 | 受阻 | 只在明确解除暂停后重开。 |
| SRC-ZAI | [ChatGLM-6B 主支 REST](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-04-24T16%3A00%3A00Z&until=2023-04-25T15%3A59%3A59Z&per_page=100)六条确版补丁：社区目录或 README 链接，无本体变更。 | 受阻 | 不代旧 Research 或第三方原发。 |
| SRC-BYTEDANCE-SEED | [US 官方 2023 年论文目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)11/11 无下页，原 PublishDate 转本窗无项；US 博客年档无项。 | 已检查 | 只限现有官方目录。 |
| SRC-BAIDU-ERNIE | [ERNIE develop 日期 REST](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-04-24T16%3A00%3A00Z&until=2023-04-25T15%3A59%3A59Z&per_page=100)200/空，旧文心技术博客精确 CDX 空。 | 受阻 | 缺官方相关历史技术正文。 |
| SRC-XIAOMI-MIMO | [小米 2025 Q1 原披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)首代公开在 2025-04。 | 不适用 | 仅指 MiMo。 |
| SRC-MINIMAX | [官方英文](https://www.minimax.io/blog)与[中文](https://www.minimaxi.com/blog)精确日级 CDX 空。 | 受阻 | 缺可读技术档或当窗具名材料。 |
| SRC-ARXIV | [04-25 09:48:18Z 实际三栏](https://web.archive.org/web/20230425094818/https://arxiv.org/list/cs/new) 909 主项，New 506/Cross 73/Replacements 330，按 12 类模型、训练并行、端侧推理、检索/规划及生成/动作主题筛查；同日 DOI 只支持身份/登记边界。 | 已检查 | 原榜不是 909 项逐篇审阅。 |

[具名入口、页数、停止依据及独立校准对象](../_sources/daily-20230426/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [PyTorch FSDP](https://arxiv.org/abs/2304.11277v1) | 2023-04-25 | 展开通信与 allocator 交错，可用分配重试决定要不要限流；2+3+3=8 | 深入完成 | 整合：`TRAIN-ZERO` [Ch39](../../../../books/part-04-training-system/39-zero.md#fsdp-与-zero-的关系)，[独立 POST](../_sources/daily-20230426/FSDP_POST_INDEPENDENT.md)通过。 |
| [Pipeline MoE](https://arxiv.org/abs/2304.11414v1) | 2023-04-25 | 把专家分配到 TP 域，以组内已复制输入进行本地索引、输出归约；2+3+2=7 | 深入完成 | 已有覆盖：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md#expert-parallelism-为什么需要-all-to-all)已有复制后本地索引和归约替代目标路由；这里是输入已复制、输出全归约的有限变体。 |
| [端侧 GPU 扩散](https://arxiv.org/abs/2304.11267v1) | 2023-04-25 | 按 GPU 预算选融合和卷积变换，实测算时和额外状态；2+3+2=7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)的融合/物化与低乘法变换的中间态、带宽取舍；本例不证明使用 TensorRT。 |
| [WizardLM](https://arxiv.org/abs/2304.12244v1) | 2023-04-25 | 扩难度和长尾覆盖再混合 SFT，有人评与模型判分不同证据；2+2+2=6 | 标准完成 | 仅报告：基础素材、造数总量与复杂度共同变化，不把该配方写成通用最优。 |
| [LLM+P](https://arxiv.org/abs/2304.11477v1) | 2023-04-25 | 在固定形式域下分离语言实例翻译与符号求解；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md)的符号 domain/problem 分离、解验证与真实执行分权。 |
| [ChatGPT 当时的数据选择](https://openai.com/index/new-ways-to-manage-your-data-in-chatgpt/) | 2023-04-25 | 将历史可见性、训练许可和滥用检查留存分开；2+2+2=6 | 深入完成 | 仅报告：当时公开的用户契约，不采用未披露后端机制、未来 Business 或现行条款。 |
| [LayerNAS](https://arxiv.org/abs/2304.11517v1) | 2023-04-25 | 搜索按层、按预算分桶，成立依赖前缀可延伸；2+2+2=6 | 标准完成 | 仅报告：条件化的 CNN 搜索实例和代理指标，不改变 Transformer 层设计或实际设备度量。 |
| [GACER](https://arxiv.org/abs/2304.11745v1) | 2023-04-25 | 算子合法 batch 拆分与跨图同步点共同调度；2+2+2=6 | 标准完成 | 仅报告：固定组合的 batch 作业，不作在线排队、公平性或 LLM SLO 保证。 |
| [LaMP](https://arxiv.org/abs/2304.11406v1) | 2023-04-25 | 用同任务、同基座比较无画像和定长选取用户历史；2+2+2=6 | 标准完成 | 仅报告：评测条件的有限拆分，不决定用户身份、读取权限或部署中的应有画像。 |
| [AutoNeRF](https://arxiv.org/abs/2304.11241v1) | 2023-04-25 | 采集的视角/障碍覆盖与四类消费者的最优代理不同；2+1+2=5 | 标准完成 | 仅报告：静态、模拟采集和重建消融，不采用作真实动作条件世界模型。 |
| [视觉与触觉视频预测](https://arxiv.org/abs/2304.11193v1) | 2023-04-25 | 同外观物体的预测读入接触观测，并测试部署输入换成无接触；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#视觉不可观测的接触状态需要独立-sensor-provenance)区分真实触觉证据与预测、模拟和实际结果。 |
| [GPU 共置分析 v3](https://arxiv.org/abs/2209.06018v3) | 2023-04-25 | 补推荐+视觉共置和软件栈条件，v2 已有混合视觉；重要修订，不重复评分 | 深入完成 | 仅报告：A100 配置与软件敏感性；Ch63 已有区分 SM 份额与实际共享争用，不能用该表改写隔离。 |
| [潜在意图理论 v2](https://arxiv.org/abs/2304.09960v2) | 2023-04-25 | 命题 3 新显式待答输入歧义，上界文字有条件缺口；重要修订，不重复评分 | 深入完成 | 仅报告：原理论条件的版本纠错，不成为真实 LM 推理机制或无条件新上界。 |

## 4. 证据与知识整合

### [PyTorch FSDP](https://arxiv.org/abs/2304.11277v1)

2022 [PyTorch 1.11 prototype](https://pytorch.org/blog/introducing-pytorch-fully-sharded-data-parallel-api/)已发布分片机制；本次审 [v1 §3.3–3.4、§4.2–4.3、§5.3](https://arxiv.org/html/2304.11277v1#S3.SS4) 的工程增量。按模块将参数打平、对原张量暴露视图，通信 stream 申请全参缓冲、计算 stream 仍占着上一缓冲时不能早复用。CPU 提交太快可引发 allocator retry；论文实现限制至多两个在途 AllGather 以换取缓冲复用，并非越早预取越好。Fig. 6c 用各配置最大可行 batch，原报 T5 部分至 5 倍、RegNet 无增益、DeepViT 约 5% 额外成本；不是等 batch 通用倍率。Fig. 7 的 BF16/A100 大模型吞吐另有 activation 重算、网络与 batch，不能当 ZeRO 同条件对照。验收看重试数、active/reserved、参数到达等待及整步耗时。书稿只采定性反侧和诊断，见 [Ch39 实写](../../../../books/part-04-training-system/39-zero.md#fsdp-与-zero-的关系)及[独立 PRE](../_sources/daily-20230426/FSDP_PRE_INDEPENDENT.md)。

### [Pipeline MoE](https://arxiv.org/abs/2304.11414v1)

v1 §3.3/Fig. 4：前一块 all-reduce 后 TP ranks 已见同样 embeddings 与路由次序，索引取本 rank 的专家输入，输出回原序再在组内 AllReduce；背后仍有输出、反传与 gate 同步，跨节点 PP 仍传数据。§4 Table 2 的 6.7B、32 V100，PPMoE 2708 vs 较快 DPMoE 2147 tokens/s/GPU，但布局、ZeRO、容量限制和自适应 microbatch 不同；143B 还比较 128 对 256 卡。本次验证通信路径可行，不归因于单一 collective 或证明同等训练效果。现有 Ch21 已含复制换目标交换、合并流量与拓扑的取舍；此处不另把同原理写成新章。

### [端侧 GPU 扩散](https://arxiv.org/abs/2304.11267v1)

v1 §3–4/Table 1–2：分开融合归约/矩阵乘，只有适配寄存器的 d=40 用 FlashAttention，其余用部分融合 softmax；Winograd 选有限层和 tile，权重及误差另计。SD1.4 的 S23 Ultra/Adreno 740 512² 单次 U-Net 基线 1098 ms，逐累积到 525 ms，权重由 1640 到 2093 MB；增加 Winograd 那一步由 660 到 525 ms，中间 tensor 80 到 84 MB。iPhone 14 Pro Max/A16 同表是另一个设备，1554→1043 ms。S23 20 次去噪的文本到解码图 <12 秒是另一读数，原版未用 int8；不能与后来博客的 SD1.5 混合，亦非任意分辨率、质量配平或长期热稳态/SLO。

### [WizardLM](https://arxiv.org/abs/2304.12244v1)

v1 §3–4：从 Alpaca 52K 起四轮扩深/扩广，回复生成和失败过滤后混原始与新样本，造出 250K，另采 70K 做比较用的 LLaMA 7B SFT。对照对 Alpaca 换同族回复模型减少一处混杂，但标签人口、难度和编辑仍共同变化，且有 8×V100、3 epoch 和 API 生成成本。§4.4 是 218 条、10 名标注者盲比的局部主题评估，§4.5 的难度曲线由 ChatGPT 打分，不合成人评总体优越。04-25 BJT [作者仓原快照](https://web.archive.org/web/20230425145811id_/https://github.com/nlpxucan/WizardLM)保证当天可见身份，不把仓演示等同训练复现。

### [LLM+P](https://arxiv.org/abs/2304.11477v1)

v1 §3.3/§5 Table 1：强假设是专家预给该领域动作的前提/效果；语言模型只写当前 PDDL problem，求解器取已有域的符号计划，再另译文本。受测 text-davinci-003、每域 20 个生成问题、三次搜索；良性 Blocksworld 行中不带例的 LLM+P 0、加例 56.7±2.9，Grippers 行为 0→95。已知域的求解正确性只针对实际送入的形式实例，不代输入语义、真实动作前提或执行权限；计模型与搜索、失败处理而非只报有效解。Ch79 已有固定 domain、问题翻译与独立环境终验。

### [ChatGPT 当时的数据选择](https://openai.com/index/new-ways-to-manage-your-data-in-chatgpt/)

原发布在 BJT 04-25 15:00（News RSS 原 07:00 GMT）。发布者分别说明：关闭历史后的新聊天不出现在历史栏、不用于训练改进；仍暂留 30 日，只按滥用监测需要审阅，之后删除。导出是另一功能，ChatGPT Business 只是当时计划。原件支持当日用户条款，不足以验证日志分流、实际清除、隔离架构、历史数据追溯或现行政策；没有将 30 日写入工程知识作为通用规则。

### [LayerNAS](https://arxiv.org/abs/2304.11517v1)

v1 §4/Appendix E：用可累加代价标桶，逐层重扩桶内较佳前缀，复杂度只计给定桶数、每层候选和层数；同代价下当前更好必须代表使用相同后继仍较好，残差通道约束原生会破坏，作者先搜索共享通道宽度。§5.1 ImageNet 试验 H=100、每桶保三项，5 epoch 是代理，入选另训 500 epoch；Table 4 的 NATS-Bench size CIFAR100 测试 0.7064，而直接按最佳测试选择是 0.7086，不是搜索出全局最优。MAdds 不代真实性能，CV 源有限；官方次日 BJT 新闻不重计。

### [GACER](https://arxiv.org/abs/2304.11745v1)

v1 §4/§5 Fig. 7：针对数组依赖允许的算子切 batch、拼回输出，另用同步点切模型 DAG 各子段；交替搜索，两个动作都引入开销，同步也可能让 GPU 等 CPU。五组静态共置对 CuDNN-Seq 报 1.37–1.66×，原表还比较原生 Streams、单一时间/空间变体。Table 4 对 R34+LSTM+BST 100 轮 0.88 s、10000 轮 90 s，不能忽略调优费用或外推即时请求、LLM token 级 SLO。

### [LaMP](https://arxiv.org/abs/2304.11406v1)

v1 §2/§4 同任务分别保存输入、正确目标及已给的该用户参考集合；同 FlanT5-base 可比较不用画像、随机、BM25、Contriever 和另调配置。Table 2 引文选择 test 0.518（无）/0.598（随机 k=1）/0.649（BM25）/0.688（Contriever）；评分任务随机 k=1 的 MAE 0.284，反劣于无画像的 0.275。受题内参考人口、512-token 上限和训练设置约束；不能由某切片提升授权读取个人信息，不能宣称 v1 有新版时序/未见用户分割、杜绝泄漏或每种画像普胜。

### [AutoNeRF](https://arxiv.org/abs/2304.11241v1)

v1 §§4–5 比 Gibson 模拟的 frontier 与模块化探索，对后者分别奖励地图空间、障碍、语义或视角覆盖；静态 NeRF 从已采轨迹拟合。Table 2 frontier vs 障碍覆盖 PSNR 19.75/25.56，但同几种策略中地图 occupancy recall 最好是视角（77.0），PointGoal 成功最高是覆盖（39.5），位姿收敛最高是语义（23.0）；同一个采集代理不能共签不同消费者。Table 6 只报筛过的相关、每个场景 20 个点，不能证明唯一因果，也不是动态转移或真实部署。

### [视觉与触觉视频预测](https://arxiv.org/abs/2304.11193v1)

v1 §§IV–VI、Table III；良性桌面推物，用外观相同而局部摩擦不同的物体，在动作和图像之外读指尖触觉。有只条件化的 SVG-TE，也有各自预测视觉和触觉、融合信息的 SPOTS。困难子集中 SPOTS-small 第五步像素 MAE 0.0110，视觉 SVG 0.0129；以平均无接触信号代替真实触觉后 SPOTS-small 0.0135，不能声称还保原收益。替代改变输入分布，不是独立因果全识别；只有受测接触后预测/图像误差，无控制精度、安全或普遍状态可观测保证。

### [GPU 共置分析 v3](https://arxiv.org/abs/2209.06018v3)

[v2 §4.4/Figs. 11–12](https://arxiv.org/html/2209.06018v2#S4.SS4)已有不同尺寸的 vision 共置，固定 MIG 小任务结束后资源不自动转给大任务。[v3 新 §4.5/Table 3](https://arxiv.org/html/2209.06018v3#S4.SS5)是推荐+ResNet152：单 A100，MPS 5.57/1.10h vs 独跑 5.36/1.05h（两边各约 +4%，同时推进），MIG 为共享显存的 compute instances；按 102400 迭代块加验证与按 epoch 两口径，不能混称单任务加速。§5.2 CUDA 11.6/PyTorch 1.13 与 CUDA 11.7/PyTorch 2.0 的复测改变相对排序，作者另查主要关联框架版本，不作任意运行时结论。

### [潜在意图理论 v2](https://arxiv.org/abs/2304.09960v2)

直接核 [v1 命题 3](https://arxiv.org/html/2304.09960v1#Thmprop3)与 [v2 命题 3 式 (8) 和 Appendix E](https://arxiv.org/html/2304.09960v2#Thmprop3)。后者在原提示/示例因子外增待答输入的歧义与归一项，最终最大值界幂次相应由 m+1 到 m+2；要用后一界，最大量必须也覆盖待答输入，近旁文字仍只列提示和示例。因此保这条条件，非无条件纠错或真实 LLM 的可测保证；原受控匹配样本也不验证这项指数。原 v1 日期不动。

代表性排除：职业资格考试是固定题库表现，不认证新的模型机制；Graph-ToolFormer 重述图调用示例，未出现新真实发布、主表或接口；Meta SSL 文章是同族综述，不按博客和论文重复。见[当日筛选记录](../_sources/daily-20230426/DISCOVERY.md)。

## 5. 缺口与下一步

- 本窗无可执行待办。FSDP [独立 PRE](../_sources/daily-20230426/FSDP_PRE_INDEPENDENT.md)及[实际 POST](../_sources/daily-20230426/FSDP_POST_INDEPENDENT.md)均已通过。
- **本窗终态保留项：** §2 精确索引空的机构日档与已查来源未覆盖的直接研究原件，不用于正面证据、Books 或无遗漏断言。取得明确目标入口的可读取日档或带日期具名原材料，才定点重开受影响分支，不重扫整份宽榜；Hunyuan 仅用户明确解除暂停后可检查。

## 6. 复核

复核者：主协调（非本日报作者，未写 Ch39 段）

结论：通过

[整日独立回执](../_sources/daily-20230426/FINAL_INDEPENDENT.md)实核当窗原榜、第一方公告、13 项候选及修订的关键原证、具名排除、Ch39 实际 POST 和 §5 终态隔离。未把 909 个原榜位置当作逐篇审阅量。V3 报告校验通过。
