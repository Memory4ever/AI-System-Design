# Jun27：readerB 六项既成证据的实际 owner 比较

root，非Report作者，2026-11-06。经writer明确分配26442/26488/26525/26535/26538/26574；实际完整消费[SOURCE_READERB 的 B48–54](SOURCE_READERB_20261106.md)的首次必要、支持与反证，不重复Methods、日期或初筛。原6/6/6/5/6/5与旧日期保留。本记录不是新增候选分母或第三Source审计。

## 五项具体已有覆盖

- **26442 Axle → PLATFORM-EVALUATION-SYSTEM，Ch66。** 当前352–362行NL2VC/Verus-SpecGym/CNL完整段已经分清原intent、statement/spec、内部solver/编译、外部kernel实际重核；内部unchecked escape不继承外部checked保证，kernel只保护提交的形式命题。Axle的stateless隔离/warm imports是工程实现，信任既有environment而不逐decl replay的verify作用域不能变成同安全工作量。`Environment.addDeclCore`的具名反例、比较timeout/人口和非服务SLO留本Report，不因工具名新就追加另一owner；NC不声称当前书实现Axle或已经防御该API。
- **26488 recursive reasoner compression → INFER-TENSORRT-LLM，Ch49。** 实际完整读当前1510–1516与1567–1576行递归state写回/累积误差、真实resident state+metadata+buffer，浅轮校准不能替目标深度，以及1865–1882逐例/完整任务与内部proxy分层。最终carry cosine不是全轨迹/全题语义，本篇小权重预算与作者实测峰存、dynamic/PTQ与静态NPU路径不能拼成一套MCU产物；这些均由现有接受准则具体承载。局部精度和真机数值留Report，不增同名递归量化章。
- **26525 LCS-Bench → PLATFORM-EVALUATION-SYSTEM，Ch66。** 实际352–362行原自然语义与编译、规范四类反例和独立kernel，已要求分开原意/side conditions、formal statement、proof与实际kernel结果。教材定义被Lean接受仍可漏eigenvariable、AF剥proof与TP完整依赖必须分开，正是这些层级的有限验证。资产/五轨成绩、人工重写和工具预算不成为自主全教材证明；无新长期命题需改书。
- **26535 CRISP → PLATFORM-EVALUATION-SYSTEM，Ch66。** 实际完整读300–322行：Act2Answer的任务结果/可读probe/动作消费、24335几何cue干预与单图尺度歧义、ReconSpatial的相对/米制/coverage、原图/自建图/参考图同consumer。当前已要求结构可读、自洽、真实几何与oracle额外支持分别验证。CRISP的directQA/PredSG/DerivedQA一致可共同错，GT-SG提分不识别唯一视觉瓶颈；有限新资产及模型排名留Report，不再加通用spatial段。
- **26538 CascadeFormer → MODEL-TRANSFORMER-LAYER，Ch17。** 实际完整读68–76行active宽度/算子接口与多shape成本，500–519行梯度健康、相似、替换/删层可用性三分及逐checkpoint/干预/任务的完整回归。GFA聚合signal count不认证有效rank或因果信息，CFP单层排序不保证多删可加；固定attention/FFN taper是容量分配实现，原residual宽度未缩。局部A100计时/近预算与反退不改变这套判断，不授普遍晚层无用/均衡范数必好。无需改书。

## 26574：具体原目标梯度缺口，交 writer

实际完整读Ch32当前55–72行score-function、动作边缘化、WPO与guided-policy normalizer：现有正文已说明baseline/零均值和估计范围，但没有解释“head优势之和等于原优势，不代表head score分别乘分拆优势后仍等于原policy gradient”。这里是实际数学边界，不是为toy环境算法矩阵强造机器人章节。

建议唯一 **TRAIN-PPO / Ch32** 在score-function/advantage分工相邻处补一段：联合分布即使因子化为多个heads，原目标梯度仍按共同任务优势作用各head；改成不同head权重后，须重新声明估计对象。权重逐state为正或和为一、各head优势可相加，并不足以让参数空间的跨state聚合方向保持无偏或必然上升。保readerB A.10/A.11具体反例和受限自定义weighted estimand，与实测局部结果分开；不由此宣布所有factorization无效，也不授一份符号/zero guard尚未闭合的可运行recipe。

root另以直接算术核对B反例：原head1梯度`0.5*(0.25−0.5)=−0.125`，state-only权重0.9/0.1后`0.5*(0.9*0.25−0.1*0.5)=0.0875`，内积`−0.0109375`；正权重仍可翻转同一跨state共享参数方向。该核回不是作者实验或训练复现。若writer确认写入，只深入这一原objective保证与实际梯度的差额；原5分不改，算法矩阵/硬件估计留Report，PPO clip也不自动修复该等式缺口。

writer指出全actor向量与单head块不可混用后，root仅定点实际打开精确v1 `A1.SS6`/`A1.SS7`。A.5–A.8确只规定factored policy、各head优势零均值、精确V、非退化/stop-gradient；**A.11打印的就是每个head参数块的内积保证**。上述数值只验证head1块（该head跨state共用logit），足以反驳该具名per-head上升保证和A.10全PG无偏，但不是未加资格的完整actor原坐标内积反例。无需扩全论文或新造训练实验；正文应保这一参数块范围。

## 待实际采用

以上五NC交writer融入Report，26574只是真实窄差额提案，不预记整合。writer实际保存后root一次核Report采用及必要Book新段/两侧/注；不重B首次必要，也不授全日DAY/FINAL。

## 后到四项 actual owner（B 明确未开始后移交 root）

root完整消费B67、B71–73既成标准必要，不重Methods或日期；27313/27326/27344/27353仍原6/6/5/5。

- **27313 ViQ：已有覆盖，MULTIMODAL-REPRESENTATION / Ch23。** 实际完整读1460–1497行统一视觉codec的语义/细节/teacher与训练阶段分责、压缩率—失真—下游容量和全部编码/消费费用；当前正文137行也已有冻结codec后预编码再训练下游的实际路径。ViQ的FSQ/teacher/bottleneck组合不提供无损或所有消费者同质量新保证，离线code-v-online连续encoder更不能唯一归因离散格式。不把code payload相对rawRGB的96×当图像压缩普遍倍率；具体stage配方与硬件数留Report，原始图仍保事实来源资格。
- **27326 World-model hallucination：已有覆盖，MULTIMODAL-WORLD-MODELS / Ch25。** 实际完整读1444–1478行预测误差-v-task predicate/真实结果、goal/action联合支持、one-step-v-rollout及ensemble分歧非校准界，2058–2078行latent自洽非真实、模型失配回真实采样与短horizon。另现有RAW-Dream分支明确同模型重放两次同错仍能过。重建/去噪/seed三proxy由共享模型产生，相关不使它们独立或成为安全阈值；taskbalanced不等state-action覆盖。本文新资产/训练配方和有限MPC结果不改变这些规则，不采“全部hallucination唯coverage”的概括。
- **27344 VibeAct：已有覆盖，MULTIMODAL-EMBODIED-VLA / Ch26。** 实际完整读1251–1273行contact flag/clock资格、真实sensor与模拟normal-channel统计、预测producer向actionconsumer的交接，以及模拟回放力场非实测接触。声学滑移属于另一有限producer，不能由同12D消去onset pulse、contact EMA和滤波时钟差异；数字孪生伪标亦非独立接触真值。现文已明确这份中间表示/模态支持/控制权分责，不写成所有声学接触已恢复或多任务实机迁移。
- **27353 VND：已有覆盖，MULTIMODAL-WORLD-MODELS / Ch25。** 实际完整读94–106行已见分支识别-v-新环境动力学学习、context/latent/readout支持与更新身份，440–456行解析/learned residual、静态工程条件-v-history识别/真实观测，以及110行predictor-policy pair更新/回归。VND的冻结模型内短窗识别与取得新数据再重训不同；aggregate MMD不使每个Gaussian latent成为真实物性。现文已承担model/encoder/policy兼容及真实旧新条件回归，具体GRU/MMD/BPTT配方和offboard飞行工作点留Report，不授未知硬件故障安全或一般无遗忘。

四项实际NC理由交writer保存后由root一次核回；不称当前书已实现这些同名算法，也不重读已验原论文。

## 26574 实际 Books POST（root，2026-11-06）

root已实际完整读Ch32当前48–76行：共同score-function/优势前文、新head分拆段、terminal credit后文及decision-plane/WPO/guidance完整衔接，另读611本人相关note。正文保单head参数块/完整向量区别、原objective-v-weighted estimand、局部实测/反侧和全部费用；没有将加权和等式误当原PG保证。实际一段Books POST通过。Report采用尚待真实保存，不能由Book已写冒称六项或全日完成；不重B54 Methods。

## 十项实际 Report 采用 POST（root，2026-11-06）

root已实际完整读十个候选行与对应十§4（当前788–812、860–876范围的本人各小节），逐项核同ID/精确HTML或26525的PDF、原日期/分数、9具体NC/1实际I及owner。Axle深入只限具名unchecked信任路径；26574深入只限原PG保证，正文保head1参数块-v-全actor范围，不是默认把5～6分扩成全审。ViQ、WM hallucination、VibeAct、VND的反侧/费用与NC理由未被摘要式删除；未新增泛化或实现声明。十项实际Report采用全部通过，26574已过Books层不重读。可以同步去“待ReportPOST”，非全日DAY/FINAL。
