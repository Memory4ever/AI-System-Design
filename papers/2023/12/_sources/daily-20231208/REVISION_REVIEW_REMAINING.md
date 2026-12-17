# 2023-12-08 Daily：剩余 15 个具名 Replace 的独立确版复核

复核者：Pascal（非本日作者）。在 [12-07 近右界实榜](https://web.archive.org/web/20231207145225id_/https://arxiv.org/list/cs/new) 核 15 个 Replace 榜位，并用每个 ID 的官方版史选当期相邻父子；所有 30 份精确 HTML 实取 200。提交日不当公告日；结构化差分只负责定位，以下根据各受影响章节、表或图文说明判断。不重做 [#439/#505/#539](REVISION_REVIEW_FIRST_THREE.md) 或作者已列的其它代表排除，不覆盖整栏每篇全文，不签 §6。

## 可采用的八项重要修订

| 榜位与父子版 | 实质差额与采用范围 |
| --- | --- |
| #408 Continual Learning [v1](https://arxiv.org/html/2212.09710v1) → [v2 App. E Agreement](https://arxiv.org/html/2212.09710v2#A5) | 当期补报人评一致性：约 20% **已有事后判定**的指令执行额外取三名工人判定，其中 3.6% 未达共识。不是全部部署请求的分母、非 chance-corrected 系数或因果/真实正确率；v1 已有“对完结样本抽评、把 reboot 作失败修正”以及静态集 SWSD，均不再当新增。仅报告判分可靠性局部证据，不改反馈训练知识。 |
| #411 CD-GraB [v3](https://arxiv.org/html/2302.00845v3) → [v4 App. D.1.2/Fig. 8](https://arxiv.org/html/2302.00845v4#A4.SS1.SSS2) | 新增 WikiText-2 LSTM 的 CUDA 内存分账，旧样本排序方法不重计。单机四 worker、每个 worker 同时充当 order server，约 4 MiB 模型的 all-gather 缓冲实测 16.51 MiB；与 D-RR all-reduce、另有的排序工作区和训练状态分开，不报成总峰值或通用 overhead。独立排序服务器、跨机网络和大模型仍是另一个配置；仅报告这项原排序方案的通信缓冲边界。 |
| #429 HalOmi [v1](https://arxiv.org/html/2305.11746v1) → [v2 §4、App. C/Fig. 9](https://arxiv.org/html/2305.11746v2#A3) | 旧版已有逐类幻觉/遗漏及自然与人工扰动的反例。v2 增 BLASER 2.0-QE，并用每对句子中幻觉／遗漏严重程度的较大者评价联合检测的排序正确率。所比方法中该估计器的联合排序在高、低资源方向均最高；不与单类的效果次序混同（遗漏单项有不同更佳读数），也不是实际误报率或用翻译指标测 LLM 所有幻觉。仅报告具体评价合同。 |
| #436 Prediction-Correction [v1 §6](https://arxiv.org/html/2305.14164v1#S6) → [v2 §5/Theorem 5.1](https://arxiv.org/html/2305.14164v2#S5) | v1 已有连续时间 Wasserstein 分析及离散化讨论；v2 新给明确的离散校正/反向采样和 TV 误差界。绑定 (A1)、真实与指定时刻估计 score 的 Lipschitz 条件、带指数矩的 score 误差及各自步长；明确把校正、反向步数及 score 拟合误差分账。不能从 TV 界批准任意学习 score、任意 solver 或有限图像质量/运行时。仅报告理论条件变化。 |
| #441 IPA [v1](https://arxiv.org/html/2305.15065v1) → [v2 App. B/T15](https://arxiv.org/html/2305.15065v2#A2.T15) | v1 已有推理时策略适配；v2 增任务/奖励对照及运行时付费。最窄可用 T15 是 GPT-2 Large 的毒性降低防御任务每句生成：普通 nucleus 0.03 s、IPA 0.08 s、DExperts 0.12 s。选基线会改变“快”的方向，不能用它宣称所有模型零额外时延、兼容仅给顶层输出的任意接口或生产安全。只留防御评估和运行时分母，不取规避或有害生成手段。 |
| #481 zkDL [v1 §V](https://arxiv.org/html/2307.16273v1#S5) → [v2 §VI/T I](https://arxiv.org/html/2307.16273v2#S6.T1) | v1 已有 zkReLU 与聚合思路，实验是子证明和成员关系，不是新版 CUDA 全训练证明对照。v2 T I 固定 BS 64 的每步证明时间／验证时间，在 seq 为 49／46 s、只做步内聚合为 6.2／6.3 s、16 步聚合摊销为 0.84／0.84 s；单步摊销不是首证返回时间或普通训练时间，提交大小与证明大小另列。[同族 IACR 档](https://eprint.iacr.org/2023/1174)原始发布字段 07-30，修订记录为 12-08、晚于本窗；不把现载新版倒认成 07-30 的正文。仅报告具名证据级别与聚合取舍，不作生产安全或通用训练开销承诺。 |
| #495 Many-label ICL [v1](https://arxiv.org/html/2309.10954v1) → [v2 App. B–D/T5–6](https://arxiv.org/html/2309.10954v2#A2) | v1 不缺微调检索器的文字，增量是 v2 新分列的经典/神经检索器、微调检索器及失败方案。T5 同 LLaMA-2-7B、20 示例的 BANKING77/HWU64，MPNet 89.45/87.82，BM25 84.90/84.76；T6 微调检索器在 LLaMA 65B 的 BANKING 上反退（表列对冻结 `-1.79%`），不能把平均趋势授给所有 reader。App. D 的先判 CLINC domain 也有早期错误反侧。仅报告分母与检索器选择，不等预算/延迟或生产 RAG 结论。 |
| #499 TIGERScore [v1](https://arxiv.org/html/2310.00752v1) → [v2 App. A.8/T22–23](https://arxiv.org/html/2310.00752v2#A1.SS8) | v1 已有人评错误说明和单/多任务消融；v2 补金标准输出探针、GPT-4 判该 metric 自身是否捏造错误，且主 T6 加 MathQA。T22 的 13B 对 gold 在摘要/翻译给零罚分只有 48%/21.01%，不能把同表宽容阈值或另一批 GPT-4 判分的人口当人评正确率；T6 MathQA 单任务 26.75、多任务 23.32，不能用跨任务平均抹去反侧。v2 App. A.8 的文字任务数与 T23 栏数不一致，避免反推出总样本量。仅报告评估器对参考与自评的边界，不改评测书稿。 |

## 七项不重计的具名处置

| 榜位与对读 | 关闭依据 |
| --- | --- |
| #446 SwiftSage [v1](https://arxiv.org/html/2305.17390v1) → [v2](https://arxiv.org/html/2305.17390v2) | 新伪代码图说明旧的 simulator 内触发/双阶段分工；四张表可读数据同，旧版已述只测文字模拟和未提供实机防护。没有独立新协议、策略对照或实际安全保障，不重计。 |
| #467 MME [v2](https://arxiv.org/html/2306.13394v2) → [v3](https://arxiv.org/html/2306.13394v3) | 12→30 个模型确为榜单扩容，非只改标题；14 任务、成对题 ACC/ACC+ 和四类失败诊断在 v2 已有。v3 增列和重排结果，未见改变采用判断的独立评价协议或新受控反证；不把新增模型数当研究机制重计。 |
| #531 Backdoor Mitigation [v2](https://arxiv.org/html/2311.14948v2) → [v3](https://arxiv.org/html/2311.14948v3) | 实核表、图题及防御结论对应保持；定位到的长段差分为致谢，不从版本变化新收防御实验，不提取攻击或规避方法。 |
| #534 DreamPropeller [v1](https://arxiv.org/html/2311.17082v1) → [v2](https://arxiv.org/html/2311.17082v2) | 实差为作者贡献／资助归属；表面上一张图内表不等实为提示文本尾部空格，运行时数字未动。并行方法、配置和收益不重计。 |
| #543 D-Bot [v1](https://arxiv.org/html/2312.01454v1) → [v2](https://arxiv.org/html/2312.01454v2) | 增引文与旧工作说明；8 个可读结果表归一后同，根因判分与时间分母仍同。不是新诊断方法或执行资格。只作防御诊断范围排除，不取工具执行流程或攻击内容。 |
| #560 BenchLMM [v1](https://arxiv.org/html/2312.02896v1) → [v2](https://arxiv.org/html/2312.02896v2) | 摘要更换仓链接、加致谢，表及图题同；跨风格结果不重计，仓名变化不是新评测。 |
| #561 WoVoGen [v1](https://arxiv.org/html/2312.02934v1) → [v2 App. B/T2–3](https://arxiv.org/html/2312.02934v2#A2) | T2 在原 BEVDet 对照加 NDS 17.45→18.10；原有 mAP 34.9→36.2 已在 v1，原 T3 的 CLIP-FID 20.3→12.8 亦未改变；保补充一个已有实验的聚合分数。不代表新评估人口、等预算替换或可用于道路安全的证据，不重计。 |

各对差分覆盖本次拟采用的正文、可读表和相关图文说明，不声称逐像素、代码、权重或所有附属制品相同。无 Books 写入建议；交作者把八项对应精确版本、日期和证据写入 §3/§4，再复核实际处置。
