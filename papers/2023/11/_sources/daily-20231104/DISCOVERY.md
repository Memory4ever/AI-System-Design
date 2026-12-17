# 2023-11-04 来源发现与首批拟准入

北京时间窗口 `2023-11-03`，即 UTC `[2023-11-02T16:00:00Z, 2023-11-03T16:00:00Z)`。检查始于 `2026-12-11T11:40:00+08:00`。作者不签 §6；首批发现单独交独立校准。

## 公告依据与筛选范围

- [同期 cs/new 回放](https://web.archive.org/web/20231103153506id_/https://arxiv.org/list/cs/new) gzip 解出 1,197,575 bytes，SHA-256 `d7d1425e2ad8234aac6a0c36c3687abf4323def903e8e61f4f5725edf0a98954`；`announced Fri, 3 Nov 23`、一页 605，末 #605 和 `</html>` 均在。按该页每分区第一个 `<dt>`：New #1–346、Cross #347–383、Replacement #384–605。前后 [CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20231102&to=20231104&output=json&filter=statuscode:200) 供恢复；[11-03 00:16:08Z](https://web.archive.org/web/20231103001608id_/https://arxiv.org/list/cs/new) 的实体仍显示 11-02 旧榜（510），不视作实际新榜上线时刻或否定后续回放。美东周四 `20:00 EDT` 是北京 11-03 08:00 名义锚，窗口归属靠同期 11-03 新榜，不要求精确上线分钟。
- 主题限 `cs.CL/LG/AI/DC` 模型架构、ICL、数据/训练、推理、GPU 并行；`cs.CV/RO` 多模态表示、生成和行动；`cs.AR/PL/OS/PF` kernel、执行；`cs.IR/MA` 检索、Agent、记忆。当前题名查询 `language model|vision.language|transformer|reasoning|agent|quantiz|GPU|diffusion|multimodal|in.context|attention|retrieval|foundation|context window|accelerat|sparse|prompt|zero.shot|tokeniz|distill|peft|world model|inference|continual|out.of.distribution` 加同义词及有界标题浏览。题名明确的领域范围外关闭；模糊与可能相关读完整摘要；不把 605 行等量送审。带安全信号只作非操作性范围和防御抽核。

## 首批供独立校准

| 榜位与原件 | 暂判 | 可核准入的具体增量 |
| --- | --- | --- |
| #270 [FlashDecoding++](https://arxiv.org/abs/2311.01282v1) | 拟入选，推理深审 | 用各块共享的固定参考值移位，避免先同步求实际行最大值，又单独处理小形状 GEMM 双缓冲、按形状/硬件选数据流。将 fused attention 和引擎总吞吐分开；验证数值范围、fallback 和同卡/同 batch/输入输出长度；不把摘要最大倍数当可比结论。 |
| #67 [Pretraining Data Mixtures Enable Narrow Model Selection](https://arxiv.org/abs/2311.00871v1) | 拟入选，组合泛化证据 | 用受控函数家族训练混合，区分 ICL 的家族选择和模型内拟合；对未覆盖家族/函数显式失败，不能由合成函数实验外推所有真实语言模型。核比较的 oracle 与新任务划分。 |
| #81 [RoboVQA](https://arxiv.org/abs/2311.00899v1) | 同核心早公开，v1 差额单列 | [8 月公开 RoboPlan 正文](#robovqa-公开早稿和具名差额)已有混合采集与干预；arXiv 原榜、确切 v1 与 DataCite 只证明北京 11-03 的此次公告。后续 workshop 稿已有 v1 关键证据，历史公开时钟未落实，不入正文候选。 |
| #98 [Bridging the Gap: Classifier-Free Guidance](https://arxiv.org/abs/2311.00938v1) | 拟入选 | 不只推理后调 guidance scale，训练直接对齐实际用到的组合方向。核 CIFAR-10 指标、步数/conditioning 对照、Stable Diffusion 是初探还是同质量测量；不从一个模型说适用全部 sampler。 |
| #85 [Self-Influence Guided Data Reweighting](https://arxiv.org/abs/2311.00913v1) | 拟入选 | 从等权预训练改为模型估计的样本影响再给权重，可能改变重复/新颖样本的投入；须核分数依赖基模型、打分成本以及等训练 token 对照，不将自影响值等同数据质量。 |
| #278 [AWEQ](https://arxiv.org/abs/2311.01305v1) | 拟入选；核相邻方案 | 以通道缩放迁移激活量化误差压力，且声称另校偏差；与已有 SmoothQuant/等化工作重叠，必须确认实际可核的新消融及 W8A8/低 bit 条件，不把继承机制全算新。 |
| #300 [GPT-4V as Generalist Evaluator](https://arxiv.org/abs/2311.01361v1) | 拟入选 | 同一评价器分绝对分与成对比较，报告不同视觉任务和复杂推断/清晰度局限；核短样本、同一模型的自偏好、顺序影响与人工一致性，而非直接说可以替人工。 |
| #61 `2311.00859`、#144 `2311.01011` | 高信号安全排除 | 不收攻击设计、数据、复现和步骤。只可独立抽核有无可分离、不依赖转授攻击细节的防御/评估约束。 |
| #25 `2311.00768`、#59 `2311.00855` | 代表范围排除 | 医疗特征编码与流行病领域策略分别按 ROADMAP 范围排除，不转述危险生物细节。 |
| #18 [WTaG](https://arxiv.org/abs/2311.00738v1) | 代表性边界搁置 | 已读题摘，单活动具身指导数据未自动构成通用新能力；候选与否取决于对何时指导/说什么的决策评估能否分离错误来源，继续定点核，不用主题相似排除。 |

## 精确停点

以下是首轮记录；后续证据、当前可提交范围和恢复点以[本次交接与剩余覆盖](#本次交接与剩余覆盖)为准。

- 已读完整摘要、待后批准入的原件：#19 `2311.00739` 弱监督函数生成但要区分可执行/有效特征；#63 `2311.00863` 独立子回路先形成再耦合、训练并非突变，核尺度和因果施加；#100 `2311.00941` 稀步 SDE 非高斯及多成分转移；#165 `2311.01041` 外部知识范围与拒答优先核选择性评估；#182 `2311.01070` 稀有语言专用专家叠加教师蒸馏，核基线质量与启用参数；#212 `2311.01152` 等价改写一致性预测 QA 的边界；#222 `2311.01173` SQL schema 组合召回，生成描述仅做检索提示，不当可执行 schema；#279 `2311.01307` 检索、尺度、问法影响事实一致性；#315 `2311.01410` 编辑后的偏差恢复，核定理前提而非 SDE 通则；#344 `2311.01460` 隐状态蒸馏与显式长链效率取舍。#88 `2311.00919` 仅允许非操作性隐私防御及通用证据判断。
- 修订先定位 #448 SIESTA、#451 CAMEL、#463 GPT-2 Greater-than、#473 OCL、#474 UniControl、#483 LLM/World Model、#501 AVIS、#517 VoxPoser、#521 EDICT、#563 EMO、#568 QUIK、#584 distraction mitigation；日期与精确父子版本仍未处理，不按版号或摘要判断主要修订。
- Google 当日博客具名 [scalable text clustering](https://research.google/blog/2023/11/) 与 DeepMind RoboVQA 落库关系待查；DeepSeek-Coder/Z.ai 已取得本窗两侧的主干网页，下一步以具体 PR/公开事件及差分判实际新增；Seed `US` 版本有实体，需按本窗 +08:00 筛查、记录缺一条。其余当日来源照合同继续。混元保持暂停，不用 Catchup、不改课件/索引。

## 确定的原件进度

- FlashDecoding++ [v1 §3–6](https://arxiv.org/html/2311.01282v1)：`QK` 分块可用固定参考偏移并行累积，但保留最终归约；任一 logit 越过工作范围时，所属向量取消并转回同步方案重算。Figure 5 的分布基于作者样本，不能当线上 fallback 率。§5 对每组 N/K 形状和设备离线定阈值，运行时选择 GEMV/小矩阵与其他实现，不是在线调优不要成本。§6 Tesla A100/RTX3090 与 MI210/RX7900XTX 的各设备对照分开；AMD 只有 HF 基线，NVIDIA 图存在因无法运行而空白的格。正文 `1.37x` 是 A100 对 FlashDecoding 的子集标记，和跨模型最大值、对 vLLM 均值不能混用；输入/输出长度、dtype、batch、并发和 SLO 要分实际披露、图注与 `Not Disclosed`，不能将硬件表或模型上限变成测试协议。
- #67 [确版 PDF](https://arxiv.org/pdf/2311.00871v1)自身显示 November 3, 2023；实验 HTML 的作者日期宏被重渲染成未来日期，不用该动态字段。§3 图 2 用稀疏/稠密线性单分布与混合分布作对照，混合训练在同支持内接近该家族参考回归，单一训练族移到另族会退化；§4 图 5–6 显示函数族凸组合，以及训练频率尾部从稀见到近 OOD 的退化；§5 的离散 token 尝试未能有效优化，不能声称从连续合成实验证明实际 LLM 普遍失败或成功。Books 目前 `WORLDVIEW-LLM-INTELLIGENCE` 的数据支持处待与「选择家族 vs 沿家族拟合」对照。
- #98 [确版 §2、§3.1/3.2](https://arxiv.org/html/2311.00938v1)：新损失训练时两分支都参与，直接优化采样使用的非凸引导组合，单 batch 有额外计算；CIFAR-10/ DDIM 图 2 比较不同采样步和 guidance 值，标准分支调了 batch，不是端到端等预算复现。Stable Diffusion v1.4 仅定性图片，并明列 `w=2` 失败例；不能称替代 CFG 所有场景或 15.62% 运行加速。
- RoboVQA v1 提交 `2023-11-01T23:40:07Z`（周三 19:40 EDT，过 14:00），官方最早 `2023-11-03T00:00Z`，[DataCite](https://api.datacite.org/dois/10.48550/arxiv.2311.00899) `arxiv.content/findable`、`registered=2023-11-03T01:17:45.000Z` 与同期榜限定 arXiv 公告为北京时间 11-03。项目站 [11-03 07:10:03Z 捕获](https://web.archive.org/web/20231103071003id_/https://robovqa.github.io/) 作为同期发布恢复入口，仍需核旧 DeepMind 11-01 的同版正文（当前目录日期不证明首发）。[v1 §IV-B](https://arxiv.org/html/2311.00899v1)的 46% 来自离线 100 episodes/854 planning steps 的认知干预对照，不是 live 完全自主任务成功率；live 的人操控与低层自动控制是不同人口/条件。§V-B/IX-C 的混合采集须按成本/数据量识别不同对照，视频帧数量变化也是独立证据。
- 依确版官方历史定位 Replacement：#448 SIESTA `2303.10725v3`、#451 CAMEL `2303.17760v2`、#463 GPT-2 Greater-than `2305.00586v5`、#473 OCL `2305.09253v2`、#474 UniControl `2305.11147v3`、#483 LLM/World Model `2305.14909v2`、#501 AVIS `2306.08129v3`、#517 VoxPoser `2307.05973v2`、#521 EDICT `2307.10829v5`、#563 EMO `2310.04691v3`、#568 QUIK `2310.09259v2`、#584 distraction mitigation `2310.17490v2`。逐篇对父版机制/表格仍待做，不以摘要版本史当已处理。
- [DeepSeek-Coder 本窗主干](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-11-02&until=2023-11-04)有 17 条 Git 时钟，包括 demo 代码和依赖文档，老模型不重算权重首发。[公开 HumanEval issue #5](https://github.com/deepseek-ai/DeepSeek-Coder/issues/5)首帖 UTC `11-02T19:14:26Z` 为本窗，涉及 33B Base 的独立重跑和作者分数差异；定点核参考配置、复跑证据及本窗回复，不把北京 11-04 的固定输出评分补成首帖结论。[ChatGLM3 本窗主干](https://github.com/zai-org/ChatGLM3/commits/main/?since=2023-11-02&until=2023-11-04)7 条 Git 时钟；[#151](https://github.com/zai-org/ChatGLM3/pull/151)公开提案 `11-03T05:00:52Z`，是独立于次日合并的审阅事件；[开帖 head 的首父 0ea4b117](https://github.com/zai-org/ChatGLM3/commit/0ea4b11716abe23fb3a1b1bde716499692c103da)在开帖树内，不是开帖后的差分；只核 opened base→head，不倒填合并改动。#153 本窗公开外部 TPU README 提案而非端到端对照，需确认第三方项目本窗已发生的部署事件和指标证据再处置。
- Seed `US` 取得 11 个实体，按 `PublishDate` 转北京时间没有本窗行，`total=12` 且无下页；缺 1 条须记录。OpenAI RSS 和 Google Blog 原件已取，本日逐日期/实体统计及其余机构检查继续。

## 确版差分与独立复核入口

- #85 [PRESENCE v1](https://arxiv.org/html/2311.00913v1) §5、Algorithm 2 用部分层的逐 microbatch 梯度范数加权，软最大值的温度可换方向，因此不是全数据离线筛除或「分数即数据质量」。mT5-base/large、mC4 的主对照和 §6.2 mT5-base 200K 步短跑分开；§6.3 表 5 反例是 TyDi QA 零样本两段 46.47 低于等步骤基线 49.09，不能宣称两段处处占优。审阅应区分新增范数/加权开销、策略与 corpus，未证等时或各规模都有效。拟 2 + 2 + 2 = 6。
- #278 [AWEQ v1](https://arxiv.org/html/2311.01305v1) §3.2 的权重/激活反向缩放不是独占机制；有新证据的是 §3.3 校准均值的近似补偿与 OPT-175B W8A8 表 4 的交叉消融。ARC-e 无 AWE 时从 48.26% 到 48.22%，已加 AWE 时从 70.02% 到 70.29%；主要差距来自 AWE 而非 BC。基线没有同协议 SmoothQuant，旧机制不重获新颖性；用 A800 80GB 试准确率不证明生产速度。拟 2 + 1 + 2 = 5，仅讨论可取的消融边界。
- #300 [GPT-4V judge v1](https://arxiv.org/html/2311.01361v1) §5 表 7 把交换后仍选同一输出与偏好首/末位置分列。作者报图到文 n=100 的 92% 一致，文到图 n=70 的 51.5%；两个方向偏差近似不能替代逐例一致，也不从表的百分比推断原始票数。清晰度与特定知识案例不是可量化普遍失败率，不从有限人评替代审校。拟 2 + 2 + 2 = 6。
- #568 [QUIK v1](https://arxiv.org/html/2310.09259v1) → [v2](https://arxiv.org/html/2310.09259v2) **重要修订拟准入**。固定高精 outlier 列、低比特基底、v1 图 6 的 RTX3090 对照并非本窗发明。v2 §4.2 新将单 batch 2048 token 的 prefill 拆出峰值显存表 6 与图 8 开销，图 9 明确 Falcon-180B 的 FP16 分母只能用单 block 估计：压缩后全模型 542 token/s 与全精度端到端速度比不是同一证据。§4.3 表 7 在 LLaMA2-70B 把 down-projection 从 8 bit 改为 4 bit 时 WikiText2 PPL 3.74 → 6.91（FP16 3.20），表 8 是另一条改变 outlier 数与相应 down-proj 数的对照。可采用低 bit 比例、数值例外和总成本须共同验收，不给 decode/在线 SLO 或通用精度保证。下一步独立核父版同表/图和 `INFER-TENSORRT-LLM` 的混合精度执行论点，不写共享 Books。
- #463 [Greater-than v4](https://arxiv.org/html/2305.00586v4) → [v5](https://arxiv.org/html/2305.00586v5)：§3.2 图 5 新旧图文件相对名相同、图注是排版变化，支持 72.7% 与反置 −36.6% 的正文都有；未见上述路径替换结果新增，不把作图/引用变化当新因果证据。仅基于原文差分，不声称精确图像像素相同；送独立高信号排除。
- #448 [SIESTA v2](https://arxiv.org/html/2303.10725v2) → [v3](https://arxiv.org/html/2303.10725v3)：核对 §6.2 原句，A5000 900 类 8.1/2.4/1.9 小时及 DeepSpeed 同设备 GFLOPS 已在 v2；脚注由 1 变 2 不是新实测。该理由下不收重复结果；若 ResNet/大 backbone 或基线表的定点差分给出独立证据则另判，不从本条排除整篇修订。
- #81 同窗项目 HTML 真实指向匿名 `assets/anon_roboplan.pdf`，不是当前项目页链接的 arXiv。现存[匿名 CoRL 稿](https://anonymous-robovqa.github.io/assets/anon_roboplan.pdf)已有同核心数据混合与干预框架；[NeurIPS Workshop 稿](https://openreview.net/pdf?id=R1I94rrgDz)已含同 829,502 样本和 100 episodes/854 步、46% 的离线对照。OpenReview `api2` 具名 note 返回 `ChallengeRequiredError`；DeepMind CDX `[]` 不证明无旧公开，当前课题页日期也不证明已可读本文。仅恢复上述稿件的实际可见时钟或差异，不为 11-03 重新找名义公告。
- KwikBucks [本窗官方文章](https://research.google/blog/best-of-both-worlds-achieving-scalability-and-quality-in-text-clustering/)与 [2023 ICLR 正文](https://openreview.net/pdf?id=p0JSSa1AuV#page=9)对读：廉价 embedding 提议候选、昂贵交叉注意力按预算调用，旧论文 §2 已有适用条件，Fig. 1 已有 StackOverflow 的 F1/预算和部件消融。主张属既有研究的介绍，未见新的等质量服务实验；不重复入选，送排除复核。

## Replacement 后批复核入口

- #448 [SIESTA v3](https://arxiv.org/html/2303.10725v3) **重要修订拟入**：新增 Appendix L Tables 10–11 的 Places365-Standard/CUB-200，不把已有 Places365-LT、ImageNet 计时或同 GPU GFLOPS 算新增。Places365-Standard 无增强、每阶段 73 类、总更新数上限 7.21M，各方案初始化同一 SwAV MobileNetV3-L；缓存/重播粒度及 REMIND 的 LR 并不等价。表的高准确率和作者报告的 4.4 倍相对时间仅限该设备口径；不由此保证零遗忘、任意 stream 或成本。CUB 表给三个方法另一个模型/评价人口，不与 Places 数值合算。
- #451 [CAMEL v1](https://arxiv.org/html/2303.17760v1) → [v2](https://arxiv.org/html/2303.17760v2) **重要修订拟入**：可读增量不是角色扮演本身，而是 §5.1 人评/GPT-4 与单次回答比较、§5.3 Table 3 对合成会话训练的 CAMEL-7B 做通用 HumanEval/HumanEval+ 对照。HumanEval+ pass@1 为 12.2，Vicuna-7B 9.9，ChatGPT 61.7；原版基准的 LLaMA-7B 10.5 与 CAMEL-7B 14.0，不可把空格的 LLaMA+ 补值。角色方案更长、模型/训练语料和预算不同，不能识别角色结构对质量的独立效果、可核安全或自主攻防能力。只取授权任务范围的评估边界，不复述任何危险任务或工作流。
- #473 [Online Continual Learning v1](https://arxiv.org/html/2305.09253v1) → [v2](https://arxiv.org/html/2305.09253v2) **重要修订拟入**：v1 不含 v2 [Appendix B/Fig. 5](https://arxiv.org/html/2305.09253v2#A2) 的 near-future accuracy，后者用 CGLM/CLOC 与固定骨干、相同 delay 的在线方法比较，作者报 5–10% 优势，针对原 online accuracy 的相邻标签相关性，不证明模型完全没用相关性。v2 [Appendix C/Fig. 6](https://arxiv.org/html/2305.09253v2#A3) 加第一阶段 MLP 和嵌入维度的消融，XCIT-512 与 ResNet50-2048 的差别不能只归因于维度。Fig. 4 的约 8 ms/40M 是 16 核 i7 上提特征之后的 ACM Memory 时间；Table 1 加入 CLOC、mobile NAND 和训练费用估算，并非实测服务价格或端到端费用。独立优先核 Appendix B/C 和原指标，不重收 v1 主路线。
- #474 [UniControl v2](https://arxiv.org/html/2305.11147v2) → [v3 表 1](https://arxiv.org/html/2305.11147v3#S1.T1)：共享结构 1.44B 对 Multi-ControlNet 4.32B 均计共同的 Stable Diffusion 1065.7M，后者另有九个 361M ControlNet；4.32B 不等于单独的 `361M×9`。表中 MoE Adapter `0.06M` 与 App A.1「九个，每个 70K」不能解释为相同的总参数口径；只送参数披露与争议的定点复核，不采用精确 adapter 总额、运行内存、训练费用或提速。v2 的原感知距离表入 v3 表 2，并非新增质量对照。
- #501 [AVIS v2](https://arxiv.org/html/2306.08129v2) → [v3](https://arxiv.org/html/2306.08129v3)：Appendix F 新加失败类别和定性例子，能区分已有检索内容未被采用、证据工具缺项与推断错误；主表的总体准确率不是本窗新增。未以这些示例估计失败率或推广工具运作策略；独立核是否足以作为具体失败边界入选。
- #517 [VoxPoser v1](https://arxiv.org/html/2307.05973v1) → [v2](https://arxiv.org/html/2307.05973v2) **纠错候选**：现实 Table 1 的 LLM+Primitives 扰动列五项都是 0/10，总计从误印 14.0% 改为 0.0%；同样行中其静态 24.0% 与 VoxPoser 88.0%（静态）/70.0%（扰动）均未变，仿真 Table 2 也不替现实组。它是汇总更正，不是算法升级或新增试验；0/50 不是总体成功率恒零，也没有为所有具身控制安全性出证。待独立核原表原件、只报告此次纠错。
- #521 [Exact Diffusion Inversion via BDIA v4](https://arxiv.org/html/2307.10829v4) → [v5 PDF](https://arxiv.org/pdf/2307.10829v5) **重要修订拟入**：§4/Alg. 1 的 BDIA-EDM 使用前一步积分近似改进采样质量，不是对 EDM 宣布同样可逆；v5 Tables 2–4 给无文本输入和精确权重条件的比较。CIFAR10 35 NFE 由 EDM 的 FID 1.85 到 1.79，FFHQ 39 NFE 2.64 到 2.54（每设置 50K 图）；Appendix C 的 CIFAR10 和 ImageNet64 EDM checkpoint 标 `cond`，不能将「无文本」再说全是无类别条件。DDIM、EDM 的步数/NFE与端到端耗时也不能混用。修正旧停点的简称：EDICT 是比较/扩展参照，不是本条论文标题。
- #563 [EMO v2](https://arxiv.org/html/2310.04691v2) → [v3](https://arxiv.org/html/2310.04691v3) **重要修订拟入**：附录新 Table 10 在 Recycled Evol-Instruct-70K 的同底模下比较 MLE 与 EMO，LLaMA2-7B 76.2→78.8、13B 82.6→84.8（805 个 AlpacaEval 指令，同 text-davinci-003 参照与 GPT-4 judge）。对照不能识别人类偏好或跨不同 evaluator 一致；原文明确 Auto-J/PandaLM 难区分长输出，仅用于旧 Alpaca-GPT4 人口。Table 10 标题含四底模但实际两组 LLaMA2，不补另两组；不是首次提出训练目标，需独立核表 9/10 作用域。
- #483 [LLM/World Model v1](https://arxiv.org/html/2305.14909v1) → [v2](https://arxiv.org/html/2305.14909v2) 重写部分动机和 PDDL 说明，增加试验月份脚注与致谢；现已定点确认 v1 已有同一 27 个 Household/21 个 Logistics 任务、外给初始状态与符号校验分支。暂不将这些重复证据当新增；若其他任务对照实际变更则只重开该处。#584 [distraction mitigation v1→v2](https://arxiv.org/html/2310.17490v2) 的机制段落与图注未见变化，暂候选排除，不将未核图像哈希当相同。其余首发主题须从本日「精确停点」校准。

## 校准返回后的新增线索

- [主对话独立首批回执](CALIBRATION.md)之后，6 个 v1 与 #568 QUIK v2 已落正文。未放行的 #81 继续隔离。#18 [WTaG v1](https://arxiv.org/html/2311.00738v1) 先前仅通过边界抽核，进一步定点见 §6.2 Fig. 5(c) 的实际负结果：三种途径在何时说话近随机；说什么的测评则固定人类教师已经开口的时间点，且不把当次真人内容送入 prompt。Fig. 7 只有六份录影、936 时间点非独立用户，且 helpfulness/annoyance 的评分一致性很低。拟仅将「触发与生成分开测」作为可审增量，2 + 1 + 2 = 5，待独立新判断；不推广为现场指导替换或安全保证。
- [DeepSeek demo 精确差分](https://github.com/deepseek-ai/DeepSeek-Coder/commit/299d79263c.diff)新建 `demo/app.py`，以 HF 6.7B Instruct、BF16、Gradio 与后台生成线程作演示，没有独立服务部署或兼容性对照；不重收模型家族，不由 demo 中的称谓替代同版权重可见时钟。GitHub 的 [zai #153 原补丁](https://patch-diff.githubusercontent.com/raw/zai-org/ChatGLM3/pull/153.diff)只有中英文 README 增项目链接与单一硬件标称值，未包含执行实现；API HTTP 403（限额）时不称已复现，若后来取到确版上游事件与独立 runtime 比较再核，不与 #151 接口混算。
- [Meta Research CDX](https://web.archive.org/cdx/search/cdx?url=ai.meta.com%2Fresearch%2F&from=20231102&to=20231104&output=json&filter=statuscode%3A200)只有 `20231103180658` 和 `20231103182212`，北京时间均已是 11-04；实取第一份原页 243,450 bytes、首尾闭合。精选六篇含 LLaMA、Casual Conversations v2、Blind Navigation、Online Backfilling 等已知旧项；[Backfilling 2023 ICML](https://icml.cc/media/icml-2023/Slides/25789.pdf)、[偏差评估首次公开原文](https://arxiv.org/abs/2303.04838)和[导航论文](https://arxiv.org/abs/2301.13261)未见本窗增量，不当成 11-03 的覆盖证。Anthropic Research、`platform.kimi.com/blog`、`minimaxi.com/blog` 同 UTC 近窗的 exact CDX 都是 `[]`；仅用来记历史档案限制。
- [Baidu 官方 Form 20-F 回顾](https://ir.baidu.com/static-files/cd96c440-1fbc-4346-9d47-4248b2ef77c0#page=93)原文将 ERNIE Bot 的 EB4 订阅开放记为 11-01，不按 11-03 媒体转载时间算本窗版本或制品；这只是历史访问边界，不回填架构或比较证据。Qwen 近窗行业发布消息回指 11-02 云栖，不按 11-03 报道日期将机器人产品或 10-31 的 Qwen 2.0 重算；恢复需同期公司可读技术原件。
- #100 [Gaussian Mixture Solvers v1](https://arxiv.org/html/2311.00941v1) 的有效增量是用三阶矩检查稀步高斯近似，再拟合 mixture，不是所有 SDE 更好：Appendix D.1 Table 2 的 8-Gaussian 在 `K=10` 时 GMS 的似然低于 SN-DDPM，且需额外高阶网络以及求解费用，不能把步数当等时。作者示例不证明真实逆条件总是同形；[NeurIPS 同题稿](https://proceedings.neurips.cc/paper_files/paper/2023/file/51373b6499708b6fcc38f1e8f8f5b376-Paper-Conference.pdf)是具名同核心线索，须点核此前是否有公开作者原文，不仅凭会议名称否定公告。待独立审目标条件与证据范围。
- #165 [Learn to Refuse v1](https://arxiv.org/html/2311.01041v1) §4.1 Table 1 把 MC1 选答数 654/817、条件准确率 65.1% 与全答基线 46.6% 分开。其 KB 以同一 TruthfulQA 的问题建库再在这套题上评价（没有使用答案选项不等于独立验收）；不应把缺证据的检索覆盖、模型答错和系统主动停答混成一个安全/质量指标。[第三批](CALIBRATION.md#独立三批11-个表外-new)独立不准入：表 2 用同一套题的 gold knowledge，仍非新题证据。只凭与建库隔离的题集、分组覆盖和已答错误的非操作性统计重开，不保留双用途样例。
- #182 [DistilWhisper（语言专用专家）v1](https://arxiv.org/html/2311.01070v1) 独立于同名 Hugging Face 模型家族。§5 Table 2 Whisper-small 的相同 3K 语句上，加入教师的平均 WER 有改善但 FLEURS 泰米尔语 25.4→25.7，此反例使「蒸馏始终改进」缩限；10K/28K 是不同训练人口，额外 25M 参数也不是实测吞吐。v1 的 9 月 ICASSP 投稿是早稿线索而非公开证据；待独立核工作点及是否取得较早的同正文。
- #212 [QA 一致性 v1](https://arxiv.org/html/2311.01152v1) §2/§4 以模板改写的 greedy 回答一致性与同问题多次采样的 certainty 分成两个 predictor。Table 6 Flan-UL2 全集只用 SCons 或 Cert 分别 0.886/0.892，加总 0.902，基线多数类 0.874；换为原正确率>0.1 的类型切片后差距又变。分开已见 FAQ 的风险代理与正确性真值，回归需有标注训练，多次采样有成本；既非无监督部署保证，亦不授通用跨任务校准。待独立检查测试切分的实体/模板复用。

## RoboVQA 公开早稿和具名差额

- 两条原始公开 PushEvent 将同一旧全文锚在本窗前。[GitHub Archive 08-14 02Z](https://data.gharchive.org/2023-08-14-2.json.gz) `repo.name=anonymous-robovqa/anonymous-robovqa.github.io`、`public=true`、`31090020256`、`2023-08-14T02:15:40Z`、head `07e246b001d1a2595a81b0b57c7678f6ee8e8dcc`；[10-24 22Z](https://data.gharchive.org/2023-10-24-22.json.gz) `repo.name=robovqa/robovqa.github.io`、`public=true`、`32818301045`、`2023-10-24T22:45:29Z`、head `7f8ceb53e88f8ad02d00ee1f7f76d724a364f67f`。两 SHA 各自树的 [8 月 PDF](https://raw.githubusercontent.com/anonymous-robovqa/anonymous-robovqa.github.io/07e246b001d1a2595a81b0b57c7678f6ee8e8dcc/assets/anon_roboplan.pdf)和 [10 月 PDF](https://raw.githubusercontent.com/robovqa/robovqa.github.io/7f8ceb53e88f8ad02d00ee1f7f76d724a364f67f/assets/anon_roboplan.pdf)与[本窗 08:50:20Z 的直接 PDF 捕获](https://web.archive.org/web/20231103085020id_/https://robovqa.github.io/assets/anon_roboplan.pdf)读出的 SHA-256 一致 `b6ccd1bd963bb41032e81198d9d31bd9c6a5f368c7fd7b92356342eee070a870`；GitHub Pages 实际部署时钟不必要。文件 1,209,325 bytes、11 页，题名 RoboPlan；PDF 元数据 6 月不作公开日。
- 早期 RoboPlan §4–5 已有供给混合/固定预算、评估中的人工 intervention 和帧数对照；无需把这些原理重收。与 [arXiv v1 §IV/V](https://arxiv.org/html/2311.00899v1)的实质差额包括 829,502 对的数据口径、100 episodes/854 步的离线评估、三种 intervention setting 的数值与分任务图。真正可能纳入的差额仍不能定位到本日首次公开：[同题 workshop 确版](https://openreview.net/pdf?id=R1I94rrgDz#page=1)已出现同样的 854、46%、直播/受限低层对照（Fig. 5）、`70.9%/77.2%` 训练任务组合（Fig. 7）、帧数扩展（Fig. 16–17）并有 §9.5 语言统计；[匿名同题文件](https://openreview.net/pdf/cf1524f3bd40d99c7a55740a9db2f71e1c82071e.pdf#page=1)亦含这些机制和数值，但当前文件可读不替代历史公开时钟。保留于 §5 而不入候选；重开只取同题版本在 11-03 之前是否已公开的可验证日期/权限、能解释 DeepMind 11-01 的同版公告，或足以改变设计选择而两版本均无的特定 v1 实验差额。不回填早期日或 Books。

## New 后批确版送审

- #19 [DataSculpt v1](https://arxiv.org/html/2311.00739v1) §3.5/§4.6 Table 6 将弱标签器的准确率过滤、去冗余过滤、覆盖率与下游模型分开。消融过滤能覆盖更广，却不单调提高最终分类；作者专门报告跨通用任务时去冗余的平均影响没有准确率门稳定。只能取通用非生医的分类研究与人工核验约束，不把语言模型生成规则当真值或「免标签」；需独立核过滤用验证标签与例子预算后再定准入。
- #63 [Contextual N-Grams v1](https://arxiv.org/html/2311.00863v1) §2/§3 Fig. 1、3–5 的实质是区分特征可探测与模型已使用。Pythia-70M 德语神经元的 F1 在 checkpoint 13 已约 .90，mean ablation 对德语文本损失早期约 0.4%（ckpt 20）、后期逾 10%（ckpt 100）；被选中的德语 n-gram 在 ckpt 30 前不依此神经元，同一早期损失转折与 warm-up 重合而不构成因果。只收单模型/单语料中子机制形成与耦合不是同一事件，拟 `2 + 1 + 2 = 5`，不将这一回路普遍化。
- #222 [CRUSH4SQL v1](https://arxiv.org/html/2311.01173v1) §3、§5 Tables 2–3 用生成的假设 schema 当检索线索，最后只让真实已登记 schema 进入 RESDSQL。SpiderUnion 10 列 recall `.83` 对 `.77`；生成协议在该检索下 EX `.60` 对 `.53`。给 100 列时 CRUSH recall 升到 `.97`、EX `.62`，低于同方法 30 列时 `.64`；由此反证检索覆盖不能替代下游验收。不是可执行 schema 生成、跨数据库权限或等成本速度。拟 `2 + 2 + 2 = 6`，待独立核同一评价人口/预算。
- #279 [Factual Consistency v1](https://arxiv.org/html/2311.01307v1) §4–5 Table 3 提供同 Atlas-base 的检索输入干预：替换为相关且一致的上下文，成对一致性 `.74→.79`，准确率不变 `.80`；两种无关输入准确率都 `.42`，成对一致性却 `.61/.58`。主要对照不等价于把 Atlas 与高参数 LLaMA 做等 FLOPs 比较，数据模板的对象矛盾也影响分母。与 #212 的风险预测不同，此项干预检索内容，不用任何一个指标签署事实正确；拟 `2 + 2 + 2 = 6`，待独立复核。
- #315 [SDE/ODE 编辑 v1](https://arxiv.org/html/2311.01410v1) §3.2 Theorems 3.1–3.2 / Appendix D 区分编辑初值不同但后续共享演化的边缘 KL 收缩与 ODE 保持，依正则性、扩散系数与积分；不推出任意离散求解器/编辑任务或语义保真。Table 2 25 步实验的 DDPM/DDIM、遮罩比例和计算条件不是只 toggle 随机性，仍需核常量条件与失败证据。拟 `2 + 2 + 2 = 6`，如果采用理论设计边界单独加深，不泛采图像编辑操作或越界用途。
- #344 [Implicit CoT v1](https://arxiv.org/html/2311.01460v1) §3、§5 Table 3 将显式教师轨迹转为不同学生层的内部监督，不能由没有可见 token 推断没有额外工作。GPT-2 Medium 在 5×5 乘法上无 CoT/隐式/显式准确率 `.02/.96/1.00`，batch=1 吞吐相对无 CoT `1.00/.73/.14`；GSM8K-Aug `.17/.22/.44`，隐式未达到显式准确率。训练教师/蒸馏及吞吐对照须分账，乘法不证明普遍推理能力或内部可解释性。拟 `2 + 2 + 2 = 6`，待独立核同模型与增广数据，不能把较快推理当等准确提速。

## 本次交接与剩余覆盖

- **已准入、可交证据复核（7）**：`#67/#85/#98/#270/#278/#300/#568` 的 [§3/§4](../../04/README.md#3-候选与判断) 已落实 [独立首批](CALIBRATION.md)。#270 本次对读 v1 §6.2 与引言，后者宽称 1.37×，采用 §6.2 的 A100 局部 1.37× / 两张 NVIDIA 卡对 FlashDecoding 平均 1.24×；Ch44 owner 已在「为什么单请求难以喂满 GPU」写入共用参考常数、最终归约与越界整行稳定重算；[Nash 独立写后](CALIBRATION.md#ch44-flashdecoding-独立写后复核)通过。只据实际书稿和 exact v1，不假定生产回退率。#568 可对读 Ch49 的未量化算子、类型转换和真实全链成本，不把单 block FP16 分母放大。
- **New 第三批已落表（10）**：`#18/#19/#63/#100/#182/#212/#222/#279/#315/#344`；[独立三批](CALIBRATION.md#独立三批11-个表外-new)的 #165 仅非操作性排除。**Cross 已核三个**：[#373/#383 入表、#380 旧正式稿重复](CROSS-CALIBRATION.md#cross-三个具名项)。**Replacement 第四批已按差额入表（8）**：`#448/#451/#473/#474/#501/#517/#521/#563`，见[独立第四批](CALIBRATION.md#独立四批8-个重要-replacement)和[确版差分](#replacement-后批复核入口)；#463/#483/#584 与非操作性 #88 的独立排除见[独立第五批](CALIBRATION.md#独立五批代表排除与防御边界)，不重复抽核。
- **两个项目事件已获独立窄准入**：[DeepSeek-Coder issue #5](https://github.com/deepseek-ai/DeepSeek-Coder/issues/5)本窗首帖比较作者报告 56.1% 与复跑 51.2%；[21:32:10Z 回复](https://github.com/deepseek-ai/DeepSeek-Coder/issues/5#issuecomment-1791566659)同时改提示与清理，[09:03:00Z 另一复跑](https://github.com/deepseek-ai/DeepSeek-Coder/issues/5#issuecomment-1792079352)报告 FP32、batch 1、最长生成 650、53.66% 且没锁权重 revision。该人不是可确认的厂方作者；[固定作者答案的复评分](https://github.com/deepseek-ai/DeepSeek-Coder/issues/5#issuecomment-1793036761)已经在 BJT 11-04。权重 revision、生成和后处理须分别冻结；否则不可直接对比分数，不能归因单一参数、判断模型质量或称厂方亲自复跑。ChatGLM3 [公示原事件 11-03 05Z](https://data.gharchive.org/2023-11-03-5.json.gz)核到 `THUDM/ChatGLM3` #151 `opened/public=true`、id `33062291234`、`05:00:53Z`，base `111787e743dbbdd47b499bd2ad5572146f9d99e1`、head `e8c0639aa73bc5307a50eadf1e3a2e63ad5cc3d0`；[初提案差分](https://github.com/zai-org/ChatGLM3/compare/111787e743dbbdd47b499bd2ad5572146f9d99e1...e8c0639aa73bc5307a50eadf1e3a2e63ad5cc3d0.diff)已有旧式结构化字段适配，`0ea4b117` 是开帖 head 的首父而非 head；分别早于创建，已含在开帖树中，不是开帖后公开差分。无实际发布、兼容性矩阵或权限验证，不复述工具执行路径。
- **两处非阻塞早稿线索**：#100 GMS 作者仓[初次 README](https://github.com/Guohanzhong/GMS/commit/c7b8e00933df9a1ff5588d711c7f5de1bbb4d1eb) 10-29 只有标题与代码待发提示，不能当论文正文或实验证据；同题 NeurIPS 正式条目不反推早稿时钟。#182 的 [arXiv 确版说明](https://arxiv.org/abs/2311.01070v1)写 2023 年 9 月投稿，作者机构的 [ICASSP 正式页](https://europe.naverlabs.com/research/publications/distilwhisper-efficient-distillation-of-multi-task-speech-models-via-language-specific-experts/)写 2024-04-14，均不证明早于本窗已有公开同稿。两项按本窗榜事件送审；只接受新的具日期正文反证，不等假想档件。

### 第六批公开归属保留

[独立六批](CALIBRATION.md#独立六批new-余项与同事件新意)只放行 #102 [E3 TTS v1 §4 表 2](https://arxiv.org/html/2311.00945v1#S4.T2)。BJT 08-12 的公开推送 `31073471464` 已包含直接波形迭代机制；固定演示页与架构 PDF 没有当窗 MOS 表。仅当取得窗前含同一 MOS、评价人口及采样配置的确版时，重开本次定量证据归属；旧机制本身不重收。

| 保留对象 | 已核旧材料与范围 | 仅凭何种原件重开 |
| --- | --- | --- |
| #92 [M3L v1 §6.1–6.3](https://arxiv.org/html/2311.00924v1#S6.SS2) | [同题 ICLR 匿名稿](https://openreview.net/pdf?id=FMsmo01TaI#page=7)已有相同图 5–6、插入 18/2 与视觉策略、顺序训练对照；这不是有触觉部署的等价对照。通用日程、论坛 403 和空 CDX 不证明该确版的首公开权限，也不证明此前无稿。 | 确定匿名稿中含同对照的具体版本当时可公开访问及其日期；或 v1 独有且改变采用的具名实验，从 §§6.1–6.3 起。 |
| #194 [LAFT v1](https://arxiv.org/html/2311.01108v1#S5.SS4) | [OpenReview 作者确版](https://openreview.net/pdf?id=DSmHC8bi3j#page=2)已有自然噪声表 4 和消融图 3；后续 ACL 刊本不决定该稿公开时钟，10-18 README 也只有项目名。表 2 合成非对称噪声不与表 4 的自然噪声合并。 | 取得包含表 4／图 3 的确版公开可见记录，或 §§5.2–5.5 中足以改变采用的 v1 独有差额；不把论坛挑战当作无早稿。 |
| #244 [OTCS v1 §§5.2–5.3](https://arxiv.org/html/2311.01226v1#S5) | BJT 11-02 20:19:05 的公开推送 `33041800189` 与[固定 README](https://raw.githubusercontent.com/XJTU-XGU/OTCS/8e65a43a3e7e7a99953408c81e25bf0a0fa1e9f1/README.md)证明机制已披露，并附论坛链接；[同题 PDF](https://openreview.net/pdf?id=9Muli2zoFn#page=10)有相同图 5，但推送与会议政策都不证明附件当时的确版和权限。 | 取得有表 1／图 5 的可定日公开确版，或可确认的本窗独有采用差额。目标类别代理指标与分布误差不等真实逐例匹配。 |

三项均不进入候选表或 Books；隔离不代表来源为零或整栏处理完成。

### 第六批之后的作者定点

按同期原榜的具名停点复取九个 New 完整题摘（#11/#104/#129/#147/#150/#188/#255/#308/#319），并重对照十三个 Replacement 的身份、题名与榜注；本段只就已读确版的四项记录深入口，不从题摘或榜注推断其它项已闭。

- **Replacement #444 RPRS：拟窄准入，待独立。** [官方版本史](https://arxiv.org/abs/2303.01200v2)与当天榜绑定 v2；[v1](https://arxiv.org/html/2303.01200v1)已有双编码、句级匹配和频率/长度修正，全文仅表 1–8；[v2 §7.6 表 9–10](https://arxiv.org/html/2303.01200v2)新增 COLIEE 2020/2022。表 10 同 BM25+KLI 首阶段、两 RPRS 行用同 Legal SBERT-TSDAE，去/有频率 F1 .3900/.4120；UA 基线 .3715 并非相同重排器。不能照抄「所有指标占优」：Siat 的召回 .4782 高于有频率的 .3904，表 9 无频率的 precision .7840 也低于获胜队 .8025。只取新增年份及指标取舍，不重收机制、不把召回上限或索引成本省去，不报生产 RAG 速度。请独立看父版表、两表反例和是否同口径。
- **Replacement #476 TWIST：拟准入 v2 新评估，待独立。** [官方版本史](https://arxiv.org/abs/2305.13009v2)与原榜绑定 v2，不把 2024 v3 回填。[v1 表 3–4](https://arxiv.org/html/2305.13009v1)已有文本初始化、1.3B/7B 与 tStoryCloze；[v2 §4 表 3–4](https://arxiv.org/html/2305.13009v2)新增 13B 和人评对照的两个 spoken StoryCloze 栏，在同一 v2 表的 7B→13B，困难 SSC 55.3→55.4、TSC 74.1→76.4，不能把单说话人合成基准当自然对话或拿 v1→v2 当同人口改善。附录 A.2 新表 5 固定 1.3B、OPT 和 25Hz tokenizer 的冷启动/文本初始化，自动转写后的 text-PPL 67.68→47.8、auto-BLEU 同为 .29；温度校准、声码器和 ASR 仍影响代理。只报告新工作点与评价分工，不推等训练成本、自然口语真值或首次机制。请独立核 A.2 与父版附录。
- **New #104 Optimal Noise Pursuit：同稿风险，先核而不入。** [v1 §§4.4–4.5 表 2、表 4](https://arxiv.org/html/2311.00949v1)把文本引导和参考视频反演分开做局部比较；在禁用反演分支的对照中，只用改写从 FID 48.331 到 43.531，但 CLIP-SIM .283→.275，不是语义全保真。A100 上论文另拆检索和反演，单列反演约 5.532 s、SCVideo 去噪约 8.481 s；不能把无需训练等同无请求开销。[同题匿名 ICLR 附件](https://openreview.net/pdf/c0c4d9b13dc900e39f3cca31e5310f53c0b2be8d.pdf#page=1)的索引可见同机制，直取附件被验证页限制；索引日期与相同摘要不证明表 2/4 或首次访问。先通过官方论坛／同期可读附件定点核 §4.4–4.5 的该表及权限，或识别 v1 的确切独有差额；暂不当作已证旧全文或零。
- **New #308 Language Illusions：有确版线索，未判准入。** [v1](https://arxiv.org/abs/2311.01386v1)的完整原榜题摘区分语法结构与语义条件，人类相似性并非整体一致；[ACL Anthology 正式刊本](https://aclanthology.org/2023.conll-1.1/)列 2023 年 12 月，不构成本窗前公开反证。下一步只对读确版的人类评价、模型概率与不同语言现象的比较协议，判断是评价盲区还是既有现象的模型重复。

### 还能执行的覆盖核查

| 切片 | 已到的位置 | 下一次从哪里核 |
| --- | --- | --- |
| arXiv New #1–346 | 原榜 605 行与栏界已复核；第三批 10 项与第六批 #102 已入表，#165 排除，#92/#194/#244 执行[独立归属隔离](#第六批公开归属保留)。[接续首组](CROSS-CALIBRATION.md#new-余项的第一组证据)已取 15 个具名完整题摘 | 按[作者定点](#第六批之后的作者定点)续 #104 的同稿表证与 #308 的确版评价；#11/#129/#147/#150/#188/#255/#319 仍需具名对照和旧材料判断；#149/#311 仅做非操作性范围抽核。按主题复扫 12 类，不把明确领域应用当待全文项。 |
| arXiv Cross #347–383 | 已浏览 37 个题名并读 12 个定点摘要；[三个后续定点](CROSS-CALIBRATION.md#cross-三个具名项)中 #373/#383 入表，#380 旧稿重复 | #366 仍是领域证据暂缓；只在发现可迁移对照后重开。#353 只抽核转写瓶颈边界、#378 维持非操作性理论；余下按合同主题复查，不把三项回执扩大为全 Cross 完成。 |
| arXiv Replacement #384–605 | 已有 12 项独立处置；#444/#476 的[父子版增量](#第六批之后的作者定点)已核，可交独立校准，不计入表 | 续核 #453/#471/#484/#492/#507/#509/#512/#535/#541/#544/#559 的完整题摘和官方版本史；只对可能改变判断的增量做父子差分。发生同类错判才扩查，不把其余原榜行视为必读全文。 |
| DeepSeek、Z.ai 的项目事件 | 两项经独立二批窄准入；demo 代码和 #153 README 差分已可作排除 | 在源窗 UTC `[11-02 16:00,11-03 16:00)` 只补公开 release/PR/制品事件与确版证据，避免把主支 Git 时钟当公开。#153 只在第三方确版实际执行及指标证据到达时重开；不逐条扫普通修复。 |

### 只凭指定外部原件重开

以下不支持正面证据、Books 或完整覆盖；与可继续核的榜位分开。

| 保留对象 | 已核边界与恢复所需 |
| --- | --- |
| #81 RoboVQA | [8 月公开原稿、两份同题正文和 v1 差额](#robovqa-公开早稿和具名差额)已对读。只取 workshop `R1I94rrgDz` 当时公开的日期/权限，DeepMind 11-01 对应同期同版正文，或可改变设计且两已知文本均未披露的确切差额。 |
| Anthropic / Meta | Anthropic Research exact CDX 无同期目录，治理原件不是新实证；Meta 回放实在 BJT 11-04。分别接受 11-03 具日期的 Research/Publication 条目原件、作者公告或完整同期实体，不以邻窗及现站证明零。 |
| Google Research / DeepMind | Google Blog 已处置 KwikBucks；两 Publications 路径需要 11-03 完整实体或具名原始研究发布，和 #81 的单篇首公开证据分别处理。 |
| Qwen / ERNIE | Qwen 10-31 发布与 ERNIE 11-01 订阅均非本窗新机制；只收当时 API 变更日志、具名技术公告或可确定 11-03 公开的模型卡差分，不恢复旧发布。 |
| Moonshot / MiniMax | 现站与 exact CDX 不覆盖目标日；分别要 11-03 历史目录实体或可读的具名技术原文。 |
| 智谱官方 Research / DeepSeek 历史制品 | GitHub 两事件可独立核；另缺 11-03 智谱官方 Research 同期实体。DeepSeek 只在某个不同制品有具名同期发布或端点当时可访问的证据时重开，不重收 Coder 权重家族。 |
| Seed | `x-tt-locale: US` 核到 11 个实体且无下页，已返回项无本窗；接受第 12 个实体的题名、公开日、原链接，或等范围的历史官方目录，不以缺件断言零。 |

混元按用户指示暂停，不是档案恢复待办；OpenAI RSS 的已解析切片与 MiMo 历史不适用不重查。
