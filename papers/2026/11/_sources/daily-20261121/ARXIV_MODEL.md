# 2026-11-21 Daily：模型与训练主题原始证据

检查 2026-11-21 14:08–14:18（北京时间），归窗仅为 2026-11-20。覆盖预测/表示、基础架构、预训练、后训练/蒸馏与模型侧生成、评价；和其他主题交叠按精确 arXiv ID 交接。未审实验运行或复现。

## 查询与停止边界

- [arXiv Atom 主题查询](https://export.arxiv.org/api/query?search_query=%28cat%3Acs.CL%20OR%20cat%3Acs.LG%20OR%20cat%3Acs.AI%29%20AND%20%28ti%3A%22language%20model%22%20OR%20ti%3A%22post-training%22%20OR%20ti%3A%22pretraining%22%20OR%20ti%3A%22Transformer%22%20OR%20ti%3A%22finetuning%22%20OR%20ti%3A%22fine-tuning%22%20OR%20ti%3A%22distillation%22%20OR%20ti%3A%22mixture%20of%20experts%22%29%20AND%20submittedDate%3A%5B202611181901%20TO%20202611191900%5D&start=0&max_results=100)回 63/63，first page 即停止；时间参数只定位普通公告批次的提交候选，不负责日归属。衔接 [CL Fri 20](https://arxiv.org/list/cs.CL/recent?skip=0&show=2000) 与 [LG Fri 20](https://arxiv.org/list/cs.LG/pastweek?skip=0&show=2000) 的相关标题导航，末尾跨下一日期即停；模型侧跨类相邻两项（26627/26629）从公开精确题摘补核。宽导航没有变成逐条 Methods 审阅队列。
- 真正拟入选者读原始完整题摘，然后在独立校准后核对下列具体最小证据。不以主题相似、机构、分数或资料是否易读替代准入。交叉发现但已交其他域的 [26361](https://arxiv.org/abs/2611.26361v1)、[26617](https://arxiv.org/abs/2611.26617v1)不重复计数。已有安全题名线索如 25086、26117 仅作为不进入侵入性/攻击材料的边界；不取正文、实现或数字。
- 明确排除：[25703v1](https://arxiv.org/abs/2611.25703v1) 完整题摘的城市地理语料外推和位置 token 实验仅支持地理编码问题，未给当前主线的新基础表示机制；[26235](https://arxiv.org/abs/2611.26235) 标题明确是材料熔池预测，按 AI for Science 暂缓；[25970v1](https://arxiv.org/abs/2611.25970v1) 完整题摘的主要贡献是人类阅读时间拟合，未改模型运行或学习解释。范围外不因提交快照的日期强行复核所有公开渠道。普通主题导航未包含的其他类目不作逐篇完成声明。

## 正文日期

按 [arXiv 官方公告与发号规则](https://info.arxiv.org/help/availability.html#announcement-schedule)，目标批次 11-18 19:00Z 至 11-19 19:00Z，最早 11-20 01:00Z，即北京时间 11-20 09:00。官方 v1 页面与精确 DOI 的唯一 `Submitted/v1` 值一致，登记方 `arxiv.content`、状态 `findable`、版本 1；所有下列登记上界都在同一本地日期。未将 `created`、提交、登记上界或搜索发现时间当作真实公告时刻，也不把这个推断当全球首次的证明。没有据其他来源扩大日期窗口。

| exact v1 | Submitted UTC | registered 上界 UTC | 对应 Stable Node |
| --- | --- | --- | --- |
| [25069](https://arxiv.org/abs/2611.25069v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.25069) | `2026-11-18T19:12:00Z` | `2026-11-20T05:07:44.000Z` | `TRAIN-SFT` |
| [25135](https://arxiv.org/abs/2611.25135v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.25135) | `2026-11-18T20:15:18Z` | `2026-11-20T05:09:23.000Z` | `TRAIN-RLHF` |
| [25430](https://arxiv.org/abs/2611.25430v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.25430) | `2026-11-19T03:12:07Z` | `2026-11-20T05:16:48.000Z` | `TRAIN-LORA` |
| [25597](https://arxiv.org/abs/2611.25597v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.25597) | `2026-11-19T06:44:35Z` | `2026-11-20T05:21:05.000Z` | `TRAIN-RLHF` |
| [25780](https://arxiv.org/abs/2611.25780v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.25780) | `2026-11-19T09:11:52Z` | `2026-11-20T05:25:42.000Z` | `MODEL-MOE` |
| [25895](https://arxiv.org/abs/2611.25895v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.25895) | `2026-11-19T10:47:26Z` | `2026-11-20T05:28:37.000Z` | `MULTIMODAL-GENERATIVE-PARADIGMS` |
| [26275](https://arxiv.org/abs/2611.26275v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.26275) | `2026-11-19T15:40:24Z` | `2026-11-20T05:38:11.000Z` | `MULTIMODAL-GENERATIVE-PARADIGMS` |
| [26437](https://arxiv.org/abs/2611.26437v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.26437) | `2026-11-19T17:12:34Z` | `2026-11-20T05:42:17.000Z` | `TRAIN-PRETRAINING` |
| [26509](https://arxiv.org/abs/2611.26509v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.26509) | `2026-11-19T17:56:44Z` | `2026-11-20T05:44:08.000Z` | `MODEL-DECODER-ONLY` |
| [26510](https://arxiv.org/abs/2611.26510v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.26510) | `2026-11-19T17:57:59Z` | `2026-11-20T05:44:09.000Z` | `TRAIN-SFT` |
| [26538](https://arxiv.org/abs/2611.26538v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.26538) | `2026-11-19T18:16:40Z` | `2026-11-20T05:44:52.000Z` | `PLATFORM-EVALUATION-SYSTEM` |
| [26584](https://arxiv.org/abs/2611.26584v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.26584) | `2026-11-19T18:43:56Z` | `2026-11-20T05:46:00.000Z` | `WORLDVIEW-REPRESENTATION` |
| [26627](https://arxiv.org/abs/2611.26627v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.26627) | `2026-11-19T18:59:53Z` | `2026-11-20T05:47:05.000Z` | `MULTIMODAL-GENERATIVE-PARADIGMS` |
| [26629](https://arxiv.org/abs/2611.26629v1) · [DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.26629) | `2026-11-19T18:59:57Z` | `2026-11-20T05:47:08.000Z` | `MULTIMODAL-GENERATIVE-PARADIGMS` |

## 作用范围与证据

### [VisAlloc: Allocating Visual Supervision for On-Policy Self-Distillation](https://arxiv.org/html/2611.25069v1)

§3 为同一个 student response 分别读正负 EMA teacher，两者差值决定分配，正教师才是监督方向；按本批权重预算重分配而不是制造额外梯度总预算。§4/表 1 和附录 C 表 4：4B/9B 对 matched Vision-OPD，主张小于一分的平均受益和负项；正负 crop 不一定只差目标证据，筛后样本与附带 gate 不能分配成完全独立的因果效果。

### [Calibrated Decision Rewards: Training Language Models with a Judge That Knows How Sure It Is](https://arxiv.org/html/2611.25135v1)

作者按题划校准集、测试集，在 Qwen3-1.7B 的 100 步 GRPO 对照随机、答案键、同底座 softmax；主对照的候选概率要做次序处理和标签校准，高置信风险按域而变。结果向精确答案奖靠近并比随机奖励有更大增益，但同底座两种 judge 的政策优劣未决，表现/奖励准确/令牌长度的变化不能合为一个原因。

### [Interference Bounds and Merge-Aware Training Dynamics for Composable Fine-Tuned Models](https://arxiv.org/html/2611.25430v1)

§3–5 指定相同任务向量的局部曲率度量，signed alignment 与曲率 overlap 是二次分支；带正则结果对原任务不驻定，梯度一阶项必须显式留下。§6 exact non-quadratic 对照在强罚项出现主导的 first-order residual；Transformer 数据只给三 seed 关联，不授预测性优于简单位移。

### [Decision-Focused Reinforcement Learning for LLM Post-Training](https://arxiv.org/html/2611.25597v1)

方法将条件参数预测送入优化器，实际参数揭示后按 regret 定义训练回报；随机是否调用高成本精确解提供近似回报的期望校正，非任意将 heuristic reward 直接代入。合成对照的资源收益依求解器与验证问题，库存数据与精确参照的改善不能归纳为更准确预测或更优策略跨域。

### [RouteVerify: Routing Interventions for Step-Level Verification in Mixture-of-Experts Models](https://arxiv.org/html/2611.25780v1)

读 §4–8 的固定 receiver、正确/错误源的配对差与 post-MoE residual 正参照。使用同范数随机控制能消去纯幅度解释，但不能证明交换后所有输入自然；八模型可探针而九模型可因交换移动，只有极少数路由移动同 donor 正误同向，证明这三个问题不能合并，仍不排除未测位置上的中介。

### [One Schedule Does Not Fit All: Adaptive Inference Schedules for Diffusion Language Models](https://arxiv.org/html/2611.25895v1)

§3–4 试验把校准 index 配对抽样、guardrails 与效用设分别最大统计量，超一边都不可采；理论只在所需 bootstrap 正则性/候选库给定的条件下。§5 试 ELF 与 LLaDA 家族，fresh seed 单独检查所选方案，设计中 candidate 数、完整日程和时间网格固定；随机网格与仅效用版本有退化反例。步数不能代理计算、时延或运维观测。

### [dLoop: Looped Diffusion Language Models via Recurrent Latent Refinement](https://arxiv.org/html/2611.26275v1)

Method 三段架构将固定中间层在同一 masked state 反复更新，用多深度 SFT 训练；表 1 对同 LLaDA 族任务用按层计算折算的 TPF。附录测时与 TPF 区分，额外层则不是免费计算；早提交错误的改进主要见于被选中较慢的验证集轨迹，未闭合到任意 checkpoint 或生产服务。

### [Asuka-FM: A System-Architectural Co-Design Framework for Efficient Text-to-Image Pretraining on Consumer Hardware](https://arxiv.org/html/2611.26437v1)

核心采用固定张量形状配位置信号保视角，原方案的 shape bucketing 可触发重新特化；原训练还同时引入预缓存/流式载入、稀疏混合及像素适配。方法和训练消融只支撑本配方下瓶颈归类与工况成本，不用成本估算替其他模型节省，不拿整组比较归因于单个形状变化。

### [GLiDE: A Fast, Calibrated Decision Model Distilled from Reasoning Teachers](https://arxiv.org/html/2611.26509v1)

§2–3 用固定有限编码选项，完整注意力读双向，DeltaNet 不改为双向；同一位置 readout 用多教师概率/真实标签逐阶段监督。§4–5 表 3 的 mask 与 soft-target 对照只用单训练种子；隐集和校准结果说明同配置取舍，闭集模型不是开放任务可替代的证据，不采用社区榜单近似运行能力。

### [AutoMaster: Autonomous Post-Training by Making the Same Model a Better Teacher](https://arxiv.org/html/2611.26510v1)

§3 的内循环提出指导并 pilot，§4 同训练集大小、底模/teacher、题池和 SFT 设置比较；图 4 把技能生成与示范筛选分开，图 6 固定轨迹/监督目标而改变训练输入是否保留技能，评价时不给技能。额外的轨迹分析、pilot、生成和多次从初始模型 SFT 是全部预算；改进局限三类任务与两个模型规模。

### [LLM GerryMandering: Separating Interactions from Additive Effects in LLM Audits](https://arxiv.org/html/2611.26538v1)

§3 additive residual 与以已有可加基线条件构造的共同检验明确不同于 shuffle 原值。§5 真实受测数据是具有已知属性设计的合成人口；反事实 quartets 可复核部分交互，也找到低样本筛选漏项。§7/附录 C 的区间、方向和 rounding 反例限制量表因果解读；不对真实人口、所有身份组合或其他测试制式认证。

### [Represented but misread: Post-training changes how language models read out what they represent](https://arxiv.org/html/2611.26584v1)

§2.4 保持 raw prompt 的 base/后训同文本配对，敏感度用排序而不是类别阈值，先验改变需单独度量。§2.7/3.4 的拼接与 patch 受旋转/层/位置和有中间版本模型限制，移植输出差异不是原网络的唯一自然机制。§3.6 可复核否定句与私有德文语料不是同事实任务；§3.7 同配方训练信号在新闻/课本改进但聊天反转。

### [RL Post-Training in Diffusion Transformers Is Activation Steering](https://arxiv.org/html/2611.26627v1)

读 §3.2/3.3、§4.1–4.6 和 §5 的注意力通路干预，以及补充表 S1/S2 的不同训练费用。六图像模型共享配对提示和初始噪声、以相对基座的内部奖励对照；视频为两模型。固定向量仍按 sampler 步段/条件路/层分配，不能读成全程一个 offset。Fitting 有目标模型生成和教师 velocity 成本；在线 0 初始化 Flow-GRPO 是另一实验，仅 SD3.5-M 两个奖励。匹配的低秩适配器与 DreamBooth 对照说明监督改变不一定能同样被替代；偏好奖励下多样性下降也被重现。

### [Posterior Matching Distillation](https://arxiv.org/html/2611.26629v1)

倾斜均值识别的关键是同一 noisy state 的邻域条件和总体极限；Gaussian identity 将对应教师目标变成移位查询，不会在有限点上自动证明唯一性。§4 主比较是 SDXL / FLUX.2 [klein] 4B，作者训练报告 8×L40/2,000 student updates/每 noisy state 4 draws。四步 FID 与 PartiPrompts 多样性是不同指标；受限协议下领先不能签跨画质尺度和推理硬件的速度保证。

## 低分关闭与跨域交接

- [CaRR 25763v1](https://arxiv.org/abs/2611.25763v1) / [精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.25763)：`Submitted=v1 2026-11-19T09:03:43Z`，`registered=2026-11-20T05:25:16.000Z`，`arxiv.content`/`findable`/`version=1`，官方历史唯一 v1；公告落窗。全题摘核实在 ME-DLM 的既有调度步重填、按任务校验从同轨迹恢复。局部编辑正确性与格式补救有增量，但未给跨 checkpoint 的提交语义或后处理净成本，1+1+2=4 关闭，不再开完整 Methods。
- [FrontierReplay 26020v1](https://arxiv.org/abs/2611.26020v1) 是同主题首屏交集，精确日期与机制由系统切片在[同一证据条](./ARXIV_OTHER.md#frontierreplay-split-free-exact-prefix-caching-for-hybrid-language-models--261126020v1)核验；唯一 ID 只计一次。

## 首发关系保留：Beam

[Beam Model Technical Report 的 arXiv 精确 v1](https://arxiv.org/abs/2611.26358v1)与[精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.26358)同为 `Submitted=2026-11-19T16:28:23Z`、`registered=2026-11-20T05:40:16.000Z`、findable/v1/arxiv.content，arXiv 公告日合格。定点查 [10-05 作者首发公告](https://reflection.ai/blog/introducing-beam)、[10-16 权重公告](https://reflection.ai/blog/beam-is-available)、[官方模型卡](https://huggingface.co/reflection/Beam-1.0-501B-A23B)与[作者站现有同题 PDF](https://reflection.ai/documents/beam-model-tech-report)。10-05 已公开模型、长上下文与训练规模；10-16 权重与独立 Safety Report 不是同一材料。早 11 月能力技术 PDF 的二手检索线索不能找到可复核的当时版本；直接打开该聚合条目只返回旧预告快照。作者站现在的文件 HTTP `Last-Modified=2026-11-21T01:33:45Z`，与 arXiv PDF 字节不同；现有导航或替换时刻不能证明更早文件的正文与首次时间。只核了 arXiv §3 受限的非安全训练披露；不能判官方公开增量具体哪一项首次落窗。接受带可信日期和可核版本的早期作者 PDF、正式公告/存档，或可比对的同一章节变更记录；届时仅重开该家族的首公开/重要修订资格。不收安全技术细节、该报告的 headline 数字、已知旧版本指标，不计正面候选、评分、Books 或覆盖结论。
