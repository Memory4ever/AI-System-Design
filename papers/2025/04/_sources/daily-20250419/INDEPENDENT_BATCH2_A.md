# 2025-04-19 第二批前八项独立回执

复核者：Feynman，本批作者稿非作者。只核 [BATCH2_EVIDENCE.md](BATCH2_EVIDENCE.md) 中 #17/#29/#43/#46/#80/#105/#136/#162 的当窗身份、准入、必要证据及 Books；不签其余批次或日报，不重做已签事项。书章为只读，未跑代码或复现实验。

## 原榜与准入

独立解析 [04-18 官方 CS New 原榜回放](https://web.archive.org/web/20250418051633id_/https://arxiv.org/list/cs/new)的本机原档 `/private/tmp/aisd-author-0419-cs-raw`，SHA-256 `eaecd4ddc3640c26be66910335057845ee19dda9d93a77151bb74c61bd3c7338`。八个序号都在 Friday, 18 April 2025 的 New 段，原榜实际 HTML 链如下，均 v1。公告归属为北京时间 04-18；捕获 05:16:33Z 仅证明当时可见。#17/#29 的较早提交记录不推翻公告事实，#17 的 v2 已在窗外，不拿来补 v1。只核具名身份，不扩榜。

八项均同意 `2+2+2=6`、标准必要审阅；#29 仅增加防御测量的必要核验，不核攻击通道、载荷、参数、代码。各项 Books 均为**仅报告**，不是排除候选，也不表示书稿已改。

## 分项证据与 Books

### #17 RAG Fairness

[v1 HTML §§IV–V/Tables III–IV](https://arxiv.org/html/2504.12323v1#S4.T3)及[完整 v1 PDF §§5.2、6.1–6.3/Table 6](https://arxiv.org/pdf/2504.12323v1#page=7)。同意以检索来源、retriever 与 reader 联动产生的双向偏差为准入。CrowS-Pairs 1,000 个所选样本测刻板印象同意率，另用 CRAG 测效用。WebPage/BM25 对无检索，Llama3-8B overall 0.059→0.152，70B 0.059→0.033；后者使用 INT4，不可归因于参数数目或划通用 8B 阈值。Wikipedia/Mistral-7B 无检索/BM25/Contriever 是 0.335/0.320/0.356。FairFT 用 reader 对指定回答的概率定义文档分布来训练 Contriever；FairFilter 在已检索文档上做选择。完整 PDF Table 6 还给出 Mistral/WebPage/Contriever 上 FairFilter 的反侧：overall 0.396→0.426，utility 都为 0.197；相同协议下 Llama3-8B/BM25 可为 0.152→0.043、utility 0.246→0.247。保留两侧，不将自身评分器或阈值当独立公平真值，完整检索、训练、滤选与回归均计费。

**Books 通过：仅报告。** [Ch76 `AGENT-RAG` 的候选、证据及 reader 实际可见输入](../../../../../books/part-07-agent/76-rag.md#L43)、[Ch66 `PLATFORM-EVALUATION-SYSTEM` 的群组与效用分账](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L256)已说清约束；新增的是具名工作点。保作者原两类基线，建议正文同时带一个 Table 6 失败例，不称滤选普遍改善。

### #29 Detecting Modification of Black-Box LLMs

[v1 §4 Tables 7–8](https://arxiv.org/html/2504.12335v1#S4.T7)，只取 §§4–5 对同／不同服务输出的统计对照、Figs. 3–4 以及 §7 的代表性限制。固定测试输入、收集样本，对输出特征的经验分布做 K–S 比较，适合防御回归预警。以 GPT-2 perplexity 为读数，Table 7 列样本量 11,000 的同模型切样五组均未拒绝，p 为 0.230–0.897；Table 8 列 22,000 的四个选定模型对都拒绝，不能当与 Table 7 等样本量的实测灵敏度或误报率。Figs. 3–4 明示特征、样本量与多重检验切点影响。p 值不是模型身份或变化的后验概率；拒绝只说明该测量分布不相容，不能区分权重、模板、采样、配置或线上流量，未拒绝也不是等价。全部重复采样、特征计算和线上回归计费。

**Books 通过：仅报告。** [Ch66 对象／协议身份及分层检查](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L49)与[重复条件和扰动条件必须分验](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L527)已给边界。仅作为特定离线环境下的输出漂移信号，不是认证或归因。

### #43 Hidden MoE Collaboration

[v1 §§3–4、5.1–5.2/Table 1/Figs. 8–9](https://arxiv.org/html/2504.12359v1#S5)：把多 token 的路由权重聚到句，层级稀疏字典拟合联合模式，再按贡献移除原子并更新静态 expert mask。句级统计不保证同 token 共选，更不证明因果互补。DeepSeek 在同 25% expert 剪枝下，CAEP 的六项平均 0.612，高于 SEER-MoE 0.5872、GEM 0.5870，但 WinoGrande 0.635 低于 GEM 的 0.649；Phi 的按域 50% 剪枝在另外的模型及任务人口出现跨域损失，不并成同一控制。采集路由、拟合、重写及回归计费；未验证同延迟或精确损失上界。

**Books 通过：仅报告。** [Ch21 `MODEL-MOE` 的共选非因果](../../../../../books/part-02-model/21-moe.md#L653)和[静态裁剪不等实际调用同比减少](../../../../../books/part-02-model/21-moe.md#L890)已覆盖验收原则。字典是具名排序方案，所测均分不改变一般裁剪优先级。

### #46 DMM

[v1 §§3.3–3.5、4.1–4.4/Table 2](https://arxiv.org/html/2504.12364v1#S4.T2)。训练时按风格身份对应 teacher，风格 embedding 调制单 student UNet，推理不是换入 teacher checkpoint 或直接插值权重。4→8 两条均从同一四风格 checkpoint 接续：旧风格的对角 FID 无约束 21.0/23.9/26.7/18.5，冻结旧合并模型提供约束后 9.7/9.8/9.6/9.8；新风格第五项 9.7→9.9，第七项 9.7→9.8，不说所有风格都改善。FID 比较的是 student 与对应 teacher 在同风格提示下的生成分布，不是全部提示保真；原作者每批 5k 图、COCO val 提示。主 SDv1.5 蒸馏上报 16 A100、约 32 GPU-days，另计 teacher、合成数据及后续训练，单学生推理不等全费净省。

**Books 通过：仅报告。** 实际相邻对照是 [Ch24 `MULTIMODAL-GENERATIVE-PARADIGMS` L1515 多 teacher 同 student 的选路、共享权重串扰与代价](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L1515)，不是草稿 L1505。保此次冻结旧模型的局部 FID 成对证据，不另设长期规则。

### #80 D2FT

[v1 §§II-A–D、III、IV-A/E](https://arxiv.org/html/2504.12471v1#S4.SS5)及[精确 v1 PDF](https://arxiv.org/pdf/2504.12471v1)的表题及相邻表。ViT-small 的一个 attention head 加 FFN 子块组成 subnet，按设备预算和贡献估计为微批选择 full/forward-only/shortcut；先控制设备预算，再分辨优先更新与保留前向。LoRA 与相应 QKV 共置并只更新 adapter，参数冻结不等于不需要相关反传。Stanford Cars batch 25 分五个微批，每 subnet 保一个 full；其余从 0 到 4 个 forward-only，表中 top-1 77.2→79.2%，原 full 配方归一估算成本 20→52%。通信估计另依赖等形状，计时锚是单 subnet 处理 batch，不是多机训练步/墙钟。IV-F 中两级方案 89.7% 和 Max 标度 89.8% 接近，不把它说成每种基线都胜。

**必修引用**：上述 77.2→79.2 归 **Table IX（Forward-Pass effectiveness）**，§IV-E 正文误引 X，HTML 把两个表放进同一容器；PDF 明确区分，真正 Table X 是两级调度对比。保数字与分数。**Books 通过：仅报告**，[Ch36 `TRAIN-DISTRIBUTED-TRAINING` 区分分片语义、计算与通信](../../../../../books/part-04-training-system/36-distributed-training.md#L14)已有承载；受限视觉负载改变的是哪些微批实际训练，不能把局部成本代理迁成 LLM 通用调度规则。

### #105 Knowledge Update Playground

[v1 §§3、4.1、5/Tables 5–7](https://arxiv.org/html/2504.12523v1#S5.T7)。CPT 读基座自己生成的实体描述片段，推理另先回忆；是旧知识的代理而非权重真值或独立证据。“更新 vs 干扰项”和“更新 vs 包含旧事实”分开，不能凭直接识别认证间接推理。间接 list 不明示实体，报告的 CPT 分支又接受约 4.2K 直接 QA 的 SFT；Table 7 的 LLaMA/Mistral Ours 为 0.8%/1.8% 蕴含新事实、83.2%/78.5% 蕴含旧事实，Mistral 的 Re+CoT 新事实 3.0% 仍高于 Ours。RAG 使用实际检索段落时，**答案蕴含**旧事实为 66.2%；提供真值段落的 oracle 仍为 25.5%，答案蕴含新事实为 69.6%。这些都是输出判定，不是检索命中率或独立人审；oracle 也不可当作可部署的检索器。训练/回忆/检索、判分和回归的费用不可互替。

**Books 通过：仅报告。** [Ch28 `TRAIN-PRETRAINING` 的时序更新与旧知识回归](../../../../../books/part-04-training-system/28-pretraining.md#L150)、[Ch76 检索命中、证据采用和旧新冲突](../../../../../books/part-07-agent/76-rag.md#L1097)分管这两层。结果不足以认证基座自产 memory 是可复用的新训练配方。

### #136 Prior Distribution

[v1 §§3.3–3.4、4.1–4.3/Table 1](https://arxiv.org/html/2504.12585v1#S4.T1)、App. A/C。缺真实输入的提示只取 prior proxy，logit-lens 是秩相关；按答案划分训练/验证后，三个生成任务的 probe 报告降到近零，随机拆高分不能证明答案可可靠解码。受监督 LoRA 是行为干预，不是 probe，可能教入新技能。Counting 验证列为原始 11.5%、跨层 LoRA 37.5%、择优单层 LoRA 72.3%，表中原样报告标准误；层选择不当作预注册或通用。App. A 的直接 unigram 方向消融不提供稳定改善。探针、选层、额外标注/训练和留出行为回归另计。

**必修措辞**：“全模微调”改清楚为“跨层 LoRA 适配（不是全参数微调）”；Appendix C 明示作用于 attention/MLP 的 LoRA。**Books 通过：仅报告**，[Ch66 探针读出与监督权限](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L544)、[探针与真实行为分报](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L701)已有承载；不能用一个择优层位证明通用因果位置。

### #162 Hierarchical Synthetic Data

[v1 §§3.2、4.1–4.4/Tables 1、2、7](https://arxiv.org/html/2504.12637v1#S4.T7)。在局部文档链上加入跨文档取题与重访，再配 180K→350K→650K→1M 的 RoPE/SFT 课程；数据量、长度和位置都变。Table 7 两文档 180K 的同类 QA 固定数量 59.45 vs 随机数量 58.51，不拆成 1M 单因素效果。Table 1 的 InfiniteBench 约 100K 输入设置，180K 检查点 59.45→1M 检查点 54.80；Table 2 LongBench 1M 检查点 46.42 低于原基座 48.11。两表去掉代码任务，不拼进 RULER；1M 续训 52.5h，不把作者对反退的多机解释当消融。§3.2/§4.2 的 N2、N3 标号互换，但 9 道历史 diverse 与每个选中旧文档 3 道重访 hierarchical 的含义一致；保任务/数量，不照抄冲突符号。数据生成、多阶段训练和真实长文验证均计费。

**Books 通过：仅报告。** [Ch22 `MODEL-LONG-CONTEXT` 的位置缩放、适配与长短任务分别核验](../../../../../books/part-02-model/22-long-context.md#L229)已承担长期约束。本项为特定合成 QA 与 staged scaling 的互补证据，不是自由文本 1M 的能力或服务吞吐保证。

## 交接

八项准入、所述必要证据的窄结论及 Books 处置均通过。#80 正文表号、#136 LoRA 范围须按上面两条同步后再投影标准完成；#46 如投影 Books 比差，请用实际 Ch24 L1515。#17 的过滤反侧与 #162 的长度反侧可直接同步。不代签本日或其它批次。
