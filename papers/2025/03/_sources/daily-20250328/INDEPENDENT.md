# 2025-03-28 Daily：独立复核

## 首批准入与代表排除

复核者：主协调 Codex（非 03-28 作者）。实际读取[同日官方 CS 回放](https://web.archive.org/web/20250327114752id_/https://arxiv.org/list/cs/new) 2,058,192 字节，SHA-256 `b7ab72d46189c1cc2c5f5bfc181bda622ce3406fa01af5611ee5516af82e029b`、345 New / 49 Cross / 281 Replacement，各具名完整榜面题摘及精确链接吻合。只签第一批，日期保北京时间 03-27；不签正文、Books、其它版本或整日。

| 榜位／材料 | 独立校准与必要反侧 |
| --- | --- |
| #45 [Cross-Tokenizer Distillation](https://arxiv.org/abs/2503.20083v1) | 2+2+2=6，标准。不同分词边界下真正需要的是序列前缀概率约束，而非按 id 匹配；核近似似然的误差、示范与学生相同/不同的对照和多 tokenizer 代价，不授精确分布等价。 |
| #91 [Maya](https://arxiv.org/abs/2503.20191v1) | 2+2+2=6，标准。虚拟设备记录实际调用与计划，再给模型和通信计时，与手写工作负载 trace 分开；核真实后端比较、短步校准和外推误差，不由模拟器可运行签训练实测或恢复。 |
| #106 [Qwen2.5-Omni](https://arxiv.org/abs/2503.20215v1) | 3+2+2=7，深入。并入官方 03-27 00:00:45 BJT 发布同族，不将 HF 创建或固定 commit 时光当此前公开证明。只取确定有当日原发的官博与原榜工件；若出现前窗公开同核心固定模型卡而不是今天可读的旧提交，再定点核重复。正式核音视频对时、Thinker/Talker 分界、chunk 消费与首包端点。 |
| #133 [L4](https://arxiv.org/abs/2503.20263v1) | 2+2+2=6，标准。独立的故障簇/节点/执行家族诊断有对照信号；先核误报警/定位和根因不同分母，不从日志关联推出恢复时间或归责。 |
| #188 [MoLe-VLA](https://arxiv.org/abs/2503.20384v1) | 2+2+2=6，标准。条件跳层而非固定深度，需核选择器开销和样本难度、所测试具身平台，不将感知模型预算当动作安全或稳定时限。 |
| #250 [Adrenaline](https://arxiv.org/abs/2503.20552v1) | 3+2+2=7，深入。任务是把 decode attention 在可用 prefill GPU 与 decode GPU 之间再分配，和普通 PD 独立池不同；须核堵塞反侧、搬运所有权、实际完整 SLO 与配置，不用单阶段速度代整体。 |
| #342 [R1-Zero-Like Training](https://arxiv.org/abs/2503.20783v1) | 3+2+3=8，深入。区分 base checkpoint、本批长度分母与组 reward std 对 token credit 的两种效果，不能用 GRPO 一个名字盖掉差异；Ch33 已有此来源入口，须查正文中实际合并的反侧和决策，不自动写 Book。 |

独立代表排除：#1 两套现有姿态检测在舞蹈同步测量，范围外；#113 复述架构和公开榜例，无设计差额，贡献排除；[Zendesk 原官文](https://openai.com/index/zendesk/)描述应用流程但无匹配对照或运行时新合同，官方 RSS 可定位到门内，不把营销目标或 CoT 文字当验收。#12 的外部早稿问题仍保留，已限制的入口不重试；Anthropic 两篇发布时间问题在第二批另核，不在此处选入或采用安全/生物案例。

## 第二、三批及末批具名准入校准

复核者：主线程 Codex（不是 03-28 作者）。只核 [第二批](BATCH2.md)、[第三批](BATCH3.md)和[末批有反侧四项](DISCOVERY.md#末次题摘门槛闭合)。实读 03-27 历史原榜的标题/ID/版别与各精确 v1 完整题摘，定点到影响准入的公式或评价；未签这些项的 Books、终稿或整日。宽榜 345/49/281 不计作候选。下列命题是审阅口径，进入标准/深入后仍要写实际对照、反例和到达位置。

| 项目 | 独立准入及必须保留的限制 |
| --- | --- |
| #41 [Adaptive Orchestration v1](https://arxiv.org/html/2503.20074v1#S3) | 6 分标准。部署单元是 model/hardware/framework 三元组；容量动态闭环有成本与可用性模式，并非一般“一套容器任意硬件”。§5 Stable Diffusion 的 AWS Inf2/Trn1/L4/A10G 对照需分别判断低价、容量足够和 fallback，少量图像示例不能认证后端数值或质量等价。 |
| #121 [Unconditional Priors Matter v1](https://arxiv.org/html/2503.20240v1#S4) | 6 分标准。互换的是 CFG unconditional 支路，不是整条条件生成路；两条噪声预测须在相同时间和表示可用。§5 单条件、双条件、有/无底座及额外模型不拼成一个结论，不能说所有微调都产生坏先验。 |
| #137 [ViLBench v1](https://arxiv.org/html/2503.20271v1#S4) | 6 分标准。把视觉生成器与 step/final scorer 分账，模型能力排名不等于重排能力。§4 同题选优需锁定生成器与候选池；o1 是 4 候选、其它设置 16，不能任意跨 sampler 比训练增量或用 PRM 一词代替过程检验。 |
| #167 [Dynamic Pyramid Network v1](https://arxiv.org/html/2503.20322v1#S4) | 6 分标准。路由对象是真正不同的 pooling 比例，分配发生在多层指令微调后的视觉流，不等训练免费或在任意 checkpoint 直接部署。§4.5 FLOPs 只估 MHA/FFN，不能用最高百分比判断等质量时延或把路由开销忽略。 |
| #186 [UB-Mesh v1](https://arxiv.org/html/2503.20377v1#S3) | 7 分深入。分层直连、跨层路由和模型/数据切分是共同设计，不能用多路径替代 topology-aware group 归属。分清有实际构型的 pod、等规模估算和可靠性模型；别将厂商成本、拓扑均衡或 05 月扩写当本 v1 普遍保证。 |
| #245 [Parallel Decoding v1](https://arxiv.org/html/2503.20533v1#S3) | 6 分标准。预先生成分支位置，短生存期定制 mask 让可并行分析共享序列；合并仍有依赖，损失非严格目标分布保持。§4 检索/多文档 QA 的长度与准确度反退须随速度报告，不从 dec time 得全链或任意数学题。 |
| #323 [RAPM v1](https://arxiv.org/html/2503.20744v1#S3) | 6 分标准。两种轨迹位置目标是低训练资源的选择，不等四步推理与一步同费。§3.5 教师预计算与存储不能从“单卡 batch 1”删去，§4 同 FID 亦非绝对视觉质量或端到端推理实测。 |
| #324 [MATHGLANCE v1](https://arxiv.org/html/2503.20745v1#S3) | 6 分标准。基础图形目标和完整数学问答解耦，标注类型和微调输出口共同改变。§3 需保任务级差异，不能把几何图形错误统称因果、或照用同样成绩代表开放图像。 |
| #55 [HM-Diffuser v1](https://arxiv.org/html/2503.20102v1#S3) | 6 分标准。PTE 拼接扩域和分层推断分别改训练分布与计划长度；Maze2D、仿真 Kitchen、Gym settings 不能合并成真实机器人闭环或全时长普遍优。 |
| #67 [TheoryCoder v1](https://arxiv.org/html/2503.20124v1#S3) | 6 分标准。观测拟合低层可执行 transition，高层抽象调用它规划；真实环境交互再改预测，不等 LLM 直接输出最优政策或所有观测可唯一识别。限普通网格世界与执行验证，不扩展未经证实的现实控制。 |
| #97 [Open Deep Search v1](https://arxiv.org/html/2503.20201v1#S3.T4) | 6 分标准，采用的是**新增可定位对照**而非早已公开的代码组合。Table 4 的 Base→Search-only 在 500 题 SimpleQA 与 FRAMES 方向不同；FRAMES 的 34.3→27.6 与叠规划改善不等独立控制检索预算，别把总体榜混来作消融。 |
| #179 [Self-ReS v1](https://arxiv.org/html/2503.20362v1) | 6 分标准。利用 query 条件下模型读数再合并高密片段，而非原生上下文不花成本增加。追踪反射读取、帧预算、显存及 greedy 配置；同 GPU memory budget 的作者速度不外推到吞吐或每个短视频。 |
| #202 [Latent Beam Diffusion v1](https://arxiv.org/html/2503.20429v1#S3) | 6 分标准。跨图路径的 prompt/视觉一致性用于搜索，不是通过一张静态图的分数直接选每帧。§5 beam width 与 lookback 是增加搜索的代价，作者对照及人评不认证任意开放视频或不确定性。 |
| #221 [Dissecting and Mitigating Diffusion Bias v1](https://arxiv.org/html/2503.20483v1#S4) | 6 分标准，限无害模型审计。区分相关特征、特定干预的局部生成分布变化和画质保持；P2／Stable Diffusion 的人群与输出口不同，不能把受限置信或评价器标签升级为公平保证。 |
| #231 [MLLM-Selector v1](https://arxiv.org/html/2503.20502v1#S4) | 6 分标准。抽种子训练先建立可执行指令能力，再度量必要性并按分组覆盖选例；种子与评分也花成本，不混部分任务低于 1% 点和 50% 量级全表。 |
| #278 [Model Merging for Long-to-Short v1](https://arxiv.org/html/2503.20641v1#S4) | 6 分标准。是共享基座后的快慢两个 checkpoint 选择，不是运行时截断。Task-vector、SVD、activation 设置以及 prompt/few-shot 不全等条件，反退和跨规模区别须留，不能只写最高 55%。 |
| #13 [ACVUBench v1](https://arxiv.org/html/2503.19951v1#S4.T5) | 6 分标准。Table 5 同 Gemini 1.5 Pro 配置的 AV／video-only／audio-only 改了输入通道且分数变化，能改变“只用视觉分数代表视听”的判断。MCQ、排序、说话人转录 WER 与不同标注不合分。 |
| #332 [MCTS-RAG v1](https://arxiv.org/html/2503.20757v1#S4.T2.fig2) | 6 分标准。真实同模型 ablation 有两种 retrieval action 与 rollout 预算控制，确不只是改名组合。两组同名对照不混，更多 rollout 部分反退；不领取等 wall time 或泛化提升。 |
| #345 [Mobile-MMLU v1](https://arxiv.org/html/2503.20786v1#S6.T3) | 6 分标准。固定正确选项位置的同题对照揭示排序/标签依赖，不以移动题材入选。标准审阅保各模型任务与实际变换数，不从多次随机接近证明无偏、概率质量或端侧功耗。 |
| [OpenAI Agents SDK v0.0.7](https://github.com/openai/openai-agents-python/releases/tag/v0.0.7) | 03-26 16:08:19Z 公布为 BJT 03-27；6 分，同发布有真实工具循环纠错，须深审相关实现。[固定 `_run_impl.py`](https://github.com/openai/openai-agents-python/blob/v0.0.7/src/agents/_run_impl.py#L319-L329) 实际条件是 agent `reset_tool_choice=True` 且 tracker 已记录该 agent 用过工具时，写 `tool_choice=None`；不是 PR 评论提议的条件组合，也不承诺主动禁止以后调用。MCP list 缓存/刷新范围按 tag 原文，不能带入后续 transport 或权限实现。 |

**三项修订准入（不重复评分）：** #472 [Medha v2](https://arxiv.org/html/2409.17264v2) Figs. 16–17 相比 [v1](https://arxiv.org/html/2409.17264v1) 的独立 decode-only 加入同资源 70B/64H100、ShareGPT4+5%长请求的混合端点，不能从 v1 的近 40% 混为 v2；#585 [Draft Distillation v2](https://arxiv.org/html/2503.07807v2#S4) 相比 [v1](https://arxiv.org/html/2503.07807v1#S4) 的 Table 3 新增 200k 训练集的推理草拟对照，不看域外专门主题、也不把 acceptance 当端到端；#635 [Flow/RBF v2 Appendix A.5](https://arxiv.org/html/2503.19385v2#A5) 对比 [v1](https://arxiv.org/html/2503.19385v1#A5) 明示 ESS 阈值、越不过则保祖先 identity、重采样才重置权重，这是关键基线复算条件，不说主 RBF 机制或报告预算发生改变。阈值若未披露据实，不从 v2 反造 v1 实验设置。

**代表排除和停点。** 实读 #20 v1 Table 4 的 next-k 与 CoT 比较，维持旧任务的局部 horizon 反例，不新立通用推理结论。#241 GAIA-2 的必要原始日期和 Fig.13 预算口径不一致保[作者记录](BATCH3.md)；没有可复核更早 PDF 字节的日级档，不拿当前 PDF 替代历史，且不把同机制的评价口径分歧当另一场新能力。#12 继续按明确的同作者早原稿证据与 OpenReview access 边界，不能绕过。BATCH2 四个弱修订排除仍须使用已列直接差分作日级抽检；本批不代其正式结论。

## Adrenaline 的必要证据与 Ch55 精确 PRE

主线程 Codex（非书稿作者）。独立实读 [v1 §2.4、§3.1–3.4/Fig.8、§4.1–4.4](https://arxiv.org/html/2503.20552v1#S3)。一次选择明确属于某请求的远端 Attention，KV 由对应 executor 保留，在每层将本步 QKV 聚合发送、远端结果回到 Decode 与本地 sub-batch 合流；本地 QKV/O projection 与 FFN 不换 owner。新 request metadata 和 block management 可以提前布置，不能取消真实每层依赖；2D CUDA graph 以本地/卸载容量对选图，有实际 graph memory/padding 开销，MPS 限 SM 不是 HBM 带宽隔离。§3.4 的资源比例只是 profile 后上界，不作现实尾 SLO 保证。8×A100 80GB 单机 NVLink、FP16 Llama-2 7B/13B，ShareGPT/OpenThoughts 的 prompt/输出分布不同；低负载 throughput 近似，ShareGPT 80% offload 因远端不可完全重叠落后于 70%，ratio 图题为 Fig.15，正文错引 Fig.16（其题是 HBM）。不采用不一致的 vLLM 版本或峰值，稳态吞吐截尾不当任意业务 goodput。7 分深入的窄命题支持写入。

**PRE 通过并仅授权本位。** 现行 [Ch55](../../../../../books/part-05-inference-system/55-pd-disaggregation.md) SHA-256 `65179018e727b0a31dafdc41e135d7539641dab2ff4fa3355afd0e878f04b23f`；完整两肩与拟文一致。现稿已讲整请求改派、配对 KV 副本和固定 A/F 资源池，未覆盖这个本次明确的中间选择：同一次生成继续用既有 P/D 角色、部分请求逐层跨到 Prefill 共卡 executor，又因此引入每层 join。在“它用额外驻留和持续同步…”一段后、`### Precision、布局与参数身份分别验收` 标题前按 [完整拟文](BOOKS_PRE_ADRENALINE.md)，**仅把“Prefill 首 token 的 SM 余量”改为“为 Prefill 达成 TTFT 留出的 SM 余量”**，其余逐字。仅授权 Euclid 该一段，其他同时写入已签文件的各自位置不碰；两肩实质漂移、近段重复或有其它写者冲突须先复核，不开启章末累积。实际写后须对段、两肩、身份、净后缀报告交独立 POST，本回执不代实际写入或整日。

### Adrenaline 实际 Ch55 POST

主线程 Codex（非写入者），**通过**。实际落盘 Ch55 SHA-256 `07949ca954639db826885c4f1408e3a69b4fe43472708e287f2e702c1429fe69`；唯一标记 `SF-2025-ARXIV-2503-20552` 在 462 行，段落 SHA（不含换行）`296a1a31d8b064f16a286e7cbc90589731e4187dd795c22c94029860d84a3b07`，与授权措辞变更后的完整提案逐字相同。在内存投影删此段及紧邻空行，恢复原 SHA `65179018e727b0a31dafdc41e135d7539641dab2ff4fa3355afd0e878f04b23f`；无其它 Ch55 差额。复读左右：配对副本讲整请求改派，实写段讲原角色不变情况下的逐层合流和不足时退回；随后进入正交的 precision/布局验收。实际保 A100/NVLink 和高卸载比例反退，没有扩大到跨机、保 TTFT 或普遍吞吐。允许报告标该唯一段已整合，写位释放；日报尚未签。

## 末三项具名修订：独立准入及必要证据

主线程 Codex，非作者。实际对比所列精确旧稿和原榜指定新版版本。仅签三组修订及不写书，非日验收。无须重读无关原始基准。

- **#460 SGDRC v3：通过重要修订，深入，仅报告。** v2 Missile §5.3 有旧的 shadow page table 分区；v3 §7.2/Fig. 14 确增受限双布局：闲置/共驻改变读权重与输出的布局，读取中间态要按最后实际 producer 所用布局，而非消费者见当前调度状态就猜。§9 的两 GPU 平台、DNN/workload trace 与 online LLM 不同，需支付 profile、双副本、共享缓冲和依赖处理，不能从带宽隔离叫法签安全/MIG 同等或吞吐必胜。现 Ch54 有重分区和实际状态，限定平台比较留报。
- **#465 MagicDec v4：通过重要修订，深入，仅报告。** v3 已有压 draft KV 与固定 selection。v4 §4.4/Fig. 5 增 32K self-spec Llama-3.1-8B 的经典区别：SnapKV 与 PQCache 用实测接受率，预测速度取决于每次 query 搜索从哪儿收费；cwe/qa-1 与多 passkey 再测并不共用最优。Appendix A.3 两套 8 H100、PG-19/32K 的后端实测另一口径，MLC verification 含一步 draft decode，不能拿预测/实测或两个表的 latency 字段直接相减。现 Ch48 已是按真实提交进展与资源开销比较，不把有限量写回通则。
- **#471 Relevance Judgments v2：通过，但必须改正作者理由。** [v1 §6](https://arxiv.org/html/2409.15133v1#S6)已明确「额外人标／池化让 judge 有被测系统没有的条件」以及后续系统可能越出这一边界；不能写成 v2 第一次引入特权例外。v2 §§5–7 真新增的是检索 ranking、固定不完整 qrels 和记分函数之间的形式化，Theorem 1 的最佳性绑定**在该 qrels 下偏好按已标相关性排序的指标**，不是任意实值指标，也不证明生成标签模型自身运行就是最优检索器。v2 §7 把旧特权例外原意保留，新增不要假定未知预训练数据含相关性标签和更具体的对照语境。无新实测、有限池外发现不等真实能力上界；重要修订仅作范围纠正，Ch66 现有 reference 身份已覆盖。作者勿用旧有例外文字当新主张，修正笔记和正文后再签本项投影。

## 首批其余六项正式证据

主线程 Codex（非作者）。接前面的日期/准入及 Adrenaline 单项必要与书稿回执；回读作者形成的正式正文和精确 v1 的必要机制、对照及限制，不作全日报验收。

- **#45 Cross-Tokenizer Distillation（6 标准，仅报告）。** §3.1/Fig. 2 首尾的 tokenization bias 依赖教师/学生边界的隐含排除集合，unigram 估计只是决定哪些共同片段可比较；不证明同字符串下模型的归一分布等价。Table 3 zero-shot CoT 的 ALM+SFT 平均 49.0 vs SFT 47.7，纯 ALM 为 44.6，不能说直接替代所有 SFT；byte 比较学习成本不同。Ch11「跨词表监督需要重新定义概率事件」明确共同事件、未覆盖质量和近似支持，当前配方不需写入。
- **#91 Maya（6 标准，仅报告）。** §4 真实训练代码只用于捕获 host 发射、tensor metadata 和 collective 依赖；运营 kernel 时长按设备预测，host 片段计时与最后所预测的 step (区分)。§7 分开低 GPU 数校准和多卡误差，16K H100 是代表 worker 去重后的估算，实证不是 16K 实训网络/故障恢复。Ch36 的预测和真实训练验收约束不改。
- **#106 Qwen2.5-Omni（7 深入，已有覆盖）。** §2.2–2.4 的 TMRoPE 时间粒度、2 秒音频输入块和 renderer 有限前瞻不是相同等待；Talker 同时消费 Thinker 高层和文本 token，不各自自由发声；T9/T10 的音质与可懂度不替真实流式首包或 P99。Ch24 已将异步发声/独立文字消费，以及旧 chunk 路径有右看与后续逐帧合成区别；具体时钟、位值只放日报。
- **#133 L4（6 标准，仅报告）。** §6.1 实际集合是 100 个已失败作业，设备平均数、硬件已标根因的 42 子集、日志匹配和最终节点 top-1 各是不同人口。排名帮人缩小调查，不证明日志因果、正常运行低误报或 checkpoint 可恢复性。Ch36 的观测责任及恢复分开，无新写入。
- **#188 MoLe-VLA（6 标准，仅报告）。** §3.2–3.5/§4 的层子集由机器人当前反馈与任务表示调，不能当 token 稀疏 MoE 流量。实机 FR3 表的 pull 或 pour 与 CogAct 有相同成功率，局部平均差不能替仿真 STAR+CogKD 的消融或实时可靠性；涉及碰撞/失控只保风险边界，未输出执行指令。Ch26 现分动作状态、控制节拍、验证，不用本数据改执行规范。
- **#342 Dr. GRPO（8 深入，已有覆盖）。** §2 与 §3/Qwen2.5 对照不并列为单因：模板能改变基座的可观测书写轨迹，参数优化损失的实长分母和组内 std 则各改变梯度权重；Eq.2–4 去两项、代固定生成预算不能套成任意实际 clipped PPO 同梯度或替代 DAPO。Fig. 6 是特定模型训练反侧、三倍思考字数也不是泛化。Ch33 已有 Dr.GRPO 两分母和 DAPO token-level aggregation 的独立责任，归已有覆盖。

## 八项后批主文、SDK 与四条修订投影

复核者：主会话（非本日报与书稿作者）。用 [实际日报 §3–4](../../28/README.md)、[BATCH2](BATCH2.md) 和 [BATCH3](BATCH3.md) 定点对读精确 v1（标准项只读必要机制、对照、边界），沿用前次首发/修订身份。没有复现实验或改 Books。

| 项目 | 独立结果与采用范围 |
| --- | --- |
| [#41 Adaptive Orchestration v1](https://arxiv.org/html/2503.20074v1#S5) | 6 分标准，通过，仅报告。实验以 SD2.1 把设备和运行框架绑定；成本最低 Inf2 与吞吐较高 Trn1 的配置不互换，900 ms 作为容量拐点而非任意延迟保证。Figs.6/7 是限容／供应缺短的有限 fallback，不认证不同后端数值等价。Ch56 容量可实现域先于成本排序，保原成本及镜像约束。 |
| [#121 Unconditional Priors Matter v1](https://arxiv.org/html/2503.20240v1#S4) | 6 分标准，通过，仅报告。保同一步 latent/条件预测，仅换无条件预测；DiT-XL/2 Table 3 的 SUN397 17.12→14.51、Caltech101 24.05→24.15 方向不同，双条件编辑还要区分两次差分，不能省额外模型路径、噪声绑定和每步费用，未改变 Ch24 的通用条件责任。 |
| [#137 ViLBench v1](https://arxiv.org/html/2503.20271v1#S2.T2) | 6 分标准，通过，仅报告。§2/Table 2 的文字主导与视觉主导子集方向相反，过程评估不是生成性能排序；o1 的 4 候选与其它生成器的 16 不同，不能把覆盖候选和打分器质量合并。Ch66 保独立评分、生成与预算。 |
| [#167 Dynamic Pyramid Network v1](https://arxiv.org/html/2503.20322v1#S5) | 6 分标准，通过，仅报告。同层位 8/16/24 的小档动态 63.29、固定 62.36、大档动态 59.72 是具体任务平均；Table 4 的路由损失可降低代理 FLOPs 又降低 VQAT。池化路由需训练，计 MHA/FFN 的 FLOPs 不代整条延迟和路由开销，Ch23 的视觉信息预算不变。 |
| [#186 UB-Mesh v1](https://arxiv.org/html/2503.20377v1#S6) | 7 分深入，通过，仅报告。实读 64-NPU 2D-FM 的替代构型、实际验证与校准后模拟的区别；1,024 NPU 是 pod 设计数，不等 Figure 22 的仿真即集群实跑。约 7% 差值和成本模型只适用作者方案；路由复用仍要保持 group 的局部性，线缆/故障域和配置成本不能由 APR 抵销。Ch36 保放置、collective 及故障预算。 |
| [#245 Parallel Decoding v1](https://arxiv.org/html/2503.20533v1#S3) | 6 分标准，通过，仅报告。标题先生成、有显式格式约束，后续分支 mask、位置与合并有依赖，不是无条件自回归等价。T1 14B/30 项耗时 36.8→17.1 s、准确率 56→47；T2 7B token/s 增但时间 7.24→8.98 s，保按任务/端点比较，不把 token 吞吐当收敛或真实服务改进。 |
| [#323 RAPM v1](https://arxiv.org/html/2503.20744v1#S4) | 6 分标准，通过，仅报告。§3 的同噪声起点/相对与绝对轨迹位置对齐不等零 teacher 成本，T2 1 A6000 四步 13.91 对两步 14.46，外部多卡一点评价不是等训练预算。单卡 batch 1、生成步数和质量各归其口径。Ch24 不加通用无损或速度保证。 |
| [#324 MATHGLANCE v1](https://arxiv.org/html/2503.20745v1#S4) | 6 分标准，通过，仅报告。独立几何表示诊断并不等全题数学推理；T4/5 文字干扰依是否冲突，Qwen2.5-VL-7B 的关系分 52→56 和 52→30 不能合并。对齐与额外指令数据不是单因素，Ch66 保输入、标签与被测能力分别验收。 |

- **Agents SDK v0.0.7 通过，定点深入、仅报告。** [原 tag release](https://github.com/openai/openai-agents-python/releases/tag/v0.0.7)和本地对应 tag 实际 `_run_impl.py` 定点确认：`reset_tool_choice` 开启、有本 agent 的工具痕迹才把未来强选还原，非工具成功、副作用确认或禁止再调用；MCP 当时为 stdio/SSE，目录缓存需要失效与信任边界。保版本接口，不改 Books 或授任意工具权限。
- **#472 Medha v2 重要修订成立，但 BATCH2 的数据源必修。** [旧 v1 §6.4](https://arxiv.org/html/2409.17264v1#S6.SS4) 已有 3D 及 8B 的端到端曲线；[新 v2 §5.3 Figs. 16–17](https://arxiv.org/html/2409.17264v2#S5.SS3)新增特定等资源 70B/SPP8 对 SPP4+KVP2、共同 TP8 的结果。5% 2M 长请求来自 Medha-SWE 放缩，不是 v2 §5.2 的 ShareGPT4 对照；后者是另一端点。保低负载 TTFT 近合、高负载 P50/P90 TPOT 改善及最大吞吐反侧，SPP 和 KVP 同时改变，不能单归 KVP。本项仅报告，待实际修文定点过。
- **#585 Draft Distillation v2 通过，重要修订深入、仅报告。** [v2 Table 3](https://arxiv.org/html/2503.07807v2#S4)相对旧版增加 200k、多域指令训练、推理域评价的 32B／70B target 和相应 draft 搭配；35.0/33.6 是未训练平均接受率，SFT 增量 +5.0/+11.2 不是端到端速度，两个 target 与 draft 同变不能隔离参数量。只读推理对照，不延伸其它领域。
- **#635 Flow/RBF v2 通过，重要修订深入、仅报告。** [v1/v2 A5](https://arxiv.org/html/2503.19385v2#A5)只对 SMC 软基线新明确低 ESS 触发、未触发保持 identity、触发后权重置一，下一步权重更新两路都有。未给数值阈值，不能假设主 RBF 变化、重跑结果或零传输。
- **#471 Relevance Judgments v2 定点投影通过。** 实查修文已明确特权例外 v1 已有；v2 理想排序只在固定 qrels 和偏好已标相关的指标下最优，无任意评分或实际系统最优结论，未将未知训练数据假定有标签。保原重要修订、不改日期和书稿。

上述为分项结论。后半批由另一非作者独立回读；来源整日验收与 #472 修后回看尚未完成。

## Medha 修后与两处机构原件

复核者：主会话（本日报非作者）。复核实际 [#472 修文](../../28/README.md#472-medha-v2)：§4 与 BATCH2 现按 Medha-SWE 放缩的 5%／2M 长请求，单独保 Fig. 16 的 ShareGPT4 图注，未混 §5.2；剩余的等资源、两项延迟和吞吐反侧未变。该项正式证据及仅报告通过。

- **Anthropic Tracing 联合发布：独立准入通过，3+2+2=7。** 实查[历史 News](https://web.archive.org/web/20250327175937id_/https://www.anthropic.com/news)原对象标题、slug 与 `publishedOn=2025-03-27T09:16:00Z`（北京 17:16），原件 SHA-256 `f217eef34228121ef0072524fc3b6f4be6607046f2d115626a72216203261784`。同 slug 的[发布正文](https://www.anthropic.com/research/tracing-thoughts-language-model)明确同次分享两个互引的作者报告，两源自标 03-27；日期级 midnight 不是实际时钟，随后视频与档案捕获也不代作者新闻字段。不推各文件独立精确上线时分；按一个联合事件、方法与 case 各证其责、不计三项。
- **Tracing 的证据边界。** 实读[方法稿 Local Replacement Model 与 Mechanistic Faithfulness](https://transformer-circuits.pub/2025/attribution-graphs/methods.html)。普通 CLT 的 next-token 匹配和把原 forward 的 attention/归一状态与误差加回诊断模型后，固定 prompt 的 logits 匹配，属于不同试验。后者不解释 QK 路由形成；单层干预方向的相似也会随层累积反退，幅度尤甚。实读 [Haiku 诗歌 case](https://transformer-circuits.pub/2025/attribution-graphs/biology.html) 的无害实验：在第二行开始前的换行位置找到目标韵脚候选，指定位置干预后末词分布与整行可变化；只对选取 prompts 和测试干预负责，不从有些案例看到特征估总体频率或宣称完整规划。实际 [Ch5 Faithfulness Budget](../../../../../books/part-01-worldview/05-what-neural-networks-learn.md#解释模型也有自己的-faithfulness-budget)已经说明替代模型、error nodes、attention 盲区、剪枝、原模型干预及选择人口。若作者采用上述主张与反侧，建议已有覆盖，报内保实例，不再加段。实际 §3/4 新稿仍须回读；不采用攻击、规避、医疗或生物实务内容。
- **DeepSeek-V3-0324 路由差分：重要修订和必要证据通过，仅报告。** 实读[模型仓公开历史](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V3-0324/commits/main)及对应[三文件原 diff](https://huggingface.co/deepseek-ai/DeepSeek-V3-0324/commit/e9b33add76883f293d6bf61f6bd89b497e80e335.diff)，`e9b33ad` 03-27 04:01:53Z，上一提交为该既有公开资产正式发布，链接该家族已收的发布而不改归属。原 diff SHA-256 `50cb98933a33d976745caa4b0e37057d5555cf17ba83d95aedeeb2ef347d19c2`。组外填零在所保留组内的校正分小于零（或等于零且未明 ties）时有竞争，改负无穷且有至少 `k` 个有限保留候选才封口。最终从未加偏置的 sigmoid 分数 gather 是另一路，不能由权重静态不变声称输出仍然相同。删除参数/引用均按固定版本，未运行或外推托管 API、质量和吞吐。实读 [Ch21 Global Balance](../../../../../books/part-02-model/21-moe.md#global-balance局部负载与训练动态分别观测)和 [Ch35 部署产物](../../../../../books/part-04-training-system/35-checkpoint.md#deployment-artifact-的完整交接契约)，本修订给已有支持集/贡献分责一个具体负值反例，不引入新策略或发布合同；保持仅报告，待对读实际 §3/4。

## 整日独立验收

复核者：主会话（非日报和本日书稿作者），合并 Mencius 的[十一项独立回读](INDEPENDENT_BATCH3.md)。逐项对读磁盘 [日报 §3/§4](../../28/README.md#3-候选与判断)：35 个家族条目与 35 个证据段一一对应，22 标准与 13 深入，31 仅报告、3 已有覆盖、1 整合。#179 已在两处明确跨反射路径选视觉 token，并限定 Fig. 5 的 FPS 口径；#231 正文已按必要性分数排序、等大分组和组内 softmax，不再称语义聚类。Anthropic 与 DeepSeek 的两个正式投影分别通过：前者同一提示的完整度是从 236 节点 0.87 到 55 节点 0.70，且明确不是因果覆盖率，选例不估总体；后者只签 v3 参考实现组掩码的正确性差分以及既有混合分责，不推托管服务。实际 Ch55 仍只有当日那一个整合段，沿用独立 POST；不再写 Ch5、Ch21 或 Ch35。其余未变化的分项接上文，不重复阅读全版本。

来源：复对 [原 CS 日榜](DISCOVERY.md#官方原榜)缓存的 SHA、345/49/281 三段、CV/LG/IR 的三个实际回放与 [四主线检索](DISCOVERY.md#主线定向补检)；主题判断限 CL/LG/DC/AI/Vision/Robotics/System/Agent 的查询与有界补检，675 不是候选或读完全文的数。复核 [额外分类](SOURCES.md#分类原榜与机构入口补验)和[机构入口](SOURCES.md#机构夹窗实证)：DC/AR/PL/MA 同日块与 CS 不重加，OS 是明示空的当天块，RO 只签 23/32，CL/AI/PF 只签现有 Subjects 投影；没有独立全分类的无漏断言。Seed 当前官方升序夹窗、Kimi 两邻卡、Google Blog 已读切片和仍缺的 publications 不能互相代替。Qwen 后来可见的旧 commit 不足以移动官发／正式报告日期。LogQuant 保二月作者稿的同核心去重，OpenReview 没有可用历史正文不冒充“无新增”的全证。

负面分层：沿用前批对 arXiv 范围 #1、贡献 #113、官方应用 Zendesk、检索比较 #20、Wayve 早发/分母冲突和 LogQuant 去重的独立核法。本次实际复对七个具名 Replacement 的旧/新受影响处：#523 Fig. 3 图释／层数补字，#575 同 §§3、5.2 的名称更换，#640 Fig. 7 单图的颜色更正，#459 App B/F 已有段落重排及新 App I 对 RAR-b 的描述性对照（无共同实验）；#543 方法与评价段落实处一致，#639 背景措辞变化而目标不变，#447 仅核同设置的非生物定性结果不足以准入，未扩其他领域。没有样本触发同类缺陷扩查；未独立重看宽榜无信号的其余标题/附件，不宣称全榜逐篇排除。

**通过。** 只在日报将精确历史目录、时间证据和访问限制隔离为本窗终态保留项；不支持正面证据、Books 或无遗漏断言。日窗不变。§5 列定点重开条件，不再留正常待办；机械校验另列日报 §6。
