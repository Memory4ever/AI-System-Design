# Daily Research — 2024-03-19

**规范：** V3
**窗口：** 2024-03-18 ～ 2024-03-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T08:33:09+08:00

## 1. 结论

同一条草稿，即使不增加模型前向次数，也可以换验证规则：BlockVerify 用前缀的联合概率重合质量代替逐条件截断，给出固定单块内的最优期望接受长度；其收益不是普适的延迟保证。这一基础分支已补入 Ch48，位于经典逐 token 采样与树验证之间。ReDrafter 则改的是提案头和 beam 的验证布局，两项证据没有测试组合收益。

还看到三种容易混淆的系统成本：DSP 把通信移到时空计算的切轴边界，前提是当前非计算轴分组独立；Grok-1 的参考分支是逻辑 top-2，但实现先计算全部专家再选，不是 top-2 的实际 FLOPs；Yi-9B-200K 同配置换了四个权重分片和单针回读结果，不是自动扩张已验收窗口。检索、视频、训练和表征的其余结论限于各自对照。

筛选按本窗主题完成，入选 24 个唯一家族；20 个新公开研究或制品，4 个重要修订（不重复评分）。24 个均按各自证据要求审阅，1 个整合入 Books、2 个已有覆盖，其余仅报告。外部缺口隔离在 §5，不由本次验收推定无遗漏。

## 2. 来源覆盖

[原始入口、停点、筛选、版本比对和核验口径](../_sources/daily-20240319/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)／[官方 RSS](https://openai.com/news/rss.xml) 03-17～03-19；03-18 三项为 Superhuman、Holiday Extras、Salesforce 案例，无可核机制增量 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)／[Newsroom](https://www.anthropic.com/news?subjects=alignment)及官方域当日窄检，Haiku 03-13 至 Vertex AI 03-19 公告近邻 | 已检查 | 无 |
| SRC-GOOGLE-AI | [DeepMind p8](https://deepmind.google/blog/page/8/)／[p9](https://deepmind.google/blog/page/9/)与[Research 03 月](https://research.google/blog/2024/03/) 03-14～03-20；本日 MELON 为既有稿介绍，BlockVerify 等以本日 arXiv 原卷去重 | 已检查 | 无 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/)／[Blog p8](https://ai.meta.com/blog/?page=8)至 03-20 SceneScript 及 04-11 OpenEQA 的邻段；JoMA 修订回原卷 | 已检查 | 无 |
| SRC-QWEN | [Blog p8](https://qwenlm.github.io/blog/page/8/)取 Qwen1.5 02-04 至 Qwen1.5-MoE 03-28 的邻段，官方域当日窄检 | 已检查 | 无 |
| SRC-DEEPSEEK | [News](https://www.deepseek.com/news)、[API](https://api-docs.deepseek.com/updates/)、[VL](https://github.com/deepseek-ai/DeepSeek-VL)与 [Math](https://github.com/deepseek-ai/DeepSeek-Math)近邻；未找到本日机制增量 | 已检查 | 可见的现行目录不证明早期历史无遗漏 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)、[变更日志](https://platform.kimi.com/blog/posts/changelog)、[作者组织](https://github.com/orgs/MoonshotAI/repositories)及当日 200 万字具名检索；未取得当时的作者技术原件 | 受阻 | §5 Kimi 公告与评测 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不访问或恢复 | 受阻 | 用户授权边界；不作为覆盖断言，见 §5 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)首查，[里程碑](https://www.zhipuai.cn/en/about)、[项目](https://github.com/zai-org/GLM-4)、[发布说明](https://docs.z.ai/release-notes/new-released)及 01～06 月界内近邻 | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | [作者论文目录](https://seed.bytedance.com/en/public_papers)和研究／博客接口；2024 年论文 token 0/20/40 至末页得 47/52，博客 token 0/20 至末页得 2/31，实际可见行无本窗记录 | 受阻 | §5 目录分页差额 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)／[作者项目](https://github.com/PaddlePaddle/ERNIE)及 03-18 定点窄检，ERNIE 4.0 原发在 2023-10-17 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [作者首代报告](https://arxiv.org/abs/2505.07608v1)和[项目](https://github.com/XiaomiMiMo/MiMo)为 2025 年 | 不适用 | 无 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)、[中文博客](https://www.minimaxi.com/blog)、[Agent 博客](https://agent.minimax.io/docs/techblog)与[作者仓库](https://github.com/MiniMax-AI)，至 04-17 abab6.5 的具名近邻 | 已检查 | 现行栏目不代表完整早期历史 |
| SRC-ARXIV | [官方公告重放](https://web.archive.org/web/20240319010044id_/https://arxiv.org/list/cs/new)当页 400 新稿／48 交叉／270 replacement；跨 12 约定分类按主线主题查三段到末项，加日期和重要变更抽核 | 已检查 | 不宣称全学科召回；CoAT 同名 workshop 线索见 §5 |
| SRC-OPENREVIEW | 只定点查 CoAT 同名 [ME-FoMo 论坛记录](https://openreview.net/forum?id=KwDG8YHZnP)；API、论坛和 PDF 均返回验证门，未打开用户暂停记录或扩大会议扫描 | 受阻 | §5 同名稿精确版本、公开时点未证 |
| 表外：[01.AI Yi-9B-200K](https://huggingface.co/01-ai/Yi-9B-200K) | 精确 03-18 分片／日志／图的三个提交；仅比较 03-16 支持修订判断的对象和配置 | 已检查 | 测试协议未披露的部分不采用 |
| 表外：[xAI Grok-1](https://x.ai/news/grok-os) | 原发历史页、精确 JAX 作者提交、官方账号发布与 HF 原件的可见性边界 | 已检查 | §5 较早 HF 文件何时公开独立隔离 |
| 表外：[NVIDIA GTC](https://blogs.nvidia.com/blog/2024-gtc-keynote/) | 对照官方日程及会后纪要；13:00 PDT 开场演讲为北京 03-19 04:00，未触发本窗 TensorRT-LLM 版本扫描 | 已检查 | 窗外路由，不作本窗新增版本 |
| 补检：[官方项目与域名检索](https://gorilla.cs.berkeley.edu/blog.html) | 仅本窗具名或日期附近结果，确认 RAFT 此前已披露同核心方法；二手索引不作证据 | 已检查 | 无 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Optimal Block-Level Draft Verification](https://arxiv.org/html/2403.10444v1) | 2024-03-18 | 固定单草稿调换接受规则也能增大进度；联合前缀耦合给出上限与残余实现。3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48 分布契约](../../../../books/part-05-inference-system/48-speculative-decoding.md#lossless-verification-是分布契约) |
| [Recurrent Drafter](https://arxiv.org/html/2403.09919v1) | 2024-03-18 | 从多头各猜一位置转为共享递归头，结合 beam 与动态前缀折叠重分配草稿预算。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DSP](https://arxiv.org/html/2403.10266v1) | 2024-03-18 | 时空轴独立时沿非计算轴分片，只在换计算轴时转布局。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DRAGIN](https://arxiv.org/html/2403.10081v1) | 2024-03-18 | 解码器暴露内部信号时，分别用不确定度与后继注意力决定检索触发，再用历史注意力提取查询。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ATOM](https://arxiv.org/html/2403.10504v1) | 2024-03-18 | 低带宽网络上的逐层激活依赖可换为近端分块换入与周期同步，瓶颈移向主存和互联调度。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MAMBA](https://arxiv.org/html/2403.09859v1) | 2024-03-18 | 可分解任务中保留跨试验 belief，但训练只预测局部世界转移，区别任务证据寿命与重建区间。2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [AD3](https://arxiv.org/html/2403.09976v1) | 2024-03-18 | 对长得像受控主体的运动干扰，估计其隐式动作并分离动态，而非仅按图像显著性压缩。2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [HawkEye](https://arxiv.org/html/2403.10228v1) | 2024-03-18 | 把长视频事件时间输出改成分桶定位及局部递归缩放，单独验格式与时间 IoU。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [VideoAgent](https://arxiv.org/html/2403.10517v1) | 2024-03-18 | 将“还缺哪一段视频信息”变为观测驱动的时序约束检索与停机规则。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Concept-aware Data Construction](https://arxiv.org/html/2403.09703v1) | 2024-03-18 | 在示例中控制共享推理概念且避免只靠输入相似性，提供区别于单纯扩任务数的 ICL 监督轴。2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Simulating Weighted Automata](https://arxiv.org/html/2403.09728v1) | 2024-03-18 | 把 Transformer 的可表示性构造从确定有限自动机拓至加权串与树，区别并行求解与可学习。2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Monotonic Representation of Numeric Properties](https://arxiv.org/html/2403.10381v1) | 2024-03-18 | 在可读 probe 之外用属性方向上的分级干预检验输出次序变化。2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Denoising Task Difficulty-based Curriculum](https://arxiv.org/html/2403.10348v1) | 2024-03-18 | 同一扩散架构把 timestep 由同时采样改为随课程扩展的难度范围。2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Reranking SPLADE](https://arxiv.org/html/2403.10407v1) | 2024-03-18 | 固定强首阶段后，域外重排器与候选深度的交互可使重排反退，支持按切片决定级联。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Zero-Shot Robustness of Multimodal Foundation Models](https://arxiv.org/html/2403.10499v1) | 2024-03-18 | 自然分布迁移与合成变化的结果不共用；可见训练代理语料重叠让零样本鲁棒性解释变弱。2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [Fisher Mask Nodes](https://arxiv.org/html/2403.09891v1) | 2024-03-18 | 从逐参数 Fisher 权重改为按 mask 节点估结构块权重；模型更小时可能反退。2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Key-part Information Gain](https://arxiv.org/html/2403.10056v1) | 2024-03-18 | 顺序指令微调把回放优先级及目标绑定局部任务条件，而非整体不确定性。2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [GenerateU](https://arxiv.org/html/2403.10191v1) | 2024-03-18 | 位置命中后生成自由类名，开放词表不再要求推理前枚举类清单，改变评价接口。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Yi-9B-200K v20240318](https://huggingface.co/01-ai/Yi-9B-200K/commit/d9ebce912d51ad8c6837fbcf6aac3e2f2035c8e5) | 2024-03-18 | 权重替换和作者长文回读实测变化；重要修订，不重复评分 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 有效利用率](../../../../books/part-02-model/22-long-context.md#effective-utilization-为什么不能由长度推出) |
| [Grok-1 公开参考实现](https://github.com/xai-org/grok-1/tree/be76c959faa3ee0a6b5fa6770b793ab6e7c9abab) | 2024-03-18 | 授权公开制品中，top-2 路由、部署时全 checkpoint 与参考实现实际选择开销可直接分验。2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`MODEL-MOE` [Ch21 总量／活跃量](../../../../books/part-02-model/21-moe.md#total-parameters-与-active-parameters)及[推理成本](../../../../books/part-02-model/21-moe.md#推理时为什么仍然不免费) |
| [JoMA v3](https://arxiv.org/html/2310.00535v3) | 2024-03-18 | 近收敛速率式不再只从零初始化起算；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [TextMonkey v2](https://arxiv.org/html/2403.04473v2) | 2024-03-18 | 作者明确先逐窗压为固定中间长度再选显著 token，修正 token 预算的读法；重要修订（技术披露），不重复评分 | 深入完成 | 仅报告 |
| [Diffusion Models Trained with Large Data v2](https://arxiv.org/html/2403.06090v2) | 2024-03-18 | 新增冻结式适配相对完整微调的反侧对照，纠正迁移收益可任意替换适配方式的读法；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Arbitrary-Scale Image Generation and Upsampling](https://arxiv.org/html/2403.10255v1) | 2024-03-18 | 昂贵去噪留在低分辨率 latent，尺寸自由交给坐标解码；对齐误差经固定解码器回传。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

### [Optimal Block-Level Draft Verification](https://arxiv.org/html/2403.10444v1)

§3 定义在固定输入历史下配对相同长度的 draft/target 序列，留住最长一致前缀，保持两边各自的块边际。Theorems 1–2 和 Eq. 6–7：对每个长度，把两个联合前缀概率的较小者求和；再加总各个长度得到可实现的期望接受长度，这一般大于逐条件取最小值再乘积。§4 Alg. 3、Lemma 2 及 App. B：先考虑整块，拒绝后从长向短分配未用质量；在不足的后续位置构造条件残余分布，不能补一个 token 就直接恢复未校正的 target。给定相同目标/草稿条件分布且能取得沿真实候选的概率，§4.1 不要求增加模型调用；词表残余处理、分支及缓存提交并不免费。不是任意树、多条事后择优、greedy 性能保证或有限精度逐轨迹重放。

§5 / Table 2 比较 PaLM-2 Gecko–Bison、L=8、七个任务各前 1,000 prompts、输入最多 512、输出最多 128、三随机 seeds 取均值；相对逐 token 验证，block efficiency 约 +1.48%～+2.83%、归一化 wall clock 约降 1.20%～2.47%。以 GSM8K 为例 3.900→3.957，0.386→0.381；硬件、精度、batch/concurrency、实际采样温度与 SLO 未披露，不外推。Ch48 的实际新增段在经典验收与树扩展之间，明确概率条件、可达到的上限、残余延续和成本；作者回读公式与邻接正文，独立终审仍在 §6。

### [Recurrent Drafter](https://arxiv.org/html/2403.09919v1)

§2 Fig. 1–2 / Listing 1：共享的一层 recurrent 单元把上一个候选 embedding 更新为隐状态，再与同一目标末层特征结合；beam 按条件序列打分而非每个独立头取宽笛卡尔积，动态 tree mask 用张量比较合并相同前缀。实际仍构造数据相关的 tree attention，不把摘要中的表述读作不需布局。§3.1 Vicuna 7B 冻结底座，ShareGPT 两 epoch；Fig. 4 比简化无 RNN 分支，预估多位更准仍有额外递归开销。§3.2 Table 1 的 MT-Bench、batch=1、Vicuna 7B greedy 为 AR 35.63、Medusa 81.32、ReDrafter 95.16 tok/s；13B 也有局部改善，但所选 head、beam、布局和对照 checkpoint 不全相同，不能把全部增益归给 RNN。典型接受走另一质量预算，不作随机精确性证书；Table 2 高温仍有质量反退。硬件、精度、I/O 长度配置和 SLO 未披露；并发服务未验。只报告这一历史提案实现，不改 Ch48 的验证权。

### [DSP](https://arxiv.org/html/2403.10266v1)

§3.1–3.3、Fig. 1–2：空间 attention 时，每个切片需要连续空间信息但不同时间位置独立；时序 attention 时反过来沿空间切。每次阶段转换用一次 All-to-All 改 layout，不在每个 attention 子操作反复把序列切换为 heads；表 1 的两个交换及每设备 `2M/N` 是该层对的核算，不是全训练通信。非独立跨轴 attention、分片不能整除、分组不均衡时不能直接沿用。§4 Fig. 3 的 724M ST-DiT、batch 1、80 GB H800、节点内 NVLink/节点间 IB、指定时空规模比 Ulysses 吞吐 +42.0%～+216.8%；按固定长度扩 GPU 的结果不是所有长度或拓扑，更没有同质量完成时间、实际 precision 或 SLO 证明。把换轴局部性记作 `TRAIN-DISTRIBUTED-TRAINING` 实例，只报告受限工作点。

### [DRAGIN](https://arxiv.org/html/2403.10081v1)

§3.1–3.3：RIND 乘词表熵、后续 token 对候选位置的注意力与非 stopword gate；QFS 读目标位置对已有上下文的最后层 attention，拿高分 token 按原次序构造查询，截掉触发处续文再把检索证据加回。不是“注意力就证明缺知识”。§4–5 用维基 100-token 片段、BM25、LLaMA2/Vicuna 对话模型；IIRC 固定 query 后，LLaMA2-13B-Chat 的 EM 0.171（FS-RAG）与 0.187（RIND）；Table 6 反向固定 trigger 显示 query 也贡献结果。Table 3 中 FLARE 检索次数更低；次数不含 attention 读出、截断重生成、延迟或总服务费用，API 若不开放内部信号无法直接部署。本项报告 `AGENT-RAG` 的一个低层 trigger 实例，不把注意力启发式写作通用充分性判断。

### [ATOM](https://arxiv.org/html/2403.10504v1)

§III-C～E：完整模型副本分块留在每个 host 的 CPU/GPU 内存层次；静态划分和双向预取覆盖一部分换入等待，节点以累积小批进度触发周期 all-reduce。对跨节点 PP，WAN 逐层 activation 的等待从关键路径移到本地 PCIe，但主存容量、GPU 换入、同步时效和最慢参与者仍付费。§V、Table III / Figs. 14–17 使用 4×V100/1080 Ti/1080、400/800 Mbps 限速与 localhost；无 all-reduce、无 optimizer 的 per-mini-batch 图与总时图不是一回事；“175B”是 2 transformer blocks、13B 是 18 层，真正 175B 不装入受测 host；小 GPT-3 收敛对照不验证大配置稳态。证据仅支持低带宽下数据/模型放置的选择，`TRAIN-DISTRIBUTED-TRAINING` 仅报告。

### [MAMBA](https://arxiv.org/html/2403.09859v1)

§3.1–3.3：在可拆分任务里，保留 episode reset 前后的任务 belief/RSSM，Dreamer 式单步重建提供局部观测与状态转移监督，不能用末端全局重建代替对探索状态的检验。§4 Table 1 和 App. E 对 Rooms、Reacher、EscapeRoom、PRN 比 VariBAD/HyperX 和两 Dreamer 基线；Reacher-1 约 10M 帧达到作者给出的收敛点，与两个旧 meta-RL 基线约 150M 对照，但 Dreamer 基线也约 10M，故没有所有对照的 15 倍改善。局部重建对 VariBAD 的 Rooms 难例有帮助但仍低于 MAMBA，未归因所有增量给一个组件。PAC 结论绑定可分解任务假设；模型变更和想象 horizon 同时变化，未证现实闭环。试验是环境采样量与回报，不是服务吞吐；`MULTIMODAL-WORLD-MODELS` 仅报告。

### [AD3](https://arxiv.org/html/2403.09976v1)

§4 Fig. 1 / Eq. 3–6：由相邻状态和真动作反推干扰的潜在输入，正向模型约束二者复合重建；任务 latent 与干扰 latent 各自滚动，策略仅消费任务一侧。§5 Fig. 2 的四个视觉控制任务、四 seeds 覆盖 agent-shifted 与自然视频背景；Fig. 3 在 Cheetah Run/Walker Run 固定其余训练比较真、估计及替代的干扰动作，Table 1 去真动作或循环约束后有局部退化和不同方差。只能说明该因子化偏置对这些可分设定有效；真实干扰与主体互相作用时不能把 learned latent 当物理动作标签或证明一般可辨识。额外逆/正向学习及独立预测也有开销，未测生产算力。报告 `MULTIMODAL-WORLD-MODELS` 的有限对照，不另设章节。

### [HawkEye](https://arxiv.org/html/2403.10228v1)

§3 将 segment captions 与 hard negative span 放到时标监督；§4 把粗粒度时间位置编码成文本，让生成器先输出合法粗区间，递归在所选片段内重采样以精化定位。粗区间错过事件无法由同一局部精化救回。§5 Table 2 Charades-STA 的 IT 零样本 mIoU：输出秒数 20.6、帧号 24.8、粗区间 33.2、加 recursive 33.7；特定帧号微调配置还对近半不合格式的样本无效，不能直接与全样本分母互换。加入完整任务微调后不是每个指标都由粗方案赢，且增加重新解码、重采样与模型调用。未核实时性或通用视觉推理；`MULTIMODAL-REPRESENTATION` 仅报告时间表示与消费契约。

### [VideoAgent](https://arxiv.org/html/2403.10517v1)

§3 Fig. 2 / Alg. 1 把已看帧和叙述组成状态；由 GPT-4 对预测答案作分级判断，不够时限定缺证据描述及相对已看帧的时间段，EVA-CLIP 召回并补 LaViLa/CogAgent caption。§4 的 1 fps 视频、`gpt-4-1106-preview`、EgoSchema full 54.1%（8.4 帧）／NExT-QA 71.3%（8.2 帧）；EgoSchema subset Table 5 去时段限制 56.6%（7.5）对 60.2%（8.4），去自评 59.6%（11.8），表明少帧和正确不单调。App. A：少数贵 caption 帧不是只处理那些帧，CLIP 可先编码全部候选，迭代还有外部模型开销；没有测各段 tail latency。报告 `AGENT-RAG` 的时序/停机例，不把自评当证据充分性认证。

### [Concept-aware Data Construction](https://arxiv.org/html/2403.09703v1)

§3–4 对 T5 做两阶段全参训练：TeaBReaC 用已标注共享推理链筛 demo，再用自然 QA 恢复自然输入；同时选择单靠现模型不易解决的示例，避免只拟合表面任务或标签。§4 固定 k=3 评测、与 Tk-Random/Tk-Info 比较，Fig. 3/4 和 Table 1 检查新概念、换标签与 SuperGLUE；3B MultiRC 相对两对照提高，但 3B RTE 低于 Tk-Info，不能概括为全列胜出。多任务基线存在数据重叠和训练规模差异，不能推出少量数据可以取代规模。Workshop 同名材料的身份与日期限制见 §5；本窗只采用已证 v1 公告，不宣称全球首公开。仅报告 `WORLDVIEW-LLM-INTELLIGENCE` 的 ICL 训练人口对照。

### [Simulating Weighted Automata](https://arxiv.org/html/2403.09728v1)

§3 将每个输入符号变成转移矩阵，在固定序列长上以树式并行乘积恢复所有前缀状态；硬 attention＋双线性层是精确构造，软 attention＋MLP 在设定误差下为近似，深度可按长度对数增长。§4 的加权树自动机还要按括号结构恢复各子树后实行 bottom-up 合成，不是任意读入顺序的通用解析器。§5 用 Pautomac 派生 WFA 序列及状态监督检验学习，层数影响拟合，不验证标准 LLM 从无状态标签的文本习得同一算法，理论长度界也非硬件速度。只报告 `WORLDVIEW-TRANSFORMER` 的表示能力边界。

### [Monotonic Representation of Numeric Properties](https://arxiv.org/html/2403.10381v1)

§2–3、Figs. 2–4：在实体位置取得隐藏态，以 PLS 找可读的属性轴，再沿指定方向分级 patch 激活，看生成数值的秩是否随干预有序变化。Wikidata 常见数字属性每项抽 1,000 个热门实体、英语提示，Llama 2/Falcon/Mistral 的 7B 对照；可读性 + 某干预点单调变化强于单独 probe，但最优层位、属性相关性、生成错误及其他定位可替代，不能授“唯一数值概念、原生执行归因、全实体事实编辑”结论。作为 `WORLDVIEW-REPRESENTATION` 的有限干预证据，仅报告。

### [Denoising Task Difficulty-based Curriculum](https://arxiv.org/html/2403.10348v1)

§4–6：低 t（低噪）在受测设置下收敛较慢、相邻分布相对熵变化较大；课程先训练高 t，逐期将低 t 区间纳入，区别于始终只训练容易区间或不带顺序混采。Table 1 的 ImageNet 256×256 DiT-L FID 原配方 11.18、朴素课程 11.90、本文 8.18；COCO 256×256 的改善远小于 ImageNet，recall 并非都上升。Fig.5 给按训练 iterations 的评价，不等同相同资源的墙钟收益；t 难度定义和噪声 schedule/评价条件有关，不推出所有扩散任务更小 t 必然更难。仅报告 `MULTIMODAL-GENERATIVE-PARADIGMS` 的受限训练调度证据。

### [Reranking SPLADE](https://arxiv.org/html/2403.10407v1)

§3–4、Tables 3/6/7/10：固定强 first-stage SPLADE-v3，比较难区别各 cross-encoder 的域内 TREC-DL，与域外 BEIR/LoTTE 的候选深度变化；ArguAna 随重排 k 增大反而跌（作者怀疑是寻找反方而非语义相似的任务关系），不能丢该切片就称通用增益。Table 7 在同首阶段，DeBERTa-v3 k=200 的 TREC-NEWS nDCG@10 51.9，GPT-4 k=50 为 50.2；但 DL23 同两项分别 58.3 与 63.0，k 又不同，支持条件式级联，不作同成本模型胜负。Table 10 的级联额外调用，未测通用服务延迟。仅报告 `AGENT-RAG` 的强基线和反退。

### [Zero-Shot Robustness of Multimodal Foundation Models](https://arxiv.org/html/2403.10499v1)

这一反证会改变鲁棒性评估的验收口径，因此虽为 6 分，仍只对受影响的自然/合成偏移与训练重叠深入审阅。§2.2–4、Table 2、Fig. 4/6：按架构比较 CLIP、自动提示变体和 ImageNet 监督模型，CLIP ViT-B/16 在 ImageNet-R 更高，在原始 ImageNet 和部分合成偏移中不占优；不能把特定自然迁移排序当成其他分布的鲁棒性保证。只对可见 YFCC100M 预训练子集检查相似图，剔除重叠后 ImageNetV2 准确率下降，而 Stylized ImageNet 上升；检验还改变了被测样本构成，不能反推完整预训练集污染量或证明重叠因果解释全部提升。也不由更换预算和数据后的模型排序判定语言监督有害。仅报告 `PLATFORM-EVALUATION-SYSTEM` 的受限反证，不收其他攻击操作、步骤或数值。

### [Fisher Mask Nodes](https://arxiv.org/html/2403.09891v1)

§3–5、Table 1：用 attention head／FFN 结构 mask 的 Fisher 得分代理一块参数的平均合并权重，不用逐参数记录同体量统计；还要各任务样本的反向与数据成本。以同谱系 GLUE 任务微调的 BERT（Base/Large/Tiny）和 RoBERTa 为限，结果是相对任务专参模型归一化后取中值，128/2,048/32,768 样本按作者设置比较；RoBERTa 128 样本 92.7 对 simple average 86.2，但 BERT-Tiny 86.1 对 90.8 反退，不能用最大差值外推不同架构、tokenizer 或 generative LLM。仅报告 `TRAIN-SFT` 的权重合并对照，不把 proxy 当确切重要度。

### [Key-part Information Gain](https://arxiv.org/html/2403.10056v1)

§3–4：识别任务关键指令片段，依据遮蔽前后关于正确应答的信息增量选回放样本并调整目标温度；与按总体预测熵存样本不同，收益依赖正确定位约束，而不是让模型记住更多通用措辞。Table 1–2 在 Super-NaturalInstructions 与 Domain 的顺序任务/类别上区分 seen、held-out，比较 sequential SFT、LoRA 和动态 replay；并非每基线在两种任务组织上都可比，共同的核心对照和拆件限局部人群。P-score/V-score 是构造代理，不能用该数证明通用不遗忘或线上可靠服从。额外遮蔽打分及回放预算未从所有基线中完全分离。仅报告 `TRAIN-SFT`。

### [GenerateU](https://arxiv.org/html/2403.10191v1)

§3–4：开放词表检测给的是候选类名集合，GenerateU 仍须先找到区域，再让读出头生成类名，将出题时枚举类别的依赖移到区域识别和名称对齐。训练用 Visual Genome 及来自图文的伪监督；在零样本 LVIS 中比的是带名称映射的 AP，而常规 GLIP 已见推理类表，两者不是同一输入接口。自由词的同义、多义、别名、遗漏和跨域覆盖须另验，观察到接近的 LVIS 结果不代表无训练人口偏差或所有概念命名可靠。仅报告 `MULTIMODAL-REPRESENTATION` 的输出与评价契约。

### [Yi-9B-200K v20240318](https://huggingface.co/01-ai/Yi-9B-200K/commit/d9ebce912d51ad8c6837fbcf6aac3e2f2035c8e5)

[早版作者树](https://huggingface.co/api/models/01-ai/Yi-9B-200K/tree/133bf4f560192c621b21e2408889d7da6aec30a7)和[新树](https://huggingface.co/api/models/01-ai/Yi-9B-200K/tree/d9ebce912d51ad8c6837fbcf6aac3e2f2035c8e5)四个 LFS OID 全变、大小和 config 原样哈希不变；相同形状不能让旧 checkpoint 的 KV 或命中结果成为新证据。同日[作者日志](https://huggingface.co/01-ai/Yi-9B-200K/raw/ea0eedef9eb5ae7abe7a25a475f4b01773e5685e/CHANGELOG.md)标 256K 训练下 6B→12B tokens、NIAH recall 87.1%→97.5%（10.4 个百分点）；[后续仅修正图显示的同日提交](https://huggingface.co/01-ai/Yi-9B-200K/commit/7103a0a7116fabc38cfebb477b7caa6ebed67f88)两图均以 1,000～200,000 tokens／0～100% depth 画单针 fact retrieval，改版仍有失败格；不是 256K、任意深度、多个证据或语义推理的可靠窗口。生成设置、背景语料、评测聚合和初版评测 SHA、重复运行、硬件、运行精度、batch/concurrency 和 SLO 未披露。不能归因二倍训练量，更无 serving 保证。初版见 [03-17 日报](../17/README.md)；Ch22 已把配置长度、位置可用与目标任务读出分开，不需改书。

### [Grok-1 公开参考实现](https://github.com/xai-org/grok-1/tree/be76c959faa3ee0a6b5fa6770b793ab6e7c9abab)

[历史作者公告](https://web.archive.org/web/20240317233521id_/https://x.ai/blog/grok-os)确认这是作者称 314B 参数的预训练 base 与参考网络，不是对话产品的 post-training 配方。其北京日用原发账号公开状态和仓库精确提交交叉界定，较早 HF 文件能否被公网读取不在结论内。[run.py](https://github.com/xai-org/grok-1/blob/be76c959faa3ee0a6b5fa6770b793ab6e7c9abab/run.py#L29-L61)示例八专家选二，[model.py](https://github.com/xai-org/grok-1/blob/be76c959faa3ee0a6b5fa6770b793ab6e7c9abab/model.py#L292-L355)逻辑 `top_k` 后，两段量化专家函数以 expert 轴算全专家矩阵积，再 one-hot 取选中结果；[README](https://github.com/xai-org/grok-1/blob/be76c959faa3ee0a6b5fa6770b793ab6e7c9abab/README.md)明说该实现为便于正确性验证、未用定制高效 kernel。这个源码事实不等于 XLA 实际 FLOPs、测得部署容量、GPU 要求或在线性能；权重未下载或运行。已知机制的发布样本，Ch21 已明确逻辑激活、权重驻留、路由和执行费用分开核验。

### [JoMA v3](https://arxiv.org/html/2310.00535v3)

对照[同家族 v2](https://arxiv.org/html/2310.00535v2) Theorem 4：旧定理显式从零初始化，v3 Eq. 8 用每个分量的初始误差 `δ_j(0)` 归一化 log 进度，余项常数依赖初始误差，让同一粒度下可解释的初始状态更广，并增加多架构激活正交性及熵读取作为假设检查。v3 Theorem 3/4 的动力学仍依赖指定向量分布、正交近似和相对稳定的梯度条件；很接近收敛时的主导速率不证明任意初始化、完整模型任意层同轨迹，也不能将少量相关性测量当作理论假设普遍成立。只采用本次变更的边界，不重收原作，`WORLDVIEW-REPRESENTATION` 仅报告。

### [TextMonkey v2](https://arxiv.org/html/2403.04473v2)

[v1](https://arxiv.org/html/2403.04473v1)已描述跨窗交互与后端 token resampler；v2 §III-B/C 首次明确在本稿先沿用 Qwen-VL 的 per-window learnable queries 将视觉特征压到 256，再用 token 相似度挑跨窗保留项；Table IX 同时改变分辨率与保留量。只采用这是作者披露的两处瓶颈，不能把后端保留数当所有视觉算子都只付此规模，也不声称 03-18 重训/替换了模型。v2 保留 OCR-free 图像入模，不代表输入无文字监督或任意文档正确；精细图可能需更高分辨率或不压缩。版本中的阐明而非独立新压缩家族，`MULTIMODAL-REPRESENTATION` 仅报告。

### [Diffusion Models Trained with Large Data v2](https://arxiv.org/html/2403.06090v2)

[v1](https://arxiv.org/html/2403.06090v1)已有扩散图像 backbone 迁移到预测任务；本日 v2 App. A Tables 13–14 / Figs. 8–9 新增 U-Net/CLIP 基线与整网微调、LoRA、ControlNet 的单目深度比较。在所给设置下作者观察到后两者细节恢复更弱，不能用可插拔适配器替代完整微调而默认继承同质量；这些策略的结构、学习率和可训练参数不匹配，不能推出较少参数必然丢细节或判定 ControlNet 普遍较差。不借遗留科学应用章节扩池，不重收 v1 核心。仅报告 `MULTIMODAL-REPRESENTATION` 的迁移约束。

### [Arbitrary-Scale Image Generation and Upsampling](https://arxiv.org/html/2403.10255v1)

§4–5 两阶段对齐将同一 latent 经预训练对称解码器后，用局部隐式坐标函数解码任意网格；扩散损失以外把输出图像的误差穿过固定 decoder 回传。Table 2 对 CelebA-HQ/LSUN Bedroom 以多个尺度比较 PSNR/LPIPS、Table 6 拆解 decoder 与对齐路；图像空间扩散的昂贵重复不再随目标像素数做同等扩张，但坐标侧查询及最终物化仍随输出分辨率增加，训练图损失也需计算。不能把这些观察当任意尺寸省时、语义一致或其他流程端到端 SLO；只报告 `MULTIMODAL-GENERATIVE-PARADIGMS` 的空间计算与输出合同实例。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- **用户暂停：** 腾讯混元每日源及指定单篇 OpenReview 记录、等价或不可分割材料均未恢复，只在用户明确恢复授权后按指定范围重开。当前不能做零命中或已覆盖断言。
- **终态保留（Kimi）：** 本窗存在“200 万字”测试/内测线索，但 [Moonshot 的平台变更页](https://platform.kimi.com/blog/posts/changelog)及[当日最近归档](https://archive.org/wayback/available?url=kimi.moonshot.cn&timestamp=20240318)不提供带版本的作者正文、token/任务定义、实验或系统细节。需要 03-18 原始作者公告或可复核同版 card/tech note（标产品版本、协议、北京可确定日期）定点重开 §2/§5。第三方复述不参与候选、不证明无损或有效上下文。
- **终态保留（Seed）：** [2024 作者目录接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)到末页声明仍差 5 篇论文，博客仍差 29 条。只重开源日的差额：需要能覆盖 03-18 的作者存档或可稳定分页、带真实日期和内容身份的目录，先确认差额是声明口径还是可见性。当前差额不支持零命中、完整可见性、任何 Books 增量。
- **日期保留（CoAT workshop 辅助渠道）：** [ICLR 官方幻灯](https://iclr.cc/media/iclr-2024/Slides/21181.pdf)能确认同名同作者的会议材料；[OpenReview 论坛](https://openreview.net/forum?id=KwDG8YHZnP)、API 与 PDF 当次均返回验证门，未证对应稿的精确版本、公开时点或存在早于 v1 公告的公开正文。只采用落窗的 v1 公告与正文，不宣称全球首公开，不采用同名 workshop 版本；只有取得同核心稿的可复核早期公开记录才定点重审归属。
- **窗外不阻塞：** [Grok-1 HF 较早对象](https://huggingface.co/xai-org/grok-1/commit/767f1ea23d9a86abba8be38e6ef1968ca246c0d6)的提交不证明 03-17 已公开；要判最早制品可见性需 03-17 带时区的公开归档、作者公开记录或 registry visibility 记录，定点回真实归属日。2024-03-18 可证发布与执行参考独立成立。RAFT 已有较早同核心公开、GTC 主舞台为北京 03-19，均只做路由，不搬旧候选也不扩展本窗。

本窗外部保留项不支持任何正面证据、Books 或“无遗漏”、性能及安全保证；恢复原件后只重开对应项。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）
结论：通过

核对全部 24 个拟入选家族的证据段、不能推出的结论及 Books 处置。用 03-18 原始公告核 19 个新 arXiv ID 和 3 个 replacement；另外检查 Grok 的公开公告与上传、Yi 权重变化与日志身份。分层核对 RAFT 较早同机制、MELON 已有稿、GTC 窗外、产品案例和普通修订样本；核了 CoAT v1 和同名 workshop 的证据边界，不把未取到的稿作否定或正面断言。对需要加深的版本和安全评价反证只查实际变化；ReDrafter、DSP 等 5～6 分标准项不按全文审阅。Ch48 写后由未编辑该章的本日作者用 v1 §4 Lemma 2 和上下文复核，确认剩余条件分布仍须沿余位延续，且没有新增树与时延保证。Kimi、Seed、暂停范围等 §5 不支撑正面结论。V3、已修改链接和新增文件空白检查通过。
