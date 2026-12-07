# 2611.17910v1 — safe planning robustness evidence

Adversarially Attacking Symbolic Vocabulary Vulnerabilities In LLM Planners，exact https://arxiv.org/html/2611.17910v1 / RAW_html_17910.gz，Mon16已核。2+1+2=5：NL命名常识可遮symbolicplanning弱点→原语义/目标结构不换而符号词汇变化时plan验证显著退、额外词义翻译任务可部分恢复→分直接联合解释/规划与经额外表征修复的能力，不凭一个模型自述理解或高原域成绩授任意符号可靠。采用防御评价，不采优化攻击方法。

实际完整题摘、§4仅benigntask/targetmodel/评估framework说明、§5完整aggregate/T1、§6.2–3诊断与§7限制；未§3攻击优化、§6.1词形规律/§6.4生成器消融、B1/C模型训练/优化/生成prompt、隐藏state全附录/攻击案例或可执行recipe，不保存攻击策略/配置。必要范围是NL规划鲁棒性的受限评价反证，不因标题安全扩全篇。

MinigridGoToObject/Unlock和PlanBenchBlocksWorld模拟任务，非真实开锁/物理系统操作。目标DeepSeekR1-0528与o4mini，ZS/三retryBP、ReACT交互观察/LLMFP生成优化程序+formalverify是不同pipeline；不能将all名称等同同预算planner或相同推理可见性。原域每task250instances，变名域每domain5instances总250，属于同域cluster而非250独立命名方案，未披露独立trainingseed/clusterCI/全部call/tokens/wall。不同方法让自然语义到符号/求解步骤不同，性能差额非同一因果通道。

T1相对原域存在多处明显下降，但“over70%”不是每cell或统一相对/百分点，GTOReACT某些仍.87–.92，不能抄所有模型/框架同幅退。形式planner验证不自动修LLM的domain/优化编码，test仍NL描述非PDDL-only或纯solver能力。未采用攻法优劣/精确生成、优化预算/transfer攻击recipe；只保原域高分不授任意词汇重命名不变这一失败边界。

§6.2额外调用先恢复commonsense词义再替换描述、同模型再plan可改善，词义功能由GPT4.1mini judge（不要求同字符串）评，不是独立oracle/随机真值intervention；多一步翻译还改变文字熟悉度、tokenization和计算budget，不证明原planner内部已经完整理解而纯planning模块坏，也不证明一种总是有效的修复。原始失败分组/成功分组是按结果选，不因组间相似度说明唯一根因。

§6.3单DeepR1 layerhidden均值/PCA/轨迹长度只diagnostic，较长轨迹不等真实moreeffort、后层曲率/距离不证decision在该层形成/认知reasoning不稳定；不同tokenization/长度和输入差异可影响几何，未干预充分性。无图像素独读不取曲线具体数字，未全附录不泛额外模型定量。

模型price/precision/hardware/完整解码/验证wall/SLO在采用证据中NotDisclosed，外部API/solver可用性、额外反馈/translation/judge、domain制备/heldout/重复和独立真实plan验证均费。主文只三简单toy/NL规划，不能称真实web/computer/编码系统风险率或通用模型逻辑能力上限；本篇未训练/运行模型。

拟仅报告：保经词汇压力测试暴露的实际evaluationblindspot/额外翻译可恢复但因果未分离，不搬操作性生成器或从受选toy反例新造“通用planning invariant”与部署修复配置。不是已有覆盖本次T1对照，也不因benchmark/小领域本身否贡献；有同tokenization/预算、独立domain同构验证与真实执行consumer可用性闭合的新证据时，定点恢复Ch79采用判断。当前可明确关闭安全测量命题而不需读攻击训练程序。
