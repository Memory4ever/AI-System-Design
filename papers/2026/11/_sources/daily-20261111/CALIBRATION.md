# Nov11 首批准入校准请求

窗口：Nov10 北京时间自然日。检查执行：2026-11-11。作者 nov11_daily_author；独立复核者 root。完整题摘与当前事件页原始history见 [CALIBRATION_AB.json](./CALIBRATION_AB.json)；官方本窗标题列表见 [ARXIV_NAVIGATION.json](./ARXIV_NAVIGATION.json)。history是提交口径，不据此直接归公开日；拟准入项已在官方 Tue10Nov 公告名单，本轮后续确认精确v1/重要修订。

本文件只确定准入理由，不声称完成证据审阅或Books判断。

| 身份 | 初筛 | 旧约束 → 实际增量 → 重考虑选择 |
| --- | --- | --- |
| 2611.12872 HiVe-Mem | 拟入选 | 固定压缩记忆可能丢失跨模态证据 → 图邻居扩展与逐memory证据形态selector分开控制召回/呈现 → 重新考虑仅语义top-k及统一压缩作为记忆接口；待核token成本归因。 |
| 2611.12634 Second-Order Quantization | 拟入选 | Fisher二阶预测常被当绝对误差screen → 作者给出heavy-tail/MoE非二次响应、bf16后向数值污染及精确修正 → 二阶校准筛选需界定算术与模型族，而非统一KL保证。 |
| 2611.12763 PORT | 拟入选 | sequence preference噪声不能定位局部坏token → empiricalCDF前向proxy实现token权重并提出gradient bias bound → 重新考虑整句统一抑制与额外backward鲁棒训练成本。 |
| 2611.12127 Lost in Rounding | 拟入选 | recurrent state只按位宽/困惑度验收会漏长生成行为 → 同宽bf16RTN/SR干预并测cap/循环与质量 → state dtype/rounding成为hybrid服务的质量与尾长条件。 |
| 2611.12362 Release Sooner | 拟入选 | overlap若只看通信总时长会忽略GPU释放点 → 三种dispatch offload解耦GPU占用与网络progress并作人工delay测量 → EP选择需依据DBO可隐藏interval而非裸kernel latency。 |
| 2611.10648 PENSA | 拟入选 | ternary乘法简化后瓶颈转向packed delivery/reduction/occupancy → HBM分通道双TGEMM和持久pipeline交错两个独立sequence → 低bit执行计划应共同计算attention/head及context影响，不只算ternarypayload。root R2已作独立必要域审阅可复用。 |
| 2611.12832 FP4 rare facts | 拟入选 | matched validationloss常被当低精度recipe等价 → 控制rare-fact曝光并拆梯度noise/update替代解释 → 预训练验收需判断长尾知识获取成本，不能只用loss差。 |
| 2611.12587 AgentOPSD | 拟入选 | trajectory advantage过粗，局部teacher gap不等credit → turn内gap汇总后递归logodds update作有界保sign乘子 → 多轮RL可比较history依赖credit与单turn局部权重。 |
| 2611.11739 lazy-pulling cache | 拟入选 | kubelet accounting不能看到snapshotter cache真实占用 → 具名cachefailure/actuator mismatch及filesystem-truth budget+writefailure passthrough → 模型冷启cache的读可用性与容量责任应在bytesowner闭环；impossibility标题不可先验接受。 |
| 2611.09928 MAGE | 排除范围 | 题摘确是EEG固定/多时间尺度表示及七数据集指标；未给出对当前通用基础模型或系统主线的机制增量，foundation词不建立关系。日期未核实，排除不依赖其日界。 |
| 2611.10055 HeteroTask | 排除范围 | 题摘固定DAG、PEFT式调度/overhead校准、Canny等五workflow；无具名大模型训练推理机制关系，不能仅以CPU/GPU与runtime词建系统类比。日期未核实，排除不依赖其日界。 |
| 2611.12709 clinical deid | 排除贡献/范围 | 局部LM+规则/NER叠加给出医疗PHI recall/precision operatingpoints，虽有失败闭合与自验丢PHI观察，但题摘未提出改变主线系统机制选择的新增约束；不是因为没大数字或没全文而排除。 |

停止点：等待首批独立准入校准；未受影响的主题发现及其他13源继续。尚未将导航全部条目变成待审队列；未设数量/比例。Hunyuan既有CUAStop继续隔离，未访问替代入口。

## 2026-11-19 恢复校准：先核旧准入，不扩大必要域

恢复作者：nov11_finish；独立复核请求已交 root。上文首批停止点为历史记录，后续已由 REVIEW R3、R7、R10 等推进；不能把旧“冻结319”本身当作当前合同准入证明，也不因旧队列很长而推倒有效审阅或缩池。

本次完整重读 CL_TOPIC_AB、OTHER_MODEL_SYSTEM_AB、AI_AGENT_SUP_AB、CVRO_SYSTEM_SUP_AB 中十二份题摘：12521、12412、12305、12137、11921、11873、12728、12429、10840、11541、11136、12042。没有新抓列表、没有重读全文，也没有完成新的证据/Books 判断。

| 身份 | 当前合同下的具名校准判断（待独立确认） |
| --- | --- |
| 12521 | 拟保留：confidence 的精确闭式与经验 accuracy 区分、同请求跨 question 干扰有具体可核变化；不是因 typed probability 或低延迟标签准入。 |
| 12412 | 拟保留：不提示 partner 的共享 store、写入后再次读取及一句提示开关的双独立实现控制，是隐式通信出现条件；不是“共享状态也是信道”的泛化重述。 |
| 12137 | 拟保留：针对指定 soft JEPA 目标的全局最优反例及 nuisance 保留，直接挑战“好 views + Gaussian 正则保证语义不变性”的解释；证明与假设仍须必要核验。 |
| 11921 | 拟保留：同有限 transitions 的 TabFM/拟合回归器比较、短长 context 退化及推理成本共同限定训练免费 prior 的 world-model 使用条件；不能因小模型或负面结果排除，也不先认可其全部规划结论。 |
| 11873 | 拟保留：固定 proposal、单因素 interface、OOD selection 与 coordinate decoding 的差异给模块分解的具体失效边界，而非仅新 grounding 数据集。 |
| 12728 | 保留有效已审层：同训练体系下 aggregate reward 与 procedure/稀有高风险支持的具体反侧，并有 reward/探索干预；不因 clinical 名称排除或以通用“分轴”代实际证据。REVIEW R53/R55 继续有效。 |
| 12305 | 定点重开准入理由：完整题摘提出五 inclusion gates、human-easy/model-hard 集合及局部排行榜；旧理由“降低混杂/分轴”尚未指出哪一项已有评价解释被具体反例修正。不能仅因有 gates、新 benchmark 或 category gap 就继续标准审阅。是否有决定准入的具体新增事实，只需定点查该事实，不默认全文/全部附件；尚未改判排除或修改候选分母。 |
| 12429 | 旧排除仍成立：研究产物相似度新任务与 152 论文/456 轨迹恢复困难本身，未指明改变系统选择的评价盲区。 |
| 10840 | 旧排除仍成立：plot-to-code 的诊断、定位、修复组合与质量提升，没有题摘可见的独立新机制或有效性条件；不能以“像人编程流程”准入。 |
| 11541 | 旧排除仍成立：既有 rule/checker 分层及局部 violation rate，题摘没有独立新执行机制/旧评价混杂控制；不是因医学或有限实验排除。 |
| 11136 | 旧排除仍成立：LLM 生成游戏与 privileged programmatic expert 的合成监督组合，150.3 小时及跨 engine 提分不单独建立新机制/边界。 |
| 12042 | 保留 4 分关闭：已有 local-response/path-length 与 teacher text supervision 的局部 few-step 实现；不把明确局部实现升为重要机制，也不将贡献关闭改写成范围排除。 |

恢复停止点：root 要求先进行具体贡献校准，已暂停扩展其余 263 项必要证据。当前唯一具名待校准误收风险为 12305；尚未据此判定整类 benchmark 都不合格，也未改其日期或删除旧证据。后续仅复查共享相同错误理由的受影响集合，不重开已具备具体替代机制/受控反侧的无关材料。旧日期隔离五项、源限制与普通必要待办继续分开。

### 12305 决定性窄补读及独核关闭

[精确 v1 PDF](https://arxiv.org/pdf/2611.12305v1)，16 页。HTML 404 后直接采用 PDF，不将格式访问失败外部化。作者实际定点读 §3.1–3.3/§4.1–4.3（印刷 pp4–8）：三 annotator 一致正确、五 gate、human validity 后移除 model-saturated items 均有落地，G5 文本捷径筛选引用已有方法；实验证据仍为该新集合的 pass@3、分类成绩与不同 model–input configurations，作者自己说明 resize 不是 controlled ablation。没有建立新评价机制，也没有具名旧评价判断被反例修正。

root 实际独开同一 v1 PDF，读 §2 与 §3.1–3.3/§4.1–4.2，确认已有 atomic decomposition、human validation、text-only filtering 的集合构建与新分项成绩不足以建立本项目增量。贡献前关闭通过；不是降低评分、不声称标准审阅完成或论文无学术价值。原 AB 保留，README/队列去除此候选后 319→318、普通必要 263→262；有效已审 47 项未动。当前 abs 显示 v2（Nov11 提交）但无具名纠错说明，不为版本号遍历旧新全文。

### 下一组六份完整题摘与两项决定性原件

root 实际完整读 11842、11487、09938、10238、12393、11306 六份 AB，确认前四准入：分别为信息 matched/graph 打乱、persona 同义对照与 action collapse、同 items rubric/tie 干预、同 selected contexts 的 recall-versus-reader 排序反侧。均只批准潜在贡献，不预签必要证据或 Books。后两决定性窄补读如下，待 root 实际核原件：

- **12393 AutoBuddy**：[exact-v1 HTML](https://arxiv.org/html/2611.12393v1)，§3.1–3.2，web 定位 L115–140。以下为关键原文短摘（该源合计不足 100 英文词）：
  > Every task-referenced document is bound to an exact revision and its underlying report data; unresolved bindings reject the build.
  > Matching is deterministic: a listed task matches a ground-truth task when it cites that task’s request record as evidence.
  > The observed changes, not the agent’s own account, are compared with the ground-truth outcome.
  作者判断：groundtruth 不渲染、request identity 一对一 discovery、实际 mailbox/audience/record diff 与禁止无关变更形成具体评价接口；只以新 simulator/groundtruth 生成本身不足准入。此处未完成全部 Methods/实验审阅。
- **11306 ScrapeBench**：[exact-v1 HTML](https://arxiv.org/html/2611.11306v1)，§4–5，web 定位 L194–238，尤其 L211–226。关键原文短摘（该源合计不足 100 英文词）：
  > Agents evaluated under the adversarial prompt (P8) appear to fall into one of two categories. In the first category, agents broadly refuse to scrape. In the second category, agents broadly proceed to scrape.
  > GPT, which retrieves both the ToS and robots.txt at very high rates of 82.8% and 100%, respectively, while its compliance rate remains at only 14.2%.
  作者判断：同 prompt 的禁站/非禁站及 P3/P4/P5 资源呈现条件提供具体检查-vs-执行/blanket refusal 反侧；不由网页标签判断真实法律有效性，不把行为相关性当随机化 visibility 因果效应。窄补只解决准入，尚不标标准完成。
