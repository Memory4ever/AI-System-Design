# Proof-or-Stop review freshness — 完整 PRE 草稿

Owner：`AGENT-WORKFLOW`，Ch81。作者本人已读精确v1 §3/4/5.1/5.2/11，及Ch81 activation/ATP/Lattice前后、Ch80反馈与Ch82独立审阅职责交接。只补“同round/lane内run-id更新不等语义证据失效”的小差额；一般gate/receipt/freshness与未解决危险证据持续有效由现文承载，不再复制。

精确位：Ch81 `<!-- source-family:SF-2026-ARXIV-2607-00269 -->` 后、`### LLM 分析可以借用 Lattice 的单调状态纪律` 前，一短段＋本人唯一末注。两肩不改。原文§4的review-run binding race限定当前round/same lane与scope/material绑定，不能推广为任何旧PASS永久有效，不能由hash推真实执行或正确性。

拟主文全文：

审阅记录的有效性还不能只按最新run编号决定：同一round/lane的reviewer重试可生成新ID，却没有改变受审材料与scope；若仅据ID新旧撤销旧PASS，流程会无故失去已经取得的证据。[受限review-run修正](https://arxiv.org/html/2607.14890v1#S4)让当前轮中仍匹配实际材料、scope与授权producer的签名PASS继续参与准入，而非自动接受所有历史通过。若由whole-tree绑定降为story-owned绑定，记录与当前两侧的scope hash都不能是空diff值；否则仍严格核整树，空scope不是不变性证据。未解决FINDING仍按前述有效证据规则追踪，不由后来PASS覆盖。这里必须分开记录顺序与语义freshness；local-key签名只验声明信任域内的完整性和绑定，不证明runner真实执行或审阅正确。维护这些绑定与重新验证有成本；材料、scope、producer或当前轮资格不明时保留未决并重审，不把重试ID当作修复或晋升许可。

<!-- source-family:SF-2026-ARXIV-2607-14890 -->

唯一末注全文：

- `SF-2026-ARXIV-2607-14890` — Daily2026-07-18补Jul17；exact-v1 §3/4/5.1/5.2/11必要，2+2+2=6，仅current-round/lane PASS的run-id顺序与material/scope语义freshness差额深入。未解决FINDING指回既有ATP，不复制一般gate/完整receipt或3×2quorum。保tracked-tree不含全部执行环境/local-key不证执行真值、9240 powered cells hash为null不等完整生命周期门、A4与budgeted A2′未配平/具名反退与全费；未核实现或复现。PRE/窄位/SAVE/fullselfread/sole实际POST以后到真实事实为准。

证据采用边界：powered deterministic harness中A4 2/1800 vs budgeted A2′31/1800且tokens约1.2倍、54.8→81.2s；A3近compute14/1800只是exploratory；safe-stop/unsafe detectors该powered协议均0，另外1152 execution-status矩阵110stop未oracle adjudication。此实验不作上述局部review-ID修正的独立定量因果证据。只用§4具体失效路径及接口修正，不抄全局安全/正确保证。若现文已有同等run-ID-v-binding论点，可NC，不为I配额保草稿。
