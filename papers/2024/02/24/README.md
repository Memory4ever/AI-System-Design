# Daily Research — 2024-02-24

**规范：** V3
**窗口：** 2024-02-23 ～ 2024-02-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T13:35:22+08:00

## 1. 结论

北京 02-23 的 36 个候选家族通过独立复核：20 项深入、16 项标准，十项修订不重计首发。Books 中 14 项已有覆盖、22 项仅留报告，未修改书稿。共享前缀驻留与 Decode 合读是两笔账，MoE 权重驻留与逐 token 执行亦须分别验收；长窗适配后的短窗平均进步可以伴随单项反退。§5 的历史来源缺口不计入正面覆盖。

## 2. 来源覆盖

见[当日发现](../_sources/daily-20240224/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 02-23 12:02:03Z Research 原样回放、官方 News RSS 1,441 项逐条对窗；Weak-to-Strong 当日活动关联已发布论文 | 已检查 | 限可见研究索引、RSS 与具名活动；未把视频问答当独立研究 |
| SRC-ANTHROPIC | 02-14/02-29 News 与 02-10/03-02 Research 原样回放；后侧研究最新仍为 01-14 | 已检查 | 限上述实际目录，不代表未收录渠道 |
| SRC-GOOGLE-AI | DeepMind p6、Google Research 02 月博客及 02-27 Publications 原档；其首屏 15 项、年标签 65；OmniPred 同 arXiv，AlphaTensor Quantum 主题排除，Genie 日期隔离 | 受阻 | 已恢复普通论文库近邻而无逐日字段；不视为 65 项均已核，也不把目录标签当独立首发 |
| SRC-META-AI | Engineering 02 月档、02-23 Research 六精选和 02-22 UTC Blog 首屏原档；水印 v1、DOI 与官方 02-26 New #60 | 受阻 | arXiv 公告在窗外；精选不是 FAIR 完整同期目录，未恢复当窗独立稿 |
| SRC-QWEN | Blog p8 可见日期跨当窗，Qwen-VL 主线精确窗零行 | 已检查 | 限所查博客和分支；Qwen1.5 仓路径重定向，不作历史零行 |
| SRC-DEEPSEEK | 02-22 英文/02-25 中文首页、02-29 平台原档；DeepSeek-MoE / DeepSeek-LLM 主线当窗零行 | 受阻 | 两个首页仅产品入口、平台是应用壳；缺同期研究索引，不等机构零发布 |
| SRC-MOONSHOT | Kimi Blog 26 项最早 05-29，官方沿革最早 04-30；Moonlight 后设 | 受阻 | 缺同期官方技术档，不将后设目录当当日零命中 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不扫描 | 受阻 | 仅用户明确恢复重开 |
| SRC-ZAI | Research 末页最早 2025-12；ChatGLM3 两处路径修复已核 patch，04/05 UTC 事件无匹配 | 受阻 | 具名 commit→PR 请求 403，不绕过；缺实际公开合入/推送原件 |
| SRC-BYTEDANCE-SEED | 2024 locale 论文可读 47/52；两语言 Blog 见实际分页终点；唯一当日日标 MegaScale 只链窗外 arXiv | 受阻 | 目录实体缺页，且 MegaScale 未见当窗独立可读稿 |
| SRC-BAIDU-ERNIE | 现技术博客与 PaddlePaddle/ERNIE develop 主线本窗终页零行 | 受阻 | 同期独立技术档未恢复，不外推产品线 |
| SRC-XIAOMI-MIMO | [2025Q1 小米披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)确认 2025-04 引入 MiMo | 不适用 | 来源尚未存在 |
| SRC-MINIMAX | 双语博客实际日期最早 2025-10/2025-01；MiniMax-01 / Agent 目录后设 | 受阻 | 缺同期 abab 技术索引或作者原件 |
| SRC-ARXIV | 02:17:07 UTC 共享原榜，378 New / 40 Cross / 244 Replace；36 家族均经确版证据与 Books 独立复核 | 已检查 | [具名版本与分层排除](../_sources/daily-20240224/INDEPENDENT_SOURCE_EXCLUSIONS.md)不等宽榜全文覆盖 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [RSD](https://arxiv.org/html/2402.14160v1) | 2024-02-23 | 无放回草稿树与目标验证 token 预算共同决定收益；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)，实际提议顺序与验证绑定 |
| [T-Stitch](https://arxiv.org/html/2402.14167v1) | 2024-02-23 | 将同一扩散路径前后段分配给体量不同的模型；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，按轨迹阶段换去噪器并验整链成本 |
| [Tug-of-War](https://arxiv.org/html/2402.14409v1) | 2024-02-23 | 区分证据与参数记忆冲突维度及缓解效果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只取防御性聚合反侧，不以受控读数签安全或部署 |
| [My Answer is C](https://arxiv.org/html/2402.14499v1) | 2024-02-23 | 首 token 概率并非自由文本答案，对多选指标存在协议性偏差；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，评分读口、文本抽取和实际行为分开验 |
| [OmniPred](https://arxiv.org/html/2402.14547v1) | 2024-02-23 | 异构软件调参实验转成统一回归表示，并评估跨任务迁移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线任务迁移受元数据和适配预算约束，不改长期优化或线上策略 |
| [Linear Transformers v1](https://arxiv.org/html/2402.14180v1) | 2024-02-23 | 受限线性注意力保持隐式线性读出，分辨预条件与噪声条件下的更新；3 + 2 + 2 = 7 | 深入完成 | 仅报告：只支持论文回归模型类，不改一般 softmax 的机制说明 |
| [COPR v1](https://arxiv.org/html/2402.14228v1) | 2024-02-23 | 在同一候选回答集合内并行验新任务学习与历史偏好回放；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限候选和固定回放切片，不外推全生成分布的旧偏好保持 |
| [VLM Conformal Benchmark v1](https://arxiv.org/html/2402.14418v1) | 2024-02-23 | 用同人口反例拆开集合覆盖、大小与点准确率；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [独立校准、覆盖与集合大小](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L3976) |
| [ClusterClip v1](https://arxiv.org/html/2402.14526v1) | 2024-02-23 | 簇间曝光与逐样本重复上限分管，同 token 对照仍有任务反退；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [簇配额、重抽与重复曝光](../../../../books/part-04-training-system/27-data.md#L311)；实际阈值不入书 |
| [RelayAttention v1](https://arxiv.org/html/2402.14808v1) | 2024-02-23 | 相容请求合并读取共享系统 KV，私有片段按每请求 LSE 汇合；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-PAGED-ATTENTION` [Ch47 批内共读、每 query 部分量与回退](../../../../books/part-05-inference-system/47-pagedattention.md#L231) |
| [AgentScope v1](https://arxiv.org/html/2402.14034v1) | 2024-02-23 | actor 的结果占位符在实际数据依赖处才等待；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-MULTI-AGENT` [等待、返回与实际消费分责](../../../../books/part-07-agent/82-multi-agent.md#L491)；本版实现示例仅报告 |
| [REINFORCE for RLHF v1](https://arxiv.org/html/2402.14740v1) | 2024-02-23 | 整段策略梯度的同题留一估计与 PPO 的 value/clipping 取舍；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [完整响应、LOO 与采样成本](../../../../books/part-04-training-system/33-grpo.md#L1211)，工程取舍见 L1469 |
| [Snap Video v1](https://arxiv.org/html/2402.14797v1) | 2024-02-23 | 帧间相关的噪声标度和压缩时空读写是两个可分验设计；3 + 2 + 2 = 7 | 深入完成 | 仅报告：受限单阶段质量与费用反侧；未支持两阶段通用替代 |
| [MoE Expert Sparsity v1](https://arxiv.org/html/2402.14800v1) | 2024-02-23 | 永久移除常驻专家与逐 token 少算专家需要不同验收；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [分验裁剪产物、目标执行与质量](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L226)；本台架两轴只留报告 |
| [SICRN v1](https://arxiv.org/html/2402.14225v1) | 2024-02-23 | 常分辨率频域处理、二维状态空间与时间建模有不同代价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：语音增强的一组质量、算量与 look-ahead 对照 |
| [PeriodGrad v1](https://arxiv.org/html/2402.14692v1) | 2024-02-23 | 声码器的听感与实际遵守输入条件存在反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只取普通声码器聚合，不转身份、实时或通用控制判断 |
| [BaM v1](https://arxiv.org/html/2402.14758v1) | 2024-02-23 | 以 score divergence 匹配生成模型后验近似，把梯度费分给批内并行；2 + 2 + 3 = 7 | 深入完成 | 仅报告：高斯假设下的 VI 和固定生成网络实验，不改扩散训练论证 |
| [PriDe v4](https://arxiv.org/html/2309.03882v4) | 2024-02-23 | 重要修订：大模型 5-shot 新反例；不重复评分 | 深入完成 | 仅报告：标称预算下分项退化，不移植为在线去偏配方 |
| [ReConcile v2](https://arxiv.org/html/2309.13007v2) | 2024-02-23 | 重要修订：新增专长模型的 MATH/ANLI 等对照；不重复评分 | 深入完成 | 仅报告：模型身份和调用预算不同，不能单归因编排 |
| [Reverse Chain v3](https://arxiv.org/html/2310.04474v3) | 2024-02-23 | 重要修订：扩大参数依赖测试人口，新增判定校核；不重复评分 | 深入完成 | 仅报告：参数规划与真实执行及授权验收不同 |
| [FLATTEN v2](https://arxiv.org/html/2310.05922v2) | 2024-02-23 | 重要修订：增加 flow 扰动、估计器及阶段费用对照；不重复评分 | 深入完成 | 仅报告：光流敏感性及阶段时钟不证明完整编辑净速 |
| [DoIT v2](https://arxiv.org/html/2310.19651v2) | 2024-02-23 | 重要修订：新增数据/模型规模敏感性的代理及离群反例；不重复评分 | 深入完成 | 仅报告：小样本代理的经验相关不是普遍扩展定律 |
| [Monkey v3](https://arxiv.org/html/2311.06607v3) | 2024-02-23 | 重要修订：分块/adapter 台架补 throughput/FLOPs 与全局特征消融；不重复评分 | 深入完成 | 仅报告：固定配置的表征与费用，不授服务延迟 |
| [GistScore v2](https://arxiv.org/html/2311.09606v2) | 2024-02-23 | 重要修订：从单示例排序扩至集合覆盖；不重复评分 | 深入完成 | 已有覆盖：`AGENT-CONTEXT` [逐项排序与集合覆盖](../../../../books/part-07-agent/75-context.md#L166)，特定任务数值仅报告 |
| [SparQ Attention v2](https://arxiv.org/html/2312.04985v2) | 2024-02-23 | 重要修订：补双 K 布局及融合算子的实测与额外驻留；不重复评分 | 深入完成 | 仅报告：受限 shape 的核级对照，不改通用驻留与搬运验收 |
| [MuGI v2](https://arxiv.org/html/2401.06311v2) | 2024-02-23 | 重要修订：生成器提高初检不必提高重排；母事件已有评分，不重复评分 | 深入完成 | 仅报告：单个稀疏/稠密链的分段控制 |
| [E²-LLM v3](https://arxiv.org/html/2401.06951v3) | 2024-02-23 | 重要修订：短上下文任务的新增反侧与对照移除；沿用母事件既有评分，不重复评分 | 深入完成 | 仅报告：短任务能力分项反侧，200K 方法未披露不采用 |
| [Multi-Reward Weighting v1](https://arxiv.org/html/2402.14146v1) | 2024-02-23 | 动态调节多判别器奖励在策略更新中的相对影响，并把联合命中和文本质量分验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通风格代理对照，不移植为通用多目标校准或冲突消解 |
| [OpenTab v1](https://arxiv.org/html/2402.14361v1) | 2024-02-23 | 固定表候选后单独验结构化证据交付与 reader，不能把收益算成检索提升；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 检索粒度与证据交付分验](../../../../books/part-07-agent/76-rag.md#L118)，本版表格算例仅报告 |
| [VPDD v1](https://arxiv.org/html/2402.14407v1) | 2024-02-23 | 将无动作视频的未来观测预训练与少量有动作标注的策略适配分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 分开验视频表征与动作反馈](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#L84)，仿真读数不入书 |
| [Q-Probe v1](https://arxiv.org/html/2402.14688v1) | 2024-02-23 | 冻结生成器、用轻量评分重加权候选，有限采样与理想倾斜分布分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20 有限候选分布及费用](../../../../books/part-02-model/20-sampling.md#L679)，不并入特定探针训练配置 |
| [How Transformers Learn Causal Structure v1](https://arxiv.org/html/2402.14735v1) | 2024-02-23 | 给出合成单父图下早期梯度识别父边及第二层估计转移的条件；3 + 2 + 2 = 7 | 深入完成 | 仅报告：不将受限定理并入 Ch14 的通用注意力机制解释 |
| [OOD Reward Model v1](https://arxiv.org/html/2402.14760v1) | 2024-02-23 | 跨域训练奖励模型与持该奖励在目标域优化新策略是两条路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：代理与适配预算不足以确立一般跨域可靠性 |
| [MT-Bench-101 v1](https://arxiv.org/html/2402.14762v1) | 2024-02-23 | 区分给定金标历史的逐轮能力、最差轮会话分及自生成历史滚动；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定金标历史和最低轮协议，不当通用多轮度量 |
| [CriticBench v1](https://arxiv.org/html/2402.14809v1) | 2024-02-23 | 分验生成、批评和改正，跨模型批评排序不等于最终修复收益；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80 judge 与最终修复净值分验](../../../../books/part-07-agent/80-reflection.md#L158)，本版聚合对照仅报告 |
| [Entity Tracking v1](https://arxiv.org/html/2402.14811v1) | 2024-02-23 | 同基座回路复用与同输入跨模型干预分验，并保留原回路漏掉的能力；2 + 2 + 2 = 6 | 标准完成 | 仅报告：窄合成任务和少数同基座微调不支持广义机制不变 |

## 4. 证据与知识整合

### [RSD](https://arxiv.org/html/2402.14160v1)

N52。§3.1–3.2 / App. A 把无放回提议与递归拒绝分开：每一轮用依赖先前抽样的实际 proposal，拒绝后更新归一化正部残差；不能事后对有放回草稿去重，仍按原边际校验。RSD-C 固定各层分支，RSD-S 按 beamwidth 扩展；树掩码保祖先条件，证明的是所述核的目标分布，不是实现逐 token 重放。§5.1 的最大草稿长度 2–5 与 §5.2 每轮目标模型处理 6/10/14/21/30 个草稿 token 不平账；后者还在备选树形中择优。Llama 2-70B/XSum 在 6/10/14 档，普通 SD 的 block efficiency 胜过 RSD-C。App. C 的 block efficiency、内存受限理想倍数、A100 实测 token/s 分记，不能声称等目标 token 即等墙钟或线上 SLO。Ch48 已写树的抽样顺序、实际 proposal、接受与残余共享合同，本篇保留对照，不重复加书。

### [T-Stitch](https://arxiv.org/html/2402.14167v1)

N54。§3.2 在同一噪声日程交接 latent，早小晚大是兼容预训练去噪器的一种选择，不是无偏验证。App. A.13 / Table 7 的 DiT-S/XL、DDIM 100、CFG 1.5、FID-5K、单 RTX 3090 batch 8：先小后大 FID 10.06、9.9 s，先大后小 27.61、10.0 s；仅限该组。A.14 / Table 8 的另一个驻留计量对比为纯 DiT-XL 3166 MB/16.5 s 与拼接 3296 MB/9.4 s，不能和 Table 7 合成一档。A.18 / Table 10 两步 LCM、中间半数小模型从 FID 21.98 变 23.96，说明少步分支也有质量代价。切换权重、CFG 与潜变量契约、驻留或搬运须另验；不把半数步当半时延。Ch24 已明确不同去噪器在阶段边界接续、各自权重与放置成本，本文是免另训切换的局部对照，不改已有取舍。

### [Tug-of-War](https://arxiv.org/html/2402.14409v1)

N183。只审防御性聚合。Tables 3–4 的 LLaMA2-7B 受限对照区分外部证据与参数记忆冲突、外部证据相互冲突；重复出现不能当独立来源支持。Table 4 的一个 TriviaQA-Inco 解码对照，EM 51.38→50.34，同时 recall 56.61→58.07；不能只报最优 recall 或据此校准事实正确率。该缓解依赖 logits、额外上下文/解码付费，原文未建立闭源 API 可用性或生产净成本。仅报告这一反侧，不取不可信内容构造、操作或复现细节。

### [My Answer is C](https://arxiv.org/html/2402.14499v1)

N224。§3–4 / Tables 2–3 对 OpinionQA 用六个指令模型、greedy 自由文本和同题十次打乱。首 token 按候选标签读出（协议单列 refusal），不等完整选项序列的概率。文本映射在 5 个模型采 2070 条人标回复，逐模型 80/20 切分，Table 2 的 99% 是有限抽取器测试准确率，不是任务正确率或第六模型的抽取保证。例示格式下 Llama2-70B-Chat 首 token 把约 85% 读作 C，高指令约束档为 32.1%，不是模型对真答案 C 的置信校准；真实文本分布另验。Table 3 的 Mixtral 低约束熵 0.52/0.68（首 token/文本，低更一致），是相反方向，其余设置也有持平。Ch66 已分直接标签读口、完整文本与抽取失败和人审，不为单一调查人口重写。

### [OmniPred](https://arxiv.org/html/2402.14547v1)

N245。§§3–5 / App. B 的约 200M T5 从头训练，将参数及任务元数据串行化，数值用专用 token 建模；抽样中位数是点预测读出，不替任务适配。软件 AutoML Table 4 保留/匿名化字符串的 mean study error 0.15/0.43，仅说明该训练人口中共享文本线索有用。§5.3 / Fig. 7 在后导出的 1000 个未见研究中，直接预训练模型 0.68、本地适配后 0.21、单任务 LM 0.28、MLP 0.25，个案还有负迁移；不能称无标注即泛化或等总预算。TPU 预训练、本地训练与逐值采样都需计成本，数字离群及离线日志选择限制仍在。只作软件调参证据。DeepMind 目录链同一 arXiv，02-22 标签不证明另一份早期正文或第二次发布。

### [Linear Transformers v1](https://arxiv.org/html/2402.14180v1)

N62。§4 Thm. 4.1 固定论文线性注意力模型，查询输入的读出始终是 `-⟨wˡ,xₜ⟩`；系数可对上下文非线性，不等每层是普通线性回归更新。Lemma 4.3 到 §5 的对角限制才把标签缩放、步幅和类似动量的项分开作解释。App. C Table 1 四层、均匀任务噪声上限 5 的调整损失，GD++/Diag/Full 为 0.344/0.059/0.065；零噪声 GD++ 为 9.91e-5，略低于两种学习参数化。多个训练问题的噪声混合、层数及训练额外成本都影响比较，非任意时刻估计噪声，更非一般 softmax 的统一优化器。Ch14 的 Value 预条件是不同算子，本篇适用范围只留报告。

### [COPR v1](https://arxiv.org/html/2402.14228v1)

N86。§§3.1–3.3 把整个文本策略的归一替换为给定提示下有限回答集合的相对概率；充分采样的等价不能移给实际有限候选。当前任务拟合与旧任务正则分别读，后者用历史样本 replay、初始参考及阈值，非不保留历史的在线更新。Tables 2–4 的 Llama-7B 默认 5% 回放比较，COPR/DPO+ER 的终态平均 AA 0.774/0.758，但 BWT -0.029/-0.024；改变任务顺序、回放比例和标签评审方式都要重新验。重放、成对回答、参考评分和各任务质量评估均计费。Ch34 的按时点重权目标是当前偏好，不冒充旧目标保持；本案未证跨未采回答的保持，候选集内约束只留报告。

### [VLM Conformal Benchmark v1](https://arxiv.org/html/2402.14418v1)

N187。§III.D/V-C 每任务 50% 校准、50% 测试，以 LAC 和 APS 分别构造预测集，名义错误率 0.1；Table I 汇报两种分数结果的均值，不是一个合并分数的覆盖。§VI/App. A 可见 LAC 个别实测切片低于 90%，APS 集往往更保守；边际/可交换假设不能变成每组保证。普通 OODCV 此处是限定数字计数切片，不是未知域校准承诺。UAcc = Acc/SS × √|Y|，量纲不是概率、可超过 100%，也非 Table II ECE。独立校准标注与大集合的使用成本不可忽略；Ch66 已将覆盖、集合大小、点正确和换域校准分开。

### [ClusterClip v1](https://arxiv.org/html/2402.14526v1)

N232。§3 先用语义簇重配普通/尾部曝光，再在样本达到重复上限时不再采入；两者约束不同，embedding 簇不是真实概念频次。§4.3 Mistral-7B/Open-Orca 每臂 20,000 步、5B tokens、4096 packing、默认重复上限 5。§5 Table 1 对 random，OpenBookQA 81.40 vs 79.80，GSM8K 58.68 vs 61.49；同 token 并不消除训练前编码、聚类和采样维护，也不能把整差额都归截重复。Ch27 已有簇配额/动态曝光和单样本复用成本分验，固定阈值和这张任务表不另外写入。

### [RelayAttention v1](https://arxiv.org/html/2402.14808v1)

N371。§§3.2–3.4 将一批相容请求的 query 堆叠读同一系统 K/V；每请求依然只读自己的私有段并各自按 softmax 分母加权汇合。段需不重不漏、合法位置与 mask 保持；理论代数等价不是浮点逐位等同或保证任意 kernel 物理只取一次。作者 vLLM-PS 已做共享驻留和离线预制；Table 4 的 Llama2-13B、A40（§4.1 默认、该行未例外）、1024 系统 token、ShareGPTv3 离线批处理，vLLM/PS/RA 0.66/1.23/1.69 req/s；该行 batch、长度切片和精度未单列，不当交互 SLO，不能把对原版 156% 全归合读。§5 单请求不回本、私有段变长收益收窄，排队、布局、融合与回退都需计费。[Ch47 PAT 段](../../../../books/part-05-inference-system/47-pagedattention.md#L231)已明确少存与跨 query 少加载的差别、每 query partial/LSE 和回退；Ch45 的批内物化是相邻的前置阶段。本篇固定系统前缀的离线台架只留报告，不重复写书。

### [AgentScope v1](https://arxiv.org/html/2402.14034v1)

N6。§6/Fig. 5 给返回值保留结果关联信息，流程可先推进无依赖工作；条件分支要读取值时仍须阻塞，不能把占位符当已收消息或完成。§4 的传输重试、格式恢复和用户定制故障处理是另一层，不授事务、权限或任务成功。§7.3 只证示例能组织分布式应用，无多负载尾延迟或失败成本实测；序列化、通信、等待与重试均需计费。Ch82 已拆等待、结果到达和使用的状态。02-23 是论文公告；PyPI 0.0.1 实际文件在 02-26，不另计，也不宣称本日第一次开源。

### [REINFORCE for RLHF v1](https://arxiv.org/html/2402.14740v1)

N341。§§2.3/3 将整份 completion 视为行动，用同题其他独立响应的 reward 均值作 baseline；去除 learned value/clipping 不意味着免 reward 或多次生成。同题生成条数、模型和输出费用必须入账。§4.2/§5 Table 1 以最高 test reward 选 checkpoint，训练 RM 分与 GPT-4 模拟胜率分开。Pythia-6.9B TL;DR 的 RLOO/RAFT 同 k=4 为 77.9/73.2，HH 同模型 RLOO k=2 的 47.6 反高于 k=4 的 43.7；不是独立人评、等墙钟或对所有 PPO/DPO 的排序。Ch33 已有同题完整回答的 LOO 和减 value state 但增 rollout 的取舍。

### [Snap Video v1](https://arxiv.org/html/2402.14797v1)

N362。§§3.2–3.4 先因跨帧及空间相关修正图像 EDM 延伸时的有效噪声尺度，再以 FIT 的压缩时空 latent 作联合计算，两个设计不互相担保证。§4.3/Appendix B 单阶段 64×36、内部数据、A100；Table 2 的 284M U-Net vs 500M FIT 训练 230.3/69.5、推理 105.1/23.4 ms/video/GPU，FID 4.90/3.07 但 FVD 23.76/27.79。约 3.31×/4.49× 不是同参数、全分辨率两阶段或用户请求速度。Table 3 噪声组合本身也有 FID/FVD 取舍；完整超分、帧数/步数、训练与持出评价费用另计。只采用一般视频质量和阶段成本反侧，Ch24 不加入倍率或普适替代结论。

### [MoE Expert Sparsity v1](https://arxiv.org/html/2402.14800v1)

N364。§3.2 依据校准输入的层输出误差选择全局保留 experts 和路由行；固定 top-2 不因少常驻专家就少每 token FLOPs。§3.3 逐 token 跳过低相对权重分支才另改执行。Table 5 Mixtral 8×7B/C4 校准，基线/纯跳过/r=6 纯裁/组合的 LM-eval 为 67.58/66.37/64.22/62.91、速度为 1/1.08/1.19/1.23×；同表没给单行 batch、长度与完整设备切片。§4.1 的 BF16 2→1 张 A100-80G 是另披露的加载工况，不能按同卡算纯算子收益。校准人口、路由/通信、队列及质量回归都要计；Ch49 已明确局部结构裁剪的产物、执行和效果不能互相替代。

### [SICRN v1](https://arxiv.org/html/2402.14225v1)

C392（原 eess.AS；归窗见 B 组）。§3 的 inplace 卷积保频率分辨率，配 S4ND 的时频路径，主干仍含两层 LSTM；不是压频或纯 SSM。DNS Tables 1–2 与 FullSubNet 相比，SICRN 4.24 vs 30.84 G MAC/s、0 vs 32 ms look-ahead，但有混响 WB-PESQ 2.891 vs 2.969，无混响 SI-SDR 15.998 vs 17.290 dB。Tables 3–4 自身消融另算。算量不是实际时钟，0 look-ahead 不消除窗、缓冲、计算及部署管线延迟；本地语音工作点只留报告。

### [PeriodGrad v1](https://arxiv.org/html/2402.14692v1)

C411（原 eess.AS；归窗见 B 组）。§4.2–4.3/Figs. 2–3，只读普通声码器目标基频误差、清浊误差及聚合听感。在该歌声数据和有限听评中，周期条件分支相对 PriorGrad 在部分客观切片更接近目标，但没有达到 PeriodNet 的误差读数；某些传统分支听感高，却没有跟随目标变化。过大分布外变化仍会退步；听感、条件一致与合成费用分开，不从一组聚合授实时、身份仿冒或迁移。未取音频、操作配置或个人示例；仅报告。

### [BaM v1](https://arxiv.org/html/2402.14758v1)

C416（原 stat.ML；归窗见 B 组）。§§2.2/3 将 score 差异按近似分布的协方差度量，在全协方差的高斯近似内做一批梯度的匹配；对象是固定目标的 VI，不是改生成模型的扩散 score。§3.2 的指数收敛只保目标高斯、正定初始协方差、固定正则和无限批的理论情形。§5.3/Fig. 4 的 CIFAR-10 生成器固定、潜维 256；解码后验均值的重建 MSE 不是后验真值。作者在 3000 梯度预算下 ADVI B10×300、BaM B300×10 达相近重建，小批 B10 的 BaM 反弱。调参 pilot、协方差代数、硬件并行和真实时钟另计，不外推非高斯收敛或等算力优势。

### [PriDe v4](https://arxiv.org/html/2309.03882v4)

R508 对 [v3 App. F/Table 5](https://arxiv.org/html/2309.03882v3#A6)与 v4 App. C/Table 4。母方法在访问选项 token 概率时估相对标签先验，非生成自由回答；新增 5-shot 65B/70B 数据恢复了旧版算力缺行。ARC Llama-2-70B 的默认 RStd/Acc 1.4/84.4，5% 档 3.1/84.1，80% 档 0.7/86.3，作者列 1.15×/3.4× 成本；不是实测墙钟，跨尺度时低预算反可同时降稳定与准确。术语、无 BOS 注记、样本表编号不是新增实验。仅离线评估证据，不采操纵或以其替换 N224 的自由文本验收。

### [ReConcile v2](https://arxiv.org/html/2309.13007v2)

R512 对 [v1 §§3–5](https://arxiv.org/html/2309.13007v1)和 v2 §6/Tables 4–5、App. B/Table 11。多模型多轮与重标置信投票旧版已有；新增 MATH 专长组合，最佳单模型/辩论/本法 50.5/48.7/58.3，ANLI 为 51.3/48.3/57.7，权重敏感性另表。模型组合、额外迭代及调用不一致，不能当同预算或精确校准结论；共识不是正确性验收。仅报告公开常规评估及编排费用。

### [Reverse Chain v3](https://arxiv.org/html/2310.04474v3)

R522 对 [v2 §3/T5](https://arxiv.org/html/2310.04474v2#S3.T5)与 v3 §4/T4。母机制从最终已授权工具的参数依赖倒推，修订不证明新的执行控制。数据从 126 API/492 条变 825/1550，GPT-3.5-turbo-0301 与温度 0.1 保持但不是同人口；v3 同组三级参数完成总值 92.06/74.19/38.71。GPT-4 自动判定的人校对比仅 200 样本，作者报 89% 的对照关系，不是全库准确率。仅报告离线参数计划、执行/权限仍独立验收；不采操作实例、攻击或自动执行链。

### [FLATTEN v2](https://arxiv.org/html/2310.05922v2)

R525 母版 [v1](https://arxiv.org/html/2310.05922v1)已用光流轨迹约束视频编辑的 attention。v2 Apps. F–G 增不同估计器和噪声下的定性观察，扰动仍有伪影；新 Table 5 单 A100/32 帧的 inversion+sampling，FLATTEN 7m37s vs TokenFlow 7m10s。训练、外部 flow 制备、完整 pipeline 口径不齐，不能用其中一阶段或定性观察批准通用优势。仅报告普通编辑的时序、质量与费用反侧。

### [DoIT v2](https://arxiv.org/html/2310.19651v2)

R543 对 [v1](https://arxiv.org/html/2310.19651v1)与 v2 §4.3/Fig. 7、§7/App. Fig. 9。按能力分解增长及合成混合反侧原已存在，重建和混合主表数值未变。新增由长度/任务间分数差等构成的 Complexity、Transference 分别与参数量、数据量扩展敏感性作经验关联。7B、每能力 64 样本的估计有离群，1000 样本档另付训练费；没有证明超出人口的因果或校准。只取通用指令研究，不采专域结果，不新增书稿机制。

### [Monkey v3](https://arxiv.org/html/2311.06607v3)

R549 [v2 Table 5](https://arxiv.org/html/2311.06607v2#S3.T5)已有切块/全局表示与 adapter 消融。v3 Table 5 的 Qwen-VL 台架增加 throughput/FLOPs：896×896 分块/零独立 LoRA 的表列 throughput 49.634，896×1344/6 为 28.542，TextVQA 67.5/67.3；shape 与 adapter 共变且吞吐行不授生产尾延迟。App. G 另在 896 档去/加全局特征，一处文字报告增益而非该表行，百分比不换算百分点。仅报告局部读出质量、吞吐和全局分支成本。

### [GistScore v2](https://arxiv.org/html/2311.09606v2)

R553 对 [v1 §6](https://arxiv.org/html/2311.09606v1#S6)的压缩表示逐例排序和 v2 §6/Table 3、App. A 的集合覆盖。后者让已选项共同贡献覆盖而不重复计同一信号。StarCoder 8-shot 普通解析平均 Set-BSR/Set-GS[M,15]/Set-GS[F,15] 为 72.1/71.3/75.7；更强的同任务拟合不是任意未见任务优势，独立排序微基准也不证明集合搜索加速。编码、检索、选组和消费预算全计；Ch75 已有逐项与集合覆盖的取舍。

### [SparQ Attention v2](https://arxiv.org/html/2312.04985v2)

R563 [v1 §3/App. E](https://arxiv.org/html/2312.04985v1)已有先用 Key 子维度筛 token、再取完整 K/V 的稀疏方案，并已提出为双轴读取保存 K 布局。v2 §6/Table 3 是隔离算子的新增实测：B64/S4096/r32/k128，A100 40GB 上 dense/Triton 单 K/双 K 为 49/38/16 μs；A10G 128/79/31 μs；gather-matmul 融合也是费用因素。另一份 K 约增基线 K+V 载荷 50%，不等总内存；6.4× 是理论传输比。若并发容量受损或内核不能受益，保单布局/原 attention；没有生产 SLO 或总体质量新证，仅报告。

### [MuGI v2](https://arxiv.org/html/2401.06311v2)

R582 复用 [01-16 已独立签收的 v1](../../01/16/README.md#L227)，不复打分。v2 §5/Table 3 固定 AMBv2，在该实验的 OOD 初检 BM25 nDCG@10，Qwen1.5-7B/72B 43.7/49.2；稠密重排 48.5/48.4。同一生成器提升不同时传给初检、重排、全 pipeline；语料、伪文本、检索预算和生成开销都需配平。不采专域，Ch76 既有分段而不把这个运行点加入。

### [E²-LLM v3](https://arxiv.org/html/2401.06951v3)

R586 沿用 [01-18 v1 既有作者证据与评分](../../01/18/README.md#L54)，该日尚无独立整日结论；本次对读 [v2](https://arxiv.org/html/2401.06951v2)及 v3。App. A.3 Table 7 的共同 4096 测试口径下，原 LLaMA2-7B 与 32K 延伸模型 PIQA 78.1→77.6、SIQA 48.1→45.9，均值 53.7→54.8；不能写短能力全保。v2 §5.4 的 R 窗对照在 v3 移除，v3 Table 5 是 Gmax，并非相同表改格。App. A.4 的 200K 是少数文档 PPL，关键更新法未披露，不采训练/等预算保证。只留短窗反侧与比较限制。

### [Multi-Reward Weighting v1](https://arxiv.org/html/2402.14146v1)

N44。§3.2、§4.1–4.2、§5.1/Table 2：LLaMA2-7B 的双风格 PPO 对照中，动态梯度加权与静态二值奖励的联合分类器命中率为 60.25%/56.8%，PPL 31.46/32.34，重复 bigram 指标 0.1665/0.2800。只取普通风格聚合；联合分类器指标不等人类判断，PPL 与重复指标也不认证语义正确。第二个判别器和加权仍有训练费用；§6 的稀少或冲突组合不能稳定推广。保静态基线、分目标验收与独立质量测量，仅报告。

### [OpenTab v1](https://arxiv.org/html/2402.14361v1)

N154。§3、§5/Tables 5–6：在已返回的表上先检查结构化中间结果是否可执行且非空，再把选出的证据给 reader；这些检查不验问题是否被正确解释。Table 5 固定正确表，完整 0.710，去简单到复杂的候选流程 0.539，继续去 RowSelector 0.515，再改广上下文 reader 0.421，是累积消融。Table 6 固定 open top-2 时，完整 0.523、单级 0.390/0.406/0.367；不是召回或总成本证明。额外生成、检查和 reader 调用要分账，证据不足保留原表或拒答。Ch76 已覆盖检索与交付分验；只取普通离线只读聚合。

### [VPDD v1](https://arxiv.org/html/2402.14407v1)

N181。§3.1–3.3、§5/Table 1：先从无动作标签视频学未来观测的潜在表示，再用有限有动作演示适配策略；动作验证不能由预测质量代替。RLBench 仿真每任务 10 个演示、25 个评估 episode，表给三种子统计；表内既有 VPDD 高于 PerAct 的分项（70.67% 对 32%），也有落后的分项（40% 对 72%）。对照还有 RGB 与 RGB-D 输入差异，不能全归预训练；视频与训练费用不从演示量推出。Ch25 已覆盖表征到动作的验收边界；只留普通仿真聚合，不作实机或安全推断。

### [Q-Probe v1](https://arxiv.org/html/2402.14688v1)

N315。§§3–4、§6.1/Table 1：评分器读 prompt-completion 表征，对冻结生成器的候选重加权；提议数趋于无穷的结论只关于按评分代理倾斜的分布。CodeLLaMA-7B 用 464 道 MBPP 训练题的测试反馈学习探针；表中 48 候选的 PG 分支在 MBPP-Test/HumanEval 为 0.46/0.34，成功样本 SFT 为 0.42/0.32，Q 回归探针为 0.38/0.29，单样本底线 0.29/0.24，不同推理预算。原试验用中间层表征，API 对照另用可取的嵌入，不能默认可读隐藏层。需计候选、表征和全部评分成本；Ch20 已覆盖有限候选边界，仅保普通软件基准。

### [How Transformers Learn Causal Structure v1](https://arxiv.org/html/2402.14735v1)

N338。§§2–5、Theorems 1–2：合成序列共享一个只许前位指向后位的单父图，每条序列重新抽取转移核；用两层、每层一头的简化注意力与位置/符号分离构造，指定初始训练阶段的梯度给出位置对之间的 χ² 互信息信号。在作者非退化与有效序列长条件下，第一层把非根位置的质量集中到其父边，第二层按父位的符号匹配历史位置以估计本序列的转移；相邻单父链才对应 induction-head 特例。§6 的多父结论是可表达构造及合成实验，不是同一梯度收敛定理。有限有效样本、不同图或残差参数化时保原统计对照，不把这个证据推广到自然文本中的因果识别；只留报告。

### [OOD Reward Model v1](https://arxiv.org/html/2402.14760v1)

N350。§3、§4.1–4.4/Fig. 3/Table 3：元训练内层在训练分布更新策略，外层用另外的训练期偏好切片更新奖励；元测试冻结奖励仍以目标域样本做多步策略优化，不是零样本。Flan-T5 XXL 的奖励与策略用不同 LoRA 和头；评论任务在四域各留一域，用 RoBERTa 情感分类器评估，答题表按 18 个主题用 GPT-4 相对参考答案评估胜率。逐任务口径不混成独立人评人口；摘要写 20 个目标分布，与正文四域和 18 主题的列示不能直接对账，故不采合计。SFT 已用训练及测试分布样本，PPO 有不同偏好可见范围，不能按列差声称等计算预算或新域可靠；只留报告。

### [MT-Bench-101 v1](https://arxiv.org/html/2402.14762v1)

N351。§3.4/Table 2、§4.2–4.3/Figs. 4、6：13 类任务有 1,388 段对话、4,208 轮；默认以金标历史生成当前回复，由 GPT-4 逐轮打分并取最差轮为该段分数。轮不是相互独立样本，最小值与平均会话质量不是同一对象。Fig. 6 的 ChatGLM3-6B 两类任务对照改变历史来源，给金标可使后续轮上升，不能解读为同一系统自由滚动后改善，也不识别对齐训练的单因素作用。逐轮评委和自滚动另计费，协议及两侧失败分开保留；仅报告这个受控读数。

### [CriticBench v1](https://arxiv.org/html/2402.14809v1)

N372，非 R659。§§3–4/Figs. 6、8：生成、判原回答是否正确、修改后答对分别记分；整体生成与批评较近线性，生成与改正未见同等线性，部分弱模型改后低于原答。Fig. 8 某些弱模型评判强模型回答达到或超过后者自评，但测的是批评，不是改正或独立任务净收益。只取普通数学及符号任务的聚合与总体协议，不采用执行材料；把 critic、原答和修复后的判分分开，另计模型调用。Ch80 已覆盖 judge 不能替修复净值的判断，不增写。

### [Entity Tracking v1](https://arxiv.org/html/2402.14811v1)

N374。§§4–6/Table 1、Fig. 4：仅在 Llama-7B 上找回路，再把同一头集合用到同基座的微调模型。基座完整/回路准确率为 0.66/0.66；Goat 与 FLoat 完整均 0.82，旧回路 0.73/0.72，同规模随机回路约 0.01。跨模型在同输入移植所选头输出可支持部分位置与值读出在此任务中的作用；不证明内部子空间相同、没有新增组件或只存在一种算法。回路搜索、干预与真实任务回归分别计费；只留同基座合成探针的结果。

## 5. 缺口与下一步

- **本窗终态保留：** [机构补查](../_sources/daily-20240224/DISCOVERY.md#机构补查边界)止于记录的实际目录与具名原件。Google 逐日 Publications、Meta FAIR 全目录、DeepSeek 同期研究索引、Moonshot/ERNIE/MiniMax 同期技术档，须同期目录或带时间且能绑定版本的作者原件才重开 §2 对应来源；Seed 须取得缺失目录实体或 MegaScale 本窗独立公开正文。ChatGLM3 路径补丁须同一提交的可读公开合入/推送记录证明日期，403 不重试、不绕过。以上缺口不用于正面证据、Books 或无遗漏断言。混元只由用户授权恢复。
- [OmniPred 目录](https://deepmind.google/research/publications/78451/)标 02-22，并链同一 arXiv 事件，未见另一份可定日作者正文；不另计，不改 02-23 原榜已证日期。仅在取得更早独立可读的官方正文时复开其首公开判断。
- **窗外归属：** [Genie](https://arxiv.org/abs/2402.15391v1) 与 [Meta 训练溯源论文](https://arxiv.org/abs/2402.14904v1) 已在 [02-26 原榜](../_sources/daily-20240224/DISCOVERY.md#窗外-arxiv-原榜定点复核)定位，不能作为 02-23 的 arXiv 候选。仅在取得 02-23 对外可读且可绑定版本的独立全文时重开该家族的首公开决定。

## 6. 复核

复核者：本对话主协调者，非报告作者。
结论：通过

[首批五项](../_sources/daily-20240224/INDEPENDENT_EVIDENCE_FIRST.md)、[A/B 十二项](../_sources/daily-20240224/INDEPENDENT_EVIDENCE_SECOND_AB.md)、[十项显著修订](../_sources/daily-20240224/INDEPENDENT_EVIDENCE_REPLACEMENTS.md)及[后批九项](../_sources/daily-20240224/INDEPENDENT_EVIDENCE_LAST.md)覆盖 §3/4 的 36 个家族。复核回查 RelayAttention 的 Ch47 既有覆盖，未重复写入 Books。[来源和排除回执](../_sources/daily-20240224/INDEPENDENT_SOURCE_EXCLUSIONS.md)核实具名版本差分、撤回许可边界、机构窗口与来源停点，普通排除按题摘分层抽样，不以样本代全部宽榜正文。

`scripts/validate_research.py --report` 通过（V3 格式与一致性），不替代上述语义复核。
