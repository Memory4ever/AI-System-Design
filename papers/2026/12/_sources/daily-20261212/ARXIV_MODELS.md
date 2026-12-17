# arXiv：模型、学习、多模态与 Agent — Daily 2026-12-12

## 覆盖与停点

北京时间 2026-12-11。官方 Friday 11 December New / Cross / Replacement：[CL](https://arxiv.org/list/cs.CL/new) 64/37/54，[LG](https://arxiv.org/list/cs.LG/new) 116/119/128，[AI](https://arxiv.org/list/cs.AI/new) 89/171/143，[CV](https://arxiv.org/list/cs.CV/new) 186/22/100，[RO](https://arxiv.org/list/cs.RO/new) 83/11/56，五份页面均取得全部三段。数字是列表行数（含重叠），不作为独立论文、已读摘要或候选数。完成按模型能力/表示、训练与采样、视觉/动作生成、Agent 评价和回放的专题检索；用同窗相关标题补检别名与关键反例。题摘为语义准入，关键词只用于找材料。跨分类以 arXiv 家族合并，数据面或运行时所有权在[系统分片](ARXIV_SYSTEMS.md)。落窗以[公告期次及规则](https://info.arxiv.org/help/availability.html#announcement-schedule)为主；存在更早公开线索时定点核同一正文或结论，提交、项目初始化、会议录用都不是首公开的替代。

## 模型、训练与生成

| 精确材料 | 项目增量、评分与 owner | 原件证据、关键边界与处置 |
| --- | --- | --- |
| [Latent Transform Attention](https://arxiv.org/html/2612.15909v1) | 把视角相对变换用于实际读取而不只加逐对组合正则；2+2+2=6；Ch25 | §§3–5：从参考视角推正交 latent transform，Q/K 消费成对相对变换；共同坐标变换不改变乘积，但不等于任意估计视角全局无矛盾。新视角合成和视频扩散有对照；不证明制动、接触或物体动作可组合。报告保留该相机条件实现。 |
| [Privileged Latent Reasoning](https://arxiv.org/html/2612.15943v1) | 训练时把可验证多步计划监督到各段 latent，行动必须走该接口而非绕读答案；2+2+2=6；Ch79 | §3.2–3.7/§4.3：solver 供逐步 board 表示，行动注意力 mask 只读 latent；现在棋盘、预测后屏与未来计划分开对照。有部分上下文跨动作保留。只支持有可得求解器和可观察短状态的合成任务；未来读出与正确行动不是等价。 |
| [Latent Attention Models](https://arxiv.org/html/2612.15965v1) | 不把整帧差异压成一个动作，而从跨帧对应保留密集几何 token，并分开外观路径；2+2+2=6；Ch23 | §§3–4：非对称 inverse/forward latent，K/Q 不直接读外观内容；同 16 帧切片、冻结 backbone、同 probe 标签/头比较迁移。对光流和相机估计的优势不证明完全去外观或任意可辨识动作接口，局部保留研究。 |
| [RRSD for Autoregressive Image Generation](https://arxiv.org/html/2612.16102v1) | 拒绝 draft 后从目标重采相似视觉代码再继续本轮验证，代价是余段条件已不同；2+2+2=6；Ch24 | §3.2 Fig 2 以 codebook 接近作继续许可；后续 logits 仍来自原 forward，故非等分布。§4 同模型与数据比较 exact、近似两类；两模型的偏好/对齐变化并不一致，不能把 likelihood 降低当图像差或把视觉容差用于文本。 |
| [AudioMixdown](https://arxiv.org/html/2612.16135v1) | 互相冲突的声域奖励先由各自专家学习，再在同一 student 的采样轨迹上按域对齐；2+2+2=6；Ch29 | §§3.2–3.4/§4：同初始 AudioX，按音效/乐器/配乐选奖励和停止点，学生每步读对应专家 velocity，推理只有一模型。和 joint/cascade RL 比须保训练成本和域标签；仅固定域、奖励口径和已试模型，不默认跨音频类型。 |
| [Glial-MoE](https://arxiv.org/html/2612.16137v1) | 专家维护的表面收益依赖未来控制者与 CPU 预算；3+2+2=7；Ch21 | §§2–5 同 checkpoint 复制并重放下一窗口，区分避免有害 reset 和真正优于普通训练；等更新领先转为等时间反退。语言 MoE 同资料最优轨迹会伤新域，held-out 回读收益不明。仅报告：小规模/单末层实验不替换常规增量训练协议。 |
| [Seeing but Not Speaking](https://arxiv.org/html/2612.16174v1) | 相同帧数不是相同视觉 token 预算，且输出失败未必是模型未看到证据；3+2+2=7；Ch23 | §4.3–4.6/§7：同 visual budgets 下换帧数/清晰度，比较生成与受约束读出；受测 Qwen2.5-VL-7B 强干扰在 3B 不显著、在 Qwen3-VL-8B 可反向。限输出/任务；作者也未跑裸单字母提示以完全排除格式。Books 只采用分开视觉供给与输出协议的检查。 |
| [RoCA](https://arxiv.org/html/2612.16296v1) | 视觉证据不清有可恢复和不可恢复两类，不能把所有视觉扰动均视为需要更强对比；2+2+2=6；Ch23 | §§3–4：反事实视觉分解估计增强/压抑文字偏置的适用条件，按 recover/calibrate 两支做；基准对照仍是已知幻觉分布，耗额外前向，不能把探针 confidence 当视觉真值或通用拒答授权。 |
| [Frame Attention](https://arxiv.org/html/2612.16349v1) | 视频每帧分结构化稀疏布局和未算块聚合，避免把加速等同丢掉全局背景；2+2+2=6；Ch24 | §§3–5：共享 frame patterns，选中块精算，余部以近似聚合进入共同 softmax；对比 dense 和其它视频 kernel，受压缩布局/复用影响。近似误差不是每一帧物理一致性保证；和同期另一恢复方法为替代分支，不假设共同代码或继承。 |
| [HeCo](https://arxiv.org/html/2612.16354v1) | 冻结模型输出前把可重新绑定的初态和可跨 episode 学习的转移分开；2+2+2=6；Ch17 | §§3–5：替换另一轮快速实体绑定或清空慢规则 bank 得到不同故障；受小型符号任务/已知类型格式约束，native 文字对照常遇输出上限。不是 optimizer-free 通用参数更新或对任意任务无退化。 |
| [ResiSight](https://arxiv.org/html/2612.16368v1) | 向低视觉预算学生蒸馏时，teacher 全视图不可从裁剪输入恢复的 token 不宜被一律强推；2+2+2=6；Ch23 | §§3–4 Fig 2：同一 EMA teacher 与真实答案下，计算全/保留视图输出差，配合 Hellinger 权重分配学生实际生成位置的监督。LoRA 与压缩切片上有反例；差异不是内容可见性的真值，不能用表现均值批准任意剪除。 |
| [Thinking is Talking](https://arxiv.org/html/2612.16395v1) | 共享循环单元提供原生跨深度接口，区别同模块状态传输和任意模型内部向量互通；2+2+2=6；Ch82 | §§3–5：同系模块传状态，用同容量 shuffled state/文本和送受深度比较；接口须识别 recurrent design（直接/增量/投影）。成本是状态尺寸、边界对齐和排队，不构成跨 checkpoint/异构授权合同。 |
| [Suppress-Release Decoding](https://arxiv.org/html/2612.16437v1) | 全局过早提交远端 EOS 与块内晚停导致的复读是两类失效；2+2+2=6；Ch20 | Diagnosis/Method/Ablations：先抑远端位置置信度，后期放开并行；固定 LLaDA/Dream 两类 mask 解码比较不同画布长度、EOS/重复率与任务。指标/生成质量和额外扫描分别验，尚不能推广其它训练目标或找到统一长度参数。 |
| [FlowRDM](https://arxiv.org/html/2612.16508v1) | 非可微奖励不必逐样本加权也不必只移动均值，可匹配同组表示分布至奖励重加权目标；2+2+2=6；Ch24 | §§3–5 Fig 2：核匹配产生逐样本方向，表征与近邻分组改变优化身份；闭环用状态对齐的分组，避免独立样本相似却控制状态不同。实验覆盖 SD/FLUX、Wan 与受测 VLA，不证明任意表征兼容或和外部回报等价。 |
| [Dissecting In-Context Continual Learning](https://arxiv.org/html/2612.16519v1) | 被动移位的侦测成本与把旧状态丢弃的收益分开，主动对手反馈不与离线重放混为一谈；2+2+2=6；Ch75 | §§2–4 Fig 2：同非静态 bandit/RPS 重放，依次提供已知转折、清掉陈旧历史及匹配参考；控制风险随观察/反馈可得性变化。真实状态漂移未必可由基准 oracle 标定，不能据局部收益默认清空长期上下文。 |
| [Decision-Aligned Credit Factorization for MoE Agents](https://arxiv.org/html/2612.16587v1) | 专家选择和选定后产生动作的收益归因不同；2+2+2=6；Ch33 | Method/credit ablation：以跨专家条件对照训练路由，再以残差信用训练 shared/private 行为专家；同预算及同局部进度对照限制“多信号”解释。有限行为支持、稀有专家和路由基线错误会偏，不能当原 MoE 的无偏稀疏训练替代。 |
| [CS-LoRA](https://arxiv.org/html/2612.16596v1) | 输入通道共享聚合、输出通道稀疏选择针对的是固定 adapter 参数预算下不同瓶颈；2+1+2=5；Ch30 | §§3.1–3.7：重叠输入组/行能量、梯度分配及 warm-up 后裁剪，冻结基座；原型可并入权重但这不同于热更/多租户时零成本。报告留固定预算学习分配机制，不据低秩参数数推吞吐。 |
| [CARE-OPD](https://arxiv.org/html/2612.16783v1) | 多老师对同一流轨迹的目标可用带符号外推；单点监督的无偏仅针对给定时间积分；2+2+2=6；Ch29 | §§4–5：对各奖励域分别校准速度外推；均匀抽一个时间点评估定义的平均损失，不能由目标期望推梯度方差/终点等效。SD3.5-M 三教师局部对照有迁移限制，版本内数不跨视频/控制。 |
| [Optimizer State as Implicit Protection](https://arxiv.org/html/2612.16785v1) | 过去梯度能量留在累积预条件器，使旧方向更新受限；换成 EMA 后保护会衰减；2+2+2=6；Ch28 | §§4–5 对固定线性层做旧任务输出一阶扰动，借干预 preconditioner 区分整体步幅和方向；在 MLP/ViT/ResNet/GPT-2 比较。不是全球不遗忘定理，矩阵状态费用及非平稳任务需要另验；不把 ungrafted 设为默认。 |
| [When Gradient Agreement Misleads](https://arxiv.org/html/2612.16824v1) | 局部同模块可复现排名不能直接作为跨模块共享预算的刻度；3+2+2=7；Ch30 | §§3–5：Grounding DINO-T 对供体转移/只取目标/gradient norm 固定总预算，跨模块不同归一能比去掉投影改变更多预算。配对种子 AP 与实际域/OOD 置信分开，有旧 COCO 保持代价；不把局部检测结果改写通用 LoRA 分配规则。 |
| [Candidate-Aware Localized VCD](https://arxiv.org/html/2612.16828v1) | 在充足证据与候选指向不同区域时全分布共同扰动会混淆解释；2+2+2=6；Ch23 | Method/Experiments：按层概率犹豫选择候选、针对该候选定位区域，再配无视觉分支审持久性；多 LVLM 基准，局部 mask 并非因果解释，额外开销需单报。只留其控制粒度和受测对照。 |
| [Improved Cross Tokenizer Distillation](https://arxiv.org/html/2612.16905v1) | 词表删减若暴露能触发的不同 merge，简单拆旧 token/合并概率不再保持原空间可追踪；3+2+2=7；Ch29 | §§4–6：exposure-closure 保幸存 merges 的开启决策，原 prefix 递增并可合一遍前向；CTLS 做原/缩小词表特定概率转移，不声称独立训练词表 logits 可逐项互换。Gemma/Phi/Qwen 证据含精确合成规则和局部学生目标，只报告，避免在 Ch11 原理再写一份蒸馏流程。 |
| [LoopExit](https://arxiv.org/pdf/2612.17080v1) | 循环层用部分全前缀、部分后缀补算保 decode 深度；不是给全部 token 都跳最后循环；2+3+2=7；Ch17 | §§3–5 Tables 1–2：midpoint 共享历史 KV，剩余只重放最近窗口，Coda 只算最后 prompt 位置；decode 仍完整执行，区分新训大 MoE 和适配已有小 dense checkpoint。局部 replay 非任意模型语义不变，未将 GPU 测量外推所有吞吐/SLO。 |
| [Semantic Gravity Fields](https://arxiv.org/pdf/2612.17084v1) | 固定大小的驻留近似状态与会随数据增长的磁盘回忆是两笔账；2+2+2=6；Ch22 | §§3、9–11：保固定容量合并 field，精确细节另选写盘，读则放回提示；报告的显存/RAM 定长不等持久存储常量。缺关键合并函数、写入/检索 guard 与代码，无组件消融且作者承认 full KV 能运行时明显更快；仅报告，不实践采购/SLO 决策。 |
| [SoPhy](https://arxiv.org/html/2612.17344v1) | 更丰富的关键帧给 teacher 的插值能力可蒸馏给不见这些帧的 student；2+2+2=6；Ch24 | §§3–4.3：EMA teacher 适配关键帧，student 对齐中间特征跨帧关系，区分只匹配帧内容；同生成模型多个任务/物理 plausibility 评分及 keyframe 消融。画面被判断更合理不等因果动力学或接触安全。 |

## 视觉控制、评价与 Agent

| 精确材料 | 项目增量、评分与 owner | 原件证据、关键边界与处置 |
| --- | --- | --- |
| [A List a Model May Read Is Not a Lookup](https://arxiv.org/html/2612.15508v1) | 完整目录消除某些对真工具的误拒，却不能代替由系统执掌的精确成员查询；3+2+2=7；Ch78 | §§4–7 Tables 1–3 固定 Qwen3-4B 精度、对照真工具与疑似假工具，显式完整性提示的正反效果分开；真正前置解析与外部 registry 查验不同于“看得见”。实际 gate 的困难测试子集为 14 而非所有 109，真工具端另有 66，不能扩写为覆盖任意字段/下游授权。仅采通用工具验证，不纳领域科研。 |
| [SafeDecontam](https://arxiv.org/html/2612.15610v1) | 先给误删干净原料设预算；没有足够的 clean tail 校准数据就弃权而非硬删；2+2+2=6；Ch27 | §III–IV 以上游找得到的 source 为处理单位，一条题的多个保留类候选取最大风险；固定 scorer 后对 clean pool 作单侧容忍界。MMLU 判例、其他语言和家族的召回有差异，不估计训练实际接触或基准分数膨胀。 |
| [SuBitKV](https://arxiv.org/html/2612.15740v1) | 缓存长期历史时始终保基础码，挤掉的是可截断的补偿层而不是全部 token；2+2+2=6；Ch45 | §§3–4：对保留 K/V 以残差向量索引供底层表示，预算按层/时段分配 refinement，紧时缩掉额外 bits；三类视频/世界模型上质量与显存数受码本、长度和生成协议约束。低于一 bit 的编码比不是显存/解码的无条件倍率。 |
| [Edge-Expert VLA](https://arxiv.org/html/2612.15996v1) | 增加相机不必等比例推高语言干路 token，可在 action 端复合轻量视觉专家输出；2+2+2=6；Ch26 | §§3.2–3.4/§4.3：先压每视角表示，再由动作头跨视角融合；out-of-sight 场景比较视角和轻量头。设备工作点、视角同步和遮挡失败不能以平均操控分保证。 |
| [Point or Abstain](https://arxiv.org/html/2612.16058v1) | “物体可见”与“要求的部件可定位”明确分三类做匹配对照；2+2+2=6；Ch23 | §§3–5 按相同物体/部件查询构造三联体，评估打点与拒答；候选局部证据 + yes/no margin 有利某些模型但有限扣分规则会改变结果。不把可见性估计当图像无误或执行许可。 |
| [ExFlow](https://arxiv.org/html/2612.16079v1) | world model 若从臆想视频得不出可执行控制，先对齐接口再验证有限 rollout 提案；2+2+2=6；Ch25 | §§3.2–3.4/4.3–4.5：训练本体可解释 action code/ground proposal，选择与执行回到可用 rollout；消融规划瓶颈与生成质量，实验世界和原控制器语义限制迁移。不把更逼真的画面等同可执行命令。 |
| [How Far Next](https://arxiv.org/html/2612.16123v1) | 同一个 action chunk 内不按统一不确定性阈值，可按交互阶段和关键事件提早读回；2+2+2=6；Ch26 | §§3–4 步不确定性分通道校准，用状态与事件成本选择 horizon，静态与变长运行比较；实机动作延迟及错误一旦超出探针支持，仍需独立停止与恢复，不能以少重规划推安全。 |
| [VSAS detection and recovery](https://arxiv.org/html/2612.16143v1) | 在重复动作失败前，结合策略内部视觉状态变化与动作关联的注意力停滞；2+2+2=6；Ch26 | §§3–5：在单次 forward 的两类局部读数上做检测，再由近历史的微变化驱动恢复尝试；与简单停滞信号、不开干预路径比较。近静势不一定失效，检测误报、视角变化和多个控制周期的稳定性仍独验。 |
| [State-Grouped Task Memory](https://arxiv.org/html/2612.16239v1) | 同一份可复查候选事实在 checkpoint 后分组，能改变重复调用，不只是润色文本；2+2+2=6；Ch77 | §§3–4 固定常规清空点、同工作流和事实，ID 顺序清单对照状态分组。重复读少并非都促使完成，后者集中少数批；表示还改了排序与长度，不能归因于唯一变量或任意文件。 |
| [Learning Latent Skills for Hierarchical World Models](https://arxiv.org/html/2612.16244v1) | 稀疏 skill 状态及每帧 latent action 属不同决策时钟；2+2+2=6；Ch25 | §3/§4.2：双向 oracle 做训练标签；部署策略因果选 skill，连续相同码组成可变段，再条件生成动作。相同策略骨干的学习/模拟对照，未证明内在 code 跨机器人语义或未经验证动作可执行。 |
| [GeoAlign-WAM](https://arxiv.org/html/2612.16256v1) | 用未来几何监督动作但不允许资源路径在执行时读取真实未来；2+2+2=6；Ch26 | §§3–4 Fig 2：同一裁剪/相机序的 RGB 与 robot-frame XYZ，未来分支/辅助动作训练使用，当前观察独立从可见前缀编码。评价限目标平台与点图注册；无候选 action 条件，不把内容预测当可反事实执行。 |
| [SAVER](https://arxiv.org/html/2612.16278v1) | 只用成功轨迹也能建立“联合状态偏离”和“哪类因素不一致”的恢复门；2+2+2=6；Ch26 | §§3.2–3.4、4.3–4.4：从成功数据区分联合/边际候选，检查因子后只对对应类型取参考，不把整条固定轨迹硬重放。合成不一致标签与真正故障不完全相同；一条偏离告警不是致因或保证恢复。 |
| [Screenshot or Text Memory for GUI Agents?](https://arxiv.org/html/2612.16433v1) | 先检索放回同源屏幕，下一步才可说收益来自像素；有邻屏仍能答的证据会虚增截图价值；3+2+2=7；Ch77 | §§3–4：静态像素必要性抽查，固定单次回放和同一消费者，分同源不同格式、邻屏、重访问等对照。真私有屏幕、压缩选择与最终点击验证仍需联合核验；不以当前公开题集决定生产只能保文本。 |
| [FocalRoute](https://arxiv.org/html/2612.16444v1) | 在同 token/动作步数预算内，把视角中应保的动作相关区域与其余信息的聚合分开；2+2+2=6；Ch26 | §§3–4 Tables 2/S3：语义得分引导离散路由，训练允许连续代理梯度，推理使用实际选中项；固定视觉 encoder。模型整体受训、条件真机成本、部分视角遗漏是真边界，不作无损可插拔宣称。 |
| [PhAIL](https://arxiv.org/html/2612.16633v1) | 让跨日期/场景的不完整机器人试验仍可比，依赖共享批次和锚策略，而不是稀疏胜率拼接；3+2+2=7；Ch26 | §§2–5：正则 log-odds 分 policy/任务/session 后，按预期每实验分钟的信息选择下一批。真机器人与模拟验证是不同 evidence；任务-策略交互、稀疏未覆盖动作族和嵌套时间 cap 均限制单值可靠性。 |
| [When Good Plans Rank Low](https://arxiv.org/html/2612.16738v1) | 已存在可行候选仍会被选错，不能先归因模型不懂物理或继续加搜索预算；3+2+2=7；Ch25 | §§3–5 Tables 1–2 固定候选池，用条件真实回放标识可行、可读结局与目标距离排名，并给原规划器成对初态。几何帮助取决于可读物体位置；迷宫等局部场景不保证稠密世界泛化。 |
| [When the Gain Is in the Ruler](https://arxiv.org/html/2612.16742v1) | 训练同一批结果可以因评分尺改变而被判成有/无增益；3+2+2=7；Ch66 | §§3–6 Tables 2–3：冻结工具评估输出，用不同 criteria 重计，再分 judge 家族、样本和训练独立种子差异，别把测量改动记成训练贡献。复用日志与独立训练数有限，不能比较不等类型效应大小，也不保证更严格标签更真。 |
| [CAMEO](https://arxiv.org/html/2612.16786v1) | 安全评估的仪器有效和被测上线风险是不同命题；2+2+2=6；Ch66 | §§3–6：评价条件对照、方向性决策翻转和噪声地板；校准在作者构造的对照上有效，不等同观察线索真的到达真实模型；商业模型受限空结果不能证明无风险。只记防御性评价，不记录构造/提示细节。 |
| [EvidenceQuest](https://arxiv.org/html/2612.16826v1) | 可重放 browsing 环境、tool dependence 与评分器是否正确三件事要各自验证；2+2+2=6；Ch66 | §3：链式题以无工具探针筛题，固定同接口的快照，并以人工复核 typed grader 假阳/阴；同模型的 closed-book 对照、单次与多次统计是不同指标。葡语 120 题快照不证明活网页普适性和不存在新污染。 |
| [What Makes a Good Rubric Reward?](https://arxiv.org/html/2612.16829v1) | 达标的单元测试只应打开质量监督入口，轨迹与最终产物未必需要相同粒度 rubric；2+2+2=6；Ch33 | §§3–5 同 RL recipe 先 correctness gate，再比较通用、pairwise、逐题 rubric；外部确定性 proxy 核遗留文件/行为而非再问同 judge。价差、可学习性以及程序评估本身不完备，所以不把 judge 分或通过率等同所有代码质量。 |
| [Benchmarking Data Agent Learning](https://arxiv.org/html/2612.16865v1) | 一次答对和可转移的过往程序/状态知识应分开验证；2+2+2=6；Ch77 | §§2–4：15 数据空间的按 workload 多题对照，有无经验/有关与无关经验、状态切换前后分别验；题目依赖知识有执行复核。不能以重用省调用推跨模式优势，旧 schema 还可能产生错误记录。 |
| [What to Follow in In-Context Imitation Learning](https://arxiv.org/html/2612.16879v1) | 示范物体与位置总同时变对时，成功并没证明学会跟随哪一个；3+2+2=7；Ch26 | §§3–4 OPTIC 把对象和位置拆成互补干预，分别测试六种策略并控制训练示范配对；少数读出条件下可改变跟随。受测仿真、三任务各难度语义和分布支持限制，不概括全部 ICIL。 |
| [MIRACLE](https://arxiv.org/html/2612.16936v1) | 无动作示范的迁移要分“初态偏移”与“控制接口换具身”；2+2+2=6；Ch26 | III–VI 相同无动作示范与验收规则跨本体，匹配复位和实测动作再回模拟。自由空间接近和接触互动转移差异明显，600 真机试验局限指定平台；不是单看有无视频就授予跨具身效果。 |
| [Future Marginalization in Latent WAMs](https://arxiv.org/html/2612.16972v1) | 多个未来不是都重算一条完整动作链；先在 latent 动作汇总分布风险再给控制头；2+2+2=6；Ch25 | §§3.3–3.4/4：从共同当前态采样多未来，选近 latent medoid 的真实候选再执行动作头；与单未来和推理预算回归。距离函数不是真实动作代价、多个错误未来可互相同意，不能批准安全。 |
| [PersistentMem](https://arxiv.org/html/2612.16990v1) | 共享稀疏空间索引并不需要强行把所有新估计融合成一份有偏世界状态；2+2+2=6；Ch25 | §§3–4：统一坐标下保留验证 keyframe，按目标视锥和互补几何读取，同视角往返对比。一致帧不能当真实几何稳态；相机误差、dynamic objects 和全局内存增长还需对照。 |
| [DoS-VLA](https://arxiv.org/html/2612.17024v1) | 启发自安全 teacher 的动作分布和部署是否仍需 runtime filter 要分账；2+2+2=6；安全边界定点深入，Ch26 | §§3–4.2 从真状态相关的 teacher 信号到 event-aware distillation，报告 safe completion、任务成功、违规代理，不将任一项代理值当证书。只采用区分学习监督与实体执行防护，不复述对抗过程或放宽安全治理。 |
| [Diagnose Before You Distill](https://arxiv.org/html/2612.17052v1) | 少步 WAM 失败可来自后级 conditioning 尚未适配，而不是必须重做完整蒸馏；3+2+2=7；Ch26 | §§4–6 同任务/初态种子拆视频⇒动作条件错配、引导与速度标定，普通 WAM 与不执行视频的 Fast-WAM 受不同环节影响。不降低复训需求的通用判断；真实机器人、长 horizon 模态/safety 验证仍在先。 |
| [Real-Time VLAs with World Model Foresight](https://arxiv.org/html/2612.17132v1) | 让预测时域对齐策略动作真正会执行的时刻；加速生成不等于刹停执行保护；2+2+2=6；Ch26 | §§4–5 同 frozen VLA 基线把同步等待与天真的异步旧观察分开，预估输入分布需适配；模拟不同策略延迟和小规模真机对照。局部渲染时间不代表 action ack 或受未知扰动 SLO。 |
| [DONK](https://arxiv.org/html/2612.17162v1) | 将可编辑世界实体当生成模态与多机位帧一同去噪，编辑在缓存写回前明确提交；2+2+2=6；Ch25 | §§3.1–3.3/4.3 Fig 2：world state token 与各视角共读、共去噪、按时序写回。消融显示离线真历史单步学好也会长 rollout 多视角漂移；学习状态近似固定简单游戏，不等价权威物理引擎或真实一致性证明。 |
| [ASSAY](https://arxiv.org/html/2612.17171v1) | 轨迹转好不说明补丁在因果转折点生效，另需从同一执行状态做有/无干预分叉；3+2+2=7；Ch81 | §§3.2–3.4/4：找前缀分岔，从同 replay 前缀分叉，保留候选需未参与提议的状态顺序检验；冻基座和同 rollout 预算。工具环境能安全快照、配对的前置，不能把离线修正泛化到外部实时不可逆副作用。 |
| [End-of-Turn Cross-Corpus Validation](https://arxiv.org/html/2612.17185v1) | 判断何时开口的延迟应在相同抢话预算下比较，数据标注/信道不能当已控；2+2+2=6；Ch23 | §§3–5 七训练来源用同 Whisper-tiny + Smart Turn，预定义规则转独立呼叫；原 benchmark 优势在 5% 打断约束下未显现于后者，其他设定和事后替代预算须分账。这是受限语音输入对照，不外推所有音色/线上等待。 |
| [Arrow of Time and Compression Artifacts](https://arxiv.org/html/2612.17284v1) | 时序物理测试可能被编码器留下的时间方向线索破坏；3+2+3=8；Ch25 | §§4–6 Fig 8：两种互补对照分别验证保留物理与保留编码的情形，组内固定素材；探针响应和作者选定模型/编码切片不代表所有模型。[北京 11-26 的早期公开代码与摘要](https://github.com/gmum/aot-cheat/tree/caba862dbd3fcda026c470ba2f5ff75be729c1e1)不等于本版完整正文。Books 增补这两种反事实对照。 |

## 重要替换与纠错

| 精确材料 | 修订增量（不重复评分） | 原件证据与边界 |
| --- | --- | --- |
| [Lemon v2](https://arxiv.org/html/2602.07092v2) | camera-ready 新增 inter-instance 分工、证据共识和扩展对照；Ch82 | §§4–6：保单 agent 前提，再用并行候选、专长覆盖和证据核查扩大，局部指标受任务/预算与搜索条件约束；2 月早已有单实例链路，不移首发，本次增强叙述和实验。 |
| [Benchmark Contamination v2](https://arxiv.org/html/2603.16197v2) | camera-ready 改正跨方法样本、实验与不确定性记录，三个信号的概念不是新发现；Ch66 | §§3–7：Exp1/3 共享 513 道，Exp2 是六类合计 588 道，不把三项比较写成完全同人群。v2 Table 4 增补 Wilson 区间，Table 6 更新生成者与采样；网页可见或评测退步都不能单独推定某模型训练泄漏。 |
| [Temperature-Controlled Verdict Aggregation v2](https://arxiv.org/html/2604.08595v2) | 撤销 v1 温度改善与人类相关性的主张；确定性聚合只改变严格程度；Ch66 | §§3–5.3：冻结 5 级判词，改 power mean 和接受阈值；五 judge/四数据及随机 calibration-test 对照。只读新精确版及正式勘误，拒绝从同判词更严格推更接近人类或通用 faithfulness。未找到 Books 对旧命题直接绑定。 |
| [Dual-Path Vision Token Routing v2](https://arxiv.org/html/2606.09131v2) | 扩展同深度/同访问条件的路径对照，使视觉撤回与固定状态复用不混为一项；Ch23 | §§3–5 Tables 1–3：同深度对比直接撤回、固定和 late-fusion 路径；Qwen2.5-VL 试点及 LLaVA 不同模型，算 FLOPs 不等 wall clock，部分指标反退；不把探针或新标题作无条件减少视觉深度的证明。 |
| [WorldSimProbe v2](https://arxiv.org/html/2608.09298v2) | 增加针对控制校准与下游训练的干预，旧可观察契约不重收；Ch25 | v1 已有 standard/OOD 的下游评价；v2 §§5.3–5.4 新增等量替换既有训练轨迹，以及控制类别与任务的定向训练干预。仍是在指定模拟器、任务和既有轨迹上的局部结果，不等真机迁移或物理模型修复。 |
| [Intent Speaks Louder v2](https://arxiv.org/html/2608.09420v2) | 新的闭环样本区分逐轮拟人和指令意图长期兑现；Ch66 | §§3–5 / Table 15 的 expanded 480 closed-loop 分别给 simulator×assistant 组合，受意图对象/评分。高分不证明用户置信、满意或反馈代理与真实人一致。 |
| [Knowledge Acquisition During Pre-training v3](https://arxiv.org/html/2609.04180v3) | 更正/扩充图表，按事实和组合推断分开保留辅助 view 的证据；Ch28 | [v3 Table 7](https://arxiv.org/html/2609.04180v3#A1.T7) 相对 [v2 Table 7](https://arxiv.org/html/2609.04180v2#A1.T7) 更正总数 1764→1815、总 token 10,904,160→11,215,836，三领域数未变。新版总数整合与分项一致，正面响应[9 月 4 日 §5 账目疑点](../../../09/04/README.md#5-缺口与下一步)；旧日日期和旧版记录不动。统计表一致不能证明原始 manifest、有效事实曝光、匹配因果或广泛泛化，故不写 Books。 |
| [Don't Train It, Write It v2](https://arxiv.org/html/2611.28483v2) | 扩展写入模块组合与密封实验，给接续任务覆盖和限制的新证据；Ch17 | §§2–6：外部构造小模块并映射入冻结 host 的接口，再按任务路由；仅能读被暴露的中间语义。一次密封考试和离散数字任务不支持任意未知任务精准写权；实验角色、人类给的运行边界和定点重写成本共同限定结果。 |
| [Multi-Adapter Serving Evaluation v2](https://arxiv.org/html/2611.35270v2) | 表 1 中 Agullo-Place 最大适配器数更正，不能将容量字段当同时活跃数；Ch66 | [v1](https://arxiv.org/html/2611.35270v1) 对比 [v2 Table 1](https://arxiv.org/html/2611.35270v2)：主端到端数 32 不变，所列最大试验从 1280 改为 1024（都不是运行同步并发数）。[12-01 旧报告](../../01/README.md)采用的是“基线真实执行路径”的判断，未引用错误数字，不回写旧日期或 Books。 |

## 定点补检：Agent 评估与运行控制

| 精确材料 | 贡献、评分及 owner | 证据与采用边界 |
| --- | --- | --- |
| [Plausible but Not Valid](https://arxiv.org/html/2612.15548v1) | 相似的轨迹解释不等于对手会在行动后给出有反事实意义的反馈；2+2+2=6；Ch66 | CL Cross；[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2612.15548) 的注册时间 12-11T05:12:34Z、确版 Updated 同日；09-02 是提交，不把它当公告日。§§3–8 在同谈判环境换响应者，静态对手不能反报价，某些认可规则还忽略出的价格，推理文本相近却观察到不同后果。§11 对手池难度与代理交互人口不同，不能归因全部差异或推断真人行为；只支持对已知环境设响应灵敏度测试。 |
| [Sink-Scoped Control and Recovery](https://arxiv.org/html/2612.15592v1) | 有权读取或执行的目的地未必是任务真正指定的目的地；3+2+2=7；Ch72 | AI Cross；§§5.2–6 固定候选重放与有反馈的恢复测试分开；可信引用与仅有可信候选池给不同结论，后者可能安全地选错。测试使用模拟执行及有界模型/步数，不能认证真实外部操作或零风险；只采用防御性评价，不记录攻击材料。 |
| [Typed Plans, Lightweight Judges](https://arxiv.org/html/2612.17231v1) | 结构化计划可以只把可疑步骤交给重审，但修对错案和改坏好案须分账；2+2+2=6；Ch79 | AI New；§§3–8 在固定流程比较 typed 计划与图计划并评估选择性审阅，长依赖链和高风险调用稀少、许多设置只跑一次，所谓类型和阈值不等于动作正确或授权。有限的审阅收益不改写工作流权限。 |
| [Intervened Partial Replay](https://arxiv.org/html/2612.17271v1) | 离线定位首次错误与测补救后实际重新执行的剩余路径是不同端点；2+2+2=6；Ch81 | AI New、MA Cross；§§3–7 使用前缀回放和受控干预观察后续；研究假设错误可离散、彼此近似独立，弱依赖任务或连续误差积累不能沿用。与 ASSAY 不同之处是诊断和恢复端点，而非为已知触发基准挑选策略；仅报告有限任务证据。 |
| [MI-MMSearch](https://arxiv.org/html/2612.17347v1#S3.SS2) | 把视觉搜索与文本检索硬分阶段会阻断跨证据回看，须做同题顺序约束对照；2+2+2=6；Ch66 | CV New、AI/IR Cross；§3.2 对 Qwen3VL-30B-A3B-Instruct 固定同题、手段、评分、轮数上限，比较可交错和强制先图后文；Table 3 用另一模型在同题同槽位逐图扣除证据。不同图片数的题型组不可用来估计图片数量因果，数据未正式开放，也不将结果外推到任意检索 Agent。 |
| [MM-SkillRouter](https://arxiv.org/html/2612.17174v1#S4.SS3) | 在文本和工具 schema 之外，少量视觉示例可影响哪个技能事先被检索；2+1+2=5；Ch76 | CV New；§4.3 Table 7 的同一检索协议依次比较原文、摘要、schema 与视觉卡，实际差值是固定任务下 text+schema 到加视觉卡。合成同目标题与卡片可能带捷径，不证真实请求泛化、工具授权或执行成功。 |
| [STextGrad](https://arxiv.org/html/2612.16044v1) | 批量文本反馈的优先标记可与单纯增加上下文区分，提示长度稳定不是内容正确；2+1+2=5；Ch74 | §§3–4 Tables 1–2、5–6 同 Qwen3-32B、batch 100、单轮优化比较数据驱动标记、打乱标记和无标记；另观察批量 16 和 100 下的 prompt 长度波动，并没有施加长度约束。三组医疗文本只用于估计这个 prompt 优化行为，不作领域、临床或跨模型结论；无普遍语义稳定性证明。 |

## 排除、归并与必要材料

- [On-Policy Self Distillation As Automatisation](https://arxiv.org/html/2612.17319v1) 的[同题 OpenReview 公示](https://openreview.net/forum?id=6Birfvnqm0)为北京 10-03（官方 notes API 的 `readers:everyone`，`odate=2026-10-03T12:42:08.286Z`），已有答案特权条件、自采样、任务难度及信任继承结果；本窗未核到应另记的重要新证据。留原归属日的恢复线索，不按本窗首发计数或更新 Books。

- [When Do Two Hops Suffice?](https://arxiv.org/html/2612.15632v1) 虽出现在 12-11 arXiv 列表，[OpenReview 同题原稿](https://openreview.net/forum?id=7gjlGpGNEn) 的公开记录为北京 10-03（官方 notes API：`readers:everyone`，`odate=2026-10-03T12:42:08.286Z`）。北京 11-19 已公开[作者回复](https://openreview.net/forum?id=7gjlGpGNEn&noteId=37UHJLhoYv)含等待操作与新写结果的不同失效和干预，动态查找、非双射和受扰训练也有早期记录。其同核心不按 12-11 首发，不保留当窗 Books 写入或重新评分。若有可核本窗独立新增设计或关键实验，另评差分，不搬现有报告日期。

- [2609.08515v2](https://arxiv.org/abs/2609.08515v2) 在 CL/AI Replacement 本窗公告，官方明确 v2 错挂材料并撤回，不予评分、候选或采用；按原 ID/稳定家族标志定点搜 Books、活跃日报与周报，未命中依赖。不从该通知猜 v1 另一结论被撤回。
- [CoPE v2](https://arxiv.org/html/2612.14972v2)：版本说明为录用；与 [v1](https://arxiv.org/html/2612.14972v1) 的目标耦合机制和主要对照定点核，未有改变本项目采用判断的已核新证据，不把昨天采用编号当新项。
- [多模态数据综述 v3](https://arxiv.org/abs/2405.16640v3) 的范围扩展用于查线索，没有在当前主题明确标出原创机制或可归因反证；不是“综述”标签即排。局部任务 [Darija Transformer](https://arxiv.org/abs/2612.15576v1) 混架构/参数规模，不能将当地标签研究作为通用 tokenizer 证据；[DSTFT](https://arxiv.org/abs/2612.15572v1) 是 EEG 个别医疗识别，[Optimal Crystal Flow](https://arxiv.org/abs/2612.15987v1) 是领域材料生成，均不倒灌到通用设计主线。
- SwiftMem、MiniMax-H3 工程和同窗系统论文若有贡献以系统/机构 owner 去重；Frame Attention 本文不是仅凭 MiniMax-H3 名称推定机构归属。
- 其它具体排除：2612.17246 是潜知识的整理/开放问题，未添加跨界验证；2612.16947/16976 医疗评估/病理专用，2612.17322 仓库专用规划，均没有新增实际采用的通用机制。
- [ALSet v1](https://arxiv.org/html/2612.15578v1#S4) 由[独立补检](AUDIT_DELTA.md)核定入选：同音频的自然输出和独立安全自报是不同观察，保留作者确版人口和人审限制。
- `2612.17044v1` 的中心成果是自动探查与攻击验证链，并未形成可分离、值得进入本项目的防御设计命题，不展开。 `2612.15974v1` 所见防护证据限特定联邦蒸馏实验条件，未建立可信参与者决策、治理或普遍隔离结论；不复述攻击流程。 `2601.12042v2` 与 `2606.13385v3` 的当窗记录是录用，未核到独立新增、足以改变本项目采用判断的防御/治理证据，不因版本号重收。
- [ProvDOM](https://arxiv.org/abs/2612.15715v1) 的[早期 OpenReview 公开记录](https://openreview.net/forum?id=E4dyBlD5z7)经官方题名搜索 API 核为 `readers:[everyone]`、`odate=2026-10-03T12:42:08.286Z`，核心防御机制及主报告结果已相同。两个官方域均未恢复旧版 PDF，不能证明没有实质增量；目前不重计首发，也不凭新摘要进 Books。拿到早期公开 PDF 或有确版的新增防御结果时只定点比对该增量。
