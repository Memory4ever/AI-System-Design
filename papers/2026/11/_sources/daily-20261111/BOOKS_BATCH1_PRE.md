# 首批已审材料的 Books 比较与写前提案

本日作者已完整重读 AGENTS 所要求的 ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE 与 State 顶部相关路由；只比较以下必要原件已完成的具体命题，不为每篇强制制造修改。当前尚未写 Books，拟写前交 root ownership/PRE。

## 1. PENSA：具体已有覆盖，不改

Owner：INFER-TENSORRT-LLM，Ch49。实际正文当前行170–194的 fixed-base ternary ROM 分支、instruction-coordinated FPGA 分支以及“三值linear与多bit attention共享原语”已承载：weight表示必须连 packed delivery、reduction、buffer/pipeline 与尚未低bit的算子共同计算；稀疏或payload位宽不自动成为全模型吞吐/质量保证。PENSA本日新具体实现是双TGEMM按行合作和两独立slot交错，未改变此长期判断；不把其同Xeon局部测量写成通用FPGA优势。不强写新段，仅报告保确切硬件/质量反侧。

## 2. Carbon：具体已有覆盖，不改

Owner：PLATFORM-SECURITY，Ch72。实际正文§“Safety Evaluation的单位是Run，不只是Prompt”（当前1424–1482）明确保存attempt/turn/retry预算、attacker/judge/target身份及per-turn/finaloutcome，并说完整campaign变化不单独归因某机制、任一suite不能独自持releaseverdict。本次publicavailability、新报告里的QSR/OSR/rollout差额与访问版本事实在此原理内；新的局部数字和未公开算法不改变长期正文，不复制成一段Carbon摘要。采用边界为该具体run/population分责，非“Carbon所有安全结果已覆盖”。

## 3. 12127：数值闭环的实际差额，拟Ch49窄整合

Owner：INFER-TENSORRT-LLM，Ch49。现有1555段已解释递归state写回频率、decodebuffer与真实residentbytes；Ch22约715段另拥有算术改变递推表达能力，不能重复推导。尚缺同一16bit宽度下舍入策略如何影响autoregressive闭环长度/cap及验收。只在Ch49现有state-writeback段后接下列两段（不改旧段）；相邻静态校准段保留。

拟正文：

减少写回次数并没有消除另一项选择：同一位宽采用怎样的舍入。Recurrent state 会被下一 token 的决策再次消费，所以单步误差或 teacher-forced KL 较小，不保证自由生成的长度、停止与正确率不变。[受限 hybrid reasoning 对照](https://arxiv.org/html/2611.12127v1)在固定权重和 activation 下比较 state 的 FP32、bf16 round-to-nearest 与同宽 stochastic rounding，发现部分模型的长输出、cap 命中与重复循环可随舍入策略改变；因此不能把问题只归于“位宽不够”，也不能只在已完成样本上报告质量。

部署身份应保存 state dtype、舍入/RNG 实现及 Prefill、Decode 各自的路径，并同时回归固定预算下的正确率、输出长度、cap 与循环。随机舍入只给局部更新另一种误差结构，不保证非线性闭环普遍无偏或全部模型恢复；普通 RNG 也会增加热路径成本，所测 hash 同速结果只限具名 Qwen 配置。更长预算是重新生成而非原轨迹续算，剩余不完成也不证明无限循环。数值、质量或净成本失配时，保留 FP32 state、原已验舍入或较保守预算，不由同宽或局部 KL 签发无损长生成。<!-- source-family:SF-2026-ARXIV-2611-12127 -->

## 4. 12634：二阶screen与质量裁决分责，拟Ch49窄整合

Owner：INFER-TENSORRT-LLM，Ch49。现有2122–2155“二阶敏感度把OutputGradient带进量化Artifact”解释曲率bitmap、样本方差与独立质量验收；尚未具体说明把二阶项作绝对KLscreen时，tensor内对齐/heavytail与反向统计舍入可以分别失效。拟在本节开头“简单channelwise仍更合适”段后、逐层临时施加低位扰动分支前接两段。

拟正文：

曲率也可用于先筛选格式，而不只优化重构：以权重扰动的二阶项预测相对参考模型的 KL，能省去逐个配置的完整生成评测，但“相对排序可用”与“绝对误差可信”是两项资格。[受限二阶量化测量](https://arxiv.org/html/2611.12634v1)发现 tensor 内的扰动对齐、heavy-tail 与反向统计的低精度算术会分别污染预测；只提高部分反向路径精度可以排除一类数值误差，不会恢复被对角近似丢掉的相关性，也不证明 MoE 响应总是二次的。

因此 screen 要绑定参考分布、梯度与累加精度、tensor/block 粒度、候选格式及实际 engine 的融合单位，再用未参与选择的测量检查误差与任务质量。由既有配置构造的 trimmed prediction band 不是统计置信区间，新模型落入 band 也不是普遍保证；吞吐拟合更不能替代真实 kernel 与服务验收。统计采集、筛选、格式分配和独立生成都计入准备成本；代理或算术条件不合时，保留直接候选评测、成熟统一格式或较高精度，而不让廉价 screen 直接批准部署。<!-- source-family:SF-2026-ARXIV-2611-12634 -->

## 5. 12362：GPU释放与通信完成新接口，拟Ch52窄整合

Owner：INFER-DYNAMO，Ch52。现有174–181段解释 weightprefetch/EP readiness 与整体关键路径，但未区分 dispatchsend 占用SM的暴露前缀与释放后网络推进。拟在“NIXL解决哪一层”末、跨Rank独立推进标题前接两段；不接管Ch36 collective语义，也不宣NIXL具体实现NCCL-EP机制。

拟正文：

对采用 dual-batch overlap 的 Expert Parallel，通信是否可隐藏还取决于 GPU 何时被释放，而不只是 send 到 receive 的总耗时。默认由 GPU 推进 dispatch 时，send 持有 GPU 的前缀会阻挡另一 microbatch 的独立计算；另一条分支让 GPU 只提交描述符、或把后续 send progress 交给 host，再由 NIC/host 推进传输。它把一部分 GPU 暴露时间换成可与计算重叠的在途区间，**早返回不等于网络完成，更不等于下游所需 token 已 ready**。

[受限 NCCL-EP 对照](https://arxiv.org/pdf/2611.12362v1)以 send/receive 间插入 GPU delay 检查可覆盖窗口，支持该释放点与 progress 分责；vLLM 端到端对照更换了完整 backend，低并发还混有 split/unsplit 和 eager 条件，不能把全部差额归给 transport。比较应固定 DBO、形状/负载、backend integration 与同步边界，计入描述符、CPU progression、PCIe/NIC 和覆盖计算的竞争；原研究尚未给出 CPU 饱和或任意 fabric 的保证。窗口不足、资源竞争或完成语义不合时，保留已验的 GPU-driven 路径、较简单同步或关闭 overlap，不由较短 send kernel 签发 TPOT/SLO。<!-- source-family:SF-2026-ARXIV-2611-12362 -->

## 6. AlphaProofCode：获准命题的传递语义新差额，拟Ch81窄整合

Owner：AGENT-WORKFLOW，Ch81。现有529–555段已说可执行spec可能错误、evaluator/version与artifact绑定，不能称全无覆盖；尚缺不可信proofworkers可改变theorem依赖定义/axioms时，exactcheck需固定传递语义而不是只看命题表面，以及受控amendment例外。拟在production最小项列表后、reportmetric sourcequery示例前接两段；Ch72保安全authority而不重复此证明workflow实现。

拟正文：

形式证明把一条边界收得更紧：不可信 Agent 可以自由写 proof，却不能自由改变“正在证明什么”。如果 theorem 的表面声明未变，依赖定义或允许公理已被改写，proof checker 仍可能检查通过，却不再证明原先获准的语义。[一条机器码验证工作流](https://deepmind.google/documents/36/Formal_Verification_of_Signal_4.pdf)另保 held-out specification，由 comparator 检查命题及其传递定义、允许 axioms，再让 Lean kernel 检查 proof；生成者与验收者因而不共用可随意改写的目标副本。

这不要求规格永不变化：必要 amendment 可以由既定 policy 或人批准，但应保留反例/必要性、变更差额与非弱化依据，再更新获准 baseline。规格是否忠于人类意图、机器语义、外部调用 contracts 和密码学假设仍属于可信前提，核查通过不签整个产品零 bug。规格工程、依赖比较、证明搜索与独立审查都付费；假设、抽取或修订权限无法闭合时，保留较窄的已验命题、人工规格复核或停止验收，不把大量 machine-checked proof 当成未编码需求的证明。<!-- source-family:SF-2026-GOOGLE-ALPHAPROOF-CODE -->

