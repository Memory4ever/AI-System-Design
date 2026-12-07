# Daily Research — 2024-11-13

**规范：** V3
**窗口：** 2024-11-12 ～ 2024-11-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T18:44:44+08:00

## 1. 结论

本日最值得保留的是两个预算取舍：无小模型的推测解码仍要用吞吐、实际验证时间和工作负载一起判断；解码调度可以借出后来才会被写入的 KV 预留容量，但到期收回的是物理空间，不是预测中的可用页。另一条证据是 DC-AE v2：更少的图像 token 让更宽的 denoiser 成为可测选项，不表示小模型也能消化更重的 latent。

主题筛选后保留 7 个家族：5 篇论文首次公开、1 次既有论文重要修订、1 次模型权重发布；其中 EcoServe、DC-AE 做了深入审阅。Books 的长期论点已有具体章节承接，不重复改书。arXiv 宽榜的 1,266 个唯一 ID 只是查漏入口，不是本窗相关论文数；被暂停的来源或材料边界不计为零命中。

## 2. 来源覆盖

[当日发现、筛选及日期证据](../_sources/daily-20241113/DISCOVERY.md)。仅看窗口内项目主线；没有扫描每周组。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 索引](https://openai.com/research/index/)与[官方 RSS](https://openai.com/news/rss.xml)，按北京时间筛模型、训练、系统/Agent。RSS 11-13 到 11-15 的回合之外没有 11-12 窗内条目；11-13 `00:00 GMT` 的 Estée Lauder 亦是北京时间 11-13，且非机制。 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[Newsroom](https://www.anthropic.com/news?subjects=alignment)在 10-31～11-14 边界；[Alignment Science](https://alignment.anthropic.com/) 2024-11 月段核具名项目，[Safety Case Sketches](https://alignment.anthropic.com/2024/safety-cases/)明示 11-05，`2411.07494` 的 11-12 是提交而非本日公开榜。 | 已检查 | 无 |
| SRC-GOOGLE-AI | [DeepMind Publications](https://deepmind.google/research/publications/)、[Research Publications](https://research.google/pubs/)、[Machine Perception](https://research.google/blog/label/machine-perception/) 2024-11 切片与模型/系统日期查询。11-12 的 [UniAR](https://research.google/blog/towards-a-unified-model-for-predicting-human-responses-to-diverse-visual-content/) 是把视觉行为预测任务集中至一个模型的官方介绍；不据此采用通用基础模型机制。 | 已检查 | 独立发现的一个论文家族未确认是否与受限会稿可分，见 §5；不是 Google 整站停查。 |
| SRC-META-AI | [Research/Publications](https://ai.meta.com/results/?content_types%5B0%5D=publication) 与官方域名定点搜索 2024-11-12 开放模型、架构、训练；同窗 arXiv 相关标题交叉查看。现存目录不是日历分页，该切片未得需处理的窗内机制事件。 | 已检查 | 结论限实际索引及主题。 |
| SRC-QWEN | [2024 旧 Blog RSS](https://qwenlm.github.io/blog/index.xml) 11-12／11-15／11-28 日期边界；[当日 Coder 公告](https://qwenlm.github.io/blog/qwen2.5-coder-family/)与[9-19 旧发布](https://qwenlm.github.io/blog/qwen2.5-coder/)分开。 | 已检查 | 1 个新增发布事件。 |
| SRC-DEEPSEEK | [首页研究入口](https://www.deepseek.com/)与[官方 Changelog](https://api-docs.deepseek.com/updates/)和作者名下限定 11-12 的架构/训练/推理搜索；未发现窗内技术发布。 | 已检查 | 仅目标主题，不作全站逐日覆盖宣告。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)历史可见边界为 2024-09-02、2025-02-17；[官方变更记录](https://platform.kimi.com/blog/posts/changelog)及[组织目录](https://github.com/MoonshotAI)按 11-12 核模型、长上下文与 Agent，未发现需处理的目标日项目。 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 该源整体按本次授权暂停，不访问或换入口恢复。 | 受阻 | 需用户解除暂停，见 §5。 |
| SRC-ZAI | [官方研究](https://www.zhipuai.cn/zh/research)首查，目录未下探到 2024；定点对读[官方发布说明](https://docs.z.ai/release-notes/new-released)和[早期官方 GLM-4 工件目录](https://github.com/THUDM/GLM-4)，未定位 11-12 相关变更。 | 已检查 | 结论限可见日切片与具名工件。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)/[Publications](https://seed.bytedance.com/en/public_papers)按 2024 年分论文、博客，offset 0、20 和目标日上下界。SeedEdit 11-11，LSH-MoE 11-13（按目录的东八区日期字段），都不是 11-12 的 Seed 机构发布；SeedEdit 的本日 arXiv 条目按已知发布同家族去重。 | 已检查 | 无 |
| SRC-BAIDU-ERNIE | [技研目录](https://ernie.baidu.com/zh/research/)、[ERNIE](https://github.com/PaddlePaddle/ERNIE)按主题，历史 [千帆更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) `h2=2024年11月` 完整月段，11-12 两行分别是 11-13 起生效的限期价格活动与原 API 文档迁目录/改名，不是当天新模型、实现、接口语义或可比较成本实测。 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [MiMo Paper/Blog](https://mimo.xiaomi.com/)最早一代技术报告在 2025-05，[MiMo 初代官方仓库](https://github.com/XiaomiMiMo/MiMo)的公开项目期始于 2025。 | 不适用 | 目标窗早于该来源。 |
| SRC-MINIMAX | [英文 Research](https://www.minimax.io/blog)、[中文 Research](https://www.minimax.cn/blog)、[MiniMax-AI](https://github.com/MiniMax-AI)及 [Code Research](https://code.minimax.io/docs/techblog)按 2024-11-12 的生成、模型与训练切片。未在可见目录发现所需正文；不把 2025 的模型报告倒填到早期产品。 | 已检查 | 结果限于官方现存索引可见切片。 |
| SRC-ARXIV | [11-12 三个公告分段](https://web.archive.org/web/20241112035156id_/https://arxiv.org/list/cs/new)，实际解析到 694 New／102 Cross／470 Replacements；仅按合同 12 类的主线主题检索与标题补检。 | 已检查 | §5 的独立可分性未判材料不计入采用、Books 或无遗漏断言。 |
| SRC-OPENREVIEW | 仅对榜内已命中的具名家族核 `notes/search` 的 `odate` 与原始内容，如 Generative Adapter、Scaling Laws、Super Weight、ManyICLBench 与 Stronger Teachers；不搜暂停的具名记录或扫整场会议。 | 已检查 | `FDruZlKWUb` 定点暂停，见 §5；不是 OpenReview 全源暂停。 |
| 表外：[Zyphra](https://www.zyphra.com/our-work/building-zyda-2) | 命中 Zyda-2 后对照 10-15 原始发布和作者数据卡，只核首公开。 | 已检查 | 不重复收。 |
| 表外：[ContextEval 作者工件](https://huggingface.co/datasets/allenai/ContextEval/blob/0f7e5a9ff48af137a17f51c4029f485bdd03c422/README.md) | 命中 ContextEval 后核早期作者 README 中的同题文献/协议，不扫 Ai2 的每周目录。 | 已检查 | 不重复收。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Qwen2.5-Coder Series: Powerful, Diverse, Practical.](https://qwenlm.github.io/blog/qwen2.5-coder-family/) | 2024-11-12 | 四个新权重尺寸改变开源可选的容量、上下文和许可组合，不是训练机制新披露；1 + 2 + 2 = 5 | 标准完成 | 仅报告：尺寸/许可的版本事实及评价边界。 |
| [SSSD: Simply-Scalable Speculative Decoding](https://arxiv.org/html/2411.05894v1) | 2024-11-12 | 在主机合并两份词面候选，以较低起草开销换验证工作，检验 continuous batching 并非必然排斥 speculation；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48 成本](../../../../books/part-05-inference-system/48-speculative-decoding.md#从-accepted-progress-到真实成本)与[检索候选权](../../../../books/part-05-inference-system/48-speculative-decoding.md#历史-logits-与-n-gram-cache-只能提出候选)。 |
| [EcoServe: Maximizing Multi-Resource Utilization with SLO Guarantees in LLM Serving](https://arxiv.org/pdf/2411.06364v1) | 2024-11-12 | 把 KV 的已预留未写区当有期限的可回收空间，同时对预测长度和掺批调度计费；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56 Future-state Reservation](../../../../books/part-05-inference-system/56-inference-scheduling.md#不确定输出长度下的-future-state-reservation)。 |
| [Accelerating Large Language Model Training with 4D Parallelism and Memory Consumption Estimator](https://arxiv.org/html/2411.06465v1) | 2024-11-12 | 以四维静态内存预算过滤配置，实测表明临时 buffer 和碎片还要留余量；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 规划器](../../../../books/part-04-training-system/36-distributed-training.md#从手写-plan-到可校准的并行规划器)。 |
| [Is Your LLM Secretly a World Model of the Internet? Model-Based Planning for Web Agents](https://arxiv.org/html/2411.06559v1) | 2024-11-12 | 简单想象轨迹改变副作用发生点，不让未经执行的候选产生外部状态；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [Ch79 Transition 不提交环境事实](../../../../books/part-07-agent/79-planning.md#学习到的-transition-只能验证候选不能提交环境事实)。 |
| [Stronger Models are NOT Stronger Teachers for Instruction Tuning](https://arxiv.org/html/2411.07133v1) | 2024-11-12 | 在固定指令下反证教师自身更强就一定产生更可学的 SFT 监督；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29 可教性](../../../../books/part-04-training-system/29-sft.md#可教性还要保留原学生与真实交互基线)。 |
| [Deep Compression Autoencoder for Efficient High-Resolution Diffusion Models · v2](https://arxiv.org/html/2410.10733v2) | 2024-11-12 | 重要修订：补进 1.6B UViT 扩展档与 scaling 对照，检验 denoiser 容量及训练预算能否兑现激进空间压缩；不重复评分 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 Rate、distortion 与下游容量](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#ratedistortion-与下游容量必须联合选择)。 |

## 4. 证据与知识整合

### [Qwen2.5-Coder Series: Powerful, Diverse, Practical.](https://qwenlm.github.io/blog/qwen2.5-coder-family/)

11-12 官方原文 `Diverse` / `Model License` 表实际新增 0.5B、3B、14B、32B，每档 Base 和 Instruct；1.5B、7B 已在 [9-19 公告](https://qwenlm.github.io/blog/qwen2.5-coder/)开源，32B 当时只是预告，5.5T 与代码/文本/合成构成也已经公开。新档中 0.5B、3B 的表列长度为 32K，14B、32B 为 128K；3B 是 Qwen Research license，其余新档是 Apache 2.0。`Diverse` 的 Base 横比用 MBPP-3shot，Instruct 横比用 2024-07～11 的 LiveCodeBench；`Practical` 的 FIM 对比统一到 8K 测试输入，不能用来兑现表列 128K 质量。作者观察是各自协议内的结果，不能把 GPT-4o 对照外推到所有代码/Agent 工况，也没有给出生产吞吐、精度、并发、硬件或 SLO 实测（Not Disclosed）。这组新增影响选型，不构成新的数据训练控制实验或成本定律。

### [SSSD: Simply-Scalable Speculative Decoding](https://arxiv.org/html/2411.05894v1)

v1 §3.1 用请求内 prompt/已生成 token 与预先建好的文本后缀索引提出互补续写，主机按频次合并，再交 target 做树验证；没有另训小 LM，也不代表 index 的构建、驻留、查询和 mask 准备免费。§3.2 Table 1/Fig.2 把 batch、query 宽度和 KV 长度对验证费用的作用分开。§4.1 Fig.4 的对照给两源增量，§4.4 Fig.6 在同套定制 vLLM backend 比 AR：单 Ascend 910B4/AMD EPYC、FP16、Llama2-7B、三组各 100 prompt、平均输入约 46/1,800/3,400 token、输出最多 500。短输入的约 4 倍吞吐来自 AR batch 8 对 SSSD batch 32 的接近平均延迟工作点（该延迟按 batch/throughput 换算），不是同 batch、尾延迟或线上 SLO 改善；更长输入、前缀命中率或 kernel/带宽改变都应重测。文中也允许 FP16 出现少量 baseline 输出差异，不承诺位级确定。Ch48 已将 proposal 与 commit、每轮 accepted progress 和三类费用分开，并保留词面候选可行而需验证的分支。

### [EcoServe: Maximizing Multi-Resource Utilization with SLO Guarantees in LLM Serving](https://arxiv.org/pdf/2411.06364v1)

v1 §2.3、§3.2、§3.4 Fig.9 与 §3.5：先将 prompt 和生成队列分开，按预测长度组批、预留 KV，再把宿主未来用到的后段临时交给预计更早结束的借用者；两侧写入不得冲突，到期仍未释放就抢占借用方并暂时移出。Padding 能减少欠配但会增加等待。§4 Fig.11 的 SDO→全版对照隔离加入 KVCPipeline，§2.1/Table 2 的基础负载是 A100、OPT-13B、Alpaca/ShareGPT/BookCorpus Poisson traces（均值输入约 19/161/1,952、输出 58/338/681 token，分别 36/28/1.2 req/s）；§4 另有 OPT-175B、Llama-33B 和合成 JCT SLO，精度未披露（Not Disclosed）。单独长度预测服务器本身使用 4 块 A100，不能把作者报告的峰值服务结果当总成本，更不能把标题中的 guarantees 写成生产硬保证。不同版本或 `2504.18154` 同名方案不混合。Ch56 的 Future-state Reservation 已明确相同原语及释放、回退、公平性的限制，不加重复段。

### [Accelerating Large Language Model Training with 4D Parallelism and Memory Consumption Estimator](https://arxiv.org/html/2411.06465v1)

v1 §3 Eq.10/17/18 分别计每 GPU 模型状态与 activation，并明确公式外仍有 temporary buffers、fragmentation。§4.1 Tables 2–3 与附录 Tables 5–10：Llama 3.1 8B/70B、A100 40GB/H100 94GB，跨 TP/DP/CP/PP 和 micro-batch 检查，总计 454 次实验；预测不超过容量八成的测点中未见 OOM，不是对每个 allocator、workspace 或网络同步时序的保证。§4.2 还显示同一可行区间中吞吐取决于通信与每轮 shape，容量提前排除不能替代实跑 profile。现有 Ch36 规划器已经把静态状态、拓扑与实测校准分开；不写入 80% 为通用默认。

### [Is Your LLM Secretly a World Model of the Internet? Model-Based Planning for Web Agents](https://arxiv.org/html/2411.06559v1)

v1 §3.2、§4.2 的安全可采用范围仅是把候选状态变化留作未执行的估计，把真正状态推进留给另一道授权/执行关。§5 Table 2 的 VisualWebArena 作者对照只表明受限交互评价中比单步 reactive baseline 有增量；§6.1 Fig.4 在 100 个固定仿真评价任务上加深到 3 步反而让一种文本状态变化表示低于 reactive baseline，且 Limitations 说明该实验每任务有额外模型调用成本。模型猜测不是对真实环境的观测，也不是授权或可逆性证明；不采用真实站点操作、行动生成配方或自动执行能力。Ch79 已写明[真实环境前的推演边界](../../../../books/part-07-agent/79-planning.md#学习到的-transition-只能验证候选不能提交环境事实)（模型推演的后继不能继承成事实，隔离验证与副作用仍独立）。

### [Stronger Models are NOT Stronger Teachers for Instruction Tuning](https://arxiv.org/html/2411.07133v1)

v1 §3.2–3.3、Fig.2/Table 2：固定 instructions，在受测五个学生底座、二十个 response generator 的比较中，同家族更大的教师不总给出更强的学生。Table 2 锁定学生 Minitron-4B 和 Mix-100K 指令再换教师；Fig.3/Table 3 显示在同一教师下采样和 rejection selection 也改变收益，不宜把差别全归为教师规格。§4.4–4.5 的 CAR 把奖励与这一学生的响应似然/兼容性代理结合，值得用于预筛，不证明 proxy 的跨模型因果性或无需再训/独立验收。Ch29 既有可教性段已经保留原学生基线、同题控制及监督成本的拆分，不重复添加。

### [Deep Compression Autoencoder for Efficient High-Resolution Diffusion Models · v2](https://arxiv.org/html/2410.10733v2)

公告 replacement 确认为 v2。与 [v1 §4.3](https://arxiv.org/html/2410.10733v1#S4.SS3)定点比较：原稿已经有 UViT-S/H、把空间压缩移给 AE 的取舍和较小网络可能反退；不能把这些重新归 11-12。v2 新增 §4.3 Fig.9、Table 3 与 Appendix B 的 UViT-2B（实际 1.6B）档。ImageNet 512×512 类条件生成同一 UViT-2B：f64p1 对 f8p2 的 FID 不用 CFG 为 7.78 对 9.73、用 CFG 为 2.47 对 3.57；f32p1 的 2.30 又优于 f64p1 的 2.47。表中带 † 的 2.25 延长到 2,000K 步，不能混作等训练预算结果。§4.1 的效率 profile 是 FP16、H100（训练 PyTorch/推理 TensorRT，单步假设），3090 batch 2 另做 latency，不能外推整个生成服务。新证据巩固的是空间压缩率、latent 通道和消费网络容量需联验，优势依赖 CFG、训练预算与质量目标。Ch23 已在连续 codec 的证据链写明通道加宽有助重构却可能让下游拟合更困难，未改书。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在下列授权、可分性或历史原件条件变化时定点重开。没有待开扫的每周源。

- `SRC-TENCENT-HUNYUAN` 整体按任务范围暂停，不做替代路径、不进覆盖断言。仅在有明确恢复授权后，从[官方 Research](https://hunyuan.tencent.com/research)重开目标日对应主题。
- `SRC-OPENREVIEW` 的 `FDruZlKWUb` 按任务范围暂停，只隔离该条；同日 arXiv 独立命中 `2411.06037`，但当前未能核清它与被暂停记录是否可分，故也不作为入选、Books 或覆盖证据。只有获得明确恢复授权或提供可以确认不属于该暂停范围的具名公开记录，才定点核首公开及采用；不换路查询暂停材料。

## 6. 复核

复核者：主任务独立日级复核（非报告作者）。

结论：通过

从历史榜、Qwen 官方 RSS 和实际技术证据复核日期与 7 项判断。确认 4D 的容量估计不包含全部动态显存开销、教师主张受同指令/学生对照约束、网页推演只在授权执行之前讨论候选状态；复核 EcoServe 的临时借用与预测误差、DC-AE v2 同预算与加步数不能混作同一比较。抽查早公开排除和撤回处理，核对既有 Ch23、Ch29、Ch36、Ch48、Ch56、Ch79 的对应论点，未发现需新增写入的命题。

结构校验：`python3 -B scripts/validate_research.py --report papers/2024/11/13/README.md` 通过；`git diff --check` 及两份新文件的 `git diff --no-index --check` 无空白错误。两者不替代语义验收。
