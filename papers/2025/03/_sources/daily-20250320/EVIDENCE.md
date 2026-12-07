# 03-20 Daily：首批作者证据

日窗是北京时间 2025-03-19；[独立准入与 DAPO 同核去重](INDEPENDENT.md)前置成立。以下只记录已读的必要原件，不预签实际证据或整日回执。

## ML-SpecQD

[v1 §§III–IV、Tables I–III](https://arxiv.org/html/2503.13565v1#S3) 将相同 BF16 target 离线 cast 至 MXFP4 作 weight-only draft；此步没有再蒸馏该草稿模型。第二层用更小 draft 帮量化模型处理起草，最外 BF16 target 仍验证提交，量化权重不是无损替换 target；不同 tokenizer 的层间还存在 token 对齐和置信设置。Intel Core Ultra 9 285K、DDR5 7200、作者测读带宽 104 GB/s，以 8 个 assistant draft tokens、greedy、100 条 MBPP 运行 Qwen2.5-Coder 7B BF16，Table II 相对 target-only 的几何均值为 0.5B draft 2.64×、MXFP4-7B 单层 2.03×、两层 2.72×；单层小 draft 与两层的实际小模型精度也不同。更高接受率的量化 7B 并未直接胜过更便宜的小模型。Table III 两层仅换相关 GEMM 路径时是 2.16× 与 2.72×，说明少存 bits 仍受解包/实际乘加与验证 shape 支配。不同硬件、并发/更长上下文、尾 SLO 及随机采样等价未验证。对照 [Ch48 已有的验证 shape、分层 proposal 与量化草稿](../../../../../books/part-05-inference-system/48-speculative-decoding.md)，新工作点是受限 CPU/内核对照，仅报告。

## Multi-Agent 失败分类

[v1 §§3–4、Table 2 与 §6.1/Table 4](https://arxiv.org/html/2503.13657v1#S3) 将角色/规格与系统设计、agent 间错位、验证与终止分开标注。典型警示不是“多人协作必坏”，而是对同一失败轨迹先区分定义错误、未把结果交给消费者、以及完成断言未由外部检查分别掌握，修 prompt 或拓扑不自动修复其他类。150+ 是五个系统所得轨迹总体；三名独立标注者各轮五条，首轮旧规则 κ 0.24，收敛规则后两轮 0.92/0.84，摘要的 0.88 不是 150+ 条全量人标。o1 few-shot 94% 与 κ 0.77 只在末轮小样本，剩余机器标注分布不是外界普遍失败率。§6.1/Table 4 的 AG2 改写含验证与拓扑两种干预；GPT-4 新拓扑的小差额 p=0.4，而 GPT-4o 干预对基线有 p=0.03 的作者报告，不能归为统一拓扑优势、同成本收益或完整因果分解。[Ch82](../../../../../books/part-07-agent/82-multi-agent.md)已保角色交接、独立验证与终态对照，不另立固定分类；仅报告。

## AccelGen

[v1 §§4.2–4.4、§6.3、§7](https://arxiv.org/html/2503.13737v1#S4)用线上迭代与离线完成时间两类期限，把剩余时间反馈给 prompt 分块和优先顺序；按每项 GPU 工作与新增 KV block 联选下一批，不把 token budget 等同可用显存。微切分越细可能压低一次干扰，却增加层路径/调度和等待次数。合格完成的 goodput、迭代的达标、离线 JCT 与总吞吐须独立比较；已知全部到达/输出时长而用 Vidur 寻解的 Oracle 不是在线可用 baseline。§3/§6 是 OPT、Llama 与 A100 的有限应用混合、作者自行分配的 TTFT/TBT 合同；§3.1 中八卡及分列的 PP/TP 读法不能明确闭合，不采用统一倍数。§6.3 分别移除 Order/Chunk/Batch，Order 对其 goodput/SLO 影响最大而 Chunk 对吞吐更大，但不锁定所有实际 scheduler 的方向；§7 明示调度延迟和长 prompt 自身的潜在代价。只留这个迭代约束工作点，不把内部门限叫生产 SLO 保证。

## CacheOPT

[v1 §§2.3–2.5、§3.2–3.5、§§5–6](https://arxiv.org/html/2503.13773v1#S3)让有置信余量的缓存需求提前参与批入：先满足 critical 请求，再将预计 `m` 轮内完成但未获足额的运行请求纳入 non-critical 余量分配，另保公共余量。§3.3.1 可借的是其他在途请求已预留但未写入的尾部容量，不回写其他用户的 KV。§3.4 抢占先按配置 TBT SLO 档位由宽到严；同档先选估计剩余生成较长，再在剩余工作相近时先选 KV 占用较小，不能与 §3.3.2 的实时剩余松弛量混同。换出/重算分界须按实际部署 profile 核；Fig. 8 的 4K 是该长度扫描与设备传输工作点，不是普遍复杂度或阈值。§5 测尾 TTFT 与“所有迭代均达标”的逐请求 TBT 指标，长文集收益较大但大模型多卡降竞争差距变小；启用多项改动的总差额不能只归给 padding 或借用。§6 的有界/独立请求与置信校准是概率解释前提，生产相关到达、长度漂移、换入抖动、预估和保留本身均有费用。Ch56 只拟核同实例未写尾部的可撤销借用。

## vLLM v0.8.0

[同版发布](https://github.com/vllm-project/vllm/releases/tag/v0.8.0)与 [V1 Alpha](https://blog.vllm.ai/2025/01/27/v1-alpha-release.html)区分早期架构与正式迁移。tag [启动检查](https://github.com/vllm-project/vllm/blob/v0.8.0/vllm/engine/arg_utils.py#L1196-L1229)证无显式设置时按功能/环境 oracle 选 V1 或 V0；强制 V1 时不支持项可能报错，不能把“默认”写成已统一删除 V0。发行说明、相同历史版 Guide 与 [精确 CacheManager](https://github.com/vllm-project/vllm/blob/v0.8.0/vllm/v1/core/kv_cache_manager.py#L91-L139)存在表面矛盾：即使全局启用 prefix caching，带 prompt logprobs 的请求在读缓存时仍回空块与零已算 token。历史 V1 调度从 prefix 查询结果决定该请求新算范围，不把普通生成复用的 KV 当成 prompt 每位置都已经取得的 score；[实现 PR](https://github.com/vllm-project/vllm/pull/13949)是 tag 行为佐证，不从标题断言禁止写入其他可复用条目。未运行历史 wheel/GPU，未证当前版本、精度等价或吞吐。须按 Ch50 现正文比较“复用对特定请求输出不充分”的机制，而非把旧 V0/V1 默认冻结成当前建议。

## TOPR

[v1 §2.3、§3 Eq. 7、§3.1–3.2](https://arxiv.org/html/2503.14286v1#S3)的目标由行为分布 `μ` 的离线轨迹 `τ` 支持，以当前策略 `π` 的轨迹概率算比例 `π(τ)/μ(τ)`。将正例比例设正下界可维持小概率成功的更新信号，负例下界为零使负例在实际概率变小后可渐退；上限用来限制极大比例的方差，不恢复原目标的无偏性。二值 `R₀=±1` 减常数 `c` 后，正负强度是 `1−c`、`1+c`。例如正负各半、`c=0.5` 时仅按此系数算正侧有效权重四分之一，轨迹仍都在文件中；全梯度还受比例和 score 方向影响，不能把该统计变成实际重采样或梯度比例。

[v1 §§4.1–4.4](https://arxiv.org/html/2503.14286v1#S4)的单 H100 节点、每 GPU batch 1、Llama 3 8B、数学答题使用每轮固定样本及一轮迭代内一个 epoch，未使用 KL；生成和答案解析条件有界。用所有负例与仅正例的 Fig. 4 对照、后续新一轮以更新政策重采候选是不同实验；不能把选样、加权、模型起点与预算差额归于一项 taper。§4.4 的 verifier 训练另消费 70B 产生的题解和验证、480K 数据；其效果不是线下训练的 8B generator 普遍等效 70B。与 Ch33 固定样本/偏离、Ch32 PPO 的数据支持比较，拟采用只到目标中正负支持与权重不能脱钩，待非作者核。

## Play2Prompt

[v1 §2.2–2.5、§3、Limitations](https://arxiv.org/html/2503.14432v1#S2)分两个阶段：用经受控工具执行/验证的例子做候选，再用这组代理例来比较文档方案；不能拿选方案用过的例子包作独立验收。BFCL 与 StableToolBench 将改过的说明/示例交置不同调用模型，文档与例子均改比只改文档更好是 Table 4 的局部对照；同一评估还存在受模型、工具和数据切片影响的差异。单工具生成的代理集不测试多工具依赖；大参数空间、需要前序调用产物时也有明确限制。需计生成、沙箱调用、筛选和独立任务的重测；不执行任何工具，不提供外部系统探测流程或授权推论。[Ch78](../../../../../books/part-07-agent/78-tool-calling.md)已有用真实允许路径约束文档声明、合成后独立核效果和版本发布，本文只留有限案例，不重复写入。

## Anthropic Frontier Red Team

[作者发布](https://www.anthropic.com/research/strategic-warning-for-ai-risk-progress-and-insights-from-our-frontier-red-team)在官页提供的显示日为 03-19，只取防御与治理部分。四次发布的公开回顾提出预先制定评价计划和定义能触发更高防护的能力阈值，并说明英美机构的发布前独立测试作为特定模型安全级别判断的输入。外部输入不等替发布者决定，受控评估也不等开放环境的风险保证。未给评估如何在所有任务、模型、权限和人类基线抽样上同分母的材料，本日报不转述跨域能力趋势或机制；不记录操作性测试、步骤或材料。只报告有范围的厂商流程事实，Ch66 的独立评估、证据版本化与发布门分责不改。
