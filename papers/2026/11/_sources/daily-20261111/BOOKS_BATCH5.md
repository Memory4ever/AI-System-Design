# R52–R54九项Books具体判断（root R55/R56已独核）

仅复用已通过R52/R53的标准必要域，不重Methods、无新正文写位。三项具体NC只采用明确已有的论点，不把原则相近说成完整新实现已覆盖；三项Only各有具名不迁移理由，不由分数、数量或领域决定。

| 家族 | 拟处置 | 实际owner/采用边界与不改书理由 |
| --- | --- | --- |
| 12125 CARE-PO | 仅报告 | 新增fixed offline budget/effort价格/source-floor的reward recipe仍依成功source和grade/checklist；reward成功排序不等policy保持正确，OOD9B全降且删call约21%为必要。其增量可报告为本QA训练中预算锚与effort的受控选择，不产生可迁移的无损工具预算/真实费用准则；source-floor off-policy及不全组件等预算控制也不能把floor解释成通用无偏更新。已读Ch33 reward/训练人口与Ch81:149全调用成本及质量gate，但不冒这些一般原则已覆盖该完整训练目标，保必要对照和反侧在Report。 |
| 12122 Agency/Harness | 已有覆盖 AGENT-MEMORY | 实际Ch77:594–616，尤其604–606明确raw history第一次未缓存、后来cached input与output分账，交点依cache hit/价格/历史更新，cache invalidation、在线写入与所有维护另计，不能把约十轮当通用阈值；Ch81:149还明确新context/所有输入输出/恢复finalization全费，少callback与质量同验。本次仅采用便宜回读、昂贵新增输入与全路径费用不能以turn数替代的经济性边界；新phase/segment contextstack、各harness布局和.77/.97/17–29%反侧留Report，不称现书含整套Agency实现或当前计价表。 |
| 12118 Joi-Bench-Task | 已有覆盖 AGENT-WORKFLOW | 实际Ch81:1068–1084完整段：持续criterion不因一次event delivery自动关闭；传统loop须持pending action/observation watermark/cancellable boundary；语音已生成、已发送、客户端已渲染分别记录，ACK仅证明浏览器渲染而非理解/任务effect，已渲染不能靠取消生成撤回；1388又明确Stop/abort不撤已生效工具写入。本次采用限工具effect、消费交付与取消的不同authority边界；不声称原书已有Joi的具体withdraw-report义务测试/60场景或四tick对GPT Live协议，细分benchmark与有限失效留Report，不把withdraw变成tool rollback。 |
| 12732 Σ-LeWM | 已有覆盖 MULTIMODAL-WORLD-MODELS | 实际Ch25:149–175，尤其161–163已明确训练期对模型生成下一latent加action-recovery/逆动力学代理、部署丢辅助头而MPC消费原forward；action discrimination不认证未观察branch物理校准，逆头可编码动作标识却预测错结果，λ/架构与真实闭环必须另验。本次只采用train-only恢复代理与部署规划/真实transition校准分责；新的backward DCL、multi-step/factorial与SInfo动机不冒原书完整覆盖，局部结果和CEM迭代预算（未审核Appendix B latency）留Report。 |
| 12728 Dense/Outcome Reward | 仅报告 | 新增是合成ask-to-commit中support@12、credit与mode/采证的受控诊断：均分与罕见高utility任务可反向、已有采样支持也未保证这份RL修复。它纠正本recipe的平均指标与修复解释，但手设utility、仅2个高风险case/60与heldout后选不能给可迁移dense-vs-outcome选型、最优λ或临床规则。读Ch33:139–144原support/表示/更新边界后，不冒已有一般support警示已包含这组ask-to-commit反证或完整DREAM实现；保独立分项和最终checkpoint反侧，Report而非强造通用训练配方。 |
| 12643 Simulation CV | 仅报告 | 新增是full-state-reset simulator与真实transition配对的critic CV估计器及其ideal true-ratio/独立dataset条件；一般条件估计器理论有效，不因本实验狭窄而否定迁移可能。实际Ch32:52–71/109–125/186的actor baseline独立性、off-policy人口和估计对象已读，但这些不是同一sim-state critic CV，故不虚报NC。本次不把该full-state-reset critic专门化直接迁为LLM post-training、actor更新或真实数据—模拟预算准则：true-w定理与learned-ratio/mask/EMA实现资格须分开，MuJoCo参数扰动/最小数据反侧与更多sim/update全费不能代签实机净收益。保完整条件理论与局部结果，不默认采用整份critic recipe。 |

上述六项经root R55实际核具体owner/理由，3NC/3Only通过；12643已窄改为保一般条件CV理论有效、不将专门化critic直接迁为LLM/actor/预算准则，不虚报与actor baseline同机制。无正文写位。

## R54后三项Books判断（R56已独核通过）

| 家族 | 拟处置 | 实际承载或仅报告理由 |
| --- | --- | --- |
| 12791 AutoML Searcher | 仅报告 | 新增NCode/LLM有限候选ranking与联合结构/超参/data选择，是所测search space与proxy评价下的局部机制；目标域仍付proxy reward、主SFT与CoT分析分开，旧NAS结果不当本日新证据，1:40非全搜索费。没有把代理排名转为可迁移的通用架构最优、忠实CoT或端到端省费准则，不为统一编码/Universal名称增写通用搜索定律；完整本地机制与反侧留Report。 |
| 12676 VLA Chess | 已有覆盖 MULTIMODAL-EMBODIED-VLA | 实际Ch26:242–258完整邻接，252原生encoder同bridge对照段已明确离线动作误差可随适配桥改善/损伤，须分开候选/原生桥变化与目标policy完整闭环；小骨干赢家、相同shape和离线MSE不能替目标consumer验收，并计全部适配/闭环费。本次仅采用offline proxy不能替闭环选择/真实动作验收这一已载原则；本次cooldown/zero-success checkpoint和单run sim、25trial慢速SO101结果留报告，不称原书已含Chess全部selection recipe或实机loss退化曲线，不把所有RECAP判失败。 |
| 12530 K-prop | 仅报告 | 新增的是feedforward leaky dynamics、slow activation derivative与small distinct tau资格下的eligibility kernel递推，具有局部在线梯度替代价值，不是一般RTRL/Transformer/LLM精确梯度。近似误差、large-tau信号损失、Adam预算不全齐和周期更新/权重陈旧共同限定本recipe；不由低复杂度形式直接改写现LLM训练图/大模型内存成本判断。保有条件新机制而不伪报已有BPTT/actor baseline覆盖，亦不把生物学习式命名或小sim直接扩成通用训练路线；Report保八seed/反侧/计算存储成本。 |

所有收益仍按原实验人口/预算限定，未核实现或复现。必要层完成不等日级完成；263普通必要保留，不开启新发现或Source batch。
