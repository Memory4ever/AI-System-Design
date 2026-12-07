# 2025-04-23 首批独立校准

复核者：Mencius（Codex，非作者；本日作者 Dirac）。范围为 [DISCOVERY](DISCOVERY.md) 的首批 16 个拟项及具名排除，不签整日。实读 [04-22 05:13:19Z CS 原榜](https://web.archive.org/web/20250422051319id_/https://arxiv.org/list/cs/new)，4,144,225 B、SHA-256 `7386d5cf4cbe042305aa1131db51250e2a91ad361fbb66646f4add9d63cd0a84`，页头为 04-22，811 New、47 Cross、511 Replacement；[02:09:58Z 相邻原档](https://web.archive.org/web/20250422020958id_/https://arxiv.org/list/cs/new)仍是 04-21。两档的北京时钟分别 13:13:19 与 10:09:58，给换榜观测界，不把计划时钟或提交时刻当实际公告；沿用本日报北京 04-22 窗口，不读取宽榜为审阅队列。

## 优先四项

- **Replacement #1045 Context Parallelism：重要纠错，深入、不重复评分。** [v2 §4.2.4](https://arxiv.org/html/2411.01783v2#S4.SS2.SSS4)同节前文已正确说 pass-KV 更长，末点却写 2.5% 时 exposed pass-KV 小于 pass-Q All2All 仍选 pass-Q；[v3](https://arxiv.org/html/2411.01783v3#S4.SS2.SSS4)只在这里纠正比较方向，不是改变选择或重跑实验。CP4、128,000 总 token 下，[v2 Table 4](https://arxiv.org/html/2411.01783v2#S4.T4)／[v3 Table 5](https://arxiv.org/html/2411.01783v3#S4.T5) 同为 627、414、424 μs，三轮暴露 `3 × (627 − 414) = 639 μs > 424 μs`。另 [v3 Table 4](https://arxiv.org/html/2411.01783v3#S4.T4) 的总体 TTFT（ms，pass-KV／pass-Q）2.5% 为 1110.18／1046.43，10% 为 2080.67／2205.27；不要把微秒拆账和毫秒端到端读数混作相等，或把局部阈值泛化。Ch43 现文 229 已明确通信可覆盖量、返回 collective、链路及头比例共同改变交叉点，未写出错的不等式；本次仅在报告留纠错，不触发书稿修改。
- **Replacement #1151 LServe：重要评价修订，深入、不重复评分。** [v1 §4.2](https://arxiv.org/html/2502.14866v1#S4.SS2)没有该推理模型对照，v1 Table 4 是 Quest 的 Llama-2-7B 延迟；[v2 Table 4](https://arxiv.org/html/2502.14866v2#S4.T4) 的列顺序明确为 Dense／LServe，DeepSeek-R1-Distill-Llama-8B 的 AIME24 为 43.3／43.3、MATH500 为 84.2／85.4。只支持该模型、两套任务与该方案的直接比较，不把反向小差解释为提质因果或所有 long reasoning 无损；v2 Artifact Appendix 是新增复现条件，不是新稀疏算法，未运行。
- **New #485 [DDT-LLaMA v1](https://arxiv.org/html/2504.14666v1)：2+2+2=6，标准准入，维持 04-22。** 完整题摘的可核增量是按扩散时间步逐级补回丢失信息的离散码，为 AR 预测与扩散解码共享接口；不采「空间 token 不可能学」的概括。核重建与生成的费率、视觉 token 预算和替代 tokenizer 受控对照。实比 [04-07 commit](https://github.com/DDT-LLaMA/DDT-LLaMA.github.io/commit/08e2b560546a80421f954aa955a331a3aa206ac8) 对应静态文件与 [04-22 04:18:23Z 原回放](https://web.archive.org/web/20250422041823id_/https://ddt-llama.github.io/) 两份正文：均 22,274 B、SHA-256 `219c5a61103c274673c51114c2e0947b88b99e9b07735bb11f83e48188875799`，均有机制内容，旧 arXiv／Code 按钮不指向已发布论文或代码。04-07 `committedDate` 配 `pushedDate=null` 不证明何时公网部署；北京 04-22 12:18:23 历史实页与同日论文榜分别支持项目页及论文事件。未证更早同正文；只在取到早期公开部署或固定原件时重开日期，不移动本批归属。
- **New #318：定点防御反证，维持排除，不单列技术候选。** 只从 [v1 §7 / Table 5](https://arxiv.org/html/2504.14348v1#S7) 核防御比较。表是 ASR，越低越好；四个模型/文档组合中两行叠加劣于最佳单层，其中一行 85.0% 还高于无防御 84.0%，另两行叠加反而优于两单层。可在报告说明「防御组合不保证单调改善」的局部反例，不声称每种防御都更差或防守有效；单任务/单输入面，未比较信任隔离或工具授权，也没有足够的迁移设计差额，不能更新系统级判断。未读取或记录攻击正文、载荷、步骤或复现材料。

## 其余 13 项原榜准入

逐一对 New 榜位、ID 和完整题摘；#404/#443 的原榜没有历史 HTML 版本链接，另实开各自精确 v1 摘要确认身份；#75/#443/#619 另读下列决定准入的必要原段。下表是准入及正式证据边界，不是实证通过。

| 榜位／精确原件 | 独立准入及下一步 |
| --- | --- |
| #151 [Think Deep, Think Fast v1](https://arxiv.org/html/2504.14047v1) | **2+2+2=6，标准。** 在没有外部 verifier 的范围内，按质量/开销前沿比较多数投票、best-of-N 与顺序修订；推理模型本身和额外推理预算的效应分开。正式核 selector、采样/修订成本及任务和模型反侧，不把长度标记关联写成单独因果或所有投票更强。 |
| #404 [SlimPipe v1](https://arxiv.org/abs/2504.14519v1) | **3+2+2=7，深入。** 序列切片 1F1B 减少同时积存的微批激活，另给不均匀的 causal attention 分配工作。核两机制的分账、边界依赖/通信及与同配置 PP 的比较；512K 的相对 MFU 与 2M/256 张 Hopper 的可运行性不是同一实验点，“近零额外”不等无激活内存。 |
| #797 [JETTS v1](https://arxiv.org/html/2504.15253v1) | **2+2+2=6，标准。** 同一 judge 评估能力要按结果重排、过程搜索和 critique 修订三种角色验收；分别对 outcome 与 process reward 基线，保 critique 未见正增量的反侧，勿把有限预算的排序证据外推成可指导每步搜索。 |
| #806 [Eagle 2.5 v1](https://arxiv.org/html/2504.15271v1) | **2+2+2=6，标准。** 长序列后训练中自适应降采样、图像面积保护和新视频数据是三个因素；正式核各自消融、训练预算与 512 帧评估条件。作者仓的 04-16 Model Zoo 字段不是同论文公开时间，July/October 的权重/源码说明也不能倒推该日；原精确路径 API 已 403，未重试，不改 04-22 原榜归属。 |
| #69 [ProVideLLM v1](https://arxiv.org/abs/2504.13915v1) | **2+2+2=6，标准。** 长期观察转压缩文本，短期细节留视觉 token，同 cache 的两路有不同保真边界。22× 指指定一小时表示的 token 数；分别核历史检索失败、逐帧吞吐、对话 FPS 与显存的实测条件。 |
| #81 [Saliency-Aware Partial Retraining v1](https://arxiv.org/abs/2504.13932v1) | **2+2+2=6，标准；具名负面对照定点深入。** 有限数据/冻结权重时，把既有 QAT 方法搬到 ApiQ 部分训练未胜原法，和新增 saliency 正则的正面比较分开。核训练自由度、受测 bit 与数据量，不能由局部结果推出所有 QAT 失效或单独识别数据与冻结因素。 |
| #85 [ViMo v1](https://arxiv.org/abs/2504.13936v1) | **2+2+2=6，标准。** 用文字占位保留画面几何，图形和符号文字由不同预测路径产生；可改变 GUI rollout 文本可读性的设计。分别验文字/布局真实性和动作选择收益，模拟预测不是实际执行确认。 |
| #152 [CAOTE v1](https://arxiv.org/html/2504.14051v1) | **2+2+2=6，标准。** 联合 attention 权重与 V 估计淘汰项影响，不同于仅按注意力大小。核公式代理是否计归一化变化、等保留预算与实际 selector 费用；作者的首次/总是变好只在其比较范围核，不引入后版。 |
| #388 [Yoda v1](https://arxiv.org/html/2504.14489v1) | **3+2+2=7，深入。** 同 GPU 空间切分 prefill/decode 计算而保原地 KV，配自适应 gang 调度和 SLO 分派；要和跨卡迁移/重算以及已有同卡耦合分别比较。核多轮共享、资源/竞争粒度、同一 SLO 的吞吐与尾延迟，平均/最大倍率不混。 |
| #549 [gLLM v1](https://arxiv.org/html/2504.14775v1) | **2+2+2=6，标准。** token throttling 相较固定混合预算独立稳定 decode 数量，prefill 以全局待处理量及 KV 余量调节。核异步消息路径是否另贡献、相同并行形状以及尾延迟，不能由不同系统最大吞吐推单请求改善。 |
| #75 [Enterprise AI Assistant v1](https://arxiv.org/html/2504.13924v1#Sx2.SSx2) | **2+1+2=5，标准。** [Table 2](https://arxiv.org/html/2504.13924v1#Sx2.T2)的等误差对照确为 embedding coreset 对均匀采样：100/125 至 450/640，减 20–30%。是向同一全标注集各错误类别比例算 RMSE，不是重尾事故的召回/真实风险下降或跨期保证。只审标注与防御质量验收，不外推未验证系统。 |
| #443 [a1 v1](https://arxiv.org/html/2504.14597v1#S5.SS3) | **2+2+2=6，标准。** Table 4 分别去掉动态分支、或保反馈但只给数值（去语义类型和错误说明）；AIME24 完整/去分支/仅数值 74.4/53.3/56.7，与 MATH500 差量不同。核同预算与环境调用、模型/训练设置，不把消融当普遍 scaling law 或环境保证。 |
| #619 [H2M2 v1](https://arxiv.org/html/2504.14893v1#S5.SS1) | **2+2+2=6，标准。** 按算子和变化的工作集将异构内存与并邻计算对应，虚拟映射不是整模型简单卸载。§5.1 是参考硬件参数的 cycle-level 模拟；同计算能力基线，INT8 解码层、固定 batch/sequence 下单次 decode iteration，未评 TTFT、GPU 实机或完整服务。核内存容量/带宽、重映射与两个内存域开销。 |

## 具名去重、代表排除及停止

- **New #68 Seed-Thinking-v1.5 同核去重。** [Seed 04-10 论文卡](https://seed.bytedance.com/en/public_papers/seed-thinking-v1-5-advancing-superb-reasoning-models-with-reinforcement-learning)与完整榜面题摘同族；[04-14 公开技术说明](https://seed.bytedance.com/en/blog/bytedance-s-latest-thinking-model-seed-thinking-v1-5-technical-details-disclosed)明确报告已公开并给官方技术报告入口，不以 04-22 arXiv New 当全球首公开，也不把 04-17 API 测试计划当实际发行。
- **Seed Prompt Depth Anything 不进本窗。** [04-22 Seed 论文卡](https://seed.bytedance.com/en/public_papers/prompting-depth-anything-for-4k-resolution-accurate-metric-depth-estimation)与 [2024-12 精确 v1](https://arxiv.org/abs/2412.14015v1)的作者、完整题摘和多尺度 LiDAR 融合一致，卡未宣告另一个版本。04-22 早榜及末档无该 ID，实读 [下一公告](https://web.archive.org/web/20250423051714id_/https://arxiv.org/list/cs/new) Replacement #508 链到 v2；不采用 04-22 14:42:39Z 的提交时刻，也不把下一窗的版本搬回本窗。
- **New #359 [ResNetVLLM-2 v1](https://arxiv.org/abs/2504.14429v1) 维持贡献排除。** 完整题摘是已有对齐检测加临时知识库 RAG，两者只有单任务组合指标，未给足以迁移的缓存、运行时或可靠性设计对照，不是 vLLM 项目发行。

本批 **16 个拟项完成准入校准：14 个 New（2 个深入、12 个标准，其中 #81 指定负面对照定点深入），另 2 项重要修订深入且不重复评分**。#318 和三项具名去重/排除不计入；未扩扫跨分类、宽榜、来源或其他日期，未签正式审阅、Books 或整日。只写本文件，未改作者稿、Books、State 或 Git 索引。

## 十六项正式证据与 Books 比差回读

复核者：Mencius（非作者，作者 Dirac）。对照实际 README §3–4、EVIDENCE、BOOKS_HANDOFF、精确版本必要段及当前 Books 正文。复用本日准入归属，原分档不变；标准项未通读全部附件，深入项只展开修订/决策差额及反证，不签实现复现或来源总覆盖。

| 材料 | 独立证据判断和采用边界 | Books 处置 |
| --- | --- | --- |
| Context Parallelism v2→v3 | §4.2.4 与旧 T4/新 T5：2.5% miss 暴露的约 639 μs 大于 pass-Q 返回 424 μs；10% 时 631 μs 被 1608 μs attention 覆盖。v3 T4 的 TTFT 方向随两点翻转，不能用局部通信差直接预测端到端值，也非重新测量。 | 仅报告。`INFER-PREFILL` Ch43「不少算，也能改变数据放置与执行顺序」现段已把两种轮转、返回 collective 和重叠分开。 |
| LServe v1→v2 | v1 §4.2 已有 LongBench/NIAH/RULER，其 T4 是 Quest 时延；v2 T4 才有同蒸馏模型 Dense/LServe 的 AIME24 43.3/43.3 与 MATH500 84.2/85.4。通用稀疏协议不等逐行确认，artifact 的另一模型/配置不补该行的时延或等价性。 | 仅报告。`INFER-KV-CACHE` Ch45 L876–880 已分 retrieval head、indexer、exact consumer 和失配回退；没有新机制。 |
| Think Deep, Think Fast | §3/T1、§4.1/F2 把直接候选、选择和修订分开；无专门外部 verifier 不等无 selector。不同模型的排序会翻转，昂贵串行/混合曲线仅单次采样，不能宣称等墙钟或训练因果。 | 已有覆盖 `MODEL-SAMPLING`，Ch20 L729 起按候选、prefill/KV、评价和墙钟全计费。 |
| JETTS | §§3.2–3.4 的 1+9 候选、45 配对、`(10,2)` 最多保留五条/最深十层、`(1,9)` 评语修订是不同工作量。F4 的成答竞争力不推出 F9 数学 step beam；§4.4 相对重排/greedy 的改善取较小者，不授自动修复。 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM`，Ch66 L3411–3415 独立验改写保真、过程 judge、语义诊断/步索引与末答分。 |
| CAOTE | §3.1 Eq.19 的 L2 范数是固定当前 query/head 单删且 `α<1` 的精确量，不是 MSE；一般 retention score、V 均值和按块更新的多项淘汰均不得继承等式。§4.1/T2 见平均 39.60→40.05、HotpotQA 46.10→44.62、PCount 4.03→2.09，非 kernel/墙钟结果。 | **已有覆盖** `INFER-KV-CACHE`，Ch45 L702 的 [从统一额度到随 Workload 变化的保留预算](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从统一额度到随-workload-变化的保留预算) 已直接写同一重归一输出向量差及 L1 proxy 反例；改处置，不补公式。 |
| Enterprise AI Assistant | §Efficient Sampling/F3/T2，LLM2Vec+GIGA 以同一已标注人口类别比例为参照；100/125 至 450/640 是等 RMSE 的样本对比。后续 dev/冻结 holdout 是另一个流程，非罕见损失召回或跨期有效性测量。 | 仅报告。`PLATFORM-EVALUATION-SYSTEM` Ch66「Anchor 先固定比较坐标」已有目标人口、标签和验证用途的分责。 |
| a1 | §§3、5.1/T4：区分环境数值、反馈类型/说明和搜索分支；AIME24 74.4/53.3/56.7 与 MATH500 94.8/90.0/93.4 是受测配置下两种消融，不是各反馈字段的独立因果，也未匹配搜索费用。 | 仅报告。`AGENT-PLANNING` Ch79 L626 起已有保留失败历史/环境反馈与边际扩树成本的分工。 |
| H2M2 | §§4.1/4.3、5.1/5.5：异构页映射、TLB、同步及两侧计算共同进入账单。是等计算单元 INT8 单轮 decode 层模拟；GPT3/batch32 异构/8-HBM 相对 LPDDR 为 1.46×/2.29×，不是同高带宽容量、实机或完整服务。 | 仅报告。`INFER-GPU-MEMORY` Ch54 L844 起已区分异构侧状态放置、计算、带宽和端到端成本。 |
| Eagle 2.5 | §3.2、T6/7 把先留文字、帧/页和 tile 分配、去除反侧及训练 schedule/加数据分开；主 T2 的 72.4 是无字幕另一模型对照，512 是 cap，不是每样本固定且不可归给 IAP/ADS 任一项。 | 仅报告。`MULTIMODAL-REPRESENTATION` Ch23 长视频节已有时间取样与空间细节预算/回读分责。 |
| ProVideLLM | §§3.2–3.4，近期视觉和历史文本退出规则不同，约 22× 是历史表示 token 比。T9 1B/5 的 9.1 是逐帧 full model、10.4 是 connector+LLM、24.6 是另一对话模式 full model；8B/11 逐帧 full model 是 3.5 FPS/16.2 GB。 | 已有覆盖 `MULTIMODAL-REPRESENTATION`，Ch23 L4767 已写最近事件/更早摘要、错误传播以及回读权限；不能从旧摘要恢复像素。 |
| ViMo | §§3.2–3.3、T2–4/T6：另预测并渲染文字是表示分工；T+1/T+4 合成代理反退，T3A/M3A 是 step accuracy；仅静态文字无指令可低于全关。均非真实动作回执或整任务成功。 | 仅报告。`MULTIMODAL-WORLD-MODELS` Ch25 L2014 起把预测作为 proposal，环境实测负责验证；不另写 Ch23。 |
| DDT-LLaMA | §§3–4：clean image 产有序 VQ 码；按前向加噪编号，`t` 越大、噪声越强，decoder 可见前缀越长；反向去噪从大 `t` 往小 `t` 走，前缀缩短。AR 先生成完整码串，而不是和 diffusion 交替出码。§5.4/T4/F9 与 App G 分列 ImageNet、受限编辑和开放域重建反侧。 | `MULTIMODAL-GENERATIVE-PARADIGMS` 有窄差额，可起逐字 PRE，不是许可。建议 Ch24 L4356 的目标/消费者总述之后、L4358 特征目标分支之前，只写按噪声步定义 decoder 可读契约；保完整 AR 与扩散双费、域外反侧及普通空间码路径。 |
| SlimPipe | 精确 v1 PDF §§4.1–4.2/F7–8：同一层/样本的后片更重，借轻载 stage 处理同一次 Q 的部分早期 K/V，再归并；只有对应反向消费完成才释放相应 KV。§6.4 的 1.57× 正文归 Mixtral 8x7B，T4 的 45.0% 是 Llama 70B 另组有 75% host activation offload，摘要矛盾不采。 | `TRAIN-PIPELINE-PARALLEL` 有窄差额，可起逐字 PRE，不是许可。Ch38 L160 是跨 microbatch 拆完整 attention，L162 的 InfiniPipe 已覆盖切片/梯度寿命而不覆盖借 stage 的局部因果计算；Ch36 对 partial merge 的一般所有权不再重复。建议在 InfiniPipe marker 后只提因果不均衡、部分结果 online softmax 归并、KV/dKV 最后一消费者及所有搬运/缓冲费用；网络不合回原本地排程，不把前向图当反向实现证明。 |
| Yoda（Drift） | 精确 v1 §3/§5：同原地 KV、动态 SM/gang，不隔离 HBM。F10 的三个倍率绑定 70B/trace 人口与 SLO，低载 ShareGPT 的两尾指标接近；F12 正文/图口径不齐，不采绝对时延。 | 已有覆盖 `INFER-PD-DISAGGREGATION`，Ch55 L500 节、L537 邻段已有同池动态分区、带宽争用和 SLO/切换计费。 |
| gLLM | §§3.1–3.3、F14–15：prefill 与 decode 不同控制量，ZeroMQ 元数据与 NCCL 激活分账。去等待量控制 TTFT 低约 10% 而 TPOT/E2EL 高 44%/20%；低载另有反侧，平均不写成 p99。 | 仅报告。`INFER-SCHEDULING` Ch56 L334 起已分跨轮 decode 进度、chunk 代价和实际完成时间；此处为局部 PP 实现。 |
| Saliency-Aware Partial Retraining | §§3–6/T2、App T4/T9–10：受限 2-bit 表 55.91→56.69 与训练 1.5→2 小时并列，系数 10 有反退；正文百分比配对冲突不采。冻结基权重的 BinaryMoS/ApiQ 对照不能识别原法或数据量的单独效应，恢复仍未超原 ApiQ。 | 仅报告。`INFER-TENSORRT-LLM` Ch49 校准与低位部署段已分重构目标、质量、可执行格式与实机；不补泛化因果或速度。 |

**给作者投影的三处最小修正。** CAOTE `EVIDENCE` 把「同时淘汰一块」改为「以 128-token prompt block 推进，每次更新可按分数淘汰多个候选；不等于整块连续淘汰」，README §3/4 改已有覆盖并锚到上表 Ch45 实际小节。DDT-LLaMA `EVIDENCE` 删歧义「越晚」，明记前向编号、反向消费方向与 AR 先完成码串；README 若展开沿用该方向。SlimPipe `EVIDENCE` 把「每段结束即回收」改为「对应切片的反向完成后才释放该部分 KV」；README §4 将「切片反传逆序释放」明确拆成反传顺序与释放条件。三项不改日期或证据分档。

**范围结论：** 16 项均已完成独立正式回读，边界修正及两个拟议写位如上。现有 README V3 机械校验通过，非语义代签。未审任何逐字 PRE、实际 POST 或整日来源覆盖；不以本批代签 DAY，不重开 #318。只写本回执。

## 十六项投影复验与两段实际逐字 PRE

复核者：Mencius（Codex，本日非作者、非写稿人）。实际对照 README §1、§3–6、EVIDENCE 和 BOOKS_HANDOFF；16 项的身份、日期、原始分档及论文证据沿用上批复核，不重读未变材料。§3 与 §4 各 16 项，5 项标深入（含 2 修订和 Saliency 的具名负面对照）、11 项标准；Books 为 5 已有覆盖、9 仅报告、2 暂缓，尚无写入。

- **投影通过。** CAOTE 的 128-token prompt block 是推进单位，不是连续淘汰单位；单删精确式和 L1 反例准确落在 `INFER-KV-CACHE` Ch45 L702，§3/4、EVIDENCE 与交接均改已有覆盖。DDT-LLaMA 的前向编号越大、可读码越多，反向消费缩短且 AR 先完成整串；SlimPipe 的逆序反向与对应反向完成才回收 KV 已拆开。三处修正均已在实际 §4 与长证据落地，另外 13 项处置未被这些修正改动。重新运行 README V3 通过，仅为机械校验。

复核 [逐字稿](BOOKS_HANDOFF.md#两段逐字-pre待独立复核) 实际 SHA-256 `2a974fb5e4e5d08fe2f152805cf886c47460a18f0425fce0c0e750f4b698cc81`，下列段落指纹不含行尾换行。两章当前实际 SHA 与作者记录一致；插位和两侧文字唯一，新 source marker 均尚未写入。

### Ch24 DDT-LLaMA：逐字 PRE 通过

`MULTIMODAL-GENERATIVE-PARADIGMS` [实际 L4358](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L4358) 后、实际 L4360 前；以文字为准，交接中的旧行号 L4356/L4358 滞后两行。整章基线 `c767e7e13cf7aa3f79b313b79651ac34bc347c8cc6affae446a25f82ecf32eb7`，拟段 `f041730910356b3aa74d08832afa2cdc2e1e100a7a30be65c30bd2920b23659c`。左肩区分生成目标、噪声尺度与消费者，右肩区分 feature-only 梯度、pixel decoder 与 AR 条件；两侧都未规定按去噪步限制视觉码可见前缀。精确 v1 §3 Eq.1 与 §4 Inference 支持按原 schedule 的 `t` 与先生成完整码串，并不让两个生成器交替；§5.4/T4 与 App G 不支持端到端效率或开放域保真优势。拟段保全链费用、目标域复验与原空间码回退；通过的只是此一段与 `SF-2025-ARXIV-2504-14666`。

### Ch38 SlimPipe：逐字 PRE 通过

`TRAIN-PIPELINE-PARALLEL` [实际 L164 的 InfiniPipe marker](../../../../../books/part-04-training-system/38-pipeline-parallel.md#L164) 后、L166 WATOS 段前。整章基线 `3d2367af55f4eb70989fc9d079cbb356c24c297c43678fd2c565c1f42261c3c7`，拟段 `4f7a5b47b3752fa0c93b19550996935ba029fdb17f3d401a73210f6a033cd969`。左肩 L160 分不同 micro-batch 的整段 attention，L162–164 是切片/重算和 K/V、dKV 生命周期；右肩只借远端驻留，不借算。精确 v1 PDF §4.1.2、§4.2/Figs. 7–8、§5 支持等长因果切片的不均衡、借空闲 stage 处理同一次 attention 的部分前缀及 online softmax 归并；不能把两个局部归一输出平均，也不能用前向图代签反向协议。拟段保反向消费、通信/缓冲全费及本地回退；只通过这一段与 `SF-2025-ARXIV-2504-14519`。

上述为两个实际 PRE，不是共享文件写权。须由作者与协调人确认唯一写位、写前核当前基线/邻接，写后再返独立 POST；不预签。来源补筛与整日验收另计。

## 分布式与跨类定点补筛及来源抽检

复核者：Mencius。两侧实际官榜页头分别仍是 04-21（重放 `02:09:58Z`，332/33/208）与 04-22（重放 `05:13:19Z`，811/47/511；4,144,225 bytes、SHA 与 DISCOVERY 一致）。两重放均在北京时间 04-22，夹的是实际换榜，不报精确换榜时刻。以同一当窗榜为入口：`cs.DC/AR/PL/OS/PF` 与 LLM/TP/collective/serving 等标题同义组返回 14 条；Cross/Replacement 同类及 `LG/AI/CL` 的 KV、稀疏 attention、推理调度组返回 LServe，核原已处理；另定点召回同段 Context Parallelism 和 C2R。Cross/Replacement 的防御/隔离标题组返回一个任务专用 NIDS 项；另有静态分析命中。独立再扫 Cross #812–858 共 47 条的相关主题标题，补看 #833/#843 的完整题摘。只将实际判定的信号交作者，不把 1,369 个条目或本轮命中数当逐篇队列或全学科覆盖。

| 实际位置 | 定点核到的信号和下一步 |
| --- | --- |
| New #213 [FGMP v1](https://arxiv.org/pdf/2504.14152v1) | 建议准入 2+2+2=6。容量/精度选择要由在线 activation 量化器和分块 datapath 消费；Fisher 加权的权重/激活块精度选择与 clipping 不是只换标称位宽。正文 Fig.3 明确合成的是标出的硬件部分；作者标准审阅应把 Llama-2-7B/WikiText-103 质量、块占比、权重内存、估计能耗和实际部署分账。原榜日 04-22，PDF 所印 04-19 不能代公告日。 |
| New #326 [FLOW/FlexCiM v1](https://arxiv.org/html/2504.14365v1) | 建议准入 2+2+2=6。已核 §IV–VI：按层同时可选 N/M，不是 OWL 固定 M 下单调 N；拆分/重组数字 CiM sub-macro 是消费侧成本，28nm RTL 综合/P&R，不写实片。作者保 T1 比较、T2 面积和“参数进全局 SRAM、不计 DRAM”；正文 §VI-C 的 1.72× 与摘要 1.75× 不串写为单一证明。 |
| New #649 [MoE Parallel Folding v1](https://arxiv.org/html/2504.14960v1) | **排除机制首发，保论文新证据线索。** [NVIDIA 0.11.0 PyPI 官方包](https://pypi.org/project/megatron-core/0.11.0/#files) 的 x86-64 CPython 3.11 wheel 在 `2025-03-14T21:15:33.982533Z` 已上传；实际下载 SHA `39e33facea239e6039000ce003ab7c8877645d31f6a7988b79d44c8ae7f0d667` 与发布记录相同，静态读 `parallel_state.py` L674/L697/L713 见 attention/expert 两个 rank generators、expert `CP=1` 与相同 PP rank 组约束。故 04-22 只可处理论文新增的公开受限比较，不称独立映射/V 步骤首发。§4.2 T1 的 MCore→Folding，Mixtral 46.3→49.3% 与 Qwen2 35.3→39.0% MFU，BF16、capacity factor 1 的 drop-token 对照，不以该表批准 dropless、同收敛或普遍拓扑收益。作者只按新增评价/反事实决定是否收正式项，不动机制的早公开归属；未安装运行 wheel。 |
| New #653 [SLO-Aware Scheduling v1](https://arxiv.org/html/2504.14966v1#S4.SS3) | 建议准入 2+2+2=6，定点深入纠错：不同请求按 TTFT/TPOT 或完成时限分目标，联选批量和优先级。Alg.1 L29–32 先接收更大 `f`，否则对 `f_new≤f`、`T>0` 的 `exp(−(f_new−f)/T)` 比 `rand(0,1)` 小才接收，按印刷式不会接受更差解；不替作者改式、不把实验认作该伪码的实现。§5.1–5.2 的人工分批发请求、混合数据、图注与正文设备口径及 Appendix 中两个不同最大值要分开，不签普遍 SLO。 |
| New #764 [MILS 费用反证 v1](https://arxiv.org/html/2504.15199v1#S4) | 建议 1+2+2=5，负面对照只定点核 §§4–5/T1–2。独立实付成本可提醒逐图多轮 scorer/生成要计费；MILS 是 A100，BLIP-2 是 A10，GPT-4V 是服务调用，费用和运行时不能当等硬件、等质量或迭代次数的因果对照。仅支持有限账单，不把原 MILS 论文早稿另当新材料。 |
| Cross #833 [Optimal Scheduling of Dynamic Transport v1](https://arxiv.org/html/2504.14425v1#S3) | 有明确生成理论信号，建议 2+1+2=5。是给定 transport map 后对路径时间重参数化，缩小空间速度场 Lipschitz 上界，不是训练批调度。§3 的构造有 map/空间条件，§4 是理论示例；作者须区分理想 schedule、学得的场和有限步实际误差，不以此承诺更少 NFE 或图像质量。 |
| Replacement #1212 [C2R v1](https://arxiv.org/html/2504.01337v1#S3) → [v2](https://arxiv.org/html/2504.01337v2#S3) | 不入重要修订。原家族只定点与 04-04 旧归属对照；精确两版 §3–6 实际 HTML 的正文 `p`/表文本归一后，逐区 20/9/1/1 个对象一致；T3 仍以 profiler A2A 比例乘冗余率，不是新 dispatcher 墙钟实测。未宣称完整源码或版本字节相同。 |
| 代表排除 | Cross #843 是一般主动推断/free-energy 规划重述，题摘未给模型驱动工具执行、长程 LLM 规划或基础模型对照。New #146 是可视化分析应用，未把数据流验收提升为可迁移的 Agent runtime 合同；#460 和 Replacement #972 是电路/RTL 任务，不是 LLM 加速器执行。Replacement #1173 只读 [v2 题摘](https://arxiv.org/abs/2503.09002v2)，属于 OS 静态检查器合成；#1225 只读 [v2 防御题摘](https://arxiv.org/abs/2504.04367v2)，是异质联邦、固定 NIDS 分类的服务器防御。两项不作为 LLM Agent/训练服务增量，不读漏洞材料、载荷或复现步骤，未作逐版本机制等同性结论。 |

来源抽检：实际 parse [OpenAI News RSS](https://openai.com/news/rss.xml) 的 `pubDate`，窗内仅 Speak `10:00Z` 及 Washington Post `06:00Z`，与现处置一致。Anthropic 两个可读重放复算 `publishedOn`：News 危害框架为北京 04-22 02:46，Research 的 Values 则为 04-21 19:50；无把 News 窗内正文当此前监测技术首次发表。Google [唯一近窗 Research Publications 原回放](https://web.archive.org/web/20250420190901id_/https://research.google/pubs/) 本次 HTTP 200、34,215 bytes；`#filter-results.mock-results` 下 86 个空占位、0 结果链接，CDX 唯一命中不等查到正文。Z.ai/ERNIE/MiniMax 的已留原 CDX 响应为空，仅确认此类缺口，未称终态全站无稿，也未扩查暂停或限流来源。

**实际停点：** 回执已处理首批纠正/两处 PRE，并将实读的新信号、去重和代表排除交 Dirac。可执行剩余为作者对 #213/#326/#653/#764/#833 与 #649 的限定新评价作正式处置和投影，以及协调查写位、写后返独立 POST；机构这里只作抽检，待日级再对实际来源停止和重开条件签收。现有 16 项维持，不代作者加表、不签整日。未写主稿、Books、State 或 Git 索引；无 Catchup。

## Ch24 与 Ch38 当前写位局部 PRE 重确认

复核者：Mencius（本日非作者、非写稿人）。按协调人已保留的两个写位，只复核当前工作树、完整两侧和 [逐字稿](BOOKS_HANDOFF.md#两段逐字-pre待独立复核)。拟稿全文件 SHA-256 `2a974fb5e4e5d08fe2f152805cf886c47460a18f0425fce0c0e750f4b698cc81` 与前次相同，两段去行尾 SHA 也分别等于前次签收。两章整文件有漂移；以下仅重确认局部相邻，不归因、不回滚或批准别处。

- **Ch24 DDT-LLaMA：局部 PRE 重确认通过。** 实读 [L4360](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L4360) 完整表示目标/decoder 消费段及 L4362 完整 feature-only 梯度与 pixel decoder 段（含原 marker）；唯一间隔仍为一空行。拟段及 `SF-2025-ARXIV-2504-14666` 尚未出现。只在 L4360 后、L4362 前插入原批准一段；当前写前整章 SHA-256 `7125bfba524f51b92d1f226b54b9a4666aec06b6fd07e6124fb3c7d7c87b1537`。
- **Ch38 SlimPipe：局部 PRE 重确认通过。** 实读 L162 的跨 micro-batch attention，L164 的 InfiniPipe 切片及 K/V、dKV 寿命，保留其 [L166 原 marker](../../../../../books/part-04-training-system/38-pipeline-parallel.md#L166)；L168 完整 WATOS 段仍是借驻留而非借算，原 marker 与它之间仅一空行。拟段及 `SF-2025-ARXIV-2504-14519` 尚未出现。只在 L166 后、L168 前插入原批准一段；当前写前整章 SHA-256 `be07a611efa5678e60a3ebc35e8286b58ad1da392a5296e20cd729fa5af1ba98`。

两章限定 `git diff --check HEAD` 无报错。以上 SHA 供实际写后逐段逆向复核；本回执不改书、不重审论文、不预签 POST 或整日。

## Ch24 与 Ch38 实际写后复核通过

复核者：Mencius（本日非作者、非写稿人）。基于两处已重确认的 PRE，独立读回实际新段与完整两侧。与 [批准逐字稿](BOOKS_HANDOFF.md#两段逐字-pre待独立复核)（SHA-256 `2a974fb5e4e5d08fe2f152805cf886c47460a18f0425fce0c0e750f4b698cc81`）逐字节比对；两项 marker 各一次。仅在内存移除各新增段和其后空行，两个整章都恢复到各自重签的写前 SHA。

### Ch24 DDT-LLaMA：实际 POST 通过

`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 L4362](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L4362) 是原批准正文和 `SF-2025-ARXIV-2504-14666`。L4360 的生成目标、噪声尺度与 decoder 消费，及 L4364 的 feature-only 梯度隔离与 pixel decoder 原段和 marker 未改。新段保留前向噪声编号与反向消费方向、AR 先生成完整码串，以及开放域反侧、全链费用和原解码器回退。写后 SHA-256 `a0d46068f0702e44e7b6ace176e3f8e0e0e3a67f6ee76a9654c3d6e3e2dab0bd`；逆向还原 SHA-256 `7125bfba524f51b92d1f226b54b9a4666aec06b6fd07e6124fb3c7d7c87b1537`。

### Ch38 SlimPipe：实际 POST 通过

`TRAIN-PIPELINE-PARALLEL` [Ch38 L168](../../../../../books/part-04-training-system/38-pipeline-parallel.md#L168) 是原批准正文和 `SF-2025-ARXIV-2504-14519`。L162 的跨 micro-batch attention、L164–166 的 InfiniPipe 与原 marker、L170 的 WATOS 驻留分支均保留。新增只分担同一次 attention 的部分可见前缀并共同归一；对应反向完成才释放 KV，远端 dKV 最后一消费者另验，不从前向图推定反向协议。写后 SHA-256 `468123ddc8f4e4045b8e0460dd152d8b16d80a5c6b65857e81bfb02eea3fa45c`；逆向还原 SHA-256 `be07a611efa5678e60a3ebc35e8286b58ad1da392a5296e20cd729fa5af1ba98`。

两章限定 `git diff --check HEAD` 通过。可同步上述两项为实际整合；本回执不审核新证据或日级投影，不签整日。未改日报、书稿、State 或 Git 索引。

## 补筛六项正式回读及日级覆盖纠正

复核者：Mencius（本日非作者、非写稿人）。复查实际 README 六部分、六项作者证据、精确 v1 必要原件、对应 Books 现文及当日来源账。保留原 16 项已做的正式证据与纠正回执、两处实际 POST，不重做无变化内容。§3/4 实际为 22 个互异 URL、逐项一一对应，公开日均为北京 04-22；14 标准、8 深入（含重要修订/纠错/反证及书稿采用域）；Books 为 2 整合、6 已有覆盖、14 仅报告，无暂缓写入。README V3 机械校验通过。

| 官榜位置 | 正式证据与实际投影 | Books 处置 |
| --- | --- | --- |
| #213 [FGMP v1 PDF](https://arxiv.org/pdf/2504.14152v1) | **通过。** §3 的 Fisher/阈值分权重、激活两套；§3.3 加权 scale 搜索只给离线权重，激活用动态 max。§5.4/F8–10/T4 的 70% NVFP4 同 Wikitext-103 的 PPL 和点积能耗，近全 FP8 mux 反增；10,356/2,995 µm² 是同 16 lane 的综合 datapath，PPU 另列，非整加速器或服务。长证据的章节引用请顺手改正：512×512、单 A100 不到三分钟在 §5.3（并测权重与激活 Fisher 收集），F8–10/T4 是 §5.4；不影响 README 的值或采用。 | 仅报告；Ch49 L323 起的数值和真实 workload 共同验收，并未被点积综合/估算闭合。 |
| #326 [FLOW/FlexCiM v1](https://arxiv.org/html/2504.14365v1#S4) | **通过。** §§IV–VI 将层间可变 N/M 与 sub-macro 的数据/位置消费拆开；T1 约 50% 目标稀疏率下 Llama3-8B dense/OWL/FLOW PPL 6.13/8.02/7.03，约 60% 时 FLOW 15.24 仍远离 dense。T2 1.03/0.98 mm² 是门级设计比较；28nm RTL/P&R 与 DNNWeaver/CACTI 估算分开，假定参数全入全局 SRAM、不算 off-chip DRAM。摘要和正文峰值不齐，不采。 | 仅报告；Ch49 L1050 起分 mask 选择、地址和执行验证，新证据是专用硬件设计点。 |
| #653 [SLO-Aware Scheduling v1](https://arxiv.org/html/2504.14966v1#S4.SS3) | **通过，定点纠错。** Eq.2–3 分母是各请求 E2E 时延和，非共同窗口。Alg.1 L29–32 在 `T>0` 且 `f_new≤f` 时所印指数至少 1，不可能小于 `rand(0,1)`；不推定实际实现、不改符号替论文认证。正文双 V100 和 F7 标 A100 均保留，人工分批送入与默认 runtime 组批不等同，F7 有微退；Appendix 5× 达标和 31.6% 平均时延是两个工作点。 | 仅报告；Ch56 L289 起的 slack、估计误差与保守回退不被此有限比较替代。 |
| #764 [MILS 费用反证 v1](https://arxiv.org/html/2504.15199v1#S4) | **通过，定点反证。** §4–5/T1–2 的作者所报 COCO 5,000 张口径与 50×100/初始后十轮对应；$291.66/$0.65/$5.41 与 CIDEr 0.3231/0.8569/0.5917 同时保留。A100/A10/远程 API、计时聚合、配置和输出质量都不匹配；不推单轮节费、等配复现或卡时。 | 已有覆盖 `PLATFORM-COST`，Ch70 L180–184 已按目标核模型、工具、重试、空闲与失败，不按单次请求代替总账。 |
| Cross #833 [Dynamic Transport v1](https://arxiv.org/html/2504.14425v1#S3) | **通过。** Assumptions 1–2、§2.3–3 固定紧致凸域上 C¹、Jacobian 正定且有非单位谱值的 map 与直线插值，只以非降端点固定 `τ` 调速。§4.1/App B 的高斯为另论的无界例；`τ′` 随时间在压缩时降、扩张时升，使对应末/初端减速。控制的是最坏空间速度场 Lipschitz 常数，不是学得的场、离散误差或实际 NFE。 | 仅报告；Ch24 L586 起已有指定路径、训练场与求解分责，无据改实际 solver。 |
| #649 [MoE Parallel Folding v1](https://arxiv.org/html/2504.14960v1#S4.T1) | **只准入论文评价并通过。** 复用更早官方 wheel 实物与时间，不重记双 rank generator、expert CP=1 或同 PP 机制。实际 §§4.1–4.4/T1/F5–6 给新增同 H100 集群择优布局对照：BF16/GBS256/capacity factor 1 丢 token，Mixtral 128 卡 46.3→49.3、Qwen 64 卡 35.3→39.0% MFU；F5 固定 attention TP4/CP1、EP×ETP 8/16，>70% 是细粒度模型的 MoE 层，F6 的 CP×EP 域是另一个设置。§6.1 dropless 8x7B 40B-token loss 对照不能为 T1 同收敛签字。`1+2+2=5` 仅评论文新增边界。 | 仅报告；Ch40 L191 起已有 SP/CP 的分工和 dispatch 两侧 ownership 验收，受限布局对照不批准通用开关。 |

**范围与排除。** 旧两次实读官榜及查询复用，本次由实际榜重新映射六位置、两修订和代表排除，未增宽榜待审队列。#68 与 Seed 早报告同核；Seed 论文 token40 实有 19 卡、Blog token0 17 卡，04-22 论文卡仍是旧 Prompt Depth Anything，下一榜才有 v2；DDT 项目早 commit 字节同当窗重放，但未证较早部署。#1212 C2R §3–6 同版差不入，#318 只留此前验证的局部防御反侧，不把其余内容当候选；#359、#146/#460/#972、Cross #843、#1173/#1225 按既有范围/任务/防御边界关闭，不深入攻法。Eagle 具名早档的旧 403 不重试，只有带可信日期的同正文才重开，不移本日。机构抽检沿用先前 OpenAI RSS/Anthropic 归属，并复看 OpenAI Research 两侧各九张实际卡；Meta 同 Publications filter p8→p9、Blog 早晚和 Engineering 零条；Qwen 两页各五篇；DeepSeek/Kimi/Baidu/Z.ai/MiniMax 只按所列窗内具名仓/目录判断。Mooncake 具名一条只作 Store 设备发现接线排除，不当发布；MLSys 官方是 LServe 会议同一身份，非本窗首发。混元继续暂停。

**必须纠正后才能签 DAY：Google Research Publications。** 撤回上文来源抽检里「原回放仅占位」的整页结论。实际 04-20 [左侧快照](https://web.archive.org/web/20250420190901id_/https://research.google/pubs/) 的 `#filter-results.mock-results` 的确是 86 空占位，但同页 `[data-hot-swap="pub-list"] .row-card` 有 15 个真实、带摘要或正式详情入口的卡。把同一精确路径 CDX 延到 04-27 又得到并实读 [04-25 21:46Z](https://web.archive.org/web/20250425214620id_/https://research.google/pubs/) 与 [04-27 07:54Z](https://web.archive.org/web/20250427075446id_/https://research.google/pubs/) 两份各 15 卡；每份与左侧只重合 2 个 URL，不能假定一份首页涵盖整个空隙。卡只有年/会议信息，不支持首次加入日期。代表主线定点：[BRIDGE exact v1](https://arxiv.org/abs/2502.00330v1) 2 月已公开、[InstructPipe 同族 exact v3](https://arxiv.org/abs/2312.09672v3) 及 [Google 04-18 同机制官文](https://research.google/blog/instructpipe-generating-visual-blocks-pipelines-with-human-instructions-and-llms/) 早于本窗；左侧 YETI、Ads moderation 亦有旧稿。数据库、眼动、领域评价与基线安全题材不扩大为主线，不读操作材料；没有由这批首页核出确定新入项。现仍缺本窗可定日、具名公开结果，不得写日级零命中。这与 DeepMind Publications/News 及 Research Blog 的已查切片不是同一个缺口。

**本阶段结论：六项正式证据、处置与 22 项候选投影通过；整日暂不签。** 请 Dirac 只修 README §2 Google 行、§5 重开条件及 SOURCES 的「唯一／仅占位」说法，替换为上述实际三张首页与定日缺口，保为终态外部保留，不用于正面证据、Books 或无遗漏断言。FGMP 长证据章号可同时校正。不需重扫机构、重读已签材料或重开 Books；待实际修稿回核后签日级。仅写本独立回执。

## 2025-04-23 整日非作者签收（DAY）

复核者：Mencius（Codex，本日非作者、非书稿写入人）

结论：通过

实际回核 Dirac 修后的 README §2 Google 行、§5 和[来源账三份实际回放](SOURCES.md#google-research-publications-三份实际回放)，并用保存的三份原 HTML 复算。04-20 19:09:01Z、04-25 21:46:20Z、04-27 07:54:46Z 各有 15 张真实卡和 15 个不同详情 URL；每页另有 86 个空过滤占位，两种容器未混用。两份后档各与左档重合 2 个 URL，彼此重合 4 个。实际修稿没有把目录出现时间当公开日，不重记已证早稿，不报目标窗零命中。§5 把这一缺口同已核 Research Blog、DeepMind News/Publ. 的有限切片分开，仅在可把具名正式原件定到北京 04-22 的证据出现时重开；不用于正面证据、Books 或无遗漏断言。FGMP 长证据已实际改为 §5.3 的权重与激活 Fisher 收集、§5.4/Figs. 8–10/Table 4 的硬件评估，未改变采用结论。

本日北京 2025-04-22，自实际官榜 811 New / 47 Cross / 511 Replacement 起做本合同主题的有界筛选；复用本文件已签的日期、具名修订、去重、分层代表排除与其余机构/触发范围，不重新扩扫。22 项的正式证据、处置与 §3/4 投影均已独立核验：14 标准、8 深入，2 整合、6 已有覆盖、14 仅报告。两项整合采用本文件 Ch24 L4362 / Ch38 L168 的实际 POST；无额外 Books 待办。Google 定日、Z.ai、ERNIE、MiniMax 的目录缺口和用户暂停的混元分别保持原限制，Eagle 更早同正文只在取得可信日期时定点重开，不发无遗漏或普适性能保证。

此前退回的 Google 投影条件已解除；未发现另有可执行的普通待办。当前 README V3 机械校验通过；此签字只认实际有界范围。交 Dirac 据本节同步 README §1/§2/§5/§6 和状态：arXiv 的「未完成」只待本次复核，改为约定范围「已检查」，Google 等真实外部缺口状态不抹平。仅追加独立回执，未改主稿、书稿、State 或 Git 索引。
