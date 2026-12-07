# Daily Research — 2025-03-20

**规范：** V3

**窗口：** 2025-03-19 ～ 2025-03-19

**状态：** 完成

**Books：** 纳入本次

**检查时间：** 2026-12-02T17:49:00+08:00

## 1. 结论

已恢复北京时间 03-19 的 CS 原榜，471 New／82 Cross／377 Replacement，并通过整日独立复核。22 项技术证据中，3 项整合、2 项已有覆盖、17 项仅报告；另保 1 项不计正面的日期争议。CacheOPT、TOPR、vLLM 写后各通过。DAPO 已在先，AdaLLaVA v2 无实质新差额，不重计；获核的有界来源不支持无遗漏断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS 与 03-18／03-20 Research 历史实档](../_sources/daily-20250320/DISCOVERY.md#首批机构来源) | 已检查 | 可见夹窗无新增，只限所核目录和 RSS |
| SRC-ANTHROPIC | [近窗 Research/News、具名原件及日期复核](../_sources/daily-20250320/INDEPENDENT.md#frontier-red-team-原归属保留) | 受阻 | Frontier Red Team 历史元数据与既有归属冲突，保留原行不算正面 |
| SRC-GOOGLE-AI | [当月 Blog、DeepMind News 与历史 Publications 的实际候选切片](../_sources/daily-20250320/SOURCE_LIMITS.md) | 受阻 | 恢复的历史 Pubs 非当窗完整逐日索引 |
| SRC-META-AI | [03-18 FAIR/Research 近档实取](../_sources/daily-20250320/SOURCE_LIMITS.md) | 受阻 | 不替当日的逐篇历史目录 |
| SRC-QWEN | [官方 Blog p3 与 QwQ Releases](../_sources/daily-20250320/DISCOVERY.md#机构目录与具名-releases-停点) | 已检查 | 03-24 / 03-06 官帖夹窗，限这两个入口 |
| SRC-DEEPSEEK | [官方 API 日志、具名 Releases 及相邻近档八个研究入口](../_sources/daily-20250320/SOURCE_LIMITS.md) | 受阻 | 八个固定链接不是逐日 Research 资讯栏，限上述实读切片 |
| SRC-MOONSHOT | [Kimi Blog/日志与两个具名 Releases](../_sources/daily-20250320/DISCOVERY.md#机构目录与具名-releases-停点) | 已检查 | 04-07 / 03-03 官卡夹窗，限实际检查的目录和具名发布 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 只有用户恢复授权才重开 |
| SRC-ZAI | [历史 Research 定位与实际发布日记](../_sources/daily-20250320/SOURCE_LIMITS.md) | 受阻 | 最近目录属 2026，当前日志起 09-30，不补 03-19 |
| SRC-BYTEDANCE-SEED | [官网 2025 论文与 Blog 当日切片](../_sources/daily-20250320/SOURCE_LIMITS.md)、[DAPO 在先 PDF](../_sources/daily-20250320/DISCOVERY.md#dapo-在先作者正文) | 已检查 | 限期内实际卡与具名 DAPO/Hyper-Connections 等，不声称软件仓完整 |
| SRC-BAIDU-ERNIE | [可读后界与当窗历史定位](../_sources/daily-20250320/SOURCE_LIMITS.md) | 受阻 | 最近技术博客回放到 06-30，缺实际当期原录 |
| SRC-XIAOMI-MIMO | [2025 Q1 原件 p3](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)说明首支开源推理模型 MiMo 2025 年 4 月发布，本窗不属此技术线 | 不适用 | 无 |
| SRC-MINIMAX | [实取 MiniMax-01 原件与 Blog 归档边界](../_sources/daily-20250320/SOURCE_LIMITS.md) | 受阻 | 历史 Blog 无当期切片；01-15 原件不能代目录 |
| SRC-ARXIV | [03-19 官方 CS 原榜和主题筛选](../_sources/daily-20250320/DISCOVERY.md#第二轮主题与-cross-补检)、[具名读证据与修订](../_sources/daily-20250320/BOUNDED_EVIDENCE.md) | 已检查 | 核已具名的正反侧和重要修订信号，不称 930 个宽榜位置为逐条审阅 |
| 表外：[vLLM 正式 v0.8.0](https://github.com/vllm-project/vllm/releases/tag/v0.8.0) | [正式 tag 与同版支持口径](../_sources/daily-20250320/EVIDENCE.md#vllm-v080) | 已检查 | 限单个具名发布；不扫其余历史 PR 或推定当前版本 |
| 表外：[NVIDIA GR00T N1 技术发布](https://developer.nvidia.com/blog/accelerate-generalist-humanoid-robot-development-with-nvidia-isaac-gr00t-n1/) | [官文原始时区字段与模型边界](../_sources/daily-20250320/DISCOVERY.md#groot-n1-具名技术发布) | 已检查 | 限单个发布，不声明 v1 PDF 的全球首公开时刻 |
| 表外：[NVIDIA NeMo Curator](https://developer.nvidia.com/blog/?p=97031) | [早期正文实际快照与 01-07 差额](../_sources/daily-20250320/DISCOVERY.md#nemo-curator-具名候选与差额) | 已检查 | 单个作者技术条目，不扫 NVIDIA 官站全史 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ML-SpecQD v1](https://arxiv.org/html/2503.13565v1) | 2025-03-19 | 直接量化 target 供上一层起草，再由小模型加速此起草；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限 CPU 验证倍率和两层额外成本，Ch48 已有分层与量化约束 |
| [Multi-Agent 失败分类 v1](https://arxiv.org/html/2503.13657v1) | 2025-03-19 | 分别诊断系统规格、agent 交接和任务验证；2 + 2 + 3 = 7 | 深入完成 | 仅报告：受限分类回执不改变 Ch82 的验证与终止分工 |
| [AccelGen v1](https://arxiv.org/html/2503.13737v1) | 2025-03-19 | 按异质期限分块和排序，再按 GPU 工作与 KV 联选批；2 + 2 + 2 = 6 | 标准完成 | 仅报告：测试使用给定合同和任务混合，不覆写聚合指标或生产 SLO |
| [CacheOPT v1](https://arxiv.org/html/2503.13773v1) | 2025-03-19 | 给预测长度带余量并配全局预留，据状态选择抢占与恢复；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56 Future-state Reservation](../../../../books/part-05-inference-system/56-inference-scheduling.md#不确定输出长度下的-future-state-reservation) 中可撤销借用，已通过写后复核 |
| [TOPR v1](https://arxiv.org/html/2503.14286v1) | 2025-03-19 | 以符号非对称的修正分配离线轨迹更新；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-PPO` [Ch32 历史池](../../../../books/part-04-training-system/32-ppo.md#从token比率到prefix与历史池) 中的整轨有效权重，已通过写后复核 |
| [Play2Prompt v1](https://arxiv.org/html/2503.14432v1) | 2025-03-19 | 用生成并验过的工具示例辅助改文档；2 + 2 + 2 = 6 | 标准完成 | 仅报告：评估选文档的代理例和独立任务分开，不能外推多工具与线上权限 |
| [Anthropic Frontier Red Team](https://www.anthropic.com/research/strategic-warning-for-ai-risk-progress-and-insights-from-our-frontier-red-team) | 2025-03-19 | 既有日期冻结；把预部署安全评价与发布控制分工；2 + 2 + 2 = 6 | 争议 | 暂缓：同 slug 同期原日期字段横跨既有归属，单列 §5，不作本窗证据 |
| [vLLM v0.8.0](https://github.com/vllm-project/vllm/releases/tag/v0.8.0) | 2025-03-19 | V1 默认迁移及逐请求缓存读兼容性；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-VLLM` [Ch50 Request 流](../../../../books/part-05-inference-system/50-vllm.md#一个-request-的-engine-流) 中按 API 所需评分选择缓存读，已通过写后复核 |
| [NVIDIA GR00T N1 技术发布](https://developer.nvidia.com/blog/accelerate-generalist-humanoid-robot-development-with-nvidia-isaac-gr00t-n1/) | 2025-03-19 | 实例区分 VLM 语义条件、连续动作生成和真实控制接口；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26 的 VLM 条件与控制分层](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#vlm-conditioned-controller)；实机成功率仅报告 |
| [Metagradient Descent](https://arxiv.org/html/2503.13751v1) | 2025-03-19 | 用确定性训练状态重演计算相对于训练配置的梯度，重演与目标平滑性是不同边界；2 + 2 + 3 = 7 | 深入完成 | 仅报告：全程外梯度是试验性差额，未证大模型选参可转移或同资源净收益 |
| [Compressed ADMM-Tracking Gradient](https://arxiv.org/html/2503.14055v1) | 2025-03-19 | 将有状态误差反馈接入邻居通信梯度追踪，区分名义收敛与有损码；2 + 1 + 2 = 5 | 标准完成 | 仅报告：定点核定理与印式后，不将邻居一致改写成现有 collective 的压缩替代 |
| [Matrix Sensing](https://arxiv.org/html/2503.14121v1) | 2025-03-19 | 在秩可随维数增长的观测模型中刻画 Bayes 误差，显式限定可辨识的对象；2 + 2 + 3 = 7 | 深入完成 | 仅报告：观测先验下的误差刻画不能推出训练可达性或改变当前模型设计 |
| [MoonCast](https://arxiv.org/html/2503.14345v1) | 2025-03-19 | 长程语义条件和分块声学合成分责，独立生成片段的接缝与内容错误分别评估；2 + 2 + 2 = 6 | 标准完成 | 仅报告：脚本替换与整系统比较属局部证据，不改变 Ch24 的生成、细化和播放分工 |
| [Hyper-Connections v3](https://arxiv.org/html/2409.19606v3) | 2025-03-19 | 重要修订，不重复评分：首次公开的同家族机制不变；新增带实测数量级的显存边界 | 深入完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER` [Ch17 的多流状态、carry 与访存](../../../../books/part-02-model/17-transformer-layer.md#多流混合还要保留哪些几何约束) |
| [NVIDIA NeMo Curator](https://developer.nvidia.com/blog/?p=97031) | 2025-03-19 | 提供视频准备阶段依资源跨任务重叠的批／流架构对照，不重复旧 Ray 机制；2 + 2 + 2 = 6 | 标准完成 | 仅报告：一组作者工作点不改 Ch27 吞吐、顺序和 stage 分责 |
| [HRM v1](https://arxiv.org/html/2503.13551v1) | 2025-03-19 | 将相邻段与单步分层打分，给不同验证预算的反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch31 已分步骤信用与终局 |
| [UniFuture v1](https://arxiv.org/html/2503.13587v1) | 2025-03-19 | 同一预训 AE 给 RGB/depth 各自潜状态再耦合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：视觉预测非动作反事实 |
| [EgoTempo v1](https://arxiv.org/html/2503.13646v1) | 2025-03-19 | 用同采样帧顺序对照稀疏/时序依赖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66 现有时序反证 |
| [INPROVF v1](https://arxiv.org/html/2503.13660v1) | 2025-03-19 | 将形式验证失败反馈用于下一次提议，而不只末端闸；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限仿真不证明实机安全 |
| [F-16 视频理解 v1](https://arxiv.org/html/2503.13956v1) | 2025-03-19 | 稠密采时与慢侧语言 token 负载分账；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 已分采集、表示和消费者 |
| [LLM Output Signatures v1](https://arxiv.org/html/2503.14043v1) | 2025-03-19 | 从位置上的概率排序学习序列代理，测试臆造与污染；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不将全词表结果推广 API top-k |
| [Likra v1](https://arxiv.org/html/2503.14391v1) | 2025-03-19 | 正负联合以似然比重排，而非学会负例直接生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两侧资源及选择题边界不改变偏好主线 |
| [Temporal Consistency v1](https://arxiv.org/html/2503.14495v1) | 2025-03-19 | 以多 verifier 判断稳定度作为受限迭代停点；2 + 2 + 2 = 6 | 标准完成 | 仅报告：多轮并非证明独立真值 |

DAPO 有更早同核正文，[独立对照](../_sources/daily-20250320/INDEPENDENT.md#dapo-在先正文与同核心去重)不将 03-19 的 arXiv 公告作为本窗首发；不基于在先公开最晚界改已有日期。

## 4. 证据与知识整合

### [NVIDIA GR00T N1 技术发布](https://developer.nvidia.com/blog/accelerate-generalist-humanoid-robot-development-with-nvidia-isaac-gr00t-n1/)

以独立日期字段已可定位的 NVIDIA 技术文章为原件，不用同家族后续 arXiv 版本替代。Figure 2 的 Eagle VLM 读取视觉与语言，DiT 根据条件生成连续动作，动作仍由目标控制器消费；视频、仿真和遥操作的动作监督并不等价。Table 1 是每任务 100 demonstrations 的模拟切片；实机 GR-1 限量数据在 Table 2（10% 组，Diffusion Policy 10.2%、N1 42.6%），全量数据在 Table 3（同序 46.4%、76.8%）。这是完整策略对照，不是固定 VLM 下去除动作模块的消融；表中不提供所需控制时钟或生产安全证据。

### [Metagradient Descent](https://arxiv.org/html/2503.13751v1)

Cross #512；v1 [§2.3、图 3](https://arxiv.org/html/2503.13751v1#S2.SS3) 对有确定性状态重演的训练反向遍历 optimizer states。对于 `T` 个训练步、每层递归分为 `k` 段，文中保存 `O(k log_k T)` 个状态并增加 `T log_k T` 次内层更新；这不是步内 activation checkpointing，也不等显存字节或完整运行时间。[§3.2、§4.1–4.2、§4.4](https://arxiv.org/html/2503.13751v1#S3.SS2) 表明梯度可算不等目标平滑或维持相同内层质量；连续 surrogate 不等对原始离散采样直接求导。CIFAR 的约 50 次串行元更新对超过 1,000 个可并行网格候选，以 held-out 数据和五个未见 seeds 对照，次数不是等 GPU 预算。只采用良性数据选择、学习率及确定性重演证据。

### [Compressed ADMM-Tracking Gradient](https://arxiv.org/html/2503.14055v1)

Cross #524；v1 [§II–IV](https://arxiv.org/html/2503.14055v1#S3) 交换压缩增量，靠发送端记忆和接收端同步副本跟踪误差。Theorem 1 陈述在指定初值、步长、目标正则性、无偏且均方收缩并有范数上界的压缩器等假设下，到一致驻点集合的距离几乎必然趋零；不承诺某个特定点或全局最优。独立复核未闭合 §IV-D 从点态范数界到两点界的跳步，也不签印式给出的整个步长范围。[§V Figs. 2–3](https://arxiv.org/html/2503.14055v1#S5) 只在 15 节点、三维人工数据核局部反侧；一般 Top-1 非无偏，(16)、(17) 不足以复现算子，图也不提供真实链路调度、字节与端到端吞吐。

### [Matrix Sensing](https://arxiv.org/html/2503.14121v1)

Cross #533；v1 [§2.1–2.3 定理 2.4–2.5](https://arxiv.org/html/2503.14121v1#S2) 的对称分支固定结构先验和 sensing 分布，在一致一维 CLT 等条件下取样本数与矩阵边长平方之比 `n/d²→α>0`；MMSE 另要求信息性输出通道及唯一最优重合量。若通道符号对称，Eq. (9) 估的是 `S⊗S`，不能恢复 `S` 的全局符号；受限正半定先验的分支才直接给 `S` 的误差。[§3.3](https://arxiv.org/html/2503.14121v1#S3.SS3) 的弱额外观测用于证明，不是部署时的附加数据；[§2.5](https://arxiv.org/html/2503.14121v1#S2.SS5) 的宽二次网络和双线性 token regression 不提供真实 LLM 样本量、head 数量或训练可达性。

### [MoonCast](https://arxiv.org/html/2503.14345v1)

Cross #544；v1 [§3.2 Fig. 2](https://arxiv.org/html/2503.14345v1#S3.SS2) 分开语义生成和声学重建：逐块采样后将已生成声学块经额外 prefill 写入后续可读 KV，不等每块清空或必须预先生成完整语义串。[§4.1–4.2 Tables 1–3](https://arxiv.org/html/2503.14345v1#S4) 的四知识来源、五位听评者由整系统对照使用，七个中文节目（125 turns）是固定语音模型的脚本替换。前者 Table 1 中文连续性人评高于独立拼接（4.13 对 3.80），但 CER 更差（2.15 对 1.90）；后者 GT script 是自动处理得到的文本，不能当人工无误逐字稿或与真实音频混同。没有实时性、语音身份或部署 SLO 保证。

### [ML-SpecQD v1](https://arxiv.org/html/2503.13565v1)

[原版 CPU 对照](../_sources/daily-20250320/EVIDENCE.md#ml-specqd)中小草稿接近两层性能；相对 BF16 的收益绑定贪婪、CPU、长度与内核，不能证明任意随机解码分布或 GPU 负载。

### [Multi-Agent 失败分类 v1](https://arxiv.org/html/2503.13657v1)

[原版 §3–5](../_sources/daily-20250320/EVIDENCE.md#multi-agent-失败分类)按独立标注子样本和机器标注总体叙述。不能拿相同 κ 或拓扑结论覆盖两种人群。

### [AccelGen v1](https://arxiv.org/html/2503.13737v1)

[原版设计与消融](../_sources/daily-20250320/EVIDENCE.md#accelgen)改变受迭代约束的分块和批选择，不能把一次迭代、整个请求达标和总吞吐合成一个指标。

### [CacheOPT v1](https://arxiv.org/html/2503.13773v1)

[原版保留和抢占](../_sources/daily-20250320/EVIDENCE.md#cacheopt)改变 KV 预算、共享余量及恢复策略。与已有 Ch56 具体比对后，仅整合未写预留尾部的可撤销借用：预测约束、实际回收及隔离均保留，不采用整份调度配方。

### [TOPR v1](https://arxiv.org/html/2503.14286v1)

[式 7、权重算例与两段训练](../_sources/daily-20250320/EVIDENCE.md#topr)把固定离线文件、轨迹的实际有效更新和每轮重采分开；生成器和验证器不是同一数据预算。Ch32 只收整轨的正负权重差额，不改 PPO 的比率或 Ch33 的分组语义。

### [Play2Prompt v1](https://arxiv.org/html/2503.14432v1)

[原版两阶段与评价限制](../_sources/daily-20250320/EVIDENCE.md#play2prompt)提出用通过验证的工具示例改文档；外部任务含多工具查询，逐工具的开发例集不等多工具联合生成或未见工具盲测，生产权限另验。

### [Anthropic Frontier Red Team](https://www.anthropic.com/research/strategic-warning-for-ai-risk-progress-and-insights-from-our-frontier-red-team)

以下为历史留档，不作本窗证据；原日期保留，见 §5。

[厂商发布前评估记录](../_sources/daily-20250320/EVIDENCE.md#anthropic-frontier-red-team)只支持预设触发条件和外部测试作为发布输入；不采用操作性内容，不从有限披露推出风险程度或全部部署通过。

### [vLLM v0.8.0](https://github.com/vllm-project/vllm/releases/tag/v0.8.0)

[发布与 tag 实证](../_sources/daily-20250320/EVIDENCE.md#vllm-v080)把默认切换与缓存逐请求读命中区分；不把引擎可同时开启两项变成同一请求必读缓存。Ch50 只收“相同身份的缓存非所有 API 输出都充分”，不将历史默认或读旁路冒充现行通用行为。

### [Hyper-Connections v3](https://arxiv.org/html/2409.19606v3)

同家族 [v2](https://arxiv.org/html/2409.19606v2#A2) 的核心方法已经公开；[v3 附录 B Table 9](https://arxiv.org/html/2409.19606v3#A2)才补入 8 GPU 显存对照。保持模型与每卡 micro-batch tokens，作者结果中 OLMo-1B 16,384 tokens 的 baseline/DHC×4 为 41.11/51.86 GB，OLMo-7B 2,048 tokens 为 26.27/33.70 GB，OLMoE-1B-7B 4,096 tokens 为 31.59/34.65 GB。它支持多流状态成本随配置变动，不把 26.1%、28.28% 与 9.7% 的差额归为单因素或跨模型比较。Table 9 未披露 GPU 型号、各行精度、显存读数口径或每项 activation 的归因，不能将总读数与理论 activation 项、推理 KV、线上并发或 SLO 等价；重算是已有方法的条件选项，不视为此表已验证的免开销。附录 L 的并行块 PTB 训练损失曲线也新增，不从不同拓扑的曲线外推等墙钟优势。本修订不重新评分；已有覆盖： Ch17 已将分支读写能力、carry 约束与访存、重算分账。

### [NVIDIA NeMo Curator](https://developer.nvidia.com/blog/?p=97031)

[初期官文 Figs. 1–5](https://web.archive.org/web/20250319170127id_/https://developer.nvidia.com/blog/petabyte-scale-video-processing-with-nvidia-nemo-curator-on-nvidia-dgx-cloud/) 将下载、分镜、剪辑与转码拆到不同资源，跨视频重叠推进，各阶段由 Ray worker 池消费。编排线程只转交对象引用不等 payload 无传输；异构 stage、队列背压和内存驻留仍需完整计费。相对 [01-07 作者初文](https://developer.nvidia.com/blog/accelerate-custom-video-foundation-model-pipelines-with-new-nvidia-nemo-framework-capabilities)，新增证据是 Fig. 5 所述处理一小时输入视频的单 GPU 归一指标：串行批约 352 秒、流约 195 秒。两种方案同时改变阶段重叠及中间物化，不能把差额单归某个内核或 autoscaler；此组媒体形态、GPU 型号、并发和重复、等成本与质量未完整给出。Fig. 6 的 89× 及 Fig. 7 的四节点 32 GPU worker 忙碌比例另有口径，不当 SM 利用率或这一比值的保证。Ch27 已分阶段资源、队列和全流水收益，本文只留原有机制的工作点，不采生产吞吐、质量或 SLO。

### [HRM v1](https://arxiv.org/html/2503.13551v1)

粗段归因能覆盖前序错误修复，不能将人工标注 Table 3 的 72B Bo16 .588→.800 归给自动 HNC。Table 6 的另一个 7B 策略、GSM8K Bo8 比较 .858→.846，训练标签准备与推理验证费用均另计。

### [UniFuture v1](https://arxiv.org/html/2503.13587v1)

RGB 与深度用同一 RGB 预训 AE 的 encoder/decoder，各有 latent 和输出；多尺度互馈不等动作反事实。Table 5(a) 同稿 FVD 114.4→99.9、AbsRel 9.677→8.936，只按特定配置，Waymo Table 2 旧基线不支持深度，不称同维度提升。

### [EgoTempo v1](https://arxiv.org/html/2503.13646v1)

文本/一帧是线索排除对照，500 QA 的目的不是标出所有模型可靠边界。Table 4 Gemini 1.5 Flash 1→16 帧 9.1→34.9 有子类反侧；Table 5 在 1 FPS 条件把相同均匀帧打乱 39.1→32.3，不把随机另抽帧当顺序隔离或相同耗时。

### [INPROVF v1](https://arxiv.org/html/2503.13660v1)

结构化失败反馈给提议端，不只形式终审。作者 12 个仿真 violation，每变体 36 次、最多五轮，完整／去语言转述／去形式反馈分别 97.22/55.56/72.22%，计时只覆盖成功运行且不含离线转述。验收限同一抽象和规则，不用于真实机器人安全。

### [F-16 视频理解 v1](https://arxiv.org/html/2503.13956v1)

对齐与聚合发生在视觉路径，16 FPS 并非 LLM token 乘十六。Table 4 的 pre/post 以 modality aligner 为界，16 FPS 为 60.8/65.0；Table 5 的 8 FPS trim/repeat 62.3/63.9 仍低于 16 FPS 65.0。Fig. 3 局部计时不外推真实并发或能耗。

### [LLM Output Signatures v1](https://arxiv.org/html/2503.14043v1)

保时序中的概率排名、牺牲相同词表 ID 对齐，另读真实 token 概率。Table 3 WikiMIA 预试 K=1000 不佳，正式为全词表；不能用于普通 API 小 top-k，HD 迁移亦有反侧。AUROC 不认证某一条训练暴露。

### [Likra v1](https://arxiv.org/html/2503.14391v1)

正负两模型各由同基座训练，似然比只在给定候选重排。ARC 的 .5998/.6630/.8123 最后为正负合用；Base-Likra 仍用基座正侧，不是只给负例即可生成。训练、近错例质量与双评分成本分开。

### [Temporal Consistency v1](https://arxiv.org/html/2503.14495v1)

各 verifier 读自身上一轮，检查多数稳定与支持不下降，再受最大轮数约束。Table 1 GPT-4o mini ProcessBench 的 52.9/54.2/54.6/58.2 是 F1%；投票、debate、迭代工作量不等，一致稳定不是事实。

## 5. 缺口与下一步

本窗终态保留项 不用于正面证据、Books 或无遗漏断言；按条件定点重开。

- [Frontier Red Team 同期日期矛盾](../_sources/daily-20250320/DISCOVERY.md#frontier-red-team-既有归属的定点矛盾)：两个历史载体的 `publishedOn` 和现页日级写法不一致，保已有候选行及日期，未重算为本窗正式证据或 Books，未于下一日报重复收录。只循上述同身份的早正文或归属更正权限重开。
- [其它来源保存的外部边界](../_sources/daily-20250320/SOURCE_LIMITS.md)只在取得对应的同期逐日原件或具名发布时重开，不作无遗漏断言；混元保用户暂停，未访问。

## 6. 复核

复核者：Codex（本日非作者，复用 Harvey 批次回执）。

结论：通过

[整日独立回执](../_sources/daily-20250320/INDEPENDENT.md#0320-整日非作者终验)检查窗口、语义与逐项 §3／§4 对应、约定来源/停止范围、具名修订与代表排除，复用三处实际 Books POST。未移动候选日期，外部留存仅在具体证据变更时重开。
