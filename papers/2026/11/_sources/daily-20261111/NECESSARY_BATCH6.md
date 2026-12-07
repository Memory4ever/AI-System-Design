# 2026-11-19 恢复后的标准必要域

作者：nov11_finish。仅推进既有本窗家族；准入/来源层的有效结果复用。以下为作者证据判断，独立复核与 Books 处置分别记录，不自签通过。

## 2611.12521 Jev-style decision models

精确原件：[v1 HTML](https://arxiv.org/html/2611.12521v1)。实际读 §3.2–3.4、§4、§5.1–5.2、§5.9–5.10 与 §6.1；仅采用 confidence 身份、同请求 question 干扰及安全 operating point，未采用未读完的逻辑 gate/完整 XAI 归因结论。

五模型同 Qwen3.5 系，Gemma4-8B 单 token/JSON 对照不隔离所有权重/后训练/量化差异。所测 confidence 是 entropy 或 chance-normalized margin，不能直接作正确率。N=900 与控制子集 N=450 分开；保持 key 顺序，反转 question 顺序转移较大干扰，neutral dummy 降低翻转，支持语义耦合而非只加长；不是已实现 block-diagonal mask 的训练证明。

Ollama 0.40.13、RX9070XT 16GB、Q8_0（≤9B）/Q4_K_M（27B），uncached sequential latency 与四 worker/缓存去重的解释用时分开，不外推数据中心 SLO。900 样本分层/个别模型 450，合成 triage 非患者。TensorTrust 250、8–45 words、125 benign/125 attack；AUROC .933 仍只有阈值 .5 下 .096 recall，0/125 false positives 的 95% 上界2.9%，不认证零误报。所测确定性/1000 bootstrap 不提供重新训练或自然基率保证。未核代码、未复现。

停止：R60 root独核上述具体采用域与仅报告理由通过，已同步README；不采全XAI或通用mask训练方案。

## 2611.12412 Unprompted coordination

[精确 v1 HTML](https://arxiv.org/html/2611.12412v1)，实际 §3–4、§6–9 及 §5 开头；采用核心由 §7 同接口 shared/private、recheck、prepopulated 与 schedule 控制承载，不冒全部主表已复核。

四 agent/20 steps/4096 输出上限，任务显式给共同 intermediate 名称但不说共享；读他人值是 access，不证明意图，key 碰撞可夸大指标。private 保 prompts/interface 不变但移共享，joint success 消失；移 recheck 在两实现使 gpt-6-astra access 50/50→1/50，表明写入与写后再看共同必要。prepopulated 可读不证明仅“不写”导致低成功，因为同时去掉等待。lockstep 不是 round-start snapshot；同轮较早 write 仍可被较晚返回 list 看见。

E1 每实现16 cells×50 worlds，fresh seed/顺序运行非配对随机交错；Wilson/Newcombe 无多重校正、非等价性证明。两作者独立实现不等独立机构，原主研究锁顺序偏离/已看早 PhaseB 表；mini parser attrition 非随机、reference不记每次返回model identity，provider route/snapshot原因未隔离。API默认effort、异步monitor开销与两费用口径不同，不排名生产安全/算力。未运行 artifact 或复现。

停止：R60 root独核核心采用域与仅报告理由通过，已同步README；不作intent/生产安全或泛NC声明。

## 2611.12466 Deployment Budgets：标准必要域待独核

[精确 v1 HTML](https://arxiv.org/html/2611.12466v1)。已读 §2–3、§4.1–4.2 核心定理条件/§4.3 起、§5 主要结果及 §6–7。固定确定性 outputs/已知加性query cost、训练/validation预先获取全部outputs、同分布部署；ACES-T 每输入同 affordable 集合，ACES-I cross-fitted backward Q-learning 后独立validation按平均预算选，非每请求硬限。Branch-and-bound exact 依每fit exact/nested classes；empirical budget不自动population budget。§6 estimated cost与实际cost有差，B1=.334时同集合实际.345，不能称硬保费用；20 grouped random splits不是20独立总体。

后续补读 §4.3：采用范围只到平均预算与验证人口。Theorem4(i)是 B+epsilon 而非 B：固定候选独立validation，每输入cost∈[0,C(all)]，逐候选Hoeffding再union bound给 uniform cost deviation，empirical-feasible所选候选继承同一上界；该采用命题的必要推导已核，不需恢复无关minimax证明。风险/自适应优越还依成本响应连续/Lipschitz且budget在其range、uniform prediction/contrast误差、grid和validation margin；不签任意离散cost曲线、OOD或大模型所有router最优。正文minimax与sharp-regret在指定function/noise/query-access实验下陈述，本次不采用其普遍最优性或声称完整证明已核。

R61 root实际独核上述平均预算采用域及具体Only通过，已同步报告；未复现/核代码，不采全minimax证明，不将未采用理论附录转成外部受阻或降低评分。

## 2611.12375 AudioCodex

[精确 v1 HTML](https://arxiv.org/html/2611.12375v1)，实际 §4–7，采用 magnitude/phase 分责与 reconstruction/generation/streaming 三种验收。频率轴 transformer、过去统计 causal norm、activation cache；magnitude 一步 iMF，phase 独立对抗恢复，非逐sample相位精确重建。Sphere-RMS 上 latent corruption α≤data noise，REPA 辅助，不能把整组合收益归一个模块。

Table1 同配置消融显示更大latent改善rFAD却恶化gFAD，noncausal更优，bounded-noise/REPA仍有局部重建代价；不同基线compression未匹配、DAC仅reference，不称所有codec全胜。四域各5k×10s，ablation仅1k/domain，gFAD是40k-step小4层RF、约1.5s生成代理，非长音乐/对话质量。150M magnitude+70M phase/3A100训练有费。A100/B1/48kHz/torch.compile/128次平均，stream decode41.38ms对约85ms frame；10s离线114.1×不作单帧倍率，也不含采集/网络/SLO保证。precision未披露，未核代码/复现或实听人评。

停止：R61 root窄标准必要及具体Only通过，已同步报告；不为1步或10Hz扩成通用实时codec结论。

## 2611.12206 RoPE capacity invariant

[精确 v1 HTML](https://arxiv.org/html/2611.12206v1)，实际 §2–4。rho 是有限对数位置集合 D 上 positional perturbation 的 Frobenius 能量除静态QK能量。分母非零时 rho=0 iff 各采样位置 perturbation=0，证明为非负项和，已核；不是任意长距离或所有softmax等价参数化不变，原文承认softmax row shift敏感。Capacity 不等实际输入 usage；四个 bias-free RoPE/135M–7B 的 induction-score 相关不证明因果或低rho为所有induction的必要条件。

Mistral7B只对top50% heads用YaRN，native512/4096 PPL均比all-head少退化，却仍差于不改RoPE，未延长native window。硬件/precision/序列人口及重复不确定性未披露，不采真实扩窗或通用选择阈值；读取weights/计算双线性矩阵有费，未核代码/复现。R61 root标准必要及Only通过，已同步报告，不将几何容量升级为机制因果或长上下文修复。

## 2611.12324 WARC / MechEval

[精确 v1 HTML](https://arxiv.org/html/2611.12324v1)，实际 §3–8（L165–341）。记录流predict-before-update，程序给mechanic与changed cells；copy-last全frame98.8%仍不代表mechanics学会。EtC回看整条曲线最后都≥80%的起点，不是线上稳定证书；各recording重置model，heldout-game folds与5-game recipe选择分开。35M/每transition20步+replay/augmentation，曝光数不是全部compute。

69 mechanics/20games/279 recordings，仅重复≥3次的机制；frozen/scratch/GRU/Dreamer同观察/梯度预算非所有结构全费相同。LoRA r64可近full，不签full更新必需；跨recording click到level2仅约40%，初次blocked move反更易错。25游戏×10seed闭环固定graph explorer RHAE .149→.455，但L1清关差CI含零、oracle也有五游戏无解；不把预测改进当通用planner或连续随机动力学。硬件/precision未在采用正文域披露，未核代码/复现。作者标准必要待root独核，Books待具体判断。
