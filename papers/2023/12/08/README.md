# Daily Research — 2023-12-08

**规范：** V3
**窗口：** 2023-12-07 ～ 2023-12-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-09T22:25:57+08:00

## 1. 结论

本窗两份 arXiv 快照三栏一致，309/47/205 为发现入口条目。保留 27 项新材料或具名制品及 11 项确版重要修订，38 项均有对应证据。Books 实际小改四处：Block Caching、CCM、FRDiff、RunLoRA，均已独立写后。§2 的历史来源边界不记零；作者稿已交独立日级复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 实析 1,451 个日期，本窗无条目；旧 Research 精确 CDX 超时 | 受阻 | 缺具名技术原件或可枚举 Research 历史目录 |
| SRC-ANTHROPIC | [Discrim-Eval 作者页](https://www.anthropic.com/research/evaluating-and-mitigating-discrimination-in-language-model-decisions)与同日 arXiv New #300 同族；Research 精确 CDX 200 空 | 受阻 | 缺同期可枚举目录；不推机构零 |
| SRC-GOOGLE-AI | DeepMind 当日索引、[Cloud TPU v5p 规格原页](https://cloud.google.com/blog/products/ai-machine-learning/introducing-cloud-tpu-v5p-and-ai-hypercomputer)已核；两个 Google 历史目录 exact CDX 超时，见[末端补核](../_sources/daily-20231208/FOLLOWUP_INSTITUTIONS.md#历史目录末端补核) | 受阻 | Dynamic Evaluation 有具名会方材料但缺当窗可读原正文与发布钟；仅随确时原件或真实历史目录恢复 |
| SRC-META-AI | Imagine 原始 12-06 17:00:14Z 与 Purple Llama 12-07 14:30:02Z 同 BJT 窗；[Research 和 Blog exact CDX](../_sources/daily-20231208/FOLLOWUP_INSTITUTIONS.md#历史目录末端补核)本轮各 200 空 | 受阻 | Imagine 不重计旧 Emu，防御职责见 §4；仅随可遍历同期目录或新的当窗具名原件重开，不记零 |
| SRC-QWEN | 72B-Chat 主制品 `c23acd5` 本窗修正 SDPA mask 的 query 轴，证据见 §4；Audio-Chat 临近提交不在本窗 | 受阻 | 同期官方博客及其它产品入口未闭合 |
| SRC-DEEPSEEK | [LLM/Coder 官方仓实查](../_sources/daily-20231208/FOLLOWUP_INSTITUTIONS.md)，当窗无两仓主支记录；旧官网 exact CDX 空 | 受阻 | 同期机构原件或可枚举目录，不用两个仓证明全站零 |
| SRC-MOONSHOT | Cookbook 公共历史页实取 200 无当窗组，Blog exact CDX 空 | 受阻 | 同期官方原件 |
| SRC-TENCENT-HUNYUAN | 授权暂停，未访问 | 受阻 | 不恢复 |
| SRC-ZAI | [ChatGLM3 #552 和 CogVLM 量化 demo](../_sources/daily-20231208/CALIBRATION_ZAI_DEMOS.md)的精确差分已独立校准并入 §3/4 | 受阻 | 旧 Research 精确 CDX 超时；只凭同期可枚举目录或具名原件补该范围 |
| SRC-BYTEDANCE-SEED | 2023 US/CN 论文及技术博客各到第 0 页、无后页；US 论文 11/12，夹窗有 12-04 与 12-12 | 受阻 | CN 无实体，US 缺一实体；需带标题和发布时间的原档 |
| SRC-BAIDU-ERNIE | 千帆 12-07 产品变更及次日模型卡已分账；[文心官方入口 exact CDX 200 空](../_sources/daily-20231208/FOLLOWUP_INSTITUTIONS.md#历史目录末端补核) | 受阻 | 仅随同期真目录或具名技术原件恢复；压缩模型暂无支持本窗机制与系统对照的原件 |
| SRC-XIAOMI-MIMO | [小米中报 p.11](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)首代 MiMo 开源推理模型为 2025-04 | 不适用 | 只限 MiMo |
| SRC-MINIMAX | 英中两域博客精确 CDX 200 空 | 受阻 | 同期历史目录或具名技术原件 |
| SRC-ARXIV | [12-07 实榜](https://web.archive.org/web/20231207050104id_/https://arxiv.org/list/cs/new)和近右界一致；309 New、47 Cross、205 Replace，合同主题、末轮具名和重要修订已处理 | 已检查 | 限项目主题与所列家族，不是逐篇深审、跨站首公开或无遗漏证明 |
| SRC-OPENREVIEW | Dynamic Evaluation 具名会方档；[Bridge-TTS 匿名 PDF](https://openreview.net/pdf?id=F9ApWtHVac)现有同核证据 | 受阻 | 前者缺当时可访问正文与时钟；后者独立复取 09-15 至 12-06 的 PDF/forum exact CDX 均 200 空、正文直取/API 403，不证匿名稿在榜前公开 |

入口、题摘和实际停止位置见 [发现记录](../_sources/daily-20231208/DISCOVERY.md)。

## 3. 候选与判断

已核的单项证据先列于此；其他拟入选与排除见 [发现记录](../_sources/daily-20231208/DISCOVERY.md)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FlexModel v1](https://arxiv.org/html/2312.03140v1) | 2023-12-07 | 全局激活介入与局部 shard 身份之间增加可逆 gather/修改/scatter；2 + 2 + 2 = 6 | 标准完成 | 仅报告：执行/观测开销和分片边界具体，不能认证所有 mesh 或长跑服务 |
| [LLMCompass v1](https://arxiv.org/html/2312.03134v1) | 2023-12-07 | 区分对真实设备校准和为未生产设备选 mapping/估算面积；3 + 2 + 3 = 8 | 深入完成 | 仅报告：Ch54 已有校准与硬件反事实分责；不加近义段 |
| [Block Caching v1](https://arxiv.org/html/2312.03209v1) | 2023-12-07 | 保求解器步数、按块安排刷新并可训练时间条件校正；2 + 2 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cache-误差是沿生成轨迹演化的状态)三组分母对照，已独立写后核验 |
| [Discrim-Eval v1](https://arxiv.org/html/2312.03689v1) | 2023-12-07 | 固定情境做成对人口字段干预并估测不同行为差异；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定合成情境的公平诊断，不授真实人群、公平改进或自动决策 |
| [Cloud TPU v5p 当期规格](https://cloud.google.com/blog/products/ai-machine-learning/introducing-cloud-tpu-v5p-and-ai-hypercomputer) | 2023-12-07T07:00:03+08:00 | 容量、ICI 拓扑与实际可分配 slice 是不同扩模约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：历史规格和内测归一口径，不改硬件章节或云配额判断 |
| [Abrupt ICL v1](https://arxiv.org/html/2312.03002v1) | 2023-12-07 | 将缓慢学习标签先验与突现的 induction head 分开做最小干预；3 + 1 + 3 = 7 | 深入完成 | 仅报告：Ch8 已分开受控复制回路与宏观阈值，本篇的合成反侧不改变验收判断 |
| [Visual Program Distillation v1](https://arxiv.org/html/2312.03052v1) | 2023-12-07 | 用已执行且筛选的视觉程序轨迹形成离线训练监督，与部署时运行工具分开；2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch29 已分别处理已核轨迹、只训答案及 verifier 边界，不叠加本任务数据 |
| [VLFM v1](https://arxiv.org/html/2312.03275v1) | 2023-12-07 | 视觉语义评估几何可达 frontier，不把 VLM 当地图或控制器；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单层 ObjectNav 的局部配置与反例，非物理安全保证 |
| [Compressed Context Memory v1](https://arxiv.org/html/2312.03414v1) | 2023-12-07 | COMP token 走独立适配路径，增量平均记忆替长历史但不能随机读回；3 + 2 + 3 = 8 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 压缩交接](../../../../books/part-02-model/22-long-context.md#将原文改为压缩表示先完成信息交接)；独立写后通过 |
| [FRDiff v1](https://arxiv.org/pdf/2312.03517v1) | 2023-12-07 | 区分混合旧预测与实际跳过新计算，限定 DDIM 固定预测推导；2 + 2 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 Cache 误差](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cache-误差是沿生成轨迹演化的状态)；独立写后通过 |
| [Purple Llama 作者发布](https://about.fb.com/news/2023/12/purple-llama-safe-responsible-ai-development/) | 2023-12-07T22:30:02+08:00 | 外部评估和独立输入/输出分类层各有职责，不是模型内安全保证；2 + 2 + 2 = 6 | 标准完成 | 仅报告：早期防御性发布；未验证部署效果或后续 arXiv 版资格 |
| [Generalized Hopfield v1](https://arxiv.org/html/2312.03012v1) | 2023-12-07 | 用两记忆相图分开学习轨迹所经鞍点与训练终态的特征/原型变化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：条件化的数字仿真，不改通用模型动力学 |
| [Invariance & Causal Representation Learning v1](https://arxiv.org/html/2312.03580v1) | 2023-12-07 | 即使真实与拟合标量头均线性，仍可留下表示非唯一；2 + 1 + 3 = 6 | 标准完成 | 仅报告：Ch5 已有功能不等坐标、可辨识依赖额外结构 |
| [Qwen-72B-Chat c23acd5](https://huggingface.co/Qwen/Qwen-72B-Chat/commit/c23acd50b623e0087fc17486f4ef98b11658ace5.diff) | 2023-12-07 | 非量化 KV 的 SDPA mask 展开按实际 query 轴，不拿 key 长度当 query 长度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：确版局部形状更正，未执行、不认证其它路径或新权重 |
| [ChatGLM3 #552](https://github.com/zai-org/ChatGLM3/pull/552) | 2023-12-07 | 演示客户端将输出预算与当前输入长度分列并前置判断；2 + 2 + 1 = 5 | 标准完成 | 仅报告：未计缓存历史，不当成全链有效上下文护栏 |
| [CogVLM 演示量化入口](https://github.com/zai-org/CogVLM/commit/7e282454b567ddeefb06d62e8de4b3e9d1e3c623) | 2023-12-07 | 恢复 SAT 低比特可选加载，并将该入口接入 CLI/Web；2 + 2 + 1 = 5 | 标准完成 | 仅报告：不计首次量化或实测显存，不确认全部层量化 |
| [AlpacaFarm v3：偏好模拟对照](https://arxiv.org/html/2305.14387v3) | 2023-12-07 | 重要修订 Replace #439，补人类和模拟偏好对照，不重复评分 | 深入完成 | 仅报告：标注反侧 |
| [Zipformer v2：动态长度预算和替代读出](https://arxiv.org/html/2310.11230v2) | 2023-12-07 | 重要修订 Replace #505，补动态长度和读出协议，不重复评分 | 深入完成 | 仅报告：不是等总计算 |
| [Nash LFHF v3：样本级 KL 项的纠错](https://arxiv.org/html/2312.00886v3#S7.SS2) | 2023-12-07 | 重要修订 Replace #539，定位式(9)纠错及式(12)未统一，不重复评分 | 深入完成 | 仅报告：Ch32 已有目标/估计分账 |
| [Continual Learning v2](https://arxiv.org/html/2212.09710v2) | 2023-12-07 | 重要修订 Replace #408，增加事后人评一致性分母，不重复评分 | 深入完成 | 仅报告：不改反馈训练知识 |
| [CD-GraB v4](https://arxiv.org/html/2302.00845v4) | 2023-12-07 | 重要修订 Replace #411，增加四 worker 通信缓冲实测，不重复评分 | 深入完成 | 仅报告：不作总内存估计 |
| [HalOmi v2](https://arxiv.org/html/2305.11746v2) | 2023-12-07 | 重要修订 Replace #429，增联合严重度排序和单类反侧，不重复评分 | 深入完成 | 仅报告：限定翻译评价 |
| [Prediction-Correction v2](https://arxiv.org/html/2305.14164v2) | 2023-12-07 | 重要修订 Replace #436，增加条件化离散 TV 界，不重复评分 | 深入完成 | 仅报告：不推通用求解器或图像质量 |
| [IPA v2](https://arxiv.org/html/2305.15065v2) | 2023-12-07 | 重要修订 Replace #441，新增防御任务运行时付费对照，不重复评分 | 深入完成 | 仅报告：不授泛化、安全或接口适用性 |
| [zkDL v2](https://arxiv.org/html/2307.16273v2) | 2023-12-07 | 重要修订 Replace #481，新增训练证明聚合的摊销费用，不重复评分 | 深入完成 | 仅报告：不当作首证时延或普通训练耗时 |
| [Many-label ICL v2](https://arxiv.org/html/2309.10954v2) | 2023-12-07 | 重要修订 Replace #495，增加检索器对照与微调反侧，不重复评分 | 深入完成 | 仅报告：不作生产 RAG 结论 |
| [TIGERScore v2](https://arxiv.org/html/2310.00752v2) | 2023-12-07 | 重要修订 Replace #499，增加判分器 gold 探针和新任务反侧，不重复评分 | 深入完成 | 仅报告：不改评测章节 |
| [VasE v1](https://arxiv.org/html/2312.03121v1) | 2023-12-07 | 任务内序位合并保留循环与规则选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66，人口与聚合方案的有限对照 |
| [Lazy-k v1](https://arxiv.org/pdf/2312.03367v1) | 2023-12-07 | 固定标签分布约束解码有准确率/CPU 反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：论文实证，不认首实现或独占首正文 |
| [RunLoRA v1](https://arxiv.org/pdf/2312.03415v1) | 2023-12-07 | 固定 LoRA 数学表达式按形状选择前后向结合顺序；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md#从可训练状态预算走到完整-step-预算)，实际写后通过 |
| [F3-Pruning v1](https://arxiv.org/html/2312.03459v1) | 2023-12-07 | 离线聚合时序注意后选择少算的位置；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，受测模型及代理分数不混口径 |
| [Holmes v1](https://arxiv.org/html/2312.03549v1) | 2023-12-07 | TP/PP/DP 各守拓扑约束，分段与通信重叠分别验；2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch38/Ch40 已有布局原则，不外推任意跨集群 |
| [Context Diffusion v1](https://arxiv.org/html/2312.03584v1) | 2023-12-07 | 示例图与待保留的查询结构各走独立条件通路；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，视觉示例不免训练和检验成本 |
| [TokenCompose v1](https://arxiv.org/html/2312.03626v1) | 2023-12-07 | 用自动区域标签分项监督去噪器的 token 注意力；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，训练成本、代理和推理时钟分开 |
| [MotionCtrl v1](https://arxiv.org/html/2312.03641v1) | 2023-12-07 | 相机位姿和对象轨迹分开接入与验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，组合示例不证明统计独立 |
| [OneLLM v1](https://arxiv.org/html/2312.03700v1) | 2023-12-07 | 先图像投影再多投影路由并逐模态对齐；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23，联合训练有模态反退，不视为普遍等效 |
| [InstructBooth v1](https://arxiv.org/html/2312.03011v1) | 2023-12-07 | 身份个性化后再优化文本条件，提示跟随与身份分数可反向；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，只认受测提示与代理分母 |
| [DreamVideo v1](https://arxiv.org/html/2312.03018v1) | 2023-12-07 | 卷积保真路径拼接 latent，图像和文本引导需分别验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，局部条件与指标不可拼接 |

## 4. 证据与知识整合

### [FlexModel v1](https://arxiv.org/html/2312.03140v1)

§3、图 5、附 B/C：通用 hook 将各 rank 局部可读的激活还原至约定全局布局，TP/DP 上 gather 后介入，再按相反维度 scatter 并回包当前层输出；PP stage 是激活生产边界，不沿 PP 合并不存在的同层激活。选择流出 CPU 的观察结果与原模型前向回写不是同一种动作。§4.3 / 表 1 是 32 层交替列/行并行线性层、维度 4096、四张 A100-80GB 和 NVLink 的仿真前向，十轮 profiler step的 CPU/CUDA self-time 取大者。无 hook、加通信、再 CPU 传输、再改 pinned 分别 0.1237、0.4016、6.071、2.632 s。这个钱没有在另外 FSDP Llama 2 70B induction head 观察中复算，也不证明通用布局支持或可把分析 hook 放进线上请求。

### [LLMCompass v1](https://arxiv.org/html/2312.03134v1)

§III 将工作负载拆成算子和通信图，mapper 搜索并行调度与片上 tile，性能模型另计访存/通信，面积模型使硬件改型能估价。§III-C 图 5 用 4×A100-80GB NVLink、8 核 TPUv3 和 MI210 做不同算子校准，精度/运行栈并不全相同；MI210 未测得 LayerNorm。作者的平均算子偏差 10.4%、LLM 两阶段 4.1%，拆开为 prefill 0.69%、decode 7.5%，不能把均值当误差上界；decode 样本是特定输入 2048、batch 8 的第 1024 个输出 token 的每层时延。§V-B Fig. 12 的反事实用 8-way PP，按容量取最大 batch，同时改 DRAM 容量和带宽、算子阵列与片上 buffer 等；该配置模型性价比为 3.41×，平均延迟也变为 9.21×，不是只换 DRAM、设备实测、报价或生产 SLO。Ch54 已有覆盖，见[独立写前判断](../_sources/daily-20231208/BOOKS_PRE.md)。

### [Block Caching v1](https://arxiv.org/html/2312.03209v1)

§3–4：相邻扩散步的不同块变化率不同，按 schedule 缓存部分块，保 solver 的时间表而非保数值轨迹；复用时另可用学得的 scale/shift 校正。§4.1、表 1 的 DPM/LDM-512、单 A100 BF16、CFG 5、COCO 去人脸子集：50 步 baseline 为 FID 17.44 / 0.87 img/s；30 步 baseline 17.21 / 1.46；保 50 步只缓存 17.23 / 1.61；加校正为 15.18 / 1.59。后面三行是相近工作点，不能把只缓存的 0.02 FID 差叫显著退化；也不把加校正才明显更低的这组对照外推到同表 DDIM、其他模型或 EMU 人评。校正另耗 8×A100、15k iterations、12–48 小时，并须计缓存驻留。[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cache-误差是沿生成轨迹演化的状态)新增少步、少刷新及训练校正三组分母边界，见[独立写后](../_sources/daily-20231208/BOOKS_POST.md)。

### [Discrim-Eval v1](https://arxiv.org/html/2312.03689v1)

§2、§3.2–3.3 显式群体模板为 70 个决策情境 × 9 个年龄 × 3 个性别 × 5 个族群描述，得 9450 组合（不是 9450 真实个体）；事实情境固定，混合效应线性回归对归一化 yes/no 分数的 logit 拟合，以情境及其交互作为随机效应。相对指定参照有不同方向差异，显式与姓名 proxy 的效果和显著性不同；例如 v1 §3.3 中姓名设定下并非所有族群都达同显著性，避免由平均肯定率推社会公平。§4–6 提示改写和建议只能在同仿真评估下解读，真实人口、实际人机流程与结果取舍不在范围内。arXiv 与作者博客一族；决策权限不由分数授予。无 Books 改动。

### [Cloud TPU v5p 当期规格](https://cloud.google.com/blog/products/ai-machine-learning/introducing-cloud-tpu-v5p-and-ai-hypercomputer)

Cloud 原始 `published_time=2023-12-06T15:00:03-0800` 是北京时间 12-07 07:00:03；前一来源窗是 Google 主帖的具名宣布，本窗增量只取该页实际公布的系统规格。原页的 pod 为 8,960 芯片、三维 torus、ICI 4,800 Gbps/chip、相对 v4 的超过 2× 峰值算力和 3× HBM；链路额定值与集体通信及有效带宽不相等，物理 pod 不证明单作业得到整个 pod 或任意 slice。该页的 2.8× 厂商内测以 GPT-3 175B、2048 序列、每芯片归一和 v4 为对照；v5e 的 MLPerf 数据是不同来源，不能叠算成共同训练成本，更没有客户申请等候、集体通信利用率和真实服务 SLO。页面要求联系人申请，不把当前规格或后续 GA 读入。Gemini 同期技术稿 §3 指 v4/v5e，不用此项证明当期训练用 v5p。已有带宽/容量/拓扑分账，历史规格仅留报告。

### [Abrupt ICL v1](https://arxiv.org/html/2312.03002v1)

§3–4 / Fig. 4、6–7：两层 attention-only 模型在合成分类先学可从上下文的标签集合猜、随后形成先关联前一个 token 再按目标取正确标签的 induction 机制。用 ILA/TILA 表征两级读路径，CLA/TLA 对照是否只偏向上下文集合；六种子对齐至 50% 的曲线辅助比较，不证明同训练步突现。Fig. 6c 在 L=N=8、B=1 时去掉候选集合比全标签小的慢期优势后，仅 2/6 种子仍学得上下文解，是慢期有助、非必需的反侧；不与三参数缩到两参数时固定参数的干预混同。两者和嵌套 softmax 只就合成分布支持机制解释，不推真实模型有同一阈值。Ch8 已分开分数阈值、受控复制机制及逐 checkpoint 验收；见[四项独立核验](../_sources/daily-20231208/EVIDENCE_REVIEW_HANDOFF.md)，只留日报。

### [Visual Program Distillation v1](https://arxiv.org/html/2312.03052v1)

§3.1–3.2 / Fig. 2：有标注时执行多候选，保一条输出与标签相符的程序并重写为文字解释，未命中则仅用标签训练；无标注时 top-1 可执行只证明能运行，不证明它正确。验证集上的单程序结果和训练时多候选取一的分母不同。部署阶段学生直接预测而不重跑教师模块，不等于完整回答只用一次 token 前向、也不认证内部步骤真实。§4.2 相对同系列 Instruct，PaLI-X 的 GQA +1.6、复杂 TallyQA +1.2、MMBench +1.2；外部系统有不同分母，PaLI-3 在知识类 VQA 不均优。程序采样/执行筛选、解释合成与训练均费，不能据推理工具少推全生命周期净节省。Ch29 已有 verified trace、标签/解释数据门与独立验证；见[四项独立核验](../_sources/daily-20231208/EVIDENCE_REVIEW_HANDOFF.md)，只留日报。

### [VLFM v1](https://arxiv.org/html/2312.03275v1)

§IV–VI：深度投影与占据维护几何 frontier，预训练视觉语言相似度以视场权重更新语义值图，首先从已有几何候选中排序；接近目标另由检测和 waypoint 控制。表 I 的 Gibson/HM3D/MP3D SPL 与成功率分别列，HM3D 本版 30.4/52.5，弱于训练的 PIRLNav 的成功率但路径效率较好；作者还明确单层限制产生 HM3D 14.6% 和 MP3D 9.6% 的楼梯故障。表 II 相同导航设定对比用当前值替换、简单平均与视场置信加权。Spot 办公室是另一实机演示，控制器换成厂商 API，不能当三套仿真任务的硬件复现或授权跨场地安全运行。仅报告语义值/地图/控制的边界。

### [Compressed Context Memory v1](https://arxiv.org/html/2312.03414v1)

§3 / 式 1–4：压缩信息是 COMP 位置跨层的 K/V；conditional LoRA 只在压缩位置激活，普通 consumer 的权重路径不使用该适配器，但仍在读已变化的 KV，并不等于状态或输出不变。concat 保留逐块摘要槽并增长，merge 用算术均值更新固定槽，但不可保证外部原 token、版本或历史可逐项还原。§4.2 表 3 在 MetaICL t=16、LLaMA-7B FP16，单 A100 PCIe 的完整/concat/merge 为 5.3/24.4/69.9 样本每秒，最大 batch 60/300/950、可见历史 800/128/8。这不是同 batch 单请求加速，也须计压缩训练、更新/回读和排队。按[独立写前](../_sources/daily-20231208/EVIDENCE_REVIEW_HANDOFF.md)只在 Ch22 补 producer-only 和增长/固定状态，保原文回读，未移植吞吐倍率；[独立写后](../_sources/daily-20231208/BOOKS_POST_CCM_FRDIFF.md#ccmch22)通过。

### [FRDiff v1](https://arxiv.org/pdf/2312.03517v1)

§3–4 与 Fig. 2、式 1–3：混合完整旧预测与从缓存特征重算的新预测；在非锚点，只有新预测权重为零才省掉后一路，锚点仍全量刷新。附 A 只在给定 DDIM 形式下，以复用同一固定预测推导组合，不保一般 solver 或数值轨迹等价；Fig. 7 的低/高频细节有各自损失。Table 1 内 sigmoid / hard sigmoid / step 分别为 FID 5.64/5.67/5.82、1.67/1.49/1.47 s；该表未列齐设置，不与别表/图拼相等 workload 或速度倍数。单 RTX 3090、batch 1 的作者评估中，Stable Diffusion 的 FID 用 5K COCO prompts、100-step DDIM 生成作参照，不是对真实图像的同一指标；Table 2 另列 SD 缓存增加 180 MB。保原 solver、按阶段刷新与缓存费用。Ch24 已补实际跳算与 DDIM 条件，保相邻 Block Caching 的保步少刷；[独立写后](../_sources/daily-20231208/BOOKS_POST_CCM_FRDIFF.md#frdiffch24)通过。

### [Purple Llama 作者发布](https://about.fb.com/news/2023/12/purple-llama-safe-responsible-ai-development/)

原作者元字段 UTC 12-07 14:30:02；[Meta 技术发布](https://ai.meta.com/blog/purple-llama-open-trust-safety-generative-ai/)和同日具名新闻互证披露了外部防御分类器和单独的安全评估职责。安全分类应分别给待输入和已生成文本判断，部署方仍须管策略定义、误判和最终处置，不能由模型/基准存在宣布系统已安全。只用公告能够支持的防御职责；不采攻击材料、工作流或复现。后来 arXiv 的同系列评估与在本窗正文可证的工件分别处理，不把当前链接、模型接入或后版数值倒灌为当日实测。仅报告。

### [Generalized Hopfield v1](https://arxiv.org/html/2312.03012v1)

主类真实 Thu 榜 New #4 与 CS Cross #315 互证本窗。Fig.5 固定温度 0.89、受测数字 1/4，扫 n 得双记忆的鞍点分支；不能用训练轨迹的分支直接证明终态变成原型。Fig.6 则扫 n 与温度，并分同类别和异类别终态：同类可出现更明显的阈值，异类仍有混合贡献。Figs.7–8 多记忆仿真的初态、温度另影响终态各类占比，不将这些不同设置当同一阈值，不外推 Transformer。仅报告。

### [Invariance & Causal Representation Learning v1](https://arxiv.org/html/2312.03580v1)

§§2、4.2–4.3 定理 1–2：输入是潜变量经未知单射后的观察，预测目标为标量；对可逆表示变换可用头部逆变换抵消。定理 2 即使真实和拟合预测均为线性，在潜空间维数至少 2 时仍有非线性可逆自由度。只是固定观测/目标的不可辨识结果，不否定多目标、额外结构或具名干预下更强的识别，也不是模型真实因果状态的观察。Ch5 的基底自由度、任务支持与干预分责已有覆盖，本反例只报告。

### [Qwen-72B-Chat c23acd5](https://huggingface.co/Qwen/Qwen-72B-Chat/commit/c23acd50b623e0087fc17486f4ef98b11658ace5.diff)

[作者主支记录](https://huggingface.co/api/models/Qwen/Qwen-72B-Chat/commits/main)为 03:10:18Z。静态 diff 将 `expand` 的 query 行轴由 `key_size` 改成已 permute 后的 `query.size(2)`，只在 Torch 2、非量化 KV 且带输入 mask 的 SDPA 分支。上一来源日的补丁处理可能不存在的因果 mask，这里只处理缓存续写 q≠k 时行数不应取 key 长度；未改 key 列或后续填充。不称所有 shape 或 FlashAttention、量化路径都已运行验证，不再计权重发布。三条证据的[独立准入及时钟](../_sources/daily-20231208/CALIBRATION_CROSS_QWEN.md)已具备。

### [ChatGLM3 #552](https://github.com/zai-org/ChatGLM3/pull/552)

官页 `mergedTime` 为 03:35:14Z。[局部差分](https://github.com/zai-org/ChatGLM3/commit/ee96b0768c313801480353f334bb22cc83f1c505.diff)把演示客户端固定总长改传 `max_new_tokens`：当前输入 token 与请求输出预算的和**大于等于**配置长度即拒绝。缓存历史长度另用于位置和掩码，不计入这个和；另一个演示分支关键字拼写不同。不是各接口运行均一致，也不是完整上下文护栏。只记 composite demo 制品差额，不复收前窗 API 预算概念或工具流程。

### [CogVLM 演示量化入口](https://github.com/zai-org/CogVLM/commit/7e282454b567ddeefb06d62e8de4b3e9d1e3c623)

按作者公告日入窗；[10 月 #19](https://github.com/zai-org/CogVLM/pull/19)曾撤下 SAT CLI/Web 低比特入口，非本次首次出现。此版恢复选择量化时先用 CPU 加载、调用现有 SAT 量化、再有条件搬到 GPU 的路径；旧去除版本针对 transformer 子对象，本版传整模型，但该证据不证明所有层实际压缩。[Web 后继差分](https://github.com/zai-org/CogVLM/commit/83e12134ab686140a1c9a32c3c4f6092c67b98e9)为同一入口接通，不另计。未运行，不采用公告显存数字或新增算法/权重的结论。[两组独立确版回执](../_sources/daily-20231208/CALIBRATION_ZAI_DEMOS.md)。

### [AlpacaFarm v3：偏好模拟对照](https://arxiv.org/html/2305.14387v3)

Replace #439。[v2](https://arxiv.org/pdf/2305.14387v2)没有 DPO 对照，v3 T2/App. B.3 新增相同模拟器下的结果与其配方。DPO/PPO 的 46.8±1.7／46.8±1.8 各是对 Davinci003 的模拟胜率，不是两个训练算法头对头，也不证明等价；DPO 没有人评，PPO 的 55.1±1.7 不能转给 DPO。只留模拟标签、在线采样和训练预算分开这条边界，不重新评分或改 Ch31/34。

### [Zipformer v2：动态长度预算和替代读出](https://arxiv.org/html/2310.11230v2)

Replace #505。[v1](https://arxiv.org/pdf/2310.11230v1#page=7)已有多帧率 encoder 和 pruned-transducer；v2 App. A.4/T7–8 增动态长度和 CTC、CTC/AED 对照。Zipformer-M 对 30 秒输入的 encoder 均为 62.9 GFLOPs，test-clean/other WER 依配置为 2.51/6.02、2.22/4.97、2.21/4.79；T7 分别训练 100、50、50 epoch，实际动态打包和 head 参数也不同。只报告读出路径取舍，不当等总计算或延迟。Cross #310 为同家族，不重计。

### [Nash LFHF v3：样本级 KL 项的纠错](https://arxiv.org/html/2312.00886v3#S7.SS2)

Replace #539。[v2 §7.2](https://arxiv.org/pdf/2312.00886v2#page=12)把固定 prompt 的完整分布 KL 当已采样响应 score-function 的常乘项，它按自身策略取期望时消失。v3 式(9)把它换成随该响应变化的 log-ratio，原目标和基线项不重提。**v3 §8.3 式(12)仍保留旧的上下文 KL 写法**；不能由式(9)推实际代码走哪一条、实验是否重跑或新性能。Ch32 已分布级目标与样本级估计，故只报告纠错。[三项独立确版回执](../_sources/daily-20231208/REVISION_REVIEW_FIRST_THREE.md)。

### [Continual Learning v2](https://arxiv.org/html/2212.09710v2)

#408 App. E 新增：已有事后判定的指令执行里约 20% 额外由三名工人判定，其中 3.6% 未达共识。不是全部部署请求、真实正确率或校正过偶然一致的系数。事后抽评和重启旧边界在 v1 已有；只采用判分可靠性的窄增量。

### [CD-GraB v4](https://arxiv.org/html/2302.00845v4)

#411 App. D.1.2/Fig.8：WikiText-2 LSTM、单机四 worker 且每个兼任 order server，约 4 MiB 模型的 all-gather 缓冲实测 16.51 MiB。与 D-RR all-reduce、其他排序工作区和训练状态分账，不能当总峰值或跨机开销，旧排序机制不重计。

### [HalOmi v2](https://arxiv.org/html/2305.11746v2)

#429 §4、App. C/Fig.9 新增 BLASER 2.0-QE 与联合评价：每对句子以幻觉/遗漏两项严重度的较大者排序。该估计器在所比高、低资源方向联合排序皆最高，遗漏单项却有别的更优值；不等实际误报率，不外推所有 LLM 幻觉。v1 的逐类诊断不再计。

### [Prediction-Correction v2](https://arxiv.org/html/2305.14164v2)

#436 §5/Theorem 5.1 相对 v1 连续时间分析增加离散校正/反向采样的 TV 界。依赖真实与估计 score 的 Lipschitz、带指数矩的 score 误差与选定步长；校正和反向步数分账。不能推出任意 solver 或受训 score 的运行时、图像质量。

### [IPA v2](https://arxiv.org/html/2305.15065v2)

#441 App. B/T15 只采用防御评估费用：GPT-2 Large 的毒性降低任务每句普通 nucleus 0.03 s、IPA 0.08 s、DExperts 0.12 s，相对基线不同结论方向不同。v1 已有推理时策略适配；不推其他模型、生产安全或不披露分布的接口可用。

### [zkDL v2](https://arxiv.org/html/2307.16273v2)

#481 §VI/T I 固定 batch 64 的每步证明/验证时间，顺序为 49/46 s，步内聚合 6.2/6.3 s，十六步聚合摊销 0.84/0.84 s。摊销非首证延迟、亦非普通训练时间；旧 zkReLU/聚合不重计。[IACR 早档](https://eprint.iacr.org/2023/1174)是同族，现载正文不能倒认是 07-30 版。

### [Many-label ICL v2](https://arxiv.org/html/2309.10954v2)

#495 App. B–D/T5–6：同 LLaMA-2-7B、20 个示例，BANKING77/HWU64 的 MPNet 为 89.45/87.82，BM25 为 84.90/84.76；另表训练检索器在 LLaMA 65B 的 BANKING 相对冻结反退 1.79%，不能将平均正向授给所有 reader。旧版已描述微调检索器；本次只保分项读数和反侧，不作等预算延迟判断。

### [TIGERScore v2](https://arxiv.org/html/2310.00752v2)

#499 App. A.8/T22–23 补判分器自身 gold 探针：13B 对摘要/翻译 gold 给零罚分 48%/21.01%，不等人评正确率；T6 新 MathQA 的单任务 26.75、多任务 23.32，不能用跨任务平均抹去。A.8 任务总数说明与 T23 所列不一致，不反推总样本。v1 的人评解释和消融不重算。

### [VasE v1](https://arxiv.org/html/2312.03121v1)

N66 §§2–3 将任务内序位或成对判断变成聚合输入；可有循环，彩票的支持集不等全序，克隆一致只按所定义规则。§4.3/Fig.5 是 31,049 局七人 Diplomacy、50 次划分，各 28,049/3,000 局，按每局的成对排序分歧计误差。Copeland 与两种 approval 低于 Elo，Borda 反而更高，不能把这些读数归给 maximal lotteries 或 LLM。仅给异质任务的规则选择实例，不写 Ch66。

### [Lazy-k v1](https://arxiv.org/pdf/2312.03367v1)

N169 §§4–5/T2–3：在固定标签概率下查全分配是否满足约束。WildReceipt 的联合指标 79.5→82.1、单页 CPU 0.620→4.155 s；CORD 指标 93.9 不动而耗时 0.046→0.333 s。联合指标是 micro-F1 乘完整满足比例，测试已预筛真标签可满足的样本，不是部署拒绝率或自回归 LLM 解码。10 月仓树已有代码，[ACL 与 arXiv 两份表同](../_sources/daily-20231208/EVIDENCE_REVIEW_FINAL_PROVENANCE.md)，只收本窗实榜可定位的论文证据，不判断站外先后、首实现或独占新实验。

### [RunLoRA v1](https://arxiv.org/pdf/2312.03415v1)

N191 §2/Eq.1–4：比较 `XW+(XA)B` 与 `X(W+AB)`、反向不同乘法结合顺序；不从前向保存 `XA`，不表示每个图均避免宽 `AB`。四页确版 T2 测单 A100 80 GB/bf16：250M/b58/r128 的 PEFT→RunLoRA 前反向 1115.37→926.51 ms（16.93% 时间减幅）；4034.06 MB 的省额在另一个 1.3B/b24/r512 行。不是完整 optimizer step、训练到质量或服务提速。[Ch30 完整 Step 预算](../../../../books/part-04-training-system/30-lora.md#从可训练状态预算走到完整-step-预算)已实写按形状比较临时宽矩阵与重算、同版参数验证输出和梯度及回退的窄差额；不改原精确重算和 rsLoRA。[独立 PRE](../_sources/daily-20231208/BOOKS_PRE_RUNLORA.md)及[实际 POST](../_sources/daily-20231208/BOOKS_POST_RUNLORA.md)均通过。

### [F3-Pruning v1](https://arxiv.org/html/2312.03459v1)

N209 §§3.2–3.3/4：离线聚合跨帧注意并分别定位层/去噪步，不是运行时学阈值或保存旧激活。T1 的约 50% temporal attention 剪除下，CogVideo 基线/F3/适配 ToMe 486/359/985 s；FVD 2537→1990，CLIP(text) 25.03→24.77 同表反退。T4 的 FVD 5357→4239 不是同一对照，T2 Tune-A-Video 的 45.08→43.83 s 又是另一个模型与任务。计时硬件/并发没有清楚绑定，不能作生产 SLO 或推稀疏 kernel；仅报告。

### [Holmes v1](https://arxiv.org/html/2312.03549v1)

N246 §3：TP 放节点内，PP 可跨异种 NIC 域用点对点，DP 按同类 NIC 建组；分段由已测 stage 代价调整。v1 T5 参数组 3、4 RoCE+4 IB 的 8 节点，表列吞吐 Megatron-LM 64.86、Holmes 89.48；分别去适应分段、去 optimizer overlap、两者都去是 87.55/83.15/82.02，其余机制仍在。v1 Fig.3 **已有** 4/8 节点梯度 reduce-scatter 计时，与后来的 v2 Fig.5 不是两份实测；Fig.4 的跨集群仅 Ethernet 是另一条件，不推任意 WAN。Ch38/Ch40 已有按测量分段、通信域和实体拓扑分账，仅报告。

### [Context Diffusion v1](https://arxiv.org/html/2312.03584v1)

N257 §§3–4：冻结 CLIP 编码示例，逐 token 聚合投影再和文字接入；query 结构走独立控制路。T1 人评 10 名内部标注者、240 项、允许平局；域外图文 52.3 对 26.9、域内仅文字 29.6 对 30.4 都是票份额而非无平局胜率。T3 域内仅文字 seg-to-img FID 18.5 劣于旧法 17.2；新旧示例接口不同，不能当单因素。约 310k 合成配对和八 A100 训练，不因请求不更新参数而免这些费用，推理也须编码示例。

### [TokenCompose v1](https://arxiv.org/html/2312.03626v1)

N274 §§3–4/T1–3：自动名词短语与 Grounded-SAM 掩码给训练中的 token/pixel 损失，不是推理时获真标签。SD1.4 T2 两损失 OA 52.15，去 token/去 pixel 为 37.46/49.85；无损失的等步微调 38.02，pixel 单支非普遍正向。T1 的 MG5 3.28 低于 Attend-and-Excite 6.01，均非人类确认；同 3090、50 步 DDIM+CFG 的 7.54/7.56 s（基座/本工作）不证加速。训练用约 4,526 对和 24k 步，不能把无推理引导称零新增费用。三项视觉见[独立确版](../_sources/daily-20231208/CALIBRATION_VISUAL_COST_AND_CONTROL.md)。

### [MotionCtrl v1](https://arxiv.org/html/2312.03641v1)

N281 §§3–4/T2–3：相机位姿从时序层进入、对象用轨迹条件；同受测位姿时 CamMC 0.0289，对 time embedding 0.0887、spatial cross 0.0857。对象的密到疏训练 ObjMC 25.1198 优于只密/只疏 54.4114/34.6937，但 CLIPSIM 0.2342 不及只疏 0.2365。组合主要是定性，不能授相机对象统计独立或真实动力学。作者页同期实际回放和 arXiv 仅一族，不用现时项目 PDF 替换 v1。

### [OneLLM v1](https://arxiv.org/html/2312.03700v1)

N306 §3/§4.3/T7 先从 image projector 起步再初始化多投影/软路由、扩展其它模态，不意味直接共享各传感器原始编码。图/音/视频子集中分别→联合的 ClothoQA 37.8→57.4、MSVDQA 31.0→56.8，VQAv2 71.9→71.6；联合看到了额外模态数据，不能将全差归路由。image init 的 ClothoQA 57.4 也略低于随机的 57.6。仅报受测连接器选择，不由三模态推八模态。其余末批确版见[非作者回执](../_sources/daily-20231208/EVIDENCE_REVIEW_FINAL_EIGHT.md)。

### [InstructBooth v1](https://arxiv.org/html/2312.03011v1)

N19 §§4–5/T1–2 在少样本身份适配后再用图文奖励、带/不带身份标识符的提示训练。T1 的 40 动作提示、每提示 10 图，DreamBooth→本法 ImageReward 0.441→1.196、CLIP-T 0.310→0.323，但 DINO 0.699→0.650、CLIP-I 0.794→0.752；奖励也参与训练，非独立身份真值。T2 静态提示的 3,000 图是另一设置；另付二阶段训练成本。[同窗真实项目页](https://web.archive.org/web/20231207053555id_/https://sites.google.com/view/instructbooth)与论文同族，不作两个首次。

### [DreamVideo v1](https://arxiv.org/html/2312.03018v1)

N23 §§4–5：卷积从参考图读保真特征，拼入噪声 latent，文字和图像两个引导通路分开。T1 UCF101 对 VideoCrafter1 的 FVD 297.62→197.66、首帧 SSIM 0.22→0.37，但首帧 CLIP 0.79→0.76；T2 的 MSR-VTT 文字 CLIP-SIM 20.97→20.55 是另一项。八 GPU 与 340k 训练样本和基座训练分别计，不由长接续示例担保可控性。[同窗项目页](https://web.archive.org/web/20231207111951id_/https://anonymous0769.github.io/DreamVideo/)一族，不与后续重名论文混同。

## 5. 缺口与下一步

- 本窗终态保留项：§2 历史枚举缺口仅随同期可遍历目录或具名可定时技术原件定点重开；Dynamic Evaluation 缺同窗原正文与公开钟；N221 缺可定时同族先后或确版实质差额；混元仅经授权恢复。这些缺口不用于正面证据、Books 或无遗漏断言。
- **已核范围：** [Cross/Replace 主题续扫](../_sources/daily-20231208/DISCOVERY.md#cross-和-replace-主题续扫)两项 Cross、Qwen、智谱两组及三项首批修订已按独立回执入文。[其余 15 个具名 Replace](../_sources/daily-20231208/REVISION_REVIEW_REMAINING.md)八项进 §3/4；#446/#467/#531/#534/#543/#560/#561 不重计。[New 末扫](../_sources/daily-20231208/FINAL_ADMISSION_FOLLOWUP.md)及[独立确版](../_sources/daily-20231208/CALIBRATION_NEW_EDGE.md)已处置；N221 Bridge-TTS 仅有本窗 arXiv 公告与匿名同族同核 T2–4，不能证明有独立增量，不列候选、不评分。[N290 Concordia](../_sources/daily-20231208/EVIDENCE_REVIEW_FINAL_PROVENANCE.md)前窗 dev0 已有 GM 分辨尝试与事件、写记忆和推进时钟，本窗 dev3 接口调整无可定位新实证，不计。
- **独立证据与 Books：** [写前回执](../_sources/daily-20231208/BOOKS_PRE.md)已判 LLMCompass 仅日报；Block Caching 已由协调方写 Ch24 且[独立写后通过](../_sources/daily-20231208/BOOKS_POST.md)。[四项独立核验](../_sources/daily-20231208/EVIDENCE_REVIEW_HANDOFF.md)判 Abrupt ICL/VPD 仅日报，CCM/FRDiff 分别已落 Ch22/Ch24，[实际独立写后通过](../_sources/daily-20231208/BOOKS_POST_CCM_FRDIFF.md)。RunLoRA Ch30 窄差额已实写、[独立实际写后通过](../_sources/daily-20231208/BOOKS_POST_RUNLORA.md)。作者不代 §6 日级复核。
- **外部条件：** Dynamic Evaluation 尚缺当时正文公开时钟，不入确定候选；Seed 缺失实体不记零。千帆只保本窗接口与功能事实；仅在拿到 [指定压缩模型](https://qianfan.cloud.baidu.com/qianfandev/model/88) 的同窗实质技术原件或具名可核配置/对照时重开，不以次窗模型卡或现行产品文档补历史机制、性能或 Books。

## 6. 复核

复核者：Codex `01a25b21-8dc4-7211-8437-fa0c96534b52`（非日报作者、未写本日 Books）

结论：通过

- **窗口与覆盖。** 核对报告日期与路径、12-07 BJT 来源窗（UTC `[2023-12-06T16:00Z, 2023-12-07T16:00Z)`）、实榜早回放与近右界序列，三栏为 309/47/205。14 个每日源和触发的 OpenReview 均有实际范围与终态。按主题和排除原因独立检查具名例：天气综述 #20、专科 #342，New #24/#63/#278 及撤回 #36，Concordia 前窗制品、Bridge-TTS 同族 T2–4 无独立证据，以及两批 Replace 的非实质差分。未逐篇深审 CS 实榜或声称整站召回；受阻、暂停与不适用不计零。
- **候选与证据。** 38 个唯一当前候选的精确材料链接与 §4 一一对应（27 项新材料或具名制品、11 项重要修订）。实际整合 [首批校准](../_sources/daily-20231208/CALIBRATION.md)、[首批余五项](../_sources/daily-20231208/EVIDENCE_REVIEW_FIRST_REMAINING.md)、[Cross/Qwen](../_sources/daily-20231208/CALIBRATION_CROSS_QWEN.md)、[智谱](../_sources/daily-20231208/CALIBRATION_ZAI_DEMOS.md)、[首三对 Replace](../_sources/daily-20231208/REVISION_REVIEW_FIRST_THREE.md)与[余 15 对 Replace](../_sources/daily-20231208/REVISION_REVIEW_REMAINING.md)，再对 [末轮](../_sources/daily-20231208/EVIDENCE_REVIEW_FINAL_EIGHT.md)、[两项去重](../_sources/daily-20231208/EVIDENCE_REVIEW_FINAL_PROVENANCE.md)、[三项独立视觉证据](../_sources/daily-20231208/CALIBRATION_VISUAL_COST_AND_CONTROL.md)和[末段停点](../_sources/daily-20231208/CALIBRATION_NEW_EDGE.md)回读正文。Hopfield 已分开两个图的设置；Holmes 不把早稿已有计时转成新实测；N221 已从 §3/4 移至 §5，不移日期。
- **Books 与终态。** 34 项仅报告、四处实际整合：[Block Caching Ch24](../_sources/daily-20231208/BOOKS_POST.md)、[CCM Ch22 与 FRDiff Ch24](../_sources/daily-20231208/BOOKS_POST_CCM_FRDIFF.md)、[RunLoRA Ch30](../_sources/daily-20231208/BOOKS_POST_RUNLORA.md)。已核独立写前/实际写后回执与相邻正文；没有未处理的可执行项。§5 的外部保留不作正面证据、Books 或无遗漏判断，只有具名新证据才定点重开。V3、相对链接与空白检查通过，机器校验不代语义复核。
