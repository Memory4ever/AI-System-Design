# 2023-11-01 Daily：第二批准入与证据

北京 2023-10-31，以 [DISCOVERY 的同期榜](DISCOVERY.md#arxiv-同期公告)确认 arXiv 事件落窗。下列只是作者记录，尚非独立准入或终核。题摘读毕不算标准审阅；确版必要段已读者单列。

## 已读确版，待独立确认

| 榜位和原件 | 候选理由、必要证据和边界 |
| --- | --- |
| #26 [PRCA v1](https://arxiv.org/html/2310.18347v1) | 冻结 retriever 和 generator 时，把可训概率与代价移到中间上下文的重写器，不要求下游黑盒反传。§4 先借监督准备重写器，再以生成答案重叠信号训练；梯度归中间策略，不修改 generator。§5/Table 3 以 3 集、5 retriever × 5 generator 的 top-5 配置有无重写成对比较；BM25/T5 在 SQuAD 的 ROUGE-L 退 0.03，SentenceBert/T5 退 0.06，不能写成普遍获益。额外重写、训练期调用和 API 漂移入成本；不借作者对 PPO 的叙述推一般 critic 约束。拟 2 + 2 + 2 = 6，需 Ch76 对读。 |
| #383 [Pushdown Layers v1](https://arxiv.org/html/2310.19089v1) | §3/Eq.5–6、Alg.1：下一 token 附带 attach 决策；维护每位置的递归深度，按读方当前状态把深度 embedding 作用到 key 打分，不是附加树 token 或硬删成分。训练可批量消费预计算 silver parse 并联训 attachment；运行时累积误差、历史长度和状态有代价。§4.1/T1 深度外推 40.6→68.3，Dyck 300 14.1→42.9，均非精确递归保证。§4.2/T2 的 Pushdown/TG 82.3/82.5 差异不显著；既有结构模型 PPL 不同 tokenization 不可比。§4.3/F4 的有限语料不外推通用 LLM。拟 2 + 2 + 3 = 7，需比较 Ch14 动态 key 与 Ch22 递归摘要，由唯一 owner 承载。 |
| #500 [Skywork v1](https://arxiv.org/html/2310.19341v1) | [作者公告](https://github.com/SkyworkAI/Skywork#news-and-updates)分开 10-30 制品与 10-31 报告。后者的 §3.6.2 为 130B CPT，STEM 混合起点 10%、末段 40%，总体约 20/80。§5.1/T7 另拿 0.5T checkpoint 继续 1B 域内 tokens，CEVAL 28.3→50.8、GSM8K 6.9→40.7，英/中文留出 web loss 1.86→2.09、2.08→2.21；不是正式 130B recipe 的等预算比较。§5.2 的合成参考不证同分布，不能认证其他模型污染。§3.4–3.5 同时改变 vocabulary、网络 shape、global tokens、DP/PP/ZeRO-1，不把结果归于单项。拟 2 + 2 + 2 = 6；[Ch28 Mid-training](../../../../../books/part-04-training-system/28-pretraining.md#mid-training能力生产链中的独立阶段)已有混合比例、曝光、双路回归及污染警戒，不重复写。 |
| #589 [Demonstration Replay / RdSca v1](https://arxiv.org/html/2310.19572v1) | §3–4 向前复制后续示范，再以受限滑窗屏蔽直接重复读口并保留 SOS；区别于只挑范例或直接改用双向注意力。T2 的 LLaMA-65B 普通、简单重复、RdSca、去 SOS 为 59.83/60.18/64.96/32.20；双向两支 45.15/44.32，估计随机 43.06。T1 的 MMLU 均分升而 STEM 51.84→51.57。重放和定制可见性付费，未测线上 TTFT、cache 复用或确定内部因果。拟 2 + 2 + 2 = 6，需 Ch14/74 对读确定 owner。 |
| #676 [What'sUp v1](https://arxiv.org/html/2310.19785v1) | §2.1–2.4 与附录 T3 对对象身份固定、只改关系的 img/caption 组分报普通、pair、set 成功；普通均分不能保证关系配对一致。自然图数据与小场景不是同分布。§4.3/T2 的 CLIP ViT-B/32 增加 COCO/GQA 专项数据后二者 47.4→63.9、46.9→59.5，却在 What’sUp 31.0→26.7；LAION 词面筛选及负例也未普遍改善。所测早代 VLM 不证现代模型缺空间能力。拟 2 + 2 + 2 = 6；作者仓提示后发代码，历史仓创建不证结果正文早发；需独立日期核验和 Ch66 成对视觉诊断对照。 |

## 日期线索与剩余筛选

- #24 ChainPoll：[作者 Galileo 原文](https://galileo.ai/blog/chainpoll)标 10-25，已陈述同一重复评分和 RealHall 并链接研究。10-31 v1 的 §5/T3、T4 是 open correctness AUROC .772 vs .670、closed adherence .789 vs .675，T5 的 5 与 >20 是每例调用而非 token 或墙钟；并非校准。未见本窗实质变更，先排除，独立需对照作者原件和 v1 差额。
- #439 LitCab、#455 M4LE、#649 Prompt/Prefix theory 的精确 arXiv v1 已读局部正文；另发现 [LitCab](https://openreview.net/forum?id=jH67LHVOIO)、[M4LE](https://openreview.net/pdf?id=IkIqzDI7ie)、[Prefix theory](https://openreview.net/pdf?id=GYOXIRXI7W)的 ICLR 24 同核心稿。OpenReview notes 请求返回 ChallengeRequiredError，不绕过；搜索日期不作公开证据。M4LE 作者仓称 10-31 发论文，仍核是否有更早公开同稿。只在可确认公开 note 日期、同期原稿或实播存档时恢复。已读段可复用：LitCab §4/6/T2 为冻结模型另用 hidden→logit bias 训练，平均 ECE .115→.093，但句级 self-consistency 局部更好，不认证阈值；M4LE §3/4/A2–3 改段落位置和所需阅读段数，但 OOM 有截断/剔除，长度任务不能直接横比；Prefix theory §4 (6–7)只约束同层同 query 的原内容 logits 与相同可见支持，不证明深层 hidden 不变。
- #565 VideoCrafter1：[作者仓](https://github.com/AILab-CVC/VideoCrafter#-changelog)分别写 10-13 制品与 10-30 技术报告，同时把后者指向 10-31 在榜的 arXiv v1。GitHub 历史请求 403；需具体早稿或当时公开链接的时钟以区分原日期口径，先不定候选。
- #47 ICAT v1 §3 以 token embeddings 拟合均值/协方差选择跨集示例。Gaussian 对线性映射封闭不能证明换编码器后距离不变，原 Eq.3 上界链也不足；还需读实际任务基准决定实证差额。#82 LLMSTEP v1 §§3–4 给出 proof state→server proposal→Lean 验证；T1 的 64 次名义扩展用了不同搜索策略，T2 仅 17 例且 CPU/Colab/vLLM 环境变化，不能移植倍率。需核早期制品公开与 LeanDojo 边界。
- 还需收尾 #18/45/160/186/255/580/602/623/662/675 的相关或含糊题摘及必要机制；#623 已读 §4 的能力切分、开放题 distractor 评法与数据规模反侧。重点 Replace 先看 #884/#951/#997/#1014/#1018/#1025/#1026/#1048/#1092/#1124/#1140/#1169/#1201/#1302/#1351/#1384/#1390/#1391 的实际修订信号和相邻要害段，不做整包全部旧版复审。后续送独立核验。

## 重要修订：已核的正反样例

以下均以同期 Replace 和 arXiv history 对齐精确版本，不给旧家族重新评分。尚不能代其他修订的结论。只在技术差额需要旧参照时回读同段，不遍历全版本。

| 本窗事件 | 判断和证据 |
| --- | --- |
| #1014 [PEQA v2](https://arxiv.org/html/2305.14152v2) 对 [v1](https://arxiv.org/html/2305.14152v1) | 旧稿已固定整数码训练比例向量，不重报。v2 §4.2/T5 增加组粒度对照：LLaMA-7B W3 从 channel-wise 的 PPL 6.19 到 g64 的 5.89；13B W4 从 g128 到 g64 均为 5.16，不能把组越细写成无限获益。表题的 “increases” 与具体 PPL 行和段落方向相反，按表值。只证 WikiText2、既定模型与只量化权重；更多比例参数及实际 artifact 的 metadata/consumer 仍计费，非设备峰值显存或 kernel 速度。拟纳入重要修订待独立核。 |
| #1092 [Fine-Grained Human Feedback v2](https://arxiv.org/html/2306.01693v2) 对 [v1](https://arxiv.org/html/2306.01693v1) | v1 §4.4/T2 已有细粒度反馈后信息完整度对 Preference RLHF 的胜/平/负 19.5/71.0/9.5。v2 §4.4 另给整体生成质量的人评 30.5/45.0/24.5，不是同一个数被更正，也不能并成一个胜率。对错类型、主观整体及打分所选人口不同；对地方奖励的使用不能证明普遍偏好或充分因果。拟纳入修订作针对权衡的新判断，需知整体对比口径及 Ch31/66 已有内容。 |
| #1302 [PaRO v2](https://arxiv.org/html/2310.06003v2) 对 [v1](https://arxiv.org/html/2310.06003v1) | v1 已有分组与部分冗余、HO-Ring、LLaMA-7B/65B 真实训练，不能重复收。v2 §4.1、§4.2/Fig6 和 §4.4 替换了部分环境披露和 collective 对照，增加 H-Ring 比较。v1 两 DGX、100 GB All-Gather 的 459/309ms 与 v2 16 DGX、1 GB 的 Ring/H-Ring/HO-Ring 288/183/162ms 不可合并或说成相同工作负载改进；按此 v2 三个时间计算，162 相对 288 降 43.75%，作者文字把 H-Ring 相对 Ring 的约 36.5% 错标为 HO-Ring；162 相对 183 降约 11.5%。v1 披露网卡支持 SHARP，v2 写无 SHARP，不用任一阶段外推所有测试启用 SHARP。v2 图6中 7B 的 IIG 接近 MiCS，65B 某些对照 OOM；条件为 DGX A100 80 GB、mixed precision、C4、长度 512 与列明 micro-batch/accumulation，不能宣称通用加速或收敛等价。现有 Ch39 已写分片域与同步域分别选；新证据拟仅报告际口径。 |
| #1384 [ControlLLM v2](https://arxiv.org/html/2310.17796v2) 对 [v1](https://arxiv.org/html/2310.17796v1) | §4.2 外显澄清评价不考虑正确工具和参数仍因工具能力失败；T5 自适应方案的 overall 0.94→0.93，Beam 参数正确/错误也从 1.00/0.00 变 0.99/0.01。旧版已有工具图和搜索策略，不重说新机制；本次只保评价权限与数字修正，绝不当真实需求达成率或执行安全保证。还须对照两版评价细节确认差额的直接原因是否披露，仅审通用、良性工具评价，不提供可操作的攻击流程。 |
| #1391 [DSG v2](https://arxiv.org/html/2310.18235v2) 对 [v1](https://arxiv.org/html/2310.18235v1) | 轻量不变项核验：两版都有原子问题 DAG 的相同机制，附录 T7 的三个 VQA 系统与八类来源数值相同，不是新增测量，标题补了 To。仍须检查 v1/v2 关键评价段与修订动机后才能关闭，不在此做终局排除。 |
| #997 [Language Models Meet World Models v3](https://arxiv.org/html/2305.10626v3) 对 [v2](https://arxiv.org/html/2305.10626v2) | v3 新增附录 A.7 的人工计划评估：GPT-J base / 微调的判断可完成比例为 24.0% / 62.4%，随机抽 150 个任务，三人各审 50 个，不是同批重复评分或执行成功。新增 A.8/T9 六个 SuperGLUE 子集，BoolQ 45.20→66.00，但 AX-b 57.50→54.00；原有 bAbI 两支持事实 40.48→26.08 亦保留。只支持部分计划可行性和通用回归切片，不证真实环境动作、因果反事实或总体能力无损。拟作重要修订。 |
| #1025 [MQuAKE v2](https://arxiv.org/html/2305.14795v2) 对 [v1](https://arxiv.org/html/2305.14795v1) | 原 v1 §4.3/T4 有逐实例 temporal 对照，但 v1 的 Fig2/T5 批量测试只含 MQuAKE-cf。v2 §4.4/Fig2(b)、§5/T5 增加对多批量的 MQuAKE-t 检验；GPT-J CoT 下由 1 实例到 1868 实例，MEND 38.2→4.6，冻结模型外接事实记忆的 MeLLo 85.9→30.7。故外置更可控并非不退化，也不是一般检索开销或正确性保证；不横比 v1/v2 不同的 temporal 人口。拟作重要修订。 |
| #951 [Multimodal C4 v3](https://arxiv.org/html/2304.06939v3) 对 [v2](https://arxiv.org/html/2304.06939v2) | 潜在修订信号是分发政策与露脸风险，实际对读 §3.1.1–3.1.2，两版相同的替代检测器、912 抽样、23 张可辨脸形及 6 张可能识别、core 发布过滤，没有新增这项权衡；§4 隐私说明也同。不把原有负面证据当作本窗修订，等待独立抽样确认。 |
| #1018 [WikiChat v2](https://arxiv.org/html/2305.14292v2) 对 [v1](https://arxiv.org/html/2305.14292v1) | 原 v1 已有少样本检索/核事实流水线；新版 §4 明确以同一个 LLaMA-7B 多任务学习七个子任务各自的教师输入输出，移除运行时 few-shot、融合最后两段，但检索和核验没有从运行时消失。v2 T1 模拟对话中人工评事实，学生 91.1%、WikiChat GPT-4 教师 97.3%；真实用户的新近主题不是这一评价。v2 §7.4/T2 中 GPT-4 流水线→学生是 7.4→2.3 秒/事实、26.6→7.6 秒/轮；不能把作者跨两列使用的 3.2 倍当同一指标。学生为单本地 A100 + TGI，老师为外部 API，另有 fuse、推理链裁短和 FlashAttention，不能归于蒸馏单因、不计其教师采集/微调成本或当尾延迟。拟作重要修订；需与同稿正式发表、作者仓及 Ch29/Ch76 对读。 |
| #1026 [Text encoders bottleneck compositionality v2](https://arxiv.org/html/2305.14897v2) 对 [v1](https://arxiv.org/pdf/2305.14897v1) | v1 §4.4 已有 CompPrompts 文本探针好但多模态仍差的反例；v2 §4.4–4.5 新增把第 3 节训练好的 T5 探针直接读同一 ControlledImCaps 实例。CLIP ViT-L/14 中任一字幕重建错时，Image/Text score 为零的比例 96%/83%；两条均重建对时还为 59%/47%。作者人工判重建，非先验意义上的信息界、必要条件证明或图像侧因果归因，不混用原 T4。同期 Replace 直接支持修订窗口；[正式 EMNLP](https://aclanthology.org/2023.emnlp-main.301/)是 12 月归档。拟作为重要修订，待独立校准。 |
| #884 [DEPS v2](https://arxiv.org/html/2302.01560v2) 对 [v1](https://arxiv.org/html/2302.01560v1) | 两版均已有 horizon-predictive selector、并行目标比较和环境反馈；v2 的新增证据是 §4.3.2/T4 固定控制器并改变最多重新规划轮次，各任务每档 30 次：MT1 在 5 轮与最大档均 79.8%；MT3 的 3/5/最大档 40.3/40.8/62.4，MT8 只从 0 到 0.6。末档仍受 token/环境预算限制，0 轮与非零还切换描述、解释及反馈，不能只归因于轮次数。不用附录模拟桌面操作推出物理执行。拟重要修订，需独立核 v1 旧的 selector 对照与新版轮数表。 |
| #1124 [Decision Stacks v2](https://arxiv.org/html/2306.06253v2) 对 [v1](https://arxiv.org/html/2306.06253v1) | v1 已有 observation/reward/action 的模块分解、MDP/POMDP 奖励消融及 Maze2D detour，不重报；v2 App E/T9 是条件顺序换位的新对照，单个 halfcheetah-medium-replay-v2 的 R,S,A / S,R,A 为 32.1±0.1 / 41.1±0.1。理想链式分解与有限网络的学习偏差不是同一结论；离线模拟单任务、不证一般最优因果顺序。v2 另新增 App C/T7 的 Hopper-medium-expert-v2 遮挡反侧，15 个种子、表注为标准误：遮前两个位置维度时 DS 38.9±6.2，低于 DT 的 40.4±3.2；遮中间两个速度维时 DS 81.1±6.9，TT 76.7±7.9。只报告相同遮挡下的点估计与不确定性，不授显著性或真机控制结论，且两表任务不同。F.1 保留旧证据而非新算法。已取得要比较的确版，等非作者校准。 |
| #1048 [Scan and Snap v4](https://arxiv.org/html/2305.16380v4) 对 [v3](https://arxiv.org/html/2305.16380v3) | 对看 §8 图6/7：同 Syn-Medium 轮换学习率/10 seeds、同一/三层 WikiText2 SGD 的观测，新增符号表与 Appendix B 对三类并行工作的假设/证明范围比较，不提供另一套实测或把一层结果推广到深层。仍需验证是否有影响主要结论的理论改动；不以篇幅增长代重要修订。 |
| #1140 [Block-State Transformer v4](https://arxiv.org/html/2306.09539v4) 对 [v3 PDF](https://arxiv.org/pdf/2306.09539v3) | 两版 §4.1/T1 各模型、精确 TPUv4 hours、PPL 和三种子标记相同（PG19 SH-unstruct 11.52±1.1），不是新同预算结果。混合 block attention/SSM 已在 v3；仍逐段对关键外推图与伪代码确认技术更正，不由同尺寸、相同表或 HTML 缺失宣布全文无差。 |

## 后续题摘和具名证据

这些是待独立校准的作者筛选，不修改已有候选日期；均需另核能否排除更早公开的确版正文，表外发布时间线索不作本窗原证。

- #18 [DaSLaM v1](https://arxiv.org/pdf/2310.18338v1) 拟准入 2+2+2：§3–4 将可训练 decomposer 与黑盒 solver 分开，以 solver 的结果和一致性代理反馈调拆分，而非微调 solver。§5/Table 2 固定 LLaMA 33B solver，AQuA 20.0 CoT、22.5 无反馈 decomposer、26.8 有反馈；JEE Table 3 相对 GPT-4 有胜有负，不能把个别胜场当总体优越。训练样本、人为奖励代理、多轮 solver 调用和无同 token/价测是必要边界。核作者仓与同期论文的时间，不以提交 10-21 代 10-31 日榜。
- #580 [Harvest Video v1](https://arxiv.org/pdf/2310.19554v1) 拟准入 2+2+2：§3 的图像初始权重、视频训练期 patch dropping、用于融合的文本掩蔽属于三件事，不在部署时跳掉同样 token。§4.5/T6 固定单 GPU batch128，drop .7/.9 时显存 37.3/16.2 GB，MSRVTT 微调后 R@1 48.0/47.4；T7 文本 mask .15 仅从无分支 44.2 到 44.8；T3 不做 WiSE-FT 的 retrieval 失败未给数值，勿把整体收益单归 drop。精度/显卡和实际时长从 §3/§4 受影响段核，不能外推在线吞吐。归属对照作者项目首次公开。
- #602 [LLMAAA v1](https://arxiv.org/pdf/2310.19596v1) 拟准入 2+2+2：§3/Alg.1 把学生主动选例、LLM 给真实未标注训练样本做伪标、用小型干净集重权串起，不是生成新输入。§5.1 核明 100 个人标例同时用作教师示范和重权验证（不是独立回归），50 个初始伪标样本加 9×50 次得到 500 伪标，任务模型三种子；Table 1 的 least confidence 三任务 F1 为 74.00/82.84/80.79，不能把更多伪标与只有 100 人标的对照当等训练样本；§5.3 Fig.4 重权对 CoNLL03 的增益弱。无同预算全链成本比较，也不把人工复核、训练搜索和教师调用省略。正式会议归档晚于本窗，第三方 10-30 日期不代首次公开；仍需定点看作者仓的更早发布是否只为代码或实际有相同评估。
- #160 [Personalised Distillation v1](https://arxiv.org/html/2310.18628v1) 拟准入：学生当前错误改变 teacher 指导的人口，而非仅扩固定答案簿。§5.2/T4–5 的 6B/16B 配置下，语义相似由 GPT-3.5 评分并非污染事实；CodeGen16B/MBPP pass@1 有较差切片，清洗人口后结论改变。混入大量通用合成示范在部分设定退步，需绑定各训练与推理轮数，核 §3 的生成接口和等预算情况再结束。
- #186 [N-Critics v1](https://arxiv.org/pdf/2310.18679v1) 拟准入的反证是 critic 数量和能力不是一条轴；§4 的 400 样本/集、至多 3 次 revision、两次不变提早停，事实任务中 13B critic 不改善甚至退而作者改用两种 70B。F4 仅 TriviaQA，表 2 的跨 ChatGPT 项引自旧工作，不能作受控模型对照。是否有足够 novelty 或已有较早同配方，需看完整方法和适用边界决定。
- #255 [Lottery-DDPM v1](https://arxiv.org/html/2310.18823v1) 拟准入：§3/Alg.1 按模型深度分配非结构化稀疏率，迭代训练/回绕；CKA 关联不证明前层因果不可剪。§4/F2 是 CIFAR10/100/MNIST 的 FID 与 sparsity，99.4% 仅个别示意；90% FLOPs 陈述没有端到端 kernel/服务证据，且没验证反向扩散时按步切子网。继续核附录的基线、硬件和成本。
- #45 [Apollo v1](https://arxiv.org/pdf/2310.18369v1)、#662 [CoEval v1](https://arxiv.org/pdf/2310.19740v1)、#675 [CustomNet v1](https://arxiv.org/html/2310.19784v1) 已定位 T1、§3–4 或 T1 的对照，需补明确准入比较：风格目标提升可降低文本图像对齐；人先修任务 rubric 然后修实例并不证明免锚定偏差，3 个数据集×50 query，5 个评审不是 5 个独立任务；CustomNet 需要绑定训练构造、观察视角与 identity proxy，不能用作者表中人评列与文字不一致的两个数字替代。

## 证据日期的定点补查

- LLMaAA [作者默认支](https://github.com/ridiculouz/LLMAAA/commits) 六条可枚举：最早 10-18 的 [eec59ef 补丁](https://github.com/ridiculouz/LLMAAA/commit/eec59ef128fc873c2ec060d3e3751af6cad2515d.patch) 只创建题名/仓说明，没有论文链接、机制、评估或代码。源码和数据说明在 12-21 提交，正式归档 [ACL Anthology](https://aclanthology.org/2023.findings-emnlp.872/) 为 12 月。该对照排除“10-18 仓即同核心稿公开”这一线索；不以 Git 时钟或第三方聚合器推全渠道时间，公告仍按 10-31 的同期 #602。
- VideoCrafter1 作者回顾将模型/技术报告列在 10-13/10-30，但 [10-30 19:40:33 BJT 的确切差分](https://github.com/AILab-CVC/VideoCrafter/commit/0682769ed59eebe5b4e0d92013c59a155263d0a3.patch) 只添加项目页、技术稿链接尚为占位；[10-31 12:29:46 的作者差分](https://github.com/AILab-CVC/VideoCrafter/commit/f522e7f6beea6faad3af72043e55506b4d98bc55.patch) 才改成 `2310.19512`。这分别是 README 的事实，不是 Git 提交就证明实际可见时钟。不能以 10-13 已有模型/样例排除 10-31 日榜公开的、此前具名入口未提供的技术比较。[v1 §3.2/Eq. 7/Fig. 5](https://arxiv.org/html/2310.19512v1#S3.SS2) 的读出是同 query 分别对图文两组 key/value 归一后相加，不是拼成长同一池；全 patch vs CLS 属定性。Table 1 是不同 T2V 版本和跨模型的评价，不是 I2V 分支消融；23.08→23.10 对齐分 51.29→66.76，时间一致 56.36→60.36，仍低于另一个系统的 69.71，不能把跨版本增益归给双路注意力。约 2 秒指生成长度，不是推理时延；需付条件投影和跨帧多步去噪。继续核同期项目原档的同命题及后续独立日期判断，适用时只收原技术稿增量。

## 第三批定点续查

- #884 **更正前面的拟准入因由**：[v1 §4.3.1 表 3](https://arxiv.org/html/2302.01560v1#S4.T3)早已有 0/1/3/5/最大轮数和相同工作负载的比较；[v2 §4.3.2 表 4](https://arxiv.org/html/2302.01560v2#S4.T4)不是新增这组消融。MT1 的 5 轮从 80.23 改为 79.8，最大档 79.77 写作 79.8；MT5 的 3 轮从 2.84 改 3.2，不只是全表统一四舍五入。新文字澄清最大档仍有限（Codex 约 7–8 轮）和每条件 30 次；不说明数值重跑原因，不能授重新测量或新的机制归因。待独立判断这项局部校正是否改变足够重要的结论。
- #1026 [v1 §4.4](https://arxiv.org/pdf/2305.14897v1#page=7)已有 prompt 类型层面对应与「探针较好仍未改善跨模态」的定性对照；[v2 §4.4–4.5](https://arxiv.org/html/2305.14897v2#S4.SS4)确增同一 ControlledImCaps 条件的 T5 重建与两项评分。对 CLIP ViT-L/14，任一字幕人判重建错时 Image/Text Score 为零的比例是 96%/83%，双正确时仍为 59%/47%。这不是理论必要性（错分组也有非零例），不隔离视觉编码器或探针训练的影响。不把旧表复计。拟保留有针对性的版本增量，待独立校准与 owner 比对。
- #255 [Lottery-DDPM v1](https://arxiv.org/html/2310.18823v1#S4)目标为训练后选择非结构化子网，不是按扩散时步动态变更。附录为 DDPM U-Net 默认超参、8 A100、25 轮裁剪，不能把搜索训练省略或以 90% 理论 FLOPs 替墙钟。[同期项目存档](https://web.archive.org/web/20231031043738id_/https://github.com/osier0524/Lottery-Ticket-to-DDPM)确见代码及与彩票假设相同的仓名；固定 HEAD `0875d3f` 的 [README](https://raw.githubusercontent.com/osier0524/Lottery-Ticket-to-DDPM/0875d3fc907cc235997d54ae7b848d1d412f78d0/README.md)早有示例，提交时钟为 8 月，不足以证明当时公共可读。CDX 只恢复当窗内回放，README 未载论文确版图 2 的三数据集对照。只考虑对应论文比较增量；仍须对旧 notebook/脚本的设计与论文采用命题定点去重，不计代码发布。
- #186 [N-Critics v1 §4](https://arxiv.org/pdf/2310.18679v1#page=6)所测事实任务的弱 critic 反退只是有限样本和迭代终止条件下的反例；[同作者 R0-FoMo 旧题稿 4uiOPSvbN6](https://openreview.net/pdf?id=4uiOPSvbN6#page=3)可定位同 ensemble、聚合及 stopping 机制，另有 [FMDM 同题稿](https://openreview.net/pdf?id=L7vC3OYb2p#page=1)。目标 forum 触发验证、同期 exact CDX 空，不以搜索索引日期定稿公开时间。只在取得带公众可读时间的原件或 v1 独有的必要实证对照时重开，不用两份匿名/会议聚合证成“此前没发”。不记录复现风险素材。
- #623 [Instruction Tuning Dynamics v1 §4–5](https://arxiv.org/html/2310.19651v1#S4)：表 3 的 7B/epoch 15/0-shot，40k 不混、混 2.56k、混 41k 的 AGIEval 为 38.85/39.88/34.38，CMMLU 为 37.53/37.74/35.34；样本量和来源同时变、固定 epoch 不等 token 预算。开放题是教师给定答案对干扰项的得分，不是自由生成能力测量。发现 [ICLR 同题匿名稿](https://openreview.net/pdf?id=Mm3TSPRUKc#page=1)已提分能力规模分析；论坛/正文路径出现验证，exact CDX 空。需同期公开版本（尤其表 3）或只属于 v1 的实质差额，不用更晚的 ACL 稿回填。
- #675 [CustomNet v1 §4/T1、Fig.5–6](https://arxiv.org/html/2310.19784v1#S4)：明确视角条件、输入拼接与双 cross-attention 是不同控制，去除条件的例图未给独立几何误差。正文写 View/Text 64.67%/67.84%，表 1 列 0.5912/0.6633，不能当同一人评分母；256² 和不支持非刚体仍是边界。已定位 [ICLR 同题匿名稿](https://openreview.net/pdf?id=cijOBlCxMa#page=1)及[其具名附件](https://openreview.net/pdf/f478c1b401d791836d30a61798cbf3ae3e9499a4.pdf#page=7)有同人评文字；exact CDX 空，公开 11 月 1 日后创建的实现仓不证明早期项目网页状态。先不增正面证据；须同核心正文可见时钟，或相对匿名稿的实质新对照及原始人评口径。
- #47 [ICAT v1 §3、§4.1、表 2](https://arxiv.org/html/2310.18371v1#S5)拟 2+2+2：在固定 GPT-3.5-turbo、动态组 k=6 下，WQA 的 random/kNN/FTD 是 29.41/30.69/36.00；SvAmp 的 kNN/MMR/FTD 同为 80.70，不写统一增益。WQA 是 cover-EM，FinQA 则 exact match；转移集借用已有人工分解或理由，并非完全无人标。估协方差、选例与每次上下文调用都付费，无端到端费用对照。Gaussian 对仿射变换封闭不意味着跨编码器距离保持；两对分别各差至多 `epsilon`，一般三角不等式只能给合计 `2*epsilon`，不证明排序稳定。只取实验，不采理论措辞。两位作者当前目录只给 arXiv 专条，不从搜索拼接到的其他论文 OpenReview 链接推导早稿。
- #82 [LLMSTEP v1 §§3–4](https://arxiv.org/pdf/2310.18457v1#page=3)：作者 [8 月 18 日公开帖子](https://leanprover-community.github.io/archive/stream/219941-Machine-Learning-for-Theorem-Proving/topic/llmstep.html)链接可用早期制品，同社区实际试过 widget，并讨论拆开生成与检查的部件；不能把当窗 v1 再称工具首发。作者 11-01 UTC 在同串将运行时与定理评估列为 v1.0.0 相对旧工具的新证据，链接同论文；这个后续帖子不调整同期榜公开日。拟单审本窗首次证据：表 1 为无检索基准，Pythia 2.8B 的 `1×32`、`2×32` 在 mathlib4-test 为 47.6%/50.1%，ReProver `1×64` 为 48.6%；分支结构与内存限制不同。表 2 仅 17 题的请求回时，CPU、Colab 与 vLLM 还换模型/后端，不能提炼同硬件加速或验证系统的数学正确性保证。待独立核旧制品未带这组同条件端到端评估。
- #662 [CoEval v1 §§3–4、表 5](https://arxiv.org/pdf/2310.19740v1#page=6)确分任务 rubric 与逐例评分：ELI5 专家对初拟准则接受/删除 34.78%/43.48%，对应普通评审 61.76%/26.47%，不能互换，也不证锚定偏差消失。[同期 10-31 05:02:40Z 公开仓回放](https://web.archive.org/web/20231031050240id_/https://github.com/qtli/CoEval)已展示 [`0409d0e` 的 README](https://raw.githubusercontent.com/qtli/CoEval/0409d0e15e50c953d37ac6b3fb18c5e5f19c8414/README.md) 所写 06-30 开放 pipeline 与评价数据、三个任务及双层审查；[本窗补丁](https://github.com/qtli/CoEval/commit/8b98295ac135c2a0a9367ff1e32be28670223078.patch)只改 BibTeX。作者声称制品早公开，不把 10 月 arXiv 当机制首发；早版 README 未给按专家/普通人分列的表 5，须判断早放的数据或同期正文是否已披露同一比较。只按可能独立的评价差额续核。

## 后续相邻版缩小范围

- #1169 SPAE [v2](https://arxiv.org/html/2306.17842v2)→[v3 §4.2/T3](https://arxiv.org/html/2306.17842v3#S4.T3)：被冻结 LLM 可通过额外 codec 消费 lexical token、无需反传到 LLM、渐进生成均已有。v3 真实新增 Real-Fast-VQA 定量表，1/3/5 inner shots 的 Frozen 为 7.8/10.1/10.5、SPAE-PaLM 为 14.3/15.9/15.1；后两档显示非单调。对照改变底座、prompt 与输入表征，不是独立量化消融。拟仅收新版评价，不沿用 v2 的旧图为新证据；v3 新增的费率/制品主张不在本次采用范围。
- #1201 Complexity Matters [v1](https://arxiv.org/html/2307.08283v1)→[v2](https://arxiv.org/html/2307.08283v2)：提取的 35 个表格行相同；v2 的 Remark 3.2 新将有界生成器类的 toy case 联系到 complexity scaling、试探性联系迭代生成，不能当新的 diffusive sampler 证明或 FLOPs 测量。待对读重写的附录 A.3 与 v1 的存在性假设，判是否有改变原理论许可的证据；已有 DiT 结果不重复。
- #1351 Segmented Sequence [v1](https://arxiv.org/html/2310.14633v1)→[v2](https://arxiv.org/html/2310.14633v2)：46 个表行和 8 个图表说明相同，52 个提取正文段只一个引言段措辞变，仍是保留原位置且让训练见跨段距离的同一方法。保守拟排除本窗独立增量；不审 2024 v3，也不称二进制同一。
- #1390 Personas [v1](https://arxiv.org/html/2310.18168v1)→[v2](https://arxiv.org/html/2310.18168v2)：精确两版 HTML 的 16 个表行、16 个图表 caption 和 72 个提取正文段无变化；需以 Submission History 的本窗版和重要差额条件判断，不能读后来的 v5 补全，不以 metadata 日期冒充新的真实性证据。
- #1391 DSG [v1](https://arxiv.org/html/2310.18235v1)→[v2](https://arxiv.org/html/2310.18235v2)：83 个表行、24 个图表说明相同；唯一已定位的方法相关正文差是 TIFA160 溯源句调整，评分依赖关系、同 prompt 人评分布与已有消融不重收。作代表排除供独立抽核，不称两 PDF 逐字相等。

## Replace 定点续查：工具、训练与评价

这些都是当日 Replace 的相邻版对照，不采用其提交日或后续正式版替代本窗事件日期。以下新增证据待非作者校准；不是新家族，也不是整日报复核。

| 榜位与精确版本 | 实质差额与复核边界 |
| --- | --- |
| #1073 SheetCopilot [v1](https://arxiv.org/html/2305.19308v1) → [v2 §5.6/Table 4、App D.2](https://arxiv.org/html/2305.19308v2#S5.SS6) | 新增工具粒度消融，旧稿的状态机、观察闭环、文档注入不重收。同 GPT-3.5-Turbo，在 221 项中的 43 项图表题，合并创建/设置原子动作后 Exec@1 91.7%→79.1%，最终表格 Pass@1 43.3%→37.2%，但动作数相对参考的中位、P90 分位比 1.25/1.67→1.00/1.50。另 41 项格式题拆分后 Pass@1 9.8%→12.2%，不是同一分母。动作计数会随接口定义变化，且文档复杂度和参数空间也变；不写高粒度必然失败、墙钟或安全保证。 [正式稿表 4](https://proceedings.neurips.cc/paper_files/paper/2023/file/0ff30c4bf31db0119a6219e0d250e037-Paper-Conference.pdf#page=10)可作内容复对，不拿会议标签倒填公开日。Ch78 对照现有工具粒度，不重复已有观点。 |
| #1192 InstructMining [v1 表 4](https://arxiv.org/html/2307.06290v1) → [v2 §§2.3、4.2/Table 3](https://arxiv.org/html/2307.06290v2#S4.SS2) | 旧版已有用特征估计数据质量并训练复测。v2 新增加的不是质量评分本身，而是对样本规模加成本搜索；OpenOrca 搜出的 2,532 条 MT-Bench loss .699，固定取 1,000 高分 .711、20,000 高分 .730；另一 Self-Instruct 指标 2,532 条 .973 反而差于 1,000 的 .958。搜索与评价都接触该 MT-Bench 切片，不是独立留出；表列特征/规则与训练时间，不能只计单次终训。非等训练 token，不证通用最优规模、必然 double descent 或各任务个人偏好。对读 Ch27/29 是否已有数据量与多目标留出约束。 |
| #834 SimSCOOD [v1](https://arxiv.org/html/2210.04802v1) → [v2 §4/Tables 1–3](https://arxiv.org/html/2210.04802v2#S4) | 旧题稿已有长度、语法、语义人为 OOD；新增以各自全数据微调作为分母的 FT/LoRA、预训练底座与少量相关样本对照。CodeT5 text-to-code 全量 exact match 的 FT/LoRA 为 22.15/21.65，而长度外推的相对值为 0/24.99%；后者不是总体正确率，也不能由字符串一致衡量实际行为。Code Llama 只有 LoRA 一列，不把它当相同底座的 FT 反事实；少量可代表样本、特定划分、等不等 token 预算都要说明。仅保留正常代码任务，不能推出所有 SFT、方法保密性或生产泛化。 |
| #1063 KARD [v1](https://arxiv.org/html/2305.18395v1) → [v2 §6.1/Table 7、§6.3](https://arxiv.org/html/2305.18395v2#S6.SS1) | 旧版已有知识检索与理由蒸馏，不重收。新增加在两个数据集上的传统 RAG+理由蒸馏对照；StrategyQA 的 T5 Base，以知识增强微调、RAG+RD、完整 KARD（带 reranker）分别为 52.11/54.24/56.57。不能视为仅替换可训练 reranker 的单因素因果比较；检索费用、训练代理、过长文档和检索错误仍在。医学题只记项目范围排除，不采领域操作内容。仅在一般检索证据边界下拟收，不替代 Ch76 的证据链。 |
| #1068 Nested Diffusion [v2](https://arxiv.org/html/2305.19066v2) → [v3 Appendix B/Fig.11](https://arxiv.org/html/2305.19066v3#A2) | 同一 ImageNet 200 NFE 的 FID 面积/终态表没变。新版新增 Sec.4.2 文生图的中间预测到**同一次最终结果**的 LPIPS、DreamSim、MSE 和图像 CLIP，另有实现参数和定性分析。衡量早期显示是否近似自己的最终结果，不等于中间质量或用户一致性，不能把 NFE 偷换成实时响应或证明可任意中断后无损。拟作正例待独立确认，且不能复计模板与旧 FID-AUC。 |
| #1090 Flip-Flop [v1](https://arxiv.org/html/2306.00946v1) → [v2 App B.3、Fig.14、Fig.17](https://arxiv.org/html/2306.00946v2) | 提出了旧主张的新增可核对反例：合成写/读序列中，若只看单头最大权重，会出现读对但最高权重并非目标写入；训练序列长 500 的可视化对更长序列有权重漂移。不是注意力权重普遍无解释性、现代 LLM 实证或证明真实上下文容量。旧版的错误率、稀疏正则与数据多样性不重复；重点独立确认新版图是新可观测证据、非只改编号或 caption。 |
| #1140、#1144、#1356 代表排除 | Block-State Transformer [v3](https://arxiv.org/html/2306.09539v3)/[v4](https://arxiv.org/html/2306.09539v4)精确 HTML 的 172 个提取段、表行、图注与标题相同，未找到改变同预算对比或状态交接的变化。Adaptive Testing [v1](https://arxiv.org/html/2306.10512v1)/[v2](https://arxiv.org/html/2306.10512v2)唯一定位的实验段差别是加上测试日期和代码、数据链接；不重复计自适应机制/实验。Federated LLM [v1](https://arxiv.org/html/2310.15080v1)/[v2](https://arxiv.org/html/2310.15080v2)定位到新增会议接收说明；同本窗不以收录作为训练结果。以上是定位过的内容范围，不声称两份源码或 PDF 逐字相同。 |

## New 和 Cross：系统侧定点续查

按同期榜位置记录；机制、对照和边界是作者证据，等待非作者校准。用绝对压力和反侧核，不用摘要倍数替原表。

| 榜位与确版 | 审阅结论、限制和下一步 |
| --- | --- |
| #272 [SiDA v1 §§3–4、Table 3/4](https://arxiv.org/html/2310.18859v1#S4) | 拟 2+2+3：预取权重可保持原 router，但 SiDA 学到的批次表直接消费专家和权重预测，绕过原路由，不是路由不变的预取。大多 A100 80 GB + Xeon；Switch-base-128 的 SST2 全量微调/SiDA 为 93.57/87.04，MultiRC 为 59.95/55.49；表内 fidelity 92.56%～93.02% 与正文概述冲突，以原行算，不接受普遍「不到 1%」。表 4 的 top-3 hit 与最终任务分数、推理的实际 top-k 不同；128/256 在短句与 MultiRC 的吞吐变化也不同。性能收益伴预测器离线训练、主存、搬运和等待；不能外推 decoder-only 多节点或精确 logits。仅以旧稿作为本案；[正式 MLSys 2024 稿](https://proceedings.mlsys.org/paper_files/paper/2024/file/698cfaf72a208aef2e78bcac55b74328-Paper-Conference.pdf)与当前代码不当旧稿，仍核作者仓的最早可见发布及 Ch21/56 对照语义改变的既有内容。 |
| #96 [MOSEL v1 §§4–7](https://arxiv.org/html/2310.18481v1#S7) | 拟 2+2+3：按 job 的准确率目标离线枚举统计质量、模态/批大小耗时，再在队列压力下换成速度更快且仍达估计下限的组合。估计下限不是每条样本正确。单 A100 80 GB、五个模型先驻留，按历史社交流量的时刻重放到不同 QPS 档，任务准确率目标随机分配；低负载吞吐接近，较快的 MMSA 在该场景收益更小。§7.3 的在线优化 12～80 ms 依赖有积压时与 worker 重叠，不把后台时间免掉；§7.4 延迟高估时提前丢弃工作，不能承诺未知模态、冷启动、多租户或平均准确率的无条件 SLO。与 [2024 正式稿](https://aclanthology.org/2024.emnlp-main.501/)分开，弱的非模态基线与作者概述倍数不写为普遍结果。拟对照 Ch56 质量可协商的接入、调度条件。 |
| #563 [SparseByteNN v1 §§3–4、Table 3/4](https://arxiv.org/html/2310.19509v1#S4) | 拟 2+2+2：采用能被 ARM 固定向量宽度消费的结构，让细粒度分组成为可实测工作量，而非用非零系数数替运行时间。T4 Qualcomm 855、MobileNet-v1 的 MNN 对照关闭两端不共有的稀疏 depthwise，dense 已有 3.21% 框架差；30% 稀疏的 22.30% 仍是框架比较。另 T3 的准确率/时延对照不可并作同平台同处理的数据。重训、格式/布局、稀疏分布、访存复用和横比实现都付费；不是 GPU Tensor Core 或 LLM 吞吐结论。旧方法/公开时钟及章节已有的「格式与消费者」边界需独立对照。 |
| #747 [DMaaPx v1 §§4–5/App B](https://arxiv.org/html/2310.19653v1) | 暂隔离。生成样本来自在原训练数据上预训的扩散教师，非新增真实观测；按等 effective epochs 对照原样本、普通/调优增广，不等 Teacher+student 的总预算。表 3 CIFAR-10 的正常/合成 generalization gap 为 0.49/0.50，且普通增广的 amortization gap 0.11 小于合成 0.31；不能推广写所有指标同时赢。发现 [ICLR 同题匿名稿](https://openreview.net/pdf?id=pyW37euNXb#page=8)已有同机制与有限样本交替重复实验，论坛要求验证，不绕过。只以旧稿公开时间或 v1 独有实质差额重开；不采风险方法，也不计入 Books。 |
| #635 [HyPE v1 §§3–4](https://arxiv.org/html/2310.19676v1#S3) | 代表排除待抽核：附加 Q/K 分量可把双曲位置偏置写入点积，某些距离/取参下近似 ALiBi；实验节明确未验证。不能拿避免显式 L² bias 当作实测低精度稳定、kernel 加速或长文能力。只有分布外距离/精度、真实 FlashAttention 兼容或独立成本对照入窗时再考虑。 |
| #426 [Test-Time Adaptation v1 §4/Tables 1–3](https://arxiv.org/html/2310.19177v1#S4) | 目前不拟入：限冻结 BERT 的两语料分类与既有测试，分开原本判对的干净样本留存与特定子集的纠错率；不适用通用生成/RAG，略过全部可操作攻击内容，未见独立验收与运行成本改变的问题。 |

Cross 的 78 个题名已逐项读；额外核了 #747 的确版和同题线索，#713 属统计学习参数量解释、#724 属多层低秩矩阵秩分配而非可部署量化/切分、#744/#746 各为专门语音分离与提取、#749 为图像压缩分类的特定联合编码，仍需对边界含糊项做摘要去留后才关闭 Cross。#741/#761 范围外，不摘取流程和实验。New 的 Serving/压缩候选与上述代表排除已转为确版证据，不由抽取标题宣称全栏完成。

- #272 [作者代码仓登记](https://api.github.com/repos/timlee0212/SiDA-MoE)创建于 2024-04-13，2023-09～10 默认支的[定点查询](https://api.github.com/repos/timlee0212/SiDA-MoE/commits?since=2023-09-01T00:00:00Z&until=2023-11-01T00:00:00Z)为空；[杜克作者目录](https://cei.pratt.duke.edu/people/zhixu-du)分别列其 arXiv 预印本关联。只关闭「现有仓就是窗前该制品」线索，不用 Git 时间替当窗公开。已获[非作者校准](CALIBRATION.md#系统侧独立校准sida)，并核对 Ch21 相邻段已有「路由预测只给缓存」及「缓存状态改变选择即语义变化」两层。日报保留 SiDA 精确对照，不新增 Books 规则。
- #563 [作者仓唯一初次提交](https://api.github.com/repos/lswzjuer/SparseByteNN/commits/e700d2cd56ed885158fc73407f74577d5c75cba9)为 2023-04-07，两行项目题名，无实现、机制或表格，不能视为同证据早发；v1 写代码将提供，不宣称当前实现可复跑。两件及 #96 的 DOI 登记在北京 10-31，均晚于实际榜捕获；不作为首公开秒级时钟。

### 状态观测、有限搜索和评价续核

- #11 [AllTogether v1 §§4、5.2–5.3/T2–3](https://arxiv.org/html/2310.18331v1#S5.SS2)，拟 2+2+2、仅报告。固定 GPT-4 的离线测试，对已经筛选的 Mind2Web 页面候选，把动作历史、局部 HTML 与任务拼为条件。历史 7/3/0 步的总体准确率为 64.73/39.46/40.42，不能写成严格单调；HTML 半径档位 3/10/25/40 的准确率为 73.90/66.92/54.80/42.34，但作者另有按最大长度截断时 64.73，不能合成一条连续的效益曲线。正例召回与总体准确率分母不同；不能当作事件实时观测、执行成功或吞吐。按同期 New 确版，不用 10-20 提交时钟作公开日；定点题名、作者未查到更早同核心公开稿，若出现则重开。运行时已有“观测范围不同则结果不同”，本次不写私有 HTML 半径阈值。
- #356 [LMEA v1 §§III–IV/T1–2](https://arxiv.org/html/2310.19046v1#S4)，拟 2+2+2、仅报告。保留传统可计算评分和有效解约束，把群体候选的重组/修改交给模型，不是让模型判目标值。群体 16、最多 250 代；rue-15 的相对最优差 0.06 对 OPRO 5.23，但 rue-25 为 18.72、普通 nearest insertion 1.41，说明弱的 LLM 基线获胜不等于比任务算法好。表 2 同设置 rue-20 动态/初始固定温度 3.94±1.54/11.82±2.21，未给所有采样轨迹的配对分母；原文代数、候选可用率和费用不能换成等墙钟、等 token 比较。仅保留组合搜索的预算反证，无一般最优或 Agent 自主演化结论。
- #485 [ROME v1 §4/Table 3](https://arxiv.org/pdf/2310.19301v1#page=7)，拟 2+2+2、仅报告。将物体存在、属性和与典型世界先验冲突的关系拆成不同分母。1,563 项来自生成与人工收集，再经筛选。LLaVA 在表中的物体识别为 98.34，要求联合纠正常识与属性/关系的评分却只有 0.13；InstructBLIP 对应 94.75/63.72。不同预测形态、解析、先验和源样本混合，不把结果归因某个视觉组件，也不泛化到真实分布。[正式稿](https://aclanthology.org/2023.findings-emnlp.683/)另记 12 月，不代同期 New v1；仍核作者仓早期是否具同样数据及评估。
- #671 [MM-Vid v1 §§4–6、Fig.6](https://arxiv.org/html/2310.19773v1#S6.SS4.SSS3)，拟 2+2+2、仅报告。用场景切片、画面摘要与语音转录中间产物降低后级一次消费长视频的要求，但会失去局部画面细节、短事件或时间轴可核性。图 6 的 5 名有正常视力评价者给生成/人工音频描述的清晰准确性评分为 7.83±1.24/8.90±0.74，时间同步为 8.53±0.58/8.59±0.95；不同问题，不做平均或写人机等价。论文的实时应用例不提供匹配的实时成本/尾延迟。[作者项目页](https://multimodal-vid.github.io/)能复见模块，不含足以定更早公开日的时钟；只认同期 New 的 v1，按项目页是否有窗前同核心公开记录定点去重。
- #732 [DAVT v1 §4 Prop.4.2、§6.1 Fig.1 与 §6.2](https://arxiv.org/html/2310.19384v1#S4)，拟 2+2+2、仅报告，限正常回归评估。指标可随历史数据更新，但当前批次仍要保留原假设下的条件校准；符合假设的非负过程使任意停时的一类错受 `alpha` 约束，不是后验、模型准确率或未越界即同分布。合成 Blob 的固定 batch 90 比较里，swap+projection 与 E-C2ST 最强，swap 单独对独立样本弱；附录的同观测对内依赖改变功效。条件独立实验另要求已知 Model-X 条件采样，不能移植到任意生产漂移、反复看 dashboard 或小样本决策。[正式会议稿](https://proceedings.mlr.press/v238/pandeva24a.html)晚于同期 Cross，仅核同家族而非搬用新版结果。
- Cross 其余例：#697 核 [2021 PMLR 原稿](https://proceedings.mlr.press/v139/jarrett21a.html)，逆决策拟合机制已公开，不重收；#749 [v1 §4.2/Fig.4](https://arxiv.org/html/2310.19675v1#S4)的截断比较重新训练或微调模型，仅在 CIFAR 与特定 CNN，不能当固定部署模型切换 activation 宽度的边缘通信证据，排除。

**两项早期工件补证：** ROME 作者仓 [10-19 的不变 README](https://raw.githubusercontent.com/K-Square-00/ROME/2f725753a2fbc92cfc63abd298568979103794f0/README.md)明示数据/实现待发布，未列表 3；[当前查到的首个同期仓快照](https://web.archive.org/web/20231031210945id_/https://github.com/K-Square-00/ROME)在 BJT 11-01，不倒推旧树何日公开。#485 拟收的是确版的对照，不写为仓/数据首发。MM-Vid [10-30 18:25:12Z 的项目树](https://raw.githubusercontent.com/multimodal-vid/multimodal-vid.github.io/fc0c61126c47f73c0f63e71162dc2b8dc3b15541/index.html)当时还只有 arXiv 首页占位，已有流程与摘要；时钟已属北京时间 10-31，却仍不证明网站何时对外。可检查的[实际站点回放 10-31 04:17:54Z](https://web.archive.org/web/20231031041754id_/https://multimodal-vid.github.io/)属本窗，含确切论文链接、流程图与示例，页面没有 §6 双人群用户研究的该定量比较。更早树含图和 demo 也不作为可见日或论文证据；#671 拟只收 v1 的限域评估/接口证据，绝不称网站或全部流水线首发。

## 12-12 定点证据续办

仅北京 2023-10-31，复用[同期官方 CS 榜](https://web.archive.org/web/20231031040902id_/https://arxiv.org/list/cs/new)，New 用精确 v1，#1188 只处理当次 Replacement 的增量；不改 Books 或旧候选日期。

- #114 [MTS3](https://arxiv.org/html/2310.18534v1#S6) [同题 OpenReview](https://openreview.net/forum?id=fY7dShbtmo) 的官方题名 API 给 `odate=1698949773118`（北京 11-03）。旧研讨会和录用不证明已向公众给出同表；只采指定视距及 NLL 反例，早期公式不作定理，v2 纠错保持原日。
- #255 [Lottery-DDPM](https://arxiv.org/html/2310.18823v1#S4) 的[同期仓回放](https://web.archive.org/web/20231031043738id_/https://github.com/osier0524/Lottery-Ticket-to-DDPM)和[固定 README](https://raw.githubusercontent.com/osier0524/Lottery-Ticket-to-DDPM/0875d3fc907cc235997d54ae7b848d1d412f78d0/README.md)已有前期配置、样例、静态幅值裁剪和 FID 代码；独立恢复的固定代码用共有百分位，不等于论文按深度分配。未核到图 2 的三基准定量曲线。只采用本窗确版比较，不断言代码首发；匿名 API 未取得完整历史树，如果出现早期同一图表，定点重查。
- #429 [FTP](https://arxiv.org/html/2310.19182v1#S4.T1) [同题 OpenReview](https://openreview.net/forum?id=Tb7np0MInj) `odate=1698949714906`（北京 11-03）。10-29 作者仓有实现、未见同正文对照，提交不是公开时钟；不重收早期 TPGM。
- #453 [Tropical](https://arxiv.org/html/2310.19232v1#S3.T1) [同题 OpenReview](https://openreview.net/forum?id=v15z3FzZGu) `odate=1701459771176`（北京 12-02）；此前 10 月字段是录用。正式稿和原论坛归同源，只记图表对照。
- #1048 [Scan and Snap v4](https://arxiv.org/html/2305.16380v4#S3.SS3) 相对 [v3](https://arxiv.org/html/2305.16380v3#S3.SS3) 的§3.3 仍是无位置编码、长序列极限与 decoder 快于 attention。追加 Appendix B 的同类比较未更换形式假设。非作者比对 TeX 发现 v3 Appendix A 的配分项把 LayerNorm 写在位置权重上；v4 Appendix C Eq. (15) 改为在输入表示聚合后归一化，与正项与 Eq. (16) 一致。只取这一影响复算的公式修订，不重计模型或旧实测。
- #1188 [BeaverTails v2](https://arxiv.org/html/2307.04657v2#A4) 的 [v1 §4.1 与 Appendix C.2](https://arxiv.org/html/2307.04657v1) 早含同规模四模型、三评审比较；只取 v2 Appendix E 的额外审核器；§3.1 较 v1 新披露 333,963 条标注，约 99,734 份不同问答、16,851 条不同提示。[较早作者仓提交](https://huggingface.co/datasets/PKU-Alignment/BeaverTails/commit/e8466a43feb804063bf81b63048bf78e225824ce)显示这个数据族已有制品线索，不能把确版新增记述当作数据首次公开，不采题目、样例或用旧厂商表现证明现行安全。

三条历史 note 均用[OpenReview 官方接口](https://api2.openreview.net/notes/search)实际按题名解析；[官方定义](https://docs.openreview.net/getting-started/frequently-asked-questions/how-do-i-locate-the-date-a-submission-is-made-public)区分公开字段与接收字段，不以单个日期标签推翻同期公告。

**本批独立复核（h23_1101_bank_review）**：再取回相同 arXiv 原榜 2,600,714 bytes，对照 #114/#255/#429/#453/#1048/#1188 的实际 New/Replace、精确机制与证据位置。复核导致两项局部负载评分下调但不改审阅档，补记更早 BeaverTails 数据仓与仅属增量的审核器比较，发现原本拟排除的 #1048 实为分母公式纠错；这些已在日报落稿。此结论不签其余旧 §3 或整天。

## 早稿身份续查

[OpenReview 同题 CustomNet](https://openreview.net/forum?id=cijOBlCxMa)、[DMaaPx](https://openreview.net/forum?id=pyW37euNXb)、[Apollo](https://openreview.net/forum?id=UhcXE3o1R3)及[指令微调动态](https://openreview.net/forum?id=Mm3TSPRUKc)对应的公开 note，官方 API `odate` 均为 `1697213872796`（北京时间 2023-10-14 00:17:52.796）。这证实 10-31 之前已存在同题作者入口，不单凭当前 note 断言其首公开修订已有今日本文所有对照。指令微调动态的会议提交状态不套到独立 arXiv 对象上。这四条不以 10-31 arXiv 标签作为同核心首发；仅核具体新实验或机制的同版差额，尚不能确定者不入候选，也不移动旧候选日期。若需记录更早事件，送回来源日对应报告的独立去重与审阅，不因本日发现而计入本日。

- #439 [LitCab 官方 note](https://openreview.net/forum?id=jH67LHVOIO) 同为 `1697213872796`；返回题摘已描述基于表示预测 logits 偏置、CaT 多长度任务和小额新增参数。该机制不在 10-31 重收；正式 note 当前题摘可能包含之后编辑，精确表格若可能独立新增，只定点核其早期对应关系。
- #649 [Prefix 理论早期工作坊](https://openreview.net/forum?id=GYOXIRXI7W) `odate=1696512540468`（北京 10-05），[同题 ICLR note](https://openreview.net/forum?id=JewzobRhay) 为北京 10-14。工作坊公开题摘已经提出相对内容注意力不变与输出方向偏置。只保留确版局部假设与其他证明的差额问题，不再等一个时钟来证明主张早出，也不把逐层条件提升成整个网络等价。
- #455 M4LE 的当前官方题名回查只返回 [CoRR 记录](https://openreview.net/forum?id=ZCiEi8XkB4)与 [ACL 记录](https://openreview.net/forum?id=0ySUTrdu1P)，均无 `odate`，PDF 指向 arXiv v2 或 ACL 版；不是所查 ICLR 旧 PDF。确 ID 的官方两种 notes 接口均 403，现将旧稿归属保留为具名缺口；只在收到可定时的同核心旧正文或带公共时间的官方 note 时定点重开。
- #186 [FMDM 同题 note](https://openreview.net/forum?id=L7vC3OYb2p) `odate=1699412658650`（北京 11-08），关闭该 note 是窗前正式公开的线索；不代 `4uiOPSvbN6` 的旧稿时钟。后者两个确 ID API 仍为 403，保留该停止条件。

## 修订边界补查

- #951 mmC4 [v2](https://arxiv.org/html/2304.06939v2) 与 [v3](https://arxiv.org/html/2304.06939v3#A3) 的 40 个提取表行一致；v3 Appendix C 确加 c4-en 的 Figure 7 域名参照，并补来源背景。两版共有过滤实现、图文对齐比较及 face-risk 采样内容。新描述可用于认识域分布，不提供新过滤机制、有效性反证或公平的训练差额，故不重收；这不是说报告没有任何变化。
- #1140 BST [v3](https://arxiv.org/html/2306.09539v3) 与 [v4](https://arxiv.org/html/2306.09539v4) 的 74 正文段、48 表行、15 图注在文本归一化后各自一致，与已有独立代表排除吻合。两个 PDF 哈希不同；不因此宣称源、PDF 均逐字相同，也不把同一状态接口、外推或延迟实验计两次。

## Cross 表示与优化的定点筛选

本批读[同期晚档 Cross #684–761](https://web.archive.org/web/20231031155123id_/https://arxiv.org/list/cs/new#item684)的 78 个题名，对九个设计可能相关或含糊项读完整确版题摘并定位可能增量；复看已存明确排除，不重复做旧工作。新增两项已有局部独立复核，不把分段阅读写成整份通过。

- #717 [v1 PDF](https://arxiv.org/pdf/2310.19041v1#page=15)，10-31 Cross、同版扉页也标 10-31；[正式 JMLR 稿](https://www.jmlr.org/papers/volume26/24-2032/24-2032.pdf)为 2025，未借它补早稿。确版 §3 和 §4.1／Theorem 4 比较 `r` 在各自条件下要覆盖的邻域，期望邻接依赖类别保持的增强生成与较低的不变方向维数。信息下界的观察口径也改变，不能写相同观察对象下无条件改善。Ch5 的表示分离、不变性与下游消费者已有覆盖；这一有限的谱图证明留日报，不升级为可部署选择依据。
- #759 [v1 §§3、4.2–4.3](https://arxiv.org/html/2310.19793v1#S4.SS3)，同期 Cross 与 v1 身份对齐，提交时刻不作公开时刻；题名定点查询未定位更早同核心正文。两时间尺度的总体流与固定读出的流在不同空间，联合正面结果不能解释为任意有限优化器正确；径向与对称构造给出反侧，不能把「不达全局解」等同每次无法找对任意子空间。`WORLDVIEW-REPRESENTATION` Ch5 已把线性读出、隐空间及任务回归分开，暂不把高斯模型反例写成通用迁移建议。
- #691 [`2310.18449v1`](https://arxiv.org/abs/2310.18449v1) 的变量和隐可行域集中于地理分区，留给具体决策应用；#693 [`2310.18535v1`](https://arxiv.org/abs/2310.18535v1) 是带 context 的双层随机目标，用多级 Monte Carlo 估梯度，不提出 LLM 后训练数据或同步方案，不能从该层级映射造关联；#703 [`2310.18717v1`](https://arxiv.org/abs/2310.18717v1) 的渐近结果针对有噪的低秩张量恢复，模型可训练权重并未作为被恢复观测；#707 [`2310.18841v1`](https://arxiv.org/abs/2310.18841v1) 要求相对精度受控的近似梯度和 Hessian oracle，不访问函数值；复杂度针对抵达二阶近似驻点，不是实际 LLM 的训练成本或稳定性证据。
- #713 [`2310.18988v1`](https://arxiv.org/abs/2310.18988v1) 对经典估计器的复杂度轴切换有意义，但观测不是大模型参数与数据同时扩展的证据；#724 [`2310.19214v1`](https://arxiv.org/abs/2310.19214v1) 固定矩阵拟合范数、总秩及分块，不支持模型/运行时调度取舍；#750 [`2310.19683v1`](https://arxiv.org/abs/2310.19683v1) 是在线依赖时间序列的区间估计，不解决模型发布重复决策的可选停止口径，不与 #732 的时控检验混为一项。三者不扩展到证明全文审计。

## 作者定点续核

原始发现时间保留在 DISCOVERY；本轮于 2026-12-19 下午 +08:00 续核。重新实取早档，SHA-256 仍为 `bd8b5f2cf3477504f0b1970037566a94b657d92709b9fd21d7cfcf7f1345e2dd`。在原四类主题和既定分类的基础上，以张量／结构适配、长卷积／状态、视觉推理工作点、检索反馈和蒸馏选型等语义对照 New 与旧回执，并对少量具体 Replace 复取相邻版。候选只从下列实读对照及证据收录；不把全部 1,394 个榜位或正则命中当已筛摘要，不重新遍历整个 Cross 与无关分类。

- #1048 Scan and Snap：复取同期榜的 Replace，归属不变。实际横比 [v3 Appendix A](https://arxiv.org/html/2305.16380v3#A1) 与 [v4 Appendix C](https://arxiv.org/html/2305.16380v4#A3) Eq. (15)–(17)：v3 配分项为 `Yᵀ Xᵀ LN(b)`，v4 为 `Yᵀ LN(Xᵀ b)`，与正项、Eq. (16) 及后续求导一致。§3 两版均定义 `LN` 为 L2 归一化；原笔记的标准 LayerNorm 表述由本条更正。两版 §3.3 的三项假设一致；新增 Appendix B 的判别/分类对比不更换本定理的任务或数据模型。核 [Ch14 的匹配、掩码和 Value 汇总](../../../../../books/part-02-model/14-self-attention.md#softmax-分配权重value-完成读取)以及相邻 Ch13/15：归一化所在位置是论文读出目标的具体区别，未改通用算子或 position/head 合同。保留仅报告；此前独立回执仍覆盖公式的版本差额，本次术语与补充范围待独立抽核。
- #106 [确版 v1 §§4.3.2、5.2–5.3、7.2 与 Appendix B](https://arxiv.org/html/2310.18512v1#S5.SS2)仅核独立文本处理的防御评价、任务得分反例与额外串行调用费用，不采用规避方法、素材或操作步骤。作者帖 HTML 中 `postedAt=2023-10-31T14:34:04.633Z` 即北京时间 22:34:04.633，晚于同期 New 榜，链接同家族论文；[v2 提交记录](https://arxiv.org/abs/2310.18512v2)列 19:13:43Z 已出窗且标明 typo。Ch67 的[异构监测与独立判决](../../../../../books/part-06-ai-infrastructure/67-monitoring.md#被观测者会适应-monitor固定暴露策略会产生共同盲区)，相邻 Ch66 的评价授权与 Ch68 的日志职责，都不把模型改写当原始轨迹或安全证明。仅报告这组质量与成本观察，不引入通用防护方案。
- #233 [确版 v1 §§2–3、5.2–5.4、D.4 与 E.3](https://arxiv.org/html/2310.18780v1#S3)：同期 New 定日；NeurIPS [同族 forum](https://openreview.net/forum?id=OWELckerm6)按官方 `notes/search` 题名实返 `odate=1698949762716`（北京 11-03），非窗前原件；`pdate` 是录用线索。其它同题匹配仅 CoRR/NeurIPS 导入记录且无 `odate`，不采用。谱衰减只给选阶线索，有限截断谱与滤波器误差不是任意输入或完整语言模型精确性。T5.2 的 8 阶 LAMBADA 失败以及多层不同最合适阶数约束主张；§5.4/D.4 的批扫、固定批和短输入单请求必须分开。§4 的 MultiHyena 通道分组是预训练结构，对比不能用来归因转换收益。Books 只提议补 Ch22 SSM 的训练后路径：在有限频域段后，区分同一 LTI 表达的精确改写和对既有卷积的低阶拟合；保留原卷积、按层阶数、Prefill 初态／工作区，以及任务回归失败回退。已读该段前后的线性 Attention、固定状态读写和 Ch21/23 相邻职责；不转嫁给推理调度章。待独立复核、Ch22 owner 授权与落稿后 POST，本对话不写 Books。

给 `MODEL-LONG-CONTEXT` owner 的拟议段意：如果已有长卷积 checkpoint，也可固定模型其余部分，逐滤波器拟合低阶线性递推，先用 Hankel 奇异值的衰减估阶，再按目标任务验收。这是用近似算子替代原卷积，不是上一段的精确执行改写；固定阶数节省逐 token 状态，却仍需 Prefill 初始化和 workspace，并支付离线拟合与全模型回归。若低阶对照的任务退步或不满足费用预算，保较高阶状态或原卷积路径。将 `SF-2023-ARXIV-2310-18780` 仅绑定此一段，不另加服务倍率段或复写入 Ch49/56。

### 第二组：确版审阅与代表排除

以下 New/Replace 均与同哈希榜的位置核对；正式会稿不替代当时版本。`notes/search` 只查具名条目，保留真正公布字段。

| 榜位 | 作者证据与 Books 边界 |
| --- | --- |
| #140 [DeDiER v1](https://arxiv.org/pdf/2310.18590v1#page=7) | §4/Eq. (4)–(5) 用学生浅层错误置信度重加权教师损失，区别固定代理筛一次；§5.3–5.4/T1 的 CivilComments 对比 DeTT，最差组 75.0→78.3、平均 86.7→84.4。ResNet-18/50 与 DistilBERT/BERT 分两类，不能混成生成模型证据。训练损失不需组标签，但用验证最差组准确率早停，额外训练读出和敏感度搜索有成本。Ch29 的监督来源／样本权重边界仍成立，这里不增加无组标公平保证。WACV 2024 来源是同家族后发档；题名查询仅返回无 `odate` 的 WACV 导入记录。 |
| #144 [Device-Edge Cooperative Fine-Tuning v1](https://arxiv.org/pdf/2310.18602v1#page=10) | §6.1–6.3/Figs.5–6：Megatron-11B/LAMA-29K 单端在 A100 与假设算力 1/50 的设备、20MHz Gaussian 信道模型对照，以每步传 prompt 表示换掉上载原数据，优势随 SNR 增高收窄、端上计算转成瓶颈。T5-base/GLUE 的多端提示融合是另一个模型和指标，比较累计通信开销且早期精度受扰，不能并作端到端时延实测。Ch36 的对象及通信费用分账不变，仅报告这组模拟边界；未验证真实 6G、隐私或 SLO。 |
| #215 [TLM v1](https://arxiv.org/html/2310.18738v1#S4.SS1) | §3.2 用 token 成组修改注意力可见性训练，而非丢整个 head 或逐边独立 dropout。§4.1/T2 RTX 3090、3 seed、固定 BERT-small 与 batch 32 的 GLUE 平均 DropHead 74.1、TLM 75.0，但各方法使用不同 masking rate；BERT-base 的 SST-2 从 93.4 到 93.3。未测预训练、结构稀疏运行或 Causal LLM 延迟。Ch14 继续只把 mask 当可见性合同，Ch15 的 head 粒度也不改，局部正则化留日报。EMNLP 同题 [forum](https://openreview.net/forum?id=7CTp2gwqin) `odate=1701459731735`，早 `pdate` 非公开。 |
| #288 [EV3 v1](https://arxiv.org/pdf/2310.18893v1#page=5) | HTML 和 Web PDF 不可达，直取 arXiv 确版 PDF 实返 9 页。§§2.2–3.2/Fig.1 在无标签更新提案后，用有标签训练数据作更新/扩容选择，不把它当独立验收；单 seed、CIFAR-100、ViT-B/16 teacher 和四档 ResNet，ResNet-14 对固定 morphism 60.17→61.38，最大档不赢 vanilla KD，且训练/测试 gap 随尺寸上升。多轮评估与多 teacher 搜索付费，nominal 双总体 z 检验不授自适应全程的错误率控制。Ch29 监督与留出责任不变；若无独立选择数据，不把提案分数视为发布凭证。[同族会稿](https://openreview.net/forum?id=GUKt7ENgSr) `odate=1703234532619`；10-27 的 `pdate` 不做首发。 |
| #362 [MILL v1](https://arxiv.org/pdf/2310.19056v1#page=7) | §§3、4.2、4.5–4.6/T2：将生成与真实语料反馈交叉筛选再扩 query，二者仍相关，不是独立事实验真。TREC-DL-2020、BM25/PyTerrier、text-davinci-003 与 ada-002 的 NDCG@100 完整 61.15、直接用反馈候选 60.29、直接用生成候选 59.60；更多扩词并非各排序指标同时最优。额外生成、检索和编码无同墙钟对照，不证回答质量。Ch76 已要求保原 query 和区分候选表达与原文权威；仅报告旧接口下的有限检索实证。ACM 扉页为占位模板，不是 2018 公开证据。 |
| #541 [OFA-KD v1](https://arxiv.org/html/2310.19444v1#S4.SS3) | §§3–4/T2–3：学生的不同阶段投影到共同类别空间，从教师 logits 取得监督，不强配异构 hidden 坐标。ConvNeXt-T→Swin-P 的 CIFAR-100，FitNet 24.06、最优其他列 DKD 76.80、OFA 78.32；不是 CKA 本身证明所有特征监督无效，§4.2 明示部分 ResNet50 教师组合受益于 FitNet。OFA 同时改投影监督与损失，额外分支/调参及全训练时间不等价。Ch29 的共享输出接口不是跨架构自动无损，单视觉分类证据不移植到语言蒸馏。NeurIPS [论坛](https://openreview.net/forum?id=8qePPvL1VY) `odate=1698949712824` 晚于本窗。 |
| #987 Aurora [v2](https://arxiv.org/html/2305.08381v2#S4.T4)→[v3](https://arxiv.org/html/2305.08381v3#S4.T4) | 两版表结构对照，v3 T4 加 frozen BLIP 与 LoRA，旧版已有 CP、gated query、随机/均匀上下文消融（v2 Fig.5→v3 Fig.4），不重复计。相同 BLIP 基座按 MSCOCO tune 再到视频检索；MSRVTT/DiDemo 的 R@1 为 BLIP 41.5/42.1、LoRA 42.7/43.4、Aurora 43.1/44.6；trainable 10.6M vs 0.1M 不等全费或等预算。App E 的时间/显存对照分母是 UniAdapter 而非 LoRA，不能把两个表组装成一条赢家曲线。Ch30 已有张量化、跨模块共享与实际求值分账，保留确版对照，不再写通用选择规则。 |
| #1125 ShiftAddViT [v2](https://arxiv.org/html/2306.06446v2)→[v3](https://arxiv.org/html/2306.06446v3#A6) | v2 已有重参数化及 LL-Loss 实验，v3 确增 App F/T12–13。T12 同 RTX 3090/PyTorch、PVTv2-B0，224² B1 的 MSA/Linear Attention 为 4.62/6.34ms，B64 则 64.31/25.91ms，448² B1 为 16.20/6.56ms。T13 另有 TVM 路径和同面积 Eyeriss 模型，不能与 T12 拼成同 kernel 比较、也不是物理芯片实测。Ch49 已把低阶复杂度、附加操作与编译后净收益分账，故增量仅留日报，不迁移 ViT 倍率到 LLM。 |
| #1016 [HiP v2](https://arxiv.org/pdf/2305.14257v2)→[v3](https://arxiv.org/pdf/2305.14257v3) | 两份确版 28 页；PDFKit 全文提取差分仅页首版本/日期与摘要一个单词拼写，方法、结果与可提取表内容无变化。无当窗技术增量，不宣称 PDF 二进制、全部图像素相同。 |
| #1051 [VLM Robustness v2](https://arxiv.org/abs/2305.16934v2) 与 #1167 [Instruction Tuning v2](https://arxiv.org/abs/2306.17194v2) | 同期 Replace，精确版本和摘要/官方说明核过。核心技术内容为攻击或规避，不展开这些内容，也不因会议修订标签推出防御改进。仅保留身份与安全范围排除，不声称可安全部署或完整版本无差别；若有独立、非操作性的防御纠错才重开该部分。 |

- #268 [Sim2Real v1 §§III–V/Fig.7](https://arxiv.org/pdf/2310.18847v1#page=6)：原 HTML 只转录表/图注，另取确版 PDF 的第 6 页看图。模拟对照和真实序列消融分两个区块；下半的首段 35 帧第 1 类有／无 LSTM 77/3，131 帧第 4 类反向 88/91，不能当受试者独立重复，更不是成功率。文中模拟机器人特意近似目标动力学；Ch25 的观测校正与 Ch26 的真实控制交付分责均不由这一组结果更改。[作者目录](https://klekkala.github.io/)同族后续 NeurIPS 工作坊与 2024 ISRR 不回填 v1。
- #1188 校正原正文的粒度：v1 主文 §4.1 标两评审，但 C.2 已含同规模的第三个人工评审；v2 §4.1 的三评审不是一组新实验。v2 Appendix E 确列两种额外 API，只比较 §4.1 的同一组输入，并未公布可用于推断生产总体的误报/漏报估计；保留此前增量和已知数据仓时钟，不记危险类别具体题材、原提示、攻击方法或样例。Ch66 的评估资格及相邻 Ch67 的观测职责不变。仅本轮更清楚的对照描述待抽核。

### 早稿差额与定点重开

下列不计进 65 个候选，不把调查停点当作同日首发或完全无新增。已通过非作者检查的旧项只在新原件改变结论时回开。

| 材料 | 现有边界及可接受的重开原件 |
| --- | --- |
| #24 ChainPoll | [Galileo 原 URL](https://galileo.ai/blog/chainpoll)本轮仍转 Splunk；搜索摘要与厂方讲稿不能定可见时钟和同表。旧 CDX 空及独立回执保持；须可核 10-25 原厂正文/实播与 v1 实质对比，不再点同一营销页。 |
| #455 M4LE | 本轮实读 [ICLR 匿名 PDF](https://openreview.net/pdf?id=IkIqzDI7ie)的 §§3–4：和 arXiv v1 相同的五类 span 任务、11 模型、36 数据集及位置因素已出现；其实际公开时间仍不能由 PDF 内容、搜索日期或作者仓 10-31 公告钉死。需针对这个确 ID 的公共 note 或带时钟历史原件；若作者能绑定当窗独有的有效评估，再评该差额。 |
| #45 Apollo、#439 LitCab、#623 Instruction Tuning Dynamics、#649 Prefix theory、#675 CustomNet、#747 DMaaPx | 复用[已记录的早稿公开 note](#早稿身份续查)；不把当前 PDF 的字段绑成 10 月早稿正文。仅重开：#45 风格/文本对齐的 Table 1；#439 各长度 ECE 与其对照；#623 数据混比 Table 3；#649 未在工作坊题摘出现的确版假设/证明增量；#675 视角对照与人评分母；#747 普通增广/合成的等 effective epochs 对照。需带时钟的旧版 PDF 或可校验的版本差分；各自已有机制不冒当窗首发。确论坛挑战不绕过。 |
| #186 N-Critics | [4uiOPSvbN6](https://openreview.net/forum?id=4uiOPSvbN6) 的公开时钟和窗前可见实证仍不可绑定；[FMDM note](https://openreview.net/forum?id=L7vC3OYb2p) 北京 11-08 的公开时间不回答旧稿。仅重开 v1 §4 低容量 critic 反退的同任务对照，需旧稿历史公开版或能证明这是当窗新增实证的作者记录。 |
| #488 MBRCSL | [ICLR note](https://openreview.net/forum?id=7zY781bMDO)查得 `odate=1697213872796`（北京 10-14），页面挑战；[同题工作坊 PDF](https://openreview.net/pdf?id=s87s0HHHOA)复见与 arXiv v1 同一四种子 Point Maze 与模拟操作族，某些参照列不同，不能从会稿逆推 10-14 同表。[作者页](https://homes.cs.washington.edu/~zchuning/research/2023-10-30-mbrcsl/)的 URL 日期不证公开。只在可取 10-14 历史正文或可绑定为本窗新增的 rollout/support 或评价时重开，不重收拼接主方法。 |
| #662 CoEval | 旧仓已含双层复核及数据，保持[独立隔离结论](CALIBRATION.md#第三批独立校准icatllmstepcoevalcomplexity-matters)。只凭同期同核心稿、公开人口映射或作者可审计的专家／普通评审统计差额重开表 5。 |
| #682 DEFT | 同题 [CoRL TGR note](https://openreview.net/forum?id=DSdEktqXgR) `odate=1697853856771`（北京 10-21），确论坛有挑战；另一 [OOD Workshop](https://openreview.net/forum?id=lkBdCSSFaq) 的 `odate=1699157168700`（北京 11-05），是不同入口。可读[同题 CoRL 版](https://openreview.net/pdf/c2959fab2f3ad73ca9812dd8c31ebeb5dffce350.pdf#page=7)表 2 已有和 arXiv v1 相同的六项真实台面任务及 10 次口径，不能确定这个文件就是 10-21 对公众开放的修订。只凭可把 PDF 版本绑定到该时间的记录或本窗独有的受控真机差额重开，不把后发记录当早稿或另计机制。 |
