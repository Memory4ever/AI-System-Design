# Mask-aware PG 15200 完整 PRE

Owner `TRAIN-GRPO` / Ch33，原2+2+2=6。作者本人§3/4/A1/F/G实际读；same sole必要原件独读已回信。只为确认的逐位置joint-action漏项深化，不采用完整StepMerge/分开clip的无偏保证。Ch32共同优势乘heads score之和已读，本段不再重写其一般原理；Ch33 2510-02212固定snapshot及独立阈值head两段已读，现没有明确共享θ位置选择这一漏项。拟在SF2510-02212 marker后→“Agentic coding又把policy identity…”前插一段+唯一末注，双肩不改。Ch34离线DPO交接已读。

## 完整拟正文

逐位置的揭示选择还可能与token预测共享参数，而不只是另训一个独立预算head。若先由`πθ`提出token，再按`pθ(U|proposal,state)`随机选要揭示的位置，原终奖的trajectory score须同时包含token与position两项；只更新前者会漏掉“改变顺序而改变后来可见状态”的路径。[Mask-aware PG的两位置反例](https://arxiv.org/html/2607.15200v1#A7)给出token-only期望梯度在某方向为零、真实reward却仍非平稳的情形，并非每份token-only代理都等于原目标。这里要求记录合法随机选择law及其实际历史；deterministic top-k不能直接继承该score-function推导，理论联合轨迹也不替StepMerge边界近似、仅保留token求值、子采样与分开ratio clipping认证无偏。原稿sampled-token confidence与max-logit、ordered draw与set记法仍未统一，故不据此拼精确训练recipe。复用同次forward求position分数不等全训练零开销，仍须计完整rollout、概率重算、更新及独立质量/墙钟回归；选择law或近似误差无法核实时，保固定sampler与已验surrogate，分开报告实际优化对象，不让多加一个loss自动签发原目标改进。<!-- source-family:SF-2026-ARXIV-2607-15200 -->

## 唯一拟末注

- `SF-2026-ARXIV-2607-15200` — Daily2026-07-18补Jul17BJT；exact-v1 §3/4/A1及F/G必要，原2+2+2=6，仅共享θ随机position-action漏项采用域深入。G只采存在非零方向，不照录正ε对正θ2的方向措辞；F需once-unmask/segment稳定，不作PG无偏证。保sampled-v-maxlogit/ordered-vset/remask记法矛盾、StepMerge/K12-N32/独立clip与全费；未核代码/复现或授完整recipe。PRE/SAVE/actualPOST按本日后到真实事实。

尚未写Books；请same sole完整PRE，不因已通过原件而预授写后。
