# 2025-07-15 · 作者分批证据及 Books 判断

下列是本日 New 家族及具名 Replacement 的作者审阅，不是独立复核。New 引用精确 v1，修订分别给出版本。未运行代码、训练或复现；除明确列出的配置，精度、长度、批次、并发或 SLO 未披露时不得补造。评分和处置见[日报](../../15/README.md)。作者只读比较书稿；主会话负责实际 Books 窄差额。

## A · 推理执行

### 08771 BlockFFN

[v1 §3–4、Tab. 5–6、App. G/H](https://arxiv.org/html/2507.08771v1)。ReLU/RMSNorm 解耦激活支持与权重大小；局部目标提升相邻 token 的路由重叠，块级目标约束总体稀疏。Tab. 5 中 AL+CS 与仅 CS 相比，单 token 稀疏反而较低（80.54% 对 81.67%），8-token 块却更稀疏（71.38% 对 67.56%），PPL 14.88 对 15.66。只依据 active params 选运行形态会错过这个方向反转。Tab. 6 的 2.8B GQA BlockFFN、Jetson Orin NX 16GB、Spec-Bench 六单项平均：FR-Spec AR 12.84、EAGLE-2 22.36、单 token 稀疏 40.36、32-token EAGLE-2+稀疏 47.17 tok/s；3.67×分母是 FR-Spec AR，不是等质量云服务的端到端延迟。翻译 39.18 低于单 token 40.39，对应较短接受长度 2.17。训练邻接块并不直接优化整个草稿树并集。固定质量、通用设备、并发 SLO 均未建立。

**唯一 owner `MODEL-MOE` [Ch21](../../../../../books/part-02-model/21-moe.md#router-连续性必须与-expert-residency-共同设计)**：已有逐 token assignment 到 expert rows 和实际 dispatch 成本，[Ch48](../../../../../books/part-05-inference-system/48-speculative-decoding.md)已有 accepted progress 对比 verification 成本。新差额是**训练可改变 verifier 工作集的专家并集，且接受长度能翻转 routing locality 对实际执行的收益**；不是新增 verifier 语义。已按独立反馈针对 Tab. 5、6 与 App. G/H 局部深化。主会话已保存（`LOCKED`）；Avicenna 实读 POST 并通过，无需改动；作者不代签日级验收。

### 08143 Compactor

[v1 §3.1–3.5、§4、§5.4–5.5](https://arxiv.org/html/2507.08143v1)。先按近似 leverage score 对 K 中的贡献选条目，右侧 sketch 降低计算与内存但也削弱近似界；与固定保留率分开，另用上下文压缩导致的 NLL 变化拟合可接受保留量。RULER-4K 拟合，LongBench 英文定 query 子集检验；Llama 3.1-8B Fig. 7、作者约 5% NLL 容忍下平均约保留 37%，SnapKV 72%。ANOVA 不拒绝差异不是等效证明。UUID needle 反例提示不可压缩输入；同 LongBench 文档先微调不是新文档泛化证据。H100 80GB 计时是评分/局部开销，不直接支持 P95 或整机显存降 63%；原 prefill、打分/拟合、gather/copy 与回退另计。

**唯一 owner `INFER-KV-CACHE` [Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从统一额度到随-workload-变化的保留预算)**：已有固定总预算下的选择粒度及压缩质量独立回归；差额是无需未来 query、以当下 context 的退化代理决定是否放宽单文档保留量，而不是用同一固定压缩率。采用只能写为有回退的经验控制，不写 quality guarantee。为该差额定点加深 §3.5/§5.4。主会话已保存（`LOCKED`）；Avicenna 实读 POST 并通过，无需改动；作者不代签日级验收。

### 08523 InferLog

[v1 §3.2、§4.1、Fig. 11、Tab. 4](https://arxiv.org/html/2507.08523v1)。先按历史模板匹配选 ICL 示例，允许把同模板示例的具体值改成历史前缀并重排，真实 KV 仍只在字节/token 兼容后命中；另调 vLLM scheduler。Qwen2.5-14B、A40 48GB、vLLM 0.6.3、Loghub-2k 16 系统、5 个示例与默认 100 并发/2,000 请求。相对自带 prefix caching 的 PC，平均 P95 降 43.9%、吞吐 1.62×；相对未打开该机制的默认基线才是 4.02×。Tab. 4 分开移除改写和调度；非任意多租户 SLO。模板标签/示例变更与调参成本都付费，日志分布和非常规参数仍应回归。

`INFER-KV-CACHE` [Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)已有约 249 行的 ICL 示例选择、身份、复用率与质量联合准入；同模板值替换是受限日志例，不增缓存语义。已有覆盖。

### 08799 KV Cache Steering

[v1 §3、Tab. 1、Fig. 2–3、§6](https://arxiv.org/html/2507.08799v1)。由有/无推理的配对轨迹计算差分方向，一次写入特定 K/V 以偏移后续生成，不改模型权重。不把可见推理链当内部因果；采样 5 seeds，ARC-c Qwen2-0.5B 从 38.05 到 35.96 的反面切片反驳普遍增益。时延仅 H100、batch 1/16 的每 token 观测。配对构造、cache 修改和模型/数据回归另计。

`MODEL-KV-CACHE` [Ch19](../../../../../books/part-02-model/19-kv-cache.md)已有约 31、153 行的前缀/权重/位置/读取契约。此处是刻意改变语义的私有派生状态，不能视作原 cache 复用；现有章节已解释为何不能共用原身份。仅报告受测行为控制结果，未证跨租户、长期任务或安全收益。

### 08505 OnePlus 13R

[v1 §3–5、Tab. 3](https://arxiv.org/html/2507.08505v1)。对具体 OnePlus 13R 的 LLaVA-1.5 7B、MobileVLM 3B、Imp-v1.5 3B 和三运行时分开测计算落点、延迟、功率。作者报告三配置 CPU 限制、MLC-Imp 配置的部分图像/计算工作移到 GPU、四组都未使用 NPU；输出长度 11–30 tokens 与 prompt/模型不同，不能把榜单差异单归因于线程调度或形成移动端通律。`INFER-TENSORRT-LLM` [Ch49](../../../../../books/part-05-inference-system/49-tensorrt-llm.md)已有约 192–194 行的算子放置与数据搬运一起验收；本例说明名义设备不等实际落点，没有新执行计划。已有覆盖；llama.cpp 定点查该实验，不扩大为历史 release 扫描。

## B · 生成、表示与世界模型

### 08390 Particle Gibbs

[v1 §3–4、Eq. 9、Fig. 2、Tab. 1–2](https://arxiv.org/html/2507.08390v1)。条件 SMC 保留参考轨迹后反复重搜，和一次性 best-of-N 不同。在 OpenWebText MDLM、典型长度 128 下，固定 NFE 预算比较粒子数量、外循环迭代数、去噪步与评分；低预算先分给粒子，高预算在部分奖励上迭代较有效。NFE 把 denoiser 和 reward 近似等成本；低档有未赢 FK 的切片。结论只在受控奖励任务成立，不是实际硬件墙钟或一般推理提升。`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)已有多轮修订不是免费、合并不同 NFE 需要同预算的论点（约 639–641 行）；此稿只给 reward-conditioned 粒子预算的局部经验，先仅报告。

### 08441 VFMTok

[v1 §3、§4.1–4.3、Tab. 1、4](https://arxiv.org/html/2507.08441v1)。冻结 VFM 建多层语义特征，用自适应 region queries 选取再量化，同时用像素与语义目标训练解码。ImageNet 试验 DINOv2 VQGAN 用 576 token，VFMTok 用 256，Tab. 1 gFID 3.34 对 3.08；视觉主干、token 数和训练方式是联合变化。Tab. 4 在冻结 VFM 上单独加入区域自适应并将 576 token 减至 256 时，gFID 从 3.69 升至 3.98，反而变差，不能将组合改进归给这一步。更少 token 不免编码、codec 或下游训练；不拼接不同规模/CFG 作加速定律。`MULTIMODAL-REPRESENTATION` [Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)已有约 14、88 行的 codec/语义 teacher 与独立读出验收；新的是具体 region quantizer 分支，现有数据只支持 ImageNet 类条件，先仅报告。

### 08801 Lumos-1

[v1 PDF §3.2、§4.2、Tab. 2](https://arxiv.org/pdf/2507.08801v1)及[同版定位 §3.2、App. D](https://arxiv.org/html/2507.08801v1)。帧内双向、帧间因果；训练沿时间重复一个空间 mask，削弱把先前同位置可见 token 直接抄到后帧的捷径；推理以部分历史可见性配合训练。VBench-I2V 3.6B、672×384×25、10M videos 总分 84.72 对 COSMOS 84.16，但架构、数据和预算不匹配，组分亦非全赢；不推出净速度或世界物理正确。`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#视频-ar-可以分离帧内精确路由与跨帧记忆)已有帧内/跨帧不同读法与历史扰动。差额是跨帧掩码**相关性**本身改变训练时的信息捷径，并须把推理历史读口一起校验。主会话按初次 POST 建议保存小修，Avicenna 已实际复读且通过。

### 08422 RALU

[v1 §3、§4、Tab. 1–2、App. B](https://arxiv.org/html/2507.08422v1)。低分辨率先生成全局，再对部分区域提前升采样，最后全分辨率修细节；切尺度后用加噪/重排时钟修分布错配。A100 80GB，FLUX.1-dev 主表 RALU 3.37s/7.02×是相对完整高步 baseline；短 7-step 基线 3.46s，FID 27.33 反而优于 RALU 28.68，而对齐和 NIQE 切片另有收益。应在相同延迟和质量维度比较，不外推视频通用速度。`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)约 704、711 行已有低分辨率早段/预算分配；不同的是无需改权重的局部升采样与 time remapping，但只在两种图像模型成立，先仅报告。

### 08776 CLiFT

[v1 §3、Fig. 3–5、Tab. 1](https://arxiv.org/html/2507.08776v1)。把带视角的 ray latent 先按多视角聚类后汇聚进可存储 token，renderer 只读从目标视角选的子集。RealEstate10K 50 个较大场景、每场 8 视角，固定存储 4,096 读 512 时 PSNR 26.72→23.89、FPS 54.3→90.15；读口与存储不是同一预算，压缩建包与选择收费。训练分布外的运动/未覆盖视角失效，不给统一 SLO。`MULTIMODAL-REPRESENTATION` [Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)已有几何/视角 provenance 与读出分责；局部 renderer 证据不应扩成 World Model。仅报告。

### 08772 CoPart

[v1 §3–5、Tab. 1](https://arxiv.org/html/2507.08772v1)。以部件 latent 和框条件做联合去噪，编辑时可固定部分 latent，再采剩余部件；PartVerse 增加部分标注。表中 part-aware CLIP/ULIP 改善但 whole-aware 并不都胜 Trellis；论文表列 65s 对 10s，单部件 12s，未据此推断实际优化或可比硬件。质量代理不证明几何互锁或关节可执行。`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)区分可修订状态与真实 commit；场景几何和动作后果仍交 Ch25。本例只报告部件条件化，不新增物理设计规律。

### 08800 NeuralOS

[v1 §4、§7–8、Fig. 5–6](https://arxiv.org/html/2507.08800v1)。RNN 跟踪动作条件潜状态，扩散画头输出屏幕；无 scheduled sampling 预测随长滚动恶化。Ubuntu XFCE 子任务顺序对齐 37.7% 对多数 1.4%；时序偏差也会扣分，不能当程序状态准确率。单 H100 32-step DDIM、512×384 约 1.8 fps；细粒度输入失真，未提供真实应用执行。`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)约 14 行已有画面、潜状态与真实动作后果分离，这是一例现有边界的验证，不需要再添 OS owner。已有覆盖。

### 08210 Curiosity to Competence

[v1 §3–5、Fig. 4–5](https://arxiv.org/html/2507.08210v1)。Tabular 与 DreamerV3 的 intrinsic reward 对比中，确定性小环境 information gain 较强，随机墙消耗探索预算，empowerment 更偏可控状态；两者混合不是通用加权法。两阶段是内在奖励预训练、外在奖励新布局验证，局限在有限合成环境，不给真实机器人收益。`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)约 340 行已明确不可约随机干扰不应被错误当作学习进步；该论文给压住噪声的另一局部对照。已有覆盖。

### 08607 BayesTTA

[v1 §III–IV、Tab. II–III](https://arxiv.org/html/2507.08607v1)。逐步积累类别高斯的统计量，通过检验选 covariance，再用该判别输出校准归一化适配；不保存原例不等不保存数据相关派生状态。历史图像切片的 ResNet-50 基线 90.64、TENT-continual 53.33、BayesTTA 91.73；ViT-B/16 基线 95.76、方法 96.29，弱基线大反退不能替跨模型效应。未证大生成模型上线过程、变化后恢复与多租户隔离。`MULTIMODAL-REPRESENTATION` [Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)已有表示资产与消费者版本身份；只报告受测时间漂移的分类器适配。

### 08018 R3

[v1 §3.3、§4.1–4.4、Tab. 1](https://arxiv.org/html/2507.08018v1)。用过程评分决定窗口中重掩码比例，再回填局部；在 127 道 MATH 子集测试，普通 37/127、K8 54/127、逐块 BoN 61/127。论文的 2–4 对 80 是特定 16-block 条件下评分器调用数，不含生成与重采样全费，也不是更高质量。`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)约 639–648 行已有强基线/预算及低置信不是修订正确的担保；不同局部评分调度作例证，已有覆盖。MOSS workshop 日程不另立新家族。

## C · Agent、训练、评价与防御

### 08038 AblationBench

[v1 §5–7、Tab. 2–3](https://arxiv.org/html/2507.08038v1)。把提议原作者已做的消融（83）和预测 reviewer 要求新增的消融（350）分开；模型 judge 与人工语义匹配只有限一致，参考集不是所有合理消融的穷尽清单。Tab. 3 的单次全上下文 LM-Planner 最高召回 0.29；同 GPT-4o 的 F1 0.22 对 0.18、论文报告每例 $0.06 对 $0.18。Reviewer 切片结果更近，不能泛化为工具或 Agent 无益；价格与模型、调用协议绑定。只采 Agent 评价和消融对照，不扩为 AI for Science。 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已区分干预归因、代理与真实条件；本稿给双任务标注与更便宜基线的局部测例，仅报告。

### 08616 AgentsNet

[v1 §3–6、Fig. 4–5](https://arxiv.org/html/2507.08616v1)。给同构模型 agent 局部图可见性和同步消息，显式判定图着色、匹配等任务的全局成功；主对照 4/8/16 节点，不把 100 节点扩展当跨模型结论。后者只测 Gemini 2.0 Flash、81 图、约 2D+1 rounds，近零不等任意异步拓扑失败；回合成本、解析、预算和直径混杂。`AGENT-MULTI-AGENT` [Ch82](../../../../../books/part-07-agent/82-multi-agent.md)约 81–109、141–152 行已有拓扑不等智能及“同底座”不能替等预算；本结果作为拓扑压力对照，已有覆盖。

### 08794 Judge 防御

[v1 §4、Tab. 1–2](https://arxiv.org/abs/2507.08794v1)的防御边界：所测防护可使 verifier 少放行不合格答案；新增训练资源和对照不同，不能据此证明未知输入上的安全。Tab. 2 的 2,500 例一般验证只比较与 GPT-4o 的一致性，不测独立真值；应另保留可执行判据、人审以及干净/扰动分层。因直接影响 reward/data selection 安全门，深入限定到防护证据，不记录攻击内容、数据、操作或复现。`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)约 371–383、745 行已有假阳性分母、独立真值及扰动分层；本例不证明另有通用防御，已有覆盖。

### 08270 Agent Safety Alignment

[v1 §4–5、Tab. 3–4](https://arxiv.org/html/2507.08270v1)。仅审防御：用户输入与工具回包分别纳入策略训练，不能依赖同一个拒答分数。14B 双侧防护相对未防护在 InjecAgent Enhanced 43.6→1.2，但 BFCL 95.5→67.3、BFCL-Live 74.8→42.2；7B 原始 InjecAgent 用户单侧 26.7，双侧 28.3，非所有指标单调。Tab. 4 表与同节部分叙述数值不一致，采用逐行表值并保留冲突。逻辑安全约束触发受影响内容深入；不收操作材料、不运行沙箱复现。`PLATFORM-SECURITY` [Ch72](../../../../../books/part-06-ai-infrastructure/72-security.md)约 76、388 行已有风险/误拒独立评价与外部 effect-time 授权；测例不应改变它。已有覆盖。

### 08297 KAT-V1

[v1 §3–5、Tab. 2、Fig. 9](https://arxiv.org/html/2507.08297v1)。双模式数据、MTP 蒸馏、cold-start 与 Step-SRPO 联合训练对“何时 think”施加中间监督。单独推理 RL 偏向一直 think-on 是重要边界；表中 KAT 也不在 AIME2025、LiveCodeBench 等全胜，跨模型 token 对比不能唯一归因给 gate、更不等墙钟统一减少。作者明示完整 RL 实现后披露，非本文结论所需的外部阻塞。`TRAIN-GRPO` [Ch33](../../../../../books/part-04-training-system/33-grpo.md)约 163 行已有模式/奖励/旧域分验；当前证据不足以把该配方提升成新的通用更新机制。仅报告。

### 08068 QRPO

[v1 §3–5、Tab. 2、App. D–E](https://arxiv.org/html/2507.08068v1)。在固定参考策略下把点奖励映射到分位数，连续严格单调 CDF 才有 Uniform 变换及解析归一量；实践每题有限参考采样、离散/并列奖励不共享该理想式，必须另处理。8B LeetCode 测例 32.7% 对 DPO 30.2%，不等预算等效或任意奖励都更佳，参考生成和评分先付费。`TRAIN-DPO` [Ch34](../../../../../books/part-04-training-system/34-dpo.md)拥有离线偏好拟合及归一化消去边界；点奖励保留可做相邻对照，需独核离散情形与拟合假设后才判是否值得新段，当前仅报告。

### 08336 Reranker 蒸馏

[v1 §2–4、Tab. 1–2](https://arxiv.org/html/2507.08336v1)。相近设定下强 7B teacher 给小 ranker 的相对分值，排序训练的监督密度高于二元相关；MS MARCO 0.5B KD 43.5 对 CL 42.1 MRR@10，等容量 teacher 并无稳定 OOD 收益。检索器和前 200 候选固定，teacher 标注成本与部署打分成本不同；不能由排序改进推出 RAG 回答改善。`AGENT-RAG` [Ch76](../../../../../books/part-07-agent/76-rag.md)已有召回、重排与证据充分性分离（约 37–49 行）；小模型与等容量的该实验边界是局部证据，先仅报告。

### 08496 LLaPa

[v1 §3、§4、Tab. 2](https://arxiv.org/html/2507.08496v1)。用任务敏感区域 rerank 环境表征，再检索有限反事实活动以重排计划。ActPlan-1K counterfactual，四项查询的设置优于八/十六项；去 CAR 后正常任务 Exec 62.7→63.8 而反事实 53.9→47.6。说明反事实上下文存在分布和容量代价；LCS/仿真执行不是实机安全。`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)已有感知条件、计划和低层控制独立闭环，作为受限规划例，仅报告。

### 08064 PUMA

[v1 §3–5、Tab. 1–3](https://arxiv.org/html/2507.08064v1)。VLM 中间层作检索读出，裁层后以全网络为教师维持表征，模态组合自适应的 contrastive 温度处理负样本区分。M-BEIR 按单模态/混合/多模态分项；Tab. 3 自蒸馏与 MAC 温度联合约 +1.3 点。Tab. 2 除 FLOPs 确实报告实测编码推理速度（PUMA 115.5 samples/s），不是检索全链路吞吐，更不含 RAG reader 的效果、索引和服务延迟。模态比例、batch 负例支持和索引重建都限制迁移。`AGENT-RAG` [Ch76](../../../../../books/part-07-agent/76-rag.md)已有检索表示质量、重排与生成效果分责；当前是同套检索任务的适配与局部成本，先仅报告。

## D · Replacement 定点比较

### 06892 ReMix v3 勘误

本日 Replacement #560 是独立修订事件；[07-11 的 v1 已审](../../11/README.md#3-候选与判断)，不重复评分。对照 [v2 PDF p.15](https://arxiv.org/pdf/2507.06892v2#page=15) 与 [v3 PDF p.15](https://arxiv.org/pdf/2507.06892v3#page=15) 页面实际图像：Fig. 3(a) MATH500 **右栏 Training Duration 的标注从 5× 改成 3×**；左栏 rollout 5×、中栏 training steps 3×不变，Fig. 3(b) Olympiad 的三个标注也未改。Fig. 1 左图在 v3 补横轴标签（作者版本说明）。v3 §4.3 的 MATH500 文字依然写 5× wall-clock，保留图文冲突，不将 3× 或 5×转成新的采用命题；1.5B PPO 的不同 step/批次和数据复用不支持等预算的通用墙钟归因。修订不重审旧版算法。

`TRAIN-PPO` [Ch32](../../../../../books/part-04-training-system/32-ppo.md)约 540–542 行已经明确采行为概率/双 KL 与清历史池/回 fresh/重置 anchor，不采用墙钟倍率。这条勘误不影响正文的交接机制；日报保留图文冲突，书稿已有覆盖且不改。

### 06261 Gemini 2.5 v2 和 07104 VLV v2 排除

- **Gemini 2.5，Replacement #555。** 两份 72 页 [v1](https://arxiv.org/pdf/2507.06261v1) / [v2](https://arxiv.org/pdf/2507.06261v2) 的文本逐页对照：正文页 2–47提取文本相同，变化在页 1 版本头和页 48–60 的末尾贡献者清单。未发现机制、评定口径或安全结论变更信号；不声称二进制或所有图像相同，不把该日修订作模型首发。
- **VLV，Replacement #562。** [v1](https://arxiv.org/pdf/2507.07104v1) / [v2](https://arxiv.org/pdf/2507.07104v2) 前九页按引用编号规范化比较，只见版本头和项目链接更换；另有参考文献重排，PDF 22→21 页。旧日报已采冻结生成消费者学习与另训语言读出，[实际 Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)约 363 行不依赖项目入口 URL；新入口不改变两阶段机制/评价，无需再次计作候选。此核查不声称附录图像逐像素相同。

## E · 日榜补检的十项证据

### 08037 CRISP

[v1 §2–4、Tab. 1、2、4](https://arxiv.org/html/2507.08037v1)。将可迁移的高层规划文本与用它求解/写代码的生成器分开，规划 SFT 对比相同 generator 下的 CoT、大模型 few-shot planner。Tab. 4 Llama-3.1-8B 生成器：训练 planner 的 MBPP 64.9 vs CoT 60.6、70B planner 62.3；不能分离数据制备、提示 token 和额外模型调用的总成本，也不等可执行计划/开放域保证。`AGENT-PLANNING` [Ch79](../../../../../books/part-07-agent/79-planning.md)已有计划与执行、验收分开，得分取决于消费方式。这是两领域的规划监督样本，先仅报告。

### 08182 CTRLS

[v1 §3.2–3.4、Tab. 1](https://arxiv.org/html/2507.08182v1)。冻结原 LLM，学习潜状态转移后再按目标探索；以每题 20 轨迹中至少一条正确量化探索，再分报可解析轨迹比例。Qwen2.5 MATH、温度 0.5 时 base 65.0/65.0，某探索设定 57.5/60.0；直接反驳正文“所有设置都优于基线”。按设计反证只加深方法和该表，不采普遍更好或把 20 样本的 oracle 指标当 pass@1。额外转移训练与选择成本需另计。`MODEL-SAMPLING` [Ch20](../../../../../books/part-02-model/20-sampling.md)已有采样策略、质量和计算预算不互代；暂只报告此替代路径及反例，不以证据冲突扩大部署。

### 08218 OOCR 机制反证

[v1 §4–5.2、Fig. 4–5、App. A.2](https://arxiv.org/html/2507.08218v1)的无害函数/位置切片：相同底座比较全层/单层 LoRA、近似固定残差与另外学习的方向。Gemma 3 12B 的部分早中层函数实验，单层适配或方向能解释部分域外行为，跨 token 高方向相似不是等价证明；全层对同一 Functions/Locations 反而可接近无效，晚层也弱。起草为设计反证，未读取/保存可复现的后门与攻击材料。`TRAIN-LORA` [Ch30](../../../../../books/part-04-training-system/30-lora.md)约 337 行已有少量方向不证唯一推理机制、行为干预与回归独立，受限反例可仅作报告，不推广成所有 LoRA 是常量。

### 08224 SelfReVision

[v1 §3–4、Tab. 2–3、§Limitations](https://arxiv.org/html/2507.08224v1)。小 VLM 生成、批评和修订计划，再用产物做自蒸馏；比较直接计划及多个步骤组合。GPT-4o 评 GPT-4o 与其他模型的文本胜率不是独立任务真值；HAMSTER 层级端的轨迹生成 70% 对 61% 不是实机完成率，平均约 8 次推理调用。因此不把强文本评审当实时控制可靠性。`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)约 64–74 行已区分计划、轨迹和实际环境结果。已有覆盖，局部训练流程留在报告。

### 08262 CL3R

[v1 PDF 摘要、§III–IV、Tab. I–III](https://arxiv.org/pdf/2507.08262v1)。把多相机点云变为机器人共同 frame、随机融合，再联合 3D 重建与 2D teacher 对比。MetaWorld 的 Tab. I 为 81.7% vs 76.8%；RLBench 同表为 82.0% vs 77.0%，摘要也列 82.0%，但 §IV 正文写 81.0%。保留冲突，不将两数视为一致或用于精确增量。真实任务亦受设备、标定与训练条件限制，不能推出跨机器人或安全。联合目标和多视角数据不是免费。`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)约 64、78 行已明确共同参考系和相机覆盖是闭环前提，实例未改变此契约。已有覆盖。

### 08267 SFT→GRPO 训练顺序

[v1 §3、§4.3–4.6、Tab. 1–2、Fig. 1–2](https://arxiv.org/html/2507.08267v1)。分开 SFT 轮数和正确/长度 reward 的效应：1 epoch 可加长却掉准确率；14B 直接 RL 在 AIME 缩短但降准确，延长 SFT 后 RL 才显示有利组合；1.5B 的 10 轮收益不明显。按 clip 长度设置的截断点不代同预算的真实部署时延，竞赛成绩不能推通用训练配方。只采后训练实验，不开展数学领域研究。`TRAIN-GRPO` [Ch33](../../../../../books/part-04-training-system/33-grpo.md)已有约 163、281 行的阶段、长度、正确性与成本分验；有限实验支持局部预算策略，先仅报告。

### 08472 三优化器比较

[v1 §3.1–3.5、§4.1–4.2](https://arxiv.org/html/2507.08472v1)。GPT-2/LLaMA 2.7B，50M proxy µP 调参；16×A100 80GB、BF16/FSDP、SlimPajama 60B 单轮对 12B 五轮对照。Lion 较快、GPT 多轮下 Sophia 验证 loss 较优、作者评测的下游任务 AdamW 更强，不是三方一个总排序；同 token 并未固定实现、同等调参成本或墙钟。单轮 loss 结论还与简单摘要排序不同，按具体 regime 用原表。`TRAIN-PRETRAINING` [Ch28](../../../../../books/part-04-training-system/28-pretraining.md)约 138–142 行已区分训练曲线和能力观察，论文给算力受限条件下的比较例，仅报告。lm-eval-harness 是作者评价依赖，没有发现本日该库变更信号，不另扫版本。

### 08649 Leanabell-Prover-V2

[v1 §2–3、Tab. 1、App. B](https://arxiv.org/html/2507.08649v1)。把 Lean verifier 错误作为读取的反馈而非模型自产监督 token；形式化编译奖励判通过，同时给多轮修正机会。7B 两底座的 miniF2F pass@128 是预算绑定结果；复杂 AST 奖励未见有利，不能把反馈更细误作训练更稳。论文后续迭代每例也调用 verifier，样本数不等完整成本，证明仅针对给定形式化 statement。 `TRAIN-GRPO` [Ch33](../../../../../books/part-04-training-system/33-grpo.md)已按读到的环境反馈、更新 token 和资格分责；局部定理反馈不改变组相对更新原理，只报告。

### 08710 L-CLIPScore

[v1 §III–IV、Tabs. IV–VI](https://arxiv.org/html/2507.08710v1)。压缩 CLIP 后用于评分与训练；仅优化该分时同分从 76.3 到 82.3，却使 BU 的 CIDEr 114.5→47.2 并观察到文本退化，混合奖励是在受测架构中的缓解。Eq. 与其后文字对极端权重含义不一致；采用 Tab. V 的具名行，不照抄配方或示意样本。用于训练的代理须另做独立测试。`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)约 214、371 附近已有样本区分与评估权限；局部设计反证值得对照，未证明混合评分适合所有 caption。深入限于评分与消费，已有覆盖。

### 08721 TTA 风险监控

[v1 §3.1–3.3、Assumption 1、Prop. 1、§5.3–5.4、Fig. 4–5](https://arxiv.org/html/2507.08721v1)。源域有标签校准代理错误，部署每步模型可能变，满足累计代理误差不等式时构造运行风险下界和可重复查看的告警。这里的保证是条件性误报控制，不是漏报保证、当前真值或全程无标签。一些 ImageNet-C 的 head-only TTA 置信压平使下界过松，改原型距离才改善；标签或分布假设不满足时回带标签 canary。 `PLATFORM-MONITORING` [Ch67](../../../../../books/part-06-ai-infrastructure/67-monitoring.md#专用-sensor先固定观察对象再解释分数)已有 proxy/drift 与真值分责；差额是**检测对象本身在线更新时，什么校准条件还允许序贯停机告警**。主会话已写入该对象边界，并按初次 POST 建议保存小修，Avicenna 已实际复读且通过。

## F · 表示与评价补批

### 08039 Prompt Adherence

[v1 §3–5、Fig. 3–5](https://arxiv.org/html/2507.08039v1)。固定二值图像构成，把形状和象限解耦，另用 VAE 重建误差观察表示层。作者测 Stable Diffusion 3 系列，1024 分辨率形状 F1 的最好切片 0.96，位置最好仅 0.41；两个最大值不一定来自同配置，不直接相减作因果。GPT-4o 既出描述又读生成图，两者相关误差、分辨率和阈值会改变结果；VAE 重建和生成失败不能定位唯一层。 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已有评价分维度、参考来源和独立判据；此工作给受控空间对照，仅报告。

### 08203 TruthTorchLM

[v1 §2.3–2.5、§4、Tab. 2](https://arxiv.org/html/2507.08203v1)。方法接口标明内态可见、监督和文档依赖，限定同一 correctness 设定比较 AUROC 与拒答排序。Llama-3-8B 与 GPT-4o-mini 对应白箱/黑箱不同人群；TriviaQA、GSM8K 各 1,000，长文用自动提取事实而没有定真值参考。依赖标注的两法在部分短题优于自监督，API 或长文未必可用；外部取证、judge、重复生成和校准都计费，不能比较为统一真值概率。 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)约 371–383 行已分开分母和判分；工具库与小样本横向实验不新增可信度保证，只报告证据权限与比较边界。

### 08427 ChainEdit

[v1 §3–4、Tab. 1–2](https://arxiv.org/html/2507.08427v1)。从外部图中抽取关系组合，给同一次编辑加入相关事实，另外分报该处准确、链式推广和旁路影响。RippleEdits 用 Qwen2.5-1.5B / Llama-3-8B、每次改一个项并还原；Tab. 1 有 LG 改善但某些共享/旁路检查下滑，Tab. 2 又不支持所有额外筛选都利。规则正确性、外部事实与模型内依赖不是一物；不能推累积编辑、真实来源治理或可撤销知识。 `TRAIN-LORA` [Ch30](../../../../../books/part-04-training-system/30-lora.md)已有适配人口与非目标损害分验，`AGENT-RAG` 不拥有改权重事实；先仅报告规则约束的单编辑实验。

### 08443 KGRAG-Ex

[v1 §3–5、Tab. 4、Fig. 3](https://arxiv.org/html/2507.08443v1)。图路径转文本引导下游检索，去节点、边、子路径分别看答案是否改变；MMLU 37 个扰动案例，表列 6/8/23 个变化，扰动粒度改变信息量，显著性不能解释为语义真因果或提高正确率。几何/位置的趋势也受首节点从 query 选取混杂。只采 RAG 对照，不采医学事实或意见。 `AGENT-RAG` [Ch76](../../../../../books/part-07-agent/76-rag.md)约 37–49 行已有候选、内容实际读取和证据充分性分离；删除敏感性是受限评估，不是对答案有实证依赖的证明。仅报告。

### 08459 MisAttributionLLM

[v1 §3–4、Tab. 3–4、Fig. 3、App. C](https://arxiv.org/html/2507.08459v1)。将评分、错误类型和反馈并列学习；同域 AttriData 7B 的 multi-class micro-F1 0.829 对 GPT-4 0.731；独立任务 AlignBench 的 Pearson 0.779 对 0.786，并非全面好。人审偏好对照不等因果错误归属，训练标签、评分准则、语言和类别分布绑定。 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)在评分人口、错误分母和人审中已把诊断 proxy 和真值分开；局部中文 evaluator 不改长期认知。仅报告。

### 08679 ByDeWay

[v1 §3–4、Tab. 1–2](https://arxiv.org/html/2507.08679v1)。单目深度分组后另作区域 caption，再把衍生描述交给冻结 VLM，替代权重更新。每个 benchmark 只取 150 条；GQA 的 Qwen2.5-VL 基线 0.5007 到 0.6592，baseline 没有等长/不带深度的额外区域 caption，不能唯独归因给深度。估深、分组、描述和最终回答均有费用，深度误差也可通过 caption 累积。 `MULTIMODAL-REPRESENTATION` [Ch23](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md)已有输入来源、几何与表示可见性责任；这里只收局部只读条件化实验。

## G · 第二批修订定点比较

### 240519715v3 SpecDec

[v3 App. D.4、Fig. 5、Tab. 4](https://arxiv.org/html/2405.19715v3#A4.SS4) 对比 [v2 的评估与附录](https://arxiv.org/html/2405.19715v2)：自适应停止与固定长度基线早已有，本日 Replacement #403 新增 Gemma-1.1-2B-it/Gemma-2-27B-it 对照。单张 A100 80GB 上，三任务相对各自最佳固定长度的额外收益约为 Alpaca 1.4%、HumanEval 12.4%、GSM8K 7.7%；不能当作端到端服务指标。作者猜测 Alpaca 的停止点接近固定长度、Gemma 对齐较弱，未加隔离实验，不能作因果结论。该设置的 draft/verification 频次代理没有计全不同硬件形状的费用；精度、并发、实测输入输出长度分布与 SLO 未由该对照披露。2024 年原方法不重计；归属只记本日重要修订，不重复评分。

`INFER-SPECULATIVE-DECODING` [Ch48](../../../../../books/part-05-inference-system/48-speculative-decoding.md)已区分真实语义流量、drafter 接受长度、最优 draft depth 与实际 draft/verify 和端到端费用（约 249 行）。这次新增数据给具体组合的弱收益对照，不改变章内设计选项，已有覆盖。

### 其余已对比版本

- **Replacement #467 / 2503.08311v2**：[v1](https://arxiv.org/pdf/2503.08311v1) 和 [v2](https://arxiv.org/pdf/2503.08311v2) 的 Tab. IV 比较同一 OPT-1.3B/2.7B 与同一迁移时间口径，33.7% 与 7.49% 在两版均已出现；工具版本说明不构成新迁移机制或新对照。定点排除。
- **Replacement #544 / 2507.02358v4**：[v3](https://arxiv.org/pdf/2507.02358v3) 和 [v4](https://arxiv.org/pdf/2507.02358v4) 题名有改动，global→local 解码、下游编辑用法与主表及 codebook 规模消融保持；不把改名或排版当新机制。
- **Replacement #574 / 2507.07620v2**：[v1](https://arxiv.org/html/2507.07620v1) 与 [v2](https://arxiv.org/html/2507.07620v2) §5.1–5.2 的 Tab. 1、2 都已有 BayesVLM，所对比 AUROC/FPR 切片相同；撤回作者先前关于“新增 BayesVLM”的临时判断。未发现拟采用命题的实质变化，排除。

### 250418246v2 One-Pass to Reason

[v1 §4.3–5](https://arxiv.org/html/2504.18246v1)已有回复 token 双份语义与注意力隔离、数学上的 loss 等价，末节仍把效率实证列为未来工作；本日 #490 [v2 §2.3–3、Fig. 3、App. B/D](https://arxiv.org/html/2504.18246v2)才新增 GPU 对照。8 张 H100、Qwen3 4B/8B/32B、QLoRA、合成推理 MathChat 对话，packed Flex 1-Pass 对 packed FA2 N-Pass 的整体 1.05×/1.21×/1.22×，但 1–5 轮切片 0.93×，无 packing 的 8B/32B 也慢于 FA2 N-Pass。对同为 packed Flex 的基线增益另计，不混用分母。Fig. 3(b) 与 §3 报告 1-Pass 变体约多用 33% 的训练 GPU 峰值内存。主会话非作者实读 v1 §3.1／§4–5 及 v2 §2.3／§3.2–3、Fig. 3，复核通过此处新增实验归属与反例。理论假定注意力、位置和输入表示确定输出；相同条件 loss 不证明实际有限精度梯度、最终训练质量或不同 backend 工作负载均相等。v2 是重要验证事件，不重计 v1 机制、不重复评分。

`TRAIN-SFT` [Ch29](../../../../../books/part-04-training-system/29-sft.md)约 86、488 行已把 packing、可见历史与 target loss 分为独立合同。v2 为单一语料及内核组合给了深度分段的墙钟反例，不改变上述合同，不把实测倍率写入长期机制；仅报告。

## H · New 尾批定点审阅

### 08288 权重来源验证

[v1 §5、Tab. 3、App. D](https://arxiv.org/html/2507.08288v1)。只采防御边界：模型权重的嵌入式来源标记可与原模型常规任务效用分开检验；所报 Llama3-8B、Phi3、Gemma 切片不是压缩/再训练后的全域认证。Llama3-8B 原版与带标记的 MMLU 表值接近，但未证明分发链的身份、检测误认与漏认、未知变化下的法律归属或真实部署保障。不收标记构造、检测阈值、削弱方式或复现细节。安全约束触发定点深入。`PLATFORM-SECURITY` [Ch72](../../../../../books/part-06-ai-infrastructure/72-security.md)约 33、43 行已有对象来源与放行权限分责；本工作只报告受测形态的证据，不能替签名、版本记录或权限校验。

### 08306 M2-Reasoning

[v1 §3.1–3.2、Tab. 1–3、§5](https://arxiv.org/html/2507.08306v1)。把静态难度课程、在线组成功率对应的加权、按任务分批以及各任务可判定奖励分开；合并数据并不意味着一批内共享奖励语义。7B 在 CV-Bench 82.3 对 InternVL3-8B 82.0，VSI-Bench 42.3 对 42.1；基线来自不同配置，正文没有等样本隔离动态权重、KL 和课程，不据此宣称单项有效或普遍空间推理优势。成本包含造数、评分和逐域回归。`TRAIN-GRPO` [Ch33](../../../../../books/part-04-training-system/33-grpo.md)约 159–163 行已覆盖按域分配组采样、训练阶段、独立判据与回归。实证仅为受限的组合对照，已有覆盖。

### 08513 Ultimate3D

[v1 §3、§4.4–4.6、Tab. 2、Fig. 5、附录 §4](https://arxiv.org/html/2507.08513v1)。生成器收到有几何真值的渲染条件，但输出仍须复验对应关系：语义相似和姿态估计代理都未覆盖复杂对象；225 对图像的三人审查给 93.07% 保真切片，不可外推全部样本。LLaVA-1.6-13B 混入等量通用指令时，VQAv2 80.01 对未额外训练 80.00，MMVP 65.80 对 37.03；同源数据分数、独立 MMVP 与未等额训练预算的对照权限不同，仅支持受限泛化。多对象与数值几何未过关，生成、人审与重训都计费。`TRAIN-DATA` [Ch27](../../../../../books/part-04-training-system/27-data.md)已有来源、过滤、代理和训练后的独立回归约束；保留这一几何标签验收的局部反例，仅报告。

## I · Replacement 尾批处置

### 241111767v2 Drowning in Documents

对比 [v1 §4、Fig. 3–5](https://arxiv.org/html/2411.11767v1) 与 [v2 §4.1–4.3、Tab. 1、Fig. 2–4](https://arxiv.org/html/2411.11767v2)。v1 已有“大候选池可能使重排更差”和旧版错误示例；v2 增加按（数据集、retriever、reranker）分层的 Tab. 1，区别小池至少帮助一次、扩大后反落到 standalone retriever 以下与最大池最好。按表的全部实验分母，前述“至少帮助一次且最终反落”为学术 53.3%（60 组）、企业 44.4%（27 组），不是以“曾帮助”的子集为分母。企业 BM25 与 listwise 切片给反方向，不是大池一律差；listwise 还换用昂贵模型且不能复用不同 K 的评分。最大池和裁截受实验设置限制，Recall@10 不是等延迟效用或最终答案质量。v2 只审新增统计和反证。

`AGENT-RAG` [Ch76](../../../../../books/part-07-agent/76-rag.md)约 1441、1460 行已有候选池大小和初检覆盖、排序及读者验收分离，并保留部分 K 反退。新增表量化一组已知失效，不改选择合同，已有覆盖。

### 250614123v2 Sampling One Byte at a Time

对比 [v1 §3.1、Eq. 3](https://arxiv.org/html/2506.14123v1) 与 [v2 §3.1、App. D](https://arxiv.org/html/2506.14123v2#A4)、[同版 PDF p.21](https://arxiv.org/pdf/2506.14123v2#page=21)。v1 已排除无效切分，v2 明写三种不同的证据对象：对覆盖输入前缀的 token 施合法条件；在前缀末边放宽一处合法要求；以及正文所说的全序列合法条件。逐步重新限制可用 continuation 并归一，不等给整条序列一次性条件化。v2 Eq. (3)/(4) 实际有 k 与 k−1 区别；Eq. (5) 在同版 HTML 与 PDF 仍印到 k，紧接的正文却说整段有效，不代作者改式。不能把作者论述作无条件的同分布保证。§4 的小模型任务对照也不能估计任意生产模型无效切分的概率质量或端到端费用。

唯一 Books 候选 owner 为 `MODEL-TOKENIZER` [Ch11](../../../../../books/part-02-model/11-tokenizer.md#byte-覆盖输入不自动保证输出合法)，已有输入覆盖、UTF-8 输出合法性、可逆性分离；该修订的新差额是**规范 BPE 切分的约束范围和归一化时间也会改变文本分布**，不是非法 UTF-8 的重复。此日报不写该章。Books 暂缓：对正文与式 (5) 的混读禁止采用；先独立核对条件事件和冲突、确认可不依赖印式的窄命题，必要时再接作者勘误。本次仅记录修订及限制。

### 250707445v2 StarDojo

对比 [v1 App. E、Tab. 6](https://arxiv.org/html/2507.07445v1#A5) 与 [v2 App. E、Tab. 6](https://arxiv.org/html/2507.07445v2#A5)。v1 Gemini 2.5 Pro 与 GPT-4.1 mini 两行的机器可读模型名互换，不可将名称列直接接到价格。v2 恢复显示名和模型名一致，表中 StarDojo-Lite 单轮预算为 Gemini 2.5 Pro 25.8 美元、GPT-4.1 mini 4.3 美元。数值本身除分隔符外未变，核心任务协议与成功率表未改；按成本归因勘误记录重要版本，不重审旧 benchmark，不当作当前 API 价格、通用 Agent 预算或延迟。以 v2 这一个运行协议的映射为准。

`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已经要求任务与执行结果绑定实际运行版本与条件；这次只是附表身份纠错，没有新评价机制，仅报告。

### 未见实质新结果的版本

- **#426 Dualformer**：[v2 §5.1–5.3](https://arxiv.org/html/2410.09918v2)、[v3 §4、App. B](https://arxiv.org/html/2410.09918v3)。随机删除 trace、快慢自动模式和原 Maze／Sokoban／MATH 表值未变；App. B 新增一组示意路径，非新成功率、预算边界或对照。
- **#463 ChunkFlow**：[v2](https://arxiv.org/html/2503.02356v2)／[v3](https://arxiv.org/html/2503.02356v3)既有的依赖 chunk 重算、KV 和主表不变；补了 GQA 驻留解释和实务调参低于 0.5% 的一句说明，未形成分配置新比较，不当作机制或普适代价保证。
- **#469 EvalTree**：[v1](https://arxiv.org/html/2503.08893v1)／[v2](https://arxiv.org/html/2503.08893v2)保留节点抽取、门槛方向、主对照和附录表值；多重检验未校正在两版都已说明，v2 移位到脚注，没有提供新的整体显著性保证。新增例题不是独立增量。
- **#509 iMENTOR**：[v2](https://arxiv.org/html/2505.17621v2)／[v3](https://arxiv.org/html/2505.17621v3)的机制、图表和对照不变；v3 摘要新给作者代码链接。仓库公共元数据直查 HTTP 403 后停止，未证同日 artifact release；发布证据不是这次论文版本比较的必要依赖。不把链接出现当同日 release 或实现核验。
- **#570 Hallucination Stations**：[v1 PDF](https://arxiv.org/pdf/2507.07505v1)／[v2 PDF](https://arxiv.org/pdf/2507.07505v2)均为 7 页，同一 Theorem 1 和复杂度前提；修改集中在摘要移入引言、例子文案与排版。无新的结论或放宽假设，不引用其普适说法，也不读窗外 v3。
