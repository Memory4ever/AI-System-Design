# Daily Research — 2025-01-30

**规范：** V3
**窗口：** 2025-01-29 ～ 2025-01-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T12:45:00+08:00

## 1. 结论

本窗最值得保留的三个变化，都要求分开原先容易混同的量。Over-Tokenized Transformer 不改分词序列与预测词表却增加输入查表容量；FP4 预训练分别处理权重代理梯度与激活异常值；共享 Gumbel 耦合的新版证明，逐分布对的匹配率改善并不抬高最坏界。三条机制分别写入 Ch12、Ch28、Ch48 并通过章节写后复核；不把低 loss 等同于等总资源，也不把数值模拟或匹配率当作交付性能。

20 个候选家族（17 首次公开、3 重要修订）中，12 项标准、8 项深入，均已完成独立复核。三项整合、一项已有覆盖，其余仅报告。arXiv 的 614 个原榜条目不是候选数。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与 [Model Release Notes](https://help.openai.com/en/articles/9624314-model-release-notes)：1/29 GPT‑4o 更新，1/31 o3-mini 越窗 | 已检查 | 4o 公告为日期级，未披露可归因的新训练或评测机制；不以公告证明机制。 |
| SRC-ANTHROPIC | [Research 历史原件](https://web.archive.org/web/20250129024440id_/https://www.anthropic.com/research) 嵌入的 `publishedOn` 列表最晚为 2024-12-19；补检模型、Agent、可靠性 | 受阻 | 当日 10:44 北京时间的快照和定向结果不能恢复全天目录。 |
| SRC-GOOGLE-AI | [DeepMind Research 历史快照](https://web.archive.org/web/20250129142809id_/https://deepmind.google/research/) 的 Latest posts 停在 2024-12-17，及 [Google Research Publications](https://research.google/pubs/) 的语言、多模态、系统定向；范围内已确认作者稿 Conseca | 已检查 | 只对列明的主题与结果负责，不能从机构动态索引推断逐日穷尽；用户排除的家族未打开。 |
| SRC-META-AI | [Research 1/27 原件](https://web.archive.org/web/20250127055408id_/https://ai.meta.com/research/) 只有研究入口与 featured project；[官方 Newsroom](https://about.fb.com/News/page/25/?SubjectID=67) 匹配 1/28–2/3 邻近条目，定点模型/FAIR | 受阻 | 1/27 快照和 Newsroom 不是 1/29 的学术 publication 历史列表。 |
| SRC-QWEN | [Qwen2.5-VL](https://qwenlm.github.io/blog/qwen2.5-vl/)、[Qwen2.5-1M](https://qwenlm.github.io/blog/qwen2.5-1m/)、[Qwen2.5-Max](https://qwenlm.github.io/blog/qwen2.5-max/) | 已检查 | Max 官方 HTML 时间为 `2025-01-28T23:00:04+08:00`，另两项也早于 1/29；无本窗候选。 |
| SRC-DEEPSEEK | [R1 官方发布](https://deepseek.com/en/news/deepseek-r1/) 1/20、[Janus 仓 News 与报告](https://github.com/deepseek-ai/Janus#news) 1/27；[API Change Log](https://api-docs.deepseek.com/updates/) 同期 R1/推理切片 | 已检查 | 两次主要发布均越窗，未找到同范围内可独立采用的 1/29 机制披露。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)、[作者研究日志](https://www.kimi.com/blog/)及 [k1.5 原报告仓](https://github.com/MoonshotAI/Kimi-k1.5)；1/20 k1.5 为更早事件 | 已检查 | 检索只到 k1.5、长上下文及 Agent，本窗未见该范围独立技术发布；不以提交时间单独推正式发布。 |
| SRC-TENCENT-HUNYUAN | 用户授权暂停整个来源，不进入官网、仓库或替代镜像 | 不适用 | 不对该来源作覆盖承诺。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[正式发布目录](https://docs.z.ai/release-notes/new-released) 和 [GLM-4 主仓](https://github.com/zai-org/GLM-4) 的目标日模型与 Agent 范围 | 受阻 | Research 最近可恢复原件晚到 2026-06-28；现有原件不提供所需 2025-01-29 总目。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)；[Over-Tokenized](https://seed.bytedance.com/en/public_papers/over-tokenized-transformer-vocabulary-is-generally-worth-scaling) 同结果机构收录是 5/23；本窗用 arXiv v1 | 已检查 | 现站目录不能证明历史完整；未重复计入同家族。 |
| SRC-BAIDU-ERNIE | [旧技术博客入口](https://ernie.baidu.com/blog/zh/)及 [ERNIE 仓](https://github.com/PaddlePaddle/ERNIE)；[厂商一季度公开材料](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2025-results) 把 ERNIE 4.5、X1 定为 3 月 | 受阻 | 博客最靠近目标的快照是 2025-06-30；更早条目不能由 4.5 仓推掉。 |
| SRC-XIAOMI-MIMO | [MiMo 主页](https://mimo.xiaomi.com/)、[首代项目仓](https://github.com/XiaomiMiMo/MiMo) 与 [首代报告 2505.07608v1](https://arxiv.org/abs/2505.07608v1) | 不适用 | 首代 MiMo 公开项目晚于本窗；5/12 是报告 v1 提交时间，不冒作公开时间。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)；[MiniMax‑01](https://www.minimax.io/news/minimax-01-series-2) 是 1/15，Image‑01 2/28 | 受阻 | 英文 Blog 最近可恢复件晚到 2026-06-01；后续产品工程目录不替代 1/29 的技术发布清单。 |
| SRC-ARXIV | [官方 CS 日榜恢复件](https://web.archive.org/web/20250129120322id_/https://arxiv.org/list/cs/new)：357 New、56 Cross、201 Replacement，按四主类与八补查类的主线主题到三段页尾；见[逐项记录](../_sources/daily-20250130/DISCOVERY.md) | 已检查 | 原榜已恢复；外站早稿缺口隔离于下文，广榜不是全学科召回。 |
| SRC-OPENREVIEW | 由 arXiv 命中触发的 PhysBench、LoRA-X、TAID、RESTA、DynaPrompt 精确家族版本核验；见[早稿记录](../_sources/daily-20250130/DISCOVERY.md#窗外首公开与替换) | 已检查 | 已核三件 ICLR forum 历史快照及两件 2024 workshop 同核心原件；不扫整届会议，不访问用户排除的家族。 |

其他按需源暂无具体触发，未扫周频来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [RotateKV](https://arxiv.org/html/2501.16383v1) | 2025-01-29 | 通道重排和 Pre-RoPE 跨头旋转配合少量 sink 高精度，改变极低位 KV 的误差/显存取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限作者 LLaMA 系配置的组合配方与对照。 |
| [Over-Tokenized Transformer](https://arxiv.org/html/2501.16975v1) | 2025-01-29 | 保持序列和输出头，独立增加输入词法容量；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-EMBEDDING` [Ch12 输入词法查表](../../../../books/part-02-model/12-embedding.md#从-token-row-到-hashed-n-gram-capacity)。 |
| [Optimizing Large Language Model Training Using FP4 Quantization](https://arxiv.org/html/2501.17116v1) | 2025-01-29 | 权重代理梯度与激活主体/异常残差分责，改变 FP4 预训练的数值可行边界；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 低精度配方](../../../../books/part-04-training-system/28-pretraining.md#precision-policy-应沿误差传播路径分区)。 |
| [SFT Memorizes, RL Generalizes](https://arxiv.org/html/2501.17161v1) | 2025-01-29 | 受控规则/视觉 OOD 下比较有 verifier 的 RL 与 SFT，单独定位输出格式对 RL cold start 的作用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两类环境、特定初始化与反馈制度下的比较。 |
| [Measuring GPU utilization one level deeper](https://arxiv.org/html/2501.16909v1) | 2025-01-29 | 用核内/核间资源干扰反证单一活跃度作为共置容量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：是诊断对照，不是通用共置保证。 |
| [AxBench](https://arxiv.org/html/2501.17148v1) | 2025-01-29 | 拆开概念检测和主动控制，用简单强基线检验 SAE 能力；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5 读写接口](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从重构字典到读写接口)，读出与干预需分别验证。 |
| [Towards Resource-Efficient Compound AI Systems](https://arxiv.org/html/2501.16634v1) | 2025-01-29 | 将可替换实现、任务依赖及资源选择从固定应用代码显式交给编排层；2 + 2 + 1 = 5 | 标准完成 | 仅报告：单一工作流原型，未证成网关/集群级接口或 SLO。 |
| [Context is Key in Agent Security](https://arxiv.org/html/2501.17070v1) | 2025-01-29 | 任务上下文生成细粒度策略，独立 executor 做确定性规则执行；2 + 2 + 2 = 6 | 深入完成 | 仅报告：研究原型使防御接口可测，非真实授权替代或生产保证。 |
| [Improving Vision-Language-Action Model with Online Reinforcement Learning](https://arxiv.org/html/2501.16664v1) | 2025-01-29 | 局部在线探索与全模型离线监督轮替，分开稳定性与更新容量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限稀疏奖励、受测任务与轨迹选择。 |
| [Objects matter: object-centric world models improve reinforcement learning in visually complex environments](https://arxiv.org/html/2501.16443v1) | 2025-01-29 | 保留像素通路，显式补小对象状态以改善想象轨迹对任务的可用性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖标注与跟踪质量的世界模型对照。 |
| [CHiP: Cross-modal Hierarchical Direct Preference Optimization for Multimodal LLMs](https://arxiv.org/html/2501.16629v1) | 2025-01-29 | 在回答偏好外加视觉偏好、多粒度文字损失，测试模型是否真的看图；2 + 2 + 2 = 6 | 标准完成 | 仅报告：图像负样本构造和基座共同决定观察结果。 |
| [Mamba-Shedder](https://arxiv.org/html/2501.17088v1) | 2025-01-29 | 整 block 与仅 SSM 两种移除方式在不同版本上敏感性反转；2 + 1 + 2 = 5 | 标准完成 | 仅报告：对照具体架构和剪法，非一般冗余率。 |
| [Exploring the Role of Explicit Temporal Modeling in Multimodal Large Language Models for Video Understanding](https://arxiv.org/html/2501.16786v1) | 2025-01-29 | 在相同保留帧数口径下对比编码前压缩与少采帧，暴露局部时序压缩的双侧边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：额外训练和不同压缩率造成局部收益或反退，不作普遍结论。 |
| [Large Language Model Critics for Execution-Free Evaluation of Code Changes](https://arxiv.org/html/2501.16655v1) | 2025-01-29 | 用已有 gold test 逐测试诊断并聚合预测，而非只读最终 build 状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线代理指标，不是 CI 或线上执行结果。 |
| [Internal Activation Revision: Safeguarding Vision Language Models Without Parameter Update](https://arxiv.org/html/2501.16378v1) | 2025-01-29 | 多模态输入不自动继承文本底座的拒答行为，使用不更新权重的推理时激活修正做防御对照；2 + 2 + 2 = 6 | 深入完成 | 仅报告：特定离线安全与正常能力权衡，不作防护承诺。 |
| [HWPQ: Hessian-free Weight Pruning-Quantization For LLM Compression And Acceleration](https://arxiv.org/html/2501.16376v1) | 2025-01-29 | 以近似的重要度替代二阶矩阵求逆，并以快速阈值搜索降低预处理预算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：在受测模型和稀疏配置中的质量与预算比较。 |
| [FBQuant: FeedBack Quantization for Large Language Models](https://arxiv.org/html/2501.16385v1) | 2025-01-29 | 将低秩侧路反馈入主路量化，约束权重重构误差，并融合读取；2 + 1 + 2 = 5 | 标准完成 | 仅报告：校准与报告硬件内的权衡，非通用量化保证。 |
| [Coupling without Communication and Drafter-Invariant Speculative Decoding](https://arxiv.org/html/2408.07978v3) | 2025-01-29 | v3 重要修订：实证倾向变成有限公共支持上的点态碰撞比较；不重复评分 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48 replay 与边际](../../../../books/part-05-inference-system/48-speculative-decoding.md#lossless-要区分分布有限精度轨迹与任务结果)。 |
| [On the Resilience of LLM-Based Multi-Agent Collaboration with Faulty Agents](https://arxiv.org/html/2408.00989v3) | 2025-01-29 | v3 重要修订：扩大协作结构评估样本并重估故障影响；不重复评分 | 深入完成 | 仅报告：拓扑与任务/故障位置共同影响诊断，非通用排名。 |
| [PAPILLON: Privacy Preservation from Internet-based and Local Language Model Ensembles](https://arxiv.org/html/2410.17127v2) | 2025-01-29 | v2 重要修订：实测远端 input token 减少并未降低该样本 API 账单；不重复评分 | 深入完成 | 仅报告：单任务集的费用反例，未观察本地或整链路费用。 |

## 4. 证据与知识整合

### [RotateKV](https://arxiv.org/html/2501.16383v1)

v1 §4.1–4.4、§5.1–5.4、表 4 与 7、图 8。校准所得的通道排列让离群值不集中在个别局部分组；对 K 在 RoPE 前进行分组旋转，旋转/重排可移入投影权重，但注意力路径仍有逆变换及 RoPE 成本。并非所有缓存位相同：作者用 massive activation 识别 sink 并保护其 K/V 值。WikiText‑2 4,096-token PPL 及 LLaMA‑2‑13B 表 7 的去模块对照支撑组合对低位误差的缓解；图 8 在 LLaMA‑2‑7B、8×4090D 24 GB、FlashAttention、FP16 对照下分别测资源与 decode，OOM sweep 为 500-token 输入，不等端到端服务。位宽不能漏算未量化项、scale、反变换和校准；未复现。

### [Over-Tokenized Transformer](https://arxiv.org/html/2501.16975v1)

v1 §3.1–3.3（式 1–5）、§4.1–4.2（图 1，表 1–4）。以基本 token 切分为锚，对当前位置和它之前的重叠 n‑gram 查独立表、多路投影，和基础 unigram 向量融合。单独的 over-encoding 不新增输出 logit、不会把 n‑gram 折成一个更长 token。作者保持原 tokenizer 与基本预测协议，在 OLMo2 模型和 OLMoE 配置观察 loss 随输入表容量改善；表 1 中较大 MoE 的 downstream 增量减小，表 2–4 的结构/碰撞消融也限制了“只要变大就行”的说法。额外 hash 表有参数驻留、读取、碰撞和分片通信成本；不采用零开销、普适 scaling 或部署速度。Ch12 补输入端分支，和后邻 COUNT 静态表、Engram 层内门控区别明确。未复现。

### [Optimizing Large Language Model Training Using FP4 Quantization](https://arxiv.org/html/2501.17116v1)

v1 §3.1–3.2（式 6–9）、§4.1–4.3（表 1–2、图 5–6）与 §6。前向仍硬舍入；反传以有限的连续斜率代理权重量化操作，激活主体裁剪后做低位乘法，少数异常残差用较高精度补回。相同数据/超参、100B token 的 LLaMA 1.3B/7B/13B 训练中，作者报告 loss 略高于 BF16、多个零样本指标接近但并非全等；1.3B 图 6 把直接 A-only 和 W-only 的影响分开，支持单独验证激活路径。H 系列 FP8 Tensor Core 承载 FP4 数值模拟，不是 Blackwell 原生 FP4 吞吐；残差会占收集、计算和保存预算。Ch28 补了这两个误差来源的分工和回退，不把精确算术拆分写成无量化误差。未复现。

### [SFT Memorizes, RL Generalizes](https://arxiv.org/html/2501.17161v1)

v1 §4–6、图 5–10 和附录 C.3/D。GeneralPoints 比较未见规则和视觉变体、V‑IRL 对导航环境做规则/视觉分布外切法。图 6 使用共享初始 checkpoint 和作者报告等计算预算；RL 有多轮 verifier 反馈，非只交换一个优化器。GP-L 没有 SFT 初始化时先败于格式/指令遵循；V‑IRL 的逐步正确率不等轨迹成功率，附录图 18 中两法面对该路径级 OOD 都弱。因此只采用评估要分出规则、观测及反馈可用性、不能由单个 OOD 结果倒推出普遍训练结论。未复现。

### [Measuring GPU utilization one level deeper](https://arxiv.org/html/2501.16909v1)

v1 §2–4、表 1–2 和 §5。分开查 block scheduler、跨 SM 的 L2/HBM、SM 内缓存及执行流水线；已获得低 occupancy 的两个 kernel 并不自动互补，固定 SM 划分也保不住共享带宽。作者用 CUDA stream 共置与隔开 SM 的微基准定位差异，H100 的案例核对了实际核并发与 FMA/IPC 饱和。这是判断是否加一次成对 profiling 的依据；一般 GPU/负载/SLO 不可从单项计数迁移，§5 的带保证调度器是研究方向。未复现。

### [AxBench](https://arxiv.org/html/2501.17148v1)

v1 §3–6、表 1–3、图 5，及只读影响排序的 SAE addition/clamping 附录 E.1。用合成概念数据分开测读出 ROC AUC 与 steering（概念是否出现，同时满足原指令和流畅），Gemma‑2‑2B/9B 对比筛选过的 SAE、difference-in-means、ReFT、prompt 与 fine-tuning 等基线。表 1 的 detection 排序不等于表 2 的生成控制排序；所测 prompting/微调优于 SAE 控制，简单方向的读出可强于 SAE，但强弱仍取决于概念集、选取强度、自动 judge 与训练监督，不推出 SAE 的所有解释没有价值。Ch5 已分开读出语义与写向反事实，保留该历史反证于报告。未复现。

### [Towards Resource-Efficient Compound AI Systems](https://arxiv.org/html/2501.16634v1)

v1 §3.1–3.3、§4 图 3/表 2。Murakkab 的 NVLM 编排器从声明生成 DAG，结合模型/工具 profile 给 Whisper 转录挑 CPU、GPU 或混合执行，并可在 DAG 上并行多场景和帧摘要。作者在两台各 8×A100 80GB 的 Azure VM 用相同视频任务输出和准确度比较；多项优化共同改变 trace，能耗只测 GPU，不能分离编排策略的净速度或换 CPU 后的整机能耗。配置搜索会膨胀，实例之一不证明一般调度质量与 SLO。未复现。

### [Context is Key in Agent Security](https://arxiv.org/html/2501.17070v1)

v1 §2.1、§3.1–3.4、§4–5，仅审防御。以人为既定目的和开发者配置的有限可信上下文生成一份带理由的策略，再由与 planner 分离的 executor 决定是否接受提议的操作与参数；机器可执行规则并不把学习到的策略变成真实用户授权。普通工具的合成案例比对无策略、静态严格和静态宽松：动态限制带来可见的安全/可用性折中；策略发生器预测错误或可信上下文太少时也会拒绝合理任务。真实 workload、覆盖未见动作和真人复核/override 均无证据，不保留绕过方式、操作示例或生产安全保证。未复现。

### [Improving Vision-Language-Action Model with Online Reinforcement Learning](https://arxiv.org/html/2501.16664v1)

v1 §IV-A/B、图 2–6、表 I、§VI。在线阶段保持 VLM 冻结、更新轻量动作/价值头；把成功的轨迹汇回监督阶段再更新整个 VLA。MetaWorld/Franka Kitchen 有直接在线、从零、冻结/解冻或已有专家数据的对照：直接更新大底座在多个稀疏奖励任务中坍塌，永久冻结又在另一个消融中劣于轮替。Panda 真实机械臂上没有整 VLA 标准 RL 对照（作者本地算力不足），不能把仿真中的相对比较偷换到真实控制频率、安全或成本。未复现。

### [Objects matter: object-centric world models improve reinforcement learning in visually complex environments](https://arxiv.org/html/2501.16443v1)

v1 §3.1–3.5、§4 表 1–2、§5 图 4 与 §6。用预先标注的奖励相关对象来初始化冻结的 Cutie 追踪，把对象特征和图像共同编码进 STORM 的状态转移，保留背景路径并让策略使用想象轨迹。Atari 100k 26 个游戏中对比 STORM 的收益主要来自可对象化子集，不能推到依赖背景的任务；Hollow Knight 比较同类模拟经验，物体重复/遮挡、跟踪丢失或目标未标注会破坏输入。标注及前端成本不是免费的，也没有从屏幕推到真实世界的有效性结论。未复现。

### [CHiP: Cross-modal Hierarchical Direct Preference Optimization for Multimodal LLMs](https://arxiv.org/html/2501.16629v1)

v1 §4.1–4.2、§5.1–5.3 表 1–3、§6.1–6.2。用匹配的同一回答给原图和受扰图作视觉偏好，文本侧另外加入回答/分段/词元目标。冻结视觉编码器、LLaVA‑1.6 7B 与 Muffin 13B 主要对照基座、DPO 与其他偏好方案，表 2 部件消融和表 5 构造消融分别检验增量；4×H100、batch 32、3 epoch 是作者训练条件。负样本强度、偏好标签与不同 hallucination benchmark 均会改变差距，表示可视化和测试分数不能认证图像事实。未复现。

### [Mamba-Shedder](https://arxiv.org/html/2501.17088v1)

v1 §3、§4.2–4.4、§4.6，表 1–3 与图 4。以 Alpaca 校准样本上的困惑度排序可移除的组件，Mamba‑1 型 checkpoint 相对耐受移除完整 block，却对只删 SSM 更敏感；Mamba‑2 型和 Zamba2 的移除选择不同，混合模型要另外查 MHA、MLP 和宽度组合。恢复微调是额外预算；推理表以单 V100 32 GB、batch=1、512 输入为主，各表输出长度并不全同，不能比较成生产 throughput 或泛化的“剪掉某块没用”。未复现。

### [Exploring the Role of Explicit Temporal Modeling in Multimodal Large Language Models for Video Understanding](https://arxiv.org/html/2501.16786v1)

v1 §3.2–3.3、§4.3–4.5，表 1–4、图 3。STE 在视觉 token 进入语言模型前融合相邻帧，受控比较同保留帧数、少采帧与学习式合并，不把结果当精确匹配所有训练算力。以 LLaVA‑OV/Video 与 32 原采样帧为起点，单独看 visual-space vs semantic-space 插入；LLaVA‑Video 部分压缩率下反而不如少采帧，说明合并形态会破坏表示，不只是减少 token 数。额外训练、显存和不可逆丢失均应计入，不能外推所有视频数据或端到端速度。未复现。

### [Large Language Model Critics for Execution-Free Evaluation of Code Changes](https://arxiv.org/html/2501.16655v1)

v1 §2.2、§3、§4.1–4.4 表 1–4。对 SWE‑bench 的候选 patch 与已知人工 reference test，Claude‑3‑Opus 逐个预测测试是否通过，再汇成 build 级判断；对照整体读取所有测试、参考人工代码改动以及无 reference。不同正确实现不必与 gold change 相同，测试级预测仍有误差且依赖 gold test 质量。摘要与结论中的指标口径/比例并不一致，本报不采用 headline 数字；逐项预测也不能替代实际执行，未核实现或复现。

### [Internal Activation Revision: Safeguarding Vision Language Models Without Parameter Update](https://arxiv.org/html/2501.16378v1)

v1「Activation Revision for Safety Enhancement」与「Analysis and Discussion」中的主结果与正常能力对照。文本底座和带图输入的模型，其激活与拒答不能假设等价；作者在生成时加上层级或注意力 head 级修正，不重训模型权重。不同受测 VLM 与四个安全数据集上观察到缓解，和未修改模型/常规正常能力分别对比，不以该干预证明单一因果，也不能从四个集外推出新模态、新模型、任意输入下的安全性。推理 hook、模型/层适配和正常回答误拒都要付费；仅保存防御结论，未复现。

### [HWPQ: Hessian-free Weight Pruning-Quantization For LLM Compression And Acceleration](https://arxiv.org/html/2501.16376v1)

v1 §3.1–3.3、§5.1–5.4。重要度目标是排序而不是求精确的逐权重损失；作者在近似条件下用激活统计替代逆 Hessian 中的权重系数，再用移动阈值避免全量排序，另提供结构化 2:4 路径。文中用 RTX 4090 比对 LLaMA2/Pythia 压缩的精度与预处理时间，结构稀疏约束带来偏差；FP8 kernel 的推理计时是另一项对照，不能把节省预处理时间、名义稀疏率和端到端速度乘起来。未核实现或复现。

### [FBQuant: FeedBack Quantization for Large Language Models](https://arxiv.org/html/2501.16385v1)

v1 §3–4、§5.1–5.2，表 1–2、图 7。将侧路成分先从要量化的权重中扣除、重构时再加回，因而在未饱和及文中量化条件内，重构误差由主 Quantization 的残差控制；这不是模型行为误差界。用 128×2,048 的 WikiText‑2 样本做校准，对照还含 GPTQ/AWQ、其他侧路；零样本质量对比和 RTX 3090 的 FP16/INT4/带侧路 kernel latency 分开，后者才检验重复读取减少的收益。校准、低秩额外存储读写、不同 GPU 与批量回归仍需核，未复现。

### [Coupling without Communication and Drafter-Invariant Speculative Decoding](https://arxiv.org/html/2408.07978v3)

Replacement #480：仅为确认新增证明，对照旧 v2 §1.2/§5.1 的实践倾向与 v3 §4、定理 3、§5.1/图 2。在同一个有限词表上，各方仍生成自己分布的样本；共享词表项随机扰动时，Gumbel 的 token 相同概率对任意分布对不低于所比较的 Weighted MinHash，但无通信协议的最坏界没有被抬高，也不保证达到可交换分布信息的最优匹配。生成过程中目标逻辑位置的随机事件须有固定身份，接受同样 token 才复用草稿，拒绝则提交目标样本。理论的无通信只限配对抽样，不等运行时零消息、跨数值路径逐位重放或端到端提速。Ch48 补该分界，未复现。

### [On the Resilience of LLM-Based Multi-Agent Collaboration with Faulty Agents](https://arxiv.org/html/2408.00989v3)

Replacement #475：仅对照 v2/v3 摘要、§4.1–4.3、§5 和新版限制。旧版本已有拓扑比较及挑战/检查复核，新版扩了六种协作体系的证据人口，包含线性工作流 MetaGPT，重估不同任务与故障位置下的效果；摘要下降幅度是不同实验口径，不能作跨版本同样本改良倍数。证据支持用任务和传播位置分层、另验检查所需成本，而非「层级一定比扁平可靠」；共用底座与人为适配任务会造成相关错误。这里只审防御性的传播/复核比较，不保留故障注入方法、模板或操作示例；未复现。

### [PAPILLON: Privacy Preservation from Internet-based and Local Language Model Ensembles](https://arxiv.org/html/2410.17127v2)

Replacement #508：早稿已有可信本地模型决定要给远端的内容和质量/泄漏评价；v2 §6.5 新增对同一批 PUPA‑TNB 请求的远端账单比较（Llama‑3.1‑8B‑Instruct 调用 GPT‑4o‑mini）。平均发送少 193.9 个 input token，但远端返回多 136.4 个 completion token，按当时两种 token 单价估算该 API 批次反而更贵。不能只按 total token 看成本；本地 inference、时延、真实用户 PII 与泄漏/质量协议都是不同的验收项。只保这个新增的局部反例，不把单轮优化当成隐私或价格保证；未复现。

## 5. 缺口与下一步

- **可执行待办：** 无。独立复核了候选、相关纠错/公开日期信号及 [本日分层排除](../_sources/daily-20250130/DISCOVERY.md)；三处 Books 实际写后均已通过。
- **本窗终态保留项：** Anthropic Research、Meta FAIR Publications、智谱 Research、百度文心旧技术博客、MiniMax 技术 Blog 未恢复 1 月 29 日所需历史日期段（各停点见第 2 节）。只有获得覆盖当天的官方带日期归档、论文/发布原件或可复查历史公告索引时，才定点重开对应来源；缺口不用于正面证据、Books 或无遗漏断言。用户排除范围也不作覆盖推断。
- **窗外线索：** PhysBench、LoRA-X、DynaPrompt 的 ICLR 同核心可见事件先于本窗，TAID、RESTA 则有 2024 workshop 同核心；恢复该等更早日期另属对应窗口。Qwen2.5-Max 已确认是北京时间 1/28；均不占本窗候选。对未证定精确日期的更早事件，不造新的首公开日。

## 6. 复核

复核者：`/root`（非日报作者）；Ch12、Ch28、Ch48 写后由日报作者独立复核，非书稿写入者。

结论：通过

独立检查 20 个家族的日期、准入、证据和 Books 处置，取原榜核 17 个 New 和 3 个 Replacement 的实际分区。定点检查高风险与重要修订，抽核早稿、综述、同版本及领域应用，不用候选和抽查冒称原榜逐项验证。将 FP4 数值模拟和原生硬件速度、固定随机事件的采样比较和最坏界、评测/授权与实际执行分别核对。DynaPrompt、LoRA-X、PhysBench 的在先记录有正式原档；机构必查历史缺口保持独立。V3 校验和变更空白检查通过，不替代上述复核。
