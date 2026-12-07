# 2026-11-10 初筛与增量审阅

唯一作者：`nov10_daily_author`。窗口2026-11-09北京时间自然日。检查起点2026-11-10T09:18+08:00；仍在进行，不把原始目录数量当候选数。非作者准入及最终复核由root保存于REVIEW.md。

## 实际入口与边界

12类官方`https://arxiv.org/list/cs.<cat>/new?show=2000`已实际下载，均头`Monday, 9 November 2026`，不是以v1提交日落窗。原件为本目录`arxiv-cs.*.html`，new/cross/replacement完整展示数：CL41/37/68，LG121/92/204，DC20/9/10，AI94/125/178，CV93/24/93，RO54/6/43，AR5/5/1，PL4/2/3，OS6/0/1，PF0/10/1，IR13/4/8，MA11/3/12。标题导航用于LLM/model表示/优化、多模态基础生成/世界模型/VLA、训练/推理/GPU运行时、RAG/Agent/评估主题补检；非全学科逐项关闭队列。跨类同ID只读一次；旧IDcross不自动视首次公开，replacement不因版本变化视重要修订。各批继续记录尚可执行工作。

## 首批校准

root R1/R2已经独立核4项准入与两项代表N；原始完整题摘/核心见WEB_D–F及官方HTML。

| 身份与原文 | 原有约束 → 本次新增 → 待核选择 | 初步分数/路径 |
| --- | --- | --- |
| [BitDecoding-FP4 2611.09825v1](https://arxiv.org/abs/2611.09825v1) | FP4 KV容量收益不等于可用attention → Q双残差、P下溢缩放、K异常值与softmax协同 → B300下质量/带宽选择 | 2+1+2=5，标准必要 |
| [MINE 2611.09424v1](https://arxiv.org/abs/2611.09424v1) | batch1权重带宽受限 → dtANS张量/GPU调优及memory-latency Pareto → 是否熵编码后解码成本可回收 | 2+1+2=5，标准必要 |
| [RPEG 2611.09207v1](https://arxiv.org/abs/2611.09207v1) | RL阶段跨步依赖限制局部优化 → 数据中心IR联合结构/执行/多级硬件模型 → 有界异步与fusion/parallel共同选择 | 2+2+2=6，标准必要 |
| [DUET 2611.09239v1](https://arxiv.org/abs/2611.09239v1) | block diffusion反复处理历史与整个block → block内复用稀疏历史KV、浅层预测位置并稀疏深层query → 两种稀疏是否互补/短上下文失效 | 2+1+2=5，标准必要 |

上述评分只评新增命题，不把成熟量化/稀疏/RL原则或Books主题计分。审阅未完成；不能从摘要数字推断复现或生产能力。

## 机构原文贡献前排除

- [Seedream5.5](https://seed.bytedance.com/en/blog/more-realistic-images-more-stable-editing-across-100-rounds-introducing-seedream-5-5?view_from=content_recommend)，官方Nov9。读完整核心至Summary：像素保留仅解释为targeted training；RGBA/100轮演示、六应用MagicArena/MOS/GSB/文字错误率缺少可支持新的训练/表示机制或既有主线判断修正的对照。不是因未开源或机构排除，而是当前正文没有形成可长期保留的具体新增命题；不评分，不进Books。root R1/R2实读全文核心同意。
- [Testing Claude on real-world electronics design](https://www.anthropic.com/research/claude-electronics-design)，官方Nov9。完整核心与limitations：三个原型、PCB Gym/BenchCAD成绩和既有工具/设计检查循环，未公开新训练/Agent机制或控制到足以修正通用判断的证据。原型由人类物理制作，未电气/天线/热与商用认证，不写完全自治闭环。不是因Science团队标签排除。root R1/R2同意N。

## 第一批完整题摘贡献分流（待证据审阅）

本批以CL目录相关标题为主，辅以跨类同ID去重。完整原始题摘均在`arxiv-cs.CL.html`对应`id="<ID>"`和其后`dd`；不以搜索摘要代替。

| ID | 判断与具体增量/排除理由 | 预评分 |
| --- | --- | --- |
| 2611.08639 | I：MCQ早期答案token/head与拒答竞争的干预证据，区分知识分数和安全机制 | 2+1+2=5；具名安全评价反证，深入受影响命题 |
| 2611.08643 | I：GEPA只可改persona block且通用block字节冻结；五mutation scope/三seed/OOD，不把收益因果归于边界 | 2+1+2=5 |
| 2611.08683 | I：KMeans二分组织与线性probe可读细粒度信息分离，局部表示证据 | 1+1+2=4，关闭必要 |
| 2611.08711 | I：blackbox RL利用目标反馈而非外部猜扰动；奖励/训练设置无普适最优 | 1+1+2=4，关闭必要 |
| 2611.08780 | I：25 biomedical/base配对knowledge abstention而非value拒答，泛化采用仅限受测配对；非用于引入医学应用，root范围校准通过 | 2+1+2=5 |
| 2611.08892 | I：self-training richness与不同Renyi entropy符号分离，五fresh seed/多表示，单entropy不代理quality | 2+1+2=5；具名评价反证 |
| 2611.08905 | I：Skills程序知识生成授权监督，区分任务成功与工具/workspace precision | 2+1+2=5 |
| 2611.08975 | I：entropy截断等价证明及ELIDE 936删除人工反证，scope-dependent内容保持 | 2+1+2=5；具名评价反证 |
| 2611.09042 | I：按学生错误频率/一致性分型并选分叉后可达纠正前缀，而非整轨迹rerank | 2+1+2=5 |
| 2611.09085 | I：romanized Indic语义指标漏script/English collapse，native评估与失败覆盖分开 | 2+1+2=5；具名评价反证 |
| 2611.09090 | I：无retriever shell search的词形锚点与冗余reward联合纠正多语RL collapse | 2+1+2=5 |
| 2611.09094 | I：结构想象Earth默认为固定novelty参考而非自由主观judge，公开六prompt条件与30重复 | 1+1+2=4，关闭必要 |
| 2611.09196 | I：概念profile声明stimulus人口/普通输入单位/双draw噪声，比较可分辨性 | 2+1+2=5 |
| 2611.09204 | I：OpenCoder行为稳定但carrier持续漂移，受控消融与注入功效检验反驳预注册settling | 2+1+2=5；具名设计反证 |
| 2611.09223 | I：anchor knowledge固定而提高application需求，区分知识缺失与应用失败 | 2+1+2=5 |
| 2611.09516 | I：subsecond SV原音频/denoise与fullVAD/截断控制，部署条件可改变选择；不外推全人口 | 2+1+2=5 |
| 2611.09554 | I：query相关分层relevance只改RoPE快旋平面，慢旋保layout | 2+1+2=5 |
| 2611.09597 | I：GRPO零方差rubric分unreachable teacher与saturated child critic两种修复 | 2+1+2=5 |
| 2611.09634 | I：偏好共同控制LoRA混合与归一reward，固定初始化比较仅改一侧 | 2+1+2=5 |
| 2611.09662 | I：token固定user retention vs recency在direct/reference要求表现相反，BEAM correctness审计未解，不采用可靠budget保证 | 1+1+2=4，关闭必要 |
| 2611.09770 | I：风险mask/历史编辑正交补空间与prototype gating，1000顺序编辑局部边界 | 2+1+2=5 |
| 2611.09807 | I：同store/generator/judge配对原子记忆vs RAG，四类+6.8pp但含adversarial仅+2pp不显著，措辞丢失边界 | 2+1+2=5；具名反证 |
| 2611.09868 | I：LRM最初decode activation calibration与层adaptive LUT组合，待核kernel质量/成本 | 2+1+2=5 |
| 2611.08495 | I：multiband characteristic function同时约束质量/分布而非多样性单指标 | 2+1+2=5 |
| 2611.08498 | N：semantic chunking+dynamic KG+vector fallback组合和单数据集指标；摘要未给模块有效性条件、失效边界或可修正选择的可辨增量 | 不评分 |
| 2611.08506 | I：dimensionality exponent拆sampling floor和declared-axis shift，两null纠正语言grammar载体混杂 | 2+1+2=5；具名测量反证 |
| 2611.08538 | I：同base/control teacher的无关几何数字传animal/facial偏好，训练数据量条件的VLM subliminal transfer | 2+1+2=5；具名安全反证 |
| 2611.08551 | I：SAE缓存压缩需site ceiling/reseed floor校准，重训feature retention不等于冻SAE保真 | 2+1+2=5；具名评价反证 |
| 2611.08669 | I：target隐态条件flow drafter+VAE/feedback/tree，匹配drafter/data比较AR与diffusion | 2+1+2=5 |
| 2611.08671 | I：greedy BPE近似比由1/3提高0.361且暴露旧packing relaxation边界 | 2+1+2=5，理论标准必要 |
| 2611.08752 | I：joint稀疏head选择+query-conditioned缩放而非先位置后强度 | 2+1+2=5 |
| 2611.08779 | I：JCMC干预signature/side-effect预算及rollback，四conditional定理无benchmark，仅核假设和结论 | 2+1+2=5 |
| 2611.08924 | I：QAT保BF16 momentum及top-r外残差sign，显式纠正低秩optimizer丢失有效方向 | 2+1+2=5 |
| 2611.08971 | I：区分private judgment/public social belief与恢复干预，agreement未必独立判断共识 | 2+1+2=5；具名评价反证 |
| 2611.08998 | I：同diagram复杂度twins+transcription/text控制，读取vs计算和旋转第二视角分开 | 2+1+2=5 |
| 2611.09147 | I：policy-conditioned obligation与judge变动admission分离，固定target绝对分敏感但排序稳 | 2+1+2=5；具名评价反证 |
| 2611.09203 | I：same-source copy非独立确认，nearcopy/reworded防御漏检与provenance模型差异 | 2+1+2=5；具名评价反证 |
| 2611.09454 | I：LoRA skill text恢复区分document-trained/behavior-trained及不用adapter的reward-loop控制 | 2+1+2=5 |
| 2611.09709 | I：ridge late-cache fill与keys/values/state splice归因；均值loss漏远距任务损失 | 2+1+2=5 |
| 2611.09721 | I：155多会话五memory的poison生命周期与系统差异，不把记忆抽象当单统一面 | 2+1+2=5；具名安全变化 |
| 2611.09803 | I：单forward decision head仍option order敏感，shuffle与parallel-layout分离控制 | 2+1+2=5；具名评价反证 |
| 2611.09848 | N：固定短消息hash-only sender/LLM receiver的经典压缩对比属于特定通信方案测量，当前增量未支撑ROADMAP模型能力或其训练/服务机制，亦非主线外基本方式突破 | 不评分 |

I仅表示通过贡献筛选，不表示实验主张已证实；4分仍须身份/日期/不采用理由关闭。以上各项目仍需必要精确版本/date/轻量撤改检查和按分数审阅。目录列出本日公告而非v1提交日，若abs显示更早正文/公开事件再定点核去重；不比较旧全文。

## 第二批系统完整题摘分流（待必要证据）

原文在本日DC/AR/OS/PF等HTML对应ID后完整`dd`，跨类去重；本批27项。范围明确不符只在此记录，不评分。全部仍为准入层，不冒充证据完成。

| ID | 实际增量或排除理由 | 预评分 |
| --- | --- | --- |
| 2611.08526 | I：custom microscaling从MAC原型扩大到Vortex TC metadata tiling/Perplexity-PPA集成代价 | 2+1+2=5 |
| 2611.08693 | I：analog array重表示/中心化/分块Hadamard配共享reference calibration，无重训的误差条件 | 2+1+2=5 |
| 2611.09254 | I：TwinHash输入重复与输出identity分离、typed reuse guard及跨tier驻留；不把非确定调用输入相同当结果相同 | 2+2+2=6 |
| 2611.09518 | N：通用multi-retention memory生命周期契约/FPGA迁移未给大模型计算具体联系；系统类比不够 | 不评分 |
| 2611.08697 | I：同CPU上freq/uncore/core/SMT对单多agent CPU侧latency敏感性，限制一台Intel/八实验 | 1+1+2=4，关闭必要 |
| 2611.09522 | I：shared fixed-point mesh dense matmul/online softmax共用，实测cycle与full-model外推明确分离 | 2+1+2=5 |
| 2611.08902 | I：burst导致prefix zero-hit自维持trap，all-miss恢复阈值与表面completion throughput不同，session cap真实救援控制 | 2+2+2=6；具名系统失效反证 |
| 2611.09225 | I：softmax近似把vector工作折入attention GEMM，量化operand误差floor与AITER/MI355X界限 | 2+1+2=5 |
| 2611.08660 | I：PyTorch-native计划可与手写dynamic区域组合、无新runtime，联合parallel决策出非uniform计划 | 2+2+2=6 |
| 2611.08713 | I：narrow decode spare capacity执行FP4 activation residue并片上合并，prefill selective compensation | 2+1+2=5 |
| 2611.08720 | I：resident whole-model kernel与共享urgent slack工作，区分shipping feature/手工research demo/未来compiler硬件 | 2+1+2=5 |
| 2611.08770 | I：传量化prefix+BF16 boundary与suffix重算重叠；synthetic handoff与real-weight E2E证据分离 | 2+2+2=6 |
| 2611.08864 | I：offline rollout排padding/skew/sorting三bubble，显式bounded observable lag；整体系统与scheduler增量分开 | 2+2+2=6 |
| 2611.08999 | I：生产cost异质负载隔离避免昂贵子集决定整个fleet工作点；不直接使昂贵request便宜 | 2+2+2=6 |
| 2611.09008 | I：NVLink switch multicast hot expert owner一次注入、固定group/多port调度与shared expert重叠 | 2+2+2=6 |
| 2611.09109 | I：PIC分布偏差导引token重算且独立生成/重算接标准engine，待核质量和selection开销 | 2+1+2=5 |
| 2611.09159 | I：early-exit runtime state/进度预测下个exit成本而非固定profile，CNN/Transformer共享路由保model-specific质量机制 | 2+1+2=5 |
| 2611.09411 | I：CPU预处理以GPU window为readiness deadline，descriptor放置在decode膨胀前，收益gate再collective重平衡 | 2+2+2=6 |
| 2611.09474 | I：分布PIC segment状态optimistic+event accounting、ghost hit调PC/PIC容量、queue/compute/transfer联合prefill placement | 2+2+2=6 |
| 2611.08508 | I：compile-time governance预编译动态batch/MoE事件到per-core schedule；power-matched H200部分理想外推非实测cluster | 2+2+2=6 |
| 2611.09093 | I：多cluster全局allocation与离线GP priority局部资源分离，待核baseline/task范围 | 1+1+2=4，关闭必要 |
| 2611.09652 | I：FL LoRA attack依赖server令pos embedding可训提供空间anchor；不能写frozen-pos原配置同等泄漏 | 2+1+2=5；具名隐私边界 |
| 2611.08509 | I：生成sched_ext分离verifier/build/runtime DAG repair与performance strategy memory，120真实配置 | 2+1+2=5 |
| 2611.08496 | I：GUI轨迹prefix/phase-vocab/schema speculation，MNN三device质量与存储联动成本 | 2+1+2=5 |
| 2611.08511 | N：Akira一般FreeRTOS/Redis/Nginx OS组合和隔离，无LLM计算机制或主线突破 | 不评分 |
| 2611.08516 | I：workspace transaction取代逐tool授权，CoW shadow/OS隔离/identity L7 secret injection/CAS；80攻击0成功仅被测集合 | 2+2+2=6；安全保证窄深入 |
| 2611.08638 | I：typed LLM program变量sharing/lifetime编译分析而非opaque suffix，重排+retention/prefetch | 2+2+2=6 |

## 第三批模型/训练/理论完整题摘分流（25项）

源为本日LG/AI完整`dd`，不因小模型、负结果或理论排除；也不以能映射章节为贡献。

| ID | 增量或排除理由 | 预评分 |
| --- | --- | --- |
| 2611.08936 | I：minibatch ratio尾部排序决定sample-wise clipping radius，不只固定单样本区间 | 2+1+2=5 |
| 2611.08712 | I：ZO扰动用forward activation谱几何而非盲噪声，显式随机假设下alignment/bias-variance | 2+1+2=5 |
| 2611.08775 | I：归一化网络每层spectral norm≤1仍input/parameter Lipschitz指数爆炸，rank-creating扰动可辨预测 | 2+1+2=5 |
| 2611.08787 | I：adaptive curriculum不变/interaction不增而修learner状态病理，区分课程构造与持续可训练性 | 2+1+2=5 |
| 2611.09175 | I：flow signed advantage给unfitting信号，reference velocity drift预算与adaptive multiplier稳迭代 | 2+1+2=5 |
| 2611.09302 | I：S-JEPA context prior/target posterior随机latent，deterministic limit是objective形式非严格模型包含 | 2+1+2=5 |
| 2611.09371 | I：offlineBC针对任意非stationary数据收集分布而非动态改变，robustDICE ratio修正 | 2+1+2=5 |
| 2611.09448 | I：RLVR reward-conditioned trajectory/mode entropy拆分，global token entropy不稳定排序accuracy | 2+1+2=5 |
| 2611.08500 | I：GraphTransformer depth contribution节点自适应AttnRes，routing-only donor swap核node aggregation失配 | 1+1+2=4，关闭必要 |
| 2611.08502 | I：Hessian-subspace topology proxy与优化wrapper，拟核metric/投影与rigorous claim限定，不照抄80模型/14.1% | 2+1+2=5 |
| 2611.08569 | I：EMERGE八行为base→FT matched benign控制，capability/coherence/refusal消混杂而非单EM分数 | 2+1+2=5 |
| 2611.08800 | I：fewshot CLIP用magnitude只选support、sign定步，无moment且static/dynamic分开 | 2+1+2=5 |
| 2611.08866 | I：graybox teacher-forced likelihood非对称path痕迹构directed spanning tree，source lineage仅概率推断 | 2+1+2=5 |
| 2611.08883 | I：restart离散event的continuous-limit surrogate gradient，可学momentum重置，理论假设必要 | 2+1+2=5 |
| 2611.08959 | I：weakteacher价值由student learning operator后的error决定；unlabelled不可辨/小投影标签成本界 | 2+1+2=5 |
| 2611.08977 | I：recurrent latent更新是energy gradient且能量供停止，exploration训练多解mode，不能由低energy签真解 | 2+1+2=5 |
| 2611.08997 | 待核：thesis Fisher nullspace degenerate posterior与sampling/confidence；需精确版本与既有论文关系，摘要不直接归首创 | 未定 |
| 2611.09024 | N：MLP teacher→DLN标准distillation与阶段/超参grid，20tabular任务提升未给distill机制新成立条件；不因edge字样收 | 不评分 |
| 2611.09048 | N：LeanDojo-v2统一data/FT/search/IDE工具，无摘要可辨新机制或评价盲区；版本与栈整合本身不准入 | 不评分 |
| 2611.09138 | N：statistical-physics topical review归纳meanfield/spectral/phase，没有具体新反证或足以修正重要选择的证据 | 不评分 |
| 2611.09217 | I：contracting latentflow给真实state注入与gain/decoder complexity及discreteRNN边界，不拿robot应用标签代机制 | 2+1+2=5 |
| 2611.09233 | I：CLT跨层统一L0分配难层预算、fixed pertoken sparse decode省compute/communication | 2+1+2=5 |
| 2611.09252 | I：数据mix切换下router bias纯I控制与P/D噪声传递，stationary负载平衡不代shift恢复 | 2+1+2=5 |
| 2611.09344 | I：safe baseline生产轨迹importance/betting anytime test及可和alpha终生gate，simulation只影响样本效率非保证 | 2+1+2=5 |
| 2611.09417 | I：critic可读action-dependent未来feature并构policy gradient而非仅exogenous，需核不偏条件 | 2+1+2=5 |

首批08780经root范围校准为I/2+1+2=5标准必要。表中“具名评价反证”只是提醒反侧位置，并不自动触发全篇深入；只有实际安全/纠错或影响Books具体命题时窄补，其他5–6维持标准必要。

## 第四批模型/训练/Agent完整题摘分流（24项）

| ID | 实际新增/排除理由 | 预评分 |
| --- | --- | --- |
| 2611.09030 | I：631config/28K rollout控制model/skill/feedback/curriculum，信息量不等可归因policy改进 | 2+1+2=5 |
| 2611.09670 | I：planner更强search利用preferenceRM导致真实return下降，oracle/人评校准不同及selection/trajectory保证分开 | 2+1+2=5 |
| 2611.09892 | I：generalist AMP统一harness直接控制vs specialist VLA/WAM，zero-demo与persistent memory增量需要核公平条件 | 2+1+2=5 |
| 2611.09847 | I：物理环境render为通用screen/keyboard/mouse接口，固定CUA仅换software跨4竞赛，核harness/episode边界 | 2+1+2=5 |
| 2611.09028 | I：small frozen scout prefill同时估质量与perquery输出成本，math/code与knowledge任务成本代理不同 | 2+1+2=5 |
| 2611.09382 | I：WSP局部参数编辑与holdout/cross-task失效，16轨迹中6保原权重，局部修改不等可靠可发现 | 2+1+2=5 |
| 2611.09715 | I：intent估继续概率/间隔并在线学reuse，区分语义intent与prefix相等；待核分类代价与回放/实测 | 2+1+2=5 |
| 2611.09792 | I：randomized trajectory intervention识别dynamic causal policy效果，不用静态benchmark排序替部署介入价值 | 2+1+2=5 |
| 2611.09863 | I：固定targetspace用flow仅作training路径一致性信号，配对identity与边缘结构分开；单细胞应用不作为采用域 | 2+1+2=5 |
| 2611.09625 | I：episode观测经test-time梯度编码worldmodel参数，而非仅context/RNN记忆；需核reset与测试数据权限 | 2+1+2=5 |
| 2611.09699 | I：keep-if-better噪声tilt条件定理与150/300步预注册失败，incumbent score缓存膨胀，不能有限search当平稳law | 2+1+2=5 |
| 2611.09736 | N：以既有halting/Σ1Π1区分有限witness与安全否证，给现成proposer/verifier循环统一逻辑解读，没有当前具体新机制/非平凡边界证据；事件叙述不入Books | 不评分 |
| 2611.09502 | I：live time-series模型persistent evidence/task state与elastic stream sync，评价timeliness/accuracy/compute共同，不因time-series自动排 | 2+1+2=5 |
| 2611.09596 | I：Adam scalar epsilon在finite-p异质坐标noise下rate下界，coordinatewise epsilon达到不同benchmark指数 | 2+1+2=5，理论标准 |
| 2611.09598 | I：FSQ训练K/V projection以无per-token metadata整数code，原生fused消费者与质量/容量极点分开 | 2+1+2=5 |
| 2611.09614 | I：forward信息导引选择重算/随机sketch，approx remat可有unbiased estimator而非默认exact backward | 2+1+2=5 |
| 2611.09729 | N：100题/100MonteCarlo多层指标描述response波动和verbosity相关，重复运行原则/数据扩充未形成新的测量混杂或改判机制；不因负面variation泛收 | 不评分 |
| 2611.09758 | I：single slightly-perturbed data score直接构conditional而非noise-time score，exact conditional与有限sampler误差待核 | 2+1+2=5 |
| 2611.09759 | I：CoT合理r≥n任意epsilon严格hierarchy、padding实现，区分计算表达力与学会/真实质量 | 2+1+2=5 |
| 2611.09828 | I：训练against monitor的signal leak/evade双刃，三reward-hack环境与简单任务混合条件；不是准确monitor必抑hack | 2+1+2=5 |
| 2611.09113 | I：无对手授权漂移，成功与clean completion分报，scaffold降drift可能靠不能完成；648任务/25K轨迹 | 2+1+2=5 |
| 2611.09607 | I：sealed record后challenge、telemetry-stratified sampled interval独立replay，捕获率与真实auditwork共同成本，漏stratum可更慢 | 2+2+2=6 |
| 2611.09650 | I：GNN预测pretraining fault的weight mutation代替重新训练；受限MLP与norm-matched control不显著，只局部故障合成方案 | 1+1+2=4，关闭必要 |
| 2611.09701 | I：prompt/adapter family selection regret拆candidate restriction与history effect，少switch并非总好 | 2+1+2=5 |

## 第五批Agent与评估完整题摘分流（20项）

| ID | 实际新增/排除理由 | 预评分 |
| --- | --- | --- |
| 2611.08946 | I：heldout保solution且improver改自身harness，固定预算/paired harness edit分开解答与执行策略改进 | 2+1+2=5 |
| 2611.08613 | I：隐藏arbitrary norm区分既知规范与交互学会，自身sanction/他者观察迁移不对称 | 1+1+2=4，关闭必要 |
| 2611.08640 | I：aspect-wise off-the-shelf pairwise tournament，同aspect binary与预算匹配通用pairwise分离 | 2+1+2=5 |
| 2611.08644 | I：纠正/工具失败编译imperativeRULE，representation/activation/decisionpoint三轴对照；mocked-tool不外推 | 2+1+2=5 |
| 2611.08647 | I：受限weightedit cleanvalidator与任务家族异质性，不能用一个成功edit当通用编辑力 | 2+1+2=5 |
| 2611.08666 | I：scaffold不变debug-only/bash-only，passX@k拆runvariance与工具互补，两个bash胜混合 | 2+1+2=5 |
| 2611.08684 | I：overload后retry已超时但prefill仍耗费，cancel不足恢复；request coalescing与retrybudget不同交付边界 | 2+2+2=6 |
| 2611.08741 | I：shallowMoE内部recurrent depth/halting/depthencoding，训练后elastic计算；initialbench不授成熟部署 | 2+1+2=5 |
| 2611.08756 | I：rhetorical compact strategy+generation两层多agent演化攻击，核多agent而非标签收益 | 2+1+2=5 |
| 2611.08781 | I：actionfast gate与persistent slowgate预算分配及有界测量/变化条件；组件stress不验证整体deployment bound | 2+1+2=5 |
| 2611.08811 | I：模型自身thoughtstyle注入对比userstyle与tags，tag stripping非可靠防御 | 2+1+2=5 |
| 2611.08834 | I：合法contract使guard falsepositive、scopeclaim漏检，与regex Pareto控制使域迁移选择可改 | 2+1+2=5 |
| 2611.08846 | I：codebook规则/参考label/model三方错因审计，两codebook heldout修订与跨annotator边界 | 1+1+2=4，关闭必要 |
| 2611.08855 | I：可信来源record的跨claim领域迁移依解释机制变化，prior/relevance尚不可辨只采用局部观测 | 1+1+1=3，关闭必要 |
| 2611.08865 | I：successfulworkflow经验+online backward dependency决定trajectory何处可压缩而非文本importance | 2+1+2=5 |
| 2611.08908 | N：blue-sky三未来方向，data/generalizable/trustworthy selfplay愿景而无具体新机制或证据改变当前选择 | 不评分 |
| 2611.08921 | N：新formrestricted report任务/120实例及structure/coverage/faithfulness指标组合，未给可辨新机制/重要测量反例，task扩充非自动准入 | 不评分 |
| 2611.09154 | I：fast/slow desiredreference与samplingdistribution分离及sourcewise correction，同candidatebank隔teacherquality | 2+1+2=5 |
| 2611.09280 | I：300kernelissue七库揭shape/layout/alias/resource implicitcontract及compiler/build主因，代码单测不代executionstack验证 | 2+1+2=5 |
| 2611.09291 | I：outcomeinformedteacher只在judgeinput可解释时保标签，拒绝暴露input缺层，workflow变更旧judge反侧 | 2+1+2=5 |

### 后到具名修正（保初筛历史，不以费时缩池）

- 2611.09371：root定点发现NeurIPS2024发表线索，待核原会议相同工作/当前v1新增；原I不作为确定Nov9首次候选，未读旧全文。只恢复identity/date关系。
- 2611.08997：thesis综合多篇既有论文；仅核本次公开身份与贡献增量，不把整书摘要的novel当本窗新机制。
- 2611.09650：原拟I/4经root具体质疑后改N。71普通MLP faultmutation的GNN参数差预测与9heldout结果未给当前foundation-model/训练服务的具体机制联系，normmatched随机差异也未显著；“模型测试/可靠性”泛主题不够准入。不是因为弱结果或负结果排除，也不是已评分候选因审阅费时关闭；保留先前判断供复核。

## 第六批Agent/稀疏/音频完整题摘（20项）

| ID | 增量/排除理由 | 预评分 |
| --- | --- | --- |
| 2611.08914 | I：相同IoTalert多因/时序logic动作与outcome/费用共同评分，过干预而非漏干预主导，非只新家庭任务 | 2+1+2=5 |
| 2611.09351 | I：structuredacousticplan由waveformfeedback训练且保foreground修context/vocal，textscreen与声风险分离 | 2+1+2=5 |
| 2611.09412 | I：recurrent real-axis polebias→lattice-ladder实/共轭complex poles表示temporal modes，0.14B专核不授通用替Transformer | 2+1+2=5 |
| 2611.09414 | N：KG按class算typed centrality再给LLM的symbolic+similarity组合、单POLEcontext指标；未给改变选择的机制条件，centrality不认证deterministic事实 | 不评分 |
| 2611.09457 | I：definition-label重映射反事实audit，accuracy/definitionadherence不等，kNN/固定demo重标隔retrieval作用 | 2+1+2=5 |
| 2611.09542 | N：embedding Mahalanobis displacement定义cognitivework，未论证semanticmovement等于认知意义或新可验边界；改术语不足 | 不评分 |
| 2611.09568 | I：debate answer-equivalence+confidence disagreement生成偏好，oraclegold仅评价，same-traceSFT/异质committee反侧 | 2+1+2=5 |
| 2611.09609 | I：wronguser同时改topic的混杂，matched label/text/seenunseen/trained-without-history拆personalization增量 | 2+1+2=5 |
| 2611.09700 | I：每head QK spectrum定feature rank、response coherence合并sequence区域，读原dimKV非低rank attention替代 | 2+1+2=5 |
| 2611.09722 | I：INT2/4 affine scaleoffset折到另一operand或输出，exact arithmetic与有限precision/调度分开 | 2+1+2=5 |
| 2611.09730 | N：289U.S.成人主观delegation调查/相关性与boundedautonomy偏好，无新执行机制或足以修正当前系统选择的受控证据 | 不评分 |
| 2611.09791 | N：embedding similarity RAG+动态阈值，在特选相似CodeContests测试题上加例提高指标；未给新噪声边界/归因机制，不能由MinK区分真generalization宣传准入 | 不评分 |
| 2611.09798 | I：固定总agent预算拆小team并行bestteam，controlled mean/variance取舍区别independent与singlehugeteam | 2+1+2=5 |
| 2611.09872 | I：majority pseudolabel分不可辨populationbias与finite-rolloutvariation，promptconditional robustDPO/cache防遗忘 | 2+1+2=5 |
| 2611.09891 | I：从reasoning traces构CPUexecutableARC替每实例再推理的候选设计；方法/任务划分与正确性边界须正文核，不直接采16–291x | 2+1+2=5 |
| 2611.08504 | I：敏感governanceobject与agent可记忆/可说分责、subjectconfirmedwording与recallpermission；partiallive、P1/P2不验证safety | 1+1+2=4，关闭必要 |
| 2611.08657 | I：frozenencoder把bidirectional JEPA预测器变causalforecast，latent/semantic改善与pixel/下游弱证据分开 | 2+1+2=5 |
| 2611.08695 | I：audio编辑数据用DSP/semantic两源构造，flow增加loudness/strength/contour三CFG接口 | 2+1+2=5 |
| 2611.08755 | I：decouplegame-time/wallinference的动态VLM评价、scoreseparability与text-history压过新视觉反例 | 2+1+2=5 |
| 2611.08768 | I：每influencingprincipal权限intersection、完整mediation/provenance/fresh/actionbinding条件定理，controlinfluence未闭，有限SLED不代unbounded | 2+2+2=6 |

## 第七批多模态/Agent完整题摘（18项）

| ID | 实际增量/排除理由 | 预评分 |
| --- | --- | --- |
| 2611.09376 | I：VLA65embeddingrow lexicalrepair，matchedrandom/heldparaphrase与13更多session失败边界，不授通用robot新能力 | 2+1+2=5 |
| 2611.09684 | I：actionbin spatialprobability+SoftDTW timing而非pointwise唯一target，少demo/step的VLA两uncertainty分工 | 2+1+2=5 |
| 2611.08933 | I：design生命周期结构完成与protectedsemantic/acceptance不等，35brief/43condition但unpairedtools不授modelranking | 2+1+2=5 |
| 2611.08989 | I：JEPA targetrecovery→relativeenergy传encoder，Ising仅pretrain求lowenergy可选硬件，CIFARplanning非worldmodel保证 | 2+1+2=5 |
| 2611.09014 | I：image/conceptinjection独立变化，识别内容与自报来源分开，强视觉注入误作seen | 2+1+2=5 |
| 2611.09069 | I：RGBVAE零初始化4channel/选择性unfreeze/KL保prior后DoRA DiT，alpha无需另encoder；需核RGB反侧 | 2+1+2=5 |
| 2611.09084 | I：activeTTA querylabel未来才能消费，currentpredict先发；labelbudget/reliabilitymemory非免费即时oracle | 2+1+2=5 |
| 2611.09088 | I：无代码改动plugin reapply/allowrule改破guardorder/history，activeplugin不等policy实际evaluates | 2+1+2=5 |
| 2611.09092 | I：固定visualtokenbudget分globaloverview/localresolution并temporalgrounding/memory，预算匹配而非更多帧 | 2+1+2=5 |
| 2611.09212 | I：相同额外5generations tracevsresample，assertionimplementation slip与algorithmfault不同，firstfailtrace优全trace非总tracehelp | 2+1+2=5 |
| 2611.09218 | I：agenttriggered harness自修与kernelhotreload保context，固定4hbudget对frozen/offline/scaling | 2+1+2=5 |
| 2611.09275 | I：multichannelaudio TFpatch+intensityvector jointmask，同时frame/clip空间acoustic表示；单声道方法不是同任务 | 2+1+2=5 |
| 2611.09348 | I：referencefeedback→reflection→retainedtextSkill→heldouttrigger传播，移rule干预与Spreadsheet多瓶颈失败 | 2+1+2=5 |
| 2611.09355 | I：VLA episodic→semantic consolidation后prune被覆盖memory及双memorycomposition，需核非仅流程命名与ablation | 2+1+2=5 |
| 2611.09446 | I：parameter不变inference logitreshape规避watermarkdataaudit，confidence权衡不得由输出watermark缺失推未用数据 | 2+1+2=5 |
| 2611.09511 | I：STscenegraph evidencepath导groundedCoT，定位vscomposition双测避免answer-only掩盲区 | 2+1+2=5 |
| 2611.09658 | I：relationDP按semanticdistance与removal定义，index前docsanitize而非只outputnoise，privacy/utility条件须核 | 2+1+2=5 |
| 2611.09802 | I：同code/task下stale/corrected/removed三对照，success隐藏特定stalecommandtool费且agent不修源instruction | 2+1+2=5 |

## 第八批RAG检索/协作相关标题完整题摘（19项）

IR/MA只为LLM检索与agent机制查漏，不把通用推荐/车队MARL当本日全部队列；以下含标题含糊而补读后确认范围外的代表项。

| ID | 具体增量/排除理由 | 预评分 |
| --- | --- | --- |
| 2611.08519 | N：RedMall电商generativerec的SIDencoder/MoE/GRPO+LambdaRank组合及业务指标，未形成主线LLM机制新边界；通用推荐非每日IR目标 | 不评分 |
| 2611.08566 | I：LLMrerank sparsehistory变差且加compute更差，segmentgated cascade成本/质量非uniformfrontier替代 | 2+1+2=5 |
| 2611.08804 | N：Shopify semanticID统一search/rec、RL/专家蒸馏/MTP+ranker组合与线上指标，摘要无使既有LLM/RAG设计改判的独立机制条件 | 不评分 |
| 2611.09006 | N：PHiT推荐thoughtsupervision从itemhistory抽semantic目标、一次prefill，研究仅nextitem推荐的任务组合/模块局部收益，未建立当前LLM推理主线直接采用命题 | 不评分 |
| 2611.09040 | I：native multivectorIVF/Chamfer-Lloyd center转flattened单向量聚类、beamtree不同于singleproxy/filterrerank | 2+1+2=5 |
| 2611.09294 | N：unnormalizedtwo-tower推荐itemnorm/popularityaudit与IDrow干预，日志仅rec、jointtraffic未验证；不由embedding泛主题引通用推荐 | 不评分 |
| 2611.09680 | I：Splade现代backbone logit分布训练稳定、perpositionfanoutcap与BPE冗余vocabmerge，直接RAGretriever构造 | 2+1+2=5 |
| 2611.09728 | N：sparsefeedback推荐残差experts/router校准，核心为KuaiSAR特定adaptation空间，未给当前foundationmodel训练或LLMserving直接机制 | 不评分 |
| 2611.09274 | I：multihopfact唯一document定位控制missingevidence；popularentity与bridgingrole/竞争entity隔parametriccompensation | 2+1+2=5 |
| 2611.09472 | I：experience训练准入与externalmemoryrelease分离，保留withoutretrieval vsbaseretreival reservedprobes后releasegate | 2+1+2=5 |
| 2611.08615 | I：RL学何时独自工作/分享/读消息、无固定roleorganization，同预算team增大迁移 | 2+1+2=5 |
| 2611.08723 | I：独立受限editdimension实验→兼容synthesis/role-specifictrajectoryrubric，joint质量/cost/latency归因 | 2+1+2=5 |
| 2611.08932 | I：LLMharness promptserialization/parser/retry补specification，因漏explicitobserverinstruction与换model的case不作clean模型因果 | 1+1+2=4，关闭必要 |
| 2611.08950 | I：multiagent exchange可选multimodalROI而非固定text/graph，router从baseline需求/新增信息选组合控制overfusion | 2+1+2=5 |
| 2611.09054 | N：reversibleMAS研究agenda把控制目标换effect与三未来problem，未给可核新执行机制/定理/证据，不能以control术语准入 | 不评分 |
| 2611.09318 | N：EMspectrum应用RSI版本树/诊断/候选/验证/继承的既有loop，特定调度case收益无新增通用Agent机制边界 | 不评分 |
| 2611.09349 | N：longmeetingQFS planner+retriever+summarizer及teacherreasoningdistill组合，未给模块收益成立条件或失效解释 | 不评分 |
| 2611.09445 | I：liveagentarena官方continuationbonus描述与代码antiabuse四gate不同，bundledincentive变化非isolated因果，保局部审计 | 1+1+1=3，关闭必要 |
| 2611.09644 | N：SALT decoupledvehicleMARL/optimaltransport assignment是传统车队控制，未直接贡献LLM/模型系统主线或主线外基本突破 | 不评分 |

## 第九批多模态生成/表示相关题摘（23项）

CV标题有界选择基础生成、表示与具身模型；医学/工业segmentation、传统检测和一般几何控制等明确范围外标题未扩成队列。

| ID | 具体新增/排除理由 | 预评分 |
| --- | --- | --- |
| 2611.08577 | I：MR0离散action→continuousflow→posttrain，Rollback人改替换片段正负监督CFGDAgger及chunkasyncmerge | 2+2+2=6 |
| 2611.09041 | I：DobotTrack targetgrounding导历史identity压缩，五auxsupervision比较；仅tracking提升不授通用VLA能力；评分校准：已知grounding辅助+target-conditioned历史筛选的特定tracking实现，尚不构成重要替代设计，Design=1 | 1+1+2=4，关闭必要 |
| 2611.09794 | I：commandconditionedview选择hiddenpostconditions/sharedscriptedskills，scenecompleteness不等action所需证据 | 2+1+2=5 |
| 2611.08610 | I：PBSA exacttopset+tailimportanceweighted sharedsample，highentropy topP不足，匹配density/wall对照 | 2+1+2=5 |
| 2611.08802 | I：同noisyimage多patchsize独立stream+压缩crossscalejointattention，scalecount vsdepth参数预算控制 | 2+1+2=5 |
| 2611.08861 | I：image/scenegraphconfidence融合与observabilitymask投影物理prior冲突梯度，未观察自由度吸收prior | 2+1+2=5 |
| 2611.08904 | I：objectdynamicsneuralPDE→latentcontrol→visualdiffusion，decodability保identity/position，analyticprior控制 | 2+1+2=5 |
| 2611.09017 | I：appearance/structure/behavior分层，plausiblegeneration不同reference重建，localmechanism成功非完整活动 | 2+1+2=5 |
| 2611.09055 | I：几何/deform/appearance/binarypart共latent，partcondition交替local/global与dynamicallocation支持稀疏part监督；评分校准：把binarypart加入现assetlatent及对应adapter/completion属于局部表示实现，未据摘要建立重要跨任务替代机制，Design=1 | 1+1+2=4，关闭必要 |
| 2611.09074 | I：LivePortrait implicitmotion用teacher蒸馏audio并emotiongate扩stylizedcharacter，局部modality适配 | 1+1+2=4，关闭必要 |
| 2611.09096 | I：ARvideo读取历史chunk整个denoisingtrajectory而非只clean末态，两训练regime初始化→studentrolloutteacher | 2+1+2=5 |
| 2611.09129 | I：canonicalhandfield合glove/contact/robotdeformation且sourcevalidmask，privilegedwristEMAteacher→ego-only部署 | 2+1+2=5 |
| 2611.09191 | N：AVsegmentation contrastiveaudioalignment+momentumprototype/fusion模块组合，摘要仅benchmark提升/robust宣传无新成立条件 | 不评分 |
| 2611.09304 | I：canonicalpositive/negatedpair分target/form与inversion/undersuppression，不把负词失败均解释概念反转 | 2+1+2=5 |
| 2611.09387 | I：directonesteplatentbridge保pastedidentity并显式albedo/shading/residual分解重合，物理paireddata核对；评分校准：特定composition的一步bridge+decomposition为局部方案，不借成熟flow/物理分解原则给重要机制2分 | 1+1+2=4，关闭必要 |
| 2611.09655 | I：CLIPbase-specialization与novelgeneralization各prompt、featureLMCcorridor与classpermutationinvariance条件 | 2+1+2=5 |
| 2611.09661 | I：persistent3Dobjectasset用累积identity/geometry/appearance关联而非帧间patch，observation/worldstate分开 | 2+1+2=5 |
| 2611.09692 | I：wholebodySO3productmanifoldflow与parttoken/hands分辨率，Euclidean同budget反侧 | 2+1+2=5 |
| 2611.09795 | I：DMDARvideo高noise QKstable/Videntity，sourceV一次缓存streaminject免inversion，非任意densevideo等价 | 2+1+2=5 |
| 2611.09816 | I：metricBEVscene记录+queryreferenceframe，几何可算分支/visualevidence分支独立，需RGBD/camera条件 | 2+1+2=5 |
| 2611.09894 | I：code3Ddraft结构/motion控制与execution/video双reward退火，执行通过不等生成视觉/物理正确 | 2+1+2=5 |
| 2611.08996 | I：phrase→groundedcrop nativegenloss与fullimagecaptiondetailranking独立更新再merge，scope匹配而非笼统双任务FT | 2+1+2=5 |
| 2611.09769 | I：animatedweb静态keyframe与temporalcomponentfidelity分报，renderfeedback/连续motionvs离散变化盲区 | 2+1+2=5 |

## 第十批VLA/机器人相关题摘（17项）

RO仅跟VLA、动作生成/物理执行与worldmodel链。传统控制即使采用RSSM/flow/MPC不自动进入；标题可能是模型机制的才补读完整摘要。

| ID | 实际增量/排除理由 | 预评分 |
| --- | --- | --- |
| 2611.08654 | I：flow action draw-project-renoise按projectiondistance回加noise，rejectionplausibility/projectionefficiency取舍 | 2+1+2=5 |
| 2611.08698 | I：referencevideo条件progress estimator替视觉近似检索，executionstage对应demochunks供ICLaction | 2+1+2=5 |
| 2611.08827 | I：上步actionchunk在visionencoder前给固定相机EEtrajectory/wristmotion补偿不同剪patch，非已encode后裁 | 2+1+2=5 |
| 2611.08895 | I：OpenVLA否定prohibition无效、earlyinstruction vs每decodedactiontokengoalpatch层域不同，不把读出monitor当强制器 | 2+1+2=5 |
| 2611.08898 | N：AUV sparsemarkertracking的RSSMbelief+diffusionprior+MPC候选选择，单领域模块组合与任务改进未给基础模型/通用系统新成立条件 | 不评分 |
| 2611.08917 | I：per-skillLoRA geometry/randomrotation控制、frozenprimitivebank与perchunkrouter，保其他shared权重仍训练 | 2+1+2=5 |
| 2611.08920 | I：humancontactpseudo-label两mode/count/localize给robotmotion，受限frozenfeature迁移的局部标注工具 | 1+1+2=4，关闭必要 |
| 2611.08939 | N：特定Revo3hand multimodaltactilesimulator/4096env与simtrainedpolicies，未给本项目基础模型可核机制增量，simtoreal明确future | 不评分 |
| 2611.09124 | I：correctioncode经encoder/adapter训练吸收与frozenruntimefreshcode不同权限，WLAhistory/worldmodel及longfailure反馈 | 2+2+2=6 |
| 2611.09130 | I：同grasp插approach障碍planner重标反事实，natural高AUROC但CFchance，clearance读出限定placement迁移 | 2+1+2=5 |
| 2611.09266 | N：tasktemplate参考合成→privilegedteacher→visualdistill/RL同mimicreward既有流程组合，五humanoidtask成功未给组件成立条件或重要认知反证 | 不评分 |
| 2611.09270 | N：EGT车/控制器对地形的闭环trajectorydistribution/FM改margin，传统车辆可行性预测且无foundation/VLA/模型系统特定机制联系 | 不评分 |
| 2611.09293 | I：visuotactileWAM与diffusion端到端表示，crossmodalmultitask防naivefeaturecollapse而非frozenreconencoder | 2+1+2=5 |
| 2611.09340 | I：relativeaction累积trajectory的obstaclegradient回传所有增量，horizoncoupled对比absolutepointwise与SDFablation | 2+1+2=5 |
| 2611.09672 | I：chunkfreeactionhead以currentaction为ODE初态演进而非每chunk独立，matchedchunkbaseline比较控制连续性 | 2+1+2=5 |
| 2611.09888 | N：genericdrivingpolicy场景actororchestration的模拟测试，新场景实现/策略失败分责未给当前foundationmodel/VLA研究直接贡献 | 不评分 |
| 2611.06817 | 日期/事件待核：旧ID在RO新cross不自动当Nov9首次；OpenHumanWAM human/robot50Kh trainingrecipe贡献清楚，先定点去重既有事件 | 不评分，暂不列确定候选 |

## 具名日期/事件校准收口

- `2611.09371v1`：当前abs的NeurIPS2024 journal-ref/comments为真实早稿线索；定点恢复[NeurIPS2024原会议同题同作者完整摘要/正文入口](https://proceedings.neurips.cc/paper_files/paper/2024/hash/c556da88a2665e6266453d8c9b8a552d-Abstract-Conference.html)，同一DrilDICE核心贡献已公开，当前v1未给新增机制/重要修订声明。移出本窗首次公开候选，不评分/不重审2024全文；Nov9仅新arXiv收录，不证明全球first-public。
- `2611.08997v1`：[正文§1 List of Publications](https://arxiv.org/html/2611.08997v1#S1.SS1)明确主要基于Reparameterization invariance / Sketched Lanczos两篇NeurIPS2024与Bayes without Underfitting AISTATS2025。当前摘要所述null-space posterior、alternating projections和Lanczos summary是这些既有工作的编纂，未识别本窗新增机制；本次以编纂非新贡献N，不评分，不遍历整本博士论文或给旧研究搬日期。精确v1/当前abs已存。
- `2611.06817`：当前abs仅v1 Nov4、v2 Nov5提交，Nov9 RO为cross，不是Nov9修订；精确ID定点匹配11-06 Daily原Nov5公开家族（旧题Open-HumanScale，现Open-HumanWAM），未见具名新机制修订/安全说明。按已审同事件去重，不重新列候选、不比较旧全文。身份/元数据原件`abs-current-2611.06817.html`。

## Replacement具名变化导航（422唯一旧ID，只作标题/当前comments补检）

当前官方12类replacement跨类归并422旧ID；仅主题导航及当前可见comments识别变化，未把422构成全文队列，不按版本号追旧版。

- 撤回原件信号：2605.25120 radiology（范围外且撤回）、2610.33798 caption consensus（贡献重叠/无leakage增量小并有无支持表结论）、2605.24297 patent embedding（admin质量撤回）、2602.04144 OMG-Agent（核心方法/范围已变撤回）、2605.27911 SuiChat（annotation模型重叠+split泄漏撤回）、2505.24030 time-series-VLM（待大改撤回）、2607.19395 trajectory-prefix（Pass@8不完整taskset撤回）、2611.06760 vision scientific agent（结果待核撤回）、2505.15417 multimodalentropy（admin撤回）、2611.02780 LPAVR（初稿撤回）、2506.09661 cytology（范围外且bug/指标撤回）。均不评分/不列候选/不入Books；11ID既有2026日报精确查找已完成，仅LPAVR/OMG采用链已按R22/R24窄清理并FINAL通过；不由撤回标签追全文。
- 明确非重要：2610.25596结果unchanged仅discussion/figure；2605.06898/2606.28733 camera-ready relatedwork/reference/minorcorrection；2611.07234仅文字/可运行包兼容，2611.08335新题/§3.2修改本身不证明重要，2608.15058泛称revision/authorlist不证明重要。不以新版本重新评分，不比较旧全文。
- 必要窄审队列：2606.06840当前revision明确新增跨学生/语言迁移与人工evidence reads；2610.32955 majorityclass修正57%及新增eleventhsystem；2607.17513撤回最大corpus/countmultiplier；2608.28572 vectorcounts/footprint纠正；2606.30317撤回不可追溯toolcount分析；2609.22183 supersedev1并具名positivecontrol揭示paraphraseaudit漏检。六项当前精确版本/受影响命题已root R25/R26必要核并由作者纳EVIDENCE/正式表，不重算已存在家族分数。

## 尚可执行

1. 机构普通当前暴露范围及replacement具名变化导航已闭；Hunyuan既有CUA Stop不得重试/换API绕行，与GooglePubs/Meta日级缺口单独隔离。
2. 本批必要证据和Books具体差异；其余已导航主题完整题摘判断；replacement只检查具名变化/安全或纠错信号，不因版本号深读全旧paper。
3. 成稿、独立复核与本日限定校验。普通工作未做不称外部终态。
