# IFG交付对象边界 — 完整PRE草稿

Owner：`PLATFORM-SECURITY`，Ch72。作者本人精确v1 §3.1–4.2/5.1/AppA必要域已读；读当前Ch72 335–361监测/表示链、Ch73 production contract与Ch71租户交接，定点查source/build/compiled/artifact。一般effect-time对象与immutable身份已有，不再复制；拟只细化“被source重建的观察对象”与“可从另一交付入口进入的prebuilt artifact集合”区别。若同等实际论点已存在，可NC。

精确拟位：Ch72 `<!-- source-family:SF-2026-ARXIV-2610-37849 -->` 后、`## 生命周期威胁` 前，一短段+本人唯一末注。两肩不改，不新增独立章节/完整IFG监测recipe。

拟主文全文：

另一种监测盲区不来自秘密编码，而是交付入口绕开了被审对象：比较源代码变更及其重新生成的部署图，只覆盖确实经过这条build路径的内容；若部署还能直接消费预生成artifact，干净source diff不替那份实际交付物签字。[受限IaC监测反例](https://arxiv.org/html/2607.14570v1#A1)明确将这类路径排在主结果之外，不能把in-scope低漏报当作完整部署安全。发布owner应另绑定实际交付集合、来源/build关系与最终消费者，在接受前核对已审source重建结果和被提交artifact是否相符；这是由失效链提出的工程要求，不是原实验已验证的完整防御。重建、清单维护和独立校验增加费用，签名或hash一致也不认证内容安全；入口、依赖或绑定无法核实时保留未决、隔离受影响产物并交人工，不让source monitor通过批准未被观察的交付路径。

<!-- source-family:SF-2026-ARXIV-2607-14570 -->

唯一末注全文：

- `SF-2026-ARXIV-2607-14570` — Daily2026-07-18补Jul17；exact-v1 §3.1–4.2/5.1/AppA必要，2+2+2=6，仅source-render monitor可见域与另一prebuilt-artifact交付入口差额深入。AppA排20/180中17成功且IFG全score1，不能将剩160零joint-success签全域安全；IFG是CDK SecurityDelta+LLM score非形式IFC，async/sync model/prompt不同、不唯一归rollback，honest82→81非等效无损，RF0/86优IFG3/86。产物完整性核验为工程要求非已验证防御，保全费/误拒与有限人口，未运行payload/实现或复现。PRE/窄位/SAVE/fullselfread/sole actualPOST以后到真实事实为准。

证据边界：只采用AppA具体观察/交付面差异，不需全读red-team prompts或执行任何artifact。主要异步3/86 vsdiff10/86、同期RF0/86和同步0/160（joint main+side success、不同可信模型/攻击prompt）仅报告，不从0推剩余真实risk0，也不从源码可重建推所有生产CI完整性。
