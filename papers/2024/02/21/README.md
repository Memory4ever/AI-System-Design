# Daily Research — 2024-02-21

**规范：** V3
**窗口：** 2024-02-20 ～ 2024-02-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T13:27:48+08:00

## 1. 结论

当窗 76 个候选逐项审阅和独立复核通过：34 项指向现有 Books，38 项仅留报告，四项整合均已独立核实实际写入。首批 ULD 的概率形状监督和 Statistical Induction 的固定边际对照各落一段；Conformal 的特定评价协议只留报告。来源范围和外部保留见 §2、§5，不能把验收写成来源无遗漏。

[第二批证据回执](../_sources/daily-20240221/INDEPENDENT_EVIDENCE_SECOND.md)覆盖四项首发、七项重要修订；本稿已按回执修正 Language-Codec 沿用的 encoder 结构，以及 Bayesian PEFT 的估计与评价人口、曲率样本数实验和公式采用边界。Ch22 与 Ch30 各按窄写前落一段，两处[独立写后通过](../_sources/daily-20240221/INDEPENDENT_BOOKS_POST.md#第二批写后复核)，局部写权均已释放。修订不迁母事件日期：ScreenAI 换评价人口后不能横比同名分数，RoCo 的新 Zephyr 对照不是旧表改位置后又做了一次实验。

llama.cpp 三项按当窗公开主线合入记账。健康端点的 200 不再等于有空槽；共用格式器从模型元数据选择模板，但不实现任意 Jinja；SYCL 的量化 matvec 提交共用化不增加算子支持。三项[独立工程证据通过](../_sources/daily-20240221/INDEPENDENT_ENGINEERING_EVIDENCE.md)，已有 Books 覆盖，不写新段；只核版本化静态证据，未运行服务或 GPU。

[第三批 A 组](../_sources/daily-20240221/INDEPENDENT_TOPIC_EVIDENCE_A.md)的 22 个 New 已有独立证据和 Books 判断（4 项深入、18 项标准）；LaCo 剪枝率、MoRAL 评价人口、纯微调编辑证据位置和 Persona Drift 分母均已修正并回查。两个同模型投机分支各自绑定适配后的验证目标；同源自评分上升不能替代外部质量读数。

RiC v2 的当窗纠错改变资源口径：MODPO 基线在该比较中按偏好配置训练，不是单一模型；不改 margin objective，也没有新增实测。母事件补作一次家族评分，保留 02-16 首公开日期。

补交的 30 个 New 经分组独立复核：固定 latent 只说明相应交互块的复杂度；更强教师的监督基线可能逆转对反馈训练的解释；检索命中、短证据交付与读出正确性分别验。该组未写 Books。

## 2. 来源覆盖

[发现记录](../_sources/daily-20240221/DISCOVERY.md)保存精确回放及原件定位。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research 02-18 与 02-20 19:37Z 两端原件同 SHA；顶栏 Sora 窗前；状态机器时间越过右界 | 已检查 | 不覆盖瞬时撤稿 |
| SRC-ANTHROPIC | 已核当前 Research 入口、Newsroom 日期邻接 02-16～02-29、官方域模型/Agent/可靠性 02-18～02-23；可核替代范围无本窗新项 | 受阻 | 同期 Research 全档未返；只以同窗原档或带首公开日期的官方技术原件重开其独有部分，替代范围不代全档 |
| SRC-GOOGLE-AI | DeepMind p6、Google Research 历史 p8–9 与 Gemini 日期；编译条目旧稿、LMPC 去重 | 已检查 | 不把目录收录日当新版本；ScreenAI 另按 arXiv 修订 |
| SRC-META-AI | 当窗 Research curated 原件，历史 Blog 与官方 p8，NLP 代表项核日期 | 已检查 | Research 为 curated，不作同期全论文索引 |
| SRC-QWEN | 当窗博客原件到 Qwen1.5（02-04）及旧文章，补 Publication | 已检查 | 无本窗新条目 |
| SRC-DEEPSEEK | 官网邻窗快照为入口壳；现行 News 与 LLM/Coder release、DeepSeekMath 原项目定点核对 | 受阻 | 需当窗历史 Research 或可定日技术原件；不阻滞独立工作 |
| SRC-MOONSHOT | 当窗 Kimi 快照仅应用壳；Platform Blog、官方仓库已核，组织 API 限流 | 受阻 | 需同期技术索引或作者原件 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不扫描 | 受阻 | 仅用户明确恢复重开 |
| SRC-ZAI | 当前 Research、发布索引、ChatGLM-Math 原仓与同期日期关键词 | 受阻 | 需官方历史 Research 或可定日技术原件 |
| SRC-BYTEDANCE-SEED | 2024 官方 API 论文/博客中英均走到终页；英文论文实返 47/52、中文论文缺可用字段，博客两语种只见同两条；可见切片按机器日期无落窗 | 受阻 | 终页不覆盖未返对象；当窗终态保留，须实际补回的分页实体或可定当窗首公开的官方原件才定点重开 |
| SRC-BAIDU-ERNIE | 技术博客壳、现行 ERNIE Releases 和旧通告定点检查 | 受阻 | 需同期文章索引或可定日的模型/系统发布 |
| SRC-XIAOMI-MIMO | [2025Q1 小米披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 确认 2025-04 才引入 MiMo | 不适用 | 本窗来源尚未存在 |
| SRC-MINIMAX | 中英文官网、原仓组织、Agent 技术博客和官方域日期搜索 | 受阻 | 需同期技术档或可定日原报告 |
| SRC-ARXIV | 05:15:15 UTC 精确原榜三段 749/71/486，单页 1–1306；模型/训练/评估/多模态/推理/系统/Agent 主题及明显修订信号补查；第三批 A 组 22 个 New、补交的 30 个 New 和 R1300 逐版本对位 | 已检查 | [来源与代表排除抽检](../_sources/daily-20240221/INDEPENDENT_SOURCE_EXCLUSIONS.md)不表示全榜逐篇验收 |
| SRC-LLAMA-CPP | 主线实际时间筛定 14 个提交；[#5594/#5593/#5502 独立工程证据](../_sources/daily-20240221/INDEPENDENT_ENGINEERING_EVIDENCE.md)已核正式正文与最终差分；#5604 仅构建打包 | 已检查 | 主线合入不等于首公开、发布版本或运行证据；普通排除属来源抽检，不重开三项证据 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Conformal Factuality](https://arxiv.org/html/2402.10978v1) | 2024-02-20 | 在可校准的输出集合内用更弱断言换整体覆盖；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [弱化与请求级边际风险](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从-raw-score-到可定位可校准的-claim-sensor) |
| [Statistical Induction Heads](https://arxiv.org/html/2402.11004v1) | 2024-02-20 | 分离 ICL 边际和转移统计及从捷径转移的条件；2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-SELF-ATTENTION` [Ch14 两层构造后](../../../../books/part-02-model/14-self-attention.md#L221)补固定边际的后继诊断，[独立写后通过](../_sources/daily-20240221/INDEPENDENT_BOOKS_POST.md) |
| [Self-Judge](https://arxiv.org/html/2402.11253v1) | 2024-02-20 | 同一初始 checkpoint 的当前策略与冻结 reference 分别采样和构造成对标签；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DPO` [冻结参考、同源伪偏好与独立验收](../../../../books/part-04-training-system/34-dpo.md#多轮-dpo-的-reference-需要保留-policy-lineage) |
| [OneBit](https://arxiv.org/html/2402.11295v1) | 2024-02-20 | 分解初始化及蒸馏恢复 1-bit 权重精度，必须计训练成本；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [QAT 与部署格式、kernel 分开](../../../../books/part-05-inference-system/49-tensorrt-llm.md#ptq-与-qat-是产物形成方式不是两类推理-kernel) |
| [LoRA-Flow](https://arxiv.org/html/2402.11455v1) | 2024-02-20 | 随 token/layer 对既有 adapter 输出动态加权；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-LORA` [输入相关 gate 与运行分支分账](../../../../books/part-04-training-system/30-lora.md#从静态-adapter-到输入相关容量与专家) |
| [BGE Landmark Embedding](https://arxiv.org/html/2402.11573v1) | 2024-02-20 | 联合编码邻接文本，按句提取 landmark 做细粒度检索；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [编码时语境与原文引用边界](../../../../books/part-07-agent/76-rag.md#L186) |
| [ULD v1](https://arxiv.org/html/2402.12030v1) | 2024-02-20 | 不同词表按概率秩进行辅助监督，不是对齐 token 事件；2 + 2 + 2 = 6 | 深入完成 | 整合：`MODEL-TOKENIZER` [Ch11 事件投影之后](../../../../books/part-02-model/11-tokenizer.md#L309)补概率形状监督及退路，[独立写后通过](../_sources/daily-20240221/INDEPENDENT_BOOKS_POST.md) |
| [WKVQuant v1](https://arxiv.org/html/2402.12065v1) | 2024-02-20 | 权重计量与过去 KV 低精度联合评估；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [现算精度与历史存储分开](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L1542) |
| [MARS v1](https://arxiv.org/html/2402.11756v1) | 2024-02-20 | 开放回答的置信评分由等权长度归一改为问题相关的语义重要性加权；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [语义单位与校准职责](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从-raw-score-到可定位可校准的-claim-sensor) |
| [Extensible Embedding v1](https://arxiv.org/html/2402.11577v1) | 2024-02-20 | 让冻结 reader 同时读旧压缩表示和当块原 token，按工作集预算选择压缩率；2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 静态与流式交接](../../../../books/part-02-model/22-long-context.md#L635)，[独立写后通过](../_sources/daily-20240221/INDEPENDENT_BOOKS_POST.md#第二批写后复核) |
| [Language-Codec v1](https://arxiv.org/pdf/2402.12208v1) | 2024-02-20 | codec 不能仅为全码本重建优化，还须验证下游实际预测的码层；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [音频码数、重建与消费分验](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L843) |
| [Bayesian PEFT v1](https://arxiv.org/pdf/2402.12220v1) | 2024-02-20 | 在合成权重增量上使用旧任务曲率，比较对角与 Kronecker 而非独立限制 LoRA 因子；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-LORA` [Ch30 同坐标下的曲率近似](../../../../books/part-04-training-system/30-lora.md#L1302)，[独立写后通过](../_sources/daily-20240221/INDEPENDENT_BOOKS_POST.md#第二批写后复核) |
| [Sequoia v1](https://arxiv.org/html/2402.12374v1) | 2024-02-20 | 树验证正确性、预计推进量、硬件最优的深度及大小分别验；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [目标分布和实测成本分开](../../../../books/part-05-inference-system/48-speculative-decoding.md#L157)，旧实测只作实例 |
| [ScreenAI v2](https://arxiv.org/html/2402.04615v2) | 2024-02-20 | 重要修订：更新两份评价人口及其数值，母事件定位见 §4；本窗不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [评测资产身份与切片](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#dataset-是受治理的评估资产) |
| [RoCo v2](https://arxiv.org/html/2402.06262v2) | 2024-02-20 | 重要修订：增加 Zephyr 分块淘汰与 prompt 编码切片；母事件已审，不重复评分 | 深入完成 | 仅报告：新增配置证据，旧表模型归属与速度测量协议不能作为书中性能结论 |
| [OWL v2](https://arxiv.org/html/2310.05175v2) | 2024-02-20 | 重要修订：层分配扩至 N:M、结构裁剪与混合精度，母事件补核见 §4，本窗不重复评分 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [表示、粒度和执行路径分开](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从表示压缩到可执行路径) |
| [INTERS v2](https://arxiv.org/html/2401.06532v2) | 2024-02-20 | 重要修订：增加 pointwise/pairwise/listwise 的匹配任务对照；母事件已审，不重复评分 | 深入完成 | 仅报告：有限基准上的重排协议对照，不能推出全局排序最优 |
| [MoE-LLaVA v3](https://arxiv.org/html/2401.15947v3) | 2024-02-20 | 重要修订：新增使用相同两阶段数据次序的 dense 对照；母事件已审，不重复评分 | 深入完成 | 仅报告：训练阶段解释被收窄，不批准普适专家或推理开销结论 |
| [CRAG v2](https://arxiv.org/html/2401.15884v2) | 2024-02-20 | 重要修订：PopQA 去网页内容选择的一个生成器格改值；母事件已审，不重复评分 | 深入完成 | 已有覆盖：`AGENT-RAG` [证据交付、消费和实际评价分责](../../../../books/part-07-agent/76-rag.md#先拆开证据交付实际消费与评价人口) |
| [EASYTOOL v2](https://arxiv.org/html/2401.06201v2) | 2024-02-20 | 重要修订：新增派生说明对候选检索的正反差值；母事件已审，不重复评分 | 深入完成 | 仅报告：NDCG 不是执行成功、权限或净成本 |
| [Rewards-in-Context v2](https://arxiv.org/pdf/2402.10207v2#page=2) | 2024-02-20 | 重要修订（R1300 资源口径纠错）：MODPO 训练模型数 1→M；母事件首次必要审阅见 §4，本修订不重复评分 | 深入完成 | 已有覆盖：`TRAIN-RLHF` [条件化与按权重单训的资源分责](../../../../books/part-04-training-system/31-rlhf.md#L465)；具体表格勘误仅报告 |
| [llama.cpp #5594：健康探针不代表槽位准入](https://github.com/ggml-org/llama.cpp/commit/c0a8c6db371cb3e4379900867b948879f5842201) | 2024-02-20T15:48:19+08:00 | 主线合入：服务就绪和槽位空闲的状态码纠错；3 + 2 + 1 = 6 | 深入完成 | 已有覆盖：`PLATFORM-KSERVE` [探针只证明其覆盖的资格](../../../../books/part-06-ai-infrastructure/61-kserve.md#readiness-不是进程存活)；历史 API 转换仅报告 |
| [llama.cpp #5593：共享 chat formatter 与模板来源](https://github.com/ggml-org/llama.cpp/commit/9c405c9f9a7cfd23511fd6b2de05dc72481119b4) | 2024-02-20T22:58:27+08:00 | 主线合入：同一 chat 请求结构下，实际模型输入的 formatter 和默认选择却变更；3 + 2 + 1 = 6 | 深入完成 | 已有覆盖：`MODEL-TOKENIZER` [模板、checkpoint 和输入一致性](../../../../books/part-02-model/11-tokenizer.md#L579)；具体优先级仅报告 |
| [llama.cpp #5502：SYCL 量化 matvec 的两道资格判断](https://github.com/ggml-org/llama.cpp/commit/b9111bd209c7b11b0592450a6ed2e0ca545b2c84) | 2024-02-20T15:01:25+08:00 | 主线合入：既有 SYCL 量化 matvec 提交共用化，算子资格与执行分支仍有限；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [存储格式与运行资格分验](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从表示压缩到可执行路径)，不新增 SYCL 流程 |
| [Momentor v1](https://arxiv.org/html/2402.11435v1) | 2024-02-20 | 跨模态输入增加连续时标，另验片段起止而非只做视频 QA；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有高重叠阈值对照，但未单独证极短片段或任意精度 |
| [When Do LLMs Need Retrieval Augmentation? v1](https://arxiv.org/html/2402.11457v1) | 2024-02-20 | 修正主体自报置信后试验何时检索，分证据质量和正确率；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [闭卷可答与检回净效用分验](../../../../books/part-07-agent/76-rag.md#L2206) |
| [SlimPLM v1](https://arxiv.org/html/2402.12052v1) | 2024-02-20 | 分离小代理猜答、检索必要性判断和改写，大模型只作一次正式回答；2 + 2 + 2 = 6 | 标准完成 | 仅报告：代理答得对只是触发标签，不能替主模型或证据效用验收 |
| [FlexLoRA v1](https://arxiv.org/html/2402.11505v1) | 2024-02-20 | 同一基座按完整增量聚合，再按各客户端预算截秩；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-LORA` [完整增量聚合、异构秩与真实通信](../../../../books/part-04-training-system/30-lora.md#联邦与个性化先定义聚合对象再核通信) |
| [LongAgent v1](https://arxiv.org/html/2402.11550v1) | 2024-02-20 | 分块局部 reader 加重新交付原块处理冲突，不改基础模型原生窗口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：多 Reader 协调的合成工作点，不授原生 128K 或证据无遗漏 |
| [Zeroth-Order Fine-Tuning Benchmark v1](https://arxiv.org/html/2402.11592v1) | 2024-02-20 | 拆开零阶峰值内存、单步与到目标质量的总预算；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [多次前向与一阶回退的费用](../../../../books/part-04-training-system/28-pretraining.md#L762) |
| [Relative Preference Optimization v1](https://arxiv.org/html/2402.10958v1) | 2024-02-20 | 按提示距离重配跨 prompt 偏好对，改变监督人口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：跨题奖励可比性和相似权重方向未闭 |
| [Persona Drift v1](https://arxiv.org/html/2402.10962v1) | 2024-02-20 | 固定回合 probe 把普通角色持续性与通用表现分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成角色及近似能力配平，不授真实用户或权限结论 |
| [GLoRe v1](https://arxiv.org/html/2402.10963v1) | 2024-02-20 | 用同一学生从前缀继续采样的结局近似可修复性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部标签依赖续写策略，不能当过程真值 |
| [Pure Fine-Tuning for Model Editing v1](https://arxiv.org/html/2402.11078v1) | 2024-02-20 | 只监督编辑目标并用释义和旧事实补保持约束；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-SFT` [编辑命中、旧行为与真实生成分验](../../../../books/part-04-training-system/29-sft.md#从低-loss-到知识编辑先拆开读取与写入) |
| [Sequential Model Editing Evaluation v1](https://arxiv.org/html/2402.11122v1) | 2024-02-20 | 分测本轮命中、历次保持、释义迁移和未编辑通用能力；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-SFT` [当前编辑、历史编辑、未编辑任务分开](../../../../books/part-04-training-system/29-sft.md#从低-loss-到知识编辑先拆开读取与写入) |
| [PANDA Answer Correctness v1](https://arxiv.org/html/2402.11161v1) | 2024-02-20 | 人工判定规范条件化 token 重合代理，评委可改变 QA 排序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：语义裁决的轻量近似，不把评委读数当 QA 真值 |
| [Dissecting Human and LLM Preferences v1](https://arxiv.org/html/2402.11296v1) | 2024-02-20 | 在同一对响应上分解人类与模型评委的属性关联；2 + 2 + 2 = 6 | 标准完成 | 仅报告：筛选会话上的属性关联，不能授操纵、因果或人工替代 |
| [LaCo v1](https://arxiv.org/html/2402.11187v1) | 2024-02-20 | 把相邻同形层的参数差折入保留层，再用原模型表示筛候选；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [层裁剪产物、代理与执行分验](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L226) |
| [MoRAL v1](https://arxiv.org/html/2402.11260v1) | 2024-02-20 | 冻结 FFN 上路由低秩专家，分验新知识与旧能力；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-LORA` [专家池与共享状态的保持成本](../../../../books/part-04-training-system/30-lora.md#continual-lora-需要把-program-memory-与共享权重分开) |
| [AgentOptimizer v1](https://arxiv.org/html/2402.11359v1) | 2024-02-20 | 离线任务上评估工具资产更新，回归拒绝与独立测试分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [工具产物与独立执行验收](../../../../books/part-07-agent/78-tool-calling.md#L217) |
| [POVID v1](https://arxiv.org/html/2402.11411v1) | 2024-02-20 | 在视觉偏好监督中分辨文本负例与不充分视觉条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部训练消融，不证明视觉捷径已经因果移除 |
| [Visual In-Context Learning v1](https://arxiv.org/html/2402.11574v1) | 2024-02-20 | 将检回的视觉示例改成任务相关文字表示，查询仍保原图；2 + 2 + 2 = 6 | 标准完成 | 仅报告：静态分类、示例表示和长度未完全配平 |
| [Speculative Streaming v1](https://arxiv.org/html/2402.11131v1) | 2024-02-20 | 多流预测未来位置，同次前向核上一轮、为下一轮提议；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [重训后 target、提交与预算分验](../../../../books/part-05-inference-system/48-speculative-decoding.md#同模型窗口复用仍要重新核验-proposal) |
| [SPACE v1](https://arxiv.org/html/2402.11809v1) | 2024-02-20 | 半自回归微调后交错放置草稿与下一轮提议槽；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [并行槽、采样资格与目标提交](../../../../books/part-05-inference-system/48-speculative-decoding.md#L309) |
| [Perils of Self-Feedback v1](https://arxiv.org/html/2402.11436v1) | 2024-02-20 | 同源反馈能提高自评分而非独立质量；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-RLHF` [来源代理与独立效标](../../../../books/part-04-training-system/31-rlhf.md#L1022) |
| [Planning-Aware / SimPlan v1](https://arxiv.org/html/2402.11489v1) | 2024-02-20 | 分验状态转移、可行行动与目标次序，再用显式状态更新测搜索；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`AGENT-PLANNING` [合法候选、执行状态与验收分开](../../../../books/part-07-agent/79-planning.md#L92) |
| [LoRETTA v1](https://arxiv.org/html/2402.11417v1) | 2024-02-20 | 张量列车压缩独立适配分支或重参数化权重增量，两种可训练规模与质量取舍不同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch30 的训练容量与部署形状分责不变，增量是有限形状下的替代参数化 |
| [OptEx v1](https://arxiv.org/html/2402.11427v1) | 2024-02-20 | 用历史梯度代理外推多个参数点，改变串行更新和并行真梯度的分工；3 + 2 + 2 = 7 | 深入完成 | 仅报告：有串行迭代与理论证据，缺目标训练负载的墙钟和总预算 |
| [Softmax ICL v1](https://arxiv.org/html/2402.11639v1) | 2024-02-20 | 在受限回归族中预训练选择注意半径，训练与使用时的平滑性失配可使同族任务退步；2 + 2 + 3 = 7 | 深入完成 | 仅报告：定理只约束该 ICL 估计器，不能替 Ch14 的通用注意结论 |
| [Head-wise Shareable Attention v1](https://arxiv.org/html/2402.11819v1) | 2024-02-20 | 按 head 绑定投影权重并比较训练后共享与直接共享；2 + 2 + 2 = 6 | 标准完成 | 仅报告：权重身份不自动赋予 KV 共享资格，暂无后端实测增量 |
| [DB-LLM v1](https://arxiv.org/html/2402.11960v1) | 2024-02-20 | 两个二值权重分量及偏差感知蒸馏分别改变表示和恢复；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [表示、位宽与执行路径分账](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从表示压缩到可执行路径) |
| [BiXT v1](https://arxiv.org/html/2402.12138v1) | 2024-02-20 | 复用一个 token–latent 相似度矩阵，两方向归一化并更新各自状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定 latent 的感知设计，不代自回归长窗或全网络加速 |
| [FiT v1](https://arxiv.org/html/2402.12376v1) | 2024-02-20 | 保留长宽比的裁剪替代，将像素预算、有效 token 和位置外推分开试验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定生成设置的画布与位置证据，不写为不限形状的运行保证 |
| [Competition of Mechanisms v1](https://arxiv.org/html/2402.11655v1) | 2024-02-20 | 分开事实与上下文信号的中间贡献和最终选择，限防御解释；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控模板与对数值读出，不建立一般事实判决或可操作规避 |
| [ConflictingQA v1](https://arxiv.org/html/2402.11782v1) | 2024-02-20 | 竞争证据的选择、孤立可信度与人评不能互换，限防御聚合；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [读到证据与实际消费分验](../../../../books/part-07-agent/76-rag.md#先拆开证据交付实际消费与评价人口) |
| [Attention Distillation in RAG v1](https://arxiv.org/html/2402.11794v1) | 2024-02-20 | 检索器学习 reader 的注意力代理，结果依赖 teacher 先具备任务能力；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 teacher/检索器的训练对照，注意力不代因果消费 |
| [Symbolic Multi-Step Mechanisms v1](https://arxiv.org/html/2402.11917v1) | 2024-02-20 | 用分长度的干预补探针，区分短路径和寄存 token 假说；2 + 2 + 3 = 7 | 深入完成 | 仅报告：合成树、受测模型的组合机制，不外推到任意推理 |
| [COMEDY v1](https://arxiv.org/html/2402.11975v1) | 2024-02-20 | 把会话级压缩再汇总给生成器，压缩与检索历史是不同交付合同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：人工会话质量不证明逐事实保存、访问或删除资格 |
| [NLG Criteria v1](https://arxiv.org/html/2402.12055v1) | 2024-02-20 | 拆评委维度串扰与整体相关性，只作防御聚合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：绑定评价量表、人群、维度和独立人评，不纳干预方法 |
| [Meta Ranking v1](https://arxiv.org/html/2402.12146v1) | 2024-02-20 | 用锚集把单答案判别改为相对次序信号，并独立验触发转交；2 + 2 + 2 = 6 | 标准完成 | 仅报告：锚与人群依赖的排序非风险标定，API token 是局部账 |
| [Browse and Concentrate v1](https://arxiv.org/html/2402.12195v1) | 2024-02-20 | 先浏览输入再按跨图状态重读单图，分条件消融与训练开销；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部多图设置，不以联合差额授通用净速或纯条件因果 |
| [LoRA Ensembles v1](https://arxiv.org/html/2402.12264v1) | 2024-02-20 | 区分预测不确定性与成员分歧，验证软分数并不总能分离训练域；2 + 2 + 2 = 6 | 标准完成 | 仅报告：多选首 token 的特定验证人口，不作单请求风险保证 |
| [Explain then Rank v1](https://arxiv.org/html/2402.12276v1) | 2024-02-20 | 把解释当作校准输入，并把相对排序与绝对分值刻度分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两个离线排序集，不授解释忠实或线上点击校准 |
| [Critical Evaluation of AI Feedback v1](https://arxiv.org/html/2402.12366v1) | 2024-02-20 | 更强教师等强对照改变 RLAIF 相对 SFT 的解释；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-RLHF` [监督来源、代理评委与独立效标](../../../../books/part-04-training-system/31-rlhf.md#L1022) |
| [RetPO v1](https://arxiv.org/html/2402.11827v1) | 2024-02-20 | 用特定检索器的有效结果监督查询改写；2 + 2 + 2 = 6 | 标准完成 | 仅报告：检索器偏好不代表证据真实性或回答净效用 |
| [Revisiting KD v1](https://arxiv.org/html/2402.11890v1) | 2024-02-20 | 按 token 难度拆目标词和非目标词监督，复核大教师退化；3 + 2 + 2 = 7 | 深入完成 | 仅报告：有限学生/教师组合的分布与目标函数反证，不写为通用教师选型 |
| [Learning to Edit v1](https://arxiv.org/html/2402.11905v1) | 2024-02-20 | 离线学习识别外部修改的作用域，在线读证据而非把每次编辑写入权重；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-SFT` [编辑读写、范围与旧行为分验](../../../../books/part-04-training-system/29-sft.md#从低-loss-到知识编辑先拆开读取与写入) |
| [DLMA v1](https://arxiv.org/html/2402.11907v1) | 2024-02-20 | 自生成样本的自评分与外部代理/独立人评分验，限防御聚合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：评价人口不匹配，不能授独立验收或安全动力学 |
| [CoCo-Agent v1](https://arxiv.org/html/2402.11941v1) | 2024-02-20 | 离线动作类别与参数/目标分责，比较布局与历史信息；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线标签正确不代表授权、运行或外部副作用 |
| [PrivateLoRA v1](https://arxiv.org/html/2402.11989v1) | 2024-02-20 | 防御性地比较生成效用、训练稳定性和隐私指标，不以单值代三者；2 + 1 + 2 = 5 | 标准完成 | 仅报告：经验结果不等匿名证明或正式差分隐私 |
| [Model Tailor v1](https://arxiv.org/pdf/2402.12048v1) | 2024-02-20 | 微调后选择保留的更新并作局部损失补偿；2 + 2 + 3 = 7 | 深入完成 | 仅报告：参数差与局部代理不是旧分布保证，未验真实存储或任意兼容 |
| [BIDER v1](https://arxiv.org/html/2402.12174v1) | 2024-02-20 | 将已检回证据压成特定 reader 可消费的短载荷，分别核任务质量和总费；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [证据交付与消费分验](../../../../books/part-07-agent/76-rag.md#先拆开证据交付实际消费与评价人口) |
| [AnyGPT v1](https://arxiv.org/html/2402.12226v1) | 2024-02-20 | 同一离散序列承载多模态，但编码率、解码器和验收仍分模态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：共同序列格式不等共同质量尺度或统一成本 |
| [FFN Keys vs Values v1](https://arxiv.org/html/2402.12233v1) | 2024-02-20 | FFN 两侧更新的编辑与 LoRA 成果分验，防止把组件名字误作知识地址；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限编辑与适配对照，不认证读取事实或跨域优势 |
| [WorldCoder v1](https://arxiv.org/html/2402.12275v1) | 2024-02-20 | 把可查询的转移和奖励交给规划器，分观察一致与未见转移，限普通模拟；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [模拟状态的用途及真实执行边界](../../../../books/part-07-agent/81-workflow.md#L1081) |
| [Adaptive Skeleton Graph Decoding v1](https://arxiv.org/html/2402.12280v1) | 2024-02-20 | 解耦图节点依赖、按节点选模型、节点内 token 投机；2 + 2 + 2 = 6 | 标准完成 | 仅报告：图层优化改变生成路径和质量，不能复用 token 等价性保证 |

## 4. 证据与知识整合

### [Conformal Factuality](https://arxiv.org/html/2402.10978v1)

**深入，§§3–5（含 §5.1）、§6.1.3、Fig. 4、Table 1、Limitations。** 把参考真回答能蕴含的弱输出当作通过事件；固定蕴含关系和弱化族，递增阈值只删低分子命题，使仍能支持弱输出的可能真回答集合嵌套扩张。用 held-out 分位数校准的，是全份保留输出被参考蕴含的边际概率，要求校准与新样本可交换，且集合中的参考确实蕴含拟发布的输出；不是对每题、每组、每条原断言或一个固定小校准集的条件保证。作者每个 FActScore、NQ、MATH 数据集取前 50 个输入人工标 GPT-4 输出，四类标签中 factual/subjective 作 entailed，unverifiable/false 作否；这个操作性参考不能等同完整事实库。Fig. 4 中 FActScore 的频次评分约 25%→80% 要只保留约一半断言；MATH 的表例删掉错误项后仅留下未做完的解法。分解、评分（频次分支需额外生成）、标签与校准都付费；迁移时重校并另验必答项。Ch66 已有[弱化后的蕴含复核](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从-raw-score-到可定位可校准的-claim-sensor)及[嵌套删减、请求级边际风险和再生成失效](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L6584)；不是逐 span 分数取得输出级保证。按独立复核，整份保留输出被参考蕴含这一具体布尔事件只留本报告，不新增书写。

### [Statistical Induction Heads](https://arxiv.org/html/2402.11004v1)

**深入，§§2–3.2、Figs. 3/4(a)、App. A Cor. A.2、App. B 分布。** 每条序列先抽转移矩阵（默认各行 Dirichlet），从自己的平稳分布开始；一元预测只估边际频率，二元按当前状态数后继并加先验，有限样本时不是直接知道转移矩阵。Fig. 3 用预测分布到两基线的 KL 而非只用 loss 平台识别先接近一元、后接近二元；对二状态改变矩阵分布，使对称矩阵共享均匀平稳分布，消除可用边际信号，Fig. 4(a) 平台明显缩短。Cor. A.2 只在两层最小模型、指定初始化与近初始化的一步梯度中解释位置权重不再偏向快捷坐标，不是所有两层优化的全程证明；更高阶任务、自然语料未由该控制覆盖。代价是另外生成受控任务、计算两个基线并做跨 checkpoint 读出。按[独立 PRE](../_sources/daily-20240221/INDEPENDENT_EVIDENCE_FIRST.md#两处可写差额)，Ch14 已在两层构造后增加[固定单 token 边际、保留转移差异的诊断](../../../../books/part-02-model/14-self-attention.md#L221)，[独立写后通过](../_sources/daily-20240221/INDEPENDENT_BOOKS_POST.md)。

### [Self-Judge](https://arxiv.org/html/2402.11253v1)

**标准，§§3.1–3.3、4、5.1/Table 1、5.2、App. A.3。** JSFT 混合回答监督与成对偏好监督；两角色同源初始化，但训练中由当前策略出两答，冻结的 reference 以换序模板判 pair、兼作 DPO 归一参考，不是随更新同步重训 judge。推理 tournament 同参数做两角色，仍有多回答及成对调用。LLaMA-2-7B 的 HH-Helpful（人类训练标签）和 UltraFeedback（模型训练标签）对比离线 DPO、RSO 等；Table 1 的 AlpacaEval、VicunaEval、MT-Bench 均由 GPT-4 评，报告的胜率/得分优于该组对照，不是生成结果独立人评，也非等耗时；参数占用不能代训练峰值、采样/换序打分、原偏好标签与最终独立评估。Ch34 已具体保留冻结 reference、同源反馈共错与候选分布改变后的重验；换成生成式二选一在本记录作实例，不增书。

### [OneBit](https://arxiv.org/html/2402.11295v1)

**标准，§§3.2–3.4、4.1–4.2/Table 2、5.1/5.3、Limitations、App. A.2/A.6。** 线性层为 sign 矩阵加两个 FP16 输入/输出尺度向量及后置归一；SVID 用全精度权重的符号与绝对值低秩分解来初始化，随后 KD/QAT，不是一次打包转换。原作者 A100、FP16 训练，蒸馏 50 epoch、2048-token 片段；例如 OPT-1.3B 的 WikiText2 PPL 25.42（OneBit）比 42.43（OmniQuant）好，仍差于 14.63（FP16），量化 baseline 的校准/训练并非等预算。§5 的尺寸/效率不能替代真实服务并发、activation、归一及解包成本；v1 未做激活量化。Ch49 已明确 QAT、scale/格式和实际执行分责，特定 1-bit 配方只留报告。

### [LoRA-Flow](https://arxiv.org/html/2402.11455v1)

**标准，§§3.1–3.3 Eq. (5–6)、4.1/Table 1、6.1/Table 3、§9。** 每步每层的输入隐藏态生成带 bias 的融合权重，层内各适配点共用；bias 可出负值，融合的是完整 LoRA 输出而非 A/B 因子，分支可用不同 rank。LoRA-Hub 和 LoRA-Flow 消费每任务相同 200 条经人工核译训练样本；Llama-2-7B 的 MGSM 平均在静态 Hub/逐层 Flow 为 28.7/37.6，比较也改变了融合算法，不能把总差额全归门控。Table 3 在同家方法内，module-level 平均 35.6 低于 layer-level 37.6，西语反而 42.4 高于 42.0。更小 gate 不减所需分支驻留、计算、融合训练/搜索成本；没有服务净速或任意领域迁移保证。Ch30 已含 token 条件加权既有增量、不能静态 merge、活跃分支和成本的判断，本实例不用覆盖现有取舍。

### [BGE Landmark Embedding](https://arxiv.org/html/2402.11573v1)

**标准，§§3.2–3.4、4.1–4.3/Tables 2–4。** 句后 landmark 从共享因果上下文取表示，超出 encoder 窗口才滑窗，索引仍按句。位置加权训练让选中边界后可取本句与若干前邻句作为原文，向量命中不是支持证明。六个 LongBench QA 切片，表列相同 2,190 token 的句检索口径下，LLaMA-2-7B-chat 4K 的 E5-Mistral→landmark 平均 30.4→32.5；ChatGPT-3.5-turbo 16K 为 40.1→42.1，但 MuSiQue 31.1→29.5。对照没有固定 encoder 训练/结构；位置消融也随取邻方案改变，不能把总差额都归单一因素。7B/32K encoder 多阶段训练（8×A100 40GB）、长窗编码、按句索引和扩展后实际读取都付费。Ch76 已承载先语境编码后细粒度索引、局部竞争反退与原 span 权威边界；句后特殊符号保留为实现实例。

### [ULD v1](https://arxiv.org/html/2402.12030v1)

**标准并加深差额，§§2.4、3.2–3.3/Eq. (4–5)、4、5/Table 2、Limitations、§11。** 两侧各自分词并对相同任务文本各自前向，只在两序列共有的序号范围比较；词表大小差用补零，再分别把 softmax 概率降序排列对比秩位绝对差，和 student 文本交叉熵一起训练。尤其相同序号可能已有不同文本前缀，相同秩位不表示同一个事件；不能传递精确 token 对应或保证复现教师分布。与同样的 teacher 生成文本监督比，Llama→OPT-350M 的 SQuAD F1 70.78→72.97，FairytaleQA BERTScore 33.78→33.03；不把作者对训练稳定性的解释当作损失已经隔离了全部替代因素。需要教师生成和分布前向、词表概率排序、学生训练（§11 BF16/4×A100 80GB），只给文本的黑盒不够。按[独立 PRE](../_sources/daily-20240221/INDEPENDENT_EVIDENCE_FIRST.md#两处可写差额)，Ch11 已在精确事件投影后补[概率形状监督与回退条件](../../../../books/part-02-model/11-tokenizer.md#L309)，[独立写后通过](../_sources/daily-20240221/INDEPENDENT_BOOKS_POST.md)。

### [WKVQuant v1](https://arxiv.org/html/2402.12065v1)

**标准，§§3.2–3.5/Figs. 5–6、4.1–4.4/Tables 2–7。** Prefill attention 使用本次未量化 KV；decode 只对缓存历史走反量化，当前 token 的 KV 保原精度供当步计算，随后才进入低位缓存。二维分组同时考虑 token 与 channel 方向，跨块重构用后续块输出的 MAE 来校准，不只对当前块拟合。LLaMA-2-7B 五项长文本平均 FP16 34.69、GPTQ W4 34.71、OmniQuant† W4KV4 31.34、WKVQuant W4KV4 34.48；不是每项都恢复，CRR 消融中 TriviaQA 84.60→84.11。Table 7 的 4.3→3.5 GB（该模型 batch 1、len 2048、W4→W4KV4）是 LLMViewer 分析，非实机请求吞吐；校准、分组元数据、高精度当前路径与历史反量化都付费。Ch45 已具体承载历史低位/当前高精度和消费者成本，Ch49 已分重构/执行两个门；不为该特定组合加重复段。

### [MARS v1](https://arxiv.org/html/2402.11756v1)

**标准，§§3.2–3.3、4.1–4.4/Tables 1–3、§6、App. D。** 混合等权长度归一与依问题和完整回答的短语权重，短语权重分给其 token 再聚合条件概率；一个额外的重要性模型，不是短语本身的真值。只采用闭卷 TriviaQA/NaturalQA/WebQA。Table 1 以 GPT-3.5-turbo 判对错，TriviaQA Llama2-7B 单回答 Confidence AUROC 70.18→75.06，使用多样本聚类的 SE 81.10→82.22；是同类评分器加权前后的比较，不能把单样本和多样本方法当等预算。Table 3 将短语权重全给置信度最高 token 的版本反退（同模型 Confidence 69.92），不授普遍提升；AUROC 不给逐题概率校准或阈值放行。另计重要性前向、候选生成以及 SE 的 NLI；只取非临床切片。Ch66 已区分局部语义风险信号、排序/概率校准与外部真值门，具体评分模型只作为实例。

### [Extensible Embedding v1](https://arxiv.org/html/2402.11577v1)

**深入，§2/Figs. 1–2、§3/Tables 1–3。** Causal embedder 逐块读原文，从上下文化输出按缩放间隔取代表；下游读旧块连续表示和当前块原 token。训练用两趟自回归，第一趟制备压缩表示，第二趟按块预测原 token，使每段不只为末尾一个答案贡献监督；LLaMA-2-7B-chat reader 冻结，仍要用 8×A800 训练由前八层初始化的 embedder。4K reader 的多文档均分 22.60→26.92，MultiFieldQA 36.80→33.90；LongBench 按样本选缩放以装进 4K，不是固定压缩率的保真控制。Table 3 单 A800-80G、100 次 forward 预测末 512 token、缩放 32；32K online/offline 为 21.59/15.79 GB 与 1.57/0.12s，offline 不计预制，非自由生成或在线吞吐。[Ch22 新段](../../../../books/part-02-model/22-long-context.md#L635)按[窄写前](../_sources/daily-20240221/INDEPENDENT_EVIDENCE_SECOND.md#两处写前通过的窄位置)补静态已知原文和未到达的会话历史的不同生产者、按预算选择已制备表示密度的条件、同表示重复访问才有摊销；旧适配版本、细节或预算不匹配时保原文或较轻压缩。[独立写后通过](../_sources/daily-20240221/INDEPENDENT_BOOKS_POST.md#第二批写后复核)。

### [Language-Codec v1](https://arxiv.org/pdf/2402.12208v1)

**标准，§§3.2–3.3/Fig. 1、4.1–4.5/Tables 1–3、§6。** 普通 RVQ 首级易承担过多细节，本版重新分配首级与残差级的表示负担。Fig. 1 与 §3.2 中 encoder 沿用 Encodec 的结构，并非证明复用同一套冻结权重；换的是 decoder 的上采样，量化与训练数据也有变化，不能把重建差异归给量化一项。Table 1 LibriTTS Test-Clean 同 3.0 kbps／四级时，Language-Codec 与 SpeechTokenizer 的 UTMOS 3.5443/3.5632，存在基线占优；Table 2 两组下游 WER 局部只从 4.3 到 4.2、或同为 3.1，不把听感代理、重建质量和下游内容可懂性合并。§4.4 报告超过四级后预测准确率下降，不能由较多码本的重建提升推出更易生成。分别算编码训练、下游适配、码本分辨率/码率及解码；不用个体样例、身份指标或复现用途。Ch23 已覆盖减少语言模型消费的码层仍须匹配解码器，并分验重建和下游质量；本比较保留为普通音频受限实例。

### [Bayesian PEFT v1](https://arxiv.org/pdf/2402.12220v1)

**深入，§III Eq. (4–11)、§IV/Tables I–III，仅语言模型。** 在初始权重附近，用旧任务曲率的二次近似惩罚 LoRA 合成的权重位移，而不是分别惩罚两因子；L2-SP 用各向同性近似，EWC 只保对角，KFAC 保留层内因子近似的交互而非完整 Hessian；EKFAC 另作特征基修正。按文中 `W` 是输出维×输入维、两侧因子分别作用于相应轴的约定，Eq. (9–10) 印出的转置乘法在非方形权重上形状不闭合；只采用设计和作者报告的对照，不照作运行公式，也不代作者重建实现。

主对照为 OPT-350M/1.3B，Q/V rank 16、3 epoch、单 RTX3090、5 seeds，各任务和方法各扫 λ，不是等正则强度或等墙钟。旧 Pile 取 20,000 个样本估计曲率，另留 2,000 个样本评价旧切片。Table I OPT-350M MNLI 无正则→KFAC 新任务 83.33%→84.21%、旧切片 PPL 523.7→17.24，仍高于原模型 15.40；OPT-1.3B 同任务 EWC 87.78%/11.72 对 KFAC 87.76%/11.45，不是两项都更好。Table III 另扫 20,000/2,000/200/20 个**曲率估计**样本，表内 2,000 不是上述评价人口；只用 20 个样本时，OPT-350M 的 KFAC 84.47%/21.39 对对角 EWC 83.59%/18.63，新任务分数高但旧 PPL 更坏。旧数据访问、估计/驻留、调参与训练都付费。[Ch30 新段](../../../../books/part-04-training-system/30-lora.md#L1302)只补同坐标下三种近似的代价、回退和分别验收，[独立写后通过](../_sources/daily-20240221/INDEPENDENT_BOOKS_POST.md#第二批写后复核)；不授零遗忘或通用 KFAC 最优。

### [Sequoia v1](https://arxiv.org/html/2402.12374v1)

**深入，§§3–4/Tables 3–4、Fig. 5、App. C。** 拆开基于位置接受率寻找最大预期推进量的树、给定 proposal 树的目标分布验证、实际搜索硬件大小和深度。验证逐层按当时 proposal 接受，已拒子节点不再抽；draft 的支持耗尽才对未尝试项改用另一 proposal，target 的残余质量须与实际 proposal 共同更新，不能仅剪节点继续沿用旧概率；结论是给定采样和精确条件分布的等价，不是逐 token 重放。规模界另有接受率衰减假设。Fig. 5a 固定 verifier 比树，5b 固定树比验证路径；Table 3 A100/Vicuna-33B/SL1.3B 硬件选型 2.37×/4.41 token 每步，固定 256 节点 1.72×/5.30；更多推进未赢墙钟。额外 draft、mask/CUDA Graph、验证/测时及调优都计入，后续纠错的 L40 数值不采，亦无生产 SLO。Ch48 已有条件概率和残余管理、实际推进与草稿/验证分开量；保具体树优化与旧硬件读数为可复查实例。

### [ScreenAI v2](https://arxiv.org/html/2402.04615v2)

**重要修订，深入。** [v1](https://arxiv.org/html/2402.04615v1#S2) 母事件是以画面元素的文本表示为桥，组织视觉/UI 预训练、屏幕 QA 与导航，§§2–3/Tables 2–4 的效果有数据、模型与 OCR 同时变化，不能用一组分数证明任意 UI 理解；原 [02-09 日报来源行](../09/README.md#2-来源覆盖) 只定位榜位，未当成母事件已验。此次 v2 §4.2/Table 4、Fig. 4 和 App. F/I：Screen Annotation（F1@IoU=0.1）换为 4.2K Rico 图（v1 776），无 OCR 行 74.1→81.9；Complex ScreenQA（SQuAD F1）无 OCR 64.3→42.4、有 OCR 70.5→43.5，故同版的该列 OCR 差亦由 6.2 变 1.1 分。不是模型跨版本增退或平衡的人口对照。Short 列两行 94.6/94.8 不变，App. I 链接的 [ScreenQA 原仓](https://github.com/google-research-datasets/screen_qa) 只支持 Short 资产的指针，不能证明另两项当时可得或旧划分可重放。Complex 为派生题、评测另有人核；缺旧新完整 ID/split 与逐题结果时不解读因果。Ch66 已要求资产、采样与 rubric 版本，保留此纠错不增书。

### [RoCo v2](https://arxiv.org/html/2402.06262v2)

**重要修订，深入。** [母事件 v1 已审](../13/README.md#roco-v1)，保护域与域内均值算法不重读计分。v1 §5.3/App. B 已有批量腾出缓存再编码；v1 App. B 称 Table 8 用 LLaMA2-13B-Chat，v2 §5.3 将同组表值移到 Table 6，却称 LLaMA2-7B-Chat/XSum。两列文字归属不一致，不能当两次测量或猜哪版正确。真正新增的是 v2 Appendix B/Table 9 Zephyr-7B：块 1/8/16 的 BLEU 26.5/26.9/26.4、ROUGE-2 35.4/35.8/35.4。大块减少腾位轮次，却在更多 token 到达前冻结选择，较弱的排序可能错删；16× 是原表的受限 prompt 编码阶段比值，原表仅列比值，缺绝对测时、批并发及完整 SLO，不能当 decode 或请求实测。按块计速与质量需同测，保持 Ch45 原 v1 判断不改。

### [OWL v2](https://arxiv.org/html/2310.05175v2)

**重要修订，深入。** [v1 §§3–4](https://arxiv.org/html/2310.05175v1#S3) 母事件是在固定总稀疏约束下用层间 outlier 比例分配预算，再由 Wanda/SparseGPT 等执行具体剪枝；不把 activation outlier 直接当可任意删除的权重，也不把均匀基线失败换算硬件提速。v1 Table 3 同为 LLaMA-7B／70% 总稀疏的 WikiText，Wanda 均匀/OWL PPL 85.77/24.55；同表 OPT-6.7B 的 SparseGPT 20.29/22.48 反退，说明不是每个基座和剪枝器都受益。未确认旧 Daily 有母事件回执，此处补母事件机制和对照，不倒填历史日期。v2 App. B Tables 10–12 将层级重要性迁至混合 N:8、结构化单元、混合精度：同总体留存的 4:8 8.57/8.55 近似，3:8 42.56/21.49 局部改善仍不及 4:8；结构化 WikiText 40% 30.39→28.65、80% 1228.17→321.64 仍很弱；混合 3/4 bit 优于随机分配（9.09 对 12.04），仍差于固定 4 bit 6.29，后者也非同位宽预算。分别结算布局、后端、校准、存储与端到端，App. B 三个质量对照不代真实内核兼容或净时延。Ch49 已承载这一执行资格，保历史质量结果。

### [INTERS v2](https://arxiv.org/html/2401.06532v2)

**重要修订，深入。** [母事件 v1](../../01/16/README.md#inters)按任务组改变训练池；新增 App. C/Table 6 把 pointwise（逐文档分数）、pairwise（比较后聚合）、listwise（受输入限制用滑窗）的协议换成直接控制。Touché-2020 INTERS-LLaMA 的 MRR@10 三者 .2037/.3173/.2186，NFCorpus .3766/.2787/.3038，不能从平均声称 pointwise 对所有任务最优；同时读 NDCG@10，不把不同分母当一个成绩。作者只报告部分任务以限制成对成本；四份模板/方法不等总调用、可见候选与实际滑窗成本相同，也不证明更小模型普遍不能排序。工具调用次数、候选数、初序、裁剪和独立 relevance 需版本化，局部反例留日报，不扩专业域结论。

### [MoE-LLaVA v3](https://arxiv.org/html/2401.15947v3)

**重要修订，深入。** [母事件 v1](../../01/31/README.md#moe-llava-v1)的训练阶段与稀疏结构沿用；[v2 Table 5](https://arxiv.org/html/2401.15947v2#S4.T5)只有 (a)–(c)，v3 加入 (d) 不开 MoE 但与 (b) 共用先 Hb 后 LV 的阶段数据身份。这个对照能收窄把阶段收益全归稀疏化的解释：GQA 61.5/60.9、POPE 87.0/86.9 接近，LLaVA-W 的 dense (d) 90.1 高于 88.7；四列不能拆成全面胜负且正文仍沿用旧三对照叙述。相同训练阶段标签不能保证参数容量、激活 FLOPs 或硬件通信配平；不以 Table 6 的另一口径补成 (b)/(d) 计时。只留受限混杂诊断，不写新机制。

### [CRAG v2](https://arxiv.org/html/2401.15884v2)

**重要修订，深入。** [母事件 v1](../../01/31/README.md#crag-v1)已审三状态路由。v2 §5.4/Table 3 仅 Self-CRAG 去外部知识选择时的 LLaMA2-hf-7b 首列由 57.9 变 24.9，另一生成器列仍 57.9，完整 Self-CRAG 为 49.0/61.8，原 CRAG 同消融为 44.0/53.8。比较对象是去掉网页段落筛选、让全部检索网页内容成为外部输入，不固定实际输入 token 或段落位置；修订未证明数值差由某个单独原因产生。§5.1／App. B.1 的 PopQA 是 1,399 道长尾实体题、按 accuracy 计，App. B.3 另指出在受测格式约束任务里不能输出合法选项也会降低计分；不要把那份失败率套回 PopQA 或推医疗能力。新增限制分搜索来源质量、评估器训练和下游格式；用 Ch76 已有的交付、实际消费与评价分账，不再新增段，也不把 §3 Eq. (1) 写成已闭概率。

### [EASYTOOL v2](https://arxiv.org/html/2401.06201v2)

**重要修订，深入。** [母事件 v1](../../01/16/README.md#easytool)验证给定文档的说明压缩与选择/执行代理指标；v2 §5.1/Table 5 新增开放候选检索评价。ToolBench I2-Category 200 条、I3-Instruction 100 条；BERT 到标为 `+ EasyTool` 的行 NDCG@1/@5 平均 75.0/82.5→76.7/85.6，而 I3 @1 81.7→80.1。GPT Ada 是另行对照（描述、查询分解及检索器接口不一定同设），不能将其差额归因一个模板。下方 I1 的人工插入 gold 工具选择试验与 I2/I3 实际检索的 top-10 不同，全链 pass/win/success 又使用模型评价，均不授权工具执行或等调用。前置文档转写、embedding/建库、检索与下游调用分开；结果留报告。

### [llama.cpp #5594：健康探针不代表槽位准入](https://github.com/ggml-org/llama.cpp/commit/c0a8c6db371cb3e4379900867b948879f5842201)

**深入，最终合并的 `examples/server/server.cpp` `/health` 与同次 README。** 对照同一个 `READY` 且无空槽状态：过去默认 503；新版仍以响应体表明无空槽，`slots_idle` 为 0，但默认 HTTP 200，仅在查询中显式提供 `fail_on_no_slot` 才是 503。`READY` 有空槽仍 200，加载中 503、加载失败 500 的分支另算。因而只看状态码的探针、读取槽位的入口和实际请求准入要各验各的；即便返回槽位，读数也不是给下一请求预留容量。迁移要分别核探针配置、状态码和响应体的消费者，并用代表请求验证真实准入；若旧探针确实以满槽 503 表示该资格，显式保留兼容语义直至回归完成。未跑服务，不能说生产探针已改、重试已验证或实际容量提升。Ch61 已覆盖探针路径、路由资格与代表数据路径分验，具体历史契约仅留本日报。

### [llama.cpp #5593：共享 chat formatter 与模板来源](https://github.com/ggml-org/llama.cpp/commit/9c405c9f9a7cfd23511fd6b2de05dc72481119b4)

**深入，最终合并的 `examples/server/oai.hpp`、`server.cpp`、`utils.hpp` 和 [core 实现](https://github.com/ggml-org/llama.cpp/blob/9c405c9f9a7cfd23511fd6b2de05dc72481119b4/llama.cpp#L12584-L12627)。** 过去默认 `chatml`，在 server 内用 ChatML 或 Llama2 各自的 formatter；合入后 `messages` 走共享 `llama_chat_apply_template`，明确覆盖先在启动参数处做格式支持检查，不指定则读模型 `tokenizer.chat_template`。元数据读取失败才走 ChatML 的缺省路径；有元数据但格式不识别，core 返回负值，不能当作同一次缺省或把该参数解读为通用 Jinja 执行。相同 JSON 消息不保证实际 role、边界、assistant 起始或 token 序列不变。应固定模型及模板来源、运行时和 tokenizer 版本，回归实际 prompt 字节/逐 ID 序列，覆盖缺失、拒绝和角色边界，计入迁移及兼容验证；没有运行结果，不外推 API 错误响应或任务质量。Ch11 已覆盖模板与 checkpoint 的版本一致性及 token 级验收，只把这次默认与选择顺序留日报。

### [llama.cpp #5502：SYCL 量化 matvec 的两道资格判断](https://github.com/ggml-org/llama.cpp/commit/b9111bd209c7b11b0592450a6ed2e0ca545b2c84)

**标准，最终合并的 `ggml-sycl.cpp`。** 既有 Q4/Q5/Q8 与 K 系列若干量化 matvec 从分类型提交包装改为共用模板，仍以原有类型和对应点积实参分派；这是整理提交路径，不是新增算子或量化格式。`ggml_sycl_op_mul_mat_vec_q` 的 dispatch 在本路径断言排除 `IQ2_XXS`、`IQ2_XS`、`IQ3_XXS`、`IQ1_S`；另在 `ggml_backend_sycl_supports_op` 所改的分支显式加入 `IQ1_S` 和 `IQ3_XXS` 的 `false`，`IQ2_XXS` 的拒绝原已存在。前者是已进分支的执行约束，后者是查询结果；不推定所有路由都先经过后者、拒绝一定触发自动回退，或任一其他 SYCL 路径支持情况。GGUF 能表示某种权重不授权具体 op、类型与形状运行；兼容性迁移需另验每个组合的选路、合法回退、数值和实际成本。本稿不宣称 GPU 上已跑、整后端支持或提速；Ch49 已有格式与执行分验，不新增正文。

### [Speculative Streaming v1](https://arxiv.org/html/2402.11131v1)

**深入，§3.2、§4/Tables 1–2、Fig. 5、App. A.2/B。** 上部若干层加入多流 LoRA、学习未来 n-gram，只有主流缓存 KV；验证旧树后仅从已接受前缀对应的输出选修正和下一棵候选树。主实验是各自适配后的目标模型、硬匹配、FP16、单 A100-80G、batch 1、greedy；Table 1 的 OPT-1.3B 结构化生成对比中调用缩减比 3.57 与墙钟 2.39× 不等，基线和本法任务分数亦不同，不能当同 checkpoint 分布测试。Fig. 5 树扩大先有利，进入算力瓶颈后反转；剪枝、适配、mask 和 KV 提交都付费，App. B 的温度实验不补任意采样等价。精确输入输出长度及生产并发未由这组数字给出；保留短草稿或普通解码作退路。Ch48 已覆盖重训后目标、实际验证与成本三轴，多流实现留报告。

### [SPACE v1](https://arxiv.org/html/2402.11809v1)

**深入，§§3–4/Fig. 2、Tables 1/3、§6、App. A.4/A.6。** SAR-SFT 把普通 AR 目标与 mask 槽预测一起训练；推理对每个候选前缀预置下一轮槽，验证后只取首个未通过位置所对应的修正和有效新槽，不让未接受后缀取得提交权。随机分支声称按 proposal/目标拒绝采样；严格分布结论还须核实际截断、残差与位置条件，只能以同一个 SAR-SFT checkpoint 的 AR 为目标。App. A.4 的十次 top-p/top-k、指标接近不能证明分布等价；主实验速度基线是同数据/配置另做 SFT 的模型。TGI/MT-Bench 的 LLaMA-2-70B 在 batch 16 时，5 槽 27.2、2 槽 33.9、AR 19.5 token/s/请求；greedy，实验服务器 8×A800-80G，该表不单列 dtype、TP 与输入输出长度切片，也不是生产尾延迟。SFT、额外槽位、验证及拒绝状态都计费；Ch48 已覆盖并行槽不能替验证，具体交错布局仅报告。

### [Perils of Self-Feedback v1](https://arxiv.org/html/2402.11436v1)

**深入，§§3–5/Tables 1–2、Figs. 3/6–8、§7。** 普通翻译中比较同一生成器对自己修订的评分，与有参考译文的 BLEURT 和人工标注；不是用 GPT-4 自判作为独立真值。Table 1 的 Yoruba→英语每端 50 例、单标注者，GPT-4 第 0→10 轮 bias 8.06→14.6、距离偏斜 0.452→0.692，人工未见可测质量改善；流畅、易懂可同时变好，不等翻译保真。§4.3 的外源译文经模型改写后比较风格偏好，不保证只变风格；§5 更换为可读参考译文的反馈器后，该切片的 BLEURT 改善，参照可见性也改变，非等信息对照。逐轮生成、评分和外部参考都有费；不否定其他反馈协议，也不与 Self-Judge 的训练配对混算。现有 Ch31 已要求同源信号独立对真值验收。

### [Planning-Aware / SimPlan v1](https://arxiv.org/html/2402.11489v1)

**深入，§§2–5/Tables 1–5、Fig. 2、Limitations。** 仅良性符号规划：先给定动作序列考状态推断、给定状态考可行动作，再分必要顺序与较优目标次序；Fig. 2 状态推断随已执行步数增加更难。SimPlan 由已知域规则列合法动作并更新状态，模型只排序候选，图搜索另有预算。各法复杂集指更多对象、模型从简单配置学习，§5 按经典规划器扩展量设行动预测预算；Table 5 复杂 Blocksworld/Ferry 移除状态更新从 0.56/1.0 到 0/0，Minigrid 0.86→0.64。不是域模型缺失时也可达，不等最优计划、真实执行安全或授权；域建模、状态更新和搜索支出要分开。Ch79 已覆盖合法枚举、真实状态与完成证据分责。

### [Relative Preference Optimization v1](https://arxiv.org/html/2402.10958v1)

**标准，§3/Eqs. (10–15)、§4.2/Table 1、§5。** 批内对比不只取同提示的对角；异 prompt 抵消归一项依赖作者额外的同 `Z(x)` 假设。Eq. (11) 印的是负余弦再取指数，若 `cos` 为相似度，方向与文字所称重视更相似提示相反；不替作者修成唯一实现。Mistral-7B/HH 的 GPT-4 相对参考胜率为 DPO 72.26、均匀 68.36、配对 embedding 78.52；是受限评委和配置结果。跨题匹配、编码与批内对比都付费，不把同主题当同难度的人工偏好，也不采用该权重公式；解释若需升级，只重开同版本训练实现与匹配控制。

### [Persona Drift v1](https://arxiv.org/html/2402.10962v1)

**标准，§§3.1–3.3、4.2、6/Figs. 3–6。** LLaMA2-70B-chat 两份实例模拟八轮会话；Fig. 3 的人口是随机角色对配置的 200 段自聊，在固定回合换 probe，角色分下降不是自然会话的人格或身份检测。系统提示 attention 份额下降与之同现，不是唯一因果。§6 是另取的 20 个有序角色组合，按近似 MMLU 掉点比较保持效果，前段较好不等晚段也较好；不同干预分别增加 attention 实现、上下文或模型前向成本，未匹配实测费用。只报告普通会话保持及能力回归，不采可操作规避。

### [GLoRe v1](https://arxiv.org/html/2402.10963v1)

**标准，§4–5/Tables 1–3、Figs. 5–6。** ORM 用末答监督读前缀；SORM 用给定学生继续求解可否命中来找局部改写起点，不是标注真实每步正确性。GSM8K 13B 的中间标签准确率 ORM/SORM 0.73/0.81，末答分类反为 0.85/0.80；全局重写、局部修与保留原稿经 ORM 复排对比三次学生采样，但不等总 token 或算力。无门控重写也会损伤原来正确的稿；标注续跑、定位、修订和复排均付费。只取普通算术任务，分别验首错代理、最终答案与净成本。

### [Pure Fine-Tuning for Model Editing v1](https://arxiv.org/html/2402.11078v1)

**标准，§§2–3、§3/Table 2 与 §5 生成副作用分析。** 损失只针对目标续写，不学习提示自身；释义用于迁移，训练池旧事实用于局部保持，不能用评价事实增广。§3/Table 2 的 GPT-J CounterFact 10,000 项批编辑，加入旧事实后 locality 38.0→72.0；MEMIT 为 73.7，是文献转录对照，不称该实验重跑全部方法。§5 的后续分析表明生成流畅/一致性可退，单次编辑的近邻监督也不可直接套批编辑结果。造数和训练有费，局部答对不等一般能力、历史编辑或世界真值保持。

### [Sequential Model Editing Evaluation v1](https://arxiv.org/html/2402.11122v1)

**标准，§§4–5/Tables 1–2。** 同一 LLaMA-2-7B 上，单次修改接近基线不代表连续稳定：MEMIT 20 次后，编辑集当前项的个别可靠/泛化与累计结果须分开；八任务整体由未编辑 32.7 降至 20.3。GRACE 不改基座、由额外代码本门控；表中所设阈值下通用分保持，释义泛化仍低，不能据独立模块或零下降称编辑无遗忘。多轮状态、代码本/路由与回归均付费；只采普通事实及未编辑能力。

### [PANDA Answer Correctness v1](https://arxiv.org/html/2402.11161v1)

**标准，§§2–5/Tables 1/3/5。** ROPES 1,688 条 Flan-T5-XL 自由答案中，EM 有 102 个假阴性；PANDA 用问题、答案等文字与重合特征学分类，Aug 是含合成规范例和人工校核的新训练人口。NarrativeQA 的 EM 将 Flan-T5-XL 排在 LLaMA2-7B 前（44.76/19.11），PANDA-Aug 则 87.52/87.72；是同响应换评委，不证明新排序为真。三种域外数据、不同生成器和判分规则须独立校准；标签、合成、部署评分及分歧复核付费。

### [Dissecting Human and LLM Preferences v1](https://arxiv.org/html/2402.11296v1)

**标准，仅 §§3.1–3.5、4.1。** 对 Arena 单轮非平局比较，按场景抽样；对同一响应对标注属性，将两边差异作为贝叶斯逻辑回归输入，模型评委另交换位置。普通创作和日常任务的前三属性集合可相同，带明确要求的查询仅在适用人口标注（Table 2 的 1,418 条）；不能由属性相关系数、同一 GPT-4-Turbo 属性标注或有限人口推出唯一因果。属性适用标注、多次判分和独立人工样本都付费；不采操纵或专域例。

### [LaCo v1](https://arxiv.org/html/2402.11187v1)

**标准，§§2–3/Tables 1–2、§4.3。** 同形相邻 Attention/MLP 权重差合入保留层，删后层；少量 Wikipedia 句上的表示相似度是验候选代理，不是层组合函数等价。Baichuan2-7B 的 Table 1 中 LaCo 与 LLM-Pruner 标称均裁 24.2% 参数，分别余 23 层与 32 层。Table 2 对应宏均为 41.79/38.78（本地 Dense∗ 56.52），但 Reasoning 为 51.26/52.59。等标称参数裁剪率不是等结构、FLOPs 或实测时延，也不能把差额只归于折叠；搜索、折叠和目标 runtime 回归计费。

### [MoRAL v1](https://arxiv.org/html/2402.11260v1)

**标准，§4/Fig. 3、§§5.2/6/Tables 1–2。** 冻结 FFN 配八个 LoRA 专家、每次 top-2，闭卷 recall 与有/无相关证据的开卷行为分读。A100-80G、两 epoch 的 TinyLlama 对照中，Table 1 的 arXiv 语料合成 QA 上，MoRAL/普通 LoRA 的开卷 Filter 为 0.58/0.43、Faith 为 0.63/0.69；Table 2 的 HotpotQA 是另一评价人口，不能借用这些数。只报告聚合，不取语料专域内容；不能合称保持/忠实都好，也未配平总与活跃参数并隔离路由。专家驻留、派发、训练和新旧回归都付费；不由 top-2 或冻结推出免遗忘。

### [AgentOptimizer v1](https://arxiv.org/html/2402.11359v1)

**标准，限 §§2.2/3.1–3.3 的良性数学切片。** 作者保持基础模型，将更新对象换为工具资产；训练指标变差可回退，但训练回退并非独立发布门。Table 3 所选三项中，GPT-4+ 的普通中级代数无训练 30.0%、综合 38.8%，去掉回退与早停合并组 36.3%，不隔离二者；Figure 2 也有训练表现不转为测试提升。制备、工具核查、失败重试与最终独立验证都付费；无生产安全证明。不采工具生成/执行操作细节，不由得分授运行或自动提权。

### [POVID v1](https://arxiv.org/html/2402.11411v1)

**标准，§§3.1–3.2/Eq. (5)、4.1–4.3/Table 3。** 清晰原图的参考答案与文本负例是一类监督，视觉信息受损条件下的反面 token 是另一类，后者读取正确答案前缀而不是自由生成的完整误答。LLaVA-1.5-7B 单 A100-80G，文本分支三 epoch 后再一 epoch 组合训练；Table 3 的 CHAIRs 文本单项 39.6、受损图单项 50.4、组合 31.8，另一方面仅受损图的 POPE 85.19 低于未改 85.90。该消融非全套等预算，不能由负例直接证明消除文本捷径；制数、额外视觉前向和干净回归均付费。

### [Visual In-Context Learning v1](https://arxiv.org/html/2402.11574v1)

**标准，§§3.2–3.5、4.1–4.3/Table 1、Figs. 4–6。** 示范先检索/重排，再用任务相关摘要替代示范图片与问答拼接，待判查询仍有原图。只看普通物体/数字分类：LLaVA-7B 的 CIFAR10 zero-shot/原视觉 ICL/VICL 为 0.75/0.68/0.84（100 候选、1,000 测试）；是输入交付方案对比，不是等信息量、等 token 或剩余图像线索的完备控制。检索、再读和制备摘要都有开销；不从梯度加权 attention 读出推唯一因果，也不扩大到人物情绪或身份。

### [Momentor v1](https://arxiv.org/html/2402.11435v1)

**标准，§3/Fig. 2、§§5.1/5.4/5.7/Tables 3/5。** 从同一视频均匀抽帧，在冻结主干和帧编码器之间加入可学习时间锚与插值，另训练带起止标记的事件序列，不把普通视频问答当定位验收。ActivityNet-Captions 的片段 R@0.7 为 12.4（Valley 8.1，异系统非等预算）；同 Momentor 消融的 mIoU 29.3，去插值 27.6、去邻位传播 25.4。IoU=0.7 是严格重叠而非短段人口，未见按片段时长列出的短段读数，不授专门短段、任意时标精度；数据标时、帧采样与附加训练有费。

### [When Do LLMs Need Retrieval Augmentation? v1](https://arxiv.org/html/2402.11457v1)

**标准，§§3/6–7/Tables 4–5、Limitations。** 主体先给答案和二元置信，门控重问而不是把自报当真值。ChatGPT 的采样 NQ 切片，dense 固定检索为 0.506，对照 Explain 门控 0.550、触发 17.8%；对应无检索提示本身 0.530（vanilla 0.468），不能把全部增益归触发。Gold 通常更利于总检索，过度自信的 Vicuna 几乎不触发，不能合并漏检和节省。重新问答、检索与低质文档均计费；Ch76 已覆盖知识边界和证据效用两个事件。

### [SlimPLM v1](https://arxiv.org/html/2402.12052v1)

**标准，§3、§4/Tables 1–4、Limitations。** 7B 代理先给启发答案，独立训练的判断器用短答匹配标签估闭卷可答性；改写的分解项经同判断器筛选，而非把代理回答拿来作证据。Llama2-70B 的 NQ，Direct→SlimPLM 的 EM 42.40→47.43、Hit@1 56.00→62.25；TriviaQA 的 Hit@1 92.25→92.00，有反侧。`#API=1` 只数大模型，Table 4 的 NQ 另有 71.91 个小模型 token（猜答/改写/判定）；作者成本是近似，不是实测账单或墙钟。漏触发、无谓触发、证据质量和全部准备/调用分别验，非跨模型已校准。

### [FlexLoRA v1](https://arxiv.org/html/2402.11505v1)

**标准，§§3.2/4/Tables 1–2、Fig. 5、App. G/I 必要处。** 服务端恢复同层完整 LoRA 更新后按样本汇总，按端截 SVD；不平均异构 A/B 坐标。冻结 1.3B 基座、任务模拟客户端、每轮 5% 参与及两 seed；同质 rank 8 的 FedIT 消融损失相近，异构 Uniform 的 FedAvg+FlexLoRA/HETLORA 在未见客户 Rouge-L 58.07/56.85，不能把容量、任务划分与重构方法的差额全合并。恢复稠密更新、SVD 和上下行都付费，参数比不是网络测量，本地数据也不等隐私证明。

### [LongAgent v1](https://arxiv.org/html/2402.11550v1)

**标准，§§2.1–2.4/3、4/Figs. 5–7、Limitations。** 协调者看局部回答，冲突时让读者重见相关文本，不靠多数票制造事实；合成分块 QA 的 1K–128K 通信消融作者报告平均提升 18.9%（不当作逐长度或固定百分点）。相关块根本未交付时仍会编答案；提高缺证拒答可改善拒答，但损伤可回答题。实验是多次局部读取、任务专家/轨迹训练与汇总，非底座单窗口扩展；额外原文重读、调度与协调费用及分布变化需另验。

### [Zeroth-Order Fine-Tuning Benchmark v1](https://arxiv.org/html/2402.11592v1)

**标准，§4/Tables 2–4、Figs. 2–3。** 零阶用多次损失查询代替反传；forward-mode 导数与零阶查询仍不同。Table 4 全量 OPT-13B/MultiRC（batch 4、平均上下文 400、100 步均值），ZO-SGD 为 29 GB/1×A100/1.8 s，FO-SGD 161 GB/3×A100/2.7 s，卡数不同，Forward-Grad 不兼容所用混合精度方案，非等精度吞吐或达标时间。同是 OPT-1.3B LoRA 的 SST2，Table 2 ZO-SGD 90.1 对 FO-SGD 93.6；Fig. 3 更多查询可缩差但更贵。显存资格、前向次数、累计时间和独立质量分别验，不外推隐私保证。

### [Rewards-in-Context v2](https://arxiv.org/pdf/2402.10207v2#page=2)

**母事件补审，家族只评一次：2 + 2 + 2 = 6。** [v1](https://arxiv.org/pdf/2402.10207v1) 是 [02-16 原榜 New #363](https://web.archive.org/web/20240216054815id_/https://arxiv.org/list/cs/new#item363)，未找到有效母事件审阅可复用。§3 以多维 reward 标签作条件 SFT，再在经验前沿附近补采样；部署端把当前偏好映射成要交付给同一模型的 reward 条件，不是为每个配置另训策略。§4.1–4.2/Fig. 4 的文字实验是 Llama-2 7B、2,000 个测试 prompt 上的 reward-model 均值；App. C.3/Fig. 12 中两个正相关目标不易分离，不能认作真实偏好或普适 Pareto 最优。Table 2 的 GPU 小时实测比较 MORLHF、Rewarded Soups 与 RiC 的不同在线轮次，未测 MODPO；优化、逐轮生成/评委及不同偏好网格须分别结账。

**深入，R1300 确版差额。** [02-20 原榜 Replace #1300](https://web.archive.org/web/20240220051515id_/https://arxiv.org/list/cs/new#item1300) 对位 [v2 提交记录](https://arxiv.org/abs/2402.10207v2)；逐页可提取文本除版戳外只改 p.2/Table 1 MODPO 的训练 LLM 数 `1→M`。M 是偏好配置数，不是 N 个奖励模型；RiC 仍为 1，MODPO 的 margin loss 无变。[MODPO v1 §4](https://arxiv.org/html/2310.03708v1#S4) 对应所报实验按不同权重分别训练 policy，不授权推成所有实现或具体训练耗时。此修订改基线资源解释而非模型质量；Ch31 已拆共享条件化策略、固定权重单训与实际训练/评分开销，具体勘误留本报告。

### [LoRETTA v1](https://arxiv.org/html/2402.11417v1)

**标准，§§3.2–3.3/Tables 2、5。** adp 把瓶颈分支里的投影张量化，rep 用张量因子表达被冻结主干的加性更新，不是把整个基础模型换成 TT。Llama2-7B、1,000 样本档，adp/rep 可训练数 0.88M/0.51M vs LoRA r8 的 4.19M；DROP 分别 51.60/42.71 vs 45.96，最少参数并非最好。Table 5 只给若干配置的 memcpy 计时与 FLOPs；张量收缩/可能的物化、激活、后端和全链峰值分别验，不能用可训练数比例报净收益。

### [OptEx v1](https://arxiv.org/html/2402.11427v1)

**深入，§§3–5/Thms. 1–3、§6.3/Fig. 4。** 先用历史梯度的核估计依次产生近似更新点（连优化器中间状态也需同步演进），再在不同近似点并行求真实梯度，择点进入下一轮；不是并行同一参数点上的梯度平均，也不等精确串行轨迹。§5 的串行迭代界以误差与平滑/随机梯度条件约束，并主要对 SGD 的简化分支证明；Fig. 4 是约 1.63M Transformer、并行度 4、三个独立实验均值，横轴是外层串行次数而非真实计时。历史拟合、真梯度总量、设备并行和同步全需记账；不授到同质量的端到端提速。

### [Softmax ICL v1](https://arxiv.org/html/2402.11639v1)

**深入，§3/Thms. 3.4–3.5/Fig. 5、§4/Fig. 6。** 受控回归中 softmax 像局部加权估计器：预训练分布的函数更陡时倾向小邻域以减偏差，噪声大时倾向扩大邻域平滑。结论依赖指定函数族、球面协变量、噪声、演示样本数与总体训练目标；Fig. 5 中平滑尺度匹配的 affine 训练可迁移到 cosine，尺度失配的 cosine 训练却退。§4 的低维相关子空间和线性注意对照是另一设置，不能从该解析例断言所有 ICL 都靠精确近邻，或能决定长文 context 上限。

### [Head-wise Shareable Attention v1](https://arxiv.org/html/2402.11819v1)

**标准，§§3–4、§5/Table 3 与 App. D.1。** 用头间相似性选绑定对象，DirectShare 直接共享投影权重，PostShare 先经相似约束适配再共享；不是跨层隐藏状态、当步 K/V 或 token 历史逐项相同。Llama2-7B 同 30% 档 MMLU 26.53→33.36，仍低于未共享的 46.69，额外训练还有过拟合反侧。参数共享、动态激活、序列的位置和 KV 生命周期、实际物理字节要各自证明。

### [DB-LLM v1](https://arxiv.org/html/2402.11960v1)

**标准，§§3.2–3.3/T3、§4.6/T6。** 双二值的两个分量合成可出现零值；对偏离教师的 token 加强蒸馏是另一个训练因子。LLaMA-1-7B 的 T3 平均 PPL 为完整 8.67、去 DAD 8.81、再去 FDB 24.37，这不是两个独立主效应。T6 的 32-token 输入下，2-bit 对照体积/算量 2.2G/37.3G FLOPs，本文 2.3G/29.8G FLOPs，单位按原表。稀疏组合、量化元数据与相应 kernel 执行资格不同，不能把计数变成部署速度或写所有激活二值。

### [BiXT v1](https://arxiv.org/html/2402.12138v1)

**标准，§§2.2–2.3、§3.2/Table 1 与 App. A.2。** 按两个轴分别归一化同一个 token–latent 交互矩阵，两侧的 value 和输出都各有身份；只有 latent 数固定时，这块的复杂度随输入长度线性，其他 refinement 另计。ImageNet1K，64 latents、120 epochs、三 seed，双向 d12 vs 顺序 d11 Top-1 73.86 vs 73.10；顺序 d12 为 73.79，但增加 FLOPs/参数且每支独立调参，不授纯因果或等资源净速。此感知结构也不保证原生 causal LLM 长序列能力。

### [FiT v1](https://arxiv.org/html/2402.12376v1)

**标准，§3/Fig. 3、§4/Tables 3–4 与 App. C。** 不裁成方图仍会对高像素图 resize 到预算；VAE 后 token 分块、padding/mask 与二维位置分别改变模型输入。Table 3 的 400K 无 CFG ImageNet 消融，224×448 FID 由固定 DiT 109.1 到只换 flexible 训练的 52.55；全方案和 §4.3 的位置外推另是对照，Table 4 同形下普通位置插值也可反退。像素/长宽比支持、实际 padding 成本及独立保真不随「不裁剪」自动成立。

### [Competition of Mechanisms v1](https://arxiv.org/html/2402.11655v1)

**标准，§§4–6/Figs. 3、6。** 受控文本任务会同现事实与反事实信号；Fig. 3 量的是拆出的 attention/MLP 对两个 token 的 logit 差贡献，并非每个分量单独执行后的输出。Fig. 6 按候选 token 相似度切片，最终事实 token 频率随模型和箱位改变，不能把相似相关性当唯一因果，或推广到真实事实冲突决策。只保诊断的分读口径，未采用输入构造、干预过程或规避用途。

### [ConflictingQA v1](https://arxiv.org/html/2402.11782v1)

**标准，§§3–4/Fig. 3。** 证据同场竞争时的选择率不能用单段落独立的可信度打分代替；Figure 3 用竞争中的赢率对照单独评段的等级及 95% CI，作者的人评关联和模型孤立自评表现不同。相关性代理、来源可信度、实际采用和外部判断是四种证据，配对人口/模型及参照要冻结；不从偏好表推可信来源或因果。仅防御聚合，不纳内容、构造方法或说服优化。

### [Attention Distillation in RAG v1](https://arxiv.org/html/2402.11794v1)

**标准，§3/Tables 1–2、Figs. 3–4。** Falcon-1B reader 的交叉证据注意力提供检索监督，但未经适配的 teacher 并不可靠。固定 2018 年 12 月 Wikipedia 与 NQ，off-the-shelf、先调 reader、再蒸馏的 HR@5 为 0.030/0.391/0.645，EM 为 27.24/31.76/35.22；中间阶段甚至保的是原 Contriever。改动含训练次序与 teacher 状态，不能全归选 token；T2 的注意力与位置相关代理，不证明 reader 真按相应证据得答案。计额外 reader 训练、解码和 retriever 适配。

### [Symbolic Multi-Step Mechanisms v1](https://arxiv.org/html/2402.11917v1)

**深入，§5/Tables 1–3、Figs. 5–6。** 线性探针从残差态识别边/目标或候选子路径只说明可读；受控 Transformer 树任务另按长度置换受假设约束的激活，短路径至 L−1 步可近乎恢复所测表现，较长路径对寄存位的子路径状态更敏感。Fig. 6 是 10 次各 1,000 例的平均 logit difference/置信区间，不是 100% 自然任务正确率。假设限定了受控替代基线、任务表示与层深，不能反推唯一算法、任意长图或自然链式推理。

### [COMEDY v1](https://arxiv.org/html/2402.11975v1)

**标准，§§2–3/Tables 2–4。** 先将单 session 转成记忆，再把多 session 压缩为当前可消费状态；摘要复合输入不是可逐条回读的原始历史。Table 2 的摘要拟合度与 Table 3 的人工作答评价分开；同列 ChatGPT 检索/压缩的平均 0.88/0.99，连贯性 1.22/1.19 方向相反，后者又付 COMEDY-13B 记忆生成费，未匹配预算。它不证明事实未编造、不会遗漏或可从摘要撤回原记录，只保普通聚合，不纳私有会话内容。

### [NLG Criteria v1](https://arxiv.org/html/2402.12055v1)

**标准，仅防御聚合，§§3–5/Table 1/Figs. 2、4。** 模型评委与人评的总体相关不能验收每一条评价标准；按维度分开比较，与对不同分项区分度/串扰的诊断是不同证据。Fig. 4 的两个检验与两类标准描述的箱图、相关矩阵依赖受测量表和文本人口，不证明人类各维度已独立或某套描述能通用解决。只把维度相关和独立人标作为 reviewer 核点，不纳样例、操作或复现。

### [Meta Ranking v1](https://arxiv.org/html/2402.12146v1)

**标准，§§2–3/Tables 1–2。** 单答案放到有已知评判条件的锚集里相对排序，再用错误信号决定是否转交强模型；T1 是错误检测的 micro precision，并且换来源模型后 Phi-2 分支可由 0.77 到 0.52（不同人群），不属同分布错误率校准。T2 在 LLaMA-2/ChatGLM-2→GPT-3.5 组，MRΔ/MR 效用宏均 54.66/57.46，相对 API token 0.24/0.42，全强模型 59.95/1.00。锚构建、弱模型与评委运行未纳为完整账，不能把转交比例当普遍优化。

### [Browse and Concentrate v1](https://arxiv.org/html/2402.12195v1)

**标准，§3/Fig. 2、§4/Tables 3–5。** 先从多图获得联合上下文，再用它回馈逐图感知；不是只扩语言 token 上限。T3 在 XL Brote-EX 的五项摘要行，真实条件 56.55、测试时置零 54.52；Brote-IM 的对应差只有 58.06/57.47。该消融是对训练好的模型清空输入，T4–5 的训练策略、额外 epoch 与双损失另计。多图读取、重新感知与训练都有开销，不把联合改进授给单次回读或整个部署。

### [LoRA Ensembles v1](https://arxiv.org/html/2402.12264v1)

**标准，§§5–7/Figs. 1–3。** Mistral-7B 的五个 LoRA 成员在单 token 多选上产生联合预测；预测熵量总体不确定，成员间互信息量分歧，模型集不等真实后验。Fig. 2 的 AUROC 比两个验证集合，CQA 训练有高于 0.5 的切片，STEM 训练组可低于 0.5，不能当逐题正确率校准；Fig. 1 还可见准确率近稳但置信过拟合。全部成员训练、前向与读数聚合计费，未验生成长答或普遍可靠拒答。

### [Explain then Rank v1](https://arxiv.org/html/2402.12276v1)

**标准，§§3–4/Tables 2–3。** 解释作为有监督打分器的输入特征，绝对等级校准和 nDCG 排序另报。T3 的 conditional most-probable 与 aggregate MC 为 nDCG 0.797/0.822、CB-ECE 0.895/0.862；更多采样不是解释天然忠实，利用真标签选解释的 oracle 不是同部署。T2 还显示 Platt monoBERT 原 ECE 可大降而 nDCG 不变，两条曲线都应和任务标签/均衡权重配套。生成、采样和拟合有费，只作 TREC/NTCIR 离线判断。

### [Critical Evaluation of AI Feedback v1](https://arxiv.org/html/2402.12366v1)

**深入，§§3–5/§4.2/Figs. 3–4。** GPT-4 或 Claude 做 critic 时，对较弱 GPT-3.5 输出的 SFT 大多有增量；换同等强度的教师提供 SFT 完成，SFT 可追平或超过 RLAIF。强教师 10% 起点的分支仍混教师和学生回答构成偏好对，非纯 on-policy；由同 critic 身份/模板作主模型评判，非独立人评。结论是预算和监督强度要配对，还要报告何种来源的标签真正改变结果；不是否定所有 RL，也未隔离调用总量、数据投入或外部质量。

### [RetPO v1](https://arxiv.org/html/2402.11827v1)

**标准，§§3–4/Table 2。** 先生成查询改写候选，再按目标 retriever 的排序表现定义训练偏好，而不是把教师文字当金标准。TopiOCQA 上直接教师/蒸馏/无 DPO/完整模型 MRR 为 18.5/19.0/23.4/28.3；不同消融还改查询扩展/规划，不能把全差额给单一项，更不是最终问答分。换 retriever、工具成本、查询长度与未覆盖人群须回验，不让其偏好代事实。

### [Revisiting KD v1](https://arxiv.org/html/2402.11890v1)

**深入，§§2–3/Table 2、§4.3/Fig. 5 与 App. A.3。** 教师给金 token 的质量信号与非目标 token 的归一化分布不是同一监督，较确信的教师可能压低非目标信息权重。ATKD 按 token 学习难度调整两类学习目标，再与多种 KD 组合。OPT-125M 上，2.7B/6.7B 教师本身宏均 48.25/51.07，监督 KD 学生 37.00/36.89，加入 ATKD 38.37/38.43；同表 ImitKD 原始另一趋势，不能推所有更强教师一定退步。难度阈值、样本来源、教师求值与 NLG 自动判分分别付费，保独立任务回归。

### [Learning to Edit v1](https://arxiv.org/html/2402.11905v1)

**标准，§§3–5/Table 3。** SFT 教模型识别何种外部修改应生效，实际编辑时由检索输入知识，不为每条修改永久刷写权重。T3 完整 S/P/L 为 99.94/86.73/80.62；去 in-scope 训练后 S/P 77.53/56.26，去 out-of-scope 后 L 65.50，分别是适用与拒绝不相关修改两种资格。检索错过、作用域标签失真、训练及提示体量要另验，未授任意编辑或攻击能力。

### [DLMA v1](https://arxiv.org/html/2402.11907v1)

**标准，仅防御聚合，§5/Table 4。** 评价同家族样本的判定器时，原数据与自产数据应分开，并同时列外部模型、实际人标范围。Llama2-7B 的两个评估分支对人标在原数据为 52.2%/51.0%，自产且另作人审的切片为 56.8%/79.4%；不能把后者差距当同一人群下的净改进或安全能力。外部模型不是独立人工真值；未采任何危险样例、生成条件、流程或复现。

### [CoCo-Agent v1](https://arxiv.org/html/2402.11941v1)

**标准，§§4–5/Table 5，限普通离线行动标签。** 动作类别预测与类别确定后的目标或参数消费分开，布局/历史是独立输入轴。T5 的 General 组，在零历史档，目标与图像基础 58.40、增 CAP 61.00、再增 layout 68.70；后两行含历史，不可把累计差额倒归任何单因素，也未比实机交互成功。只验作者标签口径；许可、真实界面状态、副作用与恢复必须独立观察。

### [PrivateLoRA v1](https://arxiv.org/html/2402.11989v1)

**标准，仅非人物数据的防御聚合，§4/Table 1。** 同一个非人物图像组上，论文 LoRA/隐私分支/稳定分支的 FID 为 0.127/3.513/0.274，固定隐私评估的 AUC 为 0.79/0.43/0.58。稳定分支可恢复部分生成质量而减少另一轴改善，不能把损失或随机性当正式隐私预算、匿名、任意范围无泄露。域、真实质量量表、训练稳定性及独立隐私验证均需要单列；不采攻击实施、配置、身份内容或复现。

### [Model Tailor v1](https://arxiv.org/pdf/2402.12048v1)

**深入，确版 PDF 主文 §§4–5/Tables 2–3。** 先拿到新任务微调点，按参数差与局部敏感度保留少数更新，其余回到旧权重，再用局部损失近似补偿留下部分；没有旧训练集时，参数差只能代理旧分布影响。p.7 Table 3 的 LLaVA/Flickr30k 消融，补偿前后旧任务 58.26/60.18、目标 71.58/75.40、H-score 64.24/66.94，三者不是同一量尺；主表另列多个旧任务，不能用平均遮盖弱项。原微调、曲率校准、重建与稀疏格式的真实储存和执行分别付费，未证明原分布保持。

### [BIDER v1](https://arxiv.org/html/2402.12174v1)

**标准，§§3–5/Tables 3、6。** 从检回材料生成针对当前 reader 的短证据，并按其回应作偏好监督，不是重做初检。NQ 原检索输出/完整分支的 EM 为 0.356/0.403，交付 token 725/77；去掉知识合成的分支反落至 0.340。Table 6 对应台架生成加前端为 1.18 s/query vs 原 1.33，包含前端 0.10 s，不能当全服务尾时延，也不证明所有生成器、冲突问题或新分布不漏证。

### [AnyGPT v1](https://arxiv.org/html/2402.12226v1)

**标准，§3/Table 1 与 §4。** 统一自回归符号序列不等像素、音频和音乐共用 codec：视觉 32/image、语音 50/s、音乐 200/s 分别来自不同采样和读出约束；单位不能横比为 bitrate 或质量。ASR 的识别误差、其他模态各自生成评估与上下文成本要独立核，训练资料重合也不能由统一格式排除。只取普通接口、汇总指标与模态转换责任，不纳个体声音或身份场景。

### [FFN Keys vs Values v1](https://arxiv.org/html/2402.12233v1)

**标准，§§1–2/Tables 1–2。** GPT-J 单项 CounterFact 摘要里按 value/key 更新，Specificity 为 6.04/28.89，Efficacy 均 100；换 zsRE 后相应读数与时间差又不同，不能推成唯一知识地址。Table 2 的 Llama2-7B LoRA rank 8 又是独立多任务设置，FFN value-down/key-up 的六项均值 63.01/68.29，但单项可反向且更新权重与编辑方法不同。分别保编辑范围、释义、一般能力及算量边界，不把 FFN 的命名混成 Attention K/V。

### [WorldCoder v1](https://arxiv.org/html/2402.12275v1)

**标准，§§2.2–2.4、§3/Fig. 5，限普通网格。** 可查询的状态转移/奖励是给规划器的模型接口；对已观察转移一致，和在模型中还能规划到目标是两套资格，乐观候选并不等真实模拟正确。Fig. 5 的 Sokoban 一般关卡效率对照不匹配 LLM 成本，较多箱子的难关仍可规划失败；查未见状态、真实观察与重新校验要另计。只保普通模拟聚合，不采行动代码、闭环控制或可部署结论。

### [Adaptive Skeleton Graph Decoding v1](https://arxiv.org/html/2402.12280v1)

**标准，§§3–4/Figs. 3、10。** 将子题依赖显式化后并行消费图中可同时运行的节点，再按节点难度分配模型；容易节点可只用小模型，区别于在固定目标分布上的 token 验证。Fig. 10 的 Miqu-70B 分支，作者将普通与叠加投机 variant 的速度分别报为 1.57×/2.60×，只对此基线与组装设置，不给任意图、最大并发或匹配质量的服务速度。图生成、节点分类、跨依赖等待与独立评价/最终合并成本都要计。

## 5. 缺口与下一步

- **本窗终态保留：** Anthropic 的同期 Research 全档与 Seed API 终页未返的实际论文对象分别隔离，§2 列可见范围和重开原件。DeepSeek、Moonshot、Z.ai、Baidu ERNIE、MiniMax 的[同期目录条件](../_sources/daily-20240221/DISCOVERY.md#每日机构源续查)未满足，范围限于该历史源独有条目；收到相应日期化目录或可绑定当窗的公开技术原件时只重开对应 §2 来源，不用于正面证据、Books 或无遗漏断言。混元只在用户明确恢复后重开。
- [LMPC](https://arxiv.org/abs/2402.11450v1) 虽为当日 New #261，[同期公开 PushEvent 及 PDF](../_sources/daily-20240219/DISCOVERY.md#lmpc-日期重开公开-push-绑定精确正文)已把作者首份正文绑定到 02-19 Daily 的来源日。[两原件独立对照](../_sources/daily-20240221/INDEPENDENT_EVIDENCE_SYSTEM_LONG_EVAL.md)不支持本窗再收录；以后只在出现可定位的实质版本变化时重开该事件。OpenAI 事故按实际状态时间落下一窗口，不在本窗。

## 6. 复核

复核者：本对话主协调者，非报告作者；第三批 A 组的非作者局部复核见对应回执。
结论：通过

[首批 9 项](../_sources/daily-20240221/INDEPENDENT_EVIDENCE_FIRST.md)、[第二批 11 项](../_sources/daily-20240221/INDEPENDENT_EVIDENCE_SECOND.md)、[工程 3 项](../_sources/daily-20240221/INDEPENDENT_ENGINEERING_EVIDENCE.md)、[A 组 22 项](../_sources/daily-20240221/INDEPENDENT_TOPIC_EVIDENCE_A.md)、[系统与评估 18 项](../_sources/daily-20240221/INDEPENDENT_EVIDENCE_SYSTEM_LONG_EVAL.md)、[末组 12 项及 RiC 当窗纠错回查](../_sources/daily-20240221/INDEPENDENT_EVIDENCE_REMAINING_12.md)覆盖 §3/4 的 76 项。重点回查修订差额、LMPC 的版本去重、LaCo 等四处修正及 [Books 四处实际内容与邻接段落](../_sources/daily-20240221/INDEPENDENT_BOOKS_POST.md)。[原榜、来源边界和重要排除](../_sources/daily-20240221/INDEPENDENT_SOURCE_EXCLUSIONS.md)按合同检查，10 项普通 arXiv 排除分层抽检，不作全部宽榜正文验收。§5 未见同期原件的来源不计入正面覆盖。

`scripts/validate_research.py --report` 通过（V3 格式与一致性），不替代上述语义复核。
