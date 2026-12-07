# 2611.17394v1 — standard necessary evidence, Books pending

标题Agentic-Teacher: An Agentic Data Engine for Failure-Driven VLA Post-Training，exact https://arxiv.org/html/2611.17394v1 ，原件`RAW_html_17394.gz`。本日Mon16导航身份为公开日期依据。准入已经独立校准；拟2+2+2=6标准。新增具体链：只成功VLA rollout无法供失败状态修正监督 → coding agent恢复失败前状态、运行修复程序后将成功轨迹按base-VLA可学性处理 → 成功执行不等可直接用于flow-matching posttrain。没有因Agent名默认升级。

作者实际读§3.1–3.3全部、§4.1–4.5全部及§5全部、Appendix C/D必要完整。机制包括失败帧定位/同状态恢复、按failure-mode修复并用真实sim反馈迭代、成功程序加时间相关arm噪声再执行、保gripper的idle帧删除、冻结base flow loss过滤、连原VLA前缀再训练。所谓causal frame是agent提出并重建的起点，不是已证明因果定位准确；success只由harness任务判据。

π0/GPT-5.6 Sol-high，LIBERO10/MetaWorld10/3RoboCasa，按task50初始rollout及50独立eval初始化；训练seed42单次，非多训练seed置信。总体SR baseline/RFT/Teacher LIBERO79.4/81.4/87.8、MetaWorld80.4/85.2/90.6，RFT只有成功base数据，不能隔离所有数据量/计算增量。RoboCasa base无success故RFT不可用。3task错误率仍残2%/8% obstruction，不宣普遍修复。

最有用反证§4.3：LIBERO step4000累加处理ablation，raw代码轨迹训练0%，+noise81%，+idle89%，+filter95%；不是主LIBERO10000step的87.8%同一读数，不得拼。是累加非全factorial，frame/trajectory数同时变，不能宣每组件纯因果贡献；filter120→110轨迹伴局部质量增。Appendix C实际score冻结base，四时间bin各一个完整H50chunk，每chunk32个(u,epsilon)采样、physical7维不含padding，seed7；score只看corrective段，非所有拼接前缀；去帧保首尾和gripper change。训练H与scorerH不同。异常score阈值只说按实验记录、未给统一数值，不补完整recipe；base低loss可能排新技能，不能视真实轨迹质量oracle。

效率仅400attempt/task下2RoboCasa平均139成功/PPO0，不能与coding token/检索/并行workers/回放和训练walltime等价；硬件型号、端到端成本/SLO本拟证据Not Disclosed，4GPU及DDP/FSDP训练配置见AppD。局部成功参考能提效但困难控制仍慢。§5真实机器人重置/从prefix回放成本未解决；没有实机安全/训练可迁移证明，未核代码或复现。

Books实际比较：作者已完整读Ch26数据演进2282–2414，DMDR双侧/quality代理段/FOSSIL/TAMEn/VISTA及末端latent repair交接。现有DMDR修state/action污染而非坏但成功的程序行为；quality代理、recovery及伪动作兼容各有覆盖，但未承载“代码policy执行成功仍可能不适合base flow policy学习→扰动重执行、保gripper去闲帧与base loss选择”的接口。仅该差额深入已读AppC的score/动作与帧身份，不读无关全附件。

拟唯一owner MULTIMODAL-EMBODIED-VLA Ch26，在DMDR source-family注后、DexPort“即使用同一只机器人手采集示教”之前插下两段；拟稿（未SAVE，须same sole PRE及root窄写位）：

> 修复程序实际完成任务，也不等这条执行轨迹适合让原VLA模仿。可以先在learner已经访问的失败状态中重建起点，用代码policy探索成功后，再对手臂动作加入时间相关扰动并重新执行，只保留成功样本；去除闲帧时保留夹爪命令变化和首尾，最后用冻结base的flow-matching误差筛选纠正段，再与原policy前缀共同训练。[Agentic-Teacher的受限对照](https://arxiv.org/html/2611.17394v1#S3)把任务成功、状态覆盖与base可学性分成三个条件；agent提出的“因果帧”仍是诊断假设，低base loss也不是真实质量oracle，反而可能排掉尚未会的新行为。
>
> 轨迹应绑定原policy、重建状态、程序与工具版本、名义和实际动作、噪声seed、保留原帧索引及scorer配置；scorer的chunk horizon不必等训练horizon，不能在重采样后丢掉动作时钟。局部累加消融从原始程序轨迹训练失败到处理后成功，并不分离各组件、数据量及更新预算的全部因果，也不授统一筛选阈值。程序搜索、成功重执行、失败重置/前缀回放、base打分和再训练均付费，模拟器可恢复起点不等真实机器人能廉价复位。修复起点、动作支持或筛选代理不可靠时，保原始轨迹与目标本体可信示教、直接BC/较窄纠正和独立controller，不能由成功程序或低训练loss批准真实安全与净提效。<!-- source-family:SF-2026-ARXIV-2611-17394 -->

本人末注拟加一行：`SF-2026-ARXIV-2611-17394` — Daily2026-11-17窗Nov16，exact-v1 §3–5/AppC-D，6标准必要，仅成功程序轨迹→base可学性处理的三条件接口差额深入；保累加/step与数据量混杂、scorer-v-train horizon/阈值未披露、物理replay与全费。未核代码或复现；PRE/SAVE/selfread/actualPOST依本日REVIEW真实后到。
