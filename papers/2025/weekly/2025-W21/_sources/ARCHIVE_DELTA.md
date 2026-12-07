# 2025-W21 · 旧周稿具名差额

旧报告从 `git show 04ca278:papers/2025/weekly/2025-W21/README.md` 只读恢复。其窗口为 05-19～25，称为 W21 的旧事件、评分与当时 Books Frozen 不是当前合同的日期、准入或 Books 判决。对照七份已验收 Daily 的 arXiv ID 与独立非 arXiv 家族。旧稿有 114 个非 Stop arXiv 键（含 2024 原论文），41 个与 Daily 直接相同，72 个 2025 精确键交日期恢复。2024 旧论文及可能重合的后续博客沿停查边界隔离。

## 日期与检索停点

按 25/25/22 键三批调用 DataCite `client-id=arxiv.content`、`page[size]=50`，查询限定 `doi:10.48550/arxiv.<ID>`，各到返回末项。对 72 个精确 abs v1 核对唯一 `[v1]` 提交字段、登记与原始时间。用当时 arXiv 官方 14:00／20:00 美东截稿与公告日程复算北京时间，46 同日落本窗，24 最早界已在 05-26 或之后，2 项跨日。日期及原始字段见 [档案日期快照](./ARCHIVE_EXACT_DATES.json.gz)。截稿界与登记相交判断授予 arXiv 公告日期，不推出更早作者原件不存在。Peer reviewed 版或当前更正文档不代替精确 v1。对已经关掉的 24 个窗后项不重读正文。 [官方历史公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)

## W20 具名交接

W20 的七条具名交接中，`2505.11107` 与 `2505.11594` 已在已验收 Daily 复用，本节审阅其余五条。五个精确 abs v1 与各自 DataCite 的 v1 提交时刻一致，使用同一截止与公告规则去掉本地提交日误差。前四条的公告下界与元数据登记都落在 05-19 北京时间，正交残差这条落在 05-20。两网站各查五个独立的精确 ID 后停止，五份 v1 全文均可读取，05-19～21 Daily 及附件未命中这五个键。源 URL、时刻和快照摘要见 [日期快照](./ARCHIVE_EXACT_DATES.json.gz) 的 `handoff_checked_versions`。 [交接原件](../../2025-W20/_sources/PAPER_DELTA.md)

| 精确原件 | 证据、限制与 Books 判决 |
| --- | --- |
| [GuardReasoner-VL](https://arxiv.org/html/2505.11049v1) | §2.1–2.3、§3.1–3.3 与 Table 3，把图、文和图文输入下的请求与响应判定纳入训练并分开评测。Eco 变体以少 12.20%／13.56% 输出 token 换 3B／7B 平均 F1 相对下降 0.48%／1.42%。消融中单用图片训练使文本任务退步，输出 token 也不是服务延迟或部署误放行率。`2+1+2=5`，防御边界深入，仅报告该模型与人口的误判及成本。 |
| [Scaling Reasoning can Improve Factuality](https://arxiv.org/html/2505.11140v1) | §§2.1–2.2、3.2、4.1–4.2，以 Wikidata 路径约束训练 trace 并设无 KG 对照。在线推理不重新检索这些训练证据。作者六套 QA 用模型判断实体等价并报告部分近似问题重合。32B 的任何样本答对 `any@k` 随采样增加，实际多数投票 `consensus@k` 约 k=2 后转弱。已测约 2K token 平台只属两种 32B 配方。`2+1+2=5`，仅报告该人口事实性和选择器分账，评价 owner Ch66。 |
| [Visual Planning](https://arxiv.org/html/2505.11409v1) | §§2.1–2.3、3–4，以连续自回归图像表征候选状态，用环境规则反馈推进、其他有效走法和无效动作。三套格子任务分报最短参考匹配与正确前缀，误差另区分合规但非最短与违反约束。基于离散状态与规则提取，不等同真实机器人进度。`2+1+2=5`，仅报告图像计划与规则接口，规划 owner Ch79。 |
| [Improving Assembly Code Performance with LLMs via RL](https://arxiv.org/html/2505.11480v1) | §§3.1–3.3、5.1–5.3，把编译、有限用例正确和相对 `GCC -O3` 性能逐级验证，通过全部测试后速度才进入终局奖励。Table 3 稀疏奖励在该种子设置更强，Table 4 无种子时微调模型的编译与测试通过率从 96% 降到 0%。用例与单一架构环境限定结论。`2+1+2=5`，仅报告该编译优化基线依赖，reward owner Ch31。 |
| [Orthogonal Residual Updates](https://arxiv.org/html/2505.11881v1) | §3.1–3.4、Eq.3–6、算法 1／2、§4 Table 2／3。在保留旧状态加法的同时，对新写入减去沿该状态的投影。`ε > 0` 仍留径向余量，投影导数仍进入完整 Jacobian。逐 token／逐样本归约成本单独验证。Table 2 受限 ViT／ResNetV2 图片分类、验证 epoch 选择与退步切片，Table 3 不支持现成 checkpoint 无条件互换。`2+1+3=6`，因明确长期知识缺口深入。整合 `MODEL-TRANSFORMER-LAYER` Ch17。 |

## 按窗口的定点正文差额

证据仅授表中原件和对照。相近技术由各自实际增量决定是否入选。已有书稿写入沿 Daily 复用，这一批旧稿差额保留在报告。

| 精确原件 | 证据、限制与 Books 判决 |
| --- | --- |
| [Low-Rank Clone](https://arxiv.org/html/2505.12781v1) | §3.1–3.2、§4.1–4.5，低秩投影从较强老师初始化学生，并给 attention/FFN activations 加对子层监督。Table／消融把初始化和激活 clone 分开，同老师 2.5B token 的受测控制比不同模型的全量预训练对照更有归因力，FlashAttention 是否可用改变老师开销。`2+1+2=5`，仅报告该局部蒸馏方案。 |
| [FedSVD](https://arxiv.org/html/2505.12805v1) | §2.2、§3.1–3.3 把 LoRA 低秩两因子里可训练的一端与 round-level 基变化分开，减少 DP 噪声经不平衡因子相乘放大。具名 GLUE 模型、会计与客户端设置限制结论，随机固定正交初始化单列。`2+2+2=6`，仅报告该局部隐私效用对照。 |
| [TarFlow GS-Jacobi](https://arxiv.org/html/2505.12849v1) | §3.1–3.4／§4，固定点用模块内并行更新、模块间逐段推进控制依赖。图片初始化不是通用的，Img64 两模型的零起点会退化。数据集、flow block 和 iteration 截断共同决定 FID 与时间。`2+2+2=6`，仅报告有限生成实现。 |
| [Neurosymbolic Diffusion Models](https://arxiv.org/html/2505.13138v1) | §3.1–3.5／§4，在程序约束对应的可行概念赋值上训练去掩码后验，使概念能联合表达。reasoning shortcut 与 IID/OOD 及可扩展性分别度量。受测 MNIST/program 人口，无法验证任意任务程序或真实开放模型置信度。`2+1+2=5`，仅报告。 |
| [GUI grounding 自上而下合成](https://arxiv.org/pdf/2505.13227v1) | PDF §2–4、Tables 1–3，分别构造界面区域／组件结构和语言监督，分见真实 screen grounding 与完整交互效果。合成标签、模型基线与具体 Android/Web 环境要绑定，数据扩充不能认证实机权限或任务完成。`2+1+2=5`，仅报告。 |
| [LatentSeek](https://arxiv.org/html/2505.13308v1) | §2、§3.1–3.5，在单题推理时优化隐表示，使用当前模型提供更新信号，和增加 text tokens 是不同预算。另有使用正确答案的 perfect sparse reward 实验，只是 oracle 分支。Llama 3.1 8B 数学结果不许诺开放任务推理或计算收益。`2+2+2=6`，仅报告。 |
| [Thinkless](https://arxiv.org/html/2505.13379v1) | §3.1–3.2、§4.1–4.4 先蒸馏长短两种模式，再分开模式选择与具体 response 的 GRPO credit。Figure 3 标准 GRPO 会模式塌缩，1.5B 数学任务的 token 数不授端到端 latency。`2+2+2=6`，仅报告该训练 credit 划分。 |
| [CompeteSMoE](https://arxiv.org/html/2505.13380v1) | §3–5，由部分 expert 计算反馈参与选择，额外候选计算换更具任务条件的路由。理论保证只在文中可识别性与非线性假设下，Table 3 改 top-k 可见局部配置取舍。`2+2+2=6`，仅报告，未复现稀疏 kernel 或全局路由最优性。 |
| [R3](https://arxiv.org/html/2505.13388v1) | §3.1–3.5、§4，pointwise、pairwise、binary 共享显式 rubric 输入及理由输出，分报人校 trace 和 judge 分数。目标 rubric 的合成与测试迁移不能把一组人工一致性推成真实领域政策审批。`2+2+2=6`，仅报告。 |
| [MM-PRM](https://arxiv.org/html/2505.13427v1) | §3.2–3.4 和 §4–5，把 rollout 后续成功率保留为软步骤标签，消费端编排跨多步分数。软标签和 aggregator 对照保留，MC continuation 与源 policy 依赖，不能等同步骤真值。`2+1+2=5`，仅报告。 |
| [QZO](https://arxiv.org/html/2505.13430v1) | §3.2、§4.1–4.2，离散权重的训练通过量化 scale 接受连续扰动和更新，方向导数裁剪用于抑制方差。4-bit GPTQ 约 7B、2-bit AQLM 13B 分账，前 100 步峰值和真实收敛时间分开。`2+2+2=6`，仅报告。 |
| [Vittle](https://arxiv.org/html/2505.13946v1) | §3.2–3.4、§4.1–4.2，以视觉及文字表示两份 KL 声明信息瓶颈。9 种视觉扰动与清洁人口分测，主要 LLaVA 1.5/Vicuna 7B，测得鲁棒性不证任意 OOD、表示保真或攻击防护。`2+1+2=5`，仅报告。 |
| [Hallucination Tax](https://arxiv.org/html/2505.13988v1) | §3–6、Table 2，数学 RFT 除回答对错外，另测能否识别信息不足并正确拒答。10% 等规模替换的 SUM 分支有受测恢复，保可回答准确率和多个拒答基线，合成题和 PPO 实验不认证所有任务安全。`2+2+2=6`，深入边界，仅报告。 |
| [UniVG-R1](https://arxiv.org/html/2505.14231v1) | §3.2–3.4／§4.3，以冷启动的多图 CoT 再用可验证 grounding reward 与经验难度分组。同 21k 数据比较下 pure RL 弱于 CoT-SFT，后续 90k+10k 不与同数据比较混计。`2+1+2=5`，仅报告。 |
| [Visual-ARFT](https://arxiv.org/html/2505.14246v1) | §3.2／§5.1–5.2，把有无外部视觉操作和 final EM/F1 分开对照，工具成功、答案正确与底层执行权限各自验收。MAT-Coding 与 MAT-Search 用不同任务及 reward，对照限 Qwen2.5-VL，均值不能保证真实任务权限。`2+2+2=6`，仅报告。 |
| [Latent knowledge elicitation](https://arxiv.org/html/2505.14352v1) | §4–5，限定在作者知道真实隐标签的人工构建模型，检查外显与内部诊断指标。Toy success 不证普遍可检测隐瞒或真实模型的意图，不采信息提取细节。`2+1+2=5`，安全反侧深入，仅报告评测。 |
| [Distillation source matters](https://arxiv.org/html/2505.14464v1) | §2.2–2.3 和 §3–4，在共享 1.89M 查询上核老师轨迹的验证输出并同 Qwen2.5-32B 配方训练。正确轨迹仍有来源和风格差，老师产出的长度／验证后覆盖不等预算，也不能单独因果归给模型身份。`2+2+2=6`，仅报告。 |
| [Reasoning and confidence](https://arxiv.org/html/2505.14489v1) | §3–5、Tables 1/9，将答案正确率、ECE、Brier、AUROC 与答后 verbal confidence 分开。在知识类和推理类设置分别看截断/替换 reasoning，收益随任务和测试采样变化。`2+2+2=6`，`PLATFORM-EVALUATION-SYSTEM` Ch66 排序、概率与阈值已有覆盖。 |
| [Self-Braking Tuning](https://arxiv.org/html/2505.14604v1) | §2–4，将适于提前停止的可读边界写成训练监督，消融 step/token granularity、继续推理样本与停止信号阈值。7B/1.5B 数学结果中输出 token 与每题 accuracy 分账，不推真实服务 SLO。`2+1+2=5`，仅报告。 |
| [Reward Reasoning Model](https://arxiv.org/html/2505.14674v1) | §3.1–3.3／§4.4–4.7，pairwise reward 先推理后判，多候选通过比较路径把分数用于搜索。顺序、测试预算和奖励准确率与 policy 改进必须分别测，单一随机置换不等稳健奖励。`2+2+2=6`，仅报告。 |
| [RL Tango](https://arxiv.org/html/2505.15034v1) | §3.2／§4.1–4.3，交替训练生成者与 verifier。固定验证器对照与金标步骤的小型合成分析各说一件事，不能把相互提升称为新分布上 reward 永不退化。`2+2+2=6`，仅报告。 |
| [ReflAct](https://arxiv.org/html/2505.15182v1) | §3–4、§6，基于实际 state 和目标检查接续行动，将反思依赖的观测明确化。ALFWorld、ScienceWorld、Jericho 与消融的 prompt/可观察状态是边界，不能推出真实工具执行自主性。`2+1+2=5`，仅报告。 |
| [Web-Shepherd](https://arxiv.org/html/2505.15277v1) | §§4–7，目标先转换成 checklist，过程奖励按观测和动作的里程碑评分，区分 step accuracy、trajectory accuracy 与真实任务成功。WebRewardBench 与 BrowserGym 的成本来自具名 evaluator、候选和观察模态，未证权限与交易安全。`2+2+2=6`，仅报告。 |
| [When to Continue Thinking](https://arxiv.org/html/2505.15400v1) | §2／§3.1–3.4，短模式首先生成，允许在预算不足时重新进入思考，与请求开始只选一个模式有不同条件。阈值与作者模型实验决定 token/accuracy，No-Think 仍可能嵌入文字推理。`2+2+2=6`，仅报告。 |
| [TAPO](https://arxiv.org/html/2505.15692v1) | §3–4.3，训练中让外部思路同时参与 rollout 与信用分配。Figure 6 固定总 rollout 比指导人口，未获得多个可控条件之外的持出因果结论；真实推理不需要依赖同一外部指导器。`2+2+2=6`，仅报告。 |
| [Keep Security](https://arxiv.org/html/2505.15805v1) | §2.3–2.5、§3 防御结果，实际任务完成、安全性和授权范围共同测，正常文档也可能造成策略偏离。用 QMSum 构造的评价和作者标注方式限定结论。不复述攻击配置。`2+2+2=6`，安全深入，Ch72 信任边界已有覆盖。 |
| [ProxyV](https://arxiv.org/html/2505.15816v1) | §3.1–3.3，早层用少量 proxy 替代高成本视觉运算，保留完整视觉 token 后用代理引导更新，和永久删除 token 不同。Table 5 的文档 BLEU 0.7991→0.7923 保留反侧，不授信息全保、准确率普遍提升或代码已运行。`2+2+2=6`，仅报告。 |
| [FoVer](https://arxiv.org/pdf/2505.15960v1) | v1 PDF §3.1–3.2、§4.1–4.5，从可形式验证的英语步骤构建标签，独立对照自动与人工判断、早期首错及 best-of-K 的计算用量。规则标签只认证附有给定上下文的形式命题，未证明开放语言步骤正确。`2+2+2=6`，仅报告。 |
| [Local Routing Consistency](https://arxiv.org/html/2505.16056v1) | §§2.3–5，区分可后验选择 best resident experts 的 SRP 和模拟每段 cache best hit 的 SCH。稀疏度相近的 checkpoint 也有跨域差，局部命中率不能代端到端 PCIe/offload 延迟。`2+2+2=6`，`INFER-SCHEDULING` Ch56 的请求 locality 与 expert placement 分账已有覆盖。 |
| [LLM Retraction](https://arxiv.org/html/2505.16170v1) | §§3–7，分别测检测到矛盾、继续生成与明确承认错误。受控内部诊断影响终止或按评价定义的 retraction，但不证用户可依赖内在 truth meter，模型特定标签也受基座限制。`2+1+2=5`，仅报告。 |
| [QuickVideo](https://arxiv.org/html/2505.16175v1) | §3.1–3.3、§4.1–4.3、Appendix A，CPU 并行按可解码间隔读取视频，GPU 以组式 prefill 和近似 KV 选择流水。短视频、稀疏帧采样和长视频的反侧各异，20 秒只是指定 Qwen2.5-VL-7B 流水的大段视频结果。`2+2+2=6`，仅报告。 |
| [VLM-R3](https://arxiv.org/html/2505.16192v1) | §§3.1–3.3、§4.4–4.5，动态 region tool 查询使新图证改变后续轨迹，区分原有视觉信息、迭代观察和 RL 的训练状态。公开多模态榜与区域定位准确、实际工具权限各自验。`2+1+2=5`，仅报告。 |
| [AudioTrust](https://arxiv.org/html/2505.16211v1) | §§2–7 的高层数据与防御结果，将音频模型的多个风险人口按 modality、可观察输出与判别目标分开。直接套文本指标无法认证音频落地，单一音频数据或代理评判仍不能确认实际隐私和信任。`2+1+2=5`，安全域深入，仅报告。 |
| [SpatialScore](https://arxiv.org/html/2505.17012v1) | §§3–4，分认多视图评价与空间工具面，Plan-Execute 与 ReAct 有不同工具预算。保几何/尺度误差和跨 benchmark 迁移区别，未经证实的版本、空间能力排行榜和不受控调用不作为落地结论。`2+1+2=5`，仅报告。 |

## 关闭与隔离

- `2505.12650`、`2505.15047`、`2505.16938` 的目标是原子结构、科学假设和实验应用，从完整题摘可见，AI for Science 按 ROADMAP 暂缓。
- `2505.14395` 的可测结果来自把已有任务变成交互式 proxy 的任务完成率，细分资源语言后误差还包含指令跟随及轮次数。可作为该评测配置的参考，当前找到的实验不足以独立改变书中的跨语言评价或数据生成取舍。
- `2505.14460` 的学习排序、质量 score 与图像数据对照是狭窄无参考图像 IQA 用例。同等排序监督的独立机制变化缺证，本文具名评价作范围排除。
- `2505.15929` PhyX 已由原 Daily 具名区分 benchmark 样本和 physics-grounded 推理，没有独立改判依据。 [原 Daily 来源](../../../05/_sources/daily-20250524/SOURCES.md)
- `2505.14766`、`2505.15865` 的 arXiv 界各跨两日，原报告资料未找到同版可判一日的公告。前者的时序领域用例也暂无新增通用机制采用。后者只在取得官方 v1 公告或同期正文时重开。
- `2505.14683` BAGEL 已有原 Daily 的实质冲突保留，author README 日期级说明、issue 可见及 arXiv 并不能给同族首稿唯一日期并分离后续纠错。继续占位等精确版本和日期依据。 [原截至](../../../05/22/README.md#5-缺口与下一步)
- `2505.14534` 与旧稿 Google May 目录的未定同源跟进，保持可能撞到现有 Google 指定停查的隔离。用户未解除前不核其身份或替代来源。腾讯混元整源及相关可能替代材料保持停止。
- `2505.15656` 的成果集中于非授权数据取得，`2505.16186` 涉及受限风险任务的构造，`2505.16916` 的攻击路径与防御耦合。本报告未采用操作机制，保原档的风险路由。若后续有可切分的独立防御结论，再通过对应防御原件定点判断。
- `2505.16864` 原型实际主证依赖受停查材料，沿 Stop 隔离。
- `Teaching Models to Lie` 仍是旧索引未唯一辨认的非 canonical 标签。不存在可引用的精确材料，也无已取得的可采用独立增量；按旧账保留身份限制，缺同一作者可核原件再重开。
