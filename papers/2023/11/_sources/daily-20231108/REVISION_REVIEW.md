# 2023-11-08 Daily：重要修订定点作者核

只比较 2023-11-07 CS Replace 原榜中的确版及其直接父版本；以下尚未独立验收。

- #957 [RA-DIT v2](https://arxiv.org/html/2310.01352v2#S4) → [v3](https://arxiv.org/html/2310.01352v3#S4)：§4 Commonsense/Table 3 的 v2 原行是 RA-DIT 65B 关闭 retrieval（74.5），v3 只是把这条重标为 w/o retrieval，新增打开 retrieval 的行（74.9）。BoolQ 86.7→85.6、OBQA 58.8 不变，不能把平均差当作逐任务正效。v3 尚保旧 caption 的 without retrieval，按行名和相邻正文共同解，不忽略 caption 滞后。§2.4 脚注只说明冻结 context encoder 使已有 index 无需重建，v2 已实际冻结，并已有双 encoder 效果对照；不是新冻结机制或新增索引成本测量。仅限新增对照，不重复评分，Ch76 仅报告，待非作者校准其为实质增量。
- #862 [Is RLHF More Difficult v1](https://arxiv.org/html/2306.14111v1) → [v2](https://arxiv.org/html/2306.14111v2)：v2 §3.1 在正文显写 beta=epsilon0²/4，但两个确版 Appendix B.3 的 Lemmas B.6/B.7 与 Theorem 3.4（v2 编为 4）的证明起点已用同一个 beta 与 m，oracle 查询上界也同。v1 已有两类归约、P-OMLE 白盒及 K-wise 讨论；这项参数声明排除为旧证据，不把题名、引用变化当作新算法。此核只关闭 P2R 参数与上界，不断言其余附录全等或证明能直接外推生产 RLHF。

## 续轮确版对照

本轮用同期原榜 Replace #639–1068 做入口，对所选强信号逐项核 `abs` 的版本史：来稿界为纽约 11-03 14:00 EDT 到 11-06 14:00 EST（UTC 11-03 18:00 至 11-06 19:00）。榜位锁公开日，北京 11-07；来稿界只作本次版本定位。下载的是该版及紧邻父版，不采后版/Later accepted 数字。下列不重评分；§3/4 只列实质差额。

| 原榜 / 确版 | 查见的差额与作者处置 |
| --- | --- |
| #808 [v1](https://arxiv.org/pdf/2305.14788v1) → [v2](https://arxiv.org/pdf/2305.14788v2) | v1 已有 OPT 上的 summary accumulation 和检索示例；v2 §4.3/Table 3 与 §5/Table 4 新增 Llama-2 7B 迁移及延长 Full Attention 对照。相同 6,144 前文预算下 PPL 5.07 对 4.76，不用短文本与跨模型人口宣称无损或更快。该实质对照进 §3/4。 |
| #976 [v1](https://arxiv.org/pdf/2310.05654v1) → [v2](https://arxiv.org/pdf/2310.05654v2) | 父版主文 §3.2/4、Tables 1–4 已有暂停保留、下层重选和 V100 小模型对照，v1 行文提到 supplementary 但该 PDF 不带它。v2 明确附入 App. B.1/C：单 V100 batch 128 下不同 backbone 实测速率及 ImageNet 真实重选分母。只收该可核附件差额，不把会议标签或旧机制再记一次，不声称其它渠道绝无更早附录。 |
| #805 [v2](https://arxiv.org/pdf/2305.14323v2) → [v3](https://arxiv.org/pdf/2305.14323v3) | 同样的生成长度 224.6/296.2/1017.4/355.2 已在 v2 Table 6，v3 移为 Table 7，不是新成本。v3 §5.3 Table 6 的 Frequency 是正确用工具的题目数／所测题目数，Success 是成功使用次数／全部工具调用次数；不是发起率或最终解题率，仅收常规数学对照。 |
| #892 [v4](https://arxiv.org/pdf/2308.00352v4) → [v5](https://arxiv.org/pdf/2308.00352v5) | v4 已有 SOP、角色、共享消息/订阅，v5 §3.3 的版差为工程师运行普通单测、诊断和有限重试；§4.4/Fig. 4 与 §4.2/App. C 分别比较普通功能测试与项目可执行性。只核普通功能测试；由于[早稿归属缺口](DISCOVERY.md#独审后五项早稿归属隔离)，不入本窗。 |
| #1001 [v1](https://arxiv.org/pdf/2310.13682v1) → [v2](https://arxiv.org/pdf/2310.13682v2) | 归一正文逐段及表核对：FiD 的 token elimination、模型/问题通路、Fig. 4 质量延迟、Tables 1–3 和配置均在旧版，主要是活动状态和版面，不计新贡献。 |
| #975 [v3](https://arxiv.org/pdf/2310.05199v3) → [v4](https://arxiv.org/pdf/2310.05199v4) | 核普通摘要与长度偏差的 Eq./Tables 1–3、6，PoE 长度分支及有无长度专家仍同，官方版式的图注拼写修正不是新事实。未追不相关的有害案例段。 |
| #719 [v4](https://arxiv.org/pdf/2301.08110v4) → [v5](https://arxiv.org/pdf/2301.08110v5) | 双方主文中的干预位置、相似 token 权重与归因消融保留；逐段归一文本差异很小，没有在所核机制和验证点确认新对照，不称解释真值。 |
| #813 [v2](https://arxiv.org/pdf/2305.15269v2) → [v3](https://arxiv.org/pdf/2305.15269v3) | OOD 谓词置换和同结构对照已在父版，关键结果表和任务人口保留。会议元数据/措辞差异不重记。 |
| #958 [v1](https://arxiv.org/pdf/2310.01381v1) → [v2](https://arxiv.org/pdf/2310.01381v2) | 核 raw speech 的短帧局部去噪/帧间自回归关系与同类听感/生成比较，核心沿用；少掉或移动的背景解释不支持新音频生成机制。 |
| #1059 [v1](https://arxiv.org/pdf/2311.01378v1) → [v2](https://arxiv.org/pdf/2311.01378v2) | 核训练中的语言条件、视觉编码器冻结与模仿动作读出，旧版 Fig./表已绑定，后版把方法图与符号作排版/纠字，未见该命题新设置；不把有限功能控制实验当社会环境安全。 |
| #916 [v1](https://arxiv.org/pdf/2308.15727v1) → [v2](https://arxiv.org/pdf/2308.15727v2) | 只读实体频次与测量人口的正常记忆分析，受测任务和主要图保留；无新的系统支持数据。避免隐私提取流程与个体实体材料。 |
| #672 [v2](https://arxiv.org/pdf/2205.16004v2) → [v3](https://arxiv.org/pdf/2205.16004v3) | 旧稿已有同域训练、外域读出；新增决策平面 IoU 和线性拟合解释（§6/Fig. 7/Table 1）。只取诊断方法及正反证据，见 §4。 |
| #784 [v2](https://arxiv.org/pdf/2305.06349v2) → [v3](https://arxiv.org/pdf/2305.06349v3) | v2 已有合成运行时间及单问/多问收费位置；arXiv 版差为 GPT-2-XL 干扰对照与 FOLIO Table 2，[早稿归属未定](DISCOVERY.md#独审后五项早稿归属隔离)，不入本窗。 |
| #816 [v1](https://arxiv.org/pdf/2305.15771v1) → [v2](https://arxiv.org/pdf/2305.15771v2) | VAL 回传协议已在 v1。只取 v2 §5.3/App. A.12 独做与建议两组、错误接受/提交与未显著差异，不记旧机制。 |
| #854 [v3](https://arxiv.org/pdf/2306.11197v3) → [v4](https://arxiv.org/pdf/2306.11197v4) | v4 App. E/Table 8 补加可选异构模块及附加稠密 FFN，速度基准不变但 active set 与 scatter 成本变；保留反侧，不重记架构。 |
| #846 [v2](https://arxiv.org/pdf/2306.06687v2) → [v3](https://arxiv.org/pdf/2306.06687v3) | v2 已有 Binary Locating/GPT Metric、点云数据与 Tables 2–4。核 Table 3 两行（zero-shot 9.3/Failed/26.54；fine-tuned 11.89/3.38/99.89）均旧，不能把换叙述作新增训练效应。 |
| #960 [v4](https://arxiv.org/pdf/2310.01852v4) → [v5](https://arxiv.org/pdf/2310.01852v5) | §3 的中心语言模态与 §4.3 的多视角文本生成已在 v4；v5 Fig. 5 的同一流程图已是 v4 Fig. 4。两版 §5 起的检索/分类与消融保留，Table 7 的 LoRA rank 和 mask ratio 对照不变，不以重编号记新增。 |
| #995 [v1](https://arxiv.org/pdf/2310.11441v1) → [v2](https://arxiv.org/pdf/2310.11441v2) | 父版已取回。Fig. 5 已有不遮挡地分配视觉索引，Tables 1–4 已有区域测试、对象跟踪（78.8 J&F）、标点/框的取舍和候选区域误差；不是新版才把 GPT-4V grounding 改成符号输入。 |
| #1009 [v1](https://arxiv.org/pdf/2310.15494v1) → [v2](https://arxiv.org/pdf/2310.15494v2) | WikiText-103 的 Transformer-XL 3,529 MB/33.27 s 对 TRAMS 3,719 MB/49.55 s，两版 Table 2 同；v1 也有分层选择曲线。新增整理不把训练免除改写成在线免费。 |
| #1045 [v1](https://arxiv.org/pdf/2310.20700v1) → [v2](https://arxiv.org/pdf/2310.20700v2) | 两版 Tables 1–2 的三项 CLIPSIM（本文 0.2726/0.7740/0.9675）以及 100 个视频的三组人偏好净对照不变；新版增加生成示例与线索，不把展示当新增同设置测量或长程一致性保证。 |
| #1067 [v1](https://arxiv.org/pdf/2311.01977v1) → [v2](https://arxiv.org/pdf/2311.01977v2) | 正文 Figs. 4–5/Tables 1–4 的语句、草图与训练/未见任务划分已在父版，新 project/video 展示不新增闭环比较；没有从物体操作泛化到真实开放场景。 |
| #989 [v1](https://arxiv.org/pdf/2310.09971v1) → [v2](https://arxiv.org/pdf/2310.09971v2) | v1 §5.1/Fig. 6、App. C 已有 T-Maze 10,000 与单 A5000 吞吐。arXiv 版差为 v2 Fig. 6 左/附录的 Meta-World ML-1 长短上下文样本效率反侧，[早稿归属未定](DISCOVERY.md#独审后五项早稿归属隔离)，不入本窗。 |
| #742 [v3](https://arxiv.org/pdf/2303.03004v3) → [v4](https://arxiv.org/pdf/2303.03004v4) | v3 没有 v4 §4/Table 5。验证集 11 种语言 pass@5 平均 2.25（任务训练 3B）/1.26（零样本 7B）/3.81（零样本 13B），不能只归因规模或训练。公开索引的 [ICLR 稿](https://openreview.net/pdf?id=wpTitXWGNO#page=3)已有同表；forum 及 note 端点 403，索引日期不等同表随稿可见日。只缺首次载有 Table 5 的有时点公共版本，不进入候选/Books。 |
| #788 [v1](https://arxiv.org/pdf/2305.08675v1) → [v2](https://arxiv.org/pdf/2305.08675v2) | 新 arXiv 稿非单纯改排版，增加 ImageNet 线性评估 Table 3；[TMLR 稿](https://openreview.net/pdf?id=a7nvXxNmdV#page=1)标 10/2023，公开索引实见同表：PMD 的 46M/4K/1.5B 与 78.8。forum 元数据的 05-26 公开字段不绑定此稿。直接历史版本入口挑战；暂不以该表作本窗增量，只在取得带时点的同表稿或能排除旧稿含表时重开。 |

#1035 只做医疗范围排除，不采专域训练细节。上述闭合的是所列机制和证据，不声称父、子稿全文都逐字等同。

## 同义标题补查

除上组版差，用可靠性／泛化、受控导航、交互评测、训练代价、开放语料重叠、prompt encoder 和多模态条件复扫相关 Replace。以下确版均与原榜匹配，只列判别该增量所需的范围。

| 榜位 | 父子判断 |
| --- | --- |
| #717 [v1](https://arxiv.org/pdf/2301.06627v1)→[v2](https://arxiv.org/pdf/2301.06627v2) | formal 与 functional competence 区分是父版主线。新稿增加语言模型代际的示例和叙述，未在同项干预、模型执行或任务人口中给独立系统对照；不把样例当作新测量。 |
| #743 [v1](https://arxiv.org/pdf/2303.03480v1)→[v2](https://arxiv.org/pdf/2303.03480v2) | 旧 RoboTHOR/SPL 与提示组对照仍在；v2 §IV 新 Table I 专门变检测阈值，正反两端收于正文。真人环境没有相同校准，不论复制、安全或执行许可。 |
| #809 [v1](https://arxiv.org/pdf/2305.14871v1)→[v2](https://arxiv.org/pdf/2305.14871v2) | 文本 triplet 指导表示与成对粒度判断都是父版的方法；大数据集已有旧 Tables 8/9/11，现表号移动、讨论和定性可视化不另成系统规模或成本证据。 |
| #829 [v1](https://arxiv.org/pdf/2306.01694v1)→[v2](https://arxiv.org/pdf/2306.01694v2) | v1 §3.4 已按首问/后续描述行为，v2 §2.3/Fig. 3 才给交互步、经历分层的分布，不把同组评分或正确性、帮助性概念纳新。 |
| #838 [v1](https://arxiv.org/pdf/2306.04181v1)→[v2](https://arxiv.org/pdf/2306.04181v2) | peer examination、100 个按相近质量选出的风格对和裁判偏差是旧实验；arXiv 版差为 §4.5 两个受限重叠检查，[早稿归属未定](DISCOVERY.md#独审后五项早稿归属隔离)，不入本窗。 |
| #851 [v2](https://arxiv.org/pdf/2306.09869v2)→[v3](https://arxiv.org/pdf/2306.09869v3) | 动物/物体编辑及同两种代理已在 v2 App. D.5/Table 1；v3 加第二组任务的 Table 2，取普通外观变化的结构反侧，不采用身份转换或旧条件机制。 |
| #926 [v1](https://arxiv.org/pdf/2309.03412v1)→[v2](https://arxiv.org/pdf/2309.03412v2)；#933 [v1](https://arxiv.org/pdf/2309.07760v1)→[v2](https://arxiv.org/pdf/2309.07760v2) | #926 的日语指令数据来路与 JNLI 等 Table II 口径父版已给，未确认新数据/训练对照；#933 的 prompt reparameterization、扩大同类比较及 Table IV 的 ms/image 训练比较在 v1 已出现，不能因表述加详记作新增训练配置。 |
| #955 [v1](https://arxiv.org/pdf/2310.00836v1)→[v2](https://arxiv.org/pdf/2310.00836v2) | 列对齐核 Table 3，Llama-2-7B 普通与 CoT 列两版都有，平均仍为 43.63／37.78；LogiT5 列存在多格更新，不说明是独立控制的 prompt/规模变化，不能给该因素归因。 |
| #985 [v1](https://arxiv.org/pdf/2310.08669v1)→[v2](https://arxiv.org/pdf/2310.08669v2) | v1 已有历史采集、动作概率、模拟碰撞 mask 与 Table 2 消融；v2 Table 1 补两组不同方法族的外部 baseline，IL/RL Ft./本法成功率 0.5980/0.6615/0.6790 未变。两条新 baseline 没对应 Soft SPL，不给有无模型/碰撞检测归因，不作真实执行保证。 |
| #1010 [v1](https://arxiv.org/pdf/2310.15747v1)→[v2](https://arxiv.org/pdf/2310.15747v2)；#1044 [v1](https://arxiv.org/pdf/2310.20587v1)→[v2](https://arxiv.org/pdf/2310.20587v2) | 归一文本仅小幅修订。前者的 VideoQA 多目标与 Tables 2–4 仍同，后者原有预训练 LM 与 offline RL 轨迹和受测环境；不把后续 v3+ 资料倒灌。 |
| #1063 [v1](https://arxiv.org/pdf/2311.01723v1)→[v2](https://arxiv.org/pdf/2311.01723v2) | 两版 Figs. 1–3/Tables 1–2 都有 OOD 校准退步、EMA teacher 与更新频率消融（每 500 步不是新版）；本轮措辞/引文变化没有新校准保证。 |

#735 的 processing-in-memory 命中来自核酸序列分类，不深读或摘录专域细节；#923 的确版对照为小规模 FPGA 分类器，不将 LUT 成本外推现代大模型 kernel。

## IdleViT Owner 比较与待审窄段

唯一 owner 是 `MULTIMODAL-REPRESENTATION` [Ch23「恢复位置、重入计算与不可逆信息损失」](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#恢复位置重入计算与不可逆信息损失)。实际读到的 `SF-2026-ARXIV-2606-12412` 正文已覆盖 decoder 阶段重入、identity hidden、原位置、与物理删除的对照及回退，不重写；紧邻 Focus 是把近似内容分发回原位置，不是旧 hidden 重选；后面的「冻结更新不等于关闭读取」讨论 VLM 文字消费者继续读视觉 K/V 及 prefill 层深，不能替代纯视觉 encoder 的训练/推理对照。

**建议的唯一插入点和拟文：** 在 `SF-2026-ARXIV-2606-12412` 段后、Focus 前；按 [10-11 已有 v1 证据](../../../10/11/README.md#idlevit-v1)归属，不另开 11-08 Books 条目。拟只加一段：

> 在纯视觉 encoder 中，同一批原位置可保留旧 hidden，下一层以 `[CLS]` 对图像 token 重新打分；曾暂停的位置也有资格继续算。这不要求训练和推理具有同样的稀疏性：[IdleViT v1](https://arxiv.org/pdf/2310.05654v1) §3.2–3.4/Fig. 3 的微调用全尺寸注意力图计算 token-cut loss，测试才只让选中 token 过 MHSA 和 FFN，未选位置走 identity。Table 1/§4.1 的 ImageNet-1K 同 DeiT-S 在单 V100、batch 128 的吞吐为 2476.8→3361.3 img/s，Top-1 为 79.8→79.6（`k=0.7`），更小 `k=0.3` 准确率降至 77.3。保留原位置不等恢复跳过层的表示；训练注意力、反复评分、选择/回填和保留 hidden 都计费，任务细节或净预算不合则提高保留率或回 dense 路径。

v2 App. B.1/C 只作为 11-08 报告旁证，不为它新立段：`k=0.7` 的全位置曾重选 22.1%，全位置中末层活跃且曾重选 11.3%，在末层活跃位置内部才是 32.9%；DeiT-B 单 V100 32 GB、batch 128 的 278.8→424.0 img/s 同时有 81.8→81.1 Top-1，非 LV-ViT-M 对照。若 v1 窄段被 owner 独立确认已有同样的训练/推理差额，就不写；若 PRE 通过也须另获共享授权，实际写后再由非写入者核验。未改 Ch23、10-11 或 Learning State。
