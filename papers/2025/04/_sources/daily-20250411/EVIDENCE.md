# 04-11 Daily：正式作者证据与 Books 窄 PRE

按独立准入核精确原件、局部对照和反侧；[首批七项正式回执](INDEPENDENT.md#首批七项正式证据与-books-决定)与[Kimi-VL、MoC-System v3 正式回执](INDEPENDENT.md#kimi-vl-与-moc-system-正式证据)均已落。以下均为原件审阅，不声称运行或复现。两个 Books 窄差额已通过[独立 POST](INDEPENDENT.md#ch54-和-ch36-实际写后复核)。

## 异步 KV 预取 v1：把下一块读藏进当前块计算

- [§方法、Alg. 1 与 §Prefetch Benefit](https://arxiv.org/html/2504.06319v1)：先把本轮 K block 搬入寄存器，在执行当前 (QK^T) 的窗口异步将下一 K block 从 HBM 预取到共享 L2；随后实际加载仍要消费下一块。V 有相应预取路径。它既不减少逻辑 KV，也不保证提前读的数据能留到消费时：预取体积超 L2 会逐出旧有效块，当前计算没带宽空档时会争用。该 PTX 路依赖 Hopper/CC 9.0 起的支持，论文的 H100 120 batch 是全 L2 理论上界估例，不是通用调参值。
- [Table 3、Figs. 3–5](https://arxiv.org/html/2504.06319v1#Sx4.T3)：vLLM v0.7.1、FP16、单 H20，Table 3 在 batch 64、输出 4K 比 **XFormers** 内核。按具名表列（紧随段落的 Qwen 14B/7B 顺序与表头相反），Qwen2.5-7B duration `232.03→107.71 µs`、load L2 hit `55.90→82.66%`；Qwen2.5-14B 分别为 `272.19→143.94 µs`、`51.43→77.11%`。不能冒 FA3 或整条请求。输入固定 512 的 Fig. 3 比单 H20/输出 2048、batch 16–128，Qwen2.5-7B 对 FA3 仍慢 2–5%；极大 batch/输出还可能越 HBM 触发 vLLM 重算；TP 切分 heads 后可优化的读量及收益也收窄。负载、批次、GPU、内核与读时相共同决定能藏多少；无到达分布、尾 TTFT/TPOT 或 SLO 证明。
- **Books：整合，独立 POST 通过。** `INFER-GPU-MEMORY` 只补同一 attention 扫描内预取到消费间的共享 L2 竞争；见[实际落点与两肩](#两处-books-写后交接)，不写 Ch14/45。

## AR 与扩散 v1：逐位置时钟、修正权限与缓存资格

- [§§3.1–3.4、附录 B.4](https://arxiv.org/html/2504.06416v1#S3)：噪声进度向量让同一 reverse step 的不同位置处于不同阶段。同步日程是传统离散扩散，逐位置完成且后位未提供有效信号得到 AR 类顺序。Block/Slide 下分 settled 历史、active 可改区、尚无信息的远区；只有 settled token 不再变化且其表示只依赖自身和更早 settled 内容时，因果 mask 才给普通 KV 复用资格，active 区仍重算。absorbing/uniform 混合是训练/正向噪声分支；ACS 是在允许区替换已揭露 token 的采样规则，非打开 settled 缓存后仍声称精确。
- [§4 Tables 1、2 与附录 F Table 11](https://arxiv.org/html/2504.06416v1#S4)：同 OWT 100k held-out、GPT-2 tokenizer、Aligned 1024/Flat 下改 hybrid 噪声，测试 PPL `24.10→22.30`；去 time conditioning 对另一配方 `22.18→22.47` 反退。扩散 PPL 是估计上界，不是等成本生成质量。Table 11 单 A100 80GB、同去噪步数生成 8 个样本，γ-Hybrid Block `79→38 s` 有/无 KV cache，MDLM 加 cache 为 `36 s`；自定义 mask 未用 FlashAttention，不保证比已优化 AR 或同质量基线快。不要把不同实验中的 ACS、噪声修改和时钟联合收益归一个变量。
- **Books：已有覆盖。** `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 Cache、rollback 与 exactness](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cacherollback-与-exactness) 与邻接已分别限制 settled 历史读取 active、区分已填 token 和不变 K/V；逐位置噪声同章已写。本离散日程及定制 mask 的局部计时仅留日报，不写书。

## SPIRe v1：接受进度不能代每轮成本

- [§§2、3](https://arxiv.org/html/2504.06419v1#S3)：用 sink＋固定局部窗口限制草稿 KV；8 层 target 的 embedding、末两块及输出头初始化 2 层 draft；近期 speculative memory 由 draft 多层激活加权，更早历史消费相应 target 层激活训练，要求两者宽度/层接口匹配。反馈目标与短 rollout 蒸馏影响接受进度，不替验证、提交或线上 KV 管理。估计每轮时间为串行 draft 与批量 verify 的 FLOP/字节 roofline，按每轮生成进度除以相对时间；非设备实现计时。
- [§§4.1–4.4，Table 1/Figs. 4–6](https://arxiv.org/html/2504.06419v1#S4)：同 8 层、67M body 参数 MHA target，LongCrawl64 留出 65,536 contexts，各生成 64 token，最大提案深度 4；512 context 时 SPIRe 每轮 `3.401±0.004`，MagicDec `3.891±0.004`，含 target 补 token，不是接受数本身。Fig. 4 的 `B=64,L=512` 成本模型为 `2.78×` 对 MagicDec `2.05×`；草稿更短、代价更低的工作点不能外推为服务 TPS。估计沿用 512 的进度测值；稀疏 KV 消融及 70B 推广均固定原进度而重算时间。三种 draft 参数量、预训 token 和 context 位置处理也不全相同；持续 batching、特征取放、目标切换重训和生产延迟另计。
- **Books：已有覆盖。** `INFER-SPECULATIVE-DECODING` [Ch48 Drafter 演进](../../../../../books/part-05-inference-system/48-speculative-decoding.md#drafter-的演进从辅助模型到受治理的-serving-artifact) 与其上方的实流量段已有接受进度不代 draft/verify 开销、target 只读条件特征、受控 KV 和回退。SPIRe 的 2 层反馈组合与 roofline 工作点仅留日报，不把 modeled gain 变成工程结论。

## SVIP v1：程序标签强度随证据类型而变

- [§§3.2–3.4](https://arxiv.org/html/2504.06606v1#S3)：分块程序在视觉输入上执行，匹配中间变量和子步骤；relevance 以编译/执行是否产出可用状态作代理，logic 对变量类型/关系做测试，attribute 由独立感知模型交叉校验，最后 MLLM 把程序语句和中间状态转成自然语言或图文步骤。程序能运行不证明与用户题目相关，感知/转写仍可错，不是三维标签都由确定程序给真值。
- [§§4–5.5，Tables 2、4–5](https://arxiv.org/html/2504.06606v1#S5)：SeedBench2 来源 7,948 生成轨迹、20,000 步为训练；SVIP-Test 5,509 步。Table 5 Qwen2-VL-7B 的 SVIP-Test 完整 `70.7` 对去视觉程序 `61.8`，后者同时换为 backbone 分解和打分，不是单变量去掉执行。受测推理流程按每个扩展阶段生成 `N=4` 候选，不等四条完整独立轨迹；Table 4 的 Qwen2-VL-7B MathVista `67.7→70.5` 是 Tuning RM 对 SVIP-Reward，并非直接回答等预算。独立标签审核、全部程序/感知/转写与线上候选、评分开销未闭，工具表达范围外保人工或终态核验。
- **Books：仅报告。** `TRAIN-RLHF` Ch31 的分项 reward/过程证据与多模态独立审计已经分开局部代理和真值；现稿特有三路分标签实现支持一个受限工作点，但未净分开程序与感知判分代价，不写成通用过程监督规则。

## Sober Look v1：锁定产物后仍须重评测量合同

- [§§3.2–3.4](https://arxiv.org/html/2504.07086v1#S3)：固定被测 checkpoint，再单扫温度或 top-p，并保留多 seed 输出。30 道 AIME 的单题约 3.33 点，40 道 AMC 约 2.5 点；更多解码 seed 缓解采样波动，不增加不同题目或训练 seed。五集群对照同时改变 GPU/内存和执行环境，观察到差异但没有 isolating kernel 或硬件单因子；框架、模板、输出抽取也分别可能变化，不能合称训练进步。
- [§4.3 Table 3](https://arxiv.org/html/2504.07086v1#S4)：LightEval 重评六套题，AIME/AMC 十 seed、其余三 seed，温度按各模型调，通常 32,768 context 而 Math 组是 4,096；不是一个相同 sampling recipe，也不等训练/推理总算力。R1-Distill-7B 对 Light-R1 的部分切片小幅改善/反退；作者也报告 DeepScaleR 跨基准有益。在 Qwen2.5 Math-1.5B 基底，同组 Oat-Zero Math500 `51.7±5.5→73.5±1.7`（解码 seed 的 mean±std）；故不采“RL 普遍无效”或“SFT 总更强”。保留基底、模板、长度、解析、各 seed 和预算，脚本与硬件差异不由均分消失。
- **Books：已有覆盖。** `PLATFORM-EVALUATION-SYSTEM` [Ch66 §先区分合法合同变化与 scorer 实现错误](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先区分合法合同变化与-scorer-实现错误) 已要求将重新生成与冻结输出后重评分分开、用配对读数与多个 seed 报告不确定性。本文小样本训练配置的反例留日报，不给出统一温度、seed 数或方法总体排序。

## BrowseComp：难找、易核与不代表开放任务

- [04-10 原文与作者 PDF §§2–5](https://cdn.openai.com/pdf/5e10f4ab-d6f7-442e-9508-59515c65e35d/browsecomp.pdf)：从稳定、可核短答案反向构题，筛掉一组旧模型可解和人类易找到的题，测的是受筛选的持久搜索。总 1,266 题，人核任务 1,255；不用 AI 的核验者 367 题自报能找到答案，其中与原参考一致 317/367。分别报告找得到和与 gold 相符，不把 86.4% 误作全部题的人类正确率；实际耗时自报，通常约两小时找不到可放弃，并非真实自然请求构成。
- [原文模型表、Test-time/Aggregation](https://openai.com/index/browsecomp/)：GPT-4o 无/有浏览 `0.6%/1.9%`、无浏览 o1 medium `9.9%`、Deep Research `51.5%`；最后一个受过同型任务训练，不隔离底座、工具和更多 compute。单次增加浏览 effort 和每题最多 64 次重试后按置信选择是不同干预，平均准确率不代表统一搜索调用、费用或长答证据完整性。机会分母、失败尝试、检索与模型调用应计入。
- **Books：已有覆盖。** `PLATFORM-EVALUATION-SYSTEM` [Ch66 §Dynamic Reference](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#dynamic-reference-必须与-agent-共享同一-live-state) 后部已区分可执行 gold、source freshness 和让旧模型/工具参与筛难后的人口，不把检索命中当答对；短答事实与独立验证的这个工作点只留日报，不改 Agent 检索机制。

## Seed-Thinking 初稿：版本化续跑与 RL 算法、评价分账

- [固定初稿 pp. 5–8 §§3–5](https://raw.githubusercontent.com/ByteDance-Seed/Seed-Thinking-v1.5/a3f31f233fce2db3ee3aa43c20fd455264c17ad7/seed-thinking-v1.5.pdf)：可验题用 verifier，非可验题用偏好模型；在 HybridFlow/Ray 下 colocate 训练和生成，长输出造成同步尾部阻塞。SRS 以 completion ratio `α` 表示最新版本完成的 on-policy 人口份额，剩余 partial generation 转独立单元、由版本化快照异步续跑。§5.2 另述 FP8 和并行，不能把报告引言的 `3×` 迭代数字全归 `α`；未给可复算等 GPU/相同轨迹人口的对照、数值陈旧上界、每段概率记录或同质量收敛。VAPO、DAPO、actor/critic GAE 和 Clip-Higher 分开看，不能当 SRS 的优越性证据。
- [同稿 pp. 9–10 §6 Tables 2–4](https://raw.githubusercontent.com/ByteDance-Seed/Seed-Thinking-v1.5/a3f31f233fce2db3ee3aa43c20fd455264c17ad7/seed-thinking-v1.5.pdf)：旗舰 200B 总参/20B 激活不等同等算力。数学是 32 份输出的平均，GPQA 8 份，Codeforces 的 `36.3 avg@8` 和 `55.0 pass@8` 是不同估计量；内部 SWE sandbox 带星号另报，SimpleQA 12.9% 对 R1 30.1% 是反侧。Table 4 只测 Qwen32B-dense 与限步 Seed150B-MoE 的 DAPO/VAPO 排序，不是旗舰同 compute 的通用结果；RFT 快饱和但 AIME avg@32 `58→54%`。人评按会话胜负与逐轮 rubric 分开，印文 `8.0%` 不重算为普适优势。全训练、rollout/资源切换、数据及验证费用均未闭合，不用 04-14 Blog 或后续改稿补洞。
- **Books：算法已有覆盖；SRS 整合，独立 POST 通过。** Ch32 已有 length-adaptive GAE、policy/critic 合同；`TRAIN-DISTRIBUTED-TRAINING` [实际落点与两肩](#两处-books-写后交接)只补最新策略完成份额作为同步退出控件，不改 Ch32，不把旧快照轨迹变成 on-policy。

## Kimi-VL 固定初稿：视觉编码与语言 token 预算分开

- [固定首稿 §§2.1、2.3–2.4](https://raw.githubusercontent.com/MoonshotAI/Kimi-VL/e4df4e7cff586fe7a4eccdecff477f950fb3b3e0/Kimi-VL.pdf#page=3)及固定 Instruct 的[预处理配置](https://huggingface.co/moonshotai/Kimi-VL-A3B-Instruct/blob/704b5c8dd92ce59334c94107efcbd8cf00b46832/preprocessor_config.json)、[图像预处理](https://huggingface.co/moonshotai/Kimi-VL-A3B-Instruct/blob/704b5c8dd92ce59334c94107efcbd8cf00b46832/image_processing_kimi_vl.py#L40)、[编码与连接器](https://huggingface.co/moonshotai/Kimi-VL-A3B-Instruct/blob/704b5c8dd92ce59334c94107efcbd8cf00b46832/modeling_kimi_vl.py#L543)：继承 NaViT 变长拼包，按每图 patch 数切视觉注意力边界，插值 SigLIP 位置向量并加 2D RoPE。固定路径 patch 边长 14；超过 4,096 的预估 patch 数会先缩图，再补齐到 28 的倍数，所以 4,096 不是补齐后的严格总上限。400M MoonViT 先编码完整的预处理 patch 网格；2×2 邻块通道拼接再经两层 MLP，把 `P` 个视觉位置变成 `P/4` 个送入语言端的内容位置（不计协议 token），省的是语言端位置，不省已经付过的视觉编码。16B 总参/2.8B 活跃只述 MoE decoder，不是 VLM FLOP 或延迟。
- [固定首稿 Table 2、Table 3 与 §§4.1.4–4.1.7](https://raw.githubusercontent.com/MoonshotAI/Kimi-VL/e4df4e7cff586fe7a4eccdecff477f950fb3b3e0/Kimi-VL.pdf#page=9)：Instruct 在 4K 截图 ScreenSpot-Pro 的 Table 3 得 34.5，不等于全部原像素进 encoder；InfoVQA 83.2 对表中 GPT-4o 80.7 不是等视觉预算消融，LongVideoBench-val 64.5 对 GPT-4o 66.7 是反侧。MMLongBench-Doc 表列 35.1、§4.1.6 写 34.7，两处不齐，不取单一数值。Table 2 的 NIAH 在 `(65,536,131,072]` 桶为文本 87.0、视频 91.7，128K 上限不免长段退化。没见等输入/等视觉 token 的整图与切图隔离对照或端到端运行成本；缩放、补齐、编码、投影和语言解码预算分账，Thinking 的训练和生成流程不并入 Instruct 评价。
- **Books：已有覆盖。** `MULTIMODAL-REPRESENTATION` Ch23 [统一表示协议](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#表示演进从专用特征到统一协议)已区分单纯通道投影与位置压缩；[让后续消费者承担细节读取](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#让后续消费者承担细节读取)已明确空间重组只缩短传给语言骨干的序列，缩放和全量视觉编码仍付费。固定模型参数及评测口径留日报，不重复写书。

## 两处 Books 精确 PRE

保留以下原始提案与写前哈希；[独立 PRE](INDEPENDENT.md#ch54-和-ch36-两处窄写前复核)明确收窄 Ch36 一句。两处已写，实际落点在[写后交接](#两处-books-写后交接)。哈希均为 SHA-256，两肩含原 LF。

### Ch54：下一块到达不等于留到消费

- [Ch54 原位置](../../../../../books/part-05-inference-system/54-gpu-memory.md#装得下之后还要检查搬得动)，原文件 `afeb0beab4a309dea0a12e0801d72c6b8a0ec80c1ea4eb3663dfb9674939a2bd`。插在第 257 行「容量约束回答同时存什么……」之后（`83fcb1c3944980203961980cfb7496f71427bc8ab064225f51bde652026403e8`），第 259 行「因此先用容量账确认可行……」之前（`9a67f7fca4f84ca8c7505139923db3481bf830d143aad3768e1090b0a3e30a86`）。先承接理想重叠的下界，再归回容量、流量、关键路径三账；不把它插进后续减少 bytes 的分支。

同一次 attention 扫描内，当前的 K 块已进寄存器时，可以用计算与访存的重叠窗口，把下一 K 块从 HBM 预取到共享 L2；判据不是预取是否发出，而是实际加载下一块时它是否仍在 L2。它可能先逐出别的有效块，也可能被同批其他块在消费前逐出，导致按需加载仍得读 HBM；若带宽已饱和，提前读还会争用当前流量。[受限内核对照](https://arxiv.org/html/2504.06319v1#Sx3)支持按工作点验这条路径，不意味着减少驻留 KV 或保证请求提速。计入预取指令、共享 L2 占位与逐出造成的重复读；没有可用重叠或留存窗口时，保留按需加载的原内核。<!-- source-family:SF-2025-ARXIV-2504-06319 -->

### Ch36：最新策略完成份额作为同步退出控件

- [Ch36 原位置](../../../../../books/part-04-training-system/36-distributed-training.md#rollout-与-update-pool-的边界可以移动但-policy-identity-不能漂移)，首次读原文件 `5fc7b365ef4310903567488ff16a1dbf2773d43f9596f4d6c901a04b89db8e1e`；共享文件其它改动后实读 `fc8ad62a1338e5280c6499169f1bf094ac3040469dbe727de68329aeba4a840d`，两肩哈希保持一致，位置下移两行。以重读位置为准：插在第 2379–2380 行两个既有 source-family 标记之后（合块 `ec240b3d55eb5f45b40b06c0893cefbdc3af570275d33e5959f6ebbd2a27455b`），第 2382 行「固定 rollout pool 内，speculative decoding……」之前（`6bd9d0f57a28fd4fb6495250a5e8411cf54ac9b0576a2679cdfc71718ca8f36d`）。左肩已有资源迁移和 policy identity，拟文选择同步轮等谁、等多久，右肩仍讲固定池内怎样更早做完同一批。

即使两池容量不变，也可以把本轮由最新策略生成完毕的轨迹占应生成样本的份额设为同步退出条件，而不等最长一条。达到这道门槛后，未完轨迹可用对应的旧策略快照在独立资源续跑；[原技术稿的 SRS](https://raw.githubusercontent.com/ByteDance-Seed/Seed-Thinking-v1.5/a3f31f233fce2db3ee3aa43c20fd455264c17ad7/seed-thinking-v1.5.pdf#page=8)中的 `α` 是最新策略完成的样本份额，不是 token 进度或陈旧上限。快照续跑只完成生成，不能把旧轨迹记入最新策略的份额；进入训练仍须核对轨迹完整性、生成版本和 learner 的接纳规则。另计快照驻留、状态交接或重算、续跑资源与后续样本质量；版本无法对齐或节省的等待抵不了代价时，保固定同步批次、按原策略完成。<!-- source-family:SF-2025-BYTEDANCE-SEED-THINKING-V1-5 -->

## MoC-System v3：只报新增失败实测和模型边界

- [v2 §§3–5](https://arxiv.org/html/2408.04307v2#S3)与 [v3 §§3–5](https://arxiv.org/html/2408.04307v3#S3)已有两级部分专家 checkpoint：GPU→CPU 时选一部分专家，再从该集合挑子集持久化；§5.2 的三缓冲也不是 v3 新机制。v3 额外说明节点 agent 及缓冲状态流转；不是每次已发起快照都等于耐久提交。
- [v3 §§6.2.4–6.2.5、Fig. 13](https://arxiv.org/html/2408.04307v3#S6.SS2.SSS4)用 ASTRA-SIM 和设定的 A800/H100 利用率、snapshot 带宽比拼规模、GPU、并行方式和长度。理想未藏住的 GPU→CPU 暂停取 `max(T_snapshot − T_F&B, 0)`；固定模型的较长序列改变计算窗口，不增加该参数快照字节，但 CPU→持久层、文件系统压力及近似恢复代价仍在，不能外推 GPU 数量断点为实测或固定规格。故障代价模型还依赖恒定故障率和检查点间隔，不是实际相关失效分布。
- [v3 §6.3.4、Table 4](https://arxiv.org/html/2408.04307v3#S6.T4)新增 OLMoE/Alpaca 微调中途注入一次中断的对照，FT-Full 逐检查点保存完整状态，FT-PEC 每次保存 1/8 专家；七题集平均 `64.09/64.06`，RTE `66.06/65.58`，部分别项方向不同。冻结全部专家是另一训练分支，不能当 PEC 的因果消融。没有重复故障/seed 波动范围、exact restart 轨迹等价或一般预训练结论，也未给本表独立的端到端快照、回放与质量预算；另计 staging、持久化及恢复，保需要精确重启时的完整一致快照。
- **Books：已有覆盖。** `TRAIN-CHECKPOINT` Ch35 [异步保存](../../../../../books/part-04-training-system/35-checkpoint.md#异步保存移动了-pause而没有删除-io)已有前台 pause、GPU→host 和持久写入分账；[有界近似恢复](../../../../../books/part-04-training-system/35-checkpoint.md#精确恢复之外有界近似恢复是一项显式选择)已区分不同时点单元、完整状态、重建与质量验收。专家轮换与两级机制并非本次新发，v3 有限实证只支持该旧边界，不写书。[正式独立回执](INDEPENDENT.md#kimi-vl-与-moc-system-正式证据)确认为重要修订、深入完成、不重复评分。

## 两处 Books 写后交接

按[独立 PRE](INDEPENDENT.md#ch54-和-ch36-两处窄写前复核)各写一段，Ch54 逐字匹配拟文，Ch36 只替换成「在这种调度设计中，其余未完轨迹可交独立资源，借助有明确版本的策略快照续跑」。唯一 source-family 标记均已核；移除新增段及一个新增空行后，文件逐字节恢复各自 PRE 的完整 SHA-256。[独立 POST](INDEPENDENT.md#ch54-和-ch36-实际写后复核)已通过并释放两处窄写权；不签整日。

| 写后位置 | 工作树 SHA-256 | 左肩 SHA-256 | 右肩 SHA-256 |
| --- | --- | --- | --- |
| [Ch54](../../../../../books/part-05-inference-system/54-gpu-memory.md#装得下之后还要检查搬得动) 第 259 行，肩 257/261 | `637f9a92d88aa90b44123e309dbb18ea2a83ab13f6c71b77e9e8dd7513de0656` | `83fcb1c3944980203961980cfb7496f71427bc8ab064225f51bde652026403e8` | `9a67f7fca4f84ca8c7505139923db3481bf830d143aad3768e1090b0a3e30a86` |
| [Ch36](../../../../../books/part-04-training-system/36-distributed-training.md#rollout-与-update-pool-的边界可以移动但-policy-identity-不能漂移) 第 2382 行，肩 2379–2380/2384 | `636b8438b9131d89b942dc9c6f6ccb590e33f3fc7b2673b32eaa65c1f84b2bd7` | `ec240b3d55eb5f45b40b06c0893cefbdc3af570275d33e5959f6ebbd2a27455b` | `6bd9d0f57a28fd4fb6495250a5e8411cf54ac9b0576a2679cdfc71718ca8f36d` |
