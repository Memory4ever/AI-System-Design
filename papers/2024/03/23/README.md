# Daily Research — 2024-03-23

**规范：** V3
**窗口：** 2024-03-22 ～ 2024-03-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T09:13:43+08:00

## 1. 结论

本窗保留 **31 个家族事件**（28 个首发、2 个既有家族的新对照、1 个重要修订）。值得留下的共同判断是：应先明确哪份状态有权进入后续决策，再选优化目标。多视角扩散中，修正干净估计和同步带噪状态不是同一个操作；参数编辑中，层内约束与跨层分摊也是两条独立设计轴。两项已整合到 Books。MathVerse 的配对题目则表明，答案分数不能给视觉证据来源签字。

这些工作大多只建立有限设计选项：SMART 测的是与参考模型一致的成本，不是答案正确性；Cobra 的端到端路径比较没有隔离骨干差异；视觉 grounding、约束遵从和安全评测均不支持发布保证。逐项采用范围见 §4，外部日期及目录缺口见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 3 月 21 日 JetBrains、3 月 25 日 Sora first impressions 夹窗；账户 MFA 不属研究 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) / 官方对齐及模型公告定点；Claude 3 及 Haiku 均在窗前 | 已检查 | 无 |
| SRC-GOOGLE-AI | [Research 三月档](https://research.google/blog/2024/03/) 和 DeepMind 历史页 8–9；具名风险评估页 3 月 21 日，目标日未见新主线机制 | 已检查 | 无 |
| SRC-META-AI | [官方历史页 8](https://ai.meta.com/blog/?page=8) 由 3 月 20 日 SceneScript 至 4 月 11 日 OpenEQA，主题公告查漏 | 已检查 | 无 |
| SRC-QWEN | [官方历史页 8](https://qwenlm.github.io/blog/page/8/)；Qwen1.5 2 月 4 日、MoE 3 月 28 日 | 已检查 | 无 |
| SRC-DEEPSEEK | [研究入口](https://www.deepseek.com/) 与 [DeepSeek-VL 发布日志](https://github.com/deepseek-ai/DeepSeek-VL#2-release)；机制稿、发布和 demo 日期分开 | 已检查 | 无 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 可见档案至 2024-05-29，官方仓库与目标日定点补检 | 受阻 | 目标日期档案未恢复；§5 |
| SRC-TENCENT-HUNYUAN | 依授权暂停，不发起访问 | 受阻 | 暂停边界，不将之视作已检查；§5 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 与 [GLM-4 官方原件](https://github.com/zai-org/GLM-4) 定点；未定位本日档 | 受阻 | §5 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research) / [论文目录](https://seed.bytedance.com/en/public_papers)；type1 47/52、type2 2/31，各读至实际终止 | 受阻 | 目录缺行，见 §5 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 当前可见下界为 2026-04-15；[仓库标签](https://github.com/PaddlePaddle/ERNIE/tags) 定点补检 | 受阻 | 本日技术原件目录未恢复；§5 |
| SRC-XIAOMI-MIMO | [官方 Paper 目录](https://mimo.xiaomi.com/)，公开 MiMo 技术报告线始于 2025-05-12 | 不适用 | 目标时段 MiMo 公开研究线尚未出现 |
| SRC-MINIMAX | [中英文技术档](https://www.minimax.io/blog) 最早可见日为 2025 年（中文另查），2024 定点没有本日原件 | 受阻 | 本日技术档案未恢复；§5 |
| SRC-ARXIV | [3 月 22 日官方公告存档](https://web.archive.org/web/20240322161809id_/https://arxiv.org/list/cs/new)，覆盖本窗主题、三个分组与有界标题补查，按 ID 归并 | 已检查 | C-TPT、Parcae 首公开日期证据隔离，见 §5 |
| SRC-OPENREVIEW | 按需定点 CMD 与 C-TPT；CMD 窗前公开捕获已恢复，C-TPT 拒绝浏览器及 API 请求 | 受阻 | C-TPT 原件公开日期未恢复；不访问暂停 ID |
| SRC-USENIX | 按需查 [Parcae 会议页面](https://www.usenix.org/conference/nsdi24/presentation/duan)；会议著录为 Apr 2024，不代签绝对首发 | 已检查 | 早稿另见 §5 |
| 表外：[ACL Anthology](https://aclanthology.org/) | 定点查 FiD 同作者、同方法的 2023 正式正文，排除重计 | 已检查 | 无 |
| 表外：[PyTorch Dev Discuss](https://dev-discuss.pytorch.org/) | 定点回查作者 2023 年 depyf 生成码调试机制；今仅收论文独立兼容性对照 | 已检查 | 无 |
| 表外：[IEEE Micro](https://ieeexplore.ieee.org/abstract/document/10477550/authors) | 正式发布为 03-25；同作者 [2021 年研究博文](https://medium.com/riselab/ai-and-memory-wall-2cb4265cb0b8)和 [2023 年具日期更新](https://www.linkedin.com/posts/a-gholami_ai-and-memory-wall-activity-7134672274955112448-6cnT)已公开增长趋势和瓶颈主张，本窗只取精确首版新增的 CPU 比较 | 已检查 | 不主张内存墙判断在本窗首创 |

[原始入口、分组计数、停止边界与排除理由](../_sources/daily-20240323/DISCOVERY.md)。正文未列出的按需来源未触发；未扫描每周来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SMART](https://arxiv.org/html/2403.13835v1) | 2024-03-22 | 用参考输出等效的风险界约束批任务模型组合；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [depyf：生成码兼容性对照](https://arxiv.org/html/2403.13839v1) | 2024-03-22 | 相同语法/编译生成码用例比较工具是否适用，非工具首发；1 + 1 + 2 = 4 | 已关闭 | 仅报告 |
| [Multi-Modal Hallucination Control](https://arxiv.org/html/2403.14003v1) | 2024-03-22 | 基于带图与去图分支的预测差调整解码；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Unsupervised Dimensionality Reduction for Sentence Embeddings](https://arxiv.org/html/2403.14001v1) | 2024-03-22 | 由同一 embedding 的下游对照重估存储与维数取舍；1 + 1 + 2 = 4 | 已关闭 | 仅报告 |
| [Accelerating ViT Inference on FPGA](https://arxiv.org/html/2403.14047v1) | 2024-03-22 | 权重与 token 双稀疏使负载均衡和重排成为性能前提；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CHARM](https://arxiv.org/html/2403.14112v1) | 2024-03-22 | 同知识题配对测记忆和规则应用；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [AI and Memory Wall](https://arxiv.org/html/2403.14123v1) | 2024-03-22 | 不同权重复用的编码/生成案例反证以 FLOPs 推导延迟；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖 — INFER-DECODE [Ch44](../../../../books/part-05-inference-system/44-decode.md) |
| [Policy Mirror Descent with Lookahead](https://arxiv.org/html/2403.14156v1) | 2024-03-22 | 把 actor 的多步目标与可付的 lookahead 估计分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Consistency Alignment](https://arxiv.org/html/2403.14221v1) | 2024-03-22 | 同意图改写后对一致性与正确性分别给信号；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [A Unified Framework for Model Editing](https://arxiv.org/html/2403.14236v1) | 2024-03-22 | 区分层内软/硬目标及跨层更新分配；2 + 2 + 2 = 6 | 深入完成 | 整合 — WORLDVIEW-REPRESENTATION [Ch05](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#参数知识更新必须同时验收获得保留与泛化) |
| [RLRF](https://arxiv.org/html/2403.14238v1) | 2024-03-22 | 反馈特意作用于探索分支，再分开排序与学偏好；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Is Reference Necessary?](https://arxiv.org/html/2403.14275v1) | 2024-03-22 | 参考与无参考评价的适用性依质量区间和错误类型而变；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [WikiFactDiff](https://arxiv.org/pdf/2403.14364v1) | 2024-03-22 | 两个时间快照定义事实更新，用邻域探测非目标变化；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖 — PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#模型编辑必须同时测-target-effect-与-control-survival) |
| [SyncTweedies](https://arxiv.org/html/2403.14370v1) | 2024-03-22 | 跨投影共享的是去噪后的估计，不一定是下一步状态；2 + 2 + 3 = 7 | 深入完成 | 整合 — MULTIMODAL-GENERATIVE-PARADIGMS [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [FIT-RAG](https://arxiv.org/html/2403.14374v1) | 2024-03-22 | 把事实支持与 generator 偏好的文档选择标签拆开；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Conversational Persuasiveness RCT](https://arxiv.org/html/2403.14380v1#S3) | 2024-03-22 | 随机对照界定短时自报结果而非替代能力门控；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Pensieve](https://arxiv.org/html/2403.14401v1) | 2024-03-22 | 相似视觉参照用作解码对照而非答案证据；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Adaptive-RAG](https://arxiv.org/html/2403.14403v1) | 2024-03-22 | 学零、一次或迭代检索的策略选择，标签依当前 reader；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DP-RDM](https://arxiv.org/html/2403.14421v1#S3.SS4) | 2024-03-22 | 在私有检索与公开生成间划差分隐私边界；2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [Detoxifying Large Language Models via Knowledge Editing](https://arxiv.org/html/2403.14472v1#S4) | 2024-03-22 | 安全编辑成绩、跨场景泛化与正常能力分别评价；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖 — PLATFORM-SECURITY [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Cobra](https://arxiv.org/html/2403.14520v1) | 2024-03-22 | Mamba 接收投影图像 token，视觉编码与序列层成本分离；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [EDT](https://arxiv.org/html/2403.14541v1) | 2024-03-22 | 单次前向的 token 分布熵控制温度；1 + 1 + 2 = 4 | 已关闭 | 仅报告 |
| [LexiContrastive Grounding](https://arxiv.org/html/2403.14551v1) | 2024-03-22 | 词级视觉对比支持某些词义，不同词类收益不同；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [B-LoRA](https://arxiv.org/html/2403.14572v1) | 2024-03-22 | 单图更新限制在两个可独立组装的 block；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [ActRe / A3T](https://arxiv.org/html/2403.14589v1) | 2024-03-22 | 对已选动作补解释，成功与失败轨迹同任务对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [ReNoise](https://arxiv.org/html/2403.14602v1) | 2024-03-22 | 相同 UNet 调用预算下改分配反演外步及内迭代；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [DreamReward](https://arxiv.org/html/2403.14613v1) | 2024-03-22 | 让多视图偏好包含质量、条件与跨视角一致性；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Language Repository for Long Video Understanding](https://arxiv.org/html/2403.14622v1) | 2024-03-22 | 以多尺度有序文本替代更密的原 caption，压缩前后分账；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Simplified Diffusion Schrödinger Bridge](https://arxiv.org/html/2403.14623v1) | 2024-03-22 | 按参考过程匹配首轮训练而非从头训练 bridge；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [MathVerse](https://arxiv.org/html/2403.14624v1) | 2024-03-22 | 同一题目的文字与图示信息干预揭露语言捷径；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖 — PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#model-self-report-不能拥有输入来源真值) |
| [Evaluating, Understanding, and Improving Constrained Text Generation v2](https://arxiv.org/html/2310.16343v2) | 2024-03-22 | 重要修订扩展 model suite、约束一致性评价及解码干预；不重复评分（v1 2023-10） | 深入完成 | 已有覆盖 — INFER-DECODE [Ch44](../../../../books/part-05-inference-system/44-decode.md) |

## 4. 证据与知识整合

以下均为所链精确版本的作者分析或实验，未执行推理、训练或重跑原实现。未给的硬件、precision、batch、concurrency、线上 SLO 与完整输入输出长度记为 **Not Disclosed**，不以不同表或后版本补齐。不适用：纯理论和评估协议没有可归因的生产运行配置或线上 SLO。

### [SMART](https://arxiv.org/html/2403.13835v1)

§2–6：用 Clopper–Pearson 区间决定是否还需 profile，再权衡参考输出一致率与调用费（含参考调用费），为批任务分配模型。参考 GPT-4-0613 标签是协议，不是真值；同一固定样本区间的覆盖率不能直接推广到反复观察并选择停点、模型相关输出或分布漂移。§7.1–2/Fig.4/T3 只从 IMDB、SMS-Spam、AGNews 各取 100 个实例真实调 API，再用估计一致率模拟全量，重复 10 次而非 10 次真实线上运行；靠近门槛的 profile 可拖长，个别模拟未过目标。仅报告这条批任务分账，不采用 25.6× 或上线保证。

### [depyf：生成码兼容性对照](https://arxiv.org/html/2403.13839v1)

[工具与生成码调试接口已在 2023-10-23 公开](https://dev-discuss.pytorch.org/t/torch-compile-can-be-debugged-now/1595)。本窗只记论文 §4/Table 1、App.B–C 给出的固定检查集：Python 3.8–3.11 各测 85 个语法用例，另在 140 个 TorchBench/Transformers/TIMM 模型用例上，报告 depyf 通过 140/140、pycdc 通过 27/140。它给所测生成码能否用普通 decompiler 替代以具体反证，不代表 Python 或 PyTorch 新版本的完整覆盖、编译语义等价或速度。关闭长期采用。

### [Multi-Modal Hallucination Control](https://arxiv.org/html/2403.14003v1)

§3–5/T1–4：同生成前缀分别跑带图和无图条件，用两份预测差补偿作者在长生成观察到的视觉依赖下降；DPO 用改后候选另训，不能混入纯解码收益。LLaVA-7B/13B 在 COCO 的物体提及与 POPE 的简答指标不同，过大补偿会增加幻觉或损流畅度；分数差不是图像真值，也不是内部因果说明，双条件前向与选参需计。仅报告受测 caption/VQA 干预。

### [Unsupervised Dimensionality Reduction for Sentence Embeddings](https://arxiv.org/html/2403.14001v1)

官方公告 New，本窗身份 2403.14001。§4/T1 单次 all-mpnet-base-v2 768→300 的 STS-B 与其它任务的局部结果，区分 inductive 迁移和 transductive 拟合；PCA 便宜并非在任意语义召回下无损，且没有一体化向量库/reader 证据。保留局部压缩反证，关闭长期采用。

### [Accelerating ViT Inference on FPGA](https://arxiv.org/html/2403.14047v1)

§IV–V、VI–VII/Tables IV–VII：对 DeiT-Small 同时裁块状权重与逐层数据依赖的 token，保留 token 顺序、按列块和有效 head 调整工作分配；不能以稀疏比例预估 PE 占用。Xilinx Alveo U250 上强裁配置比原模型掉约 12%，作者训练预算限 30 epochs；与不同硬件/工作点的加速不能等同质量配对的 LLM engine 净速。保留联合约束，实例外推不入 Books。

### [CHARM](https://arxiv.org/html/2403.14112v1)

§3、§5.3–5.4/T1/T6：同实体的事实题用于条件化相应推理题；重新评价已答对事实的人口后，部分模型仍不会运用同一常识。选择题格式、预先筛留答对样本和不同覆盖不能给逐模型无偏因果分解，比较应同时报两组人口和误差。仅报告 1,800 道推理题/759 道记忆题这个协议中的结果。

### [AI and Memory Wall](https://arxiv.org/html/2403.14123v1)

同作者在 [2021 年稿](https://medium.com/riselab/ai-and-memory-wall-2cb4265cb0b8)已讨论容量压力、内存和互联；[2023 年 11 月更新](https://www.linkedin.com/posts/a-gholami_ai-and-memory-wall-activity-7134672274955112448-6cnT)已公布相同的 FLOPs／DRAM／互联增长斜率，不作为本窗新增。仅采精确 v1 §II/Fig.3 新可核的 BERT-Base/BERT-Large 与 GPT-2 在 Intel Gold 6242 CPU、batch 1、不同长度（字节估算假设权重和激活按 8-bit 存储）的比较：自回归的反复读权重可使 FLOPs 更少却更慢。不把旧趋势、CPU 工作点或 8-bit 假设转成当前 GPU、量化 kernel 或多批服务的结论。Ch44 已分 low-batch weight bandwidth、并发权重复用和 decode 的 KV 流量，不为这项历史对照重复改书。

### [Policy Mirror Descent with Lookahead](https://arxiv.org/html/2403.14156v1)

§3–5：折扣无限时域 MDP 下，精确 h-step greedy 目标的收缩随 h 加深；误差界以能实际估计的 lookahead 为前提，样本界使用 generative model（函数近似另有假设），不是免费用 PPO rollout 换 `γ^h` 或普适后训练收敛。仅保理论条件作报告参照。

### [Consistency Alignment](https://arxiv.org/html/2403.14221v1)

§3–5/T4、§7：先改写指令做 SFT，再利用第一阶段模型区分同意图响应的类型与正确性，作离线偏好训练。Vicuna 对照把原 SFT、改写和策略分别列出；一致率、ROUGE 和人工评价的评价权限不同，改写可能不守意图、self-reward 可能稳定放大一致的错误。属于有限训练配方，不用一致性代替独立准确。

### [A Unified Framework for Model Editing](https://arxiv.org/html/2403.14236v1)

§3–4/Table 1/Fig.4–6 和 App.A：ROME 与 MEMIT 可按同一 preservation/memorization 问题区分等式约束与软最小二乘；EMMET 的 batch 解仍依赖选到的键和相应矩阵条件。相同层、相同对照配置的 CounterFact 实验中，受测 GPT2-XL、GPT-J、Llama-2-7B 的硬约束在约 256 后退，且复用 MEMIT 跨层分摊在一些模型退而另一些益。局部目标残差不是开放查询的真值；模板、键/目标冲突、预计算与完整回归皆需计。已落入 Ch05「参数知识更新必须同时验收获得、保留与泛化」，连接参数更新与外部可追溯知识路径。

### [RLRF](https://arxiv.org/html/2403.14238v1)

§3/Table 1/§4.3–4.6：反馈模型提出逐项问题，反思后候选和原候选经比较进入 DPO；不把反馈模型意见当 gold 或在线 reward。Just-Eval 同教师系 judge 和 headline 指标可能受风格/长度影响，事实与 GSM8K 上区分正确样本的能力各异；Fig.4 固定另两阶段数量逐个扫，并非配对端到端预算。额外生成、评分、偏好训练及输出变长需全计。仅报告资源分配线索。

### [Is Reference Necessary?](https://arxiv.org/html/2403.14275v1)

§2–4/Tables 1–3：同任务比较 human rank 的相关性、人工扰动的灵敏度与高低质区分，不是同一统计量。摘要、data-to-text、对话的胜出指标不是同一个，且任务、候选质量和表面扰动不代表真实错误分布；仅保挑选 judge 前按任务和误差类校验的有限结论。

### [WikiFactDiff](https://arxiv.org/pdf/2403.14364v1)

§3–5/Tables 2,5–7/Fig.2：以两个 Wikidata 快照构造添加、替换和删除，并用随机事实和近邻事实分别验 bleedover；PROMPT 是推理改输入，不等于持续写权重。同样总分会掩盖邻近/热门对象的波动；cloze 与快照规则不等完备现实知识，也不证明所有语义相邻关系。Ch66 已要求目标效果和非目标维持分别验收，记录对照邻域而非复写数据集。

### [SyncTweedies](https://arxiv.org/html/2403.14370v1)

§3.2、3.4/Tables 1–2、§5–6：各实例保留当前 noisy state，只将各自 Tweedie 干净估计通过投影/近似反投影到同一坐标聚合，再投回以计算该实例的 posterior update。可逆 1:1 的 DeepFloyd 歧义图玩具实验五种状态同步相近；离散旋转回投有损，聚合 epsilon 更脆弱；多对一的三平面渲染会使 canonical-state 分支方差下降并变糊，独立 noisy state 的 clean 聚合在所测投影下较稳。§5 的纹理和多视图只是测例，映射不足时跨视图会传错，不能外推任意投影、几何真值或免费同步。已写入 Ch24 canonical 生成流前，接共同坐标、状态表示与各实例更新的取舍。

### [FIT-RAG](https://arxiv.org/html/2403.14374v1)

§4–5/Tables 1–2：用答案相关事实信号与黑盒 LM 偏好两个标签拟合文档打分，再作不取文档判断与子文档删减；候选只在 retrieval/reader 眼前可见，答案词命中不等证据充分。TriviaQA/NQ/PopQA 受测结果同时引入几个部件，tokens 比较不含完整建库、排序与 judge 成本，不把节省归给任一 module，也不推为线上折扣。

### [Conversational Persuasiveness RCT](https://arxiv.org/html/2403.14380v1#S3)

§3–5：只保评价边界。预注册、随机分组与人类对照比单次案例能更好区分条件对短时自报变化的影响；并非各模型条件相对人类皆显著，也未验证持续性、实际行为或高风险环境。风险审核应另外控制资料权限、抽样与人群外推，不能拿短测作安全门通过。本日不采用画像、对话策略、实施例或扩大影响的流程。

### [Pensieve](https://arxiv.org/html/2403.14401v1)

§3–6/T1–4：取相似图和扰动图与目标图同文本前缀比较 token 分数，参照所述内容不成为目标图事实。COCO/FaithScore 与开放/闭合式 VQA 结果不同；近邻若真含目标或与其完全无关都会改变信号，且基准域参照规模影响收益。每 token 附加随近邻数增长的前向和 cache 成本，在质量不合时保原解码。仅报告。

### [Adaptive-RAG](https://arxiv.org/html/2403.14403v1)

§3.2/§4–5/T1–4/Fig.3：标签优先选成本更小的已答对策略，三条路径皆错时才借数据集单/多跳先验。混合 QA 上共用 BM25，单/多跳语料准备不同，Self-RAG 的基座也不同；三标签混淆与平均时间不替独立路由风险，复杂问题仍有漏路由。分类器、检索、迭代、选参与离线造标签均计费。已有通用多轮预算框架不需复制有数据集偏差的三档配方。

### [DP-RDM](https://arxiv.org/html/2403.14421v1#S3.SS4)

§3.2、3.4/定理、§4.1–4.4：在固定公开训练的 generator 只通过私有聚合条件消费数据时，对有界检索聚合施加随机保护，再由后处理与 RDP 组合连接单查询、重复调用的账本。替换/leave-one-out 邻接是记录级假设，私有 embedding 单独暴露、额外私有通路或把每个 session 当独立隐私预算都超出界；图像质量和声明的预算分列，不从有限图集推一般 DP 部署与安全签字。仅报告此受限架构实例，未采用任何隐私攻击内容。

### [Detoxifying Large Language Models via Knowledge Editing](https://arxiv.org/html/2403.14472v1#S4)

仅核对 §2.3、§4/Tables 1–3 的防御评价。局部编辑后，对留出查询/类别迁移、一般任务、流畅度应单独验收；作者在 Llama 2 7B 与 Mistral 7B 的较好安全 proxy 并不保证一般知识任务不退，文中也有退化项。干预后的激活变化不是永久机制证明。Ch72 安全评价独立于具体缓解机制和放行授权；不收复现、提示模板、攻防样例或操作步骤。

### [Cobra](https://arxiv.org/html/2403.14520v1)

§3–5/Tables 1–3：DINOv2 与 SigLIP 特征投影成视觉 token 与文本顺序拼接，由 Mamba 线性序列 backbone 读，双 ViT 编码并未变为线性。Table 3 单 A100 PCIe 80GB 上的约 3B 模型对照同时改变视觉主干、语言预训练和推理路径，不能由 tokens/s 隔离 SSM 因果；TextVQA 有负侧。只保可选设计和端到端配对要求。

### [EDT](https://arxiv.org/html/2403.14541v1)

官方日公告 New，本窗身份 2403.14541。§3.3/Tables 1–4 是单模型熵到温度的受限规则，指标权衡多样和质量且需按任务选参数，不是置信校准或普遍调温保证；局部变化保留，关闭进一步采用。

### [LexiContrastive Grounding](https://arxiv.org/html/2403.14551v1)

§3–5/Figs.1–3：视觉只作用于词级互相对照的训练监督，不给语言下一个 token 新画面输入；具体词较抽象词受静态图像帮助，动词与文本模型差距弱。语料规模、图文分布和词汇相似度限制能说的收益，生成 caption 非目标。限小模型和对应词类，只作报告证据。

### [B-LoRA](https://arxiv.org/html/2403.14572v1)

§4–5/Fig.4–6/Table 1：SDXL block 干预以颜色作风格代理，在两个 block 上同时适配再分别装配是受测控制面；并不是从单图可唯一解出内容与风格。DINO proxy、图像配对数和跨架构泛化有限，LoRA 训练及组合需分别回归。仅报告。

### [ActRe / A3T](https://arxiv.org/html/2403.14589v1)

§2–4/Tables 1–4：行动改变后写事后解释以得到训练轨迹，不能据文本重建内部因果。保留同任务真实的模拟器回报正负轨迹，并须找得到成功对照；环境奖励定义与采集支持是前提。ALFWorld 134 unseen 场景的单次和四轮累计不是同口径，WebShop 到后续轮的增益非每个指标单调；QLoRA、采集和多轮预算都计，不授现实行动资格。

### [ReNoise](https://arxiv.org/html/2403.14602v1)

§3–5/Tables 1–3：在反演步内把固定点近似向去噪逆轨迹推近，末端估计可平均；反演更准又会损可编辑性，作者以噪声正则换折中。反演/去噪共 100 UNet calls 的对照隔离调用分配但不等墙钟、同采样器或任意收敛。保留 SDXL Turbo 等受测工作点，不作为无损或通用 speedup。

### [DreamReward](https://arxiv.org/html/2403.14613v1)

§4–6/Tables 1–2：多视图偏好 scorer 不只检查单帧对文本；用于修正 SDS 的目标，解开偏好代理和几何合规。然而训练 scorer 自评不是独立验证，另外的人类量表、有限 110 prompts 和比较的 3D 生成路径不能隔离成本/优化预算或认证真实几何。仅报告多视图偏好的条件实例。

### [Language Repository for Long Video Understanding](https://arxiv.org/html/2403.14622v1)

§3–5/T1–4 与消融：先写 caption 的冗余分组、改写与时间元数据，再接更大时间块的重组读口。Mistral-7B 的长视频问答中，提高原始 caption 的采样密度不保证更准；结构化压缩可减冗余却删掉低频细节，预测摘要不是像素证据或无代价实时记忆。计 caption、分组、LLM 读写和真实时间覆盖。

### [Simplified Diffusion Schrödinger Bridge](https://arxiv.org/html/2403.14623v1)

§3–5/Eq.14、16、Fig.1：简化相邻状态 regression，并在参考过程与加噪日程一致时复用现成 SGM 当首轮 backward 初始化。端点分析含每轮达到收敛条件，不能转作有限神经优化必然单调；reparameterization 是另一组近似，后续正反轮与路径抽样未消失。只保省首轮的条件选择，不给普遍预测或性能倍率。

### [MathVerse](https://arxiv.org/html/2403.14624v1)

§2.1–2.3、§3.1–3.3/Tables 1–3、App.E：2,612 原题×6 版不是 15,672 个独立样本；testmini 788 题，条件删改与视觉标注随版本变，Text Only 不进总体 All。最终答对、GPT-4(V) 评步骤、题型和读图错误应分账；拿掉文字也会改变信息量和读入难度，人类/模型猜中、数据重合和 judge 偏差均不授真实内部依赖。Ch66 已把 cue 干预与模型自报权限分开，并以可追溯的输入来源作诊断入口。

### [Evaluating, Understanding, and Improving Constrained Text Generation v2](https://arxiv.org/html/2310.16343v2)

§2–5/Tables 2–4：修订把词汇、结构顺序、计数和关系分开比较，加入开源 LLaMA-2、Mistral 等的多 seed 评价与 re-anchoring 干预；不能把 closed-model 单次和开源方差混统计。Coverage、遵从 accuracy、PPL 和自然语言适切性不是同一目标。仅采用对 attention 干预不能证明严格满足约束的实测反证；Ch44 已明确可校验语法约束和概率/模型偏好的边界。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- Parcae（2403.14097）已核本日 arXiv 告示，但 [2024-02-29 的 Catalyst 同家族目录捕获](https://web.archive.org/web/20240229161743id_/https://catalyst.cs.cmu.edu/publications.html) 已列 2023 年 12 月、同作者标题和作者 PDF 链。该 PDF 现为 404，历史查询未恢复正文；目录捕获证明早期列载，但不是早稿可读性或内容同一性的直接证明。隔离不当本窗候选、Books、覆盖或性能结论。若取回关联作者同稿或具公开日期的同核心早稿，只定点重开日期与依赖该结果的判定。
- C-TPT（2403.14119）已有具名早期 OpenReview 条目及 3 月 5 日仓库占位，不知该正文何时公开。精确入口 challenge，CDX 未恢复可接受捕获；用携带 `readers`/公开时间及正文链接的官方历史记录或具时戳的公开原稿定点解除。不代填日期、候选、Books 或零命中。
- Moonshot、Z.ai、Seed、百度 ERNIE、MiniMax 当日历史目录未闭合。可接受目标日期的官方列表/回放、具日期的原始研究稿、或 Seed 2024 档返回缺失的条目与稳定分页；重开 §2 对应行及新证据，缺页不作无遗漏声明。未恢复暂停来源。
- 腾讯混元保持授权暂停，本窗不声明覆盖；仅在用户解除暂停后重开该来源，不改变已处理候选日期。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）
结论：通过

复核全部 31 项准入、证据及处置，并核原榜 30 个 New 及 1 个 Replacement。两项旧家族只收新增验证：depyf 不重报 2023 工具发布，Memory Wall 经补核作者 2021 与 2023 材料，不重收趋势和核心主张。分层检查 FiD、CMD 早稿去重，Parcae/C-TPT 外部归属，综述、场景应用和普通修订样本；未将抽检写成全榜无遗漏。5～6 分限定标准审阅，EMMET 只因 Ch05 明确缺口加深层内／跨层差异；安全与隐私保防护和评价边界。SyncTweedies 和 EMMET 的实际落盘由未改 Books 的本日作者依精确 v1 和前后文复核。V3、已改引用和空白检查通过，§5 仅按具体原件恢复。
