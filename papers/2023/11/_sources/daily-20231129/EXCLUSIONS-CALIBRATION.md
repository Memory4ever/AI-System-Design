# 2023-11-29 高信号排除独立复核

复核者：Codex / ASD-20231129-EXCL（非本日作者）。来源窗限 2023-11-28 北京时间。主对话负责正面候选与 Books；本回执不重复其工作、不写日报或 §6。

重新取得[同期 CS 原榜](https://web.archive.org/web/20231128052908id_/https://arxiv.org/list/cs/new)，2,091,912 字节、SHA-256 `567c4583ee4ccf8f732fa9f40cf80b5de14bef2171e833557030545d74d60f66`，实核指定榜位，New/Cross/Replacement 为 610/82/343。原榜总条数不是审阅数；未用 Catchup。

## 先处置两项反证

- **#831 SMC：不同意按解释性变更排除，交主对话重开为重要正确性修订。** [v1 §2.2](https://arxiv.org/html/2306.03081v1#S2.SS2) 原式把二值 mask 乘到 logits 再 softmax；[v2 §2.2](https://arxiv.org/html/2306.03081v2#S2.SS2) 在概率空间屏蔽并重归一。用两个相等的零 logits、只允许第一项：照旧印式，第二项概率仍是 1/2；新式为 0。v1 的下一式已给正确的允许集总概率，因此问题是**proposal 印式与支持/权重语义不一致**，不是论文此时才有约束解码。v2 §3 把旧版「差一个归一常数」明确为边际似然与未归一化积分无偏，不是有限粒子的自归一化积分无偏。未查实现是否随修订变动，无新算法或性能归因；不重复给原家族评分。
- **#874：撤回已确证，不再作为材料访问保留。** 官方 [v2](https://arxiv.org/abs/2308.14306v2) 与 [v3](https://arxiv.org/abs/2308.14306v3) 两个确版页均 200，履历把两版都标作 `withdrawn`；v3 的理由是实验数据有重大问题。原榜也标同一理由。HTML/PDF 404 不推导无变化，不请求恢复撤回稿，不使用 v1 实验或任何攻击/规避细节。若以后出现有效非撤回版本，只按该版本的日期及防御证据重新判断。

## 时序、重复与机构排除

| 项 | 独立核对与处置 |
| --- | --- |
| #213 SVD | [原作者 Research](https://stability.ai/research/stable-video-diffusion-scaling-latent-video-diffusion-models-to-large-datasets)的发布字段是 11-21 18:00Z（BJT 11-22 02:00），当页链接[作者 PDF](https://stability.ai/s/stable_video_diffusion.pdf)。当前这份和 [arXiv v1](https://arxiv.org/pdf/2311.15127v1)均 30 页但不是同一文件；三阶段、50k 比较、UCF-101、Camera Motion LoRA 及附录的 64 样本对照在两份中均实见。足以排除本窗核心论点的重复首发，不主张当年的作者文件逐字等于现资产。 |
| #481 源 2.0 | [11-27 仓确版](https://github.com/IEIT-Yuan/Yuan-2.0/blob/6c3044103/docs/Yuan2.0_paper.pdf)与[本窗 arXiv v1](https://arxiv.org/pdf/2311.15786v1)分别为 30/31 页；两版 PDF p.4 都为 160.3M/577 ms/1.251 对 167.4M/631 ms/1.2069，p.10 首 stage 78→56 GB、p.11 一次 3.2% 误差也保留。当前准入命题无本窗实质增量，不重复计入，亦不推出当时权重可下载。 |
| Pika 1.0 / Trainium2 | [官方 Pika 视频页](https://www.youtube.com/watch?v=6b10jGNNbXQ)字段 `2023-11-28T07:09:26-08:00` 是 BJT 23:09:26，说明正文只给创建／编辑和网页/Discord rollout，缺可证机制/评测。Amazon [正式新闻稿](https://press.aboutamazon.com/2023/11/aws-unveils-next-generation-aws-designed-chips)发布为 16:25Z，[现场文章](https://www.aboutamazon.com/news/aws/aws-reinvent-2023-live?p=AWS-chip)对应记录为 16:38:48Z，均已 BJT 11-29；不在本窗。 |
| DeepSeek #57 | [PR](https://github.com/deepseek-ai/DeepSeek-Coder/pull/57)亲核开帖 07:10:22Z、合并 07:20:11Z，[Files](https://github.com/deepseek-ai/DeepSeek-Coder/pull/57/files)及 `b5a433a` patch 只有 README，链接兼容性讨论而未改模型或执行。被引用的 [exllamav2 #189](https://github.com/turboderp-org/exllamav2/pull/189)开帖是 06:52:05Z，故 #57 不作独立技术事件；正面候选由主对话复核，不把合并充作通过测试。 |
| SDXL Turbo | [发布](https://stability.ai/news-updates/stability-ai-sdxl-turbo)与[研究页](https://stability.ai/research/adversarial-diffusion-distillation)的字段 19:07/20:06Z 都是 BJT 11-29。模型[履历](https://huggingface.co/api/models/stabilityai/sdxl-turbo/commits/main)38 条；`64e04a84e` 日期 15:45:26Z（BJT 23:45:26），其[确版树](https://huggingface.co/api/models/stabilityai/sdxl-turbo/tree/64e04a84ef23c322267faa8898f1bc76bbbdc162?recursive=true)有 13,875,721,944 字节的权重。该 Git 对象落窗不证明当时公有；仅待同时期可见事件/快照恢复权重归属，论文和公告不提前。未下载权重。 |
| Qwen-VL-Plus | [官方仓 README](https://github.com/QwenLM/Qwen-VL)写 11-28 单模型 DocVQA 主张，[官方榜](https://rrc.cvc.uab.es/?ch=17&com=evaluation&task=1)当前同名 generalist 行实标 2023-12-07。没有把当日主张与官方榜该行绑定的提交及当日评测证据；不收技术结论，不推断从未提交。 |
| RaE | arXiv v1 的入窗公告不排除更早论文公开；前一来源窗的 [DeepMind 叶页及 ICLR 版本问题](../daily-20231128/CALIBRATION.md#表外准入与机构定点)仍为原恢复点，不新增一条独立家族或把后来版当证据。 |

## Replacement 非入选项

**独立复核：Codex / ASD-20231129-EXCL。** 比较本窗所指的确版父子，排除理由不是版本号或表值相同本身。#831 与 #874 的处置见上。

| 榜位 / 父子 | 判断 |
| --- | --- |
| #744 [v2](https://arxiv.org/html/2210.06462v2) → [v3](https://arxiv.org/html/2210.06462v3) | 26 个节标题、70 主体段、86 表格/公式行、54 图注的对应文本均相同；不升级，未据此宣称全部制品逐字相同。 |
| #764 [v2](https://arxiv.org/html/2302.05543v2) → [v3](https://arxiv.org/html/2302.05543v3) | `PIPT [88]` 改 `PITI [89]`：Sketch 数仍 1.10/1.02，Segmentation 数 19.74/0.20/5.77，引用编号移动而非更换 baseline 或补跑。保留名称勘误，不作为新控制机制或性能证据。 |
| #773 [v3](https://arxiv.org/html/2303.08112v3) → [v4](https://arxiv.org/html/2303.08112v4) | 128 主体段只有一段变化，补引用/近似工作提示。72 表格/公式行和 25 图注一致，没有新逐层预测对照，不升级。 |
| #900 [v1](https://arxiv.org/html/2310.00967v1) → [v2](https://arxiv.org/html/2310.00967v2) | Error feedback 一段改措辞；11 表格/公式行、76 图注不变。不重复收误差反馈、带宽或通信成本。 |
| #905 [v3](https://arxiv.org/html/2310.01889v3) → [v4](https://arxiv.org/html/2310.01889v4) | 两版 47 个表格/公式行一致；**v3 已明确 GPU/TPU 的两方法使用同一 BPT 实现，也已说明 InfiniBand 的较严条件**。v4 修改背景、引用和 §5.2–5.3 文字，未添验证表；既不把同 BPT 当本次新增，也不把新措辞改成链路实测。 |
| #910 [v1](https://arxiv.org/html/2310.04914v1) → [v2](https://arxiv.org/html/2310.04914v2) | v1 Table 5 的任务/提示表前移为 v2 Table 2，三个结果表顺延；总 58 行文本一致（含标题行），有具体任务解释扩写，但无新对照或结果。 |
| #922 [v1](https://arxiv.org/html/2310.09926v1) → [v2](https://arxiv.org/html/2310.09926v2) | **不同意「只加链接」；交主对话定点重开正确性。** 仅查通用统计程序，不采用专门应用。v1 §2.2 已在 prose 定义剩余的 junk 概率，却在 Monte Carlo 步骤直接从现有类抽签，未写拒收；v2 写成先按 junk 质量拒收，再给保留样本抽标签，并更正类权重的上下文/内容合成表达。是「每轮哪些样本入校准集」的差别，不是新实验或可推广覆盖。式的求和下标仍与「对固定样本按类求和」的 prose 不一致，不能按印式直接实现，亦未确认旧代码行为。若 29 维持排除，应以无当前范围的独立评价或尚未闭合的方程为理由，不作无方法变化判断。 |
| #1019 [v1](https://arxiv.org/html/2311.13534v1) → [v2](https://arxiv.org/html/2311.13534v2) | 53 主体段中两段变引文，表行差是 blackbox 下标排版，11 图注相同；没有模型合并方法或结果增量，不借此后的 v3。 |

## New 具名排除与反侧

**独立复核：Codex / ASD-20231129-EXCL。** 按名单读对应完整同期题摘，以下只补涉及处置的确版证据，未重扫原榜。

| 榜位 | 判断 |
| --- | --- |
| #41 财报 QA、#50 AutoKG | #41 [§4 Tables 1–2](https://arxiv.org/html/2311.14722v1#S4) 的三数据集比较只测金融数值问答，接解释器有局部收益，不是通用执行正确性或安全机制。#50 [§IV-A–C](https://arxiv.org/html/2311.14740v1#S4) 明说缺合适数据，采用两个定性案例以及计算复杂度讨论；没有同召回/延迟预算的消融，不采混合图检索的普适优势。 |
| #78 偏差诊断、#89 清洗/调度工具 | #78 [§2–4](https://arxiv.org/html/2311.14788v1#S2) 的 99 职业、职业模板和相似度假设不支持代际普遍公平，不保存例句。#89 [§4/Table 1](https://arxiv.org/html/2311.14838v1#S4) 的 noise chrF 确只计 OOV 字符复制，BLEU 等另测；确定性混合有工具价值，但试验不能隔离清洗或执行机制的可重复/效率边界。 |
| #115 Resfusion | [v1 §4](https://arxiv.org/html/2311.14900v1#S4) 直接把分割对比/消融与去噪、修复等实验列为将发布。不能用题摘要的泛化字样或从粗分割初始化外推到已验证通用采样；若取到当时确有比较表，再只复核相应任务。 |
| #128 DECap | **建议定点重开准入，而非仅描述编辑范围排除。** [§4 Tables 1–2](https://arxiv.org/html/2311.14920v1#S4) 的同四轮 COCO-EE、同样标为非配对训练的 TIger-N 与 DECap 时延 611.72/277.30 ms；和原 TIger 比较则是 614.23/277.30 ms，但 CIDEr-D 176.7/173.7 反向。局部有「同一轮联合出编辑与内容」替串行预测的质量/时间权衡；数据构造、模型和训练改变仍不能把全部速度归给并行头。不作开放域、同训练预算或 LLM 解码主张。 |
| #143 PointDif | **建议定点重开准入。** [§4.3 Table 7](https://arxiv.org/html/2311.14960v1#S4.T7) 同 128 个独特点云、每云四时刻、有效 batch 512，仅将采样区间 1→4，mIoU 69.68→70.02，mAcc 75.90→77.05。把独特输入数、时刻覆盖及有效 batch 分开是项目可用的窄反证；无墙钟或稳定性证明，幅度小且限单点云下游，不能作通用训练加速。 |
| #383、#431、#435、#493 | #383 [Tables 1–2](https://arxiv.org/html/2311.15543v1#S4) 只测简单图元 SVG 的视觉与关系题；#431 [Tables 1–2](https://arxiv.org/html/2311.15648v1#S3.T2) 自身生成集 85.11 和独立真实验证 13.16 不能拿来作训练替代或通用 Agent 证据；#435 [Tables 1–2](https://arxiv.org/html/2311.15658v1#S4) 是特定超分/去模糊观测与文本条件，感知、提示相似、测量误差有不同排序，未打通通用扩散部署；#493 [§3–5](https://arxiv.org/html/2311.15826v1#S3) 的额外训练数据和任务都在遥感，保范围排除，不从专用数据增量推一般视觉推理。 |
| #19、#513、#594；#139、#176、#285 | 只核榜位和范围。前三项为医疗范围排除；后三项只保非操作性安全/防御边界，#139 不能由该设置外推普遍防御有效性。不读或持久化可促成攻击、规避或双用途的方法和实例。 |

## 交接

需要作者或主对话处理的变更：#831 是实质正确性修订；#874 是撤回而不是访问保留；#922 不能以纯扩写排除，先定点归类其非领域算法修订；#128/#143 可能符合窄准入，请用上表对照决定取舍。其它已核项维持排除或以原件所限保留。此处不替主对话复核 29 的正面全表、Books 或终态，也不触碰其它日期正文。
