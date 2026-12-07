# 2611.17853v1 — standard necessary

DoubleTake: Focused Verification of Visual Evidence for Long-Document Understanding，exact https://arxiv.org/html/2611.17853v1 / RAW_html_17853.gz，Mon16已核。2+2+2=6：正确页已检索仍误读、原问重读无指向→双读candidate/evidence比较提出可从原图读的factquery，独立调用verifier不见candidate/record→同页同8callGR控制支持有限focusedverification收益。非因8角色/模块组合本身准入。

实际III-A/B/C/Alg1/TI与IV-A–E/TII–IV/F3–5caption/V完整必要；无附录、未源码/图像素/复现。一个frozenQwen3VL8B按prompt分role，不是8独立模型或互不相关错误。初P0 top5/第二P1 top5可重合，Pv按第一次出现去重最多10；thinker和extractor两调用同页但extractor带sourceIDs。retrievalplanner只q/e0/source不读初candidate，verificationplanner读双candidate+rationale+records；verifier读q+factquestion+images不读candidate/records，仍可能由question传递偏置非绝对blind。最终textonlyreasoner读双answer/records+(v,z)/q，不读rationale/图片，须保其链路，不称独立groundtruth。

同harness4816questions，MMLB1082/LongDocURL2325/PaperTab393/FetaTab1016，micro每题权重而非四bench等权。MMLB evidencecat重叠/None为emptyannotation非世界无支持；main相对MDocAgent的MMLB51新增正确里40出None。LongDocURL理解类MDoc更好且双方都产answer子集MDocoverall更高，不能抄全人口稳胜/失败调用无差。

IV-C2 GR同candidate/record/image/8call含planner，改回originalq且reasoner也收到对应question/observation；focusedvsGR各overall提高但若干细项GR更高，不授每题/每类别获益。该控制隔离请求形式的当前pipeline差额，不等所有token/latency/采样轨迹相同。NS联删supplementarypages/record/candidate不拆单机制；NT无candidate在PaperTab57.25>full56.23，NVPaperTab同56.23，非candidate/verification处处必要。depth1→3收益较大、5页某些locating/None退，更多页不单调。

IV-D只completedquestions条件人口：恰一candidate正确的591里391最终正确66.2，原/次候选固定选53.6/46.4非oracle新budget，条件先按真值分组非线上可判门。两candidate均错最终13.2%有限重构、两均对仍95.8%非无伤害；不凭agreement跳核/不凭disagreement必有真候选。单case支持illustration非单独机制因果。

8RTXA6000分question/BF16/temperature.1/topp.8/topk20/repetition1.1/max8192newtokens/call，qwen3.8flash judge同reference/temp0/nonthinking是自动评分，不授独立事实；无重复seed/CI/各方法完整token或wall/E2Ecost/SLO，固定8call不等相同算力，重读/图像重复encoder/prefill仍收费。Baselines另retriever/textbranch/rolecalls异构，overall排行不是纯focused机制差额；3backbone图caption只采方向不给未独读像素数值。页面/locator/source/retreiver/record截断与400wordprompt非硬保证；全部两retrieval/8modelcalls/image处理/原文核验与judge须计费。Books待具体owner，不以多agent标签授安全。

Books实际Ch76证据交付/消费人口与原页open、缺口假设→独立原contextcheck完整段、视觉claim-evidence生命周期已读；Ch82完整verifier粒度段/主管独立verifier/peer候选总述与修订隔离两段已读。现链承载独立核验与缺口提案，但没有“用双读candidate/records比较只生成factquery，答案不交图像checker，再把带scope的观察交回reasoner”的精确载荷分责；不写成多人观点投票，唯一 `AGENT-RAG`。拟Ch76 missing-information hypothesis完整段及source marker后/“要让生成器学会这条边界…”前一段，保作为已取页的读取诊断分支，不改缺context时补检合同。

逐字PRE：

> 原页已经取到而两个读法仍有分歧时，核验对象也可从“再答原问题”收窄为决定答案的一条可读事实。先比较候选及各自的来源记录，提出关于页上数值、标题或关系的定点问题；图像核验调用只读原问题、该问题和去重后的原页，不直接看到候选答案及记录，再把问题与观察成对交回最终推理者。一项[同页、同调用数的受限对照](https://arxiv.org/html/2611.17853v1#S4.SS3.SSS2)支持这种读取载荷的选择，不把盲去候选等同于独立真值：定点问题仍可能传递错误前提，选错事实也会漏掉真正缺口。候选一致时可核共同前提，却不能据一致跳过检查；两个候选都对也仍可能被后续改错。双读、记录/问题制备、重复图像编码、核验与最终回答均付费，同调用数不等同token和时延。页面缺失、定位/读数或净质量不可靠时，保留原文补检、明确Unknown与可信人工/专用核验，不从更高总准确率批准每类问题、全部完成调用或生产无误。<!-- source-family:SF-2026-ARXIV-2611-17853 -->

本人note拟：`SF-2026-ARXIV-2611-17853` — Daily2026-11-17窗Nov16，exactv1III–V/Alg1/TI–IV必要，2+2+2=6；仅candidate比较→factquery→candidate-withheld imagecheck载荷分责差额深入。保same8calls非等token/wall、NT/NV反侧、completed条件/None人口及自动judge，无代码/图像素/复现；不授完全blind或无误。PRE/SAVE/fullselfread/same soleactualPOST以后到实际层。
