# Jun27：ConvMemory follow-up 的身份及必要证据

非Report作者：root；访问2026-11-06。精确原文[2606.26753v1](https://arxiv.org/html/2606.26753v1)，实际HTTP200原件 [`ROOT_BODY_2606.26753v1_20261106.html`](https://arxiv.org/html/2606.26753v1)。只读本次现稿§2、§4–15及§17直接限制/发布资格；未重读旧论文Methods、代码、运行tests或复现。重要follow-up采用域深入，不按普通6分材料默认扩审。

## 身份与范围

arXiv仅一个v1，标题中的“v3”是作者对ConvMemory报告系列的命名，不是该arXiv ID的v3。现稿§2明确extends2605.28062/2606.10842：v1候选/reranker与v2受保护排序继续存在，新层在其后消费retrieved memories。May29现有Report已有效处理2605.28062，原8分及日期不重算、不迁移、不重Methods；Jun27处理同family新validity接口事件，写“不重复评分”，原拟6只是待精确去重的提案。Jun26联合公告日门R53/R58仍有效，不再把同family三个arXiv ID当三份独立当前贡献。

## 新增命题与评价边界

§4–6把“相关”与“关于特定目标命题是否被后来source更新”分开。研究verifier用MiniLM/DeBERTa binary slot head的乘积，另以event/operation最小值gate，再跨source作noisy-or；它不是两个NLI/LLM裁判的联合正确概率。shared source/head误差相关时，乘积/聚合不授校准的事实真值。§5.4的旧eligibility可能需要新材料，支持possibly-outdated提示，不证明每个旧claim必然为假或应自动删除。

§6.4/11/14的released demote consumer是另训query/source/target calibrator+role margin，不是把研究四head scorer直接部署。默认context只附结构化validity metadata且保候选/排序；仅显式demote在dense current-state任务改排序，保候选集合/数量。agent如何使用注解仍归agent；historical query和一般对话不应静默按current-state降权。论文报告六性质/41tests，本轮未核实现或运行，不称已独立证明实际package兼容/安全。

§7–11分别为synthetic给定结构multi-hop、Memora173 group role-binding和dense current-state评价。无target训练label不等未接触目标人口：模板来自Memora错误模式分析，保五个共享surface名字及零exact row/group/source-text overlap的作者口径；不能授任意未见对话外推。研究synthetic与deployed校准器、group-all-correct与pair accuracy、source-query rows与target predictions、5seed method与单checkpoint结果均不互换。Table3的valid/invalid构成随chain长变化，不能把invalid-only长链较高数值当深链更准。

§12/15/17明确LoCoMo supersession稀疏，审计不够作通用demotion性能评估；context而非默认重排有实际范围理由。多跳还缺自然对话relation labels；strict prerequisite需counterfactual necessity，不能由普通support edge自动生成。错误edge传播会伤valid controls；给定图上的传播收益不认证自动构图或真实世界因果。

## 成本与处置建议

§13–14路由费按easy-mass变化，不将双head各自timing相加的估算当完整服务实测。作者单checkpoint API成本为batch512/source-query row单位，内部每row又展开targets；它不等单在线请求延迟或整个retrieval/source selection/agent消费。hardware、precision、文本length、concurrency/SLO未完整披露，不外推净速。训练/模板制备、候选/source检索、双head或实际calibrator、注解/图驻留、阈值/角色回归及agent全链路成本均付费。

支持的长期差额是target-conditioned validity与retrieval顺序的权限分离及明确opt-in排序条件；不是改写或否定旧temporal负结果，不证明通用memory truth、自动strict dependency或生产正确性。实际owner/既有覆盖由writer读取比较后决定（memory生命周期或retrieval consumer只选唯一owner）；已有覆盖/有限仅报告均有效，不预设写Book。重要follow-up事件仍须实际采用/写后复核后才闭合。

## 实际已有覆盖与Report采用核回

root实际读取Ch77完整source calibration/valid-time/contradiction与supersession→target co-reference/affected attributes→UNKNOWN_CURRENT/CONFLICTING→selective action论证，current视图/历史候选/as-of consumer完整双段，以及metadata-v-oracle删除/真实resolver误删误留对照；并读Ch76旧28062完整两段、Ch75/78开篇交接。`AGENT-MEMORY`已承载本次长期命题，不仅主题相似；不为head命名或有限benchmark多写一段。Ch76原temporal负归因仍成立，May29原8/日期未变。

writer实际保存后，root从磁盘读回本日同ID候选行与完整§4 follow-up采用段，重要follow-up“不重复评分”、具体Ch77覆盖点、研究/发布consumer区分、所有未采强主张与费用均一致。具体NC采用通过，不是新Book写入或全日报DAY；限定Report/State diffcheck通过。未重Methods/旧版差异、未stage/commit/push。
