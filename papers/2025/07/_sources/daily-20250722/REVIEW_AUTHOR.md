# 2025-07-22 Daily：作者续审与接续点

仅 2025-07-21 BJT。依据[主会话局部独立准入](INDEPENDENT_ENTRY_20261123.md)续读七项。标“完成”的是作者对日稿所采用命题的必要范围，不是 DAY 或全源完成。两处后来实际落书并由非写入者通过，见[签收记录](BOOKS_POST_20261123.md)。后续站点与修订实证见[来源收尾](SOURCE_TERMINAL.md)。未访问腾讯混元任何入口、不用 Catchup。安全和测量异常只留正常效用、评价分母与防御限制。

## 七项采用边界

| 家族 | 实读位置与反侧 | Books 作者建议 |
| --- | --- | --- |
| SF-2025-ARXIV-2507-13361 | [v1 §§3–4、附录 A/B](https://arxiv.org/html/2507.13361v1#S3)。刚性重识别的默认形态近随机，但易变体不为零；scavenger 的局部 OCR 只作可见性控制，强模型在部分长度明显超过 9% chance；电路同色去掉端点颜色捷径，不能证明在所有图上缺内部 contour 算法。不混三个任务的基线或人群。 | 仅报告。[Ch66 视觉状态干预](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视觉状态与阶段干预要分开记录信息权限)已拆模型看到的信息、单部件诊断与联合结果；这篇增加三个合成评价实例，不改现有归因规则。 |
| SF-2025-ARXIV-2507-13401 | [v1 §§3.1.3/3.3/4.1，Tables 1–3，§6.1、§7](https://arxiv.org/html/2507.13401v1#S3)。较高噪声下随机增遮蔽，用原噪声目标，标准反向过程不必变。测试期 Pause Token 改额外条件长度；固定 seed 变档仍是多候选成本，Table 3 的逐样本挑出指标目标是存在性/搜索口径。§4.1 和补充 Fig.6 的 DINO 人口/数值不同，不拼成一组；主文受限结果保真与指令可反向走。 | 仅报告。[Ch24 局部编辑](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#局部编辑先确定对应再确定允许更新的状态)现有保持与改变分责；没有把 masked 训练变成推理时未编辑区域的硬合同。弱预算和密提示混杂不足以改写一般采样机制。 |
| SF-2025-ARXIV-2507-13546 | [v1 §§2.3/3.1.2–3/4，Appendix B](https://arxiv.org/html/2507.13546v1#S3)。以块均值的粗图决定 support，不用其值作精确细图输出，按头选范围后才运行原块注意力。仅 STA 的远距/复杂关系反侧，及仅动态掩码的边缘接缝是两种不同失效。Tab.1 的 4×H100、蒸馏配置与 §4.3 2B DiT 每迭代 10.9→7.5 秒分别报告。 | 已整合；写后通过，见下。 |
| SF-2025-ARXIV-2507-13681 | [v1 §§5.1–5.3、§6.2–3](https://arxiv.org/html/2507.13681v1#S5)。按追加片段 query 抽样估计全 key 的竖/斜线，所称覆盖率只针对抽样分数；decode 按实际已追加输出重选，不用未来答案。Fig.7 两单臂只支持所测 MF/2Wiki/Qasper 的互补性；Fig.6 naive baseline，H100 80GB；头/中部问题对 256/512 预算敏感，不能将 1024 或重选间隔当通用值。论文给读集与选线保留，不给被移除物理页仍可重选的通用状态合同。 | 仅报告。Ch45 `SF-2026-ARXIV-2606-09508` 附近已有从正式输出取 query 的延后选择及长输出漂移代价；本项周期重选需要保全/恢复说明才能改该正文。Ch43 只拥有 prefill 的读算，不能代管缓存寿命。 |
| SF-2025-ARXIV-2507-13833 | [v1 §§3–6、§7/Figs.9–14](https://arxiv.org/html/2507.13833v1#S3)。Planner 存在且按逻辑深度给出串行落地，worker 执行与阶段数据搬运分散；例中 TP0 落本节点 buffer，DP 同/不同走共享内存/重分片两案。PPO、GRPO、基线 OOM 后受限 batch 三类性能人口分开；72B 卡数扩大不保证每卡吞吐不掉；§7.5 只对所测单设置训练曲线，不证明任意目标/分配相同。 | 已整合；写后通过，见下。 |
| SF-2025-ARXIV-2507-14111 | [v1 §§2.4/3.1–3.5](https://arxiv.org/html/2507.14111v1#S2.SS4)。A100 PCIe 上 v1 每题 20 分钟交错回测、不可执行/失败计零、对照中直接模型五次取优；250 题的均值容易受尾部与参考实现影响。比较提示与无比较 GRPO、固定权重搜索为不同轴，搜索预算未配平时不签全面优越。[同核 v13 摘要](https://arxiv.org/abs/2507.14111v13)把默认基线上的结果写为 3.12× mean / 1.42× median / 120× peak，并另列编译等基线；不把差值归给单一因素。07-21 07:28:22Z 提交的 v2 在[下一公告](https://web.archive.org/web/20250722120321id_/https://arxiv.org/list/cs/new) Replacement #1403，不能回填本日 v1。OpenReview PDF 正常访问显示拒绝/验证，后续量值以 arXiv 作者版本为依据，不绕访问。 | 仅报告。Ch66 的评价方向限代码正确性、计时对照和实际调用成本，当前不以方法的存在批准加速或应用技能的普遍可迁移性。 |
| SF-2025-QWEN3-235B-A22B-INSTRUCT-2507 | [旧固定模板](https://huggingface.co/Qwen/Qwen3-235B-A22B/blob/d5280577feb14062e43e5d6ad97fcdf9d2f581cc/tokenizer_config.json)、[目标日精确卡](https://huggingface.co/Qwen/Qwen3-235B-A22B-Instruct-2507/blob/0f2e3334491676a1dff8bfc6ea843408f40e4c63/README.md)及[目标日精确模板](https://huggingface.co/Qwen/Qwen3-235B-A22B-Instruct-2507/blob/3d2db25e0e076aabc0e35029940678544eab7134/tokenizer_config.json)。差额只是在 generation prompt 尾部去掉 `enable_thinking` 空段分支；历史 assistant 仍可存 `reasoning_content` 并序列化。只静态查卡/模板与公开提交，未测试请求、接口迁移或真实长上下文，不用当前版 1M。 | 仅报告，模型版本依赖的客户端可见协议，不支持 Books 技术改动。 |

## 两处实际书稿与写后状态

主会话独立 PRE 后授予两处写入范围，作者实际写入 [Ch24 NABLA](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#current-step-adaptive-and-local-attention-support) 与 [Ch36 DistFlow](../../../../../books/part-04-training-system/36-distributed-training.md#rl-stage-consumption-layout) 并回读各自两侧。实际独立签收以 [BOOKS_POST](BOOKS_POST_20261123.md) 为准。日报只对入书机制标深入审阅（NABLA 的粗图、动态／静态反侧及代价；DistFlow 的布局、阶段依赖及评价分母），原 6 分不变。

- `MULTIMODAL-GENERATIVE-PARADIGMS` Ch24，放在跨尺度/跨去噪稀疏状态段。现有 MC-Sparse 是 anchor 选索引、后续读当前 QKV 加旧残差；NABLA 的差额是**当步由粗图提出远块 + 固定局部窗口设最低支持**，既不是用粗图值代替细图注意力，也不是跨步缓存。保固定 STA、纯动态和密集三条反侧及完整运行费用。不把 Table 3 caption 的 80% 和某构型 0.7 当同一稀疏率。
- `TRAIN-DISTRIBUTED-TRAINING` Ch36，放在 [Agent RL 的版本化 Dataflow](../../../../../books/part-04-training-system/36-distributed-training.md#agent-rl-从-trainer-中心演进为版本化-dataflow)、保 token/logprob 身份的论点旁。新增不是另一种通用 DAG，而是**匹配的节点与样本切片才可走共享内存，布局改变时切片重分配并按后级 rank 拼回**。不能只比较两个 DP 数，应验证交付 ready 和旧读者完成后回收，这是工程前提；同步、受限 batch 和网络费用仍在，同源数据不变也不等 policy revision 或收敛等价。

## 替换与具名来源接续

- Replacement #550 FireQ：[v2](https://arxiv.org/html/2505.20839v2) → [v3](https://arxiv.org/html/2505.20839v3)。实比正文前 References 的段、标题、图表位置（117 个块）；新增的是摘要作者代码链接，所比实验/方法正文未变，不计技术修订。不能由链接推本日出现可消费实现：[链接所指官仓](https://github.com/llm-fireq/fireq)的 GitHub 仓身份、限定截止 commit 和 releases API 三条正常请求均 404。目前仅保“公告出现链接”，没有软件采用；需作者当时可读制品/具名版本及实际新增执行差额才重开。这不是全文逐字或图片哈希的结论。
- Replacement #556 Illusion of Thinking：[v1](https://arxiv.org/html/2506.06941v1#S4.SS4) → [v2](https://arxiv.org/html/2506.06941v2#S4.SS4)。不只是换 Fig.4/5 顺序或措辞；v1 §4.4 的给算法对照只报 Hanoi，v2 Fig.8 加入 Checker Jumping，Fig.9 把 first-failure 步数铺到四环境，并显示 Hanoi N=12 可早于 N=10 首错。拟重开为**本窗评价重要修订，不重复评分**：原命题只到给算法不必消除所测失败，不推“搜索与执行预算完全相当”“大模型不可推理”，也不把可解性/输出长度未隔离的崩溃当模型机制。下一步对照两图上同模型同提示/长度的可核读口径，送新增项独核；尚未进 §3。
- Replacement #586 Agent KB：[v2](https://arxiv.org/html/2507.06229v2#S4) → [v3](https://arxiv.org/html/2507.06229v3#S4)，T1 原高阶分 73.94% 不变，v2 在该表相对 55.15% 写 +18.79 pp，v3 列 `pass@1/2/3` 后改为相对同 `pass@3` 的 68.48% 写 +5.46 pp；`pass@1` 普通分支 55.15→61.21% 保持。同一材料先发归属保 [07-10 日稿既有 v1](../../10/README.md)，不移动。请求独核当窗**评价校正**，不当新经验检索机制、不重复评分。SWE 只查同题分母和预算口径，不开任务、目标或复现。尚未进 §3。
- OpenAI 具名线索已经从[后来的 OpenAI 官方回顾](https://openai.com/index/first-proof-submissions/)定到 [OpenAI 自己的原帖](https://x.com/OpenAI/status/1946594928945148246)，直接访问 403，未绕；不给该帖补具体首公开日或模型机制。当前 07-19/07-23 Research Index 的可见切片仍成立。其他接续按 [SOURCES](SOURCES.md)。

## 下一批有界题摘与必要原件

仍只用同日原公告位置，本节不是追加候选或完成全域。可作为下一轮校准的四个 New：

- #70 [Value Probing v1 §§3、5.2、7.2、9](https://arxiv.org/html/2507.13490v1#S5) 评估不同探针的输入扰动与价值评分能否预测情境里的**行动偏好评分**。后者是合成情境中的打分，不是实际决策/行为；拟核低相关为何足以阻止一条有风险的测量替代，`PLATFORM-EVALUATION-SYSTEM`。
- #106 [LoRA-Loop v1 §3.2、§4.2.2/Tables 3–4](https://arxiv.org/html/2507.13568v1#S3.SS2) 真实样本用更新后 VLM 的高/低置信各一半拟合生成器 LoRA；下一轮合成回放用前轮冻结 VLM 只取高置信，两个粒度不能合称“选代表样本”。蒸馏控制中增量有限，置信不代表真实或更广覆盖；拟核这条跨 task 回放选择能否被已有 LoRA 或训练数据节点承载。
- #113 [PLUS v1 §4.1–4.2、§6.2–6.3](https://arxiv.org/html/2507.13579v1#S4) 以可读用户摘要替代不可读向量来条件化 reward model，再用该模型的偏好预测质量作为摘要者的学习信号；区别摘要策略的 reward 与摘要条件下的 reward model。保无训练摘要、raw context 以及合成/跨主题人口对照，不能把可编辑文本当用户同意、事实身份或隐私防护。使用旧标题与 v1，不回填 ICLR 2026 v4。
- #242 [When Seeing Overrides Knowing v1 §§3–4.4、Limitations](https://arxiv.org/html/2507.13868v1#S4.SS3) 反事实视觉与模型记忆冲突，观察选定头后双向干预，区分“随视觉改变”与“视觉证据为真”。下一步核普通/选头对照、局部 patch 与正常功能；只用依赖诊断，不用于绕过或操控外部系统。

局部反例或隔离：

- #18 [ModaRoute v1 §§4.2/4.4/5.1/5.6/7](https://arxiv.org/html/2507.13374v1#S5) 的 41% 实质是 3→1.78 个索引模态请求，不能当 GPU/端到端成本，all-text oracle 还要求离线视觉字幕，Recall@5 60.9% 对 75.9% 不为等质对照。初判不采 LLM router 的系统效率主张；若能在相同召回/混合模态变化下拿出完整在线与离线成本再重开。
- #245 [Safety Certification](https://arxiv.org/abs/2507.13871v1) 当前有 admin overlap 标识但未见撤回；所指 [2409.12616](https://arxiv.org/abs/2409.12616) 摘要已披露半监督视觉 barrier 思路，仅比较摘要能确定“旧机制已存在”。本日明确的新提名是 latent world model，暂无真实状态覆盖、模型失配或有效防护条件的可用对照，不以 overlap 自动判同稿，也不把 “certification” 写成安全许可。仅当可核新防御适用条件时重开，不读合成控制器或真机过程。
- #127 Seed-X、#132 BifrostRAG 的完整公告题摘已回读，仍待具体控制（训练数据/翻译 reward 与特定任务微调；文档结构图和实体图各自消融）。#204 ClearVQA 同核 ACL 记录日期边界未闭，不先入候选。其余主题待按实际相关信号补查，不扩大宽榜或跨日。
